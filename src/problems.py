#!/usr/bin/env python3
"""Definitions of the OEIS cells attached to Erdős problems, as FORBIDDEN SUPPORTS.

For every problem P below, a(n) = max |S|, S ⊆ {1..n}, such that S contains no forbidden support of P at n.
(#864 is not of this form, it has its own checker in verify.py; #301 supports are generated lazily.)

  1062  A038372  no element divides two other distinct elements      support {a,b,c}: a|b, a|c, a<b<c
  327   A384927  a+b never divides ab (a != b)                       support {a,b}: (a+b) | ab
  302   A390395  no 1/a = 1/b + 1/c, a,b,c distinct                  support {a,b,c}
  773   A390813  index set I with all i^2+j^2 (i<=j in I) distinct    support = union of two distinct pairs, same sum
  301   A390394  no 1/a = sum of 1/b over >= 2 distinct b != a         support {a} ∪ B
Independent checkers (written from the definitions, sharing no code with this file) are in verify.py.
"""
from fractions import Fraction
from math import gcd

def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors_of_square(a):
    ds = [1]
    for p, e in factor(a).items():
        ds = [d * p ** k for d in ds for k in range(2 * e + 1)]
    return ds

# ---------------------------------------------------------------- 1062
def supports_1062(n):
    out = []
    for a in range(1, n + 1):
        mult = list(range(2 * a, n + 1, a))
        for i in range(len(mult)):
            for j in range(i + 1, len(mult)):
                out.append((a, mult[i], mult[j]))
    return out

# ---------------------------------------------------------------- 327
def supports_327(n):
    # (a+b) | ab  <=>  (a+b) | a^2   (since ab = a(a+b) - a^2)
    out = []
    for a in range(1, n + 1):
        for d in divisors_of_square(a):
            b = d - a
            if a < b <= n:
                out.append((a, b))
    return out

# ---------------------------------------------------------------- 302
def supports_302(n):
    # 1/a = 1/b + 1/c with b < c  <=>  (b-a)(c-a) = a^2, b-a < c-a
    out = []
    for a in range(1, n + 1):
        for d in divisors_of_square(a):
            e = a * a // d
            if d < e:
                b, c = a + d, a + e
                if c <= n:
                    out.append((a, b, c))
    return out

# ---------------------------------------------------------------- 773
def supports_773(n):
    by = {}
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            by.setdefault(i * i + j * j, []).append((i, j))
    out = set()
    for pairs in by.values():
        for x in range(len(pairs)):
            for y in range(x + 1, len(pairs)):
                out.add(tuple(sorted(set(pairs[x]) | set(pairs[y]))))
    return sorted(out)

# ---------------------------------------------------------------- 301
def supports_301(n, max_count=None):
    """All {a} ∪ B with 1/a = sum_{b in B} 1/b, |B| >= 2, a not in B, all <= n.
    Exact DFS with two prunings: (i) partial sum / remaining-tail bounds, (ii) a prime p > n/2 can never occur
    (only one multiple of p is <= n, so p would stay in the denominator). Exponential: fine for n <= ~45."""
    big = {p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1)) and 2 * p > n}
    usable = [b for b in range(1, n + 1) if b not in big]
    out = []
    for a in usable:
        target = Fraction(1, a)
        cand = [b for b in usable if b > a]
        tail = [Fraction(0)] * (len(cand) + 1)
        for i in range(len(cand) - 1, -1, -1):
            tail[i] = tail[i + 1] + Fraction(1, cand[i])
        def dfs(i, s, chosen):
            if s == target:
                if len(chosen) >= 2:
                    out.append(tuple(sorted((a,) + tuple(chosen))))
                return
            if i == len(cand) or s + tail[i] < target:
                return
            if s + Fraction(1, cand[i]) <= target:
                chosen.append(cand[i]); dfs(i + 1, s + Fraction(1, cand[i]), chosen); chosen.pop()
            dfs(i + 1, s, chosen)
        dfs(0, Fraction(0), [])
        if max_count and len(out) > max_count:
            raise RuntimeError("too many supports; use the lazy loop (cegar.py)")
    return out

SUPPORTS = {"1062": supports_1062, "327": supports_327, "302": supports_302, "773": supports_773,
            "301": supports_301}
OEIS = {"1062": "A038372", "327": "A384927", "302": "A390395", "773": "A390813", "301": "A390394",
        "864": "A389182"}

def free_elements(problem, n):
    """Elements of {1..n} lying in no forbidden support (they can always be added)."""
    used = set()
    for sup in SUPPORTS[problem](n):
        used.update(sup)
    return [x for x in range(1, n + 1) if x not in used]

def n_is_free(problem, n):
    """True iff n lies in no support at n. Then a(n) = a(n-1) + 1 (add n to an optimal set for n-1; and
    a(n) <= a(n-1) + 1 always, by deleting n)."""
    if problem == "301":
        p = largest_prime_factor(n)
        if 2 * p > n:              # n is a multiple of a prime p > n/2, so n = p: in no support
            return True
        return all(n not in s for s in supports_301(n))
    return all(n not in s for s in SUPPORTS[problem](n) if max(s) == n)

def largest_prime_factor(n):
    return max(factor(n)) if n > 1 else 1
