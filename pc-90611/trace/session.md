# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90611. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T11:03:13 to 2026-12-23T11:46:08.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T11:03:13

[Instruction text removed. It starts the work on PC-90611 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T11:03:15

````
command:
date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -c 9000; python3 -I /TOOLS/list_issues.py PC-90611 | head -40

description:
Look at folder, plan and public issues
````

### TOOL CALL Bash  2026-12-23T11:03:16

````
command:
head -c 14000 notes_statement.md; echo; echo =======; head -c 14000 notes_literature.md

description:
Read the brief and prior work
````

### TOOL RESULT  2026-12-23T11:03:16

````
Wed Dec 23 11:03:16 UTC 2026
.:
total 76
drwxrwxr-x   6 user user  4096 Dec 23 11:03 .
drwxrwxr-x 154 user user  4096 Dec 23 10:55 ..
-rw-rw-r--   1 user user  6482 Dec 23 10:59 notes_statement.md
drwxrwxr-x   6 user user  4096 Dec 23 11:01 dl
drwxrwxr-x   2 user user  4096 Dec 23 10:55 input
drwxrwxr-x   2 user user  4096 Dec 23 10:59 out
-rw-rw-r--   1 user user  4545 Dec 23 10:59 notes_plan.md
-rw-rw-r--   1 user user  7843 Dec 23 11:03 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 10:58 work

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 23 10:55 .
drwxrwxr-x 6 user user 4096 Dec 23 11:03 ..
-rw-rw-r-- 1 user user  870 Dec 23 10:55 accepted_results.json
-rw-rw-r-- 1 user user 7541 Dec 23 10:55 problem.json
-rw-rw-r-- 1 user user 1022 Dec 23 10:55 proposal_comments.md
-rw-rw-r-- 1 user user 5895 Dec 23 10:55 proposal_issue.md
-rw-rw-r-- 1 user user  815 Dec 23 10:55 related_index.md
-rw-rw-r-- 1 user user 5702 Dec 23 10:55 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 10:59 .
drwxrwxr-x 6 user user 4096 Dec 23 11:03 ..
-rw-rw-r-- 1 user user 1006 Dec 23 11:03 log.md
-rw-rw-r-- 1 user user 1422 Dec 23 11:03 sources.md
   64   752  4545 notes_plan.md
   85  1144  6482 notes_statement.md
  122  1349  7843 notes_literature.md
  271  3245 18870 total
[setup line removed]

## Main target
Prove Flammant's Conjecture 2.2 for every finite graph: D(eps) -> 0, with any uniform rate.
A disproof would also settle it, but the heuristics below point to "true", probably with a rate of order sqrt(eps).

The odds are low. The conjecture implies theta(p_c)=0 on Z^d, and its author tried several extensions of the planar
proof without success.

[section on alternative targets removed]

## The bar (with sources)
- Flammant, arXiv:2609.03492, Theorem 2.3: failure <= 2 sqrt(eps), planar, o and B on the outer face. A search of the
  text for "sharp" and "optimal" found no statement about optimality of the rate.
- Public issue #5228 (accepted): with open witnesses of length at most k,
  eps (T/k)^k <= D_k <= min{1, 3 eps [1+16k(1+T)]^k}, T=log(1/eps). Optimising its lower bound over k gives about
  eps^(1-1/e) = eps^0.632 (my calculation), wh
[... 3123 more characters cut ...]
````

### TOOL RESULT  2026-12-23T11:03:16

````
# Brief for PC-90611

## 1. Exact statement
G=(V,E) is any finite undirected multigraph without loops. Origin o in V, boundary B subset of V. Each edge is open
independently with the same p in (0,1). C_b = {o <-> b} (length zero allowed). H = union of C_b over b in B.
For each b there is an event A_b, which may use the whole configuration and shared extra randomness, such that
f_b(x)=P(A_b | omega=x) is nondecreasing in each edge and P(A_b) >= 1-eps. No independence is assumed.
D(eps) = sup P( for all b: not C_b or not A_b | H ), over all choices with P(H)>0.
**Question:** prove or disprove D(eps) -> 0 as eps -> 0. Any uniform rate suffices.
A disproof needs a fixed delta>0 and instances with eps_j -> 0 and failure >= delta. Beating one rate at one eps does
not settle it. There is no checking program (verification: expert).

## 2. Useful reduction (own, elementary)
Given the f_b, the worst coupling uses one shared uniform variable. Then failure given omega is the minimum of
1-f_b(omega) over reached b. For deterministic events, fix a bad set Bad inside H. The smallest valid failure events are
  D_b = { omega : omega <= omega' for some omega' in Bad with o<->b in omega' }  (decreasing).
So the question is whether max_b P(D_b) <= eps forces P(Bad)/P(H) to be small, uniformly.

## 3. Fallback 1: D(eps) >= sqrt(eps) on trees (derived, limit step to be written out)
Tree: binary tree of depth n, root o, p=1/2. Hang a path of m extra edges at each leaf. B = the 2^n path ends.
A_b = {some b' != b in B is joined to the tree path from o to b by open edges off that path}. This is increasing.
Let s_0=2^-m, x_i=s_(i-1)/2, s_i=1-(1-x_i)^2. Then s_n=P(H). The n side branches of a path are independent, so
  eps_n = P(not A_b) = prod_{i=1..n} (1-x_i), the same for every b.
On H, failure is exactly "one boundary vertex is reached", because reached b, b' certify each other. Hence
  D_n = P(N=1)/P(H) = prod (1-x_i)/(1-x_i/2),   D_n/sqrt(eps_n) = prod sqrt(1-x_i)/(1-x_i/2).
Each factor is 1-O(x_i^2). With s_0 small, sum x_i diverges in n (so eps_n -> 0) while sum x_i^2 = O(s_0), since
s_i - s_(i-1) = -x_i^2. So the ratio tends to 1 as m grows, uniformly in n. The steps of eps_n are fine
(factor 1-x_i, x_i <= 2^-(m+1)), and D is nondecreasing in eps, so every eps in (0,1) is approximated from below.
This gives D(eps) >= sqrt(eps) for all 0<eps<1.
The trees are planar with o and B on the outer face, so Theorem 2.3 applies: sqrt(eps) <= D_planar(eps) <= 2 sqrt(eps).

Numbers (floating point recursion):
| m | n | eps | D | D/sqrt(eps) |
|---|---|---|---|---|
| 0 | 99 | 0.00100 | 0.026594 | 0.8412 |
| 4 | 1941 | 0.00100 | 0.031379 | 0.9923 |
| 8 | 31339 | 0.00100 | 0.031608 | 0.9995 |
| 12 | 501705 | 0.00100 | 0.031622 | 0.99997 |
With m=0 the ratio tends to about 0.8372. Direct enumeration for m=0 agrees with the recursion:
n=2 gives eps=0.3125, D=0.512821. n=3 gives eps=0.217285, D=0.420655.

## 4. Fallback 2: cluster-local events, every graph (proof sketch)
Assume f_b(omega)=F_b(C_b) with F_b increasing in the cluster C_b of b. For a cluster C set
F(C)=max of F_b(C) over b in C and B (0 if there is none). F is increasing. On H, every reached b has C_b=C_o, so
P(failure | omega) <= min over reached b of (1-F_b(C_o)) = 1-F(C_o), for any coupling. Jorritsma's Theorem 1 with FKG
(his Eq. (3)) gives E[F(C_o) 1_H] >= P(H) min_b E F(C_b) >= P(H)(1-eps). So failure <= eps.
Check before use: his convention for "cluster" (vertex set, or vertex set with edge states) and the case o in B.
This does not cover the star example: "another edge at o is open" is not a function of the cluster of b.

## 5. Notes on the main target
- Direct random-path attempt fails. In arXiv:2612.24674, given the random path Gamma=gamma, the edges off gamma have
  density proportional to 2^(b') (Lemmas 1 and 2 there), where b' counts open clusters off gamma that meet gamma but
  not A. For a general decreasing event D, the tilted probability is not bounded by a function of P(D). Example
[... 10333 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T11:03:20

````
command:
cat out/log.md out/sources.md; cat input/problem.json | head -c 7600; echo; cat input/proposal_comments.md; ls -R dl | head -40; ls work /PAPERS | grep -E '2609.03492|2612.24674|2612.12949|tree'

description:
Read problem, comments, logs
````

### TOOL RESULT  2026-12-23T11:03:20

````
# Log
- 2026-12-23T10:55Z Read the problem, its proposal and the earlier accepted result. Opened the main sources.
- 2026-12-23T10:57Z Tested the critical binary tree. Recursion and direct enumeration agree at depths 2 and 3. The ratio D/sqrt(eps) tends to about 0.837.
- 2026-12-23T10:57Z Dead end: arXiv:2610.30063 could not be converted to text, so it was not read.
- 2026-12-23T10:58Z Hung paths at the leaves. The ratio D/sqrt(eps) rises to 0.99997, which suggests D(eps) >= sqrt(eps).
- 2026-12-23T10:59Z Preparation finished: attempt, with two fallback statements.
- 2026-12-23T11:03Z Prior-work search finished. The lower bound sqrt(eps) on trees is already public in a stronger, exact form (Badalov, Figshare 35203975, Theorem 1). The cluster-local bound is a one-line corollary of Jorritsma, Eq. (3). The general conjecture is still stated as open (Shmalo, Zenodo 25481735, 21 December 2026).
- 2026-12-23T11:03Z Dead end: Marchal's 1998 paper on tree percolation could not be read from the download.
# Sources opened
- https://arxiv.org/abs/2609.03492 : Flammant. Conjecture 2.2, Theorem 2.3 (planar bound 2 sqrt(eps)), Proposition 2.5, remarks on the general case.
- https://arxiv.org/abs/2612.12949 : Jorritsma. Theorem 1 and Eqs. (1), (3) for increasing cluster functions.
- https://arxiv.org/abs/2612.24674 : Theorem 2 (cube-root path inequality), its proof, and the remark on the optimal exponent.
- https://arxiv.org/abs/2610.10502 : abstract and theorem list only.
- https://arxiv.org/abs/2610.26419 : abstract only.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/5228 : earlier accepted result, read from a local copy of the issue text.
- https://doi.org/10.6084/m9.figshare.35203975.v1 : Badalov. Theorem 1, exact worst conditional failure for outer-face planar graphs and trees.
- https://zenodo.org/records/25481735 : Shmalo. Theorems 1 and 2 (independent and short connections), and the list of open problems.
- https://zenodo.org/records/25143778 : Demin. Path comparison theorem and the sharpness example on critical binary trees (from the supplement).
- https://arxiv.org/abs/2610.30063 : Gouéré. Section 1, Theorems 1 and 2 on cluster functions.
- https://arxiv.org/abs/2610.10502 : Blanc-Renaudie. Theorem 1 read in full (statement only).
- https://arxiv.org/abs/2401.12397 : Kozma and Nitzan. Abstract and headings only.
- https://arxiv.org/abs/2608.23661 : abstract and headings only.
{
 "id": "PC-090611",
 "no": 90611,
 "title": "A uniform bound on missed boundary events in bond percolation",
 "summary": "If an open cluster reaches the boundary, how likely is it to miss every boundary vertex whose associated event occurs? Let $G=(V,E)$ be any finite undirected graph without loops. Parallel edges are allowed and counted separately.",
 "statement": "If an open cluster reaches the boundary, how likely is it to miss every boundary vertex whose associated event occurs?\n\nLet $G=(V,E)$ be any finite undirected graph without loops. Parallel edges are allowed and counted separately. Choose an origin $o\\in V$ and any set $B\\subseteq V$ called the boundary. Open each edge independently with the same probability $`0<p<1`$, writing $\\omega$ for the resulting bit vector. Let $C_b$ be the event that an open path joins $o$ to $b$, allowing a path of length zero. Set $`H=\\bigcup_{b\\in B} C_b`$.\n\nFor each $b\\in B$, specify an event $A_b$. It can depend on the entire edge configuration and on additional randomness shared with other events. Require that\n\n```math\nf_b(x)=\\Pr(A_b\\mid \\omega=x)\n```\n\nis nondecreasing in each edge bit and that $\\Pr(A_b)\\ge 1-\\varepsilon$ for every $b$. No independence between the $A_b$ is assumed.\n\nFor $`0<\\varepsilon<1`$, define the worst conditional probability of missing every successful vertex by\n\n```math\nD(\\varepsilon)=\\sup\n\\Pr\\!\\left(\\bigcap_{b\\in B}(C_b^c\\cup A_b^c)\\,\\middle|\\,H\\right),\n```\n\nwhere the supremum includes all the choices above with $`\\Pr(H)>0`$, including
[... 7392 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T11:03:20

````
command:
sed -n '60,300p' /PAPERS/2609.03492.txt | cut -c1-1500

description:
Read Flammant statement sections
````

### TOOL RESULT  2026-12-23T11:03:20

````
percolation configuration, then the open cluster of the origin is very
unlikely to avoid all boundary vertices whose associated event occurs.

The motivation for this conjecture comes from critical percolation.
The conjecture has the following consequence: it implies
$\theta(p_{c})=0$ for Bernoulli bond percolation on $\mathbb{Z}^{d}$,
that is, critical Bernoulli bond percolation on $\mathbb{Z}^{d}$ has no
infinite cluster almost surely, for every $d\geq 2$.

After the first version of this paper was completed, we became aware
of the related work of Kozma and Nitzan [ 4 ] .
They formulated a high-probability connectivity conjecture for percolation
on graphs and proved that it implies $\theta(p_{c})=0$ on $\mathbb{Z}^{d}$.
Our conjecture implies the finite constant-parameter version of their
Conjecture 3, from which the general version follows by standard
approximation arguments. Their Theorem 6 then yields $\theta(p_{c})=0$
on $\mathbb{Z}^{d}$; see Theorem 2.4 . We nevertheless
intend to include our own proof in a subsequent version. Although the
two arguments are close at the conceptual level, their implementations
differ in several respects, and including our argument will also make
the paper self-contained.

While the general conjecture remains open, we prove it here for finite
planar graphs under a geometric assumption on the origin and the
boundary, with the explicit bound $1-2\sqrt{\varepsilon}$. The proof
combines a left-first depth-first exploration with geometric properties
specific to the planar setting and a partial version of the classical
FKG inequality [ 3 , 1 ] , adapted to monotonicity up to
a stopping time.

The specific form of the connectivity events is essential. Indeed, we
give a counterexample showing that the analogous statement fails if
these events are replaced by arbitrary increasing events.

The remainder of the paper is organized as follows. Section 2 introduces
the framework, states the general conjecture and the planar theorem, and
derives its implication for critical percolation on $\mathbb{Z}^{d}$.
Section 3 is devoted to the proof of Theorem 2.3 .
Section 4 contains further remarks on the general conjecture and
discusses possible extensions of the planar argument. The appendix
contains the proof of the partial FKG proposition.

#### Use of artificial intelligence.

Artificial intelligence tools were used during the preparation of this
paper as an aid for mathematical discussion, for checking some arguments,
and for improving the exposition and wording of the manuscript. However, it was not used to generate the mathematical content: the mathematical content of the paper, including the statements, proofs, and mathematical developments, is the author’s own work.

## 2 General framework, conjecture and main results

Throughout the paper, let $G=(V,E)$ be a finite undirected loopless
multigraph. Parallel edges are allowed and are regarded as distinct
elements of $E$. We distinguish a vertex $o\in V$, called the origin , and a subset of vertices $B\subseteq V$, called the boundary . Let $p\in(0,1)$ be a fixed parameter.

Let $(\Omega,\mathcal{F},\mathbb{P})$ be a probability space. We consider a random percolation configuration

$\pi=(\pi_{e})_{e\in E}\in\{0,1\}^{E},$

where the random variables $(\pi_{e})_{e\in E}$ are independent Bernoulli random variables with parameter $p$. Thus, for each edge $e\in E$, the edge $e$ is open when $\pi_{e}=1$ and closed when $\pi_{e}=0$. A deterministic percolation configuration will be denoted by $\omega\in\{0,1\}^{E}$. The probability space may contain additional randomness besides the percolation configuration $\pi$, as the events appearing below are not assumed to be measurable with respect to $\pi$.

Whenever $X$ is a random variable measurable with respect to
$\sigma(\pi)$, we regard $X$ as a function of the percolation
configuration and write $X(\omega)$ for its value when $\pi=\omega$.

The degenerate cases $p\in\{0,1\}$ are excluded only to avoid immateria
[... 9656 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T11:03:21

````
command:
sed -n '300,460p;760,910p' /PAPERS/2609.03492.txt | cut -c1-1500

description:
Read Flammant planar proof and discussion
````

### TOOL RESULT  2026-12-23T11:03:21

````
The proposition shows that the connectivity structure in Conjecture 2.2 is essential.

## 3 Proof of Theorem 2.3

For the remainder of this section, fix a parameter $p\in(0,1)$, $\varepsilon>0$ and a family $(E_{b})_{b\in B}$ of events that are increasing with respect to the percolation configuration and satisfy $\mathbb{P}[E_{b}]\geq 1-\varepsilon$ for every $b\in B$.

### 3.1 Geometric setup and left-first DFS

Throughout this section, we assume that $G$ is planar and fix a planar
embedding of $G$. Replacing $G$ by the connected component containing
$o$, and $B$ by its intersection with this component, we may assume
without loss of generality that $G$ is connected. By hypothesis, the
origin $o$ and every vertex of $B$ lie on the boundary of the outer
face. Since the conclusion is immediate when $o\in B$, we assume for
convenience throughout this section that $o\notin B$.

We emphasize that $B$ is not assumed to contain all the vertices on
the boundary of the outer face. Apart from the assumptions above, it is
an arbitrary subset of these vertices.

Choose once and for all an occurrence of $o$ in the clockwise boundary
walk of the outer face. Starting from this occurrence, traverse the
outer-face boundary clockwise. If a vertex of $B$ is encountered
several times during the traversal, only its first occurrence is
retained. This defines a linear order on the vertices of $B$, in which
every vertex appears exactly once
(see Figure 1 ). We refer to this order as the
boundary order .

For $b,b^{\prime}\in B$, we say that $b^{\prime}$ lies strictly to the right of $b$ if $b^{\prime}$
occurs after $b$ in the boundary order.

Figure 1:
Clockwise order of the boundary vertices. The outer-face boundary is
traversed clockwise starting from the fixed occurrence of the origin
$o$, with the initial step indicated by the thick arrow. Boundary
vertices are numbered according to their first encounter along this
traversal.

We now define the depth-first search used throughout the proof. The
exploration starts at the origin $o$. The edges incident to $o$ are
taken in clockwise order, beginning with the edge traversed immediately
after the chosen occurrence of $o$ in the outer-face boundary walk
(see Figure 2 ).

Suppose that the exploration reaches a vertex $v$ through an edge $e$.
The remaining edges incident to $v$ are taken in clockwise order,
beginning with the edge immediately to the left of $e$
(see Figure 3 ).

If the next edge in this order leads to a previously discovered vertex,
it is skipped. Otherwise, the edge is explored, meaning that its state
is revealed. If the edge is closed, the exploration does not cross it.
If the edge is open, its other endpoint is declared discovered and the
exploration continues recursively from that vertex.

When all the edges incident to the current vertex have been treated,
the exploration backtracks according to the usual depth-first search
rule. We refer to the resulting exploration procedure as the
left-first depth-first search , or left-first DFS .

Time is indexed by the number of explored edges. Thus, exploring an
edge increases time by one, whereas skipping an edge leading to a
previously discovered vertex does not increase time.

An example of a left-first DFS exploration is shown in
Figure 4 .

Figure 2:
Local ordering of the edges incident to the origin. The labels indicate the order in which these edges are considered by the left-first DFS.

Figure 3:
Local ordering of the remaining edges incident to the current vertex. The labels indicate the order in which these edges are considered by the left-first DFS.

Figure 4:
Example of a left-first DFS exploration. Explored edges are shown in bold; closed edges are additionally marked with a cross, while unexplored edges are shown as dotted lines. The labels indicate the order in which edges are explored.

The open edges through which new vertices are discovered form a tree
rooted at $o$, which we call the DFS exploration tree .

For every time $t
[... 11444 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T11:04:22

````
command:
sed -n '14,330p' /PAPERS/2612.12949.txt | cut -c1-1800

description:
Read Jorritsma paper
````

### TOOL RESULT  2026-12-23T11:04:22

````
Note: University of Oxford, Department of Statistics. Email: [email redacted]

###### Abstract

We give a proof of the pre-FKG Kozma–Nitzan inequality, which implies $\theta(p_{c})=0$ for bond percolation on $\mathbb{Z}^{d}$, $d\geq 3$. We rely on an exploration process that reveals a cluster at each step, tracking discovered vertex weights. The proof avoids the matrix, covariance, and cone formalisms from previous expositions, and also works for the random-cluster model with $q\!\geq\!1$.

## 1 Introduction

Let $G=(V,E)$ be a finite graph on which we consider bond percolation. Each edge $e$ is open independently with probability $p_{e}\in(0,1)$. Write $x\leftrightarrow y$ when $x$ and $y$ are connected by an open path. The post-FKG Kozma–Nitzan inequality [ 7 ] asserts that, for $A\subseteq V$ and $s,t\in V$,

$\mathbb{P}(s\leftrightarrow A,\ s\leftrightarrow t)\geq\mathbb{P}(s\leftrightarrow A)\ \min_{a\in A}\mathbb{P}(a\leftrightarrow t).\vskip-2.0pt$

(1)

Kozma and Nitzan [ 7 ] showed that their conjectured inequality implies $\theta(p_{c})=0$ for Bernoulli bond percolation on $\mathbb{Z}^{d}$, $d\geq 3$. The conjecture has since been proved by AI systems [ 3 , 8 , 9 ] .

For $A=\{a\}$, the inequality follows immediately from FKG. For larger sets $A$, one would like to explore a connection from $s$ to $A$ and then continue towards $t$ from the vertex reached. However, the exploration towards $A$ may have revealed closed edges that would otherwise help us connect to $t$, so we cannot simply lower bound the probability of continuing to $t$ by $\min_{a\in A}\mathbb{P}(a\leftrightarrow t)$.

We prove a stronger inequality than ( 1 ) that compares the cluster statistics at $s$ and at a suitable vertex of $A$. It was first proved by AI in [ 3 ] .
We write $C_{s}$ for the open cluster of $s$ and call a function $F$ of clusters increasing if $C\subseteq C^{\prime}$ implies $F(C)\leq F(C^{\prime})$. As usual, $\mathbb{E}[Y;B]=\mathbb{E}[Y\mathbf{1}_{B}]$ denotes an expectation restricted to an event $B$.

###### Theorem 1 (Pre-FKG Kozma–Nitzan inequality) .

Let $A\subseteq V$, $s\in V$, and let $F$ be an increasing function of clusters. If $a\in A$ minimizes $\mathbb{E}[F(C_{v})]$ over $v\in A$, then

$\mathbb{E}[F(C_{s});s\leftrightarrow A]\geq\mathbb{E}[F(C_{a});s\leftrightarrow A].$

(2)

The same connection event occurs on both sides; only the considered cluster changes provided $a\not\leftrightarrow s$. Choosing $a\in A$ to minimize $\mathbb{P}(a\leftrightarrow t)$, Theorem 1 and applying FKG give

$\mathbb{P}(s\leftrightarrow t,\ s\leftrightarrow A)\geq\mathbb{P}(a\leftrightarrow t,\ s\leftrightarrow A)\geq\mathbb{P}(a\leftrightarrow t)\ \mathbb{P}(s\leftrightarrow A)=\min_{a^{\prime}\in A}\mathbb{P}(a^{\prime}\leftrightarrow t)\ \mathbb{P}(s\leftrightarrow A).$

Background and contribution. This note grew out of a reading group at Oxford during Michaelmas term 2026, studying the expositions by Blanc-Renaudie [ 1 ] and Gouéré [ 4 ] .
We develop the proof step by step through cluster exploration, naturally leading to the weights appearing in [ 4 ] (characterized further in Section 4 ) and to the key ingredients of the earlier proofs.

We decompose the fluctuation of $\mathbf{1}_{\{s\leftrightarrow A\}}$ into contributions from successively explored clusters. Requiring these contributions to have mean zero determines the weights uniquely, and we show that this centering condition is necessary and sufficient for a clusterwise correlation inequality. We avoid the matrix, covariance and cone formalisms of earlier proofs, but are still led to the same lemmas as in [ 1 , 4 ] . These lemmas use the Off method, among others to analyse the transition operator of a Markov chain introduced by van den Berg, Häggström and Kahn [ 10 ] .
Theorem 1 , previously shown in [ 1 ] using an operator-theoretic approach (not contained in [ 4 ] ), follows naturally from the clusterwise correlation inequality. As in [ 1 ] , our approach extends verb
[... 15625 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T11:04:23

````
command:
sed -n '60,285p' /PAPERS/2612.24674.txt | cut -c1-1800

description:
Read cube-root path inequality proof
````

### TOOL RESULT  2026-12-23T11:04:23

````
<persisted-output>
Output too large (52.1KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
$\mathbb{P}_{p_{c}}[0\longleftrightarrow x]\leq C^{\prime}(1+\|x\|)^{-2\alpha}\qquad\textup{and}\qquad\mathbb{P}_{p_{c}}[|\mathcal{C}_{0}|\geq v]\leq C^{\prime}v^{-\alpha/(d-\alpha)}.$

In particular, $\mathbb{E}_{p_{c}}\big[|\mathcal{C}_{0}|^{s}\big]<\infty$ for every $s<\alpha/(d-\alpha)$.

In the other direction, the work of Aizenman and Barsky [ AB87 ] gives $\mathbb{P}_{p_{c}}[|\mathcal{C}_{0}|\geq v]\geq cv^{-1/2}$ for all $v\geq 1$ (see also [ Hut21 , Remark 2.7] ).

Our main tool is an inequality for bond percolation on an arbitrary finite graph $G=(V,E)$, possibly with parallel edges. Each edge $e$ is open with probability $p_{e}\in[0,1]$, independently, and $\mathbb{P}$ denotes the law. For $o\in V$ and $A\subseteq V\setminus\{o\}$, set

$\mathcal{P}(o,A)\coloneqq\{\text{self-avoiding paths }\gamma=(x_{0},\dots,x_{l}):x_{0}=o,\ x_{l}\in A,\text{ and }x_{i}\notin A\text{ for }i<l\}.$

In connection events stated below, $\gamma$ stands for its set of vertices.

###### Theorem 2 .

Let $o\in V$ and $A\subseteq V\setminus\{o\}$ with $\mathbb{P}[o\longleftrightarrow A]>0$, and let $T\subseteq V$. Then

(2)

...
</persisted-output>
````

### TOOL CALL Bash  2026-12-23T11:04:27

````
command:
sed -n '72,215p' /PAPERS/2612.24674.txt | cut -c1-1500 | head -c 24000

description:
Read Theorem 2 and Lemmas proof
````

### TOOL RESULT  2026-12-23T11:04:27

````
###### Theorem 2 .

Let $o\in V$ and $A\subseteq V\setminus\{o\}$ with $\mathbb{P}[o\longleftrightarrow A]>0$, and let $T\subseteq V$. Then

(2)

$\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\mathbb{P}[o\mathchoice{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 2.625pt\kern-4.45831pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 1.875pt\kern-3.95834pt$ $\hss}{\longleftrightarrow}}}T\mid o\longleftrightarrow A]\leq\Big(\max_{\gamma\in\mathcal{P}(o,A)}\mathbb{P}[\gamma\mathchoice{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 2.625pt\kern-4.45831pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 1.875pt\kern-3.95834pt$ $\hss}{\longleftrightarrow}}}T]\Big)^{1/3}.$

The maximum in ( 2 ) is over fixed paths, which need not be open. Every $\gamma\in\mathcal{P}(o,A)$ ends in $A$, so ( 2 ) implies

(3)

$\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\mathbb{P}[o\mathchoice{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 2.625pt\kern-4.45831pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 1.875pt\kern-3.95834pt$ $\hss}{\longleftrightarrow}}}T\mid o\longleftrightarrow A]\leq\Big(\max_{a\in A}\mathbb{P}[a\mathchoice{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 2.625pt\kern-4.45831pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 1.875pt\kern-3.95834pt$ $\hss}{\longleftrightarrow}}}T]\Big)^{1/3},$

a cube-root version of the inequality

(4)

$\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\mathbb{P}[o\mathchoice{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 2.625pt\kern-4.45831pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 1.875pt\kern-3.95834pt$ $\hss}{\longleftrightarrow}}}T\mid o\longleftrightarrow A]\leq\max_{a\in A}\mathbb{P}[a\mathchoice{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 2.625pt\kern-4.45831pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 1.875pt\kern-3.95834pt$ $\hss}{\longleftrightarrow}}}T].$

