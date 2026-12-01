#!/usr/bin/env python3
"""Independent A4 value/provenance verification; does not import the renderer."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def read_csv(path, delimiter=','):
    with Path(path).open(newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--outdir', type=Path, default=ROOT / 'results/figures/atlas')
    a = ap.parse_args()
    out = a.outdir.resolve()
    sidecar = out / 'A4_truth_plotted_values.json'
    d = json.loads(sidecar.read_text())
    sources = {r['key']: ROOT / r['path'] for r in d['sources']}
    checks, mismatches = [], []

    def check(ok, name, expected=None, observed=None):
        checks.append(name)
        if not ok:
            mismatches.append({'check': name, 'expected': expected, 'observed': observed})

    def close(x, y, tol=1e-12):
        return math.isclose(float(x), float(y), rel_tol=tol, abs_tol=tol)

    for r in d['sources']:
        real = sources[r['key']]
        check(real.is_file(), f"exists::{r['path']}")
        if real.is_file():
            actual = digest(real)
            check(actual == r['sha256'], f"sha::{r['path']}", r['sha256'], actual)
            check(real.stat().st_size == r['bytes'], f"bytes::{r['path']}", r['bytes'], real.stat().st_size)

    # Eight GAP-09 rows, all plotted coordinates and both displayed laws.
    gap = {r['fiber']: r for r in read_csv(sources['gap09'])}
    pre = (sources['predeclared']).read_text()
    frozen = tuple(map(float, re.search(r'pairs_to_empty\s*=\s*([0-9.]+)\s*\+\s*([0-9.]+)\s*\*\s*log10\(candidates_M\)', pre).groups()))
    err = (sources['erratum']).read_text()
    post = tuple(map(float, re.search(r'pairs\s*=\s*([0-9.]+)\s*\+\s*([0-9.]+)·log10\(candidates_M\)', err).groups()))
    check(tuple(d['size_law']['frozen_ab']) == frozen, 'law::frozen', frozen, d['size_law']['frozen_ab'])
    check(tuple(d['size_law']['posthoc_ab']) == post, 'law::posthoc', post, d['size_law']['posthoc_ab'])
    check(len(d['size_law']['fibers']) == len(gap) == 8, 'gap09::row_count', 8, len(gap))
    for f in d['size_law']['fibers']:
        key = f['fiber']; src = gap[key]; z = math.log10(int(src['candidates']) / 1e6)
        fc = frozen[0] + frozen[1] * z
        pc = post[0] + post[1] * z
        check(f['candidates'] == int(src['candidates']), f'gap09::{key}::candidates', src['candidates'], f['candidates'])
        check(f['pairs'] == int(src['pairs_to_empty']), f'gap09::{key}::pairs', src['pairs_to_empty'], f['pairs'])
        check(close(f['candidates_M'], int(src['candidates']) / 1e6), f'gap09::{key}::x')
        check(close(f['frozen_curve'], fc), f'gap09::{key}::frozen_curve', fc, f['frozen_curve'])
        check(close(f['corrected_curve'], pc), f'gap09::{key}::posthoc_curve', pc, f['corrected_curve'])
        check(close(f['corrected_E'], int(src['pairs_to_empty']) - pc), f'gap09::{key}::posthoc_E')
        check(close(f['filed_prediction'], float(src['prediction'])), f'gap09::{key}::filed_prediction')
        check(close(f['filed_E'], float(src['E'])), f'gap09::{key}::filed_E')
        check(abs(fc - float(src['prediction'])) <= 0.051, f'gap09::{key}::rounding_prediction')
        check(abs(int(src['pairs_to_empty']) - fc - float(src['E'])) <= 0.006, f'gap09::{key}::rounding_E')
        check(f['below_frozen_plus_2'] == (int(src['pairs_to_empty']) < fc + 2), f'gap09::{key}::plus2')

    # Full 79-cell arrays, independently joined to the accepted half-cap file.
    rc = {int(r['N']): r for r in read_csv(sources['r_census'], '\t')}
    hc = {int(r['N']): r for r in read_csv(sources['half_cap'])}
    check(len(d['r_census']) == len(rc) == len(hc) == 79, 'census::row_count', 79, len(rc))
    for r in d['r_census']:
        n = r['N']; src = rc[n]; hh = hc[n]
        wk = len([v for v in src['witness'].split(',') if v])
        check(r['R'] == int(src['R']), f'census::{n}::R', src['R'], r['R'])
        check(r['support'] == int(src['canonical_k>=3']), f'census::{n}::support', src['canonical_k>=3'], r['support'])
        check(r['witness_k'] == wk, f'census::{n}::witness_k', wk, r['witness_k'])
        check(r['h'] == int(hh['h']), f'census::{n}::h', hh['h'], r['h'])
        check(r['half_upper'] == int(hh['half_upper']), f'census::{n}::cap', hh['half_upper'], r['half_upper'])
        check(r['R'] == int(hh['R_accepted']), f'census::{n}::cross_file_R')
        check(r['R'] <= r['half_upper'], f'census::{n}::cap_holds')
        check(close(r['R_over_sqrtN'], int(src['R']) / math.sqrt(n)), f'census::{n}::normalized_R')
        check(close(r['half_over_sqrtN'], int(hh['half_upper']) / math.sqrt(n)), f'census::{n}::normalized_cap')

    # Singer maxima and support cut counts.
    sa = read_csv(sources['singer_all']); se = {int(r['q']): r for r in read_csv(sources['singer_extrema'])}
    check(len(sa) == 397, 'singer::all_cut_count', 397, len(sa))
    check(len(d['singer']) == len(se) == 16, 'singer::family_count', 16, len(se))
    for r in d['singer']:
        q = r['q']; src = se[q]
        check(r['N'] == int(src['max_rho_N']), f'singer::{q}::N', src['max_rho_N'], r['N'])
        check(r['rho'] == int(src['max_rho']), f'singer::{q}::rho', src['max_rho'], r['rho'])
        support = sum(int(x['rho']) == int(src['max_rho']) and x['solver_status'] == 'OPTIMAL' for x in sa if int(x['q']) == q)
        check(r['support_cuts'] == support, f'singer::{q}::support', support, r['support_cuts'])
        check(close(r['rho_over_sqrtN'], r['rho'] / math.sqrt(r['N'])), f'singer::{q}::normalized')

    # Bose emits every maximizing N, without choosing or inventing one coordinate.
    be = {int(r['q']): r for r in read_csv(sources['bose_extrema'])}
    expected_bose = []
    for q, src in be.items():
        support = len([v for v in src['maximizer_rulers'].split('|') if v.strip()])
        for n in map(int, src['maximizer_N'].split()):
            expected_bose.append((q, n, int(src['max_rho_all_gaps']), support))
    observed_bose = [(r['q'], r['N'], r['rho'], r['support_rulers']) for r in d['bose']]
    check(observed_bose == expected_bose, 'bose::entire_N_rho_support_array', expected_bose, observed_bose)
    for r in d['bose']:
        check(close(r['rho_over_sqrtN'], r['rho'] / math.sqrt(r['N'])), f"bose::{r['q']}::{r['N']}::normalized")

    # S9 variant field, exact eligible-region arithmetic, and overlap multiplicities.
    cert = json.loads((sources['s9_certificate']).read_text())
    replay = json.loads((sources['s9_replay']).read_text())
    H = int(cert['m']) * int(cert['h'])
    raw = replay['finite_rulers']
    variants = d['s9']['variants']
    check(len(variants) == len(raw) == 48, 's9::variant_count', 48, len(raw))
    expected_counts = Counter()
    for i, (r, src) in enumerate(zip(variants, raw)):
        adv = src['POST_HOC_adversarial_allocation']
        majority = int(adv['majority_count'])
        eligible = math.comb(majority, 2) >= H - 1 and int(src['rad']) <= H - 1
        check(r['family'] == src['family'] and r['variant'] == src['variant'], f's9::{i}::identity')
        check(r['r_majority'] == majority and r['H'] == H, f's9::{i}::coordinates')
        check(r['rad'] == int(src['rad']), f's9::{i}::radius')
        check(r['constructed'] == bool(adv['constructed']) == eligible, f's9::{i}::eligible', eligible, r['constructed'])
        check(r['boundary_H'] == math.comb(majority, 2) + 1, f's9::{i}::boundary')
        expected_counts[(majority, eligible)] += 1
    for r in variants:
        check(r['support_variants'] == expected_counts[(r['r_majority'], r['constructed'])], 's9::support_multiplicity')
    check(d['s9']['constructed_count'] == sum(bool(x['POST_HOC_adversarial_allocation']['constructed']) for x in raw) == 10,
          's9::constructed_count', 10, d['s9']['constructed_count'])

    # C1 exact counts and the independently parsed frozen tolerance.
    gate = (sources['c1_gate']).read_text()
    tolerance = int(re.search(r'within plus or minus (\d+) per 512', gate).group(1))
    check(d['c1']['tolerance'] == tolerance, 'c1::tolerance', tolerance, d['c1']['tolerance'])
    raw_c1 = []
    for line in (sources['c1']).read_text().splitlines():
        m = re.match(r'C1 (V0|V1|V3|V5o).*expected (\d+)/512 got (\d+)/512 (PASS|FAIL)', line)
        if m:
            raw_c1.append({'variant': m.group(1), 'expected': int(m.group(2)), 'observed': int(m.group(3)),
                           'status': m.group(4), 'denominator': 512})
    check(d['c1']['variants'] == raw_c1, 'c1::entire_raw_array', raw_c1, d['c1']['variants'])
    for r in raw_c1:
        expected = 'PASS' if abs(r['observed'] - r['expected']) <= tolerance else 'FAIL'
        check(r['status'] == expected, f"c1::{r['variant']}::gate", expected, r['status'])

    # Remaining headline/parameter values are independently recomputed as well.
    n = d['r_census']
    par = d['parameters']
    check(par['candidate_min'] == min(int(x['candidates']) for x in gap.values()), 'parameters::candidate_min')
    check(par['candidate_max'] == max(int(x['candidates']) for x in gap.values()), 'parameters::candidate_max')
    check(par['pair_slots'] == sum(k.startswith('after_') for k in next(iter(gap.values()))), 'parameters::pair_slots')
    dim = re.search(r'Marks k=(\d+), test fibers at D=(\d+)', pre)
    check((par['k'], par['D']) == tuple(map(int, dim.groups())), 'parameters::k_D')
    ad = read_csv(sources['adaptive'])
    fs = [int(x['fixed_scan_passes']) for x in ad]; aa = [int(x['adaptive_scan_passes']) for x in ad]
    check((par['fixed_scan_min'], par['fixed_scan_max']) == (min(fs), max(fs)), 'parameters::fixed_scan_range')
    check((par['adaptive_scan_min'], par['adaptive_scan_max']) == (min(aa), max(aa)), 'parameters::adaptive_scan_range')
    check(par['engine_sha_prefix'] == digest(sources['closure_engine'])[:12], 'parameters::engine_prefix')
    board = (sources['r_band_scope']).read_text()
    band = tuple(map(float, re.search(r'R between ≈([0-9.]+)–([0-9.]+)√N', board).groups()))
    check(tuple(d['measurement_band']) == band, 'R::declared_measurement_band', band, d['measurement_band'])
    q = max(set(se) & set(be)); sr = se[q]; br = be[q]
    check(d['hero']['q'] == q, 'hero::q', q, d['hero']['q'])
    check(d['hero']['deletions'] == int(sr['max_rho']) == int(br['max_rho_all_gaps']), 'hero::deletions')
    check(d['hero']['singer_N'] == int(sr['max_rho_N']), 'hero::singer_N')
    check(d['hero']['bose_N'] == min(map(int, br['maximizer_N'].split())), 'hero::bose_N')
    ties = [int(x['N']) for x in sa if int(x['q']) == q and int(x['rho']) == int(sr['max_rho'])]
    check(d['hero']['singer_ties'] == ties, 'hero::singer_ties', ties, d['hero']['singer_ties'])

    png = out / 'A4_truth_plate.png'
    if png.exists():
        with Image.open(png) as im:
            check(im.size == (1080, 1350), 'png::dimensions', (1080, 1350), im.size)
            rgba = im.convert('RGBA')
            check(all(v == 255 for v in rgba.getchannel('A').getextrema()), 'png::opaque_alpha')
    else:
        check(False, 'png::exists')

    layout_path = out / 'A4_layout_audit.json'
    check(layout_path.is_file(), 'layout::report_exists')
    if layout_path.is_file():
        layout = json.loads(layout_path.read_text())
        check(layout['canvas'] == [1080, 1350], 'layout::canvas', [1080, 1350], layout['canvas'])
        check(layout['overlaps'] == 0, 'layout::zero_pairwise_text_intersections', 0, layout['overlaps'])
        check(layout['clipped_count'] == 0, 'layout::zero_clipped_text', 0, layout['clipped_count'])
        check(layout['artist_count'] == len(layout['items']) > 0, 'layout::all_artists_counted')

    report = {
        'plate': 'A4', 'status': 'PASS' if not mismatches else 'FAIL',
        'sidecar': str(sidecar), 'sources_checked': len(d['sources']),
        'comparison_count': len(checks), 'mismatches': mismatches,
        'scope': 'Independent provenance, full plotted arrays, arithmetic, and PNG format check. This is not a re-proof of the supplied R/S9 certificates.',
    }
    (out / 'A4_truth_verification.json').write_text(json.dumps(report, indent=2) + '\n')
    print(f"A4_VERIFY sources={len(d['sources'])} comparisons={len(checks)} mismatches={len(mismatches)} status={report['status']}")
    for m in mismatches[:40]:
        print('MISMATCH', json.dumps(m))
    print('A4_VERIFY minimum12_requirement=', 'PASS' if len(checks) >= 12 and not mismatches else 'FAIL')
    raise SystemExit(0 if not mismatches else 1)


if __name__ == '__main__':
    main()
