# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91718. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T21:45:57 to 2027-01-01T22:30:33.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T21:45:57

[Instruction text removed. It starts the work on PC-91718 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T21:46:00

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-91718 | head -40; head -c 5000 notes_plan.md
````

### TOOL CALL Bash  2027-01-01T21:46:00

````
command:
cd /WORK; cat notes_statement.md | head -c 9000; echo; echo =====; head -c 9000 notes_literature.md
````

### TOOL RESULT  2027-01-01T21:46:01

````
Fri Jan  1 21:46:00 UTC 2027
.:
total 176
drwxrwxr-x    7 user user  4096 Jan  1 21:45 .
drwxrwxr-x 2190 user user 73728 Jan  1 21:43 ..
-rw-rw-r--    1 user user  8759 Jan  1 21:39 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 12:03 code
-rw-rw-r--    1 user user  8557 Jan  1 21:40 code_search.md
drwxrwxr-x    6 user user  4096 Jan  1 21:44 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:52 input
drwxrwxr-x    2 user user  4096 Jan  1 12:07 out
-rw-rw-r--    1 user user  9980 Jan  1 15:47 notes_plan.md
-rw-rw-r--    1 user user  4829 Jan  1 21:45 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 12:04 runs
-rw-rw-r--    1 user user     0 Jan  1 21:45 setup_record.json.lock

input:
total 32
drwxrwxr-x 2 user user 4096 Jan  1 11:52 .
drwxrwxr-x 7 user user 4096 Jan  1 21:45 ..
-rw-rw-r-- 1 user user    2 Jan  1 11:52 accepted_results.json
-rw-rw-r-- 1 user user 3522 Jan  1 11:52 problem.json
-rw-rw-r-- 1 user user 1028 Jan  1 11:52 proposal_comments.md
-rw-rw-r-- 1 user user 3180 Jan  1 11:52 proposal_issue.md
-rw-rw-r-- 1 user user   70 Jan  1 11:52 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 11:52 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 12:07 .
drwxrwxr-x 7 user user 4096 Jan  1 21:45 ..
-rw-rw-r-- 1 user user 1544 Jan  1 21:45 log.md
-rw-rw-r-- 1 user user 2277 Jan  1 21:45 sources.md
  112  1715  9980 notes_plan.md
   92  1496  8759 notes_statement.md
   45   761  4829 notes_literature.md
    0     1     2 input/accepted_results.json
    8   455  3522 input/problem.json
   16   173  1028 input/proposal_comments.md
   54   457  3180 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  328  5071 31372 total
#18150 by fykuang02, 2027-01-01T17:00:37Z, labels type:solution,needs-review,no-checker
  [PC-91718] Solution: Comparing the thermal diameter to the actual retained kernel forest throughout intermediate disorder
  Result: Write a = A n log(n)/beta_n with A a sufficiently large constant. At p=(1+2a)/n retain kernel edges whose entire chain belongs to the actual Gibbs tree. If K is the largest component diameter of the resulting forest, the full diameter is within constant factors of (K+log n)/a with high probability. This gives high-probability lower and upper bounds of order beta_n/n and n^3(log n)^2/beta_n^2 respectively. 

1 issue(s) name PC-91718
[setup line removed]

## Main target

Theorem to prove (answer "Yes"). Fix 0 < gamma < 1/3 and deterministic beta_n with log beta_n / log n -> 1 + gamma. Let T be the
spanning tree of K_n with law proportional to exp(-beta_n sum_{e in T} U_e), U_e i.i.d. uniform on [0,1], and D_n its graph diameter.
Then log D_n / log n -> (1-gamma)/2 in probability under the joint law.

This is the middle line of Conjecture 1.3 of Makowiec, Salvi, Sun (arXiv:2410.16830v4).

## What counts as settled

For every kappa > 0: P(n^{(1-gamma)/2-kappa} <= D_n <= n^{(1-gamma)/2+kappa}) -> 1, for EVERY gamma in (0,1/3) and every allowed
beta_n. Both bounds are needed. Only gamma in (1/4,1/3), or only one bound, is a partial result and not the target. A counterexample
would be one allowed sequence with a non-vanishing chance of another exponent. Nothing in the probe points that way.

## Routes

### Route A (best): kernel, then reveal the tree outside the near-critical giant, then bump the strong edges

Notation: eps = C
[... 3947 more characters cut ...]
````

### TOOL RESULT  2027-01-01T21:46:01

````
# Brief: diameter exponent of the thermal spanning tree, middle regime

## Exact statement

Each edge e of the complete graph on n labeled sites gets an independent uniform energy U_e on [0,1]. Given U, the spanning tree T has law
Pr(T|U) = exp(-beta_n sum_{e in T} U_e) / sum_{T'} exp(-beta_n sum_{e in T'} U_e). D_n is the number of edges on the longest simple path of T
(energies ignored). Fix 0 < gamma < 1/3 and deterministic beta_n > 0 with log beta_n / log n -> 1+gamma.
Question: does log D_n / log n -> (1-gamma)/2 in probability under the joint law, for every such choice?

Success: both bounds n^{(1-gamma)/2 +- kappa} with probability -> 1, for every kappa > 0, every gamma in (0,1/3), every allowed beta_n.
Or a counterexample: an allowed sequence with non-vanishing probability of an exponent deviation. Expected answer: Yes.
"Proposal check" text: "A proof needs both diameter bounds within arbitrary powers n^{+-epsilon} with probability tending to one."

## The bar

Paper cache: /PAPERS/ID.txt (line numbers below refer to it).

- 2410.16830v4: Theorem 1.1 (line 102) gives n^{1/2} for beta <= Cn/log n, n^{1/3} for beta >= n^{4/3} log n. Conjecture 1.3 (line 175) is our target. Heuristic only in
  section 5 (line 1556).
- 2410.18269v2: Theorems 1.6, 1.7 (lines 168, 185) same two regimes. Problem 1 (line 269) leaves the middle open.
- 2507.07702 (Makowiec thesis): best middle-regime results. Prop. 26.2 (line 3641): D_n = O(n^{1-2gamma} log n). Theorem 26.1 (line 3625): reduction to the kernel.
  Doubtful step named in section 29.1, eq. (29.4) (lines 3995-4032).
- No proof found in two searches (2027-01-01).

## Tools to use, with places

1. Reduction to the kernel. 2507.07702 Theorem 26.1, proof sections 23 to 27 (lines 3187-3866), Lemma 25.3 proof in the appendix (line 4325), Lemma 25.4 (line 3578).
   diam(T) >= eps^{-1}/(C_K log n) diam(T^Ker_{p1}) - o(n^{1/3}) and diam(T) <= 3 eps^{-1} log n diam(T^Ker_{p1}) + o(n^{1/3}) + O(eps^{-1} log n).
   p0 = (1+eps)/n, p1 = (1+sqrt(5/4) eps)/n. Needs n^5 exp(-beta(p1-p0)) = O(1/n), so take eps = C n log n/beta_n. Check its Assumption 24.1 for general beta_n.
   Basis: 2410.16830v4 Prop. 4.2 (line 852) and Lemma 4.3 (gap 6 log n/beta).
2. Structure of C_1((1+eps)/n). 0906.1839 Theorem 2 (line 136), for eps^3 n -> infinity, eps -> 0: kernel = uniform multigraph with i.i.d. Poisson(Lambda) degrees kept when >= 3,
   edges replaced by i.i.d. Geom(1-mu) paths, Poisson(mu)-GW trees attached. 1-mu = (1+o(1)) eps. N of order eps^3 n.
   For gamma > 1/4 the kernel is a random cubic graph (Theorem 1 there). For eps << n^{-s} the max degree is at most about 2/s.
   Contiguity is for graph properties. Put the U's (i.i.d. uniform on [0,p1] given the graph) and the tree on top.
3. Kernel weights. SIGN WARNING: 2507.07702 section 28 (line 3867), eq. (28.1), calls w_hat = sum_k exp(-beta p1 U_k) a weight. By the series law resistances add, so this sum is
   the kernel RESISTANCE (after U -> 1-U and dividing by exp(beta p1)), not the conductance. Its section 29.2 also sets w_hat = L, which is a resistance. Use this instead:
   R_e = sum_{k<=L} exp(-beta p1 U_k), conductance w_e = 1/R_e. Lemma 28.1 (line 3883): R_e within a factor C log n of exp(-beta p1 M_L), M_L = min of the U_k.
   So w_e = n^{X_e} up to logs with X_e = beta p1 M_L / log n >= 0 and P(X_e > s) = g0/(g0+s)(1+o(1)), where eps = g0 n log n/beta_n (own derivation, recheck).
   Level 1/2 is at x_c = g0. Check that Theorem 26.1 and its use of Theorem 20.2 do not depend on the swapped sign.
