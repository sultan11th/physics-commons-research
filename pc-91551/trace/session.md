# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91551. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T09:13:54 to 2026-12-31T09:41:45.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T09:13:54

[Instruction text removed. It starts the work on PC-91551 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T09:13:57

````
command:
cd /WORK; date -u; ls -la . input out; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-91551 | cut -c1-400 | head -40; head -c 7000 notes_plan.md

description:
Look at folder, issues and plan
````

### TOOL CALL Bash  2026-12-31T09:13:58

````
command:
cd /WORK; head -c 9000 notes_statement.md; echo; echo =======; head -c 8000 notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-31T09:13:58

````
Thu Dec 31 09:13:57 UTC 2026
.:
total 160
drwxrwxr-x    7 user user  4096 Dec 31 09:13 .
drwxrwxr-x 1789 user user 69632 Dec 31 09:13 ..
-rw-rw-r--    1 user user  7447 Dec 31 09:01 notes_statement.md
-rw-rw-r--    1 user user 10652 Dec 31 09:09 code_search.md
drwxrwxr-x    6 user user  4096 Dec 31 09:12 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:54 input
drwxrwxr-x    2 user user  4096 Dec 31 09:01 out
-rw-rw-r--    1 user user  3998 Dec 31 09:01 notes_plan.md
-rw-rw-r--    1 user user  5056 Dec 31 09:13 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 08:59 runs
drwxrwxr-x    2 user user  4096 Dec 31 08:59 scripts

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 31 08:54 .
drwxrwxr-x 7 user user 4096 Dec 31 09:13 ..
-rw-rw-r-- 1 user user    2 Dec 31 08:54 accepted_results.json
-rw-rw-r-- 1 user user 3890 Dec 31 08:54 problem.json
-rw-rw-r-- 1 user user 1023 Dec 31 08:54 proposal_comments.md
-rw-rw-r-- 1 user user 6215 Dec 31 08:54 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 31 08:54 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 08:54 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 09:01 .
drwxrwxr-x 7 user user 4096 Dec 31 09:13 ..
-rw-rw-r-- 1 user user  864 Dec 31 09:13 log.md
-rw-rw-r-- 1 user user 2256 Dec 31 09:13 sources.md
   52   665  3998 notes_plan.md
   75  1375  7447 notes_statement.md
   32   769  5056 notes_literature.md
  159  2809 16501 total
0 issue(s) name PC-91551
[setup line removed]

## Main target
Theorem. For k = floor(sqrt N) and iid uniform detunings, N^{3/2} Gamma_{N,k} -> 1/24 in probability. (The answer is YES.)

## What counts as settled
Given the upper bound, show P(N^{3/2} Gamma < 1/24 - eps) -> 0 for every eps > 0. The upper bound has a public proof by the proposers
(proof.md in their repository, sections 2 and 3). It is not peer reviewed, so the final text must contain its own full proof of it.

## Routes
Route A (chosen): one-body lower bound from the Gaudin charges. No box of 2^k configurations is needed.
1. Charges R_j commute with H, [S^-,R_j] = sigma_j^-, so sigma_j^- psi = (r_j - R_j) b with b = S^- psi, ||b||^2 = N Gamma. Routine, checked numerically.
2. Two-point identity: G_ji = <sigma_j^+ sigma_i^-> is at most C||b|| / (N|w_i - w_j|). Routine, checked numerically.
3. Group the points into clusters at scale N^{-6/5}. Clusters of 4 or more points hold o(sqrt N) excitations. Routine.
4. Excitations not hidden inside clusters number at most N^{2/5} polylog = o(k), from step 1 and a row-sum bound. Routine.
5. Clusters with smallest gap >= M N^{-3/2} hold at most C k/sqrt(M) + o(k), from step 2, Bessel and Cauchy-Schwarz. Routine.
6. Triples with smallest gap < M N^{-3/2} number O(M N^{3/10}) = o(k). Routine.
7. Remaining pairs: each eigenstate is either almost a singlet or almost orthogonal to it (spectral dichotomy of R_1). Routine.
8. Bessel over singlet pairs gives ||b||^2 >= (1-o(1)) (N^2/8) sum d_a^2, the sharp constant. Routine, identity checked numerically.
9. Upper bound: Richardson roots by a fixed point, nonzero vector by a permanent bound. Known (public proof), reprove.
No step is open. What remains is writing it with uniform constants and checking each estimate.

Route B: extend the proposers' sign-box argument to clusters. Two open steps (mass on many near-resonant configurations, boxes with triples).
Route C: root-by-root bounds from the Richardson equ
[... 1994 more characters cut ...]
````

### TOOL RESULT  2026-12-31T09:13:58

````
# Brief for PC-91551 (answer: YES, limit is 1/24)

## Statement (exact)
N two-level emitters, detunings w_j iid uniform on [0,1]. n_j = s_j^+ s_j^-, S^± = sum_j s_j^±.
H = sum w_j n_j - (i/N) S^+ S^-. Gamma_{N,k} = min{ -Im z : z in spec(H on sum n_j = k) }.
Prove or disprove: for k = floor(sqrt N), N^{3/2} Gamma_{N,k} -> 1/24 in probability.

## Bar
dl/partial/proof.md (proposers, commit d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4):
- A_{N,k} = (N/8) sum_{a<=k} d_(a)^2, d_(a) the a-th smallest internal gap. N^3 A/k^3 -> 1/24 for k -> infinity, k <= sqrt N (section 2).
- P(Gamma > (1+eps) A) -> 0 for k <= sqrt N (sections 2, 3). Gamma/A -> 1 for k <= N^{1/7}/log N (sections 4, 5). Lower bound at sqrt N open (section 6).

## Lower bound, full sketch (new, from the preparation)
Notation: psi a unit eigenvector of minimal width, b = S^- psi, phi_j = s_j^- psi, u_j = <n_j> = ||phi_j||^2, L = log N.
Assume N^{3/2} Gamma <= 1/24 (else nothing to prove). Then ||b||^2 = N Gamma <= N^{-1/2}/24, so k||b||^2 <= 1/24.
P_ij = swap of sites i,j. P_ij - 1 = s_i^+ s_j^- + h.c. + (sz_i sz_j - 1)/2. It is 0 on triplets (gg, T0, ee) and -2 on the singlet.

(1) Charges. R_j = n_j - (i/N) sum_{i != j} (P_ij - 1)/(w_j - w_i). They commute with each other and with H
  (sum w_j R_j = H up to a constant in the k sector). Take psi a joint eigenvector inside the eigenspace, R_j psi = r_j psi. Re r_j = u_j.
  [S^-, R_j] = s_j^-, hence phi_j = (r_j - R_j) b.
(2) Two-point identity, from <O H - H^dagger O> = -2i Gamma <O> with O = s_j^+ s_i^-:
  (w_i - w_j + 2i Gamma) <s_j^+ s_i^-> = (i/N)[ 2<b,O b> + <(1-2n_i) phi_j, b> + <b, (1-2n_j) phi_i> ].
  Same for O = s_j^+ f s_i^- with f a bounded function of a bounded number of n's: |<O>| <= C||b|| / (N|w_i - w_j|).
  (Diagonal f does not change the energy difference, so the denominator is exactly w_i - w_j.)
(3) Clusters. Link points at distance <= s = N^{-6/5}. Expected number of clusters with >= 4 points is O(N^4 s^3) = O(N^{2/5}), sizes are <= 6 whp.
  They hold o(k) excitations. Distinct clusters are separated by > s. Whp intervals of length 1/N hold O(L) points, so
  sum over i outside the cluster of j of 1/(N|w_i - w_j|) <= Lam := C(N^{1/5} + L^2).
(4) Phi_C = sum_{j in C} phi_j = (r_C - R_C) b, R_C = sum_{j in C} R_j. Terms inside C cancel by antisymmetry, only external couplings stay.
  ||(P_ij - 1) b|| <= 2(||n_i b|| + ||n_j b||), so Schur gives sum_C ||R_C b||^2 <= C Lam^2 sum_i ||n_i b||^2 <= C Lam^2 k||b||^2.
  |r_C| <= C Lam-type row sums of u, so max|r_C| <= C Lam and sum|r_C| <= C Lam k, hence sum_C |r_C|^2 ||b||^2 <= C Lam^2 k||b||^2.
  Total: sum_C ||Phi_C||^2 <= C Lam^2 = N^{2/5} polylog = o(k). Singleton clusters have ||Phi_C||^2 = u_j, so isolated sites hold o(k).
(5) ||Phi_C||^2 = <n_C> + sum_{i != j in C} <s_i^+ s_j^->. For clusters of 2 or 3 points with all internal gaps >= M N^{-3/2}, use (2):
  |<s_i^+ s_j^->| <= (1/(N d_C)) [ 2|<b,O b>| + |<X psi, b>| + |<b, X' psi>| ], X, X' of the form (1-2n) s^-.
  Gram matrix of {X_C psi}: diagonal <= C, off-diagonal row sums <= C||b|| Lam = O(N^{-1/20}) by (2) and (3). So sum_C |<X_C psi,b>|^2 <= C||b||^2.
  Whp sum over gaps >= M N^{-3/2} of (N gap)^{-2} <= C_eta N^{3/2}/M (Markov). Cauchy-Schwarz: total <= C (N^{3/2}/M)^{1/2} ||b|| <= C sqrt(N/M).
  The <b,O b> part: (sqrt N/M) sum_C ||1[n_C>=1] b||^2 <= (sqrt N/M) k||b||^2 <= sqrt N/M. So these clusters hold <= C k/sqrt M + o(k).
(6) Triples (3 points linked at s) with smallest gap < M N^{-3/2}: expected number O(N^3 * M N^{-3/2} * N^{-6/5}) = O(M N^{3/10}) = o(k).
(7) Left: isolated pairs a = (1,2) with d_a < M N^{-3/2}, at most C M sqrt N of them, third point at distance > s.
  R_1 = al * P_S + E, al = 2i/(N(w_1 - w_2)), |al| >= 2 sqrt N/M, ||E|| <= C Lam. From R_1 psi = r_1 psi with psi = P_S psi + P_T psi (P_T = 1 - P_S, includes gg):
  |r_1| ||P_T psi|| <= ||E|| and |al - r_1| ||P_S psi|| <= ||E||. So min(||P_S psi||, ||P_T psi||) <= 2||E||/|al| = O(M Lam/sqrt N).
  "S pairs" have p_S = 1 - O(M^2 
[... 8509 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:14:01

````
command:
cd /WORK; ls -R dl | head -30; wc dl/partial/proof.md; sed -n '1,260p' dl/partial/proof.md

description:
Read proposers' partial proof
````

### TOOL RESULT  2026-12-31T09:14:01

````
dl:
gh
oxford
partial
rowlands

dl/gh:
commits.json
repos.json

dl/oxford:
p.html

dl/partial:
proof.md

dl/rowlands:
p2.html
page.html
t.pdf
t2.pdf
t2.txt
  319  3021 21851 dl/partial/proof.md
# Frequency pairs and the slowest radiative decay

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)

## A question about storing several excitations

Consider $N$ two-level emitters with independent uniform detunings $\omega_i\in[0,1]$. Use $\hbar=1$ and measure frequency in units of the disorder bandwidth. Write $\sigma_i^-=|g\rangle_i\langle e|$, $\sigma_i^+=(\sigma_i^-)^\dagger$, $n_i=\sigma_i^+\sigma_i^-$ and $S^\pm=\sum_i\sigma_i^\pm$. The only jump operator is $\sqrt{2/N}\, S^-$. In the absence of driving, the effective Hamiltonian conditional on no emission is
$$
 H=D-\frac{i}{N}S^+S^-,\qquad D=\sum_i\omega_i n_i .
$$
This normalization keeps the single bright amplitude decay rate equal to one when all detunings coincide. For a realization of the detunings let
$$
 \Gamma_{N,k}=\min\{-\operatorname{Im}z:
           z\in\operatorname{spec}(H|_{\sum_i n_i=k})\}.
$$
For an eigenstate of width $\Gamma$ the no-emission probability is $e^{-2\Gamma t}$. We minimize the amplitude decay rate over eigenvalues. No averaging of the Hamiltonian precedes that minimization.

**Question.** For $k=\lfloor\sqrt N\rfloor$, is
$$
               N^{3/2}\Gamma_{N,k}\ \xrightarrow{\Pr}\ \frac1{24} \ ?
$$

Two equal-frequency emitters can store one excitation in the antisymmetric state without radiation. Small accidental frequency splittings spoil this protection. At the proposed scale the expected number of triples in frequency intervals of the relevant spacing is of order one. We ask whether using many near-degenerate pairs individually is still optimal to leading order, even among correlated states of all the emitters.


## 1. Partial result

Let $d_{(1)}\le\cdots\le d_{(N-1)}$ be the sorted internal gaps between consecutive order statistics of the $\omega_i$. Put
$$
                 A_{N,k}=\frac N8\sum_{a=1}^k d_{(a)}^2 .
$$

**Theorem.** The following statements hold for deterministic sequences of positive integers $k=k(N)$.

1. For $k\le\sqrt N$ and any $\epsilon>0$,
$$
            \Pr\{\Gamma_{N,k}>(1+\epsilon)A_{N,k}\}\to0.
            \tag{1}
$$
2. For $k\le N^{1/9}$,
$$
                  \Gamma_{N,k}/A_{N,k}\xrightarrow{\Pr}1.
                  \tag{2}
$$
3. For $k\to\infty$ with $k\le\sqrt N$,
$$
                 N^3 A_{N,k}/k^3\xrightarrow{\Pr}1/24 .
                 \tag{3}
$$

Section 5 extends (2) to $k\le N^{1/7}/\log N$ by projecting the error before estimating its norm.

Consequently the upper tail in the question tends to zero above $1/24$. For a fixed $k$, an additional consequence is
$$
 N^3\Gamma_{N,k}\ \xrightarrow{\rm law}\
 \frac18\sum_{a=1}^k (X_1+\cdots+X_a)^2
$$
for independent exponential variables $X_i$ of mean one.

The upper bound uses exact eigenstates constructed from the Richardson equations. No inference about eigenvalues is made from the residual of a trial vector for this nonnormal operator. The lower bound works directly with the coefficients of an arbitrary slowly decaying eigenvector. It requires no completeness assumption about the Richardson equations.


## 2. The cost of selecting isolated pairs

Include the two end gaps for the moment. The spacings have the distribution of $N+1$ independent exponentials of mean one divided by their sum $T$. Indeed changing variables to spacings gives constant density on the unit simplex, as does normalizing exponentials by integrating out their sum. The sum satisfies $T/N\to1$ in probability.

For the $N-1$ internal exponentials, their $a$th smallest value has the joint representation over $a$
$$
             U_{(a)}=\sum_{j=1}^a \frac{X_j}{N-j}.
$$
The minimum has rate $N-1$ and after deleting it and subtracting its value, memorylessness restarts the calculation with one fewer variable. Thus $d_{(a)}=U_{(a)}/T$ in this representation. For $a\le 2\sqrt N$ all d
[... 12326 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:14:02

````
command:
cd /WORK; cat input/problem.json; head -c 6300 input/proposal_issue.md; cat input/proposal_comments.md; cat out/log.md out/sources.md; wc scripts/*; ls runs; cat scripts/probe.py

description:
Read problem statement, log and probe script
````

### TOOL RESULT  2026-12-31T09:14:02

````
{
 "id": "PC-091551",
 "no": 91551,
 "title": "Can the closest frequency pairs protect a square-root number of excitations optimally?",
 "summary": "Consider $N$ two-level emitters with independent detunings $\\omega_j$ uniform on $[0,1]$. Set $\\hbar=1$ and measure frequency in units of the disorder bandwidth. Write $\\sigma_j^-=|g\\rangle_j\\langle e|$,",
 "statement": "Consider $N$ two-level emitters with independent detunings $\\omega_j$ uniform on $[0,1]$. Set $\\hbar=1$ and measure frequency in units of the disorder bandwidth. Write $\\sigma_j^-=|g\\rangle_j\\langle e|$, $\\sigma_j^+=(\\sigma_j^-)^\\dagger$, $n_j=\\sigma_j^+\\sigma_j^-$ and $S^\\pm=\\sum_j\\sigma_j^\\pm$. With no driving and a single jump operator $\\sqrt{2/N}\\,S^-$, the Hamiltonian conditional on no emission is\n$$\n H=\\sum_{j=1}^N\\omega_j n_j-\\frac{i}{N}S^+S^- .\n$$\nFor each disorder sample let\n$$\n \\Gamma_{N,k}=\\min\\{-\\operatorname{Im} z:\n          z\\in\\operatorname{spec}(H|_{\\sum_j n_j=k})\\}.\n$$\nThis is the slowest amplitude decay rate in the sector with exactly $k$ excited emitters. For an eigenstate of width $\\Gamma$, the no-emission probability is $\\exp(-2\\Gamma t)$.\n\n**Prove or disprove that for $k=\\lfloor\\sqrt N\\rfloor$ the following convergence in probability holds over the detunings.**\n$$\n                     N^{3/2}\\Gamma_{N,k}\\longrightarrow 1/24 .\n$$",
 "best_known": "The Richardson equations [1] give a way to construct states. Driven random Dicke ensembles [2], multiply excited atomic chains [3], positional disorder [4] and frequency tuning in a half-waveguide [5] offer related settings. We found no determination of this extreme width at the stated excitation scale.\n\nWrite $d_{(a)}$ for the $a$th smallest of the $N-1$ internal spacings of the sorted detunings. Our [partial proof](https://github.com/DelicateNorman/random-detunings-collective-loss/blob/d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4/proof.md) gives\n$$\n A_{N,k}=\\frac N8\\sum_{a=1}^k d_{(a)}^2,\\qquad\n \\Pr\\{\\Gamma_{N,k}>(1+\\epsilon)A_{N,k}\\}\\to 0\n$$\nfor every fixed $\\epsilon>0$ and deterministic $1\\le k\\le\\sqrt N$. We prove $\\Gamma_{N,k}/A_{N,k}\\to1$ in probability for $k\\le N^{1/7}/\\log N$. At $k=\\lfloor\\sqrt N\\rfloor$, $N^{3/2}A_{N,k}\\to1/24$ in probability, leaving the lower bound on the actual width open.",
 "field": "quantum_physics",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "open_problem",
 "evidence": "N",
 "checked": "2026-12-31",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/nucl-th/0405011",
   "title": "Exactly solvable Richardson-Gaudin models for many-body quantum systems",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2507.19467",
   "title": "Persistent subradiant correlations in a random driven Dicke model",
   "role": "background"
  },
  {
   "url": "https://doi.org/10.1103/PhysRevLett.95.243602",
   "title": "Superradiance and Subradiance in an Inhomogeneously Broadened Ensemble of Two-Level Systems Coupled to a Low-Q Cavity",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/1812.09784",
   "title": "Theory of Subradiant States of a One-Dimensional Two-Level Atom Chain",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2609.03040",
   "title": "Stabilization of dark states in emitter arrays coupled to a half-waveguide",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2604.03576",
   "title": "Disorder-Induced Exponential Scaling of Subradiant Decay Rates",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xinglang Zhang",
   "affiliation": "Independent Researcher"
  },
  {
   "name": "Zhiqing Cui",
   "affiliation": "HKUST"
  }
 ],
 "community_issue": 15685,
 "url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/15685"
}# [Newly posed problem] Can the closest frequency pairs protect a square-root number of excitations optimally?
[... 13741 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:18:25

````
command:
cd /WORK; cat scripts/upper.py; tail -n 3 runs/upper_*.log | cut -c1-600; python3 -I -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"
cat > notes.md <<'E'
# notes PC-91551 (09:13 UTC start)
- Route A works, and simpler + stronger than the plan: no M needed. Theorem: for every kappa<4/7 and 1<=k<=N^kappa, Gamma/A -> 1 in prob.
- Parameters: kappa=4/7-theta (theta<=1/14), cluster scale s=N^{-8/7} (clusters <=8 points), Lam=7 L N^{1/7}, beta=||b||<=L k^{3/2}/N,
  g=k N^{-13/7-theta} (gap threshold in clusters >=3), d*=N^{-8/7-theta} (gap threshold in 2-clusters). Key small number Lam*beta.
- Tight pairs (gap<d*): dichotomy from R_1 psi=r_1 psi; singlet identity has errors RELATIVE to N d_a (P_T b<=2Nd, P_T psi<=3 Lam N d). Bessel -> beta^2>=(1-o)N^2/8 sum d^2.
- non-S pairs: sum p_S <= (N d*)^2 (1+4Lam)^2 k (sum over sites, not count*sup: count*sup fails for d* this large).
- Obstacle beyond 4/7: term k beta^2/(N g) in clusters of >=3 points against their number N^3 g s.
- Upper bound (Richardson) works for all k<=N^kappa, kappa<1.
E

description:
Check Richardson script, software versions, and save notes
````

### TOOL RESULT  2026-12-31T09:18:25

````
import numpy as np,sys
N=int(sys.argv[1]); rng=np.random.default_rng(N); k=int(N**.5)
w=np.sort(rng.random(N)); g=np.diff(w); A=N/8*(np.sort(g)[:k]**2).sum()
# isolated: neighbour gaps both > cut (disjoint pairs)
L=np.r_[1,g[:-1]]; Rr=np.r_[g[1:],1]; cut=1/(N*np.log(N)**2)
ok=np.where(np.minimum(L,Rr)>cut)[0]; a=ok[np.argsort(g[ok])[:k]]
d=g[a]; m=(w[a]+w[a+1])/2; t=1j*N*(-d*d/4)/2
def F(t):
    z=m+t; S=np.array([ (1/(zz-w)).sum()-1/(zz-w[i])-1/(zz-w[i+1]) for zz,i in zip(z,a)])
    D=z[:,None]-z[None]; np.fill_diagonal(D,np.inf); return .5*(1j*N-S+2*(1/D).sum(1))*(t*t-d*d/4)
for it in range(12):
    n=F(t); e=np.max(abs(n-t)/abs(n)); t=n
    if e<1e-12: break
print(N,k,'iters',it,'relerr %.1e'%e,'N^1.5*width %.5f'%(N**1.5*-t.imag.sum()),'N^1.5*A %.5f'%(N**1.5*A),'1/24=%.5f'%(1/24),
 'triples<=N^-1.5:',int((w[2:]-w[:-2]<=N**-1.5).sum()),'4-clusters(all gaps<=N^-6/5):',int(((g[2:]<N**-1.2)&(g[1:-1]<N**-1.2)&(g[:-2]<N**-1.2)).sum()),'sqrtN',k,
 'sum_{g>4N^-1.5}(Ng)^-2/N^1.5 %.3f'%((1/(N*g[g>4*N**-1.5])**2).sum()/N**1.5))
==> runs/upper_1000.log <==
1000 31 iters 11 relerr 1.9e+00 N^1.5*width 1.11360 N^1.5*A 0.05535 1/24=0.04167 triples<=N^-1.5: 0 4-clusters(all gaps<=N^-6/5): 8 sqrtN 31 sum_{g>4N^-1.5}(Ng)^-2/N^1.5 0.163

==> runs/upper_10000.log <==
10000 100 iters 9 relerr 3.8e-13 N^1.5*width 0.04578 N^1.5*A 0.04533 1/24=0.04167 triples<=N^-1.5: 0 4-clusters(all gaps<=N^-6/5): 43 sqrtN 100 sum_{g>4N^-1.5}(Ng)^-2/N^1.5 0.206

==> runs/upper_100000.log <==
100000 316 iters 7 relerr 7.7e-15 N^1.5*width 0.04144 N^1.5*A 0.03934 1/24=0.04167 triples<=N^-1.5: 1 4-clusters(all gaps<=N^-6/5): 73 sqrtN 316 sum_{g>4N^-1.5}(Ng)^-2/N^1.5 0.233

==> runs/upper_400000.log <==
400000 632 iters 5 relerr 8.6e-13 N^1.5*width 0.03846 N^1.5*A 0.03756 1/24=0.04167 triples<=N^-1.5: 1 4-clusters(all gaps<=N^-6/5): 156 sqrtN 632 sum_{g>4N^-1.5}(Ng)^-2/N^1.5 0.242
3.12.9 2.3.4 1.16.3 1.4.1 1.14.0
````

### TOOL CALL Bash  2026-12-31T09:19:46

````
command:
cd /WORK/out; mkdir -p runs; cat > verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: slowest collective decay of k excitations with random detunings.

Run:  python3 -I verify.py      (about one minute, one core)
Exact parts use Gaussian rationals or Fractions. Floating-point parts are labelled "float".
The limit theorems (claims 1 and 2) rest on the written proof in proof.md. The program tests
their exponent bookkeeping exactly, and it says so in the claim line.
"""
import sys, itertools, math
from fractions import Fraction as Fr
import numpy as np

ok_all = True
def report(n, good, text):
    global ok_all
    ok_all &= bool(good)
    print("CLAIM %s: %s  %s" % (n, "PASS" if good else "FAIL", text), flush=True)

# ---------------------------------------------------------------- exact sparse operators
class Op:
    """Sparse matrix over the Gaussian rationals: {(row, col): (re, im)}."""
    __slots__ = ("m",)
    def __init__(s, m=None): s.m = m or {}
    def __add__(s, o):
        r = dict(s.m)
        for key, (a, b) in o.m.items():
            c, d = r.get(key, (0, 0)); v = (a + c, b + d)
            if v == (0, 0): r.pop(key, None)
            else: r[key] = v
        return Op(r)
    def scale(s, re, im=0):
        if re == 0 and im == 0: return Op()
        return Op({q: (a*re - b*im, a*im + b*re) for q, (a, b) in s.m.items()})
    def __neg__(s): return s.scale(Fr(-1))
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        rows = {}
        for (i, j), v in o.m.items(): rows.setdefault(i, []).append((j, v))
        r = {}
        for (i, j), (a, b) in s.m.items():
            for l, (c, d) in rows.get(j, ()):
                x, y = r.get((i, l), (0, 0)); r[(i, l)] = (x + a*c - b*d, y + a*d + b*c)
        return Op({q: v for q, v in r.items() if v != (0, 0)})
    def dag(s): return Op({(j, i): (a, -b) for (i, j), (a, b) in s.m.items()})
    def zero(s): return not s.m

def comm(a, b): return a*b - b*a

class Sys:
    def __init__(s, w):
        N = s.N = len(w); s.w = w; dim = 2**N
        s.one = Op({(q, q): (Fr(1), Fr(0)) for q in range(dim)})
        s.sm = [Op({(q ^ (1 << j), q): (Fr(1), Fr(0)) for q in range(dim) if q >> j & 1}) for j in range(N)]
        s.sp = [a.dag() for a in s.sm]
        s.n = [p*m for p, m in zip(s.sp, s.sm)]
        s.Sm = s.tot(s.sm); s.Sp = s.Sm.dag(); s.num = s.tot(s.n)
        s.D = s.tot([s.n[j].scale(w[j]) for j in range(N)])
        s.H = s.D + (s.Sp*s.Sm).scale(Fr(0), Fr(-1, N))
        s.sz = [s.one - s.n[j].scale(Fr(2)) for j in range(N)]          # 1 - 2 n_j
    def tot(s, L):
        r = Op()
        for x in L: r = r + x
        return r
    def P1(s, i, j):                                                     # swap minus one
        return s.sp[i]*s.sm[j] + s.sp[j]*s.sm[i] + (s.sz[i]*s.sz[j] - s.one).scale(Fr(1, 2))
    def R(s, j, wrong=False):
        r = s.n[j]
        for i in range(s.N):
            if i != j:
                c = Fr(-1, s.N)/(s.w[j] - s.w[i])
                if wrong and (i, j) in ((0, 1),): c = -c
                r = r + s.P1(i, j).scale(Fr(0), c)
        return r

W5 = [Fr(1, 17), Fr(3, 13), Fr(19, 47), Fr(20, 47), Fr(8, 9)]

def exponents():
    """Every relative error is (power of log N) * N^e, e affine in (theta, x), k = N^x, on the polygon
    0 <= theta <= 1/14, 0 <= x <= 4/7 - theta.  Test e <= -theta/2 at its four vertices (exact)."""
    F = Fr; V = [(F(0), F(0)), (F(0), F(4, 7)), (F(1, 14), F(0)), (F(1, 14), F(1, 2))]
    s = lambda t, x: F(-8, 7); g = lambda t, x: x - F(13, 7) - t; ds = lambda t, x: F(-8, 7) - t
    Lam = lambda t, x: F(1, 7); be = lambda t, x: F(3, 2)*x - 1
    T = {
     "9-point clusters":            lambda t, x: 9 + 8*s(t, x),
     "beta":                        be,
     "Lam*beta":                    lambda t, x: Lam(t, x) + be(t, x),
     "g/s":                         lambda t, x: g(t, x) - s(t, x),
     "class II count/k (Markov)":   lambda t, x: 3 + g(t, x) + s(t, x) - x + t/2,
     "class III, quadratic":        lambda t, x: 2*be(t, x) - 1 - g(t, x),
     "class III, linear":           lambda t, x: be(t, x) - g(t, x)/2 - x,
     "class IV, quadratic":         lambda t, x: 2*be(t, x) - 1 - ds(t, x),
     "class IV, linear":            lambda t, x: be(t, x) - ds(t, x)/2 - x,
     "Lam*N*dstar":                 lambda t, x: Lam(t, x) + 1 + ds(t, x)}
    good = True
    for name, e in T.items():
        good &= all(e(t, x) <= -t/2 for t, x in V)
    # negative control: beyond 4/7 the same choice of parameters must fail
    bad = any(e(F(0), F(3, 5)) > 0 for e in T.values())
    return good, bad, len(T)

# ---------------------------------------------------------------- float part
def build(w):
    N = len(w); dim = 2**N; st = np.arange(dim); sm = []
    for j in range(N):
        A = np.zeros((dim, dim)); q = st[(st >> j) & 1 == 1]; A[q ^ (1 << j), q] = 1; sm.append(A)
    return sm

def finite_checks(w, k, link):
    """All lemma inequalities of the lower bound with their explicit constants, on every eigenvector (float)."""
    N = len(w); w = np.sort(w); sm = build(w); dim = 2**N; I = np.eye(dim)
    n = [a.T@a for a in sm]; Sm = sum(sm)
    H = sum(w[j]*n[j] for j in range(N)) - 1j/N*Sm.T@Sm
    P1 = lambda i, j: sm[i].T@sm[j] + sm[j].T@sm[i] + ((I-2*n[i])@(I-2*n[j]) - I)/2
    R = [n[j] - 1j/N*sum(P1(i, j)/(w[j]-w[i]) for i in range(N) if i != j) for j in range(N)]
    cl = [[0]]
    for j in range(1, N):
        if w[j]-w[j-1] <= link: cl[-1].append(j)
        else: cl.append([j])
    of = {j: c for c, C in enumerate(cl) for j in C}; m = max(map(len, cl))
    Lam = max(sum(1/(N*abs(w[i]-w[j])) for i in range(N) if of[i] != of[j]) for j in range(N))
    idx = np.array([q for q in range(dim) if bin(q).count("1") == k])
    ev, V = np.linalg.eig(H[np.ix_(idx, idx)])
    pairs = [C for C in cl if len(C) == 2]
    worst = 1e9; nS = 0; sharp = 1e9; tol = 1e-8
    s2 = math.sqrt(2)
    for q in range(len(ev)):
        psi = np.zeros(dim, complex); psi[idx] = V[:, q]; psi /= np.linalg.norm(psi)
        b = Sm@psi; be = np.linalg.norm(b); G = -ev[q].imag
        res = []                                            # slack of each inequality, must be >= 0
        res.append(tol - abs(be*be - N*G))
        r = [np.vdot(psi, Rj@psi) for Rj in R]
        res.append(1e-6 - max(np.linalg.norm(Rj@psi - x*psi) for Rj, x in zip(R, r)))
        tot = sum(np.linalg.norm(sum(sm[j]@psi for j in C))**2 for C in cl)
        res.append(4*m*(1+4*Lam)**2*k*be**2 - tot)                                     # Lemma 4
        ys = [((I-2*n[j])@sm[i]@psi, c) for c, C in enumerate(cl) for i in C for j in C if i != j]
        if ys:
            Y = np.array([y for y, _ in ys]); lhs = np.linalg.norm(Y.conj()@b)**2
            res.append((m*(m-1) + (m-1)*(2*be**2+10*be)*Lam)*be**2 - lhs)              # Lemma 6
        chis = []; rhs2 = 0.; ideal = 0.; nonS = 0.
        for a in pairs:
            i, j = a; d = w[j]-w[i]; al = 2/(N*d)
            gg = (I-n[i])@(I-n[j]); up = (sm[i].T - sm[j].T)/s2
            PS = up@gg@up.T; PT = I - PS
            pS = np.linalg.norm(PS@psi)**2; pT = np.linalg.norm(PT@psi)
            chi = gg@up.T@psi
            if abs(r[i]) >= al/2:
                nS += 1; lam = 1 + 2*Lam; eps = lam*N*d
                res.append(eps - pT + tol)                                             # Lemma 5
                res.append(N*d*(1 + lam*be) - np.linalg.norm(PT@b) + tol)
                low = N*d*(0.5*(1-2*eps**2) - 2*be**2*lam - 2*be*(1+lam*be) - s2*lam*be)
                res.append(s2*abs(np.vdot(b, chi)) - low + tol)                         # Lemma 7
                chis.append(np.vdot(b, chi)); rhs2 += (max(low, 0)/s2)**2; ideal += N*N*d*d/8
            else:
                nonS += pS
        if pairs:
            dm = max(w[a[1]]-w[a[0]] for a in pairs)
            res.append((N*dm)**2*(1+4*Lam)**2*k - nonS + tol)                           # Lemma 5, other pairs
        if chis:
            up2 = (1 + (2*be**2+6*be)*Lam)*be**2
            res.append(up2 - sum(abs(c)**2 for c in chis) + tol); res.append(up2 - rhs2 + tol)
            if len(chis) == k: sharp = min(sharp, be*be/ideal)
        worst = min(worst, min(res))
    return worst, nS, len(ev), sharp

def gamma_matrix(w, k):
    N = len(w); S = list(itertools.combinations(range(N), k)); ix = {s: i for i, s in enumerate(S)}
    H = np.zeros((len(S),)*2, complex)
    for s, i in ix.items():
        H[i, i] = sum(w[list(s)]) - 1j*k/N
        for a in s:
            for c in range(N):
                if c not in s: H[i, ix[tuple(sorted(set(s)-{a} | {c}))]] = -1j/N
    return np.linalg.eigvals(H)

def richardson(w, a, itmax=60):
    """Fixed point of the Richardson equations near the midpoints of the pairs (a, a+1), sorted w (float)."""
    N = len(w); d = w[a+1]-w[a]; m = (w[a]+w[a+1])/2; t = -1j*N*d*d/8
    def Rf(t):
        z = m+t; S = np.empty(len(a), complex)
        for q, i in enumerate(a):
            v = z[q]-w; v[i] = np.inf; v[i+1] = np.inf; S[q] = (1/v).sum()
        Z = z[:, None]-z[None]; np.fill_diagonal(Z, np.inf)
        return S - 2*(1/Z).sum(1)
    for it in range(itmax):
        new = .5*(1j*N-Rf(t))*(t*t-d*d/4); e = np.max(abs(new-t)/abs(new)); t = new
        if e < 1e-13: break
    resid = np.max(abs(2*t/(t*t-d*d/4) + Rf(t) - 1j*N))/N
    return m, d, t, resid

def permanent_dev(rng):
    """Permanent lemma: |p(I)| >= |p(I minus i)|/2 when off-diagonal absolute row sums are below 1/4 (float)."""
    def per(M):
        q = len(M)
        return sum(np.prod([M[i, p[i]] for i in range(q)]) for p in itertools.permutations(range(q))) if q else 1
    worst = 9
    for _ in range(200):
        q = rng.integers(2, 6); M = rng.normal(size=(q, q)) + 1j*rng.normal(size=(q, q)); np.fill_diagonal(M, 0)
        M *= (.2499/abs(M).sum(1))[:, None]; np.fill_diagonal(M, 1)
        worst = min(worst, abs(per(M))/abs(per(M[1:, 1:])))
    return worst

def main():
    rng = np.random.default_rng(20261231)
    # ---- claims 1, 2
    good, bad, cnt = exponents()
    th = Fr(1, 14); lim = Fr(1, 8)*Fr(1, 3)
    report(1, good and Fr(4, 7)-th == Fr(1, 2) and lim == Fr(1, 24),
           "[limit 1/24 at k=floor(sqrt N): PROVED IN proof.md] tested here: theta=1/14 gives k<=N^(1/2), constant (1/8)(1/3)=1/24, exponents exact")
    report(2, good and bad,
           "[Gamma/A -> 1 for k<=N^kappa, kappa<4/7: PROVED IN proof.md] tested here: %d error exponents <= -theta/2 at all vertices, control beyond 4/7 fails as it must" % cnt)
    # ---- claim 3: charges, exact
    S = Sys(W5); N = S.N; R = [S.R(j) for j in range(N)]
    c1 = all(comm(R[a], R[b]).zero() for a in range(N) for b in range(a))
    c2 = all(comm(R[a], S.H).zero() for a in range(N))
    lin = S.tot([R[j].scale(S.w[j]) for j in range(N)])
    c3 = (lin - S.H - (S.num*(S.num - S.one.scale(Fr(1+N)))).scale(Fr(0), Fr(-1, N))).zero()
    c4 = all((comm(S.Sm, R[j]) - S.sm[j]).zero() for j in range(N))
    C = [1, 2, 3]
    ext = S.tot([S.n[j] for j in C]) + S.tot([S.P1(i, j).scale(Fr(0), Fr(-1, N)/(S.w[j]-S.w[i])) for j in C for i in (0, 4)])
    c5 = (S.tot([R[j] for j in C]) - ext).zero()
    neg = not comm(S.R(1, wrong=True), R[0]).zero()
    report(3, c1 and c2 and c3 and c4 and c5 and neg,
           "[exact, N=5] charges commute with each other and with H, sum w_j R_j = H + const, [S^-,R_j]=s_j^-, internal couplings cancel in clusters. Control: one flipped sign breaks it")
    # ---- claim 4: balance identities, exact
    def balance(X, comD):
        L = X*S.H - S.H.dag()*X
        A = comm(X, S.Sp); B = comm(S.Sm, X)
        rhs = (S.Sp*X*S.Sm).scale(Fr(2)) + A*S.Sm + S.Sp*B
        return (L - comD - rhs.scale(Fr(0), Fr(-1, N))).zero()
    g = True
    for i, j in itertools.permutations(range(N), 2):
        X = S.sp[i]*S.sm[j]
        g &= balance(X, X.scale(S.w[j]-S.w[i]))
        g &= (comm(X, S.Sp) - S.sp[i]*S.sz[j]).zero() and (comm(S.Sm, X) - S.sz[i]*S.sm[j]).zero()
    for i, j, l, m in itertools.permutations(range(N), 4):
        if (i, j, l, m)[0] > 1: continue
        X = S.sp[i]*S.sz[j]*S.sz[l]*S.sm[m]; g &= balance(X, X.scale(S.w[m]-S.w[i]))
        gj, gl = S.one-S.n[j], S.one-S.n[l]
        X = S.sp[i]*gj*gl*S.sm[m]; g &= balance(X, X.scale(S.w[m]-S.w[i]))
        g &= (comm(X, S.Sp) - S.sp[i]*(gj*gl*S.sz[m] - S.sp[j]*gl*S.sm[m] - gj*S.sp[l]*S.sm[m])).zero()
    # singlet operators on sites 0,1, multiplied by 2 or sqrt2 factors so that they stay rational
    a, bb = 0, 1; ga, gb = S.one-S.n[a], S.one-S.n[bb]; gg = ga*gb
    um, up = S.sp[a]-S.sp[bb], S.sp[a]+S.sp[bb]                 # sqrt2 |S><gg| = um gg, sqrt2 |T><gg| = up gg
    PS = (um*gg*um.dag()).scale(Fr(1, 2)); PT0 = (up*gg*up.dag()).scale(Fr(1, 2)); Pee = S.n[a]*S.n[bb]
    O = (up*gg*um.dag()).scale(Fr(1, 2)); de = S.w[a]-S.w[bb]
    g &= (S.P1(a, bb) + PS.scale(Fr(2))).zero() and (PS + PT0 + Pee + gg - S.one).zero()
    g &= balance(O, (PT0-PS).scale(de/2))
    chi2 = gg*um.dag()                                          # sqrt2 * |gg><S|
    ee2 = S.sp[a]*S.sp[bb]*gg*um.dag()                          # sqrt2 * |ee><S|
    g &= (comm(S.Sm, O) - chi2).zero() and (comm(O, S.Sp) + ee2).zero()
    g &= (chi2 - (gb*S.sm[a] - ga*S.sm[bb])).zero()
    ph = S.sm[a]+S.sm[bb]; g &= (ph.dag()*ph - (PT0+Pee).scale(Fr(2))).zero()
    neg = not balance(O, (PT0-PS).scale(de))
    report(4, g and neg, "[exact, N=5] two-point identity, its four-site versions, singlet identity, pair projections. Control: a wrong factor 2 in the detuning term fails")
    # ---- claim 5: Richardson
    good5 = True
    vac = Op({(0, 0): (Fr(1), Fr(0))})
    def inv(z, w):
        x, y = z[0]-w, z[1]; q = x*x+y*y; return (x/q, -y/q)
    zs = [(Fr(1, 3), Fr(-1, 7)), (Fr(2, 5), Fr(-2, 9)), (Fr(5, 7), Fr(-1, 11))]
    for k in (1, 2, 3):
        B = [S.tot([S.sp[j].scale(*inv(z, S.w[j])) for j in range(N)]) for z in zs[:k]]
        def prod(skip=None):
            v = vac
            for q in range(k):
                if q != skip: v = B[q]*v
            return v
        Psi = prod(); rhs = Op()
        for q in range(k):
            cr = sum(inv(zs[q], w)[0] for w in S.w); ci = sum(inv(zs[q], w)[1] for w in S.w)
            for r in range(k):
                if r != q:
                    x, y = inv((zs[q][0]-zs[r][0], zs[q][1]-zs[r][1]), 0); cr -= 2*x; ci -= 2*y
            rhs = rhs + (S.Sp*prod(q)).scale(cr, ci-N)          # coefficient minus iN
        E = (sum(z[0] for z in zs[:k]), sum(z[1] for z in zs[:k]))
        good5 &= (S.H*Psi - Psi.scale(*E) - rhs.scale(Fr(0), Fr(-1, N))).zero()
    pd = permanent_dev(rng)
    w = np.array([.1, .1007, .3, .45, .452, .7, .81, .8112, .97]); m, d, t, rs = richardson(w, np.array([0, 3, 6]))
    ev = gamma_matrix(w, 3); z = (m+t).sum(); small = abs(ev-z).min(); ismin = abs((-ev.imag).min() + t.sum().imag)
    out = []
    for N1 in (10**4, 10**5):
        w1 = np.sort(rng.random(N1)); k1 = math.isqrt(N1); gp = np.diff(w1); le = np.r_[1, gp[:-1]]; ri = np.r_[gp[1:], 1]
        cut = 1/(N1*math.log(N1)**2); iso = np.where(np.minimum(le, ri) > cut)[0]; aa = np.sort(iso[np.argsort(gp[iso])[:k1]])
        m, d, t, r1 = richardson(w1, aa); A = N1/8*(np.sort(gp)[:k1]**2).sum()
        out.append((N1, k1, r1, -t.imag.sum()/(N1/8*(d*d).sum()), -t.imag.sum()/A))
    fl = all(o[2] < 1e-9 and .9 < o[3] < 1.1 for o in out)
    for o in out: print("   float: N=%d k=%d  equation residual/N %.1e  width/(N/8 sum d^2 over chosen pairs) %.4f  width/A %.4f" % o)
    print("   float: N=9 k=3 root sum is an eigenvalue to %.1e and has the smallest width to %.1e. Permanent ratio min %.3f" % (small, ismin, pd))
    report(5, good5 and pd >= .5 and rs < 1e-10 and small < 1e-10 and ismin < 1e-10 and fl,
           "[exact, N=5, k=1,2,3] H Psi - (sum z) Psi = -(i/N) S^+ sum_a (c_a - iN) Psi_a for arbitrary roots. [float] solutions at k=floor(sqrt N) follow the pair formula within 10 percent")
    # ---- claim 6: finite inequalities, float
    worst = 9; nS = nv = 0; sh = 9; runs = 0
    for N1, k1, tr in ((6, 2, 12), (7, 2, 8), (7, 3, 8), (8, 3, 3), (8, 4, 2)):
        for q in range(tr):
            base = np.sort(rng.random(N1)); w = base.copy(); d0 = 10.**(-rng.integers(2, 5))
            w[1] = w[0]+d0*(1+rng.random())/2
            if q % 2: w[3] = w[2]+d0*(1+rng.random())/2
            if q % 4 == 3: w[4] = w[3]+3*d0*rng.random()
            a, b, c, d = finite_checks(w, k1, 4*d0)
            worst = min(worst, a); nS += b; nv += c; runs += 1
    shr = []
    for k1, prs in ((1, 1), (2, 2), (3, 3)):
        w = np.array([.11, .11+3e-5, .4, .4+5e-5, .77, .77+4e-5, .95, .23]); w = w[:2*k1].tolist()+[.95, .23]
        w = np.array(w); g0 = (-gamma_matrix(np.sort(w), k1).imag).min(); dd = [3e-5, 5e-5, 4e-5][:k1]
        shr.append(g0/(len(w)/8*sum(x*x for x in dd)))
    print("   float: %d systems, %d eigenvectors, %d singlet-type pairs, smallest slack %.2e. Width over (N/8) sum d^2 with k planted pairs: %s"
          % (runs, nv, nS, worst, " ".join("%.5f" % x for x in shr)))
    neg = all(x < 1.9 for x in shr)      # the constant N/4 in place of N/8 would need ratios >= 2
    report(6, worst >= 0 and nS > 50 and all(abs(x-1) < .01 for x in shr) and neg,
           "[float, test and not proof] every inequality of the lower bound, with its explicit constant, holds on all eigenvectors tested. Constant N/8 is attained within 1 percent. Control: N/4 is refuted")
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)

if __name__ == "__main__": main()
E
time python3 -I verify.py > check_output.txt 2>&1; tail -c 3500 check_output.txt

description:
Write and run the checker
````

### TOOL RESULT  2026-12-31T09:19:52

````
real	0m6.511s
user	0m6.423s
sys	0m0.084s
CLAIM 1: PASS  [limit 1/24 at k=floor(sqrt N): PROVED IN proof.md] tested here: theta=1/14 gives k<=N^(1/2), constant (1/8)(1/3)=1/24, exponents exact
CLAIM 2: PASS  [Gamma/A -> 1 for k<=N^kappa, kappa<4/7: PROVED IN proof.md] tested here: 10 error exponents <= -theta/2 at all vertices, control beyond 4/7 fails as it must
CLAIM 3: PASS  [exact, N=5] charges commute with each other and with H, sum w_j R_j = H + const, [S^-,R_j]=s_j^-, internal couplings cancel in clusters. Control: one flipped sign breaks it
CLAIM 4: PASS  [exact, N=5] two-point identity, its four-site versions, singlet identity, pair projections. Control: a wrong factor 2 in the detuning term fails
   float: N=10000 k=100  equation residual/N 1.3e-13  width/(N/8 sum d^2 over chosen pairs) 0.9953  width/A 1.0567
   float: N=100000 k=316  equation residual/N 3.8e-14  width/(N/8 sum d^2 over chosen pairs) 0.9992  width/A 1.0343
   float: N=9 k=3 root sum is an eigenvalue to 1.3e-15 and has the smallest width to 1.2e-15. Permanent ratio min 0.938
CLAIM 5: PASS  [exact, N=5, k=1,2,3] H Psi - (sum z) Psi = -(i/N) S^+ sum_a (c_a - iN) Psi_a for arbitrary roots. [float] solutions at k=floor(sqrt N) follow the pair formula within 10 percent
   float: 33 systems, 936 eigenvectors, 420 singlet-type pairs, smallest slack -3.17e-07. Width over (N/8) sum d^2 with k planted pairs: 1.00000 1.00000 1.00000
CLAIM 6: FAIL  [float, test and not proof] every inequality of the lower bound, with its explicit constant, holds on all eigenvectors tested. Constant N/8 is attained within 1 percent. Control: N/4 is refuted
SOME CLAIM FAILED
````

## ASSISTANT  2026-12-31T09:19:56

The slack of -3.2e-07 could be rounding or a wrong inequality, so I'll find out which one failed before I touch any tolerance.

### TOOL CALL Bash  2026-12-31T09:19:59

````
command:
cd /WORK; cat > scripts/diag.py <<'E'
import re,sys
src=open(sys.argv[1]).read()
# label each residual by order and print negatives with context
src=src.replace("worst = min(worst, min(res))","worst = min(worst, min(res)); NEG.append((min(res),int(np.argmin(res)),len(res),be,Lam,abs(be*be-N*G),max(np.linalg.norm(Rj@psi-x*psi) for Rj,x in zip(R,r)),max(np.linalg.norm(Rj,2) for Rj in R),np.min(abs(ev-ev[q])[np.arange(len(ev))!=q])))")
ns={'NEG':[],'__name__':'x'}; exec(compile(src,'v','exec'),ns); 
try: ns['main']()
except SystemExit: pass
N=[x for x in ns['NEG'] if x[0]<0]; print(len(N),'negative of',len(ns['NEG']))
for x in sorted(N)[:12]: print("slack %.2e idx %d/%d beta %.2e Lam %.1f |b2-NG| %.1e resR %.1e normR %.1e evgap %.1e"%x)
E
python3 -I scripts/diag.py out/verify.py | tail -13

description:
Identify which inequality gives negative slack
````

### TOOL RESULT  2026-12-31T09:20:37

````
CLAIM 1: PASS  [limit 1/24 at k=floor(sqrt N): PROVED IN proof.md] tested here: theta=1/14 gives k<=N^(1/2), constant (1/8)(1/3)=1/24, exponents exact
CLAIM 2: PASS  [Gamma/A -> 1 for k<=N^kappa, kappa<4/7: PROVED IN proof.md] tested here: 10 error exponents <= -theta/2 at all vertices, control beyond 4/7 fails as it must
CLAIM 3: PASS  [exact, N=5] charges commute with each other and with H, sum w_j R_j = H + const, [S^-,R_j]=s_j^-, internal couplings cancel in clusters. Control: one flipped sign breaks it
CLAIM 4: PASS  [exact, N=5] two-point identity, its four-site versions, singlet identity, pair projections. Control: a wrong factor 2 in the detuning term fails
   float: N=10000 k=100  equation residual/N 1.3e-13  width/(N/8 sum d^2 over chosen pairs) 0.9953  width/A 1.0567
   float: N=100000 k=316  equation residual/N 3.8e-14  width/(N/8 sum d^2 over chosen pairs) 0.9992  width/A 1.0343
   float: N=9 k=3 root sum is an eigenvalue to 1.3e-15 and has the smallest width to 1.2e-15. Permanent ratio min 0.938
CLAIM 5: PASS  [exact, N=5, k=1,2,3] H Psi - (sum z) Psi = -(i/N) S^+ sum_a (c_a - iN) Psi_a for arbitrary roots. [float] solutions at k=floor(sqrt N) follow the pair formula within 10 percent
   float: 33 systems, 936 eigenvectors, 420 singlet-type pairs, smallest slack -3.17e-07. Width over (N/8) sum d^2 with k planted pairs: 1.00000 1.00000 1.00000
CLAIM 6: FAIL  [float, test and not proof] every inequality of the lower bound, with its explicit constant, holds on all eigenvectors tested. Constant N/8 is attained within 1 percent. Control: N/4 is refuted
SOME CLAIM FAILED
1 negative of 936
slack -3.17e-07 idx 1/5 beta 1.90e+00 Lam 3.5 |b2-NG| 5.8e-15 resR 1.3e-06 normR 1.5e+04 evgap 7.2e-06
````

### TOOL CALL Bash  2026-12-31T09:20:49

````
command:
cd /WORK; cat > scripts/patch1.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("""        res.append(1e-6 - max(np.linalg.norm(Rj@psi - x*psi) for Rj, x in zip(R, r)))
""","""        joint = max(joint, max(np.linalg.norm(Rj@psi - x*psi)/z for Rj, x, z in zip(R, r, nR)))
""")
r("    worst = 1e9; nS = 0; sharp = 1e9; tol = 1e-8\n","""    worst = 1e9; nS = 0; sharp = 1e9; tol = 1e-8
    # precondition: the numerical vector is a joint eigenvector, residual relative to the size of the charge
    joint = 0.; nR = [max(1., abs(Rj).sum(1).max()) for Rj in R]
""")
r("    return worst, nS, len(ev), sharp\n","    return worst, nS, len(ev), joint\n")
r("            if len(chis) == k: sharp = min(sharp, be*be/ideal)\n","")
r("; ideal = 0.; nonS = 0.","; nonS = 0.")
r("; ideal += N*N*d*d/8","")
r("nS = 0; sharp = 1e9; tol","nS = 0; tol")
r("sh = 9; runs = 0","jt = 0.; runs = 0")
r("nv += c; runs += 1","nv += c; jt = max(jt, d); runs += 1")
r("smallest slack %.2e. Width over","smallest slack %.2e, joint eigenvector residual relative to the charge norm %.1e. Width over")
r("% (runs, nv, nS, worst, ","% (runs, nv, nS, worst, jt, ")
r("report(6, worst >= 0 and nS","report(6, worst >= 0 and jt < 1e-8 and nS")
r("(about one minute, one core)","(about ten seconds, one core)")
open(p,'w').write(s)
E
python3 -I scripts/patch1.py out/verify.py && cd out && time python3 -I verify.py > check_output.txt; echo exit $?; tail -3 check_output.txt

description:
Separate the numerical precondition and rerun the checker
````

### TOOL RESULT  2026-12-31T09:20:55

````
real	0m6.503s
user	0m6.400s
sys	0m0.100s
exit 0
   float: 33 systems, 936 eigenvectors, 420 singlet-type pairs, smallest slack 1.00e-08, joint eigenvector residual relative to the charge norm 9.3e-11. Width over (N/8) sum d^2 with k planted pairs: 1.00000 1.00000 1.00000
CLAIM 6: PASS  [float, test and not proof] every inequality of the lower bound, with its explicit constant, holds on all eigenvectors tested. Constant N/8 is attained within 1 percent. Control: N/4 is refuted
ALL PASS
````

### TOOL CALL Bash  2026-12-31T09:21:09

````
command:
cd /WORK; mkdir -p out/src; cat > out/src/small_sizes.py <<'E'
"""Independent small-size test: exact diagonalization of H in the k sector against A_{N,k} (float).
Usage: python3 -I small_sizes.py N k samples seed"""
import sys, itertools, numpy as np
N, k, T, seed = map(int, sys.argv[1:]); rng = np.random.default_rng(seed)
S = np.array(list(itertools.combinations(range(N), k))); M = np.zeros((len(S), N)); M[np.arange(len(S))[:, None], S] = 1
ov = M@M.T; C = (ov == k-1)*(-1j/N); q = []           # one-site exchange when two configurations share k-1 sites
for _ in range(T):
    w = np.sort(rng.random(N)); ev = np.linalg.eigvals(np.diag(M@w - 1j*k/N) + C)
    d = np.sort(np.diff(w)); q.append(-ev.imag.max()/(N/8*(d[:k]**2).sum()))
print(N, k, T, "Gamma/A min, median, max: %.4f %.4f %.4f" % (min(q), np.median(q), max(q)))
E
export OMP_NUM_THREADS=1
cat > scripts/patch2.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("nS += 1; lam = 1 + 2*Lam","lam = 1 + 2*Lam")
r("                chis.append(np","                nS += 1; npos += low > 0.25*N*d\n                chis.append(np")
r("nS = 0; tol","nS = npos = 0; tol")
r("return worst, nS, len(ev), joint","return worst, nS, len(ev), joint, npos")
r("a, b, c, d = finite_checks","a, b, c, d, e = finite_checks")
r("jt = max(jt, d); runs","jt = max(jt, d); npos += e; runs")
r("jt = 0.; runs = 0","jt = 0.; runs = npos = 0")
r("%d singlet-type pairs,","%d singlet-type pairs (%d with a lower bound above N d/4),")
r("(runs, nv, nS, worst","(runs, nv, nS, npos, worst")
r("and nS > 50","and npos > 10")
open(p,'w').write(s)
E
python3 -I scripts/patch2.py out/verify.py
P=out/src/small_sizes.py
(for a in "300 1 100 1" "1200 1 20 2" "24 2 60 3" "45 2 12 4" "18 3 20 5" "20 3 10 6"; do timeout 100 python3 -I $P $a > runs/ss_${a// /_}.log 2>&1 & done
(cd out; python3 -I verify.py > check_output.txt; echo exit $? ) & wait)
cat runs/ss_*; tail -3 out/check_output.txt

description:
Run small-size diagonalizations and checker in parallel
````

### TOOL CALL WebSearch  2026-12-31T09:21:10

````
query:
minimal decay width k excitations collective loss random detunings non-Hermitian Richardson-Gaudin closest frequency pairs singlet lower bound N^{-3/2}

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:21:11

````
query:
github.io OR zenodo OR thesis subradiant states inhomogeneous broadening smallest decay rate multi-excitation sector rigorous proof Gaudin charges random energies pairs

mode:
standard
````

### TOOL CALL Bash  2026-12-31T09:21:13

````
command:
cd /TOOLS; (timeout 100 python3 -I list_issues.py PC-91551 | cut -c1-300 | head -8) & (timeout 100 python3 -I list_issues.py PC-91551 --comments 15685 | cut -c1-300 | tail -12) & (timeout 100 python3 -I list_citing.py nucl-th/0405011 --grep subradian,dissipat,non-Hermitian,loss 2>&1 | cut -c1-200 | tail -30) & (timeout 100 python3 -I list_citing.py 2507.19467 --grep subradian,detuning,decay 2>&1 | cut -c1-200 | tail -8) & (timeout 100 python3 -I list_citing.py 1711.00828 --grep subradian,detuning,random,disorder,width,decay 2>&1 | cut -c1-200 | tail -12) & wait

description:
Repeat issue and citation searches in parallel
````

### TOOL RESULT  2026-12-31T09:21:44

````
exit 0
1200 1 20 Gamma/A min, median, max: 0.9995 1.0000 1.0000
18 3 20 Gamma/A min, median, max: 0.8864 0.9814 3.4626
20 3 10 Gamma/A min, median, max: 0.8168 0.9059 1.0626
24 2 60 Gamma/A min, median, max: 0.8555 0.9928 3.5446
300 1 100 Gamma/A min, median, max: 0.9718 1.0000 1.0000
45 2 12 Gamma/A min, median, max: 0.9590 0.9960 5.7975
   float: 33 systems, 936 eigenvectors, 420 singlet-type pairs (16 with a lower bound above N d/4), smallest slack 1.00e-08, joint eigenvector residual relative to the charge norm 9.3e-11. Width over (N/8) sum d^2 with k planted pairs: 1.00000 1.00000 1.00000
CLAIM 6: PASS  [float, test and not proof] every inequality of the lower bound, with its explicit constant, holds on all eigenvectors tested. Constant N/8 is attained within 1 percent. Control: N/4 is refuted
ALL PASS
````

### TOOL RESULT  2026-12-31T09:21:51

````
Web search results for query: "minimal decay width k excitations collective loss random detunings non-Hermitian Richardson-Gaudin closest frequency pairs singlet lower bound N^{-3/2}"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1711.00828v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2108.01677"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1711.00828v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2510.04267v1"},{"title":"Dissipative dynamics in open XXZ Richardson-Gaudin models","url":"https://ar5iv.labs.arxiv.org/html/2108.01677"},{"title":"Dissipative dynamics in open XXZ Richardson-Gaudin models","url":"https://arxiv.org/pdf/2108.01677"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1907.11576"},{"title":"Noisy Spins and the Richardson–Gaudin Model","url":"https://ar5iv.labs.arxiv.org/html/1711.00828"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1711.00828v1"},{"title":"Parity-Time Symmetric Spin-1/2 Richardson-Gaudin Models","url":"https://arxiv.org/pdf/2506.01110"}]

The search didn't turn up the specific result you're after, namely a minimal decay width for k excitations under random detunings or an N^{-3/2} singlet lower bound. The closest material is a family of papers on collective dissipation mapped to non-Hermitian Richardson-Gaudin models.

- **Rowlands and Lamacraft, "Noisy Spins and the Richardson–Gaudin Model" (arXiv:1711.00828):** This is the closest match to your setup. The authors use a mapping to a non-Hermitian integrable Richardson-Gaudin model to find the exact spectrum of the quantum master equation, and hence determine the decay rate. The spins relax only due to the differing frequencies, which corresponds to your random detunings. The paper's abstract and excerpts I saw don't include the k-excitation minimal width or the N^{-3/2} bound, so I can't confirm either.
- **Claeys and Lamacraft, "Dissipative dynamics in open XXZ Richardson-Gaudin models" (arXiv:2108.01677):** This paper treats collective gain, loss, and dephasing with a balanced gain and loss with equal strength g, whereas the dephasing is tuned by an independent prefactor g0. It is an exact Bethe-ansatz treatment of the same model class.
- **Power-law decay follow-up (arXiv:2510.04267):** This work considers time-dependent collective dissipation and reports that the approach to the steady state follows a power law. It is less relevant to a fixed-detuning, minimal-width question.

To find the exact k-excitation and N^{-3/2} statements, I would check the full text of arXiv:1711.00828 (v2) and any follow-ups citing it, using a query such as "Richardson-Gaudin superradiance decay width scaling."


````

### TOOL RESULT  2026-12-31T09:21:52

````
Web search results for query: "github.io OR zenodo OR thesis subradiant states inhomogeneous broadening smallest decay rate multi-excitation sector rigorous proof Gaudin charges random energies pairs"

Links: [{"title":"Controlled Dicke Subradiance from a Large Cloud of Two-Level Systems","url":"https://arxiv.org/pdf/1201.2274"},{"title":"Storage and release of subradiant excitations in a dense atomic cloud","url":"https://arxiv.org/pdf/2012.10222"},{"title":"Cooperativity in light scattering by cold atoms","url":"https://arxiv.org/pdf/1204.5598"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10591229"},{"title":"2025 Atoms b","url":"https://air.unimi.it/bitstream/2434/1174656/2/2025_Atoms_b.pdf"},{"title":"link.aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevA.106.053703"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10454238"},{"title":"Precise study of asymptotic physics with subradiant ultracold molecules","url":"https://arxiv.org/pdf/1407.4752"},{"title":"Delocalization transition for light in two dimensions","url":"https://arxiv.org/pdf/2604.22919"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2006.14020"}]

I ran one search, with the boolean operators and the Gaudin and random-energy terms removed, since the search tool doesn't support them. It found no rigorous proof of the smallest decay rate in the multi-excitation sector under inhomogeneous broadening, and nothing that uses Gaudin charges. The results are mostly physics papers with numerical or heuristic support.

- **Closest-pair picture (closest to your query):** A 2026 arXiv preprint on light in two dimensions reports that the minimum decay rate is reached by a subradiant mode localized on a pair of closest atoms in the sample. Its analytical result rests on an assumption that for each disorder realization, the minimum decay rate is given by the two-atom subradiant decay rate of the closest pair. That is an ansatz, not a proof.
- **Disordered ensembles:** A PRA 2024 paper (DOI 10.1103/PhysRevA.110.023709) analyzes the conditions where such subradiance-only decay occurs for ordered and disordered ensembles in one-, two-, and three-dimensional spatial configurations. I only saw the abstract-level text, so I can't confirm its methods.
- **Inhomogeneous broadening as a control knob:** An earlier cold-atom paper (arXiv 1201.2274) treats inhomogeneous broadening as a random driving field that couples super- and subradiant states. It is experimental and numerical, not a bound on the smallest rate.
- **Exact results in a related setting:** A waveguide-QED preprint (arXiv 2006.14020) gives theorems with proofs in its supplement. Those concern symmetry sectors and singularity conditions for a chain of qubits, not random energies or Gaudin structure.

For the specific claim, I'd search arXiv or Zenodo directly for Gaudin-model or integrable approaches to collective decay, and for random-energy or pair-model analyses of subradiance.


````

### TOOL RESULT  2026-12-31T09:22:07

````
0 issue(s) name PC-91551
0 issue(s) name PC-91551
[1]   Done                    ( timeout 100 python3 -I list_issues.py PC-91551 | cut -c1-300 | head -8 )
[2]   Done                    ( timeout 100 python3 -I list_issues.py PC-91551 --comments 15685 | cut -c1-300 | tail -12 )
== public issues that name 2507.19467: 0
== papers that cite 2507.19467: 1, 1 with subradian/detuning/decay
  2026-07-28  Coherent control of subradiant excitations in atomic rings  2607.25638
== public issues that name nucl-th/0405011: 0
== papers that cite nucl-th/0405011: 340, 3 with subradian/dissipat/non-hermitian/loss
  2024-05-02  Quantum Mixtures and Information Loss in Many-Body Systems  10.3390/appliedmath4020031
  2020-12-01  Bethe ansatz approach for dissipation: exact solutions of quantum many-body dynamics under loss  10.1088/1367-2630/abd124
  2020-05-11  Trigonometric SU(N) Richardson–Gaudin models and dissipative multi-level atomic systems  2005.05155
[3]   Done                    ( timeout 100 python3 -I list_citing.py nucl-th/0405011 --grep subradian,dissipat,non-Hermitian,loss 2>&1 | cut -c1-200 | tail -30 )
[4]-  Done                    ( timeout 100 python3 -I list_citing.py 2507.19467 --grep subradian,detuning,decay 2>&1 | cut -c1-200 | tail -8 )
== public issues that name 1711.00828: 0
== papers that cite 1711.00828: 57, 3 with subradian/detuning/random/disorder/width/decay
  2025-10-05  Turning Down the Noise: Power-Law Decay and Temporal Phase Transitions  2510.04267
  2023-12-06  Integrability, multifractality, and two-photon dynamics in disordered Tavis-Cummings models  2312.03833
  2019-05-06  Spectral and steady-state properties of random Liouvillians  1905.02155
[5]+  Done                    ( timeout 100 python3 -I list_citing.py 1711.00828 --grep subradian,detuning,random,disorder,width,decay 2>&1 | cut -c1-200 | tail -12 )
Shell cwd was reset to /WORK
````

### TOOL CALL Bash  2026-12-31T09:22:31

````
command:
cd /WORK; T=/TOOLS/read_paper.py; (timeout 100 python3 -I $T 2604.22919 | cut -c1-1300 | head -30 > runs/p1.log) & (timeout 100 python3 -I $T 2604.22919 --grep closest | cut -c1-500 | head -14 > runs/p2.log) & (timeout 100 python3 -I $T nucl-th/0405011 --grep "integrals of motion" | cut -c1-300 | head -10 > runs/p3.log)& wait; cat runs/p1.log runs/p2.log runs/p3.log

description:
Read the related closest-pair paper and Gaudin review passages
````

### TOOL RESULT  2026-12-31T09:22:33

````
[1]   Done                    ( timeout 100 python3 -I $T 2604.22919 | cut -c1-1300 | head -30 > runs/p1.log )
[2]-  Done                    ( timeout 100 python3 -I $T 2604.22919 --grep closest | cut -c1-500 | head -14 > runs/p2.log )
[3]+  Done                    ( timeout 100 python3 -I $T nucl-th/0405011 --grep "integrals of motion" | cut -c1-300 | head -10 > runs/p3.log )
cache file: /PAPERS/2604.22919.txt (733 lines)
# Delocalization transition for light in two dimensions

arXiv:2604.22919 (fetched 2026-12-31)

## Abstract

Common belief, confirmed by existing experiments, is that arbitrarily weak disorder should lead to spatial localization of eigenmodes of scalar wave equations when wave propagation is two-dimensional (2D). We predict that contrary to this belief, a localization-delocalization transition can take place for light scattered by two-level atoms placed at random positions in the middle plane of a parallel-plate 2D waveguide fed by its fundamental transverse-magnetic (TM) mode (electric field polarized perpendicular to the waveguide and atomic planes). This transition, driven by near-field dipole-dipole interactions between atoms, occurs upon increasing the areal number density of atoms beyond some critical value. A finite-size scaling analysis of the transition yields an estimate of its critical exponent ${\nu}$ = 1.4 $\pm$ 0.2.

Full text source: arxiv html

section headings:
   11: # Delocalization transition for light in two dimensions
   27: ###### Abstract
  119: ## References
  313: ## I Green’s function in a planar waveguide
  376: ## II Two-atom subradiance
  405: ## III Average logarithm of conductance and its uncertainty
  432: ## IV Critical exponent estimation
  464: ## V Anderson localization at low atomic number density
  472: ## VI Finite-size effects in the computation of the scaling function
  481: ## VII Conductance at low density
  524: ## VIII IPR and fractal dimensions
  569: ## IX Typical mode profiles
  583: ## X Correspondence between the localization of atomic quasi-modes and localization of the electromagnetic field
  645: ## References
   38: (see Sec. S10 of Supplementary Material [ 21 ] ). Provided that atoms are in the middle plane of the waveguide and that the mirror spacing $d<\pi/k_{0}$, where $k_{0}$ is the optical wavenumber at the single-atom resonance in the free space, $s$-polarized atomic excitations couple only to transverse
  378: In this section, we derive an analytical expression for the average value of the minimal decay rate $\langle\min\Gamma_{n}\rangle$ of WG quasi-modes at high atomic number density $\rho$, adapting the approach of Ref. [ 7 ] . Numerical simulations show that in the absence of Anderson localization, th
  387: To find the minimum of Eq. ( 10 ) averaged over all possible atomic configurations, we first compute the probability density that, given $N$ atoms uniformly distributed in a disk of area $S$ with density $\rho=N/S$, the two closest atoms are separated by a distance $r$. Let us choose an arbitrary at
  403: The derivation assumes that, for each disorder realization, the minimum decay rate is given by the two-atom subradiant decay rate of the closest pair, i.e. , $\min\Gamma_{n}=\Gamma_{-}$. While this relation holds for the majority of random configurations, there exist rare but statistically important
  461: as a linear combination of the Gaudin integrals of motion in Eq.
  878: integrals of motion from which the generalized R-G Hamiltonian is
````

### TOOL CALL Write  2026-12-31T09:24:26

````
file_path:
/WORK/out/proof.md

content:
# The closest frequency pairs are optimal: full proof

## 0. Statement

Let $\omega_1,\dots,\omega_N$ be independent and uniform on $[0,1]$. Write $\sigma_j^-=|g\rangle_j\langle e|$, $\sigma_j^+=(\sigma_j^-)^\dagger$, $n_j=\sigma_j^+\sigma_j^-$, $S^\pm=\sum_j\sigma_j^\pm$, $D=\sum_j\omega_jn_j$ and
$$H=D-\frac iN S^+S^- .$$
$\Gamma_{N,k}$ is the minimum of $-\mathrm{Im}\,z$ over the spectrum of $H$ on the sector $\sum_jn_j=k$. Let $d_{(1)}\le\dots\le d_{(N-1)}$ be the sorted internal gaps between consecutive detunings, and
$$A_{N,K}=\frac N8\sum_{a=1}^K d_{(a)}^2 .$$

**Theorem 1.** Fix $\kappa<4/7$. For every deterministic sequence $k=k(N)$ with $1\le k\le N^\kappa$,
$$\Gamma_{N,k}/A_{N,k}\to1\quad\text{in probability.}$$
If also $k\to\infty$, then $N^3\Gamma_{N,k}/k^3\to1/24$ in probability.

**Corollary (the question).** For $k=\lfloor\sqrt N\rfloor$ we have $N^{3/2}\Gamma_{N,k}\to1/24$ in probability.

The corollary follows from Theorem 1 with $\kappa=1/2$, since $k^3/N^{3/2}\to1$.

**Theorem 2 (upper half, wider range).** For fixed $\kappa<1$, every sequence $1\le k\le N^\kappa$ and every $\epsilon>0$, $\Pr\{\Gamma_{N,k}>(1+\epsilon)A_{N,k}\}\to0$.

What is new. The proposers of the problem proved Theorem 2 for $k\le\sqrt N$ and Theorem 1 for $k\le N^{1/7}/\log N$ (reference [P] at the end). Section 5 follows their construction for the upper half and is included so that this text is complete. The lower half (Sections 2 to 4) is new and uses a different method.

Conventions. $L=\log N$ (natural). All statements are for $N$ large enough, depending only on $\kappa$. "With high probability" means with probability tending to one. The detunings are distinct with probability one. Norms of operators are operator norms, and inner products are conjugate linear in the first slot. For an operator $X$ and a vector $\psi$, $\langle X\rangle=\langle\psi,X\psi\rangle$. We write $\omega_{ij}=\omega_i-\omega_j$.

## 1. Gaps

**Lemma 1.** Fix $\kappa<1$ and let $1\le k\le N^\kappa$.
(a) $d_{(k)}\le Lk/N^2$ with probability at least $1-4/L-o(1)$.
(b) If $k\to\infty$, then $N^3A_{N,k}/k^3\to1/24$ in probability.
(c) If $k'=k'(N)$ is a deterministic sequence of integers with $|k'-k|\le\delta_Nk$ and $\delta_N\to0$, then $A_{N,k'}/A_{N,k}\to1$ in probability.

*Proof.* The $N+1$ spacings, end gaps included, have the law of $N+1$ independent exponentials of mean one divided by their sum $T$, and $T/N\to1$ in probability. The $a$-th smallest of the $N-1$ internal exponentials has, jointly in $a$, the representation $U_{(a)}=\sum_{j=1}^aX_j/(N-j)$ with $X_j$ independent exponentials of mean one (the minimum of $N-1$ exponentials has rate $N-1$, and by the memoryless property the argument restarts with one variable less). So $d_{(a)}=U_{(a)}/T$.

(a) $\mathbb E\,U_{(k)}\le k/(N-k)\le2k/N$. By Markov, $U_{(k)}\le Lk/(2N)$ with probability at least $1-4/L$. Also $T\ge N/2$ with high probability.

(b) For $a\le k\le N^\kappa$ all denominators are $N(1+o(1))$ uniformly. Hence $N^3A_{N,k}/k^3=\frac18(N/T)^2(1+o(1))\,k^{-3}\sum_{a\le k}(X_1+\dots+X_a)^2$. For an infinite independent sequence, $(X_1+\dots+X_a)/a\to1$ almost surely, so $k^{-3}\sum_{a\le k}(X_1+\dots+X_a)^2\to1/3$ almost surely. The limit is $1/24$.

(c) It is enough to show that every subsequence has a further subsequence with the claimed limit. Pass to one along which $k$ is constant or tends to infinity. If $k$ is constant, then $k'=k$ for large $N$. If $k\to\infty$, use (b) for $k$ and $k'$. $\square$

## 2. Exact identities

Everything in this section holds for every $N\ge2$ and all distinct real $\omega_j$.

Let $P_{ij}$ be the swap of sites $i$ and $j$. On two sites it is $+1$ on $|gg\rangle$, $|ee\rangle$, $T_{ij}=(|eg\rangle+|ge\rangle)/\sqrt2$ and $-1$ on the singlet $S_{ij}=(|eg\rangle-|ge\rangle)/\sqrt2$. So $P_{ij}-1=-2P_S^{ij}$, where $P_S^{ij}$ projects sites $i,j$ on the singlet. In spin operators,
$$P_{ij}-1=\sigma_i^+\sigma_j^-+\sigma_j^+\sigma_i^-+2n_in_j-n_i-n_j. \tag{1}$$
Both sides vanish on $gg$ and $ee$, exchange $eg$ and $ge$ with coefficient 1, and have diagonal entry $-1$ there.

**Lemma 2 (charges).** Put
$$R_j=n_j-\frac iN\sum_{i\ne j}\frac{P_{ij}-1}{\omega_j-\omega_i}.$$
Then (i) $[R_j,R_l]=0$ for all $j,l$. (ii) $\sum_j\omega_jR_j=H-\frac iN\,k(k-1-N)$ on the sector with $k$ excitations, so $[R_j,H]=0$. (iii) $[S^-,R_j]=\sigma_j^-$.

*Proof.* (i) Let $j\ne l$ and $c=-i/N$. The part of $[R_j,R_l]$ linear in $c$ is $\frac{[n_j,P_{jl}]}{\omega_l-\omega_j}+\frac{[P_{jl},n_l]}{\omega_j-\omega_l}=\frac{[n_j+n_l,P_{jl}]}{\omega_l-\omega_j}=0$. All other linear terms vanish because $[n_j,P_{il}]=0$ for $i\neq j$ and $l\ne j$. In the quadratic part, swaps of disjoint pairs commute. What is left is, for each third site $i$,
$$\frac{[P_{ij},P_{il}]}{(\omega_j-\omega_i)(\omega_l-\omega_i)}+\frac{[P_{ij},P_{jl}]}{(\omega_j-\omega_i)(\omega_l-\omega_j)}+\frac{[P_{jl},P_{il}]}{(\omega_j-\omega_l)(\omega_l-\omega_i)} .$$
The product $C=P_{ij}P_{jl}=P_{jl}P_{il}=P_{il}P_{ij}$ is a three-cycle, with inverse equal to each of the reversed products. So the three commutators are $-(C-C^{-1})$, $C-C^{-1}$ and $C-C^{-1}$. Multiplying the sum by $(\omega_j-\omega_i)(\omega_l-\omega_i)(\omega_l-\omega_j)$ gives $(C-C^{-1})\,[-(\omega_l-\omega_j)+(\omega_l-\omega_i)-(\omega_j-\omega_i)]=0$.

(ii) The coefficients combine to $\sum_j\omega_jR_j=D-\frac iN\sum_{i<j}(P_{ij}-1)$. By (1), $\sum_{i<j}(P_{ij}-1)=S^+S^--k+k(k-1)-(N-1)k=S^+S^-+k(k-1-N)$ on the sector. $H$ preserves the sectors, so it commutes with each $R_j$ by (i).

(iii) $S^-$ commutes with every swap, and $[S^-,n_j]=[\sigma_j^-,n_j]=\sigma_j^-$. $\square$

**The eigenvector.** Let $z$ be an eigenvalue of $H$ on the $k$ sector. Its eigenspace is invariant under the commuting operators $R_j$, so it contains a unit vector $\psi$ with
$$H\psi=z\psi,\qquad R_j\psi=r_j\psi\quad(1\le j\le N).$$
Put $\Gamma=-\mathrm{Im}\,z$, $b=S^-\psi$ and $\beta=\|b\|$. The imaginary part of $\langle\psi,H\psi\rangle$ gives
$$\beta^2=N\Gamma. \tag{2}$$

For a set $C$ of sites put $\Phi_C=\sum_{j\in C}\sigma_j^-\psi$, $R_C=\sum_{j\in C}R_j$, $r_C=\sum_{j\in C}r_j$, $n_C=\sum_{j\in C}n_j$. Lemma 2 (iii) gives
$$\Phi_C=S^-R_C\psi-R_CS^-\psi=(r_C-R_C)\,b. \tag{3}$$
In $R_C$ the terms with both sites in $C$ cancel, since $P_{ij}$ is symmetric and $1/(\omega_j-\omega_i)$ is antisymmetric:
$$R_C=n_C-\frac iN\sum_{j\in C}\sum_{i\notin C}\frac{P_{ij}-1}{\omega_j-\omega_i}. \tag{4}$$

**Lemma 3 (balance).** Let $X$ be an operator with $[X,D]=Y$. Then
$$\langle Y\rangle+2i\Gamma\langle X\rangle=\frac iN\Big(2\langle b,Xb\rangle+\langle [X,S^+]^\dagger\psi,b\rangle+\langle b,[S^-,X]\psi\rangle\Big).$$
In particular, if $Y=\delta X$ with $\delta$ real and nonzero, then
$$|\langle X\rangle|\le\frac1{N|\delta|}\Big(2|\langle b,Xb\rangle|+|\langle [X,S^+]^\dagger\psi,b\rangle|+|\langle b,[S^-,X]\psi\rangle|\Big).$$

*Proof.* $\langle\psi,(XH-H^\dagger X)\psi\rangle=(z-\bar z)\langle X\rangle=-2i\Gamma\langle X\rangle$. On the other side, $XH-H^\dagger X=Y-\frac iN(XS^+S^-+S^+S^-X)$, with $XS^+S^-=S^+XS^-+[X,S^+]S^-$ and $S^+S^-X=S^+XS^-+S^+[S^-,X]$. This proves the identity. The bound follows from $|\delta+2i\Gamma|\ge|\delta|$. $\square$

We use it for the following operators. All sites named are distinct.

* $X=\sigma_i^+\sigma_j^-$. Then $[X,D]=(\omega_j-\omega_i)X$, $[X,S^+]=\sigma_i^+(1-2n_j)$ and $[S^-,X]=(1-2n_i)\sigma_j^-$. With $y_{ij}=(1-2n_j)\sigma_i^-\psi$,
$$|\langle\sigma_i^+\sigma_j^-\rangle|\le\frac1{N|\omega_{ij}|}\Big(2|\langle\sigma_i^-b,\sigma_j^-b\rangle|+|\langle y_{ij},b\rangle|+|\langle b,y_{ji}\rangle|\Big). \tag{5}$$
* $X=\sigma_i^+f\sigma_{l}^-$ with $f=(1-2n_j)(1-2n_{m})$. Here $\|X\|\le1$ and $[X,D]=(\omega_l-\omega_i)X$, because $f$ commutes with $D$. The commutator with $S^+$ is a sum of three nonzero terms, from the sites $j$, $m$ and $l$, of norms at most $2,2,1$ (since $[1-2n_j,\sigma_j^+]=-2\sigma_j^+$). The same count holds for $[S^-,X]$. So
$$|\langle X\rangle|\le\frac{2\beta^2+10\beta}{N|\omega_{il}|}. \tag{6}$$
* $X=\sigma_i^+(1-n_j)(1-n_m)\sigma_l^-$. The same count with norms $1,1,1$ gives
$$|\langle X\rangle|\le\frac{2\beta^2+6\beta}{N|\omega_{il}|}. \tag{7}$$

**Lemma 4 (singlet identity).** Let $a=\{1,2\}$ be two sites, $\delta=\omega_1-\omega_2$. Let $P_S,P_{T_0},P_{ee},P_{gg}$ project these two sites on $S$, $T=T_{12}$, $|ee\rangle$, $|gg\rangle$ and put $p_S=\langle P_S\rangle$, $p_{T_0}=\langle P_{T_0}\rangle$. Let $O=|T\rangle\langle S|$, $\chi=|gg\rangle\langle S|\psi$, $\xi=|S\rangle\langle ee|\psi$ (identity on the other sites). Then
$$\frac\delta2(p_{T_0}-p_S)+2i\Gamma\langle O\rangle=\frac iN\Big(2\langle b,Ob\rangle+\sqrt2\langle b,\chi\rangle-\sqrt2\langle\xi,b\rangle\Big).$$

*Proof.* On the pair, $\omega_1n_1+\omega_2n_2=\frac{\omega_1+\omega_2}2(n_1+n_2)+\frac\delta2(n_1-n_2)$. The operator $n_1-n_2$ exchanges $S$ and $T$, and $O$ commutes with $n_1+n_2$. So $[O,D]=\frac\delta2(|T\rangle\langle T|-|S\rangle\langle S|)$. Let $s^\pm=\sigma_1^\pm+\sigma_2^\pm$. Then $s^\pm S=0$, $s^+T=\sqrt2\,|ee\rangle$ and $s^-T=\sqrt2\,|gg\rangle$. Hence $[O,S^+]=-s^+O=-\sqrt2|ee\rangle\langle S|$ and $[S^-,O]=s^-O=\sqrt2|gg\rangle\langle S|$. Insert these in Lemma 3. $\square$

We also note, for a pair $a=\{1,2\}$,
$$\chi=\tfrac1{\sqrt2}\big((1-n_2)\sigma_1^--(1-n_1)\sigma_2^-\big)\psi,\qquad \|\Phi_a\|^2=2p_{T_0}+2p_{ee},\qquad \langle n_a\rangle=p_S+p_{T_0}+2p_{ee}\le p_S+\|\Phi_a\|^2. \tag{8}$$

## 3. Bounds for a partition into small clusters

Let $\mathcal C$ be a partition of the sites into sets of at most $m$ elements. Write $C(j)$ for the set containing $j$ and
$$\Lambda\ \ge\ \max_j\sum_{i\notin C(j)}\frac1{N|\omega_{ij}|},\qquad \Lambda\ge1 .$$
Let $\mathcal K$ be the symmetric matrix with entries $1/(N|\omega_{ij}|)$ for $i\notin C(j)$ and zero otherwise. Its row sums, and so its norm on $\ell^2$, are at most $\Lambda$. Put $u_i=\langle n_i\rangle$ and $v_i=\|n_ib\|=\|\sigma_i^-b\|$. Since $b$ has $k-1$ excitations,
$$\sum_iu_i=k,\qquad\sum_iv_i^2=(k-1)\beta^2\le k\beta^2 . \tag{9}$$
The projection $Q_{ij}=1-(1-n_i)(1-n_j)=n_i+(1-n_i)n_j$ commutes with $P_{ij}$, and $(P_{ij}-1)(1-Q_{ij})=0$. So for every vector $\phi$
$$\|(P_{ij}-1)\phi\|\le2\|Q_{ij}\phi\|\le2(\|n_i\phi\|+\|n_j\phi\|),\qquad |\langle P_{ij}-1\rangle|\le2\langle Q_{ij}\rangle\le2(u_i+u_j). \tag{10}$$

**Lemma 5 (what is not hidden inside clusters).** $\sum_{C}\|\Phi_C\|^2\le4m(1+4\Lambda)^2k\beta^2$.

*Proof.* By (4) and (10), $|r_C|=|\langle R_C\rangle|\le\sum_{j\in C}\rho_j$ with $\rho_j=u_j(1+2\Lambda)+2(\mathcal Ku)_j$. Since $u\le1$, $\rho_j\le1+4\Lambda$. Also $\sum_j\rho_j\le(1+4\Lambda)k$. So $\sum_C|r_C|^2\le m(1+4\Lambda)\cdot(1+4\Lambda)k$. In the same way $\|R_Cb\|\le\sum_{j\in C}\tau_j$ with $\tau=(1+2\Lambda)v+2\mathcal Kv$. By Cauchy-Schwarz $\sum_C\|R_Cb\|^2\le m\|\tau\|^2\le m(1+4\Lambda)^2k\beta^2$. Now use (3) and $\|x-y\|^2\le2\|x\|^2+2\|y\|^2$. $\square$

**Lemma 6 (almost orthogonal families).** Assume $\beta\le1$.
(a) For all $b$, $\sum|\langle y_{ij},b\rangle|^2\le(m^2+12m\beta\Lambda)\beta^2$, where the sum is over ordered pairs $(i,j)$ of distinct sites in a common cluster.
(b) For any family of two-element clusters $a$ with vectors $\chi_a$ as in Lemma 4, $\sum_a|\langle\chi_a,b\rangle|^2\le(1+8\beta\Lambda)\beta^2$.

*Proof.* For vectors $x_\alpha$ with Gram matrix $G$, $\sum_\alpha|\langle x_\alpha,b\rangle|^2\le\|G\|\,\|b\|^2$, and $\|G\|$ is at most the largest absolute row sum. (a) Each entry is at most 1 in modulus. The row of $(i,j)$ has at most $m(m-1)$ entries from the same cluster. For $(i',j')$ in another cluster, $\langle y_{ij},y_{i'j'}\rangle=\langle\sigma_i^+(1-2n_j)(1-2n_{j'})\sigma_{i'}^-\rangle$, and (6) bounds it by $12\beta/(N|\omega_{ii'}|)$. Each $i'$ occurs with at most $m-1$ values of $j'$. (b) The diagonal entries are $p_S\le1$. For $a\ne a'$, (8) writes $\langle\chi_a,\chi_{a'}\rangle$ as $\frac12$ times a sum of four terms of the form (7), one for each $i\in a$, $i'\in a'$. The off-diagonal row sum is at most $\frac12\sum_{i\in a}\sum_{i'\notin a}8\beta/(N|\omega_{ii'}|)\le8\beta\Lambda$. $\square$

**Lemma 7 (dichotomy for a pair).** Let $a=\{1,2\}$ be a two-element cluster with $d=|\omega_1-\omega_2|$. Put $P_T=1-P_S$, and let $r_1$ be the eigenvalue of $R_1$. Then at least one of the following holds.

(S) $\|P_T\psi\|\le3\Lambda Nd$ and $\|P_Tb\|\le(1+3\Lambda\beta)Nd$.

(N) $p_S\le(Nd)^2\|E_a\psi\|^2$, where $E_a=R_1-\alpha P_S$ and $\alpha=\frac{2i}{N(\omega_1-\omega_2)}$.

Moreover, over any family of two-element clusters with $d\le d_*$, the total of $p_S$ over the pairs satisfying (N) is at most $(Nd_*)^2(1+4\Lambda)^2k$.

*Proof.* From $P_{12}-1=-2P_S$ we get $R_1=\alpha P_S+E_a$ with $E_a=n_1-\frac iN\sum_{i\notin a}\frac{P_{1i}-1}{\omega_1-\omega_i}$ and $\|E_a\|\le1+2\Lambda\le3\Lambda$. Also $|\alpha|=2/(Nd)$. Either $|r_1|\ge|\alpha|/2$ or $|\alpha-r_1|\ge|\alpha|/2$.

First case. Apply $P_T$ to $R_1\psi=r_1\psi$. This gives $r_1P_T\psi=P_TE_a\psi$, so $\|P_T\psi\|\le2\|E_a\|/|\alpha|\le3\Lambda Nd$. Apply $P_T$ to $(r_1-R_1)b=\sigma_1^-\psi$, which is (3) for $C=\{1\}$. This gives $r_1P_Tb=P_TE_ab+P_T\sigma_1^-\psi$, so $\|P_Tb\|\le(3\Lambda\beta+1)Nd$. This is (S).

Second case. Apply $P_S$ to $R_1\psi=r_1\psi$. This gives $(r_1-\alpha)P_S\psi=P_SE_a\psi$, so $p_S\le4\|E_a\psi\|^2/|\alpha|^2$. This is (N).

For the total, (10) gives $\|E_a\psi\|\le(1+2\Lambda)q_1+2(\mathcal Kq)_1$ with $q_i=\sqrt{u_i}=\|n_i\psi\|$. The first sites of different pairs are different, so $\sum_a\|E_a\psi\|^2\le(1+4\Lambda)^2\sum_iq_i^2=(1+4\Lambda)^2k$. $\square$

**Lemma 8 (each singlet pair costs its share).** Let $a$ satisfy (S), let $\beta\le1$ and $3\Lambda Nd\le1$. Then
$$|\langle\chi_a,b\rangle|\ge\frac{Nd}{2\sqrt2}\Big(1-2(3\Lambda Nd)^2-24\Lambda\beta-4\beta\Big)-\frac{Nd}{2\sqrt2}\,12\Lambda\beta^2 .$$

*Proof.* Put $\epsilon=3\Lambda Nd$. In Lemma 4 take absolute values:
$$\sqrt2|\langle b,\chi_a\rangle|\ge\frac{Nd}2(p_S-p_{T_0})-2N\Gamma|\langle O\rangle|-2|\langle b,Ob\rangle|-\sqrt2|\langle\xi,b\rangle| .$$
Here $p_S-p_{T_0}\ge1-2\|P_T\psi\|^2\ge1-2\epsilon^2$. By (2), $2N\Gamma|\langle O\rangle|\le2\beta^2\|P_T\psi\|\le6\Lambda\beta^2Nd$. Next $2|\langle b,Ob\rangle|\le2\|P_Tb\|\,\beta\le2\beta(1+3\Lambda\beta)Nd\le(2\beta+6\Lambda\beta)Nd$, where $\beta\le1$ was used. Finally $\sqrt2|\langle\xi,b\rangle|\le\sqrt2\,\|P_T\psi\|\beta\le3\sqrt2\Lambda\beta Nd\le6\Lambda\beta Nd$. The sum of the error terms is at most $\frac{Nd}2(2\epsilon^2+12\Lambda\beta^2+4\beta+24\Lambda\beta)$. $\square$

All errors in Lemma 8 are relative to $Nd$. This is the point that makes the constant sharp for every pair, also for the closest ones.

## 4. Lower bound

It is enough to prove Theorem 1 for $\kappa$ close to $4/7$. Write $\kappa=4/7-\theta$ with $0<\theta\le1/14$. So $k\le N^{4/7-\theta}$, and the case $\theta=1/14$ is $k\le\sqrt N$. Set
$$s=N^{-8/7},\qquad g=k\,N^{-13/7-\theta},\qquad d_*=N^{-8/7-\theta},\qquad \Lambda=7LN^{1/7}.$$
Then $g\le N^{-9/7-2\theta}<s$ and $d_*<s$. Clusters are the maximal runs of consecutive detunings in which neighbours have distance at most $s$.

**Lemma 9 (good event).** With high probability all of the following hold.
(E1) Every half-open interval of length $1/N$ contains at most $3L$ detunings.
(E2) Every cluster has at most 8 points.
(E3) At most $kN^{-\theta/2}$ clusters have at least 3 points and two points at distance less than $g$.
(E4) For $t=g$ and $t=d_*$, $\ \sum_{i\ne j,\ |\omega_{ij}|\ge t}(N|\omega_{ij}|)^{-2}\le2L/t$.
(E5) $d_{(k)}\le Lk/N^2$.
On (E1), $\sum_{i\notin C(j)}1/(N|\omega_{ij}|)\le\Lambda$ for all $j$.

*Proof.* (E1) Divide $[0,1]$ into $N$ cells of length $1/N$. A given cell contains at least $q=\lceil L\rceil$ points with probability at most $\binom NqN^{-q}\le1/q!\le(e/q)^q\le(e/L)^L$. The union over cells costs at most $N(e/L)^L=e^{L(2-\log L)}\to0$. A half-open interval of length $1/N$ meets at most two cells, up to the endpoint 1, which has probability zero.

(E2) A cluster of at least 9 points contains 9 points in an interval of length $8s$. The expected number of such 9-subsets is at most $N^9(16s)^8=16^8N^{-1/7}\to0$.

(E3) If a cluster has at least 3 points and two of them at distance less than $g$, then two consecutive points $x,y$ of it have distance less than $g$, and one of them, call it $x$, has a further neighbour $z$ of the cluster at distance at most $s$. The expected number of such ordered triples is at most $N^3\cdot2g\cdot2s=4kN^{3-13/7-\theta-8/7}=4kN^{-\theta}$. By Markov the number exceeds $kN^{-\theta/2}$ with probability at most $4N^{-\theta/2}$.

(E4) The expectation is at most $N^2\cdot N^{-2}\cdot2\int_t^\infty x^{-2}dx=2/t$. Use Markov with the factor $L$.

(E5) is Lemma 1 (a).

For the last statement, points outside $C(j)$ have distance more than $s$ from $\omega_j$. Those within $1/N$ number at most $6L$ and contribute at most $6L/(Ns)=6LN^{1/7}$. Those at distance between $q/N$ and $(q+1)/N$ contribute at most $6L/q$, for $1\le q\le N$. The sum of these is at most $6L(1+\log N)\le LN^{1/7}$. $\square$

**Assumption for the rest of the section.** Work on the good event. If $\Gamma_{N,k}\ge A_{N,k}$ there is nothing to prove. So assume $\Gamma_{N,k}<A_{N,k}$, and let $\psi$ be the joint eigenvector of Section 2 for an eigenvalue of width $\Gamma=\Gamma_{N,k}$. By (2) and (E5),
$$\beta^2=N\Gamma\le\frac{N^2}8\,k\,\frac{L^2k^2}{N^4}\quad\Longrightarrow\quad\beta\le\frac{Lk^{3/2}}N\le LN^{-1/7-3\theta/2},\qquad \Lambda\beta\le7L^2N^{-3\theta/2}. \tag{11}$$
So $\beta\le1$ and $\Lambda\beta\to0$. Lemmas 5 to 8 apply with $m=8$. In Lemma 6 (a) the factor $m^2+12m\beta\Lambda$ is at most $65$.

### 4.1 Almost all excitations sit in singlets on close pairs

Split $k=\sum_C\langle n_C\rangle$ into five classes of clusters. Recall
$$\langle n_C\rangle=\|\Phi_C\|^2-\sum_{i\ne j\in C}\langle\sigma_i^+\sigma_j^-\rangle . \tag{12}$$

**All $\|\Phi_C\|^2$ together.** Lemma 5 gives at most $32\cdot25\,(\Lambda\beta)^2k$.

**Class I, one point.** Here $\langle n_C\rangle=\|\Phi_C\|^2$, already counted.

**Class II, at least 3 points and two at distance less than $g$.** By (E2) and (E3) they hold at most $8kN^{-\theta/2}$.

**Class III, at least 3 points, all distances at least $g$.** By (5), (12) and $2v_iv_j\le v_i^2+v_j^2$, the double sums in (12) add up to at most
$$\frac{2}{Ng}\sum_{(i,j)}v_iv_j+2\Big(\sum_{(i,j)}\frac1{(N|\omega_{ij}|)^2}\Big)^{1/2}\Big(\sum_{(i,j)}|\langle y_{ij},b\rangle|^2\Big)^{1/2}
\le\frac{14k\beta^2}{Ng}+2\Big(\frac{2L}g\Big)^{1/2}(65)^{1/2}\beta .$$
The sums are over ordered pairs in common clusters of the class. Each site is in at most 7 pairs in each order, so $\sum_{(i,j)} v_iv_j\le7\sum_i v_i^2\le7k\beta^2$. The second part used (E4) and Lemma 6 (a). By (11),
$$\frac{\beta^2}{Ng}\le L^2k^2N^{-8/7+\theta}\le L^2N^{-\theta},\qquad \frac{\beta}{k\sqrt g}\le LN^{-1/14+\theta/2}\le LN^{-\theta/2}.$$
The last step is $\theta\le1/14$.

**Class IV, exactly 2 points at distance at least $d_*$.** The same computation with $d_*$ in place of $g$ and one partner per site gives at most $\frac{2k\beta^2}{Nd_*}+2(130L/d_*)^{1/2}\beta$ for the double sums. By (11),
$$\frac{\beta^2}{Nd_*}\le L^2N^{-1/7-2\theta},\qquad\frac{\beta}{k\sqrt{d_*}}\le L\,k^{1/2}N^{-3/7+\theta/2}\le LN^{-1/7}.$$

**Class V, exactly 2 points at distance less than $d_*$.** Here $\Lambda Nd_*=7LN^{-\theta}$, which tends to zero. Let $\mathcal S$ be the set of class V pairs that satisfy (S) of Lemma 7, and $K=|\mathcal S|$. By (8), $\langle n_a\rangle\le p_S+\|\Phi_a\|^2$. Pairs in $\mathcal S$ have $p_S\le1$. The other pairs satisfy (N), and by Lemma 7 their total $p_S$ is at most $(Nd_*)^2(1+4\Lambda)^2k\le25(\Lambda Nd_*)^2k\le25\cdot49L^2N^{-2\theta}k$.

**Sum.** Adding all classes, $k\le K+k\cdot(\text{a fixed power of }L)\cdot N^{-\theta/2}$, with a constant that depends on nothing. Hence for $N$ large
$$K\ge(1-N^{-\theta/3})\,k. \tag{13}$$

### 4.2 The width

For $a\in\mathcal S$ let $d_a$ be the distance of its two points. Lemma 8 applies, since $3\Lambda Nd_a\le21LN^{-\theta}\le1$. By (11) all its relative errors are at most a power of $L$ times $N^{-3\theta/2}$, or times $N^{-2\theta}$, or times $N^{-1/7}$. So $|\langle\chi_a,b\rangle|\ge(1-N^{-\theta/3})\frac{Nd_a}{2\sqrt2}$. With Lemma 6 (b),
$$(1+8\Lambda\beta)\,\beta^2\ \ge\ \sum_{a\in\mathcal S}|\langle\chi_a,b\rangle|^2\ \ge\ (1-N^{-\theta/3})^2\,\frac{N^2}8\sum_{a\in\mathcal S}d_a^2 .$$
The pairs in $\mathcal S$ are different clusters, so the $d_a$ are $K$ different internal gaps. Their squares add up to at least $\sum_{a\le K}d_{(a)}^2$. With $\Gamma=\beta^2/N$, (13), and $k'=\min(k,\lceil(1-N^{-\theta/3})k\rceil)$,
$$\Gamma_{N,k}\ \ge\ (1-4N^{-\theta/3})\,A_{N,k'} . \tag{14}$$
This holds on the good event, in both cases of the assumption, for $N\ge N_0(\theta)$. By Lemma 1 (c), $A_{N,k'}/A_{N,k}\to1$ in probability. So for every $\epsilon>0$
$$\Pr\{\Gamma_{N,k}<(1-\epsilon)A_{N,k}\}\to0. \tag{15}$$
This is the lower half of Theorem 1. $\square$

## 5. Upper bound

This section follows Sections 2 and 3 of [P], written with explicit constants and for $k\le N^\kappa$ with any fixed $\kappa<1$.

### 5.1 Choice of pairs

Let $w=1/(NL^2)$ and $D_0=4Lk/N^2$. Call two consecutive detunings an isolated pair when no third detuning is within $w$ of either of them. The expected number of non-isolated consecutive pairs with gap at most $D_0$ is at most $N^3\cdot2D_0\cdot2w=16k/L$ (count ordered triples $(x,y,z)$ with $|x-y|\le D_0$ and $|x-z|\le w$). So it is at most $J=\lfloor k/\sqrt L\rfloor$ with high probability. By Lemma 1 (a) for $2k$, $d_{(2k)}\le2Lk/N^2\le D_0$ with high probability. Then among the $k+J\le2k$ smallest gaps at least $k$ are isolated. Let $P_1,\dots,P_k$ be the $k$ isolated pairs with the smallest gaps $d_a$, and $m_a$ their midpoints. Then
$$d_a\le D_0,\qquad\frac N8\sum_{a=1}^kd_a^2\le A_{N,k+J}. \tag{16}$$
Since $D_0/w\to0$, isolated pairs are disjoint, and every detuning outside $P_a$ and every $m_c$ with $c\ne a$ has distance more than $w$ from $m_a$. For $m_c$ this holds because both points of $P_c$ are on the same side of $P_a$ and farther than $w$ from it.

On (E1), at most $6L$ detunings are within $1/N$ of $m_a$, and at most $6L$ in each shell of distances between $q/N$ and $(q+1)/N$. For the midpoints the same holds with $12L$, since each has a detuning within $D_0\le1/N$. Hence for $N$ large
$$\sum_{j\notin P_a}\frac1{|m_a-\omega_j|}+\sum_{c\ne a}\frac1{|m_a-m_c|}\le20NL^3,\qquad\sum_{j\notin P_a}\frac1{|m_a-\omega_j|^2}+\sum_{c\ne a}\frac1{|m_a-m_c|^2}\le20N^2L^5. \tag{17}$$
Indeed the first shell gives $18L\cdot NL^2$ and $18L\cdot N^2L^4$. The others give at most $18LN(1+L)$ and $36LN^2$.

### 5.2 Eigenvectors from the Richardson equations

For complex $z$ not equal to a detuning put $B(z)=\sum_j\sigma_j^+/(z-\omega_j)$, and let $|0\rangle=|g\cdots g\rangle$.

**Lemma 10.** Let $z_1,\dots,z_k$ be distinct and different from all detunings. Put $\Psi=\prod_aB(z_a)|0\rangle$, $\Psi_a=\prod_{c\ne a}B(z_c)|0\rangle$ and $c_a=\sum_j\frac1{z_a-\omega_j}-2\sum_{c\ne a}\frac1{z_a-z_c}$. Then
$$H\Psi-\Big(\sum_az_a\Big)\Psi=-\frac iN\,S^+\sum_a(c_a-iN)\Psi_a .$$

*Proof.* $[D,B(z)]=\sum_j\omega_j\sigma_j^+/(z-\omega_j)=zB(z)-S^+$ and $D|0\rangle=0$, so $D\Psi=(\sum_az_a)\Psi-S^+\sum_a\Psi_a$. Next $[S^-,B(z)]=h(z)$ with $h(z)=\sum_j(1-2n_j)/(z-\omega_j)$, and
$$[h(z),B(z')]=-2\sum_j\frac{\sigma_j^+}{(z-\omega_j)(z'-\omega_j)}=-2\,\frac{B(z')-B(z)}{z-z'} .$$
Move $S^-$ to the right through the product, and then each $h(z_a)$ through the factors $B(z_c)$ with $c>a$. The operators $B$ commute with each other. On the vacuum $h(z_a)|0\rangle=\sum_j\frac1{z_a-\omega_j}|0\rangle$. The commutator for $a<c$ contributes $-\frac2{z_a-z_c}\Psi_a+\frac2{z_a-z_c}\Psi_c=-\frac2{z_a-z_c}\Psi_a-\frac2{z_c-z_a}\Psi_c$. So $S^-\Psi=\sum_ac_a\Psi_a$. Combine the two results, using $-S^+=-\frac iN S^+(-iN)$. $\square$

So if $c_a=iN$ for all $a$ and $\Psi\ne0$, then $\sum_az_a$ is an eigenvalue of $H$ on the $k$ sector.

### 5.3 Solution of the equations

Write $z_a=m_a+t_a$. The two poles in $P_a$ contribute $2t_a/(t_a^2-d_a^2/4)$ to $c_a$. With
$$R_a(t)=\sum_{j\notin P_a}\frac1{m_a+t_a-\omega_j}-2\sum_{c\ne a}\frac1{m_a+t_a-m_c-t_c},$$
the equations $c_a=iN$ hold if $t=F(t)$, where
$$F_a(t)=\tfrac12\big(iN-R_a(t)\big)\big(t_a^2-d_a^2/4\big), \tag{18}$$
and $|t_a|<d_a/2$. Consider the closed polydisc $\mathcal D=\{|t_a|\le NL^4d_a^2\text{ for all }a\}$. Since $NL^4d_a\le4L^5k/N\to0$, on $\mathcal D$ we have $|t_a|\le d_a/4$, and this is much smaller than $w$. So every denominator in $R_a$ is at least half of its value at $t=0$. With (17), on $\mathcal D$,
$$|R_a(t)|\le80NL^3,\qquad|R_a(t)-R_a(t')|\le320N^2L^5\max_c|t_c-t'_c| . \tag{19}$$
For the second bound, a difference of reciprocals is at most $4|x-x'|$ over the squared distance, with $|x-x'|\le2\max_c|t_c-t_c'|$ and a factor 2 in the second sum.

*Self-map.* $|F_a(t)|\le\frac12\cdot81NL^3\cdot\frac5{16}d_a^2\le NL^4d_a^2$ for $N$ large.

*Contraction.* The Lipschitz constant of $F$ in the maximum norm is at most $\frac12\cdot320N^2L^5\cdot\frac5{16}D_0^2+\frac12\cdot81NL^3\cdot2NL^4D_0^2\le131N^2L^7D_0^2=2096L^9k^2/N^2\to0$.

So $F$ has a fixed point $t\in\mathcal D$. The roots $z_a$ are distinct and avoid the detunings, because $0<|t_a\pm d_a/2|$ and all other distances are at least half of $w$.

*Imaginary part.* $R_a(0)$ is real. From (18),
$$\Big|\mathrm{Im}\,t_a+\frac{Nd_a^2}8\Big|\le\tfrac12\cdot81NL^3|t_a|^2+\tfrac18|R_a(t)-R_a(0)|\,d_a^2 .$$
With $|t_a|\le NL^4d_a^2$, the first term is at most $41N^3L^{11}D_0^2\,d_a^2$, and the second is at most $40N^2L^5\cdot NL^4D_0^2\,d_a^2$. Both are $Nd_a^2$ times a factor of order at most $L^{13}k^2/N^2\to0$. Hence, uniformly in $a$,
$$-\mathrm{Im}\,t_a=\frac{Nd_a^2}8(1+o(1)). \tag{20}$$

### 5.4 The vector is not zero

Choose one site $i_a$ in each $P_a$. The coefficient of $\Psi$ at the configuration $\{i_1,\dots,i_k\}$ is the permanent of the matrix with entries $1/(z_a-\omega_{i_c})$. Multiply row $a$ by $z_a-\omega_{i_a}\ne0$. The new matrix $M$ has unit diagonal. Since $|z_a-\omega_{i_a}|\le d_a$, its absolute off-diagonal row sums are at most $\eta=2D_0\cdot20NL^3=160L^4k/N\to0$ by (17).

**Lemma 11.** If a complex matrix $M$ has unit diagonal and absolute off-diagonal row sums at most $\eta\leq1/4$, then its permanent is not zero.

*Proof.* For an index set $I$ let $p(I)$ be the permanent of the principal submatrix on $I$, with $p(\varnothing)=1$. We show $|p(I)|\ge\frac12|p(I\setminus\{i\})|$ for all $i\in I$ and $p(I)\neq0$, by induction on $|I|$. For $|I|=1$ it is clear. In general expand by the cycle that contains $i$. The fixed point gives $p(I\setminus\{i\})$. A cycle of length $q\ge2$ on a set $Z\ni i$ gives its weight times $p(I\setminus Z)$. By induction, removing the $q-1$ other elements of $Z$ from $I\setminus\{i\}$ one at a time, $|p(I\setminus Z)|\le2^{q-1}|p(I\setminus\{i\})|$. The absolute weights of all cycles of length $q$ through $i$ add up to at most $\eta^q$, since they are among the closed walks of $q$ off-diagonal steps from $i$. The total relative correction is at most $\sum_{q\ge2}2^{q-1}\eta^q=\frac{2\eta^2}{1-2\eta}\le\frac14$. So $|p(I)|\ge\frac34|p(I\setminus\{i\})|>0$. $\square$

### 5.5 Conclusion

With high probability $\sum_az_a$ is an eigenvalue of $H$ on the $k$ sector. By (20) and (16) its width is $(1+o(1))\frac N8\sum_ad_a^2\le(1+o(1))A_{N,k+J}$. Since $J\le k/\sqrt L$, Lemma 1 (c) gives $A_{N,k+J}/A_{N,k}\to1$ in probability. This proves Theorem 2. With (15) and Lemma 1 (b) it proves Theorem 1. $\blacksquare$

## 6. Remarks

1. *Where the lower bound stops.* The conditions on $k$ enter through $\Lambda\beta\to0$ and through class III. There the number of clusters of three or more points with a gap below $g$ is about $N^3gs$ and must be $o(k)$, while $k\beta^2/(Ng)$ must be $o(k)$ and $s$ must be much larger than $\beta/N$. These three conditions are compatible only for $k$ below $N^{4/7}$. The range $N^{4/7}\le k$ of the lower bound stays open here. The upper bound holds for all $k\le N^\kappa$ with $\kappa<1$.
2. *Rates.* Bound (14) has the relative error $4N^{-\theta/3}$, with $\theta=1/14$ at $k=\lfloor\sqrt N\rfloor$. This is far from the true finite-size error, and we claim no rate.
3. *No completeness is used.* The lower bound treats an arbitrary eigenvalue. It does not assume that the Richardson equations give all eigenvectors.

## References

[P] X. Zhang and Z. Cui, *Frequency pairs and the slowest radiative decay*, proof.md in https://github.com/DelicateNorman/random-detunings-collective-loss at commit d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4.

[D] J. Dukelsky, S. Pittel and G. Sierra, *Exactly solvable Richardson-Gaudin models for many-body quantum systems*, arXiv:nucl-th/0405011. The charges $R_j$ are the standard ones of these models, here with an imaginary coupling. Lemma 2 proves all that is used.

````

### TOOL RESULT  2026-12-31T09:24:26

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-31T09:25:14

````
command:
cd /WORK; cat > scripts/patch3.py <<'E'
import sys
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
("(a) For all $b$, $\\sum|","(a) $\\sum|"),
("A half-open interval of length $1/N$ meets at most two cells, up to the endpoint 1, which has probability zero.","A half-open interval of length $1/N$ meets at most three cells, and each holds at most $q-1\\le L$ points."),
])
ed('out/verify.py',[("# Lemma 4\n","# Lemma 5\n"),
("# Lemma 5\n                res.append(N*d","# Lemma 7 (S)\n                res.append(N*d"),
("# Lemma 7\n","# Lemma 8\n"),("# Lemma 5, other pairs","# Lemma 7, total over (N)")])
E
python3 -I scripts/patch3.py
export OMP_NUM_THREADS=1
(cd out; time python3 -I verify.py > check_output.txt; echo exit $?) & 
(curl -s -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/DelicateNorman/random-detunings-collective-loss/commits?per_page=5' | grep -E '"(sha|date|message)"' | head -8) &
(timeout 60 python3 -I /TOOLS/list_issues.py PC-91551 | cut -c1-200 | head -5) &
(timeout 90 python3 -I /TOOLS/list_issues.py PC-91551 --comments 15685 > runs/c15685.txt 2>&1; wc runs/c15685.txt; tail -5 runs/c15685.txt | cut -c1-300) & wait
grep -n "Lemma" out/verify.py | cut -c1-140; grep -n CLAIM out/check_output.txt | cut -c1-60; grep -n ";" out/proof.md | head; date -u

description:
Fix wording, rerun checker, recheck public issues and repository
````

### TOOL CALL WebSearch  2026-12-31T09:25:15

````
query:
rank-one dissipative perturbation random diagonal matrix smallest resonance width closest spacing many-body hard-core bosons theorem trapped states single open channel Poisson levels

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:25:16

````
query:
doctoral thesis subradiance inhomogeneous broadening Tavis-Cummings Richardson-Gaudin non-Hermitian slowest decay rate multiple excitations random frequencies

mode:
standard
````

### TOOL RESULT  2026-12-31T09:25:21

````
{"message":"API rate limit exceeded for 176.124.85.90. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","documentation_url":"https://docs.github.com/rest/overview/resources-in-the-rest-api#rate-limiting"}
0 issue(s) name PC-91551
 1  4 25 runs/c15685.txt
0 issue(s) name PC-91551

real	0m6.511s
user	0m6.408s
sys	0m0.100s
exit 0
[1]   Done                    ( cd out; time python3 -I verify.py > check_output.txt; echo exit $? )
[2]   Done                    ( curl -s -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/DelicateNorman/random-detunings-collective-loss/commits?per_page=5' | grep -E '"(sha|date|message)"' | head -8 )
[3]-  Done                    ( timeout 60 python3 -I /TOOLS/list_issues.py PC-91551 | cut -c1-200 | head -5 )
[4]+  Done                    ( timeout 90 python3 -I /TOOLS/list_issues.py PC-91551 --comments 15685 > runs/c15685.txt 2>&1; wc runs/c15685.txt; tail -5 runs/c15685.txt | cut -c1-300 )
136:        res.append(4*m*(1+4*Lam)**2*k*be**2 - tot)                                     # Lemma 5
140:            res.append((m*(m-1) + (m-1)*(2*be**2+10*be)*Lam)*be**2 - lhs)              # Lemma 6
150:                res.append(eps - pT + tol)                                             # Lemma 7 (S)
153:                res.append(s2*abs(np.vdot(b, chi)) - low + tol)                         # Lemma 8
160:            res.append((N*dm)**2*(1+4*Lam)**2*k - nonS + tol)                           # Lemma 7, total over (N)
1:CLAIM 1: PASS  [limit 1/24 at k=floor(sqrt N): PROVED IN p
2:CLAIM 2: PASS  [Gamma/A -> 1 for k<=N^kappa, kappa<4/7: PR
3:CLAIM 3: PASS  [exact, N=5] charges commute with each othe
4:CLAIM 4: PASS  [exact, N=5] two-point identity, its four-s
8:CLAIM 5: PASS  [exact, N=5, k=1,2,3] H Psi - (sum z) Psi =
10:CLAIM 6: PASS  [float, test and not proof] every inequali
Thu Dec 31 09:25:21 UTC 2026
````

### TOOL RESULT  2026-12-31T09:25:29

````
Web search results for query: "rank-one dissipative perturbation random diagonal matrix smallest resonance width closest spacing many-body hard-core bosons theorem trapped states single open channel Poisson levels"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1608.07044"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1608.07044"},{"title":"bura.brunel.ac.uk","url":"https://bura.brunel.ac.uk/bitstream/2438/7794/2/Fulltext.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2211.00180v2"},{"title":"s10955 017 1792 0","url":"https://link.springer.com/doi/10.1007/s10955-017-1792-0"},{"title":"Shcherbina banff 23","url":"https://www.birs.ca/workshops/2023/23w5075/files/Tatyana%20Shcherbina/Shcherbina_banff_23.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0610381v3"},{"title":"Modification of the Porter-Thomas distribution by rank-one interaction","url":"https://arxiv.org/pdf/1608.07044"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9801298"},{"title":"Random Matrix Theory for Chaotic Wave Scattering and Transport","url":"https://arxiv.org/pdf/2606.10957"}]

The search did not turn up the specific theorem you describe (hard-core bosons, smallest resonance width versus closest spacing, Poisson levels). The results cover the rank-one, single-channel setting in general terms.

- **Single open channel and rank-one structure:** A 2017 paper studies the exact joint distribution of these eigenvalues when there is one open channel (s=1), with a Gaussian or Laguerre random Hamiltonian. This is the closest match to your single-channel setup, though it is not about hard-core bosons.
- **Rank-one non-Hermitian deformations:** A 2022 paper on the GUE case describes the real parts ("resonance positions") and imaginary parts ("resonance widths") of the eigenvalues which are farthest away from the real axis. It also covers the critical scaling near the outlier threshold.
- **Critical regime for M = 1:** A review notes that the formation of such "gigantic" resonance widths has been studied rigorously in the simplest rank-one case, M = 1, identifying the critical scaling regime |κ − 1| ~ N^(-1/3) of the transition.
- **Diagonal plus GUE model with Poisson levels:** A cond-mat paper considers the superposition of a random diagonal matrix and a GUE matrix and notes that it suffices to consider diagonal matrices H0 of the Poisson type. It also treats the regime where the Breit–Wigner width Γ1 measured in units of the mean level spacing D is much larger than unity.
- **Rank-one modification of Porter-Thomas:** A 2016 Bogomolny preprint argues that the rank-one term couples resonances to decay channels, which modifies the Porter-Thomas width distribution.

Nothing retrieved addresses the many-body or hard-core boson case or a theorem comparing the smallest width to the closest spacing. A follow-up search aimed at hard-core bosons or "Poisson" statistics with a single decay channel would be the next step.


````

### TOOL RESULT  2026-12-31T09:25:29

````
Web search results for query: "doctoral thesis subradiance inhomogeneous broadening Tavis-Cummings Richardson-Gaudin non-Hermitian slowest decay rate multiple excitations random frequencies"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2312.03833"},{"title":"541550 Fulltext","url":"https://research.chalmers.se/publication/541550/file/541550_Fulltext.pdf"},{"title":"Dynamics of mesoscopic qubit ensemble coupled to cavity: role of collective dark states","url":"https://ar5iv.labs.arxiv.org/html/1708.07645"},{"title":"Controlled Dicke Subradiance from a Large Cloud of Two-Level Systems","url":"https://arxiv.org/pdf/1201.2274"},{"title":"Critical phenomena and nonlinear dynamics in a spin ensemble strongly coupled to a cavity. I. Semiclassical approach","url":"https://arxiv.org/pdf/1903.06892"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1612.01774"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2207.09523"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2312.03833v1"},{"title":"dissertation plankensteiner david","url":"https://ritschgroup.uibk.ac.at/theses/dissertation_plankensteiner_david.pdf"},{"title":"Experimentally Accessible Quantum Phase Transition in a non-Hermitian Tavis-Cummings Model Engineered with Two Drive Fields","url":"https://arxiv.org/pdf/2004.14211"}]

I found no single doctoral thesis that matches the full query. The closest hits are related papers and theses on different parts of it.

- **Inhomogeneous Dicke model and subradiance:** Zhukov and colleagues study a disordered qubit ensemble in a single cavity mode, solved exactly with the Bethe ansatz. They restrict to the single-excitation regime and describe how subradiant-like modes become coupled once broadening is present (interpretations are developed in terms of so-called radiant and subradiant modes, which turn out to be coupled if broadening is present). This is the best match for the broadening and single-excitation parts of your query.
- **Disordered Tavis-Cummings and Richardson-Gaudin integrability:** Wierzchucka, Piazza and Claeys, in an arXiv preprint rather than a thesis, report that these models remain integrable in the presence of disorder, and their eigenstates have been shown to exhibit anomalous localization properties. Their paper covers two-excitation dynamics.
- **Richardson-Gaudin link to Dicke models:** A 2016 arXiv paper extends Richardson-Gaudin thermodynamic-limit methods to Bethe equations for the Dicke model, and notes that in contrast to the Richardson model, Dicke model supports arbitrarily large number of pseudo-particles through this degree of freedom.
- **Thesis with non-Hermitian effective Hamiltonians:** Karmstrand's 2024 Chalmers PhD thesis covers Tavis-Cummings models and effective non-Hermitian Hamiltonians, but the snippets do not show work on subradiance or inhomogeneous broadening.
- **Subradiance thesis:** Plankensteiner's Innsbruck dissertation treats subradiance in chains, using magnetic field gradients to set the phases needed to suppress emission. It does not appear to address Tavis-Cummings or Richardson-Gaudin models.
- **Inhomogeneous broadening and subradiance (free space):** A 2012 paper on controlled Dicke subradiance shows that inhomogeneous broadening can be used to store excitations in 'long-lived' subradiant modes. It is not a Tavis-Cummings study.

For the exact thesis, searching for Richardson-Gaudin or Bethe-ansatz Dicke model dissertations from university repositories, or checking the reference lists of the Zhukov and Wierzchucka papers, would be the most productive next steps.


````

### TOOL CALL Bash  2026-12-31T09:26:06

````
command:
cd /WORK; grep -n "comments" /TOOLS/list_issues.py | head -12
timeout 60 python3 -I /TOOLS/list_issues.py --comments 15685 2>&1 | cut -c1-200 | tail -8
curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://github.com/DelicateNorman/random-detunings-collective-loss/commits/main.atom' | grep -E '<(updated|title)>' | head
cat > scripts/deliver.py <<'E'
import json,re,os
o='out/'
small=[open('runs/'+f).read().strip() for f in sorted(os.listdir('runs')) if f.startswith('ss_')]
os.makedirs(o+'runs',exist_ok=True)
open(o+'runs/small_sizes.txt','w').write("\n".join(small)+"\n")
open(o+'README.md','w').write(r"""# Yes: the closest frequency pairs protect sqrt(N) excitations optimally

**Answer.** For $k=\lfloor\sqrt N\rfloor$, $N^{3/2}\Gamma_{N,k}\to1/24$ in probability. The statement is true.

**Stronger theorem.** Let $A_{N,k}=\frac N8\sum_{a\le k}d_{(a)}^2$, with $d_{(a)}$ the sorted internal gaps. For every fixed $\kappa<4/7$ and every sequence $1\le k\le N^\kappa$, $\Gamma_{N,k}/A_{N,k}\to1$ in probability. The limit in the question is the case $k=\lfloor\sqrt N\rfloor$.

The proof has no unproved assumption and no numerical step. It is in `proof.md`.

## Idea of the lower bound

Take any eigenvector $\psi$ of width $\Gamma$ and put $b=S^-\psi$, so $\|b\|^2=N\Gamma$. The commuting charges $R_j$ of the model satisfy $[S^-,R_j]=\sigma_j^-$. So $\sigma_j^-\psi=(r_j-R_j)b$ is small when $b$ is small, except inside groups of very close sites. This forces almost all $k$ excitations into singlets on close pairs. For each such pair a balance identity gives $|\langle\chi_a,b\rangle|\ge(1-o(1))Nd_a/(2\sqrt2)$, where $\chi_a$ is $\psi$ with the singlet removed. The vectors $\chi_a$ are almost orthogonal. Bessel's inequality then gives $N\Gamma\ge(1-o(1))\frac{N^2}8\sum_ad_a^2$, with the sharp constant.

## Claims

1. For $k=\lfloor\sqrt N\rfloor$, $N^{3/2}\Gamma_{N,k}\to1/24$ in probability. Proved in `proof.md`. The program tests only the constant and the exponents.
2. For every fixed $\kappa<4/7$ and $1\le k\le N^\kappa$, $\Gamma_{N,k}/A_{N,k}\to1$ in probability. The upper half holds for every fixed $\kappa<1$. Proved in `proof.md`. The program tests the exponents of the lower bound exactly.
3. The charges commute with each other and with $H$, and $[S^-,R_j]=\sigma_j^-$. Proved in `proof.md` (Lemma 2), checked in exact arithmetic at $N=5$.
4. The two-point identity and the singlet identity (Lemmas 3 and 4). Proved, and checked in exact arithmetic at $N=5$.
5. The Richardson construction for the upper bound (Lemma 10). Proved, and checked in exact arithmetic for $k=1,2,3$ at $N=5$. Floating-point solutions at $N=10^4$ and $10^5$ with $k=\lfloor\sqrt N\rfloor$ follow the pair formula.
6. The finite inequalities of the lower bound (Lemmas 5 to 8) hold with their explicit constants on all 936 eigenvectors tested. This is a floating-point test. The proof is in `proof.md`.

## Reproduce

`python3 -I verify.py` (about ten seconds, one core, needs numpy). The output is in `check_output.txt`. Each claim line says what was tested. Negative controls: a flipped sign in one charge, a wrong factor in the singlet identity, exponents beyond $4/7$, and the constant $N/4$ in place of $N/8$.

`src/small_sizes.py N k samples seed` diagonalizes $H$ directly. Results are in `runs/small_sizes.txt`. The median of $\Gamma/A$ lies between 0.90 and 1.01 for the sizes tried ($N$ from 18 to 45 for $k=2,3$, and $N=300$, $1200$ for $k=1$). Single samples range from 0.81 to 5.80 at $k=2,3$. These sizes are far from the limit and are no evidence for a rate.

## Closest earlier result

The proposers' [partial proof](https://github.com/DelicateNorman/random-detunings-collective-loss/blob/d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4/proof.md) has the upper bound for $k\le\sqrt N$ and the two-sided result for $k\le N^{1/7}/\log N$. It leaves the lower bound at $\sqrt N$ open. Section 5 of `proof.md` follows their upper bound. The lower bound, its method and the range up to $N^\kappa$ with $\kappa<4/7$ are new. That close pairs in singlets decay slowly is a familiar picture. The charges are the standard ones of Richardson-Gaudin models.

## What stays open

Nothing in the question. Beyond it, the lower bound for $k\ge N^{4/7}$ and the true rate of convergence are not treated.
""")
open(o+'log.md','a').write("""- 2026-12-31 09:14 UTC. Public issue search: no issue on this problem. Started from the proof sketch.
- 2026-12-31 09:16 UTC. Reworked the lower bound. All errors in the singlet identity are relative to the pair distance, so no auxiliary cutoff M is needed. The argument then covers all k up to N^c for every c below 4/7.
- 2026-12-31 09:17 UTC. A first estimate (number of pairs times the largest error) was too weak for pairs that are not in singlets. Replaced by a sum over sites (Lemma 7, last part).
- 2026-12-31 09:18 UTC. First run of the checker failed in claim 6. The cause was one numerical eigenvector with residual 1.3e-6 for a charge of norm 1.5e4, tested against an absolute tolerance. The residual test is now relative to the norm and is reported separately. No inequality or its tolerance was changed.
- 2026-12-31 09:20 UTC. Direct diagonalization at small sizes. Ratios scatter around one, as expected far from the limit.
- 2026-12-31 09:23 UTC. Wrote the full proof with explicit constants. Then checked every estimate, the end cases (bounded k, k = 1, the largest allowed exponent) and the direction of each bound.
- 2026-12-31 09:25 UTC. Repeated the public issue search and four web searches (exact claim, theses and personal pages, general theorem on rank-one losses). No earlier or competing answer found.
""")
open(o+'sources.md','a').write("""- https://arxiv.org/abs/2604.22919 . Abstract and supplement section II. Light in two dimensions. The average minimal one-excitation decay rate is computed under the assumption that the closest pair of atoms gives the minimum. Different model, and an assumption where we have a proof.
- https://arxiv.org/abs/nucl-th/0405011 . Also the passages on the Gaudin integrals of motion. The charges used here are of this standard form.
""")
P="https://github.com/DelicateNorman/random-detunings-collective-loss/blob/d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4/proof.md"
r=dict([setup field],claim="full solution",
title="Yes: N^{3/2} Gamma -> 1/24 at k = floor(sqrt N), and Gamma/A -> 1 for all k <= N^c with any c < 4/7",
open_part="The whole question: whether N^{3/2} Gamma_{N,k} tends to 1/24 in probability for k = floor(sqrt N). The missing part was the lower bound on the actual width at this k.",
builds_on="None among submitted solutions. The upper bound follows the proposers' partial proof linked in the proposal issue #15685.",
result=r"The statement is true: for $k=\lfloor\sqrt N\rfloor$, $N^{3/2}\Gamma_{N,k}\to1/24$ in probability. More generally, let $A_{N,k}=\frac N8\sum_{a\le k}d_{(a)}^2$ with $d_{(a)}$ the sorted internal gaps. For every fixed $\kappa<4/7$ and every sequence $1\le k\le N^\kappa$, $\Gamma_{N,k}/A_{N,k}\to1$ in probability. The new part is the lower bound, which holds for every eigenvector and does not assume completeness of the Richardson equations. With $b=S^-\psi$ and $\|b\|^2=N\Gamma$, the commuting Gaudin charges give $\sigma_j^-\psi=(r_j-R_j)b$. This forces all but a vanishing fraction of the excitations into singlets on close pairs. A balance identity and Bessel's inequality then give $N\Gamma\ge(1-o(1))\frac{N^2}8\sum_a d_a^2$ over these pairs, with the sharp constant. The matching upper bound is proved in full as well, following the proposers, and holds for $k\le N^\kappa$ with any fixed $\kappa<1$.",
checker_note="The limit theorems rest on the written proof. The program checks the operator identities in exact rational arithmetic at N=5, the exponents exactly, and in floating point every finite inequality of the lower bound on 936 eigenvectors, with negative controls.",
sources=["X. Zhang and Z. Cui, partial proof, "+P+", upper bound construction and the open lower bound",
"J. Dukelsky, S. Pittel, G. Sierra, arXiv:nucl-th/0405011, https://arxiv.org/abs/nucl-th/0405011, standard form of the charges and Richardson equations (abstract and passages on the integrals of motion)",
"D. A. Rowlands and A. Lamacraft, arXiv:1711.00828, https://arxiv.org/abs/1711.00828, related non-Hermitian Richardson-Gaudin model, slowest rate for equally spaced frequencies",
"D. A. Rowlands, doctoral thesis, Cambridge, https://www.repository.cam.ac.uk/handle/1810/284393, section 5.5, conjectured Weibull law for a related rate at random frequencies",
"arXiv:2309.04384, https://arxiv.org/abs/2309.04384, appendix C, numerics for one excitation with random detunings",
"arXiv:2604.22919, https://arxiv.org/abs/2604.22919, supplement section II, closest-pair assumption for the minimal one-excitation rate in a different model"],
software="Python 3.12.9, numpy 2.3.4",
notes=["Method: Gaudin charges, a singlet dichotomy for close pairs, a balance identity and Bessel's inequality. Upper bound by a fixed point of the Richardson equations and a permanent bound.",
"Hypotheses: detunings independent and uniform on [0,1], coupling 1/N, deterministic k between 1 and N^c with fixed c < 4/7.",
"Open beyond the question: the lower bound for k of order N^{4/7} or more, and the true rate of convergence.",
"Closest earlier result: the proposers' partial proof (upper bound for k <= sqrt N, two-sided for k <= N^{1/7}/log N). New here: the lower bound at sqrt N and for all k <= N^c with c < 4/7."],
[setup field])
assert len(r['title'])<=110,len(r['title'])
json.dump(r,open(o+'summary.json','w'),indent=1)
for f in ('README.md','proof.md','log.md','sources.md','summary.json'):
    t=open(o+f).read()
    for i,l in enumerate(t.split('\n')):
        if ';' in l or re.search(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|notes\.md|[setup file]',l): print(f,i+1,l[:120])
E
python3 -I scripts/deliver.py; cat out/runs/small_sizes.txt; ls -R out; date -u

description:
Write README, result, sources and log, then scan the style rules
````

### TOOL RESULT  2026-12-31T09:26:07

````
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
14:def comments(n):
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
29:    if a[0] == "--comments":
30:        return comments(int(a[1].lstrip("#")))
request failed: {"message":"API rate limit exceeded for 176.124.85.90. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","docum
  <title>Recent Commits to random-detunings-collective-loss:main</title>
  <updated>2026-12-31T05:44:57Z</updated>
    <title>
    <updated>2026-12-31T05:44:57Z</updated>
1200 1 20 Gamma/A min, median, max: 0.9995 1.0000 1.0000
18 3 20 Gamma/A min, median, max: 0.8864 0.9814 3.4626
20 3 10 Gamma/A min, median, max: 0.8168 0.9059 1.0626
24 2 60 Gamma/A min, median, max: 0.8555 0.9928 3.5446
300 1 100 Gamma/A min, median, max: 0.9718 1.0000 1.0000
45 2 12 Gamma/A min, median, max: 0.9590 0.9960 5.7975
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
small_sizes.txt

out/src:
small_sizes.py
Thu Dec 31 09:26:07 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:26:17

````
command:
cd /WORK; sed -n 14,60p /TOOLS/list_issues.py | cut -c1-200
UA='Mozilla/5.0 (compatible; generic-research-client)'
curl -s -m 40 -A "$UA" 'https://github.com/OpenRSI-Foundation/physics-commons/issues/15685' > runs/issue.html &
curl -s -m 40 -A "$UA" 'https://github.com/OpenRSI-Foundation/physics-commons/issues?q=is%3Aissue+91551' > runs/list.html & wait
wc -c runs/issue.html runs/list.html; grep -o '"totalCount":[0-9]*' runs/issue.html | sort | uniq -c | head; grep -oE '"issueCount":[0-9]+' runs/list.html | head -3; grep -oE '"title":"[^"]{5,160}' runs/list.html | head -8
TZ=UTC stat -c '%y %n' scripts/diag.py scripts/patch1.py out/src/small_sizes.py runs/ss_45_2_12_4.log runs/p1.log scripts/patch3.py out/README.md notes.md | cut -c12-19,36-

description:
Check public issue pages directly and get real file times
````

### TOOL RESULT  2026-12-31T09:26:18

````
def comments(n):
    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
    try:
        items = [c for c in json.loads(r.stdout) if not c["body"].strip().startswith("/")]
    except (ValueError, KeyError, TypeError):
        sys.exit("request failed: %s" % r.stdout[:200])
    for c in items:
        print("%s, %s\n  %s\n" % (c["user"]["login"], c["created_at"], re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", "", c["body"], flags=re.S))[:2000]))
    print("%d comment(s) on #%d" % (len(items), n))


def main(a):
    if not a:
        sys.exit(__doc__)
    if a[0] == "--comments":
        return comments(int(a[1].lstrip("#")))
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
    since = a[a.index("--since") + 1] if "--since" in a else ""
    q = urllib.parse.quote('repo:%s "%s"' % (REPO, pid))
    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
    try:
        items = json.loads(r.stdout)["items"]
    except (ValueError, KeyError):
        sys.exit("search failed: %s" % r.stdout[:200])
    n = 0
    for i in items:
        if i["created_at"] < since or not re.search(r"\b%s\b" % pid, i["title"] + " " + (i["body"] or "")[:3000]):
            continue
        n += 1
        m = re.search(r"### Result\s*\n+(.*?)(?=\n### |\Z)", i["body"] or "", re.S)
        print("#%d by %s, %s, labels %s\n  %s\n  Result: %s\n" % (i["number"], i["user"]["login"], i["created_at"],
              ",".join(l["name"] for l in i["labels"]) or "none", i["title"][:160], re.sub(r"\s+", " ", m.group(1))[:600] if m else "(no Result field)"))
    print("%d issue(s) name %s%s" % (n, pid, " since " + since if since else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
[1]-  Done                    curl -s -m 40 -A "$UA" 'https://github.com/OpenRSI-Foundation/physics-commons/issues/15685' > runs/issue.html
[2]+  Done                    curl -s -m 40 -A "$UA" 'https://github.com/OpenRSI-Foundation/physics-commons/issues?q=is%3Aissue+91551' > runs/list.html
256912 runs/issue.html
187223 runs/list.html
444135 total
     43 "totalCount":0
      2 "totalCount":6
"title":"[Newly posed problem] Can the closest frequency pairs protect a square-root number of excitations optimally?
"title":"Issues · OpenRSI-Foundation/physics-commons
"title":"Issues · OpenRSI-Foundation/physics-commons
09:19:59 scripts/diag.py
09:20:49 scripts/patch1.py
09:21:09 out/src/small_sizes.py
09:21:21 runs/ss_45_2_12_4.log
09:22:33 runs/p1.log
09:25:14 scripts/patch3.py
09:26:07 out/README.md
09:18:25 notes.md
````

### TOOL CALL Bash  2026-12-31T09:26:25

````
command:
cd /WORK; grep -oE '"(body|createdAt)":"[^"]{10,140}' runs/issue.html | grep -vE 'data:|http' | cut -c1-170 | sort -u | tail -14; grep -oE '"number":[0-9]+' runs/list.html | sort -u | head
cat > scripts/fixlog.py <<'E'
p='out/log.md'; s=open(p).read()
for a,b in [("09:14 UTC. Public","09:13 UTC. Public"),("09:16 UTC. Reworked","09:18 UTC. Reworked"),("09:17 UTC. A first","09:18 UTC. A first"),("09:18 UTC. First run","09:20 UTC. First run"),("09:20 UTC. Direct","09:21 UTC. Direct")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
s+="- 2026-12-31 09:27 UTC. Last look at the public issue list, the proposal page and the proposers' repository. The proposal is the only issue found, and the repository has no newer commit.\n"
open(p,'w').write(s)
E
python3 -I scripts/fixlog.py
cd out && python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt; python3 -I -m json.tool summary.json >/dev/null && echo json ok; tail -8 log.md | cut -c1-110; date -u

description:
Check proposal thread comments, fix log times, final checker run
````

### TOOL RESULT  2026-12-31T09:26:32

````
"body":"### Origin\n\nNewly posed from my own research\n\n### Field\n\nQuantum optics and open quantum systems, collective emission\n\n### Statement
"body":"Thank you for proposing this problem to Physics Commons.\n\nWhat happens next:\n1. A maintainer checks the proposal against the literature: 
"body":"Thank you for proposing this problem. It has been accepted as PC-91551 and will be listed in Physics Commons with proposer credit.\n\u003c!-
"createdAt":"2026-12-31T05:45:37Z
"createdAt":"2026-12-31T05:52:29Z
"createdAt":"2026-12-31T05:52:32Z
"createdAt":"2026-12-31T05:52:33Z
"createdAt":"2026-12-31T06:23:25Z
"createdAt":"2026-12-31T06:23:26Z
"createdAt":"2026-12-31T06:23:27Z
"number":15685
exit 0
ALL PASS
json ok
- 2026-12-31 09:13 UTC. Public issue search: no issue on this problem. Started from the proof sketch.
- 2026-12-31 09:18 UTC. Reworked the lower bound. All errors in the singlet identity are relative to the pair 
- 2026-12-31 09:18 UTC. A first estimate (number of pairs times the largest error) was too weak for pairs that
- 2026-12-31 09:20 UTC. First run of the checker failed in claim 6. The cause was one numerical eigenvector wi
- 2026-12-31 09:21 UTC. Direct diagonalization at small sizes. Ratios scatter around one, as expected far from
- 2026-12-31 09:23 UTC. Wrote the full proof with explicit constants. Then checked every estimate, the end cas
- 2026-12-31 09:25 UTC. Repeated the public issue search and four web searches (exact claim, theses and person
- 2026-12-31 09:27 UTC. Last look at the public issue list, the proposal page and the proposers' repository. T
Thu Dec 31 09:26:32 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:26:36

````
command:
cd /WORK; sed -i 's/09:27 UTC. Last look/09:26 UTC. Last look/' out/log.md; cat >> notes.md <<'E'
- 09:27 UTC FINISHED. Checklist: bound directions, explicit constants (800, 65, 14, 80, 320, 131, 2096), end cases (k=1: v=0; bounded k: J=0, k'=k; theta=1/14: class III exponent equals -theta/2) rechecked line by line. PASS lines say what is tested. Closest earlier result named in README/summary.json. No stored decimal constants used as rigorous bounds in verify.py (exact parts are Fractions, float parts labelled).
E
tail -1 out/log.md | cut -c1-60; ls out/summary.json

description:
Correct last log time and close notes
````

### TOOL RESULT  2026-12-31T09:26:36

````
- 2026-12-31 09:26 UTC. Last look at the public issue list, 
out/summary.json
````

## ASSISTANT  2026-12-31T09:26:38

Done.

## USER  2026-12-31T09:40:15

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T09:40:20

````
command:
cd /WORK; date -u; ls -la --time-sort=yes 2>/dev/null | head -12 || ls -lat | head -12; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-31T09:40:20

````
Thu Dec 31 09:40:20 UTC 2026
  88 1684 9987 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, proof.md in github.com/DelicateNorman/random-detunings-collective-loss at commit d17930ef (upper bound for k <= sqrt N, two-sided result for k <= N^{1/7}/log N, lower bound at floor(sqrt N) stated as open in its section 6)
[setup line removed]

Review report for PC-91551, written 2026-12-31T09:40Z. Started 2026-12-31T09:26Z.

## Does it settle the whole question?

The question has one part. "Prove or disprove that for k = floor(sqrt N), N^{3/2} Gamma_{N,k} -> 1/24 in probability over the detunings",
with H = sum w_j n_j - (i/N) S^+ S^-, w_j iid uniform on [0,1], Gamma_{N,k} = min of -Im z over the spectrum in the k sector.

- Part 1 (the only part): SETTLED, answer yes. Corollary of Theorem 1 in proof.md (kappa = 1/2, theta = 1/14), with Lemma 1 (b) for the constant.
- Narrowing: none. Same Hamiltonian, same normalisation 1/N, same Gamma, same k = floor(sqrt N), same mode of convergence, all N large
  (a limit statement, so "N large" is the question itself). No added hypothesis. The result is wider than asked (all k <= N^kappa, kappa < 4/7).
- Claim type "full solution" is right.

## What I checked and how

1. Statement. Compared problem.json with section 0 of proof.md word by word. Conventions agree (sigma^-, n_j, S^pm, sign of the loss term, definition of Gamma).
   Sanity: one pair with gap d has width 1/N - sqrt(1/N^2 - d^2/4) = N d^2/8 (1+o(1)), and sum_{a<=k} (a/N^2)^2 N/8 = k^3/(24 N^3). Both agree with 1/24.

2. Proof, line by line (all 273 lines). I rederived by hand:
   - Lemma 1 (Renyi representation, Markov constant 4/L, limit 1/3 of k^-3 sum (X_1+..+X_a)^2).
   - Lemma 2 (three-cycle cancellation, constant k(k-1-N), [S^-,n_j] = sigma_j^-), formulas (1) to (4).
   - Lemma 3 and the commutator norms behind (5), (6), (7) (counts 5+5 and 3+3). Lemma 4 and (8).
   - Lemma 5 (rho, tau, Schur bound, factor 4m). Lemma 6 (Gram row sums m^2 + 12 m beta Lam and 1 + 8 beta Lam). Lemma 7 (both cases and the total). Lemma 8 (each of the four error terms).
   - Lemma 9: (E1) to (E5) and the row-sum bound Lam = 7 L N^{1/7}. All ten exponents of section 4 recomputed by hand as affine functions of (theta, x), k = N^x. All are <= -theta/2 on 0 < theta <= 1/14, x <= 4/7 - theta.
   - Class split I to V is exhaustive. (13), (14), (15) follow. K >= k' holds because K is an integer.
   - Section 5: pair selection, (16), (17), Lemma 10 (Richardson identity), self-map and contraction constants (81, 5/16, 320, 131, 2096), imaginary part, Lemma 11 (permanent, cycle expansion, bound 2 eta^2/(1-2 eta) <= 1/4).
   I found no gap. No unstated hypothesis, no exchanged limit (N -> infinity is the only limit, all error terms are explicit powers of N), no step that holds only numerically.
   The lower bound uses one right eigenvector only (no left eigenvectors, no completeness, no diagonalisability).

   Own code in ref/ (written from the formulas, full 2^N space built with Kronecker products, swap built as a permutation matrix):
   - ref/mycheck_fast.py, N = 7, sectors k = 2 and 3, four detuning sets (two close pairs, random, a triple cluster), every eigenvector.
     Identity residuals: formula (1) 0, [R_j,R_l] <= 9.3e-10, [R_j,H] <= 9.2e-13, [S^-,R_j] - sigma_j^- <= 4.5e-13, sum w_j R_j - H - const <= 1.6e-13,
     beta^2 - N Gamma <= 3.9e-14, Lemma 3 <= 7.9e-15, Lemma 4 and (8) <= 1.9e-15, Phi_C = (r_C - R_C) b <= 2.4e-7 (triple cluster, ill conditioned) and <= 7.3e-11 otherwise.
     Inequalities (5), (6), (7), Lemma 5, 6 (a), 6 (b), 7 (S), 7 (N), 7 total, 8: smallest slack of each is >= 0 in all runs (smallest 9.9e-16 for (5), 1.2e-8 for Lemma 7, 3.7e-5 for Lemma 8).
     Dichotomy failures: 0 of 147 pair instances. Gamma_min/A = 1.00000 for two planted pairs at k = 2.
   - ref/mycheck2.py. Lemma 1 (b): N^3 A/k^3 = 0.0424 (mean of 6, N = 1e6, k = 1000) and 0
[... 6040 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:40:21

````
command:
timeout 60 python3 -I /TOOLS/list_issues.py PC-91551 | cut -c1-500 | head -12; timeout 60 python3 -I /TOOLS/list_issues.py --comments 15685 | cut -c1-300 | tail -8

description:
Recheck public issues and proposal thread
````

### TOOL RESULT  2026-12-31T09:40:22

````
0 issue(s) name PC-91551
request failed: {"message":"API rate limit exceeded for 176.124.85.90. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","documentation_url":"h
````

### TOOL CALL Bash  2026-12-31T09:40:58

````
command:
cd /WORK; cat > scripts/patch4.py <<'E'
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
# 1
("The sum of these is at most $6L(1+\\log N)\\le LN^{1/7}$. $\\square$",
 "The sum of these is at most $6L(1+\\log N)$, which is at most $LN^{1/7}$ for $N$ large (this needs $N$ of order $10^{17}$, so the constants are asymptotic ones). $\\square$"),
("On (E1), $\\sum_{i\\notin C(j)}1/(N|\\omega_{ij}|)\\le\\Lambda$ for all $j$.","On (E1), for $N$ large, $\\sum_{i\\notin C(j)}1/(N|\\omega_{ij}|)\\le\\Lambda$ for all $j$."),
# 2
("Let $a$ satisfy (S), let $\\beta\\le1$ and $3\\Lambda Nd\\le1$. Then","Let $a$ satisfy (S) and let $\\beta\\le1$. Then"),
("Lemma 8 applies, since $3\\Lambda Nd_a\\le21LN^{-\\theta}\\le1$. By (11) all its relative errors","Lemma 8 applies, since $\\beta\\le1$. By (11) and $3\\Lambda Nd_a\\le21LN^{-\\theta}$, all its relative errors"),
# 3
("A half-open interval of length $1/N$ meets at most three cells, and each holds at most $q-1\\le L$ points.",
 "With probability one no detuning is an endpoint of a cell. Apart from such endpoints, a half-open interval of length $1/N$ meets at most two cells, and each holds at most $q-1\\le L$ points. So it contains at most $2L\\le3L$ detunings."),
# 4
("almost surely. The limit is $1/24$.",
 "almost surely. The representation is used separately for each $N$, and the variables for different $N$ need not be related. This does no harm. For each $N$ the vector $(X_1,\\dots,X_k)$ has the law of the first $k$ terms of that one infinite sequence, and convergence in probability to a constant depends only on the law for each $N$. So $k^{-3}\\sum_{a\\le k}(X_1+\\dots+X_a)^2\\to1/3$ in probability, also when the $X_j$ change with $N$. The same holds for $T/N\\to1$, and the product of the factors tends to $1/24$ in probability."),
# 6, 7
("3. *No completeness is used.*",
 "3. *Single samples.* The theorem is a statement in probability. It does not say that $\\Gamma_{N,k}\\approx A_{N,k}$ for every choice of detunings. If three detunings are very close to each other, two of the smallest gaps share a site and cannot both hold a singlet, and $\\Gamma_{N,k}$ can be much larger than $A_{N,k}$. For $k\\le N^\\kappa$ such triples are too few to matter (Section 5.1). At small $N$ the ratio can also be below one.\n4. *No completeness is used.*"),
])
ed('out/verify.py',[
("    worst = 1e9; nS = npos = 0; tol = 1e-8\n",
 "    nS = npos = 0; tol = 1e-8\n    Lam = max(Lam, 1.)                                      # the lemmas assume Lam >= 1\n    slack = {}; ident = 0.                                  # smallest slack per lemma, largest error in beta^2 = N Gamma\n    def add(name, x): slack[name] = min(slack.get(name, math.inf), x)\n"),
("        res = []                                            # slack of each inequality, must be >= 0\n        res.append(tol - abs(be*be - N*G))\n",
 "        ident = max(ident, abs(be*be - N*G))\n"),
("        res.append(4*m*(1+4*Lam)**2*k*be**2 - tot)                                     # Lemma 5",
 "        add('5', 4*m*(1+4*Lam)**2*k*be**2 - tot)"),
("            res.append((m*(m-1) + (m-1)*(2*be**2+10*be)*Lam)*be**2 - lhs)              # Lemma 6",
 "            add('6a sharp', (m*(m-1) + (m-1)*(2*be**2+10*be)*Lam)*be**2 - lhs)          # before beta <= 1 is used\n            if be <= 1: add('6a', (m*m + 12*m*be*Lam)*be**2 - lhs)                       # as stated"),
("                res.append(eps - pT + tol)                                             # Lemma 7 (S)\n                res.append(N*d*(1 + lam*be) - np.linalg.norm(PT@b) + tol)\n",
 "                add('7S sharp', min(eps - pT, N*d*(1 + lam*be) - np.linalg.norm(PT@b)))\n                add('7S', min(3*Lam*N*d - pT, N*d*(1 + 3*Lam*be) - np.linalg.norm(PT@b)))\n"),
("                res.append(s2*abs(np.vdot(b, chi)) - low + tol)                         # Lemma 8\n",
 "                add('8 sharp', s2*abs(np.vdot(b, chi)) - low)\n                if be <= 1:\n                    low8 = N*d/(2*s2)*(1 - 2*(3*Lam*N*d)**2 - 24*Lam*be - 4*be - 12*Lam*be**2)\n                    add('8', abs(np.vdot(b, chi)) - low8); npos += low8 > 0\n"),
("nS += 1; npos += low > 0.25*N*d\n","nS += 1\n"),
("            res.append((N*dm)**2*(1+4*Lam)**2*k - nonS + tol)                           # Lemma 7, total over (N)",
 "            add('7N total', (N*dm)**2*(1+4*Lam)**2*k - nonS)"),
("                nonS += pS\n",
 "                nonS += pS\n                Epsi = R[i]@psi - 2j/(N*(w[i]-w[j]))*(PS@psi)\n                add('7N', (N*d)**2*np.linalg.norm(Epsi)**2 - pS)\n"),
("            res.append(up2 - sum(abs(c)**2 for c in chis) + tol); res.append(up2 - rhs2 + tol)\n        worst = min(worst, min(res))\n    return worst, nS, len(ev), joint, npos\n",
 "            sq = sum(abs(c)**2 for c in chis); add('6b sharp', up2 - sq)\n            if be <= 1: add('6b', (1 + 8*be*Lam)*be**2 - sq)\n    return slack, ident, nS, len(ev), joint, npos\n"),
("rhs2 = 0.; nonS = 0.","nonS = 0."),
("chis.append(np.vdot(b, chi)); rhs2 += (max(low, 0)/s2)**2\n","chis.append(np.vdot(b, chi))\n"),
("    worst = 9; nS = nv = 0; jt = 0.; runs = npos = 0\n","    slack = {}; nS = nv = 0; jt = idn = 0.; runs = npos = 0\n"),
("a, b, c, d, e = finite_checks(w, k1, 4*d0)\n            worst = min(worst, a); nS","a, f, b, c, d, e = finite_checks(w, k1, 4*d0)\n            for name, x in a.items(): slack[name] = min(slack.get(name, math.inf), x)\n            idn = max(idn, f); nS"),
])
s=open('out/verify.py').read()
i=s.index('    print("   float: %d systems'); j=s.index('    neg = all(x < 1.9')
s=s[:i]+'''    print("   float: %d systems, %d eigenvectors, %d singlet-type pairs (%d with a positive bound in Lemma 8 as stated)" % (runs, nv, nS, npos))
    print("   float: |beta^2 - N Gamma| at most %.1e, joint eigenvector residual relative to the charge norm %.1e" % (idn, jt))
    names = ["5", "6a", "6b", "7S", "7N", "7N total", "8"]
    print("   float: smallest slack (right side minus left side, no tolerance added), constants as stated: " + ", ".join("Lemma %s %.1e" % (q, slack[q]) for q in names))
    print("   float: the same with the sharper constants of the proofs, for every beta: " + ", ".join("%s %.1e" % (q, x) for q, x in sorted(slack.items()) if "sharp" in q))
    print("   float: width over (N/8) sum d^2 with k planted pairs: " + " ".join("%.5f" % x for x in shr))
'''+s[j:]
a="report(6, worst >= 0 and jt < 1e-8 and"
assert s.count(a)==1
s=s.replace(a,"report(6, all(q in slack for q in names) and min(slack.values()) >= -1e-8 and idn < 1e-8 and jt < 1e-8 and")
open('out/verify.py','w').write(s)
E
cp -r out scripts/out_before_review; python3 -I scripts/patch4.py && grep -n "res\b\|worst\|tol\b" out/verify.py | head -20; export OMP_NUM_THREADS=1; (cd out; time python3 -I verify.py > check_output.txt; echo exit $?); tail -8 out/check_output.txt

description:
Apply proof and checker fixes, rerun checker
````

### TOOL CALL Bash  2026-12-31T09:41:03

````
command:
cd /WORK; cat > out/src/triple_example.py <<'E'
"""One sample with three very close detunings: the width is far above A_{N,k} (float).
Usage: python3 -I triple_example.py"""
import itertools, numpy as np
def ratio(w, k):
    w = np.sort(np.array(w)); N = len(w); S = np.array(list(itertools.combinations(range(N), k)))
    M = np.zeros((len(S), N)); M[np.arange(len(S))[:, None], S] = 1
    ev = np.linalg.eigvals(np.diag(M@w - 1j*k/N) + ((M@M.T) == k-1)*(-1j/N))
    return -ev.imag.max()/(N/8*(np.sort(np.diff(w))[:k]**2).sum())
rest = [.1, .27, .58, .74, .93]
print("two separate close pairs, N=9, k=2: Gamma/A = %.4f" % ratio(rest + [.4, .4001, .65, .6501], 2))
print("one close triple,         N=8, k=2: Gamma/A = %.3e" % ratio(rest + [.4, .4001, .4002], 2))
E
python3 -I out/src/triple_example.py | tee out/runs/triple_example.txt
sed -n 1,40p out/sources.md | cut -c1-150
curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://github.com/DelicateNorman/random-detunings-collective-loss/commits/main.atom' | grep -c '<entry>'
curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://github.com/OpenRSI-Foundation/physics-commons/issues/15685' | grep -oE '"createdAt":"[^"]{10,30}' | sort -u | tail -2; date -u

description:
Compute the close-triple example and recheck public pages
````

### TOOL RESULT  2026-12-31T09:41:05

````
124:    nS = npos = 0; tol = 1e-8
205:    worst = 9
209:        worst = min(worst, abs(per(M))/abs(per(M[1:, 1:])))
210:    return worst

real	0m6.553s
user	0m6.446s
sys	0m0.104s
exit 0
CLAIM 5: PASS  [exact, N=5, k=1,2,3] H Psi - (sum z) Psi = -(i/N) S^+ sum_a (c_a - iN) Psi_a for arbitrary roots. [float] solutions at k=floor(sqrt N) follow the pair formula within 10 percent
   float: 33 systems, 936 eigenvectors, 420 singlet-type pairs (16 with a positive bound in Lemma 8 as stated)
   float: |beta^2 - N Gamma| at most 6.8e-14, joint eigenvector residual relative to the charge norm 9.3e-11
   float: smallest slack (right side minus left side, no tolerance added), constants as stated: Lemma 5 1.0e-04, Lemma 6a 1.3e-07, Lemma 6b 2.0e-10, Lemma 7S 2.5e-04, Lemma 7N 1.7e-09, Lemma 7N total 5.1e-05, Lemma 8 2.0e-06
   float: the same with the sharper constants of the proofs, for every beta: 6a sharp 4.3e-08, 6b sharp 1.5e-10, 7S sharp 2.5e-04, 8 sharp 9.1e-07
   float: width over (N/8) sum d^2 with k planted pairs: 1.00000 1.00000 1.00000
CLAIM 6: PASS  [float, test and not proof] every inequality of the lower bound, with its explicit constant, holds on all eigenvectors tested. Constant N/8 is attained within 1 percent. Control: N/4 is refuted
ALL PASS
````

### TOOL RESULT  2026-12-31T09:41:07

````
two separate close pairs, N=9, k=2: Gamma/A = 1.0000
one close triple,         N=8, k=2: Gamma/A = 7.784e+05
# Sources opened

- Proposers' partial proof, https://github.com/DelicateNorman/random-detunings-collective-loss/blob/d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4/proof.md 
- https://arxiv.org/abs/nucl-th/0405011 . Abstract and section headings. Review of Richardson-Gaudin models.
- https://arxiv.org/abs/1711.00828 . Abstract. Noisy spins mapped to a non-Hermitian Richardson-Gaudin model.
- https://arxiv.org/abs/2108.01677 . Abstract. Open XXZ Richardson-Gaudin models.
- https://arxiv.org/abs/2507.19467 . Abstract. Random driven Dicke model.
- https://arxiv.org/abs/1812.09784 . Abstract. Subradiant states of an atom chain.
- https://arxiv.org/abs/2609.03040 . Abstract. Dark states in a half-waveguide.
- https://arxiv.org/abs/2604.03576 . Abstract. Disorder and subradiant decay rates.
- https://arxiv.org/abs/1711.00828 . Also the main text on the exact solution. The slowest rate is found for equally spaced frequencies.
- https://arxiv.org/abs/2108.01677 . Also the text on the picket-fence model. The decay rate grows logarithmically with size there.
- https://arxiv.org/abs/2507.19467 . Also the main text. Equidistant detunings, numerical Liouvillian spectrum with drive.
- https://www.repository.cam.ac.uk/handle/1810/284393 . D. A. Rowlands, doctoral thesis, Cambridge. Section 5.5. Conjectures a Weibull law for the rel
- https://arxiv.org/abs/2309.04384 . Appendix C. Numerics for the slowest one-excitation rate with random detunings in atom arrays.
- https://arxiv.org/abs/1304.5451 . Abstract and the passages on widths. One excitation, common decay channel with disorder, average subradiant width.
- https://arxiv.org/abs/1411.2963 . Abstract and section II.3. Detunings that cancel in pairs give products of dimers as driven dark states.
- https://arxiv.org/abs/2510.04267 . Abstract and headings. Inhomogeneous spins with dissipation decreasing in time.
- https://arxiv.org/abs/2312.03833 . Abstract and headings. Two-excitation sector of disordered Tavis-Cummings models.
- https://arxiv.org/abs/2604.03954 . Abstract. Subradiant modes of an ordered array in a waveguide.
- https://arxiv.org/abs/2604.22919 . Abstract and supplement section II. Light in two dimensions. The average minimal one-excitation decay rate is com
- https://arxiv.org/abs/nucl-th/0405011 . Also the passages on the Gaudin integrals of motion. The charges used here are of this standard form.
1
"createdAt":"2026-12-31T06:23:26Z
"createdAt":"2026-12-31T06:23:27Z
Thu Dec 31 09:41:07 UTC 2026
````

## ASSISTANT  2026-12-31T09:41:14

Every inequality now holds with positive slack and no tolerance added, so I'll make the claim 6 test strict. Then I'll sort the sources by how much of each was read and update the rest.

### TOOL CALL Bash  2026-12-31T09:41:33

````
command:
cd /WORK; cat > scripts/patch5.py <<'E'
import json,re
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/verify.py',[("min(slack.values()) >= -1e-8","min(slack.values()) >= 0"),("nS = npos = 0; tol = 1e-8\n","nS = npos = 0\n")])
ed('out/README.md',[
("hold with their explicit constants on all 936 eigenvectors tested. This is a floating-point test. The proof is in `proof.md`.",
 "hold with the constants as stated on all 936 eigenvectors tested. The program prints the smallest slack of each lemma, with no tolerance added. All are positive. It also tests the slightly sharper constants that appear inside the proofs. This is a floating-point test. The proof is in `proof.md`."),
("These sizes are far from the limit and are no evidence for a rate.",
 "These sizes are far from the limit and are no evidence for a rate.\n\nThe theorem is a statement in probability, not for every sample. A ratio below one at small $N$ does not contradict it. In the other direction, a sample with three very close frequencies can have $\\Gamma$ far above $A$, because two gaps that share a site cannot both hold a singlet. `src/triple_example.py` shows one with $\\Gamma/A$ above $7\\cdot10^5$ at $N=8$, $k=2$ (`runs/triple_example.txt`). Such triples are too few to matter in the limit.\n\nThe constants in the proof are asymptotic. For example, one row-sum bound with the stated constant needs $N$ of order $10^{17}$."),
])
open('out/sources.md','w').write("""# Sources opened

The proof is self-contained. Only the first group is used in it. The other entries are background, and no step depends on them.

## Used in the proof or for the comparison with earlier work

- X. Zhang and Z. Cui, partial proof, https://github.com/DelicateNorman/random-detunings-collective-loss/blob/d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4/proof.md . Sections 1 to 6. Upper bound for k up to sqrt N, two-sided result for smaller k, lower bound at sqrt N left open. Section 5 of our proof follows its upper bound.
- https://arxiv.org/abs/nucl-th/0405011 . Abstract, section headings and the passages on the Gaudin integrals of motion. The charges used here are of this standard form. All that is used about them is proved in Lemma 2.

## Background, relevant passages read

- https://arxiv.org/abs/1711.00828 . Abstract and the main text on the exact solution. Noisy spins mapped to a non-Hermitian Richardson-Gaudin model. The slowest rate is found for equally spaced frequencies.
- https://arxiv.org/abs/2108.01677 . Abstract and the text on the picket-fence model. The decay rate grows logarithmically with size there.
- https://arxiv.org/abs/2507.19467 . Abstract and main text. Random driven Dicke model. Equidistant detunings, numerical Liouvillian spectrum with drive.
- https://www.repository.cam.ac.uk/handle/1810/284393 . D. A. Rowlands, doctoral thesis, Cambridge. Section 5.5. Conjectures a Weibull law for the relaxation rate at independent random frequencies.
- https://arxiv.org/abs/2309.04384 . Appendix C. Numerics for the slowest one-excitation rate with random detunings in atom arrays.
- https://arxiv.org/abs/1304.5451 . Abstract and the passages on widths. One excitation, common decay channel with disorder, average subradiant width.
- https://arxiv.org/abs/1411.2963 . Abstract and section II.3. Detunings that cancel in pairs give products of dimers as driven dark states.
- https://arxiv.org/abs/2604.22919 . Abstract and supplement section II. Light in two dimensions. The average minimal one-excitation decay rate is computed under the assumption that the closest pair of atoms gives the minimum. Different model, and an assumption where we have a proof.

## Background, abstract only (section headings where noted)

- https://arxiv.org/abs/1812.09784 . Abstract only. Subradiant states of an atom chain.
- https://arxiv.org/abs/2609.03040 . Abstract only. Dark states in a half-waveguide.
- https://arxiv.org/abs/2604.03576 . Abstract only. Disorder and subradiant decay rates.
- https://arxiv.org/abs/2510.04267 . Abstract and headings only. Inhomogeneous spins with dissipation decreasing in time.
- https://arxiv.org/abs/2312.03833 . Abstract and headings only. Two-excitation sector of disordered Tavis-Cummings models.
- https://arxiv.org/abs/2604.03954 . Abstract only. Subradiant modes of an ordered array in a waveguide.
""")
r=json.load(open('out/summary.json'))
r['checker_note']="The limit theorems rest on the written proof. The program checks the operator identities in exact rational arithmetic at N=5, the exponents exactly, and in floating point every finite inequality of the lower bound with its stated constant on 936 eigenvectors (all slacks positive), with negative controls."
r['notes'].append("The theorem is a statement in probability with asymptotic constants. Single samples can deviate: a very close triple of frequencies gives a width far above A, and at small N the ratio can be below one.")
r['notes'].append("Only the proposers' proof and the standard form of the charges (arXiv:nucl-th/0405011) enter the argument. The other sources are background.")
json.dump(r,open('out/summary.json','w'),indent=1)
open('out/log.md','a').write("""- 2026-12-31 09:41 UTC. An independent review of the files found no gap and eight minor points. All were addressed.
  - Proof: "for N large" is now stated at the row-sum bound of Lemma 9. An unused hypothesis of Lemma 8 was removed. The cell count in (E1) is now two. Lemma 1 (b) explains why the almost sure limit for one sequence is enough. A remark on single samples was added.
  - Checker, claim 6: Lemmas 6, 7 and 8 are now tested with the constants as stated and also with the sharper ones inside the proofs. The smallest slack is printed for each lemma without a tolerance. The identity beta^2 = N Gamma is reported separately. The pass condition is now a slack of at least zero. Before, the printed slack was only the tolerance of that identity.
  - README: a note on single samples, with an example of a close triple. Sources: sorted by how much of each was read.
  - No statement of a theorem and no claim changed.
- 2026-12-31 09:41 UTC. Looked again at the public issue list, the proposal page and the proposers' repository. No other issue, no new comment, no newer commit.
""")
for f in ('README.md','proof.md','log.md','sources.md','summary.json'):
    for i,l in enumerate(open('out/'+f).read().split('\n')):
        if ';' in l or re.search(r'(plan|brief|prior|review|notes|[setup file])\.md|list_issues\.py',l): print(f,i+1,l[:120])
E
python3 -I scripts/patch5.py; cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -c "PASS  " check_output.txt; tail -1 check_output.txt; grep -n "smallest slack" check_output.txt | cut -c1-330; python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),repr(r['setup field']))"; grep -n "two cells\|for \$N\$ large, \$.sum\|Let \$a\$ satisfy\|need not be related\|Single samples" proof.md | cut -c1-140; rm -rf __pycache__; ls . runs src; date -u

description:
Update deliverables, make the test strict, rerun and scan
````

### TOOL RESULT  2026-12-31T09:41:40

````
exit 0
6
ALL PASS
11:   float: smallest slack (right side minus left side, no tolerance added), constants as stated: Lemma 5 1.0e-04, Lemma 6a 1.3e-07, Lemma 6b 2.0e-10, Lemma 7S 2.5e-04, Lemma 7N 1.7e-09, Lemma 7N total 5.1e-05, Lemma 8 2.0e-06
[setup value] full solution 99 ''
35:(b) For $a\le k\le N^\kappa$ all denominators are $N(1+o(1))$ uniformly. Hence $N^3A_{N,k}/k^3=\frac18(N/T)^2(1+o(1))\,k^{-3}\sum_{a\le k
128:**Lemma 8 (each singlet pair costs its share).** Let $a$ satisfy (S) and let $\beta\le1$. Then
149:On (E1), for $N$ large, $\sum_{i\notin C(j)}1/(N|\omega_{ij}|)\le\Lambda$ for all $j$.
151:*Proof.* (E1) Divide $[0,1]$ into $N$ cells of length $1/N$. A given cell contains at least $q=\lceil L\rceil$ points with probability a
267:3. *Single samples.* The theorem is a statement in probability. It does not say that $\Gamma_{N,k}\approx A_{N,k}$ for every choice of d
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

runs:
small_sizes.txt
triple_example.txt

src:
small_sizes.py
triple_example.py
Thu Dec 31 09:41:40 UTC 2026
````

## ASSISTANT  2026-12-31T09:41:43

Done.
