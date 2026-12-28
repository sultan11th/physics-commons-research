# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91220. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T20:05:34 to 2026-12-27T20:27:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T20:05:35

[Instruction text removed. It starts the work on PC-91220 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T20:05:37

````
command:
cd /WORK/PC-9010928; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; head -c 9000 notes_plan.md
````

### TOOL RESULT  2026-12-27T20:05:37

````
Sun Dec 27 20:05:37 UTC 2026
.:
total 128
drwxrwxr-x   7 user user  4096 Dec 27 20:05 .
drwxrwxr-x 932 user user 36864 Dec 27 20:04 ..
-rw-rw-r--   1 user user  5550 Dec 27 19:55 notes_statement.md
-rw-rw-r--   1 user user  9937 Dec 27 20:00 code_search.md
drwxrwxr-x   6 user user  4096 Dec 27 20:03 dl
drwxrwxr-x   2 user user  4096 Dec 27 19:52 input
drwxrwxr-x   2 user user  4096 Dec 27 20:05 out
-rw-rw-r--   1 user user  3545 Dec 27 19:55 notes_plan.md
-rw-rw-r--   1 user user  5992 Dec 27 20:05 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 19:54 probe
drwxrwxr-x   2 user user  4096 Dec 27 20:04 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 19:52 .
drwxrwxr-x 7 user user 4096 Dec 27 20:05 ..
-rw-rw-r-- 1 user user    2 Dec 27 19:52 accepted_results.json
-rw-rw-r-- 1 user user 6496 Dec 27 19:52 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 19:52 proposal_comments.md
-rw-rw-r-- 1 user user 6169 Dec 27 19:52 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 19:52 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 19:52 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 20:05 .
drwxrwxr-x 7 user user 4096 Dec 27 20:05 ..
-rw-rw-r-- 1 user user  916 Dec 27 20:05 log.md
-rw-rw-r-- 1 user user 1476 Dec 27 20:05 sources.md
   44   615  3545 notes_plan.md
   51  1057  5550 notes_statement.md
   39   967  5992 notes_literature.md
  134  2639 15087 total
[setup line removed]

## Main target
Theorem. For N >= 2 and all real h_i, J_ij, if H = sum h_i Z_i + sum J_ij Z_i Z_j has exactly one minimum-energy configuration, then the first excited level has multiplicity g_1 <= 2^(N-1) + N - 1. The star attains it, so the bound is sharp for every N. This is the whole question (answer: the conjecture is true).

## What counts as settled
A complete proof for every N and all real coefficients. The preparation already found one. It is written in full in notes_statement.md. The rest is write-up, a checker and a prior-work check.

## Routes
Route A (complete, no open step). Signed cuts and contraction.
1. Ghost spin for the fields, gauge the ground state to all +1. Energies above the ground state become cut values of a signed weighted complete graph on n = N+1 vertices, all proper cuts are positive. Routine.
2. Some edge ij has positive weight. Trivial.
3. For such an edge at most 2^(n-3)+1 minimum cuts separate i and j (four-term identity plus a pairing). Proved in preparation.
4. The other minimum cuts are cuts of the graph with i and j merged. Induction gives 2^(n-3)+n-3. Sum: 2^(n-2)+n-2. Proved in preparation.

Route B (not needed). Extremal set theory on families with no triple A+B, A+C, B+C (unions of disjoint nonempty sets). It uses less than the energies give. The general-N step is open to us.

Route C (not needed). Pair X with X+V for one chosen first excited V. It needs a good choice of V. A maximal V can fail (a relabelled star has exponentially many exceptional pairs). Open.

## Probe
- Hand proof of steps 1 to 4, rechecked line by line, including n = 3 and the exceptional pair.
- probe/check_induction.py (exact integers, log runs/ind.log): the step 3 lemma for every positive edge and the final bound. Exhaustive for n = 3 (weights -4..5) and n = 4 (weights -3..4), random and perturbed stars for n = 2..8. No violation. Lemma and bound are both attained.
- probe/check_spin.py (original h, J language, log runs/spin.log), N = 2..7. No violation. The s
[... 1495 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:05:38

````
command:
cd /WORK/PC-9010928; python3 -I /TOOLS/list_issues.py PC-9010928 | head -40; head -c 12000 notes_statement.md
````

### TOOL RESULT  2026-12-27T20:05:38

````
0 issue(s) name PC-9010928
# Brief: PC-9010928 (proposal issue 10928, pending)

## Exact statement
N >= 2, H = sum_i h_i Z_i + sum_{i<j} J_ij Z_i Z_j, all coefficients finite reals of either sign or zero, any graph. Exactly one of the 2^N configurations has minimum energy E_0. E_1 is the smallest energy strictly above E_0, Delta = E_1 - E_0, g_1 = #{s : E(s) = E_1}. Prove or disprove: g_1 <= 2^(N-1) + N - 1 for every such H.
Success: a proof for all N and all real coefficients (or one exact counterexample). ANSWER: TRUE, proof below.

## Full proof (found and rechecked in preparation)
Setup. Let s0 be the ground state. Put s_i = s0_i t_i, add a ghost spin t_0 = 1, and set n = N+1, V = {0,...,N}. Then E = sum_{i<j in V} K_ij t_i t_j with K_0i = h_i s0_i and K_ij = J_ij s0_i s0_j. With w_ij = -2 K_ij, E(t) - E_0 = c(S), where S = {i : t_i = -1} and c(S) = sum of w_ij over pairs separated by S. c(S) = c(V\S). Configurations correspond one to one to cuts {S, V\S}. Uniqueness means c(S) > 0 for every nonempty proper S. g_1 is the number of cuts of value Delta = min c.

Claim. Let w be real weights on the complete graph on n >= 2 vertices and Delta > 0 with c(S) >= Delta for every nonempty proper S. Then M(w), the number of cuts with c = Delta, is at most 2^(n-2) + n - 2.
(Assume only c >= Delta, not equality somewhere. The induction needs this, since merging can raise the minimum.)

Base n = 2: one cut, bound 1.

Step n >= 3. Cuts are positive, so some w_ij > 0. Let R = V\{i,j}, nonempty.

Lemma. At most 2^(n-3) + 1 cuts of value Delta separate i and j.
- Identity, for X subset of R: c(X+i) + c(X+j) = c(X) + c(X+i+j) + 2 w_ij. (Edges from i or j to X or to R\X, and edges between X and R\X, contribute equally to both sides. The edge ij gives 2 w_ij on the left and 0 on the right.)
- If X is neither empty nor R, then X and X+i+j are nonempty and proper. The right side is at least 2 Delta + 2 w_ij > 2 Delta. So the cuts of X+i and X+j do not both have value Delta.
- The cuts separating i and j are the cuts of X+i, one for each X in R, 2^(n-2) in all. The cut of X+j is the cut of (R\X)+i. So the map X -> R\X pairs the cuts of X+i and X+j. It has no fixed point because R is nonempty. This gives 2^(n-3) pairs.
- Every pair except {empty, R} has at most one cut of value Delta. The exceptional pair is the cuts of {i} and {j} and has at most two. Total at most 2^(n-3) + 1.

Merging. The cuts not separating i and j are exactly the cuts of the graph on n-1 vertices with i and j merged (weights added), with the same values, so all are >= Delta. By induction at most 2^(n-3) + n - 3 have value Delta.
Sum: 2^(n-2) + n - 2. With n = N+1 this is 2^(N-1) + N - 1. QED.

Spin wording of the key step: a bond that is ferromagnetic relative to the ground state. Fields count as bonds to the ghost spin.

Sharpness (N >= 2): H_star = b(N-3) Z_1 + b sum_{i>=2} (1+Z_1) Z_i, b > 0. For s_1 = +1 with k positive leaves E = b(4k-N-1), multiplicity C(N-1,k). For s_1 = -1 all 2^(N-1) states have E = b(3-N). Gap 4b, g_1 = 2^(N-1) + N - 1.
In cut form: w = 1-(n-2)/2 between a and b, 1/2 from a and from b to each other vertex, 0 elsewhere. The cut is 1 if a and b are separated, otherwise the number of vertices cut off from them.

Corollary (from the proposal, source 2 Eq. (113), NOT opened by us): lim_{T->0} T^4 e^{Delta/T} F_T / Delta^2 = g_1. It is easy to derive directly from F_T = Var(H)/T^4. So the sharp low-temperature coefficient at fixed gap is 2^(N-1)+N-1.

## The bar
- Star value: arXiv:2211.01934 Sec. III.1, Eqs. (13)-(17), cache lines 239-292.
- Conjecture: same section, cache line 289: "We conjecture that $2^{N-1}+N-1$ is the maximal achievable degeneracy of the first excited level, in Hamiltonians of the form Eq. ( 3 ) with a single ground state."
- Upper bounds before: 3*2^(N-2) for all N, exact maxima 3, 6, 11, 20, 37 for N = 2..6 (input/proposal_issue.md).

## Source notes
- arXiv:2211.01934 (Abiuso et al., QST 9, 035008 (2024)): star model and conjecture.
[... 1576 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:05:39

````
command:
cd /WORK/PC-9010928; head -c 9000 notes_literature.md; head -c 1500 input/related_index.md; ls [agent-state path redacted] 2>/dev/null
````

### TOOL RESULT  2026-12-27T20:05:39

````
[setup line removed]
Closest earlier result: A. Deza and M. Deza, "On the skeleton of the dual cut polytope" (LIENS-93-26, December 1993, published 1994), Theorem 5.1: any facet of the cut polytope on n vertices has at most 3*2^(n-3) cuts, proved with the same four-cut identity as our lemma. It gives only 3*2^(N-2) here, not the sharp 2^(N-1)+N-1.

Search run 2026-12-27, 20:00 to about 20:06 UTC. "Not found" below means not found by these searches, not a proof of absence.

- Papers: the conjecture is in arXiv:2211.01934 Sec. III.1 (cache line 289, star value lines 286-289). It is stated as a conjecture and no upper bound is given. arXiv:2611.18327 (lines 302-328) gives only spectra of k-local stars. arXiv:2606.25933 (lines 622, 974) gives the low-temperature law with prefactor g_1, no bound on g_1.
- Citing papers: 22 for 2211.01934 (all titles read), 0 for 2611.18327. Searched the text for "degenera" in 2606.25933, 2408.01313, 2610.03653, 2402.06582, 2412.02754, and for "star" in 2505.22395. None bounds g_1. The other citing papers were judged by title only.
- Public issues: none names PC-9010928 or 2211.01934. Proposal #10928 has one automatic comment, no proof or sketch. PC-91029 (Ising ring thermometers, #10058, #10259) and PC-91061 (dimension-optimal thermometers, #10147, #10379) are different questions, read at summary level only. PC-90326 (hit for "signed" + "minimum cut") is about tripartite forms, summary only.
- Theses: P. Abiuso, "Optimization and Geometry for Quantum Information tasks" (4 Nov 2022, tdx.cat 10803/691830), Sec. 3.3.1, has the star ("Adam model") and repeats the statement as a conjecture in a footnote. Three thesis searches by tool and one on the web gave nothing else on the topic (titles only). L. A. Correa's and other thermometry theses were not opened.
- GitHub: the proposer's folder (hmyuuu/OP, OP-0043) was opened, main branch included: proposal, sources and duplicate check by word search, trace by word search ("induct", "contract", "minimum cut", "we can prove"). No proof. Its notes also mention the signed-cut form, so the reduction itself is public there. No entry of code_search.md looks relevant from its title. Two were downloaded (polyhedral_common NOTES.md, CryptoQUBO generalized_gate_synthesis.md) and neither showed a link to the question (first lines and a word search only).
- Zenodo and personal pages: two Zenodo API queries (0 and 3 hits, all unrelated) and four web searches with github.io, Zenodo, github or preprint and 2026. Nothing. The highlights page of the first author of 2211.01934 was opened: it lists the paper, no newer result on the conjecture.

## Main target
Abstract statement (three equal forms):
(a) Real weights of any sign on K_n, every nonempty proper cut has value >= Delta > 0. Then at most 2^(n-2)+n-2 cuts have value Delta (n = N+1).
(b) A real quadratic polynomial on {0,1}^N that is negative at exactly one vertex has at most 2^(N-1)+N-1 zeros there, if it is nonnegative elsewhere.
(c) A face of the convex hull of the nonzero cuts, cut out by an inequality that the zero cut violates, has at most 2^(n-2)+n-2 cuts.

Searched: star degeneracy conjecture and proof, minimum cuts with negative weights, second-best QUBO solutions, quadratic pseudo-Boolean functions and their zeros, quadratic threshold functions isolating one vertex, OR-type penalty gadgets, roots of facets of the cut and Boolean quadric polytopes, inequalities violated by exactly one cut, families without A+B, A+C, B+C, perfect Delaunay polytopes.

Found:
1. Deza and Deza 1994, Sec. 5, Theorem 5.1. For a nonzero coefficient v_kl: F(S+k)+F(S+l)-F(S)-F(S+k+l) = 2 v_kl, so at most 3 of these 4 cuts lie on the facet, so |F| <= 3*2^(n-3). Triangle facets attain it. Our inequality is not valid for the whole cut polytope (the zero cut violates it), so the theorem does not apply as stated, but the argument does. It gives 3*2^(N-2), the bound already in the proposal.
2. arXiv:math/0306049 (Deza, Goldengorin, Pasechnik), cache lines 580-635: a
[... 2061 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:06:13

````
command:
cd /WORK/PC-9010928; cat out/log.md out/sources.md; cat input/proposal_issue.md; cat input/proposal_comments.md | cut -c1-900; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:300]) for k,v in d.items()})"
````

### TOOL RESULT  2026-12-27T20:06:14

````
# Log

- 2026-12-27 19:52 UTC. Read the problem statement and its discussion thread. No answer had been posted there.
- 2026-12-27 19:54 UTC. Found a proof of the bound for all N by signed cuts and merging of one positive edge. Exact enumeration found no violation of the lemma (n up to 8 vertices) or of the bound (N up to 7 spins). The star attains the bound for N = 2 to 7.
- 2026-12-27 19:55 UTC. Opened the source of the conjecture and one 2026 follow-up. Four quick web searches found no earlier proof. Two other ideas (extremal set families, pairing by one excited state) were left unfinished because they are not needed.
- 2026-12-27 20:05 UTC. Finished the prior-work search in papers, citing papers, public issues, theses, GitHub and Zenodo. No proof of the sharp bound was found. The closest earlier result is the facet size bound 3*2^(n-3) of Deza and Deza (1994), which uses the same four-cut identity.
# Sources opened

- https://arxiv.org/abs/2211.01934 (P. Abiuso et al., Optimal Thermometers with Spin Networks). Sec. III.1: the star model, its first excited multiplicity 2^(N-1)+N-1, and the footnote that conjectures this value is maximal.
- https://arxiv.org/abs/2611.18327 (Quantum thermometry with k-local Hamiltonians). Spectra of k-local star models. A word search of the text showed no upper bound on the multiplicity for two-body Hamiltonians.
- https://www.di.ens.fr/reports/1994/liens-93-26.A4.pdf (A. Deza and M. Deza, On the Skeleton of the Dual Cut Polytope). Sec. 5, Theorem 5.1: a facet of the cut polytope on n vertices has at most 3*2^(n-3) cuts. The proof uses the identity for the four cuts of S, S+k, S+l, S+k+l.
- https://arxiv.org/abs/math/0306049 (The isometries of the cut, metric and hypermetric cones). The lemma that a facet of the cut cone has at most 3*2^(n-3)-1 cuts, with equality only for triangle facets.
- https://arxiv.org/abs/2606.25933 (From Spectral Structure to Sensing Limits in Quantum Thermometry). The low-temperature Fisher information g_1 Delta^2 T^(-4) exp(-Delta/T) for a discrete spectrum.
- https://www.tdx.cat/bitstream/handle/10803/691830/TPA1de1.pdf (P. Abiuso, doctoral thesis, 2022). Sec. 3.3.1: the star model and the same conjecture, without a proof.
- https://github.com/hmyuuu/OP (folder OP-0043-spin-thermometer-degeneracy). The materials of the problem proposal. A word search found no proof of the general bound.
# [New problem] Does the star maximize the degeneracy of an Ising thermometer’s first excited level?

### Field

Quantum Estimation and Quantum Metrology — equilibrium quantum thermometry

### Statement

Let $N\ge 2$ be an integer. Consider a thermometer of $N$ spin- $1/2$ particles with Hamiltonian

```math
H=\sum_{i=1}^N h_i Z_i+\sum_{1\le i<j\le N}J_{ij}Z_iZ_j,
```

where $Z_i$ is Pauli $Z$ on spin $i$. All coefficients are finite real numbers of either sign or zero. Any interaction graph is allowed. The $2^N$ spin configurations $s_i=\pm1$ have energies $E(s)$ obtained by substituting $s_i$ for $Z_i$.

Suppose exactly one configuration has minimum energy $E_0$. Let $E_1$ be the smallest energy strictly above $E_0$, set $`\Delta=E_1-E_0`$, and write $`g_1=\#\{s:E(s)=E_1\}`$.

**Prove or disprove** the conjecture of Abiuso et al. [1, p. 7, footnote 10] that for every such thermometer

```math
g_1\le 2^{N-1}+N-1.
```

A common positive rescaling lets one fix any desired gap $`\Delta>0`$. Only exact coincidences at the first excited energy count.

### Best known result

Abiuso et al. [1, 12 April 2024, Eqs. (13)–(17)] attain the proposed bound for every $N$. Take $`b>0`$ and

```math
H_\star=b(N-3)Z_1+b\sum_{i=2}^N(1+Z_1)Z_i .
```

For $s_1=+1$ and $k$ positive leaves, the energy is $b(4k-N-1)$ with multiplicity $\binom{N-1}{k}$. For $s_1=-1$, all $2^{N-1}$ configurations have energy $b(3-N)$. The unique ground state has $s_1=+1$ and $k=0$. The two branches meet at $k=1$, giving gap $4b$ and the claimed multiplicity.

An elementary upper bound is $3\cdot 2^{N-2}$. If $J_{ij}\ne0$, 
[... 6078 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:06:15

````
command:
cd /WORK/PC-9010928; python3 -I /TOOLS/list_issues.py PC-9010928 --comments 10928 | cut -c1-600 | head -30; python3 -I /TOOLS/read_paper.py 2211.01934 --lines 239-292 | cut -c1-900; ls dl probe runs; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,sympy.__version__)"; which lean lake
````

### TOOL CALL WebSearch  2026-12-27T20:06:16

````
query:
maximal degeneracy of first excited level Ising Hamiltonian unique ground state 2^{N-1}+N-1 proof conjecture thermometer

mode:
standard
````

### TOOL RESULT  2026-12-27T20:06:16

````
Exit code 1
0 issue(s) name PC-9010928
  239: ### III.1 Star model
  240: 
  241: We now search for thermal probes, consisting of spin networks with two body interactions, that maximize the heat capacity. We
  242: maximized $\mathcal{C}(H)$ over the parameters $h_{i}$ and $J_{ij}$ employing Eq. ( 7 ) and constraining $H$ to be of the form ( 3 ). Notice that such problem is numerically hard due to (i) its nonconvexity, (ii) the number of optimization parameters that scales quadratically in $N$, and (iii) the number of spin configurations that scales exponentially. As such, first attempts based on simpler techniques such or gradient descent with momentum [ 71 ] estimating the gradients with finite-differences, and the gradient-free covariance matrix adaptation evolution strategy [ 72 ] ,
  243: would get stuck in sub-optimal local maxima with a substantially lower $\mathcal{C}$, not exhibiting the Heisenberg-like scaling.
  244: We thus decided to use tools commonly employed in Machine Learning, i.e. we implemented the optimization in PyTorch that allows us to compute the exact gradients of the negative heat capacity using backpropagation [ 73 ] , and we used the Adam optimizer [ 74 ]
  245: (see App. A for details).
  246: 
  247: After repeating the optimization for different total numbers of spins $N$, a recurrent pattern emerges (cf. App. A and Fig. 3 ), corresponding to a “Star model” Hamiltonian of the form
  248: 
  249: $\displaystyle H_{\text{Star}[N]}(a,b)$
  250: $\displaystyle:=a\,\sigma_{1}^{z}+b\sum_{i=2}^{N}\sigma_{i}^{z}\left(\mathbb{1}+\sigma_{1}^{z}\right)\;,$
  251: 
  252: (13)
  253: 
  254: with $a,b\in\mathbb{R}$, corresponding to a single spin ($\sigma_{1}^{z}$) that is coupled uniformly to all the other ones. A representation of this Star model is shown in Fig. 3 .
  255: 
  256: Figure 3: (a,b): Machine learned Hamiltonian parameters ( 3 ),
  257: for $T=1$ and $N=7$. (a) shows the local field $h_{i}$ as a function of the spin index, while (b) shows the $J_{ij}$ parameters (color) as a function of the site indices $i$ and $j$. The resulting model that emerges, sketched in (c), is $H_{\rm Star}$ ( 13 ). It consists of a single central spin (corresponding to spin nr. 2 in (a,b), and orange circle in (c)) with a different local magnetic field and that interacts (gray lines) with all the other $N-1$ spins homogeneously (black circles) resulting in a Star-shaped connectivity.
  258: 
  259: The resulting spectrum has $2$ main classes of eigenstates. The first class consists of
  260: $\binom{N-1}{k}$-degenerate evenly spaced states with energy
  261: 
  262: $E_{k}=a+2b(k-(N-1-k)),\quad\text{for }k=0,\dots,N-1\;,$
  263: 
  264: (14)
  265: 
  266: corresponding to the first spin being up, i.e. $\sigma_{1}^{z}=1$ , and $k$ spins up among the remaining $N-1$ ones. The second class consists of the first spin being down $\sigma^{z}_{1}=-1$. In this the second term in ( 13 ) becomes null, independently of the value of all the other spins $i=2,\dots,N$, and we get a
  267: $2^{N-1}$-degenerate excited state with energy
  268: 
  269: $E_{\text{deg}}=-a\;.$
  270: 
  271: (15)
  272: 
  273: That is, thanks to the simple topology and choice of the couplings in Eq. ( 13 ), the first spin $\sigma^{z}_{1}$ acts as an “on-off” switch for the effective magnetic field on the remaining spins, generating an exponential degeneracy of the $E_{\rm deg}$ level. The partition function of the Star model can be solved analytically, being the sum of the two partition functions corresponding to $\sigma_{1}^{z}=\pm 1$, i.e.
  274: 
  275: $\displaystyle Z_{\rm Star}=\left(e^{2\beta b}e^{-\beta a}+e^{-2\beta b}\right)^{N-1}+2^{N-1}e^{\beta a}\;.$
  276: 
  277: (16)
  278: 
  279: This expression can be used to efficiently compute all the relevant thermodynamic quantities of the model (cf. App. D.1 ). Moreover, it is easy to see that by choosing
  280: $b>0$ and $b(N-3)\leq a<b(N-1)$, one ensures
  281: 
  282: $\displaystyle E_{0}
