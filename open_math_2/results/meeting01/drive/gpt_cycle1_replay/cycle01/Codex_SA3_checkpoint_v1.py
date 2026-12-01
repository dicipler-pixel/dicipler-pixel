# SCRIPT: Codex_SA3_checkpoint_v1
# Resume through the first uncertified diameter, reporting a bracket only
# after all earlier exact support/dual receipts replay without error.
from pathlib import Path
import contextlib,io
from Codex_SA3_support_v1 import reduce
from Codex_SA3_dual_replay_v1 import replay
from Codex_SA3_k8_integral_v1 import find
root=Path(__file__).resolve().parent
d=7
while d<=34:
    bridge=next((p for suffix in ['symmetric','interior','full','sep'] if (p:=root/'sa_cert'/f'k8_D{d}_sa3_{suffix}.json').exists()),None)
    if bridge is not None:
        replay(d,bridge)
    else:
        ok,_=reduce(8,d)
        if ok:break
        print(d,'support exclusion checked')
    d+=1
assert find(8,34) is not None
print('k=8 local SA level 3 interval',d,34)
