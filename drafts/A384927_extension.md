# Draft: extension of A384927 (not submitted)

Sequence: a(n) = size of the largest subset of {1..n} with no two distinct elements a, b such that a+b divides ab
(Erdős problem #327).

## New terms
a(5001)..a(5060):
3529, 3530, 3531, 3532, 3533, 3534, 3535, 3536, 3537, 3538, 3539, 3539, 3540, 3541, 3542, 3542, 3543, 3544, 3545,
3545, 3546, 3546, 3547, 3548, 3549, 3550, 3551, 3551, 3552, 3553, 3553, 3554, 3555, 3555, 3556, 3557, 3557, 3558,
3559, 3559, 3560, 3561, 3562, 3563, 3564, 3564, 3565, 3566, 3567, 3568, 3569, 3569, 3570, 3570, 3570, 3571, 3572,
3572, 3573, 3573

They extend the b-file of Sharvil Kesarwani (n = 1..5000, terms 1..84 from Yifan Xie) and use its last value
a(5000) = 3528 as the starting point.

## Proposed b-file
`b384927.txt`: n = 1..5060. Terms 1..5000 copied from Kesarwani's b-file, 5001..5060 new.

## Method and verification
Graph G_n on {1..n}, edge {a, b} iff (a+b) | ab; a(n) is the size of a maximum independent set. Always
a(n-1) <= a(n) <= a(n-1) + 1. Only the connected component C of n changes from G_{n-1} to G_n, so
a(n) - a(n-1) = MIS(C) - MIS(C - n), and MIS(C - n) = m is the size of the optimal set for n-1 restricted to C.
- n in no pair {a, n} (free), so a(n) = a(n-1) + 1: 5001, 5003, 5006, 5007, 5008, 5009, 5011, 5013, 5014, 5017, 5018, 5019, 5021, 5023, 5024, 5026, 5027, 5029, 5030, 5033, 5036, 5038, 5039, 5041, 5042, 5043, 5045, 5047, 5048, 5050, 5051, 5053, 5057, 5059.
- An explicit set of size a(n-1) + 1, checked by an independent program written from the definition: 5002, 5004, 5005, 5010, 5015, 5025, 5032, 5035, 5044, 5049, 5056.
- Small component C (at most 300 vertices): the CNF "independent set of size m+1 in C" has a DRAT refutation
  checked by drat-trim ("s VERIFIED"), so a(n) = a(n-1): 5012, 5020, 5028, 5034, 5037, 5046, 5052, 5054, 5055, 5058.
- n in the large component (about 1,800 vertices): 5016, 5022, 5031, 5040, 5060. An independent set of size m+1 in C must contain n,
  so it is n plus an independent set of size m in R = C - N[n]. The CNF for "independent set of size >= m in R"
  bounds the count by a totalizer over a partition of R into cliques (at most one element per clique), the
  partition coming from a minimum clique cover found by integer programming (about 850 cliques). CaDiCaL refutes
  it and drat-trim checks the proof ("s VERIFIED"), so a(n) = a(n-1). Any clique partition gives a valid
  encoding; the partition is part of the published CNF.
Witnesses, CNF and proof sha256 for every n are at github.com/joaquimmj/erdos-oeis-cells (witnesses/,
results/A384927.md). The rows n >= 5016 were re-checked by independent programs (graph rebuilt from the
definition, witnesses, CNF semantics, drat-trim re-runs).

## Suggested OEIS text
LINKS: Joaquim Manji Jung, Table of n, a(n) for n = 1..5060 (terms 1..5000 from Sharvil Kesarwani, terms 1..84
from Yifan Xie).
EXTENSIONS: a(5001)-a(5060) from Joaquim Manji Jung, Nov-Dec 2026 (b-file only).
