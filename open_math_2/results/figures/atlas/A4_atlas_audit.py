#!/usr/bin/env python3
"""A1–A3 independent rerun/hash/value auditor. Never modifies member outputs."""
from __future__ import annotations
import argparse
import ast
import csv
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_WORK = ROOT / '.ultramath/smx31xy47/m4/.scratch/atlas_audit'
HEX64 = re.compile(r'(?i)[0-9a-f]{64}')


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def csvrows(path, delimiter=','):
    with Path(path).open(newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def loadjson(path):
    return json.loads(Path(path).read_text())


def resolve(path):
    p = Path(path)
    return p.resolve() if p.is_absolute() else (ROOT / p).resolve()


class Audit:
    def __init__(self, plate):
        self.plate = plate
        self.checks = []
        self.hashes_checked = 0
        self.media = {}

    def check(self, condition, name, detail=''):
        self.checks.append({'name': name, 'pass': bool(condition), 'detail': str(detail)})

    def same(self, expected, observed, name):
        self.check(expected == observed, name, '' if expected == observed else f'expected={expected!r} observed={observed!r}')

    def close(self, expected, observed, name, tol=1e-12):
        ok = math.isclose(float(expected), float(observed), rel_tol=tol, abs_tol=tol)
        self.check(ok, name, '' if ok else f'expected={expected} observed={observed}')

    def hash_file(self, path, expected, name):
        p = resolve(path)
        if not p.is_file():
            self.check(False, name, f'missing file {p}')
            return False
        actual = sha(p)
        self.hashes_checked += 1
        self.check(actual == expected, name, '' if actual == expected else f'{p}: expected {expected}, real {actual}')
        return actual == expected

    @property
    def failures(self):
        return [c for c in self.checks if not c['pass']]

    @property
    def values_checked(self):
        return sum(c['name'].startswith('value::') for c in self.checks)


def printed_hashes(a, log, out):
    """Every 64-hex literal in stdout/stderr must resolve to the real file."""
    literals = set(x.lower() for x in HEX64.findall(log))
    tuples = []
    for m in re.finditer(r'INPUT_SHA256\s+(\S+)\s+([0-9a-fA-F]{64})', log):
        tuples.append((m.group(1), m.group(2).lower(), 'printed_input'))
    for m in re.finditer(r'(?:INPUT|OUTPUT)\s+path=(\S+)\s+sha256=([0-9a-fA-F]{64})', log):
        tuples.append((m.group(1), m.group(2).lower(), 'printed_path_value'))
    for m in re.finditer(r'(?:OUTPUT_SHA256|VALUES_SHA256|LAYOUT_SHA256)\s+(\S+)\s+([0-9a-fA-F]{64})', log):
        tuples.append((str(out / m.group(1)), m.group(2).lower(), 'printed_named_output'))
    # A1/A3 use a path line, then a bare/full SHA line.
    lines = log.splitlines()
    for i, line in enumerate(lines):
        match = re.fullmatch(r'\s*(?:SHA-256\s+)?([0-9a-fA-F]{64})(?:\s+\[[^\]]+\])?\s*', line)
        if not match or i == 0:
            continue
        previous = lines[i - 1].strip()
        previous = re.sub(r'^OUTPUT:\s*', '', previous)
        if previous.startswith(('/', 'results/', '.ultramath/', 'attachments/')):
            tuples.append((previous, match.group(1).lower(), 'printed_two_line'))
    verified_literals = set()
    for j, (path, expected, kind) in enumerate(tuples):
        p = resolve(path)
        # Rerun-local absolute names need no rewriting; project-relative names
        # can resolve either to the regenerated output or the real source.
        if not p.is_file() and not Path(path).is_absolute():
            local = out / Path(path).name
            if local.is_file():
                p = local
        if p.is_file() and sha(p) == expected:
            verified_literals.add(expected)
        a.hash_file(p, expected, f'hash::{kind}::{j}::{path}')
    for value in sorted(literals - verified_literals):
        a.check(False, 'hash::unverified_printed_literal', value)
    a.check(bool(literals), 'hash::script_prints_full_sha256', f'{len(literals)} unique values')
    return len(tuples)


def image_check(a, path, name, size=(1080, 1350)):
    p = Path(path)
    if not p.is_file():
        a.check(False, f'media::{name}::exists', str(p))
        return
    with Image.open(p) as im:
        a.same(list(size), list(im.size), f'media::{name}::dimensions')
        im.verify()


def video_check(a, path):
    p = Path(path)
    if not p.is_file():
        a.check(False, 'media::A2_video::exists', str(p))
        return
    proc = subprocess.run([
        'ffprobe', '-v', 'error', '-select_streams', 'v:0',
        '-show_entries', 'stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,nb_frames:format=duration',
        '-of', 'json', str(p)], capture_output=True, text=True, timeout=60)
    a.same(0, proc.returncode, 'media::A2_ffprobe_exit')
    if proc.returncode:
        return
    data = json.loads(proc.stdout)
    a.media['ffprobe'] = data
    if len(data.get('streams', [])) != 1:
        a.check(False, 'media::A2_one_video_stream', len(data.get('streams', [])))
        return
    stream = data['streams'][0]
    a.same('h264', stream['codec_name'], 'media::A2_codec')
    a.same(1080, stream['width'], 'media::A2_width')
    a.same(1350, stream['height'], 'media::A2_height')
    a.same('30/1', stream['r_frame_rate'], 'media::A2_fps')
    a.same(480, int(stream['nb_frames']), 'media::A2_frame_count')
    a.check(float(data['format']['duration']) <= 20.0, 'media::A2_duration_le_20', data['format']['duration'])
    decode = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'null', '-'],
                            capture_output=True, text=True, timeout=180)
    a.same(0, decode.returncode, 'media::A2_full_decode')
    a.same('', decode.stderr.strip(), 'media::A2_decode_stderr')


