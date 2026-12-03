#!/usr/bin/env python3
"""Extend A038372 with the class-totalizer CNF (src/gen_tot.py), one cell per n, v = a(n-1)+1:
SAT -> a(n) = v, witness checked by verify.py;  UNSAT -> drat-trim must say s VERIFIED, a(n) = a(n-1).
usage: python3 src/extend_tot.py n0 n1 [--calibrate]
  reads a(n0-1) and its witness from drafts/b038372.txt / witnesses/; appends rows to results/A038372.md,
  writes witnesses/1062-n<n>.txt and drafts/b038372.txt lines. --calibrate: only compare verdicts with the
  b-file for n0..n1 (nothing written).
"""
import hashlib, os, subprocess, sys, time
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from gen_cnf import write
from gen_tot import build
CADICAL = os.environ.get("SOLVER", os.path.join(ROOT, "../tools/cadical/build/cadical"))
DRAT = os.environ.get("DRAT", os.path.join(ROOT, "../tools/drat-trim/drat-trim"))
WORK = os.path.join(ROOT, "cells/tot")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def cell(n, v):
    os.makedirs(WORK, exist_ok=True)
    cnf, prf = f"{WORK}/{n}_{v}.cnf", f"{WORK}/{n}_{v}.drat"
    cl, nv = build(n, v)
    with open(cnf, "w") as f:
        write(cl, nv, f, f"1062 n={n} v={v} class-totalizer (src/gen_tot.py)")
    t0 = time.time()
    out = subprocess.run([CADICAL, "-q", "--modelalllits=true", cnf, prf], capture_output=True, text=True).stdout
    ts = time.time() - t0
    if "s SATISFIABLE" in out:
        w = [int(t) for l in out.splitlines() if l.startswith("v ") for t in l.split()[1:] if 0 < int(t) <= n]
        os.remove(prf); os.remove(cnf)
        return "SAT", w, ts, None
    assert "s UNSATISFIABLE" in out, out[-500:]
    t1 = time.time()
    d = subprocess.run([DRAT, cnf, prf, "-t", "100000"], capture_output=True, text=True).stdout.replace("\r", "")
    line = next((l for l in d.splitlines() if l.startswith("s ")), "")
    info = (sha(cnf), sha(prf), line, ts, time.time() - t1)
    os.remove(prf); os.remove(cnf)
    return "UNSAT", None, ts, info

def main():
    a = sys.argv[1:]
    n0, n1, calib = int(a[0]), int(a[1]), "--calibrate" in a
    B = dict(tuple(map(int, l.split())) for l in open(os.path.join(ROOT, "drafts/b038372.txt")) if l.strip())
    prev = B[n0 - 1]
    W = os.path.join(ROOT, f"witnesses/1062-n{n0 - 1}.txt")
    for n in range(n0, n1 + 1):
        verdict, w, ts, info = cell(n, prev + 1)
        if calib:
            ok = (verdict == "SAT") == (B[n] == B[n - 1] + 1) and (info is None or info[2] == "s VERIFIED")
            print(n, verdict, f"{ts:.2f}s", "OK" if ok else "MISMATCH", flush=True)
            assert ok
            prev = B[n]; continue
        R = os.path.join(ROOT, "results/A038372.md")
        if verdict == "SAT":
            prev += 1
            W = os.path.join(ROOT, f"witnesses/1062-n{n}.txt")
            open(W, "w").write(" ".join(map(str, sorted(w))) + "\n")
            row = f"| {n} | {prev} | SAT, a(n-1)+1 (class-totalizer) | witnesses/1062-n{n}.txt | – | – | – (a(n) ≤ a(n-1)+1) | {ts:.1f}s |"
        else:
            assert info[2] == "s VERIFIED", info
            new = os.path.join(ROOT, f"witnesses/1062-n{n}.txt")
            open(new, "w").write(open(W).read()); W = new
            row = (f"| {n} | {prev} | UNSAT for {prev + 1} (class-totalizer, src/gen_tot.py) | witnesses/1062-n{n}.txt | "
                   f"`{info[0]}` | `{info[1]}` | s VERIFIED | {info[3]:.1f}s solve + {info[4]:.1f}s drat |")
        chk = subprocess.run([sys.executable, os.path.join(ROOT, "src/verify.py"), "1062", str(n), W],
                             capture_output=True, text=True).stdout
        assert f"|S|={prev}: OK" in chk, chk
        open(R, "a").write(row + "\n")
        with open(os.path.join(ROOT, "drafts/b038372.txt"), "a") as f:
            f.write(f"{n} {prev}\n")
        print(f"a({n}) = {prev}  {verdict}  {ts:.2f}s", flush=True)

if __name__ == "__main__":
    main()
