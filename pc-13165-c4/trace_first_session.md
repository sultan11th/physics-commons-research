# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-13165. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T17:20:07 to 2026-12-30T18:07:58.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

The corrections after the review were made outside this session. log.md names them.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-30T17:20:07

[Instruction text removed. It starts the work on PC-13165 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T17:20:10

````
command:
cd /WORK/PC-8200025; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-8200025 | head -40; cat notes_plan.md | head -150

description:
List the folder, public issues and the plan
````

### TOOL RESULT  2026-12-30T17:20:11

````
Wed Dec 30 17:20:10 UTC 2026
.:
total 152
drwxrwxr-x    6 user user  4096 Dec 30 17:20 .
drwxrwxr-x 1657 user user 69632 Dec 30 17:18 ..
-rw-rw-r--    1 user user 14683 Dec 30 17:14 notes_plan_review.md
-rw-rw-r--    1 user user 11463 Dec 30 17:14 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 dl
drwxrwxr-x    2 user user  4096 Dec 30 17:14 input
drwxrwxr-x    2 user user  4096 Dec 30 17:14 out
-rw-rw-r--    1 user user  7886 Dec 30 17:14 notes_plan.md
-rw-rw-r--    1 user user  2798 Dec 30 17:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 probe

input:
total 56
drwxrwxr-x 2 user user  4096 Dec 30 17:14 .
drwxrwxr-x 6 user user  4096 Dec 30 17:20 ..
-rw-rw-r-- 1 user user     2 Dec 30 17:14 accepted_results.json
-rw-rw-r-- 1 user user   888 Dec 30 17:14 problem.json
-rw-rw-r-- 1 user user  2687 Dec 30 17:14 related_index.md
-rw-rw-r-- 1 user user 33741 Dec 30 17:14 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 30 17:14 .
drwxrwxr-x 6 user user 4096 Dec 30 17:20 ..
   64  2490 14683 notes_plan_review.md
   84  2092 11463 notes_statement.md
   67  1365  7886 notes_plan.md
   26   456  2798 notes_literature.md
    0     1     2 input/accepted_results.json
   11    98   888 input/problem.json
    8   359  2687 input/related_index.md
   41  3652 33741 input/related_issues.json
  458 12912 88697 total
0 issue(s) name PC-8200025
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-13165 and look for C4 in the titles. Several people post on this collection every day.
> [setup lines removed]

[remark on odds removed]

## Main target
For every beta > beta_c(3) and every eps > 0 there is C such that for all l >= 3, all |x| <= l and all heights C (log l)^(1/2) (log log (l+20))^2 <= z <= l-1:
<sigma_(x,z)>^Dob_{[-l,l]^2 x [-l,l-1], beta} >= (1-eps) m(beta), and the mirrored statement below the middle plane.
Second theorem, of independent use: for a planar nearest-neighbour mode
[... 5559 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:11

````
command:
cd /WORK/PC-8200025; head -c 14000 notes_statement.md; echo; echo =======PRIOR; head -c 10000 notes_literature.md

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2026-12-30T17:20:11

````
# Brief: localization of the 3D Ising Dobrushin interface at scale sqrt(log l), up to (log log l)^2, for all beta > beta_c(3)

Status labels: PROVED (full proof here), CITED (known, source opened), SKETCH (argument given, details must be written out in the long session).

## 0. Notation
beta > beta_c(3), m = spontaneous magnetization, box Lambda_l = [-l,l]^2 x [-l,l-1], Dobrushin condition (+ for z >= 0, - for z < 0), expectation <.>^Dob.
n = l+1, I_n = {-n..n-1}, antiperiodic seam between n-1 and -n. A column is S_x in {-1,1}^{I_n}, x in Z^2. tau_z = sign (+1 for z >= 0).
For M < n let a_M(z) = +1 on 0 <= z < M, -1 on -M <= z < 0, 0 otherwise. Field kappa a_M means weight exp(kappa sum_x a_M.S_x).
t_u = (sigma_u - sigma_ubar)/2, s_u = (sigma_u + sigma_ubar)/2, ubar = (x,-1-z). L = l^5 is the averaging scale, so log L = 5 log l.
Tile = horizontal square. All constants depend only on beta and eps.

**Theorem 1 (target).** For beta > beta_c(3) and eps > 0 there is C with <sigma_(x,z)>^Dob_{Lambda_l} >= (1-eps) m for all l >= 3, |x| <= l, C (log l)^(1/2) (log log (l+20))^2 <= z <= l-1.

**Theorem 2 (key inequality, any reflection positive nearest-neighbour planar model).** Let nu be a translation, reflection and 90-degree invariant law of (S_x), x in Z^2, that is reflection
positive for bond lines and site lines along the axes and for the diagonal lines. Let F be any square integrable function of ONE site variable, D_0 = E(F(S_0)-F(S_e1))^2. Then the spectral
measure C^ of F satisfies lambda(k) C^(dk) <= A D_0 dk with A = 8/(1-4/pi^2) = 13.46 and lambda(k) = 4 - 2cos k1 - 2cos k2 (normalization dk/(2 pi)^2). Hence
E(F(S_0)-F(S_x))^2 <= C (1+log|x|) D_0 with a universal C.

## 1. Proof of Theorem 2 (PROVED)
(i) Reduction to summable correlations. Centre F. Let phi be an independent massive nearest-neighbour lattice Gaussian field with covariance G_mu, normalized by G_mu(0). The pair (S_x, phi_x) is again
reflection positive for all these lines, so the product F(S_x) phi_x has covariance C_mu(x) = C(x) G_mu(x)/G_mu(0), which decays exponentially. In two dimensions G_mu(x)/G_mu(0) -> 1 as mu -> 0, for each x. So
it is enough to prove the bound for C_mu, whose transform is a continuous function, and to let mu -> 0 (weak limit of measures, D_0 converges).
(ii) Axis. By bond-line and site-line positivity, for each k2 the function j -> sum_x2 e^{i k2 x2} C_mu(j,x2) is int r^|j| rho(dr), rho >= 0 on [0,1). So C^(k1,k2) = int (1-r^2)/(1-2r cos k1+r^2) rho(dr).
This is decreasing in |k1|, and (2-2cos k1) C^(k1,k2) is increasing in |k1|. Hence (2-2cos k1) C^(k) <= 4 C^(pi,k2) <= 4 C^(pi,0), and by symmetry the same for k2. So lambda(k) C^(k) <= 8 C^(pi,0).
(iii) Diagonal. Take k1 - k2 = pi, k = (p+pi/2, p-pi/2). The sum over the diagonals x1+x2 odd vanishes, because (x1,x2) -> (x2,x1) keeps C and changes the sign of the phase (-1)^i.
On even diagonals, shift by (1,1) is a positive operator on the reflection space of the line x1+x2 = 0 (reflect through x1+x2 = 0 and x1+x2 = 1). So C^(k) = int (1-r^2)/(1-2r cos 2p+r^2) rho'(dr), minimal at 2p = pi, which is the point (pi,0).
So C^ >= C^(pi,0) on the segment k1-k2 = pi, on its three images, and by the monotonicity in (ii) on the whole diamond |k1|+|k2| <= pi.
(iv) D_0 = int (2-2cos k1) C^(k) dk/(2 pi)^2 >= C^(pi,0) int_diamond (2-2cos k1) dk/(2 pi)^2 = (1-4/pi^2) C^(pi,0). With (ii) this is the claim.
The logarithm: E(F_0-F_x)^2 = 2 int (1-cos k.x) C^(dk) and int (1-cos k.x)/lambda <= C(1+log|x|). An atom at k = 0 does not contribute. QED

Tests: ki_test.py (exact transfer matrices, L = 4,6,8,10, random single-site laws and random F, also true Ising columns): largest lambda C^/D_0 = 4.0015, bound 13.46. The axis monotonicity never fails.
The diagonal step fails by up to 3e-4 on small tori. This is expected, since a diagonal reflection of the standard torus has only one fixed line. So the proof MUST use an infinite-volume state, see Section 2.
diag_test.py: both positivities exact (to 1e-13) in
[... 10274 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:14

````
command:
cd /WORK/PC-8200025; cat notes_plan_review.md; ls probe dl; cat input/problem.json input/related_index.md setup_record.json; date -u

description:
Read the plan review and the problem
````

### TOOL RESULT  2026-12-30T17:20:14

````
[setup line removed]

[remark on odds removed]

## Most serious objection
I could not break the logic. The weak point is not a wrong step but an unwritten one, and a grade risk.
1. Estimate (3.2) is not in the literature in the form used. Pisztora-type results speak about cubes. The proof needs a large deviation bound exp(-ck) for the sigma-mean on a ONE-dimensional vertical segment of k sites, uniform in the FK boundary condition of a surrounding block, and multiplicative over separated blocks. It is plausible (a tube around the segment costs surface order k, and the block argument with domination by product measure gives the rate). But it carries the whole gradient bound D_0 <= C k^4, hence the whole gain over log l. It is a two page proof that nobody has written. Its inputs do exist as cited: I opened arXiv:2604.18558, Definition 1.1 (exponential weak mixing between wired and free measures, and local uniqueness with a supremum over all boundary conditions, both at rate exp(-cn)) and Remark 1.3 (both hold for d >= 3, q = 2, every p > p_c). A workable route: pieces of fixed length s along the segment, each good with conditional probability at least 1-delta given everything outside its 3s-block (weak mixing plus the ergodic theorem for the infinite-volume measure at fixed s), three interleaved families, binomial domination. This gives a = 1. If only exp(-c k^a), a < 1, comes out, the theorem keeps its form with a larger power of log log l (k = (C log log l)^(1/a)), so this is a risk for time, not for truth.
2. The sigma half of (3.3) leans on Lemma 5.1 of a three-day-old unrefereed Zenodo preprint. A strict checker will not accept that as a published input. The session must prove it from Pisztora and Bodineau directly.
3. Grade: the first all-beta localization at a sub-macroscopic scale in d = 3 is now Zenodo 25686904 (log l, 27 December). A checker who finds it will call this target an improvement of the exponent by a refinement of the same slab-and-field scheme. Block C1 shows what happens then: #4695 crossed van Beijeren's barrier and got A, #8404 and #12729 improved it and got B.

## Public work
Searched by me on 30 December 2026, 16:58 to 17:12 UTC, with wordings different from the prior-work search.
- Posts in blocks.json (C1: 4695, 8404, 9108, 12729, 14654. C4: 4726, 5658, 8671): body search for sqrt(log, log log, Shmalo, zenodo, nonlinear, spectral monotonicity, diagonal, chessboard, infrared, Pisztora, antiperiodic, profile. Only 8671 has "log log" (its conditional (log log M / log M)^(1/2) rate at macroscopic scale). Nothing on the target.
- Newer posts: PC-646 has 5 issues, PC-13165 has 3, the same as in blocks.json. Neighbouring blocks C2 and C3 are not in blocks.json and the issue tool takes parent numbers only, which I do not have. NOT searched. The session should do this.
- Zenodo, 25 queries in four rounds. AND queries on Dobrushin, interface, Ising, roughening, "log log", "sqrt(log", magnetization profile, infrared bound, chessboard, "spectral monotonicity", reflection positivity with gradient or increment or local observable or any function (the general theorem without physics words). Date-filtered queries for 26 to 31 December. A page-through of 242 of the 333 records "Ising, created 27 to 31 December" with title and abstract filter. All records of the preprint's author from 27 to 31 December (about 150, titles filtered). Versions of 25686904: one version only, 27 December 12:37.
  Result: only 25686904 (the known predecessor). Its author posted a dozen records per day through 30 December, none on this question. Five records with suspicious titles were opened (abstract only) and are unrelated: 2570
[... 14691 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:18

````
command:
cd /WORK/PC-8200025; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/zen; i=0; for q in 'creators.name:Shmalo AND Ising' 'creators.name:Shmalo AND interface' 'Dobrushin AND interface AND Ising AND logarithm' 'Dobrushin AND "square root" AND interface' 'title:interface AND title:Dobrushin' 'Ising AND "three dimensions" AND interface AND localization AND logarithmic'  'creators.name:Pei AND Dobrushin' 'creators.name:Xu AND Dobrushin AND Ising'; do i=$((i+1)); echo "## $q"; curl -s -G -A "$UA" https://zenodo.org/api/records --data-urlencode "q=$q" -d sort=mostrecent -d size=12 > dl/zen/$i.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]))
print(d.get('hits',{}).get('total'))
for h in d.get('hits',{}).get('hits',[]): print(h['id'],h['created'][:10],h['metadata']['title'][:120])" dl/zen/$i.json; done; python3 -I /TOOLS/list_issues.py PC-13165 | cut -c1-200 | head -20

description:
Repeat the Zenodo and public issue search
````

### TOOL RESULT  2026-12-30T17:20:30

````
## creators.name:Shmalo AND Ising
63
25781811 2026-12-30 Area and perimeter rates for Potts lattice gauge theory in codimension two
25774685 2026-12-30 The effectively long-range regime of critical long-range percolation: equivalent conditions and one-arm asymptotics
25753073 2026-12-29 Hidden without growing: a qubit lost at a sharp time
25744846 2026-12-29 The Page spectrum from commuting two-body couplings
25739818 2026-12-29 Random walk Green functions from sparse critical Ising correlations
25737040 2026-12-29 Monogamy of mutual information in random tensor networks at every bond dimension
25735872 2026-12-29 Electric and magnetic sectors do not bind
25734284 2026-12-29 A counterexample to the no-saturation conjecture for long-range Ising models
25709494 2026-12-28 An operator that draws random Young diagrams
25690119 2026-12-27 Exponential decay for planar vector fields with unbounded radii
25690018 2026-12-27 Short-time decay of charge observables in quantum doubles
25686904 2026-12-27 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
## creators.name:Shmalo AND interface
15
25753073 2026-12-29 Hidden without growing: a qubit lost at a sharp time
25686904 2026-12-27 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
25680332 2026-12-27 A square summability criterion for the almost Mathieu operator on the phase transition line
25664813 2026-12-26 Local statistics and selection of density one half in directed exclusion on the half-line
25643124 2026-12-25 An Aperture Law for Mobility-Gap Edge Spectroscopy
25637924 2026-12-25 Finite-depth corrections, variational plane shifts, and restricted-strip spectrum for Ising Wilson sheets
25627196 2026-12-25 The Durrett-Levin allelopathy model on the line at large birth rates
25626877 2026-12-25 Interface states between mobility-gapped insulators with different strong invariants
24995743 2026-12-09 Ergodic gradient Gibbs measures of two-dimensional integer height functions have finite specific free energy and are min
24995362 2026-12-09 The birth/death-ratio criterion fails for competing contact processes: on Z the faster-turnover type wins at equal ratio
24728623 2026-12-01 A functional iterated-logarithm law for unequal anisotropic diffusivities
24341023 2026-11-18 Boundary and Interface Classes for Universal Chern Hamiltonians via Doubling and Jamming
## Dobrushin AND interface AND Ising AND logarithm
0
## Dobrushin AND "square root" AND interface
0
## title:interface AND title:Dobrushin
0
## Ising AND "three dimensions" AND interface AND localization AND logarithmic
0
## creators.name:Pei AND Dobrushin
2
25266655 2026-12-16 Four alternating FK arms from convergence of a single chordal interface
25133752 2026-12-12 Alternating FK arms and repeated crossings by a chordal interface
## creators.name:Xu AND Dobrushin AND Ising
0
#8671 by wwwbxy123, 2026-12-26T06:59:16Z, labels type:solution,no-checker,needs-credit-info,accepted
  [PC-13165] Solution: 3D Ising block C4, all-beta > beta_c localization, quantitative surface-tension rate, and conditional shrinking-scale bounds
  Result: On the zero-field nearest-neighbor ferromagnetic 3D Ising model on `Z^3` at any fixed `beta > beta_c(3)`, we prove: (1) every-scale local FK excursion-to-volume bounds and pure-phase TV rela

#5658 by xiaohuang-6, 2026-12-23T17:37:52Z, labels type:solution,no-checker,accepted
  [Partial Progress] PC-013165 (ising-3d C4): conditional facet non-curvature, overhang-bias symmetry, and skew-shape Tetris TV bounds (fixed-beta scale open)
  Result: (no Result field)

#4726 by hmyuuu, 2026-12-21T15:38:49Z, labels type:solution,no-checker,accepted
  [PC-13165] Solution: Exponential macroscopic excursion bounds, positive one-point variance, and logarithmic patch-maximum fluctuations for curved interfaces (3D
  Result: **Framework and inputs:** Zero-field, unit-coupling ferromagnetic 3D Ising model on $\mathbb{Z}^3$ in a cube of side $L$ at sufficiently low f
[... 74 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:21:36

````
command:
cd /WORK/PC-8200025; date -u; T=/TOOLS/read_paper.py; python3 -I $T 2611.27805 | head -40; python3 -I $T 2611.27805 --lines 290-420 | cut -c1-1500

description:
Read Jiang and Lang, Section 3
````

### TOOL RESULT  2026-12-30T17:21:36

````
Wed Dec 30 17:21:36 UTC 2026
cache file: /PAPERS/2611.27805.txt (785 lines)
# No roughening transition for the Ising model on $\mathbb{Z}^d$ with $d \geq 4$

arXiv:2611.27805 (fetched 2026-12-28)

## Abstract

Consider the Ising measure $\mu_{\Lambda_n,\beta}^{\text{Dob}}$ on $\Lambda_n:=([-n,n]^{d-1}\times[-n,n-1]) \cap \mathbb{Z}^d$ at inverse temperature $\beta$ with all plus boundary condition at heights $z \geq 0$ and all minus boundary condition at heights $z<0$. Let $\beta_c(d)$ be the critical inverse temperature. For every $d \geq 4$ and $\beta>\beta_c(d)$, we prove that $\mu_{\Lambda_n,\beta}^{\text{Dob}}(\sigma_0)$ has a positive lower bound independent of $n$. As a consequence, any Dobrushin state (i.e., a subsequential limit of $\mu_{\Lambda_n,\beta}^{\text{Dob}}$) is not translation invariant for those $(d,\beta)$, and thus there is no roughening transition when $d \geq 4$.

Full text source: arxiv html

section headings:
   11: # No roughening transition for the Ising model on $\mathbb{Z}^{d}$ with $d\geq 4$
   26: ###### Abstract.
   30: ## 1. Introduction and main result
   55: ###### Theorem 1 .
   75: ## 2. A Gibbs state on an antiperiodic slab and a covariance estimate
  101: ###### Proposition 1 .
  111: ###### Proof.
  260: ###### Proposition 2 .
  272: ###### Proof.
  298: ## 3. Correlation inequalities
  319: ###### Lemma 1 .
  325: ###### Proof.
  371: ###### Lemma 2 .
  377: ###### Proof.
  408: ###### Proposition 3 .
  414: ###### Proof.
  435: ## 4. Proof of the main result
  439: ###### Claim 1 .
  443: ###### Proof.
  468: ###### Lemma 3 .
  472: ###### Proof.
  523: ###### Proof of Theorem 1 .
  546: ### AI statement
  550: ## Acknowledgments
  554: ## References
  290: 
  291: For $1\leq M\leq n$, a direct computation gives
  292: 
  293: $\tau\cdot(U^{M}m-m)=2\sum_{z=-M}^{-1}m_{z},\ \tau\cdot(U^{-M}m-m)=-2\sum_{z=0}^{M-1}m_{z}.$
  294: 
  295: Together with ( 16 ), these identities prove ( 15 ).
  296: ∎
  297: 
  298: ## 3. Correlation inequalities
  299: 
  300: Fix $D\geq 1$ and $\beta\geq 0$. The method in this section is motivated by [ 25 ] and [ 24 ] . We first consider the Ising measure $\mu_{L,n,h}$ on $\mathbb{T}_{L}\times I_{n}$ with site-dependent external fields such that $\mu_{L,n,h}(\sigma)$ is proportional to
  301: 
  302: (17)
  303: 
  304: $\exp\Bigg[\beta\sum_{x\in\mathbb{T}_{L}}\left(\sum_{z=-n}^{n-2}\sigma_{x,z}\sigma_{x,z+1}-\sigma_{x,n-1}\sigma_{x,-n}\right)+\beta\sum_{z=-n}^{n-1}\sum_{\begin{subarray}{c}x,y\in\mathbb{T}_{L}\\
  305: x\sim y\end{subarray}}\sigma_{x,z}\sigma_{y,z}+\sum_{u\in\mathbb{T}_{L}\times I_{n}}h_{u}\sigma_{u}\Bigg].$
  306: 
  307: This measure is more general than the Ising measure defined after ( 11 ) (though with the same notation) since the external field there is independent of the horizontal coordinates. For $u=(x,z)$ with $z\geq 0$, let $\bar{u}:=(x,-1-z)$ be the reflected image of $u$ with respect to the hyperplane $u_{d}=-1/2$. Define
  308: 
  309: $s_{u}:=\frac{\sigma_{u}+\sigma_{\bar{u}}}{2},\ t_{u}:=\frac{\sigma_{u}-\sigma_{\bar{u}}}{2},\ H_{u}:=h_{u}+h_{\bar{u}},\ K_{u}:=h_{u}-h_{\bar{u}}.$
  310: 
  311: Note that $(s_{u},t_{u})$ takes a value in $\Omega_{0}:=\{(\pm 1,0),(0,\pm 1)\}$. Let $V_{+}:=\mathbb{T}_{L}\times\{0,\dots,n-1\}$. Under this change of variables, we obtain a probability measure on $\Omega_{0}^{V_{+}}$ such that $\mu_{L,n,h}(s,t)$ is proportional to
  312: 
  313: $\exp\Bigg[2\beta\sum_{\begin{subarray}{c}u,v\in V_{+}\\
  314: u\sim v\end{subarray}}(s_{u}s_{v}+t_{u}t_{v})+\beta\sum_{\begin{subarray}{c}u=(x,z)\\
  315: u\in V_{+}\end{subarray}}(\mathds{1}_{\{z=0\}}-\mathds{1}_{\{z=n-1\}})(s_{u}^{2}-t_{u}^{2})+\sum_{u\in V_{+}}(H_{u}s_{u}+K_{u}t_{u})\Bigg].$
  316: 
  317: We abuse the notation $\mu_{L,n,h}$ for both the Ising measure and the new measure on $\Omega_{0}^{V_{+}}$; this should cause no confusion since the arguments specify which measure we use. Let $\langle\cdot\rangle_{L,n,h}$ be the ex
[... 6266 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:21:37

````
command:
cd /WORK/PC-8200025; T=/TOOLS/read_paper.py; python3 -I $T 2604.18558 | head -14; python3 -I $T 2604.18558 --grep "weak mixing" | head -30 | cut -c1-900; echo ======BOD; python3 -I $T math/0309300 | head -30; python3 -I $T math/0309300 --grep "Pisztora" | cut -c1-900 | head -40

description:
Read block estimate statements in the literature
````

### TOOL RESULT  2026-12-30T17:21:37

````
cache file: /PAPERS/2604.18558.txt (1902 lines)
# Uniform analyticity of local observables in FK-percolation and analyticity of the Ising spontaneous magnetisation

arXiv:2604.18558 (fetched 2026-12-30)

## Abstract

We prove that, in the FK-percolation model, the probabilities of local events are uniformly analytic in the percolation parameter $p$ under suitable mixing assumptions on the measure, and satisfy a uniform exponential growth bound. This result allows us to prove that the magnetisation of the Potts model is analytic in a suitable range of parameters, including the Ising case in all dimensions $d \geq 3$ in the whole supercritical regime. We also provide a proof of the analyticity of the susceptibility of the Potts model with $q$ colours, for any $q \geq 2$ in the whole subcritical interval. Finally, we prove the analyticity of various quantities in the FK-percolation measure, including the multi-point and truncated multi-point connectivity probabilities.

Full text source: arxiv html

section headings:
   11: # Uniform analyticity of local observables in FK-percolation and analyticity of the Ising spontaneous magnetisation
   28: ###### Abstract.
  215: Exponential weak mixing property : for any $\alpha>1$, there exists $c>0$ such that for any $n\geq 0$ sufficiently large 2 2
 1617: Weak mixing and analyticity in random cluster and low temperature Ising models .
 1640: Weak mixing and analyticity of the pressure in the Ising model .
======BOD
cache file: /PAPERS/math_0309300.txt (2294 lines)
# Slab percolation for the Ising model

arXiv:math/0309300 (fetched 2026-12-29)

## Abstract

For the FK representation of the Ising model, we prove that the slab percolation threshold coincides with the critical temperature in any dimension larger or equal to three.

Full text source: arxiv html

section headings:
   14: # Slab percolation for the Ising model Thanks: I wish to thank G. Grimmett, D. Ioffe and R. Kotecky for very
   26: ###### Abstract.
   32: ## 1. Introduction
  134: ## 2. Notation and Result
  136: ### 2.1. The random cluster measure
  212: ### 2.2. The slab percolation threshold
  244: ###### Theorem 2.1 .
  265: ###### Corollary 2.1 .
  274: ### 2.3. Heuristics and scheme of the proof
  398: ## 3. Crossing clusters
  400: ### 3.1. Surface tension estimates
  425: ###### Definition 3.1 .
  463: ###### Theorem 3.1 .
  482: ###### Corollary 3.1 .
  517: ###### Remark 3.1 .
  547: ###### Proposition 3.1 .
  644: ###### Lemma 3.1 .
  706: ### 3.2. Crossing clusters
   92: to the random cluster measure by Pisztora [ Pi ] , who
   96: Furthermore Pisztora conjectured that for FK percolation,
  382: FK setting ( 2.3 ) and therefore to Pisztora’s
 2197: R. Cerf, A. Pisztora,
 2286: A. Pisztora,
````

### TOOL CALL Bash  2026-12-30T17:21:41

````
command:
cd /WORK/PC-8200025; T=/TOOLS/read_paper.py; python3 -I $T 2604.18558 --lines 195-275 | cut -c1-1600; echo =====B; python3 -I $T math/0309300 --lines 80-272 | grep -v '^ *[0-9]*: *$' | cut -c1-700

description:
Read the exact statements of the block inputs
````

### TOOL RESULT  2026-12-30T17:21:41

````
195: 
  196: $\mu^{\mathbf{1}}_{G,\beta,q}[\sigma_{0}=1]=\frac{1}{q}+\frac{q-1}{q}\phi^{1}_{G,p(\beta),q}[0\leftrightarrow\partial G].$
  197: 
  198: Letting $G\nearrow\mathbb{Z}^{d}$, we obtain the following identity that relates the magnetisation of the Potts model and the function $\theta$ in the random-cluster model:
  199: 
  200: (2)
  201: 
  202: $m^{*}(\beta)=\frac{q-1}{q}\theta(p(\beta)).$
  203: 
  204: ### 1.2. Exposition of the results
  205: 
  206: As our result concerns different regimes simultaneously, it will be convenient to introduce the set of “good” parameters to which the results apply.
  207: The reader might note that the following definition is extracted from [ 31 ] .
  208: 
  209: ###### Definition 1.1 .
  210: 
  211: Define $\mathcal{G}_{\mathsf{FK}}$ to be the set of triplets $(d,p,q)$ such that the FK measures in finite volumes $\phi_{\Lambda_{n},p,q}$ satisfy the following hypotheses.
  212: 
  213: (1)
  214: 
  215: Exponential weak mixing property : for any $\alpha>1$, there exists $c>0$ such that for any $n\geq 0$ sufficiently large 2 2
  216: 2
  217: 
  218: $\mathrm{d}_{\mathsf{TV}}$ denotes the classical total variation distance between probability measures, and for any measure $\mu$, $\mu(\cdot_{|\Lambda_{n}})$ denotes the restriction of the measure $\mu$ to the box $\Lambda_{n}$. ,
  219: 
  220: $\mathrm{d}_{\mathsf{TV}}(\phi^{1}_{\Lambda_{\alpha n},p,q}(\cdot_{|\Lambda_{n}}),\phi^{0}_{\Lambda_{\alpha n},p,q}(\cdot_{|\Lambda_{n}}))<\exp(-cn).$
  221: 
  222: (2)
  223: 
  224: One of the two following conditions holds:
  225: 
  226: (a)
  227: 
  228: Exponential decay : for any $\alpha>1$, there exists $c>0$ such that for any $n\geq 0$ large enough,
  229: 
  230: $\phi^{1}_{\Lambda_{\alpha n,p,q}}[A_{n}]<\exp(-cn),$
  231: 
  232: where $A_{n}$ is the event that $\Lambda_{n}$ contains a cluster of diameter greater than $n/100$.
  233: 
  234: (b)
  235: 
  236: Local uniqueness : for any $\alpha>1$, there exists $c>0$ such that for any $n\geq 0$ large enough,
  237: 
  238: $\sup_{\eta}\phi^{\eta}_{\Lambda_{\alpha n,p,q}}[U_{n}^{c}]<\exp(-cn),$
  239: 
  240: where the local uniqueness event $U_{n}$ is the event that $\Lambda_{n}$ contains a crossing cluster and all the other clusters have diameter less than $n/100$, where a crossing cluster is a cluster that connects all the sides of the box $\Lambda_{n}$. The event $U_{n}^{c}$ is the complement of $U_{n}$.
  241: In the last property, the supremum is taken over all the boundary conditions on the box $\Lambda_{\alpha n}$.
  242: 
  243: The exact form of the events considered for hypothesis $2.$ is not so important, they are chosen in order to implement a classical renormalization scheme.
  244: 
  245: We are now ready to state our main results.
  246: The key result concerns analyticity of local events in the FK measure.
  247: In the next statement, the notation $\phi_{\mathbb{T}_{N},p+z,q}$ denotes the analytic extension of the finite-volume measure $\phi_{\mathbb{T}_{N},p,q}$.
  248: A priori , this is an ill-defined object, as the complex partition function used to renormalise this measure could vanish and induce a singularity on the finite-volume probabilities 3 3
  249: 3
  250: 
  251: This is a key difference with the case of Bernoulli percolation, treated in [ 16 ] . Indeed, in Bernoulli percolation, the probability of a local event is a polynomial in $p$, which directly defines an entire function in $\mathbb{C}$. In the FK measure, the situation is more complex due to the presence of the partition function, and even defining those complex extensions in finite-volume requires some work. .
  252: The statement has to be understood as ruling out this possibility in the considered $\delta$-neighbourhood of $p$.
  253: 
  254: In the statement, we say that a function $F:\{0,1\}^{E(\mathbb{Z}^{d})}\rightarrow\mathbb{R}$ is local if, for any $\omega\in\{0,1\}^{E(\mathbb{Z}^{d})}$, the value of $F(\omega)$ is determined by t
[... 11317 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:21:43

````
command:
cd /WORK/PC-8200025; T=/TOOLS/read_paper.py; python3 -I $T math/0409079 --grep "Pisztora" | cut -c1-700 | head -20;  python3 -I $T math/0409079 | sed -n '14,60p'; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/z25686904; curl -s -A "$UA" https://zenodo.org/api/records/25686904 | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
print(d['metadata']['title'],d['created']); print([ (f['key'],f['size'],f['links']['self']) for f in d['files']])"

description:
Check a second source for the coarse graining theorem and list the predecessor files
````

### TOOL RESULT  2026-12-30T17:21:44

````
7: We prove that all the translation invariant Gibbs states of the Ising model are a linear combination of the pure phases $\mu^+,\mu^-$ in the phase transition regime. This implies that the average magnetization is continuous in the phase transition regime ($\beta > \beta_c$). Furthermore, combined wi
   32: threshold [ B2 ] this shows the validity of Pisztora’s coarse
   96: slab percolation threshold in [ B2 ] , we deduce that Pisztora’s
  244: $\bullet$ Pisztora’s coarse graining.
  249: A crucial tool for implementing this is the Pisztora’s coarse graining
  275: Thus for the Ising model, Pisztora’s coarse graining applies in the
  300: We recall the salient features of Pisztora’s coarse graining
  356: A last feature of Pisztora’s coarse graining is a control of the density of the
  362: the full Pisztora’s coarse graining which includes as well the control on the
  918: R. Cerf, A. Pisztora,
 1017: A. Pisztora,
   26: ###### Abstract.
   35: ## 1. Introduction
  104: ## 2. Notation and Results
  106: ### 2.1. The Ising model
  141: ### 2.2. The random cluster measure
  201: ### 2.3. Results and consequences
  205: ###### Theorem 2.1 .
  279: ## 3. Proof of Theorem 2.1
  298: ### 3.1. Renormalization
  310: ###### Definition 3.1 .
  398: ### 3.2. Free boundary conditions
  403: ###### Definition 3.2 .
  486: ###### Proposition 3.1 .
  496: ### 3.3. Wired boundary conditions
  513: ###### Definition 3.3 .
  550: ###### Proposition 3.2 .
  559: ###### Proof.
  577: ### 3.4. The coupling measure
  594: ###### Proposition 3.3 .
  600: ###### Proof.
  624: ### 3.5. Conclusion
  665: ## 4. Proof of Proposition 3.1
  865: ## References
A logarithmic bound on the Dobrushin magnetization profile in three dimensions 2026-12-27T12:37:55.469003+00:00
[('dobrushin-magnetization-profile.pdf', 376287, 'https://zenodo.org/api/records/25686904/files/dobrushin-magnetization-profile.pdf/content')]
````

### TOOL CALL Bash  2026-12-30T17:21:47

````
command:
cd /WORK/PC-8200025; T=/TOOLS/read_paper.py; python3 -I $T math/0409079 --lines 240-396 | grep -v '^ *[0-9]*: *$' | cut -c1-900; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -s -L -A "$UA" -o dl/z25686904/p.pdf https://zenodo.org/api/records/25686904/files/dobrushin-magnetization-profile.pdf/content; which pdftotext gs; ls -la dl/z25686904

description:
Read the coarse graining section and download the predecessor
````

### TOOL RESULT  2026-12-30T17:21:48

````
240: extremal invariant states, i.e. that for $\beta>\beta_{c}$ all the
  241: translation invariant Gibbs
  242: states are of the form $\lambda\mu^{+}_{\beta}+(1-\lambda)\mu^{-}_{\beta}$ for some $\lambda\in[0,1]$.
  244: $\bullet$ Pisztora’s coarse graining.
  246: A description of the Ising model close to the critical temperature
  247: requires a renormalization procedure in order to deal with the
  248: diverging correlation length.
  249: A crucial tool for implementing this is the Pisztora’s coarse graining
  250: [ Pi ] which provides an accurate description of the typical
  251: configurations of the Ising model (and more generally of the
  252: $q$-Potts model) in terms of the FK representation.
  253: This renormalization scheme is at the core of many works on the Ising
  254: model and in particular it was essential for the analysis of phase
  255: coexistence (see [ C , CP , B1 , BIV ] ).
  257: The main features of the coarse graining will be recalled in Subsection
  258: 3.1 .
  259: Nevertheless, we stress that its implementation is based upon two
  260: hypothesis:
  262: (1)
  264: The inverse temperature $\beta$ should be above the slab
  265: percolation threshold (see [ Pi ] ).
  267: (2)
  269: The uniqueness of the FK measure, i.e.
  270: $\Phi^{{\rm f}}_{\beta}=\Phi^{{\rm w}}_{\beta}$.
  272: The first assumption was proved to hold for the Ising model as soon as
  273: $\beta>\beta_{c}$ [ B2 ] and as a consequence of Theorem
  274: 2.1 , the second is also valid for $\beta>\beta_{c}$.
  275: Thus for the Ising model, Pisztora’s coarse graining applies in the
  276: whole of the phase transition regime and from [ CP ] the Wulff
  277: construction in dimension $d\;\geqslant\;3$ is valid up to the critical temperature.
  279: ## 3. Proof of Theorem 2.1
  281: Let us briefly comment on the structure of the proof.
  282: It is well known that the wired measure $\Phi^{{\rm w}}_{\beta}$
  283: dominates the free measure $\Phi^{{\rm f}}_{\beta}$ in the FKG sense
  284: thus the core of the proof is to prove the reverse inequality.
  285: The first step is to show that $\Phi^{{\rm f}}_{\beta}$ dominates
  286: the FK counterpart of the finite volume Gibbs measure $\mu^{h}_{\beta,\Lambda}$ for some value of $h>0$ and independently of $\Lambda$.
  287: This is achieved by introducing intermediate random variables $Z$
  288: (Subsection 3.2 ) and
  289: $\widehat{Z}$ (Subsection 3.3 ) which can be compared
  290: thanks to a coupling (Subsection 3.4 ).
  291: We then rely on a result by Lebowitz [ L2 ]
  292: and Messager, Miracle Sole, Pfister [ MMP ] which ensures
  293: that $\mu^{h}_{\beta,\Lambda}$ converges to $\mu^{+}_{\beta}$ in the
  294: thermodynamic limit.
  295: From this, we deduce that $\Phi^{{\rm f}}_{\beta}$ dominates
  296: $\Phi^{{\rm w}}_{\beta}$ in the FKG sense (Subsection 3.5 ).
  298: ### 3.1. Renormalization
  300: We recall the salient features of Pisztora’s coarse graining
  301: and refer to the original paper [ Pi ] for the details.
  302: The reference scale for the coarse graining is an integer $K$ which
  303: will be chosen large enough.
  304: The space ${\mathbb{Z}}^{d}$ is partitioned into blocks of side length $K$
  306: $\displaystyle\forall x\in K\,{\mathbb{Z}}^{d},\qquad{\mathbb{B}}_{K}(x)=x+\left\{-\frac{K}{2}+1,\dots,\frac{K}{2}\right\}^{d}\,.$
  308: First of all we shall set up the notion of good block on the $K$-scale which characterizes a local equilibrium in a pure phase.
  310: ###### Definition 3.1 .
  312: A block ${\mathbb{B}}_{K}(x)$ is said to be good with respect to the bond configuration
  313: $\omega\in\Omega$ if the following events are satisfied
  315: (1)
  317: There exists a crossing cluster ${\bf C}^{*}$ in ${\mathbb{B}}_{K}(x)$ connected to all
  318: the faces of the inner vertex boundary of ${\mathbb{B}}_{K}(x)$ .
  320: (2)
  322: Any FK-connected cluster in ${\mathbb{B}}_{K}(x)$ of diameter larger than $\sqrt{K}/10$
  323: is contained in ${\bf C
[... 3876 more characters cut ...]
````

## ASSISTANT  2026-12-30T17:21:52

The main target is still unclaimed in the repeated search. I have the coarse-graining inputs in opened sources and am now reading the predecessor preprint.

### TOOL CALL Bash  2026-12-30T17:21:54

````
command:
cd /WORK/PC-8200025; gs -q -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/z25686904/p.txt dl/z25686904/p.pdf; wc dl/z25686904/p.txt; sed 's/  */ /g' dl/z25686904/p.txt | grep -v '^ *$' | head -c 26000

description:
Extract and read the predecessor preprint
````

### TOOL RESULT  2026-12-30T17:21:54

````
444  4264 44340 dl/z25686904/p.txt
 Alogarithmic bound on the Dobrushin
 magnetization profile in three dimensions
 ∗
 Yitzchak Shmalo
 27 December 2026
 Abstract
 For the nearest-neighbor Ising model in a box of width 2ℓ+1, with plus boundary above the
 midplane and minus below it, we obtain a lower bound on the magnetization at every site above
 height C logℓ. The bound is an arbitrarily prescribed fraction of the spontaneous magnetization,
 at every fixed inverse temperature above criticality. We use a two-dimensional infrared estimate
 on sums over vertical windows and a joint surface-order estimate for disjoint cubes.
 1 Introduction
 How far above the change of boundary sign must one go to recover most of the plus-phase mag-
 netization? Gheissari and Lubetzky [8] study the maximum height of a geometric interface at low
 temperature. Jiang and Lang [9] use reflection positivity for entire columns and a folding com-
 parison to obtain rigidity in dimensions at least four. In three dimensions their horizontal Green
 function diverges. We retain its logarithmic divergence and average over a matching number of
 levels. This gives a bound for a one-point function throughout the ordered phase. It leaves the
 existence of a roughening transition open.
 At low temperature Dobrushin [2] proved that the three-dimensional interface is rigid, and van
 Beijeren [3] showed by correlation inequalities that the interface stays sharp for every β above the
 critical value of the two-dimensional model. Theorem 1.1 applies to every β > βc(Z3), including
 temperatures at which the interface is expected to be rough, and bounds by C logℓ the height above
 which the mean spin is within 2εm of the magnetization. Let D = [−ℓ,ℓ]2×[−ℓ,ℓ−1] with integer
 ℓ P
 coordinates (x,z). Spins σu = ±1 have weights proportional to exp(β uv σuσv) over unordered
 nearest-neighbor bonds meeting the box. Outside, set σx,z = s(z), equal to 1 for z ≥ 0 and −1
 otherwise. Write ⟨·⟩ for expectation and m for the infinite-volume plus-state magnetization.
 ℓ
 3
 Theorem 1.1. For β > β (Z ) and 0 < ε ≤ 1/2 there is a finite C = C(β,ε) such that for all
 c
 sufficiently large ℓ and every x,
 Clogℓ≤z≤ℓ−1 =⇒ ⟨σx,z⟩ =−⟨σx,−1−z⟩ ≥(1−2ε)m.
 ℓ ℓ
 The proof finds a single level with large mean in a wider auxiliary slab. A weak field penalizes
 negative initial sums. Surface-order large deviations keep most windows away from intermediate
 magnetization. Overlap forces the signs to agree on a long interval. Only after averaging over the
 choice of interval do we return to a deterministic level.
 ∗Einstein Institute of Mathematics and the Rachel and Selim Benin School of Computer Science and Engineering,
 The Hebrew University of Jerusalem, Jerusalem, Israel. Work done while in research partnership with Axia (BRAG
 Research Partnership).
 1
 2 The auxiliary measure and the box
 2
 Put n = ℓ+1, take even L ≥ 2ℓ+3 and let V = T ×[−n,n−1] with T = (Z/LZ) . In the periodic
 zero-field model reverse the signs of the bonds from level n − 1 to −n, obtaining µ0. Set
 j−1
 X ηF −2XX
 F = s(z)σ , dµ∝e dµ , p(z)=E σ , P =L σ .
 x,z 0 µ x,z j x,z
 x,z x z=0
 Extend each column by reversing sign after 2n levels. The upward shift U preserves µ0 since bond
 products are periodic on the extension. As F is the extended sum over levels 0,...,2n−1, we have
 F(U−jσ)=F(σ)−2L2P . Injectivity gives, for η > 0,
 j
 2
 −2ηL
 µ(Pj < −1) ≤ e (0 ≤ j ≤ n). (1)
 We detail the folding comparison of [9]. Pair each upper site u with u¯ at height −1 − z. Put
 a =(σ +σ )/2andt =(σ −σ )/2. OnA={u:t =0}onlytheevenpartisactive. Elsewhere
 u u u¯ u u u¯ u
 only the odd part is active. Paired bonds contribute 2β(a a +t t ) and the two exceptional layers
 u v u v
 contribute site factors exp(±β(a2 − t2)). Thus the weight of A is a product of site factors times
 u u
 Z (0)Z c(K), where Z uses coupling 2β on the induced upper graph and Ku = 2η initially.
 A 
[... 20883 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:21:55

````
command:
cd /WORK/PC-8200025; T=/TOOLS/read_paper.py; python3 -I $T 2604.18558 --lines 276-330 | grep -v '^ *[0-9]*: *$'| cut -c1-900; echo ====JL2; python3 -I $T 2611.27805 --lines 75-296 | grep -v '^ *[0-9]*: *$' | cut -c1-600 | head -150

description:
Read Remark 1.3 and Jiang-Lang Section 2
````

### TOOL RESULT  2026-12-30T17:21:55

````
277: ($\star$)
  279: $\left|\frac{\phi_{p+z,q}[F(\omega)]}{\phi_{p,q}[F(\omega)]}\right|\leq 2\exp(c_{\varepsilon}|\mathsf{Supp}_{F}|),$
  281: where $\mathsf{Supp}_{F}$ is the support of $F$ .
  283: ###### Remark 1.3 (Example of “good” parameters) .
  285: The set $\mathcal{G}_{\mathsf{FK}}$ includes the following triplets.
  287: •
  289: $d\geq 2$, $q\geq 1$ and $p<p_{c}$,
  291: •
  293: $d=2$, $q\geq 1$ and $p>p_{c}$,
  295: •
  297: $d\geq 3$, $q=2$ and $p>p_{c}$,
  299: The first point follows from the subcritical sharpness of FK-percolation, proved in [ 11 ] . The second point follows from the first point and duality. The third point is more subtle: the local uniqueness (item (2.b)) follows by combining the celebrated argument from Bodineau [ 3 ] with the renormalisation tools developed by Pisztora [ 34 ] (see also [ 37 ] for a more direct argument) whereas the mixing property (item (1)) is the main result of [ 9 ] . It is worth pointing out that one of the main ingredients of [ 9 ] is a renormalisation scheme that heavily relies on [ 3 ] .
  301: We note that it is expected that $\mathcal{G}_{\mathsf{FK}}$ coincides with the set of off-critical parameters for the FK measure, with property (2.a) (resp. (2.b)) of Definition 1.1 corresponding to subcritical (resp. supercritical) parameters.
  302: This deep conjecture still remains to be proved when $d\geq 3$ and $p>p_{c}$. Let us mention that proving item (2.b) corresponds to proving supercritical sharpness and also that item (1) is not expected to follow directly from item (2.b) (see the open problem discussion in [ 9 ] ).
  303: Let us conclude this remark by mentioning that supercritical sharpness has been proved to hold in a handful of related models, such as Voronoi percolation [ 6 ] and level-set percolation of the discrete Gaussian free field [ 10 ] .
  304: Maybe more related to this work is the case of the discrete $\varphi^{4}$ model, treated in the recent [ 19 ] .
  306: On the side of the Potts model, we define $\mathcal{G}_{\mathsf{Potts}}$ to be the set of parameters $(d,\beta,q)$ such that $(d,p(\beta),q)\in\mathcal{G}_{\mathsf{FK}}$, where we recall that $p(\beta)=1-\mathrm{e}^{-\beta}$.
  307: The previous theorem allows us to derive the following result, concerning the analyticity of the magnetisation of the Potts model and of the function $\theta$ in the FK measure.
  308: We note that in the case $q=2$, it totally determines the domain of analyticity of $\theta$. As mentioned earlier, the question was originally raised by Kesten [ 23 ] in the context of Bernoulli percolation.
  310: ###### Theorem 1.4 .
  312: The following are true.
  314: •
  316: Let $(d,p_{0},q)\in\mathcal{G}_{\mathsf{FK}}$ .
  317: Then, the function $p\in(0,1)\mapsto\theta(p)$ admits an analytic extension around $p_{0}$ .
  319: •
  321: Let $(d,\beta_{0},q)\in\mathcal{G}_{\mathsf{Potts}}$ .
  322: Then, the function $\beta>0\mapsto m^{*}(\beta)$ admits an analytic extension around $\beta_{0}$ .
  324: We highlight one important consequence of the result concerning the Ising model.
  326: ###### Corollary 1.5 .
  328: For any $d\geq 2$, the spontaneous magnetisation of the Ising model $m^{*}$ is real analytic on $\mathbb{R}_{>0}\setminus\{\beta_{c}\}$.
  330: We emphasize that the result is new only for dimensions $d\geq 3$, since in two dimensions it is known since the work [ 40 ] .
====JL2
   75: ## 2. A Gibbs state on an antiperiodic slab and a covariance estimate
   77: Fix $D\geq 3$ and $\beta>0$. In this section, we apply the infrared bound [ 10 ] to columns of spins in an antiperiodic slab. We first derive a covariance bound for general spin measures on $\mathbb{Z}^{D}$ arising from local limits of periodic measures on tori. Let $\rho$ be a nonzero finite measure supported on a compact subset $\Omega\subset\mathbb{R}^{N}$ for some $N\in\mathbb{N}$. Let $\mathbb{T}_{L}:=(\mathbb{Z}/L\mathbb{Z})^{D}$ be the torus with length $L\geq 3$. For $h\in\mathbb{R}^{N}$, consider 
[... 11795 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:31:44

````
command:
cd /WORK/PC-8200025; mkdir -p out/src out/runs; date -u; cat > notes.md <<'EOF'
# notes (session memory)
NEW ROUTE (17:20-): full C sqrt(log l), no loglog, no descent. Answers Zenodo 25686904 Section 7 Q1 exactly.
Pieces:
A nu = limit Lambda->Z^2 of slab I_n, seam antiperiodic, field eta*tau, outside columns tau. monotone coupling of agreement set. RP axis+diag.
B Thm2: E(F0-Fx)^2 <= 2A a(x) D0, A=8/(1-4/pi^2), via product with massive GFF.
C cells side q const. good cell: all U_s(v) (local uniqueness, s=sqrt q) + column densities two sided + small clusters. P(Q subset bad)<=rho^|Q|, rho->0 as q->inf.
  adjacent good cells same sign. column-layer mean within 3delta of s*m.
D filter: v0=clip(2/m avg over cell layer), v^i=clip((1+2^-i) avg_{k_i} v^{i-1}), F_W=sum_{Z in W} v^I_Z. k_1=kappa=2^60, k_{i+1}=min(exp(k_i^{1/8}),(log W)^16), s_i=k_i^{1/4}. stop when exp(k_I^{1/8})>=|W|
E Lemma T (Timar type): Gamma *-connected, O nn-comp of complement => *-boundary of Gamma in O is nn-connected (proof by cycles in unit cubes).
F deterministic: V_i=comps>=s_i, E_l^{(i)} from fills of comps<s_i. U_i -> V_i near or in E_i^{(i)}. relevant z: structural (near V_i for all i => counted by V'_1) or noise G_j.
G counting: E exp(2|V'_1|)<=e^{2N}, P(G_j in 2^-j of columns)<=exp(-N k_{j-1}^0.3) => D0(F_W)<=C uniformly in W,n,eta (chessboard + cut cost e^{4beta+1} per tile)
H cubes: fail => sum f(Gamma)>=eps1 M^2/45, f=min(|G|^1.5,M^3)/M<=|G|. joint e^{-eps1 M^2 q/90}
I main: eta=l^-4, L>=l^6, P(P_j<-1)<=exp(-2 eta L^2+16 beta n L) by LOCAL shift in box. then predecessor's interval selection. M=A sqrt(log l).
EOF
nproc; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__)"; python3 --version; /TOOLS/python3 -c "import sys,numpy,scipy,mpmath,sympy;print(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; gcc --version | head -1; T=/TOOLS/read_paper.py; python3 -I $T 0711.1713 | head -12; python3 -I $T 2303.08596 --grep "Theorem 1" | cut -c1-900 | head -8; python3 -I $T 1912.07973 --lines 1262-1302 | grep -v '^ *[0-9]*: *$' | cut -c1-900

description:
Save notes, check software, open three more sources
````

### TOOL CALL WebSearch  2026-12-30T17:31:45

````
query:
Ising model three dimensions Dobrushin boundary conditions interface height upper bound square root of log all temperatures below critical infrared bound nonlinear column observable 2026

mode:
extended
````

### TOOL RESULT  2026-12-30T17:31:46

````
Wed Dec 30 17:31:44 UTC 2026
1
2.3.4 1.16.3 1.4.1
Python 3.12.9
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
cache file: /PAPERS/0711.1713.txt (377 lines)
# Bondary-connectivity via graph theory

arXiv:0711.1713 (fetched 2026-12-30)

## Abstract

We generalize theorems of Kesten and Deuschel-Pisztora about the connectedness of the exterior boundary of a connected subset of $\mathbb{Z}^d$, where "connectedness" and "boundary" are understood with respect to various graphs on the vertices of $\mathbb{Z}^d$. We provide simple and elementary proofs of their results. It turns out that the proper way of viewing these questions is graph theory, instead of topology.

Full text source: arxiv html

section headings:
 1262: (5.17)
 1264: And for every $p_{\perp}\in[-\pi,\pi]^{d-1}$ there exists a positive measure $\mu_{p_{\perp},\beta}$ of finite mass such that for every $p_{1}\in[-\pi,\pi]$
 1266: $\widehat{S}_{\rho,\beta}(p)=\int_{0}^{\infty}\frac{e^{a}-e^{-a}}{\mathscr{E}_{1}(p_{1})+(e^{a/2}-e^{-a/2})^{2}}d\mu_{p_{\perp},\beta}(a),$
 1268: (5.18)
 1270: with $\mathscr{E}_{1}(k):=2[1-\cos(k)]=4\sin^{2}(k/2).$
 1272: Although the spectral representation is quite well-known (cf. [ 21 ] and references therein) for completeness of the presentation we include the derivation of ( 5.17 ) in the Appendix.
 1273: Equation ( 5.18 ) then follows by applying ( 5.17 ) to the function
 1275: $v_{p_{\perp}}(x_{\perp}):=\frac{1}{\sqrt{|\Lambda^{(d-1)}_{\ell}|}}e^{ip_{\perp}\cdot x_{\perp}}\mathbb{I}\left[x\in\Lambda_{\ell}^{(d-1)}\right]$
 1277: and taking the limit $\ell\to\infty$. Here $\Lambda^{(d-1)}_{\ell}$ is the $d-1$ dimensional version of the box $\Lambda_{L}$ and
 1278: $\mathbb{I}[\cdot]$ is the indicator function. The convergence is facilitated by the exponential decay of correlations at $\beta<\beta_{c}$.
 1280: Of particular interest for us are the following implications of ( 5.18 ) (the first was noted and applied in [ 21 ] ).
 1282: ###### Proposition 5.4
 1284: For a n.n.f. model on $\mathbb{Z}^{d}$ ($d\geq 1$), at any $\beta<\beta_{c}(\rho)$:
 1286: 1.
 1288: $\widehat{S}_{\rho,\beta}(p_{1},p_{2},\dots,p_{d})$ is monotone decreasing in each $|p_{j}|$ , over $[-\pi,\pi]$ ,
 1290: 2.
 1292: $\mathscr{E}_{1}(p_{1})\widehat{S}_{\rho,\beta}(p)$ and $|p_{1}|^{2}\widehat{S}_{\rho,\beta}(p_{1})$
 1293: are monotone increasing in $|p_{1}|$ ,
 1295: 3.
 1297: the function
 1299: $\widehat{S}^{(mod)}_{\rho,\beta}(p):=\widehat{S}_{\rho,\beta}(p)+\widehat{S}_{\rho,\beta}(p+\pi(1,1,0,\dots,0))$
 1301: (5.19)
````

### TOOL RESULT  2026-12-30T17:31:54

````
Web search results for query: "Ising model three dimensions Dobrushin boundary conditions interface height upper bound square root of log all temperatures below critical infrared bound nonlinear column observable 2026"

Links: [{"title":"Maximum and shape of Interfaces in 3D Ising Crystals","url":"https://arxiv.org/html/1901.04980v3"},{"title":"ENTROPIC REPULSION OF 3D ISING INTERFACES CONDITIONED TO STAY ABOVE A FLOOR","url":"https://arxiv.org/pdf/2112.05133"},{"title":"GFF for 3D Ising interfaces in three moves of Tetris","url":"https://arxiv.org/pdf/2611.16943"},{"title":"GFF for 3D Ising interfaces in three moves of Tetris","url":"https://arxiv.org/html/2611.16943"},{"title":"Entropic repulsion of 3D Ising interfaces conditioned to stay above a floor","url":"https://arxiv.org/html/2112.05133"},{"title":"[2112.05133] Entropic repulsion of 3D Ising interfaces conditioned to stay above a floor","url":"https://arxiv.org/abs/2112.05133"},{"title":"Entropic repulsion of 3D Ising interfaces conditioned to stay above a floor","url":"https://projecteuclid.org/journals/electronic-journal-of-probability/volume-28/issue-none/Entropic-repulsion-of-3D-Ising-interfaces-conditioned-to-stay-above/10.1214/23-EJP987.full"},{"title":"Scaling limits of the single-curve interface and outermost loops in the planar random field Ising model","url":"https://arxiv.org/html/2606.13147"},{"title":"Conformal covariance of connection probabilities in the 2D critical FK-Ising model","url":"https://arxiv.org/pdf/2411.01467"},{"title":"Scaling limits of the single-curve interface and outermost loops in the planar random field Ising model","url":"https://arxiv.org/pdf/2606.13147"}]

The search didn't turn up anything that directly matches the specific bounds in your query, such as a square-root-of-log upper bound on the interface height, an infrared bound, or a nonlinear column observable. The results do cover the surrounding theory.

- **Rigidity at low temperature:** Dobrushin's 1972 result is that the plus/minus interface stays localized, with height fluctuations that are O(1) everywhere, and this extends to every dimension d≥3 (for large enough β).
- **Maximum height (log scaling):** A 2020s large-deviation paper gives a law of large numbers for the interface maximum M_n in a cube of side n, with M_n/log n→2/α_β as n→∞, in probability. This is a log n law, not the square-root-of-log bound in your query.
- **Entropic repulsion under a floor:** With a hard floor, one paper identifies an explicit h_n^*=(c⋆+o(1))log n as the threshold where the interface lifts off height 0 (the paper is arXiv 2112.05133, published in EJP).
- **Strip fluctuations:** Without a floor, the interface in a strip has √n height fluctuations, and it converges to a Brownian bridge under diffusive rescaling.
- **Tilted boundary conditions:** Rigidity fails when the boundary conditions are tilted, and a recent arXiv paper (2611.16943, "GFF for 3D Ising interfaces in three moves of Tetris") concerns the scaling limit of these interface fluctuations, which it describes in terms of the column magnetization. I could not confirm from these snippets which results that paper proves.

I found no sources on an infrared bound or a nonlinear column observable in this setting, so those claims in your query remain unverified. Checking the full text of 2611.16943 would be the most direct route to its exact statements.


````

### TOOL CALL Bash  2026-12-30T17:32:00

````
command:
cd /WORK/PC-8200025; T=/TOOLS/read_paper.py; python3 -I $T 2611.16943 | sed -n '1,14p' | cut -c1-1800; python3 -I $T 2611.16943 --grep "log" | cut -c1-500 | head -14; echo; python3 -I $T 2303.08596 | sed -n '1,12p' | cut -c1-1500;  python3 -I $T 0711.1713 --grep "Theorem" | cut -c1-900 | head -14; taskset -p $$; cat /proc/loadavg

description:
Open the closest related papers found by the search
````

### TOOL RESULT  2026-12-30T17:32:01

````
cache file: /PAPERS/2611.16943.txt (12776 lines)
# GFF for 3D Ising interfaces in three moves of Tetris

arXiv:2611.16943 (fetched 2026-12-28)

## Abstract

We show that at sufficiently large inverse temperature $\beta>0$, the 3D Ising model on the torus, under boundary conditions that have a positive fixed slope $\theta_1,\theta_2>0$, has a GFF scaling limit for its interface. The proof goes through three steps of a Tetris map, which lets cubes drop according to gravity in each of the three axes, yielding a Solid-On-Solid (SOS) surface, then a Half-Monotone SOS (HMSOS) surface and then a monotone surface (dimers). We establish GFF limits sequentially for these models, in particular resolving the analogous problem for $(2+1)$D SOS. Prior to this work, the only low-temperature roughness result for tilted SOS was non-quantitative (Sheffield '05, for slopes with a noninteger $\theta_i$), while for tilted 3D Ising even roughness had remained open since the 1970s. Our results settle this and show that for any fixed $\theta_1,\theta_2>0$ the GFF behavior of 3D Ising/SOS/HMSOS at zero temperature (Kenyon '01 and Kenyon-Okounkov-Sheffield '06) extends to large fixed $\beta$. A crucial ingredient is an improved RG analysis for interacting dimers, of independent interest, that allows the interactions to be large on sufficiently rare patterns.

Full text source: arxiv html

section headings:
   11: # GFF for 3D Ising interfaces in three moves of Tetris
   32: ###### Abstract.
    7: We show that at sufficiently large inverse temperature $\beta>0$, the 3D Ising model on the torus, under boundary conditions that have a positive fixed slope $\theta_1,\theta_2>0$, has a GFF scaling limit for its interface. The proof goes through three steps of a Tetris map, which lets cubes drop ac
   34: We show that at sufficiently large inverse temperature $\beta>0$, the 3 d Ising model on the torus, under boundary conditions that have a positive fixed slope $\theta_{1},\theta_{2}>0$, has a GFF scaling limit for its interface. The proof goes through three steps of a Tetris map, which lets cubes dr
   43: The low-temperature 3 d Ising model under Dobrushin boundary conditions—plus spins below a reference plane and minus spins above it—exhibits an interface separating the two pure phases. When the reference plane is horizontal, this interface is rigid at low temperature by the classical work of Dobrus
  188: In his milestone paper from 1972, Dobrushin [ 24 ] showed that under horizontal (flat) boundary conditions, at low temperature, the plus/minus interface is rigid: it is localized at a bounded height, implying the existence of a non-translation-invariant Gibbs state for 3 d Ising. Predictions from th
  191: The rigidity argument of Dobrushin fails when the boundary conditions are tilted; indeed, it was widely believed that the 3 d Ising interface would then be rough (even at very large $\beta$). See, e.g., the conjectures of Messager and Miracle-Solé [ 57 , §6] from 1977, and the qualitative prediction
  196: We establish a rough log-correlated phase on tilted tori at large $\beta$ for every slope with $\theta_{1},\theta_{2}>0$.
  201: In 2006, Kenyon, Okounkov and Sheffield [ 44 ] showed logarithmic height variance throughout the liquid phase
  203: For lozenge tilings in the whole plane (Ising on $\mathbb{Z}^{3}$ at slope $(1,1)$ and $\beta=\infty$), the analogue of Kenyon’s GFF limit for domino tilings [ 47 ] was proved by de Tilière [ 22 ] as a special case of a result on critical periodic isoradial dimers.
  217: With height fixed to zero on the boundary of a box, HMSOS is identically zero, whereas SOS undergoes a roughening transition: Fröhlich and Spencer [ 27 ] proved that $\var(\mathfrak{h}(o))\asymp\log n$ at small $\beta$, as in the GFF , a Peierls argument (see [ 10 , 28 ] ) gives $\var(\mathfrak{h}(o
  222: For SOS at high enough temperatures, Lammers and Ott [ 53 ] extended this to every slope, and Ott and Schweiger [ 61 ] 
[... 3131 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:34:05

````
command:
cd /WORK/PC-8200025; cat > out/src/profile_mc.cpp <<'EOF'
// Monte Carlo sanity run (illustration only, no part of the proof).
// Dobrushin box [-l,l]^2 x [-l,l-1], heat bath in checkerboard order.
// Prints the mean spin profile near the centre column, the height where it reaches 0.9 m,
// and the mean square increment of a two-level filtered column observable.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,24)^b^(b<<16);s[1]=rotl(b,37);return r;}
static inline double U(){return (nxt()>>11)*(1.0/9007199254740992.0);}
static double clipd(double x){return x>1?1:(x<-1?-1:x);}
int main(int c,char**v){
  int l=atoi(v[1]); double beta=atof(v[2]); long sweeps=atol(v[3]); s[0]=atol(v[4])*0x9E3779B97F4A7C15ULL+1; s[1]=0xD1B54A32D192ED03ULL;
  for(int i=0;i<20;i++)nxt();
  int A=2*l+3,H=2*l+2; // with a frozen shell
  vector<signed char> g((size_t)A*A*H);
  auto id=[&](int x,int y,int z){return ((size_t)x*A+y)*H+z;};
  for(int x=0;x<A;x++)for(int y=0;y<A;y++)for(int z=0;z<H;z++)g[id(x,y,z)]=(z-l-1>=0)?1:-1;
  double p[13]; for(int h=-6;h<=6;h++)p[h+6]=1/(1+exp(-2*beta*h));
  long th=sweeps/5; int w=max(1,l/4); vector<double> prof(H,0); long cnt=0;
  const int q=2; int nM=0; vector<int> Ms; for(int M=1;(M+4)*q<=l;M*=2)Ms.push_back(M); nM=Ms.size();
  vector<double> D(nM,0),Dr(nM,0); long dc=0; double mref=atof(v[5]);
  for(long t=0;t<sweeps;t++){
    for(int par=0;par<2;par++)for(int x=1;x<A-1;x++)for(int y=1;y<A-1;y++){
      size_t b=id(x,y,0);
      for(int z=1+((x+y+par)&1);z<H-1;z+=2){
        int h=g[b+z-1]+g[b+z+1]+g[b+z-H]+g[b+z+H]+g[b+z-(size_t)A*H]+g[b+z+(size_t)A*H];
        g[b+z]=U()<p[h+6]?1:-1;}}
    if(t>=th&&t%10==0){
      int c0=l+1;
      for(int x=c0-w;x<=c0+w;x++)for(int y=c0-w;y<=c0+w;y++){size_t b=id(x,y,0);for(int z=0;z<H;z++)prof[z]+=g[b+z];cnt++;}
      // filtered observable: q=2, k1=4, window of coarse heights [-M,M)
      for(int y=c0-w;y<=c0+w;y++){
        auto F=[&](int x,int M){double f=0;size_t b=id(x,y,0)+c0;for(int Z=-M;Z<M;Z++){double a=0;for(int j=0;j<4;j++){double e=0;for(int i=0;i<q;i++)e+=g[b+q*(Z+j)+i];a+=clipd(2*e/(q*mref));}f+=clipd(1.5*a/4);}return f;};
        for(int i=0;i<nM;i++){double f0=F(c0,Ms[i]),f1=F(c0+1,Ms[i]),f2=F(c0+w,Ms[i]);D[i]+=(f0-f1)*(f0-f1);Dr[i]+=(f0-f2)*(f0-f2);}
        dc++;}
    }
  }
  int h9=-1; for(int z=l+1;z<H-1;z++)if(prof[z]/cnt>=0.9*mref){h9=z-l-1;break;}
  printf("l=%d beta=%.3f sweeps=%ld m=%.4f height(0.9m)=%d ratio/sqrt(log l)=%.3f profile:",l,beta,sweeps,mref,h9,h9/sqrt(log((double)l)));
  for(int z=l+1;z<H-1&&z<l+13;z++)printf(" %.3f",prof[z]/cnt);
  printf("\n  increment D0 by M:");for(int i=0;i<nM;i++)printf(" M=%d:%.3f",Ms[i],D[i]/dc);
  printf("\n  increment at distance %d by M:",w);for(int i=0;i<nM;i++)printf(" M=%d:%.3f",Ms[i],Dr[i]/dc);printf("\n");
}
EOF
g++ -O3 -march=native -o out/runs/pmc out/src/profile_mc.cpp && mv out/runs/pmc ./pmc
# m reference: Talapov-Bloete formula for the 3D Ising magnetization
python3 -c "
bc=0.2216544
for b in (0.235,0.25,0.30):
    t=1-bc/b; print(b, t**0.32694109*(1.6919045-0.34357731*t**0.50842026-0.42572366*t))"
time ./pmc 8 0.25 2000 1 0.75

description:
Write and smoke-test the Monte Carlo sanity program
````

### TOOL RESULT  2026-12-30T17:34:06

````
0.235 0.6216084765944895
0.25 0.7509250410857177
0.3 0.9071727956415941
l=8 beta=0.250 sweeps=2000 m=0.7500 height(0.9m)=3 ratio/sqrt(log l)=2.080 profile: 0.163 0.431 0.609 0.696 0.726 0.744 0.755 0.825
  increment D0 by M:
  increment at distance 2 by M:

real	0m0.048s
user	0m0.044s
sys	0m0.004s
````

### TOOL CALL Bash  2026-12-30T17:34:11

````
command:
cd /WORK/PC-8200025; cat > mcrun.sh <<'EOF'
for b in "0.235 0.6216" "0.25 0.7509"; do set -- $b
 (for l in "8 400000" "16 200000" "32 80000" "64 30000"; do set -- $b $l; ./pmc $3 $1 $4 7 $2; done > out/runs/profile_mc_$1.txt 2>&1) &
done; wait
EOF
setsid nohup sh mcrun.sh > /dev/null 2>&1 &
sleep 20; cat /WORK/PC-8200025/out/runs/profile_mc_*

description:
Start the Monte Carlo runs in the background
````

### TOOL RESULT  2026-12-30T17:34:31

````
[1]+  Done                    setsid nohup sh mcrun.sh > /dev/null 2>&1
l=8 beta=0.235 sweeps=400000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.100 0.278 0.422 0.516 0.581 0.625 0.674 0.760
  increment D0 by M:
  increment at distance 2 by M:
l=8 beta=0.250 sweeps=400000 m=0.7509 height(0.9m)=3 ratio/sqrt(log l)=2.080 profile: 0.159 0.422 0.597 0.686 0.730 0.749 0.769 0.817
  increment D0 by M:
  increment at distance 2 by M:
````

## ASSISTANT  2026-12-30T17:35:03

The Monte Carlo runs cleanly: the 0.9m heights are 3 to 4 at `l=8`. Now the checker, with its independent parts written as separate functions so I can develop and time them in parallel.

### TOOL CALL Bash  2026-12-30T17:36:27

````
command:
cd /WORK/PC-8200025; cat > out/verify.py <<'EOF'
#!/usr/bin/env python3
"""Checks of the finite ingredients of proof.md.  Run: python3 -I verify.py  (one core, about one minute).
Optional: python3 -I verify.py N   runs only the part for claim N.

The theorems are infinite-volume statements.  They rest on the written proof.  This program tests every
deterministic lemma, every constant and the exactly computable cases that the proof uses, and says so in each line."""
import sys, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy import ndimage
import mpmath as mp
mp.mp.dps = 50
NN = ndimage.generate_binary_structure(3, 1)      # 6 neighbours
ST = ndimage.generate_binary_structure(3, 3)      # 26 neighbours

def report(name, ok, detail=""):
    print("   [%s] %s%s" % ("ok" if ok else "FAILED", name, (": " + detail) if detail else ""), flush=True)
    return bool(ok)

# ---------------------------------------------------------------- claim 1: shift identity, selection, arithmetic
def claim1():
    ok = True
    bad = 0; cnt = 0
    for n in range(2, 6):
        tau = [1 if z >= 0 else -1 for z in range(-n, n)]
        cols = list(itertools.product((-1, 1), repeat=2*n))
        def shift(S, j):
            S = list(S)
            for _ in range(j):
                S = S[1:] + [-S[0]]
            return S
        def vert(S):
            return sum(S[i]*S[i+1] for i in range(2*n-1)) - S[-1]*S[0]
        rnd = random.Random(n)
        for S in cols:
            for j in range(0, n+1):
                T = shift(S, j); cnt += 1
                if sum(a*b for a, b in zip(tau, T)) != sum(a*b for a, b in zip(tau, S)) - 2*sum(S[n:n+j]): bad += 1
                if vert(T) != vert(S): bad += 1
                S2 = cols[rnd.randrange(len(cols))]
                if sum(a*b for a, b in zip(T, shift(S2, j))) != sum(a*b for a, b in zip(S, S2)): bad += 1
    ok &= report("local antiperiodic shift identities, all columns, n = 2..5", bad == 0, "%d cases" % cnt)
    # arithmetic of Section 8, exact
    bad = 0; cnt = 0
    for mi in range(1, 101):
        m = Fr(mi, 100)
        for div in (100, 137, 1000):
            e = m/div; cnt += 1
            H = -((-2*m.denominator)//m.numerator); R = 1 - ((-3*m.denominator)//m.numerator)
            if not Fr(2, H) + 14*e < 2*m: bad += 1
            if not (R >= 3 and 1 - (R-1)*(m-7*e) <= -1): bad += 1
            if not (m-7*e)*(1-3*e) - 3*e >= m - 13*e: bad += 1
            if not 2*e < Fr(1, 2): bad += 1
    ok &= report("choices of H, R and the final inequality, exact", bad == 0, "%d parameter pairs" % cnt)
    # selection of an interval
    rnd = random.Random(5); bad = 0; worst = 0
    for _ in range(3000):
        R = rnd.randint(3, 6); J = rnd.randint(2, 5); H = rnd.randint(1, 4); M = H*rnd.randint(1, 3); h = M//H
        top = R**J*M
        offs = list(range(0, top-M+1, h))
        B = sorted(rnd.sample(offs, min(len(offs), rnd.randint(0, 12))))
        fam = []
        for a in B:
            if all(abs(a-b) >= M for b in fam): fam.append(a)
        spoiled = sum(any(R**(j-1)*M <= a and a+M <= R**j*M for a in B) for j in range(1, J+1))
        if spoiled > 2*len(fam): bad += 1
        worst = max(worst, spoiled - 2*len(fam))
    ok &= report("spoiled intervals <= 2 x maximal disjoint family", bad == 0, "3000 random families")
    return ok

# ---------------------------------------------------------------- claim 2: spectral inequality
def ising_torus(L, beta, h):
    st = np.array(list(itertools.product((-1, 1), repeat=L)))
    row = np.exp(beta*(st*np.roll(st, 1, 1)).sum(1)/2 + h*st.sum(1)/2)
    T = row[:, None]*np.exp(beta*st@st.T)*row[None, :]
    T /= T.max()
    P = [np.eye(len(st))]
    for _ in range(L): P.append(P[-1]@T)
    Z = np.trace(P[L]); s0 = st[:, 0]
    mean = (np.diag(P[L])*s0).sum()/Z
    C = np.zeros((L, L))
    for j in range(L):
        W = P[j]*P[L-j].T
        for x in range(L): C[j, x] = s0@W@st[:, x]/Z - mean**2
    return C

def claim2():
    ok = True
    iv = mp.iv; iv.dps = 40
    A = 8/(1-4/iv.pi**2)
    ok &= report("constant A = 8/(1-4/pi^2) lies in [13.451, 13.453]", A.a > mp.mpf("13.451") and A.b < mp.mpf("13.453"))
    q = mp.quad(lambda k: 2*(mp.pi-abs(k))*(2-2*mp.cos(k)), [-mp.pi, 0, mp.pi])/(4*mp.pi**2)
    ok &= report("diamond integral equals 1-4/pi^2", abs(q-(1-4/mp.pi**2)) < mp.mpf(10)**-35)
    bad = 0
    g = [Fr(i, 40) for i in range(-40, 41)]
    for r in [Fr(i, 41) for i in range(0, 41)]:
        f = [(1-r*r)/(1-2*r*c+r*r) for c in g]; e = [(2-2*c)*x for c, x in zip(g, f)]
        bad += any(a > b for a, b in zip(f, f[1:])) + any(a < b for a, b in zip(e, e[1:]))
    ok &= report("Poisson kernel monotone both ways, exact rationals", bad == 0, "41 x 81 grid")
    # Gaussian field in (almost) infinite volume with nonlinear one-site observables of known covariance
    N = 256; k = 2*np.pi*np.fft.fftfreq(N); lam = (2-2*np.cos(k))[:, None]+(2-2*np.cos(k))[None, :]
    top = 0; low = 9; viol = 0; cases = 0; Af = float(A.b)
    for m2 in (1.0, 0.2, 0.05):
        G = np.fft.ifft2(1/(m2+lam)).real; rho = G/G[0, 0]
        obs = {"H1": rho, "H2": rho**2, "H3": rho**3, "H9": rho**9, "sign": 2/np.pi*np.arcsin(np.clip(rho, -1, 1)),
               "exp": (np.exp(4*rho)-1)/(np.exp(4)-1)}
        for C in obs.values():
            cases += 1
            Ch = np.fft.fft2(C).real; D0 = 2*(C[0, 0]-C[1, 0]); r = (lam*Ch).max()/D0
            top = max(top, r); viol += r > Af
            h = N//2; dia = (np.abs(k)[:, None]+np.abs(k)[None, :]) <= np.pi+1e-12
            low = min(low, Ch[dia].min()/Ch[h, 0])
            viol += Ch[dia].min() < Ch[h, 0]*(1-1e-6)
            for x in (1, 2, 5, 20, 60):
                viol += 2*(C[0, 0]-C[x, 0]) > 2*Af*D0*(np.pi/32+np.pi/4*np.log(np.pi*np.sqrt(2)*x))
    ok &= report("Gaussian field, nonlinear observables", viol == 0, "%d cases, largest ratio %.3f (bound %.3f)" % (cases, top, Af))
    # negative control: the diagonal step is false on the standard torus, hence the infinite-volume state is needed
    best = 0; ax = 0
    for b in np.linspace(0.05, 0.9, 18):
        for h in (0, 0.2, 0.5, 1.0, 2.0):
            C = ising_torus(6, b, h); Ch = np.fft.fft2(C).real
            best = min(best, (Ch[2, 5]-Ch[3, 0])/C[0, 0]); ax = max(ax, (Ch[3, :]*4 - 4*Ch[3, 0]).max()/C[0, 0])
    ok &= report("negative control: diagonal step fails on the 6 x 6 torus", best < -1e-7, "largest violation %.1e" % -best)
    ok &= report("axis step holds on the 6 x 6 torus", ax < 1e-12)
    return ok

# ---------------------------------------------------------------- claim 3: filtered column observable
def outer_parts(gam):
    """components of the complement of a cell set (padded box = Z^3), the unbounded one first"""
    p = np.pad(gam, 1); lab, n = ndimage.label(~p, NN)
    ext = lab == lab[0, 0, 0]
    return ext[1:-1, 1:-1, 1:-1]

def lemma_T(gam):
    """every nn-component O of the complement (inside the box): its cells *-adjacent to gam are nn-connected"""
    lab, n = ndimage.label(~gam, NN); near = ndimage.binary_dilation(gam, ST)
    for i in range(1, n+1):
        if ndimage.label((lab == i) & near, NN)[1] > 1: return False
    return True

def filters(v0, ks, slack=True):
    vs = [v0]
    for i, k in enumerate(ks, 1):
        c = np.concatenate([[0], np.cumsum(vs[-1])]); L = len(vs[-1])
        avg = (c[k:]-c[:-k])/k
        vs.append(np.clip((1+(2.0**-i if slack else 0))*avg, -1, 1))
    return vs

def filter_trial(rng, ks, ss, slack=True, coherent=True):
    X = 2*(ss[-1]+3)+1; H = 150; c = X//2; I = len(ks)
    bad = rng.random((X, X, H)) < rng.choice([0.0, 0.002, 0.01, 0.03])
    for _ in range(rng.integers(0, 4)):                       # walls with steps
        z = rng.integers(5, H-8); st = rng.integers(0, 4); bad[:, :c, z] = True; bad[:, c:, z+st] = True; bad[:, c-1:c+1, z:z+st+1] = True
    for _ in range(rng.integers(0, 6)):                       # small shells and rods near the centre column
        z = rng.integers(3, H-6); a = rng.integers(1, 4)
        if a == 3: bad[c-1:c+2, c-1:c+2, z:z+3] = True; bad[c, c, z+1] = False
        else: bad[c, c, z:z+rng.integers(1, 7)] = True
    lab, n = ndimage.label(~bad, NN); sg = rng.choice([-1.0, 1.0], n+1)
    sig = sg[lab] if coherent else rng.choice([-1.0, 1.0], bad.shape)
    v = []
    for t in range(2):
        r = rng.choice([-1.0, 1.0], H) if rng.random() < .5 else rng.uniform(-1, 1, H)
        v.append(np.where(bad[c, c], r, sig[c, c]))
    va, vb = filters(v[0], ks, slack), filters(v[1], ks, slack)
    lb, nb = ndimage.label(bad, ST); size = np.bincount(lb.ravel(), minlength=nb+1); size[0] = 0
    T = [size[lb] >= s for s in ss]                            # T[i-1] = V_i
    U = [~((a == b) & (np.abs(a) == 1)) for a, b in zip(va, vb)]
    fills = []
    for g in range(1, nb+1):
        if size[g] < ss[-1]:
            f = ~outer_parts(lb == g)[c, c]
            if f.any(): fills.append((size[g], f))
    E = []
    for i in range(1, I+1):
        e = np.zeros(H, bool)
        for sz, f in fills:
            if sz < ss[i-1]: e |= f
        e = e.astype(float)
        for l in range(1, i+1):
            cs = np.concatenate([[0], np.cumsum(e)]); e = ((cs[ks[l-1]:]-cs[:-ks[l-1]]) >= 2.0**-l*ks[l-1]/4).astype(float)
        E.append(e.astype(bool))
    # implication: Z in U_i  =>  V_i meets [Z, Z+2k_i] or Z in E_i
    good = True
    for i in range(1, I+1):
        Vc = T[i-1][c, c]
        for Z in np.nonzero(U[i])[0]:
            if Z+2*ks[i-1] >= H: continue
            if not (Vc[Z:Z+2*ks[i-1]+1].any() or E[i-1][Z]): good = False
    # relevant heights
    a, b = 2*ks[-1]+2, H-6*ks[-1]-2
    W = np.arange(a, b)
    dF = abs(va[-1][W].sum()-vb[-1][W].sum())
    cur = np.zeros(len(U[-1]), bool); cur[W] = U[-1][W]
    for i in range(I, 0, -1):
        nx = np.zeros(len(U[i-1]), bool)
        for Z in np.nonzero(cur)[0]: nx[Z:Z+ks[i-1]] = True
        cur = nx & U[i-1]
    R = np.nonzero(cur & (np.abs(v[0]-v[1]) > 0))[0]
    if dF > 2*np.e*len(R)+1e-9: good = False
    # V'_i
    Vp = [None]*(I+1); Vp[I] = T[I-1].copy()
    for i in range(I-1, 0, -1):
        near = ndimage.binary_dilation(Vp[i+1], np.ones((1, 1, 8*ks[i]+1), bool))
        ids = np.unique(lb[near & T[i-1]]); ids = ids[ids > 0]
        Vp[i] = Vp[i+1] | np.isin(lb, ids)
    bound = (4*ks[0]+2)*Vp[1][c, c].sum()
    for j in range(2, I+1):
        vz = np.nonzero(Vp[j][c, c])[0]; ez = np.nonzero(E[j-2])[0]
        if len(vz) and len(ez) and np.abs(vz[:, None]-ez[None, :]).min() <= 3*ks[j-1]: bound += (4*ks[j-1]+1)*len(vz)
    if E[-1][a-2*ks[-1]:b+2*ks[-1]].any(): bound += len(W)+2*ks[-1]
    if len(R) > bound: good = False
    return good, len(R), dF

def claim3():
    ok = True
    bad = 0; cnt = 0
    for code in range(1, 4096):
        gam = np.array([(code >> i) & 1 for i in range(12)], bool).reshape(2, 2, 3)
        if ndimage.label(gam, ST)[1] == 1:
            cnt += 1; bad += not lemma_T(gam)
    rng = np.random.default_rng(1)
    for t in range(3000):
        n = int(rng.integers(3, 7)); lab, k = ndimage.label(rng.random((n, n, n)) < rng.uniform(.05, .6), ST)
        if k: cnt += 1; bad += not lemma_T(lab == rng.integers(1, k+1))
    ok &= report("boundary connectivity lemma", bad == 0, "%d *-connected sets, all of the 2x2x3 box included" % cnt)
    # negative control: an nn-separated set (not *-connected) violates it
    gam = np.zeros((9, 3, 3), bool); gam[1, 1, 1] = gam[6, 1, 1] = True
    ok &= report("negative control: a set that is not *-connected violates it", not lemma_T(gam))
    rng = np.random.default_rng(2); bad = 0; tot = 0; mx = 0
    for t in range(350):
        ks, ss = [((4, 9, 20), (2, 3, 6)), ((3, 8), (2, 4)), ((4, 8, 16), (2, 4, 9))][t % 3]
        g, r, d = filter_trial(rng, ks, ss); bad += not g; tot += r > 0; mx = max(mx, d)
    ok &= report("filter lemma and decomposition of the relevant heights", bad == 0, "350 random cell configurations, %d with relevant heights, largest increment %.2f" % (tot, mx))
    f1 = sum(not filter_trial(np.random.default_rng(100+t), (4, 9, 20), (2, 3, 6), slack=False)[0] for t in range(25))
    f2 = sum(not filter_trial(np.random.default_rng(200+t), (4, 9, 20), (2, 3, 6), coherent=False)[0] for t in range(25))
    ok &= report("negative controls: no slack in the filter, incoherent signs", f1 > 0 and f2 > 0, "%d and %d of 25 fail as they must" % (f1, f2))
    # parameters of the multi-scale scheme, 50 digits
    kap = mp.mpf(2)**60; bad = 0; lv = 0
    for lw in [mp.mpf(1), mp.mpf(50), mp.mpf(181), mp.mpf(182), mp.mpf(500), mp.mpf(10)**4, mp.mpf(10)**9, mp.mpf(10)**40, mp.mpf(10)**400]:
        k = [mp.mpf(1), kap]
        while k[-1]**(mp.mpf(1)/8) < lw: k.append(min(mp.floor(mp.exp(k[-1]**(mp.mpf(1)/8))), mp.ceil(lw**16)))
        I = len(k)-1; m = mp.mpf(1); cs = mp.mpf(0); half = mp.mpf(1)/2
        lk = [mp.log(x) for x in k]+[max(lw, mp.log(k[-1]))]           # log k_{I+1} = log max(|W|, k_I)
        for i in range(1, I+1):
            lv += 1
            a = mp.mpf(2)**-i
            cs += mp.log(12*mp.e*k[i-1]/a)/m
            m = m*mp.ceil(a*k[i]/(12*k[i-1]))
            s = mp.ceil(k[i]**(mp.mpf(1)/4))
            if i > 1 and not k[i] >= k[i-1]**2: bad += 1
            if not sum(k[1:i+1]) <= 2*k[i]: bad += 1
            if not (m >= k[i]**mp.mpf("0.9") and cs <= 5): bad += 1
            if not lk[i+1] <= k[i]**(mp.mpf(1)/8): bad += 1
            if i < I and not mp.log(18)+lk[i+1]-2*s <= -i*mp.log(2): bad += 1        # b rho e^3 <= e^-2
            if i == I and not mp.log(84)+lk[i+1]-2*s <= 0: bad += 1
            j = i+1
            if not mp.log(70*mp.e)+j*mp.log(4)+2*mp.log(s)+2*lk[j] <= m: bad += 1
            if not m*mp.mpf(2)**-j/s**2 >= 2*k[i]**mp.mpf("0.3"): bad += 1
            if not j*mp.log(2)+lk[j] <= 2*k[i]**(mp.mpf(1)/8): bad += 1
    ok &= report("inequalities between the scales k_i, s_i, m_i", bad == 0, "%d levels, log|W| from 1 to 1e400" % lv)
    return ok

# ---------------------------------------------------------------- claim 4: rare bad cells, cubes
def cube_check(bad, c0=45.0):
    M = bad.shape[0]; lb, n = ndimage.label(bad, ST); F = np.zeros(bad.shape, bool); ok = True
    for g in range(1, n+1):
        gam = lb == g; lab, k = ndimage.label(~gam, NN)
        if k: sz = np.bincount(lab.ravel()); sz[0] = 0; fill = lab != sz.argmax()
        else: fill = np.ones(bad.shape, bool)
        F |= fill
        if fill.sum() > c0*gam.sum()**1.5: ok = False
    rest = ~F
    if rest.any():
        lab, k = ndimage.label(~bad, NN)
        if len(np.unique(lab[rest])) != 1 or (rest & bad).any(): ok = False
    return ok

def fk_chain(rng, L, s, p):
    """bond configuration in a box: crossing clusters of overlapping boxes with local uniqueness meet"""
    B = [rng.random((L, L, L)) < p for _ in range(3)]
    def clusters(lo):
        n = 2*s+1; idx = np.arange(n**3).reshape(n, n, n); par = list(range(n**3))
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        sl = tuple(slice(l, l+n) for l in lo)
        for d in range(3):
            o = B[d][sl]; a = np.take(idx, range(n-1), d)[np.take(o, range(n-1), d)]; b = np.take(idx, range(1, n), d)[np.take(o, range(n-1), d)]
            for x, y in zip(a.tolist(), b.tolist()):
                rx, ry = find(x), find(y)
                if rx != ry: par[rx] = ry
        lab = np.array([find(a) for a in range(n**3)]).reshape(n, n, n)
        big = None
        for r in np.unique(lab):
            w = np.argwhere(lab == r); e = np.ptp(w, 0)
            if (e == n-1).all(): cross = True
            else: cross = False
            if cross and big is None: big = {tuple(x) for x in (w+np.array(lo)).tolist()}
            elif e.max() >= s: return None                      # threshold s here, s/100 in the paper
        return big
    pairs = 0
    for lo in itertools.product(range(L-2*s-1), repeat=3):
        a = clusters(lo)
        if a is None: continue
        for d in range(3):
            l2 = list(lo); l2[d] += 1; b = clusters(tuple(l2))
            if b is None: continue
            pairs += 1
            if not a & b: return pairs, False
    return pairs, True

def claim4():
    ok = True; bad = 0; cnt = 0
    for code in range(256):
        cnt += 1; bad += not cube_check(np.array([(code >> i) & 1 for i in range(8)], bool).reshape(2, 2, 2))
    rng = np.random.default_rng(3)
    for t in range(1500):
        M = int(rng.integers(3, 11)); b = rng.random((M, M, M)) < rng.choice([.02, .1, .2, .4, .7])
        if t % 3 == 0: b[int(rng.integers(0, M))] = True
        if t % 5 == 0: r = M//3; b[:r+1, :r+1, :r+1] = True; b[:r, :r, :r] = False
        cnt += 1; bad += not cube_check(b)
    ok &= report("fills: |fill| <= 45 |G|^(3/2), the rest is one good component", bad == 0, "%d cubes" % cnt)
    b = np.zeros((9, 9, 9), bool); b[4] = True
    ok &= report("negative control: constant 0.3 in place of 45 fails for a plane", not cube_check(b, 0.3))
    t = 1-mp.mpf(2)**(-mp.mpf(1)/3)
    ok &= report("isoperimetric constants 10.8 and 42.8 are below 45", t**-1.5 < 10.8 and (t*mp.mpf(4)**(-mp.mpf(2)/3))**-1.5 < 42.8)
    nb = [d for d in itertools.product((-1, 0, 1), repeat=3) if any(d)]
    fam = {frozenset([(0, 0, 0)])}; good = True; out = [1]
    for n in range(2, 5):
        fam = {f | {tuple(x+y for x, y in zip(c, d))} for f in fam for c in f for d in nb if tuple(x+y for x, y in zip(c, d)) not in f}
        out.append(len(fam)); good &= len(fam) <= 676**(n-1)
    ok &= report("number of *-connected sets with n cells through a cell <= 676^(n-1)", good, "n = 1..4: %s" % out)
    x = mp.mpf(1)/10
    ok &= report("series bound x(1+x)/(1-x)^3 <= 2x at x = 1/10 (increasing ratio)", x*(1+x)/(1-x)**3 <= 2*x)
    pairs = 0; good = True
    for t in range(3):
        a, g = fk_chain(np.random.default_rng(10+t), 9, 2, .72); pairs += a; good &= g
    ok &= report("crossing clusters of neighbouring boxes meet", good and pairs > 50, "%d pairs in random bond configurations" % pairs)
    return ok

# ---------------------------------------------------------------- claim 5: the auxiliary state and comparison
def slab(cols, n, eta=(5, 4), top=None):
    """exact law on columns `cols` of Z^2, slab heights -n..n-1, antiperiodic seam, columns outside fixed to tau.
    e^beta = 2, e^eta = 5/4.  top = h: levels outside -h..h-1 frozen to tau.  Integer weights."""
    tau = np.array([1 if z >= 0 else -1 for z in range(-n, n)]); N = len(cols)
    st = np.array(list(itertools.product((-1, 1), repeat=2*n)))
    if top is not None: st = st[(np.abs(st-tau)[:, [i for i in range(2*n) if not -top <= i-n < top]] == 0).all(1)]
    e1 = (st[:, :-1]*st[:, 1:]).sum(1) - st[:, -1]*st[:, 0]
    ix = np.array(list(itertools.product(range(len(st)), repeat=N)))
    e = np.zeros(len(ix), int); f = np.zeros(len(ix), int); S = [st[ix[:, i]] for i in range(N)]
    for i, (x, y) in enumerate(cols):
        e += e1[ix[:, i]]; f += S[i]@tau
        for d in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nb = (x+d[0], y+d[1])
            if nb in cols:
                j = cols.index(nb)
                if j > i: e += (S[i]*S[j]).sum(1)
            else: e += S[i]@tau
    e -= e.min(); fm = (f+2*n*N)//2; F = 2*n*N
    pw = [eta[0]**(2*a)*eta[1]**(2*(F-a)) for a in range(F+1)]        # e^{eta f} up to a constant: ratio (5/4)^2 per unit of fm
    w = np.array([(1 << int(a))*pw[int(b)] for a, b in zip(e, fm)], object)
    return S, w

def tmean(S, w, i, z, n):
    t = (S[i][:, n+z]-S[i][:, n-1-z])//2
    return Fr(int((w*t).sum()), int(w.sum()))

def claim5():
    ok = True; n = 2
    chain = [[(0, 0)], [(0, 0), (1, 0)], [(0, 0), (1, 0), (0, 1)]]
    laws = [slab(c, n) for c in chain]
    mono = True; stoch = True; pos = True
    for z in range(n):
        v = [tmean(S, w, 0, z, n) for S, w in laws]; pos &= v[-1] > 0; mono &= all(a >= b for a, b in zip(v, v[1:]))
    for zs in ((0,), (1,), (0, 1)):
        pr = [Fr(int(w[np.all([S[0][:, n+z] == S[0][:, n-1-z] for z in zs], 0)].sum()), int(w.sum())) for S, w in laws]
        stoch &= all(a <= b for a, b in zip(pr, pr[1:]))
    ok &= report("E t_u decreases and the agreement set grows with the domain, exact", mono and stoch and pos)
    S2, w2 = slab(chain[1], n, eta=(3, 2)); r = all(tmean(S2, w2, 0, z, n) >= tmean(*laws[1], 0, z, n) for z in range(n))
    ok &= report("E t_u increases with the odd field, exact", r)
    SD, wD = slab([(0, 0), (1, 0)], n, eta=(1, 1), top=1); eta = Fr(2232, 10000)
    r = tmean(SD, wD, 0, 0, n) >= tmean(*laws[2], 0, 0, n) - eta*4
    SE, wE = slab([(0, 0), (1, 0)], n, top=1); r &= tmean(SE, wE, 0, 0, n) >= tmean(*laws[2], 0, 0, n)
    ok &= report("Dobrushin box against the slab, exact", r)
    # reflection positivity through the bond line of two columns: the weight matrix is positive semidefinite
    k = 4**n; Mx = laws[1][1].reshape(k, k); Mf = np.array([[float(Fr(int(x), int(Mx.max()))) for x in row] for row in Mx])
    d = 1/np.sqrt(np.diag(Mf)); ev = np.linalg.eigvalsh(d[:, None]*Mf*d[None, :])
    ok &= report("reflection positivity, bond line", (Mf == Mf.T).all() and ev.min() > -1e-10, "least eigenvalue %.1e" % ev.min())
    # diagonal line through (0,0): columns (1,0) and (0,1) are conditionally independent with equal laws, exact
    w = laws[2][1].reshape(k, k, k); good = True
    for a in range(k):
        m = w[a]; good &= bool((m == m.T).all()) and all(m[i, j]*m[0, 0] == m[i, 0]*m[0, j] for i in range(k) for j in range(k))
    ok &= report("reflection positivity, diagonal line: product structure, exact", good)
    # negative control: a ferromagnetic seam field with the wrong sign breaks monotonicity of the comparison
    S3, w3 = slab(chain[1], n, eta=(2, 3)); ok &= report("negative control: reversed field lowers E t_u", tmean(S3, w3, 0, 0, n) < tmean(*laws[1], 0, 0, n))
    # monotone Dobrushin profile, base 3 x 3, heights -4..3, layer transfer with integers (e^beta = 2)
    B = 3; lay = np.array(list(itertools.product((-1, 1), repeat=B*B))); g = lay.reshape(-1, B, B)
    ein = (g[:, 1:]*g[:, :-1]).sum((1, 2))+(g[:, :, 1:]*g[:, :, :-1]).sum((1, 2)); side = np.zeros(len(lay), int)
    for a in (g[:, 0], g[:, -1], g[:, :, 0], g[:, :, -1]): side += a.sum(1)
    h = 4; up = {}; vec = np.array([1 << int(x) for x in (lay.sum(1)*-1+B*B)], object)     # below: minus layer
    def push(v):
        for i in range(B*B):
            v = v.reshape(2**i, 2, -1); v = np.stack([2*v[:, 0]*2+v[:, 1], v[:, 0]+4*v[:, 1]], 1).reshape(-1)
        return v
    own = [np.array([1 << int(x) for x in ein+(1 if z >= 0 else -1)*side+24], object) for z in range(-h, h)]
    L = [vec*own[0]]
    for z in range(1, 2*h): L.append(push(L[-1])*own[z])
    Rr = [None]*(2*h); Rr[-1] = np.array([1 << int(x) for x in lay.sum(1)+B*B], object)
    for z in range(2*h-2, -1, -1): Rr[z] = push(Rr[z+1]*own[z+1])
    prof = [Fr(int((L[z]*Rr[z]*lay[:, 4]).sum()), int((L[z]*Rr[z]).sum())) for z in range(2*h)]
    r = all(prof[z] == -prof[2*h-1-z] for z in range(h)) and all(prof[z+1] >= prof[z] for z in range(h, 2*h-1)) and prof[h] > 0
    ok &= report("Dobrushin profile odd and increasing above the midplane, exact", r, "centre values " + " ".join("%.4f" % float(x) for x in prof[h:]))
    return ok

TEXT = {1: ("Theorem 1, height C sqrt(log l)", "shift identities, selection step and arithmetic checked, the theorem rests on proof.md"),
        2: ("Theorem 2, logarithmic growth for any one-column observable", "constants, kernels and solvable cases checked, the theorem rests on proof.md"),
        3: ("Theorem 3, bounded increment of the filtered observable", "deterministic lemmas and scale inequalities checked, the probability estimate rests on proof.md"),
        4: ("Theorem 4, rare bad cells and cubes", "geometry and constants checked, the estimate rests on proof.md and on two cited theorems"),
        5: ("Theorem 5, auxiliary state and comparison", "small systems checked exactly, the infinite-volume limit rests on proof.md")}
if __name__ == "__main__":
    which = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5]; allok = True
    for c in which:
        r = [claim1, claim2, claim3, claim4, claim5][c-1](); allok &= r
        print("CLAIM %d: %s  %s (%s)" % (c, "PASS" if r else "FAIL", TEXT[c][0], TEXT[c][1]), flush=True)
    print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILS"); sys.exit(0 if allok else 1)
EOF
cd out; for i in 1 2 3 4 5; do ( /usr/bin/time -f "%es" timeout 110 python3 -I verify.py $i > ../dl/v$i.log 2>&1 ) & done; wait; tail -n 14 ../dl/v?.log

description:
Write the checker and run its five parts in parallel

timeout:
150000
````

### TOOL RESULT  2026-12-30T17:38:17

````
[1]   Done                    ( /usr/bin/time -f "%es" timeout 110 python3 -I verify.py $i > ../dl/v$i.log 2>&1 )
[2]   Exit 1                  ( /usr/bin/time -f "%es" timeout 110 python3 -I verify.py $i > ../dl/v$i.log 2>&1 )
[5]+  Done                    ( /usr/bin/time -f "%es" timeout 110 python3 -I verify.py $i > ../dl/v$i.log 2>&1 )
[3]-  Exit 124                ( /usr/bin/time -f "%es" timeout 110 python3 -I verify.py $i > ../dl/v$i.log 2>&1 )
[4]+  Done                    ( /usr/bin/time -f "%es" timeout 110 python3 -I verify.py $i > ../dl/v$i.log 2>&1 )
==> ../dl/v1.log <==
   [ok] local antiperiodic shift identities, all columns, n = 2..5: 7728 cases
   [ok] choices of H, R and the final inequality, exact: 300 parameter pairs
   [ok] spoiled intervals <= 2 x maximal disjoint family: 3000 random families
CLAIM 1: PASS  Theorem 1, height C sqrt(log l) (shift identities, selection step and arithmetic checked, the theorem rests on proof.md)
ALL CLAIMS PASS
0.38s

==> ../dl/v2.log <==
   [ok] constant A = 8/(1-4/pi^2) lies in [13.451, 13.453]
   [ok] diamond integral equals 1-4/pi^2
   [ok] Poisson kernel monotone both ways, exact rationals: 41 x 81 grid
   [ok] Gaussian field, nonlinear observables: 18 cases, largest ratio 4.000 (bound 13.452)
   [FAILED] negative control: diagonal step fails on the 6 x 6 torus: largest violation 0.0e+00
   [ok] axis step holds on the 6 x 6 torus
CLAIM 2: FAIL  Theorem 2, logarithmic growth for any one-column observable (constants, kernels and solvable cases checked, the theorem rests on proof.md)
SOME CLAIM FAILS
Command exited with non-zero status 1
0.33s

==> ../dl/v3.log <==
   [ok] boundary connectivity lemma: 6855 *-connected sets, all of the 2x2x3 box included
   [ok] negative control: a set that is not *-connected violates it
Command exited with non-zero status 124
110.00s

==> ../dl/v4.log <==
   [ok] fills: |fill| <= 45 |G|^(3/2), the rest is one good component: 1756 cubes
   [ok] negative control: constant 0.3 in place of 45 fails for a plane
   [ok] isoperimetric constants 10.8 and 42.8 are below 45
   [ok] number of *-connected sets with n cells through a cell <= 676^(n-1): n = 1..4: [1, 26, 711, 19980]
   [ok] series bound x(1+x)/(1-x)^3 <= 2x at x = 1/10 (increasing ratio)
   [ok] crossing clusters of neighbouring boxes meet: 571 pairs in random bond configurations
CLAIM 4: PASS  Theorem 4, rare bad cells and cubes (geometry and constants checked, the estimate rests on proof.md and on two cited theorems)
ALL CLAIMS PASS
0.71s

==> ../dl/v5.log <==
   [ok] E t_u decreases and the agreement set grows with the domain, exact
   [ok] E t_u increases with the odd field, exact
   [ok] Dobrushin box against the slab, exact
   [ok] reflection positivity, bond line: least eigenvalue 3.2e-01
   [ok] reflection positivity, diagonal line: product structure, exact
   [ok] negative control: reversed field lowers E t_u
   [ok] Dobrushin profile odd and increasing above the midplane, exact: centre values 0.9899 0.9995 0.9995 0.9995
CLAIM 5: PASS  Theorem 5, auxiliary state and comparison (small systems checked exactly, the infinite-volume limit rests on proof.md)
ALL CLAIMS PASS
0.25s
````

### TOOL CALL Bash  2026-12-30T17:38:22

````
command:
cd /WORK/PC-8200025; wc -l probe/ki_test.py; head -70 probe/ki_test.py; cat out/runs/profile_mc_*

description:
Look at how the torus counterexample was obtained
````

### TOOL RESULT  2026-12-30T17:38:22

````
43 probe/ki_test.py
# exact test: 2D torus L x L of columns, weight prod rho(S) prod exp(beta S.S'), F any function of ONE column
import sys,numpy as np
def test(L,vecs,logrho,beta,Fs):
    q=len(vecs); n=q**L
    idx=np.arange(n); d=np.array([(idx//q**i)%q for i in range(L)])
    G=beta*vecs@vecs.T
    e=sum(logrho[d[i]] for i in range(L))+sum(G[d[i],d[(i+1)%L]] for i in range(L))
    h=np.exp(0.5*(e-e.max()))
    K=np.exp(G-G.max()); B=np.array([[1.0]])
    for i in range(L): B=np.kron(K,B)
    T=h[:,None]*B*h[None,:]
    w,V=np.linalg.eigh(T); w=np.clip(w/w.max(),0,None); Z=(w**L).sum(); out=[]
    for F in Fs:
        O=[V.T@(F[d[i]][:,None]*V) for i in range(L//2+1)]
        m=((w**L)*np.diag(O[0])).sum()/Z
        C=np.zeros((L,L))
        for j in range(L):
            W=np.outer(w**j,w**(L-j))
            for i in range(L//2+1):
                c=(W*O[0]*O[i]).sum()/Z-m*m; C[j,i]=c; C[j,(-i)%L]=c
        H=np.fft.fft2(C).real; k=2*np.pi*np.arange(L)/L
        lam=(2-2*np.cos(k))[:,None]+(2-2*np.cos(k))[None,:]
        D0=2*(C[0,0]-C[1,0])
        if D0<1e-12: continue
        r=(lam*H/D0).max(); h2=L//2
        ax=(H[h2,0]*4-(2-2*np.cos(k[1:]))*H[1:,0]).min()/D0
        dg=min(H[(p+h2)%L,p]-H[h2,0] for p in range(L))/D0
        out.append((r,ax,dg,H[h2,0]/D0,np.abs(C-C.T).max()))
    return np.array(out)
rng=np.random.default_rng(int(sys.argv[1])); L=int(sys.argv[2]); mode=sys.argv[3]; reps=int(sys.argv[4])
best=[0,9,9,0,0]
for r in range(reps):
    if mode=='ising':
        N=int(sys.argv[5]); v=np.array([[1-2*((s>>z)&1) for z in range(N)] for s in range(2**N)],float)
        b=rng.choice([0.15,0.2217,0.26,0.35,0.5,0.8]); kap=rng.choice([0,0.02,0.2])
        a=np.where(np.arange(N)>=N/2,1.,-1.)
        lr=b*((v[:,1:]*v[:,:-1]).sum(1)-v[:,0]*v[:,-1])+kap*v@a
    else:
        q=int(sys.argv[5]); v=rng.normal(size=(q,rng.integers(1,q+1)))*rng.uniform(.3,2); b=1.0; lr=rng.normal(size=q)*rng.uniform(0,3)-0.5*rng.choice([0,4])*(v**2).sum(1)
    Fs=[rng.normal(size=len(v)) for _ in range(6)]+[(np.arange(len(v))==i)*1. for i in range(min(4,len(v)))]
    o=test(L,v,lr,b,Fs)
    if len(o): best=[max(best[0],o[:,0].max()),min(best[1],o[:,1].min()),min(best[2],o[:,2].min()),max(best[3],o[:,3].max()),max(best[4],o[:,4].max())]
print(sys.argv[2:], 'max lam*C/D0 %.4f (bound 13.5) | min axis slack %.4g | min diag slack %.4g | max C(pi,0)/D0 %.4f (bound 1.68) | sym err %.1e'%tuple(best))
l=8 beta=0.235 sweeps=400000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.100 0.278 0.422 0.516 0.581 0.625 0.674 0.760
  increment D0 by M:
  increment at distance 2 by M:
l=16 beta=0.235 sweeps=200000 m=0.6216 height(0.9m)=6 ratio/sqrt(log l)=3.603 profile: 0.073 0.216 0.338 0.434 0.506 0.551 0.580 0.601 0.611 0.618 0.623 0.629
  increment D0 by M: M=1:1.113 M=2:3.402 M=4:7.773
  increment at distance 4 by M: M=1:1.899 M=2:5.885 M=4:13.420
l=32 beta=0.235 sweeps=80000 m=0.6216 height(0.9m)=7 ratio/sqrt(log l)=3.760 profile: 0.060 0.186 0.300 0.395 0.468 0.522 0.558 0.584 0.600 0.609 0.614 0.617
  increment D0 by M: M=1:1.085 M=2:3.308 M=4:7.602 M=8:14.237
  increment at distance 8 by M: M=1:2.225 M=2:6.978 M=4:16.039 M=8:27.143
l=8 beta=0.250 sweeps=400000 m=0.7509 height(0.9m)=3 ratio/sqrt(log l)=2.080 profile: 0.159 0.422 0.597 0.686 0.730 0.749 0.769 0.817
  increment D0 by M:
  increment at distance 2 by M:
l=16 beta=0.250 sweeps=200000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=2.402 profile: 0.147 0.377 0.545 0.651 0.709 0.734 0.744 0.749 0.751 0.751 0.751 0.752
  increment D0 by M: M=1:0.788 M=2:2.378 M=4:5.231
  increment at distance 4 by M: M=1:1.306 M=2:4.003 M=4:8.754
l=32 beta=0.250 sweeps=80000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=2.149 profile: 0.115 0.335 0.508 0.624 0.692 0.726 0.740 0.748 0.749 0.750 0.750 0.751
  increment D0 by M: M=1:0.799 M=2:2.393 M=4:5.188 M=8:8.488
  increment at distance 8 by M: M=1:1.542 M=2:4.736 M=4:10.254 M=8:14.989
````

### TOOL CALL Bash  2026-12-30T17:38:26

````
command:
cd /WORK/PC-8200025; python3 -I - <<'EOF'
p='out/verify.py'; s=open(p).read()
s=s.replace("""    fills = []
    for g in range(1, nb+1):
        if size[g] < ss[-1]:
            f = ~outer_parts(lb == g)[c, c]
            if f.any(): fills.append((size[g], f))
""","""    fills = []
    for g, sl in enumerate(ndimage.find_objects(lb), 1):       # only components whose shadow meets the centre column
        if size[g] < ss[-1] and all(q.start <= c < q.stop for q in sl[:2]):
            f = np.zeros(H, bool); f[sl[2]] = ~outer_parts(lb[sl] == g)[c-sl[0].start, c-sl[1].start]
            if f.any(): fills.append((size[g], f))
""")
s=s.replace("ndimage.binary_dilation(Vp[i+1], np.ones((1, 1, 8*ks[i]+1), bool))","ndimage.maximum_filter1d(Vp[i+1].astype(np.uint8), 8*ks[i]+1, axis=2, mode='constant').astype(bool)")
s=s.replace("Vp[i] = Vp[i+1] | np.isin(lb, ids)","pick = np.zeros(nb+1, bool); pick[ids] = True; Vp[i] = Vp[i+1] | pick[lb]")
open(p,'w').write(s)
EOF
cd out; time timeout 100 python3 -I verify.py 3

description:
Speed up the filter test and rerun part 3

timeout:
110000
````

### TOOL RESULT  2026-12-30T17:38:29

````
[ok] boundary connectivity lemma: 6855 *-connected sets, all of the 2x2x3 box included
   [ok] negative control: a set that is not *-connected violates it
   [ok] filter lemma and decomposition of the relevant heights: 350 random cell configurations, 144 with relevant heights, largest increment 11.51
   [ok] negative controls: no slack in the filter, incoherent signs: 15 and 25 of 25 fail as they must
   [ok] inequalities between the scales k_i, s_i, m_i: 17 levels, log|W| from 1 to 1e400
CLAIM 3: PASS  Theorem 3, bounded increment of the filtered observable (deterministic lemmas and scale inequalities checked, the probability estimate rests on proof.md)
ALL CLAIMS PASS

real	0m2.270s
user	0m2.108s
sys	0m0.160s
````

### TOOL CALL Bash  2026-12-30T17:38:40

````
command:
cd /WORK/PC-8200025; (timeout 50 python3 -I probe/ki_test.py 1 6 rand 60 2; timeout 50 python3 -I probe/ki_test.py 2 4 rand 200 2) & cat > scan.py <<'EOF'
import importlib.util,numpy as np
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
r=[]
for b in np.linspace(-0.6,1.2,37):
    for h in (0,0.05,.2,.5,1,2):
        for L,ix in ((6,(2,5)),(4,(1,3))):
            C=v.ising_torus(L,b,h); D=2*(C[0,0]-C[1,0]); H=np.fft.fft2(C).real
            r.append(((H[ix]-H[L//2,0])/D,L,round(b,3),h))
r.sort(); print(r[:6])
EOF
timeout 60 python3 -I scan.py; wait

description:
Locate the torus counterexample parameters
````

### TOOL RESULT  2026-12-30T17:38:41

````
['6', 'rand', '60', '2'] max lam*C/D0 4.0011 (bound 13.5) | min axis slack 0 | min diag slack -0.000604 | max C(pi,0)/D0 0.5390 (bound 1.68) | sym err 3.6e-15
[(np.float64(-1.3490994076785795e-10), 4, np.float64(1.15), 2), (np.float64(-4.018763580714893e-11), 4, np.float64(1.1), 2), (np.float64(-9.025888057261568e-12), 4, np.float64(1.0), 2), (np.float64(-8.086480603878172e-12), 4, np.float64(1.15), 1), (np.float64(-4.415777900964844e-12), 4, np.float64(1.2), 0.5), (np.float64(-2.8434682129562264e-12), 4, np.float64(0.95), 1)]
['4', 'rand', '200', '2'] max lam*C/D0 4.0000 (bound 13.5) | min axis slack 0 | min diag slack -2.172e-06 | max C(pi,0)/D0 0.5434 (bound 1.68) | sym err 3.6e-15
[1]+  Done                    ( timeout 50 python3 -I probe/ki_test.py 1 6 rand 60 2; timeout 50 python3 -I probe/ki_test.py 2 4 rand 200 2 )
````

## ASSISTANT  2026-12-30T17:38:48

The probe's torus "counterexample" may be a rounding artefact, since it divides by increments as small as 1e-12. I'll settle it with exact rationals before repeating it anywhere.

### TOOL CALL Bash  2026-12-30T17:38:56

````
command:
cd /WORK/PC-8200025; cat > scan2.py <<'EOF'
# exact integer transfer matrix on L x L torus; e^{beta}=B (int ratio), e^{h}=g ; Fourier at pi/3 multiples uses cos in {1,1/2,-1/2,-1}
import itertools,sys
from fractions import Fraction as Fr
import numpy as np
def run(L,p,q,gp,gq):
    st=np.array(list(itertools.product((-1,1),repeat=L)))
    n=len(st); hh=(st*np.roll(st,1,1)).sum(1); a=(hh+L)//2; f=(st.sum(1)+L)//2
    row=np.array([p**(2*int(x))*q**(2*int(L-x))*gp**(2*int(y))*gq**(2*int(L-y)) for x,y in zip(a,f)],object)
    c=(st@st.T+L)//2
    K=np.array([[p**(2*int(x))*q**(2*int(L-x)) for x in r] for r in c],object)
    T=K*row[None,:]
    P=[np.array([[int(i==j) for j in range(n)] for i in range(n)],object)]
    for _ in range(L//2): P.append(P[-1].dot(T))
    def pw(j): return P[j] if j<=L//2 else P[L//2].dot(P[j-L//2])
    PL=pw(L); Z=int(np.trace(PL)); s=st[:,0].astype(object); m=Fr(int((np.diag(PL)*s).sum()),Z)
    C={}
    for j in range(L//2+1):
        W=P[j]*(P[L-j] if L-j<=L//2 else pw(L-j)).T
        for x in range(L): C[j,x]=Fr(int((W*np.outer(s,st[:,x].astype(object))).sum()),Z)-m*m
    for j in range(L//2+1,L):
        for x in range(L): C[j,x]=C[L-j,x]
    cosv={6:[Fr(1),Fr(1,2),Fr(-1,2),Fr(-1),Fr(-1,2),Fr(1,2)],4:[1,0,-1,0]}[L]
    H=lambda k,l:sum(C[x,y]*cosv[(k*x+l*y)%L] for x in range(L) for y in range(L))
    ks=[(2,5),(1,4)] if L==6 else [(1,3)]
    D=2*(C[0,0]-C[1,0]); return [float((H(*k)-H(L//2,0))/D) for k in ks]
for t in [(3,2,1,1),(3,2,11,10),(2,1,1,1),(2,1,101,100),(3,1,1,1),(3,1,101,100),(5,1,1,1),(5,1,1001,1000)]:
    print(4,t,run(4,*t),flush=True)
if len(sys.argv)>1:
    for t in [(3,2,1,1),(2,1,1,1),(2,1,11,10),(3,1,101,100)]: print(6,t,run(6,*t),flush=True)
EOF
timeout 100 python3 -I scan2.py 6

description:
Test the torus counterexample in exact arithmetic

timeout:
110000
````

### TOOL RESULT  2026-12-30T17:38:56

````
4 (3, 2, 1, 1) [0.0]
4 (3, 2, 11, 10) [0.0]
4 (2, 1, 1, 1) [0.0]
4 (2, 1, 101, 100) [0.0]
4 (3, 1, 1, 1) [0.0]
4 (3, 1, 101, 100) [0.0]
4 (5, 1, 1, 1) [0.0]
4 (5, 1, 1001, 1000) [0.0]
6 (3, 2, 1, 1) [0.0027919220015129075, 0.0027919220015129075]
6 (2, 1, 1, 1) [0.004188708112382417, 0.004188708112382417]
6 (2, 1, 11, 10) [0.0024882450681064775, 0.0024882450681064775]
6 (3, 1, 101, 100) [0.00021540430737561074, 0.00021540430737561074]
````

### TOOL CALL Bash  2026-12-30T17:39:09

````
command:
cd /WORK/PC-8200025; python3 -I - <<'EOF'
p='out/verify.py'; s=open(p).read()
i=s.index("    # negative control: the diagonal step is false"); j=s.index("    return ok\n\n# ---------------------------------------------------------------- claim 3")
s=s[:i]+'''    # negative control: a positive definite covariance without reflection positivity violates the inequality
    d1 = (k[:, None]-0.5)**2+k[None, :]**2; d2 = (k[:, None]+0.5)**2+k[None, :]**2
    Ch = np.exp(-200*d1)+np.exp(-200*d2); Ch = Ch+Ch.T; C = np.fft.ifft2(Ch).real; D0 = 2*(C[0, 0]-C[1, 0])
    r = (lam*Ch).max()/D0
    ok &= report("negative control: spectrum with a peak off the origin violates the bound", r > 2*Af, "ratio %.1f" % r)
    # two-dimensional Ising model with a field on the 6 x 6 torus: axis step and the final inequality
    top = 0; ax = 0
    for b in np.linspace(0.05, 0.6, 12):
        for h in (0, 0.2, 0.5, 1.0):
            C = ising_torus(6, b, h); Ch = np.fft.fft2(C).real; kk = 2*np.pi*np.arange(6)/6
            l6 = (2-2*np.cos(kk))[:, None]+(2-2*np.cos(kk))[None, :]; D0 = 2*(C[0, 0]-C[1, 0])
            top = max(top, (l6*Ch).max()/D0); ax = max(ax, ((2-2*np.cos(kk))[:, None]*Ch-4*Ch[3, 0]).max()/D0)
    ok &= report("Ising model on the 6 x 6 torus: axis step and final inequality", ax < 1e-9 and top < Af, "largest ratio %.3f" % top)
'''+s[j:]
open(p,'w').write(s)
EOF
rm scan.py; (cd out; python3 -I verify.py 2); echo "- probe claim 'torus diagonal step false' is ROUNDING ARTEFACT: exact fractions L=6 give positive slack. Do not claim." >> notes.md; cat out/runs/profile_mc_*|grep 'l=64' -A2; date -u

description:
Replace the control in part 2 and rerun it
````

### TOOL RESULT  2026-12-30T17:39:10

````
[ok] constant A = 8/(1-4/pi^2) lies in [13.451, 13.453]
   [ok] diamond integral equals 1-4/pi^2
   [ok] Poisson kernel monotone both ways, exact rationals: 41 x 81 grid
   [ok] Gaussian field, nonlinear observables: 18 cases, largest ratio 4.000 (bound 13.452)
   [ok] negative control: spectrum with a peak off the origin violates the bound: ratio 1247.8
   [ok] Ising model on the 6 x 6 torus: axis step and final inequality: largest ratio 3.868
CLAIM 2: PASS  Theorem 2, logarithmic growth for any one-column observable (constants, kernels and solvable cases checked, the theorem rests on proof.md)
ALL CLAIMS PASS
Wed Dec 30 17:39:10 UTC 2026
````

## ASSISTANT  2026-12-30T17:39:34

Everything passes. Now writing the full proof, going through the edge cases step by step.

### TOOL CALL Bash  2026-12-30T17:42:54

````
command:
cd /WORK/PC-8200025/out; cat > proof.md <<'EOF'
# The Dobrushin interface of the 3D Ising model is localized at height C (log l)^(1/2) for every beta > beta_c

## 0. Setting and results

Ising model on $\mathbb Z^3$ with weight $\exp(\beta\sum\sigma_u\sigma_v)$ over nearest-neighbour bonds, $\beta>\beta_c(3)$, spontaneous magnetization $m=m(\beta)>0$.
Sites are $u=(x,z)$, $x\in\mathbb Z^2$, $z\in\mathbb Z$. Put $\tau_z=1$ for $z\ge 0$ and $\tau_z=-1$ for $z<0$. The box is $D_l=[-l,l]^2\times[-l,l-1]$, with all spins outside fixed to $\tau_z$ (Dobrushin condition). Its expectation is $\langle\cdot\rangle_l$.

**Theorem 1.** Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$. There is $C=C(\beta,\varepsilon)$ such that for all $l\ge 2$, all $|x|_\infty\le l$ and all $C(\log l)^{1/2}\le z\le l-1$
$$\langle\sigma_{(x,z)}\rangle_l=-\langle\sigma_{(x,-1-z)}\rangle_l\ \ge\ (1-\varepsilon)\,m(\beta).$$

This answers the first question in Section 7 of Zenodo 25686904, which has $C\log l$ in place of $C(\log l)^{1/2}$ and asks: "Can the logarithmic height in Theorem 1.1 be replaced by a constant times √logℓ throughout the ordered phase?"

**The auxiliary slab state.** For $n\ge 2$ let $I_n=\{-n,\dots,n-1\}$. A column is $S_x=(\sigma_{(x,z)})_{z\in I_n}$. For $\eta\ge 0$ and finite $\Lambda\subset\mathbb Z^2$ let $\nu_\Lambda$ be the law of $(S_x)_{x\in\Lambda}$ with weight
$$\exp\Big[\beta\sum_{x\in\Lambda}\Big(\sum_{z=-n}^{n-2}\sigma_{x,z}\sigma_{x,z+1}-\sigma_{x,n-1}\sigma_{x,-n}\Big)+\beta\sum_{x\sim y}S_x\cdot S_y+\eta\sum_{x\in\Lambda}\tau\cdot S_x\Big],$$
where $x\sim y$ runs over bonds that meet $\Lambda$ and $S_y=\tau$ for $y\notin\Lambda$. The bond between levels $n-1$ and $-n$ has a minus sign (the antiperiodic seam).

**Theorem 5 (state and comparison).** As $\Lambda\uparrow\mathbb Z^2$, $\nu_\Lambda$ converges to a law $\nu=\nu_{n,\eta}$ which does not depend on the sequence, is a Gibbs state of the slab, and is invariant under all symmetries of $\mathbb Z^2$. It is reflection positive for the lines $x_i=c$ and $x_i=c+1/2$ ($c\in\mathbb Z$) and for the diagonal lines $x_1\pm x_2=c$. If $n=l+1$, then $\langle\sigma_{(x,z)}\rangle_l\ge E_\nu\sigma_{(0,z)}-\eta|D_l|$ for $0\le z\le l-1$, $|x|_\infty\le l$. Moreover $z\mapsto\langle\sigma_{(x,z)}\rangle_l$ is nondecreasing on $0\le z\le l-1$.

**Theorem 2 (any one-column observable).** Let $(S_x)_{x\in\mathbb Z^2}$ be a random field with values in a compact space, invariant under the symmetries of $\mathbb Z^2$ and reflection positive for all lines listed in Theorem 5. Let $F$ be a bounded measurable real function of one site variable, and $D_0=E(F(S_0)-F(S_{e_1}))^2$. Then for $x\ne 0$, with $A=8/(1-4/\pi^2)<13.453$,
$$E(F(S_0)-F(S_x))^2\le 2A D_0\Big(\frac{\pi}{32}+\frac{\pi}{4}\log(\pi\sqrt2\,|x|)\Big).$$

**Theorem 3 (an observable with bounded increments).** Let $\beta>\beta_c(3)$. There are an even integer $q$, a constant $C_*$ and, for every finite interval $W\subset\mathbb Z$, a function $F_W$ of one column with $|F_W|\le|W|$ (defined in Section 5) such that $E_\nu(F_W(S_0)-F_W(S_{e_1}))^2\le C_*$ whenever $\eta n\le1/8$ and $n$ is large enough compared with $q$, $\max W$, $-\min W$ and $|W|$ (condition (5.1)). $C_*$ does not depend on $W,n,\eta$. By Theorem 2, $E_\nu(F_W(S_0)-F_W(S_x))^2\le C_*'(1+\log|x|)$, uniformly in $W$.

$F_W$ measures how much of the window $W$ (in units of $q$ levels) lies in the plus phase minus the part in the minus phase.

**Theorem 4 (rare bad cells and typical cubes).** Stated in Sections 4 and 7.

**What is cited.** (R1) The coupling of Fortuin, Kasteleyn, Edwards and Sokal. The inequalities of Griffiths (GKS I and II), Fortuin, Kasteleyn and Ginibre (FKG), Strassen's theorem, and the inequality of Loomis and Whitney. (R2) For the random-cluster model with cluster weight 2 on $\mathbb Z^3$ and $p>p_c$: exponential weak mixing and local uniqueness in the form of Definition 1.1 (1) and (2b) of arXiv:2604.18558. Its Remark 1.3 derives them for $d\ge3$, cluster weight 2 and all $p>p_c$ from Pisztora (1996), Bodineau (2005) and Duminil-Copin, Goswami and Raoufi (2020).

With $\Lambda_s(v)=v+[-s,s]^3$ and $\partial\Lambda_s(v)$ the sites at sup-distance exactly $s$, (R2) says that for some $c>0$ and all large $s$:

- (mix) the wired and the free measure on $\Lambda_{2s}$, restricted to the edges in $\Lambda_s$, differ by at most $e^{-cs}$ in total variation,
- (uni) under every boundary condition on $\Lambda_{2s}$, with probability at least $1-e^{-cs}$ the following event $U_s$ holds: $\Lambda_s$ contains a cluster $\mathcal C_s$ touching all six faces, and every other cluster of the edges in $\Lambda_s$ has diameter less than $s/100$.

Here $p=1-e^{-2\beta}$, and $p>p_c$ is the same as $\beta>\beta_c$.

---

## 1. Proof of Theorem 5

**1.1 Even and odd parts.** Let $V_+=\Lambda\times\{0,\dots,n-1\}$ and $\bar u=(x,-1-z)$ for $u=(x,z)$. Put $s_u=(\sigma_u+\sigma_{\bar u})/2$ and $t_u=(\sigma_u-\sigma_{\bar u})/2$. Exactly one of $s_u,t_u$ is nonzero, and it is $\pm1$. This change of variables is used by Jiang and Lang (arXiv:2611.27805, Section 3). The weight becomes
$$\exp\Big[2\beta\sum_{u\sim v}(s_us_v+t_ut_v)+\beta\sum_{x}\big((s^2-t^2)_{(x,0)}-(s^2-t^2)_{(x,n-1)}\big)+\sum_{u\in V_+}K_ut_u\Big],$$
with $K_u=2\eta+2\beta\,\#\{y\notin\Lambda: y\sim x\}\ge0$, because a frozen column $\tau$ next to $x$ contributes $\beta(\sigma_u-\sigma_{\bar u})$. We allow general $K_u\in[0,\infty]$. No field acts on $s$. Let $A=\{u\in V_+:t_u=0\}$. Given $A$, $s$ is an Ising model on $A$ with coupling $2\beta$ and no field, $t$ is an Ising model on $A^c$ with coupling $2\beta$ and field $K$, and the two are independent. The law of $A$ is $P_K(A)\propto\prod_uw_u(A)\,Z^0_A\,Z^K_{A^c}$ with one-site factors $w_u$.

**1.2 Lattice condition.** $B\mapsto\log Z^K_B$ is supermodular. Indeed $Z^K_{B\cup v}/Z^K_B=\langle2\cosh(K_v+2\beta\sum_{w\sim v,w\in B}t_w)\rangle_B$. The hyperbolic cosine expands into products of the $t_w$ with nonnegative coefficients, so by GKS II its mean does not decrease when $B$ grows while the set of neighbours in the sum is kept. An additional neighbour $w$ replaces $\langle\cosh X\rangle$ by $\langle\cosh X\rangle\cosh2\beta+\langle t_w\sinh X\rangle\sinh2\beta\ge\langle\cosh X\rangle$, again by GKS. So the ratio is nondecreasing in $B$. Hence $P_K(B\cup C)P_K(B\cap C)\ge P_K(B)P_K(C)$, and $P_K$ satisfies FKG.

**1.3 Monotonicity in K.** $\partial_{K_v}\log Z^K_{A^c}=1_{v\in A^c}\langle t_v\rangle_{A^c}$ is nonincreasing in $A$ by GKS. So for $K'\ge K$ the law $P_{K'}$ is $P_K$ reweighted by a nonincreasing function, and by FKG it is stochastically smaller. For fixed $A$, $\langle t_u\rangle_{A^c,K}$ increases with $K$, and it decreases with $A$. Therefore $E t_u$ is nondecreasing in every $K_v$. These statements pass to limits $K_v\to\infty$, which force $t_v=1$, that is $\sigma_v=1$ and $\sigma_{\bar v}=-1$.

**1.4 The limit.** Let $\Lambda\subset\Lambda'$. Then $\nu_\Lambda$ is $\nu_{\Lambda'}$ with $K=\infty$ on the columns of $\Lambda'\setminus\Lambda$. By 1.3 the law of $A_\Lambda$ is stochastically increasing in $\Lambda$. Take $\Lambda_1\subset\Lambda_2\subset\dots$ exhausting $\mathbb Z^2$. By Strassen's theorem there is a coupling with $A_1\subset A_2\subset\cdots$. For finite sets $B,C,D\subset\mathbb Z^2\times\{0,\dots,n-1\}$ write $s_B=\prod_{B}s_u$ and $t_C=\prod_Ct_u$. Given $A_j$, the conditional mean of $s_Bt_C1_{D\subset A}$ is $g_jh_j1_{D\subset A_j}$. Here $g_j=\langle s_B\rangle_{A_j}$ (zero if $B\not\subset A_j$) is nondecreasing in $j$ by GKS. The factor $h_j=\langle t_C\rangle_{A_j^c,K_j}$ (zero if $C\cap A_j\ne\emptyset$, with $K=\infty$ outside $\Lambda_j$) is nonincreasing in $j$, because $A_j^c$ and $K_j$ decrease. The indicator is nondecreasing. All three are in $[0,1]$, so they converge along the coupling, and by bounded convergence the means converge. Every local function is a linear combination of such products, so $\nu_{\Lambda_j}$ converges locally. Two exhausting sequences can be interlaced after passing to subsequences, so the limit $\nu$ is unique. Applying a symmetry of $\mathbb Z^2$ to an exhausting sequence gives another one, so $\nu$ is invariant. Finite range of the interaction gives the Gibbs property.

**1.5 Reflection positivity.** Fix one of the lines and its reflection $\theta$. Choose the $\Lambda_j$ invariant under $\theta$. For a line $x_i=c+1/2$ the bonds crossing it join $x$ to $\theta x$, and $\exp(\beta S\cdot S')=\sum_k\beta^k(S\cdot S')^k/k!$ is a positive semidefinite kernel. All other factors split into a function of one side times its reflection. So $E_{\nu_\Lambda}[\overline{\theta f}\,f]\ge0$ for $f$ depending on one side. For a line $x_i=c$, and for a line $x_1\pm x_2=c$, no bond crosses the line, because a bond changes $x_1\pm x_2$ by $\pm1$. Given the columns on the line, the two sides are independent and have laws that are reflections of each other. So $E[\overline{\theta f}f]\ge0$ for $f$ depending on the closed side. The inequalities pass to $\nu$.

**1.6 Comparison.** Let $n=l+1$ and $\Lambda\supset[-l,l]^2$. Raise $K_u$ to infinity for all $u\in V_+$ outside $D_l$. These are the columns with $|x|_\infty>l$ and the level $z=l$, whose mirror is $-l-1=-n$. All spins outside $D_l$ are then $\tau$, and the seam is a bond between frozen spins. What is left is the Dobrushin box with the additional field $\eta\tau$. By 1.3 its mean of $t_u$ is at least $E_{\nu_\Lambda}t_u\ge E_\nu t_u$. The field is $\eta\sum_{v}\tau_v\sigma_v=2\eta\sum_{v\in D_l\cap V_+}t_v$, so the derivative of $\langle t_u\rangle$ in $\eta$ is $2\sum_v\mathrm{Cov}(t_u,t_v)\le2|D_l\cap V_+|=|D_l|$. Removing the field therefore costs at most $\eta|D_l|$. In the Dobrushin box the map $\sigma_u\to-\sigma_{\bar u}$ preserves the law, so $\langle t_u\rangle_l=\langle\sigma_u\rangle_l=-\langle\sigma_{\bar u}\rangle_l$. Under $\nu$ the mean of $s_u$ is zero, so $E_\nu t_u=E_\nu\sigma_u$. This proves the comparison.

**1.7 Monotone profile.** Let $D'=D_l-e_3$ with boundary values $+1$ for $z\ge-1$ and $-1$ for $z<-1$. The mean at height $z$ in $D'$ is $g(z+1)$, where $g(z)=\langle\sigma_{(x,z)}\rangle_l$. Compare the two laws on $D''=D_l\cap D'$, which has the heights $-l,\dots,l-2$. For $D_l$ the layer above $D''$ is random, the layer below is $-1$, and the sides are $\tau$. For $D'$ the layer above is $+1$, the layer below is random and the sides are at least $\tau$. By FKG the law of $D'$ on $D''$ dominates the law of $D_l$. So $g(z+1)\ge g(z)$ for $0\le z\le l-2$. $\square$

---

## 2. Proof of Theorem 2

Monotonicity of spectral densities along the axes and along a diagonal is due to Aizenman and Duminil-Copin (arXiv:1912.07973, Proposition 5.4) for the spin itself in the disordered phase. We need it for an arbitrary function of a vector-valued variable, without decay of correlations, and we close the bound with $D_0$.

**2.1 Reduction.** Subtract the mean of $F$. Let $C(x)=E[F(S_0)F(S_x)]$. Let $\varphi$ be the massive Gaussian field on $\mathbb Z^2$ with covariance $G_\mu=(\mu-\Delta)^{-1}$, $\mu>0$, independent of $S$. It is reflection positive for all the lines, by the argument of 1.5 for symmetric boxes with zero boundary values (across a bond line the kernel is $e^{\varphi\varphi'}$) and a limit. The tensor product of two positive semidefinite forms is positive semidefinite, so the pair $(S,\varphi)$ is reflection positive for functions in $L^2$. Put $\Phi_x=F(S_x)\varphi_x/G_\mu(0)^{1/2}$. It is centred with covariance $C_\mu(x)=C(x)G_\mu(x)/G_\mu(0)$, which decays exponentially. In two dimensions $G_\mu(x)/G_\mu(0)\to1$ as $\mu\to0$ for each $x$. So it suffices to prove the claim for $C_\mu$ with constants free of $\mu$. Let $\hat C(k)=\sum_xC_\mu(x)e^{ik\cdot x}$, a continuous function which is real and invariant under the symmetries of the square.

**2.2 A moment representation.** Let $\ell$ be a line of type $x_1=0$ and let $T$ be the shift by $e_1$. On functions $f$ of the half plane $x_1\ge0$ put $(f,g)=E[\overline{\theta f}g]$, a positive semidefinite form. $T$ maps the half plane into itself, and $(Tf,g)=(f,Tg)$ because $\theta T=T^{-1}\theta$ and the law is invariant. Also $(f,Tf)\ge0$, because $Tf$ is the reflection of $\theta f$ in the line $x_1=1/2$. By repeated Cauchy-Schwarz, $(f,T^jf)\le(f,f)^{1-2^{-r}}(f,T^{2^rj}f)^{2^{-r}}$, and the last factor tends to a number at most 1 when $r\to\infty$ since $|(f,T^if)|\le E|f|^2$. So $T$ is a positive contraction and $(f,T^jf)=\int_{[0,1]}r^j\,d\rho_f(r)$. For fixed $k_2$ take $f=N^{-1/2}\sum_{1\le y\le N}e^{ik_2y}\Phi_{(0,y)}$. As $N\to\infty$, $(f,T^jf)\to a_j=\sum_ye^{ik_2y}C_\mu(j,y)$ for each $j\ge0$. By weak compactness $a_j=\int r^jd\rho(r)$ with a finite measure $\rho$. Since $\sum_ja_j<\infty$ there is no mass at $r=1$ and $\int(1-r)^{-1}d\rho<\infty$. Hence
$$\hat C(k)=\sum_{j\in\mathbb Z}a_{|j|}e^{ik_1j}=\int\frac{1-r^2}{1-2r\cos k_1+r^2}\,d\rho(r).\qquad(2.1)$$

**2.3 Axes.** The integrand in (2.1) is nonincreasing in $|k_1|\in[0,\pi]$. The function $c\mapsto(1-c)/(1-2rc+r^2)$ has derivative $-(1-r)^2/(1-2rc+r^2)^2\le0$, so $(2-2\cos k_1)\hat C(k)$ is nondecreasing in $|k_1|$. The same holds for $k_2$. Therefore $(2-2\cos k_1)\hat C(k)\le4\hat C(\pi,k_2)\le4\hat C(\pi,0)$, and with $\lambda(k)=4-2\cos k_1-2\cos k_2$
$$\lambda(k)\hat C(k)\le8\,\hat C(\pi,0).\qquad(2.2)$$

**2.4 Diagonal.** Let $k=(p+\pi/2,p-\pi/2)$, a point of the line $k_1-k_2=\pi$. Then $k\cdot x=p(x_1+x_2)+\frac\pi2(x_1-x_2)$. If $x_1+x_2$ is odd, exchanging $x_1$ and $x_2$ keeps $C_\mu$ and changes the sign of $e^{i\pi(x_1-x_2)/2}=\pm i$, so these terms cancel. For $x=(j+w,j-w)$ the phase is $(-1)^we^{2ijp}$. Let $a'_j=\sum_w(-1)^wC_\mu(j+w,j-w)$. Repeat 2.2 with the line $x_1+x_2=0$, the shift by $(1,1)$, and the line $x_1+x_2=1$ in place of $x_1=1/2$: the composition of the two reflections $(x_1,x_2)\mapsto(-x_2,-x_1)$ and $(x_1,x_2)\mapsto(1-x_2,1-x_1)$ is this shift. So $a'_j=\int r^jd\rho'(r)$ and
$$\hat C(k)=\int\frac{1-r^2}{1-2r\cos2p+r^2}\,d\rho'(r),$$
which is smallest at $2p=\pi$, that is at $k=(\pi,0)$. Hence $\hat C\ge\hat C(\pi,0)$ on the segment from $(0,-\pi)$ to $(\pi,0)$, by symmetry on the boundary of the diamond $\Diamond=\{|k_1|+|k_2|\le\pi\}$, and by 2.3 (monotone in $|k_1|$) on all of $\Diamond$.

**2.5 Conclusion.** With $D_0^\mu=2(C_\mu(0)-C_\mu(e_1))$,
$$D_0^\mu=\int(2-2\cos k_1)\hat C\frac{dk}{(2\pi)^2}\ge\hat C(\pi,0)\int_\Diamond(2-2\cos k_1)\frac{dk}{(2\pi)^2}=\Big(1-\frac4{\pi^2}\Big)\hat C(\pi,0),$$
since $\Diamond$ has area $2\pi^2$ and $\int_\Diamond\cos k_1dk=\int_{-\pi}^{\pi}2(\pi-|k_1|)\cos k_1dk_1=8$. With (2.2), $\lambda\hat C\le AD_0^\mu$. So
$$2(C_\mu(0)-C_\mu(x))=2\int(1-\cos k\cdot x)\hat C\frac{dk}{(2\pi)^2}\le2AD_0^\mu\int\frac{1-\cos k\cdot x}{\lambda(k)}\frac{dk}{(2\pi)^2}.$$
Use $\lambda(k)\ge4|k|^2/\pi^2$. On $|k|\le1/|x|$ bound $1-\cos k\cdot x\le|k|^2|x|^2/2$, which contributes at most $\frac{\pi^2|x|^2}{8}\cdot\frac{\pi}{|x|^2}\cdot\frac1{4\pi^2}=\frac\pi{32}$. On $1/|x|\le|k|\le\pi\sqrt2$ bound it by 2, which contributes at most $\frac{\pi^2}{2}\cdot2\pi\log(\pi\sqrt2|x|)\cdot\frac1{4\pi^2}=\frac\pi4\log(\pi\sqrt2|x|)$. Let $\mu\to0$. $\square$

*Remark.* The proof uses the infinite-volume state. On the usual torus the reflection in a diagonal fixes only one closed line, which does not separate the torus, so the diagonal step has no proof there. This is why $\nu$ replaces the torus states of the earlier work.

---

## 3. Two lemmas on sets of cells

Cells are points of $\mathbb Z^3$. "Adjacent" means nearest neighbours. "$*$-adjacent" means different and at sup-distance 1. A box is a product of three intervals of $\mathbb Z$, possibly infinite.

**Lemma 3.1.** Let $G$ be a box, $\Gamma\subset G$ a $*$-connected set and $O$ a connected component of $G\setminus\Gamma$. Then the set $Y$ of cells of $O$ that are $*$-adjacent to $\Gamma$ is connected.

This type of statement is due to Kesten and to Deuschel and Pisztora, and Timár (arXiv:0711.1713) gave graph-theoretic proofs. We include a proof.

*Proof.* Let $H$ be the graph on $G$ with all nearest-neighbour edges and all $*$-edges with at least one end in $\Gamma$. Every $*$-edge lies in a unit cube (a $2\times2\times2$ block, or the smaller block that a thin box allows). In that block its ends are joined by a nearest-neighbour path, which together with the edge forms a cycle of $H$ in the block. The nearest-neighbour cycles of a box are sums modulo 2 of unit squares. So every cycle of $H$ is a sum modulo 2 of cycles of $H$ that each lie in one block. Suppose $Y=Y_1\cup Y_2$ with both parts nonempty and no nearest-neighbour edge between them. Let $\Pi_i$ be the set of edges of $H$ between $\Gamma$ and $Y_i$. Take one edge from each of $\Pi_1,\Pi_2$ and join their ends by a path in $O$ and by a $*$-path in $\Gamma$. This cycle meets $\Pi_1$ exactly once. So some cycle $\gamma$ of $H$ inside one block $K$ meets $\Pi_1$ an odd number of times. Then $K$ meets $\Gamma$, so every cell of $O\cap K$ is in $Y$. The cycle $\gamma$ enters and leaves $Y_1$ an even number of times. An edge of $H$ from $Y_1$ to a cell outside $Y_1\cup\Gamma$ is a nearest-neighbour edge, so its other end is in $O\cap K\subset Y$, hence in $Y_2$, which is excluded. So all entries and exits use $\Pi_1$, and their number is even, a contradiction. $\square$

For a finite $*$-connected $\Gamma\subset\mathbb Z^3$ let $O_\infty(\Gamma)$ be the infinite component of the complement and $\hat\Gamma=\mathbb Z^3\setminus O_\infty(\Gamma)$ the *fill*. The extents of $\hat\Gamma$ in the coordinate directions are those of $\Gamma$, so a line parallel to an axis meets $\hat\Gamma$ in at most $|\Gamma|$ cells.

**Lemma 3.2.** Let $\Gamma_1,\Gamma_2$ be finite, $*$-connected, disjoint and not $*$-adjacent to each other. If $a\in\hat\Gamma_1$ and $b\in\hat\Gamma_2$ are equal or adjacent, then $\hat\Gamma_1\subset\hat\Gamma_2$ or $\hat\Gamma_2\subset\hat\Gamma_1$.

*Proof.* Two $*$-adjacent cells of $\Gamma_1$ lie in a block, which contains no cell of $\Gamma_2$. So they are joined by a nearest-neighbour path outside $\Gamma_2$, and $\Gamma_1$ lies in one component of $\mathbb Z^3\setminus\Gamma_2$. If this is a finite component, then $\Gamma_1\subset\hat\Gamma_2$, so $O_\infty(\Gamma_2)$ is infinite, connected and avoids $\Gamma_1$. Hence $O_\infty(\Gamma_2)\subset O_\infty(\Gamma_1)$ and $\hat\Gamma_1\subset\hat\Gamma_2$. The same holds with the roles exchanged. In the remaining case $\Gamma_1\subset O_\infty(\Gamma_2)$ and $\Gamma_2\subset O_\infty(\Gamma_1)$. A finite component $h$ of $\mathbb Z^3\setminus\Gamma_2$ contains no cell of $\Gamma_1$, is connected and is adjacent to $\Gamma_2\subset O_\infty(\Gamma_1)$, so $h\subset O_\infty(\Gamma_1)$. Hence $\hat\Gamma_2\cap\hat\Gamma_1=\emptyset$. If $a\in\hat\Gamma_1$ is adjacent to $b\in O_\infty(\Gamma_1)$, then $a\in\Gamma_1$. In the same way $b\in\Gamma_2$. This contradicts that they are not $*$-adjacent. $\square$

**Lemma 3.3.** The number of $*$-connected sets with $n$ cells that contain a given cell is at most $b^n$, $b=676$.

*Proof.* A spanning tree is covered by a walk with $2(n-1)$ steps from the given cell, with at most 26 choices per step. $\square$

**Lemma 3.4 (fills in a cube).** Let $Q$ be a cube of $M^3$ cells and $\mathfrak B\subset Q$. For each $*$-component $\Gamma$ of $\mathfrak B$ in $Q$ let $\hat\Gamma_Q=Q\setminus O$, where $O$ is a largest component of $Q\setminus\Gamma$ (chosen by a fixed rule, and empty if $\Gamma=Q$). Then $|\hat\Gamma_Q|\le45|\Gamma|^{3/2}$, and all cells of $Q\setminus\bigcup_\Gamma\hat\Gamma_Q$ lie in one connected component of $Q\setminus\mathfrak B$.

*Proof.* Let $B\subset Q$ with $|B|=v\le M^3/2$. By Loomis and Whitney some coordinate projection of $B$ has at least $v^{2/3}$ points, so at least $v^{2/3}$ parallel lines meet $B$. At most $v/M\le2^{-1/3}v^{2/3}$ of these are contained in $B$. The other lines, at least $c_0v^{2/3}$ with $c_0=1-2^{-1/3}>0.206$, contain an adjacent pair with one cell in $B$ and one outside.
If $|O|\ge M^3/2$, take $B=\hat\Gamma_Q$. In each pair the cell outside $B$ is in $O$, so the cell in $B$ is in $\Gamma$. So $|\Gamma|\ge c_0|\hat\Gamma_Q|^{2/3}$ and $|\hat\Gamma_Q|\le c_0^{-3/2}|\Gamma|^{3/2}<10.8|\Gamma|^{3/2}$.
If $|O|<M^3/2$ and $|\Gamma|\ge M^3/4$, then $|\hat\Gamma_Q|\le M^3\le4|\Gamma|$. If $|O|<M^3/2$ and $|\Gamma|<M^3/4$, the components of $Q\setminus\Gamma$ have total size above $3M^3/4$, and a union $B$ of some of them satisfies $M^3/4\le|B|\le M^3/2$ (take one of size at least $M^3/4$, or add smaller ones until this size is reached). In each pair the cell outside $B$ is in $\Gamma$. So $|\Gamma|\ge c_04^{-2/3}M^2$ and $|\hat\Gamma_Q|\le M^3\le42.8|\Gamma|^{3/2}$.
For the last claim let $y,y'\in Q\setminus\bigcup\hat\Gamma_Q$ and take a nearest-neighbour path in $Q$ from $y$ to $y'$. Treat the components $\Gamma$ one after another. If the path meets $\Gamma$, the cells before the first visit and after the last visit are in the component $O$ of $\Gamma$ and adjacent to $\Gamma$. By Lemma 3.1 they are joined inside the cells of $O$ that are $*$-adjacent to $\Gamma$. These cells are not in $\mathfrak B$. Replace the middle part by this path. The new path avoids $\Gamma$ and meets no component that was avoided before. At the end the path avoids $\mathfrak B$. $\square$

---

## 4. Good cells (Theorem 4, first part)

Fix $0<\delta\le m/8$. Let $q$ be a large even integer and $s=\lfloor\sqrt q\rfloor$. The cell with index $c=(X,Z)\in\mathbb Z^2\times\mathbb Z$ is the cube $qc+[0,q)^3$ of sites. Its *segments* are the $q^2$ sets $\{x\}\times[qZ,qZ+q)$. Let $c^+$ be the set of sites at sup-distance at most 1 from the cell.

Let $\mathcal D$ be a finite box of sites and $P_{\mathcal D}$ the Ising measure on $\mathcal D$ with free boundary condition and no field, coupled to the random-cluster measure with $p=1-e^{-2\beta}$. A cell is *interior* if $\Lambda_{2s}(v)\subset\mathcal D$ for all $v\in c^+$. Let $D_v$ be the event that $v$ is joined to $\partial\Lambda_s(v)$ by open edges in $\Lambda_s(v)$. An interior cell is *good* if

- (g1) $U_s(v)$ holds for every $v\in c^+$,
- (g2) in every segment the number of sites $v$ for which $D_v$ occurs is between $(m-\delta)q$ and $(m+\delta)q$,
- (g3) in every segment the sum of $\sigma_v$ over the sites for which $D_v$ does not occur is at most $\delta q$ in modulus.

**Lemma 4.1.** (a) To a good cell belongs a sign $s_c$ such that the mean of $\sigma$ over each segment differs from $s_cm$ by at most $2\delta$. (b) Adjacent good cells have the same sign.

*Proof.* Let $v,v'\in c^+$ be neighbours, $v'=v+e_i$. The crossing cluster $\mathcal C_s(v)$ contains a path between the two faces of $\Lambda_s(v)$ orthogonal to $e_i$. The part after its last visit to the first of these faces lies in $\Lambda_s(v')$ and has extent at least $2s-1\ge s/100$. By $U_s(v')$ it belongs to $\mathcal C_s(v')$. So all $\mathcal C_s(v)$, $v\in c^+$, belong to one open cluster $\mathcal C$ of the whole configuration. Let $s_c$ be its spin. If $D_v$ occurs, the cluster of $v$ in $\Lambda_s(v)$ has diameter at least $s$, so $v\in\mathcal C_s(v)$ and $\sigma_v=s_c$. With (g2) and (g3) this gives (a). If $c,c'$ are adjacent there are adjacent sites $v\in c$, $v'\in c'$, and $v'\in c^+$. So the same cluster serves both cells. $\square$

If $D_v$ does not occur, the open cluster of $v$ stays inside $\Lambda_{s-1}(v)$, so it has at most $2s$ sites on a segment.

**Theorem 4 (first part).** For every $\delta$ there is $\rho(q)\to0$ as $q\to\infty$ such that for every box $\mathcal D$ and every finite set $\mathcal Q$ of interior cells, $P_{\mathcal D}(\text{all cells in }\mathcal Q\text{ are bad})\le\rho(q)^{|\mathcal Q|}$.

*Proof.* *One cell, edges.* All conditions (g1) and (g2) concern edges at distance at most $2s+1<q/2$ from the cell. Condition on all edges outside this neighbourhood. By (uni) and the domain Markov property, (g1) fails with probability at most $(q+2)^3e^{-cs}$. For (g2) let $v$ be given and condition on all edges outside $\Lambda_{2s}(v)$. The event $D_v$ is increasing and depends on the edges in $\Lambda_s(v)$. By monotonicity in the boundary condition and (mix) its conditional probability is at least
$$\varphi^0_{\Lambda_{2s}}(D_v)\ge\varphi^1_{\Lambda_{2s}}(D_v)-e^{-cs}\ge\varphi^1_{\Lambda_{2s}}(v\leftrightarrow\partial\Lambda_{2s})-e^{-cs}\ge m-e^{-cs},$$
because $\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda)$ is the mean spin at $v$ with plus boundary condition, which is at least $m$. It is at most $\varphi^1_{\Lambda_s}(v\leftrightarrow\partial\Lambda_s)$, the mean spin at the centre of $\Lambda_s$ with plus boundary condition, which tends to $m$ as $s\to\infty$. So for large $q$ it is in $[m-\delta/2,m+\delta/2]$. Split a segment into $5s$ classes of sites with spacing $5s$. Within a class, expose the events one after another. Each earlier event is determined by edges outside the next $\Lambda_{2s}(v)$. So the number of occurrences in a class of size $k$ is stochastically between two binomial variables with parameters $m-\delta/2$ and $m+\delta/2$. By Hoeffding's inequality it leaves $[(m-\delta)k,(m+\delta)k]$ with probability at most $2e^{-\delta^2k/2}$, and $k\ge\lfloor q/5s\rfloor\ge\lfloor\sqrt q/5\rfloor$. Sum over the classes and the $q^2$ segments. So (g1) and (g2) fail with conditional probability at most $\rho_1(q)\to0$.

*One cell, spins.* Given all edges, the signs of different clusters are independent and fair. In (g3) each cluster contributes at most $2s$ sites to a segment, and the squares of these numbers add up to at most $2sq$. By Hoeffding's inequality (g3) fails for some segment with probability at most $h(q)=2q^2e^{-\delta^2q/(4s)}\to0$.

*Many cells.* Among the residue classes of the indices modulo 2 one contains at least $|\mathcal Q|/8$ cells of $\mathcal Q$. Different cells of a class have a gap of at least $q$ between them, so their neighbourhoods of width $2s+1<q/2$ are disjoint. The clusters that enter (g3) for different cells of the class are different. So, given all edges, the failures of (g3) in different cells are independent. Hence the probability that all cells of the class are bad is at most $E\prod_c(1_{\text{(g1) or (g2) fails for }c}+h)$. Condition on the edges outside the neighbourhood of one cell after another. This gives at most $(\rho_1+h)^{|\mathcal Q|/8}$. Put $\rho(q)=(\rho_1(q)+h(q))^{1/8}$. $\square$

---

## 5. The filtered observable

**Scales.** Put $\kappa=2^{60}$, $k_0=1$, $k_1=\kappa$. Given the length $|W|$, as long as $k_i^{1/8}<\log|W|$ let $k_{i+1}=\min(\lfloor\exp(k_i^{1/8})\rfloor,\lceil(\log|W|)^{16}\rceil)$. Let $k_I$ be the last one. Put
$$a_i=2^{-i},\quad s_i=\lceil k_i^{1/4}\rceil,\quad r_i=\lceil a_ik_i/(12k_{i-1})\rceil,\quad m_i=r_1\cdots r_i,\quad k_{I+1}=\max(|W|,k_I).$$
The procedure stops, because $k_{i+1}\ge k_i^2$ (shown next) and the value $\lceil(\log|W|)^{16}\rceil$ satisfies the stopping rule. We use the following inequalities for $1\le i\le I$.

- (s1) $k_i\ge k_{i-1}^2$ for $i\ge2$, so $k_i\ge\kappa^{2^{i-1}}$, $k_{i-1}\le k_i/2$, and $k_1+\dots+k_i\le2k_i$.
- (s2) $\log k_{i+1}\le k_i^{1/8}$, also for $i=I$.
- (s3) $m_i\ge k_i^{0.9}$, and $\sum_{l\le i}\log(12e\,k_{l-1}/a_l)/m_{l-1}\le5$ with $m_0=1$.
- (s4) $\log(70e)+(i+1)\log4+2\log s_i+2\log k_{i+1}\le m_i$, and $2^{-(i+1)}m_i/s_i^2\ge2k_i^{0.3}$, and $(i+1)\log2+\log k_{i+1}\le2k_i^{1/8}$.
- (s5) $18k_{i+1}e^{-2s_i}\le2^{-i}$ for $i<I$, and $84k_{I+1}e^{-2s_I}\le1$.

*Proof.* (s1): $u=x^{1/8}\ge2^{7.5}>181$ satisfies $e^u\ge u^{16}+1$, so $\lfloor\exp(x^{1/8})\rfloor\ge x^2$. The other term is at least $k_i^2$ because $\log|W|>k_i^{1/8}$. (s2) holds by construction, by the stopping rule, and by $\log x\le x^{1/8}$ for $x\ge\kappa$. (s3): $m_i\ge k_i\prod_{l\le i}2^{-l}/12$, and $\sum_{l\le i}(l+\log_212)\le i(i+1)/2+3.59i\le0.1\cdot60\cdot2^{i-1}\le0.1\log_2k_i$ (for $i=1,2,3$ the two sides are $4.59\le6$, $10.18\le12$, $16.77\le24$, and from then on the right side doubles while the left side grows by a factor below 2). The sum has first term $\log(24e)<4.18$, and the others are at most $\log(12e2^lk_{l-1})/k_{l-1}^{0.9}<10^{-10}2^{-l}$. (s4) and (s5) follow from (s1) to (s3), since $k_i^{1/8}$, $i$ and $\log s_i$ are small compared with $k_i^{1/4}$ and $k_i^{0.9}$, from $s_i\le2k_i^{1/4}$, and from $k_i^{0.1}\ge2^{6\cdot2^{i-1}}\ge2^{i+4}$, which gives $2^{-(i+1)}k_i^{0.9}/(4k_i^{1/2})\ge2k_i^{0.3}$. The program evaluates all of them at many sizes. $\square$

**Definition.** Let $\mathrm{clip}(x)=\max(-1,\min(1,x))$. For a column $S$ and $Z\in\mathbb Z$ let
$$v^0_Z(S)=\mathrm{clip}\Big(\frac2{mq}\sum_{z=qZ}^{qZ+q-1}\sigma_z\Big),\quad v^i_Z(S)=\mathrm{clip}\Big(\frac{1+a_i}{k_i}\sum_{j=0}^{k_i-1}v^{i-1}_{Z+j}(S)\Big),\quad F_W(S)=\sum_{Z\in W}v^I_Z(S).$$
Let $W^+$ be the set of integers at distance at most $10k_I$ from $W$. The condition in Theorem 3 is
$$q\,(\max_{Z\in W^+}|Z|+2k_I+10)\le n/2.\qquad(5.1)$$

If a cell is good with sign $s_c$, then by Lemma 4.1 and $2\delta\le m/4$ the mean over each segment times $s_c$ is at least $m/2$, so $v^0_Z(S_x)=s_c$ for every column $x$ through the cell.

**Tiles.** A tile is a pair $\{x,x+e_1\}$ with $x_1$ even. As $q$ is even, both columns pass through the same cells. Fix a tile over the cell column $X$ and write $v^i,w^i$ for the values in its two columns. Let $U_i$ be the set of $Z$ for which it is *not* true that $v^i_Z=w^i_Z\in\{-1,1\}$, and $\Delta^i_Z=|v^i_Z-w^i_Z|$. Then $\Delta^i_Z\le1_{U_i}(Z)\frac{1+a_i}{k_i}\sum_{j<k_i}\Delta^{i-1}_{Z+j}$, because clip is 1-Lipschitz. Iterate, and note that each $Z_0$ lies in $[Z,Z+k_i)$ for $k_i$ values of $Z$ and that $\prod(1+a_i)\le e$. This gives
$$|F_W(S_x)-F_W(S_{x+e_1})|\le\sum_{Z\in W}\Delta^I_Z\le2e\,|R|,\qquad(5.2)$$
where $R$ is the set of $Z_0$ with $\Delta^0_{Z_0}\ne0$ for which there are $Z_i\in U_i$, $1\le i\le I$, with $Z_I\in W$ and $0\le Z_0-Z_i\le k_1+\dots+k_i\le2k_i$. For $Z_0\in R$ the cell $(X,Z_0)$ is bad.

**Components.** Work in a box $\mathcal D$. Let $\mathfrak B$ be the set of bad interior cells and consider its $*$-components. Let $V_i$ be the union of the components with at least $s_i$ cells. For a set $V$ of cells let $V(X)=\{Z:(X,Z)\in V\}$. Let $E^{(i)}_0(X)$ be the set of $Z$ such that $(X,Z)\in\hat\Gamma$ for some component $\Gamma$ with fewer than $s_i$ cells, and for $1\le l\le i$
$$E^{(i)}_l(X)=\{Z:|E^{(i)}_{l-1}(X)\cap[Z,Z+k_l)|\ge a_lk_l/4\}.$$
Call the cell column $X$ *inner* if all cells $(X',Z)$ with $|X'-X|_\infty\le s_I+2$ and $Z$ at distance at most $s_I+2$ from $W^+$ are interior.

**Lemma 5.1.** Let $X$ be inner, $[Z,Z+2k_i]\subset W^+$ and $Z\in U_i$. Then $V_i(X)\cap[Z,Z+2k_i]\ne\emptyset$ or $Z\in E^{(i)}_i(X)$.

*Proof.* Suppose $V_i(X)$ does not meet $J=[Z,Z+2k_i]$. We show first that all $Z'\in J\setminus E_0^{(i)}(X)$ belong to good cells with one common sign. Such a cell is not in $V_i$ and not in a smaller component, so it is good. Two consecutive ones have the same sign by Lemma 4.1. Now let $Z_1<Z_2$ be in $J\setminus E_0^{(i)}$ with all heights between them in $E_0^{(i)}$ and at least one such height. By Lemma 3.2 the fills that cover this gap are contained in one fill $\hat\Gamma$, with $|\Gamma|<s_i$. The cells at $Z_1$ and $Z_2$ are outside $\hat\Gamma$ and adjacent to cells of $\hat\Gamma$, which are then in $\Gamma$. So both are in $O_\infty(\Gamma)$ and $*$-adjacent to $\Gamma$. By Lemma 3.1 they are joined by a nearest-neighbour path of cells of $O_\infty(\Gamma)$ that are $*$-adjacent to $\Gamma$. These cells are interior because $X$ is inner, and not bad because $\Gamma$ is a whole $*$-component. So the signs agree. Call the common sign $\varsigma$ (if there is no such $Z'$ take $\varsigma=1$).
Hence $v^0=w^0=\varsigma$ on $J\setminus E^{(i)}_0$. By induction on $l\le i$, $v^l_{Z'}=w^l_{Z'}=\varsigma$ for all $Z'\ge Z$ with $Z'\notin E^{(i)}_l$ and $Z'+k_1+\dots+k_l\le Z+2k_i$: fewer than $a_lk_l/4$ of the values averaged differ from $\varsigma$, so $\varsigma$ times the average is at least $1-a_l/2$, and $(1+a_l)(1-a_l/2)=1+a_l(1-a_l)/2\ge1$. For $l=i$ and $Z'=Z$ this says that $Z\notin E_i^{(i)}$ implies $Z\notin U_i$. $\square$

**Selected components.** Let $V'_I$ be the union of the components with at least $s_I$ cells that contain a cell with height in $W^+$. For $i=I-1,\dots,1$ let $V'_i$ be the union of $V'_{i+1}$ and all components $\Gamma$ with $s_i\le|\Gamma|<s_{i+1}$ that contain a cell $(X,Z)$ such that $V'_{i+1}(X)$ has a point at distance at most $4k_{i+1}$ from $Z$. For $2\le j\le I$ let $G_j(X)$ be the event that there are $v\in V'_j(X)$ and $u\in E^{(j-1)}_{j-1}(X)$ with $|u-v|\le3k_j$. Let $G_{I+1}(X)$ be the event that $E^{(I)}_I(X)$ has a point at distance at most $2k_I$ from $W$.

**Lemma 5.2.** For every tile over an inner column $X$
$$|R|\le(4k_1+2)|V'_1(X)|+\sum_{j=2}^{I}1_{G_j(X)}(4k_j+1)|V'_j(X)|+1_{G_{I+1}(X)}(|W|+2k_I).$$

*Proof.* Let $Z_0\in R$. All heights used below are within $4k_I$ of $W$. For $1\le i\le I$ let $(\alpha_i)$ be the statement that $V_i(X)$ has a point at distance at most $2k_i$ from $Z_0$. By Lemma 5.1, applied to $Z_i\in[Z_0-2k_i,Z_0]$, if $(\alpha_i)$ fails then $(\beta_i)$ holds: $E_i^{(i)}(X)$ has a point in $[Z_0-2k_i,Z_0]$.
*Claim.* If $(\alpha_i)$ holds for all $i\ge j$, then for all $i\ge j$ every point of $V_i(X)$ at distance at most $2k_i$ from $Z_0$ is in $V'_i(X)$. For $i=I$ this is the definition. Let $i<I$, and let $v'$ be such a point, in the component $\Gamma$. If $|\Gamma|\ge s_I$ then $\Gamma\subset V'_I$. Otherwise $s_{i'}\le|\Gamma|<s_{i'+1}$ with $i\le i'<I$. By $(\alpha_{i'+1})$ and the claim for $i'+1$ there is a point of $V'_{i'+1}(X)$ within $2k_{i'+1}$ of $Z_0$, so within $4k_{i'+1}$ of $v'$. Hence $\Gamma\subset V'_{i'}\subset V'_i$.
*Case 1:* $(\alpha_i)$ holds for all $i$. By the claim $V'_1(X)$ has a point within $2k_1$ of $Z_0$. There are at most $(4k_1+1)|V_1'(X)|$ such $Z_0$.
*Case 2:* let $j-1$ be the largest index for which $(\alpha_{j-1})$ fails, $2\le j\le I+1$. If $j=I+1$, then $(\beta_I)$ gives $G_{I+1}(X)$, since $Z_I\in W$ and $Z_I\in E_I^{(I)}(X)$, and $Z_0$ is in $W$ or at most $2k_I$ above it. If $j\le I$, the claim gives $v\in V'_j(X)$ with $|v-Z_0|\le2k_j$, and $(\beta_{j-1})$ gives $u\in E_{j-1}^{(j-1)}(X)$ with $|u-Z_0|\le2k_{j-1}\le k_j$. So $G_j(X)$ holds, and at most $(4k_j+1)|V'_j(X)|$ values $Z_0$ are of this type. $\square$

---

## 6. Proof of Theorem 3

**6.1 Chessboard estimate.** Let $\mathcal E_x$ be the event $|F_W(S_x)-F_W(S_{x+e_1})|\ge t$. It is symmetric in the two columns. The lines between tiles are bond lines, and reflections in them map tiles to tiles. By reflection positivity and Cauchy-Schwarz $\nu(\mathcal E_{\mathcal T})\le\nu(\mathcal E_{\mathcal T}\cap\theta\mathcal E_{\mathcal T})^{1/2}$ for the event that $\mathcal E$ holds on all tiles of a block $\mathcal T$ next to the line. Doubling $r$ times in each direction,
$$\nu(\mathcal E_0)\le\nu(\mathcal E_x\text{ for all tiles in a block of }2^r\times2^r\text{ tiles})^{1/N},\quad N=4^r.\qquad(6.1)$$

**6.2 Cutting.** The block has $2N$ columns. Let $\mathcal D$ be the box of its columns times $I_n$. Condition on the columns outside. Delete the bonds on the sides (at most $6\cdot2^r\cdot2n$), the seam bonds ($2N$) and the field (at most $2N\cdot2n\eta\le N/2$ in total modulus). If the energy changes by at most $a$, probabilities change by a factor of at most $e^{2a}$. So
$$\nu(\mathcal E_x\ \forall x)\le\exp\big((4\beta+1)N+24\beta n2^r\big)\,P_{\mathcal D}(\mathcal E_x\ \forall x).\qquad(6.2)$$
$n$ stays fixed and $r\to\infty$, so the second term disappears after taking the $N$-th root.

**6.3 Choice of q.** Let $\delta\le m/8$ be fixed (Section 7 uses the value $\delta=\varepsilon m/20$). By Theorem 4 we can choose $q$ so that $\rho=\rho(q)$ satisfies $b\rho e^3\le e^{-2}$, $2\sqrt\rho\le e^{-7}$ and $b\sqrt\rho\le1/4$ (and (7.1) below). The scales in Section 5 do not depend on $q$. Let $N_c$ be the number of inner cell columns of $\mathcal D$. The number of cell columns that contain interior cells is at most $2N_c$ for large $r$, and $N_cq^2/(2N)\to1$ as $r\to\infty$. By (5.1) the vertical condition in the definition of inner columns holds. Every inner column contains a tile.

**6.4 Total size of selected components.** For every $j$: $\sum_{\mathcal V}\rho^{|\mathcal V|}\le e^{N_c}$, where the sum is over the possible values $\mathcal V$ of $V'_j$, and
$$P_{\mathcal D}(|V'_1|\ge yN_c)\le e^{-yN_c}\quad(y\ge1).\qquad(6.3)$$
*Proof.* By Theorem 4, $P(V'_1=\mathcal V)\le P(\mathcal V\subset\mathfrak B)\le\rho^{|\mathcal V|}$. So $Ee^{2|V'_1|}\le\sum_{\mathcal V}(e^2\rho)^{|\mathcal V|}$. Sum over the way in which $\mathcal V$ is built: first the components of size at least $s_I$, then those of size in $[s_{I-1},s_I)$, and so on. Consider the last step, given $\mathcal V_2=V'_2$. Each new component has a cell in one of at most $9k_2|\mathcal V_2|$ places. So the sum over the new components of $\prod(e^2\rho)^{|\Gamma|}$ is at most $\exp(9k_2|\mathcal V_2|\sum_{n\ge s_1}(be^2\rho)^n)\le\exp(18k_2e^{-2s_1}|\mathcal V_2|)\le e^{|\mathcal V_2|/2}$ by (s5). This changes the weight per cell of $\mathcal V_2$ from $e^2\rho$ to $e^{2+1/2}\rho$. In the next step the factor is $e^{|\mathcal V_3|/4}$, and so on. All weights stay below $e^3\rho$, and $be^3\rho\le e^{-2}$. The first set has cells in at most $2N_c|W^+|$ places, and $|W^+|\le|W|+20k_I\le21k_{I+1}$. It contributes at most $\exp(2N_c\cdot21k_{I+1}\cdot2e^{-2s_I})\le e^{N_c}$. So $Ee^{2|V'_1|}\le e^{N_c}$ and (6.3) follows from Markov's inequality, $e^{N_c-2yN_c}\le e^{-yN_c}$. The first claim is the same computation with smaller weights. $\square$

**6.5 Witnesses.** Let $u\in E_i^{(i)}(X)$. Then there is a set of $m_i$ points of $E_0^{(i)}(X)$ in $[u,u+2k_i)$, taken from a list of at most $e^{5m_i}$ sets that depends only on $u$.
*Proof.* By induction on $l$: for $u\in E_l^{(i)}$ there is such a set of $m_l$ points in $[u,u+k_1+\dots+k_l)$ from a list of $L_l$ sets. For $l=0$ take $\{u\}$, $L_0=1$. For $l\ge1$ the window $[u,u+k_l)$ contains at least $a_lk_l/4$ points of $E_{l-1}^{(i)}$. Choose $r_l$ of them with mutual distances at least $2k_{l-1}+1$ for $l\ge2$ (and at least 1 for $l=1$). This is possible because $\lceil(a_lk_l/4)/(2k_{l-1}+1)\rceil\ge r_l$. Their witness sets are disjoint since $k_1+\dots+k_{l-1}\le2k_{l-1}$. The number of choices is $L_l\le\binom{k_l}{r_l}L_{l-1}^{r_l}\le(12e\,k_{l-1}/a_l)^{r_l}L_{l-1}^{r_l}$. So $\log L_l/m_l\le\log L_{l-1}/m_{l-1}+\log(12ek_{l-1}/a_l)/m_{l-1}$, and (s3) gives the claim. $\square$

**6.6 Noise near selected components.** Let $2\le j\le I+1$, $i=j-1$, and $1\le y\le10\cdot2^jk_j$. Then
$$P_{\mathcal D}\big(|V'_1|\le yN_c,\ G_j(X)\text{ for at least }2^{-j}N_c\text{ inner }X\big)\le\exp(-N_ck_i^{0.3}).\qquad(6.4)$$
*Proof.* Let first $j\le I$. Fix the value $\mathcal V$ of $V'_j\subset V'_1$. From the columns with $G_j(X)$ select $\bar n=\lceil2^{-j}N_c/s_i^2\rceil$ with mutual distances at least $s_i$ (take the largest residue class modulo $s_i$ in both coordinates). For each choose $v\in\mathcal V(X)$ and $u$ with $|u-v|\le3k_j$, and a witness set for $u$. The number of choices is at most $\binom{|\mathcal V|}{\bar n}(7k_j)^{\bar n}e^{5m_i\bar n}\le(7ey2^js_i^2k_je^{5m_i})^{\bar n}$. Fix a choice and let $P_0$ be the set of the $m_i\bar n$ witness cells. Each is in the fill of a component with fewer than $s_i$ cells. These components are disjoint from $\mathcal V$, whose components have at least $s_j\ge s_i$ cells. A fill of such a component has horizontal extent below $s_i$, so it meets only one of the selected columns, and it contains at most $|\Gamma|$ cells of $P_0$. Choose for each $p\in P_0$ one component $\Gamma(p)$ with $p\in\hat\Gamma(p)$. The different sets among them have total size at least $|P_0|$. So the probability of $V'_j=\mathcal V$ and $P_0\subset\bigcup\hat\Gamma$ is at most
$$\rho^{|\mathcal V|}\sum\rho^{\sum|\Gamma|}\le\rho^{|\mathcal V|}\rho^{|P_0|/2}\prod_{p\in P_0}\Big(1+\sum_{\Gamma:p\in\hat\Gamma}\rho^{|\Gamma|/2}\Big)\le\rho^{|\mathcal V|}(2\sqrt\rho)^{|P_0|}.$$
Here each set among the $\Gamma(p)$ is assigned to the first $p$ that uses it. The last step holds because going up from $p$ one meets $\Gamma$ after at most $|\Gamma|-1$ steps, so there are at most $kb^k$ sets of size $k$, and $\sum_kk(b\sqrt\rho)^k\le\frac{1/4}{(3/4)^2}<1$. Sum over $\mathcal V$ with 6.4. The probability is at most
$$e^{N_c}\big[7e\,y2^js_i^2k_j\,e^{5m_i}e^{-7m_i}\big]^{\bar n}\le e^{N_c}\big[70e\,4^js_i^2k_j^2e^{-2m_i}\big]^{\bar n}\le e^{N_c-m_i\bar n}\le e^{N_c-2N_ck_i^{0.3}}$$
by (s4) with $j=i+1$. This is at most $\exp(-N_ck_i^{0.3})$. For $j=I+1$ there is no $\mathcal V$. Choose the $\bar n$ columns directly, in at most $(e2^js_I^2)^{\bar n}$ ways, and $u$ among at most $|W|+4k_I+1\le6k_{I+1}$ heights. The rest is the same. $\square$

**6.7 Conclusion.** Let all tiles of the block satisfy $\mathcal E_x$, and put $t'=t/(2e)$, $y=\sqrt{t'}$. Assume $y\ge16\kappa+8$. By (5.2) every inner $X$ has a tile with $|R|\ge t'$. If $|V'_1|\le yN_c$, then at least $N_c/2$ inner columns have $|V'_1(X)|\le2y$. For these the first term in Lemma 5.2 is at most $(4k_1+2)2y\le t'/2$. So the other terms add up to at least $t'/2$, and since $\sum_{j\ge2}2^{-j}\le1/2$ there is a $j$ whose term is at least $2^{-j}t'$. For $j\le I$ this gives $G_j(X)$ and $2^{-j}t'\le5k_j\cdot2y$, that is $2^jk_j\ge y/10$. For $j=I+1$ it gives $G_{I+1}(X)$ and $2^{-j}t'\le3k_{I+1}$, so again $2^jk_j\ge y/10$. One value of $j$ occurs for at least $2^{-j}N_c$ columns, because otherwise there would be fewer than $N_c/2$ columns. By (6.3) and (6.4)
$$P_{\mathcal D}(\mathcal E_x\ \forall x)\le e^{-yN_c}+\sum_{j:\,2^jk_j\ge y/10}\exp(-N_ck_{j-1}^{0.3}).$$
By (s4), $2^jk_j\ge y/10$ implies $2k_{j-1}^{1/8}\ge\log(y/10)$, so $k_{j-1}^{0.3}\ge(\frac12\log(y/10))^{2.4}$. The number of terms is at most $I+1$ and does not depend on $r$. Take the $N$-th root, let $r\to\infty$ and use (6.1) and (6.2):
$$\nu\big(|F_W(S_0)-F_W(S_{e_1})|\ge t\big)\le e^{4\beta+1}\exp\Big(-\frac2{q^2}\min\Big\{y,\big(\tfrac12\log\tfrac y{10}\big)^{2.4}\Big\}\Big),\quad y=\sqrt{t/2e}\ge16\kappa+8.$$
The right side decays faster than every power of $t$ and depends only on $\beta$ and $q$. So $E_\nu(F_W(S_0)-F_W(S_{e_1}))^2=\int_0^\infty2t\,\nu(\cdot\ge t)dt\le C_*(\beta,q)$. The last statement of Theorem 3 is Theorem 2 together with Theorem 5. $\square$

---

## 7. Typical cubes (Theorem 4, second part)

Let $0<\varepsilon\le m/100$ and $\delta=\varepsilon_1=\varepsilon m/20$. In addition to 6.3 let
$$\rho(q)\le\frac{\varepsilon_1}{180\,e\,b}.\qquad(7.1)$$
Let $W$ be an interval of $M$ integers and $Q=\mathcal X\times W$ a cube of $M^3$ interior cells. Call $Q$ *typical with sign* $\varsigma$ if the mean of $\sigma$ over its sites differs from $\varsigma m$ by at most $\varepsilon m$, and the mean of $F_W(S_x)/M$ over the columns $x$ of $Q$ differs from $\varsigma$ by at most $\varepsilon$.

**Theorem 4 (second part).** There is $M_0(\beta,\varepsilon)$ such that for $M\ge M_0$, every box $\mathcal D$ and all disjoint cubes $Q_1,\dots,Q_g$ of this type (each with its own $W$),
$$P_{\mathcal D}(\text{none of }Q_1,\dots,Q_g\text{ is typical})\le\exp\Big(-\frac{\varepsilon_1}{90}M^2g\Big).$$

*Proof.* *Step 1.* Suppose that $Q\setminus\mathfrak B$ has a connected component with at least $(1-\varepsilon_1)M^3$ cells. Its cells have a common sign $\varsigma$ by Lemma 4.1. The mean of $\sigma$ over $Q$ differs from $\varsigma m$ by at most $2\delta+2\varepsilon_1\le\varepsilon m$. For a column $x$ let $e(x)$ be the number of $Z\in W$ whose cell is not in the component. For $h\in[-1,1]$ and $a\ge0$ we have $1-\mathrm{clip}((1+a)h)\le(1+a)(1-h)$. Hence $\sum_{Z\in W}|v^i_Z-\varsigma|\le(1+a_i)\sum_{Z}|v_Z^{i-1}-\varsigma|$ with the last sum over $W$ and the next $k_i$ integers. Iterating, $|F_W(S_x)/M-\varsigma|\le e(2e(x)+4k_I)/M$. The average over $x$ is at most $2e\varepsilon_1+4ek_I/M\le\varepsilon$ for large $M$, because $k_I\le\max(\kappa,(\log M)^{16}+1)$ and $2e\varepsilon_1\le0.28\varepsilon$. So $Q$ is typical.

*Step 2.* If there is no such component, Lemma 3.4 gives $\sum_\Gamma\min(45|\Gamma|^{3/2},M^3)>\varepsilon_1M^3$ over the $*$-components $\Gamma$ of $\mathfrak B\cap Q$. Put $f(\Gamma)=\min(|\Gamma|^{3/2},M^3)/M$. Then $\sum_\Gamma f(\Gamma)>\varepsilon_1M^2/45$. Also $f(\Gamma)\le|\Gamma|$ (for $|\Gamma|\le M^2$ because $|\Gamma|^{1/2}\le M$, for $|\Gamma|>M^2$ because $f=M^2$).

*Step 3.* Write $e^{\sum f(\Gamma)}=\prod(1+(e^{f(\Gamma)}-1))$ over the components in all $g$ cubes and expand. By Theorem 4, first part, the probability that given disjoint sets are among these components is at most $\rho$ to their total size. So
$$E\,e^{\sum f(\Gamma)}\le\exp\Big(\sum_{\Gamma}(e^{f(\Gamma)}-1)\rho^{|\Gamma|}\Big)\le\exp\Big(gM^3\sum_{k\ge1}\frac{k^{3/2}}M(eb\rho)^k\Big)\le\exp(2eb\rho\,gM^2)\le\exp\Big(\frac{\varepsilon_1}{90}gM^2\Big).$$
Here the sum in the first exponent is over all $*$-connected $\Gamma$ inside the cubes, $e^f-1\le fe^f$, and $\sum k^{3/2}x^k\le\sum k^2x^k=x(1+x)/(1-x)^3\le2x$ for $0\le x\le1/10$. If no cube is typical, $\sum f>g\varepsilon_1M^2/45$. Markov's inequality gives the claim. $\square$

---

## 8. Proof of Theorem 1

It suffices to find, for every small $\varepsilon\le m/100$, constants $C,l_0$ with $\langle\sigma_{(x,z)}\rangle_l\ge m-14\varepsilon$ for $l\ge l_0$ and $C(\log l)^{1/2}\le z\le l-1$. For $2\le l<l_0$ enlarge $C$ until there is no such $z$. The equality in the theorem is in 1.6.

**8.1 Choices.** $q$ is fixed as in 6.3 and (7.1). Let $H=\lceil2/m\rceil$, $\mathsf R=1+\lceil3/m\rceil$, $K_0=\lceil180(2\beta+3)q^2/(\varepsilon\varepsilon_1)\rceil$ and $J=\lceil2K_0/\varepsilon\rceil$. All depend on $\beta,\varepsilon$ only. Let $M$ be the smallest multiple of $H$ above $A_0(\log l)^{1/2}$, where the constant $A_0$ is chosen in 8.4. Put $n=l+1$, $\eta=l^{-4}$ and let $L$ be the smallest multiple of $qM$ above $l^6$. $\Lambda_L=[0,L)^2$. Offsets are $a\in\mathcal O=\{0,M/H,2M/H,\dots\}$ with $a+M\le\mathsf R^JM$. Their number is at most $H\mathsf R^J$. Put $W(a)=[a,a+M)$. For large $l$, (5.1) holds for all these windows and $\eta n\le1/8$. Expectations and probabilities are under $\nu=\nu_{n,\eta}$. In this section $P_{\mathcal D}$ refers to $\mathcal D=\Lambda_L\times I_n$.

**8.2 Prefix sums are not very negative.** For $0\le j\le n$ let $\Sigma_j=L^{-2}\sum_{x\in\Lambda_L}\sum_{z=0}^{j-1}\sigma_{(x,z)}$. Then
$$\nu(\Sigma_j<-1)\le\exp(-2\eta L^2+16\beta nL).\qquad(8.1)$$
*Proof.* Extend a column by $\tilde\sigma_{z+2n}=-\tilde\sigma_z$. The map $(US)_z=\tilde\sigma_{z+1}$ on $\{-1,1\}^{I_n}$ is a bijection. It preserves the vertical energy with the antiperiodic seam and satisfies $US\cdot US'=S\cdot S'$. Since $\tau\cdot S=\sum_{z=0}^{2n-1}\tilde\sigma_z$, we get $\tau\cdot U^jS=\tau\cdot S-2\sum_{z=0}^{j-1}\sigma_z$. Apply $U^j$ to all columns in $\Lambda_L$ and leave the others fixed. If $\Sigma_j<-1$, the field term grows by more than $2\eta L^2$. The energy inside $\Lambda_L$ is unchanged. At most $4L\cdot2n$ bonds join $\Lambda_L$ to its outside, and each changes by at most $2\beta$. So the weight, given the outside, grows by a factor of at least $\exp(2\eta L^2-16\beta nL)$. The map is injective, so the conditional probability of $\Sigma_j<-1$ is at most the inverse factor. $\square$

As $\eta L^2\ge l^2L$ and $nL\le2lL$, the bound is at most $e^{-L}$ for large $l$. This is a local version of the shift argument in Section 2 of Zenodo 25686904, where it is done on a torus.

**8.3 Few atypical windows.** Tile $\Lambda_L$ by $(L/qM)^2$ squares of side $qM$. For an offset $a$ this gives cubes of cells over $W(a)$. All but a fraction $O(M/L)$ of them, those near the sides, consist of interior cells. Call $a$ *bad* if more than an $\varepsilon$-fraction of all cubes over $W(a)$ consist of interior cells and are not typical. Let $\mathcal K$ be the event that there are $K_0$ bad offsets with disjoint windows. Then $\nu(\mathcal K)\le e^{-L^2}$ for large $l$.
*Proof.* As in 6.2, passing from $\nu$ to $P_{\mathcal D}$ costs at most $\exp(2\beta L^2+4\eta nL^2+16\beta nL)\le\exp((2\beta+1)L^2)$. There are at most $|\mathcal O|^{K_0}2^{K_0(L/qM)^2}=e^{o(L^2)}$ choices of the offsets and of the atypical cubes. For each choice Theorem 4 gives at most
$$\exp\Big(-\frac{\varepsilon_1}{90}M^2\cdot K_0\varepsilon\frac{L^2}{q^2M^2}\Big)\le\exp(-2(2\beta+3)L^2).\ \square$$

**8.4 Horizontal fluctuations.** For $a\in\mathcal O$ let $\bar F_a=L^{-2}\sum_{x\in\Lambda_L}F_{W(a)}(S_x)$ and let $\mathcal F_a$ be the event $L^{-2}\sum_x(F_{W(a)}(S_x)-\bar F_a)^2>\varepsilon^3M^2$. By Theorem 3, $E(F_{W(a)}(S_x)-F_{W(a)}(S_y))^2\le C'\log l$ for $x,y\in\Lambda_L$, with $C'=C'(\beta,\varepsilon)$, because $\log(2L)\le8\log l$ for large $l$. By convexity the expected left side is at most $C'\log l$. So
$$\nu\Big(\bigcup_{a}\mathcal F_a\Big)\le H\mathsf R^J\frac{C'\log l}{\varepsilon^3M^2}\le\frac{H\mathsf R^JC'}{\varepsilon^3A_0^2}\le\varepsilon$$
if $A_0$ is large. $A_0$ depends on $\beta,\varepsilon$ only. *This is the step where the height enters. With a bound of order $M\log l$ for the variance, which is what the linear infrared bound gives, one needs $M$ of order $\log l$. Here the bound is of order $\log l$ without the factor $M$.*

**8.5 Signs of windows.** Assume that $\mathcal F_a$ does not occur and $a$ is not bad. By Jensen's inequality on each square, at most an $\varepsilon$-fraction of the squares has a mean of $F_{W(a)}$ which differs from $\bar F_a$ by more than $\varepsilon M$. For large $l$ at least a fraction $1-2\varepsilon$ of the cubes is typical. So for at least a fraction $1-3\varepsilon$ the cube is typical with a sign $\varsigma$ satisfying $|\bar F_a/M-\varsigma|\le2\varepsilon<1/2$. This sign is the same for all of them. Call it $\varsigma_a$. Let $Y_a$ be the mean of $\sigma$ over $\Lambda_L\times[qa,qa+qM)$. Then $|Y_a-\varsigma_am|\le\varepsilon m+2\cdot3\varepsilon\le7\varepsilon$.
If $a$ and $a'=a+M/H$ both have these properties, then $\varsigma_a=\varsigma_{a'}$, because $|Y_a-Y_{a'}|\le2/H\le m$, while different signs would give $|Y_a-Y_{a'}|\ge2m-14\varepsilon\ge1.86m$.

**8.6 Selection of an interval.** This follows Section 6 of Zenodo 25686904. Let $\mathcal G$ be the event that $\mathcal K$ and all $\mathcal F_a$ fail and $\Sigma_{q\mathsf R^jM}\ge-1$ for $1\le j\le J$. By 8.2 to 8.4 $\nu(\mathcal G)\ge1-2\varepsilon$ for large $l$. Let $I_j=[\mathsf R^{j-1}M,\mathsf R^jM)$, $1\le j\le J$. Call $I_j$ spoiled if it contains $W(a)$ for a bad $a$. On $\mathcal G$ a maximal family of bad offsets with disjoint windows has fewer than $K_0$ members, and every bad offset is at distance less than $M$ from one of them. The offsets at distance less than $M$ from a given one lie in an interval of length below $2M\le|I_j|$, which meets at most two of the $I_j$. So fewer than $2K_0$ intervals are spoiled. Averaging over $j$, there is a deterministic $j$ such that with probability at least $1-2\varepsilon-2K_0/J\ge1-3\varepsilon$ the event $\mathcal G$ holds and $I_j$ is not spoiled.
On this event all windows $W(a)\subset I_j$ have the same sign $\varsigma$ by 8.5. $I_j$ is a disjoint union of $(\mathsf R-1)\mathsf R^{j-1}$ such windows. If $\varsigma=-1$, then
$$\Sigma_{q\mathsf R^jM}\le q\mathsf R^{j-1}M-(\mathsf R-1)\mathsf R^{j-1}qM(m-7\varepsilon)\le-q\mathsf R^{j-1}M<-1,$$
since $(\mathsf R-1)(m-7\varepsilon)\ge\frac3m\cdot0.93m>2$. This contradicts $\mathcal G$. So $\varsigma=1$, and the mean of $\sigma$ over $\Lambda_L\times qI_j$, where $qI_j$ is the set of heights $q\mathsf R^{j-1}M\le z<q\mathsf R^jM$, is at least $m-7\varepsilon$. On the complement it is at least $-1$. By translation invariance of $\nu$ the average of $E_\nu\sigma_{(0,z)}$ over $z\in qI_j$ is at least $(m-7\varepsilon)(1-3\varepsilon)-3\varepsilon\ge m-13\varepsilon$. So there is $z_*<q\mathsf R^JM$ with $E_\nu\sigma_{(0,z_*)}\ge m-13\varepsilon$.

**8.7 Back to the box.** By Theorem 5, for $|x|_\infty\le l$ and $z_*\le z\le l-1$,
$$\langle\sigma_{(x,z)}\rangle_l\ge\langle\sigma_{(x,z_*)}\rangle_l\ge E_\nu\sigma_{(0,z_*)}-l^{-4}(2l+1)^2\,2l\ge m-14\varepsilon$$
for large $l$. Finally $z_*<q\mathsf R^JM\le C(\log l)^{1/2}$ with $C=2q\mathsf R^JA_0$. $\square$

---

## 9. What is used from where, and what stays open

- From arXiv:2611.27805 (Jiang and Lang): the antiperiodic slab, the even and odd variables, the folding comparison. New here: the state with frozen outside columns, its uniqueness and symmetries, and diagonal reflection positivity.
- From Zenodo 25686904 (Shmalo): the overall scheme of Section 8 (weak field, prefix sums, cubes, selection of an interval) with height $C\log l$. New here: the nonlinear observable of Section 5 and its bounded increments (Theorem 3), Theorem 2, the local shift (8.1), and with them the height $C(\log l)^{1/2}$. No statement of that preprint is used as an input.
- From arXiv:1912.07973 (Aizenman and Duminil-Copin): the mechanism of spectral monotonicity along axes and diagonals.
- The constants are far from optimal, and $l_0$ is astronomically large because of $\kappa=2^{60}$ and of the unknown rates in (R2).
- Theorem 1 is about the mean spin. It gives no bound for the maximal height of a geometric interface. No lower bound is proved, so the order $(\log l)^{1/2}$ is not shown to be attained at any temperature. The existence of a roughening transition stays open, and so does the fluctuation scale for boundary conditions that impose a curved or tilted interface.
EOF
grep -n ';' proof.md | head; wc proof.md; date -u; cat runs/profile_mc_*|grep 'l=64' -A2

description:
Write the full proof document and check its style
````

### TOOL RESULT  2026-12-30T17:42:55

````
281  7314 53823 proof.md
Wed Dec 30 17:42:54 UTC 2026
l=64 beta=0.235 sweeps=30000 m=0.6216 height(0.9m)=7 ratio/sqrt(log l)=3.432 profile: 0.091 0.202 0.303 0.391 0.462 0.517 0.554 0.582 0.598 0.607 0.613 0.617
  increment D0 by M: M=1:1.073 M=2:3.279 M=4:7.616 M=8:14.336 M=16:26.243
  increment at distance 16 by M: M=1:2.281 M=2:7.230 M=4:17.189 M=8:29.523 M=16:46.633
--
l=64 beta=0.250 sweeps=30000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=1.961 profile: 0.210 0.386 0.523 0.619 0.681 0.717 0.736 0.745 0.749 0.749 0.750 0.751
  increment D0 by M: M=1:0.729 M=2:2.210 M=4:5.062 M=8:8.516 M=16:14.364
  increment at distance 16 by M: M=1:1.473 M=2:4.620 M=4:10.656 M=8:15.957 M=16:23.476
````

### TOOL CALL Bash  2026-12-30T17:43:40

````
command:
cd /WORK/PC-8200025/out; time python3 -I verify.py > check_output.txt; echo exit $?; grep -c '\[ok\]' check_output.txt; grep CLAIM check_output.txt | cut -c1-60; rm -rf __pycache__; ls -la . runs src

description:
Run the complete checker and save its output
````

### TOOL RESULT  2026-12-30T17:43:44

````
real	0m3.181s
user	0m2.868s
sys	0m0.121s
exit 0
27
CLAIM 1: PASS  Theorem 1, height C sqrt(log l) (shift identi
CLAIM 2: PASS  Theorem 2, logarithmic growth for any one-col
CLAIM 3: PASS  Theorem 3, bounded increment of the filtered 
CLAIM 4: PASS  Theorem 4, rare bad cells and cubes (geometry
CLAIM 5: PASS  Theorem 5, auxiliary state and comparison (sm
ALL CLAIMS PASS
.:
total 104
drwxrwxr-x 4 user user  4096 Dec 30 17:43 .
drwxrwxr-x 6 user user  4096 Dec 30 17:39 ..
-rw-rw-r-- 1 user user  2899 Dec 30 17:43 check_output.txt
-rw-rw-r-- 1 user user 53823 Dec 30 17:42 proof.md
drwxrwxr-x 2 user user  4096 Dec 30 17:34 runs
drwxrwxr-x 2 user user  4096 Dec 30 17:34 src
-rw-rw-r-- 1 user user 25113 Dec 30 17:39 verify.py

runs:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 17:34 .
drwxrwxr-x 4 user user 4096 Dec 30 17:43 ..
-rw-rw-r-- 1 user user 1073 Dec 30 17:42 profile_mc_0.235.txt
-rw-rw-r-- 1 user user 1070 Dec 30 17:40 profile_mc_0.25.txt

src:
total 12
drwxrwxr-x 2 user user 4096 Dec 30 17:34 .
drwxrwxr-x 4 user user 4096 Dec 30 17:43 ..
-rw-rw-r-- 1 user user 2980 Dec 30 17:34 profile_mc.cpp
````

### TOOL CALL Bash  2026-12-30T17:43:45

````
command:
cd /WORK/PC-8200025; UA="Mozilla/5.0 (compatible; generic-research-client)"; TT=/TOOLS; q() { curl -s -G -A "$UA" https://zenodo.org/api/records --data-urlencode "q=$1" -d sort=mostrecent -d size=8 | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print('##',sys.argv[1],d.get('hits',{}).get('total'))
for h in d.get('hits',{}).get('hits',[]): print('  ',h['id'],h['created'][:16],h['metadata']['title'][:110])" "$1"; }
q 'Shmalo AND Dobrushin' & q 'Shmalo AND (roughening OR interface) AND Ising' & q 'Ising AND interface AND "sqrt(log"' & q 'Dobrushin AND interface AND "three dimensions"' & q '"reflection positivity" AND logarithmic AND column AND Ising' & q 'title:Dobrushin AND created:[2026-12-26 TO 2026-12-31]' & wait
python3 -I $TT/list_issues.py PC-13165 | grep '^#' | cut -c1-90; for a in 2611.27805 1912.07973 2604.18558; do echo "== $a"; python3 -I $TT/list_citing.py $a --grep interface,Dobrushin,roughening,infrared,localiz 2>&1 | cut -c1-170 | head -12; done; date -u

description:
Repeat the Zenodo, issue and citation searches

timeout:
110000
````

### TOOL CALL WebSearch  2026-12-30T17:43:46

````
query:
doctoral thesis 3D Ising interface Dobrushin boundary conditions roughening delocalization upper bound sqrt(log n) height all beta above critical reflection positivity

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T17:43:46

````
query:
github.io OR zenodo 2026 Ising Dobrushin magnetization profile interface localized square root logarithm "ordered phase" three dimensions

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T17:43:47

````
query:
reflection positive two-dimensional spin model variance of arbitrary single-site function bounded by log distance times nearest-neighbour gradient second moment spectral monotonicity diagonal

mode:
standard
````

### TOOL RESULT  2026-12-30T17:44:43

````
## title:Dobrushin AND created:[2026-12-26 TO 2026-12-31] 2
   25727009 2026-12-28T18:59 CENTRAL-SYMMETRY OBSTRUCTIONS TO TOTAL-VARIATION DOBRUSHIN CONTRACTION IN SU(n) LATTICE GAUGE THEORY
   25686904 2026-12-27T12:37 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
## Ising AND interface AND "sqrt(log" 0
## Dobrushin AND interface AND "three dimensions" 1
   25686904 2026-12-27T12:37 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
## Shmalo AND Dobrushin 6
   25690018 2026-12-27T14:46 Short-time decay of charge observables in quantum doubles
   25686904 2026-12-27T12:37 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
   25613599 2026-12-24T20:18 Nearsightedness of Non-interacting Fermions under Arbitrary Changes of the Exterior
   24257131 2026-11-15T19:19 Mixing of the Aldous-Fill crossover chain via random switching networks
   24237325 2026-11-15T01:43 On the regularity threshold of uniformly positive quadratic stochastic operators
   23329717 2026-10-13T02:15 Phi-mixing implies interlaced rho-mixing for Markov chains
[1]   Done                    q 'Shmalo AND Dobrushin'
[3]   Done                    q 'Ising AND interface AND "sqrt(log"'
[4]   Done                    q 'Dobrushin AND interface AND "three dimensions"'
[6]+  Done                    q 'title:Dobrushin AND created:[2026-12-26 TO 2026-12-31]'
## Shmalo AND (roughening OR interface) AND Ising 5
   25753073 2026-12-29T11:53 Hidden without growing: a qubit lost at a sharp time
   25686904 2026-12-27T12:37 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
   25637924 2026-12-25T18:22 Finite-depth corrections, variational plane shifts, and restricted-strip spectrum for Ising Wilson sheets
   25024760 2026-12-09T21:23 Entropic repulsion of the continuous solid-on-solid model: the hard-wall height at every wall site in dimensio
   24156239 2026-11-12T08:51 Math Brain: Shared, Auditable Memory for Multi-Agent Mathematical Research
[2]-  Done                    q 'Shmalo AND (roughening OR interface) AND Ising'
## "reflection positivity" AND logarithmic AND column AND Ising 1
   25798321 2026-12-30T15:36 Working Notes in Mathematics and Statistics
[5]+  Done                    q '"reflection positivity" AND logarithmic AND column AND Ising'
#8671 by wwwbxy123, 2026-12-26T06:59:16Z, labels type:solution,no-checker,needs-credit-inf
#5658 by xiaohuang-6, 2026-12-23T17:37:52Z, labels type:solution,no-checker,accepted
#4726 by hmyuuu, 2026-12-21T15:38:49Z, labels type:solution,no-checker,accepted
== 2611.27805
== public issues that name 2611.27805: 5
  #9108 2026-12-26  [PC-646] Solution: 3D Ising block C1 — 4-star Union-Jack rigidity bound beta >= 4377/10000 = 0.4377 (2.66x #4695)  type:solution,checker-failed,acce
  #8404 2026-12-26  [PC-646] Solution: 3D Ising block C1, translation-symmetry breaking for all beta >= 2183/5000 = 0.4366  type:solution,checker-failed,accepted
  #8191 2026-12-26  [PC-13161] Solution: 3D Ising block C3, rank-2 phase dichotomy (beta >= 5 log 2), axial rank-2 classification and sharper rigidity  type:solution,no-c
  #4695 2026-12-21  [PC-646] Solution: Strict extension of 3D Ising interface translation breaking down to beta >= 0.4395643491 (3D Ising Track 3C)  type:solution,checker
  #4600 2026-12-21  [PC-13161] Solution: Low-temperature Dobrushin rigidity and explicit a priori transfer-matrix error bounds for 3D Ising interfaces  type:solution,no-c
== papers that cite 2611.27805: 0, 0 with interface/dobrushin/roughening/infrared/localiz
== 1912.07973
== public issues that name 1912.07973: 9
  #14641 2026-12-30  [PC-614] Partial result: Källén–Lehmann/GFERG effective-charge bounds, Gies–Jaeckel η_F, 5-loop QED schemes, large-N_f, Borel trun  type:solut
  #11768 2026-12-28  [PC-4185] Solution: Partial classification of QFT realizations of S-matrix island boundary amplitudes: inelasticity-deficit bound   type:solution,no-
  #1
[... 1567 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:44:48

````
Web search results for query: "doctoral thesis 3D Ising interface Dobrushin boundary conditions roughening delocalization upper bound sqrt(log n) height all beta above critical reflection positivity"

Links: [{"title":"isingmax mit","url":"https://cims.nyu.edu/~eyal/talks/isingmax_mit.pdf"},{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"},{"title":"isingmax oxford","url":"https://cims.nyu.edu/~eyal/talks/isingmax_oxford.pdf"},{"title":"Maximum and shape of interfaces in 3D Ising crystals","url":"https://arxiv.org/pdf/1901.04980"},{"title":"isingdmp ams","url":"https://cims.nyu.edu/~eyal/talks/isingdmp_ams.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2409.06079v2"},{"title":"Interfaces","url":"https://arxiv.org/pdf/1206.4041"},{"title":"Delocalisation and absolute-value-FKG in the solid-on-solid model","url":"https://arxiv.org/pdf/2101.05139"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-326.tex"},{"title":"Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor","url":"https://arxiv.org/pdf/2409.06079"}]

I didn't find a doctoral thesis matching this query, so these are the closest papers and talks. None of them addresses a sqrt(log n) upper bound or reflection positivity.

- **Dobrushin's rigidity result:** The 3D interface with Dobrushin boundary conditions is rigid at large β, and its maximum height is of order log n. One set of lecture slides attributes the O(log n) bound to Dobrushin (1972), and a later survey treats the 3D roughening transition as an open question. Maximum height of ℐ is 𝑂C log 𝑛 (slides by Lubetzky); The interface undergoes a roughening phase transition at a temperature T = T_R < T_c, and the survey notes that it appears to be no proof of the fact that T_R < T_c.

- **Law of large numbers for the maximum:** Gheissari and Lubetzky show that for large β, the maximum M_n satisfies lim M_n / log n = 2/(αβ) in probability. The paper is arXiv 1901.04980 (Gheissari–Lubetzky, "Maximum and shape of interfaces in 3D Ising crystals").

- **Logarithmic delocalization above a hard floor:** Chen, Gheissari and Lubetzky study a related setting with a floor boundary condition, and the interface stays within height O(log n). See arXiv 2409.06079.

- **Reflection positivity and roughening:** Searches did not surface a source that connects reflection positivity to the all-β-above-critical claim. The mathematical literature I found covers the rigidity and delocalization side, not that argument.


````

### TOOL RESULT  2026-12-30T17:44:49

````
Web search results for query: "reflection positive two-dimensional spin model variance of arbitrary single-site function bounded by log distance times nearest-neighbour gradient second moment spectral monotonicity diagonal"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2303.08596.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2204.12896v1"},{"title":"Reflection Positivity","url":"https://www.unige.ch/~velenik/smbook/Reflection_Positivity.pdf"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2204.12896"},{"title":"On the duality between height functions and continuous spin models","url":"https://ar5iv.arxiv.org/html/2303.08596"},{"title":"Site-monotonicity properties for reflection positive measures with applications to quantum spin systems","url":"https://ar5iv.labs.arxiv.org/html/2002.12666"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1902.07252"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2002.12666v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0610025"},{"title":"Reflection positivity and infrared bounds for quantum spin systems","url":"https://arxiv.org/pdf/2204.12896"}]

The search didn't turn up a source that states the specific bound you described, so I can't confirm the exact inequality or its constants. The closest material concerns related variance and monotonicity results for reflection-positive two-dimensional and lattice spin models.

- **Height-function and spin-model duality (arXiv 2303.08596):** This paper covers a variance bound for the height function in terms of the Green's function, and it also proves monotonicity of the variance in the inverse temperature for a special class of potentials. It also treats a subclass, including the classical XY model, where the BKT-related implication becomes an equivalence. For a special class of potentials, we also establish monotonicity of the variance of the spin model. The bound's dependence on a log-distance factor and a gradient second moment is not visible in the excerpt.
- **Reflection positivity and infrared bounds (Björnberg and Ueltschi, arXiv 2204.12896):** This is a survey of the method for quantum spin systems. It covers the infrared bound on the Duhamel correlation function and gives a standard account of how these bounds relate to long-range order in two dimensions.
- **Friedli and Velenik, Chapter 10:** This chapter covers reflection positivity for classical spin models and treats the chessboard estimate and the infrared bound in a general setting. It's a standard textbook reference for the framework.
- **Biskup's lecture notes (math-ph/0610025):** These cover reflection positivity and phase transitions in lattice spin models, including the infrared bound and spin-wave condensation, and are a useful general reference.
- **Site-monotonicity (Lees and Taggi, arXiv 1902.07252 and Ueltschi-related 2002.12666):** These papers prove site-monotonicity for two-point functions under reflection positivity. This is the nearest match to the "spectral monotonicity" part of your query, but they focus on two-point functions, not single-site variance bounds.

For the specific claim, I'd suggest searching for the arXiv paper 2303.08596 directly (its later sections on the variance of the height function and on monotonicity may contain the inequality), or searching for "Gaussian free field variance bound reflection positivity two dimensions" to find related work on the log-distance bound.


````

### TOOL RESULT  2026-12-30T17:44:49

````
Web search results for query: "github.io OR zenodo 2026 Ising Dobrushin magnetization profile interface localized square root logarithm "ordered phase" three dimensions"

Links: [{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"},{"title":"publications.rwth-aachen.de","url":"https://publications.rwth-aachen.de/record/803930/files/803930.pdf"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1912.01484"},{"title":"Tightness for 3D Ising maximum","url":"https://cims.nyu.edu/~eyal/papers/Tightness_for_3D_Ising_maximum.pdf"},{"title":"20 DSS ising3d","url":"https://iris.sissa.it/retrieve/[id]/20_DSS_ising3d.pdf"},{"title":"Tightness and tails of the maximum in 3D Ising interfaces","url":"https://arxiv.org/pdf/1907.07173"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/0610060"},{"title":"Maximum and shape of interfaces in 3D Ising crystals","url":"https://arxiv.org/pdf/1901.04980"},{"title":"23 EJP987","url":"https://projecteuclid.org/journals/electronic-journal-of-probability/volume-28/issue-none/Entropic-repulsion-of-3D-Ising-interfaces-conditioned-to-stay-above/10.1214/23-EJP987.pdf"},{"title":"The Airy$_2$ process and the 3D Ising model","url":"https://arxiv.org/pdf/2209.14047"}]

The search didn't turn up any 2026 github.io or Zenodo pages, so I can't confirm those sources. The results were mostly arXiv and journal papers on the 3D Ising interface under Dobrushin boundary conditions.

- **Localization:** Dobrushin's 1972 result is that at low temperature the 3D interface is rigid and stays near height 0, with height fluctuations that have an exponential tail. One paper ([Gheissari and Lubetzky, arXiv 1901.04980](https://arxiv.org/pdf/1901.04980)) states the tail bound as roughly exp(-βh/3) for the chance of reaching height h.
- **Logarithmic maximum:** Gheissari and Lubetzky's theorem gives a law of large numbers for the interface maximum M_n, with M_n / log n converging in probability to a constant that depends on β. A separate tightness paper ([Tightness for 3D Ising maximum](https://cims.nyu.edu/~eyal/papers/Tightness_for_3D_Ising_maximum.pdf)) proves that the centered maximum is tight and studies its fluctuations.
- **Contrast with 2D:** In two dimensions the interface behaves like a random curve, which the 2D Ising literature describes as converging to a Brownian bridge. That is the source of the square-root scaling in the 2D picture.
- **Magnetization profiles:** The RWTH Aachen/Delfino et al. paper ([Nucl. Phys. B 2020](https://publications.rwth-aachen.de/record/803930/files/803930.pdf)) derives magnetization and energy density profiles for the 3D Ising model slightly below T_c using boundary states and a field-theory approach. That is near-critical rather than the low-temperature ordered phase.

I did not find a source that explicitly gives a square-root profile for the 3D ordered phase. The results support a flat, rigid interface with logarithmic maximum, not a square-root one. Searching for a specific 2026 Zenodo or github.io document directly may be needed to find the source you have in mind.


````

### TOOL CALL Bash  2026-12-30T17:44:56

````
command:
cd /WORK/PC-8200025; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -s -A "$UA" https://zenodo.org/api/records/25798321 | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin); m=d['metadata']
print(m['title'],[c['name'] for c in m['creators']],d['created'],[(f['key'],f['size']) for f in d['files']][:20])
t=re.sub('<[^>]+>',' ',m.get('description','')); print(len(t)); 
for w in ('Dobrushin','reflection positivity','column','Ising'):
    for x in list(re.finditer(w,t))[:3]: print(w,':',t[max(0,x.start()-250):x.start()+250].replace('\n',' ')); print()"

description:
Inspect the one new Zenodo record that matched
````

### TOOL RESULT  2026-12-30T17:44:56

````
Working Notes in Mathematics and Statistics ['Rudd, Tavis'] 2026-12-30T15:36:26.093314+00:00 [('tavisrudd/init-working-notes-v0.189.0.zip', 70615389)]
178196
column : s independent standard Gaussian noise and the posterior entropy of the state relative to a fixed σ-finite measure converges absolutely and is constant for almost all readings, then the signal is Gaussian, possibly degenerate, and for sensors of full column rank, among state densities p with p log p integrable, posterior differential entropy is constant exactly for Gaussian states. An agent that adds expected information gain to its log-preferences, and models an unknown arm by a minimal exponent

column :  the binomial coefficient (N+k−1 over 2k−1) completely mixed k by k subgames, for every k at most N, and 2N points alternating in colour on a circle attain this for all k at once, so in an infinite random array whose law does not change when rows or columns are permuted, a k by k subgame is completely mixed with probability at most that with which k red and k blue uniformly random points on a circle alternate. For a real square matrix M, all complex solutions of the equations xᵢ(Mx+q)ᵢ = μᵢ are 

column : starting label. For a finite reversible chain with positive stationary law and finite inflation, independent partners need order √K levels of the dual Parrilo hierarchy to enforce any fixed inflation target in [S₁,S₀) for nonnegative statistics with column means in [1,K], where S₁ and S₀ are the balanced bounds at levels one and zero. For labelled binary experiments on standard Borel spaces with a fixed positive bound on absolute log likelihood ratios and a strict frequency gap away from zero un

Ising : f is positive and varies by at most a factor of two. For the hard-core lattice gas on a finite graph with a free positive activity at each vertex, the activities are a rational function of the densities exactly when the graph is chordal; and for the Ising model with known generic couplings and generic densities, the number of complex solutions for the fields is at least the number of acyclic orientations of the graph, with equality exactly when every block is complete, and at most n! on n vertic

Ising : also prove multi-step predictable martingale and stopping-time theorems and extend triangular adaptivity to diagonal Pólya–Schur multipliers for all p ≥ 3, all real q above p − 1, and all positive β (in a weighted sense when β ≠ 1). For a zero-field Ising model on any finite reduced tree with rational couplings tₑ ≠ 0, ±1 that are p-units, we show via a direct polynomial factorization through the full-vertex tree correlation matrix that the odd-Walsh numerator matrix (and the conditional interfa

Ising : count has limit inferior at least 0.450158 and limit superior at most 2.778041. Restricting atoms to the support of the measure gives a limit superior at most 5.556082. In higher dimensions there are explicit lower bounds for positive rules. For the Ising chain and the Curie--Weiss model we compare polynomials, rational functions and coresets near the Lee--Yang edge. For independent uniform draws from a family of distinct five-packs in which each of eight coupons occurs equally often, the larges
````

### TOOL CALL Bash  2026-12-30T17:45:12

````
command:
cd /WORK/PC-8200025; python3 -I - <<'EOF'
p='out/src/profile_mc.cpp'; s=open(p).read()
s=s.replace("const int q=2; int nM=0; vector<int> Ms; for(int M=1;(M+4)*q<=l;M*=2)","const int q=c>6?atoi(v[6]):2,k1=c>7?atoi(v[7]):4; int nM=0; vector<int> Ms; for(int M=1;(M+k1)*q<=l;M*=2)")
s=s.replace("for(int j=0;j<4;j++){double e=0","for(int j=0;j<k1;j++){double e=0").replace("clipd(1.5*a/4)","clipd(1.5*a/k1)")
s=s.replace("// filtered observable: q=2, k1=4, window","// filtered observable with cell side q and one averaging level k1, window")
s=s.replace("// and the mean square increment of a two-level filtered column observable.","// and the mean square increment of a filtered column observable.\n// Arguments: l beta sweeps seed m [q k1]   (default q=2, k1=4)")
s=s.replace('printf("\\n  increment D0 by M:")','printf("\\n  q=%d k1=%d increment D0 by M:",q,k1)')
open(p,'w').write(s)
EOF
g++ -O3 -march=native -o pmc out/src/profile_mc.cpp
i=0; for a in "2 4" "4 4" "8 4"; do set -- $a; i=$((i+1)); timeout 115 ./pmc 64 0.30 3000 $i 0.9072 $1 $2 > out/runs/filter_mc_0.30_q$1.txt & done; for a in "4 4" "6 4"; do set -- $a; i=$((i+1)); timeout 115 ./pmc 64 0.25 3000 $i 0.7509 $1 $2 > out/runs/filter_mc_0.25_q$1.txt & done; wait; cat out/runs/filter_mc*

description:
Run five short filter tests in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-30T17:45:39

````
[1]   Done                    timeout 115 ./pmc 64 0.30 3000 $i 0.9072 $1 $2 > out/runs/filter_mc_0.30_q$1.txt
[2]   Done                    timeout 115 ./pmc 64 0.30 3000 $i 0.9072 $1 $2 > out/runs/filter_mc_0.30_q$1.txt
[3]   Done                    timeout 115 ./pmc 64 0.30 3000 $i 0.9072 $1 $2 > out/runs/filter_mc_0.30_q$1.txt
[4]-  Done                    timeout 115 ./pmc 64 0.25 3000 $i 0.7509 $1 $2 > out/runs/filter_mc_0.25_q$1.txt
[5]+  Done                    timeout 115 ./pmc 64 0.25 3000 $i 0.7509 $1 $2 > out/runs/filter_mc_0.25_q$1.txt
l=64 beta=0.250 sweeps=3000 m=0.7509 height(0.9m)=5 ratio/sqrt(log l)=2.452 profile: -0.025 0.213 0.419 0.568 0.657 0.711 0.735 0.741 0.745 0.749 0.747 0.749
  q=4 k1=4 increment D0 by M: M=1:0.478 M=2:1.379 M=4:2.579 M=8:3.570
  increment at distance 16 by M: M=1:0.809 M=2:2.480 M=4:4.809 M=8:6.136
l=64 beta=0.250 sweeps=3000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=1.961 profile: 0.174 0.391 0.538 0.640 0.694 0.726 0.742 0.749 0.747 0.750 0.748 0.751
  q=6 k1=4 increment D0 by M: M=1:0.200 M=2:0.665 M=4:1.363
  increment at distance 16 by M: M=1:0.348 M=2:1.178 M=4:2.348
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: -0.040 0.448 0.750 0.867 0.900 0.905 0.908 0.905 0.904 0.908 0.909 0.907
  q=2 k1=4 increment D0 by M: M=1:0.441 M=2:1.212 M=4:2.083 M=8:2.575 M=16:3.523
  increment at distance 16 by M: M=1:0.854 M=2:2.479 M=4:4.229 M=8:4.757 M=16:5.722
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: 0.085 0.557 0.812 0.888 0.905 0.906 0.906 0.906 0.905 0.908 0.908 0.907
  q=4 k1=4 increment D0 by M: M=1:0.123 M=2:0.406 M=4:0.726 M=8:0.780
  increment at distance 16 by M: M=1:0.176 M=2:0.633 M=4:1.188 M=8:1.245
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: 0.080 0.548 0.794 0.882 0.902 0.904 0.907 0.907 0.907 0.906 0.909 0.908
  q=8 k1=4 increment D0 by M: M=1:0.014 M=2:0.056 M=4:0.110
  increment at distance 16 by M: M=1:0.029 M=2:0.111 M=4:0.206
````

## ASSISTANT  2026-12-30T17:45:44

Saturation is visible at `beta = 0.30`, `q = 4`: the increment is 0.73 at `M=4` and 0.78 at `M=8`. That fits Theorem 3, and it is only an illustration. Now the remaining deliverables.

### TOOL CALL Bash  2026-12-30T17:46:27

````
command:
cd /WORK/PC-8200025/out; cat > README.md <<'EOF'
# The 3D Ising Dobrushin interface is localized at height C (log l)^(1/2) for every beta > beta_c

PC-13165, block C4 (curved interface fluctuations). Partial result on the block, complete proof of the theorem below.

## Result

Take the nearest-neighbour Ising model on Z^3 in the box [-l,l]^2 x [-l,l-1] with plus spins outside for z >= 0 and minus spins outside for z < 0.
For every beta > beta_c(3) and every eps in (0,1) there is a constant C with

    <sigma_(x,z)> = -<sigma_(x,-1-z)> >= (1 - eps) m(beta)   for all l >= 2, all |x| <= l, all C (log l)^(1/2) <= z <= l-1.

So at every temperature below the critical one the mean spin recovers the full magnetization within a height of order (log l)^(1/2). This is the height expected in the rough phase.
It answers the first open question in Section 7 of the closest earlier result, Zenodo 25686904 (27 December 2026), which proves C log l and asks whether "the logarithmic height in Theorem 1.1 [can] be replaced by a constant times √logℓ throughout the ordered phase".

## Claims

1. **Theorem 1.** The bound above, for all beta > beta_c(3).
2. **Theorem 2.** For a planar random field with the symmetries of Z^2 that is reflection positive for axis and diagonal lines, and any bounded function F of one site variable, E(F(S_0)-F(S_x))^2 <= 2A (pi/32 + (pi/4) log(pi sqrt(2) |x|)) E(F(S_0)-F(S_e1))^2 with A = 8/(1-4/pi^2) < 13.453.
3. **Theorem 3.** There is a filtered observable of one column of spins, which measures how much of a height window is in the plus phase, whose mean square increment between neighbouring columns is bounded uniformly in the window, the slab height and the box. With Theorem 2 its increment at distance r is at most C (1 + log r).
4. **Theorem 4.** In every box with free boundary condition, any given set of N interior cells is entirely bad with probability at most rho^N, where rho tends to 0 with the cell side. Given disjoint cubes of side M are all atypical with probability at most exp(-c M^2) to the number of cubes.
5. **Theorem 5.** The antiperiodic slab with a weak odd field and frozen columns outside has a unique infinite-volume limit with all symmetries of Z^2 and with axis and diagonal reflection positivity. Its magnetization minus a small error is a lower bound for the Dobrushin profile.

All five are proved in `proof.md`. `verify.py` checks the finite ingredients: every deterministic lemma on exhaustive or random instances, all constants and scale inequalities, and small systems in exact arithmetic. It does not verify the infinite-volume statements. Each printed line says what is checked and what rests on the proof.

## Why the height drops from log l to (log l)^(1/2)

The linear infrared bound gives a variance of order M log l for the spin sum over a window of M levels. Bulk noise alone produces the factor M, so M must be of order log l.
Here the spin sum is replaced by a nonlinear function of the column that removes bulk noise at all scales. Its increment between neighbouring columns is bounded, so by Theorem 2 its variance is of order log l without the factor M, and M of order (log l)^(1/2) is enough.
The main risk in such an argument is a large deviation estimate along a single vertical segment, uniform in the surroundings and at many scales. It is avoided: only cells of one fixed size are used, and all larger scales are handled by counting connected sets of bad cells (Sections 3 to 6).

## Reproduce

    python3 -I verify.py        # about 5 seconds, exit code 0 if all claims pass
    python3 -I verify.py 3      # one claim only

Output in `check_output.txt`. `src/profile_mc.cpp` is a Monte Carlo illustration (not part of the proof), with results in `runs/`. For beta = 0.235 and 0.25 and l = 8 to 64 the height at which the profile reaches 0.9 m is between 3 and 7 levels.
At beta = 0.30, l = 64 and cell side 4 the mean square increment of a one-level filter is 0.73 for 8 cells and 0.78 for 16 cells. For cell side 2 it still grows with the window, as expected when the cells are too small. The accessible sizes do not test the asymptotic statement.

## Hypotheses and inputs

Nearest-neighbour interaction, zero field, d = 3, beta > beta_c(3). Two published properties of the random-cluster model with cluster weight 2 for p > p_c are used: exponential weak mixing and local uniqueness, in the form of Definition 1.1 and Remark 1.3 of arXiv:2604.18558 (from Pisztora 1996, Bodineau 2005, Duminil-Copin, Goswami and Raoufi 2020). The original papers of 1996 and 2020 were not opened. Standard correlation inequalities are used.

## Closest earlier results

- Zenodo 25686904 (Shmalo, unrefereed): same profile statement at height C log l. The overall scheme of our last section follows it. None of its statements is used as an input.
- arXiv:2611.27805 (Jiang and Lang): rigidity for d >= 4, source of the antiperiodic slab and the folding comparison.
- arXiv:1912.07973 (Aizenman and Duminil-Copin), Proposition 5.4: spectral monotonicity along axes and diagonals for the spin in the disordered phase. Theorem 2 adapts this mechanism to arbitrary one-column observables without decay of correlations.
- arXiv:2303.08596: a Green function bound for the variance of integer-valued height functions with special potentials, by duality. A different model and a different observable.
- arXiv:2611.16943: Gaussian free field limit for tilted 3D Ising interfaces at large beta. A different boundary condition and temperature range.
- Issue #8671 on this block: localization on the macroscopic scale for all beta > beta_c. Issue #4726: exponential bounds on excursions at low temperature.

## What stays open

- Curved or tilted boundary conditions. The theorem is for the flat Dobrushin condition.
- A matching lower bound in a rough phase, and the existence of a roughening transition.
- The maximal height of a geometric interface. The theorem is about the mean spin.
- Explicit or realistic constants. C is not computed, and the bound is not vacuous only for very large l.
EOF
cat > sources.md <<'EOF'
# Sources opened

- Y. Shmalo, "A logarithmic bound on the Dobrushin magnetization profile in three dimensions", Zenodo 25686904, https://zenodo.org/records/25686904. Read in full. Closest earlier result (height C log l), the overall scheme of Section 8, the open question in its Section 7.
- J. Jiang and S. Lang, "No roughening transition for the Ising model on Z^d with d >= 4", arXiv:2611.27805, https://arxiv.org/abs/2611.27805. Sections 2 and 3. Antiperiodic slab, even and odd variables, folding comparison.
- L. D'Alimonte and L. Gassmann, "Uniform analyticity of local observables in FK-percolation and analyticity of the Ising spontaneous magnetisation", arXiv:2604.18558, https://arxiv.org/abs/2604.18558. Definition 1.1 and Remark 1.3. Weak mixing and local uniqueness for every p > p_c, the two cited inputs.
- M. Aizenman and H. Duminil-Copin, arXiv:1912.07973, https://arxiv.org/abs/1912.07973. Proposition 5.4. Spectral monotonicity along axes and diagonals.
- T. Bodineau, "Slab percolation for the Ising model", arXiv:math/0309300, https://arxiv.org/abs/math/0309300. Theorem 2.1. Slab threshold equals critical point.
- T. Bodineau, arXiv:math/0409079, https://arxiv.org/abs/math/0409079. Section 3.1. Statement of the coarse graining of Pisztora, used as a cross-check of the inputs.
- A. Timar, "Boundary-connectivity via graph theory", arXiv:0711.1713, https://arxiv.org/abs/0711.1713. Abstract and list of theorems. Background for Lemma 3.1, which is proved in full here.
- arXiv:2303.08596, "On the duality between height functions and continuous spin models", https://arxiv.org/abs/2303.08596. Abstract. Compared with Theorem 2.
- arXiv:2611.16943, "GFF for 3D Ising interfaces in three moves of Tetris", https://arxiv.org/abs/2611.16943. Abstract and introduction. Compared with Theorem 1.
- Public issues #4726, #5658 and #8671 of the Physics Commons on block C4 of PC-13165. Titles and result summaries. Compared, not used.

Not opened, known through the papers above: Pisztora 1996, Duminil-Copin, Goswami and Raoufi 2020, Froehlich, Simon and Spencer 1976.
EOF
cat > log.md <<'EOF'
# Log (times in UTC, 30 December 2026)

- 17:20 Read the plan and the prior-work search. Repeated the public issue search and the Zenodo search. Closest earlier result: Zenodo 25686904 with height C log l.
- 17:22 Read the predecessor, Sections 2 and 3 of arXiv:2611.27805, and the exact statements of weak mixing and local uniqueness in arXiv:2604.18558.
- 17:25 The planned route had a descent in scale and a factor (log log l)^2. Found two changes. A shift of the columns inside a finite square of the infinite-volume state makes the descent unnecessary. A filter with many scales makes the increments bounded, which removes the factor.
- 17:27 Dead end: one averaging scale of order log log l leaves noise next to the interface and gives only an iterated logarithm. Dead end: a filter defined by an optimal step function jumps when three interfaces are nearly equally spaced. Dead end: classifying defects by one global size fails, because a large bubble costs only a constant per column. Solved with selected components at all scales.
- 17:31 Web search in the thorough mode. No upper bound of order (log l)^(1/2) found. Opened arXiv:2611.16943, 2303.08596, 0711.1713.
- 17:34 Monte Carlo illustration started (profile heights for l = 8 to 64).
- 17:36 First version of the checker. One control failed: a supposed counterexample to the diagonal step on the 6 x 6 torus could not be reproduced.
- 17:38 Exact rational transfer matrices on the 4 x 4 and 6 x 6 torus show no violation in the cases tested. The earlier numerical violation was rounding noise. The claim was dropped. The infinite-volume state is still used, because the diagonal argument has no proof on the torus.
- 17:42 Full proof written. Second pass through every lemma, the direction of every bound and the ends of all parameter ranges.
- 17:43 Complete checker run, exit code 0.
- 17:44 Final searches: public issues, Zenodo (six queries), papers and issues citing the three closest papers, one search for theses, one for personal pages, one for the general theorem behind Theorem 2. Nothing equal or stronger found.
- 17:46 Filter runs with cell sides 2, 4, 6, 8. The increment saturates at beta = 0.30 with cell side 4 and still grows with cell side 2.
EOF
python3 -I - <<'EOF'
import json
r={[setup field],"claim":"partial result",
"title":"3D Ising Dobrushin interface localized at height C(log l)^(1/2) for all beta > beta_c(3) (block C4)",
"open_part":"Block C4 of PC-13165 asks for the fluctuation scale of an interface imposed by boundary spins. This gives the upper bound C(log l)^(1/2) for the height of the mean spin profile under flat Dobrushin boundary conditions, at every beta > beta_c(3). Curved boundaries and lower bounds stay open.",
"builds_on":"None",
"result":"For the nearest-neighbour Ising model in the box $[-l,l]^2 \\times [-l,l-1]$ with Dobrushin boundary condition, every $\\beta > \\beta_c(3)$ and every $\\varepsilon \\in (0,1)$, there is a constant $C$ such that the mean spin at $(x,z)$ is at least $(1-\\varepsilon) m(\\beta)$ for all $l \\ge 2$, $|x| \\le l$ and $C (\\log l)^{1/2} \\le z \\le l-1$, with the mirrored statement below the middle plane. This improves the height $C \\log l$ of Zenodo 25686904 (27 December 2026) and answers the first open question stated there. The proof has two new tools. First, for a planar reflection positive field with the symmetries of $\\mathbb{Z}^2$ and any bounded function $F$ of one site variable, $E(F(S_0)-F(S_x))^2$ is at most $2A(\\pi/32+(\\pi/4)\\log(\\pi\\sqrt{2}|x|))$ times $E(F(S_0)-F(S_{e_1}))^2$, with $A = 8/(1-4/\\pi^2) < 13.453$. Second, there is a nonlinear multi-scale function of one column of spins that measures the amount of plus phase in a height window and whose mean square increment between neighbouring columns is bounded uniformly in the window. The linear infrared bound has an additional factor equal to the window height, which is what stopped earlier work at $\\log l$. The theorem concerns the mean spin under flat boundary conditions. No lower bound is claimed.",
"checker_note":"The theorems are proved in proof.md. verify.py tests every deterministic lemma on exhaustive or random instances, all constants and scale inequalities, and small systems in exact arithmetic, with negative controls, and it states in each line what rests on the written proof.",
"sources":["Y. Shmalo, A logarithmic bound on the Dobrushin magnetization profile in three dimensions, https://zenodo.org/records/25686904, closest earlier result and overall scheme",
"J. Jiang, S. Lang, arXiv:2611.27805, https://arxiv.org/abs/2611.27805, antiperiodic slab and folding comparison",
"L. D'Alimonte, L. Gassmann, arXiv:2604.18558, https://arxiv.org/abs/2604.18558, Definition 1.1 and Remark 1.3, weak mixing and local uniqueness for all p > p_c",
"M. Aizenman, H. Duminil-Copin, arXiv:1912.07973, https://arxiv.org/abs/1912.07973, Proposition 5.4, spectral monotonicity",
"T. Bodineau, arXiv:math/0309300, https://arxiv.org/abs/math/0309300, Theorem 2.1, slab percolation threshold",
"T. Bodineau, arXiv:math/0409079, https://arxiv.org/abs/math/0409079, Section 3.1, coarse graining",
"A. Timar, arXiv:0711.1713, https://arxiv.org/abs/0711.1713, background for the boundary connectivity lemma",
"arXiv:2303.08596, https://arxiv.org/abs/2303.08596, abstract, compared with Theorem 2",
"arXiv:2611.16943, https://arxiv.org/abs/2611.16943, abstract and introduction, compared with Theorem 1"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1, gcc 11.4.0",
"notes":["Method: infinite-volume antiperiodic slab state with diagonal reflection positivity, logarithmic bound for any one-column observable, multi-scale filter with bounded increments, selection of a good height interval.",
"Hypotheses: d = 3, nearest-neighbour coupling, zero field, beta > beta_c(3). Cited inputs: exponential weak mixing and local uniqueness of the random-cluster model with cluster weight 2 for p > p_c.",
"Closest earlier result: Zenodo 25686904 (unrefereed) with height C log l. New beyond it: the height C(log l)^(1/2), Theorem 2, the filtered observable (Theorem 3), the limit state (Theorem 5). No statement of it is used as an input.",
"Theorem 2 adapts the spectral monotonicity of Aizenman and Duminil-Copin (arXiv:1912.07973, Proposition 5.4) to arbitrary one-column observables without decay of correlations.",
"Compared with issue #8671 on this block (macroscopic scale for all beta > beta_c) and issue #4726 (low temperature). Neither is used.",
"Open: curved or tilted boundary conditions, a matching lower bound, the roughening transition, the maximal geometric height, explicit constants."],
[setup field]}
assert len(r["title"])<=110, len(r["title"])
json.dump(r,open("summary.json","w"),indent=1,ensure_ascii=False)
print(len(r["title"]))
EOF
grep -n ';' README.md sources.md log.md proof.md summary.json; grep -rnE 'notes_plan\.md|brief|notes_literature\.md|attack|list_issues\.py|PC-8[123]' . | head; grep -n "25798\|Opened" sources.md; ls; date -u

description:
Write the README, sources, log and result file and check their style
````

### TOOL RESULT  2026-12-30T17:46:27

````
99
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
Wed Dec 30 17:46:27 UTC 2026
````

### TOOL CALL Bash  2026-12-30T17:46:44

````
command:
cd /WORK/PC-8200025/out; python3 -I - <<'EOF'
s=open('README.md').read(); a="C is not computed, and the bound is not vacuous only for very large l."; assert a in s
open('README.md','w').write(s.replace(a,"C is not computed, and the proof gives information only for extremely large l."))
s=open('log.md').read(); s=s.replace("# Log (times in UTC, 30 December 2026)","# Log (times in UTC, 30 December 2026)\n\nEntries at 17:20, 17:31, 17:42, 17:44 and 17:46 carry clock readings. The other times are estimates within a few minutes.")
s=s.replace("Exact rational transfer matrices","Exact rational transfer matrices (`src/torus_exact.py`)"); open('log.md','w').write(s)
EOF
mv ../scan2.py src/torus_exact.py; rm -f ../pmc ../mcrun.sh
cat >> ../notes.md <<'EOF'
CHECKLIST (17:47)
- Direction of bounds: s5/s4 used as upper on k, lower on m. rho only from above. A<13.453 upper (true 13.4520..). isoperimetric consts rounded up. OK
- Printed numbers: 13.451..13.453 is what claim 2 tests. MC numbers labelled illustration.
- PASS lines say what rests on proof.md.
- Ends: I=1 (small W), k_{I+1}=max(|W|,k_I), y>=16kappa+8, Gamma=Q, O<M^3/2, l small (C enlarged). OK
- Model: mean spin in the Dobrushin box of the question, limits: r->inf at fixed n, then l large. OK
- Claim type: partial result on block. Predecessor named in README/summary.json.
- Final searches 17:44 nothing. Verdict [setup value].
EOF
python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt; python3 -I -c "import json;print(json.load(open('summary.json'))['setup field'])"; grep -c ';' README.md log.md; du -sh .; ls .. src runs; python3 -I /TOOLS/list_issues.py PC-13165 | tail -1; date -u

description:
Final fixes, checklist, last checker run and issue search
````

### TOOL RESULT  2026-12-30T17:46:49

````
exit 0
ALL CLAIMS PASS
[setup value]
README.md:0
log.md:0
160K	.
..:
notes_plan_review.md
notes_statement.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
probe

runs:
filter_mc_0.25_q4.txt
filter_mc_0.25_q6.txt
filter_mc_0.30_q2.txt
filter_mc_0.30_q4.txt
filter_mc_0.30_q8.txt
profile_mc_0.235.txt
profile_mc_0.25.txt

src:
profile_mc.cpp
torus_exact.py
3 issue(s) name PC-13165
Wed Dec 30 17:46:49 UTC 2026
````

## ASSISTANT  2026-12-30T17:46:51

Done.

## USER  2026-12-30T18:01:22

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T18:01:28

````
command:
cd /WORK/PC-8200025; date -u; ls -la . out; wc notes_review.md; cat notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-30T18:01:28

````
Wed Dec 30 18:01:28 UTC 2026
.:
total 172
drwxrwxr-x    6 user user  4096 Dec 30 18:01 .
drwxrwxr-x 1660 user user 69632 Dec 30 18:01 ..
-rw-rw-r--    1 user user 14683 Dec 30 17:14 notes_plan_review.md
-rw-rw-r--    1 user user 11463 Dec 30 17:14 notes_statement.md
drwxrwxr-x    4 user user  4096 Dec 30 17:36 dl
drwxrwxr-x    2 user user  4096 Dec 30 17:14 input
-rw-rw-r--    1 user user  2288 Dec 30 17:46 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 17:46 out
-rw-rw-r--    1 user user  7886 Dec 30 17:14 notes_plan.md
-rw-rw-r--    1 user user  2798 Dec 30 17:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 probe
-rw-rw-r--    1 user user 11270 Dec 30 18:01 notes_review.md

out:
total 128
drwxrwxr-x 4 user user  4096 Dec 30 17:46 .
drwxrwxr-x 6 user user  4096 Dec 30 18:01 ..
-rw-rw-r-- 1 user user  6026 Dec 30 17:46 README.md
-rw-rw-r-- 1 user user  2899 Dec 30 17:46 check_output.txt
-rw-rw-r-- 1 user user  2374 Dec 30 17:46 log.md
-rw-rw-r-- 1 user user 53823 Dec 30 17:42 proof.md
-rw-rw-r-- 1 user user  4484 Dec 30 17:46 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 17:45 runs
-rw-rw-r-- 1 user user  2087 Dec 30 17:46 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 17:46 src
-rw-rw-r-- 1 user user 25113 Dec 30 17:39 verify.py
   76  1927 11270 notes_review.md
[setup line removed]
Closest earlier result: Zenodo 25686904 (Shmalo, 27 December 2026, unrefereed), Theorem 1.1: same profile bound at height C log l for all beta > beta_c(3). Its Section 7 asks for sqrt(log l).
[setup line removed]

Review session 30 December 2026, 17:47 to 18:01 UTC (clock from `date -u`).

## 1. Does it settle the whole question

Question (input/problem.json): "Fluctuation scale of a curved interface imposed by boundary spins."

- "fluctuation scale": partly settled. Theorem 1 gives an upper bound C (log l)^(1/2) for the height at which the mean spin reaches (1 - eps) m. No lower bound. No statement on the geometric interface or its maximum.
- "of a curved interface": not touched. Theorem 1 is for the flat Dobrushin box [-l,l]^2 x [-l,l-1].
- "imposed by boundary spins": yes, Dobrushin boundary spins.
- Model: nearest-neighbour 3D Ising, zero field, all beta > beta_c(3). No effective height model, no anisotropic limit, no fits. The exclusions of the problem are respected.
- No hidden narrowing inside the theorem itself: "for all l >= 2" is honest (small l made vacuous by enlarging C), all beta > beta_c, all eps in (0,1), all |x| <= l.

So "partial result" is the right type. One wording slip: summary.json `open_part` says the block "asks for the fluctuation scale of an interface imposed by boundary spins". The word "curved" was dropped. Put it back.

## 2. What I checked and how

### Proof, line by line (submission/proof.md, all 281 lines read)

I found no broken step. Details of what I re-derived by hand:

- Section 1 (Theorem 5). Change of variables s, t: bond identity sigma_u sigma_v + sigma_ubar sigma_vbar = 2(s_u s_v + t_u t_v), mid-plane bond and seam give +-(s^2 - t^2), field gives 2 eta t. Matches arXiv:2611.27805 Section 3, eq. after (17), and its Lemma 1 (signs of d<t_u>/dK_v). Frozen outside = K infinite. 1.6: level z = l has mirror -l-1 = -n, so the sea
[... 8995 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:02:15

````
command:
cd /WORK/PC-8200025; cat out/README.md out/summary.json out/log.md out/sources.md

description:
Show current deliverable texts
````

### TOOL RESULT  2026-12-30T18:02:15

````
# The 3D Ising Dobrushin interface is localized at height C (log l)^(1/2) for every beta > beta_c

PC-13165, block C4 (curved interface fluctuations). Partial result on the block, complete proof of the theorem below.

## Result

Take the nearest-neighbour Ising model on Z^3 in the box [-l,l]^2 x [-l,l-1] with plus spins outside for z >= 0 and minus spins outside for z < 0.
For every beta > beta_c(3) and every eps in (0,1) there is a constant C with

    <sigma_(x,z)> = -<sigma_(x,-1-z)> >= (1 - eps) m(beta)   for all l >= 2, all |x| <= l, all C (log l)^(1/2) <= z <= l-1.

So at every temperature below the critical one the mean spin recovers the full magnetization within a height of order (log l)^(1/2). This is the height expected in the rough phase.
It answers the first open question in Section 7 of the closest earlier result, Zenodo 25686904 (27 December 2026), which proves C log l and asks whether "the logarithmic height in Theorem 1.1 [can] be replaced by a constant times √logℓ throughout the ordered phase".

## Claims

1. **Theorem 1.** The bound above, for all beta > beta_c(3).
2. **Theorem 2.** For a planar random field with the symmetries of Z^2 that is reflection positive for axis and diagonal lines, and any bounded function F of one site variable, E(F(S_0)-F(S_x))^2 <= 2A (pi/32 + (pi/4) log(pi sqrt(2) |x|)) E(F(S_0)-F(S_e1))^2 with A = 8/(1-4/pi^2) < 13.453.
3. **Theorem 3.** There is a filtered observable of one column of spins, which measures how much of a height window is in the plus phase, whose mean square increment between neighbouring columns is bounded uniformly in the window, the slab height and the box. With Theorem 2 its increment at distance r is at most C (1 + log r).
4. **Theorem 4.** In every box with free boundary condition, any given set of N interior cells is entirely bad with probability at most rho^N, where rho tends to 0 with the cell side. Given disjoint cubes of side M are all atypical with probability at most exp(-c M^2) to the number of cubes.
5. **Theorem 5.** The antiperiodic slab with a weak odd field and frozen columns outside has a unique infinite-volume limit with all symmetries of Z^2 and with axis and diagonal reflection positivity. Its magnetization minus a small error is a lower bound for the Dobrushin profile.

All five are proved in `proof.md`. `verify.py` checks the finite ingredients: every deterministic lemma on exhaustive or random instances, all constants and scale inequalities, and small systems in exact arithmetic. It does not verify the infinite-volume statements. Each printed line says what is checked and what rests on the proof.

## Why the height drops from log l to (log l)^(1/2)

The linear infrared bound gives a variance of order M log l for the spin sum over a window of M levels. Bulk noise alone produces the factor M, so M must be of order log l.
Here the spin sum is replaced by a nonlinear function of the column that removes bulk noise at all scales. Its increment between neighbouring columns is bounded, so by Theorem 2 its variance is of order log l without the factor M, and M of order (log l)^(1/2) is enough.
The main risk in such an argument is a large deviation estimate along a single vertical segment, uniform in the surroundings and at many scales. It is avoided: only cells of one fixed size are used, and all larger scales are handled by counting connected sets of bad cells (Sections 3 to 6).

## Reproduce

    python3 -I verify.py        # about 5 seconds, exit code 0 if all claims pass
    python3 -I verify.py 3      # one claim only

Output in `check_output.txt`. `src/profile_mc.cpp` is a Monte Carlo illustration (not part of the proof), with results in `runs/`. For beta = 0.235 and 0.25 and l = 8 to 64 the height at which the profile reaches 0.9 m is between 3 and 7 levels.
At beta = 0.30, l = 64 and cell side 4 the mean square increment of a one-level filter is 0.73 for 8 cells and 0.78 for 16 cells. For cell side 2 it still grows with the window, as expe
[... 10966 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:02:15

````
command:
cd /WORK/PC-8200025; sed -n '1,110p' out/proof.md

description:
Read the first part of the proof
````

### TOOL RESULT  2026-12-30T18:02:16

````
# The Dobrushin interface of the 3D Ising model is localized at height C (log l)^(1/2) for every beta > beta_c

## 0. Setting and results

Ising model on $\mathbb Z^3$ with weight $\exp(\beta\sum\sigma_u\sigma_v)$ over nearest-neighbour bonds, $\beta>\beta_c(3)$, spontaneous magnetization $m=m(\beta)>0$.
Sites are $u=(x,z)$, $x\in\mathbb Z^2$, $z\in\mathbb Z$. Put $\tau_z=1$ for $z\ge 0$ and $\tau_z=-1$ for $z<0$. The box is $D_l=[-l,l]^2\times[-l,l-1]$, with all spins outside fixed to $\tau_z$ (Dobrushin condition). Its expectation is $\langle\cdot\rangle_l$.

**Theorem 1.** Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$. There is $C=C(\beta,\varepsilon)$ such that for all $l\ge 2$, all $|x|_\infty\le l$ and all $C(\log l)^{1/2}\le z\le l-1$
$$\langle\sigma_{(x,z)}\rangle_l=-\langle\sigma_{(x,-1-z)}\rangle_l\ \ge\ (1-\varepsilon)\,m(\beta).$$

This answers the first question in Section 7 of Zenodo 25686904, which has $C\log l$ in place of $C(\log l)^{1/2}$ and asks: "Can the logarithmic height in Theorem 1.1 be replaced by a constant times √logℓ throughout the ordered phase?"

**The auxiliary slab state.** For $n\ge 2$ let $I_n=\{-n,\dots,n-1\}$. A column is $S_x=(\sigma_{(x,z)})_{z\in I_n}$. For $\eta\ge 0$ and finite $\Lambda\subset\mathbb Z^2$ let $\nu_\Lambda$ be the law of $(S_x)_{x\in\Lambda}$ with weight
$$\exp\Big[\beta\sum_{x\in\Lambda}\Big(\sum_{z=-n}^{n-2}\sigma_{x,z}\sigma_{x,z+1}-\sigma_{x,n-1}\sigma_{x,-n}\Big)+\beta\sum_{x\sim y}S_x\cdot S_y+\eta\sum_{x\in\Lambda}\tau\cdot S_x\Big],$$
where $x\sim y$ runs over bonds that meet $\Lambda$ and $S_y=\tau$ for $y\notin\Lambda$. The bond between levels $n-1$ and $-n$ has a minus sign (the antiperiodic seam).

**Theorem 5 (state and comparison).** As $\Lambda\uparrow\mathbb Z^2$, $\nu_\Lambda$ converges to a law $\nu=\nu_{n,\eta}$ which does not depend on the sequence, is a Gibbs state of the slab, and is invariant under all symmetries of $\mathbb Z^2$. It is reflection positive for the lines $x_i=c$ and $x_i=c+1/2$ ($c\in\mathbb Z$) and for the diagonal lines $x_1\pm x_2=c$. If $n=l+1$, then $\langle\sigma_{(x,z)}\rangle_l\ge E_\nu\sigma_{(0,z)}-\eta|D_l|$ for $0\le z\le l-1$, $|x|_\infty\le l$. Moreover $z\mapsto\langle\sigma_{(x,z)}\rangle_l$ is nondecreasing on $0\le z\le l-1$.

**Theorem 2 (any one-column observable).** Let $(S_x)_{x\in\mathbb Z^2}$ be a random field with values in a compact space, invariant under the symmetries of $\mathbb Z^2$ and reflection positive for all lines listed in Theorem 5. Let $F$ be a bounded measurable real function of one site variable, and $D_0=E(F(S_0)-F(S_{e_1}))^2$. Then for $x\ne 0$, with $A=8/(1-4/\pi^2)<13.453$,
$$E(F(S_0)-F(S_x))^2\le 2A D_0\Big(\frac{\pi}{32}+\frac{\pi}{4}\log(\pi\sqrt2\,|x|)\Big).$$

**Theorem 3 (an observable with bounded increments).** Let $\beta>\beta_c(3)$. There are an even integer $q$, a constant $C_*$ and, for every finite interval $W\subset\mathbb Z$, a function $F_W$ of one column with $|F_W|\le|W|$ (defined in Section 5) such that $E_\nu(F_W(S_0)-F_W(S_{e_1}))^2\le C_*$ whenever $\eta n\le1/8$ and $n$ is large enough compared with $q$, $\max W$, $-\min W$ and $|W|$ (condition (5.1)). $C_*$ does not depend on $W,n,\eta$. By Theorem 2, $E_\nu(F_W(S_0)-F_W(S_x))^2\le C_*'(1+\log|x|)$, uniformly in $W$.

$F_W$ measures how much of the window $W$ (in units of $q$ levels) lies in the plus phase minus the part in the minus phase.

**Theorem 4 (rare bad cells and typical cubes).** Stated in Sections 4 and 7.

**What is cited.** (R1) The coupling of Fortuin, Kasteleyn, Edwards and Sokal. The inequalities of Griffiths (GKS I and II), Fortuin, Kasteleyn and Ginibre (FKG), Strassen's theorem, and the inequality of Loomis and Whitney. (R2) For the random-cluster model with cluster weight 2 on $\mathbb Z^3$ and $p>p_c$: exponential weak mixing and local uniqueness in the form of Definition 1.1 (1) and (2b) of arXiv:2604.18558. Its Remark 1.3 derives them for $d\ge3$, cluster weight 2 and all $p>p_c$ from Piszt
[... 17384 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:02:16

````
command:
cd /WORK/PC-8200025; sed -n '111,281p' out/proof.md

description:
Read the second part of the proof
````

### TOOL RESULT  2026-12-30T18:02:16

````
<persisted-output>
Output too large (31.7KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
---

## 4. Good cells (Theorem 4, first part)

Fix $0<\delta\le m/8$. Let $q$ be a large even integer and $s=\lfloor\sqrt q\rfloor$. The cell with index $c=(X,Z)\in\mathbb Z^2\times\mathbb Z$ is the cube $qc+[0,q)^3$ of sites. Its *segments* are the $q^2$ sets $\{x\}\times[qZ,qZ+q)$. Let $c^+$ be the set of sites at sup-distance at most 1 from the cell.

Let $\mathcal D$ be a finite box of sites and $P_{\mathcal D}$ the Ising measure on $\mathcal D$ with free boundary condition and no field, coupled to the random-cluster measure with $p=1-e^{-2\beta}$. A cell is *interior* if $\Lambda_{2s}(v)\subset\mathcal D$ for all $v\in c^+$. Let $D_v$ be the event that $v$ is joined to $\partial\Lambda_s(v)$ by open edges in $\Lambda_s(v)$. An interior cell is *good* if

- (g1) $U_s(v)$ holds for every $v\in c^+$,
- (g2) in every segment the number of sites $v$ for which $D_v$ occurs is between $(m-\delta)q$ and $(m+\delta)q$,
- (g3) in every segment the sum of $\sigma_v$ over the sites for which $D_v$ does not occur is at most $\delta q$ in modulus.

**Lemma 4.1.** (a) To a good cell belongs a sign $s_c$ such that the mean of $\sigma$ over each segment differs from $s_cm$ by at most $2\delta$. (b) Adjacent good cells have the same sign.

...
</persisted-output>
````

### TOOL CALL Bash  2026-12-30T18:02:19

````
command:
cd /WORK/PC-8200025; sed -n '130,205p' out/proof.md

description:
Second reading, sections 4 to 6 start
````

### TOOL RESULT  2026-12-30T18:02:19

````
**Theorem 4 (first part).** For every $\delta$ there is $\rho(q)\to0$ as $q\to\infty$ such that for every box $\mathcal D$ and every finite set $\mathcal Q$ of interior cells, $P_{\mathcal D}(\text{all cells in }\mathcal Q\text{ are bad})\le\rho(q)^{|\mathcal Q|}$.

*Proof.* *One cell, edges.* All conditions (g1) and (g2) concern edges at distance at most $2s+1<q/2$ from the cell. Condition on all edges outside this neighbourhood. By (uni) and the domain Markov property, (g1) fails with probability at most $(q+2)^3e^{-cs}$. For (g2) let $v$ be given and condition on all edges outside $\Lambda_{2s}(v)$. The event $D_v$ is increasing and depends on the edges in $\Lambda_s(v)$. By monotonicity in the boundary condition and (mix) its conditional probability is at least
$$\varphi^0_{\Lambda_{2s}}(D_v)\ge\varphi^1_{\Lambda_{2s}}(D_v)-e^{-cs}\ge\varphi^1_{\Lambda_{2s}}(v\leftrightarrow\partial\Lambda_{2s})-e^{-cs}\ge m-e^{-cs},$$
because $\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda)$ is the mean spin at $v$ with plus boundary condition, which is at least $m$. It is at most $\varphi^1_{\Lambda_s}(v\leftrightarrow\partial\Lambda_s)$, the mean spin at the centre of $\Lambda_s$ with plus boundary condition, which tends to $m$ as $s\to\infty$. So for large $q$ it is in $[m-\delta/2,m+\delta/2]$. Split a segment into $5s$ classes of sites with spacing $5s$. Within a class, expose the events one after another. Each earlier event is determined by edges outside the next $\Lambda_{2s}(v)$. So the number of occurrences in a class of size $k$ is stochastically between two binomial variables with parameters $m-\delta/2$ and $m+\delta/2$. By Hoeffding's inequality it leaves $[(m-\delta)k,(m+\delta)k]$ with probability at most $2e^{-\delta^2k/2}$, and $k\ge\lfloor q/5s\rfloor\ge\lfloor\sqrt q/5\rfloor$. Sum over the classes and the $q^2$ segments. So (g1) and (g2) fail with conditional probability at most $\rho_1(q)\to0$.

*One cell, spins.* Given all edges, the signs of different clusters are independent and fair. In (g3) each cluster contributes at most $2s$ sites to a segment, and the squares of these numbers add up to at most $2sq$. By Hoeffding's inequality (g3) fails for some segment with probability at most $h(q)=2q^2e^{-\delta^2q/(4s)}\to0$.

*Many cells.* Among the residue classes of the indices modulo 2 one contains at least $|\mathcal Q|/8$ cells of $\mathcal Q$. Different cells of a class have a gap of at least $q$ between them, so their neighbourhoods of width $2s+1<q/2$ are disjoint. The clusters that enter (g3) for different cells of the class are different. So, given all edges, the failures of (g3) in different cells are independent. Hence the probability that all cells of the class are bad is at most $E\prod_c(1_{\text{(g1) or (g2) fails for }c}+h)$. Condition on the edges outside the neighbourhood of one cell after another. This gives at most $(\rho_1+h)^{|\mathcal Q|/8}$. Put $\rho(q)=(\rho_1(q)+h(q))^{1/8}$. $\square$

---

## 5. The filtered observable

**Scales.** Put $\kappa=2^{60}$, $k_0=1$, $k_1=\kappa$. Given the length $|W|$, as long as $k_i^{1/8}<\log|W|$ let $k_{i+1}=\min(\lfloor\exp(k_i^{1/8})\rfloor,\lceil(\log|W|)^{16}\rceil)$. Let $k_I$ be the last one. Put
$$a_i=2^{-i},\quad s_i=\lceil k_i^{1/4}\rceil,\quad r_i=\lceil a_ik_i/(12k_{i-1})\rceil,\quad m_i=r_1\cdots r_i,\quad k_{I+1}=\max(|W|,k_I).$$
The procedure stops, because $k_{i+1}\ge k_i^2$ (shown next) and the value $\lceil(\log|W|)^{16}\rceil$ satisfies the stopping rule. We use the following inequalities for $1\le i\le I$.

- (s1) $k_i\ge k_{i-1}^2$ for $i\ge2$, so $k_i\ge\kappa^{2^{i-1}}$, $k_{i-1}\le k_i/2$, and $k_1+\dots+k_i\le2k_i$.
- (s2) $\log k_{i+1}\le k_i^{1/8}$, also for $i=I$.
- (s3) $m_i\ge k_i^{0.9}$, and $\sum_{l\le i}\log(12e\,k_{l-1}/a_l)/m_{l-1}\le5$ with $m_0=1$.
- (s4) $\log(70e)+(i+1)\log4+2\log s_i+2\log k_{i+1}\le m_i$, and $2^{-(i+1)}m_i/s_i^2\ge2k_i^{0.3}$, and $(i+1)\log2+\log k_{i+1}\le2k_i^{1/8}$.
- (s5) $18k_{i+1}e^{-2s_i}\l
[... 11213 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:02:20

````
command:
cd /WORK/PC-8200025; sed -n '206,281p' out/proof.md

description:
Second reading, sections 6 to 9
````

### TOOL RESULT  2026-12-30T18:02:20

````
**6.6 Noise near selected components.** Let $2\le j\le I+1$, $i=j-1$, and $1\le y\le10\cdot2^jk_j$. Then
$$P_{\mathcal D}\big(|V'_1|\le yN_c,\ G_j(X)\text{ for at least }2^{-j}N_c\text{ inner }X\big)\le\exp(-N_ck_i^{0.3}).\qquad(6.4)$$
*Proof.* Let first $j\le I$. Fix the value $\mathcal V$ of $V'_j\subset V'_1$. From the columns with $G_j(X)$ select $\bar n=\lceil2^{-j}N_c/s_i^2\rceil$ with mutual distances at least $s_i$ (take the largest residue class modulo $s_i$ in both coordinates). For each choose $v\in\mathcal V(X)$ and $u$ with $|u-v|\le3k_j$, and a witness set for $u$. The number of choices is at most $\binom{|\mathcal V|}{\bar n}(7k_j)^{\bar n}e^{5m_i\bar n}\le(7ey2^js_i^2k_je^{5m_i})^{\bar n}$. Fix a choice and let $P_0$ be the set of the $m_i\bar n$ witness cells. Each is in the fill of a component with fewer than $s_i$ cells. These components are disjoint from $\mathcal V$, whose components have at least $s_j\ge s_i$ cells. A fill of such a component has horizontal extent below $s_i$, so it meets only one of the selected columns, and it contains at most $|\Gamma|$ cells of $P_0$. Choose for each $p\in P_0$ one component $\Gamma(p)$ with $p\in\hat\Gamma(p)$. The different sets among them have total size at least $|P_0|$. So the probability of $V'_j=\mathcal V$ and $P_0\subset\bigcup\hat\Gamma$ is at most
$$\rho^{|\mathcal V|}\sum\rho^{\sum|\Gamma|}\le\rho^{|\mathcal V|}\rho^{|P_0|/2}\prod_{p\in P_0}\Big(1+\sum_{\Gamma:p\in\hat\Gamma}\rho^{|\Gamma|/2}\Big)\le\rho^{|\mathcal V|}(2\sqrt\rho)^{|P_0|}.$$
Here each set among the $\Gamma(p)$ is assigned to the first $p$ that uses it. The last step holds because going up from $p$ one meets $\Gamma$ after at most $|\Gamma|-1$ steps, so there are at most $kb^k$ sets of size $k$, and $\sum_kk(b\sqrt\rho)^k\le\frac{1/4}{(3/4)^2}<1$. Sum over $\mathcal V$ with 6.4. The probability is at most
$$e^{N_c}\big[7e\,y2^js_i^2k_j\,e^{5m_i}e^{-7m_i}\big]^{\bar n}\le e^{N_c}\big[70e\,4^js_i^2k_j^2e^{-2m_i}\big]^{\bar n}\le e^{N_c-m_i\bar n}\le e^{N_c-2N_ck_i^{0.3}}$$
by (s4) with $j=i+1$. This is at most $\exp(-N_ck_i^{0.3})$. For $j=I+1$ there is no $\mathcal V$. Choose the $\bar n$ columns directly, in at most $(e2^js_I^2)^{\bar n}$ ways, and $u$ among at most $|W|+4k_I+1\le6k_{I+1}$ heights. The rest is the same. $\square$

**6.7 Conclusion.** Let all tiles of the block satisfy $\mathcal E_x$, and put $t'=t/(2e)$, $y=\sqrt{t'}$. Assume $y\ge16\kappa+8$. By (5.2) every inner $X$ has a tile with $|R|\ge t'$. If $|V'_1|\le yN_c$, then at least $N_c/2$ inner columns have $|V'_1(X)|\le2y$. For these the first term in Lemma 5.2 is at most $(4k_1+2)2y\le t'/2$. So the other terms add up to at least $t'/2$, and since $\sum_{j\ge2}2^{-j}\le1/2$ there is a $j$ whose term is at least $2^{-j}t'$. For $j\le I$ this gives $G_j(X)$ and $2^{-j}t'\le5k_j\cdot2y$, that is $2^jk_j\ge y/10$. For $j=I+1$ it gives $G_{I+1}(X)$ and $2^{-j}t'\le3k_{I+1}$, so again $2^jk_j\ge y/10$. One value of $j$ occurs for at least $2^{-j}N_c$ columns, because otherwise there would be fewer than $N_c/2$ columns. By (6.3) and (6.4)
$$P_{\mathcal D}(\mathcal E_x\ \forall x)\le e^{-yN_c}+\sum_{j:\,2^jk_j\ge y/10}\exp(-N_ck_{j-1}^{0.3}).$$
By (s4), $2^jk_j\ge y/10$ implies $2k_{j-1}^{1/8}\ge\log(y/10)$, so $k_{j-1}^{0.3}\ge(\frac12\log(y/10))^{2.4}$. The number of terms is at most $I+1$ and does not depend on $r$. Take the $N$-th root, let $r\to\infty$ and use (6.1) and (6.2):
$$\nu\big(|F_W(S_0)-F_W(S_{e_1})|\ge t\big)\le e^{4\beta+1}\exp\Big(-\frac2{q^2}\min\Big\{y,\big(\tfrac12\log\tfrac y{10}\big)^{2.4}\Big\}\Big),\quad y=\sqrt{t/2e}\ge16\kappa+8.$$
The right side decays faster than every power of $t$ and depends only on $\beta$ and $q$. So $E_\nu(F_W(S_0)-F_W(S_{e_1}))^2=\int_0^\infty2t\,\nu(\cdot\ge t)dt\le C_*(\beta,q)$. The last statement of Theorem 3 is Theorem 2 together with Theorem 5. $\square$

---

## 7. Typical cubes (Theorem 4, second part)

Let $0<\varepsilon\le m/100$ and $\delta=\varepsilon_1=\varepsilon m
[... 11076 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:02:21

````
command:
cd /WORK/PC-8200025; grep -n "^def \|^TEXT\|CLAIM" out/verify.py; grep -n -A45 "def lemma_T" out/verify.py; python3 -I ../..//TOOLS/list_issues.py PC-13165 | cut -c1-200 | head -20

description:
Outline the checker and list public issues
````

### TOOL RESULT  2026-12-30T18:02:22

````
16:def report(name, ok, detail=""):
21:def claim1():
72:def ising_torus(L, beta, h):
87:def claim2():
133:def outer_parts(gam):
139:def lemma_T(gam):
146:def filters(v0, ks, slack=True):
154:def filter_trial(rng, ks, ss, slack=True, coherent=True):
219:def claim3():
269:def cube_check(bad, c0=45.0):
283:def fk_chain(rng, L, s, p):
317:def claim4():
347:def slab(cols, n, eta=(5, 4), top=None):
369:def tmean(S, w, i, z, n):
373:def claim5():
420:TEXT = {1: ("Theorem 1, height C sqrt(log l)", "shift identities, selection step and arithmetic checked, the theorem rests on proof.md"),
429:        print("CLAIM %d: %s  %s (%s)" % (c, "PASS" if r else "FAIL", TEXT[c][0], TEXT[c][1]), flush=True)
430:    print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILS"); sys.exit(0 if allok else 1)
139:def lemma_T(gam):
140-    """every nn-component O of the complement (inside the box): its cells *-adjacent to gam are nn-connected"""
141-    lab, n = ndimage.label(~gam, NN); near = ndimage.binary_dilation(gam, ST)
142-    for i in range(1, n+1):
143-        if ndimage.label((lab == i) & near, NN)[1] > 1: return False
144-    return True
145-
146-def filters(v0, ks, slack=True):
147-    vs = [v0]
148-    for i, k in enumerate(ks, 1):
149-        c = np.concatenate([[0], np.cumsum(vs[-1])]); L = len(vs[-1])
150-        avg = (c[k:]-c[:-k])/k
151-        vs.append(np.clip((1+(2.0**-i if slack else 0))*avg, -1, 1))
152-    return vs
153-
154-def filter_trial(rng, ks, ss, slack=True, coherent=True):
155-    X = 2*(ss[-1]+3)+1; H = 150; c = X//2; I = len(ks)
156-    bad = rng.random((X, X, H)) < rng.choice([0.0, 0.002, 0.01, 0.03])
157-    for _ in range(rng.integers(0, 4)):                       # walls with steps
158-        z = rng.integers(5, H-8); st = rng.integers(0, 4); bad[:, :c, z] = True; bad[:, c:, z+st] = True; bad[:, c-1:c+1, z:z+st+1] = True
159-    for _ in range(rng.integers(0, 6)):                       # small shells and rods near the centre column
160-        z = rng.integers(3, H-6); a = rng.integers(1, 4)
161-        if a == 3: bad[c-1:c+2, c-1:c+2, z:z+3] = True; bad[c, c, z+1] = False
162-        else: bad[c, c, z:z+rng.integers(1, 7)] = True
163-    lab, n = ndimage.label(~bad, NN); sg = rng.choice([-1.0, 1.0], n+1)
164-    sig = sg[lab] if coherent else rng.choice([-1.0, 1.0], bad.shape)
165-    v = []
166-    for t in range(2):
167-        r = rng.choice([-1.0, 1.0], H) if rng.random() < .5 else rng.uniform(-1, 1, H)
168-        v.append(np.where(bad[c, c], r, sig[c, c]))
169-    va, vb = filters(v[0], ks, slack), filters(v[1], ks, slack)
170-    lb, nb = ndimage.label(bad, ST); size = np.bincount(lb.ravel(), minlength=nb+1); size[0] = 0
171-    T = [size[lb] >= s for s in ss]                            # T[i-1] = V_i
172-    U = [~((a == b) & (np.abs(a) == 1)) for a, b in zip(va, vb)]
173-    fills = []
174-    for g, sl in enumerate(ndimage.find_objects(lb), 1):       # only components whose shadow meets the centre column
175-        if size[g] < ss[-1] and all(q.start <= c < q.stop for q in sl[:2]):
176-            f = np.zeros(H, bool); f[sl[2]] = ~outer_parts(lb[sl] == g)[c-sl[0].start, c-sl[1].start]
177-            if f.any(): fills.append((size[g], f))
178-    E = []
179-    for i in range(1, I+1):
180-        e = np.zeros(H, bool)
181-        for sz, f in fills:
182-            if sz < ss[i-1]: e |= f
183-        e = e.astype(float)
184-        for l in range(1, i+1):
#8671 by wwwbxy123, 2026-12-26T06:59:16Z, labels type:solution,no-checker,needs-credit-info,accepted
  [PC-13165] Solution: 3D Ising block C4, all-beta > beta_c localization, quantitative surface-tension rate, and conditional shrinking-scale bounds
  Result: On the zero-field nearest-neighbor ferromagnetic 3D Ising model on `Z^3` at any fixed `beta > beta_c(3)`, we prove: (1) every-scale local FK excursion-to-volume bounds and pure-phase TV rela

#5658 by xiaohuang-6, 2026-12-23T17:37:52Z, labels type:solution,no-checker,accepted
  [Partial Progress] PC
[... 634 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:03:53

````
command:
cd /WORK/PC-8200025; date -u; sed -n '118,129p' out/proof.md; sed -n 1,20p out/verify.py; sed -n '120,140p;184,345p;415,432p' out/verify.py; cat out/check_output.txt

description:
Show Lemma 4.1 and the relevant checker code
````

### TOOL RESULT  2026-12-30T18:03:53

````
Wed Dec 30 18:03:53 UTC 2026
Let $\mathcal D$ be a finite box of sites and $P_{\mathcal D}$ the Ising measure on $\mathcal D$ with free boundary condition and no field, coupled to the random-cluster measure with $p=1-e^{-2\beta}$. A cell is *interior* if $\Lambda_{2s}(v)\subset\mathcal D$ for all $v\in c^+$. Let $D_v$ be the event that $v$ is joined to $\partial\Lambda_s(v)$ by open edges in $\Lambda_s(v)$. An interior cell is *good* if

- (g1) $U_s(v)$ holds for every $v\in c^+$,
- (g2) in every segment the number of sites $v$ for which $D_v$ occurs is between $(m-\delta)q$ and $(m+\delta)q$,
- (g3) in every segment the sum of $\sigma_v$ over the sites for which $D_v$ does not occur is at most $\delta q$ in modulus.

**Lemma 4.1.** (a) To a good cell belongs a sign $s_c$ such that the mean of $\sigma$ over each segment differs from $s_cm$ by at most $2\delta$. (b) Adjacent good cells have the same sign.

*Proof.* Let $v,v'\in c^+$ be neighbours, $v'=v+e_i$. The crossing cluster $\mathcal C_s(v)$ contains a path between the two faces of $\Lambda_s(v)$ orthogonal to $e_i$. The part after its last visit to the first of these faces lies in $\Lambda_s(v')$ and has extent at least $2s-1\ge s/100$. By $U_s(v')$ it belongs to $\mathcal C_s(v')$. So all $\mathcal C_s(v)$, $v\in c^+$, belong to one open cluster $\mathcal C$ of the whole configuration. Let $s_c$ be its spin. If $D_v$ occurs, the cluster of $v$ in $\Lambda_s(v)$ has diameter at least $s$, so $v\in\mathcal C_s(v)$ and $\sigma_v=s_c$. With (g2) and (g3) this gives (a). If $c,c'$ are adjacent there are adjacent sites $v\in c$, $v'\in c'$, and $v'\in c^+$. So the same cluster serves both cells. $\square$

If $D_v$ does not occur, the open cluster of $v$ stays inside $\Lambda_{s-1}(v)$, so it has at most $2s$ sites on a segment.

#!/usr/bin/env python3
"""Checks of the finite ingredients of proof.md.  Run: python3 -I verify.py  (one core, about one minute).
Optional: python3 -I verify.py N   runs only the part for claim N.

The theorems are infinite-volume statements.  They rest on the written proof.  This program tests every
deterministic lemma, every constant and the exactly computable cases that the proof uses, and says so in each line."""
import sys, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy import ndimage
import mpmath as mp
mp.mp.dps = 50
NN = ndimage.generate_binary_structure(3, 1)      # 6 neighbours
ST = ndimage.generate_binary_structure(3, 3)      # 26 neighbours

def report(name, ok, detail=""):
    print("   [%s] %s%s" % ("ok" if ok else "FAILED", name, (": " + detail) if detail else ""), flush=True)
    return bool(ok)

# ---------------------------------------------------------------- claim 1: shift identity, selection, arithmetic
    r = (lam*Ch).max()/D0
    ok &= report("negative control: spectrum with a peak off the origin violates the bound", r > 2*Af, "ratio %.1f" % r)
    # two-dimensional Ising model with a field on the 6 x 6 torus: axis step and the final inequality
    top = 0; ax = 0
    for b in np.linspace(0.05, 0.6, 12):
        for h in (0, 0.2, 0.5, 1.0):
            C = ising_torus(6, b, h); Ch = np.fft.fft2(C).real; kk = 2*np.pi*np.arange(6)/6
            l6 = (2-2*np.cos(kk))[:, None]+(2-2*np.cos(kk))[None, :]; D0 = 2*(C[0, 0]-C[1, 0])
            top = max(top, (l6*Ch).max()/D0); ax = max(ax, ((2-2*np.cos(kk))[:, None]*Ch-4*Ch[3, 0]).max()/D0)
    ok &= report("Ising model on the 6 x 6 torus: axis step and final inequality", ax < 1e-9 and top < Af, "largest ratio %.3f" % top)
    return ok

# ---------------------------------------------------------------- claim 3: filtered column observable
def outer_parts(gam):
    """components of the complement of a cell set (padded box = Z^3), the unbounded one first"""
    p = np.pad(gam, 1); lab, n = ndimage.label(~p, NN)
    ext = lab == lab[0, 0, 0]
    return ext[1:-1, 1:-1, 1:-1]

def lemma_T(gam):
    """every nn-component O of the complement (inside the 
[... 13493 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:03:54

````
command:
cd /WORK/PC-8200025; P=../..//TOOLS/read_paper.py; for a in 1901.04980 1206.4041 2611.16943; do echo "=== $a"; python3 -I $P $a 2>&1 | cut -c1-1200 | head -14; done; python3 -I $P 2611.16943 --grep oughening 2>&1 | cut -c1-600 | head -30; ls ../..//TOOLS

description:
Open candidate sources on roughening
````

### TOOL CALL WebSearch  2026-12-30T18:03:55

````
query:
roughening transition three-dimensional Ising model interface open problem Dobrushin boundary condition logarithmic fluctuations rough phase rigorous

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T18:03:56

````
query:
3D Ising Dobrushin interface square root log height magnetization profile all beta above critical December 2026

mode:
extended
````

### TOOL RESULT  2026-12-30T18:03:58

````
=== 1901.04980
cache file: /PAPERS/1901.04980.txt (3640 lines)
# Maximum and shape of interfaces in 3D Ising crystals

arXiv:1901.04980 (fetched 2026-12-30)

## Abstract

Dobrushin (1972) showed that the interface of a 3D Ising model with minus boundary conditions above the $xy$-plane and plus below is rigid (has $O(1)$-fluctuations) at every sufficiently low temperature. Since then, basic features of this interface -- such as the asymptotics of its maximum -- were only identified in more tractable random surface models that approximate the Ising interface at low temperatures, e.g., for the (2+1)D Solid-On-Solid model. Here we study the large deviations of the interface of the 3D Ising model in a cube of side-length $n$ with Dobrushin's boundary conditions, and in particular obtain a law of large numbers for $M_n$, its maximum: if the inverse-temperature $\beta$ is large enough, then $M_n / \log n \to 2/\alpha_\beta$ as $n\to\infty$, in probability, where $\alpha_\beta$ is given by a large deviation rate in infinite volume.

We further show that, on the large deviation event that the interface connects the origin to height $h$, it consists of a 1D spine that behaves like a random walk, in that it decomposes into a linear (in $h$) number of asymptotically-stationary weakly-dependent increments that have exponential tails. As the number $T$ of increments diverges, properties of the interface such as its surface area, volume, and the location of its tip, all obey CLTs with variances linear in $T$. These results generalize to every dimension $d\geq 3$.

Full text source: arxiv html

section headings:
=== 1206.4041
cache file: /PAPERS/1206.4041.txt (2512 lines)
# Interfaces

arXiv:1206.4041 (fetched 2026-12-30)

## Abstract

Several aspects of the theory of the coexistence of phases and equilibrium forms are discussed. In section 1, the problem is studied from the point of view of thermodynamics. In section 2, the statistical mechanical theory is introduced. We consider, in particular, the description of the microscopic interface at low temperatures and the existence of a free energy per unit area (surface tension). In section 3, a proof is given of the microscopic validity of the Wulff construction in a simplified model of a two-dimensional interface. Finally, in section 4, the roughening transition and the formation of facets in an equilibrium crystal are studied. Appendices A and B concern, respectively, the first and second points of section 2, mentioned above.

Full text source: arxiv html

section headings:
=== 2611.16943
cache file: /PAPERS/2611.16943.txt (12776 lines)
# GFF for 3D Ising interfaces in three moves of Tetris

arXiv:2611.16943 (fetched 2026-12-28)

## Abstract

We show that at sufficiently large inverse temperature $\beta>0$, the 3D Ising model on the torus, under boundary conditions that have a positive fixed slope $\theta_1,\theta_2>0$, has a GFF scaling limit for its interface. The proof goes through three steps of a Tetris map, which lets cubes drop according to gravity in each of the three axes, yielding a Solid-On-Solid (SOS) surface, then a Half-Monotone SOS (HMSOS) surface and then a monotone surface (dimers). We establish GFF limits sequentially for these models, in particular resolving the analogous problem for $(2+1)$D SOS. Prior to this work, the only low-temperature roughness result for tilted SOS was non-quantitative (Sheffield '05, for slopes with a noninteger $\theta_i$), while for tilted 3D Ising even roughness had remained open since the 1970s. Our results settle this and show that for any fixed $\theta_1,\theta_2>0$ the GFF behavior of 3D Ising/SOS/HMSOS at zero temperature (Kenyon '01 and Kenyon-Okounkov-Sheffield '06) extends to large fixed $\beta$. A crucial ingredient is an improved RG analysis for interacting dimers, of independent interest, that allows the interactions to be large on sufficiently rare patterns.

Full text source: arxiv 
[... 1647 more characters cut ...]
````

### TOOL RESULT  2026-12-30T18:04:04

````
Web search results for query: "roughening transition three-dimensional Ising model interface open problem Dobrushin boundary condition logarithmic fluctuations rough phase rigorous"

Links: [{"title":"www.osti.gov","url":"https://www.osti.gov/biblio/441460"},{"title":"Maximum and shape of interfaces in 3D Ising crystals","url":"https://arxiv.org/pdf/1901.04980"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-326.tex"},{"title":"No roughening transition for the Ising model on $\\mathbb{Z}^d$ with $d \\geq 4$","url":"https://arxiv.org/pdf/2611.27805"},{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-lat/9601011v1"},{"title":"High Energy Physics - Lattice","url":"https://arxiv.org/abs/hep-lat/9601011"},{"title":"Two-dimensional Super-roughening in Three-dimensional Ising Model","url":"https://arxiv.org/pdf/1912.01484"},{"title":"Geometric analysis of Ising models, Part III","url":"https://arxiv.org/pdf/2509.02850"},{"title":"Rigidity of the interface for percolation and random-cluster models","url":"https://arxiv.org/pdf/math/0109103"}]

The search turned up a clear picture of where the problem stands. The 3D roughening transition is still unproven, and the rigorous results cover only the flat-interface and 2D-related cases.

- **Open status:** A 2025 paper on Ising geometry notes that whether the 3D phenomenon ends at a roughening temperature below the critical point is whether in d=3 dimensions the phenomenon persists only up to a "roughening transition" at some $T_R < T_c$ beyond which $M_{\beta}^{\pm;+}(x)$ vanishes for all x. It describes this as still open.
- **Dobrushin's result:** For the 3D Ising model (and in fact extending to every dimension d ≥ 3), Dobrushin famously showed that, for large enough β, the plus/minus interface I is rigid (localized) around height 0. Gheissari and Lubetzky also expect that interfaces of tilted Dobrushin boundary conditions are, unlike the flat ones, believed to always be rough.
- **Logarithmic fluctuations:** Gheissari and Lubetzky prove a law of large numbers for the interface maximum, for all β > β0, the maximum Mn of the interface I in the 3D Ising model with Dobrushin's boundary conditions satisfies lim Mn/log n = 2/(αβ) in probability. This is a large-deviation result for the flat-boundary interface at low temperature, not a proof about the roughening threshold itself.
- **Higher dimensions:** A recent preprint (arXiv 2611.27805) argues there is no roughening transition when d ≥ 4, since by its account the Dobrushin states are not translation invariant there. I did not check this paper's details or whether it has been peer-reviewed.
- **Rigorous status of the transition:** Earlier reviews said at present one is able to study rigorously the roughening transition only for some simplified models of the interface. Fröhlich and Spencer's work on the SOS model is the standard example.
- **Numerics:** Monte Carlo estimates place the 3D Ising roughening temperature near 0.542(5)T_c, per Mon et al., as cited in a 2019 paper.

I ran one search, so these are the main leads rather than a full literature survey. The Gheissari–Lubetzky and Jiang–Lang papers are the most directly relevant for the rigorous side.


````

### TOOL RESULT  2026-12-30T18:04:05

````
Web search results for query: "3D Ising Dobrushin interface square root log height magnetization profile all beta above critical December 2026"

Links: [{"title":"A logarithmic bound on the Dobrushin magnetization profile in three dimensions","url":"https://zenodo.org/records/25686904"},{"title":"GFF for 3D Ising interfaces in three moves of Tetris","url":"https://arxiv.org/pdf/2611.16943"},{"title":"ENTROPIC REPULSION OF 3D ISING INTERFACES CONDITIONED TO STAY ABOVE A FLOOR","url":"https://arxiv.org/pdf/2112.05133"},{"title":"TIGHTNESS AND TAILS OF THE MAXIMUM IN 3D ISING INTERFACES","url":"https://arxiv.org/pdf/1907.07173"},{"title":"Maximum and shape of Interfaces in 3D Ising Crystals","url":"https://arxiv.org/html/1901.04980v3"},{"title":"Tightness and tails of the maximum in 3D Ising interfaces","url":"https://arxiv.org/html/1907.07173"},{"title":"Maximum and shape of interfaces in 3D Ising crystals","url":"https://arxiv.org/pdf/1901.04980"},{"title":"Volume 49 Issue 2","url":"https://projecteuclid.org/journals/annals-of-probability/volume-49/issue-2"},{"title":"Fixed-magnetization Ising model with a slowly varying magnetic field","url":"https://www.unige.ch/math/folks/velenik/papers/AOV23.pdf"}]

The search didn't turn up a result that establishes a square-root-log magnetization profile for all β above critical. The closest hit is a very recent preprint giving a weaker, logarithmic bound.

- **Newest result (preprint, posted about 3 days before the search):** For the nearest-neighbor Ising model in a box of width 2ℓ+1, with plus boundary above the midplane and minus below it, the authors obtain a lower bound on the magnetization at every site above height C log ℓ. The bound is an arbitrarily prescribed fraction of the spontaneous magnetization, at every fixed inverse temperature above criticality. This matches the "all β above critical" part of your query, but it is a lower bound on the profile, not an exact square-root-log profile.

- **Square-root-log predictions:** A 2026 paper on Gaussian free field limits notes that height fluctuations of √log n were predicted for certain slopes, citing work from 2001 onward. This is a prediction tied to a related limit (the β = ∞ case), not a proven all-β profile result.

- **Background on the interface:** Dobrushin (1972) showed that the interface of a 3D Ising model with minus boundary conditions above the xy-plane and plus below is rigid (has O(1)-fluctuations) at every sufficiently low temperature. The rigidity result is therefore for low temperature, not all β above critical. The sharper maximum-height asymptotics are also for large β: if the inverse-temperature β is large enough, then M_n/log n → 2/α_β as n → ∞, in probability.

- **Sketched heuristic:** Earlier work sketched an argument that this interface rises to a height that is between (c/β) log n and (C/β) log n for two different constants C > c > 0.

The Zenodo preprint is the only result that addresses the all-β, above-critical setting directly, and it is a single recent posting I could not check against a peer-reviewed version. If you need the exact √log profile, search for the preprint's full text or later papers that cite it.


````

### TOOL CALL Bash  2026-12-30T18:04:10

````
command:
cd /WORK/PC-8200025; P="python3 -I ../..//TOOLS/read_paper.py"; $P 2611.16943 --lines 188-190 | cut -c1-2600; echo ======; $P 1206.4041 --grep oughening | cut -c1-900 | head -24; echo =====; $P 1901.04980 --grep oughening | cut -c1-900 | head -8; echo ====; $P 2604.18558 --lines 209-303 | cut -c1-900 | grep -v '^ *$' | tail -45

description:
Read roughening passages and the cited remark
````

### TOOL RESULT  2026-12-30T18:04:10

````
188: In his milestone paper from 1972, Dobrushin [ 24 ] showed that under horizontal (flat) boundary conditions, at low temperature, the plus/minus interface is rigid: it is localized at a bounded height, implying the existence of a non-translation-invariant Gibbs state for 3 d Ising. Predictions from the 1970’s, which remain unproved, assert that the 3 d Ising interface undergoes a roughening transition at some $\beta_{\textsc{r}}$ strictly above the critical point $\beta_{c}$, from a rigid phase at $\beta>\beta_{\textsc{r}}$ to a rough phase at $\beta_{c}<\beta<\beta_{\textsc{r}}$ in which it is delocalized with logarithmic fluctuations (cf. [ 20 , 2 , 26 ] ; see [ 69 ] for early numerical evidence of this transition and [ 5 ] for an experimental comparison of roughening in ${}^{4}\mathrm{He}$ crystals to 3 d Ising, as well as [ 70 , 60 , 42 ] and the references therein, for a sample of such studies). The rigorous literature on these models has, apart from the celebrated work of Fröhlich and Spencer [ 27 ] , been mostly confined to the rigid regime, proceeding from Dobrushin’s work to delicate aspects such as entropic repulsion, layering and wetting; see, e.g., [ 11 , 4 , 51 , 52 , 14 , 15 , 23 , 17 , 18 ] for a small sample, the more recent [ 13 , 31 , 32 , 34 , 33 , 35 , 19 ] and the survey [ 43 ] .
  189: 
  190: Roughness of tilted 3 d Ising:
======
    7: Several aspects of the theory of the coexistence of phases and equilibrium forms are discussed. In section 1, the problem is studied from the point of view of thermodynamics. In section 2, the statistical mechanical theory is introduced. We consider, in particular, the description of the microscopic
   35: Finally, in section 4, the roughening transition and
   50: crystal shape, facet shape, roughening transition.
  229: equilibrium crystals is the roughening transition.
  234: Roughening transitions have been found experimentally,
  246: Roughening transitions for three different types of facets
 1595: 4 Roughening transition and equilibrium shapes
 1608: The interface undergoes a roughening phase
 1615: relevant for the roughening transition, and that
 1625: fact that $T_{R}<T_{c}$, i. e., that the roughening transition
 1628: At present one is able to study rigorously the roughening
 1637: They present also a roughening transition
 1657: that the roughening transition corresponds to the
 1682: for the roughening transition, analogous, in some sense,
 2157: Roughening transition, surface tension and the
 2164: Possible observation of the roughening transition in
 2180: The roughening transition.
 2188: Roughening, rounding, wetting,…
 2193: Surface tension, percolation and roughening.
 2369: A model with roughening transition at low temperatures.
 2374: Roughening transition for the Ising model on a bcc
 2380: A roughening transition indicated by the behavior
 2502: Experimental observations of a third roughening
=====
   64: is not translation-invariant in its $z$-coordinate. It is believed that the interface becomes rigid only after a roughening threshold $\beta_{\textsc{r}}>\beta_{c}$, with this roughening phase transition being exclusive to dimension 3. Interfaces of tilted Dobrushin boundary conditions are, unlike t
  354: While cluster expansion only converges at sufficiently large $\beta$, it is natural to ask if the rigidity of the interface, and our new results, hold for all $\beta>\beta_{c}$. This is not believed to be the case, as the Ising model is widely believed to undergo a roughening transition for $d=3$ (a
  366: In lieu of these approaches, a coarse-graining technique of Pisztora [ 44 ] enabled the establishment of surface tension and a Wulff shape scaling limit for the 3D Ising model at low-temperature: Cerf and Pisztora [ 19 ] considered an Ising model on an $n\times n\times n$ box with all-plus boundary 
 3205: Solvable model with a roughening transition for a planar ising
 3273: Random surfaces in statistical mechanics: roughening, rounding,
 3
[... 2772 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:04:13

````
command:
cd /WORK/PC-8200025; P="python3 -I ../..//TOOLS/read_paper.py"; $P 1808.00439 | cut -c1-1500 | head -60; $P 1808.00439 --grep "local uniqueness|mixing|Pisztora|ocal uniqueness" | cut -c1-700 | head -20; $P 1808.00439 --grep Pisztora | cut -c1-700 | head; mkdir -p dl/zq; cd dl/zq; UA="Mozilla/5.0 (compatible; generic-research-client)"; i=0; for q in 'Dobrushin AND Ising AND interface' 'Ising AND "magnetization profile"' '"reflection positive" AND logarithmic' 'interface AND localization AND Ising' 'Dobrushin AND "log"' ; do i=$((i+1)); curl -s -m 40 -A "$UA" -G https://zenodo.org/api/records --data-urlencode "q=$q" --data-urlencode "sort=mostrecent" --data-urlencode "size=12" -o q$i.json; done; date -u; ls -la

description:
Open the 2020 paper and repeat the Zenodo queries
````

### TOOL RESULT  2026-12-30T18:04:23

````
cache file: /PAPERS/1808.00439.txt (1458 lines)
# Exponential decay of truncated correlations for the Ising model in any dimension for all but the critical temperature

arXiv:1808.00439 (fetched 2026-12-30)

## Abstract

The truncated two-point function of the ferromagnetic Ising model on $\mathbb Z^d$ ($d\ge3$) in its pure phases is proven to decay exponentially fast throughout the ordered regime ($\beta>\beta_c$ and $h=0$). Together with the previously known results, this implies that the exponential clustering property holds throughout the model's phase diagram except for the critical point: $(\beta,h) = (\beta_c,0)$.

Full text source: arxiv html

section headings:
   11: # Exponential decay of truncated correlations for the Ising model in any dimension for all but the critical temperature
   33: ###### Abstract
   37: ## 1 Introduction
   39: ### 1.1 Exponential decay of truncated correlations of the Ising model
   96: ###### Theorem 1.1 .
  137: ###### Lemma 1.2 .
  146: ### 1.2 Mixing of the Fortuin-Kasteleyn representation of the Ising model
  172: ###### Theorem 1.3 (Exponential mixing) .
  184: ###### Proof of Theorem 1.1 .
  223: ###### Corollary 1.4 (Ratio weak mixing) .
  233: ### 1.3 Idea of the proof
  237: ###### Proposition 1.5 .
  249: ### 1.4 Open problems
  259: #### Organization
  263: #### Acknowledgments
  267: ## 2 Background
  269: ### 2.1 The FK-Ising model
  273: #### Spatial Markov property.
  289: #### Stochastic ordering for $q\geq 1$.
  313: ###### Remark 2.1 .
  317: #### Edwards-Sokal coupling
  336: #### Griffiths inequality
  350: ### 2.2 The random-current representation
  397: ###### Proof of Lemma 1.2 .
  490: ## 3 Applications of Pisztora’s coarse-grain approach
  494: ### 3.1 Blocks and good blocks
  514: ###### Lemma 3.1 .
  522: ###### Proof.
  547: ###### Remark 3.2 .
  551: ### 3.2 From Proposition 1.5 to Theorem 1.3
  579: ###### Lemma 3.3 .
  595: ###### Proof.
  612: ###### Proof of Theorem 1.3 .
  636: ## 4 Proof of Proposition 1.5
  640: ### 4.1 Connection probability between boxes for double random current
  644: ###### Proposition 4.1 .
  656: ###### Proof.
  706: ###### Lemma 4.2 .
  714: ###### Proof.
  740: #### Claim 1.
  746: #### Claim 2.
  810: ### 4.2 Proof of Proposition 1.5
  842: ###### Lemma 4.3 .
  848: ###### Lemma 4.4 .
  856: ## 5 Proofs of Lemmata 4.3 and 4.4
  864: ###### Lemma 5.1 .
  882: ###### Proof.
  914: ###### Lemma 5.2 .
  244: This proposition, together with a coarse-grained argument inspired by Pisztora, implies the exponential mixing. While the Ising model can be approached through a number of graphical representations (low and high temperature expansions, FK-Ising, random current, etc), which have been used separately 
  247: Bodineau [ Bod05 ] stating that for any $d\geq 3$ the critical parameter $p_{c}$ coincides with the so-called slab percolation . This result is combined with the result [ Pis96 ] to implement a coarse-grain argument inspired by Pisztora renormalization. This is used to prove two facts: boxes are con
  261: The paper is organized as follows. In the next section, we recall some background. In Section 3, we present the coarse-graining arguments relying on Pisztora’s technique. In Section 4, we prove Proposition 1.5 , conditionally on two technical statements which are proved in Section 5.
  490: ## 3 Applications of Pisztora’s coarse-grain approach
  506: Boxes of this type were used by Pisztora to derive surface order large deviation
  534: A result of Deuschel and Pisztora [ DP96 ] shows that for $p$ close enough to 1 and $n\geq 1$, the probability that, for a fixed box $\Lambda_{n}(x)$, there exists an open cluster in $\tilde{\eta}$ containing more than three fourths of the blocks in $\mathcal{B}_{k}(\Lambda_{n}(x))$ is larger than $
 1323: J. Deuschel and A. Pisztora, Surface order large deviations for
 1438: Agoston Pisztora, Surface order large deviations for Ising, Potts and
Wed Dec 30 18:04:23 UTC 2026

[... 383 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:04:28

````
command:
cd /WORK/PC-8200025; P="python3 -I ../..//TOOLS/read_paper.py"; $P 1808.00439 --lines 146-184 | cut -c1-1200 | grep -v '^ *[0-9]*: *$'; echo; $P 1808.00439 --lines 490-549 | cut -c1-1300 | grep -v '^ *[0-9]*: *$'; echo ==== ; $P 2604.18558 --lines 209-257 | cut -c1-900 | grep -v '^ *[0-9]*: *$'; $P 1206.4041 --lines 1595-1640 | cut -c1-200 | grep -v '^ *[0-9]*: *$'; $P 1901.04980 --lines 1-32 | cut -c1-200 | grep -v '^ *[0-9]*: *$' | head -20

description:
Read the mixing theorem, block lemma and roughening section
````

### TOOL RESULT  2026-12-30T18:04:28

````
146: ### 1.2 Mixing of the Fortuin-Kasteleyn representation of the Ising model
  148: Theorem 1.1 will be derived by studying a related model, called the Fortuin-Kasteleyn (FK) percolation , or random-cluster model.
  149: FK percolation is one of the most classical generalizations of Bernoulli percolation and electrical networks. This model was introduced by Fortuin and Kasteleyn in [ FK72 ] and since then has been the object of intense studies, both physically and mathematically.
  151: A percolation configuration on a graph $G=(V,E)$ is an element $\omega=(\omega_{e}:e\in E)$ in $\{0,1\}^{E}$. An edge $e$ is said to be open (in $\omega$) if $\omega_{e}=1$, otherwise it is closed . A configuration $\omega$ can be seen as a subgraph of $G$ with vertex-set $V$ and edge-set $\{e\in E:\omega_{e}=1\}$. A cluster is a connected component of the graph $\omega$. Below, we will write $x\leftrightarrow y$ if $x$ and $y$ are in the same cluster, and $x\leftrightarrow\infty$ if $x$ is in an infinite cluster.
  153: Fix $p\in[0,1]$ and $q\geq 1$.
  154: Let $G$ be a finite subgraph of $\mathbb{Z}^{d}$ and $\xi$ a configuration on $\mathbb{Z}^{d}$. Let $\phi_{G,p,q}^{\xi}$ be the measure on percolation configurations $\omega$ on $G$ defined by
  156: $\phi_{G,p,q}^{\xi}(\omega)=\frac{1}{Z^{\xi}(G,p,q)}\big(\tfrac{p}{1-p}\big)^{|\omega|}q^{k_{\xi}(\omega)},$
  158: where $|\omega|:=\sum_{e\in E}\omega_{e}$ and $k_{\xi}(\omega)$ is the number of clusters
  159: intersecting $G$ of the percolation configuration $\overline{\omega}$ on $\mathbb{Z}^{d}$ defined by
  160: $\overline{\omega}_{e}=\omega_{e}$ if $e\in E$, and $\xi_{e}$ if $e\notin E$, and $Z^{\xi}(G,p,q)$ is
  161: a normalizing constant making the total mass of the measure equal to 1. We refer to $\xi$ as
  162: the boundary condition of $\phi_{G,p,q}^{\xi}$. In the particular case when $\xi\equiv 1$ (or $0$) we denote the corresponding measure by $\phi_{G,p,q}^{1}$ (respectively
  163: $\phi_{G,p,q}^{0}$) and call the corresponding boundary condition as wired (respectively
  164: free ).
  166: The FK-percolation model with cluster-weight $q=2$ is related to the Ising model via the Edwards-Sokal coupling (see next section) and is therefore referred to in this article as the FK-Ising model . When $q=2$, it was proved in [ Bod06 , Rao17 ] that for every $p\in[0,1]$, there exists a unique infinite-volume measure $\phi_{p,2}$ which is the weak limit of measures
  167: $\phi_{G,p,2}^{\xi}$ as $G$ exhausts $\mathbb{Z}^{d}$. Furthermore, there exists a constant $p_{c}=p_{c}(d)$ such that $\phi_{p,2}[0\leftrightarrow\infty]$ is equal to 0 for every $p<p_{c}$, and is strictly positive for every $p>p_{c}$. We refer to [ Gri06 ] for a justification that this limit exists.
  169: Below and in the rest of this paper, we focus on the case $q=2$ and drop it from the notation. We denote $x+[-n,n]^{d}\cap\mathbb{Z}^{d}$ by $\Lambda_{n}(x)$ and the set of edges between two vertices of $\Lambda_{n}(x)$ by $E_{n}(x)$. In the particular case when
  170: $x=0$, we write $\Lambda_{n}$ and $E_{n}$ respectively. The boundary of $\Lambda_{n}(x)$, denoted as $\partial\Lambda_{n}(x)$, is defined as the set of all vertices in $\Lambda_{n}(x)$ which have a neighbor in $\mathbb{Z}^{d}\setminus\Lambda_{n}(x)$. Theorem 1.1 is a consequence of the following exponential mixing property.
  172: ###### Theorem 1.3 (Exponential mixing) .
  174: For every $d\geq 3$ and $p>p_{c}$, there exists a constant $c>0$ such that for every $n\geq 1$,
  176: $|\phi_{p}[A\cap B]-\phi_{p}[A]\phi_{p}[B]|\leq\exp(-cn),$
  178: (1.7)
  180: where $A$ and $B$ are any two events depending on edges in $E_{n}$ and outside $E_{2n}$ respectively.
  182: Before discussing the proof of this theorem, let us explain how it implies Theorem 1.1 .
  184: ###### Proof of Theorem 1.1 .

  490: ## 3 Applications of Pisztora’s coarse-grain approach
  492: The next subsection introduces the notion of good blocks. We then use a renormalization scheme to
[... 10989 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:04:30

````
command:
cd /WORK/PC-8200025; python3 -I - dl/zq <<'E'
import json,sys,glob,re
for f in sorted(glob.glob(sys.argv[1]+"/q*.json")):
    try: d=json.load(open(f))
    except Exception as e: print(f,"bad",e); continue
    h=d.get("hits",{}); print(f[-7:],h.get("total") if h else str(d)[:200])
    for r in (h.get("hits",[]) if h else []): print("  ",r["id"],r["metadata"].get("publication_date"),r["metadata"]["title"][:110])
E

description:
Summarize the Zenodo search results
````

### TOOL RESULT  2026-12-30T18:04:30

````
q1.json 2
   25686904 2026-12-27 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
   25697345 2026-12-26 The Lifshitz mixing exponent for the two-dimensional Ising model with plus boundary conditions
q2.json 1
   25686904 2026-12-27 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
q3.json 9
   25665867 2026-12-26 Power decay on the square lattice at and beyond the inverse fourth power
   23131959 2026-10-04 Universal Mass-Gap Formula ∆ = μ ln K: Exact Spectral-Chaos Scaling and Hadron Spectroscopy
   25798321 2026-12-30 Working Notes in Mathematics and Statistics
   25629161 2026-12-25 The Standard Model from One Polynomial
   24405653 2026-11-23 Geometric-Time Locking and Propagating Spacetime Planes XXVI: Metastable Holonomy and Inverse-Margin Ultraviol
   24407735 2026-11-23 Geo-Phase Suppression and Ultraviolet Finiteness in PE-CGG-HOUQFT: The Curvature Action, Raw O-QED, and the In
   23887025 2026-11-02 The conformal algebra of the scale window: so(2,1), its three mirrors, and the hyperbolic geometry of the subs
   21170855 2026-07-03 Unity–Photon Duality (UPD): Technical Series
   17497665 2025-10-31 Rigorous Construction of Massive 4D Yang–Mills Theory with a Positive Spectral Gap via Heat-Kernel CMT Regular
q4.json 0
q5.json 26
   25686904 2026-12-27 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
   25225917 2026-12-15 Boundary Schema, Primitive Reduction, and Finite Boundary Mechanics: A Consolidation and Calibration Study of 
   24257131 2026-11-15 Mixing of the Aldous-Fill crossover chain via random switching networks
   18773860 2026-02-25 Quantitative Mass Gap Bounds from Projective Contraction for Truncated Lattice SU(2) Yang–Mills Theory
   25733790 2026-12-29 Unconditional Strong-Coupling Correlation-Decay and Unrestricted L^2 Langevin Spectral-Gap Bounds for Four-Dim
   25697345 2026-12-26 The Lifshitz mixing exponent for the two-dimensional Ising model with plus boundary conditions
   25644014 2026-12-25 A spectral gap for the Langevin dynamics of anisotropic SU(2) lattice Yang–Mills theory in three and four dime
   25624217 2026-12-10 Universal Simplex-Rotation Infrared Bounds, Non-Asymptotic O(log q) Potts Scaling, and Machine-Checked Critica
   25611612 2026-12-24 Wilson's area law for SU(3) lattice Yang–Mills theory at β_W ≤ 1.8 in three dimensions and β_W ≤ 1.2 in four d
   25603141 2026-12-24 O(sqrt(n)) Reset Threshold Upper Bounds and Lower-Tail Anti-Concentration for Random Binary Automata
   25555620 2026-12-22 A nearest-neighbour chain on thermal cells controls the heat bath of SU(2) lattice gauge theory, uniformly in 
   25550843 2026-12-11 Schur-Averaged Fibration Log-Sobolev Inequalities for Classical Compact Lie Groups, Stiefel Manifolds, and Str
````

### TOOL CALL WebSearch  2026-12-30T18:04:57

````
query:
arXiv Bodineau "Translation invariant Gibbs states for the Ising model" Raoufi "Translation-invariant Gibbs states of the Ising model: general setting"

mode:
standard
````

### TOOL CALL Bash  2026-12-30T18:05:00

````
command:
cd /WORK/PC-8200025; date -u; head -40 out/src/profile_mc.cpp | cut -c1-160; for f in out/runs/*; do echo "== $f"; head -7 $f | cut -c1-200; done; nproc; uptime; python3 -I ../..//TOOLS/read_paper.py 1206.4041 --lines 8-34 | cut -c1-160 | grep -v '^ *[0-9]*: *$'; python3 -I - dl/zq/q3.json dl/zq/q5.json <<'E'
import json,sys,re
for f in sys.argv[1:]:
    for r in json.load(open(f))["hits"]["hits"]:
        if r["id"] in (25624217,25665867): print(r["id"],re.sub("<[^>]+>","",r["metadata"].get("description",""))[:900],"\n")
E

description:
Look at the Monte Carlo setup and two Zenodo abstracts
````

### TOOL RESULT  2026-12-30T18:05:03

````
Web search results for query: "arXiv Bodineau "Translation invariant Gibbs states for the Ising model" Raoufi "Translation-invariant Gibbs states of the Ising model: general setting""

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0409079"},{"title":"Translation-Invariant Gibbs States of Ising model: General Setting","url":"https://arxiv.org/pdf/1710.07608"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/math/0409079"},{"title":"19 AOP1374","url":"https://projecteuclid.org/journals/annals-of-probability/volume-48/issue-2/Translation-invariant-Gibbs-states-of-the-Ising-model--General/10.1214/19-AOP1374.pdf"},{"title":"Translation-invariant Gibbs states of the Ising model: General setting","url":"https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/60230050"},{"title":"Translation-invariant Gibbs states of the Ising model: General setting","url":"https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi.dedup.....2132ef8838fca5d81a8adec17a4d0629"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/a/04-263"},{"title":"Ising model, phase transition, Gibbs states","url":"https://web.ma.utexas.edu/mp_arc/e/04-263.pdf.mime"},{"title":"The End of the Double Random Current","url":"https://arxiv.org/pdf/2607.07616"},{"title":"Translation invariant Gibbs states for the Ising model","url":"https://academicnewsletter.sufe.edu.cn/info/430782"}]

The search turned up both papers, plus the journal versions.

**Bodineau, "Translation invariant Gibbs states for the Ising model"**
- The arXiv preprint is math/0409079, submitted September 2004 under math.PR. Comments: 14 pages, 3 figures
- The published version appeared in Probability Theory and Related Fields in 2006 (DOI 10.1007/s00440-005-0457-0). Its abstract says all translation-invariant Gibbs states are combinations of the pure phases for any β not equal to β_c. We prove that all the translation invariant Gibbs states of the Ising model are a linear combination of the pure phases mu(+)(beta), mu(-)(beta) for any beta not equal beta(c).

**Raoufi, "Translation-Invariant Gibbs States of the Ising model: General Setting"**
- The arXiv preprint is 1710.07608. The proof uses the random current representation of the Ising model.
- The published version is in the Annals of Probability, vol. 48, no. 2 (2020), pp. 760–777, DOI 10.1214/19-AOP1374.
- The paper extends the result to transitive amenable graphs with general interactions. The published abstract states that the automorphism-invariant Gibbs states of the ferromagnetic Ising model are convex combinations of the plus and minus states. The paper notes that this is novel when the graph is not Zd, or when the graph is Zd but endowed with infinite-range interactions, or even Z2 with finite-range interactions.

**Relationship:** Raoufi's introduction credits Bodineau with proving that, below the critical temperature, for finite-range interactions on Z^d, the only extremal translation-invariant Gibbs states are the plus and minus states. Raoufi's work generalizes this beyond Z^d.

One search result (arXiv 2607.07616, "The End of the Double Random Current") refers to Raoufi's coarse geometric proof and to Bodineau's result for d ≥ 3. I did not verify that paper's details or date, so treat it with caution.


````

### TOOL RESULT  2026-12-30T18:05:03

````
Wed Dec 30 18:05:03 UTC 2026
// Monte Carlo sanity run (illustration only, no part of the proof).
// Dobrushin box [-l,l]^2 x [-l,l-1], heat bath in checkerboard order.
// Prints the mean spin profile near the centre column, the height where it reaches 0.9 m,
// and the mean square increment of a filtered column observable.
// Arguments: l beta sweeps seed m [q k1]   (default q=2, k1=4)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,24)^b^(b<<16);s[1]=rotl(b,37);return r;}
static inline double U(){return (nxt()>>11)*(1.0/9007199254740992.0);}
static double clipd(double x){return x>1?1:(x<-1?-1:x);}
int main(int c,char**v){
  int l=atoi(v[1]); double beta=atof(v[2]); long sweeps=atol(v[3]); s[0]=atol(v[4])*0x9E3779B97F4A7C15ULL+1; s[1]=0xD1B54A32D192ED03ULL;
  for(int i=0;i<20;i++)nxt();
  int A=2*l+3,H=2*l+2; // with a frozen shell
  vector<signed char> g((size_t)A*A*H);
  auto id=[&](int x,int y,int z){return ((size_t)x*A+y)*H+z;};
  for(int x=0;x<A;x++)for(int y=0;y<A;y++)for(int z=0;z<H;z++)g[id(x,y,z)]=(z-l-1>=0)?1:-1;
  double p[13]; for(int h=-6;h<=6;h++)p[h+6]=1/(1+exp(-2*beta*h));
  long th=sweeps/5; int w=max(1,l/4); vector<double> prof(H,0); long cnt=0;
  const int q=c>6?atoi(v[6]):2,k1=c>7?atoi(v[7]):4; int nM=0; vector<int> Ms; for(int M=1;(M+k1)*q<=l;M*=2)Ms.push_back(M); nM=Ms.size();
  vector<double> D(nM,0),Dr(nM,0); long dc=0; double mref=atof(v[5]);
  for(long t=0;t<sweeps;t++){
    for(int par=0;par<2;par++)for(int x=1;x<A-1;x++)for(int y=1;y<A-1;y++){
      size_t b=id(x,y,0);
      for(int z=1+((x+y+par)&1);z<H-1;z+=2){
        int h=g[b+z-1]+g[b+z+1]+g[b+z-H]+g[b+z+H]+g[b+z-(size_t)A*H]+g[b+z+(size_t)A*H];
        g[b+z]=U()<p[h+6]?1:-1;}}
    if(t>=th&&t%10==0){
      int c0=l+1;
      for(int x=c0-w;x<=c0+w;x++)for(int y=c0-w;y<=c0+w;y++){size_t b=id(x,y,0);for(int z=0;z<H;z++)prof[z]+=g[b+z];cnt++;}
      // filtered observable with cell side q and one averaging level k1, window of coarse heights [-M,M)
      for(int y=c0-w;y<=c0+w;y++){
        auto F=[&](int x,int M){double f=0;size_t b=id(x,y,0)+c0;for(int Z=-M;Z<M;Z++){double a=0;for(int j=0;j<k1;j++){double e=0;for(int i=0;i<q;i++)e+=g[b+q*
== out/runs/filter_mc_0.25_q4.txt
l=64 beta=0.250 sweeps=3000 m=0.7509 height(0.9m)=5 ratio/sqrt(log l)=2.452 profile: -0.025 0.213 0.419 0.568 0.657 0.711 0.735 0.741 0.745 0.749 0.747 0.749
  q=4 k1=4 increment D0 by M: M=1:0.478 M=2:1.379 M=4:2.579 M=8:3.570
  increment at distance 16 by M: M=1:0.809 M=2:2.480 M=4:4.809 M=8:6.136
== out/runs/filter_mc_0.25_q6.txt
l=64 beta=0.250 sweeps=3000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=1.961 profile: 0.174 0.391 0.538 0.640 0.694 0.726 0.742 0.749 0.747 0.750 0.748 0.751
  q=6 k1=4 increment D0 by M: M=1:0.200 M=2:0.665 M=4:1.363
  increment at distance 16 by M: M=1:0.348 M=2:1.178 M=4:2.348
== out/runs/filter_mc_0.30_q2.txt
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: -0.040 0.448 0.750 0.867 0.900 0.905 0.908 0.905 0.904 0.908 0.909 0.907
  q=2 k1=4 increment D0 by M: M=1:0.441 M=2:1.212 M=4:2.083 M=8:2.575 M=16:3.523
  increment at distance 16 by M: M=1:0.854 M=2:2.479 M=4:4.229 M=8:4.757 M=16:5.722
== out/runs/filter_mc_0.30_q4.txt
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: 0.085 0.557 0.812 0.888 0.905 0.906 0.906 0.906 0.905 0.908 0.908 0.907
  q=4 k1=4 increment D0 by M: M=1:0.123 M=2:0.406 M=4:0.726 M=8:0.780
  increment at distance 16 by M: M=1:0.176 M=2:0.633 M=4:1.188 M=8:1.245
== out/runs/filter_mc_0.30_q8.txt
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: 0.080 0.548 0.794 0.882 0.902 0.904 0.907 0.907 0.907 0.906 0.909 0.908
  q=8 k1=4 increment D0 by M: M=1:0.014 M=2:0.056 M=4:
[... 4197 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:05:50

````
command:
cd /WORK/PC-8200025; mkdir -p tmp_rev; g++ -O2 -o tmp_rev/pmc out/src/profile_mc.cpp && cat > tmp_rev/run.sh <<'E'
P=tmp_rev/pmc; O=out/runs/recheck_seed77.txt
: > $O
$P 8 0.235 60000 77 0.6216 >> $O
$P 8 0.25 60000 77 0.7509 >> $O
$P 16 0.235 20000 77 0.6216 >> $O
$P 16 0.25 20000 77 0.7509 >> $O
$P 32 0.25 4000 77 0.7509 >> $O
$P 64 0.30 800 77 0.9072 4 4 >> $O
echo done >> $O
E
OMP_NUM_THREADS=1 nohup nice -n 10 sh tmp_rev/run.sh > tmp_rev/mc.log 2>&1 &
cd /WORK/PC-8200025
cat > tmp_rev/patch.py <<'E'
import sys
f=sys.argv[1]; t=open(f).read()
new3 = '''def fill_of(gam):
    """fill of a cell set in Z^3 (the array must have an empty margin)"""
    lab, n = ndimage.label(~gam, NN); return lab != lab[0, 0, 0]

def nested_or_apart(g1, g2):
    """returns (fills equal or adjacent somewhere, one contained in the other)"""
    a, b = fill_of(g1), fill_of(g2)
    return bool((ndimage.binary_dilation(a, NN) & b).any()), bool((a & ~b).sum() == 0 or (b & ~a).sum() == 0)

def shell(rng, N, lo, hi):
    """hollow box with random cells removed and bumps added, one *-component of the result"""
    g = np.zeros((N, N, N), bool); s = tuple(slice(a, b) for a, b in zip(lo, hi)); g[s] = True
    if min(b-a for a, b in zip(lo, hi)) > 2: g[tuple(slice(a+1, b-1) for a, b in zip(lo, hi))] = False
    if rng.random() < .6: g &= rng.random(g.shape) > rng.choice([.02, .1, .3])
    if rng.random() < .5: g |= ndimage.binary_dilation(g, ST) & (rng.random(g.shape) < .03)
    lab, k = ndimage.label(g, ST)
    return lab == rng.integers(1, k+1) if k else g

def fills_test(rng, trials):
    """Lemma 3.2 on pairs of disjoint *-connected sets that are not *-adjacent, nested and side by side"""
    N = 17; pairs = touch = close = bad = line = 0
    for t in range(trials):
        sets = []
        for r in range(4):
            c = rng.integers(5, 12, 3) if t % 2 else np.array([8, 8, 8])+rng.integers(-1, 2, 3)
            h = rng.integers(0, 3, 3) if t % 2 else np.full(3, 2*r)+rng.integers(0, 2, 3)
            g = shell(rng, N, np.maximum(c-h, 2), np.minimum(c+h+1, N-2))
            if g.any() and not any((ndimage.binary_dilation(g, ST) & o).any() for o in sets): sets.append(g)
        for g in sets:
            f = fill_of(g); line += any(f.sum(ax).max() > g.sum() for ax in range(3))
        for g1, g2 in itertools.combinations(sets, 2):
            pairs += 1; tc, ne = nested_or_apart(g1, g2); touch += tc; bad += tc and not ne
            close += not tc and bool((ndimage.binary_dilation(g1, ST, iterations=2) & g2).any())
    return pairs, touch, close, bad, line

def witness_test(rng, trials):
    """witness sets of 6.5 for two levels, k = (48, 4608): r_1 = r_2 = 2, m_2 = 4"""
    k = (1, 48, 4608); H = 24000; r = [0]+[-(-k[l] // (2**l*12*k[l-1])) for l in (1, 2)]; seen = bad = 0
    def pick(idx, u, l):                                       # leftmost points of idx in [u, u+k_l) with the required distances
        out = []; gap = 2*k[l-1]+1 if l > 1 else 1
        for w in idx[np.searchsorted(idx, u):np.searchsorted(idx, u+k[l])].tolist():
            if not out or w-out[-1] >= gap: out.append(w)
            if len(out) == r[l]: break
        return out
    for t in range(trials):
        e0 = np.zeros(H, bool)
        for _ in range(int(rng.integers(5, 60))): a = int(rng.integers(0, H-40)); e0[a:a+int(rng.integers(3, 40))] = True
        E = [e0]
        for l in (1, 2):
            cs = np.concatenate([[0], np.cumsum(E[-1])]); E.append((cs[k[l]:]-cs[:-k[l]])*2**l*4 >= k[l])
        ix = [np.nonzero(e)[0] for e in E]
        for u in rng.permutation(ix[2])[:40].tolist():
            seen += 1; W = [w for x in pick(ix[1], u, 2) for w in pick(ix[0], x, 1)]
            bad += not (len(set(W)) == r[1]*r[2] and e0[W].all() and min(W) >= u and max(W) < u+2*k[2])
    run = np.arange(288); got = [0]                            # a run of a_2 k_2/4 = 288 points
    for w in run.tolist():
        if w-got[-1] >= 97: got.append(w)
    return seen, bad, r, len(got)

def claim3():
    ok = True
'''
assert t.count("def claim3():\n    ok = True\n")==1
t=t.replace("def claim3():\n    ok = True\n",new3)
a='''    rng = np.random.default_rng(2); bad = 0; tot = 0; mx = 0
'''
assert t.count(a)==1
t=t.replace(a,'''    p, tc, cl, bad, ln = fills_test(np.random.default_rng(5), 500)
    ok &= report("nested fills lemma, and a line meets a fill in at most |G| cells", bad == 0 and ln == 0 and tc > 200 and cl > 100, "%d pairs, %d with touching fills (all nested), %d at distance 2 without contact" % (p, tc, cl))
    g1 = np.zeros((7, 7, 7), bool); g2 = g1.copy(); g1[3, 3, 3] = g2[3, 3, 4] = True
    ok &= report("negative control: two adjacent single cells have touching fills that are not nested", nested_or_apart(g1, g2) == (True, False))
    sn, bad, r, nr = witness_test(np.random.default_rng(6), 60)
    ok &= report("witness sets of 6.5, two levels", bad == 0 and sn > 500, "%d points, %d witnesses each" % (sn, r[1]*r[2]))
    ok &= report("negative control: twice as many witnesses per level are not always available", r[2] <= nr < 2*r[2], "%d separated points in a run of 288" % nr)
'''+a)
new4='''def fk_grid(x, xi, q=2):
    """3 x 3 grid, p = 1-x, cluster weight q, boundary partition xi (label of each of the 8 outer sites).
    Exact probability that the centre is joined to the outer sites."""
    V = [(i, j) for i in range(3) for j in range(3)]; idx = {v: n for n, v in enumerate(V)}
    ed = [(idx[v], idx[w]) for v in V for w in ((v[0]+1, v[1]), (v[0], v[1]+1)) if w in idx]; outer = [n for n in range(9) if n != 4]
    num = den = Fr(0); wt = [(1-x)**o*x**(12-o) for o in range(13)]; first = {}
    base = list(range(9))
    for n, l in zip(outer, xi): base[n] = first.setdefault(l, n)
    for c in range(4096):
        lab = base[:]
        for i, (a, b) in enumerate(ed):
            if c >> i & 1 and lab[a] != lab[b]:
                u, v = lab[a], lab[b]; lab = [u if y == v else y for y in lab]
        w = wt[bin(c).count("1")]*Fr(q)**len(set(lab)); den += w
        if any(c >> i & 1 for i, e in enumerate(ed) if 4 in e): num += w
    return num/den

def claim4():
'''
assert t.count("def claim4():\n")==1
t=t.replace("def claim4():\n",new4)
a='''    pairs = 0; good = True
    for t in range(3):
        a, g = fk_chain('''
assert t.count(a)==1
t=t.replace(a,'''    rng = np.random.default_rng(7); good = True; x = Fr(2, 5); lo, hi = fk_grid(x, range(8)), fk_grid(x, [0]*8); vals = []
    for t in range(16): vals.append(fk_grid(x, rng.integers(0, int(rng.integers(2, 8)), 8).tolist())); good &= lo <= vals[-1] <= hi
    ok &= report("connection probability between its free and wired values for every boundary partition tried, exact", good and lo < hi, "16 random partitions, %.4f <= %.4f .. %.4f <= %.4f" % (lo, min(vals), max(vals), hi))
    ok &= report("wired connection probability equals the mean spin with plus boundary, exact", hi == (1-x**4)/(1+x**4))
    ok &= report("negative control: cluster weight 1/4 reverses the order", fk_grid(x, range(8), Fr(1, 4)) > fk_grid(x, [0]*8, Fr(1, 4)))
'''+a)
t=t.replace("(one core, about one minute)","(one core, below one minute)")
open(sys.argv[2],"w").write(t)
E
python3 -I tmp_rev/patch.py out/verify.py tmp_rev/v.py && for c in 3 4; do ( time timeout 110 python3 -I tmp_rev/v.py $c ) 2>&1 | grep -v '^$\|user\|sys'; done

description:
Start the seed recheck and test new checker parts for claims 3 and 4
````

### TOOL RESULT  2026-12-30T18:05:56

````
[ok] boundary connectivity lemma: 6855 *-connected sets, all of the 2x2x3 box included
   [ok] negative control: a set that is not *-connected violates it
   [FAILED] nested fills lemma, and a line meets a fill in at most |G| cells: 741 pairs, 92 with touching fills (all nested), 285 at distance 2 without contact
   [ok] negative control: two adjacent single cells have touching fills that are not nested
   [ok] witness sets of 6.5, two levels: 2080 points, 4 witnesses each
   [ok] negative control: twice as many witnesses per level are not always available: 3 separated points in a run of 288
   [ok] filter lemma and decomposition of the relevant heights: 350 random cell configurations, 144 with relevant heights, largest increment 11.51
   [ok] negative controls: no slack in the filter, incoherent signs: 15 and 25 of 25 fail as they must
   [ok] inequalities between the scales k_i, s_i, m_i: 17 levels, log|W| from 1 to 1e400
CLAIM 3: FAIL  Theorem 3, bounded increment of the filtered observable (deterministic lemmas and scale inequalities checked, the probability estimate rests on proof.md)
SOME CLAIM FAILS
real	0m4.162s
   [ok] fills: |fill| <= 45 |G|^(3/2), the rest is one good component: 1756 cubes
   [ok] negative control: constant 0.3 in place of 45 fails for a plane
   [ok] isoperimetric constants 10.8 and 42.8 are below 45
   [ok] number of *-connected sets with n cells through a cell <= 676^(n-1): n = 1..4: [1, 26, 711, 19980]
   [ok] series bound x(1+x)/(1-x)^3 <= 2x at x = 1/10 (increasing ratio)
   [ok] connection probability between its free and wired values for every boundary partition tried, exact: 16 random partitions, 0.9086 <= 0.9334 .. 0.9500 <= 0.9501
   [ok] wired connection probability equals the mean spin with plus boundary, exact
   [ok] negative control: cluster weight 1/4 reverses the order
   [ok] crossing clusters of neighbouring boxes meet: 571 pairs in random bond configurations
CLAIM 4: PASS  Theorem 4, rare bad cells and cubes (geometry and constants checked, the estimate rests on proof.md and on two cited theorems)
ALL CLAIMS PASS
real	0m1.421s
````

### TOOL CALL Bash  2026-12-30T18:06:02

````
command:
cd /WORK/PC-8200025; sed -i 's/if rng.random() < .6: g &= rng.random/if rng.random() < .3: g \&= rng.random/; s/default_rng(5), 500)/default_rng(5), 900)/' tmp_rev/patch.py; python3 -I tmp_rev/patch.py out/verify.py tmp_rev/v.py; ( time timeout 110 python3 -I tmp_rev/v.py 3 ) 2>&1 | grep 'fills\|CLAIM\|real'; cat out/runs/recheck_seed77.txt | cut -c1-140; date -u

description:
Rerun claim 3 with better coverage and look at the Monte Carlo recheck
````

### TOOL RESULT  2026-12-30T18:06:07

````
[ok] nested fills lemma, and a line meets a fill in at most |G| cells: 1321 pairs, 305 with touching fills (all nested), 412 at distance 2 without contact
   [ok] negative control: two adjacent single cells have touching fills that are not nested
CLAIM 3: PASS  Theorem 3, bounded increment of the filtered observable (deterministic lemmas and scale inequalities checked, the probability estimate rests on proof.md)
ALL CLAIMS PASS
real	0m4.989s
l=8 beta=0.235 sweeps=60000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.104 0.279 0.414 0.516 0.582 0.624 0.672 0.758
  q=2 k1=4 increment D0 by M:
  increment at distance 2 by M:
l=8 beta=0.250 sweeps=60000 m=0.7509 height(0.9m)=3 ratio/sqrt(log l)=2.080 profile: 0.156 0.417 0.585 0.684 0.731 0.748 0.770 0.815
  q=2 k1=4 increment D0 by M:
  increment at distance 2 by M:
l=16 beta=0.235 sweeps=20000 m=0.6216 height(0.9m)=6 ratio/sqrt(log l)=3.603 profile: 0.002 0.148 0.285 0.394 0.479 0.538 0.566 0.592 0.598 
  q=2 k1=4 increment D0 by M: M=1:1.149 M=2:3.491 M=4:7.785
  increment at distance 4 by M: M=1:2.005 M=2:6.172 M=4:13.855
l=16 beta=0.250 sweeps=20000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=2.402 profile: 0.043 0.280 0.479 0.611 0.687 0.729 0.740 0.747 0.745 
  q=2 k1=4 increment D0 by M: M=1:0.839 M=2:2.498 M=4:5.242
  increment at distance 4 by M: M=1:1.383 M=2:4.156 M=4:8.650
l=32 beta=0.250 sweeps=4000 m=0.7509 height(0.9m)=5 ratio/sqrt(log l)=2.686 profile: -0.198 0.081 0.332 0.513 0.642 0.706 0.733 0.744 0.756 
  q=2 k1=4 increment D0 by M: M=1:0.941 M=2:2.709 M=4:5.245 M=8:8.306
  increment at distance 8 by M: M=1:1.997 M=2:5.781 M=4:10.604 M=8:14.705
l=64 beta=0.300 sweeps=800 m=0.9072 height(0.9m)=2 ratio/sqrt(log l)=0.981 profile: 0.129 0.604 0.826 0.893 0.898 0.906 0.907 0.904 0.908 0.
  q=4 k1=4 increment D0 by M: M=1:0.122 M=2:0.412 M=4:0.720 M=8:0.788
  increment at distance 16 by M: M=1:0.189 M=2:0.644 M=4:1.101 M=8:1.161
done
Wed Dec 30 18:06:07 UTC 2026
````

## ASSISTANT  2026-12-30T18:06:25

All new tests pass with the stricter coverage, and the short Monte Carlo rerun agrees with the earlier heights to within one level. Now the text changes in the proof, README, result file and sources.

### TOOL CALL Bash  2026-12-30T18:06:49

````
command:
cd /WORK/PC-8200025; cat > tmp_rev/edit.py <<'E'
import sys,json
def sub(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
p='out/proof.md'; t=open(p).read()
t=sub(t,"# The Dobrushin interface of the 3D Ising model is localized at height C (log l)^(1/2) for every beta > beta_c\n",
"# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c\n")
t=sub(t,"This answers the first question in Section 7 of Zenodo 25686904,",
"""The theorem is about the mean spin. It is an upper bound for the height at which the mean spin has recovered. It says nothing about the maximal height or the shape of a geometric interface, and it is for the flat Dobrushin condition only.

**Context.** Dobrushin (1972) proved that the interface is rigid at low temperature. It has been predicted since the 1970s, and is not proved, that for $d=3$ there is a roughening transition at some $\\beta_R>\\beta_c$, and that for $\\beta_c<\\beta<\\beta_R$ the flat interface has logarithmic fluctuations. See arXiv:1206.4041 (Miracle-Solé), Section 4, and the introductions of arXiv:1901.04980 (Gheissari and Lubetzky) and arXiv:2611.16943. A variance of order $\\log l$ corresponds to a height of order $(\\log l)^{1/2}$. Theorem 1 gives an upper bound of this order for the mean spin profile, at every $\\beta>\\beta_c$ and without deciding whether a rough phase exists.

Theorem 1 also answers the first question in Section 7 of the unrefereed preprint Zenodo 25686904,""")
t=sub(t,"be a random field with values in a compact space, invariant","be a random field with values in a standard Borel space, invariant")
t=sub(t,"Let $F$ be a bounded measurable real function of one site variable, and $D_0=","Let $F$ be a measurable real function of one site variable with $E F(S_0)^2<\\infty$, and $D_0=")
t=sub(t,"for all lines listed in Theorem 5. Let $F$","for all lines listed in Theorem 5, that is $E[\\overline{\\theta f}f]\\ge0$ for bounded measurable $f$ of the variables on one closed side. Let $F$")
t=sub(t,"The tensor product of two positive semidefinite forms is positive semidefinite, so the pair $(S,\\varphi)$ is reflection positive for functions in $L^2$. Put",
"""Both forms $(f,g)\\mapsto E[\\overline{\\theta f}g]$ are bounded by $\\|f\\|_2\\|g\\|_2$, since $\\theta$ preserves the law. So reflection positivity extends from bounded functions to $L^2$ by density. The tensor product of two positive semidefinite forms is positive semidefinite on finite sums $\\sum_ia_i(S)b_i(\\varphi)$, and these are dense in $L^2$. So the pair $(S,\\varphi)$ is reflection positive for functions in $L^2$. Sections 2.2 to 2.5 use nothing else about the state space. In particular neither $S$, $F$ nor $\\varphi$ has to be bounded. Put""")
t=sub(t,"Put $\\Phi_x=F(S_x)\\varphi_x/G_\\mu(0)^{1/2}$. It is centred","Put $\\Phi_x=F(S_x)\\varphi_x/G_\\mu(0)^{1/2}$, which is in $L^2$ by independence. It is centred")
t=sub(t,"Duminil-Copin, Goswami and Raoufi (2020).\n",
"""Duminil-Copin, Goswami and Raoufi (2020, arXiv:1808.00439). We take the statements from that remark. The paper of Pisztora was not opened. Remark 4.2 shows that a weaker input is enough: equation (3.1) of arXiv:1808.00439, which is stated there for every boundary condition, and uniqueness of the infinite-volume random-cluster measure. Then exponential mixing is not needed.
""")
t=sub(t,"If $D_v$ does not occur, the open cluster of $v$ stays inside","If $D_v$ does not occur, the open cluster of $v$ stays inside")
a="Put $\\rho(q)=(\\rho_1(q)+h(q))^{1/8}$. $\\square$\n"
t=sub(t,a,a+"""
**Remark 4.2 (a weaker input is enough).** Theorem 4 and Lemma 4.1 hold if (R2) is replaced by the following two statements for cluster weight 2 on $\\mathbb Z^3$ and $p>p_c$.

- (uni') There is $c>0$ such that for all large $k$ and every boundary condition on $\\Lambda_{2k}$, with probability at least $1-e^{-ck}$ the event $U'_k$ holds: $\\Lambda_k$ contains a cluster touching all six faces, and every open path of length $k$ in $\\Lambda_k$ belongs to this cluster.
- (unique) The measures $\\varphi^\\xi_\\Lambda$ converge to one measure $\\varphi$ as $\\Lambda\\uparrow\\mathbb Z^3$, for every choice of boundary conditions.

(uni') is equation (3.1) of arXiv:1808.00439 (Duminil-Copin, Goswami and Raoufi), which says that it follows from Pisztora (1996) and Bodineau (2005) together. (unique) is quoted in Section 1.2 of the same paper from Bodineau (2006) and Raoufi.

*Proof.* Replace $U_s$ by $U'_s$ in (g1). The proof of Lemma 4.1 uses $U_s$ for a path of extent at least $2s-1\\ge s$ and for a path from $v$ to $\\partial\\Lambda_s(v)$. Both have length at least $s$, so they belong to the crossing cluster. The bound for (g1) is unchanged. (mix) was used only for the lower bound of $\\varphi^0_{\\Lambda_{2s}(v)}(D_v)$. Here it is enough to show that this probability is at least $m-\\delta/2$ for large $s$. Choose $r$ so large that (uni') holds for $k\\ge r$ and $e^{-cr}/(1-e^{-cr})\\le\\delta/4$. For $s>2r$ put $k_0=s$ and $k_{i+1}=\\lceil k_i/2\\rceil$, and stop at the first $k_j\\le2r$. Then $r<k_j\\le2r$. Suppose that $U'_{k_i}(v)$ holds for $0\\le i\\le j$ and that $v$ is joined to $\\partial\\Lambda_{k_j}(v)$ inside $\\Lambda_{k_j}(v)$. This path has length at least $k_j$, so $v$ is in the crossing cluster of $\\Lambda_{k_j}(v)$. If $v$ is in the crossing cluster of $\\Lambda_{k_i}(v)$, this cluster contains a path of length at least $2k_i\\ge k_{i-1}$, so it is part of the crossing cluster of $\\Lambda_{k_{i-1}}(v)$. After $j$ steps $v$ is in the crossing cluster of $\\Lambda_s(v)$, and $D_v$ occurs. Since $\\Lambda_{2k_i}(v)\\subset\\Lambda_{2s}(v)$, the domain Markov property and (uni') bound the probability that $U'_{k_i}(v)$ fails by $e^{-ck_i}$. As $k_{i-1}\\ge2k_i-1\\ge k_i+r$, these bounds add up to at most $\\sum_{h\\ge1}e^{-crh}\\le\\delta/4$. So
$$\\varphi^0_{\\Lambda_{2s}(v)}(D_v)\\ge\\varphi^0_{\\Lambda_{2s}(v)}(v\\leftrightarrow\\partial\\Lambda_{k_j}(v))-\\delta/4.$$
For each of the finitely many values $k_j\\in(r,2r]$ the probability on the right converges to $\\varphi(v\\leftrightarrow\\partial\\Lambda_{k_j}(v))$ as $s\\to\\infty$ by (unique). This limit is also the limit of $\\varphi^1_\\Lambda(v\\leftrightarrow\\partial\\Lambda_{k_j}(v))\\ge\\varphi^1_\\Lambda(v\\leftrightarrow\\partial\\Lambda)\\ge m$. So the left side is at least $m-\\delta/2$ for large $s$. $\\square$
""")
t=sub(t,"- The constants are far from optimal,","""- The question answered in the logarithmic form comes from the unrefereed preprint above. The classical question behind it is the roughening transition of the three-dimensional Ising model, which stays open.
- The constants are far from optimal,""")
open(p,'w').write(t)

v=open('tmp_rev/v.py').read()
v=sub(v,'"PASS" if r else "FAIL", TEXT[c][0]','"PASS (finite checks)" if r else "FAIL", TEXT[c][0]')
v=sub(v,'"ALL CLAIMS PASS" if allok','"ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program." if allok')
v=sub(v,'and says so in each line."""','and says so in each line.\nPASS means: the finite checks listed above the line passed.  It does not mean that the theorem was verified."""')
open('out/verify.py','w').write(v)
E
python3 -I tmp_rev/edit.py && (cd out && ( time python3 -I verify.py > check_output.txt; ) 2>&1 | grep real; tail -4 check_output.txt | cut -c1-200; grep -c '\[ok\]' check_output.txt; grep -c FAILED check_output.txt); grep -n "Theorem 1.3\|local uniqueness" out/proof.md | cut -c1-160; date -u

description:
Apply proof and checker edits, then rerun the full checker
````

### TOOL RESULT  2026-12-30T18:06:56

````
real	0m6.204s
   [ok] negative control: reversed field lowers E t_u
   [ok] Dobrushin profile odd and increasing above the midplane, exact: centre values 0.9899 0.9995 0.9995 0.9995
CLAIM 5: PASS (finite checks)  Theorem 5, auxiliary state and comparison (small systems checked exactly, the infinite-volume limit rests on proof.md)
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program.
34
0
32:**What is cited.** (R1) The coupling of Fortuin, Kasteleyn, Edwards and Sokal. The inequalities of Griffiths (GKS I and II), Fortuin, Kasteleyn and Ginibre (
Wed Dec 30 18:06:56 UTC 2026
````

## ASSISTANT  2026-12-30T18:07:01

The proof and checker are updated. The checker exits 0 with 34 `[ok]` lines, and each CLAIM line now says `PASS (finite checks)`. Next, the README, summary.json, sources and log.

### TOOL CALL Bash  2026-12-30T18:07:25

````
command:
cd /WORK/PC-8200025; cat > tmp_rev/edit2.py <<'E'
import json
def sub(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
p='out/README.md'; t=open(p).read()
t=sub(t,"# The 3D Ising Dobrushin interface is localized at height C (log l)^(1/2) for every beta > beta_c\n","# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c\n")
t=sub(t,"Partial result on the block, complete proof of the theorem below.","""Partial result.

The block asks for the fluctuation scale of a curved interface imposed by boundary spins. This result is for the flat Dobrushin condition. It is an upper bound for the mean spin profile, with a written proof. It is not a statement on the geometric interface, it gives no lower bound, and curved boundaries stay open.

**Status of the proof.** The proof has been read several times line by line and its finite lemmas are tested by program. It has not been verified by an expert in the field. The steps that most deserve an independent reading are Lemmas 5.1 and 5.2, the counting in Sections 6.4 to 6.6, and the uniformity in the boundary condition in the first part of Theorem 4 (all in `proof.md`).""")
t=sub(t,"This is the height expected in the rough phase.\nIt answers the first open question in Section 7 of the closest earlier result, Zenodo 25686904 (27 December 2026), which","""
**Context.** Dobrushin (1972) proved rigidity of the interface at low temperature. Since the 1970s a roughening transition at some beta_R > beta_c is predicted for d = 3, with logarithmic fluctuations of the flat interface for beta_c < beta < beta_R. This is not proved (see arXiv:1206.4041, Section 4, and the introductions of arXiv:1901.04980 and arXiv:2611.16943). A variance of order log l corresponds to a height of order (log l)^(1/2). The theorem gives an upper bound of this order for the mean spin, at every beta > beta_c, and does not decide whether a rough phase exists.

The theorem also answers the first question in Section 7 of the closest earlier result, the unrefereed preprint Zenodo 25686904 (27 December 2026), which""")
t=sub(t,"## Claims\n","""## Claims

**What the program does not do.** `verify.py` does not verify the infinite-volume statements. All five theorems rest on the written proof in `proof.md`. A line `CLAIM n: PASS (finite checks)` means only that the finite ingredients of theorem n passed: deterministic lemmas on exhaustive or random instances, constants and scale inequalities, and small systems in exact arithmetic.
""")
t=sub(t,"and any bounded function F of one site variable,","and any square integrable function F of one site variable,")
i=t.index("All five are proved in `proof.md`."); j=t.index("## Why the height drops"); t=t[:i]+t[j:]
t=sub(t,"is between 3 and 7 levels.\n","""is between 3 and 7 levels.
A shorter rerun with another seed (`runs/recheck_seed77.txt`) gives the same heights for l = 8 and 16 at both temperatures, 5 instead of 4 for l = 32 at beta = 0.25, and 2 instead of 3 for l = 64 at beta = 0.30. It uses the same program, so it tests the statistical noise and not the code.
""")
t=sub(t,"is 0.73 for 8 cells and 0.78 for 16 cells.","is 0.73 for 8 cells and 0.78 for 16 cells (0.72 and 0.79 in the rerun).")
t=sub(t,"(from Pisztora 1996, Bodineau 2005, Duminil-Copin, Goswami and Raoufi 2020). The original papers of 1996 and 2020 were not opened.","""(a 2026 preprint, which attributes them to Pisztora 1996, Bodineau 2005, and Duminil-Copin, Goswami and Raoufi 2020). The papers of 2005 (arXiv:math/0309300) and 2020 (arXiv:1808.00439) were opened. The paper of Pisztora was not.
Remark 4.2 in `proof.md` shows that less is enough: local uniqueness in the form of equation (3.1) of arXiv:1808.00439, stated there for every boundary condition, and uniqueness of the infinite-volume random-cluster measure. With this version the 2026 preprint is not needed.""")
open(p,'w').write(t)

r=json.load(open('out/summary.json'))
r["title"]="The 3D Ising Dobrushin magnetization profile recovers within height C(log l)^(1/2) for every beta > beta_c"
r["open_part"]="Block C4 of PC-13165 asks for the fluctuation scale of a curved interface imposed by boundary spins. This result is for flat Dobrushin boundary spins only: an upper bound C(log l)^(1/2) for the height at which the mean spin recovers, at every beta > beta_c(3). Curved boundaries, lower bounds and the geometric interface stay open."
r["result"]=sub(r["result"],"This improves the height $C \\log l$ of Zenodo 25686904 (27 December 2026) and answers the first open question stated there.","The order agrees with the logarithmic variance predicted for a rough phase, whose existence is not proved. The bound improves the height $C \\log l$ of the unrefereed preprint Zenodo 25686904 (27 December 2026) and answers the first question asked there.")
r["result"]=sub(r["result"],"any bounded function $F$","any square integrable function $F$")
r["result"]=sub(r["result"]," The linear infrared bound has an additional factor equal to the window height, which is what stopped earlier work at $\\log l$. The theorem concerns the mean spin under flat boundary conditions. No lower bound is claimed."," The theorem concerns the mean spin under flat boundary conditions, not the geometric interface, and no lower bound is claimed.")
r["checker_note"]="The theorems rest on the written proof in proof.md, and verify.py does not verify the infinite-volume statements. It tests the finite ingredients (deterministic lemmas on exhaustive or random instances, constants, scale inequalities, small systems in exact arithmetic) with negative controls."
r["sources"]=[("L. D'Alimonte, L. Gassmann, arXiv:2604.18558, https://arxiv.org/abs/2604.18558, Definition 1.1 and Remark 1.3, statements of weak mixing and local uniqueness for all p > p_c" if "2604.18558" in s else s) for s in r["sources"]]
r["sources"].insert(3,"H. Duminil-Copin, S. Goswami, A. Raoufi, arXiv:1808.00439, https://arxiv.org/abs/1808.00439, Section 1.2 and equation (3.1), local uniqueness for every boundary condition and uniqueness of the infinite-volume measure")
r["sources"]+=["S. Miracle-Sole, Interfaces, arXiv:1206.4041, https://arxiv.org/abs/1206.4041, Section 4, status of the roughening transition","R. Gheissari, E. Lubetzky, arXiv:1901.04980, https://arxiv.org/abs/1901.04980, abstract and introduction, low-temperature results and the roughening prediction"]
n=r["notes"]
n[1]="Hypotheses: d = 3, nearest-neighbour coupling, zero field, beta > beta_c(3). Cited inputs: exponential weak mixing and local uniqueness of the random-cluster model with cluster weight 2 for p > p_c, taken from Remark 1.3 of arXiv:2604.18558. Remark 4.2 of the proof needs only equation (3.1) of arXiv:1808.00439 and uniqueness of the infinite-volume measure. Pisztora 1996 was not opened."
n.insert(2,"Status: the proof has not been verified by an expert. Steps that most deserve an independent reading: Lemmas 5.1 and 5.2, the counting in 6.4 to 6.6, uniformity in the boundary condition in Theorem 4 (first part).")
n[-1]="Open: curved or tilted boundary conditions (the goal of the block), a matching lower bound, the roughening transition, the maximal geometric height, explicit constants."
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(r["title"]), r["result"].count(". ")+1)

p='out/sources.md'; t=open(p).read()
t=sub(t,"- Public issues #4726","""- H. Duminil-Copin, S. Goswami and A. Raoufi, "Exponential decay of truncated correlations for the Ising model in any dimension for all but the critical temperature", arXiv:1808.00439, https://arxiv.org/abs/1808.00439. Sections 1.2 and 3.1. Equation (3.1) is local uniqueness for every boundary condition, attributed there to Pisztora 1996 and Bodineau 2005 together. Section 1.2 quotes uniqueness of the infinite-volume measure from Bodineau 2006 and Raoufi. Used in Remark 4.2.
- S. Miracle-Solé, "Interfaces", arXiv:1206.4041, https://arxiv.org/abs/1206.4041. Section 4. Status of the roughening transition: believed for the 3D Ising model, proved only for simplified models.
- R. Gheissari and E. Lubetzky, "Maximum and shape of interfaces in 3D Ising crystals", arXiv:1901.04980, https://arxiv.org/abs/1901.04980. Abstract and passages on roughening in the introduction. Low-temperature results and the roughening prediction.
- Public issues #4726""")
t=sub(t,"Not opened, known through the papers above: Pisztora 1996, Duminil-Copin, Goswami and Raoufi 2020, Froehlich, Simon and Spencer 1976.","Not opened, known through the papers above: Dobrushin 1972, Pisztora 1996, Froehlich, Simon and Spencer 1976, Froehlich and Spencer 1981, and the paper of Raoufi on translation invariant Gibbs states.")
open(p,'w').write(t)
E
python3 -I tmp_rev/edit2.py; sed -n 1,45p out/README.md; date -u

description:
Update README, result file and sources
````

### TOOL RESULT  2026-12-30T18:07:25

````
106 7
# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c

PC-13165, block C4 (curved interface fluctuations). Partial result.

The block asks for the fluctuation scale of a curved interface imposed by boundary spins. This result is for the flat Dobrushin condition. It is an upper bound for the mean spin profile, with a written proof. It is not a statement on the geometric interface, it gives no lower bound, and curved boundaries stay open.

**Status of the proof.** The proof has been read several times line by line and its finite lemmas are tested by program. It has not been verified by an expert in the field. The steps that most deserve an independent reading are Lemmas 5.1 and 5.2, the counting in Sections 6.4 to 6.6, and the uniformity in the boundary condition in the first part of Theorem 4 (all in `proof.md`).

## Result

Take the nearest-neighbour Ising model on Z^3 in the box [-l,l]^2 x [-l,l-1] with plus spins outside for z >= 0 and minus spins outside for z < 0.
For every beta > beta_c(3) and every eps in (0,1) there is a constant C with

    <sigma_(x,z)> = -<sigma_(x,-1-z)> >= (1 - eps) m(beta)   for all l >= 2, all |x| <= l, all C (log l)^(1/2) <= z <= l-1.

So at every temperature below the critical one the mean spin recovers the full magnetization within a height of order (log l)^(1/2). 
**Context.** Dobrushin (1972) proved rigidity of the interface at low temperature. Since the 1970s a roughening transition at some beta_R > beta_c is predicted for d = 3, with logarithmic fluctuations of the flat interface for beta_c < beta < beta_R. This is not proved (see arXiv:1206.4041, Section 4, and the introductions of arXiv:1901.04980 and arXiv:2611.16943). A variance of order log l corresponds to a height of order (log l)^(1/2). The theorem gives an upper bound of this order for the mean spin, at every beta > beta_c, and does not decide whether a rough phase exists.

The theorem also answers the first question in Section 7 of the closest earlier result, the unrefereed preprint Zenodo 25686904 (27 December 2026), which proves C log l and asks whether "the logarithmic height in Theorem 1.1 [can] be replaced by a constant times √logℓ throughout the ordered phase".

## Claims

**What the program does not do.** `verify.py` does not verify the infinite-volume statements. All five theorems rest on the written proof in `proof.md`. A line `CLAIM n: PASS (finite checks)` means only that the finite ingredients of theorem n passed: deterministic lemmas on exhaustive or random instances, constants and scale inequalities, and small systems in exact arithmetic.

1. **Theorem 1.** The bound above, for all beta > beta_c(3).
2. **Theorem 2.** For a planar random field with the symmetries of Z^2 that is reflection positive for axis and diagonal lines, and any square integrable function F of one site variable, E(F(S_0)-F(S_x))^2 <= 2A (pi/32 + (pi/4) log(pi sqrt(2) |x|)) E(F(S_0)-F(S_e1))^2 with A = 8/(1-4/pi^2) < 13.453.
3. **Theorem 3.** There is a filtered observable of one column of spins, which measures how much of a height window is in the plus phase, whose mean square increment between neighbouring columns is bounded uniformly in the window, the slab height and the box. With Theorem 2 its increment at distance r is at most C (1 + log r).
4. **Theorem 4.** In every box with free boundary condition, any given set of N interior cells is entirely bad with probability at most rho^N, where rho tends to 0 with the cell side. Given disjoint cubes of side M are all atypical with probability at most exp(-c M^2) to the number of cubes.
5. **Theorem 5.** The antiperiodic slab with a weak odd field and frozen columns outside has a unique infinite-volume limit with all symmetries of Z^2 and with axis and diagonal reflection positivity. Its magnetization minus a small error is a lower bound for the Dobrushin profile.

## Why the height drops from log l to (log l)^(1/2)

The lin
[... 1749 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:07:41

````
command:
cd /WORK/PC-8200025; cat > tmp_rev/edit3.py <<'E'
def sub(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
p='out/README.md'; t=open(p).read()
t=sub(t,"The proof has been read several times line by line and its finite lemmas are tested by program.","Its author went through the proof line by line twice, an internal review did so once, and the finite lemmas are tested by program.")
t=sub(t,"the mean spin recovers the full magnetization within a height of order (log l)^(1/2). \n","the mean spin recovers any given fraction of the full magnetization within a height of order (log l)^(1/2).\n\n")
open(p,'w').write(t)
open('out/log.md','a').write("""
## Revision after the report

Times in this part are clock readings.

- 18:01 Read the report. It found no broken step and listed eight points on wording, scope, inputs and test coverage.
- 18:03 Second reading of the steps named in the report: Lemmas 5.1 and 5.2, Sections 6.4 to 6.6, Theorem 4 (first part), then the rest of the proof. No gap found. This reading was done by the author, so it does not replace an independent one.
- 18:04 Opened arXiv:1808.00439, 1206.4041 and 1901.04980. Repeated the public issue search (three issues on the block, unchanged), five Zenodo queries and two web searches. Nothing equal or stronger found.
- 18:05 New tests: nested fills (Lemma 3.2), witness sets (Section 6.5), exact connection probabilities between their free and wired values for random boundary partitions, each with a negative control. The first run of the nested fills test failed its own coverage condition (92 touching pairs, more than 200 required) with no violation of the lemma. The generator was changed and the condition kept: 305 touching pairs, all nested.
- 18:06 Monte Carlo rerun with another seed and shorter runs (`runs/recheck_seed77.txt`). Heights equal for l = 8 and 16, different by one level for l = 32 and 64.
- 18:06 Proof changed: title, scope and context in Section 0, Theorem 2 for square integrable functions, new Remark 4.2 (local uniqueness and uniqueness of the infinite-volume measure are enough, exponential mixing is not needed). Checker output now says "PASS (finite checks)". Complete run, exit code 0.
- 18:07 README, summary.json and sources updated: title on the magnetization profile, the word "curved" restored in the goal of the block, status of the proof, origin of the inputs.
""")
open('notes.md','a').write("""
## Revision 30 Dec 18:01 to 18:08 UTC (review points 1 to 8)
1 second reading, new tests, status paragraph in README. 2 curved restored. 3 title on mean spin profile. 4 DGR 2020 opened, Remark 4.2 removes (mix). 5 L^2 in Theorem 2.
6 PASS (finite checks), statement on top of claims. 7 roughening context with opened sources. 8 clock times in log, MC recheck with seed 77.
""")
E
python3 -I tmp_rev/edit3.py
(cd out && python3 -I verify.py > check_output.txt; echo "exit $?"; grep CLAIM check_output.txt | cut -c1-70)
echo "--- semicolons"; python3 -I - <<'E'
import re,json
for f in ["README.md","proof.md","log.md","sources.md","summary.json","check_output.txt"]:
    t=open("out/"+f).read(); print(f,t.count(";"))
r=json.load(open("out/summary.json")); print(len(r["title"]),r['setup field'],r["claim"],"\\," in r["result"], "\\\\" in r["result"], sorted(r))
m=re.search(r"\*\*Remark 4.2.*?\n\n## 5",open("out/proof.md").read(),re.S); print(len(m.group(0)))
E
grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes_plan_review\.md|list_issues\.py|[setup file]|PC-8[123]" out | cut -c1-160
grep -rn "is localized at height\|interface localized" out | cut -c1-140
python3 -I ../..//TOOLS/list_issues.py PC-13165 | grep -E '^#|issue\(s\)' | cut -c1-90; du -sh out; ls tmp_rev; date -u

description:
Finish log and README, run the final checker and consistency checks
````

### TOOL RESULT  2026-12-30T18:07:48

````
exit 0
CLAIM 1: PASS (finite checks)  Theorem 1, height C sqrt(log l) (shift 
CLAIM 2: PASS (finite checks)  Theorem 2, logarithmic growth for any o
CLAIM 3: PASS (finite checks)  Theorem 3, bounded increment of the fil
CLAIM 4: PASS (finite checks)  Theorem 4, rare bad cells and cubes (ge
CLAIM 5: PASS (finite checks)  Theorem 5, auxiliary state and comparis
ALL CLAIMS PASS their finite checks. The infinite-volume statements ar
--- semicolons
README.md 0
proof.md 0
log.md 0
sources.md 0
summary.json 0
check_output.txt 0
106 [setup value] partial result False False ['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
2780
#8671 by wwwbxy123, 2026-12-26T06:59:16Z, labels type:solution,no-checker,needs-credit-inf
#5658 by xiaohuang-6, 2026-12-23T17:37:52Z, labels type:solution,no-checker,accepted
#4726 by hmyuuu, 2026-12-21T15:38:49Z, labels type:solution,no-checker,accepted
3 issue(s) name PC-13165
176K	out
edit.py
edit2.py
edit3.py
mc.log
patch.py
pmc
run.sh
v.py
Wed Dec 30 18:07:48 UTC 2026
````

### TOOL CALL Bash  2026-12-30T18:07:54

````
command:
cd /WORK/PC-8200025; sed -i 's/^Entries at 17:20, 17:31, 17:42, 17:44 and 17:46 carry clock readings\. The other times are estimates/In this first part the entries at 17:20, 17:31, 17:42, 17:44 and 17:46 carry clock readings. Its other times are estimates/' out/log.md; echo "- $(date -u +%H:%M) Final checker run saved in \`check_output.txt\`, exit code 0, five claims pass their finite checks. Public issue search repeated, unchanged." >> out/log.md; sed -n 3p out/log.md; tail -2 out/log.md | cut -c1-160; rm -r tmp_rev; ls out out/runs; python3 -I -m json.tool out/summary.json >/dev/null && echo json ok

description:
Finalize the log and remove my temporary folder
````

### TOOL RESULT  2026-12-30T18:07:54

````
In this first part the entries at 17:20, 17:31, 17:42, 17:44 and 17:46 carry clock readings. Its other times are estimates within a few minutes.
- 18:07 README, summary.json and sources updated: title on the magnetization profile, the word "curved" restored in the goal of the block, status of the proof, o
- 18:07 Final checker run saved in `check_output.txt`, exit code 0, five claims pass their finite checks. Public issue search repeated, unchanged.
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
filter_mc_0.25_q4.txt
filter_mc_0.25_q6.txt
filter_mc_0.30_q2.txt
filter_mc_0.30_q4.txt
filter_mc_0.30_q8.txt
profile_mc_0.235.txt
profile_mc_0.25.txt
recheck_seed77.txt
json ok
````

## ASSISTANT  2026-12-30T18:07:55

Done.
