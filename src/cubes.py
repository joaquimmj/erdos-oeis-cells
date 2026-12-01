#!/usr/bin/env python3
"""Split a gen_cnf.py instance into 2^k cubes over k chosen number-variables (full binary split).

usage: python3 src/cubes.py PROBLEM n v "x1,x2,...,xk" i [--contain-n] > cube_i.cnf     (0 <= i < 2^k)
Cube i fixes x_j in S iff bit j of i is 1 (unit clauses appended to the base CNF).
The 2^k cubes are all sign patterns of the same k variables, so they cover every assignment:
base UNSAT  <=>  every cube_i.cnf UNSAT. Each cube gets its own DRAT proof (checked against cube_i.cnf).
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen_cnf import build, write

def cube(problem, n, v, xs, i, contain_n):
    cl, nv = build(problem, n, v, contain_n)
    return cl + [[x if i >> j & 1 else -x] for j, x in enumerate(xs)], nv

if __name__ == "__main__":
    a = sys.argv[1:]
    xs = [int(x) for x in a[3].split(",")]
    i = int(a[4])
    assert 0 <= i < 2 ** len(xs) and len(set(xs)) == len(xs)
    cl, nv = cube(a[0], int(a[1]), int(a[2]), xs, i, "--contain-n" in a)
    write(cl, nv, sys.stdout, f"{a[0]} n={a[1]} v={a[2]} cube {i} of 2^{len(xs)} over {a[3]}")
