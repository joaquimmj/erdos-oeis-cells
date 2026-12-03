#!/usr/bin/env python3
"""CNF "independent set of size >= k" on a graph, with |S| >= k encoded by a totalizer whose leaves are the parts of
a clique PARTITION. Used for #327 (A384927) on the large component of the conflict graph.

Clique partition: all maximal cliques (Bron-Kerbosch with pivot), then a minimum integer clique cover
(min sum y_Q, sum_{Q ni v} y_Q >= 1, y binary) solved by HiGHS (highspy, single thread, time limit: a good cover is
enough), then made disjoint by giving each vertex to the first chosen clique containing it (a subset of a clique is
a clique). The number of parts is an upper bound on the MIS, so the closer it is to k, the easier the refutation.
Totalizer tree: recursive spectral bisection of the quotient graph of the parts (keeps adjacent parts together).

CNF: variables 1..|V| are the vertices in increasing order (the map is in a 'c map' line); edge clauses -x_a | -x_b;
leaf of part Q: output r with clause -r | OR_{v in Q} x_v; merge of children A, B (capacity = number of parts below):
outputs R_1..R_s (s = min(cap, k)) with clauses -R_j | A_{i+1} | B_{j-i} for 0 <= i < j (a literal is dropped when
its index exceeds that child's capacity); root: unit R_k.
Soundness: for an independent set S with |S| >= k, x_v = [v in S] and, at every node with vertex set L,
r_j = [|S ∩ L| >= j] satisfy every clause. A part is a clique, so |S ∩ Q| <= 1 and the leaf clause holds; at a merge,
|S ∩ (A ∪ B)| >= j implies |S ∩ A| >= i+1 or |S ∩ B| >= j-i for every i, and a count above a child's capacity is
impossible (one vertex per part at most). Every vertex is in exactly one part (asserted), so the root counts |S|.
Hence UNSAT (checked by drat-trim) => MIS < k; SAT => the x-part of the model is an independent set of size >= k.

usage: python3 src/cover327.py n k > f.cnf     (graph: the component of n in G_n minus N[n], see extend327.py)
"""
import os, sys
import highspy
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from gen_cnf import write

def max_cliques(adj):
    out = []
    def bk(R, P, X):
        if not P and not X:
            out.append(sorted(R)); return
        u = max(sorted(P | X), key=lambda w: len(adj[w] & P))
        for v in sorted(P - adj[u]):
            bk(R | {v}, P & adj[v], X & adj[v]); P = P - {v}; X = X | {v}
    bk(set(), set(adj), set())
    return sorted(out)

def clique_partition(adj, time_limit=120):
    V = sorted(adj); idx = {v: i for i, v in enumerate(V)}
    cls = max_cliques(adj)
    h = highspy.Highs()
    h.setOptionValue("output_flag", False); h.setOptionValue("threads", 1)
    h.setOptionValue("time_limit", float(time_limit))
    h.addCols(len(cls), np.ones(len(cls)), np.zeros(len(cls)), np.ones(len(cls)), 0, np.array([], np.int32),
              np.array([], np.int32), np.array([], np.float64))
    h.changeColsIntegrality(len(cls), np.arange(len(cls), dtype=np.int32),
                            np.array([highspy.HighsVarType.kInteger] * len(cls)))
    rows = [[] for _ in V]
    for j, c in enumerate(cls):
        for v in c:
            rows[idx[v]].append(j)
    starts = np.cumsum([0] + [len(r) for r in rows[:-1]]).astype(np.int32)
    ind = np.array([j for r in rows for j in r], np.int32)
    h.addRows(len(V), np.ones(len(V)), np.full(len(V), highspy.kHighsInf), len(ind), starts, ind,
              np.ones(len(ind)))
    h.run()
    y = h.getSolution().col_value
    chosen = [c for j, c in enumerate(cls) if y[j] > 0.5]
    left, parts = set(V), []
    for c in sorted(chosen, key=lambda c: (-len(c), c)):
        p = [v for v in c if v in left]
        if p:
            parts.append(p); left -= set(p)
    parts += [[v] for v in sorted(left)]          # only if the MILP stopped without a feasible cover
    return parts

def bisect_tree(parts, adj):
    """nested pairs of part indices: recursive spectral bisection of the quotient graph of the parts."""
    where = {v: i for i, P in enumerate(parts) for v in P}
    def rec(ids):
        if len(ids) <= 2:
            return ids if len(ids) == 2 else ids[0]
        pos = {p: i for i, p in enumerate(ids)}
        L = np.zeros((len(ids), len(ids)))
        for p in ids:
            for v in parts[p]:
                for u in adj[v]:
                    q = where[u]
                    if q in pos and q != p:
                        L[pos[p], pos[q]] -= 1; L[pos[p], pos[p]] += 1
        L += 1e-6 * np.eye(len(ids))              # disconnected pieces are fine
        order = [ids[i] for i in np.argsort(np.linalg.eigh(L)[1][:, 1], kind="stable")]
        h = len(order) // 2
        return [rec(order[:h]), rec(order[h:])]
    return rec(list(range(len(parts))))

def build(adj, k, parts=None, time_limit=120):
    """adj: vertex -> set of neighbours. Returns (clauses, nvars, vertex order, number of parts); 1 <= k."""
    V = sorted(adj); var = {v: i + 1 for i, v in enumerate(V)}
    parts = parts or clique_partition(adj, time_limit)
    assert sorted(v for P in parts for v in P) == V, "parts must partition the vertices"
    assert all(b in adj[a] for P in parts for a in P for b in P if a != b), "part is not a clique"
    cl = [[-var[a], -var[b]] for a in V for b in sorted(adj[a]) if a < b]
    nxt = [len(V) + 1]
    def node(t):
        if isinstance(t, int):
            r = nxt[0]; nxt[0] += 1
            cl.append([-r] + [var[v] for v in parts[t]])
            return [r]
        A, B = node(t[0]), node(t[1])
        s = min(len(A) + len(B), k)
        R = list(range(nxt[0], nxt[0] + s)); nxt[0] += s
        for j in range(1, s + 1):
            for i in range(j):
                c = [-R[j - 1]]
                if i + 1 <= len(A): c.append(A[i])
                if j - i <= len(B): c.append(B[j - i - 1])
                cl.append(c)
        return R
    root = node(bisect_tree(parts, adj))
    cl.append([root[k - 1]] if len(root) >= k else [])
    return cl, nxt[0] - 1, V, len(parts)

def emit(adj, k, out, comment, time_limit=120):
    cl, nv, V, np_ = build(adj, k, time_limit=time_limit)
    out.write("c map " + " ".join(map(str, V)) + "\n")
    write(cl, nv, out, f"{comment}, IS >= {k}, clique partition of {np_} parts")
    return V, np_

if __name__ == "__main__":
    from comp327 import comp_of
    n, k = int(sys.argv[1]), int(sys.argv[2])
    C, adj0 = comp_of(n)
    R = set(C) - adj0[n] - {n}
    emit({x: adj0[x] & R for x in R}, k, sys.stdout, f"327 component of {n} minus N[{n}]")
