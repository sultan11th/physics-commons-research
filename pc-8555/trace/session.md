# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-8555. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T12:28:30 to 2026-12-25T13:17:33.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T12:28:31

[Instruction text removed. It starts the work on PC-8555 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T12:28:33

````
command:
date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-8555 | head -40
````

### TOOL RESULT  2026-12-25T12:28:34

````
Fri Dec 25 12:28:33 UTC 2026
.:
total 104
drwxrwxr-x   7 user user  4096 Dec 25 12:28 .
drwxrwxr-x 543 user user 24576 Dec 25 12:28 ..
-rw-rw-r--   1 user user  7233 Dec 24 23:05 notes_statement.md
drwxrwxr-x   9 user user  4096 Dec 25 12:27 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 23:05 out
-rw-rw-r--   1 user user  5556 Dec 24 23:05 notes_plan.md
-rw-rw-r--   1 user user  6612 Dec 25 12:28 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 23:03 runs
drwxrwxr-x   3 user user  4096 Dec 25 12:27 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 12:28 ..
-rw-rw-r-- 1 user user    2 Dec 25 00:17 accepted_results.json
-rw-rw-r-- 1 user user 3366 Dec 25 00:17 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 00:17 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 00:17 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 23:05 .
drwxrwxr-x 7 user user 4096 Dec 25 12:28 ..
-rw-rw-r-- 1 user user 1323 Dec 25 12:28 log.md
-rw-rw-r-- 1 user user 1765 Dec 25 12:28 sources.md
   75   969  5556 notes_plan.md
   72  1244  7233 notes_statement.md
   84  1130  6612 notes_literature.md
  231  3343 19401 total
0 issue(s) name PC-8555
````

### TOOL CALL Bash  2026-12-25T12:28:34

````
command:
cat notes_plan.md | head -150; ls [agent-state path redacted] 2>/dev/null
````

### TOOL RESULT  2026-12-25T12:28:34

````
[setup line removed]

## Main target

Theorem to prove. Let m, n >= 3 and let rho be an absolutely PPT (APPT) state on C^m x C^n. Then there are kappa_A, kappa_B, each a convex
combination of covariance matrices of pure states, with Gamma(rho) >= kappa_A (+) kappa_B. So the covariance matrix criterion (CMC) never
detects entanglement in an APPT state. The case min(m,n) = 2 is known, because there APPT equals absolutely separable.

## What counts as settled

A proof for all m, n >= 3, or one APPT state with a certified violation. A proof for one dimension pair, or only for states with maximally
mixed marginals, is a partial result and is not the target. Numerical search is support only.

## Routes

Route A (preferred): dual form plus spectral bounds.
1. Known (convex duality, and Prop. V.2 of 0803.0757, CMC violation iff a local uncertainty relation detects the state). CMC holds iff for all
   real P, Q >= 0: ||P^(1/2) C Q^(1/2)||_1 <= sqrt(s_P s_Q). Here C is the off-diagonal block, s_P = Tr(P Gamma_A) - min_psi Tr(P gamma(psi)).
2. Routine. ||P^(1/2) C Q^(1/2)||_1 = Tr[(rho - rho_A x rho_B) K] with ||K||_F^2 <= ||P||_F ||Q||_F. If purity <= 2/d (d = mn) then
   ||rho - rho_A x rho_B||_F <= delta, where delta^2 = purity - 1/d.
3. Routine. For rho_A = 1/m: s_P >= max(||P||_op/m, Tr P/(m(m+1))) for P on traceless operators (use the eigenbasis ensemble and the uniform
   ensemble). Hence s_P >= ||P||_F/(m sqrt(m+1)). On B the rank can be cut to m^2-1.
4. So for maximally mixed marginals the claim follows from d*delta^2 <= 1/sqrt((m+1) min(n+1, m^2-1)).
   - m = 3, n >= 5: follows from the known APPT purity maximum (2611.01306, Theorem A).
   - m = 3, n = 3 and 4: the crude constant misses (0.2645 against 0.2500, 0.2245 against 0.2236). Needs a sharper qutrit lemma. Small open
     step, numerics say the true constant is much better (0.229 against the proven 0.167).
   - m >= 4: needs an upper bound on APPT purity. The head-tail inequalities G_k, k = 2..m, look sufficient numerically. Analytic proof for all
     m, n is open but looks routine (G_k gives roughly d*delta^2 = O(log m/m^2) against a need of about 1/(m+1) when m = n).
5. OPEN, the hardest step: marginals that are not maximally mixed. Two ideas are in `notes_statement.md` (the shifted linear witness, and concavity).
   For m = n >= 8 a crude version of the first idea seems to close by hand estimate. For n much larger than m purity alone cannot work,
   and the positivity or ratio bounds of APPT spectra must be used.

Route B: bound the witness spectrum directly. For W = sum_k (A_k x 1 + 1 x B_k)^2 - U_A - U_B, show sum_i lambda_i(down) mu_i(up) >= 0 for all APPT
spectra. Known: this is the exact condition for one W (Lemma 1 of 1405.5853). Open: control of the spectrum of W. It loses less than purity.

Route C: build kappa_A, kappa_B explicitly from an ensemble adapted to the singular vectors of C. Known: the set of states that pass CMC is convex
and contains all separable states, so only extreme APPT points matter. Open: the choice of ensemble. Useful as a tool inside step 5.

## Probe

All scripts are in `scripts/`, outputs in `runs/`. R is the maximum over P, Q of the ratio in step 1. CMC is violated iff R > 1.
- Checks of the optimiser: isotropic qutrit states give R = 0.7994, 0.9991, 1.1991 against exact 0.8, 1, 1.2. Separable states stay below 1.
- Search over APPT states (3x3 and 3xn use the exact LMIs). Best R: 3x3 0.7272 (118 runs), 3x4 0.559 (35 runs), 3x5 0.492, 3x6 0.484, 3x9 0.387.
  No violation. The 3x3 value equals 8/11, reached by spectrum (3,1^8)/11 with a maximally entangled top eigenvector and P = 1.
- Search over the larger ball purity <= the conjectured APPT maximum (positivity ignored): best R 0.806 (3x3), 0.849 (3x4), 0.961 (4x4). Also no violation.
- The 4x4 value 0.961 matches step 3 for five anticommuting 4x4 matrices, so that lemma is tight there.
These are local searches. They support the theorem and prove n
[... 1555 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:28:34

````
command:
head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-25T12:28:34

````
# Brief: CMC never detects absolutely PPT states (target theorem)

## Statement
rho on C^m x C^n is absolutely PPT (APPT) if (U rho U*)^{T_B} >= 0 for every unitary U. Gamma is the real symmetric covariance matrix of the observables
{G_a x 1} and {1 x H_b}, with G_a, H_b complete orthonormal Hermitian bases (Tr G_a G_b = delta_ab). Entries: <(XY+YX)/2> - <X><Y>.
Blocks: Gamma = [[Gamma_A, C],[C^T, Gamma_B]]. CMC: there exist kappa_A in conv{gamma(psi)}, kappa_B in conv{gamma(phi)}, psi and phi pure, with
Gamma >= kappa_A (+) kappa_B. Question: do all APPT states satisfy CMC, or can it detect entanglement in one? Open for m, n >= 3.
Success: a proof for ALL m, n >= 3, or one certified violating APPT state. Everything found so far points to a proof.
Independent or joint weights for kappa_A and kappa_B give the same set, because the hull of a product set is the product of the hulls.

## Bar and sources
- 1405.5853 (posed the question). Sec. 3: APPT LMIs for m = 3, eq. (1). Lemma 1: min over U of Tr(A U B U*) = sum lambda_j mu_{N-j+1}. Theorem 1: realignment
  cannot detect APPT. Open sentence in the conclusion (cache line 754). It gives no result on CMC.
- 0803.0757 (CMC). Prop. II.12 concavity of covariance matrices. Prop. III.1 CMC. Prop. IV.2: ||C||_1^2 <= (1-Tr rho_A^2)(1-Tr rho_B^2).
  Cor. IV.11: CMC implies realignment. Prop. V.2: CMC violated iff some local uncertainty relation detects the state. Nothing on APPT.
- 2611.01306, Theorem A: max APPT purity on 3xn is (3n+8)/(3n+2)^2 for 3 <= n <= 8 and 3/(8n) for n >= 9.
- 2611.01492, eq. (1.1) and Lemma 2.2: G_k >= 0 for APPT, 2 <= k <= m, that is
  sum of the k(k-1)/2 largest eigenvalues <= sum of the k(k+1)/2 smallest. Theorem A: max purity m/((m^2-1)n) for (m-1)n even when n is large
  (n >= 2m^2-4 for m even, n >= 2m^2-m-4 for m odd). The purity conjecture max{(d+8)/(d+2)^2, central value} FAILS for some m >= 10, so do not cite it as a bound.
- 2610.12000, Theorem 1: two-qutrit Bell-diagonal APPT states are separable.
- Paper cache: `/PAPERS/<id>.txt`, or the `read_paper.py` tool.
- Exact APPT test in vector form: for every unit v >= 0 in R^m, sum_i lambda_i(down) mu_i(up) >= 0, where mu is the list {v_i^2}, {+-v_i v_j, i<j}, and
  mn-m^2 zeros. Flat v on k entries gives G_k.

## Derivations so far (hand derivations, recheck each)
d = mn, delta^2 = Tr rho^2 - 1/d.
1. Dual form. CMC iff for all P, Q >= 0: ||P^(1/2) C Q^(1/2)||_1 <= sqrt(s_P s_Q), s_P = Tr P Gamma_A - min_psi Tr P gamma(psi).
   (Separate with Z = [[P,R],[R^T,Q]] >= 0, optimise R, then rescale P -> tP, Q -> Q/t.)
2. LHS = Tr[(rho - rho_A x rho_B)K], K = sum A_k x B_k, ||K||_F^2 <= ||P||_F ||Q||_F by Cauchy-Schwarz. Write rho - 1/d as
   traceless-traceless part T plus local parts a, b. Then ||C||_F <= |T| + |a||b| <= t + (sqrt(d)/2)(delta^2 - t^2) <= delta if delta <= 1/sqrt(d).
3. Ensemble bound. For any pure ensemble of rho_A, s_P >= Tr P(Gamma_A - sum p_i gamma(psi_i)). At rho_A = 1/m, P on traceless operators:
   eigenbasis of the top eigen-operator gives s_P >= ||P||_op/m, uniform ensemble gives Tr P/(m(m+1)). With S = Tr P/||P||_op and
   ||P||_F <= ||P||_op sqrt(S): s_P/||P||_F >= max(1/(m sqrt S), sqrt S/(m(m+1))) >= 1/(m sqrt(m+1)).
   For B replace Q by Q^(1/2) Pi Q^(1/2), Pi the projection on the range of Q^(1/2) C^T P^(1/2). The LHS is unchanged and the ensemble bound is monotone in Q,
   so rank <= m^2-1 and s_Q/||Q||_F >= 1/(n sqrt(min(n+1, m^2-1))).
4. Mixed marginals: enough that d delta^2 <= 1/sqrt((m+1) min(n+1, m^2-1)).
   3x3: 0.2645 > 0.2500 (miss). 3x4: 0.2245 > 0.2236 (miss). 3xn, n >= 5: holds by the known purity maximum.
5. Tightness: five anticommuting 4x4 matrices /2 give s_P = 1/4, ||P||_F = sqrt5, equality in 3. By hand the spectrum (3,1^15)/18 gives only
   R = 0.556 against this K, so APPT has far more room than purity.

## The hard step: general marginals
Idea 1 (shifted linear witness). With traceless A_k, B_k and real shifts c_k, violation means Tr rho W < 0 fo
[... 3178 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:28:34

````
command:
head -c 14000 notes_literature.md
````

### TOOL RESULT  2026-12-25T12:28:34

````
[setup line removed]
Closest earlier result: Lean pull request github.com/tomato414941/truth-mines/pull/489 (merged 2026-12-15): all APPT states, all m, n >= 2, satisfy the trace-norm CMC (Prop. IV.2, Eq. (42) of 0803.0757). For 3x3 the full target follows from the claimed proof that APPT equals absolutely separable (github.com/a22886/low-dim-ASEP-APPT, main.tex, 2026-12-22).

## Verdict in short

- Full CMC for all m, n >= 3: no public proof and no public counterexample found. PR 489 says in its text that this remains open.
- The slice P = Q = 1 of the dual form is public for all dimensions.
- The case 3x3 is public as a corollary, if the computer-assisted proof is right. It is three days old and I did not check it.
- Still worth the work: the full block-matrix CMC for all (m, n) other than (3,3), with general weights P, Q and general marginals.
- The planned route is no longer new as a method. PR 489 already uses a shifted linear witness plus an APPT purity bound.

## Main target

Abstract statement: let rho be a density matrix on C^m x C^n such that every unitary conjugate has a positive partial transpose. Then
for all finite families of Hermitian A_k, B_k: sum_k Var_rho(A_k x 1 + 1 x B_k) >= min_psi sum_k Var_psi(A_k) + min_phi sum_k Var_phi(B_k),
with minima over pure states. This is the local uncertainty form of the CMC.

Found:
1. PR 489. It proves ||C||_1^2 <= (1 - Tr rho_A^2)(1 - Tr rho_B^2) for every APPT state, m, n >= 2. In the plan's dual form this is P = Q = 1,
   since then s_P = 1 - Tr rho_A^2 (my one-line check). Its method: a witness family W(alpha) shifted by the traceless reduced states,
   the bound mn Tr W^2 <= 3 (Tr W)^2, and mn Tr rho^2 <= 3/2. This is Idea 1 of the brief in the case P = Q = 1, and it covers marginals that are
   not maximally mixed. The scope note says the full condition Gamma >= kappa_A (+) kappa_B is not proved and remains open for m, n >= 3.
   I read the PR text and README. I did not build the Lean files.
2. Two-qutrit repository. Abstract and introduction of main.tex: every APPT state on C^3 x C^3 is absolutely separable. Separable states pass the
   CMC, so 3x3 is a corollary. The statement is for 3x3 only. I read the abstract, introduction and list of lemmas, not the proof.
3. 1405.5853, conclusion (cache line 754): poses the question. Nothing on CMC is proved there.
4. No public proof that APPT equals absolutely separable for all m, n >= 3 was found. Such a proof would make the target a corollary.

Still new: general P, Q for all (m, n) except (3,3). An explicit violating APPT state would also be new, but not in 3x3 if item 2 is right.

[section on alternative targets removed]

[... 2611 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:35:20

````
command:
cat input/problem.json | head -c 3400; echo; cat out/log.md out/sources.md; ls dl dl/* scripts runs | head -60; cat [setup file]
````

### TOOL RESULT  2026-12-25T12:35:20

````
{
 "id": "PC-008555",
 "no": 8555,
 "title": "Covariance-matrix detection of entanglement in absolutely PPT states",
 "summary": "Can a test based on measurement correlations find entanglement in quantum states that pass another standard test after any global rotation?",
 "statement": "Let ρ be a density operator on a finite-dimensional bipartite Hilbert space A⊗B. It is absolutely PPT if (UρU†)^{T_B} is positive semidefinite for every unitary U on A⊗B, where T_B transposes the matrix indices of subsystem B. Form the real symmetric covariance matrix Γ of two complete orthonormal Hermitian operator bases acting locally on A and B. Its entries are the expectations of symmetrized products minus the products of the means. The Gittsovich–Gühne–Hyllus–Eisert criterion requires the existence of local matrices κ_A and κ_B, each a convex combination of covariance matrices of pure states on the corresponding subsystem, for which Γ − (κ_A ⊕ κ_B) is positive semidefinite. Do all absolutely PPT states satisfy this condition, or can the criterion detect entanglement in such a state? The unresolved dimensions have dim A and dim B both at least three.",
 "field": "quantum_information",
 "sub": "entanglement-theory",
 "also": [
  "mathematical_physics",
  "quantum_physics"
 ],
 "tags": [
  "entanglement witnesses",
  "absolute PPT",
  "covariance matrices",
  "separability from spectrum"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2014,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-12-05",
 "sources": [
  {
   "title": "Is absolute separability determined by the partial transpose?",
   "venue": "Quant. Inf. Comput. 15(7 & 8):0694-0720, 2015",
   "year": 2014,
   "url": "https://arxiv.org/abs/1405.5853",
   "role": "posed"
  },
  {
   "title": "Is absolute separability determined by the partial transpose?",
   "venue": "Quant. Inf. Comput. 15(7 & 8):0694-0720, 2015",
   "year": 2014,
   "url": "https://arxiv.org/abs/1405.5853",
   "role": "progress"
  },
  {
   "title": "On the separability of Bell-diagonal states with absolutely positive partial transposition",
   "venue": "arXiv preprint",
   "year": 2026,
   "url": "https://arxiv.org/abs/2610.12000",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "Do all absolutely PPT states satisfy this condition, or can the criterion detect entanglement in such a state?",
 "settled": [
  {
   "text": "Separable Bell-diagonal APPT states automatically pass the covariance-matrix criterion. The result constrains 3×3 Weyl–Heisenberg and 4×4 Pauli lattice families.",
   "url": "https://arxiv.org/abs/2610.12000",
   "locator": "Sec. I, summary of the two state families, and Sec. III.4"
  },
  {
   "text": "Establishes a linear sufficient spectral condition for absolute separability and therefore for the covariance test on that inner spectral polytope.",
   "url": "https://arxiv.org/abs/2611.01492",
   "locator": ""
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Search numerically over two-qutrit states with extremal absolutely PPT spectra for a violation of the covariance matrix criterion.",
 "importance_why": "It would settle whether a strong standard entanglement test can ever succeed on states that pass the transpose test after every global rotation."
}
# Log (UTC)

- 2026-12-24 22:52 Read the problem entry and the public issue search. No earlier solution.
- 2026-12-24 22:53 to 22:56 Opened the source papers. Derived the dual form of the criterion. The first optimiser failed its isotropic check at p = 0.3 (gave 0.75, exact value 1.2). Its results are discarded.
- 2026-12-24 22:58 Corrected optimiser passes the checks. Search over absolutely PPT states: best ratio 0.7272 (3x3) and 0.559 (3x4). A violation needs more than 1.
- 2026-12-24 23:00 Search on the larger purity ball: 0.806 (3x3), 0.849 (3x4), 0.961 (4x4). The polytope from only two head-tail inequalities is too weak for the proof chain when m >=
[... 3436 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:35:22

````
command:
grep -n "def " scripts/cmc2.py | head -40; wc -l scripts/*.py; which python3; python3 -I -c "import numpy,scipy,sys;print(sys.version,numpy.__version__,scipy.__version__)"; /TOOLS/python3 -I -c "import numpy,scipy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-25T12:35:22

````
Exit code 1
7:  def init(s,J=1500):
9:  def rand(s,k,J):
11:  def gam(s,k,p):
15:  def soft(s,k,P,be):
18:  def Rs(s,x,cv,be):
28:  def true(s,x,cv): return np.exp(-S.R(s,x,cv)[0])
29:  def opt(s,x,cv,bes=(100,600,3000),it=80):
39:  def start(s,cv,kind):
   30 scripts/ball.py
   10 scripts/chain.py
   69 scripts/cmc2.py
  103 scripts/cmc_search.py
   26 scripts/hmin.py
   11 scripts/lists.py
   33 scripts/oneside.py
   24 scripts/outer.py
   32 scripts/polyk.py
   10 scripts/show_prior.py
   21 scripts/uneven.py
  369 total
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2026-12-25T12:35:48

````
command:
mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes PC-8555 (working memory)
## Reduction (found 12:50 UTC)
W = sum_k (A_k+B_k+c_k)^2 - U_A - U_B, traceless a_k,b_k. S_a = U_A + D_a, D_a>=0 (min var sum U_A). sum_k <a_k>_psi^2 <= <D_a>_psi for all psi.
Normalise Tr D_a = Tr D_b = 1 (omega_A, omega_B density matrices), scale t: W = t w_A + w_B/t + 2K + shift. Then P<=1, Q<=1, TrP = 1+mU_A <= m+1, TrQ=1+nU_B<=n+1,
||K||_F^2 = Tr-type sum p_i q_i <= min(TrP,TrQ) <= m+1. W >= -(tU_A+U_B/t) as operator, U<=1. Tr W = tn+m/t >= 2 sqrt(mn).
Tr rho W is LINEAR in lambda (sorted), so only extreme points of an outer polytope (order + some G_k) matter.
G_m extremes: 1+(m/k)Pi_k (k<=M): OK by W>=-(..). Band 1+(2/(m-1))Pi_k: OK, ||W||_1 <= m Tr W since m+1<=(m-1)^2. Low 1-Pi_m: FAILS for n=m (Clifford), need other G_k.
General test: X=min(lam,g), sigma=sum(lam-g)_+, alpha=TrX w_A - sigma U_A, beta similarly; need alpha*beta >= min(TrP,TrQ)*sum (g-lam)_+^2. Shifts free (eps argument). concave in (lam,g).
Joint: (n-2f)U <= 1+(n-f-1) tau_f, tau_f = 1 - top f of omega. Also m*omega_min >= (m+2)U-(m+1).
E
cat > out/src/ext.py <<'E'
import numpy as np, itertools, sys
def side(X,m,n,U):   # min of sum omega_i X^(i) for omega on C^m, blocks of n lowest first
    blk=np.sort(X).reshape(m,n).sum(1)
    l=max(0.,((m+2)*U-m-1)/m)
    T=np.array([max(0.,(m-f)*l,((m-2*f)*U-1)/(m-f-1) if 2*f<m and m-f-1>0 else 0.) for f in range(m)])
    T[0]=1; T=np.minimum.accumulate(T)
    w=T-np.append(T[1:],0)      # omega_{f+1}=tau_f-tau_{f+1}
    return (w*blk).sum()
def worst(lam,m,n,Us=np.linspace(0,1,21)):
    lam=np.sort(lam); lv=np.unique(lam.round(12)); gs=np.unique(np.concatenate([lv]+[np.linspace(a,b,7) for a,b in zip(lv[:-1],lv[1:])]))
    A=[];B=[];V=[]
    for g in gs:
        X=np.minimum(lam,g); s=(lam-g).clip(0).sum()
        A.append([side(X,m,n,U)-s*U for U in Us]);B.append([side(X,n,m,U)-s*U for U in Us]);V.append(((g-lam).clip(0)**2).sum())
    A=np.array(A).clip(1e-12);B=np.array(B).clip(1e-12);V=np.array(V)
    R=np.minimum(1+m*Us[:,None],1+n*Us[None,:])
    q=R[None]*V[:,None,None]/(A[:,:,None]*B[:,None,:])
    qq=q.min(0); i=np.unravel_index(qq.argmax(),qq.shape)
    return qq.max(),Us[i[0]],Us[i[1]],gs[q[:,i[0],i[1]].argmin()]
def exts(m,n,ks):
    d=m*n
    def G(lam,k): lam=np.sort(lam); return lam[:k*(k+1)//2].sum()-lam[d-k*(k-1)//2:].sum()
    H=[np.concatenate([np.zeros(d-i),np.ones(i)]) for i in range(1,d+1)]  # top i ones; cone generators of the order cone (last = all ones)
    g=np.array([[G(h,k) for h in H] for k in ks]); out=[]
    # cone {x>=0, g x>=0}: extreme rays have support <= 1+#tight
    for i in range(d):
        if (g[:,i]>=0).all(): out.append(H[i])
    for r in range(1,len(ks)+1):
        for T in itertools.combinations(range(len(ks)),r):
            for S in itertools.combinations(range(d),r+1):
                M=g[np.ix_(T,S)]
                u,s,vt=np.linalg.svd(M)
                if s[-1]<1e-9: continue
                x=vt[-1]; x=x*np.sign(x[np.abs(x).argmax()])
                if x.min()<=1e-10: continue
                if (g[:,S]@x<-1e-9).any(): continue
                out.append(sum(a*H[j] for a,j in zip(x,S)))
    return out
def desc(lam):
    v,c=np.unique((lam/lam.min() if lam.min()>1e-9 else lam/lam.max()).round(4),return_counts=True); return ' '.join(f'{a:g}^{b}' for a,b in zip(v,c))
if __name__=='__main__':
    m,n=int(sys.argv[1]),int(sys.argv[2]); ks=[int(x) for x in sys.argv[3].split(',')]
    E=exts(m,n,ks); r=sorted(((worst(l,m,n),desc(l)) for l in E),key=lambda z:-z[0][0])
    print(m,n,ks,'n_ext',len(E),'bad',sum(z[0][0]>1+1e-9 for z in r))
    for z in r[:int(sys.argv[4])]: print('  %.4f U=%.2f,%.2f g=%.3f'%z[0],z[1])
E
export OMP_NUM_THREADS=1; for a in "3 3 2,3" "3 4 2,3" "3 5 2,3" "3 7 2,3" "4 4 2,4" "4 4 2,3,4" "4 5 2,4" "4 7 2,4" "5 5 2,5" "6 6 2,6" ; do timeout 300 python3 -I out/src/ext.py $a 5 & done; wait
````

### TOOL RESULT  2026-12-25T12:35:51

````
3 3 [2, 3] n_ext 33 bad 6
  3.9219 U=1.00,1.00 g=0.577 1^7 2^1 3^1
  2.4862 U=0.85,0.85 g=0.577 1^5 2^3 3^1
  2.2424 U=1.00,1.00 g=0.577 1^4 2^3 3^2
  2.1583 U=0.95,0.95 g=0.577 1^4 2^1 3^4
  1.6667 U=1.00,1.00 g=1.732 1^3 2^3 3^3
[1]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
3 4 [2, 3] n_ext 63 bad 10
  2.1583 U=0.95,0.75 g=0.577 1^4 2^1 3^7
  2.1250 U=0.80,0.80 g=1.155 1^5 2^6 3^1
  2.0742 U=0.90,0.70 g=0.577 1^4 2^6 3^2
  2.0000 U=1.00,0.80 g=1.414 1^8 2^4
  1.9833 U=0.80,0.80 g=1.414 1^7 2^5
[2]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
3 5 [2, 3] n_ext 93 bad 15
  2.0000 U=1.00,0.85 g=1.414 1^10 2^5
  1.9901 U=0.85,0.55 g=0.577 1^4 2^1 3^10
  1.9364 U=0.85,0.85 g=1.414 1^9 2^6
  1.8133 U=0.80,0.85 g=1.414 1^8 2^7
  1.6818 U=1.00,0.60 g=0.577 1^3 2^7 3^5
[3]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
4 4 [2, 4] n_ext 103 bad 11
  4.6222 U=1.00,1.00 g=1.155 1^13 2^2 3^1
  3.1550 U=0.90,0.90 g=1.155 1^5 2^8 3^3
  3.0833 U=0.85,0.85 g=0.577 1^5 2^2 3^9
  2.5772 U=0.90,0.90 g=0.577 1^4 2^8 3^4
  2.4652 U=0.85,0.85 g=0.577 1^4 2^4 3^8
3 7 [2, 3] n_ext 153 bad 20
  2.0000 U=1.00,0.85 g=1.414 1^14 2^7
  1.9429 U=0.80,0.85 g=1.414 1^12 2^9
  1.9240 U=0.90,0.85 g=1.414 1^13 2^8
  1.7810 U=0.80,0.85 g=1.414 1^11 2^10
  1.6190 U=0.80,0.85 g=1.414 1^10 2^11
[4]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
[5]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
4 5 [2, 4] n_ext 159 bad 10
  2.5685 U=0.70,0.55 g=1.732 1^5 2^2 3^13
  2.1053 U=0.75,0.60 g=1.732 1^4 2^4 3^12
  1.7829 U=0.90,0.85 g=1.155 1^5 2^12 3^3
  1.7250 U=0.90,0.85 g=1.155 1^4 2^12 3^4
  1.5849 U=0.85,0.85 g=1.155 1^7 2^12 3^1
4 4 [2, 3, 4] n_ext 217 bad 38
  2.3979 U=1.00,1.00 g=0.707 1^12 2^4
  2.3979 U=1.00,1.00 g=0.707 1^12 2^4
  2.2030 U=0.85,0.85 g=1.508 1^4 1.6^7 2.4^5
  2.1303 U=0.70,0.70 g=0.577 1^4 2^1 3^11
  2.1000 U=0.80,0.80 g=1.414 1^8 2^8
[6]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
[7]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
4 7 [2, 4] n_ext 271 bad 5
  1.6667 U=0.50,0.30 g=1.732 1^5 2^2 3^21
  1.3636 U=0.50,0.30 g=1.732 1^4 2^4 3^20
  1.0692 U=1.00,0.85 g=1.387 1^17 1.6667^11
  1.0484 U=0.90,0.85 g=1.387 1^16 1.6667^12
  1.0162 U=0.85,0.85 g=1.387 1^15 1.6667^13
[8]   Done                    timeout 300 python3 -I out/src/ext.py $a 5
5 5 [2, 5] n_ext 281 bad 42
  10.1852 U=1.00,1.00 g=1.229 1^22 2.6667^3
  10.1838 U=1.00,1.00 g=0.577 1^22 2^1 3^2
  5.4687 U=1.00,1.00 g=1.058 1^21 2^3 3^1
  3.3317 U=1.00,1.00 g=0.707 1^20 2^5
  3.0234 U=0.45,0.45 g=1.732 1^7 2^1 3^17
[9]-  Done                    timeout 300 python3 -I out/src/ext.py $a 5
6 6 [2, 6] n_ext 529 bad 39
  10.2857 U=1.00,1.00 g=0.770 1^32 2^2 3^2
  6.3771 U=1.00,1.00 g=0.866 1^31 2^4 3^1
  4.2857 U=1.00,1.00 g=0.624 1^30 1.5^4 3^2
  4.2800 U=1.00,1.00 g=0.707 1^30 2^6
  2.4281 U=0.40,0.40 g=1.732 1^8 2^2 3^26
[10]+  Done                    timeout 300 python3 -I out/src/ext.py $a 5
````

### TOOL CALL Bash  2026-12-25T12:36:21

````
command:
python3 - <<'E'
s=open('out/src/ext.py').read()
s=s.replace("V.append(((g-lam).clip(0)**2).sum())","V.append(((X-X.mean())**2).sum())")
s=s.replace("    q=R[None]","    if m==3: R=np.minimum(R,(H3*(H3 if n==3 else min(n+1,8)))**.5)\n    q=R[None]").replace("def side","H3=2.2\ndef side")
open('out/src/ext.py','w').write(s)
E
for a in "3 3 2,3" "3 4 2,3" "3 5 2,3" "3 7 2,3" "4 4 2,4" "4 4 2,3,4" "4 5 2,4" "4 5 2,3,4" "4 7 2,4" "5 5 2,5" "5 5 2,3,5" "6 6 2,6" ; do timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1 & done; wait; cat runs/e*_*.log
````

### TOOL RESULT  2026-12-25T12:36:27

````
[1]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[2]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[3]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[4]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[5]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[6]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[7]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[8]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[9]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[10]   Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[12]+  Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
[11]+  Done                    timeout 600 python3 -I out/src/ext.py $a 5 > runs/e"${a// /_}".log 2>&1
3 3 [2, 3] n_ext 33 bad 0
  0.6852 U=0.45,0.45 g=0.577 1^4 2^3 3^2
  0.6852 U=0.40,0.40 g=0.577 1^4 2^1 3^4
  0.6848 U=0.60,0.60 g=0.577 1^5 2^3 3^1
  0.6167 U=0.40,0.40 g=0.577 1^3 2^3 3^3
  0.4793 U=1.00,1.00 g=0.577 1^7 2^1 3^1
3 4 [2, 3] n_ext 63 bad 7
  1.2395 U=0.80,0.60 g=0.577 1^4 2^6 3^2
  1.2395 U=0.80,0.60 g=0.577 1^4 2^1 3^7
  1.1680 U=0.80,0.60 g=1.347 1^5 2^6 3^1
  1.0459 U=0.80,0.60 g=0.577 1^3 2^6 3^3
  1.0459 U=0.80,0.60 g=0.577 1^3 2^5 3^4
3 5 [2, 3] n_ext 93 bad 6
  1.4594 U=0.85,0.55 g=0.577 1^4 2^1 3^10
  1.1636 U=0.85,0.50 g=1.732 1^3 2^3 3^9
  1.1436 U=0.80,0.50 g=0.577 1^3 2^6 3^6
  1.1436 U=0.80,0.50 g=0.577 1^3 2^5 3^7
  1.1436 U=0.80,0.50 g=0.577 1^3 2^4 3^8
3 7 [2, 3] n_ext 153 bad 2
  1.0678 U=0.80,0.35 g=1.732 1^4 2^1 3^16
  1.0032 U=0.80,0.35 g=1.732 1^3 2^5 3^13
  0.9996 U=0.80,0.35 g=1.732 1^3 2^4 3^14
  0.9983 U=0.80,0.35 g=1.732 1^3 2^6 3^12
  0.9812 U=0.80,0.35 g=1.732 1^3 2^7 3^11
4 4 [2, 3, 4] n_ext 217 bad 12
  1.5556 U=0.70,0.70 g=1.732 1^4 2^1 3^11
  1.1438 U=0.65,0.65 g=1.732 1^3 2^5 3^8
  1.1368 U=0.60,0.60 g=1.732 1^3 2^4 3^9
  1.1169 U=0.60,0.60 g=1.732 1^3 2^3 3^10
  1.0908 U=0.65,0.65 g=1.732 1^3 2^6 3^7
4 4 [2, 4] n_ext 103 bad 7
  2.0192 U=0.80,0.80 g=1.732 1^5 2^2 3^9
  1.7086 U=0.80,0.80 g=1.732 1^4 2^4 3^8
  1.4249 U=0.55,0.55 g=1.540 1^5 2^8 3^3
  1.4050 U=0.60,0.60 g=1.732 1^4 2^8 3^4
  1.2728 U=0.80,0.80 g=1.443 1^7 2^8 3^1
4 5 [2, 3, 4] n_ext 497 bad 1
  1.3454 U=0.50,0.40 g=0.577 1^4 2^1 3^15
  0.9733 U=0.75,0.60 g=1.697 1^2 4^4 4.5^4 6^10
  0.9425 U=0.75,0.60 g=1.697 1^2 4^4 4.5^5 6^9
  0.9310 U=0.75,0.60 g=1.732 1^3 2^6 3^11
  0.9310 U=0.75,0.60 g=1.732 1^3 2^6 3^11
4 5 [2, 4] n_ext 159 bad 3
  1.7903 U=0.65,0.50 g=1.732 1^5 2^2 3^13
  1.4343 U=0.55,0.45 g=0.577 1^4 2^4 3^12
  1.0188 U=0.75,0.60 g=1.540 1^5 2^12 3^3
  0.9828 U=0.80,0.65 g=1.443 1^7 2^12 3^1
  0.9310 U=0.75,0.60 g=1.732 1^3 2^6 3^11
4 7 [2, 4] n_ext 271 bad 2
  1.2771 U=0.50,0.30 g=1.732 1^5 2^2 3^21
  1.0130 U=0.50,0.30 g=1.732 1^4 2^4 3^20
  0.6751 U=0.60,0.35 g=1.732 1^3 2^6 3^19
  0.6497 U=0.60,0.35 g=1.251 1^7 2^20 3^1
  0.6312 U=0.60,0.35 g=1.414 1^8 2^20
5 5 [2, 3, 5] n_ext 784 bad 5
  1.2600 U=0.85,0.85 g=1.414 1^10 2^15
  1.2600 U=0.85,0.85 g=1.414 1^10 2^15
  1.0443 U=0.85,0.85 g=1.633 1^9 1.5^2 2^14
  1.0151 U=0.85,0.85 g=1.715 1^2 2^9 3.3333^14
  1.0005 U=0.35,0.35 g=1.732 1^4 2^1 3^20
5 5 [2, 5] n_ext 281 bad 22
  2.1094 U=0.40,0.40 g=1.732 1^7 2^1 3^17
  1.9576 U=0.40,0.40 g=0.473 1^7 2.8571^9 3^9
  1.9576 U=0.40,0.40 g=0.473 1^7 2.8571^7 3^11
  1.8984 U=0.40,0.40 g=1.732 1^6 2^3 3^16
  1.7585 U=0.75,0.75 g=1.372 1^8 2.6667^17
6 6 [2, 6] n_ext 529 bad 11
  1.7853 U=0.40,0.40 g=1.732 1^8 2^2 3^26
  1.6425 U=0.40,0.40 g=1.732 1^7 2^4 3^25
  1.4997 U=0.40,0.40 g=1.732 1^6 2^6 3^24
  1.4049
[... 87 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:38:48

````
command:
cat >> notes.md <<'E'
## 13:10 refinements
- Each extreme state may use its own split (linear in lambda for fixed W), so center: V=min_c sum (X-c)^2. out/src/ext.py tests extremes. 3x3 passes with {G2,G3} IF qutrit lemma ||P||_F^2<=2.2 (true max approx 2.108). Failing ones: 3^many 2 1^4 (excluded by exact APPT, v=(2,2,1)).
- Large n / all m scheme (nu=1 scale, mu=lam_M, nu=lam_{d+1-M'}, delta=mu-nu, s=(m-1)delta/2 in [0,1]): G_m gives sigma+e_- <= m(1-s). g=mu: beta>=ms, alpha>=n-m+ms, band part OK for all n>=m since (m+1)<=(m-1)^2.
  only low spikes (nu-lam)(mu-lam) cost extra. p_i=lam_i-mu, r_i=nu-lam_low_i, z=p+r: cum z(k(k-1)/2) <= k - k(k-1)/2 delta. V<= d delta^2/4+delta(sum p+sum r)+sum p^2+sum r^2.
- Plan: analytic n>=C(m+1) all m, analytic m>=24 all n, finite check for rest.
E
cat > out/src/scalar.py <<'E'
import numpy as np
def maj(m):  # increments of concave majorant of budget K(i): cum z(j_k)<=k, star-shaped extension
    M=m*(m-1)//2; Y=np.zeros(M+1)
    for i in range(1,M+1):
        c=[k for k in range(2,m+1)]
        Y[i]=min([k if i<=k*(k-1)//2 else i*2/(k-1) for k in c])
    # concave majorant
    hull=[0]
    for i in range(1,M+1):
        while len(hull)>1 and (Y[hull[-1]]-Y[hull[-2]])*(i-hull[-1])<=(Y[i]-Y[hull[-1]])*(hull[-1]-hull[-2]): hull.pop()
        hull.append(i)
    return np.diff(np.interp(np.arange(M+1),hull,Y[hull]))
def lowdef(m,q):  # max of sum of q lowest deficits r (nu=1): cum r(j_{k+1})<=k ; B(q)>= ...
    best=q
    for k in range(2,m+1):
        j=k*(k+1)//2
        best=min(best, k if q<=j else q*k/j)   # r decreasing => C(q)<=q/j C(j)
    return best
def test(m,n,ns=201):
    y=maj(m); d=m*n; M=m*(m-1)//2; em=lowdef(m,m); en=lowdef(m,n); w=0
    for s in np.linspace(0,1,ns):
        de=2*s/(m-1); S=((y-de).clip(0)**2).sum(); tot=m*(1-s)
        V=d*de**2/4+de*tot+S
        b=m-min(em,tot); a=n-min(en,tot)
        w=max(w,(m+1)*V/(a*b)) if b>0 else 1e9
    return w
if __name__=='__main__':
    for m in range(3,41):
        r=[(n,test(m,n)) for n in list(range(m,8*m+30))]
        ok=[n for n,w in r if w>1]
        print(m,'S0=%.2f em=%.2f'%((maj(m)**2).sum(),lowdef(m,m)),'fails up to n=',max(ok) if ok else None,'w(m,m)=%.3f'%r[0][1],'w(m,2m)=%.3f'%r[m][1],'last %.3f'%r[-1][1])
E
python3 -I out/src/scalar.py
````

### TOOL RESULT  2026-12-25T12:39:04

````
3 S0=5.00 em=2.00 fails up to n= 53 w(m,m)=20.000 w(m,2m)=6.667 last 1.025
4 S0=5.50 em=2.67 fails up to n= 24 w(m,m)=15.469 w(m,2m)=5.156 last 0.594
5 S0=5.75 em=3.00 fails up to n= 22 w(m,m)=8.625 w(m,2m)=2.875 last 0.418
6 S0=6.00 em=3.00 fails up to n= 19 w(m,m)=4.667 w(m,2m)=1.944 last 0.325
7 S0=6.17 em=3.50 fails up to n= 20 w(m,m)=4.027 w(m,2m)=1.566 last 0.266
8 S0=6.33 em=4.00 fails up to n= 20 w(m,m)=3.562 w(m,2m)=1.336 last 0.227
9 S0=6.46 em=4.00 fails up to n= 18 w(m,m)=2.583 w(m,2m)=1.076 last 0.198
10 S0=6.58 em=4.00 fails up to n= 18 w(m,m)=2.012 w(m,2m)=0.862 last 0.175
11 S0=6.68 em=4.40 fails up to n= 18 w(m,m)=1.841 w(m,2m)=0.773 last 0.160
12 S0=6.78 em=4.80 fails up to n= 18 w(m,m)=1.701 w(m,2m)=0.714 last 0.148
13 S0=6.87 em=5.00 fails up to n= 18 w(m,m)=1.502 w(m,2m)=0.632 last 0.137
14 S0=6.95 em=5.00 fails up to n= 17 w(m,m)=1.287 w(m,2m)=0.552 last 0.126
15 S0=7.02 em=5.00 fails up to n= 16 w(m,m)=1.123 w(m,2m)=0.499 last 0.117
16 S0=7.09 em=5.33 fails up to n= 16 w(m,m)=1.060 w(m,2m)=0.471 last 0.111
17 S0=7.16 em=5.67 fails up to n= 17 w(m,m)=1.003 w(m,2m)=0.437 last 0.105
18 S0=7.22 em=6.00 fails up to n= None w(m,m)=0.952 w(m,2m)=0.408 last 0.100
19 S0=7.27 em=6.00 fails up to n= None w(m,m)=0.861 w(m,2m)=0.379 last 0.094
20 S0=7.33 em=6.00 fails up to n= None w(m,m)=0.785 w(m,2m)=0.353 last 0.089
21 S0=7.38 em=6.00 fails up to n= None w(m,m)=0.721 w(m,2m)=0.328 last 0.085
22 S0=7.43 em=6.29 fails up to n= None w(m,m)=0.692 w(m,2m)=0.311 last 0.082
23 S0=7.47 em=6.57 fails up to n= None w(m,m)=0.665 w(m,2m)=0.297 last 0.078
24 S0=7.52 em=6.86 fails up to n= None w(m,m)=0.640 w(m,2m)=0.286 last 0.075
25 S0=7.56 em=7.00 fails up to n= None w(m,m)=0.607 w(m,2m)=0.273 last 0.073
26 S0=7.60 em=7.00 fails up to n= None w(m,m)=0.569 w(m,2m)=0.257 last 0.070
27 S0=7.64 em=7.00 fails up to n= None w(m,m)=0.535 w(m,2m)=0.243 last 0.067
28 S0=7.68 em=7.00 fails up to n= None w(m,m)=0.505 w(m,2m)=0.231 last 0.065
29 S0=7.72 em=7.25 fails up to n= None w(m,m)=0.489 w(m,2m)=0.224 last 0.063
30 S0=7.75 em=7.50 fails up to n= None w(m,m)=0.475 w(m,2m)=0.218 last 0.061
31 S0=7.78 em=7.75 fails up to n= None w(m,m)=0.461 w(m,2m)=0.210 last 0.059
32 S0=7.82 em=8.00 fails up to n= None w(m,m)=0.448 w(m,2m)=0.203 last 0.057
33 S0=7.85 em=8.00 fails up to n= None w(m,m)=0.427 w(m,2m)=0.194 last 0.055
34 S0=7.88 em=8.00 fails up to n= None w(m,m)=0.408 w(m,2m)=0.187 last 0.054
35 S0=7.91 em=8.00 fails up to n= None w(m,m)=0.391 w(m,2m)=0.181 last 0.052
36 S0=7.94 em=8.00 fails up to n= None w(m,m)=0.375 w(m,2m)=0.175 last 0.051
37 S0=7.97 em=8.22 fails up to n= None w(m,m)=0.366 w(m,2m)=0.170 last 0.050
38 S0=8.00 em=8.44 fails up to n= None w(m,m)=0.357 w(m,2m)=0.165 last 0.048
39 S0=8.02 em=8.67 fails up to n= None w(m,m)=0.349 w(m,2m)=0.160 last 0.047
40 S0=8.05 em=8.89 fails up to n= None w(m,m)=0.341 w(m,2m)=0.157 last 0.046
````

### TOOL CALL Bash  2026-12-25T12:39:50

````
command:
cat >> notes.md <<'E'
- 13:25 out/src/scalar.py: closed-form (no spikes, R=m+1) works numerically except m=3 n<=53, 4:24,5:22,6:19,7:20,8:20,9-13:18,14:17,15:16,16:16,17:17. Remaining pairs -> extreme rays of polytope (out/src/ext.cpp), general v-constraints: g_{v,i}= sum of i smallest of mu(v).
E
cat > out/src/ext.cpp <<'E'
// usage: ext m n umode v1 v2 ... (each v a comma list of nonneg ints). doubles, exploratory
#include <bits/stdc++.h>
using namespace std; typedef double D; int m,n,d,um; vector<vector<D>> G; 
struct Lev{int c;D v;}; // counts, increasing value
D worstv=0; string worsts; long cnt=0,bad=0; map<string,D> top_;
static D low(const vector<Lev>&L,int a,int b,D g){ // sum of min(lam,g) over positions [a,b) from bottom
  D s=0;int p=0; for(auto&l:L){int x=max(a,p),y=min(b,p+l.c); if(y>x)s+=(y-x)*min(l.v,g); p+=l.c;} return s;}
static D side(const vector<D>&blk,int M,D U){ D l=max(0.0,((M+2)*U-M-1)/M),prev=1,s=0; for(int f=0;f<M;f++){ D T=0; int f1=f+1; if(f1<M){T=max(0.0,(M-f1)*l); if(2*f1<M)T=max(T,((M-2*f1)*U-1)/(M-f1-1)); T=min(T,prev);} s+=(prev-T)*blk[f]; prev=T;} return s;}
void eval(vector<Lev>&L){ cnt++; vector<D> gs; for(auto&l:L)gs.push_back(l.v); int q=gs.size(); for(int i=0;i+1<q;i++)for(int j=1;j<8;j++)gs.push_back(gs[i]+(gs[i+1]-gs[i])*j/8);
  D res=0; int NU=um?11:1; vector<vector<D>> A(gs.size(),vector<D>(NU)),B=A; vector<D>V(gs.size());
  for(size_t e=0;e<gs.size();e++){ D g=gs[e],s=0,x1=0,x2=0; for(auto&l:L){D x=min(l.v,g); s+=l.c*(l.v-x);x1+=l.c*x;x2+=l.c*x*x;} V[e]=x2-x1*x1/d;
    if(!um){A[e][0]=low(L,0,n,g)-s;B[e][0]=low(L,0,m,g)-s;} else { vector<D>a(m),b(n); for(int i=0;i<m;i++)a[i]=low(L,i*n,i*n+n,g); for(int i=0;i<n;i++)b[i]=low(L,i*m,i*m+m,g); for(int u=0;u<NU;u++){D U=u/10.0;A[e][u]=side(a,m,U)-s*U;B[e][u]=side(b,n,U)-s*U;}}}
  for(int u=0;u<NU;u++)for(int w=0;w<NU;w++){ D R=um?min(1+m*u/10.0,1+n*w/10.0):m+1; if(m==3)R=min(R,sqrt(2.2*(n==3?2.2:min(n+1,8)))); D b=1e9; for(size_t e=0;e<gs.size();e++) if(A[e][u]>0&&B[e][w]>0) b=min(b,R*V[e]/(A[e][u]*B[e][w])); else if(A[e][u]>=-1e-12&&B[e][w]>=-1e-12&&V[e]<1e-12)b=min(b,1.0); res=max(res,b);}
  if(res>1+1e-9)bad++; if(res>worstv*0.97){string t; char bf[60]; D lo=L[0].v>1e-9?L[0].v:1; for(auto&l:L){sprintf(bf,"%.4g^%d ",l.v/lo,l.c);t+=bf;} top_[t]=res; if(res>worstv)worstv=res;} }
void ray(vector<int> S,vector<D> x){ // positive combination of top-i indicators; check all constraints
  for(auto&g:G){D s=0;for(size_t a=0;a<S.size();a++)s+=g[S[a]]*x[a]; if(s<-1e-9)return;}
  vector<Lev>L; D v=0; int prev=d; vector<int>o(S.size()); iota(o.begin(),o.end(),0); sort(o.begin(),o.end(),[&](int a,int b){return S[a]>S[b];});
  for(int a:o){ if(S[a]<prev)L.push_back({prev-S[a],v}); v+=x[a]; prev=S[a]; } L.push_back({prev,v}); eval(L);}
int main(int c,char**a){ m=atoi(a[1]);n=atoi(a[2]);um=atoi(a[3]);d=m*n; string names;
  for(int q=4;q<c;q++){ stringstream ss(a[q]); string t; vector<D>v; while(getline(ss,t,','))v.push_back(atof(t.c_str())); vector<D>mu; for(size_t i=0;i<v.size();i++){mu.push_back(v[i]*v[i]);for(size_t j=0;j<i;j++){mu.push_back(v[i]*v[j]);mu.push_back(-v[i]*v[j]);}} while((int)mu.size()<d)mu.push_back(0); sort(mu.begin(),mu.end()); vector<D>g(d+1);for(int i=0;i<d;i++)g[i+1]=g[i]+mu[i]; G.push_back(g);} 
  int K=G.size(); for(int i=1;i<=d;i++)ray({i},{1});
  for(int k=0;k<K;k++)for(int i=1;i<=d;i++)for(int j=i+1;j<=d;j++){D p=G[k][i],q=G[k][j]; if(p*q<-1e-12)ray({i,j},{fabs(q),fabs(p)});}
  for(int k=0;k<K;k++)for(int l=k+1;l<K;l++)for(int i=1;i<=d;i++)for(int j=i+1;j<=d;j++)for(int h=j+1;h<=d;h++){D*p=&G[k][0],*q=&G[l][0]; D x=p[j]*q[h]-p[h]*q[j],y=p[h]*q[i]-p[i]*q[h],z=p[i]*q[j]-p[j]*q[i]; if(x<0)x=-x,y=-y,z=-z; if(x>1e-12&&y>1e-12&&z>1e-12)ray({i,j,h},{x,y,z});}
  if(getenv("K3"))for(int k=0;k<K;k++)for(int l=k+1;l<K;l++)for(int r=l+1;r<K;r++)for(int i=1;i<=d;i++)for(int j=i+1;j<=d;j++)for(int h=j+1;h<=d;h++)for(int e=h+1;e<=d;e++){ int S[4]={i,j,h,e}; D x[4]; D*R[3]={&G[k][0],&G[l][0],&G[r][0]}; bool ok=true; for(int z=0;z<4&&ok;z++){int t[3],u=0;for(int y=0;y<4;y++)if(y!=z)t[u++]=S[y]; D dt=R[0][t[0]]*(R[1][t[1]]*R[2][t[2]]-R[1][t[2]]*R[2][t[1]])-R[0][t[1]]*(R[1][t[0]]*R[2][t[2]]-R[1][t[2]]*R[2][t[0]])+R[0][t[2]]*(R[1][t[0]]*R[2][t[1]]-R[1][t[1]]*R[2][t[0]]); x[z]=(z%2?-dt:dt); if(fabs(x[z])<1e-12||x[z]*x[0]<=0)ok=false;} if(!ok)continue; ray({i,j,h,e},{fabs(x[0]),fabs(x[1]),fabs(x[2]),fabs(x[3])});}
  printf("%d %d um=%d nK=%d rays=%ld bad=%ld worst=%.4f",m,n,um,K,cnt,bad,worstv); int s=0; vector<pair<D,string>>v; for(auto&p:top_)v.push_back({p.second,p.first}); sort(v.rbegin(),v.rend()); for(auto&p:v)if(s++<3)printf(" | %.3f %s",p.first,p.second.c_str()); puts("");}
E
g++ -O2 -march=native -o runs/ext out/src/ext.cpp 2>&1 | grep -i error
one(){ python3 -c "print(','.join(['1']*$1))"; }
( for n in 3 4 5 7 10 20; do for vs in "$(one 2) $(one 3) 2,2,1" "$(one 3) 2,2,1 2,1,1"; do echo "3 $n 1 $vs"; done; done
for n in 4 5 6 10; do for vs in "$(one 3) $(one 4)" "2,2,1,1 $(one 4)" "2,2,1,1 $(one 4) 2,2,2,1" "$(one 3) $(one 4) 2,2,1,1"; do echo "4 $n 1 $vs"; done; done
for n in 8 12; do for k in 3 4 5 6; do echo "8 $n 0 $(one $k) $(one 8)";done;done
for n in 12 17; do for k in 4 5 6 7 8; do echo "12 $n 0 $(one $k) $(one 12)";done;done ) > runs/jobs1; time timeout 100 xargs -P 28 -L1 -a runs/jobs1 timeout 80 runs/ext > runs/ext1.log; sort -n runs/ext1.log | cut -c1-230
````

### TOOL RESULT  2026-12-25T12:39:53

````
real	0m0.173s
user	0m0.770s
sys	0m0.185s
3 10 um=1 nK=3 rays=242 bad=0 worst=0.8500 | 0.850 1^15 2^15  | 0.846 1^16 2^14  | 0.846 1^14 2^16 
3 10 um=1 nK=3 rays=338 bad=0 worst=0.8500 | 0.850 1^15 2^15  | 0.846 1^16 2^14  | 0.846 1^14 2^16 
3 20 um=1 nK=3 rays=542 bad=0 worst=0.8500 | 0.850 1^30 2^30  | 0.849 1^31 2^29  | 0.849 1^29 2^31 
3 20 um=1 nK=3 rays=758 bad=0 worst=0.8500 | 0.850 1^30 2^30  | 0.849 1^31 2^29  | 0.849 1^29 2^31 
3 3 um=1 nK=3 rays=32 bad=13 worst=4.4000 | 4.400 1^3 4^6  | 3.422 0^2 1^7 
3 3 um=1 nK=3 rays=44 bad=27 worst=3.4222 | 3.422 0^2 1^7 
3 4 um=1 nK=3 rays=62 bad=23 worst=2.8929 | 2.893 1^3 4^9  | 2.500 0^2 1^10 
3 4 um=1 nK=3 rays=86 bad=53 worst=2.5000 | 2.500 0^2 1^10  | 2.458 0^1 1^3 2^8  | 2.458 0^1 5^3 10^8 
3 5 um=1 nK=3 rays=128 bad=45 worst=1.5294 | 1.529 0^2 1^13 
3 5 um=1 nK=3 rays=92 bad=11 worst=1.6364 | 1.636 1^3 4^12  | 1.529 0^2 1^13 
3 7 um=1 nK=3 rays=152 bad=0 worst=0.9744 | 0.974 1^3 4^18  | 0.935 0^2 1^19 
3 7 um=1 nK=3 rays=212 bad=0 worst=0.9496 | 0.950 0^1 1^1 4^5 5^14  | 0.947 0^1 8^8 13^12  | 0.941 0^1 8^9 13^11 
4 10 um=1 nK=2 rays=412 bad=0 worst=0.5684 | 0.568 1^4 3.5^36  | 0.559 0^2 4^2 6^36  | 0.557 0^1 4^3 10^36 
4 10 um=1 nK=2 rays=629 bad=0 worst=0.9708 | 0.971 0^3 1^37 
4 10 um=1 nK=3 rays=574 bad=0 worst=0.5684 | 0.568 1^4 3.5^36  | 0.559 0^2 4^2 6^36  | 0.557 0^1 4^3 10^36 
4 10 um=1 nK=3 rays=589 bad=0 worst=0.5684 | 0.568 1^4 3.5^36  | 0.559 0^2 4^2 6^36  | 0.557 0^1 4^3 10^36 
4 4 um=1 nK=2 rays=101 bad=61 worst=7.3125 | 7.312 0^3 1^13 
4 4 um=1 nK=2 rays=76 bad=25 worst=3.5156 | 3.516 1^4 3.5^12  | 3.312 0^1 4^3 10^12  | 3.000 0^2 4^2 6^12 
4 4 um=1 nK=3 rays=118 bad=29 worst=3.5156 | 3.516 1^4 3.5^12  | 3.312 0^1 4^3 10^12  | 3.000 0^2 4^2 6^12 
4 4 um=1 nK=3 rays=133 bad=43 worst=3.5156 | 3.516 1^4 3.5^12  | 3.312 0^1 4^3 10^12  | 3.000 0^2 4^2 6^12 
4 5 um=1 nK=2 rays=132 bad=17 worst=1.7143 | 1.714 1^4 3.5^16  | 1.660 0^1 4^3 10^16  | 1.588 0^2 4^2 6^16 
4 5 um=1 nK=2 rays=189 bad=45 worst=3.1875 | 3.188 0^3 1^17 
4 5 um=1 nK=3 rays=194 bad=18 worst=1.7143 | 1.714 1^4 3.5^16  | 1.660 0^1 4^3 10^16  | 1.588 0^2 4^2 6^16 
4 5 um=1 nK=3 rays=209 bad=25 worst=1.7143 | 1.714 1^4 3.5^16  | 1.660 0^1 4^3 10^16  | 1.588 0^2 4^2 6^16 
4 6 um=1 nK=2 rays=188 bad=4 worst=1.1785 | 1.178 1^4 3.5^20  | 1.145 0^1 4^3 10^20  | 1.103 0^2 4^2 6^20 
4 6 um=1 nK=2 rays=277 bad=23 worst=2.1304 | 2.130 0^3 1^21 
4 6 um=1 nK=3 rays=270 bad=4 worst=1.1785 | 1.178 1^4 3.5^20  | 1.145 0^1 4^3 10^20  | 1.103 0^2 4^2 6^20 
4 6 um=1 nK=3 rays=285 bad=4 worst=1.1785 | 1.178 1^4 3.5^20  | 1.145 0^1 4^3 10^20  | 1.103 0^2 4^2 6^20 
8 12 um=0 nK=2 rays=5522 bad=171 worst=1.2500 | 1.250 1^16 2^80  | 1.002 0^1 3^17 5^78  | 0.756 0^2 3^24 4^70 
8 12 um=0 nK=2 rays=6085 bad=1 worst=1.0781 | 1.078 0^4 1^92 
8 12 um=0 nK=2 rays=8486 bad=111 worst=2.0312 | 2.031 0^5 1^91 
8 12 um=0 nK=2 rays=8685 bad=477 worst=4.2188 | 4.219 0^6 1^90 
8 8 um=0 nK=2 rays=2413 bad=620 worst=12.2344 | 12.234 0^6 1^58 
8 8 um=0 nK=2 rays=2674 bad=791 worst=1.6875 | 1.688 1^16 2^48  | 1.413 0^1 3^17 5^46  | 1.380 0^1 3^16 5^47 
8 8 um=0 nK=2 rays=2757 bad=380 worst=2.1094 | 2.109 0^4 1^60 
8 8 um=0 nK=2 rays=2886 bad=584 worst=4.6094 | 4.609 0^5 1^59 
12 12 um=0 nK=2 rays=16713 bad=0 worst=0.9529 | 0.953 1^30 1.667^114  | 0.933 1^29 1.333^2 1.667^113  | 0.929 1^29 1.667^115 
12 12 um=0 nK=2 rays=19100 bad=14 worst=1.2805 | 1.280 0^5 1^139 
12 12 um=0 nK=2 rays=19115 bad=3071 worst=6.1389 | 6.139 0^8 1^136 
12 12 um=0 nK=2 rays=20471 bad=1270 worst=2.0764 | 2.076 0^6 1^138 
12 12 um=0 nK=2 rays=20618 bad=2599 worst=3.4631 | 3.463 0^7 1^137 
12 17 um=0 nK=2 rays=33513 bad=0 worst=0.7247 | 0.725 1^30 1.667^174  | 0.711 1^29 1.333^2 1.667^173  | 0.706 1^29 1.444^3 1.667^172 
12 17 um=0 nK=2 rays=36800 bad=0 worst=0.7548 | 0.755 0^5 1^199 
12 17 um=0 nK=2 rays=47351 bad=4 worst=1.1471 | 1.147 0^6 1^198 
12 17 um=0 nK=2 rays=49358 bad=242 worst=1.7575 | 1.758 0^7 1^197 
12 17 um=0 nK=2 rays=58115 bad=468 worst=2.7756 
[... 17 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:40:02

````
command:
( for n in 3 4 5 6 7 8 10; do echo "3 $n 1 1,1 1,1,1 2,2,1"; echo "3 $n 1 1,1 1,1,1 2,2,1 2,1,1";  echo "3 $n 1 1,1 1,1,1 2,2,1 3,2,1 2,1,1"; done
for n in 4 5 6; do for vs in "1,1 1,1,1 1,1,1,1" "1,1 1,1,1 1,1,1,1 2,2,1,1" "1,1 1,1,1 1,1,1,1 2,2,1,1 2,2,2,1 2,2,1" "1,1 1,1,1 1,1,1,1 2,2,1 1,1,1,2 2,2,2,1"; do echo "4 $n 1 $vs"; done; done
for m in 5 6 7 8 9 10 11; do echo "$m $m 0 1,1 1,1,1 1,1,1,1 $(one $m)"; echo "$m $m 1 1,1 1,1,1 1,1,1,1 $(one $m)";echo "$m $m 0 1,1,1 1,1,1,1 1,1,1,1,1 $(one $m)";done ) > runs/jobs2; export K3=1; time timeout 110 xargs -P 28 -L1 -a runs/jobs2 timeout 100 runs/ext > runs/ext2.log; sort -n runs/ext2.log | cut -c1-200
````

### TOOL RESULT  2026-12-25T12:40:37

````
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found
/bin/bash: line 5: one: command not found

real	0m35.612s
user	0m35.838s
sys	0m0.128s
3 10 um=1 nK=3 rays=338 bad=0 worst=0.8500 | 0.850 1^15 2^15  | 0.846 1^16 2^14  | 0.846 1^14 2^16 
3 10 um=1 nK=4 rays=477 bad=0 worst=0.8500 | 0.850 1^15 2^15  | 0.846 1^16 2^14  | 0.846 1^14 2^16 
3 10 um=1 nK=5 rays=825 bad=0 worst=0.8500 | 0.850 1^15 2^15  | 0.846 1^16 2^14  | 0.846 1^14 2^16 
3 3 um=1 nK=3 rays=44 bad=27 worst=3.4222 | 3.422 0^2 1^7 
3 3 um=1 nK=4 rays=57 bad=27 worst=3.4222 | 3.422 0^2 1^7 
3 3 um=1 nK=5 rays=90 bad=35 worst=2.4345 | 2.434 1^2 5^1 7^6  | 2.322 0^1 5^2 10^6  | 2.322 0^1 2^2 4^6 
3 4 um=1 nK=3 rays=86 bad=53 worst=2.5000 | 2.500 0^2 1^10  | 2.458 0^1 1^3 2^8  | 2.458 0^1 5^3 10^8 
3 4 um=1 nK=4 rays=117 bad=47 worst=2.5000 | 2.500 0^2 1^10 
3 4 um=1 nK=5 rays=195 bad=88 worst=2.0417 | 2.042 1^4 2.75^8  | 1.992 1^3 1.667^1 3^8  | 1.750 0^1 1^2 2^9 
3 5 um=1 nK=3 rays=128 bad=45 worst=1.5294 | 1.529 0^2 1^13 
3 5 um=1 nK=4 rays=177 bad=23 worst=1.5294 | 1.529 0^2 1^13 
3 5 um=1 nK=5 rays=300 bad=40 worst=1.2628 | 1.263 1^4 2.75^11  | 1.166 1^5 2.286^10  | 1.088 0^1 1^2 2^12 
3 6 um=1 nK=3 rays=170 bad=31 worst=1.1772 | 1.177 0^1 1^1 4^4 5^12  | 1.162 0^2 1^16  | 1.161 1^2 8^4 10^12 
3 6 um=1 nK=4 rays=237 bad=5 worst=1.1624 | 1.162 0^2 1^16 
3 6 um=1 nK=5 rays=405 bad=0 worst=0.9674 | 0.967 1^4 2.75^14  | 0.872 1^5 2.286^13  | 0.850 1^9 2^9 
3 7 um=1 nK=3 rays=212 bad=0 worst=0.9496 | 0.950 0^1 1^1 4^5 5^14  | 0.947 0^1 8^8 13^12  | 0.941 0^1 8^9 13^11 
3 7 um=1 nK=4 rays=297 bad=0 worst=0.9349 | 0.935 0^2 1^19 
3 7 um=1 nK=5 rays=510 bad=0 worst=0.8591 | 0.859 1^2 1.6^8 2.8^11  | 0.859 1^2 1.6^7 2.8^12  | 0.858 1^1 1.75^9 3.25^11 
3 8 um=1 nK=3 rays=254 bad=0 worst=0.9030 | 0.903 0^1 8^9 13^14  | 0.902 0^1 8^10 13^13  | 0.898 1^1 4^10 7^13 
3 8 um=1 nK=4 rays=357 bad=0 worst=0.8500 | 0.850 1^12 2^12  | 0.846 1^1 1.75^11 3.25^12  | 0.846 1^1 1.75^10 3.25^13 
3 8 um=1 nK=5 rays=615 bad=0 worst=0.8500 | 0.850 1^12 2^12  | 0.846 1^1 1.75^11 3.25^12  | 0.846 1^1 1.75^10 3.25^13 
4 4 um=1 nK=3 rays=217 bad=131 worst=2.2500 | 2.250 1^4 3^12  | 2.238 1^4 2^1 3^11  | 1.917 0^1 1^4 2^11 
4 4 um=1 nK=4 rays=228 bad=79 worst=2.2500 | 2.250 1^4 3^12  | 2.238 1^4 2^1 3^11  | 1.917 0^1 1^4 2^11 
4 4 um=1 nK=6 rays=599 bad=85 worst=1.8225 | 1.823 1^4 2.8^12  | 1.812 0^1 5^3 10^12  | 1.812 0^1 3^3 6^12 
4 4 um=1 nK=6 rays=639 bad=77 worst=1.8225 | 1.823 1^4 2.8^12  | 1.812 0^1 5^3 10^12  | 1.812 0^1 1^3 2^12 
4 5 um=1 nK=3 rays=497 bad=60 worst=1.4496 | 1.450 1^4 2^1 3^15  | 1.423 0^1 2^4 4^15  | 1.423 0^1 1^4 2^15 
4 5 um=1 nK=4 rays=372 bad=44 worst=1.4496 | 1.450 1^4 2^1 3^15  | 1.423 0^1 2^4 4^15  | 1.423 0^1 1^4 2^15 
4 5 um=1 nK=6 rays=1111 bad=4 worst=1.0350 | 1.035 0^1 5^3 10^16  | 1.035 0^1 3^3 6^16  | 1.035 0^1 1^3 2^16 
4 5 um=1 nK=6 rays=1251 bad=3 worst=1.0350 | 1.035 0^1 5^3 10^16  | 1.035 0^1 1^3 2^16  | 1.021 1^4 2.8^16 
4 6 um=1 nK=3 rays=777 bad=0 worst=0.9745 | 0.974 1^4 2^1 3^19  | 0.948 0^1 2^4 4^19  | 0.948 0^1 1^4 2^19 
4 6 um=1 nK=4 rays=516 bad=0 worst=0.9745 | 0.974 1^4 2^1 3^19  | 0.948 0^1 6^4 12^19  | 0.948 0^1 2^4 4^19 
4 6 um=1 nK=6 rays=1623 bad=0 worst=0.7333 | 0.73
[... 283 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:41:38

````
command:
cat >> notes.md <<'E'
- 13:45 BUG in out/src/ext.py (clip of negative A at g=lowest level gives false pass). Use ext.cpp only. True fails: 3x3..3x5, 4x4,4x5, m>=5 small n unknown.
- Sharper joint bound U<=u_f(tau_f): phase-average over torus: for x in simplex, sum_{i!=j}x_i x_j A_ij + x^T C x <= x.omega, A_ij=sum_k|a_k,ij|^2, C_ij=sum_k a_k,ii a_k,jj PSD, C1=0,
  rows: sum_{j!=i}A_ij + C_ii = U+omega_i. Concave symmetric => u_f(tau)=value at two-level omega; small LP (src/uf.py).
E
cat > out/src/uf.py <<'E'
import numpy as np
from scipy.optimize import linprog
Xg=np.unique(np.concatenate([np.linspace(0,1,201),np.linspace(0,1,41)**3,1-np.linspace(0,1,41)**3]))
def u(n,f,tau):
    r=n-f; wt=(1-tau)/f; wl=tau/r      # vars P,Q,A,kap,U
    A=np.c_[Xg**2*(1-1/f),(1-Xg)**2*(1-1/r),2*Xg*(1-Xg),(Xg/f-(1-Xg)/r)**2,0*Xg]; b=Xg*wt+(1-Xg)*wl
    Ae=[[(f-1)*(1+1/f),0,r,1/f**2,-1],[0,(r-1)*(1+1/r),f,1/r**2,-1]]
    R=linprog([0,0,0,0,-1],A,b,Ae,[wt,wl],bounds=[(0,None)]*5)
    return R.x[4] if R.status==0 else None
if __name__=='__main__':
    for n,f in [(3,1),(3,2),(4,1),(4,2),(4,3),(5,1),(5,2),(5,3),(8,1),(8,2),(8,4)]:
        r=n-f; o=[]
        for t in np.linspace(0,r/n,6):
            v=u(n,f,t); old=min(1,(1+(r-1)*t)/(r-f) if r>f else 9)
            o.append('%.3f:%s(%.2f)'%(t,'inf' if v is None else '%.3f'%v,old))
        print(n,f,' '.join(o))
E
python3 -I out/src/uf.py
````

### TOOL RESULT  2026-12-25T12:41:38

````
3 1 0.000:inf(1.00) 0.133:0.658(1.00) 0.267:0.743(1.00) 0.400:0.829(1.00) 0.533:0.914(1.00) 0.667:1.000(1.00)
3 2 0.000:0.500(1.00) 0.067:0.701(1.00) 0.133:0.776(1.00) 0.200:0.850(1.00) 0.267:0.925(1.00) 0.333:1.000(1.00)
4 1 0.000:0.500(0.50) 0.150:0.636(0.65) 0.300:0.744(0.80) 0.450:0.830(0.95) 0.600:0.915(1.00) 0.750:1.000(1.00)
4 2 0.000:0.500(1.00) 0.100:0.702(1.00) 0.200:0.776(1.00) 0.300:0.851(1.00) 0.400:0.925(1.00) 0.500:1.000(1.00)
4 3 0.000:0.500(1.00) 0.050:0.732(1.00) 0.100:0.804(1.00) 0.150:0.869(1.00) 0.200:0.935(1.00) 0.250:1.000(1.00)
5 1 0.000:0.333(0.33) 0.160:0.493(0.49) 0.320:0.653(0.65) 0.480:0.811(0.81) 0.640:0.915(0.97) 0.800:1.000(1.00)
5 2 0.000:0.500(1.00) 0.120:0.703(1.00) 0.240:0.777(1.00) 0.360:0.851(1.00) 0.480:0.926(1.00) 0.600:1.000(1.00)
5 3 0.000:0.500(1.00) 0.080:0.732(1.00) 0.160:0.802(1.00) 0.240:0.868(1.00) 0.320:0.934(1.00) 0.400:1.000(1.00)
8 1 0.000:0.167(0.17) 0.175:0.342(0.34) 0.350:0.517(0.52) 0.525:0.692(0.69) 0.700:0.867(0.87) 0.875:1.000(1.00)
8 2 0.000:0.250(0.25) 0.150:0.438(0.44) 0.300:0.625(0.62) 0.450:0.811(0.81) 0.600:0.926(1.00) 0.750:1.000(1.00)
8 4 0.000:0.500(1.00) 0.100:0.747(1.00) 0.200:0.820(1.00) 0.300:0.880(1.00) 0.400:0.940(1.00) 0.500:1.000(1.00)
````

### TOOL CALL Bash  2026-12-25T12:41:54

````
command:
cat > out/src/tab.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import numpy as np; from uf import u
n=int(sys.argv[2]); NU=20
print(n,NU)
for f in range(1,n):
    ts=np.unique(np.concatenate([np.linspace(0,(n-f)/n,41),(n-f)/n*np.linspace(0,1,12)**3])); us=np.array([(-1 if (v:=u(n,f,t)) is None else v) for t in ts])
    T=[]
    for k in range(NU+1):
        U=k/NU; i=np.argmax(us>=U-1e-9)
        T.append(ts[i] if i==0 else ts[i-1]+(ts[i]-ts[i-1])*(U-us[i-1])/(us[i]-us[i-1]) if us[i-1]>=0 else ts[i-1])
    print(*['%.6f'%x for x in T])
E
cd runs; for n in $(seq 3 24); do OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n & done; time wait; cd ..
python3 - <<'E'
s=open('out/src/ext.cpp').read()
a=s.index('static D side('); b=s.index('void eval(')
s=s[:a]+'''vector<vector<D>> TA,TB; double H3=4; 
vector<vector<D>> rd(int M){ifstream f("runs/tab"+to_string(M)); int a,NU; f>>a>>NU; vector<vector<D>>T(M+1,vector<D>(NU+1,0)); for(int k=0;k<=NU;k++)T[0][k]=1; for(int i=1;i<M;i++)for(auto&x:T[i])f>>x; return T;}
static D side(const vector<D>&blk,const vector<vector<D>>&T,int u){ int M=blk.size(); D prev=1,s=0; for(int f=0;f<M;f++){ D t=f+1<M?min(prev,T[f+1][u]):0; s+=(prev-t)*blk[f]; prev=t;} return s;}
'''+s[b:]
s=s.replace("um?11:1","um?21:1").replace("u/10.0","u/20.0").replace("w/10.0","w/20.0").replace("side(a,m,U)","side(a,TA,u)").replace("side(b,n,U)","side(b,TB,u)")
s=s.replace("sqrt(2.2*(n==3?2.2:min(n+1,8)))","sqrt(H3*(n==3?H3:min(n+1,8)))").replace("d=m*n; string names;","d=m*n; if(um){TA=rd(m);TB=rd(n);} if(getenv(\"H3\"))H3=atof(getenv(\"H3\"));")
open('out/src/ext.cpp','w').write(s)
E
g++ -O2 -march=native -o runs/ext out/src/ext.cpp 2>&1 | grep -i error
export K3=1
( for n in 3 4 5 6; do echo "3 $n 1 1,1 1,1,1 2,2,1 2,1,1";  echo "3 $n 1 1,1 1,1,1 2,2,1 3,2,1 2,1,1 3,2,2 3,3,2 3,3,1"; done
for n in 4 5 6; do for vs in "1,1 1,1,1 1,1,1,1 2,2,1,1 2,2,2,1 2,2,1"; do echo "4 $n 1 $vs"; done; done) >runs/j3
xargs -P 20 -L1 -a runs/j3 timeout 60 runs/ext | sort -n | cut -c1-200; echo; H3=2.2 xargs -P 20 -L1 -a <(head -8 runs/j3) timeout 60 runs/ext | sort -n | cut -c1-200
````

### TOOL RESULT  2026-12-25T12:41:59

````
[1]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[2]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[3]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[4]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[5]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[6]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[7]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[8]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[9]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[10]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[11]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[12]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[13]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[14]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[15]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[16]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[17]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[18]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[19]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[20]   Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[21]-  Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n
[22]+  Done                    OMP_NUM_THREADS=1 python3 -I ../out/src/tab.py $PWD/../out/src $n > tab$n

real	0m2.829s
user	0m46.640s
sys	0m2.344s
3 3 um=1 nK=4 rays=57 bad=28 worst=3.0168 | 3.017 0^2 1^7 
3 3 um=1 nK=8 rays=163 bad=55 worst=2.1898 | 2.190 1^2 15^7  | 2.146 1^2 5^1 7^6  | 2.047 0^1 5^2 10^6 
3 4 um=1 nK=4 rays=117 bad=31 worst=2.2015 | 2.201 0^2 1^10 
3 4 um=1 nK=8 rays=379 bad=74 worst=1.6278 | 1.628 1^4 2.727^8  | 1.621 1^1 1.08^3 2.88^8  | 1.610 1^2 1.105^2 2.842^8 
3 5 um=1 nK=4 rays=177 bad=12 worst=1.4267 | 1.427 0^2 1^13 
3 5 um=1 nK=8 rays=595 bad=8 worst=1.0641 | 1.064 1^2 15^13  | 1.061 1^4 2.727^11  | 1.057 1^2 5^1 7^12 
3 6 um=1 nK=4 rays=237 bad=1 worst=1.0690 | 1.069 0^2 1^16 
3 6 um=1 nK=8 rays=811 bad=0 worst=0.8124 | 0.812 1^2 15^16  | 0.799 1^2 5^1 7^15  | 0.798 1^4 2.727^14 
4 4 um=1 nK=6 rays=639 bad=75 worst=1.8225 | 1.823 1^4 2.8^12  | 1.812 0^1 5^3 10^12  | 1.812 0^1 1^3 2^12 
4 5 um=1 nK=6 rays=1251 bad=3 worst=1.0350 | 1.035 0^1 1^3 2^16  | 1.035 0^1 5^3 10^16  | 1.021 1^4 2.8^16 
4 6 um=1 nK=6 rays=1863 bad=0 worst=0.7333 | 0.733 0^1 5^3 10^20  | 0.733 0^1 1^3 2^20  | 0.722 1^4 2.8^20 

3 3 um=1 nK=4 rays=57 bad=20 worst=2.2498 | 2.250 0^2 1^7 
3 3 um=1 nK=8 rays=163 bad=25 worst=1.6330 | 1.633 1^2 15^7  | 1.600 1^2 5^1 7^6  | 1.527 0^1 1^2 2^6 
3 4 um=1 nK=4 rays=117 bad=31 worst=2.2015 | 2.201 0^2 1^10 
3 4 um=1 nK=8 rays=379 bad=74 worst=1.6278 | 1.628 1^4 2.727^8  | 1.621 1^1 1.08^3 2.88^8  | 1.610 1^2 1.105^2 2.842^8 
3 5 um=1 nK=4 rays=177 bad=12 worst=1.4267 | 1.427 0^2 1^13 
3 5 um=1 nK=8 rays=595 bad=8 worst=1.0641 | 1.064 1^2 15^13  | 1.061 1^4 2.727^11  | 1.057 1^2 5^1 7^12 
3 6 um=1 nK=4 rays=237 bad=1 worst=1.0690 | 1.069 0^2 1^16 
3 6 um=1 nK=8 rays=811 bad=0 worst=0.8124 | 0.812 1^2 15^16  | 0.799 1^2 5^1 7^15  | 0.
[... 16 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:42:49

````
command:
cat >> notes.md <<'E'
- 14:10 with u_f tables (runs/tabN, src/tab.py) only (3,3),(3,4),(3,5 marginal),(4,4),(4,5 marginal) fail among m=3,4. NEXT GAIN: K sees only traceless-traceless part: V_TT=V-V_A-V_B, V_A>= lamA^2/(n |omega_A'|^2) where lamA = loss of Tr X omega_A.
  shift cost: (A - nV_A/Th)(B - mV_B/Th) >= (sqrt(R V_TT)+sqrt(d V_A V_B)/Th)^2, Th=Tr X. Testing in src/ext2.cpp
E
python3 - <<'E'
s=open('out/src/ext.cpp').read()
a=s.index('void eval('); b=s.index('void ray(')
new=r'''
static D nrm(const vector<vector<D>>&T,int M,int u){ // max sum omega^2 given tails, convex hull of tails
  vector<D> P(M+1); P[0]=0; D prev=1; for(int f=1;f<=M;f++){D t=f<M?min(prev,T[f][u]):0; P[f]=1-t; prev=t;}
  D s=0; int i=0; while(i<M){ int bj=i+1; D bs=-1; for(int j=i+1;j<=M;j++){D q=(P[j]-P[i])/(j-i); if(q>=bs-1e-15){bs=q;bj=j;}} s+=bs*bs*(bj-i); i=bj;} return s-1.0/M;}
int argU=0,argW=0,argx=0,argy=0;
void eval(vector<Lev>&L){ cnt++; vector<D> gs; for(auto&l:L)gs.push_back(l.v); int q=gs.size(); for(int i=0;i+1<q;i++)for(int j=1;j<5;j++)gs.push_back(gs[i]+(gs[i+1]-gs[i])*j/5);
  const int NU=21,NL=9; int E=gs.size(); vector<vector<D>> A(E,vector<D>(NU)),B=A; vector<D>V(E),S(E),Th(E); static vector<D> NA,NB; if(NA.empty())for(int u=0;u<NU;u++){NA.push_back(nrm(TA,m,u));NB.push_back(nrm(TB,n,u));}
  for(int e=0;e<E;e++){ D g=gs[e],s=0,x1=0,x2=0; for(auto&l:L){D x=min(l.v,g); s+=l.c*(l.v-x);x1+=l.c*x;x2+=l.c*x*x;} V[e]=x2-x1*x1/d;S[e]=s;Th[e]=x1;
    vector<D>a(m),b(n); for(int i=0;i<m;i++)a[i]=low(L,i*n,i*n+n,g); for(int i=0;i<n;i++)b[i]=low(L,i*m,i*m+m,g); for(int u=0;u<NU;u++){A[e][u]=side(a,TA,u);B[e][u]=side(b,TB,u);}}
  D res=0; int bu=0,bw=0,bx=0,by=0;
  for(int u=0;u<NU;u++)for(int w=0;w<NU;w++){ D R=min(1+m*u/20.0,1+n*w/20.0); if(m==3)R=min(R,sqrt(H3*(n==3?H3:min(n+1,8))));
   for(int x=0;x<NL;x++)for(int y=0;y<NL;y++){ D b=1e9; // fraction of maximal loss at full lam (g=top) : common state for all g is not enforced, conservative per g
    for(int e=0;e<E;e++){ D th=Th[e],lA=(th/m-A[e][u])*x/(NL-1),lB=(th/n-B[e][w])*y/(NL-1); D VA=lA>0?lA*lA/(n*NA[u]):0,VB=lB>0?lB*lB/(m*NB[w]):0; if(VA+VB>V[e]){b=0;break;}
      D a1=th/m-lA-S[e]*u/20.0-n*VA/th,b1=th/n-lB-S[e]*w/20.0-m*VB/th; D r=sqrt(R*(V[e]-VA-VB))+sqrt(d*VA*VB)/th; if(a1>0&&b1>0)b=min(b,r*r/(a1*b1)); }
    if(b>res){res=b;bu=u;bw=w;bx=x;by=y;} }}
  if(res>1+1e-9)bad++; if(res>worstv*0.97){string t; char bf[90]; D lo=L[0].v>1e-9?L[0].v:1; for(auto&l:L){sprintf(bf,"%.4g^%d ",l.v/lo,l.c);t+=bf;} sprintf(bf,"[U %.2f %.2f x %d %d]",bu/20.,bw/20.,bx,by);t+=bf; top_[t]=res; if(res>worstv)worstv=res;} }
'''
open('out/src/ext2.cpp','w').write(s[:a]+new+s[b:])
E
g++ -O2 -march=native -o runs/ext2 out/src/ext2.cpp 2>&1 | grep -i error
( for n in 3 4 5; do echo "3 $n 1 1,1 1,1,1";echo "3 $n 1 1,1 1,1,1 2,2,1 2,1,1";  echo "3 $n 1 1,1 1,1,1 2,2,1 3,2,1 2,1,1 3,2,2 3,3,2 3,3,1"; done
for n in 4 5; do for vs in "1,1 1,1,1 1,1,1,1" "1,1 1,1,1 1,1,1,1 2,2,1,1 2,2,2,1 2,2,1"; do echo "4 $n 1 $vs"; done; done) >runs/j4
time xargs -P 20 -L1 -a runs/j4 timeout 100 runs/ext2 | sort -n | cut -c1-220; echo; H3=2.2 xargs -P 20 -L1 -a <(head -6 runs/j4) timeout 60 runs/ext2 | sort -n | cut -c1-200
````

### TOOL RESULT  2026-12-25T12:42:54

````
3 3 um=1 nK=2 rays=33 bad=5 worst=1.3642 | 1.364 0^2 1^7 [U 0.65 0.65 x 6 5]
3 3 um=1 nK=4 rays=41 bad=1 worst=1.3642 | 1.364 0^2 1^7 [U 0.65 0.65 x 6 5]
3 3 um=1 nK=8 rays=78 bad=1 worst=1.0087 | 1.009 1^2 15^7 [U 0.65 0.65 x 5 5] | 0.954 0^1 1^1 6^7 [U 0.65 0.65 x 5 5] | 0.776 0^1 5^2 10^6 [U 1.00 1.00 x 0 0]
3 4 um=1 nK=2 rays=63 bad=0 worst=0.9798 | 0.980 0^2 1^10 [U 0.65 0.50 x 3 8]
3 4 um=1 nK=4 rays=77 bad=0 worst=0.9798 | 0.980 0^2 1^10 [U 0.65 0.50 x 3 8]
3 4 um=1 nK=8 rays=147 bad=0 worst=0.7198 | 0.720 1^2 15^10 [U 1.00 0.75 x 0 3] | 0.695 0^1 1^1 6^10 [U 1.00 0.75 x 0 3] | 0.586 0^1 5^2 10^9 [U 1.00 0.75 x 0 2]
3 5 um=1 nK=2 rays=93 bad=0 worst=0.7029 | 0.703 0^1 2^12 4^2 [U 1.00 0.65 x 8 5] | 0.703 0^1 1^12 2^2 [U 1.00 0.65 x 8 5] | 0.686 0^2 1^13 [U 1.00 0.60 x 0 4]
3 5 um=1 nK=4 rays=113 bad=0 worst=0.6860 | 0.686 0^2 1^13 [U 1.00 0.60 x 0 4]
3 5 um=1 nK=8 rays=216 bad=0 worst=0.5552 | 0.555 1^2 15^13 [U 1.00 0.70 x 0 3] | 0.552 0^1 1^1 6^13 [U 1.00 0.60 x 0 3] | 0.537 1^10 2^5 [U 1.00 0.60 x 0 5]
4 4 um=1 nK=3 rays=172 bad=0 worst=0.8027 | 0.803 0^1 2^13 4^2 [U 1.00 1.00 x 0 0] | 0.803 0^1 1^13 2^2 [U 1.00 1.00 x 0 0] | 0.714 0^2 1^14 [U 1.00 1.00 x 0 0]
4 4 um=1 nK=6 rays=265 bad=0 worst=0.7143 | 0.714 0^2 1^14 [U 1.00 1.00 x 0 0]
4 5 um=1 nK=3 rays=272 bad=0 worst=0.6238 | 0.624 0^1 2^17 4^2 [U 1.00 1.00 x 0 0] | 0.624 0^1 1^17 2^2 [U 1.00 1.00 x 0 0] | 0.569 0^2 1^18 [U 1.00 0.80 x 0 2]
4 5 um=1 nK=6 rays=401 bad=0 worst=0.5690 | 0.569 0^2 1^18 [U 1.00 0.80 x 0 2]

real	0m2.451s
user	0m11.790s
sys	0m0.073s

3 3 um=1 nK=2 rays=33 bad=1 worst=1.0592 | 1.059 0^2 1^7 [U 0.40 0.40 x 5 6]
3 3 um=1 nK=4 rays=41 bad=1 worst=1.0592 | 1.059 0^2 1^7 [U 0.40 0.40 x 5 6]
3 3 um=1 nK=8 rays=78 bad=0 worst=0.7745 | 0.775 1^2 15^7 [U 0.40 0.40 x 5 5] | 0.732 0^1 1^1 6^7 [U 0.40 0.40 x 5 5] | 0.556 0^1 5^2 10^6 [U 0.40 0.40 x 4 4]
3 4 um=1 nK=2 rays=63 bad=0 worst=0.9798 | 0.980 0^2 1^10 [U 0.65 0.50 x 3 8]
3 4 um=1 nK=4 rays=77 bad=0 worst=0.9798 | 0.980 0^2 1^10 [U 0.65 0.50 x 3 8]
3 4 um=1 nK=8 rays=147 bad=0 worst=0.7191 | 0.719 1^2 15^10 [U 0.65 0.50 x 4 6] | 0.681 0^1 1^1 6^10 [U 0.65 0.50 x 4 6] | 0.542 0^1 5^2 10^9 [U 0.75 0.55 x 3 4]
````

### TOOL CALL Bash  2026-12-25T12:43:09

````
command:
cat >> notes.md <<'E'
- 14:20 src/ext2.cpp: ALL of (3,4),(3,5),(4,4),(4,5) pass; (3,3) passes with more v constraints (needs v cutting 1^2 15^7). No qutrit lemma needed. Now test crude variant (U=1,R=m+1,omega arbitrary) for simplification.
E
python3 - <<'E'
s=open('out/src/ext2.cpp').read()
# mode um=2: crude: single U index with T=0, U=1, R=m+1 ; env NOG => only top g
s=s.replace("if(um){TA=rd(m);TB=rd(n);}","if(um==1){TA=rd(m);TB=rd(n);} else {TA.assign(m+1,vector<D>(21,0));TB.assign(n+1,vector<D>(21,0));TA[0].assign(21,1);TB[0].assign(21,1);}")
s=s.replace("for(int u=0;u<NU;u++)for(int w=0;w<NU;w++){ D R","for(int u=um==1?0:20;u<NU;u++)for(int w=um==1?0:20;w<NU;w++){ D R")
s=s.replace("int E=gs.size();","if(getenv(\"NOG\"))gs={L.back().v}; int E=gs.size();")
s=s.replace("for(int u=0;u<NU;u++){A[e]","for(int u=um==1?0:20;u<NU;u++){A[e]").replace("NL=9","NL=17")
open('out/src/ext2.cpp','w').write(s)
E
g++ -O2 -march=native -o runs/ext2 out/src/ext2.cpp 2>&1 | grep -i error
python3 - > runs/j5 <<'E'
one=lambda k:','.join(['1']*k)
for m in range(3,8):
    for n in (m,m+1,m+3,2*m+4):
        for ks in ([2,m],[2,3,m],[3,4,m],[3,m]):
            if len(set(ks))==len(ks) and max(ks)<=m and (len(ks)<3 or m*n<60): print(m,n,2,*[one(k) for k in ks])
for m in range(8,18,3):
    for n in (m,m+3):
        for k in (3,4,5): print(m,n,2,one(k),one(m))
E
unset K3; echo spikes; time xargs -P 28 -L1 -a runs/j5 timeout 60 runs/ext2 | sort -n | cut -c1-120 > runs/m2.log; NOG=1 xargs -P 28 -L1 -a runs/j5 timeout 60 runs/ext2 | sort -n | cut -c1-120 > runs/m2n.log
paste -d'#' <(cut -d' ' -f1,2,4- runs/m2.log|cut -c1-85) <(cut -d' ' -f1,2,4- runs/m2n.log|cut -c1-85)
````

### TOOL RESULT  2026-12-25T12:43:20

````
spikes

real	0m8.273s
user	0m57.803s
sys	0m0.320s
3 10 nK=2 rays=243 bad=0 worst=0.7139 | 0.714 1^19 2^11 [U 1.00 1.00 x 10 16] | 0.713#3 10 nK=2 rays=243 bad=0 worst=0.7139 | 0.714 1^19 2^11 [U 1.00 1.00 x 10 16] | 0.713
3 3 nK=2 rays=33 bad=26 worst=2.3923 | 2.392 0^2 1^7 [U 1.00 1.00 x 7 16]#3 3 nK=2 rays=33 bad=28 worst=2.3923 | 2.392 0^2 1^7 [U 1.00 1.00 x 7 16]
3 4 nK=2 rays=63 bad=8 worst=1.3937 | 1.394 0^1 2^9 4^2 [U 1.00 1.00 x 15 16] | 1.394#3 4 nK=2 rays=63 bad=14 worst=1.3937 | 1.394 0^1 2^9 4^2 [U 1.00 1.00 x 15 16] | 1.39
3 6 nK=2 rays=123 bad=0 worst=0.9054 | 0.905 0^1 2^15 4^2 [U 1.00 1.00 x 13 16] | 0.9#3 6 nK=2 rays=123 bad=0 worst=0.9526 | 0.953 1^16 2^1 3^1 [U 1.00 1.00 x 16 16] | 0.9
4 12 nK=2 rays=551 bad=0 worst=0.4736 | 0.474 0^1 1^44 2^3 [U 1.00 1.00 x 12 16] | 0.#4 12 nK=2 rays=551 bad=0 worst=0.7880 | 0.788 1^46 3^2 [U 1.00 1.00 x 16 16] | 0.405 
4 12 nK=2 rays=805 bad=0 worst=0.4950 | 0.495 0^3 1^45 [U 1.00 1.00 x 7 12]#4 12 nK=2 rays=805 bad=0 worst=0.9123 | 0.912 1^47 4^1 [U 1.00 1.00 x 16 16] | 0.698 
4 12 nK=3 rays=972 bad=0 worst=0.4440 | 0.444 0^1 6^28 9^19 [U 1.00 1.00 x 8 16] | 0.#4 12 nK=3 rays=972 bad=0 worst=0.4947 | 0.495 1^46 2^1 3^1 [U 1.00 1.00 x 16 16] | 0.
4 4 nK=2 rays=101 bad=19 worst=2.9227 | 2.923 0^3 1^13 [U 1.00 1.00 x 5 16]#4 4 nK=2 rays=101 bad=25 worst=2.9227 | 2.923 0^3 1^13 [U 1.00 1.00 x 5 16]
4 4 nK=2 rays=103 bad=44 worst=2.0062 | 2.006 1^14 3^2 [U 1.00 1.00 x 16 16] | 1.196 #4 4 nK=2 rays=103 bad=49 worst=2.0956 | 2.096 1^14 3^2 [U 1.00 1.00 x 16 16] | 1.238 
4 4 nK=3 rays=172 bad=3 worst=1.1964 | 1.196 0^1 2^13 4^2 [U 1.00 1.00 x 16 16] | 1.1#4 4 nK=3 rays=172 bad=15 worst=1.3177 | 1.318 1^14 2^1 3^1 [U 1.00 1.00 x 16 16] | 1.
4 5 nK=2 rays=159 bad=4 worst=1.2400 | 1.240 0^1 3^16 6^3 [U 1.00 1.00 x 16 16] | 1.2#4 5 nK=2 rays=159 bad=11 worst=1.7421 | 1.742 1^18 3^2 [U 1.00 1.00 x 16 16] | 0.969 
4 5 nK=2 rays=189 bad=5 worst=1.7593 | 1.759 0^3 1^17 [U 1.00 1.00 x 5 16]#4 5 nK=2 rays=189 bad=11 worst=2.1122 | 2.112 1^19 4^1 [U 1.00 1.00 x 16 16] | 1.870 
4 5 nK=3 rays=272 bad=0 worst=0.8692 | 0.869 0^1 2^17 4^2 [U 1.00 1.00 x 13 16] | 0.8#4 5 nK=3 rays=272 bad=1 worst=1.0961 | 1.096 1^18 2^1 3^1 [U 1.00 1.00 x 16 16] | 0.9
4 7 nK=2 rays=271 bad=0 worst=0.8720 | 0.872 0^1 1^24 2^3 [U 1.00 1.00 x 16 16] | 0.8#4 7 nK=2 rays=271 bad=2 worst=1.2966 | 1.297 1^26 3^2 [U 1.00 1.00 x 16 16] | 0.679 1
4 7 nK=2 rays=365 bad=0 worst=0.9934 | 0.993 0^3 1^25 [U 1.00 1.00 x 7 13]#4 7 nK=2 rays=365 bad=2 worst=1.5350 | 1.535 1^27 4^1 [U 1.00 1.00 x 16 16] | 1.259 0
4 7 nK=3 rays=472 bad=0 worst=0.5660 | 0.566 0^1 3^22 4^1 5^4 [U 1.00 1.00 x 12 16] |#4 7 nK=3 rays=472 bad=0 worst=0.8154 | 0.815 1^26 2^1 3^1 [U 1.00 1.00 x 16 16] | 0.7
5 14 nK=2 rays=1181 bad=0 worst=0.4504 | 0.450 0^1 4^65 8^4 [U 1.00 1.00 x 14 16] | 0#5 14 nK=2 rays=1181 bad=0 worst=0.7331 | 0.733 1^67 2^1 3^2 [U 1.00 1.00 x 16 16] | 0
5 14 nK=2 rays=2362 bad=0 worst=0.3782 | 0.378 0^2 10^38 13^30 [U 1.00 1.00 x 7 14] |#5 14 nK=2 rays=2362 bad=0 worst=0.7577 | 0.758 1^69 4^1 [U 1.00 1.00 x 16 16] | 0.540
5 5 nK=2 rays=281 bad=61 worst=1.7313 | 1.731 1^1 2^21 5^3 [U 1.00 1.00 x 16 16] | 1.#5 5 nK=2 rays=281 bad=77 worst=1.8532 | 1.853 1^22 2^1 3^2 [U 1.00 1.00 x 16 16] | 1.
5 5 nK=2 rays=292 bad=2 worst=1.2853 | 1.285 0^3 1^22 [U 1.00 1.00 x 10 10]#5 5 nK=2 rays=292 bad=9 worst=2.0527 | 2.053 1^24 4^1 [U 1.00 1.00 x 16 16] | 1.692 0
5 5 nK=3 rays=386 bad=0 worst=0.8647 | 0.865 0^1 6^18 10^6 [U 1.00 1.00 x 14 15] | 0.#5 5 nK=3 rays=386 bad=1 worst=1.0840 | 1.084 1^23 2^1 3^1 [U 1.00 1.00 x 16 16] | 0.9
5 5 nK=3 rays=481 bad=2 worst=1.2853 | 1.285 0^3 1^22 [U 1.00 1.00 x 10 10]#5 5 nK=3 rays=481 bad=18 worst=2.0527 | 2.053 1^24 4^1 [U 1.00 1.00 x 16 16] | 1.692 
5 6 nK=2 rays=381 bad=5 worst=1.2717 | 1.272 1^1 2^26 5^3 [U 1.00 1.00 x 16 16] | 1.1#5 6 nK=2 rays=381 bad=35 worst=1.5886 | 1.589 1^27 2^1 3^2 [U 1.00 1.00 x 16 16] | 1.
5 6 nK=2 rays=522 bad=0 worst=0.9834 | 0.983 0^3 1^27 [U 1.00 1.00 x 9 10]#5 6 nK=2 rays=5
[... 9560 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:44:04

````
command:
cat >> notes.md <<'E'
- 14:35 CRUDE NO-SPIKE inequality works on extremes for all but (3,3),(3,4),(3,5),(4,4),(4,5),(5,5) (needs {G2,G3,Gm} etc). Normalise Tr=d, Delta=V/d, xi^2=V_A/d, eta^2=V_B/d, tau^2=Delta-xi^2-eta^2:
  (1-min(sqrt(m-1)xi,1-L_A)-xi^2)(1-min(sqrt(n-1)eta,1-L_B)-eta^2) >= (sqrt((m+1))tau+xi*eta)^2, L_A=avg n lowest, L_B=avg m lowest eigenvalue.
  Plan: T1 m>=M0 analytic; T2 n>=n1(m) by monotonicity in n (B-loss const 1-L_B); T3 finite pairs exact extremes. scalar2.py explores.
E
cat > out/src/scalar2.py <<'E'
import numpy as np, sys
sys.path.insert(0,sys.argv[1]); from scalar import maj,lowdef
def test(m,n,inf=False,ns=81,nx=41,g=61):
    y=maj(m); d=m*n; em0=lowdef(m,m); en0=lowdef(m,n); w=0; arg=None
    u=np.linspace(0,1,nx)
    for s in np.linspace(0,1,ns):
        de=2*s/(m-1); S=((y-de).clip(0)**2).sum(); tot=m*(1-s)
        V=de**2/4+(de*tot+S)/d; M=1-tot/d; LB=1-min(em0,tot)/m; LA=1-min(en0,tot)/n
        x=(u*np.sqrt(V))[:,None]; e=(u*np.sqrt(V))[None,:]; t2=V-x**2-e**2; ok=t2>=0
        a=np.maximum(M-np.sqrt(m-1)*x,LA)-x**2/M; b=(np.maximum(M-np.sqrt(n-1)*e,LB) if not inf else LB)-e**2/M
        q=np.where(ok,np.where((a>0)&(b>0),(np.sqrt((m+1)*t2.clip(0))+x*e/M)**2/np.where(a*b>0,a*b,1),99),0)
        if q.max()>w: w=q.max(); i=np.unravel_index(q.argmax(),q.shape); arg=(s,u[i[0]],u[i[1]])
    return w,arg
if __name__=='__main__':
    m=int(sys.argv[2])
    N=range(m,60 if m<8 else 40)
    r=[test(m,n)[0] for n in N]; f=[n for n,w in zip(N,r) if w>=1]; ri=[test(m,n,True)[0] for n in range(m,120)]; fi=[n for n,w in zip(range(m,120),ri) if w>=1]
    print(m,'fail n<=',max(f) if f else None,'inf-version fail n<=',max(fi) if fi else None,'w(m,m)=%.3f %s'%test(m,m))
E
time (for m in $(seq 3 30); do OMP_NUM_THREADS=1 timeout 100 python3 -I out/src/scalar2.py $PWD/out/src $m & done | sort -n; wait)
````

### TOOL RESULT  2026-12-25T12:44:04

````
3 fail n<= 59 inf-version fail n<= 119 w(m,m)=300671.864 (np.float64(0.125), np.float64(0.675), np.float64(0.675))
4 fail n<= 18 inf-version fail n<= 22 w(m,m)=728.028 (np.float64(0.275), np.float64(0.15000000000000002), np.float64(0.9500000000000001))
5 fail n<= 15 inf-version fail n<= 19 w(m,m)=8.103 (np.float64(0.0), np.float64(0.42500000000000004), np.float64(0.42500000000000004))
6 fail n<= 14 inf-version fail n<= 16 w(m,m)=4.001 (np.float64(0.0), np.float64(0.375), np.float64(0.375))
7 fail n<= 13 inf-version fail n<= 16 w(m,m)=3.065 (np.float64(0.0), np.float64(0.4), np.float64(0.4))
8 fail n<= 13 inf-version fail n<= 17 w(m,m)=2.472 (np.float64(0.0), np.float64(0.45), np.float64(0.45))
9 fail n<= 13 inf-version fail n<= 15 w(m,m)=1.831 (np.float64(0.0), np.float64(0.42500000000000004), np.float64(0.42500000000000004))
10 fail n<= 13 inf-version fail n<= 15 w(m,m)=1.482 (np.float64(0.0), np.float64(0.375), np.float64(0.375))
11 fail n<= 12 inf-version fail n<= 15 w(m,m)=1.280 (np.float64(0.0), np.float64(0.4), np.float64(0.4))
12 fail n<= 12 inf-version fail n<= 15 w(m,m)=1.114 (np.float64(0.0), np.float64(0.42500000000000004), np.float64(0.42500000000000004))
13 fail n<= None inf-version fail n<= 15 w(m,m)=0.976 (np.float64(0.0), np.float64(0.4), np.float64(0.42500000000000004))
14 fail n<= None inf-version fail n<= 14 w(m,m)=0.871 (np.float64(0.0), np.float64(0.4), np.float64(0.4))
15 fail n<= None inf-version fail n<= None w(m,m)=0.787 (np.float64(0.0), np.float64(0.375), np.float64(0.375))
16 fail n<= None inf-version fail n<= None w(m,m)=0.718 (np.float64(0.0), np.float64(0.35000000000000003), np.float64(0.375))
17 fail n<= None inf-version fail n<= None w(m,m)=0.661 (np.float64(0.0), np.float64(0.35000000000000003), np.float64(0.35000000000000003))
18 fail n<= None inf-version fail n<= None w(m,m)=0.612 (np.float64(0.0), np.float64(0.35000000000000003), np.float64(0.35000000000000003))
19 fail n<= None inf-version fail n<= None w(m,m)=0.570 (np.float64(0.0), np.float64(0.325), np.float64(0.325))
20 fail n<= None inf-version fail n<= None w(m,m)=0.535 (np.float64(0.0), np.float64(0.325), np.float64(0.325))
21 fail n<= None inf-version fail n<= None w(m,m)=0.503 (np.float64(0.0), np.float64(0.325), np.float64(0.325))
22 fail n<= None inf-version fail n<= None w(m,m)=0.475 (np.float64(0.0), np.float64(0.30000000000000004), np.float64(0.30000000000000004))
23 fail n<= None inf-version fail n<= None w(m,m)=0.450 (np.float64(0.0), np.float64(0.30000000000000004), np.float64(0.30000000000000004))
24 fail n<= None inf-version fail n<= None w(m,m)=0.428 (np.float64(0.0), np.float64(0.30000000000000004), np.float64(0.30000000000000004))
25 fail n<= None inf-version fail n<= None w(m,m)=0.408 (np.float64(0.0), np.float64(0.30000000000000004), np.float64(0.30000000000000004))
26 fail n<= None inf-version fail n<= None w(m,m)=0.390 (np.float64(0.0), np.float64(0.275), np.float64(0.275))
27 fail n<= None inf-version fail n<= None w(m,m)=0.373 (np.float64(0.0), np.float64(0.275), np.float64(0.275))
28 fail n<= None inf-version fail n<= None w(m,m)=0.358 (np.float64(0.0), np.float64(0.275), np.float64(0.275))
29 fail n<= None inf-version fail n<= None w(m,m)=0.344 (np.float64(0.0), np.float64(0.275), np.float64(0.275))
30 fail n<= None inf-version fail n<= None w(m,m)=0.331 (np.float64(0.0), np.float64(0.275), np.float64(0.275))

real	0m0.749s
user	0m0.004s
sys	0m0.012s
````

### TOOL CALL Bash  2026-12-25T12:44:52

````
command:
cat >> notes.md <<'E'
## 14:50 KEY SIMPLE CRITERION (crude, no spikes). lambda normalised to mean 1, Delta=(1/d)sum(lam-1)^2, L_A=avg of n lowest, L_B=avg of m lowest.
 CMC holds if (m+1)Delta <= h(x,y):=(1-x)(1-y)+x^2+kappa y^2 for all 0<=x<=1-L_A, 0<=y<=1-L_B, kappa=(m-1)/(n-1).
 Proof: for each t: t a+b/t-2K sqrt(Delta-w), a=1-x-w, b=1-y-w (shift cost (sqrt t xi+eta/sqrt t)^2<=(t+1/t)(xi^2+eta^2)=(t+1/t)w), w>=x^2/(m-1)+y^2/(n-1), K^2=m+1; increasing in w; drop w(x+y)+w^2.
 Corollaries: always enough (m+1)Delta <= L_B(4-L_B)/4 ; for n=m enough (m+1)Delta<=2/3.
 CMC-set convex + same eigenvectors => check only extreme spectra of outer polytope.
E
python3 - <<'E'
s=open('out/src/ext2.cpp').read()
a=s.index('int argU=0'); b=s.index('void ray(')
new=r'''
void eval(vector<Lev>&L){ cnt++; D x1=0,x2=0; for(auto&l:L){x1+=l.c*l.v;x2+=l.c*l.v*l.v;} D mu=x1/d, De=x2/d/mu/mu-1, X=1-low(L,0,n,1e30)/n/mu, Y=1-low(L,0,m,1e30)/m/mu, k=(m-1.0)/(n-1);
  auto h=[&](D y){ D x=min((1-y)/2,X); return (1-x)*(1-y)+x*x+k*y*y;}; D mn=1e9; for(D y:{0.0,Y,1-2*X,(1-X)/(2*k),k>.25?1/(4*k-1):0.0}) mn=min(mn,h(max(0.0,min(Y,y))));
  D res=(m+1)*De/mn; if(res>1+1e-9)bad++; if(res>worstv*0.97){string t; char bf[90]; D lo=L[0].v>1e-9?L[0].v:1; for(auto&l:L){sprintf(bf,"%.4g^%d ",l.v/lo,l.c);t+=bf;} sprintf(bf,"[X %.2f Y %.2f De %.4f h %.3f]",X,Y,De,mn);t+=bf; top_[t]=res; if(res>worstv)worstv=res;} }
'''
open('out/src/ext3.cpp','w').write(s[:a]+new+s[b:])
E
g++ -O2 -march=native -o runs/ext3 out/src/ext3.cpp 2>&1 | grep -i error
python3 - > runs/j6 <<'E'
one=lambda k:','.join(['1']*k)
for m in range(3,16):
    for n in (m,m+1,m+2,m+4,2*m+4,30,100):
        for ks in ([2,m],[2,3,m],[3,m],[3,4,m],[4,m],[3,5,m]):
            if len(set(ks))==len(ks) and max(ks)<=m and m*n<(700 if len(ks)<3 else 120) and n>=m: print(m,n,2,*[one(k) for k in ks])
E
time xargs -P 28 -L1 -a runs/j6 timeout 60 runs/ext3 > runs/m3.log; python3 - <<'E'
import re,collections
b={}
for l in open('/WORK/runs/m3.log'):
    t=l.split(); k=(int(t[0]),int(t[1])); w=float(re.search('worst=([\d.]+)',l)[1])
    if k not in b or w<b[k][0]: b[k]=(w,t[3],l.split('|')[1].strip())
for k in sorted(b): print(k,b[k]) if b[k][0]>.8 or k[1]>=30 else None
print([k for k in sorted(b) if b[k][0]>=1])
E
````

### TOOL CALL Bash  2026-12-25T12:44:53

````
command:
python3 -I /TOOLS/list_issues.py PC-8555 | head -5; date -u
````

### TOOL RESULT  2026-12-25T12:44:54

````
real	0m0.470s
user	0m2.760s
sys	0m0.856s
<stdin>:4: SyntaxWarning: invalid escape sequence '\d'
(3, 3) (1.7143, 'nK=2', '1.714 0^2 1^7 [X 0.57 Y 0.57 De 0.2857 h 0.667]')
(3, 4) (1.3376, 'nK=2', '1.338 0^1 2^9 4^2 [X 0.31 Y 0.38 De 0.2071 h 0.619]')
(3, 5) (1.146, 'nK=2', '1.146 0^2 1^13 [X 0.31 Y 0.62 De 0.1538 h 0.537]')
(3, 7) (0.9047, 'nK=2', '0.905 0^1 1^1 2^10 3^9 [X 0.31 Y 0.56 De 0.1120 h 0.495]')
(3, 10) (0.803, 'nK=2', '0.803 1^18 2^12 [X 0.29 Y 0.29 De 0.1224 h 0.610]')
(3, 30) (0.8202, 'nK=2', '0.820 1^53 2^37 [X 0.29 Y 0.29 De 0.1216 h 0.593]')
(3, 100) (0.826, 'nK=2', '0.826 1^176 2^124 [X 0.29 Y 0.29 De 0.1214 h 0.588]')
(4, 4) (1.2956, 'nK=3', '1.296 1^14 2^1 3^1 [X 0.16 Y 0.16 De 0.1967 h 0.759]')
(4, 5) (1.0944, 'nK=3', '1.094 1^18 2^1 3^1 [X 0.13 Y 0.13 De 0.1720 h 0.786]')
(4, 6) (0.94, 'nK=3', '0.940 1^22 2^1 3^1 [X 0.11 Y 0.11 De 0.1523 h 0.810]')
(4, 30) (0.5003, 'nK=2', '0.500 1^66 1.667^54 [X 0.23 Y 0.23 De 0.0651 h 0.650]')
(4, 100) (0.5033, 'nK=2', '0.503 1^219 1.667^181 [X 0.23 Y 0.23 De 0.0650 h 0.646]')
(5, 5) (1.0824, 'nK=3', '1.082 1^23 2^1 3^1 [X 0.11 Y 0.11 De 0.1480 h 0.820]')
(5, 6) (0.9234, 'nK=3', '0.923 1^28 2^1 3^1 [X 0.09 Y 0.09 De 0.1295 h 0.841]')
(5, 7) (0.8032, 'nK=3', '0.803 1^33 2^1 3^1 [X 0.08 Y 0.08 De 0.1150 h 0.859]')
(5, 30) (0.3529, 'nK=2', '0.353 1^147 2^1 3^2 [X 0.03 Y 0.03 De 0.0552 h 0.938]')
(5, 100) (0.3533, 'nK=2', '0.353 1^264 1.5^236 [X 0.19 Y 0.19 De 0.0408 h 0.693]')
(6, 6) (0.9211, 'nK=3', '0.921 1^30 2^6 [X 0.14 Y 0.14 De 0.1020 h 0.776]')
(6, 7) (0.8262, 'nK=3', '0.826 1^36 2^6 [X 0.12 Y 0.12 De 0.0938 h 0.794]')
(6, 30) (0.3479, 'nK=2', '0.348 1^179 4^1 [X 0.02 Y 0.02 De 0.0481 h 0.968]')
(6, 100) (0.2691, 'nK=2', '0.269 1^312 1.4^288 [X 0.16 Y 0.16 De 0.0281 h 0.731]')
(7, 7) (0.9412, 'nK=3', '0.941 1^42 2^7 [X 0.12 Y 0.12 De 0.0938 h 0.797]')
(7, 8) (0.8503, 'nK=3', '0.850 1^49 2^7 [X 0.11 Y 0.11 De 0.0864 h 0.813]')
(7, 30) (0.3411, 'nK=2', '0.341 1^209 4^1 [X 0.01 Y 0.01 De 0.0415 h 0.972]')
(8, 8) (0.9545, 'nK=3', '0.955 1^56 2^8 [X 0.11 Y 0.11 De 0.0864 h 0.815]')
(8, 9) (0.8688, 'nK=3', '0.869 1^64 2^8 [X 0.10 Y 0.10 De 0.0800 h 0.829]')
(8, 30) (0.336, 'nK=2', '0.336 1^239 4^1 [X 0.01 Y 0.01 De 0.0364 h 0.976]')
(9, 9) (0.9639, 'nK=3', '0.964 1^72 2^9 [X 0.10 Y 0.10 De 0.0800 h 0.830]')
(9, 10) (0.8833, 'nK=3', '0.883 1^81 2^9 [X 0.09 Y 0.09 De 0.0744 h 0.842]')
(9, 11) (0.8143, 'nK=3', '0.814 1^90 2^9 [X 0.08 Y 0.08 De 0.0694 h 0.853]')
(9, 30) (0.332, 'nK=2', '0.332 1^269 4^1 [X 0.01 Y 0.01 De 0.0325 h 0.978]')
(10, 10) (0.9706, 'nK=3', '0.971 1^90 2^10 [X 0.09 Y 0.09 De 0.0744 h 0.843]')
(10, 11) (0.8906, 'nK=3', '0.891 1^109 4^1 [X 0.03 Y 0.03 De 0.0768 h 0.949]')
(10, 12) (0.8298, 'nK=2', '0.830 1^110 2^10 [X 0.08 Y 0.08 De 0.0651 h 0.863]')
(10, 30) (0.3539, 'nK=2', '0.354 1^290 2^10 [X 0.03 Y 0.03 De 0.0302 h 0.938]')
(11, 11) (0.9756, 'nK=2', '0.976 1^110 2^11 [X 0.08 Y 0.08 De 0.0694 h 0.854]')
(11, 12) (0.9047, 'nK=2', '0.905 1^121 2^11 [X 0.08 Y 0.08 De 0.0651 h 0.863]')
(11, 13) (0.8429, 'nK=2', '0.843 1^132 2^11 [X 0.07 Y 0.07 De 0.0612 h 0.872]')
(11, 30) (0.3861, 'nK=2', '0.386 1^319 2^11 [X 0.03 Y 0.03 De 0.0302 h 0.938]')
(12, 12) (0.9795, 'nK=2', '0.979 1^132 2^12 [X 0.08 Y 0.08 De 0.0651 h 0.864]')
(12, 13) (0.9127, 'nK=2', '0.913 1^144 2^12 [X 0.07 Y 0.07 De 0.0612 h 0.872]')
(12, 14) (0.8542, 'nK=2', '0.854 1^156 2^12 [X 0.07 Y 0.07 De 0.0578 h 0.879]')
(12, 30) (0.4182, 'nK=2', '0.418 1^348 2^12 [X 0.03 Y 0.03 De 0.0302 h 0.938]')
(13, 13) (0.9825, 'nK=2', '0.982 1^156 2^13 [X 0.07 Y 0.07 De 0.0612 h 0.872]')
(13, 14) (0.9195, 'nK=2', '0.920 1^169 2^13 [X 0.07 Y 0.07 De 0.0578 h 0.880]')
(13, 15) (0.864, 'nK=2', '0.864 1^182 2^13 [X 0.06 Y 0.06 De 0.0547 h 0.886]')
(13, 30) (0.4504, 'nK=2', '0.450 1^377 2^13 [X 0.03 Y 0.03 De 0.0302 h 0.938]')
(14, 14) (0.9848, 'nK=2', '0.985 1^182 2^14 [X 0.07 Y 0.07 De 0.0578 h 0.880]')
(14, 15) (0.9254, 'nK=2', '0.925 1^196 2^14 [X 0.06 Y 0.06 De 0.0547 h 0.886]')
(14, 16) (0.8725, 'nK=2', '0.8
[... 658 more characters cut ...]
````

### TOOL RESULT  2026-12-25T12:44:55

````
0 issue(s) name PC-8555
Fri Dec 25 12:44:55 UTC 2026
````

### TOOL CALL Bash  2026-12-25T12:45:02

````
command:
export K3=1; ( for p in "4 4" "4 5" "5 5" "3 3" "3 4" "3 5"; do set -- $p
ex=""; [ $1 -ge 4 ] && ex="1,1,1,1"; [ $1 -ge 5 ] && ex="$ex 1,1,1,1,1"
echo "$p 2 1,1 1,1,1 $ex 2,2,1"; echo "$p 2 1,1 1,1,1 $ex 2,2,1 3,2,2 2,1,1";  echo "$p 2 1,1 1,1,1 $ex 2,2,1 3,2,2 3,3,1 3,3,2 2,1,1 3,2,1"; [ $1 -ge 4 ] && echo "$p 2 1,1 1,1,1 $ex 2,2,1 2,2,1,1 2,2,2,1 3,3,1"; done ) > runs/j7; time xargs -P 28 -L1 -a runs/j7 timeout 60 runs/ext3 | sort -n | cut -c1-260
````

### TOOL RESULT  2026-12-25T12:45:02

````
3 3 um=2 nK=3 rays=44 bad=29 worst=1.7143 | 1.714 0^2 1^7 [X 0.57 Y 0.57 De 0.2857 h 0.667]
3 3 um=2 nK=5 rays=85 bad=31 worst=1.7143 | 1.714 0^2 1^7 [X 0.57 Y 0.57 De 0.2857 h 0.667]
3 3 um=2 nK=8 rays=163 bad=46 worst=1.4382 | 1.438 1^8 3^1 [X 0.18 Y 0.18 De 0.2645 h 0.736] | 1.438 1^2 15^7 [X 0.52 Y 0.52 De 0.2397 h 0.667] | 0.727 0^1 1^8 [X 0.25 Y 0.25 De 0.1250 h 0.688]
3 4 um=2 nK=3 rays=86 bad=30 worst=1.3333 | 1.333 0^2 1^10 [X 0.40 Y 0.60 De 0.2000 h 0.600]
3 4 um=2 nK=5 rays=196 bad=12 worst=1.3333 | 1.333 0^2 1^10 [X 0.40 Y 0.60 De 0.2000 h 0.600]
3 4 um=2 nK=8 rays=379 bad=17 worst=1.1681 | 1.168 1^11 3^1 [X 0.14 Y 0.14 De 0.2245 h 0.769] | 1.147 1^10 1.333^1 3^1 [X 0.16 Y 0.16 De 0.2136 h 0.745] | 0.537 0^1 1^11 [X 0.18 Y 0.27 De 0.0909 h 0.678]
3 5 um=2 nK=3 rays=128 bad=1 worst=1.1460 | 1.146 0^2 1^13 [X 0.31 Y 0.62 De 0.1538 h 0.537]
3 5 um=2 nK=5 rays=307 bad=1 worst=1.1460 | 1.146 0^2 1^13 [X 0.31 Y 0.62 De 0.1538 h 0.537]
3 5 um=2 nK=8 rays=595 bad=0 worst=0.9697 | 0.970 1^14 3^1 [X 0.12 Y 0.12 De 0.1938 h 0.799] | 0.964 1^13 1.333^1 3^1 [X 0.13 Y 0.13 De 0.1871 h 0.776] | 0.961 1^2 15^13 [X 0.28 Y 0.57 De 0.1313 h 0.547]
4 4 um=2 nK=4 rays=296 bad=12 worst=1.1499 | 1.150 1^14 1.5^1 3^1 [X 0.14 Y 0.14 De 0.1804 h 0.785] | 1.150 1^14 2.5^2 [X 0.16 Y 0.16 De 0.1745 h 0.759] | 1.136 1^15 3^1 [X 0.11 Y 0.11 De 0.1852 h 0.815]
4 4 um=2 nK=6 rays=540 bad=11 worst=1.1499 | 1.150 1^14 1.5^1 3^1 [X 0.14 Y 0.14 De 0.1804 h 0.785] | 1.136 1^15 3^1 [X 0.11 Y 0.11 De 0.1852 h 0.815] | 1.071 0^2 1^14 [X 0.43 Y 0.43 De 0.1429 h 0.667]
4 4 um=2 nK=7 rays=817 bad=16 worst=1.1496 | 1.150 1^14 2.5^2 [X 0.16 Y 0.16 De 0.1745 h 0.759] | 1.136 1^15 3^1 [X 0.11 Y 0.11 De 0.1852 h 0.815] | 1.130 1^14 1.333^1 3^1 [X 0.13 Y 0.13 De 0.1795 h 0.794]
4 4 um=2 nK=9 rays=830 bad=14 worst=1.1364 | 1.136 1^15 3^1 [X 0.11 Y 0.11 De 0.1852 h 0.815] | 1.130 1^14 1.333^1 3^1 [X 0.13 Y 0.13 De 0.1795 h 0.794] | 1.114 1^13 1.167^2 3^1 [X 0.13 Y 0.13 De 0.1769 h 0.794]
4 5 um=2 nK=4 rays=560 bad=0 worst=0.9741 | 0.974 1^18 2.5^2 [X 0.13 Y 0.13 De 0.1531 h 0.786] | 0.958 1^18 1.5^1 3^1 [X 0.11 Y 0.11 De 0.1556 h 0.812] | 0.934 1^19 3^1 [X 0.09 Y 0.09 De 0.1570 h 0.841]
4 5 um=2 nK=6 rays=952 bad=0 worst=0.9582 | 0.958 1^18 1.5^1 3^1 [X 0.11 Y 0.11 De 0.1556 h 0.812] | 0.934 1^19 3^1 [X 0.09 Y 0.09 De 0.1570 h 0.841] | 0.887 0^2 1^18 [X 0.33 Y 0.44 De 0.1111 h 0.627]
4 5 um=2 nK=7 rays=1453 bad=0 worst=0.9741 | 0.974 1^18 2.5^2 [X 0.13 Y 0.13 De 0.1531 h 0.786] | 0.934 1^19 3^1 [X 0.09 Y 0.09 De 0.1570 h 0.841] | 0.887 0^2 1^18 [X 0.33 Y 0.44 De 0.1111 h 0.627]
4 5 um=2 nK=9 rays=1330 bad=0 worst=0.9374 | 0.937 1^18 1.333^1 3^1 [X 0.10 Y 0.10 De 0.1539 h 0.821] | 0.934 1^19 3^1 [X 0.09 Y 0.09 De 0.1570 h 0.841] | 0.924 1^17 1.167^2 3^1 [X 0.10 Y 0.10 De 0.1517 h 0.821]
5 5 um=2 nK=10 rays=2498 bad=0 worst=0.9184 | 0.918 1^23 1.333^1 3^1 [X 0.09 Y 0.09 De 0.1303 h 0.851] | 0.910 1^24 3^1 [X 0.07 Y 0.07 De 0.1317 h 0.868] | 0.905 1^22 1.167^2 3^1 [X 0.09 Y 0.09 De 0.1284 h 0.851]
5 5 um=2 nK=5 rays=1575 bad=0 worst=0.9658 | 0.966 1^23 2.5^2 [X 0.11 Y 0.11 De 0.1320 h 0.820] | 0.941 1^23 1.5^1 3^1 [X 0.09 Y 0.09 De 0.1322 h 0.843] | 0.910 1^24 3^1 [X 0.07 Y 0.07 De 0.1317 h 0.868]
5 5 um=2 nK=7 rays=1909 bad=0 worst=0.9412 | 0.941 1^23 1.5^1 3^1 [X 0.09 Y 0.09 De 0.1322 h 0.843] | 0.910 1^24 3^1 [X 0.07 Y 0.07 De 0.1317 h 0.868] | 0.783 0^2 1^23 [X 0.35 Y 0.35 De 0.0870 h 0.667]
5 5 um=2 nK=8 rays=2821 bad=0 worst=0.9658 | 0.966 1^23 2.5^2 [X 0.11 Y 0.11 De 0.1320 h 0.820] | 0.910 1^24 3^1 [X 0.07 Y 0.07 De 0.1317 h 0.868] | 0.783 0^2 1^23 [X 0.35 Y 0.35 De 0.0870 h 0.667]

real	0m0.044s
user	0m0.104s
sys	0m0.071s
````

### TOOL CALL Bash  2026-12-25T12:45:23

````
command:
cat >> notes.md <<'E'
- (time now 12:50 UTC real; earlier times in this file are guesses, ignore) ext3.cpp = simple criterion: all pairs pass except (3,3),(3,4),(4,4) once extra v's (2,2,1),(3,2,2),(2,1,1).. are added. 
- Spike lemma: state prop to 1+m|phi><phi| passes CMC for all n>=m (W>=-(tU_A+U_B/t), U<=1). So split lam=min(lam,g)+spikes, Y=min(lam,g)-(sum spikes)/m must pass. ext4.cpp tests.
E
python3 - <<'E'
s=open('out/src/ext3.cpp').read()
a=s.index('void eval('); b=s.index('void ray(')
new=r'''
void eval(vector<Lev>&L){ cnt++; vector<D> gs; for(auto&l:L)gs.push_back(l.v); int q=gs.size(); for(int i=0;i+1<q;i++)for(int j=1;j<6;j++)gs.push_back(gs[i]+(gs[i+1]-gs[i])*j/6);
  D best=1e9,bg=0,bX=0,bY=0,k=(m-1.0)/(n-1);
  for(D g:gs){ D s=0,x1=0,x2=0; for(auto&l:L){D x=min(l.v,g);x1+=l.c*x;x2+=l.c*x*x;s+=l.c*(l.v-x);} D mu=x1/d,V=x2/d-mu*mu,sh=s/m,M=mu-sh; if(L[0].v<sh-1e-12)continue; if(V<1e-12){best=0;bg=g;break;} if(M<=0)continue;
   D De=V/M/M,X=1-(low(L,0,n,g)/n-sh)/M,Y=1-(low(L,0,m,g)/m-sh)/M;
   auto h=[&](D y){ D x=min((1-y)/2,X); return (1-x)*(1-y)+x*x+k*y*y;}; D mn=1e9; for(D y:{0.0,Y,1-2*X,(1-X)/(2*k),k>.25?1/(4*k-1):0.0}) mn=min(mn,h(max(0.0,min(Y,y))));
   D r=(m+1)*De/mn; if(r<best)best=r,bg=g,bX=X,bY=Y;}
  D res=best; if(res>1+1e-9)bad++; if(res>worstv*0.9){string t; char bf[90]; D lo=L[0].v>1e-9?L[0].v:1; for(auto&l:L){sprintf(bf,"%.4g^%d ",l.v/lo,l.c);t+=bf;} sprintf(bf,"[g %.2f X %.2f Y %.2f]",bg/lo,bX,bY);t+=bf; top_[t]=res; if(res>worstv)worstv=res;} }
'''
s=s[:a]+new+s[b:]; s=s.replace("s++<3","s++<8").replace('printf(" | %.3f','printf("\\n    %.3f')
open('out/src/ext4.cpp','w').write(s)
E
g++ -O2 -march=native -o runs/ext4 out/src/ext4.cpp 2>&1 | grep -i error
grep -E "^(4 4|3 3|3 4) .*(3,3,2|2,2,2,1)" runs/j7 | while read l; do runs/ext4 $l; done
````

### TOOL RESULT  2026-12-25T12:45:24

````
4 4 um=2 nK=9 rays=252 bad=0 worst=0.9158
    0.916 1^2 15^14 [g 15.00 X 0.40 Y 0.40]
    0.888 0^1 1^1 6^14 [g 6.00 X 0.39 Y 0.39]
    0.833 1^8 2^8 [g 2.00 X 0.33 Y 0.33]
    0.796 1^4 2.727^12 [g 2.73 X 0.56 Y 0.56]
    0.781 0^1 6^14 11^1 [g 11.00 X 0.24 Y 0.24]
    0.765 0^1 5^2 10^13 [g 10.00 X 0.43 Y 0.43]
    0.765 0^1 2^2 4^13 [g 4.00 X 0.43 Y 0.43]
    0.765 0^1 1^2 2^13 [g 2.00 X 0.43 Y 0.43]
4 4 um=2 nK=7 rays=308 bad=3 worst=1.0714
    1.071 0^2 1^14 [g 1.00 X 0.43 Y 0.43]
    1.007 0^1 6^13 11^2 [g 11.00 X 0.28 Y 0.28]
    1.007 0^1 12^13 22^2 [g 22.00 X 0.28 Y 0.28]
3 3 um=2 nK=8 rays=78 bad=18 worst=1.4380
    1.438 1^2 15^7 [g 15.00 X 0.52 Y 0.52]
    1.389 0^1 1^1 6^7 [g 6.00 X 0.51 Y 0.51]
    1.170 0^1 6^7 11^1 [g 11.00 X 0.32 Y 0.32]
    1.163 0^1 5^2 10^6 [g 10.00 X 0.57 Y 0.57]
    1.163 0^1 2^2 4^6 [g 4.00 X 0.57 Y 0.57]
    1.163 0^1 1^2 2^6 [g 2.00 X 0.57 Y 0.57]
    1.151 1^4 2.727^5 [g 2.73 X 0.49 Y 0.49]
    1.070 0^1 8^3 13^5 [g 13.00 X 0.46 Y 0.46]
3 4 um=2 nK=8 rays=147 bad=2 worst=1.1294
    1.129 1^2 15^10 [g 15.00 X 0.37 Y 0.55]
    1.092 0^1 1^1 6^10 [g 6.00 X 0.36 Y 0.54]
    0.952 1^4 2.727^8 [g 2.73 X 0.54 Y 0.54]
    0.933 0^1 5^2 10^9 [g 10.00 X 0.40 Y 0.60]
    0.933 0^1 2^2 4^9 [g 4.00 X 0.40 Y 0.60]
    0.933 0^1 1^2 2^9 [g 2.00 X 0.40 Y 0.60]
    0.904 0^1 6^10 11^1 [g 11.00 X 0.24 Y 0.32]
    0.866 0^1 8^3 13^8 [g 13.00 X 0.44 Y 0.50]
````

### TOOL CALL Bash  2026-12-25T12:46:17

````
command:
cat >> notes.md <<'E'
- NOTE: ext*.cpp needs env K3=1 for 3-tight rays, and with >3 constraints the ray list is INCOMPLETE. For final check of small pairs use exact double description.
- 3x3 refinement: third moment gives U<=1-z/(m+2), z=sqrt(m/(m-1))|omega'|_F, TrP<=m+1-m z/(m+2). Use H: (1-x-w)(1-y-w)>=K^2(Delta-w), w=(x^2/zA^2+y^2/zB^2)/2, K^2=4-0.6max(zA,zB).
E
cat > runs/t33.py <<'E'
import numpy as np
for c in (0,.6):
  for X in (.3,.4,.487,.52,.6,1):
    g=np.linspace(0,X,41); z=np.linspace(.02,1,50); best=9
    for zA in z:
        for zB in z[z<=zA]:
            x=g[:,None];y=g[None]; w=(x**2/zA**2+y**2/zB**2)/2; K=4-c*zA; a=1-x-w;b=1-y-w
            D=np.where((a>0)&(b>0),a*b/K+w,w); i=D.argmin()
            if D.flat[i]<best: best=D.flat[i]; arg=(zA,zB,g[i//41],g[i%41])
    print(c,X,best,arg)
E
OMP_NUM_THREADS=1 python3 -I runs/t33.py
````

### TOOL RESULT  2026-12-25T12:46:18

````
0 0.3 0.18061650015625 (np.float64(1.0), np.float64(1.0), np.float64(0.255), np.float64(0.255))
0 0.4 0.18062675062499997 (np.float64(1.0), np.float64(1.0), np.float64(0.25), np.float64(0.26))
0 0.487 0.18061477856496072 (np.float64(1.0), np.float64(1.0), np.float64(0.255675), np.float64(0.255675))
0 0.52 0.18063044 (np.float64(1.0), np.float64(1.0), np.float64(0.26), np.float64(0.26))
0 0.6 0.18061650015625 (np.float64(1.0), np.float64(1.0), np.float64(0.255), np.float64(0.255))
0 1 0.1806640625 (np.float64(1.0), np.float64(1.0), np.float64(0.25), np.float64(0.25))
0.6 0.3 0.19932508181295955 (np.float64(1.0), np.float64(1.0), np.float64(0.2925), np.float64(0.2925))
0.6 0.4 0.19932082647058824 (np.float64(1.0), np.float64(1.0), np.float64(0.29), np.float64(0.29))
0.6 0.487 0.19932366668679577 (np.float64(1.0), np.float64(1.0), np.float64(0.2922), np.float64(0.2922))
0.6 0.52 0.19933944873595588 (np.float64(1.0), np.float64(1.0), np.float64(0.28600000000000003), np.float64(0.29900000000000004))
0.6 0.6 0.19934420960477942 (np.float64(1.0), np.float64(1.0), np.float64(0.285), np.float64(0.3))
0.6 1 0.1993860581341912 (np.float64(1.0), np.float64(1.0), np.float64(0.275), np.float64(0.30000000000000004))
````

### TOOL CALL Bash  2026-12-25T12:46:52

````
command:
cat >> notes.md <<'E'
- 3x3: threshold Delta<=0.1993 suffices (z refinement, all x,y,z). reduces to x=y=z sqrt(w): (1-r^2-zr)^2>=(4-.6z)(Delta-r^2), r=sqrt w. After spike split, critical APPT 1^4 2.71^5 has 0.190. good.
- generator enumeration: {x>=0, k constraints}: extreme rays support<=k+1, incremental double description, prune by support. Exact ints.
E
cat > out/src/scalar4.py <<'E'
import numpy as np, sys
sys.path.insert(0,sys.argv[1]); from scalar import maj,lowdef
def hmin(X,Y,k):
    def h(y): 
        x=np.minimum((1-y)/2,X); return (1-x)*(1-y)+x*x+k*y*y
    c=[0*Y,Y,1-2*X]+([(1-X)/(2*k)] if k>0 else [])+([0*Y+1/(4*k-1)] if k>.25 else [])
    return np.min([h(np.clip(y,0,Y)) for y in c],axis=0)
def test(m,n,inf=False,ns=161,nm=61):
    y=maj(m); d=m*n; em0=lowdef(m,m); en0=lowdef(m,n)
    s=np.linspace(0,1,ns)[:,None]; de=2*s/(m-1); tot=m*(1-s); S=((y[None]-de).clip(0)**2).sum(1)[:,None]
    M=1-tot/d+np.linspace(0,1,nm)[None]*(de+2*tot/d)
    De=((S+de*tot)/d+(1+de-M)*(M-1))/M**2
    X=np.clip(1-(1-np.minimum(en0,tot)/n)/M,0,1); Y=np.clip(1-(1-np.minimum(em0,tot)/m)/M,0,1)
    q=(m+1)*De/hmin(X,Y,0 if inf else (m-1)/(n-1)); i=np.unravel_index(q.argmax(),q.shape)
    return q.max(),float(s[i[0],0]),i[1]/(nm-1)
if __name__=='__main__':
    tt=0
    for m in range(3,31):
        N=range(m,400 if m<5 else 60)
        f=[n for n in N if test(m,n)[0]>=1]; fi=[n for n in N if test(m,n,True)[0]>=1]; tt+=len(f)
        print(m,'fail',(min(f),max(f),len(f)) if f else None,'inf fail',max(fi) if fi else None,'w(m,m)=%.3f %.2f %.2f'%test(m,m),'inf(m,m)=%.3f'%test(m,m,True)[0], 'large %.3f'%test(m,N[-1],True)[0])
    print(tt)
E
OMP_NUM_THREADS=4 python3 -I out/src/scalar4.py $PWD/out/src
````

### TOOL RESULT  2026-12-25T12:46:56

````
3 fail (3, 19, 17) inf fail 22 w(m,m)=6.000 0.00 0.00 inf(m,m)=9.143 large 0.831
4 fail (4, 18, 15) inf fail 22 w(m,m)=3.750 0.00 0.00 inf(m,m)=6.360 large 0.510
5 fail (5, 15, 11) inf fail 19 w(m,m)=2.672 0.00 0.00 inf(m,m)=4.153 large 0.402
6 fail (6, 13, 8) inf fail 16 w(m,m)=2.100 0.00 0.00 inf(m,m)=2.830 large 0.327
7 fail (7, 13, 7) inf fail 16 w(m,m)=1.728 0.00 0.07 inf(m,m)=2.404 large 0.308
8 fail (8, 12, 5) inf fail 16 w(m,m)=1.483 0.00 0.10 inf(m,m)=2.106 large 0.296
9 fail (9, 12, 4) inf fail 15 w(m,m)=1.300 0.00 0.13 inf(m,m)=1.714 large 0.270
10 fail (10, 11, 2) inf fail 14 w(m,m)=1.163 0.00 0.17 inf(m,m)=1.454 large 0.251
11 fail (11, 11, 1) inf fail 14 w(m,m)=1.052 0.00 0.20 inf(m,m)=1.325 large 0.246
12 fail None inf fail 14 w(m,m)=0.964 0.00 0.22 inf(m,m)=1.221 large 0.242
13 fail None inf fail 14 w(m,m)=0.889 0.00 0.23 inf(m,m)=1.108 large 0.235
14 fail None inf fail None w(m,m)=0.827 0.00 0.25 inf(m,m)=0.999 large 0.226
15 fail None inf fail None w(m,m)=0.772 0.00 0.28 inf(m,m)=0.909 large 0.220
16 fail None inf fail None w(m,m)=0.726 0.00 0.28 inf(m,m)=0.856 large 0.221
17 fail None inf fail None w(m,m)=0.685 0.00 0.30 inf(m,m)=0.809 large 0.222
18 fail None inf fail None w(m,m)=0.649 0.00 0.30 inf(m,m)=0.768 large 0.223
19 fail None inf fail None w(m,m)=0.614 0.00 0.33 inf(m,m)=0.714 large 0.219
20 fail None inf fail None w(m,m)=0.582 0.00 0.35 inf(m,m)=0.667 large 0.215
21 fail None inf fail None w(m,m)=0.553 0.00 0.35 inf(m,m)=0.624 large 0.212
22 fail None inf fail None w(m,m)=0.530 0.00 0.37 inf(m,m)=0.599 large 0.213
23 fail None inf fail None w(m,m)=0.509 0.00 0.37 inf(m,m)=0.575 large 0.214
24 fail None inf fail None w(m,m)=0.489 0.00 0.37 inf(m,m)=0.553 large 0.215
25 fail None inf fail None w(m,m)=0.470 0.00 0.38 inf(m,m)=0.528 large 0.214
26 fail None inf fail None w(m,m)=0.450 0.00 0.38 inf(m,m)=0.502 large 0.212
27 fail None inf fail None w(m,m)=0.432 0.00 0.40 inf(m,m)=0.477 large 0.210
28 fail None inf fail None w(m,m)=0.415 0.00 0.40 inf(m,m)=0.455 large 0.209
29 fail None inf fail None w(m,m)=0.402 0.00 0.40 inf(m,m)=0.441 large 0.209
30 fail None inf fail None w(m,m)=0.390 0.00 0.40 inf(m,m)=0.428 large 0.210
70
````

### TOOL CALL Bash  2026-12-25T12:47:51

````
command:
cat >> notes.md <<'E'
## ANALYTIC PART (nu=1,mu=1+delta,s=(m-1)delta/2, u=mean-1)
 z_i=p_i+r_i: Z(j_k)<=k => sum z^2 <= S_m := 5 (m=3), 5.5+sum_{k=3}^{m-2} 2/(2k+1) (m>=4). E<=S_m+2m s(1-s)/(m-1).
 e_m = min(k if m<=j_{k+1} else mk/j_{k+1}), L0=1-e_m/m, L=max(s,L0) (avg of m lowest). Condition M^2 h0 = LM-L^2/4:
 (u>=0) L-L^2/4-((2s(m+1)/(m-1)-L)_+)^2/(4(m+1)) >= (m+1)/(mn)*(S_m+m/(2(m-1))) ; (u<0) L-L^2/4-L(1-s)/n >= same. Holds m>=15 all n>=m, else n>=N0(m).
E
cat > runs/n0.py <<'E'
from fractions import Fraction as F
def j(k): return k*(k-1)//2
def S(m): return F(5) if m==3 else F(11,2)+sum(F(2,2*k+1) for k in range(3,m-1))
def L0(m):
    e=min(F(k) if m<=j(k+1) else F(m*k,j(k+1)) for k in range(2,m+1)); return 1-e/m
def ok(m,n):
    R=F(m+1,m*n)*(S(m)+F(m,2*(m-1))); l=L0(m)
    f=lambda L,s: L-L*L/4-max(0,2*s*F(m+1,m-1)-L)**2/(4*(m+1))
    g=lambda L,s: L-L*L/4-L*(1-s)/n
    return min(f(l,F(0)),f(l,l),f(F(1),F(1)),g(l,F(0)),g(l,l),g(F(1),F(1)))>=R
tot=0
for m in range(3,31):
    n=m
    while not ok(m,n): n+=1
    tot+=n-m; print(m,n,float(L0(m)),float(S(m)),end=' | ')
print(tot)
E
python3 -I runs/n0.py
````

### TOOL RESULT  2026-12-25T12:47:51

````
3 41 0.3333333333333333 5.0 | 4 28 0.3333333333333333 5.5 | 5 24 0.4 5.785714285714286 | 6 19 0.5 6.007936507936508 | 7 19 0.5 6.18975468975469 | 8 19 0.5 6.343600843600844 | 9 18 0.5555555555555556 6.476934176934177 | 10 17 0.6 6.5945812357577065 | 11 17 0.6 6.699844393652443 | 12 17 0.6 6.795082488890539 | 13 17 0.6153846153846154 6.8820390106296685 | 14 17 0.6428571428571429 6.962039010629669 | 15 16 0.6666666666666666 7.036113084703743 | 16 16 0.6666666666666666 7.105078601945122 | 17 17 0.6666666666666666 7.16959473097738 | 18 18 0.6666666666666666 7.2302007915834405 | 19 19 0.6842105263157895 7.287343648726298 | 20 20 0.7 7.341397702780352 | 21 21 0.7142857142857143 7.392679754062403 | 22 22 0.7142857142857143 7.441460241867281 | 23 23 0.7142857142857143 7.487971869774258 | 24 24 0.7142857142857143 7.532416314218703 | 25 25 0.72 7.574969505708064 | 26 26 0.7307692307692307 7.615785832238677 | 27 27 0.7407407407407407 7.6550015185131866 | 28 28 0.75 7.69273736756979 | 29 29 0.75 7.729101003933427 | 30 30 0.75 7.764188723231672 | 152
````

### TOOL CALL Bash  2026-12-25T12:48:08

````
command:
cat >> notes.md <<'E'
- runs/n0.py: finite list = 152 pairs: n<N0(m), N0: 3:41 4:28 5:24 6:19 7:19 8:19 9:18 10-14:17 15:16, m>=16: none (all n>=m analytic, L0>=2/3). Enumerate these exactly.
E
python3 - > runs/j8 <<'E'
N0={3:41,4:28,5:24,6:19,7:19,8:19,9:18,10:17,11:17,12:17,13:17,14:17,15:16}
one=lambda k:','.join(['1']*k)
for m in N0:
    for n in range(m,N0[m]):
        for ks in ([2,m],[3,m],[4,m],[2,3,m]):
            if len(set(ks))==len(ks) and max(ks)<=m and (len(ks)<3 or m*n<=50): print(m,n,2,*[one(k) for k in ks])
E
time xargs -P 28 -L1 -a runs/j8 timeout 60 runs/ext3 > runs/m8.log; python3 - <<'E'
import re,collections
b=collections.defaultdict(list)
L=open('runs/j8').read().split('\n')
for l in open('runs/m8.log'):
    t=l.split(); w=float(re.search(r'worst=([\d.]+)',l)[1]); r=int(re.search(r'rays=(\d+)',l)[1]); b[int(t[0]),int(t[1])].append((w,t[3],r))
print(len(b)); 
for k in sorted(b):
    v=b[k]; 
    if min(v)[0]>.9: print(k,sorted(v)[:3])
print('all max',max(min(v)[0] for k,v in b.items() if min(v)[0]<1), [k for k in b if min(b[k])[0]>=1])
E
````

### TOOL RESULT  2026-12-25T12:48:09

````
real	0m0.594s
user	0m1.543s
sys	0m1.076s
152
(3, 3) [(1.7143, 'nK=2', 33)]
(3, 4) [(1.3376, 'nK=2', 63)]
(3, 5) [(1.146, 'nK=2', 93)]
(3, 6) [(1.0079, 'nK=2', 123)]
(3, 7) [(0.9047, 'nK=2', 153)]
(4, 4) [(1.2956, 'nK=3', 172), (1.9444, 'nK=2', 103), (2.4635, 'nK=2', 101)]
(4, 5) [(1.0944, 'nK=3', 272), (1.6822, 'nK=2', 159), (2.0565, 'nK=2', 189)]
(4, 6) [(0.94, 'nK=3', 372), (1.4628, 'nK=2', 215), (1.753, 'nK=2', 277)]
(5, 5) [(1.0824, 'nK=3', 386), (1.7778, 'nK=2', 281), (2.0156, 'nK=2', 292)]
(5, 6) [(0.9234, 'nK=3', 531), (1.5556, 'nK=2', 381), (1.7092, 'nK=2', 522)]
(5, 11) [(0.9216, 'nK=2', 881), (0.96, 'nK=2', 1672), (1.7011, 'nK=2', 1956)]
(6, 6) [(0.9211, 'nK=3', 790), (1.6781, 'nK=2', 762), (2.0263, 'nK=2', 529)]
(6, 9) [(1.1393, 'nK=2', 1860), (1.4402, 'nK=2', 961), (2.0177, 'nK=2', 1985)]
(6, 10) [(1.0285, 'nK=2', 2226), (1.3096, 'nK=2', 1105), (1.823, 'nK=2', 2417)]
(6, 11) [(0.9372, 'nK=2', 2592), (1.2, 'nK=2', 1249), (1.6621, 'nK=2', 2849)]
(7, 7) [(0.9412, 'nK=3', 1320), (1.4287, 'nK=2', 1476), (1.8824, 'nK=2', 985)]
(7, 8) [(1.2561, 'nK=2', 1994), (1.6833, 'nK=2', 1195), (2.2238, 'nK=2', 2169)]
(7, 9) [(1.1203, 'nK=2', 2512), (1.5192, 'nK=2', 1405), (1.9855, 'nK=2', 2792)]
(7, 10) [(1.0108, 'nK=2', 3030), (1.3827, 'nK=2', 1615), (1.7927, 'nK=2', 3415)]
(7, 11) [(0.9207, 'nK=2', 3548), (1.2678, 'nK=2', 1825), (1.6337, 'nK=2', 4038)]
(8, 8) [(1.2404, 'nK=2', 2674), (2.0455, 'nK=2', 1523), (2.1977, 'nK=2', 2757)]
(8, 9) [(1.1058, 'nK=2', 3386), (1.8462, 'nK=2', 1795), (1.9609, 'nK=2', 3589)]
(8, 10) [(0.9974, 'nK=2', 4098), (1.6801, 'nK=2', 2067), (1.7696, 'nK=2', 4421)]
(8, 11) [(0.9082, 'nK=2', 4810), (1.5403, 'nK=2', 2339), (1.6121, 'nK=2', 5253)]
(9, 9) [(1.0944, 'nK=2', 4228), (1.9277, 'nK=2', 2385), (1.9415, 'nK=2', 4628)]
(9, 10) [(0.9868, 'nK=2', 5146), (1.7515, 'nK=2', 5699), (1.7557, 'nK=2', 2745)]
(10, 10) [(0.9783, 'nK=2', 6498), (1.7368, 'nK=2', 7411), (2.049, 'nK=2', 3325)]
(11, 11) [(0.9756, 'nK=2', 9220), (1.5702, 'nK=2', 11549), (1.9512, 'nK=2', 4721)]
(11, 12) [(0.9047, 'nK=2', 10650), (1.441, 'nK=2', 14321), (1.8019, 'nK=2', 5271)]
(12, 12) [(0.9795, 'nK=2', 12906), (1.4322, 'nK=2', 16713), (2.0479, 'nK=2', 6175)]
(12, 13) [(0.9127, 'nK=2', 14646), (1.3231, 'nK=2', 20073), (1.9015, 'nK=2', 6823)]
(13, 13) [(0.9825, 'nK=2', 17124), (1.3161, 'nK=2', 23593), (1.9649, 'nK=2', 8233)]
(13, 14) [(0.9195, 'nK=2', 19178), (1.2229, 'nK=2', 27623), (1.8337, 'nK=2', 9013)]
(14, 14) [(0.9848, 'nK=2', 22570), (1.2172, 'nK=2', 31751), (2.0455, 'nK=2', 10313)]
(14, 15) [(0.9254, 'nK=2', 24992), (1.1366, 'nK=2', 36483), (1.9169, 'nK=2', 11209)]
(15, 15) [(0.9868, 'nK=2', 28612), (1.132, 'nK=2', 42077), (1.9736, 'nK=2', 13161)]
all max 0.9974 [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (5, 5), (6, 9), (6, 10), (7, 8), (7, 9), (7, 10), (8, 8), (8, 9), (9, 9)]
````

### TOOL CALL Bash  2026-12-25T12:48:27

````
command:
cat > out/src/special.py <<'E'
import sys, itertools
from fractions import Fraction as F
from math import gcd
def gvec(v,d):
    mu=[a*a for a in v]
    for a,b in itertools.combinations(v,2): mu+=[a*b,-a*b]
    mu=sorted(mu+[0]*(d-len(mu))); g=[0]
    for x in mu: g.append(g[-1]+x)
    return g            # g[i] = value on top-i indicator
def rays(d,vs):
    R={((i,1),) for i in range(1,d+1)}
    for k,v in enumerate(vs,1):
        g=gvec(v,d); val={r:sum(g[i]*c for i,c in r) for r in R}
        P=[r for r in R if val[r]>0];Z=[r for r in R if val[r]==0];N=[r for r in R if val[r]<0]; new=set(P+Z)
        for p in P:
            sp={i for i,_ in p}
            for q in N:
                if len(sp|{i for i,_ in q})>k+1: continue
                e={}
                for i,c in p: e[i]=e.get(i,0)-val[q]*c
                for i,c in q: e[i]=e.get(i,0)+val[p]*c
                t=0
                for c in e.values(): t=gcd(t,c)
                new.add(tuple(sorted((i,c//t) for i,c in e.items())))
        R=new
    return R
def spec(d,r):
    lam=[0]*d
    for i,c in r:
        for j in range(i): lam[j]+=c
    return lam     # decreasing
def hmin(X,Y,k):
    def h(y): x=min((1-y)/2,X); return (1-x)*(1-y)+x*x+k*y*y
    c=[F(0),Y,1-2*X,(1-X)/(2*k)]+([1/(4*k-1)] if k>F(1,4) else [])
    return min(h(min(Y,max(F(0),y))) for y in c)
def quality(m,n,lam,thr=None):
    d=m*n; best=F(10**6); lv=sorted(set(lam)); gs=lv+[a+(b-a)*F(i,6) for a,b in zip(lv,lv[1:]) for i in range(1,6)]
    for g in gs:
        X=[min(x,g) for x in lam]; sh=F(sum(lam)-sum(X))/m; Y=[x-sh for x in X]
        if Y[-1]<0: continue
        T=sum(Y)
        if T==0:
            if all(y==0 for y in Y): return F(0),g
            continue
        M=F(T)/d; De=sum(y*y for y in Y)/d/M**2-1
        if thr: q=De/thr
        else: q=(m+1)*De/hmin(1-F(sum(Y[-n:]))/n/M,1-F(sum(Y[-m:]))/m/M,F(m-1,n-1))
        if q<best: best=q;bg=g
    return best,bg
if __name__=='__main__':
    m,n=int(sys.argv[1]),int(sys.argv[2]); thr=F(sys.argv[3]) if sys.argv[3]!='0' else None
    vs=[tuple(map(int,s.split(','))) for s in sys.argv[4:]]; R=rays(m*n,vs)
    o=sorted(((quality(m,n,spec(m*n,r),thr),spec(m*n,r)) for r in R),key=lambda z:-z[0][0])
    print(m,n,'rays',len(R),'bad',sum(z[0][0]>1 for z in o))
    for z in o[:4]: l=z[1][-1] or 1; print('   %.4f g=%.3f'%(z[0][0],z[0][1]/l),' '.join('%.3g'%(x/l) for x in z[1]))
E
cat > runs/j9 <<'E'
3 3 199/1000 1,1 1,1,1 2,2,1 3,2,2 2,1,1 3,3,1
3 3 199/1000 1,1 1,1,1 2,2,1 3,2,2 2,1,1 3,3,1 3,3,2 3,2,1
3 4 0 1,1 1,1,1 2,2,1 3,3,1 3,2,2
3 4 0 1,1 1,1,1 2,2,1 4,4,1 2,1,1
3 5 0 1,1 1,1,1 2,2,1 3,3,1
3 5 0 1,1 1,1,1 2,2,1
3 6 0 1,1 1,1,1
3 6 0 1,1 1,1,1 2,2,1
4 4 0 1,1 1,1,1 1,1,1,1 2,2,1
4 4 0 1,1 1,1,1 1,1,1,1 3,3,1
4 4 0 1,1 1,1,1 1,1,1,1
4 5 0 1,1 1,1,1 1,1,1,1
5 5 0 1,1 1,1,1 1,1,1,1,1
E
xargs -P 13 -L1 -a runs/j9 sh -c 'timeout 100 python3 -I out/src/special.py "$@" > runs/sp_$(echo $@|tr " /," "___").log 2>&1' _ ; for f in runs/sp_*; do echo "# $f"; cut -c1-150 $f; done
````

### TOOL RESULT  2026-12-25T12:50:07

````
# runs/sp_3_3_199_1000_1_1_1_1_1_2_2_1_3_2_2_2_1_1_3_3_1.log
# runs/sp_3_3_199_1000_1_1_1_1_1_2_2_1_3_2_2_2_1_1_3_3_1_3_3_2_3_2_1.log
# runs/sp_3_4_0_1_1_1_1_1_2_2_1_3_3_1_3_2_2.log
# runs/sp_3_4_0_1_1_1_1_1_2_2_1_4_4_1_2_1_1.log
# runs/sp_3_5_0_1_1_1_1_1_2_2_1.log
3 5 rays 912 bad 1
   1.1460 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
   0.9815 g=5.000 5 5 5 5 5 5 5 4 4 4 4 4 4 1 0
   0.9798 g=5.000 5 5 5 5 5 5 5 5 4 4 4 4 4 1 0
   0.9785 g=5.000 5 5 5 5 5 5 4 4 4 4 4 4 4 1 0
# runs/sp_3_5_0_1_1_1_1_1_2_2_1_3_3_1.log
3 5 rays 26883 bad 5
   1.1460 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
   1.0032 g=7.000 7 7 7 7 7 7 7 7 6 6 6 6 6 1 0
   1.0029 g=7.000 7 7 7 7 7 7 7 6 6 6 6 6 6 1 0
   1.0014 g=7.000 7 7 7 7 7 7 7 7 7 6 6 6 6 1 0
# runs/sp_3_6_0_1_1_1_1_1.log
3 6 rays 143 bad 1
   1.0079 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
   0.9833 g=2.000 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0
   0.9625 g=3.000 3 3 3 3 3 3 3 3 2 2 2 2 2 2 2 2 1 0
   0.9608 g=3.000 3 3 3 3 3 3 3 2 2 2 2 2 2 2 2 2 1 0
# runs/sp_3_6_0_1_1_1_1_1_2_2_1.log
3 6 rays 1413 bad 1
   1.0079 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
   0.8782 g=5.000 5 5 5 5 5 5 5 5 5 4 4 4 4 4 4 4 1 0
   0.8770 g=5.000 5 5 5 5 5 5 5 5 4 4 4 4 4 4 4 4 1 0
   0.8762 g=5.000 5 5 5 5 5 5 5 5 5 5 4 4 4 4 4 4 1 0
# runs/sp_4_4_0_1_1_1_1_1_1_1_1_1.log
4 4 rays 722 bad 10
   1.2113 g=2.000 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 0
   1.0714 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
   1.0208 g=4.000 4 3 3 3 2 2 2 2 2 2 2 2 2 2 2 0
   1.0207 g=2.000 2 2 2 2 2 2 2 2 2 2 2 1 1 1 1 0
# runs/sp_4_4_0_1_1_1_1_1_1_1_1_1_2_2_1.log
4 4 rays 28985 bad 2
   1.0714 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
   1.0071 g=11.000 11 11 6 6 6 6 6 6 6 6 6 6 6 6 6 0
   0.9688 g=4.000 4 3 2 2 2 2 2 2 2 2 2 2 2 2 2 0
   0.9520 g=17.500 19 19 10 10 10 10 10 10 10 10 10 10 10 10 10 1
# runs/sp_4_4_0_1_1_1_1_1_1_1_1_1_3_3_1.log
4 4 rays 25955 bad 3
   1.0714 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
   1.0071 g=11.000 11 11 6 6 6 6 6 6 6 6 6 6 6 6 6 0
   1.0005 g=5.000 5 5 5 5 3 3 3 3 3 3 3 3 3 3 3 0
   0.9816 g=5.000 5 5 5 5 5 5 5 5 3 3 3 3 3 3 3 0
# runs/sp_4_5_0_1_1_1_1_1_1_1_1_1.log
4 5 rays 1888 bad 1
   1.0103 g=2.000 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0
   0.8953 g=4.000 4 3 3 3 3 2 2 2 2 2 2 2 2 2 2 2 2 2 2 0
   0.8886 g=3.000 3 3 3 3 3 3 3 3 3 3 3 2 2 2 2 2 2 2 1 0
   0.8867 g=1.000 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0
# runs/sp_5_5_0_1_1_1_1_1_1_1_1_1_1.log
5 5 rays 3173 bad 0
   0.9407 g=2.000 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0
   0.9394 g=5.000 5 5 5 5 5 5 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 0
   0.9000 g=5.000 5 5 5 5 5 5 5 5 5 5 5 5 5 5 3 3 3 3 3 3 3 3 3 3 0
   0.8920 g=4.000 4 3 3 3 3 3 3 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 0
````

### TOOL CALL Bash  2026-12-25T12:50:22

````
command:
python3 - <<'E'
s=open('out/src/special.py').read()
s=s.replace('''def rays(d,vs):
    R={((i,1),) for i in range(1,d+1)}
''','''def rank(M):
    M=[r[:] for r in M]; k=0
    for c in range(len(M[0]) if M else 0):
        p=next((i for i in range(k,len(M)) if M[i][c]),None)
        if p is None: continue
        M[k],M[p]=M[p],M[k]
        for i in range(k+1,len(M)):
            if M[i][c]: a,b=M[k][c],M[i][c]; M[i]=[a*x-b*y for x,y in zip(M[i],M[k])]
        k+=1
    return k
def extreme(r,Gs):
    S=[i for i,_ in r]; T=[[g[i] for i in S] for g in Gs if sum(g[i]*c for i,c in r)==0]
    return rank(T)==len(S)-1
def rays(d,vs):
    R={((i,1),) for i in range(1,d+1)}; Gs=[]
''').replace("g=gvec(v,d); val","g=gvec(v,d); Gs.append(g); val").replace("new.add(tuple(sorted((i,c//t) for i,c in e.items())))","z=tuple(sorted((i,c//t) for i,c in e.items()))\n                if z not in new and extreme(z,Gs): new.add(z)")
open('out/src/special.py','w').write(s)
E
cat > runs/j9 <<'E'
3 3 199/1000 1,1 2,1 1,1,1 2,2,1 3,2,2 2,1,1 3,3,1
3 3 199/1000 1,1 2,1 1,1,1 2,2,1 2,1,1
3 3 199/1000 1,1 2,1 1,1,1 2,2,1
3 4 0 1,1 2,1 1,1,1
3 4 0 1,1 2,1 1,1,1 2,2,1
3 4 0 1,1 2,1 1,1,1 2,2,1 3,2,2
3 5 0 1,1 2,1 1,1,1
3 5 0 1,1 2,1 1,1,1 2,2,1
3 6 0 1,1 2,1 1,1,1
4 4 0 1,1 2,1 1,1,1 1,1,1,1
4 4 0 1,1 2,1 1,1,1 1,1,1,1 2,2,1
4 5 0 1,1 2,1 1,1,1 1,1,1,1
4 4 0 2,1 1,1,1 1,1,1,1 2,2,1
3 4 0 2,1 1,1,1 2,2,1
E
rm -f runs/sp_*; time xargs -P 14 -L1 -a runs/j9 sh -c 'timeout 60 python3 -I out/src/special.py "$@" > runs/sp_$(echo $@|tr " /," "___").log 2>&1' _ ; for f in runs/sp_*; do echo "# $f"; cut -c1-130 $f; done
````

### TOOL RESULT  2026-12-25T12:50:23

````
real	0m0.763s
user	0m2.781s
sys	0m0.199s
# runs/sp_3_3_199_1000_1_1_2_1_1_1_1_2_2_1.log
3 3 rays 56 bad 3
   1.0283 g=8.000 8 8 4 4 4 4 4 4 1
   1.0173 g=5.600 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1
   1.0050 g=2.800 2.8 2.8 2.8 2.8 2.8 1 1 1 1
   0.9961 g=4.000 4 4 4 4 4 2 2 1 1
# runs/sp_3_3_199_1000_1_1_2_1_1_1_1_2_2_1_2_1_1.log
3 3 rays 75 bad 2
   1.0050 g=2.800 2.8 2.8 2.8 2.8 2.8 1 1 1 1
   1.0001 g=4.000 4 4 4 4 4 1.6 1.6 1.6 1
   0.9961 g=4.000 4 4 4 4 4 2 2 1 1
   0.9627 g=4.000 4 4 4 4 4 2 1.5 1.5 1
# runs/sp_3_3_199_1000_1_1_2_1_1_1_1_2_2_1_3_2_2_2_1_1_3_3_1.log
3 3 rays 140 bad 0
   0.9640 g=2.727 2.73 2.73 2.73 2.73 2.73 1 1 1 1
   0.9587 g=4.875 4.88 4.88 4.88 4.88 4.88 2.12 2.12 2.12 1
   0.9407 g=4.154 4.15 4.15 4.15 4.15 4.15 2.31 2.31 1 1
   0.9400 g=5.143 5.14 5.14 5.14 5.14 5.14 2.57 2.57 1.86 1
# runs/sp_3_4_0_1_1_2_1_1_1_1.log
3 4 rays 88 bad 19
   1.1810 g=6.500 6.5 6.5 3 3 3 3 3 3 3 3 3 1
   1.1596 g=4.167 5 4 2 2 2 2 2 2 2 2 2 1
   1.1233 g=3.000 3 3 3 3 3 3 3 2 1 1 1 1
   1.1145 g=5.000 5 5 5 5 5 5 5 3 2 2 2 1
# runs/sp_3_4_0_1_1_2_1_1_1_1_2_2_1.log
3 4 rays 104 bad 1
   1.0420 g=8.000 8 8 4 4 4 4 4 4 4 4 4 1
   0.9980 g=5.600 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1
   0.9897 g=2.800 2.8 2.8 2.8 2.8 2.8 2.8 2.8 2.8 1 1 1 1
   0.9785 g=4.000 4 4 4 4 4 4 4 4 2 2 1 1
# runs/sp_3_4_0_1_1_2_1_1_1_1_2_2_1_3_2_2.log
3 4 rays 204 bad 0
   0.9980 g=5.600 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1
   0.9897 g=2.800 2.8 2.8 2.8 2.8 2.8 2.8 2.8 2.8 1 1 1 1
   0.9785 g=4.000 4 4 4 4 4 4 4 4 2 2 1 1
   0.9652 g=5.000 5 5 5 5 5 5 5 5 2.5 2 2 1
# runs/sp_3_4_0_2_1_1_1_1_2_2_1.log
3 4 rays 70 bad 1
   1.0420 g=8.000 8 8 4 4 4 4 4 4 4 4 4 1
   0.9980 g=5.600 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1
   0.9897 g=2.800 2.8 2.8 2.8 2.8 2.8 2.8 2.8 2.8 1 1 1 1
   0.9785 g=4.000 4 4 4 4 4 4 4 4 2 2 1 1
# runs/sp_3_5_0_1_1_2_1_1_1_1.log
3 5 rays 127 bad 1
   1.0072 g=6.500 6.5 6.5 3 3 3 3 3 3 3 3 3 3 3 3 1
   0.9899 g=4.167 5 4 2 2 2 2 2 2 2 2 2 2 2 2 1
   0.9883 g=3.000 3 3 3 3 3 3 3 3 3 3 2 1 1 1 1
   0.9815 g=5.000 5 5 5 5 5 5 5 5 5 5 3 2 2 2 1
# runs/sp_3_5_0_1_1_2_1_1_1_1_2_2_1.log
3 5 rays 152 bad 0
   0.9043 g=20.000 20 20 20 20 20 20 12 12 12 12 12 12 12 12 1
   0.8970 g=20.000 20 20 20 20 20 12 12 12 12 12 12 12 12 12 1
   0.8912 g=20.000 20 20 20 20 20 20 20 12 12 12 12 12 12 12 1
   0.8770 g=8.000 8 8 4 4 4 4 4 4 4 4 4 4 4 4 1
# runs/sp_3_6_0_1_1_2_1_1_1_1.log
3 6 rays 166 bad 0
   0.8843 g=17.000 17 17 17 17 17 17 17 10 10 10 10 10 10 10 10 10 10 1
   0.8818 g=3.000 3 3 3 3 3 3 3 3 3 3 3 3 3 2 1 1 1 1
   0.8783 g=17.000 17 17 17 17 17 17 17 17 10 10 10 10 10 10 10 10 10 1
   0.8762 g=5.000 5 5 5 5 5 5 5 5 5 5 5 5 5 3 2 2 2 1
# runs/sp_4_4_0_1_1_2_1_1_1_1_1_1_1_1.log
4 4 rays 250 bad 0
   0.9500 g=17.000 17 17 17 17 10 10 10 10 10 10 10 10 10 10 10 1
   0.9418 g=3.000 3 3 3 3 3 3 3 3 3 3 3 2 1 1 1 1
   0.9380 g=17.000 17 17 17 17 17 17 17 17 10 10 10 10 10 10 10 1
   0.9355 g=5.000 5 5 5 5 5 5 5 5 5 5 5 3 2 2 2 1
# runs/sp_4_4_0_1_1_2_1_1_1_1_1_1_1_1_2_2_1.log
4 4 rays 317 bad 0
   0.9210 g=20.000 20 20 20 20 12 12 12 12 12 12 12 12 12 12 12 1
   0.9145 g=20.000 20 20 20 20 20 20 20 20 12 12 12 12 12 12 12 1
   0.9078 g=20.000 20 20 20 20 17 12 12 12 12 12 12 12 12 12 12 1
   0.9073 g=29.000 29 29 29 29 29 18 18 18 18 18 18 18 18 18 18 1
# runs/sp_4_4_0_2_1_1_1_1_1_1_1_1_2_2_1.log
4 4 rays 263 bad 0
   0.9210 g=20.000 20 20 20 20 12 12 12 12 12 12 12 12 12 12 12 1
   0.9145 g=20.000 20 20 20 20 20 20 20 20 12 12 12 12 12 12 12 1
   0.9078 g=20.000 20 20 20 20 17 12 12 12 12 12 12 12 12 12 12 1
   0.9073 g=29.000 29 29 29 29 29 18 18 18 18 18 18 18 18 18 18 1
# runs/sp_4_5_0_1_1_2_1_1_1_1_1_1_1_1.log
4 5 rays 566 bad 0
   0.8216 g=17.000 17 17 17 17 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 1
   0.8177 g=17.000 17 17 17 17 17 17 17 17 17 17 17 17 10 10 10 10 10 10 10 1
   0.8143 g=17.000 17 17 17 17 13 10 10 10 10 10 10 10 10 10 10 10 10 10 10 1
   0.8117 g=17.000 17 17 17 17 17 17 17 17 17 17 17 14 10 
[... 19 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:53:24

````
command:
date -u; cat >> notes.md <<'E'
## 13:0x UTC: WHOLE THEOREM CLOSES. Special pairs (exact, src/special.py): (3,3) thr 199/1000 v=11,21,111,221,322,211,331; (3,4) 11,21,111,221,322; (3,5) 11,21,111,221; (3,6) 11,21,111; (4,4),(4,5) 11,21,111,1111; (5,5) 11,111,11111. Other pairs: {3,m},{4,m},{2,m} or {2,3,m} with simple criterion h (no spikes).
 Positivity of factors a,b: if both <0 then w'^2>(2/(m-1))(x^2+k y^2) contradiction. Next: verify.py, proof.md, independent tests, final prior search.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the covariance matrix criterion.
Run: python3 -I verify.py   (numpy, scipy).  Notation and lemma numbers follow proof.md.
Exact parts use Fractions, or integers below 2^53 followed by a few float operations with a margin of 1e-6."""
import itertools, math, sys, time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog, minimize
T0 = time.time(); RES = {}
def report(k, ok, txt):
    RES[k] = bool(ok); print("CLAIM %d: %s  %s  [%.0fs]" % (k, "PASS" if ok else "FAIL", txt, time.time() - T0), flush=True)
tri = lambda k: k * (k - 1) // 2

# ---------------------------------------------------------------- spectra and polytopes
def gvec(v, d):
    """g[i] = value of the inequality of Lemma 5 for the vector v on the spectrum (1^i, 0^(d-i))."""
    mu = [a * a for a in v]
    for a, b in itertools.combinations(v, 2): mu += [a * b, -a * b]
    mu = sorted(mu + [0] * (d - len(mu))); g = [0]
    for x in mu: g.append(g[-1] + x)
    return g
def rank(M):
    M = [r[:] for r in M]; k = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(k, len(M)) if M[i][c]), None)
        if p is None: continue
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, len(M)):
            if M[i][c]:
                a, b = M[k][c], M[i][c]; M[i] = [a * x - b * y for x, y in zip(M[i], M[k])]
        k += 1
    return k
def rays_dd(d, vs):
    """Extreme rays (exact integers) of {x>=0, g_v.x>=0 for v in vs}, x = weights of the indicators (1^i,0^(d-i))."""
    R = {((i, 1),) for i in range(1, d + 1)}; Gs = []
    for v in vs:
        g = gvec(v, d); Gs.append(g); val = {r: sum(g[i] * c for i, c in r) for r in R}
        P = [r for r in R if val[r] > 0]; N = [r for r in R if val[r] < 0]; new = {r for r in R if val[r] >= 0}
        for p in P:
            sp = {i for i, _ in p}
            for q in N:
                if len(sp.union(i for i, _ in q)) > len(Gs) + 1: continue
                e = {}
                for i, c in p: e[i] = e.get(i, 0) - val[q] * c
                for i, c in q: e[i] = e.get(i, 0) + val[p] * c
                t = 0
                for c in e.values(): t = math.gcd(t, c)
                z = tuple(sorted((i, c // t) for i, c in e.items()))
                if z in new: continue
                S = [i for i, _ in z]; tight = [[h[i] for i in S] for h in Gs if sum(h[i] * c for i, c in z) == 0]
                if rank(tight) == len(S) - 1: new.add(z)
        R = new
    return R
def rays_two(d, v1, v2):
    """All candidates for extreme rays for two inequalities, vectorised: index array I and integer weights X (3 columns)."""
    g = np.array([gvec(v1, d), gvec(v2, d)], dtype=np.int64); n = np.arange(1, d + 1); out = []
    for i in n:
        if (g[:, i] >= 0).all(): out.append(np.array([[i, i, i, 1, 0, 0]]))
    i, j = [a.ravel() + 1 for a in np.triu_indices(d, 1)]
    for l in (0, 1):
        s = g[l, i] * g[l, j] < 0; a, b = i[s], j[s]; x, y = abs(g[l, b]), abs(g[l, a]); o = 1 - l
        k = g[o, a] * x + g[o, b] * y >= 0
        out.append(np.c_[a, b, b, x, y, 0 * x][k])
    for a in n[:-2]:                      # support a<b<c, both tight
        b, c = [t.ravel() + a + 1 for t in np.triu_indices(d - a, 1)]
        X = np.c_[g[0, b] * g[1, c] - g[0, c] * g[1, b], g[0, c] * g[1, a] - g[0, a] * g[1, c], g[0, a] * g[1, b] - g[0, b] * g[1, a]]
        s = (X > 0).all(1) | (X < 0).all(1)
        out.append(np.c_[0 * b[s] + a, b[s], c[s], abs(X[s])])
    Z = np.concatenate(out); return Z[:, :3], Z[:, 3:]

# ---------------------------------------------------------------- Proposition 2 (criterion h)
def hmin(X, Y, k):
    """min of h(x,y)=(1-x)(1-y)+x^2+k y^2 on [0,X]x[0,Y] (exact for Fractions). x is eliminated, the rest is piecewise quadratic."""
    def h(y):
        x = min((1 - y) / 2, X); return (1 - x) * (1 - y) + x * x + k * y * y
    c = [0 * Y, Y, 1 - 2 * X, (1 - X) / (2 * k)] + ([1 / (4 * k - 1)] if 4 * k > 1 else [])
    return min(h(min(Y, max(0 * Y, y))) for y in c)
def quality_vec(m, n, I, W):
    """(m+1) Delta / min h for all rays, without spike splitting. Integers stay below 2^53, checked."""
    d = m * n; T = (I * W).sum(1); Q = np.zeros(len(I), dtype=np.int64)
    for a in range(3):
        for b in range(3): Q += W[:, a] * W[:, b] * np.minimum(I[:, a], I[:, b])
    assert float(Q.max()) * d < 2**53 and float(T.max())**2 < 2**53
    A = (W * np.maximum(0, I - (d - n))).sum(1); B = (W * np.maximum(0, I - (d - m))).sum(1)
    De = (d * Q - T * T) / (T * T); X = 1 - A * m / T; Y = 1 - B * n / T; k = (m - 1) / (n - 1)
    def h(y):
        x = np.minimum((1 - y) / 2, X); return (1 - x) * (1 - y) + x * x + k * y * y
    c = [0 * Y, Y, 1 - 2 * X, (1 - X) / (2 * k)] + ([0 * Y + 1 / (4 * k - 1)] if 4 * k > 1 else [])
    return (m + 1) * De / np.min([h(np.clip(y, 0, Y)) for y in c], axis=0)
def spectrum(d, ray):
    lam = [0] * d
    for i, c in ray:
        for j in range(i): lam[j] += c
    return lam
def quality(m, n, lam, split, thr=None):
    """Best ratio over the spike thresholds g (Lemma 4). thr: purity threshold of Proposition 3 instead of h. Exact."""
    d = m * n; best = F(10**6); lv = sorted(set(lam))
    gs = lv + [a + (b - a) * F(i, 6) for a, b in zip(lv, lv[1:]) for i in range(1, 6)] if split else [lv[-1]]
    for g in gs:
        X = [min(x, g) for x in lam]; sh = F(sum(lam) - sum(X)) / m; Y = [x - sh for x in X]
        if Y[-1] < 0: continue
        T = sum(Y)
        if T == 0: return F(0)            # pure mixture of spike states
        De = d * sum(y * y for y in Y) / T**2 - 1
        q = De / thr if thr else (m + 1) * De / hmin(1 - m * sum(Y[-n:]) / T, 1 - n * sum(Y[-m:]) / T, F(m - 1, n - 1))
        best = min(best, q)
    return best

# ================================================================= CLAIM 1: Lemmas 1 to 3, structural inequalities (random tests)
rng = np.random.default_rng(8555)
def herm(m, r=None):
    z = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
    if r: z[r:, :] = 0; z[:, r:] = 0
    z = z + z.conj().T; return z - np.trace(z).real / m * np.eye(m)
def minvar(A):
    """numerical minimum of the total variance over pure states (multi start). An overestimate is possible, never an underestimate."""
    m = A[0].shape[0]; S = sum(a @ a for a in A); A = np.array(A)
    def f(x):
        p = x[:m] + 1j * x[m:]; nn = (p.conj() @ p).real; Ap = A @ p; e = (Ap @ p.conj()).real / nn; s = (p.conj() @ S @ p).real / nn
        g = 2 * (S @ p - s * p) / nn - 4 * (e @ (Ap - e[:, None] * p)) / nn
        return s - e @ e, np.r_[g.real, g.imag]
    return min(minimize(f, rng.normal(size=2 * m), jac=True, method="BFGS").fun for _ in range(12))
def paulis():
    s = [np.array(x, complex) for x in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; e = np.eye(2)
    return [np.kron(s[0], e), np.kron(s[1], e), np.kron(s[2], s[0]), np.kron(s[2], s[1]), np.kron(s[2], s[2])]
def family(m, kind):
    if kind == 0: return [herm(m) for _ in range(rng.integers(1, 7))]
    if kind == 1: return [herm(m, 2) for _ in range(3)]
    if kind == 2:                          # all generators with random weights
        q = np.linalg.qr(np.c_[np.eye(m).ravel(), np.array([herm(m).ravel() for _ in range(m * m - 1)]).T])[0]
        return [rng.uniform(.6, 1) * herm(m) / 4 for _ in range(m * m - 1)]
    v = rng.normal(size=(2 * m - 2, m)) + 1j * rng.normal(size=(2 * m - 2, m)); v[:, 0] = 0; e = np.eye(m)[0]
    return [np.outer(e, x.conj()) + np.outer(x, e) for x in v]
def norm_data(A):
    m = A[0].shape[0]; U = minvar(A); S = sum(a @ a for a in A); D = S - U * np.eye(m); dA = np.trace(D).real
    a = [x / math.sqrt(dA) for x in A]; G = np.array([[np.trace(x @ y).real for y in a] for x in a]); w = D / dA
    return U, dA, a, G, w, U / dA
slack = 9; worst = 9; ncase = 0
for it in range(60):
    m = int(rng.integers(3, 6)); n = int(rng.integers(m, 7)); fa = [family(m, it % 4), family(n, (it // 4) % 4)]
    if m == 4 and it % 3 == 0: fa[0] = [x / 2 for x in paulis()]
    if n == 4 and it % 2 == 0: fa[1] = [x / 2 for x in paulis()]
    L = min(len(fa[0]), len(fa[1])); fa = [f[:L] for f in fa]; ds = [norm_data(f) for f in fa]
    for (U, dA, a, G, w, u), q in zip(ds, (m, n)):
        ev = np.linalg.eigvalsh(w); z = math.sqrt(q / (q - 1) * max(0, (ev**2).sum() - 1 / q))
        slack = min(slack, ev[0], 1 - np.linalg.eigvalsh(G)[-1], q + 1 - np.trace(G), 1 - z / (q + 2) - u)
    (UA, dA, a, GA, wA, uA), (UB, dB, b, GB, wB, uB) = ds
    K = sum(np.kron(x, y) for x, y in zip(a, b)); slack = min(slack, 1 + min(m * uA, n * uB) - np.linalg.norm(K)**2)
    d = m * n; O = [np.kron(x, np.eye(n)) + np.kron(np.eye(m), y) for x, y in zip(*fa)]; SO = sum(o @ o for o in O)
    # adversarial state: gradient descent of the total variance inside the purity ball given by Proposition 2, then a check of the conclusion
    k = (m - 1) / (n - 1); De = hmin(1.0, 1.0, k) / (m + 1); rho = np.eye(d) / d; rad = math.sqrt(De / d)
    for _ in range(40):
        e = [np.trace(rho @ o).real for o in O]; g = SO - 2 * sum(x * o for x, o in zip(e, O)); g = g - np.trace(g).real / d * np.eye(d)
        cand = np.eye(d) / d - rad * g / np.linalg.norm(g); ev, V = np.linalg.eigh(cand); ev = np.maximum(ev, 0); cand = (V * (ev / ev.sum())) @ V.conj().T
        if d * np.trace(cand @ cand).real - 1 > De: cand = np.eye(d) / d + (cand - np.eye(d) / d) * math.sqrt(De / (d * np.trace(cand @ cand).real - 1))
        rho = cand
    var = np.trace(rho @ SO).real - sum(np.trace(rho @ o).real**2 for o in O); worst = min(worst, (var - UA - UB) / (dA / m + dB / n)); ncase += 1
report(1, slack > -1e-5 and worst > -1e-5, "Lemmas 2,3 and Prop 2: %d operator families, min slack of the lemmas %.2g, min normalised (variance sum - bound) on adversarial states %.3f" % (ncase, slack, worst))

# ================================================================= CLAIM 2: Proposition 3 (m=n=3, purity 9 Tr rho^2 - 1 <= 199/1000), exact
De = F(199, 1000); c2 = (1 - De)**2 / 2 - De > 4 * (De - F(17, 100)) and 4 * F(17, 100) < (1 - F(17, 100))**2          # case 2 tan
p = lambda r: (1 - r - r * r)**2 - F(17, 5) * (De - r * r); dp = lambda r: 4 * r**3 + 6 * r * r + F(24, 5) * r - 2
r0 = F(2911, 10000); lo, hi = F(1, 10), F(4462, 10000)
c1 = hi**2 > De and min(p(r0) + dp(r0) * (lo - r0), p(r0) + dp(r0) * (hi - r0)) > 0                                         # p convex
r1 = F(1, 10); c3 = -2 * r1 * (1 - r1 - r1 * r1) + F(3, 5) * (De - r1 * r1) < 0 and all(-2 * r * (1 - r - r * r) + F(3, 5) * (De - r * r) < 0 for r in [F(i, 1000) for i in range(100, 447)])
c4 = F(99, 100)**2 - 4 * De - (F(198, 1000) + F(3, 5) * De * 0) > 0 or F(99, 100)**2 - 4 * De - F(198, 1000) + F(3, 5) * De > 0
g = np.linspace(0, 1, 41); X, Yy, Z, Wv = np.meshgrid(g, g, g[1:], np.linspace(0, .199, 60), indexing="ij"); ok = X**2 + Yy**2 <= 2 * Z**2 * Wv
gridmin = (((1 - X - Wv) * (1 - Yy - Wv) - (4 - .6 * Z) * (.199 - Wv))[ok]).min()
bad = (((1 - X - Wv) * (1 - Yy - Wv) - (4 - .6 * Z) * (.215 - Wv))[ok]).min()
report(2, c1 and c2 and c3 and c4 and gridmin > 0 and bad < 0, "Prop 3 exact inequalities hold, grid minimum %.4f, control threshold 0.215 gives %.4f < 0" % (gridmin, bad))

# ================================================================= CLAIM 3: Proposition 7, all n >= N0(m) for 3<=m<=15 and all n>=m for m>=16, exact
def S(m): return F(5) if m == 3 else F(11, 2) + sum(F(2, 2 * k + 1) for k in range(3, m - 1))
def L0(m): return 1 - min(F(k) if m <= tri(k + 1) else F(m * k, tri(k + 1)) for k in range(2, m + 1)) / m
def large_ok(m, n):
    R = F(m + 1, m * n) * (S(m) + F(m, 2 * (m - 1))); l = L0(m); one = F(1)
    f = lambda L, s: L - L * L / 4 - max(F(0), 2 * s * F(m + 1, m - 1) - L)**2 / (4 * (m + 1))
    g = lambda L, s: L - L * L / 4 - L * (1 - s) / n
    return n >= 5 and min(f(l, l), f(one, one), g(l, F(0)), g(l, l), g(one, one)) >= R
N0 = {3: 41, 4: 28, 5: 24, 6: 19, 7: 19, 8: 19, 9: 18, 10: 17, 11: 17, 12: 17, 13: 17, 14: 17, 15: 16}
t = all(large_ok(m, n) for m, n in N0.items())
rhs = lambda m: F(m + 1, m * m) * (S(m) + F(m, 2 * (m - 1)))
t16 = L0(16) >= F(2, 3) and S(16) >= 7 and rhs(16) <= F(5, 9) - F(2, 48) and F(2, 3) - (F(1, 4) + F(19, 15)**2 / 68) * F(4, 9) >= F(5, 9) - F(2, 48)
tm = all(large_ok(m, m) for m in range(16, 200))
def smax_lp(m):   # independent: random decreasing z with Z(j_k)<=k never exceeds S(m) in sum of squares
    M = tri(m + 1); best = 0
    for _ in range(300):
        c = np.sort(rng.exponential(size=M)**rng.uniform(.5, 3))[::-1]; Zc = np.cumsum(c); sc = min([k / Zc[tri(k) - 1] for k in range(2, m + 1)] + [m / Zc[-1]]); best = max(best, ((c * sc)**2).sum())
    return best
tl = all(smax_lp(m) <= float(S(m)) + 1e-9 for m in (3, 4, 5, 8))
report(3, t and t16 and tm and tl and not large_ok(3, 40), "Prop 7: thresholds N0 confirmed, base case m=16 exact, sampled m=n up to 199, control (3,40) not covered")

# ================================================================= CLAIM 4: the finite list, all m<=n<N0(m)
one = lambda k: (1,) * k
SPECIAL = {(3, 3): [(1, 1), (2, 1), one(3), (2, 2, 1), (3, 2, 2), (2, 1, 1), (3, 3, 1)], (3, 4): [(1, 1), (2, 1), one(3), (2, 2, 1), (3, 2, 2)],
           (3, 5): [(1, 1), (2, 1), one(3), (2, 2, 1)], (3, 6): [(1, 1), (2, 1), one(3)], (4, 4): [(1, 1), (2, 1), one(3), one(4)],
           (4, 5): [(1, 1), (2, 1), one(3), one(4)], (5, 5): [(1, 1), one(3), one(5)]}
rows = []; pairs = [(m, n) for m in N0 for n in range(m, N0[m])]
for m, n in pairs:
    d = m * n
    if (m, n) in SPECIAL:
        R = rays_dd(d, SPECIAL[m, n]); q = max(quality(m, n, spectrum(d, r), True, F(199, 1000) if (m, n) == (3, 3) else None) for r in R)
        rows.append((m, n, "+".join("".join(map(str, v)) for v in SPECIAL[m, n]) + " split", len(R), float(q), q < 1)); continue
    best = None
    for ks in ((3, m), (4, m), (2, m)):
        if ks[0] >= ks[1]: continue
        I, W = rays_two(d, one(ks[0]), one(ks[1])); q = float(quality_vec(m, n, I, W).max())
        if best is None or q < best[4]: best = (m, n, "G%d+G%d" % ks, len(I), q, q < 1 - 1e-6)
        if best[5]: break
    if not best[5]:
        R = rays_dd(d, [one(2), one(3), one(m)]); q = max(quality(m, n, spectrum(d, r), False) for r in R)
        best = (m, n, "G2+G3+G%d" % m, len(R), float(q), q < 1)
    rows.append(best)
try:
    with open("runs/finite_pairs.csv", "w") as f:
        f.write("m,n,inequalities,rays,worst_ratio\n"); [f.write("%d,%d,%s,%d,%.6f\n" % r[:5]) for r in rows]
except OSError: pass
w = max(rows, key=lambda r: r[4])
report(4, len(rows) == 152 and all(r[5] for r in rows), "%d pairs, %d extreme spectra, largest ratio %.4f at (%d,%d) (must be < 1)" % (len(rows), sum(r[3] for r in rows), w[4], w[0], w[1]))

# ================================================================= CLAIM 5: Lemma 5 and completeness of the ray lists
okl = True
for m, n in ((3, 3), (3, 4), (4, 4), (5, 5), (3, 7)):       # LP optimum over the polytope = maximum over the rays
    d = m * n; vs = SPECIAL.get((m, n), [one(3), (1, 1)]); G = np.array([gvec(v, d)[1:] for v in vs], float)
    if (m, n) == (3, 7): I, W = rays_two(d, *vs); Rm = np.zeros((len(I), d)); [np.add.at(Rm, (np.arange(len(I)), I[:, a] - 1), W[:, a]) for a in range(3)]
    else:
        R = list(rays_dd(d, vs)); Rm = np.zeros((len(R), d))
        for a, r in enumerate(R):
            for i, c in r: Rm[a, i - 1] = c
    idx = np.arange(1, d + 1); Rm = Rm / (Rm @ idx)[:, None]
    for _ in range(40):
        c = rng.normal(size=d) * idx; lp = linprog(-c, A_ub=-G, b_ub=np.zeros(len(G)), A_eq=[idx], b_eq=[1]); okl &= abs(-lp.fun - (Rm @ c).max()) < 1e-7
def ptmin(lam, v, m, n):      # smallest eigenvalue of the partial transpose for the unitary that pairs lam with |v><v|^Gamma
    d = m * n; vec = np.zeros(d); vec[[i * n + i for i in range(m)]] = v; P = np.outer(vec, vec).reshape(m, n, m, n).transpose(0, 3, 2, 1).reshape(d, d)
    ev, V = np.linalg.eigh(P); rho = (V * np.sort(lam)[::-1]) @ V.T
    return np.linalg.eigvalsh(rho.reshape(m, n, m, n).transpose(0, 3, 2, 1).reshape(d, d))[0]
for _ in range(200):          # a spectrum that violates an inequality of Lemma 5 is not APPT: explicit unitary
    m = int(rng.integers(3, 5)); n = int(rng.integers(m, 6)); d = m * n; lam = np.sort(rng.exponential(size=d) + rng.uniform(0, 1))[::-1]; v = rng.integers(1, 5, size=m)
    val = lam @ np.diff(gvec(tuple(int(x) for x in v), d))
    if val < -1e-9: okl &= ptmin(lam, v, m, n) < 0
report(5, okl, "ray lists match 200 random linear programs, violated inequalities of Lemma 5 give an explicit non-PPT rotation")

# ================================================================= CLAIM 6: Lemma 4 and negative controls
okc = True; mins = 9
for it in range(24):
    m = int(rng.integers(3, 5)); n = int(rng.integers(m, 6)); fa = [family(m, it % 4), family(n, it % 4)]; L = min(map(len, fa)); fa = [f[:L] for f in fa]
    UA, UB = minvar(fa[0]), minvar(fa[1]); O = [np.kron(x, np.eye(n)) + np.kron(np.eye(m), y) for x, y in zip(*fa)]; SO = sum(o @ o for o in O); d = m * n
    phi = np.linalg.eigh(SO)[1][:, 0]; rho = (np.eye(d) + m * np.outer(phi, phi.conj())) / (d + m)
    mins = min(mins, (np.trace(rho @ SO).real - sum(np.trace(rho @ o).real**2 for o in O) - UA - UB) / (UA + UB + 1))
def gm(m):                    # orthonormal traceless basis
    B = []
    for i in range(m):
        for j in range(i): E = np.zeros((m, m), complex); E[i, j] = 1; B += [(E + E.T) / 2**.5, (1j * E - 1j * E.T) / 2**.5]
    for k in range(1, m): B.append(np.diag([1.] * k + [-k] + [0] * (m - k - 1)) / (k * (k + 1))**.5)
    return B
def iso(m, pp):               # variance sum minus bound for the isotropic state, observables G_a x 1 - 1 x G_a^T, bound 2(m-1)
    v = np.eye(m).ravel() / m**.5; rho = (1 - pp) * np.eye(m * m) / m**2 + pp * np.outer(v, v); O = [np.kron(x, np.eye(m)) - np.kron(np.eye(m), x.T) for x in gm(m)]
    return sum(np.trace(rho @ o @ o).real - np.trace(rho @ o).real**2 for o in O) - 2 * (m - 1)
ctrl = [iso(m, 1 / (m + 1) + .01) < -1e-6 and iso(m, 1 / (m + 1) - .01) > 1e-6 for m in (3, 4, 5)]
lamb = [5] + [1] * 8          # not APPT: must be rejected by the inequalities and by the criterion
c2 = sum(a * b for a, b in zip(lamb, np.diff(gvec((1, 1), 9)))) < 0 and quality(3, 3, lamb, True, F(199, 1000)) > 1
I, W = rays_two(16, one(2), one(4)); c3 = quality_vec(4, 4, I, W).max() > 1       # too weak a polytope must fail
report(6, mins > -1e-6 and all(ctrl) and c2 and c3, "Lemma 4 on random families (min %.3g), controls: isotropic states violate exactly above p=1/(m+1), spectrum (5,1^8) and the polytope G2+G4 for (4,4) are rejected" % mins)
print("ALL PASS" if all(RES.values()) and len(RES) == 6 else "SOME CLAIM FAILED"); sys.exit(0 if all(RES.values()) and len(RES) == 6 else 1)
E
cd out && time OMP_NUM_THREADS=1 timeout 600 python3 -I verify.py
````

### TOOL RESULT  2026-12-25T12:53:53

````
Fri Dec 25 12:53:24 UTC 2026
CLAIM 1: PASS  Lemmas 2,3 and Prop 2: 60 operator families, min slack of the lemmas -4.7e-10, min normalised (variance sum - bound) on adversarial states 0.184  [2s]
CLAIM 2: PASS  Prop 3 exact inequalities hold, grid minimum 0.0032, control threshold 0.215 gives -0.0512 < 0  [2s]
CLAIM 3: PASS  Prop 7: thresholds N0 confirmed, base case m=16 exact, sampled m=n up to 199, control (3,40) not covered  [2s]
CLAIM 4: PASS  152 pairs, 798249 extreme spectra, largest ratio 0.9980 at (3,4) (must be < 1)  [28s]
CLAIM 5: PASS  ray lists match 200 random linear programs, violated inequalities of Lemma 5 give an explicit non-PPT rotation  [28s]
CLAIM 6: PASS  Lemma 4 on random families (min 0.849), controls: isotropic states violate exactly above p=1/(m+1), spectrum (5,1^8) and the polytope G2+G4 for (4,4) are rejected  [29s]
ALL PASS

real	0m29.107s
user	0m29.689s
sys	0m0.113s
````

## ASSISTANT  2026-12-25T12:54:12

All six checks pass in 29 seconds, and the adversarial states stay well clear of a violation. Next I'm repeating the prior-work search, then tidying the verifier and writing the proof.

### TOOL CALL WebSearch  2026-12-25T12:54:13

````
query:
absolutely PPT states satisfy covariance matrix criterion all dimensions proof local uncertainty relations December 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T12:54:13

````
query:
github.io OR zenodo "absolutely PPT" "covariance matrix criterion" entanglement detection full block-matrix

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T12:54:14

````
query:
purity bound sufficient for covariance matrix criterion bipartite state not detected by any local uncertainty relation spectrum condition absolutely

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T12:54:15

````
query:
absolutely PPT equals absolutely separable proof all dimensions 2026 arXiv Zenodo

mode:
standard
````

### TOOL RESULT  2026-12-25T12:54:19

````
Web search results for query: "github.io OR zenodo "absolutely PPT" "covariance matrix criterion" entanglement detection full block-matrix"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0803.0757"},{"title":"Further results on entanglement detection and quantification from the correlation matrix criterion","url":"https://arxiv.org/pdf/0705.2583"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2410.22415"},{"title":"An entanglement witness and an effective criterion for bipartite states of different dimensions","url":"https://arxiv.org/html/2308.07019v4"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/0906.1297v3"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/301649215.pdf"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2410.22415"},{"title":"Covariance matrix entanglement criterion for an arbitrary set of operators","url":"https://arxiv.org/pdf/1806.03832"},{"title":"Entanglement detection","url":"https://arxiv.org/pdf/0811.2803"},{"title":"Open dynamics of entanglement in mesoscopic bosonic systems","url":"https://arxiv.org/pdf/2402.02260"}]

The search found no GitHub Pages or Zenodo pages matching the query. The results were arXiv papers on the covariance matrix criterion (CMC) and absolutely PPT states, which are the closest relevant material.

- **Covariance matrix criterion:** Gittsovich, Gühne, Hyllus and Eisert's paper "Unifying several separability conditions using the covariance matrix criterion" (arXiv:0803.0757) defines the criterion and shows that several known criteria, including the realignment (CCNR) criterion, follow from it as corollaries. Its covariance matrix is built from local observables.
- **Block structure:** The Eisert-group summary in arXiv:0811.2803 notes that for observables of the form G^A ⊗ I and I ⊗ G^B, the covariance matrix has a 2×2 block structure. It also says the CMC can detect many bound entangled states and, with local filtering, can detect all entangled two-qubit states.
- **Absolutely PPT:** The core.ac.uk paper (ID 301649215) reports that absolutely PPT states coincide with absolutely separable states when one subsystem is a qubit (m = 2). It leaves open whether they coincide when both dimensions are at least 3, and shows several standard detection methods cannot settle that question.
- **Other sources:** arXiv:0705.2583 gives examples of PPT entangled states detected by the correlation-matrix criterion but not by PPT or CCNR. arXiv:0906.1297 gives a sufficient separability criterion for block-structured states.

I did not find a source that combines "absolutely PPT" with a covariance-matrix criterion applied to the full block matrix. If you need that specific result, the next step would be a search for the Zenodo or GitHub Pages item directly, or a search on arXiv for "absolutely PPT covariance matrix."


````

### TOOL RESULT  2026-12-25T12:54:19

````
Web search results for query: "absolutely PPT states satisfy covariance matrix criterion all dimensions proof local uncertainty relations December 2026"

Links: [{"title":"Separability and Entanglement of Quantum States Based on Covariance Matrices","url":"https://arxiv.org/pdf/0805.1632"},{"title":"Unifying several separability conditions using the covariance matrix criterion","url":"https://arxiv.org/html/0803.0757"},{"title":"Quantum correlations: entanglement detection with second moments","url":"https://www.physik.uni-siegen.de/tqo/publications/theses/oleg-gittsovich-phd-thesis.pdf"},{"title":"Prove all-dimension non-detection of absolutely PPT states by the trace-norm Covariance Matrix Criterion by autonomy414941 · Pull Request #489 · tomato414941/truth-mines · GitHub","url":"https://github.com/tomato414941/truth-mines/pull/489"},{"title":"arXiv:0803.0757v3 [quant-ph] 22 Aug 2008 Unifying several separability","url":"https://arxiv.org/pdf/0803.0757"},{"title":"(PDF) Unifying several separability conditions using the covariance matrix criterion","url":"https://www.researchgate.net/publication/235590262_Unifying_several_separability_conditions_using_the_covariance_matrix_criterion"},{"title":"Covariance matrix entanglement criterion for an arbitrary set of operators - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1367-2630/ab9ce7"},{"title":"Bounding entanglement dimensionality from the covariance matrix","url":"https://quantum-journal.org/papers/q-2024-01-30-1236/pdf/"},{"title":"Entanglement criteria based on local uncertainty relations are strictly stronger than the computable cross norm criterion","url":"https://arxiv.org/html/quant-ph/0604050"},{"title":"arXiv:quant-ph/0503237v1 31 Mar 2005 Preface Gaussian states in continuous","url":"https://arxiv.org/pdf/quant-ph/0503237"}]

The search turned up one directly relevant item, a GitHub pull request, and it is narrower than the query's wording suggests.

- **The claim:** A GitHub pull request (#489) says it proves that every absolutely PPT state on ℂ^m⊗ℂ^n (m,n≥2) satisfies the trace-norm covariance matrix criterion (CMC) of Gittsovich–Gühne–Hyllus–Eisert.
- **The limit:** The same source says the formal (Lean) theorem proves only the trace-norm, local-purity consequence of the Gittsovich–Gühne–Hyllus–Eisert covariance matrix criterion (CMC). The full block-matrix criterion and its locally filtered versions remain open on APPT states for m, n ≥ 3.
- **The overclaim:** The PR's prose goes further, but the source itself flags this as an overreach. It cites the PR body's statement that the criterion cannot detect entanglement in any absolutely PPT state in any dimension, and notes that a trace-norm consequence holding on absolutely PPT states does not show that the full CMC, or its filtered versions, holds there.

So the all-dimensions result, as I found it, holds only for the trace-norm form of the criterion, not the full CMC.

For background, the original criterion is from Gittsovich et al. (arXiv:0803.0757). It is necessary and sufficient for two qubits, and in higher dimensions it detects states where the PPT criterion fails. The local uncertainty relation (LUR) criterion is related to it: the case of r = 1 is equivalent to the criterion based on local uncertainty relations.

I did not find an independent peer-reviewed proof of the full all-dimensions claim, and the search results don't show a December 2026 publication date. Treat the PR as the only source for the specific result, and check its Lean code and definitions directly before relying on it.


````

### TOOL CALL Bash  2026-12-25T12:54:21

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-8555 | head -5; mkdir -p dl/final; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -A "$UA" "https://api.github.com/search/issues?q=%22absolutely+PPT%22+covariance&sort=created&per_page=20" -o dl/final/gi.json
curl -s -A "$UA" "https://api.github.com/repos/tomato414941/truth-mines/pulls?state=all&per_page=60&sort=created&direction=desc" -o dl/final/tm.json
curl -s -A "$UA" "https://api.github.com/search/repositories?q=absolutely+PPT&sort=updated&per_page=20" -o dl/final/gr.json
curl -s -A "$UA" "https://zenodo.org/api/records?q=%22absolutely+PPT%22&sort=newest&size=20" -o dl/final/z.json
curl -s -A "$UA" "https://export.arxiv.org/api/query?search_query=all:%22absolutely+PPT%22&sortBy=submittedDate&sortOrder=descending&max_results=15" -o dl/final/ax.xml
python3 -I - <<'E'
import json,re
b='dl/final/'
def J(f):
    try: return json.load(open(b+f))
    except Exception as e: print(f,e); return {}
for i in J('gi.json').get('items',[]): print('GI',i['created_at'][:10],i['html_url'],i['title'][:90])
t=J('tm.json')
for i in t if isinstance(t,list) else []:
    if re.search(r'PPT|covarian|separab',i['title']+(i['body'] or ''),re.I): print('TM',i['created_at'][:10],i['number'],i['title'][:100])
for i in J('gr.json').get('items',[]): print('GR',i['updated_at'][:10],i['full_name'],(i['description'] or '')[:90])
for i in J('z.json').get('hits',{}).get('hits',[]): print('Z',i['created'][:10],i['id'],i['metadata']['title'][:100])
for a,c in re.findall(r'<id>http://arxiv.org/abs/([^<]+)</id>.*?<title>(.*?)</title>',open(b+'ax.xml').read(),re.S): print('AX',a,' '.join(c.split())[:100])
E
````

### TOOL RESULT  2026-12-25T12:54:21

````
Web search results for query: "purity bound sufficient for covariance matrix criterion bipartite state not detected by any local uncertainty relation spectrum condition absolutely"

Links: [{"title":"Characterizing Entanglement via Uncertainty Relations","url":"https://ar5iv.arxiv.org/html/quant-ph/0306194"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/quant-ph/0306194v1"},{"title":"Characterizing Entanglement via Uncertainty Relations","url":"https://arxiv.org/pdf/quant-ph/0306194"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0611282v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0611282"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.17844v1"},{"title":"Bipartite entanglement measure based on covariances","url":"https://arxiv.org/pdf/quant-ph/0703249"},{"title":"The uncertainty geometry of finite-dimensional position and momentum","url":"https://arxiv.org/pdf/2605.11876"},{"title":"Entanglement detection","url":"https://arxiv.org/pdf/0811.2803"},{"title":"Local uncertainty relations serving as measures of entanglement in a bipartite two-level system","url":"https://arxiv.org/pdf/quant-ph/0508235"}]

The search didn't turn up a source that answers the specific question: a purity bound that is sufficient for the covariance matrix criterion (CMC) to detect a bipartite state that no local uncertainty relation (LUR) detects. The results only cover the background.

- **LURs and CMC are equivalent.** Gühne's paper says the LUR criteria can be rewritten as a covariance matrix criterion, and that this lets continuous-variable methods be applied to finite-dimensional systems. Finally, we show that our criteria are equivalent to a criterion in terms of covariance matrices. A later Gühne–Hyllus paper gives the same picture: they are equivalent to the covariance matrix criterion described above, per a survey on entanglement detection.
- **Basic CMC form.** The CMC is stated as a matrix inequality: γ(̺, {Mk}) ≥ κA ⊕ κB. If no such κA/B exist, ̺ must be entangled.
- **Pure states.** Gühne shows that every pure bipartite entangled state violates some of these inequalities.
- **Bound entanglement.** The LUR-based criteria can detect bound entanglement, but the Gühne–Hyllus paper also says the CMC allow to detect the entanglement of many bound entangled states in higher dimensions, and that it is necessary and sufficient for two qubits.
- **Purity-based work.** A 2026 preprint on SU(N) observables links the uncertainty sum to global and local purities, which is the closest result to a purity bound, but it targets k-inseparability rather than the CMC-versus-LUR comparison. The total uncertainty exactly equals the algebraic sum of the global state purity and the purities of the local Hilbert space dimension.

To answer the exact question, search for papers comparing the CMC with LURs, such as work by Gühne, Hyllus, Lewenstein, or Eisert, or on purity-based covariance criteria. I could run one more targeted search if you want.


````

### TOOL RESULT  2026-12-25T12:54:21

````
Web search results for query: "absolutely PPT equals absolutely separable proof all dimensions 2026 arXiv Zenodo"

Links: [{"title":"Is Absolute Separability Determined by the Partial Transpose?","url":"https://ar5iv.arxiv.org/html/1405.5853"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/301649215.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2410.22415"},{"title":"Fundamental limitations on entanglement extraction from purity","url":"https://arxiv.org/pdf/2605.29197"},{"title":"Is absolute separability determined by the partial transpose?","url":"https://arxiv.org/pdf/1405.5853"},{"title":"Absolutely separating quantum maps and channels","url":"https://arxiv.org/pdf/1703.00344"},{"title":"Quantum correlations in composite systems under global unitary operations","url":"https://arxiv.org/pdf/1912.08285"},{"title":"Criteria of absolutely separability from spectrum for qudit-qudits states","url":"https://arxiv.org/pdf/2408.11684"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2410.22415"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2408.11684"}]

I found no general proof that absolutely PPT equals absolutely separable in all dimensions, and no Zenodo result for it.

- **The question is old and was open as of 2014.** The 2014 paper "Is Absolute Separability Determined by the Partial Transpose?" poses the equivalence as Question 1. It notes that the sets coincide when m = 2 and n ≥ 4, and the question was then asked whether they coincide when m, n ≥ 3. The paper also reports that it shows that the only rank-deficient absolutely PPT states are the orthogonal projections of rank nm-1.
- **Partial results exist for specific cases.** A 2024 arXiv paper (2408.11684) reports that for qutrit-qudit systems, the set of absolutely PPT states coincides with the set of absolutely separable states. It also gives necessary and sufficient conditions for the 4×n case.
- **A 2026 arXiv paper (2605.29197) has a related equivalence, but a narrow one.** Its Theorem 4 shows that for ρ with d_A ≤ d_B, absolute separability and absolute PPT are equivalent for ρ ⊗ 1/d_B' across all d_B', under a bound on R(ρ). This is not the general statement.

I did not check whether the general claim has been resolved since 2024, and I did not search Zenodo directly. A follow-up search on the 2024–2026 arXiv literature, or on Zenodo for the specific title, would be the next step.


````

### TOOL RESULT  2026-12-25T12:54:26

````
Fri Dec 25 12:54:21 UTC 2026
0 issue(s) name PC-8555
GI 2026-12-18 https://github.com/tomato414941/truth-mines/pull/811 All-dimension absolute two-copy Bose-symmetric extendibility of APPT Werner states
GI 2026-12-15 https://github.com/tomato414941/truth-mines/pull/489 Prove all-dimension non-detection of absolutely PPT states by the trace-norm Covariance Ma
TM 2026-12-25 1528 Foundation: finite normalization over arbitrary fields and inseparable function-field extensions
TM 2026-12-25 1525 Foundation: canonical Artin-Schreier-Witt cohomology and tower naturality
TM 2026-12-25 1517 Foundation: Leutwyler-Smilga fixed-charge mass partition integral
TM 2026-12-25 1502 Foundation: ramified U_p, period covariance, Birch formula, and Mazur–Tate conductor reductions
TM 2026-12-25 1483 Foundation: rational proper descent for ordinary Chow groups
TM 2026-12-25 1482 Foundation: prove proper and flat Cartier projection on Chow groups
GR 2026-12-22 LyLyTM/apptmoment-lab Exact laboratory for spectral-moment thresholds of absolutely PPT qutrit-qudit states (arX
GR 2026-12-21 SamPetkov/appt-spectral-moments Sharp spectral moments for absolutely PPT qutrit–qudit states. Paper, Lean proofs and exac
GR 2026-12-10 lean4human/L4H-20261210-011336-95E0-LouvetSymmetricAbsolutelyPPT Lean4Human publication xPkA8o-rE0Q8FdAt61nHxQ
GR 2026-12-09 lean4human/L4H-20261209-162332-AD9F-AJRGeneralizedChoiAbsolutelyPPT Lean4Human publication SA9vQciP9DrYsrWmTTsMOg
GR 2026-10-26 andy3362680645-beep/absolutely-nice-PPT-skill Let‘s try it, you won't forget it!!!
GR 2026-10-04 ayanpatraphys/Supplemental-Material-for-On-the-Separability-of-Absolutely-PPT-Bell-Diagonal-States- This repository provides Mathematica notebooks, which include the ordered generator lists,
Z 2026-12-17 25362643 Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PP
Z 2026-12-18 25367702 Exact Purity Thresholds for Absolutely Positive Partial Transpose Bipartite States Across All Local 
Z 2026-12-15 25233763 The purity threshold for absolutely PPT spectra in local dimension four is 14
Z 2026-12-14 25192969 Weighted spectral identities, harmonic telescoping, and reduced quadratic threshold bounds for absol
Z 2026-12-08 24980828 Three-eigenvalue counterexamples to the purity formula for absolutely PPT states
AX 2612.34897v1 Entangled states that remain undistillable under every global unitary
AX 2611.01492v1 Purity maxima, absolute separability, and spectral volumes of absolutely PPT states
AX 2611.01306v1 Maximum purity of absolutely separable and absolutely PPT states in qutrit--qudit systems
AX 2609.18568v1 Spectral Optimization for Absolutely PPT States: Purity, Entropy, and Volume Decay
AX 2608.03390v2 The geometry of absolute separability and other convex matrix properties from spectrum
AX 2603.20717v1 Extreme points of absolutely PPT states with exactly three distinct eigenvalues
AX 2510.19508v1 On the maximum purity of absolutely separable bipartite states
AX 2411.16461v2 Nonequivalence between absolute separability and positive partial transposition in the symmetric sub
AX 2410.22415v2 Sufficient criteria for absolute separability in arbitrary dimensions via linear map inverses
AX 2409.14347v1 On the extreme points of sets of absolulely separable and PPT states
AX 1910.05511v3 Broadcasting of NPT Entanglement in Two Qutrit Systems
AX 1802.04975v1 High-Dimensional Entanglement in States with Positive Partial Transposition
````

### TOOL CALL Bash  2026-12-25T12:54:35

````
command:
P=/TOOLS/read_paper.py; for i in 2408.11684 2612.34897 2605.29197; do echo "=== $i"; python3 -I $P $i | head -45 | cut -c1-1800; done
````

### TOOL RESULT  2026-12-25T12:54:36

````
=== 2408.11684
cache file: /PAPERS/2408.11684.txt (996 lines)
# Criteria of absolutely separability from spectrum for qudit-qudits states

arXiv:2408.11684 (fetched 2026-12-23)

## Abstract

Separability from the spectrum is a significant and ongoing research topic in quantum entanglement. In this study, we investigate properties related to absolute separability from the spectrum in qudits-qudits states in the bipartite states space $\mathcal{H}_{mn}=\mathcal{H}_m \otimes \mathcal{H}_n$. Firstly, we propose the necessary and sufficient conditions for absolute separable states in the Hilbert space $\mathcal{H}_{4n}$. These conditions are equivalent to the positive semidefiniteness of twelve matrices resulting from the symmetric matricizations of eigenvalues. Furthermore, we demonstrate that this sufficient condition can be extended to the general $\mathcal{H}_{mn}$ case, improving existing conclusions in the literature. These sufficient conditions depend only on the first few leading and last few leading eigenvalues, significantly reducing the complexity of determining absolute separable states. On the other hand, we also introduce additional sufficient conditions for determining that states in $\mathcal{H}_{mn}$ are not absolutely separable. These conditions only depend on $2m-1$ eigenvalues of the mixed states. Our sufficient conditions are not only simple and easy to implement. As applications, we derive distance bounds for eigenvalues and purity bounds for general absolutely separable states.

Full text source: arxiv html

section headings:
   11: # Criteria of absolutely separability from spectrum for qudit-qudits states
   27: ###### Abstract
   36: ## I Introduction
   79: ## II Preliminaries
  122: ###### Definition 1 .
  136: ###### Lemma 1 .
  141: ###### Lemma 2 .
  156: ###### Lemma 3 .
  168: ## III Absolute separability from spectrum for ququart-qudit states
  174: ###### Theorem 1 .
  257: ###### Corollary 1 .
  283: ###### Theorem 2 .
  316: ###### Corollary 2 .
  327: ###### Theorem 3 .
  349: ## IV Absolute separability from spectrum for qudit-qudit states
  357: ###### Theorem 4 .
  390: ###### Corollary 3 .
  401: ###### Remark 1 .
  406: ###### Remark 2 .
  424: ###### Proposition 1 .
  435: ###### Proposition 2 .
  494: ###### Proposition 3 .
  508: ###### Proposition 4 .
  554: ###### Remark 3 .
  567: ###### Theorem 5 .
  586: ###### Remark 4 .
  626: ###### Example 1 .
  658: ###### Example 2 .
  697: ## V Conclusions
  702: ###### Acknowledgements.
  706: ## Appendix A Proof of Theorem 1
  786: ## Appendix B Proof of Theorem 5
  820: ## References
=== 2612.34897
cache file: /PAPERS/2612.34897.txt (757 lines)
# Entangled states that remain undistillable under every global unitary

arXiv:2612.34897 (fetched 2026-12-25)

## Abstract

The existence of bipartite quantum states that have non-positive partial transpose (NPT) and zero distillable entanglement was recently established by Faisal, resolving a major open question in entanglement theory. Here we extend this result to prove that there exist NPT states that are absolutely undistillable, meaning that every global unitary conjugate is undistillable. As a corollary, we establish the existence of NPT states with zero distillable secret key, even after arbitrary global unitary conjugation. Such states exist whenever both local dimensions are at least 3. When one local dimension is two, we prove that absolute separability, absolute PPT, and absolute undistillability are all equivalent. In all dimensions, we completely characterize the set of absolutely 1-undistillable states: the states that remain 1-copy undistillable under any global unitary conjugation.

Full text source: arxiv html

section headings:
   11: # Entangled states that remain undistillable under every global unitary
   23: ###### Abstract
   27: ## I Introduction
   39: ## II Notation and Mathematical Preliminaries
   47: ### II.1 Undistillability
   63: ##
[... 3281 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:54:36

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2408.11684 --grep "coincide" | head -20 | cut -c1-500; echo ----; python3 -I $P 2612.34897 --grep "covariance" | head; python3 -I $P 2612.34897 --grep "absolutely PPT" | head -25 | cut -c1-400; echo ---; python3 -I $P 1405.5853 --lines 748-762 | cut -c1-900
````

### TOOL RESULT  2026-12-25T12:54:36

````
53: Moreover, surveys conducted by Johnston [ 29 ] have revealed that in the case of qudit-qubit systems ($\mathcal{H}_{2}\otimes\mathcal{H}_{n}$), the set of absolutely PPT states coincides with the set of absolutely separable states. This means that a necessary and sufficient criterion for absolute se
----
   35: Our investigation is motivated in part by the closely related question of whether or not every absolutely PPT state is absolutely separable [ 1 ] . Indeed, the existence of an entangled absolutely PPT state would immediately imply the existence of an entangled absolutely undistillable state. Our res
   65: A state $\rho$ on $\mathbb{C}^{m}\otimes\mathbb{C}^{n}$ is called absolutely separable if $U\rho U^{*}$ is separable for every unitary operator $U$ on $\mathbb{C}^{m}\otimes\mathbb{C}^{n}$ [ 15 ] . Similarly, it is called absolutely PPT if $U\rho U^{*}$ is PPT for every such unitary operator [ 8 ] .
---
  748: From Theorem 7 we see that there is an interval approximately equal to $[0.6373,0.6838)$ for which $\rho_{p}$ is absolutely PPT, but we do not know whether or not it is absolutely separable. In the $p=0.6373$ case, we have tried to detect entanglement in the state $U\rho_{p}U^{\dagger}$ for $10^{5}$ randomly-generated (according to Haar measure) unitary matrices $U$. We used every entanglement criterion that is known to us, including the tests based on covariance matrices [ 55 ] and the extremely strong tests based on the $3$-copy PPT symmetric extensions [ 56 ] , and no entanglement was ever detected in any of these states. These numerical results seem to suggest that the state $\rho_{p}$ is absolutely separable when $p=0.6373$ (and thus for all $p\in[0.6373,0.6838)$).
  749: 
  750: ## 7 Outlook
  751: 
  752: We have investigated the problem of detecting entanglement within absolutely PPT states. We have provided a general technique, in the form of Lemma 2 , that can be used to prove that a given positive map or entanglement witness cannot detect entanglement in any absolutely PPT state. We have successfully applied this technique to the Choi map and its generalization, the Breuer–Hall map, and even the realignment criterion, but it could also be applied to other positive maps and entanglement witnesses in the literature (see [ 57 ] , for example).
  753: 
  754: Certainly the most notable open problem resulting from this work is to answer Question 1 , but other interesting questions also arise from our work. For instance, are there other separability criteria that can be shown to be incapable of detecting entanglement in absolutely PPT states? There are separability criteria such as those based on covariance matrices [ 55 ] and symmetric extensions [ 56 ] for which we still do not know the answer.
  755: 
  756: Other open problems in this work include proving that all of the generalized Choi maps $\Phi_{b,c}$ in Section 5.3 are incapable of detecting absolutely PPT entanglement (including those in the light gray region of Figure 3 ), and proving that the UPB states of Section 6.3 are absolutely separable when $p\in[0.6373,0.6838)$. We have provided numerical evidence that both of these claims are true, but we have been unable to find an analytic proof of either fact.
  757: 
  758: It would also be beneficial to develop other easily-checkable conditions that imply that a given entanglement witness cannot detect entanglement in absolutely PPT states. Almost all of our results follow from Lemma 2 , which gives a test based on the witness’s maximal eigenvalue and the sum of its negative eigenvalues. However, it suffers from the drawback that the function $f$ (see Figure 2 ) is not continuous, which makes it difficult to use sometimes. Are there other functions of the eigenvalues of an entanglement witness that can be used in its place?
  759: 
  760: Acknowledgements. The authors thank John Watrous for numerous insightful discussions and suggestions, and the proof of Lemma 3 . The authors also thank Ronald
[... 542 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:54:41

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2408.11684 --lines 50-62 | cut -c1-1500; echo; python3 -I $P 2408.11684 --lines 168-200 | cut -c1-900; python3 -I $P 2408.11684 --lines 697-701 | cut -c1-1500; echo; python3 -I $P 2612.34897 --lines 63-68 | cut -c1-1500; grep -n -i "remains open\|full block\|filtered" dl/pr489/README.md dl/pr489/pr.json | cut -c1-600 | head
````

### TOOL RESULT  2026-12-25T12:54:41

````
50: 
   51: Similarly, there are absolutely PPT states, which are states that remain positive partial transpose (PPT) under any global unitary transformation [ 24 , 31 ] . For qutrit-qudit systems ($\mathcal{H}_{3}\otimes\mathcal{H}_{n}$), necessary and sufficient conditions on the spectrum of absolutely separable states have been established, which involve a set of linear matrix inequalities on the eigenvalues of $\rho$ [ 28 ] .
   52: 
   53: Moreover, surveys conducted by Johnston [ 29 ] have revealed that in the case of qudit-qubit systems ($\mathcal{H}_{2}\otimes\mathcal{H}_{n}$), the set of absolutely PPT states coincides with the set of absolutely separable states. This means that a necessary and sufficient criterion for absolute separability exists when one of the subsystems is a qubit system. Specifically, if the eigenvalues of the state $\lambda_{1}\geq\cdots\geq\lambda_{2n}$ (in decreasing order) satisfy the following inequality,
   54: 
   55: $\lambda_{1}\leq\lambda_{2n-1}+2\sqrt{\lambda_{2n-2}\lambda_{2n}},$
   56: 
   57: (1)
   58: 
   59: then the qubit-qudit state is absolutely separable.
   60: 
   61: It is well established from various studies that the set of absolutely separable bipartite states forms a convex and compact set in any arbitrary dimensional Hilbert space [ 32 ] . Additionally, Halder et. al. [ 33 ] has characterized the boundary of the convex compact set of absolutely separable states in the qubit-qudit system. They discuss the properties of boundary points and extreme points of absolutely separable states, including those inside and outside the maximal ball, based on different matrix ranks. Furthermore, they also consider the reverse process, exploring the range of noise parameters that can produce absolutely separable states from entangled states when the states send through local noisy channels.
   62: 

  168: ## III Absolute separability from spectrum for ququart-qudit states
  169: 
  170: In this section, we consider the absolute separability from spectrum for ququart-qudit states, which situation is more complex than the qutrit-qudit case. We provide the necessary and sufficient conditions for the absolute separability from spectrum for ququart-qudit states, which consists of twelve linear matrix inequalities. Given the complexity of determining these twelve linear matrix inequalities, we also present some sufficient conditions for absolute separability and non-absolute separability that rely solely on the comparison of the first few leading and last few leading eigenvalues of density matrices.
  171: 
  172: Firstly, we consider the necessary and sufficient conditions for the absolute separability of ququart-qudit states based on spectrum.
  173: 
  174: ###### Theorem 1 .
  175: 
  176: For $n\geq 4$, a mixed state $\rho$ on $\mathcal{H}_{4n}=\mathcal{H}_{4}\otimes\mathcal{H}_{n}$ with eigenvalues $\lambda_{1},\ldots,\lambda_{4n}$ in decreasing order.
  177: Then $\rho$ is absolutely PPT if and only if the following twelve matrices $\Lambda_{t},t=1,\dots,12$ are positive semidefinite:
  178: 
  179: $\Lambda_{1}=\begin{bmatrix}2\lambda_{4n}&\lambda_{4n-1}-\lambda_{1}&\lambda_{4n-2}-\lambda_{2}&\lambda_{4n-3}-\lambda_{3}\\
  180: \lambda_{4n-1}-\lambda_{1}&2\lambda_{4n-4}&\lambda_{4n-5}-\lambda_{4}&\lambda_{4n-6}-\lambda_{5}\\
  181: \lambda_{4n-2}-\lambda_{2}&\lambda_{4n-5}-\lambda_{4}&2\lambda_{4n-7}&\lambda_{4n-8}-\lambda_{6}\\
  182: \lambda_{4n-3}-\lambda_{3}&\lambda_{4n-6}-\lambda_{5}&\lambda_{4n-8}-\lambda_{6}&2\lambda_{4n-9}\\
  183: \end{bmatrix},\hskip 8.19447pt\Lambda_{2}=\begin{bmatrix}2\lambda_{4n}&\lambda_{4n-1}-\lambda_{1}&\lambda_{4n-2}-\lambda_{2}&\lambda_{4n-3}-\lambda_{3}\\
  184: \lambda_{4n-1}-\lambda_{1}&2\lambda_{4n-4}&\lambda_{4n-5}-\lambda_{4}&\lambda_{4n-7}-\lambda_{5}\\
  185: \lambda_{4n-2}-\lambda_{2}&\lambda_{4n-5}-\lambda_{4}&2\lambda_{4n-6}&\lambda_{4n-8}-\lambda_{6}\\
  186: \lambda_{4n-3}-\lambda_{3}&\lambda_{4n-7}-\lambda_{5}&\lambda_{4n-8}-\lambda
[... 4502 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T12:54:41

````
query:
truth-mines absolutely PPT full covariance matrix criterion block matrix non-detection local uncertainty relations github pull request

mode:
standard
````

### TOOL RESULT  2026-12-25T12:54:46

````
Web search results for query: "truth-mines absolutely PPT full covariance matrix criterion block matrix non-detection local uncertainty relations github pull request"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0803.0757"},{"title":"nottingham-repository.worktribe.com","url":"https://nottingham-repository.worktribe.com/OutputFile/911091"},{"title":"Peres–Horodecki criterion","url":"https://www.wikipedia.com/wiki/Peres-Horodecki_criterion"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/0906.1297v3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/0803.0757"},{"title":"arxiv.org","url":"https://arxiv.org/abs/quant-ph/0112007"},{"title":"is ppt","url":"https://vprusso.github.io/toqito/latest/reference/toqito/state_props/is_ppt/"},{"title":"Peres–Horodecki criterion","url":"https://wikiwand.com/en/Peres–Horodecki_criterion"},{"title":"Rank-based entanglement detection for bound entangled states","url":"https://arxiv.org/html/2506.11346v4"},{"title":"Rank-based entanglement detection for PPT entangled states","url":"https://arxiv.org/html/2506.11346v3"}]

The search didn't find anything about "truth-mines," a GitHub pull request, or any code change. The results cover the underlying physics, which is the covariance matrix criterion (CMC) for separability in quantum states.

- **Covariance matrix criterion:** Gittsovich, Gühne, Hyllus and Eisert present a framework for judging separability from covariance matrices of locally measurable observables, and that criterion is in fact a corollary of the covariance matrix criterion for several other tests, including the local uncertainty relations criterion.
- **Relation to PPT:** The PPT (Peres–Horodecki) criterion is a necessary condition, for the joint density matrix of two quantum mechanical systems to be separable. The same paper's abstract says the CMC allows to detect many states where the familiar criterion of the positivity of the partial transpose fails.
- **Block matrix form:** The PPT criterion is often written in block-matrix terms, where each block is a square matrix, and the partial transpose is checked for non-negative eigenvalues.

I found no source on a "truth-mines" project, a "non-detection" criterion, or a related GitHub pull request. For those, try searching the repository name directly or checking the project's GitHub issues.


````

### TOOL CALL Bash  2026-12-25T12:55:05

````
command:
cd /WORK; cat >> notes.md <<'E'
- 12:55 UTC verify.py passes all (29 s). Prior search repeated: only PR 489 (trace norm). 2408.11684 (4xn wording of AS in conclusion, Theorem 1 is APPT). 2612.34897 (Dec 2026) says AS=APPT still open. Now: cleanup of verify.py (claim order 1=main), write proof.md, README, summary.json.
E
python3 - <<'E'
import re
s=open('out/verify.py').read()
a=s.index("De = F(199, 1000); c2 ="); b=s.index("g = np.linspace(0, 1, 41); X, Yy")
s=s[:a]+'''De = F(199, 1000); w0 = F(17, 100)
# case B of the proof: 2 z r > 1 - w forces w > w0, then (1-w)^2/2 - w > 4 (De - w)
cB = 4 * w0 < (1 - w0)**2 and (1 - De)**2 / 2 - De > 4 * (De - w0)
# case A, r < 1/10
cA0 = F(99, 100)**2 - 4 * De > 0 and F(99, 100)**2 - F(198, 1000) - 4 * De + F(3, 5) * De > 0
# case A, r >= 1/10: derivative in z at z = 1 is negative (two ranges of r), then the convex polynomial p is bounded by a tangent line
rmax = F(4462, 10000)
cA1 = rmax**2 > De and 2 * F(1, 10) * (1 - F(1, 5) - F(1, 25)) > F(3, 5) * (De - F(1, 100)) and 2 * F(1, 5) * (1 - rmax - rmax**2) > F(3, 5) * (De - F(1, 25))
p = lambda r: (1 - r - r * r)**2 - F(17, 5) * (De - r * r); dp = lambda r: 4 * r**3 + 6 * r * r + F(24, 5) * r - 2
r0 = F(2911, 10000); cA2 = min(p(r0) + dp(r0) * (F(1, 10) - r0), p(r0) + dp(r0) * (rmax - r0)) > 0
'''+s[b:]
s=s.replace("report(2, c1 and c2 and c3 and c4 and gridmin","report(3, cA0 and cA1 and cA2 and cB and gridmin")
s=s.replace("report(3, t and","report(4, t and").replace("report(4, len(rows)","report(5, len(rows)").replace('report(1, slack','report(2, slack')
# merge old 5 and 6
s=s.replace('report(5, okl, "ray lists match 200 random linear programs, violated inequalities of Lemma 5 give an explicit non-PPT rotation")\n','')
s=s.replace('report(6, mins > -1e-6 and','report(6, okl and mins > -1e-6 and').replace('"Lemma 4 on random families (min %.3g), controls:','"Lemma 5 and ray lists (200 linear programs), Lemma 4 on random families (min %.3g), controls:')
s=s.replace("CLAIM 6: Lemma 4 and negative controls","CLAIM 6 (continued): Lemma 4 and negative controls").replace("CLAIM 5: Lemma 5 and completeness","CLAIM 6: Lemma 5 and completeness").replace("CLAIM 4: the finite list","CLAIM 5: Proposition 8, the finite list").replace("CLAIM 3: Proposition 7","CLAIM 4: Proposition 7").replace("CLAIM 2: Proposition 3","CLAIM 3: Proposition 3").replace("CLAIM 1: Lemmas 1 to 3, structural inequalities","CLAIM 2: Lemmas 2 and 3, Proposition 2")
i=s.index('print("ALL PASS"')
s=s[:i]+'''report(1, len(RES) == 5 and all(RES.values()), "Theorem: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the CMC. Follows from proof.md with the inputs of claims 3, 4 and 5")
print("ALL PASS" if all(RES.values()) else "SOME CLAIM FAILED"); sys.exit(0 if all(RES.values()) else 1)
'''
s=s.replace("    if kind == 2:                          # all generators with random weights\n        q = np.linalg.qr(np.c_[np.eye(m).ravel(), np.array([herm(m).ravel() for _ in range(m * m - 1)]).T])[0]\n        return","    if kind == 2: return")
s=s.replace("k = (m - 1) / (n - 1); De = hmin(1.0, 1.0, k) / (m + 1);","k = (m - 1) / (n - 1); De = .199 if m == n == 3 else hmin(1.0, 1.0, k) / (m + 1);")
s=s.replace('"Lemmas 2,3 and Prop 2:','"Lemmas 2, 3 and Props 2, 3:')
open('out/verify.py','w').write(s)
E
sed -i 's/worst = min(worst, (var - UA/if m == n == 3: n33 += 1\n    worst = min(worst, (var - UA/; s/slack = 9; worst = 9; ncase = 0/slack = 9; worst = 9; ncase = 0; n33 = 0/' out/verify.py
grep -n "n33\|kind == 2" out/verify.py | cut -c1-120
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py | tee check_output.txt; cut -d, -f3 runs/finite_pairs.csv | sort | uniq -c; head -4 runs/finite_pairs.csv; ls src runs; cd ..
````

### TOOL RESULT  2026-12-25T12:55:06

````
129:    if kind == 2: return [rng.uniform(.6, 1) * herm(m) / 4 for _ in range(m * m - 1)]
136:slack = 9; worst = 9; ncase = 0; n33 = 0
155:    var = np.trace(rho @ SO).real - sum(np.trace(rho @ o).real**2 for o in O); if m == n == 3: n33 += 1
  File "/WORK/out/verify.py", line 155
    var = np.trace(rho @ SO).real - sum(np.trace(rho @ o).real**2 for o in O); if m == n == 3: n33 += 1
                                                                               ^^
SyntaxError: invalid syntax

real	0m0.021s
user	0m0.017s
sys	0m0.007s
      1 11+111+11111 split
      1 11+21+111 split
      2 11+21+111+1111 split
      1 11+21+111+221 split
      1 11+21+111+221+322 split
      1 11+21+111+221+322+211+331 split
     34 G2+G3
      4 G2+G3+G4
      5 G2+G3+G5
      5 G2+G3+G6
      4 G2+G3+G7
      2 G2+G3+G8
      1 G2+G3+G9
      1 G2+G4
      7 G3+G10
      6 G3+G11
      5 G3+G12
      4 G3+G13
      3 G3+G14
      1 G3+G15
     17 G3+G4
     13 G3+G5
      8 G3+G6
      8 G3+G7
      9 G3+G8
      8 G3+G9
      1 inequalities
m,n,inequalities,rays,worst_ratio
3,3,11+21+111+221+322+211+331 split,140,0.964008
3,4,11+21+111+221+322 split,204,0.997993
3,5,11+21+111+221 split,152,0.904310
runs:
finite_pairs.csv

src:
__pycache__
ext.cpp
ext.py
ext2.cpp
ext3.cpp
ext4.cpp
scalar.py
scalar2.py
scalar4.py
special.py
tab.py
uf.py
````

### TOOL CALL Bash  2026-12-25T12:55:29

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("; if m == n == 3: n33 += 1\n","\n    n33 += m == n == 3\n").replace('%d operator families,"','%d operator families,"')
s=s.replace('"Lemmas 2, 3 and Props 2, 3: %d operator families, min','"Lemmas 2, 3 and Props 2, 3: %d operator families (%d with m=n=3), min').replace("% (ncase, slack, worst)","% (ncase, n33, slack, worst)")
open('out/verify.py','w').write(s)
E
mkdir -p scripts/worker; mv out/src/{ext.cpp,ext.py,ext2.cpp,ext4.cpp,scalar.py,scalar2.py,scalar4.py,special.py,tab.py,uf.py} scripts/worker/; rm -rf out/src/__pycache__; mv out/src/ext3.cpp out/src/extreme_rays.cpp
cat > out/src/attack.py <<'E'
"""Independent adversarial search: minimise  sum_k Var_rho(A_k+B_k) - U_A - U_B  over operators and over the unitary orbit of rho.
A negative value (relative to the scale tr) would be a violation of the CMC. usage: attack.py m n seed spectrum..."""
import sys, numpy as np
from scipy.optimize import minimize
m, n, seed = map(int, sys.argv[1:4]); lam = np.sort(np.array([float(x) for x in sys.argv[4:]]))[::-1]; d = m * n; lam /= lam.sum(); rng = np.random.default_rng(seed)
def sym(z): z = z + z.conj().transpose(0, 2, 1); return z - np.trace(z, axis1=1, axis2=2)[:, None, None] / z.shape[1] * np.eye(z.shape[1])
def low(A, P0):
    S = np.einsum('kij,kjl->il', A, A); best = None
    for p in P0:
        for _ in range(400):                       # self consistent iteration with shift, monotone for the concave part
            e = np.einsum('i,kij,j->k', p.conj(), A, p).real; H = S - 2 * np.einsum('k,kij->ij', e, A); w, V = np.linalg.eigh(H); q = V[:, 0]
            if abs(abs(q.conj() @ p) - 1) < 1e-13: break
            p = q
        e = np.einsum('i,kij,j->k', p.conj(), A, p).real; f = (p.conj() @ S @ p).real - e @ e
        if best is None or f < best[0]: best = (f, p, e)
    return best
def dvar(A, R, e): X = A @ R; return X + X.conj().transpose(0, 2, 1) - 2 * e[:, None, None] * R
def run(K):
    st = {}
    def unpack(x):
        x = x.reshape(2, -1); z = x[0] + 1j * x[1]; return sym(z[:K * m * m].reshape(K, m, m)), sym(z[K * m * m:].reshape(K, n, n))
    PA = [v / np.linalg.norm(v) for v in rng.normal(size=(12, m)) + 1j * rng.normal(size=(12, m))]; PB = [v / np.linalg.norm(v) for v in rng.normal(size=(12, n)) + 1j * rng.normal(size=(12, n))]
    def f(x):
        A, B = unpack(x); O = np.einsum('kij,ab->kiajb', A, np.eye(n)).reshape(K, d, d) + np.einsum('ij,kab->kiajb', np.eye(m), B).reshape(K, d, d); SO = np.einsum('kij,kjl->il', O, O)
        c = st.get('c', np.zeros(K))
        for _ in range(30):
            w, V = np.linalg.eigh(SO - 2 * np.einsum('k,kij->ij', c, O)); rho = (V * lam) @ V.conj().T; c2 = np.einsum('kij,ji->k', O, rho).real
            if np.abs(c2 - c).max() < 1e-10: break
            c = c2
        st['c'] = c = c2; val = np.trace(rho @ SO).real - c @ c; ua, pa, ea = low(A, PA); ub, pb, eb = low(B, PB)
        g = dvar(O, rho, c).reshape(K, m, n, m, n); gA = np.einsum('kiaja->kij', g) - dvar(A, np.outer(pa, pa.conj()), ea); gB = np.einsum('kiaib->kab', g) - dvar(B, np.outer(pb, pb.conj()), eb)
        s = (np.abs(A)**2).sum() / m + (np.abs(B)**2).sum() / n; F = (val - ua - ub) / s
        gA = (gA - F * 2 * A / m) / s; gB = (gB - F * 2 * B / n) / s; z = np.r_[sym(gA).ravel(), sym(gB).ravel()]; return F, np.r_[z.real, z.imag]
    x = rng.normal(size=2 * K * (m * m + n * n))
    for _ in range(3): x = minimize(f, x, jac=True, method='L-BFGS-B', options=dict(maxiter=250)).x; x = x + 1e-3 * rng.normal(size=x.size)
    return f(x)[0]
r = [run(K) for K in (3, 4, 6, 8)]; print(m, n, 'seed', seed, 'spectrum', ' '.join('%.3g' % (x / lam[-1]) for x in lam), 'min per K', ' '.join('%.4f' % x for x in r), flush=True)
E
cat > runs/jatt <<'E'
3 3 S 5 1 1 1 1 1 1 1 1
3 3 S 3 1 1 1 1 1 1 1 1
3 3 S 2.7 2.7 2.7 2.7 2.7 1 1 1 1
3 3 S 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1
3 3 S 2 2 2 2 1 1 1 1 1
3 4 S 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1
4 4 S 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
EOF
E
sed -i '/EOF/d' runs/jatt; export OMP_NUM_THREADS=1
(for s in 1 2 3 4; do sed "s/S/$s/" runs/jatt; done) | xargs -P 26 -L1 timeout 110 python3 -I out/src/attack.py > out/runs/attack.log 2>&1 &
(cd out; python3 -I verify.py | tee check_output.txt); g++ -O2 -o runs/er out/src/extreme_rays.cpp; wait; sort out/runs/attack.log | cut -c1-170; date -u
````

### TOOL RESULT  2026-12-25T12:57:29

````
CLAIM 2: PASS  Lemmas 2, 3 and Props 2, 3: 60 operator families (3 with m=n=3), min slack of the lemmas -3e-12, min normalised (variance sum - bound) on adversarial states 0.184  [3s]
CLAIM 3: PASS  Prop 3 exact inequalities hold, grid minimum 0.0032, control threshold 0.215 gives -0.0512 < 0  [3s]
CLAIM 4: PASS  Prop 7: thresholds N0 confirmed, base case m=16 exact, sampled m=n up to 199, control (3,40) not covered  [3s]
CLAIM 5: PASS  152 pairs, 798249 extreme spectra, largest ratio 0.9980 at (3,4) (must be < 1)  [29s]
CLAIM 6: PASS  Lemma 5 and ray lists (200 linear programs), Lemma 4 on random families (min 0.878), controls: isotropic states violate exactly above p=1/(m+1), spectrum (5,1^8) and the polytope G2+G4 for (4,4) are rejected  [30s]
CLAIM 1: PASS  Theorem: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the CMC. Follows from proof.md with the inputs of claims 3, 4 and 5  [30s]
ALL PASS
Command did not complete within its 120s timeout and was moved to the background (ID: b5ccateuk). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-25T12:57:32

The verifier passes all six claims in 30 seconds. The adversarial search ran past its time limit, so I'm splitting it into shorter independent runs while I write the proof.

### TOOL CALL Bash  2026-12-25T12:57:36

````
command:
cd /WORK; pkill -P $$ 2>/dev/null; cat out/runs/attack.log | head -3
python3 - <<'E'
s=open('out/src/attack.py').read()
s=s.replace("usage: attack.py m n seed spectrum...","usage: attack.py m n seed K spectrum...").replace("m, n, seed = map(int, sys.argv[1:4]); lam = np.sort(np.array([float(x) for x in sys.argv[4:]]))","m, n, seed, K = map(int, sys.argv[1:5]); lam = np.sort(np.array([float(x) for x in sys.argv[5:]]))")
s=s.replace("(12, m)","(6, m)").replace("(12, n)","(6, n)").replace("range(400)","range(60)").replace("range(3): x = minimize(f, x, jac=True, method='L-BFGS-B', options=dict(maxiter=250))","range(2): x = minimize(f, x, jac=True, method='L-BFGS-B', options=dict(maxiter=90))")
s=s.replace("r = [run(K) for K in (3, 4, 6, 8)]; print(m, n, 'seed', seed,","r = [run(K)]; print(m, n, 'K', K, 'seed', seed,").replace("'min per K'","'min'")
open('out/src/attack.py','w').write(s)
E
export OMP_NUM_THREADS=1
(for s in 1 2; do for K in 4 8; do sed "s/S/$s $K/" runs/jatt; done; done) > runs/jatt2; wc -l runs/jatt2
( time timeout 90 xargs -a runs/jatt2 -P 28 -L1 timeout 80 python3 -I out/src/attack.py ) > out/runs/attack.log 2> runs/att.err; tail -3 runs/att.err; sort out/runs/attack.log | cut -c1-170; ps aux | grep attack.py | grep -v grep | wc -l
````

### TOOL RESULT  2026-12-25T12:57:42

````
4 4 seed 3 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min per K 0.4933 0.4059 0.3626 0.2958
3 4 seed 1 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min per K 0.3384 0.2649 0.3085 0.3982
3 3 seed 2 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min per K 0.3137 0.3515 0.2930 0.2250
28 runs/jatt2
real	0m5.429s
user	1m2.256s
sys	0m1.513s
3 3 K 4 seed 1 spectrum 2 2 2 2 1 1 1 1 1 min 0.3538
3 3 K 4 seed 1 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.2999
3 3 K 4 seed 1 spectrum 3 1 1 1 1 1 1 1 1 min 0.3450
3 3 K 4 seed 1 spectrum 5 1 1 1 1 1 1 1 1 min 0.2353
3 3 K 4 seed 1 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.2746
3 3 K 4 seed 2 spectrum 2 2 2 2 1 1 1 1 1 min 0.4351
3 3 K 4 seed 2 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.3608
3 3 K 4 seed 2 spectrum 3 1 1 1 1 1 1 1 1 min 0.4492
3 3 K 4 seed 2 spectrum 5 1 1 1 1 1 1 1 1 min 0.3391
3 3 K 4 seed 2 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.2780
3 3 K 8 seed 1 spectrum 2 2 2 2 1 1 1 1 1 min 0.2899
3 3 K 8 seed 1 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.3555
3 3 K 8 seed 1 spectrum 3 1 1 1 1 1 1 1 1 min 0.2432
3 3 K 8 seed 1 spectrum 5 1 1 1 1 1 1 1 1 min 0.0967
3 3 K 8 seed 1 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.2302
3 3 K 8 seed 2 spectrum 2 2 2 2 1 1 1 1 1 min 0.2608
3 3 K 8 seed 2 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.2153
3 3 K 8 seed 2 spectrum 3 1 1 1 1 1 1 1 1 min 0.1599
3 3 K 8 seed 2 spectrum 5 1 1 1 1 1 1 1 1 min 0.0912
3 3 K 8 seed 2 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.2499
3 4 K 4 seed 1 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.3923
3 4 K 4 seed 2 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.3123
3 4 K 8 seed 1 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.3465
3 4 K 8 seed 2 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2326
4 4 K 4 seed 1 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.3546
4 4 K 4 seed 2 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.7014
4 4 K 8 seed 1 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.4428
4 4 K 8 seed 2 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.3334
4
````

### TOOL CALL Write  2026-12-25T12:58:58

````
file_path:
/WORK/out/proof.md

content:
# Absolutely PPT states always satisfy the covariance matrix criterion

## 0. Statement and conventions

`rho` is a state on C^m x C^n and d = mn. It is absolutely PPT (APPT) if (U rho U*)^Gamma >= 0 for every unitary U, where Gamma is the partial
transpose on one factor. Gamma(rho) denotes the covariance matrix of the observables {G_a x 1, 1 x H_b} for complete orthonormal Hermitian bases.
The covariance matrix criterion (CMC, arXiv:0803.0757) asks for kappa_A and kappa_B, convex combinations of covariance matrices of pure states, with
Gamma(rho) >= kappa_A (+) kappa_B.

**Theorem.** Let m, n >= 3 and let rho be absolutely PPT on C^m x C^n. Then rho satisfies the CMC. So the CMC never detects entanglement
in an absolutely PPT state.

For min(m,n) = 2 the same is known, because there APPT states are absolutely separable. So the conclusion holds in all dimensions.

Both properties are symmetric under exchange of the two factors (a full transposition maps one partial transpose to the other and keeps positivity).
We therefore assume **3 <= m <= n**. All norms ||.|| of matrices are Frobenius norms unless marked "op". For an operator X and a unit vector psi,
<X>_psi = <psi|X|psi>. Var_rho(X) = Tr rho X^2 - (Tr rho X)^2. We write A_k + B_k for A_k x 1 + 1 x B_k.
For k >= 1 let j_k = k(k-1)/2. Eigenvalue lists are sorted in decreasing order unless stated otherwise.

The proof has three parts. Sections 1 to 3 give spectral conditions that imply the CMC. Section 4 gives linear inequalities for APPT spectra.
Sections 5 and 6 show that these inequalities imply the spectral conditions: by hand for all but 152 pairs (m,n), and by a finite exact computation for the rest.

## 1. Dual form and convexity

**Lemma 1.** (a) rho satisfies the CMC if and only if for all finite families of Hermitian A_k on C^m and B_k on C^n (same index set)

    sum_k Var_rho(A_k + B_k) >= U_A + U_B,   U_A = min_psi sum_k Var_psi(A_k),  U_B = min_phi sum_k Var_phi(B_k)   (psi, phi pure).

(b) The set of states that satisfy the CMC is convex.

*Proof.* (a) Let C be the set of all kappa_A (+) kappa_B + N with N >= 0 real symmetric. The set of kappa_A (+) kappa_B is compact and convex, so C is
closed and convex. The CMC says Gamma(rho) in C. If Gamma(rho) is not in C, there is a real symmetric Z with Tr Z Gamma(rho) < inf_{M in C} Tr Z M. The infimum
is finite, so Z >= 0. Conversely, if such a Z >= 0 exists, then Gamma(rho) is not in C. Write Z = sum_k z_k z_k^T with z_k = (x_k, y_k) and put A_k = sum_a x_{k,a} G_a,
B_k = sum_b y_{k,b} H_b. Then Tr Z Gamma(rho) = sum_k Var_rho(A_k + B_k). The minimum of Tr Z(kappa_A (+) kappa_B) is attained at pure states and
equals U_A + U_B. Every family (A_k, B_k) arises in this way from some Z >= 0. (This is the known equivalence with local uncertainty relations, Prop. V.2 of arXiv:0803.0757.)
(b) Var_rho(X) is concave in rho, so the left side in (a) is concave in rho, and the right side does not depend on rho. QED

Variances do not change when multiples of 1 are added to A_k or B_k. So we always take **A_k and B_k traceless**.

## 2. Structure of one family

Let A_k be traceless on C^m, S_A = sum A_k^2, D_A = S_A - U_A 1, d_A = Tr D_A. For every unit psi

    <D_A>_psi - sum_k <A_k>_psi^2 = sum_k Var_psi(A_k) - U_A >= 0.            (1)

Hence D_A >= 0. If d_A = 0 then D_A = 0, (1) gives <A_k>_psi = 0 for all psi, and all A_k vanish. In that case U_A = 0 and
sum Var_rho(B_k) = sum Var_{rho_B}(B_k) >= U_B by concavity, so the inequality of Lemma 1 holds. The same applies to B. From now on **d_A, d_B > 0** and we put

    a_k = A_k / sqrt(d_A),   omega_A = D_A / d_A,   u_A = U_A / d_A,   and b_k, omega_B, u_B likewise.

omega_A is a density matrix, sum_k a_k^2 = u_A 1 + omega_A, and sum_k <a_k>_psi^2 <= <omega_A>_psi for all unit psi. Define
z_A = sqrt(m/(m-1)) ||omega_A - 1/m||, a number in [0,1].

**Lemma 2.** Let G^A_{kl} = Tr a_k a_l (real, symmetric, positive semidefinite). Then

    (i) ||G^A||_op <= 1.   (ii) Tr G^A = 1 + m u_A <= m + 1, so u_A <= 1.   (iii) u_A <= 1 - z_A/(m+2).
    (iv) sum_k (Tr X a_k)^2 <= ||X||^2 for every Hermitian X.

The same holds for B with n in place of m.

*Proof.* (i) Let x be a real unit vector and g = sum x_k a_k with orthonormal eigenbasis (e_j). By Cauchy-Schwarz
x^T G^A x = ||g||^2 = sum_j <g>_{e_j}^2 <= sum_j sum_k <a_k>_{e_j}^2 <= sum_j <omega_A>_{e_j} = 1.
(ii) Tr G^A = Tr sum a_k^2 = m u_A + 1. For Haar random psi and traceless Hermitian a one has E <a>_psi^2 = Tr a^2/(m(m+1)). Averaging sum_k <a_k>^2 <= <omega_A> gives
Tr G^A/(m(m+1)) <= 1/m.
(iii) Let e be a unit eigenvector of omega_A for its smallest eigenvalue l and Y = |e><e|. Then E[<Y>(<omega_A> - sum_k <a_k>^2)] >= 0. The Haar moments are
E[<Y><omega>] = (1 + l)/(m(m+1)) and, for traceless a, E[<Y><a>^2] = (Tr a^2 + 2<e|a^2|e>)/(m(m+1)(m+2)). (The third moment is the sum over the six permutations. The terms
that contain Tr a vanish.) With sum_k <e|a_k^2|e> = u_A + l this gives (m+2)(1+l) >= 1 + m u_A + 2u_A + 2l, that is u_A <= 1 - (m/(m+2)) t with t = 1/m - l.
The numbers (eigenvalue of omega_A) - l are nonnegative with sum mt, so the sum of their squares is at most (mt)^2. Therefore ||omega_A - 1/m||^2 <= (mt)^2 - m t^2 = m(m-1)t^2, so z_A <= mt.
(iv) Let v_k = Tr X a_k. Then |v|^2 = Tr X (sum v_k a_k) <= ||X|| ||sum v_k a_k|| <= ||X|| |v| by (i). QED

**Lemma 3.** Let K = sum_k a_k x b_k. Then ||K||^2 = Tr G^A G^B <= 1 + min(m u_A, n u_B) <= m + 1. For m = n = 3 also ||K||^2 <= 4 - (3/5) max(z_A, z_B).

*Proof.* ||K||^2 = sum_{kl} Tr(a_k a_l) Tr(b_k b_l) = Tr G^A G^B. As G^A, G^B >= 0 and both have operator norm at most 1, this is at most min(Tr G^A, Tr G^B). Use Lemma 2 (ii), (iii). QED

**Reduction to numbers.** Let Delta = d Tr rho^2 - 1. Write alpha = rho_A - 1/m, beta = rho_B - 1/n and rho = 1/d + alpha x 1/n + 1/m x beta + T, where T has zero partial traces.
The four terms are orthogonal. With xi^2 = m||alpha||^2, eta^2 = n||beta||^2, tau^2 = d||T||^2 we get xi^2 + eta^2 + tau^2 = Delta. Put w = xi^2 + eta^2. Since a_k, b_k are traceless,

    V := sum Var_rho(A_k+B_k) - U_A - U_B
       = d_A Tr rho_A omega_A + d_B Tr rho_B omega_B + 2 sqrt(d_A d_B) Tr T K - sum_k (sqrt(d_A) Tr alpha a_k + sqrt(d_B) Tr beta b_k)^2.

Let x = max(0, 1 - m Tr rho_A omega_A) and y = max(0, 1 - n Tr rho_B omega_B). By Lemma 2 (iv), Minkowski and Cauchy-Schwarz the last sum is at most
(sqrt(d_A) xi/sqrt(m) + sqrt(d_B) eta/sqrt(n))^2 <= (d_A/m + d_B/n) w. Also |Tr T K| <= tau ||K||/sqrt(d). With P = d_A/m and Q = d_B/n this yields

    V >= P(1 - x - w) + Q(1 - y - w) - 2 sqrt(PQ) ||K|| tau.                          (2)

So **V >= 0 whenever 1-x-w >= 0, 1-y-w >= 0 and (1-x-w)(1-y-w) >= ||K||^2 (Delta - w)**.
Bounds on x and y: 1 - m Tr rho_A omega_A = -m Tr alpha(omega_A - 1/m) <= m||alpha|| ||omega_A - 1/m|| = sqrt(m-1) z_A xi. Hence

    x <= sqrt(m-1) z_A xi,  y <= sqrt(n-1) z_B eta,  w >= x^2/((m-1)z_A^2) + y^2/((n-1)z_B^2)      (3)

(a term with z = 0 has x = 0 or y = 0 and is dropped). Let L_A be the average of the n smallest and L_B the average of the m smallest eigenvalues of d rho.
Since Tr omega_A = 1 and the smallest eigenvalue of rho_A is at least the sum of the n smallest eigenvalues of rho, m Tr rho_A omega_A >= (m/d) n L_A = L_A. So
0 <= x <= 1 - L_A <= 1 and in the same way 0 <= y <= 1 - L_B <= 1.

## 3. Spectral conditions that imply the CMC

**Proposition 2.** Let 3 <= m <= n, kappa = (m-1)/(n-1) and h(x,y) = (1-x)(1-y) + x^2 + kappa y^2. If

    (m+1) Delta <= h(x,y)   for all 0 <= x <= 1 - L_A, 0 <= y <= 1 - L_B,

then rho satisfies the CMC.

*Proof.* Let a = 1-x-w, b = 1-y-w. By (3) and z_A, z_B <= 1, (m-1)w >= x^2 + kappa y^2. As x, y >= 0,
ab = (1-x)(1-y) - w(2-x-y) + w^2 >= (1-x)(1-y) - 2w + w^2. Therefore

    ab - (m+1)(Delta - w) >= (1-x)(1-y) + (m-1)w - (m+1)Delta >= h(x,y) - (m+1)Delta >= 0.       (4)

As w <= Delta and ||K||^2 <= m+1, it remains to show a, b >= 0. By (4), ab >= 0. If a or b is negative, then a, b <= 0, so 0 <= 1-x <= w and 0 <= 1-y <= w
(if a < 0 and b > 0 then ab < 0, which is impossible). Then (1-x)(1-y) <= w^2, and h(x,y) >= (m+1)Delta >= (m+1)w gives
w^2 + x^2 + kappa y^2 >= (m+1)w >= ((m+1)/(m-1))(x^2 + kappa y^2), so w^2 >= (2/(m-1)) x^2. The point (0,0) is in the range of the hypothesis, so
w <= Delta <= 1/(m+1) <= 1/4 and x >= 1-w >= 3/4. Hence 1/(m+1)^2 >= 9/(8(m-1)), which is false for m >= 3. QED

**Corollary.** For fixed y the minimum of (1-x)(1-y) + x^2 over real x is (1-y)(3+y)/4, which decreases for y >= 0. So (m+1)Delta <= L_B(4 - L_B)/4 suffices for the CMC.

**Proposition 3.** Let m = n = 3 and Delta = 9 Tr rho^2 - 1 <= 199/1000. Then rho satisfies the CMC.

*Proof.* Let D = 199/1000, z = max(z_A, z_B), r = sqrt(w). If z = 0 then x = y = 0. In that case replace z by any number in (0,1] in what follows only through the bound ||K||^2 <= 4.
Precisely, for z = 0 we need (1-w)^2 >= 4(D-w), and (1-w)^2 - 4(D-w) >= 1 - 4D + 2w > 0. Let z > 0.
By (3), q := x^2 + y^2 <= 2z^2 w. So x <= sqrt(2) r and 1-x-w >= 1 - sqrt(2 D) - D > 0, and the same for y. We must show F = (1-x-w)(1-y-w) - (4 - 3z/5)(D-w) >= 0.
Let s = x+y <= sqrt(2q) <= 2zr. Since xy = (s^2 - q)/2,

    (1-x-w)(1-y-w) = (1-w)^2 - s(1-w) + (s^2-q)/2 >= (1-w)^2 - s(1-w) + s^2/2 - z^2 w =: f(s).

f is convex with its minimum at s = 1-w.
*Case A, 2zr <= 1-w.* Then f(s) >= f(2zr) = (1-w-zr)^2, so F >= G(r,z) := (1-r^2-zr)^2 - (4-3z/5)(D-r^2).
If r < 1/10, then G >= (99/100 - z/10)^2 - 4D + (3/5)Dz. (The base is positive and r^2 >= 0.) This is at least (99/100)^2 - (198/1000)z - 4D + (3/5)Dz, which is linear in z and positive at z = 0 and z = 1.
If r >= 1/10, G is convex in z with dG/dz(z=1) = -2r(1-r-r^2) + (3/5)(D-r^2). This is negative: for r in [1/10,1/5] use 2r(1-r-r^2) >= (1/5)(1-1/5-1/25) > (3/5)(D-1/100),
and for r in [1/5, sqrt D] use sqrt D < 0.4462 and 2r(1-r-r^2) >= (2/5)(1-0.4462-0.4462^2) > (3/5)(D-1/25). So G(r,z) >= G(r,1) = p(r) := (1-r-r^2)^2 - (17/5)(D-r^2)
= r^4 + 2r^3 + (12/5)r^2 - 2r + 1 - (17/5)D. p is convex for r >= 0, so it lies above its tangent at r_0 = 0.2911, and that tangent is positive at r = 0.1 and at r = 0.4462.
*Case B, 2zr > 1-w.* Then 2 sqrt(w) > 1-w, which forces w > 0.17. Now f(s) >= (1-w)^2/2 - z^2 w >= (1-D)^2/2 - D > 4(D - 0.17) >= (4-3z/5)(D-w).
The numerical inequalities are checked with fractions (claim 3 of the program). QED

**Lemma 4 (spikes).** Let n >= m >= 3 and let phi be a unit vector. The state (1 + m|phi><phi|)/(d+m) satisfies the CMC.

*Proof.* We have sum_k Var_rho(A_k+B_k) - U_A - U_B = min over real c of Tr rho W_c, where W_c = sum_k (A_k+B_k+c_k)^2 - U_A - U_B. Now W_c >= -(U_A+U_B), and since A_k, B_k are traceless,
Tr W_c = n Tr S_A + m Tr S_B + d|c|^2 - d(U_A+U_B) >= n d_A + m d_B. By Lemma 2 (ii), U_A <= d_A and U_B <= d_B. This also holds if d_A or d_B is 0, because then the family vanishes. So
(d+m) Tr rho W_c = Tr W_c + m<phi|W_c|phi> >= n d_A + m d_B - m(d_A+d_B) = (n-m)d_A >= 0. QED

**Consequence (spike splitting).** Let rho have eigenvectors phi_i and eigenvalues lambda_i, not necessarily normalised. Let g >= 0, s_i = (lambda_i - g)_+, and
Y_i = min(lambda_i, g) - (sum_j s_j)/m. If all Y_i >= 0, then rho = sum_i s_i (1/m + |phi_i><phi_i|) + sum_i Y_i |phi_i><phi_i|. By Lemma 4 and convexity, rho satisfies the CMC if
Y = 0 or if the normalised spectrum Y satisfies Proposition 2 or 3.

## 4. Linear inequalities for APPT spectra

**Lemma 5.** Let rho be APPT with eigenvalues lambda_1 >= ... >= lambda_d, and let v be a vector in R^m with nonnegative entries. Let mu_1 <= ... <= mu_d be the numbers v_i^2 (i <= m), v_i v_j and -v_i v_j (i < j),
and d - m^2 zeros, in increasing order. Then sum_i lambda_i mu_i >= 0.

*Proof.* Let |v> = sum_i v_i |ii>. The operator |v><v|^Gamma = sum_{ij} v_i v_j |i j><j i| has the eigenvalues listed above. For each unitary U,
0 <= <v|(U rho U*)^Gamma|v> = Tr U rho U* |v><v|^Gamma. Choose U such that the eigenvector for lambda_i goes to the eigenvector for mu_i. QED

(This is the easy direction of Hildebrand's characterisation of APPT spectra.) For v = (1^k, 0^(m-k)) the list has j_k entries -1 and j_{k+1} entries +1, so for 2 <= k <= m

    (G_k)   lambda_1 + ... + lambda_{j_k} <= sum of the j_{k+1} smallest eigenvalues.

## 5. The analytic range

**Proposition 7.** Let N_0(m) = 41, 28, 24, 19, 19, 19, 18, 17, 17, 17, 17, 17, 16 for m = 3, ..., 15. If (m <= 15 and n >= N_0(m)) or (m >= 16 and n >= m), then every state whose spectrum satisfies
G_2, ..., G_m satisfies the CMC.

*Proof.* Let M = j_m and M' = j_{m+1}. As M + M' = m^2 <= d, the top M and the bottom M' positions are disjoint. Let mu = lambda_M and nu = lambda_{d+1-M'}. If nu = 0, then G_m gives M mu <= 0 and all sums vanish, a contradiction. Scale
the spectrum so that **nu = 1** and write mu = 1 + delta. By G_m, M mu <= M', so 0 <= delta <= 2/(m-1). Put s = (m-1)delta/2, a number in [0,1].
Let p_i = lambda_i - mu for i <= M, p_i = 0 for i > M, and r_i = 1 - lambda_{d+1-i} for i <= M'. Both sequences are nonnegative and decreasing. G_k says

    sum_{i<=j_k} p_i + sum_{i<=j_{k+1}} r_i <= j_{k+1} - j_k(1+delta) = k - j_k delta,    2 <= k <= m.      (5)

For k = m the right side is m - ms = m(1-s).

*Step 1, sum of squares.* Let z_i = p_i + r_i for i <= M', and Z(i) = z_1 + ... + z_i. By (5), Z(j_k) <= k for 2 <= k <= m, and Z(M') <= m. Let H be the piecewise linear function with H(0) = 0, H(1) = 2, H(2) = 3,
H((k^2-1)/2) = k+1 for 3 <= k <= m-1, constant after it reaches the value m. Its slopes are 2, 1, 1/2, then 2/(2k+1) on the piece from (k^2-1)/2 to ((k+1)^2-1)/2, then 0. So H is concave. We claim Z(i) <= H(i) for all integers i <= M'.
i = 1, 2: Z(1) <= 2 and Z(2) <= Z(3) <= 3. For i >= 3 choose k with j_k <= i <= j_{k+1}, 3 <= k <= m. If k = m, then Z(i) <= m, and H(i) = m because i >= j_m >= ((m-1)^2-1)/2 (for m = 3, H(i) = 3 for i >= 2).
Let k <= m-1. Z is concave with Z(0) = 0, so Z(i) <= (i/j_k)Z(j_k) <= 2i/(k-1), and Z(i) <= Z(j_{k+1}) <= k+1. Let t_k = (k^2-1)/2, which lies in [j_k, j_{k+1}]. For i >= t_k, H(i) >= H(t_k) = k+1 >= Z(i).
For i <= t_k the line 2i/(k-1) takes the value k+1 at t_k and has slope 2/(k-1). On [j_k, t_k] the slope of H is 2/(2k-1) (1/2 for k = 3), which is smaller. So 2i/(k-1) <= H(i) there.
Let y_i = H(i) - H(i-1), a decreasing nonnegative sequence. Summation by parts with decreasing nonnegative weights gives sum z_i^2 <= sum z_i y_i <= sum y_i^2. By Jensen on unit intervals sum y_i^2 <= integral of H'^2. Hence

    sum p_i^2 + sum r_i^2 <= sum z_i^2 <= S_m,   S_3 = 5,   S_m = 11/2 + sum_{k=3}^{m-2} 2/(2k+1)  (m >= 4).

*Step 2, the variance.* Let 1+u be the mean of the spectrum. Then sum(lambda_i - 1 - u)^2 = sum (lambda_i - 1)(lambda_i - mu) + d(mu - 1 - u)u. Eigenvalues between nu and mu contribute at most 0 to the first sum. The others contribute
p_i(p_i+delta) or r_i(r_i+delta). With (5) for k = m,

    (1+u)^2 Delta <= E/d + u(delta - u),    E = S_m + delta m(1-s) = S_m + 2ms(1-s)/(m-1).

*Step 3, the lowest eigenvalues.* Let R(i) = r_1 + ... + r_i. R is concave with R(j_{k+1}) <= k for 2 <= k <= m and R(m) <= m(1-s). So R(m) <= e_m, where e_m is the minimum over k of k (if m <= j_{k+1}) and of mk/j_{k+1} (if m > j_{k+1}).
The average of the m lowest eigenvalues is therefore at least L := max(s, L_0), L_0 = 1 - e_m/m > 0.

*Step 4, the condition.* The mean-one spectrum has L_B >= L/(1+u) (and L_B <= 1). The function l(4-l)/4 increases on [0,1]. After multiplication by (1+u)^2 the Corollary shows that the CMC holds if

    L(1+u) - L^2/4 - (m+1)u(delta-u) >= (m+1)E/d.                                         (6)

If u >= 0: minimising over u gives the lower bound L - L^2/4 - ((m+1)delta - L)_+^2/(4(m+1)) for the left side, and (m+1)delta = 2s(m+1)/(m-1).
If u < 0: only the r_i lower the mean below 1, so u >= -m(1-s)/d = -(1-s)/n, and -(m+1)u(delta-u) >= 0. The left side is at least L - L^2/4 - L(1-s)/n.
On the right, E <= S_m + m/(2(m-1)). So the CMC holds if for all s in [0,1]

    min{ L - L^2/4 - (2s(m+1)/(m-1) - L)_+^2/(4(m+1)),  L - L^2/4 - L(1-s)/n } >= ((m+1)/(mn)) (S_m + m/(2(m-1))).       (7)

*Step 5, finitely many values of s.* For s <= L_0 we have L = L_0, the first expression decreases in s and the second increases. For s >= L_0 we have L = s, and both are concave in s (the second one for n >= 4: its s^2 coefficient is 1/n - 1/4).
So it is enough to check the first expression at s = L_0 and s = 1 and the second at s = 0, L_0 and 1. If (7) holds for one n it holds for all larger n, since the left side does not decrease and the right side decreases.
For m = 3, ..., 15 and n = N_0(m) the check is done with fractions (claim 4 of the program).

*Step 6, m >= 16.* Take k = 5 in the definition of e_m: m >= 15 = j_6, so e_m <= m/3 and L_0 >= 2/3. Let c = ((m+3)/(m-1))^2/(4(m+1)) <= (19/15)^2/68 < 0.0237. For s <= L_0 the first expression in (7) is at least its value L_0 - (1/4+c)L_0^2 at s = L_0,
and for s >= L_0 it equals s - (1/4+c)s^2. As 2(1/4+c) < 1 this function increases on [0,1], so the first expression is at least 2/3 - (4/9)(1/4+c) > 0.545. The second expression is at least L(1-1/n) - L^2/4, which increases for L <= 1, so it is at least
2/3 - 1/9 - 2/(3n) >= 5/9 - 2/(3m). This is below 0.5556 - 0, and at m = 16 it equals 0.5138... . So both expressions are at least min(0.545, 5/9 - 2/(3m)) >= 5/9 - 2/48.
The right side of (7) is at most R(m) = ((m+1)/m^2)(S_m + m/(2(m-1))), and R(16) < 0.5073 < 5/9 - 2/48. R decreases for m >= 16: (m+1)/m^2 and m/(2(m-1)) decrease, and (m+1)S_m/m^2 decreases because S_m >= 7,
S_{m+1} - S_m = 2/(2m-1), and the required inequality (m+2)m^2 (S_m + 2/(2m-1)) <= (m+1)^3 S_m is equivalent to 2(m+2)m^2/(2m-1) <= S_m(m^2+3m+1), whose left side is below 2m^2 and whose right side is above 7m^2. QED

## 6. The remaining 152 pairs

The remaining pairs are 3 <= m <= 15 and m <= n < N_0(m). Fix a pair and a finite list V of vectors v. Let C be the cone of all decreasing nonnegative (lambda_1, ..., lambda_d) that satisfy the inequalities of Lemma 5 for v in V.
Every APPT spectrum lies in C.

**Lemma 6.** If for every extreme ray lambda^e of C all states with spectrum proportional to lambda^e satisfy the CMC, then all states with spectrum in C satisfy it.

*Proof.* Write lambda = sum_e c_e lambda^e with c_e >= 0. All vectors are decreasing, so a state with eigenvectors phi_i and spectrum lambda is the mixture, with weights proportional to c_e times the trace, of the states with the same eigenvectors and spectra
lambda^e. Use Lemma 1 (b). QED

*Computation of the extreme rays.* Write lambda = sum_i x_i (1^i, 0^(d-i)) with x_i >= 0. The inequality for v becomes sum_i g_v(i) x_i >= 0, where g_v(i) is the sum of the i smallest entries of the list mu for v. All data are integers. A ray x of
{x >= 0, G x >= 0} is extreme if and only if the submatrix of G with the tight rows and the columns of the support S of x has rank |S| - 1. So |S| <= 1 + |V|.
For |V| = 2 the program lists all supports of size 1, 2 and 3. For larger V it uses the double description method: after adding one inequality, the new cone is generated by the old extreme rays on the nonnegative side and by the combinations of one ray
on the positive and one on the negative side that lie on the boundary. From this generating set only the rays that pass the rank test are kept.

*Test of the extreme rays.* The minimum of h over the box is computed exactly: the best x for given y is min((1-y)/2, 1-L_A), and the remaining function of y is piecewise quadratic with one breakpoint. So the minimum is at y = 0, at the right end, at the breakpoint or at a vertex of a piece.

**Proposition 8.** For all 152 pairs every extreme ray of C passes. The lists V are:

| pairs | inequalities V | test |
|---|---|---|
| (3,3) | (1,1), (2,1), (1,1,1), (2,2,1), (3,2,2), (2,1,1), (3,3,1) | spike splitting, then Proposition 3 |
| (3,4) | (1,1), (2,1), (1,1,1), (2,2,1), (3,2,2) | spike splitting, then Proposition 2 |
| (3,5) | (1,1), (2,1), (1,1,1), (2,2,1) | spike splitting, then Proposition 2 |
| (3,6) | (1,1), (2,1), (1,1,1) | spike splitting, then Proposition 2 |
| (4,4), (4,5) | (1,1), (2,1), (1,1,1), (1,1,1,1) | spike splitting, then Proposition 2 |
| (5,5) | (1,1), (1,1,1), (1,1,1,1,1) | spike splitting, then Proposition 2 |
| the other 145 | G_k and G_m for one k in {2,3,4}, or G_2, G_3, G_m | Proposition 2 |

Proof: exact computation (claim 5 of the program). `runs/finite_pairs.csv` lists for each pair the inequalities, the number of rays and the largest value of (m+1)Delta / min h, or of Delta/(199/1000) for (3,3). All values are below 1. The largest is 0.99800
at (3,4). For the pairs with |V| = 2 all integers are below 2^53, only a few floating point operations follow, and the program demands a margin of 10^-6. All other pairs are done with fractions.

**Proof of the Theorem.** Lemma 5 gives all inequalities used. If n is in the range of Proposition 7, the CMC follows from it. Otherwise it follows from Lemma 6 and Proposition 8. QED

## 7. Remarks

1. The proof uses only finitely many of the APPT inequalities. So the CMC also holds for all states whose spectrum satisfies just these, a larger set.
2. By-product: by Proposition 2, for m = n >= 3 every state with (m+1)(m^2 Tr rho^2 - 1) <= 2/3 satisfies the CMC (the minimum of h over real x and 0 <= y is 2/3 for kappa = 1). No positivity of a partial transpose is assumed.
3. The CMC can detect PPT entangled states in general (arXiv:0803.0757). The theorem shows that it cannot do so for APPT states. It does not decide whether APPT states are separable.
4. Not covered: the criterion applied after local filtering, since a filtered APPT state need not be APPT, and criteria that are not implied by the CMC, such as symmetric extensions.

````

### TOOL RESULT  2026-12-25T12:58:58

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-25T13:00:11

````
command:
cd /WORK; date -u; cut -c1-170 /SCRATCH/task-output | grep -n "seed\|real\|CLAIM\|ALL" | head -50; cat runs/att.err | head -20; wc -l out/src/attack.py; cut -c1-260 out/src/attack.py | head -60; pgrep -fa attack.py | head
````

### TOOL RESULT  2026-12-25T13:00:11

````
Fri Dec 25 13:00:11 UTC 2026
grep: (standard input): binary file matches

real	0m5.429s
user	1m2.256s
sys	0m1.513s
37 out/src/attack.py
"""Independent adversarial search: minimise  sum_k Var_rho(A_k+B_k) - U_A - U_B  over operators and over the unitary orbit of rho.
A negative value (relative to the scale tr) would be a violation of the CMC. usage: attack.py m n seed K spectrum..."""
import sys, numpy as np
from scipy.optimize import minimize
m, n, seed, K = map(int, sys.argv[1:5]); lam = np.sort(np.array([float(x) for x in sys.argv[5:]]))[::-1]; d = m * n; lam /= lam.sum(); rng = np.random.default_rng(seed)
def sym(z): z = z + z.conj().transpose(0, 2, 1); return z - np.trace(z, axis1=1, axis2=2)[:, None, None] / z.shape[1] * np.eye(z.shape[1])
def low(A, P0):
    S = np.einsum('kij,kjl->il', A, A); best = None
    for p in P0:
        for _ in range(60):                       # self consistent iteration with shift, monotone for the concave part
            e = np.einsum('i,kij,j->k', p.conj(), A, p).real; H = S - 2 * np.einsum('k,kij->ij', e, A); w, V = np.linalg.eigh(H); q = V[:, 0]
            if abs(abs(q.conj() @ p) - 1) < 1e-13: break
            p = q
        e = np.einsum('i,kij,j->k', p.conj(), A, p).real; f = (p.conj() @ S @ p).real - e @ e
        if best is None or f < best[0]: best = (f, p, e)
    return best
def dvar(A, R, e): X = A @ R; return X + X.conj().transpose(0, 2, 1) - 2 * e[:, None, None] * R
def run(K):
    st = {}
    def unpack(x):
        x = x.reshape(2, -1); z = x[0] + 1j * x[1]; return sym(z[:K * m * m].reshape(K, m, m)), sym(z[K * m * m:].reshape(K, n, n))
    PA = [v / np.linalg.norm(v) for v in rng.normal(size=(6, m)) + 1j * rng.normal(size=(6, m))]; PB = [v / np.linalg.norm(v) for v in rng.normal(size=(6, n)) + 1j * rng.normal(size=(6, n))]
    def f(x):
        A, B = unpack(x); O = np.einsum('kij,ab->kiajb', A, np.eye(n)).reshape(K, d, d) + np.einsum('ij,kab->kiajb', np.eye(m), B).reshape(K, d, d); SO = np.einsum('kij,kjl->il', O, O)
        c = st.get('c', np.zeros(K))
        for _ in range(30):
            w, V = np.linalg.eigh(SO - 2 * np.einsum('k,kij->ij', c, O)); rho = (V * lam) @ V.conj().T; c2 = np.einsum('kij,ji->k', O, rho).real
            if np.abs(c2 - c).max() < 1e-10: break
            c = c2
        st['c'] = c = c2; val = np.trace(rho @ SO).real - c @ c; ua, pa, ea = low(A, PA); ub, pb, eb = low(B, PB)
        g = dvar(O, rho, c).reshape(K, m, n, m, n); gA = np.einsum('kiaja->kij', g) - dvar(A, np.outer(pa, pa.conj()), ea); gB = np.einsum('kiaib->kab', g) - dvar(B, np.outer(pb, pb.conj()), eb)
        s = (np.abs(A)**2).sum() / m + (np.abs(B)**2).sum() / n; F = (val - ua - ub) / s
        gA = (gA - F * 2 * A / m) / s; gB = (gB - F * 2 * B / n) / s; z = np.r_[sym(gA).ravel(), sym(gB).ravel()]; return F, np.r_[z.real, z.imag]
    x = rng.normal(size=2 * K * (m * m + n * n))
    for _ in range(2): x = minimize(f, x, jac=True, method='L-BFGS-B', options=dict(maxiter=90)).x; x = x + 1e-3 * rng.normal(size=x.size)
    return f(x)[0]
r = [run(K)]; print(m, n, 'K', K, 'seed', seed, 'spectrum', ' '.join('%.3g' % (x / lam[-1]) for x in lam), 'min', ' '.join('%.4f' % x for x in r), flush=True)
````

### TOOL CALL Bash  2026-12-25T13:00:27

````
command:
cd /WORK; mv out/runs/attack.log runs/attack_weak.log
python3 - <<'E'
p='out/src/attack.py'; s=open(p).read()
s=s.replace("usage: attack.py m n seed K spectrum...","usage: attack.py m n seed K spectrum...\nStarts: even seeds use Gaussian operators, odd seeds use independent random orthonormal families of traceless operators (the same rule for every spectrum).")
s=s.replace("    x = rng.normal(size=2 * K * (m * m + n * n))\n","""    x = rng.normal(size=2 * K * (m * m + n * n))
    if seed % 2:
        def fam(N):
            g = sym(rng.normal(size=(N * N - 1, N, N)) + 1j * rng.normal(size=(N * N - 1, N, N))).reshape(N * N - 1, -1)
            q = np.linalg.qr(np.c_[g.real, g.imag].T)[0].T; q = (q[:, :N * N] + 1j * q[:, N * N:]).reshape(-1, N, N); r = np.zeros((K, N, N), complex); r[:min(K, len(q))] = q[:K]; return r.ravel() / 2
        z = np.r_[fam(m), fam(n)]; x = np.r_[z.real, z.imag] + 1e-2 * rng.normal(size=x.size)
""").replace("range(2): x = mini","range(3): x = mini").replace("maxiter=90","maxiter=400")
open(p,'w').write(s)
E
python3 - > runs/jobs3 <<'E'
S=[(3,3,8,"5 1 1 1 1 1 1 1 1"),(3,3,8,"3 1 1 1 1 1 1 1 1"),(3,3,8,"2.7 2.7 2.7 2.7 2.7 1 1 1 1"),(3,3,8,"5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1"),(3,3,8,"2 2 2 2 1 1 1 1 1"),(3,4,8,"5.6 "*8+"2.4 2.4 2.4 1"),(4,4,15,"8"+" 1"*15),(4,4,15,"3"+" 1"*15)]
for m,n,K,l in S:
    for seed in (1,2,3,5)[:4 if m*n<16 else 3]: print(m,n,seed,K,l)
E
wc -l < runs/jobs3; export OMP_NUM_THREADS=1
time xargs -a runs/jobs3 -P 30 -L1 timeout 100 python3 -I out/src/attack.py > out/runs/attack.log 2> runs/att.err; tail -2 runs/att.err | cut -c1-200; sort out/runs/attack.log | cut -c1-150
````

### TOOL RESULT  2026-12-25T13:00:33

````
30

real	0m5.872s
user	1m35.812s
sys	0m1.639s
3 3 K 8 seed 1 spectrum 2 2 2 2 1 1 1 1 1 min 0.1522
3 3 K 8 seed 1 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.1331
3 3 K 8 seed 1 spectrum 3 1 1 1 1 1 1 1 1 min 0.1387
3 3 K 8 seed 1 spectrum 5 1 1 1 1 1 1 1 1 min 0.0458
3 3 K 8 seed 1 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.1420
3 3 K 8 seed 2 spectrum 2 2 2 2 1 1 1 1 1 min 0.2779
3 3 K 8 seed 2 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.2154
3 3 K 8 seed 2 spectrum 3 1 1 1 1 1 1 1 1 min 0.1595
3 3 K 8 seed 2 spectrum 5 1 1 1 1 1 1 1 1 min 0.0823
3 3 K 8 seed 2 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.2497
3 3 K 8 seed 3 spectrum 2 2 2 2 1 1 1 1 1 min 0.1536
3 3 K 8 seed 3 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.1312
3 3 K 8 seed 3 spectrum 3 1 1 1 1 1 1 1 1 min 0.1584
3 3 K 8 seed 3 spectrum 5 1 1 1 1 1 1 1 1 min 0.0878
3 3 K 8 seed 3 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.1452
3 3 K 8 seed 5 spectrum 2 2 2 2 1 1 1 1 1 min 0.1540
3 3 K 8 seed 5 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.1248
3 3 K 8 seed 5 spectrum 3 1 1 1 1 1 1 1 1 min 0.1600
3 3 K 8 seed 5 spectrum 5 1 1 1 1 1 1 1 1 min 0.0780
3 3 K 8 seed 5 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.1381
3 4 K 8 seed 1 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2090
3 4 K 8 seed 2 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2211
3 4 K 8 seed 3 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2051
3 4 K 8 seed 5 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2046
4 4 K 15 seed 1 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.1610
4 4 K 15 seed 1 spectrum 8 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.0519
4 4 K 15 seed 2 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.2646
4 4 K 15 seed 2 spectrum 8 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.1404
4 4 K 15 seed 3 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.1640
4 4 K 15 seed 3 spectrum 8 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.0497
````

### TOOL CALL Bash  2026-12-25T13:00:44

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > runs/diag.py <<'E'
import sys,types,numpy as np
s=open('out/src/attack.py').read()
i=s.index("    x = rng.normal(size=2 * K"); 
src=s[:i]+"    return f, unpack\n"
sys.argv=['a','3','3','1','8']+['5']+['1']*8
exec(src)
f,unpack=run(8)
# canonical: orthonormal traceless basis, B=+-conj
g=sym(rng.normal(size=(8,3,3))+1j*rng.normal(size=(8,3,3))).reshape(8,-1)
q=np.linalg.qr(np.c_[g.real,g.imag].T)[0].T; q=(q[:,:9]+1j*q[:,9:]).reshape(8,3,3)
def pack(A,B): z=np.r_[A.ravel()/2,B.ravel()/2]; return np.r_[z.real,z.imag]
for sg in (1,-1):
  x=pack(q,sg*q.conj()); print('canonical sign',sg,f(x)[0])
for eps in (1e-3,1e-2,.1,.3):
  x=pack(q,-q.conj())+eps*rng.normal(size=288); print('perturbed',eps,f(x)[0])
for t in range(4):
  x=rng.normal(size=288); F,G=f(x); v=rng.normal(size=288); h=1e-5; print('grad',G@v,(f(x+h*v)[0]-f(x-h*v)[0])/2/h)
from scipy.optimize import minimize
r=minimize(f,rng.normal(size=288),jac=True,method='L-BFGS-B',options=dict(maxiter=400)); print(r.fun,r.nit,r.message)
E
python3 -I runs/diag.py
````

### TOOL RESULT  2026-12-25T13:00:46

````
canonical sign 1 0.19581048826261
canonical sign -1 -0.05769230769230725
perturbed 0.001 -0.056266825928809286
perturbed 0.01 -0.028328943555036776
perturbed 0.1 0.2973191540124675
perturbed 0.3 0.4862102275654608
grad -0.1719291292091308 -0.1719297003127673
grad 0.14008623858421018 0.14008638379581217
grad -0.018095010971821715 -0.018090527015290903
grad -0.0815991302974094 -0.08159903739091146
0.1639634873338014 12 ABNORMAL:
````

### TOOL CALL Bash  2026-12-25T13:01:04

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
p='out/src/attack.py'; s=open(p).read()
i=s.index("    for _ in range(3): x = mini"); j=s.index("r = [run(K)]")
new='''    # The exact objective is not smooth (plain L-BFGS stalls), so optimise a soft minimum over sampled pure states with growing beta.
    def cloud(N, c): p = rng.normal(size=(c, N)) + 1j * rng.normal(size=(c, N)); return p / np.linalg.norm(p, axis=1)[:, None]
    def soft(A, p, beta):
        Ap = np.einsum('kij,cj->kci', A, p); e = np.einsum('ci,kci->kc', p.conj(), Ap).real; v = (np.abs(Ap)**2).sum((0, 2)) - (e * e).sum(0)
        t = np.exp(-beta * (v - v.min())); val = v.min() - np.log(t.mean()) / beta; t /= t.sum()
        R = np.einsum('c,ci,cj->ij', t, p, p.conj()); X = A @ R; return val, X + X.conj().transpose(0, 2, 1) - 2 * np.einsum('kc,ci,cj->kij', e * t, p, p.conj())
    def fs(x, beta, pa, pb):
        A, B = unpack(x); s = (np.abs(A)**2).sum() / m + (np.abs(B)**2).sum() / n; A = A / s**.5; B = B / s**.5
        O = np.einsum('kij,ab->kiajb', A, np.eye(n)).reshape(K, d, d) + np.einsum('ij,kab->kiajb', np.eye(m), B).reshape(K, d, d); SO = np.einsum('kij,kjl->il', O, O); c = np.zeros(K)
        for _ in range(30):
            w, V = np.linalg.eigh(SO - 2 * np.einsum('k,kij->ij', c, O)); rho = (V * lam) @ V.conj().T; c2 = np.einsum('kij,ji->k', O, rho).real
            if np.abs(c2 - c).max() < 1e-9: break
            c = c2
        ua, ga = soft(A, pa, beta); ub, gb = soft(B, pb, beta); g = dvar(O, rho, c2).reshape(K, m, n, m, n)
        gA = np.einsum('kiaja->kij', g) - ga; gB = np.einsum('kiaib->kab', g) - gb; q = (np.einsum('kij,kji', gA, A) + np.einsum('kij,kji', gB, B)).real
        z = np.r_[sym(gA - q * A / m).ravel(), sym(gB - q * B / n).ravel()] / s**.5; return np.trace(rho @ SO).real - c2 @ c2 - ua - ub, np.r_[z.real, z.imag]
    for beta in (10, 40, 160, 640):
        ca, cb = cloud(m, 300), cloud(n, 300); x = minimize(fs, x, args=(beta, ca, cb), jac=True, method='L-BFGS-B', options=dict(maxiter=120)).x
    return f(x)[0]            # exact objective at the end
'''
open(p,'w').write(s[:i]+new+s[j:])
E
time xargs -a runs/jobs3 -P 30 -L1 timeout 110 python3 -I out/src/attack.py > out/runs/attack.log 2> runs/att.err; tail -3 runs/att.err | cut -c1-200; sort out/runs/attack.log | cut -c1-150
````

### TOOL RESULT  2026-12-25T13:01:05

````
real	0m1.462s
user	0m22.266s
sys	0m1.548s
3 3 K 8 seed 1 spectrum 2 2 2 2 1 1 1 1 1 min 0.1379
3 3 K 8 seed 1 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.1751
3 3 K 8 seed 1 spectrum 3 1 1 1 1 1 1 1 1 min 0.0703
3 3 K 8 seed 1 spectrum 5 1 1 1 1 1 1 1 1 min -0.0557
3 3 K 8 seed 1 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.1419
3 3 K 8 seed 2 spectrum 2 2 2 2 1 1 1 1 1 min 0.1387
3 3 K 8 seed 2 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.1718
3 3 K 8 seed 2 spectrum 3 1 1 1 1 1 1 1 1 min 0.0713
3 3 K 8 seed 2 spectrum 5 1 1 1 1 1 1 1 1 min -0.0548
3 3 K 8 seed 2 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.1553
3 3 K 8 seed 3 spectrum 2 2 2 2 1 1 1 1 1 min 0.1396
3 3 K 8 seed 3 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.1512
3 3 K 8 seed 3 spectrum 3 1 1 1 1 1 1 1 1 min 0.0740
3 3 K 8 seed 3 spectrum 5 1 1 1 1 1 1 1 1 min -0.0520
3 3 K 8 seed 3 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.1461
3 3 K 8 seed 5 spectrum 2 2 2 2 1 1 1 1 1 min 0.1396
3 3 K 8 seed 5 spectrum 2.7 2.7 2.7 2.7 2.7 1 1 1 1 min 0.1925
3 3 K 8 seed 5 spectrum 3 1 1 1 1 1 1 1 1 min 0.0724
3 3 K 8 seed 5 spectrum 5 1 1 1 1 1 1 1 1 min -0.0535
3 3 K 8 seed 5 spectrum 5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1 min 0.1440
3 4 K 8 seed 1 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.1305
3 4 K 8 seed 2 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2141
3 4 K 8 seed 3 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2620
3 4 K 8 seed 5 spectrum 5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1 min 0.2237
4 4 K 15 seed 1 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.1112
4 4 K 15 seed 1 spectrum 8 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min -0.0890
4 4 K 15 seed 2 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.1036
4 4 K 15 seed 2 spectrum 8 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.6876
4 4 K 15 seed 3 spectrum 3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min 0.1039
4 4 K 15 seed 3 spectrum 8 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 min -0.0921
````

### TOOL CALL Bash  2026-12-25T13:01:55

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a[:50]; s=s.replace(a,b)
r("""If z = 0 then x = y = 0. In that case replace z by any number in (0,1] in what follows only through the bound ||K||^2 <= 4.
Precisely, for z = 0 we need (1-w)^2 >= 4(D-w), and (1-w)^2 - 4(D-w) >= 1 - 4D + 2w > 0. Let z > 0.
""","""If z = 0, then x = y = 0 by (3) and ||K||^2 <= 4,
so (2) needs only (1-w)^2 >= 4(D-w). This holds since (1-w)^2 - 4(D-w) >= 1 - 4D + 2w > 0. Let z > 0.
""")
r("This is below 0.5556 - 0, and at m = 16 it equals 0.5138... . So both expressions are at least min(0.545, 5/9 - 2/(3m)) >= 5/9 - 2/48.","This bound increases with m, and at m = 16 it is 5/9 - 2/48 < 0.514. So both expressions are at least 5/9 - 2/48.")
open(p,'w').write(s)
import re
print([l[:80] for l in s.splitlines() if ';' in l])
E
python3 - > runs/jobs4 <<'E'
for l in open('runs/jobs3'):
    t=l.split()
    if t[2]!='1': continue
    for seed in range(1,13): print(*t[:2],seed,*t[3:])
E
time timeout 100 xargs -a runs/jobs4 -P 30 -L1 python3 -I out/src/attack.py > out/runs/attack.log 2> runs/att.err; sort -o out/runs/attack.log out/runs/attack.log
python3 - <<'E'
import collections
D=collections.defaultdict(list)
for l in open('out/runs/attack.log'):
    a,b=l.split(' min '); t=a.split(); D[(t[0],t[1],' '.join(t[7:]))].append(float(b))
for k,v in D.items(): print(k,len(v),'min',min(v),'negative',sum(x<0 for x in v))
E
grep -n "2\*\*53\|1 << 53\|1e-6\|2 \*\* 53" out/verify.py | cut -c1-200; head -30 out/verify.py | cut -c1-220; cut -c1-260 out/check_output.txt
sort -t, -k5 -g -r out/runs/finite_pairs.csv | head -4 | cut -c1-150; wc -l out/runs/finite_pairs.csv; tail -25 out/log.md | cut -c1-200; grep -c . out/sources.md; cut -c1-150 out/sources.md; ls out out/src out/runs dl/final
````

### TOOL CALL Bash  2026-12-25T13:01:56

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-8555 | cut -c1-200 | tail -5; python3 -c "
import json;p=json.load(open('input/problem.json'))
for k,v in p.items(): print(k,':',str(v)[:900])"
````

### TOOL RESULT  2026-12-25T13:01:59

````
[]

real	0m3.297s
user	1m7.628s
sys	0m5.221s
('3', '3', '2 2 2 2 1 1 1 1 1') 12 min 0.1376 negative 0
('3', '3', '2.7 2.7 2.7 2.7 2.7 1 1 1 1') 12 min 0.145 negative 0
('3', '3', '3 1 1 1 1 1 1 1 1') 12 min 0.0701 negative 0
('3', '3', '5 1 1 1 1 1 1 1 1') 12 min -0.0558 negative 12
('3', '3', '5.8 5.8 5.8 5.8 5.8 5.8 5.8 1 1') 12 min 0.1365 negative 0
('3', '4', '5.6 5.6 5.6 5.6 5.6 5.6 5.6 5.6 2.4 2.4 2.4 1') 12 min 0.1001 negative 0
('4', '4', '3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1') 12 min 0.1028 negative 0
('4', '4', '8 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1') 12 min -0.0921 negative 8
4:Exact parts use Fractions, or integers below 2^53 followed by a few float operations with a margin of 1e-6."""
83:    assert float(Q.max()) * d < 2**53 and float(T.max())**2 < 2**53
212:        if best is None or q < best[4]: best = (m, n, "G%d+G%d" % ks, len(I), q, q < 1 - 1e-6)
262:ctrl = [iso(m, 1 / (m + 1) + .01) < -1e-6 and iso(m, 1 / (m + 1) - .01) > 1e-6 for m in (3, 4, 5)]
266:report(6, okl and mins > -1e-6 and all(ctrl) and c2 and c3, "Lemma 5 and ray lists (200 linear programs), Lemma 4 on random families (min %.3g), controls: isotropic states violate exactly above p=
#!/usr/bin/env python3
"""Checks for: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the covariance matrix criterion.
Run: python3 -I verify.py   (numpy, scipy).  Notation and lemma numbers follow proof.md.
Exact parts use Fractions, or integers below 2^53 followed by a few float operations with a margin of 1e-6."""
import itertools, math, sys, time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog, minimize
T0 = time.time(); RES = {}
def report(k, ok, txt):
    RES[k] = bool(ok); print("CLAIM %d: %s  %s  [%.0fs]" % (k, "PASS" if ok else "FAIL", txt, time.time() - T0), flush=True)
tri = lambda k: k * (k - 1) // 2

# ---------------------------------------------------------------- spectra and polytopes
def gvec(v, d):
    """g[i] = value of the inequality of Lemma 5 for the vector v on the spectrum (1^i, 0^(d-i))."""
    mu = [a * a for a in v]
    for a, b in itertools.combinations(v, 2): mu += [a * b, -a * b]
    mu = sorted(mu + [0] * (d - len(mu))); g = [0]
    for x in mu: g.append(g[-1] + x)
    return g
def rank(M):
    M = [r[:] for r in M]; k = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(k, len(M)) if M[i][c]), None)
        if p is None: continue
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, len(M)):
            if M[i][c]:
                a, b = M[k][c], M[i][c]; M[i] = [a * x - b * y for x, y in zip(M[i], M[k])]
CLAIM 2: PASS  Lemmas 2, 3 and Props 2, 3: 60 operator families (3 with m=n=3), min slack of the lemmas -3e-12, min normalised (variance sum - bound) on adversarial states 0.184  [3s]
CLAIM 3: PASS  Prop 3 exact inequalities hold, grid minimum 0.0032, control threshold 0.215 gives -0.0512 < 0  [3s]
CLAIM 4: PASS  Prop 7: thresholds N0 confirmed, base case m=16 exact, sampled m=n up to 199, control (3,40) not covered  [3s]
CLAIM 5: PASS  152 pairs, 798249 extreme spectra, largest ratio 0.9980 at (3,4) (must be < 1)  [29s]
CLAIM 6: PASS  Lemma 5 and ray lists (200 linear programs), Lemma 4 on random families (min 0.878), controls: isotropic states violate exactly above p=1/(m+1), spectrum (5,1^8) and the polytope G2+G4 for (4,4) are rejected  [30s]
CLAIM 1: PASS  Theorem: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the CMC. Follows from proof.md with the inputs of claims 3, 4 and 5  [30s]
ALL PASS
3,4,11+21+111+221+322 split,204,0.997993
8,10,G3+G8,4098,0.997350
4,11,G3+G4,717,0.993479
9,10,G3+G9,5146,0.986818
153 out/runs/finite_pairs.csv
# Log (UTC)

- 2026-12-24 22:52 Read the problem entry and the public issue search. No earlier solution.
- 2026-12-24 22:53 to 22:56 Opened the source papers. Derived the dual form of the criterion. The first optimiser failed its isotropic check at p = 0.3 (gave 0.75, exact value 1.2). Its results are di
- 2026
[... 2558 more characters cut ...]
````

### TOOL RESULT  2026-12-25T13:01:59

````
0 issue(s) name PC-8555
id : PC-008555
no : 8555
title : Covariance-matrix detection of entanglement in absolutely PPT states
summary : Can a test based on measurement correlations find entanglement in quantum states that pass another standard test after any global rotation?
statement : Let ρ be a density operator on a finite-dimensional bipartite Hilbert space A⊗B. It is absolutely PPT if (UρU†)^{T_B} is positive semidefinite for every unitary U on A⊗B, where T_B transposes the matrix indices of subsystem B. Form the real symmetric covariance matrix Γ of two complete orthonormal Hermitian operator bases acting locally on A and B. Its entries are the expectations of symmetrized products minus the products of the means. The Gittsovich–Gühne–Hyllus–Eisert criterion requires the existence of local matrices κ_A and κ_B, each a convex combination of covariance matrices of pure states on the corresponding subsystem, for which Γ − (κ_A ⊕ κ_B) is positive semidefinite. Do all absolutely PPT states satisfy this condition, or can the criterion detect entanglement in such a state? The unresolved dimensions have dim A and dim B both at least three.
field : quantum_information
sub : entanglement-theory
also : ['mathematical_physics', 'quantum_physics']
tags : ['entanglement witnesses', 'absolute PPT', 'covariance matrices', 'separability from spectrum']
type : conjecture
status : partially_resolved
recently_solved : False
year : 2014
evidence : E2
tier : open_problem
checked : 2026-12-05
sources : [{'title': 'Is absolute separability determined by the partial transpose?', 'venue': 'Quant. Inf. Comput. 15(7 & 8):0694-0720, 2015', 'year': 2014, 'url': 'https://arxiv.org/abs/1405.5853', 'role': 'posed'}, {'title': 'Is absolute separability determined by the partial transpose?', 'venue': 'Quant. Inf. Comput. 15(7 & 8):0694-0720, 2015', 'year': 2014, 'url': 'https://arxiv.org/abs/1405.5853', 'role': 'progress'}, {'title': 'On the separability of Bell-diagonal states with absolutely positive partial transposition', 'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2610.12000', 'role': 'progress'}]
verification : expert
still_open : Do all absolutely PPT states satisfy this condition, or can the criterion detect entanglement in such a state?
settled : [{'text': 'Separable Bell-diagonal APPT states automatically pass the covariance-matrix criterion. The result constrains 3×3 Weyl–Heisenberg and 4×4 Pauli lattice families.', 'url': 'https://arxiv.org/abs/2610.12000', 'locator': 'Sec. I, summary of the two state families, and Sec. III.4'}, {'text': 'Establishes a linear sufficient spectral condition for absolute separability and therefore for the covariance test on that inner spectral polytope.', 'url': 'https://arxiv.org/abs/2611.01492', 'locator': ''}]
difficulty : 2
importance : 1
entry_point : Search numerically over two-qutrit states with extremal absolutely PPT spectra for a violation of the covariance matrix criterion.
importance_why : It would settle whether a strong standard entanglement test can ever succeed on states that pass the transpose test after every global rotation.
````

### TOOL CALL Bash  2026-12-25T13:02:11

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 1405.5853 --grep "qubit" 2>/dev/null | cut -c1-260 | head -14
echo ----; python3 -I $P 1405.5853 --grep "covariance" | cut -c1-400 | head -6
echo ----; python3 -I $P 0803.0757 --grep "local uncertainty" | cut -c1-200 | head -8
sed -n 200,222p out/verify.py | cut -c1-230
UA='Mozilla/5.0 (compatible; generic-research-client)'; mkdir -p dl/last
curl -s -m 25 -A "$UA" 'https://api.github.com/search/issues?q=%22absolutely+PPT%22+covariance&per_page=10&sort=updated' -o dl/last/gi.json
curl -s -m 25 -A "$UA" 'https://zenodo.org/api/records?q=%22absolutely+PPT%22&size=15&sort=mostrecent' -o dl/last/z.json
python3 -I - dl/last <<'E'
import json,sys
g=json.load(open(sys.argv[1]+'/gi.json')); print(g.get('total_count'),g.get('message'))
for i in g.get('items',[]): print(i['updated_at'][:10],i['html_url'],i['title'][:90])
z=json.load(open(sys.argv[1]+'/z.json')); 
for h in z.get('hits',{}).get('hits',[]): print(h['created'][:10],h['id'],h['metadata']['title'][:100])
E
date -u
````

### TOOL CALL WebSearch  2026-12-25T13:02:12

````
query:
absolutely PPT states satisfy covariance matrix criterion proof local uncertainty relations all dimensions

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T13:02:12

````
query:
"absolutely PPT" "covariance matrix criterion" spectral condition purity bound github.io OR zenodo 2026

mode:
standard
````

### TOOL RESULT  2026-12-25T13:02:13

````
825: of two qubits,” Phys. Rev. A , vol. 64, p. 012316, 2001.
  863: N. Johnston, “Separability from spectrum for qubit–qudit states,” Phys.
----
  748: From Theorem 7 we see that there is an interval approximately equal to $[0.6373,0.6838)$ for which $\rho_{p}$ is absolutely PPT, but we do not know whether or not it is absolutely separable. In the $p=0.6373$ case, we have tried to detect entanglement in the state $U\rho_{p}U^{\dagger}$ for $10^{5}$
  754: Certainly the most notable open problem resulting from this work is to answer Question 1 , but other interesting questions also arise from our work. For instance, are there other separability criteria that can be shown to be incapable of detecting entanglement in absolutely PPT states? There are sep
 1064: separability conditions using the covariance matrix criterion,” Phys.
----
    7: We present a framework for deciding whether a quantum state is separable or entangled using covariance matrices of locally measurable observables. This leads to the covariance matrix criterion 
   60: cross norm or realignment criterion, the criterion based on local uncertainty
 1830: ## V Connection to local uncertainty relations
 1835: local uncertainty relations (LURs) [ 18 ] .
 1838: ###### Proposition V.1 (Criterion based on local uncertainty relations) .
 1872: ###### Proposition V.2 (Connection to local uncertainty relations) .
           (3, 5): [(1, 1), (2, 1), one(3), (2, 2, 1)], (3, 6): [(1, 1), (2, 1), one(3)], (4, 4): [(1, 1), (2, 1), one(3), one(4)],
           (4, 5): [(1, 1), (2, 1), one(3), one(4)], (5, 5): [(1, 1), one(3), one(5)]}
rows = []; pairs = [(m, n) for m in N0 for n in range(m, N0[m])]
for m, n in pairs:
    d = m * n
    if (m, n) in SPECIAL:
        R = rays_dd(d, SPECIAL[m, n]); q = max(quality(m, n, spectrum(d, r), True, F(199, 1000) if (m, n) == (3, 3) else None) for r in R)
        rows.append((m, n, "+".join("".join(map(str, v)) for v in SPECIAL[m, n]) + " split", len(R), float(q), q < 1)); continue
    best = None
    for ks in ((3, m), (4, m), (2, m)):
        if ks[0] >= ks[1]: continue
        I, W = rays_two(d, one(ks[0]), one(ks[1])); q = float(quality_vec(m, n, I, W).max())
        if best is None or q < best[4]: best = (m, n, "G%d+G%d" % ks, len(I), q, q < 1 - 1e-6)
        if best[5]: break
    if not best[5]:
        R = rays_dd(d, [one(2), one(3), one(m)]); q = max(quality(m, n, spectrum(d, r), False) for r in R)
        best = (m, n, "G2+G3+G%d" % m, len(R), float(q), q < 1)
    rows.append(best)
try:
    with open("runs/finite_pairs.csv", "w") as f:
        f.write("m,n,inequalities,rays,worst_ratio\n"); [f.write("%d,%d,%s,%d,%.6f\n" % r[:5]) for r in rows]
except OSError: pass
w = max(rows, key=lambda r: r[4])
2 None
2026-12-25 https://github.com/tomato414941/truth-mines/pull/811 All-dimension absolute two-copy Bose-symmetric extendibility of APPT Werner states
2026-12-17 https://github.com/tomato414941/truth-mines/pull/489 Prove all-dimension non-detection of absolutely PPT states by the trace-norm Covariance Ma
2026-12-17 25362643 Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PP
2026-12-18 25367702 Exact Purity Thresholds for Absolutely Positive Partial Transpose Bipartite States Across All Local 
2026-12-15 25233763 The purity threshold for absolutely PPT spectra in local dimension four is 14
2026-12-14 25192969 Weighted spectral identities, harmonic telescoping, and reduced quadratic threshold bounds for absol
2026-12-08 24980828 Three-eigenvalue counterexamples to the purity formula for absolutely PPT states
Fri Dec 25 13:02:13 UTC 2026
````

### TOOL RESULT  2026-12-25T13:02:18

````
Web search results for query: ""absolutely PPT" "covariance matrix criterion" spectral condition purity bound github.io OR zenodo 2026"

Links: [{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2408.11684"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.29197.pdf"},{"title":"Criteria of absolutely separability from spectrum for qudit-qudits states","url":"https://arxiv.org/html/2408.11684v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2410.22415"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2410.22415"},{"title":"Purity maxima, absolute separability, and spectral volumes of absolutely PPT states","url":"https://arxiv.org/pdf/2611.01492"},{"title":"On the maximum purity of absolutely separable bipartite states","url":"https://arxiv.org/pdf/2510.19508"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.02420"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2508.11308"},{"title":"Spectral Optimization for Absolutely PPT States: Purity, Entropy, and Volume Decay","url":"https://arxiv.org/pdf/2609.18568"}]

The search didn't find anything matching the exact phrase "covariance matrix criterion," and none of the results were on github.io or zenodo. The results are mostly arXiv papers on absolutely PPT (APPT) and absolutely separable (AS) states, which are the relevant area for "purity bound" and "spectral condition."

- **Definition:** Absolutely PPT states are those that stay PPT under any global unitary, so the property depends only on the spectrum. These sets are known, respectively, as separable from spectrum (SEPFS), also referred to as absolutely separable (AS); and PPT from spectrum (PPTFS), also called absolutely PPT (APPT).
- **Recent purity results:** A 2026 arXiv paper by Anh T. Tran, "Purity maxima, absolute separability, and spectral volumes of absolutely PPT states," derives the exact maximum purity of APPT states for m ⊗ n systems with n ≥ m ≥ 3 under dimension assumptions. It also gives an exact matrix criterion for APPT membership of full-rank spectra with three distinct eigenvalues.
- **Another recent paper:** "Spectral Optimization for Absolutely PPT States: Purity, Entropy, and Volume Decay" (arXiv 2609.18568) addresses the same topic, with an upper bound on purity stated as Theorem A.
- **Qubit case:** For two-qubit or qubit-qudit systems, a spectral criterion exists. One paper notes that the set of absolutely separable states is a subset of the set of absolutely PPT states and these two sets coincide in the case of the qubit-qudit system.

I didn't find the "covariance matrix criterion" phrasing in these results, so it may refer to a different paper or a different name for the same spectral condition. A follow-up search on the Tran paper or the 2609.18568 paper's references would be the most direct next step.


````

### TOOL RESULT  2026-12-25T13:02:19

````
Web search results for query: "absolutely PPT states satisfy covariance matrix criterion proof local uncertainty relations all dimensions"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1612.05215v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1612.05215v1"},{"title":"nottingham-repository.worktribe.com","url":"https://nottingham-repository.worktribe.com/OutputFile/911091"},{"title":"Gaussian entanglement revisited","url":"https://ar5iv.arxiv.org/html/1612.05215"},{"title":"Quantum correlations in composite systems under global unitary operations","url":"https://arxiv.org/pdf/1912.08285"},{"title":"Generating random Gaussian states","url":"https://arxiv.org/pdf/2401.13435"},{"title":"The geometry of absolute separability and other convex matrix properties from spectrum","url":"https://arxiv.org/pdf/2608.03390"},{"title":"Partial Traces and the Geometry of Entanglement; Sufficient Conditions for the Separability of Gaussian States","url":"https://arxiv.org/pdf/2003.13190"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/301649215.pdf"},{"title":"Criteria of absolutely separability from spectrum for qudit-qudits states","url":"https://arxiv.org/pdf/2408.11684"}]

The search didn't turn up a proof that absolutely PPT states satisfy the covariance matrix criterion for local uncertainty relations in all dimensions. The results cover related ground, though.

- **Definition:** A bipartite state is absolutely PPT if its unitary-rotated versions all pass the PPT test, which makes the property invariant under global unitaries. A bipartite state $\rho$ is called absolutely PPT (Positive Partial Transpose) iff for any unitary operator U, the state $\rho' = U\rho U^{\dagger}$ satisfies PPT criterion 3.3.
- **Known results:** One source says it was shown in [19] that the set of absolutely PPT states coincides with the set of absolutely separable states when m = 2 and n is arbitrary. The coincidence for m, n ≥ 3 was an open question in that source, which then proves that absolutely PPT states are also "absolutely realignable" in all dimensions.
- **Spectral characterization:** Hildebrand's characterization of absolutely PPT states uses a finite set of linear matrix inequalities on the eigenvalues, and a 2026 preprint reformulates it. The minimum number of such matrix inequalities grows exponentially as the dimensions increase.
- **Covariance matrices:** The covariance-matrix PPT results I found concern bosonic Gaussian states, not finite-dimensional local uncertainty relations. They are not the same setting.

Suggested next step: search for "local uncertainty relations absolutely separable" or "local uncertainty relations PPT entanglement criterion" to find the source you need.


````

### TOOL CALL Bash  2026-12-25T13:02:35

````
command:
cd /WORK; 
python3 -I - dl/last/gi.json <<'E'
import json,sys,re
g=json.load(open(sys.argv[1]))
for i in g['items']:
    b=i['body'] or ''; print(i['number'],i['updated_at'],len(b)); 
    for m in re.finditer(r'[^\n]*[Cc]ovariance[^\n]*',b): print('   ',m.group(0)[:260])
E
python3 -I /TOOLS/read_paper.py 1405.5853 --grep "arbitrary" | cut -c1-420 | head -6
(cd out && python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt)
cat > out/README.md <<'E'
# Absolutely PPT states always satisfy the covariance matrix criterion

**Question.** Do all absolutely PPT (APPT) states on C^m x C^n with m, n >= 3 satisfy the covariance matrix criterion (CMC) of Gittsovich, Gühne, Hyllus and Eisert,
or can the criterion detect entanglement in such a state?

**Answer.** They all satisfy it, in every dimension. The CMC, and equivalently every local uncertainty relation, never detects entanglement in an APPT state.
The proof is computer assisted. All but 152 pairs (m,n) are done by hand with a short check of rational inequalities. The 152 pairs are a finite exact computation.

## Claims

1. **Theorem.** Every APPT state on C^m x C^n, m, n >= 3, satisfies the CMC (full block matrix form, all operator families). It follows from `proof.md` with the inputs of claims 3, 4 and 5.
2. **Spectral criterion.** Let 3 <= m <= n and Delta = mn Tr rho^2 - 1. If (m+1) Delta <= (1-x)(1-y) + x^2 + (m-1)/(n-1) y^2 on the box 0 <= x <= 1-L_A, 0 <= y <= 1-L_B, then rho satisfies the CMC.
   L_A and L_B are the averages of the n and of the m smallest eigenvalues of mn rho. Example: m = n and (m+1)(m^2 Tr rho^2 - 1) <= 2/3. Proved in `proof.md`, tested here on random and adversarial states.
3. **Two qutrits.** 9 Tr rho^2 - 1 <= 199/1000 implies the CMC. The numerical inequalities of the proof are checked with fractions.
4. **Large range.** For m = 3,...,15 and n >= N_0(m) = 41, 28, 24, 19, 19, 19, 18, 17, 17, 17, 17, 17, 16, and for m >= 16 and all n >= m, APPT spectra meet the criterion of claim 2.
5. **Finite list.** For the remaining 152 pairs all 798249 extreme spectra of explicit polytopes that contain the APPT spectra pass. The largest ratio is 0.9980 (it must be below 1), at (3,4).
6. **Ingredients and controls.** The APPT inequalities, the completeness of the ray lists (200 linear programs) and the spike lemma are tested. Wrong inputs are rejected: isotropic states just above p = 1/(m+1),
   the spectrum (5,1^8), and a polytope with too few inequalities.

## Reproduce

`cd out && python3 -I verify.py` (numpy and scipy, about 30 s on one core, exit code 0 only if all claims pass). The saved output is `check_output.txt`.

## Files

- `proof.md`: the full proof. `verify.py`: the checker. `runs/finite_pairs.csv`: the table for the 152 pairs.
- `src/extreme_rays.cpp`: independent floating point enumeration of extreme rays (cross-check, not part of the proof).
- `src/attack.py`, `runs/attack.log`: independent search for a violation over operators and global unitaries (evidence, not part of the proof). It finds the violation of the two
  isotropic control spectra in 20 of 24 runs, and no violation for six spectra that satisfy the inequalities G_k in 72 runs.

## What is new and what stays open

The closest earlier result is the trace norm version of the CMC for APPT states in all dimensions (truth-mines pull request 489). That is one weaker consequence of the CMC. Its text says that the full block matrix criterion remains open.
Before that, arXiv:1405.5853 proved the statement for the realignment criterion and named covariance matrix criteria as an unanswered case. Here the full criterion is settled.

Open: whether APPT states are separable, the CMC after local filtering, and symmetric extensions. The 152 pairs have no proof by hand.
E
date -u; ls -d out/src/__pycache__ 2>/dev/null
````

### TOOL RESULT  2026-12-25T13:03:04

````
Exit code 2
811 2026-12-25T12:55:32Z 24062
    > *"For instance, are there other separability criteria that can be shown to be incapable of detecting entanglement in absolutely PPT states? There are separability criteria such as those based on covariance matrices [55] and symmetric extensions [56] for whic
489 2026-12-17T13:37:17Z 28349
    Provides partial progress in Lean 4 on the covariance-matrix open question posed in Section 7 (Outlook) of S. Arunachalam, N. Johnston, and V. Russo, *"Is Absolute Separability Determined by the Partial Transpose?"*, *Quantum Information & Computation* **15**(
    > "For instance, are there other separability criteria that can be shown to be incapable of detecting entanglement in absolutely PPT states? There are separability criteria such as those based on covariance matrices [55] and symmetric extensions [56] for which
    Here `[55]` is O. Gittsovich, O. Gühne, P. Hyllus, and J. Eisert, *"Unifying several separability conditions using the covariance matrix criterion"*, *Phys. Rev. A* **78**, 052319 (2008) ([arXiv:0803.0757v3](https://arxiv.org/abs/0803.0757v3)). We prove uncond
    **Scope boundary:** This formalizes non-detection by the trace-norm consequence (Proposition IV.2, Eq. (42)) of the Covariance Matrix Criterion, not the full block-matrix Covariance Matrix Criterion $\gamma(\rho) \ge \kappa_A \oplus \kappa_B$ (Proposition III.
    - **Closest prior result (`arXiv:1405.5853v3`, Section 5.1, Theorem 1 & Section 7):** Arunachalam, Johnston, and Russo proved that the realignment / CCNR criterion $\|R(\rho)\|_{\mathrm{Tr}} \le 1$ holds for all absolutely PPT states, and asked in Section 7 wh
    - **Proof method, purity helper, and internal $2 \otimes 2$ step:** In dimensions $(m, n) \ne (2, 2)$, we linearize both sides of Eq. (42) with zero algebraic loss via a state-shifted Legendre witness family $W(\alpha)$ and combine an orthogonal Frobenius boun
    To certify exact model fidelity of `crossCovarianceMatrix`, `nuclearNorm`, `IsOrthonormalHermitianFamily`, and `IsSeparableState`:
    1. **Separable soundness (`nuclearNorm_crossCovarianceMatrix_sq_le_of_isSeparableState` in `LegendreCovarianceWitness.lean`):** Formalizes Proposition IV.2, Eq. (42) of Gittsovich et al. (*Phys. Rev. A* **78**, 052319 (2008)) for all separable states $\rho$ ac
    2. **Entanglement detection non-vacuity (`bellState_violates_covarianceMatrixCriterion` in `TwoQubitCovariancePPT.lean`):** Certifies on the 2-qubit Bell state $|\Phi^+\rangle\langle\Phi^+|$ and complete 4-element Pauli-identity basis `pauliBasis4` that $\|C\|
    3. **APPT instantiation check (`wernerState_lowerBoundary_satisfies_covarianceMatrixCriterion` in `Main.lean`):** Instantiates the theorem at the lower APPT boundary Werner state $\rho_n(-1/(n-1))$ ($n \ge 3$, strictly below $-1/n$; non-vacuity check, not a se
    - `TruthMines.AbsolutePPTSeparability.nuclearNorm_crossCovarianceMatrix_sq_le_of_isAbsolutelyPPT` (`CovarianceMatrixAPPT.lean`)
    - `TruthMines.AbsolutePPTSeparability.not_covarianceMatrixCriterion_violation_of_isAbsolutelyPPT` (`CovarianceMatrixAPPT.lean`)
    - `TruthMines.AbsolutePPTSeparability.twoQubit_nuclearNorm_crossCovarianceMatrix_sq_le_of_isPPT` (`TwoQubitCovariancePPT.lean`)
    - `TruthMines.AbsolutePPTSeparability.cmcLegendreWitness_pauli3_eq_proj_add_pt` (`TwoQubitCovariancePPT.lean`)
    - `TruthMines.AbsolutePPTSeparability.bellState_violates_covarianceMatrixCriterion` (`TwoQubitCovariancePPT.lean`)
    - `TruthMines.AbsolutePPTSeparability.nuclearNorm_crossCovarianceMatrix_sq_le_of_isSeparableState` (`LegendreCovarianceWitness.lean`)
    - `TruthMines.AbsolutePPTSeparability.cmcLegendreWitness_frobenius_le_three` (`LegendreCovarianceWitness.lean`)
    - `TruthMines.AbsolutePPTSeparability.allDimensionTraceNormCovarianceMatrixAPPTNonDetection_proved` (`Questions.lean`)
    - Terms: queries=['covariance matrix criterion absolutely PPT', 'Arunachalam Johnston Russo covariance matrices', 'absolute separa
[... 4426 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:03:34

````
command:
cd /WORK
python3 -I - <<'E'
import json,subprocess,platform,numpy,scipy
p='out/proof.md'; s=open(p).read()
a="For min(m,n) = 2 the same is known, because there APPT states are absolutely separable. So"
assert a in s; s=s.replace(a,"For min(m,n) = 2 the same is known, because there APPT states are absolutely separable (a theorem of Johnston, as reported in the introduction of arXiv:1405.5853). So"); open(p,'w').write(s)
gcc=subprocess.run(['gcc','-dumpfullversion'],capture_output=True,text=True).stdout.strip()
log=open('out/log.md').read().rstrip()+"""
- 2026-12-25 12:28 to 12:54 (times of single steps not recorded) Main work of the second session, in this order.
  Structure lemmas for one operator family (Gram matrix bound, Haar moments, third moment) and the spectral criterion (Prop. 2).
  Dead end: the first ray enumeration clipped negative values and gave false passes. Discarded and replaced.
  Dead end: the polytope from G_2 and G_m alone is too weak for several pairs, for example (4,4). Other inequalities were added.
  Dead end: the purity bound alone is too weak in small dimensions. The spike lemma (Lemma 4) and splitting closed (3,3) to (5,5).
  Dead end: ray lists for more than three inequalities were incomplete in the C++ program. The checker uses double description with an exact rank test.
  Analytic range (Prop. 7) proved, 152 pairs remain. All of them pass.
- 2026-12-25 12:54 Public issue search: 0 issues. Prior-work search repeated (web, GitHub, Zenodo, arXiv listing): no proof or counterexample for the full criterion.
- 2026-12-25 before 13:00 Checker finished, all six claims pass in 30 s. One loose step in the two-qutrit proof was replaced by the exact case distinction A/B.
- 2026-12-25 13:00 The independent search for a violation failed its own control: it stayed positive on isotropic states that violate the criterion. Its results were discarded.
  Cause: the objective is not smooth and the optimiser stalled after about 12 steps (function value and gradient were correct). More iterations and other starts did not help.
- 2026-12-25 13:01 Search rewritten with a smoothed objective and an exact final value. Controls: violation found in 12 of 12 (3x3) and 8 of 12 (4x4) runs.
  Six spectra that satisfy the inequalities G_k: 72 runs, no violation, smallest normalised value 0.0701. Only this version is kept.
- 2026-12-25 13:02 Final public issue search (0 issues) and final prior-work search (GitHub, Zenodo, two web searches). Nothing on the full criterion. One pull request updated today concerns symmetric extensions of Werner states.
- 2026-12-25 13:03 Checker rerun after the write-up of the proof: all pass. README, sources and result file written.
"""
open('out/log.md','w').write(log)
src=open('out/sources.md').read().rstrip()+"""

Second session (2026-12-25):

- https://arxiv.org/abs/1405.5853 : introduction (APPT equals absolutely separable for m = 2, reported there from Johnston's paper) and the outlook, which names covariance matrix criteria as an unanswered case.
- https://arxiv.org/abs/0803.0757 : Sec. V, Prop. V.2 (equivalence with local uncertainty relations).
- https://arxiv.org/abs/2408.11684 : abstract, Theorem 1 and conclusions (4 x n spectra). No statement on the covariance matrix criterion.
- https://arxiv.org/abs/2612.34897 : abstract and Sec. II.2. It says that equality of APPT and absolutely separable states is an open question in general dimensions.
- https://arxiv.org/abs/2605.29197 : abstract and headings only.
- https://github.com/tomato414941/truth-mines/pull/489 : README text again. It proves the trace norm consequence and says that the full block matrix criterion stays open.
- https://github.com/tomato414941/truth-mines/pull/811 : title and the lines of the text on covariance matrices only. Symmetric extensions of Werner states.
"""
open('out/sources.md','w').write(src)
r=dict([setup field],claim="full solution",
title="Every absolutely PPT state satisfies the covariance matrix criterion, in all local dimensions",
open_part="The question whether all absolutely PPT states with both local dimensions at least three satisfy the full covariance matrix criterion, or whether the criterion can detect entanglement in one. It is answered completely: all of them satisfy it.",
builds_on="None",
result="Every absolutely PPT state on $C^m \\otimes C^n$ with $m,n \\ge 3$ satisfies the Gittsovich-Gühne-Hyllus-Eisert covariance matrix criterion in its full block matrix form. Equivalently, no local uncertainty relation detects entanglement in such a state. The proof first gives a spectral condition for any state with $m \\le n$: with $\\Delta = mn Tr \\rho^2 - 1$ and $L$ the average of the $m$ smallest eigenvalues of $mn\\rho$, the inequality $(m+1)\\Delta \\le L(4-L)/4$ implies the criterion, and a sharper two-parameter form is also proved. It then shows that finitely many linear inequalities valid for all absolutely PPT spectra imply the sharper condition, directly or after a convex splitting. This is done analytically for all $m \\ge 16$ and for $3 \\le m \\le 15$ with $n \\ge N_0(m)$, where $N_0(3)=41$, $N_0(4)=28$ and $N_0(15)=16$. For the remaining 152 pairs $(m,n)$ all 798249 extreme spectra of explicit polytopes containing the absolutely PPT spectra are checked, and the largest ratio is below 0.9981 where 1 is the limit. For two qutrits the proof uses a separate bound: $9 Tr \\rho^2 - 1 \\le 0.199$ implies the criterion.",
checker_note="verify.py checks the rational inequalities of the proof, enumerates and tests all extreme spectra for the 152 pairs (fractions, or exact integers followed by floating point with a margin of 1e-6), and rejects several wrong inputs. An independent search over operators and global unitaries finds the violation of isotropic control states in 20 of 24 runs and none for six spectra allowed by the inequalities in 72 runs.",
sources=["S. Arunachalam, N. Johnston, V. Russo, arXiv:1405.5853, https://arxiv.org/abs/1405.5853, the open question (outlook), the realignment result (Theorem 1) and the case m = 2",
"O. Gittsovich, O. Gühne, P. Hyllus, J. Eisert, arXiv:0803.0757, https://arxiv.org/abs/0803.0757, definition of the criterion and equivalence with local uncertainty relations (Prop. V.2)",
"arXiv:2611.01492, https://arxiv.org/abs/2611.01492, inequalities for absolutely PPT spectra (eq. (1.1), Lemma 2.2), compared with Lemma 5",
"arXiv:2610.12000, https://arxiv.org/abs/2610.12000, abstract and Theorem 1, earlier progress on Bell-diagonal states",
"arXiv:2611.01306, https://arxiv.org/abs/2611.01306, Theorem A, purity bound for qutrit-qudit systems, for comparison",
"arXiv:2408.11684, https://arxiv.org/abs/2408.11684, abstract, Theorem 1 and conclusions, for comparison",
"arXiv:2612.34897, https://arxiv.org/abs/2612.34897, Sec. II.2, status of absolute separability",
"truth-mines pull request 489, https://github.com/tomato414941/truth-mines/pull/489, closest earlier result (trace norm version)",
"a22886/low-dim-ASEP-APPT, https://github.com/a22886/low-dim-ASEP-APPT, claimed separability result in low dimension, not used and not checked"],
software="Python %s, numpy %s, scipy %s, gcc %s"%(platform.python_version(),numpy.__version__,scipy.__version__,gcc),
notes=["Method: dual form with operator families, moment bounds for one family, convex reduction to extreme spectra, exact finite check.",
"Hypotheses: finite dimensions, m, n >= 3. The case min(m,n) = 2 was known.",
"The proof is computer assisted for 152 pairs (m,n). The other pairs need only a few rational inequalities.",
"Closest earlier result: truth-mines pull request 489 proves the weaker trace norm consequence of the criterion for all dimensions and leaves the full block matrix criterion open. New here: the full criterion, and a spectral condition that implies it.",
"A public claim that absolutely PPT two-qutrit states are separable would imply the 3x3 case. It is not used here and was not checked.",
"Open: whether absolutely PPT states are separable, the criterion after local filtering, and symmetric extensions."],[setup field])
assert len(r['title'])<=110
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
import re,glob
for f in glob.glob('out/*.md')+['out/summary.json']+glob.glob('out/src/*')+['out/verify.py','out/check_output.txt']:
    t=open(f).read()
    if re.search(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|/lvm',t): print('NAME',f)
    if f.endswith(('md','json','txt')):
        for l in t.splitlines():
            if ';' in l: print('SEMI',f,l[:120])
print(r['software'])
E
printf '\n## FINAL (13:04 UTC 25 Dec)\nAll deliverables in out/ written. attack.py fixed (smoothed objective, controls work). Verdict [setup value], full solution.\n' >> notes.md
which python3; du -sh out; ls out out/src out/runs; pgrep -f attack.py | wc -l; date -u; grep -n "claimed\|low-dim" out/sources.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T13:03:34

````
Python 3.12.9, numpy 2.3.4, scipy 1.16.3, gcc 11.4.0
/PYTHON/bin/python3
108K	out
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
attack.log
finite_pairs.csv

out/src:
attack.py
extreme_rays.cpp
0
Fri Dec 25 13:03:34 UTC 2026
11:- https://github.com/a22886/low-dim-ASEP-APPT : README, abstract and introduction of main.tex. Claimed proof that absolutely PPT equals absolutely separable for two qutrits (not checked here).
````

## ASSISTANT  2026-12-25T13:03:37

Done.

## USER  2026-12-25T13:15:39

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T13:15:41

````
command:
cd /WORK; date -u; ls -la --time-style=full-iso . out | cut -c20-150; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-25T13:15:41

````
Fri Dec 25 13:15:41 UTC 2026


an user  4096 2026-12-25 13:15:38.807713896 +0000 .
an user 24576 2026-12-25 13:13:00.205159884 +0000 ..
an user 12229 2026-12-25 13:15:38.807713896 +0000 [setup file]
an user  7233 2026-12-24 23:05:58.467233784 +0000 notes_statement.md
an user  4096 2026-12-25 13:02:11.596919607 +0000 dl
an user  4096 2026-12-24 22:18:21.550692768 +0000 input
an user  6834 2026-12-25 13:03:34.813811257 +0000 notes.md
an user  4096 2026-12-25 13:03:34.797811087 +0000 out
an user  5556 2026-12-24 23:05:58.467233784 +0000 notes_plan.md
an user  6612 2026-12-25 12:28:28.011339176 +0000 notes_literature.md
an user  9349 2026-12-25 13:15:38.803713834 +0000 notes_review.md
an user  4096 2026-12-25 13:01:55.808750474 +0000 runs
an user  4096 2026-12-25 12:55:29.236613871 +0000 scripts



 user  4096 2026-12-25 13:03:34.797811087 +0000 .
 user  4096 2026-12-25 13:15:38.807713896 +0000 ..
 user  3309 2026-12-25 13:03:04.953491279 +0000 README.md
 user   924 2026-12-25 13:03:04.909490807 +0000 check_output.txt
 user  3471 2026-12-25 13:03:34.797811087 +0000 log.md
 user 21745 2026-12-25 13:03:34.789811001 +0000 proof.md
 user  4253 2026-12-25 13:03:34.797811087 +0000 summary.json
 user  4096 2026-12-25 13:00:27.895808910 +0000 runs
 user  2807 2026-12-25 13:03:34.797811087 +0000 sources.md
 user  4096 2026-12-25 12:55:29.248614000 +0000 src
 user 18925 2026-12-25 12:55:29.228613786 +0000 verify.py
 104 1604 9349 notes_review.md
[setup line removed]
Closest earlier result: truth-mines pull request 489 (github.com/tomato414941/truth-mines/pull/489, merged 2026-12-15): every absolutely PPT state, all m, n >= 2, satisfies the trace-norm consequence of the covariance matrix criterion (Eq. (42) of arXiv:0803.0757). Its text says the full block-matrix criterion stays open for m, n >= 3.
[setup line removed]

# Review report on PC-8555: absolutely PPT states and the covariance matrix criterion

## Does it settle the whole question?

The question, part by part:

1. "Do all absolutely PPT states satisfy this condition" (existence of kappa_A, kappa_B, convex combinations of pure-state covariance
   matrices, with Gamma - (kappa_A + kappa_B) positive semidefinite). Settled. The Theorem of proof.md says yes for every m, n >= 3.
2. "or can the criterion detect entanglement in such a state?" Settled. It cannot.
3. "The unresolved dimensions have dim A and dim B both at least three." Settled for all of them. Proposition 7 covers m >= 16 with all
   n >= m, and 3 <= m <= 15 with n >= N_0(m). Proposition 8 covers the other 152 pairs. The two factors can be exchanged, so m <= n is no loss.

Nothing was narrowed. The criterion is the full block-matrix form with general observables (not the trace-norm form, not a fixed family).
The covariance matrix is the symmetrised one. "For all" is not turned into "for large". No hypothesis is added. The filtered version of the
criterion is not part of the question, and the submission says it is not covered. So "full solution" is the right claim type.

## What I checked and how

Statement. Same model, same quantity and same conventions as the problem. Identity components of the operator bases drop out of every
covariance, so the restriction to traceless A_k, B_k is harmless.

Proof, line by line (all steps rederived by hand, then tested with my own code in `ref/`).

- Lemma 1
[... 7410 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:15:42

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-8555 | cut -c1-200 | tail -5; wc out/proof.md; grep -n "^#\|^\*\*" out/proof.md | cut -c1-140
````

### TOOL RESULT  2026-12-25T13:15:42

````
0 issue(s) name PC-8555
  244  4362 21745 out/proof.md
1:# Absolutely PPT states always satisfy the covariance matrix criterion
3:## 0. Statement and conventions
10:**Theorem.** Let m, n >= 3 and let rho be absolutely PPT on C^m x C^n. Then rho satisfies the CMC. So the CMC never detects entanglement
23:## 1. Dual form and convexity
25:**Lemma 1.** (a) rho satisfies the CMC if and only if for all finite families of Hermitian A_k on C^m and B_k on C^n (same index set)
40:## 2. Structure of one family
54:**Lemma 2.** Let G^A_{kl} = Tr a_k a_l (real, symmetric, positive semidefinite). Then
71:**Lemma 3.** Let K = sum_k a_k x b_k. Then ||K||^2 = Tr G^A G^B <= 1 + min(m u_A, n u_B) <= m + 1. For m = n = 3 also ||K||^2 <= 4 - (3/5
75:**Reduction to numbers.** Let Delta = d Tr rho^2 - 1. Write alpha = rho_A - 1/m, beta = rho_B - 1/n and rho = 1/d + alpha x 1/n + 1/m x b
95:## 3. Spectral conditions that imply the CMC
97:**Proposition 2.** Let 3 <= m <= n, kappa = (m-1)/(n-1) and h(x,y) = (1-x)(1-y) + x^2 + kappa y^2. If
113:**Corollary.** For fixed y the minimum of (1-x)(1-y) + x^2 over real x is (1-y)(3+y)/4, which decreases for y >= 0. So (m+1)Delta <= L_B
115:**Proposition 3.** Let m = n = 3 and Delta = 9 Tr rho^2 - 1 <= 199/1000. Then rho satisfies the CMC.
133:**Lemma 4 (spikes).** Let n >= m >= 3 and let phi be a unit vector. The state (1 + m|phi><phi|)/(d+m) satisfies the CMC.
139:**Consequence (spike splitting).** Let rho have eigenvectors phi_i and eigenvalues lambda_i, not necessarily normalised. Let g >= 0, s_i
143:## 4. Linear inequalities for APPT spectra
145:**Lemma 5.** Let rho be APPT with eigenvalues lambda_1 >= ... >= lambda_d, and let v be a vector in R^m with nonnegative entries. Let mu
155:## 5. The analytic range
157:**Proposition 7.** Let N_0(m) = 41, 28, 24, 19, 19, 19, 18, 17, 17, 17, 17, 17, 16 for m = 3, ..., 15. If (m <= 15 and n >= N_0(m)) or (
205:## 6. The remaining 152 pairs
210:**Lemma 6.** If for every extreme ray lambda^e of C all states with spectrum proportional to lambda^e satisfy the CMC, then all states w
222:**Proposition 8.** For all 152 pairs every extreme ray of C passes. The lists V are:
237:**Proof of the Theorem.** Lemma 5 gives all inequalities used. If n is in the range of Proposition 7, the CMC follows from it. Otherwise
239:## 7. Remarks
````

## ASSISTANT  2026-12-25T13:15:47

The review has no fatal problems, only eight minor ones. I'll look at the checker sections they touch before editing.

### TOOL CALL Bash  2026-12-25T13:15:48

````
command:
cd /WORK; sed -n '62,120p;160,190p;218,275p' out/verify.py | cut -c1-330; grep -n "Prop" out/verify.py out/README.md out/log.md out/summary.json out/src/* | cut -c1-170; grep -n "R(i)\|R(m)" out/proof.md; cat out/sources.md | cut -c1-330
````

### TOOL RESULT  2026-12-25T13:15:48

````
k = g[o, a] * x + g[o, b] * y >= 0
        out.append(np.c_[a, b, b, x, y, 0 * x][k])
    for a in n[:-2]:                      # support a<b<c, both tight
        b, c = [t.ravel() + a + 1 for t in np.triu_indices(d - a, 1)]
        X = np.c_[g[0, b] * g[1, c] - g[0, c] * g[1, b], g[0, c] * g[1, a] - g[0, a] * g[1, c], g[0, a] * g[1, b] - g[0, b] * g[1, a]]
        s = (X > 0).all(1) | (X < 0).all(1)
        out.append(np.c_[0 * b[s] + a, b[s], c[s], abs(X[s])])
    Z = np.concatenate(out); return Z[:, :3], Z[:, 3:]

# ---------------------------------------------------------------- Proposition 2 (criterion h)
def hmin(X, Y, k):
    """min of h(x,y)=(1-x)(1-y)+x^2+k y^2 on [0,X]x[0,Y] (exact for Fractions). x is eliminated, the rest is piecewise quadratic."""
    def h(y):
        x = min((1 - y) / 2, X); return (1 - x) * (1 - y) + x * x + k * y * y
    c = [0 * Y, Y, 1 - 2 * X, (1 - X) / (2 * k)] + ([1 / (4 * k - 1)] if 4 * k > 1 else [])
    return min(h(min(Y, max(0 * Y, y))) for y in c)
def quality_vec(m, n, I, W):
    """(m+1) Delta / min h for all rays, without spike splitting. Integers stay below 2^53, checked."""
    d = m * n; T = (I * W).sum(1); Q = np.zeros(len(I), dtype=np.int64)
    for a in range(3):
        for b in range(3): Q += W[:, a] * W[:, b] * np.minimum(I[:, a], I[:, b])
    assert float(Q.max()) * d < 2**53 and float(T.max())**2 < 2**53
    A = (W * np.maximum(0, I - (d - n))).sum(1); B = (W * np.maximum(0, I - (d - m))).sum(1)
    De = (d * Q - T * T) / (T * T); X = 1 - A * m / T; Y = 1 - B * n / T; k = (m - 1) / (n - 1)
    def h(y):
        x = np.minimum((1 - y) / 2, X); return (1 - x) * (1 - y) + x * x + k * y * y
    c = [0 * Y, Y, 1 - 2 * X, (1 - X) / (2 * k)] + ([0 * Y + 1 / (4 * k - 1)] if 4 * k > 1 else [])
    return (m + 1) * De / np.min([h(np.clip(y, 0, Y)) for y in c], axis=0)
def spectrum(d, ray):
    lam = [0] * d
    for i, c in ray:
        for j in range(i): lam[j] += c
    return lam
def quality(m, n, lam, split, thr=None):
    """Best ratio over the spike thresholds g (Lemma 4). thr: purity threshold of Proposition 3 instead of h. Exact."""
    d = m * n; best = F(10**6); lv = sorted(set(lam))
    gs = lv + [a + (b - a) * F(i, 6) for a, b in zip(lv, lv[1:]) for i in range(1, 6)] if split else [lv[-1]]
    for g in gs:
        X = [min(x, g) for x in lam]; sh = F(sum(lam) - sum(X)) / m; Y = [x - sh for x in X]
        if Y[-1] < 0: continue
        T = sum(Y)
        if T == 0: return F(0)            # pure mixture of spike states
        De = d * sum(y * y for y in Y) / T**2 - 1
        q = De / thr if thr else (m + 1) * De / hmin(1 - m * sum(Y[-n:]) / T, 1 - n * sum(Y[-m:]) / T, F(m - 1, n - 1))
        best = min(best, q)
    return best

# ================================================================= CLAIM 2: Lemmas 2 and 3, Proposition 2 (random tests)
rng = np.random.default_rng(8555)
def herm(m, r=None):
    z = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
    if r: z[r:, :] = 0; z[:, r:] = 0
    z = z + z.conj().T; return z - np.trace(z).real / m * np.eye(m)
def minvar(A):
    """numerical minimum of the total variance over pure states (multi start). An overestimate is possible, never an underestimate."""
    m = A[0].shape[0]; S = sum(a @ a for a in A); A = np.array(A)
    def f(x):
        p = x[:m] + 1j * x[m:]; nn = (p.conj() @ p).real; Ap = A @ p; e = (Ap @ p.conj()).real / nn; s = (p.conj() @ S @ p).real / nn
        g = 2 * (S @ p - s * p) / nn - 4 * (e @ (Ap - e[:, None] * p)) / nn
# ================================================================= CLAIM 3: Proposition 3 (m=n=3, purity 9 Tr rho^2 - 1 <= 199/1000), exact
De = F(199, 1000); w0 = F(17, 100)
# case B of the proof: 2 z r > 1 - w forces w > w0, then (1-w)^2/2 - w > 4 (De - w)
cB = 4 * w0 < (1 - w0)**2 and (1 - De)**2 / 2 - De > 4 * (De - w0)
# case A, r < 1/10
cA0 = F(99, 100)**2 - 4 * De > 0 and F(99, 100)**2 - F(198, 1000) - 4 * De + F(3, 5) * De > 0
# case A, r >= 1/10: derivative in z at 
[... 11935 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:16:22

````
command:
cd /WORK; cp -r out runs/out_before_review
cat > scripts/revise.py <<'E'
import re
def load(p): return open(p).read()
def rep(s,a,b,c=1):
    assert s.count(a)==c,(s.count(a),a[:70]); return s.replace(a,b)
M={'2':'1','3':'2','7':'3','8':'4'}
def ren(s):
    s=re.sub(r'Props 2, 3\b','Props @1, @2',s); s=s.replace('Proposition 2 or 3','Proposition @1 or @2').replace('Propositions 2 and 3','Propositions @1 and @2')
    s=re.sub(r'\b(Proposition|Prop\.|Prop) ([2378])\b(?!\.)',lambda m:m[1]+' '+M[m[2]],s); s=re.sub(r'\b(Proposition|Prop) ([2378])\.',lambda m:m[1]+' '+M[m[2]]+'.',s)
    return s.replace('@','')
# proof
s=ren(load('out/proof.md'))
s=rep(s,"R is concave with R(j_{k+1}) <= k for 2 <= k <= m and R(m) <= m(1-s). So R(m) <= e_m,","R is concave with R(j_{k+1}) <= k for 2 <= k <= m and R(M') <= m(1-s), both by (5).\nAs r_i >= 0 and m <= M', also R(m) <= R(M') <= m(1-s). Concavity and R(0) = 0 give R(m) <= e_m,")
s=rep(s,"The right side of (7) is at most R(m) = ","The right side of (7) is at most J(m) = "); s=rep(s,"and R(16) < 0.5073 < 5/9 - 2/48. R decreases","and J(16) < 0.5073 < 5/9 - 2/48. J decreases")
s=rep(s,"The numerical inequalities are checked with fractions (claim 3 of the program). QED","The numerical inequalities are checked with fractions (claim 3 of the program). Together the cases give F >= 0.0010, the smallest value of the bounds used here (it comes from the tangent line). QED")
i=s.index("For the pairs with |V| = 2 all integers"); j=s.index("\n\n",i)
print(s[i-420:j])
s=s[:i]+"""The three largest values are
0.997993... at (3,4), 6399/6416 = 0.99735... at (8,10) and 19350/19477 = 0.99347... at (4,11).
For the 123 pairs with |V| = 2 the program first computes all ratios from integers below 2^53 with a few floating point operations. The relative rounding error is far below 10^-6.
Every ratio must be below 1 - 10^-6, and for each pair the 20 rays with the largest values are computed again with fractions. The table lists the exact maximum over these 20.
The other 29 pairs are done with fractions throughout."""+s[j:]
open('out/proof.md','w').write(s)
# checker
v=ren(load('out/verify.py'))
v=rep(v,"cA2 = min(p(r0) + dp(r0) * (F(1, 10) - r0), p(r0) + dp(r0) * (rmax - r0)) > 0","tang = min(p(r0) + dp(r0) * (F(1, 10) - r0), p(r0) + dp(r0) * (rmax - r0)); cA2 = tang > 0\n# smallest lower bound for F over the cases z = 0, A (r < 1/10), A (r >= 1/10), B. Exact, printed rounded down\nlow = min(1 - 4 * De, F(99, 100)**2 - 4 * De, F(99, 100)**2 - F(198, 1000) - 4 * De + F(3, 5) * De, tang, (1 - De)**2 / 2 - De - 4 * (De - w0))")
v=rep(v,"cB and gridmin > 0","cB and low > 0 and gridmin >= low")
v=rep(v,'exact inequalities hold, grid minimum %.4f, control threshold 0.215 gives %.4f < 0" % (gridmin, bad)','exact inequalities hold, proved lower bound %.4f for the margin (rounded down), smallest value on a coarse grid %.4f (not the true minimum), control threshold 0.215 gives %.4f < 0" % (math.floor(low * 10**4) / 10**4, gridmin, bad)')
v=rep(v,"len(R), float(q), q < 1)); continue","len(R), float(q), q < 1, q)); continue")
v=rep(v,"I, W = rays_two(d, one(ks[0]), one(ks[1])); q = float(quality_vec(m, n, I, W).max())\n","I, W = rays_two(d, one(ks[0]), one(ks[1])); qv = quality_vec(m, n, I, W); q = float(qv.max())\n")
v=rep(v,"len(I), q, q < 1 - 1e-6)\n        if best[5]: break\n","""len(I), q, q < 1 - 1e-6)
        if best[5]:                       # the 20 rays with the largest floating point ratio once more, with fractions
            top = np.argsort(qv)[-20:]; ex = [quality(m, n, spectrum(d, [(int(i), int(w)) for i, w in zip(I[t], W[t]) if w]), False) for t in top]
            nfl += 1; dev = max(dev, max(abs(float(e) - qv[t]) for e, t in zip(ex, top))); best += (max(ex),); break
""")
v=rep(v,"len(R), float(q), q < 1)\n    rows.append(best)","len(R), float(q), q < 1, q)\n    rows.append(best)")
v=rep(v,"rows = []; pairs","nfl = 0; dev = 0.; rows = []; pairs")
v=rep(v,'f.write("m,n,inequalities,rays,worst_ratio\\n"); [f.write("%d,%d,%s,%d,%.6f\\n" % r[:5]) for r in rows]','f.write("m,n,inequalities,rays,worst_ratio,exact_worst_ratio\\n"); [f.write("%d,%d,%s,%d,%.6f,%s\\n" % (r[:5] + (r[6],))) for r in rows]')
v=rep(v,"report(5, len(rows) == 152 and all(r[5] for r in rows), ","w2 = max((r for r in rows if r[2].count('G') == 2), key=lambda r: r[6])\nreport(5, len(rows) == 152 and all(r[5] and r[6] < 1 for r in rows) and dev < 1e-9, ")
v=rep(v,'at (%d,%d) (must be < 1)" % (len(rows), sum(r[3] for r in rows), w[4], w[0], w[1])','at (%d,%d) (must be < 1). %d pairs use floats with margin 1e-6, their top 20 rays agree with fractions within %.0e, closest %s at (%d,%d)" % (len(rows), sum(r[3] for r in rows), w[4], w[0], w[1], nfl, dev, w2[6], w2[0], w2[1])')
v=rep(v,"isotropic states violate exactly above p=1/(m+1), spectrum","isotropic states (m=3,4,5) violate at p=1/(m+1)+0.01 and not at p=1/(m+1)-0.01, spectrum")
v=rep(v,'"Theorem: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the CMC. Follows from proof.md with the inputs of claims 3, 4 and 5"','"(conjunction of the other claims, not a separate test) Theorem: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the CMC. Follows from proof.md with the inputs of claims 3, 4 and 5"')
open('out/verify.py','w').write(v)
E
python3 -I scripts/revise.py && (cd out && time python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-420 check_output.txt)
grep -n "Prop" out/proof.md out/verify.py | cut -c1-150; sort -t, -k5 -gr out/runs/finite_pairs.csv | head -4; python3 -c "
a=[l.rsplit(',',1)[0] for l in open('out/runs/finite_pairs.csv')]; b=[l.strip() for l in open('runs/out_before_review/runs/finite_pairs.csv')]; print('table unchanged apart from new column', a==b)"
````

### TOOL RESULT  2026-12-25T13:16:22

````
), (1,1,1), (1,1,1,1,1) | spike splitting, then Proposition 1 |
| the other 145 | G_k and G_m for one k in {2,3,4}, or G_2, G_3, G_m | Proposition 1 |

Proof: exact computation (claim 5 of the program). `runs/finite_pairs.csv` lists for each pair the inequalities, the number of rays and the largest value of (m+1)Delta / min h, or of Delta/(199/1000) for (3,3). All values are below 1. The largest is 0.99800
at (3,4). For the pairs with |V| = 2 all integers are below 2^53, only a few floating point operations follow, and the program demands a margin of 10^-6. All other pairs are done with fractions.
  File "/WORK/out/verify.py", line 117
    m = A[0].shape[0]; S = sum(a  a for a in A); A = np.array(A)
                               ^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?

real	0m0.020s
user	0m0.020s
sys	0m0.000s
exit 1
out/proof.md:35:equals U_A + U_B. Every family (A_k, B_k) arises in this way from some Z >= 0. (This is the known equivalence with local uncertainty r
out/proof.md:97:**Proposition 1.** Let 3 <= m <= n, kappa = (m-1)/(n-1) and h(x,y) = (1-x)(1-y) + x^2 + kappa y^2. If
out/proof.md:115:**Proposition 2.** Let m = n = 3 and Delta = 9 Tr rho^2 - 1 <= 199/1000. Then rho satisfies the CMC.
out/proof.md:141:Y = 0 or if the normalised spectrum Y satisfies Proposition 1 or 2.
out/proof.md:157:**Proposition 3.** Let N_0(m) = 41, 28, 24, 19, 19, 19, 18, 17, 17, 17, 17, 17, 16 for m = 3, ..., 15. If (m <= 15 and n >= N_0(m)) o
out/proof.md:223:**Proposition 4.** For all 152 pairs every extreme ray of C passes. The lists V are:
out/proof.md:227:| (3,3) | (1,1), (2,1), (1,1,1), (2,2,1), (3,2,2), (2,1,1), (3,3,1) | spike splitting, then Proposition 2 |
out/proof.md:228:| (3,4) | (1,1), (2,1), (1,1,1), (2,2,1), (3,2,2) | spike splitting, then Proposition 1 |
out/proof.md:229:| (3,5) | (1,1), (2,1), (1,1,1), (2,2,1) | spike splitting, then Proposition 1 |
out/proof.md:230:| (3,6) | (1,1), (2,1), (1,1,1) | spike splitting, then Proposition 1 |
out/proof.md:231:| (4,4), (4,5) | (1,1), (2,1), (1,1,1), (1,1,1,1) | spike splitting, then Proposition 1 |
out/proof.md:232:| (5,5) | (1,1), (1,1,1), (1,1,1,1,1) | spike splitting, then Proposition 1 |
out/proof.md:233:| the other 145 | G_k and G_m for one k in {2,3,4}, or G_2, G_3, G_m | Proposition 1 |
out/proof.md:242:**Proof of the Theorem.** Lemma 5 gives all inequalities used. If n is in the range of Proposition 3, the CMC follows from it. Otherw
out/proof.md:247:2. By-product: by Proposition 1, for m = n >= 3 every state with (m+1)(m^2 Tr rho^2 - 1) <= 2/3 satisfies the CMC (the minimum of h o
out/verify.py:71:# ---------------------------------------------------------------- Proposition 1 (criterion h)
out/verify.py:96:    """Best ratio over the spike thresholds g (Lemma 4). thr: purity threshold of Proposition 2 instead of h. Exact."""
out/verify.py:109:# ================================================================= CLAIM 2: Lemmas 2 and 3, Proposition 1 (random tests)
out/verify.py:148:    # adversarial state: gradient descent of the total variance inside the purity ball given by Proposition 1, then a check of the c
out/verify.py:158:report(2, slack > -1e-5 and worst > -1e-5, "Lemmas 2, 3 and Props 1, 2: %d operator families (%d with m=n=3), min slack of the lemma
out/verify.py:160:# ================================================================= CLAIM 3: Proposition 2 (m=n=3, purity 9 Tr rho^2 - 1 <= 199/1000
out/verify.py:176:report(3, cA0 and cA1 and cA2 and cB and low > 0 and gridmin >= low and bad < 0, "Prop 2 exact inequalities hold, proved lower bound
out/verify.py:178:# ================================================================= CLAIM 4: Proposition 3, all n >= N0(m) for 3<=m<=15 and all n>=m
out/verify.py:197:report(4, t and t16 and tm and tl and not large_ok(3, 40), "Prop 3: thresholds N0 confirmed, base case m=16 exact, sampled m=n up to
out/verify.py:199:# ===============================================================
[... 217 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:16:29

````
command:
cd /WORK; cp runs/out_before_review/proof.md runs/out_before_review/verify.py out/; cp runs/out_before_review/runs/finite_pairs.csv out/runs/
python3 -I - <<'E'
s=open('scripts/revise.py').read(); s=s.replace("@","\\x01").replace("s.replace('\\x01','')","s.replace('\\x01','')"); open('scripts/revise.py','w').write(s)
E
grep -c x01 scripts/revise.py
python3 -I scripts/revise.py > /dev/null && (cd out && time python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-460 check_output.txt)
diff <(tr -cd '@' < out/verify.py | wc -c) <(tr -cd '@' < runs/out_before_review/verify.py | wc -c) && echo at-signs kept
sort -t, -k5 -gr out/runs/finite_pairs.csv | head -4; grep -c "V.2\|IV.2" out/proof.md; python3 -c "
a=[l.strip().rsplit(',',1)[0] for l in open('out/runs/finite_pairs.csv')]; b=[l.strip() for l in open('runs/out_before_review/runs/finite_pairs.csv')]; print('old columns unchanged:', a==b)"
````

### TOOL RESULT  2026-12-25T13:16:59

````
2

real	0m30.036s
user	0m30.284s
sys	0m0.467s
exit 0
CLAIM 2: PASS  Lemmas 2, 3 and Props 1, 2: 60 operator families (3 with m=n=3), min slack of the lemmas -3e-12, min normalised (variance sum - bound) on adversarial states 0.184  [3s]
CLAIM 3: PASS  Prop 2 exact inequalities hold, proved lower bound 0.0002 for the margin (rounded down), smallest value on a coarse grid 0.0032 (not the true minimum), control threshold 0.215 gives -0.0512 < 0  [3s]
CLAIM 4: PASS  Prop 3: thresholds N0 confirmed, base case m=16 exact, sampled m=n up to 199, control (3,40) not covered  [3s]
CLAIM 5: PASS  152 pairs, 798249 extreme spectra, largest ratio 0.9980 at (3,4) (must be < 1). 124 pairs use floats with margin 1e-6, their top 20 rays agree with fractions within 3e-16, closest 6399/6416 at (8,10)  [29s]
CLAIM 6: PASS  Lemma 5 and ray lists (200 linear programs), Lemma 4 on random families (min 0.878), controls: isotropic states (m=3,4,5) violate at p=1/(m+1)+0.01 and not at p=1/(m+1)-0.01, spectrum (5,1^8) and the polytope G2+G4 for (4,4) are rejected  [30s]
CLAIM 1: PASS  (conjunction of the other claims, not a separate test) Theorem: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the CMC. Follows from proof.md with the inputs of claims 3, 4 and 5  [30s]
ALL PASS
at-signs kept
3,4,11+21+111+221+322 split,204,0.997993,63138/63265
8,10,G3+G8,4098,0.997350,6399/6416
4,11,G3+G4,717,0.993479,19350/19477
9,10,G3+G9,5146,0.986818,8010/8117
1
old columns unchanged: True
````

### TOOL CALL Bash  2026-12-25T13:17:27

````
command:
cd /WORK
cat > scripts/revise2.py <<'E'
import re,json,collections
from fractions import Fraction as F
rows=[l.strip().split(',') for l in open('out/runs/finite_pairs.csv')][1:]
c=collections.Counter('split' if 'split' in r[2] else r[2].count('G') for r in rows); print(c); assert c[2]==124 and c['split']+c[3]==28 and all(F(r[5])<1 for r in rows)
D=F(199,1000); p=lambda r:(1-r-r*r)**2-F(17,5)*(D-r*r); print('min p',float(min(p(F(i,10000)) for i in range(1000,4463))))
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
s=open('out/proof.md').read()
s=rep(s,"Together the cases give F >= 0.0010, the smallest value of the bounds used here (it comes from the tangent line). QED","Together the cases give F >= 0.0002. This is the smallest of the bounds used here and comes from the tangent line. (The polynomial p itself has a minimum of about 0.0011 on this interval.) QED")
s=rep(s,"For the 123 pairs with |V| = 2","For the 124 pairs with |V| = 2"); s=rep(s,"The other 29 pairs","The other 28 pairs")
open('out/proof.md','w').write(s)
r=open('out/README.md').read()
r=rep(r,"The numerical inequalities of the proof are checked with fractions.","The numerical inequalities of the proof are checked with fractions. The proved margin is small (at least 0.0002). The grid value 0.0032 printed by the checker is not the true minimum.")
r=rep(r,"The largest ratio is 0.9980 (it must be below 1), at (3,4).","The largest ratio is 63138/63265 = 0.99799... (it must be below 1), at (3,4).\n   28 pairs are done with fractions throughout. For the other 124 pairs all ratios are computed from exact integers in floating point with a required margin of 10^-6, and the 20 largest\n   per pair are computed again with fractions. The closest of these pairs is (8,10) with the exact value 6399/6416 = 0.99735...")
r=rep(r,"isotropic states just above p = 1/(m+1),","isotropic states at p = 1/(m+1) + 0.01 for m = 3, 4, 5\n   (at p = 1/(m+1) - 0.01 the same observables show no violation),")
r=rep(r,"It follows from `proof.md` with the inputs of claims 3, 4 and 5.","It follows from `proof.md` with the inputs of claims 3, 4 and 5.\n   The line for claim 1 in the checker is only the conjunction of the other claims. It is not a separate test.")
r=rep(r,"Here the full criterion is settled.\n","Here the full criterion is settled.\n\nA public repository (github.com/a22886/low-dim-ASEP-APPT) claims that absolutely PPT two-qutrit states are separable. If that proof is right, the case (3,3) of the theorem follows from it.\nThe other pairs (m,n) do not follow from it. We did not check that claim and do not use it.\n")
open('out/README.md','w').write(r)
open('out/sources.md','w').write("""# Sources opened

## Used for the statement, the proof or the comparison

- https://arxiv.org/abs/1405.5853 : introduction (APPT equals absolutely separable for m = 2, reported there from Johnston's paper), Sec. 3 (matrix inequalities for absolutely PPT spectra, Lemma 1), Sec. 5.1 (realignment, Theorem 1), concluding section (covariance matrix criteria named as an unanswered case).
- https://arxiv.org/abs/0803.0757 : covariance matrix criterion. Props. II.7 to II.10, III.1, IV.2, and Prop. V.2 (equivalence with local uncertainty relations).
- https://github.com/tomato414941/truth-mines/pull/489 : pull request text and README. The trace norm consequence of the criterion holds for all absolutely PPT states (Lean, not built here). It says that the full block matrix criterion stays open. Closest earlier result.
- https://github.com/a22886/low-dim-ASEP-APPT : README, abstract and introduction of main.tex. Claimed proof that absolutely PPT equals absolutely separable for two qutrits. Not checked and not used. It would imply only the case (3,3).
- https://arxiv.org/abs/2611.01492 : introduction, eq. (1.1), Lemma 2.2 (inequalities for absolutely PPT spectra, compared with Lemma 5), Theorem A (statement), Conjecture 1.1.
- https://arxiv.org/abs/2610.12000 : abstract, Theorem 1 (two-qutrit Bell-diagonal states). Earlier progress on the question.
- https://arxiv.org/abs/2612.34897 : abstract and Sec. II.2. It says that equality of APPT and absolutely separable states is an open question in general dimensions.

## Opened in the prior-work search only

No step of the proof and no claim depends on these. They were opened to look for an earlier answer, and none was found in the parts read.

- https://arxiv.org/abs/2611.01306 : Theorem A (maximum purity for qutrit-qudit systems).
- https://arxiv.org/abs/2408.11684 : abstract, Theorem 1 and conclusions (4 x n spectra).
- https://arxiv.org/abs/quant-ph/0611282 , https://arxiv.org/abs/2603.20717 : abstracts only.
- https://arxiv.org/abs/2605.29197 : abstract and headings only.
- https://arxiv.org/abs/2608.09832 , https://arxiv.org/abs/2609.18568 , https://arxiv.org/abs/2608.03390 : abstracts and headings (purity bounds and geometry of absolutely PPT spectra).
- https://arxiv.org/abs/2612.27862 , https://arxiv.org/abs/2611.33284 : abstracts only.
- https://zenodo.org/records/25362643 : description and theorem statements in paper.tex (sufficient test for absolute separability, purity maxima for 4 <= m <= 10).
- https://zenodo.org/records/25367702 : description only (purity thresholds).
- https://github.com/tomato414941/truth-mines/pull/811 : title and the lines of the text on covariance matrices only. Symmetric extensions of Werner states.
""")
j=json.load(open('out/summary.json'))
j['result']=rep(j['result'],"the largest ratio is below 0.9981 where 1 is the limit","the largest ratio is $63138/63265 < 0.9981$ where 1 is the limit")
j['checker_note']="verify.py checks the rational inequalities of the proof with fractions, enumerates and tests all extreme spectra for the 152 pairs (28 pairs with fractions, 124 from exact integers in floating point with a margin of 1e-6 and an exact recheck of the 20 closest spectra per pair), and rejects several wrong inputs. A separate search over operators and global unitaries finds the violation of isotropic control states in 20 of 24 runs and none for six spectra allowed by the inequalities in 72 runs."
n=j['notes']; k=[i for i,x in enumerate(n) if x.startswith("A public claim")]; assert len(k)==1
n[k[0]]="A public repository claims that absolutely PPT two-qutrit states are separable. That would imply the case (3,3) only, not the other pairs. It is not used here and was not checked."
j['sources']=[x for x in j['sources'] if '2611.01306' not in x and '2408.11684' not in x]
json.dump(j,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I scripts/revise2.py
T=$(date -u '+%Y-%m-%d %H:%M'); cat >> out/log.md <<E
- $T Revision after an independent review report (no fatal problem, eight minor points). All eight are fixed.
  The propositions are now numbered 1 to 4. The entries above use the old numbers: old 2, 3, 7, 8 are now 1, 2, 3, 4.
  Slip corrected in the proof of Proposition 3, step 3: the bound m(1-s) is stated for R(M') and then passed to R(m).
  The checker prints the proved margin of Proposition 2 (0.0002) and calls 0.0032 a value on a coarse grid. The control for isotropic states is described as a test at 0.01 above and below p = 1/(m+1).
  The line for claim 1 says that it is a conjunction. The README names the two-qutrit separability claim and what it would imply. The sources are split into used and search only.
  Addition: for the 124 pairs computed in floating point the 20 closest spectra per pair are recomputed with fractions (agreement within 1e-15). The table has a new column with exact values.
  Dead end: the first scripted edit damaged the checker (a syntax error). It was restored from a copy and edited again. The old columns of the table are unchanged.
  Checker rerun: all six claims pass in 30 s. Public issue search: 0 issues.
E
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|/lvm" -r out; grep -n ";" out/*.md out/summary.json out/check_output.txt | cut -c1-120
grep -n "low <\|low >\|Prop" out/README.md | head; sed -n 181,190p out/proof.md | cut -c1-200; sed -n 236,243p out/proof.md | cut -c1-240
python3 -c "import json;j=json.load(open('out/summary.json'));print(len(j['title']),j['setup field'],j['claim'],len(j['sources']))"; tail -1 out/check_output.txt; ls out out/src; sed -n 35,45p out/README.md
````

### TOOL RESULT  2026-12-25T13:17:27

````
Counter({2: 124, 3: 21, 'split': 7})
min p 0.0010889763386896

*Step 3, the lowest eigenvalues.* Let R(i) = r_1 + ... + r_i. R is concave with R(j_{k+1}) <= k for 2 <= k <= m and R(M') <= m(1-s), both by (5).
As r_i >= 0 and m <= M', also R(m) <= R(M') <= m(1-s). Concavity and R(0) = 0 give R(m) <= e_m, where e_m is the minimum over k of k (if m <= j_{k+1}) and of mk/j_{k+1} (if m > j_{k+1}).
The average of the m lowest eigenvalues is therefore at least L := max(s, L_0), L_0 = 1 - e_m/m > 0.

*Step 4, the condition.* The mean-one spectrum has L_B >= L/(1+u) (and L_B <= 1). The function l(4-l)/4 increases on [0,1]. After multiplication by (1+u)^2 the Corollary shows that the CMC holds if

    L(1+u) - L^2/4 - (m+1)u(delta-u) >= (m+1)E/d.                                         (6)

If u >= 0: minimising over u gives the lower bound L - L^2/4 - ((m+1)delta - L)_+^2/(4(m+1)) for the left side, and (m+1)delta = 2s(m+1)/(m-1).
at (3,4). The three largest values are
0.997993... at (3,4), 6399/6416 = 0.99735... at (8,10) and 19350/19477 = 0.99347... at (4,11).
For the 124 pairs with |V| = 2 the program first computes all ratios from integers below 2^53 with a few floating point operations. The relative rounding error is far below 10^-6.
Every ratio must be below 1 - 10^-6, and for each pair the 20 rays with the largest values are computed again with fractions. The table lists the exact maximum over these 20.
The other 28 pairs are done with fractions throughout.

**Proof of the Theorem.** Lemma 5 gives all inequalities used. If n is in the range of Proposition 3, the CMC follows from it. Otherwise it follows from Lemma 6 and Proposition 4. QED

93 [setup value] full solution 7
ALL PASS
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

out/src:
attack.py
extreme_rays.cpp
## What is new and what stays open

The closest earlier result is the trace norm version of the CMC for APPT states in all dimensions (truth-mines pull request 489). That is one weaker consequence of the CMC. Its text says that the full block matrix criterion remains open.
Before that, arXiv:1405.5853 proved the statement for the realignment criterion and named covariance matrix criteria as an unanswered case. Here the full criterion is settled.

A public repository (github.com/a22886/low-dim-ASEP-APPT) claims that absolutely PPT two-qutrit states are separable. If that proof is right, the case (3,3) of the theorem follows from it.
The other pairs (m,n) do not follow from it. We did not check that claim and do not use it.

Open: whether APPT states are separable, the CMC after local filtering, and symmetric extensions. The 152 pairs have no proof by hand.
````

## ASSISTANT  2026-12-25T13:17:30

Done.
