# Certified values of extremal divisibility sequences attached to Erdős problems

**Joaquim Manji Jung** (Paris)

*Working paper, version of 3 December 2026. This document is updated as new terms are certified; the data and code
are at github.com/joaquimmj/erdos-oeis-cells.*

## Abstract

Several Erdős problems ask for the largest subset of $\{1,\dots,n\}$ avoiding a multiplicative pattern, and the
corresponding OEIS sequences were known only for small $n$. For Erdős problem #1062 (OEIS A038372: the largest subset
of $\{1,\dots,n\}$ in which no element divides two others) we certify $a(n)$ for all $n \le 2000$; the previous
frontier was $n = 68$. Each value comes with an explicit extremal set, and each step where the sequence does not
increase comes with a refutation in the DRAT format, checked by `drat-trim`. The main ingredient is a cardinality
encoding whose totalizer tree follows the partition of $\{1,\dots,n\}$ into classes $m\cdot\{2^i3^j\}$. With it, a
step that needed about 100 CPU-hours of cube-and-conquer (at $n=141$) is refuted in under a second. We also observe
that a simple class-partition upper bound $U(n)$ is *exact* for every $n \le 2000$. If this held for all $n$, it would
give the constant $\lim a(n)/n$ as an explicit series. For Erdős problem #327 (OEIS A384927) we extend the b-file from
$n = 5000$ to $n = 5060$. The steps inside the giant component of the graph (about 1,800 vertices), where plain SAT
encodings did not finish, are refuted in minutes by the same idea: a totalizer over a partition of the vertices into
cliques taken from a minimum clique cover.

## 1. The problems