def clean_rerun(a, script, out, args=None):
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    cmd = [sys.executable, str(script), '--output-dir', str(out)] + list(args or [])
    try:
        env = dict(os.environ, MPLBACKEND='Agg', MPLCONFIGDIR=str(out.parent / 'mplconfig'))
        (out.parent / 'mplconfig').mkdir(exist_ok=True)
        proc = subprocess.run(cmd, cwd=script.parent, capture_output=True, text=True,
                              timeout=600, env=env)
        log = proc.stdout + proc.stderr
    except subprocess.TimeoutExpired as e:
        log = (e.stdout or '') + (e.stderr or '') if isinstance(e.stdout, str) else 'timeout'
        a.check(False, 'rerun::exit', '600 s timeout')
        (out.parent / f'{a.plate}_rerun.log').write_text(log)
        return log, False
    (out.parent / f'{a.plate}_rerun.log').write_text(log)
    a.same(0, proc.returncode, 'rerun::exit')
    printed_hashes(a, log, out)
    if proc.returncode == 0:
        before = {p.name: sha(p) for p in out.iterdir() if p.is_file()}
        again = subprocess.run(cmd, cwd=script.parent, capture_output=True, text=True,
                               timeout=120, env=dict(os.environ, MPLBACKEND='Agg', MPLCONFIGDIR=str(out.parent / 'mplconfig')))
        after = {p.name: sha(p) for p in out.iterdir() if p.is_file()}
        a.check(again.returncode != 0, 'rerun::new_files_only_refusal', again.returncode)
        a.same(before, after, 'rerun::refusal_preserves_every_product_byte')
        log += '\n--- intentional same-directory rerun ---\n' + again.stdout + again.stderr
        (out.parent / f'{a.plate}_rerun.log').write_text(log)
    return log, proc.returncode == 0


