# Draft: extension of A384927 (not submitted)

Sequence: a(n) = size of the largest subset of {1..n} with no two distinct elements a, b such that a+b divides ab
(Erdős problem #327).

## New terms
a(5001)..a(5183):
3529, 3530, 3531, 3532, 3533, 3534, 3535, 3536, 3537, 3538, 3539, 3539, 3540, 3541, 3542, 3542, 3543, 3544, 3545,
3545, 3546, 3546, 3547, 3548, 3549, 3550, 3551, 3551, 3552, 3553, 3553, 3554, 3555, 3555, 3556, 3557, 3557, 3558,
3559, 3559, 3560, 3561, 3562, 3563, 3564, 3564, 3565, 3566, 3567, 3568, 3569, 3569, 3570, 3570, 3570, 3571, 3572,
3572, 3573, 3573, 3574, 3575, 3575, 3575, 3576, 3577, 3578, 3578, 3579, 3579, 3580, 3581, 3581, 3582, 3583, 3584,
3585, 3586, 3587, 3587, 3588, 3588, 3589, 3590, 3590, 3591, 3592, 3592, 3593, 3594, 3595, 3595, 3596, 3596, 3597,
3598, 3599, 3600, 3601, 3601, 3602, 3603, 3604, 3604, 3605, 3605, 3606, 3607, 3608, 3608, 3609, 3610, 3611, 3612,
3613, 3614, 3615, 3615, 3616, 3617, 3618, 3619, 3620, 3620, 3621, 3622, 3623, 3624, 3625, 3625, 3626, 3627, 3628,
3629, 3629, 3629, 3630, 3631, 3632, 3632, 3632, 3632, 3633, 3634, 3634, 3634, 3635, 3635, 3636, 3637, 3637, 3638,
3639, 3639, 3640, 3641, 3642, 3643, 3644, 3644, 3645, 3645, 3646, 3647, 3648, 3648, 3649, 3649, 3650, 3650, 3651,
3651, 3652, 3653, 3654, 3655, 3656, 3656, 3657, 3657, 3658, 3659, 3659

They extend the b-file of Sharvil Kesarwani (n = 1..5000, terms 1..84 from Yifan Xie) and use its last value
a(5000) = 3528 as the starting point.

## Proposed b-file
`b384927.txt`: n = 1..5183. Terms 1..5000 copied from Kesarwani's b-file, 5001..5183 new.

## Method and verification
Graph G_n on {1..n}, edge {a, b} iff (a+b) | ab; a(n) is the size of a maximum independent set. Always
a(n-1) <= a(n) <= a(n-1) + 1. Only the connected component C of n changes from G_{n-1} to G_n, so
a(n) - a(n-1) = MIS(C) - MIS(C - n), and MIS(C - n) = m is the size of the optimal set for n-1 restricted to C.
- n in no pair {a, n} (free), so a(n) = a(n-1) + 1: 5001, 5003, 5006, 5007, 5008, 5009, 5011, 5013, 5014, 5017, 5018, 5019, 5021, 5023, 5024, 5026, 5027, 5029, 5030, 5033, 5036, 5038, 5039, 5041, 5042, 5043, 5045, 5047, 5048, 5050, 5051, 5053, 5057, 5059, 5061, 5062, 5065, 5066, 5067, 5069, 5071, 5072, 5077, 5078, 5079, 5081, 5086, 5087, 5089, 5090, 5091, 5093, 5095, 5097, 5098, 5099, 5101, 5102, 5105, 5107, 5108, 5109, 5111, 5113, 5114, 5116, 5117, 5119, 5121, 5122, 5123, 5126, 5127, 5128, 5129, 5131, 5132, 5134, 5137, 5138, 5139, 5143, 5144, 5147, 5149, 5150, 5153, 5155, 5156, 5157, 5158, 5161, 5163, 5164, 5165, 5167, 5169, 5171, 5173, 5174, 5176, 5177, 5179, 5181, 5182.
- An explicit set of size a(n-1) + 1, checked by an independent program written from the definition: 5002, 5004, 5005, 5010, 5015, 5025, 5032, 5035, 5044, 5049, 5056, 5074, 5075, 5076, 5083, 5084, 5096, 5103, 5112, 5115, 5120, 5125, 5133, 5152, 5159, 5175.
- Small component C (at most 300 vertices): the CNF "independent set of size m+1 in C" has a DRAT refutation
  checked by drat-trim ("s VERIFIED"), so a(n) = a(n-1): 5012, 5020, 5028, 5034, 5037, 5046, 5052, 5054, 5055, 5058, 5063, 5064, 5068, 5073, 5080, 5085, 5094, 5110, 5118, 5135, 5136, 5140, 5141, 5142, 5146, 5151, 5154, 5162, 5172, 5178, 5183.
- n in the large component (about 1,800 vertices): 5016, 5022, 5031, 5040, 5060, 5070, 5082, 5088, 5092, 5100, 5104, 5106, 5124, 5130, 5145, 5148, 5160, 5166, 5168, 5170, 5180. An independent set of size m+1 in C must contain n,
  so it is n plus an independent set of size m in R = C - N[n]. The CNF for "independent set of size >= m in R"
  bounds the count by a totalizer over a partition of R into cliques (at most one element per clique), the
  partition coming from a minimum clique cover found by integer programming (about 850 cliques). CaDiCaL refutes
  it and drat-trim checks the proof ("s VERIFIED"), so a(n) = a(n-1). Any clique partition gives a valid
  encoding; the partition is part of the published CNF.
Witnesses, CNF and proof sha256 for every n are at github.com/joaquimmj/erdos-oeis-cells (witnesses/,
results/A384927.md). The rows n >= 5016 were re-checked by independent programs (graph rebuilt from the
definition, witnesses, CNF semantics, drat-trim re-runs).

## Suggested OEIS text
LINKS: Joaquim Manji Jung, Table of n, a(n) for n = 1..5183 (terms 1..5000 from Sharvil Kesarwani, terms 1..84
from Yifan Xie).
EXTENSIONS: a(5001)-a(5183) from Joaquim Manji Jung, Nov-Dec 2026 (b-file only).
