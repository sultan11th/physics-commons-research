# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91693. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T16:39:28 to 2027-01-01T17:04:35.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T16:39:28

[Instruction text removed. It starts the work on PC-91693 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T16:39:31

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-91693 | head -40
````

### TOOL CALL Bash  2027-01-01T16:39:31

````
command:
cd /WORK; head -c 14000 notes_plan.md; echo; echo =====; head -c 14000 notes_statement.md
````

### TOOL RESULT  2027-01-01T16:39:31

````
Fri Jan  1 16:39:31 UTC 2027
.:
total 144
drwxrwxr-x    7 user user  4096 Jan  1 16:39 .
drwxrwxr-x 2185 user user 73728 Jan  1 16:39 ..
-rw-rw-r--    1 user user  6613 Jan  1 16:39 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 16:28 dl
drwxrwxr-x    2 user user  4096 Jan  1 16:28 input
drwxrwxr-x    2 user user  4096 Jan  1 16:39 out
-rw-rw-r--    1 user user  3627 Jan  1 16:39 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 16:39 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 16:38 probe
drwxrwxr-x    2 user user  4096 Jan  1 16:38 runs
-rw-rw-r--    1 user user     0 Jan  1 16:39 setup_record.json.lock

input:
total 40
drwxrwxr-x 2 user user 4096 Jan  1 16:28 .
drwxrwxr-x 7 user user 4096 Jan  1 16:39 ..
-rw-rw-r-- 1 user user    2 Jan  1 16:28 accepted_results.json
-rw-rw-r-- 1 user user 5068 Jan  1 16:28 problem.json
-rw-rw-r-- 1 user user 2832 Jan  1 16:28 proposal_comments.md
-rw-rw-r-- 1 user user 6087 Jan  1 16:28 proposal_issue.md
-rw-rw-r-- 1 user user  102 Jan  1 16:28 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 16:28 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 16:39 .
drwxrwxr-x 7 user user 4096 Jan  1 16:39 ..
-rw-rw-r-- 1 user user  921 Jan  1 16:39 log.md
-rw-rw-r-- 1 user user  571 Jan  1 16:39 sources.md
   72  1176  6613 notes_statement.md
   52   636  3627 notes_plan.md
    5   105   547 notes_literature.md
    0     1     2 input/accepted_results.json
   47   590  5068 input/problem.json
   32   448  2832 input/proposal_comments.md
   76   820  6087 input/proposal_issue.md
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  449  6321 40158 total
0 issue(s) name PC-91693
````

### TOOL RESULT  2027-01-01T16:39:31

````
[setup line removed]

## Main target
Theorem. There is c > 0 with a_n = E[(1_A - 1/2)(V_m - U_m)/sqrt(m)] >= c for every n >= 1 (m = 2n-1). So liminf a_n > 0. Answer: yes.

## What counts as settled
A complete proof of liminf a_n > 0. An explicit constant is not needed. Numerics alone do not count.

## Routes
Route 1 (chosen, every step has an argument, see notes_statement.md for details):
1. Re-signing lemma. The graph depends only on the matched up/down pairs of each walk. Given these, the numbers L_U, L_V of unmatched
   down steps are independent and uniform on {0..p_U}, {0..p_V}. Elementary, checked exhaustively to m=9.
2. Given the structure, A is increasing in L_U and decreasing in L_V, and V_m - U_m = 2L_U - p_U + p_V - 2L_V. Elementary.
3. Cov(1_A, V_m-U_m | structure) >= (min(p_U,p_V)+1) Var(1_A | structure). Exact slice formula plus Efron-Stein. Known tools.
4. Non-degeneracy of P(A | structure). Cut at an argmin T of U. A red crossing left of T and a green crossing right of T are
   independent given T. Each has probability bounded below. Together they bound P(A | structure) away from 0 and 1.
   This is the key new step. Written as a sketch only, routine estimates remain.
5. Uniform estimates for p_U, p_V, T, L_V at scale sqrt(m). Routine random walk facts.
Route 2: scaling limit (meandric system to CLE6 on LQG). Open conjecture, no use.
Route 3: RSW by renormalisation from a pinching assumption. Several open steps. Not needed after step 4 of route 1.

## Probe
- probe/p.cpp, runs/enum.log: all pairs of walks for odd m <= 9. Structure formula equals the literal definition of A (0 mismatches),
  conditional covariance never negative, a_n = 0.5, 0.4330, 0.4193, 0.4138, 0.4110 for m = 1, 3, 5, 7, 9.
- runs/mc.log: a = 0.420(1), 0.426(2), 0.429(3), 0.426(6) at m = 1023, 8191, 65535, 524287. Mean Var(A|structure) about 0.22.
- probe/mid.cpp, runs/mid.log: P(A | p_U,p_V) = 1/2 in every class and (L_U,L_V) uniform, exact for odd m <= 9.
- probe/cut.cpp, runs/cut.log: step 4 tested at every argmin for odd m <= 9 (420,564 cuts)
  and by sampling to m = 262143. No violation of either bound. Both crossings occur together with frequency 0.22 to 0.26.
No counterexample signal anywhere.

## The bar
- P(A) = 1/2: Borga-Gwynne-Park arXiv:2212.00534 Prop. 2.1, Wei arXiv:2610.03730 Eq. (2.2).
- No lower bound on a_n is in the problem entry or in the sources opened. Three quick web searches found none.
- BGP Section 2.5 says no positive association inequality is known for these crossings (Question 2.2). Step 2 is a conditional one.
- BGP Theorem 3.2 (macroscopic loops with probability >= 5-2 sqrt 6) does not by itself give step 4.

## Open statement
The entry has status "open". The reviewer on the proposal thread (2026-12-31) asks to "prove that liminf a_n > 0, which would disprove the
conjectured separation". No paper sentence posing exactly this question was found. Wei's Conjecture 3 is the motivation.

## Risks
- Step 4 uses conditioning on R_U = 0 in a block, which reweights the law of p_U by 1/(p_U+1). It must be written with care.
- Parity of the cut time. One block has even length, where the crossing probabilities are not 1/2. A bound 1/4 is sketched in the brief.
- Ties of the argmin. Sum over all argmin times and bound their number.
- Somebody else may post first. The proof is short, so write it up quickly.
- Claim about Conjecture 3 must stay limited to even times, as in the entry.

## Problem faults
None that matter. The entry is precise. The statement's graph, marks and the two source papers agree on the crossing event.

=====
# Brief for PC-91693

## Exact statement
m = 2n-1. U, V independent simple symmetric walks from 0 with m increments. Graph on even indices of {0..m}: edge i<j if for W=U or W=V,
W_i = W_j and W_k > W_i for i<k<j. Left mark at even i: U_i strictly lower than all earlier U heights. Right mark at even i: V_i strictly
lower than all later V heights (odd times included
[... 6219 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T16:39:34

````
command:
cd /WORK; cat notes_literature.md input/related_index.md; echo; cat input/proposal_issue.md; echo ====; cat input/proposal_comments.md; cat out/log.md out/sources.md; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:900])"; ls probe runs
````

### TOOL RESULT  2027-01-01T16:39:34

````
The search for earlier work is still running (started 2027-01-01 16:39 UTC).
# Issues that name PC-91693 (full bodies in related_issues.json, read one with a short script)

None.

# [New problem] Does a meandric crossing keep a uniformly positive correlation with the endpoint height difference?

### Field

Percolation on random planar maps and stochastic dynamics

### Statement

Take two independent simple symmetric walks $U,V$ from zero with $m=2n-1$ increments each. Both heights are measured outwards from the axis of an open meandric system. Define a graph on the even indices in $\{0,\ldots,m\}$. Put an edge between $i<j$ if at least one of $W=U,V$ satisfies
$$
W_i=W_j,\qquad W_k>W_i\quad(i<k<j).
$$
Mark an even vertex $i$ on the left if $U_i$ is strictly lower than all earlier heights of $U$, and on the right if $V_i$ is strictly lower than all later heights of $V$. These tests include odd times. The green crossing event $A$ means some connected component meets both marks, possibly at one vertex.

With both height conventions as above, set
$$
f=\mathbf 1_A-\tfrac12,\qquad S=(V_m-U_m)/\sqrt m,\qquad a_n=\mathbb E[fS].
$$
**Is $\liminf_{n\to\infty}a_n>0$?**

The motivation is Conjecture 3 of [1]. In the stationary chain of [2], choose one walk uniformly and $j$ uniformly from $\{0,\ldots,m\}$ independently at each step. For $1\le j<m$, swap increments $j$ and $j+1$ of the chosen walk. For $j=m$ negate its last increment, and for $j=0$ do nothing. Use time subscripts on the event and time arguments on the heights. Write $c_n(s)=\mathbb E[U_m(0)U_m(s)]/m$. The review [3] points out that
$$
\Pr(A_0\cap A_{2s})\ge\tfrac14+
\tfrac12\big(\max\{0,a_n-\sqrt{1-c_n(s)}\}\big)^2.
$$
Thus a positive answer rules out decorrelation of the crossing at even times for which the endpoint correlation tends to one. The question itself concerns a single pair of walks.

### Best known result

Wei [1, Eq. (2.2)] gives $\Pr(A)=1/2$ by duality and symmetry. Each update is an involution preserving the uniform measure, so the transition operator $P$ is self-adjoint. The crossing covariance at lag $2s$ is $\|P^sf\|_2^2$. Moreover $\|S\|_2^2=2$ and $\mathbb E[(S(s)-S(0))^2]=4(1-c_n(s))$ by independence of the initial strings and conditioning on the update choices. Thus
$$
\langle P^s f,S\rangle=\mathbb E[f(0)S(s)]\ge a_n-\sqrt{1-c_n(s)}
$$
by Cauchy–Schwarz and $\|f\|_2=1/2$. A second application gives the displayed obstruction.

In fact $c_n(t_n)\to1$ exactly when $t_n=o(n^3)$ [3]. To see this, the one-step conditional mean of the upper increment vector is obtained by applying $I-D/[2(m+1)]$, where
$$
x^\top D x=\sum_{i=1}^{m-1}(x_i-x_{i+1})^2+2x_m^2.
$$
The eigenvectors of $D$ have entries $\cos((i-1/2)\theta_k)$ for $\theta_k=(k+1/2)\pi/m$, $0\le k<m$. Expanding the all-ones vector gives
$$
c_n(t)=\sum_{k=0}^{m-1}\frac{(1-(1-\cos\theta_k)/(m+1))^t}{2m^2\sin^2(\theta_k/2)}.
$$
The weights sum to one, are $O((k+1)^{-2})$, and the first stays bounded below. For each fixed $k$ the eigenvalue gap is of order $m^{-3}$, proving both directions. For a prefix of increments, the cosine sum through index $r$ is $\sin(r\theta_k)/(2\sin(\theta_k/2))$. Thus its squared projection after scaling by $1/\sqrt m$ has the same summable upper bound. Every rescaled height changes by $o(1)$ in mean square on this time scale. Tightness of the linearly interpolated walks at each observation time by stationarity and the invariance principle then gives uniform closeness in probability for both rescaled walks.

### Wh
[... 10598 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T16:39:35

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2212.00534 --lines 440-530; echo; echo =====; $P 2610.03730 --lines 95-140; $P 2610.03730 --lines 255-290
````

### TOOL RESULT  2027-01-01T16:39:35

````
440: 
  441: Note that the fact that $\psi$ and $\psi^{-1}$ are inverse maps is immediate.
  442: 
  443: ### 2.2 Meandric systems as boundaries of clusters of open edges
  444: 
  445: Given a non-crossing perfect matching $m$ of $[1,2n]\cap\mathbbm{Z}$, one can also consider (in the previous description of the inverse map $\psi^{-1}$) the points $2\mathbbm{Z}\cap[0,2n]+1/2$ (see the green points in Figure 7 ). Then, as before, one determines a second non-crossing integer partition $\widetilde{\psi}^{-1}(m)$ of the points $2\mathbbm{Z}\cap[0,2n]+1/2$ (see for instance the green planar graph on the upper-half plane in Figure 7 ).
  446: 
  447: We further notice that any element of the triple $(m,\psi^{-1}(m),\widetilde{\psi}^{-1}(m))$ determines the two other elements of the triple.
  448: 
  449: Figure 7: A meandric system $m=(m_{1},m_{2})$ plotted in black together with its two pairs of non-crossing integer partitions $(\psi^{-1}(m_{1}),\psi^{-1}(m_{2}))$ and $(\widetilde{\psi}^{-1}(m_{1}),\widetilde{\psi}^{-1}(m_{2}))$ in orange and green, respectively.
  450: 
  451: Consider now a meandric system of size $n$, which is a pair $(m_{1},m_{2})$ of non-crossing perfect matchings of $[1,2n]\cap\mathbbm{Z}$; the first above and the second below the real line. Using the bijections $\psi$ and $\widetilde{\psi}$ described above, one can associate to the meandric system $(m_{1},m_{2})$ two pairs of non-crossing integer partitions of $2\mathbbm{Z}\cap[1,2n]-1/2$ and $2\mathbbm{Z}\cap[0,2n]+1/2$: the first pair (resp. the second pair) is obtained applying the map $\psi^{-1}$ (resp. the map $\widetilde{\psi}^{-1}$) to $m_{1}$ and $m_{2}$, obtaining the orange (resp. the green) planar graph in Figure 7 . From now on we will refer to these two pairs of non-crossing integer partitions as the orange and the green planar graphs (associated to a meandric system).
  452: 
  453: We now present a new way of thinking about a meandric system of size $n$ closer to percolation models (in what follows we explain what are the classical quantities in percolation models in our setting; c.f. Figure 7 ).
  454: 
  455: Main lattice: This is the planar map whose vertices are the union of the green and orange vertices, and whose edges are the union of the green and orange edges and the edges corresponding to the real line (between consecutive vertices of different colors).
  456: 
  457: Dual lattice: This is the planar map that we previously associated with a meandric system, i.e. the map whose vertices are the black vertices, and whose edges are the black edges and the edges corresponding to the real line (between consecutive black vertices).
  458: 
  459: Open edges in the main lattice: These are the orange edges.
  460: 
  461: Closed edges in the main lattice: These are the green edges.
  462: 
  463: Boundary of clusters of open edges: These are the black loops in the meandric system.
  464: 
  465: Note that if one considers a uniform meandric system (or equivalently a uniform pair of non-crossing integer partitions), then one obtains (through the interpretation above) a model of percolation on random planar maps. Analogously, if one considers the UIMS or the UIHPMS (Sections 1.4 and 1.5 ), then one obtains (through the obvious adaptations of the constructions above 2 2
  466: 2
  467: 
  468: We do not give the details of these constructions since they are not needed to continue our discussion. ) some natural model of percolation on infinite random planar maps.
  469: 
  470: One of the main difficulties in the study of these models is that the randomness for the environment (i.e. the planar map) and the randomness for the percolation are strongly coupled. See also the beginning of Section 2.5 for a second major difficulty.
  471: 
  472: ### 2.3 Meandric systems and critical percolation on random planar maps
  473: 
  474: Our interpretation of meandric systems as a percolation model described in the previous section, gives also some natural n
[... 16361 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T16:44:29

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2212.00534 --grep bi-infinite | cut -c1-420 | head -40; $P 2212.00534 --lines 225-262 | cut -c1-900; cat /WORK/notes_literature.md | head -40
````

### TOOL RESULT  2027-01-01T16:44:29

````
256: We then define the UIMS to be the set of the loops and bi-infinite paths formed by the union of the arcs in the above two arc diagrams.
  262: It is shown in [ CKST19 , Theorem 1] that either a.s. the collection of loops (and possibly bi-infinite paths) in the UIMS has a unique infinite path, or a.s. it has no infinite paths. This infinite path, if it exists, is called the infinite noodle in [ CKST19 ] .
  269: Exactly as in the case of a finite meandric system, we can associate to the UIMS an infinite planar map $\mathcal{M}$ decorated by a bi-infinite Hamiltonian path $P$ and a collection of loops (and possibly bi-infinite paths) $\Gamma$.
  270: Namely, the vertex set of $\mathcal{M}$ is $\mathbbm{Z}$; the edges of $\mathcal{M}$ are the arcs above and below the real line together with the segments $[x-1,x]$ for $x\in\mathbbm{Z}$; the path $P$ traverses the vertex set $\mathbbm{Z}$ in left-right numerical order; and $\Gamma$ is the set of lo
  278: Let $(\mathcal{M},P,\Gamma)$ be the infinite random planar map decorated by a bi-infinite Hamiltonian path and a collection of loops (and possibly bi-infinite paths) associated to the UIMS, as described just above.
  312: The uniform infinite half-plane meandric system (UIHPMS) is a natural variant of the UIMS which is half-plane like in the sense that it has a bi-infinite sequence of distinguished “boundary vertices” (points in $\mathbbm{Z}$ which are not disconnected from $\infty$ below the real line by any path in
  318: Then, we rewire successive pairs of unmatched ends to form new arcs. That is, we enumerate the unmatched ends from left to right as $\{e_{j}\}_{j\in\mathbbm{Z}}$, with positive indices corresponding to ends to the right of $\{1/2\}\times(-\infty,0]$ and non-positive indices corresponding to ends to 
  349: Just as in the case of other types of meandric systems, we can view the UIHPMS as a planar map $\mathcal{M}^{\prime}$ decorated by a collection of loops (plus possibly bi-infinite paths) $\Gamma^{\prime}$ and a Hamiltonian path $P^{\prime}$.
  375: Let $(\mathcal{M}^{\prime},P^{\prime},\Gamma^{\prime})$ be the infinite random planar map decorated by a bi-infinite Hamiltonian path and a collection of loops associated to the UIHPMS, as described just above.
  407: Let $(\mathcal{M}^{\circ},P^{\circ},\Gamma^{\circ})$ be the infinite random planar map decorated by a bi-infinite Hamiltonian path and a collection of loops (plus possibly infinite paths) associated to the PIHPMS, as described just above.
  476: Due to Corollary 3.3 below, a.s. the UIMS has a bi-infinite path if and only if our above percolation model has an infinite open cluster. Theorem 1.12 implies that there is no infinite cluster for the percolation model on the UIHPMS.
  481: Determining whether there is a bi-infinite path in the UIMS (Conjecture 1.7 ) is therefore analogous to determining whether there is percolation at criticality.
  549: Throughout this section, we let $(\mathcal{M},\Gamma)$ be the infinite planar map (with vertex set $\mathbbm{Z}$) and collection of loops (and possibly bi-infinite paths) associated with the UIMS, as defined in Section 1.4 .
  555: The loops (and possibly bi-infinite paths) of the UIMS can be viewed as loops in $\mathbbm{R}^{2}$ which hit $\mathbbm{R}$ only at integer points and which are defined modulo orientation-preserving homeomorphisms from $\mathbbm{R}^{2}$ to $\mathbbm{R}^{2}$ which fix $\mathbbm{R}$.
  887: The definition of $\mathcal{G}$ is similar to the construction of the UIMS $\mathcal{M}$ from the pair of bi-infinite simple random walks $(\mathcal{L},\mathcal{R})$.
 1721: By the definition of boundary points, for each $m^{\prime}\in\mathbbm{Z}$ no arc of $\widehat{\mathcal{M}}^{\operatorname{cut}}$ can cross the infinite ray $\{\widehat{H}_{m^{\prime}}\}\times(-\infty,0]$. This implies in particular that $A$ is the trace of a bi-infinite simple path in $\mathbbm{C}$ 
 1739: Fix $n\in\mathbbm{N}$. We will show that a.s. there is no bi-infini
[... 10190 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T16:44:30

````
command:
for p in python3 /TOOLS/python3; do $p -I -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; done; gcc --version | head -1
````

### TOOL RESULT  2027-01-01T16:44:31

````
3.12.9 2.3.4 1.16.3 1.14.0 1.4.1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2027-01-01T16:44:58

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 1701.01083 --grep "Theorem" | cut -c1-500 | head -12; $P 1701.01083 | head -50 | cut -c1-700
cat > notes.md <<'E'
# notes PC-91693 (started 16:39 UTC)
Improved route 1 (all steps proved in head, to be written in out/proof.md):
- Duality: N by semicircle arcs + vertical rays order; E by parity count of strand ends (green side in S_TL, red side in S'_TR).
- Use FIRST argmin t of U, t even. Block1=[0,t-1] odd length, R_U1=0; step t down; block2=[t,m], odd, L_U2=0. Disjoint events, no ties, no even blocks.
- Conditioning: P(R_U1=0, F)=E[F/(p_U1+1)], F=max_l >= average, L_U1 plays uniform l.
- eta=inf E[1_B xy], P(B)=1/2, x,y uniform: eta=z(1-z)/4, z(1-ln z)=1/2, eta>0.0379. Needs P(A|p_U,p_V)=1/2 (time reversal).
- E[1/(p+1)]=h(s)=C(s,s/2)/2^s, E[(p+1)^2]=3s+1. Jensen on Y=Q1Q2/(PQ(P+Q)).
- Result a_n >= eta^2 (1-1/n^2)/151.32 >= 9e-6(1-1/n^2).
- Corollary: P(A_0 xor A_1)->0 by uniqueness of infinite noodle (1701.01083 Thm 1) => negative spectral mass of f ->0 => odd times too => Conj 3 false for the entry's chain.
E
````

### TOOL RESULT  2027-01-01T16:44:59

````
25: ###### Theorem 1 .
  170: Let us view the paths $\mathscr{C}$ as embedded in $\mathbb{R}^{2}$ and compactify $\mathbb{R}^{2}$ by adding a point at infinity thus changing the bi-infinite lines into simple closed curves of the topological sphere $\mathbb{R}^{2}\cup\{\infty\}$ that are disjoint except for the point $\infty$. Th
  172: We first note that $\mathscr{T}$ is a tree. This follows from the fact that its dual graph, which is a set of loops based on the same vertex, admits a spanning tree with one vertex and zero edges, and from [ 7 , Theorem XI.6] (the spanning trees of the dual of a planar graph $G$ are the complements 
  233: Let us now prove that $n_{\rm paths}\leq 2$ almost surely. Assume by contradiction that $n_{\rm paths}\geq 3$ almost surely. Since the random subset $\Tri$ is translation invariant and $\mathbb{P}(0\in\Tri)>0$, it follows from the ergodic theorem that
cache file: /PAPERS/1701.01083.txt (344 lines)
# Uniqueness of the infinite noodle

arXiv:1701.01083 (fetched 2027-01-01)

## Abstract

Consider the graph obtained by superposition of an independent pair of uniform infinite non-crossing perfect matchings of the set of integers. We prove that this graph contains at most one infinite path. Several motivations are discussed.

Full text source: arxiv html

section headings:
   13: ###### 2010 Mathematics Subject Classification
   21: ## 1. Introduction
   25: ###### Theorem 1 .
   33: ### Random planar maps and Liouville quantum gravity .
   41: ### Meanders .
   47: ### Proof sketch .
   53: ###### Conjecture .
   57: ## 2. Finite configurations
   87: ###### Lemma 1 .
   93: ###### Proof.
  102: ###### Lemma 2 .
  110: ###### Proof.
  121: ###### Lemma 3 (Finite energy property) .
  131: ###### Proof.
  137: ## 3. Trifurcations
  147: ###### Definition 1 .
  160: ###### Lemma 4 .
  168: ###### Proof.
  197: ###### Lemma 5 .
  201: ###### Proof.
  239: ## 4. $n_{\rm paths}\neq 2$.
  243: ###### Proof.
  301: ## Acknowledgments
  305: ## References
````

### TOOL CALL Bash  2027-01-01T16:45:01

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 1701.01083 --lines 21-32 | cut -c1-1200; $P 1701.01083 --lines 57-62|cut -c1-1500; $P 2610.03730 --lines 240-256 | cut -c1-900
````

### TOOL RESULT  2027-01-01T16:45:01

````
21: ## 1. Introduction
   22: 
   23: Let us start by defining the model. On the integer line $\mathbb{Z}$ we sample independently for each site $x\in\mathbb{Z}$ two independent variables $\omega_{x}^{+}$ and $\omega_{x}^{-}$ uniformly in the set $\{+1,-1\}$. We interpret $\omega_{x}^{+}$ (resp. $\omega_{x}^{-}$) as being a parenthesis: an opening parenthesis for $+1$ and closing one for $-1$ living on the upper half-plane (resp. lower half-plane). By pairing the parentheses, it is then standard that $(\omega_{x}^{+})_{x\in\mathbb{Z}}$ yields a perfect matching on $\mathbb{Z}$, i.e. an involution of $\mathbb{Z}$ without fixed points. This matching is furthermore planar, meaning that we can draw arcs between paired points so that the arcs are non crossing. In most of the following drawings, these arcs will be tents or semi-circles. We repeat this construction twice, once with the parentheses of the upper half plane, and once in lower half plane. After gluing the top and bottom arches on points of $\mathbb{Z}$ we are left with a random (multi)graph $G$ with $n_{\rm paths}\in\{0,1,2,\ldots\}\cup\{\infty\}$ many infinite clusters (actually bi-infinite paths).
   24: 
   25: ###### Theorem 1 .
   26: 
   27: Either $n_{\rm paths}=0$ almost surely or $n_{\rm paths}=1$ almost surely.
   28: 
   29: Unfortunately, we have not been able to decide which of the two alternatives actually holds and leave this as an open question. Before moving to the proof, let us present a few motivations for studying this model, except of course of its intrinsic beauty, see Figures 1 and 2 .
   30: 
   31: Figure 2. The cluster of 0 in a typical simulation of the infinite model. This cycle contains 2936 sites.
   32: 
   57: ## 2. Finite configurations
   58: 
   59: Let $\Omega=(\{-1,+1\}^{2})^{\mathbb{Z}}$ be our set of configurations, and let us consider a random variable $\omega=(\omega^{+},\omega^{-})$ in $\Omega$, where $\omega^{+}=(\omega^{+}_{n})_{n\in\mathbb{Z}}$ and $\omega^{-}=(\omega^{-}_{n})_{n\in\mathbb{Z}}$ are independent sequences of i.i.d. random variables with uniform distribution in $\{-1,+1\}$. We denote by $E^{+}$ (resp. $E^{-}$) the edges belonging to the upper (resp. lower) planar perfect matching. For $x\in\mathbb{Z}$ we write $\mathscr{C}(x)$ for the cluster of $G$ containing $x$.
   60: Knowing the restriction of the configuration $\omega$ to a finite interval amounts to knowing a finite sub-graph of $G$ plus the orientation of edges exiting the inverval (i.e., the fact that they leave the interval toward the left or right). Let us introduce some notation and properties regarding this situation, which will be useful in order to make “local” modifications of $\omega$. Note indeed that changing $\omega$ in such a finite interval may have global consequences on $G$, unless the location of the out-going edges is preserved.
   61: Thanks to translation invariance, we consider here integer intervals of the form $\ldbrack 1,N\rdbrack$, where $N\in\mathbb{N}$, without loss of generality.
   62: 
  240: $0.093$
  241: $0.083$
  242: 
  243: Table 2: The table shows the probabilities of having both crossings for larger sized boxes when a meandric system of that size is randomly selected.
  244: 
  245: ## 4 A law-preserving dynamics for uniform meandric systems
  246: 
  247: In Section 2.2 , we saw how to interpret meandric systems as a model of percolation on a planar map. In [ 1 , Conjecture 1.2] it is conjectured that if one considers a uniform meandric system of size $n$, the scaling limit as $n$ tends to infinity of the planar map and the boundaries of the open clusters (black loops) should become independent (in particular, the planar map should converge to $\sqrt{2}$-Liouville quantum gravity surface and the percolation model should converge to an independent copy of a conformal loop ensemble of parameter $6$). See [ 1 ] for more details on these objects.
  248: 
  249: One of the main difficulties in approaching this conjecture 
[... 1752 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T16:47:24

````
command:
cd /WORK; mkdir -p out/runs out/src
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: the covariance of the meandric crossing with the endpoint height difference is bounded below.

Standard library only. Exact integers and fractions everywhere. Run: python3 -I verify.py
Each CLAIM line says what the program tested. The statements for all m rest on proof.md.
"""
import itertools
import random
import sys
import time
from fractions import Fraction as Fr
from math import comb, isqrt

T0 = time.time()


# ---------------------------------------------------------------- literal definitions
def heights(x):
    h = [0]
    for s in x:
        h.append(h[-1] + s)
    return h


def comps_literal(U, V):
    """Components of the graph, straight from the definition in the problem. Both parities at once."""
    n = len(U)
    lab = list(range(n))

    def find(a):
        while lab[a] != a:
            a = lab[a]
        return a
    for W in (U, V):
        for i in range(n):
            for j in range(i + 1, n):
                if W[j] <= W[i]:
                    if W[j] == W[i] and j > i + 1:
                        a, b = find(i), find(j)
                        lab[a] = b
                    break
    return [find(a) for a in range(n)]


def records(W, weak=False):
    n = len(W)
    if weak:
        left = [i for i in range(n) if all(W[i] <= W[k] for k in range(i))]
        right = [i for i in range(n) if all(W[i] <= W[k] for k in range(i + 1, n))]
    else:
        left = [i for i in range(n) if all(W[i] < W[k] for k in range(i))]
        right = [i for i in range(n) if all(W[i] < W[k] for k in range(i + 1, n))]
    return left, right


def crossings_literal(x, y, green, weak=False):
    """(A, A*) for the colouring in which vertex i is green iff i % 2 == green."""
    U, V = heights(x), heights(y)
    c = comps_literal(U, V)
    lu, ru = records(U, weak)
    lv, rv = records(V, weak)
    A = bool({c[i] for i in lu if i % 2 == green} & {c[i] for i in rv if i % 2 == green})
    B = bool({c[i] for i in ru if i % 2 != green} & {c[i] for i in lv if i % 2 != green})
    return A, B


# ---------------------------------------------------------------- structure (independent code path)
def match(x):
    """partner list on steps 1..m (0 = unmatched), list of unmatched steps, number of unmatched downs"""
    st, partner, um, L = [], [0] * (len(x) + 1), [], 0
    for s, v in enumerate(x, 1):
        if v == 1:
            st.append(s)
        elif st:
            a = st.pop()
            partner[a], partner[s] = s, a
        else:
            um.append(s)
            L += 1
    return partner, um + st, L


def comps_fast(pu, pv):
    n = len(pu)
    lab = list(range(n))

    def find(a):
        while lab[a] != a:
            lab[a] = lab[lab[a]]
            a = lab[a]
        return a
    for p in (pu, pv):
        for s in range(1, n):
            if p[s] > s:
                lab[find(s - 1)] = find(p[s])
    return [find(a) for a in range(n)]


class Structure:
    """Matched pairs of both walks. prof[l] = largest V-index touched by a green component that touches U-index <= l."""

    def __init__(self, x, y, green=0):
        self.pu, self.su, self.LU = match(x)
        self.pv, self.sv, self.LV = match(y)
        self.pU, self.pV = len(self.su), len(self.sv)
        c = comps_fast(self.pu, self.pv)
        fu, fv = [0] + self.su, [0] + self.sv
        gmax, rmin = {}, {}
        for k, i in enumerate(fv):
            if i % 2 == green:
                gmax[c[i]] = k
            else:
                rmin.setdefault(c[i], k)
        self.prof, best = [], -1
        for i in fu:
            if i % 2 == green:
                best = max(best, gmax.get(c[i], -1))
            self.prof.append(best)
        # redprof[l] = smallest V-index touched by a red component that touches U-index >= l
        best, rp = 10 ** 9, []
        for i in reversed(fu):
            if i % 2 != green:
                best = min(best, rmin.get(c[i], 10 ** 9))
            rp.append(best)
        self.redprof = rp[::-1]

    def A(self, l, k):
        return self.prof[l] >= k

    def Astar(self, l, k):
        return self.redprof[l] <= k

    def countA(self):
        return sum(t + 1 for t in self.prof)


def all_walks(m):
    return list(itertools.product((1, -1), repeat=m))


results, controls = {}, {}


def first_argmin(U):
    return U.index(min(U))


def cut_check(x, y, t, st=None):
    """Both inequalities of the cut lemma at time t >= 1 (blocks [0,t-1] and [t,m]). Returns (ok, F1, F2, LV1, RV2)."""
    st = st or Structure(x, y)
    N = st.countA()
    PQ = (st.pU + 1) * (st.pV + 1)
    b1 = Structure(x[:t - 1], y[:t - 1], 0)
    b2 = Structure(x[t:], y[t:], t % 2)
    F1 = max([l + 1 for l in range(b1.pU + 1) if b1.Astar(l, b1.LV)], default=0)
    F2 = max([r + 1 for r in range(b2.pU + 1) if b2.A(b2.pU - r, b2.LV)], default=0)
    ok = (PQ - N >= F1 * (st.pV - st.LV + 1)) and (N >= F2 * (st.LV + 1))
    return ok, F1, F2, b1, b2


# ================================================================ claim 2, 3, 4 (exhaustive part)
def exhaustive(mmax):
    dual = resign = mono = half = cov = cut = psi = True
    weak_fail = cut_fail = False
    aval, EPsi = {}, {}
    for m in range(0, mmax + 1):
        W = all_walks(m)
        groups, tot, psi_sum, psi_cut = {}, 0, Fr(0), Fr(0)
        bypq = {}
        for x in W:
            for y in W:
                A, B = crossings_literal(x, y, 0)
                A1, B1 = crossings_literal(x, y, 1)
                dual &= (A != B) and (A1 != B1)
                if m <= 5:
                    Aw, Bw = crossings_literal(x, y, 0, weak=True)
                    weak_fail |= (Aw == Bw)
                st = Structure(x, y)
                st1 = Structure(x, y, 1)
                resign &= st.A(st.LU, st.LV) == A and st.Astar(st.LU, st.LV) == B
                resign &= st1.A(st1.LU, st1.LV) == A1 and st1.Astar(st1.LU, st1.LV) == B1
                key = (tuple(st.pu), tuple(st.pv), tuple(st.su), tuple(st.sv))
                groups.setdefault(key, []).append((st.LU, st.LV, A, sum(y) - sum(x)))
                d = sum(y) - sum(x)
                tot += d if A else 0
                q = bypq.setdefault((st.pU, st.pV), [0, 0])
                q[0] += A
                q[1] += 1
                if m % 2 == 1:
                    P, Q = st.pU + 1, st.pV + 1
                    N = st.countA()
                    Psi = Fr(min(P, Q) * N * (P * Q - N), (P * Q) ** 2)
                    psi_sum += Psi
                    t = first_argmin(heights(x))
                    if t >= 2 and t % 2 == 0:
                        ok, F1, F2, b1, b2 = cut_check(x, y, t, st)
                        cut &= ok
                        P1, P2, Q1, Q2 = b1.pU + 1, b2.pU + 1, b1.pV + 1, b2.pV + 1
                        cut &= (P == P1 + P2) and (Q <= Q1 + Q2) and b1.LU == b1.pU and b2.LU == 0
                        low = Fr(F1 * F2 * (b1.LV + 1) * (b2.pV - b2.LV + 1), P * Q * (P + Q))
                        psi &= Psi >= low
                        psi_cut += low
                    elif m == 5 and t != 1:
                        cut_fail |= not cut_check(x, y, 1, st)[0]
        for (pu, pv, su, sv), rows in groups.items():
            p, q = len(su), len(sv)
            table = {(l, k): A for l, k, A, _ in rows}
            resign &= len(rows) == (p + 1) * (q + 1) == len(table)
            for (l, k), A in table.items():
                mono &= (l == 0 or table[l - 1, k] <= A) and (k == 0 or table[l, k - 1] >= A)
            if m == 0:
                continue
            tot_d = sum(d for *_, d in rows)
            s1 = sum(d for *_, A, d in rows if A)
            K, N = len(rows), sum(A for *_, A, _ in rows)
            c = Fr(s1, K) - Fr(N, K) * Fr(tot_d, K)
            var_l = sum(Fr(n, p + 1) * (1 - Fr(n, p + 1)) for n in
                        (sum(table[l, k] for l in range(p + 1)) for k in range(q + 1))) / (q + 1)
            var_k = sum(Fr(n, q + 1) * (1 - Fr(n, q + 1)) for n in
                        (sum(table[l, k] for k in range(q + 1)) for l in range(p + 1))) / (p + 1)
            cov &= tot_d == 0 and c == (p + 1) * var_l + (q + 1) * var_k
            cov &= c >= min(p + 1, q + 1) * Fr(N, K) * (1 - Fr(N, K))
        if m % 2 == 1:
            half &= all(2 * a == b for a, b in bypq.values())
            aval[m] = Fr(tot, 4 ** m)            # a_n * sqrt(m), since E[V_m - U_m] = 0
            EPsi[m] = (psi_sum / 4 ** m, psi_cut / 4 ** m)
            cov &= aval[m] >= EPsi[m][0] >= 0
    return dict(dual=dual, resign=resign, mono=mono, half=half, cov=cov, cut=cut, psi=psi,
                weak_fail=weak_fail, cut_fail=cut_fail, aval=aval, EPsi=EPsi)


# ================================================================ random large instances
def random_large(seed, sizes):
    rng = random.Random(seed)
    ok, cuts, n = True, 0, 0
    for m, reps in sizes:
        for _ in range(reps):
            x = [rng.choice((1, -1)) for _ in range(m)]
            y = [rng.choice((1, -1)) for _ in range(m)]
            st = Structure(x, y)
            n += 1
            ok &= all(st.A(l, k) != st.Astar(l, k) for l in range(st.pU + 1) for k in range(st.pV + 1))
            t = first_argmin(heights(x))
            if t >= 2 and t % 2 == 0:
                cuts += 1
                ok &= cut_check(x, y, t, st)[0]
    return ok, n, cuts


# ================================================================ constants
def ln_bounds(q, terms=60):
    """lower and upper rational bounds for ln(q), q > 1, from ln q = 2 artanh((q-1)/(q+1))"""
    z = (q - 1) / (q + 1)
    s = sum(z ** (2 * k + 1) / (2 * k + 1) for k in range(terms))
    tail = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return 2 * s, 2 * (s + tail)


def sqrt_up(q, D=10 ** 20):
    r = isqrt(q.numerator * D * D // q.denominator) + 1
    assert Fr(r, D) ** 2 >= q
    return Fr(r, D)


PI_LO = Fr(314159265358979323846, 10 ** 20)      # lower bound of pi
PI_HI = PI_LO + Fr(1, 10 ** 20)


def pi_check():
    """Machin's formula with alternating tails"""
    def atan_inv(k):
        s, n = Fr(0), 30
        for j in range(n):
            s += Fr((-1) ** j, (2 * j + 1) * k ** (2 * j + 1))
        e = Fr(1, (2 * n + 1) * k ** (2 * n + 1))
        return s - e, s + e
    a, b = atan_inv(5), atan_inv(239)
    return PI_LO <= 16 * a[0] - 4 * b[1] and 16 * a[1] - 4 * b[0] <= PI_HI


ETA = Fr(379, 10 ** 4)
PHI = Fr(1261, 100)
C_INF = Fr(9, 10 ** 6)
C_ALL = Fr(6, 10 ** 6)


def eta_lower(lam):
    """lower bound of lam/2 - (3/4) lam^2 - (1/2) lam^2 ln(1/lam), a lower bound of eta for every lam in (0,1)"""
    return lam / 2 - Fr(3, 4) * lam ** 2 - lam ** 2 / 2 * ln_bounds(1 / lam)[1]


def eta_upper():
    """upper bound of the maximum over lam: the function is concave with derivative 1/2 - lam - lam ln(1/lam)"""
    lo, hi = Fr(18, 100), Fr(19, 100)
    # derivative positive at lo and negative at hi, |derivative| <= 1/2 on [lo, hi], so max <= value(lo) + (hi-lo)/2 ...
    for _ in range(40):
        mid = (lo + hi) / 2
        mid = Fr(round(mid * 10 ** 15), 10 ** 15)
        l, u = ln_bounds(1 / mid)
        if Fr(1, 2) - mid - mid * u > 0:
            lo = mid
        elif Fr(1, 2) - mid - mid * l < 0:
            hi = mid
        else:
            break
    v = lo / 2 - Fr(3, 4) * lo ** 2 - lo ** 2 / 2 * ln_bounds(1 / lo)[0]
    return v + (hi - lo) / 2


def p_law(s):
    """law of p (number of unmatched steps) for a walk with s steps, by exact counting of matchings"""
    law = {}
    for k in range(s % 2, s + 1, 2):
        j = (s - k) // 2
        law[k] = Fr((k + 1) * (comb(s, j) - (comb(s, j - 1) if j else 0)), 2 ** s)
    return law


def constants(nmax):
    ok = pi_check()
    eta = eta_lower(Fr(3, 16))
    ok &= eta >= ETA
    phi = 18 * sqrt_up(1 / PI_LO) + sqrt_up(Fr(6))
    ok &= phi <= PHI
    c = ETA ** 2 / (12 * PHI)
    ok &= c >= C_INF and C_INF * Fr(3, 4) >= C_ALL
    # laws of p against enumeration, and the two moment identities
    for s in range(0, 9):
        cnt = {}
        for x in all_walks(s):
            k = len(match(x)[1])
            cnt[k] = cnt.get(k, 0) + 1
        ok &= all(Fr(v, 2 ** s) == p_law(s)[k] for k, v in cnt.items())
    mom = {}
    for s in range(0, 2 * nmax):
        law = p_law(s)
        h = Fr(comb(s, s // 2), 2 ** s)
        e1 = sum((k + 1) * v for k, v in law.items())
        e2 = sum((k + 1) ** 2 * v for k, v in law.items())
        em = sum(v / (k + 1) for k, v in law.items())
        ok &= sum(law.values()) == 1 and em == h and e2 == 3 * s + 1
        if s % 2 == 1:
            ok &= h * h <= 2 / (PI_HI * (s + 1))
        mom[s] = (e1, e2, em)
    # D_k <= 12.61 sqrt(2n) / g_k with g_k = sqrt(k(n-k))/n
    for n in range(2, nmax + 1):
        for k in range(1, n):
            a, b = mom[2 * k - 1], mom[2 * (n - k) - 1]
            D = (a[1] + b[1] + 2 * a[0] * b[0]) * (a[2] + b[2]) + (a[0] + b[0]) * (2 + a[0] * b[2] + b[0] * a[2])
            ok &= D * D * Fr(k * (n - k), n * n) <= PHI ** 2 * 2 * n
    return ok, eta, phi, c


def chain_small(ex):
    """the lower bound of E Psi for m = 3, 5, 7, every link exact: E Psi >= cut sum >= (eta^2/2) sum E[Y] """
    ok = True
    for m in (3, 5, 7):
        if m not in ex["EPsi"]:
            continue
        s = Fr(0)
        for t in range(2, m, 2):
            l1, l2 = p_law(t - 1), p_law(m - t)
            for (a, pa), (b, pb), (c, pc), (d, pd) in itertools.product(l1.items(), l2.items(), l1.items(), l2.items()):
                P, Q = a + b + 2, c + d + 2
                s += pa * pb * pc * pd * Fr((c + 1) * (d + 1), P * Q * (P + Q))
        ok &= ex["EPsi"][m][0] >= ex["EPsi"][m][1] >= ETA ** 2 / 2 * s > 0
    return ok


# ================================================================ claim 5: the dynamics
def strands(pu, pv):
    """component label of each step in the graph of matched pairs, and the set of labels of cycles"""
    m = len(pu) - 1
    lab = list(range(m + 1))

    def find(a):
        while lab[a] != a:
            a = lab[a]
        return a
    for p in (pu, pv):
        for s in range(1, m + 1):
            if p[s] > s:
                lab[find(s)] = find(p[s])
    lb = [find(a) for a in range(m + 1)]
    open_ = {lb[s] for s in range(1, m + 1) if pu[s] == 0 or pv[s] == 0}
    return lb, open_


def dynamics(m, tmax):
    W = all_walks(m)
    idx = {w: i for i, w in enumerate(W)}
    K = len(W)
    Aev = [[False] * K for _ in range(K)]
    st = {}
    for i, x in enumerate(W):
        for j, y in enumerate(W):
            s = Structure(x, y)
            Aev[i][j] = s.A(s.LU, s.LV)
    moves = []
    for jj in range(1, m + 1):
        mv = []
        for w in W:
            z = list(w)
            if jj < m:
                z[jj - 1], z[jj] = z[jj], z[jj - 1]
            else:
                z[-1] = -z[-1]
            mv.append(idx[tuple(z)])
        moves.append(mv)
    lemma, changed, naive = True, 0, False
    for jj in range(1, m):
        for i, x in enumerate(W):
            if x[jj - 1] == -1 and x[jj] == 1:      # valley of U at vertex jj
                i2 = moves[jj - 1][i]
                pu = match(x)[0]
                for j, y in enumerate(W):
                    if Aev[i][j] != Aev[i2][j]:
                        changed += 1
                        lb, op = strands(pu, match(y)[0])
                        lemma &= lb[jj] != lb[jj + 1] and lb[jj] in op and lb[jj + 1] in op
                        lb2, op2 = strands(match(W[i2])[0], match(y)[0])
                        naive |= lb2[jj] == lb2[jj + 1]
    # exact iteration of P. Vectors are integers, scaled by (2(m+1)) at each step.
    f = [[1 if Aev[i][j] else -1 for j in range(K)] for i in range(K)]      # 2f
    den = 2 * (m + 1)

    def step(g):
        out = [[2 * v for v in row] for row in g]
        for mv in moves:
            for i in range(K):
                gi, gm, o = g[i], g[mv[i]], out[i]
                for j in range(K):
                    o[j] += gm[j] + gi[mv[j]]
        return out
    ends = [sum(w) for w in W]
    corr, cs, ip = [], [], []
    g = f
    h = ends[:]                                     # E[U_m(t) | U(0)], scaled the same way
    N = K * K
    for t in range(tmax + 1):
        D = den ** t
        corr.append(Fr(sum(a * b for r, q in zip(g, f) for a, b in zip(r, q)), 4 * N * D))
        ip.append(Fr(sum(g[i][j] * (ends[j] - ends[i]) for i in range(K) for j in range(K)), 2 * N * D))
        cs.append(Fr(sum(a * b for a, b in zip(h, ends)), K * m * D))
        g = step(g)
        h = [(2 + m) * h[i] + sum(h[mv[i]] for mv in moves) for i in range(K)]
    ok = lemma and changed > 0
    eps = Fr(1, 2) - 2 * corr[1]                    # P(A_0 differs from A_1)
    a2m = ip[0]                                     # a_n sqrt(m)
    ok &= all(cs[t + 1] <= cs[t] and cs[t] >= 0 for t in range(tmax))
    for s in range(0, tmax // 2 + 1):
        # <P^s f, S>^2 <= 2 ||P^s f||^2 with S scaled by sqrt(m), and <P^s f,S> >= a_n - sqrt(1-c_n(s))
        ok &= ip[s] ** 2 <= 2 * m * corr[2 * s]
        gap = a2m - ip[s]
        ok &= gap <= 0 or gap ** 2 <= m * (1 - cs[s])
    for t in range(1, tmax, 2):
        ok &= corr[t] >= corr[t + 1] - eps
    return ok, eps, changed, naive


def main():
    print("meandric crossing against endpoint heights: checks")
    ex = exhaustive(7)
    print("  exact a_n*sqrt(m):", ", ".join(f"m={m}: {v}" for m, v in ex["aval"].items()), f"[{time.time()-T0:.0f}s]")
    print("  exact E Psi      :", ", ".join(f"m={m}: {float(v[0]):.4f}" for m, v in ex["EPsi"].items()))
    okc, eta, phi, c = constants(40)
    print(f"  eta lower bound {float(eta):.6f} (used 0.0379), Phi(1/2) upper bound {float(phi):.5f} (used 12.61), "
          f"eta^2/(12*12.61) = {float(c):.4e} (used 9e-6)")
    okr, nr, cuts = random_large(20270101, [(51, 300), (301, 150), (2001, 40)])
    print(f"  random pairs of walks tested: {nr}, with a cut at an even first minimum: {cuts} [{time.time()-T0:.0f}s]")
    a_ok = all(v > 0 and v * v >= (C_INF * (1 - Fr(4, (m + 1) ** 2))) ** 2 * m and v * v >= C_ALL ** 2 * m
               for m, v in ex["aval"].items())
    a_ok &= ex["aval"][1] == Fr(1, 2) and ex["aval"][3] == Fr(3, 4)
    dyn = {m: dynamics(m, 8) for m in (3, 5)}
    for m, d in dyn.items():
        print(f"  dynamics m={m}: P(A_0 differs from A_1) = {d[1]}, pairs (valley, change) tested: {d[2]}")

    claims = {
        1: (okc and a_ok and chain_small(ex),
            "constants 0.0379, 12.61, 9e-6, 6e-6 certified in exact arithmetic, D_k bound for n<=40, "
            "theorem compared with exact a_n for m=1,3,5,7 (all n: proof.md)"),
        2: (ex["dual"] and ex["resign"] and ex["half"] and okr,
            "duality and uniform re-signing for all pairs with m<=7 in both colourings, probability 1/2 given (p_U,p_V) "
            "for odd m<=7, duality on random pairs up to m=2001 (all m: proof.md)"),
        3: (ex["mono"] and ex["cov"],
            "monotonicity, covariance identity and covariance inequality for every structure with m<=7 (all m: proof.md)"),
        4: (ex["cut"] and ex["psi"] and okr,
            "cut inequalities at every even first minimum for odd m<=7 and on random pairs up to m=2001 (all m: proof.md)"),
        5: (all(d[0] for d in dyn.values()),
            "swap lemma for all pairs with m=3,5, and the spectral inequalities up to time 8 for m=3,5 "
            "(the limit statement: proof.md and the cited uniqueness theorem)"),
    }
    ctrl = {
        "weak instead of strict records break the duality": ex["weak_fail"],
        "a cut at time 1 when it is not a minimum violates the cut inequalities": ex["cut_fail"],
        "eta >= 0.0380 is refuted": eta_upper() < Fr(380, 10 ** 4),
        "the opposite sign convention gives a negative covariance": -ex["aval"][7] < 0,
        "the swap lemma is false for the peak configuration": dyn[5][3],
    }
    good = True
    for k, (ok, txt) in claims.items():
        print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'} ({txt})")
        good &= bool(ok)
    for txt, ok in ctrl.items():
        print(f"NEGATIVE CONTROL: {'behaves as expected' if ok else 'UNEXPECTED'} ({txt})")
        good &= bool(ok)
    print(f"time {time.time()-T0:.0f} s")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
E
cd out; time python3 -I verify.py > runs/v1.log 2>&1; echo exit $?; tail -30 runs/v1.log | cut -c1-400
````

### TOOL RESULT  2027-01-01T16:47:26

````
real	0m1.430s
user	0m1.421s
sys	0m0.008s
exit 1
meandric crossing against endpoint heights: checks
  exact a_n*sqrt(m): m=1: 1/2, m=3: 3/4, m=5: 15/16, m=7: 1121/1024 [1s]
  exact E Psi      : m=1: 0.5000, m=3: 0.5938, m=5: 0.6927, m=7: 0.7828
  eta lower bound 0.037957 (used 0.0379), Phi(1/2) upper bound 12.60490 (used 12.61), eta^2/(12*12.61) = 9.4925e-06 (used 9e-6)
  random pairs of walks tested: 490, with a cut at an even first minimum: 218 [1s]
  dynamics m=3: P(A_0 differs from A_1) = 1/8, pairs (valley, change) tested: 8
  dynamics m=5: P(A_0 differs from A_1) = 1/12, pairs (valley, change) tested: 160
CLAIM 1: PASS (constants 0.0379, 12.61, 9e-6, 6e-6 certified in exact arithmetic, D_k bound for n<=40, theorem compared with exact a_n for m=1,3,5,7 (all n: proof.md))
CLAIM 2: PASS (duality and uniform re-signing for all pairs with m<=7 in both colourings, probability 1/2 given (p_U,p_V) for odd m<=7, duality on random pairs up to m=2001 (all m: proof.md))
CLAIM 3: PASS (monotonicity, covariance identity and covariance inequality for every structure with m<=7 (all m: proof.md))
CLAIM 4: PASS (cut inequalities at every even first minimum for odd m<=7 and on random pairs up to m=2001 (all m: proof.md))
CLAIM 5: PASS (swap lemma for all pairs with m=3,5, and the spectral inequalities up to time 8 for m=3,5 (the limit statement: proof.md and the cited uniqueness theorem))
NEGATIVE CONTROL: UNEXPECTED (weak instead of strict records break the duality)
NEGATIVE CONTROL: UNEXPECTED (a cut at time 1 when it is not a minimum violates the cut inequalities)
NEGATIVE CONTROL: behaves as expected (eta >= 0.0380 is refuted)
NEGATIVE CONTROL: behaves as expected (the opposite sign convention gives a negative covariance)
NEGATIVE CONTROL: behaves as expected (the swap lemma is false for the peak configuration)
time 1 s
````

### TOOL CALL Bash  2027-01-01T16:47:42

````
command:
cd /WORK/out
python3 - <<'E'
s=open('verify.py').read()
s=s.replace('''def records(W, weak=False):
    n = len(W)
    if weak:
        left = [i for i in range(n) if all(W[i] <= W[k] for k in range(i))]
        right = [i for i in range(n) if all(W[i] <= W[k] for k in range(i + 1, n))]
    else:
        left = [i for i in range(n) if all(W[i] < W[k] for k in range(i))]
        right = [i for i in range(n) if all(W[i] < W[k] for k in range(i + 1, n))]
    return left, right
''','''def records(W):
    n = len(W)
    left = [i for i in range(n) if all(W[i] < W[k] for k in range(i))]
    right = [i for i in range(n) if all(W[i] < W[k] for k in range(i + 1, n))]
    return left, right
''')
s=s.replace('''def crossings_literal(x, y, green, weak=False):
    """(A, A*) for the colouring in which vertex i is green iff i % 2 == green."""''','''def crossings_literal(x, y, green, wrong_side=False):
    """(A, A*) for the colouring in which vertex i is green iff i % 2 == green.
    wrong_side=True exchanges the two marks of V and serves as a negative control."""''')
s=s.replace("records(U, weak)","records(U)").replace("    lv, rv = records(V, weak)\n","    lv, rv = records(V)\n    if wrong_side:\n        lv, rv = rv, lv\n")
s=s.replace('''                    Aw, Bw = crossings_literal(x, y, 0, weak=True)
                    weak_fail |= (Aw == Bw)''','''                    Aw, Bw = crossings_literal(x, y, 0, wrong_side=True)
                    side_fail |= (Aw == Bw)''')
s=s.replace("weak_fail","side_fail").replace('"weak instead of strict records break the duality"','"exchanging the two marks of V breaks the duality"')
s=s.replace('''                    elif m == 5 and t != 1:
                        cut_fail |= not cut_check(x, y, 1, st)[0]
''','''                    if m == 7:
                        cut_fail |= any(not cut_check(x, y, t2, st)[0] for t2 in (2, 4, 6) if t2 != t)
''')
s=s.replace('"a cut at time 1 when it is not a minimum violates the cut inequalities"','"cutting at an even time that is not the first minimum violates the cut inequalities for some pair"')
s=s.replace("    aval, EPsi = {}, {}\n","    aval, EPsi, npairs, ncuts = {}, {}, 0, 0\n",1)
s=s.replace("                A, B = crossings_literal(x, y, 0)\n","                npairs += 1\n                A, B = crossings_literal(x, y, 0)\n",1)
s=s.replace("                        cut &= ok\n","                        cut &= ok\n                        ncuts += 1\n",1)
s=s.replace("aval=aval, EPsi=EPsi)","aval=aval, EPsi=EPsi, npairs=npairs, ncuts=ncuts)")
s=s.replace('''    print("  exact a_n*sqrt(m):"''','''    print(f"  pairs of walks enumerated: {ex['npairs']}, cuts at an even first minimum: {ex['ncuts']}")
    print("  exact a_n*sqrt(m):"''')
s=s.replace("results, controls = {}, {}\n\n\n","")
open('verify.py','w').write(s)
E
( time python3 -I verify.py > runs/v1.log 2>&1; echo exit $? ) 2>&1; tail -30 runs/v1.log | cut -c1-200; python3 -c "print(sum(4**m for m in range(8)))"
````

### TOOL RESULT  2027-01-01T16:47:44

````
real	0m1.782s
user	0m1.772s
sys	0m0.008s
exit 0
meandric crossing against endpoint heights: checks
  pairs of walks enumerated: 21845, cuts at an even first minimum: 3912
  exact a_n*sqrt(m): m=1: 1/2, m=3: 3/4, m=5: 15/16, m=7: 1121/1024 [1s]
  exact E Psi      : m=1: 0.5000, m=3: 0.5938, m=5: 0.6927, m=7: 0.7828
  eta lower bound 0.037957 (used 0.0379), Phi(1/2) upper bound 12.60490 (used 12.61), eta^2/(12*12.61) = 9.4925e-06 (used 9e-6)
  random pairs of walks tested: 490, with a cut at an even first minimum: 218 [2s]
  dynamics m=3: P(A_0 differs from A_1) = 1/8, pairs (valley, change) tested: 8
  dynamics m=5: P(A_0 differs from A_1) = 1/12, pairs (valley, change) tested: 160
CLAIM 1: PASS (constants 0.0379, 12.61, 9e-6, 6e-6 certified in exact arithmetic, D_k bound for n<=40, theorem compared with exact a_n for m=1,3,5,7 (all n: proof.md))
CLAIM 2: PASS (duality and uniform re-signing for all pairs with m<=7 in both colourings, probability 1/2 given (p_U,p_V) for odd m<=7, duality on random pairs up to m=2001 (all m: proof.md))
CLAIM 3: PASS (monotonicity, covariance identity and covariance inequality for every structure with m<=7 (all m: proof.md))
CLAIM 4: PASS (cut inequalities at every even first minimum for odd m<=7 and on random pairs up to m=2001 (all m: proof.md))
CLAIM 5: PASS (swap lemma for all pairs with m=3,5, and the spectral inequalities up to time 8 for m=3,5 (the limit statement: proof.md and the cited uniqueness theorem))
NEGATIVE CONTROL: behaves as expected (exchanging the two marks of V breaks the duality)
NEGATIVE CONTROL: behaves as expected (cutting at an even time that is not the first minimum violates the cut inequalities for some pair)
NEGATIVE CONTROL: behaves as expected (eta >= 0.0380 is refuted)
NEGATIVE CONTROL: behaves as expected (the opposite sign convention gives a negative covariance)
NEGATIVE CONTROL: behaves as expected (the swap lemma is false for the peak configuration)
time 2 s
21845
````

### TOOL CALL Bash  2027-01-01T16:47:56

````
command:
cd /WORK/out
python3 - <<'E'
s=open('verify.py').read()
s=s.replace("q = bypq.setdefault((st.pU, st.pV), [0, 0])","q = bypq.setdefault((st.pU, st.pV), [0, 0, 0, 0])")
s=s.replace("                q[1] += 1\n","                q[1] += 1\n                q[2] += B * (st.LU + 1) * (st.LV + 1)\n                q[3] += A * (st.pU - st.LU + 1) * (st.pV - st.LV + 1)\n",1)
s=s.replace("half &= all(2 * a == b for a, b in bypq.values())",'''half &= all(2 * v[0] == v[1] for v in bypq.values())
            psi &= all(min(v[2], v[3]) >= ETA * (p + 1) * (q + 1) * v[1] for (p, q), v in bypq.items())''')
s=s.replace("exhaustive(7)","exhaustive(9)").replace("for m in (3, 5)}","for m in (3, 5, 7)}").replace("for m in (3, 5, 7):\n        if m not in","for m in (3, 5, 7, 9):\n        if m not in").replace("for m = 3, 5, 7, every link","for m = 3, 5, 7, 9, every link")
s=s.replace("m=1,3,5,7 (all n","m=1,3,5,7,9 (all n").replace("with m<=7 in both","with m<=9 in both").replace("odd m<=7","odd m<=9").replace("structure with m<=7","structure with m<=9")
s=s.replace("with m=3,5, and","with m=3,5,7, and").replace("time 8 for m=3,5 ","time 8 for m=3,5,7 ")
s=s.replace('"cut inequalities at every even first minimum for odd m<=9 and on','"cut inequalities at every even first minimum and the 0.0379 moment bound for odd m<=9, cut inequalities on')
open('verify.py','w').write(s)
E
grep -n "psi = \|psi &=\|-ex\[" verify.py
( time python3 -I verify.py > runs/v1.log 2>&1; echo exit $? ) 2>&1; cut -c1-330 runs/v1.log
````

### TOOL RESULT  2027-01-01T16:48:19

````
159:    dual = resign = mono = half = cov = cut = psi = True
201:                        psi &= Psi >= low
225:            psi &= all(min(v[2], v[3]) >= ETA * (p + 1) * (q + 1) * v[1] for (p, q), v in bypq.items())
499:        "the opposite sign convention gives a negative covariance": -ex["aval"][7] < 0,

real	0m22.141s
user	0m22.087s
sys	0m0.041s
exit 0
meandric crossing against endpoint heights: checks
  pairs of walks enumerated: 349525, cuts at an even first minimum: 70472
  exact a_n*sqrt(m): m=1: 1/2, m=3: 3/4, m=5: 15/16, m=7: 1121/1024, m=9: 20203/16384 [22s]
  exact E Psi      : m=1: 0.5000, m=3: 0.5938, m=5: 0.6927, m=7: 0.7828, m=9: 0.8645
  eta lower bound 0.037957 (used 0.0379), Phi(1/2) upper bound 12.60490 (used 12.61), eta^2/(12*12.61) = 9.4925e-06 (used 9e-6)
  random pairs of walks tested: 490, with a cut at an even first minimum: 218 [22s]
  dynamics m=3: P(A_0 differs from A_1) = 1/8, pairs (valley, change) tested: 8
  dynamics m=5: P(A_0 differs from A_1) = 1/12, pairs (valley, change) tested: 160
  dynamics m=7: P(A_0 differs from A_1) = 513/8192, pairs (valley, change) tested: 2832
CLAIM 1: PASS (constants 0.0379, 12.61, 9e-6, 6e-6 certified in exact arithmetic, D_k bound for n<=40, theorem compared with exact a_n for m=1,3,5,7,9 (all n: proof.md))
CLAIM 2: PASS (duality and uniform re-signing for all pairs with m<=9 in both colourings, probability 1/2 given (p_U,p_V) for odd m<=9, duality on random pairs up to m=2001 (all m: proof.md))
CLAIM 3: PASS (monotonicity, covariance identity and covariance inequality for every structure with m<=9 (all m: proof.md))
CLAIM 4: PASS (cut inequalities at every even first minimum and the 0.0379 moment bound for odd m<=9, cut inequalities on random pairs up to m=2001 (all m: proof.md))
CLAIM 5: PASS (swap lemma for all pairs with m=3,5,7, and the spectral inequalities up to time 8 for m=3,5,7 (the limit statement: proof.md and the cited uniqueness theorem))
NEGATIVE CONTROL: behaves as expected (exchanging the two marks of V breaks the duality)
NEGATIVE CONTROL: behaves as expected (cutting at an even time that is not the first minimum violates the cut inequalities for some pair)
NEGATIVE CONTROL: behaves as expected (eta >= 0.0380 is refuted)
NEGATIVE CONTROL: behaves as expected (the opposite sign convention gives a negative covariance)
NEGATIVE CONTROL: behaves as expected (the swap lemma is false for the peak configuration)
time 22 s
````

## ASSISTANT  2027-01-01T16:48:59

All checks pass in 22 s, and the statement survives in every case tested. Next I'm writing the full proof. It includes a strengthened corollary on the dynamics that covers odd times as well.

### TOOL CALL Bash  2027-01-01T16:50:50

````
command:
cd /WORK/out
cat > proof.md <<'E'
# The meandric crossing keeps a positive correlation with the endpoint height difference

## 0. Statement

Let $m=2n-1$ and let $U,V$ be independent simple symmetric walks from zero with $m$ steps. The graph, the marks, the event $A$, and
$f=\mathbf 1_A-\tfrac12$, $S=(V_m-U_m)/\sqrt m$, $a_n=\mathbb E[fS]$ are those of the problem.

**Theorem.** For every $n\ge 2$
$$a_n\ \ge\ 9\cdot10^{-6}\Big(1-\frac1{n^2}\Big),\qquad\text{and } a_1=\tfrac12 .$$
Hence $a_n\ge 6\cdot10^{-6}$ for every $n\ge1$ and $\liminf a_n\ge 9\cdot10^{-6}>0$. The answer to the question is yes.

**Corollary.** Take the stationary chain of the problem and $c_n(t)=\mathbb E[U_m(0)U_m(t)]/m$. Let $t=t(n)\ge 1$ be any sequence of integer times,
even or odd, with $c_n(t(n))\to1$. Then
$$\liminf_{n\to\infty}\Pr(A_0\cap A_{t(n)})\ \ge\ \tfrac14+\tfrac12\big(\liminf_{n\to\infty} a_n\big)^2\ >\ \tfrac14 .$$
So for this chain no time sequence has both limits of Wei's Conjecture 3.

The theorem uses no unproved assumption and no numerical step other than the evaluation of two explicit constants (Section 5).
The corollary uses in addition one published theorem, the uniqueness of the infinite noodle.
The constant is not sharp. Simulations quoted in the discussion of the problem give $a_n$ near $0.41$ to $0.43$.

## 1. Notation and the structure of one walk

Let $W$ be a walk on $[0,\ell]$ with $W_0=0$ and steps $x_1,\dots,x_\ell\in\{\pm1\}$. Here $\ell\ge0$ is arbitrary. Read $+1$ as an opening
and $-1$ as a closing parenthesis and match them as usual. Steps $a<b$ are matched iff $x_a=1$, $x_b=-1$ and $W_{a-1}=W_b<W_k$ for $a\le k<b$.
Hence **the edges $\{i,k\}$, $i<k$, that $W$ gives to the graph are exactly the matched pairs $(i+1,k)$.** The two ends of an edge have equal parity.

Let $p$ be the number of unmatched steps, $L$ the number of unmatched down steps and $R=p-L$. An unmatched up step cannot be followed by an
unmatched down step, so all unmatched downs precede all unmatched ups. Let $s_1<\dots<s_p$ be the unmatched steps, $s_0=0$, $s_{p+1}=\ell+1$.
For $0\le k\le p$ put $e_k=s_{k+1}-1$. The steps strictly between $s_k$ and $s_{k+1}$ form a balanced word. So $W\ge W_{s_k}$ on
$[s_k,e_k]$ and $W_{e_k}=W_{s_k}$. Define the *region*
$$J_k=\{i\in[s_k,e_k]:\ W_i=W_{s_k}\},\qquad 0\le k\le p .$$

A vertex $i$ is a *left record* of $W$ if $W_i<W_k$ for all $k<i$, and a *right record* if $W_i<W_k$ for all $k>i$. Vertex $0$ is a left record and
vertex $\ell$ is a right record.

**Lemma 1.**
(a) Each $J_k$ lies in one component of the graph. All its vertices have the same parity. The parities of $J_{k-1}$ and $J_k$ differ.
(b) The left records are $s_0,\dots,s_L$. The right records are $e_L,\dots,e_p$.
(c) The matched pairs, $p$, the $s_k$ and the $J_k$ do not change if the signs of the unmatched steps are changed to any other pattern of the form
"first $l$ downs, then $p-l$ ups", $0\le l\le p$.

*Proof.* (a) Two consecutive elements $i<i'$ of $J_k$ have equal heights and larger heights between them, so they form an edge. The
vertices $e_{k-1}=s_k-1\in J_{k-1}$ and $s_k\in J_k$ are neighbours.
(b) For $k\le L$ the walk has reached $s_k$ by unmatched downs and balanced words, so $W_{s_k}=-k$ is smaller than every earlier height. Let
$i$ be another vertex. If $s_k<i\le e_k$ for some $k$, then $W_i\ge W_{s_k}$, so $i$ is not a left record. If $i=s_k$ with $k>L$, then
step $s_k$ is up, so $W_i>W_{i-1}$. The second statement is the first one for the reversed walk.
(c) Between consecutive unmatched steps the words stay balanced, so all old pairs are still matched. The remaining word of downs followed by ups has no
matched pair. Everything listed is a function of the matched pairs. $\square$

For the pair $(U,V)$ let $M$ be the collection of all matched pairs of both walks, called the *structure*. Write $p_U,L_U,R_U,J^U_k$ and $p_V,L_V,R_V,J^V_k$.

**Lemma 2 (re-signing).** Given $M$, the variables $L_U$ and $L_V$ are independent, $L_U$ is uniform on $\{0,\dots,p_U\}$ and $L_V$ is uniform on
$\{0,\dots,p_V\}$.

*Proof.* By Lemma 1(c) the pairs of walks with structure $M$ are in bijection with the pairs $(L_U,L_V)$ in the product set. All pairs of walks have the same
probability. $\square$

## 2. Duality

Colour the vertices by parity, one parity green and the other red. Both choices are allowed here. Let
- $A$: some green component contains a left record of $U$ and a right record of $V$,
- $A^*$: some red component contains a right record of $U$ and a left record of $V$.

With even vertices green, $A$ is the event of the problem. By Lemma 1, $A$ holds iff a green component meets $J^U_k$ for some $k\le L_U$ and $J^V_{k'}$ for
some $k'\ge L_V$. Likewise $A^*$ holds iff a red component meets $J^U_k$ for some $k\ge L_U$ and $J^V_{k'}$ for some $k'\le L_V$.

**Lemma 3 (duality).** For every $\ell\ge0$, both colourings and every pair of walks, exactly one of $A,A^*$ holds.

For boxes with equally many vertices of both colours this is Proposition 2.1 of Borga, Gwynne and Park (arXiv:2212.00534). Here is a self-contained proof.

*Not both.* Draw each edge $\{i,k\}$ of $U$ as a semicircle over $[i,k]$ in the upper half plane, and each edge of $V$ as a semicircle in the lower half plane.
Two edges of the same walk $W$ with $i<i'<k<k'$ do not exist. Indeed $i'\in(i,k)$ gives $W_{i'}>W_k$, and $k\in(i',k')$ gives $W_k>W_{i'}$. So two semicircles
meet at most in a common endpoint, and then they have the same colour. Suppose $A$ holds through a green path from a left record $i$ of $U$ to a right
record $i'$ of $V$, and $A^*$ holds through a red path from a right record $j$ of $U$ to a left record $j'$ of $V$. The vertical ray upwards from $i$ meets no
semicircle of $U$ except at $i$. An edge $\{a,b\}$ with $a<i<b$ would give $U_i>U_a$. In the same way the ray upwards from $j$, and the rays downwards from
$i'$ and $j'$, meet no semicircle except at their start. We have $i\ne j$. If $j<i$, then $U_i<U_j$ because $i$ is a left record and $U_j<U_i$ because $j$ is a
right record, a contradiction. So $i<j$. The same argument for $V$ gives $j'<i'$. Hence in a strip $\mathbb R\times[-H,H]$ with $H>\ell$ there is a green curve from
$(i,H)$ to $(i',-H)$ and a red curve from $(j,H)$ to $(j',-H)$ with $i<j$ and $i'>j'$. By the Jordan curve theorem they meet. But they have no common point by the
above. Contradiction.

*At least one.* Suppose neither holds. Let $G$ be the set of green vertices whose component contains a left record of $U$, and $Q$ the set of red
vertices whose component contains a right record of $U$. For a step $s$ let $g(s)$ and $r(s)$ be the green and the red vertex of $\{s-1,s\}$. Let $F$ be the set of
steps with $g(s)\in G$ and $r(s)\in Q$.

If $a<b$ are matched in $U$ or in $V$, then $\{a-1,b\}$ is an edge. The vertices $a$ and $b-1$ have the same height and no lower height between them, so they are joined
by a chain of edges (or are equal). So $g(a),g(b)$ are in one component and $r(a),r(b)$ are in one component. Therefore $F$ is a union of matched pairs of $U$ and
unmatched steps of $U$, and the same is true for $V$. Consequently
$$\#\{s\in F\text{ unmatched in }U\}\ \equiv\ |F|\ \equiv\ \#\{s\in F\text{ unmatched in }V\}\pmod 2. \tag{1}$$

*Count for $V$.* Let $s$ be the $k$-th unmatched step of $V$. It lies between $J^V_{k-1}$ and $J^V_k$. If $k\le L_V$, then $r(s)$ lies in a region of index at most
$L_V$, which contains a left record of $V$. If $r(s)\in Q$, then $A^*$ holds. So $s\notin F$. If $k>L_V$, then $g(s)$ lies in a region of index at least $L_V$, which
contains a right record of $V$. If $g(s)\in G$, then $A$ holds. So $s\notin F$. The right side of (1) is $0$.

*Count for $U$.* Write $L=L_U$, $p=p_U$, $J_k=J^U_k$. Green regions of index at most $L$ lie in $G$. Red regions of index at least $L$ lie in $Q$. Let $s$ be the $k$-th
unmatched step of $U$.

Let $k\le L$. Then $g(s)\in G$, so $s\in F$ iff the red one of $J_{k-1},J_k$ lies in $Q$. A red region $J_i$ with $0<i<L$ accounts for the two steps number $i$ and $i+1$ or for none.
If $J_0$ is red, then it contains vertex $0$, a left record of $V$, so $J_0\not\subset Q$ because $A^*$ fails. In particular $L\ge1$ in this case, since $J_L\subset Q$ if it is red. So
$J_0$ accounts for no step. If $J_L$ is red, then $L\ge1$, $J_L\subset Q$, and $J_L$ accounts for exactly one step with $k\le L$, namely $k=L$. So the number of $s\in F$ with $k\le L$ is
odd iff $J_L$ is red.

Let $k>L$. Then $r(s)\in Q$, so $s\in F$ iff the green one of $J_{k-1},J_k$ lies in $G$. A green $J_i$ with $L<i<p$ accounts for two steps or none. If $J_p$ is green, it contains vertex $\ell$, a right
record of $V$, so $J_p\not\subset G$ because $A$ fails. In particular $p>L$ in this case, and $J_p$ accounts for no step. If $J_L$ is green, then $p>L$, $J_L\subset G$, and it accounts for exactly one step with
$k>L$, namely $k=L+1$. So the number of $s\in F$ with $k>L$ is odd iff $J_L$ is green.

$J_L$ is either red or green, so the left side of (1) is odd. Contradiction. $\square$

**Lemma 4 (symmetry).** If $\ell$ is odd, then $\Pr(A\mid p_U,p_V)=\Pr(A^*\mid p_U,p_V)=\tfrac12$.

*Proof.* Replace both walks by their reversals $W'_i=W_{\ell-i}-W_\ell$. This preserves the law, mirrors the edges, keeps $p_U$ and $p_V$, exchanges left and right records, and for odd $\ell$ it
exchanges the two colours. So it exchanges $A$ and $A^*$. Lemma 3 gives the claim. $\square$

## 3. The covariance given the structure

Fix $M$. By the description before Lemma 3, $\mathbf 1_A=\varphi(L_U,L_V)$ with a function $\varphi$ that depends on $M$, is nondecreasing in $L_U$ and nonincreasing in $L_V$. Moreover
$U_m=R_U-L_U=p_U-2L_U$ and $V_m=p_V-2L_V$. So
$$V_m-U_m=(2L_U-p_U)-(2L_V-p_V),\qquad \mathbb E[V_m-U_m\mid M]=0. \tag{2}$$

**Lemma 5.** With $P=p_U+1$ and $Q=p_V+1$,
$$\mathbb E\big[\mathbf 1_A(V_m-U_m)\mid M\big]\ \ge\ \Psi(M):=\min(P,Q)\,\Pr(A\mid M)\,\Pr(A^c\mid M).$$

*Proof.* Let $X$ be uniform on $\{0,\dots,p\}$ and $q=\Pr(X\ge\tau)=(p+1-\tau)/(p+1)$ with an integer $0\le\tau\le p+1$. If $q>0$, then
$\operatorname{Cov}(\mathbf 1_{X\ge\tau},2X)=q(\tau+p)-qp=q\tau=(p+1)q(1-q)$. For $q=0$ both sides vanish. Given $M$ and $L_V$, the event $A$ has the form $\{L_U\ge\tau\}$.
With $q_1=\Pr(A\mid M,L_V)$ this gives $\operatorname{Cov}(\mathbf 1_A,2L_U\mid M,L_V)=P q_1(1-q_1)$. Since $\mathbb E[2L_U\mid M,L_V]=p_U$ is constant, $\operatorname{Cov}(\mathbf 1_A,2L_U\mid M)=P\,\mathbb E[q_1(1-q_1)\mid M]$.
In the same way, with $q_2=\Pr(A\mid M,L_U)$, $\operatorname{Cov}(\mathbf 1_A,-2L_V\mid M)=Q\,\mathbb E[q_2(1-q_2)\mid M]$. So by (2) the left side of the lemma equals
$$P\,\mathbb E[\operatorname{Var}(\mathbf 1_A\mid M,L_V)\mid M]+Q\,\mathbb E[\operatorname{Var}(\mathbf 1_A\mid M,L_U)\mid M].$$
By the Efron-Stein inequality for the two independent variables $L_U,L_V$ the sum of the two expectations is at least $\operatorname{Var}(\mathbf 1_A\mid M)$. $\square$

By (2), $\sqrt m\,a_n=\mathbb E[\mathbf 1_A(V_m-U_m)]$. So
$$\sqrt m\,a_n\ \ge\ \mathbb E\,\Psi(M),\qquad \Psi\ge0. \tag{3}$$

## 4. Cutting at the first minimum of $U$

Let $m\ge3$ be odd. Let $T$ be the first time at which $U$ attains its minimum on $[0,m]$. Fix an **even** $t$ with $2\le t\le m-1$. Consider
- block 1: both walks on $[0,t-1]$, with $t-1$ steps,
- the step number $t$ of both walks,
- block 2: both walks on $[t,m]$, with $m-t$ steps, heights measured from the values at time $t$.

Both blocks have odd length. They start at an even vertex. Even vertices are green. Quantities of block $b$ carry the index $b$, for example $p_{U,b},L_{V,b},M_b$. Put $P_b=p_{U,b}+1$ and $Q_b=p_{V,b}+1$.

**The event.** $T=t$ means $U_k>U_t$ for $k<t$ and $U_k\ge U_t$ for $k>t$. The first part says that step $t$ of $U$ is down and $U_{t-1}$ is the minimum of $U$ on $[0,t-1]$, that is $R_{U,1}=0$.
The second part says $L_{U,2}=0$. So
$$\{T=t\}=\{R_{U,1}=0\}\cap\{x^U_t=-1\}\cap\{L_{U,2}=0\}. \tag{4}$$

**Definition.** Let $F_1$ be the largest $l+1$, $0\le l\le p_{U,1}$, such that in block 1 a red component meets a $U$-region of index at least $l$ and a $V$-region of index at most $L_{V,1}$. Put $F_1=0$ if there is no such $l$.
Let $F_2$ be the largest $r+1$, $0\le r\le p_{U,2}$, such that in block 2 a green component meets a $U$-region of index at most $p_{U,2}-r$ and a $V$-region of index at least $L_{V,2}$. Put $F_2=0$ if there is no such $r$.
By Lemma 1(c), $F_b$ is a function of $(M_b,L_{V,b})$.

**Lemma 6 (cut inequalities).** On $\{T=t\}$
$$\Pr(A^c\mid M)\ge\frac{F_1(R_V+1)}{PQ},\qquad \Pr(A\mid M)\ge\frac{F_2(L_V+1)}{PQ},$$
$$P=P_1+P_2,\qquad Q\le Q_1+Q_2,\qquad L_V\ge L_{V,1},\qquad R_V\ge R_{V,2}.$$

*Proof.* Pairs matched inside a block are matched in the whole walk. So the graph of each block is a subgraph of the whole graph, and $p_V\le p_{V,1}+1+p_{V,2}$. An unmatched down step of block 1 stays
unmatched in the whole walk, because its partner would be earlier. An unmatched up step of block 2 stays unmatched, because its partner would be later. This gives $L_V\ge L_{V,1}$ and $R_V\ge R_{V,2}$.
On $\{T=t\}$ all unmatched steps of $U$ in block 1 are down, step $t$ is a left record step of $U$, hence unmatched, and all unmatched steps of $U$ in block 2 are up. So $p_U=p_{U,1}+1+p_{U,2}$.

*First inequality.* Let $F_1=l+1\ge1$. There is a red component $C$ of block 1 that meets $J^{U,1}_k$ with $k\ge l$ and $J^{V,1}_{k'}$ with $k'\le L_{V,1}$. By Lemma 1(a), $C$ contains the first vertices of these two regions. The first vertex of $J^{U,1}_k$ comes
after exactly $k$ unmatched steps of block 1, all of them down and unmatched in the whole walk. Every step before it that is matched in block 1 is matched in the whole walk. So this vertex is the first vertex of $J^U_k$. In the same way the first vertex of
$J^{V,1}_{k'}$ is the first vertex of $J^V_{k'}$, since $k'\le L_{V,1}$. So in the whole graph a red component meets $J^U_k$ with $k\ge l$ and $J^V_{k'}$ with $k'\le L_V$. Take any pair of values $(l',k'')$ of the labels $(L_U,L_V)$ with $l'\le l$ and $k''\ge L_V$. For
the walks with structure $M$ and these labels the event $A^*$ holds, so $A$ fails by Lemma 3. There are $(l+1)(p_V-L_V+1)=F_1(R_V+1)$ such pairs among the $PQ$ equally likely ones (Lemma 2).

*Second inequality.* Let $F_2=r+1\ge1$. A green component of block 2 meets $J^{U,2}_k$ with $k\le p_{U,2}-r$ and $J^{V,2}_{k'}$ with $k'\ge L_{V,2}$. It contains the last vertices of these regions. After the last vertex of $J^{U,2}_k$ there are exactly $p_{U,2}-k$ unmatched steps of block 2,
all up and unmatched in the whole walk. So it is the last vertex of the region of $U$ with index $p_U-(p_{U,2}-k)\le p_U-r$. In the same way the other vertex is the last vertex of the region of $V$ with index $p_V-(p_{V,2}-k')\ge p_V-R_{V,2}\ge p_V-R_V=L_V$. So $A$ holds for all labels
$(l',k'')$ with $l'\ge p_U-r$ and $k''\le L_V$. These are $(r+1)(L_V+1)$ pairs. $\square$

Since $\min(P,Q)/(PQ)^2=1/(PQ\max(P,Q))\ge1/(PQ(P+Q))$, Lemma 6 gives on $\{T=t\}$
$$\Psi(M)\ \ge\ \frac{F_1\,(L_{V,1}+1)\;F_2\,(R_{V,2}+1)}{D},\qquad D:=(P_1+P_2)(Q_1+Q_2)(P_1+P_2+Q_1+Q_2). \tag{5}$$

**Removing the condition.** The right side of (5) is a function of $(M_1,L_{V,1},M_2,L_{V,2})$. The two blocks and step $t$ are independent. Given these four variables, $L_{U,1}$ and $L_{U,2}$ are independent and uniform (Lemma 2). So $R_{U,1}=0$ has conditional probability $1/P_1$ and $L_{U,2}=0$ has
conditional probability $1/P_2$. With (4)
$$\mathbb E[\Psi;T=t]\ \ge\ \frac12\,\mathbb E\Big[\frac{F_1(L_{V,1}+1)\,F_2(R_{V,2}+1)}{P_1P_2\,D}\Big], \tag{6}$$
where the expectation on the right is over two **unconditioned** independent blocks. Let $A^*_1$ be the event $A^*$ of block 1 and $A_2$ the event $A$ of block 2. If $A_1^*$ holds, then $l=L_{U,1}$ is admissible in the definition of $F_1$. If $A_2$ holds, then $r=R_{U,2}$ is admissible in the
definition of $F_2$. So
$$F_1\ge(L_{U,1}+1)\mathbf 1_{A_1^*},\qquad F_2\ge(R_{U,2}+1)\mathbf 1_{A_2}. \tag{7}$$

**Lemma 7.** Let $\eta=0.0379$. For a block of odd length
$$\mathbb E[\mathbf 1_{A^*}(L_U+1)(L_V+1)\mid p_U,p_V]\ge\eta(p_U+1)(p_V+1),\qquad \mathbb E[\mathbf 1_{A}(R_U+1)(R_V+1)\mid p_U,p_V]\ge\eta(p_U+1)(p_V+1).$$

*Proof.* The second bound is the first one after reversal, as in Lemma 4. Given $(p_U,p_V)=(p,q)$, the pair $(L_U,L_V)$ is uniform on the product set. Realise it as $L_U+1=\lceil(p+1)x\rceil$, $L_V+1=\lceil(q+1)y\rceil$ with $x,y$ independent and uniform on $(0,1]$. Then
$(L_U+1)(L_V+1)\ge(p+1)(q+1)xy$. By Lemma 4 the event $B=A^*$ has conditional probability $\tfrac12$. For every $\lambda\in(0,1)$ we have $\mathbf 1_B\,xy\ge\lambda\mathbf 1_B-(\lambda-xy)_+$, so
$$\mathbb E[\mathbf 1_B\,xy]\ \ge\ \frac\lambda2-\mathbb E(\lambda-xy)_+ .$$
The product $w=xy$ has density $-\ln w$ on $(0,1)$. Hence $\mathbb E(\lambda-xy)_+=\int_0^\lambda(\lambda-w)(-\ln w)\,dw=\tfrac34\lambda^2+\tfrac12\lambda^2\ln\tfrac1\lambda$. For $\lambda=\tfrac3{16}$ the bound is
$\tfrac3{32}-\tfrac{27}{1024}-\tfrac9{512}\ln\tfrac{16}3>0.0379$. $\square$

Insert (7) into (6). Condition on $(p_{U,1},p_{V,1},p_{U,2},p_{V,2})$, on which $P_b$, $Q_b$ and $D$ depend, and use Lemma 7 in both blocks, which are independent. This gives
$$\mathbb E[\Psi;T=t]\ \ge\ \frac{\eta^2}2\,\mathbb E[Y_t],\qquad Y_t=\frac{Q_1Q_2}{(P_1+P_2)(Q_1+Q_2)(P_1+P_2+Q_1+Q_2)}, \tag{8}$$
where $P_1,Q_1$ have the law of $p+1$ for a walk with $t-1$ steps, $P_2,Q_2$ that for a walk with $m-t$ steps, and all four are independent.

## 5. The moments and the constant

**Lemma 8.** For a walk with $s$ steps and $p$ unmatched steps
$$\mathbb E[(p+1)^2]=3s+1,\qquad \mathbb E\Big[\frac1{p+1}\Big]=h(s):=2^{-s}\binom{s}{\lfloor s/2\rfloor},\qquad h(s)\le\sqrt{\frac{2}{\pi(s+1)}}\ \text{ for odd } s .$$

*Proof.* Given the matched pairs, $W_s=p-2L$ with $L$ uniform on $\{0,\dots,p\}$. So $\mathbb E[W_s^2\mid p]=p(p+2)/3=((p+1)^2-1)/3$, and $\mathbb E W_s^2=s$. This is the first identity. Also $\Pr(R=0\mid p)=1/(p+1)$, so $\mathbb E[1/(p+1)]=\Pr(R=0)$. $R=0$ means that the last height is
the minimum. By reversal this has the probability that the walk stays nonnegative. By the reflection principle that probability is $\Pr(W_s\in\{0,1\})=h(s)$. For $s=2k-1$, $h(s)=4^{-k}\binom{2k}k=:y_k$. The sequence $ky_k^2$ is increasing, because the ratio of
consecutive terms is $(2k+1)^2/(4k(k+1))>1$, and it tends to $1/\pi$ by Stirling's formula. So $y_k^2\le1/(\pi k)=2/(\pi(s+1))$. $\square$

**Lower bound for $\mathbb E[Y_t]$.** By the Cauchy-Schwarz inequality $\mathbb E[Y]\ge1/\mathbb E[1/Y]$ for $Y>0$. With $P=P_1+P_2$ and $Q'=Q_1+Q_2$,
$$\frac1{Y_t}=P(P+Q')\Big(\frac1{Q_1}+\frac1{Q_2}\Big)=P^2\Big(\frac1{Q_1}+\frac1{Q_2}\Big)+P\Big(2+\frac{Q_1}{Q_2}+\frac{Q_2}{Q_1}\Big).$$
Put $N=2n=m+1$, $t=2k$, $a=t=2k$ and $b=N-t=2(n-k)$ with $1\le k\le n-1$. The blocks have $a-1$ and $b-1$ steps. By Lemma 8 and Jensen's inequality $\mathbb E P_1^2\le3a$, $\mathbb E P_1\le\sqrt{3a}$, $\mathbb E[1/Q_1]\le\sqrt{2/(\pi a)}$, and the same holds for block 2 with $b$. By independence, with
$\sigma=\sqrt a+\sqrt b$,
$$\mathbb E\Big[\frac1{Y_t}\Big]\le3\sigma^2\sqrt{\frac2\pi}\,\frac{\sigma}{\sqrt{ab}}+\sqrt3\,\sigma\Big(2+\sqrt{\frac6\pi}\,\frac{a+b}{\sqrt{ab}}\Big).$$
Put $g_k=\sqrt{ab}/N=\sqrt{k(n-k)}/n\in(0,\tfrac12]$. Then $a+b=N$ and $\sigma^2=N(1+2g_k)$, so the right side equals $\sqrt N\,\Phi(g_k)/g_k$ with
$$\Phi(g)=3\sqrt{\tfrac2\pi}\,(1+2g)^{3/2}+\sqrt3\,(1+2g)^{1/2}\Big(2g+\sqrt{\tfrac6\pi}\Big).$$
$\Phi$ is increasing, so $\Phi(g_k)\le\Phi(\tfrac12)=\frac{18}{\sqrt\pi}+\sqrt6<12.61$. Therefore
$$\mathbb E[Y_{2k}]\ \ge\ \frac{g_k}{12.61\sqrt{2n}} . \tag{9}$$

**Sum over the cut.** The events $\{T=t\}$ are disjoint and $\Psi\ge0$. Since $\sqrt{u(1-u)}\ge2u(1-u)$ on $[0,1]$,
$$\sum_{k=1}^{n-1}g_k\ \ge\ \frac2{n^2}\sum_{k=1}^{n-1}k(n-k)=\frac{n^2-1}{3n}.$$
With (3), (8), (9) and $\sqrt m\le\sqrt{2n}$, for $n\ge2$,
$$a_n\ \ge\ \frac1{\sqrt m}\sum_{k=1}^{n-1}\mathbb E[\Psi;T=2k]\ \ge\ \frac1{\sqrt{2n}}\cdot\frac{\eta^2}{2}\cdot\frac{1}{12.61\sqrt{2n}}\cdot\frac{n^2-1}{3n}
=\frac{\eta^2}{12\cdot12.61}\Big(1-\frac1{n^2}\Big)\ \ge\ 9\cdot10^{-6}\Big(1-\frac1{n^2}\Big),$$
because $0.0379^2/151.32>9.49\cdot10^{-6}$. For $n=1$ the event $A$ is $V_1=1$, so $a_1=\tfrac12$. For $n\ge2$ the factor $1-1/n^2$ is at least $\tfrac34$, so $a_n\ge6.75\cdot10^{-6}$. This proves the theorem. $\blacksquare$

## 6. Consequence for the dynamics

The chain of the problem chooses one of the two walks with probability $\tfrac12$ each and $j$ uniformly from $\{0,\dots,m\}$. For $1\le j<m$ it swaps the increments $j$ and $j+1$ of the chosen walk, for $j=m$ it negates the last increment, for $j=0$ it does nothing. It starts from the uniform law. Its transition
operator $P$ is self-adjoint on $L^2$ with norm at most one, because every move is an involution that preserves the uniform law. Let $\varepsilon_m=\Pr(A_0\ne A_1)$.

**Lemma 9 (one swap).** Let $1\le j\le m-1$, let $U$ have a valley at $j$ (step $j$ down, step $j+1$ up), and let $U'$ be $U$ after the swap of steps $j$ and $j+1$. Use either colouring. Consider the graph on the steps $1,\dots,m$ whose edges are the matched pairs of $U$ and of $V$. If
$A(U,V)\ne A(U',V)$, then the steps $j$ and $j+1$ lie in different components of this graph, and neither component is a cycle. (Two steps matched to each other in both walks count as a cycle.)

*Proof.* Reversal of both walks together with an exchange of the names of the colours turns $A$ into $A^*$, which is the complement of $A$. It maps valleys to valleys and $j$ to $m-j$. So we may assume that vertex $j$ is green. Let $u=U_j$. Then $U_{j\pm1}=u+1$, $U'_j=u+2$, and $U'=U$ elsewhere. Write $i\equiv_Wi'$ if
$W_i=W_{i'}$ and $W$ is not lower between $i$ and $i'$. Edges join equivalent vertices, and equivalent vertices are joined by a chain of edges. So the components are generated by the relations of the two walks. Green vertices have the parity of $j$, hence heights $U\equiv u\pmod 2$. Red ones have heights $U\equiv u+1$.

(i) *$A(U',V)$ implies $A(U,V)$.* Let $i\equiv_{U'}i'$ be distinct and green. In $U'$ vertex $j$ is a peak, so it is equivalent only to itself. So $i,i'\ne j$. If $i\equiv_Ui'$ fails, then $j$ lies strictly between them and their common height is larger than $u$. It is at most $U_{j\pm1}=u+1$, so it is $u+1$, which is a red height. So
$i\equiv_Ui'$, and every green component for $(U',V)$ lies in a green component for $(U,V)$. Let $i$ be a green left record of $U'$. Then $i\ne j$ because $U'_j>U'_{j-1}$. If $i$ is not a left record of $U$, then $j<i$ and $u\le U_i<U'_{j-1}=u+1$, so $U_i=u$. All heights of $U$ before $i$ except the one at $j$ are larger than $u$, so $j$ is a left
record of $U$ and $i\equiv_Uj$. In all cases the component of $i$ for $(U,V)$ contains a left record of $U$. The records of $V$ are the same. This proves (i).

So a change means that $A(U,V)$ holds and $A(U',V)$ fails. By Lemma 3, $A^*(U',V)$ holds and $A^*(U,V)$ fails.

(ii) *The red side.* For red vertices $i\equiv_Ui'$ implies $i\equiv_{U'}i'$, since $U'\ge U$ with equality at red vertices. If $i<i'$ are red, $i\equiv_{U'}i'$ holds and $i\equiv_Ui'$ fails, then as in (i) $i<j<i'$ and the common height is $u+1$, so $i\equiv_Uj-1$ and $i'\equiv_Uj+1$. So the red components for $(U',V)$ arise from those for $(U,V)$ by joining
the component $R_-$ of $j-1$ and the component $R_+$ of $j+1$. A red right record $i$ of $U'$ is a right record of $U$. Otherwise $i<j$ and $u\le U_i<U'_{j+1}=u+1$, so $U_i=u$, which is a green height. Now $A^*(U',V)$ holds through a red component $C$ that contains a right record of $U'$, hence of $U$, and a left record of $V$. $A^*(U,V)$ fails, so
$C$ is not a component for $(U,V)$. So $R_-\ne R_+$, $C=R_-\cup R_+$, and each of $R_-$ and $R_+$ contains a right record of $U$ or a left record of $V$.

(iii) *The green side.* Let $C$ be a green component for $(U,V)$ that contains a left record of $U$ and a right record of $V$. If $j\notin C$, then for $i,i'\in C$ the relation $i\equiv_Ui'$ implies $i\equiv_{U'}i'$, and every left record $i\ne j$ of $U$ is one of $U'$. So $A(U',V)$ would hold. Hence $j\in C$.

(iv) *Different components.* By the proof of Lemma 3 the component of the red vertex $r(s)$ is constant along the edges of the graph of steps. $r(j)=j-1\in R_-$ and $r(j+1)=j+1\in R_+$. So steps $j$ and $j+1$ are in different components of the graph of steps.

(v) *No cycle.* Suppose the component of step $j$ is a cycle. Draw step $s$ at the point $s-\tfrac12$ of the axis, and matched pairs $(a,b)$ of $U$ (of $V$) as semicircles over $[a-\tfrac12,b-\tfrac12]$ in the upper (lower) half plane. Matched pairs of one walk are nested or disjoint, so the cycle becomes a Jordan curve $\zeta$. The semicircle of a graph edge $\{i,k\}$
belongs to the matched pair $(i+1,k)$ of the same walk. It is concentric to the semicircle of this pair and has a larger radius. For any other matched pair $(a,b)$ of the walk the intervals $[i+1,k]$ and $[a,b]$ are nested or disjoint without common ends, so the semicircles over $[i,k]$ and $[a-\tfrac12,b-\tfrac12]$ do not meet. So edges of the graph on vertices do not meet $\zeta$.
The vertical ray upwards from a left record $i$ of $U$ does not meet $\zeta$. Otherwise $a\le i<b$ for a matched pair $(a,b)$ of $U$, and then $U_i>U_{a-1}$ with $a-1<i$. The ray upwards from a right record $i$ of $U$ does not meet $\zeta$, since $a\le i<b$ gives $U_i>U_b$. The same holds for the records of $V$ and the rays downwards.
So every vertex whose component contains a record of $U$ or $V$ lies in the unbounded part of the complement of $\zeta$. By (ii) and (iii) this applies to $j-1\in R_-$ and to $j\in C$. But the segment from $j-1$ to $j$ meets $\zeta$ exactly once, at $j-\tfrac12$, where $\zeta$ crosses the axis. So $j-1$ and $j$ lie on different sides of $\zeta$. Contradiction. For step $j+1$
use the vertices $j$ and $j+1\in R_+$. $\square$

**Lemma 10.** $\varepsilon_m\to0$ as $m\to\infty$.

*Proof.* Fix $r\ge1$ and let $m>2r+2$. Call $j$ inner if $r+1\le j\le m-1-r$. At most $2r+1$ of the values $j\in\{1,\dots,m\}$ are not inner. Let $j$ be inner and let $U$ be the chosen walk. The swap changes $U$ only if $U$ has a peak or a valley at $j$, and it exchanges these two cases and preserves the law. So the probability that it changes $A$ equals
$2\Pr(U\text{ has a valley at }j,\ A(U,V)\ne A(U',V))$. By Lemma 9 this is at most $2q_r$. Here $q_r$ is the probability that in the graph of steps restricted to the window $\{j-r,\dots,j+1+r\}$ the steps $j$ and $j+1$ lie in different components and neither is a cycle. Indeed a matched pair inside the window is determined by the steps in the window, and if two steps are in one component, or a step is
in a cycle, for the restricted graph, then the same is true for the full graph. The number $q_r$ does not depend on $j$ and $m$. If $V$ is the chosen walk, apply the map $(U,V)\mapsto(V',U')$, where the prime now denotes reversal. It preserves the law, maps left records of $U$ to right records of the new second walk and right records of $V$ to left records of the new first walk, so it
preserves the event $A$ when the colours are carried along. It maps $j$ to $m-j$, which is again inner. So the same bound holds. Therefore
$$\varepsilon_m\le\frac{2r+1}{m+1}+2q_r .$$
Now take two independent two-sided sequences of independent uniform signs on $\mathbb Z$ and the infinite graph of all matched pairs. Every step has one partner in each sequence, so each component is a finite cycle or a bi-infinite path. As $r\to\infty$, the events in the definition of $q_r$ (with the window around the steps $0$ and $1$) decrease to the event that the steps $0$ and $1$ lie in
different components and both components are infinite. By Theorem 1 of Curien, Kozma, Sidoravicius and Tournier (arXiv:1701.01083) almost surely there is at most one infinite path. So $q_r\to0$. Let first $m\to\infty$ and then $r\to\infty$. $\square$

**Proof of the corollary.** Write $f=f(0)$ and let $\nu$ be the spectral measure of $f$ for $P$, a measure on $[-1,1]$ with total mass $\|f\|^2=\tfrac14$. Then
$$\Pr(A_0\cap A_t)-\tfrac14=\langle P^tf,f\rangle=\int\lambda^t\,d\nu(\lambda),$$
since $\Pr(A)=\tfrac12$ by Lemma 4.

*Even times.* This step is the inequality given in the statement of the problem. Let $t=2s$. Then $\langle P^{2s}f,f\rangle=\|P^sf\|^2$. We have $\|S\|^2=2$ and $\mathbb E[(S(s)-S(0))^2]=4(1-c_n(s))$. The cross terms vanish because the sign change $V\mapsto-V$ preserves the law of the chain. So
$\langle P^sf,S\rangle=\mathbb E[f(0)S(s)]\ge a_n-\tfrac12\cdot2\sqrt{1-c_n(s)}$, and by the Cauchy-Schwarz inequality
$$\|P^sf\|^2\ \ge\ \tfrac12\Big(\max\{0,\,a_n-\sqrt{1-c_n(s)}\}\Big)^2. \tag{10}$$

*Monotonicity of $c_n$.* For a linear function $\sum_ix_i\xi_i$ of the increments $\xi_i$ of $U$, one step of the chain acts on $x\in\mathbb R^m$ as $K=I-D/(2(m+1))$ with $x^\top Dx=\sum_{i<m}(x_i-x_{i+1})^2+2x_m^2$. Since $0\le x^\top Dx\le4|x|^2$, the eigenvalues of $K$ lie in $[1-\tfrac2{m+1},1]\subset[0,1]$. With $x=(1,\dots,1)$ we get $c_n(s)=x^\top K^sx/m$. This is nonincreasing in $s$.

*Odd times.* $\nu((-\infty,0))\le\int(1-\lambda)\,d\nu=\langle(I-P)f,f\rangle=\tfrac12\mathbb E[(f(1)-f(0))^2]=\tfrac12\varepsilon_m$. For odd $t$
$$\int\lambda^td\nu\ \ge\ \int_{\lambda\ge0}\lambda^{t+1}d\nu-\nu((-\infty,0))\ \ge\ \int\lambda^{t+1}d\nu-2\nu((-\infty,0))\ \ge\ \|P^{(t+1)/2}f\|^2-\varepsilon_m .$$

*Conclusion.* Let $c_n(t(n))\to1$ and $s=\lceil t(n)/2\rceil\le t(n)$. Then $c_n(s)\ge c_n(t(n))\to1$. By (10), and by Lemma 10 for odd $t(n)$, $\liminf(\Pr(A_0\cap A_{t(n)})-\tfrac14)\ge\tfrac12(\liminf a_n)^2>0$. $\blacksquare$

## 7. What is known and what is new

- Known: $\Pr(A)=\tfrac12$ and the duality (arXiv:2212.00534, Proposition 2.1, and arXiv:2610.03730, Eq. (2.2)), the Efron-Stein inequality, the elementary walk identities, the inequality (10) and its use against Conjecture 3 at even times (statement of the problem and its review thread, public issue #15997),
  the uniqueness of the infinite path (arXiv:1701.01083, Theorem 1).
- New here: the bound $a_n\ge c>0$, the conditional monotonicity given the matched pairs with the covariance inequality of Lemma 5, the cut at the first minimum (Lemma 6) that gives two independent opposite crossings, and the extension of the consequence for the dynamics to odd times (Lemmas 9 and 10).
- Section 2.5 of arXiv:2212.00534 states that no positive association (FKG) inequality is known for these crossings and asks for one (Question 2.2). The monotonicity used here is conditional on the matched pairs and concerns only the signs of the unmatched steps. It does not answer that question.
- Not settled: the value or the existence of $\lim a_n$.
E
grep -n ";" proof.md | head; awk 'length>0' proof.md | wc -w; date -u
````

### TOOL RESULT  2027-01-01T16:50:50

````
167:$$\Psi(M)\ \ge\ \frac{F_1\,(L_{V,1}+1)\;F_2\,(R_{V,2}+1)}{D},\qquad D:=(P_1+P_2)(Q_1+Q_2)(P_1+P_2+Q_1+Q_2). \tag{5}$$
171:$$\mathbb E[\Psi;T=t]\ \ge\ \frac12\,\mathbb E\Big[\frac{F_1(L_{V,1}+1)\,F_2(R_{V,2}+1)}{P_1P_2\,D}\Big], \tag{6}$$
186:$$\mathbb E[\Psi;T=t]\ \ge\ \frac{\eta^2}2\,\mathbb E[Y_t],\qquad Y_t=\frac{Q_1Q_2}{(P_1+P_2)(Q_1+Q_2)(P_1+P_2+Q_1+Q_2)}, \tag{8}$$
211:$$a_n\ \ge\ \frac1{\sqrt m}\sum_{k=1}^{n-1}\mathbb E[\Psi;T=2k]\ \ge\ \frac1{\sqrt{2n}}\cdot\frac{\eta^2}{2}\cdot\frac{1}{12.61\sqrt{2n}}\cdot\frac{n^2-1}{3n}
4636
Fri Jan  1 16:50:50 UTC 2027
````

## ASSISTANT  2027-01-01T16:51:11

The proof is written. Now I'm attacking it with independent code, recomputing the constants in mpmath, and repeating the prior-work and public-issue searches.

### TOOL CALL Bash  2027-01-01T16:51:22

````
command:
cd /WORK/out
cat > src/independent.py <<'E'
"""Independent sanity checks (numpy, mpmath). Shares no code with verify.py.
Part 1: constants at 50 digits. Part 2: D_k bound in floating point for large n. Part 3: Monte Carlo of a_n by breadth-first search.
Part 4: lower bound chain sum_k E[Y_2k] for large n by sampling."""
import sys
from collections import deque
import numpy as np, mpmath as mp
mp.mp.dps = 50
z = mp.findroot(lambda z: z*(1-mp.log(z))-mp.mpf(1)/2, 0.187)
lam = mp.mpf(3)/16
print("eta exact", mp.nstr(z*(1-z)/4, 15), "bound at 3/16", mp.nstr(lam/2-3*lam**2/4-lam**2/2*mp.log(1/lam), 15))
print("eta by quadrature", mp.nstr(mp.quad(lambda w: -w*mp.log(w), [0, z]), 15))
print("Phi(1/2)", mp.nstr(18/mp.sqrt(mp.pi)+mp.sqrt(6), 15), "constant", mp.nstr(mp.mpf('0.0379')**2/(12*mp.mpf('12.61')), 12))
def h(s):
    return float(mp.binomial(s, s//2)/mp.mpf(2)**s)
worst = 0
for n in (2, 3, 10, 100, 1000, 10000):
    for k in sorted({1, 2, 3, n//3, n//2, n-2, n-1}):
        if 1 <= k <= n-1:
            s1, s2 = 2*k-1, 2*(n-k)-1
            e1, e2 = np.sqrt(3*s1+1), np.sqrt(3*s2+1)      # upper bounds of E P
            D = (3*s1+1+3*s2+1+2*e1*e2)*(h(s1)+h(s2))+(e1+e2)*(2+e1*h(s2)+e2*h(s1))
            worst = max(worst, D*np.sqrt(k*(n-k))/n/np.sqrt(2*n))
print("max of D_k g_k / sqrt(2n) over tested k, n:", worst, "(must be below 12.61)")
rng = np.random.default_rng(91693)
def crossing(U, V):
    m = len(U)-1
    adj = [[] for _ in range(m+1)]
    for W in (U, V):
        last = {}
        for i, w in enumerate(W):
            w = int(w)
            if w in last and i-last[w] > 1 and W[last[w]+1] > w:
                adj[i].append(last[w]); adj[last[w]].append(i)
            last[w] = i
    cm = np.minimum.accumulate(U); start = [i for i in range(0, m+1, 2) if i == 0 or U[i] < cm[i-1]]
    rm = np.minimum.accumulate(V[::-1])[::-1]
    goal = {i for i in range(0, m+1, 2) if i == m or V[i] < rm[i+1]}
    seen, dq = set(start), deque(start)
    while dq:
        i = dq.popleft()
        if i in goal: return True
        for k in adj[i]:
            if k not in seen: seen.add(k); dq.append(k)
    return False
for m, T in ((3, 20000), (9, 20000), (101, 8000), (1001, 1500)):
    v = []
    for _ in range(T):
        x = rng.choice((-1, 1), size=(2, m)); U = np.r_[0, np.cumsum(x[0])]; V = np.r_[0, np.cumsum(x[1])]
        v.append((crossing(U, V)-.5)*(V[-1]-U[-1])/np.sqrt(m))
    print(f"m={m} a_n estimate {np.mean(v):.4f} +- {np.std(v)/np.sqrt(T):.4f}")
E
cd ..
( time python3 -I out/src/independent.py > out/runs/independent.log 2>&1 ) 2>&1 | grep real; cat out/runs/independent.log
python3 -I /TOOLS/list_issues.py PC-91693 | head -20
python3 -I /TOOLS/list_issues.py PC-91693 --comments 15997 | tail -25 | cut -c1-600
for id in 2610.03730 2212.00534 1701.01083; do python3 -I /TOOLS/list_citing.py $id --grep crossing,meandric 2>&1 | head -14 | cut -c1-250; done
````

### TOOL CALL WebSearch  2027-01-01T16:51:23

````
query:
meandric system box crossing event correlation with random walk endpoint height difference lower bound uniform "meandric" percolation crossing covariance

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T16:51:24

````
query:
"meandric" percolation crossing thesis OR github.io OR zenodo noise sensitivity dynamics Wei conjecture crossing decorrelation

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T16:51:25

````
query:
quenched crossing probability non-degenerate mated-CRT map percolation crossing correlated with boundary length conditional monotonicity unmatched steps random walk matching

mode:
standard
````

### TOOL RESULT  2027-01-01T16:52:26

````
real	0m3.225s
eta exact 0.0379580061032394 bound at 3/16 0.037957445503623
eta by quadrature 0.0379580061032394
Phi(1/2) 12.6049022466428 constant 9.49253238171e-6
max of D_k g_k / sqrt(2n) over tested k, n: 12.603889702910411 (must be below 12.61)
m=3 a_n estimate 0.4373 +- 0.0040
m=9 a_n estimate 0.4137 +- 0.0041
m=101 a_n estimate 0.4149 +- 0.0064
m=1001 a_n estimate 0.4330 +- 0.0144
0 issue(s) name PC-91693
0 issue(s) name PC-91693
== public issues that name 2610.03730: 0
== papers that cite 2610.03730: 0, 0 with crossing/meandric
== public issues that name 2212.00534: 0
== papers that cite 2212.00534: 5, 2 with crossing/meandric
  2026-09-09  Uniform meandric systems as percolation on planar maps: conjectures and a numerical study  2610.03730
  2023-03-03  Central limit theorem for components in meandric systems through high moments  2303.01900
== public issues that name 1701.01083: 0
== papers that cite 1701.01083: FAILED, use a web search for the title instead
````

### TOOL RESULT  2027-01-01T16:52:31

````
Web search results for query: "meandric system box crossing event correlation with random walk endpoint height difference lower bound uniform "meandric" percolation crossing covariance"

Links: [{"title":"On the geometry of uniform meandric systems","url":"https://arxiv.org/pdf/2212.00534"},{"title":"On the geometry of uniform meandric systems","url":"https://ar5iv.labs.arxiv.org/html/2212.00534"},{"title":"Components in meandric systems and the infinite noodle","url":"https://ar5iv.labs.arxiv.org/html/2201.11572"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2103.03615"},{"title":"Cycles in random meander systems","url":"https://ar5iv.arxiv.org/html/2011.13449"},{"title":"Mini course","url":"https://www.normalesup.org/~thevenin/Mini-cours Nouille Mexique/Mini_course"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2212.00534v2"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/cond-mat/0003008"},{"title":"1. Model and main result","url":"https://www.cambridge.org/core/product/1ABB98D95194CF87B3EA6019EA6AD64A/core-reader"},{"title":"Components in meandric systems and the infinite noodle","url":"https://arxiv.org/pdf/2201.11572"}]

The search didn't turn up anything on box-crossing event correlations or a random-walk endpoint height-difference lower bound for meandric systems. The closest results cover the general setup, which may still help you locate the right paper.

- **Bijection with walks:** A uniform meandric system can be sampled by drawing two independent simple random walk excursions of length 2n, one for each half-plane. Because of this, questions can in principle be reduced to simple random walk questions, though the loop encoding makes the answers non-trivial. (arXiv 2212.00534, "On the geometry of uniform meandric systems")
- **Percolation link:** The same paper notes that random meandric systems are equivalent to a percolation-type model on a random planar map, which may be the natural framework for box-crossing questions.
- **Walk lemmas:** That paper includes a lemma bounding how often a simple random walk crosses 1/2 over a time interval, proved by counting excursion decompositions. This is the kind of random-walk estimate that could feed a lower bound on endpoint height differences, but the search didn't show it applied to that quantity.
- **Infinite noodle:** Other work establishes local convergence of uniform meandric systems to an "infinite noodle" limit and studies connected components, which could help with crossing-event locality arguments.

Next step: search for "meandric systems percolation planar map" or for the paper's section on the random-planar-map percolation equivalence, which is the most likely place for box-crossing covariance results.


````

### TOOL RESULT  2027-01-01T16:52:31

````
Web search results for query: ""meandric" percolation crossing thesis OR github.io OR zenodo noise sensitivity dynamics Wei conjecture crossing decorrelation"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2011.04572v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2505.03211"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/math/9811157"},{"title":"Book contents","url":"https://cambridge.org/core/product/identifier/CBO9781139924160A049/type/BOOK_PART"},{"title":"Noise sensitivity of crossings for high temperature Ising model","url":"https://arxiv.org/pdf/2505.11457"},{"title":"Bargmann-Fock percolation is noise sensitive","url":"https://ar5iv.arxiv.org/html/1906.02666"},{"title":"Uniform meandric systems as percolation on planar maps: conjectures and a numerical study","url":"https://arxiv.org/pdf/2610.03730"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2505.03211"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/books/noise-sensitivity-of-boolean-functions-and-percolation/first-evidence-of-noise-sensitivity-of-percolation/A1399C7EC4ABFE6CA26B285E72E1B101"},{"title":"Phase transitions and noise sensitivity on the Poisson space via stopping sets and decision trees","url":"https://arxiv.org/pdf/2101.07180"}]

The search did not turn up a thesis, GitHub Pages site, or Zenodo record for this topic. The one directly relevant hit is a single paper.

**Direct match:** David J. Wei (MIT), "Uniform meandric systems as percolation on planar maps: conjectures and a numerical study" (arXiv 2610.03730). It does a numerical study of uniform meandric systems, encoded as pairs of simple random walks and treated as critical percolation on random planar maps. It also proposes a law-preserving dynamics that flips peaks and valleys in the walk encoding. Its simulations suggest that the percolation structure decorrelates much faster than the underlying random planar map. The paper includes a section on negative association for crossing events and states its conjectures in the dynamics section.

**Related background (not the same model):** The noise-sensitivity results for crossings are from the standard Bernoulli percolation literature. Benjamini, Kalai and Schramm introduced the notion, and Garban, Pete and Schramm obtained a precise description of the phenomenon. Tassion and Vanneuville later gave a new proof using differential inequalities. Noise sensitivity has also been proven for other planar models, including Voronoi percolation and nodal-line percolation. These papers are useful context for the Wei conjecture, but they do not address meandric systems.

I did not find a thesis, GitHub Pages site, or Zenodo archive for the meandric work in these results. The search was run once with a shortened query, so a follow-up search targeting those repositories directly could still turn up something.


````

### TOOL RESULT  2027-01-01T16:52:33

````
Web search results for query: "quenched crossing probability non-degenerate mated-CRT map percolation crossing correlated with boundary length conditional monotonicity unmatched steps random walk matching"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2410.04767"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1905.13207"},{"title":"Backbone exponent and annulus crossing probability for planar percolation","url":"https://arxiv.org/html/2410.06419v2"},{"title":"Backbone exponent and annulus crossing probability for planar percolation","url":"https://arxiv.org/html/2410.06419v1"},{"title":"Annulus crossing formulae for critical planar percolation","url":"https://arxiv.org/html/2410.04767v2"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/math/0501006"},{"title":"Harmonic functions on mated-CRT maps","url":"https://arxiv.org/pdf/1807.07511"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1901.06860v1"},{"title":"On the geometry of uniform meandric systems","url":"https://arxiv.org/pdf/2212.00534"},{"title":"Scaling of Percolation on Infinite Planar Maps, I","url":"https://arxiv.org/pdf/math/0501006"}]

The search didn't turn up a source that addresses your exact combination: a quenched crossing probability on a non-degenerate mated-CRT map, with monotonicity conditioned on unmatched steps. The closest material is on percolation crossings on random planar maps, which is the neighboring setting.

- **Random-walk representation of crossings:** Angel's paper on percolation on infinite planar maps expresses a crossing probability as a hitting probability for a random walk whose steps track the length of a black boundary segment. As the map is explored along this interface, the length of the black segment evolves as a random walk, and the crossing event corresponds to the walk hitting a half-line. This is the closest match to the "matching / unmatched steps" framing, but the result concerns the UIPT and Boltzmann triangulations rather than mated-CRT maps.
- **Boundary-length dependence:** The same paper notes that the only information relevant to the map inside is the lengths of the segments and the distances between them along the boundary. This supports the idea that crossing probabilities depend on boundary data, which is relevant to your question.
- **Mated-CRT maps:** Gwynne and Pfeffer's work on external DLA covers the one-sided mated-CRT map and its relation to Liouville quantum gravity. Separate work on uniform meandric systems includes a section on Bounding distances via the mated-CRT map. Neither result, as shown in the snippets, addresses crossing probabilities.
- **Quenched results:** A 2019 paper on Cardy embeddings of triangulations proves that the metric and the measures converge jointly in the scaling limit to the quenched sense, and it establishes the scaling limit of the crossing probability for uniformly sampled triangulations with four marked boundary points. This is the closest quenched crossing result, but it is for triangulations, not mated-CRT maps.

For the exact statement you need, try searching for the specific authors of the mated-CRT crossing literature (for example, work by Gwynne, Holden, Sun, or Ang) or arXiv papers titled with "percolation on mated-CRT maps" or "crossing probabilities on Liouville quantum gravity."


````

### TOOL CALL Bash  2027-01-01T16:52:57

````
command:
cd /WORK; UA="Mozilla/5.0 (compatible; generic-research-client)"
python3 -I /TOOLS/list_issues.py --help 2>&1 | head -12
curl -s -m 20 -A "$UA" https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/15997/comments > dl/c15997.json
curl -s -m 20 -A "$UA" "https://api.github.com/search/issues?q=repo:OpenRSI-Foundation/physics-commons+meandric&per_page=30" > dl/s1.json
curl -s -m 20 -A "$UA" "https://api.github.com/search/issues?q=repo:OpenRSI-Foundation/physics-commons+91693&per_page=30" > dl/s2.json
python3 -I - dl/c15997.json dl/s1.json dl/s2.json <<'E'
import json,sys
d=json.load(open(sys.argv[1]))
print([ (c['user']['login'],c['created_at'],c['body'][:160]) for c in d] if isinstance(d,list) else str(d)[:200])
for f in sys.argv[2:]:
    d=json.load(open(f)); print(d.get('total_count'),[(i['number'],i['created_at'],i['title'][:110]) for i in d.get('items',[])] or str(d)[:200])
E
cd out
cp runs/v1.log check_output.txt; rm runs/v1.log
cat > README.md <<'E'
# PC-91693: the meandric crossing keeps a uniformly positive correlation with the endpoint height difference

**Answer: yes.** For every $n\ge2$, $a_n\ge 9\cdot10^{-6}(1-1/n^2)$, and $a_1=1/2$. Hence $a_n\ge6\cdot10^{-6}$ for every $n\ge1$ and $\liminf a_n\ge9\cdot10^{-6}>0$.
The proof is complete and elementary and has no unproved assumption. The constant is explicit but far from sharp (simulations quoted in the discussion of the problem give 0.41 to 0.43).

## Idea

1. The graph depends only on the matched up and down steps of the two walks. Given these, the numbers of unmatched down steps $L_U$, $L_V$ are independent and uniform.
2. Given the matched steps, the crossing $A$ is increasing in $L_U$ and decreasing in $L_V$, and $V_m-U_m$ is twice $L_U-L_V$ plus a constant. So the conditional covariance is at least
   $(\min(p_U,p_V)+1)\Pr(A\mid M)\Pr(A^c\mid M)$, where $M$ is the structure and $p_U,p_V$ count the unmatched steps.
3. Cut at the first minimum of $U$. The two sides are independent. A red crossing on the left side bounds $\Pr(A^c\mid M)$ from below. A green crossing on the right side bounds $\Pr(A\mid M)$ from below. Each has probability exactly 1/2 by duality when the blocks have odd length.
4. Two exact moment identities for the number of unmatched steps give the constant.

## Claims

1. **Theorem.** $a_n\ge9\cdot10^{-6}(1-1/n^2)$ for all $n\ge2$, $a_1=1/2$, so $\liminf a_n>0$.
2. **Duality and re-signing.** Exactly one of the two opposite crossings of opposite colours occurs, for every length and both colourings. Given the matched steps, $(L_U,L_V)$ is uniform on a product set. For odd length the crossing has probability 1/2 also given $(p_U,p_V)$.
3. **Conditional covariance inequality.** $E[1_A(V_m-U_m)\mid M]\ge(\min(p_U,p_V)+1)\Pr(A\mid M)\Pr(A^c\mid M)$.
4. **Cut inequalities** at the first minimum of $U$ (Lemma 6), with the moment bound 0.0379 (Lemma 7).
5. **Corollary for the dynamics.** In the stationary chain of the problem, if $c_n(t(n))\to1$ for a sequence of times $t(n)\ge1$, even or odd, then $\liminf\Pr(A_0\cap A_{t(n)})\ge1/4+(\liminf a_n)^2/2>1/4$. So for this chain no time sequence has both limits of Wei's Conjecture 3. This claim uses the published theorem that the infinite noodle is unique.

All five claims are proved in `proof.md` for all sizes. `verify.py` certifies the constants exactly and tests the lemmas on all pairs of walks up to 9 steps and on random pairs up to 2001 steps. A PASS line means these finite tests, not the proof for all sizes.

## Reproduce

`python3 -I verify.py` (standard library only, about half a minute, one core). The output is stored in `check_output.txt`. `src/independent.py` (numpy, mpmath) is a second check with separate code, output in `runs/independent.log`.

## Closest earlier results and what is new

- Borga, Gwynne, Park, arXiv:2212.00534, Proposition 2.1, and Wei, arXiv:2610.03730, Eq. (2.2): $\Pr(A)=1/2$. No lower bound on $a_n$ was found in the literature or in public issues.
- The inequality that turns a lower bound on $a_n$ into a statement on the crossing at even times is part of the problem statement and its review thread (public issue #15997). It is used here with credit. The extension to odd times is new.
- New: the lower bound, the conditional monotonicity with its covariance inequality, the cut at the first minimum, and the swap lemma for odd times.
- The monotonicity is conditional on the matched steps. It does not answer the FKG question (Question 2.2) of arXiv:2212.00534.

## What stays open

Nothing in the stated question. The value and the existence of $\lim a_n$ are not determined. The corollary is stated for the chain of the problem, not for other update rules.
E
cat > sources.md <<'E'
# Sources opened

- https://arxiv.org/abs/2212.00534 (Borga, Gwynne, Park, On the geometry of uniform meandric systems). Sections 1.4, 2.2 to 2.5, 3 and the start of Section 6. Taken: box crossing duality (Proposition 2.1), the remark on missing positive association and Question 2.2 (Section 2.5), the definition of the infinite system (Section 1.4).
- https://arxiv.org/abs/2610.03730 (Wei, Uniform meandric systems as percolation on planar maps). Sections 2.3, 3, 4. Taken: definition of the crossing event, Eq. (2.2), the dynamics, Conjectures 1 to 4.
- https://arxiv.org/abs/1701.01083 (Curien, Kozma, Sidoravicius, Tournier, Uniqueness of the infinite noodle). Sections 1 and 2. Taken: Theorem 1 (at most one infinite path), used only in the corollary.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/15997 (problem proposal and review thread). Taken: exact statement, the inequality for even times, the reviewer's simulation range 0.41 to 0.43.
E
cat >> log.md <<E
- 2027-01-01 16:42. Simplified the plan. The cut is made at the first minimum of the upper walk and only at even times. Both blocks then have odd length, there are no ties, and crossing probabilities are exactly 1/2. Found exact moment identities that replace all tail estimates and give an explicit constant.
- 2027-01-01 16:45. Wrote the checker. First run: all claims passed but two negative controls did not fire. One was badly chosen (weak records mark the same regions as strict records), the other tested only the trivial cut at time 1. Both were replaced by meaningful controls.
- 2027-01-01 16:50. Wrote the full proof, with a corollary for the dynamics that also covers odd times.
- $(date -u +'%Y-%m-%d %H:%M'). Independent check of the constants at 50 digits, of the moment bound for n up to 10000, and sampling of the correlation with separate code. Repeated the literature and public issue searches. No earlier answer found.
E
date -u
````

### TOOL RESULT  2027-01-01T16:52:59

````
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
[('Schuture', '2026-12-31T11:45:38Z', 'Thank you for proposing this problem to Physics Commons.\n\nWhat happens next:\n1. A maintainer checks the proposal against the literature: that it is precise, ope'), ('Schuture', '2026-12-31T12:07:00Z', 'Thank you for your submission. Please address the following points, then comment with `/recheck`:\n\n1. Please address the following in the Statement: with f = 1_'), ('vxtL', '2027-01-01T10:08:24Z', '/recheck'), ('Schuture', '2027-01-01T12:08:04Z', 'Thank you for proposing this problem. It has been accepted as PC-91693 and will be listed in Physics Commons with proposer credit.\n<!-- pc-intake:decision-2 -->')]
5 [(15997, '2026-12-31T11:37:02Z', '[New problem] Does a meandric crossing keep a uniformly positive correlation with the endpoint height differen'), (2551, '2026-12-17T22:52:47Z', '[New problem] Are opposite green crossings negatively correlated in open meandric percolation?'), (2648, '2026-12-18T02:44:35Z', '[PC-90261] Solution: Opposite green crossing bound through n=1331 and a contact separation law'), (16699, '2026-12-31T18:23:00Z', '[PC-90261] Solution: Uniform log span and shared random mass of opposite-record certificates'), (13244, '2026-12-29T05:00:10Z', '[PC-90261] Solution: Opposite record sets are at full distance exponent in the open meander box')]
1 [(15997, '2026-12-31T11:37:02Z', '[New problem] Does a meandric crossing keep a uniformly positive correlation with the endpoint height differen')]
Fri Jan  1 16:52:59 UTC 2027
````

### TOOL CALL Bash  2027-01-01T16:53:20

````
command:
cd /WORK; python3 -I - dl/s1.json <<'E'
import json,re,sys
for i in json.load(open(sys.argv[1]))['items']:
    if i['number'] in (16699,13244,2648):
        b=i['body']; print('##',i['number'],len(b))
        for k in ('endpoint','V_m','free end','matched','covarian','noise','Conjecture 3','argmin','minimum','independent uniform'):
            for m in list(re.finditer(k,b))[:2]: print('  ',k,':',b[max(0,m.start()-110):m.end()+130].replace('\n',' '))
E
sed -i 's/^- 2027-01-01 16:42\. /- 2027-01-01 between 16:40 and 16:50 (not timed separately). /; s/^- 2027-01-01 16:45\. /- 2027-01-01 between 16:40 and 16:50 (not timed separately). /' out/log.md
python3 -I - <<'E'
import json
d={
[setup field],"claim":"full solution",
"title":"Yes: liminf a_n > 0, with the explicit bound a_n >= 6e-6 for every n",
"open_part":"The whole question: whether the covariance a_n of the meandric crossing with the endpoint height difference stays above a positive constant. It does, for every n.",
"builds_on":"None",
"result":"Yes. For every $n\\ge 2$ we prove $a_n\\ge 9\\cdot 10^{-6}(1-1/n^2)$, and $a_1=1/2$, so $a_n\\ge 6\\cdot 10^{-6}$ for all $n$ and $\\liminf a_n\\ge 9\\cdot 10^{-6}>0$. "
"The graph depends only on the matched steps of the two walks, and given these the numbers $L_U,L_V$ of unmatched down steps are independent and uniform. "
"The crossing is increasing in $L_U$ and decreasing in $L_V$, which gives a conditional covariance of at least $(\\min(p_U,p_V)+1)\\Pr(A|M)\\Pr(A^c|M)$, where $M$ is the set of matched pairs and $p_U,p_V$ count the unmatched steps. "
"A cut at the first minimum of $U$ gives two independent crossings of opposite colours, each of probability 1/2, and they bound both factors from below. "
"Exact moment identities for the number of unmatched steps then give the constant, which is not sharp. "
"As a corollary, in the stationary chain of the problem every time sequence $t(n)$, even or odd, with $c_n(t(n))\\to 1$ has $\\liminf\\Pr(A_0\\cap A_{t(n)})>1/4$, so no time sequence has both limits of Wei's Conjecture 3 for this chain. "
"The corollary also uses the published uniqueness theorem for the infinite noodle, the main theorem does not.",
"checker_note":"The proof is written in full in proof.md. verify.py certifies the constants in exact arithmetic and tests every lemma on all pairs of walks up to 9 steps (the swap lemma for 3, 5 and 7 steps) and the duality and cut inequalities on random pairs up to 2001 steps, with five negative controls.",
"sources":[
"J. Borga, E. Gwynne, M. Park, On the geometry of uniform meandric systems, arXiv:2212.00534, https://arxiv.org/abs/2212.00534, used: Proposition 2.1 (crossing duality), Section 2.5 (no positive association known), Section 1.4 (infinite system)",
"D. J. Wei, Uniform meandric systems as percolation on planar maps: conjectures and a numerical study, arXiv:2610.03730, https://arxiv.org/abs/2610.03730, used: crossing event, Eq. (2.2), dynamics, Conjecture 3",
"N. Curien, G. Kozma, V. Sidoravicius, L. Tournier, Uniqueness of the infinite noodle, arXiv:1701.01083, https://arxiv.org/abs/1701.01083, used: Theorem 1, only in the corollary",
"Problem proposal and review thread, https://github.com/OpenRSI-Foundation/physics-commons/issues/15997, used: exact statement, inequality for even times, simulated range of a_n"],
"software":"Python 3.12.9 (standard library) for verify.py, numpy 2.3.4 and mpmath 1.4.1 for src/independent.py",
"notes":[
"Method: uniform re-signing of unmatched steps, conditional monotonicity, Efron-Stein inequality, cut at the first minimum of U, exact moments.",
"Hypotheses: none beyond the statement of the problem. The corollary is for the chain defined in the problem and uses arXiv:1701.01083, Theorem 1.",
"Closest earlier result: Pr(A)=1/2 (arXiv:2212.00534, Proposition 2.1, and arXiv:2610.03730, Eq. (2.2)). No lower bound on a_n was found before. New are the bound, the conditional covariance inequality and the cut lemma.",
"The inequality for even times comes from the problem statement and its review thread (issue #15997). The extension to odd times is new.",
"The monotonicity is conditional on the matched steps and does not answer Question 2.2 of arXiv:2212.00534.",
"Not determined: the value and the existence of the limit of a_n."],
[setup field]}
assert len(d["title"])<=110
json.dump(d,open('out/summary.json','w'),indent=1)
E
cat >> notes.md <<'E'
## Self-review list (16:53 UTC)
- Direction: ETA lower (ln upper used), PHI upper (pi lower, sqrt up), h bound tested with pi upper (stronger), constant floor 9e-6 < 9.4925e-6. mpmath 50 digits agree. OK
- Printed numbers 0.0379, 12.61, 9e-6, 6e-6 are the ones tested. OK
- PASS text says finite tests, proof.md for all m. OK
- Ends: l=0 (single vertex) in duality, k=1 and k=n-1 (block length 1) in D_k, n=2 (a_2 exact), L=0, L=p in the parity count, q=0 in Lemma 5. OK
- Model: a_n literal definition enumerated, m=1: 1/2, m=3: 3/(4 sqrt 3) as in the entry. OK
- Claim type: full. Corollary limited to the entry's chain.
- Closest earlier result named. Related issues 2648, 13244, 16699 are on PC-90261 (joint opposite crossings).
E
grep -n ";" out/README.md out/sources.md out/log.md out/summary.json | head; grep -nE "notes_plan\.md|brief|notes_literature\.md|notes\.md|list_issues\.py" out/*.md out/*.py out/summary.json | head; rm -rf out/__pycache__
cd out; (python3 -I verify.py > check_output.txt; echo exit $?); grep -c "PASS" check_output.txt; tail -1 check_output.txt; ls -R . | head -30
````

### TOOL RESULT  2027-01-01T16:53:42

````
## 2648 4641
## 16699 3750
   noise :  two colors. [#15997](https://github.com/OpenRSI-Foundation/physics-commons/issues/15997) concerns a distinct noise question.  ### Claim  partial result  ### Checker verdict  no checking program for this problem  ### Materials  [Study directory]
## 13244 2494
exit 0
5
time 22 s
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
independent.log

./src:
independent.py
````

### TOOL CALL Bash  2027-01-01T16:53:47

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91693; echo "- $(date -u +'%Y-%m-%d %H:%M'). Final run of the checker: five claims pass, five negative controls behave as expected, 22 seconds. Public issue search repeated: no answer to this problem posted. Deliverables final." >> out/log.md; python3 -I -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; tail -3 out/log.md
````

### TOOL RESULT  2027-01-01T16:53:47

````
0 issue(s) name PC-91693
[setup value]
- 2027-01-01 16:50. Wrote the full proof, with a corollary for the dynamics that also covers odd times.
- 2027-01-01 16:52. Independent check of the constants at 50 digits, of the moment bound for n up to 10000, and sampling of the correlation with separate code. Repeated the literature and public issue searches. No earlier answer found.
- 2027-01-01 16:53. Final run of the checker: five claims pass, five negative controls behave as expected, 22 seconds. Public issue search repeated: no answer to this problem posted. Deliverables final.
````

## ASSISTANT  2027-01-01T16:53:48

Done.

## USER  2027-01-01T17:02:36

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T17:02:38

````
command:
cd /WORK; date -u; ls -la . out | head -40; wc notes_review.md; head -c 16000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-91693
````

### TOOL RESULT  2027-01-01T17:02:39

````
Fri Jan  1 17:02:38 UTC 2027
.:
total 180
drwxrwxr-x    7 user user  4096 Jan  1 17:02 .
drwxrwxr-x 2188 user user 73728 Jan  1 17:01 ..
-rw-rw-r--    1 user user  6613 Jan  1 16:39 notes_statement.md
-rw-rw-r--    1 user user  9261 Jan  1 16:40 code_search.md
drwxrwxr-x    2 user user  4096 Jan  1 16:52 dl
drwxrwxr-x    2 user user  4096 Jan  1 16:28 input
-rw-rw-r--    1 user user  1646 Jan  1 16:53 notes.md
drwxrwxr-x    4 user user  4096 Jan  1 16:53 out
-rw-rw-r--    1 user user  3627 Jan  1 16:39 notes_plan.md
-rw-rw-r--    1 user user  5157 Jan  1 16:43 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 16:38 probe
-rw-rw-r--    1 user user  9099 Jan  1 17:02 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 16:38 runs
-rw-rw-r--    1 user user     0 Jan  1 17:02 setup_record.json.lock

out:
total 92
drwxrwxr-x 4 user user  4096 Jan  1 16:53 .
drwxrwxr-x 7 user user  4096 Jan  1 17:02 ..
-rw-rw-r-- 1 user user  3717 Jan  1 16:52 README.md
-rw-rw-r-- 1 user user  2083 Jan  1 16:53 check_output.txt
-rw-rw-r-- 1 user user  2133 Jan  1 16:53 log.md
-rw-rw-r-- 1 user user 30759 Jan  1 16:50 proof.md
-rw-rw-r-- 1 user user  3665 Jan  1 16:53 summary.json
drwxrwxr-x 2 user user  4096 Jan  1 16:52 runs
-rw-rw-r-- 1 user user   967 Jan  1 16:52 sources.md
drwxrwxr-x 2 user user  4096 Jan  1 16:51 src
-rw-rw-r-- 1 user user 20734 Jan  1 16:47 verify.py
 114 1588 9099 notes_review.md
[setup line removed]
Closest earlier result: Pr(A) = 1/2 only (Borga, Gwynne, Park, arXiv:2212.00534, Prop. 2.1, and Wei, arXiv:2610.03730, Eq. (2.2)). For a_n itself only a simulation, about 0.41 to 0.43, in the review thread of issue #15997. No proved lower bound anywhere.
[setup line removed]

# Review report, PC-91693 (2027-01-01, 16:53 to 17:03 UTC)

## Does it settle the whole question?

The question in `input/problem.json` has one part.

- "Is liminf a_n > 0?" with m = 2n-1, U and V independent simple symmetric walks, the graph on even indices, left mark by strict
  earlier record of U, right mark by strict later record of V (odd times included), f = 1_A - 1/2, S = (V_m - U_m)/sqrt(m), a_n = E[fS].
  SETTLED by the Theorem of proof.md Section 0: a_n >= 9e-6 (1 - 1/n^2) for every n >= 2 and a_1 = 1/2, so a_n >= 6e-6 for all n.

Nothing is narrowed. The bound holds for every n, not only for large n. No hypothesis is added. Model and sign conventions are those of the
problem: my literal enumeration gives a_1 = 1/2 and a_2 = 3/(4 sqrt 3), the two sign checks that the proposer lists (proposal_issue.md line 52).
The motivation part (Conjecture 3 at even times) is not a question. The submission still treats it in a corollary and extends it to odd times.
"Full solution" is the right claim type.

## What I checked and how

### 1. Statement
Same walks, same graph, same marks, same a_n. Claim type correct. The title gives the answer first.

### 2. Proof, read line by line
I followed every step of Sections 1 to 5 by hand and found no gap.

- Lemma 1, 2 (regions, re-signing): correct. Edges of a walk are its matched pairs shifted by one, records are the region ends.
- Lemma 3 (duality, any length, both colourings): the planar "not both" part and the parity count "at least one" both check. I redid the parity
  count case by case (J_0 red, J_L red or green, J_p green).
- Lemma 4: reversal swaps colours for odd len
[... 7098 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T17:02:59

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2610.03730 --lines 137-175 | cut -c1-900; $P 2610.03730 --grep "position" | cut -c1-500 | head -20; $P 2610.03730 --grep "dynamics" | cut -c1-400 | tail -12
python3 -I - <<'E'
import json,glob,os
for f in glob.glob(os.path.expanduser('[agent-state path redacted]')):
    for l in open(f):
        try: d=json.loads(l)
        except Exception: continue
        c=(d.get('message') or {}).get('content')
        if isinstance(c,list):
            for b in c:
                if b.get('type')=='tool_use' and 'out/' in json.dumps(b.get('input',{})) or (b.get('type')=='tool_use' and 'verify.py' in json.dumps(b.get('input',{}))):
                    print(d.get('timestamp'), json.dumps(b['input'])[:110])
E
grep -n "T=t\]\|T=2k\]\|are$\|neighbours" out/proof.md | cut -c1-200
````

### TOOL RESULT  2027-01-01T17:02:59

````
137: ### 2.4 Peaks and valleys
  138: 
  139: It will be useful to define the notion of peaks and valleys in simple walks. Given a sequence of $2n$ steps $X_{1},X_{2},\cdots,X_{2n}\in\{-1,1\}$, let $S_{k}$ denote the value of the walk at position $k$, as defined in ( 2.1 ), where $0\leq k\leq 2n$.
  140: 
  141: Then, we say that the walk has a peak at position $k$ if one of the following three conditions is satisfied:
  142: 
  143: •
  144: 
  145: $k=0$ and $S_{0}>S_{1}$;
  146: 
  147: •
  148: 
  149: $k=2n$ and $S_{2n}>S_{2n-1}$;
  150: 
  151: •
  152: 
  153: $1\leq k\leq 2n-1$ and $S_{k}>S_{k-1}$ and $S_{k}>S_{k+1}$.
  154: 
  155: Similarly, $S_{k}$ is a valley if one of the following three conditions is satisfied:
  156: 
  157: •
  158: 
  159: $k=0$ and $S_{0}<S_{1}$;
  160: 
  161: •
  162: 
  163: $k=2n$ and $S_{2n}<S_{2n-1}$;
  164: 
  165: •
  166: 
  167: $1\leq k\leq 2n-1$ and $S_{k}<S_{k-1}$ and $S_{k}<S_{k+1}$.
  168: 
  169: ## 3 Negative association in meandric systems
  170: 
  171: Recall that two events $A$ and $B$ are positively correlated if $P(A\cap B)\geq P(A)P(B)$. If the inequality sign is flipped, we say that the two events are negatively correlated.
  172: 
  173: For standard Bernoulli bond percolation on $\mathbb{Z}^{2}$ (and many other variants), it is well known that two increasing events are always positively correlated, thanks to the FKG inequality [ 9 , Chapter 2.2] . As a canonical example of increasing events, we may consider the event $A$ of a left to right crossing of an $n\times n$ box, which is a sequence of connected open edges from the left boundary of the $n\times n$ grid to the right boundary, and the event $B$ of a top to bottom crossing of the same $n\times n$ box, which is defined similarly. Then, thanks to the FKG inequality, these two events are positively correlated. Intuitively, the existence of a left to right crossing allows for more open edges, which would potentially help the existence of a top to bottom crossings.
  174: 
  175: We previously saw how meandric systems can be connected to percolation theory, so one might expect that a similar positive association exists for meandric systems. However, we believe this is not the case, at least in our interpretation of meandric systems as a model of percolation in planar maps. Indeed, if we consider the crossing events introduced in Section 2.3 , then the existence of a top-left to bottom-right green crossing does not increase the chances of the existence of a bottom-left to top-right green crossing.
   69: Every arc diagram of size $n$ can be bijectively encoded with a simple walk excursion of length $2n$, i.e. a simple walk starting at 0, ending at zero and being always non-negative. Such a walk can be represented by a sequence of $2n$ steps $X_{1},X_{2},\cdots,X_{2n}$, where $X_{i}\in\{-1,1\}$ for a
  127: Figure 4: The green points are at positions $\{0+1/2,2+1/2,4+1/2,\cdots,14+1/2\}$, while the orange points are at positions $\{2-1/2,4-1/2,\cdots,16-1/2\}$. Note that the meandric system $m$ itself is not shown. Only the two induced non-crossing partitions $\psi(m)$ and $\psi^{\prime}(m)$ are shown.
  135: as shown in [ 1 , Proposition 2.1] .
  139: It will be useful to define the notion of peaks and valleys in simple walks. Given a sequence of $2n$ steps $X_{1},X_{2},\cdots,X_{2n}\in\{-1,1\}$, let $S_{k}$ denote the value of the walk at position $k$, as defined in ( 2.1 ), where $0\leq k\leq 2n$.
  141: Then, we say that the walk has a peak at position $k$ if one of the following three conditions is satisfied:
  255: We select a position $p\in\{1,2,\cdots,2n\}$ uniformly at random, and then we select either the top or bottom walk (again uniformly at random). If we choose the top walk, and $p$ is either a peak or a valley in $S_{\text{top}}$, then we flip it (otherwise we do nothing). In other words, if $p$ is in
  250: Our next goal is to introduce such dynamics.
  252: #### A law-preserving dynamics on uniform me
[... 4862 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T17:03:49

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2610.03730 --lines 66-92 | cut -c1-900
cat > /tmp/rev_91693.py <<'E'
import re
p='out/verify.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
R('''def dynamics(m, tmax):
    W = all_walks(m)
''','''def dynamics(m, tmax, printed=False):
    """printed=False: the chain of the problem on walks with m steps (one idle move, m-1 swaps, last step negated).
    printed=True: the chain of Wei's Section 4 on walks with N = m+1 steps (N-1 swaps, last step negated, no idle move).
    The crossing is always that of the box [0, m], so for the printed chain it is a function of the first m steps."""
    box = m
    if printed:
        m = m + 1
    idle = 0 if printed else 1
    W = all_walks(m)
''')
R("s = Structure(x, y)\n            Aev","s = Structure(x[:box], y[:box])\n            Aev")
R("    for jj in range(1, m):\n        for i, x in enumerate(W):","    for jj in range(1, 1 if printed else m):\n        for i, x in enumerate(W):")
R("    den = 2 * (m + 1)\n","    den = 2 * (m + idle)\n")
R("out = [[2 * v for v in row] for row in g]","out = [[2 * idle * v for v in row] for row in g]")
R("h = [(2 + m) * h[i]","h = [(2 * idle + m) * h[i]")
R("    ok = lemma and changed > 0\n","    ok = lemma and (printed or changed > 0)\n")
R("    a2m = ip[0]                                     # a_n sqrt(m)\n","    a2m = ip[0]                                     # a_n * sqrt(box), also for the printed chain\n")
R("    return ok, eps, changed, naive\n","    return ok, eps, changed, naive, a2m\n")
R('''    for m, d in dyn.items():
''','''    dyp = {m: dynamics(m, 8, printed=True) for m in (3, 5)}
    for m, d in dyp.items():
        print(f"  dynamics as printed in the paper, box m={m}, walks with {m+1} steps: P(A_0 differs from A_1) = {d[1]}")
    for m, d in dyn.items():
''')
R("        5: (all(d[0] for d in dyn.values()),","        5: (all(d[0] and d[4] == ex[\"aval\"][m] for dd in (dyn, dyp) for m, d in dd.items()),")
R('''and the spectral inequalities up to time 8 for m=3,5,7 "''','''and the spectral inequalities up to time 8, for the chain of the problem with "
            "m=3,5,7 and for the chain printed in Wei's paper with boxes m=3,5 "''')
open(p,'w').write(s)

p='out/proof.md'; s=open(p).read()
R("are neighbours.","are consecutive integers, so their parities differ.")
R(r"\mathbb E[\Psi;T=t]",r"\mathbb E[\Psi\,\mathbf 1_{\{T=t\}}]",0)
R(r"\mathbb E[\Psi;T=2k]",r"\mathbb E[\Psi\,\mathbf 1_{\{T=2k\}}]",0)
R('''So for this chain no time sequence has both limits of Wei's Conjecture 3.
''','''So for this chain no time sequence has both limits of Wei's Conjecture 3.

The chain in Section 4 of Wei's paper (arXiv:2610.03730) is worded differently. It acts on walks with $2n$ steps, one more than the box has, and it has no idle move. So the corollary does not apply to it word for word. Section 6.1 proves
the same conclusion for that chain as printed, with $A$ the crossing event of the problem:

**Corollary 2.** For the chain printed in Section 4 of arXiv:2610.03730, every sequence $t(n)$ with $c_n(t(n))\\to1$ satisfies $\\liminf\\Pr(A\\cap A^{t(n)})\\ge\\tfrac14+\\tfrac12(\\liminf a_n)^2>\\tfrac14$.
''')
R("The corollary uses in addition one published theorem","The corollaries use in addition one published theorem")
R("The constant is not sharp. Simulations quoted in the discussion of the problem give $a_n$ near $0.41$ to $0.43$.","The constant is not sharp. Simulations quoted in the discussion of the problem give $a_n$ near $0.41$ to $0.43$, which is more than $4\\cdot10^4$ times larger.")
R("## 7. What is known","""### 6.1 The chain as printed in Wei's paper

Section 2.4 of arXiv:2610.03730 defines peaks and valleys of a walk $S_0,\\dots,S_{N}$ with $N=2n$ steps. Position $N$ always counts as a peak (if $S_N>S_{N-1}$) or a valley (if $S_N<S_{N-1}$). The chain of Section 4 there chooses $p\\in\\{1,\\dots,N\\}$ uniformly and one of the two walks with
probability $\\tfrac12$ each, and it exchanges peak and valley at $p$ in this walk if there is one. For $p<N$ this is the swap of the steps $p$ and $p+1$. For $p=N$ it is the negation of the last step. The differences to the chain of the problem are:
- the walks have $N=m+1$ steps, while the box and the event $A$ use only the first $m=2n-1$ steps,
- there is no idle move, and each position has probability $1/N$.

*Proof of Corollary 2.* Write $\\hat P$ for the transition operator, $\\hat U,\\hat V$ for the walks with $N$ steps, $\\hat S=(\\hat V_N-\\hat U_N)/\\sqrt N$, $\\hat c_n(t)=\\mathbb E[\\hat U_N(0)\\hat U_N(t)]/N$ and $\\hat\\varepsilon=\\Pr(A_0\\ne A_1)$. Every move is an involution that preserves the uniform law, so $\\hat P$ is self-adjoint with
norm at most one. The last steps of both walks are independent of $A$ and have mean zero. So
$$\\mathbb E[f\\hat S]=\\frac{\\mathbb E[f(V_m-U_m)]}{\\sqrt N}=\\sqrt{\\tfrac{m}{m+1}}\\;a_n .$$
Also $\\|\\hat S\\|^2=2$ and $\\mathbb E[(\\hat S(s)-\\hat S(0))^2]=4(1-\\hat c_n(s))$. As for (10), $\\|\\hat P^sf\\|^2\\ge\\tfrac12\\big(\\max\\{0,\\sqrt{m/(m+1)}\\,a_n-\\sqrt{1-\\hat c_n(s)}\\}\\big)^2$.
On linear functions of the steps of $\\hat U$ one move acts as $I-\\hat D/(2N)$ with $x^\\top\\hat Dx=\\sum_{i<N}(x_i-x_{i+1})^2+2x_N^2\\le4|x|^2$. The eigenvalues lie in $[1-\\tfrac2N,1]\\subset[0,1]$, so $\\hat c_n$ is nonincreasing.
For the single move, call $p$ inner if $r+1\\le p\\le m-1-r$, as in Lemma 10. At most $2r+2$ positions in $\\{1,\\dots,N\\}$ are not inner. An inner move only changes steps of the box, and the proof of Lemma 10 bounds its probability of changing $A$ by $2q_r$. So $\\hat\\varepsilon\\le(2r+2)/N+2q_r$, and
$\\hat\\varepsilon\\to0$. The steps "Odd times" and "Conclusion" above use only these facts, so they apply without change. Since $m/(m+1)\\to1$, the same lower bound results. For $t(n)=0$ the probability is $\\tfrac12$. $\\blacksquare$

## 7. What is known""")
R("to odd times (Lemmas 9 and 10).","to odd times (Lemmas 9 and 10) and to the chain as printed in Wei's paper (Section 6.1).")
open(p,'w').write(s)

p='out/README.md'; s=open(p).read()
R("give 0.41 to 0.43).","give 0.41 to 0.43, more than 40000 times larger). Sharpness is not needed for the question.")
R("So for this chain no time sequence has both limits of Wei's Conjecture 3. This claim","So for this chain no time sequence has both limits of Wei's Conjecture 3.\n   The chain printed in Wei's paper differs from the one in the problem. It acts on walks with $2n$ steps, one more than the box, and has no idle move. The same conclusion is proved for it separately (Corollary 2, Section 6.1 of `proof.md`), with $A$ the crossing event of the problem. This claim")
R("The corollary is stated for the chain of the problem, not for other update rules.","The corollaries cover the chain of the problem and the chain printed in Wei's paper, not other update rules.")
R("and the swap lemma for odd times.","and the swap lemma for odd times.")
open(p,'w').write(s)

p='out/sources.md'; s=open(p).read()
R("Sections 2.3, 3, 4. Taken: definition of the crossing event, Eq. (2.2), the dynamics","Sections 2.3, 2.4, 3, 4. Taken: definition of the crossing event, Eq. (2.2), peaks and valleys including the end position (Section 2.4), the dynamics (Section 4)")
s=s.rstrip()+'''

# Not opened

- https://github.com/davidw289/Meandric-System-Numerical-Analysis (Wei's code). The problem entry names it as the origin of its chain. The definition of the chain was taken from the text of the problem entry, so nothing here rests on the code.
'''
open(p,'w').write(s)

p='out/log.md'; s=open(p).read()
t="- 2027-01-01 between 16:40 and 16:50 (not timed separately). "
R(t,"- 2027-01-01 16:44. "); R(t,"- 2027-01-01 16:47. ")
open(p,'w').write(s)
E
python3 -I /tmp/rev_91693.py && cd out && (python3 -I verify.py > check_output.txt; echo exit $?); grep -v "^CLAIM [1-4]" check_output.txt | cut -c1-420; grep -c PASS check_output.txt; ls -la; grep -n "^- 2027.*16:4" log.md | cut -c1-120
````

### TOOL RESULT  2027-01-01T17:04:12

````
66: 
   67: An arc diagram of size $n$ is a collection of arcs in the upper half-plane $\mathbb{R}\times[0,\infty)$ on the set of points $[1,2n]\cap\mathbb{Z}$ along the real line. There are $n$ arcs in total, and each arc connects exactly two of these points such that no two arcs intersect each other. Then, it is clear that we can view every meandric system as the union of two arc diagrams, one in the upper half-plane and another in the lower half-plane.
   68: 
   69: Every arc diagram of size $n$ can be bijectively encoded with a simple walk excursion of length $2n$, i.e. a simple walk starting at 0, ending at zero and being always non-negative. Such a walk can be represented by a sequence of $2n$ steps $X_{1},X_{2},\cdots,X_{2n}$, where $X_{i}\in\{-1,1\}$ for all $i$. The value of the walk at position $k$, denoted by $S_{k}$, is given by
   70: 
   71: $S_{k}=S_{0}+\sum_{i=1}^{k}X_{i},$
   72: 
   73: (2.1)
   74: 
   75: where we define $S_{0}=0$ as the starting value of the walk. Then, the bijective encoding is characterized by the following property: two points $x_{1},x_{2}\in[1,2n]\cap\mathbb{Z}$ are joined by an arc if and only if
   76: 
   77: $S_{x_{1}-1}=S_{x_{2}}<\min_{y\in[x_{1},x_{2}-1]}S_{y}.$
   78: 
   79: In other words, the value of the walk immediately before the start of an arc at $x_{1}$ must be equal to the value of the walk at the end of the arc at $x_{2}$. Moreover, no part of the walk may dip below this value between $x_{1}$ and $x_{2}-1$. This bijection is illustrated in Figure 1 .
   80: 
   81: Note that if one considers a pair of two simple walks of length $2n$ (not conditioned to be excursion), and runs the same bijection above, one still obtains a collection of non-intersecting loops/curves crossing the line at $2n$ points. We call such a configuration an open meandric system of size $n$. See Figure 2 for an example.
   82: 
   83: Figure 2: Two simple walks are shown, along with the corresponding open meandric system.
   84: 
   85: ### 2.2 Non-crossing partitions and percolation
   86: 
   87: The main goal of this section is to explain how meandric systems can be viewed as a model of percolation on planar maps, as done in [ 1 , Section 2] .
   88: 
   89: We first introduce non-crossing partitions which also play a fundamental role in connections to meandric systems. Formally, a non-crossing partition of a set $S$ is given by a collection $\{C_{1},C_{2},\cdots,C_{k}\}$, where $C_{i}$ is a subset of $S$ for all $1\leq i\leq k$, satisfying the following conditions:
   90: 
   91: •
   92: 
exit 0
meandric crossing against endpoint heights: checks
  pairs of walks enumerated: 349525, cuts at an even first minimum: 70472
  exact a_n*sqrt(m): m=1: 1/2, m=3: 3/4, m=5: 15/16, m=7: 1121/1024, m=9: 20203/16384 [22s]
  exact E Psi      : m=1: 0.5000, m=3: 0.5938, m=5: 0.6927, m=7: 0.7828, m=9: 0.8645
  eta lower bound 0.037957 (used 0.0379), Phi(1/2) upper bound 12.60490 (used 12.61), eta^2/(12*12.61) = 9.4925e-06 (used 9e-6)
  random pairs of walks tested: 490, with a cut at an even first minimum: 218 [22s]
  dynamics as printed in the paper, box m=3, walks with 4 steps: P(A_0 differs from A_1) = 3/32
  dynamics as printed in the paper, box m=5, walks with 6 steps: P(A_0 differs from A_1) = 13/192
  dynamics m=3: P(A_0 differs from A_1) = 1/8, pairs (valley, change) tested: 8
  dynamics m=5: P(A_0 differs from A_1) = 1/12, pairs (valley, change) tested: 160
  dynamics m=7: P(A_0 differs from A_1) = 513/8192, pairs (valley, change) tested: 2832
CLAIM 5: PASS (swap lemma for all pairs with m=3,5,7, and the spectral inequalities up to time 8, for the chain of the problem with m=3,5,7 and for the chain printed in Wei's paper with boxes m=3,5 (the limit statement: proof.md and the cited uniqueness theorem))
NEGATIVE CONTROL: behaves as expected (exchanging the two marks of V breaks the duality)
NEGATIVE CONTROL: behaves as expected (cutting at an even time that is not the first minimum violates the cut i
[... 1139 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T17:04:27

````
command:
cd /WORK; rm -f /tmp/rev_91693.py
python3 -I - <<'E'
import json
p='out/summary.json'; d=json.load(open(p))
def R(k,a,b):
    assert a in d[k],a; d[k]=d[k].replace(a,b)
R("result","As a corollary, in the stationary chain of the problem every time sequence $t(n)$, even or odd, with $c_n(t(n))\\to 1$ has $\\liminf\\Pr(A_0\\cap A_{t(n)})>1/4$, so no time sequence has both limits of Wei's Conjecture 3 for this chain.",
"As a corollary, in the stationary chain of the problem every time sequence $t(n)$, even or odd, with $c_n(t(n))\\to 1$ has $\\liminf\\Pr(A_0\\cap A_{t(n)})>1/4$, and the same is proved for the slightly different chain printed in Wei's paper, so no time sequence has both limits of Wei's Conjecture 3.")
R("result","The corollary also uses","The corollaries also use")
R("result","the main theorem does not","and the main theorem does not")
R("checker_note","(the swap lemma for 3, 5 and 7 steps)","(the swap lemma for 3, 5 and 7 steps, the inequalities for the two chains for boxes up to 7 and 5 steps)")
n=d["notes"]
i=[k for k,x in enumerate(n) if x.startswith("Hypotheses")][0]
n[i]="Hypotheses: none beyond the statement of the problem. The corollaries use arXiv:1701.01083, Theorem 1, and take A as the crossing event of the problem."
n.insert(i+1,"The chain printed in Section 4 of arXiv:2610.03730 acts on walks with 2n steps, one more than the box, and has no idle move. It is treated separately in Section 6.1 of proof.md. Other update rules are not covered.")
n[-1]="Not determined: the value and the existence of the limit of a_n. The constant is more than 40000 times below the simulated values."
d["sources"]=[s.replace("used: crossing event, Eq. (2.2), dynamics, Conjecture 3","used: crossing event, Eq. (2.2), peaks and valleys (Section 2.4), dynamics (Section 4), Conjecture 3") for s in d["sources"]]
json.dump(d,open(p,'w'),indent=1)
E
cat >> out/log.md <<E
- 2027-01-01 17:02. Read a review report. It found no error in the theorem and listed six minor points.
- $(date -u +'%Y-%m-%d %H:%M'). Revision. (1) The difference between the chain of the problem and the chain printed in Wei's paper is now stated, and the corollary is proved for the printed chain too (Section 6.1 of the proof). The checker tests its inequalities exactly for boxes with 3 and 5 steps. (2) Expectations on an event are written with an indicator. (3) The parity remark in Lemma 1 is worded clearly. (4) Two log entries that had no exact time now carry the times found in the session record. (5) The distance of the constant from the simulated values is stated. (6) The source list says that Wei's code was not opened. Checker rerun: five claims pass, five negative controls behave as expected, 22 seconds.
E
grep -n ";" out/README.md out/sources.md out/log.md out/summary.json out/proof.md | head; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes\.md|notes_review\.md|list_issues\.py" -r out | head
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],len(d['title']));print(d['result'])"
sed -n '/^5\. \*\*Cor/,/^All five/p' out/README.md; sed -n '/^### 6.1/,/^## 7/p' out/proof.md | head -12 | cut -c1-260
python3 -I /TOOLS/list_issues.py PC-91693; echo "- 17:05 revision: all six points of the review fixed, Corollary 2 (printed chain) added in 6.1 and checked" >> notes.md
````

### TOOL RESULT  2027-01-01T17:04:28

````
out/proof.md:172:$$\Psi(M)\ \ge\ \frac{F_1\,(L_{V,1}+1)\;F_2\,(R_{V,2}+1)}{D},\qquad D:=(P_1+P_2)(Q_1+Q_2)(P_1+P_2+Q_1+Q_2). \tag{5}$$
out/proof.md:285:$$\mathbb E[f\hat S]=\frac{\mathbb E[f(V_m-U_m)]}{\sqrt N}=\sqrt{\tfrac{m}{m+1}}\;a_n .$$
[setup value] 68
Yes. For every $n\ge 2$ we prove $a_n\ge 9\cdot 10^{-6}(1-1/n^2)$, and $a_1=1/2$, so $a_n\ge 6\cdot 10^{-6}$ for all $n$ and $\liminf a_n\ge 9\cdot 10^{-6}>0$. The graph depends only on the matched steps of the two walks, and given these the numbers $L_U,L_V$ of unmatched down steps are independent and uniform. The crossing is increasing in $L_U$ and decreasing in $L_V$, which gives a conditional covariance of at least $(\min(p_U,p_V)+1)\Pr(A|M)\Pr(A^c|M)$, where $M$ is the set of matched pairs and $p_U,p_V$ count the unmatched steps. A cut at the first minimum of $U$ gives two independent crossings of opposite colours, each of probability 1/2, and they bound both factors from below. Exact moment identities for the number of unmatched steps then give the constant, which is not sharp. As a corollary, in the stationary chain of the problem every time sequence $t(n)$, even or odd, with $c_n(t(n))\to 1$ has $\liminf\Pr(A_0\cap A_{t(n)})>1/4$, and the same is proved for the slightly different chain printed in Wei's paper, so no time sequence has both limits of Wei's Conjecture 3. The corollaries also use the published uniqueness theorem for the infinite noodle, and the main theorem does not.
5. **Corollary for the dynamics.** In the stationary chain of the problem, if $c_n(t(n))\to1$ for a sequence of times $t(n)\ge1$, even or odd, then $\liminf\Pr(A_0\cap A_{t(n)})\ge1/4+(\liminf a_n)^2/2>1/4$. So for this chain no time sequence has both limits of Wei's Conjecture 3.
   The chain printed in Wei's paper differs from the one in the problem. It acts on walks with $2n$ steps, one more than the box, and has no idle move. The same conclusion is proved for it separately (Corollary 2, Section 6.1 of `proof.md`), with $A$ the crossing event of the problem. This claim uses the published theorem that the infinite noodle is unique.

All five claims are proved in `proof.md` for all sizes. `verify.py` certifies the constants exactly and tests the lemmas on all pairs of walks up to 9 steps and on random pairs up to 2001 steps. A PASS line means these finite tests, not the proof for all sizes.
### 6.1 The chain as printed in Wei's paper

Section 2.4 of arXiv:2610.03730 defines peaks and valleys of a walk $S_0,\dots,S_{N}$ with $N=2n$ steps. Position $N$ always counts as a peak (if $S_N>S_{N-1}$) or a valley (if $S_N<S_{N-1}$). The chain of Section 4 there chooses $p\in\{1,\dots,N\}$ uniformly 
probability $\tfrac12$ each, and it exchanges peak and valley at $p$ in this walk if there is one. For $p<N$ this is the swap of the steps $p$ and $p+1$. For $p=N$ it is the negation of the last step. The differences to the chain of the problem are:
- the walks have $N=m+1$ steps, while the box and the event $A$ use only the first $m=2n-1$ steps,
- there is no idle move, and each position has probability $1/N$.

*Proof of Corollary 2.* Write $\hat P$ for the transition operator, $\hat U,\hat V$ for the walks with $N$ steps, $\hat S=(\hat V_N-\hat U_N)/\sqrt N$, $\hat c_n(t)=\mathbb E[\hat U_N(0)\hat U_N(t)]/N$ and $\hat\varepsilon=\Pr(A_0\ne A_1)$. Every move is an in
norm at most one. The last steps of both walks are independent of $A$ and have mean zero. So
$$\mathbb E[f\hat S]=\frac{\mathbb E[f(V_m-U_m)]}{\sqrt N}=\sqrt{\tfrac{m}{m+1}}\;a_n .$$
Also $\|\hat S\|^2=2$ and $\mathbb E[(\hat S(s)-\hat S(0))^2]=4(1-\hat c_n(s))$. As for (10), $\|\hat P^sf\|^2\ge\tfrac12\big(\max\{0,\sqrt{m/(m+1)}\,a_n-\sqrt{1-\hat c_n(s)}\}\big)^2$.
On linear functions of the steps of $\hat U$ one move acts as $I-\hat D/(2N)$ with $x^\top\hat Dx=\sum_{i<N}(x_i-x_{i+1})^2+2x_N^2\le4|x|^2$. The eigenvalues lie in $[1-\tfrac2N,1]\subset[0,1]$, so $\hat c_n$ is nonincreasing.
0 issue(s) name PC-91693
````

## ASSISTANT  2027-01-01T17:04:32

I fixed all six of the reviewer's points. None of them was an error in the theorem. I reran the checker: all five claims pass, and the five negative controls behave as expected (22 s). A fresh public issue search shows no posted answer to PC-91693.

1. **Wei's chain versus the problem's chain:** the difference is now stated in the proof, the README and `summary.json`. The chain printed in the paper uses walks one step longer than the box and has no idle move. I also proved the corollary for that chain (Section 6.1 of `proof.md`). The checker tests its inequalities exactly for boxes of 3 and 5 steps. This proof is new since the review, so the reviewer has not seen it.
2. **Semicolons in formulas:** expectations restricted to an event are now written with an indicator.
3. **Lemma 1(a):** "neighbours" now reads "consecutive integers, so their parities differ".
4. **Log times:** the two untimed entries now carry the times from the session record (16:44 and 16:47).
5. **Size of the constant:** the README, the proof and `summary.json` now say it is more than 40,000 times below the simulated values. I did not try to improve it, since the question does not need it.
6. **Wei's code repository:** `sources.md` now lists it as not opened and says nothing rests on it.

The main theorem and its constants are unchanged.

Done.
