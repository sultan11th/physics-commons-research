# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91390. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T13:44:10 to 2026-12-29T14:27:38.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T13:44:11

[Instruction text removed. It starts the work on PC-91390 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T13:44:13

````
command:
cd /WORK/PC-9013666; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-29T13:44:13

````
Tue Dec 29 13:44:13 UTC 2026
.:
total 156
drwxrwxr-x    7 user user  4096 Dec 29 13:44 .
drwxrwxr-x 1337 user user 61440 Dec 29 13:42 ..
-rw-rw-r--    1 user user  6322 Dec 29 13:34 notes_statement.md
-rw-rw-r--    1 user user  9340 Dec 29 13:38 code_search.md
drwxrwxr-x    5 user user  4096 Dec 29 13:42 dl
drwxrwxr-x    2 user user  4096 Dec 29 13:27 input
drwxrwxr-x    2 user user  4096 Dec 29 13:34 out
-rw-rw-r--    1 user user  4758 Dec 29 13:34 notes_plan.md
-rw-rw-r--    1 user user  5633 Dec 29 13:44 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 13:33 runs
drwxrwxr-x    2 user user  4096 Dec 29 13:33 scripts

input:
total 32
drwxrwxr-x 2 user user 4096 Dec 29 13:27 .
drwxrwxr-x 7 user user 4096 Dec 29 13:44 ..
-rw-rw-r-- 1 user user    2 Dec 29 13:27 accepted_results.json
-rw-rw-r-- 1 user user 3566 Dec 29 13:27 problem.json
-rw-rw-r-- 1 user user 1028 Dec 29 13:27 proposal_comments.md
-rw-rw-r-- 1 user user 3246 Dec 29 13:27 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 13:27 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 13:27 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 13:34 .
drwxrwxr-x 7 user user 4096 Dec 29 13:44 ..
-rw-rw-r-- 1 user user 1426 Dec 29 13:44 log.md
-rw-rw-r-- 1 user user 2672 Dec 29 13:44 sources.md
   64   823  4758 notes_plan.md
   66  1128  6322 notes_statement.md
   53  1000  5633 notes_literature.md
  183  2951 16713 total
[setup line removed]

# Main target
Theorem to prove. Let n = m^2, m -> infinity, p_c the median threshold of m-neighbour bootstrap percolation on Q_n. Then
  D_m = -(1 - (1/2) log(2 pi)) * m^(-3/2) / sqrt(3 log m) * (1 + o(1)).
So b_m = m^(-3/2) (3 log m)^(-1/2) = sqrt(m) / (n sqrt(log(n^2/m))) and C = -(1 - (1/2) log(2 pi)) = -0.0810615 (negative).
Equivalent form: at p_c, n P(Bin(n,p) >= m) = (1/e + o(1)) sigma/z, with sigma^2 = np(1-p), z = (m-np)/sigma.

# What counts as settled
For every fixed eps > 0, with delta := n P(Bin(n,p) >= m) z/sigma: delta <= (1-eps)/e gives no percolation whp, and
delta >= (1+eps)/e gives percolation whp. Both bounds together give D_m = C b_m + o(b_m). One bound alone is partial.

# Key idea
Zhu's heuristic (nP about lambda after ONE round) gives a +log log n term. It is not the true condition. The process feeds back over
constantly many rounds: x -> delta e^x, where x sigma/z is the number of newly infected neighbours. The map has a fixed point iff
delta <= 1/e. The tangency condition cancels the log log terms and leaves a constant, which gives C.

# Routes
Route A (chosen), lower bound on p_c by a closed stable set, no dynamics.
1. H = {initial count >= m - (1+eps')sigma/z}. Density <= (1-eps'')sigma/(zn). Binomial tail. ROUTINE.
2. P(vertex has >= sigma/z neighbours in H) <= exp(-n^c), by factorial moments of order s = n^(1/5) and giving shared sites free. ROUTINE (sketched in full).
3. Layers B_1 (step 2), B_(j+1) = {>= d neighbours in B_j}, d = eps' sigma/(zL). B_L empty for a constant L, by a spaced witness subset
   and the union bound over 2^n vertices. ROUTINE (sketched).
4. A_0 u H u B_1 u ... is closed and is not the whole cube. ROUTINE.
Route A, upper bound on p_c.
5. Upward recursion on disjoint subcubes gives x_(k+1) >= (1-o(1)) delta e^(x_k). Chebyshev is enough. ROUTINE, but errors must be uniform for
   k up to about log* n. This is the most delicate step.
6. From x about z^2/2 to failure probabilit
[... 2729 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T13:44:14

````
command:
cd /WORK/PC-9013666; cat notes_statement.md; python3 -I /TOOLS/list_issues.py PC-9013666 | head -40
````

### TOOL CALL Bash  2026-12-29T13:44:14

````
command:
cd /WORK/PC-9013666; cat notes_literature.md; head -c 3000 input/related_index.md
````

### TOOL RESULT  2026-12-29T13:44:14

````
# Brief: PC-9013666 (proposal issue 13666, pending)

## Exact statement
m -> infinity through integers, n = m^2, Q_n = {0,1}^n. Sites active independently with probability p. An inactive site with at least m active neighbours
becomes active (simultaneous, permanent). p_c(m) = infimum of p with P(all eventually active) >= 1/2. Natural logs.
  a_m = sqrt(m(1-m/n) log(n^2/m))/n,   D_m = p_c(m) - m/n + a_m.
Asked: explicit b_m > 0 (independent of p_c) and a nonzero constant C with D_m = C b_m + o(b_m). Sign and coefficient are both required.
Suggested check in the proposal: bracket the median by success and failure estimates with separation o(b_m).

## Claimed answer (sketch below, not yet written out)
b_m = m^(-3/2)(3 log m)^(-1/2), C = -(1 - log(2 pi)/2) = -0.08106146679532733.

## Notation
sigma^2 = np(1-p), lambda = m - np, z = lambda/sigma, so sigma ~ n^(1/4), z ~ sqrt(1.5 log n), h := sigma/z (the natural unit of neighbours).
delta := n P(Bin(n,p) >= m)/h. For fixed x: P(Bin(n,p) >= m - x h) = (1+o(1)) e^x P(Bin(n,p) >= m).
P(Bin >= m) = (1+o(1)) e^(-z^2/2)/(z sqrt(2 pi)), because z^3/sigma -> 0.
Conversion: delta = 1/e gives z^2/2 = log(n/sigma) + 1 - log(2 pi)/2 + o(1). Also 2 log(n/sigma) = log(n^2/m) + o(1) =: z0^2 + o(1).
So z = z0 + (C'+o(1))/z0 with C' = 1 - log(2 pi)/2, and lambda = sigma z with sigma = sqrt(m)(1+O(n^(-1/4) polylog)).
D_m = a_m - lambda/n = -C' sqrt(m)/(n z0). Changing delta by a factor (1+eps) moves D_m by O(eps) b_m. p_c is monotone, so the two bounds suffice.

## Subcube lemma (used everywhere)
Fix y and a set I of directions. The subcubes y + e_i + span(I^c), i in I, are pairwise disjoint, so their initial states are independent.
A vertex in such a subcube has |I| neighbours outside it. Upper bounds: declare all outside sites active, so each subcube runs threshold m-|I| on Q_(n-|I|).
Lower bounds: declare them inactive, so it runs threshold m on Q_(n-|I|). Losing s neighbours costs a factor exp(O(s/h)).

## Lower bound on p_c: delta <= (1-eps)/e
Choose small eps' and L constant (L = 30 is ample).
1. H = {v : initial active neighbours >= m - (1+eps')h}. P(v in H) <= (1+o(1)) delta e^(1+eps') h/n <= (1-eps'')h/n.
2. B_1 = {y : |N(y) cap H| >= h}. For I in N(y) with |I| = s = n^(1/5): neighbour y+e_i has at most s neighbours among y and the y+e_i+e_j (j in I).
   Grant those free. The rest are independent, so P(I in H) <= P(Bin(n-s,p) >= m-(1+eps')h-s)^s = ((1+o(1))P(H))^s, since s/h -> 0.
   Then P(|N(y) cap H| >= h) <= binom(n,s) P(I in H)/binom(h,s) <= exp(-c s). So P(y in B_1) <= exp(-n^c').
3. d = eps' h/L. B_(j+1) = {y : |N(y) cap B_j| >= d}. If x in B_L then outward neighbours give T in S(x,L-1) cap B_1 with |T| >= prod (d-l)/(l+1) = n^(L/4 - O(1)).
   Membership in B_1 depends on radius 2 only. Take T' in T with pairwise distance >= 5, |T'| = t >= |T|/n^4. Union: (n^L exp(-n^c'))^t <= exp(-n^(1+c)) when t >= n.
   So B_L is empty whp over all 2^n vertices.
4. F = A_0 u H u B_1 u ... u B_(L-1). For y not in F: active neighbours < m-(1+eps')h + h + (L-1)d + O(1) <= m. So F is closed. Its density is p+o(1), so F is not everything.

## Upper bound on p_c: delta >= (1+eps)/e
1. Upward process: v with available direction set D (|D| = N) counts as reached by round k+1 if it is in A_0, or at least m of v+e_j (j in D) are reached by round k
   using directions D\{j}. This is dominated by the real process. The event W_j (v+e_j reached through its own upward neighbours) is independent of A_0 on N(v).
   Let S = number of j with W_j. Given S, P(reach) = P(Bin(N-S,p) >= m-S).
2. Lower tail of S by Chebyshev. P(W_i and W_j) <= u_k(N-2, m-1)^2 by the subcube lemma, and u_k(N-2,m-1) = (1+o(1)) u_k(N-1,m). The upper bound on u_k uses the
   factorial-moment argument above. Result: x_(k+1) >= (1-o(1)) delta e^(x_k), x_1 = delta(1+o(1)).
3. delta e^x - x is bounded below by a positive constant, so x reaches any constant in O(1) rounds, and then z^2/2 in O(log* n) more.
   Relative errors are n^(-c) times prod(
[... 2348 more characters cut ...]
````

### TOOL RESULT  2026-12-29T13:44:14

````
[setup line removed]
Closest earlier result: Koval and Peres, "The tower transition in majority bootstrap percolation", arXiv:2611.33087 (24 Nov 2026), Theorem 4.1 with Prop. 4.3 and Lemma 4.4: same proof mechanism and an O((d log d)^(-1/2)) error, but for threshold d on the torus of degree 2d (constant density), with no constant

**In short.** The main target (r = sqrt(n), scale b_m and constant C) was not found anywhere and is still worth the work. The mechanism of the
plan (feedback recursion x -> delta e^x upward, layered closed set downward, no log log term) is public since 24 Nov 2026 at constant density.
The bonus at r = n/2 (no log log n term, against BBM Conjecture 1) is KNOWN in substance for even n. Neither notes_plan.md nor notes_statement.md mentions this paper.

## By source type
- Papers: Zhu 2610.26615 (v1 and v2 in the cache, no text difference found after the header by diff), BBM math/0702373, Collares et al. 2507.06597, Koval and Peres 2611.33087,
  Hamming graphs 2612.28216 (fixed r only), Balogh-Peres-Pete math/0311125 (Prop. 1.2: only p(T_d,k_d) -> gamma, no expansion). No third term for r = sqrt(n).
- Citing papers: Zhu 0 listed. BBM 80, of which 54 matched the filter, 40 titles read, 14 not displayed. 2507.06597 has 7. This list gave 2611.33087.
  2611.33087 and 2612.28216: 0 listed. 2406.17486: FAILED, web searches used instead.
- Public issues: none names PC-9013666, Zhu, BBM, 2507.06597 or 2611.33087. Thread of #13666: one automatic message, no target proved or removed.
- Theses: Geisler (TU Graz 2026), Thm 1.3.4 = Thm 4.1.5, same lambda range [-1/4, 1/2] as 2507.06597. Zhu (Maryland 2025), ch. 4, r = n^a with a > 2/3,
  first term and bounds on the second. Przykucki (Cambridge 2013), word search only, no match for a large-r expansion. Full texts searched by word, not read through.
- GitHub: the two files of code_search.md on hypercube bootstrap are edge bootstrap for paths (different process). The other entries were judged by name only.
  Repository search: seed-barriers-lean and others, unrelated by description.
- Zenodo and personal pages: 25565583 (noise on regular graphs, abstract read, fixed d) and 24651593 (certificates for 2611.33087, abstract read).
  Neither has a third term. The other 8 title matches are about other questions by title. Web searches with github.io, Zenodo and author names: nothing.
- Not opened: 2612.40963 (cache tool failed, pdftotext is missing). It is about edge bootstrap by its title and two files that quote it.

## Main target
Abstract statement: on the n-cube with threshold r = sqrt(n), the median density has third term C b_m with C = -(1 - log(2 pi)/2). Equivalently the
critical value of delta = n P(Bin(n,p) >= r) z/sigma is 1/e, the tangency point of x = delta e^x.
Searched: "third-order term ... r-neighbour bootstrap percolation hypercube", "... sqrt n asymptotic expansion ...", "x = delta e^x tangency 1/e",
"regular tree critical probability asymptotics large degree", "k-core random regular graph k ~ sqrt(d)", and the same with github.io, Zenodo and 2026.
Found:
- Zhu v2, section 6, Question 1 (cache lines 1213-1215) still asks for it: "we do not even have a conjecture". Zhu's introduction has only the one-round heuristic.
- 2611.33087 (cache lines 1047-1300 and 1330-1420). Lower bound, Prop. 4.3: outward witness with h = 5 generations and gap g of order sqrt(d/log d), closed set B(V) (eq. 2.3).
  This is Route A steps 1 to 4. Upper bound, Lemma 4.4: theta_(j+1) = min(3 log L, 2 e^(theta_j)) in units a = sqrt(V/L), then a sphere argument
  for survivors. This is Route A steps 5 to 7. It also handles the growing number of rounds (O(log log log s)).
Why it does not give the target:
- It assumes p >= p_- > 0 and constants depend on p_-. Here p ~ 1/sqrt(n) -> 0.
- It loses constant factors on purpose (8e, 2 e^theta, unspecified C and C_b). It gives an O-bound, never the tangency value 1/e.
- It is about the degree-2d torus at threshold d. No hypercube and no other threshold is mentioned.
Still new: 
[... 1702 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T13:44:18

````
command:
cd /WORK/PC-9013666; cat out/log.md out/sources.md; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',v)"; cat input/proposal_comments.md; ls dl/* scripts runs; grep -n "" input/proposal_issue.md | tail -25; python3 -I /TOOLS/list_issues.py --help | head -20
````

### TOOL RESULT  2026-12-29T13:44:18

````
# Log

- 2026-12-29 13:27 UTC. Read the problem and the review thread. No earlier results are listed.
- 2026-12-29 13:30 UTC. Computed the mean-field tangency threshold up to m = 1e7. It moves toward the constant 1 - log(2 pi)/2.
- 2026-12-29 13:30 UTC. Simulated full cubes for m = 4 and m = 5. They are too small to test the asymptotic constant.
- 2026-12-29 13:32 UTC. Compared the count of highly infected neighbours with an independent model at m = 30. Mean, variance and tail agree.
- 2026-12-29 13:32 UTC. Dead end: the first two runs of the very large m script crashed, because n squared overflowed at m = 1e100. That value was dropped and the script then ran.
- 2026-12-29 13:33 UTC. Tested the two-round recursion at m = 12. The simulation is about 2.5 percent above the prediction.
- 2026-12-29 13:34 UTC. Recorded a proof sketch for both bounds. It is not yet a full proof.
- 2026-12-29 13:44 UTC. Literature search. No source gives the third term for threshold sqrt(n). arXiv 2611.33087 has the same proof mechanism at constant density, without the constant. Its Theorem 4.1 at side 4 already implies that the majority hypercube has no log log term for even n.
- 2026-12-29 13:44 UTC. One abstract page was requested directly from arxiv.org instead of through the local paper cache. All later papers went through the cache. One paper (arXiv 2612.40963) could not be opened, because the text converter is missing.
# Sources opened

- F. Zhu, Bootstrap percolation on the hypercube, https://arxiv.org/abs/2610.26615. Abstract, introduction, Theorem 1, parts of sections 3 and 4, section 6. Gives the first two terms and asks for the third (Question 1).
- J. Balogh, B. Bollobás, R. Morris, Majority bootstrap percolation on the hypercube, https://arxiv.org/abs/math/0702373. Abstract, Theorem 1 and Conjecture 1. Gives bounds at log log n scale for threshold n/2.
- Majority bootstrap percolation on the permutahedron and other high-dimensional graphs, https://arxiv.org/abs/2507.06597. Sections 1.1 to 1.3. Theorem 1.5 improves the lower bound for threshold n/2.
- F. Zhu, Bootstrap percolation on a generalized Hamming cube II, https://arxiv.org/abs/2503.12607. Abstract and Question 1 only. Different graph, third term also open there.
- Bootstrap percolation on a generalized Hamming cube, https://arxiv.org/abs/2412.20982. Abstract only. Thresholds 2 and 3, not relevant to the bar.
- V. Koval, Y. Peres, The tower transition in majority bootstrap percolation, https://arxiv.org/abs/2611.33087. Introduction, sections 2.1 and 4. Theorem 4.1 gives the second term with error O((d log d)^(-1/2)) for threshold d on the torus. Proposition 4.3 and Lemma 4.4 use a layered closed set and an exponential recursion. Author names taken from the Zenodo record below.
- Bootstrap percolation on Hamming graphs, https://arxiv.org/abs/2612.28216. Abstract, headings and matching lines. Fixed thresholds only.
- J. Balogh, Y. Peres, G. Pete, Bootstrap percolation on infinite trees and non-amenable groups, https://arxiv.org/abs/math/0311125. Matching lines around Proposition 1.2. Limit of the tree threshold, no expansion.
- A. Geisler, doctoral thesis, TU Graz 2026, https://doi.org/10.3217/4d7vb-d3h43. Section 1.3.2, Theorem 1.3.4. Bounds at log log scale for the majority case.
- F. Zhu, doctoral thesis, University of Maryland 2025, https://api.drum.lib.umd.edu/server/api/core/bitstreams/[id]/content. Parts of chapters 1, 4 and 7. Threshold n^a, first term and bounds on the second.
- M. Przykucki, doctoral thesis, Cambridge 2013, https://doi.org/10.17863/cam.16232. Word search only, nothing used.
- Zenodo record 24651593, https://zenodo.org/records/24651593. Abstract only. Certificates for arXiv 2611.33087.
- Zenodo record 25565583, https://zenodo.org/records/25565583. Abstract only. Noise on regular graphs, not relevant to the third term.
- Two GitHub files on edge bootstrap percolation for paths, https://github.com/Infinilux/xiaoti-kuangzuo and https://github.com/Matthew-Euca
[... 7108 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T13:44:19

````
command:
cd /WORK/PC-9013666; P=/TOOLS/read_paper.py; python3 -I $P 2610.26615 | head -40; python3 -I $P 2610.26615 --lines 60-120; python3 -I $P 2610.26615 --lines 1205-1220
````

### TOOL RESULT  2026-12-29T13:44:19

````
cache file: /PAPERS/2610.26615.txt (1385 lines)
# Bootstrap percolation on the hypercube

arXiv:2610.26615 (fetched 2026-12-29)

## Abstract

In this paper we obtain the critical probability $p_c(Q_{n},r)$ for bootstrap percolation, with the infection threshold $r$ satisfying $ \log n\ll r\leq (1-a)n$, on the $n$-dimensional hypercube $Q_{n}$, where $0<a<1$. More precisely, we obtain the exact first-order and second-order terms of $p_c(Q_{n},r)$ by extending the main theorem of Balogh, Bollob{á}s, and Morris (2009).

Full text source: arxiv html

section headings:
   15: ###### Abstract.
   19: ## 1. Introduction
   67: ###### Theorem 1 .
  132: ## 2. Preliminaries and Tools
  136: ###### Lemma 2 .
  144: ###### Lemma 3 .
  154: ###### Lemma 4 .
  164: ###### Lemma 5 .
  180: ###### Lemma 6 .
  190: ###### Lemma 7 .
  200: ###### Lemma 8 .
  210: ###### Lemma 9 .
  220: ## 3. Upper Bound
  228: ###### Lemma 10 .
  234: ###### Proof.
  348: ###### Lemma 11 .
  356: ###### Proof.
  421: ###### Claim 12 .
  427: ###### Proof.
  548: ###### Lemma 13 .
  556: ###### Proof.
  604: ## 4. Lower Bound
  608: ### 4.1. $(\log n)^{3}\ll r\leqslant(1-a)n$
  638: ###### Lemma 14 .
  644: ###### Proof.
  668: ###### Claim 15 .
  678: ###### Proof.
  859: ###### Proof.
   60: 
   61: Recently, Collares, Erde, Geisler, and Kang [ 12 ] extended the study of random majority bootstrap percolation from the hypercube to a broad class of high-dimensional geometric graphs, including Hamming graphs. They established universal behavior in the location and width of the critical window, showing that these graph families exhibit similar quantitative behavior under suitable structural assumptions. In a subsequent work [ 13 ] , the same authors further developed this framework by extending their results to certain high-dimensional graphs of super-exponential order, including the permutahedron. They also obtained improved bounds on the critical window, particularly for the hypercube, and investigated majority bootstrap percolation on irregular graphs.
   62: 
   63: Overview of the results. Although majority bootstrap percolation on the hypercube has been extensively studied in [ 7 ] and subsequently extended to more general classes of graphs in [ 12 , 13 ] , these works primarily focus on the setting where the infection threshold is half the degree of each vertex. In contrast, the regime in which the infection threshold satisfies $r(n)=o(n)$ and $r(n)\rightarrow\infty$ on the hypercube has remained unexplored prior to the present work. Related questions were raised by Collares, Erde, Geisler, and Kang in Section 9 of [ 12 ] . In particular, they asked which classes of $d$-regular graphs have a critical probability of order $d^{-a}$ for some $0<a<1$, and how the critical probability behaves when the infection threshold is set to $r=\sqrt{d}$.
   64: 
   65: Our work provides partial answers to these questions by determining the first-order and second-order terms of the critical probability for bootstrap percolation on the hypercube with the infection threshold $\log n\ll r\leqslant(1-a)n$, where $0<a<1$. In particular, we prove the following theorem.
   66: 
   67: ###### Theorem 1 .
   68: 
   69: Let the infection threshold $r$ to be such that $\log n\ll r\leqslant(1-a)n$ where $0<a<1$. For every $\epsilon>0$ there exists an $n_{0}(\epsilon)$ such that for all $n\geqslant n_{0}(\epsilon)$, we have
   70: 
   71: $\frac{r}{n}-\frac{1+\epsilon}{n}\sqrt{r\left(1-\frac{r}{n}\right)\log\left(\frac{n^{2}}{r}\right)}\leqslant p_{c}(Q_{n},r)\leqslant\frac{r}{n}-\frac{1-\epsilon}{n}\sqrt{r\left(1-\frac{r}{n}\right)\log\left(\frac{n^{2}}{r}\right)}.$
   72: 
   73: Moreover, if $r\ll\log n$, then
   74: 
   75: $p_{c}(Q_{n},r)=o\left(\frac{r}{n}\right).$
   76: 
   77: Our Contributions.
   78: Our first contribution lies in the proof of the upper bound of Theorem 1 . Specifically, we establish that $\mathbb{P}(x\notin A_{2})\leqslant n^{-\gamma}$ b
[... 6716 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T13:44:20

````
command:
cd /WORK/PC-9013666; P=/TOOLS/read_paper.py; python3 -I $P 2611.33087 --lines 1040-1200; python3 -I $P 2611.33087 --lines 1325-1425
````

### TOOL RESULT  2026-12-29T13:44:20

````
1040: The uniform estimate keeps $p_{c}$ strictly above $p$ for every
 1041: $3\leq n\leq\mathcal{T}_{\lfloor(\rho_{p}-\eta)d\rfloor}$, and strictly below $p$
 1042: at $n=\mathcal{T}_{\lceil(\rho_{p}+\eta)d\rceil}$. This proves the limit and the
 1043: displayed bounds at $p=1/4$ since the intervals widen with $\eta$.
 1044: The comparison uses no monotonicity in the side length.
 1045: ∎
 1046: 
 1047: ## 4 The first correction
 1048: 
 1049: At height ratio $\rho$, the critical mean balance gives
 1050: $p_{\rho}=(1-\rho)/(2-\rho)$. A site can still reach the threshold when
 1051: its mean support falls short by about $\sqrt{\log d}$ standard
 1052: deviations. To see the scale on the density axis, observe that the
 1053: variance at the mean balance is
 1054: $(2-\rho)dp_{\rho}(1-p_{\rho})=dp_{\rho}$. Increasing $p$ by $\delta$ increases the mean support by
 1055: $(2-\rho)d\,\delta$. Put
 1056: 
 1057: $\sigma_{\rho}=\frac{\sqrt{p_{\rho}}}{2-\rho}=\frac{\sqrt{1-\rho}}{(2-\rho)^{3/2}}.$
 1058: 
 1059: ###### Theorem 4.1 (The refined threshold) .
 1060: 
 1061: Fix $0<\rho_{*}<1$. Uniformly for $n\geq 3$ with $\rho=H(n)/d\leq\rho_{*}$,
 1062: 
 1063: $p_{c}(\mathbb{Z}_{n}^{d},d)=p_{\rho}-\sigma_{\rho}\sqrt{\frac{\log d}{d}}+O_{\rho_{*}}\bigl((d\log d)^{-1/2}\bigr).$
 1064: 
 1065: (4.1)
 1066: 
 1067: For every fixed $C>1$ the same estimate holds on boxes of side
 1068: $n\geq Cd$. The error constant depends only on $\rho_{*}$, and the lower
 1069: bound on $d$ may also depend on $C$. At $n=d$
 1070: the correction is given by Proposition 3.7 .
 1071: 
 1072: At $\rho=2/3$, corresponding to limiting density $1/4$, the coefficient is $3/8$
 1073: (Figure 8 ). Inverting the estimate gives
 1074: the height needed at a fixed density.
 1075: 
 1076: ###### Corollary 4.2 (The height at a prescribed density) .
 1077: 
 1078: For each fixed $0<p<1/2$,
 1079: 
 1080: $H(f_{p}(d))=\frac{1-2p}{1-p}\,d-\frac{\sqrt{p}}{1-p}\sqrt{d\log d}+O_{p}\!\left(\sqrt{\frac{d}{\log d}}\right).$
 1081: 
 1082: (4.2)
 1083: 
 1084: In particular $H(f_{1/4}(d))=\tfrac{2}{3}d-\tfrac{2}{3}\sqrt{d\log d}+O(\sqrt{d/\log d})$. At side $n=\mathcal{T}_{\lfloor\rho_{p}d\rfloor}$ and
 1085: density $p$, both graphs fill with probability at least $1-e^{-d}$
 1086: for all large $d$.
 1087: 
 1088: $0$ $1/2$ $2/3$ $1$ $0$ $0.2$ $3/8$ Height ratio $\rho$ $\sigma_{\rho}$
 1089: Figure 8: Coefficient of the correction $-\sigma_{\rho}\sqrt{\log d/d}$. It
 1090: has maximum $2/(3\sqrt{3})$ at $\rho=1/2$ and equals $3/8$ at
 1091: the height ratio $2/3$. The curve shows
 1092: the continuous extension to $\rho=1$.
 1093: 
 1094: ### 4.1 The binomial tail
 1095: 
 1096: Let $X\sim\operatorname{Bin}(N,p)$ and $V=Np(1-p)$, where $p$ ranges in a fixed
 1097: compact subinterval of $(0,1)$. For any fixed $C$ and
 1098: $\sqrt{N}\leq z\leq C\sqrt{N\log N}$, uniformly,
 1099: 
 1100: $\mathbb{P}(X\geq Np+z)\asymp\frac{\sqrt{V}}{z}e^{-z^{2}/(2V)}.$
 1101: 
 1102: (4.3)
 1103: 
 1104: If $z/\sqrt{N}\to\infty$, the ratio tends to $1/\sqrt{2\pi}$.
 1105: For $z\leq\sqrt{N}$ the tail is bounded below by a positive constant.
 1106: We include the argument since the prefactor in ( 4.3 ) will
 1107: be used in both estimates (see also [ 10 , Chapter VII] ).
 1108: 
 1109: Put $m=\lceil Np+z\rceil$ and $w=m-Np$. Stirling’s formula and a
 1110: Taylor expansion of the binomial relative entropy give
 1111: $\mathbb{P}(X=m)=(1+o(1))(2\pi V)^{-1/2}e^{-z^{2}/(2V)}$. The error in
 1112: the exponent is $O(w^{3}/N^{2}+(w^{2}-z^{2})/N)=o(1)$. For
 1113: $r_{j}=\mathbb{P}(X=m+j+1)/\mathbb{P}(X=m+j)$,
 1114: 
 1115: $1-r_{j}=\frac{w+j+1-p}{(m+j+1)(1-p)}.$
 1116: 
 1117: The ratios decrease and $1-r_{0}\sim w/V$, so the tail is at most
 1118: $(1+o(1))V/w$ times its first mass. The first $\lfloor V/w\rfloor+1$
 1119: terms give a matching bound up to a constant because $1-r_{j}=O(w/V)$
 1120: in that range. When $w/\sqrt{N}\to\infty$, we have $1-r_{j}\sim w/V$
 1121: uniformly for $0\leq j\leq
[... 8554 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T13:44:21

````
command:
cd /WORK/PC-9013666; python3 -I /TOOLS/list_issues.py PC-9013666 --comments 13666 | tail -30; cat scripts/large_m.py; tail -5 runs/mf.log; which python3; python3 -c "import mpmath,numpy,scipy,sys;print(sys.version,mpmath.__version__,numpy.__version__,scipy.__version__)"
````

### TOOL RESULT  2026-12-29T13:44:22

````
0 issue(s) name PC-9013666
# tangency condition with exact Binomial tail (log via mpmath-free Stirling series) for very large m
import numpy as np
from math import log,sqrt,pi
from scipy.special import erfcx, log1p
from scipy.optimize import brentq
def logtail(d,np_,n):  # log P(Bin(n,p)>=np_+d), saddle-point (Lugannani-Rice type), relative error O(1/sigma)
    p=np_/n; k=np_+d; q=k/n
    x=d/np_; h=(1+x)*log1p(x)-x if x>1e-3 else x*x/2-x**3/6+x**4/12-x**5/20
    y=d/(n-np_); h2=(1-y)*log1p(-y)+y if y>1e-3 else y*y/2+y**3/6+y**4/12
    D=np_*h+(n-np_)*h2; w=sqrt(2*D)
    return -D+log(0.5*erfcx(w/sqrt(2)))
def gap(lam,m,n):  # max over x of log(x)-log(n(1-p)P(Bin>=m-x)); zero at tangency
    np_=m-lam; sg=sqrt(np_*(1-np_/n)); z=lam/sg
    xs=np.linspace(0.3,3,2701)*sg/z
    return max(log(x)-log(n*(1-np_/n))-logtail(lam-x,np_,n) for x in xs)
c=1-0.5*log(2*pi)
for e in [4,5,6,7,8,10,12,16,20,30,40,60]:
    m=10.0**e;n=m*m;L=log(n*n/m)
    lam=brentq(lambda l:gap(l,m,n),0.8*sqrt(m*L),1.2*sqrt(m*L),xtol=1e-9*sqrt(m))
    print(f"m=1e{e}: D/b={(sqrt(m*(1-m/n)*L)-lam)*sqrt(L)/sqrt(m):+.5f}  limit {-c:+.5f}")
     1024 p_mf=0.000842758 np=883.7 D/b=+0.7905 z=4.722 impl=+0.6762 loglog-scale=+0.2605
    10000 p_mf=9.4814e-05 np=9481.4 D/b=+0.3695 z=5.326 impl=+0.3418 loglog-scale=+0.1113
   100000 p_mf=9.81485e-06 np=98148 D/b=+0.1289 z=5.910 impl=+0.1853 loglog-scale=+0.0364
  1000000 p_mf=9.93564e-07 np=9.9356e+05 D/b=+0.0133 z=6.457 impl=+0.1176 loglog-scale=+0.0036
 10000000 p_mf=9.97799e-08 np=9.978e+06 D/b=-0.0377 z=6.967 impl=+0.0900 loglog-scale=-0.0097
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 1.4.1 2.3.4 1.16.3
````

### TOOL CALL Bash  2026-12-29T13:47:58

````
command:
cd /WORK/PC-9013666; cat > notes.md <<'E'
# Notes (start 2026-12-29 13:44 UTC)
Issues check 13:44: none.
## Route A works, for the general range (log n)^20 <= r <= (1-a)n
delta = n(1-p)P(Bin(n,p)>=r)/h, h=sigma/z. critical delta=1/e.
Result: p_c = r/n - sqrt(r(1-r/n))/n * (sqrt(Lam) + (theta*+o(1))/sqrt(Lam)), Lam=log(n^2/r), theta*=1-log(2pi)/2+log(1-r/n)/2.
UPPER: upward events W_k^t(v,D) (count of i in D with v+e_i in A0 or W_k(v+e_i,D\i) >= t). Granting: W^t(v,D) in W^{t-|G|}(v,D\G).
 Second moment by PIGEONHOLE: g(j)=w_k(N-1-j,t+J-j) nondecreasing, <=1, so some ratio g(j+1)/g(j)<=omega^{-1/J}. No upper bound on w_k needed.
 J=q=floor(h^1/2), eta=h^-1/6, M_k=(K-k)(J+1)+q. x_{k+1}>=(1-o)delta exp(x-x^2/2z^2), cap z^2/2, O(loglog n) rounds.
 then w>=n^-1/4, then w>=1-o(1), then blocks of q directions (iid inside block) give fail <= n e^{-q}. then spaced witness l=2K'+3.
LOWER: H={v not in A0, count>=r-(1+eps')h}, B_1={>=h nbrs in H}, B_{j+1}={>=d nbrs in B_j}, l=1+ceil(7 log n/loglog n) layers, s=floor(h^1/2) factorial moment.
FINITE certificate planned: rigorous bracket of p_c at m=10^40,... with interval arithmetic (out/verify.py).
E
P=/TOOLS/read_paper.py
python3 -I $P math/0702373 --lines 108-136; python3 -I $P math/0702373 --lines 1366-1382; python3 -I $P 2507.06597 --lines 136-153;python3 -I $P 2611.33087 --lines 330-470 | cut -c1-600
````

### TOOL RESULT  2026-12-29T13:47:58

````
108: 
  109: We shall assume throughout that $n$ is even, so that we may write $n/2$ instead of $\lceil n/2\rceil$. However, all our proofs are also valid for $n$ odd.
  110: 
  111: ###### Theorem 1 .
  112: 
  113: Let $n\in\mathbb{N}$, $\lambda\in\mathbb{R}$,
  114: 
  115: $p\;=\;p(n)\;=\;\frac{1}{2}\>-\>\frac{1}{2}\sqrt{\displaystyle\frac{\log n}{n}}\>+\>\frac{\lambda\log\log n}{\sqrt{n\log n}},$
  116: 
  117: and let the elements of $A\subset V(Q_{n})$ be chosen independently at random, each with probability $p$.
  118: Then in majority bootstrap percolation,
  119: 
  120: $\mathbb{P}(A\textup{ percolates on }Q_{n})\to\left\{\begin{array}[]{r@{\quad\textup{if} \quad}l}0&\lambda\leqslant-2\\[2.15277pt]
  121: 1&\lambda>1/2\end{array}\right.$
  122: 
  123: as $n\to\infty$.
  124: In particular,
  125: 
  126: $\displaystyle\hskip 28.45274ptp_{c}\big(Q_{n},n/2\big)\;\geqslant\;\displaystyle\frac{1}{2}\>-\>\frac{1}{2}\sqrt{\displaystyle\frac{\log n}{n}}\>-\>\displaystyle\frac{2\log\log n}{\sqrt{n\log n}}$
  127: 
  128: $\displaystyle\textup{\emph{for sufficiently large }}n\textup{\emph{, and}}$
  129: 
  130: $\displaystyle\hskip 28.45274ptp_{c}\big(Q_{n},n/2\big)\;\leqslant\;\displaystyle\frac{1}{2}\>-\>\frac{1}{2}\sqrt{\displaystyle\frac{\log n}{n}}\>+\>\displaystyle\frac{\log\log n}{2\sqrt{n\log n}}+o\left(\displaystyle\frac{\log\log n}{2\sqrt{n\log n}}\right)$
  131: 
  132: as $n\to\infty$.
  133: 
  134: Note that Theorem 1 determines the first two terms in the expansion of $p_{c}\big(Q_{n},n/2\big)$, but not even the order of the third, since it does not tell us whether or not $A$ is likely to percolate when $\lambda=0$. In Section 5 , we shall discuss how these bounds might be further improved, and explain the limitations of our method.
  135: 
  136: We next turn to more general $d$-regular graphs on $N$ vertices. As it turns out, the method of the proof of Theorem 1 can be adapted, in a slightly simpler form, to deal with a wide range of such graphs. As usual, we write $\Gamma(u)$ for the set of neighbours of a vertex $u\in V(G)$. Furthermore, for each $u\in V(G)$ and $k\in\mathbb{N}$ let us define
 1366: as required.
 1367: ∎
 1368: 
 1369: ## 7. Further questions and conjectures
 1370: 
 1371: In this section we shall briefly discuss various ways in which the work in this paper could be extended. We begin by conjecturing that the upper bound in Theorem 1 is sharp.
 1372: 
 1373: ###### Conjecture 1 .
 1374: 
 1375: $p_{c}\big(Q_{n},n/2\big)\;=\;\displaystyle\frac{1}{2}\>-\>\frac{1}{2}\sqrt{\displaystyle\frac{\log n}{n}}\>+\>\displaystyle\frac{\log\log n}{2\sqrt{n\log n}}+o\left(\displaystyle\frac{\log\log n}{2\sqrt{n\log n}}\right)$
 1376: 
 1377: as $n\to\infty$.
 1378: 
 1379: Next, recall once again the result of Cerf and Manzo [ 14 ] , that
 1380: 
 1381: $p_{c}\left([n]^{d},d\right)\>=\>o(1)$
 1382: 
  136: These extra structural assumptions are sufficient to improve the bounds on the critical probability in Theorem 1.3 even for graphs of superexponential order, and in particular for $n$-regular graphs, they even strengthen slightly the bounds from Theorem 1.2 on the order of the third term in the expansion of the critical probability.
  137: 
  138: ###### Theorem 1.5 .
  139: 
  140: Let $K\in\mathbb{N}$, let $(G_{n})_{n\in\mathbb{N}}$ be a sequence of graphs in $\mathcal{H}(K)$ such that $\delta(G_{n})\to\infty$ as $n\to\infty$ and consider the random majority bootstrap percolation process.
  141: Let $f\colon\mathbb{N}\times\mathbb{R}\to\mathbb{R}$ be a function defined as
  142: 
  143: $f(\ell,\lambda)\coloneqq\frac{1}{2}-\frac{1}{2}\sqrt{\frac{\log\ell}{\ell}}+\lambda\frac{\log\log\ell}{\sqrt{\ell\log\ell}}.$
  144: 
  145: Then
  146: 
  147: $\lim_{n\to\infty}\Phi(p,G_{n})=\left\{\begin{array}[]{c@{\quad\textup{if} \quad}l}0&p<f(\delta(G_{n}),\lambda)\quad\text{for any }\lambda<-\frac{1}{4},\\[4.30554pt]
  148: 1&p>f(\Delta(G_{n}),\lambda)\quad\text{for any }\lambda>\frac{1}{2}.\end{array}\right
[... 8239 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T13:49:32

````
command:
cd /WORK/PC-9013666; mkdir -p out/src out/runs; cat > out/src/bracket.py <<'E'
"""Rigorous finite-size bracket for p_c(Q_n, r).  All real numbers are mpmath intervals, all sizes are exact integers."""
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf
iv.dps = 60; mp.dps = 60

def I(x):
    if isinstance(x, Fr): return iv.mpf(x.numerator) / iv.mpf(x.denominator)
    return iv.mpf(x)
def lo(x): return mpf(x.a)
def hi(x): return mpf(x.b)
def pt(x): return iv.mpf([x, x])

def phi(t):
    """(1+t)log(1+t)-t for an interval t inside [-1/100, 1/100]: seven series terms plus a remainder"""
    b = max(abs(lo(t)), abs(hi(t))); assert b <= mpf(1) / 100
    s = iv.mpf(0); w = t
    for i in range(2, 9):
        w = w * t; s += (w if i % 2 == 0 else -w) / (i * (i - 1))
    rem = hi(2 * pt(b) ** 9 / 72)
    return s + iv.mpf([-rem, rem])

def logpmf(N, k, p, u):
    """enclosure of log P(Bin(N,p)=k), u = k-Np exact"""
    A = Fr(N) * p; B = Fr(N) * (1 - p)
    e = I(A) * phi(I(u / A)) + I(B) * phi(I(-u / B))
    st = iv.mpf([lo(1/I(12*N+1) - 1/I(12*k) - 1/I(12*(N-k))), hi(1/I(12*N) - 1/I(12*k+1) - 1/I(12*(N-k)+1))])
    return -e + st - iv.log(2 * iv.pi * I(k) * I(N - k) / I(N)) / 2

def tail(N, k, p, want, c=8):
    """want='lo': lower bound of P(Bin(N,p)>=k).  want='hi': upper bound.  Needs k > Np. Returns an mpf."""
    u = Fr(k) - N * p
    assert 0 < u and k < N
    q = 1 - p
    s2 = N * p * q
    sig = lo(iv.sqrt(I(s2))); y = lo(I(u)) / sig
    g = max(1, int(sig / (c * max(y, mpf(1)))))
    tau = lambda j: I((u + j + q) / ((k + j + 1) * q))
    tot = iv.mpf(0); j = 0; first = None
    while True:
        lb = logpmf(N, k + j, p, u + j); b = iv.exp(lb)
        if first is None: first = lo(lb)
        if first - hi(lb) > 14:
            if want == 'hi': tot += b / tau(j)
            break
        if want == 'lo':
            t = pt(hi(tau(j + g - 1))); assert hi(t) < 1
            tot += b * (1 - iv.exp(-g * t)) / t
        else:
            t = pt(lo(tau(j))); assert hi(t) < mpf(1) / 2
            tot += b * (1 - iv.exp(-g * (t + t * t))) / t
        j += g
    return lo(tot) if want == 'lo' else hi(tot)

def upper_ok(n, r, p, K, J, q, eta, log=None):
    """True if the certificate proves P_p(percolation) > 1/2 (Proposition F1)"""
    if not (0 < p < 1 and 2 * r <= n and K >= 2 and J >= 1 and q >= 16 and q % 4 == 0 and 0 < eta < 1): return False
    M = lambda k: (K - k) * (J + 1) + q
    if M(1) * 4 > r: return False
    def step(N, t):                                   # lower bound of P(Bin(N,p) >= t)
        if t <= 0: return mpf(1)
        u = Fr(t) - N * p
        if u > 0: return tail(N, t, p, 'lo')
        d = -u                                        # P(Bin < t) <= Var/d^2
        if d == 0: return mpf(0)
        return max(mpf(0), lo(1 - I(N * p * (1 - p) / d ** 2)))
    om = step(n - M(1), r + M(1)); k = 1; hist = [om]
    while k < K:
        N = n - M(k + 1); t = r + M(k + 1)
        if om <= 0: return False
        o = pt(om)
        x = 2 * (-iv.log(o)) / J
        if hi(x) > 1: return False
        x = pt(max(hi(x), mpf(0)))
        nu = hi((1 / (I(N - J) * o) + x + x * x) / I(eta) ** 2)
        if nu >= 1: return False
        s = int(lo((1 - I(eta)) * I(N - J) * o))
        assert 0 <= s <= N
        om = lo((1 - pt(nu)) * pt(step(N - s, t - s))); k += 1; hist.append(om)
    if log is not None: log.extend(hist)
    beta = hi(1 - pt(om))
    if not beta < 1: return False
    beta = max(beta, mpf(10) ** -50)
    if 3 * (n // q) * q < 4 * r: return False
    # log of the bound on P(vertex inactive at round K+1)
    lf = iv.log(I(n) / q) + q * iv.log(iv.mpf(2)) + I(Fr(q, 4)) * iv.log(pt(beta))
    Kp = K + 1; l = 2 * Kp + 3
    if l * 4 > n: return False
    # witness set: product_{j<l} (n-r+1-j)/(j+1) >= n^2 (n+1)^(2K')
    size = l * iv.log(I(n - r + 1 - l)) - sum((iv.log(iv.mpf(j)) for j in range(1, l + 1)), iv.mpf(0))
    if not lo(size - 2 * iv.log(I(n)) - 2 * Kp * iv.log(I(n + 1))) > 0: return False
    # 2^n * (n^l f)^(n^2) < 1/2   <=>  n log 2 + log 2 + n^2 (l log n + lf) < 0
    tot = I(n + 1) * iv.log(iv.mpf(2)) + I(n) ** 2 * (l * iv.log(I(n)) + lf)
    return bool(hi(tot) < 0)

def lower_ok(n, r, p, g1, d, ell, s):
    """True if the certificate proves P_p(percolation) < 1/2 (Proposition F2)"""
    if not (0 < p <= Fr(1, 2) and ell >= 2 and 1 <= s < g1 and d > ell and n >= 4 * ell + 6): return False
    g0 = g1 + (ell - 1) * d
    if g0 + s >= r: return False
    k = r - g0 - s
    if not Fr(k) > (n - s) * p: return False
    pi = pt(tail(n - s, k, p, 'hi')) * I(1 - p)
    lb = pt(min(mpf(0), hi(s * iv.log(I(n) * pi / I(g1 - s)))))     # log of the bound on P(0 in B_1)
    if not hi(lb) < 0: return False
    size = (ell - 1) * iv.log(I(Fr(d - ell, ell)))
    if not lo(size - iv.log(I(n)) - 4 * iv.log(I(n + 1))) > 0: return False
    PF = I(p) + pi + (ell - 1) * iv.exp((ell - 2) * iv.log(I(n)) + lb)
    ln = I(n) * (iv.log(iv.mpf(2)) + (ell - 1) * iv.log(I(n)) + lb)  # log of the bound on P(B_ell nonempty)
    if not hi(ln) < -10: return False
    return bool(hi(PF ** 2 + iv.exp(pt(max(hi(ln), mpf(-1000))))) < mpf(1) / 2)
E
cat > out/src/find.py <<'E'
"""search for certificates: python3 find.py KIND EXP  (sqrt: n=m^2,r=m=10^EXP. half: n=2*10^EXP, r=n/2)"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bracket import *
from math import isqrt
import time
kind, e = sys.argv[1], int(sys.argv[2])
if kind == 'sqrt': m = 10**e; n = m*m; r = m
else: n = 2*10**e; r = n//2
v = Fr(r)*(1-Fr(r, n))
Lam = mp.log(mpf(n)**2/r)
sv = mp.sqrt(mpf(v.numerator)/v.denominator)
ths = 1 - mp.log(2*mp.pi)/2 + mp.log(1-mpf(r)/n)/2
def pth(th):
    lam = sv*(mp.sqrt(Lam)+mpf(th)/mp.sqrt(Lam)); D = 10**(len(str(n))+12)
    return Fr(int((mpf(r)-lam)/n*D), D) if len(str(n)) < 40 else Fr(r*D//n - int(lam*(D//n)), D)
h = sv/mp.sqrt(Lam)
Jx = float(sys.argv[3]) if len(sys.argv) > 3 else 0.75
J = int(h**mpf(Jx)); eta = Fr(1, max(200, min(10**6, int(mp.sqrt(J)/ (1000 if e<40 else 10**5)))))
K0 = int(sys.argv[4]) if len(sys.argv) > 4 else 150
q = 4*int(min(J, 10**9)//4)
t0 = time.time()
def up(th):
    p = pth(th); return upper_ok(n, r, p, K0, J, q, eta)
ell = 2
while True:
    d = int(h*mpf(5)/10**4/ell) if e >= 40 else int(h/200/ell)
    if d > 2*ell and (ell-1)*mp.log(mpf(d-ell)/ell) > 5.01*mp.log(n): break
    ell += 1
    assert ell < 400
s = int(min(h/10**4, mp.sqrt(h)*1000))
def low(th):
    p = pth(th)
    x = mpf(1); g1 = int(h)           # refine g1 around h (mean-field minimum)
    return any(lower_ok(n, r, p, int(h*mpf(c)/100), d, ell, s) for c in (100, 103, 106, 97, 109))
def bis(f, a, b, tol):   # f(a) true, f(b) false
    assert f(a) and not f(b), (f(a), f(b))
    while abs(b-a) > tol:
        c = (a+b)/2
        if f(c): a = c
        else: b = c
    return a
print(kind, e, 'h', mp.nstr(h, 5), 'J', mp.nstr(mpf(J), 4), 'q', q, 'eta', eta, 'ell', ell, 'd', mp.nstr(mpf(d),4), 's', s, 'theta*', mp.nstr(ths, 8), flush=True)
a = bis(low, float(ths)+1, float(ths)-1, 2e-4); print('low side ok at theta', a, time.time()-t0, flush=True)
b = bis(up, float(ths)-1, float(a), 2e-4); print('up side ok at theta', b, time.time()-t0, flush=True)
g = [int(h*mpf(c)/100) for c in (100, 103, 106, 97, 109) if lower_ok(n, r, pth(a), int(h*mpf(c)/100), d, ell, s)][0]
pm, pp = pth(a), pth(b)
fmt = lambda x: '%d/%d' % (x.numerator, x.denominator)
json.dump(dict(name='%s_1e%d' % (kind, e), n=str(n), r=str(r), p_minus=fmt(pm), p_plus=fmt(pp),
  lower=dict(g1=str(g), d=str(d), ell=ell, s=str(s)), upper=dict(K=K0, J=str(J), q=str(q), eta=fmt(eta))),
  open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../runs/cert_%s_%d.json' % (kind, e)), 'w'))
E
for a in "sqrt 30" "sqrt 40" "sqrt 60" "sqrt 100" "sqrt 1000" "half 60"; do set -- $a; (timeout 900 python3 -I out/src/find.py $1 $2 > out/runs/find_$1_$2.log 2>&1 &) ; done; sleep 100; tail -n 5 out/runs/find_*.log
````

### TOOL RESULT  2026-12-29T13:51:12

````
==> out/runs/find_half_60.log <==
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013666/out/src/find.py", line 37, in bis
    assert f(a) and not f(b), (f(a), f(b))
           ^^^^^^^^^^^^^^^^^
AssertionError: (False, False)

==> out/runs/find_sqrt_100.log <==
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013666/out/src/find.py", line 37, in bis
    assert f(a) and not f(b), (f(a), f(b))
           ^^^^^^^^^^^^^^^^^
AssertionError: (False, False)

==> out/runs/find_sqrt_1000.log <==
sqrt 1000 h 1.2032e+498 J 3.633e+373 q 1000000000 eta 1/1000000 ell 22 d 2.735e+493 s 1096896786454448860298937458644182277793603704632620106668841776522447759038992045953129488451418972842069355626030547344851061729707129048250932325244299008307099051102875736748454759792569028219119007224975995273651353058772415363757744697298015748096 theta* 0.081061467
low side ok at theta 0.08154974804532727 3.553159236907959

==> out/runs/find_sqrt_30.log <==
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013666/out/src/find.py", line 37, in bis
    assert f(a) and not f(b), (f(a), f(b))
           ^^^^^^^^^^^^^^^^^
AssertionError: (False, False)

==> out/runs/find_sqrt_40.log <==
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013666/out/src/find.py", line 37, in bis
    assert f(a) and not f(b), (f(a), f(b))
           ^^^^^^^^^^^^^^^^^
AssertionError: (False, False)

==> out/runs/find_sqrt_60.log <==
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013666/out/src/find.py", line 37, in bis
    assert f(a) and not f(b), (f(a), f(b))
           ^^^^^^^^^^^^^^^^^
AssertionError: (False, False)
````

### TOOL CALL Bash  2026-12-29T13:51:21

````
command:
cd /WORK/PC-9013666; cat > runs/dbg.py <<'E'
import sys; sys.path.insert(0,'out/src')
from bracket import *
from math import isqrt
e=int(sys.argv[1]); m=10**e;n=m*m;r=m
Lam=mp.log(mpf(n)**2/r); sv=mp.sqrt(mpf(m)); h=sv/mp.sqrt(Lam)
lam=sv*(mp.sqrt(Lam)+mpf(1.08)/mp.sqrt(Lam)); D=10**(len(str(n))+12); p=Fr(r*D//n-int(lam*(D//n)),D)
print(float(h), float(p*n/m))
g1=int(h)
for ell in range(2,300):
    d=int(h*(mpf(5)/10**4 if e>=40 else mpf(1)/200)/ell)
    if (ell-1)*mp.log(mpf(d-ell)/ell)>5.01*mp.log(n): break
s=int(min(h/10**4,mp.sqrt(h)*1000)); g0=g1+(ell-1)*d; k=r-g0-s
print('ell',ell,'d',float(d),'s',float(s),'g0+s<r',g0+s<r,'k>mean',Fr(k)>(n-s)*p)
pi=pt(tail(n-s,k,p,'hi'))*I(1-p); print('n pi/h',float(hi(I(n)*pi/I(h.__int__()))))
lb=s*iv.log(I(n)*pi/I(g1-s)); print('lb',float(hi(lb)),'need',-float((ell-1)*mp.log(n)))
size=(ell-1)*iv.log(I(Fr(d-ell,ell))); print('size',float(lo(size-iv.log(I(n))-4*iv.log(I(n+1)))))
print('PF pieces', float(p), float(hi(pi)), float(hi((ell-1)*iv.exp((ell-2)*iv.log(I(n))+pt(hi(lb))))))
E
for e in 30 60 1000; do timeout 50 python3 -I runs/dbg.py $e; done; grep -n Error out/runs/find_*.log
````

### TOOL RESULT  2026-12-29T13:51:22

````
69465777497768.39 0.9999999999999856
ell 37 d 9387267229.0 s 6946577749.0 g0+s<r True k>mean True
n pi/h 0.3682098309398181
lb -6939647186.862267 need -4973.583800867139
size 5.88574918851319
PF pieces 9.999999999999855e-31 2.5577982188556176e-47 0.0
4.911972232906791e+28 1.0
ell 28 d 8.771378987333555e+23 s 2.2162969640611773e+17 g0+s<r True k>mean True
n pi/h 0.3674943923463043
lb -2.218617913155597e+17 need -7460.375701300708
size 17.015104073787114
PF pieces 1e-60 1.805122250954001e-92 0.0
inf 1.0
Traceback (most recent call last):
  File "/WORK/PC-9013666/runs/dbg.py", line 13, in <module>
    print('ell',ell,'d',float(d),'s',float(s),'g0+s<r',g0+s<r,'k>mean',Fr(k)>(n-s)*p)
                        ^^^^^^^^
OverflowError: int too large to convert to float
out/runs/find_half_60.log:10:AssertionError: (False, False)
out/runs/find_sqrt_100.log:10:AssertionError: (False, False)
out/runs/find_sqrt_30.log:10:AssertionError: (False, False)
out/runs/find_sqrt_40.log:10:AssertionError: (False, False)
out/runs/find_sqrt_60.log:10:AssertionError: (False, False)
````

## ASSISTANT  2026-12-29T13:51:27

The lower-side certificates already work for every size I tried. The upper-side check rejects the mid-range sizes, so I'm looking at where that recursion stops.

### TOOL CALL Bash  2026-12-29T13:51:31

````
command:
cd /WORK/PC-9013666; cat > runs/dbg2.py <<'E'
import sys; sys.path.insert(0,'out/src')
from bracket import *
import time
e=int(sys.argv[1]); th=float(sys.argv[2]); K=int(sys.argv[3]); m=10**e;n=m*m;r=m
Lam=mp.log(mpf(n)**2/r); sv=mp.sqrt(mpf(m)); h=sv/mp.sqrt(Lam)
lam=sv*(mp.sqrt(Lam)+mpf(th)/mp.sqrt(Lam)); D=10**(len(str(n))+12); p=Fr(r*D//n-int(lam*(D//n)),D)
J=int(h**mpf(.75)); eta=Fr(1,max(200,min(10**6,int(mp.sqrt(J)/(1000 if e<40 else 10**5)))))
H=[]; t=time.time(); ok=upper_ok(n,r,p,K,J,4*int(min(J,10**9)//4),eta,H)
print(e,K,ok,'eta',eta,'KJ/h',mp.nstr(K*mpf(J)/h,4),'t',round(time.time()-t,1))
print([mp.nstr(x*n/h,4) if x<.5/1 else '1-'+mp.nstr(1-x,3) for x in H][:3],[mp.nstr(x*n/h,4) if x<.5 else '1-'+mp.nstr(1-x,3) for x in H][-6:],len(H))
E
for a in "30 -0.9 12" "60 -0.9 12" "60 -0.9 150" "1000 -0.9 150"; do timeout 60 python3 -I runs/dbg2.py $a & done; wait; head -c 600 out/runs/find_sqrt_60.log
````

### TOOL RESULT  2026-12-29T13:51:31

````
30 12 True eta 1/200 KJ/h 0.004157 t 0.2
['0.9751', '2.568', '12.38'] ['1-3.47e-15', '1-1.15e-20', '1-3.83e-26', '1-1.27e-31', '1-4.24e-37', '1-1.41e-42'] 12
60 12 True eta 1/574408 KJ/h 8.061e-7 t 0.2
['0.98', '2.609', '13.21'] ['1-1.67e-27', '1-3.33e-37', '1-6.66e-47', '1-1.33e-56', '1-7.78e-62', '1-7.78e-62'] 12
[1]   Done                    timeout 60 python3 -I runs/dbg2.py $a
[2]   Done                    timeout 60 python3 -I runs/dbg2.py $a
60 150 False eta 1/574408 KJ/h 1.008e-5 t 0.2
['0.98', '2.609', '13.21'] ['1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62'] 150
[3]-  Done                    timeout 60 python3 -I runs/dbg2.py $a
1000 150 True eta 1/1000000 KJ/h 4.529e-123 t 0.5
['0.9812', '2.617', '13.43'] ['1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62'] 150
[4]+  Done                    timeout 60 python3 -I runs/dbg2.py $a
sqrt 60 h 4.912e+28 J 3.299e+21 q 1000000000 eta 1/574408 ell 28 d 8.771e+23 s 221629696406117714 theta* 0.081061467
low side ok at theta 0.08045111523282727 2.73125958442688
Traceback (most recent call last):
  File "/WORK/PC-9013666/out/src/find.py", line 45, in <module>
    b = bis(up, float(ths)-1, float(a), 2e-4); print('up side ok at theta', b, time.time()-t0, flush=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013666/out/src/find.py", line 37, in bis
    assert f(a) and not f(b), (f(a), f
````

## ASSISTANT  2026-12-29T13:51:38

The cause is the witness radius. With K = 150 rounds, the fixed choice l = 2K'+3 leaves too little room against l!. I'm making l a certificate parameter and rerunning the searches in parallel.

### TOOL CALL Bash  2026-12-29T13:51:43

````
command:
cd /WORK/PC-9013666; python3 - <<'E'
p='out/src/bracket.py'; t=open(p).read()
t=t.replace("def upper_ok(n, r, p, K, J, q, eta, log=None):","def upper_ok(n, r, p, K, J, q, eta, l, log=None):")
t=t.replace("Kp = K + 1; l = 2 * Kp + 3\n    if l * 4 > n: return False","Kp = K + 1\n    if not 1 <= l <= n // 4: return False")
open(p,'w').write(t)
p='out/src/find.py'; t=open(p).read()
t=t.replace("t0 = time.time()\n","""t0 = time.time()
l = 2*K0+5
while (l*mp.log(mpf(n-r-l)) - mp.loggamma(l+1) - (2*K0+4.01)*mp.log(mpf(n+1))) < 1: l += 1
""",1)
t=t.replace("J, q, eta)\nell","J, q, eta, l)\nell").replace("eta=fmt(eta))","eta=fmt(eta), l=l)").replace("K0 = int(sys.argv[4]) if len(sys.argv) > 4 else 150","K0 = int(sys.argv[4]) if len(sys.argv) > 4 else 200")
open(p,'w').write(t)
E
grep -n "eta, l" out/src/*.py
run(){ timeout 100 python3 -I out/src/find.py $1 $2 $3 $4 > out/runs/find_$1_$2.log 2>&1; }
run sqrt 20 0.7 60 & run sqrt 25 0.7 100 & run sqrt 30 0.7 & run sqrt 40 & run sqrt 60 & run sqrt 100 & run sqrt 300 & run sqrt 1000 & run half 40 & run half 60 & run half 200 & wait
for f in out/runs/find_*.log; do echo "$f: $(grep -o 'theta\*.*' $f) $(grep -o 'ok at.*' $f | tr '\n' ' ') $(grep Err $f)"; done; ls -la out/runs
````

### TOOL RESULT  2026-12-29T13:53:23

````
out/src/bracket.py:54:def upper_ok(n, r, p, K, J, q, eta, l, log=None):
out/src/find.py:26:    p = pth(th); return upper_ok(n, r, p, K0, J, q, eta, l)
[1]   Exit 1                  run sqrt 20 0.7 60
[2]   Done                    run sqrt 25 0.7 100
[3]   Done                    run sqrt 30 0.7
[4]   Done                    run sqrt 40
[5]   Done                    run sqrt 60
[6]   Done                    run sqrt 100
[7]   Done                    run sqrt 300
[9]   Done                    run half 40
[10]-  Done                    run half 60
[11]+  Done                    run half 200
[8]+  Exit 124                run sqrt 1000
out/runs/find_half_200.log: theta* -0.26551212 ok at theta -0.26612247504714537 2.891406774520874 ok at theta -0.26722043730739165 58.08088731765747  
out/runs/find_half_40.log: theta* -0.26551212 ok at theta -0.27063907660964537 2.3610260486602783 ok at theta -0.27914018907073546 64.598717212677  
out/runs/find_half_60.log: theta* -0.26551212 ok at theta -0.26880802192214537 2.2775206565856934 ok at theta -0.26990303375247526 53.76191210746765  
out/runs/find_sqrt_100.log: theta* 0.081061467 ok at theta 0.08093939648282727 3.054590940475464 ok at theta 0.07971884236943921 61.05333113670349  
out/runs/find_sqrt_1000.log: theta* 0.081061467 ok at theta 0.08154974804532727 3.5730631351470947  
out/runs/find_sqrt_20.log: theta* 0.081061467 ok at theta 0.15625677929532727 1.9055330753326416 ok at theta', b, time.time()-t0, flush=True)  AssertionError: (False, False)
out/runs/find_sqrt_25.log: theta* 0.081061467 ok at theta 0.08350287304532727 1.4456195831298828 ok at theta -0.023569420713065073 48.62357759475708  
out/runs/find_sqrt_30.log: theta* 0.081061467 ok at theta 0.08374701367032727 1.468672752380371 ok at theta 0.06661127434385022 72.75797462463379  
out/runs/find_sqrt_300.log: theta* 0.081061467 ok at theta 0.08130560742032727 1.4879627227783203 ok at theta 0.08020670638692579 67.18291592597961  
out/runs/find_sqrt_40.log: theta* 0.081061467 ok at theta 0.07984076367032727 2.6957478523254395 ok at theta 0.07191587911260328 63.73030114173889  
out/runs/find_sqrt_60.log: theta* 0.081061467 ok at theta 0.08045111523282727 2.775697708129883 ok at theta 0.07923115716588697 58.23232316970825  
total 100
drwxrwxr-x 2 user user 4096 Dec 29 13:52 .
drwxrwxr-x 4 user user 4096 Dec 29 13:49 ..
-rw-rw-r-- 1 user user 1564 Dec 29 13:52 cert_half_200.json
-rw-rw-r-- 1 user user  552 Dec 29 13:52 cert_half_40.json
-rw-rw-r-- 1 user user  705 Dec 29 13:52 cert_half_60.json
-rw-rw-r-- 1 user user 1300 Dec 29 13:52 cert_sqrt_100.json
-rw-rw-r-- 1 user user 9645 Dec 29 13:51 cert_sqrt_1000.json
-rw-rw-r-- 1 user user  509 Dec 29 13:52 cert_sqrt_25.json
-rw-rw-r-- 1 user user  564 Dec 29 13:52 cert_sqrt_30.json
-rw-rw-r-- 1 user user 3061 Dec 29 13:52 cert_sqrt_300.json
-rw-rw-r-- 1 user user  668 Dec 29 13:52 cert_sqrt_40.json
-rw-rw-r-- 1 user user  886 Dec 29 13:52 cert_sqrt_60.json
-rw-rw-r-- 1 user user  274 Dec 29 13:52 find_half_200.log
-rw-rw-r-- 1 user user  228 Dec 29 13:52 find_half_40.log
-rw-rw-r-- 1 user user  237 Dec 29 13:52 find_half_60.log
-rw-rw-r-- 1 user user  246 Dec 29 13:52 find_sqrt_100.log
-rw-rw-r-- 1 user user  419 Dec 29 13:51 find_sqrt_1000.log
-rw-rw-r-- 1 user user  646 Dec 29 13:51 find_sqrt_20.log
-rw-rw-r-- 1 user user  221 Dec 29 13:52 find_sqrt_25.log
-rw-rw-r-- 1 user user  222 Dec 29 13:52 find_sqrt_30.log
-rw-rw-r-- 1 user user  301 Dec 29 13:52 find_sqrt_300.log
-rw-rw-r-- 1 user user  228 Dec 29 13:52 find_sqrt_40.log
-rw-rw-r-- 1 user user  234 Dec 29 13:52 find_sqrt_60.log
````

### TOOL CALL Bash  2026-12-29T13:53:48

````
command:
cd /WORK/PC-9013666; python3 - <<'E'
p='out/src/find.py'; t=open(p).read()
t=t.replace("else: n = 2*10**e; r = n//2","elif kind == 'half': n = 2*10**e; r = n//2\nelif kind == 'fifth': n = 5*10**e; r = 10**e\nelse: n = 10**e; r = 10**(3*e//10)     # kind 'low'")
t=t.replace("(sqrt: n=m^2,r=m=10^EXP. half: n=2*10^EXP, r=n/2)","[J_exponent K width]\nsqrt: n=m^2, r=m=10^EXP. half: n=2*10^EXP, r=n/2. fifth: n=5*10^EXP, r=n/5. low: n=10^EXP, r=n^0.3")
t=t.replace("float(ths)+1, float(ths)-1","float(ths)+W, float(ths)-W").replace("float(ths)-1, float(a)","float(ths)-W, float(a)")
t=t.replace("h = sv/mp.sqrt(Lam)\n","h = sv/mp.sqrt(Lam)\nW = float(sys.argv[5]) if len(sys.argv) > 5 else 0.05\n")
open(p,'w').write(t)
E
run(){ timeout 100 python3 -I out/src/find.py $1 $2 $3 $4 $5 > out/runs/find_$1_$2.log 2>&1; }
time (run sqrt 1000 0.75 200 0.01 & run sqrt 30 0.7 200 0.05 & run fifth 60 0.75 200 0.03 & run low 200 0.75 200 0.03 & wait)
for f in out/runs/find_{sqrt_1000,sqrt_30,fifth_60,low_200}.log; do echo "$f: $(grep -o 'theta\*.*' $f) $(grep -o 'ok at.*' $f | tr '\n' ' ') $(grep Err $f)"; done
python3 -I /TOOLS/list_issues.py PC-9013666; date -u
P=/TOOLS/read_paper.py; python3 -I $P 2611.33087 --lines 1197-1300 | cut -c1-500
````

### TOOL RESULT  2026-12-29T13:55:29

````
real	1m40.008s
user	4m43.823s
sys	0m0.101s
out/runs/find_sqrt_1000.log: theta* 0.081061467 ok at theta 0.08153021679532726 2.3085858821868896  
out/runs/find_sqrt_30.log: theta* 0.081061467 ok at theta 0.08379584179532726 1.2542290687561035 ok at theta 0.06669836865079601 74.73476362228394  
out/runs/find_fifth_60.log: theta* -0.030510309 ok at theta -0.03343999636177762 1.3871161937713623 ok at theta -0.034603173852012 52.80354857444763  
out/runs/find_low_200.log: theta* 0.081061467 ok at theta 0.08094427929532727 1.9399092197418213 ok at theta 0.07989371166837414 55.663161754608154  
0 issue(s) name PC-9013666
Tue Dec 29 13:55:29 UTC 2026
 1197: ###### Lemma 4.4 (Local filling) .
 1198: 
 1199: Fix $p_{-}\in(0,1/2)$ and $\alpha>0$. Let $p\in[p_{-},1/2]$, $s=k+\ell$,
 1200: $k\geq\alpha s$, $N=2k+\ell$ and $V=Np(1-p)$. Consider a torus of side
 1201: at least three, or a box of side lengths at least two with exterior
 1202: seeds, in each case with threshold $k$ and $\ell$ private bits per
 1203: site. There are constants
 1204: $C_{b},c>0$, depending only on $p_{-},\alpha$, such that if $s$ is large
 1205: and $k\leq Np+\sqrt{V(\log s-C_{b})}$, then for some
 1206: $t=O(\log\log\log s)$ with $t\leq H(s)+O(1)$,
 1207: 
 1208: $\sup_{x}\mathbb{P}_{p}(x\text{ is healthy at time }t)\leq e^{-c(\log s)^{3}}.$
 1209: 
 1210: (4.6)
 1211: 
 1212: In particular the hypothesis holds if $\Delta\leq\sqrt{ps(\log s-C_{b})}$.
 1213: 
 1214: $0$ $e_{1}$ $e_{2}$ $2e_{1}$ $e_{1}+e_{2}$ $2e_{2}$ One seed shared by two tests $w$ initially infected infected in a later round Two disjoint sources of support
 1215: Figure 9: Both children of the root use the seed at $e_{1}+e_{2}$. Along
 1216: outward paths a grandchild contributes to the tests of at most
 1217: $2\kappa$ children, by ( 2.1 ). On the right, a site with
 1218: threshold four has two initially infected children. Two more children
 1219: that were initially healthy bring it to its threshold.
 1220: 
 1221: ###### Proof.
 1222: 
 1223: Write $L=\log s$, $a=\sqrt{V/L}$ and
 1224: $r_{0}=\lfloor Np+\sqrt{V(L-C_{b})}\rfloor\geq k$. The last assertion
 1225: of the lemma follows from $\Delta=k-Np$ and the identity $V=ps+p\Delta$
 1226: in ( 4.5 ).
 1227: 
 1228: A child lies on the next sphere about a fixed root $x$, using ambient
 1229: distance on a box. At a site $v$ let $Z_{b}(v)$ count its initially
 1230: healthy updating children $w$ for which the private bits and the
 1231: initially infected children of $w$ together supply at least $r_{0}-b$.
 1232: Exterior seeds count toward initial support. For integers
 1233: $0=b_{0}\leq b_{1}\leq\cdots\leq b_{T}$, impose the tests
 1234: 
 1235: $Z_{b_{i-1}}(v)\geq b_{i}\qquad(1\leq i\leq T,\ \ v\in S(x,T-i)\text{ an updating site}).$
 1236: 
 1237: (4.7)
 1238: 
 1239: If the tests pass, each tested vertex has at least $b_{i}$ initially
 1240: healthy children infected by round $i$. Indeed, a counted child has
 1241: $r_{0}-b_{i-1}$ initial units of support. The preceding test supplies
 1242: $b_{i-1}$ further children, all initially healthy, so it reaches
 1243: threshold $k$ (Figure 9 ). For $i=1$ no further children
 1244: are needed. Each child’s health and private bits enter only its own
 1245: indicator. Any grandchild bit enters at most $2\kappa$ child tests,
 1246: by ( 2.1 ) applied from that grandchild. Thus if the target
 1247: in each test is at most a fixed fraction $1-\eta$ of its mean and
 1248: every mean is at least $c_{0}a$, ( 2.2 ) bounds the total
 1249: probability of a failed test by $(2k+1)^{T}e^{-c_{1}a}$.
 1250: 
 1251: For $T=O(\log\log\log s)$, a child’s outward and private support has
 1252: law $\operatorname{Bin}(N-j,p)$ where $0\leq j\leq\kappa T$. Write $V_{j}=(N-j)pq$.
 1253: At $b=\lfloor a\theta\rfloor$ the standardized excess satisfies
 1254: 
 1255: $\frac{r_{0}-b-(N-j)p}{\sqrt{V_{j}}}=\sqrt{L-C_{b}}-\frac{\theta}{\sqrt{L}}+O\!\left(\frac{T+1}{\sqrt{s}}+\frac{T\sqrt{L}}{s}\right).$
 1256: 
 1257: Unifo
[... 2515 more characters cut ...]
````

## ASSISTANT  2026-12-29T13:55:49

Everything is bracketed except m = 10^1000, which needs a tighter search window. I'm doing that now while writing the self-contained checker.

### TOOL CALL Bash  2026-12-29T13:56:42

````
command:
cd /WORK/PC-9013666; (timeout 100 python3 -I out/src/find.py sqrt 1000 0.75 200 0.0008 > out/runs/find_sqrt_1000.log 2>&1 &)
cat > runs/head.py <<'E'
#!/usr/bin/env python3
"""Checker for the third term of p_c(Q_n, r).  Run: python3 -I verify.py  (from inside out/).  Needs mpmath and numpy.
Part A checks the finite certificates of certificate.json with interval arithmetic (Propositions F1 and F2 of proof.md).
Part B checks the combinatorial lemmas exactly on small cubes.  Limits n -> infinity rest on the written proof."""
import json, os, random, sys, time
from itertools import combinations
import numpy as np
E
cat > runs/tail.py <<'E'

# ---------------------------------------------------------------- Part A: certificates
def theta(n, r, p):
    """enclosure of sqrt(Lam)*(lam/sqrt(v)-sqrt(Lam)), lam=r-np, v=r(1-r/n), Lam=log(n^2/r)"""
    L = iv.sqrt(iv.log(I(Fr(n * n, r))))
    return L * (I(Fr(r) - n * p) / iv.sqrt(I(Fr(r) * (1 - Fr(r, n)))) - L)

def theta_star(n, r):
    return 1 - iv.log(2 * iv.pi) / 2 + iv.log(I(1 - Fr(r, n))) / 2

def delta_e(n, r, p):
    """enclosure of e*n*(1-p)*P(Bin(n,p)>=r)*z/sigma, where z/sigma=(r-np)/(np(1-p))"""
    P = iv.mpf([tail(n, r, p, 'lo'), tail(n, r, p, 'hi')])
    return iv.exp(iv.mpf(1)) * n * I(1 - p) * P * I((Fr(r) - n * p) / (n * p * (1 - p)))

# name: printed enclosure of theta_c, defined by p_c = r/n - (sqrt(v)/n)(sqrt(Lam) + theta_c/sqrt(Lam))
PRINTED = __PRINTED__

def frac(s):
    a, b = s.split('/'); return Fr(int(a), int(b))

def load():
    sys.set_int_max_str_digits(0)
    with open('certificate.json') as f: return json.load(f)

def check_cert(c):
    n, r = int(c['n']), int(c['r']); pm, pp = frac(c['p_minus']), frac(c['p_plus'])
    lw, up = c['lower'], c['upper']
    args_l = (int(lw['g1']), int(lw['d']), int(lw['ell']), int(lw['s']))
    args_u = (int(up['K']), int(up['J']), int(up['q']), frac(up['eta']), int(up['l']))
    ok = pm < pp and lower_ok(n, r, pm, *args_l) and upper_ok(n, r, pp, *args_u)
    # theta is decreasing in p, so p_minus <= p_c <= p_plus gives theta(p_plus) <= theta_c <= theta(p_minus)
    a, b = lo(theta(n, r, pp)), hi(theta(n, r, pm))
    return ok, a, b, (n, r, pm, pp, args_l, args_u)

def inside(a, b, printed):
    A, B = Fr(printed[0]), Fr(printed[1])
    return lo(I(A)) <= hi(I(A)) <= a and b <= lo(I(B))

# ---------------------------------------------------------------- tests of the enclosure functions
def test_enclosures(rng):
    ok = True
    with mp.workdps(90):
        ts = [mpf(1) / 100, -mpf(1) / 100, mpf(0)] + [mpf(rng.choice([-1, 1])) * mpf(10) ** (-rng.uniform(2, 40)) for _ in range(300)]
        for t in ts:
            t = mpf(mp.nstr(t, 30))
            e = phi(iv.mpf([t, t])); v = (1 + t) * mp.log1p(t) - t
            ok &= bool(lo(e) - mpf(10) ** -70 <= v <= hi(e) + mpf(10) ** -70)
        for _ in range(12):
            N = rng.randrange(4 * 10 ** 6, 10 ** 7); p = Fr(rng.randrange(150, 851), 1000)
            sig = float(N * p * (1 - p)) ** .5
            k = int(N * p) + 1 + int(rng.choice([0, rng.uniform(0, 1), rng.uniform(1, 6)]) * sig)
            P = mpf(p.numerator) / p.denominator
            b = mp.exp(mp.loggamma(N + 1) - mp.loggamma(k + 1) - mp.loggamma(N - k + 1) + k * mp.log(P) + (N - k) * mp.log(1 - P))
            s = mpf(0); j = k; rho = P / (1 - P)
            with mp.workdps(30):
                while b > s * mpf(10) ** -12: s += b; b = b * (N - j) / (j + 1) * rho; j += 1
            a, c = tail(N, k, p, 'lo'), tail(N, k, p, 'hi')
            ok &= bool(a <= s * (1 + mpf(10) ** -9) and s * (1 - mpf(10) ** -9) <= c and c - a < s * mpf('0.12'))
    return ok

# ---------------------------------------------------------------- Part B: exact checks on Q_4 (all 65536 initial sets)
class Cube4:
    def __init__(self):
        self.n = 4; self.size = 1 << 16
        cfg = np.arange(self.size, dtype=np.uint32)
        self.A = [((cfg >> v) & 1).astype(bool) for v in range(16)]
        self.wt = sum(a.astype(np.int64) for a in self.A)
        self.memo = {}
    def W(self, k, t, v, D):
        if k == 0: return np.zeros(self.size, bool)
        key = (k, t, v, D)
        if key not in self.memo:
            c = np.zeros(self.size, np.int8)
            for i in D: c += self.A[v ^ (1 << i)] | self.W(k - 1, t, v ^ (1 << i), tuple(x for x in D if x != i))
            self.memo[key] = c >= t
        return self.memo[key]
    def P(self, ev, p):
        """exact probability (Fraction) of an event given as a boolean array, or the mean of an integer array"""
        w = np.bincount(self.wt, weights=ev.astype(np.float64), minlength=17)      # integers below 2^53, exact
        return sum(int(x) * p ** j * (1 - p) ** (16 - j) for j, x in enumerate(w))
    def process(self, t, K):
        cur = self.A; out = [cur]
        for _ in range(K):
            cur = [cur[v] | (sum(cur[v ^ (1 << i)].astype(np.int8) for i in range(4)) >= t) for v in range(16)]; out.append(cur)
        return out

def binom_tail(N, k, p):
    from math import comb
    return sum(comb(N, j) * p ** j * (1 - p) ** (N - j) for j in range(max(k, 0), N + 1))

def test_upward():
    C = Cube4(); full = (0, 1, 2, 3); ok = True; ctl = False; cnt = 0
    ps = [Fr(1, 10), Fr(3, 10), Fr(1, 2)]
    for t in range(1, 5):
        true = C.process(t, 4)
        for k in range(1, 5):
            for m in range(1, 5):
                for D in combinations(full, m):
                    w = C.W(k, t, 0, D)
                    ok &= not np.any(w & ~true[k][0]); cnt += 1                         # Lemma 2(a)
                    for g in range(1, m + 1):
                        for G in combinations(D, g):
                            rest = tuple(x for x in D if x not in G)
                            ok &= not np.any(w & ~C.W(k, t - g, 0, rest)); cnt += 1      # Lemma 2(c)
                            ctl |= bool(np.any(w & ~C.W(k, t, 0, rest)))                 # control: threshold not lowered
    for t in range(1, 5):
        for k in range(0, 4):
            ch = [C.W(k, t, 1 << i, tuple(x for x in full if x != i)) for i in full]
            S = sum(c.astype(np.int64) for c in ch); W1 = C.W(k + 1, t, 0, full)
            for p in ps:
                g1 = C.P(C.W(k, t - 1, 0, (0, 1)), p) if k else Fr(0)                    # w_k(N-2, t-1)
                ok &= C.P(S * (S - 1), p) <= 12 * g1 ** 2; cnt += 1                      # second moment in Lemma 4
                for s0 in range(0, 5):                                                  # Lemma 3
                    ok &= C.P(W1, p) >= C.P(S >= s0, p) * binom_tail(4 - s0, t - s0, p); cnt += 1
                for i, j in combinations(full, 2):                                      # Lemma 2(d)
                    R = tuple(x for x in full if x not in (i, j))
                    a, b = C.W(k, t, 1 << i, R), C.W(k, t, 1 << j, R)
                    ok &= C.P(a & b, p) == C.P(a, p) * C.P(b, p); cnt += 1
    for c in range(1, 5):                                                               # Lemma 6
        H = [~C.A[1 << i] & (sum(C.A[(1 << i) ^ (1 << j)].astype(np.int8) for j in full) >= c) for i in full]
        for s in range(1, 5):
            for J in combinations(full, s):
                ev = np.logical_and.reduce([H[i] for i in J])
                for p in ps: ok &= C.P(ev, p) <= ((1 - p) * binom_tail(4 - s, c - s, p)) ** s; cnt += 1
    return ok, ctl, cnt

# ---------------------------------------------------------------- layered closed set and witness counts on Q_8..Q_10
def nb(x, n):
    idx = np.arange(1 << n); return sum(x[idx ^ (1 << i)].astype(np.int64) for i in range(n))

def outward(y, layers, n):
    """sizes of T_0={y}, T_{j+1}= neighbours of T_j at distance j+1 from y that lie in layers[j]"""
    T = {y}; out = []
    for j, L in enumerate(layers):
        T = {u ^ (1 << i) for u in T for i in range(n) if bin((u ^ (1 << i)) ^ y).count('1') == j + 1 and L[u ^ (1 << i)]}
        out.append(len(T))
    return out

def test_layers(seed, trials=700):
    rng = np.random.default_rng(seed); ok = True; closed = 0; ctl = False; wit = 0; stab = 0
    for _ in range(trials):
        n = int(rng.integers(8, 11)); p = rng.uniform(.05, .45); A = rng.random(1 << n) < p
        r = int(rng.integers(3, n)); g1 = int(rng.integers(1, 4)); d = int(rng.integers(1, 4)); ell = int(rng.integers(2, 5))
        for g0 in (g1 + (ell - 1) * d, g1 - 1 + (ell - 1) * (d - 1), max(0, g1 - 2)):
            H = ~A & (nb(A, n) >= r - g0); B = [nb(H, n) >= g1]
            for _j in range(ell - 1): B.append(nb(B[-1], n) >= d)
            ys = np.flatnonzero(B[ell - 1])
            if len(ys):                                                                 # Lemma 7: layered witnesses
                T = outward(int(ys[0]), [B[ell - 2 - j] for j in range(ell - 1)], n); lb = Fr(1)
                for j, sz in enumerate(T): lb = lb * max(d - j, 0) / (j + 1); ok &= sz >= lb
                wit += 1; continue
            F = A | H
            for b in B[:-1]: F = F | b
            isclosed = not np.any(~F & (nb(F, n) >= r))
            if g0 >= g1 - 1 + (ell - 1) * (d - 1): ok &= isclosed; closed += 1           # Lemma 8
            elif not isclosed: ctl = True                                               # control: gap too small
        X = [A]
        for _j in range(6): X.append(X[-1] | (nb(X[-1], n) >= r))
        for l in (1, 2, 3):                                                             # Lemma 5: inactive witnesses
            ys = np.flatnonzero(~X[2 + l])
            if len(ys):
                T = outward(int(ys[0]), [~X[2 + l - 1 - j] for j in range(l)], n); lb = Fr(1)
                for j, sz in enumerate(T): lb = lb * max(n - r + 1 - j, 0) / (j + 1); ok &= sz >= lb
                stab += 1
    return ok and closed > 100 and wit > 100 and stab > 100, ctl, (closed, wit, stab)

# ----------------------------------------------------------------
def main():
    t0 = time.time(); rng = random.Random(9013666); res = {}
    C_lo, C_hi = '-0.08106146679532726', '-0.08106146679532725'
    Cst = iv.log(2 * iv.pi) / 2 - 1
    okC = lo(I(Fr(C_lo))) < lo(Cst) and hi(Cst) < hi(I(Fr(C_hi)))
    print('constant C = -(1-log(2 pi)/2) lies in [%s, %s]: %s' % (C_lo, C_hi, okC))
    enc = test_enclosures(rng); print('enclosure functions against 90 digit values and direct sums:', enc)
    certs = {c['name']: c for c in load()}; assert set(certs) == set(PRINTED)
    good = {}; dist = {}; crit = {}; keep = {}
    for name in PRINTED:
        ok, a, b, data = check_cert(certs[name]); keep[name] = data
        good[name] = bool(ok and inside(a, b, PRINTED[name]))
        n, r, pm, pp = data[:4]; ts = theta_star(n, r)
        dist[name] = max(abs(a - hi(ts)), abs(b - lo(ts)), abs(a - lo(ts)), abs(b - hi(ts)))
        em, ep = delta_e(n, r, pm), delta_e(n, r, pp); crit[name] = (lo(em), hi(ep))
        print('%-10s theta_c in [%s, %s]  limit value %s  e*delta(p-)=%s  e*delta(p+)=%s  %s'
              % ((name,) + PRINTED[name] + (mp.nstr(mpf(ts.mid), 7), mp.nstr(mpf(em.mid), 5), mp.nstr(mpf(ep.mid), 5), 'ok' if good[name] else 'FAILED')), flush=True)
    # negative controls: exchanged densities must be rejected by both checks
    neg = True
    for name in ('sqrt_1e30', 'half_1e60'):
        n, r, pm, pp, al, au = keep[name]
        neg &= not lower_ok(n, r, pp, *al) and not upper_ok(n, r, pm, *au)
    print('negative control, exchanged densities rejected:', neg)
    up, c1, cnt = test_upward(); print('exact lemma checks on Q_4: %s (%d checks), control with unlowered threshold fails: %s' % (up, cnt, c1))
    lay, c2, cc = test_layers(1); print('closed sets, layer witnesses, inactive witnesses on Q_8..Q_10: %s %s, control with a small gap fails: %s' % (lay, cc, c2))
    base = enc and neg and up and c1 and lay and c2
    sq = [x for x in PRINTED if x.startswith('sqrt')]
    # D_m/b_m = -theta_c*sqrt(1-1/m)
    ds = {}
    for x in sq:
        m = keep[x][1]; f = iv.sqrt(I(1 - Fr(1, m))); A, B = PRINTED[x]
        w = -iv.mpf([lo(I(Fr(A))), hi(I(Fr(B)))]) * f; ds[x] = w
    lim = {'sqrt_1e30': '0.015', 'sqrt_1e40': '0.0095', 'sqrt_1e60': '0.002', 'sqrt_1e100': '0.0015', 'sqrt_1e300': '0.001', 'sqrt_1e1000': '0.0009'}
    near = all(dist[x] < mpf(lim[x]) for x in sq)
    line = lambda i, ok, s: print('CLAIM %d: %s  %s' % (i, 'PASS' if ok else 'FAIL', s))
    res[1] = okC and near and base and all(good[x] for x in sq)
    line(1, res[1], 'tested: digits of C, and theta_c is within ' + ', '.join(lim[x] for x in sq) + ' of -C at m = ' + ', '.join(x[5:] for x in sq) + '. The limit m -> infinity rests on proof.md, Theorem 1.')
    res[2] = base and good['low_1e200'] and good['fifth_1e60'] and dist['low_1e200'] < mpf('0.0013') and dist['fifth_1e60'] < mpf('0.0045')
    line(2, res[2], 'tested: theta_c within 0.0013 and 0.0045 of theta* at (n,r) = (1e200,1e60) and (5e60,1e60), and the lemmas on small cubes. The limit rests on proof.md, Theorem 2.')
    res[3] = base and all(good.values()) and all(a < 1 + mpf('0.02') and b > 1 - mpf('0.02') and a < b for a, b in crit.values()) and all(abs(crit[x][i] - 1) < mpf('0.02') for x in crit for i in (0, 1))
    line(3, res[3], 'tested: e*delta is within 0.02 of 1 at both certified densities in every case. The sharp criterion delta = 1/e in the limit rests on proof.md, Theorem 3.')
    res[4] = base and all(good[x] and hi(ds[x]) < 0 for x in sq)
    line(4, res[4], 'tested completely, given Propositions F1 and F2: the printed enclosures of theta_c, and D_m < 0, at m = ' + ', '.join(x[5:] for x in sq) + '.')
    hf = [x for x in PRINTED if x.startswith('half')]
    # majority form: p_c = 1/2 - sqrt(log n/n)/2 - kappa/sqrt(n log n), kappa -> (2-log 2pi)/4
    ks = []
    for x in hf:
        n, r, pm, pp = keep[x][:4]; ln = iv.log(I(n)); k = [(I(Fr(1, 2) - q) * iv.sqrt(I(n)) - iv.sqrt(ln) / 2) * iv.sqrt(ln) for q in (pp, pm)]
        ks.append((lo(k[0]), hi(k[1])))
    KP = __KP__
    kl = (2 - iv.log(2 * iv.pi)) / 4
    res[5] = base and all(good[x] for x in hf) and all(inside(a, b, KP[x]) for x, (a, b) in zip(hf, ks)) and lo(kl) > mpf('0.0405307') and hi(kl) < mpf('0.0405308')
    line(5, res[5], 'tested: kappa enclosures ' + ', '.join('%s: [%s, %s]' % ((x[5:],) + KP[x]) for x in hf) + ' for r = n/2, limit value in [0.0405307, 0.0405308]. The limit rests on proof.md, Corollary 4.')
    print('time %.0f s' % (time.time() - t0)); return 0 if all(res.values()) else 1

if __name__ == '__main__':
    sys.exit(main())
E
cat > runs/build.py <<'E'
import json,re,glob,sys
sys.path.insert(0,'out/src'); sys.set_int_max_str_digits(0)
from bracket import *
from math import floor,ceil
exec(re.search(r"def theta\(.*?\n\ndef theta_star",open('runs/tail.py').read(),re.S).group(0).replace("def theta_star",""))
order=['sqrt_1e30','sqrt_1e40','sqrt_1e60','sqrt_1e100','sqrt_1e300','sqrt_1e1000','fifth_1e60','low_1e200','half_1e40','half_1e60','half_1e200']
fr=lambda s:Fr(*map(int,s.split('/')))
C=[];P={};KP={}
for o in order:
    k,e=o.split('_1e'); c=json.load(open(f'out/runs/cert_{k}_{e}.json')); C.append(c); n,r=int(c['n']),int(c['r'])
    down=lambda x:'%.5f'%(floor(x*10**5)/1e5); up=lambda x:'%.5f'%(ceil(x*10**5)/1e5)
    P[o]=(down(lo(theta(n,r,fr(c['p_plus'])))),up(hi(theta(n,r,fr(c['p_minus'])))))
    if k=='half':
        ln=iv.log(I(n)); q=[(I(Fr(1,2)-fr(c[x]))*iv.sqrt(I(n))-iv.sqrt(ln)/2)*iv.sqrt(ln) for x in('p_plus','p_minus')]
        KP[o]=(down(lo(q[0])),up(hi(q[1])))
json.dump(C,open('out/certificate.json','w'),indent=0)
b=open('out/src/bracket.py').read(); h=open('runs/head.py').read(); t=open('runs/tail.py').read()
fmt=lambda d:'{\n'+''.join('    %r: %r,\n'%x for x in d.items())+'}'
open('out/verify.py','w').write(h+b.split('\n',1)[1]+t.replace('__PRINTED__',fmt(P)).replace('__KP__',repr(KP)))
print(P,KP)
E
sleep 25; cat out/runs/find_sqrt_1000.log | grep ok; ls out/runs/cert*
````

### TOOL RESULT  2026-12-29T13:57:07

````
low side ok at theta 0.08156146679532726 1.9971387386322021
out/runs/cert_fifth_60.json
out/runs/cert_half_200.json
out/runs/cert_half_40.json
out/runs/cert_half_60.json
out/runs/cert_low_200.json
out/runs/cert_sqrt_100.json
out/runs/cert_sqrt_1000.json
out/runs/cert_sqrt_25.json
out/runs/cert_sqrt_30.json
out/runs/cert_sqrt_300.json
out/runs/cert_sqrt_40.json
out/runs/cert_sqrt_60.json
````

### TOOL CALL Bash  2026-12-29T13:57:12

````
command:
cd /WORK/PC-9013666; sleep 20; grep ok out/runs/find_sqrt_1000.log; ls out/runs/cert_sqrt_1000.json -l; python3 runs/build.py && cd out && (time timeout 110 python3 -I verify.py) > ../runs/v1.log 2>&1; cut -c1-420 ../runs/v1.log
````

### TOOL RESULT  2026-12-29T13:58:15

````
low side ok at theta 0.08156146679532726 1.9971387386322021
-rw-rw-r-- 1 user user 9645 Dec 29 13:51 out/runs/cert_sqrt_1000.json
{'sqrt_1e30': ('0.06669', '0.08380'), 'sqrt_1e40': ('0.07191', '0.07985'), 'sqrt_1e60': ('0.07923', '0.08046'), 'sqrt_1e100': ('0.07971', '0.08094'), 'sqrt_1e300': ('0.08020', '0.08131'), 'sqrt_1e1000': ('0.08008', '0.08155'), 'fifth_1e60': ('-0.03461', '-0.03343'), 'low_1e200': ('0.07989', '0.08095'), 'half_1e40': ('-0.27915', '-0.27063'), 'half_1e60': ('-0.26991', '-0.26880'), 'half_1e200': ('-0.26723', '-0.26612')} {'half_1e40': ('0.03391', '0.03815'), 'half_1e60': ('0.03845', '0.03901'), 'half_1e200': ('0.03971', '0.04027')}
constant C = -(1-log(2 pi)/2) lies in [-0.08106146679532726, -0.08106146679532725]: True
enclosure functions against 90 digit values and direct sums: True
sqrt_1e30  theta_c in [0.06669, 0.08380]  limit value 0.08106147  e*delta(p-)=0.99251  e*delta(p+)=1.0096  ok
sqrt_1e40  theta_c in [0.07191, 0.07985]  limit value 0.08106147  e*delta(p-)=0.99762  e*delta(p+)=1.0056  ok
sqrt_1e60  theta_c in [0.07923, 0.08046]  limit value 0.08106147  e*delta(p-)=0.9982  e*delta(p+)=0.99942  ok
sqrt_1e100 theta_c in [0.07971, 0.08094]  limit value 0.08106147  e*delta(p-)=0.99867  e*delta(p+)=0.99989  ok
sqrt_1e300 theta_c in [0.08020, 0.08131]  limit value 0.08106147  e*delta(p-)=0.99927  e*delta(p+)=1.0004  ok
Traceback (most recent call last):
  File "/WORK/PC-9013666/out/verify.py", line 353, in <module>
    sys.exit(main())
             ^^^^^^
  File "/WORK/PC-9013666/out/verify.py", line 307, in main
    ok, a, b, data = check_cert(certs[name]); keep[name] = data
                     ^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013666/out/verify.py", line 158, in check_cert
    args_u = (int(up['K']), int(up['J']), int(up['q']), frac(up['eta']), int(up['l']))
                                                                             ~~^^^^^
KeyError: 'l'

real	0m43.069s
user	0m43.020s
sys	0m0.029s
````

### TOOL CALL Bash  2026-12-29T13:58:30

````
command:
cd /WORK/PC-9013666; python3 - <<'E'
import re
p='out/src/bracket.py'; t=open(p).read()
a=t.index('def logpmf'); b=t.index('def upper_ok')
t=t[:a]+'''def tail(N, k, p, want, c=8):
    """want='lo': lower bound of P(Bin(N,p)>=k).  want='hi': upper bound.  Needs k > Np. Returns an mpf."""
    D = p.denominator; a = p.numerator; Q = D - a            # p = a/D, 1-p = Q/D
    U = k * D - N * a                                        # u = k-Np = U/D exactly
    assert 0 < U and k < N
    iD = I(D); A = I(N * a) / iD; B = I(N * Q) / iD          # Np and N(1-p)
    sig = lo(iv.sqrt(A * I(Q) / iD)); y = lo(I(U) / iD) / sig
    g = max(1, int(sig / (c * max(y, mpf(1)))))
    tau = lambda j: I(U + j * D + Q) / (I(k + j + 1) * I(Q))
    def logpmf(j):
        """enclosure of log P(Bin(N,p)=k+j)"""
        u = I(U + j * D) / iD; k1 = I(k + j); k2 = I(N - k - j)
        st = iv.mpf([lo(1 / (12 * I(N) + 1) - 1 / (12 * k1) - 1 / (12 * k2)), hi(1 / (12 * I(N)) - 1 / (12 * k1 + 1) - 1 / (12 * k2 + 1))])
        return st - A * phi(u / A) - B * phi(-u / B) - iv.log(2 * iv.pi * k1 * k2 / I(N)) / 2
    tot = iv.mpf(0); j = 0; first = None
    while True:
        lb = logpmf(j); b = iv.exp(lb)
        if first is None: first = lo(lb)
        if first - hi(lb) > 14:
            if want == 'hi': tot += b / tau(j)
            break
        if want == 'lo':
            t = pt(hi(tau(j + g - 1))); assert hi(t) < 1
            tot += b * (1 - iv.exp(-g * t)) / t
        else:
            t = pt(lo(tau(j))); assert hi(t) < mpf(1) / 2
            tot += b * (1 - iv.exp(-g * (t + t * t))) / t
        j += g
    return lo(tot) if want == 'lo' else hi(tot)

'''+t[b:]
open(p,'w').write(t)
E
sed -i 's/m=10\*\*e;n=m\*m;r=m$/m=10**e;n=m*m;r=m/; s/int(min(J,10\*\*9)\/\/4),eta,H/int(min(J,10**9)\/\/4),eta,460,H/' runs/dbg2.py
for a in "60 0.05 200" "1000 0.078 200"; do timeout 60 python3 -I runs/dbg2.py $a & done; wait
time (for x in 0.0012; do timeout 90 python3 -I out/src/find.py sqrt 1000 0.75 200 $x; done) | grep ok; grep -c '"l"' out/runs/cert_sqrt_1000.json
````

### TOOL RESULT  2026-12-29T13:59:22

````
60 200 True eta 1/574408 KJ/h 1.343e-5 t 1.0
['0.3785', '0.5531', '0.6588'] ['1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62'] 200
[1]-  Done                    timeout 60 python3 -I runs/dbg2.py $a
1000 200 True eta 1/1000000 KJ/h 6.039e-123 t 3.6
['0.3689', '0.5336', '0.6291'] ['1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62', '1-7.78e-62'] 200
[2]+  Done                    timeout 60 python3 -I runs/dbg2.py $a
low side ok at theta 0.08151146679532727 0.7940952777862549
up side ok at theta 0.08048021679532726 48.05289387702942

real	0m48.374s
user	0m48.303s
sys	0m0.042s
1
````

### TOOL CALL Bash  2026-12-29T13:59:25

````
command:
cd /WORK/PC-9013666; printf 'sqrt 1000 (window 0.0012): low side ok at theta 0.081511, up side ok at theta 0.080480\n' > out/runs/find_sqrt_1000.log; rm -rf out/src/__pycache__; python3 runs/build.py >/dev/null; cd out && (time timeout 118 python3 -I verify.py; echo exit $?) > ../runs/v1.log 2>&1; cut -c1-330 ../runs/v1.log | tail -n +3; ls -la certificate.json
````

### TOOL RESULT  2026-12-29T14:01:06

````
sqrt_1e30  theta_c in [0.06669, 0.08380]  limit value 0.08106147  e*delta(p-)=0.99251  e*delta(p+)=1.0096  ok
sqrt_1e40  theta_c in [0.07191, 0.07985]  limit value 0.08106147  e*delta(p-)=0.99762  e*delta(p+)=1.0056  ok
sqrt_1e60  theta_c in [0.07923, 0.08046]  limit value 0.08106147  e*delta(p-)=0.9982  e*delta(p+)=0.99942  ok
sqrt_1e100 theta_c in [0.07971, 0.08094]  limit value 0.08106147  e*delta(p-)=0.99867  e*delta(p+)=0.99989  ok
sqrt_1e300 theta_c in [0.08020, 0.08131]  limit value 0.08106147  e*delta(p-)=0.99927  e*delta(p+)=1.0004  ok
sqrt_1e1000 theta_c in [0.08048, 0.08152]  limit value 0.08106147  e*delta(p-)=0.9994  e*delta(p+)=1.0004  ok
fifth_1e60 theta_c in [-0.03461, -0.03343]  limit value -0.03051031  e*delta(p-)=0.99597  e*delta(p+)=0.99713  ok
low_1e200  theta_c in [0.07989, 0.08095]  limit value 0.08106147  e*delta(p-)=0.99884  e*delta(p+)=0.99989  ok
half_1e40  theta_c in [-0.27915, -0.27063]  limit value -0.2655121  e*delta(p-)=0.99425  e*delta(p+)=1.0027  ok
half_1e60  theta_c in [-0.26991, -0.26880]  limit value -0.2655121  e*delta(p-)=0.99597  e*delta(p+)=0.99706  ok
half_1e200 theta_c in [-0.26723, -0.26612]  limit value -0.2655121  e*delta(p-)=0.99838  e*delta(p+)=0.99947  ok
negative control, exchanged densities rejected: True
exact lemma checks on Q_4: True (2036 checks), control with unlowered threshold fails: True
closed sets, layer witnesses, inactive witnesses on Q_8..Q_10: True (101, 1752, 1725), control with a small gap fails: True
CLAIM 1: PASS  tested: digits of C, and theta_c is within 0.015, 0.0095, 0.002, 0.0015, 0.001, 0.0009 of -C at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000. The limit m -> infinity rests on proof.md, Theorem 1.
CLAIM 2: PASS  tested: theta_c within 0.0013 and 0.0045 of theta* at (n,r) = (1e200,1e60) and (5e60,1e60), and the lemmas on small cubes. The limit rests on proof.md, Theorem 2.
CLAIM 3: PASS  tested: e*delta is within 0.02 of 1 at both certified densities in every case. The sharp criterion delta = 1/e in the limit rests on proof.md, Theorem 3.
CLAIM 4: PASS  tested completely, given Propositions F1 and F2: the printed enclosures of theta_c, and D_m < 0, at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000.
CLAIM 5: PASS  tested: kappa enclosures 1e40: [0.03391, 0.03815], 1e60: [0.03845, 0.03901], 1e200: [0.03971, 0.04027] for r = n/2, limit value in [0.0405307, 0.0405308]. The limit rests on proof.md, Corollary 4.
time 101 s

real	1m40.827s
user	1m40.726s
sys	0m0.059s
exit 0
-rw-rw-r-- 1 user user 20870 Dec 29 13:59 certificate.json
````

### TOOL CALL Bash  2026-12-29T14:02:01

````
command:
cd /WORK/PC-9013666; python3 - <<'E'
p='runs/tail.py'; t=open(p).read()
t=t.replace("""    for name in PRINTED:
        ok, a, b, data = check_cert(certs[name]); keep[name] = data
""","""    from multiprocessing import Pool                                     # at most 4 workers, the result does not depend on it
    with Pool(min(4, os.cpu_count() or 1)) as pool: jobs = pool.map(check_cert, [certs[x] for x in PRINTED], chunksize=1)
    for name, (ok, a, b, data) in zip(PRINTED, jobs):
        keep[name] = data
""")
t=t.replace("def test_layers(seed, trials=700):","def test_layers(seed, trials=900):").replace("p = rng.uniform(.05, .45)","p = rng.uniform(.02, .45)").replace("r = int(rng.integers(3, n)); g1 = int(rng.integers(1, 4)); d = int(rng.integers(1, 4))","r = int(rng.integers(3, n)); g1 = int(rng.integers(1, 5)); d = int(rng.integers(1, 5))")
t=t.replace("closed > 100 and wit > 100","closed > 200 and wit > 200")
open(p,'w').write(t)
E
python3 runs/build.py >/dev/null; rm -rf out/src/__pycache__; cd out; (time timeout 115 python3 -I verify.py; echo exit $?) > check_output.tmp 2>&1; grep -v '^\(real\|user\|sys\|exit\|$\)' check_output.tmp > check_output.txt; tail -14 check_output.tmp | cut -c1-200; mv check_output.tmp ../runs/
````

### TOOL RESULT  2026-12-29T14:02:43

````
negative control, exchanged densities rejected: True
exact lemma checks on Q_4: True (2036 checks), control with unlowered threshold fails: True
closed sets, layer witnesses, inactive witnesses on Q_8..Q_10: False (110, 2227, 2252), control with a small gap fails: True
CLAIM 1: FAIL  tested: digits of C, and theta_c is within 0.015, 0.0095, 0.002, 0.0015, 0.001, 0.0009 of -C at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000. The limit m -> infinity rests on proof.md, Th
CLAIM 2: FAIL  tested: theta_c within 0.0013 and 0.0045 of theta* at (n,r) = (1e200,1e60) and (5e60,1e60), and the lemmas on small cubes. The limit rests on proof.md, Theorem 2.
CLAIM 3: FAIL  tested: e*delta is within 0.02 of 1 at both certified densities in every case. The sharp criterion delta = 1/e in the limit rests on proof.md, Theorem 3.
CLAIM 4: FAIL  tested completely, given Propositions F1 and F2: the printed enclosures of theta_c, and D_m < 0, at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000.
CLAIM 5: FAIL  tested: kappa enclosures 1e40: [0.03391, 0.03815], 1e60: [0.03845, 0.03901], 1e200: [0.03971, 0.04027] for r = n/2, limit value in [0.0405307, 0.0405308]. The limit rests on proof.md, C
time 42 s

real	0m42.141s
user	1m41.023s
sys	0m0.144s
exit 1
````

### TOOL CALL Write  2026-12-29T14:04:02

````
file_path:
/WORK/PC-9013666/out/proof.md

content:
# The third term of the hypercube bootstrap threshold

## 0. Setting and results

$Q_n$ is the graph on $\{0,1\}^n$ whose edges join points that differ in one coordinate. Every vertex is initially active with probability $p$, independently. The set of initially active vertices is $A_0$. In each round every inactive vertex with at least $r$ active neighbours becomes active, for ever. $P_p(\mathrm{perc})$ is the probability that all vertices become active, and $p_c(n,r)=\inf\{p: P_p(\mathrm{perc})\ge 1/2\}$. Percolation is an increasing event, so $P_p(\mathrm{perc})$ is nondecreasing in $p$. All logarithms are natural.

Notation used throughout, for $1\le r<n$:

- $v=r(1-r/n)$ and $\Lambda=\log(n^2/r)$.
- $\theta^*=\theta^*(n,r)=1-\tfrac12\log(2\pi)+\tfrac12\log(1-r/n)$.
- For real $\theta$, $p_\theta=\frac rn-\frac{\sqrt v}{n}\bigl(\sqrt\Lambda+\frac{\theta}{\sqrt\Lambda}\bigr)$. This is decreasing in $\theta$.
- $\theta_c=\theta_c(n,r)$ is defined by $p_c(n,r)=p_{\theta_c}$. It is only a rescaled form of $p_c$.
- For $p<r/n$: $\lambda=r-np$, $\sigma^2=np(1-p)$, $z=\lambda/\sigma$, $h=\sigma/z$, and $\delta(p)=\frac{n(1-p)}{h}P(\mathrm{Bin}(n,p)\ge r)$.

The number $h$ is the natural unit for counting neighbours, and $\lambda=hz^2$. The number $\delta$ is the mean number of neighbours of a vertex that become active in round one, in units of $h$ (up to one missing neighbour).

**Theorem 1 (the question).** Let $n=m^2$, $r=m$, $a_m=\sqrt{m(1-m/n)\log(n^2/m)}/n$ and $D_m=p_c-m/n+a_m$. Put
$$b_m=\frac{1}{m^{3/2}\sqrt{3\log m}},\qquad C=-\Bigl(1-\tfrac12\log(2\pi)\Bigr)=-0.0810614667953\ldots$$
Then $D_m=C\,b_m+o(b_m)$ as $m\to\infty$. In particular $D_m<0$ for all large $m$.

**Theorem 2 (general threshold).** Fix $a\in(0,1)$ and $\varepsilon>0$. There is $n_0(a,\varepsilon)$ such that $|\theta_c(n,r)-\theta^*(n,r)|\le\varepsilon$ for all $n\ge n_0$ and all integers $r$ with $(\log n)^{20}\le r\le(1-a)n$. Equivalently, uniformly in this range,
$$p_c(n,r)=\frac rn-\frac1n\sqrt{r\Bigl(1-\frac rn\Bigr)}\left(\sqrt{\Lambda'}+\frac{1-\frac12\log(2\pi)+o(1)}{\sqrt{\Lambda'}}\right),\qquad \Lambda'=\log\frac{n(n-r)}{r}.$$

**Theorem 3 (sharp criterion).** Fix $a\in(0,1)$ and $B>0$. Let $(\log n)^{20}\le r\le(1-a)n$ and $p=p_\theta$ with $|\theta|\le B$, where $r$ and $\theta$ may depend on $n$. If $\limsup\delta(p)<1/e$ then $P_p(\mathrm{perc})\to0$. If $\liminf\delta(p)>1/e$ then $P_p(\mathrm{perc})\to1$.

**Corollary 4 (majority).** For $r=\lceil n/2\rceil$,
$$p_c=\frac12-\frac12\sqrt{\frac{\log n}{n}}-\frac{2-\log(2\pi)}{4\sqrt{n\log n}}+o\Bigl(\frac1{\sqrt{n\log n}}\Bigr).$$

**Why $1/e$.** If $xh$ neighbours of a typical vertex have become active, the chance that a given vertex reaches the threshold is multiplied by about $e^x$. The number of newly active neighbours therefore follows $x\mapsto\delta e^x$ from round to round. This map has a fixed point if and only if $\delta\le1/e$. The sections below make this rigorous on both sides.

## 1. Asymptotic facts and the binomial tail

In sections 1 to 5 we fix $a\in(0,1)$ and $B>0$, take $(\log n)^{20}\le r\le(1-a)n$ and $p=p_\theta$ with $|\theta|\le B$. The symbols $o(1)$, $O(\cdot)$ and $c>0$, and the phrase "for large $n$", depend only on $a$, $B$ and on a fixed $\varepsilon$ where one occurs. They are uniform in $r$ and $\theta$.

**Facts.** (i) $\log n\le\Lambda\le2\log n$ and $ar\le v\le r$. Hence $\lambda=\sqrt v(\sqrt\Lambda+\theta/\sqrt\Lambda)\le2\sqrt{2r\log n}$ for large $n$. So $0<p<r/n\le1-a$ and $1-p\ge a$.

(ii) $\sigma^2=(r-\lambda)(1-\frac rn+\frac\lambda n)=v-\lambda(1-\frac rn)+\lambda\frac rn-\frac{\lambda^2}n$. As $\lambda\le n$, this gives $|\sigma^2/v-1|\le2\lambda/v=O(\sqrt{\log n/r})$.

(iii) $z=\lambda/\sigma=(\sqrt\Lambda+\theta/\sqrt\Lambda)(1+O(\sqrt{\log n/r}))$. So $z^2=\Lambda+2\theta+O(1/\log n)+O((\log n)^{3/2}r^{-1/2})=\Lambda+2\theta+o(1)$. For large $n$ we have $\frac12\log n\le z^2\le3\log n$.

(iv) $\sigma\ge c\sqrt r\ge c(\log n)^{10}$ and $h=\sigma/z\ge c\sqrt{r/\log n}\ge c(\log n)^{9.5}$. Also $h\le\sigma\le\sqrt n$. Hence $z^3/\sigma\to0$, $z^2h^{-1/6}\to0$ and $\lambda/n=\sigma z/n\le z/\sqrt n\to 0$.

**Lemma 1 (tail).** Let $N\le n$ and $\kappa$ be integers with $n-N\le\lambda/a$, and let $y_0=(\kappa-Np)/\sigma$ satisfy $z/3\le y_0\le2z$. Then
$$P(\mathrm{Bin}(N,p)\ge\kappa)=(1+o(1))\frac{e^{-y_0^2/2}}{y_0\sqrt{2\pi}}.$$

*Proof.* Put $\sigma_N^2=Np(1-p)=\sigma^2N/n$, $u=\kappa-Np$ and $y=u/\sigma_N=y_0\sqrt{n/N}$. Since $1-N/n\le\lambda/(an)\le z/(a\sqrt n)$, we get $y^2=y_0^2+O(z^3/\sqrt n)=y_0^2+o(1)$ and $y/y_0\to1$. So it is enough to prove the claim with $y$ in place of $y_0$. Note $y\to\infty$ and $y^3/\sigma_N\to0$.

*Local estimate.* Let $b(\kappa)=P(\mathrm{Bin}(N,p)=\kappa)$, $\xi=u/(Np)$, $\zeta=u/(N(1-p))$ and $\varphi(t)=(1+t)\log(1+t)-t$. Then $\xi=y(1-p)/\sigma_N$ and $\zeta=yp/\sigma_N$ both tend to 0. Stirling's formula $j!=\sqrt{2\pi j}(j/e)^je^{O(1/j)}$ gives
$$b(\kappa)=\Bigl(\frac{N}{2\pi\kappa(N-\kappa)}\Bigr)^{1/2}\exp\bigl(-Np\,\varphi(\xi)-N(1-p)\varphi(-\zeta)+O(\tfrac1\kappa+\tfrac1{N-\kappa})\bigr).$$
Here $\kappa\ge Np\ge\sigma_N^2$ and $N-\kappa=N(1-p)(1-\zeta)\ge\sigma_N^2/2$, so the last error is $O(\sigma_N^{-2})$. As $\varphi(0)=\varphi'(0)=0$, $\varphi''(0)=1$ and $|\varphi'''|=(1+t)^{-2}\le4$ for $|t|\le\frac12$, we have $|\varphi(t)-t^2/2|\le|t|^3$ there. Further $\frac{u^2}{2Np}+\frac{u^2}{2N(1-p)}=\frac{u^2}{2\sigma_N^2}=\frac{y^2}2$. The cubic errors are $u^3/(Np)^2=y^3(1-p)^2/\sigma_N$ and $u^3/(N(1-p))^2=y^3p^2/\sigma_N$. Finally $\kappa(N-\kappa)/N=\sigma_N^2(1+\xi)(1-\zeta)$. Together, $b(\kappa)=(1+o(1))e^{-y^2/2}/(\sigma_N\sqrt{2\pi})$.

*Ratios.* For $j\ge0$, $b(\kappa+j+1)/b(\kappa+j)=\frac{(N-\kappa-j)p}{(\kappa+j+1)(1-p)}=1-\tau_j$ with $\tau_j=\frac{u+j+1-p}{(\kappa+j+1)(1-p)}$. Since $u+1-p<\kappa+1$, $\tau_j$ is increasing in $j$. Also $\tau_0=\frac{u+1-p}{\sigma_N^2(1+\xi)+1-p}=(1+o(1))\frac y{\sigma_N}$, because $u=y\sigma_N\to\infty$.

*Upper bound.* The tail is at most $b(\kappa)\sum_{j\ge0}(1-\tau_0)^j=b(\kappa)/\tau_0=(1+o(1))\frac{e^{-y^2/2}}{y\sqrt{2\pi}}$.

*Lower bound.* Let $j_0=\lfloor\sigma_N\rfloor$ and $\tau=\tau_{j_0}$. Then $\tau\le\frac{u+j_0+1}{\sigma_N^2}\le\frac y{\sigma_N}(1+\frac1y+\frac1{y\sigma_N})$ and $\tau\ge\tau_0$. The tail is at least $b(\kappa)\sum_{j=0}^{j_0}(1-\tau)^j\ge b(\kappa)\frac{1-e^{-\tau(j_0+1)}}{\tau}$. Here $\tau(j_0+1)\ge\tau_0\sigma_N=(1+o(1))y\to\infty$. This is $(1+o(1))\frac{e^{-y^2/2}}{y\sqrt{2\pi}}$. ∎

**Consequence.** With $N=n$, $\kappa=r$, $y_0=z$: $P(\mathrm{Bin}(n,p)\ge r)=(1+o(1))\frac{e^{-z^2/2}}{z\sqrt{2\pi}}$. As $z/\sigma=1/h$,
$$\delta=(1+o(1))\frac{n(1-p)}{\sigma\sqrt{2\pi}}e^{-z^2/2}.\tag{1.1}$$
By (i) and (ii), $\frac{n^2(1-p)^2}{\sigma^2}=\frac{n(1-p)}p=\frac{n(n-r+\lambda)}{r-\lambda}=\frac{n^2}r(1-\frac rn)(1+O(\sqrt{\log n/r}))$. Here we used $\lambda/(n-r)\le\lambda/(ar)$ for $r\le n/2$, where $n-r\ge r$, and $\lambda/(n-r)\le\lambda/(an)$ for $r>n/2$. Therefore
$$\delta=(1+o(1))\exp\Bigl(\tfrac12\Lambda+\tfrac12\log(1-\tfrac rn)-\tfrac12\Lambda-\theta-\tfrac12\log(2\pi)\Bigr)=(1+o(1))\,e^{\theta^*-\theta-1}.\tag{1.2}$$

## 2. The outward process

For a vertex $x$ and a set $S$ of directions let $x+e_S$ be $x$ with the coordinates in $S$ flipped. For $D\subset[n]$ and integers $k\ge0$ and $t$ define events $W_k^t(x,D)$. The event $W_0^t(x,D)$ is empty. The event $W_{k+1}^t(x,D)$ holds if and only if at least $t$ directions $i\in D$ satisfy: $x+e_i\in A_0$ or $W_k^t(x+e_i,D\setminus\{i\})$.

**Lemma 2.**
(a) In the process with threshold $t$, $W_k^t(x,D)$ implies that $x$ is active after round $k$.
(b) $W_k^t(x,D)$ depends only on $A_0$ at the sites $x+e_S$ with $\emptyset\ne S\subset D$, $|S|\le k$. Its probability depends only on $k,t,|D|$ and is written $w_k(|D|,t)$. It is nondecreasing in $k$ and $|D|$ and nonincreasing in $t$.
(c) For $G\subset D$, $W_k^t(x,D)\subset W_k^{t-|G|}(x,D\setminus G)$. Hence $w_k(N,t)\le w_k(N-1,t-1)$ for $N\ge1$.
(d) For $I\subset D$ and any thresholds, the events $W_k(x+e_i,D\setminus I)$, $i\in I$, are independent. They are independent of $A_0$ on $\{x\}\cup\{x+e_i:i\in[n]\}$.

*Proof.* (a) Induction on $k$. If $W_{k+1}^t(x,D)$ holds, at least $t$ neighbours of $x$ are in $A_0$ or active after round $k$, so $x$ is active after round $k+1$.
(b) The first two statements follow by induction and by the symmetry of the product measure. By induction the events grow when $k$ or $D$ grows and shrink when $t$ grows.
(c) Induction on $k$. The case $k=0$ is trivial. If $W_{k+1}^t(x,D)$ holds, then at least $t-|G|$ of the directions that count lie in $D\setminus G$. For such $i$ with $W_k^t(x+e_i,D\setminus\{i\})$, the set $G$ is contained in $D\setminus\{i\}$ and the induction hypothesis gives $W_k^{t-|G|}(x+e_i,(D\setminus G)\setminus\{i\})$. So $W_{k+1}^{t-|G|}(x,D\setminus G)$ holds.
(d) The event for $i$ depends on sites $x+e_i+e_S$ with $\emptyset\neq S\subset D\setminus I$. From such a site $i$ is recovered as the only flipped direction in $I$, so the site sets are disjoint for different $i$. All these sites have distance at least 2 from $x$. ∎

**Lemma 3 (one step).** Let $|D|=N$ and $S=\#\{i\in D:W_k^t(x+e_i,D\setminus\{i\})\}$. For every integer $0\le s_0\le N$,
$$w_{k+1}(N,t)\ge P(S\ge s_0)\,P(\mathrm{Bin}(N-s_0,p)\ge t-s_0).$$

*Proof.* The number of directions that count for $W_{k+1}^t(x,D)$ is $S$ plus the number of $i\in D$ outside the random set counted by $S$ with $x+e_i\in A_0$. By Lemma 2(b) the random set is determined by sites at distance at least 2 from $x$. So, given this set, the second number is $\mathrm{Bin}(N-S,p)$. For $S\ge s_0$ the variable $S+\mathrm{Bin}(N-S,p)$ stochastically dominates $s_0+\mathrm{Bin}(N-s_0,p)$, since replacing a Bernoulli variable by 1 only increases the sum. ∎

**Lemma 4 (concentration without an upper bound on $w_k$).** Let $J\ge1$, $N\ge J+2$, $k\ge1$, and let $0<\omega\le w_k(N-1,t+J)$. With $S$ as in Lemma 3 and $0<\eta<1$,
$$P\bigl(S<(1-\eta)(N-J)\omega\bigr)\le\eta^{-2}\Bigl(\frac1{(N-J)\omega}+\omega^{-2/J}-1\Bigr).$$

*Proof.* Put $g(j)=w_k(N-1-j,t+J-j)$ for $0\le j\le J$. By Lemma 2(c), $g$ is nondecreasing. Also $g(0)\ge\omega$ and $g(J)\le1$. So some $j\in\{0,\dots,J-1\}$ has $g(j+1)\le\omega^{-1/J}g(j)$. Fix such a $j$, remove $j$ directions from $D$ to get $D'$ with $N'=N-j$ elements, and put $t'=t+J-j\ge t$. Let $S'=\#\{i\in D':W_k^{t'}(x+e_i,D'\setminus\{i\})\}$. By monotonicity $S'\le S$. The mean is $\mu=ES'=(N-j)g(j)\ge(N-J)\omega$. For $i\ne l$ in $D'$, Lemma 2(c) with $G=\{l\}$, respectively $G=\{i\}$, shows that both events lie in the events $W_k^{t'-1}(x+e_i,D'\setminus\{i,l\})$ and $W_k^{t'-1}(x+e_l,D'\setminus\{i,l\})$. These are independent by Lemma 2(d) and have probability $w_k(N-j-2,t+J-j-1)=g(j+1)$. Hence $ES'(S'-1)\le N'(N'-1)g(j+1)^2\le\mu^2\omega^{-2/J}$ and $\mathrm{Var}\,S'\le\mu+\mu^2(\omega^{-2/J}-1)$. Chebyshev's inequality for $S'<(1-\eta)\mu$ gives the claim, because $S<(1-\eta)(N-J)\omega$ implies $S'<(1-\eta)\mu$. ∎

**Lemma 5 (from one vertex to all).** Let $K'\ge0$, $l\ge1$ be integers with $l\le n-r$. Suppose every vertex is inactive after round $K'$ with probability at most $f$, and
$$\prod_{j=0}^{l-1}\frac{n-r+1-j}{j+1}\ge n^2(n+1)^{2K'}.\tag{2.1}$$
Then $P_p(\text{not perc})\le2^n(n^lf)^{n^2}$.

*Proof.* Suppose $y$ is inactive after round $K'+l$. A vertex inactive after round $k+1$ has at most $r-1$ active neighbours after round $k$, hence at least $n-r+1$ inactive ones. Let $T_0=\{y\}$, and let $T_{j+1}$ be the set of vertices at distance $j+1$ from $y$ that are inactive after round $K'+l-j-1$ and adjacent to $T_j$. A vertex at distance $j$ from $y$ has $j$ neighbours at distance $j-1$ and all others at distance $j+1$. So each vertex of $T_j$ has at least $n-r+1-j$ neighbours in $T_{j+1}$. A vertex at distance $j+1$ has $j+1$ neighbours at distance $j$. So $|T_{j+1}|\ge|T_j|(n-r+1-j)/(j+1)$. By (2.1), $|T_l|\ge n^2(n+1)^{2K'}$, and all vertices of $T_l$ are inactive after round $K'$. A ball of radius $2K'$ has at most $(n+1)^{2K'}$ vertices. Choosing greedily, we find $n^2$ vertices of $T_l$ with pairwise distances larger than $2K'$. Activity after round $K'$ depends on $A_0$ in the ball of radius $K'$, so for a fixed set of such vertices the events are independent, with joint probability at most $f^{n^2}$. There are at most $n^l$ vertices at distance $l$ from $y$, so at most $n^{ln^2}$ choices of the set. Sum over the $2^n$ vertices $y$. ∎

## 3. Percolation when $\delta>1/e$

**Proposition U.** Fix $\varepsilon\in(0,1)$. If $\delta(p)\ge(1+\varepsilon)/e$ for all large $n$, then $P_p(\mathrm{perc})\to1$, uniformly.

*Proof.* **Parameters.** $J=q=\lfloor h^{1/2}\rfloor$, $\eta=h^{-1/6}$, $K=\lceil(\log\log n)^2\rceil$, $M_k=(K-k)(J+1)+q$ for $1\le k\le K$, $M=M_1$. By fact (iv), $M/h\to0$ and $\eta z^2\to0$. Also $M\le h\le\lambda$. Put $w_k^*=w_k(n-M_k,r+M_k)$ and
$$x_k=\min\Bigl(\frac{z^2}2,\ \frac{n(1-p)}h\,w_k^*\Bigr),\qquad\omega_k=\frac{h\,x_k}{n(1-p)}\le w_k^*.$$

**Step 1, first round.** $w_1^*=P(\mathrm{Bin}(n-M_1,p)\ge r+M_1)$. In Lemma 1, $y_0=z+M_1(1+p)/\sigma$, so $y_0^2=z^2+O(M/h)+o(1)=z^2+o(1)$. Hence $w_1^*=(1+o(1))P(\mathrm{Bin}(n,p)\ge r)$ and $x_1\ge(1-o(1))\delta$. For large $n$, $x_1\ge1/e$.

**Step 2, recursion.** There is $\varepsilon_n\to0$, depending only on $n,a,B$, such that for $1\le k<K$ with $x_k\ge1/e$,
$$x_{k+1}\ge\min\Bigl(\frac{z^2}2,\ (1-\varepsilon_n)\,\delta\,e^{x_k-x_k^2/(2z^2)}\Bigr).\tag{3.1}$$
Let $N=n-M_{k+1}$ and $t=r+M_{k+1}$. As $M_k=M_{k+1}+J+1$, monotonicity gives $w_k(N-1,t+J)\ge w_k^*\ge\omega_k$. So Lemma 4 applies with $\omega=\omega_k$. For large $n$ we have $(N-J)\omega_k\ge h/6$ and $\omega_k\ge h/(en)\ge1/n$. With $e^s-1\le2s$ for $0\le s\le1$ we get $\omega_k^{-2/J}-1\le4(\log n)/J$. So the failure probability in Lemma 4 is at most $h^{1/3}(6/h+4(\log n)/J)=O(h^{-1/6}\log n)=o(1)$, since $h^{1/6}\ge c(\log n)^{1.58}$. Let $s_k=\lceil(1-\eta)(N-J)\omega_k\rceil$. Then $P(S\ge s_k)=1-o(1)$, and Lemma 3 gives $w_{k+1}^*\ge(1-o(1))P(\mathrm{Bin}(N-s_k,p)\ge t-s_k)$.

Now apply Lemma 1 to this binomial. We have $s_k(1-p)=x_kh+O((\eta+M/n)z^2h+1)$, and
$$y_0=\frac{t-s_k-(N-s_k)p}\sigma=\frac{\lambda+M_{k+1}(1+p)-s_k(1-p)}\sigma=z-\frac{x_k}z+\rho,\qquad z|\rho|=O\Bigl(\frac{M+1}h+\eta z^2+\frac{Mz^2}n\Bigr)=o(1).$$
Since $0\le x_k\le z^2/2$, $z/3\le y_0\le2z$. Also $n-(N-s_k)\le M+1+\frac{\lambda}{2a}\le\frac\lambda a$ for large $n$, because $M+1=o(\lambda)$. So Lemma 1 applies. As $y_0^2=(z-x_k/z)^2+o(1)=z^2-2x_k+x_k^2/z^2+o(1)$ and $1/y_0\ge(1-o(1))/z$,
$$w_{k+1}^*\ge(1-o(1))\frac{e^{-z^2/2}}{z\sqrt{2\pi}}e^{x_k-x_k^2/(2z^2)}=(1-o(1))P(\mathrm{Bin}(n,p)\ge r)\,e^{x_k-x_k^2/(2z^2)}.\tag{3.2}$$
Multiply by $n(1-p)/h$ to get (3.1). All errors are bounded by quantities that do not depend on $k$.

**Step 3, growth.** Let $1/e\le x_k\le5$. Then $x_k^2/(2z^2)\le25/\log n$. As $e^{x-1}\ge x$, for large $n$ the second term in (3.1) is at least $(1-\varepsilon_n)(1+\varepsilon)e^{-25/\log n}x_k\ge(1+\varepsilon/2)x_k$. Let $5\le x_k\le z^2/2$. Then $x_k-x_k^2/(2z^2)\ge\frac34x_k$, and for large $n$ the second term is at least $e^{-1}e^{3x_k/4}\ge2x_k$. The last inequality holds at $x=5$ because $e^{2.75}>15$, and $e^{3x/4-1}/x$ is increasing for $x>4/3$. So $x_k\ge1/e$ is preserved. The value exceeds 5 after at most $1+\log(5e)/\log(1+\varepsilon/2)$ rounds and reaches $z^2/2$ after at most $O(\log\log n)$ further rounds. Hence $x_{k_1}=z^2/2$ for some $k_1\le K-2$, for large $n$.

**Step 4, two more rounds.** By (3.2) with $x_k=z^2/2$ and $k=k_1$, $w_{k_1+1}^*\ge(1-o(1))\frac{e^{-z^2/8}}{z\sqrt{2\pi}}$. As $z^2=2\log n-\log r+2\theta+o(1)$, we have $e^{-z^2/8}\ge cn^{-1/4}r^{1/8}\ge cn^{-1/4}(\log n)^{2.5}$. So $w^*_{k_1+1}\ge n^{-1/4}$ for large $n$. Apply Lemma 4 with $k=k_1+1$, $\omega=n^{-1/4}$ and $\eta=\frac12$, with $N=n-M_{k_1+2}$ and $t=r+M_{k_1+2}$. The failure probability is at most $4(2n^{-3/4}+4(\log n)/J)=o(1)$. With $s_0=\lceil\frac12(N-J)n^{-1/4}\rceil\ge\frac13n^{3/4}$, Lemma 3 gives $w^*_{k_1+2}\ge(1-o(1))P(\mathrm{Bin}(N-s_0,p)\ge t-s_0)$. The mean of this binomial exceeds $t-s_0$ by $s_0(1-p)-\lambda-M_{k_1+2}(1+p)\ge\frac a4n^{3/4}$ for large $n$, since $\lambda+2M\le3\lambda=O(\sqrt{n\log n})$. Its variance is at most $n$. By Chebyshev's inequality it is below $t-s_0$ with probability at most $16a^{-2}n^{-1/2}$. So $w^*_{k_1+2}\ge1-\beta_n$ with $\beta_n\to0$. By monotonicity in all three arguments, $w_K(n-q,r)\ge w^*_{k_1+2}\ge1-\beta_n$.

**Step 5, stretched exponential decay.** Fix a vertex $y$. Choose $\lfloor n/q\rfloor$ disjoint blocks $I$ of $q$ directions. For $i\in I$ consider the event $W_K^r(y+e_i,[n]\setminus I)$. Inside one block these events are independent by Lemma 2(d) and have probability at least $1-\beta_n$. The probability that more than $aq/4$ of them fail is at most $2^q\beta_n^{aq/4}\le e^{-q}$ as soon as $\beta_n\le(2e)^{-4/a}$. If this happens in no block, at least $(1-\frac a4)(n-q)\ge(1-a)n\ge r$ neighbours of $y$ are active after round $K$, by Lemma 2(a), and $y$ is active after round $K'=K+1$. So $y$ is inactive after round $K'$ with probability at most $f=ne^{-q}$.

**Step 6, all vertices.** Use Lemma 5 with $l=2K'+3$. The left side of (2.1) is at least $(an/2)^l/l!$, and $(an/2)^l/(l!\,n^2(n+1)^{2K'})=n\,(a/2)^l(1+1/n)^{-2K'}/l!$. As $l=O((\log\log n)^2)$, we have $(2/a)^ll!=n^{o(1)}$, so (2.1) holds for large $n$. Lemma 5 gives $P_p(\text{not perc})\le2^n(n^{l+1}e^{-q})^{n^2}$. Here $q\ge c(\log n)^{4.75}$ and $(l+1)\log n=o(q)$. So the bound tends to 0. ∎

## 4. No percolation when $\delta<1/e$

For integers $g_0,g_1,d\ge1$ and $\ell\ge2$ put
- $H=\{x\notin A_0:\ x$ has at least $r-g_0$ neighbours in $A_0\}$,
- $B_1=\{x:\ x$ has at least $g_1$ neighbours in $H\}$,
- $B_{j+1}=\{x:\ x$ has at least $d$ neighbours in $B_j\}$ for $1\le j<\ell$,
- $F=A_0\cup H\cup B_1\cup\dots\cup B_{\ell-1}$.

**Lemma 6.** For $1\le s<g_1$ and $\pi=(1-p)P(\mathrm{Bin}(n-s,p)\ge r-g_0-s)$ we have $P(x\in H)\le\pi$ and $P(x\in B_1)\le\bigl(\frac{n\pi}{g_1-s}\bigr)^s$.

*Proof.* The first claim holds since $\mathrm{Bin}(n,p)$ is dominated by $s+\mathrm{Bin}(n-s,p)$. Let $I$ be a set of $s$ directions. If $x+e_i\in H$ for all $i\in I$, then $x+e_i\notin A_0$. The neighbours of $x+e_i$ are $x$, the $s-1$ sites $x+e_i+e_j$ with $j\in I\setminus\{i\}$, and the $n-s$ sites $x+e_i+e_j$ with $j\notin I$. At least $r-g_0-s$ of the last group lie in $A_0$. The groups for different $i$ are disjoint, and they are disjoint from the sites $x+e_i$. So $P(x+e_i\in H\ \forall i\in I)\le\pi^s$. If $x\in B_1$, at least $\binom{g_1}s$ sets $I$ have this property. By Markov's inequality $P(x\in B_1)\le\binom ns\pi^s/\binom{g_1}s\le(\frac{n\pi}{g_1-s})^s$, because $\frac{n-j}{g_1-j}\le\frac n{g_1-s}$ for $0\le j<s$. ∎

**Lemma 7.** Suppose $d\ge\ell$, $P(x\in B_1)\le\beta$ for every $x$, and $\prod_{j=0}^{\ell-2}\frac{d-j}{j+1}\ge n(n+1)^4$. Then $P(B_\ell\ne\emptyset)\le2^n(n^{\ell-1}\beta)^n$, and $P(x\in B_j)\le n^{j-1}\beta$ for $1\le j\le\ell-1$.

*Proof.* Let $y\in B_j$, $1\le j\le\ell$. Put $T_0=\{y\}$ and let $T_{i+1}$ be the set of vertices at distance $i+1$ from $y$ that lie in $B_{j-i-1}$ and are adjacent to $T_i$. As in Lemma 5, $|T_{i+1}|\ge|T_i|\frac{d-i}{i+1}$. So $T_{j-1}\subset B_1$ is not empty. It lies among at most $n^{j-1}$ vertices, which gives the second claim. For $j=\ell$ we get $|T_{\ell-1}|\ge n(n+1)^4$. The event $x\in B_1$ depends on $A_0$ in the ball of radius 2 around $x$, and a ball of radius 4 has at most $(n+1)^4$ vertices. So $T_{\ell-1}$ contains $n$ vertices with pairwise distances at least 5. For fixed vertices these events are independent. A union bound over at most $n^{(\ell-1)n}$ choices and over $y$ gives the first claim. ∎

**Lemma 8.** If $B_\ell=\emptyset$ and $g_0\ge g_1-1+(\ell-1)(d-1)$, then the final active set is contained in $F$.

*Proof.* Let $x\notin F$. Then $x\notin A_0\cup H$ has at most $r-g_0-1$ neighbours in $A_0$. As $x\notin B_1$, it has at most $g_1-1$ neighbours in $H$. For $1\le j\le\ell-1$ we have $x\notin B_{j+1}$, so it has at most $d-1$ neighbours in $B_j$. In total $x$ has at most $r-1$ neighbours in $F$. So no vertex outside $F\supset A_0$ is ever the first to become active. ∎

**Proposition L.** Fix $\varepsilon\in(0,1)$. If $\delta(p)\le(1-\varepsilon)/e$ for all large $n$, then $P_p(\mathrm{perc})\to0$, uniformly.

*Proof.* Take $\ell=1+\lceil\log n/\log\log n\rceil$, $g_1=\lceil h\rceil$, $d=\lfloor\varepsilon h/(4\ell)\rfloor$, $g_0=g_1+(\ell-1)d$ and $s=\lfloor h^{1/2}\rfloor$. For large $n$, $g_0\le(1+\frac\varepsilon2)h$.

*Density of $H$.* Let $\kappa=\lceil r-(1+\frac\varepsilon2)h\rceil-s\le r-g_0-s$. In Lemma 1 with $N=n-s$ we have $y_0=z-(1+\frac\varepsilon2)\frac1z+O(\frac{s+1}\sigma)$. As $zs/\sigma=s/h\to0$, $y_0^2=z^2-2-\varepsilon+o(1)$. So $\pi\le(1+o(1))(1-p)e^{1+\varepsilon/2}P(\mathrm{Bin}(n,p)\ge r)=(1+o(1))e^{1+\varepsilon/2}\delta\frac hn\le(1+o(1))(1-\varepsilon)e^{\varepsilon/2}\frac hn$. Since $e^{-\varepsilon/2}\ge1-\frac\varepsilon2$ and $(1-\frac\varepsilon2)^2\ge1-\varepsilon$, we have $(1-\varepsilon)e^{\varepsilon/2}\le1-\frac\varepsilon2$. So $\pi\le(1-\frac\varepsilon4)\frac hn$ for large $n$.

*Density of $B_1$.* Lemma 6 gives $P(x\in B_1)\le\bigl(\frac{1-\varepsilon/4}{1-h^{-1/2}}\bigr)^s\le(1-\frac\varepsilon8)^s\le e^{-\varepsilon s/8}=:\beta$ for large $n$.

*Layers.* By fact (iv), $d\ge c\varepsilon(\log n)^{8.5}$ for large $n$. So $\frac{d-j}{j+1}\ge\frac{d-\ell}\ell\ge(\log n)^7$ for $0\le j\le\ell-2$, and the product in Lemma 7 is at least $(\log n)^{7(\ell-1)}\ge n^7\ge n(n+1)^4$. As $s\ge c(\log n)^{4.75}$ and $\ell\log n=O((\log n)^2)$, Lemma 7 gives $P(B_\ell\neq\emptyset)\le2^n(n^{\ell-1}e^{-\varepsilon s/8})^n\to0$ and $\sum_{j<\ell}P(x\in B_j)\le\ell n^{\ell-2}\beta\to0$.

*End.* By Lemma 8, percolation implies $B_\ell\ne\emptyset$ or $F=\{0,1\}^n$. We have $P(x\in F)\le p+\pi+o(1)\le1-\frac a2$ for large $n$. The event $x\in F$ depends on $A_0$ in the ball of radius $\ell$ around $x$. For fixed $k$ and large $n$ there are $k$ vertices with pairwise distances larger than $2\ell$. So $\limsup P_p(\mathrm{perc})\le(1-\frac a2)^k$ for every $k$. ∎

## 5. Proofs of the theorems

*Theorem 3.* This is Proposition U and Proposition L with a suitable $\varepsilon$.

*Theorem 2.* Note that $\theta^*$ stays in the bounded interval $[1-\frac12\log(2\pi)+\frac12\log a,\,1-\frac12\log(2\pi)]$. Let $0<\varepsilon<1$. For $\theta=\theta^*-\varepsilon$, (1.2) gives $\delta\to e^{\varepsilon-1}>1/e$, so $P_{p_\theta}(\mathrm{perc})\to1$ and $p_c\le p_\theta$ for large $n$. For $\theta=\theta^*+\varepsilon$, $\delta\to e^{-\varepsilon-1}<1/e$, so $P_{p_\theta}(\mathrm{perc})\to0$ and $p_c\ge p_\theta$ for large $n$. As $p_\theta$ decreases in $\theta$, $|\theta_c-\theta^*|\le\varepsilon$. The threshold for $n$ is uniform in $r$ because the estimates are. For the second form, $\Lambda'=\Lambda+\log(1-r/n)$ gives $\sqrt\Lambda=\sqrt{\Lambda'}-\frac{\log(1-r/n)}{2\sqrt{\Lambda'}}+O(\Lambda^{-3/2})$. Insert this into $\sqrt\Lambda+\theta_c/\sqrt\Lambda$. ∎

*Theorem 1.* Take $n=m^2$, $r=m$. The hypotheses hold with $a=\frac12$ for large $m$. Here $\Lambda=\log(m^3)=3\log m$, and $a_m=\sqrt{v\Lambda}/n$. So
$$D_m=-\frac{\sqrt v}{n}\frac{\theta_c}{\sqrt\Lambda}=-\theta_c\sqrt{1-\tfrac1m}\;b_m.\tag{5.1}$$
As $\theta^*=1-\frac12\log(2\pi)+\frac12\log(1-\frac1m)\to1-\frac12\log(2\pi)$, Theorem 2 gives $D_m/b_m\to-(1-\frac12\log(2\pi))$. ∎

*Corollary 4.* Here $1-\frac rn=\frac12+O(\frac1n)$, $\sqrt v=\frac{\sqrt n}2(1+O(\frac1{n}))$ and $\Lambda'=\log n+O(\frac1n)$. The second form of Theorem 2 gives $p_c=\frac12+O(\frac1n)-\frac1{2\sqrt n}\bigl(\sqrt{\log n}+\frac{1-\frac12\log(2\pi)+o(1)}{\sqrt{\log n}}\bigr)$. ∎

## 6. Rigorous finite brackets

The same lemmas give rigorous bounds at single finite sizes. The parameters are in `certificate.json`. The program evaluates each condition with outward rounded interval arithmetic and exact integers.

**Proposition F1.** Let $2r\le n$, let $K\ge2$, $J\ge1$, $l\ge1$ and $q\ge16$ be integers with $4\mid q$, let $0<\eta<1$, and put $M_k=(K-k)(J+1)+q$. Let $\omega_1,\dots,\omega_K\in(0,1]$ satisfy $\omega_1\le P(\mathrm{Bin}(n-M_1,p)\ge r+M_1)$ and, for $1\le k<K$ with $N=n-M_{k+1}$ and $t=r+M_{k+1}$,
$$\omega_{k+1}\le(1-\nu_k)P(\mathrm{Bin}(N-s_k,p)\ge t-s_k),\quad s_k=\lfloor(1-\eta)(N-J)\omega_k\rfloor,\quad\nu_k=\eta^{-2}\Bigl(\frac1{(N-J)\omega_k}+\xi_k+\xi_k^2\Bigr)<1,$$
where $\xi_k=\frac2J\log\frac1{\omega_k}\le1$. Let $\beta\ge1-\omega_K$ and $f=\frac nq2^q\beta^{q/4}$. If $\frac34q\lfloor n/q\rfloor\ge r$, condition (2.1) holds with $K'=K+1$, and $2^n(n^lf)^{n^2}<\frac12$, then $P_p(\mathrm{perc})>\frac12$ and $p_c\le p$.

*Proof.* We show $w_k(n-M_k,r+M_k)\ge\omega_k$ by induction. For $k=1$ this is the definition. For the step, $w_k(N-1,t+J)\ge\omega_k$ because $M_k=M_{k+1}+J+1$. Since $e^\xi-1\le\xi+\xi^2$ on $[0,1]$, Lemma 4 bounds the probability of $S<s_k$ by $\nu_k$, and Lemma 3 finishes the step. So $w_K(n-q,r)\ge\omega_K$. As in Step 5, a block has fewer than $\frac34q$ successes with probability at most $\binom q{q/4}\beta^{q/4}\le2^q\beta^{q/4}$. If every block has at least $\frac34q$ successes, $y$ is active after round $K+1$. So $f$ bounds the probability of the opposite. Lemma 5 gives the result. ∎

The program bounds the left side of (2.1) from below by $(n-r+1-l)^l/l!$. When $t-s_k$ is below the mean, it bounds the binomial probability from below by Chebyshev's inequality.

**Proposition F2.** Let $\ell\ge2$, $1\le s<g_1$, $d>\ell$, $g_0=g_1+(\ell-1)d$ and $n\ge4\ell+6$. Let $\pi$ be as in Lemma 6 (or larger) and $\beta=\min(1,(\frac{n\pi}{g_1-s})^s)$. If $(\frac{d-\ell}\ell)^{\ell-1}\ge n(n+1)^4$ and
$$\bigl(p+\pi+(\ell-1)n^{\ell-2}\beta\bigr)^2+2^n(n^{\ell-1}\beta)^n<\tfrac12,$$
then $P_p(\mathrm{perc})<\frac12$ and $p_c\ge p$.

*Proof.* Lemmas 6, 7 and 8 apply. Two vertices at distance larger than $2\ell$ exist and lie in $F$ independently, each with probability at most the bracket. ∎

**Binomial tails in the program.** With $u=\kappa-Np>0$ computed exactly and $\varphi$ from Lemma 1, $\log P(\mathrm{Bin}(N,p)=\kappa)=-Np\,\varphi(\frac u{Np})-N(1-p)\varphi(-\frac u{N(1-p)})-\frac12\log\frac{2\pi\kappa(N-\kappa)}N+R$. By Robbins' form of Stirling's formula, $e^{1/(12j+1)}<j!/(\sqrt{2\pi j}(j/e)^j)<e^{1/(12j)}$, the number $R$ lies between $\frac1{12N+1}-\frac1{12\kappa}-\frac1{12(N-\kappa)}$ and $\frac1{12N}-\frac1{12\kappa+1}-\frac1{12(N-\kappa)+1}$. For $|t|\le\frac1{100}$, $\varphi(t)=\sum_{i\ge2}\frac{(-t)^i}{i(i-1)}$ is summed up to $i=8$. The rest is at most $\frac{|t|^9}{72}\sum_{i\ge0}|t|^i\le\frac{2|t|^9}{72}$. The tail is split into blocks of length $g$. In a block that starts at $\kappa+j$, all ratios are between $1-\tau_{j+g-1}$ and $1-\tau_j$, because $\tau$ is increasing. So the block sum divided by its first term is at most $\frac{1-(1-\tau_j)^g}{\tau_j}\le\frac{1-e^{-g(\tau_j+\tau_j^2)}}{\tau_j}$ for $\tau_j\le\frac12$. It is at least $\frac{1-(1-\tau)^g}{\tau}\ge\frac{1-e^{-g\tau}}\tau$ with $\tau=\tau_{j+g-1}$. The upper bound ends with a geometric series, and the lower bound drops the rest.

**Results.** The enclosures below are rounded outward. For $r=\sqrt n=m$, (5.1) gives $D_m=-\theta_c\sqrt{1-1/m}\,b_m$, so $D_m<0$ in every one of these cases.

__TABLE__

For $r=n/2$ define $\kappa_n$ by $p_c=\frac12-\frac12\sqrt{\frac{\log n}n}-\frac{\kappa_n}{\sqrt{n\log n}}$. By Corollary 4, $\kappa_n\to\frac{2-\log(2\pi)}4=0.04053073\ldots$ The certificates give __KAPPA__.

## 7. Comparison with earlier results

- **Zhu, arXiv:2610.26615, Theorem 1**, is the closest earlier result. It gives the first two terms for $\log n\ll r\le(1-a)n$, that is $\theta_c=o(\Lambda)$ in our notation. Question 1 there asks for the third term and says "we do not even have a conjecture regarding the form of the third-order term". Theorem 2 answers it for $r\ge(\log n)^{20}$. The heuristic in the introduction of that paper balances the first round against the full deficit $\lambda$. It would give an additional term with $\log z$. This term is not there, because newly active vertices help each other during a bounded number of further rounds, and this feedback already starts from about $h=\lambda/z^2$ new neighbours.
- **Koval and Peres, arXiv:2611.33087, Section 4**, is the closest method. For threshold $d$ on tori of degree $2d$ at densities bounded away from 0, they prove an error $O((d\log d)^{-1/2})$ after the second term, by a layered closed set and an exponential recursion for the number of helpers. Our two sections have the same general plan. New here are the vanishing density, the sharp value $1/e$ on both sides, and hence the constant. The tool that makes the upper side sharp is Lemma 4.
- **Majority case.** Balogh, Bollobás and Morris (arXiv:math/0702373, Theorem 1 and Conjecture 1) place the coefficient $\mu$ of $\frac{\log\log n}{\sqrt{n\log n}}$ in $[-2,\frac12]$ and conjecture $\mu=\frac12$. Collares, Erde, Geisler and Kang (arXiv:2507.06597, Theorem 1.5) improve the lower end to $-\frac14$. Corollary 4 shows $\mu=0$, so the conjecture is false. For even $n$ the value $\mu=0$ already follows from Theorem 4.1 of Koval and Peres at side length 4, because the cycle of length 4 is $Q_2$. This is our reading, that paper does not state it. New in Corollary 4 is the constant.

## 8. What stays open

- The range $\log n\ll r<(\log n)^{20}$. The exponent 20 is not optimised. Below about $(\log n)^3$ the Gaussian form of the tail fails, so the third term must change its form there.
- The next term. The proof gives no rate for the $o(1)$. The certificates only bound it at single sizes.
- The certificates start at $m=10^{30}$. Nothing rigorous is claimed for small $m$. A mean field computation (not a proof) suggests that $D_m$ is positive for $m$ below a few million. Simulations of small cubes can therefore not show the asymptotic sign.

````

### TOOL RESULT  2026-12-29T14:04:02

````
File created successfully at: /WORK/PC-9013666/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-29T14:04:48

````
command:
cd /WORK/PC-9013666; python3 - <<'E'
p='runs/tail.py'; t=open(p).read()
a=t.index("def test_layers"); b=t.index("# ----------------------------------------------------------------\ndef main")
t=t[:a]+'''def sets(A, n, r, g0, g1, d, ell):
    H = ~A & (nb(A, n) >= r - g0); B = [nb(H, n) >= g1]
    for _ in range(ell - 1): B.append(nb(B[-1], n) >= d)
    return H, B

def test_closed(seed, want=300):
    """Lemma 8 on random instances with B_ell empty and A_0 < F < everything.  Returns (all closed, number, control)"""
    rng = np.random.default_rng(seed); ok = True; closed = 0; ctl = False
    for _ in range(20000):
        if closed >= want: break
        n = int(rng.integers(8, 11)); A = rng.random(1 << n) < rng.uniform(.05, .35)
        r = int(rng.integers(4, n)); g1 = int(rng.integers(1, 4)); d = int(rng.integers(1, 5)); ell = int(rng.integers(2, 4))
        for g0 in (g1 - 1 + (ell - 1) * (d - 1), max(0, g1 - 2)):
            H, B = sets(A, n, r, g0, g1, d, ell)
            if B[-1].any(): continue
            F = A | H
            for x in B[:-1]: F = F | x
            if F.all() or not (F & ~A).any(): continue
            isclosed = not np.any(~F & (nb(F, n) >= r))
            if g0 >= g1 - 1 + (ell - 1) * (d - 1): ok &= isclosed; closed += 1
            elif not isclosed: ctl = True                                               # control: gap too small
    return ok, closed, ctl

def test_witness(seed, trials=300):
    """outward witness counts of Lemma 7 (layers) and Lemma 5 (inactive vertices)"""
    rng = np.random.default_rng(seed); ok = True; wit = 0; stab = 0
    for _ in range(trials):
        n = int(rng.integers(8, 11)); A = rng.random(1 << n) < rng.uniform(.02, .45)
        r = int(rng.integers(3, n)); g1 = int(rng.integers(1, 5)); d = int(rng.integers(1, 5)); ell = int(rng.integers(2, 5))
        H, B = sets(A, n, r, g1 + (ell - 1) * d, g1, d, ell)
        ys = np.flatnonzero(B[ell - 1])
        if len(ys):
            T = outward(int(ys[0]), [B[ell - 2 - j] for j in range(ell - 1)], n); lb = Fr(1); wit += 1
            for j, sz in enumerate(T): lb = lb * max(d - j, 0) / (j + 1); ok &= sz >= lb
        X = [A]
        for _j in range(6): X.append(X[-1] | (nb(X[-1], n) >= r))
        for l in (1, 2, 3):
            ys = np.flatnonzero(~X[2 + l])
            if len(ys):
                T = outward(int(ys[0]), [~X[2 + l - 1 - j] for j in range(l)], n); lb = Fr(1); stab += 1
                for j, sz in enumerate(T): lb = lb * max(n - r + 1 - j, 0) / (j + 1); ok &= sz >= lb
    return ok, wit, stab

'''+t[b:]
a=t.index("    lay, c2, cc = test_layers(1)"); b=t.index("    base = enc")
t=t[:a]+'''    clo, ncl, c2 = test_closed(1); print('closed sets on Q_8..Q_10: %s in %d nontrivial cases, control with a small gap fails: %s' % (clo, ncl, c2))
    wit, nw, ns = test_witness(2); print('witness counts on Q_8..Q_10: %s in %d layered and %d inactive cases' % (wit, nw, ns))
    lay = clo and wit and min(ncl, nw, ns) >= 100
'''+t[b:]
open(p,'w').write(t)
p='out/proof.md'; t=open(p).read()
t=t.replace("This term is not there, because newly active vertices help each other during a bounded number of further rounds, and this feedback already starts from about $h=\\lambda/z^2$ new neighbours.","This term is not there. The first round need not cover the full deficit. About $h=\\lambda/z^2$ new neighbours are enough to start the feedback over the following rounds.")
t=t.replace("Below about $(\\log n)^3$ the Gaussian form of the tail fails, so the third term must change its form there.","Below about $(\\log n)^3$ the Gaussian form of the tail in Lemma 1 fails ($z^3/\\sigma$ no longer tends to 0), so we expect a different form of the expansion there.")
open(p,'w').write(t)
E
python3 runs/build.py >/dev/null; rm -rf out/src/__pycache__; cat > runs/quick.py <<'E'
import importlib.util,time
s=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
for sd in (1,5,6):
    t=time.time(); print(v.test_closed(sd),v.test_witness(sd+1),round(time.time()-t,1))
E
python3 -I runs/quick.py
````

### TOOL RESULT  2026-12-29T14:04:53

````
(True, 300, True) (True, 291, 759) 1.4
(True, 300, True) (True, 295, 741) 1.5
(True, 300, True) (True, 293, 761) 1.4
````

### TOOL CALL Bash  2026-12-29T14:05:05

````
command:
cd /WORK/PC-9013666; cat > runs/mf_indep.py <<'E'
# independent: tangency of x*h = n(1-p)P(Bin(n,p)>=r-xh), tail by Lugannani-Rice in plain mp floats
from mpmath import *
mp.dps=80
def tl(n,p,k):                      # P(Bin>=k), saddle point with continuity correction via Bahadur-Rao form
    q=k/n; I=n*(q*log(q/p)+(1-q)*log((1-q)/(1-p))); w=sqrt(2*I)
    return erfc(w/sqrt(2))/2
def theta(n,r):
    v=r*(1-r/n); L=log(n*n/r)
    def gap(th):
        lam=sqrt(v)*(sqrt(L)+th/sqrt(L)); p=(r-lam)/n; s=sqrt(n*p*(1-p)); h=s*s/lam
        f=lambda x: log(x*h)-log(n*(1-p)*tl(n,p,r-x*h))
        a,b=mpf('.5'),mpf(2)
        for _ in range(90):
            c,d=a+(b-a)/3,b-(b-a)/3
            if f(c)<f(d): a=c
            else: b=d
        return f(a)
    a,b=mpf(-1),mpf(1)
    for _ in range(40):
        c=(a+b)/2
        if gap(c)>0: b=c      # fixed point exists: no percolation: p too small: theta too large
        else: a=c
    return a
import sys
for nm,n,r in [('sqrt_1e30',mpf(10)**60,mpf(10)**30),('sqrt_1e40',mpf(10)**80,mpf(10)**40),('fifth_1e60',5*mpf(10)**60,mpf(10)**60),('half_1e60',2*mpf(10)**60,mpf(10)**60)]:
    if nm==sys.argv[1]:
        if n>1e70: mp.dps=110
        print(nm,nstr(theta(n,r),6))
E
for x in sqrt_1e30 sqrt_1e40 fifth_1e60 half_1e60; do timeout 80 python3 -I runs/mf_indep.py $x & done
T=/TOOLS
(python3 -I $T/list_issues.py PC-9013666; for a in 2610.26615 2611.33087 2507.06597; do echo "== $a"; timeout 60 python3 -I $T/list_citing.py $a --grep bootstrap,percolation,hypercube,threshold 2>&1 | cut -c1-200 | head -14; done) > runs/cite.log 2>&1 &
cd out; (time timeout 115 python3 -I verify.py; echo exit $?) > ../runs/v2.log 2>&1; cd ..; wait; cut -c1-190 runs/v2.log | tail -24; cat runs/cite.log
````

### TOOL CALL WebSearch  2026-12-29T14:05:06

````
query:
third-order term critical probability r-neighbour bootstrap percolation hypercube threshold sqrt(n) sharp constant

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T14:05:06

````
query:
majority bootstrap percolation hypercube conjecture Balogh Bollobás Morris log log n third term disproved 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-29T14:05:07

````
query:
doctoral thesis majority bootstrap percolation high-dimensional graphs hypercube critical window third term

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T14:05:08

````
query:
github.io OR zenodo bootstrap percolation hypercube critical probability expansion constant "1/e" tangency binomial tail feedback

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T14:05:08

````
query:
bootstrap percolation d-regular high-dimensional graphs general threshold r(d) sharp critical probability asymptotic expansion local tree recursion 2026 arXiv

mode:
standard
````

### TOOL RESULT  2026-12-29T14:07:05

````
half_1e60 -0.269319
fifth_1e60 -0.0340044
sqrt_1e30 0.0786583
sqrt_1e40 0.0792544
[1]   Done                    timeout 80 python3 -I runs/mf_indep.py $x  (wd: /WORK/PC-9013666)
(wd now: /WORK/PC-9013666/out)
[2]   Done                    timeout 80 python3 -I runs/mf_indep.py $x  (wd: /WORK/PC-9013666)
(wd now: /WORK/PC-9013666/out)
[3]   Done                    timeout 80 python3 -I runs/mf_indep.py $x  (wd: /WORK/PC-9013666)
(wd now: /WORK/PC-9013666/out)
[4]-  Done                    timeout 80 python3 -I runs/mf_indep.py $x  (wd: /WORK/PC-9013666)
(wd now: /WORK/PC-9013666/out)
[5]+  Done                    ( python3 -I $T/list_issues.py PC-9013666; for a in 2610.26615 2611.33087 2507.06597;
do
    echo "== $a"; timeout 60 python3 -I $T/list_citing.py $a --grep bootstrap,percolation,hypercube,threshold 2>&1 | cut -c1-200 | head -14;
done ) > runs/cite.log 2>&1
sqrt_1e60  theta_c in [0.07923, 0.08046]  limit value 0.08106147  e*delta(p-)=0.9982  e*delta(p+)=0.99942  ok
sqrt_1e100 theta_c in [0.07971, 0.08094]  limit value 0.08106147  e*delta(p-)=0.99867  e*delta(p+)=0.99989  ok
sqrt_1e300 theta_c in [0.08020, 0.08131]  limit value 0.08106147  e*delta(p-)=0.99927  e*delta(p+)=1.0004  ok
sqrt_1e1000 theta_c in [0.08048, 0.08152]  limit value 0.08106147  e*delta(p-)=0.9994  e*delta(p+)=1.0004  ok
fifth_1e60 theta_c in [-0.03461, -0.03343]  limit value -0.03051031  e*delta(p-)=0.99597  e*delta(p+)=0.99713  ok
low_1e200  theta_c in [0.07989, 0.08095]  limit value 0.08106147  e*delta(p-)=0.99884  e*delta(p+)=0.99989  ok
half_1e40  theta_c in [-0.27915, -0.27063]  limit value -0.2655121  e*delta(p-)=0.99425  e*delta(p+)=1.0027  ok
half_1e60  theta_c in [-0.26991, -0.26880]  limit value -0.2655121  e*delta(p-)=0.99597  e*delta(p+)=0.99706  ok
half_1e200 theta_c in [-0.26723, -0.26612]  limit value -0.2655121  e*delta(p-)=0.99838  e*delta(p+)=0.99947  ok
negative control, exchanged densities rejected: True
exact lemma checks on Q_4: True (2036 checks), control with unlowered threshold fails: True
closed sets on Q_8..Q_10: True in 300 nontrivial cases, control with a small gap fails: True
witness counts on Q_8..Q_10: True in 291 layered and 759 inactive cases
CLAIM 1: PASS  tested: digits of C, and theta_c is within 0.015, 0.0095, 0.002, 0.0015, 0.001, 0.0009 of -C at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000. The limit m -> infinity rests on pr
CLAIM 2: PASS  tested: theta_c within 0.0013 and 0.0045 of theta* at (n,r) = (1e200,1e60) and (5e60,1e60), and the lemmas on small cubes. The limit rests on proof.md, Theorem 2.
CLAIM 3: PASS  tested: e*delta is within 0.02 of 1 at both certified densities in every case. The sharp criterion delta = 1/e in the limit rests on proof.md, Theorem 3.
CLAIM 4: PASS  tested completely, given Propositions F1 and F2: the printed enclosures of theta_c, and D_m < 0, at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000.
CLAIM 5: PASS  tested: kappa enclosures 1e40: [0.03391, 0.03815], 1e60: [0.03845, 0.03901], 1e200: [0.03971, 0.04027] for r = n/2, limit value in [0.0405307, 0.0405308]. The limit rests on p
time 44 s

real	0m44.278s
user	1m45.175s
sys	0m0.108s
exit 0
0 issue(s) name PC-9013666
== 2610.26615
== public issues that name 2610.26615: 0
== papers that cite 2610.26615: 0, 0 with bootstrap/percolation/hypercube/threshold
== 2611.33087
== public issues that name 2611.33087: 0
== papers that cite 2611.33087: FAILED, use a web search for the title instead
== 2507.06597
== public issues that name 2507.06597: 0
== papers that cite 2507.06597: FAILED, use a web search for the title instead
````

### TOOL RESULT  2026-12-29T14:07:10

````
Web search results for query: "doctoral thesis majority bootstrap percolation high-dimensional graphs hypercube critical window third term"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/math/0702373"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0702373"},{"title":"Majority bootstrap percolation on the permutahedron and other high-dimensional graphs","url":"https://arxiv.org/pdf/2507.06597"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2503.12607"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2503.12607v1"},{"title":"api.drum.lib.umd.edu","url":"https://api.drum.lib.umd.edu/server/api/core/bitstreams/[id]/content"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0702373"},{"title":"Majority bootstrap percolation on the hypercube","url":"https://digitalcommons.memphis.edu/facpubs/5082/"},{"title":"Bootstrap percolation on the hypercube","url":"https://arxiv.org/pdf/2610.26615"},{"title":"Majority bootstrap percolation on the hypercube","url":"https://arxiv.org/pdf/math/0702373"}]

The search didn't turn up a doctoral thesis matching all of your terms. The closest is a University of Maryland thesis on bootstrap percolation. It covers asymptotics of the critical probability on the binary hypercube across regimes of the threshold r, and it also treats modified hypercubes with extended neighborhoods. The thesis determines asymptotics of the critical probability pc on the binary n-dimensional hypercube for several regimes of r. It also modifies the hypercube to allow vertices at distance 2 or more. I could not confirm from the results whether it addresses majority percolation specifically or a third-term expansion.

The third-term result you're asking about comes from the Balogh, Bollobás and Morris line of work. One 2025 paper says that Balogh, Bollobás and Morris established sharp bounds on the critical probability for the hypercube up to the third term. The original paper, "Majority bootstrap percolation on the hypercube," is on arXiv (math/0702373) and was published in Combinatorics, Probability and Computing in 2009. It treats the critical window and sharp threshold for majority percolation on the hypercube.

Later work extends these results. Zhu's 2025 paper gives second-order estimates for hypercubes with extended neighborhoods. Collares, Erde, Geisler and Kang study majority percolation on high-dimensional graphs, including the permutahedron.


````

### TOOL RESULT  2026-12-29T14:07:10

````
Web search results for query: "bootstrap percolation d-regular high-dimensional graphs general threshold r(d) sharp critical probability asymptotic expansion local tree recursion 2026 arXiv"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2406.17486"},{"title":"Majority bootstrap percolation on the permutahedron and other high-dimensional graphs","url":"https://arxiv.org/html/2507.06597v1"},{"title":"Universal behaviour of majority bootstrap percolation on high-dimensional geometric graphs","url":"https://ar5iv.labs.arxiv.org/html/2406.17486"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1806.02903v2"},{"title":"A Sharp Threshold for Bootstrap Percolation in a Random Hypergraph","url":"https://arxiv.org/pdf/1806.02903"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1806.02903v2"},{"title":"21 EJP650","url":"https://projecteuclid.org/journals/electronic-journal-of-probability/volume-26/issue-none/A-sharp-threshold-for-bootstrap-percolation-in-a-random-hypergraph/10.1214/21-EJP650.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2503.12607"},{"title":"openresearch-repository.anu.edu.au","url":"https://openresearch-repository.anu.edu.au/entities/publication/[id]/full"},{"title":"The sharp threshold for bootstrap percolation in all dimensions","url":"https://arxiv.org/pdf/1010.3326"}]

The search didn't turn up a 2026 paper matching all of your criteria (general threshold r(d), sharp critical probability, asymptotic expansion, local tree recursion). It did surface closely related work.

- **Majority bootstrap on regular graphs:** For d-regular graphs, majority bootstrap percolation is r-neighbour bootstrap percolation with r = d/2. Balogh, Bollobás and Morris showed that under some mild expansion assumptions, this holds even for much larger graphs than small-order regular graphs.
- **Hypercube and related graphs:** A 2025 arXiv paper (2503.12607) studies the infection threshold r = N/2 on generalized hypercubes. It notes that in Section 9 of [12], two open questions were posed: characterizing d-regular graphs for which the critical probability is of the form d^{-a} with 0 < a < 1, and investigating the behavior of the critical probability for d-regular graphs with infection threshold r = √d. This is the closest match to your question about general r(d) on regular graphs.
- **Sharp threshold in grids:** Balogh, Bollobás, Duminil-Copin and Morris gave a sharp threshold in all dimensions for r-neighbour bootstrap percolation on grids.
- **Random hypergraphs:** Morrison and Noel proved a sharp threshold for bootstrap percolation on randomly sampled hyperedges from an approximately d-regular r-uniform hypergraph, using the differential equations method.

Sources: arXiv 2503.12607 (generalized hypercube, r = N/2); arXiv 2507.06597 (majority bootstrap on permutahedron and high-dimensional graphs); arXiv 2406.17486 (majority bootstrap on high-dimensional geometric graphs); arXiv 1010.3326 (sharp threshold in all dimensions). I did not check for an asymptotic expansion or local tree recursion result, so a follow-up search on those terms may be needed.


````

### TOOL RESULT  2026-12-29T14:07:10

````
Web search results for query: "majority bootstrap percolation hypercube conjecture Balogh Bollobás Morris log log n third term disproved 2026"

Links: [{"title":"Universal behaviour of majority bootstrap percolation on high-dimensional geometric graphs","url":"https://arxiv.org/pdf/2406.17486"},{"title":"Universal behaviour of majority bootstrap percolation on high-dimensional geometric graphs","url":"https://arxiv.org/html/2406.17486"},{"title":"Majority bootstrap percolation on the permutahedron and other high-dimensional graphs - ScienceDirect","url":"https://www.sciencedirect.com/science/article/pii/S0195669826000156"},{"title":"Bootstrap percolation on the hypercube","url":"https://arxiv.org/pdf/2610.26615"},{"title":"Strong-majority bootstrap percolation on regular graphs with low dissemination threshold","url":"https://arxiv.org/pdf/1503.08310"},{"title":"Review: opg-extremal-4-neighbour-bootstrap-percolation-in-the-hypercube — already proved and Lean-formalized by Wang et al. (Sep 2026) and Noel (Nov 2026) · Issue #287857 · lefttosolve2/open-math-agents · GitHub","url":"https://github.com/lefttosolve2/open-math-agents/issues/287857"},{"title":"Majority bootstrap percolation on the hypercube","url":"https://arxiv.org/pdf/math/0702373"},{"title":"Bootstrap percolation on a generalized Hamming cube","url":"https://arxiv.org/pdf/2412.20982"},{"title":"Maximum Percolation Time on the q-ary Hypercube","url":"https://arxiv.org/pdf/2503.00990"}]

I found no source confirming that the Balogh–Bollobás–Morris majority bootstrap percolation conjecture about the log log n term has been disproved. The results cover related work, and I could not verify the specific claim in your query.

- **Background:** Balogh, Bollobás and Morris showed that majority bootstrap percolation on the hypercube has a phase transition as the initial density rises. They studied this process on the hypercube and showed that there is a phase transition as the density of the initially infected set increases.
- **Follow-up work:** A 2026 paper in the European Journal of Combinatorics extends these critical-window bounds to high-dimensional graphs. Under these stronger assumptions, the authors show that this universal behaviour holds in graphs of superexponential order.
- **Open questions:** A separate arXiv paper notes that the hypercube behaviour for r ≥ 3 is still poorly understood, citing a conjecture from the original Balogh–Bollobás–Morris work. Very little is known about the typical behaviour of the process for r≥3, see for example [8, Conjecture 6.3].
- **Second-order terms:** An arXiv preprint titled "Bootstrap percolation on the hypercube" (arXiv 2610.26615) discusses candidates for the second-order term of the critical probability. Its acknowledgments say the author conjectured the correct form of the second-order term with help from ChatGPT. The snippet doesn't say whether it addresses the log log n third term or any disproof, so I couldn't verify that.

The search did not surface any disproof of the third-term conjecture. A more targeted search for the arXiv listing of 2610.26615 or the Balogh–Bollobás–Morris conjecture would be the next step.


````

### TOOL RESULT  2026-12-29T14:07:10

````
Web search results for query: "third-order term critical probability r-neighbour bootstrap percolation hypercube threshold sqrt(n) sharp constant"

Links: [{"title":"Majority bootstrap percolation on the permutahedron and other high-dimensional graphs","url":"https://arxiv.org/pdf/2507.06597"},{"title":"Bootstrap percolation in high dimensions","url":"https://ar5iv.labs.arxiv.org/html/0907.3097"},{"title":"Higher order corrections for anisotropic bootstrap percolation","url":"https://arxiv.org/pdf/1611.03294"},{"title":"Bootstrap percolation in high dimensions","url":"https://ar5iv.arxiv.org/html/0907.3097"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2503.12607"},{"title":"08 AOP433","url":"https://projecteuclid.org/journals/annals-of-probability/volume-37/issue-4/Bootstrap-percolation-in-three-dimensions/10.1214/08-AOP433.pdf"},{"title":"Bootstrap percolation in high dimensions","url":"https://arxiv.org/pdf/0907.3097"},{"title":"arxiv.org","url":"https://arxiv.org/abs/0907.3097v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1010.3326"},{"title":"A Sharp Threshold for Bootstrap Percolation in a Random Hypergraph","url":"https://arxiv.org/pdf/1806.02903"}]

The search didn't return the explicit third-order formula, so I can only confirm the framework and where it appears.

- **Majority case on the hypercube:** A 2025 arXiv paper on majority bootstrap percolation says that Balogh, Bollobás and Morris established sharp bounds on the critical probability up to the third term. Its Theorem 1.2 states that result, but the excerpt cuts off before the formula (Theorem 1.2 ([8, Theorem 2.1]) Let Q^n be the n-dimensional hypercube and consider the random majority bootstrap percolation process.).
- **Two-neighbour case:** Earlier work gave a coarse threshold, and a sharp threshold for the critical probability in two-neighbour bootstrap percolation on the hypercube was later established. A related source introduces λ ≈ 1.16577 as the smallest positive root of an equation, which appears in the second-order analysis. I could not confirm how that constant relates to the third-order term.
- **Sharp-threshold background:** The sharp threshold for r-neighbour percolation on the grid [n]^d was proved, with the critical probability determined up to a factor of 1 + o(1).

For the exact third-order constant, check Balogh, Bollobás and Morris (the hypercube majority paper, cited as [8] in the 2025 arXiv paper at arxiv.org/pdf/2507.06597), Theorem 2.1, which is the source of the sharp third-term bounds.


````

### TOOL RESULT  2026-12-29T14:07:11

````
Web search results for query: "github.io OR zenodo bootstrap percolation hypercube critical probability expansion constant "1/e" tangency binomial tail feedback"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2503.12607v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2503.12607"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/math/0702373"},{"title":"Universal behaviour of majority bootstrap percolation on high-dimensional geometric graphs","url":"https://arxiv.org/pdf/2406.17486"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/math/0702373"},{"title":"Bootstrap percolation on the hypercube","url":"https://arxiv.org/pdf/2610.26615"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2412.20982"},{"title":"Bootstrap percolation in high dimensions","url":"https://ar5iv.arxiv.org/html/0907.3097"},{"title":"Bootstrap percolation in high dimensions","url":"https://ar5iv.labs.arxiv.org/html/0907.3097"},{"title":"Mathematics > Combinatorics","url":"https://pdf.arxiv.org/abs/math/0702373"}]

I ran one search, but I simplified the query. The operators (OR, site-style filters) and the specific terms "1/e," "tangency," "binomial tail," and "feedback" were dropped, so the results don't address the 1/e tangency question directly. None of the results came from github.io or zenodo.

The results cover critical probability for bootstrap percolation on hypercubes:

- **Majority case (r = n/2):** Balogh, Bollobás and Morris gave bounds of the form 1/2 minus a term of order √(log n / n), with a lower-order correction. Balogh, Bollobás and Morris proved bounds on the critical probability for majority bootstrap percolation on the hypercube with threshold n/2.
- **Expansion structure:** One paper reads the critical probability as an expansion around p = 1/2. In its framing, the first two terms are p₁ = 1/2 and p₂ = −½√(log n / n), with the critical window width bounded by O(log log n / √(n log n)).
- **Intermediate thresholds:** Zhu's work on thresholds r = nᵃ for 3/4 < a < 1 gives second-order terms. The bounds are of the form nᵃ⁻¹ minus a term of order n^(a/2 − 1 + δ), upper bounded by nᵃ⁻¹ minus n^(a/2 − 1).
- **Fixed thresholds:** Random bootstrap percolation places each vertex independently with probability p, and the critical probability is defined as the threshold where percolation becomes likely. Balogh and Bollobás determined it for r = 2 up to a constant, and later work sharpened this.

Nothing I found mentions a 1/e tangency, a binomial tail argument, or a feedback mechanism. If you need those, a follow-up search on the 1/e or binomial-tail terms, with the github.io or zenodo sources named separately, would be the next step.


````

### TOOL CALL Bash  2026-12-29T14:07:31

````
command:
cd /WORK/PC-9013666; T=/TOOLS
rm -f out/runs/find_sqrt_20.log out/runs/find_sqrt_25.log out/runs/cert_sqrt_25.json
(timeout 110 python3 -I out/src/find.py sqrt 1000 0.75 200 0.0012 > out/runs/find_sqrt_1000.log 2>&1) &
for a in 2611.33087 2507.06597 math/0702373; do (sleep $((RANDOM%5)); timeout 60 python3 -I $T/list_citing.py $a --grep hypercube,majority 2>&1 | cut -c1-170 | head -30 > runs/c_${a//\//_}.log) & done
cp runs/mf_indep.py out/src/meanfield_check.py
printf 'theta at the exact tangency of the mean field map, from src/meanfield_check.py (plain floating point, not rigorous)\nhalf_1e60 -0.269319\nfifth_1e60 -0.0340044\nsqrt_1e30 0.0786583\nsqrt_1e40 0.0792544\n' > out/runs/meanfield_check.log
grep -v '^\(real\|user\|sys\|exit\|$\)' runs/v2.log > out/check_output.txt
cat > runs/fin.py <<'E'
import re
exec("P="+re.search(r"PRINTED = (\{.*?\n\})",open('out/verify.py').read(),re.S).group(1)); exec(re.search(r"KP = \{.*\}",open('out/verify.py').read()).group(0))
lab={'sqrt':('10^{%d}','10^{%d}'),'fifth':('5\\cdot10^{%d}','10^{%d}'),'half':('2\\cdot10^{%d}','10^{%d}'),'low':('10^{%d}','10^{%d}')}
lim={'sqrt':'0.08106','low':'0.08106','fifth':'-0.03051','half':'-0.26551'}
rows=['| $n$ | $r$ | $\\theta_c$ lies in | $\\theta^*$ (rounded) |','|---|---|---|---|']
for k,(a,b) in P.items():
    s,e=k.split('_1e'); e=int(e); n,r=(2*e,e) if s=='sqrt' else (e,3*e//10) if s=='low' else (e,e)
    rows.append('| $%s$ | $%s$ | $[%s, %s]$ | $%s$ |'%(lab[s][0]%n,lab[s][1]%r,a,b,lim[s]))
kap=', '.join('$[%s, %s]$ at $n=2\\cdot10^{%s}$'%(v+(k.split('1e')[1],)) for k,v in KP.items())+'.'
t=open('out/proof.md').read().replace('__TABLE__','\n'.join(rows)).replace('the certificates give __KAPPA__.','').replace('__KAPPA__.','these enclosures of $\\kappa_n$: '+kap).replace('\\;b_m','\\,b_m')
open('out/proof.md','w').write(t); print('\n'.join(rows)); print(kap)
E
python3 runs/fin.py; grep -n ';' out/proof.md | head; wait; for f in runs/c_*.log; do echo "== $f"; cat $f; done; cat out/runs/find_sqrt_1000.log | grep ok; grep -rl user out; python3 -c "import mpmath,numpy;print(mpmath.__version__,numpy.__version__)"; ls out/runs; date -u
````

### TOOL RESULT  2026-12-29T14:08:20

````
| $n$ | $r$ | $\theta_c$ lies in | $\theta^*$ (rounded) |
|---|---|---|---|
| $10^{60}$ | $10^{30}$ | $[0.06669, 0.08380]$ | $0.08106$ |
| $10^{80}$ | $10^{40}$ | $[0.07191, 0.07985]$ | $0.08106$ |
| $10^{120}$ | $10^{60}$ | $[0.07923, 0.08046]$ | $0.08106$ |
| $10^{200}$ | $10^{100}$ | $[0.07971, 0.08094]$ | $0.08106$ |
| $10^{600}$ | $10^{300}$ | $[0.08020, 0.08131]$ | $0.08106$ |
| $10^{2000}$ | $10^{1000}$ | $[0.08048, 0.08152]$ | $0.08106$ |
| $5\cdot10^{60}$ | $10^{60}$ | $[-0.03461, -0.03343]$ | $-0.03051$ |
| $10^{200}$ | $10^{60}$ | $[0.07989, 0.08095]$ | $0.08106$ |
| $2\cdot10^{40}$ | $10^{40}$ | $[-0.27915, -0.27063]$ | $-0.26551$ |
| $2\cdot10^{60}$ | $10^{60}$ | $[-0.26991, -0.26880]$ | $-0.26551$ |
| $2\cdot10^{200}$ | $10^{200}$ | $[-0.26723, -0.26612]$ | $-0.26551$ |
$[0.03391, 0.03815]$ at $n=2\cdot10^{40}$, $[0.03845, 0.03901]$ at $n=2\cdot10^{60}$, $[0.03971, 0.04027]$ at $n=2\cdot10^{200}$.
[1]   Done                    ( timeout 110 python3 -I out/src/find.py sqrt 1000 0.75 200 0.0012 > out/runs/find_sqrt_1000.log 2>&1 )
[2]   Done                    ( sleep $((RANDOM%5)); timeout 60 python3 -I $T/list_citing.py $a --grep hypercube,majority 2>&1 | cut -c1-170 | head -30 > runs/c_${a//\//_}.log )
[3]-  Done                    ( sleep $((RANDOM%5)); timeout 60 python3 -I $T/list_citing.py $a --grep hypercube,majority 2>&1 | cut -c1-170 | head -30 > runs/c_${a//\//_}.log )
[4]+  Done                    ( sleep $((RANDOM%5)); timeout 60 python3 -I $T/list_citing.py $a --grep hypercube,majority 2>&1 | cut -c1-170 | head -30 > runs/c_${a//\//_}.log )
== runs/c_2507.06597.log
== public issues that name 2507.06597: 0
== papers that cite 2507.06597: 7, 4 with hypercube/majority
  2026-12-24  Graph bootstrap percolation on the hypercube  2612.40963
  2026-11-24  The tower transition in majority bootstrap percolation  2611.33087
  2026-10-19  Bootstrap percolation on the hypercube  2610.26615
  2024-06-25  Universal behaviour of majority bootstrap percolation on high-dimensional geometric graphs  2406.17486
== runs/c_2611.33087.log
== public issues that name 2611.33087: 0
== papers that cite 2611.33087: 0, 0 with hypercube/majority
== runs/c_math_0702373.log
== public issues that name math/0702373: 0
== papers that cite math/0702373: 80, 23 with hypercube/majority
  2026-12-24  Graph bootstrap percolation on the hypercube  2612.40963
  2026-10-19  Bootstrap percolation on the hypercube  2610.26615
  2026-04-16  Optimal and Near-Optimal Constructions for Bootstrap Percolation in Hypercubes  2604.15534
  2026-04-01  Majority bootstrap percolation on the permutahedron and other high-dimensional graphs  10.1016/j.ejc.2026.104347
  2025-07-09  Majority bootstrap percolation on the permutahedron and other high-dimensional graphs  2507.06597
  2025-03-02  Maximum Percolation Time on the q-ary Hypercube  2503.00990
  2024-06-25  Universal behaviour of majority bootstrap percolation on high-dimensional geometric graphs  2406.17486
  2021-08-01  Majority Vote in Social Networks: Make Random Friends or Be Stubborn to Overpower Elites  2109.14265
  2021-05-27  Majority dynamics: The power of one  2105.13301
  2021-05-24  A Note on the Majority Dynamics in Inhomogeneous Random Graphs  10.1007/s00025-021-01436-z
  2021  Majority rule cellular automata  10.1016/j.tcs.2021.07.035
  2017-11-24  (Biased) Majority Rule Cellular Automata  1711.10920
  2017-11-01  Majority Model on Random Regular Graphs  1711.07423
  2017-03-06  Color War: Cellular Automata with Majority-Rule  10.1007/978-3-319-53733-7_29
  2015-08-11  Majority Bootstrap Percolation on G(n, p)  1508.02671
  2015-06-15  Extremal Bounds for Bootstrap Percolation in the Hypercube  1506.04686
  2015-03-28  Strong-majority bootstrap percolation on regular graphs with low dissemination threshold  1503.08310
  2015-03-24  Majority bootstrap percolation on the random graph G(n,p)  1503.07029
  2014-07-07  Strict Majority Bootstrap Percolation on Augmented Tori and Random Regular Graphs: Exper
[... 1011 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T14:09:06

````
command:
cd /WORK/PC-9013666; rm -rf out/__pycache__ out/src/__pycache__
cat > runs/docs.py <<'E'
import json,re
pf=open('out/proof.md').read()
table=re.search(r"(\| \$n\$ .*?)\n\n",pf,re.S).group(1)
open('out/README.md','w').write(r'''# The third term of the hypercube bootstrap threshold at $r=\sqrt n$

**Result.** Let $n=m^2$ and let $p_c(m)$ be the median density for percolation on $Q_n$ with activation threshold $m$. With $a_m=\sqrt{m(1-m/n)\log(n^2/m)}/n$ and $D_m=p_c(m)-m/n+a_m$,
$$D_m=C\,b_m+o(b_m),\qquad b_m=\frac1{m^{3/2}\sqrt{3\log m}},\qquad C=-\Bigl(1-\tfrac12\log(2\pi)\Bigr)=-0.08106146\ldots$$
So the first nonzero term of $D_m$ is negative. This answers the question as stated, by matching success and failure estimates whose separation is $o(b_m)$.

The proof covers all thresholds $(\log n)^{20}\le r\le(1-a)n$ for fixed $0<a<1$. This is most of the range of Question 1 of Zhu (arXiv:2610.26615), who writes "we do not even have a conjecture regarding the form of the third-order term".

## Claims

1. **Third term.** $D_m=C\,b_m+o(b_m)$ with the scale and constant above. Proved in `proof.md`, Theorem 1.
2. **General threshold.** Uniformly for $(\log n)^{20}\le r\le(1-a)n$, with $\Lambda'=\log\frac{n(n-r)}r$, $p_c=\frac rn-\frac1n\sqrt{r(1-\frac rn)}\bigl(\sqrt{\Lambda'}+\frac{1-\frac12\log(2\pi)+o(1)}{\sqrt{\Lambda'}}\bigr)$. Proved in Theorem 2.
3. **Sharp criterion.** Let $\lambda=r-np$, $\sigma^2=np(1-p)$ and $\delta=n(1-p)P(\mathrm{Bin}(n,p)\ge r)\,\lambda/\sigma^2$. In the critical window, $\limsup\delta<1/e$ gives no percolation and $\liminf\delta>1/e$ gives percolation, with high probability. Proved in Theorem 3.
4. **Finite brackets.** Rigorous enclosures of $p_c$ at $m=10^{30},10^{40},10^{60},10^{100},10^{300},10^{1000}$. They give $D_m<0$ in each case. For $m=10^{60}$, $D_m/b_m\in[-0.08046,-0.07923]$. Propositions F1 and F2 are proved in `proof.md`, and `verify.py` checks their conditions with interval arithmetic.
5. **Majority case.** For $r=\lceil n/2\rceil$, $p_c=\frac12-\frac12\sqrt{\frac{\log n}n}-\frac{2-\log(2\pi)}{4\sqrt{n\log n}}(1+o(1))$. So there is no $\log\log n$ term, against Conjecture 1 of Balogh, Bollobás and Morris. Proved in Corollary 4. For even $n$ the absence of the $\log\log n$ term already follows from Koval and Peres (see below), and the constant is new.

## Rigorous enclosures

$\theta_c$ is defined by $p_c=\frac rn-\frac{\sqrt{r(1-r/n)}}n\bigl(\sqrt\Lambda+\frac{\theta_c}{\sqrt\Lambda}\bigr)$ with $\Lambda=\log(n^2/r)$. For $r=\sqrt n=m$ it equals $-D_m/(b_m\sqrt{1-1/m})$. The theorem says $\theta_c-\theta^*\to0$ with $\theta^*=1-\frac12\log(2\pi)+\frac12\log(1-\frac rn)$. The ends of the intervals are rounded outward.

'''+table+r'''

## Idea of the proof

Newly active neighbours are counted in units of $h=\sigma^2/\lambda$. If $xh$ neighbours of a typical vertex are active, the next round gives $\delta e^xh$. This map has a fixed point exactly when $\delta\le1/e$.

- Failure for $\delta<1/e$: a set built from almost infected vertices and a few layers is closed and is not the whole cube.
- Success for $\delta>1/e$: an outward recursion on subcubes. A pigeonhole argument over slightly shifted thresholds gives the needed second moment bound with no loss of constants.

## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy and mpmath and takes about 2 minutes on one core. It reads `certificate.json`. The output is in `check_output.txt`.

The program fully checks the finite brackets of claim 4 (given Propositions F1 and F2), the digits of $C$, and the combinatorial lemmas on small cubes. The limits $n\to\infty$ in claims 1, 2, 3 and 5 rest on the written proof. The controls are exchanged densities, a threshold that is not lowered, and a gap that is too small. All of them must fail, and they do.

`src/bracket.py` and `src/find.py` are the search that chose the certificate parameters. `src/meanfield_check.py` is separate floating point code for the tangency point. Its four values lie inside the matching enclosures.

## Closest earlier results

- F. Zhu, arXiv:2610.26615, Theorem 1: the first two terms. New here: the third term, with sign and constant.
- V. Koval and Y. Peres, arXiv:2611.33087, Section 4: the closest method. They prove an error bound of the order of the third term for threshold $d$ on tori of degree $2d$ at densities bounded away from 0. They give no constant. New here: vanishing density, the sharp value $1/e$ on both sides, and the constant.
- J. Balogh, B. Bollobás and R. Morris, arXiv:math/0702373, and M. Collares, J. Erde, A. Geisler and M. Kang, arXiv:2507.06597: bounds at scale $\log\log n/\sqrt{n\log n}$ for $r=n/2$.

## What stays open

- Thresholds $\log n\ll r<(\log n)^{20}$.
- The next term and a rate for the $o(1)$.
- Small sizes. A mean field computation (not a proof) suggests $D_m>0$ for $m$ below a few million, so small simulations do not show the asymptotic sign.
''')
R=dict([setup field],claim="full solution",
 title="D_m ~ -(1-log(2 pi)/2) m^(-3/2)/sqrt(3 log m), sharp criterion 1/e, all (log n)^20 <= r <= (1-a)n",
 open_part="The whole question: the first nonzero term of D_m for n = m^2 and threshold m, with sign, scale and coefficient. It also answers Question 1 of Zhu (arXiv:2610.26615) for thresholds from (log n)^20 to (1-a)n.",
 builds_on="None",
 result="For $n=m^2$ and threshold $m$ we prove $D_m = C b_m + o(b_m)$ with $b_m = m^{-3/2}(3\\log m)^{-1/2}$ and $C = -(1-\\frac{1}{2}\\log(2\\pi))$, which lies in $[-0.08106147, -0.08106146]$. The first nonzero term is therefore negative. The proof gives a sharp criterion. With $\\lambda=r-np$, $\\sigma^2=np(1-p)$ and $\\delta = n(1-p)P(Bin(n,p)\\ge r)\\lambda/\\sigma^2$, percolation fails with high probability when $\\delta$ stays below $1/e$ and succeeds when it stays above $1/e$. The result holds uniformly for all thresholds $(\\log n)^{20}\\le r\\le(1-a)n$ with fixed $0<a<1$, with the same constant once the logarithm is written as $\\log(n(n-r)/r)$. Interval arithmetic certificates also give rigorous brackets at single sizes, for example $D_m/b_m$ in $[-0.08046, -0.07923]$ at $m=10^{60}$, and $D_m<0$ at the six certified sizes from $m=10^{30}$ to $m=10^{1000}$. For $r=n/2$ the third term is $-(2-\\log(2\\pi))/(4\\sqrt{n\\log n})$, so there is no $\\log\\log n$ term.",
 checker_note="verify.py checks the finite certificates with outward rounded interval arithmetic and tests the combinatorial lemmas exactly on all initial sets of the 4-cube and on random sets in dimensions 8 to 10, with three kinds of negative controls. The limit statements rest on the written proof in proof.md.",
 sources=["F. Zhu, Bootstrap percolation on the hypercube, https://arxiv.org/abs/2610.26615, Theorem 1 (two terms), introduction (one-round heuristic), Section 6 Question 1 (the open question)",
 "V. Koval, Y. Peres, The tower transition in majority bootstrap percolation, https://arxiv.org/abs/2611.33087, Sections 2.3 and 4, Theorem 4.1, Proposition 4.3, Lemma 4.4 (closest method, compared)",
 "J. Balogh, B. Bollobas, R. Morris, Majority bootstrap percolation on the hypercube, https://arxiv.org/abs/math/0702373, Theorem 1 and Conjecture 1 (majority case, compared)",
 "M. Collares, J. Erde, A. Geisler, M. Kang, Majority bootstrap percolation on the permutahedron and other high-dimensional graphs, https://arxiv.org/abs/2507.06597, Theorem 1.5 (majority case, compared)",
 "A. Geisler, doctoral thesis, TU Graz 2026, https://doi.org/10.3217/4d7vb-d3h43, Theorem 1.3.4 (prior-work search)",
 "F. Zhu, doctoral thesis, University of Maryland 2025, https://api.drum.lib.umd.edu/server/api/core/bitstreams/[id]/content, chapter 4 (prior-work search)"],
 software="Python 3.12.9, mpmath 1.4.1, numpy 2.3.4",
 notes=["Method: count newly active neighbours in units h = sigma^2/lambda. The feedback map x -> delta e^x has a fixed point exactly for delta <= 1/e. A closed layered set gives failure, an outward recursion with a pigeonhole second moment bound gives success.",
 "Hypotheses: n -> infinity, (log n)^20 <= r <= (1-a)n with fixed 0 < a < 1. The question is the case r = sqrt(n).",
 "Closest earlier result: Zhu, arXiv:2610.26615, Theorem 1, which gives two terms. New: the third term with sign and constant.",
 "Closest method: Koval and Peres, arXiv:2611.33087, Section 4, for tori at densities bounded away from 0, with an error bound of this order and no constant. New: vanishing density, the sharp value 1/e and the constant.",
 "For even n the absence of the log log n term at r = n/2 already follows from Theorem 4.1 of Koval and Peres at side 4 (our reading). It contradicts Conjecture 1 of Balogh, Bollobas and Morris. The constant there is new.",
 "Open: log n << r < (log n)^20, a rate for the o(1), and small m. A mean field computation, not a proof, suggests D_m > 0 for m below a few million, so small simulations do not show the asymptotic sign."],
 [setup field])
assert len(R['title'])<=110,len(R['title'])
json.dump(R,open('out/summary.json','w'),indent=1,ensure_ascii=False)
s=open('out/sources.md').read()
s=s.replace("Introduction, sections 2.1 and 4.","Introduction, sections 2.1, 2.3 and 4.")
open('out/sources.md','w').write(s+"\nFinal search on 2026-12-29: five web searches (third term, majority conjecture, theses, personal pages and Zenodo, general thresholds) and the citation lists of arXiv 2610.26615, 2611.33087, 2507.06597 and math/0702373. No source with a third term for thresholds of this kind was found. The search result pages were read, and no further paper was opened.\n")
open('out/log.md','a').write('''- 2026-12-29 13:47 UTC. Public issue search: nothing on this problem. Read the relevant sections of the four closest papers.
- 2026-12-29 13:49 UTC. Found a proof for all thresholds from (log n)^20 to (1-a)n. The pigeonhole second moment bound removes the need for an upper bound on the outward probabilities.
- 2026-12-29 13:51 UTC. First certificate search. The success side failed at middle sizes, because the witness distance was fixed too small for 150 rounds. It became a certificate parameter.
- 2026-12-29 13:52 UTC. Certificates found for m = 1e30 and larger. At m = 1e20 no success certificate was found with the parameters tried. At m = 1e25 the bracket was too wide to fix the sign, so it was dropped.
- 2026-12-29 14:00 UTC. The checker reported FAIL once, because the closed set test had too few nonempty cases (110, required 200). No lemma check failed. The sampling was changed so that only nontrivial cases count.
- 2026-12-29 14:05 UTC. Separate floating point code for the tangency point gives four values inside the matching certified enclosures.
- 2026-12-29 14:08 UTC. Repeated the literature search and the public issue search. Nothing new on this question. Wrote the deliverables.
''')
E
python3 runs/docs.py; grep -n ';' out/*.md out/summary.json out/check_output.txt | head; grep -rnE "user|notes_statement\.md|notes_plan\.md|notes_literature\.md|list_issues\.py" out | head -3
cat >> notes.md <<'E'
## Self-review list (14:10 UTC)
- Direction of bounds: tail 'lo'/'hi' separate, tau at block end for lo, block start for hi. beta floored upward at 1e-50. nu upper, omega lower. min(0,hi) for P(B_1). OK. Tested vs direct sums.
- Printed numbers: outward, PASS compares printed digits (inside()).
- PASS meaning: lines say what is tested, limits rest on proof.md.
- Ends of ranges: r=(log n)^20: h>=c(log n)^9.5, eta z^2->0 (1.58>1), q>>l log n (4.75>1). r=(1-a)n: lost directions cost M p<=M<<h. r^{1/8} beats z in step 4.
- Model: median, simultaneous, p_c infimum. same as question.
- Claim type: full solution for r=sqrt n. General range is stated with its limits.
- Closest earlier named: Zhu Thm 1, Koval-Peres sec 4.
E
ls out; date -u
````

### TOOL RESULT  2026-12-29T14:09:06

````
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
Tue Dec 29 14:09:06 UTC 2026
````

## ASSISTANT  2026-12-29T14:09:11

One last clean run of the released folder, copied elsewhere to confirm it is self-contained, plus a look at the inserted table and the final issue check.

### TOOL CALL Bash  2026-12-29T14:09:14

````
command:
cd /WORK/PC-9013666; D=$(mktemp -d runs/cleanXXXX); cp out/verify.py out/certificate.json $D/; (cd $D && timeout 115 python3 -I verify.py > o.txt 2>&1; echo exit $?); diff <(grep -v '^time' $D/o.txt) <(grep -v '^time' out/check_output.txt) && echo same; tail -c 60 out/check_output.txt; grep -n "Results\.\|KAPPA\|TABLE\|these enclosures" out/proof.md | cut -c1-300; python3 -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],len(d['title']))"; python3 -I /TOOLS/list_issues.py PC-9013666; du -sh out; rm -rf out/__pycache__
````

### TOOL RESULT  2026-12-29T14:09:57

````
exit 0
same
05308]. The limit rests on proof.md, Corollary 4.
time 44 s
185:**Results.** The enclosures below are rounded outward. For $r=\sqrt n=m$, (5.1) gives $D_m=-\theta_c\sqrt{1-1/m}\,b_m$, so $D_m<0$ in every one of these cases.
201:For $r=n/2$ define $\kappa_n$ by $p_c=\frac12-\frac12\sqrt{\frac{\log n}n}-\frac{\kappa_n}{\sqrt{n\log n}}$. By Corollary 4, $\kappa_n\to\frac{2-\log(2\pi)}4=0.04053073\ldots$ The certificates give these enclosures of $\kappa_n$: $[0.03391, 0.03815]$ at $n=2\cdot10^{40}$, $[0.03845, 0.03901]$ at
[setup value] 97
0 issue(s) name PC-9013666
232K	out
````

## ASSISTANT  2026-12-29T14:10:00

Done.

## USER  2026-12-29T14:24:42

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T14:24:45

````
command:
cd /WORK/PC-9013666; date -u; wc notes_review.md; cat notes_review.md; ls -la . out | head -50
````

### TOOL RESULT  2026-12-29T14:24:45

````
Tue Dec 29 14:24:45 UTC 2026
  71 1675 9702 notes_review.md
[setup line removed]
Closest earlier result: Zhu, arXiv:2610.26615, Theorem 1 (two terms, third term asked in Question 1). Closest method: Koval and Peres, arXiv:2611.33087, Theorem 4.1 (error O((d log d)^(-1/2)) on tori at constant density, no constant).
[setup line removed]

# Review report, PC-9013666 (reviewer session 2026-12-29, 14:10 to 14:25 UTC)

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| n = m^2, threshold m on Q_n, product measure, simultaneous permanent updates, p_c = inf{p : P(all active) >= 1/2} | same model, same quantity | proof.md section 0, same definitions |
| a_m = sqrt(m(1-m/n) log(n^2/m))/n and D_m = p_c - m/n + a_m, natural logs | same conventions | Theorem 1 and (5.1): D_m = -theta_c sqrt(1-1/m) b_m. I rederived this by hand. |
| explicit scale b_m > 0 that does not use p_c | settled | b_m = m^(-3/2) (3 log m)^(-1/2) |
| nonzero constant C with D_m = C b_m + o(b_m), with sign | settled | C = -(1 - log(2 pi)/2) = -0.0810614668, negative |
| bracket by success and failure estimates with separation o(b_m) | settled | Proposition U and Proposition L, combined in Theorem 2 |

Nothing was narrowed. "m to infinity through integers" is kept. No hypothesis was added (the general theorem needs (log n)^20 <= r <= (1-a)n, and r = sqrt(n) is inside for large m). "Full solution" is the right claim type.

## What I checked and how

1. Statement. Same model and quantity as the proposal. The conversion from theta_c to D_m/b_m is correct.

2. Proof, line by line (proof.md sections 1 to 6). I found no gap.
   - Lemma 1 (binomial tail). Stirling form, ratio formula tau_j, monotonicity of tau_j, upper and lower geometric bounds all check out by hand. Errors are y^3/sigma and z^3/sqrt(n), both vanish for r >= (log n)^20.
   - Lemma 2 (outward events), Lemma 3 (one step), Lemma 4 (pigeonhole second moment), Lemma 5 (witnesses). Each step rederived. Lemma 4 is the new tool: g(j) = w_k(N-1-j, t+J-j) is nondecreasing by Lemma 2(c), so some j has ratio at most omega^(-1/J), and the pair bound E S'(S'-1) <= N'(N'-1) g(j+1)^2 uses independence from Lemma 2(d). Correct.
   - Proposition U, steps 1 to 6. Index bookkeeping M_k = M_(k+1) + J + 1 is right. The Lemma 1 hypotheses (z/3 <= y_0 <= 2z, n - N <= lambda/a) hold at each use. Step 3 growth constants hold (e^(2.75) = 15.6 >= 10). Step 6 exponent count l - 2 - 2K' = 1 is right.
   - Lemmas 6, 7, 8 and Proposition L. The closed set F is closed because (r - g0 - 1) + (g1 - 1) + (ell-1)(d-1) <= r - 1. The union bound 2^n (n^(ell-1) beta)^n goes to 0 since s = sqrt(h) >> ell log n.
   - Theorems 1, 2, 3 and Corollary 4 follow. (1.2) delta = (1+o(1)) e^(theta* - theta - 1) rederived.
   - Propositions F1 and F2 follow from the same lemmas. e^xi - 1 <= xi + xi^2 on [0,1] holds.
   Own tests, `ref/own_comb.py` (truth tables on Q_4 as big integers, exact rational probabilities, plus random sets on Q_8 to Q_10), log in `runs/own_comb.log`. Zero failures in: Lemma 2(a) 720, 2(b) 1395, 2(c) 1520, 2(d) 486, Lemma 3 672, Lemma 4 full inequality 108 and its second moment step 108, Lemma 5 counts 8069, Lemma 6 348, Lemma 7 counts 2754, Lemma 8 (final active set inside F, tested on the real process) 61 nontrivial cases.

3. Checker. Ran `python3 -I verify.py` in `ref/run/`. All five CLAIM lines PASS, 43 s, output identical to `check_output.txt` apart from the time line.
   - Read every rounding line of `phi`, `tail`, `upper_ok`, `lower_ok`, `theta`. Directions are right everywhere: lower bounds use upper tau, upper bounds use lower tau, the Robbins remainder interval is built with lo and hi on the correct sides, pi is `iv.pi`, there are no stored decimal constants, the geometric closing term is added only on the upper side.
   - Tested the mpmath interval primitives 
[... 7804 more characters cut ...]
````

## ASSISTANT  2026-12-29T14:24:55

Nothing fatal, and six minor points. The reviewer also suggests a second careful read of Lemma 4 and of Proposition U, steps 2 to 4. I'll start with that read, using the text as it is on disk.

### TOOL CALL Bash  2026-12-29T14:24:57

````
command:
cd /WORK/PC-9013666; grep -n "^\*\*Lemma 4\|^\*\*Lemma 5\|^\*\*Step\|^\*\*Proposition\|^## \|conjecture is false" out/proof.md; sed -n '/^\*\*Lemma 4/,/^\*\*Lemma 5/p' out/proof.md; sed -n '/^\*\*Proposition U/,/^\*\*Step 5/p' out/proof.md; sed -n '/^\*\*Proposition F1/,/^\*\*Binomial tails/p' out/proof.md
````

### TOOL RESULT  2026-12-29T14:24:57

````
3:## 0. Setting and results
31:## 1. Asymptotic facts and the binomial tail
63:## 2. The outward process
83:**Lemma 4 (concentration without an upper bound on $w_k$).** Let $J\ge1$, $N\ge J+2$, $k\ge1$, and let $0<\omega\le w_k(N-1,t+J)$. With $S$ as in Lemma 3 and $0<\eta<1$,
88:**Lemma 5 (from one vertex to all).** Let $K'\ge0$, $l\ge1$ be integers with $l\le n-r$. Suppose every vertex is inactive after round $K'$ with probability at most $f$, and
94:## 3. Percolation when $\delta>1/e$
96:**Proposition U.** Fix $\varepsilon\in(0,1)$. If $\delta(p)\ge(1+\varepsilon)/e$ for all large $n$, then $P_p(\mathrm{perc})\to1$, uniformly.
101:**Step 1, first round.** $w_1^*=P(\mathrm{Bin}(n-M_1,p)\ge r+M_1)$. In Lemma 1, $y_0=z+M_1(1+p)/\sigma$, so $y_0^2=z^2+O(M/h)+o(1)=z^2+o(1)$. Hence $w_1^*=(1+o(1))P(\mathrm{Bin}(n,p)\ge r)$ and $x_1\ge(1-o(1))\delta$. For large $n$, $x_1\ge1/e$.
103:**Step 2, recursion.** There is $\varepsilon_n\to0$, depending only on $n,a,B$, such that for $1\le k<K$ with $x_k\ge1/e$,
113:**Step 3, growth.** Let $1/e\le x_k\le5$. Then $x_k^2/(2z^2)\le25/\log n$. As $e^{x-1}\ge x$, for large $n$ the second term in (3.1) is at least $(1-\varepsilon_n)(1+\varepsilon)e^{-25/\log n}x_k\ge(1+\varepsilon/2)x_k$. Let $5\le x_k\le z^2/2$. Then $x_k-x_k^2/(2z^2)\ge\frac34x_k$, and for large $n$ the second term is at least $e^{-1}e^{3x_k/4}\ge2x_k$. The last inequality holds at $x=5$ because $e^{2.75}>15$, and $e^{3x/4-1}/x$ is increasing for $x>4/3$. So $x_k\ge1/e$ is preserved. The value exceeds 5 after at most $1+\log(5e)/\log(1+\varepsilon/2)$ rounds and reaches $z^2/2$ after at most $O(\log\log n)$ further rounds. Hence $x_{k_1}=z^2/2$ for some $k_1\le K-2$, for large $n$.
115:**Step 4, two more rounds.** By (3.2) with $x_k=z^2/2$ and $k=k_1$, $w_{k_1+1}^*\ge(1-o(1))\frac{e^{-z^2/8}}{z\sqrt{2\pi}}$. As $z^2=2\log n-\log r+2\theta+o(1)$, we have $e^{-z^2/8}\ge cn^{-1/4}r^{1/8}\ge cn^{-1/4}(\log n)^{2.5}$. So $w^*_{k_1+1}\ge n^{-1/4}$ for large $n$. Apply Lemma 4 with $k=k_1+1$, $\omega=n^{-1/4}$ and $\eta=\frac12$, with $N=n-M_{k_1+2}$ and $t=r+M_{k_1+2}$. The failure probability is at most $4(2n^{-3/4}+4(\log n)/J)=o(1)$. With $s_0=\lceil\frac12(N-J)n^{-1/4}\rceil\ge\frac13n^{3/4}$, Lemma 3 gives $w^*_{k_1+2}\ge(1-o(1))P(\mathrm{Bin}(N-s_0,p)\ge t-s_0)$. The mean of this binomial exceeds $t-s_0$ by $s_0(1-p)-\lambda-M_{k_1+2}(1+p)\ge\frac a4n^{3/4}$ for large $n$, since $\lambda+2M\le3\lambda=O(\sqrt{n\log n})$. Its variance is at most $n$. By Chebyshev's inequality it is below $t-s_0$ with probability at most $16a^{-2}n^{-1/2}$. So $w^*_{k_1+2}\ge1-\beta_n$ with $\beta_n\to0$. By monotonicity in all three arguments, $w_K(n-q,r)\ge w^*_{k_1+2}\ge1-\beta_n$.
117:**Step 5, stretched exponential decay.** Fix a vertex $y$. Choose $\lfloor n/q\rfloor$ disjoint blocks $I$ of $q$ directions. For $i\in I$ consider the event $W_K^r(y+e_i,[n]\setminus I)$. Inside one block these events are independent by Lemma 2(d) and have probability at least $1-\beta_n$. The probability that more than $aq/4$ of them fail is at most $2^q\beta_n^{aq/4}\le e^{-q}$ as soon as $\beta_n\le(2e)^{-4/a}$. If this happens in no block, at least $(1-\frac a4)(n-q)\ge(1-a)n\ge r$ neighbours of $y$ are active after round $K$, by Lemma 2(a), and $y$ is active after round $K'=K+1$. So $y$ is inactive after round $K'$ with probability at most $f=ne^{-q}$.
119:**Step 6, all vertices.** Use Lemma 5 with $l=2K'+3$. The left side of (2.1) is at least $(an/2)^l/l!$, and $(an/2)^l/(l!\,n^2(n+1)^{2K'})=n\,(a/2)^l(1+1/n)^{-2K'}/l!$. As $l=O((\log\log n)^2)$, we have $(2/a)^ll!=n^{o(1)}$, so (2.1) holds for large $n$. Lemma 5 gives $P_p(\text{not perc})\le2^n(n^{l+1}e^{-q})^{n^2}$. Here $q\ge c(\log n)^{4.75}$ and $(l+1)\log n=o(q)$. So the bound tends to 0. ∎
121:## 4. No percolation when $\delta<1/e$
141:**Proposition L.** Fix $\varepsilon\in(0,1)$. If $\delta(p)\le(1-\varepsilon)/e$ for all large $n$, then $P_p(\mathrm{perc})\to0$, uniformly.
153:## 5. Proofs of t
[... 10519 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T14:24:59

````
command:
cd /WORK/PC-9013666; grep -n "minute\|checks the\|The limits\|Small sizes\|against Conj" out/README.md; grep -n "line(\|line = \|os.cpu_count\|M(1) \* 4\|^    if not (0 < p\|def lower_ok" out/verify.py | cut -c1-230; python3 -I /TOOLS/list_issues.py PC-9013666; ls runs/clean*
````

### TOOL RESULT  2026-12-29T14:25:00

````
14:4. **Finite brackets.** Rigorous enclosures of $p_c$ at $m=10^{30},10^{40},10^{60},10^{100},10^{300},10^{1000}$. They give $D_m<0$ in each case. For $m=10^{60}$, $D_m/b_m\in[-0.08046,-0.07923]$. Propositions F1 and F2 are proved in `proof.md`, and `verify.py` checks their conditions with interval arithmetic.
15:5. **Majority case.** For $r=\lceil n/2\rceil$, $p_c=\frac12-\frac12\sqrt{\frac{\log n}n}-\frac{2-\log(2\pi)}{4\sqrt{n\log n}}(1+o(1))$. So there is no $\log\log n$ term, against Conjecture 1 of Balogh, Bollobás and Morris. Proved in Corollary 4. For even $n$ the absence of the $\log\log n$ term already follows from Koval and Peres (see below), and the constant is new.
44:`python3 -I verify.py` from inside this folder. It needs numpy and mpmath and takes about 2 minutes on one core. It reads `certificate.json`. The output is in `check_output.txt`.
46:The program fully checks the finite brackets of claim 4 (given Propositions F1 and F2), the digits of $C$, and the combinatorial lemmas on small cubes. The limits $n\to\infty$ in claims 1, 2, 3 and 5 rest on the written proof. The controls are exchanged densities, a threshold that is not lowered, and a gap that is too small. All of them must fail, and they do.
60:- Small sizes. A mean field computation (not a proof) suggests $D_m>0$ for $m$ below a few million, so small simulations do not show the asymptotic sign.
60:    if not (0 < p < 1 and 2 * r <= n and K >= 2 and J >= 1 and q >= 16 and q % 4 == 0 and 0 < eta < 1): return False
62:    if M(1) * 4 > r: return False
99:def lower_ok(n, r, p, g1, d, ell, s):
101:    if not (0 < p <= Fr(1, 2) and ell >= 2 and 1 <= s < g1 and d > ell and n >= 4 * ell + 6): return False
320:    with Pool(min(4, os.cpu_count() or 1)) as pool: jobs = pool.map(check_cert, [certs[x] for x in PRINTED], chunksize=1)
348:    line = lambda i, ok, s: print('CLAIM %d: %s  %s' % (i, 'PASS' if ok else 'FAIL', s))
350:    line(1, res[1], 'tested: digits of C, and theta_c is within ' + ', '.join(lim[x] for x in sq) + ' of -C at m = ' + ', '.join(x[5:] for x in sq) + '. The limit m -> infinity rests on proof.md, Theorem 1.')
352:    line(2, res[2], 'tested: theta_c within 0.0013 and 0.0045 of theta* at (n,r) = (1e200,1e60) and (5e60,1e60), and the lemmas on small cubes. The limit rests on proof.md, Theorem 2.')
354:    line(3, res[3], 'tested: e*delta is within 0.02 of 1 at both certified densities in every case. The sharp criterion delta = 1/e in the limit rests on proof.md, Theorem 3.')
356:    line(4, res[4], 'tested completely, given Propositions F1 and F2: the printed enclosures of theta_c, and D_m < 0, at m = ' + ', '.join(x[5:] for x in sq) + '.')
366:    line(5, res[5], 'tested: kappa enclosures ' + ', '.join('%s: [%s, %s]' % ((x[5:],) + KP[x]) for x in hf) + ' for r = n/2, limit value in [0.0405307, 0.0405308]. The limit rests on proof.md, Corollary 4.')
0 issue(s) name PC-9013666
certificate.json
o.txt
verify.py
````

### TOOL CALL Bash  2026-12-29T14:25:39

````
command:
cd /WORK/PC-9013666; cp out/check_output.txt runs/check_before_review.txt
cat > runs/fix.py <<'E'
import json
def sub(path, pairs):
    t=open(path).read()
    for a,b in pairs:
        assert t.count(a)==1,(path,t.count(a),a[:70]); t=t.replace(a,b)
    open(path,'w').write(t)
sub('out/proof.md',[
 (r"**Proposition F1.** Let $2r\le n$, let $K\ge2$, $J\ge1$, $l\ge1$ and $q\ge16$ be integers with $4\mid q$, let $0<\eta<1$, and put $M_k=(K-k)(J+1)+q$.",
  r"**Proposition F1.** Let $0<p<1$, let $K\ge2$, $J\ge1$, $1\le l\le n-r$ and $q\ge4$ be integers with $4\mid q$, let $0<\eta<1$, and put $M_k=(K-k)(J+1)+q$. Assume $M_1<n$."),
 (r"\omega_{k+1}\le(1-\nu_k)P(\mathrm{Bin}(N-s_k,p)\ge t-s_k),\quad s_k=\lfloor(1-\eta)(N-J)\omega_k\rfloor,\quad\nu_k=",
  r"\omega_{k+1}\le(1-\nu_k)P(\mathrm{Bin}(N-s_k,p)\ge t-s_k),\quad\nu_k="),
 (r"where $\xi_k=\frac2J\log\frac1{\omega_k}\le1$. Let",
  r"where $\xi_k=\frac2J\log\frac1{\omega_k}\le1$ and $s_k$ is any integer with $0\le s_k\le(1-\eta)(N-J)\omega_k$. Let"),
 (r"because $M_k=M_{k+1}+J+1$. Since $e^\xi-1\le\xi+\xi^2$ on $[0,1]$, Lemma 4 bounds the probability of $S<s_k$ by $\nu_k$, and Lemma 3 finishes the step.",
  r"because $M_k=M_{k+1}+J+1$. Lemma 4 applies because $N-J-2=n-M_k-1\ge0$. The event $S<s_k$ implies $S<(1-\eta)(N-J)\omega_k$. Since $e^\xi-1\le\xi+\xi^2$ on $[0,1]$, Lemma 4 bounds its probability by $\nu_k$. Lemma 3 holds for every integer $0\le s_0\le N$, so it may be used with $s_0=s_k$, and this finishes the step."),
 ("The program bounds the left side of (2.1) from below by",
  "**What the program tests for F1.** It takes for $s_k$ the integer part of a lower bound of $(1-\\eta)(N-J)\\omega_k$ from interval arithmetic. This can be smaller than the integer part of the number itself, and F1 allows it. The program is also more restrictive than F1. It demands $2r\\le n$, $l\\le n/4$, $4M_1\\le r$ and $q\\ge16$. The first two give $l\\le n-r$, and the third gives $M_1<n$. The number $\\beta$ is replaced by $10^{-50}$ when it is smaller, which only weakens the bound. The program bounds the left side of (2.1) from below by"),
 ("each with probability at most the bracket. ∎",
  "each with probability at most the bracket. ∎\n\n**What the program tests for F2.** It also demands $p\\le\\frac12$, $g_0+s<r$ and $r-g_0-s>(n-s)p$. These are not needed for F2. They only ensure that the tail bound below can be used."),
 (r"Corollary 4 shows $\mu=0$, so the conjecture is false. For even $n$",
  r"Corollary 4 gives $\mu=0$. This contradicts Conjecture 1, and it is consistent with the proven range $[-\frac14,\frac12]$. For even $n$"),
 ("- The certificates start at $m=10^{30}$. Nothing rigorous is claimed for small $m$.",
  "- The certificates start at $m=10^{30}$. Nothing is certified for moderate or small $m$, and the asymptotic theorems do not say from which $m$ on the sign is negative."),
])
sub('out/README.md',[
 ("It needs numpy and mpmath and takes about 2 minutes on one core.","It needs numpy and mpmath. It uses up to 4 worker processes and takes about 45 seconds with them, or about __ONE__ seconds on a single core."),
 ("The limits $n\\to\\infty$ in claims 1, 2, 3 and 5 rest on the written proof.","**What PASS means.** For claim 4 the whole statement is checked, given Propositions F1 and F2. For claims 1, 2, 3 and 5, PASS covers only finite checks: the certificates agree with the claim at the listed sizes, and the lemmas hold on small cubes. The limits $n\\to\\infty$ in these four claims are proved in `proof.md` and are not machine checked. Each output line says so."),
 ("So there is no $\\log\\log n$ term, against Conjecture 1 of Balogh, Bollobás and Morris.","So there is no $\\log\\log n$ term. This contradicts Conjecture 1 of Balogh, Bollobás and Morris, and it is consistent with the range proved by Collares, Erde, Geisler and Kang."),
 ("- Small sizes. A mean field","- Moderate and small sizes. The certificates start at $m=10^{30}$, and nothing is certified below. A mean field"),
])
P=[("line = lambda i, ok, s: print('CLAIM %d: %s  %s' % (i, 'PASS' if ok else 'FAIL', s))",
 "line = lambda i, ok, s: print('CLAIM %d: %s (%s)  %s' % (i, 'PASS' if ok else 'FAIL', 'full check, given F1 and F2' if i == 4 else 'finite checks only, limit not machine checked', s))"),
 ("The limit m -> infinity rests on proof.md, Theorem 1.","The limit m -> infinity is proved in proof.md, Theorem 1."),
 ("The limit rests on proof.md, Theorem 2.","The limit is proved in proof.md, Theorem 2."),
 ("The sharp criterion delta = 1/e in the limit rests on proof.md, Theorem 3.","The sharp criterion delta = 1/e in the limit is proved in proof.md, Theorem 3."),
 ("'tested completely, given Propositions F1 and F2: the printed","'tested: the printed"),
 ("The limit rests on proof.md, Corollary 4.","The limit is proved in proof.md, Corollary 4."),
 ("(Proposition F1)\"\"\"","(Proposition F1).\n    The tests 2r <= n, l <= n/4 and 4 M_1 <= r are stronger than F1 needs. They imply l <= n-r and M_1 < n.\"\"\""),
 ("s = int(lo((1 - I(eta)) * I(N - J) * o))","s = int(lo((1 - I(eta)) * I(N - J) * o))         # any integer 0 <= s <= (1-eta)(N-J)om is allowed in F1")]
sub('out/verify.py',P); sub('out/src/bracket.py',P[-2:]); sub('runs/tail.py',P[:-2])
d=json.load(open('out/summary.json'))
d['checker_note']="verify.py checks the brackets of claim 4 in full with outward rounded interval arithmetic, given Propositions F1 and F2. For claims 1, 2, 3 and 5 it checks finite consistency only (certificates at eleven sizes, lemmas exactly on the 4-cube and on random sets in dimensions 8 to 10, three kinds of negative controls), and their limits are proved in proof.md and not machine checked."
n=d['notes']; i=[k for k,x in enumerate(n) if x.startswith('For even n')][0]
n[i]="At r = n/2 the result contradicts Conjecture 1 of Balogh, Bollobas and Morris and is consistent with the range proved by Collares, Erde, Geisler and Kang. For even n the absence of the log log n term already follows from Theorem 4.1 of Koval and Peres at side 4 (our reading). The constant there is new."
i=[k for k,x in enumerate(n) if x.startswith('Open:')][0]
n[i]="Open: log n << r < (log n)^20, a rate for the o(1), and moderate or small m. The certificates start at m = 10^30. A mean field computation, not a proof, suggests D_m > 0 for m below a few million, so small simulations do not show the asymptotic sign."
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 runs/fix.py && cd out && { (python3 -I verify.py > ../runs/r1.log 2>&1; echo exit $? >> ../runs/r1.log) & (taskset -c 11 python3 -I verify.py > ../runs/r2.log 2>&1; echo exit $? >> ../runs/r2.log) & wait; }; cd ..; tail -8 runs/r1.log | cut -c1-260; tail -2 runs/r2.log; diff <(grep -v '^time\|^CLAIM\|^exit' runs/r1.log) <(grep -v '^time\|^CLAIM' runs/check_before_review.txt) && echo numbers-same; date -u
````

### TOOL RESULT  2026-12-29T14:27:22

````
[1]-  Done                    ( python3 -I verify.py > ../runs/r1.log 2>&1; echo exit $? >> ../runs/r1.log )
[2]+  Done                    ( taskset -c 11 python3 -I verify.py > ../runs/r2.log 2>&1; echo exit $? >> ../runs/r2.log )
witness counts on Q_8..Q_10: True in 291 layered and 759 inactive cases
CLAIM 1: PASS (finite checks only, limit not machine checked)  tested: digits of C, and theta_c is within 0.015, 0.0095, 0.002, 0.0015, 0.001, 0.0009 of -C at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000. The limit m -> infinity is proved in proof.md, Theorem 1.
CLAIM 2: PASS (finite checks only, limit not machine checked)  tested: theta_c within 0.0013 and 0.0045 of theta* at (n,r) = (1e200,1e60) and (5e60,1e60), and the lemmas on small cubes. The limit is proved in proof.md, Theorem 2.
CLAIM 3: PASS (finite checks only, limit not machine checked)  tested: e*delta is within 0.02 of 1 at both certified densities in every case. The sharp criterion delta = 1/e in the limit is proved in proof.md, Theorem 3.
CLAIM 4: PASS (full check, given F1 and F2)  tested: the printed enclosures of theta_c, and D_m < 0, at m = 1e30, 1e40, 1e60, 1e100, 1e300, 1e1000.
CLAIM 5: PASS (finite checks only, limit not machine checked)  tested: kappa enclosures 1e40: [0.03391, 0.03815], 1e60: [0.03845, 0.03901], 1e200: [0.03971, 0.04027] for r = n/2, limit value in [0.0405307, 0.0405308]. The limit is proved in proof.md, Corollary
time 43 s
exit 0
time 103 s
exit 0
numbers-same
Tue Dec 29 14:27:22 UTC 2026
````

## ASSISTANT  2026-12-29T14:27:26

Both runs pass with the same numbers as before: 43 s with four workers and 103 s pinned to one core. Finalising the output file, README and log.

### TOOL CALL Bash  2026-12-29T14:27:31

````
command:
cd /WORK/PC-9013666; sed -i 's/__ONE__/105/' out/README.md; grep -v '^exit' runs/r1.log > out/check_output.txt; rm -rf out/__pycache__ out/src/__pycache__
cat >> out/log.md <<'E'
- 2026-12-29 14:24 UTC. An independent review found no error in the claims and listed six minor points. Public issue search: still nothing on this problem.
- 2026-12-29 14:25 UTC. Second read of Lemma 4 and of steps 2 to 4 of Proposition U, as the review advised. No gap found.
- 2026-12-29 14:26 UTC. Changes after the review. Proposition F1 now allows every integer s_k up to the stated bound, which covers the rounded value in the program. Its hypothesis 2r <= n was replaced by the two conditions the proof uses (l <= n-r and M_1 < n). The stricter tests in the program are listed in the text. The claim lines and the README now say which PASS covers only finite checks. The running time, the wording on Conjecture 1 for the majority case and the remark on uncertified sizes were corrected.
- 2026-12-29 14:27 UTC. Reran the checker with four workers (43 s) and on one core (103 s). All claims pass, and all printed numbers are unchanged.
E
echo "## After review 14:27: all 6 points fixed (F1 text, PASS wording, runtime, BBM wording, small m). Checker rerun, numbers same." >> notes.md
grep -n ';' out/*.md out/summary.json out/check_output.txt | head -3; grep -rnE "user|notes_review\.md|notes_statement\.md|notes_plan\.md|notes_literature\.md|list_issues\.py|__ONE__|conjecture is false" out | head; python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),repr(d['setup field']))"; sed -n '/^\*\*Proposition F1/,/^\*\*Proposition F2/p' out/proof.md | cut -c1-330; sed -n 42,50p out/README.md; grep -c "PASS (" out/check_output.txt; ls out
````

### TOOL RESULT  2026-12-29T14:27:31

````
[setup value] full solution 97 ''
**Proposition F1.** Let $0<p<1$, let $K\ge2$, $J\ge1$, $1\le l\le n-r$ and $q\ge4$ be integers with $4\mid q$, let $0<\eta<1$, and put $M_k=(K-k)(J+1)+q$. Assume $M_1<n$. Let $\omega_1,\dots,\omega_K\in(0,1]$ satisfy $\omega_1\le P(\mathrm{Bin}(n-M_1,p)\ge r+M_1)$ and, for $1\le k<K$ with $N=n-M_{k+1}$ and $t=r+M_{k+1}$,
$$\omega_{k+1}\le(1-\nu_k)P(\mathrm{Bin}(N-s_k,p)\ge t-s_k),\quad\nu_k=\eta^{-2}\Bigl(\frac1{(N-J)\omega_k}+\xi_k+\xi_k^2\Bigr)<1,$$
where $\xi_k=\frac2J\log\frac1{\omega_k}\le1$ and $s_k$ is any integer with $0\le s_k\le(1-\eta)(N-J)\omega_k$. Let $\beta\ge1-\omega_K$ and $f=\frac nq2^q\beta^{q/4}$. If $\frac34q\lfloor n/q\rfloor\ge r$, condition (2.1) holds with $K'=K+1$, and $2^n(n^lf)^{n^2}<\frac12$, then $P_p(\mathrm{perc})>\frac12$ and $p_c\le p$.

*Proof.* We show $w_k(n-M_k,r+M_k)\ge\omega_k$ by induction. For $k=1$ this is the definition. For the step, $w_k(N-1,t+J)\ge\omega_k$ because $M_k=M_{k+1}+J+1$. Lemma 4 applies because $N-J-2=n-M_k-1\ge0$. The event $S<s_k$ implies $S<(1-\eta)(N-J)\omega_k$. Since $e^\xi-1\le\xi+\xi^2$ on $[0,1]$, Lemma 4 bounds its probability

**What the program tests for F1.** It takes for $s_k$ the integer part of a lower bound of $(1-\eta)(N-J)\omega_k$ from interval arithmetic. This can be smaller than the integer part of the number itself, and F1 allows it. The program is also more restrictive than F1. It demands $2r\le n$, $l\le n/4$, $4M_1\le r$ and $q\ge16$. T

**Proposition F2.** Let $\ell\ge2$, $1\le s<g_1$, $d>\ell$, $g_0=g_1+(\ell-1)d$ and $n\ge4\ell+6$. Let $\pi$ be as in Lemma 6 (or larger) and $\beta=\min(1,(\frac{n\pi}{g_1-s})^s)$. If $(\frac{d-\ell}\ell)^{\ell-1}\ge n(n+1)^4$ and
## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy and mpmath. It uses up to 4 worker processes and takes about 45 seconds with them, or about 105 seconds on a single core. It reads `certificate.json`. The output is in `check_output.txt`.

The program fully checks the finite brackets of claim 4 (given Propositions F1 and F2), the digits of $C$, and the combinatorial lemmas on small cubes. **What PASS means.** For claim 4 the whole statement is checked, given Propositions F1 and F2. For claims 1, 2, 3 and 5, PASS covers only finite checks: the certificates agree with the claim at the listed sizes, and the lemmas hold on small cubes. The limits $n\to\infty$ in these four claims are proved in `proof.md` and are not machine checked. Each output line says so. The controls are exchanged densities, a threshold that is not lowered, and a gap that is too small. All of them must fail, and they do.

`src/bracket.py` and `src/find.py` are the search that chose the certificate parameters. `src/meanfield_check.py` is separate floating point code for the tangency point. Its four values lie inside the matching enclosures.

## Closest earlier results
5
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-29T14:27:36

All six points in `notes_review.md` are fixed, and none of them changed a claim or a printed number. The checker passes all five claims, in 43 s with four workers and 103 s on a single core.

- **Running time:** the README now gives both timings.
- **Rounded step in F1:** Proposition F1 now allows any integer up to the stated bound, which covers the rounded value the program uses.
- **Hypotheses in F1:** I replaced `2r ≤ n` with the two conditions the proof uses (`l ≤ n-r` and `M_1 < n`). The program's stricter tests for F1 and F2 are now listed in `proof.md`.
- **Meaning of PASS:** claims 1, 2, 3 and 5 now print "finite checks only, limit not machine checked". Claim 4 prints "full check, given F1 and F2". The README and `summary.json` say the same.
- **Majority conjecture:** the text now says the result "contradicts Conjecture 1" and is consistent with the range already proved.
- **Uncertified sizes:** the text now says that nothing is certified below m = 10^30.

I also did the extra read the reviewer suggested, of Lemma 4 and steps 2 to 4 of Proposition U, and found no gap. This was my own reread, not a second independent reviewer. No public issue on this problem has appeared. `log.md` and `summary.json` are updated.

Done.
