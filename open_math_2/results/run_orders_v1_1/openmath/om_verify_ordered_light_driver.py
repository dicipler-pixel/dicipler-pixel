#!/usr/bin/env python3
"""Open Math driver for ORDER 4.3: runs the team's verify_ordered_light_v1_1.js under QuickJS.
New file (house rule: post new files only). The team harness is loaded byte-for-byte; the only
changes are runtime shims applied in memory at load time and disclosed here:
  require('fs')   -> reads the staged Face_Lab_Ordered_Light_v1_1.html from this directory's ../staged
  require('vm')   -> createContext returns the object; runInContext injects its entries as globals, then evals
  require('node:assert/strict') -> JS-side match/equal/deepEqual shims that throw on failure
  clearTimeout/setTimeout -> no-ops (no timers in QuickJS)
  Array.prototype.at shim (the same shim the v1 audit needed on this QuickJS build)
Node is not installed in this VM; the substitution is documented in REPLAYS_OPENMATH_v1.md."""
import os, re, sys, json
import quickjs

here = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(here, '..', 'staged', 'Face_Lab_Ordered_Light_v1_1.html'), encoding='utf-8').read()
harness = open(os.path.join(here, '..', 'staged', 'verify_ordered_light_v1_1.js'), encoding='utf-8').read()

ctx = quickjs.Context()
logs = []
def _log(*a):
    logs.append(' '.join(x if isinstance(x,str) else '<obj>' for x in a))
ctx.add_callable('console_log', _log)
ctx.add_callable('__json_str', lambda o: o if isinstance(o,str) else None)
ctx.add_callable('py_read_file', lambda p: html)
ctx.eval("""
var console={log:function(){var s='';for(var i=0;i<arguments.length;i++){var a=arguments[i];s+=(i?' ':'')+(typeof a==='object'?JSON.stringify(a):String(a));}console_log(s);}};
if(!Array.prototype.at){Object.defineProperty(Array.prototype,'at',{value:function(n){n=Math.trunc(n)||0;if(n<0)n+=this.length;if(n<0||n>=this.length)return undefined;return this[n];},writable:true,configurable:true});}
var __fs={readFileSync:function(p){return py_read_file(p);}};
var __lastctx=null;
var __vm={createContext:function(o){__lastctx=o;return new Proxy({},{get:function(t,k){if(k in o)return o[k];return globalThis[k];},has:function(t,k){return true;}});},runInContext:function(src,c){var src0=(__lastctx&&c&&typeof c==='object')?src:src;for(var k in (__lastctx||c)){globalThis[k]=(__lastctx||c)[k];} (0,eval)(src);}};
var __assert=function(v){if(!v)throw new Error('assert failed (falsy value)');};
__assert.match=function(s,re){if(!re.test(s))throw new Error('assert.match failed: '+re+' against '+String(s).slice(0,200));};
__assert.equal=function(a,b){if(a!=b)throw new Error('assert.equal failed: '+String(a).slice(0,200)+' != '+String(b).slice(0,200));};
__assert.deepEqual=function(a,b){var x=JSON.stringify(a),y=JSON.stringify(b);if(x!==y)throw new Error('assert.deepEqual failed: '+x.slice(0,200)+' vs '+y.slice(0,200));};
function require(name){
  if(name==='fs')return __fs;
  if(name==='vm')return __vm;
  return __assert;
}
var clearTimeout=function(){}, setTimeout=function(){return 0;};
""")
# runInContext uses (0,eval)(src) — indirect eval executes in global scope.
# The harness source itself must therefore be evaluated in global scope too.
res = ctx.eval(harness + "\n;'__DONE__'")
print("harness completed:", res == '__DONE__' or res)
print("stdout:", logs[-1] if logs else "(none)")
try:
    parsed = json.loads(logs[-1])
    print("parsed:", json.dumps(parsed, sort_keys=True))
    print("DOMHarness:", parsed.get('DOMHarness'))
except Exception as e:
    print("note: last log line is not JSON:", e)