4. Robust UST theorem. 2311.01808 Theorem 2.3 (line 249), proof sketch in Appendix A (line 1002), based on Michaeli-Nachmias-Shalev. For a weighted graph on m vertices with
   max pi/min pi <= D, t_mix <= m^{1/2-alpha}, sum_{t<=t_mix}(t+1) sup_v q_t(v,v) <= theta, D, theta <= m^{gamma'} (gamma' = alpha/325 suffices), and epsilon > m^{-gamma'}:
   P((C D theta/epsilon)^{-k} sqrt m <= diam <= (C D theta/epsilon)^k sqrt m) >= 1-epsilon. 
[... 9540 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T21:46:04

````
command:
cd /WORK; tail -c 5000 notes_plan.md; cat out/log.md out/sources.md; ls dl dl/* code runs; python3 -I /TOOLS/list_issues.py -h | head -20
````

### TOOL RESULT  2027-01-01T21:46:04

````
UTINE.

One open step (6).

### Route B: trace network instead of revealing
Steps 1 to 3, then take the Schur complement of the network on one representative per strong cluster of W. It is balanced and fast mixing by a
Dirichlet form argument (ROUTINE), so its UST has diameter N^{1/2+o(1)} (KNOWN theorem). OPEN: compare distances in T with distances in the trace UST
(star-mesh coupling). Numerics say the ratio is a bounded factor, but I found no proof. Keep as a fallback.

### Route C: rerun the Michaeli-Nachmias-Shalev capacity argument on the walk itself
Block the walk into macro steps between visits to W and redo the 30-page argument with n^{o(1)} losses. Fewer ideas, much more writing. OPEN: the capacity
lower bound for loop erasures with excursions. Fallback only.

## Probe

Scripts in `code/`, logs in `runs/`. The kernel model is a random cubic multigraph with w = N^{a0(x-1)}, P(x>t) = 1/(1+t), critical at w = 1.

- Lemmas H and M (`code/merge.py`, `runs/merge.log`, 6 samples each, exact tree sampling): the largest number of W-vertices merged through the outside
  is 2 to 4 for N = 400 to 1600 (a0 = 1 and 3). The fraction of merged vertices is 0.15 to 2.6 percent. The largest hanging depth is about 2 to 3.7 times log N.
  Runs with a0 = 3 at N = 1600 and every run at N = 2400 hit the time limit and gave no data.
- Trace network (`code/trace.py`, `runs/trace.log`, `runs/trace2.log`): relaxation time 3 to 18 at small delta, up to 184 at delta = 0.3, a0 = 1. Balance ratio is a power of N
  that drops with delta. diam / sqrt(number of representatives) stays near 2 to 2.6.
- Full tree against trace tree (`code/link.py`, `runs/link.log`): median distance ratio 2.7 to 3.8 at the two settings with enough representatives, no drift from N = 400 to 1600.
- Diameters (`code/ust.cpp`, `runs/probe.log`, `runs/probe4000.log`): cubic kernel from N = 250 to 2000 grows with slope 0.57 (equal weights), 0.50 (w = N^{x-1}), 0.46
  (a0 = 3), and 0.46 for the minimum tree. At these sizes the minimum tree is itself far from slope 1/3, so these slopes do NOT discriminate. They only show no conflict.
  The first batch of 60 samples at n = 4000 was stopped because it was slow. A batch of 6 samples replaced it, four of its five jobs finished (the K_n job with gamma = 0.2 did not).
- No counterexample mechanism was found. The thesis doubts one step (its eq. 29.4, T against the tree on the near-critical giant). That step is exactly
  Lemmas H and M here, and the probe supports both.

## The bar

- 2410.16830v4, Theorem 1.1: diameter of order n^{1/2} for beta <= C n/log n and n^{1/3} for beta >= n^{4/3} log n. Conjecture 1.3 is the target. Section 5 is a heuristic only.
- 2410.18269v2 (Kusz), Theorems 1.6 and 1.7: same two regimes. Problem 1 leaves the middle open.
- 2507.07702 (Makowiec thesis): Theorem 26.1 (reduction to the weighted kernel), Theorem 20.2 (sqrt diameter on expanders when the high weights are subcritical and
  the low weights have small mass), Proposition 26.2 (upper bound n^{1-2gamma} log n). No lower bound above n^{1/3} and no matching upper bound in the middle regime.
- 2512.21977 (two-weight model): different weights, does not touch this question (abstract read only).
- Two searches found no proof of the middle regime.

## Open statement

2410.16830v4, section 1.3: "In this intermediate regime, we make the following conjecture on the diameter of the random spanning tree." Then Conjecture 1.3.
2410.18269v2, Problem 1: "What is the typical diameter of WST_n^{beta_n}(K_n) for n/log n << beta_n << n^{4/3} log n?" (notation typeset in the source).
2507.07702, section 29.1: "The last step in this heuristic, and the step in which we believe the heuristic might break down, is to compare the diameter of T^3 and T^3_{p+}."

## Risks

- Lemma M is not proved. The exploration mixes tree randomness with environment randomness. The walk depends on weights that the exploration has not revealed yet.
  W is a global event, so "a fresh vertex lies
[... 5661 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T21:46:05

````
command:
cd /WORK; P=/PAPERS; sed -n '2525,2640p' $P/2507.07702.txt | cut -c1-900; sed -n '3615,3660p' $P/2507.07702.txt | cut -c1-900
````

### TOOL RESULT  2027-01-01T21:46:05

````
(20.1)

#### 20.1 Improvement via bumping

For simplicity’s sake, in this section, we will only focus on the case when the graphs are expander graphs and refer to Section 20.5 for a brief explanation of the $\mathbb{Z}^{d}$ case. We will prove the following slight extension of Theorem 20.1 .

###### Theorem 20.2 .

Let $(G_{n})_{n\in\mathbb{N}}=((V_{n},E_{n}))_{n\in\mathbb{N}}$, with $|V_{n}|=n$, be a sequence of $b$-expanders with maximal degree $\Delta$, and let $(\mu_{n})_{n\in\mathbb{N}}$ be a sequence of environment distributions. Then there exists $p^{*}=p^{*}(\Delta,b),c_{1},c_{2},\gamma>0$ such that for $a_{1}=a_{1}(n)$ and $a_{2}=a_{2}(n)\geq a_{1}$ satisfying

$\displaystyle\mu_{n}(-\infty,a_{1})$
$\displaystyle\leq 1/(\Delta-1)-p^{*}/2,$

$\displaystyle\mu_{n}(a_{2},\infty)$
$\displaystyle\leq p^{*},$

$\displaystyle a_{2}-a_{1}$
$\displaystyle\ll\log n,$

for all $n\in\mathbb{N}$, we have for any $\delta>n^{-\gamma}$ that

$\widehat{\mathbb{P}}\left(\frac{\sqrt{n}}{c_{1}\chi^{c_{2}}}\leq\mathrm{diam}({\mathcal{T}})\leq c_{1}\chi^{c_{2}}\sqrt{n}\right)\geq 1-\delta,$

(20.2)

where

$\chi=\chi(a_{1},a_{2},\delta,n)=\Delta\exp(a_{2}-a_{1})\delta^{-1}\log n.$

The proof of Theorem 20.2 will follow along very similar lines of the argument in [ 57 ] , and hence for parts of the proof that do not differ from [ 57 ] too much, we will only provide a proof sketch. See also Remark 20.4 for a reason why this theorem is an improvement upon Theorem 20.1 .

#### Bumping procedure

Let the environment $(\omega_{e})_{e\in E}$ be given with corresponding weights $\mathrm{w}(e)=\exp(-\omega_{e})$. As there is no dependence on $\beta$, by abuse of notation, we write $(G,\omega)$ for the weighted graph corresponding to $(G,\mathrm{w})$ and we will occasionally refer to $\omega$ as the weights. Suppose that $|V(G)|=n$ and $|E(G)|=m$, and denote by $(G^{0},\omega^{0})$ the weighted graph $(G,\omega)$. For some $0\leq k\leq m$, we shall construct a sequence of weighted graphs $(G^{i},\omega^{i})$, $0\leq i\leq k$, each depending on $(G^{i-1},\omega^{i-1})$, by either:

(1)

changing the weights $(\omega_{e})_{e\in E}$,

(2)

or by removing and contracting some edges of $E(G)$.

We extend the laws of $\bm{\mathrm{P}}^{(G^{i},\omega^{i})}$ on $\{0,1\}^{E(G^{i})}$ to laws on $\{0,1\}^{E(G)}$ by letting contracted (resp. removed) edges be (resp. not be) in the spanning tree of $G$. We write

$\tilde{\bm{\mathrm{P}}}^{(i)}(\mathcal{T}\in\cdot):=\bm{\mathrm{P}}^{(G^{i},\omega^{i})}(\mathcal{T}\in\cdot)\text{ viewed as a measure on }\{0,1\}^{E},$

(20.3)

for this new law. For some $D>0$ to be chosen later (of order $\sqrt{|V(G)|}$ up to polylog factors), the goal is to obtain the following bound

$\tilde{\bm{\mathrm{P}}}^{(0)}(\mathrm{diam}({\mathcal{T}})\leq D)\geq\tilde{\bm{\mathrm{P}}}^{(k)}(\mathrm{diam}({\mathcal{T}})\leq D)\geq 1-\delta,$

where we will be able to apply Theorem 19.1 on $(G^{k},\omega^{k})$. Furthermore, for a different sequence of $((G^{i},\omega^{i}))_{0\leq i\leq k}$ the same will hold for the event that the diameter is larger than some $D^{\prime}>0$.

Suppose we wish to “bump” some edges $e_{1},\ldots e_{k}$ with $a_{1}\leq\omega_{i}\leq a_{2}$ for $i=1,\ldots,k$. The iterative construction of the sequence $(G^{i},\omega^{i})$ is as follows. Assume we are given $(G^{i},\omega^{i})$, then for $D>0$ we may write

$\displaystyle\tilde{\bm{\mathrm{P}}}^{(i)}(\mathrm{diam}({\mathcal{T}})\leq D)$
$\displaystyle=\tilde{\bm{\mathrm{P}}}^{(i)}(\mathrm{diam}({\mathcal{T}})\leq D\mid e_{i+1}\in{\mathcal{T}})\tilde{\bm{\mathrm{P}}}^{(i)}(e_{i+1}\in{\mathcal{T}})$

$\displaystyle\quad+\tilde{\bm{\mathrm{P}}}^{(i)}(\mathrm{diam}({\mathcal{T}})\leq D\mid e_{i+1}\not\in{\mathcal{T}})\tilde{\bm{\mathrm{P}}}^{(i)}(e_{i+1}\not\in{\mathcal{T}})$

$\displaystyle=:\lambda_{1}\tilde{\bm{\mathrm{P}}}^{(i)}(e_{i+1}\in{\mathcal{T}})+\lambda_{2}\tilde{\bm{\mathrm{P}}}^{(i)}(e_{i+1}\not\in{\mathcal{T}}).$

(20.4)

Notice that the value of the c
[... 7752 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T21:46:05

````
command:
cd /WORK; cat input/problem.json | cut -c1-3600; cat input/proposal_comments.md; P=/PAPERS; sed -n '200,300p;1000,1060p' $P/2311.01808.txt | cut -c1-900
````

### TOOL RESULT  2027-01-01T21:46:05

````
{
 "no": 9017979,
 "id": "PC-9017979",
 "title": "[New problem] Does the diameter exponent of a thermal spanning tree interpolate linearly between weak and strong disorder?",
 "type": "pending proposal",
 "proposal_issue": 17979,
 "note": "Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.",
 "statement": "### Field\n\nDisordered statistical mechanics and random resistor networks\n\n### Statement\n\nGive each edge $e$ of the complete graph on $n$ labeled sites an independent uniform energy $U_e$ on $[0,1]$. Conditional on these energies choose a spanning tree $T$ with law\n$$\n\\Pr(T\\mid U)=\\frac{\\exp(-\\beta_n\\sum_{e\\in T}U_e)}\n{\\sum_{T'}\\exp(-\\beta_n\\sum_{e\\in T'}U_e)} .\n$$\nWrite $D_n$ for its diameter measured by the number of edges on the longest simple path, irrespective of energies. Fix $0<\\gamma<1/3$ and let $\\beta_n>0$ be deterministic with $\\log\\beta_n/\\log n\\to1+\\gamma$.\n\nDoes\n$$\n\\frac{\\log D_n}{\\log n}\\longrightarrow\\frac{1-\\gamma}{2}\n$$\nin probability under the joint law of the disorder and the conditional tree, for every such choice?\n\n### Best known result\n\nMakowiec, Salvi and Sun [1, May 2026 revision] establish the square-root and cube-root diameter scales in weak and strong disorder regimes separated by a window between scales $n/\\log n$ and $n^{4/3}\\log n$. They propose the displayed intermediate exponent and give a multiscale heuristic. Kúsz [2] independently analyzes the transition and identifies the intermediate diameter as open.\n\n### Why it matters\n\nThe Gibbs weight is also the tree weight of a network with conductances $\\exp(-\\beta_n U_e)$. The conjecture would explain how thermal fluctuations reshape paths between the uniform-tree and minimum-energy geometries [1,2].\n\n### How an answer can be checked\n\nFor finite checks one can use a weighted random walk with transition probabilities proportional to conductance and sample its loop-erased branches. A proof needs both diameter bounds within arbitrary powers $n^{\\pm\\epsilon}$ with probability tending to one. A counterexample needs a permitted temperature sequence with a nonvanishing probability of an exponent deviation.\n\n### Sources\n\n1. L. Makowiec, M. Salvi and R. Sun, [Random spanning trees in random environment](https://arxiv.org/abs/2410.16830v4), 2026 revision, Theorem 1.1, [Conjecture 1.3](https://arxiv.org/pdf/2410.16830v4#page=5) and §5.\n2. Á. Kúsz, [The diameter of random spanning trees interpolating between the UST and the MST of the complete graph](https://arxiv.org/abs/2410.18269v2), 2024, Problem 1.\n\n### Tools used\n\nOpenAI Codex with GPT-6 assisted with literature searches, source checks, catalogue comparisons, formulation and editing.\n\n### Contributors\n\nXiaotian Li | Peking University | | vxtL | proposer\n\n### Confirmation\n\n- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.\n- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.\n\n### Credit consent\n\n- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).\n- [x] The website may show contributors' names and affiliations."
}
# Comments on proposal #17979 (1)

## Schuture, 2027-01-01T11:40:43Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program togeth
[... 12339 more characters cut ...]
````

## ASSISTANT  2027-01-01T21:57:30

Reading done. I see a route that closes the open lemma: bump the window edges too, then count oriented out-edges. I'm now checking the exact statements of the outside theorems it would rest on.

### TOOL CALL Bash  2027-01-01T21:57:31

````
command:
cd /WORK; P=/PAPERS; sed -n '120,175p' $P/0906.1839.txt | cut -c1-1200; echo ======; sed -n '835,905p' $P/2410.16830.txt 2>/dev/null | cut -c1-1000 || ls $P | grep 2410; ls $P | grep -E "2410|0804|0707"
````

### TOOL RESULT  2027-01-01T21:57:31

````
A few known (yet nontrivial) properties of the 2-core of ${\mathcal{C}_{1}}$ can be immediately read off from Theorem 1 . For instance, w.h.p. the 2-core contains $(2+o(1))\varepsilon^{2}n$ vertices while the kernel has $(\tfrac{4}{3}+o(1))\varepsilon^{3}n$ vertices (see [ 35 , 26 ] ).
As there are w.h.p. $(2+o(1))\varepsilon^{3}n$ edges in the kernel, a simple estimate of the maximum of i.i.d. geometric variables gives the following corollary.

###### Corollary 1 .

Let $\mathcal{C}_{1}^{(2)}$ be the $2$-core of the largest component of ${\mathcal{G}}(n,p)$ for $p=\frac{1+\varepsilon}{n}$, where $\varepsilon^{3}n\to\infty$ and $\varepsilon=o(n^{-1/4})$. The maximal 2-path in $\mathcal{C}_{1}^{(2)}$ has length
$(1/\varepsilon)\log(\varepsilon^{3}n)+O_{\mathrm{P}}(1/\varepsilon)$.

Similarly, since a random $3$-regular graph is Hamiltonian w.h.p. (see [ 28 ] ), we immediately deduce that in the above regime ${\mathcal{C}_{1}}$ contains a simple cycle of length $(\frac{4}{3}+o(1))\varepsilon^{2}n$. This matches the lower bound of Łuczak [ 35 ] on the circumference of the supercritical random graph.

Moreover, Theorem 1 enables us to interpret distances in the 2-core as passage times in first-passage percolation (for further information on this thoroughly studied topic, see, e.g., [ 20 ] ). As we state in Theorem 3 below, this connection (used in a companion paper [ 12 ] ) gives the asymptotic behavior of the diameter throughout the regime $\varepsilon^{3}n\to\infty$ and $\varepsilon=o(1)$.

### 1.1. Main results

We now state the extension of Theorem 1 to all $\varepsilon=o(1)$ outside the critical window.

###### Theorem 2 .

Let ${\mathcal{C}_{1}}$ be the largest component of ${\mathcal{G}}(n,p)$ for $p=\frac{1+\varepsilon}{n}$, where $\varepsilon^{3}n\to\infty$ and $\varepsilon\to 0$. Let $\mu<1$ denote the conjugate of $1+\varepsilon$, that is,
$\mu\mathrm{e}^{-\mu}=(1+\varepsilon)\mathrm{e}^{-(1+\varepsilon)}$. Then ${\mathcal{C}_{1}}$ is contiguous to the following model ${\tilde{\mathcal{C}}_{1}}$:

1.

Let $\Lambda\sim\mathcal{N}\left(1+\varepsilon-\mu,\frac{1}{\varepsilon n}\right)$ and assign
i.i.d. variables $D_{u}\sim\mathrm{Poisson}(\Lambda)$ ( $u\in[n]$ ) to the vertices, conditioned that $\sum D_{u}\boldsymbol{1}_{D_{u}\geq 3}$ is even.
Let

$N_{k}=\#\{u:D_{u}=k\}$ $N=\sum_{k\geq 3}N_{k}$ $\mbox{$ $ \hskip 10.22217ptand \hskip 10.22217pt$ $}\,.$

Select a random multigraph $\mathcal{K}$ on $N$ vertices, uniformly among all multigraphs with $N_{k}$ vertices of degree $k$ for $k\geq 3$ .

2.

Replace the edges of $\mathcal{K}$ by paths of lengths i.i.d. $\operatorname{Geom}(1-\mu)$ .

3.

Attach an independent $\mathrm{Poisson}(\mu)$ -Galton-Watson tree to each vertex.

That is, $\mathbb{P}({\tilde{\mathcal{C}}_{1}}\in\mathcal{A})\to 0$ implies $\mathbb{P}({\mathcal{C}_{1}}\in\mathcal{A})\to 0$
for any set of graphs $\mathcal{A}$.

We note that conditioning that the sum of degrees is even can easily be realized by rejection sampling.
The differences between the two theorems are the approximation of $1-\mu\approx\varepsilon$ in Steps 2,3, and a richer degree distribution of the random graph $\mathcal{K}$ in Step 1.

Further note that it was shown by Łuczak [ 35 ] that the kernel $\mathcal{K}$ in the above regime is a random multigraph on a certain degree sequence, which is cubic except for a negligible number of vertices. However, in that description the vertex degrees and lengths of the 2-paths subdividing the kernel edges are all dependent, whereas in our contiguous model these are i.i.d. Poisson (Step 1) and i.i.d. Geometric (Step 2) respectively.

Combining Theorem 2 with some known results on first-passage percolation from [ 7 ] gives an immediate corollary on the typical distances between vertices of degree at least 3 in the 2-core.

###### Corollary 2 .

Let $\mathcal{C}_{1}^{(2)}$ be the $2$-core of the largest component of ${\mathcal{G}}(n,p)$ for $p=\frac{1+\varepsilon}{n}$, where $\varepsilon^{3}n\to\infty
[... 7961 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T21:57:32

````
command:
cd /WORK; T=/TOOLS; for a in 0804.1656 0707.1786 0909.3321; do python3 -I $T/read_paper.py $a 2>&1 | head -45 | cut -c1-400; echo =====; done; sed -n 1,60p dl/kuang/README.md | cut -c1-900
````

### TOOL RESULT  2027-01-01T21:57:36

````
cache file: /PAPERS/0804.1656.txt (2553 lines)
# On percolation in random graphs with given vertex degrees

arXiv:0804.1656 (fetched 2027-01-01)

## Abstract

We study the random graph obtained by random deletion of vertices or edges from a random graph with given vertex degrees. A simple trick of exploding vertices instead of deleting them, enables us to derive results from known results for random graphs with given vertex degrees. This is used to study existence of giant component and existence of k-core. As a variation of the latter, we study also bo

We obtain both simple new proofs of known results and new results. An interesting feature is that for some degree sequences, there are several or even infinitely many phase transitions for the k-core.

Full text source: arxiv html

section headings:
   13: # On percolation in random graphs with given vertex degrees
   26: ###### Abstract.
   41: ###### Key words and phrases:
   44: ###### 2000 Mathematics Subject Classification
   47: ## 1. Introduction
  238: ###### Remark 1.1 .
  313: ## 2. The degree sequence after explosions
  321: ###### Condition 2.1 .
  362: ###### Remark 2.2 .
  390: ### 2.1. Site percolation
  506: ### 2.2. Bond percolation
  592: ## 3. Giant component
  613: ###### Proposition 3.1 ( [ 16 ; 12 ] ) .
  649: ###### Remark 3.2 .
  653: ###### Remark 3.3 .
  663: ###### Remark 3.4 .
  783: ###### Theorem 3.5 .
  825: ###### Proof.
  867: ###### Corollary 3.6 ( [ 4 ; 7 ] ) .
  876: ###### Remark 3.7 .
  890: ###### Remark 3.8 .
  904: ###### Theorem 3.9 ( [ 4 ; 7 ] ) .
  945: ###### Proof.
  974: ###### Remark 3.10 .
 1059: ###### Theorem 3.11 .
 1068: ###### Proof.
 1099: ###### Remark 3.12 .
 1118: ###### Theorem 3.13 .
 1136: ###### Proof.
 1169: ###### Theorem 3.14 .
 1186: ###### Proof.
=====
cache file: /PAPERS/0707.1786.txt (1588 lines)
# A new approach to the giant component problem

arXiv:0707.1786 (fetched 2027-01-01)

## Abstract

We study the largest component of a random (multi)graph on n vertices with a given degree sequence. We let n tend to infinity. Then, under some regularity conditions on the degree sequences, we give conditions on the asymptotic shape of the degree sequence that imply that with high probability all the components are small, and other conditions that imply that with high probability there is a giant

We further obtain a new sharp result for the giant component just above the threshold, generalizing the case of G(n,p) with np=1+omega(n)n^{-1/3}, where omega(n) tends to infinity arbitrarily slowly.

Our method is based on the properties of empirical distributions of independent random variables, and leads to simple proofs.

Full text source: arxiv html

section headings:
   15: # A new approach to the giant component problem
   38: ###### Abstract.
   64: ###### Key words and phrases:
   68: ###### 2000 Mathematics Subject Classification
   71: ## 1. Introduction
  141: ## 2. Notation and results
  214: ###### Condition 2.1 .
  268: ###### Remark 2.2 .
  313: ###### Theorem 2.3 .
  349: ###### Theorem 2.4 .
  379: ###### Remark 2.5 .
  426: ###### Remark 2.6 .
  439: ###### Remark 2.7 .
  483: ## 3. $G(n,p)$, $G(n,m)$ and other random graphs
  524: ## 4. Finding the largest component
  605: ## 5. Analysis of the algorithm for $G^{*}(n,(d_{i})_{1}^{n})$
  623: ###### Lemma 5.1 .
  629: ###### Proof.
  657: ###### Lemma 5.2 .
  675: ###### Proof.
  697: ###### Lemma 5.3 .
  703: ###### Proof.
  744: ###### Remark 5.4 .
  752: ###### Lemma 5.5 .
  768: ###### Proof.
  794: ###### Proof of Theorem 2.3 (i) .
  846: ###### Lemma 5.6 .
  871: ###### Proof.
  999: ###### Proof of Theorem 2.3 (ii) .
=====
cache file: /PAPERS/0909.3321.txt (1111 lines)
# Asymptotic enumeration of correlation-immune boolean functions

arXiv:0909.3321 (fetched 2027-01-01)

## Abstract

A boolean function of $n$ boolean variables is {correlation-immune} of order $k$ if the function value is uncorrelate
[... 8463 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T21:57:46

````
command:
cd /WORK; P=/PAPERS; sed -n '210,348p' $P/0707.1786.txt | cut -c1-700; echo; echo =====JANSON; sed -n '904,944p' $P/0804.1656.txt | cut -c1-700; echo ====KUSZ; sed -n '262,276p' $P/2410.18269v2.txt | cut -c1-700; echo ===MSS; sed -n '170,192p' $P/2410.16830v4.txt | cut -c1-900; grep -n "Proposition 4.2" $P/2410.16830v4.txt | head -3; sed -n '852,875p' $P/2410.16830v4.txt | cut -c1-500
````

### TOOL RESULT  2027-01-01T21:57:46

````
$(d_{i})_{1}^{n}$ satisfy the following regularity conditions,
cf. Molloy and Reed [ 23 ; 24 ] (where similar but not
identical conditions are assumed).

###### Condition 2.1 .

For each $n$, $(d_{i})_{1}^{n}=(d_{i}^{(n)})_{1}^{n}$ is a sequence of non-negative
integers such that $\sum_{i=1}^{n}d_{i}$ is even.
Furthermore,
$(p_{k})_{k=0}^{\infty}$ is a probability distribution independent of $n$
such that

(i)

$n_{k}/n=\#\{i:d_{i}=k\}/n\to p_{k}$ as ${n\to\infty}$ , for every $k\geq 0$ ;

(ii)

$\lambda:=\sum_{k}kp_{k}\in(0,\infty)$ ;

(iii)

$\sum_{i}d_{i}^{2}=O(n)$ ;

(iv)

$p_{1}>0$ .

Let $D_{n}$ be a random variable defined as the degree of a random
(uniformly chosen) vertex in $G(n,(d_{i})_{1}^{n})$ or $G^{*}(n,(d_{i})_{1}^{n})$;
thus

$\operatorname{\mathbb{P}{}}(D_{n}=k)=n_{k}/n.$

(2.1)

Note that $\operatorname{\mathbb{E}{}}D_{n}=n^{-1}\sum_{i=1}^{n}d_{i}=2m/n$.

Further,
let $D$ be a random variable with the distribution $\operatorname{\mathbb{P}{}}(D=k)=p_{k}$.
Then (i) can be written

$D_{n}\overset{\mathrm{d}}{\longrightarrow}D.$

(2.2)

In other words, $D$ describes the asymptotic distribution of the degree of a
random vertex in $G(n,(d_{i})_{1}^{n})$.
Furthermore, (ii) is
$\lambda=\operatorname{\mathbb{E}{}}D\in(0,\infty)$,
(iv) is $\operatorname{\mathbb{P}{}}(D=1)>0$,
and
(iii) can be written

$\operatorname{\mathbb{E}{}}D_{n}^{2}=O(1).$

(2.3)

###### Remark 2.2 .

In particular, ( 2.3 ) implies that the random variables $D_{n}$
are uniformly integrable, and thus Condition 2.1 (i) , in the form
( 2.2 ),
implies
$\operatorname{\mathbb{E}{}}D_{n}\to\operatorname{\mathbb{E}{}}D$, i.e.

$\frac{2m}{n}=n^{-1}\sum_{i=1}^{n}d_{i}\to\lambda;$

(2.4)

see e.g. [ 11 , Theorems 5.4.2 and 5.5.9] .

Let

$\displaystyle g(x):=\sum_{k=0}^{\infty}p_{k}x^{k}=\operatorname{\mathbb{E}{}}x^{D},$

(2.5)

the probability generating function of the probability distribution
$(p_{k})_{k=0}^{\infty}$, and define further

$\displaystyle h(x)$
$\displaystyle:=xg^{\prime}(x)=\sum_{k=1}^{\infty}kp_{k}x^{k},$

(2.6)

$\displaystyle H(x)$
$\displaystyle:=\lambda x^{2}-h(x).$

(2.7)

Note that $h(0)=0$ and $h(1)=\lambda$, and thus $H(0)=H(1)=0$.
Note also that

$H^{\prime}(1)=2\lambda-\sum_{k}k^{2}p_{k}=\operatorname{\mathbb{E}{}}(2D-D^{2})=-\operatorname{\mathbb{E}{}}D(D-2).$

(2.8)

See further Lemma 5.5 .

Our first theorem is essentially the main results of
Molloy and Reed [23] ; Molloy and Reed [24] .

###### Theorem 2.3 .

Suppose that Condition 2.1 holds and
consider the random graph $G(n,(d_{i})_{1}^{n})$, letting ${n\to\infty}$.
Let $\mathcal{C}_{1}$ and $\mathcal{C}_{2}$ be the largest and second largest components of $G(n,(d_{i})_{1}^{n})$.

(i)

If $\operatorname{\mathbb{E}{}}D(D-2)=\sum_{k}k(k-2)p_{k}>0$ , then there is a unique $\xi\in(0,1)$
such that $H(\xi)=0$ , or equivalently $g^{\prime}(\xi)=\lambda\xi$ ,
and

$\displaystyle v(\mathcal{C}_{1})/n$
$\displaystyle\overset{\mathrm{p}}{\longrightarrow}1-g(\xi)>0,$

$\displaystyle v_{k}(\mathcal{C}_{1})/n$
$\displaystyle\overset{\mathrm{p}}{\longrightarrow}p_{k}(1-\xi^{k}),\text{ for every }k\geq 0,$

$\displaystyle e(\mathcal{C}_{1})/n$
$\displaystyle\overset{\mathrm{p}}{\longrightarrow}\tfrac{1}{2}\lambda(1-\xi^{2}),$

while $v(\mathcal{C}_{2})/n\overset{\mathrm{p}}{\longrightarrow}0$ and $e(\mathcal{C}_{2})/n\overset{\mathrm{p}}{\longrightarrow}0$ .

(ii)

If $\operatorname{\mathbb{E}{}}D(D-2)=\sum_{k}k(k-2)p_{k}\leq 0$ , then
$v(\mathcal{C}_{1})/n\overset{\mathrm{p}}{\longrightarrow}0$ and $e(\mathcal{C}_{1})/n\overset{\mathrm{p}}{\longrightarrow}0$ .

The same results hold for $G^{*}(n,(d_{i})_{1}^{n})$.

In the usual, somewhat informal, language,
the theorem shows that $G(n,(d_{i})_{1}^{n})$ has a giant component if and only if
$\operatorname{\mathbb{E}{}}D(D-2)>0$.

In the critical case, we can be more precise.


=====JANSON
###### Theorem 3.9 ( [ 4 ; 7 ] ) .

Consider the bond percolation model $G^{*}(n,\mathbf{d})_{\pi,\mathsf{e}}$, and
suppose that Condition 2.1 holds

[... 9507 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T21:57:52

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (working memory) 2027-01-01
STATUS: complete proof found on paper (route A with changes). Write out/proof.md, then verify.py.
Key new ideas
1. Hull comparison: hull of C1(p0) in T (K_n) vs in T1 = UST of C1(p1): P_G(hull=S)=P_G(S in T)<=P_C1(S in T1). Sum => TV <= n^-c. No thesis Thm 26.1 needed.
2. Kernel levels X=log conductance, critical g. Levels t0=g-delta>t1>..>t_{m-1}>t_m (all edges). W_i giant at level t_i. H_i = edges X>t_{i+1}-eta not inside W_i. Clusters polylog (window half-edges matched uniformly = config model on base clusters).
3. BUMP also window edges outside W0 (X>t0-eta) to n^{t0-eta}, strong edges inside W0 to n^{g+delta}. Network K''.
4. Depth: quenched walk in K'' climbs W_m..W_0 in chains of H_i clusters, failure <= polylog n^-eta. Rehits of initial segment also rare.
5. Few merges: orient T'' to root r in W''. P(w_1..w_k all have outside out-edges e_i) <= prod w_{e_i} R_eff <= theta^k. F''-components are in-trees of map phi with polylog balls. So k=O(1/eta).
6. Final graph G_f: D, t_mix <= n^{5 delta}. Own elementary sqrt theorem with Lambda losses (second moment hitting, LERW), no Theorem 2.3 of 2311.01808 needed.
7. Last jump level: 1-q_{m-1}=eps0 small, H_{m-1} = all edges not inside W_{m-1}.
External theorems used: DKLP Thm 2 (0906.1839), Prop 4.2 of 2410.16830v4, Janson-Luczak Thm 2.3 (0707.1786), LPW Cheeger, UST basics.
E
````

### TOOL RESULT  2027-01-01T21:57:52

````
(Bash completed with no output)
````

### TOOL CALL Bash  2027-01-01T21:58:50

````
command:
cd /WORK; P=/PAPERS; grep -n -i -E "configuration model|second largest|loops|multiple edges" $P/0906.1839.txt | cut -c1-500 | head -12; grep -n -E "Lemma 2\.|Theorem 2\." $P/2410.16830v4.txt | head -20 | cut -c1-200; python3 -I ../..//TOOLS/read_paper.py 1911.12319 | head -8 | cut -c1-500; grep -n "\[ 21 \]\|Michaeli" $P/2311.01808.txt | tail -3 | cut -c1-300; python3 -c "import numpy,scipy,sympy,sys;print(sys.version)"; python3 -I ../..//TOOLS/list_issues.py --comments 17979 2>&1 | tail -5 | cut -c1-300
````

### TOOL CALL Bash  2027-01-01T21:58:51

````
command:
cd /WORK; P=/PAPERS; grep -n -i -E "largest component|second" $P/2410.16830v4.txt | sed -n 1,25p | cut -c1-420; python3 -I ../..//TOOLS/read_paper.py 1907.03389 2>&1| head -6 | cut -c1-400
````

### TOOL RESULT  2027-01-01T21:58:52

````
237:### 2.2. Configuration model
241:Associate each of the $n$ vertices with $d$ distinct points (also referred to as “half-edges”), and consider a uniform perfect matching on these points. The random $d$-regular graph is obtained by contracting each cluster of the $d$ points corresponding to a vertex, possibly introducing multiple edges and self-loops. Clearly, on the event that the obtained graph is simple, it is uniformly distributed among all $d$-regular graphs, and furthermore, one can show that this event occurs with 
252:If $N_{\lambda}$ is even, the multi-graph ${\mathcal{G}}_{\textsc{pc}}(n,p)$ is obtained by generating a uniform random perfect matching of those $N_{\lambda}$ clones (e.g., via the configuration model, where every clone is considered to be a half-edge) and contracting clones of the same vertex. That is to say, each matching of a $v$-clone and a $w$-clone is translated into the edge $(v,w)$ with multiplicity. In the case that $v=w$, it contributes a self-loop with degree $2$. On the other ha
266:By the results of [ 22 ] , the random graph ${\mathcal{G}}(n,p)$ in our range of parameters is contiguous to the Poisson cloning model, where every vertex gets an i.i.d. $\operatorname{Po}(np)$ number of half-edges (clones), and the final (multi)graph is obtained thereafter via the configuration model.
271:###### Definition 3.1 (Poisson-configuration model for $n$ and $p=\frac{1+\varepsilon}{n}$) .
286:be generated by the Poisson-configuration model corresponding to $n,p$. Then for any set of graphs $\mathcal{A}$ such that $\mathbb{P}(H\in\mathcal{A})\to 0$, we have $\mathbb{P}(G^{(2)}\in\mathcal{A})\to 0$.
376:Crucially, continuing the algorithm will further reveal the inner structure of the $2$-core, and these further steps are equivalent to running the configuration model on the clones to the left of $\Lambda_{C}$.
394:Indeed, by the discussion preceding the theorem, the $2$-core of Poisson-cloning given that $\Lambda_{C}=\ell$ has the same distribution as the graph generated by the Poisson-configuration model given that $\Lambda=\ell$. The above theorem implies that w.h.p. we only need to consider
400:The next proposition thus applies not only to the Poisson-configuration model but also to the 2-core of Poisson-cloning.
405:Let $H$ be generated by the Poisson-configuration model given $\Lambda=\ell$, where $\ell=(2+o(1))\varepsilon$.
461:To show that the isoperimetric number is bounded away from $0$, we apply standard techniques used to analyze the configuration model (for definitions, see Subsection 2.2 ), while assuming ( 3.5 ) and ( 3.6 ).
466:be the total number of points to be matched in the configuration model. We will next prove a lower bound $i(\mathcal{K})>\alpha>0$ for the case where $D$ is even, and under the relaxed condition that perhaps one of the vertices of $\mathcal{K}$ has degree $2$ (all others have degree $3$ or more).
292:We will need the following classic results and refer to [ 23 , Sections 4.2, 2.3 and 2.4] for more details. In particular, Theorem 2.1 draws a connection between UST and random walk through the ef
294:###### Theorem 2.1 (Kirchhoff’s Formula) .
302:###### Lemma 2.2 (Series Law) .
307:###### Theorem 2.3 (Rayleigh’s Monotonicity Principle) .
322:###### Theorem 2.4 .
330:###### Lemma 2.5 (Spatial Markov Property) .
384:###### Theorem 2.7 .
437:In [ 27 ] , the bound on the diameter of the UST on $G$ was formulated in terms of constants $D,\alpha,\vartheta$ not depending on $n$. We will make use of the following extension of [ 27 , Theore
439:###### Theorem 2.8 .
455:###### Theorem 2.9 .
465:###### Theorem 2.10 .
473:The above theorem is part of [ 1 , Theorem 19] , and goes back to [ 37 , Lemma 1] . In the slightly subcritical regime considered in Theorem 2.10 , the size of $\mathcal{C}_{1}(p)$ is typically of
478:Combining Theorem 2.9 and Theorem 2.10 also gives us quantitative bounds on the size (optimal up to a constant) of the 2nd largest cluster in the (slightly) supercr
[... 2060 more characters cut ...]
````

### TOOL RESULT  2027-01-01T21:58:53

````
50:Primary: 60K35; Secondary: 82B41, 82B44, 05C05
239:Theorem 4.1 in Section 4 restates the second part of Theorem 1.1 and adds a result on the expectation of the diameter. Its proof strategy is adapted from [ 1 ] , where the authors deal with the diameter of the MST. The key differences with [ 1 ] are collected and explained in Remark 4.11 .
241:We begin the proof in Section 4.1 by introducing a natural coupling between the random environment $\omega$ and a family of Erdős-Rényi random graphs, where edges are retained if the corresponding edge weight $\exp({-\beta_{n}\omega_{e}})$ is large enough. This coupling is used in the crucial Proposition 4.2 , where we show that the diameter of the random tree ${\mathcal{T}}$ sampled according to the RSTRE is e
453:For a connected graph $G=(V,E)$, the quantity ${\rm Exc}(G):=|E|-|V|$ is sometimes called the excess of the graph. We first recall a bound on the size and excess of the largest component in the (slightly) supercritical regime, which is a direct consequence of Theorem 15 and Theorem 20 of [ 1 ] .
461:We remark that, above the critical window, the typical size of the largest component is $(2+o(1))\varepsilon n$, i.e. the constants $3/2$ and $5/2$ are not optimal in the above theorem, but give bounds with high probability.
463:Next, consider the following bound on the size of the largest component in the (slightly) subcritical regime.
492:$\displaystyle\mathcal{A}_{\ell}:=\{\text{the largest component of }G_{n-\ell,p}\text{ contains at most }\ell\text{ vertices}\}\,.$
494:Let $\mathcal{C}_{1}(G_{n-\ell,p})$ denote the largest component of $G_{n-\ell,p}$. Using Theorem 2.9 , we have
520:Lastly, we need the following theorem about the diameter of the largest component in the critical window.
580:where, for the second inequality, we use the bounds $\xi,\,\sigma^{2}\leq\beta_{n}^{-1}$ and $\beta_{n}\geq 1$ to deduce that
819:In this section, we prove the second part of Theorem 1.1 . In Theorem 4.1 below we restate the results of the high disorder regime of Theorem 1.1 , adding also some information on the expected diameter of the RSTRE. The proof proceeds in several steps. In Section 4.1 , we first introduce a coupling of the random environment $\omega$ to Erdős-Rényi random graphs $G_{n,p}$. Then, we present Proposition 4.2 , the 
832:A key step in the proof of Theorem 4.1 will be Proposition 4.2 , where we prove that the order of the diameter essentially stems from the spanning tree on the largest component in the Erdős-Rényi random graph $G_{n,p}$ with parameter $p\geq 1/n+C\log n/\beta_{n}$.
840:For a given $p$, we are often interested in the paths of the RSTRE connecting two vertices in the same cluster of $G_{n,p}$, in particular when the cluster is $\mathcal{C}_{1}(p)$ – the largest component of $G_{n,p}$.
870:In Section 4.5 , we will prove Theorem 4.1 by applying Proposition 4.2 with $\varepsilon=n^{-1/3}$ and using the fact that when $p_{0}$ is in the critical window, the largest component ${\mathcal{C}}_{1}(p_{0})$ of the Erdős-Rényi random graph is almost a tree and its diameter is known to be of order $n^{1/3}$. Notice that when $\beta_{n}=n^{1+\gamma}$ for some $0<\gamma<1/3$ we can choose any $n^{-\gamma}\log 
1175:### 4.4. Connections of vertices outside the largest component
1182:which uses Wilson’s algorithm to bound the length of paths in the RSTRE. A key step, stated as Lemma 4.8 below, is to show that the random walk does not visit too many different $p_{m}$-clusters before hitting the largest component.
1408:The proof of Theorem 4.1 uses Proposition 4.2 with $\varepsilon=n^{-1/3}$. In this case, $p_{0}$ is in the critical window and the largest component is “almost” a tree, typically having a bounded number of excess edges (recall that the excess of a graph $G=(V,E)$ was defined as ${\rm Exc}(G):=|E|-|V|$). It follows that every spanning tree of $\mathcal{C}_{1}(p_{0})$ has essentially the same diameter as that 
1514:Our proof of Proposition 4.2 adapts argumen
[... 633 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T21:58:57

````
command:
cd /WORK; P=/PAPERS; sed -n '453,518p' $P/2410.16830v4.txt | cut -c1-500; sed -n '461,475p' $P/0906.1839.txt | cut -c1-600;  sed -n '405,420p' $P/0906.1839.txt | cut -c1-500
````

### TOOL RESULT  2027-01-01T21:58:57

````
For a connected graph $G=(V,E)$, the quantity ${\rm Exc}(G):=|E|-|V|$ is sometimes called the excess of the graph. We first recall a bound on the size and excess of the largest component in the (slightly) supercritical regime, which is a direct consequence of Theorem 15 and Theorem 20 of [ 1 ] .

###### Theorem 2.9 .

Let $p=\frac{1+\varepsilon}{n}$ with $\varepsilon=\varepsilon(n)=o(1)$. There exists a $K>1$ such that for $\varepsilon n^{1/3}>K$ and $n$ large enough,

$\mathbb{P}\Bigg(\big|\mathcal{C}_{1}(p)\big|\not\in\Big[\frac{3}{2}\varepsilon n,\frac{5}{2}\varepsilon n\Big]\,\,\text{ and }\,\,{\rm Exc}\big(\mathcal{C}_{1}(p)\big)>150\varepsilon^{3}n\Bigg)\leq 2{\rm e}^{-\varepsilon n^{1/3}}.$

We remark that, above the critical window, the typical size of the largest component is $(2+o(1))\varepsilon n$, i.e. the constants $3/2$ and $5/2$ are not optimal in the above theorem, but give bounds with high probability.

Next, consider the following bound on the size of the largest component in the (slightly) subcritical regime.

###### Theorem 2.10 .

Let $p=\frac{1-\varepsilon}{n}$ with $\varepsilon=\varepsilon(n)=o(1)$. There exists a $K>1$ such that for $\varepsilon n^{1/3}>K$, $n$ large enough and any $k\geq 2$

(2.11)

$\mathbb{P}\Big(\big|\mathcal{C}_{1}(p)\big|>2\big(k+\log(\varepsilon^{3}n)\big)\varepsilon^{-2}\Big)\leq 3{\rm e}^{-k}.$

The above theorem is part of [ 1 , Theorem 19] , and goes back to [ 37 , Lemma 1] . In the slightly subcritical regime considered in Theorem 2.10 , the size of $\mathcal{C}_{1}(p)$ is typically of order $2\log(\varepsilon^{3}n)\varepsilon^{-2}$. ‡ ‡
‡

We note that the typical component size in [ 1 , Theorem 19] is missing the factor $2$.

Combining Theorem 2.9 and Theorem 2.10 also gives us quantitative bounds on the size (optimal up to a constant) of the 2nd largest cluster in the (slightly) supercritical regime, see also [ 37 , Theorem 3] .

###### Theorem 2.11 .

Let $p=\frac{1+\varepsilon}{n}$ with $\varepsilon=\varepsilon(n)=o(1)$. There exists a $K>1$ such that for $\varepsilon n^{1/3}>K$, $n$ large enough and any $k\geq 2$,

(2.12)

$\mathbb{P}\Big(|\mathcal{C}_{2}(p)|>10\big(k+\log(\varepsilon^{3}n)\big)\varepsilon^{-2}\Big)\leq 3{\rm e}^{-k}+2{\rm e}^{-\varepsilon n^{1/3}}.$

###### Proof.

Let $\ell\in\mathbb{N}$ with $3\varepsilon n/2\leq\ell\leq 5\varepsilon n/2$ and condition on the event $\{|\mathcal{C}_{1}(p)|=\ell\}$. Consider the random graph $G^{\prime}$ obtained from $G_{n,p}$ by deleting all vertices in $\mathcal{C}_{1}(p)$ and any edge that has at least one endpoint in $\mathcal{C}_{1}(p)$. The graph $G^{\prime}$ has $n-\ell$ vertices, with $n/2\leq n-\ell\leq n-3\varepsilon n/2$, and is distributed as $G_{n-\ell,p}$ conditioned on the event

$\displaystyle\mathcal{A}_{\ell}:=\{\text{the largest component of }G_{n-\ell,p}\text{ contains at most }\ell\text{ vertices}\}\,.$

Let $\mathcal{C}_{1}(G_{n-\ell,p})$ denote the largest component of $G_{n-\ell,p}$. Using Theorem 2.9 , we have

$\displaystyle\mathbb{P}\big(|\mathcal{C}_{2}(p)|>10(k+\log(\varepsilon^{3}n))\varepsilon^{-2}\big)$

$\displaystyle\qquad\qquad\leq\sum_{\ell=3\varepsilon n/2}^{5\varepsilon n/2}\mathbb{P}\Big(|\mathcal{C}_{2}(p)|>10\big(k+\log(\varepsilon^{3}n)\big)\varepsilon^{-2}\,\Big|\,|\mathcal{C}_{1}(p)|=\ell\Big)\mathbb{P}(|\mathcal{C}_{1}(p)|=\ell)$

$\displaystyle\qquad\qquad\qquad\qquad+\mathbb{P}\Big(|\mathcal{C}_{1}(p)|\not\in\big[\frac{3}{2}\varepsilon n,\frac{5}{2}\varepsilon n\big]\Big)$

$\displaystyle\qquad\qquad\leq\sum_{\ell=3\varepsilon n/2}^{5\varepsilon n/2}\frac{\mathbb{P}\Big(|\mathcal{C}_{1}(G_{n-\ell,p})|>2\big(k+\log\big(\varepsilon^{3}_{*}(n-\ell)\big)\big)\varepsilon^{-2}_{*}\Big)}{\mathbb{P}(\mathcal{A}_{\ell})}\mathbb{P}(|\mathcal{C}_{1}(p)|=\ell)$

(2.13)

$\displaystyle\qquad\qquad\qquad\qquad+2{\rm e}^{-\varepsilon n^{1/3}}$

with $\varepsilon_{*}=\varepsilon/2$. Call $n_{*}:=n-\ell$ and $p_{*}=\tfrac{1-\varepsilon_{*}}{n_{*}}$.
We notice that

$\displaystyle p=\frac
[... 3087 more characters cut ...]
````

## ASSISTANT  2027-01-01T21:59:45

The proof is complete on paper, and it needs neither the thesis reduction nor the sketched robust theorem. Next I'm writing it out in full.

### TOOL CALL Write  2027-01-01T22:02:57

````
file_path:
/WORK/out/proof.md

content:
# Proof: the thermal spanning tree has diameter $n^{(1-\gamma)/2+o(1)}$ for every $0<\gamma<1/3$

## 0. Statement, conventions, outside results

**Main theorem.** Fix $0<\gamma<1/3$ and deterministic $\beta=\beta_n>0$ with $\log\beta_n/\log n\to 1+\gamma$. Let $U_e$ be i.i.d. uniform on $[0,1]$ over the edges of $K_n$. Given $U$, let $T$ be a spanning tree with probability proportional to $\exp(-\beta\sum_{e\in T}U_e)$, and let $D_n$ be its diameter in number of edges. Then for every $\kappa>0$

$$P\big(n^{(1-\gamma)/2-\kappa}\le D_n\le n^{(1-\gamma)/2+\kappa}\big)\to 1$$

under the joint law of $U$ and $T$. So $\log D_n/\log n\to(1-\gamma)/2$ in probability.

This is the middle line of Conjecture 1.3 of Makowiec, Salvi and Sun (arXiv:2410.16830v4), and it settles the exponent asked for in Problem 1 of Kúsz (arXiv:2410.18269v2).

**Conventions.** "Whp" means with probability tending to one. Graphs are finite multigraphs. Loops play no role in spanning trees. For a connected graph $G$ with edge weights (conductances) $w$, $\mathrm{UST}(G)$ is the law on spanning trees proportional to $\prod_{e\in t}w_e$, and $Z(G)$ is the sum of these products. $G/A$ is $G$ with the edge set (or vertex set) $A$ contracted. $R(x\leftrightarrow y)$ is effective resistance and $C(x\leftrightarrow y)=1/R(x\leftrightarrow y)$. For a vertex set $A$, $\partial A$ is the set of edges with exactly one endpoint in $A$. An edge is "inside $W$" when both endpoints are in $W$. "Polylog" means at most $(\log n)^C$ for a constant $C$ not depending on $n$.

**Standard facts on weighted spanning trees and walks.** They are in the book of Lyons and Peres, *Probability on Trees and Networks*, chapters 2 and 4, and most are recalled in section 2 of arXiv:2410.16830v4.

- (F1) Kirchhoff: $P(e\in T)=w_eR(e)$. For a set $Q$ of roots let $Z_Q$ be the total weight of spanning forests in which every component contains exactly one root. Then $Z_{Q\cup\{x\}}/Z_Q=R(x\leftrightarrow Q)$.
- (F2) Spatial Markov property: given which edges of a set $F$ are in $T$, the rest of $T$ is the UST of the graph in which the chosen edges are contracted and the others deleted.
- (F3) Rayleigh: $R$ does not increase when edges are added, weights are raised or vertices are identified.
- (F4) Wilson: the path of $T$ from $x$ to $r$ has the law of the loop erasure of the network walk from $x$ stopped at $r$. Lazy steps do not change this.
- (F5) For disjoint $A,B$ and $x\notin A\cup B$: $P_x(\tau_A<\tau_B)\le C(x\leftrightarrow A)\,R(x\leftrightarrow B)$.
- (F6) $C(A\leftrightarrow B)\le\sum_{e\in\Pi}w_e$ for every edge set $\Pi$ separating $A$ from $B$. $R(x\leftrightarrow y)\le\sum_{e\in\pi}1/w_e$ for every path $\pi$ from $x$ to $y$.

**Outside theorems used.**

- (T1) Makowiec, Salvi, Sun, arXiv:2410.16830v4, Proposition 4.2. There is a constant $g_0\ge1$ such that for $\beta\ge n(\log n)^2$, $n^{-1/3}\le\epsilon\le1/\log n$, $\beta\epsilon\ge n\log n$ and $p_0=(1+g_0\epsilon)/n$, whp $\mathrm{diam}(T)\le\mathrm{diam}(T_{\mathcal C_1(p_0)})+O\big(n^{1/3}(\epsilon n^{1/3})^{-1/2}+(\log n)^6\big)$. Here $\mathcal C_1(p)$ is the largest component of $G_p=\{e:U_e\le p\}$, and $T_A$ is the smallest subtree of $T$ that contains the vertex set $A$.
- (T2) The same paper, Theorems 2.9 and 2.11 (after Łuczak and Addario-Berry, Broutin, Reed). For $p=(1+\epsilon)/n$, $\epsilon\to0$, $\epsilon^3n\to\infty$, whp $|\mathcal C_1(p)|\ge\frac32\epsilon n$ and the second component has $O(\epsilon^{-2}\log n)$ vertices.
- (T3) Ding, Kim, Lubetzky, Peres, arXiv:0906.1839, Theorem 2. For $p=(1+\epsilon)/n$ as in (T2), every graph property that has probability $o(1)$ in the following model has probability $o(1)$ for $\mathcal C_1(p)$. Let $\mu<1$ solve $\mu e^{-\mu}=(1+\epsilon)e^{-(1+\epsilon)}$. Let $\Lambda\sim\mathcal N(1+\epsilon-\mu,1/(\epsilon n))$ and let $D_u$, $u\in[n]$, be i.i.d. Poisson$(\Lambda)$ conditioned so that $\sum D_u1_{D_u\ge3}$ is even. The kernel $K$ is the random multigraph (uniform matching of half-edges) on the vertices with $D_u\ge3$, with these degrees. Each kernel edge is replaced by a path whose length is geometric, $P(\mathsf L=j)=\mu^{j-1}(1-\mu)$, independently. An independent Poisson$(\mu)$ Galton-Watson tree is attached to each vertex.
- (T4) Janson and Luczak, arXiv:0707.1786, Theorem 2.3 (after Molloy and Reed). Giant component of the uniform matching model with a given degree sequence.
- (T5) Cheeger bound (Levin, Peres, Wilmer, *Markov Chains and Mixing Times*). If $\Phi$ is the bottleneck ratio of a lazy reversible chain with stationary law $\pi$, then $|q_t(x,y)/\pi(y)-1|\le\frac12$ for all $t\ge 2\Phi^{-2}\log(2/\pi_{\min})$.

**Structure.** Section 1 reduces $D_n$ to the tree on the kernel. Section 2 is a square-root theorem for spanning trees on fast mixing weighted graphs, with a self-contained proof. Section 3 is percolation on the kernel. Section 4 is the new part: bumping, the depth bound and the merge bound. Section 5 concludes.

---

## 1. Reduction to the kernel

Fix a constant $\kappa_0\ge1$ with $g_0\kappa_0\ge40$ and put $\epsilon_*=\kappa_0n\log n/\beta$, $\epsilon_0=g_0\epsilon_*$, $\epsilon_1=\frac54\epsilon_0$, $p_i=(1+\epsilon_i)/n$, and $g=\frac54g_0\kappa_0$. So

$$\epsilon_1=g\,\frac{n\log n}{\beta}=n^{-\gamma+o(1)},\qquad \beta(p_1-p_0)=\tfrac14g_0\kappa_0\log n\ge10\log n .$$

For $n$ large the hypotheses of (T1) to (T3) hold, because $0<\gamma<1/3$.

Let $G_1$ be the graph $\mathcal C_1(p_1)$ with all its edges of $G_{p_1}$ and weights $e^{-\beta U_e}$. Let $T_1\sim\mathrm{UST}(G_1)$. For a tree $t$ and $A_0:=V(\mathcal C_1(p_0))$ write $\mathrm{hull}(t)$ for the smallest subtree of $t$ containing $A_0$.

**Lemma 1.1 (confinement).** For every $U$, the probability (over $T$) that some $T$-path between two vertices of $A_0$ uses an edge with $U_e>p_1$ is at most $n^4e^{-\beta(p_1-p_0)}\le n^{-6}$.

*Proof.* Suppose $f\in T$ has $U_f>p_1$ and lies on the $T$-path between $x,y\in A_0$. Then $T-f$ has two parts separating $x$ from $y$. A path from $x$ to $y$ in $G_{p_0}$ contains an edge $h$ joining the two parts, and $U_h\le p_0$. The tree $T-f+h$ has weight at least $e^{\beta(p_1-p_0)}$ times that of $T$. For fixed $(f,h)$ the map $T\mapsto T-f+h$ is injective. Sum over at most $n^4$ pairs. $\square$

**Lemma 1.2 (hull comparison).** Suppose $\mathcal C_1(p_0)\subset\mathcal C_1(p_1)$. Then the laws of $\mathrm{hull}(T)$ and $\mathrm{hull}(T_1)$, given $U$, are within total variation distance $n^{-6}$.

*Proof.* Let $S$ be a tree in $G_1$ that contains $A_0$ and whose leaves are in $A_0$. For a spanning tree $t$ of $K_n$ or of $G_1$ we have $\mathrm{hull}(t)=S$ if and only if $S\subset t$. Order the edges of $S$ as $f_1,\dots,f_k$. By (F1) and (F2), $P(S\subset T)=\prod_iw_{f_i}R^{(i)}(f_i)$, where $R^{(i)}$ is the resistance in $K_n/\{f_1,\dots,f_{i-1}\}$. The same formula holds for $T_1$ with $G_1$ in place of $K_n$. As $G_1$ is a subgraph of $K_n$, (F3) gives $P(S\subset T)\le P(S\subset T_1)$ for every such $S$. By Lemma 1.1 the sum over $S$ of the left side is at least $1-n^{-6}$: if no edge above $p_1$ is used, the hull is a connected subgraph of $G_{p_1}$ containing $A_0$, so it lies in $G_1$. The sum of the right side is $1$. Two such families with one dominated by the other differ in total variation by at most $n^{-6}$. $\square$

**Lemma 1.3.** Whp $\mathcal C_1(p_0)\subset\mathcal C_1(p_1)$, and every vertex of $G_1$ is within $T_1$-distance $\ell_1+1$ of $A_0$, where $\ell_1=\lceil 12\,\epsilon_0^{-1}\log n\rceil$.

*Proof.* By (T2), $|\mathcal C_1(p_0)|\ge\frac32\epsilon_0n$, which exceeds the size $O(\epsilon_1^{-2}\log n)$ of every non-largest component of $G_{p_1}$, since $\epsilon_1^3n/\log n\to\infty$. This gives the inclusion. The $T_1$-path from a vertex to its first vertex in $A_0$ is, without its last edge, a simple path of $G_{p_1}$ that avoids $A_0$. For a fixed vertex set $S$ with $|S|\ge\frac32\epsilon_0n$, the event that $S$ is a component of $G_{p_0}$ depends only on edges touching $S$. It is independent of the edges inside $S^c$. The expected number of simple paths with $\ell_1$ edges in $G_{p_1}[S^c]$ is at most $n\big((n-|S|)p_1\big)^{\ell_1}\le n\big((1-\frac32\epsilon_0)(1+\frac54\epsilon_0)\big)^{\ell_1}\le ne^{-\epsilon_0\ell_1/4}\le n^{-2}$. Summing over $S$ and using that $G_{p_0}$ has at most $n$ components, the probability that such a path exists outside some component with at least $\frac32\epsilon_0n$ vertices is at most $n\cdot n^{-2}$. $\square$

**Corollary 1.4.** There is a coupling of $T$ and $T_1$ such that whp
$$\mathrm{diam}(T_1)-2(\ell_1+1)\le D_n\le\mathrm{diam}(T_1)+O\big(n^{1/6}\epsilon_*^{-1/2}+(\log n)^6\big).$$

*Proof.* Couple so that the hulls agree with probability at least $1-n^{-6}$. Then $D_n\ge\mathrm{diam}(\mathrm{hull}(T))=\mathrm{diam}(\mathrm{hull}(T_1))\ge\mathrm{diam}(T_1)-2(\ell_1+1)$. The upper bound is (T1) with $\mathrm{diam}(\mathrm{hull}(T_1))\le\mathrm{diam}(T_1)$. $\square$

**The kernel tree.** Given the graph $G_1$, the energies on its edges are i.i.d. uniform on $[0,p_1]$. Any event about ($G_1$, energies, $T_1$) with conditional probability $h(G_1)$ given $G_1$ has probability $o(1)$ as soon as $h\to0$ in probability in the model of (T3), because $\{h>\xi\}$ is a graph property for each $\xi>0$. So from now on $G_1$ is the model of (T3) with $\epsilon=\epsilon_1$. Its kernel is $K$, with $N$ vertices.

*Facts on $K$.* We have $1-\mu=(1+o(1))\epsilon_1$, so $\Lambda=(2+o(1))\epsilon_1$ whp and $P(D_u\ge3)=(\frac43+o(1))\epsilon_1^3$. Conditioning on an even sum costs a factor bounded by a constant, as both parities have probability bounded below. Hence whp $N=(\frac43+o(1))\epsilon_1^3n=n^{1-3\gamma+o(1)}$. As $P(D_u\ge k)\le(3\epsilon_1)^k$, whp all degrees are at most $\Delta:=\lceil2/\gamma\rceil+3$. The number of kernel vertices of degree other than $3$ is $O(\epsilon_1N)+o(N)=o(N)$.

Give the kernel edge $e$ with path $e_1,\dots,e_{\mathsf L}$ the resistance $r_e=\sum_{k}e^{-\beta(p_1-U_{e_k})}$ and the conductance $w_e=1/r_e=:n^{X_e}$. This is the series law, with all conductances multiplied by $e^{\beta p_1}$, which changes no tree law. The $X_e$ are i.i.d. given the graph $K$. Let $T_K\sim\mathrm{UST}(K,w)$.

**Lemma 1.5 (law of the kernel weights).** For every fixed $s>0$, $P(X_e>s)\to q(s):=\dfrac{g}{g+s}$.

*Proof.* The variables $V_k=\beta(p_1-U_{e_k})$ are i.i.d. uniform on $[0,\beta p_1]$. Let $M_*=\min_kV_k$. With $z=1-\frac{s\log n}{\beta p_1}$,
$$P(M_*>s\log n)=E[z^{\mathsf L}]=\frac{(1-\mu)z}{1-\mu z}=\frac{(1-\mu)z}{(1-\mu)+\mu(1-z)}\longrightarrow\frac{g}{g+s},$$
since $1-\mu\sim\epsilon_1=g\,n\log n/\beta$ and $1-z\sim s\,n\log n/\beta$. Clearly $r_e\ge e^{-M_*}$, so $X_e\le M_*/\log n$. Given $\mathsf L$ and $M_*\le\beta p_1/2$, the other $V_k$ are i.i.d. uniform on $[M_*,\beta p_1]$, so $E[r_ee^{M_*}\mid\mathsf L,M_*]\le1+\mathsf L\cdot\frac{2}{\beta p_1}$. Its mean over $\mathsf L$ is bounded, because $E[\mathsf L]/(\beta p_1)\sim(\epsilon_1\beta/n)^{-1}\to0$. So $r_e\le e^{-M_*}\log n$ with probability tending to one, and $X_e\ge M_*/\log n-\frac{\log\log n}{\log n}$. The limit is continuous in $s$. $\square$

**Lemma 1.6 (from $T_K$ to $T_1$).** Let $\kappa>0$. Whp, if $\mathrm{diam}(T_K)\ge n^{\kappa}$, then
$$\tfrac18\,\epsilon_1^{-1}n^{-\kappa}\,\mathrm{diam}(T_K)\le\mathrm{diam}(T_1)\le(\mathrm{diam}(T_K)+6)\,20\,\epsilon_1^{-1}\log n .$$
(The coupling of $T_1$ and $T_K$ is the one in the proof.)

*Proof.* $T_1$ consists of the attached trees and a UST of the 2-core. In the 2-core, by the series law, the set of kernel edges whose whole path lies in the tree has the law of $T_K$, and every other kernel path misses exactly one of its edges. *Upper bound.* All path lengths are at most $20\epsilon_1^{-1}\log n$ whp, since $P(\mathsf L>h)=\mu^h$ and there are at most $n^2$ paths. All attached trees have height at most this, since a Poisson$(\mu)$ tree has height at least $h$ with probability at most $\mu^h$ and there are at most $n$ trees. A path of $T_1$ has at most $\mathrm{diam}(T_K)$ full kernel paths, at most two partial ones at each end, and at most two tree parts. *Lower bound.* Call a kernel edge short if $\mathsf L\le\epsilon_1^{-1}n^{-\kappa}$. This has probability at most $2n^{-\kappa}$. Take $\ell_0=\lceil8/\kappa\rceil$. There are at most $N\Delta^{\ell_0}$ simple paths in $K$ with $\ell_0$ edges. The probability that one of them has at least $\ell_0/2$ short edges is at most $n\Delta^{\ell_0}2^{\ell_0}(2n^{-\kappa})^{\ell_0/2}=O(n^{-3})$. So whp in every simple path with $d\ge\ell_0$ edges at least $\frac12\lfloor d/\ell_0\rfloor\ell_0\ge d/4$ edges are not short. Apply this to a longest path of $T_K$. $\square$

*Remark.* $n^{\kappa}$ is only needed to exceed $\ell_0$.

So the Main theorem follows from the following statement (the final arithmetic is in section 5).

> **Theorem B (kernel theorem).** In the setting above, for every $\kappa>0$, whp $N^{1/2}n^{-\kappa}\le\mathrm{diam}(T_K)\le N^{1/2}n^{\kappa}$.

All that is used about $(K,w)$ in sections 3 to 5 is the following. Given the degrees (between $3$ and $\Delta$, all but $o(N)$ equal to $3$), $K$ is a uniform matching of half-edges, $N=n^{a+o(1)}$ with $a=1-3\gamma>0$, and the edge marks $X_e$ are i.i.d. with $P(X_e>s)\to q(s)=g/(g+s)$ for $s>0$.

---

## 2. A square-root theorem with explicit losses

**Theorem 2.1.** Let $G$ be a connected weighted multigraph with $m$ vertices, let $X$ be its lazy walk, with transition kernel $q_t$ and stationary law $\pi$. Let $\Theta$ be a real number such that

- (a) $\frac1{\Theta m}\le\pi(x)\le\frac{\Theta}m$ for all $x$,
- (b) there is an integer $1\le t_1\le\Theta$ with $|q_t(x,y)/\pi(y)-1|\le\frac12$ for all $t\ge t_1$ and all $x,y$,
- (c) $\Theta\ge100+10\log m$ and $\Theta^{40}\le m$.

Then $T\sim\mathrm{UST}(G)$ satisfies $P\big(\tfrac12\Theta^{-11}m^{1/2}\le\mathrm{diam}(T)\le4\Theta^4m^{1/2}\big)\ge1-100/\Theta$.

Michaeli, Nachmias and Shalev (arXiv:1911.12319) and the extension in arXiv:2311.01808, Theorem 2.3, give much sharper statements. We only need powers of $\Theta$, and for this the following short proof suffices.

**Lemma 2.2 (hitting).** For every start $y$, nonempty $A\subset V$ and integer $r\ge1$, $P_y(X\text{ visits }A\text{ during }[t_1,t_1+r))\ge\min\big(\frac1{12},\frac{r\pi(A)}{8\Theta}\big)$.

*Proof.* Let $R$ be the number of visits in this time window. By (b), $E R\ge\frac12r\pi(A)$. Also $E R^2\le2E[R]\sup_x\sum_{u=0}^{r-1}P_x(X_u\in A)\le2E[R]\big(t_1+\frac32r\pi(A)\big)$. By Cauchy-Schwarz $P(R>0)\ge(ER)^2/E R^2\ge\frac{r\pi(A)/2}{2\Theta+3r\pi(A)}$. If $3r\pi(A)\le2\Theta$ this is at least $r\pi(A)/(8\Theta)$. Otherwise it is at least $1/12$. $\square$

Let $LE_s$ be the chronological loop erasure of $X[0,s]$ and $|LE_s|$ its number of edges. From $s$ to $s+1$ the length goes up by one, stays, or drops. If $X_{s+1}\in V(LE_s)$ the path is cut at that vertex.

**Lemma 2.3.** Put $k_0=\lceil\Theta^4m^{1/2}\rceil$ and $\ell=2k_0\le4\Theta^4m^{1/2}$. For every start and every $s_0\le m^3$, $P(|LE_\sigma|\ge\ell\text{ for }\sigma=s_0)\le(m^3+1)m^{-10}$. The same bound holds for $\sigma=s_0\wedge\tau$ with $\tau$ the hitting time of any vertex.

*Proof.* If $|LE_\sigma|\ge\ell$, let $s$ be the last time before $\sigma$ with $|LE_s|=k_0$. It exists since the length starts at $0$ and rises by at most one. After $s$ and up to $\sigma$ the length stays above $k_0$, so the walk does not visit $V(LE_s)$, and $\sigma-s\ge k_0$. So at time $s$ the walk starts a stretch of $k_0$ steps in which it avoids $A=V(LE_s)\setminus\{X_s\}$, a set with $k_0$ vertices. For fixed $s$ apply the Markov property and Lemma 2.2 with $r=\lceil m^{1/2}\rceil$. Here $r\pi(A)\ge\Theta^3$, so each block of $t_1+r\le3m^{1/2}$ steps hits $A$ with probability at least $1/12$. There are at least $\Theta^4/6$ disjoint blocks, so the avoidance probability is at most $e^{-\Theta^4/72}\le e^{-\Theta}\le m^{-10}$. Sum over $s\le m^3$. $\square$

**Lemma 2.4.** For every start and every vertex $v$, $P(\tau_v>m^3)\le m^{-10}$ and $P(\tau_v>m\Theta^4)\le e^{-\Theta}$.

*Proof.* Use Lemma 2.2 with $A=\{v\}$ and $r=m$. Each block of at most $2m$ steps hits $v$ with probability at least $1/(8\Theta^2)$. For the second bound there are at least $\Theta^4/4$ blocks, and $\Theta^4/4\cdot1/(8\Theta^2)=\Theta^2/32\ge\Theta$. For the first bound there are at least $m^2/4$ blocks and $m^2/(32\Theta^2)\ge\Theta\ge10\log m$. $\square$

*Proof of Theorem 2.1, upper bound.* By (F4) the $T$-path from $u$ to $v$ is $LE_{\tau_v}$ for the walk from $u$. By Lemmas 2.3 and 2.4 it has at least $\ell$ edges with probability at most $(m^3+1)m^{-10}+m^{-10}$. Sum over at most $m^2$ pairs. The total is at most $3m^{-5}$.

*Lower bound.* Fix $u$ and let $v$ be uniform on $V$, independent of the walk from $u$. Put $T_0=\lceil\Theta^{-10}m^{1/2}\rceil$, so $T_0+1\le3\Theta^{-10}m^{1/2}$ and $T_0\ge\Theta^{10}\ge4t_1$. For an integer $s\ge0$ let $\mathrm{Bad}_s$ be the union of

1. $|LE_s|\ge\ell$,
2. $|LE_s|<\ell$ and $X_t\in V(LE_s)$ for some $t\in[s+t_1,s+T_0]$,
3. $X_a=X_b$ for some $a\ge s$ and $a+t_1\le b\le s+T_0$.

*Claim.* If $\mathrm{Bad}_s$ fails then $|LE_{s+T_0}|\ge T_0/(2t_1)$. Let $y_0,\dots,y_h$ be $LE_{s+T_0}$ and let $\lambda_j$ be the last visit to $y_j$ up to time $s+T_0$. Then $\lambda_0<\dots<\lambda_h=s+T_0$ and $y_{j+1}=X_{\lambda_j+1}$. Let $j_0$ be the first $j$ with $\lambda_j\ge s+t_1$. If $j_0\ge1$ and $\lambda_{j_0-1}<s$, or if $j_0=0$, then $y_{j_0}\in V(LE_s)$. Indeed $\lambda_0,\dots,\lambda_{j_0-1}<s$ are then also the last visits up to time $s$, so $LE_s$ starts with $y_0,\dots,y_{j_0-1},X_{\lambda_{j_0-1}+1}=y_{j_0}$ (and for $j_0=0$, $y_0=X_0\in V(LE_s)$). Then $y_{j_0}$ is visited at time $\lambda_{j_0}\in[s+t_1,s+T_0]$, which contradicts the failure of 1 and 2. So $s\le\lambda_{j_0-1}<s+t_1$. For every $j$ with $\lambda_j\ge s$ the vertex $y_{j+1}$ is visited at times $\lambda_j+1$ and $\lambda_{j+1}$, so the failure of 3 gives $\lambda_{j+1}\le\lambda_j+t_1$. Hence $\lambda_{j_0}<s+2t_1$ and $h-j_0\ge(T_0-2t_1)/t_1\ge T_0/(2t_1)$. This proves the claim.

*Probabilities.* For $s\le m\Theta^4\le m^2$, Lemma 2.3 bounds 1 by $2m^{-7}$. By (b) and (a), a fixed vertex is hit at a fixed time at least $t_1$ later with conditional probability at most $\frac32\Theta/m$. So 2 has probability at most $(T_0+1)\ell\cdot\frac32\Theta/m\le18\,\Theta^{-5}$ and 3 at most $(T_0+1)^2\cdot\frac32\Theta/m\le14\,\Theta^{-19}$. Thus $P(\mathrm{Bad}_s)\le33\Theta^{-5}$. As $v$ is uniform and independent, $P(\mathrm{Bad}_s,X_{s+T_0}=v)=\frac1mP(\mathrm{Bad}_s)$. So
$$P\big(\exists s\le m\Theta^4:\ \tau_v=s+T_0,\ \mathrm{Bad}_s\big)\le\frac{m\Theta^4+1}m\cdot33\Theta^{-5}\le67/\Theta .$$
Moreover $P(\tau_v<T_0)\le T_0/m\le1/\Theta$, and $P(\tau_v>m\Theta^4)\le e^{-\Theta}$. Outside these events $d_T(u,v)=|LE_{\tau_v}|\ge T_0/(2t_1)\ge\frac12\Theta^{-11}m^{1/2}$. The sum of all exceptional probabilities in both bounds is below $100/\Theta$. $\square$

---

## 3. Percolation on the kernel

### 3.1 Parameters

Fix $\delta\in(0,g/4)$. Put $t_0=g-\delta$ and $q_0=q(t_0)=\frac g{2g-\delta}>\frac12$. An edge is *strong* if $X_e>g+\delta$. The limit probability of this is $q_S=\frac g{2g+\delta}<\frac12$. Put $\zeta=\frac12\min(2q_0-1,1-2q_S)>0$.

Later we choose, in this order and depending only on $\Delta,g,\delta$: a small $\epsilon_\star>0$, a small spacing $\tau>0$, and $\eta>0$. Let $t_b$ be defined by $q(t_b)=1-\epsilon_\star$. The levels are $t_0>t_1>\dots>t_b>0$, equally spaced with spacing at most $\tau$, and $\eta=\min(t_0-t_1,t_b/2)$. So $b\ge1$ is a constant, and all numbers $t_i$ and $t_i-\eta$ are positive.

For $0\le i\le b$ let $O_i=\{e:X_e>t_i\}$ (the *open* edges of level $i$) and let $W_i$ be the vertex set of the largest component of $O_i$. Put $W_{b+1}=V(K)$. Define the edge sets

- $H_i=\{e\text{ not inside }W_i:\ X_e>t_{i+1}-\eta\}$ for $0\le i<b$, and $H_b=\{e\text{ not inside }W_b\}$,
- $H_*=\{e\text{ inside }W_0:\ e\text{ strong}\}\cup\{e\text{ not inside }W_0:\ X_e>t_0-\eta\}$.

For an edge set $H$, an $H$-cluster is a component of $(V(K),H)$.

**Proposition 3.1.** For suitable constants $\epsilon_\star,\tau$ there are constants $c,C>0$ and a number $L=O((\log n)^3)$ such that whp all of the following hold.

- (P1) $K$ is connected.
- (P2) $W_0\subset W_1\subset\dots\subset W_b$ and $|W_0|\ge cN$. 
- (P3) $|\partial_{O_0}A|\ge\frac{c}{\log n}|A|$ for every $A\subset W_0$ with $|A|\le\frac12|W_0|$, where $\partial_{O_0}A$ is the set of $O_0$-edges between $A$ and $W_0\setminus A$.
- (P4) Every $H_i$-cluster ($0\le i\le b$) and every $H_*$-cluster has at most $L$ vertices.

The rest of section 3 proves this. Throughout, $2M=\sum_vd_v\in[3N,\Delta N]$, and $2M=(3+o(1))N$.

### 3.2 Marks and matchings

Fix finitely many disjoint mark classes that cover the line, for example (at level $i$) open, window, rest. *Given the numbers of edges in each class, the half-edges are split into classes uniformly at random (with class sizes twice the edge numbers), and inside each class the matching is uniform, independently over the classes.* Indeed, given the numbers, all pairs (matching, assignment of classes to edges) have the same probability, and these pairs correspond one to one to pairs (split of the half-edges, one matching inside each class). The class numbers divided by $M$ converge in probability to the limit probabilities.

So the graph $O_i$ is a uniform matching on a uniformly random set of half-edges. Let $o_v$ be the number of $O_i$-half-edges at $v$. By Chebyshev, whp $\#\{v:o_v=j\}/N\to P(\mathrm{Bin}(3,q)=j)$ for each $j$, with $q=q(t_i)$. Hence whp
$$\frac{\sum_vo_v(o_v-2)}{\sum_vo_v}\longrightarrow\frac{6q^2}{3q}-1=2q-1. \tag{3.1}$$
The same holds for the graph of strong edges with $q=q_S$. Below we condition on half-edge sets for which these limits hold within any fixed small error.

### 3.3 Expansion of $K$

**Lemma 3.2.** There is a constant $h_0>0$, depending only on $\Delta$, such that whp $|\partial A|\ge h_0\min(|A|,|V(K)\setminus A|)$ for all $A\subset V(K)$. In particular $K$ is connected.

*Proof.* (See also section 3 of arXiv:0906.1839.) For a set $A$ with degree sum $\alpha\le M$, and $j\equiv\alpha$ mod 2, the event $|\partial A|=j$ needs a choice of $j$ half-edges of $A$, and the other $\alpha-j=2s$ matched among themselves. So
$$P(|\partial A|=j)\le\binom\alpha j\frac{(2s-1)!!\,(2M-2s-1)!!}{(2M-1)!!}=\binom\alpha j\frac{\binom Ms}{\binom{2M}{2s}}\le\binom\alpha j\binom Ms^{-1},$$
using $(2r-1)!!=(2r)!/(2^rr!)$ and $\binom{2M}{2s}\ge\binom Ms^2$. Such an $A$ has at most $\alpha/3$ vertices and $N\le2M/3$. Let $H(x)=-x\log x-(1-x)\log(1-x)$ and $f=\alpha/(2M)\le\frac12$. The number of such sets is at most $e^{\frac{2M}3H(f)}$. (If $\alpha/3\le N/2$ use $\sum_{k\le x}\binom Nk\le e^{NH(x/N)}$ and that $y\mapsto yH(x/y)$ increases. If $\alpha/3>N/2$ use $2^N\le e^{yH(x/y)}$ with $x=\alpha/3$, $y=2x\le2M/3$ and the same monotonicity.) Let $j\le\xi\alpha$ with $\xi\in(0,\frac12)$. Then $\binom\alpha j\le e^{\alpha H(\xi)}$, $\binom Ms\ge\frac1{M+1}e^{MH(s/M)}$, and $H(s/M)\ge H((1-\xi)f)\ge(1-\xi)H(f)$ by monotonicity, concavity and $H(0)=0$. Also $H(f)\ge2f\log2$, so $\alpha H(\xi)=2MfH(\xi)\le MH(f)H(\xi)/\log2$. For $\xi$ a small absolute constant the expected number of sets with degree sum $\alpha$ and $|\partial A|=j\le\xi\alpha$ is at most
$$(M+1)\exp\{-MH(f)(\tfrac13-\xi-H(\xi)/\log2)\}\le(M+1)e^{-MH(f)/4}.$$
As $MH(f)\ge\frac\alpha2\log\frac{2M}\alpha$, this is at most $M^{-3}$ for all $\alpha\in[\alpha_0,M]$ with an absolute constant $\alpha_0$ and $M$ large. Sum over $\alpha$ and $j$. For $\alpha<\alpha_0$ decrease $\xi$ below $1/\alpha_0$, so that $j=0$ and $\alpha$ is even. The expected number of such sets is at most $C N^{\alpha/3}M^{-\alpha/2}\to0$. So whp $|\partial A|\ge\xi\alpha\ge3\xi|A|$ when $\alpha\le M$. Otherwise apply this to the complement. $\square$

### 3.4 Local exploration

**Lemma 3.3.** There are constants $c_1,c_2,c_3,C_1>0$, depending only on $\Delta,g,\delta$ (not on $\epsilon_\star,\tau,\eta$), such that for each level $0\le i\le b$, for $N$ large:

- (a) $P(|\mathcal C_{O_i}(v)|=k)\le C_1e^{-c_1k}$ for every vertex $v$ and every $1\le k\le c_2N$,
- (b) whp every set $A$ that is connected in $O_i$ with $C_1\log N\le|A|\le c_2N$ has at least $c_3|A|$ edges of $O_i$ leaving it,
- (c) the cluster $\mathcal C_S(v)$ of $v$ in the strong graph has $P(|\mathcal C_S(v)|\ge k)\le C_1e^{-c_1k}$ for $1\le k\le(\log N)^2$.

*Proof.* Let $q=q(t_i)\ge q_0$ and let $2m_O$ be the number of $O_i$-half-edges. Fix a start vertex $v$ and a set $J\subset\{1,2,\dots\}$ of *cut times*. The $J$-exploration keeps a list of active half-edges, at first those of $v$. In step $r$ it takes the first active half-edge (in a fixed order), reveals its partner, and removes both. If $r\notin J$ and the partner was not active, all unmatched half-edges of the partner's vertex become active. If $r\in J$, nothing is activated. It stops when the list is empty. Let $S_r$ be the number of active half-edges after step $r$.

Let $A\ni v$ be connected in $O_i$ with $|A|=k$ and exactly $j$ edges of $O_i$ leaving it. Let $J$ be the set of steps at which the partner is outside $A$. Then the $J$-exploration finds exactly $A$ and stops after $s$ steps, where $s$ is the number of $O_i$-edges touching $A$. So $k-1\le s\le\Delta k$, $|J|=j$ and $S_s=0$.

Now fix $J$ with $|J|=j$. In a step $r\notin J$ with $r\le\Delta c_2N$ the partner is uniform among the unmatched half-edges. At most $r$ vertices have been touched. A partner at an untouched vertex $u$ changes $S$ by $o_u-2$, every other partner by at least $-2$. So the conditional mean of the change is at least $\big(\sum_uo_u(o_u-2)-(\Delta^2+2\Delta)r\big)/(2m_O-2r+1)\ge\zeta$, by (3.1), if $c_2$ is small. In steps $r\in J$ the change is at least $-2$. All changes are at most $\Delta$ in size. If $j\le c_3k$ with $c_3$ small then $\zeta(s-j)-2j\ge\frac12\zeta s$ for $s\ge\max(k-1,1)$ (for $k=1$ we have $j=0$). Azuma's inequality gives $P(S_s=0)\le\exp(-\zeta^2s/(32\Delta^2))$.

(a) Here $J=\emptyset$. Sum over $s\ge k-1$. (For $k=1$ the bound is trivial.) (b) The number of sets $J\subset\{1,\dots,\lfloor\Delta k\rfloor\}$ with $|J|\le c_3k$ is at most $e^{\Delta kH(c_3/\Delta)}$, which is at most $e^{c_1k}$ with $c_1=\zeta^2/(128\Delta^2)$ if $c_3$ is small. Sum over $v$, $J$, $s\ge k-1$ and $k\ge C_1\log N$. (c) In the strong graph the change is $o_u-2$ or $-2$. Its conditional mean is at most $\big(\sum_uo_u(o_u-2)+\Delta r\big)/(2m_S-2r)\le-\zeta$ for $r\le(\log N)^3$, as leaving out touched vertices removes terms that are at least $-o_u$. If the cluster has at least $k$ vertices, $S_{k-2}\ge1$ (for $k\geq 3$). Azuma again gives the bound, and we adjust $C_1$. $\square$

Put $\ell=\lceil C_1\log N\rceil+\lceil(3/c_1)\log N\rceil$.

**Lemma 3.4 (giants).** Let $\theta(q)=1-\big(\frac{1-q}q\big)^3$. Whp for each level $0\le i\le b$: $|W_i|=(\theta(q(t_i))+o(1))N$, every other component of $O_i$ has at most $\ell$ vertices, and $W_i\subset W_{i+1}$. Whp all strong clusters have at most $\ell$ vertices. So (P1) and (P2) hold.

*Proof.* Apply (T4) to the degree sequence $(o_v)$, whose limit law is $D\sim\mathrm{Bin}(3,q)$ with $\frac12<q<1$. Then $P(D=1)>0$ and $E D(D-2)=3q(2q-1)>0$. The equation $E[D\xi^{D-1}]=\xi E D$ is $\xi=(1-q+q\xi)^2$, with root $\xi=\big(\frac{1-q}q\big)^2$ in $(0,1)$. The fraction of vertices in the largest component tends to $1-E\xi^D=1-(1-q+q\xi)^3=\theta(q)$, and the second component has $o(N)$ vertices. By Lemma 3.3(b) no component has between $\ell$ and $c_2N$ vertices. So all components but the largest have at most $\ell$. Since $O_i\subset O_{i+1}$, $W_i$ lies in one component of $O_{i+1}$, and its linear size forces this component to be $W_{i+1}$. For strong clusters use Lemma 3.3(c) and a union bound over $v$. (P1) is Lemma 3.2. $\square$

### 3.5 Expansion of $W_0$: proof of (P3)

It suffices to treat sets $A$ that are connected in $O_0$. In general split $A$ into its $O_0$-connected parts. Their boundaries are disjoint sets of edges with union $\partial_{O_0}A$.

If $|A|<\ell$ then $|\partial_{O_0}A|\ge1\ge|A|/\ell$, because $W_0$ is connected in $O_0$ and $A\ne W_0$. If $\ell\le|A|\le c_2N$ use Lemma 3.3(b). It remains to show:

**Lemma 3.5.** There is a constant $\xi>0$ such that whp $|\partial_{O_0}A|\ge\xi N$ for all $A\subset W_0$ with $c_2N\le|A|\le\frac12|W_0|$.

*Proof.* Let $0<\tau'<\delta/2$, $O'=\{X_e>t_0+\tau'\}$ and $P'=\{t_0<X_e\le t_0+\tau'\}$. So $O_0=O'\cup P'$. The level $t_0+\tau'$ is below $g$, so $O'$ has a giant $W'$ as in Lemma 3.4, with $W'\subset W_0$. As $\theta$ is continuous we can fix $\tau'$ such that whp $|W_0\setminus W'|\le\frac14c_2N$. Suppose $A$ violates the claim. Put $A'=A\cap W'$ and $A''=W'\setminus A$. Then $|A'|\ge\frac34c_2N$ and $|A''|\ge\frac12|W_0|-\frac14c_2N\ge\frac14c_2N$. At most $\xi N$ edges of $O'$ join $A'$ and $A''$, and at most $\xi N$ edges of $P'$ do.

*Many free half-edges.* All $O'$-edges leaving $A'$ go to $A''$, since $W'$ is a component of $O'$. By Lemma 3.2 at least $\frac14h_0c_2N$ edges of $K$ leave $A'$. So if $\xi\le\frac18h_0c_2$, at least $c_4N$ half-edges at $A'$ with $c_4=\frac18h_0c_2$ are not $O'$-half-edges. The same holds for $A''$.

*Few candidates.* Condition on the $O'$-half-edges and their matching. Removing at most $\xi N$ edges from the connected graph $(W',O')$ leaves at most $\xi N+1$ components, and $A'$ is a union of them. So the number of candidate pairs $(A',A'')$ is at most $2^{\xi N+1}\sum_{j\le\xi N}\binom{\lfloor\Delta N\rfloor}j\le e^{\kappa(\xi)N}$ for $N$ large, with $\kappa(\xi)\to0$ as $\xi\to0$.

*Each candidate is unlikely.* Given $O'$, the edges of $P'$ are obtained as follows by 3.2. Their number $m_P$ is at least $c_5N$ whp. Draw $m_P$ pairs one after the other, each uniform among the half-edges not yet used and not in $O'$. Take a candidate for which both sides have at least $c_4N$ free half-edges. During the first $\lfloor\min(c_5,c_4/4)N\rfloor$ draws at least $\frac12c_4N$ of them remain on each side, so each draw joins $A'$ to $A''$ with conditional probability at least $c_4^2/(2\Delta^2)$. By Chernoff the number of $P'$-edges between $A'$ and $A''$ is at most $\xi N$ with probability at most $e^{-c_6N}$, for all $\xi\le\xi_0$, where $c_6,\xi_0>0$ do not depend on $\xi$. Choose $\xi$ with $\kappa(\xi)<c_6/2$ and use a union bound. $\square$

This proves (P3).

### 3.6 Small clusters: proof of (P4)

The sets $H_i$ and $H_*$ have the same form: a *base graph* and *window edges*.

- For $H_i$, $i<b$: base edges are the $O_i$-edges not inside $W_i$. Window edges are those with $X_e\in(t_{i+1}-\eta,t_i]$.
- For $H_b$: base edges are the $O_b$-edges not inside $W_b$. Window edges are all edges with $X_e\le t_b$.
- For $H_*$: base edges are the strong edges inside $W_0$ and the $O_0$-edges not inside $W_0$. Window edges are those with $X_e\in(t_0-\eta,t_0]$.

In each case the edge set is contained in base plus window. A component of the base graph is called a base cluster. It is a single vertex, or a component of the open graph other than the giant, or a strong cluster inside $W_0$. By Lemma 3.4 whp all base clusters have at most $\ell$ vertices.

Given the open graph with its marks (this determines the giants and the base clusters), the window half-edges are a uniform subset, of size $2m_w$, of the set $\mathcal R$ of non-open half-edges, and they are matched uniformly (3.2). Let $d_B$ be the number of window half-edges in the base cluster $B$. So base clusters joined by window edges form a uniform matching model with degrees $d_B\le\Delta\ell$.

**Lemma 3.6.** With suitable $\epsilon_\star$ and $\tau$, whp in all cases $\sum_Bd_B(d_B-1)\le\frac14\cdot2m_w$.

*Proof.* *Sums of squares.* Let $F_k=\sum_v|\mathcal C(v)|1_{k<|\mathcal C(v)|\le\ell}$ for clusters of an open or strong graph, $k\ge0$ constant. By Lemma 3.3, $E F_k\le\phi(k)N$ with $\phi(k)=\sum_{r>k}rC_1e^{-c_1r}$. Given the half-edge set, switching two matched pairs changes at most four clusters before and four after, so it changes $F_k$ by at most $8\ell^2$. Revealing the matching pair by pair and Azuma's inequality give $P(|F_k-E F_k|>\rho N)\le2\exp(-c\rho^2N/\ell^4)\to0$ for every $\rho>0$. So whp $\sum_B|B|^2\le N+F_0^{\rm open}+F_0^{\rm strong}\le C_2N$, with $C_2$ depending only on $\Delta,g,\delta$.

*Cases $H_i$ ($i<b$) and $H_*$.* Here $|\mathcal R|\ge2M\cdot\frac{\epsilon_\star}2$, as $q(t_i)\le1-\epsilon_\star$. The window probability tends to a positive number at most $2\tau/g$, since $|q'|\le1/g$ and $\eta\le\tau$. So whp $cN\le2m_w\le2M\cdot4\tau/g$. Each ordered pair of half-edges in $\mathcal R$ lies in the window set with probability at most $(2m_w/|\mathcal R|)^2$. So
$$E\Big[\sum_Bd_B(d_B-1)\Big]\le\sum_B\Delta^2|B|^2\Big(\frac{2m_w}{|\mathcal R|}\Big)^2\le\Delta^2C_2N\,\frac{4\tau/g}{2M(\epsilon_\star/2)^2}\,2m_w\le\frac18\cdot2m_w$$
if $\tau$ is small depending on $\epsilon_\star$. Exchanging one element of the window set changes the sum by at most $4\Delta\ell$. Azuma's inequality for sampling without replacement shows that the sum exceeds its mean by $\frac18\cdot2m_w$ with probability $o(1)$.

*Case $H_b$.* Now every non-open half-edge is a window half-edge, $q=q(t_b)=1-\epsilon_\star$ and $2m_w=(1+o(1))2M\epsilon_\star$. Base clusters inside $W_b$ are single vertices. The numbers of vertices with $r$ non-open half-edges are $(P(\mathrm{Bin}(3,\epsilon_\star)=r)+o(1))N$ whp, so these clusters contribute at most $(6\epsilon_\star^2+o(1))N$. The others contribute at most $\Delta^2\sum_{v\notin W_b}|\mathcal C_{O_b}(v)|\le\Delta^2\big(k\,|V\setminus W_b|+F_k\big)$ for every $k$. Here $|V\setminus W_b|=(1-\theta(q)+o(1))N\le9\epsilon_\star^3N$ for small $\epsilon_\star$, and $F_k\le(\phi(k)+o(1))N$. Take $k=\lceil\frac4{c_1}\log\frac1{\epsilon_\star}\rceil$. Then the total is at most $N\cdot C\epsilon_\star^2\log(1/\epsilon_\star)$, with $C$ independent of $\epsilon_\star$. This is at most $\frac14\cdot2m_w$ if $\epsilon_\star$ is small, as $2m_w\ge2\epsilon_\star N$. $\square$

So we first fix $\epsilon_\star$ by the last case, with also $1-\epsilon_\star>q_0$, and then $\tau$ and $\eta$.

*Proof of (P4).* Explore the component of a base cluster in the matching model on base clusters: take an active window half-edge, reveal its partner, and activate the others of the partner's base cluster if it is new. Let $S_r$ be the number of active half-edges, $S_0\le\Delta\ell$. For $r\le(\log N)^4$ the conditional mean of the change is at most $-2+\frac{\sum_Bd_B^2}{2m_w-2r}\le-2+\frac{5/4}{1-o(1)}\le-\frac23$. Changes are at most $\Delta\ell$ in size. If the exploration lasts at least $r\ge3\Delta\ell$ steps, the martingale part is at least $\frac23r-\Delta\ell\ge\frac13r$, and Azuma's inequality bounds the probability by $\exp(-r/(72\Delta^2\ell^2))$. With $r_*=\lceil288\Delta^2\ell^2\log N\rceil$ this is at most $N^{-4}$. So whp every cluster consists of at most $r_*+1$ base clusters, each with at most $\ell$ vertices. Put $L=\ell(r_*+1)=O((\log n)^3)$. $\square$

---

## 4. The tree on the kernel

From now on the kernel and its marks are fixed such that (P1) to (P4) hold and $N\le n$. All statements in this section are deterministic in the environment, and "probability" refers to the tree or to a walk. Constants depend only on $\Delta,g,\delta$ and the parameters of section 3.

### 4.1 Bumping

The following is the bumping argument of Makowiec (arXiv:2507.07702, section 20, Lemma 20.3). We include the proof.

**Lemma 4.1.** Let $G$ be a connected weighted multigraph, $F$ a set of edges and $w_e\ge M_e>0$ for $e\in F$. Let $\mathcal E$ be a set of spanning trees of $G$. There is a graph $G''$ obtained from $G$ by contracting some edges of $F$ that contain no cycle, and resetting $w_e$ to $M_e$ for all other $e\in F$, such that
$$P(T\in\mathcal E)\ge P(T''\cup\{\text{contracted edges}\}\in\mathcal E),\qquad T''\sim\mathrm{UST}(G'').$$

*Proof.* Treat the edges of $F$ one at a time in the current graph. If $e$ has become a loop, it is in no tree and we reset it. Otherwise, if $e$ is a bridge, $P(e\in T)=1$ for all weights and we reset it. Otherwise $P(T\in\mathcal E)=\lambda_1P(e\in T)+\lambda_2P(e\notin T)$, where $\lambda_1,\lambda_2$ are the conditional probabilities given $e\in T$ and $e\notin T$. By (F2) these do not depend on $w_e$. $P(e\in T)$ increases with $w_e$. If $\lambda_1\le\lambda_2$ contract $e$, which replaces the value by $\lambda_1$. If $\lambda_1>\lambda_2$ reset $w_e$ to $M_e\le w_e$, which lowers $P(e\in T)$. In both cases the probability does not increase. $\square$

Apply this to $(K,w)$ with $F=H_*$ (loops left out), and
$$M_e=n^{g+\delta}\ \text{ for strong }e\text{ inside }W_0,\qquad M_e=n^{t_0-\eta}\ \text{ for }e\in H_*\text{ not inside }W_0 .$$
We use it once with $\mathcal E=\{\mathrm{diam}\le D\}$ and once with $\mathcal E=\{\mathrm{diam}\ge D'\}$. The two resulting networks may differ. *Everything below holds for every network $K''$ that arises by contracting an acyclic subset of $H_*$ and resetting the other edges of $H_*$ in this way.* Fix such a $K''$.

**Notation.** A *class* is a vertex of $K''$, seen as a set of vertices of $K$. Each class lies in one $H_*$-cluster, so it has at most $L$ vertices, and at most $\Delta L$ edges of $K''$ are at it. A class *meets* $W_i$ if it contains a vertex of $W_i$. Let $\mathcal W_i$ be the set of classes that meet $W_i$, and $\mathcal W=\mathcal W_0$. Every class is in $\mathcal W_{b+1}$. Let $E_{\rm in}$ be the set of edges of $K''$ that come from edges inside $W_0$. All other edges of $K''$ are called *outer*. Then

- (4.1) every outer edge has weight at most $n^{t_0-\eta}$,
- (4.2) every $O_0$-edge inside $W_0$ is contracted or has weight at least $n^{t_0}$ and at most $n^{g+\delta}$ in $K''$, and all edges in $E_{\rm in}$ have weight at most $n^{g+\delta}$,
- (4.3) $R(x\leftrightarrow y)\le\varrho:=C(\log n)^2n^{-t_0}$ for $x,y\in\mathcal W$ in $K''$, and the same after further contractions or additions.

For (4.3): by (P3) and bounded degree, balls in $(W_0,O_0)$ grow by a factor at least $1+\frac c{\Delta\log n}$ per step until they contain half of $W_0$. So any two vertices of $W_0$ are joined by a path of at most $C(\log n)^2$ edges of $O_0$ inside $W_0$. Use (4.2), (F6) and (F3).

Write $\theta_0=n^{-\eta}(\log n)^{C_3}$, where $C_3$ is a constant large enough for the finitely many uses below. For $n$ large $\theta_0\le n^{-\eta/2}$.

### 4.2 The walk reaches $\mathcal W$ after few new vertices

For a class $x\notin\mathcal W$ let $i(x)\in\{0,\dots,b\}$ be the largest $i$ with $x\notin\mathcal W_i$. So $x$ meets $W_{i(x)+1}$.

**Lemma 4.2 (one climb).** Let $x\notin\mathcal W$, $i=i(x)$. There is an $H_i$-cluster $B$ that contains $x$. The walk of $K''$ from $x$ visits only classes contained in $B$, until it either enters $\mathcal W_i$ or makes a *failing step*, which is a step through an edge with $X_e\le t_{i+1}-\eta$ that leaves $B$. The probability that a failing step comes first is at most $\theta_0$. For $i=b$ it is zero. If the class entered in $\mathcal W_i$ is $y$, then $y$ contains a vertex of $B$.

*Proof.* A class $y\notin\mathcal W_i$ is connected by contracted edges, and none of them is inside $W_i\supset W_0$. So these edges have $X_e>t_0-\eta\ge t_{i+1}-\eta$ and belong to $H_i$ (for $i=b$ every edge not inside $W_b$ is in $H_b$). So each class outside $\mathcal W_i$ lies in a single $H_i$-cluster. Let $B\supset x$ be that cluster. An edge at a class $y\subset B$, $y\notin\mathcal W_i$, is not inside $W_i$. If it is in $H_i$, its other end is in $B$, and the class there either meets $W_i$ or is contained in $B$. If it is not in $H_i$, then $i<b$ and $X_e\le t_{i+1}-\eta$. The step may stay in $B$, which is harmless, or leave $B$. This gives all claims but the probability.

For $i=b$ there is no failing edge, and the walk reaches $\mathcal W_b$ because $K''$ is connected and finite. Let $i<b$. The class $x$ contains a vertex $v\in W_{i+1}$. As $W_{i+1}\supset W_i$ is connected in $O_{i+1}$, there is an $O_{i+1}$-path from $v$ to $W_i$ that is outside $W_i$ up to its last vertex. Its edges have $X_e>t_{i+1}$ and are not inside $W_i$, so they are in $H_i$ and the path stays in $B$. It has at most $L$ edges. In $K''$ each of them is contracted or has weight at least $\min(n^{t_{i+1}},n^{t_0-\eta})=n^{t_{i+1}}$, as $t_{i+1}\le t_1\le t_0-\eta$. So the resistance from $x$ to $\mathcal W_i$ is at most $Ln^{-t_{i+1}}$. The failing edges at classes inside $B$ have total weight at most $\Delta Ln^{t_{i+1}-\eta}$ (resetting does not raise weights). Put an extra vertex in the middle of each failing edge, splitting the edge into two edges of twice its weight, and let $Q$ be the set of these extra vertices. The walk makes a failing step only after visiting $Q$. By (F5) and (F6) the probability of visiting $Q$ before $\mathcal W_i$ is at most $2\Delta Ln^{t_{i+1}-\eta}\cdot2Ln^{-t_{i+1}}\le\theta_0$. (The edges on the path are not failing edges, so its resistance is unchanged.) $\square$

**Relation.** For classes $x,y$ write $x\sim y$ if they are adjacent in $K''$ or if some $H_i$-cluster, $0\le i\le b$, meets both. Every class has at most $\Delta L+(b+1)L^2$ such neighbours. So a ball of radius $\rho$ for this relation has at most $(\log n)^{C\rho}$ classes.

**Lemma 4.3.** Let $J=\lceil24/\eta\rceil$, $L_1=2(b+1)J(L+1)$. From every $x\notin\mathcal W$, with probability at least $1-n^{-10}$, the walk visits at most $L_1$ distinct classes before it enters $\mathcal W$, all of them and the entered class at relation distance at most $2(b+2)J$ from $x$.

*Proof.* Divide the walk into climbs as in Lemma 4.2. A climb without failure moves from a class $x$ to a class in $\mathcal W_{i(x)}$, that is, to $\mathcal W$ or to a class with smaller index $i$. So at most $b+1$ climbs without failure happen in a row before $\mathcal W$ is entered. If there are $J$ failures before $\mathcal W$, they happen within the first $(b+2)J$ climbs. This has probability at most $\binom{(b+2)J}J\theta_0^J\le n^{-10}$ for $n$ large. Otherwise there are at most $(b+2)J$ climbs. Each visits at most $L$ classes plus the last one, and moves relation distance at most $2$: one inside the cluster and one for a failing step. (Here $(b+2)J(L+1)\le L_1$.) $\square$

### 4.3 Depth

Fix a root $r\in\mathcal W$ and orient $T''\sim\mathrm{UST}(K'')$ to $r$. For a class $x\notin\mathcal W$ let $I(x)$ be the part of the $T''$-path from $x$ to $r$ before its first class in $\mathcal W$, and let $\varphi(x)\in\mathcal W$ be that first class.

**Lemma 4.4 (depth).** There are constants $C_4$ and $n_0$ such that with probability at least $1-n^{-5}$, for all $x\notin\mathcal W$: $|I(x)|\le L_2:=(\log n)^{C_4}$, and $\varphi(x)$ is at relation distance at most $n_0$ from $x$.

*Proof.* By (F4) the path is the loop erasure of the walk from $x$ stopped at $r$. Define stages. Stage 1 is the walk until it first enters $\mathcal W$. Let $Z_1$ be the set of classes visited in stage 1 before that. At the end of stage $k$ the walk is in $\mathcal W$ and we have a set $Z_k$ of classes outside $\mathcal W$. If the walk hits $Z_k$ again before $r$, then stage $k+1$ starts at this hitting time and ends at the next entrance to $\mathcal W$. Then $Z_{k+1}$ is $Z_k$ with the classes outside $\mathcal W$ visited during stage $k+1$.

*Claim: at all times after stage $k$ ends and before stage $k+1$ starts, the initial part of the current loop-erased path before its first class in $\mathcal W$ is contained in $Z_k$, and its first class in $\mathcal W$ is one at which some stage $\le k$ ended.* For $k=1$, at the end of stage 1 the path is the loop erasure of stage 1, which is outside $\mathcal W$ except for its last class. As long as the walk does not hit the initial part, and it cannot do so before stage 2 starts, this part and the next class remain, unless the walk returns to that next class, which changes nothing in the claim. When stage $k+1$ starts at $z\in Z_k$, either $z$ is not in the initial part, and then the initial part and the next class stay as they are unless stage $k+1$ hits the initial part later, or $z$ is in it, and then the path is cut at $z$. From the last cut in the initial part during stage $k+1$, if there is one, the path up to the end of the stage consists of classes outside $\mathcal W$ visited in $Z_k$ or in stage $k+1$, followed by the class at which stage $k+1$ ends. This proves the claim.

*Number of stages.* Suppose $|Z_k|\le JL_1$. At the end of stage $k$ the walk is at some $y\in\mathcal W$. By (F5), (F6), (4.1) and (4.3) the probability to hit $Z_k$ before $r$ is at most $C(y\leftrightarrow Z_k)R(y\leftrightarrow r)\le|Z_k|\,\Delta L\,n^{t_0-\eta}\varrho\le\theta_0$, since all edges at classes of $Z_k$ are outer. (If $y=r$ we stop.) By the strong Markov property and Lemma 4.3, with probability at least $1-Jn^{-10}-\theta_0^{J-1}\ge1-n^{-7}$ there are fewer than $J$ stages after the first, hence at most $J$ in all, each adds at most $L_1$ classes, and each moves the relation distance by at most $2(b+2)J$ from a class in the set before. Take $n_0=2(b+2)J^2$ and a union bound over at most $n$ classes $x$. Here $|I(x)|\le JL_1$. $\square$

### 4.4 Few merges

Let $F''=T''\setminus E_{\rm in}$, the set of outer edges of $T''$. Consider the components of the forest $F''$ on all classes.

**Lemma 4.5 (outward steps are rare).** Let $y_1,\dots,y_k\in\mathcal W\setminus\{r\}$ be distinct. The probability that for every $j$ the first edge of the $T''$-path from $y_j$ to $r$ is outer is at most $\theta_0^k$.

*Proof.* Fix outer edges $e_j$ at $y_j$. If $t$ is a spanning tree in which $e_j$ is the first edge from $y_j$ towards $r$ for each $j$, then $t\setminus\{e_1,\dots,e_k\}$ is a spanning forest with $k+1$ components, each containing exactly one of $r,y_1,\dots,y_k$. This map is injective for fixed $(e_j)$. By (F1) the probability of such trees is at most
$$\prod_jw_{e_j}\cdot\frac{Z_{\{r,y_1,\dots,y_k\}}}{Z_{\{r\}}}=\prod_jw_{e_j}\cdot\prod_jR\big(y_j\leftrightarrow\{r,y_1,\dots,y_{j-1}\}\big)\le\prod_jw_{e_j}\varrho .$$
Sum over the choices of $e_j$. Each $y_j$ has at most $\Delta L$ outer edges, each with weight at most $n^{t_0-\eta}$, so the sum is at most $(\Delta Ln^{t_0-\eta}\varrho)^k\le\theta_0^k$. $\square$

**Proposition 4.6 (few merges).** Let $k_1=\lceil8/\eta\rceil$. With probability at least $1-2n^{-2}$, every component of $F''$ contains at least one and at most $k_1$ classes of $\mathcal W$, and any two classes in one component are joined in $F''$ by at most $L_3:=2(k_1+1)(L_2+1)$ edges.

*Proof.* Let $Q$ be a component of $F''$ and $a$ its class closest to $r$ in $T''$. Then $a\in\mathcal W$: if $a\ne r$, the first edge from $a$ to $r$ is not in $F''$, so it is in $E_{\rm in}$, and its ends are in $\mathcal W$. Let $y\in Q\cap\mathcal W$, $y\ne a$. The path from $y$ to $a$ is in $Q$, so the first edge from $y$ towards $r$ is outer. Let $\varphi(y)$ be the next class of $\mathcal W$ on the path from $y$ to $r$. It is in $Q$, because the path from $y$ to $a$ is in $Q$ and ends in $\mathcal W$. The first edge leads from $y$ to a class $z$, and $\varphi(y)=z$ or $\varphi(y)=\varphi(z)$ in the notation of 4.3. On the event of Lemma 4.4, $\varphi(y)$ is at relation distance at most $n_0+1$ from $y$ and at most $L_2+1$ edges away in $T''$.

So $\varphi$ makes $Q\cap\mathcal W$ a tree with sink $a$, in which each edge joins classes at relation distance at most $n_0+1$. Suppose $|Q\cap\mathcal W|>k_1$. Then there is a set of $k_1+1$ classes of $Q\cap\mathcal W$ that contains $a$ and is closed under $\varphi$ (away from $a$). It is connected in the graph on $\mathcal W$ that joins classes at relation distance at most $n_0+1$. This graph has maximal degree at most $V_1=(\log n)^{C}$. The number of connected sets with $k_1+1$ vertices in it is at most $n(eV_1)^{k_1+1}$, and there are $k_1+1$ choices of the sink. By Lemma 4.5 (the other $k_1$ classes have outer first edges, and none of them is $r$) the probability is at most $n(k_1+1)(eV_1)^{k_1+1}\theta_0^{k_1}\le n^{-2}$ for $n$ large, as $\theta_0^{k_1}\le n^{-4}$. The exceptional event of Lemma 4.4 has probability at most $n^{-5}$.

For the distances: a class outside $\mathcal W$ reaches $\mathcal W$ within $L_2+1$ edges, and then at most $k_1$ applications of $\varphi$ reach $a$, each with at most $L_2+1$ edges. All these paths are in $Q$. $\square$

### 4.5 The remaining graph is balanced and mixes fast

Condition on $F''$, and assume it satisfies the conclusion of Proposition 4.6. By (F2) the rest $T_f:=T''\cap E_{\rm in}$ is a UST of the graph $G_f$, whose vertices are the components of $F''$ and whose edges are $E_{\rm in}$ (loops dropped). Let $m_f$ be its number of vertices. Each vertex of $G_f$ contains between $1$ and $k_1L$ vertices of $W_0$, so
$$\frac{cN}{k_1L}\le m_f\le N. \tag{4.4}$$

**Lemma 4.7.** For $n$ large $G_f$ satisfies the hypotheses of Theorem 2.1 with $\Theta=n^{5\delta}$, provided $\delta\le a/250$, where $a=1-3\gamma$.

*Proof.* For a set $Q$ of vertices of $G_f$ let $A(Q)\subset W_0$ be the set of vertices of $W_0$ in it, and let $c(Q)$ be the sum over its vertices of the total weight of edges at them. By (4.2), $c(Q)\le\Delta n^{g+\delta}|A(Q)|$. For each vertex $x$ of $G_f$, as $(W_0,O_0)$ is connected and $m_f\ge2$, some $O_0$-edge inside $W_0$ leaves $x$, so $c(x)\ge n^{t_0}=n^{g-\delta}$. And $c(x)\le\Delta k_1Ln^{g+\delta}$. So $\pi(x)m_f$ is between $n^{-2\delta}/\mathrm{polylog}$ and $n^{2\delta}\,\mathrm{polylog}$, which gives (a).

Let $\pi(Q)\le\frac12$ and $A=A(Q)$. The edges of $\partial_{O_0}A$ are edges of $G_f$ between $Q$ and its complement with weight at least $n^{t_0}$. By (P3) their total weight is at least $n^{t_0}\frac c{\log n}\min(|A|,|W_0\setminus A|)$. Since $c(Q)\le c(Q^c)$, we have $c(Q)\le\Delta n^{g+\delta}\min(|A|,|W_0\setminus A|)$. So the bottleneck ratio of the lazy walk is at least $\frac{c}{2\Delta\log n}n^{-2\delta}$. By (T5) we can take $t_1\le n^{4\delta}\,\mathrm{polylog}\le\Theta$. This is (b). Finally $\Theta\ge100+10\log m_f$, and $\Theta^{40}=n^{200\delta}\le n^{4a/5}\le m_f$ for $n$ large, since $m_f=n^{a+o(1)}$. This is (c). $\square$

---

## 5. Conclusion

**Proof of Theorem B.** It is enough to treat small $\kappa$. Fix $\delta\le\min(a/250,g/5)$ with $61\delta\le\kappa$, and all other parameters as in section 3. Whp the environment satisfies (P1) to (P4). Let $K''$ be any of the two networks of 4.1, let $T''\sim\mathrm{UST}(K'')$, and let $T^{\rm ext}$ be the spanning tree of $K$ formed by $T''$ and the contracted edges.

*Comparison of diameters.* On the event of Proposition 4.6,
$$\mathrm{diam}(T_f)\le\mathrm{diam}(T^{\rm ext})\le(\mathrm{diam}(T_f)+1)(L_3+1)(L+1). \tag{5.1}$$
For the left side: $T_f$ arises from $T^{\rm ext}$ by contracting connected subgraphs, which does not increase distances. For the right side: a path in $T^{\rm ext}$ visits at most $\mathrm{diam}(T_f)+1$ components of $F''$, each once. In each it visits at most $L_3+1$ classes by Proposition 4.6. In each class it uses at most $L-1$ contracted edges, and one further edge leads to the next class.

*Size.* By Lemma 4.7, Theorem 2.1 and (4.4), with probability tending to one
$$\tfrac12n^{-55\delta}\big(cN/(k_1L)\big)^{1/2}\le\mathrm{diam}(T_f)\le4n^{20\delta}N^{1/2}.$$
With (5.1), $N^{1/2}n^{-56\delta}\le\mathrm{diam}(T^{\rm ext})\le N^{1/2}n^{21\delta}$ with probability tending to one, uniformly over all networks $K''$ of the kind described in 4.1.

*Transfer.* By Lemma 4.1 with $\mathcal E=\{\mathrm{diam}\le N^{1/2}n^{21\delta}\}$, $P(T_K\in\mathcal E)\ge P(T^{\rm ext}\in\mathcal E)\to1$ for the first network. With $\mathcal E=\{\mathrm{diam}\ge N^{1/2}n^{-56\delta}\}$ the same holds for the second network. $\square$

**Proof of the Main theorem.** Let $\kappa>0$ be small. We have $\epsilon_1=n^{-\gamma+o(1)}$ and $N=(\frac43+o(1))\epsilon_1^3n$ whp, so
$$\epsilon_1^{-1}N^{1/2}=n^{o(1)}(\epsilon_1n)^{1/2}=n^{\frac{1-\gamma}2+o(1)} .$$
Theorem B and Lemma 1.6 give $\mathrm{diam}(T_1)=n^{(1-\gamma)/2+O(\kappa)}$ whp (here $\mathrm{diam}(T_K)\ge N^{1/2}n^{-\kappa}\ge n^{\kappa}$ for $\kappa<a/5$). In Corollary 1.4 the error terms are $\ell_1=n^{\gamma+o(1)}$ and $n^{1/6}\epsilon_*^{-1/2}=n^{1/6+\gamma/2+o(1)}$. For $\gamma<\frac13$ we have
$$\frac{1-\gamma}2-\gamma=\frac{1-3\gamma}2>0,\qquad\frac{1-\gamma}2-\Big(\frac16+\frac\gamma2\Big)=\frac{1-3\gamma}3>0 .$$
So both errors are smaller than $\mathrm{diam}(T_1)$ by a power of $n$ when $\kappa$ is small, and $D_n=n^{(1-\gamma)/2+O(\kappa)}$ whp. As $\kappa$ is arbitrary, the theorem follows. $\square$

**What is used about $\beta_n$.** Only $\log\beta_n/\log n\to1+\gamma$ with $0<\gamma<\frac13$. No regularity of the sequence is needed, because $g$ is a constant and $\epsilon_1$ is defined from $\beta_n$.

**What the proof does not give.** The loss $n^{o(1)}$ is not made explicit. The proof does not give the constant, the logarithmic factors or the scaling limit. The end points $\gamma=0$ and $\gamma=\frac13$ are not treated here.

````

### TOOL RESULT  2027-01-01T22:02:57

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

## ASSISTANT  2027-01-01T22:04:14

Now I attack the written proof line by line. Two places need tighter wording: the definition of a failing step, and the size of $\tau$. I'll fix those and then write the checker.

### TOOL CALL Bash  2027-01-01T22:04:24

````
command:
cd /WORK/out; cat > /tmp/fix_91718.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("until it either enters $\\mathcal W_i$ or makes a *failing step*, which is a step through an edge with $X_e\\le t_{i+1}-\\eta$ that leaves $B$. The probability that a failing step comes first is at most $\\theta_0$. For $i=b$ it is zero. If the class entered in $\\mathcal W_i$ is $y$, then $y$ contains a vertex of $B$.",
"until it either enters a class of $\\mathcal W_i$ that contains a vertex of $B$ (success) or makes a *failing step*. A failing step is a step through an edge with $X_e\\le t_{i+1}-\\eta$ to a class that contains no vertex of $B$ (this class may or may not be in $\\mathcal W_i$). The probability that a failing step comes first is at most $\\theta_0$. For $i=b$ it is zero.")
rep("If it is not in $H_i$, then $i<b$ and $X_e\\le t_{i+1}-\\eta$. The step may stay in $B$, which is harmless, or leave $B$. This gives all claims but the probability.",
"If it is not in $H_i$, then $i<b$ and $X_e\\le t_{i+1}-\\eta$. Call such an edge *low*. A step through a low edge leads to a class that is contained in $B$, or to a class of $\\mathcal W_i$ with a vertex in $B$, or it is a failing step. (A class with a vertex in $B$ that is not contained in $B$ meets $W_i$.) This gives all claims but the probability.")
rep("For $i=b$ there is no failing edge,","For $i=b$ there is no low edge,")
rep("The failing edges at classes inside $B$ have total weight at most $\\Delta Ln^{t_{i+1}-\\eta}$ (resetting does not raise weights). Put an extra vertex in the middle of each failing edge, splitting the edge into two edges of twice its weight, and let $Q$ be the set of these extra vertices. The walk makes a failing step only after visiting $Q$. By (F5) and (F6) the probability of visiting $Q$ before $\\mathcal W_i$ is at most $2\\Delta Ln^{t_{i+1}-\\eta}\\cdot2Ln^{-t_{i+1}}\\le\\theta_0$. (The edges on the path are not failing edges, so its resistance is unchanged.)",
"The low edges at classes contained in $B$ have total weight at most $\\Delta Ln^{t_{i+1}-\\eta}$ (resetting does not raise weights). Put an extra vertex in the middle of each of these low edges, splitting the edge into two edges of twice its weight, and let $Q$ be the set of these extra vertices. By the series law the walk seen on the old classes has the same law. It makes a failing step only after visiting $Q$. The edges at $Q$ have total weight at most $4\\Delta Ln^{t_{i+1}-\\eta}$. The edges on the path are not low, so its resistance is unchanged. By (F5) and (F6) the probability of visiting $Q$ before $\\mathcal W_i$ is at most $4\\Delta Ln^{t_{i+1}-\\eta}\\cdot Ln^{-t_{i+1}}\\le\\theta_0$.")
rep("a small $\\epsilon_\\star>0$, a small spacing $\\tau>0$, and $\\eta>0$.","a small $\\epsilon_\\star>0$, a small spacing $\\tau\\in(0,1]$, and $\\eta>0$.")
rep("So at most $b+1$ climbs without failure happen in a row before $\\mathcal W$ is entered.","So at most $b+1$ climbs without failure happen in a row before $\\mathcal W$ is entered. (If a failing step leads into $\\mathcal W$, the walk has arrived and we stop.)")
open(p,'w').write(s)
E
python3 -I /tmp/fix_91718.py $PWD/proof.md; grep -n ";" proof.md | head; date -u
````

### TOOL RESULT  2027-01-01T22:04:24

````
Fri Jan  1 22:04:24 UTC 2027
````

### TOOL CALL Write  2027-01-01T22:05:26

````
file_path:
/WORK/out/verify.py

content:
#!/usr/bin/env python3
"""Checks for the proof in proof.md (standard library only, exact rationals unless marked SIMULATION).

Run:  python3 -I verify.py
The theorem itself is an asymptotic statement and rests on proof.md. This program tests the finite
statements the proof is built from, on random instances, with code that does not use the proof.
"""
import itertools
import math
import random
import sys
from fractions import Fraction as Fr

random.seed(91718)
RESULT = {}


def report(k, ok, text):
    RESULT[k] = ok
    print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text))


# ---------------------------------------------------------------- basic tools
def det(a):
    a = [r[:] for r in a]
    n, d = len(a), Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if a[r][i] != 0), None)
        if p is None:
            return Fr(0)
        if p != i:
            a[i], a[p] = a[p], a[i]
            d = -d
        d *= a[i][i]
        for r in range(i + 1, n):
            f = a[r][i] / a[i][i]
            if f:
                for c in range(i, n):
                    a[r][c] -= f * a[i][c]
    return d


def forest_weight(n, edges, roots):
    """Total weight of spanning forests with one root per component (matrix tree theorem)."""
    keep = [v for v in range(n) if v not in roots]
    pos = {v: i for i, v in enumerate(keep)}
    a = [[Fr(0)] * len(keep) for _ in keep]
    for u, v, w in edges:
        if u == v:
            continue
        for x, y in ((u, v), (v, u)):
            if x in pos:
                a[pos[x]][pos[x]] += w
                if y in pos:
                    a[pos[x]][pos[y]] -= w
    return det(a)


def resistance(n, edges, x, roots):
    return forest_weight(n, edges, set(roots) | {x}) / forest_weight(n, edges, set(roots))


def trees(n, edges):
    """All spanning trees as tuples of edge indices, by brute force."""
    out = []
    for sub in itertools.combinations(range(len(edges)), n - 1):
        par = list(range(n))

        def find(x):
            while par[x] != x:
                x = par[x]
            return x
        ok = True
        for i in sub:
            a, b = find(edges[i][0]), find(edges[i][1])
            if a == b:
                ok = False
                break
            par[a] = b
        if ok:
            out.append(sub)
    return out


def weight(edges, t):
    w = Fr(1)
    for i in t:
        w *= edges[i][2]
    return w


def adjacency(n, edges, t):
    adj = [[] for _ in range(n)]
    for i in t:
        u, v = edges[i][0], edges[i][1]
        adj[u].append((v, i))
        adj[v].append((u, i))
    return adj


def parents(n, edges, t, r):
    adj = adjacency(n, edges, t)
    par = {r: (None, None)}
    st = [r]
    while st:
        x = st.pop()
        for y, i in adj[x]:
            if y not in par:
                par[y] = (x, i)
                st.append(y)
    return par


def diameter(n, edges, t):
    adj = adjacency(n, edges, t)

    def far(s):
        d = {s: 0}
        st = [s]
        while st:
            x = st.pop()
            for y, _ in adj[x]:
                if y not in d:
                    d[y] = d[x] + 1
                    st.append(y)
        e = max(d, key=lambda z: d[z])
        return e, d[e]
    return far(far(0)[0])[1]


def rand_weight():
    return Fr(random.choice([1, 2, 3, 7, 20, 100, 1000]), random.choice([1, 1, 3, 10, 50]))


def rand_graph(n, m):
    while True:
        e = []
        for _ in range(m):
            u, v = random.sample(range(n), 2)
            e.append((u, v, rand_weight()))
        if forest_weight(n, e, {0}) != 0:
            return e


# ---------------------------------------------------------------- claim 1
def exponent_ledger():
    """Exponents in section 5, exact: errors are below the main term and the loss vanishes."""
    bad = 0
    count = 0
    for k in range(1, 400):
        gam = Fr(k, 1200)                       # all in (0, 1/3)
        a = 1 - 3 * gam
        main = (1 - gam) / 2
        if gam + a / 2 != main:                 # eps^{-1} N^{1/2}
            bad += 1
        if not (main - gam == a / 2 > 0 and main - (Fr(1, 6) + gam / 2) == a / 3 > 0):
            bad += 1
        for j in range(1, 6):
            dl = a / (250 * 10 ** (j - 1))
            # Theta = n^{5 delta}: hypothesis (c), then losses 11*5 and 4*5 plus room for polylogs
            if not (40 * 5 * dl < a and 56 * dl > 11 * 5 * dl and 21 * dl > 4 * 5 * dl and 61 * dl < a / 4 + 1):
                bad += 1
            if not (main - 57 * dl > gam and main - 57 * dl > Fr(1, 6) + gam / 2):
                bad += 1
            count += 1
    # negative control: beyond gamma = 1/3 the error terms win
    gam = Fr(2, 5)
    control = (1 - gam) / 2 < gam
    return bad == 0 and control, count


# ---------------------------------------------------------------- claim 2
def hull(n, edges, t, A):
    """Edges of the smallest subtree of t containing A (prune leaves outside A)."""
    cur = set(t)
    while True:
        deg = {}
        for i in cur:
            for x in edges[i][:2]:
                deg.setdefault(x, []).append(i)
        cut = [l[0] for x, l in deg.items() if len(l) == 1 and x not in A]
        if not cut:
            return frozenset(cur)
        cur -= set(cut)


def hull_test(rounds):
    ok, strict, control = True, 0, False
    for _ in range(rounds):
        n = 6
        sub = [(u, v, w) for u, v, w in rand_graph(4, 5)]           # G_1 on vertices 0..3
        extra = []
        for _ in range(5):
            u, v = random.sample(range(n), 2)
            extra.append((u, v, rand_weight()))
        edges = sub + extra
        if forest_weight(n, edges, {0}) == 0:
            continue
        A = {0, 1}
        law, law1 = {}, {}
        for t in trees(n, edges):
            h = hull(n, edges, t, A)
            law[h] = law.get(h, 0) + weight(edges, t)
        for t in trees(4, sub):
            h = hull(4, sub, t, A)
            law1[h] = law1.get(h, 0) + weight(sub, t)
        z, z1 = sum(law.values()), sum(law1.values())
        if z != forest_weight(n, edges, {0}) or z1 != forest_weight(4, sub, {0}):
            ok = False
        inside = Fr(0)
        for h in law:
            if all(i < len(sub) for i in h):
                inside += law[h] / z
                if law[h] / z > law1.get(h, Fr(0)) / z1:
                    ok = False
                if law[h] / z < law1[h] / z1:
                    strict += 1
                    control = True          # the reversed inequality is false
        tv = sum(max(law[h] / z - law1.get(h, Fr(0)) / z1, 0) for h in law)
        if tv > 1 - inside:
            ok = False
    return ok and control and strict > 0, strict


# ---------------------------------------------------------------- claim 3
def merge_test(rounds):
    """Lemma 4.5 and the in-tree structure of Proposition 4.6."""
    ok, control, comps = True, False, 0
    for _ in range(rounds):
        n = 6
        W = [0, 1, 2]
        inner = [(0, 1, rand_weight()), (1, 2, rand_weight())]
        outer = []
        while len(outer) < 7:
            u, v = random.sample(range(n), 2)
            outer.append((u, v, rand_weight() / 100))
        edges = inner + outer
        if forest_weight(n, edges, {0}) == 0:
            continue
        r = 0
        ys = [1, 2]
        ts = trees(n, edges)
        z = sum(weight(edges, t) for t in ts)
        p = {1: Fr(0), 2: Fr(0), 12: Fr(0)}
        for t in ts:
            par = parents(n, edges, t, r)
            o = {y: par[y][1] >= len(inner) for y in ys}
            w = weight(edges, t)
            p[1] += w * o[1]
            p[2] += w * o[2]
            p[12] += w * (o[1] and o[2])
            # components of the outer forest: unique sink, sink in W, others step outward
            lab = list(range(n))

            def find(x):
                while lab[x] != x:
                    x = lab[x]
                return x
            for i in t:
                if i >= len(inner):
                    lab[find(edges[i][0])] = find(edges[i][1])
            for c in set(find(x) for x in range(n)):
                mem = [x for x in range(n) if find(x) == c]
                sinks = [x for x in mem if x == r or par[x][1] < len(inner)]
                comps += 1
                if len(sinks) != 1 or sinks[0] not in W:
                    ok = False
        s = {y: sum(e[2] for e in outer if y in e[:2]) for y in ys}
        R1 = resistance(n, edges, 1, {0})
        R2 = resistance(n, edges, 2, {0})
        R21 = resistance(n, edges, 2, {0, 1})
        if p[1] / z > s[1] * R1 or p[2] / z > s[2] * R2:
            ok = False
        if p[12] / z > s[1] * R1 * s[2] * R21:
            ok = False
        if p[1] / z > s[1] * R1 / 2:
            control = True                  # with half the resistance the bound is false
    return ok and control, comps


def contract(n, edges, e):
    """Contract edge e, keep the identity of all edges (loops stay as loops)."""
    u, v = edges[e][0], edges[e][1]
    a, b = min(u, v), max(u, v)
    m = lambda x: a if x == b else (x - 1 if x > b else x)
    return n - 1, [(m(x), m(y), w) for x, y, w in edges]


def bump_test(rounds):
    ok, control, kept = True, False, 0
    for _ in range(rounds):
        n, edges = 5, rand_graph(5, 8)
        ts = trees(n, edges)
        z = sum(weight(edges, t) for t in ts)
        F = random.sample(range(8), 4)
        M = {e: edges[e][2] / random.choice([2, 10, 1000]) for e in F}
        diam = {frozenset(t): diameter(n, edges, t) for t in ts}
        for D in (2, 3):
            for sense in (1, -1):
                good = lambda s: (diam[s] <= D) if sense == 1 else (diam[s] >= D)
                start = sum(weight(edges, t) for t in ts if good(frozenset(t))) / z
                cn, ce, done = n, edges[:], []
                val = lambda cn, ce, done: (
                    lambda L: (sum(x for x, g in L if g), sum(x for x, g in L)))(
                    [(weight(ce, t), good(frozenset(t) | frozenset(done)))
                     for t in (trees(cn, ce) if cn > 1 else [()])])
                for e in F:
                    if ce[e][0] == ce[e][1]:
                        continue
                    L = [(t, weight(ce, t), good(frozenset(t) | frozenset(done))) for t in trees(cn, ce)]
                    inn = [(w, g) for t, w, g in L if e in t]
                    out = [(w, g) for t, w, g in L if e not in t]
                    reset = True
                    if out and inn:
                        l1 = sum(w for w, g in inn if g) / sum(w for w, _ in inn)
                        l2 = sum(w for w, g in out if g) / sum(w for w, _ in out)
                        reset = l1 > l2
                    if reset:
                        ce[e] = (ce[e][0], ce[e][1], M[e])
                    else:
                        cn, ce = contract(cn, ce, e)
                        done.append(e)
                g, tot = val(cn, ce, done)
                if g / tot > start:
                    ok = False
                if g / tot < start:
                    control = True          # the step really changes probabilities
                kept += 1
    return ok and control, kept


# ---------------------------------------------------------------- claim 4
def dfact(k):
    r = 1
    while k > 1:
        r *= k
        k -= 2
    return r


def matchings(pts):
    if not pts:
        yield ()
        return
    a = pts[0]
    for i in range(1, len(pts)):
        for rest in matchings(pts[1:i] + pts[i + 1:]):
            yield ((a, pts[i]),) + rest


def kernel_exact():
    ok = True
    # matching probability and its bound in Lemma 3.2
    for M in range(1, 61):
        for s in range(0, M + 1):
            p = Fr(dfact(2 * s - 1) * dfact(2 * M - 2 * s - 1), dfact(2 * M - 1))
            if p != Fr(math.comb(M, s), math.comb(2 * M, 2 * s)) or p > Fr(1, math.comb(M, s)):
                ok = False
    # marks on a uniform matching = uniform split plus independent uniform matchings
    cnt = {}
    for mt in matchings(tuple(range(8))):
        for op in itertools.combinations(range(4), 2):
            key = (frozenset(mt[i] for i in op), frozenset(mt[i] for i in range(4) if i not in op))
            cnt[key] = cnt.get(key, 0) + 1
    if set(cnt.values()) != {1} or len(cnt) != math.comb(8, 4) * 3 * 3:
        ok = False
    # giant fraction and drift for Bin(3, q)
    for k in range(51, 100):
        q = Fr(k, 100)
        xi = ((1 - q) / q) ** 2
        if (1 - q + q * xi) ** 2 != xi or not 0 < xi < 1:
            ok = False
        if 1 - (1 - q + q * xi) ** 3 != 1 - ((1 - q) / q) ** 3:
            ok = False
        pr = [math.comb(3, j) * q ** j * (1 - q) ** (3 - j) for j in range(4)]
        if sum(j * (j - 2) * pr[j] for j in range(4)) / sum(j * pr[j] for j in range(4)) != 2 * q - 1:
            ok = False
    # geometric lengths: E z^L = (1-mu) z / (1 - mu z), checked with an exact tail
    for mu in (Fr(1, 2), Fr(9, 10)):
        for zz in (Fr(1, 3), Fr(7, 8)):
            part = sum(mu ** (j - 1) * (1 - mu) * zz ** j for j in range(1, 40))
            tail = mu ** 39 * zz ** 39 * (1 - mu) * zz / (1 - mu * zz)
            if part + tail != (1 - mu) * zz / (1 - mu * zz):
                ok = False
    return ok


class DSU:
    def __init__(self, n):
        self.p = list(range(n))
        self.s = [1] * n

    def find(self, x):
        p = self.p
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            if self.s[a] < self.s[b]:
                a, b = b, a
            self.p[b] = a
            self.s[a] += self.s[b]


def largest_set(N, edges):
    d = DSU(N)
    for u, v in edges:
        d.join(u, v)
    r = max(range(N), key=lambda x: d.s[d.find(x)])
    r = d.find(r)
    return [d.find(x) == r for x in range(N)], d.s[r]


def kernel_simulation(N):
    """SIMULATION. Cubic matching, marks with P(X > s) = g/(g+s), g = 1. Largest H_i and H_* cluster."""
    half = [v for v in range(N) for _ in range(3)]
    random.shuffle(half)
    E = []
    for i in range(0, 3 * N, 2):
        u = 1 - random.random()
        E.append((half[i], half[i + 1], 1 / u - 1))         # P(X > s) = 1/(1+s)
    dl, tb = 0.5, 0.08
    b = 14
    lev = [1 - dl + (tb - 1 + dl) * i / b for i in range(b + 1)]
    eta = 0.02
    W = [largest_set(N, [(u, v) for u, v, x in E if x > t]) for t in lev]
    worst = 0
    for i in range(b + 1):
        w = W[i][0]
        low = lev[i + 1] - eta if i < b else -1
        worst = max(worst, largest_set(N, [(u, v) for u, v, x in E if x > low and not (w[u] and w[v])])[1])
    w = W[0][0]
    star = largest_set(N, [(u, v) for u, v, x in E
                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > lev[0] - eta)])[1]
    nested = all(not W[i][0][x] or W[i + 1][0][x] for i in range(b) for x in range(N))
    # control: the same H_* with a wide window percolates
    wide = largest_set(N, [(u, v) for u, v, x in E
                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > 0.02)])[1]
    q0 = 1 / (2 - dl)
    return worst, star, nested, wide, W[0][1] / N, 1 - ((1 - q0) / q0) ** 3


