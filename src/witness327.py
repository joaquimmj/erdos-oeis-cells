#!/usr/bin/env python3
# usage (from the repo root): python3 src/witness327.py n target
# Witness search for #327 at n with target a(n-1)+1 (or a(n) itself with --exact): exact reductions
# (pendant/isolated -> take; N[u] ⊆ N[v] -> drop v) on the component of n, then SAT on the kernel.
# The final set is re-checked by verify.check_327, so the reductions need no trust.
import sys, time
sys.path.insert(0, 'src')
from comp327 import components, mis, solve
from verify import check_327
SOL = '../tools/cadical/build/cadical'
n, target = int(sys.argv[1]), int(sys.argv[2])
comps, adj0 = components(n)
C = next(c for c in comps if n in c)
W = []
for c in comps:
    if c is not C:
        W += c if len(c) == 1 else mis(c, adj0, SOL)
adj = {x: set(adj0[x]) for x in C}
taken = []
def remove(x):
    for y in adj.pop(x): adj[y].discard(x)
changed = True
while changed:
    changed = False
    for v in list(adj):
        if v not in adj: continue
        if len(adj[v]) <= 1:
            taken.append(v)
            for y in list(adj[v]): remove(y)
            remove(v); changed = True; continue
        for u in list(adj[v]):
            if (adj[u] | {u}) <= (adj[v] | {v}):
                remove(v); changed = True; break
K = sorted(adj)
k = target - len(W) - len(taken)
print(f"n={n}: others {len(W)}, |C|={len(C)}, taken {len(taken)}, kernel {len(K)}, need IS >= {k} in kernel", flush=True)
t = time.time(); S = solve(K, adj, k, SOL)
print(f"  {'SAT' if S else 'UNSAT'} in {time.time()-t:.0f}s", flush=True)
if S:
    F = sorted(W + taken + S)
    assert len(F) >= target and check_327(set(F), n) is None
    open(f'witnesses/327-n{n}.txt', 'w').write(' '.join(map(str, F)) + '\n')
    print(f"  witness of size {len(F)} -> witnesses/327-n{n}.txt")
