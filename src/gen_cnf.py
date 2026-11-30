#!/usr/bin/env python3
"""DIMACS CNF: is there S ⊆ {1..n}, |S| >= v, containing no forbidden support?

usage: python3 src/gen_cnf.py PROBLEM n v [--contain-n] [--extra FILE] > inst.cnf
  --contain-n : add the unit clause x_n. Sound when v = a(n-1)+1: a set of that size inside {1..n-1} would
                contradict a(n-1), so it must contain n. (Makes the instance much smaller in practice.)
  --extra FILE: additional forbidden supports, one per line (used by cegar.py for #301).
Variables 1..n are the numbers themselves. Cardinality: Sinz sequential counter on the negations
(at most n - v numbers left out).
SAT  -> a valid set of size v (check it with verify.py); UNSAT + checked DRAT -> a(n) <= v-1.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from problems import SUPPORTS

def at_most(lits, k, nxt):
    """Sinz: sum(lits) <= k. Returns (clauses, next free var)."""
    cl, n = [], len(lits)
    if k >= n:
        return cl, nxt
    if k == 0:
        return [[-l] for l in lits], nxt
    s = [[0] * k for _ in range(n - 1)]
    for i in range(n - 1):
        for j in range(k):
            s[i][j] = nxt; nxt += 1
    cl.append([-lits[0], s[0][0]])
    for j in range(1, k):
        cl.append([-s[0][j]])
    for i in range(1, n - 1):
        cl.append([-lits[i], s[i][0]])
        cl.append([-s[i - 1][0], s[i][0]])
        for j in range(1, k):
            cl.append([-lits[i], -s[i - 1][j - 1], s[i][j]])
            cl.append([-s[i - 1][j], s[i][j]])
        cl.append([-lits[i], -s[i - 1][k - 1]])
    cl.append([-lits[n - 1], -s[n - 2][k - 1]])
    return cl, nxt

def build(problem, n, v, contain_n=False, extra=(), supports=None):
    sups = list(supports if supports is not None else SUPPORTS[problem](n)) + list(extra)
    cl = [[-x for x in sorted(set(s))] for s in sups if max(s) <= n]
    if contain_n:
        cl.append([n])
    card, nxt = at_most([-x for x in range(1, n + 1)], n - v, n + 1)
    return cl + card, nxt - 1

def write(cl, nv, out, comment):
    out.write(f"c {comment}\np cnf {nv} {len(cl)}\n")
    for c in cl:
        out.write(" ".join(map(str, c)) + " 0\n")

def main():
    a = sys.argv[1:]
    prob, n, v = a[0], int(a[1]), int(a[2])
    extra = []
    if "--extra" in a:
        for line in open(a[a.index("--extra") + 1]):
            if line.strip() and not line.startswith("#"):
                extra.append(tuple(int(t) for t in line.split()))
    cl, nv = build(prob, n, v, "--contain-n" in a, extra)
    write(cl, nv, sys.stdout, f"problem {prob} n={n} v={v} contain_n={'--contain-n' in a}")

if __name__ == "__main__":
    main()