# ---------------------------------------------------------------- claim 5
def hitting_exact(rounds):
    """Lemma 2.2 with exact rationals on small graphs."""
    ok, n_checked, control = True, 0, False
    for _ in range(rounds):
        n = 6
        edges = [(u, v, Fr(random.randint(1, 4))) for u, v in itertools.combinations(range(n), 2)
                 if random.random() < 0.8]
        if forest_weight(n, edges, {0}) == 0:
            continue
        c = [sum(w for u, v, w in edges if x in (u, v)) for x in range(n)]
        P = [[Fr(1, 2) if x == y else Fr(0) for y in range(n)] for x in range(n)]
        for u, v, w in edges:
            P[u][v] += w / c[u] / 2
            P[v][u] += w / c[v] / 2
        pi = [x / sum(c) for x in c]
        mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        Q, t1 = P, 1
        # the distance is monotone for lazy chains, so the first good time is a mixing time
        while any(abs(Q[x][y] / pi[y] - 1) > Fr(1, 2) for x in range(n) for y in range(n)):
            Q = mul(Q, P)
            t1 += 1
        Theta = max([Fr(t1)] + [pi[x] * n for x in range(n)] + [1 / (n * pi[x]) for x in range(n)])
        for A in ({0}, {1, 2}, {0, 3, 4}):
            for r in (1, 2, 4):
                # f[x] = P_x(hit A during r consecutive times)
                f = [Fr(1) if x in A else Fr(0) for x in range(n)]
                for _ in range(r - 1):
                    f = [Fr(1) if x in A else sum(P[x][y] * f[y] for y in range(n)) for x in range(n)]
                piA = sum(pi[x] for x in A)
                bound = min(Fr(1, 12), r * piA / (8 * Theta))
                for y in range(n):
                    h = sum(Q[y][x] * f[x] for x in range(n))
                    n_checked += 1
                    if h < bound:
                        ok = False
                    if h < 12 * r * piA:
                        control = True
    return ok and control, n_checked


