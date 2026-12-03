#!/usr/bin/env python3
"""Extend A384927 (#327) from a certified (n0, a(n0)) up to n1. Run from the repo root.

usage: python3 src/extend327.py n0 a_n0 n1 [--max-comp 300] [--wcap 1200]

Per n, with v = a(n-1):
  1. n in no pair {a, n} with (a+n) | a*n  -> a(n) = v+1 (free; witness = previous witness + n).
  2. witness of size v+1 by src/witness327.py (wcap seconds, default 20 min)  -> a(n) = v+1 (a(n) <= a(n-1)+1).
  3. else, if the component C of n has <= max-comp vertices: a(n) - a(n-1) = MIS(C) - MIS(C - n), where
     m = MIS(C - n) = |previous optimal witness ∩ C|; then refute "IS >= m+1 in C" with CaDiCaL + drat-trim  -> a(n) = v.
  4. otherwise (large C): an IS of size m+1 in C must contain n (C - n has none), so it is n plus an IS of size m
     in R = C - N[n]. Decide "IS >= m in R" with the clique-partition totalizer CNF of src/cover327.py:
     UNSAT (CaDiCaL + drat-trim)  -> a(n) = v;  SAT  -> model + n + previous witness outside C, a(n) = v+1.
Every row goes to results/A384927.md. Stops if the OEIS entry grows beyond n = 5000.
"""
import hashlib, json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from comp327 import comp_of, cnf
from cover327 import emit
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
    wcap = int(a[a.index("--wcap") + 1]) if "--wcap" in a else 1200
    if not os.path.exists(R):
        with open(R, "w") as f:
            f.write("| n | a(n) | how | witness | CNF sha256 | proof sha256 | drat-trim | time |\n"
                    "|---|---|---|---|---|---|---|---|\n")
    W = f"witnesses/327-n{n0}.txt"
    W0 = set(map(int, open(W).read().split()))
    assert len(W0) == v and max(W0) <= n0 and check_327(W0, n0) is None, "start witness does not match a(n0)"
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
            subprocess.run(["timeout", str(wcap), "python3", "src/witness327.py", str(n), str(v + 1), W])
            if os.path.exists(Wn):
                v += 1; how = "witness of size a(n-1)+1"
            else:
                C, adj = comp_of(n)
                # the previous (optimal) witness restricted to C - n is a maximum independent set of C - n
                inC = set(C)
                M = [x for x in map(int, open(W).read().split()) if x in inC]
                assert all(y not in adj[x] for x in M for y in M)
                D = f"cells/327-n{n}"; os.makedirs(D, exist_ok=True)
                if len(C) <= maxc:
                    cl, nv = cnf(C, adj, len(M) + 1)
                    with open(f"{D}/inst.cnf", "w") as f:
                        write(cl, nv, f, f"327 component of {n} ({len(C)} vertices), IS >= {len(M) + 1}")
                    what = f"IS >= {len(M)+1} in C refuted"
                else:
                    # an IS of size m+1 in C must contain n (C - n has MIS m), so it is n plus an IS of size m
                    # in R = C - N[n]: refute that (or, if SAT, the model plus n plus W outside C is a witness)
                    assert M, f"n={n}: empty MIS(C-n)"
                    Rv = inC - adj[n] - {n}
                    with open(f"{D}/inst.cnf", "w") as f:
                        VR, np_ = emit({x: adj[x] & Rv for x in Rv}, len(M), f,
                                       f"327 component of {n} ({len(C)} vertices) minus N[{n}]")
                    what = f"IS >= {len(M)} in C-N[n] refuted ({np_}-clique partition), so IS >= {len(M)+1} in C"
                r = subprocess.run([SOL, "-q", "--modelalllits=true", f"{D}/inst.cnf", f"{D}/proof.drat"],
                                   capture_output=True, text=True)
                if len(C) > maxc and "s SATISFIABLE" in r.stdout:
                    pos = {int(t) for l in r.stdout.splitlines() if l.startswith("v ") for t in l.split()[1:]
                           if int(t) > 0}
                    S = [x for x in map(int, open(W).read().split()) if x not in inC] + [n] + \
                        [x for i, x in enumerate(VR) if i + 1 in pos]
                    open(Wn, "w").write(" ".join(map(str, sorted(S))) + "\n")
                    os.remove(f"{D}/proof.drat")
                    v += 1; how = "witness of size a(n-1)+1 (SAT on the clique-cover CNF)"
                else:
                    assert "s UNSATISFIABLE" in r.stdout, f"n={n}: expected UNSAT on the component"
                    d = subprocess.run([DRAT, f"{D}/inst.cnf", f"{D}/proof.drat", "-t", "100000"],
                                       capture_output=True, text=True).stdout.replace("\r", "")
                    assert "\ns VERIFIED" in "\n" + d, f"n={n}: drat-trim did not verify"
                    # a(n) = a(n-1): the previous witness still works (it lies in 1..n-1)
                    S = sorted(int(x) for x in open(W).read().split())
                    open(Wn, "w").write(" ".join(map(str, S)) + "\n")
                    how = f"MIS(C-n) = {len(M)} (witness in log), {what}, #C = {len(C)}"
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
