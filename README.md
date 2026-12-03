# erdos-oeis-cells: certified new terms for OEIS sequences attached to Erdős problems

Each sequence below asks for the largest subset of {1..n} avoiding a pattern (one asks for a minimum). Every new
term comes with a witness and a checked DRAT proof, or a short proof that it is free.

| Erdős | OEIS | next open cell | notes |
|---|---|---|---|
| #1062 | A038372 | a(2001) | a(45..68) by MaliciousMusic; a(69..2000) certified here |
| #301 | A390394 | a(75) | a(73) = 54, a(74) = 55 now in OEIS (p-adic argument, D. Orakwue, approved 2026-11-28): work stopped here |
| #327 | A384927 | a(5016) ∈ {3542, 3543} | a(5001..5015) certified here (witnesses + one DRAT); a(5016) = 3542 found by branch-and-reduce, fully machine-checked certificate in progress |
| #773 | A390813 | a(77) ∈ {35, 36} | a(69..76) by Eldergenix |
| #864 | A389182 | a(154) ∈ {20, 21} | through 153 by pw |
| #1016 | A105206 | m(187) ∈ {195, 196} | ≤ 186 by the frontier atlas |

Write-up (methods, results, the class-partition bound): [paper/paper.md](paper/paper.md).
Full frontier, sources and competition: PRIOR_ART.md. Snapshots of others' work: `prior_work/` (gitignored).

## Use
```sh
python3 tests/test_all.py                          # definitions vs OEIS, checkers, prior witnesses, free-term rule
python3 src/trivial.py 301 72 53                   # free terms after a(72)=53, and the first real open cell
python3 src/gen_cnf.py 1062 69 47 --contain-n > c.cnf   # SAT: a 47-set exists; UNSAT (+DRAT): a(69) = 46
python3 src/cegar.py 74 55 --solver ./cadical --contain-n   # #301, lazy constraints
python3 src/export.py 1062 69 47 > s.txt && gcc -O2 -o ls src/ls.c && ./ls s.txt 60 1 1   # local search
python3 src/verify.py 1062 69 witness.txt          # independent checker
```
GitHub Actions: `.github/workflows/cell.yml` (one cell per run, CaDiCaL or kissat, drat-trim, witness check).

## Files
`src/problems.py` definitions as forbidden configurations · `src/verify.py` independent checkers ·
`src/exact_small.py` from-scratch small terms · `src/trivial.py` free terms · `src/gen_cnf.py` CNF ·
`src/cegar.py` lazy loop for #301 · `src/ls.c` + `src/export.py` local search · `data/oeis/` known terms ·
`tests/test_all.py`.