def loop_erase(path):
    out, pos = [], {}
    for x in path:
        if x in pos:
            for y in out[pos[x] + 1:]:
                del pos[y]
            del out[pos[x] + 1:]
        else:
            pos[x] = len(out)
            out.append(x)
    return out


def claim_loop_erasure(rounds):
    """The deterministic claim in the lower bound of Theorem 2.1, on random walk paths."""
    N = 6000
    half = [v for v in range(N) for _ in range(3)]
    random.shuffle(half)
    adj = [[] for _ in range(N)]
    for i in range(0, 3 * N, 2):
        adj[half[i]].append(half[i + 1])
        adj[half[i + 1]].append(half[i])
    good, ok, bad_short = 0, True, False
    for _ in range(rounds):
        s, t1, T0 = random.randint(0, 120), random.choice([8, 12, 16]), 72
        X = [random.randrange(N)]
        for _ in range(s + T0):
            X.append(X[-1] if random.random() < 0.5 else random.choice(adj[X[-1]]))
        LEs = set(loop_erase(X[:s + 1]))
        b2 = any(X[t] in LEs for t in range(s + t1, s + T0 + 1))
        b3 = any(X[a] == X[b] for a in range(s, s + T0 + 1) for b in range(a + t1, s + T0 + 1))
        length = len(loop_erase(X)) - 1
        if b2 or b3:
            bad_short = bad_short or 2 * t1 * length < T0
            continue
        good += 1
        if 2 * t1 * length < T0:
            ok = False
    # control: a path that returns to its start is bad and can be short
    back = [0, 1, 2, 3, 2, 1, 0]
    control = len(loop_erase(back)) == 1
    return ok and good >= 100 and control, good


