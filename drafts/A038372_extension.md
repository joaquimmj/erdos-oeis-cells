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
Every witness, CNF sha256 and proof sha256 is listed at github.com/joaquimmj/erdos-oeis-cells (results/A038372.md).

## Suggested OEIS text
EXTENSIONS: a(45)-a(68) from MaliciousMusic, Sep 2026. a(69)-a(146) from Joaquim Manji Jung, Nov 2026.
LINKS: Joaquim Manji Jung, Table of n, a(n) for n = 1..146 (terms 45..68 from MaliciousMusic).
LINKS: MaliciousMusic, A038372 certificates (GitHub).
