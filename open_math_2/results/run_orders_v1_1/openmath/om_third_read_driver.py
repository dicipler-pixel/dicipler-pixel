#!/usr/bin/env python3
"""Open Math driver for ORDER 4.2: runs the team's third_read.js under QuickJS.
New file (house rule: post new files only). The team script is loaded byte-for-byte;
the only shims are process.argv / console.log / print. Faithful runtime substitution:
no node in this VM (documented in REPLAYS_OPENMATH_v1.md)."""
import sys, json, time
import quickjs

import os
src = open(os.path.join(os.path.dirname(__file__),'..','staged','third_read.js'), encoding='utf-8').read()

def run(min_d, max_d):
    ctx = quickjs.Context()
    out = []
    ctx.add_callable('console_log', lambda *a: out.append(' '.join(str(x) for x in a)))
    ctx.eval("var console={log:console_log}; var globalThis=globalThis;")
    ctx.eval(f"var process={{argv:['node','third_read.js','{min_d}','{max_d}']}};")
    # Array.prototype.at shim (same shim m2 needed for the v1 engine on this QuickJS)
    ctx.eval("if(!Array.prototype.at){Object.defineProperty(Array.prototype,'at',{value:function(n){n=Math.trunc(n)||0;if(n<0)n+=this.length;if(n<0||n>=this.length)return undefined;return this[n];},writable:true,configurable:true});}")
    t0 = time.time()
    ctx.eval(src)
    res = json.loads(out[0]) if out else None
    return res, time.time() - t0

if __name__ == '__main__':
    exp1 = dict(total=1462, diff=7, base=35, step=42, oracle=21057)
    exp2 = dict(total=16366, some=3840, baseSome=2548, step=4681, base=3083, diff=1428, oracle=572444)
    r1, t1 = run(18, 24)
    print('RUN1 third_read.js (default 18..24):', json.dumps(r1, sort_keys=True))
    print('  wall %.1fs; expected:' % t1, json.dumps(exp1, sort_keys=True))
    ok1 = r1 is not None and all(r1.get(k) == v for k, v in exp1.items())
    print('  RUN1', 'MATCH' if ok1 else 'MISMATCH')
    r2, t2 = run(25, 31)
    print('RUN2 third_read.js 25 31:', json.dumps({k: v for k, v in r2.items() if k != 'example'}, sort_keys=True))
    print('  wall %.1fs; expected:' % t2, json.dumps(exp2, sort_keys=True))
    ok2 = r2 is not None and all(r2.get(k) == v for k, v in exp2.items())
    print('  RUN2', 'MATCH' if ok2 else 'MISMATCH')
    print('VERDICT:', 'BOTH MATCH' if (ok1 and ok2) else 'CHECK FAILURES ABOVE')