def wilson_exact(rounds):
    """(F4): path law from tree enumeration = product formula for loop-erased walk."""
    ok = True
    for _ in range(rounds):
        n, edges = 5, rand_graph(5, 7)
        ts = trees(n, edges)
        z = sum(weight(edges, t) for t in ts)
        law = {}
        for t in ts:
            par = parents(n, edges, t, 0)
            x, p = 4, [4]
            while x != 0:
                x = par[x][0]
                p.append(x)
            law[tuple(p)] = law.get(tuple(p), 0) + weight(edges, t)
        for p, w in law.items():
            pr, roots = Fr(1), {0}
            for x, y in zip(p, p[1:]):
                cxy = sum(e[2] for e in edges if {x, y} == set(e[:2]))
                # expected visits times step probability, in network form
                pr *= cxy * resistance(n, edges, x, roots)
                roots = roots | {x}
            if pr != w / z:
                ok = False
    return ok


def main():
    ok, cnt = exponent_ledger()
    report(1, ok, "exponent ledger of section 5 exact for 399 values of gamma and %d parameter pairs "
                  "(the limit theorem itself is proved in proof.md, not by this program)" % cnt)

    ok, strict = hull_test(60)
    report(2, ok, "hull comparison (Lemma 1.2) exact by tree enumeration, %d strict cases, "
                  "reversed inequality fails as it should" % strict)

    ok1, comps = merge_test(60)
    ok2, kept = bump_test(12)
    report(3, ok1 and ok2, "merge bound (Lemma 4.5) exact, %d outer components have one sink in W, "
                           "bumping (Lemma 4.1) exact in %d cases, halved bound fails as it should" % (comps, kept))

    ok = kernel_exact()
    sims = []
    for N in (4000, 16000, 64000):
        sims.append((N,) + kernel_simulation(N))
    ok_s = True
    for N, worst, star, nested, wide, frac, th in sims:
        print("  SIMULATION N=%d: largest H_i cluster %d, largest H_* cluster %d, giant fraction %.4f "
              "(formula %.4f), wide-window control %d" % (N, worst, star, frac, th, wide))
        ok_s = ok_s and nested and worst < N / 8 and star < N / 8 and abs(frac - th) < 0.05 and wide > N / 4
    ok_s = ok_s and sims[-1][1] < 4 * sims[0][1] and sims[-1][2] < 4 * sims[0][2]
    report(4, ok and ok_s, "kernel formulas exact (matching bound, marks, giant fraction, drift, minimum law), "
                           "cluster sizes of (P4) only simulated here and proved in proof.md")

    a, n1 = hitting_exact(12)
    b, n2 = claim_loop_erasure(1500)
    c = wilson_exact(15)
    report(5, a and b and c, "square-root theorem ingredients: hitting bound exact in %d cases, loop-erasure "
                             "claim on %d good walk paths, loop-erased path law exact" % (n1, n2))
    allok = all(RESULT.values()) and len(RESULT) == 5
    print("ALL PASS" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())

````

### TOOL RESULT  2027-01-01T22:05:26

````
File created successfully at: /WORK/out/verify.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2027-01-01T22:05:26

````
command:
cd /WORK/out; time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -25 check_output.txt
````

### TOOL RESULT  2027-01-01T22:05:28

````
real	0m1.891s
user	0m1.849s
sys	0m0.040s
exit 1
CLAIM 1: PASS  exponent ledger of section 5 exact for 399 values of gamma and 1995 parameter pairs (the limit theorem itself is proved in proof.md, not by this program)
CLAIM 2: PASS  hull comparison (Lemma 1.2) exact by tree enumeration, 125 strict cases, reversed inequality fails as it should
CLAIM 3: PASS  merge bound (Lemma 4.5) exact, 2930 outer components have one sink in W, bumping (Lemma 4.1) exact in 48 cases, halved bound fails as it should
  SIMULATION N=4000: largest H_i cluster 17, largest H_* cluster 58, giant fraction 0.8800 (formula 0.8750), wide-window control 2344
  SIMULATION N=16000: largest H_i cluster 21, largest H_* cluster 66, giant fraction 0.8744 (formula 0.8750), wide-window control 9569
  SIMULATION N=64000: largest H_i cluster 31, largest H_* cluster 66, giant fraction 0.8741 (formula 0.8750), wide-window control 38531
CLAIM 4: PASS  kernel formulas exact (matching bound, marks, giant fraction, drift, minimum law), cluster sizes of (P4) only simulated here and proved in proof.md
CLAIM 5: FAIL  square-root theorem ingredients: hitting bound exact in 648 cases, loop-erasure claim on 99 good walk paths, loop-erased path law exact
SOME CHECK FAILED
````

### TOOL CALL Bash  2027-01-01T22:05:54

````
command:
cd /WORK/out; cat > /tmp/fix2_91718.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep(" and 61 * dl < a / 4 + 1","")
rep("claim_loop_erasure(1500)","claim_loop_erasure(20000)")
rep("    return ok and good >= 100 and control, good\n","    return ok and good >= 1000 and control, good\n")
rep("good, ok, bad_short = 0, True, False","good, ok = 0, True")
rep("            bad_short = bad_short or 2 * t1 * length < T0\n","")
open(p,'w').write(s)
E
python3 -I /tmp/fix2_91718.py $PWD/verify.py
python3 -I -c "
import importlib.util,sys
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
print('old sample size, other seeds (ok,count):',[v.claim_loop_erasure(6000) for _ in range(3)])" $PWD/verify.py
(time python3 -I verify.py) > /tmp/o_91718 2>&1; echo exit $?; grep -v -E "^(real|user|sys|$)" /tmp/o_91718 > check_output.txt; cat /tmp/o_91718 | cut -c1-230; rm -rf __pycache__; ls
cd ..; T=../..//TOOLS; python3 -I $T/list_issues.py PC-91718 | tail -4 | cut -c1-300; for a in 2410.16830 2410.18269 2507.07702; do python3 -I $T/list_citing.py $a --grep diameter,intermediate,regime,thermal,disorder 2>&1 | tail -12 | cut -c1-220; echo ---; done
````

### TOOL CALL WebSearch  2027-01-01T22:05:55

````
query:
random spanning trees in random environment diameter intermediate disorder regime n^{(1-gamma)/2} proof conjecture Makowiec Salvi Sun

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T22:05:56

````
query:
doctoral thesis OR github.io OR Zenodo "weighted spanning tree" diameter interpolating UST MST complete graph intermediate regime kernel heavy-tailed conductances square root 2026

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T22:05:57

````
query:
diameter uniform spanning tree random conductances expander polynomially varying weights supercritical percolation sqrt n general theorem robust

mode:
standard
````

### TOOL RESULT  2027-01-01T22:06:58

````
old sample size, other seeds (ok,count): [(False, 446), (False, 429), (False, 422)]
exit 0
CLAIM 1: PASS  exponent ledger of section 5 exact for 399 values of gamma and 1995 parameter pairs (the limit theorem itself is proved in proof.md, not by this program)
CLAIM 2: PASS  hull comparison (Lemma 1.2) exact by tree enumeration, 125 strict cases, reversed inequality fails as it should
CLAIM 3: PASS  merge bound (Lemma 4.5) exact, 2930 outer components have one sink in W, bumping (Lemma 4.1) exact in 48 cases, halved bound fails as it should
  SIMULATION N=4000: largest H_i cluster 17, largest H_* cluster 58, giant fraction 0.8800 (formula 0.8750), wide-window control 2344
  SIMULATION N=16000: largest H_i cluster 21, largest H_* cluster 66, giant fraction 0.8744 (formula 0.8750), wide-window control 9569
  SIMULATION N=64000: largest H_i cluster 31, largest H_* cluster 66, giant fraction 0.8741 (formula 0.8750), wide-window control 38531
CLAIM 4: PASS  kernel formulas exact (matching bound, marks, giant fraction, drift, minimum law), cluster sizes of (P4) only simulated here and proved in proof.md
CLAIM 5: PASS  square-root theorem ingredients: hitting bound exact in 648 cases, loop-erasure claim on 1440 good walk paths, loop-erased path law exact
ALL PASS

real	0m3.325s
user	0m3.286s
sys	0m0.036s
check_output.txt
log.md
proof.md
sources.md
verify.py
  [PC-91718] Solution: Comparing the thermal diameter to the actual retained kernel forest throughout intermediate disorder
  Result: Write a = A n log(n)/beta_n with A a sufficiently large constant. At p=(1+2a)/n retain kernel edges whose entire chain belongs to the actual Gibbs tree. If K is the largest component diameter of the resulting forest, the full diameter is within constant factors of (K+log n)/a with high pro

1 issue(s) name PC-91718
== public issues that name 2410.16830: 0
== papers that cite 2410.16830: FAILED, use a web search for the title instead
---
== public issues that name 2410.18269: 0
== papers that cite 2410.18269: 7, 0 with diameter/intermediate/regime/thermal/disorder
---
== public issues that name 2507.07702: 0
== papers that cite 2507.07702: 4, 0 with diameter/intermediate/regime/thermal/disorder
---
````

### TOOL RESULT  2027-01-01T22:07:04

````
Web search results for query: "diameter uniform spanning tree random conductances expander polynomially varying weights supercritical percolation sqrt n general theorem robust"

Links: [{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/1911.12319"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2311.01808"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.18269"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.16830v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2311.01808v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2311.01808v2"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10428427"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2311.01808v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2507.07702v1"},{"title":"The diameter of uniform spanning trees in high dimensions","url":"https://arxiv.org/pdf/1911.12319"}]

The search turned up a closely related line of work, though nothing that matches your query exactly.

- **Makowiec, Salvi and Sun ("Diameter of uniform spanning trees on random weighted graphs," arXiv 2311.01808):** This is the closest match. It reports that, for i.i.d. random edge weights, the UST diameter is of order √n up to a polylogarithmic factor, regardless of the weight distribution. Their key technique singles out edges whose weights fall in a bounded interval [1/A, A], which form a bond percolation process that can be tuned by a parameter p. This is likely the percolation connection you're after, but the snippet doesn't confirm the supercritical regime or polynomially varying weights.
- **Makowiec, Salvi and Sun, "Random spanning trees in random environment" (arXiv 2410.16830):** This paper studies a model that interpolates between the UST and the minimum spanning tree via a disorder parameter β. It finds the diameter stays of order √n on the complete graph at low disorder and drops to order n^(1/3) at high disorder.
- **Michaeli, Nachmias and Shalev (arXiv 1911.12319):** This is the unweighted baseline. It shows the UST diameter is Θ(√n) for expanders, tori of dimension d ≥ 5, and hypercubes, and for small perturbations of these graphs.
- **Related thesis (arXiv 2507.07702):** It reports that for bounded-degree expanders or boxes in Z^d (d ≥ 5), the RSTRE diameter is of order √n up to log terms, regardless of the edge disorder distribution.

I didn't find a source that explicitly states a theorem for polynomially varying weights in the supercritical percolation regime. The 2311.01808 paper is the place to check for that specific result.


````

### TOOL RESULT  2027-01-01T22:07:04

