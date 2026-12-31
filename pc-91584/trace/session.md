# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91584. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T09:52:58 to 2026-12-31T10:27:12.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T09:52:58

[Instruction text removed. It starts the work on PC-91584 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T09:53:01

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-91584 | head -40; cat [agent-state path redacted] 2>/dev/null | head -20
````

### TOOL CALL Bash  2026-12-31T09:53:02

````
command:
cd /WORK; cat notes_plan.md | cut -c1-3000 | head -150
````

### TOOL RESULT  2026-12-31T09:53:02

````
Thu Dec 31 09:53:01 UTC 2026
.:
total 164
drwxrwxr-x    7 user user  4096 Dec 31 09:52 .
drwxrwxr-x 1803 user user 69632 Dec 31 09:52 ..
-rw-rw-r--    1 user user  6343 Dec 31 09:42 notes_statement.md
-rw-rw-r--    1 user user 12099 Dec 31 09:49 code_search.md
drwxrwxr-x    7 user user  4096 Dec 31 09:50 dl
drwxrwxr-x    2 user user  4096 Dec 31 09:36 input
drwxrwxr-x    2 user user  4096 Dec 31 09:42 out
-rw-rw-r--    1 user user  5326 Dec 31 09:42 notes_plan.md
-rw-rw-r--    1 user user  6240 Dec 31 09:52 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 09:40 probe
drwxrwxr-x    3 user user  4096 Dec 31 09:49 runs
-rw-rw-r--    1 user user     0 Dec 31 09:52 setup_record.json.lock

input:
total 32
drwxrwxr-x 2 user user 4096 Dec 31 09:36 .
drwxrwxr-x 7 user user 4096 Dec 31 09:52 ..
-rw-rw-r-- 1 user user    2 Dec 31 09:36 accepted_results.json
-rw-rw-r-- 1 user user 3288 Dec 31 09:36 problem.json
-rw-rw-r-- 1 user user 1195 Dec 31 09:36 proposal_comments.md
-rw-rw-r-- 1 user user 3736 Dec 31 09:36 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 31 09:36 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 09:36 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 09:42 .
drwxrwxr-x 7 user user 4096 Dec 31 09:52 ..
-rw-rw-r-- 1 user user  618 Dec 31 09:52 log.md
-rw-rw-r-- 1 user user 1576 Dec 31 09:52 sources.md
   63  1066  6343 notes_statement.md
   70   271 12099 code_search.md
   70   907  5326 notes_plan.md
   44  1015  6240 notes_literature.md
    0     1     2 input/accepted_results.json
   52   380  3288 input/problem.json
   20   198  1195 input/proposal_comments.md
   52   534  3736 input/proposal_issue.md
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  536  6917 53611 total
0 issue(s) name PC-91584
````

### TOOL RESULT  2026-12-31T09:53:02

````
[setup line removed]

## Main target
Theorem. For every d >= 5, uniformly over unit vectors v,
  lim_{u->0} sqrt(u) rho_u(v) = (gamma_d/2) sqrt(d/kappa_d), which lies in (0,infinity).
Taking v = e_1 gives a_d(u). Answer to the question: YES, with an identified constant.
- gamma_d = lim E[D_n]/n, D_n = distance from S_0 to S_n in the graph traced by S[0,n] (chemical speed of one walk).
- kappa_d = lim E[cap(S[0,n])]/n, with cap(K) = sum_{x in K} e_K(x).

## What counts as settled
A complete proof for all d >= 5 of matching limsup and liminf. No unproved assumption and no numerical input. An expert judges it
(verification field: expert). The numbers for gamma, kappa are illustration only.

## Heuristic
Set n = 1/(kappa u). A walk segment of n steps meets a Poisson(1) number of other trajectories. At each contact two new arms start.
In time unit n and space unit sqrt n this is branching Brownian motion with covariance t I/d, one particle replaced by three at rate 1
(mean growth e^{2t}). Tilt theta: speed = min_theta (theta/(2d) + 2/theta) = 2/sqrt d, at theta = 2 sqrt d.
Cost gamma n per time unit, so a_d(u) ~ gamma n/(sqrt n * 2/sqrt d) = (gamma/2) sqrt(d/(kappa u)).

## Routes
### Route A (chosen): transfer the d=4 proof of Shmalo (Zenodo 25394496) to d >= 5
1. Metric of one walk is linear up to o(n), uniformly over index pairs. Routine: Fekete, blocks, Kolmogorov inequality.
   gamma > 0 by cut times (known, HLPS section 2.4 cites the source).
2. Capacity of a range is kappa n + o(n), upper tail exp(-c n^{1/2}) by subadditivity and Hoeffding. Routine. kappa > 0 by the energy bound.
3. Entrance law of a trajectory into a set A with u cap(A) <= C: both arms become independent Brownian motions. Routine. Prefix length
   between a^{2/(d-2)} and 1/u, a = cap(A).
4. Upper bound: independent trial (branching), exploration on a planar grid, comparison with supercritical site percolation on Z^2.
   Medium. EASIER than d=4: the interaction sum over the plane sum |z|^{2-d} converges, so the full grid Z^2 replaces the sparse grid.
5. Lower bound, local: first-moment count of block paths in a ball of radius R sqrt n, R = (log 1/u)^2. Medium. EASIER than d=4: a return
   after one skipped block costs u^{(d-4)/2} times logs, a power and not 1/log.
6. Lower bound, from local to large: two distant balls decouple after a small increase of u, then a multiscale induction. Routine
   transfer, L^{d-2} in place of L^2.
No step is open. Steps 3 to 6 need full rewriting with d >= 5 estimates.
### Route B: upper bound by subadditivity
a_d(u) n0 <= E D([0],[n0 e_1]) (stationarity: routine) at n0 = u^{-1/2} (log 1/u)^2. Then two clouds must meet (medium) and a second moment of D of
order (n0 u^{-1/2})^2 is needed (I did not verify a source). Fallback for step 4 only.
### Route C: compare u with u/4 through the coupling of HLPS (Theorem 1.2 type)
Would give existence of the limit by a Cauchy property with polynomial error. The scaling step for intersections is open to me. Not needed.

## Probe (probe/, runs/)
- Hardest step (5): P(block 2 meets block 0). d=5, n=16,64,256,1024: .0169,.0076,.0033,.0016, so n^{1/2} P = .068,.061,.052,.051.
  d=6: n P = .089,.089,.085, then .05 with one-digit counts. Matches n^{-(d-4)/2}, which is what step 5 needs.
- Step 1: max deviation from linearity over n falls .038,.026,.017,.011 for n=1000..64000 (d=5), faster for d=6,7.
- Constants: gamma_5=.652, kappa_5=.419 (finite n=64000). Predicted limits: 1.13 (d=5), 1.23 (d=6), 1.33 (d=7).
- Direct test of the statement, d=5 torus, one long walk, slab-to-slab slope times sqrt u, one sample each:
  u=.2: 1.28. u=.1: 1.29. u=.05: 1.23, 1.43, 1.24. u=.025: 1.20, 1.02, 1.17, 1.28, 1.10. u=.0125: 1.42, 1.08, 1.17.
  Noisy (spread about 0.4) with no visible drift. Consistent with 1.13, not evidence of a limit by itself.
- Checked by hand every place where d=4 enters the template. Each replacement goes the right way (list in notes_statement.md). No
[... 1325 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:53:04

````
command:
cd /WORK; cat notes_statement.md; cat notes_literature.md; cat out/log.md; cat out/sources.md
````

### TOOL RESULT  2026-12-31T09:53:04

````
# Brief for PC-91584

## Exact statement
Fix d >= 5. Random interlacements on Z^d at level u > 0. For finite A and x in A: e_A(x) = P_x(S_k not in A for all k >= 1), S simple symmetric
nearest-neighbour walk (not lazy). Trace in A: independent Poisson(u e_A(x)) numbers of walks from x in A, keep all visits to A and all steps with both
ends in A, also after re-entry. Graph: visited vertices, TRAVERSED undirected edges only. D_u = graph distance. [x]_u = Euclidean-closest visited
vertex, ties lexicographic. a_d(u) = lim D_u([0]_u,[n e_1]_u)/n (a.s., deterministic, given).
Question: for each fixed d >= 5, does lim_{u->0} sqrt(u) a_d(u) exist in (0,infinity)?
Success: full proof for every d >= 5 (or a refutation in one d). Verification: expert. No tolerance.
Normalization check: P(0 unvisited) = exp(-u/G(0,0)).

## Claim to prove
lim sqrt(u) rho_u(v) = (gamma/2) sqrt(d/kappa) uniformly in |v|=1. gamma = lim E D_n/n, kappa = lim E cap(S[0,n])/n.
Scales: n = 1/(kappa u) (round), h = gamma n, front speed 2/sqrt d in units (sqrt n per n steps).

## Bar
- eq. (2) and Theorem 1.1 of arXiv 2612.01051 (paper cache lines 95-121). Open problem 1: cache lines 237-249.
- Conjecture of u^{1/2} rho_u -> const * Euclidean norm is attributed there to arXiv 2112.13390 (cache lines 105-107).
- d=4: sqrt(u) rho_u -> gamma/sqrt(kappa), Zenodo 25394496, TeX in dl/tex4/main.tex (Corollary cor:answer, line 1700).

## Proof plan with d >= 5 replacements (template line numbers in dl/tex4/main.tex)
Constants: p_j(x) <= C j^{-d/2}, G(x) <= C|x|^{2-d}. a = cap(A). q(a) = C a^{2/(d-2)}.
0. Last exit: P_x(hit F at a time >= m) <= C cap(F) m^{1-d/2}. With cap(F) <= C/u, m = delta n: O_delta(u^{(d-4)/2}).
1. Metric lemma (l.218). E d_k(S_0,S_k) is subadditive, so gamma exists (Fekete). Blocks of N/(log N)^2 steps, surplus argument as in the template.
   gamma > 0: density of cut times in d >= 5 (elementary: far past and far future miss each other with high probability since
   sum j p_j(0) < infinity, then force the first L steps on both sides to be straight. Fill in details or cite a source you opened).
2. Capacity. kappa = lim by subadditivity. kappa > 0: cap >= (n+1)^2 / sum_{i,j} G(S_i,S_j), whose denominator has mean <= Cn, then Jensen.
   Tail: split m steps into about m^{1/2} blocks, Hoeffding gives P(cap > (1+xi) kappa m) <= exp(-c m^{1/2}). This beats every power of 1/u.
   Concentration below is also needed for the upper bound (window lemma): variance of the block sum plus E cap(2N) = 2 E cap(N) - o(N).
3. Past of an entering trajectory (l.484). a_i = sum_{x in A} P_x(no return in [1,i]). Same proof with q(a) in place of C a:
   a_i/a <= C(1 + q(a)/(i+1)). Error to remove conditioning after time m: C a m^{1-d/2}. Use prefix m with u^{-2/(d-2)} << m << 1/u.
4. Hitting mass (l.1251, eq:hit). (u/m) sum_{i<=m} a_i = u cap(F)(1+o(1)) uniformly when cap(F) <= C/u, by 3. With diameter tilt: factor 1 + C sqrt(delta) + o(1).
5. Fresh walk (l.421). Error sqrt(u cap K) sqrt(u(2b_N - b_{2N})), b_N = E cap(S[0,N]), and 2b_N - b_{2N} = o(N) by existence of kappa.
6. Overlap (l.933). Delta_u(A,F) <= C (1/u) dist^{2-d} (u cap A)(u cap F). At dist = M sqrt n |z| this is C u^{(d-4)/2} |z|^{2-d}, summable over z in Z^2.
7. Upper bound (l.964, l.1141). Full Z^2 grid (planar, spanned by v and an orthogonal w), breadth-first exploration, success probability 1-q at
   each site given the past. Need: at q small, with probability >= c uniformly in L, an open path (0,0)->(L,0) with at most (1+eta)L steps.
   Prove or cite for site percolation near density 1 (the template builds a sparse grid, lemma at l.826, which also works unchanged).
   Branching estimate l.898: mean 2, covariance tI/d, any speed c* < 2/sqrt d. Then the limit is identified as at l.1141.
   Note: spatial separation of nonadjacent arms needs no double points of Brownian motion for d >= 5 (classical), or use 0.
8. Runs (l.1207). Correction factor (1 + C r/(u m^{d/2-1}))^r = (1 + C_delta r u^{(d-4)/2})^r -> 1 fo
[... 10749 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:53:05

````
command:
cd /WORK; cut -c1-900 input/problem.json; cat input/proposal_issue.md input/proposal_comments.md; ls -R dl probe runs | head -60; cut -c1-300 code_search.md | head -20
````

### TOOL RESULT  2026-12-31T09:53:05

````
{
 "id": "PC-091584",
 "no": 91584,
 "title": "Does the dilute random interlacement network have a well-defined leading coefficient for chemical distance?",
 "summary": "Fix an integer $d\\ge5$. On $\\mathbb Z^d$ take random interlacements at level $u>0$. The following local description fixes the normalization [1, §2.3]. For any finite set $A$ and $x\\in A$, put $$e_A(x)=\\Pr_x(S_k\\notin A\\ \\text{for",
 "statement": "Fix an integer $d\\ge5$. On $\\mathbb Z^d$ take random interlacements at level $u>0$. The following local description fixes the normalization [1, §2.3]. For any finite set $A$ and $x\\in A$, put\n$$e_A(x)=\\Pr_x(S_k\\notin A\\ \\text{for all }k\\ge1),$$\nwhere $S$ is a simple symmetric nearest-neighbour walk. To see the trace within $A$, start independent Poisson numbers of independent walks at the sites $x\\in A$, with means $u e_A(x)$. Keep all their visits to $A$ and all steps with both ends in $A$, including those after re-entry. These compatible finite-set laws define a random graph with visited vertices and traversed undirected edges.\n\nLet $D_u$ be graph distance on this almost surely connected network. Write $[x]_u$ for the closest visited vertex to $x$ in Euclidean distance, breaking ties lexicographically. For $e_1=(1,0,\\ldots,0)$ let\n$$a_d(u)=\\lim_{n\\to\\i
 "best_known": "Hernández-Torres and coauthors [1, December 2026, Eq. (2) and Theorem 1.1] recall the bounds $c_\\epsilon u^{-1/2+\\epsilon}\\le a_d(u)\\le C u^{-1/2}$ for all sufficiently small $u$ and every fixed $\\epsilon>0$. They prove that the corresponding rate in any unit direction divided by $a_d(u)$ tends uniformly to one. This settles the shape while leaving the scale undetermined.",
 "field": "statistical",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "open_problem",
 "evidence": "E3",
 "checked": "2026-12-31",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/2612.01051",
   "title": "Rotational invariance of chemical distance in low-intensity random interlacements",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2112.13390",
   "title": "The chemical distance in random interlacements in the low-intensity regime",
   "role": "background"
  },
  {
   "url": "https://zenodo.org/records/25394496",
   "title": "The low-intensity time constant of four-dimensional random interlacements",
   "role": "background"
  },
  {
   "url": "https://raw.githubusercontent.com/yspennstate/four-dimensional-random-interlacements/HEAD/main.tex",
   "title": "The low-intensity time constant of four-dimensional random interlacements (TeX source)",
   "role": "background"
  },
  {
   "url": "https://zenodo.org/records/25420146",
   "title": "Chemical distance under thinning of random interlacements",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xiaotian Li",
   "affiliation": "Peking University"
  }
 ],
 "community_issue": 15759,
 "url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/15759"
}
# [New problem] Does the dilute random interlacement network have a well-defined leading coefficient for chemical distance?

### Field

Statistical mechanics of transport in random media

### Statement

Fix an integer $d\ge5$. On $\mathbb Z^d$ take random interlacements at level $u>0$. The following local description fixes the normalization [1, §2.3]. For any finite set $A$ and $x\in A$, put
$$e_A(x)=\Pr_x(S_k\notin A\ \text{for all }k\ge1),$$
where $S$ is a simple symmetric nearest-neighbour walk. To see the trace within $A$, start independent Poisson numbers of independent walks at the sites $x\in A$, with means $u e_A(x)$. Keep all their visits to $A$ and all steps with both ends in $A$, including those after re-entry. These compatible finite-set laws define a random graph with visited vertices and traversed undirected edges.

Let $D_u$ be graph distance on this almost surely connected network. Write $[x]_u$ for the closest visited vert
[... 7834 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:53:08

````
command:
cd /WORK/dl/tex4; grep -n 'section{' main.tex; sed -n '75,420p' main.tex
````

### TOOL RESULT  2026-12-31T09:53:08

````
44:\section{The interlacement metric}\label{sec:s1}
210:\section{The metric on a finite trace}\label{sec:s2}
248:\section{The rooted trajectory and its distant tails}\label{sec:s3}
333:\section{The first switch}\label{sec:s4}
413:\section{A new walk after a finite set has been explored}\label{sec:s5}
473:\section{Both arms at an entrance}\label{sec:entrance}
545:\section{Exploration of bounded trajectory segments}\label{sec:windows}
667:\section{The limiting metric ball}\label{sec:ball}
820:\section{A sparse family of planar grids}\label{sec:frame}
896:\section{A finite-time branching estimate}\label{sec:speed}
926:\section{Propagation on the grids}\label{sec:trial}
1186:\section{Time blocks and repeated trajectories}\label{sec:blocks}
1347:\section{Cost along paths of blocks}\label{sec:cost}
1536:\section{From local crossings to the time constant}\label{sec:lower}
1717:\section{A comparison sufficient for the time constant}\label{sec:s15}
1758:\section{Open problems}
coefficient one must also control how often a path can change walks,
including returns to a walk used earlier. The absence of double points
in four-dimensional Brownian motion, due to Dvoretzky, Erd\H{o}s and
Kakutani \cite[Thm.~2]{DEK}, enters the description of the limiting ball.

\phantomsection\label{n:at37}Let \(\I^u\) be the graph of vertices and edges traversed by random interlacements on
\(\Z^4\) at intensity \(u>0\), and let \(D_u\) denote graph distance. For a finite set
\(K\), its capacity is \(\capc(K)=\sum_{x\in K}\PP_x(S_j\notin K\text{ for all }j\ge1)\),
where \(S\) is nearest-neighbor simple random walk and \(\PP_x\) starts it at \(x\).
\phantomsection\label{n:at41}We use the entrance law of Sznitman \cite[Thm.~1.1]{Sz}.
The Poisson intensity of trajectories meeting \(K\) is \(u\capc(K)\).
For nonempty \(K\) the entrance site has probability \(e_K(x)/\capc(K)\),
where \(e_K(x)\) is the summand above on \(K\) and zero off \(K\).
Given that site, the future is ordinary walk and the independent reversed
past is walk conditioned to avoid \(K\) after time zero. For connectivity
along traversed edges see Procaccia and Tykesson \cite{PT}. For the
fixed-intensity norm we use
\cite[eq.~(1)]{HLPS}, with the metric distinction explained
in \cite[pp.~2--3]{HPR}.
\phantomsection\label{n:at47}For \(x\in\R^4\), write \([x]_u\) for its Euclidean-nearest traversed vertex, with
\phantomsection\label{n:at48}lexicographic tie-breaking. At fixed \(u\), define the time constant by
\[
 \rho_u(v)=\lim_{m\to\infty}\frac{D_u([0]_u,[mv]_u)}{m}
 \qquad (v\in\R^4),
\]
with convergence in probability. This deterministic norm is known to
become rotationally invariant after coordinate normalization in
dimensions at least five \cite[Thm.~1.1]{HLPS}. The question in dimension four is whether
\[
 \lim_{u\downarrow0}\ \sup_{|v|=1}
 \left|\frac{\rho_u(v)}{\rho_u(e_1)}-1\right|=0,
\]
where \(|\cdot|\) is Euclidean length and \(e_1\) is the first coordinate vector
\cite[\S1.2, Open problem 3]{HLPS}. Corollary~\ref{cor:answer}
answers this question affirmatively. More precisely, with
\(\kappa,\gamma\) as in the scales preceding Theorem~\ref{thm:switch},
\[
 \lim_{u\downarrow0}\sup_{|v|=1}
 \left|\sqrt u\,\rho_u(v)-\gamma/\sqrt\kappa\right|=0.
\]

\phantomsection\label{n:at64}For clarity we justify the passage from lattice directions in
\cite[eq.~(1)]{HLPS} to the limit used here. Fix \(u\). Rounding a
deterministic target to a lattice site changes the location of its
projection by a tight amount, uniformly in the target. Indeed, by
translation the distance from the rounded site to the graph has a
fixed law. With probability arbitrarily close to one both projections
then lie in a ball of fixed radius around the rounded site. By
connectivity the maximum distance in the full graph between its
vertices in that ball is finite almost surely, taking the maximum to
be zero for an empty ball. Its law is independent of the center.
This also handles any bounded change of target and any choice of a
[... 17018 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:53:08

````
command:
cd /WORK/dl/tex4; sed -n '420,825p' main.tex
````

### TOOL RESULT  2026-12-31T09:53:08

````
\begin{lemma}\label{lem:fresh}
\phantomsection\label{n:at321}Let \(N=\lfloor T n_u\rfloor\) for fixed \(T>0\). Let an ordinary walk from
\(y\in\Z^4\) be independent of the interlacements, and let \(V\) be its range through
time \(N\). Couple the process on \(H_K^c\) to a full soup by adding an independent
process on \(H_K\). For every fixed \(C_0<\infty\), the probability that the added
process meets \(V\) tends to zero uniformly over \(y\) and finite \(K\) with
\(u\capc(K)\le C_0\).
\end{lemma}
\begin{proof}
\phantomsection\label{n:at329}Put \(b_N=\EE[\capc(R[0,N])]\) for an ordinary walk. The mean range capacity
asymptotic gives \(b_N\sim\kappa N/\log N\) \cite[eq.~(1.4)]{ASS}.
For a trajectory \(w\), put \(p_y(w)=\PP_y(w\text{ visits }V)\), averaging only
the new walk. Two independent copies \(V_1,V_2\) from the same \(y\) give
\[
 \int p_y(w)^2\,d\nu(w)=
 \EE\big[\capc(V_1)+\capc(V_2)-\capc(V_1\cup V_2)\big]=2b_N-b_{2N}.
\]
For the first equality use inclusion-exclusion for \(H_{V_1},H_{V_2}\) and
Tonelli's theorem for nonnegative integrands. For the second, translating the union
to the start of the reversed first walk gives the range of a \(2N\)-step walk.
By Cauchy--Schwarz the probability in question is bounded by the expected
number of added trajectories meeting \(V\), which satisfies
\[
 u\int_{H_K}p_y(w)\,d\nu(w)
 \ \le\ \sqrt{u\capc(K)}\,\sqrt{u(2b_N-b_{2N})}.
\]
Both \(ub_N\to T\) and \(ub_{2N}\to2T\). The bound is uniform as asserted.
\phantomsection\label{n:at347}More quantitatively the one-split capacity decomposition and its first-moment
estimates \cite[Prop.~2.3, Prop.~6.1 and proof of Lem.~7.1]{ASS} give
\(0\le2b_N-b_{2N}=O(N/(\log N)^2)\). The cross term for the two halves of a
\(2N\)-step walk has this mean bound and the remainder has mean absolute value
\(O(\log N)\). Thus the coupling error is
\(O_T(\sqrt{u\capc(K)/\log n_u})\), which still vanishes if
\(u\capc(K)=o(\log n_u)\).
\end{proof}

In particular, suppose \(K\) is chosen independently of the background soup. Given
a nonempty collection hitting \(K\), select one of these trajectories using only
independent ordering labels, and root it at its first entrance to \(K\). Conditional
on \(K\) and the entrance vertex, its future is ordinary simple random walk and is
independent of the soup on \(H_K^c\). Up to \(T n_u\) forward steps,
Lemma~\ref{lem:fresh} couples its encounters with previously unexposed trajectories
to those of an independent walk against a full soup, with error tending to zero
uniformly when \(u\capc(K)\le C_0\). For the latter experiment, conditional on the
walk, the counts at disjoint intervals of first encounter index are independent
Poisson variables, since the corresponding subsets of trajectory space are disjoint.
Their cumulative mean is \(u\capc(R[0,\lfloor tn_u\rfloor])\to t\) almost surely
for each \(t>0\), by \cite[Thm.~1.1]{ASS}. At zero it tends to zero as well.
Monotonicity gives uniform convergence on compact time intervals, and hence the
limiting encounter process has rate one. The specified selection uses no information
about the future of the entering trajectory.

\section{Both arms at an entrance}\label{sec:entrance}

\phantomsection\label{n:at374}Let \(A\subset\Z^4\) be nonempty and finite, put \(a=\capc(A)\), and root a
trajectory of law \(\nu(\,\cdot\mid H_A)\) at its first entrance \(X\) to \(A\).
Write \(U_j=W_{-j}\), \(j\ge0\), for its past. Its law, including its initial
point, is
\[
 a^{-1}\sum_{x\in A}\PP_x(\,\cdot\,,\ S[1,\infty)\cap A=\varnothing).
\]
The increments of the future are ordinary and independent of this past.

\begin{lemma}\label{lem:past}
\phantomsection\label{n:at384}For integers \(m\ge1\), the following estimates hold with absolute constants.
The law of the past can be coupled to its own prefix through \(m\) continued by
independent ordinary increments with error at most \(C a/m\) when \(m\ge a\).
Moreover for \(r\ge1\),
\[
 \PP\left(\max_{j\le m}|U_j-X|> r\sqrt m\right)
 \le C(1+a/m)\exp(-c
[... 20310 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:53:09

````
command:
cd /WORK/dl/tex4; sed -n '825,1200p' main.tex
````

### TOOL RESULT  2026-12-31T09:53:09

````
\begin{lemma}\label{lem:grid}
\phantomsection\label{n:at722}For every \(\eta>0\) there are integers \(L_k\to\infty\), finite sets
\(D_k\subset\{0,\ldots,L_k-1\}^2\) containing the corners, and \(q>0\)
with uniformly summable inverse-square interactions and the crossing bound
\begin{align}
 &\sup_k\sup_{z\in D_k}\sum_{y\in D_k\setminus\{z\}}|z-y|^{-2}<\infty ,
 \label{eq:sum}\\
 &\PP(\text{there is an open nearest-neighbor path in }D_k
 \text{ from }(0,0)\text{ to }(L_k-1,0)\notag\\
 &\hspace{38mm}\text{with at most }(1+\eta)L_k\text{ steps})\ \ge 1/2 .
 \label{eq:grid}
\end{align}
Here sites are independently open with probability \(1-q\).
\end{lemma}
\begin{proof}
\phantomsection\label{n:at736}Take a large integer \(N\), put \(N_j=N2^j\) for \(j\ge1\), \(L_0=1\)
and \(L_j=N_jL_{j-1}\). A level-\(j\) square consists of an \(N_j\)-by-\(N_j\)
array of level-\((j-1)\) squares. Retain the three outermost rows and columns
at both sides (their union) and repeat inside each retained square.
The level-zero squares are sites. Starting at level \(k\) gives \(D_k\).
Each aligned level-\(j\) square contains at most \(12^j L_j\) sites.
For distances in \([L_j,L_{j+1})\), a disk of radius \(L_{j+1}\) meets
a bounded number of level-\((j+1)\) squares. Thus the contribution is at most
\(C12^{j+1}N_{j+1}/L_j\), summable in \(j\). At distances at least \(L_k\)
use \(12^k/L_k\). This proves \eqref{eq:sum}.

\phantomsection\label{n:at747}Call a site good if open and a higher square good if at most one of its
retained children is bad. The bad probabilities satisfy
\(p_0=q,\ p_j\le (12N_j)^2 p_{j-1}^2\) by independence on disjoint squares.
Taking \(q\) sufficiently small gives \(p_j\le\exp(-c2^j)\) for any prescribed
large \(c\), since \(\sum_{j\ge1}2^{-j}\log(12N_j)<\infty\).
With probability at least \(1/2\) all squares nested at the two bottom
corners are good, by summation over both chains. We give the path on this event.

\phantomsection\label{n:at755}Start with the single good level-\(k\) square. At each level \(j\) keep a
walk of \(w_j\) good squares (counted with multiplicity) from the bottom
left corner square to the bottom right one. Let \(t_j\) count changes of
direction, including reversals, at internal squares. For each crossing of
a vertical seam choose a pair of adjacent good children across the seam
in one of its bottom three positions. For horizontal seams use one of
the leftmost three positions. Such a pair exists since at most two positions
are obstructed. At the very beginning and end use the specified bottom
corner children, which are good.

Within each square join the two selected children along the perimeter.
In a straight passage the two ports are within two steps of the same
side, so the route costs at most \(N_j+4\) steps. For turns and end
squares one can always use at most \(2N_j\) perimeter steps. For the first
refinement of a single square the two corner children are on the bottom
side, at distance \(N_k-1\). A single bad perimeter child can be bypassed
using the next inner row or column, with at most two extra steps
(at a corner use the inner diagonal site between its two neighbors).
If ports agree take the constant route. All these walks have an absolute
bound on the number of turns per parent, including transitions across seams.
Hence for an absolute \(C\),
\[
 w_{j-1}\le (N_j+C)w_j+N_j(t_j+2),\qquad
 t_{j-1}+2\le Cw_j,\qquad w_{k-1}\le N_k+C .
\]
In the first inequality crossing between parents is already counted
by summing the numbers of visited children within the parents.
\phantomsection\label{n:at782}For \(v_j=w_j L_j/L_k\), \(v_k=1,\ v_{k-1}\le1+C/N_k\) and, for \(j<k\),
\[
 v_{j-1}\le (1+C/N_j)v_j+(C/N_{j+1})v_{j+1}.
\]
Bounding successive maxima by the resulting product yields
\(v_0\le\exp(2C\sum_{j\ge1}N_j^{-1})\le1+\eta\) for large enough \(N\).
The site walk gives \eqref{eq:grid}.
\end{proof}

\section{A finite-time branching estimate}\label{sec:speed}

\begin{lemma}\label{lem:branch}
\phantomsection\labe
[... 17773 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:53:09

````
command:
cd /WORK/dl/tex4; sed -n '1200,1715p' main.tex
````

### TOOL RESULT  2026-12-31T09:53:09

````
\phantomsection\label{n:at1093}even if their spatial paths agree. A run consists of consecutive blocks
in chronological order. Let \(\mu_j\) be the following measure on runs of
\(j\) blocks, with \(P_x^{jm}\) the walk law for \(jm\) increments, given by
\[
 \mu_j=\frac{u'}m\sum_{x\in\Z^4}P_x^{jm}.
\]

\begin{lemma}\label{lem:runs}
\phantomsection\label{n:at1101}The expected counting measure of runs of length \(j\) is \(\mu_j\).
For \(r\) labeled runs of given positive lengths \(j_i\), required to be
disjoint in blocks and to have at least one intervening unused block
between successive runs on the same trajectory, the expected tuple
counting measure is bounded by
\[
 \left(1+\frac{Cr}{u'm}\right)^r\prod_{i=1}^r\mu_{j_i}.
\]
In particular the factor tends to one uniformly for \(r=O_d(R)\).
\end{lemma}
\begin{proof}
At any vertex \(x\), summing over all visits of a trajectory to \(x\)
gives unit mass under \(\nu\). Indeed the first entrance has mass
\(e_{\{x\}}(x)\) and the expected number of visits from that entrance is
its reciprocal by renewal. The successive future increments from each
such visit have ordinary walk law by the Markov property. Retaining a
fraction \(1/m\) by the phase proves the first assertion, also for any
specified longer future.

Group a tuple by trajectory and order each group chronologically.
The Poisson factorial moment identity for distinct trajectories gives
\phantomsection\label{n:at1122}the product of the group integrals. Within a group the first run has
the stated intensity. The next run, following a gap of \(a\ge1\) blocks,
starts at \(y\) from the preceding endpoint \(x\) with weight
\(\PP_x(S_{am}=y)\), followed by ordinary increments. There is no
additional phase factor. The sum over \(a\ge1\) is at most \(C/m^2\)
by the transition bound in Lemma~\ref{lem:tail}. Relative to the next
independent run this costs at most \(C/(u'm)\). A system of ordered
groups is determined by assigning each label either no predecessor or
one of at most \(r\) predecessors. Summing even over invalid assignments
bounds the total by the displayed factor. Since \(u'm\) is of order
\(d\log n\), the assertion follows. All comparisons concern nonnegative
functions of the runs and hold without any restriction on their locations.
\end{proof}

\phantomsection\label{n:at1136}For a block \(P\) write \(D(P)\) for its Euclidean diameter and \(V(P)\)
for its range. Call it bounded if
\[
 c_u(V(P))\le (1+\xi)d ,
\]
where \(0<\xi<1/10\) is fixed. This bound uses \(u\), even for the soup
at \(u'\). Write \(B(x,a)\) for the Euclidean ball of radius \(a\).

\begin{lemma}\label{lem:tilt}
\phantomsection\label{n:at1145}For fixed \(\theta>0\), uniformly over nonempty finite \(F\) with
\(c_u(F)\le(1+\xi)d\), one has
\begin{equation}\label{eq:hit}
 \int {\bf1}_{V(P)\cap F\ne\varnothing}
      e^{\theta D(P)/\sqrt n}\,d\mu_1(P)
 \le u'\capc(F)\big(1+C_\theta\sqrt d+o(1)\big).
\end{equation}
The mass with the same tilt of blocks hitting \(B(x,3R\sqrt n)\) is at
most \(C_{d,\theta} R^4\log n\), uniformly in \(x\). With probability
tending to one every block hitting this ball is bounded.
\end{lemma}
\begin{proof}
\phantomsection\label{n:at1157}Put \(a=\capc(F)\) and \(a_i=\sum_{z\in F}\PP_z(S[1,i]\cap F=\varnothing)\).
Here \(a/m=O(1/\log n)\). The untilted mass divided by \(u'/m\) is
\(\sum_{i=0}^m a_i\) by first entrance and reversal. This is
\((1+o(1))ma\) uniformly. Up to \(\lfloor \epsilon m\rfloor\) the bound
in Lemma~\ref{lem:past} for the sum gives \(O((\epsilon m+1+a)a)\).
Thereafter \(a_i-a\le C a^2/i\) by that same proof, for fixed
\(\epsilon>0\). Let \(\epsilon\downarrow0\).

\leavevmode\phantomsection\label{n:at1165}Under this unnormalized sum, diameter greater than \(t\sqrt m\), \(t\ge1\),
has mass at most \(Cma e^{-ct^2}\). Indeed after first entrance at step
\(i\) the future is ordinary. For the reversed \(i\)-step part the weight
is the walk from \(F\) avoiding \(F\) for \(i\) steps. Use the dyadic
partition in Lemma~\ref{lem
[... 24008 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:00:21

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (session start 2026-12-31 09:53 UTC)
- 10:0x Read template (dl/tex4) fully, rederived every step for d>=5. Conclusion: full proof goes through, with simplifications:
  * backward prefix m0=u^{-5/6}: capacity <= m0+1 trivial, displacement via |A|<=Cn (no dyadic argument).
  * tilted hitting mass: Cauchy-Schwarz with |F|<=m+1 (no dyadic argument).
  * upper bound: discrete-generation trial (segments of length delta n), full Z^2 grid, percolation by *-cluster boundary lemma.
  * runs correction chi=C/(u m^{d/2-1}) = O(u^{(d-4)/2}). beta = xi/(80d).
- Plan: write out/proof.md in full, then verify.py, then second look at each lemma, then search again.
E
sed -n 85,125p /PAPERS/2612.01051.txt | cut -c1-900; sed -n 233,252p /PAPERS/2612.01051.txt | cut -c1-700; which python3; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; ls probe; cat runs/walk5.log runs/walk6.log runs/walk7.log | tail -30
````

### TOOL RESULT  2026-12-31T10:00:21

````
As explained in [ 16 , Section 1, pp. 2–3] , the argument of Černý and
Popov applies, with minor modifications, to the interlacement graph
considered here, and gives a function $\rho_{u}$ on $\mathbb{Z}^{d}$ such that

(1)

$n^{-1}d_{u}([0]_{u},[nv]_{u})\longrightarrow\rho_{u}(v)\quad\text{a.s. and in }L^{1},\qquad v\in\mathbb{Z}^{d}.$

By homogeneity and continuity, $\rho_{u}$ extends to a norm on $\mathbb{R}^{d}$.

For $d\geq 5$, Hernández-Torres, Procaccia and Rosenthal [ 16 , Theorems 1 and 2] showed that for every $\epsilon>0$ and
all sufficiently small $u$,

(2)

$c_{\epsilon}u^{-1/2+\epsilon}|v|\leq\rho_{u}(v)\leq c_{1}u^{-1/2}|v|.$

So at low intensity $\rho_{u}$ is comparable to a multiple of the
Euclidean norm, up to a factor $u^{-\epsilon}$. Černý and Popov asked
[ 7 , Remark 1.2] whether $\rho_{u}$ becomes isotropic as
$u\downarrow 0$, and Hernández-Torres, Procaccia and Rosenthal
conjectured [ 16 ] that $u^{1/2}\rho_{u}$ converges to a constant
multiple of the Euclidean norm. Our main result proves the isotropy
implied by this conjecture, and hence answers the analogue of the question of
Černý and Popov for the interlacement graph $(\mathcal{I}^{u},\mathcal{E}^{u})$.

###### Theorem 1.1 .

For every $d\geq 5$,

(3)

$\lim_{u\downarrow 0}\sup_{|v|=1}\left|\frac{\rho_{u}(v)}{\rho_{u}(e_{1})}-1\right|=0.$

Moreover, there are $c<\infty$, $u_{0}>0$ and $\kappa_{\mathrm{iso}}>0$,
depending only on $d$, such that the supremum is at most
$cu^{\kappa_{\mathrm{iso}}}$ for $0<u<u_{0}$.

Equivalently, the unit balls of $\rho_{u}/\rho_{u}(e_{1})$ converge to the
Euclidean unit ball in Hausdorff distance.

fine-scale pieces are then coupled so that the connected components of their
intersection pattern agree on the two lattices.
Section 3 gives a detailed overview of the proof.

### 1.2. Open problems

Theorem 1.1 settles the isotropy question of
[ 7 , Remark 1.2] for the traversed-edge graph. The scale part of
the conjecture of [ 16 ] is still open.

###### Open problem 1 (Asymptotic scale) .

Theorem 1.1 establishes that $\rho_{u}(v)=\rho_{u}(e_{1})|v|(1+o(1))$ uniformly in $v\neq 0$ as
$u\downarrow 0$. It remains to understand the quantity $\rho_{u}(e_{1})$. The bounds ( 2 ) suggest that $\rho_{u}(e_{1})$ is of order $u^{-1/2}$, as conjectured in [ 16 ] . The lower bound loses a factor $u^{-\epsilon}$, which comes from the number of cut points that can be guaranteed on the trajectories followed by a geodesic.
Determine the asymptotic behaviour of $\rho_{u}(e_{1})$ as $u\downarrow 0$.
In particular, does $\lim_{u\downarrow 0}u^{1/2}\rho_{u}(e_{1})$ exist
and belong to $(0,\infty)$?

###### Open problem 2 (Regularity of $\rho_{u}$ as a function of $u$) .

/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1
contact
contact.cpp
front
front.cpp
walk5
walk5.cpp
d=5 n=1000 gamma=0.6707 se=0.0031 kappa=0.4326 se=0.0018 maxdev=0.0380 contact=0.0000
d=5 n=4000 gamma=0.6580 se=0.0022 kappa=0.4212 se=0.0017 maxdev=0.0262 contact=0.0000
d=5 n=16000 gamma=0.6553 se=0.0022 kappa=0.4166 se=0.0028 maxdev=0.0165 contact=0.0000
d=5 n=64000 gamma=0.6522 se=0.0018 kappa=0.4189 se=0.0045 maxdev=0.0113 contact=0.0000
d=6 n=1000 gamma=0.7683 se=0.0018 kappa=0.5782 se=0.0017 maxdev=0.0249 contact=0.0000
d=6 n=4000 gamma=0.7641 se=0.0009 kappa=0.5796 se=0.0017 maxdev=0.0142 contact=0.0000
d=6 n=16000 gamma=0.7644 se=0.0008 kappa=0.5767 se=0.0029 maxdev=0.0078 contact=0.0000
d=6 n=64000 gamma=0.7618 se=0.0017 kappa=0.5767 se=0.0045 maxdev=0.0053 contact=0.0000
d=7 n=1000 gamma=0.8187 se=0.0013 kappa=0.6630 se=0.0017 maxdev=0.0195 contact=0.0000
d=7 n=4000 gamma=0.8167 se=0.0007 kappa=0.6647 se=0.0017 maxdev=0.0104 contact=0.0000
d=7 n=16000 gamma=0.8169 se=0.0005 kappa=0.6560 se=0.0027 maxdev=0.0052 contact=0.0000
d=7 n=64000 gamma=0.8165 se=0.0004 kappa=0.6632 se=0.0043 maxdev=0.0027 contact=0.0000
````

### TOOL CALL Bash  2026-12-31T10:00:29

````
command:
cd /WORK; head -30 probe/front.cpp; wc -l probe/*.cpp; for f in runs/f*.log runs/g*.log; do echo "$f: $(tail -1 $f | cut -c1-250)"; done | head -30; nproc; uptime
````

### TOOL RESULT  2026-12-31T10:00:30

````
// d=5 torus W^4 x X, one SRW of u*vol steps (local picture = interlacement at level u); slab-to-slab graph distance slope
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
int main(int c,char**v){double u=atof(v[1]);int W=atoi(v[2]),X=atoi(v[3]);mt19937_64 r(atol(v[4]));
 long n[5]={X,W,W,W,W},s[5];s[4]=1;for(int i=3;i>=0;i--)s[i]=s[i+1]*n[i+1];long V=s[0]*X;
 vector<unsigned short>E(V,0);int p[5]={0};long x=0;long T=(long)(u*V);
 auto mv=[&](long x,int i,int up){long ci=(x/s[i])%n[i];return up?(ci==n[i]-1?x-(n[i]-1)*s[i]:x+s[i]):(ci==0?x+(n[i]-1)*s[i]:x-s[i]);};
 for(long t=0;t<T;t++){unsigned k=r()%10;int i=k/2,up=k&1;long y=mv(x,i,up);E[x]|=1<<k;E[y]|=1<<(k^1);x=y;}
 vector<int>D(V,-1);vector<long>Q;for(long y=0;y<s[0];y++)if(E[y]){D[y]=0;Q.push_back(y);}
 vector<int>first(X,-1);for(size_t h=0;h<Q.size();h++){long y=Q[h];int cx=y/s[0];int ax=cx<X-cx?cx:X-cx;if(first[ax]<0)first[ax]=D[y];for(int k=0;k<10;k++)if(E[y]>>k&1){long z=mv(y,k/2,k&1);if(D[z]<0){D[z]=D[y]+1;Q.push_back(z);}}}
 int a=X/8,b=X/2-2;printf("u=%.4f W=%d X=%d first[%d]=%d first[%d]=%d slope=%.3f slope*sqrt(u)=%.4f\n",u,W,X,a,first[a],b,first[b],(first[b]-first[a])/(double)(b-a),(first[b]-first[a])/(double)(b-a)*sqrt(u));}
  12 probe/contact.cpp
  15 probe/front.cpp
  24 probe/walk5.cpp
  51 total
runs/f1.log: u=0.1000 W=18 X=160 first[20]=45 first[78]=281 slope=4.069 slope*sqrt(u)=1.2867
runs/f2.log: u=0.0500 W=22 X=200 first[25]=89 first[98]=489 slope=5.479 slope*sqrt(u)=1.2252
runs/f3.log: u=0.0250 W=26 X=240 first[30]=136 first[118]=805 slope=7.602 slope*sqrt(u)=1.2020
runs/f4.log: u=0.0125 W=28 X=300 first[37]=229 first[148]=1641 slope=12.721 slope*sqrt(u)=1.4222
runs/g1.log: u=0.0125 W=28 X=300 first[37]=264 first[148]=1341 slope=9.703 slope*sqrt(u)=1.0848
runs/g2.log: u=0.0125 W=34 X=200 first[25]=147 first[98]=909 slope=10.438 slope*sqrt(u)=1.1670
runs/g3.log: u=0.0500 W=14 X=240 first[30]=95 first[118]=657 slope=6.386 slope*sqrt(u)=1.4280
runs/g4.log: u=0.0250 W=32 X=200 first[25]=86 first[98]=677 slope=8.096 slope*sqrt(u)=1.2801
runs/g5.log: u=0.0500 W=26 X=200 first[25]=85 first[98]=491 slope=5.562 slope*sqrt(u)=1.2436
1
 10:00:30 up 30 days, 11:10,  3 users,  load average: 36.20, 37.18, 40.98
````

### TOOL CALL Bash  2026-12-31T10:00:30

````
command:
cd /WORK; sed -n 30,95p probe/front.cpp; free -g | head -2
````

### TOOL RESULT  2026-12-31T10:00:30

````
total        used        free      shared  buff/cache   available
Mem:            1007         526         242           0         239         474
````

### TOOL CALL Bash  2026-12-31T10:00:38

````
command:
cd /WORK; mkdir -p out/src out/runs; cp probe/front.cpp out/src/front5.cpp; cp probe/walk5.cpp out/src/walk_constants.cpp; cp runs/walk5.log runs/walk6.log runs/walk7.log out/runs/; taskset -p $$; env -u OMP_NUM_THREADS nproc
g++ -O2 -o probe/front5 out/src/front5.cpp
cat > runs/jobs.txt <<'E'
0.1 18 160
0.05 24 200
0.025 30 240
0.0125 36 240
E
: > runs/args.txt
while read u w x; do for s in $(seq 101 124); do echo "$u $w $x $s"; done; done < runs/jobs.txt > runs/args.txt
setsid nohup sh -c 'xargs -a runs/args.txt -P 11 -L 1 ./probe/front5 > out/runs/front5.log 2>runs/front5.err' >/dev/null 2>&1 &
sleep 60; wc -l /WORK/out/runs/front5.log
````

### TOOL RESULT  2026-12-31T10:01:39

````
pid 2778150's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
192
[1]+  Done                    setsid nohup sh -c 'xargs -a runs/args.txt -P 11 -L 1 ./probe/front5 > out/runs/front5.log 2>runs/front5.err' > /dev/null 2>&1
96 /WORK/out/runs/front5.log
````

### TOOL CALL Bash  2026-12-31T10:01:43

````
command:
cd /WORK; cat > out/src/summarize_front.py <<'E'
"""Mean and standard error of slope*sqrt(u) in runs/front5.log (argument: path of the log)."""
import sys, re, collections, statistics as st
d = collections.defaultdict(list)
for line in open(sys.argv[1]):
    g = re.match(r"u=(\S+) W=(\d+) X=(\d+) .*slope\*sqrt\(u\)=(\S+)", line)
    if g: d[(g[1], g[2], g[3])].append(float(g[4]))
for k, v in sorted(d.items(), reverse=True):
    print("u=%s W=%s X=%s samples=%d mean=%.3f se=%.3f sd=%.3f" % (*k, len(v), st.mean(v), st.stdev(v)/len(v)**.5, st.stdev(v)))
E
python3 -I out/src/summarize_front.py out/runs/front5.log | tee out/runs/front5_summary.txt; date -u
````

### TOOL RESULT  2026-12-31T10:01:43

````
u=0.1000 W=18 X=160 samples=24 mean=1.248 se=0.010 sd=0.047
u=0.0500 W=24 X=200 samples=24 mean=1.202 se=0.010 sd=0.051
u=0.0250 W=30 X=240 samples=24 mean=1.185 se=0.012 sd=0.059
u=0.0125 W=36 X=240 samples=24 mean=1.155 se=0.015 sd=0.074
Thu Dec 31 10:01:43 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:05:32

````
command:
cd /WORK; cat >> notes.md <<'E'
- 10:05 front5 data (24 samples each, d=5): 1.248(.010) 1.202(.010) 1.185(.012) 1.155(.015) for u=.1,.05,.025,.0125, prediction 1.128. In out/runs/front5*.
- Template detail that FAILS for d>=5 if copied: grid s_j Z^d has covering radius s_j sqrt(d)/2 > s_j. Use (s_j/sqrt d) Z^d.
- Writing out/proof.md part 1 (sections 0-10, upper bound), then part 2 (11-19, lower bound).
E
cat > out/proof.md <<'E'
# The low-intensity time constant of random interlacements in every dimension $d\ge5$

## 0. Statement, conventions, plan

Fix $d\ge5$. All constants $C,c>0$ depend only on $d$ unless indices show more, and may change from line to line. $S$ is simple symmetric nearest-neighbour walk on $\mathbb Z^d$, $P_x$ its law from $x$, $p_j(x)=P_0(S_j=x)$, $G(x)=\sum_{j\ge0}p_j(x)$. For integers $i\le j$, $R[i,j]=\{S_i,\dots,S_j\}$ and $\mathcal G[i,j]$ is the graph with vertex set $R[i,j]$ and the edges traversed between times $i$ and $j$. $|\cdot|$ is the Euclidean norm on vectors and the number of elements on finite sets. $B(x,r)$ is the closed Euclidean ball, intersected with $\mathbb Z^d$ when it is used as a set of vertices. For finite $K$, $e_K(x)=P_x(S_k\notin K\ \forall k\ge1)$ for $x\in K$, $e_K=0$ off $K$, and $\mathrm{cap}(K)=\sum_x e_K(x)$.

$D_u$ is the graph distance in the interlacement graph at level $u$ (visited vertices, traversed edges), $[x]_u$ is the visited vertex nearest to $x$, and $\rho_u$ is the norm on $\mathbb R^d$ with
$$n^{-1}D_u([0]_u,[nz]_u)\to\rho_u(z)\quad\text{almost surely, } z\in\mathbb Z^d. \tag{0.1}$$
Existence of $\rho_u$ is known (Hernandez-Torres, Li, Procaccia, Shiraishi, arXiv 2612.01051, eq. (1)) and is part of the question. In the notation of the question $a_d(u)=\rho_u(e_1)$. Almost sure connectedness of the graph is also known and is part of the question.

Define two constants of one single walk,
$$\gamma=\gamma_d=\lim_{N\to\infty}\frac1N E\big[d_{\mathcal G[0,N]}(S_0,S_N)\big],\qquad \kappa=\kappa_d=\lim_{N\to\infty}\frac1N E\big[\mathrm{cap}(R[0,N])\big].$$
Lemmas 2.1 and 3.1 show that both limits exist and lie in $(0,1]$.

**Theorem.** For every $d\ge5$,
$$\lim_{u\downarrow0}\ \sup_{|v|=1}\Big|\sqrt u\,\rho_u(v)-\frac{\gamma_d}2\sqrt{\frac d{\kappa_d}}\Big|=0 .$$
In particular $\lim_{u\downarrow0}\sqrt u\,a_d(u)=\frac{\gamma_d}{2}\sqrt{d/\kappa_d}\in(0,\infty)$.

**Scales.** Throughout $n=n_u=1/(\kappa u)$ (a real number), $\varsigma=\sqrt d/2$ and
$$H=H_u=\varsigma\gamma\sqrt n ,\qquad\text{so that}\qquad \sqrt u\,H_u=\frac\gamma2\sqrt{\frac d\kappa}. \tag{0.2}$$
So the theorem says $\rho_u(v)/H_u\to1$ uniformly.

**Idea.** A piece of $n$ steps of a trajectory has capacity close to $\kappa n=1/u$, so it is met by a Poisson number of mean close to 1 of other trajectories. At each contact two new arms start. In the time unit $n$ and the space unit $\sqrt n$ the arms are Brownian motions with covariance $tI/d$, and one particle is replaced by three at rate one. The mean growth is $e^{2t}$. The speed of this branching Brownian motion is $\min_{\vartheta>0}(\vartheta/(2d)+2/\vartheta)=2/\sqrt d=1/\varsigma$, attained at $\vartheta=2\sqrt d$. Following an arm for one time unit costs $\gamma n$ steps in the graph. So distance $\sqrt n$ costs $\varsigma\gamma n$, which is (0.2). Sections 6 to 10 prove the upper bound and Sections 11 to 18 the lower bound.

**Directions.** It suffices to treat unit vectors $v=z/|z|$ with $z\in\mathbb Z^d\setminus\{0\}$, uniformly. They are dense in the unit sphere, and $\rho_u$ is continuous. For such $v$ and fixed $u$,
$$\Lambda^{-1}D_u([0]_u,[\Lambda v]_u)\to\rho_u(v)\quad\text{in probability as the real number }\Lambda\to\infty. \tag{0.3}$$
Indeed let $k=\lfloor\Lambda/|z|\rfloor$. Then $|\Lambda v-kz|\le|z|$, and $D_u([kz]_u,[\Lambda v]_u)$ is at most the maximum of $D_u([kz]_u,[kz+y]_u)$ over the finitely many possible projections of points $kz+y$ with real $|y|\le|z|$. (All these projections lie in $B(kz,2|z|+\mathrm{dist}(kz,\mathcal I^u))$, where $\mathcal I^u$ is the set of visited vertices.) By translation invariance the law of this maximum does not depend on $k$, and it is finite because the graph is connected. So it is $o(\Lambda)$ in probability, and (0.1) gives (0.3).

## 1. Facts on the walk and on capacity

**(1.1)** $\sup_xp_j(x)\le C(j+1)^{-d/2}$. By Fourier inversion the left side is at most the average of $|\varphi|^j$ over the torus, $\varphi(t)=\frac1d\sum_l\cos t_l$. Near its two points of modulus one ($t=0$ and $t=(\pi,\dots,\pi)$) one has $|\varphi|\le1-c|t-t_0|^2$, and elsewhere $|\varphi|\le1-c$.

**(1.2)** $P_0(\max_{i\le j}|S_i|\ge\lambda)\le2d\exp(-\lambda^2/(2dj))$ for $j\ge1$. If $|S_i|\ge\lambda$, some coordinate has modulus at least $\lambda/\sqrt d$. Each coordinate is a martingale with increments bounded by one, so the maximal form of the Azuma-Hoeffding inequality applies.

**(1.3)** $G(x)\le C(1+|x|)^{2-d}$. Let $x\neq0$, $j\ge1$, and split $j$ steps into two parts of $\lfloor j/2\rfloor$ and $\lceil j/2\rceil$ steps. One part has displacement at least $|x|/2$. Bound its probability by (1.2) and the transition probability of the other part by (1.1). This gives $p_j(x)\le Cj^{-d/2}\exp(-c|x|^2/j)$, and the sum over $j\ge1$ is at most $C|x|^{2-d}$.

**(1.4)** Last exit. For finite $K$, $k\ge0$ and any $x$,
$$P_x(S_j\in K\text{ for some }j\ge k)=\sum_{y\in K}\sum_{j\ge k}P_x(S_j=y)e_K(y),$$
by decomposing at the last visit to $K$, which is finite by transience. By (1.1) the probability is at most $C\,\mathrm{cap}(K)k^{1-d/2}$ for $k\ge1$. By (1.3), with $k=0$, it is at most $C\,\mathrm{cap}(K)\,\mathrm{dist}(x,K)^{2-d}$ for $x\notin K$.

**(1.5)** $\mathrm{cap}$ is translation invariant, $\mathrm{cap}(K)\le|K|$, and $\mathrm{cap}(K)\ge1/G(0)$ for $K\ne\emptyset$. If $K'\subset K$ then $e_K\le e_{K'}$ on $K'$. The measure $\nu$ of Section 4 satisfies $\nu(H_K)=\mathrm{cap}(K)$, where $H_K$ is the set of trajectories that meet $K$. So $\mathrm{cap}$ is monotone and subadditive.

**(1.6)** $cL^{d-2}\le\mathrm{cap}(B(x,L))\le CL^{d-2}$ for $x\in\mathbb R^d$ and $L\ge C$. Put $K=B(x,L)$. By (1.4) with $k=0$, $|K|=\sum_{z\in K}P_z(\text{hit }K)=\sum_ye_K(y)\sum_{z\in K}G(z-y)\le\mathrm{cap}(K)\,CL^2$ by (1.3). This is the lower bound. For the upper bound sum over $z\in B(x,3L)$. For $y\in K$, $\sum_{z\in B(x,3L)}G(z-y)$ is the expected time spent in $B(x,3L)$ from $y$. Since $E_y|S_j-y|^2=j$, the walk is within $2L$ of $y$ at each time $j\le2L^2$ with probability at least $1/2$. So this expected time is at least $cL^2$, and $\mathrm{cap}(K)cL^2\le|B(x,3L)|\le CL^d$.

**(1.7)** Reversal. The measure $\sum_{x\in\mathbb Z^d}P_x$ on paths of $j$ steps is invariant under time reversal, and so is the graph $\mathcal G[0,j]$.

## 2. The graph metric of one walk

Write $d_N$ for the metric of $\mathcal G[0,N]$ and $\alpha_N=E[d_N(S_0,S_N)]$.

**Lemma 2.1.** $\gamma=\lim\alpha_N/N=\inf_N\alpha_N/N$ exists and $0<\gamma\le1$.

*Proof.* Joining a path in $\mathcal G[0,N]$ and one in $\mathcal G[N,N+M]$ gives $\alpha_{N+M}\le\alpha_N+\alpha_M$. Fekete's lemma gives the limit, and $\alpha_1=1$. For positivity call $j\in\{0,\dots,N-1\}$ a cut index if $R[0,j]\cap R[j+1,N]=\emptyset$. Every edge of $\mathcal G[0,N]$ other than $\{S_j,S_{j+1}\}$ then has both ends in $R[0,j]$ or both in $R[j+1,N]$. So every path from $S_0$ to $S_N$ uses the edge $\{S_j,S_{j+1}\}$. For cut indices $j<j'$ these edges differ, since $S_j,S_{j+1}\in R[0,j']$ and $S_{j'+1}\notin R[0,j']$. Hence $d_N(S_0,S_N)$ is at least the number of cut indices, and $\alpha_N\ge Np_*$ with
$$p_*=P\big(S^+[1,\infty)\cap S^-[0,\infty)=\emptyset\big)$$
for two independent walks $S^\pm$ from $0$.

We show $p_*>0$. Let $L\ge1$ and let $F_L$ be the event that the first $L$ steps of $S^+$ all equal $e_1$ and those of $S^-$ all equal $-e_1$. It has probability $(2d)^{-2L}>0$. Given $F_L$, the walks continue from $\pm Le_1$ as independent walks. The continuation of $S^+$ meets $\{-le_1:0\le l\le L\}$ with probability at most $(L+1)CL^{2-d}$ by (1.3). The continuation of $S^-$ meets $\{le_1:1\le l\le L\}$ with probability at most $LCL^{2-d}$. The two continuations meet with probability at most
$$\sum_{i,j\ge0}p_{i+j}(2Le_1)=\sum_{k\ge2L}(k+1)p_k(2Le_1)\le C\sum_{k\ge2L}(k+1)^{1-d/2}\le CL^{2-d/2}.$$
Here $p_k(2Le_1)=0$ for $k<2L$ was used. All three bounds tend to zero because $d\ge5$. The straight parts $\{le_1:1\le l\le L\}$ and $\{-le_1:0\le l\le L\}$ are disjoint. For $L$ large the conditional probability of no intersection is at least $1/2$. $\square$

**Lemma 2.2.** $\max_{0\le i\le j\le N}|d_N(S_i,S_j)-\gamma(j-i)|/N\to0$ in probability.

*Proof.* Let $m'=\lfloor\sqrt N\rfloor$. Cut $[0,N]$ into consecutive intervals of $m'$ steps and a last one of fewer steps. Let $X_k$ be the endpoint distance in the graph of the $k$-th complete interval. The $X_k$ are independent, lie in $[0,m']$ and have mean $\alpha_{m'}$. Let $F(i)$ be the sum of $X_k$ over the intervals completed by time $i$. Since $\alpha_{m'}/m'\to\gamma$, $\max_i|EF(i)-\gamma i|=o(N)$. The variance of $F(N)$ is at most $(N/m')m'^2=o(N^2)$. By Kolmogorov's maximal inequality $\max_i|F(i)-\gamma i|=o(N)$ in probability. The variable $A=F(N)+m'-d_N(S_0,S_N)$ is nonnegative by concatenation, and $EA=\gamma N+o(N)-\alpha_N=o(N)$. So $A=o(N)$ in probability.

For $i\le j$, following the walk on incomplete intervals and shortest paths on complete ones gives $d_N(S_i,S_j)\le F(j)-F(i)+2m'$. Apply this to $(0,i)$ and $(j,N)$ too. The triangle inequality gives
$$d_N(S_i,S_j)\ge d_N(S_0,S_N)-d_N(S_0,S_i)-d_N(S_j,S_N)\ge F(j)-F(i)-A-4m'.$$
These two bounds prove the lemma. $\square$

## 3. The capacity of the range

Let $b_N=E[\mathrm{cap}(R[0,N])]$ and $\beta_N=2b_N-b_{2N}$.

**Lemma 3.1.**
(a) $\kappa=\lim b_N/N=\inf_{N\ge1}b_N/N$ exists and $0<\kappa\le1$. Moreover $\beta_N\ge0$ and $\beta_N=o(N)$.
(b) $\mathrm{cap}(R[0,N])/N\to\kappa$ in $L^1$.
(c) For every $\xi\in(0,1)$ there are $c_\xi>0$ and $N_\xi$ with $P(\mathrm{cap}(R[0,N])>(1+\xi)\kappa N)\le e^{-c_\xi N}$ for $N\ge N_\xi$.

*Proof.* (a) Since $R[0,N+M]=R[0,N]\cup R[N,N+M]$, subadditivity and translation invariance give $b_{N+M}\le b_N+b_M$. So the limit exists, equals the infimum, and $\beta_N\ge0$. $\beta_N/N\to2\kappa-2\kappa=0$. As $b_N\le N+1$, $\kappa\le1$. For positivity let $K$ be finite and $\mu$ a probability measure on $K$. By (1.4) with $k=0$, $\sum_yG(x-y)e_K(y)=1$ for $x\in K$. The form $\langle f,g\rangle=\sum f(x)G(x-y)g(y)$ is nonnegative definite on finitely supported functions, because $G$ is a sum over $j\ge0$ of the operators $\Pi^{2j}(1+\Pi)$, where $\Pi$ is the symmetric transition operator with spectrum in $[-1,1]$. So Cauchy-Schwarz gives $1=\langle\mu,e_K\rangle\le\langle\mu,\mu\rangle^{1/2}\langle e_K,e_K\rangle^{1/2}=\langle\mu,\mu\rangle^{1/2}\mathrm{cap}(K)^{1/2}$. Take $K=R[0,N]$ and for $\mu$ the empirical measure of $S_0,\dots,S_N$. With $Q=\sum_{i,j=0}^NG(S_i-S_j)$ this reads $\mathrm{cap}(R[0,N])\ge(N+1)^2/Q$. Now
$$EQ=\sum_{i,j}\sum_{k\ge0}p_{|i-j|+k}(0)\le2(N+1)\sum_{l\ge0}\sum_{k\ge0}p_{l+k}(0)=2(N+1)\sum_{r\ge0}(r+1)p_r(0)\le C(N+1),$$
because $\sum(r+1)^{1-d/2}<\infty$. By Jensen's inequality $b_N\ge(N+1)^2/EQ\ge c(N+1)$.

(c) Choose $\ell$ with $b_\ell\le(1+\xi/4)\kappa\ell$ and write $N=J\ell+r$, $0\le r<\ell$. By subadditivity $\mathrm{cap}(R[0,N])\le\sum_{k=1}^JX_k+\ell+1$, where the $X_k\in[0,\ell+1]$ are independent copies of $\mathrm{cap}(R[0,\ell])$. Hoeffding's inequality bounds the probability of $\sum X_k>Jb_\ell+\frac\xi4\kappa J\ell$ by $\exp(-2J(\xi\kappa\ell/4)^2/(\ell+1)^2)$. Off this event the capacity is at most $(1+\xi/2)\kappa N+\ell+1\le(1+\xi)\kappa N$ for large $N$.

(b) $X=\mathrm{cap}(R[0,N])/N$ is at most 2 and has mean tending to $\kappa$. By (c), $E(X-\kappa)_+\to0$. Hence $E|X-\kappa|=2E(X-\kappa)_+-E(X-\kappa)\to0$. $\square$

## 4. The interlacement process

$\nu$ is the intensity measure at level one on doubly infinite transient nearest-neighbour trajectories modulo time shift (Sznitman, Ann. of Math. 171 (2010), Theorem 1.1). The process at level $u$ is Poisson with intensity $u\nu$. Its defining property is the entrance law: $\nu(H_K)=\mathrm{cap}(K)$, and under $\nu(\cdot\,|\,H_K)$, rooted at the first visit $X$ to $K$, one has $P(X=x)=e_K(x)/\mathrm{cap}(K)$. Given $X$, the future is an ordinary walk, and the reversed past is an independent walk from $X$ conditioned never to return to $K$ after time zero. The restriction of this process to a finite set $A$ is exactly the local description in the question.

**(4.1)** Occupation formula. For measurable $\Phi\ge0$ on one-sided paths, $\int\sum_{i\in\mathbb Z}\Phi(w(i+\cdot))\,d\nu(w)=\sum_xE_x[\Phi(S)]$. It suffices to take $\Phi$ supported on paths from one site $x$. Trajectories through $x$ have mass $e_{\{x\}}(x)=1/G(0)$. From the first visit the expected number of visits is $G(0)$, and by the Markov property the future of each visit is an ordinary walk.

**Lemma 4.2.** (a) If $A,F$ are finite, nonempty and at distance $r>0$, then $\nu(H_A\cap H_F)\le Cr^{2-d}\mathrm{cap}(A)\mathrm{cap}(F)$.
(b) Let $K$ be finite and $V$ the range of an ordinary walk with at most $N$ steps from an arbitrary site. Then $E[\nu(H_K\cap H_V)]\le\sqrt{\mathrm{cap}(K)\beta_N}$.

*Proof.* (a) Split by the set that is visited first. If it is $A$, root at the first entrance to $A$. The future is an ordinary walk from a site of $A$, and it hits $F$ with probability at most $Cr^{2-d}\mathrm{cap}(F)$ by (1.4). The other case is symmetric.
(b) By monotonicity let the walk have exactly $N$ steps from $y$. Put $\pi(w)=P_y(w\text{ meets }R[0,N])$ for a trajectory $w$. For two independent copies $V_1,V_2$ of the range from $y$, Tonelli's theorem gives
$$\int\pi^2d\nu=E[\nu(H_{V_1}\cap H_{V_2})]=E[\mathrm{cap}(V_1)+\mathrm{cap}(V_2)-\mathrm{cap}(V_1\cup V_2)]=2b_N-b_{2N}.$$
For the last step, the reversed first walk followed by the second is a $2N$-step walk up to translation. Then $E[\nu(H_K\cap H_V)]=\int_{H_K}\pi\,d\nu\le\nu(H_K)^{1/2}(\int\pi^2d\nu)^{1/2}$. $\square$

Since $\beta_N=o(N)$, part (b) gives for all fixed $C_0,C_1$
$$\sup\{u\,E[\nu(H_K\cap H_V)]:\ u\,\mathrm{cap}(K)\le C_0,\ N\le C_1n\}\to0\qquad(u\downarrow0). \tag{4.2}$$
(For $N\le C_1n$ enlarge the walk to $\lfloor C_1n\rfloor$ steps.)

## 5. Avoidance sums and the past of an entering trajectory

For finite nonempty $A$ let $a=\mathrm{cap}(A)$, $a_i=a_i(A)=\sum_{x\in A}P_x(S[1,i]\cap A=\emptyset)$ for $i\ge0$ (so $a_0=|A|$), and $q=q(A)=\lceil C_1a^{2/(d-2)}\rceil$.

**Lemma 5.1.** With $C_1$ large enough, for all $i\ge0$:
(a) $\sum_{j=0}^ia_j=\sum_zP_z(S[0,i]\cap A\ne\emptyset)\le2(i+q+1)a$, and $a_i\le2\big(1+\frac q{i+1}\big)a$.
(b) $0\le a_i-a\le C\big(1+\frac qi\big)a^2i^{1-d/2}$ for $i\ge1$.

*Proof.* (a) Let $h$ be the first hitting time of $A$, time zero included. By reversal $P_z(h=j)=\sum_{x\in A}P_x(S_j=z,\ S[1,j]\cap A=\emptyset)$. Summing over $z$ gives $\sum_zP_z(h=j)=a_j$ and the first equality. By (1.4) and $a\ge1/G(0)$ we can choose $C_1$ so that from every site the probability of a visit to $A$ at a time at least $q$ is at most $1/2$. By the strong Markov property at $h$, given $h\le i$ the last visit to $A$ is before time $i+q$ with probability at least $1/2$. By the last-exit decomposition,
$$\tfrac12\sum_zP_z(h\le i)\le\sum_z\sum_{j=0}^{i+q}\sum_{x\in A}P_z(S_j=x)e_A(x)=(i+q+1)a .$$
Since $a_j$ is nonincreasing, $(i+1)a_i\le\sum_{j\le i}a_j$.
(b) $a_i-a=\sum_{x\in A}P_x(S[1,i]\cap A=\emptyset,\ S[i+1,\infty)\cap A\neq\emptyset)$. Keep only avoidance up to $\lfloor i/2\rfloor$ and use the Markov property at that time and (1.4). The sum is at most $a_{\lfloor i/2\rfloor}\,Ca(i/2)^{1-d/2}$. Insert (a). $\square$

**Lemma 5.2.** Put $m_0=\lceil u^{-5/6}\rceil$. Fix $C_0$ and let $|A|\le C_0/u$. Let $U_j$, $j\ge0$, be the reversed past from the entrance $X=U_0$ of a trajectory of law $\nu(\cdot|H_A)$. There are errors $\epsilon_u\to0$ depending only on $C_0,d,u$ such that
(a) the law of $(U_j)_{j\ge0}$ is within total variation distance $\epsilon_u$ of the law of a path that agrees with $U$ up to $m_0$ and then has ordinary walk increments independent of $U[0,m_0]$,
(b) $P(\max_{j\le m_0}|U_j-X|>u^{-11/24})\le\epsilon_u$.
The future of the trajectory is, given $X$, an ordinary walk independent of all this.

*Proof.* The law of $U$ is $a^{-1}\sum_{x\in A}P_x(\cdot,\ S[1,\infty)\cap A=\emptyset)$. (a) Let $\psi(y)=P_y(S[1,\infty)\cap A=\emptyset)$. Relative to $a^{-1}\sum_{x\in A}P_x$ restricted to $\{S[1,m_0]\cap A=\emptyset\}$ the true law has density $1\{S(m_0,\infty)\cap A=\emptyset\}$ and the modified law has density $\psi(S_{m_0})$. The conditional mean of the absolute difference given the first $m_0$ steps is $2\psi(1-\psi)\le2(1-\psi)$. So the total variation distance is at most $a^{-1}\sum_{x\in A}P_x(S[1,m_0]\cap A=\emptyset,\ S(m_0,\infty)\cap A\ne\emptyset)=(a_{m_0}-a)/a$. As $a\le|A|\le C_0/u$ and $2/(d-2)\le2/3<5/6$, $q(A)\le m_0$ for small $u$. Lemma 5.1(b) bounds the distance by $Cam_0^{1-d/2}\le CC_0u^{\frac56(\frac d2-1)-1}\le CC_0u^{1/4}$.
(b) Drop the avoidance condition. The probability is at most $a^{-1}|A|\,2d\exp(-u^{-11/12}/(2dm_0))\le CC_0u^{-1}\exp(-cu^{-1/12})$. $\square$

The point of the exponents is that $m_0=o(n)$, so the prefix costs $o(n)$ steps and has capacity at most $m_0+1=o(1/u)$, and its displacement is $o(\sqrt n)$.

# Upper bound

## 6. Short open paths in planar site percolation

**Lemma 6.1.** For every $\eta>0$ there is $q_\eta\in(0,1)$ such that the following holds for every $q\le q_\eta$ and every $L\ge1$. If the sites of $\mathbb Z^2$ are independently open with probability at least $1-q$, then with probability at least $1/2$ there is a nearest-neighbour path of open sites from $(0,0)$ to $(L,0)$ with at most $(1+\eta)L$ steps.

*Proof.* Two sites are *-adjacent if they differ by at most one in both coordinates.

*Step 1, a deterministic fact.* Let $\mathcal C\subset\mathbb Z^2$ be finite, nonempty and *-connected, $E$ the infinite nearest-neighbour component of $\mathbb Z^2\setminus\mathcal C$, and $\partial$ the set of sites of $E$ that are *-adjacent to a site of $\mathcal C$. Then $\partial$ is connected by nearest-neighbour steps.

Let $E^c=\mathbb Z^2\setminus E$. It consists of $\mathcal C$ and the finite components of $\mathbb Z^2\setminus\mathcal C$. Each of these is adjacent to $\mathcal C$, so $E^c$ is *-connected. A site of $E^c$ that is a nearest neighbour of a site of $E$ belongs to $\mathcal C$. Suppose $\partial=\partial_1\cup\partial_2$ with $\partial_1,\partial_2$ disjoint, nonempty and without nearest-neighbour edges between them. Let $\Gamma$ be the graph on $\mathbb Z^2$ with all nearest-neighbour edges and all diagonal edges between two sites of $E^c$. Let $\mathcal B$ be the set of edges of $\Gamma$ between $E$ and $E^c$. They are nearest-neighbour edges, and their ends in $E$ lie in $\partial$. Let $\mathcal B_i$ be the set of those with end in $\partial_i$. The cycle space of $\Gamma$ over the field of two elements is generated by the unit squares and the triangles made of one diagonal edge and two nearest-neighbour edges, because the unit squares generate the cycle space of the nearest-neighbour graph and each diagonal can be exchanged for two nearest-neighbour edges. We claim that each generator has an even number of edges in $\mathcal B_1$.

- A triangle has its two diagonal corners in $E^c$. If its third corner is in $E^c$, no edge counts. If the third corner is in $E$, both nearest-neighbour edges share this end, so both or none lie in $\mathcal B_1$.
- For a unit square, list its corners cyclically. If all corners are on one side, no edge counts. If exactly one corner is in $E$, its two edges share it. If two opposite corners are in $E$, each of them carries two edges of $\mathcal B$. If the corners in $E$ are two adjacent or three consecutive ones, then all of them are in $\partial$, since every other corner of the square that lies in $E^c$ is a nearest neighbour of a corner in $E$, hence lies in $\mathcal C$, and is *-adjacent to all corners. They are joined by nearest-neighbour edges, so they belong to the same $\partial_i$, and the two edges of $\mathcal B$ lie in the same $\mathcal B_i$.

A set of edges that meets every cycle in an even number of edges is a cut: the vertices have a two-colouring such that exactly the edges in $\mathcal B_1$ join different colours. $E$ is connected in $\Gamma$ without edges of $\mathcal B$, and so is $E^c$. So each of $E$ and $E^c$ has one colour, and $\mathcal B_1=\emptyset$ or $\mathcal B_1=\mathcal B$. In the second case $\mathcal B_2=\emptyset$. Let $\mathcal B_i=\emptyset$ and take $x\in\partial_i$. Then $x$ has no nearest neighbour in $E^c$ and is diagonal to some $y\in\mathcal C$. A common nearest neighbour $z$ of $x$ and $y$ is in $E$, so $z\in\partial$, and $z$ is joined to $x$ by an edge, so $z\in\partial_i$. But the edge $zy$ is in $\mathcal B_i$. This is a contradiction, and Step 1 is proved.

*Step 2, the path.* The closed clusters are the maximal *-connected sets of closed sites. Suppose that all of them are finite and that neither $0$ nor $(L,0)$ lies in $E(\mathcal C)^c$ for a closed cluster $\mathcal C$. The sites of $\partial\mathcal C$ are open by maximality. Let $I$ be the segment of sites $(j,0)$, $0\le j\le L$. Construct a path as follows. Start at $0$, which is open. Move right along $I$ until the next site belongs to a closed cluster $\mathcal C$. The present site $x$ is joined to $0$ by an open path, which avoids $\mathcal C$. So $x\in E(\mathcal C)$, and hence $x\in\partial\mathcal C$. Let $x'$ be the site of $I$ just after the last site of $I$ in $E(\mathcal C)^c$. It exists because $(L,0)\in E(\mathcal C)$. It is in $E(\mathcal C)$, its left neighbour is in $\mathcal C$, so $x'\in\partial\mathcal C$. By Step 1 go from $x$ to $x'$ inside $\partial\mathcal C$, in at most $|\partial\mathcal C|\le8|\mathcal C|$ steps. Continue from $x'$. The rest of $I$ does not meet $\mathcal C$, so each cluster is used at most once. The path ends at $(L,0)$ and has at most $L+8\sum_{j=0}^L|\mathcal C(j)|$ steps, where $\mathcal C(j)$ is the closed cluster of $(j,0)$, empty if $(j,0)$ is open.

*Step 3, probabilities.* A *-connected set of $k$ sites that contains a given site is traced by a *-walk of $2(k-1)$ steps around a spanning tree. So there are at most $64^k$ such sets, and $P(|\mathcal C(j)|\ge k)\le\sum_{i\ge k}(64q)^i$. For $64q<1$ all clusters are finite almost surely. If $0\in E(\mathcal C)^c$, both half axes from $0$ meet $\mathcal C$, in $(j,0)$ and $(-j',0)$ with $j,j'\ge0$, so $|\mathcal C|\ge j+1$. This has probability at most $\sum_{j\ge0}\sum_{i\ge j+1}(64q)^i$, which tends to zero with $q$. The same holds for $(L,0)$. By Markov's inequality the probability that $8\sum_{j=0}^L|\mathcal C(j)|>\eta L$ is at most $\frac{8(L+1)}{\eta L}E|\mathcal C(0)|\le\frac{16}\eta\sum_{i\ge1}i(64q)^i$, which also tends to zero with $q$. $\square$

A path from Lemma 6.1 with $\eta\le1$ stays in $[-2L,2L]^2$.

## 7. A branching random walk

Fix $\delta\in(0,1)$. In the branching random walk $\mathcal Z^\delta$ a particle that starts at $y\in\mathbb R^d$ carries a Brownian path $y+B(t)$, $0\le t\le\delta$, with covariance $tI/d$, and an independent Poisson number of mean $\delta$ of marks, independent and uniform on $[0,\delta]$. Its children are one particle that starts at $y+B(\delta)$ and, for each mark $t$, two particles that start at $y+B(t)$. Given their starting points the children behave independently in the same way. Generation 0 is one particle at $0$ unless stated otherwise.

**Lemma 7.1.** Let $0<c_*<2/\sqrt d$. There are $\delta\in(0,1/8)$, $t_0\in\delta\mathbb N$ and $p\in(0,1)$ such that for all integers $k\ge1$ and all $y\in\mathbb R^d$ with $|y|\le c_*kt_0$, generation $kt_0/\delta$ has a particle that starts in $\{x:|x-y|\le1\}$ with probability at least $p$.

*Proof.* The mean measure of the displacement of the children is $M=N(0,\delta I/d)+2\int_0^\delta N(0,tI/d)dt$, of total mass $1+2\delta$. The mean measure of generation $g$ is the convolution power $M^{*g}$. Expanding, it is a sum over $k\le g$ of $\binom gk2^k$ times an integral of measures $N(0,tI/d)$ with $(g-k)\delta\le t\le g\delta$. The part with $k\le4\delta g$ has mass at least $\frac12(1+2\delta)^g$, because a binomial variable with parameters $g$ and $2\delta/(1+2\delta)$ exceeds $4\delta g$ with probability at most $1/2$ by Markov's inequality. Let $t_0=g\delta$ and $|v|\le c_*$. For a start within one of $0$, the displacement to a point within one of $t_0v$ has norm at most $c_*t_0+2$. So the expected number $EJ$ of particles of generation $g$ that start within one of $t_0v$ is at least
$$c\,(1+2\delta)^g\,t_0^{-d/2}\exp\Big(-\frac{d(c_*t_0+2)^2}{2(1-4\delta)t_0}\Big).$$
As $\log(1+2\delta)\ge2\delta-2\delta^2$, the exponent is at least $t_0\big(2-2\delta-\frac{dc_*^2}{2(1-4\delta)}\big)-C$. Since $dc_*^2/2<2$, we can fix $\delta$ so small that the bracket is positive, and then $t_0$ so large that $EJ\ge2$, uniformly in the start and in $v$. The number of children has all moments, so $E[J(J-1)]\le C_2$ for a constant $C_2$. Let $p=\min(1/2,2/C_2)$. Let $\pi_k$ be the infimum, over starts within one of $0$, of the probability that generation $kg$ has a particle starting within one of $kt_0v$. For $k=0$, $\pi_0=1\ge p$. If $\pi_k\ge p$, then by independence of the families of the $J$ particles of generation $g$,
$$\pi_{k+1}\ge1-E(1-p)^J\ge pEJ-\tfrac12p^2E[J(J-1)]\ge2p-\tfrac12C_2p^2\ge p .$$
For given $y$ take $v=y/(kt_0)$. $\square$

## 8. The independent trial

Fix $\delta$, integers $G\ge1$, $s\ge1$ and put $\ell=\lfloor\delta n\rfloor$, $T=G\delta$. Let $A$ be a finite set with $|A|\le C_0/u$.

*Arms and pieces.* A trajectory $w$ rooted at its first entrance $X=w_0$ to a set has a forward arm $w_0,w_1,\dots$ and a backward arm $w_0,w_{-1},\dots$. Piece $j\ge0$ of the forward arm is $w[j\ell,(j+1)\ell]$. Piece $0$ of the backward arm is $w[-m_0-\ell,0]$ and piece $j\ge1$ is $w[-m_0-(j+1)\ell,-m_0-j\ell]$. The *start* of piece $j$ is the vertex with index $j\ell$, or $-m_0-j\ell$ on a backward arm.

*Trial.* Draw a Poisson process with intensity $u\nu$ on $H_A$. The trajectories found are initial. Piece $j$ of each of their arms has generation $j$. Then process the pieces of generation $0,1,\dots,G-1$ in order. For each such piece $V$ draw a new independent Poisson process with intensity $u\nu$ on $H_V$, and root the trajectories found at their first entrance to $V$. If $V$ has generation $g$, piece $j$ of the arms of these new trajectories has generation $g+1+j$. So every arm has exactly one piece of generation $G$. The *candidate* of an arm is the range of the walk along this arm during the $sn$ steps (rounded down) from the start of its piece of generation $G$ outwards. The sets $A$, the pieces of generation less than $G$, and the candidates are the *objects* of the trial. Distinct objects other than $A$ use step intervals on arms which overlap at most in endpoints.

*Replacement.* By Lemma 5.2(a) each backward arm can be replaced after its first $m_0$ steps by an ordinary walk independent of the prefix and of everything drawn before, with an error probability at most $\epsilon_u$ per trajectory. We do this. Since the number of trajectories is tight (shown below), the total error tends to zero.

**Lemma 8.1.** Let $V$ be the range of an ordinary walk of $\ell$ steps, or of such a walk with a prefix of $m_0$ steps attached at its start. For $x\in V$ let $\iota(x)$ be the least index at which $x$ is visited, counted in steps of the ordinary walk, and $0$ on the prefix. Then $u\,\mathrm{cap}(V)\to\delta$ in probability, and the image of $u\,e_V$ under $\iota/n$ converges weakly in probability to Lebesgue measure on $[0,\delta]$.

*Proof.* The prefix changes capacities by at most $m_0+1=o(1/u)$. By Lemma 3.1(b) the capacity of the range over an interval of $tn$ steps, times $u$, tends in probability to $u\kappa tn=t$. Cut $[0,\delta]$ into $k$ equal intervals $I_1,\dots,I_k$ and let $V_i$ be the range over the corresponding steps. By (1.5) the mass that $ue_V$ gives to $\{x:\iota(x)/n\in I_i\}$ is at most $u\,\mathrm{cap}(V_i)$, plus $o(1)$ from the prefix if $i=1$. This is at most $\delta/k+o(1)$. The sum over $i$ is $u\,\mathrm{cap}(V)=\delta+o(1)$. So each mass is $\delta/k+o(1)$ in probability. Let $k\to\infty$ after $u\to0$. $\square$

**Lemma 8.2.** Consider the family that descends from one forward arm that is an ordinary walk from $0$, that is, its pieces, the trajectories found by them, and so on, up to generation $G$. As $u\downarrow0$ the family tree of its pieces, their paths, and the walks on the candidates, in the time unit $n$ and the space unit $\sqrt n$, converge jointly in law to the branching random walk $\mathcal Z^\delta$ up to generation $G$, together with independent Brownian paths of length $s$ and covariance $tI/d$ attached to the starting points of generation $G$.

*Proof.* Argue by induction on the generation. Assume convergence for the pieces of generation at most $g$. By the Skorokhod representation we may assume almost sure convergence of these scaled paths, uniformly in time. Consider a piece $V$ of generation $g<G$. Its draw is independent of all earlier draws given $V$. The number of trajectories is Poisson with mean $u\,\mathrm{cap}(V)$, and given their number their entrance points are independent with law $e_V/\mathrm{cap}(V)$. By Lemma 8.1 the scaled entrance indices converge to a Poisson number of mean $\delta$ of independent uniform points on $[0,\delta]$, independent of the limit of the path. Hence the scaled entrance points converge to the limit path taken at the marks. Given the entrance points the forward arms are independent ordinary walks. The backward arms are, after the replacement, ordinary walks after a prefix whose length is $o(n)$ and whose displacement is $o(\sqrt n)$ with probability tending to one by Lemma 5.2(b). By Donsker's theorem all these arms converge to independent Brownian paths. The next piece on the arm of $V$ is a further stretch of an ordinary walk, independent of $V$ and of the draw. This is the transition law of $\mathcal Z^\delta$. The numbers of pieces are tight because they converge in law. The candidates are treated in the same way. $\square$

The law of the family of one forward arm, relative to its starting vertex, does not depend on $A$. This gives uniformity below.

**Lemma 8.3 (choice of constants).** Let $\eta\in(0,1/4)$ and $q\in(0,1)$. There are constants $\delta,G,s,r,M$ (with $T=G\delta$) that depend only on $d,\eta,q$ such that $M>4r$, $(T+s+1)\le(1+\eta)\varsigma M$, and the following holds. Let $x\in\mathbb R^d$, let $A\subset B(x,r\sqrt n)$ be finite with $s/2\le u\,\mathrm{cap}(A)\le2s$ and $|A|\le2sn$, and let $f_1,\dots,f_4$ be unit vectors. Call the independent trial from $A$ *good* if for each $i\le4$ it has a candidate $A_i$ that lies in $B(x+M\sqrt nf_i,r\sqrt n)$, the four chosen candidates belong to different arms, and moreover

(i) $s/2\le u\,\mathrm{cap}(A_i)\le2s$ and $|A_i|\le2sn$,
(ii) every vertex of $A_i$ is joined to a vertex of $A$ by a path of at most $(T+s+1)\gamma n$ edges, all traversed by the trajectories of the trial.

Then the trial is good with probability at least $1-q/4$ for all $u\le u_0$, where $u_0$ depends only on $d,\eta,q$ and these constants.

*Proof.* Choose $c_*<1/\varsigma$ with $1/c_*\le(1+\eta/2)\varsigma$. Take $\delta,t_0,p$ from Lemma 7.1. Choose an integer $s$ with $4e^{-sp/8}\le q/8$. Choose $r\ge4$ such that a Brownian path with covariance $tI/d$ stays within $r/2$ of its start during time $s$ with probability at least $3/4$. Let $T=kt_0$ and $M=c_*T-r$. For $k$ large $M>4r$, and $(T+s+1)/M\to1/c_*$, so $T+s+1\le(1+\eta)\varsigma M$. Put $G=T/\delta$.

Consider one initial trajectory. Its forward arm starts at some $X\in A$, so the vector $y=(x+M\sqrt nf_i-X)/\sqrt n$ has $|y|\le M+r=c_*T$. By Lemma 7.1 the limiting family from the starting point $0$ has with probability at least $p$ a particle of generation $G$ that starts within one of $y$. Choose the first such particle in a fixed order. Its attached Brownian path stays within $r/2$ of its start with probability at least $3/4$, so within $r/2+1<r$ of $y$. The set of configurations with these properties, with strict margins, is open. By Lemma 8.2 and compactness of $\{|y|\le c_*T\}$ (take a subsequence along which $u\to0$ and $y$ converges), for small $u$ and all $y$ the discrete family has a candidate in $B(x+M\sqrt nf_i,r\sqrt n)$ with probability at least $p/2$. The initial trajectories have independent families, and their number is Poisson with mean at least $s/2$. So the probability that no initial trajectory gives such a candidate for a given $i$ is at most $e^{-sp/4}\le q/32$, and at most $q/8$ for all four $i$. The four balls are disjoint for different $f_i$ if these are at distance at least $1$ from each other, which is the case where the lemma is used ($M>4r$). Then the chosen candidates are different. Different candidates belong to different arms by construction. (Below $f_i=\pm v,\pm w$.)

The number of initial trajectories is Poisson with mean at most $2s$, so the number of arms in the trial is tight uniformly in $A$, by Lemma 8.2 for forward and, after the replacement, backward arms. For each candidate $u\,\mathrm{cap}\to s$ in probability by Lemma 3.1(b), and it has at most $sn+1$ vertices. This gives (i) with probability tending to one. For (ii) let $\varepsilon'=\delta/(8(T+s+1))$. By Lemma 2.2 with probability tending to one, for each piece without its prefix any two of its vertices are joined inside the graph of the piece by at most $(\gamma\delta+\gamma\varepsilon')n$ edges, and similarly for each candidate by at most $(\gamma s+\gamma\varepsilon')n$ edges. Prefixes add at most $m_0$ edges. By induction on the generation, every vertex of a piece of generation $g$ is joined to $A$ by at most $(g+1)[(\gamma\delta+\gamma\varepsilon')n+m_0]$ edges. For a piece $0$ this uses the entrance vertex, which belongs to the parent piece (or to $A$). For a later piece it uses its start, which belongs to the piece before it on the arm. The start of the piece of generation $G$ belongs to a piece of generation $G-1$, or it is reached from the entrance vertex through a prefix. So every vertex of a candidate is reached within $G[(\gamma\delta+\gamma\varepsilon')n+m_0]+m_0+(\gamma s+\gamma\varepsilon')n\le(T+s+1)\gamma n$ edges for small $u$, because $G\varepsilon'\le1/8$. All errors are uniform in $A$ and $x$, since the families are translates of families with universal laws. $\square$

**Lemma 8.4 (overlaps in the trial).** Fix the constants of Lemma 8.3 and $C_0$. For every $\delta'>0$ and every $q>0$ there are $J$, $C_3$, $R_0$ such that for small $u$, uniformly in $A,x$ as in Lemma 8.3 and in finite sets $K$ with $u\,\mathrm{cap}(K)\le C_0$, with probability at least $1-q/4$ the independent trial has at most $J$ objects, each has $u\,\mathrm{cap}\le C_3$, each lies in $B(x,R_0\sqrt n)$, and
$$u\nu(H_V\cap H_{V'})\le\delta',\qquad u\nu(H_V\cap H_K)\le\delta'$$
for any two distinct objects $V,V'$ of the trial and for every object $V\ne A$. The constants $J,C_3,R_0$ do not depend on $\delta'$ and $C_0$.

*Proof.* The first three properties follow from tightness (Lemma 8.2 and Lemma 3.1), with $J,C_3,R_0$ chosen for error probability $q/8$. For the overlaps reveal the objects in the following order. Reveal trajectories in the order of the draws, on each trajectory first the forward and then the backward arm, on each arm the steps outwards. Every object $V\ne A$ is, up to a prefix of at most $m_0+1$ vertices, the range of an ordinary walk with at most $\max(\delta,s)n$ steps. Its increments are independent of its start and of everything revealed before. So given the past, (4.2) with $K$ replaced by any object revealed before (with $u\,\mathrm{cap}\le C_3$), or by $K$, shows that the conditional mean of the overlap is at most $o(1)+u(m_0+1)=o(1)$, uniformly. Stop after $J$ objects or when a capacity exceeds $C_3/u$. There are at most $J^2+J$ comparisons. By Markov's inequality the probability that one of them exceeds $\delta'$ tends to zero. $\square$

## 9. The exploration

Fix a unit vector $v=z/|z|$, $z\in\mathbb Z^d$, a unit vector $w$ orthogonal to $v$, and $\eta\in(0,1/4)$. Take $q=\min(q_\eta,1/4)$ from Lemma 6.1 and then $\delta,G,s,r,M$ from Lemma 8.3 and $J,C_3,R_0$ from Lemma 8.4. For $\mathbf z=(i,j)\in\mathbb Z^2$ let $x_{\mathbf z}=M\sqrt n(iv+jw)$. Fix a large integer $L$ and the box $\Lambda_L=[-2L,2L]^2\cap\mathbb Z^2$.

*States.* The exploration keeps a list of *recorded sets*. Each has a label in $\mathbb Z^2$, is contained in $B(x_{\mathbf z},R_0'\sqrt n)$ if its label is $\mathbf z$, and has $u\,\mathrm{cap}\le C_3'$, where $R_0'=R_0+M+r$ and $C_3'=\max(C_3,2s,1)$. A recorded set is either already *queried* or *reserved*. A query of $F$ reveals all trajectories of the interlacement process at level $u$ that meet $F$ and were not seen before. If $K$ is the union of the sets queried so far, then given the history the unseen trajectories form a Poisson process of intensity $u\nu$ restricted to the complement of $H_K$. This follows by induction from the independence of Poisson processes on disjoint sets, since the next set to be queried is a function of the history.

*Start.* Let $\Omega_0$ be the event that exactly one trajectory visits $0$. It has positive probability for each $u$. Record $\{0\}$ with label $(0,0)$ as queried. Given $\Omega_0$, the future of the trajectory from its first visit to $0$ is an ordinary walk. Let $A_{(0,0)}$ be the range of its first $\lfloor sn\rfloor$ steps. By Lemmas 2.2 and 3.1 and the choice of $r$, with conditional probability at least $1/2$ for small $u$ it satisfies $A_{(0,0)}\subset B(0,r\sqrt n)$, $s/2\le u\,\mathrm{cap}(A_{(0,0)})\le2s$, $|A_{(0,0)}|\le2sn$, and $D_u(0,y)\le2s\gamma n$ for all $y\in A_{(0,0)}$. Call this event $\Omega_1$. On $\Omega_1$ reserve $A_{(0,0)}$ with label $(0,0)$ and call $(0,0)$ reached. We have $u\nu(H_{\{0\}}\cap H_{A_{(0,0)}})\le u$.

*Tests.* As long as there is a reached untested site in $\Lambda_L$, take the one that was reached first and test it. The test of $\mathbf z$ runs the trial of Section 8 with $A=A_{\mathbf z}$, centre $x_{\mathbf z}$ and $f_i\in\{v,-v,w,-w\}$, with the true queries in place of the independent draws. The test stops and is called a failure as soon as one of the following would be violated. (All of these conditions are checked with the known history before the next query or reservation.)

(T1) There are at most $J$ objects, each with $u\,\mathrm{cap}\le C_3$ and contained in $B(x_{\mathbf z},R_0\sqrt n)$.
(T2) Every new object $V$ satisfies $u\nu(H_V\cap H_O)\le\delta'$ for all objects $O\neq V$ of this test and all recorded sets $O$ whose labels are within distance $h+1$ of $\mathbf z$.

Here $h=4R_0'/M+4$, and $\delta'>0$ is fixed below. The queried pieces are recorded with label $\mathbf z$. The test is a success if the trial is good in the sense of Lemma 8.3. Then for each neighbour $\mathbf z'=\mathbf z\pm(1,0),\mathbf z\pm(0,1)$ that was not reached before, the corresponding candidate is reserved as $A_{\mathbf z'}$ with label $\mathbf z'$, and $\mathbf z'$ is called reached. Each site is reached at most once and tested at most once. So each label carries at most $J+2$ recorded sets.

**Lemma 9.1.** One can choose $\delta'>0$, depending on the constants fixed before, such that for $u\le u_1$ ($u_1$ independent of $L$, $v$, $w$) each test succeeds with conditional probability at least $1-q$ given the history before the test.

*Proof.* Fix the history. Let $K_{\mathrm{near}}$ be the union of the sets recorded before the test with labels within $h+1$ of $\mathbf z$. Then $u\,\mathrm{cap}(K_{\mathrm{near}})\le C_0:=(J+2)(2h+5)^2C_3'$. By Lemmas 8.3 and 8.4 (with this $C_0$, with $K=K_{\mathrm{near}}$ and with $K$ replaced by monotonicity by any part of it) the independent trial is good and satisfies (T1) and (T2) with probability at least $1-q/2$ for small $u$.

Now compare the true test with the independent trial. At a query of $F$, let $K$ be the union of all sets queried before. The independent draw is a Poisson process on $H_F$. Deleting from it the trajectories in $H_K$ gives exactly the conditional law of the true answer. So the two can be coupled to agree except with conditional probability at most $u\nu(H_F\cap H_K)$. As long as (T1) and (T2) hold, we bound this number. The sets queried before $F$ with label within $h$ of $\mathbf z$ number at most $(J+2)(2h+3)^2$, and each contributes at most $\delta'$. For the objects of the present test and for $F\ne A_{\mathbf z}$ this is (T2). For $F=A_{\mathbf z}$ and a set $O$ recorded before the test, the later recorded one of the two was compared with the earlier one by (T2) when it was created. (Its creation took place in a test at a site within distance one of its label, and this is why (T2) uses $h+1$. For the pair $\{0\},A_{(0,0)}$ the overlap is at most $u\le\delta'$.) A set $O$ with label $\mathbf y$, $|\mathbf y-\mathbf z|>h$, is at distance at least $M\sqrt n|\mathbf y-\mathbf z|-2R_0'\sqrt n\ge\frac12M\sqrt n|\mathbf y-\mathbf z|$ from $F$. By Lemma 4.2(a) all these sets together contribute at most
$$\frac{C(J+2)C_3'^2}{u\,(M\sqrt n)^{d-2}}\sum_{\mathbf y\in\mathbb Z^2\setminus\{0\}}|\mathbf y|^{2-d}\le C'u^{(d-4)/2}.$$
The sum converges because $d-2\ge3>2$. This is the place where the full planar grid can be used for $d\ge5$. So
$$u\nu(H_F\cap H_K)\le(J+2)(2h+3)^2\delta'+C'u^{(d-4)/2}.$$
Choose $\delta'$ such that the first term is at most $q/(4J)$, and then $u$ so small that the second is at most $q/(4J)$. There are at most $J$ queries. So the probability that the true test and the independent trial differ before the first violation of (T1) or (T2) is at most $q/2$. $\square$

**Lemma 9.2.** For $u\le u_1$, given $\Omega_1$, with conditional probability at least $1/2$ the site $(L,0)$ is reached, and then $D_u(0,y)\le2s\gamma n+(1+\eta)L(T+s+1)\gamma n$ for all $y\in A_{(L,0)}$.

*Proof.* Attach to the sites of $\mathbb Z^2$ independent uniform variables $\xi_{\mathbf z}$ and realise the outcome of the test at $\mathbf z$ such that it succeeds whenever $\xi_{\mathbf z}\le1-q$. This is possible by Lemma 9.1, with the rest of the test sampled from its conditional law given the outcome. Call $\mathbf z$ open if $\xi_{\mathbf z}\le1-q$. The open sites form a Bernoulli configuration. An open reached site in $\Lambda_L$ is tested with success, so its neighbours are reached. Define the level of $(0,0)$ as $0$ and the level of a site reached in the test of $\mathbf z$ as the level of $\mathbf z$ plus one. Since sites are tested in the order in which they are reached, levels of tested sites are nondecreasing in the order of testing. We show by induction on $j$ that a site joined to $(0,0)$ by an open path of $j$ steps in $\Lambda_L$ is reached with level at most $j$. For $j=0$ this is clear. The site $\mathbf y$ before the last one on the path has level at most $j-1$ and is open, so it is tested with success. If the last site was not reached before this test, its level is that of $\mathbf y$ plus one. If it was reached before, it was reached in the test of a site with level at most that of $\mathbf y$. In both cases its level is at most $j$. By Lemma 8.3(ii) and induction every vertex $y$ of $A_{\mathbf z}$ satisfies $D_u(0,y)\le2s\gamma n+j(T+s+1)\gamma n$ if $\mathbf z$ has level $j$. Lemma 6.1 completes the proof. $\square$

## 10. The upper bound

**Proposition 10.1.** $\limsup_{u\downarrow0}\sup_{|v|=1}\rho_u(v)/H_u\le1$.

*Proof.* Let $\eta\in(0,1/4)$ and $u\le u_1$. Fix $v=z/|z|$. For every $L$, with probability at least $c(u):=\frac12P(\Omega_1)>0$, which does not depend on $L$, there is a visited vertex $y\in B(LM\sqrt nv,r\sqrt n)$ with $D_u(0,y)\le2s\gamma n+(1+\eta)^2L\varsigma M\gamma n$, by Lemmas 9.2 and 8.3. On this event $[0]_u=0$. Both $y$ and $[LM\sqrt nv]_u$ are visited vertices in $B(LM\sqrt nv,r\sqrt n)$. The largest distance $D_u$ between visited vertices in this ball is finite almost surely and is bounded by the same quantity for a ball of radius $r\sqrt n+d$ around a lattice site, whose law does not depend on $L$. So it is tight in $L$ for fixed $u$. By (0.3), $D_u([0]_u,[LM\sqrt nv]_u)/(LM\sqrt n)\to\rho_u(v)$ in probability. An event of probability at least $c(u)/2$ on which this ratio is at most $(1+\eta)^2\varsigma\gamma\sqrt n+o(1)$ as $L\to\infty$ is compatible with this only if $\rho_u(v)\le(1+\eta)^2\varsigma\gamma\sqrt n=(1+\eta)^2H_u$. Here $u_1$ does not depend on $v$. Let $\eta\downarrow0$. $\square$
E
wc out/proof.md; grep -n ';' out/proof.md | head
````

### TOOL RESULT  2026-12-31T10:05:32

````
234  6507 44486 out/proof.md
````

## ASSISTANT  2026-12-31T10:06:00

The upper bound is written and I have rechecked it. Next is the lower bound.

### TOOL CALL Bash  2026-12-31T10:08:00

````
command:
cd /WORK; echo "- $(date -u +%H:%M) proof.md sections 0-10 written and self-checked. Next: sections 11-19 lower bound appended by script." >> notes.md
cat >> out/proof.md <<'E'

# Lower bound

## 11. Time blocks

Fix $\varepsilon\in(0,1/4)$. The parameters $\xi\in(0,1/10)$, then $\beta=\xi/(80d)$, then $\delta\in(0,1)$ are fixed later, in this order, and depend only on $d,\varepsilon$. (This $\delta$ is new and has nothing to do with Sections 7 to 9.) Then $u\downarrow0$. Put
$$m=\lfloor\delta n\rfloor,\qquad R=(\log(1/u))^2 .$$
The intensity of the process is $u'\in[u,2u]$, while $n,m,R$ refer to $u$. "For small $u$" means for $u\le u_2(d,\varepsilon,\xi,\delta)$. All $o(1)$ are as $u\downarrow0$ with the other parameters fixed, uniformly in $u'$ and in positions.

Give each trajectory an independent uniform phase modulo $m$, relative to a measurable choice of time origin. Cut it into *blocks* of $m$ steps that start at the times of this phase. Consecutive blocks share an endpoint. A block is identified by its trajectory and its index, so different blocks may have the same range. For a block $P$ let $V(P)$ be its range and $D(P)$ its Euclidean diameter. The *chronological neighbours* of $P$ are its predecessor and its successor on its trajectory. A *run* of length $j$ consists of $j$ consecutive blocks of one trajectory. Let
$$\mu_j=\frac{u'}m\sum_{x\in\mathbb Z^d}P_x^{(jm)},$$
where $P_x^{(k)}$ is the law of $k$ steps from $x$. By (1.7) $\mu_j$ is invariant under reversal. Under $\mu_j$ each fixed block of the run has law $\mu_1$, and given this block the blocks after it and the reversed blocks before it are independent ordinary walks from its two endpoints.

**Lemma 11.1.** The expected number of runs of length $j$ in a set of paths is given by $\mu_j$. Consider ordered $r$-tuples of runs with prescribed lengths $j_1,\dots,j_r$ such that any two of them on the same trajectory are separated by at least one block that belongs to neither. Then for every measurable $\Phi\ge0$ on tuples of paths
$$E\sum\Phi(\text{tuple})\le(1+r\chi)^r\int\Phi\prod_{i=1}^r d\mu_{j_i},\qquad\chi=\frac{C}{u'm^{d/2-1}} .$$
If $r\le C_\delta R$ then $(1+r\chi)^r\le2$ for small $u$.

*Proof.* The first statement is (4.1), where the phase keeps each time with probability $1/m$. For the second, group the labels by trajectory and order each group in time. By the multivariate Mecke formula for Poisson processes, the expected sum over tuples with a given grouping is the integral of $\Phi$ against a product over the groups. In a group the first run has law $\mu_{j}$. Suppose a run ends at $x$ and the next run of the group starts after a gap of $g\ge1$ blocks. Its starting vertex is $y$ with probability $p_{gm}(y-x)$, and it then follows an ordinary walk. The phase is already fixed. By (1.1) $\sum_{g\ge1}p_{gm}(y-x)\le Cm^{-d/2}$. So relative to an independent run with law $\mu_{j'}$ this costs a factor at most $Cm^{-d/2}m/u'=\chi$. A system of ordered groups is determined by giving each label either no predecessor or one of the other labels as predecessor. Summing over all these assignments gives at most $(1+r\chi)^r$. For fixed $\delta$, $\chi\le C_\delta u^{(d-4)/2}$ and $r^2\chi\le C_\delta R^2u^{(d-4)/2}\to0$, because $d\ge5$. $\square$

Call a block *bounded* if $\mathrm{cap}(V(P))\le(1+\xi)\kappa m$ and $D(P)\le R\sqrt n$.

**Lemma 11.2.** Let $\theta\ge0$ be fixed.
(a) Uniformly over nonempty $F\subset\mathbb Z^d$ with $|F|\le m+1$ and $\mathrm{cap}(F)\le(1+\xi)\kappa m$,
$$\int1\{V(P)\cap F\ne\emptyset\}e^{\theta D(P)/\sqrt n}\,d\mu_1(P)\le u'm\big[(1+\xi)\kappa+C_\theta\sqrt\delta+o(1)\big].$$
(b) For small $u$, uniformly in $x\in\mathbb R^d$, $\int1\{V(P)\cap B(x,3R\sqrt n)\ne\emptyset\}e^{\theta D(P)/\sqrt n}d\mu_1(P)\le u^{-d}$.
(c) With probability tending to one, uniformly in $x$, all blocks that meet $B(x,3R\sqrt n)$ are bounded.

*Proof.* (a) Let $a=\mathrm{cap}(F)$ and let $a_i,q$ be as in Section 5 for $A=F$. Then $a\le m+1$ and $q\le Cm^{2/3}=o(m)$. The mass without the exponential is $\frac{u'}m\sum_{i=0}^ma_i$ by Lemma 5.1(a). Fix $\varepsilon_1\in(0,1)$. By Lemma 5.1(a) the terms with $i\le\varepsilon_1m$ have sum at most $2(\varepsilon_1m+q+1)a$. For $i>\varepsilon_1m$ Lemma 5.1(b) gives $a_i\le a(1+C_{\varepsilon_1}m^{2-d/2})$. Since $\varepsilon_1$ is arbitrary, the mass is at most $u'a(1+o(1))$, uniformly in $F$.

Next consider large diameters. Decompose at the first entrance to $F$, at time $i$ and at the site $y$. The part before it, reversed, is a walk of $i$ steps from $y$ that avoids $F$ after time zero. The part after it is an ordinary walk of $m-i$ steps. If $D(P)>4\lambda$, one of the two parts has a vertex at distance more than $\lambda$ from $y$. By (1.2) and Lemma 5.1(a) the second part contributes at most $\sum_{i=0}^ma_i\,2de^{-\lambda^2/(2dm)}\le Cm^2e^{-\lambda^2/(2dm)}$. For the first part use the Cauchy-Schwarz inequality for the measure $\sum_{y\in F}P_y$. It contributes at most
$$\sum_{i=0}^ma_i^{1/2}\big(|F|2de^{-\lambda^2/(2dm)}\big)^{1/2}\le\Big((m+1)\sum_{i=0}^ma_i\Big)^{1/2}\big(2d(m+1)\big)^{1/2}e^{-\lambda^2/(4dm)}\le Cm^2e^{-\lambda^2/(4dm)} .$$
So the $\mu_1$ mass of blocks that hit $F$ and have $D(P)/\sqrt n>t$ is at most $Cu'm\exp(-t^2n/(64dm))\le Cu'm\exp(-t^2/(64d\delta))$. Therefore
$$\int1\{V(P)\cap F\neq\emptyset\}\big(e^{\theta D(P)/\sqrt n}-1\big)d\mu_1\le Cu'm\int_0^\infty\theta e^{\theta t-t^2/(64d\delta)}dt\le C_\theta\sqrt\delta\,u'm .$$

(b) Fix the increments of a block. At most $C(1+R\sqrt n+D(P))^d$ of its translates meet the ball. By (1.2) $D(P)/\sqrt n$ has a Gaussian tail under $P_0$. So the integral is at most $\frac{u'}mC_{\delta,\theta}R^dn^{d/2}\le C_{\delta,\theta}'R^du^{2-d/2}\le u^{-d}$ for small $u$.

(c) The expected number of blocks that meet the ball and are not bounded is at most $\frac{u'}mE_0[C(1+R\sqrt n+D(P))^d1\{P\text{ not bounded}\}]$. By Cauchy-Schwarz this is at most $u^{-d}P_0(P\text{ not bounded})^{1/2}$ for small $u$. By Lemma 3.1(c) and (1.2), $P_0(P\text{ not bounded})\le e^{-c_\xi m}+2de^{-cR^2/\delta}$, and this is smaller than every power of $u$, since $m\ge c\delta/u$ and $R=(\log(1/u))^2$. $\square$

Fix $x\in\mathbb R^d$. Let $\mathcal G=\mathcal G_x$ be the finite graph whose vertices are the blocks that meet $B(x,3R\sqrt n)$. Two blocks are adjacent if their ranges intersect. Chronological neighbours in $\mathcal G$ are adjacent. For a finite set $\mathcal S$ of blocks its *maximal runs* are the maximal strings of consecutive blocks of one trajectory in $\mathcal S$. Two maximal runs on one trajectory are separated by at least one block outside $\mathcal S$, so Lemma 11.1 applies to them.

## 12. Connected sets have few runs

**Lemma 12.1.** There is $\delta_1(\beta,d)>0$ such that for fixed $\delta\le\delta_1$ and fixed $0<c_1<c_2$ (they may depend on $\delta$), with probability tending to one uniformly in $x$, no connected set of $l\in[c_1R,c_2R]$ vertices of $\mathcal G$ has $\beta l$ or more maximal runs.

*Proof.* By Lemma 11.2(c) count only sets of bounded blocks. Let $\mathcal S$ be connected with $l$ blocks and maximal runs $\rho_1,\dots,\rho_r$. The graph on the runs, with an edge if two runs contain intersecting blocks, is connected. Choose a spanning tree of it, for each of its edges an intersecting pair of blocks, and a root run. Together with the chronological edges inside the runs this gives a spanning tree on the $l$ blocks. Root it at the first block of the root run and order children arbitrarily. Mark each edge as a contact edge, as a step to the successor, or as a step to the predecessor. There are at most $4^l$ rooted plane trees with $l$ vertices and $3^{l-1}$ markings, so at most $12^l$ *templates*. A template determines the number and the lengths of the runs. So the expected number of sets $\mathcal S$ with $r$ maximal runs is at most the sum over templates with $r$ runs of the expected number of tuples of runs that fit the template. By Lemma 11.1 each such expectation is at most twice the integral over the product measure of the indicator that all blocks are bounded, that the root block meets $B(x,3R\sqrt n)$, and that the contact edges of the template are intersections.

In every run other than the root run the *designated* block is the one with the contact edge towards the root. In the root run it is the root block. Integrate the runs one at a time, a run after all of its descendants. Given its parent block $Q$, which is bounded, the integral over a run is at most the $\mu_1$ mass of blocks (its designated block) that hit $V(Q)$, times bounds for its descendant runs that hold uniformly in its blocks. By Lemma 11.2(a) with $\theta=0$ this mass is at most $C_4u'm\le C_5\delta$ for small $u$ and $\delta\le1$. The root run gives at most $u^{-d}$ by Lemma 11.2(b). So the expected number of $\mathcal S$ is at most $2u^{-d}12^l\sum_{r\ge\beta l}(C_5\delta)^{r-1}\le4u^{-d}12^l(C_5\delta)^{\beta l-1}$ if $C_5\delta\le1/2$. Choose $\delta_1$ such that also $12(C_5\delta_1)^\beta\le e^{-1}$. The sum over $l\ge c_1R$ is at most $C_\delta u^{-d}e^{-c_1R}\to0$, because $R=(\log(1/u))^2$. $\square$

## 13. Few defective blocks on a path

*Metric test.* For $j\in\{1,2\}$ a walk $Y$ of $jm$ steps passes the test if $|d_Y(Y_i,Y_{i'})-\gamma(i'-i)|\le\xi\gamma m$ for all $0\le i\le i'\le jm$, where $d_Y$ is the distance in the graph traversed by $Y$. Let $\omega_u$ be the larger of the two failure probabilities. By Lemma 2.2 $\omega_u\to0$ for fixed $\delta,\xi$. The test is invariant under reversal of $Y$.

A block $P\in\mathcal G$ is *defective* if

(A) $P$ fails the test for $j=1$, or for a chronological neighbour $P'\in\mathcal G$ the walk of $2m$ steps formed by $P$ and $P'$ fails the test for $j=2$, or
(B) $P$ meets a block of $\mathcal G$ that is neither $P$ nor a chronological neighbour of $P$.

**Lemma 13.1.** Let $P\in\mathcal G$ be nondefective and let $P^-,P^+\in\mathcal G$ be its two chronological neighbours. If $y\in V(P)\cap V(P^-)$ and $y'\in V(P)\cap V(P^+)$, then every path from $y$ to $y'$ in the graph traversed by $P$ has at least $(1-3\xi)\gamma m$ edges.

*Proof.* Let $y'$ have index $i$ on $P$ and index $i'\ge m$ on the walk formed by $P$ and $P^+$. The distance is zero, so $\gamma(i'-i)\le\xi\gamma m$ and $i\ge(1-\xi)m$. In the same way every index of $y$ on $P$ is at most $\xi m$. The test for $P$ gives distance at least $\gamma(1-2\xi)m-\xi\gamma m$. $\square$

**Lemma 13.2.** There is $\delta_2(\xi,d)\le\delta_1(\beta,d)$ such that for fixed $\delta\le\delta_2$ and fixed $c_1>0$, $c_2$ (they may depend on $\delta$) and every integer $k=k(u)\in[c_1R,c_2R]$, with probability tending to one uniformly in $x$, every simple path of $k$ blocks in $\mathcal G$ has fewer than $\xi k$ defective blocks.

*Proof.* Work on the event that all blocks of $\mathcal G$ are bounded and that the conclusion of Lemma 12.1 holds for all $l\in[c_1R,2c_2R]$. Suppose a simple path has at least $\xi k$ defective blocks. For each of them add to the path one witness block if needed: the neighbour $P'$ in (A) or the block met in (B). The resulting set $\mathcal S$ is connected and has $l\in[k,2k]$ blocks, of which at least $\xi k\ge\xi l/2$ are defective with a witness in $\mathcal S$. It has $r<\beta l$ maximal runs. So at least $\xi l/4$ blocks of $\mathcal S$ satisfy (A) with witness in $\mathcal S$, or at least $\xi l/4$ satisfy (B) with witness in $\mathcal S$.

*Case A.* Each of these blocks $P$ gives a failed test on $P$ alone or on a pair of consecutive blocks of $\mathcal S$ that contains $P$. The tests given by $P$ and by a block $P'$ can share a block only if $P'$ is one of the at most four blocks on the trajectory of $P$ at index distance one or two. So one can select at least $\xi l/20$ failed tests on disjoint singles or pairs. Count as in Lemma 12.1 with templates, and in addition mark the selected tests on the runs. This costs at most a factor $C^l$. Discard the selected tests that contain the designated block of a run. At most $r<\beta l$ are discarded. In the integration of a run, after its descendants, fix its designated block. The other blocks before and after it are independent stretches of ordinary walks (reversed for those before it). Every remaining test lies on one side of the designated block, and the tests use disjoint sets of increments. So the integral over the run gains a factor $\omega_u$ for each remaining test, uniformly in the designated block, and the contact with the parent is integrated afterwards as before. The bounds for the descendants are uniform in the blocks of the run. Since $\beta\le\xi/40$, the expected number of such sets with $l$ blocks is at most $2lu^{-d}C^l\omega_u^{\xi l/20-\beta l}\le2lu^{-d}(C\omega_u^{\xi/40})^l$, where $C_5\delta\le1$ was used. As $\omega_u\to0$ and $R=(\log(1/u))^2$, the sum over $l\ge c_1R$ tends to zero.

*Case B.* Choose for each of the at least $\xi l/4$ blocks one witness, a block of $\mathcal S$ that it meets and that is not a chronological neighbour. Take a uniformly random order of the runs and an independent random reading direction for each run. This orders all blocks of $\mathcal S$. Each block comes after its witness with probability $1/2$. So there are an order and directions for which at least $\xi l/8$ of the blocks come after their witnesses. Omit those that are first in their run (at most $\beta l\le\xi l/40$). From the remaining ones select in each run every other one, so that no two selected blocks are consecutive. At least $\frac12(\frac\xi8-\frac\xi{40})l=\xi l/20$ are selected. The witness of a selected block $P$ lies in an earlier run or in the same run at least two blocks before $P$.

Now count without the connectedness. The ordered run lengths with sum $l$, the directions, and the set of selected blocks can be chosen in at most $C^l$ ways. Given these, apply Lemma 11.1 with the runs labelled in the chosen order. The product measure does not change if runs are read in the other direction. Since all blocks are bounded and meet $B(x,3R\sqrt n)$, the first vertex of each run lies in $B(x,4R\sqrt n)$. The measure of the starting vertex is $\frac{u'}m$ times counting measure. So each run costs a factor at most $\frac{u'}mC(R\sqrt n)^d\le u^{-d}$ for small $u$. Read the increments in the chosen order. When a selected block $P$ is next but one, read its predecessor (in reading direction) and $P$ together, as a walk $Y$ of $2m$ steps. These pairs are disjoint. Let $F$ be the union of the ranges of all blocks read before the pair. All of these are bounded, otherwise the configuration is not counted, so $\mathrm{cap}(F)\le l(1+\xi)\kappa m$. The witness of $P$ is among them. So $Y$ hits $F$ at a time in $[m,2m]$, and by (1.4) this has conditional probability at most
$$C\,\mathrm{cap}(F)\,m^{1-d/2}\le C\,l\,m^{2-d/2}\le C_\delta\,l\,u^{(d-4)/2}.$$
Take successive conditional expectations. The expected number of configurations with $l$ blocks is at most
$$2l\,C^l\,u^{-d\beta l}\,\big(C_\delta lu^{(d-4)/2}\big)^{\xi l/20}\le2l\,\Big(C\,(C_\delta l)^{\xi/20}\,u^{\frac{\xi(d-4)}{40}-d\beta}\Big)^l .$$
(For small $u$ the bracket $C_\delta lu^{(d-4)/2}$ is less than one, since $l\le2c_2R$.) With $\beta=\xi/(80d)$ the exponent of $u$ is at least $\xi/40-\xi/80=\xi/80>0$. Since $l\le2c_2(\log(1/u))^2$, the sum over $l\ge c_1R$ tends to zero. $\square$

## 14. From edge paths to block paths

**Lemma 14.1.** Let $\pi$ be a path with at least one edge in the traversed graph, and suppose that each of its edges is labelled by a block of $\mathcal G$ that traverses it. Then there is a path $L_1,\dots,L_k$ in $\mathcal G$ without repetitions and without chords ($L_i$ and $L_j$ are not adjacent if $|i-j|\ge2$) such that $L_1$ is the label of the first edge, $L_k$ is the label of the last edge, and to every nondefective $L_i$ with $1<i<k$ there belongs a set of at least $(1-3\xi)\gamma m$ edges of $\pi$, where the sets for different $i$ are disjoint. If the conclusion is asked without the absence of chords, the path can be taken with the following property: for every $k'\le k$ the first $k'$ blocks form a path, and all nondefective $L_i$ with $1<i<k$ have such disjoint sets.

*Proof.* Consecutive edges of $\pi$ share a vertex, so consecutive labels are equal or adjacent. Let $\Lambda_1$ be the first label. Go to its last occurrence. If this is not the last edge, let $\Lambda_2$ be the next label, go to its last occurrence, and so on until the last edge is reached. The labels $\Lambda_1,\dots,\Lambda_{k_0}$ are distinct, and consecutive ones are adjacent. Let $1<i<k_0$ and let $P=\Lambda_i$ be nondefective. Just after the last occurrence of $\Lambda_{i-1}$ there is a maximal string of edges of $\pi$ with label $P$. It starts at a vertex $y\in V(\Lambda_{i-1})\cap V(P)$. The string does not reach the end of $\pi$, because $P$ is not the last label. Let $Q\neq P$ be the label after the string. It starts at a vertex $y'\in V(P)\cap V(Q)$. We have $Q\ne\Lambda_{i-1}$ since $\Lambda_{i-1}$ does not occur any more. As $P$ is nondefective, $\Lambda_{i-1}$ and $Q$ are the two chronological neighbours of $P$. By Lemma 13.1, whose statement is symmetric under reversal, the string has at least $(1-3\xi)\gamma m$ edges. Strings for different $i$ have different labels, so they are disjoint. This is the second statement. For the first, take a shortest path from $\Lambda_1$ to $\Lambda_{k_0}$ in the subgraph of $\mathcal G$ induced by $\{\Lambda_1,\dots,\Lambda_{k_0}\}$. It has no chords, and its interior blocks are among $\Lambda_2,\dots,\Lambda_{k_0-1}$, so they keep their sets. $\square$

## 15. Fast crossings of a local ball are unlikely

**Proposition 15.1.** Let $\varepsilon\in(0,1/4)$. There is $\alpha\in(0,1)$, depending on $d,\varepsilon$, such that, uniformly in $x\in\mathbb R^d$ and $u'\in[u,(1+\alpha)u]$, the following event has probability tending to zero as $u\downarrow0$: the interlacement graph at level $u'$ has a path inside $B(x,3R\sqrt n)$ whose endpoints are at distance at least $R\sqrt n$ and which has at most $(1-\varepsilon)R\sqrt n\,H_u$ edges.

*Proof.* Let $\alpha=\varepsilon/100$, $\xi=\varepsilon/100$, $\beta=\xi/(80d)$, and let $\delta\le\delta_2$ be small, to be fixed below. Recall that $\sqrt n\,H_u=\varsigma\gamma n$. Put
$$K=\Big\lfloor\Big(1-\frac\varepsilon2\Big)\frac{\varsigma R}\delta\Big\rfloor ,\qquad\theta=2\sqrt d .$$
Work on the event $\Omega_2$ that all blocks in $\mathcal G$ are bounded and that every simple path of $K$ blocks in $\mathcal G$ has fewer than $\xi K$ defective blocks. By Lemmas 11.2(c) and 13.2 its probability tends to one. Let $\pi$ be a path as in the statement, from $y_0$ to $y_1$. Each edge of $\pi$ is traversed by a block that meets the ball. Choose one such block as its label.

*Few blocks.* Take the path without repetitions $\Lambda_1,\dots,\Lambda_{k_0}$ of Lemma 14.1. If $k_0>K$, its first $K$ blocks form a simple path. At least $K-1-\xi K$ of the blocks $\Lambda_2,\dots,\Lambda_K$ are nondefective, and all of them have indices strictly between $1$ and $k_0$. So $\pi$ has at least $(K-1-\xi K)(1-3\xi)\gamma m$ edges. For small $u$ this is at least $(1-5\xi)(1-\varepsilon/2)\varsigma\gamma Rn>(1-\varepsilon)\varsigma\gamma Rn$, because $m/n\to\delta$ and $5\xi=\varepsilon/20$. This is a contradiction. So $k_0\le K$, and the chordless path $L_1,\dots,L_k$ of Lemma 14.1 has $k\le K$.

*Structure of a chordless path.* If two blocks of the path are chronological neighbours, they are adjacent in $\mathcal G$, so they are consecutive on the path. Hence the maximal runs of $\{L_1,\dots,L_k\}$ are strings of consecutive blocks of the path, each read forwards or backwards in time. Let there be $r$ strings, of lengths $j_1,\dots,j_r$. Between the last block (the *exit* block) of a string and the first block (the *entry* block) of the next one there is a contact.

*Displacement.* Choose a finite set $\mathcal N$ of unit vectors, depending on $d,\varepsilon$, such that every unit vector has inner product at least $1-\varepsilon/8$ with one of them. So for some $f\in\mathcal N$, $f\cdot(y_1-y_0)\ge(1-\varepsilon/8)R\sqrt n$. Choose common vertices of the exit and entry blocks at each contact. Going from $y_0\in V(L_1)$ through these vertices to $y_1\in V(L_k)$ we get $f\cdot(y_1-y_0)\le\sum_{i=1}^r\Delta_i$. Here, for a string with blocks $Q_1,\dots,Q_j$ in the direction of the path, $\Delta_i=D(Q_1)$ if $j=1$, and
$$\Delta_i=D(Q_1)+D(Q_j)+\sum_{g=2}^{j-1}f\cdot(\text{increment of }Q_g\text{ in reading direction})\quad\text{if }j\ge2 .$$

*First moment.* So the probability of the event in the proposition, up to $P(\Omega_2^c)$, is at most
$$\sum_{f\in\mathcal N}e^{-\theta(1-\varepsilon/8)R}\sum_{k\le K}\sum_{r,(j_i),\text{directions}}E\sum\ \exp\Big(\frac\theta{\sqrt n}\sum_i\Delta_i\Big),$$
where the inner sum is over tuples of runs with these lengths and directions, with all blocks bounded, with the first block meeting $B(x,3R\sqrt n)$, and with contacts between exit and next entry blocks. By Lemma 11.1 with $r\le K\le C_\delta R$ the inner expectation is at most twice the integral over the product measure. We integrate the last string first and go backwards. In one string the factors are as follows.

- Interior blocks. By $\cosh t\le e^{t^2/2}$ and convexity (Jensen is not needed, only $\cosh t\le1+\frac{t^2}2e^{t^2}$),
$$E_0\exp\Big(\frac\theta{\sqrt n}f\cdot S_m\Big)=\Big(\frac1d\sum_{i=1}^d\cosh\frac{\theta f_i}{\sqrt n}\Big)^m\le\Big(1+\frac{\theta^2}{2dn}e^{\theta^2/n}\Big)^m\le e^{(2+o(1))\delta},$$
since $\sum f_i^2=1$, $\theta^2/(2d)=2$ and $m\le\delta n$.
- Exit block of a string with $j\ge2$. By (1.2), $E_0e^{\theta D(P)/\sqrt n}\le1+C\sqrt\delta$, as in Lemma 11.2(a).
- Entry block of a string that is not the first one. It must hit $V(Q)$ for the bounded exit block $Q$ of the previous string. By Lemma 11.2(a) the integral of $e^{\theta D/\sqrt n}$ is at most $u'm[(1+\xi)\kappa+C\sqrt\delta+o(1)]\le\delta(1+\alpha)(1+\xi+C\sqrt\delta+o(1))$, because $um\le\delta/\kappa$.
- First block of the path. By Lemma 11.2(b) it gives at most $u^{-d}$.

If $j=1$, the entry block is also the exit block and is counted once. Given the entry block, the other blocks of a string are ordinary walks from its end in the reading direction, by reversibility, so the factors multiply. Let
$$\tau=\delta(1+\alpha)(1+\xi+C\sqrt\delta+o(1))(1+C\sqrt\delta).$$
For given $k$ and $r$ there are $\binom{k-1}{r-1}$ choices of lengths and at most $2^r$ choices of directions. So the sum over $r,(j_i)$ and directions for fixed $k$ is at most
$$2u^{-d}(1+C\sqrt\delta)e^{(2+o(1))\delta k}\sum_{r=1}^k\binom{k-1}{r-1}2^r\tau^{r-1}=4u^{-d}(1+C\sqrt\delta)e^{(2+o(1))\delta k}(1+2\tau)^{k-1}\le Cu^{-d}e^{(2\delta+2\tau+o(1)\delta)K}.$$

*Conclusion.* With $\alpha=\xi=\varepsilon/100$ we can fix $\delta$ so small that for small $u$, $2\delta+2\tau+o(1)\delta\le4\delta(1+\varepsilon/8)$. Then the exponent is at most
$$4\Big(1+\frac\varepsilon8\Big)\delta K\le4\Big(1+\frac\varepsilon8\Big)\Big(1-\frac\varepsilon2\Big)\varsigma R\le\Big(1-\frac{3\varepsilon}8\Big)\theta R ,$$
because $4\varsigma=2\sqrt d=\theta$. The total probability is at most $P(\Omega_2^c)+C|\mathcal N|Ku^{-d}\exp(-\frac\varepsilon4\theta R)$. This tends to zero because $R=(\log(1/u))^2$. All bounds are uniform in $x$ and $u'$. $\square$

## 16. Decoupling of two distant balls

**Lemma 16.1.** There are $C_6,L_0,c$ depending on $d$ such that the following holds. Let $L\ge L_0$, $x,y\in\mathbb R^d$, $D=|x-y|$, $A=B(x,3L)$, $F=B(y,3L)$, $0<b\le1$ and $D/L\ge C_6b^{-1/(d-2)}$. Let $\mathcal E_A$ and $\mathcal E_F$ be increasing events that depend only on the traversed edges with both ends in $A$ and in $F$, respectively. Then for every level $a>0$, with $\mathbb P_a$ the law of the process at level $a$,
$$\mathbb P_a(\mathcal E_A\cap\mathcal E_F)\le\mathbb P_{(1+b)a}(\mathcal E_A)\,\mathbb P_{(1+b)a}(\mathcal E_F)+2\exp(-c\,b\,a\,L^{d-2}).$$

*Proof.* Take $C_6\ge100$. Then $A$ and $F$ are disjoint. Let $e_*=e_A+e_F$ and $\Sigma=\mathrm{cap}(A)+\mathrm{cap}(F)$, so $cL^{d-2}\le\Sigma\le CL^{d-2}$ by (1.6). Let $A'=B(x,D/4)$ and $F'=B(y,D/4)$.

*The next entrance.* Let $z\notin A'\cup F'$, let $h$ be the first hitting time of $A\cup F$ and $g\in A$. We claim $P_z(h<\infty,S_h=g)\le CD^{2-d}e_A(g)$. The left side is at most the probability that the first visit to $A$ is at $g$. By reversal this is the expected number of visits to $z$ of a walk from $g$ before its first return to $A$. Before it can visit $z$ the walk must leave $B(x,D/8)$ without a return to $A$. At its exit point $z'$ it has distance at least $D/8-1\ge D/16$ from $z$, so the expected number of later visits to $z$ is at most $CD^{2-d}$ by (1.3). The probability to leave $B(x,D/8)$ before a return to $A$ is at most $2e_A(g)$, since from $z'$ the walk never hits $A$ with probability at least $1-C(L/D)^{d-2}\ge1/2$ by (1.4) and (1.6), if $C_6$ is large. This proves the claim. The same holds for $g\in F$. So with $C_7$ large and
$$p=C_7D^{2-d}\Sigma\le C(L/D)^{d-2}\le b/16$$
(for $C_6$ large) we have $P_z(h<\infty,S_h=g)\le p\,e_*(g)/\Sigma$ for all $g\in A\cup F$.

*Construction at level $a$.* The edges with both ends in $A$ or both in $F$ are traversed only after the first entrance to $A\cup F$. The trajectories that hit $A\cup F$ enter it first at $g$ in independent Poisson numbers with means $a\,e_{A\cup F}(g)$ and then follow ordinary walks. Follow each walk until it leaves $A'$ (if $g\in A$) or $F'$ (if $g\in F$). This is an *excursion*. It uses edges only in the ball where it started. From its exit point $z$ the walk either never enters $A\cup F$ again or enters it next at $g$ with the probability above, and then makes a new excursion. Realise this as follows. Let $(g_i,Y_i)$, $i\ge1$, be a sequence of independent *spare walks*, where $g_i$ has law $e_*/\Sigma$ and $Y_i$ is an ordinary walk from $g_i$. At each exit point $z$ make a request with probability $p$, otherwise stop this trajectory. At a request take the next unused spare walk and accept it with probability $P_z(h<\infty,S_h=g_i)\Sigma/(p\,e_*(g_i))\le1$. If it is rejected, stop the trajectory. If it is accepted, continue with $Y_i$ until its exit. By the Markov property this gives the correct joint law of the edges in $A$ and in $F$. The exit point is the exit point of a ball $A'$ or $F'$, and it is outside $A'\cup F'$ because $D/4+1<3D/4$.

*Comparison.* Let $\mathcal P_A$ and $\mathcal P_F$ be independent Poisson families of ordinary walks started in $A$ with intensity $a\,e_A$ and in $F$ with intensity $a\,e_F$. Since $e_{A\cup F}\le e_A$ on $A$ and $\le e_F$ on $F$, the initial walks can be obtained by independent thinning of $\mathcal P_A\cup\mathcal P_F$. Let $N_b$ be an independent Poisson number of mean $ba\Sigma$. The first $N_b$ spare walks split into two independent Poisson families with intensities $ba\,e_A$ and $ba\,e_F$. So the edges in $A$ traversed by $\mathcal P_A$ and by those of the first $N_b$ spare walks that start in $A$ have the law of the process at level $(1+b)a$ in $A$. The same holds in $F$, and the two are independent. If the total number $N_{\mathrm{req}}$ of requests is at most $N_b$, all edges in $A$ and in $F$ of the level $a$ process are contained in these two sets. As the events are increasing,
$$\mathbb P_a(\mathcal E_A\cap\mathcal E_F)\le\mathbb P_{(1+b)a}(\mathcal E_A)\mathbb P_{(1+b)a}(\mathcal E_F)+P(N_{\mathrm{req}}>N_b).$$

*Requests.* The number of requests of one initial trajectory is dominated by a variable $g$ with $P(g\ge i)=p^i$, for which $E2^g=\frac{1-p}{1-2p}\le1+2p$ since $p\le1/4$. The number of initial trajectories is Poisson with mean at most $a\Sigma$. So $E2^{N_{\mathrm{req}}}\le e^{2pa\Sigma}$ and
$$P(N_{\mathrm{req}}\ge ba\Sigma/2)\le\exp\big(2pa\Sigma-\tfrac{\log2}2ba\Sigma\big)\le\exp(-ba\Sigma/5),$$
because $2p\le b/8$. Also $P(N_b\le ba\Sigma/2)\le\exp(-cba\Sigma)$ by the Chernoff bound. With $\Sigma\ge cL^{d-2}$ the lemma follows. $\square$

## 17. From local balls to all scales

**Lemma 17.1.** Let $\varepsilon\in(0,1/4)$. For each sufficiently small $u$ there are $s_j\uparrow\infty$ such that the probability at level $u$ of the event $\mathcal E_j$, that there is a path in the interlacement graph inside $B(0,3s_j)$ with endpoints at distance at least $s_j$ and with at most $(1-\varepsilon)s_jH_u$ edges, tends to zero as $j\to\infty$.

*Proof.* Let $\varepsilon_0=\varepsilon/2$, $\zeta_j=\varepsilon2^{-j-2}$ and $\varepsilon_{j+1}=\varepsilon_j+\zeta_j$, so $\varepsilon_j<\varepsilon$ for all $j$. Let $\alpha$ be the constant of Proposition 15.1 for $\varepsilon_0$. Choose $b_0\in(0,1)$ such that $\prod_{j\ge0}(1+b_02^{-j})\le1+\alpha$, put $b_j=b_02^{-j}$ and $u_j=u\prod_{i\ge j}(1+b_i)$. Then $u\le u_j\le(1+\alpha)u$ and $u_j=(1+b_j)u_{j+1}$. Let
$$s_0=R\sqrt n,\qquad s_{j+1}=M_js_j,\qquad M_j=M_08^j,$$
with a large integer $M_0=M_0(d,\varepsilon,b_0)$. Let $\mathcal E_j(x)$ be the event that there is a path in $B(x,3s_j)$ with endpoints at distance at least $s_j$ and at most $(1-\varepsilon_j)s_jH_u$ edges. Let $p_j=\sup_{x\in\mathbb R^d}\mathbb P_{u_j}(\mathcal E_j(x))$. By Proposition 15.1 $p_0\to0$ as $u\downarrow0$.

*Two crossings.* Let $x_0,x_1,\dots$ be the vertices of a path that realises $\mathcal E_{j+1}(x)$. Let $I=\lfloor s_{j+1}/(s_j+2)\rfloor$ and let $\tau_i$ be the first index with $|x_{\tau_i}-x_0|\ge i(s_j+2)$, $0\le i\le I$. These exist, and $|x_{\tau_i}-x_0|<i(s_j+2)+1$ for all $i$. So $|x_{\tau_{i+1}}-x_{\tau_i}|\ge s_j+1$ for $i<I$, and the first index $\sigma_i>\tau_i$ with $|x_{\sigma_i}-x_{\tau_i}|\ge s_j$ is at most $\tau_{i+1}$. The $I$ subpaths from $\tau_i$ to $\sigma_i$, $0\le i<I$, use disjoint sets of steps. We have $I\ge M_j(1-2/s_j-1/M_j)\ge(1-\zeta_j/4)M_j$, for all $j$, if $M_0$ is large and $u$ is small, because $\zeta_jM_j$ and $\zeta_js_j$ grow with $j$. The number of subpaths with more than $(1-\varepsilon_j)s_jH_u$ edges is at most
$$\frac{(1-\varepsilon_{j+1})M_j}{1-\varepsilon_j}\le(1-\zeta_j)M_j .$$
So at least $\frac34\zeta_jM_j$ of them are cheap. For the first and the last cheap one the indices $i$ differ by at least $\frac34\zeta_jM_j-1$. So their starting vertices are at distance at least $(\frac34\zeta_jM_j-1)(s_j+2)-1$. Round each starting vertex to a nearest point of the grid $x+\frac{s_j}{\sqrt d}\mathbb Z^d$, at distance at most $s_j/2$. A cheap subpath stays within $s_j+1$ of its start, so it lies in the ball of radius $3s_j$ around the rounded point and realises $\mathcal E_j$ there. The two rounded points are at distance at least $\frac12\zeta_jM_js_j$ if $M_0$ is large. They belong to a set of at most $C M_j^d$ grid points in $B(x,4s_{j+1})$.

*Recursion.* For $M_0$ large, $\frac12\zeta_jM_j=\frac\varepsilon8M_04^j\ge C_6b_j^{-1/(d-2)}$ for all $j$. The events $\mathcal E_j(\cdot)$ are increasing and depend on edges inside the balls. So Lemma 16.1 with $L=s_j$, $b=b_j$, $a=u_{j+1}$ and a union bound over pairs of grid points give, with $C_8\ge1$ and $A_j=C_8M_j^{2d}$,
$$p_{j+1}\le A_j\max\big(p_j^2,\ \exp(-c\,b_ju\,s_j^{d-2})\big).$$
Let $\Theta=1+\sum_{j\ge0}2^{-j-1}\log A_j<\infty$, and $\Theta_j=\Theta-\sum_{i<j}2^{-i-1}\log A_i\ge1$. For small $u$ we have $p_0\le e^{-\Theta}$ and $c\,b_ju\,s_j^{d-2}\ge2^{j+1}\Theta$ for all $j$. The second statement holds for $j=0$ because $us_0^{d-2}=uR^{d-2}n^{(d-2)/2}\to\infty$. It passes from $j$ to $j+1$ because the left side is multiplied by $M_j^{d-2}/2\ge2$. We show $p_j\le\exp(-2^j\Theta_j)$ by induction. It holds for $j=0$. If it holds for $j$, the maximum in the recursion is at most $\exp(-2^{j+1}\Theta_j)$, and $p_{j+1}\le\exp(\log A_j-2^{j+1}\Theta_j)=\exp(-2^{j+1}\Theta_{j+1})$. So $p_j\to0$. As $\varepsilon_j<\varepsilon$ and $u\le u_j$, monotonicity gives $\mathbb P_u(\mathcal E_j)\le p_j$. $\square$

## 18. The lower bound and the end of the proof

**Proposition 18.1.** $\liminf_{u\downarrow0}\inf_{|v|=1}\rho_u(v)/H_u\ge1$.

*Proof.* Let $\varepsilon\in(0,1/4)$ and let $u$ be so small that Lemma 17.1 applies. Suppose $\rho_u(v)<(1-\varepsilon)H_u$ for some $v=z/|z|$, $z\in\mathbb Z^d\setminus\{0\}$. Choose $\lambda\in(1,2)$ with $\lambda\rho_u(v)<(1-\varepsilon)H_u$. By (0.3), $D_u([0]_u,[\lambda s_jv]_u)\le(1-\varepsilon)s_jH_u$ with probability tending to one as $j\to\infty$. The distances $|[0]_u|$ and $|[\lambda s_jv]_u-\lambda s_jv|$ are tight in $j$. So with probability tending to one $|[0]_u|\le s_j$ and $|[\lambda s_jv]_u-[0]_u|\ge s_j$. Follow a shortest path from $[0]_u$ until its distance from its start is at least $s_j$ for the first time. This part lies in $B(0,2s_j+1)\subset B(0,3s_j)$, so $\mathcal E_j$ occurs. This contradicts Lemma 17.1. So $\rho_u(v)\ge(1-\varepsilon)H_u$ for all these $v$, and by continuity for all unit vectors. Let $u\downarrow0$ and then $\varepsilon\downarrow0$. $\square$

*Proof of the Theorem.* Propositions 10.1 and 18.1 give $\sup_{|v|=1}|\rho_u(v)/H_u-1|\to0$. Multiply by $\sqrt u\,H_u=\frac\gamma2\sqrt{d/\kappa}$, which does not depend on $u$ and lies in $(0,\infty)$ by Lemmas 2.1 and 3.1. For $v=e_1$ this is the assertion on $a_d(u)$. $\square$

## 19. What is taken from earlier work

- The question, the existence of $\rho_u$ and the bounds $c_\epsilon u^{-1/2+\epsilon}\le\rho_u\le Cu^{-1/2}$ are in arXiv 2612.01051 (Open problem 1, eq. (1) and (2)) and arXiv 2112.13390 (Theorems 1 and 2). The bounds are not used here. The existence of $\rho_u$ and the connectedness of the graph are used.
- The general strategy follows Y. Shmalo, "The low-intensity time constant of four-dimensional random interlacements" (Zenodo 25394496), which proves $\sqrt u\,\rho_u(v)\to\gamma/\sqrt\kappa$ in $d=4$, where $\gamma,\kappa$ are the constants with logarithmic normalisation. From there we take the comparison with branching Brownian motion, the exploration of a planar family of sites with a residual Poisson process, the block decomposition with runs and defects, the exponential tilt, the thinning coupling for two balls, and the induction over scales. That paper makes no statement for $d\ge5$. No lemma of it is cited here as proved. All steps are proved above for $d\ge5$.
- Different here: the linear scales $n=1/(\kappa u)$ without logarithms, the positivity of $\gamma$ and $\kappa$ and the exponential capacity tail by elementary arguments, the bounds $u^{(d-4)/2}$ for returns and contacts, the full grid $\mathbb Z^2$ with a direct proof of short open paths (Section 6), the trial in discrete generations with a universal law (Sections 7 and 8), the prefix length $u^{-5/6}$, the Cauchy-Schwarz proofs of Lemmas 5.2(b) and 11.2(a), and the grid $\frac{s_j}{\sqrt d}\mathbb Z^d$ in Section 17.
- Standard facts that are used: the entrance law of random interlacements, the Mecke formula, Fekete's lemma, the inequalities of Azuma-Hoeffding, Hoeffding, Kolmogorov and Chernoff, Donsker's theorem and the Skorokhod representation.
E
grep -n ';' out/proof.md | head; wc -w out/proof.md
````

### TOOL RESULT  2026-12-31T10:08:00

````
11579 out/proof.md
````

### TOOL CALL Bash  2026-12-31T10:09:09

````
command:
cd /WORK; cat > /tmp/fix_91584.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
rep(r"By $\cosh t\le e^{t^2/2}$ and convexity (Jensen is not needed, only $\cosh t\le1+\frac{t^2}2e^{t^2}$),", r"Since $\cosh t-1=\sum_{k\ge1}t^{2k}/(2k)!\le\frac{t^2}2e^{t^2}$,")
a=t.index("**Lemma 14.1.**"); b=t.index("*Proof.* Consecutive edges of $\\pi$ share")
t=t[:a]+r"""**Lemma 14.1.** Let $\pi$ be a path with at least one edge in the traversed graph, and suppose that each of its edges is labelled by a block of $\mathcal G$ that traverses it.
(a) There is a path $\Lambda_1,\dots,\Lambda_{k_0}$ in $\mathcal G$ without repetitions, from the label of the first edge to the label of the last edge, such that to every nondefective $\Lambda_i$ with $1<i<k_0$ there belongs a set of at least $(1-3\xi)\gamma m$ steps of $\pi$, and the sets for different $i$ are disjoint.
(b) Among $\Lambda_1,\dots,\Lambda_{k_0}$ one can choose blocks $L_1=\Lambda_1,L_2,\dots,L_k=\Lambda_{k_0}$ that form a path in $\mathcal G$ without repetitions and without chords, that is, $L_i$ and $L_j$ are not adjacent if $|i-j|\ge2$.

"""+t[b:]
rep("By Lemma 13.1, whose statement is symmetric under reversal, the string has at least $(1-3\\xi)\\gamma m$ edges. Strings for different $i$ have different labels, so they are disjoint. This is the second statement. For the first, take","By Lemma 13.1, whose statement is symmetric under reversal, the string has at least $(1-3\\xi)\\gamma m$ steps. Strings for different $i$ have different labels, so they are disjoint. This is (a). For (b) take")
rep("It has no chords, and its interior blocks are among $\\Lambda_2,\\dots,\\Lambda_{k_0-1}$, so they keep their sets. $\\square$","A shortest path has no chords. $\\square$")
rep("Take the path without repetitions $\\Lambda_1,\\dots,\\Lambda_{k_0}$ of Lemma 14.1.","Take the path $\\Lambda_1,\\dots,\\Lambda_{k_0}$ of Lemma 14.1(a).")
rep("and the chordless path $L_1,\\dots,L_k$ of Lemma 14.1 has $k\\le K$","and the chordless path $L_1,\\dots,L_k$ of Lemma 14.1(b) has $k\\le K$")
rep("part (b) gives for all fixed $C_0,C_1$","part (b) gives for all fixed $C_0,C_0'$")
rep(r"N\le C_1n\}\to0","N\\le C_0'n\\}\\to0"); rep(r"(For $N\le C_1n$ enlarge the walk to $\lfloor C_1n\rfloor$ steps.)","(For $N\\le C_0'n$ enlarge the walk to $\\lfloor C_0'n\\rfloor$ steps.)")
open(p,"w").write(t)
E
python3 -I /tmp/fix_91584.py out/proof.md && grep -n ';' out/proof.md | head -3
g++ -O2 -o probe/front5 out/src/front5.cpp
seq 201 224 | xargs -P 11 -I{} ./probe/front5 0.2 12 60 {} > out/runs/front5_small.log; python3 -I out/src/summarize_front.py out/runs/front5_small.log
echo "- $(date -u +%H:%M) proof.md complete (sections 0-19), second self-check done line by line. Fixed Lemma 14.1 wording, cosh bound. Next verify.py" >> notes.md
````

### TOOL RESULT  2026-12-31T10:09:10

````
u=0.2000 W=12 X=60 samples=24 mean=1.298 se=0.016 sd=0.081
````

### TOOL CALL Write  2026-12-31T10:10:21

````
file_path:
/WORK/out/verify.py

content:
"""Checks for: lim sqrt(u) a_d(u) = (gamma_d/2) sqrt(d/kappa_d) for random interlacements, d >= 5.

The theorem rests on the written proof in proof.md. This program tests finite statements used there
(exact arithmetic or exhaustive enumeration where stated) and compares the constant with simulations.
Run: python3 -I verify.py   (from inside out/). Exit code 0 only if every claim line says PASS.
"""
import itertools
import math
import os
import random
import re
import sys
from collections import deque
from fractions import Fraction as Fr

import numpy as np
from scipy.special import ive

HERE = os.path.dirname(os.path.abspath(__file__))
FAILED = []


def report(k, ok, text):
    print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text), flush=True)
    if not ok:
        FAILED.append(k)


def control(name, wrong_passes):
    print("  negative control (%s): %s" % (name, "NOT REJECTED" if wrong_passes else "rejected as it must be"))
    return not wrong_passes


# ---------------------------------------------------------------- claim 1: exponents and constants of the proof
def exponents_ok(d, runs_divisor=80):
    """Exact inequalities between exponents and constants used in proof.md, for one dimension d."""
    ok = True
    # Section 0: with x = theta^2, speed(theta) = theta/(2d) + 2/theta. At x = 4d both terms are equal,
    # so by the inequality of means the minimum squared is 4*(1/(2d))*2 = 4/d.
    x = Fr(4 * d)
    ok &= x / (4 * d * d) == Fr(4) / x and 4 * Fr(1, 2 * d) * 2 == Fr(4, d)
    ok &= x / (2 * d) == 2                                  # Section 15: tilt exponent per unit time
    # Lemma 5.2: prefix u^(-5/6)
    ok &= Fr(2, d - 2) < Fr(5, 6) < 1 and Fr(5, 6) * (Fr(d, 2) - 1) - 1 >= Fr(1, 4)
    ok &= Fr(11, 12) - Fr(5, 6) == Fr(1, 12) and Fr(11, 24) < Fr(1, 2)
    # Lemma 9.1: sum over Z^2 of |z|^(2-d) converges, and the prefactor is a positive power of u
    ok &= d - 2 > 2 and Fr(d - 2, 2) - 1 == Fr(d - 4, 2) and Fr(d - 4, 2) > 0
    # Lemma 13.2, case B, with xi = 1: gain (d-4)/40 against d*beta
    beta = Fr(1, runs_divisor * d)
    ok &= beta <= Fr(1, 40) and Fr(1, 2) * (Fr(1, 8) - Fr(1, 40)) == Fr(1, 20)
    ok &= Fr(d - 4, 2) * Fr(1, 20) - d * beta >= Fr(1, 80)
    # Proposition 15.1 on a grid of eps
    for i in range(1, 25):
        e = Fr(i, 100)
        xi = e / 100
        ok &= (1 - 5 * xi) * (1 - e / 2) > 1 - e
        ok &= (1 + e / 8) * (1 - e / 2) <= 1 - 3 * e / 8 and (1 - e / 8) - (1 - 3 * e / 8) == e / 4
        ok &= 2 + 2 * (1 + xi) * (1 + xi) < 4 * (1 + e / 8)
        # Lemma 17.1: eps_j stays below eps
        ej = e / 2
        for j in range(40):
            ej += e * Fr(1, 2 ** (j + 2))
            ok &= ej < e
    # Lemma 16.1: 2p <= b/8 and log(2)/2 - 1/8 >= 1/5, with 0.69 < log 2
    ok &= Fr(69, 200) - Fr(1, 8) >= Fr(1, 5)
    # Lemma 17.1: growth of the error exponent, factor M^(d-2)/2 >= 2 for M >= 8
    ok &= Fr(8 ** (d - 2), 2) >= 2
    return ok


def covering_ok(d, spacing_squared):
    """Is the covering radius of spacing*Z^d at most 1/2? (unit s_j = 1, exact)"""
    return d * spacing_squared / 4 <= Fr(1, 4)


def branching_ok(d, c_ratio):
    """Find delta, t0 in Lemma 7.1 for c_* = c_ratio * 2/sqrt(d) with first moment at least 2 (explicit bound)."""
    cs = c_ratio * 2 / math.sqrt(d)
    logball = (d / 2) * math.log(math.pi) - math.lgamma(d / 2 + 1)
    for k in range(4, 14):
        delta = 2.0 ** -k
        g = 1
        while g * delta < 1e6:
            t0 = g * delta
            low = (math.log(0.5) + g * math.log1p(2 * delta) + logball + (d / 2) * math.log(d / (2 * math.pi * t0))
                   - d * (cs * t0 + 2) ** 2 / (2 * (1 - 4 * delta) * t0))
            if low >= math.log(2) + 1e-6:
                return True
            g *= 2
    return False


def claim1():
    ok = all(exponents_ok(d) for d in range(5, 61))
    ok &= all(covering_ok(d, Fr(1, d)) for d in range(5, 61))
    ok &= all(branching_ok(d, r) for d in (5, 6, 7, 10, 20) for r in (0.5, 0.9, 0.97))
    c = control("dimension 4 in the exponent inequalities", exponents_ok(4))
    c &= control("too many runs, beta = xi/(20 d) in dimension 5", exponents_ok(5, 20))
    c &= control("grid s_j Z^d instead of (s_j/sqrt d) Z^d in dimension 5", covering_ok(5, Fr(1)))
    c &= control("speed above 2/sqrt d", branching_ok(5, 1.03))
    report(1, ok and c, "limit theorem for every d>=5: the theorem is proved in proof.md. Tested here: the exponent and "
           "constant inequalities of the proof (exact, d=5..60) and the first moment in Lemma 7.1 at up to 0.97 of the speed")


# ---------------------------------------------------------------- claim 2: the constants gamma and kappa
def alpha_exact(d, k):
    """E[graph distance between the ends of a k-step walk in its own trace], exact, using lattice symmetry."""
    total = Fr(0)

    def dist(path):
        adj = {}
        for a, b in zip(path, path[1:]):
            adj.setdefault(a, set()).add(b)
            adj.setdefault(b, set()).add(a)
        seen, q = {path[0]: 0}, deque([path[0]])
        while q:
            a = q.popleft()
            if a == path[-1]:
                return seen[a]
            for b in adj[a]:
                if b not in seen:
                    seen[b] = seen[a] + 1
                    q.append(b)

    def rec(path, used, weight):
        nonlocal total
        if len(path) == k + 1:
            total += weight * dist(path)
            return
        a = path[-1]
        for i in range(used):
            for s in (1, -1):
                b = a[:i] + (a[i] + s,) + a[i + 1:]
                rec(path + [b], used, weight * Fr(1, 2 * d))
        if used < d:                                        # a new axis: 2(d-used) equivalent steps
            b = a[:used] + (a[used] + 1,) + a[used + 1:]
            rec(path + [b], used + 1, weight * Fr(2 * (d - used), 2 * d))

    rec([(0,) * d], 0, Fr(1))
    return total


class Green:
    """Lattice Green function by the integral of products of scaled Bessel functions."""

    def __init__(self, d):
        self.d, self.tab = d, {}
        x, w = np.polynomial.legendre.leggauss(24)
        edges = np.concatenate([np.linspace(0, 10, 11), np.geomspace(10, 1e5, 60)[1:]])
        self.t = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(edges, edges[1:])])
        self.w = np.concatenate([(b - a) / 2 * w for a, b in zip(edges, edges[1:])])
        self.tail = 2 * (d / (2 * math.pi)) ** (d / 2) * 1e5 ** (1 - d / 2) / (d - 2)
        self.b = {}

    def bes(self, k):
        if k not in self.b:
            self.b[k] = ive(k, self.t / self.d)
        return self.b[k]

    def __call__(self, x):
        key = tuple(sorted(abs(int(v)) for v in x))
        if key not in self.tab:
            f = self.w.copy()
            for k in key:
                f = f * self.bes(k)
            self.tab[key] = float(f.sum()) + self.tail
        return self.tab[key]

    def cap(self, pts):
        m = len(pts)
        a = np.empty((m, m))
        p = np.array(pts)
        for i in range(m):
            for j, df in enumerate(p[: i + 1] - p[i]):
                a[i, j] = a[j, i] = self(df)
        return float(np.linalg.solve(a, np.ones(m)).sum())


def walk(rng, d, n):
    st = np.zeros((n, d), dtype=int)
    st[np.arange(n), rng.integers(0, d, n)] = 2 * rng.integers(0, 2, n) - 1
    return [tuple(v) for v in np.vstack([np.zeros((1, d), int), np.cumsum(st, 0)])]


def trace_distance(path, i, j):
    adj = {}
    for a, b in zip(path, path[1:]):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    seen, q = {path[i]: 0}, deque([path[i]])
    while q:
        a = q.popleft()
        if a == path[j]:
            return seen[a]
        for b in adj[a]:
            if b not in seen:
                seen[b] = seen[a] + 1
                q.append(b)


def claim2():
    ok = True
    rng = np.random.default_rng(5)
    g5 = Green(5)
    ok &= abs(g5((0,) * 5) - 1.156308) < 2e-5               # equals 1/(1 - return probability 0.135178) in d=5
    est = {}
    for d in (5, 6, 7):
        al = [alpha_exact(d, k) for k in range(1, 7)]
        ok &= al[0] == 1 and all(al[i + j + 1] <= al[i] + al[j] for i in range(6) for j in range(6) if i + j + 1 < 6)
        bound = min(a / (k + 1) for k, a in enumerate(al))
        n = 6000
        # slope between two lengths removes the boundary term
        v = [(trace_distance(w, 0, n) - trace_distance(w[:1501], 0, 1500)) / (n - 1500)
             for w in (walk(rng, d, n) for _ in range(40))]
        gam = float(np.mean(v))
        ok &= 0 < gam < float(bound)
        gr = g5 if d == 5 else Green(d)
        caps = []
        for _ in range(12):
            w = walk(rng, d, 240)
            caps.append((gr.cap(sorted(set(w))) - gr.cap(sorted(set(w[:61])))) / 180)
        kap = float(np.mean(caps))
        ok &= 0 < kap < 1
        est[d] = (gam, np.std(v) / 40 ** .5, kap, np.std(caps) / 12 ** .5)
        print("  d=%d: gamma <= E d_k/k = %s = %.4f (exact, k<=6), estimates gamma=%.3f(%.3f) kappa=%.3f(%.3f), limit about %.2f"
              % (d, bound, float(bound), *est[d], gam / 2 * math.sqrt(d / kap)))
    # agreement with the larger runs of the C++ program
    big = {}
    for d in (5, 6, 7):
        last = open(os.path.join(HERE, "runs", "walk%d.log" % d)).read().strip().splitlines()[-1]
        g = re.search(r"gamma=(\S+) se=\S+ kappa=(\S+)", last)
        big[d] = (float(g[1]), float(g[2]))
        ok &= abs(big[d][0] - est[d][0]) < 0.03 and abs(big[d][1] - est[d][2]) < 0.05
    c = control("gamma_5 = 1 against the exact upper bound", 1 <= alpha_exact(5, 6) / 6)
    report(2, ok and c, "gamma_d, kappa_d in (0,1]: positivity is proved in proof.md. Tested here: exact E d_k (k<=6) is "
           "subadditive and bounds gamma_d above, and two independent programs agree on both constants for d=5,6,7")
    return big


# ---------------------------------------------------------------- claim 3: planar percolation lemma
NN = ((1, 0), (-1, 0), (0, 1), (0, -1))
KING = tuple((a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0))


def outer(c):
    x0, x1 = min(x for x, _ in c) - 2, max(x for x, _ in c) + 2
    y0, y1 = min(y for _, y in c) - 2, max(y for _, y in c) + 2
    seen, q = {(x0, y0)}, [(x0, y0)]
    while q:
        x, y = q.pop()
        for a, b in NN:
            z = (x + a, y + b)
            if x0 <= z[0] <= x1 and y0 <= z[1] <= y1 and z not in c and z not in seen:
                seen.add(z)
                q.append(z)
    return seen


def connected(s):
    s = set(s)
    q = [next(iter(s))]
    s.discard(q[0])
    while q:
        x, y = q.pop()
        for a, b in NN:
            z = (x + a, y + b)
            if z in s:
                s.discard(z)
                q.append(z)
    return not s


def boundary(c, adj):
    return {z for z in outer(c) if any((z[0] + a, z[1] + b) in c for a, b in adj)}


def animals(kmax):
    def norm(c):
        mx, my = min(x for x, _ in c), min(y for _, y in c)
        return frozenset((x - mx, y - my) for x, y in c)
    level = {frozenset([(0, 0)])}
    for k in range(1, kmax + 1):
        yield k, level
        if k < kmax:
            level = {norm(c | {(x + a, y + b)}) for c in level for x, y in c for a, b in KING if (x + a, y + b) not in c}


def detour_path(L, closed):
    """The path of Step 2 of Lemma 6.1, or None if an endpoint is enclosed. Returns (path, sum of cluster sizes)."""
    comp = {}

    def cluster(s):
        if s not in comp:
            cl, q = {s}, [s]
            while q:
                x, y = q.pop()
                for a, b in KING:
                    z = (x + a, y + b)
                    if z in closed and z not in cl:
                        cl.add(z)
                        q.append(z)
            f = frozenset(cl)
            for z in f:
                comp[z] = f
        return comp[s]

    axis = [(j, 0) for j in range(L + 1)]
    total = sum(len(cluster(z)) for z in axis if z in closed)
    for cl in {cluster(z) for z in closed}:
        out = outer(cl)
        xs = [x for x, _ in cl]
        ys = [y for _, y in cl]
        for e in (axis[0], axis[-1]):
            if e in cl or (min(xs) <= e[0] <= max(xs) and min(ys) <= e[1] <= max(ys) and e not in out):
                return None
    path, pos = [axis[0]], 0
    while pos < L:
        nxt = (pos + 1, 0)
        if nxt not in closed:
            path.append(nxt)
            pos += 1
            continue
        cl = cluster(nxt)
        out, bd = outer(cl), boundary(cl, KING)
        last = max(j for j in range(L + 1) if min(x for x, _ in cl) - 2 <= j <= max(x for x, _ in cl) + 2 and (j, 0) not in out)
        goal, start = (last + 1, 0), path[-1]
        assert start in bd and goal in bd
        prev, q = {start: None}, deque([start])
        while q and goal not in prev:
            x, y = q.popleft()
            for a, b in NN:
                z = (x + a, y + b)
                if z in bd and z not in prev:
                    prev[z] = (x, y)
                    q.append(z)
        back, z = [], goal
        while z != start:
            back.append(z)
            z = prev[z]
        path += back[::-1]
        pos = last + 1
    return path, total


def claim3():
    ok, counts, wrong = True, [], True
    for k, level in animals(7):
        counts.append(len(level))
        for c in level:
            ok &= connected(boundary(c, KING))
            if wrong and k <= 4:
                wrong = connected(boundary(c, NN))
    ok &= counts == [1, 4, 20, 110, 638, 3832, 23592]       # numbers of fixed polyplets
    rnd, L, done, short = random.Random(7), 60, 0, 0
    for q in (0.02, 0.05, 0.10):
        for _ in range(150):
            closed = {(x, y) for x in range(-25, L + 26) for y in range(-25, 26) if rnd.random() < q}
            r = detour_path(L, closed)
            if r is None:
                continue
            path, total = r
            done += 1
            ok &= not any(z in closed for z in path) and path[-1] == (L, 0)
            ok &= all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:]))
            ok &= len(path) - 1 <= L + 8 * total
            short += len(path) - 1 <= 1.25 * L and q == 0.02
    ok &= done >= 200 and short >= 100
    c = control("nearest-neighbour boundary instead of the *-boundary", wrong)
    report(3, ok and c, "short open paths (Lemma 6.1): proved in proof.md. Tested here: boundary connectivity for all %d "
           "*-connected sets of at most 7 sites, and the detour path with its length bound on %d random samples" % (sum(counts), done))


# ---------------------------------------------------------------- claim 4: avoidance sums
def claim4():
    ok, wrong = True, True
    rnd = random.Random(11)
    d = 5
    steps = [tuple(s if i == k else 0 for i in range(d)) for k in range(d) for s in (1, -1)]
    add = lambda a, b: tuple(x + y for x, y in zip(a, b))
    for _ in range(12):
        a = {(0,) * d}
        size = rnd.randint(1, 9)
        while len(a) < size:
            a.add(add(rnd.choice(sorted(a)), rnd.choice(steps + [add(steps[0], steps[2])])))
        imax = 4
        # left side: number of (z, walk of i steps) that hit A, by propagating non-hitting walks from all z
        near = set(a)
        for _ in range(imax):
            near |= {add(x, s) for x in near for s in steps}
        # f_i(z) = number of i-step walks from z that avoid A at times 0..i, scaled by (2d)^i
        f = {z: (0 if z in a else 1) for z in near}
        aj = []
        h = {x: 1 for x in a}                               # walks from A that avoid A after time zero
        for i in range(imax + 1):
            aj.append(Fr(sum(h.values()), (2 * d) ** i))
            left = sum((2 * d) ** i - v for v in f.values())
            ok &= Fr(left, (2 * d) ** i) == sum(aj)
            wrong &= Fr(left, (2 * d) ** i) == (i + 1) * aj[0]
            nh = {}
            for x, v in h.items():
                for s in steps:
                    y = add(x, s)
                    if y not in a:
                        nh[y] = nh.get(y, 0) + v
            h = nh
            f = {z: (0 if z in a else sum(f.get(add(z, s), (2 * d) ** i) for s in steps)) for z in near}
        ok &= all(x >= y for x, y in zip(aj, aj[1:]))
    c = control("no avoidance, sum of |A|", wrong)
    report(4, ok and c, "hitting mass of time blocks (Lemmas 5.1 and 11.2): proved in proof.md. Tested here: the identity "
           "sum_z P_z(hit A by time i) = a_0+...+a_i, exact, for 12 random sets in Z^5 and i<=4")


# ---------------------------------------------------------------- claim 5: loop erasure of block paths
def claim5():
    """Lemma 14.1 on clouds of walks in Z^3 (more contacts than in d>=5, the lemma is deterministic)."""
    rnd, ok, wrong, seen, charged_blocks = np.random.default_rng(3), True, True, 0, 0
    for _ in range(60):
        m, box, nb, blocks = 12, 9, 6, []
        for t in range(9):
            w = np.array(walk(rnd, 3, m * nb)) + rnd.integers(0, box, 3)
            w = [tuple(int(v) for v in x) for x in w]
            blocks += [(t, i, w[i * m:(i + 1) * m + 1]) for i in range(nb)]
        rng = [set(b[2]) for b in blocks]
        n = len(blocks)
        meet = [[i != j and bool(rng[i] & rng[j]) for j in range(n)] for i in range(n)]
        nbr = lambda i, j: blocks[i][0] == blocks[j][0] and abs(blocks[i][1] - blocks[j][1]) == 1
        good = [all(nbr(i, j) for j in range(n) if meet[i][j]) for i in range(n)]
        adj, lab = {}, {}
        for i, b in enumerate(blocks):
            for x, y in zip(b[2], b[2][1:]):
                adj.setdefault(x, set()).add(y)
                adj.setdefault(y, set()).add(x)
                lab.setdefault(frozenset((x, y)), []).append(i)
        keys = sorted(adj)
        for _ in range(8):
            # a random path: walk with loops, then the lemma must still hold
            x = keys[rnd.integers(len(keys))]
            path = [x]
            for _ in range(int(rnd.integers(5, 260))):
                nx = sorted(adj[path[-1]])
                if len(path) > 1 and len(nx) > 1 and rnd.random() < 0.93:
                    nx = [z for z in nx if z != path[-2]]
                path.append(nx[rnd.integers(len(nx))])
            lb = [lab[frozenset(e)] for e in zip(path, path[1:])]
            lb = [c[rnd.integers(len(c))] for c in lb]
            lam, at, use = [], 0, {}
            while True:
                p = lb[at]
                end = at
                while end < len(lb) and lb[end] == p:
                    end += 1
                last = max(i for i in range(len(lb)) if lb[i] == p)
                lam.append(p)
                use[p] = (at, end)
                if last == len(lb) - 1:
                    break
                at = last + 1
            ok &= len(set(lam)) == len(lam) and all(meet[a][b] for a, b in zip(lam, lam[1:]))
            spans = []
            for i in range(1, len(lam) - 1):
                p = lam[i]
                if not good[p]:
                    continue
                a, e = use[p]
                q = lb[e]
                ok &= q != lam[i - 1] and nbr(p, q) and nbr(p, lam[i - 1])
                # the string joins the ranges of the two different chronological neighbours
                ok &= path[a] in rng[lam[i - 1]] and path[e] in rng[q]
                spans.append((a, e))
                charged_blocks += 1
            spans.sort()
            ok &= all(s[1] <= t[0] for s, t in zip(spans, spans[1:]))
            # chordless path inside the retained set
            prev, dq = {lam[0]: None}, deque([lam[0]])
            while dq:
                a = dq.popleft()
                for b in lam:
                    if meet[a][b] and b not in prev:
                        prev[b] = a
                        dq.append(b)
            ch, z = [], lam[-1]
            while z is not None:
                ch.append(z)
                z = prev[z]
            ok &= not any(meet[ch[i]][ch[j]] for i in range(len(ch)) for j in range(i + 2, len(ch)))
            runs = {}
            for pos, b in enumerate(ch):
                runs[b] = pos
            ok &= all(abs(runs[a] - runs[b]) == 1 for a in ch for b in ch if nbr(a, b))
            wrong &= len(lb) == len(set(lb))                # wrong claim: labels never repeat
            seen += 1
    ok &= charged_blocks >= 50
    c = control("labels of a path never repeat before erasure", wrong)
    report(5, ok and c, "cost along block paths (Lemma 14.1): proved in proof.md. Tested here on %d random paths in clouds of "
           "walks (%d charged blocks): erased path, disjoint strings between the two neighbours, chordless path, strings of runs"
           % (seen, charged_blocks))


# ---------------------------------------------------------------- claim 6: comparison with direct simulation
def torus_slope(rng, u, W, X):
    """Independent Python version of src/front5.cpp (one long walk on a torus, slab-to-slab distance)."""
    d, size = 5, np.array([X, W, W, W, W])
    n = int(u * X * W ** 4)
    st = np.zeros((n, d), dtype=np.int64)
    st[np.arange(n), rng.integers(0, d, n)] = 2 * rng.integers(0, 2, n) - 1
    p = np.vstack([np.zeros((1, d), np.int64), np.cumsum(st, 0)]) % size
    mul = np.array([W ** 4, W ** 3, W ** 2, W, 1])
    key = (p @ mul).tolist()
    adj = {}
    for a, b in zip(key, key[1:]):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    slab = W ** 4
    seen = {k: 0 for k in adj if k < slab}
    q, first = deque(seen), {}
    while q:
        a = q.popleft()
        x = a // slab
        x = min(x, X - x)
        first.setdefault(x, seen[a])
        for b in adj[a]:
            if b not in seen:
                seen[b] = seen[a] + 1
                q.append(b)
    lo, hi = X // 8, X // 2 - 2
    return (first[hi] - first[lo]) / (hi - lo) * math.sqrt(u)


def read_front(name):
    data = {}
    for line in open(os.path.join(HERE, "runs", name)):
        g = re.match(r"u=(\S+) .*slope\*sqrt\(u\)=(\S+)", line)
        if g:
            data.setdefault(float(g[1]), []).append(float(g[2]))
    return data


def claim6(big):
    gam, kap = big[5]
    pred = gam / 2 * math.sqrt(5 / kap)
    data = read_front("front5.log")
    us = sorted(data, reverse=True)
    mean = [float(np.mean(data[u])) for u in us]
    se = [float(np.std(data[u], ddof=1)) / len(data[u]) ** .5 for u in us]
    for u, a, b in zip(us, mean, se):
        print("  d=5 u=%.4f: slope*sqrt(u) = %.3f (standard error %.3f, %d samples), predicted limit %.3f" % (u, a, b, len(data[u]), pred))

    def consistent(limit):
        dev = [abs(a / limit - 1) for a in mean]
        return all(x > y for x, y in zip(dev, dev[1:])) and dev[-1] < 0.05

    ok = consistent(pred) and us == [0.1, 0.05, 0.025, 0.0125]
    rng = np.random.default_rng(17)
    mine = [torus_slope(rng, 0.2, 12, 60) for _ in range(12)]
    ref = read_front("front5_small.log")[0.2]
    s = math.sqrt(np.var(mine, ddof=1) / len(mine) + np.var(ref, ddof=1) / len(ref))
    ok &= abs(np.mean(mine) - np.mean(ref)) < 4 * s
    print("  second program at u=0.2 on a small torus: %.3f against %.3f (combined error %.3f)" % (np.mean(mine), np.mean(ref), s))
    c = control("constant with the speed of one arm without the doubling, gamma sqrt(d/(2 kappa))", consistent(pred * math.sqrt(2)))
    c &= control("limit zero, tested as half of the predicted value", consistent(pred / 2))
    report(6, ok and c, "numerical illustration only, not part of the proof: simulated slopes in d=5 decrease with u towards the "
           "predicted value %.2f and are within 5 percent of it at u=0.0125" % pred)


if __name__ == "__main__":
    claim1()
    constants = claim2()
    claim3()
    claim4()
    claim5()
    claim6(constants)
    print("ALL CLAIMS PASS" if not FAILED else "FAILED: %s" % FAILED)
    sys.exit(1 if FAILED else 0)

````

### TOOL RESULT  2026-12-31T10:10:21

````
File created successfully at: /WORK/out/verify.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-31T10:10:22

````
command:
cd /WORK/out; export OMP_NUM_THREADS=1; time timeout 400 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -45 check_output.txt | cut -c1-330
````

### TOOL RESULT  2026-12-31T10:10:36

````
real	0m13.534s
user	0m13.070s
sys	0m0.458s
exit 0
  negative control (dimension 4 in the exponent inequalities): rejected as it must be
  negative control (too many runs, beta = xi/(20 d) in dimension 5): rejected as it must be
  negative control (grid s_j Z^d instead of (s_j/sqrt d) Z^d in dimension 5): rejected as it must be
  negative control (speed above 2/sqrt d): rejected as it must be
CLAIM 1: PASS  limit theorem for every d>=5: the theorem is proved in proof.md. Tested here: the exponent and constant inequalities of the proof (exact, d=5..60) and the first moment in Lemma 7.1 at up to 0.97 of the speed
  d=5: gamma <= E d_k/k = 40981/50000 = 0.8196 (exact, k<=6), estimates gamma=0.654(0.007) kappa=0.449(0.007), limit about 1.09
  d=6: gamma <= E d_k/k = 317665/373248 = 0.8511 (exact, k<=6), estimates gamma=0.765(0.003) kappa=0.590(0.005), limit about 1.22
  d=7: gamma <= E d_k/k = 234853/268912 = 0.8733 (exact, k<=6), estimates gamma=0.817(0.002) kappa=0.666(0.005), limit about 1.32
  negative control (gamma_5 = 1 against the exact upper bound): rejected as it must be
CLAIM 2: PASS  gamma_d, kappa_d in (0,1]: positivity is proved in proof.md. Tested here: exact E d_k (k<=6) is subadditive and bounds gamma_d above, and two independent programs agree on both constants for d=5,6,7
  negative control (nearest-neighbour boundary instead of the *-boundary): rejected as it must be
CLAIM 3: PASS  short open paths (Lemma 6.1): proved in proof.md. Tested here: boundary connectivity for all 28197 *-connected sets of at most 7 sites, and the detour path with its length bound on 396 random samples
  negative control (no avoidance, sum of |A|): rejected as it must be
CLAIM 4: PASS  hitting mass of time blocks (Lemmas 5.1 and 11.2): proved in proof.md. Tested here: the identity sum_z P_z(hit A by time i) = a_0+...+a_i, exact, for 12 random sets in Z^5 and i<=4
  negative control (labels of a path never repeat before erasure): rejected as it must be
CLAIM 5: PASS  cost along block paths (Lemma 14.1): proved in proof.md. Tested here on 480 random paths in clouds of walks (255 charged blocks): erased path, disjoint strings between the two neighbours, chordless path, strings of runs
  d=5 u=0.1000: slope*sqrt(u) = 1.248 (standard error 0.010, 24 samples), predicted limit 1.127
  d=5 u=0.0500: slope*sqrt(u) = 1.202 (standard error 0.010, 24 samples), predicted limit 1.127
  d=5 u=0.0250: slope*sqrt(u) = 1.185 (standard error 0.012, 24 samples), predicted limit 1.127
  d=5 u=0.0125: slope*sqrt(u) = 1.155 (standard error 0.015, 24 samples), predicted limit 1.127
  second program at u=0.2 on a small torus: 1.271 against 1.298 (combined error 0.026)
  negative control (constant with the speed of one arm without the doubling, gamma sqrt(d/(2 kappa))): rejected as it must be
  negative control (limit zero, tested as half of the predicted value): rejected as it must be
CLAIM 6: PASS  numerical illustration only, not part of the proof: simulated slopes in d=5 decrease with u towards the predicted value 1.13 and are within 5 percent of it at u=0.0125
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-31T10:10:47

The checker passes in 14 seconds: all six claims hold and every negative control is rejected. Now I am repeating the prior-work search before writing the deliverables.

### TOOL CALL Bash  2026-12-31T10:10:52

````
command:
cd /WORK; date -u; T=/TOOLS
(python3 -I $T/list_issues.py PC-91584 | head -8; python3 -I $T/list_issues.py --comments 15759 PC-91584 2>&1 | tail -5 | cut -c1-300) &
(timeout 100 python3 -I $T/list_citing.py 2612.01051 --grep interlacement,chemical,distance 2>&1 | head -25 | cut -c1-250) > /tmp/c1.txt &
(timeout 100 python3 -I $T/list_citing.py 2112.13390 --grep interlacement,chemical,distance 2>&1 | head -25 | cut -c1-250) > /tmp/c2.txt &
mkdir -p dl/final
UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -m 60 -A "$UA" "https://zenodo.org/api/records?q=%22random+interlacements%22&size=25&sort=mostrecent" -o dl/final/z1.json &
curl -s -m 60 -A "$UA" "https://zenodo.org/api/records?q=interlacements+%22time+constant%22&size=25&sort=mostrecent" -o dl/final/z2.json &
curl -s -m 60 -A "$UA" "https://api.github.com/search/repositories?q=interlacements&sort=updated&per_page=20" -o dl/final/gh.json &
wait; cat /tmp/c1.txt; echo ---; cat /tmp/c2.txt
cat > /tmp/z.py <<'E'
import json,sys
for f in sys.argv[1:3]:
    d=json.load(open(f)); print(f[-7:],d["hits"]["total"])
    for h in d["hits"]["hits"]: print(" ",h["id"],h["created"][:10],h["metadata"]["title"][:120])
d=json.load(open(sys.argv[3])); print(d.get("total_count"))
for r in d.get("items",[]): print(" ",r["full_name"],r["updated_at"][:10],(r["description"] or "")[:100])
E
python3 -I /tmp/z.py dl/final/z1.json dl/final/z2.json dl/final/gh.json | head -60
````

### TOOL CALL WebSearch  2026-12-31T10:10:53

````
query:
random interlacements low intensity time constant sharp asymptotics dimension five and higher chemical distance u^{1/2} limit branching Brownian motion

mode:
extended
````

### TOOL CALL WebSearch  2026-12-31T10:10:54

````
query:
doctoral thesis random interlacements chemical distance low intensity regime time constant asymptotics d >= 5

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T10:10:55

````
query:
github.io OR Zenodo "interlacements" "time constant" "low intensity" capacity of the range chemical speed random walk trace d≥5 preprint

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T10:10:55

````
query:
first passage distance dilute Poisson soup of random walk trajectories time constant converges branching random walk speed general theorem

mode:
standard
````

### TOOL RESULT  2026-12-31T10:11:48

````
Thu Dec 31 10:10:52 UTC 2026
0 issue(s) name PC-91584

Schuture, 2026-12-31T07:53:28Z
  Thank you for proposing this problem. It has been accepted as PC-91584 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #15759
[1]   Done                    ( python3 -I $T/list_issues.py PC-91584 | head -8; python3 -I $T/list_issues.py --comments 15759 PC-91584 2>&1 | tail -5 | cut -c1-300 )
[4]   Done                    curl -s -m 60 -A "$UA" "https://zenodo.org/api/records?q=%22random+interlacements%22&size=25&sort=mostrecent" -o dl/final/z1.json
[6]+  Done                    curl -s -m 60 -A "$UA" "https://api.github.com/search/repositories?q=interlacements&sort=updated&per_page=20" -o dl/final/gh.json
[2]   Done                    ( timeout 100 python3 -I $T/list_citing.py 2612.01051 --grep interlacement,chemical,distance 2>&1 | head -25 | cut -c1-250 ) > /tmp/c1.txt
[3]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 2112.13390 --grep interlacement,chemical,distance 2>&1 | head -25 | cut -c1-250 ) > /tmp/c2.txt
[5]+  Done                    curl -s -m 60 -A "$UA" "https://zenodo.org/api/records?q=interlacements+%22time+constant%22&size=25&sort=mostrecent" -o dl/final/z2.json
== public issues that name 2612.01051: 0
== papers that cite 2612.01051: FAILED, use a web search for the title instead
---
== public issues that name 2112.13390: 0
== papers that cite 2112.13390: 7, 4 with interlacement/chemical/distance
  2026  The low-intensity time constant of four-dimensional random interlacements  10.5281/zenodo.25394495
  2026  Chemical distance under thinning of random interlacements  10.5281/zenodo.25420145
  2023-09-07  First Passage Percolation, Local Uniqueness for Interlacements and Capacity of Random Walk  2309.03880
  2022-08-09  Behavior of the distance exponent for 1 |x−y|2d long-range percolation  2208.04793
z1.json 2
  25420146 2026-12-19 Chemical distance under thinning of random interlacements
  25394496 2026-12-18 The low-intensity time constant of four-dimensional random interlacements
z2.json 566
  25729271 2026-12-28 ElectroMetric: RC Circuit Transient Simulation and Automated Python Analysis
  25723292 2026-12-28 A one-step characterization of critical Ising dynamics from layer prediction
  25618591 2026-12-25 Differentiability of the first passage percolation time constant at the coordinate directions
  25605117 2026-12-24 Biological ageing determined by statistical constraints: a hypothesis on mortality
  25577187 2026-12-23 Analytical Spur, Metastability, and Calibration-Energy Bounds for 112–224 Gb/s Time-Interleaved SAR and Pipelined-SAR AD
  25562487 2026-12-23 Edge Computing and Liquid AI for Telecommunications: Adaptive Continuous-Time Models for Hierarchical RAN Fabrics, Const
  25526637 2026-12-22 The price of an unknown horizon
  25491077 2026-12-21 MAGNETOMODULATION TRANSDUCERS: OPERATING PRINCIPLE AND METHODS FOR ANALYSING THEIR CHARACTERISTICS
  25449807 2026-12-20 Dataset for Quantitative Evaluation of Middle Ear Mechanical Properties by Mathematical Analysis of 226-Hz Tympanometry 
  25420146 2026-12-19 Chemical distance under thinning of random interlacements
  25397927 2026-12-18 AI Mathematics, Deterministic Hardware, and Post-Quantum Architecture on the DSM-861 Heegner–Johnson Manifold J(42, 2)
  25394496 2026-12-18 The low-intensity time constant of four-dimensional random interlacements
  25315724 2026-12-17 Which Power-Cycling Period Wears a Chip Out Fastest? A sinh(2u)/(2u) = q/γ Law for the Worst-Case Thermal-Cycling Period
  25315307 2026-12-17 From Chlorophyll to Carotenoids: Capturing an Ultrafast Energy Transfer Pathway in Photosystem I
  25254689 2026-12-15 PREreview of "Electrical Properties of Human Tissues and Cells: From Membrane Potential to Systemic Electrophysiology"
  25195320 2026-12-14 MCMITO: Near-infrared spectroscopy analysis of skeletal-muscle mitochondrial oxidative capacity
  25187731 2026-12-14 How Long Must DRAM Be Profiled to Catch Variable-Ret
[... 3896 more characters cut ...]
````

### TOOL RESULT  2026-12-31T10:11:52

````
Web search results for query: "github.io OR Zenodo "interlacements" "time constant" "low intensity" capacity of the range chemical speed random walk trace d≥5 preprint"

Links: [{"title":"Mathematics > Probability","url":"https://arxiv.org/abs/2112.13390v2"},{"title":"close this message","url":"https://www.arxiv.org/abs/2112.13390"},{"title":"s00220 023 04634 8","url":"https://link.springer.com/article/10.1007/s00220-023-04634-8"},{"title":"The chemical distance in random interlacements in the low-intensity regime","url":"https://secure.math.ubc.ca/Links/ProbSeminar/seminar2022/Hernandez-Torres.html"},{"title":"The chemical distance in random interlacements in the low-intensity regime","url":"https://arxiv.org/pdf/2112.13390"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s00220-024-05195-0"},{"title":"Rotational invariance of chemical distance in low-intensity random interlacements","url":"https://arxiv.org/pdf/2612.01051"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/download/pdf_1/euclid.ejp/1465062351"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1610.02979"},{"title":"On the internal distance in the interlacement set","url":"https://ar5iv.labs.arxiv.org/html/1111.3979"}]

The search turned up the main paper on this topic: Hernandez-Torres, Procaccia and Rosenthal, "The chemical distance in random interlacements in the low-intensity regime" (arXiv:2112.13390, later published in Communications in Mathematical Physics in 2023). It studies the time constant for chemical distance in random interlacements for d ≥ 5 at low intensity. The authors prove a sharp upper bound and an almost sharp lower bound, and they conjecture that the time constant times u^(1/2) converges to the Euclidean norm as u goes to zero. In dimensions d ≥ 5, we prove a sharp upper bound and an almost sharp lower bound for the time constant as the intensity decays to zero.

I did not get any github.io or Zenodo results. I also dropped the OR and quoted-phrase operators from your query and ran a simpler version, so those sources may not have been covered.


````

### TOOL RESULT  2026-12-31T10:11:53

````
Web search results for query: "doctoral thesis random interlacements chemical distance low intensity regime time constant asymptotics d >= 5"

Links: [{"title":"close this message","url":"https://www.arxiv.org/abs/2112.13390"},{"title":"Mathematics > Probability","url":"https://arxiv.org/abs/2112.13390v2"},{"title":"The chemical distance in random interlacements in the low-intensity regime","url":"https://arxiv.org/pdf/2112.13390"},{"title":"The chemical distance in random interlacements in the low-intensity regime","url":"https://secure.math.ubc.ca/Links/ProbSeminar/seminar2022/Hernandez-Torres.html"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s00220-024-05195-0"},{"title":"The Chemical Distance in Random Interlacements in the Low-Intensity Regime","url":"https://ouci.dntb.gov.ua/works/42bonzV4"},{"title":"s00220 023 04634 8","url":"https://link.springer.com/article/10.1007/s00220-023-04634-8"},{"title":"First passage percolation, local uniqueness for interlacements and capacity of random walk","url":"https://arxiv.org/pdf/2309.03880"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/download/pdf_1/euclid.ejp/1465062351"},{"title":"Rotational invariance of chemical distance in low-intensity random interlacements","url":"https://arxiv.org/pdf/2612.01051"}]

I didn't find a doctoral thesis in these results. The closest match is a peer-reviewed paper by Hernández-Torres, Procaccia, and Rosenthal, published in Communications in Mathematical Physics in 2023.

- **Setting:** The paper studies the time constant ρ_u for the chemical distance in random interlacements on Z^d with d ≥ 5, in the low-intensity regime u ≪ 1 (arXiv:2112.13390, abstract).
- **Main results:** For d ≥ 5 it proves a sharp upper bound and an almost sharp lower bound on the time constant as the intensity goes to zero. It also gives a local lower bound on the chemical distance between the boundaries of concentric boxes. It is conjectured that the time constant times u^{1/2} converges to the Euclidean norm, as u ↓ 0.
- **Related work:** A later paper notes that the time constant associated to the chemical distance of the interlacement set is of order u^{-1/2} for all d≥5. A separate first-passage-percolation paper identifies u^{-1/(d-2)} as the typical length scale for the FPP of random interlacements in the low-intensity regime.
- **Publication:** The paper appears as Commun. Math. Phys. 400, 1697–1737 (2023), per the Springer reference list (link.springer.com/article/10.1007/s00220-023-04634-8).

If you need the thesis itself, a search on university repositories or the authors' names with "thesis" would be the next step.


````

### TOOL RESULT  2026-12-31T10:11:54

````
Web search results for query: "first passage distance dilute Poisson soup of random walk trajectories time constant converges branching random walk speed general theorem"

Links: [{"title":"Phase Transition and Fluctuation Results for First-Passage Percolation on Spread-Out Cycle Graphs","url":"https://arxiv.org/pdf/2609.00110"},{"title":"dukespace.lib.duke.edu","url":"https://dukespace.lib.duke.edu/server/api/core/bitstreams/[id]/content"},{"title":"March 15, 2024","url":"https://ar5iv.arxiv.org/html/1207.3456"},{"title":"On the time constant of high dimensional first passage percolation","url":"https://arxiv.org/pdf/1601.07898"},{"title":"S1631 073X(02)02568 2","url":"https://comptes-rendus.academie-sciences.fr/mathematique/item/10.1016/S1631-073X(02)02568-2.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2404.09064v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2402.07509"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1207.3456"},{"title":"First-order behavior of the time constant in Bernoulli first-passage percolation","url":"https://arxiv.org/pdf/2106.12266"},{"title":"Quenched large deviations for multidimensional random walk in random environment with holding times","url":"https://arxiv.org/pdf/1202.5643"}]

The search didn't turn up a source that matches your exact query, which combines a dilute Poisson soup of random walk trajectories, a time constant, and a general branching random walk speed theorem. The closest results are these:

- **Frog model and random-walk growth (Beckman, Dinan, Durrett, Huo, Junge, 2017):** The frog model was introduced by K. Ravishankar in 1996 on Zd with one particle-per-site and simple random walk paths. Its active particles wake sleeping ones on contact, which makes it a natural analogue of a random-walk soup. The same paper discusses a time constant for continuum percolation of random-walk paths (the passage time to z for the process started at x), but the snippet doesn't give a general theorem.
- **Ramírez and Sidoravicius (2002):** The system consists of only one continuous time simple symmetric random walk that branches on visiting new sites. The paper studies the asymptotic shape of the visited set and links it to first-passage percolation.
- **Blanchet, Cai, Mohanty, Zhang (arXiv 2404.09064, 2026 version):** They study the first passage times of discrete-time branching random walks in Rd, which is the closest match to the branching-random-walk speed part of your query.
- **Cyclic-graph first-passage percolation (arXiv 2609.00110):** this paper identifies a time constant via a spatial CMJ branching random walk, whose front speed sets the constant. That is the same mechanism you describe, though it's a different model.
- **Classical background:** Van den Berg and Kesten (1993) studied inequalities for the time constant in first-passage percolation, and Auffinger, Damron, and Hanson's survey "50 years of first passage percolation" is a standard reference. Both appear in the reference lists returned, but I didn't retrieve their content.

A follow-up search on "random interlacements" or "Poisson soup" with "time constant" would more likely find the exact theorem you want.


````

### TOOL RESULT  2026-12-31T10:11:55

````
Web search results for query: "random interlacements low intensity time constant sharp asymptotics dimension five and higher chemical distance u^{1/2} limit branching Brownian motion"

Links: [{"title":"The low-intensity time constant of four-dimensional random interlacements","url":"https://zenodo.org/records/25394496"},{"title":"An Introduction to Random Interlacements","url":"https://www.researchgate.net/publication/265765895_An_Introduction_to_Random_Interlacements"},{"title":"LA Probability Forum - www.caltech.edu","url":"https://www.caltech.edu/campus-life-events/calendar/la-probability-forum-2"},{"title":"arXiv:2112.13390v2 [math.PR] 31 Dec 2022 THE CHEMICAL DISTANCE IN RANDOM","url":"https://arxiv.org/pdf/2112.13390"},{"title":"Eviatar B. Procaccia, Sarai Hernandez-Torres: The chemical distance in random interlacements in the low-intensity regime","url":"https://percolation.ethz.ch/zoom-talks-2022/eviatar-b-procaccia-sarai-hernandez-torres-the-chemical-distance-in-random-interlacements-in-the-low-intensity-regime/"},{"title":"Rotational invariance of chemical distance in low-intensity random interlacements","url":"https://arxiv.org/pdf/2612.01051"},{"title":"FIRST PASSAGE PERCOLATION, LOCAL UNIQUENESS FOR INTERLACEMENTS AND CAPACITY OF","url":"https://arxiv.org/pdf/2309.03880"},{"title":"Chemical distance under thinning of random interlacements","url":"https://zenodo.org/records/25420146"},{"title":"s00220 023 04634 8","url":"https://link.springer.com/article/10.1007/s00220-023-04634-8"}]

I ran one search. The sharp u^{1/2} limit for d ≥ 5 appears to be conjectured rather than proven, though the bounds are known.

- **Conjecture (d ≥ 5):** It is conjectured that u^{1/2} times the time constant converges to the Euclidean norm as u goes to 0 (For dimension d ≥ 5, it is conjectured that u^{1/2}ρ_u converges to the Euclidean norm as u ↓ 0.).
- **Proven bounds:** The Hernández-Torres, Procaccia and Rosenthal work establishes a sharp upper bound (of order u^{-1/2}) and an almost sharp lower bound (of order u^{-1/2 + ε}) for the time constant as the intensity decays to zero. The arXiv preprint is 2112.13390 and is cited as a Springer journal article.
- **Four-dimensional case with branching Brownian motion:** A Zenodo record, which I could not verify as peer-reviewed, reports that for ℤ⁴ the time constant in every unit direction is asymptotic to (γ/√κ) u^(−1/2), uniformly in direction. It also describes a local limit of rescaled chemical balls as a tree of branching Brownian motion with two initial particles and ternary branching at rate one. This concerns d = 4, not d ≥ 5, so it does not match the dimension range in your query.
- **Related recent result:** A separate Zenodo record reports that for dimensions at least five the chemical distance norm is locally Lipschitz in the intensity, uniformly in direction.

I did not find a source proving the sharp u^{1/2} limit for d ≥ 5, and I did not reach full text for the four-dimensional or Lipschitz preprints. The 2026 arXiv paper 2612.01051, on rotational invariance of chemical distance in low-intensity random interlacements, also appeared, but its content was not retrieved.


````

### TOOL CALL Bash  2026-12-31T10:12:04

````
command:
cd /WORK; grep -n -i 'conjectur' dl/prior_web/ar5iv.html.txt | cut -c1-400 | head -8; grep -n -i 'capacity\|eps_\|epsilon_d' /PAPERS/2510.14734.txt | cut -c1-260 | head -14; g++ --version | head -1; head -12 /PAPERS/2510.14734.txt | cut -c1-200; tail -4 out/log.md | cut -c1-160
````

### TOOL RESULT  2026-12-31T10:12:04

````
1:[2112.13390] The chemical distance in random interlacements in the low-intensity regime function detectColorScheme(){ var theme="light"; var current_theme = localStorage.getItem("ar5iv_theme"); if(current_theme){ if(current_theme == "dark"){ theme = "dark"; } } else if(!window.matchMedia) { return false; } else if(window.matchMedia("(prefers-color-scheme: dark)").matches) { theme = "dark"; } if 
7:We establish sharp asymptotic bounds for the critical intensity of the Finitary Random Interlacements (FRI) model in four and higher dimensions with general trajectory length distributions. Our proof reveals that the construction of near-critical FRI cluster
37:We establish sharp asymptotic bounds for the critical intensity of the Finitary Random Interlacements (FRI) model in four and higher dimensions with general trajectory length distributions. Our proof reveals that the construction of near-critical FRI cluste
105:Here, $\varepsilon_{d}$ is the coefficient in the asymptotic capacity of random walks, i.e.,
109:where ${\rm cap}(A)$ for $A\subset\mathbb{Z}^{d}$ represents the capacity of the set $A$ (see Section 2 for the definition). (The existence of $\varepsilon_{d}\in(0,\infty)$ when $d\geq 5$ was proved in [ 14 ] ; while one has $\varepsilon_{4}=\frac{\pi^{2}
143:To prove the subcriticality of $\mathcal{I}^{u_{n}^{-},\rho_{n}}$, we explore the FRI cluster containing the origin layer by layer. Precisely, we call the origin the $0$-th layer; given the $i$-th layer, the $(i+1)$-th layer is given by the union of trajec
145:To verify that $\mathcal{I}^{u_{n}^{+},\rho_{n}}$ is supercritical, we construct the infinite cluster through a classic coarse-graining argument inspired by [ 17 ] , where a similar asymptotic upper bound for the critical intensity of spread-out percolatio
236:For a finite subset $A\subset\mathbb{Z}^{d}$, define its equilibrium measure by $e_{A}(x)\mathrel{\mathop{\mathchar 58\relax}}=P_{x}[\widetilde{H}_{A}=\infty]\cdot\mathbf{1}_{x\in A}$, and define the capacity of $A$ by ${\rm cap}(A)\mathrel{\mathop{\mathch
274:By [ 1 , Theorem 1.1] , [ 19 , Theorem B] and [ 2 , Theorem 1.2] (corresponding to $d\geq 6$, $d=5$ and $d=4$ respectively), we have laws of large numbers and concentration results for the capacity of random walk trace in dimension 4 and above.
300:To analyze hitting of a given set by finite paths, we consider the following quantity that formally resembles the capacity of a set.
491:Thus, it is natural to define a substitute for the usual capacity of subsets of $\mathbb{Z}^{d}$
497:which we call the $\rho$-capacity.
500:We will need control over the $\rho$-capacity. It is easy to see that for arbitrary $\rho$ and $d\geq 4$,
780:Recall the definition of the $\rho$-capacity for all $\rho\in\mathcal{M}$. It is then not hard to see that for all finite $A\subset\mathbb{Z}^{d}$,
806:As a direct consequence, the capacity of $(X_{n}^{1})_{n=0}^{N^{1}}$ stochastically dominates the capacity of $(X_{n}^{2})_{n=0}^{N^{2}}$.
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
# Asymptotics for the percolation threshold of finitary random interlacements in four and higher dimensions

arXiv:2510.14734 (fetched 2026-12-31)

## Abstract

We establish sharp asymptotic bounds for the critical intensity of the Finitary Random Interlacements (FRI) model in four and higher dimensions with general trajectory length distributions. Our proof 

Full text source: arxiv html

# Asymptotics for the percolation threshold of finitary random interlacements in four and higher dimensions

# Log
- 2026-12-31 09:42 UTC. Read the problem and the sources. No public answer for d >= 5 found. Wrote the plan: a proof with the constant (gamma/2) sqrt(d/kappa).
- 2026-12-31 09:42 UTC. Small simulations of the walk constants, block contacts and front speed in dimension five. Consistent with the predicted constant, front
- 2026-12-31 09:52 UTC. Prior-work search (papers, citing papers, public issues, theses, GitHub, Zenodo, personal pages). No public 
[... 28 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:12:14

````
command:
cd /WORK; python3 -I - <<'E'
import re
t=open('dl/prior_web/ar5iv.html.txt').read()
for m in re.finditer(r'onjectur',t): print(repr(t[max(0,m.start()-160):m.end()+230]));print()
E
cat >> notes.md <<'E'
- 10:10 verify.py passes in 14 s (6 claims, negative controls rejected). Prior-work search repeated 10:10: nothing for d>=5, no issue on PC-91584.
## Checklist before write-up (each point answered)
- Direction of bounds: verify.py has no rigorous interval numerics. Constants: G(0)=1.156308 in d=5 (= 1/(1-0.135178), test only, two-sided tolerance). alpha_k/k is an UPPER bound of gamma (Fekete infimum), used as upper. In proof.md every o(1) checked for sign: hitting mass upper bound uses upper capacity bound (1+xi), cost lower bound uses (1-3xi), um<=delta/kappa from floor (upper, needed upper). K floor: 4 delta K upper, cost uses K >= x-1, absorbed for small u.
- Printed numbers: gamma_d bounds are exact fractions. gamma, kappa, limits 1.13/1.23/1.33 are called estimates.
- What PASS means: every claim line says "proved in proof.md. Tested here: ...". Claim 6 is called illustration.
- Lemmas at ends of range: 5.1 i=0 and a small (|A|=1), a>=1/G(0). 6.1 L=1. 7.1 k=0 start of induction. 11.1 r=1 (no predecessor). 12.1 r=1. 14.1 one label (k0=1), k0=2 (no interior). 15.1 string of one block (entry=exit). 16.1 b=1. d=5 is the critical case for exponents: (d-4)/40-1/80 = 1/80 > 0, prefix exponent 1/4, all tested exactly for d=5..60.
- Model: traversed edges only, u e_A normalisation, [.]_u projection, existence of rho_u from the question. (0.3) handles real distances. Same quantity.
- Claim type: full solution, no conditional step. Existence of rho_u and connectedness are given in the question.
- Closest earlier: Zenodo 25394496 (d=4). Named in README, proof section 19, summary.json.
E
````

### TOOL RESULT  2026-12-31T10:12:14

````
'ts at low intensity $u\\ll 1$ . We prove an upper bound of order $u^{-1/2}$ and a lower bound of order $u^{-1/2+\\varepsilon}$ . The upper bound agrees with the conjectured scale in which $u^{1/2}\\rho_{u}$ converges to a constant multiple of the Euclidean norm, as $u\\to 0$ . Along the proof, we obtain a local lower bound on the chemical distance between the boundaries of two concentric boxes, whic'

'rks [ 18 , 22 , 35 , 37 , 38 , 40 , 42 ] have shown that the metric properties of $\\mathcal{I}^{u}$ are comparable to the geometry of $\\mathbb{Z}^{d}$ . It is conjectured that as $u\\to 0$ , the geometry of $~\\mathcal{I}^{u}$ converges to the Euclidean geometry. We are interested in understanding this convergence and thus investigate the graph distance as $u\\to 0$ . In [ 45 ] , Sznitman proved th'

'r $1/2$ . For $d=3$ , we expect a different power, smaller than $1/2$ , due to multiple intersections of the paths on all scales. However, we have no concrete conjecture for the exact power. Note that even for the chemical distance along a three-dimensional simple random walk, there is no explicit value for the power [ 44 ] . Remark 1.2 . The time constant $\\rho_{u}$ is the asymptotic norm of th'

'f-interacting random walks [ 11 , 13 ] . In the case of random interlacements, there are some immediate observations on the limit shape $D^{u}$ and a standing conjecture. When $u\\to\\infty$ , the range of random interlacements monotonically converges to $\\mathbb{Z}^{d}$ . Therefore it is easy to verify that $D^{u}$ converges to the closed $\\ell^{1}$ -ball in the Hausdorff metric for compact subse'

'ents behaves as the graph distance of $\\mathbb{Z}^{d}$ , and hence in the scaling limit, as $|\\cdot|_{1}$ on $\\mathbb{R}^{d}$ . In the low-intensity regime, a conjecture in [ 18 ] states that $D^{u}$ (when scaled appropriately) converges to the Euclidean unit ball as $u\\to 0$ . Within this context, Theorems 1 and 2 indicate the correct scaling to obtain such convergence. It would thus be interes'

'at in the context of Bernoulli percolation, the scaling of the chemical distance in the limit $p\\downarrow p_{c}(\\mathbb{Z}^{d})$ is unknown, though a similar conjecture of convergence to the Euclidean norm holds [ 9 , 12 , 23 ] . 1.1. Proof strategy 1.1.1. Theorem 1 (upper bound) We renormalize $\\mathbb{Z}^{d}$ into boxes of size of order $u^{-1/2}$ . We show uniformly, as $u\\to 0$ , that there'
````

### TOOL CALL Bash  2026-12-31T10:12:54

````
command:
cd /WORK; python3 -I - <<'E'
from mpmath import mp,quad,besseli,exp,inf,mpf
mp.dps=25
f=lambda t:(exp(-t/5)*besseli(0,t/5))**5
print(quad(f,[0,1,5,20,100,1000,10000])+ 2*(mpf(5)/(2*mp.pi))**2.5*mpf(10000)**(-1.5)/3)
p='out/verify.py';t=open(p).read()
a='''= %s = %.4f (exact, k<=6), estimates'''
assert t.count(a)==1
t=t.replace(a,'''= %s <= %.4f (exact fraction, k<=6), estimates''')
a='''% (d, bound, float(bound), *est[d]'''
assert t.count(a)==1
t=t.replace(a,'''% (d, bound, math.ceil(bound * 10000) / 10000, *est[d]''')
open(p,'w').write(t)
E
cat > out/README.md <<'E'
# Yes: the limit exists. $\lim_{u\to0}\sqrt u\,a_d(u)=\frac{\gamma_d}{2}\sqrt{d/\kappa_d}\in(0,\infty)$ for every $d\ge5$

This answers PC-91584 for every dimension $d\ge5$. It is Open problem 1 of arXiv 2612.01051 (Section 1.2), which asks: "In particular, does $\lim_{u\downarrow 0}u^{1/2}\rho_{u}(e_{1})$ exist and belong to $(0,\infty)$?" Here $\rho_u(e_1)=a_d(u)$.

The two constants belong to one simple random walk $S$ on $\mathbb Z^d$.

- $\gamma_d=\lim E[D_N]/N$, where $D_N$ is the graph distance from $S_0$ to $S_N$ in the graph traversed by the first $N$ steps.
- $\kappa_d=\lim E[\mathrm{cap}\{S_0,\dots,S_N\}]/N$, with $\mathrm{cap}(K)=\sum_{x\in K}P_x(S_k\notin K\ \forall k\ge1)$.

Both limits exist and lie in $(0,1]$ for $d\ge5$. The convergence is uniform over all unit directions: $\sup_{|v|=1}|\sqrt u\,\rho_u(v)-\frac{\gamma_d}2\sqrt{d/\kappa_d}|\to0$.

## Why this constant

A piece of $n=1/(\kappa_du)$ steps of a trajectory meets on average one other trajectory. At each contact two new arms start. In the time unit $n$ and the space unit $\sqrt n$ this is a branching Brownian motion with covariance $tI/d$, in which one particle is replaced by three at rate one. Its speed is $2/\sqrt d$. One time unit costs $\gamma_dn$ edges. This gives $\gamma_dn/(\sqrt n\cdot2/\sqrt d)=\frac{\gamma_d}2\sqrt{d/(\kappa_du)}$. The proof shows that no strategy beats this.

## Claims

1. **Limit.** For every $d\ge5$ the limit exists and equals $\frac{\gamma_d}2\sqrt{d/\kappa_d}$, uniformly over directions. Proved in `proof.md` (Propositions 10.1 and 18.1). `verify.py` tests the exponent and constant inequalities of the proof exactly for $d=5,\dots,60$.
2. **Constants.** $\gamma_d,\kappa_d\in(0,1]$. Proved in `proof.md` (Lemmas 2.1 and 3.1). `verify.py` computes exact upper bounds such as $\gamma_5\le40981/50000$ and compares two independent estimates.
3. **Short open paths.** In planar site percolation near density one there is, with probability at least $1/2$, an open path from $(0,0)$ to $(L,0)$ with at most $(1+\eta)L$ steps. Proved in `proof.md` (Lemma 6.1). `verify.py` tests the boundary fact on all 28197 *-connected sets of at most 7 sites and the path on random samples.
4. **Hitting mass of time blocks.** Proved in `proof.md` (Lemmas 5.1 and 11.2). `verify.py` tests the identity behind it exactly on random sets in $\mathbb Z^5$.
5. **Cost along block paths.** Proved in `proof.md` (Lemma 14.1). `verify.py` tests it on random paths in clouds of walks.
6. **Numerical illustration, not part of the proof.** In $d=5$ the simulated slopes times $\sqrt u$ are 1.248, 1.202, 1.185 and 1.155 at $u=0.1,\ 0.05,\ 0.025,\ 0.0125$ (standard errors 0.010 to 0.015). The predicted limit is about 1.13. The estimated limits for $d=6$ and $d=7$ are about 1.23 and 1.33. These are estimates, not bounds.

The full theorem rests on the written proof. A PASS line of the program covers only what the line says is tested.

## How to reproduce

`python3 -I verify.py` from inside this folder. It needs numpy and scipy, runs in under one minute on one core, and exits 0 only if all claims pass. The expected output is `check_output.txt`. The simulation programs are in `src/` and their raw output is in `runs/`. For example `g++ -O2 -o front5 src/front5.cpp` and `./front5 0.0125 36 240 101` (arguments: $u$, width, length, seed).

## Closest earlier results and what is new

- Y. Shmalo, "The low-intensity time constant of four-dimensional random interlacements", Zenodo 25394496 (December 2026), proves $\sqrt u\,\rho_u(v)\to\gamma/\sqrt\kappa$ in $d=4$, with logarithmically normalised constants. It makes no statement for $d\ge5$. The general strategy here (branching comparison, exploration, time blocks, tilt, two-ball coupling, induction over scales) follows that paper. All steps are stated and proved again for $d\ge5$, several in a different way. Section 19 of `proof.md` lists what is taken over and what is different.
- arXiv 2112.13390 proves $c_\epsilon u^{-1/2+\epsilon}|x|\le\rho_u(x)\le Cu^{-1/2}|x|$ for $d\ge5$ and names the limit as the conjectured behaviour.
- arXiv 2612.01051 proves that $\rho_u(v)/\rho_u(e_1)\to1$ uniformly for $d\ge5$ and leaves the scale open.
- Zenodo 25420146 proves regularity of $\rho_u$ in $u$ for $d\ge5$. It does not give the limit.
- arXiv 2510.14734 uses the same capacity constant for the percolation threshold of finitary interlacements. It does not treat distances.

New here: the existence of the limit for every $d\ge5$, its value, the removal of the loss $u^\epsilon$ in the lower bound, and the uniform version.

## What is used and what stays open

Used without proof: the existence of $\rho_u$ and the connectedness of the graph (both given in the question), the entrance law of random interlacements, and textbook theorems listed in Section 19 of `proof.md`. No unproved assumption is used. The proof has not been refereed.

Open: a rate of convergence, closed forms or rigorous numerical enclosures of $\gamma_d$ and $\kappa_d$, and dimension three.
E
D=$(date -u '+%Y-%m-%d %H:%M'); cat >> out/log.md <<E
- 2026-12-31 09:53 to 10:05 UTC. Read the d=4 proof in full and rederived every step for d >= 5. Found that no step fails. The grid with spacing s_j in the last induction has too large covering radius for d >= 5 and was replaced by spacing s_j/sqrt(d). Several estimates became simpler (prefix length, tilted hitting mass, full planar grid).
- 2026-12-31 10:01 UTC. Simulation in d=5, 24 samples at each of four intensities. Means 1.248, 1.202, 1.185, 1.155, predicted limit 1.13.
- 2026-12-31 10:09 UTC. Full proof written and read again line by line. Clarified the loop-erasure lemma. Checker written, all claims pass, all negative controls are rejected.
- 2026-12-31 10:11 UTC. Prior-work search repeated (public issues, citing papers, Zenodo, GitHub, four web searches including theses, personal pages and a general theorem). No public result on the limit for d >= 5. The list of papers citing arXiv 2612.01051 could not be loaded this time.
- $D UTC. Deliverables written.
E
cat >> out/sources.md <<'E'
- Repeated search on 2026-12-31: Zenodo record search for "random interlacements" (two records, both listed above), GitHub repository search, and web searches. No new source on the question.
- The entrance law of random interlacements is quoted in proof.md from Sznitman, Annals of Mathematics 171 (2010), Theorem 1.1. The paper itself was not opened. The statement was read in the d=4 paper of Shmalo and agrees with the local description in the question.
E
cat > /tmp/mk.py <<'E'
import json,sys
r={
[setup field],"claim":"full solution",
"title":"Yes: sqrt(u) a_d(u) tends to (gamma_d/2) sqrt(d/kappa_d) in (0,infinity) for every d >= 5",
"open_part":"The whole question (Open problem 1 of arXiv 2612.01051): existence, finiteness and positivity of the limit of sqrt(u) a_d(u) as u tends to 0, for every fixed d >= 5.",
"builds_on":"None",
"result":"For every $d\\ge5$ the limit of $\\sqrt u a_d(u)$ as $u\\to0$ exists, lies in $(0,\\infty)$ and equals $\\frac{\\gamma_d}{2}\\sqrt{d/\\kappa_d}$. Here $\\gamma_d$ is the limit of $E[D_N]/N$, where $D_N$ is the graph distance between the ends of an $N$-step simple random walk in its own traversed graph, and $\\kappa_d$ is the limit of the mean capacity of the range of $N$ steps divided by $N$. Both constants exist and lie in $(0,1]$. The convergence is uniform over all unit directions, so $\\sqrt u\\rho_u$ converges to this multiple of the Euclidean norm. The upper bound follows a branching family of trajectories through an exploration of a planar grid of sites. The lower bound counts paths of time blocks with an exponential tilt and passes to large distances by a decoupling of distant balls. The proof uses no unproved assumption. As an illustration only, simulated values in $d=5$ decrease from 1.248 at $u=0.1$ to 1.155 at $u=0.0125$, and the predicted limit is about 1.13.",
"checker_note":"The theorem rests on the written proof in proof.md. verify.py tests the exponent inequalities exactly for d = 5 to 60, the combinatorial lemmas by exhaustive or random tests, the constants by two independent programs, and compares the limit with simulations, with negative controls.",
"sources":[
"S. Hernandez-Torres, X. Li, E. B. Procaccia, D. Shiraishi, arXiv 2612.01051, https://arxiv.org/abs/2612.01051, the question (Open problem 1), existence of the norm (eq. 1), known bounds (eq. 2), isotropy (Theorem 1.1)",
"S. Hernandez-Torres, E. B. Procaccia, R. Rosenthal, arXiv 2112.13390, read at https://ar5iv.labs.arxiv.org/html/2112.13390, upper bound and almost sharp lower bound (Theorems 1 and 2), conjectured limit",
"Y. Shmalo, The low-intensity time constant of four-dimensional random interlacements, https://zenodo.org/records/25394496, sharp constant in d = 4 and the general strategy",
"Y. Shmalo, Chemical distance under thinning of random interlacements, https://zenodo.org/records/25420146, regularity in u for d >= 5, no limit",
"arXiv 2510.14734, https://arxiv.org/abs/2510.14734, Theorem 1.4 and Corollary 1.5, the same capacity constant in a percolation threshold",
"arXiv 2309.03880, https://arxiv.org/abs/2309.03880, introduction, remark on the order of the time constant",
"arXiv 2612.30732, https://arxiv.org/abs/2612.30732, Theorems 1.4 and 1.5, threshold asymptotics in d = 3, context only"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, g++ 11.4.0",
"notes":[
"Method: comparison with a branching Brownian motion of speed 2/sqrt(d), upper bound by exploration, lower bound by a tilted first moment over block paths and induction over scales.",
"Hypotheses: d >= 5, graph of traversed edges, normalisation as in the question. Existence of the norm at fixed u and connectedness are taken from the question.",
"Closest earlier result: Shmalo, Zenodo 25394496, the case d = 4 with limit gamma/sqrt(kappa) in logarithmic normalisation. The strategy follows it. New: every d >= 5, with all steps proved again and several replaced.",
"Beyond arXiv 2112.13390 and 2612.01051: the loss u^epsilon in the lower bound is removed and the scale is identified.",
"The numbers for gamma_d, kappa_d and the limits are estimates. No rigorous enclosure is claimed.",
"Open: rate of convergence, closed forms of the constants, d = 3."],
[setup field]}
assert len(r["title"])<=110
s=json.dumps(r,indent=1,ensure_ascii=False)
assert ';' not in s and '\\\\\\\\' not in s
open(sys.argv[1],'w').write(s+"\n")
E
python3 -I /tmp/mk.py out/summary.json
cd out; (time python3 -I verify.py > check_output.txt 2>&1; echo exit $?) 2>&1 | grep -E 'real|exit'; grep CLAIM check_output.txt | cut -c1-40; tail -1 check_output.txt; grep 'gamma <=' check_output.txt | cut -c1-90
grep -n ';' README.md log.md sources.md proof.md summary.json check_output.txt | head; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|notes\.md' . | head; du -sh .; ls -R | head -40
grep -n 'authors\|Hern\|Procaccia\|Rosenthal' ../dl/prior_web/ar5iv.html.txt | cut -c1-80 | head -3
````

### TOOL RESULT  2026-12-31T10:13:08

````
1.156308124769597567285734
real	0m13.775s
exit 0
CLAIM 1: PASS  limit theorem for every d
CLAIM 2: PASS  gamma_d, kappa_d in (0,1]
CLAIM 3: PASS  short open paths (Lemma 6
CLAIM 4: PASS  hitting mass of time bloc
CLAIM 5: PASS  cost along block paths (L
CLAIM 6: PASS  numerical illustration on
ALL CLAIMS PASS
ALL CLAIMS PASS
  d=5: gamma <= E d_k/k = 40981/50000 <= 0.8197 (exact fraction, k<=6), estimates gamma=0.
  d=6: gamma <= E d_k/k = 317665/373248 <= 0.8511 (exact fraction, k<=6), estimates gamma=
  d=7: gamma <= E d_k/k = 234853/268912 <= 0.8734 (exact fraction, k<=6), estimates gamma=
180K	.
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
front5.log
front5_small.log
front5_summary.txt
walk5.log
walk6.log
walk7.log

./src:
front5.cpp
summarize_front.py
walk_constants.cpp
1:[2112.13390] The chemical distance in random interlacements in the low-intensi
````

### TOOL CALL Bash  2026-12-31T10:13:26

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91584 | head -3; echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Last public issue search: no submission on this problem. Final checker run: all claims pass." >> out/log.md; echo "- $(date -u +%H:%M) deliverables final, [setup value]." >> notes.md; python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],len(r['title']))"; ls wait.json job.done 2>&1 | head -2; tail -2 out/log.md
````

### TOOL RESULT  2026-12-31T10:13:27

````
0 issue(s) name PC-91584
[setup value] 89
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
- 2026-12-31 10:12 UTC. Deliverables written.
- 2026-12-31 10:13 UTC. Last public issue search: no submission on this problem. Final checker run: all claims pass.
````

## ASSISTANT  2026-12-31T10:13:29

Done.

## USER  2026-12-31T10:23:47

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T10:23:51

````
command:
cd /WORK; date -u; ls -la --time-sort=yes . 2>/dev/null | head -20 || ls -lat | head -20; wc notes_review.md; cat notes_review.md
````

### TOOL RESULT  2026-12-31T10:23:51

````
Thu Dec 31 10:23:51 UTC 2026
  87 1389 8862 notes_review.md
[setup line removed]
Closest earlier result: Y. Shmalo, Zenodo 25394496 (2026-12-18), Corollary cor:answer: sqrt(u) rho_u(v) -> gamma/sqrt(kappa) uniformly in d=4 only. For d>=5 the best public statement is c_eps u^{-1/2+eps} <= rho_u <= C u^{-1/2} (arXiv 2112.13390, quoted as eq. (2) of arXiv 2612.01051).
[setup line removed]

Review report for PC-91584, written 2026-12-31 10:23 UTC.

## Does it settle the whole question?

The question has one part: "For each fixed d>=5, does lim_{u->0} sqrt(u) a_d(u) exist in (0,infinity)?"
- Existence of the limit: settled. Theorem of proof.md (Propositions 10.1 and 18.1), for every d>=5.
- Value in (0,infinity): settled. The limit is (gamma_d/2) sqrt(d/kappa_d), and Lemmas 2.1 and 3.1 give gamma_d, kappa_d in (0,1].
- Nothing is narrowed. Same model (simple non-lazy walk, Poisson means u e_A(x), graph of visited vertices and traversed edges), same quantity
  a_d(u)=rho_u(e_1), every d>=5, true limit u->0 (not a subsequence, not "for large d"). The uniform version over directions is extra.
- Inputs taken as given: existence of rho_u and connectedness. Both are given in the question itself.
Claim type "full solution" is right.

## What I checked and how

1. Statement. Matches input/problem.json. Open problem 1 of arXiv 2612.01051 read in the paper cache (lines 243-249). The quote in the README is exact.

2. Proof. Read all 402 lines of proof.md. I followed every lemma and redid the arithmetic by hand. No fatal gap found. Points checked in detail:
   - Lemma 2.1 (cut indices, p_*>0 with the bound L^{2-d/2}), Lemma 2.2 (the constant is -3m', the text says -4m', harmless).
   - Lemma 3.1 (energy bound, Hoeffding tail), Lemma 4.2(b) (the identity int pi^2 dnu = 2b_N - b_2N is correct), Lemma 5.1 and 5.2
     (exponents: (5/6)(d/2-1)-1 >= 1/4 at d=5, and 11/12-5/6=1/12).
   - Lemma 6.1: the cut-space argument and the path construction are sound. Counting bound 64^k is fine.
   - Lemma 7.1: mean measure, binomial split, exponent t0(2-2 delta - d c^2/(2(1-4 delta))). Speed min(theta/(2d)+2/theta)=2/sqrt d. Correct.
   - Sections 8 to 10: cost per generation (T+s+1) gamma n with G eps' <= 1/8. The coupling error u nu(H_F cap H_K), the h+1 rule in (T2),
     the far sum C u^{(d-4)/2} sum |y|^{2-d} over Z^2 (converges for d>=5). The level argument in Lemma 9.2 is right.
   - Lemma 11.1: chi = C/(u' m^{d/2-1}) = C_delta u^{(d-4)/2}, and r^2 chi -> 0 with r = O(log^2).
   - Lemma 11.2(a): mass u' cap(F)(1+o(1)), tail exp(-t^2/(64 d delta)). Checked the factor 64.
   - Lemma 13.2 case B: the late-hit probability C l m^{2-d/2} against u^{-d beta l}, net exponent xi/80 > 0. The selection count xi l/20 is right.
   - Lemma 14.1 and Proposition 15.1: nondefective blocks have only chronological neighbours, so contact blocks are never charged. That is
     consistent, since delta is chosen after xi and the contact rate is about 2 delta per block. First moment per block is
     e^{2 delta}(1+2 tau), exponent 4(1+eps/8) delta K <= (1-3 eps/8) theta R with theta = 4 varsigma. Correct.
   - Lemma 16.1 (sprinkling by spare walks): the acceptance probability reproduces the true re-entrance law, E 2^g <= 1+2p, exponent -b a Sigma/5.
   - Lemma 17.1: I >= (1-zeta_j/4) M_j, at most (1-zeta_j) M_j expensive subpaths, grid s_j/sqrt(d) Z^d has covering radius s_j/2, recursion solved correctly.
   - Consistency: at d=4 the formula gives gamma/sqrt(kappa), which is the form of the d=4 theorem of Zenodo 25394496.
   Own small cases (ref/own.py, output in runs/own.log):
   - Exact E d_k/k for d=5, k=1..6: 1, 9/10, 131/150, 847/1000, 20831/25000, 40981/50000. For d=6 the minimum is 317665/373248. Both agree with the submission.
   - Own Monte Carlo E d_1000/1000 in d=5: 0.6651 (se 0.0036), against 0.6707 (se 0.0031) in runs/walk5.log. Agrees.
   - Lemma 5.1(a) identity sum_z P_z(hit A by time
[... 4915 more characters cut ...]
````

## ASSISTANT  2026-12-31T10:24:23

The review calls the proof sound and lists seven non-fatal points. I'll start with the sources (M5), then the kappa mismatch (M1), then the proof text (M2, M3, M4, M7).

### TOOL CALL Bash  2026-12-31T10:24:26

````
command:
cd /WORK; P=/TOOLS/read_paper.py
echo "- $(date -u +%H:%M) notes_review.md received ([setup value], 7 minor points M1-M7). Fixing all." >> notes.md
mkdir -p dl/szn
python3 -I $P 0704.2560 2>&1 | cut -c1-220 | head -40; echo ======; python3 -I $P 2602.17076 2>&1 | cut -c1-900 | head -30; echo =====; python3 -I $P 2112.13390 2>&1 | tail -3 | cut -c1-300; python3 -c "import pypdf" 2>&1; python3 -c "import fitz" 2>&1; ls dl/szn; ls -la dl/prior_web/ar5iv.html.txt
````

### TOOL RESULT  2026-12-31T10:24:29

````
cache file: /PAPERS/0704.2560.txt (2177 lines)
# Vacant Set of Random Interlacements and Percolation

arXiv:0704.2560 (fetched 2026-12-31)

## Abstract

We introduce a model of random interlacements made of a countable collection of doubly infinite paths on Z^d, d bigger or equal to 3. A non-negative parameter u measures how many trajectories enter the picture. This mode

Full text source: arxiv html

section headings:
   20: ###### Abstract
   24: ## 0 Introduction
  176: ## 1 Basic model and some first properties
  346: ###### Theorem 1.1 .
  380: ###### Proof.
  513: ###### Remark 1.2 .
  551: ###### Proposition 1.3 .
  571: ###### Proof.
  584: ###### Remark 1.4 .
  630: ###### Proposition 1.5 .
  658: ###### Proof.
  693: ###### Remark 1.6 .
  736: ## 2 A zero-one law and an exponential bound
  754: ###### Theorem 2.1 .
  768: ###### Proof.
  852: ###### Remark 2.2 .
  902: ###### Corollary 2.3 .
  917: ###### Proof.
 1057: ###### Theorem 2.4 .
 1081: ###### Proof.
 1143: ###### Remark 2.5 .
 1174: ## 3 Absence of percolation for large $u$
 1229: ###### Proposition 3.1 .
 1245: ###### Proof.
 1394: ###### Lemma 3.2 .
 1406: ###### Proof.
 1453: ###### Lemma 3.3 .
 1461: ###### Proof.
======
cache file: /PAPERS/2602.17076.txt (1602 lines)
# Graph distance and effective resistance of the four-dimensional random walk trace

arXiv:2602.17076 (fetched 2026-12-31)

## Abstract

Refining previous results, we establish a sharp asymptotic estimate on the expected graph distance between the origin and the terminal point of the trace of the first $n$ steps of the walk. A similar conclusion is drawn for the resistance metric.

Full text source: arxiv html

section headings:
   11: # Graph distance and effective resistance
   22: ###### Abstract
   26: ## 1 Introduction
   47: ###### Theorem 1.1 .
  109: ### Acknowledgments
  114: ## 2 Notation and estimates
  118: ### 2.1 Notation
  179: ### 2.2 Long range intersection
  239: ###### Proposition 2.1 .
  245: ###### Proof.
  332: ###### Corollary 2.2 .
  338: ###### Proof.
  382: ###### Proposition 2.3 .
  390: ###### Proof.
  525: ## 3 Proof of Theorem 1.1
  531: ### 3.1 Preliminary lemma
  533: ###### Lemma 3.1 .
  553: ###### Proof.
=====
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'fitz'
-rw-rw-r-- 1 user user 131850 Dec 31 09:51 dl/prior_web/ar5iv.html.txt
````

### TOOL CALL Bash  2026-12-31T10:24:29

````
command:
cd /WORK; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -L -m 50 -A "$UA" https://ar5iv.labs.arxiv.org/html/0704.2560 -o dl/szn/szn.html; ls -la dl/szn
python3 -I - <<'E'
import re,html
t=open('dl/szn/szn.html',errors='replace').read()
t=re.sub(r'<annotation[^>]*application/x-tex[^>]*>(.*?)</annotation>',r' $\1$ ',t,flags=re.S); t=re.sub(r'<annotation-xml.*?</annotation-xml>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\s+',' ',t); open('dl/szn/szn.txt','w').write(t)
print(len(t),t[:200])
for k in ['Theorem 1.1','(1.26)','uniquely defined']:
  for m in list(re.finditer(re.escape(k),t))[:3]: print(k,m.start(),t[m.start()-100:m.start()+500],'\n')
a=open('dl/prior_web/ar5iv.html.txt').read()
for m in list(re.finditer(r'Theorem [12] \(',a))[:4]: print('A',a[m.start():m.start()+600],'\n')
E
````

### TOOL CALL Bash  2026-12-31T10:24:30

````
command:
cd /WORK/out; grep -n 'def cap' -B2 -A12 verify.py; grep -n 'gr = g5' -B14 -A22 verify.py; head -24 src/walk_constants.cpp | cut -c1-260
````

### TOOL RESULT  2026-12-31T10:24:30

````
total 1268
drwxrwxr-x 2 user user    4096 Dec 31 10:24 .
drwxrwxr-x 9 user user    4096 Dec 31 10:24 ..
-rw-rw-r-- 1 user user 1289737 Dec 31 10:24 szn.html
172223  [0704.2560] 0Introduction function detectColorScheme(){ var theme="light"; var current_theme = localStorage.getItem("ar5iv_theme"); if(current_theme){ if(current_theme == "dark"){ theme = "dark"; } }
Theorem 1.1 5804 }_{K})$ the subset of W∗ $W^{*}$ of equivalence classes of trajectories entering K $K$ . We show in Theorem 1.1 that there is a unique σ $\sigma$ -finite measure ν $\nu$ on W∗ $W^{*}$ such that (0.3) 1WK∗​ν=π∗∘QK, for any finite subset K of ℤd, $\mbox{$1_{W^{*}_{K}}\nu=\pi^{*}\circ Q_{K}$, for any finite subset $K$ of ${\mathbb{Z}}^{d}$}\,,$ where QK $Q_{K}$ is the finite measure supported on WK0 $W^{0}_{K}$ such that (0.4) i)QK​(X0∈⋅)=eK​(⋅),ii)when eK​(x)>0, conditionally on X0=x, (Xn)n≥0, and (X−n)n≥0 areindependent with respective distributions Px and Px conditionedon {Xn∉K, for all n≥1}.  

Theorem 1.1 19579 e measure ν $\nu$ entering the intensity of the Poisson point process we are after. This is done in Theorem 1.1. Basic properties of the model appear in Proposition 1.3, whereas Proposition 1.5 shows (0.10), (0.11). Section 2 shows the ergodicity of the law of 𝒱u ${\cal V}^{u}$ , and the zero-one law for the probability that 𝒱u ${\cal V}^{u}$ percolates in Theorem 2.1. We also prove (0.9) in Corollary 2.3. In Theorem 2.4 we derive exponential bounds that provide further link of the present model to [2], [7]. Section 3 is devoted to the proof of (0.14) in Theorem 3.5. The main renormalization s 

Theorem 1.1 21132 in task resides in the construction of the intensity measure of this point process. This is done in Theorem 1.1. We then derive some of its properties in Proposition 1.3 as well as some of the properties of the vacant set left by the interlacement at level u $u$ , cf. (0.9), in Proposition 1.5. We first begin with some notation. We write ℕ={0,1,2,…} ${\mathbb{N}}=\{0,1,2,\dots\}$ for the set of natural numbers. Given a non-negative real number a $a$ , we write [a] $[a]$ for the integer part of a $a$ , and for real numbers b,c $b,c$ , we write b∧c $b\wedge c$ and b∨c $b\vee c$ for the respectiv 

(1.26) 6978 mathbb{Z}})^{d}$ was investigated, and from the alternative characterization of QK $Q_{K}$ given in (1.26), see also Remarks 1.2 2) and 1.6 3). Similar measures appear in [24] and [16], p. 61, following an outline in [10]. The construction we give here bypasses projective limit arguments: we instead glue together expressions for ν $\nu$ read in ”local charts”. We denote with Ω $\Omega$ the canonical space where ω $\omega$ varies, cf. (1.16), and with ℙ ${\mathbb{P}}$ the law turning ω $\omega$ into a Poisson point process with intensity ν⁡(𝑑w∗)​𝑑u $\nu(dw^{*})du$ . The law ℙ ${\mathbb{P}}$ enj 

(1.26) 36249  on 𝒯K ${\cal T}_{K}$ , and for A,B∈𝒲+ $A,B\in{\cal W}_{+}$ , τ∈𝒯K $\tau\in{\cal T}_{K}$ , one has: (1.26) QK​[(X−n)n≥0∈A,(X)0≤n≤LK=τ,(Xn+LK)n≥0∈B]=⁠ $\displaystyle Q_{K}\big[(X_{-n})_{n\geq 0}\in A,\,(X)_{0\leq n\leq L_{K}}=\tau,\,(X_{n+L_{K}})_{n\geq 0}\in B\big]=$ Pτ⁡(0)K[A]eK(τ(0))Pτ⁡(0)[Xn=τ(n), 0≤n≤Nτ]eK(τ(Nτ))Pτ⁡(Nτ)K[B]. $\displaystyle P^{K}_{\tau(0)}[A]\,e_{K}\big(\tau(0)\big)\,P_{\tau(0)}[X_{n}=\tau(n),\,0\leq n\leq N_{\tau}]\,e_{K}\big(\tau(N_{\tau})\big)\,P^{K}_{\tau(N_{\tau})}[B]\,.$ (1.27) ν is invariant under the time reversal involution on W∗, $\displaystyle\mbox{$\nu$ is invar 

(1.26) 43596 f ν $\nu$ satisfying (1.25), which is automatically σ $\sigma$ -finite. We now turn to the proof of (1.26). We consider τ⁡(n),0≤n≤N $\tau(n),0\leq n\leq N$ , some finite sequence in ℤd ${\mathbb{Z}}^{d}$ . Observe that QK​[(Xn)0≤n≤LK=τ] $Q_{K}[(X_{n})_{0\leq n\leq L_{K}}=\tau]$ vanishes unless τ $\tau$ is nearest neighbor and τ⁡(N)∈K $\tau(N)\in K$ . Moreover when this is the case it follows from the use of the Markov property at time N $N$ that: (1.38) QK[(Xn)0≤n≤LK=τ]=QK[Xn=τ(n),0≤n≤N,H~K∘θN=∞]=(1.24),(1.6)Mar
[... 1293 more characters cut ...]
````

### TOOL RESULT  2026-12-31T10:24:30

````
167-        return self.tab[key]
168-
169:    def cap(self, pts):
170-        m = len(pts)
171-        a = np.empty((m, m))
172-        p = np.array(pts)
173-        for i in range(m):
174-            for j, df in enumerate(p[: i + 1] - p[i]):
175-                a[i, j] = a[j, i] = self(df)
176-        return float(np.linalg.solve(a, np.ones(m)).sum())
177-
178-
179-def walk(rng, d, n):
180-    st = np.zeros((n, d), dtype=int)
181-    st[np.arange(n), rng.integers(0, d, n)] = 2 * rng.integers(0, 2, n) - 1
203-    rng = np.random.default_rng(5)
204-    g5 = Green(5)
205-    ok &= abs(g5((0,) * 5) - 1.156308) < 2e-5               # equals 1/(1 - return probability 0.135178) in d=5
206-    est = {}
207-    for d in (5, 6, 7):
208-        al = [alpha_exact(d, k) for k in range(1, 7)]
209-        ok &= al[0] == 1 and all(al[i + j + 1] <= al[i] + al[j] for i in range(6) for j in range(6) if i + j + 1 < 6)
210-        bound = min(a / (k + 1) for k, a in enumerate(al))
211-        n = 6000
212-        # slope between two lengths removes the boundary term
213-        v = [(trace_distance(w, 0, n) - trace_distance(w[:1501], 0, 1500)) / (n - 1500)
214-             for w in (walk(rng, d, n) for _ in range(40))]
215-        gam = float(np.mean(v))
216-        ok &= 0 < gam < float(bound)
217:        gr = g5 if d == 5 else Green(d)
218-        caps = []
219-        for _ in range(12):
220-            w = walk(rng, d, 240)
221-            caps.append((gr.cap(sorted(set(w))) - gr.cap(sorted(set(w[:61])))) / 180)
222-        kap = float(np.mean(caps))
223-        ok &= 0 < kap < 1
224-        est[d] = (gam, np.std(v) / 40 ** .5, kap, np.std(caps) / 12 ** .5)
225-        print("  d=%d: gamma <= E d_k/k = %s <= %.4f (exact fraction, k<=6), estimates gamma=%.3f(%.3f) kappa=%.3f(%.3f), limit about %.2f"
226-              % (d, bound, math.ceil(bound * 10000) / 10000, *est[d], gam / 2 * math.sqrt(d / kap)))
227-    # agreement with the larger runs of the C++ program
228-    big = {}
229-    for d in (5, 6, 7):
230-        last = open(os.path.join(HERE, "runs", "walk%d.log" % d)).read().strip().splitlines()[-1]
231-        g = re.search(r"gamma=(\S+) se=\S+ kappa=(\S+)", last)
232-        big[d] = (float(g[1]), float(g[2]))
233-        ok &= abs(big[d][0] - est[d][0]) < 0.03 and abs(big[d][1] - est[d][2]) < 0.05
234-    c = control("gamma_5 = 1 against the exact upper bound", 1 <= alpha_exact(5, 6) / 6)
235-    report(2, ok and c, "gamma_d, kappa_d in (0,1]: positivity is proved in proof.md. Tested here: exact E d_k (k<=6) is "
236-           "subadditive and bounds gamma_d above, and two independent programs agree on both constants for d=5,6,7")
237-    return big
238-
239-
// d-dim SRW: gamma (graph distance on own trace / n), capacity rate kappa, nonadjacent block contact prob
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <random>
using namespace std; typedef unsigned long long U;
int main(int c,char**v){int d=atoi(v[1]);long seed=atol(v[2]);mt19937_64 r(seed);
 int B=60/d; U off=0; vector<U> st(d); for(int i=0;i<d;i++){st[i]=1ULL<<(i*B);off+=(1ULL<<(B-1))*st[i];}
 auto step=[&](U x){U k=r()%(2*d);return k<(U)d?x+st[k]:x-st[k-d];};
 for(int n=1000;n<=64000;n*=4){int reps=n<=4000?400:(n<=16000?150:60);
  double g=0,g2=0,esc=0,con=0,dev=0;long ne=0;
  for(int q=0;q<reps;q++){vector<U>p(n+1);p[0]=off;unordered_map<U,int>id;id.reserve(2*n);vector<int>vi(n+1);
   vector<vector<int>>adj;for(int i=0;i<=n;i++){if(i)p[i]=step(p[i-1]);auto it=id.emplace(p[i],(int)id.size());vi[i]=it.first->second;if(it.second)adj.push_back({});
     if(i){adj[vi[i]].push_back(vi[i-1]);adj[vi[i-1]].push_back(vi[i]);}}
   vector<int>D(adj.size(),-1),Q{vi[0]};D[vi[0]]=0;for(size_t h=0;h<Q.size();h++)for(int y:adj[Q[h]])if(D[y]<0){D[y]=D[Q[h]]+1;Q.push_back(y);}
   double x=D[vi[n]]/(double)n;g+=x;g2+=x*x;double m=0;for(int i=0;i<=n;i++)m=max(m,fabs(D[vi[i]]-x*i)/n);dev+=m;
   // capacity rate: P(independent walk fro
[... 774 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:24:47

````
command:
cd /WORK; sed -n 330,379p /PAPERS/0704.2560.txt | cut -c1-420; echo =====; sed -n 26,62p /PAPERS/2602.17076.txt | cut -c1-600
cat > /tmp/ed1.py <<'E'
import sys
p=sys.argv[1];t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:50]);t=t.replace(a,b)
rep('''        m = len(pts)
        a = np.empty((m, m))
        p = np.array(pts)
        for i in range(m):
            for j, df in enumerate(p[: i + 1] - p[i]):
                a[i, j] = a[j, i] = self(df)
        return float(np.linalg.solve(a, np.ones(m)).sum())
''','''        """Capacity of a finite set: sum of the solution of G e = 1."""
        p = np.array(pts)
        df = np.sort(np.abs(p[:, None, :] - p[None, :, :]), axis=2)
        code = df @ (4096 ** np.arange(self.d, dtype=np.int64) if self.d <= 5 else 256 ** np.arange(self.d, dtype=np.int64))
        _, first, inv = np.unique(code.ravel(), return_index=True, return_inverse=True)
        flat = df.reshape(-1, self.d)
        a = np.array([self(flat[i]) for i in first])[inv].reshape(code.shape)
        return float(np.linalg.solve(a, np.ones(len(p))).sum())


def kappa_sample(gr, w):
    """2 (cap(W) - half the sum over the four quarters)/N. Its mean 2(b_N - 2 b_(N/4))/N has no term of order N^(-1/2)."""
    n = len(w) - 1
    k = n // 4
    quarters = sum(gr.cap(sorted(set(w[i * k:(i + 1) * k + 1]))) for i in range(4))
    return 2 * (gr.cap(sorted(set(w))) - quarters / 2) / n
''')
rep('''        for _ in range(12):
            w = walk(rng, d, 240)
            caps.append((gr.cap(sorted(set(w))) - gr.cap(sorted(set(w[:61])))) / 180)
''','''        for _ in range(16):
            w = walk(rng, d, 800)
            assert max(max(map(abs, x)) for x in w) < 128   # keeps the integer codes in Green.cap injective
            caps.append(kappa_sample(gr, w))
''')
rep("np.std(caps) / 12 ** .5)","np.std(caps, ddof=1) / 16 ** .5)")
rep("np.std(v) / 40 ** .5","np.std(v, ddof=1) / 40 ** .5")
rep(''' estimates gamma=%.3f(%.3f) kappa=%.3f(%.3f), limit about %.2f"
              % (d, bound, math.ceil(bound * 10000) / 10000, *est[d], gam / 2 * math.sqrt(d / kap)))
    # agreement with the larger runs of the C++ program
''',''' short-walk estimates gamma=%.3f(%.3f) kappa=%.3f(%.3f)"
              % (d, bound, math.ceil(bound * 10000) / 10000, *est[d]))
    # agreement with the larger runs of the C++ program (64000 steps), within 4 combined standard errors
''')
rep('''gamma=(\\S+) se=\\S+ kappa=(\\S+)", last)
        big[d] = (float(g[1]), float(g[2]))
        ok &= abs(big[d][0] - est[d][0]) < 0.03 and abs(big[d][1] - est[d][2]) < 0.05
''','''gamma=(\\S+) se=(\\S+) kappa=(\\S+) se=(\\S+)", last)
        bg, sg, bk, sk = (float(v) for v in g.groups())
        big[d] = (bg, bk)
        zg, zk = (est[d][0] - bg) / math.hypot(sg, est[d][1]), (est[d][2] - bk) / math.hypot(sk, est[d][3])
        ok &= abs(zg) < 4 and abs(zk) < 4
        print("  d=%d: long walks (runs/walk%d.log) gamma=%.3f(%.3f) kappa=%.3f(%.3f), differences %.1f and %.1f combined "
              "standard errors, predicted limit about %.2f" % (d, d, bg, sg, bk, sk, zg, zk, bg / 2 * math.sqrt(d / bk)))
''')
rep("two independent programs agree on both constants for d=5,6,7","two independent programs agree on both constants for d=5,6,7 within 4 combined standard errors")
open(p,"w").write(t)
E
python3 -I /tmp/ed1.py out/verify.py; cd out; (time python3 -I verify.py > /tmp/v.txt 2>&1; echo exit $?) 2>&1 | grep -E 'real|exit'; grep -E 'd=[567]:|CLAIM 2|ALL|Err' /tmp/v.txt
````

### TOOL RESULT  2026-12-31T10:25:11

````
We are now going to construct the $\sigma$-finite measure $\nu$ on $(W^{*},{\cal W}^{*})$ which enters the intensity of the Poisson point process we wish to define. For $K\subset\subset{\mathbb{Z}}^{d}$, we write ${\cal T}_{K}$ for the countable set of finite nearest-neighbor trajectories starting and ending in the support of $e_{K}$:

(1.22)

$\tau(0),\tau(N_{\tau})\in{\rm Supp}\,e_{K}\}$ $\begin{array}[]{ll}{\cal T}_{K}=\{\tau=\big(\tau(n)\big)_{0\leq n\leq N_{\tau}};&N_{\tau}\geq 0,\,|\tau(n+1)-\tau(n)|=1,\;\mbox{for}\;0\leq n<N_{\tau},\\[4.30554pt]
&\mbox{and $ $}\,,\end{array}$

if $x\in{\rm Supp}\,e_{K}$, we also denote with $P^{K}_{x}$ the probability on $W_{+}$ governing the walk conditioned not to hit $K$:

(1.23)

$P^{K}_{x}[\cdot]=P_{x}[\,\cdot\,|\widetilde{H}_{K}=\infty]\,.$

We are now ready to state

###### Theorem 1.1 .

For $K\subset\subset{\mathbb{Z}}^{d}$, denote with $Q_{K}$ the finite measure on $W$, supported on $W^{0}_{K}$, such that for any $A,B\in{\cal W}_{+}$, $x\in{\mathbb{Z}}^{d}$:

(1.24)

$Q_{K}\big[(X_{-n})_{n\geq 0}\in A,\,X_{0}=x,\,(X_{n})_{n\geq 0}\in B]=P_{x}^{K}[A]\,e_{K}(x)\,P_{x}[B]\,.$

There is a unique $\sigma$ -finite measure $\nu$ on $(W^{*},{\cal W}^{*})$ such that:

(1.25)

$1_{W^{*}_{K}}\,\nu=\pi^{*}\circ Q_{K},\;\mbox{for any}\;K\subset\subset{\mathbb{Z}}^{d}\,.$

Further letting $L_{K}(w)=\sup\{n\geq 0;\,X_{n}(w)\in K\},\;w\in W^{0}_{K}$ , stand for the time of the last visit to $K$ of $w$ , the law under $Q_{K}$ of $(X_{n})_{0\leq n\leq L_{K}}$ is supported on ${\cal T}_{K}$ , and for $A,B\in{\cal W}_{+}$ , $\tau\in{\cal T}_{K}$ , one has:

(1.26)

$\displaystyle Q_{K}\big[(X_{-n})_{n\geq 0}\in A,\,(X)_{0\leq n\leq L_{K}}=\tau,\,(X_{n+L_{K}})_{n\geq 0}\in B\big]=$

$\displaystyle P^{K}_{\tau(0)}[A]\,e_{K}\big(\tau(0)\big)\,P_{\tau(0)}[X_{n}=\tau(n),\,0\leq n\leq N_{\tau}]\,e_{K}\big(\tau(N_{\tau})\big)\,P^{K}_{\tau(N_{\tau})}[B]\,.$

(1.27)

$\nu$ $W^{*}$ $\displaystyle\mbox{$ $ is invariant under the time reversal involution on $ $},$

$w^{*}\rightarrow\check{w}^{*}$ $\check{w}^{*}=\pi^{*}(\check{w})$ $\pi^{*}(w)=w^{*}$ $\check{w}(n)=w(-n)$ $n\in{\mathbb{Z}}$ $\displaystyle\mbox{$ $, where $ $, with $ $ and $ $, for $ $}\,.$

(1.28)

$\nu$ is invariant under the translations on $W^{*}$:

$w^{*}\rightarrow w^{*}+x$ $x\in{\mathbb{Z}}^{d}$ $w^{*}+x=\pi^{*}(w+x)$ $\pi^{*}(w)=w^{*}$ $\displaystyle\mbox{$ $, $ $, where $ $, with $ $}\,.$

=====
## 1 Introduction

Let $S$ be a simple random walk on $\mathbb{Z}^{d}$ started at the origin.
For $0\leq m\leq n$, we denote by ${\cal G}_{m,n}$ the random graph whose vertex set is given by the sites visited by $S$ from time $m$ up to time $n$, and whose edge set is given by the edges crossed by the walk. For the precise definition, see ( 5 ).
In [ 3 ] , the effective resistance $R_{n}$ between the origin and $S(n)$ in ${\cal G}_{0,n}$, and the graph distance $D_{n}$ between these endpoints in ${\cal G}_{0,n}$, were studied as quantities that reflect the geometric structure of ${\cal G}_{0,n}$.

In dimensions $d\geq 5$, where self-intersections of the random walk are relatively rare, these quantities are known to grow linearly in $n$.
By contrast, in dimensions $d=2,3$, it is conjectured in [ 3 ] that for each of these quantities there exists a constant $\alpha\in(0,1)$, depending not only on the dimension $d$ but also on whether one considers $R_{n}$ or $D_{n}$, such that the expectation of this quantity grows as $n^{\alpha+o(1)}$.
Determining the exact value of $\alpha$ appears to be a problem of considerable difficulty, particularly in the case $d=3$, and it seems possible that the value may never be determined.
Moreover, to the best of our knowledge, even the existence of such an exponent $\alpha$ has not yet been established.

We now turn to the case $d=4$.
The four-dimensional case corresponds to the critical dimension for this model, and, as is often the case at criticality, determining the correct power of the logarithmic correction wo
[... 2692 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:26:06

````
command:
cd /WORK; cat > /tmp/ed2.py <<'E'
import sys
p=sys.argv[1];t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
def seg(a,b,new):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); i=t.index(a); j=t.index(b,i); t=t[:i]+new+t[j:]
# Lemma 2.2
rep("F(j)-F(i)-A-4m'","F(j)-F(i)-A-3m'")
rep("These two bounds prove the lemma.","Here $d_N(S_0,S_N)=F(N)+m'-A$ was inserted. These two bounds prove the lemma.")
# M4
seg("**Directions.** It suffices","For such $v$ and fixed $u$,",r"""**Directions.** For the question itself, that is for $v=e_1$, only the existence of the limit (0.1) for $z=e_1$ is used. For the uniform statement we need that $\rho_u$ extends to a continuous function on $\mathbb R^d$ that is homogeneous under positive factors. This is stated after eq. (1) of arXiv 2612.01051. It also follows from (0.1). Clearly $\rho_u(kz)=k\rho_u(z)$ for integers $k\ge1$. By the triangle inequality $D_u([0]_u,[n(z+z')]_u)\le D_u([0]_u,[nz]_u)+D_u([nz]_u,[nz+nz']_u)$. By translation invariance the last term divided by $n$ tends to $\rho_u(z')$ in probability. So $\rho_u(z+z')\le\rho_u(z)+\rho_u(z')$, and $|\rho_u(z)-\rho_u(z')|\le C(u)|z-z'|$ with $C(u)=\sqrt d\max_i\max(\rho_u(e_i),\rho_u(-e_i))$. The homogeneous extension to $\mathbb Q^d$ has the same Lipschitz constant, so it extends to $\mathbb R^d$.

It therefore suffices to prove the bounds for unit vectors $v=z/|z|$ with $z\in\mathbb Z^d\setminus\{0\}$, uniformly. They are dense in the unit sphere, and $e_1$ is one of them. """)
rep("and $\\rho_u$ is the norm on $\\mathbb R^d$ with","and $\\rho_u$ is the function with")
# Lemma 8.2
seg("*Proof.* Argue by induction on the generation. Assume convergence","The law of the family of one forward arm",r"""*Proof.* We describe the state space, one draw, and the induction.

*State space.* The family up to generation $g$ is a finite rooted tree. Each vertex is a piece and carries its scaled path, which is the linear interpolation of the walk with time divided by $n$ and space by $\sqrt n$, regarded as an element of $C[0,\delta]$ (constant after the last step). For backward pieces with a prefix the path starts after the prefix. The set of finite trees with such marks is a countable disjoint union of finite products of Polish spaces, so it is Polish, and convergence in law makes sense on it.

*One draw.* Let $V$ be a piece with scaled path $\varphi_u$ and let $\iota:V\to\{0,\dots,\ell\}$ be the least-index map of Lemma 8.1. It is a function of the finite walk path. As $V$ is finite and there are countably many finite paths, all maps here are measurable. Given $V$, the trajectories found by the draw form a Poisson process, and by the entrance law their entrance points $X$ form a Poisson process on $V$ with intensity $u\,e_V$. By the mapping theorem the points $\iota(X)/n$ form a Poisson process $N_u$ on $[0,\delta]$ with intensity measure $\mu_u$, the image of $u\,e_V$ under $\iota/n$. By Lemma 8.1 $\mu_u$ converges weakly in probability to Lebesgue measure on $[0,\delta]$. The law $\mathrm{PP}(\mu)$ of a Poisson process with finite intensity measure $\mu$ depends continuously on $\mu$ in the weak topology. So for bounded continuous $f,g$
$$E[f(\varphi_u)g(N_u)]=E\Big[f(\varphi_u)\int g\,d\mathrm{PP}(\mu_u)\Big]=E[f(\varphi_u)]\int g\,d\mathrm{PP}(\mathrm{Leb})+o(1).$$
With Donsker's theorem for $\varphi_u$ this says that $(\varphi_u,N_u)$ converges in law to a Brownian path on $[0,\delta]$ and an *independent* Poisson process of rate one on $[0,\delta]$. The latter is a Poisson number of mean $\delta$ of independent uniform marks. If $X$ is not on the prefix, $X/\sqrt n=\varphi_u(\iota(X)/n)$ exactly. If $X$ is on the prefix, then $\iota(X)=0$ and $X/\sqrt n$ differs from $\varphi_u(0)$ by $o(1)$ with probability tending to one, by Lemma 5.2(b). The map from a path and finitely many times to the values of the path at these times is continuous for uniform convergence. So the scaled entrance points converge, jointly with the rest, to the values of the limit path at the marks.

*The new arms.* Given the entrance points, the forward arms are independent ordinary walks. For the backward arms Lemma 5.2 is an average over the entrance law and is not claimed for a fixed entrance point. This is enough. Given $V$, the expected number of trajectories in the draw for which the replacement fails or the prefix moves farther than $u^{-11/24}=o(\sqrt n)$ is at most $2u\,\mathrm{cap}(V)\epsilon_u\le2u(\ell+m_0+2)\epsilon_u\to0$, since the $\epsilon_u$ bounds hold for the law $\nu(\cdot|H_V)$ of each of them. Off this event all backward arms start, after the prefix, at scaled distance $o(1)$ from the entrance point. Their further increments are those of ordinary walks, independent of the entrance points, the prefixes, the forward arms and everything drawn before. By Donsker's theorem the scaled increments of all new arms converge to independent Brownian paths, independent of $(\varphi_u,N_u)$.

*Induction.* The claim holds for generation $0$ by Donsker's theorem. Suppose that the marked tree up to generation $g<G$ converges in law. Given this tree, the draws for its pieces of generation $g$ are independent of each other, and the next piece on the arm of each piece is a further stretch of an ordinary walk, independent of the draws. The pieces of generation $g+1$ are these continuations and the first pieces of the new arms. (The later pieces of an arm are independent of the draws made on its earlier pieces, so they may be revealed when their generation is reached.) By the two previous paragraphs, applied to the finitely many pieces of generation $g$, the marked tree up to generation $g+1$ converges in law, and the limit has the transition law of $\mathcal Z^\delta$. The numbers of pieces are tight because they converge in law. The candidates are stretches of ordinary walks from the starts of the pieces of generation $G$, independent of the tree up to generation $G-1$ and of these starts, and they are treated in the same way. $\square$

""")
# Section 9: Omega
rep("Call this event $\\Omega_1$. On $\\Omega_1$ reserve","Let $\\Omega_1\\subset\\Omega_0$ be the event that $\\Omega_0$ occurs and all this holds. So $P(\\Omega_1)\\ge\\frac12P(\\Omega_0)>0$. On $\\Omega_1$ reserve")
rep("with probability at least $c(u):=\\frac12P(\\Omega_1)>0$, which does not depend on $L$,","with probability at least $c(u):=\\frac12P(\\Omega_1)\\ge\\frac14P(\\Omega_0)>0$, which does not depend on $L$,")
# Lemma 9.1 coupling
seg("Now compare the true test with the independent trial.","As long as (T1) and (T2) hold, we bound this number.",r"""Now compare the true test with the independent trial. Let $F_1=A_{\mathbf z},F_2,\dots$ be the sets queried in the true test, in this order, and let $K_i$ be the union of all sets queried before $F_i$, in earlier tests and in this one. Let $\mathcal H_i$ be the information revealed before the query of $F_i$. The set $F_i$ and the union $K_i$ are functions of $\mathcal H_i$. Given $\mathcal H_i$ the unseen trajectories form a Poisson process with intensity $u\nu$ on the complement of $H_{K_i}$, so the true answer is a Poisson process $\eta_i$ with intensity $u\nu$ on $H_{F_i}\setminus H_{K_i}$. Take a further Poisson process $\eta_i'$ with intensity $u\nu$ on $H_{F_i}\cap H_{K_i}$, independent of everything else. Then $\eta_i+\eta_i'$ has given $\mathcal H_i$ and $\eta_1',\dots,\eta_{i-1}'$ exactly the law of the independent draw at $F_i$, that is, a full Poisson process on $H_{F_i}$ that is new and independent. In both cases the trajectories are rooted at their first entrance to $F_i$. So up to the first index $i$ with $\eta_i'\ne0$ the true test is a realisation of the independent trial, and we continue the independent trial with new randomness after this index. The conditional probability of $\eta_i'\neq0$ given $\mathcal H_i$ is at most $u\nu(H_{F_i}\cap H_{K_i})$. If the independent trial is good and satisfies (T1) and (T2), and no $\eta_i'\ne0$ occurs, then the true test is a success. The conditions (T1) and (T2) for $F_i$ are functions of $\mathcal H_i$, and the query of $F_i$ is made only if they hold. Write $F=F_i$ and $K=K_i$. """)
# Lemma 11.1
seg("*Proof.* The first statement is (4.1), where the phase","For fixed $\\delta$, $\\chi\\le C_\\delta u^{(d-4)/2}$",r"""*Proof.* The first statement is (4.1), where the phase keeps each time with probability $1/m$. For the second statement we split the sum over tuples by the way in which the labels are distributed over trajectories.

*Groupings.* To a tuple belongs a grouping: the partition of the labels $1,\dots,r$ into the sets of labels whose runs lie on the same trajectory, and in each set the chronological order. Fix a grouping with groups $g=1,\dots,b$. The process of pairs (trajectory, phase) is Poisson with intensity $u'\nu\otimes\mathrm{unif}$, with uniform measure on the $m$ residues. By the Mecke formula for $b$ distinct points, the expected sum of $\Phi$ over the tuples with this grouping is
$$\int\cdots\int\ \sum_{\text{positions}}\Phi\ \prod_{g=1}^b\big(u'\nu(dw_g)\,\mathrm{unif}(d\phi_g)\big),$$
where the inner sum is over the block positions of the runs on the trajectories $w_1,\dots,w_b$ with phases $\phi_1,\dots,\phi_b$, in the given order and with gaps of at least one block. By Tonelli's theorem the groups can be treated one after the other.

*One group.* Let the group have labels $l_1,\dots,l_s$ in chronological order. The phase and the position of the first run together determine the starting time $i\in\mathbb Z$ of this run, and each $i$ occurs for exactly one phase and one position. So averaging over the phase gives the factor $\frac1m$ and a sum over all $i\in\mathbb Z$. The remaining runs start at the times $i+t_2<\dots<i+t_s$ with $t_{a+1}=t_a+(j_{l_a}+g_{a+1})m$, $t_1=0$, and gaps $g_{a+1}\ge1$. The sum over the gaps is a function of $w(i+\cdot)$. By (4.1) the group contributes
$$\frac{u'}m\sum_xE_x\sum_{g_2,\dots,g_s\ge1}\Phi\big(\text{the runs of }S\text{ at the times }0,t_2,\dots,t_s\big).$$
Consider the last run. Given the path up to the end of the run before it, at the site $x'$, the last run starts after $gm$ further steps, $g=g_s\ge1$. For every measurable $\Psi\ge0$ the Markov property and (1.1) give
$$\sum_{g\ge1}E_{x'}\big[\Psi(S_{gm+\cdot})\big]=\sum_y\sum_{g\ge1}p_{gm}(y-x')E_y[\Psi(S)]\le Cm^{-d/2}\sum_yE_y[\Psi(S)]=\chi\int\Psi\,d\mu_{j_{l_s}},\qquad\chi=\frac{Cm}{u'm^{d/2}},$$
because $\sum_{g\ge1}(gm)^{-d/2}\le Cm^{-d/2}$. The right side does not depend on $x'$. Repeat this for the runs $s-1,\dots,2$. The first run has law $\mu_{j_{l_1}}$. So the group contributes at most $\chi^{s-1}\int\Phi\prod_ad\mu_{j_{l_a}}$.

*Sum over groupings.* A grouping is determined by giving each label either no predecessor or one of the $r-1$ other labels as its predecessor, and each predecessor costs a factor $\chi$. Summing over all such assignments, admissible or not, gives at most $(1+r\chi)^r$. """)
# Lemma 13.2 case B
rep("Take successive conditional expectations. The expected number","To make the order of integration explicit, let the runs be $\\rho_1,\\dots,\\rho_r$ in the chosen order. Under the product measure the starting vertex of $\\rho_i$ is chosen with weight $\\frac{u'}m$ per site and independently of $\\rho_1,\\dots,\\rho_{i-1}$, and the increments of $\\rho_i$ in the reading direction are those of an ordinary walk. Multiply the indicators in the order of reading. When a pair $Y$ begins, the set $F$ and the indicator that the blocks read before are bounded are functions of the past, and $Y$ is an ordinary walk of $2m$ steps from a site given by the past. So the bound above holds for the conditional expectation of the indicator of the contact of $P$, uniformly in the past. All other increments are integrated with the trivial bound one. Integrating from the last pair to the first, each of the at least $\\xi l/20$ selected blocks gives one factor, and each of the at most $\\beta l$ runs gives one factor $u^{-d}$ for its starting vertex. Hence the expected number")
# Prop 15.1
rep("By Lemma 11.1 with $r\\le K\\le C_\\delta R$ the inner expectation is at most twice the integral over the product measure.","By the structure of a chordless path the strings are maximal runs of a set of blocks, so Lemma 11.1 applies, also if two strings lie on the same trajectory. With $r\\le K\\le C_\\delta R$ the inner expectation is at most twice the integral over the product measure.")
rep("We integrate the last string first and go backwards.","We integrate the last string first and go backwards. When a string is integrated, the exit block $Q$ of the string before it is fixed and bounded, and the bound for the integral does not depend on $Q$. So the bounds multiply.")
rep("(Sznitman, Ann. of Math. 171 (2010), Theorem 1.1)","(Sznitman, Ann. of Math. 171 (2010), arXiv 0704.2560, Theorem 1.1)")
rep("- Standard facts that are used: the entrance law of random interlacements, the Mecke formula,","- Linear growth of the graph distance along the trace of one walk for $d\\ge5$ is known (see the introduction of arXiv 2602.17076). Lemmas 2.1 and 2.2 give a self-contained proof of what is needed.\n- Standard facts that are used: the entrance law of random interlacements (Sznitman, arXiv 0704.2560, Theorem 1.1), the Mecke formula and the mapping theorem for Poisson processes,")
open(p,"w").write(t)
E
python3 -I /tmp/ed2.py out/proof.md; grep -n ';' out/proof.md | head; grep -n 'Theorem 1 \|Theorems 1' out/proof.md | cut -c1-200; grep -n "is a norm\|norm" out/proof.md | cut -c1-160
sed -i 's/kappa=%.3f(%.3f), differences/kappa=%.3f(%.4f), differences/; s/gamma=%.3f(%.3f) kappa=%.3f(%.4f), diff/gamma=%.3f(%.4f) kappa=%.3f(%.4f), diff/' out/verify.py; grep -n 'differences %' out/verify.py
````

### TOOL RESULT  2026-12-31T10:26:06

````
423:- The question, the existence of $\rho_u$ and the bounds $c_\epsilon u^{-1/2+\epsilon}\le\rho_u\le Cu^{-1/2}$ are in arXiv 2612.01051 (Open problem 1, eq. (1) and (2)) and arXiv 2112.13390 (Theore
5:Fix $d\ge5$. All constants $C,c>0$ depend only on $d$ unless indices show more, and may change from line to line. $S$ is simple symmetric nearest-neighbour wa
158:*Proof.* The mean measure of the displacement of the children is $M=N(0,\delta I/d)+2\int_0^\delta N(0,tI/d)dt$, of total mass $1+2\delta$. The mean measure
424:- The general strategy follows Y. Shmalo, "The low-intensity time constant of four-dimensional random interlacements" (Zenodo 25394496), which proves $\sqrt
246:        print("  d=%d: long walks (runs/walk%d.log) gamma=%.3f(%.4f) kappa=%.3f(%.4f), differences %.1f and %.1f combined "
[This command modified 1 file you've previously read: out/verify.py. Call Read before editing.]
````

### TOOL CALL Bash  2026-12-31T10:26:33

````
command:
cd /WORK; cat > /tmp/ed3.py <<'E'
import sys,json
p='out/README.md';t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]);t=t.replace(a,b)
rep("and compares two independent estimates.","and compares two independent simulations of both constants, which agree within 4 combined standard errors for $d=5,6,7$. The short-walk estimate of $\\kappa_d$ in the program uses a combination of capacities in which the leading finite-length term cancels in $d=5$.")
rep("The predicted limit is about 1.13. The estimated limits for $d=6$ and $d=7$ are about 1.23 and 1.33. These are estimates, not bounds.","The predicted limit is about 1.13, from the walks of 64000 steps in `runs/walk5.log`. At the smallest $u$ the simulated value is still about 2.5 percent above it. So the data are consistent with the theorem, but they are not evidence for the exact constant. The estimated limits for $d=6$ and $d=7$ are about 1.23 and 1.33, from `runs/walk6.log` and `runs/walk7.log`. All these numbers are estimates, not bounds.")
rep("`python3 -I verify.py` from inside this folder. It needs numpy and scipy,","`python3 -I verify.py` from inside this folder. It reads the simulation logs in `runs/`, so keep that folder next to it. It needs numpy and scipy,")
rep("No unproved assumption is used. The proof has not been refereed.","No unproved assumption is used. For the question itself ($v=e_1$) only the existence of the limit $a_d(u)$ is needed. The uniform version also uses the continuous homogeneous extension of $\\rho_u$ to $\\mathbb R^d$, which is derived in Section 0 of `proof.md`.\n\nThe proof has not been refereed. The steps that carry the most weight, and where a second expert reading is most useful, are Lemma 9.1 (coupling with the residual Poisson process), Lemma 13.2, case B (contacts between blocks that are not neighbours) and Proposition 15.1 (tilted first moment).")
rep("It does not treat distances.\n","It does not treat distances.\n- arXiv 2602.17076 treats the graph distance along the trace of one walk, sharply in $d=4$, and recalls that it grows linearly for $d\\ge5$. It has no statement on interlacements at low intensity.\n")
open(p,'w').write(t)
p='out/sources.md';t=open(p).read()
i=t.index("- The entrance law of random interlacements is quoted"); t=t[:i]+"""- A.-S. Sznitman, Vacant set of random interlacements and percolation, arXiv 0704.2560 (Annals of Mathematics 171, 2010), https://arxiv.org/abs/0704.2560 . Section 1, Theorem 1.1 with eq. (1.24) and (1.25). Entrance law used in Section 4 of proof.md.
- Graph distance and effective resistance of the four-dimensional random walk trace, arXiv 2602.17076, https://arxiv.org/abs/2602.17076 . Introduction and Theorem 1.1. Linear growth of the graph distance of one walk for d >= 5 is recalled there, sharp result in d = 4.
"""
open(p,'w').write(t)
p='out/summary.json';r=json.load(open(p))
r["sources"]=r["sources"][:-2]+["A.-S. Sznitman, arXiv 0704.2560, https://arxiv.org/abs/0704.2560, Theorem 1.1, the entrance law","arXiv 2602.17076, https://arxiv.org/abs/2602.17076, introduction and Theorem 1.1, linear growth of the graph distance of one walk for d >= 5"]+r["sources"][-2:]
a="and the predicted limit is about 1.13."
assert a in r["result"]; r["result"]=r["result"].replace(a,"and the predicted limit is about 1.13, so the last value is still about 2.5 percent above it.")
r["checker_note"]=r["checker_note"].replace("the constants by two independent programs,","the constants by two independent programs that agree within 4 combined standard errors,")
r["notes"][1]="Hypotheses: d >= 5, graph of traversed edges, normalisation as in the question. Existence of the limit at fixed u and connectedness are taken from the question. The continuous extension to all directions is derived in proof.md and is needed only for the uniform version."
r["notes"].append("Not refereed. The steps with most weight are Lemma 9.1, Lemma 13.2 (case B) and Proposition 15.1.")
s=json.dumps(r,indent=1,ensure_ascii=False); assert ';' not in s; open(p,'w').write(s+"\n")
E
python3 -I /tmp/ed3.py
(cd out && time python3 -I verify.py > check_output.txt 2>&1; echo exit $?) 2>&1 | grep -E 'real|exit' &
python3 -I /TOOLS/list_issues.py PC-91584 | head -4 &
UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -s -m 50 -A "$UA" "https://zenodo.org/api/records?q=%22random+interlacements%22&size=25&sort=mostrecent" -o dl/final/z3.json &
wait
python3 -I -c "import json;d=json.load(open('dl/final/z3.json'));print(d['hits']['total'],[h['id'] for h in d['hits']['hits']])"
grep -E '^CLAIM|ALL|long walks' out/check_output.txt | cut -c1-200
grep -nE ';' out/README.md out/proof.md out/summary.json out/sources.md out/log.md out/check_output.txt | head
grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md' out | head
python3 -I - <<'E'
t=open('out/proof.md').read()
import re
print(t.count('$$')%2, re.sub(r'\$\$','',t).count('$')%2, len(t.split()))
i=t.index('Fix $d'); print(t[i+900:i+1700])
a=open('dl/prior_web/ar5iv.html.txt').read()
for m in list(re.finditer(r'Theorem [12] \.',a))[:3]: print('A',a[m.start():m.start()+420],'\n')
E
````

### TOOL RESULT  2026-12-31T10:26:58

````
0 issue(s) name PC-91584
real	0m24.557s
exit 0
[1]   Done                    ( cd out && time python3 -I verify.py > check_output.txt 2>&1; echo exit $? ) 2>&1 | grep -E 'real|exit'
[2]-  Done                    python3 -I /TOOLS/list_issues.py PC-91584 | head -4
[3]+  Done                    curl -s -m 50 -A "$UA" "https://zenodo.org/api/records?q=%22random+interlacements%22&size=25&sort=mostrecent" -o dl/final/z3.json
2 [25420146, 25394496]
CLAIM 1: PASS  limit theorem for every d>=5: the theorem is proved in proof.md. Tested here: the exponent and constant inequalities of the proof (exact, d=5..60) and the first moment in Lemma 7.1 at u
  d=5: long walks (runs/walk5.log) gamma=0.652(0.0018) kappa=0.419(0.0045), differences 0.2 and -0.3 combined standard errors, predicted limit about 1.13
  d=6: long walks (runs/walk6.log) gamma=0.762(0.0017) kappa=0.577(0.0045), differences 1.7 and -1.0 combined standard errors, predicted limit about 1.23
  d=7: long walks (runs/walk7.log) gamma=0.817(0.0004) kappa=0.663(0.0043), differences -0.7 and -1.7 combined standard errors, predicted limit about 1.33
CLAIM 2: PASS  gamma_d, kappa_d in (0,1]: positivity is proved in proof.md. Tested here: exact E d_k (k<=6) is subadditive and bounds gamma_d above, and two independent programs agree on both constant
CLAIM 3: PASS  short open paths (Lemma 6.1): proved in proof.md. Tested here: boundary connectivity for all 28197 *-connected sets of at most 7 sites, and the detour path with its length bound on 396 
CLAIM 4: PASS  hitting mass of time blocks (Lemmas 5.1 and 11.2): proved in proof.md. Tested here: the identity sum_z P_z(hit A by time i) = a_0+...+a_i, exact, for 12 random sets in Z^5 and i<=4
CLAIM 5: PASS  cost along block paths (Lemma 14.1): proved in proof.md. Tested here on 480 random paths in clouds of walks (255 charged blocks): erased path, disjoint strings between the two neighbour
CLAIM 6: PASS  numerical illustration only, not part of the proof: simulated slopes in d=5 decrease with u towards the predicted value 1.13 and are within 5 percent of it at u=0.0125
ALL CLAIMS PASS
0 0 12788
he function with
$$n^{-1}D_u([0]_u,[nz]_u)\to\rho_u(z)\quad\text{almost surely, } z\in\mathbb Z^d. \tag{0.1}$$
Existence of $\rho_u$ is known (Hernandez-Torres, Li, Procaccia, Shiraishi, arXiv 2612.01051, eq. (1)) and is part of the question. In the notation of the question $a_d(u)=\rho_u(e_1)$. Almost sure connectedness of the graph is also known and is part of the question.

Define two constants of one single walk,
$$\gamma=\gamma_d=\lim_{N\to\infty}\frac1N E\big[d_{\mathcal G[0,N]}(S_0,S_N)\big],\qquad \kappa=\kappa_d=\lim_{N\to\infty}\frac1N E\big[\mathrm{cap}(R[0,N])\big].$$
Lemmas 2.1 and 3.1 show that both limits exist and lie in $(0,1]$.

**Theorem.** For every $d\ge5$,
$$\lim_{u\downarrow0}\ \sup_{|v|=1}\Big|\sqrt u\,\rho_u(v)-\frac{\gamma_d}2\sqrt{\frac d{\kappa_d}}\Big|=0 .$$
In
A Theorem 1 . Let $d\geq 5$ . There exists a constant $C_{1}=C_{\ref*{c:up}}(d)\in(0,\infty)$ such that for any $u\in(0,1)$ (2) $\rho_{u}(x)\leq C_{\ref*{c:up}}\frac{1}{\sqrt{u}}|x|_{2},\qquad\text{for every }x\in\mathbb{R}^{d}.$ Theorem 2 . Let $d\geq 5$ . There exists a constant $C_{2}=C_{\ref*{c:low}}(d)\in(0,\infty)$ such that the following holds. For every $\varepsilon>0$ , there exists $u_{1}=u_{\ref*{u:Thm}}(\va 

A Theorem 2 . Let $d\geq 5$ . There exists a constant $C_{2}=C_{\ref*{c:low}}(d)\in(0,\infty)$ such that the following holds. For every $\varepsilon>0$ , there exists $u_{1}=u_{\ref*{u:Thm}}(\varepsilon)\in(0,1)$ so that for any $u\in(0,u_{\ref*{u:Thm}})$ (3) $C_{\ref*{c:low}}\frac{u^{\varepsilon}}{\sqrt{u}}|x|_{2}\leq\rho_{u}(x),\qquad\text{for every }x\in\mathbb{R}^{d}.$ Remark 1.1 . An intuitive explanation for the  

A Theorem 2 . We do not include the proof of this case to avoid further technicalities and highlight the novel ideas of our arguments. As discussed above, Černý and Popov proved in [ 18 ] that the chemical distance $d_{u}$ s
[... 198 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:27:07

````
command:
cd /WORK; D=$(date -u '+%Y-%m-%d %H:%M'); cat >> out/log.md <<E
- $D UTC. Revision after an independent review, which found no gap in the proof and listed seven minor points.
  - Checker: the short-walk estimate of kappa was biased upward by its finite length (0.449 against 0.419 in d=5). Replaced by a combination in which the leading finite-length term cancels (now 0.417). The comparison with the long walks now uses 4 combined standard errors instead of a fixed tolerance. The predicted limits are printed from the long walks only (1.13, 1.23, 1.33), as in the README.
  - Proof: written out in more detail are Lemma 8.2 (state space, measurability, Poisson mapping, averaging over the entrance law), Lemma 11.1 (groupings, Mecke formula, sum over gaps), Lemma 9.1 (coupling with the residual process), Lemma 13.2 case B (order of integration) and Proposition 15.1. The event of a good start is now defined as a subset of the event that one trajectory visits 0. A constant in Lemma 2.2 was sharpened. The extension of the time constant to all directions is derived in Section 0 and is marked as not needed for the question itself.
  - Sources: Sznitman, arXiv 0704.2560, Theorem 1.1 opened and compared with the entrance law used. Theorems 1 and 2 of arXiv 2112.13390 read again. Added arXiv 2602.17076.
  - README: the 2.5 percent gap of the simulation at the smallest intensity is stated, and the steps that deserve a second expert reading are named.
  - Checker rerun: all claims pass, all negative controls are rejected. Public issue search and Zenodo search repeated: nothing new on the question.
E
echo "- $(date -u +%H:%M) M1-M7 fixed, checker rerun OK, deliverables updated. [setup value] stands." >> notes.md
grep -c 'rejected as it must be' out/check_output.txt; grep -c 'NOT REJECTED\|FAIL' out/check_output.txt; grep -n ';' out/log.md out/README.md | head -3; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']),len(r['sources']),'\\\\\\\\' in r['result'], '\\\\,' in r['result'])"; du -sh out | cut -f1; ls out
````

### TOOL RESULT  2026-12-31T10:27:07

````
10
0
[setup value] full solution 89 9 False False
196K
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-31T10:27:09

Done.