def verify_manifest_hashes(a, manifest, out):
    """Hash every source, renderer, and output declared by each artifact format."""
    if a.plate == 'A1':
        for i, rec in enumerate(manifest.get('input_provenance', [])):
            a.hash_file(rec['path'], rec['sha256'], f'hash::manifest_input_{i}')
        for key in ('output_png_sha256', 'output_caption_sha256', 'script_sha256'):
            if key in manifest:
                if key == 'output_png_sha256':
                    p = out / 'A1_collapse_field.png'
                elif key == 'output_caption_sha256':
                    p = out / 'A1_collapse_field_caption.md'
                else:
                    p = out / manifest.get('script_path', 'render_a1_collapse_field.py')
                if not p.exists() and key == 'script_sha256':
                    p = ROOT / 'results/figures/atlas' / manifest.get('script_path', 'render_a1_collapse_field.py')
                a.hash_file(p, manifest[key], f'hash::manifest_{key}')
    elif a.plate == 'A2':
        for key, rec in manifest.get('inputs', {}).items():
            a.hash_file(rec['path'], rec['sha256'], f'hash::manifest_input_{key}')
        for name, rec in manifest.get('outputs', {}).items():
            p = out / name
            if not p.exists():
                p = rec['path']
            a.hash_file(p, rec['sha256'], f'hash::manifest_output_{name}')
        rec = manifest.get('renderer')
        if rec:
            a.hash_file(rec['path'], rec['sha256'], 'hash::manifest_renderer')
    elif a.plate == 'A3':
        for rec in manifest.get('inputs', []):
            a.hash_file(rec['path'], rec['sha256'], f"hash::manifest_input_{rec['key']}")
        for rec in manifest.get('output_sha256', []):
            p = resolve(rec['path'])
            if not p.exists():
                p = out / Path(rec['path']).name
            a.hash_file(p, rec['sha256'], f"hash::manifest_output_{Path(rec['path']).name}")


def audit_a1(a, out):
    d = loadjson(out / 'A1_collapse_field_plotted_values.json')
    verify_manifest_hashes(a, d, out)
    source = resolve(d['source']['path'])
    rows = csvrows(source)
    row = next(r for r in rows if r['fiber'] == d['fiber'])
    stages = list(range(15))
    surv = [int(row['window_only'])] + [int(row[f'after_{i}_pairs']) for i in range(1, 15)]
    delta = [int(row['candidates']) - surv[0]] + [surv[i - 1] - surv[i] for i in range(1, 15)]
    pa = d['plotted_arrays']
    for i, (expected, observed) in enumerate(zip(stages, pa['stages'])):
        a.same(expected, observed, f'value::stage[{i}]')
    for i, (expected, observed) in enumerate(zip(surv, pa['survivors'])):
        a.same(expected, observed, f'value::survivors[{i}]')
    for i, (expected, observed) in enumerate(zip(delta, pa['eliminated_at_stage'])):
        a.same(expected, observed, f'value::eliminated[{i}]')
    for key, col, cast in [('candidates', 'candidates', int), ('window_only', 'window_only', int),
                           ('pairs_to_empty_first_zero', 'pairs_to_empty', int),
                           ('prediction_frozen', 'prediction', float), ('E', 'E', float)]:
        a.same(cast(row[col]), d[key], f'value::{key}')
    a.same(len(rows), d['declared_test_fibers'], 'value::declared_fibers')
    first_zero = next(i for i in range(1, 15) if surv[i] == 0)
    a.same(first_zero, d['pairs_to_empty_first_zero'], 'value::first_zero_arithmetic')
    image_check(a, out / 'A1_collapse_field.png', 'A1_png')


def safe_index(expr, k):
    def visit(n):
        if isinstance(n, ast.Constant) and type(n.value) is int:
            return n.value
        if isinstance(n, ast.Name) and n.id in {'k', 'm'}:
            return k if n.id == 'k' else (k - 1) // 2
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)):
            x, y = visit(n.left), visit(n.right)
            return x + y if isinstance(n.op, ast.Add) else x - y
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.UAdd, ast.USub)):
            x = visit(n.operand)
            return x if isinstance(n.op, ast.UAdd) else -x
        raise ValueError('unsafe engine index')
    value = visit(ast.parse(expr.strip(), mode='eval').body)
    if not 0 <= value < k:
        raise ValueError('engine index outside ruler')
    return value