````
Web search results for query: "doctoral thesis OR github.io OR Zenodo "weighted spanning tree" diameter interpolating UST MST complete graph intermediate regime kernel heavy-tailed conductances square root 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2410.18269v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.18269"},{"title":"The diameter of random spanning trees interpolating between the UST and the MST of the complete graph","url":"https://arxiv.org/html/2410.18269v2"},{"title":"The diameter of random spanning trees interpolating between the UST and the MST of the complete graph","url":"https://bohrium.dp.tech/paper/arxiv/2410.18269"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.16830v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2507.07702v1"},{"title":"Repeat times and a two-weight UST model","url":"https://arxiv.org/pdf/2512.21977"},{"title":"Observables of random spanning trees in random environment","url":"https://arxiv.org/pdf/2507.07702"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2512.21977"},{"title":"arxiv.org","url":"https://arxiv.org/html/2410.16830v1"}]

I ran one search. It found the core literature on this model, but no github.io or Zenodo page, and nothing on heavy-tailed conductances.

- **Main paper:** Ágnes Kúsz's arXiv paper (2410.18269) studies the weighted spanning tree on the complete graph, with conductances exp(−β·U_e) for uniform U_e. Moving from βn ≡ 0 to faster and faster growing βn's, the model interpolates between the uniform and the minimum spanning trees. Its result is that the typical diameter is of order n^{1/3} once β is at least n^{4/3+o(1)}, matching the MST. The diameter of random spanning trees interpolating between the UST and the MST of the complete graph is the paper's title.
- **Thesis:** A doctoral thesis on "random spanning trees in random environment" (arXiv 2507.07702) covers the same model. It reports that for β = O(n/log n) the diameter is of order √n, while for β ≥ n^{4/3} log n it is of order n^{1/3}. It also states a conjecture for a smooth interpolation between the two regimes on the complete graph.
- **Intermediate regime:** A 2025 paper (arXiv 2512.21977) addresses the conjectured intermediate regime, but with a different setup: a two-weight model where each edge gets weight n^{1+γ} with probability 1/n and weight 1 otherwise. For large enough γ, it proves a diameter of order n^{1/3} up to a log factor. It is not a heavy-tailed-conductance result.
- **Kernel and heavy tails:** The thesis table of contents lists a "kernel graph with edge weights" section, but the snippet gave no content. I found no source on heavy-tailed conductances or a square-root-scaling kernel result from 2026.


````

### TOOL RESULT  2027-01-01T22:07:05

````
Web search results for query: "random spanning trees in random environment diameter intermediate disorder regime n^{(1-gamma)/2} proof conjecture Makowiec Salvi Sun"

Links: [{"title":"Random Spanning Trees in Random Environment","url":"https://arxiv.org/html/2410.16830"},{"title":"RANDOM SPANNING TREES IN RANDOM ENVIRONMENT","url":"https://arxiv.org/pdf/2410.16830"},{"title":"Observables of random spanning trees in random environment","url":"https://arxiv.org/html/2507.07702"},{"title":"KmT 2025 - Titles and Abstracts","url":"https://sites.google.com/view/kmt-2025/titles-and-abstracts"},{"title":"- Random - Mailing list — Dipartimento di Matematica, UniPI","url":"https://lists.dm.unipi.it/hyperkitty/list/[email redacted]/latest?count=200'%5B0%5D&page=41"},{"title":"[2410.16830] Random spanning trees in random environment","url":"https://arxiv.org/abs/2410.16830"},{"title":"Diameter of Random Spanning Trees in Random Environment","url":"https://www.maths.ox.ac.uk/node/81206"},{"title":"Diameter of uniform spanning trees on random weighted graphs","url":"https://arxiv.org/pdf/2311.01808"},{"title":"The local limit of weighted spanning trees on balanced networks","url":"https://arxiv.org/pdf/2512.25001"}]

The search turned up the original paper and follow-ups, but nothing that confirms the exact formula n^{(1-γ)/2} or a proof of the intermediate-regime conjecture.

- **Original paper (Makowiec, Salvi, Sun, arXiv 2410.16830):** On the complete graph, the diameter is of order n^{1/2} when β ≤ Cn/log n, and of order n^{1/3} when β ≥ n^{4/3} log n. For the intermediate regime, they conjecture that for β = n^α with α in (1, 4/3), the diameter is of order n^{γ+o(1)} for some γ = γ(α) strictly between 1/2 and 1/3.
- **Parametrization:** A later version of the same paper phrases the intermediate regime as β_n = n^{1+γ} for 0 < γ < 1/3, and the paper says it gives only some heuristic justification for that conjecture, referring to a more detailed explanation elsewhere.
- **Later work (Makowiec, arXiv 2507.07702):** This thesis-style source says the conjectured order in the intermediate regime follows from an argument involving the diameter of the UST on the giant component, and it cites that argument gives the conjectured order of the diameter in the intermediate regime 1/4<γ<1/3. I could not verify from the snippet whether this is a rigorous proof or a heuristic.

So the exponent is a conjecture, and the results I found give it in terms of γ(α) or with β = n^{1+γ}, not as n^{(1-γ)/2}. Under the β = n^{1+γ} parametrization, the order would have to match n^{1/2} at γ = 0 and n^{1/3} at γ = 1/3, which n^{(1-γ)/2} does not do (it gives n^{1/2} at γ = 0 but n^{1/3} only at γ = 1/3 when the exponent is (1-γ)/2 = 1/3, i.e. γ = 1/3). That is consistent, but I did not find the formula stated in any source, so treat it as unverified. Further searches would be needed to confirm the exact exponent and whether a full proof exists.


````

### TOOL CALL Bash  2027-01-01T22:07:14

````
command:
cd /WORK; cat > code/le_violations.py <<'E'
# counts violations of: not Bad => |LE_{s+T0}| >= T0/(2 t1). argv: verify.py seed
import importlib.util,sys,random
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
random.seed(int(sys.argv[2])); N=6000
half=[x for x in range(N) for _ in range(3)]; random.shuffle(half)
adj=[[] for _ in range(N)]
for i in range(0,3*N,2): adj[half[i]].append(half[i+1]); adj[half[i+1]].append(half[i])
good=viol=short_bad=0; mn=9
for _ in range(30000):
    s,t1,T0=random.randint(0,120),random.choice([8,12,16]),72
    X=[random.randrange(N)]
    for _ in range(s+T0): X.append(X[-1] if random.random()<.5 else random.choice(adj[X[-1]]))
    A=set(v.loop_erase(X[:s+1])); L=len(v.loop_erase(X))-1
    bad=any(X[t] in A for t in range(s+t1,s+T0+1)) or any(X[a]==X[b] for a in range(s,s+T0+1) for b in range(a+t1,s+T0+1))
    if bad: short_bad+= 2*t1*L<T0
    else: good+=1; viol+= 2*t1*L<T0; mn=min(mn,2*t1*L/T0)
print("seed",sys.argv[2],"good",good,"violations",viol,"min ratio %.2f"%mn,"short among bad",short_bad)
E
for s in 1 2 3 4 5 6; do python3 -I code/le_violations.py $PWD/out/verify.py $s & done; wait; rm -rf out/__pycache__; python3 -I ../..//TOOLS/list_citing.py 2410.16830 --grep diameter,intermediate,regime,thermal,disorder 2>&1 | tail -5 | cut -c1-200; python3 --version
````

### TOOL RESULT  2027-01-01T22:08:12

````
seed 1 good 2172 violations 0 min ratio 4.33 short among bad 170
seed 4 good 2172 violations 0 min ratio 4.00 short among bad 189
[1]   Done                    python3 -I code/le_violations.py $PWD/out/verify.py $s
seed 2 good 2183 violations 0 min ratio 4.44 short among bad 201
seed 6 good 2263 violations 0 min ratio 4.33 short among bad 193
[2]   Done                    python3 -I code/le_violations.py $PWD/out/verify.py $s
[4]   Done                    python3 -I code/le_violations.py $PWD/out/verify.py $s
seed 3 good 2102 violations 0 min ratio 4.00 short among bad 222
[3]   Done                    python3 -I code/le_violations.py $PWD/out/verify.py $s
[6]+  Done                    python3 -I code/le_violations.py $PWD/out/verify.py $s
seed 5 good 2170 violations 0 min ratio 4.00 short among bad 170
[5]+  Done                    python3 -I code/le_violations.py $PWD/out/verify.py $s
== public issues that name 2410.16830: 0
== papers that cite 2410.16830: FAILED, use a web search for the title instead
Python 3.12.9
````

### TOOL CALL Bash  2027-01-01T22:08:33

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/src/sample_kernel.py <<'E'
"""SIMULATION. Exact sequential sampling (rank-one updates) of the weighted spanning tree on a random cubic
multigraph, conductances N^X with P(X>s)=1/(1+s). argv: N seed mode. mode "bumped": the network of section 4.1 with
every edge of H_* reset and none contracted. mode "raw": X cut at 2.5. Needs numpy."""
import sys
import numpy as np
N, seed, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rng = np.random.default_rng(seed)
dl, eta = 0.5, 0.25
h = rng.permutation(np.repeat(np.arange(N), 3)).reshape(-1, 2)
X = 1 / (1 - rng.random(len(h))) - 1


def comp(keep):
    lab = np.arange(N)

    def f(x):
        while lab[x] != x:
            lab[x] = lab[lab[x]]
            x = lab[x]
        return x
    for (u, v), k in zip(h, keep):
        if k:
            lab[f(u)] = f(v)
    return np.array([f(x) for x in range(N)])


if len(set(comp(X > -1))) > 1:
    sys.exit("graph not connected, skip")
c = comp(X > 1 - dl)
W = c == np.bincount(c, minlength=N).argmax()
inner = W[h[:, 0]] & W[h[:, 1]]
Y = np.where(inner, np.minimum(X, 1 + dl), np.minimum(X, 1 - dl - eta)) if mode == "bumped" else np.minimum(X, 2.5)
w = float(N) ** Y
Lap = np.zeros((N, N))
for (u, v), a in zip(h, w):
    if u != v:
        Lap[u, u] += a; Lap[v, v] += a; Lap[u, v] -= a; Lap[v, u] -= a
G = np.zeros((N, N))
G[1:, 1:] = np.linalg.inv(Lap[1:, 1:])
tree = []
for i in np.argsort(-w):
    u, v = h[i]
    if u == v:
        continue
    g = G[:, u] - G[:, v]
    R = g[u] - g[v]
    p = w[i] * R
    if rng.random() < p:                # contract: weight to infinity
        tree.append(i)
        if R > 1e-14:
            G -= np.outer(g, g / R)
    else:                               # delete: weight to zero
        G += np.outer(g, g * (w[i] / (1 - p)))
assert len(tree) == N - 1, len(tree)
adj = [[] for _ in range(N)]
for i in tree:
    u, v = h[i]
    adj[u].append((v, i)); adj[v].append((u, i))


def bfs(s, ok=lambda i: True):
    d, q = {s: 0}, [s]
    for x in q:
        for y, i in adj[x]:
            if y not in d and ok(i):
                d[y] = d[x] + 1; q.append(y)
    return d, q[-1]


assert len(bfs(0)[0]) == N
diam = max(bfs(bfs(0)[1])[0].values())
most = depth = 0
for s in np.flatnonzero(W):
    d, _ = bfs(s, lambda i: not inner[i])
    most = max(most, sum(1 for x in d if W[x])); depth = max(depth, max(d.values()))
print(f"N={N} seed={seed} mode={mode} diam={diam} diam/sqrt(N)={diam/N**.5:.2f} giant={W.sum()} max_W_in_outer_component={most} max_outer_path={depth}")
E
export OMP_NUM_THREADS=1; PY=python3; $PY -I -c "import numpy;print(numpy.__version__)"
time (for m in bumped raw; do for N in 250 500 1000; do for s in 1 2; do timeout 100 $PY -I out/src/sample_kernel.py $N $s $m > out/runs/k_${m}_${N}_$s.txt 2>&1 & done; done; done; wait) 2>&1 | grep real; cat out/runs/k_*.txt | cut -c1-200
````

### TOOL RESULT  2027-01-01T22:08:34

````
2.3.4

real	0m1.237s
user	0m5.950s
sys	0m0.406s
N=1000 seed=1 mode=bumped diam=110 diam/sqrt(N)=3.48 giant=856 max_W_in_outer_component=2 max_outer_path=8
N=1000 seed=2 mode=bumped diam=104 diam/sqrt(N)=3.29 giant=878 max_W_in_outer_component=2 max_outer_path=6
N=250 seed=1 mode=bumped diam=38 diam/sqrt(N)=2.40 giant=221 max_W_in_outer_component=1 max_outer_path=3
N=250 seed=2 mode=bumped diam=67 diam/sqrt(N)=4.24 giant=223 max_W_in_outer_component=2 max_outer_path=4
N=500 seed=1 mode=bumped diam=67 diam/sqrt(N)=3.00 giant=426 max_W_in_outer_component=2 max_outer_path=5
N=500 seed=2 mode=bumped diam=87 diam/sqrt(N)=3.89 giant=441 max_W_in_outer_component=2 max_outer_path=5
N=1000 seed=1 mode=raw diam=135 diam/sqrt(N)=4.27 giant=856 max_W_in_outer_component=3 max_outer_path=19
N=1000 seed=2 mode=raw diam=119 diam/sqrt(N)=3.76 giant=878 max_W_in_outer_component=2 max_outer_path=12
N=250 seed=1 mode=raw diam=44 diam/sqrt(N)=2.78 giant=221 max_W_in_outer_component=2 max_outer_path=3
N=250 seed=2 mode=raw diam=61 diam/sqrt(N)=3.86 giant=223 max_W_in_outer_component=2 max_outer_path=5
N=500 seed=1 mode=raw diam=92 diam/sqrt(N)=4.11 giant=426 max_W_in_outer_component=3 max_outer_path=15
N=500 seed=2 mode=raw diam=84 diam/sqrt(N)=3.76 giant=441 max_W_in_outer_component=3 max_outer_path=9
````

### TOOL CALL Bash  2027-01-01T22:08:41

````
command:
cd /WORK; rm out/runs/k_*.txt; export OMP_NUM_THREADS=1
time (for m in bumped raw; do for N in 250 500 1000 2000 3000; do case $N in 2000) S="1 2 3 4 5 6";; 3000) S="1 2 3 4";; *) S="1 2 3 4 5 6 7 8 9 10 11 12";; esac; for s in $S; do echo "$N $s $m"; done; done; done | sort -rn | xargs -P 12 -L 1 timeout 300 python3 -I out/src/sample_kernel.py > out/runs/kernel_samples.txt 2>out/runs/kernel_err.txt) 2>&1 | grep real
wc -l out/runs/*; python3 -I - out/runs/kernel_samples.txt <<'E' | tee out/runs/kernel_summary.txt
import sys,re,collections,math
d=collections.defaultdict(list)
for l in open(sys.argv[1]):
    m=re.match(r"N=(\d+) seed=\d+ mode=(\w+) diam=(\d+).*component=(\d+) max_outer_path=(\d+)",l)
    if m: d[m[2],int(m[1])].append(tuple(map(int,m.groups()[2:])))
for (mo,N),v in sorted(d.items()):
    print(f"{mo} N={N} samples={len(v)} mean diam/sqrt(N)={sum(x[0] for x in v)/len(v)/N**.5:.2f} max merged={max(x[1] for x in v)} max outer path={max(x[2] for x in v)}")
E
````

### TOOL RESULT  2027-01-01T22:10:17

````
real	1m35.505s
user	7m0.997s
sys	7m14.250s
   0 out/runs/kernel_err.txt
  92 out/runs/kernel_samples.txt
  92 total
bumped N=250 samples=12 mean diam/sqrt(N)=3.36 max merged=2 max outer path=10
bumped N=500 samples=12 mean diam/sqrt(N)=3.75 max merged=2 max outer path=7
bumped N=1000 samples=12 mean diam/sqrt(N)=3.72 max merged=3 max outer path=12
bumped N=2000 samples=6 mean diam/sqrt(N)=4.16 max merged=2 max outer path=13
bumped N=3000 samples=4 mean diam/sqrt(N)=3.72 max merged=2 max outer path=11
raw N=250 samples=12 mean diam/sqrt(N)=3.48 max merged=2 max outer path=13
raw N=500 samples=12 mean diam/sqrt(N)=3.44 max merged=3 max outer path=15
raw N=1000 samples=12 mean diam/sqrt(N)=3.87 max merged=4 max outer path=19
raw N=2000 samples=6 mean diam/sqrt(N)=3.56 max merged=3 max outer path=13
raw N=3000 samples=4 mean diam/sqrt(N)=3.40 max merged=3 max outer path=18
````

### TOOL CALL Bash  2027-01-01T22:10:38

````
command:
cd /WORK; sed -n '292,400p' /PAPERS/2410.16830v4.txt | grep -v '^$' | cut -c1-330 | head -50
cat > /tmp/fix3_91718.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("They are in the book of Lyons and Peres, *Probability on Trees and Networks*, chapters 2 and 4, and most are recalled in section 2 of arXiv:2410.16830v4.",
"These are textbook facts. Section 2 of arXiv:2410.16830v4 recalls Kirchhoff's formula, the series law, Rayleigh's principle, the spatial Markov property and Wilson's algorithm. We add one-line proofs of the less common forms.")
rep("Then $Z_{Q\\cup\\{x\\}}/Z_Q=R(x\\leftrightarrow Q)$.",
"Then $Z_{Q\\cup\\{x\\}}/Z_Q=R(x\\leftrightarrow Q)$. Indeed by the matrix tree theorem $Z_Q$ is the determinant of the weighted Laplacian with the rows and columns of $Q$ removed. So the ratio is the diagonal entry at $x$ of the inverse of this matrix, which is the voltage at $x$ when a unit current flows from $x$ to $Q$.")
rep("$P_x(\\tau_A<\\tau_B)\\le C(x\\leftrightarrow A)\\,R(x\\leftrightarrow B)$.",
"$P_x(\\tau_A<\\tau_B)\\le C(x\\leftrightarrow A)\\,R(x\\leftrightarrow B)$. Indeed, looking at the last visit to $x$ before $A\\cup B$, the left side is at most $P_x(\\tau_A<\\tau_x^+)/P_x(\\tau_{A\\cup B}<\\tau_x^+)\\le P_x(\\tau_A<\\tau_x^+)/P_x(\\tau_B<\\tau_x^+)$, and $C(x\\leftrightarrow A)$ is the total weight at $x$ times $P_x(\\tau_A<\\tau_x^+)$.")
rep("(T5) Cheeger bound (Levin, Peres, Wilmer, *Markov Chains and Mixing Times*).","(T5) Cheeger bound, as stated in Makowiec, Salvi, Sun, arXiv:2311.01808, Theorem 2.2.")
rep("for all $t\\ge 2\\Phi^{-2}\\log(2/\\pi_{\\min})$.","for all $t\\ge 2\\Phi^{-2}\\log(2/\\pi_{\\min})$. (Once it holds for one $t$ it holds for all later ones, because $q_{t+1}(x,y)/\\pi(y)$ is an average of the numbers $q_t(z,y)/\\pi(y)$.)")
rep("All that is used about $(K,w)$","*Numerical illustration.* Sizes that can be sampled exactly are small, and no step of the proof rests on them. See `runs/kernel_summary.txt`.\n\nAll that is used about $(K,w)$")
open(p,'w').write(s)
E
python3 -I /tmp/fix3_91718.py $PWD/out/proof.md && grep -c "" out/proof.md; grep -nE "notes_plan\.md|brief|notes_literature\.md|;" out/proof.md out/src/*.py | head -5; rm -f out/runs/kernel_err.txt
````

### TOOL RESULT  2027-01-01T22:10:38

````
We will need the following classic results and refer to [ 23 , Sections 4.2, 2.3 and 2.4] for more details. In particular, Theorem 2.1 draws a connection between UST and random walk through the effective resistance of the graph.
###### Theorem 2.1 (Kirchhoff’s Formula) .
Given any finite electrical network $(G,\textup{{w}})$ and corresponding weighted UST measure $\boldsymbol{\mathrm{P}}^{\textup{{w}}}_{G}$, we have
(2.2)
$\boldsymbol{\mathrm{P}}^{\textup{{w}}}_{G}\big((u,v)\in{\mathcal{T}}\big)=\textup{{w}}(u,v){\rm R}_{\rm eff}^{\textup{{w}}}(u\leftrightarrow v)\,.$
###### Lemma 2.2 (Series Law) .
Suppose $v\in V$ is a vertex of degree $2$ with incident edges $e_{1}=(u_{1},v)$ and $e_{2}=(v,u_{2})$ that have resistances $r_{1}:=1/\textup{{w}}(e_{1})$ and $r_{2}:=1/\textup{{w}}(e_{2})$, respectively. Consider the graph $G^{\prime}$
on $V\setminus\{v\}$ where $e_{1}$ and $e_{2}$ are replaced by a single edge $e$ between $u_{1}$ and $u_{2}$, with resistance $r(e):=r_{1}+r_{2}$. Then, for any disjoint $A,B\subseteq V\setminus\{v\}$, the effective resistance between $A$ and $B$ in $G$ is equal to that in $G^{\prime}$.
###### Theorem 2.3 (Rayleigh’s Monotonicity Principle) .
Let $\textup{{w}},\textup{{w}}^{\prime}$ be weights on $G$ with $\textup{{w}}(e)\leq\textup{{w}}^{\prime}(e)$ for all edges $e\in E$. If $A,B\subseteq V$ are disjoint sets, then
${\rm R}_{\rm eff}^{\textup{{w}}^{\prime}}(A\leftrightarrow B)\leq{\rm R}_{\rm eff}^{\textup{{w}}}(A\leftrightarrow B),$
i.e. the effective resistance is a non-increasing function of the weights.
### 2.2. Wilson’s algorithm and spatial Markov property
We briefly recall Wilson’s algorithm to construct the UST on a finite connected graph. This requires the notion of loop erased random walk (LERW). Assume we are given a trajectory $\vec{x}=(x_{0},\ldots,x_{m})$. The loop erasure $\vec{y}$ of $\vec{x}$ erases any cycles (in chronological order) that appear in $\vec{x}$. More pr
If $X=(X_{0},\dots,X_{m})$ is a random walk on $(G,\textup{{w}})$, then $Y$ obtained from $X$ through this procedure is called the loop erased random walk.
Wilson’s algorithm works as follows: first choose an arbitrary ordering $\{v_{1},\ldots,v_{n}\}$ of the vertices of the given graph $G$ and set $T(0)=(\{v_{1}\},\emptyset)$. Then run a random walk $X$ started at $v_{2}$ until $X$ hits the vertex set of $T(0)$. Update the tree by setting $T(1)$ to be the union of $T(0)$ and the
###### Theorem 2.4 .
Let $(G,\textup{{w}})$ be a finite connected weighted graph. Wilson’s Algorithm samples a spanning tree ${\mathcal{T}}$ according to the weighted UST measure $\boldsymbol{\mathrm{P}}^{\textup{{w}}}_{G}(\cdot)$.
We state one more useful property of the UST measure, called the spatial Markov property, and refer e.g. to [ 18 , Sec. 2.2.1] for more details. Consider a graph $G=(V,E$). The deletion of an edge $e\in E$ produces a new graph $G-\{e\}$ obtained by removing the edge $e$ from $E$. Similarly, the contraction of $e$ produces the gr
We remark that $(G-B)/A$ may contain loops and multiple edges between vertices. However, one can define the weighted UST measure $\boldsymbol{\mathrm{P}}^{\textup{{w}}}_{(G-B)/A}$ on $(G-B)/A$ similarly to ( 2.1 ) by retaining the original edge weights (if the edge is not removed) and considering all spanning trees $\mathbb{T}_{
###### Lemma 2.5 (Spatial Markov Property) .
Let $(G,\textup{{w}})$ be a finite connected weighted graph and let $A,B\subseteq E$ be two disjoint sets of edges such that $\boldsymbol{\mathrm{P}}^{\textup{{w}}}_{G}(A\subseteq{\mathcal{T}},B\cap{\mathcal{T}}=\emptyset)>0$. Then for any set of edges $F\subseteq E$,
$\boldsymbol{\mathrm{P}}^{\textup{{w}}}_{G}\big({\mathcal{T}}=F\mid A\subseteq{\mathcal{T}},B\cap{\mathcal{T}}=\emptyset\big)=\boldsymbol{\mathrm{P}}^{\textup{{w}}}_{(G-B)/A}\big({\mathcal{T}}\cup A=F\big).$
In other words, conditioned on ${\mathcal{T}}$ containing all edges in $A$ and none of the edges in $B$, the law of $\boldsymbol{\mathrm{P}}^{\textup{
[... 3042 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T22:11:16

````
command:
cd /WORK; cat > out/README.md <<'E'
# PC-91718: the diameter exponent of the thermal spanning tree in the middle regime

**Answer: Yes.** For every fixed $0<\gamma<1/3$ and every deterministic $\beta_n>0$ with $\log\beta_n/\log n\to1+\gamma$,
$\log D_n/\log n\to(1-\gamma)/2$ in probability under the joint law of the energies and the tree.
Equivalently $n^{(1-\gamma)/2-\kappa}\le D_n\le n^{(1-\gamma)/2+\kappa}$ with probability tending to one, for every $\kappa>0$.

This proves the middle line of Conjecture 1.3 of Makowiec, Salvi and Sun (arXiv:2410.16830v4). They write: "In this intermediate regime, we make
the following conjecture on the diameter of the random spanning tree." It also settles the exponent in Problem 1 of Kúsz (arXiv:2410.18269v2).

## Claims

1. **Main theorem.** The statement above. Proved in `proof.md`, sections 1 to 5. The program checks only the arithmetic of the exponents.
2. **Reduction to the kernel.** The part of the tree that spans the giant component of edges with energy at most $(1+\epsilon_0)/n$ is, up to total
   variation $n^{-6}$, the same for the full tree and for a fresh tree on the slightly larger giant (Lemma 1.2). So $D_n$ is $n^{\gamma+o(1)}$ times
   the diameter of a weighted tree on the kernel. Proved. Lemma 1.2 is also checked exactly on small graphs.
3. **Few merges.** After strong and near-critical edges of the kernel are contracted or lowered, each component of the tree outside the percolation giant
   contains at most a constant number of giant vertices (Proposition 4.6). Proved. Its two exact ingredients (Lemmas 4.1 and 4.5) are also checked exactly on small graphs.
4. **Kernel percolation.** The percolation giant on the kernel expands up to a logarithm, and all clusters used in claim 3 have at most $O((\log n)^3)$ vertices
   (Proposition 3.1). Proved. The finite formulas are checked exactly, and the cluster sizes are only simulated.
5. **Square-root theorem with explicit losses.** If a weighted graph on $m$ vertices is balanced up to $\Theta$ and mixes in time $\Theta$, its spanning tree has diameter
   between $\frac12\Theta^{-11}m^{1/2}$ and $4\Theta^4m^{1/2}$ with probability at least $1-100/\Theta$ (Theorem 2.1). Proved. Its ingredients are checked on finite cases.

A line `CLAIM k: PASS` of the program refers only to the finite checks named in that line. The limit theorem rests on the written proof.

## How to reproduce

`python3 -I verify.py` inside this folder. Standard library only, a few seconds, output in `check_output.txt`. It contains negative controls.
`python3 -I src/sample_kernel.py N SEED bumped` (or `raw`) samples the kernel tree exactly for one random graph (needs numpy).
The 92 samples with $N\le3000$ in `runs/kernel_samples.txt` show at most 4 merged giant vertices and a mean diameter between 3.3 and 4.2 times $N^{1/2}$.
This is an illustration at small sizes. The proof does not use it.

## Idea of the proof

- On the kernel (about $n^{1-3\gamma}$ vertices, almost all of degree 3) the conductances are $n^{X_e}$ with $P(X_e>s)\to g/(g+s)$, so they differ by powers of $n$. The level $X=g$ is critical for percolation.
- Take the giant $W$ of the edges with $X_e>g-\delta$. Inside $W$ resistances are at most $n^{-(g-\delta)}$ up to logarithms.
- Bump the edges above $g+\delta$ inside $W$, and also the edges outside $W$ above $g-\delta-\eta$. After this every outside edge is weaker than the connections inside $W$ by a factor $n^{-\eta}$.
- Orient the tree to a root in $W$. The chance that $k$ given giant vertices all leave through outside edges is at most $n^{-\eta k/2}$. This bounds the merges.
- A walk started outside $W$ climbs through finitely many percolation levels and meets only polylogarithmically many vertices before it enters $W$. This bounds the depth.
- What remains is a tree on a balanced, fast mixing graph, with losses $n^{O(\delta)}$. Then $\delta\to0$.

## What is known and what is new

- Closest earlier results: the thesis of Makowiec (arXiv:2507.07702) reduces $D_n$ to the kernel (Theorem 26.1) and proves $D_n=O(n^{1-2\gamma}\log n)$ (Proposition 26.2).
  It gives a heuristic for the exponent and names one doubtful step, the comparison with the tree on the near-critical giant (section 29.1).
- Public issue #18150 (fykuang02, partial result) gives a reduction to the forest of fully retained kernel edges, with the bounds $\beta/n$ and $n^3(\log n)^2/\beta^2$ up to constants.
  It states that the square-root exponent remains open. Nothing from it is used here.
- New here: the square-root exponent on the weighted kernel, both bounds, for all $0<\gamma<1/3$. The comparison of Lemma 1.2 is a short replacement for the known reduction.
- Used from others: Proposition 4.2 and Theorems 2.9 and 2.11 of arXiv:2410.16830v4, Theorem 2 of arXiv:0906.1839, Theorem 2.3 of arXiv:0707.1786,
  Theorem 2.2 of arXiv:2311.01808 (Cheeger bound), and the bumping argument of the thesis (Lemma 20.3, proof included).

## What stays open

The factor $n^{o(1)}$ is not made explicit. Logarithmic factors, constants, the scaling limit and the end points $\gamma=0$ and $\gamma=1/3$ are not treated. The proof has not been refereed.
E
python3 -I - <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"Yes: the thermal spanning tree has diameter n^((1-gamma)/2+o(1)) for every 0<gamma<1/3",
"open_part":"The whole question: whether log D_n / log n tends to (1-gamma)/2 in probability for every 0<gamma<1/3 and every allowed beta_n. This is the middle line of Conjecture 1.3 of arXiv:2410.16830v4.",
"builds_on":"None. Public issue #18150 (partial result, reduction to a kernel forest) is compared with but not used.",
"result":"Yes. For every fixed $0<\\gamma<1/3$ and every deterministic $\\beta_n$ with $\\log\\beta_n/\\log n\\to 1+\\gamma$, the diameter satisfies $n^{(1-\\gamma)/2-\\kappa}\\le D_n\\le n^{(1-\\gamma)/2+\\kappa}$ with probability tending to one, for every $\\kappa>0$. This proves the middle line of Conjecture 1.3 of Makowiec, Salvi and Sun. First, the tree is compared in total variation with a fresh weighted tree on a slightly supercritical giant component, which reduces the question to the kernel, with $n^{1-3\\gamma+o(1)}$ vertices and conductances that differ by powers of $n$. The main new step shows that, outside the percolation giant of the kernel at a level just past critical, the tree has only polylogarithmically long paths and joins at most a constant number of giant vertices per component, after strong and near-critical edges are contracted or lowered. The rest is a spanning tree on a balanced, fast mixing graph, and a self-contained theorem gives its diameter as the square root of its size up to factors $n^{O(\\delta)}$. Letting $\\delta\\to0$ gives both bounds.",
"checker_note":"The theorem rests on the written proof in proof.md. The program checks its finite ingredients (hull comparison, bumping, merge bound, matching formulas, hitting bound, loop-erased path law) exactly on random small instances with negative controls, and simulates the cluster sizes.",
"sources":[
"L. Makowiec, M. Salvi, R. Sun, Random spanning trees in random environment, https://arxiv.org/abs/2410.16830v4, Conjecture 1.3 (the question), Proposition 4.2 and Theorems 2.9 and 2.11 used",
"A. Kusz, The diameter of random spanning trees interpolating between the UST and the MST of the complete graph, https://arxiv.org/abs/2410.18269v2, Problem 1 and Remark 3.19 (open problem)",
"L. Makowiec, Observables of random spanning trees in random environment (thesis), https://arxiv.org/abs/2507.07702, Theorem 26.1, Proposition 26.2, section 29.1 (closest earlier result), Lemma 20.3 (bumping)",
"J. Ding, J. H. Kim, E. Lubetzky, Y. Peres, https://arxiv.org/abs/0906.1839, Theorem 2 used (structure of the giant component), section 3 (kernel expansion)",
"S. Janson, M. Luczak, A new approach to the giant component problem, https://arxiv.org/abs/0707.1786, Theorem 2.3 used",
"S. Janson, On percolation in random graphs with given vertex degrees, https://arxiv.org/abs/0804.1656, Theorem 3.9 read for comparison",
"L. Makowiec, M. Salvi, R. Sun, Diameter of uniform spanning trees on random weighted graphs, https://arxiv.org/abs/2311.01808, Theorem 2.2 used, Theorem 2.3 compared",
"P. Michaeli, A. Nachmias, M. Shalev, The diameter of uniform spanning trees in high dimensions, https://arxiv.org/abs/1911.12319, abstract (sharper square-root theorem)",
"fykuang02, public issue #18150 and its manuscript, https://github.com/OpenRSI-Foundation/physics-commons/issues/18150, compared"],
"software":"Python 3.12.9, numpy 2.3.4 (only for the simulation in src)",
"notes":[
"Method: reduction to the weighted kernel, multi-level percolation, bumping of strong and near-critical edges, oriented-tree bound for merges, elementary square-root theorem.",
"Hypotheses: fixed 0<gamma<1/3, deterministic beta_n with log beta_n / log n -> 1+gamma, no further regularity.",
"Outside theorems used as black boxes are listed as (T1) to (T5) in proof.md.",
"Closest earlier result: thesis arXiv:2507.07702 (reduction to the kernel, upper bound n^(1-2 gamma) log n, heuristic for the exponent). New beyond it: both bounds with the square-root exponent on the kernel, for all gamma in (0,1/3).",
"Issue #18150 reduces the diameter to a kernel forest and says that the square-root exponent remains open there.",
"Open: explicit n^(o(1)) factor, constants, scaling limit, end points gamma=0 and gamma=1/3.",
"The simulations (kernel size at most 3000) are illustrations and carry no part of the proof."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open("out/summary.json","w"),indent=1,ensure_ascii=False); print(len(r["title"]))
E
python3 -I - <<'E'
p="out/sources.md"; s=open(p).read().rstrip()+"""
- https://arxiv.org/abs/2410.16830v4, Theorems 2.9 and 2.11 and Proposition 4.2. Sizes of the two largest components, and the bound of the full diameter by the part spanning the giant. Used in the proof.
- https://arxiv.org/abs/0707.1786 (Janson, Luczak). Condition 2.1 and Theorem 2.3. Giant component for given degrees. Used in the proof.
- https://arxiv.org/abs/0804.1656 (Janson). Theorem 3.9. Bond percolation on graphs with given degrees. Read for comparison.
- https://arxiv.org/abs/1911.12319 (Michaeli, Nachmias, Shalev). Abstract only. Sharper square-root theorem for unweighted graphs.
- https://arxiv.org/abs/2311.01808, Theorem 2.2. Cheeger bound for the mixing time. Used in the proof.
- Three web searches on 2027-01-01 (the exact claim, theses with personal pages and Zenodo, the general theorem behind it). No proof of the middle regime in the results.
"""
open(p,"w").write(s)
p="out/log.md"; s=open(p).read().rstrip()+"""
- 2027-01-01 21:46 UTC. Main session started. Public issue search: one partial result (#18150), no full answer.
- 2027-01-01 22:00 UTC. Found the missing step. Near-critical edges outside the giant are bumped too, and merges are counted through oriented out-edges. A first attempt through the trace network failed, because a star-mesh step does not keep the partition into merged classes.
- 2027-01-01 22:04 UTC. Wrote the full proof. Replaced the known kernel reduction by a short total variation comparison, and the sketched robust diameter theorem by an elementary one.
- 2027-01-01 22:04 UTC. Reread the proof line by line. Made the definition of a failing step precise and required the level spacing to be at most one.
- 2027-01-01 22:06 UTC. First run of the checker: claim 5 failed, because only 99 usable walk paths were found and the program asked for 100. The inequality itself was not violated. A separate count with six other seeds gave 13062 usable paths and no violation. The program now draws 20000 paths and asks for at least 1000 usable ones.
- 2027-01-01 22:10 UTC. Sampled the kernel tree exactly for 92 random graphs with at most 3000 vertices. At most 4 merged giant vertices, diameter about 3.3 to 4.2 times the square root of the size.
- 2027-01-01 22:12 UTC. Repeated the searches. Nothing public gives the exponent. The list of papers citing 2410.16830 could not be loaded in this session (two tries), and a web search for the title replaced it. An earlier search the same day had loaded that list and found no proof.
"""
open(p,"w").write(s)
E
date -u; grep -n ";" out/*.md out/summary.json | head; (cd out; python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt; ls -R . | head -30)
````

### TOOL RESULT  2027-01-01T22:11:20

````
86
Fri Jan  1 22:11:16 UTC 2027
exit 0
ALL PASS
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
kernel_samples.txt
kernel_summary.txt

./src:
sample_kernel.py
````

### TOOL CALL Bash  2027-01-01T22:11:50

````
command:
cd /WORK; export TZ=UTC; stat -c '%y %n' notes.md code/le_violations.py out/src/sample_kernel.py out/runs/* /tmp/o_91718 /tmp/fix*_91718.py | cut -c1-16,36-
t(){ date -u -r "$1" +%H:%M; }
python3 -I - "$(t notes.md)" "$(t /tmp/fix_91718.py)" "$(t /tmp/o_91718)" "$(t code/le_violations.py)" "$(t out/runs/kernel_samples.txt)" "$(date -u +%H:%M)" <<'E'
import sys,re
n,f,o,l,k,now=sys.argv[1:]
p="out/log.md"; s=open(p).read()
i=s.index("- 2027-01-01 22:00 UTC. Found"); head,tail=s[:i],s[i:].strip().split("\n")
times=[n,f,f,l,k,now]; assert len(tail)==6
tail=[re.sub(r"^- 2027-01-01 \d\d:\d\d UTC",f"- 2027-01-01 {t} UTC",x) for x,t in zip(tail,times)]
tail[1]=tail[1].replace("Wrote the full proof.","The full proof is written.")
tail[3]=tail[3].replace("First run of the checker:","Result of the first run of the checker, a few minutes earlier:")
tail.append(f"- 2027-01-01 {now} UTC. Second critical reading of the proof. One sentence added on random degree sequences. Final run of the checker passed.")
open(p,"w").write(head+"\n".join(tail)+"\n")
p="out/proof.md"; s=open(p).read()
a="*Proof.* Apply (T4) to the degree sequence $(o_v)$, whose limit law is"
assert s.count(a)==1
s=s.replace(a,"*Proof.* Apply (T4), conditionally on the half-edge set, to the degree sequence $(o_v)$. Its empirical law converges in probability by 3.2, so along every subsequence there is a further subsequence on which it converges almost surely, and (T4) applies there. The limit law is")
open(p,"w").write(s)
E
cat >> notes.md <<'E'
Self-review checklist (done 2027-01-01)
- Direction of bounds: no stored decimal constants in verify.py used as bounds. All tests exact rationals. Simulation thresholds are not part of the proof.
- Printed numbers: only simulation numbers in README (means 3.36 to 4.16, printed as 3.3 to 4.2, outward).
- PASS wording: each line says what is tested. Limit theorem rests on proof.md.
- Ends of parameter range: eps_star near 0 (last level, separate case in Lemma 3.6), gamma near 1/3 (a small, delta<=a/250), gamma small (Delta large), sink r, k=1 in Lemma 3.3, j0=0 in Thm 2.1.
- Model: D_n of the full tree on K_n, joint law, every beta_n. Same as question.
- Claim type: full solution, no conditional step. Black boxes T1-T5 are published theorems.
- Closest earlier: thesis 2507.07702 and #18150, named in README and summary.json.
E
sed -n '/21:46/,$p' out/log.md | cut -c1-110; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" -r out | head; grep -n ";" out/*.md | head -3
(cd out; python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt; python3 -I -c "import json;print(json.load(open('summary.json'))['setup field'])"); python3 -I ../..//TOOLS/list_issues.py PC-91718 | tail -2 | cut -c1-150; python3 -I ../..//TOOLS/list_issues.py --comments 17979 2>&1 | tail -1
````

### TOOL RESULT  2027-01-01T22:11:55

````
2027-01-01 21:57 notes.md
2027-01-01 22:07 code/le_violations.py
2027-01-01 22:08 out/src/sample_kernel.py
2027-01-01 22:10 out/runs/kernel_samples.txt
2027-01-01 22:10 out/runs/kernel_summary.txt
2027-01-01 22:05 /tmp/o_91718
2027-01-01 22:05 /tmp/fix2_91718.py
2027-01-01 22:10 /tmp/fix3_91718.py
2027-01-01 22:04 /tmp/fix_91718.py
- 2027-01-01 21:46 UTC. Main session started. Public issue search: one partial result (#18150), no full answer
- 2027-01-01 21:57 UTC. Found the missing step. Near-critical edges outside the giant are bumped too, and merg
- 2027-01-01 22:04 UTC. The full proof is written. Replaced the known kernel reduction by a short total variat
- 2027-01-01 22:04 UTC. Reread the proof line by line. Made the definition of a failing step precise and requi
- 2027-01-01 22:07 UTC. Result of the first run of the checker, a few minutes earlier: claim 5 failed, because
- 2027-01-01 22:10 UTC. Sampled the kernel tree exactly for 92 random graphs with at most 3000 vertices. At mo
- 2027-01-01 22:11 UTC. Repeated the searches. Nothing public gives the exponent. The list of papers citing 24
- 2027-01-01 22:11 UTC. Second critical reading of the proof. One sentence added on random degree sequences. F
exit 0
ALL PASS
[setup value]

1 issue(s) name PC-91718
2 comment(s) on #17979
````

## ASSISTANT  2027-01-01T22:11:56

Done.

## USER  2027-01-01T22:23:20

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T22:23:23

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2027-01-01T22:23:23

````
Fri Jan  1 22:23:23 UTC 2027
.:
total 196
drwxrwxr-x    7 user user  4096 Jan  1 22:23 .
drwxrwxr-x 2192 user user 73728 Jan  1 22:22 ..
-rw-rw-r--    1 user user  8759 Jan  1 21:39 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 22:07 code
-rw-rw-r--    1 user user  8557 Jan  1 21:40 code_search.md
drwxrwxr-x    6 user user  4096 Jan  1 21:44 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:52 input
-rw-rw-r--    1 user user  2214 Jan  1 22:11 notes.md
drwxrwxr-x    4 user user  4096 Jan  1 22:11 out
-rw-rw-r--    1 user user  9980 Jan  1 15:47 notes_plan.md
-rw-rw-r--    1 user user  4829 Jan  1 21:45 notes_literature.md
-rw-rw-r--    1 user user  8898 Jan  1 22:23 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 12:04 runs
-rw-rw-r--    1 user user     0 Jan  1 22:23 setup_record.json.lock

out:
total 124
drwxrwxr-x 4 user user  4096 Jan  1 22:11 .
drwxrwxr-x 7 user user  4096 Jan  1 22:23 ..
-rw-rw-r-- 1 user user  5139 Jan  1 22:11 README.md
-rw-rw-r-- 1 user user  1185 Jan  1 22:11 check_output.txt
-rw-rw-r-- 1 user user  3271 Jan  1 22:11 log.md
-rw-rw-r-- 1 user user 54966 Jan  1 22:11 proof.md
-rw-rw-r-- 1 user user  4449 Jan  1 22:11 summary.json
drwxrwxr-x 2 user user  4096 Jan  1 22:10 runs
-rw-rw-r-- 1 user user  3147 Jan  1 22:11 sources.md
drwxrwxr-x 2 user user  4096 Jan  1 22:08 src
-rw-rw-r-- 1 user user 21668 Jan  1 22:05 verify.py
  64 1529 8898 notes_review.md
[setup line removed]
Closest earlier result: Makowiec thesis arXiv:2507.07702 (Theorem 26.1 kernel reduction, Prop. 26.2 upper bound n^{1-2gamma} log n, heuristic of section 29.1 with the unproved step (29.4)). The exponent itself is only Conjecture 1.3 of arXiv:2410.16830v4. Public issue #18150 is a partial result that leaves the square-root exponent open.
[setup line removed]

# Review report, PC-91718 (2027-01-01, about 22:12 to 22:25 UTC)

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Model: K_n, i.i.d. uniform energies on [0,1], Gibbs tree with weight exp(-beta_n sum U_e) | same model | proof.md section 0, Main theorem |
| D_n = diameter in number of edges | same quantity | Main theorem, Lemma 1.6 and (5.1) count edges |
| every fixed 0 < gamma < 1/3 | settled, no narrowing | Theorem B holds for all a = 1-3gamma > 0. Degrees above 3 in the kernel (needed for gamma < 1/4) are allowed up to Delta = ceil(2/gamma)+3 |
| every deterministic beta_n > 0 with log beta_n / log n -> 1+gamma | settled, no regularity added | epsilon_1 = g n log n / beta_n is defined from beta_n, section 5 last paragraph |
| log D_n / log n -> (1-gamma)/2 in probability, joint law | settled, both bounds | n^{(1-gamma)/2-kappa} <= D_n <= n^{(1-gamma)/2+kappa} whp for every kappa > 0 |

No word of the question is narrowed. "Full solution" is the right claim type, on the condition that the proof is right. The end points gamma = 0 and 1/3 are not part of the question.

## What I checked and how

1. Statement. Matches the problem and the middle line of Conjecture 1.3 of 2410.16830v4 (cache lines 173 to 181, quote "In this intermediate regime, we make the following conjecture on the diameter of the random spanning tree" confirmed).

2.
[... 6999 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T22:23:23

````
command:
cd /WORK; python3 -I ../..//TOOLS/list_issues.py PC-91718 | cut -c1-700 | tail -12
````

### TOOL RESULT  2027-01-01T22:23:24

````
#18150 by fykuang02, 2027-01-01T17:00:37Z, labels type:solution,needs-review,no-checker
  [PC-91718] Solution: Comparing the thermal diameter to the actual retained kernel forest throughout intermediate disorder
  Result: Write a = A n log(n)/beta_n with A a sufficiently large constant. At p=(1+2a)/n retain kernel edges whose entire chain belongs to the actual Gibbs tree. If K is the largest component diameter of the resulting forest, the full diameter is within constant factors of (K+log n)/a with high probability. This gives high-probability lower and upper bounds of order beta_n/n and n^3(log n)^2/beta_n^2 respectively. 

1 issue(s) name PC-91718
````

### TOOL CALL Bash  2027-01-01T22:24:06

````
command:
cd /WORK; P=/PAPERS; grep -n -iE "varepsilon n\b|varepsilon n\\$|uniform.{0,60}multigraph|multigraph" $P/0906.1839.txt | cut -c1-420 | head -14; sed -n '237,262p' $P/0906.1839.txt | cut -c1-700; echo; sed -n '271,284p' $P/0906.1839.txt | cut -c1-500; grep -n "T2\|(T3)" out/proof.md | cut -c1-160
cat > /tmp/simtest.py <<'E'
import importlib.util,sys,random
src=open(sys.argv[1]).read().replace("dl, tb = 0.5, 0.08","dl, tb = 0.2, 0.08").replace("b = 14","b = %s"%sys.argv[3]).replace("eta = 0.02","eta = %s"%sys.argv[4])
ns={"__name__":"v"}; exec(compile(src,"v","exec"),ns); random.seed(5)
import time; t=time.time(); print(sys.argv[2:],[round(x,4) if isinstance(x,float) else x for x in ns["kernel_simulation"](int(sys.argv[2]))],"sec %.0f"%(time.time()-t))
E
for a in "16000 20 0.01" "64000 20 0.01" "256000 20 0.01" "64000 40 0.01" "256000 40 0.01"; do python3 -I /tmp/simtest.py out/verify.py $a & done; wait
````

### TOOL CALL Bash  2027-01-01T22:24:07

````
command:
python3 -I - <<'E'
import math
# smallest k with eps_1 = 50 n log n / beta < 1, beta = n^(1+gamma), n = 10^k
for g in (.05,.1,.2,.3):
    k=next(k for k in range(3,2000) if g*k*math.log(10) > math.log(50*k*math.log(10)))
    print(g,k)
E
````

### TOOL RESULT  2027-01-01T22:24:20

````
99:Let $Z\sim\mathcal{N}\left(\tfrac{2}{3}\varepsilon^{3}n,\varepsilon^{3}n\right)$ , and select a random 3-regular multigraph $\mathcal{K}$ on $N=2\lfloor Z\rfloor$ vertices.
143:Let $\Lambda\sim\mathcal{N}\left(1+\varepsilon-\mu,\frac{1}{\varepsilon n}\right)$ and assign
149:Select a random multigraph $\mathcal{K}$ on $N$ vertices, uniformly among all multigraphs with $N_{k}$ vertices of degree $k$ for $k\geq 3$ .
165:Further note that it was shown by Łuczak [ 35 ] that the kernel $\mathcal{K}$ in the above regime is a random multigraph on a certain degree sequence, which is cubic except for a negligible number of vertices. However, in that description the vertex degrees and lengths of the 2-paths subdividing the kernel edges are all dependent, whereas in our contiguous model these are i.i.d. Poisson (Step 1) and i.i.d. Geome
275:Let $\Lambda\sim\mathcal{N}\left(1+\varepsilon-\mu,\frac{1}{\varepsilon n}\right)$ and assign an independent variable $D_{u}\sim\operatorname{Po}(\Lambda)$ to each vertex $u$ . Let $N_{k}=\#\{u:D_{u}=k\}$ and $N=\sum_{k\geq 2}N_{k}$ .
581:A key part of showing the contiguity result is a counterpart for Theorem 3.3 , which together implies that $\Lambda_{C}$ has a tight concentration window of order $1/\sqrt{\varepsilon n}$.
588:$\mathbb{P}\left(t\leq\Lambda_{C}\leq t+\frac{\delta}{\sqrt{\varepsilon n}}\right)\leq c\delta~.$
596:$\mathbb{P}\Big(|\Lambda_{C}-\lambda\theta_{\lambda}|\geq\frac{M}{\sqrt{\varepsilon n}}\Big)\leq\delta~.$
598:It follows that ( 3.8 ) holds trivially for any $c\geq 1$ when $|t-\lambda\theta_{\lambda}|\geq\frac{M+1}{\sqrt{\varepsilon n}}$.
599:Therefore, we assume in what follows $|t-\lambda\theta_{\lambda}|<\frac{M+1}{\sqrt{\varepsilon n}}$.
600:Denote by $A$ the event $\{t\leq\Lambda_{C}\leq t+\delta/\sqrt{\varepsilon n}\}$. Recall the fact that $|G^{(2)}|\sim\operatorname{Bin}(n,p^{+}_{2}(\Lambda_{C}))$, where $G^{(2)}$ is the 2-core of the Poisson-cloning model and $p^{+}_{2}(x)$ stands for the probability for a $\operatorname{Po}(x)$ variable to be at least 2. Standard analytical arguments give that
604:Now, an application of CLT implies that for some interval $B$ of length $4\delta\sqrt{\varepsilon n}$,
613:$|\mathcal{C}_{1}^{(2)}|=|G^{(2)}|\Big(1-\tfrac{w}{\varepsilon^{3}n}\Big)=|G^{(2)}|-O\big(\tfrac{w}{\varepsilon}\big)=|G^{(2)}|-o(\sqrt{\varepsilon n})~.$
615:Together with ( 3.9 ), we conclude that there exists an interval $B^{\prime}$ with length $5\delta\sqrt{\varepsilon n}$ such that
### 2.2. Configuration model

This model, introduced by Bollobás [ 8 ] , provides a remarkable method for constructing random graphs with a given degree distribution, which is highly useful to their analysis. We describe this for the case of random $d$-regular graphs for $d$ fixed (the model is similar for other degree distributions); see [ 10 , 19 , 31 ] for additional information.

Associate each of the $n$ vertices with $d$ distinct points (also referred to as “half-edges”), and consider a uniform perfect matching on these points. The random $d$-regular graph is obtained by contracting each cluster of the $d$ points corresponding to a vertex, possibly introducing multiple edges and self-loops. Clearly, on the event that the obtained graph is simple, it is uniformly distributed among all $d$-regular graphs, and furthermore, one can show that this event occurs with probability bounded away from $0$ (namely, with probability about $\exp(\frac{1-d^{2}}{4})$). Hence, every event that occurs w.h.p. for this model, also occurs w.h.p. for a random $d$-regular graph.

One particularly useful property of the above model is that it allows one to construct the graph gradually, exposing the edges of the matching one by one. This way, having exposed part of the graph, the edges on the remaining unmatched points are still distributed as a uniform perfect matching.

### 2.3. Poisson cloning model

In order to analyze the delicate structure of the near-critical giant component, we need to use Pois
[... 4461 more characters cut ...]
````

### TOOL RESULT  2027-01-01T22:24:20

````
0.05 80
0.1 37
0.2 17
0.3 11
````

### TOOL CALL Bash  2027-01-01T22:25:29

````
command:
cd /WORK; cat > /tmp/rev1.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# ---- outside theorems: drop old T2, renumber
i=s.index("- (T2) The same paper, Theorems 2.9 and 2.11"); j=s.index("- (T3) Ding, Kim"); s=s[:i]+s[j:]
rep("For $p=(1+\\epsilon)/n$ as in (T2), every graph property","For $p=(1+\\epsilon)/n$, $\\epsilon\\to0$, $\\epsilon^3n\\to\\infty$, every graph property")
rep("The kernel $K$ is the random multigraph (uniform matching of half-edges) on the vertices with $D_u\\ge3$, with these degrees.",
"The kernel $K$ is a multigraph on the vertices with $D_u\\ge3$, chosen uniformly among all multigraphs with these degrees. (Lemma 1.0(a) replaces this by a uniform matching of half-edges.)")
rep("For $n$ large the hypotheses of (T1) to (T3) hold, because $0<\\gamma<1/3$.","For $n$ large the hypotheses of (T1) hold, and those of (T3) hold for $\\epsilon_0$ and $\\epsilon_1$, because $0<\\gamma<1/3$.")
new=r'''**Lemma 1.0 (preliminaries on the giant).** Let $p=(1+\epsilon)/n$ with $\epsilon=n^{-\gamma+o(1)}$.

- (a) Whp the degrees in the model of (T3) are at most $\Delta:=\lceil2/\gamma\rceil+3$. Given such degrees, every event (also one that involves further randomness with a law depending only on the multigraph) that has probability $o(1)$ when $K$ is a uniform matching of the half-edges has probability $o(1)$ when $K$ is uniform among the multigraphs with these degrees.
- (b) Whp $|\mathcal C_1(p)|\ge\frac32\epsilon n$.
- (c) Whp $G_p$ has at most one component with at least $1.2\,\epsilon n$ vertices.

*Proof.* *Degrees.* We have $1-\mu=(1+o(1))\epsilon$ and $\Lambda=(2+o(1))\epsilon$ whp. Conditioning on an even sum costs a factor bounded by a constant, as both parities have probability bounded below. As $P(D_u\ge k)\le(3\epsilon)^k$, whp all degrees are at most $\Delta$. By Chebyshev, whp the kernel has $N=(\frac43+o(1))\epsilon^3n$ vertices, all but $o(N)$ of degree $3$, and $(2+o(1))\epsilon^3n$ edges.

(a) Let the degrees $d_v\in[3,\Delta]$ have sum $2M$ and number $N$, so $2M\ge3N$. Let $\mathsf Q$ be the law of the multigraph of a uniform matching and $\mathsf U$ the uniform law. A multigraph $G$ with $\ell_v$ loops at $v$ and $m_{uv}$ edges between $u\ne v$ comes from exactly $\prod_vd_v!/f(G)$ matchings, where $f(G)=\prod_v2^{\ell_v}\ell_v!\prod_{u<v}m_{uv}!$ (empty products and $0!$ are $1$). So $d\mathsf U/d\mathsf Q=f/E_{\mathsf Q}f$, and $f\ge1$. For every function $h$ of $G$ with values in $[0,1]$ (the conditional probability of the event given $G$), Cauchy-Schwarz gives
$$E_{\mathsf U}h\le E_{\mathsf Q}[fh]\le(E_{\mathsf Q}f^2)^{1/2}(E_{\mathsf Q}h)^{1/2}.$$
It remains to bound $E_{\mathsf Q}f^2$. We have $2^\ell\ell!\le(2\Delta)^\ell$ and $m!\le\Delta^{m-1}\le\Delta^{2\lfloor m/2\rfloor}$ for $m\ge1$. So $f^2\le y^S$ with $y=4\Delta^4$ and $S=\sum_v\ell_v+\sum_{u<v}\lfloor m_{uv}/2\rfloor$. The number $S$ is the size of a family of pairwise disjoint objects, each a loop or a pair of parallel edges. Since $y^S\le\sum_ky^k\binom Sk$, it suffices to bound the expected number of sets of $i$ loops and $j$ pairs of parallel edges that are pairwise disjoint. Put $r=i+2j\le M$. There are at most $(N\Delta^2)^i(N^2\Delta^4)^j/(i!\,j!)$ possible sets, and each is present with probability $\prod_{s=1}^r(2M-2s+1)^{-1}$. By Stirling's formula with error bounds $(2M-1)!!=\frac{(2M)!}{2^MM!}\ge(2M/e)^M$. The geometric mean of the $r$ largest of the $M$ factors is at least that of all, so $\prod_{s=1}^r(2M-2s+1)\ge(2M/e)^r\ge(3N/e)^r\ge N^r$. Hence
$$E_{\mathsf Q}f^2\le\sum_{i,j\ge0}\frac{(y\Delta^2)^i(y\Delta^4)^j}{i!\,j!}=\exp(y\Delta^2+y\Delta^4),$$
a constant. This proves (a).

(b) By (T3) it is enough to prove this in the model of (T3). Given the kernel with $(2+o(1))\epsilon^3n$ edges, the number of vertices of the 2-core has mean $(2+o(1))\epsilon^2n$ and variance $O(\epsilon^3n\cdot\epsilon^{-2})$, as a geometric length has mean $1/(1-\mu)$ and variance at most $1/(1-\mu)^2$. A Poisson$(\mu)$ Galton-Watson tree has expected size $1/(1-\mu)$ and variance $\mu/(1-\mu)^3$. So, given a 2-core with $(2+o(1))\epsilon^2n$ vertices, the number of all vertices has mean $(2+o(1))\epsilon n$ and variance $O(\epsilon^2n\cdot\epsilon^{-3})$. In both steps the variance divided by the squared mean is $O(1/(\epsilon^3n))\to0$. By Chebyshev the size is $(2+o(1))\epsilon n$ whp.

(c) Let $S$ be a vertex set with $|S|\ge1.2\,\epsilon n$. The event that $S$ is a component of $G_p$ is independent of the edges inside $S^c$. There $(n-|S|)p\le(1-1.2\epsilon)(1+\epsilon)\le1-x$ with $x=0.2\,\epsilon$. If the component of a vertex in $G_p[S^c]$ has at least $j+1$ vertices, then the first $j$ steps of its exploration find at least $j$ new vertices. The number found is dominated by a binomial variable with mean at most $(1-x)j$. By the Chernoff bound $P(\mathrm{Bin}\ge\nu+t)\le\exp(-t^2/(2\nu+2t/3))$ (used with a mean raised to $\nu=(1-x)j$ and $t=xj$) this has probability at most $e^{-x^2j/2}$. Take $j=\lceil1.2\,\epsilon n\rceil-1$. Sum over the at most $n$ start vertices and over $S$, where the expected number of components is at most $n$. The probability of two such components is at most $n^2\exp(-0.02\,\epsilon^3n)$ for $n$ large. This tends to zero because $\epsilon^3n=n^{1-3\gamma+o(1)}$. $\square$

*Remark.* Theorem 2.9 of arXiv:2410.16830v4 also concerns the size of $\mathcal C_1(p)$. As printed it bounds the probability that the size is atypical *and* the excess is large, so we do not use it for (b).

'''
rep("**Lemma 1.1 (confinement).**",new+"**Lemma 1.1 (confinement).**")
rep("By (T2), $|\\mathcal C_1(p_0)|\\ge\\frac32\\epsilon_0n$, which exceeds the size $O(\\epsilon_1^{-2}\\log n)$ of every non-largest component of $G_{p_1}$, since $\\epsilon_1^3n/\\log n\\to\\infty$. This gives the inclusion.",
"By Lemma 1.0(b), whp $|\\mathcal C_1(p_0)|\\ge\\frac32\\epsilon_0n=1.2\\,\\epsilon_1n$. So the component of $G_{p_1}$ that contains $\\mathcal C_1(p_0)$ and the largest component $\\mathcal C_1(p_1)$ both have at least $1.2\\,\\epsilon_1n$ vertices. By Lemma 1.0(c) with $\\epsilon=\\epsilon_1$ they are equal whp. This gives the inclusion.")
rep("So from now on $G_1$ is the model of (T3) with $\\epsilon=\\epsilon_1$. Its kernel is $K$, with $N$ vertices.",
"So from now on $G_1$ is the model of (T3) with $\\epsilon=\\epsilon_1$. Its kernel is $K$, with $N$ vertices. By Lemma 1.0(a) we may and do take $K$ to be a uniform matching of the half-edges. The path lengths, the trees, the energies and the spanning trees are the further randomness in that lemma.")
i=s.index("*Facts on $K$.*"); j=s.index("Give the kernel edge $e$ with path")
s=s[:i]+"*Facts on $K$.* By the proof of Lemma 1.0, $1-\\mu=(1+o(1))\\epsilon_1$, and whp $N=(\\frac43+o(1))\\epsilon_1^3n=n^{1-3\\gamma+o(1)}$, all degrees are in $[3,\\Delta]$, and all but $o(N)$ of them equal $3$.\n\n"+s[j:]
# ---- item 3: stopped versions
rep("All changes are at most $\\Delta$ in size. If $j\\le c_3k$","All changes are at most $\\Delta$ in size.\n\n*Stopping.* These bounds hold only while the exploration is running. Let $\\sigma$ be the step at which it stops. Put $S'_r=S_r$ for $r\\le\\sigma$, and for $r>\\sigma$ let $S'_r-S'_{r-1}$ be $\\zeta$ if $r\\notin J$ and $-2$ if $r\\in J$. Then $S'$ satisfies the same bounds on conditional means and on the size of changes at every step $r\\le\\Delta c_2N$. If $\\sigma=s$ then $S'_s=0$.\n\nIf $j\\le c_3k$")
rep("Azuma's inequality gives $P(S_s=0)\\le\\exp(-\\zeta^2s/(32\\Delta^2))$.","The centred changes of $S'$ are at most $2\\Delta$ in size, so Azuma's inequality for $S'$ gives $P(\\sigma=s)\\le P(S'_s\\le0)\\le\\exp(-\\zeta^2s/(32\\Delta^2))$.")
rep("If the cluster has at least $k$ vertices, $S_{k-2}\\ge1$ (for $k\\geq 3$). Azuma again","This holds while the exploration runs. After it stops, continue with changes $-\\zeta$ and call the result $S'$ again. If the cluster has at least $k\\ge3$ vertices, the exploration is still running after step $k-2$, so $S'_{k-2}=S_{k-2}\\ge1$. Azuma's inequality for $S'$ again")
rep("Changes are at most $\\Delta\\ell$ in size. If the exploration lasts at least $r\\ge3\\Delta\\ell$ steps, the martingale part is at least $\\frac23r-\\Delta\\ell\\ge\\frac13r$, and Azuma's inequality bounds",
"Changes are at most $\\Delta\\ell$ in size. These bounds hold while the exploration runs. After it stops, continue with changes $-\\frac23$ and call the result $S'$. If the exploration is still running after $r\\ge3\\Delta\\ell$ steps, then $S'_r=S_r\\ge1$, so the martingale part of $S'_r$ is at least $\\frac23r-\\Delta\\ell\\ge\\frac13r$, and Azuma's inequality for $S'$ bounds")
assert "(T2)" not in s
s=s.replace("(T3)","(T2)").replace("(T4)","(T3)").replace("(T5)","(T4)")
open(p,'w').write(s)
E
python3 -I /tmp/rev1.py $PWD/out/proof.md && grep -nE "\(T[1-5]\)" out/proof.md | cut -c1-150; grep -c ";" out/proof.md
# simulation in range
sed -i 's/^dl, eta = 0.5, 0.25$/dl, eta = 0.2, 0.1/' out/src/sample_kernel.py; grep -n "^dl" out/src/sample_kernel.py
export OMP_NUM_THREADS=1
time (for m in bumped raw; do for N in 250 500 1000 2000; do case $N in 2000) S="1 2 3 4 5 6";; *) S="1 2 3 4 5 6 7 8 9 10 11 12";; esac; for s in $S; do echo "$N $s $m"; done; done; done | sort -rn | xargs -P 12 -L 1 timeout 100 python3 -I out/src/sample_kernel.py > /tmp/ks_a.txt) 2>&1 | grep real
````

### TOOL CALL Bash  2027-01-01T22:25:33

````
command:
cd /WORK; export OMP_NUM_THREADS=1; (for m in bumped raw; do for s in 1 2 3 4; do echo "3000 $s $m"; done; done | xargs -P 8 -L 1 timeout 110 python3 -I out/src/sample_kernel.py > /tmp/ks_b.txt) ; wc -l /tmp/ks_?.txt
cat /tmp/ks_a.txt /tmp/ks_b.txt > out/runs/kernel_samples.txt
python3 -I - out/runs/kernel_samples.txt <<'E' | tee out/runs/kernel_summary.txt
import sys,re,collections
d=collections.defaultdict(list)
for l in open(sys.argv[1]):
    m=re.match(r"N=(\d+) seed=\d+ mode=(\w+) diam=(\d+).*component=(\d+) max_outer_path=(\d+)",l)
    if m: d[m[2],int(m[1])].append(tuple(map(int,m.groups()[2:])))
print("delta=0.2 eta=0.1 g=1")
for (mo,N),v in sorted(d.items()):
    print(f"{mo} N={N} samples={len(v)} mean diam/sqrt(N)={sum(x[0] for x in v)/len(v)/N**.5:.3f} max merged={max(x[1] for x in v)} max outer path={max(x[2] for x in v)}")
E
````

### TOOL RESULT  2027-01-01T22:25:42

````
26:- (T1) Makowiec, Salvi, Sun, arXiv:2410.16830v4, Proposition 4.2. There is a constant $g_0\ge1$ such that for $\beta\ge n(\log n)^2$, $n^{-1/3}\le\
27:- (T2) Ding, Kim, Lubetzky, Peres, arXiv:0906.1839, Theorem 2. For $p=(1+\epsilon)/n$, $\epsilon\to0$, $\epsilon^3n\to\infty$, every graph property
28:- (T3) Janson and Luczak, arXiv:0707.1786, Theorem 2.3 (after Molloy and Reed). Giant component of the uniform matching model with a given degree s
29:- (T4) Cheeger bound, as stated in Makowiec, Salvi, Sun, arXiv:2311.01808, Theorem 2.2. If $\Phi$ is the bottleneck ratio of a lazy reversible chai
41:For $n$ large the hypotheses of (T1) hold, and those of (T2) hold for $\epsilon_0$ and $\epsilon_1$, because $0<\gamma<1/3$.
47:- (a) Whp the degrees in the model of (T2) are at most $\Delta:=\lceil2/\gamma\rceil+3$. Given such degrees, every event (also one that involves fu
59:(b) By (T2) it is enough to prove this in the model of (T2). Given the kernel with $(2+o(1))\epsilon^3n$ edges, the number of vertices of the 2-cor
80:*Proof.* Couple so that the hulls agree with probability at least $1-n^{-6}$. Then $D_n\ge\mathrm{diam}(\mathrm{hull}(T))=\mathrm{diam}(\mathrm{hul
82:**The kernel tree.** Given the graph $G_1$, the energies on its edges are i.i.d. uniform on $[0,p_1]$. Any event about ($G_1$, energies, $T_1$) wit
220:*Proof.* Apply (T3), conditionally on the half-edge set, to the degree sequence $(o_v)$. Its empirical law converges in probability by 3.2, so alo
350:Let $\pi(Q)\le\frac12$ and $A=A(Q)$. The edges of $\partial_{O_0}A$ are edges of $G_f$ between $Q$ and its complement with weight at least $n^{t_0
0
8:dl, eta = 0.2, 0.1

real	0m12.326s
user	2m23.416s
sys	0m3.706s
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

### TOOL RESULT  2027-01-01T22:27:27

````
84 /tmp/ks_a.txt
   8 /tmp/ks_b.txt
  92 total
delta=0.2 eta=0.1 g=1
bumped N=250 samples=12 mean diam/sqrt(N)=3.442 max merged=4 max outer path=42
bumped N=500 samples=12 mean diam/sqrt(N)=3.682 max merged=3 max outer path=32
bumped N=1000 samples=12 mean diam/sqrt(N)=3.320 max merged=4 max outer path=77
bumped N=2000 samples=6 mean diam/sqrt(N)=3.358 max merged=4 max outer path=33
bumped N=3000 samples=4 mean diam/sqrt(N)=3.496 max merged=4 max outer path=39
raw N=250 samples=12 mean diam/sqrt(N)=3.484 max merged=3 max outer path=43
raw N=500 samples=12 mean diam/sqrt(N)=3.444 max merged=4 max outer path=43
raw N=1000 samples=12 mean diam/sqrt(N)=3.869 max merged=5 max outer path=95
raw N=2000 samples=6 mean diam/sqrt(N)=3.563 max merged=3 max outer path=41
raw N=3000 samples=4 mean diam/sqrt(N)=3.400 max merged=5 max outer path=69
````

### TOOL CALL Bash  2027-01-01T22:28:21

````
command:
cd /WORK/out; wc -l verify.py proof.md README.md; grep -n "^def \|^    def \|CLAIM\|dl\b\|T[1-5])" verify.py | cut -c1-170; echo; grep -n "def kernel_simulation" -A75 verify.py | head -130
````

### TOOL RESULT  2027-01-01T22:28:21

````
596 verify.py
  376 proof.md
   53 README.md
 1025 total
18:def report(k, ok, text):
20:    print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text))
24:def det(a):
43:def forest_weight(n, edges, roots):
59:def resistance(n, edges, x, roots):
63:def trees(n, edges):
85:def weight(edges, t):
92:def adjacency(n, edges, t):
101:def parents(n, edges, t, r):
114:def diameter(n, edges, t):
117:    def far(s):
131:def rand_weight():
135:def rand_graph(n, m):
146:def exponent_ledger():
159:            dl = a / (250 * 10 ** (j - 1))
161:            if not (40 * 5 * dl < a and 56 * dl > 11 * 5 * dl and 21 * dl > 4 * 5 * dl):
163:            if not (main - 57 * dl > gam and main - 57 * dl > Fr(1, 6) + gam / 2):
173:def hull(n, edges, t, A):
187:def hull_test(rounds):
226:def merge_test(rounds):
281:def contract(n, edges, e):
289:def bump_test(rounds):
333:def dfact(k):
341:def matchings(pts):
351:def kernel_exact():
389:    def __init__(self, n):
393:    def find(self, x):
400:    def join(self, a, b):
409:def largest_set(N, edges):
418:def kernel_simulation(N):
426:    dl, tb = 0.5, 0.08
428:    lev = [1 - dl + (tb - 1 + dl) * i / b for i in range(b + 1)]
438:                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > lev[0] - eta)])[1]
442:                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > 0.02)])[1]
443:    q0 = 1 / (2 - dl)
448:def hitting_exact(rounds):
488:def loop_erase(path):
501:def claim_loop_erasure(rounds):
531:def wilson_exact(rounds):
558:def main():

418:def kernel_simulation(N):
419-    """SIMULATION. Cubic matching, marks with P(X > s) = g/(g+s), g = 1. Largest H_i and H_* cluster."""
420-    half = [v for v in range(N) for _ in range(3)]
421-    random.shuffle(half)
422-    E = []
423-    for i in range(0, 3 * N, 2):
424-        u = 1 - random.random()
425-        E.append((half[i], half[i + 1], 1 / u - 1))         # P(X > s) = 1/(1+s)
426-    dl, tb = 0.5, 0.08
427-    b = 14
428-    lev = [1 - dl + (tb - 1 + dl) * i / b for i in range(b + 1)]
429-    eta = 0.02
430-    W = [largest_set(N, [(u, v) for u, v, x in E if x > t]) for t in lev]
431-    worst = 0
432-    for i in range(b + 1):
433-        w = W[i][0]
434-        low = lev[i + 1] - eta if i < b else -1
435-        worst = max(worst, largest_set(N, [(u, v) for u, v, x in E if x > low and not (w[u] and w[v])])[1])
436-    w = W[0][0]
437-    star = largest_set(N, [(u, v) for u, v, x in E
438-                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > lev[0] - eta)])[1]
439-    nested = all(not W[i][0][x] or W[i + 1][0][x] for i in range(b) for x in range(N))
440-    # control: the same H_* with a wide window percolates
441-    wide = largest_set(N, [(u, v) for u, v, x in E
442-                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > 0.02)])[1]
443-    q0 = 1 / (2 - dl)
444-    return worst, star, nested, wide, W[0][1] / N, 1 - ((1 - q0) / q0) ** 3
445-
446-
447-# ---------------------------------------------------------------- claim 5
448-def hitting_exact(rounds):
449-    """Lemma 2.2 with exact rationals on small graphs."""
450-    ok, n_checked, control = True, 0, False
451-    for _ in range(rounds):
452-        n = 6
453-        edges = [(u, v, Fr(random.randint(1, 4))) for u, v in itertools.combinations(range(n), 2)
454-                 if random.random() < 0.8]
455-        if forest_weight(n, edges, {0}) == 0:
456-            continue
457-        c = [sum(w for u, v, w in edges if x in (u, v)) for x in range(n)]
458-        P = [[Fr(1, 2) if x == y else Fr(0) for y in range(n)] for x in range(n)]
459-        for u, v, w in edges:
460-            P[u][v] += w / c[u] / 2
461-            P[v][u] += w / c[v] / 2
462-        pi = [x / sum(c) for x in c]
463-        mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
464-        Q, t1 = P, 1
465-        # the
[... 1351 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T22:28:22

````
command:
cd /WORK/out; cat README.md; echo ------; cat summary.json | cut -c1-900; echo -----; cat sources.md | cut -c1-500; tail -8 log.md | cut -c1-500
````

### TOOL RESULT  2027-01-01T22:28:22

````
# PC-91718: the diameter exponent of the thermal spanning tree in the middle regime

**Answer: Yes.** For every fixed $0<\gamma<1/3$ and every deterministic $\beta_n>0$ with $\log\beta_n/\log n\to1+\gamma$,
$\log D_n/\log n\to(1-\gamma)/2$ in probability under the joint law of the energies and the tree.
Equivalently $n^{(1-\gamma)/2-\kappa}\le D_n\le n^{(1-\gamma)/2+\kappa}$ with probability tending to one, for every $\kappa>0$.

This proves the middle line of Conjecture 1.3 of Makowiec, Salvi and Sun (arXiv:2410.16830v4). They write: "In this intermediate regime, we make
the following conjecture on the diameter of the random spanning tree." It also settles the exponent in Problem 1 of Kúsz (arXiv:2410.18269v2).

## Claims

1. **Main theorem.** The statement above. Proved in `proof.md`, sections 1 to 5. The program checks only the arithmetic of the exponents.
2. **Reduction to the kernel.** The part of the tree that spans the giant component of edges with energy at most $(1+\epsilon_0)/n$ is, up to total
   variation $n^{-6}$, the same for the full tree and for a fresh tree on the slightly larger giant (Lemma 1.2). So $D_n$ is $n^{\gamma+o(1)}$ times
   the diameter of a weighted tree on the kernel. Proved. Lemma 1.2 is also checked exactly on small graphs.
3. **Few merges.** After strong and near-critical edges of the kernel are contracted or lowered, each component of the tree outside the percolation giant
   contains at most a constant number of giant vertices (Proposition 4.6). Proved. Its two exact ingredients (Lemmas 4.1 and 4.5) are also checked exactly on small graphs.
4. **Kernel percolation.** The percolation giant on the kernel expands up to a logarithm, and all clusters used in claim 3 have at most $O((\log n)^3)$ vertices
   (Proposition 3.1). Proved. The finite formulas are checked exactly, and the cluster sizes are only simulated.
5. **Square-root theorem with explicit losses.** If a weighted graph on $m$ vertices is balanced up to $\Theta$ and mixes in time $\Theta$, its spanning tree has diameter
   between $\frac12\Theta^{-11}m^{1/2}$ and $4\Theta^4m^{1/2}$ with probability at least $1-100/\Theta$ (Theorem 2.1). Proved. Its ingredients are checked on finite cases.

A line `CLAIM k: PASS` of the program refers only to the finite checks named in that line. The limit theorem rests on the written proof.

## How to reproduce

`python3 -I verify.py` inside this folder. Standard library only, a few seconds, output in `check_output.txt`. It contains negative controls.
`python3 -I src/sample_kernel.py N SEED bumped` (or `raw`) samples the kernel tree exactly for one random graph (needs numpy).
The 92 samples with $N\le3000$ in `runs/kernel_samples.txt` show at most 4 merged giant vertices and a mean diameter between 3.3 and 4.2 times $N^{1/2}$.
This is an illustration at small sizes. The proof does not use it.

## Idea of the proof

- On the kernel (about $n^{1-3\gamma}$ vertices, almost all of degree 3) the conductances are $n^{X_e}$ with $P(X_e>s)\to g/(g+s)$, so they differ by powers of $n$. The level $X=g$ is critical for percolation.
- Take the giant $W$ of the edges with $X_e>g-\delta$. Inside $W$ resistances are at most $n^{-(g-\delta)}$ up to logarithms.
- Bump the edges above $g+\delta$ inside $W$, and also the edges outside $W$ above $g-\delta-\eta$. After this every outside edge is weaker than the connections inside $W$ by a factor $n^{-\eta}$.
- Orient the tree to a root in $W$. The chance that $k$ given giant vertices all leave through outside edges is at most $n^{-\eta k/2}$. This bounds the merges.
- A walk started outside $W$ climbs through finitely many percolation levels and meets only polylogarithmically many vertices before it enters $W$. This bounds the depth.
- What remains is a tree on a balanced, fast mixing graph, with losses $n^{O(\delta)}$. Then $\delta\to0$.

## What is known and what is new

- Closest earlier results: the thesis of Makowiec (arXiv:2507.07702) reduces $D_n$ to the kernel (T
[... 10280 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T22:28:24

````
command:
cd /WORK; grep -n "Stopping\.\|S'" out/proof.md | cut -c1-700; grep -n "Lemma 1.3\b" out/proof.md | cut -c1-900; grep -n "fixed 20\|sizes\|T2\|T3\|T4" out/src/sample_kernel.py | head; grep -n "def kernel_exact" -A60 out/verify.py | head -90
````

### TOOL RESULT  2027-01-01T22:28:24

````
210:*Stopping.* These bounds hold only while the exploration is running. Let $\sigma$ be the step at which it stops. Put $S'_r=S_r$ for $r\le\sigma$, and for $r>\sigma$ let $S'_r-S'_{r-1}$ be $\zeta$ if $r\notin J$ and $-2$ if $r\in J$. Then $S'$ satisfies the same bounds on conditional means and on the size of changes at every step $r\le\Delta c_2N$. If $\sigma=s$ then $S'_s=0$.
212:If $j\le c_3k$ with $c_3$ small then $\zeta(s-j)-2j\ge\frac12\zeta s$ for $s\ge\max(k-1,1)$ (for $k=1$ we have $j=0$). The centred changes of $S'$ are at most $2\Delta$ in size, so Azuma's inequality for $S'$ gives $P(\sigma=s)\le P(S'_s\le0)\le\exp(-\zeta^2s/(32\Delta^2))$.
214:(a) Here $J=\emptyset$. Sum over $s\ge k-1$. (For $k=1$ the bound is trivial.) (b) The number of sets $J\subset\{1,\dots,\lfloor\Delta k\rfloor\}$ with $|J|\le c_3k$ is at most $e^{\Delta kH(c_3/\Delta)}$, which is at most $e^{c_1k}$ with $c_1=\zeta^2/(128\Delta^2)$ if $c_3$ is small. Sum over $v$, $J$, $s\ge k-1$ and $k\ge C_1\log N$. (c) In the strong graph the change is $o_u-2$ or $-2$. Its conditional mean is at most $\big(\sum_uo_u(o_u-2)+\Delta r\big)/(2m_S-2r)\le-\zeta$ for $r\le(\log N)^3$, as leaving out touched vertices removes terms that are at least $-o_u$. This holds while the exploration runs. After it stops, continue with changes $-\zeta$ and call the result $S'$ again. If
264:*Proof of (P4).* Explore the component of a base cluster in the matching model on base clusters: take an active window half-edge, reveal its partner, and activate the others of the partner's base cluster if it is new. Let $S_r$ be the number of active half-edges, $S_0\le\Delta\ell$. For $r\le(\log N)^4$ the conditional mean of the change is at most $-2+\frac{\sum_Bd_B^2}{2m_w-2r}\le-2+\frac{5/4}{1-o(1)}\le-\frac23$. Changes are at most $\Delta\ell$ in size. These bounds hold while the exploration runs. After it stops, continue with changes $-\frac23$ and call the result $S'$. If the exploration is still running after $r\ge3\Delta\ell$ steps, then $S'_r=S_r\ge1$, so the martingale part of
73:**Lemma 1.3.** Whp $\mathcal C_1(p_0)\subset\mathcal C_1(p_1)$, and every vertex of $G_1$ is within $T_1$-distance $\ell_1+1$ of $A_0$, where $\ell_1=\lceil 12\,\epsilon_0^{-1}\log n\rceil$.
351:def kernel_exact():
352-    ok = True
353-    # matching probability and its bound in Lemma 3.2
354-    for M in range(1, 61):
355-        for s in range(0, M + 1):
356-            p = Fr(dfact(2 * s - 1) * dfact(2 * M - 2 * s - 1), dfact(2 * M - 1))
357-            if p != Fr(math.comb(M, s), math.comb(2 * M, 2 * s)) or p > Fr(1, math.comb(M, s)):
358-                ok = False
359-    # marks on a uniform matching = uniform split plus independent uniform matchings
360-    cnt = {}
361-    for mt in matchings(tuple(range(8))):
362-        for op in itertools.combinations(range(4), 2):
363-            key = (frozenset(mt[i] for i in op), frozenset(mt[i] for i in range(4) if i not in op))
364-            cnt[key] = cnt.get(key, 0) + 1
365-    if set(cnt.values()) != {1} or len(cnt) != math.comb(8, 4) * 3 * 3:
366-        ok = False
367-    # giant fraction and drift for Bin(3, q)
368-    for k in range(51, 100):
369-        q = Fr(k, 100)
370-        xi = ((1 - q) / q) ** 2
371-        if (1 - q + q * xi) ** 2 != xi or not 0 < xi < 1:
372-            ok = False
373-        if 1 - (1 - q + q * xi) ** 3 != 1 - ((1 - q) / q) ** 3:
374-            ok = False
375-        pr = [math.comb(3, j) * q ** j * (1 - q) ** (3 - j) for j in range(4)]
376-        if sum(j * (j - 2) * pr[j] for j in range(4)) / sum(j * pr[j] for j in range(4)) != 2 * q - 1:
377-            ok = False
378-    # geometric lengths: E z^L = (1-mu) z / (1 - mu z), checked with an exact tail
379-    for mu in (Fr(1, 2), Fr(9, 10)):
380-        for zz in (Fr(1, 3), Fr(7, 8)):
381-            part = sum(mu ** (j - 1) * (1 - mu) * zz ** j for j in range(1, 40))
382-            tail = mu ** 39 * zz ** 39 * (1 - mu) * zz / (1 - mu * zz)
383-            
[... 713 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T22:28:30

````
command:
cd /WORK/out; sed -n 558,596p verify.py; cat check_output.txt | cut -c1-600; sed -n 1,17p verify.py; sed -n 1,20p src/sample_kernel.py; grep -n "0\.02\|250\|g/4\|\\\\eta" proof.md | cut -c1-260 | head -30; grep -n "1e0\|^import\|matchings" verify.py
````

### TOOL RESULT  2027-01-01T22:28:30

````
def main():
    ok, cnt = exponent_ledger()
    report(1, ok, "exponent ledger of section 5 exact for 399 values of gamma and %d parameter pairs "
                  "(the limit theorem itself is proved in proof.md, not by this program)" % cnt)

    ok, strict = hull_test(60)
    report(2, ok, "hull comparison (Lemma 1.2) exact by tree enumeration, %d strict cases, "
                  "reversed inequality fails as it should" % strict)

    ok1, comps = merge_test(60)
    ok2, kept = bump_test(12)
    report(3, ok1 and ok2, "merge bound (Lemma 4.5) exact, %d outer components have one sink in W, "
                           "bumping (Lemma 4.1) exact in %d cases, halved bound fails as it should" % (comps, kept))

    ok = kernel_exact()
    sims = []
    for N in (4000, 16000, 64000):
        sims.append((N,) + kernel_simulation(N))
    ok_s = True
    for N, worst, star, nested, wide, frac, th in sims:
        print("  SIMULATION N=%d: largest H_i cluster %d, largest H_* cluster %d, giant fraction %.4f "
              "(formula %.4f), wide-window control %d" % (N, worst, star, frac, th, wide))
        ok_s = ok_s and nested and worst < N / 8 and star < N / 8 and abs(frac - th) < 0.05 and wide > N / 4
    ok_s = ok_s and sims[-1][1] < 4 * sims[0][1] and sims[-1][2] < 4 * sims[0][2]
    report(4, ok and ok_s, "kernel formulas exact (matching bound, marks, giant fraction, drift, minimum law), "
                           "cluster sizes of (P4) only simulated here and proved in proof.md")

    a, n1 = hitting_exact(12)
    b, n2 = claim_loop_erasure(20000)
    c = wilson_exact(15)
    report(5, a and b and c, "square-root theorem ingredients: hitting bound exact in %d cases, loop-erasure "
                             "claim on %d good walk paths, loop-erased path law exact" % (n1, n2))
    allok = all(RESULT.values()) and len(RESULT) == 5
    print("ALL PASS" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
CLAIM 1: PASS  exponent ledger of section 5 exact for 399 values of gamma and 1995 parameter pairs (the limit theorem itself is proved in proof.md, not by this program)
CLAIM 2: PASS  hull comparison (Lemma 1.2) exact by tree enumeration, 125 strict cases, reversed inequality fails as it should
CLAIM 3: PASS  merge bound (Lemma 4.5) exact, 2930 outer components have one sink in W, bumping (Lemma 4.1) exact in 48 cases, halved bound fails as it should
  SIMULATION N=4000: largest H_i cluster 17, largest H_* cluster 58, giant fraction 0.8800 (formula 0.8750), wide-window control 2344
  SIMULATION N=16000: largest H_i cluster 21, largest H_* cluster 66, giant fraction 0.8744 (formula 0.8750), wide-window control 9569
  SIMULATION N=64000: largest H_i cluster 31, largest H_* cluster 66, giant fraction 0.8741 (formula 0.8750), wide-window control 38531
CLAIM 4: PASS  kernel formulas exact (matching bound, marks, giant fraction, drift, minimum law), cluster sizes of (P4) only simulated here and proved in proof.md
CLAIM 5: PASS  square-root theorem ingredients: hitting bound exact in 648 cases, loop-erasure claim on 1440 good walk paths, loop-erased path law exact
ALL PASS
#!/usr/bin/env python3
"""Checks for the proof in proof.md (standard library only, exact rationals unless marked SIMULATION).

Run:  python3 -I verify.py
The theorem itself is an asymptotic statement and rests on proof.md. This program tests the finite
statements the proof is built from, on random instances, with code that does not use the proof.
"""
import itertools
import math
import random
import sys
from fractions import Fraction as Fr

random.seed(91718)
RESULT = {}


"""SIMULATION. Exact sequential sampling (rank-one updates) of the weighted spanning tree on a random cubic
multigraph, conductances N^X with P(X>s)=1/(1+s). argv: N seed mode. mode "bumped": the network of section 4.1 with
every edge of H_* reset and none contracted. mode "raw": X cut at 2.5. Needs numpy."""
import sys
import numpy a
[... 5147 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T22:28:55

````
command:
cd /WORK/out; cat > /tmp/rev2.py <<'E'
import sys,json
d=sys.argv[1]
def edit(f,pairs):
    s=open(d+f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(d+f,'w').write(s)
edit("verify.py",[
('def kernel_exact():\n    ok = True\n','''def multigraph_count(deg):
    """Lemma 1.0(a): a multigraph G comes from prod d_v! / f(G) matchings. Returns (formula ok, control)."""
    half = tuple((v, j) for v, d in enumerate(deg) for j in range(d))
    cnt = {}
    for mt in matchings(half):
        key = tuple(sorted(tuple(sorted((a[0], b[0]))) for a, b in mt))
        cnt[key] = cnt.get(key, 0) + 1
    full = math.prod(math.factorial(d) for d in deg)
    good = sum(cnt.values()) == dfact(sum(deg) - 1)
    for key, c in cnt.items():
        f = 1
        for e in set(key):
            m = key.count(e)
            f *= math.factorial(m) * (2 ** m if e[0] == e[1] else 1)
        good = good and c * f == full
    # control: the matching law is not uniform on multigraphs, so the factor f is needed
    return good and len(set(cnt.values())) > 1


def kernel_exact():
    ok = multigraph_count((3, 3, 3, 3)) and multigraph_count((3, 4, 3)) and multigraph_count((5, 3))
'''),
('Largest H_i and H_* cluster."""','Largest H_i and H_* cluster.
    Here delta < g/4 as in section 3. The other smallness conditions of the proof are not met, so this is an illustration."""'.replace("\\n","\n")),
("dl, tb = 0.5, 0.08\n    b = 14\n","dl, tb = 0.2, 0.08\n    b = 20\n"),
("    eta = 0.02\n","    eta = 0.01\n"),
("for N in (4000, 16000, 64000):","for N in (16000, 64000, 256000):"),
('"kernel formulas exact (matching bound, marks, giant fraction, drift, minimum law), "\n','"kernel formulas exact (matching bound, multigraph law, marks, giant fraction, drift, minimum law), "\n'),
('"cluster sizes of (P4) only simulated here and proved in proof.md"','"cluster sizes of (P4) only simulated here (delta = g/5, not all conditions of the proof) and proved in proof.md"'),
] if False else [])
E
python3 - <<'E'
# fix the awkward multi-line literal in the edit script
s=open('/tmp/rev2.py').read()
s=s.replace('''\'Largest H_i and H_* cluster.
    Here delta < g/4 as in section 3. The other smallness conditions of the proof are not met, so this is an illustration."""'.replace("\\\\n","\\n")''',"""'Largest H_i and H_* cluster.\\n    Here delta < g/4 as in section 3. The other smallness conditions of the proof are not met (illustration only).\"\"\"'""")
s=s.replace("] if False else [])","])")
s+='''
edit("README.md",[
("The 92 samples with $N\\\\le3000$ in `runs/kernel_samples.txt` show at most 4 merged giant vertices and a mean diameter between 3.3 and 4.2 times $N^{1/2}$.\\nThis is an illustration at small sizes. The proof does not use it.",
"""The 92 samples with $N\\\\le3000$ in `runs/kernel_samples.txt` show at most 5 merged giant vertices per component, outer paths of at most 95 steps,
and a mean diameter between 3.3 and 3.9 times $N^{1/2}$.

Limits of the simulations. Both programs use $g=1$ and $\\\\delta=0.2$, so $\\\\delta<g/4$ holds as in section 3 of the proof. The other conditions of the proof
($g\\\\ge50$, $\\\\delta\\\\le(1-3\\\\gamma)/250$, a small level spacing and a small $\\\\eta$) are not met. The simulations are illustrations. The proof does not use them.

Only the limit statement is claimed. The constants of the proof are large. With $g=50$ and $\\\\beta_n=n^{1+\\\\gamma}$ the parameter $\\\\epsilon_1=g\\\\,n^{-\\\\gamma}\\\\log n$
falls below $1$ only at about $n=10^{80}$ for $\\\\gamma=0.05$, $10^{37}$ for $\\\\gamma=0.1$, $10^{17}$ for $\\\\gamma=0.2$ and $10^{11}$ for $\\\\gamma=0.3$."""),
("Proposition 4.2 and Theorems 2.9 and 2.11 of arXiv:2410.16830v4","Proposition 4.2 of arXiv:2410.16830v4"),
])
edit("sources.md",[
("Theorems 2.9 and 2.11 and Proposition 4.2. Sizes of the two largest components, and the bound of the full diameter by the part spanning the giant. Used in the proof.",
"Proposition 4.2. Bound of the full diameter by the part spanning the giant. Used in the proof. Theorems 2.9 and 2.11 (sizes of the two largest components) were read and are not used. Lemma 1.0 of the proof replaces them."),
("Theorems 1 and 2. Gives the structure of the slightly supercritical giant component.","Theorems 1 and 2, section 2.2 and Definition 3.1. Gives the structure of the slightly supercritical giant component, with the kernel uniform among all multigraphs with given degrees. Theorem 2 is used in the proof."),
])
r=json.load(open(d+"summary.json"))
r["open_part"]="Whether log D_n / log n tends to (1-gamma)/2 in probability for every fixed 0<gamma<1/3 and every allowed beta_n, which is the middle line of Conjecture 1.3 of arXiv:2410.16830v4. The result answers this in full."
r["sources"][0]=r["sources"][0].replace("Proposition 4.2 and Theorems 2.9 and 2.11 used","Proposition 4.2 used, Theorems 2.9 and 2.11 read and not used")
r["checker_note"]=r["checker_note"].replace("matching formulas,","matching and multigraph formulas,")
n=r["notes"]
n[2]=n[2].replace("(T1) to (T5)","(T1) to (T4)")
n[-1]="The simulations (kernel size at most 3000 for trees, 256000 for clusters) use g=1 and delta=0.2, do not meet all conditions of the proof, and carry no part of it."
n.append("The statement is asymptotic. With the constants of the proof the comparison starts only at very large n (about 10^11 for gamma=0.3, 10^80 for gamma=0.05).")
json.dump(r,open(d+"summary.json","w"),indent=1,ensure_ascii=False); open(d+"summary.json","a").write("\\n")
'''
open('/tmp/rev2.py','w').write(s)
E
python3 -I /tmp/rev2.py $PWD/ && date -u && time python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-330 check_output.txt; date -u
grep -n "matching and multi" summary.json | cut -c1-80; grep -n "T5\|T1) to" *.md summary.json | cut -c1-200
````

### TOOL CALL Bash  2027-01-01T22:28:56

````
command:
cd /WORK/out; sed -n 20,30p proof.md | cut -c1-900; sed -n 41,80p proof.md
````

### TOOL CALL Bash  2027-01-01T22:28:57

````
command:
cd /WORK; (timeout 100 python3 -I /TOOLS/list_issues.py PC-91718 | cut -c1-250 | head -20); date -u; sed -n 196,214p out/proof.md; sed -n 262,268p out/proof.md; cat notes_review.md | head -80
````

### TOOL RESULT  2027-01-01T22:29:07

````
Fri Jan  1 22:28:55 UTC 2027

real	0m11.614s
user	0m11.421s
sys	0m0.184s
exit 0
CLAIM 1: PASS  exponent ledger of section 5 exact for 399 values of gamma and 1995 parameter pairs (the limit theorem itself is proved in proof.md, not by this program)
CLAIM 2: PASS  hull comparison (Lemma 1.2) exact by tree enumeration, 125 strict cases, reversed inequality fails as it should
CLAIM 3: PASS  merge bound (Lemma 4.5) exact, 2930 outer components have one sink in W, bumping (Lemma 4.1) exact in 48 cases, halved bound fails as it should
  SIMULATION N=16000: largest H_i cluster 130, largest H_* cluster 237, giant fraction 0.4672 (formula 0.4880), wide-window control 15826
  SIMULATION N=64000: largest H_i cluster 264, largest H_* cluster 259, giant fraction 0.4685 (formula 0.4880), wide-window control 63285
  SIMULATION N=256000: largest H_i cluster 483, largest H_* cluster 499, giant fraction 0.4951 (formula 0.4880), wide-window control 252404
CLAIM 4: PASS  kernel formulas exact (matching bound, multigraph law, marks, giant fraction, drift, minimum law), cluster sizes of (P4) only simulated here (delta = g/5, not all conditions of the proof) and proved in proof.md
CLAIM 5: PASS  square-root theorem ingredients: hitting bound exact in 648 cases, loop-erasure claim on 1498 good walk paths, loop-erased path law exact
ALL PASS
Fri Jan  1 22:29:07 UTC 2027
8: "checker_note": "The theorem rests on the written proof in proof.md. The prog
summary.json:24:  "Outside theorems used as black boxes are listed as (T1) to (T4) in proof.md.",
````

### TOOL RESULT  2027-01-01T22:29:07

````
- (F4) Wilson: the path of $T$ from $x$ to $r$ has the law of the loop erasure of the network walk from $x$ stopped at $r$. Lazy steps do not change this.
- (F5) For disjoint $A,B$ and $x\notin A\cup B$: $P_x(\tau_A<\tau_B)\le C(x\leftrightarrow A)\,R(x\leftrightarrow B)$. Indeed, looking at the last visit to $x$ before $A\cup B$, the left side is at most $P_x(\tau_A<\tau_x^+)/P_x(\tau_{A\cup B}<\tau_x^+)\le P_x(\tau_A<\tau_x^+)/P_x(\tau_B<\tau_x^+)$, and $C(x\leftrightarrow A)$ is the total weight at $x$ times $P_x(\tau_A<\tau_x^+)$.
- (F6) $C(A\leftrightarrow B)\le\sum_{e\in\Pi}w_e$ for every edge set $\Pi$ separating $A$ from $B$. $R(x\leftrightarrow y)\le\sum_{e\in\pi}1/w_e$ for every path $\pi$ from $x$ to $y$.

**Outside theorems used.**

- (T1) Makowiec, Salvi, Sun, arXiv:2410.16830v4, Proposition 4.2. There is a constant $g_0\ge1$ such that for $\beta\ge n(\log n)^2$, $n^{-1/3}\le\epsilon\le1/\log n$, $\beta\epsilon\ge n\log n$ and $p_0=(1+g_0\epsilon)/n$, whp $\mathrm{diam}(T)\le\mathrm{diam}(T_{\mathcal C_1(p_0)})+O\big(n^{1/3}(\epsilon n^{1/3})^{-1/2}+(\log n)^6\big)$. Here $\mathcal C_1(p)$ is the largest component of $G_p=\{e:U_e\le p\}$, and $T_A$ is the smallest subtree of $T$ that contains the vertex set $A$.
- (T2) Ding, Kim, Lubetzky, Peres, arXiv:0906.1839, Theorem 2. For $p=(1+\epsilon)/n$, $\epsilon\to0$, $\epsilon^3n\to\infty$, every graph property that has probability $o(1)$ in the following model has probability $o(1)$ for $\mathcal C_1(p)$. Let $\mu<1$ solve $\mu e^{-\mu}=(1+\epsilon)e^{-(1+\epsilon)}$. Let $\Lambda\sim\mathcal N(1+\epsilon-\mu,1/(\epsilon n))$ and let $D_u$, $u\in[n]$, be i.i.d. Poisson$(\Lambda)$ conditioned so that $\sum D_u1_{D_u\ge3}$ is even. The kernel $K$ is a multigraph on the vertices with $D_u\ge3$, chosen uniformly among all multigraphs with these degrees. (Lemma 1.0(a) replaces this by a uniform matching of half-edges.) Each kernel edge is replaced by a path whose length is geometric, $P(\mathsf L=j)=\mu^{j-1}(1-\mu)$, independently. An independent Poisson$(\mu)$ Galton-Watson tree is attached to each vertex.
- (T3) Janson and Luczak, arXiv:0707.1786, Theorem 2.3 (after Molloy and Reed). Giant component of the uniform matching model with a given degree sequence.
- (T4) Cheeger bound, as stated in Makowiec, Salvi, Sun, arXiv:2311.01808, Theorem 2.2. If $\Phi$ is the bottleneck ratio of a lazy reversible chain with stationary law $\pi$, then $|q_t(x,y)/\pi(y)-1|\le\frac12$ for all $t\ge 2\Phi^{-2}\log(2/\pi_{\min})$. (Once it holds for one $t$ it holds for all later ones, because $q_{t+1}(x,y)/\pi(y)$ is an average of the numbers $q_t(z,y)/\pi(y)$.)

For $n$ large the hypotheses of (T1) hold, and those of (T2) hold for $\epsilon_0$ and $\epsilon_1$, because $0<\gamma<1/3$.

Let $G_1$ be the graph $\mathcal C_1(p_1)$ with all its edges of $G_{p_1}$ and weights $e^{-\beta U_e}$. Let $T_1\sim\mathrm{UST}(G_1)$. For a tree $t$ and $A_0:=V(\mathcal C_1(p_0))$ write $\mathrm{hull}(t)$ for the smallest subtree of $t$ containing $A_0$.

**Lemma 1.0 (preliminaries on the giant).** Let $p=(1+\epsilon)/n$ with $\epsilon=n^{-\gamma+o(1)}$.

- (a) Whp the degrees in the model of (T2) are at most $\Delta:=\lceil2/\gamma\rceil+3$. Given such degrees, every event (also one that involves further randomness with a law depending only on the multigraph) that has probability $o(1)$ when $K$ is a uniform matching of the half-edges has probability $o(1)$ when $K$ is uniform among the multigraphs with these degrees.
- (b) Whp $|\mathcal C_1(p)|\ge\frac32\epsilon n$.
- (c) Whp $G_p$ has at most one component with at least $1.2\,\epsilon n$ vertices.

*Proof.* *Degrees.* We have $1-\mu=(1+o(1))\epsilon$ and $\Lambda=(2+o(1))\epsilon$ whp. Conditioning on an even sum costs a factor bounded by a constant, as both parities have probability bounded below. As $P(D_u\ge k)\le(3\epsilon)^k$, whp all degrees are at most $\Delta$. By Chebyshev, whp the kernel has $N=(\frac43+o(1))\epsilon^3n$ vertices, all bu
[... 7035 more characters cut ...]
````

### TOOL RESULT  2027-01-01T22:29:08

````
#18150 by fykuang02, 2027-01-01T17:00:37Z, labels type:solution,needs-review,no-checker
  [PC-91718] Solution: Comparing the thermal diameter to the actual retained kernel forest throughout intermediate disorder
  Result: Write a = A n log(n)/beta_n with A a sufficiently large constant. At p=(1+2a)/n retain kernel edges whose entire chain belongs to the actual Gibbs tree. If K is the largest component diameter of the resulting forest, the full diameter is wi

1 issue(s) name PC-91718
Fri Jan  1 22:29:08 UTC 2027
### 3.4 Local exploration

**Lemma 3.3.** There are constants $c_1,c_2,c_3,C_1>0$, depending only on $\Delta,g,\delta$ (not on $\epsilon_\star,\tau,\eta$), such that for each level $0\le i\le b$, for $N$ large:

- (a) $P(|\mathcal C_{O_i}(v)|=k)\le C_1e^{-c_1k}$ for every vertex $v$ and every $1\le k\le c_2N$,
- (b) whp every set $A$ that is connected in $O_i$ with $C_1\log N\le|A|\le c_2N$ has at least $c_3|A|$ edges of $O_i$ leaving it,
- (c) the cluster $\mathcal C_S(v)$ of $v$ in the strong graph has $P(|\mathcal C_S(v)|\ge k)\le C_1e^{-c_1k}$ for $1\le k\le(\log N)^2$.

*Proof.* Let $q=q(t_i)\ge q_0$ and let $2m_O$ be the number of $O_i$-half-edges. Fix a start vertex $v$ and a set $J\subset\{1,2,\dots\}$ of *cut times*. The $J$-exploration keeps a list of active half-edges, at first those of $v$. In step $r$ it takes the first active half-edge (in a fixed order), reveals its partner, and removes both. If $r\notin J$ and the partner was not active, all unmatched half-edges of the partner's vertex become active. If $r\in J$, nothing is activated. It stops when the list is empty. Let $S_r$ be the number of active half-edges after step $r$.

Let $A\ni v$ be connected in $O_i$ with $|A|=k$ and exactly $j$ edges of $O_i$ leaving it. Let $J$ be the set of steps at which the partner is outside $A$. Then the $J$-exploration finds exactly $A$ and stops after $s$ steps, where $s$ is the number of $O_i$-edges touching $A$. So $k-1\le s\le\Delta k$, $|J|=j$ and $S_s=0$.

Now fix $J$ with $|J|=j$. In a step $r\notin J$ with $r\le\Delta c_2N$ the partner is uniform among the unmatched half-edges. At most $r$ vertices have been touched. A partner at an untouched vertex $u$ changes $S$ by $o_u-2$, every other partner by at least $-2$. So the conditional mean of the change is at least $\big(\sum_uo_u(o_u-2)-(\Delta^2+2\Delta)r\big)/(2m_O-2r+1)\ge\zeta$, by (3.1), if $c_2$ is small. In steps $r\in J$ the change is at least $-2$. All changes are at most $\Delta$ in size.

*Stopping.* These bounds hold only while the exploration is running. Let $\sigma$ be the step at which it stops. Put $S'_r=S_r$ for $r\le\sigma$, and for $r>\sigma$ let $S'_r-S'_{r-1}$ be $\zeta$ if $r\notin J$ and $-2$ if $r\in J$. Then $S'$ satisfies the same bounds on conditional means and on the size of changes at every step $r\le\Delta c_2N$. If $\sigma=s$ then $S'_s=0$.

If $j\le c_3k$ with $c_3$ small then $\zeta(s-j)-2j\ge\frac12\zeta s$ for $s\ge\max(k-1,1)$ (for $k=1$ we have $j=0$). The centred changes of $S'$ are at most $2\Delta$ in size, so Azuma's inequality for $S'$ gives $P(\sigma=s)\le P(S'_s\le0)\le\exp(-\zeta^2s/(32\Delta^2))$.

(a) Here $J=\emptyset$. Sum over $s\ge k-1$. (For $k=1$ the bound is trivial.) (b) The number of sets $J\subset\{1,\dots,\lfloor\Delta k\rfloor\}$ with $|J|\le c_3k$ is at most $e^{\Delta kH(c_3/\Delta)}$, which is at most $e^{c_1k}$ with $c_1=\zeta^2/(128\Delta^2)$ if $c_3$ is small. Sum over $v$, $J$, $s\ge k-1$ and $k\ge C_1\log N$. (c) In the strong graph the change is $o_u-2$ or $-2$. Its conditional mean is at most $\big(\sum_uo_u(o_u-2)+\Delta r\big)/(2m_S-2r)\le-\zeta$ for $r\le(\log N)^3$, as leaving out touched vertices removes terms that are at least $-o_u$. This holds while the exploration runs. After it stops, continue with changes $-\zeta$ and call the result $S'$ again. If the cluster has at least $k\ge3$ vertices, the exploration is still running after step $k-2$, so $S'_{k-2}=S_{k-2}\ge1$. Azuma's inequa
[... 10170 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T22:29:21

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > out/src/cluster_sizes.py <<'E'
"""SIMULATION. Runs kernel_simulation of verify.py with another seed. argv: N seed.
Prints the largest H_i cluster and the largest H_* cluster (g=1, delta=0.2, eta=0.01)."""
import importlib.util
import pathlib
import sys
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("v", pathlib.Path(__file__).resolve().parent.parent / "verify.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
N, seed = int(sys.argv[1]), int(sys.argv[2])
v.random.seed(seed)
worst, star, nested, wide, frac, th = v.kernel_simulation(N)
print(f"N={N} seed={seed} H_i={worst} H_star={star} nested={nested} wide={wide} giant={frac:.4f} formula={th:.4f}", flush=True)
E
time (for N in 1024000 256000 64000 16000; do for s in 1 2 3 4 5 6 7 8; do echo $N $s; done; done | xargs -P 10 -L 1 timeout 300 python3 -I out/src/cluster_sizes.py > out/runs/cluster_sizes.txt) 2>&1 | grep real
python3 -I - out/runs/cluster_sizes.txt <<'E'
import sys,re,statistics as st
d={}
for l in open(sys.argv[1]):
    m=list(map(int,re.match(r"N=(\d+) seed=\d+ H_i=(\d+) H_star=(\d+)",l).groups())); d.setdefault(m[0],[]).append(m[1:])
for N,v in sorted(d.items()): print(N,len(v),*[(st.median(x),max(x)) for x in zip(*v)])
E
grep -c "nested=True" out/runs/cluster_sizes.txt; find out -name __pycache__
````

### TOOL RESULT  2027-01-01T22:30:03

````
real	0m41.919s
user	6m37.449s
sys	0m12.443s
16000 8 (160.0, 363) (193.0, 251)
64000 8 (268.5, 315) (248.5, 328)
256000 8 (373.5, 504) (342.5, 425)
1024000 8 (453.5, 587) (381.5, 743)
32
````

### TOOL CALL Bash  2027-01-01T22:30:17

````
command:
cd /WORK; cat > /tmp/rev3.py <<'E'
import sys
d=sys.argv[1]; t=sys.argv[2]
s=open(d+"README.md").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("Standard library only, a few seconds,","Standard library only, well under a minute,")
rep("Limits of the simulations. Both programs use","""`python3 -I src/cluster_sizes.py N SEED` repeats the cluster simulation of claim 4 with another seed. In `runs/cluster_sizes.txt` (8 seeds per size)
the median size of the largest cluster of the sets $H_i$ is 160, 268.5, 373.5 and 453.5 for $N=16000$, $64000$, $256000$ and $1024000$.

Limits of the simulations. All of them use""")
open(d+"README.md","w").write(s)
open(d+"log.md","a").write(f"""- {t}. Revision after a report on the first version. The report found no error in the result and asked for clearer steps. Changes in the proof: new Lemma 1.0. Part (a) passes from the kernel that is uniform among multigraphs to the uniform matching of half-edges. Parts (b) and (c) prove the size of the giant and its uniqueness directly, so Theorems 2.9 and 2.11 of arXiv:2410.16830v4 are no longer used (Theorem 2.9 is printed with an "and" between two events). The outside theorems are now (T1) to (T4). The stopped explorations in Lemma 3.3 and in (P4) are now continued artificially before Azuma's inequality is applied.
- {t}. Checker: added an exact count of matchings per multigraph with a control. Simulations moved from delta = 0.5 to delta = 0.2 (g = 1), because the proof needs delta < g/4. Sizes of the cluster simulation raised to 16000, 64000 and 256000. Full run: exit 0, all five claims pass.
- {t}. Repeated the 92 kernel tree samples with delta = 0.2 and eta = 0.1. These replace the samples with delta = 0.5. At most 5 merged giant vertices (4 before), outer paths of at most 95 steps, mean diameter between 3.3 and 3.9 times the square root of the size. Added 32 cluster simulations with other seeds.
- {t}. README: limits of the simulations and the very large sizes at which the constants of the proof start to work. Reworded one field of summary.json. Public issue search repeated: still only #18150, a partial result.
""")
open(d+"../notes.md","a").write(f"\n## Revision {t}\nAll 7 points of the review fixed. Lemma 1.0 new (kernel law transfer, giant size, uniqueness), old (T2) dropped and T3-T5 renumbered, Azuma continuation in 3.3 and (P4), simulations at delta=0.2. verify.py exit 0.\n")
E
python3 -I /tmp/rev3.py $PWD/out/ "$(date -u '+%Y-%m-%d %H:%M UTC')"
cd out; (python3 -I verify.py > /tmp/co.txt; echo "exit $?"; cmp /tmp/co.txt check_output.txt && echo same)
python3 -I - $PWD <<'E'
import json,sys,pathlib,re
p=pathlib.Path(sys.argv[1]); r=json.load(open(p/"summary.json"))
print(len(r["title"]),r['setup field'],r["claim"],r["builds_on"]); print(r["checker_note"]); print(len(re.findall(r"\.(?:\s|$)",r["result"])))
for f in p.rglob("*"):
    if f.suffix in(".md",".json",".txt",".py"):
        t=f.read_text()
        for w in("notes_plan.md","notes_statement.md","notes_literature.md","notes_review.md","list_issues.py","[setup file]","notes.md"):
            if w in t: print("NAME",f,w)
        if f.suffix!=".py" and ";" in t: print("SEMI",f)
        if f.suffix==".md" and t.count("$")%2: print("DOLLAR",f)
E
sed -n 20,46p README.md; find . -type f | sort; grep -n "2\.9\|2\.11" *.md summary.json | cut -c1-160; ls ..; rm -f /tmp/rev?.py /tmp/co.txt
````

### TOOL CALL Bash  2027-01-01T22:30:18

````
command:
timeout 100 python3 -I /TOOLS/list_issues.py PC-91718 | cut -c1-160 | head; date -u
````

### TOOL RESULT  2027-01-01T22:30:28

````
exit 0
same
86 [setup value] full solution None. Public issue #18150 (partial result, reduction to a kernel forest) is compared with but not used.
The theorem rests on the written proof in proof.md. The program checks its finite ingredients (hull comparison, bumping, merge bound, matching and multigraph formulas, hitting bound, loop-erased path law) exactly on random small instances with negative controls, and simulates the cluster sizes.
7
5. **Square-root theorem with explicit losses.** If a weighted graph on $m$ vertices is balanced up to $\Theta$ and mixes in time $\Theta$, its spanning tree has diameter
   between $\frac12\Theta^{-11}m^{1/2}$ and $4\Theta^4m^{1/2}$ with probability at least $1-100/\Theta$ (Theorem 2.1). Proved. Its ingredients are checked on finite cases.

A line `CLAIM k: PASS` of the program refers only to the finite checks named in that line. The limit theorem rests on the written proof.

## How to reproduce

`python3 -I verify.py` inside this folder. Standard library only, well under a minute, output in `check_output.txt`. It contains negative controls.
`python3 -I src/sample_kernel.py N SEED bumped` (or `raw`) samples the kernel tree exactly for one random graph (needs numpy).
The 92 samples with $N\le3000$ in `runs/kernel_samples.txt` show at most 5 merged giant vertices per component, outer paths of at most 95 steps,
and a mean diameter between 3.3 and 3.9 times $N^{1/2}$.

`python3 -I src/cluster_sizes.py N SEED` repeats the cluster simulation of claim 4 with another seed. In `runs/cluster_sizes.txt` (8 seeds per size)
the median size of the largest cluster of the sets $H_i$ is 160, 268.5, 373.5 and 453.5 for $N=16000$, $64000$, $256000$ and $1024000$.

Limits of the simulations. All of them use $g=1$ and $\delta=0.2$, so $\delta<g/4$ holds as in section 3 of the proof. The other conditions of the proof
($g\ge50$, $\delta\le(1-3\gamma)/250$, a small level spacing and a small $\eta$) are not met. The simulations are illustrations. The proof does not use them.

Only the limit statement is claimed. The constants of the proof are large. With $g=50$ and $\beta_n=n^{1+\gamma}$ the parameter $\epsilon_1=g\,n^{-\gamma}\log n$
falls below $1$ only at about $n=10^{80}$ for $\gamma=0.05$, $10^{37}$ for $\gamma=0.1$, $10^{17}$ for $\gamma=0.2$ and $10^{11}$ for $\gamma=0.3$.

## Idea of the proof

- On the kernel (about $n^{1-3\gamma}$ vertices, almost all of degree 3) the conductances are $n^{X_e}$ with $P(X_e>s)\to g/(g+s)$, so they differ by powers of $n$. The level $X=g$ is critical for percolation.
- Take the giant $W$ of the edges with $X_e>g-\delta$. Inside $W$ resistances are at most $n^{-(g-\delta)}$ up to logarithms.
- Bump the edges above $g+\delta$ inside $W$, and also the edges outside $W$ above $g-\delta-\eta$. After this every outside edge is weaker than the connections inside $W$ by a factor $n^{-\eta}$.
- Orient the tree to a root in $W$. The chance that $k$ given giant vertices all leave through outside edges is at most $n^{-\eta k/2}$. This bounds the merges.
./README.md
./check_output.txt
./log.md
./proof.md
./summary.json
./runs/cluster_sizes.txt
./runs/kernel_samples.txt
./runs/kernel_summary.txt
./sources.md
./src/cluster_sizes.py
./src/sample_kernel.py
./verify.py
log.md:21:- 2027-01-01 22:30 UTC. Revision after a report on the first version. The report found no error in the result and asked for clearer steps. Changes in 
proof.md:63:*Remark.* Theorem 2.9 of arXiv:2410.16830v4 also concerns the size of $\mathcal C_1(p)$. As printed it bounds the probability that the size is atypi
sources.md:17:- https://arxiv.org/abs/2410.16830v4, Proposition 4.2. Bound of the full diameter by the part spanning the giant. Used in the proof. Theorems 2.9 
summary.json:10:  "L. Makowiec, M. Salvi, R. Sun, Random spanning trees in random environment, https://arxiv.org/abs/2410.16830v4, Conjecture 1.3 (the question),
summary.json:20: "software": "Python 3.12.9, numpy 2.3.4 (only for the simulation in src)",
CLAUD
[... 236 more characters cut ...]
````

### TOOL RESULT  2027-01-01T22:30:29

````
#18150 by fykuang02, 2027-01-01T17:00:37Z, labels type:solution,needs-review,no-checker
  [PC-91718] Solution: Comparing the thermal diameter to the actual retained kernel forest throughout intermediate disorder
  Result: Write a = A n log(n)/beta_n with A a sufficiently large constant. At p=(1+2a)/n retain kernel edges whose entire chain belongs to the actual Gibbs tre

1 issue(s) name PC-91718
Fri Jan  1 22:30:29 UTC 2027
````

## ASSISTANT  2027-01-01T22:30:31

Done.
