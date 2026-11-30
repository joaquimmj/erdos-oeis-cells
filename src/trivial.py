#!/usr/bin/env python3
"""Free terms and the next genuinely open cell.

If n lies in no forbidden support inside {1..n}, then a(n) = a(n-1) + 1 (take an optimal set for n-1 and add n;
and always a(n) <= a(n-1) + 1 by deleting n). This script walks forward from a known value a(N0) and reports
every such free term until the first n that is NOT free: that n is the real next open cell.

usage: python3 src/trivial.py PROBLEM N0 aN0 [--max K]
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from problems import factor, divisors_of_square, supports_302, supports_773

def in_support(problem, n):
    if problem == "327":
        # n is in a pair {a,n}, a<n, iff (a+n) | a*n iff (a+n) | n^2, i.e. n^2 has a divisor d with n < d < 2n
        return any(n < d < 2 * n for d in divisors_of_square(n))
    if problem == "1062":
        # a=1 divides n and 2 (n >= 3); so n >= 3 always lies in a fork
        return n >= 3
    if problem == "301":
        p = max(factor(n)) if n > 1 else 1
        if 2 * p > n:
            return False          # n = p prime > n/2: p cannot cancel in any denominator (only one multiple <= n)
        return None               # unknown without search (use problems.supports_301 for small n)
    if problem == "302":
        return any(n in s for s in supports_302(n))
    if problem == "773":
        return any(n in s for s in supports_773(n))
    raise SystemExit("unsupported problem")

def main():
    a = sys.argv[1:]
    prob, n0, v = a[0], int(a[1]), int(a[2])
    kmax = int(a[a.index("--max") + 1]) if "--max" in a else 10 ** 6
    n = n0
    while n < n0 + kmax:
        n += 1
        r = in_support(prob, n)
        if r is False:
            v += 1
            print(f"a({n}) = {v}   (free: {n} lies in no forbidden configuration)")
        else:
            why = "lies in a forbidden configuration" if r else "not decidable by the quick test"
            print(f"a({n}) in {{{v}, {v + 1}}}  <- first real open cell ({n} {why})")
            return

if __name__ == "__main__":
    main()