[... 1271 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-27T20:06:17

````
query:
Deza Laurent "Geometry of Cuts and Metrics" Proposition 26.3.12 maximum number of roots cuts facet 3·2^{n-3} inequality violated by exactly one cut

mode:
standard
````

### TOOL RESULT  2026-12-27T20:06:22

````
Web search results for query: "maximal degeneracy of first excited level Ising Hamiltonian unique ground state 2^{N-1}+N-1 proof conjecture thermometer"

Links: [{"title":"The Coprime Quantum Chain","url":"https://arxiv.org/pdf/1701.02317"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2310.10058v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0012048"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/0709.1733"},{"title":"Short path quantum procedures for solving combinatorial optimization problems","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12033027"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math-ph/0012048"},{"title":"Undecidability of the Spectral Gap in One Dimension","url":"https://authors.library.caltech.edu/records/rprxz-ned73/preview/1810.01858.pdf"},{"title":"The Hierarchical Parity Model","url":"https://arxiv.org/pdf/2208.13316"},{"title":"arxiv.org","url":"https://arxiv.org/html/2411.19604v3"},{"title":"Exploring entanglement in finite-size quantum systems with degenerate ground state","url":"https://arxiv.org/pdf/2410.00515"}]

The search didn't turn up the specific result you asked about. I found no source that states or proves a maximal-degeneracy bound of 2^{N-1}+N-1 for the first excited level of an Ising Hamiltonian, and nothing on a "thermometer" connection. Here is what is related:

- **Coprime quantum chain (arXiv 1701.02317):** This paper considers N-fold degenerate candidate states for the first excited level, and shows that the first excited states switch depending on a coupling value. It also describes a unique ground state in the paramagnetic phase of an Ising chain, with the gap closing at a critical point. When g_2 > 1/2 there is an unique ground state, as in the paramagnetic phase of the Ising chain. This is a different model from the one in your query.
- **Ferromagnetic ground states (arXiv math-ph/0012048):** This paper examines the common belief that the ferromagnetic ground state is highly degenerate, with maximal total spin. Its abstract describes that belief, and the paper gives a rigorous proof of it for spin-1/2 Heisenberg-type Hamiltonians.
- **Hierarchical parity model (arXiv 2208.13316):** This paper studies degeneracy growth in an antiferromagnetic model, and it notes that the first excited energy level of one size can be used to build ground states of a larger system.

For the specific conjecture, try searching for the exact phrase with "Ising" and "degeneracy bound," or check the arXiv listings for papers on maximal degeneracy of excited levels in classical spin models. The "thermometer" term may refer to a specific application or a named construction, so the original source would clarify it.


````

### TOOL RESULT  2026-12-27T20:06:22

````
Web search results for query: "Deza Laurent "Geometry of Cuts and Metrics" Proposition 26.3.12 maximum number of roots cuts facet 3·2^{n-3} inequality violated by exactly one cut"

Links: [{"title":"s10801 006 6924 6","url":"https://link.springer.com/content/pdf/10.1007/s10801-006-6924-6.pdf"},{"title":"On 1\\ell_{1} embeddings of finite metric spaces, and sphere-of-influence graphs","url":"https://arxiv.org/html/2512.18975v1"},{"title":"liens 93 17.A4","url":"https://www.di.ens.fr/reports/1993/liens-93-17.A4.pdf"},{"title":"liens 92 18.A4","url":"https://www.di.ens.fr/reports/1992/liens-92-18.A4.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/math/0306049"},{"title":"liens 95 1.A4","url":"https://www.di.ens.fr/reports/1995/liens-95-1.A4.pdf"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/12634"},{"title":"link.springer.com","url":"https://link.springer.com/content/pdf/10.1023/A:1022441506632.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1706.02516"},{"title":"A counterexample to a conjecture of Laurent and Poljak","url":"https://arxiv.org/pdf/math/0512493"}]

The search did not find Proposition 26.3.12 or the 3·2^{n-3} facet-count statement, so I can't confirm what that result says. The results did cover the book and related background.

- **The book:** The Springer *Algorithms and Combinatorics* volume *Geometry of Cuts and Metrics* by Deza and Laurent (1997) is listed in a CWI repository entry, which describes cuts and metrics as objects that arise across graph theory, combinatorial optimization, and related fields. The CWI entry lists the 1997 publication under the title "Geometry of Cuts and Metrics," in the Algorithms and Combinatorics series, published by Springer.
- **Cut cone basics:** A 2005 paper by Deza and Indik states that the cut cone is the conic hull of the 2^{n-1} − 1 nonzero cuts, and that it is the conic hull of the {0,1}-valued extreme rays of the metric cone up to scaling (The cut cone Cut_n is the conic hull of all 2^{n-1}-1 nonzero cuts, and the cut polytope is the convex hull of all 2^{n-1} cuts.).
- **Facets:** A 2006 paper by Deza, Goldengorin, and Pasechnik states that the triangle inequalities are facet-inducing for the cut cone, which is the only facet-count-related result in these results (the triangle inequalities are facet-inducing for Cn.). It does not address the 3·2^{n-3} count or the one-cut-violation property.

To verify Proposition 26.3.12, the next search should target the book's chapter 26 on cut polyhedra facets or the specific inequality (for example, the hypermetric or the "one-cut violation" family of inequalities). A library copy or the publisher's preview page would be the most reliable source.


````

### TOOL CALL Bash  2026-12-27T20:07:21

````
command:
cd /WORK/PC-9010928; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes
- Preparation proof of the bound rechecked by hand: OK (n=2 base, n=3, exceptional pair).
- Extra A (equality): Delta=1, positive edge ij => c(i)=c(j)=1, merged extremal => all singles of star =1 => w_ij=1/2, w(R,i)=w(R,j)=1/2,
  c(X+i)=c'(X)+1-2p(X), p(X)=w(X,i). Exactly one of p(X),q(X) equals c'(X)/2 for X not empty,R. Case split m leaf / m hub => star only.
- Extra B (window): sum of single cuts = 2 sum w >= n Delta => some w_ij >= Delta/(n-1). So #{c < Delta(1+1/(n-1))} <= 2^(n-2)+n-2.
- Extra C: uniform low-T Fisher bound for T<=Delta/2 from B.
E
cat > out/src/explore.py <<'E'
# exhaustive: all families of tight cuts of maximal size allowed by the three-set relation, N<=5
import sys, itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
def triples(N):
    full=range(1,2**N); T=set()
    for A in full:
        for B in full:
            if A<B and not A&B:
                for C in full:
                    if B<C and not C&(A|B): T.add(frozenset((A|B,A|C,B|C)))
    return [tuple(sorted(t)) for t in T]
def hits(N,m):
    T=triples(N); out=[]; masks=[sum(1<<x for x in t) for t in T]
    def rec(H,Fb,k):
        for t,mk in zip(T,masks):
            if not mk&H:
                if k==0: return
                f=Fb
                for x in t:
                    if not (f>>x)&1:
                        rec(H|(1<<x),f,k-1)
                        f|=1<<x
                return
        out.append(H)
    rec(0,0,m); return out
def row(S,n): return [1 if ((S>>a)&1)!=((S>>b)&1) else 0 for a,b in itertools.combinations(range(n),2)]
for N in (2,3,4,5):
    n=N+1; g=2**(N-1)+N-1; m=2**N-1-g
    print(N,'smaller hitting sets:',len(hits(N,m-1)) if m else 0, end=' ')
    hs=hits(N,m); sols=set(); rk=set()
    for H in hs:
        Fm=[S for S in range(1,2**N) if not (H>>S)&1]
        A=np.array([row(S,n) for S in Fm]); G=np.array([row(S,n) for S in range(1,2**N) if (H>>S)&1])
        rk.add(np.linalg.matrix_rank(A)-A.shape[1])
        r=linprog(np.zeros(A.shape[1]),A_ub=-G if len(G) else None,b_ub=-np.ones(len(G)) if len(G) else None,A_eq=A,b_eq=np.ones(len(A)),bounds=(None,None))
        if r.status==0: sols.add(tuple(np.round(r.x,6)+0.0))
    print('hitting sets',len(hs),'rank defect',rk,'solutions',len(sols),[sorted(s) for s in list(sols)[:2]])
# best window: smallest r so that g+1 cuts lie in [1,r]
n=5;cuts=range(1,16);R={S:row(S,n) for S in cuts};best=9
for Fm in itertools.combinations(cuts,12):
    A=[[-x for x in R[S]]+[0] for S in cuts]+[R[S]+[-1] for S in Fm]
    r=linprog([0]*10+[1],A_ub=A,b_ub=[-1]*15+[0]*12,bounds=(None,None))
    if r.fun<best: best=r.fun;arg=r.x
print('n=5 best r',best,np.round(arg,4))
E
time /TOOLS/python3 -I out/src/explore.py
````

### TOOL RESULT  2026-12-27T20:07:22

````
2 smaller hitting sets: 0 hitting sets 1 rank defect {np.int64(0)} solutions 1 [[np.float64(0.5), np.float64(0.5), np.float64(0.5)]]
3 smaller hitting sets: 0 hitting sets 3 rank defect {np.int64(0)} solutions 3 [[np.float64(0.0), np.float64(0.0), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)], [np.float64(0.0), np.float64(0.0), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)]]
4 smaller hitting sets: 0 hitting sets 10 rank defect {np.int64(0)} solutions 10 [[np.float64(-0.5), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)], [np.float64(-0.5), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)]]
5 smaller hitting sets: 0 hitting sets 15 rank defect {np.int64(0)} solutions 15 [[np.float64(-1.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)], [np.float64(-1.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5), np.float64(0.5)]]
n=5 best r 1.3333333333333328 [ 0.3333  0.3333  0.6667 -0.3333  0.3333 -0.      0.3333 -0.      0.3333
  0.6667  1.3333]

real	0m0.871s
user	0m1.529s
sys	0m0.080s
````

### TOOL CALL WebSearch  2026-12-27T20:07:22

````
query:
Deza Laurent Geometry of Cuts and Metrics pdf full text "even T-cuts" OR "Proposition 26.3.12" "at most" cuts facet roots triangle facet number of roots

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:07:23

````
query:
quadratic pseudo-Boolean function negative at exactly one vertex maximum number of zeros hypercube quadric "2^{n-1}+n-1" OR "2^{n-2}+n-2" vertices of facet Boolean quadric polytope

mode:
extended
````

### TOOL RESULT  2026-12-27T20:07:28

````
Web search results for query: "Deza Laurent Geometry of Cuts and Metrics pdf full text "even T-cuts" OR "Proposition 26.3.12" "at most" cuts facet roots triangle facet number of roots"

Links: [{"title":"www.springer.com","url":"https://www.springer.com/gp/book/9783540616115"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/12634"},{"title":"Geometry of Cuts and Metrics PDF","url":"https://www.hive.co.uk/Product/Michel-Marie-Deza/Geometry-of-Cuts-and-Metrics/18438742"},{"title":"Geometry of Cuts and Metrics : ALGORITHMS AND COMBINATORICS - Michel Marie Deza","url":"https://booktopia.com.au/geometry-of-cuts-and-metrics-michel-marie-deza/book/9783540616115.html"},{"title":"10.1007%2F978 3 642 04295 9 9","url":"https://link.springer.com/content/pdf/10.1007%2F978-3-642-04295-9_9.pdf"},{"title":"liens 92 18.A4","url":"https://www.di.ens.fr/reports/1992/liens-92-18.A4.pdf"},{"title":"liens 93 17.A4","url":"https://www.di.ens.fr/reports/1993/liens-93-17.A4.pdf"},{"title":"dblp.org","url":"https://dblp.org/rec/html/books/daglib/0090319"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1706.02516"},{"title":"s10801 006 6924 6","url":"https://link.springer.com/content/pdf/10.1007/s10801-006-6924-6.pdf"}]

The search didn't surface the full text of the book or any passage on "even T-cuts," Proposition 26.3.12, or facet and root counts for triangle facets.

What it did confirm:
- **Bibliographic details:** The book is Geometry of Cuts and Metrics, by Michel Marie Deza and Monique Laurent, in the Algorithms and Combinatorics series, published by Springer Berlin, Heidelberg. Its DOI is 10.1007/978-3-642-04295-9.
- **PDF sources:** A retailer lists a PDF download, publisher Springer Berlin Heidelberg, publication date 12/11/2009. I didn't verify this is a legitimate or complete copy, and it may be a paywalled product rather than a free full text.
- **Related material:** Deza and Laurent's 1992 LIENS technical report covers cut, boolean quadric, hypermetric and metric polyhedra. It is a predecessor to the book and may overlap with the facet material you need, though I didn't check its contents for the specific result.
- **Facet context:** A paper by Deza, Goldengorin and Pasechnik states that the cuts are extreme rays of Cn, and the triangle inequalities are facet-inducing for Cn. That confirms the triangle-facet setting but gives no root counts.

For the exact proposition, the Springer book page or the Springer chapter previews are the most reliable places to check. A targeted search for the Proposition number or a university library copy would be the next step.


````

### TOOL RESULT  2026-12-27T20:07:29

````
Web search results for query: "quadratic pseudo-Boolean function negative at exactly one vertex maximum number of zeros hypercube quadric "2^{n-1}+n-1" OR "2^{n-2}+n-2" vertices of facet Boolean quadric polytope"

Links: [{"title":"arXiv:2005.07030v6 [cs.DS] 30 Jan 2021","url":"https://arxiv.org/pdf/2005.07030"},{"title":"On Quadratization of Pseudo-Boolean Functions∗ Endre Boros and Aritanan Gruber†","url":"https://scispace.com/pdf/on-quadratization-of-pseudo-boolean-functions-3f6m25rsku.pdf"},{"title":"Quadratization of Symmetric Pseudo-Boolean Functions","url":"https://orbi.uliege.be/bitstream/2268/159368/1/quadofsymmetric_WPULg_revised.pdf"},{"title":"The frustration index of fully frustrated hypercubes","url":"https://arxiv.org/pdf/2611.14906"},{"title":"ALGORITHMIC AND COMPLEXITY RESULTS FOR BOOLEAN AND PSEUDO-BOOLEAN FUNCTIONS","url":"https://rucore.libraries.rutgers.edu/rutgers-lib/46349/PDF/1/play/"},{"title":"Multilinear polynomial","url":"https://en.wikipedia.org/wiki/Multilinear_polynomial"},{"title":"Quadratic pseudo-Boolean optimization","url":"https://en.wikipedia.org/wiki/Quadratic_pseudo-Boolean_optimization"},{"title":"(PDF) On Quadratization of Pseudo-Boolean Functions","url":"https://www.researchgate.net/publication/261952799_On_Quadratization_of_Pseudo-Boolean_Functions"},{"title":"Efficient quadratic ising hamiltonian generation with qubit reduction","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11556830"}]

The search didn't find a direct answer to your question. None of the results address how many zeros a quadratic pseudo-Boolean function that is negative at exactly one vertex can have, or the 2^{n-1}+n-1 / 2^{n-2}+n-2 bounds, or facets of the Boolean quadric polytope. Try a query on "Boolean quadric polytope facets" or "cut polytope facets" to find the relevant literature.

The results did cover adjacent background:

- Multilinear extensions of pseudo-Boolean functions attain their extrema at vertices of the hypercube. A multilinear polynomial, over a hypercube, will have maxima and minima only on the vertices of the domain.
- A paper on quadratic pseudo-Boolean optimization notes that the function is usually called a quadratic pseudo-Boolean function, i.e. multilinear polynomials in binary unknowns.
- Quadratizations of negative monomials are a known topic. One source notes that the quadratization of negative terms are quite well solved, since we need only one new variable (per term) and the resulting quadratic form is submodular.


````

### TOOL CALL Bash  2026-12-27T20:09:27

````
command:
cd /WORK/PC-9010928
cat >> notes.md <<'E'
- BETTER THEOREM (replaces B). F = family of cuts of n-set such that no 4-partition (nonempty parts) has all three pairings in F.
  Then |F| <= 2^(n-2)+n-2. Proof: U = smallest vertex set with |U|>=2, cut(U) in F, k=|U|. Cuts not splitting U = family on contracted set, induction,
  <= 2^(n-k-1)+n-k-1. Splitting cuts paired S <-> S+U, at most one per pair in F if S,U cross; noncrossing pair {A,U\A}: both only if k=2.
  Sum 2^(n-2)+n-k-1+[k=2]. Relation c(AB)+c(AC)+c(BC)=c(A)+c(B)+c(C)+c(ABC)>=4D => window c<4D/3. 4/3 sharp for all N>=3:
  hubs a,b, leaves l1,l2 with K4 weight 1/3, other leaves x: w_xa=w_xb=1/2, w_ab=1/3-m/2, m=n-4.
- Equality: F = F_ab = {cuts separating a,b} + singletons. Induction with type t(X), cases m hub / m leaf. n=4,5 direct.
- Weights from F_ab all = D: leaf-leaf 0, leaf-hub 1/2, hub-hub (4-n)/2.
- Fisher: T<=D/2: F_T T^4 e^{D/T}/D^2 <= g* + (2^(N-1)-N)(16/9)e^{-D/(3T)}.
E
cat > out/src/stress.py <<'E'
# random maximal families without a full 4-partition triple, and hill climbing on weights. Seeded.
import random, sys
rng=random.Random(5)
def star(n,a,b):
    full=(1<<n)-1; F=set()
    for S in range(1,full):
        if ((S>>a)^(S>>b))&1 or bin(S).count('1') in (1,n-1): F.add(min(S,full^S))
    return frozenset(F)
def cross(S,U,full): return S&U and S&~U&full and U&~S&full and full&~(S|U)
def can(S,full): return min(S,full^S)
def greedy(n,seedfam,order):
    full=(1<<n)-1; F=[]; Fs=set(); bad=set()
    for S in seedfam+order:
        if S in Fs or S in bad: continue
        for U in F:
            if cross(S,U,full): bad.add(can(S^U,full))
        F.append(S);Fs.add(S)
    return Fs
def step(F,n):
    """checks of the induction step used in the proof"""
    full=(1<<n)-1; best=None
    for S in F:
        for U in (S,full^S):
            k=bin(U).count('1')
            if k>=2 and (best is None or k<best[0]): best=(k,U)
    k,U=best
    split=[S for S in F if S&U and U&~S]
    assert len(split)<=2**(n-2)-2**(n-k-1)+(k==2)
    assert len(F)-len(split)<=2**(n-k-1)+n-k-1
    return k
for n in range(4,9):
    full=(1<<n)-1; g=2**(n-2)+n-2; cuts=[S for S in range(1,1<<(n-1))]
    cuts=[can(S,full) for S in cuts]; stars={star(n,a,b) for a in range(n) for b in range(a)}
    mx=0;eq=0;ks={};non=0
    for t in range({4:300,5:1500,6:1500,7:800,8:200}[n]):
        o=cuts[:];rng.shuffle(o); seed=[]
        if t%3==1: seed=rng.sample(sorted(star(n,0,1)),rng.randint(1,g))
        if t%3==2: o.sort(key=lambda S:min(bin(S).count('1'),n-bin(S).count('1'))+rng.random()*rng.choice([0,2]),reverse=rng.random()<.6)
        F=greedy(n,seed,o); assert len(F)<=g; k=step(F,n); ks[k]=ks.get(k,0)+1
        if len(F)==g: eq+=1; assert frozenset(F) in stars
        else: non=max(non,len(F))
        mx=max(mx,len(F))
    print('n',n,'bound',g,'max',mx,'attained',eq,'largest other',non,'k histogram',ks,flush=True)
E
/TOOLS/python3 -I out/src/stress.py 2>&1 | tee out/runs/stress.log
````

### TOOL RESULT  2026-12-27T20:09:27

````
n 4 bound 6 max 6 attained 300 largest other 0 k histogram {2: 300}
n 5 bound 11 max 11 attained 1268 largest other 10 k histogram {2: 1500}
n 6 bound 20 max 20 attained 508 largest other 18 k histogram {2: 1456, 3: 44}
n 7 bound 37 max 37 attained 209 largest other 35 k histogram {2: 800}
n 8 bound 70 max 70 attained 50 largest other 68 k histogram {2: 200}
````

### TOOL CALL WebSearch  2026-12-27T20:09:28

````
query:
extremal set theory maximum family of subsets with no three pairwise unions A∪B, A∪C, B∪C of disjoint nonempty sets, family of bipartitions no 4-partition all three pairings

mode:
extended
````

### TOOL CALL WebSearch  2026-12-27T20:09:29

````
query:
near-minimum cuts signed weights number of cuts less than 4/3 minimum cut negative edge weights upper bound 2^{n-2}

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:09:29

````
query:
maximum degeneracy first excited state QUBO Ising unique ground state arbitrary couplings upper bound number of second-lowest energy configurations theorem 2026

mode:
extended
````

### TOOL RESULT  2026-12-27T20:09:33

````
Web search results for query: "near-minimum cuts signed weights number of cuts less than 4/3 minimum cut negative edge weights upper bound 2^{n-2}"

Links: [{"title":"lincut journal","url":"https://people.csail.mit.edu/karger/Papers/lincut-journal.pdf"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10428774"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cs/9812007"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2401.05627.pdf"},{"title":"people.csail.mit.edu","url":"https://people.csail.mit.edu/karger/Papers/lincut.pdf"},{"title":"Goemans 2001 ApproximateEdgeSplitting","url":"https://klein.mit.edu/~goemans/PAPERS/Goemans-2001-ApproximateEdgeSplitting.pdf"},{"title":"Minimum Cuts in Near-Linear Time","url":"https://ar5iv.labs.arxiv.org/html/cs/9812007"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2401.05627v1"},{"title":"www.cs.mcgill.ca","url":"https://www.cs.mcgill.ca/~mohit/publications/tsp.pdf"},{"title":"Sketching Cuts in Graphs and Hypergraphs","url":"https://arxiv.org/pdf/1409.2391"}]

The search turned up nothing that addresses signed weights with a 2^{n-2} bound, so the closest matches are for non-negative weights.

- **Negative weights are excluded in the standard setting.** Karger's near-linear-time paper requires non-negative edge weights, because optimizing with negative weights is NP-complete by a transformation from the maximum-cut problem.
- **Counting near-minimum cuts.** Karger's paper gives new bounds of Θ(n⌊2α⌋) on the number of cuts with value at most α times the minimum. A later paper says the number of α-approximate minimum cuts in a n-vertex connected graph is n^{O(α)}.
- **The 4/3 threshold.** Goemans and Ramakrishnan's structural result concerns (4/3 − ϵ)-approximate minimum cuts. A Goemans paper on edge splitting notes that Nagamochi, Nishimura, and Ibaraki showed there are at most (n choose 2) cuts of value strictly less than 4/3 times the minimum, which is the n²-type bound on cuts below 4/3 of the minimum.
- **Gap to your query.** Your 2^{n-2} figure doesn't appear in these results. The sources bound counts for non-negative weights, so a signed-weight version would need a separate source.


````

### TOOL RESULT  2026-12-27T20:09:34

````
Web search results for query: "extremal set theory maximum family of subsets with no three pairwise unions A∪B, A∪C, B∪C of disjoint nonempty sets, family of bipartitions no 4-partition all three pairings"

Links: [{"title":"arXiv:1403.0088v1 [math.CO] 1 Mar 2014 Union-intersecting set systems Gyula","url":"https://arxiv.org/pdf/1403.0088"},{"title":"Families in Which Disjoint Sets Have Large Union N. ALON\" AND P. FRANKLb","url":"https://web.math.princeton.edu/~nalon/PDFS/Publications/Families%20in%20which%20disjoint%20sets%20have%20large%20union.pdf"},{"title":"Partition-free families of sets","url":"https://arxiv.org/pdf/1706.00215"},{"title":"arXiv:1012.3127v6 [math.CO] 16 Mar 2011 Maximum union-free subfamilies Jacob","url":"https://arxiv.org/pdf/1012.3127"},{"title":"codex-wiki-md/extremal-set-theory.md at master · cirosantilli/codex-wiki-md · GitHub","url":"https://github.com/cirosantilli/codex-wiki-md/blob/master/extremal-set-theory.md"},{"title":"Stability and exact bounds in sum-intersection Erd\\H{o}s--Ko--Rado problems","url":"https://arxiv.org/pdf/2612.10302"},{"title":"Disjoint union","url":"https://en.wikipedia.org/wiki/Disjoint_union"},{"title":"Non-uniform pairwise cross $t$-intersecting families","url":"https://arxiv.org/pdf/2508.19725"},{"title":"Minimal Sets, Union-Closed Families, and Frankl's Conjecture","url":"https://scholarscompass.vcu.edu/cgi/viewcontent.cgi?article=8687&context=etd"},{"title":"arXiv:2409.08694v1 [math.CO] 13 Sep 2024 ON A GENERALIZATION OF A RESULT OF","url":"https://arxiv.org/pdf/2409.08694"}]

The search did not turn up a paper on the exact problem you describe (bipartitions, a 4-partition, and all three pairings). The closest match is the literature on partition-free families, which is the same kind of forbidden configuration.

- **Partition-free families (arXiv 1706.00215):** This paper defines m(n) as the maximum size of a family of subsets containing no two disjoint sets along with their union. It confirms Kleitman's conjecture for the cases n = 3m and n = 3m+2 and determines all extremal families. It also notes that unlike the case n = 3m+1, the extremal families are not unique.
- **Cross partition-free triples (same paper):** The paper defines three families as cross partition-free if no choice of one set from each family has one set equal to the disjoint union of the other two. This is the closest analogue to your "three pairwise unions" condition, though it asks for a choice from three different families rather than one family.
- **Union-free families (arXiv 1012.3127):** The analogous condition with ordinary unions is studied separately. Every family of m sets contains a union-free subfamily of size at least ⌊√4m + 1⌋−1, and this bound is tight.

I did not find anything on bipartitions or 4-partitions specifically. If you need that exact setting, a search on "partition-free" or "cross partition-free families" with Kleitman's conjecture would be the next step, or you could check the full text of 1706.00215 for generalisations.


````

### TOOL RESULT  2026-12-27T20:09:35

````
Web search results for query: "maximum degeneracy first excited state QUBO Ising unique ground state arbitrary couplings upper bound number of second-lowest energy configurations theorem 2026"

Links: [{"title":"On the hardness of quadratic unconstrained binary optimization problems V.","url":"https://arxiv.org/pdf/2206.11689"},{"title":"Penalty models for bitstrings of constant Hamming weight","url":"https://arxiv.org/pdf/1704.07290"},{"title":"Exact Combinatorial Density of States for the Critical 1D Ising Model","url":"https://doi.org/10.3390/e28070821"},{"title":"Exact Combinatorial Density of States for the Critical 1D Ising Model","url":"https://arxiv.org/pdf/2511.01646"},{"title":"Bounding first-order quantum phase transitions in adiabatic quantum computing","url":"https://arxiv.org/pdf/2301.13861"},{"title":"Bounding first-order quantum phase transitions in adiabatic quantum computing","url":"https://arxiv.org/html/2301.13861v2"},{"title":"Learning-Augmented QUBO for Time-Expanded Multi-Commodity Flow","url":"https://arxiv.org/pdf/2611.29711"},{"title":"Beyond Ground States: Physics-Inspired Optimization of Excited States of Classical Hamiltonians","url":"https://arxiv.org/pdf/2507.12394"},{"title":"Unstructured Randomness, Small Gaps and Localization","url":"https://arxiv.org/pdf/1010.0009"}]

I didn't find a 2026 theorem that bounds the number of second-lowest configurations for QUBO/Ising problems with a unique ground state. The results were related but not on point.

- **Degenerate first excited states in QUBOs:** A paper on hard QUBO instances reports 2SAT-derived QUBOs that have a unique ground state and a large number of degenerate first excited states, These 2SAT problems are special in the sense that they possess a unique ground state and a large number of degenerate, first excited states. It is an empirical study of specific instances, not a general upper bound.
- **Optimal spectral gap for Ising penalty models:** A paper on penalty models for constant-Hamming-weight bitstrings studies the spectral gap between ground and first excited states under coefficient bounds. It finds that, the spectral gap between the ground states and first excited states is maximal among all Hamiltonians with ground states M and given coefficient bounds. This is a gap-maximization result, not a bound on degeneracy.
- **Degeneracy in a specific Ising model:** A paper on the critical 1D Ising model gives closed-form degeneracies for the first excited state, showing that for a ring it is strictly proportional to the Fibonacci sequence. This is a specific model, not a general theorem.

For the exact theorem you describe, search arXiv directly for terms like "degeneracy of the first excited state" with "QUBO" or "Ising" and "unique ground state." A precise title or author would help narrow it down.


````

### TOOL CALL Bash  2026-12-27T20:09:44

````
command:
cd /WORK/PC-9010928; T=/TOOLS
mkdir -p dl/new; cd dl/new
A="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 60 -A "$A" -o goemans.pdf https://klein.mit.edu/~goemans/PAPERS/Goemans-2001-ApproximateEdgeSplitting.pdf
curl -sL -m 60 -A "$A" -o liens9218.pdf https://www.di.ens.fr/reports/1992/liens-92-18.A4.pdf
curl -sL -m 60 -A "$A" -o liens9317.pdf https://www.di.ens.fr/reports/1993/liens-93-17.A4.pdf
curl -sL -m 60 -A "$A" -o liens951.pdf https://www.di.ens.fr/reports/1995/liens-95-1.A4.pdf
for f in goemans liens9218 liens9317 liens951; do pdftotext $f.pdf $f.txt 2>&1|head -2; wc -w $f.txt; head -5 $f.txt|cut -c1-200; done
grep -n -i -A3 "4/3\|Nagamochi" goemans.txt | cut -c1-300 | head -50
grep -n -i "number of roots\|exactly one cut\|at most 3\|number of cuts\|by one cut" liens*.txt | cut -c1-250 | head
cd ../..
python3 -I $T/read_paper.py 1706.00215 | cut -c1-900 | head -12
python3 -I $T/read_paper.py 1706.00215 --grep "partition-free" | cut -c1-500 | head -14
python3 -I $T/list_citing.py 2211.01934 --grep degenera,conjectur 2>&1 | cut -c1-250 | tail -15
````

### TOOL CALL WebSearch  2026-12-27T20:09:45

````
query:
Nagamochi Nishimura Ibaraki "Computing all small cuts in an undirected network" number of cuts less than 4/3 times minimum at most n choose 2

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:09:46

````
query:
doctoral thesis quantum thermometry spin network star model degeneracy first excited level maximal conjecture proved github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-27T20:09:51

````
/bin/bash: line 21: pdftotext: command not found
wc: goemans.txt: No such file or directory
head: cannot open 'goemans.txt' for reading: No such file or directory
/bin/bash: line 21: pdftotext: command not found
wc: liens9218.txt: No such file or directory
head: cannot open 'liens9218.txt' for reading: No such file or directory
/bin/bash: line 21: pdftotext: command not found
wc: liens9317.txt: No such file or directory
head: cannot open 'liens9317.txt' for reading: No such file or directory
/bin/bash: line 21: pdftotext: command not found
wc: liens951.txt: No such file or directory
head: cannot open 'liens951.txt' for reading: No such file or directory
grep: goemans.txt: No such file or directory
grep: liens*.txt: No such file or directory
cache file: /PAPERS/1706.00215.txt (1270 lines)
# Partition-free families of sets

arXiv:1706.00215 (fetched 2026-12-27)

## Abstract

Let $m(n)$ denote the maximum size of a family of subsets which does not contain two disjoint sets along with their union. In 1968 Kleitman proved that $m(n) = {n\choose m+1}+\ldots +{n\choose 2m+1}$ if $n=3m+1$. Confirming the conjecture of Kleitman, we establish the same equality for the cases $n=3m$ and $n=3m+2$, and also determine all extremal families. Unlike the case $n=3m+1$, the extremal families are not unique. This is a plausible reason behind the relative difficulty of our proofs. We completely settle the case of several families as well.

Full text source: arxiv html

section headings:
    1: # Partition-free families of sets
   11: # Partition-free families of sets
   36: The family ${\mathcal{F}}\subset 2^{[n]}$ is called partition-free if there are no $F_{0},F_{1},F_{2}\in{\mathcal{F}}$ satisfying $F_{1}\cap F_{2}=\emptyset$ and $F_{0}=F_{1}\cup F_{2}$. How large can $|{\mathcal{F}}|$ be?
   43: Suppose that $n=3m+1$ for some positive integer $m$. Let ${\mathcal{F}}\subset 2^{[n]}$ be partition-free. Then
   50: It is evident that $\mathcal{K}(n)$ is partition-free. This shows that ( 1 ) is best possible.
   57: Example 2. Let ${\mathcal{F}}\subset 2^{[n]}$ be partition-free and define ${\mathcal{F}}^{d}:=\{F\subset[n+1]:F\cap[n]\in{\mathcal{F}}\}.$
   58: It is easy to see that ${\mathcal{F}}^{d}$ is partition-free and satisfies $|{\mathcal{F}}^{d}|=2|{\mathcal{F}}|$. We call ${\mathcal{F}}^{d}$ the double of ${\mathcal{F}}$.
   72: Since ${3m-1\choose m-1}={3m-1\choose 2m}$, one has $|\tilde{\mathcal{K}}_{x}(3m)|=|\mathcal{K}(3m)|.$ It can be checked easily that $\tilde{\mathcal{K}}(n)$ is partition-free.
   76: Suppose that $m\geq 6$ and $n=3m+2$ or $n=3m$. If ${\mathcal{F}}\subset 2^{[n]}$ is partition-free, then ( 1 ) holds. Moreover, for $n=3m+2$ the equality in ( 1 ) is possible (up to the permutation of the ground set) only when ${\mathcal{F}}=\mathcal{K}(3m+2)$ or ${\mathcal{F}}=\mathcal{K}(3m+1)^{d}
   82: Three families $\mathcal{F}_{1},\mathcal{F}_{2},\mathcal{F}_{3}\subset 2^{[n]}$ are called cross partition-free , if there is no possible choice of $A\in\mathcal{F}_{1}$, $B\in\mathcal{F}_{2}$, $C\in\mathcal{F}_{3}$ such that one of those sets is equal to the disjoint union of the other two.
   88: Suppose that $\mathcal{F}_{1},\mathcal{F}_{2},\mathcal{F}_{3}\subset 2^{[n]}$ are cross partition-free, $n=3m+1$ or $n=3m+2,m\geq 6$. Then
  124: It is easy to check that ${\mathcal{A}},{\mathcal{B}},\mathcal{C}$ are cross partition-free. Using ${3m\choose m}=\frac{2m+1}{m}{3m\choose 2m+1}$, it follows that
  130: Suppose that ${\mathcal{F}}_{1},{\mathcal{F}}_{2},{\mathcal{F}}_{3}\subset 2^{[n]}$ are cross partition-free, $n=3m\geq 18$. Then
  138: It is natural to extend the notion of partition-free to more sets. Let $r\geq 2$ be an integer. A family ${\mathcal{F}}\subset 2^{[n]}$ said to be $r$-partition-free if there are no pairwise disjoint members $F_{1},\ldots,F_{r}\in{\mathcal{F}}$ such that $F_{1}\cup\ldots\cup F_{r}\in{\mathcal{F}}$ a
== public issues that name 2211.01934: 1
  #11030 2026-12-27  [PC-91061] Solut
[... 178 more characters cut ...]
````

### TOOL RESULT  2026-12-27T20:09:56

````
Web search results for query: "doctoral thesis quantum thermometry spin network star model degeneracy first excited level maximal conjecture proved github.io OR zenodo"

Links: [{"title":"iopscience.iop.org","url":"https://iopscience.iop.org/article/10.1088/2058-9565/ad37d3"},{"title":"Optimal Thermometers with Spin Networks","url":"https://arxiv.org/pdf/2211.01934"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2211.01934"},{"title":"Configuration-dependent precision in magnetometry and thermometry using multi-qubit quantum sensors","url":"https://ar5iv.arxiv.org/html/2505.22395"},{"title":"refubium.fu-berlin.de","url":"https://refubium.fu-berlin.de/handle/fub188/45379?show=full"},{"title":"uab.cat","url":"https://ddd.uab.cat/pub/tesis/2017/hdl_10803_405328/mome1de1.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2211.01934v1"},{"title":"Quantum thermometry with k-local Hamiltonians","url":"https://arxiv.org/pdf/2611.18327"},{"title":"Scientific article","url":"https://archive-ouverte.unige.ch/unige:188579"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/199344537.pdf"}]

I didn't find the specific doctoral thesis you described, and none of the results came from github.io or Zenodo. The closest matches are papers on the Star model, a spin-network thermometer.

- **Optimal Thermometers with Spin Networks (Abiuso et al.)**: This is the main source for the Star model. It was published in Quantum Science and Technology in 2024 and is also on arXiv. The authors report a spin-network architecture that provides the highest heat capacity for Hamiltonians of the form (3) when , and can reach the mathematical bound (2) in the large N limit. Their arXiv version notes that the extensive scaling of standard models, such as the 1D Ising chain is much weaker than the quadratic scaling of the optimal architectures.
- **k-local Star model (arXiv 2611.18327)**: This paper generalizes the Star model to k-local Hamiltonians, with k-1 central spins and n-k+1 satellite spins. It is the closest match to your query, but I did not see the first-excited-level degeneracy or the conjecture you mention in the excerpts returned.
- **Mehboudi's 2017 PhD thesis (Universitat Autònoma de Barcelona)**: This thesis covers quantum thermometry in open systems. It is a thesis, but it does not appear to involve the Star model.

To find the thesis you have in mind, I would search for the conjecture by name or for "Star model" with "PhD thesis" on Zenodo or a university repository directly.


````

### TOOL RESULT  2026-12-27T20:09:56

````
Web search results for query: "Nagamochi Nishimura Ibaraki "Computing all small cuts in an undirected network" number of cuts less than 4/3 times minimum at most n choose 2"

Links: [{"title":"dblp.dagstuhl.de","url":"https://dblp.dagstuhl.de/rec/journals/siamdm/NagamochiNI97.html"},{"title":"dblp1.uni-trier.de","url":"https://dblp1.uni-trier.de/rec/journals/siamdm/NagamochiNI97.html"},{"title":"dblp1.uni-trier.de","url":"https://dblp1.uni-trier.de/rec/conf/isaac/NagamochiNI94.html"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1241-17.pdf"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/%7Ekyodo/kokyuroku/contents/pdf/0833-13.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2002.06948v1.pdf"},{"title":"Computing All Small Cuts in an Undirected Network","url":"https://www.bohrium.com/paper-details/computing-all-small-cuts-in-an-undirected-network/812399843254206464-1034"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cs/9812007"},{"title":"lincut journal","url":"https://people.csail.mit.edu/karger/Papers/lincut-journal.pdf"},{"title":"Algorithm Engineering for Cut Problems","url":"https://arxiv.org/pdf/2108.04566"}]

The search confirmed the bibliographic details but did not return the paper's abstract or any statement of the 4/3 bound, so I could not verify that claim.

- **Publication:** Hiroshi Nagamochi, Kazuhiro Nishimura, Toshihide Ibaraki (1997) wrote "Computing All Small Cuts in an Undirected Network," which appeared in SIAM J. Discret. Math. 10(3): 469-481 (1997). An earlier version, "Computing All Small Cuts in Undirected Networks," was presented at ISAAC 1994: 190-198.
- **Context:** A survey-style source notes that the algorithm of Nagamochi, Ono and Ibaraki is a related minimum-cut method, and that the contraction process only needs to ensure that the contracted graph contains all cuts having a value strictly smaller than λ. This is background on the family of algorithms, not the 4/3 result.
- **Unverified:** Nothing in these results states that the number of cuts below 4/3 times the minimum is at most n choose 2. My recollection is that a bound of this form appears in the 1997 paper, but please confirm it against the paper itself (the SIAM DOI is 10.1137/s0895480194271323, per the Bohrium listing) before relying on it.


````

## ASSISTANT  2026-12-27T20:09:59

No earlier proof has turned up. No PDF text tool is on the PATH, so I'll try a Python library to check the Goemans statement and look through the Deza–Laurent reports.

### TOOL CALL Bash  2026-12-27T20:10:03

````
command:
cd /WORK/PC-9010928; ls -la dl/new; which mutool gs qpdf; for p in python3 /TOOLS/python3; do for m in fitz pypdf PyPDF2 pdfminer pdfplumber; do $p -I -c "import $m;print('$p','$m')" 2>/dev/null; done; done
cat > runs/pdf.py <<'E'
import sys
try:
    import fitz
    d=fitz.open(sys.argv[1]); t=['[p%d]\n'%(i+1)+p.get_text() for i,p in enumerate(d)]
except ImportError:
    try: from pypdf import PdfReader
    except ImportError: from PyPDF2 import PdfReader
    t=['[p%d]\n'%(i+1)+(p.extract_text() or '') for i,p in enumerate(PdfReader(sys.argv[1]).pages)]
open(sys.argv[2],'w').write('\n'.join(t))
E
P=/TOOLS/python3
for f in goemans liens9218 liens9317 liens951; do ($P -I runs/pdf.py dl/new/$f.pdf dl/new/$f.txt || python3 -I runs/pdf.py dl/new/$f.pdf dl/new/$f.txt) 2>&1 | tail -1; wc -w dl/new/$f.txt; done
cd dl/new; grep -n -i -B2 -A4 "Nishimura" goemans.txt | cut -c1-250 | head -50
grep -n -i "number of roots\|exactly one cut\|at most 3\|by one cut\|violated by" liens*.txt | cut -c1-250 | head
````

### TOOL RESULT  2026-12-27T20:10:03

````
total 1252
drwxrwxr-x 2 user user   4096 Dec 27 20:09 .
drwxrwxr-x 7 user user   4096 Dec 27 20:09 ..
-rw-rw-r-- 1 user user 498910 Dec 27 20:09 liens9218.pdf
-rw-rw-r-- 1 user user 530915 Dec 27 20:09 liens9317.pdf
-rw-rw-r-- 1 user user 240222 Dec 27 20:09 liens951.pdf
/usr/bin/gs
ModuleNotFoundError: No module named 'PyPDF2'
wc: dl/new/goemans.txt: No such file or directory
ModuleNotFoundError: No module named 'PyPDF2'
wc: dl/new/liens9218.txt: No such file or directory
ModuleNotFoundError: No module named 'PyPDF2'
wc: dl/new/liens9317.txt: No such file or directory
ModuleNotFoundError: No module named 'PyPDF2'
wc: dl/new/liens951.txt: No such file or directory
grep: goemans.txt: No such file or directory
grep: liens*.txt: No such file or directory
````

### TOOL CALL WebFetch  2026-12-27T20:10:04

````
url:
https://people.csail.mit.edu/karger/Papers/lincut-journal.pdf

prompt:
What does the paper state about the number of cuts of value at most alpha times the minimum cut, and about nonnegative edge weights? Quote exact statements with section numbers.
````

### TOOL RESULT  2026-12-27T20:10:12

````
I can't find the statements you're asking about. The content you pasted is raw, compressed PDF data (FlateDecode streams), not readable text, and it's also truncated partway through. I can't decompress it, so I can't tell what the paper says about cuts of value at most alpha times the minimum cut, or about nonnegative edge weights, and I won't guess at quotes or section numbers.

To get an answer, you could:
- Paste the extracted text of the relevant sections (for example, copied from the PDF or a text-extraction tool).
- Share the paper's abstract or the theorem and lemma statements you're interested in.
- Provide a link to an HTML or arXiv version of the paper, if you have one.

[Binary content (application/pdf, 311.8KB) also saved to [agent-state path redacted]
````

### TOOL CALL Bash  2026-12-27T20:10:19

````
command:
cd /WORK/PC-9010928; T=/TOOLS; A="Mozilla/5.0 (compatible; generic-research-client)"
curl -sSL -m 60 -A "$A" -o dl/new/goemans.pdf https://klein.mit.edu/~goemans/PAPERS/Goemans-2001-ApproximateEdgeSplitting.pdf 2>&1 | tail -1
[ -s dl/new/goemans.pdf ] || curl -sSL -m 60 -A "$A" -o dl/new/goemans.pdf https://math.mit.edu/~goemans/PAPERS/Goemans-2001-ApproximateEdgeSplitting.pdf 2>&1 | tail -1
cp [agent-state path redacted] dl/new/karger.pdf
cd dl/new; for f in *.pdf; do gs -dSAFER -q -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=${f%.pdf}.txt $f 2>/dev/null; wc -w ${f%.pdf}.txt; done
grep -n -i -B2 -A5 "Nishimura" goemans.txt | cut -c1-220 | head -40
grep -n -i "nonnegative\|non-negative\|n2α\|α times\|α-minimum" karger.txt | cut -c1-220 | head -14
grep -n -i "number of roots\|exactly one cut\|at most 3\|by one cut\|violated by" liens*.txt | cut -c1-220 | head
cd ../..; for q in 2401.05627 2002.06948; do python3 -I $T/read_paper.py $q | sed -n 2,3p | cut -c1-200; python3 -I $T/read_paper.py $q --grep "4/3" | cut -c1-400 | head -5; done
````

### TOOL CALL WebSearch  2026-12-27T20:10:20

````
query:
"4/3" times minimum cut "at most" "n choose 2" near-minimum cuts Nagamochi Nishimura Ibaraki polygon representation Benczúr Goemans arXiv

mode:
standard
````

### TOOL RESULT  2026-12-27T20:10:47

````
how to fix it, please visit the web page mentioned above.
1807 goemans.txt
14230 karger.txt
29528 liens9218.txt
26477 liens9317.txt
7387 liens951.txt
23-                    the vertices in V (using Lov´asz’s splitting-oﬀ result). For extensions of this result,
24-                    see [2] and the survey [3]. As another (less algorithmic) illustration of the use of
25:                    edge splitting, Nagamochi, Nishimura, and Ibaraki [7] have shown inductively using
26-                                                                
27-                    edge splitting that there are at most n cuts of value strictly less than 4/3 times the
28-                                                                2
29-                    minimum cut value in any undirected graph on n vertices. (See [4] for a sketch of a
30-                    more direct proof.)
--
163-                         2     2k
164-                   O(nm +n m), where n is the number of vertices and m is the number of edges,
165:                   and then check which pairs are admissible. For k =4/3, Nagamochi, Nishimura,
166-                   and Ibaraki [7] show that all these cuts can in fact be enumerated in time O(m2n +
167-                   mn2logn).
168-                        APPROXIMATEEDGESPLITTING      141
169-                             REFERENCES
170-                  ´
--
183-          [6] W. Mader, A reduction method for edge connectivity in graphs, Ann. Discrete Math., 3 (1978),
184-              pp. 145–164.
185:          [7] H. Nagamochi, K. Nishimura, and T. Ibaraki, Computing all small cuts in an undirected
186-              network, SIAM J. Discrete Math., 10 (1997), pp. 469–481.
grep: karger.txt: binary file matches
# Deterministic Near-Linear Time Minimum Cut in Weighted Graphs

# Finding All Global Minimum Cuts In Practice
````

### TOOL RESULT  2026-12-27T20:10:53

````
Web search results for query: ""4/3" times minimum cut "at most" "n choose 2" near-minimum cuts Nagamochi Nishimura Ibaraki polygon representation Benczúr Goemans arXiv"

Links: [{"title":"Sharp Bounds on the Number of Small Cuts","url":"https://arxiv.org/pdf/2609.10255"},{"title":"Minimum Cuts in Near-Linear Time","url":"https://ar5iv.labs.arxiv.org/html/cs/9812007"},{"title":"lincut journal","url":"https://people.csail.mit.edu/karger/Papers/lincut-journal.pdf"},{"title":"Sketching Cuts in Graphs and Hypergraphs","url":"https://arxiv.org/pdf/1409.2391"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cs/9812007"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2401.05627.pdf"},{"title":"Computer Science > Data Structures and Algorithms","url":"https://arxiv.org/abs/cs/9812007"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2401.05627v1"},{"title":"people.csail.mit.edu","url":"https://people.csail.mit.edu/karger/Papers/lincut.pdf"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/1810.03865v1"}]

The search confirmed the core result but did not turn up the Benczúr–Goemans or polygon-representation material.

- **The 4/3 result:** A 2026 arXiv paper says that for cuts of cost strictly below α·λ₂, Nagamochi, Nishimura and Ibaraki [10] proved the bound $\binom{n}{2}$ at $\alpha = 4/3$, and Henzinger and Williamson [4] extended the quadratic bound $O(n^2)$ to $\alpha = 3/2$.
- **Half-integer open question:** The same paper says for k=2, this resolves the conjecture of Henzinger and Williamson [4] and the open question of Karger [7, Section 3.2] on the number of cuts of cost strictly below αλ₂ for half-integers α>1.
- **Karger's general bounds:** Karger's near-linear-time paper gives a new data structure that represents all minimum and near-minimum cuts, and it states the count of cuts with value at most α times the minimum is Θ(n^⌊2α⌋) for a graph, so the bound is tight for half-integral α (the 4/3 case falls under the general O(n^2α) bound). The 4/3 and tight-bound details are in the 2026 paper and Karger's paper; I did not see the exact wording of the Karger bound in the excerpt.
- **Gaps:** None of the results I retrieved covered the Benczúr–Goemans polygon representation, so that part of your query is unverified. The arXiv 2026 paper (arxiv.org/pdf/2609.10255) is the most direct source for the 4/3 bound and the n choose 2 count; I'd check its reference list for Benczúr–Goemans.


````

### TOOL CALL Bash  2026-12-27T20:12:34

````
command:
cd /WORK/PC-9010928; T=/TOOLS
python3 -I $T/read_paper.py 2609.10255 | cut -c1-900 | head -20
python3 -I $T/read_paper.py 2609.10255 --grep "negative" | cut -c1-300 | head -8
python3 -I $T/read_paper.py 2609.10255 --grep "4/3" | cut -c1-500 | head -6
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: star thermometers maximise the first excited multiplicity.
Run: python3 -I verify.py   (Python 3 with mpmath, one core, about a minute)

The theorems for all N rest on the written proof in proof.md. This program tests them:
exhaustively for small N, exactly on constructed and random Hamiltonians for larger N.
All counting uses integers. Energies come directly from h and J, not from cuts, in claims 2, 3 and 4.
"""
import itertools, random, sys, time
from fractions import Fraction as Fr
from mpmath import iv, mp

T0 = time.time()
RNG = random.Random(20261227)
RESULT = {}

def bound(N):
    return 2 ** (N - 1) + N - 1

def say(*a):
    print(*a, flush=True)

# ---------------------------------------------------------------- cuts of {0..n-1}, stored as the side without vertex n-1
def canon(S, n):
    full = (1 << n) - 1
    return full ^ S if (S >> (n - 1)) & 1 else S

def crossing(S, U, n):
    full = (1 << n) - 1
    return bool(S & U) and bool(S & ~U) and bool(U & ~S) and bool(full & ~(S | U))

def star_family(n, a, b):
    out = set()
    for S in range(1, 1 << (n - 1)):
        if ((S >> a) ^ (S >> b)) & 1:
            out.add(S)
    for x in range(n):
        out.add(canon(1 << x, n))
    return frozenset(out)

def forbidden_triples(n):
    """all {cut(P1+P2), cut(P1+P3), cut(P2+P3)} over partitions into four nonempty parts, by direct colouring"""
    out = set()
    for col in itertools.product(range(4), repeat=n):
        if len(set(col)) == 4:
            P = [sum(1 << v for v in range(n) if col[v] == c) for c in range(4)]
            out.add(tuple(sorted(canon(P[x] | P[y], n) for x, y in ((0, 1), (0, 2), (1, 2)))))
    return sorted(out)

def hitting_sets(triples, size):
    """all sets of at most `size` cuts that meet every triple and are produced by branching.
    Every hitting set of at most `size` cuts contains one of the listed sets."""
    out = []
    masks = [(t, (1 << t[0]) | (1 << t[1]) | (1 << t[2])) for t in triples]
    def rec(H, banned, left, start):
        for idx in range(start, len(masks)):
            t, m = masks[idx]
            if not m & H:
                if left == 0:
                    return
                b = banned
                for x in t:
                    if not (b >> x) & 1:
                        rec(H | (1 << x), b, left - 1, idx + 1)
                        b |= 1 << x
                return
        out.append(H)
    rec(0, 0, size, 0)
    return out

def greedy_family(n, order):
    F, bad = [], set()
    for S in order:
        if S in bad:
            continue
        for U in F:
            if crossing(S, U, n):
                bad.add(canon(S ^ U, n))
        F.append(S)
    return F

def claim1():
    ok = True
    for n in range(3, 7):
        tr = forbidden_triples(n)
        total, g = 2 ** (n - 1) - 1, 2 ** (n - 2) + n - 2
        m = total - g
        smaller = hitting_sets(tr, m - 1) if m > 0 else []
        fams = {frozenset(S for S in range(1, 2 ** (n - 1)) if not (H >> S) & 1) for H in hitting_sets(tr, m)}
        stars = {star_family(n, a, b) for a, b in itertools.combinations(range(n), 2)}
        good = not smaller and fams == stars and all(len(f) == g for f in fams)
        ok &= good
        say(f"  n={n}: {len(tr)} forbidden triples, no family above {g}: {not smaller}, "
            f"families of size {g}: {len(fams)}, all are star families: {fams == stars}")
    for n in range(4, 9):                       # inequalities of the induction step, on random maximal families
        g, full = 2 ** (n - 2) + n - 2, (1 << n) - 1
        st = {star_family(n, a, b) for a, b in itertools.combinations(range(n), 2)}
        base = sorted(star_family(n, 0, 1))
        best, eq = 0, 0
        trials = {4: 60, 5: 200, 6: 200, 7: 120, 8: 40}[n]
        for t in range(trials):
            order = list(range(1, 1 << (n - 1)))
            RNG.shuffle(order)
            if t % 2:
                order = RNG.sample(base, RNG.randint(1, len(base))) + order
                order = list(dict.fromkeys(order))
            F = greedy_family(n, order)
            k, U = min((bin(U).count("1"), U) for S in F for U in (S, full ^ S) if bin(U).count("1") > 1)
            split = sum(1 for S in F if S & U and U & ~S)
            ok &= split <= 2 ** (n - 2) - 2 ** (n - k - 1) + (k == 2)
            ok &= len(F) - split <= 2 ** (n - k - 1) + n - k - 1
            ok &= len(F) <= g and (len(F) < g or frozenset(F) in st)
            best = max(best, len(F)); eq += len(F) == g
        say(f"  n={n}: {trials} random maximal families, largest {best}, bound {g}, attained {eq} times")
    for n in range(4, 9):                       # control: a star family with any extra cut contains a forbidden triple
        S0 = star_family(n, 0, 1)
        for X in range(1, 1 << (n - 1)):
            if X not in S0:
                ok &= any(crossing(X, U, n) and canon(X ^ U, n) in S0 for U in S0)
        ok &= not any(crossing(X, U, n) and canon(X ^ U, n) in S0 for X in S0 for U in S0)
    say("  control: each star family is valid and every extra cut breaks it, n=4..8")
    return ok

# ---------------------------------------------------------------- spin Hamiltonians, energies straight from h and J
def energies(N, h, J, K3=None):
    out = []
    for s in itertools.product((1, -1), repeat=N):
        e = sum(h[i] * s[i] for i in range(N))
        for (i, j), v in J.items():
            e += v * s[i] * s[j]
        if K3:
            for (i, j, k), v in K3.items():
                e += v * s[i] * s[j] * s[k]
        out.append(e)
    return out

def levels(E):
    """number of ground states, gap, g_1, number strictly below E0+4/3 gap (excited), number up to and including it"""
    E0 = min(E)
    ex = [e - E0 for e in E if e > E0]
    if not ex:
        return len(E), 0, 0, 0, 0
    D = min(ex)
    return (len(E) - len(ex), D, ex.count(D), sum(1 for x in ex if 3 * x < 4 * D), sum(1 for x in ex if 3 * x <= 4 * D))

def abiuso(N, b=1):
    return [b * (N - 3)] + [b] * (N - 1), {(0, i): b for i in range(1, N)}

def from_weights(N, w, s0):
    """vertices 0..N-1 are spins, N is the ghost spin. h, J scaled by 2 so that E-E0 = 2 * cut weight... kept integral"""
    h = [0] * N
    J = {}
    for (i, j), v in w.items():
        if v == 0:
            continue
        i, j = min(i, j), max(i, j)
        if j == N:
            h[i] -= v * s0[i]
        else:
            J[(i, j)] = -v * s0[i] * s0[j]
    return h, J

def star_weights(n, a, b, unit=1):
    """units: gap = 2*unit in cut value"""
    w = {}
    for x in range(n):
        if x not in (a, b):
            w[(min(x, a), max(x, a))] = unit
            w[(min(x, b), max(x, b))] = unit
    w[(min(a, b), max(a, b))] = (4 - n) * unit
    return w

def sharp_weights(n, a, b, l1, l2):
    """gap = 6 in cut value. n + m bookkeeping: m = n-4 further leaves"""
    w = {tuple(sorted(e)): 2 for e in itertools.combinations((a, b, l1, l2), 2)}
    for x in range(n):
        if x not in (a, b, l1, l2):
            w[tuple(sorted((x, a)))] = 3
            w[tuple(sorted((x, b)))] = 3
    w[tuple(sorted((a, b)))] = 2 - 3 * (n - 4)
    return w

def claim2():
    ok = True
    row = []
    for N in range(2, 14):
        g0, D, g1, win, _ = levels(energies(N, *abiuso(N)))
        ok &= g0 == 1 and D == 4 and g1 == bound(N)
        row.append(g1)
    say("  star of Abiuso et al., N=2..13, g_1 =", row)
    # exhaustive small grids, original variables
    for N, vals in ((2, range(-6, 7)), (3, range(-3, 4))):
        pairs = list(itertools.combinations(range(N), 2))
        cnt = uniq = 0; mx = 0
        for c in itertools.product(vals, repeat=N + len(pairs)):
            g0, D, g1, win, _ = levels(energies(N, c[:N], dict(zip(pairs, c[N:]))))
            cnt += 1
            if g0 == 1:
                uniq += 1; mx = max(mx, g1); ok &= g1 <= bound(N)
        ok &= mx == bound(N)
        say(f"  N={N}: all {cnt} integer Hamiltonians with coefficients {vals[0]}..{vals[-1]}, {uniq} with one ground state, max g_1 = {mx}")
    # controls
    g0, D, g1, *_ = levels(energies(4, [-1, -1, 0, 0], {(0, 1): -1}))
    c1 = g0 == 4 and g1 == 12 and g1 > bound(4)
    g0b, _, g1b, *_ = levels(energies(3, [-1] * 3, {p: -1 for p in itertools.combinations(range(3), 2)}, {(0, 1, 2): -1}))
    c2 = g0b == 1 and g1b == 7 and g1b > bound(3)
    c3 = not (levels(energies(6, *abiuso(6)))[2] <= bound(6) - 1)
    say(f"  controls: four ground states allow g_1=12 > 11 at N=4: {c1}. A three-spin term allows 7 > 6 at N=3: {c2}. Bound minus 1 fails: {c3}")
    return ok and c1 and c2 and c3

def random_instance(N):
    n = N + 1
    V = list(range(n)); RNG.shuffle(V)
    kind = RNG.randrange(5)
    pairs = list(itertools.combinations(range(n), 2))
    if kind == 0 or (kind == 1 and n < 4):
        w = {p: RNG.randint(-2, 4) for p in pairs}
    elif kind == 1:
        w = {p: 6 * v for p, v in sharp_weights(n, *V[:4]).items()}
    elif kind == 2:
        w = {p: 18 * v for p, v in star_weights(n, *V[:2]).items()}
    elif kind == 3:
        w = {p: 12 for p in pairs}
    else:
        w1 = star_weights(n, *V[:2]); w2 = star_weights(n, *V[1:3]); x = RNG.randint(1, 9)
        w = {p: 2 * (x * w1.get(p, 0) + (10 - x) * w2.get(p, 0)) for p in pairs}
    if kind and RNG.random() < .8:
        for p in RNG.sample(pairs, RNG.randint(1, len(pairs))):
            w[p] = w.get(p, 0) + RNG.choice((-3, -2, -1, 1, 2, 3))
    s0 = [RNG.choice((1, -1)) for _ in range(N)]
    return from_weights(N, w, s0)

def is_star(N, h, J, E):
    """reads the cut weights relative to the ground state from energies and compares with the star weights"""
    idx = min(range(len(E)), key=E.__getitem__)
    s = [1 - 2 * ((idx >> (N - 1 - i)) & 1) for i in range(N)]
    D = levels(E)[1]
    w = {(i, N): -2 * h[i] * s[i] for i in range(N)}
    w.update({p: 0 for p in itertools.combinations(range(N), 2)})
    for (i, j), v in J.items():
        w[(i, j)] = -2 * v * s[i] * s[j]
    for a, b in itertools.combinations(range(N + 1), 2):
        t = star_weights(N + 1, a, b)
        if all(2 * v == D * t.get(p, 0) for p, v in w.items()):
            return True
    return False

def claim3():
    ok = True
    for N, trials in ((2, 1500), (3, 1500), (4, 1500), (5, 1000), (6, 600), (7, 300), (8, 120)):
        uniq = att = more = 0; mxw = 0
        for _ in range(trials):
            h, J = random_instance(N)
            E = energies(N, h, J)
            g0, D, g1, win, _ = levels(E)
            if g0 != 1:
                continue
            uniq += 1
            ok &= win <= bound(N)
            mxw = max(mxw, win); att += win == bound(N); more += win > g1
            if g1 == bound(N):
                ok &= is_star(N, h, J, E)
        say(f"  N={N}: {uniq} random Hamiltonians with one ground state, largest number of states in the window {mxw}, bound {bound(N)}, "
            f"attained {att} times, window holds more than one level {more} times")
    row = []
    for N in range(3, 13):                      # the constant 4/3 cannot be replaced by a larger one
        V = list(range(N + 1)); RNG.shuffle(V)
        s0 = [RNG.choice((1, -1)) for _ in range(N)]
        g0, D, g1, win, closed = levels(energies(N, *from_weights(N, sharp_weights(N + 1, *V[:4]), s0)))
        ok &= g0 == 1 and win <= bound(N) and closed == bound(N) + 1
        row.append(closed - bound(N))
    say("  control: with the end point E_0+4/3 gap included the count is bound+1 for N=3..12, excess =", row)
    return ok

def rank(rows):
    rows = [[Fr(x) for x in r] for r in rows]; rk = 0
    for c in range(len(rows[0])):
        p = next((r for r in range(rk, len(rows)) if rows[r][c]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for r in range(rk + 1, len(rows)):
            if rows[r][c]:
                f = rows[r][c] / rows[rk][c]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[rk])]
        rk += 1
    return rk

def claim4():
    ok = True
    for N in range(2, 7):
        n = N + 1; pairs = list(itertools.combinations(range(n), 2)); seen = set()
        for a, b in pairs:
            F = star_family(n, a, b)
            R = [[((S >> i) ^ (S >> j)) & 1 for i, j in pairs] for S in F]
            ok &= rank(R) == len(pairs)          # the weights are determined by the star family
            sw = star_weights(n, a, b)
            for s0 in itertools.product((1, -1), repeat=N):
                h, J = from_weights(N, sw, s0)
                key = (tuple(h), tuple(sorted(J.items())))
                if key not in seen:
                    seen.add(key)
                    g0, D, g1, *_ = levels(energies(N, h, J))
                    ok &= g0 == 1 and g1 == bound(N) and D == 4
        expect = {2: 4, 3: 24}.get(N, 2 ** N * N * (N + 1) // 2)
        ok &= len(seen) == expect
        say(f"  N={N}: {len(seen)} maximising Hamiltonians at fixed gap (formula {expect}), each checked by enumeration")
    row = []
    for N in range(3, 12):                      # the two-centre form printed in proof.md
        h = [-1, -1] + [0] * (N - 2)
        J = {(0, 1): N - 3}
        for r in range(2, N):
            J[(0, r)] = J[(1, r)] = -1
        g0, D, g1, *_ = levels(energies(N, h, J))
        ok &= g0 == 1 and D == 4 and g1 == bound(N); row.append(g1)
    say("  two-centre star, N=3..11, g_1 =", row)
    J2 = {(0, i): 1 for i in range(1, 5)}
    ctl = levels(energies(5, [3] + [1] * 4, J2))[2] < bound(5)     # field (N-3)b replaced by 3b
    say("  control: a star with a wrong central field stays below the bound:", ctl)
    return ok and ctl

def claim5():
    iv.dps = 40; mp.dps = 40
    ok = True; n_inst = 0; closest = {}
    def ratio(E, D, x):
        """enclosure of F_T T^4 exp(D/T)/D^2 = Var(e) exp(x), e = (E-E0)/D, x = D/T"""
        E0 = min(E); cnt = {}
        for e in E:
            cnt[e - E0] = cnt.get(e - E0, 0) + 1
        Z = A = B = iv.mpf(0)
        for e, c in cnt.items():
            r = iv.mpf(e) / iv.mpf(D); p = c * iv.exp(-r * x)
            Z += p; A += p * r; B += p * r * r
        return (B / Z - (A / Z) ** 2) * iv.exp(x)
    def upper(N, x):
        return bound(N) + (2 ** (N - 1) - N) * (iv.mpf(16) / 9) * iv.exp(-x / 3)
    for N in range(2, 8):
        for t in range(120 if N < 6 else 50):
            h, J = random_instance(N) if t else abiuso(N)
            E = energies(N, h, J); g0, D, *_ = levels(E)
            if g0 != 1:
                continue
            for x in (iv.mpf(2), iv.mpf(3), iv.mpf(RNG.randint(4, 40))):
                ok &= bool(ratio(E, D, x).b <= upper(N, x).a); n_inst += 1
        E = energies(N, *abiuso(N))
        r = ratio(E, 4, iv.mpf(60))
        ok &= bool(r.a > bound(N) - Fr(1, 10 ** 6) and r.b < bound(N) + Fr(1, 10 ** 6))
    say(f"  {n_inst} pairs (Hamiltonian, temperature with T <= gap/2) satisfy the bound, interval arithmetic")
    say("  star at gap/T = 60: the ratio is within 1e-6 of 2^(N-1)+N-1 for N=2..7")
    E = energies(5, *abiuso(5))
    ctl = not bool(ratio(E, 4, iv.mpf(60)).b <= bound(5) - 1)
    say("  control: the bound with 2^(N-1)+N-2 as leading term fails for the star:", ctl)
    return ok and ctl

CLAIMS = [
    (1, claim1, "set theorem: exhaustive for n=3..6 vertices, induction step tested for n=4..8 (all n: proof.md)"),
    (2, claim2, "g_1 <= 2^(N-1)+N-1: exhaustive small grids, attained by the star for N=2..13 (all N: proof.md)"),
    (3, claim3, "window of width 4/3 gap: random tests N=2..8, constant 4/3 sharp for N=3..12 (all N: proof.md)"),
    (4, claim4, "maximisers: list and count checked for N=2..6 (completeness for all N: proof.md)"),
    (5, claim5, "Fisher information bound for T <= gap/2: interval tests N=2..7 (all N: proof.md)"),
]
if __name__ == "__main__":
    allok = True
    for k, f, text in CLAIMS:
        say(f"claim {k}")
        t = time.time(); r = bool(f()); allok &= r
        say(f"CLAIM {k}: {'PASS' if r else 'FAIL'}  {text}")
        print(f"  [{time.time() - t:.1f} s]", file=sys.stderr)
    say("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
E
cd out; time timeout 600 python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-260 check_output.txt
````

### TOOL RESULT  2026-12-27T20:12:38

````
cache file: /PAPERS/2609.10255.txt (734 lines)
# Sharp Bounds on the Number of Small Cuts

arXiv:2609.10255 (fetched 2026-12-27)

## Abstract

A $k$-cut of an undirected graph is a minimal edge set whose removal leaves at least $k$ connected components, and its cost is the sum of its edge costs. Write $\lambda_k$ for the minimum cost of a $k$-cut. For fixed $k\ge2$ and $\alpha\ge1$, we show that in any $n$-vertex graph with $n\ge k$ and nonnegative edge costs, the number of $k$-cuts of cost strictly below $\alpha\lambda_k$ is $O(n^{\lceil\alpha k\rceil-1})$. This implies an $O(n^{\lfloor\alpha k\rfloor})$ bound for $k$-cuts of cost at most $\alpha\lambda_k$, sharpening the $O(n^{\alpha k})$ bound of Gupta, Harris, Lee and Li. For $k=2$, our strict bound resolves a conjecture of Henzinger and Williamson and an open question of Karger. The exponent $\lceil\alpha k\rceil-1$ is optimal for $k$-cuts for every $k\ge2$ and $\alpha>1$.

Full text source: arxiv html

section headings:
   11: # Sharp Bounds on the Number of Small Cuts
   21: ###### Abstract
   30: ## 1 Introduction
   52: ###### Theorem 1.1
   65: #### Organization
   72: ## 2 Preliminaries and proof overview
   89: ###### Lemma 1
   93: ###### Proof
    7: A $k$-cut of an undirected graph is a minimal edge set whose removal leaves at least $k$ connected components, and its cost is the sum of its edge costs. Write $\lambda_k$ for the minimum cost of a $k$-cut. For fixed $k\ge2$ and $\alpha\ge1$, we show that in any $n$-vertex graph with $n\ge k$
   25: For fixed $k\geq 2$ and $\alpha\geq 1$, we show that in any $n$-vertex graph with $n\geq k$ and nonnegative edge costs, the number of $k$-cuts of cost strictly below $\alpha\lambda_{k}$ is $O(n^{\lceil\alpha k\rceil-1})$.
   55: In any $n$-vertex graph $G$ with $n\geq k$ and nonnegative edge costs, the number of distinct crossing edge sets of cost strictly below $\alpha\lambda_{k}(G)$ is $O(n^{\lceil\alpha k\rceil-1})$.
   74: Throughout, graphs $G=(V,E)$ are undirected and have nonnegative edge costs.
  126: There are nonnegative weights $y_{T}$ on the spanning trees of $G$ with $\sum_{T}y_{T}=\sigma(G)$ and $\sum_{T\ni e}y_{T}\leq c(e)$ for every edge $e$.
  494: Fix nonnegative integers $s,K,D$.
  514: Fix nonnegative integers $s,K,h,D$.
   35: For cuts of cost strictly below $\alpha\lambda_{2}$, Nagamochi, Nishimura and Ibaraki [ 10 ] proved the bound $\binom{n}{2}$ at $\alpha=4/3$, and Henzinger and Williamson [ 4 ] extended the quadratic bound $O(n^{2})$ to $\alpha=3/2$.
  [0.1 s]
  [0.8 s]
  [0.4 s]
  [0.2 s]
Traceback (most recent call last):
  File "/WORK/PC-9010928/out/verify.py", line 366, in <module>
    t = time.time(); r = bool(f()); allok &= r
                              ^^^
  File "/WORK/PC-9010928/out/verify.py", line 347, in claim5
    ok &= bool(r.a > bound(N) - Fr(1, 10 ** 6) and r.b < bound(N) + Fr(1, 10 ** 6))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: '>' not supported between instances of 'ivmpf' and 'Fraction'

real	0m1.590s
user	0m1.565s
sys	0m0.024s
exit 1
claim 1
  n=3: 0 forbidden triples, no family above 3: True, families of size 3: 1, all are star families: True
  n=4: 1 forbidden triples, no family above 6: True, families of size 6: 3, all are star families: True
  n=5: 10 forbidden triples, no family above 11: True, families of size 11: 10, all are star families: True
  n=6: 65 forbidden triples, no family above 20: True, families of size 20: 15, all are star families: True
  n=4: 60 random maximal families, largest 6, bound 6, attained 60 times
  n=5: 200 random maximal families, largest 11, bound 11, attained 172 times
  n=6: 200 random maximal families, largest 20, bound 20, attained 86 times
  n=7: 120 random maximal families, largest 37, bound 37, attained 38 times
  n=8: 40 random maximal families, largest 70, bound 70, attained 12 times
  control: each star family is valid and every extra cut breaks it, n=4..8
CLAIM 1: PASS  se
[... 2790 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:12:52

````
command:
cd /WORK/PC-9010928; cat > runs/fix.py <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("""        ok &= bool(r.a > bound(N) - Fr(1, 10 ** 6) and r.b < bound(N) + Fr(1, 10 ** 6))""",
"""        eps = iv.mpf(1) / 10 ** 6
        ok &= bool(r.a >= (bound(N) - eps).b) and bool(r.b <= (bound(N) + eps).a)""")
r("ctl = not bool(ratio(E, 4, iv.mpf(60)).b <= bound(5) - 1)","ctl = bool(ratio(E, 4, iv.mpf(60)).a > bound(5) - 1)")
r("((2, 1500), (3, 1500), (4, 1500), (5, 1000), (6, 600), (7, 300), (8, 120))","((2, 6000), (3, 9000), (4, 9000), (5, 6000), (6, 4000), (7, 2000), (8, 800))")
r("uniq = att = more = 0; mxw = 0","uniq = att = more = eq = 0; mxw = 0")
r("""                ok &= is_star(N, h, J, E)
""","""                eq += 1; ok &= is_star(N, h, J, E)
""")
r("""attained {att} times, window holds more than one level {more} times")""","""attained {att} times, window holds more than one level {more} times, g_1 = bound {eq} times and always a star")""")
r("{4: 60, 5: 200, 6: 200, 7: 120, 8: 40}","{4: 60, 5: 500, 6: 1000, 7: 500, 8: 150}")
r("so that E-E0 = 2 * cut weight... kept integral","by 2: E-E0 = 2 * cut weight, integers stay integers")
r("scaled by 2 by 2:","are minus the weights (gauged):")
r('"""gap = 6 in cut value. n + m bookkeeping: m = n-4 further leaves"""','"""units: gap = 6 in cut value. The other n-4 vertices are leaves"""')
open(p,'w').write(s)
E
python3 -I runs/fix.py; cd out; (time timeout 600 python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep -v "^$\|user\|sys"; grep -n "CLAIM\|random Ham\|interval\|1e-6\|control: the bound\|ALL" check_output.txt | cut -c1-330
````

### TOOL RESULT  2026-12-27T20:12:56

````
[0.2 s]
  [0.8 s]
  [2.2 s]
  [0.2 s]
  [0.7 s]
real	0m4.289s
exit 0
12:CLAIM 1: PASS  set theorem: exhaustive for n=3..6 vertices, induction step tested for n=4..8 (all n: proof.md)
18:CLAIM 2: PASS  g_1 <= 2^(N-1)+N-1: exhaustive small grids, attained by the star for N=2..13 (all N: proof.md)
20:  N=2: 5589 random Hamiltonians with one ground state, largest number of states in the window 3, bound 3, attained 3763 times, window holds more than one level 3062 times, g_1 = bound 802 times and always a star
21:  N=3: 8646 random Hamiltonians with one ground state, largest number of states in the window 6, bound 6, attained 2719 times, window holds more than one level 6179 times, g_1 = bound 377 times and always a star
22:  N=4: 8635 random Hamiltonians with one ground state, largest number of states in the window 11, bound 11, attained 1670 times, window holds more than one level 6115 times, g_1 = bound 350 times and always a star
23:  N=5: 5769 random Hamiltonians with one ground state, largest number of states in the window 20, bound 20, attained 754 times, window holds more than one level 4126 times, g_1 = bound 250 times and always a star
24:  N=6: 3832 random Hamiltonians with one ground state, largest number of states in the window 37, bound 37, attained 290 times, window holds more than one level 2763 times, g_1 = bound 127 times and always a star
25:  N=7: 1923 random Hamiltonians with one ground state, largest number of states in the window 70, bound 70, attained 145 times, window holds more than one level 1375 times, g_1 = bound 80 times and always a star
26:  N=8: 768 random Hamiltonians with one ground state, largest number of states in the window 135, bound 135, attained 46 times, window holds more than one level 520 times, g_1 = bound 36 times and always a star
28:CLAIM 3: PASS  window of width 4/3 gap: random tests N=2..8, constant 4/3 sharp for N=3..12 (all N: proof.md)
37:CLAIM 4: PASS  maximisers: list and count checked for N=2..6 (completeness for all N: proof.md)
39:  1632 pairs (Hamiltonian, temperature with T <= gap/2) satisfy the bound, interval arithmetic
40:  star at gap/T = 60: the ratio is within 1e-6 of 2^(N-1)+N-1 for N=2..7
41:  control: the bound with 2^(N-1)+N-2 as leading term fails for the star: True
42:CLAIM 5: PASS  Fisher information bound for T <= gap/2: interval tests N=2..7 (all N: proof.md)
43:ALL CLAIMS PASS
````

## ASSISTANT  2026-12-27T20:13:03

All five claims pass in about 4 seconds, and every instance that reached the bound was a star. Next I'll write the full proof and the other deliverables.

### TOOL CALL Bash  2026-12-27T20:14:07

````
command:
cd /WORK/PC-9010928; cat > out/proof.md <<'E'
# The star maximises the first excited multiplicity of a two-body Ising thermometer

## 0. Statement

Let N >= 2 and H = sum_i h_i Z_i + sum_{i<j} J_ij Z_i Z_j with arbitrary finite real coefficients. Let E(s) be the energy of the configuration s in {+1,-1}^N. Assume that exactly one configuration has the minimum energy E_0. Let E_1 be the smallest energy above E_0, let Delta = E_1 - E_0 > 0, and let g_1 be the number of configurations with energy E_1. Put

  G_N = 2^(N-1) + N - 1.

**Theorem A (the conjecture).** g_1 <= G_N for every N >= 2 and every such H. The star of Abiuso et al. has g_1 = G_N, so the bound is sharp for every N.

**Theorem B (a whole window of energies).** At most G_N configurations have energy in the interval [E_1, E_0 + (4/3) Delta). For every N >= 3 the constant 4/3 is the largest possible: there is an H with one ground state for which G_N + 1 configurations have energy in the closed interval [E_1, E_0 + (4/3) Delta].

**Theorem C (all maximisers).** g_1 = G_N holds exactly for the Hamiltonians of Section 5. For fixed Delta there are 4 of them for N = 2, 24 for N = 3, and 2^N N(N+1)/2 for N >= 4. For N >= 4 they form two classes that differ by more than spin flips and permutations of spins: the star of Abiuso et al. and a second star with two central spins.

**Theorem D (low-temperature Fisher information).** Let F_T = Var_T(H)/T^4 be the temperature Fisher information of the Gibbs state (k_B = 1). For every H as above and every T <= Delta/2,

  F_T <= (Delta^2/T^4) e^(-Delta/T) [ G_N + (2^(N-1) - N) (16/9) e^(-Delta/(3T)) ].

Hence, at fixed N and Delta, the supremum of F_T over all such H divided by (Delta^2/T^4) e^(-Delta/T) tends to G_N as T -> 0.

Theorem A follows from Theorem B, since the level E_1 lies in the window. Theorem B follows from a statement about families of cuts (Theorem 1), which uses no energies.

## 1. Cuts, and the statement about families

Let V be a finite set with n >= 2 elements. A cut is an unordered pair {S, V\S} with S nonempty and S != V. We write cut(S) for it, so cut(S) = cut(V\S). There are 2^(n-1) - 1 cuts. A cut splits a set U if both S∩U and U\S are nonempty. It separates a and b if it splits {a,b}. S+U is the symmetric difference. Two sets S and U cross if the four sets S∩U, S\U, U\S and V\(S∪U) are all nonempty. Crossing does not change when S or U is replaced by its complement.

**Definition.** A family F of cuts of V is *free* if S, U crossing with cut(S), cut(U) in F implies that cut(S+U) is not in F.

Equivalent form: there is no partition of V into four nonempty parts P1, P2, P3, P4 with cut(P1∪P2), cut(P1∪P3) and cut(P2∪P3) all in F. To see this, take P1 = S∩U, P2 = S\U, P3 = U\S and P4 = the rest. Then S = P1∪P2, U = P1∪P3 and S+U = P2∪P3. Conversely every four-part partition arises in this way.

**Star families.** For a != b in V let F_ab consist of all cuts that separate a and b, and of all cuts cut({x}) with x in V.

For n >= 3, |F_ab| = 2^(n-2) + n - 2. There are 2^(n-2) cuts that separate a and b, and cut({a}), cut({b}) are among them. The n - 2 cuts cut({x}) with x not in {a,b} do not separate a and b. They are different from each other: cut({x}) = cut({y}) with x != y needs n = 2.

F_ab is free. A set {x}, or its complement, crosses nothing. So crossing S, U with cuts in F_ab both separate a and b. Then S+U contains both or none of a and b. Since S and U cross, S+U contains the disjoint nonempty sets S\U and U\S, and its complement contains the disjoint nonempty sets S∩U and V\(S∪U). Both sides have at least two elements, so cut(S+U) is not in F_ab.

**Theorem 1.** A free family F of cuts of an n-element set, n >= 2, has |F| <= 2^(n-2) + n - 2.

**Theorem 2.** Let n >= 3. A free family with |F| = 2^(n-2) + n - 2 is a star family F_ab.

## 2. Proof of Theorem 1

Induction on n. For n = 2 there is one cut and the bound is 1.

Let n >= 3 and assume the theorem for smaller sets. If F is empty there is nothing to prove. Otherwise some set U satisfies

 (1) cut(U) in F, |U| >= 2, U != V,

because one side of every cut has at least two elements when n >= 3. Choose U with (1) and with the smallest size k = |U|. So 2 <= k <= n-1. Put W = V\U, which is nonempty.

*Cuts in F that do not split U.* Contract U to one new element u. This gives a set V' = W ∪ {u} with n' = n-k+1 elements, 2 <= n' < n. The cuts of V that do not split U correspond one to one to the cuts of V', together with nothing else. Let F' be the family of cuts of V' that come from F. A partition of V' into four nonempty parts lifts to such a partition of V, so F' is free. By induction

 (2) |F'| <= 2^(n-k-1) + n - k - 1.

*Cuts in F that split U.* Such a cut is cut(A∪B) with A a nonempty proper subset of U and B a subset of W. The pairs (A,B) and (U\A, W\B) give the same cut, and no other pair does. So there are (2^k - 2) 2^(n-k) / 2 = 2^(n-1) - 2^(n-k) of them. The map cut(S) -> cut(S+U) sends (A,B) to (U\A, B). It is well defined on cuts, it is an involution, and it has no fixed point, since U\A != A and since (U\A, B) = (U\A, W\B) would force W to be empty. So the splitting cuts fall into 2^(n-2) - 2^(n-k-1) pairs.

- Let B be neither empty nor W. Then S = A∪B and U cross, with the four parts A, B, U\A and W\B. Since cut(U) is in F and F is free, cut(S) and cut(S+U) are not both in F. The pair has at most one member in F.
- Let B be empty or B = W. Then the pair is {cut(A), cut(U\A)}. Suppose both are in F. The sets A and U\A are smaller than U, so by the choice of U neither has two or more elements. Hence |A| = |U\A| = 1 and k = 2. For k = 2 there is exactly one pair of this kind, {cut({i}), cut({j})} with U = {i,j}.

Let e = 1 if k = 2 and cut({i}), cut({j}) are both in F, and e = 0 otherwise. Then F has at most 2^(n-2) - 2^(n-k-1) + e splitting cuts. With (2),

 (3) |F| <= 2^(n-2) + n - k - 1 + e.

For k = 2 the right side is at most 2^(n-2) + n - 2. For k >= 3 we have e = 0 and the right side is at most 2^(n-2) + n - 4. QED.

## 3. Proof of Theorem 2

For n = 3 the family consists of all three cuts, and this is F_ab for every pair a, b.

Let n >= 4, |F| = 2^(n-2) + n - 2, and take U as in Section 2. Equality in (3) forces the following.

 (a) k = 2, U = {i,j}, and cut({i,j}), cut({i}), cut({j}) are in F.
 (b) F' is a free family of maximal size on V' = R ∪ {m}, where R = V\{i,j} and m is the contracted element. Here |R| = n-2 >= 2.
 (c) For every X ⊂ R with X != ∅ and X != R exactly one of cut(X∪{i}), cut(X∪{j}) is in F.

**n = 4.** Let R = {x,y}. V' has three elements and F' has three members, so cut({x}) and cut({y}) are in F as well as cut({i,j}). By (c) with X = {x} exactly one of cut({x,i}), cut({x,j}) is in F. Say cut({x,j}) is not (the other case is the same with i and j exchanged). Then F consists of the four cuts of single elements and of the two cuts cut({x,i}), cut({x,y}) = cut({i,j}). Both separate x and j. So F ⊂ F_xj, and the sizes agree, so F = F_xj.

**n >= 5.** Assume the theorem for n-1. So F' = F'_ab for two elements a, b of V'. For X ⊂ R with X != ∅, R let t(X) in {i,j} be the element with cut(X∪{t(X)}) in F. Two rules hold.

 (T1) t(R\X) != t(X). Indeed cut((R\X)∪{i}) = cut(X∪{j}) and cut((R\X)∪{j}) = cut(X∪{i}).

 (T2) Let Y ⊂ R with cut(Y) in F, X∩Y != ∅, Y not a subset of X, and X+Y != R. Then t(X+Y) != t(X). Proof: put t = t(X) and S = X∪{t}. Then S∩Y = X∩Y is nonempty, S\Y contains t, Y\S = Y\X is nonempty, and the other element of {i,j} is outside S∪Y. So S and Y cross and cut(S+Y) is not in F. Here S+Y = (X+Y)∪{t}. The set X+Y contains Y\X, so it is nonempty, and it is not R. So t(X+Y) is defined and is not t.

*Case A: m is one of a, b.* Say m = a, so b is in R. Every Y ⊂ R with b in Y gives a cut of V' that separates m and b, so cut(Y) is in F.

Claim: t(Z) != t(X) whenever b is in Z ⊂ R, Z != R, X ⊂ R is nonempty, b is not in X, and X is not a subset of Z. Proof: apply (T2) to X and Y = X+Z. Y contains b, so cut(Y) is in F. X∩Y = X\Z is nonempty. Y is not a subset of X since b is in Y. X+Y = Z != R.

Take Z = {b}, which is not R since |R| >= 3. No nonempty X without b is a subset of {b}. So t(X) != t({b}) for all nonempty X ⊂ R without b. Now let b be in Z, Z != R. Choose x in R\Z. The claim with X = {x} gives t(Z) != t({x}), and t({x}) != t({b}). There are only two values, so t(Z) = t({b}). Name the elements so that t({b}) = i. Then the members of F are

- the cuts cut(Z∪{i}) with b in Z != R. They separate j and b.
- the cuts cut(X∪{j}) with b not in X != ∅. They separate j and b.
- cut({j}), which separates j and b, and cut({i}), the cut of a single element.
- the members of F'. They either separate m and b, and then they separate j and b, or they are cut({x}) with x in R.

So F ⊂ F_jb, and the sizes agree. Hence F = F_jb.

*Case B: a and b are both in R.* Let L = R\{a,b}, so |L| = n-4 >= 1. For Y ⊂ R that contains exactly one of a, b, cut(Y) is in F.

Suppose |L| >= 2 and choose l in L. Apply (T2) three times.

- X = {a,l}, Y = {a}∪(L\{l}). X∩Y = {a}, Y is not a subset of X, X+Y = L != R. So t(L) != t({a,l}).
- X = {a,b}, Y = {b,l}. X∩Y = {b}, Y is not a subset of X, X+Y = {a,l} != R. So t({a,l}) != t({a,b}).
- Together t(L) = t({a,b}). But {a,b} = R\L, and (T1) says t(L) != t({a,b}). This is a contradiction.

(So two applications of (T2) and one of (T1) are enough.)

So |L| = 1, n = 5, L = {l} and R = {a,b,l}. (T2) with X = {l}, Y = {a,l} has X∩Y = {l} and X+Y = {a}, so t({a}) != t({l}). In the same way t({b}) != t({l}). Name the elements so that t({l}) = j. Then t({a}) = t({b}) = i, and (T1) gives t({a,b}) = i, t({b,l}) = j, t({a,l}) = j. So the cuts of F that split {i,j} are those of {i}, {j}, {a,i}, {b,i}, {a,b,i}, {l,j}, {a,l,j} and {b,l,j} (some of these coincide). All of them except cut({j}) separate i and l. The members of F' are cut({i,j}), cut({l}), cut({a}), cut({b}), cut({a,l}) and cut({b,l}). Of these cut({a}) and cut({b}) are cuts of single elements and the others separate i and l. So F ⊂ F_il, and the sizes agree. Hence F = F_il. QED.

## 4. From energies to cuts. Proof of Theorems A and B

**Reduction.** Let s0 be the ground state. Write s_i = s0_i t_i and add a ghost spin with index 0 and t_0 = 1. Put V = {0,1,...,N}, n = N+1, K_0i = h_i s0_i, K_ij = J_ij s0_i s0_j. Then E(s) = sum_{i<j in V} K_ij t_i t_j. With w_ij = -2 K_ij and S = {i : t_i = -1},

 (4) E(s) - E_0 = c(S), where c(S) is the sum of w_ij over the pairs {i,j} separated by S.

Indeed exactly the terms with t_i t_j = -1 change, each by -2K_ij, when all t are set from +1 to the given values. The configurations s != s0 correspond one to one to the nonempty subsets S of {1,...,N}, and so to the cuts of V (take the side without 0). So c(S) >= Delta for every cut, and g_1 is the number of cuts with c(S) = Delta.

**Lemma 3.** For a partition of V into four nonempty parts,

 (5) c(P1∪P2) + c(P1∪P3) + c(P2∪P3) = c(P1) + c(P2) + c(P3) + c(P1∪P2∪P3).

Proof. Compare the coefficient of w_xy on both sides. If x, y are in the same part it is 0 on both sides. If x is in Pr and y in Ps with r, s in {1,2,3}, r != s, the left side counts the two unions that contain exactly one of Pr, Ps, and the right side counts c(Pr) and c(Ps). So it is 2 on both sides. If x is in Pr with r in {1,2,3} and y in P4, the left side counts the two unions that contain Pr, and the right side counts c(Pr) and c(P1∪P2∪P3). So it is 2 on both sides. QED. (This relation is in the problem statement.)

**Proof of Theorem B, upper bound.** Let F be the family of cuts with c(S) < (4/3) Delta. If F were not free, a four-part partition would have all three terms on the left of (5) below (4/3) Delta, so the left side would be below 4 Delta. The right side is at least 4 Delta. This is a contradiction. So F is free, and Theorem 1 with n = N+1 gives |F| <= 2^(N-1) + N - 1 = G_N. QED.

**Theorem A.** The cuts with c(S) = Delta are among those with c(S) < (4/3) Delta. So g_1 <= G_N. For the lower bound take b > 0 and H = b(N-3) Z_1 + b sum_{i>=2} (1+Z_1) Z_i. For s_1 = +1 with k positive leaves the energy is b(4k-N-1), and there are C(N-1,k) such configurations. For s_1 = -1 the energy is b(3-N), for all 2^(N-1) configurations. So the ground state is unique (s_1 = +1, k = 0), the gap is 4b, and the first excited level contains the N-1 configurations with k = 1 and the 2^(N-1) configurations with s_1 = -1. For k >= 2 the energy is higher. So g_1 = G_N. QED. (This model and its multiplicity are due to Abiuso et al.)

**Proof of Theorem B, sharpness.** Let N >= 3, n = N+1 >= 4 and Delta = 1. Choose different a, b, p, q in V and let M be the set of the other m = n-4 elements. Put

 w_ap = w_aq = w_bp = w_bq = w_pq = 1/3, w_ab = 1/3 - m/2, w_xa = w_xb = 1/2 for x in M, all other weights 0.

Let S be a side of a cut. Every x in M is separated from exactly one of a, b if S separates a and b. So for such S the elements of M contribute m/2 in total, and this cancels the term -m/2 in w_ab. What is left is the cut value of the complete graph on {a,b,p,q} with all weights 1/3, which is 1 for a cut into 1+3 and 4/3 for a cut into 2+2. If S does not separate a and b, take S to be the side without a and b. Then c(S) = |S∩M| + r, where r = 0, 1, 4/3 if S contains 0, 1, 2 of the elements p, q. So every cut has c(S) >= 1, and Delta = 1 is attained by cut({p}). The number of cuts with c(S) <= 4/3 is 2^(n-2) (all cuts that separate a and b) plus m (S = {x}) plus 3 (S = {p}, {q}, {p,q}). This is 2^(n-2) + n - 1 = G_N + 1. The Hamiltonian with K_ij = -w_ij/2 has a unique ground state with this spectrum. QED.

(For N = 2 there are only three excited configurations and G_2 = 3, so no window is too large.)

## 5. All maximisers. Proof of Theorem C

Let g_1 = G_N and n = N+1 >= 3. The family of cuts with c(S) = Delta is free (Section 4) and has the maximal size. By Theorem 2 it is F_ab for some a, b in V. This determines all weights.

- Let x, y be different elements outside {a,b}. For Y ⊂ {x,y} the cut of {a}∪Y separates a and b, so it has the value Delta. The combination c({a,x,y}) - c({a,x}) - c({a,y}) + c({a}) is 0 on one side and -2 w_xy on the other. So w_xy = 0.
- Let x be outside {a,b}. With the previous point, c({a,x}) - c({a}) = w_xb - w_xa. So w_xa = w_xb. Also c({x}) = w_xa + w_xb = Delta. So w_xa = w_xb = Delta/2.
- c({a}) = w_ab + (n-2) Delta/2 = Delta. So w_ab = (4-n) Delta/2 = (3-N) Delta/2.

Conversely, with these weights a cut that separates a and b has the value w_ab + (n-2) Delta/2 = Delta, and any other cut has the value |S| Delta, where S is the side without a and b. So all cut values are at least Delta, and exactly the cuts in F_ab have the value Delta.

So the maximisers are, up to spin flips s_i -> s0_i s_i, the following (with K = -w/2).

- **Class I**, the ghost spin is one of a, b and the other is the spin p:
  H = (Delta/4) [ (N-3) Z_p - (1+Z_p) sum_{r != p} Z_r ]. Flipping the leaves gives the star of Abiuso et al. with b = Delta/4.
- **Class II**, a and b are two spins p, q:
  H = (Delta/4) [ (N-3) Z_p Z_q - (Z_p+Z_q) (1 + sum_{r != p,q} Z_r) ].

In both forms the ground state is s = (+1,...,+1).

*Count at fixed Delta.* The pair (ground state, weights) determines H and is determined by H. There are 2^N ground states. The number of different weight systems is the number of different star families, since a weight system determines its family of minimum cuts and is determined by it.

- n = 3: one family. Total 4.
- n = 4: F_ab contains all four cuts of single elements and the two of the three cuts into 2+2 that separate a and b. So F_ab = F_cd for {c,d} = V\{a,b}, and there are 3 families. Total 24.
- n >= 5: the family F_ab contains cut({x,y}), x != y, exactly if one of x, y is in {a,b} and the other is not. (The cut of a pair is not the cut of a single element, because n-2 >= 3.) As a graph on V this is the complete bipartite graph between {a,b} and the other n-2 >= 3 elements. Its parts have different sizes, so it determines {a,b}. There are n(n-1)/2 families. Total 2^N N(N+1)/2.

*The two classes for N >= 4.* Flips and permutations of spins keep the number of nonzero two-spin couplings. It is N-1 in class I. In class II it is 2(N-2)+1 = 2N-3, since N-3 != 0. These are different for N >= 4. For N = 3 the classes coincide as sets, by F_ab = F_cd. QED.

## 6. Low temperature. Proof of Theorem D

Put x = Delta/T >= 2 and e(s) = (E(s)-E_0)/Delta. The Gibbs weights are p(s) = e^(-x e(s))/Z with Z = sum_s e^(-x e(s)) >= 1, because the ground state contributes 1. The variance is at most the second moment about any point, so

 Var_T(H)/Delta^2 <= sum_s p(s) e(s)^2 <= sum_{s != s0} e(s)^2 e^(-x e(s)).

The function u -> u^2 e^(-x u) is decreasing for u >= 2/x, and 2/x <= 1. Let A = e^(-x) and B = (16/9) e^(-4x/3) be its values at u = 1 and u = 4/3, so B <= A. By Theorem B the number m of configurations with 1 <= e(s) < 4/3 is at most G_N. Each of them contributes at most A. Each of the other 2^N - 1 - m excited configurations contributes at most B. So the sum is at most m A + (2^N-1-m) B <= G_N A + (2^N-1-G_N) B, and 2^N - 1 - G_N = 2^(N-1) - N. Multiply by Delta^2/T^4. This is the bound of Theorem D.

*The limit.* The bound shows that the limit superior of the scaled supremum is at most G_N. For the star with gap Delta, Z -> 1 as T -> 0. The first moment sum_s p(s) e(s) is O(e^(-x)), so its square times e^x tends to 0. The second moment times e^x tends to G_N, because all levels other than the first excited one have e(s) >= 2. So the star reaches G_N in the limit. QED.

The pointwise law F_T ~ g_1 (Delta^2/T^4) e^(-Delta/T) for one fixed H is known (arXiv:2606.25933). It does not give the statement about the supremum, because the next level of H can lie arbitrarily close to E_1. Theorem B removes this difficulty.

## 7. Which hypotheses are needed

- *One ground state.* With four ground states the bound can fail. H = -Z_1 - Z_2 - Z_1 Z_2 on N = 4 spins has first excited multiplicity 12 > 11 = G_4.
- *Two-body terms only.* H = -(Z_1+Z_2+Z_3+Z_1Z_2+Z_1Z_3+Z_2Z_3+Z_1Z_2Z_3) has one ground state and g_1 = 7 > 6 = G_3.
- The coefficients can be any real numbers. No graph structure, sign or size condition is used.

## 8. What the program checks and what rests on the proof

The theorems for all N rest on Sections 1 to 6. `verify.py` tests them. It finds all free families of maximal size for n = 3,...,6 by exhaustive branching. It tests the two counts of Section 2 on random maximal free families for n = 4,...,8. It enumerates the energies of all integer Hamiltonians in small boxes for N = 2, 3 and of random and structured Hamiltonians up to N = 8. It checks the star, the two-centre star and the sharpness example at larger N. It checks Theorem D with interval arithmetic at sample temperatures.
E
grep -n ";" out/proof.md out/README.md 2>/dev/null; python3 -I -c "
import mpmath,sys;print(sys.version.split()[0],mpmath.__version__)"; sed -n 1,3p input/proposal_issue.md | head -1; grep -n "Eq. (113)\|113" /PAPERS/2606.25933.txt | cut -c1-200 | head -4
````

### TOOL RESULT  2026-12-27T20:14:07

````
3.12.9 1.4.1
# [New problem] Does the star maximize the degeneracy of an Ising thermometer’s first excited level?
983:(113)
2229:Phys. Rev. A 113 , pp. 012408 .
````

## ASSISTANT  2026-12-27T20:14:18

The proof is written. I'll tidy one clumsy passage in Case B and add a 50-digit cross-check of the interval routine. Then come the remaining deliverables and the final public-issue check.

### TOOL CALL Bash  2026-12-27T20:14:44

````
command:
cd /WORK/PC-9010928; cat > runs/fix2.py <<'E'
import json
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("Suppose |L| >= 2 and choose l in L. Apply (T2) three times.","Suppose |L| >= 2 and choose l in L. Apply (T2) twice.")
r("- Together t(L) = t({a,b}). But {a,b} = R\\L, and (T1) says t(L) != t({a,b}). This is a contradiction.\n\n(So two applications of (T2) and one of (T1) are enough.)\n","\nTogether t(L) = t({a,b}). But {a,b} = R\\L, and (T1) says t(L) != t({a,b}). This is a contradiction.\n")
r("the cuts of V', together with nothing else. Let","the cuts of V'. Let")
open(p,'w').write(s)
p='out/verify.py'; s=open(p).read()
r("""                ok &= bool(ratio(E, D, x).b <= upper(N, x).a); n_inst += 1
""","""                q = ratio(E, D, x)
                ok &= bool(q.b <= upper(N, x).a); n_inst += 1
                y = mp.mpf(int(x.mid)); e = [mp.mpf(v - min(E)) / D for v in E]      # same number, plain 50 digit sums
                Z = mp.fsum(mp.exp(-y * v) for v in e); m1 = mp.fsum(v * mp.exp(-y * v) for v in e) / Z
                val = mp.fsum((v - m1) ** 2 * mp.exp(-y * v) for v in e) / Z * mp.exp(y)
                tol = mp.mpf(10) ** -25                                             # rounding of the 50 digit sum, not part of the bound
                ok &= bool(q.a - tol <= val <= q.b + tol) and bool(q.delta < tol)
""")
r("mp.dps = 40","mp.dps = 50")
r("satisfy the bound, interval arithmetic\")","satisfy the bound, interval arithmetic, enclosures agree with 50 digit sums\")")
open(p,'w').write(s)
E
python3 -I runs/fix2.py
cat > out/README.md <<'E'
# The star maximises the degeneracy of an Ising thermometer's first excited level

**Answer: the conjecture of Abiuso et al. is true for every N.** Let H = sum h_i Z_i + sum J_ij Z_i Z_j on N >= 2 spins have arbitrary real coefficients and exactly one ground state. Then the first excited level has multiplicity g_1 <= 2^(N-1) + N - 1. The star attains this value.

The proof gives more than the question asks. A whole energy window obeys the same bound, all maximisers are listed, and the low-temperature Fisher information has a sharp bound that is uniform over all H.

## Claims

Delta is the gap, E_0 the ground energy, G_N = 2^(N-1) + N - 1.

1. **Set theorem.** Take a family of cuts of an n-element set such that no partition into four nonempty parts P1, P2, P3, P4 has the cuts of P1∪P2, P1∪P3 and P2∪P3 all in the family. It has at most 2^(n-2) + n - 2 members. For n >= 3 equality holds only for the star families (all cuts that separate two fixed elements, and all cuts of single elements).
2. **The conjecture.** g_1 <= G_N for all N >= 2 and all real h, J with one ground state. The star attains it for every N.
3. **Window.** At most G_N configurations have energy in [E_1, E_0 + (4/3) Delta). The constant 4/3 is the largest possible for every N >= 3.
4. **All maximisers.** g_1 = G_N holds only for the known star and for a second star with two centres, H = (Delta/4) [ (N-3) Z_p Z_q - (Z_p+Z_q)(1 + sum of the other Z_r) ], up to spin flips and permutations. For N <= 3 the two coincide up to these operations. At fixed gap there are 4 (N = 2), 24 (N = 3) and 2^N N(N+1)/2 (N >= 4) maximising Hamiltonians.
5. **Fisher information.** For T <= Delta/2 and every such H, F_T <= (Delta^2/T^4) e^(-Delta/T) [ G_N + (2^(N-1)-N)(16/9) e^(-Delta/(3T)) ]. So the largest F_T at fixed N and gap, in units of (Delta^2/T^4) e^(-Delta/T), tends to G_N as T -> 0.

All five are proved for all N in `proof.md`. The program tests them, exhaustively for small N.

## Idea of the proof

Fields become bonds to a ghost spin, and excitation energies become cut values with weights of any sign. The four-part relation of the problem statement shows that the cuts below 4/3 of the gap form a family as in claim 1. Take a smallest set U with at least two elements whose cut is in the family. Pair every cut S that splits U with S+U (symmetric difference). At most one cut of each pair is in the family, with one exception when |U| = 2. The cuts that do not split U are handled by contracting U and induction.

## Reproduce

`python3 -I verify.py` (Python 3 with mpmath, one core, under a minute). It prints one line `CLAIM k: PASS` per claim and exits with 0 only if all pass. The output is in `check_output.txt`. `src/` holds two exploratory programs (they need numpy and scipy), `runs/` the log of one of them.

## Closest earlier results

- Abiuso et al., arXiv:2211.01934, Sec. III.1: the star, its multiplicity, and the conjecture. No upper bound is given there.
- The problem statement: the bound 3*2^(N-2) for all N, the exact maxima for N = 2 to 6, and the four-part relation.
- A. Deza and M. Deza (1994), Theorem 5.1: a facet of the cut polytope on n vertices contains at most 3*2^(n-3) cuts. The argument gives 3*2^(N-2) here and not the sharp value.
- Nagamochi, Nishimura and Ibaraki (1997), as quoted by Goemans (2001): with nonnegative weights at most n(n-1)/2 cuts are below 4/3 of the minimum cut. Our claim 3 is the counterpart for weights of any sign, with the same threshold 4/3. We did not open the 1997 paper itself.

New here: the sharp bound for all N, the set theorem with its equality cases, the window with the sharp constant 4/3, the second star, and the uniform Fisher information bound.

## What stays open

Nothing of the stated question. Not treated: Hamiltonians with several ground states or with terms on three or more spins (the bound fails for both, see Section 7 of `proof.md`), and the best bound for wider windows.
E
cat >> out/sources.md <<'E'
- https://math.mit.edu/~goemans/PAPERS/Goemans-2001-ApproximateEdgeSplitting.pdf (M. X. Goemans, Approximate Edge Splitting, 2001). Introduction: it quotes Nagamochi, Nishimura and Ibaraki (SIAM J. Discrete Math. 10, 1997, 469-481) for at most n(n-1)/2 cuts below 4/3 of the minimum cut in an undirected graph on n vertices. The 1997 paper itself was not opened.
- https://arxiv.org/abs/2609.10255 (Sharp Bounds on the Number of Small Cuts). Introduction and preliminaries: bounds on the number of small cuts, all for nonnegative edge costs. It attributes the 4/3 bound to the same 1997 paper.
- https://arxiv.org/abs/1706.00215 (Partition-free families of sets). Introduction: families without two disjoint sets together with their union (Kleitman's problem). A related but different forbidden configuration, with a different answer.
E
D=$(date -u +"%Y-%m-%d %H:%M UTC")
cat >> out/log.md <<E
- 2026-12-27 20:05 to 20:10 UTC. Rechecked the first proof by hand. Exhaustive search over all allowed families for N = 2 to 5 showed that only the four-part relation is needed, that all maximal families are stars, and that the best window for N = 4 is 4/3 of the gap. A first window result with the constant 1+1/N was replaced by the sharp one.
- 2026-12-27, next step. Proved the set theorem for all n (smallest non-singleton cut, pairing, contraction), its equality cases, the sharpness of 4/3 for all N >= 3, the list of maximisers and the uniform Fisher information bound. Tested every step on random maximal families for n = 4 to 8.
- 2026-12-27, next step. Second literature search: extremal families, small cuts with signed weights, excited-level degeneracy, theses and personal pages, papers and public issues that cite the source of the conjecture. No proof of the bound found. Three technical reports by Deza and Laurent (LIENS-92-18, 93-17, 95-1) had no hit in a word search for bounds on the number of cuts on a facet. Their book was not available.
- $D. Wrote the checker, the proof and the summary files.
E
cd out && (timeout 600 python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | tail -6; grep -c "PASS" check_output.txt; tail -5 check_output.txt | cut -c1-200; grep -n ";" README.md log.md sources.md proof.md check_output.txt | head; cd ..; head -c 300 dl/new/goemans.pdf | strings | head -2; grep -n -i "splitting" dl/new/goemans.txt | head -3
python3 -I /TOOLS/list_issues.py PC-9010928; python3 -I /TOOLS/list_issues.py PC-9010928 --comments 10928 | tail -5 | cut -c1-300; date -u
````

### TOOL RESULT  2026-12-27T20:14:51

````
[0.2 s]
  [0.8 s]
  [2.2 s]
  [0.2 s]
  [1.9 s]
exit 0
6
  1632 pairs (Hamiltonian, temperature with T <= gap/2) satisfy the bound, interval arithmetic, enclosures agree with 50 digit sums
  star at gap/T = 60: the ratio is within 1e-6 of 2^(N-1)+N-1 for N=2..7
  control: the bound with 2^(N-1)+N-2 as leading term fails for the star: True
CLAIM 5: PASS  Fisher information bound for T <= gap/2: interval tests N=2..7 (all N: proof.md)
ALL CLAIMS PASS
%PDF-1.2
27 0 obj
4:                                           APPROXIMATEEDGESPLITTING∗
7:                        Abstract. We show that, in any undirected graph, splitting-oﬀ can be performed while pre-
9:                    generalizes a classical splitting-oﬀ result of Lov´asz.
0 issue(s) name PC-9010928
0 issue(s) name PC-9010928
Sun Dec 27 20:14:51 UTC 2026
````

### TOOL CALL Bash  2026-12-27T20:15:21

````
command:
cd /WORK/PC-9010928; PY=/TOOLS/python3
$PY -I out/src/explore.py 2>&1 | cut -c1-200 > out/runs/explore.log; sed -i 's/It prints one line/It prints one line/; s/`runs\/` the log of one of them/`runs\/` their logs/' out/README.md
cat > runs/t12.py <<'E'
# rules (a),(b),(c),(T1),(T2) and F in F_ab for every star family and every admissible doubleton U; also the final weights identity
import itertools
def can(S,n): f=(1<<n)-1; return min(S,f^S)
def star(n,a,b): return {can(S,n) for S in range(1,(1<<n)-1) if ((S>>a)^(S>>b))&1}|{can(1<<x,n) for x in range(n)}
c=0
for n in range(4,8):
    for a,b in itertools.combinations(range(n),2):
        F=star(n,a,b); assert len(F)==2**(n-2)+n-2
        for i,j in itertools.combinations(range(n),2):
            if can(1<<i|1<<j,n) not in F: continue
            R=((1<<n)-1)&~(1<<i|1<<j); subs=[X for X in range(1,1<<n) if X&~R==0 and X!=R]
            t={}
            for X in subs:
                p=can(X|1<<i,n) in F; q=can(X|1<<j,n) in F; assert p!=q; t[X]=p
            for X in subs:
                assert t[R&~X]!=t[X]
                for Y in subs+[R]:
                    if can(Y,n) in F and X&Y and Y&~X and X^Y!=R: assert t[X^Y]!=t[X]; c+=1
print('T1,T2 ok, applications of T2:',c)
E
$PY -I runs/t12.py
cat >> notes.md <<'E'
## Self review
- Direction of bounds: only constants 4/3, 16/9, all exact. upper(N,x).a against ratio.b: right directions. 1e-6 test one-sided both ways. tol only in the cross check.
- Printed numbers: all integers. 1e-6 is what is tested.
- PASS lines say what is tested, all N refers to proof.md.
- Ends: n=2 base, n=3 (U size 2, W one element, only the exceptional pair, 3 cuts), k=n-1, n=4,5 separate in Thm 2, N=2 in Thm D (second term 0), T=D/2 (x=2, monotone from u=2/x<=1). OK.
- Model: same H, same E_1, same g_1. Energies in the checker come from h,J.
- Claim type: full solution, no conditional step.
- Closest earlier: Deza-Deza 1994, NNI 1997 via Goemans, named in README and summary.json.
E
cat > runs/mk.py <<'E'
import json
d=dict([setup field],claim="full solution",
title="Yes, g_1 <= 2^(N-1)+N-1 for all N, with all maximizers and a sharp window of 4/3 of the gap",
open_part="The whole question: prove or disprove that the first excited level of a two-body Ising thermometer with one ground state has multiplicity at most 2^(N-1)+N-1. It is proved for every N and all real coefficients.",
builds_on="None",
result="The conjecture of Abiuso et al. is true. For every $N \\ge 2$ and all real $h_i, J_{ij}$ with exactly one ground state, $g_1 \\le 2^{N-1}+N-1$, and the star attains this for every $N$. The same bound holds for the number of all configurations with energy in $[E_1, E_0+(4/3)\\Delta)$, and the constant 4/3 is the largest possible for every $N \\ge 3$. All maximizers are found: up to spin flips and permutations they are the known star and a second star with two centers, $(\\Delta/4)[(N-3)Z_pZ_q-(Z_p+Z_q)(1+\\sum_{r\\ne p,q} Z_r)]$. At fixed gap there are 4, 24 and $2^N N(N+1)/2$ of them for $N=2$, $N=3$ and $N \\ge 4$. For $T \\le \\Delta/2$ every such thermometer has $F_T \\le (\\Delta^2/T^4)e^{-\\Delta/T}[2^{N-1}+N-1+(16/9)(2^{N-1}-N)e^{-\\Delta/(3T)}]$, so $2^{N-1}+N-1$ is the sharp low-temperature coefficient uniformly over all Hamiltonians with gap $\\Delta$. The proof turns energies into cut values with signed weights and bounds families of cuts in which no partition into four parts has all three of its 2+2 cuts, by pairing cuts and contracting a smallest non-singleton cut.",
checker_note="verify.py finds all extremal families exhaustively for N = 2 to 5, enumerates energies of small-box, random and structured Hamiltonians with integer arithmetic up to N = 13, and tests the Fisher bound with interval arithmetic. The statements for all N rest on the written proof in proof.md.",
sources=[
"P. Abiuso et al., Optimal Thermometers with Spin Networks, arXiv:2211.01934, https://arxiv.org/abs/2211.01934, Sec. III.1: star model, its multiplicity, the conjecture",
"P. Abiuso, doctoral thesis (2022), https://www.tdx.cat/bitstream/handle/10803/691830/TPA1de1.pdf, Sec. 3.3.1: the same conjecture without proof",
"From Spectral Structure to Sensing Limits in Quantum Thermometry, arXiv:2606.25933, https://arxiv.org/abs/2606.25933: pointwise low-temperature law with prefactor g_1",
"Quantum thermometry with k-local Hamiltonians, arXiv:2611.18327, https://arxiv.org/abs/2611.18327: spectra of k-local stars, no bound on g_1",
"A. Deza and M. Deza, On the Skeleton of the Dual Cut Polytope, https://www.di.ens.fr/reports/1994/liens-93-26.A4.pdf, Theorem 5.1: at most 3*2^(n-3) cuts on a facet",
"The isometries of the cut, metric and hypermetric cones, arXiv:math/0306049, https://arxiv.org/abs/math/0306049: at most 3*2^(n-3)-1 cuts on a facet of the cut cone",
"M. X. Goemans, Approximate Edge Splitting (2001), https://math.mit.edu/~goemans/PAPERS/Goemans-2001-ApproximateEdgeSplitting.pdf: quotes the n(n-1)/2 bound of Nagamochi, Nishimura and Ibaraki for cuts below 4/3 of the minimum",
"Sharp Bounds on the Number of Small Cuts, arXiv:2609.10255, https://arxiv.org/abs/2609.10255: bounds for small cuts, nonnegative costs only",
"Partition-free families of sets, arXiv:1706.00215, https://arxiv.org/abs/1706.00215: a related but different forbidden configuration",
"Materials of the problem proposal, https://github.com/hmyuuu/OP, folder OP-0043-spin-thermometer-degeneracy: word search, no proof of the general bound"],
software="Python 3.12.9, mpmath 1.4.1 (checker). numpy 2.3.4 and scipy for the exploratory program explore.py",
notes=[
"Method: ghost spin, signed cut weights, families of cuts without a full four-part triple, pairing S with S+U for a smallest non-singleton cut U, contraction and induction.",
"Hypotheses: exactly one ground state and at most two-body terms. The bound fails without either (12 > 11 at N = 4 with four ground states, 7 > 6 at N = 3 with a three-spin term).",
"Nothing of the stated question stays open. Not treated: wider windows, degenerate ground states, higher-body terms.",
"Closest earlier results: the 3*2^(n-3) facet bound of Deza and Deza (1994), which gives only 3*2^(N-2) here, and the 4/3 small-cut bound of Nagamochi, Nishimura and Ibaraki (1997, read as quoted by Goemans), which needs nonnegative weights.",
"New: the sharp bound for all N, its equality cases, the sharp window constant 4/3, the two-center star and the uniform Fisher information bound.",
"The four-part relation is from the problem statement. The star and its multiplicity are from Abiuso et al."],
[setup field])
assert len(d['title'])<=110
t=json.dumps(d,indent=1,ensure_ascii=False); assert ';' not in t and '\\\\,' not in t
open('out/summary.json','w').write(t)
E
python3 -I runs/mk.py && cat out/runs/explore.log | cut -c1-120; grep -rn "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]" out | head -3; du -sh out; ls -R out | head -20
echo "- $(date -u +"%Y-%m-%d %H:%M UTC"). Checked the rules used for the equality cases on all star families with 4 to 7 vertices. Repeated the public issue search: no other answer. Deliverables final." >> out/log.md
````

### TOOL RESULT  2026-12-27T20:15:22

````
T1,T2 ok, applications of T2: 83268
2 smaller hitting sets: 0 hitting sets 1 rank defect {np.int64(0)} solutions 1 [[np.float64(0.5), np.float64(0.5), np.fl
3 smaller hitting sets: 0 hitting sets 3 rank defect {np.int64(0)} solutions 3 [[np.float64(0.0), np.float64(0.0), np.fl
4 smaller hitting sets: 0 hitting sets 10 rank defect {np.int64(0)} solutions 10 [[np.float64(-0.5), np.float64(0.0), np
5 smaller hitting sets: 0 hitting sets 15 rank defect {np.int64(0)} solutions 15 [[np.float64(-1.0), np.float64(0.0), np
n=5 best r 1.3333333333333328 [ 0.3333  0.3333  0.6667 -0.3333  0.3333 -0.      0.3333 -0.      0.3333
  0.6667  1.3333]
96K	out
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
explore.log
stress.log

out/src:
explore.py
stress.py
````

## ASSISTANT  2026-12-27T20:15:25

Done.

## USER  2026-12-27T20:24:16

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T20:24:18

````
command:
cd /WORK/PC-9010928; date -u; ls -la . out; wc notes_review.md; head -c 14000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-9010928 | head
````

### TOOL RESULT  2026-12-27T20:24:19

````
Sun Dec 27 20:24:18 UTC 2026
.:
total 144
drwxrwxr-x   7 user user  4096 Dec 27 20:24 .
drwxrwxr-x 937 user user 36864 Dec 27 20:24 ..
-rw-rw-r--   1 user user  5550 Dec 27 19:55 notes_statement.md
-rw-rw-r--   1 user user  9937 Dec 27 20:00 code_search.md
drwxrwxr-x   7 user user  4096 Dec 27 20:09 dl
drwxrwxr-x   2 user user  4096 Dec 27 19:52 input
-rw-rw-r--   1 user user  2171 Dec 27 20:15 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 20:15 out
-rw-rw-r--   1 user user  3545 Dec 27 19:55 notes_plan.md
-rw-rw-r--   1 user user  5992 Dec 27 20:05 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 19:54 probe
-rw-rw-r--   1 user user  7969 Dec 27 20:24 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 27 20:15 runs

out:
total 84
drwxrwxr-x 4 user user  4096 Dec 27 20:15 .
drwxrwxr-x 7 user user  4096 Dec 27 20:24 ..
-rw-rw-r-- 1 user user  3944 Dec 27 20:15 README.md
-rw-rw-r-- 1 user user  4391 Dec 27 20:14 check_output.txt
-rw-rw-r-- 1 user user  2238 Dec 27 20:15 log.md
-rw-rw-r-- 1 user user 18774 Dec 27 20:14 proof.md
-rw-rw-r-- 1 user user  4644 Dec 27 20:15 summary.json
drwxrwxr-x 2 user user  4096 Dec 27 20:15 runs
-rw-rw-r-- 1 user user  2311 Dec 27 20:14 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 20:09 src
-rw-rw-r-- 1 user user 16839 Dec 27 20:14 verify.py
  61 1333 7969 notes_review.md
[setup line removed]
Closest earlier result: A. Deza and M. Deza, "On the skeleton of the dual cut polytope" (LIENS-93-26, 1994), Theorem 5.1: a facet of the cut polytope on n vertices has at most 3*2^(n-3) cuts. Here that argument gives only 3*2^(N-2), the bound already in the proposal. The conjecture itself is Abiuso et al., arXiv:2211.01934, Sec. III.1 (stated without any upper bound).
[setup line removed]

Review run 2026-12-27, 20:15 to about 20:25 UTC.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| N >= 2 spins, H = sum h_i Z_i + sum J_ij Z_i Z_j, all coefficients finite reals of either sign or zero, any graph | settled, not narrowed | Theorem A is stated for every N >= 2 and arbitrary real h, J. The proof uses no sign, size or graph condition. |
| Exactly one configuration has minimum energy | same hypothesis | Used only to get c(S) >= Delta > 0 for every cut (Section 4). |
| Delta = E_1 - E_0, g_1 = number of configurations at E_1, exact coincidences only | same quantity | g_1 = number of cuts with c(S) = Delta. The proof even bounds the whole window [E_1, E_0 + 4/3 Delta). |
| Prove or disprove g_1 <= 2^(N-1)+N-1 for every such thermometer | settled (proved) | Theorem A = Lemma 3 (four-part identity) + Theorem 1 (free families have at most 2^(n-2)+n-2 cuts, n = N+1). |
| Star attains the bound | settled (known, Abiuso et al.) | Recomputed for N = 2..14. |

No word of the question was narrowed. "Full solution" is the right claim type.

## What I checked and how

1. Statement. Same model, same quantity, same conventions as the proposal. Conjecture text confirmed in the cached arXiv:2211.01934, line 289.

2. Proof, line by line (proof.md Sections 1 to 7).
   - Theorem 1 (induction, smallest non-singleton cut U, pairing S with S+U, contraction). Checked every count: 2^(n-1) - 
[... 6009 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:24:32

````
command:
cd /WORK/PC-9010928; T=/TOOLS
stat -c '%y %n' out/src/* out/runs/* runs/*.py out/*.md dl/new/*.pdf dl/new/*.txt | cut -c12-19,36- | sort; date +%Z
python3 -I -c "import numpy;print(numpy.__version__)"
python3 -I $T/read_paper.py 2608.23275 | sed -n 2,12p | cut -c1-900
python3 -I $T/read_paper.py 2608.23275 --lines 40-62 | cut -c1-900
python3 -I $T/read_paper.py math/0306049 --lines 604-614 | cut -c1-700
sed -n 20,32p dl/new/goemans.txt | cut -c15-130
python3 -I $T/list_issues.py PC-9010928 --comments 10928 | tail -3 | cut -c1-200
````

### TOOL RESULT  2026-12-27T20:24:33

````
20:07:21 out/src/explore.py
20:09:27 out/runs/stress.log
20:09:27 out/src/stress.py
20:09:46 dl/new/liens9218.pdf
20:09:47 dl/new/liens9317.pdf
20:09:48 dl/new/liens951.pdf
20:10:03 runs/pdf.py
20:10:21 dl/new/goemans.pdf
20:10:21 dl/new/goemans.txt
20:10:21 dl/new/karger.pdf
20:10:26 dl/new/karger.txt
20:10:35 dl/new/liens9218.txt
20:10:43 dl/new/liens9317.txt
20:10:45 dl/new/liens951.txt
20:12:52 runs/fix.py
20:14:44 out/proof.md
20:14:44 out/sources.md
20:14:44 runs/fix2.py
20:15:22 out/README.md
20:15:22 out/log.md
20:15:22 out/runs/explore.log
20:15:22 runs/mk.py
20:15:22 runs/t12.py
UTC
2.3.4
# On the maximum size of 2-weakly compatible split systems

arXiv:2608.23275 (fetched 2026-12-27)

## Abstract

We consider a Turán-type problem arising in phylogenetics: determining the maximum size of a 2-weakly compatible split system. This compatibility condition arises in the reconstruction of phylogenetic networks from quartet weights. It was previously shown that a 2-weakly compatible split system has size at most

\[

3\binom{n}{4}+\binom{n}{2}.
   40: 
   41: The VC-dimension bound/Sauer–Shelah theorem [ 10 , 11 , 14 ] implies that $\operatorname{forb}(m,F)$ is polynomially bounded in $m$ for every nonempty $F$, even the number of all possible subset is $2^{m}$.
   42: A central conjecture of Anstee and Sali predicts asymptotically optimal constructions, from which the asymptotic growth of $\operatorname{forb}(m,F)$ for a single forbidden configuration $F$ can be derived.
   43: 
   44: We consider split systems, the projective analogue of set systems, in which the elements are bipartitions of the ambient set rather than subsets. We study a Turán-type problem with forbidden configuration
   45: 
   46: $\{123|456,124|356,125|346,126|345\}.$
   47: 
   48: A split system that avoids this configuration is called 2-weakly compatible . This notion arises in phylogenetics: 2-weakly compatible split systems are precisely those that can be reconstructed consistently from quartet data [ 15 ] .
   49: 
   50: A linear-algebra argument [ 15 ] shows that the size of a 2-weakly compatible split system is at most
   51: 
   52: $3\binom{n}{4}+\binom{n}{2}.$
   53: 
   54: On the other hand, circular split systems yield a lower bound of $\binom{n}{2}$. Our main result substantially improves the upper bound.
   55: 
   56: ###### Theorem 1 .
   57: 
   58: If $\#X=n$, then the maximum size of a 2-weakly compatible split system on $X$ is $O(n^{5/2})$.
   59: 
   60: ### 1.1 Background from phylogenetics
   61: 
   62: The usual goal of a phylogenetic analysis is to reconstruct a leaf-labelled tree from data, most commonly DNA or other biomolecular sequences. The leaves correspond to taxonomic units (taxa), whereas the internal vertices correspond to speciation events. Split systems arise naturally from a phylogenetic tree: each edge $e$ defines a bipartition of the taxon set, namely the two subsets of taxa corresponding to the components obtained by deleting $e$. In phylogenetics, bipartitions are usually called splits . A collection of splits of a taxon set $X$ is called compatible if all its splits can be obtained from a single phylogenetic tree. A classical result of Buneman [ 3 ] states that a split system is compatible if and only if, for every pair of splits, one can choose one part from each split such that the two chosen parts have empty intersection. Equivalently, a compatible split sy
  604: 
  605: Let $C_{n}$ be a cone having, among others, the cuts as extreme rays
  606: and for which, among others, the triangle inequalities as facet-inducing.
  607: As $\mathrm{Cut}_{4}=\mathrm{Met}_{4}$, we can assume that $n>4$.
  608: In the same way as for Lemma 1 , Lemma 3
  609: can be directly deduced from a similar statement for the cut polytope $\mathrm{cut}_{n}$,
  610: see [ 4 ] and also [ 9 , Proposition 26.3.12] .
  611: 
  612: ###### Lemma 3 .
  613: 
  614: Let $C_{n}$ be a cone satisfying $\mathrm{Cut}_{n}\subseteq C_{n}\subs
[... 1082 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-27T20:24:33

````
query:
Deza Laurent "Geometry of Cuts and Metrics" full text pdf homepages.cwi.nl monique book cuts section 26.3 facets number of cuts

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:24:34

````
query:
Boros Hammer 1993 "Cut-polytopes, Boolean quadric polytopes and nonnegative quadratic pseudo-Boolean functions" pdf Rutgers RUTCOR report

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:24:35

````
query:
weakly compatible split systems Bandelt Dress definition at most n choose 2 splits "weakly compatible" arXiv circular split system maximum cardinality

mode:
standard
````

### TOOL RESULT  2026-12-27T20:24:38

````
Web search results for query: "Deza Laurent "Geometry of Cuts and Metrics" full text pdf homepages.cwi.nl monique book cuts section 26.3 facets number of cuts"

Links: [{"title":"www.springer.com","url":"https://www.springer.com/gp/book/9783540616115"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/12634"},{"title":"Geometry of Cuts and Metrics PDF","url":"https://www.hive.co.uk/Product/Michel-Marie-Deza/Geometry-of-Cuts-and-Metrics/18438742"},{"title":"Geometry of Cuts and Metrics : ALGORITHMS AND COMBINATORICS - Michel Marie Deza","url":"https://booktopia.com.au/geometry-of-cuts-and-metrics-michel-marie-deza/book/9783540616115.html"},{"title":"10.1007%2F978 3 642 04295 9 9","url":"https://link.springer.com/content/pdf/10.1007%2F978-3-642-04295-9_9.pdf"},{"title":"liens 92 18.A4","url":"https://www.di.ens.fr/reports/1992/liens-92-18.A4.pdf"},{"title":"liens 93 17.A4","url":"https://www.di.ens.fr/reports/1993/liens-93-17.A4.pdf"},{"title":"dblp.org","url":"https://dblp.org/rec/html/books/daglib/0090319"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1706.02516"},{"title":"s10801 006 6924 6","url":"https://link.springer.com/content/pdf/10.1007/s10801-006-6924-6.pdf"}]

The search didn't turn up a full-text PDF on homepages.cwi.nl, and nothing on section 26.3 or a facet count for cuts.

- **Publication details:** The book is by Michel Marie Deza and Monique Laurent, in the Algorithms and Combinatorics series, with DOI 10.1007/978-3-642-04295-9. Publisher: Springer Berlin, Heidelberg. It is dated 1997 and pp. I-XII, 1-587.
- **Scope:** A bookseller listing says the book gathers methods and results from polytope theory, geometry of numbers, probability theory, design and graph theory around two objects, cuts and metrics.
- **Purchase/PDF:** A reseller lists a PDF download, but that is a paid listing, not a free copy.
- **Related CWI material:** A 1993 LIENS technical report by Deza and Laurent on cut polyhedra (ℓ1-embeddability and probability) appeared in the results, but it is a different document from the book.
- **Facet count:** Nothing in these results gives the number of facets of the cut polytope. The one related item, a 2017 arXiv paper by Deza and Dutour Sikirić, covers facet descriptions for generalized cut and metric polytopes of graphs, not the book's section 26.3.

To find the free text, try the Monique Laurent or CWI homepage directly, or search the CWI repository for the book's title.


````

### TOOL RESULT  2026-12-27T20:24:40

````
Web search results for query: "Boros Hammer 1993 "Cut-polytopes, Boolean quadric polytopes and nonnegative quadratic pseudo-Boolean functions" pdf Rutgers RUTCOR report"

Links: [{"title":"Cut-Polytopes, Boolean Quadric Polytopes and Nonnegative Quadratic Pseudo-Boolean Functions","url":"https://pubsonline.informs.org/doi/10.1287/moor.18.1.245"},{"title":"Cut-Polytopes, Boolean Quadric Polytopes and Nonnegative Quadratic Pseudo-Boolean Functions","url":"https://scilit.com/publications/56f4a8d6f64a17ead47d7ae3871223c3"},{"title":"Cut-Polytopes, Boolean Quadric Polytopes and Nonnegative Quadratic Pseudo-Boolean Functions","url":"https://www.econbiz.de/Record/cut-polytopes-boolean-quadric-polytopes-and-nonnegative-quadratic-pseudo-boolean-functions-boros-endre/10006421338"},{"title":"qubo chapter","url":"https://eprints.lancs.ac.uk/id/eprint/172098/1/qubo_chapter.pdf"},{"title":"Boole's probability bounding problem, linear programming aggregations, and nonnegative quadratic pseudo-Boolean functions","url":"https://arxiv.org/pdf/2110.10672"},{"title":"# Some properties of the Boolean Quadric Polytope","url":"https://www.dss.uniroma1.it/sites/default/files/vecchie-pubblicazioni/RT_12_2010_Boros.pdf"},{"title":"researchonline.lse.ac.uk","url":"https://researchonline.lse.ac.uk/id/eprint/54799/1/12_2013.pdf"},{"title":"Exponential Lower Bounds for Polytopes in Combinatorial Optimization","url":"https://arxiv.org/pdf/1111.0837"},{"title":"Lower bounds on the size of semidefinite programming relaxations","url":"https://arxiv.org/pdf/1411.6317"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/BF01589101"}]

I didn't find a RUTCOR report PDF for this paper. The search turned up the published journal version and several papers that cite it.

- **Published version:** The paper appears in *Mathematics of Operations Research*, volume 18, issue 1 (DOI 10.1287/moor.18.1.245). The results are based on a one-to-one correspondence between the valid inequalities (facets) for the cut-polytope of K_{n+1} and the nonnegative (extremal) quadratic pseudo-Boolean functions in n variables. The INFORMS page is at pubsonline.informs.org, and the record is listed under Boros and Hammer, 1993 (econbiz.de).
- **Report version:** I found no RUTCOR-hosted PDF. The only RUTCOR item in the results is an unrelated report, RRR 12-2013, on quadratization of symmetric pseudo-Boolean functions, hosted at researchonline.lse.ac.uk.
- **Related sources:** Letchford's survey chapter on the Boolean quadric polytope (eprints.lancs.ac.uk) and a 2010 Boros–Lari paper (dss.uniroma1.it) cover the same area and may cite the original work.

A next step would be searching for the RUTCOR research report number directly, or for a Rutgers RUTCOR listing of Boros–Hammer 1993 reports.


````

### TOOL RESULT  2026-12-27T20:24:43

````
Web search results for query: "weakly compatible split systems Bandelt Dress definition at most n choose 2 splits "weakly compatible" arXiv circular split system maximum cardinality"

Links: [{"title":"On the maximum size of 2-weakly compatible split systems","url":"https://arxiv.org/pdf/2608.23275"},{"title":"10.1007%2Fs12190 012 0546 z","url":"https://doi.org/10.1007%2Fs12190-012-0546-z"},{"title":"www.mat.univie.ac.at","url":"https://www.mat.univie.ac.at/~slc/wpapers/s47dress.pdf"},{"title":"A near-quadratic upper bound for 2-weakly compatible split systems","url":"https://arxiv.org/pdf/2612.01710"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2004.00062"},{"title":"11institutetext: Institut für Molekulare Evolution, Heinrich-Heine Universität","url":"https://ar5iv.labs.arxiv.org/html/2004.00062"},{"title":"10974 PDF file 52519 1 10 20241210","url":"https://ueaeprints.uea.ac.uk/97569/7/10974_PDF_file_52519_1_10_20241210.pdf"},{"title":"s11538 021 00911 6","url":"https://link.springer.com/article/10.1007/s11538-021-00911-6"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1405.2225.pdf"},{"title":"The size of 3-compatible, weakly compatible split systems","url":"https://ueaeprints.uea.ac.uk/id/eprint/40095/"}]

The search confirmed the core definition and the maximum size for ordinary weakly compatible systems. The rest of the results concern 2-weakly compatible and k-compatible variants.

- **Definition:** A split system is weakly compatible if it avoids the configuration {12|34, 13|24, 14|23} (sources 4-6 and 1-1). Compatible systems forbid only the first two splits.
- **Maximum size:** On an n-element set, the maximum number of nonempty weakly compatible splits is C(n,2), and circular split systems attain it (4-7). For comparison, the maximum for compatible splits is 2n-3 (4-5).
- **Structure of extremal systems:** Dress's note cites a result that a maximum-cardinality weakly compatible system on [n] is cyclic, citing Bandelt and Dress's work (3-7 and 3-8).
- **2-weakly compatible systems:** Earlier bounds were 3C(n,4)+C(n,2), from a linear-algebra argument, and O(n^{5/2}), from a discharging argument by Wu and Grünewald (4-8). Circular systems give a lower bound of C(n,2) (4-9). A recent arXiv preprint claims M(n) = n^{2+o(1)} (4-12). This is a preprint and I did not verify it against peer review.
- **k-compatible extensions:** Dress's note conjectures that the maximum for weakly and k-compatible systems matches the cyclic bound 2kn - C(2k+1,2) (3-4 and 3-9). For k=2 that gives 4n-10. A separate paper shows the number of splits in a 3-compatible, weakly compatible system is linear in n (2-3).

Caveat: several of these sources are arXiv preprints or dated in a way I could not confirm, so the newer bounds should be checked against the published versions.


````

## ASSISTANT  2026-12-27T20:24:48

The Goemans quote is confirmed word for word in my extracted text. Now I'll try the two unopened works through normal public access, and read a source for weakly compatible split systems.

### TOOL CALL Bash  2026-12-27T20:24:53

````
command:
cd /WORK/PC-9010928; T=/TOOLS; mkdir -p dl/rev; cd dl/rev
A="Mozilla/5.0 (compatible; generic-research-client)"
curl -sSL -m 50 -A "$A" -o dlbook26.pdf "https://link.springer.com/content/pdf/10.1007%2F978-3-642-04295-9_26.pdf" 2>&1 | tail -1 &
curl -sSL -m 50 -A "$A" -o bh.html "https://pubsonline.informs.org/doi/10.1287/moor.18.1.245" 2>&1 | tail -1 &
curl -sSL -m 50 -A "$A" -o dress.pdf https://www.mat.univie.ac.at/~slc/wpapers/s47dress.pdf 2>&1 | tail -1 &
curl -sSL -m 50 -A "$A" -o letchford.pdf https://eprints.lancs.ac.uk/id/eprint/172098/1/qubo_chapter.pdf 2>&1 | tail -1 &
wait; file *; for f in *.pdf; do gs -dSAFER -q -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=${f%.pdf}.txt $f 2>/dev/null; wc -w ${f%.pdf}.txt; done
grep -a -n -i "3 *2n\|at most 3\|26\.3\.1" dlbook26.txt | cut -c1-200 | head
grep -a -n -i -A3 "weakly compatible" dress.txt | cut -c1-200 | head -40
grep -a -n -i -B1 -A4 "Boros.*Hammer\|nonnegative quadratic\|non-negative quadratic" letchford.txt | cut -c1-220 | head -40
cd ../..
for q in 2004.00062 2612.01710; do python3 -I $T/read_paper.py $q | sed -n 2,4p | cut -c1-200; python3 -I $T/read_paper.py $q --grep "weakly compatible" | cut -c1-450 | head -7; done
python3 -I $T/read_paper.py 2110.10672 --grep "Boros" | cut -c1-500 | head -6
````

### TOOL CALL WebFetch  2026-12-27T20:24:54

````
url:
https://pubsonline.informs.org/doi/10.1287/moor.18.1.245

prompt:
Quote the abstract verbatim.
````

### TOOL RESULT  2026-12-27T20:25:47

````
[1]   Done                    curl -sSL -m 50 -A "$A" -o dlbook26.pdf "https://link.springer.com/content/pdf/10.1007%2F978-3-642-04295-9_26.pdf" 2>&1 | tail -1
[2]   Done                    curl -sSL -m 50 -A "$A" -o bh.html "https://pubsonline.informs.org/doi/10.1287/moor.18.1.245" 2>&1 | tail -1
[3]-  Done                    curl -sSL -m 50 -A "$A" -o dress.pdf https://www.mat.univie.ac.at/~slc/wpapers/s47dress.pdf 2>&1 | tail -1
curl: (28) Operation timed out after 50000 milliseconds with 0 bytes received
[4]+  Done                    curl -sSL -m 50 -A "$A" -o letchford.pdf https://eprints.lancs.ac.uk/id/eprint/172098/1/qubo_chapter.pdf 2>&1 | tail -1
bh.html:      HTML document, ASCII text, with very long lines (5250), with no line terminators
dlbook26.pdf: HTML document, ASCII text, with very long lines (6192)
dress.pdf:    PDF document, version 1.2, 6 pages
Error: /syntaxerror in /----nostringval----
Operand stack:

Execution stack:
   %interp_exit   .runexec2   --nostringval--   --nostringval--   --nostringval--   2   %stopped_push   --nostringval--   --nostringval--   --nostringval--   false   1   %stopped_push   1990   1   3   %oparray_pop   1989   1   3   %oparray_pop   1977   1   3   %oparray_pop   1833   1   3   %oparray_pop   --nostringval--   %errorexec_pop   .runexec2   --nostringval--   --nostringval--   --nostringval--   2   %stopped_push
Dictionary stack:
   --dict:763/1123(ro)(G)--   --dict:0/20(G)--   --dict:75/200(L)--
Current allocation mode is local
wc: dlbook26.txt: No such file or directory
5550 dress.txt
grep: dlbook26.txt: No such file or directory
96:                       though not necessarily cyclic, are at least weakly compatible, i.e.      for k-
97-                       compatible split systems S with A ∩ A ∩ A = ∅, or A ∩ A ∩ A = ∅,
98-                                                            1    2     3            1    2     3
99-                       or A ∩A ∩A = ∅, or A ∩A ∩A = ∅ for any three subsets A ,A ,A
--
103:                       weakly compatible, and so we have necessarily weak (n) ≥ cycl (n) where
104-                                                                              k           k
105-                       - of course - weak (n) now denotes the maximal cardinality of a weakly
106-                                           k
--
108:                       compatible split system is weakly compatible, we have karz (n) = weak (n);
109-                                                                                  2            2
110-                       so, if weak (n) = cycl (n) = 2kn − 2k+1 would hold for k = 2 and all n,
111-                                  k           k                 2                           
--
117:                      In addition, the result that every weakly compatible split system deﬁned
118-                   on[n] that is of maximal cardinality among all such split systems actually is a
119-                   cyclic split system (cf. [1, Theorem 5]) suggests that this might also hold for
120-                   weakly and k-compatible split systems, too. In other words, we conjecture
--
318:                      system of three not weakly compatible splits in view of
319-                                            n+1∈S∗(n+1)∩{n,n+1}∩{n+1,1} 6= ∅,
320-                                     n∈S∗(n+1)∩{n,n+1}∩([n+1]−{n+1,1}) 6= ∅,
321-                                     1 ∈ S∗(n+1)∩([n+1]−{n,n+1})∩{n+1,1} 6= ∅,
grep: letchford.txt: No such file or directory
# On the comparison of incompatibility of split systems across different numbers of taxa

arXiv:2004.00062 (fetched 2026-12-27)
# A near-quadratic upper bound for 2-weakly compatible split systems

arXiv:2612.01710 (fetched 2026-12-27)
    1: # A near-quadratic upper bound for 2-weakly compatible split systems
    7: We study the Turán-type extremal problem of determining the maximum cardinality $M(n)$ of a 2-weakly compatible split system on an $n$-eleme
[... 1449 more characters cut ...]
````

### TOOL RESULT  2026-12-27T20:25:47

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL Bash  2026-12-27T20:26:27

````
command:
cd /WORK/PC-9010928
sed -n 1,30p dl/rev/dress.txt | cut -c15-130 | grep -v "^ *$" | head -12; grep -a -n -A3 "\[1\] *H\|\[1\]  *[A-Z]" dl/rev/dress.txt | tail -5 | cut -c1-160
cat > runs/fix3.py <<'E'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/verify.py',[
("Run: python3 -I verify.py   (Python 3 with mpmath, one core, about a minute)","Run: python3 -I verify.py   (Python 3 with numpy and mpmath, one core, under a minute)"),
("from mpmath import iv, mp\n","import numpy as np\nfrom mpmath import iv, mp\n"),
("def claim2():\n",'''def box4(c=2):
    """all N=4 Hamiltonians with integer coefficients -c..c, exact int16 arithmetic (energies are at most 10c in size).
    Returns: total, number with one ground state, max g_1, max window count, {gap: number of maximisers}"""
    N, vals = 4, np.arange(-c, c + 1, dtype=np.int16)
    conf = np.array(list(itertools.product((1, -1), repeat=N)), dtype=np.int16)
    pr = list(itertools.combinations(range(N), 2))
    bonds = np.array([conf[:, i] * conf[:, j] for i, j in pr], dtype=np.int16)
    grid = lambda k: np.array(list(itertools.product(vals, repeat=k)), dtype=np.int16)
    EJ = grid(len(pr)) @ bonds
    total = uniq = mg = mw = 0
    gaps = {}
    for h in grid(N):
        X = EJ + conf @ h
        X -= X.min(axis=1, keepdims=True)
        total += len(X)
        X = X[(X == 0).sum(axis=1) == 1]                 # exactly one ground state
        uniq += len(X)
        D = np.where(X == 0, 32000, X).min(axis=1, keepdims=True)
        g1 = (X == D).sum(axis=1)
        win = ((X > 0) & (3 * X < 4 * D.astype(np.int32))).sum(axis=1)
        mg, mw = max(mg, int(g1.max(initial=0))), max(mw, int(win.max(initial=0)))
        for d in D[g1 == bound(N), 0]:
            gaps[int(d)] = gaps.get(int(d), 0) + 1
    return total, uniq, mg, mw, dict(sorted(gaps.items()))

def claim2():
'''),
("    # controls\n    g0, D, g1, *_ = levels(energies(4,",'''    total, uniq, mg, mw, gaps = box4()
    ok &= total == 5 ** 10 and mg == bound(4) and mw == bound(4) and set(gaps.values()) == {160}
    say(f"  N=4: all {total} integer Hamiltonians with coefficients -2..2, {uniq} with one ground state, max g_1 = {mg}, "
        f"max window count = {mw}, maximisers by gap {gaps}")
    # controls
    g0, D, g1, *_ = levels(energies(4,'''),
("        g0, D, g1, *_ = levels(energies(N, h, J))\n        ok &= g0 == 1 and D == 4 and g1 == bound(N); row.append(g1)\n",
'''        E = energies(N, h, J)
        g0, D, g1, *_ = levels(E)
        ok &= g0 == 1 and D == 4 and g1 == bound(N); row.append(g1)
        spec = sorted(e - min(E) for e in E)
        E1 = energies(N, *abiuso(N))
        ok &= spec == sorted(e - min(E1) for e in E1)
        ok &= spec == sorted([4] * 2 ** (N - 1) + [4 * bin(k).count("1") for k in range(2 ** (N - 1))])
'''),
('    say("  two-centre star, N=3..11, g_1 =", row)\n','    say("  two-centre star, N=3..11, g_1 =", row)\n    say("  its whole spectrum equals that of the star of Abiuso et al. and the formula in proof.md, N=3..11")\n'),
("exhaustive small grids, attained by","exhaustive small boxes for N=2,3,4, attained by"),
("maximisers: list and count checked for N=2..6 (","maximisers: list and count checked for N=2..6, equal spectra for N=3..11 ("),
])
ed('out/proof.md',[
("For N = 3 the classes coincide as sets, by F_ab = F_cd. QED.","For N = 3 the classes coincide as sets, by F_ab = F_cd. QED.\n\n"
"**Proposition 4 (same spectrum).** At equal N and Delta all maximisers have the same spectrum: E_0 + Delta with multiplicity 2^(N-1), and in addition E_0 + k Delta with multiplicity C(N-1,k) for k = 0,...,N-1.\n\n"
"Proof. By the values computed above, the 2^(n-2) = 2^(N-1) cuts that separate a and b have the value Delta. The other configurations, with the ground state included, correspond to the subsets S of V\\{a,b}, which has N-1 elements, and have the value |S| Delta. This does not depend on whether the ghost spin is in {a,b}. QED.\n\n"
"So the two-centre star is the star of Abiuso et al. with the vertices of V relabelled so that the ghost spin becomes a leaf. Its partition function, heat capacity and Fisher information are the same functions of T. It is a different set of couplings and fields and not a better thermometer."),
("It enumerates the energies of all integer Hamiltonians in small boxes for N = 2, 3 and of random","It enumerates the energies of all integer Hamiltonians in small boxes for N = 2, 3, 4 (for N = 4 all 5^10 with coefficients from -2 to 2) and of random"),
("the two-centre star and the sharpness example at larger N.","the two-centre star with its whole spectrum and the sharpness example at larger N."),
("## 8. What the program checks",'''## 8. Relation to known results on cuts and splits

- *Facets.* A. Deza and M. Deza (1994, Theorem 5.1) show that a facet of the cut polytope on n vertices contains at most 3*2^(n-3) cuts, with equality for triangle facets. An inequality that is valid for the whole cut polytope is not our situation, because the empty cut (the ground state) violates c(S) >= Delta. Moreover no bound that holds for all facets can imply Theorem A for n >= 5: triangle facets reach 3*2^(n-3), and 3*2^(n-3) > 2^(n-2) + n - 2 for n >= 5.
- *Weakly compatible split systems.* In phylogenetics a cut is called a split. A split system is weakly compatible if no three of its splits induce the three splits 12|34, 13|24, 14|23 on some four elements. The cuts of P1∪P2, P1∪P3 and P2∪P3 do this on any four elements taken from the four parts. So every weakly compatible system is free. The converse fails, since our condition forbids only triples of the form S, U, S+U. Weakly compatible systems have at most n(n-1)/2 members (quoted in arXiv:2612.01710), while free families can have 2^(n-2) + n - 2.
- *Small cuts.* For nonnegative weights at most n(n-1)/2 cuts are below 4/3 of the minimum cut (Nagamochi, Nishimura and Ibaraki 1997, as quoted by Goemans 2001 and in arXiv:2609.10255). Theorem B is the counterpart for weights of any sign.

## 9. What the program checks'''),
])
ed('out/README.md',[
("For N <= 3 the two coincide up to these operations.","For N <= 3 the two coincide up to these operations. The two stars have the same spectrum, so they are equally good thermometers."),
("(Python 3 with mpmath, one core, under a minute)","(Python 3 with numpy and mpmath, one core, under a minute)"),
("(they need numpy and scipy)","(`explore.py` needs numpy and scipy, no claim depends on either)"),
("as quoted by Goemans (2001): with","as quoted by Goemans (2001) and in arXiv:2609.10255: with"),
("We did not open the 1997 paper itself.\n","We did not open the 1997 paper itself.\n- Weakly compatible split systems (Bandelt and Dress, read in a note of Dress and in arXiv:2612.01710): the closest relative in pure mathematics. They satisfy the condition of claim 1 but are much smaller, at most n(n-1)/2 members.\n\nNot opened, because no public copy was found: the book of Deza and Laurent, Geometry of Cuts and Metrics (Proposition 26.3.12 is cited in arXiv:math/0306049 for the facet bound), the paper of Boros and Hammer on nonnegative quadratic pseudo-Boolean functions (Math. Oper. Res. 18, 1993), and the original paper of Bandelt and Dress. By their titles and citations the first two concern inequalities valid for all cuts. A bound for all of those cannot give ours for N >= 4, see Section 8 of `proof.md`. A small risk of an overlooked statement remains.\n"),
])
E
python3 -I runs/fix3.py; cd out
(python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 & (/TOOLS/python3 -I src/stress.py | diff - runs/stress.log && echo stress same) & (/TOOLS/python3 -I src/explore.py | cut -c1-200 | diff - runs/explore.log && echo explore same) & wait
grep -n "CLAIM\|N=4: all\|spectrum" check_output.txt | cut -c1-260
````

### TOOL RESULT  2026-12-27T20:26:34

````
S´eminaire Lotharingien de Combinatoire 47 (2001), Article B47b
                                                  !
                           2kn− 2k+1
                                            2
      ANote on Extremal Combinatorics of
                     Cyclic Split Systems
                                            ∗
                                 A. Dress,
         FSPM-Strukturbildungsprozesse, University of Bielefeld,
                        D-33501 Bielefeld, Germany,
                           FAX: +49 521 1066007
                 email: [email redacted]
632:             [1] H.-J.Bandelt and A.Dress, A canonical decomposition theory for met-
633-               rics on a ﬁnite set, Adv.Math. 92 (1992) 47-105.
634-             [2] A.Dress, J.Koolen, V.Moulton, 4n−10, submitted.
635-             [3] A.Dress, J.Koolen, V.Moulton, On line arrangements in the hyperbolic
stress same
  [0.2 s]
explore same
  [2.3 s]
  [2.4 s]
  [0.3 s]
  [1.9 s]
exit 0
[1]   Done                    ( python3 -I verify.py > check_output.txt; echo exit $? ) 2>&1
[2]-  Done                    ( /TOOLS/python3 -I src/stress.py | diff - runs/stress.log && echo stress same )
[3]+  Done                    ( /TOOLS/python3 -I src/explore.py | cut -c1-200 | diff - runs/explore.log && echo explore same )
12:CLAIM 1: PASS  set theorem: exhaustive for n=3..6 vertices, induction step tested for n=4..8 (all n: proof.md)
17:  N=4: all 9765625 integer Hamiltonians with coefficients -2..2, 6690208 with one ground state, max g_1 = 11, max window count = 11, maximisers by gap {4: 160, 8: 160}
19:CLAIM 2: PASS  g_1 <= 2^(N-1)+N-1: exhaustive small boxes for N=2,3,4, attained by the star for N=2..13 (all N: proof.md)
29:CLAIM 3: PASS  window of width 4/3 gap: random tests N=2..8, constant 4/3 sharp for N=3..12 (all N: proof.md)
37:  its whole spectrum equals that of the star of Abiuso et al. and the formula in proof.md, N=3..11
39:CLAIM 4: PASS  maximisers: list and count checked for N=2..6, equal spectra for N=3..11 (completeness for all N: proof.md)
44:CLAIM 5: PASS  Fisher information bound for T <= gap/2: interval tests N=2..7 (all N: proof.md)
45:ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-27T20:26:55

````
command:
cd /WORK/PC-9010928
python3 -I /TOOLS/list_issues.py PC-9010928; python3 -I /TOOLS/list_issues.py PC-9010928 --comments 10928 | tail -4 | cut -c1-200
cat > runs/fix4.py <<'E'
import json,subprocess
now=subprocess.check_output(['date','-u','+%Y-%m-%d %H:%M UTC'],text=True).strip()
p='out/summary.json'; d=json.load(open(p))
def r(k,a,b):
    assert d[k].count(a)==1,(k,a); d[k]=d[k].replace(a,b)
r('result',"of them for $N=2$, $N=3$ and $N \\ge 4$.","of them for $N=2$, $N=3$ and $N \\ge 4$, and all have the same spectrum as the known star.")
r('checker_note',"small-box, random and structured Hamiltonians with integer arithmetic up to N = 13","small-box (for N = 4 all 9765625 with coefficients -2 to 2), random and structured Hamiltonians with integer arithmetic up to N = 13")
d['software']="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (checker). scipy only for the exploratory program explore.py"
d['sources']+=[
"A. Dress, A note on extremal combinatorics of cyclic split systems, Sem. Lothar. Combin. 47 (2001), B47b, https://www.mat.univie.ac.at/~slc/wpapers/s47dress.pdf: definition of weakly compatible split systems",
"A near-quadratic upper bound for 2-weakly compatible split systems, arXiv:2612.01710, https://arxiv.org/abs/2612.01710: weakly compatible systems have at most n(n-1)/2 splits",
"On the maximum size of 2-weakly compatible split systems, arXiv:2608.23275, https://arxiv.org/abs/2608.23275: abstract and introduction, a stronger forbidden configuration with polynomial bounds"]
d['notes']+=[
"Closest pure-mathematics relative: weakly compatible split systems. They satisfy the condition of the set theorem but have at most n(n-1)/2 members.",
"Not opened, no public copy found: the book of Deza and Laurent (Prop. 26.3.12) and Boros and Hammer (1993). They concern inequalities valid for all cuts. A bound for all of those is at least 3*2^(n-3) and cannot imply the result for N >= 4.",
"The second star is the known star with the ghost spin of the fields moved to a leaf. It has the same spectrum and is not a better thermometer."]
t=json.dumps(d,indent=1,ensure_ascii=False); assert ';' not in t and len(d['title'])<=110
open(p,'w').write(t)
p='out/log.md'; s=open(p).read()
for a,b in (("- 2026-12-27, next step. Proved","- 2026-12-27 20:07 to 20:09 UTC (from file times). Proved"),
            ("- 2026-12-27, next step. Second","- 2026-12-27 20:09 to 20:12 UTC (from file times). Second")):
    assert s.count(a)==1; s=s.replace(a,b)
s+=f"""- 2026-12-27 20:24 UTC. Received a review. It found no fatal problem and six minor points.
- 2026-12-27 20:24 to {now[11:]}. Tried to open the book of Deza and Laurent and the paper of Boros and Hammer (1993). Neither has a public copy at the addresses tried. The gap is now stated in the README. Confirmed the sentence quoted from Goemans (2001) in the text of the PDF. Read two sources on weakly compatible split systems and added the comparison to the proof.
- {now}. Added the proof that all maximisers have the same spectrum, and to the checker the test of all 5^10 Hamiltonians for N = 4 with coefficients -2 to 2 (max g_1 = 11, 160 maximisers at each of the gaps 4 and 8). Replaced two undated log entries by times read from file dates. Reran the checker (all claims pass) and both exploratory programs (same output as their logs). Repeated the public issue search: no other answer.
"""
open(p,'w').write(s)
open('out/sources.md','a').write("""- https://www.mat.univie.ac.at/~slc/wpapers/s47dress.pdf (A. Dress, A note on extremal combinatorics of cyclic split systems, 2001). Introduction: the definition of weakly compatible split systems. It refers to Bandelt and Dress, Adv. Math. 92 (1992) 47-105, which was not opened.
- https://arxiv.org/abs/2612.01710 (A near-quadratic upper bound for 2-weakly compatible split systems). Introduction: a weakly compatible split system on n elements has at most n(n-1)/2 members.
- https://arxiv.org/abs/2608.23275 (On the maximum size of 2-weakly compatible split systems). Abstract and introduction: a stronger forbidden configuration, polynomial bounds.

Not opened: M. Deza and M. Laurent, Geometry of Cuts and Metrics (the publisher's page gave no text), and E. Boros and P. L. Hammer, Math. Oper. Res. 18 (1993) 245 (access refused). They are named in the README as a gap of the literature search, and nothing in the proof uses them.
""")
E
python3 -I runs/fix4.py
printf '## Revision\nAll 6 review points done: log times, Goemans quote confirmed, gaps stated, thread rechecked, Prop 4 + N=4 box + split systems, src rerun.\n' >> notes.md
grep -n ";" out/*.md out/summary.json out/check_output.txt | head; grep -rn "notes_review.md\|notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|next step" out | head; tail -4 out/log.md | cut -c1-160; sed -n '/^## 7/,$p' out/proof.md | cut -c1-200; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['sources']))"
````

### TOOL RESULT  2026-12-27T20:26:56

````
0 issue(s) name PC-9010928
0 issue(s) name PC-9010928
- 2026-12-27 20:15 UTC. Checked the rules used for the equality cases on all star families with 4 to 7 vertices. Repeated the public issue search: no other answ
- 2026-12-27 20:24 UTC. Received a review. It found no fatal problem and six minor points.
- 2026-12-27 20:24 to 20:26 UTC. Tried to open the book of Deza and Laurent and the paper of Boros and Hammer (1993). Neither has a public copy at the addresses
- 2026-12-27 20:26 UTC. Added the proof that all maximisers have the same spectrum, and to the checker the test of all 5^10 Hamiltonians for N = 4 with coeffici
## 7. Which hypotheses are needed

- *One ground state.* With four ground states the bound can fail. H = -Z_1 - Z_2 - Z_1 Z_2 on N = 4 spins has first excited multiplicity 12 > 11 = G_4.
- *Two-body terms only.* H = -(Z_1+Z_2+Z_3+Z_1Z_2+Z_1Z_3+Z_2Z_3+Z_1Z_2Z_3) has one ground state and g_1 = 7 > 6 = G_3.
- The coefficients can be any real numbers. No graph structure, sign or size condition is used.

## 8. Relation to known results on cuts and splits

- *Facets.* A. Deza and M. Deza (1994, Theorem 5.1) show that a facet of the cut polytope on n vertices contains at most 3*2^(n-3) cuts, with equality for triangle facets. An inequality that is valid 
- *Weakly compatible split systems.* In phylogenetics a cut is called a split. A split system is weakly compatible if no three of its splits induce the three splits 12|34, 13|24, 14|23 on some four el
- *Small cuts.* For nonnegative weights at most n(n-1)/2 cuts are below 4/3 of the minimum cut (Nagamochi, Nishimura and Ibaraki 1997, as quoted by Goemans 2001 and in arXiv:2609.10255). Theorem B is 

## 9. What the program checks and what rests on the proof

The theorems for all N rest on Sections 1 to 6. `verify.py` tests them. It finds all free families of maximal size for n = 3,...,6 by exhaustive branching. It tests the two counts of Section 2 on rand
[setup value] full solution 13
````

## ASSISTANT  2026-12-27T20:26:58

Done.
