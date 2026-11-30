#!/usr/bin/env python3
"""Independent checkers, written directly from the definitions (no code shared with problems.py).

usage: python3 src/verify.py PROBLEM N FILE      (FILE: whitespace/comma separated integers; '#' starts a comment)
Prints the set size and OK / FAIL (with a violating configuration). Standard library only.
"""
import itertools, sys
from fractions import Fraction

def check_1062(S, n):
    S = sorted(S)
    for a in S:
        m = [x for x in S if x != a and x % a == 0]
        if len(m) >= 2:
            return f"{a} divides {m[0]} and {m[1]}"
    return None

def check_327(S, n):
    for a, b in itertools.combinations(sorted(S), 2):
        if (a * b) % (a + b) == 0:
            return f"{a}+{b} divides {a}*{b}"
    return None

def check_302(S, n):
    T = set(S)
    for b, c in itertools.combinations(sorted(S), 2):
        r = Fraction(1, b) + Fraction(1, c)
        if r.numerator == 1 and r.denominator in T and r.denominator not in (b, c):
            return f"1/{r.denominator} = 1/{b} + 1/{c}"
    return None

def check_773(S, n):
    seen = {}
    for i, j in itertools.combinations_with_replacement(sorted(S), 2):
        s = i * i + j * j
        if s in seen:
            return f"{seen[s]} and {(i, j)} give the same sum {s}"
        seen[s] = (i, j)
    return None

def check_864(S, n):
    from collections import Counter
    c = Counter(a + b for a, b in itertools.combinations_with_replacement(sorted(S), 2))
    rep = [s for s, k in c.items() if k >= 2]
    return None if len(rep) <= 1 else f"sums {rep[:2]} both repeated"

def check_301(S, n):
    """For each a: is 1/a a sum of 1/b over >= 2 distinct b in S, b != a? Meet in the middle on exact Fractions:
    all subset sums of each half of the candidates b > a (no number theory, so it is independent of cegar.py).
    shortcut: 2^(k/2) sums per half, fine for about 40 candidates; beyond that use a pruned search."""
    S = sorted(S)
    for a in S:
        target = Fraction(1, a)
        cand = [b for b in S if b > a]                  # every b must exceed a (and |B| = 1 would force b = a)
        h = len(cand) // 2
        def sums(part):
            out = {Fraction(0)}
            for b in part:
                out |= {x + Fraction(1, b) for x in out if x + Fraction(1, b) <= target}
            return out
        left = sums(cand[:h])
        for s in sums(cand[h:]):
            if target - s in left:
                return f"1/{a} is a sum of reciprocals of other elements"
    return None

CHECK = {"1062": check_1062, "327": check_327, "302": check_302, "773": check_773, "864": check_864,
         "301": check_301}

def load(path):
    out = []
    for line in open(path):
        line = line.split("#")[0].replace(",", " ")
        out += [int(t) for t in line.split()]
    return out

def main():
    prob, n, path = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    S = load(path)
    assert len(set(S)) == len(S), "duplicates"
    assert all(1 <= x <= n for x in S), "element outside 1..n"
    bad = CHECK[prob](set(S), n)
    print(f"problem {prob} n={n} |S|={len(S)}: " + ("OK" if bad is None else "FAIL: " + bad))
    sys.exit(0 if bad is None else 1)

if __name__ == "__main__":
    main()