def audit_a2(a, out):
    d = loadjson(out / 'A2_closure_manifest.json')
    verify_manifest_hashes(a, d, out)
    row = next(r for r in csvrows(resolve(d['inputs']['csv']['path'])) if r['fiber'] == d['fiber'])
    values = [int(row['candidates']), int(row['window_only'])] + [int(row[f'after_{i}_pairs']) for i in range(1, 15)]
    deltas = [None] + [values[i - 1] - values[i] for i in range(1, 16)]
    a.same(16, len(d['states']), 'value::state_count')
    engine = resolve(d['inputs']['engine']['path']).read_text()
    match = re.search(r'events=\{\{(.*?)\}\};', engine, re.S)
    a.check(match is not None, 'value::engine_events_found')
    events = []
    if match:
        for item in match.group(1).split('},{'):
            u, v = item.split(',')
            events.append([safe_index(u, d['k']), safe_index(v, d['k'])])
    expected_arcs = [[]] + [[events[0], events[1]]] + [[events[i + 1]] for i in range(1, 15)] if len(events) == 16 else []
    for i, state in enumerate(d['states']):
        a.same(i, state['index'], f'value::state[{i}]::index')
        a.same(values[i], state['survivors'], f'value::state[{i}]::survivors')
        a.same(deltas[i], state['delta_removed'], f'value::state[{i}]::delta')
        a.same(i * d['frames_per_state'], state['frame_start'], f'value::state[{i}]::frame_start')
        a.same((i + 1) * d['frames_per_state'], state['frame_end_exclusive'], f'value::state[{i}]::frame_end')
        a.same(0 if i < 2 else i - 1, state['pair'], f'value::state[{i}]::pair')
        a.close(math.log10(values[i]) / 9 if values[i] else 0.0, state['peak_rgb_value'], f'value::state[{i}]::brightness')
        if expected_arcs:
            a.same(expected_arcs[i], state['arcs'], f'value::state[{i}]::arc_endpoints')
    a.same(next(i for i in range(1, 15) if values[i + 1] == 0), d['first_zero_pair'], 'value::first_zero')
    ledger = csvrows(out / 'A2_closure_values.csv')
    expected_ledger = []
    for state in d['states']:
        arcs = state['arcs'] or [['', '']]
        for arc in arcs:
            expected_ledger.append((state['index'], int(state['frame_start']), int(state['frame_end_exclusive']),
                                    state['survivors'], '' if state['delta_removed'] is None else state['delta_removed'], arc))
    observed_ledger = [(int(r['state_index']), int(r['frame_start']), int(r['frame_end_exclusive']),
                        int(r['survivors']), r['delta_removed'], [r['arc_u'], r['arc_v']]) for r in ledger]
    # Normalize integer arc fields in the observation to strings, exactly as CSV writes them.
    normalized_expected = [(i, fs, fe, n, delta if delta == '' else str(delta), [str(u), str(v)])
                           for i, fs, fe, n, delta, (u, v) in expected_ledger]
    a.same(normalized_expected, observed_ledger, 'value::entire_pframe_ledger')
    image_check(a, out / 'A2_closure_poster.png', 'A2_poster')
    video_check(a, out / 'A2_closure_animation.mp4')


