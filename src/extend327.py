#!/usr/bin/env python3
"""Extend A384927 (#327) from a certified (n0, a(n0)) up to n1. Run from the repo root.

usage: python3 src/extend327.py n0 a_n0 n1 [--max-comp 300]

Per n, with v = a(n-1):
  1. n in no pair {a, n} with (a+n) | a*n  -> a(n) = v+1 (free; witness = previous witness + n).
  2. witness of size v+1 by src/witness327.py (20 min cap)  -> a(n) = v+1 (a(n) <= a(n-1)+1 always).
  3. else, if the component C of n has <= max-comp vertices: a(n) - a(n-1) = MIS(C) - MIS(C - n), where
     m = MIS(C - n) = |previous optimal witness ∩ C|; then refute "IS >= m+1 in C" with CaDiCaL + drat-trim  -> a(n) = v.
  4. otherwise stop (an UNSAT on the giant component is out of reach for DRAT here).
Every row goes to results/A384927.md. Stops if the OEIS entry grows beyond n = 5000.
"""
import hashlib, json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from comp327 import comp_of, cnf
from gen_cnf import write
from trivial import in_support
from verify import check_327

SOL, DRAT = "../tools/cadical/build/cadical", "../tools/drat-trim/drat-trim"
R = os.environ.get("RESULTS", "results/A384927.md")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def oeis_last():
    d = json.loads(subprocess.run(["curl", "-s", "-m", "30", "https://oeis.org/search?q=id:A384927&fmt=json"],
                                  capture_output=True, text=True).stdout)
    r = d[0] if isinstance(d, list) else d["results"][0]
    return [l for l in r["link"] if "Table of n" in l][0]

def row(*c):
    with open(R, "a") as f:
        f.write("| " + " | ".join(map(str, c)) + " |\n")

def main():
    a = sys.argv[1:]
    n0, v, n1 = int(a[0]), int(a[1]), int(a[2])
    maxc = int(a[a.index("--max-comp") + 1]) if "--max-comp" in a else 300
    if not os.path.exists(R):
        with open(R, "w") as f:
            f.write("| n | a(n) | how | witness | CNF sha256 | proof sha256 | drat-trim | time |\n"
                    "|---|---|---|---|---|---|---|---|\n")
    W = f"witnesses/327-n{n0}.txt"
    for n in range(n0 + 1, n1 + 1):
        if "1..5000" not in oeis_last():
            sys.exit(f"STOP before n={n}: the OEIS table changed: {oeis_last()}")
        t0 = time.time(); Wn = f"witnesses/327-n{n}.txt"
        if os.path.exists(Wn):
            os.remove(Wn)              # never reuse a witness from an earlier run
        if in_support("327", n) is False:
            S = sorted(int(x) for x in open(W).read().split()) + [n]
            open(Wn, "w").write(" ".join(map(str, S)) + "\n")
            v += 1; how = "free (n in no pair)"
        else:
            subprocess.run(["timeout", "1200", "python3", "src/witness327.py", str(n), str(v + 1), W])
            if os.path.exists(Wn):
                v += 1; how = "witness of size a(n-1)+1"
            else:
                C, adj = comp_of(n)
                if len(C) > maxc:
                    sys.exit(f"STOP at n={n}: no witness of size {v+1} found in 20 min; component of n has "
                             f"{len(C)} vertices (too large for a DRAT refutation)")
                # the previous (optimal) witness restricted to C - n is a maximum independent set of C - n
                inC = set(C)
                M = [x for x in map(int, open(W).read().split()) if x in inC]
                assert all(y not in adj[x] for x in M for y in M)
                D = f"cells/327-n{n}"; os.makedirs(D, exist_ok=True)
                cl, nv = cnf(C, adj, len(M) + 1)
                with open(f"{D}/inst.cnf", "w") as f:
                    write(cl, nv, f, f"327 component of {n} ({len(C)} vertices), IS >= {len(M) + 1}")
                r = subprocess.run([SOL, "-q", f"{D}/inst.cnf", f"{D}/proof.drat"], capture_output=True, text=True)
                assert "s UNSATISFIABLE" in r.stdout, f"n={n}: expected UNSAT on the component"
                d = subprocess.run([DRAT, f"{D}/inst.cnf", f"{D}/proof.drat", "-t", "100000"],
                                   capture_output=True, text=True).stdout.replace("\r", "")
                assert "\ns VERIFIED" in "\n" + d, f"n={n}: drat-trim did not verify"
                # a(n) = a(n-1): the previous witness still works (it lies in 1..n-1)
                S = sorted(int(x) for x in open(W).read().split())
                open(Wn, "w").write(" ".join(map(str, S)) + "\n")
                how = f"MIS(C-n) = {len(M)} (witness in log), IS >= {len(M)+1} in C refuted, |C| = {len(C)}"
                print(f"   C-n witness: {' '.join(map(str, sorted(M)))}")
                row(n, v, how, Wn, f"`{sha(D + '/inst.cnf')}`", f"`{sha(D + '/proof.drat')}`", "s VERIFIED",
                    f"{time.time() - t0:.0f}s")
                subprocess.run(["gzip", "-f", f"{D}/proof.drat"])
                W = Wn; print(f"a({n}) = {v}  {how}  {time.time() - t0:.0f}s", flush=True); continue
        S = [int(x) for x in open(Wn).read().split()]
        assert len(S) == v and len(set(S)) == v and max(S) <= n and check_327(set(S), n) is None, f"bad witness n={n}"
        row(n, v, how, Wn, "–", "–", "– (a(n) ≤ a(n-1)+1)", f"{time.time() - t0:.0f}s")
        W = Wn; print(f"a({n}) = {v}  {how}  {time.time() - t0:.0f}s", flush=True)

if __name__ == "__main__":
    main()
