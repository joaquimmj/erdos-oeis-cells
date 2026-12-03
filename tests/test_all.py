#!/usr/bin/env python3
"""All checks. Only t_cover327 needs a SAT solver (CaDiCaL at ../tools/cadical/build/cadical, or $SOLVER; skipped if
absent). Run: python3 tests/test_all.py  (about 2-4 minutes)."""
import glob, json, os, random, sys
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from problems import SUPPORTS
from verify import CHECK
from exact_small import table
from trivial import in_support
from gen_cnf import build

def oeis(seq):
    return [int(x) for x in open(os.path.join(ROOT, "data/oeis", seq + ".txt")).read().replace(" ", "").split(",")]

def t_definitions():
    for prob, seq, N in [("1062", "A038372", 22), ("327", "A384927", 24), ("302", "A390395", 24),
                         ("773", "A390813", 18), ("301", "A390394", 16)]:
        got, _ = table(prob, N)
        assert got == oeis(seq)[:N], (prob, got)
        print(f"[ok] {prob}: a(1..{N}) recomputed from scratch = OEIS {seq}")

def t_supports_vs_checker():
    rnd = random.Random(1)
    for prob, n, trials in [("1062", 30, 400), ("327", 40, 400), ("302", 40, 400), ("773", 30, 400), ("301", 18, 150)]:
        sups = SUPPORTS[prob](n)
        for _ in range(trials):
            S = {x for x in range(1, n + 1) if rnd.random() < rnd.choice([0.2, 0.4, 0.6])}
            by_sup = any(set(s) <= S for s in sups)
            by_chk = CHECK[prob](S, n) is not None
            assert by_sup == by_chk, (prob, sorted(S))
        print(f"[ok] {prob}: support list and independent checker agree on {trials} random sets (n={n})")

def satisfied(clauses, nv, xs):
    val = {i + 1: b for i, b in enumerate(xs)}
    changed = True
    while changed:
        changed = False
        for c in clauses:
            if any(val.get(abs(l)) == (l > 0) for l in c):
                continue
            free = [l for l in c if abs(l) not in val]
            if len(free) == 1:
                val[abs(free[0])] = free[0] > 0; changed = True
    for v in range(1, nv + 1):
        val.setdefault(v, False)
    return all(any(val[abs(l)] == (l > 0) for l in c) for c in clauses)

def t_prior_witnesses():
    # 1062: MaliciousMusic certificates n = 45..68
    files = sorted(glob.glob(os.path.join(ROOT, "prior_work/malicious1062/terms/n*/witness.txt")))
    for f in files:
        n = int(os.path.basename(os.path.dirname(f))[1:])
        S = [int(x) for x in open(f).read().split("#")[0].split()] if False else \
            [int(t) for line in open(f) if not line.startswith("#") for t in line.split()]
        assert CHECK["1062"](set(S), n) is None and max(S) <= n
    claim68 = [int(t) for line in open(files[-1]) if not line.startswith("#") for t in line.split()]
    assert len(claim68) == 46
    print(f"[ok] 1062: {len(files)} prior witnesses (n=45..68) valid; a(68) witness has 46 elements")
    # CNF accepts the n=68 witness at v=46, rejects it at v=47
    cl, nv = build("1062", 68, 46)
    assert satisfied(cl, nv, [x in set(claim68) for x in range(1, 69)])
    cl, nv = build("1062", 68, 47)
    assert not satisfied(cl, nv, [x in set(claim68) for x in range(1, 69)])
    print("[ok] 1062: CNF accepts the 46-element witness at v=46 and rejects it at v=47")
    # 773: Eldergenix a(70), a(73), a(76) witnesses
    d = json.load(open(glob.glob(os.path.join(ROOT, "prior_work/eldergenix-773/packages/a76-*/object/a76.json"))[0]))
    for n, key, size in [(76, "witness", 35), (73, "witness_73", 34), (70, "witness_70", 33)]:
        assert len(d[key]) == size and CHECK["773"](set(d[key]), n) is None
        cl, nv = build("773", n, size)
        assert satisfied(cl, nv, [x in set(d[key]) for x in range(1, n + 1)])
    print("[ok] 773: Eldergenix witnesses for n=70,73,76 valid (sizes 33,34,35) and accepted by the CNF")
    # 864: pw 20-point witness in [1,153]
    B = (0, 1, 6, 10, 23, 26, 34, 41, 53, 55)
    W = sorted(x + 1 for x in B + tuple(152 - b for b in B))
    assert len(W) == 20 and max(W) == 153 and CHECK["864"](set(W), 153) is None
    print("[ok] 864: pw 20-point witness valid in {1..153}")

