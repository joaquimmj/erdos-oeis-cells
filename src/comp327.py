#!/usr/bin/env python3
"""#327 (A384927) by components of the conflict graph G_n (vertices 1..n, edge {a,b} iff (a+b) | ab).

a(n) = max independent set of G_n = sum over components of their MIS. Going from n-1 to n only the component C of n
changes (edges between numbers < n do not depend on n), so  a(n) - a(n-1) = MIS(C) - MIS(C - n)  in {0, 1}.

usage:
  comp327.py info n                      sizes of C and of C - n
  comp327.py cnf n k [--without-n] > f   CNF "an independent set of size >= k in C (or C - n)"; variables are the
                                         vertices of C in increasing order, 1..|C| (the map is in a 'c map' line)
  comp327.py total n                     a(n) = sum of MIS over all components, each component's MIS found by
                                         SAT (CaDiCaL path in $SOLVER); slow for the giant component
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from problems import supports_327
from gen_cnf import build, write

def components(n):
    E = supports_327(n)
    adj = {x: set() for x in range(1, n + 1)}
    for a, b in E:
        adj[a].add(b); adj[b].add(a)
    seen, comps = set(), []
    for s in range(1, n + 1):
        if s in seen:
            continue
        st, c = [s], []
        seen.add(s)
        while st:
            x = st.pop(); c.append(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y); st.append(y)
        comps.append(sorted(c))
    return comps, adj

def comp_of(n, without_n=False):
    comps, adj = components(n)
    C = next(c for c in comps if n in c)
    if without_n:
        C = [x for x in C if x != n]
    return C, adj

def cnf(C, adj, k):
    idx = {x: i + 1 for i, x in enumerate(C)}
    edges = [(idx[a], idx[b]) for a in C for b in adj[a] if a < b and b in idx]
    return build("327", len(C), k, supports=edges)

def solve(C, adj, k, solver):
    cl, nv = cnf(C, adj, k)
    r = subprocess.run([solver, "-q", "--modelalllits=true"], input="p cnf %d %d\n" % (nv, len(cl)) +
                       "".join(" ".join(map(str, c)) + " 0\n" for c in cl), capture_output=True, text=True)
    if "s UNSATISFIABLE" in r.stdout:
        return None
    pos = {int(t) for l in r.stdout.splitlines() if l.startswith("v ") for t in l.split()[1:] if int(t) > 0}
    return [x for i, x in enumerate(C) if i + 1 in pos]

def mis(C, adj, solver):
    """Exact MIS of one component: greedy lower bound, then SAT for lb+1, lb+2, ... until UNSAT."""
    best, left = [], set(C)
    while left:                                   # min-degree greedy
        x = min(left, key=lambda y: (len(adj[y] & left), y))
        best.append(x); left -= adj[x] | {x}
    while True:
        S = solve(C, adj, len(best) + 1, solver)
        if S is None:
            return best
        best = S

def main():
    a = sys.argv[1:]
    n = int(a[1])
    if a[0] == "info":
        C, _ = comp_of(n); print(f"n={n}: |C|={len(C)}, |C-n|={len(C) - 1}")
    elif a[0] == "cnf":
        C, adj = comp_of(n, "--without-n" in a)
        cl, nv = cnf(C, adj, int(a[2]))
        print("c map " + " ".join(map(str, C)))
        write(cl, nv, sys.stdout, f"327 component of {n}{' minus n' if '--without-n' in a else ''}, IS >= {a[2]}")
    elif a[0] == "total":
        solver = os.environ.get("SOLVER", "../tools/cadical/build/cadical")
        comps, adj = components(n)
        tot = 0
        for c in comps:
            m = 1 if len(c) == 1 else len(mis(c, adj, solver))
            tot += m
            if len(c) > 50:
                print(f"component of size {len(c)} (min {c[0]}): MIS = {m}", flush=True)
        print(f"a({n}) = {tot}")

if __name__ == "__main__":
    main()