def audit_a3(a, out):
    provenance = loadjson(out / 'A3_provenance.json')
    verify_manifest_hashes(a, provenance, out)
    sources = {r['key']: resolve(r['path']) for r in provenance['inputs']}
    ledger = csvrows(sources['ledger'])
    holdout = loadjson(sources['holdout'])
    s8 = csvrows(sources['s8'])
    plotted = csvrows(out / 'A3_plotted_values.csv')
    ledger_index = {(r['family'], int(r['radius']), int(r['mark'])): r for r in ledger}
    s8_index = {(r['family'], r['radius_name'], int(r['mark_index'])): r for r in s8}
    cuts = {r['family']: r for fam in ('singer', 'bose') for r in holdout[fam]}
    for i, r in enumerate(plotted):
        plate = r['plate']; mark = int(r['mark']); mi = int(r['mark_index'])
        if plate in ('A3_singer', 'A3_bose'):
            src = ledger_index[(r['family'], int(r['radius']), mark)]
            cut = cuts[r['family']]
            for key, col in [('q', 'q'), ('k', 'k'), ('D', 'D'), ('L', 'L'), ('Rt', 'Rt'), ('imbalance', 'imbalance'), ('count', 'count')]:
                a.same(int(src[col]), int(r[key]), f'value::crowding[{i}]::{key}')
            a.same(cut['marks'][mi], mark, f'value::crowding[{i}]::true_mark_coordinate')
        elif plate == 'A3_optima':
            src = s8_index[(r['family'], 'PRIMARY', mi)]
            for key, col in [('k', 'k'), ('D', 'D'), ('L', 'l'), ('Rt', 'rt'), ('imbalance', 'imbalance'), ('count', 'crowding_count'), ('mark', 'mark')]:
                a.same(int(src[col]), int(r[key]), f'value::optima[{i}]::{key}')
            a.same(int(src['rad']), int(r['radius']), f'value::optima[{i}]::radius')
        elif plate == 'A3_claim_b':
            a.check(True, f'value::claim_b_row[{i}]::present')
    # Independently replay Claim B from the HTML arrays, including every arrival count.
    html = sources['face_lab'].read_text()
    match = re.search(r'const memoryA=\[([0-9,]+)\],memoryB=\[([0-9,]+)\]', html)
    a.check(match is not None, 'value::claim_b_arrays_found')
    if match:
        memory = [[int(x) for x in group.split(',')] for group in match.groups()]
        tags = [sorted((j - i, m[j] - m[i]) for j in range(len(m)) for i in range(j)) for m in memory]
        a.same(tags[0], tags[1], 'value::claim_b_all_36_tags')
        first_coordinates, first_records = [], []
        for label, marks in zip(('A', 'B'), memory):
            seen = defaultdict(list); arrivals = []; first = None
            for j, coordinate in enumerate(marks):
                new_arrivals, colliding = [], []
                for i in range(j):
                    item = (i, j, coordinate - marks[i], j - i)
                    for previous in seen[item[2]]:
                        colliding.append((previous, item))
                    seen[item[2]].append(item)
                    new_arrivals.append(item)
                arrivals.append(len(new_arrivals))
                if colliding and first is None:
                    events = []
                    for previous, new in colliding:
                        events.append({'delay': new[2],
                                       'previous_pair': [marks[previous[0]], marks[previous[1]]],
                                       'new_pair': [marks[new[0]], marks[new[1]]]})
                    first = {'label': label, 'coordinate': coordinate, 'step': j, 'collisions': events}
            first_coordinates.append(first['coordinate'])
            first_records.append(first)
            rows_label = [r for r in plotted if r['plate'] == 'A3_claim_b' and r['family'] == f'memory-{label}']
            observed = [int(r['new_returns']) for r in rows_label]
            a.same(arrivals, observed, f'value::claim_b_{label}::arrival_array')
            observed_marks = [int(r['mark']) for r in rows_label]
            a.same(marks, observed_marks, f'value::claim_b_{label}::mark_array')
            delay_text = ';'.join(str(e['delay']) for e in first['collisions'])
            observed_delay = next(r['repeated_delay'] for r in rows_label if int(r['mark']) == first['coordinate'])
            a.same(delay_text, observed_delay, f'value::claim_b_{label}::all_first_repeat_delays')
            a.same(2, len(first['collisions']), f'value::claim_b_{label}::two_first_repeat_collisions')
        a.same([8, 9], first_coordinates, 'value::claim_b_first_repeat_coordinates')
        a.same([8, 9], provenance['plates'][3]['state']['first_repeat_coordinates'], 'value::manifest_first_repeat_coordinates')
        a.same(first_records, provenance['plates'][3]['first_repeat'], 'value::manifest_all_collision_pairs')
    a.check(len(plotted) >= 900, 'value::A3_intermediate_population', len(plotted))
    for name in ('A3_singer_ruler_atlas.png', 'A3_bose_ruler_atlas.png', 'A3_optima_ruler_atlas.png', 'A3_claim_b_first_repeat.png', 'A3_ruler_atlas_contact.png'):
        image_check(a, out / name, name)


def delivered_array_comparison(a, delivered, rerun):
    if a.plate == 'A1':
        p = delivered / 'A1_collapse_field_plotted_values.json'
        if p.exists():
            old, new = loadjson(p), loadjson(rerun / p.name)
            verify_manifest_hashes(a, old, delivered)
            for key in ('fiber', 'selected_stage', 'plotted_arrays', 'candidates', 'pairs_to_empty_first_zero'):
                a.same(old[key], new[key], f'value::delivered_equals_rerun::{key}')
    elif a.plate == 'A2':
        p = delivered / 'A2_closure_manifest.json'
        if p.exists():
            old, new = loadjson(p), loadjson(rerun / p.name)
            verify_manifest_hashes(a, old, delivered)
            a.same(old['states'], new['states'], 'value::delivered_equals_rerun::states')
    elif a.plate == 'A3':
        p = delivered / 'A3_plotted_values.csv'
        if p.exists():
            verify_manifest_hashes(a, loadjson(delivered / 'A3_provenance.json'), delivered)
            a.same(p.read_bytes(), (rerun / p.name).read_bytes(), 'value::delivered_equals_rerun::all_plotted_rows')


