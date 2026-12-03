# Draft: extension of A038372 (not submitted)

Sequence: a(n) = size of the largest subset of {1..n} in which no element divides two other elements
(Erdős problem #1062).

## New terms
a(69)..a(146):
46, 47, 48, 48, 49, 50, 50, 51, 52, 52, 53, 54, 55, 56, 57, 57, 58, 59, 59, 60, 61, 61, 62, 63, 63, 64, 65, 65, 66,
67, 67, 68, 69, 69, 70, 71, 71, 72, 73, 73, 74, 75, 75, 76, 77, 77, 78, 79, 79, 80, 81, 81, 82, 83, 83, 84, 85, 85,
86, 86, 86, 87, 88, 88, 89, 90, 91, 92, 93, 93, 94, 95, 95, 96, 97, 97, 98, 99

Terms a(45)..a(68) (30, 31, 32, 32, 33, 34, 34, 35, 36, 37, 38, 39, 39, 40, 41, 41, 42, 43, 43, 43, 44, 44, 45, 46)
are due to MaliciousMusic (github.com/MaliciousMusic/A038372-certificates, Sep 2026), with witnesses and DRAT
proofs; they are not yet in the OEIS. The new terms build on them (a(68) = 46 starts the chain), and we
re-derived a(60)..a(68) independently with the same method below.

## Proposed b-file
`b038372.txt`: n = 1..146. Terms 1..44 from the current entry, 45..68 from MaliciousMusic, 69..146 new.

## Method and verification
For each n >= 69, with v = a(n-1) + 1:
- a(n) <= a(n-1) + 1 always (delete n). Any set of size v in {1..n} must contain n.
- SAT: a set S of size v containing n with no element dividing two others gives a(n) = v. S is checked by an
  independent program written directly from the definition.
- UNSAT: CNF with one clause (not a or not b or not c) for each a and each pair b < c of multiples of a, the unit
  clause n, and a sequential counter for |S| >= v. Solved by CaDiCaL 3.1.0; the DRAT refutation is checked by
  drat-trim ("s VERIFIED"). This gives a(n) = a(n-1). (a(123), a(128): solved by kissat, same check; a(128) on GitHub Actions, CNF hash matches the local one.)
- a(129), a(132), a(138), a(141), a(144): the UNSAT instance was split into the 2^8 sub-instances fixing each of 36..43 in or out of S
  (together they cover every case); each was refuted by CaDiCaL with its own DRAT proof checked by drat-trim.
- a(69) <= 46 was also refuted without the unit clause (so without using a(68)): drat-trim "s VERIFIED".
- From a(145) on (and re-checked for every n <= 146): same fork clauses, no unit clause and no earlier term, but the
  count |S| >= v is encoded by a totalizer whose tree follows the classes m*{2^i 3^j <= n/m}, gcd(m,6) = 1, which
  partition {1..n} (src/gen_tot.py). Any tree shape gives a correct encoding; this one lets the solver learn the bound
  for each class, and every UNSAT cell up to n = 1000 is refuted in seconds, DRAT proof checked by drat-trim.
  The verdicts for n = 2..146 agree with the values above (cube runs included).
- Cross-checks for n >= 147: an exact LP branch-and-bound whose dual certificates are checked in rational arithmetic
  (n <= 218), an independent MILP (n <= 520) and the class bound below (n <= 600) give the same values.
Every witness, CNF sha256 and proof sha256 is listed at github.com/joaquimmj/erdos-oeis-cells (results/A038372.md).

## Possible comment (Joaquim to decide)
Since x -> m*x preserves divisibility, a(n) <= Sum_{m <= n, gcd(m,6)=1} g(floor(n/m)), where g(N) is the largest
subset of the 3-smooth numbers <= N with no element dividing two others. Equality holds for n <= 269 and
320 <= n <= 600 (the bound is 1 too high for 270 <= n <= 319); with 5-smooth numbers instead, equality holds for all
n <= 600. (Empirical beyond the proven inequality.)

## Suggested OEIS text
EXTENSIONS: a(45)-a(68) from MaliciousMusic, Sep 2026. a(69)-a(146) from Joaquim Manji Jung, Nov-Dec 2026.
LINKS: Joaquim Manji Jung, Table of n, a(n) for n = 1..146 (terms 45..68 from MaliciousMusic).
LINKS: MaliciousMusic, A038372 certificates (GitHub).