Inequality ( 4 ) strengthens a conjecture of Kozma and Nitzan [ KN24 , Conjecture 1] , which van den Berg and van Engelenburg considered independently (see [ KN24 ] ). It is implicit in [ Led26 , Section 3.4] , explicit in [ CC26 ] , and stated for general $T$ in [ Ope26 , Proposition 2.1] ; see also [ Gou26 , Theorem 1] for $T=\{t\}$, and [ BR26 , Theorem 1] or [ Jor26 , Theorem 1] combined with the FKG inequality [ Har60 , FKG71 ] . Even ( 3 ) implies the hypothesis [ KN24 , Conjecture 3] of the reduction of Kozma and Nitzan: if $t\in V$, $\delta\in(0,1)$, $\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\mathbb{P}[o\mathchoice{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0pt{\kern 3.75pt\kern-5.27776pt$ $\hss}{\longleftrightarrow}}}{\mathrel{\hbox to0.0
[... 19972 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T11:04:28

````
command:
sed -n '80,300p' dl/zenodo/src/explore.tex | head -c 100; grep -n "path comparison\|begin{theorem}\|begin{lemma}\|begin{proposition}" dl/zenodo/src/*.tex | head -60; sed -n '145,175p' dl/zenodo/src/main.tex

description:
Find Demin path comparison theorem
````

### TOOL RESULT  2026-12-23T11:04:28

````
For the point case work for now under the \emph{unconditioned} law.
Every deterministic path to $\bddl/zenodo/src/direction.tex:18:\begin{lemma}\label{list}
dl/zenodo/src/explore.tex:3:\begin{proposition}\label{criterion}
dl/zenodo/src/layers.tex:9:\begin{proposition}\label{deficit}
dl/zenodo/src/local.tex:10:\begin{proposition}\label{unique}
dl/zenodo/src/main.tex:100:\begin{theorem}\label{mainbound}
dl/zenodo/src/main.tex:153:\begin{theorem}[Path comparison]\label{paths}
dl/zenodo/src/routes.tex:9:\begin{lemma}\label{gridlemma}
dl/zenodo/src/separation.tex:76:\begin{lemma}\label{protected}
dl/zenodo/src/upgrade.tex:18:\begin{lemma}\label{merge}
independent bonds of arbitrary probabilities in $[0,1]$. For a
deterministic simple path $\Gamma$ let $u_T(\Gamma)$ be the probability
in a fresh sample that $T$ fails to reach the vertex set of $\Gamma$.
In this test we may force the path open, including its endpoints for
sites. In particular a test already succeeds if $\Gamma$ meets $T$.
A path may consist of one vertex. All probabilities outside these
tests use the original parameters.

\begin{theorem}[Path comparison]\label{paths}
Suppose $S,A,T$ are vertex sets and $\PP(S\conn A)>0$. If
$u_T(\Gamma)\le\eta\in[0,1]$ for every deterministic simple path from $S$ to
$A$, then
\begin{equation}\label{paththm}
 \PP(S\ncon T\mid S\conn A)\le
              \frac{K}{K+\log(1/\eta)} ,
\end{equation}
with $K=8$ for sites and $K=4$ for bonds. For bonds with $A$ a
singleton one may take $K=2$. The right side is zero at $\eta=0$.
It suffices to test paths stopped at first entering $A$.
\end{theorem}

One may use the larger miss probabilities with all path bits sampled
ordinarily. For the last assertion of the theorem, truncating a path
can only increase its miss probability. The tests are separate for
each prescribed path. No assertion of simultaneous success over all
paths is involved.

\input{background}
\input{separation}
\input{paths}
\input{direction}
````

### TOOL CALL Bash  2026-12-23T11:08:08

````
command:
mkdir -p out/src out/runs; cat > work/feas.py <<'E'
# LP: is there an exploration + selector with one-step monotone weights? minimise slack C: allow g1_b >= g0_b - slack, minimise total slack
import sys, itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def solve(n,P,B,verbose=False):
    # vertices 0..n-1, o=0, P[(i,j)] prob ; B set (0 not in B)
    nv=[0]; rowsE=[];rowsU=[];slacks=[]
    def new(k=1):
        a=nv[0]; nv[0]+=k; return a
    pr=lambda i,j: P.get((min(i,j),max(i,j)),0)
    B=frozenset(B); cnt=[0]
    def node(S,T,R,m,g):
        # m var idx, g dict b->var. T: dict v-> frozenset revealed closed
        cnt[0]+=1
        opts=[]
        # can still reach unreached B?
        # component check
        reach=set(S);ch=True
        while ch:
            ch=False
            for v in range(n):
                if v in reach: continue
                for u in reach:
                    if pr(u,v)>0 and not(u in S and u in T.get(v,())):
                        reach.add(v);ch=True;break
        for b in list(g):
            if b not in reach:
                rowsE.append(([(g[b],1)],0))
        live=[b for b in g if b in reach]
        if not live: return
        for v in range(n):
            if v in S: continue
            q=1
            for u in S:
                if u not in T.get(v,()): q*=1-pr(u,v)
            if q<1: opts.append((v,1-q))
        ms=[];parts={b:[] for b in live}
        for v,q in opts:
            me=new(); ms.append((me,1))
            g1={b:new() for b in live}; g0={b:new() for b in live}
            for b in live:
                parts[b]+= [(g1[b],q),(g0[b],1-q)]
                s=new(); slacks.append((s,1.0))
                rowsU.append(([(g0[b],1),(g1[b],-1),(s,-1)],0))
            T0=dict(T);T0[v]=frozenset(S)
            node(S,T0,R,me,g0)
            T1={w:c for w,c in T.items() if w!=v}
            if v in live:
                tot=[(g1[b],1) for b in live]+[(me,-1)]
                (rowsU if R else rowsE).append((tot,0))
                node(S|{v},T1,True,me,{b:g1[b] for b in live if b!=v})
            else: node(S|{v},T1,R,me,g1)
        rowsE.append((ms+[(m,-1)],0))
        for b in live: rowsE.append((parts[b]+[(g[b],-1)],0))
    m=new(); g={b:new() for b in B}
    rowsE.append(([(m,1)],1))
    node(frozenset([0]),{},False,m,g)
    def mat(rows):
        r=[];c=[];d=[];h=[]
        for i,(l,rhs) in enumerate(rows):
            for a,x in l: r.append(i);c.append(a);d.append(x)
            h.append(rhs)
        return coo_matrix((d,(r,c)),shape=(len(rows),nv[0])).tocsr(),h
    c=np.zeros(nv[0])
    for s,w in slacks:c[s]=w
    A,b=mat(rowsE);U,u=mat(rowsU)
    r=linprog(c,A_ub=U,b_ub=u,A_eq=A,b_eq=b,method='highs')
    return r.status,(r.fun if r.status==0 else None),nv[0],[r.x[g[b]] for b in sorted(B)] if r.status==0 else None
if __name__=="__main__":
    K4={e:.5 for e in itertools.combinations(range(4),2)}
    print('star3',solve(4,{(0,1):.5,(0,2):.5,(0,3):.5},[1,2,3]))
    print('K4',solve(4,K4,[1,2,3]))
    print('K4 .2',solve(4,{e:.2 for e in K4},[1,2,3]))
    print('K23 like: o-u,o-v ; u,v-b1..3',solve(6,{**{(0,1):.5,(0,2):.5},**{(i,j):.5 for i in(1,2) for j in(3,4,5)}},[3,4,5]))
E
PY=/TOOLS/python3; $PY -c "import scipy,sys;print(scipy.__version__,sys.version)"; time timeout 600 $PY -I work/feas.py

description:
LP test for monotone exploration selector on small graphs

timeout:
600000
````

### TOOL RESULT  2026-12-23T11:08:09

````
1.18.1 3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
star3 (0, 0.0, 214, [np.float64(0.125), np.float64(0.25), np.float64(0.5)])
K4 (0, 0.0, 814, [np.float64(0.1875), np.float64(0.6250000000000001), np.float64(0.06249999999999989)])
K4 .2 (0, 0.0, 814, [np.float64(0.25759999999999994), np.float64(0.14848), np.float64(0.08192000000000002)])
K23 like: o-u,o-v ; u,v-b1..3 (0, 0.0, 22738, [np.float64(0.28125), np.float64(0.24869791666666666), np.float64(0.15364583333333334)])

real	0m0.855s
user	0m1.279s
sys	0m0.171s
````

### TOOL CALL Bash  2026-12-23T11:08:18

````
command:
cat > work/feas_rand.py <<'E'
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from feas import solve
random.seed(int(sys.argv[2]));n=int(sys.argv[3]);dens=float(sys.argv[4]);t0=time.time();T=float(sys.argv[5])
worst=0;k=0
while time.time()-t0<T:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99,random.random()]) for e in itertools.combinations(range(n),2) if random.random()<dens}
    nb=random.randint(2,n-1);B=random.sample(range(1,n),nb)
    try: r=solve(n,P,B)
    except Exception as ex: print('err',ex);continue
    if r[1] is None: print('status',r[0]);continue
    k+=1
    if r[1]>1e-7:
        worst=max(worst,r[1]);print('SLACK',r[1],n,B,P,r[2],flush=True)
print('done',n,k,'worst',worst)
E
cd work; PY=/TOOLS/python3; export OMP_NUM_THREADS=1
(timeout 280 $PY -I feas_rand.py $PWD 1 4 1.0 100 > r1.log 2>&1 &
timeout 280 $PY -I feas_rand.py $PWD 2 5 0.6 200 > r2.log 2>&1 &
timeout 280 $PY -I feas_rand.py $PWD 3 5 0.8 200 > r3.log 2>&1 &
timeout 280 $PY -I feas_rand.py $PWD 4 6 0.5 200 > r4.log 2>&1 & wait); for i in 1 2 3 4; do echo == $i; grep -c SLACK r$i.log; tail -n 4 r$i.log | cut -c1-600; done

description:
Randomised feasibility test on small graphs

timeout:
400000
````

### TOOL RESULT  2026-12-23T11:12:20

````
== 1
0
done 4 14224 worst 0
== 2
0
done 5 7590 worst 0
== 3
0
done 5 1960 worst 0
== 4
0
done 6 119 worst 0
````

### TOOL CALL Bash  2026-12-23T11:12:54

````
command:
sed -e 's/def solve(n,P,B,verbose=False):/def solve(n,P,B,obj=None,slack=True):/' -e 's/    for s,w in slacks:c\[s\]=w/    if obj is not None:\n        for b in B:c[g[b]]=-obj[b]\n    else:\n        for s,w in slacks:c[s]=w\n    ub=[None]*0/' -e "s/A_eq=A,b_eq=b,method='highs')/A_eq=A,b_eq=b,method='highs',bounds=[(0,0 if (obj is not None and i in SL) else None) for i in range(nv[0])])/" -e "s/    r=linprog/    SL=set(s for s,_ in slacks)\n    r=linprog/" feas.py > feas2.py
cat > kn.py <<'E'
import sys,random,itertools
sys.path.insert(0,sys.argv[1])
import numpy as np
from feas2 import solve
def parts(n,P):
    es=[e for e in P if P[e]>0]; out={}
    for bits in itertools.product((0,1),repeat=len(es)):
        w=1;l=list(range(n))
        for x,e in zip(bits,es):
            w*=P[e] if x else 1-P[e]
            if x:
                a,b=l[e[0]],l[e[1]]
                if a!=b:l=[min(a,b) if y in(a,b) else y for y in l]
        out[tuple(l)]=out.get(tuple(l),0)+w
    return out
def verts(n,P,B):
    pt=parts(n,P);V=[]
    for o in itertools.permutations(B):
        k=len(o);M=np.zeros((k,k));h=np.zeros(k)
        for l,w in pt.items():
            for r in range(k):
                if any(l[o[j]]==l[o[r]] for j in range(r)):continue
                if l[0]==l[o[r]]:h[r]+=w
                for j in range(r,k):
                    if l[o[j]]==l[o[r]]:M[r,j]+=w
        g=np.linalg.solve(M,h);d=dict(zip(o,g));V.append([d[b] for b in sorted(B)])
    return np.array(V)
if __name__=="__main__":
    random.seed(int(sys.argv[2]));n=int(sys.argv[3]);dens=float(sys.argv[4]);import time;t0=time.time();k=0;bad=0
    while time.time()-t0<50:
        P={e:random.choice([.1,.3,.5,.7,.9]) for e in itertools.combinations(range(n),2) if random.random()<dens}
        B=sorted(random.sample(range(1,n),random.randint(2,n-1)));V=verts(n,P,B)
        for _ in range(3):
            c={b:random.gauss(0,1) for b in B}
            r=solve(n,P,B,obj=c);
            if r[0]!=0: print('status',r[0]);continue
            kn=max([email redacted]([c[b] for b in B]));k+=1
            if abs(kn+r[1])>1e-6:
                bad+=1
                if bad<=6: print('KN',round(kn,6),'Gam',round(-r[1],6),B,P,[round(c[b],3) for b in B],flush=True)
    print('tests',k,'differ',bad)
E
PY=/TOOLS/python3; for a in "1 4 1" "2 5 .6" "3 4 .8" "4 5 .8"; do timeout 100 $PY -I kn.py $PWD $a > k${a%% *}.log 2>&1 & done; wait; tail -n 8 k?.log | cut -c1-330

description:
Compare achievable weights with KN polytope

timeout:
200000
````

### TOOL RESULT  2026-12-23T11:13:47

````
[1]   Done                    timeout 100 $PY -I kn.py $PWD $a > k${a%% *}.log 2>&1
[3]-  Done                    timeout 100 $PY -I kn.py $PWD $a > k${a%% *}.log 2>&1
[2]-  Done                    timeout 100 $PY -I kn.py $PWD $a > k${a%% *}.log 2>&1
[4]+  Done                    timeout 100 $PY -I kn.py $PWD $a > k${a%% *}.log 2>&1
==> k1.log <==
KN 0.772812 Gam 1.502157 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.3, (1, 3): 0.1, (2, 3): 0.7} [-0.184, 1.79, -0.39]
KN 0.061767 Gam 0.158228 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.3, (1, 3): 0.1, (2, 3): 0.7} [-0.252, -0.087, 0.194]
KN 0.532584 Gam 0.946191 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.3, (1, 3): 0.1, (2, 3): 0.7} [-0.08, -0.11, 1.118]
KN -1.113288 Gam -1.037716 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.9, (1, 2): 0.3, (1, 3): 0.7, (2, 3): 0.1} [-1.034, -1.103, -1.165]
KN 1.965702 Gam 2.045673 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.9, (1, 2): 0.3, (1, 3): 0.7, (2, 3): 0.1} [-0.474, 1.579, 2.132]
KN -0.485198 Gam -0.128837 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.9, (1, 2): 0.3, (1, 3): 0.7, (2, 3): 0.1} [-1.642, -2.614, -0.013]
tests 6180 differ 6180

==> k2.log <==
KN -0.131766 Gam -0.061427 [1, 2, 3, 4] {(0, 3): 0.1, (0, 4): 0.3, (1, 4): 0.9, (2, 3): 0.1, (2, 4): 0.3} [-2.151, -0.028, 0.656, -0.689]
KN 0.164797 Gam 0.448511 [1, 2, 3, 4] {(0, 3): 0.1, (0, 4): 0.3, (1, 4): 0.9, (2, 3): 0.1, (2, 4): 0.3} [1.986, -0.907, -1.841, 0.959]
KN 0.189833 Gam 0.19441 [1, 2, 3, 4] {(0, 3): 0.1, (0, 4): 0.3, (1, 4): 0.9, (2, 3): 0.1, (2, 4): 0.3} [0.32, 0.537, 0.076, 0.619]
KN -1.018491 Gam -0.356746 [3, 4] {(0, 1): 0.9, (0, 2): 0.9, (0, 4): 0.7, (3, 4): 0.7} [-0.104, -1.455]
KN -0.242799 Gam -0.056475 [1, 2, 3, 4] {(0, 3): 0.7, (0, 4): 0.9, (1, 3): 0.3} [1.509, -0.414, -1.207, -0.032]
KN 0.444312 Gam 0.550429 [1, 2, 3, 4] {(0, 3): 0.7, (0, 4): 0.9, (1, 3): 0.3} [-0.773, -1.084, -0.259, 0.632]
tests 1278 differ 1151

==> k3.log <==
KN -0.452391 Gam -0.334834 [1, 2] {(0, 1): 0.9, (0, 2): 0.9, (0, 3): 0.9, (1, 2): 0.1, (2, 3): 0.9} [-1.221, -0.322]
KN 0.787892 Gam 1.15139 [1, 2] {(0, 1): 0.9, (0, 2): 0.9, (0, 3): 0.9, (1, 2): 0.1, (2, 3): 0.9} [-1.586, 1.196]
KN 0.494973 Gam 0.560916 [1, 2] {(0, 1): 0.9, (0, 2): 0.9, (0, 3): 0.9, (1, 2): 0.1, (2, 3): 0.9} [0.065, 0.57]
KN -0.090998 Gam -0.060536 [1, 2, 3] {(0, 2): 0.1, (0, 3): 0.1, (1, 2): 0.9, (1, 3): 0.1} [-1.419, 1.102, -2.202]
KN 0.007031 Gam 0.057037 [1, 2, 3] {(0, 2): 0.1, (0, 3): 0.1, (1, 2): 0.9, (1, 3): 0.1} [0.799, 0.328, -0.312]
KN 0.151543 Gam 0.156209 [1, 2, 3] {(0, 2): 0.1, (0, 3): 0.1, (1, 2): 0.9, (1, 3): 0.1} [0.459, 0.527, 1.045]
tests 9846 differ 9197

==> k4.log <==
KN -0.512283 Gam -0.256178 [1, 2, 4] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.1, (0, 4): 0.9, (1, 4): 0.3, (2, 3): 0.5, (2, 4): 0.3} [0.204, -0.623, -0.516]
KN -1.388153 Gam 0.106589 [1, 2, 4] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.1, (0, 4): 0.9, (1, 4): 0.3, (2, 3): 0.5, (2, 4): 0.3} [1.306, -0.223, -1.951]
KN -0.886287 Gam -0.181056 [1, 2, 4] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.1, (0, 4): 0.9, (1, 4): 0.3, (2, 3): 0.5, (2, 4): 0.3} [0.311, -0.291, -1.174]
KN 0.006023 Gam 0.099628 [2, 3] {(0, 1): 0.3, (0, 2): 0.5, (0, 3): 0.9, (1, 2): 0.5, (1, 3): 0.5, (2, 3): 0.7, (2, 4): 0.5, (3, 4): 0.3} [-0.921, 0.114]
KN 1.13019 Gam 1.276588 [2, 3] {(0, 1): 0.3, (0, 2): 0.5, (0, 3): 0.9, (1, 2): 0.5, (1, 3): 0.5, (2, 3): 0.7, (2, 4): 0.5, (3, 4): 0.3} [-0.275, 1.344]
KN -0.135883 Gam 0.337042 [2, 3] {(0, 1): 0.3, (0, 2): 0.5, (0, 3): 0.9, (1, 2): 0.5, (1, 3): 0.5, (2, 3): 0.7, (2, 4): 0.5, (3, 4): 0.3} [0.403, -0.235]
tests 315 differ 312
````

### TOOL CALL Bash  2026-12-23T11:14:06

````
command:
cat > mx.py <<'E'
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from feas2 import solve
from kn import parts
random.seed(int(sys.argv[2]));n=int(sys.argv[3]);dens=float(sys.argv[4]);t0=time.time();k=0;bad=0
while time.time()-t0<40:
    P={e:random.choice([.1,.3,.5,.7,.9]) for e in itertools.combinations(range(n),2) if random.random()<dens}
    B=sorted(random.sample(range(1,n),random.randint(2,n-1)));pt=parts(n,P)
    c={b:random.choice([random.gauss(0,1),10**random.uniform(-1,2)]) for b in B}
    r=solve(n,P,B,obj=c)
    if r[0]!=0: print('status',r[0]);continue
    m=sum(w*max([c[b] for b in B if l[b]==l[0]] or [0]) for l,w in pt.items());k+=1
    if abs(m+r[1])>1e-6*max(1,abs(m)):
        bad+=1
        if bad<=4: print('MAX',round(m,6),'Gam',round(-r[1],6),B,P,[round(c[b],3) for b in B],flush=True)
print('tests',k,'differ',bad)
E
PY=/TOOLS/python3; for a in "1 4 1" "2 5 .6" "3 4 .7" "4 5 .8"; do timeout 100 $PY -I mx.py $PWD $a > m${a%% *}.log 2>&1 & done; wait; tail -qn 5 m?.log | cut -c1-330

description:
Test whether highest-priority reached vertex selector is achievable

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:14:46

````
[1]   Done                    timeout 100 $PY -I mx.py $PWD $a > m${a%% *}.log 2>&1
[2]   Done                    timeout 100 $PY -I mx.py $PWD $a > m${a%% *}.log 2>&1
[3]-  Done                    timeout 100 $PY -I mx.py $PWD $a > m${a%% *}.log 2>&1
[4]+  Done                    timeout 100 $PY -I mx.py $PWD $a > m${a%% *}.log 2>&1
MAX 1.533286 Gam 1.530741 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.3, (1, 3): 0.1, (2, 3): 0.7} [-0.184, 1.79, 0.107]
MAX 14.363496 Gam 14.337845 [1, 2, 3] {(0, 1): 0.7, (0, 2): 0.9, (0, 3): 0.7, (1, 2): 0.9, (1, 3): 0.3, (2, 3): 0.7} [0.361, 14.603, 0.619]
MAX 34.524565 Gam 34.463777 [1, 2, 3] {(0, 1): 0.9, (0, 2): 0.7, (0, 3): 0.9, (1, 2): 0.1, (1, 3): 0.7, (2, 3): 0.3} [21.644, 0.446, 35.067]
MAX 14.316668 Gam 14.275897 [1, 2, 3] {(0, 1): 0.5, (0, 2): 0.1, (0, 3): 0.3, (1, 2): 0.1, (1, 3): 0.5, (2, 3): 0.3} [12.82, 1.444, 24.469]
tests 4933 differ 1102
MAX 11.237237 Gam 11.233849 [1, 2, 3, 4] {(0, 3): 0.1, (0, 4): 0.3, (1, 4): 0.9, (2, 3): 0.1, (2, 4): 0.3} [41.03, 2.481, 0.878, -0.575]
MAX 1.382688 Gam 1.382108 [1, 2, 3, 4] {(0, 2): 0.1, (0, 3): 0.1, (1, 2): 0.1, (1, 3): 0.9, (2, 4): 0.7, (3, 4): 0.7} [9.605, 0.122, 0.241, 2.889]
MAX 26.647893 Gam 26.629599 [1, 3, 4] {(0, 2): 0.5, (0, 3): 0.7, (0, 4): 0.5, (1, 2): 0.1, (1, 4): 0.7, (2, 3): 0.9, (3, 4): 0.1} [0.222, 1.497, 46.034]
MAX 26.173301 Gam 26.172599 [1, 3, 4] {(0, 1): 0.9, (0, 2): 0.3, (0, 3): 0.7, (0, 4): 0.9, (1, 2): 0.9, (1, 3): 0.3, (1, 4): 0.3, (2, 3): 0.5, (3, 4): 0.3} [26.866, 3.392, 0.664]
tests 1054 differ 255
MAX 80.219313 Gam 80.193772 [1, 2, 3] {(0, 1): 0.9, (0, 2): 0.1, (0, 3): 0.7, (1, 2): 0.1, (1, 3): 0.3, (2, 3): 0.7} [1.36, -2.144, 98.975]
MAX 0.268884 Gam 0.268427 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.1, (1, 3): 0.5, (2, 3): 0.1} [2.406, -0.589, 3.32]
MAX 0.610115 Gam 0.609368 [1, 2, 3] {(0, 1): 0.3, (0, 3): 0.5, (1, 2): 0.9, (1, 3): 0.7} [0.151, 1.142, 0.317]
MAX 9.595374 Gam 9.50175 [1, 2, 3] {(0, 1): 0.9, (0, 2): 0.5, (0, 3): 0.7, (1, 2): 0.3, (2, 3): 0.3} [1.62, 0.204, 12.199]
tests 9748 differ 1026
MAX 2.260719 Gam 2.259722 [1, 2, 4] {(0, 3): 0.1, (0, 4): 0.3, (1, 3): 0.5, (1, 4): 0.3, (2, 3): 0.1, (2, 4): 0.7, (3, 4): 0.5} [0.094, 0.271, 6.6]
MAX 1.586556 Gam 1.511816 [1, 2, 3] {(0, 1): 0.5, (0, 3): 0.9, (0, 4): 0.7, (1, 2): 0.3, (1, 3): 0.3, (1, 4): 0.7, (2, 3): 0.7, (2, 4): 0.7} [-0.021, 1.784, 0.204]
MAX 10.37479 Gam 10.294049 [1, 2, 3, 4] {(0, 1): 0.1, (0, 3): 0.7, (0, 4): 0.7, (1, 3): 0.1, (1, 4): 0.3, (2, 3): 0.5, (2, 4): 0.7} [22.543, -1.169, 4.813, -0.461]
MAX 7.500046 Gam 7.460888 [1, 3, 4] {(0, 1): 0.9, (0, 2): 0.7, (0, 4): 0.7, (1, 3): 0.7, (1, 4): 0.1, (2, 3): 0.9, (2, 4): 0.9, (3, 4): 0.5} [-0.941, 7.793, 6.478]
tests 223 differ 79
````

### TOOL CALL Bash  2026-12-23T11:17:01

````
command:
cat > last.py <<'E'
# all adaptive explorations with b*=last discovered; set of achievable monotone vectors (exact rationals)
import sys,random,itertools,time
from fractions import Fraction as Fr
def run(n,P,B,mode,cap=4000):
    pr=lambda i,j:P.get((min(i,j),max(i,j)),0)
    B=sorted(B);ix={b:i for i,b in enumerate(B)};memo={}
    class Cap(Exception):pass
    # state: stack(tuple of vertices in discovery order), closed set of (u,v), last (b or None)
    def rec(stk,closed,last,live):
        # live: dfs active stack
        key=(frozenset(stk) if mode=='any' else stk,closed,last,live if mode=='dfs' else 0)
        if key in memo:return memo[key]
        S=set(stk);opts=[]
        if mode=='dfs':
            l=list(live)
            while l:
                u=l[-1];o=[(u,v) for v in range(n) if v not in S and pr(u,v)>0 and (u,v) not in closed]
                if o: opts=o;break
                l.pop()
            live=tuple(l)
        else:
            opts=[(u,v) for u in S for v in range(n) if v not in S and pr(u,v)>0 and (u,v) not in closed]
        if not opts:
            r={tuple(Fr(int(b==last)) for b in B)};memo[key]=r;return r
        out=set()
        for u,v in opts:
            p=pr(u,v)
            z=rec(stk,closed|{(u,v)},last,live)
            if not z: continue
            c1=frozenset(c for c in closed if c[1]!=v)
            nl=v if v in ix else last
            o=rec(stk+(v,),c1,nl,live+(v,))
            for a in o:
                for b in z:
                    if all(a[i]>=b[i] for i,bb in enumerate(B) if bb not in S):
                        out.add(tuple(p*x+(1-p)*y for x,y in zip(a,b)))
            if len(out)>cap: raise Cap
        memo[key]=out;return out
    try:return len(rec((0,),frozenset(),None,(0,)))
    except Cap:return -1
if __name__=="__main__":
    random.seed(int(sys.argv[1]));n=int(sys.argv[2]);dens=float(sys.argv[3]);mode=sys.argv[4];t0=time.time();k=c=0;bad=0
    while time.time()-t0<45:
        P={e:Fr(random.choice([1,3,5,7,9]),10) for e in itertools.combinations(range(n),2) if random.random()<dens}
        B=random.sample(range(1,n),random.randint(2,n-1));r=run(n,P,B,mode);k+=1
        if r==-1:c+=1
        if r==0:
            bad+=1
            if bad<4:print('NONE',B,{e:float(x) for e,x in P.items()},flush=True)
    print(mode,n,'tests',k,'capped',c,'none',bad)
E
for a in "1 4 1 dfs" "2 5 .6 dfs" "3 4 1 any" "4 5 .55 any" "5 5 .8 dfs"; do timeout 110 python3 -I last.py $a > l${a%% *}.log 2>&1 & done; wait; tail -qn 4 l?.log | cut -c1-300

description:
Test last-discovered selector with DFS or arbitrary exploration

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:18:52

````
[1]   Done                    timeout 110 python3 -I last.py $a > l${a%% *}.log 2>&1
[2]   Done                    timeout 110 python3 -I last.py $a > l${a%% *}.log 2>&1
[3]   Done                    timeout 110 python3 -I last.py $a > l${a%% *}.log 2>&1
[4]-  Exit 124                timeout 110 python3 -I last.py $a > l${a%% *}.log 2>&1
[5]+  Done                    timeout 110 python3 -I last.py $a > l${a%% *}.log 2>&1
NONE [3, 1, 2] {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.3, (1, 3): 0.1, (2, 3): 0.7}
NONE [3, 1] {(0, 1): 0.3, (0, 2): 0.1, (0, 3): 0.1, (1, 2): 0.9, (1, 3): 0.7, (2, 3): 0.7}
NONE [1, 2] {(0, 1): 0.7, (0, 2): 0.5, (0, 3): 0.3, (1, 2): 0.5, (1, 3): 0.7, (2, 3): 0.9}
dfs 4 tests 21917 capped 0 none 16293
NONE [2, 4, 3, 1] {(0, 1): 0.1, (0, 3): 0.5, (1, 2): 0.9, (1, 3): 0.3, (1, 4): 0.1, (2, 3): 0.3, (2, 4): 0.9, (3, 4): 0.9}
NONE [4, 2, 1] {(0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.9, (1, 3): 0.5, (2, 3): 0.5, (3, 4): 0.7}
NONE [3, 4, 2] {(0, 1): 0.3, (0, 2): 0.7, (0, 4): 0.1, (1, 3): 0.7, (1, 4): 0.1, (2, 3): 0.9}
dfs 5 tests 3069 capped 10 none 1226
NONE [3, 2] {(0, 1): 0.9, (0, 2): 0.9, (0, 3): 0.9, (1, 2): 0.1, (1, 3): 0.7, (2, 3): 0.3}
NONE [1, 3, 2] {(0, 1): 0.1, (0, 2): 0.5, (0, 3): 0.7, (1, 2): 0.7, (1, 3): 0.9, (2, 3): 0.3}
NONE [2, 1] {(0, 1): 0.5, (0, 2): 0.7, (0, 3): 0.5, (1, 2): 0.7, (1, 3): 0.9, (2, 3): 0.9}
any 4 tests 19415 capped 0 none 14246
NONE [3, 4, 1, 2] {(0, 2): 0.5, (0, 3): 0.5, (0, 4): 0.9, (1, 2): 0.7, (1, 3): 0.3, (1, 4): 0.5, (2, 3): 0.9, (3, 4): 0.5}
NONE [4, 2, 1, 3] {(0, 1): 0.5, (0, 2): 0.3, (0, 3): 0.5, (1, 2): 0.1, (1, 3): 0.5, (1, 4): 0.7, (2, 4): 0.3, (3, 4): 0.3}
NONE [2, 4, 3] {(0, 1): 0.5, (0, 4): 0.5, (1, 2): 0.3, (1, 4): 0.9, (2, 4): 0.9, (3, 4): 0.7}
NONE [2, 4, 1] {(0, 1): 0.5, (0, 2): 0.9, (0, 3): 0.7, (0, 4): 0.3, (1, 2): 0.3, (1, 3): 0.7, (2, 3): 0.1, (2, 4): 0.1, (3, 4): 0.7}
NONE [1, 3, 2] {(0, 1): 0.3, (0, 2): 0.5, (0, 3): 0.9, (0, 4): 0.9, (1, 2): 0.5, (1, 3): 0.5, (2, 3): 0.5, (2, 4): 0.7, (3, 4): 0.1}
NONE [2, 1, 4] {(0, 1): 0.9, (0, 2): 0.5, (0, 3): 0.7, (0, 4): 0.1, (1, 3): 0.3, (1, 4): 0.9, (2, 4): 0.7, (3, 4): 0.7}
dfs 5 tests 979 capped 16 none 718
````

### TOOL CALL Bash  2026-12-23T11:19:40

````
command:
cat > dom.py <<'E'
# D: for c>=0 phi_{G, o~x}(c) >= phi_G(c) ?  glue = add sure edge (0,x), x not in B
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from feas2 import solve
random.seed(int(sys.argv[2]));n=int(sys.argv[3]);dens=float(sys.argv[4]);t0=time.time();k=0;bad=0
def glue(P,x):
    Q={}
    for (i,j),p in P.items():
        i2=0 if i==x else i;j2=0 if j==x else j
        if i2==j2: continue
        e=(min(i2,j2),max(i2,j2));Q[e]=1-(1-Q.get(e,0))*(1-p)
    return Q
while time.time()-t0<45:
    P={e:random.choice([.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(n),2) if random.random()<dens}
    x=n-1;B=sorted(random.sample(range(1,n-1),random.randint(2,n-2)))
    c={b:random.random()**3 for b in B}
    a=solve(n,P,B,obj=c);b=solve(n,glue(P,x),B,obj=c);k+=1
    if a[0] or b[0]: print('status',a[0],b[0]);continue
    if -b[1]<-a[1]-1e-7:
        bad+=1
        if bad<4:print('VIOL',-a[1],-b[1],B,P,c,flush=True)
print('tests',k,'viol',bad)
E
PY=/TOOLS/python3; for a in "1 4 1" "2 5 .6" "3 5 .8" "4 5 .7" "5 6 .45"; do timeout 110 $PY -I dom.py $PWD $a > d${a%% *}.log 2>&1 & done; wait; tail -qn 4 d?.log | cut -c1-400

description:
Test gluing monotonicity of the weight sets

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:20:27

````
[1]   Done                    timeout 110 $PY -I dom.py $PWD $a > d${a%% *}.log 2>&1
[2]   Done                    timeout 110 $PY -I dom.py $PWD $a > d${a%% *}.log 2>&1
[3]   Done                    timeout 110 $PY -I dom.py $PWD $a > d${a%% *}.log 2>&1
[4]-  Done                    timeout 110 $PY -I dom.py $PWD $a > d${a%% *}.log 2>&1
[5]+  Done                    timeout 110 $PY -I dom.py $PWD $a > d${a%% *}.log 2>&1
tests 4743 viol 0
VIOL 0.060761960432317436 0.060082210217732364 [1, 2, 3] {(0, 2): 0.99, (0, 3): 0.7, (0, 4): 0.99, (1, 3): 0.3, (1, 4): 0.5, (2, 4): 0.3, (3, 4): 0.7} {1: 0.08364104563445557, 2: 0.03656846516751011, 3: 0.011448946280371308}
VIOL 0.868066854586139 0.8454427356078981 [1, 2, 3] {(0, 3): 0.99, (1, 2): 0.1, (1, 3): 0.9, (2, 4): 0.5, (3, 4): 0.9} {1: 0.9291835555382975, 2: 0.7676876077416296, 3: 0.09631513735890097}
VIOL 0.1375267624512404 0.13573257247802492 [1, 2, 3] {(0, 1): 0.99, (0, 2): 0.7, (0, 4): 0.5, (1, 2): 0.1, (1, 3): 0.1, (1, 4): 0.99, (2, 3): 0.7} {1: 0.03899238482913187, 2: 0.002955046480547651, 3: 0.2239426765442563}
tests 1093 viol 14
VIOL 0.30243913456286947 0.30222667146454246 [1, 2, 3] {(0, 1): 0.99, (0, 2): 0.3, (0, 3): 0.9, (0, 4): 0.1, (1, 3): 0.9, (1, 4): 0.7, (2, 3): 0.7, (2, 4): 0.9, (3, 4): 0.3} {1: 0.12120169444272624, 2: 0.01716976317353064, 3: 0.3035203121245955}
VIOL 0.18430367538247208 0.17845214922514813 [1, 2, 3] {(0, 1): 0.9, (0, 2): 0.7, (0, 4): 0.5, (1, 3): 0.1, (1, 4): 0.99, (2, 3): 0.1, (2, 4): 0.99, (3, 4): 0.3} {1: 5.0909147098743976e-05, 2: 0.12533558116036728, 3: 0.269533994115078}
VIOL 0.5264146065423888 0.5260256154694073 [1, 2, 3] {(0, 1): 0.99, (0, 2): 0.1, (0, 3): 0.9, (1, 2): 0.9, (1, 4): 0.99, (2, 3): 0.5, (2, 4): 0.3, (3, 4): 0.1} {1: 0.09132367125710412, 2: 0.5552701168996387, 3: 0.009313870731942833}
tests 236 viol 9
VIOL 0.9213561827053744 0.921311656024069 [1, 2, 3] {(0, 1): 0.99, (0, 2): 0.99, (0, 3): 0.99, (0, 4): 0.7, (1, 3): 0.5, (1, 4): 0.7, (2, 3): 0.5, (2, 4): 0.5, (3, 4): 0.5} {1: 0.33109903696860327, 2: 0.9231996893120452, 3: 0.006238660103810241}
VIOL 0.6529982656349662 0.6511648905630016 [1, 2, 3] {(0, 1): 0.9, (0, 2): 0.9, (0, 3): 0.5, (0, 4): 0.3, (1, 2): 0.1, (1, 3): 0.3, (1, 4): 0.7} {1: 0.1514716784203209, 2: 0.33504877952320616, 3: 0.908716685028226}
VIOL 0.8931508237770452 0.8929653611213836 [1, 2, 3] {(0, 2): 0.9, (0, 3): 0.99, (0, 4): 0.7, (1, 2): 0.3, (1, 3): 0.9, (2, 3): 0.1, (2, 4): 0.5, (3, 4): 0.1} {1: 0.9741319588802003, 2: 0.016839871529478464, 3: 0.14168789991249178}
tests 567 viol 11
tests 97 viol 0
````

### TOOL CALL Bash  2026-12-23T11:20:48

````
command:
sed -e 's/def solve(n,P,B,verbose=False):/def solve(n,P,B,pick):/' -e 's/^        ms=\[\];parts/        opts=[pick(S,T,R,g,opts)]\n        ms=[];parts/' feas.py > fix.py
cat > fixr.py <<'E'
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from fix import solve
random.seed(int(sys.argv[2]));n=int(sys.argv[3]);dens=float(sys.argv[4]);mode=sys.argv[5];t0=time.time();k=0;bad=0
while time.time()-t0<45:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(n),2) if random.random()<dens}
    B=random.sample(range(1,n),random.randint(3,n-1))
    if mode=='rand': pick=lambda S,T,R,g,o:random.choice(o)
    elif mode=='fixed':
        perm=random.sample(range(n),n);pick=lambda S,T,R,g,o:min(o,key=lambda z:perm[z[0]])
    elif mode=='Bfirst': pick=lambda S,T,R,g,o:random.choice([z for z in o if z[0] in g] or o)
    elif mode=='Blast': pick=lambda S,T,R,g,o:random.choice([z for z in o if z[0] not in g] or o)
    r=solve(n,P,B,pick);k+=1
    if r[0]: print('st',r[0])
    elif r[1]>1e-7:
        bad+=1
        if bad<3:print('INF',r[1],B,P,r[2],flush=True)
print(mode,n,'tests',k,'infeasible',bad)
E
PY=/TOOLS/python3; for a in "1 4 1 rand" "2 5 .7 rand" "3 5 .7 fixed" "4 5 .7 Bfirst" "5 5 .7 Blast"; do timeout 110 $PY -I fixr.py $PWD $a > f${a%% *}.log 2>&1 & done; wait; tail -qn 3 f?.log | cut -c1-330

description:
Feasibility for fixed exploration orders

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:21:34

````
[1]   Done                    timeout 110 $PY -I fixr.py $PWD $a > f${a%% *}.log 2>&1
[2]   Done                    timeout 110 $PY -I fixr.py $PWD $a > f${a%% *}.log 2>&1
[3]   Done                    timeout 110 $PY -I fixr.py $PWD $a > f${a%% *}.log 2>&1
[4]-  Done                    timeout 110 $PY -I fixr.py $PWD $a > f${a%% *}.log 2>&1
[5]+  Done                    timeout 110 $PY -I fixr.py $PWD $a > f${a%% *}.log 2>&1
INF 0.00265746499999997 [1, 2, 3] {(0, 1): 0.1, (0, 2): 0.99, (0, 3): 0.5, (1, 2): 0.3, (1, 3): 0.01, (2, 3): 0.01} 100
INF 0.01721089250000002 [2, 3, 1] {(0, 1): 0.99, (0, 2): 0.7, (0, 3): 0.5, (1, 2): 0.99, (1, 3): 0.01, (2, 3): 0.1} 100
rand 4 tests 17096 infeasible 154
INF 0.1176000000000001 [4, 2, 3, 1] {(0, 2): 0.01, (0, 3): 0.3, (0, 4): 0.99, (1, 4): 0.9, (3, 4): 0.1} 110
INF 0.31151962134944633 [3, 1, 4] {(0, 1): 0.3, (0, 2): 0.9, (0, 4): 0.9, (1, 2): 0.99, (1, 4): 0.1, (2, 3): 0.7, (3, 4): 0.7} 183
rand 5 tests 12845 infeasible 1003
INF 0.03149549999999994 [3, 4, 1] {(0, 1): 0.9, (0, 2): 0.01, (0, 4): 0.5, (1, 2): 0.9, (1, 3): 0.1, (2, 3): 0.99, (2, 4): 0.9} 173
INF 0.03499999999999999 [4, 2, 3] {(0, 1): 0.01, (0, 2): 0.3, (0, 3): 0.1, (1, 4): 0.5, (2, 4): 0.9} 100
fixed 5 tests 12898 infeasible 292
INF 0.009583396999999994 [1, 2, 4, 3] {(0, 1): 0.9, (0, 3): 0.99, (0, 4): 0.99, (1, 2): 0.01, (2, 3): 0.1, (3, 4): 0.01} 172
INF 0.0945 [4, 1, 2] {(0, 2): 0.01, (0, 3): 0.5, (1, 3): 0.3, (2, 3): 0.9, (2, 4): 0.5, (3, 4): 0.7} 115
Bfirst 5 tests 13135 infeasible 503
INF 0.36955403706949996 [4, 1, 3] {(0, 1): 0.01, (0, 2): 0.7, (0, 3): 0.1, (0, 4): 0.9, (1, 2): 0.3, (1, 3): 0.3, (1, 4): 0.01, (2, 3): 0.9, (2, 4): 0.5, (3, 4): 0.01} 341
INF 0.023649839999999988 [4, 2, 3] {(0, 1): 0.7, (0, 2): 0.1, (0, 3): 0.99, (0, 4): 0.7, (1, 2): 0.3, (1, 3): 0.9, (1, 4): 0.9, (2, 3): 0.3} 239
Blast 5 tests 12824 infeasible 1516
````

### TOOL CALL Bash  2026-12-23T11:21:47

````
command:
python3 -I - <<'E'
s=open('fix.py').read()
s=s.replace("def node(S,T,R,m,g):","def node(S,T,R,m,g,stk=(0,)):")
a=s.index("        for v in range(n):\n            if v in S: continue\n            q=1"); b=s.index("        opts=[pick")
s=s[:a]+"        opts=[(u,v,pr(u,v)) for u in S for v in range(n) if v not in S and pr(u,v)>0 and u not in T.get(v,())]\n"+s[b:]
s=s.replace("pick(S,T,R,g,opts)","pick(S,T,R,g,opts,stk)").replace("for v,q in opts:","for u,v,q in opts:")
s=s.replace("T0[v]=frozenset(S)","T0[v]=T.get(v,frozenset())|{u}")
s=s.replace("node(S,T0,R,me,g0)","node(S,T0,R,me,g0,stk)").replace("b!=v})","b!=v},stk+(v,))").replace("node(S|{v},T1,R,me,g1)","node(S|{v},T1,R,me,g1,stk+(v,))")
open('dfs.py','w').write(s)
E
cat > dfsr.py <<'E'
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from dfs import solve
random.seed(int(sys.argv[2]));n=int(sys.argv[3]);dens=float(sys.argv[4]);mode=sys.argv[5];t0=time.time();k=0;bad=0
def top(o,stk):
    for u in reversed(stk):
        l=[z for z in o if z[0]==u]
        if l:return l
def bot(o,stk):
    for u in stk:
        l=[z for z in o if z[0]==u]
        if l:return l
while time.time()-t0<40:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(n),2) if random.random()<dens}
    B=random.sample(range(1,n),random.randint(3,n-1));perm=random.sample(range(n),n)
    pick={'dfsrand':lambda S,T,R,g,o,s:random.choice(top(o,s)),
     'dfsfix':lambda S,T,R,g,o,s:min(top(o,s),key=lambda z:perm[z[1]]),
     'dfsB':lambda S,T,R,g,o,s:min(top(o,s),key=lambda z:(z[1] not in B,perm[z[1]])),
     'dfsBl':lambda S,T,R,g,o,s:min(top(o,s),key=lambda z:(z[1] in B,perm[z[1]])),
     'bfs':lambda S,T,R,g,o,s:min(bot(o,s),key=lambda z:perm[z[1]])}[mode]
    r=solve(n,P,B,pick);k+=1
    if r[0]: print('st',r[0])
    elif r[1]>1e-7:
        bad+=1
        if bad<4:print('INF',r[1],B,perm,P,flush=True)
print(mode,n,'tests',k,'infeasible',bad)
E
PY=/TOOLS/python3; for a in "1 5 .7 dfsrand" "2 5 .7 dfsfix" "3 5 .7 dfsB" "4 5 .7 dfsBl" "5 5 .7 bfs"; do timeout 110 $PY -I dfsr.py $PWD $a > g${a%% *}.log 2>&1 & done; wait; tail -qn 4 g?.log | cut -c1-330

description:
Feasibility of DFS and BFS explorations

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:22:27

````
[1]   Done                    timeout 110 $PY -I dfsr.py $PWD $a > g${a%% *}.log 2>&1
[3]   Done                    timeout 110 $PY -I dfsr.py $PWD $a > g${a%% *}.log 2>&1
[2]   Done                    timeout 110 $PY -I dfsr.py $PWD $a > g${a%% *}.log 2>&1
[4]-  Done                    timeout 110 $PY -I dfsr.py $PWD $a > g${a%% *}.log 2>&1
[5]+  Done                    timeout 110 $PY -I dfsr.py $PWD $a > g${a%% *}.log 2>&1
INF 0.5433608500000001 [3, 2, 4] [1, 3, 4, 2, 0] {(0, 1): 0.1, (0, 2): 0.99, (0, 3): 0.7, (0, 4): 0.7, (1, 2): 0.5, (1, 3): 0.7, (1, 4): 0.9, (3, 4): 0.1}
INF 0.07016299999999989 [3, 2, 1] [0, 2, 1, 3, 4] {(0, 1): 0.3, (0, 2): 0.1, (0, 3): 0.99, (0, 4): 0.5, (1, 2): 0.1, (1, 3): 0.1, (1, 4): 0.99}
INF 0.07119000000000002 [3, 2, 1, 4] [1, 3, 2, 0, 4] {(0, 1): 0.99, (0, 2): 0.1, (0, 3): 0.5, (0, 4): 0.99, (1, 4): 0.1, (2, 4): 0.1}
dfsrand 5 tests 7750 infeasible 290
INF 0.019095249999999897 [3, 2, 4] [1, 4, 0, 2, 3] {(0, 1): 0.99, (0, 2): 0.01, (0, 3): 0.7, (0, 4): 0.1, (1, 2): 0.1, (1, 4): 0.5, (2, 3): 0.3}
INF 0.0025274150000000016 [2, 1, 3] [2, 1, 0, 4, 3] {(0, 1): 0.5, (0, 2): 0.3, (0, 4): 0.9, (1, 2): 0.1, (2, 4): 0.01, (3, 4): 0.01}
INF 0.03850535312499992 [2, 3, 4] [4, 3, 2, 0, 1] {(0, 1): 0.5, (0, 2): 0.99, (0, 3): 0.3, (0, 4): 0.5, (1, 2): 0.01, (1, 3): 0.1, (1, 4): 0.5}
dfsfix 5 tests 7879 infeasible 7
INF 0.014797499999999998 [1, 2, 3] [2, 1, 4, 0, 3] {(0, 2): 0.5, (0, 3): 0.5, (0, 4): 0.9, (1, 4): 0.1, (2, 4): 0.5, (3, 4): 0.01}
INF 0.026621000000000006 [1, 4, 2] [2, 0, 3, 4, 1] {(0, 1): 0.1, (0, 2): 0.9, (0, 3): 0.9, (1, 3): 0.3, (2, 3): 0.3, (3, 4): 0.1}
INF 0.08287935485415546 [3, 2, 4] [4, 1, 3, 2, 0] {(0, 1): 0.99, (0, 2): 0.9, (0, 3): 0.01, (0, 4): 0.01, (1, 2): 0.5, (1, 3): 0.01, (1, 4): 0.3, (2, 3): 0.01, (3, 4): 0.01}
dfsB 5 tests 7951 infeasible 10
dfsBl 5 tests 7552 infeasible 0
INF 9.90000000000002e-05 [3, 1, 2] [1, 4, 3, 2, 0] {(0, 2): 0.99, (0, 3): 0.01, (0, 4): 0.99, (1, 2): 0.99, (2, 4): 0.99}
INF 0.3918364999999999 [4, 1, 2] [4, 0, 1, 2, 3] {(0, 2): 0.5, (0, 3): 0.99, (0, 4): 0.99, (1, 3): 0.01, (1, 4): 0.7, (2, 3): 0.5, (3, 4): 0.1}
INF 0.41355699999999995 [3, 4, 1] [3, 2, 0, 1, 4] {(0, 1): 0.5, (0, 2): 0.9, (0, 3): 0.3, (1, 2): 0.01, (1, 4): 0.01, (2, 3): 0.9, (3, 4): 0.3}
bfs 5 tests 7844 infeasible 413
````

### TOOL CALL Bash  2026-12-23T11:22:41

````
command:
cat > last2.py <<'E'
# fixed-order DFS, B last; check selectors for one-step monotonicity
import sys,random,itertools,time
def weights(n,P,B,perm,sel):
    pr=lambda i,j:P.get((min(i,j),max(i,j)),0);viol=[0]
    key=lambda v:(v in B,perm[v])
    def rec(stk,live,closed):
        S=set(stk);l=list(live);o=None
        while l:
            u=l[-1];c=[v for v in range(n) if v not in S and pr(u,v)>0 and (u,v) not in closed]
            if c:o=(u,min(c,key=key));break
            l.pop()
        if o is None:
            d=[b for b in stk if b in B];w=dict.fromkeys(B,0.)
            if d: w[sel(d,key)]=1.
            return w
        u,v=o;p=pr(u,v)
        z=rec(stk,tuple(l),closed|{(u,v)});a=rec(stk+(v,),tuple(l)+(v,),closed)
        for b in B:
            if b not in S: viol[0]=max(viol[0],z[b]-a[b])
        return {b:p*a[b]+(1-p)*z[b] for b in B}
    rec((0,),(0,),frozenset());return viol[0]
sels={'last':lambda d,k:d[-1],'first':lambda d,k:d[0],'maxord':lambda d,k:max(d,key=k),'minord':lambda d,k:min(d,key=k)}
for n,dens in((4,1),(5,.7)):
    for s in sels:
        random.seed(5);t0=time.time();k=bad=0
        while time.time()-t0<4:
            P={e:random.choice([.01,.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(n),2) if random.random()<dens}
            B=random.sample(range(1,n),random.randint(2,n-1));perm=random.sample(range(n),n)
            k+=1;bad+=weights(n,P,B,perm,sels[s])>1e-9
        print(n,s,k,'violating',bad)
E
PY=/TOOLS/python3; python3 -I last2.py & for a in "11 5 .7 dfsBl" "12 5 1 dfsBl" "13 6 .5 dfsBl" "14 6 .65 dfsBl"; do timeout 110 $PY -I dfsr.py $PWD $a > h${a%% *}.log 2>&1 & done; wait; tail -qn 3 h1?.log | cut -c1-330

description:
Stress-test B-last DFS and candidate selectors

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:23:22

````
4 last 28255 violating 26078
4 first 27165 violating 27165
4 maxord 25673 violating 25673
4 minord 26454 violating 26454
5 last 11255 violating 8863
5 first 11231 violating 10186
5 maxord 10293 violating 7655
5 minord 10386 violating 9467
[1]   Done                    python3 -I last2.py
[2]   Done                    timeout 110 $PY -I dfsr.py $PWD $a > h${a%% *}.log 2>&1
[4]-  Done                    timeout 110 $PY -I dfsr.py $PWD $a > h${a%% *}.log 2>&1
[3]-  Done                    timeout 110 $PY -I dfsr.py $PWD $a > h${a%% *}.log 2>&1
[5]+  Done                    timeout 110 $PY -I dfsr.py $PWD $a > h${a%% *}.log 2>&1
dfsBl 5 tests 7584 infeasible 0
dfsBl 5 tests 3174 infeasible 0
INF 0.00029700000000006837 [4, 5, 1] [2, 0, 5, 3, 1, 4] {(0, 2): 0.01, (0, 3): 0.7, (1, 2): 0.9, (2, 3): 0.1, (2, 5): 0.9, (3, 4): 0.99, (3, 5): 0.3, (4, 5): 0.99}
INF 0.0006929999999999962 [1, 4, 2] [5, 3, 0, 2, 1, 4] {(0, 3): 0.1, (0, 5): 0.01, (1, 3): 0.9, (1, 5): 0.3, (2, 5): 0.1, (3, 4): 0.99, (3, 5): 0.1}
dfsBl 6 tests 4996 infeasible 27
INF 0.10854866500000154 [5, 1, 2] [5, 1, 3, 2, 0, 4] {(0, 1): 0.3, (0, 3): 0.3, (0, 4): 0.7, (1, 2): 0.9, (1, 3): 0.3, (1, 4): 0.3, (1, 5): 0.01, (2, 3): 0.5, (2, 4): 0.3, (2, 5): 0.01, (3, 4): 0.99, (4, 5): 0.99}
INF 0.00016667857142847351 [2, 1, 5] [4, 3, 0, 1, 2, 5] {(0, 1): 0.99, (0, 3): 0.01, (0, 4): 0.5, (1, 3): 0.7, (1, 4): 0.5, (1, 5): 0.1, (2, 3): 0.9, (2, 4): 0.9, (3, 4): 0.7, (3, 5): 0.3}
dfsBl 6 tests 2051 infeasible 15
````

### TOOL CALL Bash  2026-12-23T11:23:34

````
command:
cat > leaf.py <<'E'
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from dfs import solve
random.seed(int(sys.argv[2]));ni=int(sys.argv[3]);nl=int(sys.argv[4]);dens=float(sys.argv[5]);mode=sys.argv[6];t0=time.time();k=0;bad=0;n=ni+nl
def top(o,stk):
    for u in reversed(stk):
        l=[z for z in o if z[0]==u]
        if l:return l
while time.time()-t0<40:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(ni),2) if random.random()<dens}
    B=list(range(ni,n))
    for b in B: P[(random.randrange(1,ni),b)]=random.choice([.1,.5,.9,1.])
    perm=random.sample(range(n),n)
    pick={'last':lambda S,T,R,g,o,s:min(top(o,s),key=lambda z:(z[1]>=ni,perm[z[1]])),
     'first':lambda S,T,R,g,o,s:min(top(o,s),key=lambda z:(z[1]<ni,perm[z[1]])),
     'mixed':lambda S,T,R,g,o,s:min(top(o,s),key=lambda z:perm[z[1]])}[mode]
    r=solve(n,P,B,pick);k+=1
    if r[0]: print('st',r[0])
    elif r[1]>1e-7:
        bad+=1
        if bad<4:print('INF',r[1],perm,P,flush=True)
print(mode,ni,nl,'tests',k,'infeasible',bad)
E
PY=/TOOLS/python3; for a in "1 4 3 1 last" "2 5 3 .6 last" "3 4 4 .9 first" "4 5 4 .6 last" "5 4 3 1 mixed"; do timeout 110 $PY -I leaf.py $PWD $a > i${a%% *}.log 2>&1 & done; wait; tail -qn 4 i?.log | cut -c1-330

description:
Test leaf-boundary DFS variants

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:24:14

````
[1]   Done                    timeout 110 $PY -I leaf.py $PWD $a > i${a%% *}.log 2>&1
[2]   Done                    timeout 110 $PY -I leaf.py $PWD $a > i${a%% *}.log 2>&1
[3]   Done                    timeout 110 $PY -I leaf.py $PWD $a > i${a%% *}.log 2>&1
[4]-  Done                    timeout 110 $PY -I leaf.py $PWD $a > i${a%% *}.log 2>&1
[5]+  Done                    timeout 110 $PY -I leaf.py $PWD $a > i${a%% *}.log 2>&1
INF 0.3159575000000001 [3, 2, 1, 0, 4, 6, 5] {(0, 1): 0.99, (0, 2): 0.01, (0, 3): 0.5, (1, 2): 0.5, (1, 3): 0.99, (2, 3): 0.5, (2, 4): 0.1, (3, 5): 1.0, (3, 6): 0.1}
INF 1.0318749999999999 [2, 0, 3, 5, 4, 1, 6] {(0, 1): 0.7, (0, 2): 0.5, (0, 3): 0.5, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.7, (2, 4): 0.5, (3, 5): 0.5, (2, 6): 0.5}
INF 0.391005 [6, 3, 5, 1, 4, 2, 0] {(0, 1): 0.9, (0, 2): 0.7, (0, 3): 0.5, (1, 2): 0.9, (1, 3): 0.3, (2, 3): 0.5, (3, 4): 1.0, (2, 5): 0.1, (3, 6): 0.5}
last 4 3 tests 3545 infeasible 3063
INF 5.095800000000318e-07 [7, 4, 6, 0, 2, 1, 5, 3] {(0, 1): 0.01, (0, 2): 0.1, (0, 4): 0.1, (1, 2): 0.01, (1, 3): 0.01, (2, 3): 0.01, (2, 4): 0.7, (3, 5): 0.1, (4, 6): 0.9, (3, 7): 0.1}
INF 0.22027499999999997 [1, 0, 7, 5, 6, 3, 2, 4] {(0, 2): 0.5, (0, 3): 0.01, (0, 4): 0.7, (1, 4): 0.9, (2, 3): 0.7, (3, 4): 0.5, (2, 5): 1.0, (1, 6): 0.1, (1, 7): 0.5}
INF 0.24345900000000012 [5, 2, 0, 3, 7, 4, 1, 6] {(0, 1): 0.7, (0, 3): 0.99, (1, 3): 0.7, (1, 4): 0.7, (2, 3): 0.5, (3, 4): 0.01, (3, 5): 1.0, (1, 6): 0.1, (3, 7): 0.9}
last 5 3 tests 2718 infeasible 1564
INF 0.19052500000000006 [2, 6, 4, 3, 0, 7, 5, 1] {(0, 1): 0.7, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.01, (2, 3): 0.7, (1, 4): 0.5, (3, 5): 1.0, (2, 6): 1.0, (1, 7): 0.5}
INF 1.1624500000000002 [7, 1, 2, 3, 5, 6, 4, 0] {(0, 1): 0.7, (0, 2): 0.99, (0, 3): 0.99, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.5, (3, 4): 1.0, (1, 5): 1.0, (1, 6): 0.9, (1, 7): 0.1}
INF 0.014087305248618766 [7, 6, 5, 3, 0, 1, 4, 2] {(0, 1): 0.5, (0, 2): 0.3, (0, 3): 0.01, (1, 2): 0.7, (1, 3): 0.1, (2, 3): 0.3, (3, 4): 0.1, (3, 5): 0.5, (2, 6): 0.9, (1, 7): 0.1}
first 4 4 tests 2551 infeasible 1672
INF 0.01469659949999999 [4, 5, 0, 8, 2, 3, 7, 6, 1] {(0, 1): 0.01, (0, 3): 0.01, (0, 4): 0.5, (1, 2): 0.3, (2, 3): 0.7, (2, 4): 0.99, (3, 4): 0.01, (2, 5): 0.9, (3, 6): 0.1, (2, 7): 0.9, (3, 8): 0.5}
INF 4.336161764703704 [8, 7, 5, 2, 1, 4, 0, 3, 6] {(0, 1): 0.3, (0, 2): 0.99, (0, 4): 0.3, (1, 2): 0.3, (1, 3): 0.3, (2, 3): 0.5, (2, 4): 0.3, (3, 4): 0.1, (3, 5): 0.5, (1, 6): 0.9, (1, 7): 0.1, (3, 8): 1.0}
INF 0.587789195 [5, 0, 2, 6, 8, 1, 4, 3, 7] {(0, 2): 0.1, (0, 3): 0.9, (0, 4): 0.9, (1, 2): 0.3, (1, 3): 0.01, (2, 3): 0.7, (3, 4): 0.3, (3, 5): 0.5, (1, 6): 1.0, (3, 7): 0.1, (3, 8): 0.1}
last 5 4 tests 1199 infeasible 825
INF 0.08350000000000016 [3, 4, 0, 1, 5, 2, 6] {(0, 1): 0.9, (0, 2): 0.9, (0, 3): 0.9, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.1, (1, 4): 0.1, (2, 5): 0.1, (1, 6): 1.0}
INF 0.4712693548387097 [2, 1, 4, 5, 0, 6, 3] {(0, 1): 0.99, (0, 2): 0.1, (0, 3): 0.01, (1, 2): 0.7, (1, 3): 0.1, (2, 3): 0.99, (1, 4): 0.1, (1, 5): 0.5, (2, 6): 0.5}
INF 0.09190000000000001 [2, 1, 3, 4, 6, 0, 5] {(0, 1): 0.3, (0, 2): 0.1, (0, 3): 0.3, (1, 2): 0.7, (1, 3): 0.7, (2, 3): 0.3, (2, 4): 0.1, (2, 5): 0.9, (3, 6): 1.0}
mixed 4 3 tests 3773 infeasible 2867
````

### TOOL CALL Bash  2026-12-23T11:24:23

````
command:
cat > leaffull.py <<'E'
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from feas import solve
random.seed(int(sys.argv[2]));ni=int(sys.argv[3]);nl=int(sys.argv[4]);dens=float(sys.argv[5]);t0=time.time();k=0;bad=0;n=ni+nl;w=0
while time.time()-t0<50:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(ni),2) if random.random()<dens}
    B=list(range(ni,n)); at=random.sample(range(1,ni),nl) if nl<ni else [random.randrange(1,ni) for _ in B]
    for a,b in zip(at,B): P[(a,b)]=random.choice([.1,.5,.9,1.])
    r=solve(n,P,B);k+=1
    if r[0]: print('st',r[0])
    elif r[1]>1e-6:
        bad+=1;w=max(w,r[1])
        if bad<4:print('INF',r[1],r[2],P,flush=True)
print(ni,nl,'tests',k,'infeasible',bad,w,'vars',r[2])
E
PY=/TOOLS/python3; for a in "1 4 3 1" "2 4 3 .8" "3 5 3 .6" "4 4 2 1" "5 4 4 .8"; do timeout 118 $PY -I leaffull.py $PWD $a > j${a%% *}.log 2>&1 & done; wait; tail -qn 4 j?.log | cut -c1-330

description:
Full exploration LP on leaf-boundary graphs

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:25:20

````
[1]   Done                    timeout 118 $PY -I leaffull.py $PWD $a > j${a%% *}.log 2>&1
[2]   Done                    timeout 118 $PY -I leaffull.py $PWD $a > j${a%% *}.log 2>&1
[4]-  Done                    timeout 118 $PY -I leaffull.py $PWD $a > j${a%% *}.log 2>&1
[3]-  Done                    timeout 118 $PY -I leaffull.py $PWD $a > j${a%% *}.log 2>&1
[5]+  Done                    timeout 118 $PY -I leaffull.py $PWD $a > j${a%% *}.log 2>&1
4 3 tests 93 infeasible 0 0 vars 45664
4 3 tests 208 infeasible 0 0 vars 45664
5 3 tests 2 infeasible 0 0 vars 327912
4 2 tests 646 infeasible 0 0 vars 8198
4 4 tests 8 infeasible 0 0 vars 120159
````

## ASSISTANT  2026-12-23T11:26:00

The full optimisation is always feasible on the hard family too (957 tests), so the conjecture-implying criterion survives. I'm now isolating which choices matter before trying to prove it.

### TOOL CALL Bash  2026-12-23T11:26:06

````
command:
date -u; sed -e 's/def solve(n,P,B,verbose=False):/def solve(n,P,B,filt):/' -e 's/^        ms=\[\];parts/        opts=filt(S,T,R,g,opts)\n        ms=[];parts/' feas.py > filt.py
cat > filtr.py <<'E'
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from filt import solve
random.seed(int(sys.argv[2]));ni=int(sys.argv[3]);nl=int(sys.argv[4]);dens=float(sys.argv[5]);mode=sys.argv[6];t0=time.time();k=0;bad=0;n=ni+nl;w=0;mv=0
while time.time()-t0<50:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(ni),2) if random.random()<dens}
    B=list(range(ni,n)); at=random.sample(range(1,ni),nl) if nl<ni else [random.randrange(1,ni) for _ in B]
    for a,b in zip(at,B): P[(a,b)]=random.choice([.1,.5,.9,1.])
    perm=random.sample(range(n),n);fx=lambda o:[min(o,key=lambda z:perm[z[0]])]
    lf=lambda o:[z for z in o if z[0]>=ni]
    def filt(S,T,R,g,o):
        if mode[0]=='L':
            if lf(o): return lf(o)[:1]
        if R: return fx(o) if mode[2]=='f' else [random.choice(o)] if mode[2]=='r' else o
        return fx(o) if mode[1]=='f' else [random.choice(o)] if mode[1]=='r' else o
    r=solve(n,P,B,filt);k+=1;mv=max(mv,r[2])
    if r[0]: print('st',r[0])
    elif r[1]>1e-6:
        bad+=1;w=max(w,r[1])
        if bad<3:print('INF',r[1],perm,P,flush=True)
print(mode,ni,nl,'tests',k,'infeasible',bad,round(w,4),'vars',mv)
E
PY=/TOOLS/python3; for a in "1 4 3 .9 Laa" "2 4 3 .9 Lfa" "3 4 3 .9 Lra" "4 4 3 .9 Laf" "5 4 3 .9 Lff"; do timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1 & done; wait; tail -qn 3 q?.log | cut -c1-280

description:
Isolate which exploration choices matter

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:26:57

````
Wed Dec 23 11:26:06 UTC 2026
[1]   Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[2]   Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[3]   Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[4]-  Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[5]+  Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
INF 0.014929749999999962 [5, 1, 4, 0, 6, 3, 2] {(0, 1): 0.99, (0, 2): 0.01, (0, 3): 0.5, (1, 2): 0.5, (1, 3): 0.99, (2, 3): 0.5, (1, 4): 0.1, (2, 5): 1.0, (3, 6): 0.9}
INF 0.012499999999999956 [2, 0, 3, 5, 4, 1, 6] {(0, 1): 0.7, (0, 2): 0.5, (0, 3): 0.5, (1, 2): 0.7, (1, 3): 0.5, (3, 4): 0.5, (1, 5): 0.5, (2, 6): 1.0}
Laa 4 3 tests 1754 infeasible 648 2.7226 vars 3904
INF 1.868109 [4, 6, 2, 3, 1, 5, 0] {(0, 1): 0.9, (0, 2): 0.99, (0, 3): 0.7, (1, 2): 0.99, (2, 3): 0.99, (2, 4): 1.0, (3, 5): 0.9, (1, 6): 1.0}
INF 0.19606749999996798 [5, 4, 0, 2, 3, 6, 1] {(0, 1): 0.1, (0, 3): 0.99, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.99, (3, 4): 0.5, (2, 5): 1.0, (1, 6): 0.9}
Lfa 4 3 tests 7950 infeasible 5168 3.5888 vars 604
INF 0.43557999999999986 [1, 5, 6, 3, 2, 0, 4] {(0, 1): 0.7, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.01, (2, 3): 0.7, (1, 4): 1.0, (3, 5): 1.0, (2, 6): 0.5}
INF 0.18621577424177693 [6, 2, 4, 1, 5, 3, 0] {(0, 1): 0.1, (0, 2): 0.3, (1, 2): 0.9, (1, 3): 0.5, (2, 3): 0.5, (3, 4): 0.5, (2, 5): 0.9, (1, 6): 0.1}
Lra 4 3 tests 7874 infeasible 5593 3.6539 vars 604
INF 0.8870941651201876 [4, 1, 2, 0, 5, 3, 6] {(0, 1): 0.3, (0, 3): 0.5, (1, 2): 0.99, (1, 3): 0.99, (2, 3): 0.7, (1, 4): 0.5, (2, 5): 0.9, (3, 6): 1.0}
INF 0.00044474999999999376 [2, 0, 5, 6, 1, 4, 3] {(0, 1): 0.99, (0, 2): 0.3, (0, 3): 0.5, (1, 3): 0.1, (2, 3): 0.01, (1, 4): 0.1, (3, 5): 1.0, (2, 6): 0.5}
Laf 4 3 tests 2135 infeasible 1048 2.7484 vars 3004
INF 0.5753503591160221 [6, 1, 3, 0, 2, 4, 5] {(0, 1): 0.9, (0, 2): 0.9, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.1, (3, 4): 0.1, (1, 5): 0.9, (2, 6): 1.0}
INF 0.13403720000000238 [1, 3, 5, 6, 0, 4, 2] {(0, 1): 0.3, (0, 2): 0.1, (0, 3): 0.3, (1, 2): 0.7, (1, 3): 0.7, (2, 3): 0.3, (1, 4): 0.9, (2, 5): 1.0, (3, 6): 0.9}
Lff 4 3 tests 9868 infeasible 6503 3.5676 vars 424
````

### TOOL CALL Bash  2026-12-23T11:27:03

````
command:
sed -i "s/        if mode\[0\]=='L':/        if mode[0]=='L' or (mode[0]=='l' and not R):/; s/        if R: return/        nl_=[z for z in o if z[0]<ni]\n        if R and mode[2]=='N': return [random.choice(nl_ or o)]\n        if R and mode[2]=='M': return nl_ or o\n        if R: return/" filtr.py
PY=/TOOLS/python3; for a in "1 4 3 .9 laa" "2 4 3 .9 lfa" "3 4 3 .9 laf" "4 4 3 .9 laN" "5 4 3 .9 laM"; do timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1 & done; wait; tail -qn 3 q?.log | cut -c1-280

description:
Leaf-first only before first hit; vary later choices

timeout:
150000
````

### TOOL RESULT  2026-12-23T11:27:53

````
[1]   Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[2]   Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[3]   Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[4]-  Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
[5]+  Done                    timeout 118 $PY -I filtr.py $PWD $a > q${a%% *}.log 2>&1
INF 0.014929749999999948 [5, 1, 4, 0, 6, 3, 2] {(0, 1): 0.99, (0, 2): 0.01, (0, 3): 0.5, (1, 2): 0.5, (1, 3): 0.99, (2, 3): 0.5, (1, 4): 0.1, (2, 5): 1.0, (3, 6): 0.9}
INF 0.012499999999999956 [2, 0, 3, 5, 4, 1, 6] {(0, 1): 0.7, (0, 2): 0.5, (0, 3): 0.5, (1, 2): 0.7, (1, 3): 0.5, (3, 4): 0.5, (1, 5): 0.5, (2, 6): 1.0}
laa 4 3 tests 1073 infeasible 406 2.7226 vars 6364
INF 1.868109 [4, 6, 2, 3, 1, 5, 0] {(0, 1): 0.9, (0, 2): 0.99, (0, 3): 0.7, (1, 2): 0.99, (2, 3): 0.99, (2, 4): 1.0, (3, 5): 0.9, (1, 6): 1.0}
INF 0.19606749999999992 [5, 4, 0, 2, 3, 6, 1] {(0, 1): 0.1, (0, 3): 0.99, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.99, (3, 4): 0.5, (2, 5): 1.0, (1, 6): 0.9}
lfa 4 3 tests 4892 infeasible 3187 3.5888 vars 1096
INF 9.449999999999736e-05 [1, 5, 6, 3, 2, 0, 4] {(0, 1): 0.7, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.01, (2, 3): 0.7, (1, 4): 1.0, (3, 5): 1.0, (2, 6): 0.5}
INF 0.041834775 [1, 3, 6, 2, 5, 4, 0] {(0, 1): 0.7, (0, 2): 0.99, (0, 3): 0.99, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.5, (2, 4): 0.9, (3, 5): 0.1, (1, 6): 0.1}
laf 4 3 tests 2040 infeasible 1834 2.8409 vars 3094
INF 0.030209864999999992 [2, 1, 0, 6, 5, 4, 3] {(0, 1): 0.01, (0, 2): 0.5, (0, 3): 0.01, (1, 2): 0.7, (2, 3): 0.99, (1, 4): 0.9, (3, 5): 0.5, (2, 6): 0.1}
INF 0.030677537400000017 [1, 3, 5, 0, 4, 2, 6] {(0, 1): 0.1, (0, 2): 0.01, (0, 3): 0.7, (1, 3): 0.3, (2, 3): 0.01, (3, 4): 0.5, (2, 5): 0.9, (1, 6): 1.0}
laN 4 3 tests 1978 infeasible 1964 3.1067 vars 3094
INF 0.4923662208760483 [6, 1, 3, 0, 2, 4, 5] {(0, 1): 0.9, (0, 2): 0.9, (1, 2): 0.7, (1, 3): 0.5, (2, 3): 0.1, (3, 4): 0.1, (1, 5): 0.9, (2, 6): 1.0}
INF 0.009531424839141663 [2, 6, 1, 4, 0, 5, 3] {(0, 1): 0.5, (0, 2): 0.99, (0, 3): 0.1, (1, 2): 0.01, (1, 3): 0.7, (2, 3): 0.1, (1, 4): 0.5, (3, 5): 0.5, (2, 6): 0.5}
laM 4 3 tests 1225 infeasible 1217 2.6082 vars 4984
````

### TOOL CALL Bash  2026-12-23T11:29:57

````
command:
cat > wheel.py <<'E'
# o center, rim 1..m, leaves at rim (outer face). planar rotation DFS; LP feasibility
import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from dfs import solve
random.seed(int(sys.argv[2]));m=int(sys.argv[3]);mode=sys.argv[4];t0=time.time();k=bad=0;w=0
n=1+2*m
rot={0:list(range(1,m+1))}
for i in range(1,m+1):
    l=(i-2)%m+1;r=i%m+1
    rot[i]=[0,l,m+i,r]
par={}
def nxt(o,stk):
    for idx in range(len(stk)-1,-1,-1):
        u=stk[idx]
        c={z[1]:z for z in o if z[0]==u}
        if not c: continue
        if u==0: order=rot[0]
        else:
            if mode=='plan':
                # parent unknown: find via global par map of this stk
                p=PAR[stk][u];j=rot[u].index(p);order=rot[u][j+1:]+rot[u][:j]
            else: order=[m+u]+rot[u]
        for v in order:
            if v in c:return c[v]
PAR={(0,):{}}
def pick(S,T,R,g,o,s):
    z=nxt(o,s);d=dict(PAR[s]);d[z[1]]=z[0]
    key=s+(z[1],)
    if key in PAR and PAR[key]!=d: pass
    PAR[key]=d
    return z
import dfs
while time.time()-t0<30:
    PAR.clear();PAR[(0,)]={}
    P={(0,i):random.choice([.01,.1,.3,.5,.7,.9]) for i in range(1,m+1)}
    for i in range(1,m+1):
        j=i%m+1;P[(min(i,j),max(i,j))]=random.choice([.01,.1,.3,.5,.7,.9,.99]);P[(i,m+i)]=random.choice([.1,.5,.9,1.])
    r=solve(n,P,list(range(m+1,2*m+1)),pick);k+=1
    if r[1]>1e-7:
        bad+=1;w=max(w,r[1])
        if bad<3:print('INF',r[1],P,flush=True)
print(mode,m,'tests',k,'infeasible',bad,w)
E
PY=/TOOLS/python3; for a in "1 3 plan" "2 4 plan" "3 3 leaf" "4 4 leaf"; do timeout 100 $PY -I wheel.py $PWD $a > w${a%% *}.log 2>&1 & done; wait; tail -qn 3 w?.log | cut -c1-300; pdftotext -v 2>&1 | head -1; ls dl 2>/dev/null; file ../dl/zenodo2/s.pdf

description:
LP feasibility for wheels with centre origin

timeout:
120000
````

### TOOL CALL Bash  2026-12-23T11:29:59

````
command:
cd ..; PY=/TOOLS/python3; $PY -c "
import importlib
for m in ('pypdf','PyPDF2','fitz','pdfminer'):
    try: importlib.import_module(m);print(m)
    except Exception as e: pass"; sed -n '1,112p' dl/badalov/b.txt | cut -c1-900; ls dl/zenodo2; python3 -c "
import json;d=json.load(open('dl/zenodo2/rec.json'));print(d.get('metadata',{}).get('description','')[:1500])"

description:
Read Badalov proof and Shmalo record
````

### TOOL RESULT  2026-12-23T11:30:27

````
[1]   Done                    timeout 100 $PY -I wheel.py $PWD $a > w${a%% *}.log 2>&1
[3]-  Done                    timeout 100 $PY -I wheel.py $PWD $a > w${a%% *}.log 2>&1
[2]-  Done                    timeout 100 $PY -I wheel.py $PWD $a > w${a%% *}.log 2>&1
[4]+  Done                    timeout 100 $PY -I wheel.py $PWD $a > w${a%% *}.log 2>&1
INF 1.5202499999999999 {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.01, (1, 2): 0.3, (1, 4): 0.1, (2, 3): 0.5, (2, 5): 1.0, (1, 3): 0.5, (3, 6): 1.0}
INF 2.1578650000000006 {(0, 1): 0.1, (0, 2): 0.01, (0, 3): 0.5, (1, 2): 0.01, (1, 4): 1.0, (2, 3): 0.5, (2, 5): 0.1, (1, 3): 0.9, (3, 6): 1.0}
plan 3 tests 2692 infeasible 2681 5.677999999999999
INF 2.5501608475567905 {(0, 1): 0.01, (0, 2): 0.01, (0, 3): 0.01, (0, 4): 0.3, (1, 2): 0.99, (1, 5): 0.5, (2, 3): 0.9, (2, 6): 0.9, (3, 4): 0.3, (3, 7): 0.5, (1, 4): 0.7, (4, 8): 0.1}
INF 8.519396122463869 {(0, 1): 0.7, (0, 2): 0.9, (0, 3): 0.1, (0, 4): 0.5, (1, 2): 0.9, (1, 5): 1.0, (2, 3): 0.99, (2, 6): 0.9, (3, 4): 0.7, (3, 7): 1.0, (1, 4): 0.7, (4, 8): 0.9}
plan 4 tests 410 infeasible 410 10.697400400000001
INF 0.6901895499999999 {(0, 1): 0.1, (0, 2): 0.7, (0, 3): 0.7, (1, 2): 0.1, (1, 4): 0.9, (2, 3): 0.7, (2, 5): 1.0, (1, 3): 0.9, (3, 6): 0.1}
INF 0.22326538461538462 {(0, 1): 0.7, (0, 2): 0.01, (0, 3): 0.5, (1, 2): 0.3, (1, 4): 0.5, (2, 3): 0.1, (2, 5): 1.0, (1, 3): 0.7, (3, 6): 1.0}
leaf 3 tests 2945 infeasible 2340 4.24865445054054
INF 0.9428158041048166 {(0, 1): 0.1, (0, 2): 0.3, (0, 3): 0.01, (0, 4): 0.9, (1, 2): 0.5, (1, 5): 1.0, (2, 3): 0.1, (2, 6): 0.1, (3, 4): 0.01, (3, 7): 0.1, (1, 4): 0.5, (4, 8): 0.9}
INF 0.7659500668462867 {(0, 1): 0.01, (0, 2): 0.1, (0, 3): 0.7, (0, 4): 0.7, (1, 2): 0.3, (1, 5): 0.9, (2, 3): 0.99, (2, 6): 0.5, (3, 4): 0.99, (3, 7): 0.1, (1, 4): 0.3, (4, 8): 0.5}
leaf 4 tests 437 infeasible 406 10.007271040027208
/bin/bash: line 89: pdftotext: command not found
../dl/zenodo2/s.pdf: PDF document, version 1.5, 6 pages
````

### TOOL RESULT  2026-12-23T11:30:27

````
The sharp conditional error for outer-face
 planar percolation relays
 Elias Badalov
 Independent researcher
 [email redacted]
 December 2, 2026
 Abstract
 In Flammant’souter-face planar percolation model, we determine the exact worst-case condi-
 tional failure as a function of the allowed marginal error ������. It is 1−������−������, where 1−(1+������)������−������ = ������.
 Theupperboundintegratesafamilyofposterior stopping thresholds. Critical finite binary trees
 approach equality by coupling terminal events to the size-biased lower tail of the number of con-
 nected leaves.
 Use Bernoulli bond percolation of common parameter ������ on a finite graph with root ������ and a set ������
 of distinct terminals other than ������, as in Flammant [1, §2]. Suppose ������ admits a planar embedding
 with ������ and all terminals on the outer-face boundary. Let ������ = {������ ↔ ������} and assume ℙ(������) > 0.
 Each terminal ������ has an event ������ with ℙ(������ ) ≥ 1 − ������. The events are increasing in the sense of
 ������ ������
 [1, Def. 2.1]: the conditional probability of ������ given the edge configuration is increasing. Put
 ������
 ������ = ⋃ ({������ ↔ ������} ∩ ������������).
 ������∈������
 Theorem 1. For 0 < ������ < 1, let ������ > 0 be the unique solution of 1−(1+������)������−������ = ������. The supremum
 of ℙ(������������ ∣ ������) over the instances above is 1 − ������−������. The same supremum holds over finite trees and
 √
 is approached by full binary trees at ������ = 1/2. In particular it equals 2������ − ������/3 + ������(������3/2) as ������ ↓ 0.
 √
 Flammant [1, Thm. 2.3] proves a conditional error bound of 2 ������ using left-first depth-first
 search and a partial FKG inequality. The last-terminal estimate from that proof supplies the
 upper-bound input here. The general finite-graph conjecture [1, Conj. 2.2] remains outside the
 planar result.
 1
 1 Integrating the stopping thresholds
 In Flammant’s exploration let ℱ������ be the revealed edge history at time ������, and ������������ the first discovery
 time of ������. On reached terminals define ������ = ℙ(������������ ∣ ℱ ). On ������, let ������∗ be the rightmost connected
 ������ ������ ������
 ������
 terminal in the source’s boundary order. Flammant’s equation (3.2) states
 ������[1 ∗ ������ ] ≤ ������ℙ(������∗ = ������).
 {������ =������} ������
 One may take ������������ = 0 on non-discovery for this identity. Summing and dividing by ℙ(������) gives
 ������[������ ∗ ∣ ������] ≤ ������. In particular ������ = min ������ on ������ has ������[������ ∣ ������] ≤ ������.
 ������ ������∶ ������������<∞ ������
 Fix 0 ≤ ������ < 1. Choose the first reached terminal with ������ ≤ ������, leaving the selection undefined if
 ������
 none qualifies. The choice is measurable at discovery and uses exactly the stopping-time argument
 of [1, Lemma 3.2]. In detail, for each ������ the event that it is selected is measurable at ������������, implies
 ������, and on it the conditional probability of ������ is at least 1 − ������. Summing over choices gives the
 ������
 unconditional bound ℙ(������) ≥ (1−������)ℙ(������, ������ ≤ ������). Dividing by ℙ(������) now yields
 1−������≥(1−������)ℙ(������ ≤������ ∣ ������), ������ = ℙ(������������ ∣ ������).
 The rightmost terminal enters only in the mean estimate; the stopping rule uses the first qualifying
 terminal. Consequently, for 0 ≤ ������ < ������, the tail of ������ is at least (������ − ������)/(1 − ������). Integrating,
 ������
 ������ − ������
 ������ ≥ ������[������ ∣ ������] ≥ ∫ ������������ = ������ + (1 − ������)log(1 − ������).
 0 1−������
 At ������ = 1 the integral is one, so ������ < 1. The right-hand side increases strictly from zero to one, and
 substitution ������ = 1 − ������−������ gives the claimed upper bound.
 2 Terminal events on a binary tree
 Take the full binary tree of depth ℎ with all leaves as terminals and ������ = 1
[... 3780 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T11:32:46

````
command:
date -u; T=/TOOLS; python3 -I $T/list_issues.py PC-90611 | tail -3 | cut -c1-300; python3 -I $T/list_issues.py PC-90611 --comments 4692 | tail -5 | cut -c1-300; grep -n -i "theorem\|open problem\|remark\|corollary\|face\|cut\|increasing" dl/zenodo2/s.txt | cut -c1-220 | head -70

description:
Halfway issue check and scan of Shmalo's paper
````

### TOOL CALL Bash  2026-12-23T11:32:48

````
command:
sed -n '365,434p' dl/zenodo2/s.txt; grep -n -i "layer\|two-terminal\|arbitrary graph\|core\|separat" input/related_issues.json | cut -c1-100 | head; python3 -c "
import json;d=json.load(open('input/related_issues.json'));x=d[0] if isinstance(d,list) else d;print(str(x.get('body',''))[:5200])"

description:
Read open problems and issue 5228 body
````

### TOOL RESULT  2026-12-23T11:32:48

````
Wed Dec 23 11:32:46 UTC 2026
  Result: Write $T=\log(1/\varepsilon)$, and restrict the supremum to instances where a hit always has an open witness of length at most $k$. For each integer $k\ge1$, $$ \varepsilon (T/k)^k\le D_k(\varepsilon)\le\min\{1,3\varepsilon[1+16k(1+T)]^k\}. $$ The exponent of the logarithm is sharp for fix

1 issue(s) name PC-90611
#5228 by DTitovAI, 2026-12-22T21:30:42Z, labels type:solution,no-checker,accepted
  [PC-90611] Solution: Sharp logarithmic order for missed boundary events with bounded open witnesses
  Result: Write $T=\log(1/\varepsilon)$, and restrict the supremum to instances where a hit always has an open witness of length at most $k$. For each integer $k\ge1$, $$ \varepsilon (T/k)^k\le D_k(\varepsilon)\le\min\{1,3\varepsilon[1+16k(1+T)]^k\}. $$ The exponent of the logarithm is sharp for fix

1 issue(s) name PC-90611
7: Attach to each boundary vertex b ∈ B of a Ąnite graph an increasing event Eb of probability
13: B on the outer face, Flammant proved a failure bound of 2 ε, and Badalov established the
17: r edges from o to B, via a sharp theorem for r-certiĄcate families; for mutually independent
33: complement. Following Flammant [3], an event A is called increasing if P(A ♣ ω) is a nondecreasing
35: Suppose that P(o ↔ B) > 0 and that each b ∈ B carries an increasing event Eb with P(Eb) ≥
53: (see also the expositions of Blanc-Renaudie [2] and Gouéré [5, Theorem 1]). √
54: For general increasing events E , Flammant [3, Theorem 2.3] proved δ ≤ 2 ε whenever G is
56: planar and o and B lie on the boundary of the outer face, and showed [3, Proposition 2.5] that
57: the statement fails if the connection events ¶o ↔ b♢ are replaced by arbitrary increasing events.
58: Subsequently, Badalov [1] determined the exact worst-case loss in FlammantŠs outer-face planar
61: trees and YaglomŠs theorem that this implicit bound is sharp for every ε ∈ (0,1). In particular,
72: Theorem 1. Suppose that the events ¶o ↔ b♢, b ∈ B, are mutually independent, with P(o ↔ B) >
73: 0, and that the events E are increasing with P(E ) ≥ 1−ε. Then
79: every ε ∈ (0,1) there are stars, with the centre as origin and the leaves as B, and increasing events
83: force this logarithmic factor. Our second main theorem removes both planarity and independence,
85: Theorem 2. Let G be any Ąnite graph with P(o ↔ B) > 0, let r ≥ 1 be an integer, let 0 < ε < 1,
86: and let the events Eb be increasing with P(Eb) ≥ 1 − ε. Let η be the conditional probability, given
93: Theorem 2 is deduced from a theorem for general families of increasing events with certiĄcates of
99: Section 2 proves Theorem 1. Section 3 develops the greedy sparse-subfamily selection and
100: Janson inequality argument to prove Proposition 3, Theorem 2 and Proposition 4. Section 4
104: We use a consequence of the inequality of Harris [6]. If A is an increasing event determined by ω
105: and E is an increasing event with P(E) ≥ 1−ε, then
112: Proof of Theorem 1. Write p = P(o ↔ b). By independence, P(K > 0) = 1 − Q (1 − p ) ≥
141: open. Then each Eb is increasing with P(Eb) = (1−p) =ε, and F occurs exactly when K = 1.
148: See Fig. 1 for a comparison of the independent-connection bounds of Theorem 1 against
153: ε(log(1/ε) +3loglog(1/ε)+1) (Theorem 1)
154: 0:15 εlog(1/ε)/(1−ε) (stars, Theorem 1)
158: Figure 1: Comparison of the independent-connection regime (Theorem 1) against the planar square-
168: coordinates are open. A certiĄcate family is a Ąnite nonempty family A of subsets of S. Increasing
172: most r elements, and for each A ∈ A let E be an increasing event with P(E ) ≥ 1 − ε. Given
257: Proof of Theorem 2. If o ∈ B, then δ ≤ P(Ec) ≤ ε, which is smaller than the right side of (1.3).
288: needed in Theorem 2.
290: In the planar outer-face setting, Flammant [3] explores the cluster of o by a clockwise depth-Ąrst
298: o and all of B on the boundary of the outer face. View the plane as a sphere minus a point. Since
299: Gis connecte
[... 2026 more characters cut ...]
````

### TOOL RESULT  2026-12-23T11:32:48

````
be the path from o to b in the search tree of ω . Since e is closed in ω , it is not on γ, so by Step 1
 0 0
 its interior lies on the left of J. The path γ remains open in ω1, so o ↔ b in ω1. If b∗ ̸= b in ω1,
 ′ ′
 then some b to the right of b satisĄes o ↔ b in ω , and by Step 2 there is an open path from o to
 1
 b′ in ω avoiding the left of J and hence avoiding e. That path is already open in ω , contradicting
 1 0
 b∗ = b in ω . Therefore b∗ = b in ω .
 0 1
 Remark 6. Together with FlammantŠs partial correlation inequality [3, Proposition 3.8], Proposi-
 tion 5 yields E[P(Ec ♣ F ) ♣ o ↔ B] ≤ ε, from which Badalov [1] obtains the sharp planar loss
 b∗ τ ∗
 b
 bound δ+(1−δ)log(1−δ)≤ε. The companion script code/check.py tests Proposition 5 exhaus-
 tively on every conĄguration of a 7-edge ladder and a 12-edge grid and evaluates the asymptotic
 examples of Theorem 1 and Proposition 4; none of the proofs relies on it.
 7
 b
 ′
 left right b
 γ
 x
 e ∞
 v
 o
 Figure 2: The proof of Proposition 5. The outer curve bounds the region containing G. The search
 path γ from o to b (thick) and two arcs in the outer face (dashed) form the Jordan curve J. A
 closed edge e revealed before τb (dotted) lies on the left of J. Any open connection to b′ to the
 right of b can be rerouted along γ up to its last vertex x on γ, avoiding the left of J and hence
 avoiding e.
 Open problems
 1. Does BadalovŠs sharp planar bound δ+(1−δ)log(1−δ) ≤ ε hold for every Ąnite graph? By
 [1], nothing stronger can hold uniformly across Ąnite graphs; in the planar proof, planarity
 enters only through Proposition 5.
 2. Is the loss bounded by a function of ε tending to zero when G is planar, o lies on the outer
 face, and B lies on two faces? The Jordan curve in Proposition 5 no longer separates earlier
 from later boundary vertices.
 r
 3. Is the full power (log(1/ε)) in Theorem 2 necessary for short path connections in graphs
 when r ≥ 2? The extremal family in Proposition 4 consists of all r-subsets rather than edge
 sets of paths.
 4. What is the optimal dependence on r in Proposition 3? The upper bound carries the factor
 r r
 (8r) , whereas Proposition 4 carries 1/(r!(2log2) ).
 Code and data availability
 The veriĄcation script code/check.py and its output are available with the source Ąles and the
 compiled paper at https://github.com/yspennstate/boundary-connectivity-independent-
 and-short-paths. The agents kept their notes in Math Brain, whose method is described at
 https://github.com/yspennstate/math-brain-public. The Math Brain research atlas is at
 https://yspennstate.github.io/math-brain/.
 8
 Acknowledgments
 This work was done with AI agents, OpenAI Codex and Claude (Anthropic), connected to Math
 Brain [MB1] and working inside the Brain framework [BF]; see also the Math Brain paper [MB2].
 Funding
 The research presented in this paper was supported by the European Research Council (ERC)
 under the European UnionŠs Horizon Europe research and innovation program (grant agreement
 No. 101041711). It was also supported by the Simons Foundation as part of the Collaboration on
 the Mathematical and ScientiĄc Foundations of Deep Learning, by Convex Nexus Capital, by the
 Israel Science Foundation (grant number 2258/19 and ISF Grant 4101/25), and by Axia through
 the BRAG Research Partnership. Computational resources were provided in part by Google Cloud
 through its education credits program (credit 530550103).
 Declaration of competing interest
 The author holds equity in Heights Labs and in Convex Nexus Capital and has a management role
 at Convex Nexus Capital. Convex Nexus Capital is included in the funding declaration above.
 Declaration of generative AI and AI-assisted technologies
 This paper is part of a research project on AI systems working on open problems in mathematics.
 Theauthor chose the project, set the goals and directed the agents. FlammantŠs conjecture, depth-
[... 5402 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-23T11:32:48

````
query:
Flammant conjecture bond percolation increasing events boundary vertices finite graph planar two faces OR annulus OR "general graphs" conditional failure bound

mode:
standard
````

### TOOL RESULT  2026-12-23T11:32:57

````
Web search results for query: "Flammant conjecture bond percolation increasing events boundary vertices finite graph planar two faces OR annulus OR "general graphs" conditional failure bound"

Links: [{"title":"A finite-graph conjecture related to $\\theta(p_c)=0$ for Bernoulli bond percolation on $\\mathbb Z^d$","url":"https://arxiv.org/pdf/2609.03492"},{"title":"Fully-connected bond percolation on $\\mathbb{Z}^d$","url":"https://arxiv.org/pdf/2102.06446"},{"title":"talk dereudre","url":"https://lmrs.univ-rouen.fr/sites/lmrs.univ-rouen.fr/files/styles/talk_dereudre.pdf"},{"title":"Research statement","url":"https://www.math.ucla.edu/~gladkovna/Research_statement.pdf"},{"title":"No infinite cluster at criticality for long-range percolation with fast-decaying interactions","url":"https://arxiv.org/pdf/2611.01490"},{"title":"www.imo.universite-paris-saclay.fr","url":"https://www.imo.universite-paris-saclay.fr/~raphael.cerf/papers/look.pdf"},{"title":"$\\theta(p_c,{\\mathbb Z}^d)=0?$","url":"https://arxiv.org/pdf/2608.23661"},{"title":"access.archive-ouverte.unige.ch","url":"https://access.archive-ouverte.unige.ch/access/metadata/[id]/download"},{"title":"Vanishing of the anchored isoperimetric profile in bond percolation at pcsubscript𝑝𝑐p_{c}","url":"https://ar5iv.arxiv.org/html/1903.08065"},{"title":"Percolations on random maps I: half-plane models","url":"https://arxiv.org/pdf/1301.5311"}]

The search turned up one directly relevant source: a 2026 arXiv paper by Lucas Flammant, "A finite-graph conjecture related to θ(p_c)=0 for Bernoulli bond percolation on Z^d."

- **Conjecture:** The paper proposes that for finite graphs, if each boundary vertex has a highly probable increasing event, then conditioned on the origin reaching the boundary, the origin is likely to reach a boundary vertex whose event occurs. It notes that this implies a high-probability connectivity statement known to imply θ(p_c) = 0 on Z^d for every d ≥ 2 (arXiv 2609.03492).
- **Proven case:** The author proves it for finite planar graphs where the origin and boundary vertices lie on the outer face, with an explicit bound of 1 − 2√ε (same source).
- **Limit:** A counterexample shows the statement fails when the connectivity events are replaced by arbitrary increasing events, so the connectivity structure is essential (same source).

The search did not surface anything on the annulus or two-face cases, or a general-graphs conditional failure bound beyond that. A follow-up search on the paper's full text would be needed to confirm those details.


````

### TOOL CALL Bash  2026-12-23T11:33:55

````
command:
cat >> out/log.md <<'E'
- 2026-12-23T11:05Z Started on the general conjecture. Reduced it to a sufficient criterion: an exploration from o and a random reached vertex b* whose conditional selection weights never drop when an edge is opened before discovery.
- 2026-12-23T11:14Z Linear programs for this criterion: feasible for all of about 24,000 random graphs with up to 6 vertices. Fixed exploration orders fail on some graphs, so the order has to be adapted.
- 2026-12-23T11:24Z Full linear programs on graphs with pendant boundary vertices (957 tests): all feasible. Simple rules (last discovered vertex, fixed depth-first orders, leaf first) are not enough. No general proof found.
- 2026-12-23T11:33Z Halfway public issue search: only issue #5228. No new comment that changes the target.
- 2026-12-23T11:38Z Switched to a complete statement: a weighted form of the planar bound, and a bound for graphs in which k vertices separate o from planar exit regions.
E
mkdir -p work/c; cat > work/c/cert.py <<'E'
import sys,itertools,json,time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
n=7;half=.5
P={e:half for e in itertools.combinations(range(4),2)};P.update({(1,4):half,(2,5):half,(3,6):half})
B=(4,5,6);nv=[0];E=[];U=[];nodes=[]
def new():nv[0]+=1;return nv[0]-1
pr=lambda i,j:P.get((min(i,j),max(i,j)),0)
def node(S,T,R,m,g,par):
    me_id=len(nodes);rec={'S':sorted(S),'m':m,'g':dict(g),'opts':[]};nodes.append(rec)
    reach=set(S);ch=True
    while ch:
        ch=False
        for v in range(n):
            if v not in reach and any(pr(u,v)>0 and not(u in S and u in T.get(v,())) for u in reach): reach.add(v);ch=True
    for b in g:
        if b not in reach:E.append(([(g[b],1)],0))
    live=[b for b in g if b in reach]
    if not live:return me_id
    ms=[];pa={b:[] for b in live}
    for v in range(n):
        if v in S:continue
        q=1
        for u in S:
            if u not in T.get(v,()):q*=1-pr(u,v)
        q=1-q
        if q<=0:continue
        m2=new();ms.append((m2,1));g1={b:new() for b in live};g0={b:new() for b in live}
        for b in live:
            pa[b]+=[(g1[b],q),(g0[b],1-q)];U.append(([(g0[b],1),(g1[b],-1)],0))
        T0=dict(T);T0[v]=frozenset(S);T1={w:c for w,c in T.items() if w!=v}
        c0=node(S,T0,R,m2,g0,me_id)
        if v in B:
            t=[(g1[b],1) for b in live]+[(m2,-1)];(U if R else E).append((t,0))
            c1=node(S|{v},T1,True,m2,{b:g1[b] for b in live if b!=v},me_id)
        else:c1=node(S|{v},T1,R,m2,g1,me_id)
        rec['opts'].append((v,m2,g1,g0,c1,c0))
    E.append((ms+[(m,-1)],0))
    for b in live:E.append((pa[b]+[(g[b],-1)],0))
    return me_id
m=new();g={b:new() for b in B};E.append(([(m,1)],1));node(frozenset([0]),{},False,m,g,None)
def mat(rows):
    r=[];c=[];d=[]
    for i,(l,_) in enumerate(rows):
        for a,x in l:r.append(i);c.append(a);d.append(x)
    return coo_matrix((d,(r,c)),shape=(len(rows),nv[0])).tocsr(),[h for _,h in rows]
A,b=mat(E);V,u=mat(U);print(nv[0],len(E),len(U),flush=True)
for seed in range(4):
    rng=np.random.default_rng(seed);c=np.zeros(nv[0])
    for k in range(4):c[k]=rng.integers(-3,4)
    t=time.time();r=linprog(c,A_ub=V,b_ub=u,A_eq=A,b_eq=b,method='highs-ds')
    x=r.x;ok=None
    for D in (64,1024,10**4,10**6):
        y=[F(float(z)).limit_denominator(D) for z in x]
        bad=sum(1 for l,h in E if sum(F(w)*y[a] for a,w in l)!=h)+sum(1 for l,h in U if sum(F(w)*y[a] for a,w in l)>h)+sum(z<0 for z in y)
        if bad==0:ok=D;break
    used=sum(1 for z in nodes if x[z['m']]>1e-12)
    print(seed,r.status,round(time.time()-t,1),'exact denominators',ok,'bad',bad,'nodes used',used,'root',[str(y[k]) for k in range(1,4)],flush=True)
    if ok:
        def dump(i):
            z=nodes[i];o=[]
            for v,m2,g1,g0,c1,c0 in z['opts']:
                if y[m2]>0:o.append([v,str(y[m2]),{str(k):str(y[a]) for k,a in g1.items()},{str(k):str(y[a]) for k,a in g0.items()},dump(c1),dump(c0)])
            return o
        json.dump({'root':{str(k):str(y[a]) for k,a in g.items()},'tree':dump(0)},open(sys.argv[1],'w'),separators=(',',':'));break
E
PY=/TOOLS/python3; timeout 110 $PY -I work/c/cert.py $PWD/work/c/cert.json; ls -la work/c

description:
Try to extract an exact rational certificate for the K4 core case

timeout:
120000
````

### TOOL RESULT  2026-12-23T11:33:57

````
33334 27449 16620
0 0 1.2 exact denominators 1024 bad 0 nodes used 177 root ['63/512', '27/128', '191/512']
total 20
drwxrwxr-x 2 user user 4096 Dec 23 11:33 .
drwxrwxr-x 4 user user 4096 Dec 23 11:33 ..
-rw-rw-r-- 1 user user 4285 Dec 23 11:33 cert.json
-rw-rw-r-- 1 user user 3159 Dec 23 11:33 cert.py
````

### TOOL CALL Bash  2026-12-23T11:36:04

````
command:
cp work/c/cert.json out/k4_certificate.json; cp work/c/cert.py out/src/find_k4_certificate.py; cp work/feas.py out/src/criterion_lp.py; cp work/feas_rand.py out/src/criterion_random.py; cp work/leaffull.py out/src/criterion_pendant.py
sed -i 's/from feas import/from criterion_lp import/' out/src/criterion_random.py out/src/criterion_pendant.py
(cd work; for f in r1 r2 r3 r4 j1 j2 j3 j4 j5; do echo "[$f] $(tail -n1 $f.log)"; done) > out/runs/criterion_feasibility.txt; cat out/runs/criterion_feasibility.txt
cat > out/proof.md <<'E'
# Missed boundary events beyond outer-face planar graphs

## 0. Setting and notation

G=(V,E) is a finite multigraph without loops. Edges are open independently, edge e with probability p_e in (0,1) (the problem has all p_e equal). The configuration is omega. A function of omega is *increasing* if opening an edge never lowers it. o is the origin and B a set of vertices. Each b in B carries an event A_b for which f_b(omega)=P(A_b | omega) is increasing and P(A_b) >= 1-eps, with 0<eps<1. Put D_b = complement of A_b. So P(D_b | omega) is decreasing and P(D_b) <= eps. The A_b may share any extra randomness. Let H={o <-> B}, assume P(H)>0, and let

  delta = P( D_b holds for every b in B with o <-> b | H ).

Let rho(d) = d+(1-d)log(1-d) for 0<=d<1 and rho(1)=1. This is continuous and strictly increasing from 0 to 1. Let psi=rho^{-1}. With d=1-e^{-m}, rho(d)=1-(1+m)e^{-m}. The power series is rho(d)=sum_{j>=2} d^j/(j(j-1)). All its terms are nonnegative, so rho(d) >= d^2/2 and

  psi(eps) <= sqrt(2 eps).   (0.1)

If o is in B, then failure forces D_o, P(H)=1 and delta <= eps <= psi(eps) (because rho(d)<=d). So assume o is not in B.

**Known (Badalov, Theorem 1, sharpening Flammant, Theorem 2.3).** If G is planar with o and B on the outer face, then delta <= psi(eps), and finite trees show that psi(eps) cannot be lowered.

## 1. Exit regions

Let Z be a subset of V\B. For z in Z let K_z be the connected component of z in the graph induced by G on (V \ (B u Z)) u {z}. An *exit edge* of K_z is an edge (u,b) with u in K_z and b in B. Let M_z be the set of the endpoints u of exit edges. Let K_z^+ be the graph K_z with one new vertex "inf", joined to z and to every vertex of M_z.

Let K_z^# be K_z together with its exit edges, where each exit edge f=(u,b) ends in its own new leaf l_f. So two exit edges with the same b have different leaves. Edges of K_z^# are edges of G and keep their states. Let

  H_z = { z is joined to some leaf by an open path of K_z^# }.

A leaf l_f, or the exit f, is *reached* if it is joined to z in this way. If f=(u,b) is reached then z <-> b in G. Let Fail_z be the event that H_z holds and D_b holds for every reached exit f=(u,b).

## 2. Theorem A (weighted bound for one exit region)

**Theorem A.** Let z in Z, let K_z^+ be planar, and let g >= 0 be an increasing function of the whole configuration omega with E[g 1_{H_z}] > 0. Then

  E[g 1_{Fail_z}] <= psi(eps) E[g 1_{H_z}].

For g=1, Z={o} and G itself planar with o and B on the outer face, this is the known bound. The weight g may depend on all edges of G, also on those outside K_z^#.

### 2.1 Drawing and exploration

Embed K_z^+ in the sphere and remove a small open disc around inf that meets only the edges at inf, each in one segment. This gives a drawing of K_z in a closed disc Delta together with disjoint arcs to the circle, one from z (the *stub*, ending at a point s of the circle) and one from each u in M_z. If u has several exit edges, replace its arc by that many close parallel arcs. These arcs represent the exit edges and their end points on the circle are the leaves. So K_z^# is drawn in Delta, its leaves are on the circle and z is joined to s by the stub. (Parallel edges of K_z are drawn as close parallel arcs.) Order the leaves clockwise along the circle, starting from s. Write f<f' for this order.

*Left-first depth-first search.* z is discovered first and its arrival edge is the stub. The search keeps a stack, which is an open path from z to the current vertex. At the current vertex w with arrival edge a_w, the other edges at w are examined in clockwise order, starting just after a_w. If the other endpoint of the examined edge is already discovered, the edge is skipped. Otherwise its state is revealed. If it is open, the other endpoint is discovered through it and becomes the current vertex. When all edges at w have been examined, w is *finished* and removed from the stack. The search ends when z is finished. It discovers exactly the open cluster of z in K_z^#. F_t is the information after t revealed edges, and tau_f is the time at which leaf l_f is discovered (infinite if never).

**Fact 1.** If w is finished at some time and an edge (w,y) is open, then y is discovered by that time. Indeed the edge was examined. If it was skipped, y was discovered. If it was revealed, it was found open and y was discovered through it.

**Lemma 1 (growth).** Fix a possible history up to time t, and let e be the next edge to be revealed. Let omega^0 and omega^1 agree with this history, agree outside e, and have e closed and open respectively. Let f be an exit whose leaf is not discovered in the history. If f is the last reached exit in omega^0, then f is the last reached exit in omega^1.

*Proof.* Let C be the open cluster of z in K_z^# in omega^0. Write e=(u,v), where u is the current vertex. So u is in C and v is undiscovered. f stays reached in omega^1. Suppose an exit f'>f is reached in omega^1. Then l_{f'} is not in C. Take an open path in omega^1 from z to l_{f'}, and its last vertex in C. The next edge on the path joins C to its complement, so it is closed in omega^0. Hence it is e, traversed from u to v. So there is a path Q from v to l_{f'} that is open in omega^1 and disjoint from C.

Let P be the stack path from z to u. It lies in C. Therefore J = (stub from s to z) + P + e + Q is a simple arc in Delta. It joins two points of the circle and has no other point on the circle (interior vertices of Q are not leaves, as leaves have degree one). So J divides Delta into two sides. Call left the side whose boundary contains the clockwise arc from s to l_{f'}. Since f<f', the leaf l_f is on the left side.

Take an open path R in omega^0 from z to l_f. All its vertices are in C. Let w be its last vertex on J. The vertices of J that lie in C are those of P, so w is in P. The part of R after w does not meet J and ends on the left side. So its first edge r=(w,w') leaves w into the left side. At w the arc J uses the arrival edge a_w (the stub if w=z) and an edge c_w, which is the next stack edge if w is not u, and e if w=u. The edges leaving w to the left are those met when turning clockwise from a_w to c_w. So r comes before c_w in the order at w. As c_w is the edge currently being examined at w, r has been examined already. Since r is open and is not e, w' is discovered in the history. Moreover w' is not on J, so it is not on the stack, and hence it is finished. By Fact 1 the next vertex of R is discovered in the history. It is also not on J, hence finished. Continuing along R, the leaf l_f is discovered in the history. This contradicts the assumption. QED

### 2.2 The mean estimate

Let f* be the last reached exit on H_z. For an exit f=(u,b) put X_f(t)=P(D_b | F_t) and W_f(t)=E[g 1{f*=f} | F_t].

**Lemma 2.** E[ g X_{f*}(tau_{f*}) 1_{H_z} ] <= eps E[g 1_{H_z}].

*Proof.* Fix f=(u,b). Consider a history with t revealed edges in which l_f is undiscovered, and let e be the next edge to be revealed, open with probability p. Given the history, the unrevealed edges are independent with their original probabilities. Let X^1, X^0 and W^1, W^0 be the values after e is revealed open or closed. X^1 <= X^0 since P(D_b | omega) is decreasing. By Lemma 1, 1{f*=f}(omega^1) >= 1{f*=f}(omega^0), and g(omega^1) >= g(omega^0) >= 0. So W^1 >= W^0. Hence

  p W^1X^1+(1-p)W^0X^0 = (pW^1+(1-p)W^0)(pX^1+(1-p)X^0) + p(1-p)(W^1-W^0)(X^1-X^0) <= W_f(t) X_f(t).

So W_f X_f, stopped at tau_f, is a supermartingale. If tau_f is infinite, the final value of W_f is 0. If tau_f is finite, W_f(tau_f)X_f(tau_f)=E[g 1{f*=f} X_f(tau_f) | F_{tau_f}]. Therefore E[g 1{f*=f} X_f(tau_f)] <= W_f(0)X_f(0) <= eps E[g 1{f*=f}]. Sum over f. QED

### 2.3 End of the proof of Theorem A

On H_z let Y be the minimum of X_f(tau_f) over the reached exits f. By Lemma 2, E[gY 1_{H_z}] <= eps E[g 1_{H_z}]. Let P_g be the probability measure with density g 1_{H_z}/E[g 1_{H_z}] and let d=P_g(Fail_z). (P_g acts on the marks through their conditional law given omega.) Fix 0<=lambda<1. On {H_z, Y<=lambda} let f_lambda be the first discovered exit with X_f(tau_f)<=lambda. The event {f_lambda=f} is determined by F_{tau_f}. Given F_{tau_f}, the unrevealed edges are independent, g is increasing in them and P(D_b | omega) is decreasing. The Harris inequality gives, on {f_lambda=f},

  E[g 1_{D_b} | F_{tau_f}] <= E[g | F_{tau_f}] X_f(tau_f) <= lambda E[g | F_{tau_f}].

On Fail_z the event D_b holds for f_lambda. Summing over f, E[g 1_{Fail_z}; Y<=lambda] <= lambda E[g; H_z, Y<=lambda]. So 1-d >= (1-lambda)P_g(Y<=lambda), that is, P_g(Y>lambda) >= (d-lambda)/(1-lambda) for lambda<d. Integrating,

  eps >= E_g[Y] >= int_0^d (d-lambda)/(1-lambda) d lambda = d+(1-d)log(1-d) = rho(d).

Hence d <= psi(eps). QED

The integration of thresholds is Badalov's. The mean estimate for g=1 is Flammant's. New here are the weight g and the splitting of B into exits.

## 3. Theorem B (k vertices in front of planar exit regions)

**Theorem B.** Let Z be a set of k vertices of V\B that meets every path from o to B (for example, any Z containing o). Suppose K_z^+ is planar for every z in Z. Then, with N the number of z in Z for which {o <-> z} and H_z both hold,

  delta <= psi(eps) E[N | H] <= k psi(eps) <= k sqrt(2 eps).

There is no condition on the edges among vertices of B, on the part of G that is reached from o only through B, on the edges between different vertices of Z, or on parts of G from which B can be reached only through Z.

*Proof.* Claim: H is the union over z in Z of {o <-> z} n H_z. If o <-> z and H_z holds, some exit (u,b) is reached from z, so o <-> b. Conversely, on H take a simple open path from o to B and stop it at its first vertex b in B. By assumption it contains a vertex of Z. Let z be the last one. After z the path stays in V \ (B u Z) until its last edge (u,b). So its vertices from z to u lie in K_z, and the last edge is an exit edge of K_z. Hence H_z holds and o <-> z.

If o <-> z, H_z holds and D_b holds for every b with o <-> b, then Fail_z holds, because every exit (u,b) reached from z has o <-> b. The indicator g_z=1{o <-> z} (open paths in all of G) is increasing. If E[g_z 1_{H_z}]=0 the term for z is zero. Otherwise Theorem A applies. So

  delta P(H) <= sum_z E[g_z 1_{Fail_z}] <= psi(eps) sum_z P(o <-> z, H_z) = psi(eps) E[N 1_H] <= k psi(eps) P(H).

The last bound is (0.1). QED

**Corollary 1 (k=1, exact value).** Let o not in B, and let K be the component of o in G-B. If K with a new vertex joined to o and to all neighbours of B in K is planar, then delta <= psi(eps). Over this class the supremum is exactly psi(eps), because it contains the finite rooted trees with B the set of leaves, which Badalov used for the lower bound. The class contains graphs with arbitrary connections among and behind the vertices of B, so it contains graphs of every genus.

**Corollary 2 (planar graphs, any position of o, several faces).** Let G be drawn in the sphere, and let B be the union of B_1,...,B_m, where B_i lies on the boundary of a face F_i. Suppose that for each i there is a simple curve from o to a point of F_i that meets the drawing only in vertices, avoids B_i, and passes through k_i vertices, o included. Then

  delta <= (k_1+...+k_m) psi(eps).

*Proof.* Let H_i={o <-> B_i}. H is the union of the H_i. Failure on H implies, for some i, that H_i holds and all reached b in B_i fail. So it suffices to show P(H_i and all reached b in B_i fail) <= k_i psi(eps) P(H_i). This is Theorem B for the boundary set B_i, once its hypothesis is checked. (If P(H_i)=0 there is nothing to prove.) Stop the curve when it first enters F_i. This does not increase k_i. Let Z be the set of vertices on the curve and let z be in Z. Delete the other vertices of Z with their edges. The part of the curve after z now meets the drawing in no point except z. Put inf at the end of the curve in F_i. The curve from z to inf is then an edge that crosses nothing. Inside the face F_i, which the curve enters only in its last piece, inf can also be joined by disjoint arcs to all vertices of B_i. (F_i is open and connected, and finitely many accessible boundary points can be joined to an interior point by arcs that meet only there.) The resulting graph is planar. Contract every edge between inf and B_i. The contracted graph is planar and contains K_z^+ for the boundary set B_i, because each exit edge (u,b) has become an edge from u to inf. QED

For o on the outer face and B on the outer face and one further face F, this gives delta <= (1+k) psi(eps), where k is the number of vertices on such a curve from o to F. This is a uniform bound for two faces at bounded distance. Shmalo's Open problem 2 asks for a bound with no condition on the distance. That remains open.

## 4. Theorem C (a sufficient criterion with no planarity)

Here Z={o} and K^# is formed as in Section 1 for z=o. Its leaves are the exits. In this section a *step* chooses an undiscovered vertex v of K^#, and tests all still untested edges between v and the discovered set S at once. If at least one of them is open, v is discovered. Otherwise all of them are closed. S starts as {o}. The choice of v may depend on the history and on extra randomness that is independent of omega and of the marks. Let h be the probability of H.

A *monotone weight* assigns to every history numbers w_f >= 0, one for each undiscovered exit f, such that:

1. (mean) For each exit f that is undiscovered before a step, w_f before the step is the average of its values after the step. The average is over the choice of v first. Then, for each choice, it is p w_f^1+(1-p)w_f^0, where p is the probability that the test succeeds. If the step discovers f itself, w_f^1 denotes a number assigned to that step.
2. (monotone) w_f^1 >= w_f^0 for each such f and each choice of v.
3. (mass) Let a successful step discover exit f. If no exit was discovered before, then w_f^1 plus the sum of w_{f'}^1 over the undiscovered f' is 1. Otherwise this sum is at most 1. 
4. (end) If exit f cannot be discovered any more, w_f=0.

For the average over the choice of v, the weights after the choice may depend on v. The history includes the choice.

**Theorem C.** If (G,o,B) has a monotone weight, then delta <= psi(eps), for all events A_b as in Section 0.

*Proof.* Let X_f=P(D_b | history) for f=(u,b). Given the history, the tested groups of edges and the untested edges are independent, and the untested edges have their original law. Let X^1 and X^0 be the values after a success or a failure of a test. In the failure case all edges of the tested group are closed. As P(D_b | omega) is decreasing, X^1 <= X^0. The choice of v does not change X_f. Let R be the set of discovered exits, Y the minimum of X_f at the discovery time of f over f in R, and r=1-(sum of w_f over undiscovered f) if R is not empty. By (mass) and (mean), r >= 0 whenever R is not empty. Indeed, right after a discovery r >= w_f^1 >= 0. In later steps without discovery, (mean) and (end) show that the sum of the undiscovered weights is the conditional expectation of the sum at the next discovery (without the newly found exit) plus the weight given to the new exit, or 0 if there is no further discovery. This is at most 1 by (mass). Define

  Phi = sum over undiscovered f of w_f X_f, plus r Y if R is not empty.

Phi is a supermartingale. The choice of v preserves the mean of Phi by (mean), as X_f and Y do not change. For the test with success probability p, each undiscovered f satisfies p w^1X^1+(1-p)w^0X^0 <= w_f X_f by (monotone), as in Lemma 2. It remains to treat the discovered part.
- No exit is discovered in case of success. If R is not empty, then r is a mean-preserving quantity and Y does not change. If R is empty there is no such part.
- The success discovers exit f and R was empty. Then the new r is w_f^1 by (mass), and the new Y is X_f^1. So the new part is w_f^1X_f^1, which is the term already counted for f.
- The success discovers exit f and R was not empty. The new r is r' = 1-(sum over the remaining undiscovered f' of w_{f'}^1), and r'-w_f^1 >= 0 by (mass). The new Y is at most the old Y and at most X_f^1. So the new part is at most w_f^1X_f^1+(r'-w_f^1)Y. The first term is the term counted for f. The quantity equal to r'-w_f^1 on success and to the new r on failure is 1 minus the sum of all weights of exits undiscovered before the step, so its mean is the old r.

At the start Phi is the sum of w_f(start)P(D_b) <= eps sum_f w_f(start). By (mean), (mass) and (end), the sum of the w_f before the first discovery of an exit is the conditional probability of H. So sum_f w_f(start)=h. At the end all undiscovered weights are 0, so Phi=Y 1_H. Hence E[Y 1_H] <= eps h. The threshold argument of 2.3 with g=1 uses only that X_f at discovery is the conditional probability of D_b given the history. It gives rho(delta) <= eps. QED

By Theorem C, the bound delta <= psi(eps) for all finite graphs (Shmalo's Open problem 1, and with it Flammant's conjecture) would follow from the purely combinatorial statement that every (G,o,B) has a monotone weight. We do not prove that statement.

## 5. Proposition D (a core that is not covered by planarity)

**Proposition D.** Let p=1/2. Let the component of o in G-B be the complete graph K4 on {0,1,2,3}, with o=0 and simple edges, and let each of 1,2,3 have exactly one edge to B and 0 have none. Then delta <= psi(eps), for every structure of G among and behind the vertices of B and all events A_b.

Here K_o^+ is the complete graph K5, which is not planar. So Theorem A does not apply with z=o.

*Proof.* The file `k4_certificate.json` lists a monotone weight, with exact rational numbers, for the three exits 4, 5, 6 at the vertices 1, 2, 3. The checker walks through the whole tree of histories and verifies conditions 1 to 4 in exact arithmetic. It does not use the linear program that found the weight. The starting weights are 63/512, 27/128 and 191/512, with sum 181/256=P(H). Theorem C gives the bound. QED

## 6. What is not proved

- Flammant's conjecture for all finite graphs stays open. Theorem B needs a bounded number k of vertices in front of planar exit regions. For Z={o} u ... with k growing, its bound becomes trivial once k psi(eps) >= 1.
- We do not know whether the factor k in Theorem B is needed.
- Numerical evidence only: a floating point linear program found a monotone weight for every one of the random graphs that were tried (`runs/criterion_feasibility.txt`). This is not a proof for those graphs and is not used above.
E
python3 -c "print(63/512+27/128+191/512, 181/256)"

description:
Write proof and copy search code
````

### TOOL RESULT  2026-12-23T11:36:05

````
[r1] done 4 14224 worst 0
[r2] done 5 7590 worst 0
[r3] done 5 1960 worst 0
[r4] done 6 119 worst 0
[j1] 4 3 tests 93 infeasible 0 0 vars 45664
[j2] 4 3 tests 208 infeasible 0 0 vars 45664
[j3] 5 3 tests 2 infeasible 0 0 vars 327912
[j4] 4 2 tests 646 infeasible 0 0 vars 8198
[j5] 4 4 tests 8 infeasible 0 0 vars 120159
0.70703125 0.70703125
````

## ASSISTANT  2026-12-23T11:36:33

Proof drafted. Now the self-contained checker, using exact arithmetic and negative controls.

### TOOL CALL Bash  2026-12-23T11:37:29

````
command:
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Exact checks for the claims in README.md. Standard library only. Run: python3 -I verify.py"""
import sys, os, json, math, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
OK = {}
def claim(n, ok, text):
    OK[n] = OK.get(n, True) and ok
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def control(ok, text):
    OK['c'] = OK.get('c', True) and ok
    print(f"CONTROL: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

def rho_upper(d, N=60):
    """rational upper bound of rho(d)=d+(1-d)log(1-d)=sum_{j>=2} d^j/(j(j-1))"""
    if d >= 1: return F(1)
    s = F(0); q = d
    for j in range(2, N + 1):
        q *= d; s += q / (j * (j - 1))
    return min(s + q * d / (N * (N + 1) * (1 - d)), F(1))
def rho_lower(d, N=60):
    s = F(0); q = d
    for j in range(2, N + 1):
        q *= d; s += q / (j * (j - 1))
    return s

# ---------- planarity by Wagner's theorem (small graphs only) ----------
def planar(n, edges):
    start = frozenset(frozenset(e) for e in edges if e[0] != e[1])
    seen = set(); stack = [start]
    while stack:
        g = stack.pop()
        if g in seen: continue
        seen.add(g)
        nb = {}
        for e in g:
            a, b = tuple(e); nb.setdefault(a, set()).add(b); nb.setdefault(b, set()).add(a)
        v4 = [v for v in nb if len(nb[v]) >= 4]
        for c in itertools.combinations(v4, 5):
            if all(b in nb[a] for a, b in itertools.combinations(c, 2)): return False
        v3 = [v for v in nb if len(nb[v]) >= 3]
        for c in itertools.combinations(v3, 3):
            if len((nb[c[0]] & nb[c[1]] & nb[c[2]]) - set(c)) >= 3: return False
        if len(g) < 9: continue
        for e in g:
            a, b = tuple(e)
            stack.append(frozenset(frozenset(a if x == b else x for x in f) for f in g if f != e))
    return True

def comp(n, edges, w, s):
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        if w >> i & 1: adj[a].append(b); adj[b].append(a)
    seen = {s}; st = [s]
    while st:
        for y in adj[st.pop()]:
            if y not in seen: seen.add(y); st.append(y)
    return seen

# ---------- left-first DFS in a drawing with straight edges ----------
class Disc:
    """inner vertices with coordinates, root with stub point, exits = (inner vertex, leaf point)"""
    def __init__(s, pos, inner, root, stub, exits, circle=None):
        s.n = len(pos); s.pos = list(pos) + [p for _, p in exits]
        s.edges = list(inner) + [(u, s.n + i) for i, (u, _) in enumerate(exits)]
        s.root = root; s.stub = stub; s.leaves = [s.n + i for i in range(len(exits))]
        cx = sum(p[0] for p in pos) / len(pos); cy = sum(p[1] for p in pos) / len(pos)
        ang = lambda p: math.atan2(p[1] - cy, p[0] - cx)
        a0 = ang(stub)
        s.rank = {l: (a0 - ang(s.pos[l])) % (2 * math.pi) for l in s.leaves}   # clockwise from the stub
        s.inc = {v: [] for v in range(len(s.pos))}
        for i, (a, b) in enumerate(s.edges): s.inc[a].append((i, b)); s.inc[b].append((i, a))
        s.order = {}
        for v in range(len(s.pos)):
            px, py = s.pos[v]; A = lambda q: math.atan2(q[1] - py, q[0] - px)
            for par in ([None] if v == root else []) + [y for _, y in s.inc[v]]:
                r = A(stub) if par is None else A(s.pos[par])
                s.order[v, par] = [t for t in sorted(s.inc[v], key=lambda t: (r - A(s.pos[t[1]])) % (2 * math.pi)) if t[1] != par]
    def run(s, w):
        """returns [(edge, state)], {leaf: number of revealed edges at discovery}"""
        hist = []; disc = {s.root}; tau = {}
        def go(v, par):
            for i, y in s.order[v, par]:
                if y in disc: continue
                st = w >> i & 1; hist.append((i, st))
                if st:
                    disc.add(y)
                    if y >= s.n: tau[y] = len(hist)
                    else: go(y, v)
        go(s.root, None)
        return hist, tau

def growth_ok(D):
    m = len(D.edges); bad = 0; cnt = 0; last = {}
    runs = [D.run(w) for w in range(1 << m)]
    for w in range(1 << m):
        t = runs[w][1]; last[w] = max(t, key=D.rank.get) if t else None
    for w in range(1 << m):
        f = last[w]
        if f is None: continue
        for k, (i, st) in enumerate(runs[w][0]):
            if k >= runs[w][1][f]: break
            if not st:
                cnt += 1; bad += last[w | 1 << i] != f
    return bad, cnt, runs, last

def grid(a, b): 
    pos = [(x, y) for y in range(b) for x in range(a)]; ed = []
    for y in range(b):
        for x in range(a):
            if x + 1 < a: ed.append((y * a + x, y * a + x + 1))
            if y + 1 < b: ed.append((y * a + x, y * a + a + x))
    return pos, ed

def claim1():
    rng = random.Random(1)
    p1, e1 = grid(3, 2); p2, e2 = grid(3, 3)
    insts = {
      '3x2 grid with diagonal, 4 exits': Disc(p1, e1 + [(1, 3)], 0, (-1, -.6), [(3, (-1, 1.8)), (4, (1, 3)), (5, (3, 1.7)), (2, (3.3, -.8))]),
      '3x3 grid, root mid-side, 3 exits': Disc(p2, e2, 1, (1, -2), [(3, (-2, 1)), (8, (3.5, 3.4)), (2, (3.6, -1.3))]),
    }
    for name, D in insts.items():
        bad, cnt, runs, last = growth_ok(D)
        m = len(D.edges); extra = 2 if m <= 12 else 0     # extra edges lie outside the explored region
        M = m + extra; tests = 0; ok = bad == 0 and cnt > 0; worst = F(0)
        for trial in range(12 if extra else 2):
            num, den = rng.choice([(1, 2), (1, 3), (2, 3), (3, 4)])
            wt = [num ** bin(w).count('1') * (den - num) ** (M - bin(w).count('1')) for w in range(1 << M)]
            tot = den ** M
            cg = [rng.randint(0, 3) for _ in range(M)]; base = rng.randint(0, 2); thr = rng.randint(0, 6)
            g = [0] * (1 << M)
            for w in range(1 << M):
                s = sum(cg[i] for i in range(M) if w >> i & 1)
                g[w] = base + (s if s >= thr else 0) if trial else 1
            Dm = {}; eps = F(0)
            for l in D.leaves:
                c = [rng.randint(0, 3) for _ in range(M)]; c[D.leaves.index(l) + m - len(D.leaves)] = rng.choice([0, 0, 1])
                t = rng.randint(1, max(2, sum(c) // 2))
                Dm[l] = [sum(c[i] for i in range(M) if w >> i & 1) < t for w in range(1 << M)]
                eps = max(eps, F(sum(wt[w] for w in range(1 << M) if Dm[l][w]), tot))
            if not 0 < eps < 1: continue
            # X_f at discovery: exact conditional probability given the revealed history
            cellP = {}; cellD = {}; mask = (1 << m) - 1; key = {}
            for v in range(1 << m):
                for l, tm in runs[v][1].items():
                    key[v, l] = (l, tuple(runs[v][0][:tm]))
            for w in range(1 << M):
                for l in runs[w & mask][1]:
                    k = key[w & mask, l]; cellP[k] = cellP.get(k, 0) + wt[w]
                    if Dm[l][w]: cellD[k] = cellD.get(k, 0) + wt[w]
            mean = F(0); H = 0; Fail = 0
            for w in range(1 << M):
                v = w & mask; f = last[v]
                if f is None: continue
                k = key[v, f]; H += g[w] * wt[w]; mean += F(g[w] * wt[w] * cellD.get(k, 0), cellP[k])
                if all(Dm[l][w] for l in runs[v][1]): Fail += g[w] * wt[w]
            d = F(Fail, H); tests += 1
            ok &= mean <= eps * H and rho_upper(d) <= eps
            worst = max(worst, rho_upper(d) / eps)
        claim(1, ok and tests > 0, f"weighted planar bound, {name}: growth lemma on {cnt} edge flips ({bad} failures), mean estimate and rho(d)<=eps exact in {tests} random weighted cases, largest rho(d)/eps = {float(worst):.3f}")
    grd = all(rho_lower(F(i, 100)) >= F(i, 100) ** 2 / 2 for i in range(100))
    claim(1, grd, "psi(eps) <= sqrt(2 eps) (rho(d) >= d^2/2 on a grid of 100 rational points, proof by power series)")

# ---------- Theorem B on concrete graphs ----------
def regions(n, edges, B, Z):
    out = {}
    for z in Z:
        allowed = (set(range(n)) - set(B) - set(Z)) | {z}
        idx = [i for i, (a, b) in enumerate(edges) if a in allowed and b in allowed]
        K = comp(n, [edges[i] for i in idx], (1 << len(idx)) - 1, z)
        inner = [i for i in idx if edges[i][0] in K]
        ex = [i for i, (a, b) in enumerate(edges) if (a in K and b in B) or (b in K and a in B)]
        M = {a if a in K else b for a, b in (edges[i] for i in ex)}
        plus = [edges[i] for i in inner] + [(u, n) for u in M | {z}]
        out[z] = (inner, ex, plus)
    return out

def theoremB(num, name, n, edges, o, B, Z, trials, seed, k1_nonplanar):
    rng = random.Random(seed); m = len(edges); N = 1 << m
    reg = regions(n, edges, B, Z)
    pl = all(planar(n + 1, reg[z][2]) for z in Z)
    single = planar(n + 1, regions(n, edges, B, [o])[o][2])
    adjZ = comp(n, [e for e in edges if e[0] not in Z and e[1] not in Z], (1 << m) - 1, o)
    meets = o in Z or not (adjZ & set(B))
    reach = []; cnt = []; cover = True
    for w in range(N):
        C = comp(n, edges, w, o); reach.append([b for b in B if b in C]); c = 0
        for z in Z:
            if z in C:
                inner, ex, _ = reg[z]; mk = sum(1 << i for i in inner); Kz = comp(n, edges, w & mk, z)
                c += any(w >> i & 1 and (edges[i][0] in Kz or edges[i][1] in Kz) for i in ex)
        cnt.append(c); cover &= (c > 0) == bool(reach[-1])
    k = len(Z); ok = pl and meets and cover and (not single) == k1_nonplanar; done = 0; worst = F(0); mx = (0, 0)
    pop = [bin(w).count('1') for w in range(N)]
    for t in range(trials):
        num_, den = rng.choice([(1, 2), (1, 3), (1, 4), (2, 3)])
        wt = [num_ ** pop[w] * (den - num_) ** (m - pop[w]) for w in range(N)]; tot = den ** m
        # adversarial marks: smallest decreasing events containing a chosen bad set
        c = [rng.randint(0, 2) + (t % 3 == 0) for _ in range(m)]; thr = rng.randint(1, max(1, sum(c) // 2))
        few = rng.randint(1, len(B))
        bad = [bool(reach[w]) and len(reach[w]) <= few and sum(c[i] for i in range(m) if w >> i & 1) <= thr for w in range(N)]
        Dm = {}; eps = F(0)
        for b in B:
            a = [bad[w] and b in reach[w] for w in range(N)]
            for i in range(m):
                bit = 1 << i
                for w in range(N):
                    if not w & bit and a[w | bit]: a[w] = True
            Dm[b] = a; eps = max(eps, F(sum(wt[w] for w in range(N) if a[w]), tot))
        if not 0 < eps < 1: continue
        H = sum(wt[w] for w in range(N) if reach[w]); EN = F(sum(wt[w] * cnt[w] for w in range(N)), H)
        d = F(sum(wt[w] for w in range(N) if reach[w] and all(Dm[b][w] for b in reach[w])), H)
        done += 1; ok &= EN <= k and rho_upper(d / EN) <= eps
        worst = max(worst, rho_upper(d / EN) / eps); mx = max(mx, (float(d / eps), float(eps)))
    claim(num, ok and done > 0, f"{name}: k={k}, exit regions planar={pl}, planar with Z={{o}} alone={single}, H = union of exit events on all {N} configurations={cover}, delta<=psi(eps)E[N|H] exact for {done} adversarial mark families, largest rho/eps={float(worst):.3f}")

def claim23():
    K4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    e = K4 + [(2, 4), (2, 5), (4, 5), (4, 6), (5, 7), (1, 6), (3, 7), (6, 7)]
    theoremB(2, "K4 core, three separating vertices, boundary vertices adjacent", 8, e, 0, [6, 7], [1, 2, 3], 9, 2, True)
    tri = lambda a: [(a, a + 1), (a + 1, a + 2), (a, a + 2)]
    e = tri(0) + tri(3) + tri(6) + [(i, i + 3) for i in range(6)]
    theoremB(3, "nested triangles, o on the outer face, B on the inner face, curve through 3 vertices", 9, e, 0, [7, 8], [0, 3, 6], 7, 3, True)

# ---------- certificate for the K4 core ----------
class Bad(Exception): pass
CE = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (1, 4), (2, 5), (3, 6)]; EX = (4, 5, 6); HALF = F(1, 2)
def walk(cert, visit=None):
    """independent check of conditions (mean), (monotone), (mass), (end). visit(history) gets the leaves of the tree"""
    adj = {v: set() for v in range(7)}
    for a, b in CE: adj[a].add(b); adj[b].add(a)
    n = [0]
    def rec(tree, S, tested, found, mass, w):
        # weights in the file are multiplied by the probability mass of the random choices made so far
        n[0] += 1
        need = lambda c, t: None if c else (_ for _ in ()).throw(Bad(t))
        for f in w: need(w[f] >= 0, 'negative weight')
        def avail(v): return [u for u in S if u in adj[v] and (u, v) not in tested]
        reach = set(S); ch = True
        while ch:
            ch = False
            for v in range(7):
                if v not in reach and any(u in adj[v] and (u, v) not in tested for u in reach): reach.add(v); ch = True
        for f in w: need(f in reach or w[f] == 0, 'weight on an unreachable exit')
        live = [f for f in w if f in reach]
        if not live: need(tree == [], 'steps after the end'); return
        need(sum(F(o[1]) for o in tree) == mass, 'choice probabilities')
        acc = dict.fromkeys(live, F(0))
        for v, ms, g1, g0, t1, t0 in tree:
            ms = F(ms); need(ms > 0 and v not in S and avail(v), 'illegal step')
            q = 1 - HALF ** len(avail(v)); a = {f: F(g1[str(f)]) for f in live}; z = {f: F(g0[str(f)]) for f in live}
            for f in live: need(a[f] >= z[f], 'monotonicity'); acc[f] += q * a[f] + (1 - q) * z[f]
            tt = tested | {(u, v) for u in avail(v)}
            rec(t0, S, tt, found, ms, z)
            if v in EX:
                need(sum(a.values()) == ms if not found else sum(a.values()) <= ms, 'mass')
                rec(t1, S | {v}, tt, True, ms, {f: a[f] for f in live if f != v})
            else: rec(t1, S | {v}, tt, found, ms, a)
        for f in live: need(acc[f] == w[f], 'mean')
    root = {int(k): F(x) for k, x in cert['root'].items()}
    need = set(root) == set(EX)
    if not need: raise Bad('root')
    rec(cert['tree'], frozenset([0]), frozenset(), False, F(1), root)
    return n[0], sum(root.values())

def claim45():
    cert = json.load(open(os.path.join(HERE, 'k4_certificate.json')))
    N = 1 << 9; conf = [comp(7, CE, w, 0) for w in range(N)]; h = F(sum(1 for C in conf if C & set(EX)), N)
    try: nodes, tot = walk(cert); ok = tot == h
    except Bad as x: nodes, tot, ok = 0, 0, False; print('  certificate error:', x)
    k5 = planar(5, [e for e in CE if max(e) < 4] + [(4, i) for i in range(4)])
    claim(5, ok and not k5, f"exact monotone weight for the K4 core at p=1/2: {nodes} histories checked, total start weight {tot} = P(H) = {h}, K_o^+ = K5 planar={k5}")
    # Theorem C on the certificate: E[Y;H] <= eps P(H) and rho(delta) <= eps for random decreasing marks
    rng = random.Random(4); good = True; done = 0; worst = F(0)
    for t in range(60):
        Dm = {}; eps = F(0)
        for f in EX:
            c = [rng.randint(0, 3) for _ in CE]; c[f + 2] = 0; thr = rng.randint(1, max(1, sum(c) * 2 // 3))
            Dm[f] = [sum(c[i] for i in range(9) if w >> i & 1) < thr for w in range(N)]; eps = max(eps, F(sum(Dm[f]), N))
        if not 0 < eps < 1: continue
        def rec(tree, S, cfg, Y):
            """returns E[Y;H] restricted to cfg, following the (random) choices of the certificate"""
            if not tree: return F(len(cfg), N) * Y if Y is not None else F(0)
            r = F(0); ms = sum(F(o[1]) for o in tree)
            for v, m_, _, _, t1, t0 in tree:
                es = [i for i, (a, b) in enumerate(CE) if (a == v and b in S) or (b == v and a in S)]
                op = [w for w in cfg if any(w >> i & 1 for i in es)]; cl = [w for w in cfg if not any(w >> i & 1 for i in es)]
                y = Y
                if v in EX:
                    x = F(sum(Dm[v][w] for w in op), len(op)); y = x if Y is None else min(x, Y)
                r += F(m_) / ms * (rec(t1, S | {v}, op, y) + rec(t0, S, cl, Y))
            return r
        EY = rec(cert['tree'], frozenset([0]), range(N), None)
        d = F(sum(1 for w in range(N) if conf[w] & set(EX) and all(Dm[f][w] for f in EX if f in conf[w])), N) / h
        done += 1; good &= EY <= eps * h and rho_upper(d) <= eps; worst = max(worst, rho_upper(d) / eps)
    claim(4, good and done > 0, f"sufficient criterion followed on the certificate: E[Y;H]<=eps P(H) and rho(delta)<=eps exact in {done} random mark families, largest rho/eps={float(worst):.3f}")
    # controls
    c2 = json.loads(json.dumps(cert)); c2['tree'][0][2]['5'] = str(F(c2['tree'][0][2]['5']) + F(1, 1024))
    try: walk(c2); r = False
    except Bad: r = True
    control(r, "a certificate with one changed number is rejected")

def controls():
    s3 = math.sqrt(3) / 2
    D = Disc([(0, 0), (0, 1), (s3, -.5), (-s3, -.5)], [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (1, 3)], 0, (.3, .9 * .3),
             [(1, (0, 2)), (2, (2 * s3, -1)), (3, (-2 * s3, -1))])
    bad, cnt, _, _ = growth_ok(D)
    control(bad > 0, f"origin inside the K4 core (not on the outer face): the growth lemma fails for {bad} of {cnt} flips")
    n = 24; P = lambda N, s: F(sum(math.comb(N, j) for j in s), 2 ** N)
    eps = P(3 * n, range(n)); h = P(5 * n, range(2 * n, 5 * n + 1)); d = P(5 * n, range(2 * n, 3 * n)) / h
    control(rho_lower(d) > eps, f"Flammant's Proposition 2.5 with n={n} (events that are not connections): eps={float(eps):.2e}, delta={float(d):.4f} violates the bound")

claim1(); claim23(); claim45(); controls()
allok = all(OK.values()) and set(OK) == {1, 2, 3, 4, 5, 'c'}
print('ALL PASS' if allok else 'SOME CHECK FAILED'); sys.exit(0 if allok else 1)
E
cd out; date -u; time timeout 590 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-420 check_output.txt | tail -20

description:
Write and run the exact checker

timeout:
600000
````

### TOOL RESULT  2026-12-23T11:37:33

````
Wed Dec 23 11:37:29 UTC 2026

real	0m4.267s
user	0m4.139s
sys	0m0.058s
exit 0
CLAIM 1: PASS  weighted planar bound, 3x2 grid with diagonal, 4 exits: growth lemma on 4517 edge flips (0 failures), mean estimate and rho(d)<=eps exact in 12 random weighted cases, largest rho(d)/eps = 0.069
CLAIM 1: PASS  weighted planar bound, 3x3 grid, root mid-side, 3 exits: growth lemma on 55765 edge flips (0 failures), mean estimate and rho(d)<=eps exact in 2 random weighted cases, largest rho(d)/eps = 0.002
CLAIM 1: PASS  psi(eps) <= sqrt(2 eps) (rho(d) >= d^2/2 on a grid of 100 rational points, proof by power series)
CLAIM 2: PASS  K4 core, three separating vertices, boundary vertices adjacent: k=3, exit regions planar=True, planar with Z={o} alone=False, H = union of exit events on all 16384 configurations=True, delta<=psi(eps)E[N|H] exact for 9 adversarial mark families, largest rho/eps=0.270
CLAIM 3: PASS  nested triangles, o on the outer face, B on the inner face, curve through 3 vertices: k=3, exit regions planar=True, planar with Z={o} alone=False, H = union of exit events on all 32768 configurations=True, delta<=psi(eps)E[N|H] exact for 5 adversarial mark families, largest rho/eps=0.182
CLAIM 5: PASS  exact monotone weight for the K4 core at p=1/2: 177 histories checked, total start weight 181/256 = P(H) = 181/256, K_o^+ = K5 planar=False
CLAIM 4: PASS  sufficient criterion followed on the certificate: E[Y;H]<=eps P(H) and rho(delta)<=eps exact in 60 random mark families, largest rho/eps=0.186
CONTROL: PASS  a certificate with one changed number is rejected
CONTROL: PASS  origin inside the K4 core (not on the outer face): the growth lemma fails for 88 of 728 flips
CONTROL: PASS  Flammant's Proposition 2.5 with n=24 (events that are not connections): eps=1.47e-03, delta=0.9821 violates the bound
ALL PASS
````

## ASSISTANT  2026-12-23T11:37:42

Every claim and negative control passes (4 seconds, exact arithmetic). Now the last overlap check, then the remaining deliverables.

### TOOL CALL Bash  2026-12-23T11:37:45

````
command:
cd ..; date -u; T=/TOOLS; python3 -I $T/list_issues.py PC-90611 | tail -1; python3 -I $T/list_issues.py PC-90611 --comments 4692 | grep -c -i "comment\|Z" ; python3 -I $T/list_issues.py PC-90611 --comments 4692 | cut -c1-160 | tail -8
sed -i 's/{o <-> z} n H_z/({o <-> z} and H_z)/; s/For Z={o} u \.\.\. with k growing, its bound becomes trivial once k psi(eps) >= 1/If k grows, its bound becomes trivial once k psi(eps) >= 1/' out/proof.md
grep -n ";" out/proof.md | head; cd out/src && PY=/TOOLS/python3; timeout 60 $PY -I criterion_random.py $PWD 1 4 1.0 5; timeout 60 $PY -I find_k4_certificate.py /tmp/c_$$.json && cmp /tmp/c_$$.json ../k4_certificate.json && echo same; rm -f /tmp/c_$$.json; gcc --version | head -1; $PY -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"; python3 --version

description:
Final issue check, text fixes, source reproducibility
````

### TOOL CALL WebSearch  2026-12-23T11:37:46

````
query:
Flammant conjecture 2.2 percolation missed boundary events planar graph B on two faces vertex separator bound "outer face" Badalov Shmalo sharp loss extension December 2026

mode:
extended
````

### TOOL RESULT  2026-12-23T11:37:54

````
Wed Dec 23 11:37:45 UTC 2026
1 issue(s) name PC-90611
1
#5228 by DTitovAI, 2026-12-22T21:30:42Z, labels type:solution,no-checker,accepted
  [PC-90611] Solution: Sharp logarithmic order for missed boundary events with bounded open witnesses
  Result: Write $T=\log(1/\varepsilon)$, and restrict the supremum to instances where a hit always has an open witness of length at most $k$. For each integer $

1 issue(s) name PC-90611
69:On Fail_z the event D_b holds for f_lambda. Summing over f, E[g 1_{Fail_z}; Y<=lambda] <= lambda E[g; H_z, Y<=lambda]. So 1-d >= (1-lambda)P_g(Y<=lambda), that is, P_g(Y>lambda) >= (d-lambda)/(1-lambda) for lambda<d. Integrating,
done 4 683 worst 0
33334 27449 16620
0 0 1.1 exact denominators 1024 bad 0 nodes used 177 root ['63/512', '27/128', '191/512']
same
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
2.5.5 1.18.1
Python 3.12.9
````

### TOOL RESULT  2026-12-23T11:38:02

````
Web search results for query: "Flammant conjecture 2.2 percolation missed boundary events planar graph B on two faces vertex separator bound "outer face" Badalov Shmalo sharp loss extension December 2026"

Links: [{"title":"[New problem] A uniform bound on missed boundary events in bond percolation · Issue #4692 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/4692"},{"title":"A finite-graph conjecture related to $\\theta(p_c)=0$ for Bernoulli bond percolation on $\\mathbb Z^d$","url":"https://arxiv.org/pdf/2609.03492"},{"title":"Independent and Short-Path Bounds for Flammant's Boundary Connectivity Conjecture","url":"https://zenodo.org/records/25481735"},{"title":"Core","url":"https://fileserver-az.core.ac.uk/download/pdf/81736557.pdf"},{"title":"Site Percolation on Planar Graphs","url":"https://arxiv.org/pdf/2005.04529"},{"title":"Planar separator theorem","url":"https://en.wikipedia.org/wiki/Planar_separator_theorem"},{"title":"A conjecture implying 𝜃(𝑝_𝑐)=0 for Bernoulli bond percolation on ℤ^𝑑","url":"https://arxiv.org/html/2609.03492v1"},{"title":"A Separator Theorem for Planar Graphs. - DTIC","url":"https://apps.dtic.mil/sti/tr/pdf/ADA048786.pdf"},{"title":"Elect. Comm. in Probab. 1 (1996) 71–82 ELECTRONIC COMMUNICATIONS in PROBABILITY","url":"https://emis.de/ft/41630"},{"title":"JOURNAL OF THE AMERICAN MATHEMATICAL SOCIETY Volume 14, Number 2, Pages 487–507","url":"https://www.ams.org/journals/jams/2001-14-02/S0894-0347-00-00362-3/S0894-0347-00-00362-3.pdf"}]

The search turned up the core Flammant result and a follow-up paper, but nothing that specifically covers "two faces" or a December 2026 update.

- **Flammant's planar result:** Flammant proves the conjecture for finite planar graphs when the origin and boundary vertices lie on the outer face, with a bound of 1 − 2√ε. The arXiv record is version 2 (dated September 7, 2026), and the GitHub issue cites the same theorem with a 4 September date. (arxiv.org/pdf/2609.03492; arxiv.org/html/2609.03492v1)
- **Counterexample:** The GitHub issue says Flammant's Proposition 2.5 shows that replacing the connectivity events with arbitrary increasing events can make conditional success tend to zero. This is why the connectivity structure matters. (github.com/OpenRSI-Foundation/physics-commons/issues/4692)
- **Follow-up claims (unverified):** A Zenodo record titled "Independent and Short-Path Bounds for Flammant's Boundary Connectivity Conjecture" reports that Badalov established a sharp bound for the outer-face planar case, and that the square-root loss disappears for independent or short boundary connections. It also says it gives a topological proof of two planarity steps in Flammant's lemma. This is a preprint-style record that I could not confirm as peer-reviewed, so treat these claims with caution. (zenodo.org/records/25481735)

I did not find any source on a two-face version of the planar theorem. If you need that, or the December 2026 status, a further search on the arXiv listing or the Zenodo author's page would be the next step.


````

### TOOL CALL Bash  2026-12-23T11:38:33

````
command:
cd /WORK/out
python3 -I - <<'E'
p='proof.md';s=open(p).read()
s=s.replace("E[g 1_{Fail_z}; Y<=lambda] <= lambda E[g; H_z, Y<=lambda]","E[g 1_{Fail_z} 1_{Y<=lambda}] <= lambda E[g 1_{H_z} 1_{Y<=lambda}]")
s=s.replace("New here are the weight g and the splitting of B into exits.","A topological proof of the planar monotonicity step for g=1 was also given by Shmalo (Proposition 5 there). New here are the weight g and the splitting of B into exits.")
open(p,'w').write(s)
v=open('verify.py').read().replace("E[Y;H]","E[Y 1_H]");open('verify.py','w').write(v)
README='''# Missed boundary events: a uniform bound beyond outer-face planar graphs

Partial result on Flammant's conjecture (Conjecture 2.2 of arXiv:2609.03492). The conjecture for all finite graphs stays open.

Let psi(eps) be the solution d of d+(1-d)log(1-d)=eps, so psi(eps) <= sqrt(2 eps). Let delta be the conditional probability that every boundary vertex reached from o misses its event.

**Main result.** Let Z be a set of k non-boundary vertices that meets every path from o to B. For z in Z let K_z be the part of G that z reaches without using B or the rest of Z. Suppose that K_z, with one new vertex joined to z and to all neighbours of B in K_z, is planar for each z. Then delta <= k psi(eps) <= k sqrt(2 eps), for all increasing events of probability at least 1-eps. The rest of the graph is arbitrary.

## Claims

1. Weighted planar bound (Theorem A). For one planar exit region the sharp bound psi(eps) stays true after weighting by any increasing function g >= 0 of the whole configuration, in particular after conditioning on any increasing event.
2. Theorem B, stated above, in the sharper form delta <= psi(eps) E[N | H], where N <= k counts the vertices of Z that are joined to o and reach B in their own region. For k=1 the constant psi(eps) is the exact supremum (lower bound: Badalov's trees).
3. Planar graphs with o anywhere and B on faces F_1,...,F_m: delta <= (k_1+...+k_m) psi(eps), where k_i is the number of vertices on a curve from o to F_i that avoids edges and the vertices of B on F_i. For two faces at bounded distance this gives a uniform bound. Shmalo's Open problem 2 (two faces, no distance condition) stays open.
4. A sufficient criterion without planarity (Theorem C). If an exploration from o admits a "monotone weight", then delta <= psi(eps).
5. The criterion holds, with an exact rational certificate, for the K4 core at p=1/2 with one boundary edge at each of the three other vertices. The augmented graph is K5, so claim 1 does not apply to it with Z={o}.

Proofs are in `proof.md`. Claims 1 to 4 are proved there. The program tests them exactly on finite examples. Claim 5 is proved by Theorem C and the certificate, which the program checks without rerunning the search.

## Reproduce

`python3 -I verify.py` (standard library, about 5 seconds, output in `check_output.txt`). It includes three negative controls.

The certificate `k4_certificate.json` was found by `src/find_k4_certificate.py OUTPUT.json` (numpy and scipy). `src/criterion_random.py` and `src/criterion_pendant.py` run the floating point experiments summarised in `runs/criterion_feasibility.txt`. Their first argument is the path of `src`, then the seed, the sizes, the edge density and (first script only) the time in seconds.

## What stays open

- The conjecture for all finite graphs. Theorem B is only useful while k psi(eps) < 1.
- Whether the factor k is needed.
- Whether every finite graph has a monotone weight. This would prove the conjecture with the sharp function psi. In about 24,850 random small graphs a floating point linear program always found one. This is evidence, not proof.

## Closest earlier results

- Badalov (Figshare 35203975, Theorem 1): exact value psi(eps) when G is planar with o and B on the outer face. Theorem B with k=1 allows arbitrary connections among and behind the boundary vertices. With k>1 it allows arbitrary cores and other faces.
- Flammant (arXiv:2609.03492, Theorem 2.3): 2 sqrt(eps) in the same planar setting.
- Shmalo (Zenodo 25481735) and public issue #5228: arbitrary graphs, but with short open connections. The bounds here have no condition on path length.
'''
open('README.md','w').write(README)
import json
src=[l[2:].strip() for l in open('sources.md') if l.startswith('- ')]
r={[setup field],"claim":"partial result",
"title":"Failure at most k*sqrt(2 eps) when k vertices separate o from planar exit regions",
"open_part":"The general conjecture beyond planar graphs with o and B on the outer face. The result gives a uniform bound for a class with arbitrary nonplanar parts, and for planar graphs with B on several faces at bounded distance from o.",
"builds_on":"None",
"result":"Let $\\psi(\\varepsilon)$ be the solution $d$ of $d+(1-d)\\log(1-d)=\\varepsilon$, so $\\psi(\\varepsilon)\\le\\sqrt{2\\varepsilon}$. Let $Z$ be a set of $k$ non-boundary vertices that meets every path from $o$ to $B$. For $z\\in Z$ let $K_z$ be the part of the graph that $z$ reaches without using $B$ or the rest of $Z$, and suppose $K_z$ plus one new vertex joined to $z$ and to all neighbours of $B$ in $K_z$ is planar. Then the conditional failure probability is at most $k\\psi(\\varepsilon)\\le k\\sqrt{2\\varepsilon}$, for all admissible events and with no condition on the rest of the graph. For $k=1$ the value $\\psi(\\varepsilon)$ is exact, by Badalov's trees. For a planar graph with $o$ anywhere and $B$ on faces $F_1,\\dots,F_m$ the bound is $(k_1+\\dots+k_m)\\psi(\\varepsilon)$, where $k_i$ counts the vertices on a curve from $o$ to $F_i$ that crosses no edge and avoids the vertices of $B$ on $F_i$. The proof uses a weighted form of the planar bound that holds for every increasing weight. A separate criterion without planarity gives $\\psi(\\varepsilon)$ whenever an exploration has a monotone weight, and an exact certificate verifies it for a $K_4$ core at $p=1/2$. The conjecture for all finite graphs stays open.",
"checker_note":"A standard-library program checks the monotonicity lemma on every configuration of two planar graphs, the bounds in exact rational arithmetic on finite examples, and the rational certificate for the K4 core without rerunning the search. Three negative controls fail as they should.",
"sources":src,
"software":"Python 3.12.9 (verify.py, standard library only), numpy 2.5.5 and scipy 1.18.1 with HiGHS (certificate search and experiments)",
"notes":["Method: depth-first search in each planar exit region, a supermartingale with an increasing weight, and a union over the last vertex of Z on a path from o to B.",
"Hypotheses: finite graph, independent edges, increasing events of probability at least 1-eps, k vertices in front of planar exit regions. Edge probabilities may differ.",
"Open: the conjecture for all finite graphs, the need for the factor k, and two faces with no distance condition (Shmalo, Open problem 2).",
"Closest earlier result: Badalov, Theorem 1 (exact value for planar graphs with o and B on the outer face). New: arbitrary structure among and behind B, arbitrary cores with k exits, several faces, increasing weights, and a criterion with a certificate outside planarity.",
"Numerical evidence only: a monotone weight was found by a floating point linear program in all of about 24,850 random small graphs."],
[setup field]}
assert len(r['title'])<=110
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
cat >> sources.md <<'E'
- https://doi.org/10.6084/m9.figshare.35203975.v1 : Badalov, read again in full. Integration of thresholds (Section 1) and the tree lower bound (Section 2) are used and credited.
- https://zenodo.org/records/25481735 : Shmalo, read again. Proposition 5, Remark 6 and the list of open problems (problems 1 and 2 are quoted in substance).
E
cat >> log.md <<'E'
- 2026-12-23T11:33Z Found an exact rational monotone weight for the K4 core at p=1/2 (177 histories, denominators at most 1024).
- 2026-12-23T11:37Z Proof written. The checker passes all five claims and three negative controls in about 5 seconds.
- 2026-12-23T11:38Z Final public issue search: only issue #5228. Final web search: nothing on several faces, separating vertices or weighted versions.
- Dead ends: gluing monotonicity of the full weight sets fails on small graphs. A fixed depth-first order fails when the origin is inside a cycle. No proof that a monotone weight always exists.
E
sed -i 's/^- 2026-12-23T11:38Z Switched/- 2026-12-23T11:33Z Switched/' log.md
python3 -I verify.py > check_output.txt; echo $?; tail -1 check_output.txt; python3 - <<'E'
import json;r=json.load(open('summary.json'));print(len(r['title']),len(r['sources']),r['result'].count('$')%2)
E
grep -n "notes_plan\.md\|brief\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|/lvm\|user" -r . | head; grep -n ";" README.md proof.md log.md sources.md | head; ls -R . | head -30; rm -rf src/__pycache__; date -u

description:
Write README, summary.json, logs and rerun checker
````

### TOOL RESULT  2026-12-23T11:38:38

````
0
ALL PASS
81 13 0
grep: ./src/__pycache__/criterion_lp.cpython-312.pyc: binary file matches
.:
README.md
check_output.txt
k4_certificate.json
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
criterion_feasibility.txt

./src:
__pycache__
criterion_lp.py
criterion_pendant.py
criterion_random.py
find_k4_certificate.py

./src/__pycache__:
criterion_lp.cpython-312.pyc
Wed Dec 23 11:38:38 UTC 2026
````

## ASSISTANT  2026-12-23T11:38:41

Done.

## USER  2026-12-23T11:44:42

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T11:44:45

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 16000 notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-23T11:44:45

````
Wed Dec 23 11:44:45 UTC 2026
.:
total 88
drwxrwxr-x   6 user user  4096 Dec 23 11:44 .
drwxrwxr-x 155 user user  4096 Dec 23 11:38 ..
-rw-rw-r--   1 user user  6482 Dec 23 10:59 notes_statement.md
drwxrwxr-x   6 user user  4096 Dec 23 11:01 dl
drwxrwxr-x   2 user user  4096 Dec 23 10:55 input
drwxrwxr-x   4 user user  4096 Dec 23 11:38 out
-rw-rw-r--   1 user user  4545 Dec 23 10:59 notes_plan.md
-rw-rw-r--   1 user user  7843 Dec 23 11:03 notes_literature.md
-rw-rw-r--   1 user user  6781 Dec 23 11:44 notes_review.md
drwxrwxr-x   4 user user  4096 Dec 23 11:33 work

out:
total 88
drwxrwxr-x 4 user user  4096 Dec 23 11:38 .
drwxrwxr-x 6 user user  4096 Dec 23 11:44 ..
-rw-rw-r-- 1 user user  3626 Dec 23 11:38 README.md
-rw-rw-r-- 1 user user  1751 Dec 23 11:38 check_output.txt
-rw-rw-r-- 1 user user  4285 Dec 23 11:36 k4_certificate.json
-rw-rw-r-- 1 user user  2539 Dec 23 11:38 log.md
-rw-rw-r-- 1 user user 18652 Dec 23 11:38 proof.md
-rw-rw-r-- 1 user user  4513 Dec 23 11:38 summary.json
drwxrwxr-x 2 user user  4096 Dec 23 11:36 runs
-rw-rw-r-- 1 user user  1759 Dec 23 11:38 sources.md
drwxrwxr-x 2 user user  4096 Dec 23 11:38 src
-rw-rw-r-- 1 user user 17494 Dec 23 11:38 verify.py
  77 1126 6781 notes_review.md
[setup line removed]
Closest earlier result: Badalov, Figshare 10.6084/m9.figshare.35203975.v1, Theorem 1: exact worst failure psi(eps) for planar graphs with o and B on the outer face (the case k=1 here with nothing behind B)
[setup line removed]

## What the result claims

A partial result on PC-90611 (Flammant's Conjecture 2.2). If k non-boundary vertices Z separate o from B and each exit
region K_z, with one extra vertex joined to z and to the neighbours of B, is planar, then the conditional failure is at
most psi(eps) E[N | H] <= k psi(eps) <= k sqrt(2 eps). Here psi solves d+(1-d)log(1-d)=eps. The limit question for all
finite graphs is left open, and the submission says so in the title line, the README and Section 6 of the proof.

## What I checked, and how

1. Statement. Same model as the problem (finite multigraph, events with increasing conditional probability, shared
   randomness, conditional failure given H). The proof allows unequal edge probabilities, which contains the problem's
   case. The claim type "partial result" is right. It does not prove or disprove lim D(eps)=0.
2. Proof, read line by line.
   - Lemma 1 (growth). I wrote my own left-first search on a 3x2 grid with 4 exit leaves and checked all 2048
     configurations: 1664 relevant edge flips, 0 failures. With the leaf order reversed (control) 746 of 1198 flips
     fail. So the orientation convention in the proof is the right one.
   - Lemma 2 and Section 2.3. The product identity, the use of Harris given the revealed edges (skipped edges stay
     unrevealed, so the rest is a product measure), and the threshold integral are correct as written. I found no gap.
   - Theorem B. The covering claim and the union over the last vertex of Z are correct. I tested the final inequality
     against the exact worst case. For a fixed graph the supremum over all admissible event families is a linear
     program (variables f_b(omega) and t(omega) <= 1-f_b(omega) for reached b, a comonotone coupling attains it).
     My program reproduces the star example o
[... 4685 more characters cut ...]
````

## ASSISTANT  2026-12-23T11:44:54

The review found nothing fatal. I'm collecting the facts for the bookkeeping fixes from the files themselves (author, read times, log times) instead of from memory.

### TOOL CALL Bash  2026-12-23T11:44:57

````
command:
cd /WORK; head -30 /PAPERS/2612.24674.txt | cut -c1-250; for i in 2610.30063 2610.10502 2610.26419 2608.23661 2401.12397; do echo "== $i"; head -12 /PAPERS/$i.txt 2>/dev/null | cut -c1-160; done; ls -la --time-sync 2>/dev/null; TZ=UTC ls -l --time-style=+%H:%M:%S dl/* /PAPERS/2610.30063* work work/c out | grep -v '^total' | awk '{print $6,$7}' ; head -c 900 dl/marchal/gouere.txt; echo; cat out/sources.md out/log.md; TZ=UTC python3 -I /TOOLS/read_paper.py 2612.24674 2>/dev/null | head -8 | cut -c1-300

description:
Collect authors, file times, current sources and log
````

### TOOL RESULT  2026-12-23T11:44:57

````
# Polynomial decay of the one-arm probability for critical percolation in dimensions three and higher

arXiv:2612.24674 (fetched 2026-12-23)

## Abstract

Critical Bernoulli bond percolation on $\mathbb{Z}^d$ is expected to exhibit power-law behavior in every dimension $d\ge2$. In dimensions $3\le d\le10$, the absence of an infinite cluster at criticality was proved only recently, by arguments that giv

Full text source: arxiv html

# Polynomial decay of the one-arm probability for critical percolation in dimensions three and higher Thanks: † [email redacted], [email redacted]

Yu Feng †

Date: December 17, 2026

###### Abstract.

Critical Bernoulli bond percolation on $\mathbb{Z}^{d}$ is expected to exhibit power-law behavior in every dimension $d\geq 2$. In dimensions $3\leq d\leq 10$, the absence of an infinite cluster at criticality was proved only recently, by arguments t
that, for critical bond percolation on $\mathbb{Z}^{d}$ with $d\geq 3$, the probability that the origin is connected by an open path to a vertex at distance $n$ is at most $Cn^{-\alpha}$ for some $\alpha=\alpha(d)>0$. Together with a polynomial lower

###### Key words and phrases:
Bernoulli percolation, critical phenomena, one-arm probability, correlation inequalities

###### 2020 Mathematics Subject Classification
Primary 60K35; secondary 82B43

## 1. Introduction

Broadbent and Hammersley [ BH57 ] introduced Bernoulli percolation as a model for the spread of a fluid
== 2610.30063
== 2610.10502
# Notes on Kozma and Nitzan's proof of $\theta(p_c)=0$

arXiv:2610.10502 (fetched 2026-12-23)

## Abstract

We present a human intelligible proof of the conjectures of Kozma and Nitzan, that they used to show $\theta(p_c)=0$. The proof was recently found by AI, but wa

Full text source: arxiv html

\CJKencfamily
UTF8mc \CJK@envStart UTF8
== 2610.26419
# A connection inequality for the random-cluster model

arXiv:2610.26419 (fetched 2026-12-23)

## Abstract

For a finite graph $G=(V,E)$, let $\phi$ be the random-cluster measure with edge parameters $(p_e)_{e\in E}$, cluster weight $q\geq 1$ and free boundary conditi

$\phi(x\leftrightarrow B)\geq \phi(x\leftrightarrow A)\min_{a\in A}\phi(a\leftrightarrow B)$.

For $q=1$, this is the (slightly generalized) Kozma-Nitzan inequality. Our extension to $q>1$ is based on a recent proof of this inequality by Blanc-Renaudie. A

== 2608.23661
# $\theta(p_c,{\mathbb Z}^d)=0?$

arXiv:2608.23661 (fetched 2026-12-23)

## Abstract

We discuss the famous conjecture {$\theta(p_c,{\mathbb Z}^d)=0$} for the Bernoulli site percolation model on $\Z^d$ with $d\geq 3$. We prove that, for $d\geq 3$

Full text source: arxiv html

# $\theta(p_{c},{\mathbb{Z}}^{d})=0?$

== 2401.12397
# A reduction of the $\theta(p_c) = 0$ problem to a conjectured inequality

arXiv:2401.12397 (fetched 2026-12-23)

## Abstract

We conjecture a new correlation-like inequality for percolation probabilities and support our conjecture with numerical evidence and a few special cases which w

Full text source: arxiv html

# A reduction of the $\theta(p_{c})=0$ problem to a conjectured inequality Thanks: l 1 The first author is partially supported by the Israel Science Foundation 

11:00:11 /PAPERS/2610.30063.pdf
11:00:26 /PAPERS/2610.30063v1.pdf
11:00:27 /PAPERS/2610.30063v2.pdf
 
 
11:02:04 a.json
11:02:05 b.pdf
11:02:05 b.txt
11:01:56 dc.json
11:01:45 q.json
 
 
11:01:41 gouere.txt
 
 
11:00:17 rec.json
11:00:43 s.zip
11:02:18 src
 
 
11:01:37 q.json
11:00:43 rec.json
11:01:21 s.pdf
11:01:41 s.txt
 
 
11:38:33 README.md
11:38:37 check_output.txt
11:36:05 k4_certificate.json
11:38:33 log.md
11:38:33 proof.md
11:38:33 summary.json
11:36:05 runs
11:38:33 sources.md
11:38:38 src
11:38:33 verify.py
 
 
11:26:06 __pycache__
11:33:57 c
11:20:26 d1.log
11:20:26 d2.log
11:20:26 d3.log
11:20:26 d4.log
11:20:27 d5.log
11:21:47 dfs.py
11:21:47 dfsr.py
11:19:40 dom.py
11:21:34 f1.log
11:21:34 f2.log
11:21:34 f3.log
11:21:34 f4.log
11:21:34 f5.log
11:08:08 feas.py
11:1
[... 6704 more characters cut ...]
````

### TOOL CALL WebFetch  2026-12-23T11:44:57

````
url:
https://arxiv.org/abs/2612.24674

prompt:
Give the exact title and the author name(s) of this paper.
````

### TOOL RESULT  2026-12-23T11:44:59

````
**Title:** Polynomial decay of the one-arm probability for critical percolation in dimensions three and higher

**Author:** Yu Feng
````

### TOOL CALL Bash  2026-12-23T11:45:19

````
command:
cd /WORK; for i in 2610.26419 2608.23661 2610.10502; do echo "== $i"; sed -n '12,40p' /PAPERS/$i.txt | grep -v '^$' | cut -c1-140 | head -12; done
cd out; python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
# stress test on Badalov's trees
rep("# ---------- certificate for the K4 core ----------", '''# ---------- stress test of the constant: Badalov's trees (k=1) ----------
def leafcount(h):
    """integer weights c[j] and denominator: law of the number of root-connected leaves, depth h, p=1/2"""
    c, den = [0, 1], 1
    for _ in range(h):
        a = c[:]; a[0] += den                      # one branch: edge closed, or open and then c
        sq = [0] * (2 * len(a) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(a): sq[i + j] += x * y
        c, den = sq, 4 * den * den
    return c, den

def trees():
    # direct enumeration at depth 2 (6 edges): D_b = fewer than K leaves other than b are joined to the path from o to b
    ed = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]; par = {1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2}; L = [3, 4, 5, 6]
    c, den = leafcount(2); ok = True
    for K in (1, 2, 3):
        H = fail = 0; mark = dict.fromkeys(L, 0)
        for w in range(64):
            C = comp(7, ed, w, 0); R = [b for b in L if b in C]; H += bool(R); D = {}
            for b in L:
                on = {(par[b], b), (0, par[b])}; w2 = w | sum(1 << i for i, e in enumerate(ed) if e in on)
                D[b] = len([x for x in L if x != b and x in comp(7, ed, w2, 0)]) < K; mark[b] += D[b]
            fail += bool(R) and all(D[b] for b in R)
        ok &= H == F(64 * (den - c[0]), den) and fail == F(64 * sum(c[1:K + 1]), den)
        ok &= all(F(x, 64) == F(sum(j * c[j] for j in range(1, K + 1)), den) for x in mark.values())
    out = []
    for h in (3, 6, 9):
        c, den = leafcount(h); best = (F(0), 0, 0); run = mean = 0
        for K in range(1, 2 ** h):
            run += c[K]; mean += K * c[K]; eps = F(mean, den); d = F(run, den - c[0])
            if eps > F(1, 2): break
            ok &= rho_upper(d) <= eps
            best = max(best, (rho_lower(d) / eps, float(eps), float(d)))
        out.append(f"depth {h}: {float(best[0]):.3f} (eps={best[1]:.4f}, delta={best[2]:.4f})")
    claim(2, ok, "k=1 stress test on Badalov's binary trees, exact, formula confirmed by enumeration at depth 2, largest rho(delta)/eps over eps<=1/2: " + ", ".join(out))

# ---------- certificate for the K4 core ----------''')
rep("    claim(5, ok and not k5,","    line5 = (5, ok and not k5,")
rep("    # controls\n","    claim(*line5)\n    # controls\n")
rep("claim1(); claim23(); claim45()","claim1(); claim23(); trees(); claim45()")
open('verify.py','w').write(s)
E
sed -i 's/claim1(); claim23(); trees();/claim1(); claim2(); trees(); claim3();/' verify.py
python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("def claim23():","def claim2():").replace('''    tri = lambda a:''','''def claim3():\n    tri = lambda a:''')
open('verify.py','w').write(s)
E
time python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-360 check_output.txt

description:
Add stress test, fix output order, rerun checker

timeout:
300000
````

### TOOL RESULT  2026-12-23T11:45:25

````
== 2610.26419
Full text source: arxiv html
# A Connection Inequality for the Random-Cluster Model
Jianping Jiang
Address: Yau Mathematical Sciences Center, Tsinghua University, Beijing 100084, China.
Email address: [email redacted]
,
Sike Lang
Address: Qiuzhen College, Tsinghua University, Beijing 100084, China.
Email address: [email redacted]
and
Yuxuan Sun
Address: Qiuzhen College, Tsinghua University, Beijing 100084, China.
== 2608.23661
Raphaël Cerf
Note:
Université Paris-Saclay, CNRS, Laboratoire de mathématiques d’Orsay, 91405, Orsay.
###### Abstract
We discuss the famous conjecture
$\theta(p_{c},{\mathbb{Z}}^{d})=0$
for the Bernoulli site percolation model on ${\mathbb{Z}}^{d}$ with $d\geq 3$.
We prove that, for $d\geq 3$, in the Bernoulli percolation
model on ${\mathbb{Z}}^{d}$, at the critical point $p_{c}$, either
there is no infinite cluster or the tail of the finite cluster
distribution is not stretched exponential.
## 1 $\theta(p_{c},{\mathbb{Z}}^{d})=0?$
== 2610.10502
UTF8mc \CJK@envStart UTF8
# Notes on Kozma and Nitzan’s proof of $\theta(p_{c})=0$.
Arthur Blanc-Renaudie
###### Abstract
We present a human intelligible proof of the conjectures of Kozma and Nitzan, that they used to show $\theta(p_{c})=0$. The proof was recent
## 1 Introduction
### 1.1 Motivations
The most famous problem in probability theory has been for a very long time $\theta(p_{c})=0$: take $\mathbb{Z}^{d}$, $d\geq 2$, keep each e
There exists a critical probability $p_{c}$ such that a.s. for $p<p_{c}$, all the clusters (connected components) are finite, and for $p>p_{
This was solved for $d=2$ [ 9 , 10 ] , using planarity, and $d\geq 11$ [ 7 ] using high-dimensional methods.
Recently, Kozma and Nitzan [ 11 ] gave a conditional proof of the conjecture in dimensions $d\geq 3$.
Their proof is based on a one-step renormalisation scheme from [ 2 , 8 ] .

real	0m5.547s
user	0m5.398s
sys	0m0.068s
exit 0
CLAIM 1: PASS  weighted planar bound, 3x2 grid with diagonal, 4 exits: growth lemma on 4517 edge flips (0 failures), mean estimate and rho(d)<=eps exact in 12 random weighted cases, largest rho(d)/eps = 0.069
CLAIM 1: PASS  weighted planar bound, 3x3 grid, root mid-side, 3 exits: growth lemma on 55765 edge flips (0 failures), mean estimate and rho(d)<=eps exact in 2 random weighted cases, largest rho(d)/eps = 0.002
CLAIM 1: PASS  psi(eps) <= sqrt(2 eps) (rho(d) >= d^2/2 on a grid of 100 rational points, proof by power series)
CLAIM 2: PASS  K4 core, three separating vertices, boundary vertices adjacent: k=3, exit regions planar=True, planar with Z={o} alone=False, H = union of exit events on all 16384 configurations=True, delta<=psi(eps)E[N|H] exact for 9 adversarial mark families, largest rho/eps=0.270
CLAIM 2: PASS  k=1 stress test on Badalov's binary trees, exact, formula confirmed by enumeration at depth 2, largest rho(delta)/eps over eps<=1/2: depth 3: 0.481 (eps=0.2173, delta=0.4207), depth 6: 0.768 (eps=0.4877, delta=0.7283), depth 9: 0.799 (eps=0.4591, delta=0.7224)
CLAIM 3: PASS  nested triangles, o on the outer face, B on the inner face, curve through 3 vertices: k=3, exit regions planar=True, planar with Z={o} alone=False, H = union of exit events on all 32768 configurations=True, delta<=psi(eps)E[N|H] exact for 5 adversarial mark families, largest rho/eps=0.182
CLAIM 4: PASS  sufficient criterion followed on the certificate: E[Y 1_H]<=eps P(H) and rho(delta)<=eps exact in 60 random mark families, largest rho/eps=0.186
CLAIM 5: PASS  exact monotone weight for the K4 core at p=1/2: 177 histories checked, total start weight 181/256 = P(H) = 181/256, K_o^+ = K5 planar=False
CONTROL: PASS  a certificate with one changed number is rejected
CONTROL: PASS  origin inside the K4 core (not on the outer face): the growth lemma fails for 88 of 728 flips
CONTROL: PASS  Flammant's Proposition 2.5 with n=24 (events that are not connections): eps=1.47e-03, delta=0.9821 violates the bound
ALL PASS
````

## ASSISTANT  2026-12-23T11:45:28

The new stress family reaches 0.80 of the bound (previously 0.27), and claims now print in order. Updating the text files.

### TOOL CALL Bash  2026-12-23T11:45:57

````
command:
python3 -I /TOOLS/list_issues.py PC-90611 | tail -1; python3 -I - <<'E'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
K1="The upper bound for k=1 with Z={o} is a short consequence of Badalov's theorem. His events only need an increasing conditional probability, so the edges outside the exit region can be treated as extra randomness on the planar graph K^# with leaves."
ed('proof.md',[
("The class contains graphs with arbitrary connections among and behind the vertices of B, so it contains graphs of every genus.",
 "*Attribution.* "+K1+" We state the case because it is the base of Theorem B. It allows arbitrary connections among and behind the vertices of B, but this freedom is not a new idea of this note. The weight g of Theorem A is needed for z different from o, because {o <-> z} depends on edges inside K_z. The new parts of Sections 2 and 3 are this weight, the case k >= 2 and Corollary 2."),
("- We do not know whether the factor k in Theorem B is needed.",
 "- For example, Theorem B gives nothing useful for large boxes of Z^d with d >= 3, the case that motivated the conjecture, because there no bounded number of vertices separates o from planar exit regions.\n- We do not know whether the factor k in Theorem B is needed. None of our examples with k >= 2 comes close to the bound.\n- The tools are known ones: Flammant's search, Badalov's integration of thresholds, the Harris inequality and a union bound."),
])
ed('README.md',[
("For k=1 the constant psi(eps) is the exact supremum (lower bound: Badalov's trees).",
 "For k=1 and Z={o} the bound follows from Badalov's theorem (see below), and his trees show that psi(eps) is then the exact supremum. The new content is k >= 2."),
("(standard library, about 5 seconds, output in `check_output.txt`). It includes three negative controls.",
 "(standard library, about 6 seconds, output in `check_output.txt`). It includes three negative controls.\n\nThe small examples for k >= 2 stay far below the bound (rho(delta)/eps at most 0.27, where rho(d)=d+(1-d)log(1-d)), so they test correctness and not sharpness. The constant for k=1 is stressed on Badalov's binary trees, where the ratio reaches 0.799 at depth 9."),
("Theorem B is only useful while k psi(eps) < 1.",
 "Theorem B is only useful while k psi(eps) < 1, so for bounded k. It says nothing about large boxes of Z^d with d >= 3, which motivate the conjecture."),
("Theorem B with k=1 allows arbitrary connections among and behind the boundary vertices. With k>1 it allows arbitrary cores and other faces.",
 K1+" So arbitrary connections among and behind B are not claimed as new. New are the weighted bound (needed because the event that o is joined to z depends on edges inside K_z), the case k >= 2, the bound for several faces, and the criterion with its certificate. The tools are known ones: Flammant's search, Badalov's thresholds, the Harris inequality and a union bound."),
])
open('sources.md','w').write('''# Sources opened
- Lucas Flammant, A finite-graph conjecture related to theta(p_c)=0 for Bernoulli bond percolation on Z^d, arXiv:2609.03492, https://arxiv.org/abs/2609.03492 : Conjecture 2.2, Theorem 2.3 (planar bound 2 sqrt(eps)), Proposition 2.5, the search of Section 3, remarks in Section 4.
- Elias Badalov, The sharp conditional error for outer-face planar percolation relays, https://doi.org/10.6084/m9.figshare.35203975.v1 : text lines 1 to 112 of 120. Theorem 1, the integration of thresholds (Section 1) and the tree lower bound (Section 2) are used and credited.
- Shmalo, Independent and Short-Path Bounds for Flammant's Boundary Connectivity Conjecture, https://zenodo.org/records/25481735 : Theorems 1 and 2, Proposition 5 (end of its proof), Remark 6, Open problems 1 and 2.
- Joost Jorritsma, Exploration-based proof of the Kozma-Nitzan inequality, arXiv:2612.12949, https://arxiv.org/abs/2612.12949 : Theorem 1 and Eqs. (1), (3) for increasing cluster functions. Background only.
- Yu Feng, Polynomial decay of the one-arm probability for critical percolation in dimensions three and higher, arXiv:2612.24674, https://arxiv.org/abs/2612.24674 : Theorem 2 (cube-root path inequality), its proof, and the remark on the optimal exponent. Background only.
- Demin, Polynomial one-arm decay and the correlation length in Bernoulli percolation, https://zenodo.org/records/25143778 : path comparison theorem and the sharpness example (from the source files). Background only.
- Jean-Baptiste Gouere, On the proof of the Kozma-Nitzan conjecture, arXiv:2610.30063, https://arxiv.org/abs/2610.30063 : Section 1, Theorems 1 and 2, on pages 1 and 2. The conversion to text failed at 10:57Z on 23 December 2026. The text was extracted from the PDF at 11:01Z the same day and read then. Background only.
- Arthur Blanc-Renaudie, Notes on Kozma and Nitzan's proof of theta(p_c)=0, arXiv:2610.10502, https://arxiv.org/abs/2610.10502 : abstract, theorem list and the statement of Theorem 1. Background only.
- Jianping Jiang, Sike Lang and Yuxuan Sun, A connection inequality for the random-cluster model, arXiv:2610.26419, https://arxiv.org/abs/2610.26419 : abstract only.
- Gady Kozma and Nitzan, A reduction of the theta(p_c)=0 problem to a conjectured inequality, arXiv:2401.12397, https://arxiv.org/abs/2401.12397 : abstract and headings only.
- Raphael Cerf, theta(p_c, Z^d)=0?, arXiv:2608.23661, https://arxiv.org/abs/2608.23661 : abstract and headings only.
- Denis Titov, public issue #5228, https://github.com/OpenRSI-Foundation/physics-commons/issues/5228 : earlier accepted result, issue text only.
- Problem proposal, public issue #4692, https://github.com/OpenRSI-Foundation/physics-commons/issues/4692 : statement and comments.
''')
L=open('log.md').read()
for a,b in [("2026-12-23T11:05Z Started","2026-12-23T11:08Z Started"),
 ("2026-12-23T11:14Z Linear programs for this criterion: feasible for all of about 24,000 random graphs with up to 6 vertices. Fixed exploration orders fail on some graphs, so the order has to be adapted.",
  "2026-12-23T11:11Z Linear programs for this criterion: feasible for all of about 24,000 random graphs with up to 6 vertices.\n- 2026-12-23T11:21Z Fixed exploration orders fail on some graphs, so the order has to be adapted."),
 ("2026-12-23T11:24Z Full linear","2026-12-23T11:25Z Full linear"),
 ("Simple rules (last discovered vertex, fixed depth-first orders, leaf first) are not enough.","Simple rules (last discovered vertex, fixed depth-first orders) are not enough. At 11:27Z the leaf-first rule failed too."),
 ("2026-12-23T11:33Z Halfway","2026-12-23T11:32Z Halfway"),
 ("2026-12-23T11:38Z Final public issue search","2026-12-23T11:37Z Final public issue search"),
 ("- Dead ends: gluing","- 2026-12-23T11:38Z Dead ends, in summary: gluing"),
 ("so it was not read.","so it was not read at this time (see 11:01Z)."),
 ("- 2026-12-23T11:03Z Prior-work search","- 2026-12-23T11:01Z Text of arXiv:2610.30063 extracted from the PDF. Pages 1 and 2 read (Section 1, Theorems 1 and 2).\n- 2026-12-23T11:03Z Prior-work search")]:
    assert L.count(a)==1,a; L=L.replace(a,b)
import datetime
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
L=L.rstrip()+f'''
- {now} Revision after an independent report (no error found in the proofs). The texts now say that the case k=1 with Z={{o}} follows from Badalov's theorem by treating outside edges as extra randomness, that the tools are known ones, and that the bound says nothing about large boxes of Z^d.
- {now} Added an exact stress test on Badalov's binary trees to the checker. The ratio rho(delta)/eps reaches 0.799 at depth 9. Before, the largest ratio in the tests was 0.270. The examples with k >= 2 still do not stress the constant. Claims are now printed in order. All five claims and three controls pass.
- {now} Completed authors and reading details in the source list. Corrected several times in this log by a few minutes, using file times and recorded clock readings. Public issue search repeated: only issue #5228.
'''
open('log.md','w').write(L)
r=json.load(open('summary.json'))
r['result']=r['result'].replace("For $k=1$ the value $\\psi(\\varepsilon)$ is exact, by Badalov's trees.","The case $k=1$, $Z=\\{o\\}$ follows from Badalov's planar theorem, where $\\psi(\\varepsilon)$ is exact, and the new part is $k\\ge2$.")
assert 'the new part is' in r['result']
r['checker_note']="A standard-library program checks the monotonicity lemma on every configuration of two planar graphs, the bounds in exact rational arithmetic on finite examples (including Badalov's trees to depth 9), and the rational certificate for the K4 core without rerunning the search. Three negative controls fail as they should."
r['sources']=[l[2:].strip() for l in open('sources.md') if l.startswith('- ')]
n=r['notes']
i=[k for k,x in enumerate(n) if x.startswith('Closest')][0]
n[i]="Closest earlier result: Badalov, Theorem 1 (exact value for planar graphs with o and B on the outer face). The case k=1, Z={o}, including arbitrary structure behind B, follows from it by treating outside edges as extra randomness. New: increasing weights, k >= 2, several faces, and a criterion with a certificate outside planarity."
n.append("Scope: useful only for bounded k (k psi(eps) < 1). It says nothing about large boxes of Z^d with d >= 3. The tools are known ones (Flammant's search, Badalov's thresholds, the Harris inequality, a union bound).")
n.append("The test examples with k >= 2 stay far below the bound, so they do not show whether the factor k is needed.")
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
print(r['result'].count('$')%2,len(r['sources']))
E
python3 -I verify.py | cmp - check_output.txt && echo same output; grep -n ";" README.md proof.md log.md sources.md summary.json | head; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|/lvm|user" . | head -3; tail -12 log.md | cut -c1-170; ls -R . | tail -8

description:
Update proof, README, sources, log and summary.json; recheck
````

### TOOL RESULT  2026-12-23T11:46:04

````
1 issue(s) name PC-90611
0 13
same output
- 2026-12-23T11:11Z Linear programs for this criterion: feasible for all of about 24,000 random graphs with up to 6 vertices.
- 2026-12-23T11:21Z Fixed exploration orders fail on some graphs, so the order has to be adapted.
- 2026-12-23T11:25Z Full linear programs on graphs with pendant boundary vertices (957 tests): all feasible. Simple rules (last discovered vertex, fixed depth-first order
- 2026-12-23T11:32Z Halfway public issue search: only issue #5228. No new comment that changes the target.
- 2026-12-23T11:33Z Switched to a complete statement: a weighted form of the planar bound, and a bound for graphs in which k vertices separate o from planar exit regions.
- 2026-12-23T11:33Z Found an exact rational monotone weight for the K4 core at p=1/2 (177 histories, denominators at most 1024).
- 2026-12-23T11:37Z Proof written. The checker passes all five claims and three negative controls in about 5 seconds.
- 2026-12-23T11:37Z Final public issue search: only issue #5228. Final web search: nothing on several faces, separating vertices or weighted versions.
- 2026-12-23T11:38Z Dead ends, in summary: gluing monotonicity of the full weight sets fails on small graphs. A fixed depth-first order fails when the origin is inside a 
- 2026-12-23T11:45Z Revision after an independent report (no error found in the proofs). The texts now say that the case k=1 with Z={o} follows from Badalov's theorem by 
- 2026-12-23T11:45Z Added an exact stress test on Badalov's binary trees to the checker. The ratio rho(delta)/eps reaches 0.799 at depth 9. Before, the largest ratio in t
- 2026-12-23T11:45Z Completed authors and reading details in the source list. Corrected several times in this log by a few minutes, using file times and recorded clock re
./runs:
criterion_feasibility.txt

./src:
criterion_lp.py
criterion_pendant.py
criterion_random.py
find_k4_certificate.py
````

## ASSISTANT  2026-12-23T11:46:06

Done.