def t_free_terms():
    for prob, seq, N in [("327", "A384927", 68), ("302", "A390395", 68), ("773", "A390813", 68)]:
        a = oeis(seq)
        for n in range(2, N + 1):
            if in_support(prob, n) is False:
                assert a[n - 1] == a[n - 2] + 1, (prob, n)
    a = oeis("A390394")
    for p in [23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]:
        assert a[p - 1] == a[p - 2] + 1
    assert in_support("327", 5001) is False and in_support("327", 5002) is True
    assert in_support("301", 73) is False
    print("[ok] free-term rule matches OEIS everywhere it applies; 5001 free for #327, 73 free for #301, 5002 not free")

def t_gen_tot():
    # gen_tot.py differs from gen_cnf.py only in the encoding of |S| >= v: identical fork clauses
    import gen_tot
    for n in (30, 99, 147):
        fork = lambda cl: {tuple(c) for c in cl if len(c) == 3 and all(-n <= l < 0 for l in c)}
        a, _ = build("1062", n, 2 * n // 3)
        b, _ = gen_tot.build(n, 2 * n // 3)
        assert fork(a) == fork(b) and len(fork(a)) == len(SUPPORTS["1062"](n)), n
    print("[ok] 1062: gen_tot.py has exactly the fork clauses of gen_cnf.py (n = 30, 99, 147)")

def mis_bf(adj):
    """exact MIS size by branching (degree <= 1 vertices are taken)."""
    if not adj:
        return 0
    v = min(adj, key=lambda x: len(adj[x]))
    def drop(rm):
        return {x: a - rm for x, a in adj.items() if x not in rm}
    if len(adj[v]) <= 1:
        return 1 + mis_bf(drop(adj[v] | {v}))
    u = max(adj, key=lambda x: len(adj[x]))
    return max(mis_bf(drop({u})), 1 + mis_bf(drop(adj[u] | {u})))

def t_cover327():
    # cover327: clique-partition totalizer CNF is SAT at k = MIS and UNSAT at MIS + 1 on every component of G_300,
    # and the reduction of extend327.py (a(n) = a(n-1)+1 iff MIS(C - N[n]) >= MIS(C - n)) matches the b-file
    import subprocess
    from comp327 import components
    from cover327 import build
    a = {int(l.split()[0]): int(l.split()[1]) for l in open(os.path.join(ROOT, "data/oeis/b384927.txt"))
         if l.strip() and not l.startswith("#")}
    comps, adj0 = components(300)
    sub = lambda S: {x: adj0[x] & S for x in S}
    sizes = [mis_bf(sub(set(c))) for c in comps]
    assert sum(sizes) == a[300]
    for n in range(2, 301):
        C = next(c for c in components(n)[0] if n in c)
        R, Cn = set(C) - adj0[n] - {n}, set(C) - {n}
        assert (mis_bf(sub(R)) >= mis_bf(sub(Cn))) == (a[n] == a[n - 1] + 1), n
    sol = os.environ.get("SOLVER", os.path.join(ROOT, "../tools/cadical/build/cadical"))
    if not os.path.exists(sol):
        print("[skip] cover327 SAT/UNSAT check: no CaDiCaL"); return
    for c, m in zip(comps, sizes):
        if len(c) < 2:
            continue
        g = sub(set(c))
        for k in (m, m + 1):
            cl, nv, V, _ = build(g, k)
            r = subprocess.run([sol, "-q", "--modelalllits=true"], capture_output=True, text=True,
                               input=f"p cnf {nv} {len(cl)}\n" + "".join(" ".join(map(str, x)) + " 0\n" for x in cl))
            if k == m + 1:
                assert "s UNSATISFIABLE" in r.stdout, (len(c), k)
                continue
            pos = {int(t) for l in r.stdout.splitlines() if l.startswith("v ") for t in l.split()[1:] if int(t) > 0}
            S = {x for i, x in enumerate(V) if i + 1 in pos}
            assert "s SATISFIABLE" in r.stdout and len(S) >= k and all(not (g[x] & S) for x in S), (len(c), k)
    print(f"[ok] 327: cover327 CNF SAT at MIS, UNSAT at MIS+1 on the {sum(len(c) > 1 for c in comps)} components of "
          f"G_300 (largest {max(map(len, comps))}); C - N[n] reduction matches a(2..300)")

if __name__ == "__main__":
    t_definitions(); t_supports_vs_checker(); t_prior_witnesses(); t_free_terms(); t_gen_tot(); t_cover327()
    print("ALL TESTS PASSED")