def run_plate(plate, script, delivered, work):
    a = Audit(plate)
    a.check(script.is_file(), 'rerun::script_exists', str(script))
    if not script.is_file():
        return a
    out = work / f'{plate}_rerun'
    log, ok = clean_rerun(a, script, out)
    if not ok:
        return a
    needed = {
        'A1': ['A1_collapse_field.png', 'A1_collapse_field_plotted_values.json', 'A1_collapse_field_caption.md'],
        'A2': ['A2_closure_animation.mp4', 'A2_closure_poster.png', 'A2_closure_values.csv', 'A2_closure_manifest.json', 'encode_a2_closure.sh'],
        'A3': ['A3_singer_ruler_atlas.png', 'A3_bose_ruler_atlas.png', 'A3_optima_ruler_atlas.png', 'A3_claim_b_first_repeat.png', 'A3_plotted_values.csv', 'A3_provenance.json'],
    }[plate]
    for name in needed:
        a.check((delivered / name).is_file(), f'delivered::{name}', str(delivered / name))
    if plate == 'A1':
        audit_a1(a, out)
    elif plate == 'A2':
        audit_a2(a, out)
    else:
        audit_a3(a, out)
    delivered_array_comparison(a, delivered, out)
    a.check(a.values_checked >= 12, 'value::at_least_12_source_comparisons', a.values_checked)
    return a


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--atlas-dir', type=Path, default=ROOT / 'results/figures/atlas')
    parser.add_argument('--workdir', type=Path, default=DEFAULT_WORK)
    parser.add_argument('--only', help='comma-separated A1,A2,A3; debugging only')
    args = parser.parse_args()
    atlas = args.atlas_dir.resolve()
    work = args.workdir.resolve()
    work.mkdir(parents=True, exist_ok=True)
    scripts = {
        'A1': atlas / 'render_a1_collapse_field.py',
        'A2': atlas / 'render_a2_closure.py',
        'A3': atlas / 'A3_ruler_atlas.py',
    }
    selected = args.only.split(',') if args.only else ['A1', 'A2', 'A3']
    results = []
    for plate in selected:
        print(f'AUDIT {plate} begin', flush=True)
        a = run_plate(plate, scripts[plate], atlas, work)
        result = {
            'plate': plate, 'status': 'PASS' if not a.failures else 'FAIL',
            'script': str(scripts[plate].relative_to(ROOT) if scripts[plate].is_relative_to(ROOT) else scripts[plate]),
            'delivered_dir': str(atlas), 'checks': a.checks,
            'hash_files_checked': a.hashes_checked, 'source_values_checked': a.values_checked,
            'mismatches': a.failures, 'media': a.media,
        }
        results.append(result)
        print(f"AUDIT {plate} {result['status']} checks={len(a.checks)} hashes={a.hashes_checked} values={a.values_checked} mismatches={len(a.failures)}", flush=True)
    if not args.only:
        # Rebuild A4 too, verify its two products byte-for-byte, and test refusal.
        rebuild = Audit('A4')
        _, rebuild_ok = clean_rerun(rebuild, atlas / 'A4_truth_plate.py', work / 'A4_rerun')
        if rebuild_ok:
            image_check(rebuild, work / 'A4_rerun/A4_truth_plate.png', 'A4_png')
            rebuild.same((atlas / 'A4_truth_plate.png').read_bytes(),
                         (work / 'A4_rerun/A4_truth_plate.png').read_bytes(),
                         'value::delivered_PNG_byte_reproduction')
            rebuild.same((atlas / 'A4_truth_plotted_values.json').read_bytes(),
                         (work / 'A4_rerun/A4_truth_plotted_values.json').read_bytes(),
                         'value::delivered_array_byte_reproduction')
            layout = loadjson(work / 'A4_rerun/A4_layout_audit.json')
            rebuild.same(0, layout['overlaps'], 'layout::zero_pairwise_text_intersections')
            rebuild.same(0, layout['clipped_count'], 'layout::zero_clipped_text')
            rebuild.same((atlas / 'A4_layout_audit.json').read_bytes(),
                         (work / 'A4_rerun/A4_layout_audit.json').read_bytes(),
                         'value::delivered_layout_byte_reproduction')
        # A4 gets the same isolation discipline without overwriting its own report.
        selfout = work / 'A4_self'
        if selfout.exists():
            shutil.rmtree(selfout)
        selfout.mkdir()
        for name in ('A4_truth_plotted_values.json', 'A4_truth_plate.png', 'A4_layout_audit.json'):
            shutil.copy2(atlas / name, selfout / name)
        selfscript = atlas / 'A4_verify_truth.py'
        proc = subprocess.run([sys.executable, str(selfscript), '--outdir', str(selfout)],
                              capture_output=True, text=True, timeout=120)
        (work / 'A4_self_verify.log').write_text(proc.stdout + proc.stderr)
        verification = loadjson(selfout / 'A4_truth_verification.json')
        status = 'PASS' if rebuild_ok and not rebuild.failures and proc.returncode == 0 and verification['status'] == 'PASS' else 'FAIL'
        checks = rebuild.checks + [{'name': 'A4_independent_verifier', 'pass': proc.returncode == 0 and verification['status'] == 'PASS',
                   'detail': f"{verification['comparison_count']} comparisons"}]
        checks += [{'name': m['check'], 'pass': False,
                    'detail': f"expected={m.get('expected')} observed={m.get('observed')}"}
                   for m in verification['mismatches']]
        results.append({
            'plate': 'A4', 'status': status,
            'script': str(selfscript.relative_to(ROOT)),
            'delivered_dir': str(atlas), 'checks': checks,
            'hash_files_checked': rebuild.hashes_checked + verification['sources_checked'],
            'source_values_checked': rebuild.values_checked + verification['comparison_count'],
            'mismatches': [c for c in checks if not c['pass']], 'media': {},
        })
        print(f"AUDIT A4 {status} sources={verification['sources_checked']} values={verification['comparison_count']}", flush=True)
    payload = {
        'format': 'A4 atlas audit v1', 'status': 'PASS' if all(r['status'] == 'PASS' for r in results) else 'FAIL',
        'atlas_dir': str(atlas), 'workdir': str(work),
        'method': 'clean rerun; all recognized and literal printed hashes; manifest hashes; full source intermediate arrays; PNG and video decoding; isolated A4 self-verification',
        'results': results,
    }
    (work / 'A4_atlas_audit.json').write_text(json.dumps(payload, indent=2) + '\n')
    lines = ['# A4 — ATLAS AUDIT', '',
             'Every generator is rerun into an isolated member-owned scratch directory. Every recognized printed SHA and every stored input/output SHA is checked against real bytes. Intermediate arrays are independently compared with source files. A missing plate or unreadable artifact is FAIL.', '']
    for r in results:
        lines += [f"## {r['plate']} — {r['status']}", '',
                  f"- Script: `{r['script']}`", f"- Hash files checked: **{r['hash_files_checked']}**",
                  f"- Source-value comparisons: **{r['source_values_checked']}**",
                  f"- Total checks: **{len(r['checks'])}**"]
        if r['plate'] == 'A4':
            layout = loadjson(work / 'A4_rerun/A4_layout_audit.json')
            params = next(x for x in layout['items'] if x['text'].startswith('R N = 7…85'))
            heading = next(x for x in layout['items'] if x['text'].startswith('01 / THE DELETION'))
            clearance = params['bounds'][1] - (heading['bounds'][1] + heading['bounds'][3])
            lines += [f"- Final-size text audit: **{layout['artist_count']} artists · {layout['clipped_count']} clipped · {layout['overlaps']} pairwise overlaps · {layout['canvas'][0]}×{layout['canvas'][1]}**",
                      f"- Parameter-to-heading clearance: **{clearance:.2f} px**."]
        lines.append('')
        if r['mismatches']:
            lines.append('| failed check | detail |'); lines.append('|---|---|')
            for m in r['mismatches']:
                lines.append(f"| `{m['name']}` | {m['detail'].replace('|', '/')} |")
        else:
            lines.append('No mismatches. The ≥12 plotted-value requirement is met.')
        lines.append('')
    lines += ['NEEDS: Rerun this auditor after any generator or source change; do not promote a plate carrying a named FAIL.',
              'FOR THE OWNER: This report distinguishes reproducibility, input identity and source-value correctness; it does not convert finite computation into an asymptotic theorem.']
    (work / 'A4_atlas_audit.md').write_text('\n'.join(lines) + '\n')
    print('REPORT', work / 'A4_atlas_audit.md')
    raise SystemExit(0 if all(r['status'] == 'PASS' for r in results) else 1)


if __name__ == '__main__':
    main()
