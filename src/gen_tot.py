#!/usr/bin/env python3
"""#1062 CNF with exactly the constraints of gen_cnf.py (one fork clause per a|b, a|c, a<b<c, plus |S| >= v), but
|S| >= v is encoded by a totalizer whose tree follows the 3-smooth classes of [1..n]:
every k <= n is uniquely m * 2^i * 3^j with gcd(m, 6) = 1, so [1..n] is the disjoint union of
C_m = m * {2^i 3^j <= n/m}. Leaves (the numbers) are merged inside each class first, then the classes are merged.
On the hard cells this makes the solver orders of magnitude faster (a 3-smooth class is a copy of a small grid, whose
fork-free bound the solver learns on that class's totalizer outputs). No unit x_n, no earlier term a(k) is used.

usage: python3 src/gen_tot.py n v > f.cnf
Totalizer (at-least direction): node output r_k (k = 1..min(size, v)) stands for "at least k leaves below are true";
clauses -r_k | A_{i+1} | B_{k-i} for 0 <= i < k (a literal is dropped when its index exceeds that child's size);
root: unit r_v. Soundness: for a fork-free S with |S| >= v, x_i = [i in S] and r_k = [count below >= k] satisfy every
clause (if count >= k, then |S∩A| >= i+1 or |S∩B| >= k-i for every split i). Any tree shape is sound as long as
every number 1..n is exactly one leaf (asserted below). So UNSAT (DRAT-checked) => a(n) <= v-1.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen_cnf import write
from problems import supports_1062

def smooth(N):
    out, p = [], 1
    while p <= N:
        q = p
        while q <= N:
            out.append(q); q *= 3
        p *= 2
    return sorted(out)

def build(n, v):
    cl = [[-x for x in s] for s in supports_1062(n)]
    nxt, tot = [n + 1], []

    def merge(A, B):
        s = min(len(A) + len(B), v)
        R = list(range(nxt[0], nxt[0] + s)); nxt[0] += s
        for k in range(1, s + 1):
            for i in range(k):
                c = [-R[k - 1]]
                if i + 1 <= len(A): c.append(A[i])
                if k - i <= len(B): c.append(B[k - i - 1])
                tot.append(c)
        return R

    def tree(nodes):
        nodes = list(nodes)
        while len(nodes) > 1:
            nodes.sort(key=len)
            a, b = nodes.pop(0), nodes.pop(0)
            nodes.append(merge(a, b))
        return nodes[0]

    classes = [[m * e for e in smooth(n // m)] for m in range(1, n + 1) if m % 2 and m % 3]
    assert sorted(x for C in classes for x in C) == list(range(1, n + 1))
    root = tree([tree([[x] for x in C]) for C in classes])
    tot.append([root[v - 1]] if len(root) >= v else [])
    return cl + tot, nxt[0] - 1

if __name__ == "__main__":
    n, v = int(sys.argv[1]), int(sys.argv[2])
    cl, nv = build(n, v)
    write(cl, nv, sys.stdout, f"1062 n={n} v={v} class-totalizer")
