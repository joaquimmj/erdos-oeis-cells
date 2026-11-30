#!/usr/bin/env python3
"""Exact a(1..N) for small N by branch and bound, from scratch (no OEIS input), to calibrate the definitions.

usage: python3 src/exact_small.py PROBLEM N
Uses only: a(n) in {a(n-1), a(n-1)+1}, and a set of size a(n-1)+1 in {1..n} must contain n.
Feasibility of each candidate set is decided by verify.CHECK (independent checker), incrementally.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from verify import CHECK

def exists(prob, n, size):
    """Is there S ⊆ {1..n}, n ∈ S, |S| = size, valid?  DFS adding elements in decreasing order."""
    check = CHECK[prob]
    best = [None]
    def dfs(S, nxt):
        if len(S) == size:
            best[0] = sorted(S); return True
        if len(S) + nxt < size:          # not enough elements left
            return False
        for x in range(nxt, 0, -1):
            if len(S) + x < size:
                return False
            S.add(x)
            if check(S, n) is None and dfs(S, x - 1):
                return True
            S.discard(x)
        return False
    return dfs({n}, n - 1) if check({n}, n) is None else False, best[0]

def table(prob, N):
    a, wit = [0], [[]]
    for n in range(1, N + 1):
        ok, S = exists(prob, n, a[-1] + 1)
        a.append(a[-1] + 1 if ok else a[-1])
        wit.append(S if ok else wit[-1])
    return a[1:], wit[1:]

if __name__ == "__main__":
    prob, N = sys.argv[1], int(sys.argv[2])
    vals, _ = table(prob, N)
    print(", ".join(map(str, vals)))
