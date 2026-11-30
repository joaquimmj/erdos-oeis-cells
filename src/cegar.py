#!/usr/bin/env python3
"""Lazy constraint loop for #301 (A390394), where listing every forbidden {a} ∪ B up front is too expensive.

usage: python3 src/cegar.py n v --solver /path/to/cadical [--contain-n] [--init-size K]

Loop: start from the supports of size <= K+1 (default K=3: 1/a = 1/b+1/c+1/d at most), solve, decode the model,
search it for a violated relation with `find_violation`, add that support, repeat.
- SAT with no violation  -> valid set of size v, re-checked by verify.check_301 (independent code).
- UNSAT                  -> a(n) <= v-1, because every clause added is a genuine forbidden support. The final
  UNSAT must be re-run on the last CNF with a DRAT proof and drat-trim (the script writes it to cegar_final.cnf).
Each added support is written to cegar_supports.txt so the run can be audited and resumed (--extra in gen_cnf.py).
"""
import os, subprocess, sys
from fractions import Fraction
sys.path.insert(0, os.path.dirname(__file__))
from gen_cnf import build, write
from verify import check_301

def small_supports(n, maxB):
    """All {a} ∪ B, |B| in [2, maxB], 1/a = sum 1/b (exact, bounded-depth DFS)."""
    out = []
    for a in range(1, n + 1):
        t = Fraction(1, a)
        cand = list(range(a + 1, n + 1))
        def dfs(i, s, ch):
            if s == t and len(ch) >= 2:
                out.append(tuple(sorted([a] + ch))); return
            if len(ch) == maxB or i == len(cand) or s >= t:
                return
            # bound: the remaining slots can add at most (maxB - len(ch)) / cand[i]
            if s + Fraction(maxB - len(ch), cand[i]) < t:
                return
            for j in range(i, len(cand)):
                ns = s + Fraction(1, cand[j])
                if ns <= t:
                    ch.append(cand[j]); dfs(j + 1, ns, ch); ch.pop()
        dfs(0, Fraction(0), [])
    return out

def _vp(x, p):
    e = 0
    while x % p == 0:
        x //= p; e += 1
    return e

def _prune(U):
    """Drop elements that lie in no zero signed sum of reciprocals inside U: if x is the only element of U with the
    maximal p-adic valuation e >= 1 for some prime p | x, then v_p of any sum containing 1/x is -e, never 0."""
    U = set(U)
    while True:
        drop = set()
        for x in U:
            m, p = x, 2
            while m > 1:
                if p * p > m:
                    p = m
                if m % p == 0:
                    e = _vp(x, p)
                    if all(_vp(y, p) < e for y in U if y != x):
                        drop.add(x); break
                    while m % p == 0:
                        m //= p
                p += 1
        if not drop:
            return U
        U -= drop

def find_violation(S):
    """Return one {a} ∪ B ⊆ S with 1/a = sum_{b in B} 1/b, |B| >= 2, or None.
    Exact: p-adic pruning, then meet-in-the-middle on the integers L/b (L = lcm of the pruned set)."""
    from math import lcm
    S = sorted(S)
    for a in S:
        U = _prune([a] + [b for b in S if b > a])
        if a not in U:
            continue
        cand = sorted(U - {a})
        L = lcm(*U)
        w, T = [L // b for b in cand], L // a
        h = len(cand) // 2
        left = {0: ()}
        for i in range(h):
            for s0, ch in list(left.items()):
                left.setdefault(s0 + w[i], ch + (cand[i],))
        right = {0: ()}
        for i in range(h, len(cand)):
            for s0, ch in list(right.items()):
                right.setdefault(s0 + w[i], ch + (cand[i],))
        for s0, ch in right.items():
            if T - s0 in left:
                B = left[T - s0] + ch      # |B| >= 2 automatically: 1/a = 1/b forces b = a
                return (a,) + tuple(sorted(B))
    return None

def main():
    a = sys.argv[1:]
    n, v = int(a[0]), int(a[1])
    solver = a[a.index("--solver") + 1]
    K = int(a[a.index("--init-size") + 1]) if "--init-size" in a else 3
    sups = small_supports(n, K)
    print(f"initial supports (|B| <= {K}): {len(sups)}", flush=True)
    it = 0
    while True:
        it += 1
        cl, nv = build("301", n, v, "--contain-n" in a, supports=sups)
        with open("cegar_final.cnf", "w") as f:
            write(cl, nv, f, f"301 n={n} v={v} iteration {it}")
        r = subprocess.run([solver] + (["--modelalllits=true"] if os.path.basename(solver) == "cadical" else [])
                           + ["cegar_final.cnf"], capture_output=True, text=True)  # cadical omits don't-care vars otherwise
        if "s UNSATISFIABLE" in r.stdout:
            print(f"UNSAT after {it} iterations, {len(sups)} supports. Re-run cegar_final.cnf with a DRAT proof.")
            return
        if "s SATISFIABLE" not in r.stdout:
            sys.exit("solver gave no verdict")
        model = set()
        for line in r.stdout.splitlines():
            if line.startswith("v "):
                model.update(int(t) for t in line.split()[1:] if 0 < int(t) <= n)
        assert len(model) >= v, f"model decodes to {len(model)} < {v} elements"
        bad = find_violation(model)
        if bad is None:
            assert check_301(model, n) is None, "independent checker disagrees!"
            print(f"SAT: valid set of size {len(model)}:", sorted(model))
            with open(f"witness_301_n{n}.txt", "w") as f:
                f.write(" ".join(map(str, sorted(model))) + "\n")
            return
        sups.append(bad)
        with open("cegar_supports.txt", "a") as f:
            f.write(" ".join(map(str, bad)) + "\n")
        if it % 20 == 0:
            print(f"iteration {it}: {len(sups)} supports", flush=True)

if __name__ == "__main__":
    main()
