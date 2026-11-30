# Draft: extension of A384927 (not submitted)

Sequence: a(n) = size of the largest subset of {1..n} with no two distinct elements a, b such that a+b divides ab
(Erdős problem #327).

## New terms
a(5001)..a(5015):
3529, 3530, 3531, 3532, 3533, 3534, 3535, 3536, 3537, 3538, 3539, 3539, 3540, 3541, 3542

They extend the b-file of Sharvil Kesarwani (n = 1..5000, terms 1..84 from Yifan Xie) and use its last value
a(5000) = 3528 as the starting point.

## Proposed b-file
`b384927.txt`: n = 1..5015. Terms 1..5000 copied from Kesarwani's b-file, 5001..5015 new.

## Method and verification
Graph G_n on {1..n}, edge {a, b} iff (a+b) | ab; a(n) is the size of a maximum independent set. Always
a(n-1) <= a(n) <= a(n-1) + 1. Only the connected component C of n changes from G_{n-1} to G_n.
- 5001, 5003, 5006, 5007, 5008, 5009, 5011, 5013, 5014 lie in no pair {a, n}, so a(n) = a(n-1) + 1.
- 5002, 5004, 5005, 5010, 5015: an explicit set of size a(n-1) + 1 was found (SAT on the component of n after
  exact pendant/domination reductions), and checked by an independent program written from the definition.
- 5012: its component is the single edge {3759, 5012}. The optimal set for 5011 contains 3759, and the CNF
  "independent set of size 2 in this component" has a DRAT refutation checked by drat-trim ("s VERIFIED"),
  so a(5012) = a(5011).
Witnesses for every n are at github.com/joaquimmj/erdos-oeis-cells (witnesses/, results/A384927.md).
a(5016) is in {3542, 3543}: 5016 lies in the large component (1789 vertices) and no set of size 3543 was found.

## Suggested OEIS text
LINKS: Joaquim Manji Jung, Table of n, a(n) for n = 1..5015 (terms 1..5000 from Sharvil Kesarwani, terms 1..84
from Yifan Xie).
EXTENSIONS: a(5001)-a(5015) from Joaquim Manji Jung, Nov 2026 (b-file only).
