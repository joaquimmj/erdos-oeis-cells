# Frontier of each cell, checked 2026-11-30

**Update 2026-11-30 (re-check):** A390394 now has a(73) = 54 and a(74) = 55 (comment by Denalex Orakwue, approved
2026-11-28; Zenodo 10.5281/zenodo.24413618). Next #301 cell is a(75); not pursued. Kesarwani b-file read: a(5000) = 3528.

Sources: OEIS entries (read 2026-11-30), the Erdős frontier atlas (techno-optimist/erdos-frontier-atlas, data through
2026-11-10, repo 2026-11-25), and every GitHub repository found by code/repo search (list in prior_work/PROVENANCE.md).
**The atlas is stale on several cells** (see the last column). Rule: re-check this table before calling anything new.

| Erdős | OEIS | what a(n) is | real frontier today (who, when) | next cell | competition | atlas said |
|---|---|---|---|---|---|---|
| #1062 | A038372 | largest S ⊆ [n], no element divides two others | OEIS to a(44). **a(45..68) certified** with witness + DRAT + Lean by MaliciousMusic/A038372-certificates (2026-09-22), not yet in OEIS | **a(69) ∈ {46, 47}** | none since Sept.; Damek Davis paper (theory only) | a(69) open ✔ |
| #301 | A390394 | largest S ⊆ [n], no 1/a = Σ 1/b over ≥ 2 other elements | OEIS to a(72) = 53 (W. A. Carney, ILP, 2026-08-02) | a(73) = 54 is **free** (73 prime > 73/2 lies in no relation, `trivial.py`); **a(74) ∈ {54, 55}** | none seen | a(73) open ✘ (it is free) |
| #327 | A384927 | largest S ⊆ [n], a+b never divides ab | b-file to a(5000) (S. Kesarwani); atlas gives a(5000) = 3528 | a(5001) = 3529 is **free** (5001 isolated); **a(5002) ∈ {3529, 3530}** | none seen | a(5001) open ✘ (it is free) |
| #302 | A390395 | largest S ⊆ [n], no 1/a = 1/b + 1/c | **b-file to n = 1781** (B. L. Koch; Wu 1..658, Kesarwani 659..731) | a(1782) | done by others | a(735) open ✘ (closed long ago) |
| #773 | A390813 | largest I ⊆ [n] with all i²+j² distinct | OEIS to a(68). pw: a(69..71) (2026-08, conditional on OEIS prefix). **Eldergenix: a(69..76) = 32,33,33,33,34,34,35,35** (2026-11-22/24, two programs, no DRAT) | **a(77) ∈ {35, 36}** | **active** (Eldergenix, pw) | a(69) open ✘ |
| #864 | A389182 | largest S ⊆ [n], at most one sum a+b repeated | OEIS b-file to a(100). atlas cert to a(117). **pw: through 153** (20-point set in [1,153], none of diameter ≤ 151) | **a(154) ∈ {20, 21}** | **active** (pw) | a(118) open ✘ |
| #1016 | A105206 | min edges of a pancyclic graph on n vertices | OEIS to a(22) (stale). **atlas certificate: exact for n ≤ 186** | **m(187) ∈ {195, 196}** | **active** (atlas itself) | ✔ |
| #3/#142/#201 | A003002 | r₃(n), largest 3-AP-free subset of [n] | Cariboni to n = 211 | r₃(212) ∈ {43, 44} | **crowded**: memoatwit/erdos_1194 (cluster, 79/100 chunks UNSAT), Ergezer arXiv:2606.04016 (CP-SAT), 0thernes/erdos-142-atlas, others | ✔ but crowded |

## What this means
- Two of the atlas's "open-easy" cells were never open (#301 a(73), #327 a(5001)): they follow from the rule
  "if n lies in no forbidden configuration, a(n) = a(n−1) + 1" (proof in `src/trivial.py`). Check this first on
  any new cell.
- Before claiming a(5001) = 3529 for #327, read the last line of Kesarwani's b-file yourself (a(5000) = 3528 is
  taken from the atlas).
- These are OEIS-table extensions. They do not change any Erdős problem's status (all of them are asymptotic
  questions). Value: an OEIS contribution with your name, and a clean computational record.