**#1062.** Let $a(n)$ be the largest size of $S \subseteq \{1,\dots,n\}$ with no $x, y, z \in S$, $x < y < z$, such
that $x \mid y$ and $x \mid z$ ("fork-free" sets). Erdős asked how large $a(n)$ is and whether $\lim a(n)/n$ is
irrational [Guy, B24; Bloom, #1062]. The interval $(n/3, n]$ shows $a(n) \ge \lceil 2n/3\rceil$. Lebensold proved
$0.6725\,n \le a(n) \le 0.6736\,n$ for large $n$ [Le76]. Davis showed $a(n) = c_2 n + o(n)$ with an effectively
computable $c_2 \ge 0.67296$ [Davis]. OEIS A038372 listed $a(1..44)$. MaliciousMusic certified $a(45..68)$ with
witnesses, DRAT proofs and Lean [MM].

**#327.** Let $a(n)$ be the largest size of $S \subseteq \{1,\dots,n\}$ with no two distinct $x, y \in S$ such that
$(x+y) \mid xy$ (OEIS A384927). Kesarwani's b-file gives $n \le 5000$.

## 2. Certification standard

For both sequences $a(n-1) \le a(n) \le a(n-1) + 1$ (delete $n$). So each step is a single yes/no question: is there
an admissible set of size $v = a(n-1)+1$?

- **Yes:** we exhibit the set. It is checked by an independent program written directly from the definition
  (`src/verify.py`).
- **No:** we produce a CNF formula that every admissible set of size $\ge v$ would satisfy. A SAT solver (CaDiCaL)
  refutes it, and the refutation is checked by `drat-trim` ("s VERIFIED"). The SHA-256 of every CNF and proof is
  recorded in `results/`.
- **Free:** if $n$ lies in no forbidden configuration, then $a(n) = a(n-1) + 1$ with no computation (`src/trivial.py`).

No value relies on an unchecked solver answer.

## 3. The class-totalizer encoding (#1062)

The fork constraints are the clauses $\lnot x_a \lor \lnot x_b \lor \lnot x_c$ for every $a \mid b$, $a \mid c$,
$a < b < c \le n$. The cardinality constraint $\sum x_i \ge v$ is the hard part. A sequential counter over
$1,\dots,n$ (the encoding used up to $n = 146$) hides the arithmetic structure, so the solver has to rediscover it.
Around $n = 140$ the steps where $a(n) = a(n-1)$ cost tens of CPU-hours, even after splitting each into $2^8$ cubes.

Write each $k \le n$ uniquely as $k = m\,2^i3^j$ with $\gcd(m,6) = 1$. The classes
$$C_m = m\cdot\{\,2^i3^j \le n/m\,\},\qquad \gcd(m,6)=1,$$
partition $\{1,\dots,n\}$. Inside a class, divisibility is the product order on the exponents $(i,j)$. We encode
$\sum x_i \ge v$ with a totalizer [Bailleux–Boufkhad] whose binary tree first merges the leaves of each class, then
merges the classes, smallest first (`src/gen_tot.py`).

*Soundness.* A totalizer node $r_k$ means "at least $k$ leaves below are true". Its clauses
$\lnot r_k \lor A_{i+1} \lor B_{k-i}$ are satisfied by the true counts for any tree shape, provided every number
$1..n$ is exactly one leaf (asserted in the code). Hence a refutation proves $a(n) < v$. The fork clauses are
identical to those of the earlier generator (tested).

*Effect.* The internal nodes now carry exactly the quantities $|S \cap C_m|$. Bounds on fork-free subsets of a
3-smooth grid are short to state on these nodes, and the solver learns them once per class shape.

| $n$ | method | time to refute $a(n)+1$ (solve + check) |
|---|---|---|
| 141 | sequential counter, 256 cubes | 55.7 h + 47.6 h (CPU) |
| 144 | sequential counter, 256 cubes | 18.9 h + 16.0 h (CPU) |
| 147 | sequential counter | no answer in 1 h |
| 147 | class totalizer | 0.08 s + 0.3 s |
| 1878 | class totalizer (slowest step $\le 2000$) | 38.4 s + 17.4 s |

The encoding uses no earlier term and no unit clause $x_n$. Re-running it on $n = 2..146$ reproduces every earlier
verdict in 6 seconds.

## 4. Results for A038372

$a(n)$ is certified for all $n \le 2000$: $a(2000) = 1346$. Between $n = 69$ and $2000$ there are 632 steps with
$a(n) = a(n-1)$, each refuted with a DRAT proof checked by `drat-trim`, and 1300 steps with a new extremal set.

| $n$ | 100 | 200 | 500 | 1000 | 1500 | 2000 |
|---|---|---|---|---|---|---|
| $a(n)$ | 68 | 136 | 337 | 673 | 1009 | 1346 |
| $a(n)/n$ | 0.680 | 0.680 | 0.674 | 0.673 | 0.673 | 0.673 |

Full table, witnesses and hashes: `drafts/b038372.txt`, `results/A038372.md`, `witnesses/`.

**Independent checks.**
- All witnesses for $1001 \le n \le 2000$ were re-checked by a checker sharing no code with the repository.
- An exact LP branch-and-bound with rational dual certificates agrees for $n \le 218$.
- An independent MILP agrees for $n \le 520$.
- The class bound of §5 agrees for $n \le 2000$.

## 5. The class-partition bound

Let $G$ be a finite set of primes, let $P = \prod_{p\in G} p$, and let $F_G(N)$ be the largest fork-free subset of
the $G$-smooth numbers $\le N$. Multiplication by $m$ preserves divisibility, and the classes
$m\cdot\{G\text{-smooth} \le n/m\}$ with $\gcd(m,P)=1$ partition $\{1,\dots,n\}$. A fork-free set is fork-free in
each class, so
$$a(n) \;\le\; U_G(n) := \sum_{\substack{m \le n\\ \gcd(m,P)=1}} F_G(\lfloor n/m\rfloor).$$

**Observation.**
- $U_{\{2,3,5\}}(n) = a(n)$ for every $n \le 2000$.
- $U_{\{2,3\}}(n) = a(n)$ except for $270 \le n \le 319$, where it exceeds $a(n)$ by 1.

The inequality is elementary. The equality is an empirical fact for $n \le 2000$, not a theorem. If
$a(n) = U_G(n)$ held for all $n$ with a fixed finite $G$, then
$$\lim_{n\to\infty}\frac{a(n)}{n} \;=\; \frac{\varphi(P)}{P}\sum_{N\ge 1}\frac{F_G(N)-F_G(N-1)}{N},$$
an explicit series in the jumps of $F_G$. (This follows by counting, for each $N$, the $m$ coprime to $P$ with
$\lfloor n/m\rfloor \ge N$.) The decomposition into smooth classes is close in spirit to Lebensold's argument
[Le76]; whether exactness was known is being checked. Testing the identity far beyond $n = 2000$, and trying to prove
it, is work in progress.

## 6. Results for A384927 (#327)

Two numbers $x < y$ are adjacent when $(x+y) \mid xy$, and $a(n)$ is the maximum independent set (MIS) of this
graph $G_n$ on $\{1,\dots,n\}$. Going from $n-1$ to $n$ only changes the connected component $C$ of $n$, so
$$a(n) - a(n-1) = \mathrm{MIS}(C) - \mathrm{MIS}(C - n),$$
and $\mathrm{MIS}(C-n) = m$ is the size of the optimal set for $n-1$ restricted to $C$. Starting from
$a(5000) = 3528$ (Kesarwani's b-file), each step is one of:

- **free:** $n$ has no neighbour, so $a(n) = a(n-1)+1$;
- **witness:** an explicit independent set of size $a(n-1)+1$;
- **small component:** a DRAT-checked refutation of "independent set of size $m+1$ in $C$";
- **giant component.** About 1,800 vertices. Any independent set of size $m+1$ in $C$ must contain $n$, so removing
  $n$ leaves an independent set of size $m$ in $R = C - N[n]$. We partition $R$ into cliques. A clique holds at most
  one element of an independent set, so a totalizer whose leaves are the cliques (capacity 1 each) encodes
  "independent set of size $\ge m$ in $R$" soundly, whatever the partition.

**The size of the partition decides everything.**
- A greedy partition of $R$ (1775 vertices for $n = 5016$) has 928 cliques against a target of 838. The solver could
  not close a gap of 90, even after branching.
- A minimum integer clique cover over the maximal cliques (an integer program solved by HiGHS), with repeated vertices
  removed, has 848 cliques. With it, CaDiCaL refutes the single CNF in about 30 s, and `drat-trim` checks the proof.
- No reduction rule, branching or earlier term other than $a(n-1)$ is needed.

| $n$ | $\lvert C\rvert$ | $m$ | cliques | total time (build, solve, check) |
|---|---|---|---|---|
| 5016 | 1789 | 838 | 848 | 218 s |
| 5022 | 1790 | 838 | 850 | 732 s |
| 5031 | 1794 | 840 | 853 | 2966 s |
| 5040 | 1797 | 842 | 850 | 151 s |
| 5060 | 1799 | 843 | 855 | 1154 s |

So $a(5016) = 3542$ and, more generally, $a(5001..5060) = 3529, \dots, 3573$ (`drafts/b384927.txt`). All rows
$n \ge 5016$ were re-checked by independent programs:
- the graph rebuilt from the definition;
- every witness checked;
- each CNF checked against its intended meaning (every edge of $R$ present, the leaves are cliques partitioning $R$,
  the root threshold equals $m$);
- `drat-trim` re-run on 5016, 5022 and 5040.

The clique-cover encoding is the analogue, for independent sets, of the class totalizer of §3. In both cases the
counting tree follows a partition into pieces on which the constraint gives an easy local bound.

## 7. Reproducibility

```sh
python3 tests/test_all.py                 # definitions, checkers, encodings
python3 src/gen_tot.py 147 100 > c.cnf    # class-totalizer CNF; cadical c.cnf p.drat; drat-trim c.cnf p.drat
python3 src/extend_tot.py 2001 2100       # continue A038372 (needs CaDiCaL and drat-trim)
python3 src/extend327.py 5060 3573 5100  # continue A384927 (also needs highspy)
python3 src/verify.py 1062 2000 witnesses/1062-n2000.txt
```

## Credits

- Terms $a(45..68)$ of A038372 are due to MaliciousMusic [MM]; our chain starts from their $a(68) = 46$, and we
  re-derived $a(60..68)$ independently.
- Terms $a(1..5000)$ of A384927 are due to Yifan Xie ($n \le 84$) and Sharvil Kesarwani.

## References

- [Bailleux–Boufkhad] O. Bailleux, Y. Boufkhad, *Efficient CNF encoding of Boolean cardinality constraints*, CP 2003.
- [Bloom] T. F. Bloom, Erdős Problems #1062 and #327, erdosproblems.com.
- [Davis] D. Davis, on Erdős problem #1062: $f(n) = c_2 n + o(n)$, github.com/damek/1062 (2026).
- [Guy] R. K. Guy, *Unsolved Problems in Number Theory*, 3rd ed., Springer 2004, Problem B24.
- [Le76] K. Lebensold, *A divisibility problem*, Studies in Appl. Math. 56 (1976/77), 291–294.
- [MM] MaliciousMusic, A038372 certificates, github.com/MaliciousMusic/A038372-certificates (2026).
- [OEIS] OEIS Foundation, A038372, A384927.
- Tools: CaDiCaL (A. Biere et al.), drat-trim (M. Heule, N. Wetzler, W. Hunt).
