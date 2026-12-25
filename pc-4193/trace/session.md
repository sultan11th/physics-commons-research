# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4193. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T12:26:50 to 2026-12-25T12:55:35.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T12:26:50

[Instruction text removed. It starts the work on PC-4193 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T12:26:53

````
command:
date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-4193 | head -40; cat notes_plan.md | head -150

description:
List folder, check public issues, read plan
````

### TOOL CALL Bash  2026-12-25T12:26:53

````
command:
head -c 14000 notes_statement.md; echo; echo ------; head -c 9000 notes_literature.md

description:
Read brief and prior-work search
````

### TOOL RESULT  2026-12-25T12:26:55

````
Fri Dec 25 12:26:53 UTC 2026
.:
total 104
drwxrwxr-x   7 user user  4096 Dec 25 12:26 .
drwxrwxr-x 542 user user 24576 Dec 25 12:26 ..
-rw-rw-r--   1 user user  5390 Dec 25 07:38 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 25 12:25 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 12:26 out
-rw-rw-r--   1 user user  5251 Dec 25 07:38 notes_plan.md
-rw-rw-r--   1 user user  7376 Dec 25 12:26 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 07:36 runs
drwxrwxr-x   2 user user  4096 Dec 25 12:26 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Dec 25 12:26 ..
-rw-rw-r-- 1 user user    2 Dec 25 02:57 accepted_results.json
-rw-rw-r-- 1 user user 2300 Dec 25 02:57 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 02:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 02:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 12:26 .
drwxrwxr-x 7 user user 4096 Dec 25 12:26 ..
-rw-rw-r-- 1 user user 1283 Dec 25 12:26 log.md
-rw-rw-r-- 1 user user 1552 Dec 25 12:26 sources.md
   70   892  5251 notes_plan.md
   68   951  5390 notes_statement.md
   85  1183  7376 notes_literature.md
  223  3026 18017 total
0 issue(s) name PC-4193
[setup line removed]

## Main target
Theorem (the answer is no). Take N=32, D=10 and the kernels of Eqs. (67), (72), (94)-(96) of arXiv:2606.09980, with u=-p^2.
Let f_D, f_E, f_F, f_G be real weights on [0,M] (integrable functions, or finite signed measures) with f_D/p^2 integrable, and let y be a real
coefficient of the null kernel (72). Suppose int(f_E+f_F)=0 and int f_G=0. If the smeared kernel is positive semidefinite for all m>=M
and all allowed spins, then f_D=0. So 8 pi int f_D/p^2 > 0 is impossible, and G alone can never be the normalization.

Stronger form from the same proof: int f_G may be arbitrary. Only the g0^(1) coefficient has to vanish for the no-go.

## What counts as settled
A complete proof for the kernels named in the statement, plus a fast script for the algebra. A yes answer would need explicit weights.
The proof below excludes them.

## Routes
Route A (elementary, preferred). It uses only channels 1, 2 (even J) and 5 (odd J). Let x=p^2/m^2.
1. 31 K_11 + 15 K_22 has no D part and no G part. Its E part is P_J+x/(1+x). Its F part is ((2-x)P_J-x)/(1-x). Exact algebra, checked.
2. 15 K_55 has the same E part and F part -((2-x)P_J+x)/(1-x). Both combinations must be >= 0. Read off the kernels.
3. Expand at large m and fixed J. Order 0 with int(f_E+f_F)=0 fixes y=-int f_F/15 and leaves nothing else. Routine.
4. At order n>=1 only the moments e_n=int f_E p^(2n) and phi_n=int f_F p^(2n) enter. J=0 gives (-1)^n e_n <= 0. Large even J gives
   (-1)^n(e_n+2 phi_n)>=0. Large odd J gives (-1)^n(e_n-2 phi_n)>=0. So e_n=phi_n=0. Routine induction on n.
5. All moments with n>=1 vanish, so f_E and f_F are zero away from p=0 (Weierstrass, known). Then 31 K_11+15 K_22=0 for even J.
   Since both are >= 0, K_11=0. Routine.
6. At J=0, 496 K_11 = -int f_D/(1+p^2/m^2) + int f_G = 0 for all m. All moments of f_D with n>=1 vanish. As f_D/p^2 is
   integrable, f_D=0. Contradiction. Routine.
No open step was found.

Route B (physical reason, also covers finitely many higher null constraints X, Y of Eq. (71)).
1. The Type I (Veneziano) amplitude satisfies every assumption and has G=0, g0^(2)=0, g0^(1)=zeta(2)>0. Known (source, Eqs. (58)-
[... 3035 more characters cut ...]
````

### TOOL RESULT  2026-12-25T12:26:55

````
# Brief for PC-4193

## Exact statement (from input/problem.json)
"Can real smearing weights on 0<=p<=M give a finite positive-semidefinite kernel for every exchanged mass m>=M and every spin allowed in each
channel? To normalize by G alone, the weight f_D on D must give 8 pi int dp f_D(p)/p^2 > 0 and the integrated coefficients of both g0 terms
must vanish." Setting: tree-level four-supergluon scattering, 10D N=(1,0), SO(32), mass gap M, strict Regge boundedness, u=-p^2.
Success: a proof that no such weights exist (expected), or explicit weights.

## Conventions
- Channels R=1..4 carry even J, R=5,6 odd J. R=1 singlet, R=5 adjoint. Unitarity: rho_J^R >= 0.
- P = P_J(1+2u/m^2), normalized to P_J(1)=1, D=10: P_J(1-2x) = 2F1(-J, J+7, 4, x) with x=p^2/m^2.
- Low-energy sides: D gives -8 pi G/u = 8 pi G/p^2, E and F give g0^(1), G gives g0^(2), null kernels give 0.

## Kernels used in the proof (Eqs. (67), (72), (94)-(96), write m for m^2 here)
- D_11 = -m/(496(m-u)), D_22 = m/(240(m-u)), D_55 = 0.
- E_11 = 0, E_22 = E_55 = (P - u/(m-u))/15.
- F_11 = 0, F_22 = ((2m+u)P + u)/(15(m+u)), F_55 = -((2m+u)P - u)/(15(m+u)).
- G_11 = (mP+u)/(496(m+u)), G_22 = -(mP+u)/(240(m+u)), G_55 = 0.
- Y_00 = diag(0, 1, -11, 10, -3, 3).
All six channels are coded in `scripts/probe.py`, function `kern`.

## Proof to write out
Let K be the smeared kernel, y the weight of Y_00, a=int f_E, b=int f_F, a+b=0. Let e_n, phi_n, d_n be the p^(2n) moments of f_E, f_F, f_D.
1. S_even = 31 K_11 + 15 K_22 = int f_E [P + x/(1+x)] + int f_F [((2-x)P - x)/(1-x)] + 15y >= 0 for even J. D and G cancel exactly.
2. S_odd = 15 K_55 = int f_E [P + x/(1+x)] - int f_F [((2-x)P + x)/(1-x)] - 45y >= 0 for odd J.
3. m to infinity at fixed J: a+2b+15y >= 0 and a-2b-45y >= 0. With a=-b: b+15y >= 0 and -3(b+15y) >= 0. So b=-15y.
4. Let c_k = (-J)_k (J+7)_k/((4)_k k!), with sign (-1)^k for k<=J. The coefficient of m^(-2n), n>=1, is
   even J: e_n(c_n + (-1)^(n-1)) + phi_n(c_n + sum_{k<=n} c_k - 1),
   odd J: e_n(c_n + (-1)^(n-1)) - phi_n(c_n + sum_{k<=n} c_k + 1).
   Induct on n. If all lower orders vanish, this coefficient is >= 0. J=0 gives (-1)^(n-1) e_n >= 0. Divide by |c_n| and let J grow:
   (-1)^n(e_n + 2 phi_n) >= 0 and (-1)^n(e_n - 2 phi_n) >= 0. Add them to get e_n=0. Then phi_n=0.
   The expansion is uniform in p because x <= M^2/m^2 < 1 for m>M.
5. So p^2 f_E and p^2 f_F are zero measures. Any atoms at p=0 are a and -a with y=a/15, and they cancel in S_even. For functions a=y=0.
   Then S_even=0, and K_11, K_22 >= 0 force K_11=0 for even J and all m>M.
6. J=0: 496 K_11 = -int f_D/(1+x) + int f_G = 0. Expand in 1/m^2: d_n=0 for n>=1. So p^2 f_D=0. Since f_D/p^2 is integrable,
   f_D has no atom at 0, and f_D=0. This contradicts int f_D/p^2 > 0.
Corollary: int f_G was never needed. Every positive normalization that contains G needs a nonzero g0^(1) coefficient. Route B
(Type I average, zeta(2) times the coefficient is >= 0) shows that it must be positive. Eq. (74) of the source has +1/2, which is consistent.

## Physical reason and extension
Type I: M^(1) = -Gamma(-a's/2)Gamma(-a'u/2)/Gamma(1+a't/2), M^(2)=0, so G=0, g0^(2)=0, g0^(1)=zeta(2). It is active in channels 1, 2 (even J)
and 5 (odd J) with weights 31/2, 15/2, 15/2. This is why D cancels state by state. A positive K with zero g0^(1) coefficient must vanish on this
spectrum for every slope with first level >= M. Any finite set of null constraints X, Y (Eq. (71)) affects only finitely many
orders in 1/m^2, so moments of high order still vanish and f_D=0 follows. To do: write this fully, justify exchange of sum and smearing, open and
cite a reference for D=10 residue positivity, and say that infinite sums of null constraints are not covered.
Optional: repeat for general N with channel weights (N-1)/2 and (N-2)/4.

## The bar
- arXiv:2606.09980 Section 3.3 (cache lines 881-937, path from the paper tool). It found no positive smeared combination and says this "does not
  constitute a proof of impossibility".
- Nothing
[... 8773 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:26:58

````
command:
cat input/problem.json; echo; cat out/log.md out/sources.md; head -c 9000 scripts/probe.py; ls scripts runs dl; tail -40 runs/probe.log; python3 -c "import sympy,mpmath,numpy,sys;print(sympy.__version__,mpmath.__version__,numpy.__version__,sys.version)"

description:
Read problem statement, probe script and log
````

### TOOL RESULT  2026-12-25T12:26:58

````
{
 "id": "PC-004193",
 "no": 4193,
 "title": "Existence of positive wavepacket-smeared graviton normalization kernels in non-planar 10D N=(1,0) supergluon scattering",
 "summary": "Can suitable averaging functions make gravity's strength a valid yardstick for bounding particle scattering in a ten-dimensional gauge theory?",
 "statement": "Take tree-level four-supergluon scattering in 10D N=(1,0) SO(32) gauge theory coupled to gravity with mass gap M and strict Regge boundedness. In the six two-adjoint representation channels the zero-subtraction improved dispersive kernels are diagonal. The graviton-pole kernel 𝔇(u) has low-energy side −8πG/u. The companion kernels 𝔈(u), 𝔉(u) and 𝔊(u) have sides g₀^(1), g₀^(1) and g₀^(2), and crossing null kernels have zero low-energy side. Use the kernels in Eqs. (67), (72) and (94)–(96) of Boisvert, Knop and Rastelli’s nonplanar bootstrap, with u=−p². Can real smearing weights on 0≤p≤M give a finite positive-semidefinite kernel for every exchanged mass m≥M and every spin allowed in each channel? To normalize by G alone, the weight f_𝔇 on 𝔇 must give 8π∫dp f_𝔇(p)/p²>0 and the integrated coefficients of both g₀ terms must vanish. The standard power-law wavepackets left negative entries at low mass.",
 "field": "high_energy",
 "sub": "beyond-the-standard-model",
 "also": [
  "mathematical_physics",
  "gravitation"
 ],
 "tags": [
  "S-matrix bootstrap",
  "dispersive sum rules",
  "impact-parameter smearing",
  "SO(32) gauge group",
  "half-maximal supersymmetry",
  "graviton pole"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2026,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Where is tree-level heterotic string theory?",
   "venue": "arXiv",
   "year": 2026,
   "url": "https://arxiv.org/abs/2606.09980",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 1,
 "importance": 1,
 "entry_point": "Solve the dual semidefinite problem at low exchanged mass to find either improved smearing weights or a certificate that none exist.",
 "importance_why": "It would allow bounds on gauge theory corrections to be normalized directly by the strength of gravity in this bootstrap setup."
}
# Log
- 2026-12-25 07:38 UTC. Read the problem entry and the source paper. No earlier solution was found in the public issue search or in three web searches.
- 2026-12-25 07:38 UTC. Found a short impossibility argument from channels 1, 2 and 5. The graviton kernel cancels in 31 K_11 + 15 K_22.
- 2026-12-25 07:38 UTC. Checked the printed kernels against the Type I and heterotic amplitudes. They agree after one overall sign in the printed heterotic amplitude is flipped.
- 2026-12-25 07:38 UTC. Dead end: a small linear program with point masses gave 0 with and without the coupling conditions, so it is not evidence.
- 2026-12-25 12:26 UTC. Prior-work search. No proof or construction found. The channel mechanism is public: arXiv:2411.04857, Table 3, shows that exchange in channels 1, 2 and 5 alone forces G=0. The Type I amplitude with G=0 is in the source paper. The smeared semidefinite no-go is not stated in any paper opened.
- 2026-12-25 12:26 UTC. Checked with sympy that the {1,2,5} vector of that table is annihilated by rows 1, 2 and 5 of its Eq. (24) for general n. A first check had rows and columns swapped and was discarded.
- 2026-12-25 12:26 UTC. Checked the 12 records that cite the source paper: 8 by text search, 4 by title only. None addresses the question.
# Sources opened
- https://arxiv.org/abs/2606.09980 (Boisvert, Knop, Rastelli). Sections 3.1 to 3.4 and Appendix B. Kernels, channel projections, string amplitudes, and the statement that the smearing question is not settled.
- https://arxiv.org/abs/2610.12318 (Cornering the Heterotic String). Abstract and parts of Sections 5.1 and 5.2. A four-dimensional bootstrap with six-point constraints. No result on positive smeared kernels found by word search.
- https:/
[... 9941 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:26:59

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2606.09980 | head -70; python3 -I $P 2606.09980 --lines 560-800

description:
Read source paper headings and sum rule section
````

### TOOL RESULT  2026-12-25T12:26:59

````
cache file: /PAPERS/2606.09980.txt (1669 lines)
# Where is tree-level heterotic string theory?

arXiv:2606.09980 (fetched 2026-12-25)

## Abstract

We continue the tree-level S-matrix bootstrap program for quantum gravity, now in ten-dimensional theories with half-maximal supersymmetry. This setting includes the heterotic string and allows us to test whether the string-like structures found in the maximally supersymmetric bootstrap persist with less supersymmetry and in non-planar gauge sectors. Imposing analyticity, crossing symmetry, unitarity, and Regge boundedness, we constraint weakly coupled UV completions of supergravity and super Yang-Mills. In the gravitational sector, much of the boundary of the allowed region is explained by extremal amplitudes supported on a single linear Regge trajectory, or by convex combinations of such amplitudes. In the gluon sector, the non-planar problem reveals a tension between representation-channel positivity and the trace decomposition of the EFT data, obstructing a direct normalization by $G$ or $g_{\rm YM}$; a coupled gluon/graviton bootstrap may be necessary to directly constrain the relative strength of gauge and gravitational interactions. Overall, our results support the emergence of linear Regge trajectories as a robust feature of the tree-level quantum-gravity bootstrap.

Full text source: arxiv html

section headings:
   11: # Where is tree-level heterotic string theory?
   29: ###### Abstract
   33: ## 1 Introduction and summary
   54: ### Half-maximal supergraviton scattering
   64: ### Non-planar supergluon scattering
   74: ## 2 Graviton scattering
   80: ### 2.1 Preliminaries
   84: #### 2.1.1 Super Ward identities
  154: #### 2.1.2 Analyticity, unitarity, and low energy expansion
  214: #### 2.1.3 String theory amplitudes
  266: ### 2.2 Sum rules and null constraints
  406: ### 2.3 Bounds
  410: #### 2.3.1 Recap: Bounds without gravity
  461: #### 2.3.2 Bounds with Gravity
  479: #### 2.3.3 Understanding extremal points
  491: ##### Negative $\mathbf{\tilde{g}_{0}}$:
  537: ##### Positive $\mathbf{\tilde{g}_{0}}$:
  567: ##### Summary:
  575: ## 3 Gluon scattering
  577: ### 3.1 Preliminaries
  581: #### 3.1.1 Super Ward identities
  612: #### 3.1.2 Unitarity: SO($N$) projection
  681: #### 3.1.3 Other assumptions
  715: #### 3.1.4 String theory amplitudes
  757: ### 3.2 Sum rules and null constraints
  881: ### 3.3 Obstructions to the usual procedure
  938: ### 3.4 Basic bounds
  982: ## 4 Discussion and outlook
  996: ## Acknowledgements
 1003: ## Appendix A Playing with wavefunctions
 1089: ## Appendix B More sum rules for gluon scattering
 1138: ## References
  560: 
  561: Figure 11 : Chew–Frautschi plots for three representative spectra corresponding to points that maximize $\tilde{g}_{2}$ at fixed $\tilde{g}_{0}$. The chosen values of $\tilde{g}_{0}$ match the gray dashed lines in figure 9 . The spectra are obtained under spin-dependent spectral assumptions, indicated by the gray dashed lines in the plots. The red markers denote the graviton exchange at $(m=J=0)$ and the spint-two exchange at $m=m_{\phi}$, which sets the mass scale. As the coupling increases, the slope of the leading Regge trajectory increases. The spectra are extracted from SDPB and may still contain spurious points to the right of the leading trajectory.
  562: 
  563: Figure 12 : Overlay of the three Chew-Frautschi plots from figure 11 . As $\tilde{g}_{0}$ is increased the slope of the leading trajectory through the spint-two resonance at $m=m_{\phi}$ increases. As $\tilde{g}_{0}\rightarrow\infty$, the spectrum will become an infinite spin tower decoupled from gravity, see ( 39 ).
  564: 
  565: The extracted spectra are significantly cleaner in this regime, exhibiting well-defined single Regge trajectories that admit a straightforward interpretation and indicating another family of amplitudes. In this case, the first resonance remains at fixed mass $m_{\phi}$, while the slope i
[... 21703 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:27:02

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2606.09980 --lines 800-937;  python3 -I $P 2606.09980 --lines 1003-1136

description:
Read kernels, null constraints and appendices
````

### TOOL RESULT  2026-12-25T12:27:02

````
800: (65)
  801: 
  802: which captures the gluon exchange in $\mathcal{M}^{(1)}$. There are no other sum rules at this order: $\mathcal{V}^{(1)}_{-1}$ vanishes identically, while the Regge behavior of $\mathcal{M}^{(2)}$ requires at least one further subtraction.
  803: 
  804: At the next order, four independent sum rules appear. The graviton exchange contributes to $\mathcal{V}_{0}^{(2)}$ and can be isolated by the combining it with the forward limit of higher sum rules, exactly as in the gravity sum rule ( 29 ). This yields the improved sum rule
  805: 
  806: $\mathcal{V}^{(2)}_{0,\text{ improved}}=\mathcal{V}^{(2)}_{0}-\sum_{k=0}^{\infty}(-u)^{k}\,\mathcal{U}^{(2)}_{k}(u=0):\qquad-\frac{8\pi G}{u}=\langle\mathbb{D}(u)\rangle\,,$
  807: 
  808: (66)
  809: 
  810: where the matrix $\mathbb{D}(u)$ is diagonal, with entries
  811: 
  812: $1+\frac{2u}{m^{2}}$ $1+\frac{2u}{m^{2}}$ $1+\frac{2u}{m^{2}}$ $\displaystyle\begin{split}\mathbb{D}_{11}&=-\frac{m^{2}}{496\,(m^{2}-u)}\,,\\[4.0pt]
  813: \mathbb{D}_{22}&=\frac{m^{2}}{240\,(m^{2}-u)}\,,\\[6.0pt]
  814: \mathbb{D}_{33}&=\frac{(2m^{2}+u)}{3(m^{2}+u)}\mathcal{P}_{J}\!\left(\mbox{$ $}\right)-\frac{2m^{2}(78m^{2}-77u)}{465(m^{4}-u^{2})}\,,\\[10.0pt]
  815: \mathbb{D}_{44}&=\frac{1}{6}\left(\frac{(2m^{2}+u)}{(m^{2}+u)}\mathcal{P}_{J}\!\left(\mbox{$ $}\right)-\frac{m^{2}}{(m^{2}+u)}\right)\,,\\[10.0pt]
  816: \mathbb{D}_{55}&=0\,,\\[4.0pt]
  817: \mathbb{D}_{66}&=\frac{1}{2}\left(\frac{(2m^{2}+u)}{(m^{2}+u)}\mathcal{P}_{J}\!\left(\mbox{$ $}\right)+\frac{m^{2}}{(m^{2}+u)}\right).\end{split}$
  818: 
  819: (67)
  820: 
  821: Unlike for graviton scattering, the improvement procedure isolates $G$, without mixing with any additional EFT coefficients.
  822: 
  823: The sum rules ( 65 ) and ( 66 ) both contain poles at $u=0$ and so cannot be expanded in the forward limit. As in the gravitational case, they must instead be smeared against suitable wavepackets Caron-Huot et al. (2021) ; Albert et al. (2025) , see section 2 . The remaining three sum rules at this order are regular at $u=0$ and admit a straightforward forward expansion:
  824: 
  825: $\displaystyle\begin{split}\mathcal{U}^{(1)}_{0}(u=0)&:\qquad g^{(1)}_{0}=\left<\frac{1}{15}\,\text{diag}(0\,,1\,,9\,,-10\,,1\,,-1)\right>\\
  826: \mathcal{V}^{(1)}_{0}(u=0)&:\qquad g^{(1)}_{0}=\left<\frac{1}{15}\,\text{diag}(0\,,2\,,-2\,,0\,,-2\,,2)\right>\\
  827: \mathcal{U}_{0}^{(2)}(u=0)&:\qquad g^{(2)}_{0}=\left<\frac{1}{7440}\,\text{diag}(15\,,-31\,,2496\,,1240\,,0\,,-3720)\right>\end{split}$
  828: 
  829: (68)
  830: 
  831: As in ( 66 ), one may alternatively construct improved versions of these sum rules by combining them with an infinite tower of null constraints. We record the corresponding expressions in App. B . The existence of two independent sum rules for $g_{0}^{(1)}$ implies a nontrivial null constraint. Their difference yields the lowest-order example, $\mathcal{Y}_{0,0}^{(1)}$, which we now define more generally.
  832: 
  833: In addition to the sum rules, there are four families of null constraints generated by the double contour integral Albert and Rastelli (2024) :
  834: 
  835: $\oint_{0}\frac{du}{2\pi i}\oint_{\infty}\frac{ds}{2\pi i}\frac{1}{su}\left(\frac{\mathcal{M}^{(i)}(s,u\text{ or }t)}{s^{n-\ell}u^{\ell}}-\frac{\mathcal{M}^{(i)}(u\text{ or }t,s)}{u^{n-\ell}s^{\ell}}\right)=0\,.$
  836: 
  837: (69)
  838: 
  839: These take the form
  840: 
  841: $\left<\mathcal{X}^{(i)}_{n,\ell}\right>=0\quad\text{and}\quad\left<\mathcal{Y}^{(i)}_{n,\ell}\right>=0\,,$
  842: 
  843: (70)
  844: 
  845: corresponding respectively to fixed $u$ and $t$ contour integrals, with
  846: 
  847: $1+\tfrac{2u}{m^{2}}$ $1+\tfrac{2u}{m^{2}}$ $\displaystyle\begin{split}\mathcal{X}^{(i)}_{n,\ell}&=\mathop{\mathrm{Res}}_{u=0}\left[\frac{1}{u}\left(\!\left(\frac{M^{(i)}(s,u)}{m^{2(n-\ell+1)}u^{\ell}}-\frac{M^{(i)}(s,u)}{u^{n-\ell}m^{2\ell+2}}\right)-\left(m^{2}\rightarrow-m^{2}-u,s\rightarrow t\right)\!\right)m^{2}\,\mathcal{P}_{J}
[... 17972 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:30:20

````
command:
mkdir -p out/src out/runs; cat > scripts/tower.py <<'E'
import sympy as sp
m,u,N,A,B,C,D=sp.symbols('m u N A B C D')
half=sp.Rational(1,2)
# residues at s=m of 1/(m-u), 1/(m-t), t=-m-u
vp=lambda u:1/(m-u); vm=lambda u:1/(2*m+u)
def tr(u): # residues M(s,u),M(s,t),M(t,u) for both traces
    a,b=vp(u),vm(u)
    return (B*a+C*b,B*b+C*a,C*(a+b)),(A*a+D*b,A*b+D*a,D*(a+b))
def reps(u,N):
    (su,st,tu),(su2,st2,tu2)=tr(u)
    return [(N-1)/2*(st+su)+tu/2+N*(N-1)/2*tu2+st2+su2,(N-2)/4*(st+su)+tu/2+st2+su2,tu/2+st2+su2,-tu+st2+su2,(N-2)/4*(su-st)+st2-su2,st2-su2]
def printed(m,u,P,o):
    q,r,d,h=m+u,m-u,m*m-u*u,2*m+u; R=sp.Rational
    Dk=[-m*o/(496*r),m*o/(240*r),h*P/(3*q)-2*m*(78*m-77*u)*o/(465*d),(h*P/q-m*o/q)/6,0,(h*P/q+m*o/q)/2]
    Ek=[0,(P-u*o/r)/15,((9*m-u)*P/q+u*(11*m-9*u)*o/d)/15,-R(2,3)*(m*P+u*o)/q,(P-u*o/r)/15,-(P-u*o/r)/15]
    Fk=[0,(h*P/q+u*o/q)/15,-(h*P/q+u*(11*m+9*u)*o/d)/15,2*u*o/(3*r),-(h*P/q-u*o/q)/15,(h*P/q-u*o/q)/15]
    Gk=[(m*P+u*o)/(496*q),-(m*P+u*o)/(240*q),((156*m+155*u)*P/q-2*u*(77*m+78*u)*o/d)/465,(P-u*o/r)/6,0,-(P-u*o/r)/2]
    Gl=[m*P*c/15 for c in (0,1,-11,10,1,-1)]
    Y=[o*c for c in (0,1,-11,10,-3,3)]
    return dict(D=Dk,E=Ek,F=Fk,G=Gk,gluon=Gl,Y00=Y)
R,R0=reps(u,sp.Integer(32)),reps(sp.Integer(0),sp.Integer(32))
P,o=sp.symbols('P o')
for k,row in printed(m,u,P,o).items():
    print(k,sp.factor(sp.together(sum(sp.sympify(e).subs({P:R[i],o:R0[i]},simultaneous=True) for i,e in enumerate(row)))))
S,T=vp(u)+vm(u),vp(u)-vm(u)
print([sp.factor(sp.simplify(R[i]/(S if i<4 else T))) for i in range(6)])
E
python3 -I scripts/tower.py
P=/TOOLS/read_paper.py
python3 -I $P 2606.09980 --lines 395-408; python3 -I $P 2606.09980 --lines 500-566 | cut -c1-900 | head -70
python3 -I $P 2411.04857 --grep "infinite" | head; python3 -I $P 2411.04857 --grep "tower"|head; python3 -I $P 2411.04857 --grep "all six"|head -5;python3 -I $P 2411.04857 --lines 186-264 | cut -c1-900

description:
Test tower amplitude exactly and check sources for it
````

### TOOL RESULT  2026-12-25T12:30:21

````
D 0
E (B + 2*C)/m
F (B + 2*C)/m
G (A + 2*D)/m
gluon -m*(B - C)/(-m + u)
Y00 0
[(2*A + 31*B + 32*C + 994*D)/2, (2*A + 15*B + 16*C + 2*D)/2, (2*A + C + 2*D)/2, A - C + D, -(2*A - 15*B + 15*C - 2*D)/2, -A + D]
  395: To see this, consider solutions for which $G=0$. In that case, the sum rules imply that $g_{0}$ is positive. By convexity, any such solution can be added to a solution of the gravitational system with an arbitrary positive coefficient. Since our observables are normalized relative to $G$, this operation leaves the normalization unchanged while increasing $g_{0}$. It follows that $g_{0}$ can be made arbitrarily large.
  396: 
  397: On the other hand, $g_{0}$ does admit a nontrivial lower bound. In particular, it can even become slightly negative, as observed in Caron-Huot et al. (2021) , since the additional presence of gravity in the sum rule can compensate for a slight negative contribution from $g_{0}$. In units of $G$ and $M$, with $k_{\text{max}}=8$ and $n_{\text{max}}=17$, we obtain the lower bound
  398: 
  399: $\tilde{g}_{0}\equiv\frac{g_{0}M^{2}}{8\pi G}\geq-7.08\,.$
  400: 
  401: (37)
  402: 
  403: Our immediate goal is to determine the exclusion region in the $(\tilde{g}_{0}$,$\tilde{g}_{2})$ plane, with $\tilde{g}_{2}\equiv\frac{g_{2}M^{6}}{8\pi G}$.
  404: To do so, we must first characterize the non-gravitational solutions that can be consistently added to the gravitational system. This system was studied in Berman et al. (2024a) and describes supersymmetric scalar scattering. We first review the relevant results in the next section before returning to the gravitational analysis.
  405: 
  406: ### 2.3 Bounds
  407: 
  408: In this section, we derive bounds on the lowest-dimension EFT coefficients. We begin by reviewing the non-gravitational analysis of supersymmetric scalar scattering presented in Berman et al. (2024a) , and then turn to bounds normalized relative to gravity.
  500: 
  501: (a) $\tilde{g}_{0}=-7.06$
  502: 
  503: (b) $\tilde{g}_{0}=-4.9$
  504: 
  505: (c) $\tilde{g}_{0}=-3.6$
  506: 
  507: Figure 7 : Upper and lower bounds on the coupling $\tilde{\lambda}_{\phi}^{2}$ of the spint-two exchange with mass $m_{\phi}$, shown as a function of the cutoff for three representative values of $\tilde{g}_{0}$. These values correspond to the gray dashed lines in figure 6 . The blue shaded region denotes the allowed region. All three plots were generated with $k_{\text{max}}=5$ and $n_{\text{max}}=11$.
  508: 
  509: The structure of the bounds exhibits several notable features. For $\tilde{g}_{0}$ near its minimal allowed value (see figure 7(a) ), the allowed region is extremely narrow and persists only up to a cutoff $M^{2}\approx 2m_{\phi}^{2}$, indicating that the solution is highly constrained and effectively selects a unique amplitude. This solution must include an additional state at $m^{2}=2m_{\phi}^{2}$.
  510: 
  511: For slightly higher values of $\tilde{g}_{0}$, shown in figures 7(b) and 7(c) , the bounds exhibit a common qualitative structure. The upper bound remains approximately constant up to $M^{2}\sim 2m_{\phi}^{2}$, beyond which it decreases sharply. The lower bound is initially trivial, $\tilde{\lambda}_{\phi}^{2}\geq 0$, up to a $\tilde{g}_{0}$-dependent cutoff, after which a kink develops and the lower bound increases until it intersects the upper bound at an intermediate point. As $\tilde{g}_{0}$ increases, this intersection occurs at smaller coupling and larger cutoff.
  512: 
  513: Comparing the bounds on the spint-two coupling in figures 7(b) and 7(c) with the corresponding slices of the exclusion region in figure 6 , we can match features between the two descriptions. The upper bound on the spint-two coupling grows linearly with $\tilde{g}_{0}$, mirroring the linear upper boundary in $\tilde{g}_{2}$, and drops sharply at $M^{2}=2m_{\phi}^{2}$ for all $\tilde{g}_{0}$ in this range. The lower bound becomes nontrivial at a $\tilde{g}_{0}$-dependent cutoff, which coinci
[... 15818 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:32:15

````
command:
cat > notes.md <<'E'
# Notes PC-4193 (started 12:27 UTC, 2026-12-25)
## Main results found (12:45)
Rows (coefficients of rho_R in Im M^(i)): A_i=M^(i)(s,u), B_i=M^(i)(t,u), C_i=M^(i)(s,t). All traceless except C_2 (trace 1).
D = (2-x)/(1-x) P C2 - A2/(1-x) - B2/(1+x);  E = P A1 + P/(1-x) B1 + x/(1+x) A1 - x/(1-x) B1
F = (2-x)/(1-x) P C1 - x/(1-x) A1 + x/(1+x) B1;  G = P A2 + P/(1-x) B2 + x/(1+x) A2 - x/(1-x) B2 ; Y00=15(2C1-A1-B1)
T1 RIGIDITY: J->inf at fixed m: P_J->0 for p>0, K-> traceless PSD => 0 for all m. Moments: e_n=-(-1)^n phi_n, d_n=-(-1)^n g_n (n>=1),
 so f_E(q)+f_F(-q) and f_D(q)+f_G(-q) vanish off 0 => all weights 0 => K=0. No g0 condition needed. No mixed normalization either.
T2 TOWER: M1=0, M2(s,u)=(1/(mu-t))(1/(mu-s)+1/(mu-u)): G=gYM=g0(1)=0,g0(2)=2/mu^2, densities (497,1,1,1)*(v+ + v-) even, (1,1)*(v+ - v-) odd, all >0.
 => with ANY null constraints valid on it, coefficient of g0(2) zero => K=0. Finite nulls: f_D=0 from K_11, J=0.
T3 WINDOW: general A,B,C,D towers => 0<=gamma<=3/4 delta.
Open: mixed normalization WITH higher null constraints (needs C2 type trace).
E
cat > scripts/t1.py <<'E'
import sympy as sp
from sympy import Rational as R
exec(open('/WORK/scripts/tower.py').read().split("R,R0=reps")[0])
x=sp.symbols('x')
def rows(N):
    r=sp.symbols('r1:7'); s=sp.symbols('su st tu su2 st2 tu2')
    su,st,tu,su2,st2,tu2=s
    eq=[(N-1)/2*(st+su)+tu/2+N*(N-1)/2*tu2+st2+su2,(N-2)/4*(st+su)+tu/2+st2+su2,tu/2+st2+su2,-tu+st2+su2,(N-2)/4*(su-st)+st2-su2,st2-su2]
    sol=sp.solve([a-b for a,b in zip(eq,r)],s,dict=True)[0]
    return [sp.Matrix([sp.factor(sp.expand(sol[q]).coeff(z)) for z in r]) for q in s]
Ns=sp.symbols('N')
rw=rows(Ns); print("traces general N",[sp.simplify(sum(v)) for v in rw]); rw=[v.subs(Ns,32) for v in rw]
A1,C1,B1,A2,C2,B2=rw; print([list(v) for v in rw])
P,o=sp.symbols('P o')
F=dict(D=(2-x)/(1-x)*P*C2-A2/(1-x)-B2/(1+x),E=P*A1+P/(1-x)*B1+x/(1+x)*A1-x/(1-x)*B1,
F=(2-x)/(1-x)*P*C1-x/(1-x)*A1+x/(1+x)*B1,G=P*A2+P/(1-x)*B2+x/(1+x)*A2-x/(1-x)*B2,Y00=15*(2*C1-A1-B1),gluon=P*A1-P*B1)
pr=printed(sp.Integer(1),-x,P,1)
for k in F: print(k,all(sp.simplify(a-b)==0 for a,b in zip(F[k],pr[k])))
print("rank",sp.Matrix.hstack(A1,B1,C1,A2,B2).rank())
# null constraints on tower
B,D,C,A,mu=sp.symbols('B D C A mu')
def null(rs,n,l,X):
    su,st,tu=rs; a=n-l; w=-mu-u
    e=(su/(mu**(a+1)*u**l)-su/(u**a*mu**(l+1)))-(tu/(w**(a+1)*u**l)-tu/(u**a*w**(l+1))) if X else (tu/(mu**(a+1)*u**l)-st/(u**a*mu**(l+1)))-(su/(w**(a+1)*u**l)-st/(u**a*w**(l+1)))
    k=max(a,l); g=sp.together(e*u**k)
    return sp.simplify(sp.diff(g,u,k).subs(u,0)/sp.factorial(k))
T=[tuple(z.subs(m,mu) for z in t) for t in tr(u)]
bad=0;c=0
for n in range(0,6):
    for l in range(0,n//2+1):
        for t in T:
            for X in (0,1):
                c+=1; bad+= null(t,n,l,X)!=0
print("nulls",c,"bad",bad)
E
python3 -I scripts/t1.py
P=/TOOLS/read_paper.py
python3 -I $P 2606.09980 --lines 418-460 | cut -c1-900
python3 -I $P 2606.09980 --grep "Caron-Huot" | tail -12 | cut -c1-300

description:
Save notes and exactly test the rigidity algebra and null constraints
````

### TOOL CALL WebSearch  2026-12-25T12:32:15

````
query:
positive functional smeared graviton pole normalization non-planar supergluon bootstrap SO(32) impossibility traceless crossing matrix large spin

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T12:32:16

````
query:
"infinite spin tower" amplitude 1/((m^2-s)(m^2-u)) dispersive sum rules decouples from gravity color-ordered double-trace SO(N) gluon G=0 extremal

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T12:32:17

````
query:
github.io OR zenodo 2026 "supergluon" heterotic bootstrap graviton sum rule positive kernel no-go smearing "Where is tree-level heterotic string theory"

mode:
standard
````

### TOOL RESULT  2026-12-25T12:32:26

````
traces general N [0, 0, 0, 0, 1, 0]
[[0, 1/15, -1/15, 0, 1/15, -1/15], [0, 1/15, -1/15, 0, -1/15, 1/15], [0, 0, 2/3, -2/3, 0, 0], [0, 0, 1/3, 1/6, 0, -1/2], [0, 0, 1/3, 1/6, 0, 1/2], [1/496, -1/240, 1/465, 0, 0, 0]]
D True
E True
F True
G True
Y00 True
gluon True
rank 5
nulls 48 bad 0
  418: 
  419: (38)
  420: 
  421: In this case, one obtains an additional level of null constraints arising from the lowest-subtraction sum rule. As a result, the full set of independent null constraints in ( 32 ) is specified by $n=1,2,\cdots$ and $\ell=0,1,\cdots,\left[\frac{n-1}{3}\right]$. We can therefore bound $g_{2}$ and $g_{3}$, normalized by $g_{0}$ and the cutoff $M$. The resulting exclusion region is shown in figure 1(a) .
  422: 
  423: (a) No spectral assumptions
  424: 
  425: (b) With spectral assumptions
  426: 
  427: Figure 1 : Exclusion plots for $g_{2}$ and $g_{3}$ in units of $g_{0}$ and either the cutoff $M$ in 1(a) or the mass of the first resonance $m_{\phi}$ in 1(b) . The allowed region is shaded in blue. In the absence of spectral assumptions (left), the boundary is controlled by two characteristic families of amplitudes: the infinite spin tower ( 39 ) (orange, IST) and the scalar exchange ( 40 ) (purple, spin-zero). The marked point corresponds to the case where the mass scale coincides with the cutoff, while the dotted curve shows the continuation as the mass is taken above the cutoff. Imposing a spectral assumption (right) by restricting the first resonances at mass $m_{\phi}$ to spins $0$ and $2$ and introducing a gap up to the cutoff $M^{2}=2m_{\phi}^{2}$, shrinks the allowed region. Two additional kinks appear: one associated with the shifted infinite tower (orange), and another 
  428: 
  429: We briefly summarize the key features of these bounds, referring to Berman et al. (2024a) for a more detailed analysis. The boundary of the allowed region is controlled by three characteristic structures. First, the maximum of $g_{2}M^{4}/g_{0}$ is saturated by an amplitude with an infinite spin tower (IST) at the cutoff,
  430: 
  431: $\mathcal{M}_{\text{IST}}=-\frac{M^{6}}{(M^{2}-s)(M^{2}-u)(M^{2}-t)}\,.$
  432: 
  433: (39)
  434: 
  435: Varying the mass scale of this tower relative to the cutoff traces out the lower boundary of $g_{3}M^{6}/g_{0}$ (orange curve in figure 1(a) ).
  436: 
  437: Second, a linear segment of the boundary is generated by a single scalar exchange at the cutoff,
  438: 
  439: $\mathcal{M}_{\text{spin-zero}}=\frac{M^{2}}{M^{2}-s}+\frac{M^{2}}{M^{2}-u}+\frac{M^{2}}{M^{2}-t}\,.$
  440: 
  441: (40)
  442: 
  443: Finally, a curved segment interpolates between these two amplitudes. As shown in Berman et al. (2024a) , the amplitudes along this portion are characterized by a scalar resonance at the cutoff followed by a gap to higher mass states, with the gap increasing as one moves from the infinite tower towards the scalar exchange.
  444: 
  445: We can further restrict the allowed region by imposing spectral assumptions that exclude infinite towers. In particular, suppose that the first mass threshold at $m_{\phi}$ contains only spins 0 and 2, and that there is a gap above this first resonance such that the cutoff satisfies $M^{2}=2m_{\phi}^{2}$. Under these assumptions, the allowed region shrinks, as shown in figure 1(b) . The maximal value of $g_{2}m_{\phi}^{4}/g_{0}$ decreases to $\approx 0.44$ and is attained at the point that globally maximizes $g_{3}M^{6}/g_{0}$.
  446: 
  447: To gain further insight into the amplitudes saturating the curved boundary, we extract the corresponding spectra from SDPB . As discussed in Albert et al. (2025) , the raw spectra typically contain spurious poles. These can be systematically removed by imposing additional spectral constraints that leave the bound unchanged. The resulting cleaned spectra for representative values $M^{2}/m_{\phi}^{2}=\tfrac{3}{2},2,3$ are shown in figure 2 .
  448: 
  449: (a) $\frac{M^{2}}{m_{\phi}^{2}}=\tfrac{3}{2}$
  450: 
  451: 
[... 3170 more characters cut ...]
````

### TOOL RESULT  2026-12-25T12:32:32

````
Web search results for query: "positive functional smeared graviton pole normalization non-planar supergluon bootstrap SO(32) impossibility traceless crossing matrix large spin"

Links: [{"title":"A Dispersive Bootstrap for the Virasoro-Shapiro Amplitude","url":"https://arxiv.org/html/2606.19283"},{"title":"Where is tree-level heterotic string theory?","url":"https://arxiv.org/html/2606.09980"},{"title":"Bootstrapping Extremal Scalar Amplitudes With and Without Supersymmetry","url":"https://arxiv.org/pdf/2412.13368"},{"title":"(PDF) What is the graviton pole made of?","url":"https://www.researchgate.net/publication/385353959_What_is_the_graviton_pole_made_of"},{"title":"CERN-TH-2024-178 What is the graviton pole made of?","url":"https://arxiv.org/pdf/2410.21499"},{"title":"Bootstrapping the Chiral-Gravitational Anomaly","url":"https://arxiv.org/pdf/2411.14422"},{"title":"A Dispersive Bootstrap for the Virasoro-Shapiro Amplitude","url":"https://arxiv.org/pdf/2606.19283"},{"title":"Sampling the Graviton Pole and Deprojecting the Swampland","url":"https://arxiv.org/pdf/2604.15235"},{"title":"From Partons to Strings: Scattering on the Coulomb Branch of $\\mathcal{N}=4$ SYM","url":"https://arxiv.org/pdf/2510.19909"}]

The search turned up related work on graviton-pole bootstraps and the non-planar gluon problem, but nothing that addresses an SO(32) impossibility result, a traceless crossing matrix, or large-spin analysis specifically.

- **Smeared graviton-pole functionals:** A 2024 CERN paper builds a family of positive functionals and uses them to derive a Tauberian theorem for the graviton pole. It constructs positive functionals ψa(q) for which the discontinuity in the smeared version of the sum rule is nonnegative.
- **Finite-resolution sampling as an alternative:** A 2026 paper proposes sampling the graviton pole at fixed kinematics instead of smearing it. It reports that smearing-based approaches face a tension between keeping positivity at large impact parameter while regulating the gravitational pole.
- **Non-planar supergluon bootstrap:** A 2026 paper on heterotic string theory finds that neither g_YM² nor G can be used directly as a positive normalization in the standard convex bootstrap setup. The obstruction comes from a mismatch between representation-channel positivity and the trace basis of the low-energy data. The authors use an auxiliary positive normalization to get preliminary bounds and suggest a coupled gluon/graviton bootstrap may be needed.
- **Virasoro-Shapiro bounds:** A 2026 dispersive bootstrap paper keeps the graviton pole explicit and reports a bound of c_(0,0)M^6/(8πG)≤2.969 from an earlier smeared-functional study, which it says agrees with its own results at its reference truncation.

The search did not return anything on the SO(32) case, the traceless crossing matrix, or large-spin behavior in this setting. A more targeted search on the heterotic or SO(32) non-planar bootstrap papers would be needed to cover those points.


````

### TOOL RESULT  2026-12-25T12:32:32

````
Web search results for query: ""infinite spin tower" amplitude 1/((m^2-s)(m^2-u)) dispersive sum rules decouples from gravity color-ordered double-trace SO(N) gluon G=0 extremal"

Links: [{"title":"Flattening of the EFT-Hedron: Supersymmetric Positivity Bounds and the Search for String Theory","url":"https://arxiv.org/pdf/2310.10729"},{"title":"Spectral Constraints on Theories of Colored Particles and Gravity","url":"https://arxiv.org/pdf/2411.04857"},{"title":"Infrared Consistency and the Uniqueness of String Amplitudes","url":"https://arxiv.org/pdf/2610.02124"},{"title":"Spectral Constraints on Theories of Colored Particles and Gravity","url":"https://arxiv.org/html/2411.04857v3"},{"title":"JHEP05 2023 122","url":"https://authors.library.caltech.edu/records/g438j-zye19/preview/JHEP05_2023_122.pdf"},{"title":"k23f y47w","url":"https://journals.aps.org/prl/pdf/10.1103/k23f-y47w"},{"title":"institutetext: 1Department of Physics, McGill University, 3600 Rue University, Montréal, H3A 2T8, QC Canada","url":"https://ar5iv.labs.arxiv.org/html/2408.06440"},{"title":"γγinstitutetext: Department of Physics, University of Pisa and INFN,","url":"https://ar5iv.labs.arxiv.org/html/2203.08164"},{"title":"wt4x 2149","url":"https://journals.aps.org/prd/pdf/10.1103/wt4x-2149"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2408.06440"}]

The search found the infinite spin tower amplitude you're describing, but nothing on the SO(N) gluon, double-trace, or G=0 extremal parts of your query.

- **The amplitude:** A 2023 paper on flattening the EFT-hedron writes the infinite spin tower as a color-ordered N=4 SYM scalar amplitude, with the form -s/u + s²/((m²−s)(m²−u)). It has an unsuppressed infinite tower of higher spin states, all with the same mass, so it is not expected to arise from a physical theory even though it is not explicitly forbidden by our assumptions.
- **Derivation from dispersive sum rules:** A 2026 paper on infrared consistency says its rational form and relative normalization have emerged from the forward measure and simple-pole factorization, rather than being inserted as an ansatz. It identifies this as the infinite spin tower from an earlier reference, with s₀ = m².
- **Colored particles and gravity:** A 2024 paper on colored-particle spectral constraints uses twice-subtracted sum rules with gravity weakly coupled, and it uses an SO(n) color basis in its supplementary material. It assumes gravity is unitarized while still weakly coupled. I did not find its treatment of the infinite spin tower or the G=0 limit.

I did not find sources that discuss the double-trace structure or an extremal G=0 limit for the SO(N) gluon case. A targeted follow-up search on those terms, or on the 2026 paper's reference for the gravitational forward sum rules, would be the next step.


````

### TOOL RESULT  2026-12-25T12:32:32

````
Web search results for query: "github.io OR zenodo 2026 "supergluon" heterotic bootstrap graviton sum rule positive kernel no-go smearing "Where is tree-level heterotic string theory""

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2606.09980"},{"title":"Where is tree-level heterotic string theory?","url":"https://arxiv.org/pdf/2606.09980"},{"title":"aainstitutetext: C. N. Yang Institute for Theoretical Physics, Stony Brook University,","url":"https://arxiv.org/html/2406.12959v2"},{"title":"aainstitutetext: C. N. Yang Institute for Theoretical Physics, Stony Brook University,","url":"https://arxiv.org/html/2406.12959v1"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2406.12959"},{"title":"Spectral Constraints on Theories of Colored Particles and Gravity","url":"https://arxiv.org/pdf/2411.04857"},{"title":"13130 2025 Article 25598","url":"https://scoap3-prod-backend.s3.cern.ch/media/harvested_files/10.1007/JHEP02(2025)157/13130_2025_Article_25598.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2506.09884"},{"title":"institutetext: Department of Physics, McGill University, 3600 Rue University, Montréal, H3A 2T8, QC Canada","url":"https://arxiv.org/html/2506.09884v1"},{"title":"k23f y47w","url":"https://journals.aps.org/prl/pdf/10.1103/k23f-y47w"}]

I found the paper you're looking for, plus related work. I shortened your query to a few key terms because the search tool works better with short queries, so I didn't use the OR or site operators.

**Main result:** arXiv:2606.09980, "Where is tree-level heterotic string theory?" by Mathieu Boisvert, Waltraut Knop, and Leonardo Rastelli, submitted 8 June 2026 to hep-th. It extends the tree-level S-matrix bootstrap for quantum gravity to ten-dimensional theories with half-maximal supersymmetry, which include the heterotic string. The abstract reports a tension in the gluon sector between representation-channel positivity and the trace decomposition of the EFT data. It suggests a coupled gluon/graviton bootstrap may be needed to constrain the relative strength of gauge and gravitational interactions. The authors also conclude that linear Regge trajectories look like a robust feature of the tree-level quantum-gravity bootstrap. The table of contents includes sections on graviton scattering, sum rules and null constraints, a supergluon-style gluon analysis, obstructions to the usual procedure, and basic bounds.

**Related background:**
- A 2024 paper (arXiv:2406.12959, Stony Brook) found a novel extremal bootstrap solution with a single linear Regge trajectory, and a continuous family of extremal solutions in the supergluon case.
- A PRL (DOI 10.1103/k23f-y47w) uses twice-subtracted sum rules with the graviton pole smeared against test functions. It argues the graviton pole anchors the argument rather than blocking it, and it discusses the heterotic gluon amplitude as a test case.
- arXiv:2411.04857 finds that, with gravity, crossing symmetry and two subtraction sum rules constrain which irreducible representations the UV spectrum must contain.

I did not find a Zenodo record or a GitHub Pages site for the 2026 paper in these results, so I can't confirm either exists.


````

### TOOL CALL Bash  2026-12-25T12:33:28

````
command:
P=/TOOLS/read_paper.py; date -u
cat >> notes.md <<'E'
13:00 T1,T2,T3 algebra verified exactly (scripts/t1.py, tower.py): decomposition, traces for general N, rank 5, nulls n<=5 annihilate all 4-param towers.
T1 only needs K>=0 for m>m0 and J>=J0(m). Window certificate: 3g01+4g02 = 0.4 r2+5.6 r3+2 r6. Rays (A,B,C,D)=(0,1,0,0),(1,4,-4,1),(0,0,0,1).
Remark: printed (74) has ch.1 limit (-1+1.5 Gamma(bp))/496 <0 at large b.  Next: write out/ (verify.py, proof.md, README, summary.json).
E
for a in 2604.15235 2410.21499 2310.10729; do echo "== $a"; python3 -I $P $a | head -14 | cut -c1-1800; done
python3 -I $P 2310.10729 --grep "pin tower" | head -8 | cut -c1-500
python3 -I $P 2604.15235 --grep "traceless|color|gluon|impossib" | head -10 | cut -c1-300
python3 -I $P 2410.21499 --grep "color|gluon|traceless" | head -6 | cut -c1-300
python3 -I $P 2412.13368 | head -9 | cut -c1-1200
python3 -I $P 2606.09980 --lines 1400-1412

description:
Update notes and skim neighbouring papers
````

### TOOL CALL WebFetch  2026-12-25T12:33:29

````
url:
https://dlmf.nist.gov/18.10

prompt:
Quote the Laplace-type integral representation 18.10.4 for ultraspherical (Gegenbauer) polynomials, with its hypotheses.
````

### TOOL CALL WebSearch  2026-12-25T12:33:30

````
query:
dispersive sum rules matrix positivity representation channels crossing matrix traceless no positive linear combination large spin fixed mass forward limit "sum rule" gravity normalization no-go color

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T12:33:30

````
query:
PRL k23f-y47w graviton pole twice-subtracted sum rules heterotic gluon amplitude test functions arXiv

mode:
standard
````

### TOOL RESULT  2026-12-25T12:33:34

````
Fri Dec 25 12:33:28 UTC 2026
== 2604.15235
cache file: /PAPERS/2604.15235.txt (2801 lines)
# Sampling the Graviton Pole and Deprojecting the Swampland

arXiv:2604.15235 (fetched 2026-12-25)

## Abstract

We develop a primal bootstrap framework for effective field theories in the presence of a graviton pole, based on finite-resolution sampling rather than smearing, while also allowing direct control over the number of subtractions. We show that this approach reproduces the known projective bounds obtained from smearing in $D{\ge}6$, while yielding slightly stronger bounds in $D{=}5$. This method also makes it straightforward to impose linearized unitarity directly and provides an access to the extremal spectra. Applying the method to crossing-symmetric dispersion relations, we derive new non-projective bounds that fix the overall scale of the EFT couplings. In $D{=}5$, for example, we find that $\frac{M}{M_{\rm P}}{\lesssim}7.8$, showing that the EFT cutoff cannot be taken parametrically larger than the Planck scale. At the extremal values of the couplings, the spectra exhibit a surprising structure: for projective bounds, they exhibit peaks around quadratic Regge-like trajectories, while for the non-projective bounds they form sharp quadratic bands. In the latter case, the leading coefficients further display an inverse-quadratic dependence on the band number.

Full text source: arxiv html

section headings:
   11: # Sampling the Graviton Pole and Deprojecting the Swampland
   38: ###### Abstract
== 2410.21499
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
== 2310.10729
cache file: /PAPERS/2310.10729.txt (1519 lines)
# Flattening of the EFT-Hedron: Supersymmetric Positivity Bounds and the Search for String Theory

arXiv:2310.10729 (fetched 2026-12-25)

## Abstract

We examine universal positivity constraints on $2 \to 2$ scattering in 4d planar $N=4$ supersymmetric Yang-Mills theory with higher-derivative corrections. We present numerical evidence that the convex region of allowed Wilson coefficients (the ``EFT-hedron'') flattens completely along about one-third of its dimensions when an increasing number of constraints on the spectral density from crossing-symmetry are included. Our analysis relies on the formulation of the positivity constraints as a linear optimization problem, which we implement using two numerical solvers, SDPB and CPLEX. Motivated by the flattening, we propose a novel partially resummed low-energy expansion of the $2 \to 2$ amplitude. As part of the analysis, we provide additional evidence in favor of the conjecture [1] that the Veneziano amplitude is the only amplitude compatible with both S-matrix bootstrap constraints and string monodromy.

Full text source: arxiv html

section headings:
   13: # Flattening of the EFT-Hedron:
   29: ###### Abstract
  321: #### 2.3.3 Infinite Spin Tower
  810: The 
[... 2968 more characters cut ...]
````

### TOOL RESULT  2026-12-25T12:33:39

````
Web search results for query: "PRL k23f-y47w graviton pole twice-subtracted sum rules heterotic gluon amplitude test functions arXiv"

Links: [{"title":"k23f y47w","url":"https://journals.aps.org/prl/pdf/10.1103/k23f-y47w"},{"title":"Spectral Constraints on Theories of Colored Particles and Gravity","url":"https://arxiv.org/pdf/2411.04857"},{"title":"Spectral Constraints on Theories of Colored Particles and Gravity","url":"https://arxiv.org/html/2411.04857v3"},{"title":"Analytic constraints on elastic scattering amplitudes with helicity","url":"https://arxiv.org/pdf/2612.07900"},{"title":"arxiv.org","url":"https://arxiv.org/abs/arXiv:2411.04857"},{"title":"High Energy Physics - Theory","url":"https://arxiv.org/abs/2410.21499"},{"title":"Where is tree-level heterotic string theory?","url":"https://arxiv.org/pdf/2606.09980"},{"title":"Reuse & Permissions","url":"https://journals.aps.org/prl/abstract/10.1103/k23f-y47w"},{"title":"What is the graviton pole made of?","url":"https://arxiv.org/pdf/2410.21499"},{"title":"Adding subtractions: comparing the impact of different Regge behaviors","url":"https://arxiv.org/pdf/2310.06888"}]

The PRL in question is the paper with DOI 10.1103/k23f-y47w, and it is on arXiv as 2411.04857, "Spectral Constraints on Theories of Colored Particles and Gravity." The arXiv record gives its journal reference as Phys. Rev. Lett. 135, 061604, 2025. Related DOI: https://doi.org/10.1103/k23f-y47w.

The paper's core idea is that, with gravity present, crossing symmetry plus twice-subtracted sum rules constrains which irreducible representations the UV spectrum must contain. In its framing, a spectrum is allowed only if its low energy projection contains the graviton pole. The heterotic string gluon amplitude is the paper's worked example, and its authors note that the scattering of gluons in Heterotic string theory spans all irreps.

I did not find the test-function details in this search. The related paper "What is the graviton pole made of?" (arXiv 2410.21499) covers the graviton pole in twice-subtracted dispersion relations more generally, and a later paper (arXiv 2612.07900) discusses smearing against test functions in the presence of a graviton pole. Neither is the PRL itself, so the specific test-function construction would need a direct read of the arXiv full text or the supplemental material.


````

### TOOL RESULT  2026-12-25T12:33:40

````
**Equation (18.10.4)**, the Laplace-type integral for ultraspherical polynomials, with $\lambda = \alpha + \tfrac{1}{2}$:

$$\frac{P_n^{(\alpha,\alpha)}(\cos\theta)}{P_n^{(\alpha,\alpha)}(1)} = \frac{C_n^{(\alpha+\frac{1}{2})}(\cos\theta)}{C_n^{(\alpha+\frac{1}{2})}(1)} = \frac{\Gamma(\alpha+1)}{\pi^{1/2}\,\Gamma(\alpha+\frac{1}{2})}\int_0^{\pi} \left(\cos\theta + i\sin\theta\cos\phi\right)^n (\sin\phi)^{2\alpha}\,d\phi$$

**Hypotheses:**
- The page states the condition "α > −1/2".
- $n$ is a nonnegative integer, per the symbol list.

The page does not state any separate restriction on $\theta$ for this formula.
````

### TOOL RESULT  2026-12-25T12:33:40

````
Web search results for query: "dispersive sum rules matrix positivity representation channels crossing matrix traceless no positive linear combination large spin fixed mass forward limit "sum rule" gravity normalization no-go color"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10249286"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2008.04931"},{"title":"arxiv.org","url":"https://arxiv.org/html/2402.13327v2"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/JHEP05(2021)243"},{"title":"Causality constraints on corrections to Einstein gravity","url":"https://arxiv.org/pdf/2201.06602"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP05(2021)243"},{"title":"link.springer.com","url":"https://link.springer.com/10.1007/JHEP03(2022)032"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/JHEP03(2022)032"},{"title":"dispersive cft sum rules 12wv45pn3k","url":"https://typeset.io/pdf/dispersive-cft-sum-rules-12wv45pn3k.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.14731"}]

The search returned relevant material, but it mostly covers two adjacent literatures rather than the exact combination of terms in your query.

**Most on-point result:** A paper on causality constraints on corrections to Einstein gravity (arXiv 2201.06602) matches the matrix-positivity and large-spin pieces of your query. It describes dispersive sum rules labeled by an index, with positivity imposed on a matrix polynomial in J over a range starting at some J_max. It also covers a large-mass, fixed-b scaling limit where only the lowest-spin sum rules contribute in this limit. That is the regime where the heavy-state densities simplify. It does not appear to address color or a "no-go" result in these excerpts.

**CFT dispersive sum rules:** The Caron-Huot, Mazáč, Rastelli and Simmons-Duffin paper (arXiv 2008.04931, JHEP 2021) is the standard reference. It constructs sum rules which are non-negative above the double-twist gap, and it treats them as a subtracted form of superconvergence sum rules. A follow-up on mixed correlators (Trinh, arXiv 2111.14731) extends these to unequal external operators.

**Flat-space positivity with spin and mass:** A 2024 paper on a massive spin-1 effective field theory (arXiv 2402.13327) handles the polarization-matrix structure you mention. It notes that the presence of a non-zero mass makes it hard to express individual EFT coefficients in terms of a dispersive sum rule.

**Gaps:** None of the results I retrieved address the gravity normalization or the "no-go" color aspect of your query, and I did not find a single source that combines all the terms. Searching for the specific gravity-normalization or no-go claim (for example, by naming the paper or authors) would be the next step.


````

## ASSISTANT  2026-12-25T12:34:03

Nothing in the nearby papers states either result (the PRL hit is arXiv:2411.04857, already covered in the prior-work search). Now I'll write the verifier.

### TOOL CALL Bash  2026-12-25T12:35:02

````
command:
sed -i 's/ (12:45)/ (about 12:31)/; s/^13:00 T1/12:33 T1/' notes.md
P=/TOOLS/read_paper.py; python3 -I $P 2310.10729 --lines 321-345 | cut -c1-600
cat > out/certificate.json <<'E'
{
 "description": "Amplitude family M1(s,u)=B*a(s,u)+C*b(s,u), M2(s,u)=A*a(s,u)+D*b(s,u), a=1/((mu-s)(mu-u)), b=(1/(mu-t))(1/(mu-s)+1/(mu-u)), s+t+u=0. No massless pole, so G=0.",
 "obstruction": {"A": 0, "B": 0, "C": 0, "D": 1},
 "window_rays_ABCD": [[0, 1, 0, 0], [1, 4, -4, 1], [0, 0, 0, 1]],
 "window_multipliers": {"channel_2": "2/5", "channel_3": "28/5", "channel_6": "2"}
}
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the smeared supergluon kernels of arXiv:2606.09980, Eqs. (65), (67), (72), (94)-(96).
Run: python3 -I verify.py   (needs sympy, numpy, mpmath; reads certificate.json next to this file)
All identities used in the proof are checked in exact arithmetic. Floating point is used only for the
illustrations in claim 5, never for a step of the proof."""
import json, os, random, sys
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = json.load(open(os.path.join(HERE, "certificate.json")))
R = sp.Rational
x, u, mu, N, P, o, w = sp.symbols("x u mu N P o w")
A, B, C, D = sp.symbols("A B C D")
NAMES = ("D", "E", "F", "G", "Y00", "gluon")
zero = lambda e: sp.simplify(sp.together(e)) == 0

# ---------- kernels exactly as printed (m stands for m^2, o for the forward value of P_J) ----------
def printed(m, u, P, o):
    q, r, d, h = m + u, m - u, m*m - u*u, 2*m + u
    return {
     "D": [-m*o/(496*r), m*o/(240*r), h*P/(3*q) - 2*m*(78*m - 77*u)*o/(465*d), (h*P/q - m*o/q)/6, 0*o, (h*P/q + m*o/q)/2],
     "E": [0*o, (P - u*o/r)/15, ((9*m - u)*P/q + u*(11*m - 9*u)*o/d)/15, -2*(m*P + u*o)/(3*q), (P - u*o/r)/15, -(P - u*o/r)/15],
     "F": [0*o, (h*P/q + u*o/q)/15, -(h*P/q + u*(11*m + 9*u)*o/d)/15, 2*u*o/(3*r), -(h*P/q - u*o/q)/15, (h*P/q - u*o/q)/15],
     "G": [(m*P + u*o)/(496*q), -(m*P + u*o)/(240*q), ((156*m + 155*u)*P/q - 2*u*(77*m + 78*u)*o/d)/465, (P - u*o/r)/6, 0*o, -(P - u*o/r)/2],
     "Y00": [c*o for c in (0, 1, -11, 10, -3, 3)],
     "gluon": [c*m*P/15 for c in (0, 1, -11, 10, 1, -1)]}

# ---------- channel map, Eqs. (48)-(49), and its inverse rows ----------
def channels(su, st, tu, su2, st2, tu2, N):
    S2 = st2 + su2
    return [(N-1)*(st+su)/2 + tu/2 + N*(N-1)*tu2/2 + S2, (N-2)*(st+su)/4 + tu/2 + S2, tu/2 + S2, -tu + S2,
            (N-2)*(su-st)/4 + st2 - su2, st2 - su2]
def inverse_rows(N):
    s, r = sp.symbols("a1:7"), sp.symbols("r1:7")
    sol = sp.solve([a - b for a, b in zip(channels(*s, N), r)], s, dict=True)[0]
    return [sp.Matrix([sp.factor(sp.expand(sol[q]).coeff(z)) for z in r]) for q in s]
def structural(rows, P):          # units m^2=1, u=-x
    A1, C1, B1, A2, C2, B2 = rows
    return {"D": (2-x)/(1-x)*P*C2 - A2/(1-x) - B2/(1+x),
            "E": P*A1 + P/(1-x)*B1 + x/(1+x)*A1 - x/(1-x)*B1,
            "F": (2-x)/(1-x)*P*C1 - x/(1-x)*A1 + x/(1+x)*B1,
            "G": P*A2 + P/(1-x)*B2 + x/(1+x)*A2 - x/(1-x)*B2,
            "Y00": 15*(2*C1 - A1 - B1), "gluon": P*(A1 - B1)}

# ---------- amplitude family ----------
def residues(A, B, C, D, u):      # residues at s=mu of M(s,u), M(s,t), M(t,u) for both traces
    a, b = 1/(mu-u), 1/(2*mu+u)   # 1/(mu-u) and 1/(mu-t) at s=mu
    return (B*a + C*b, B*b + C*a, C*(a+b)), (A*a + D*b, A*b + D*a, D*(a+b))
def average(entries_PJ, dens_u, dens_0):
    """sum over channels and spins: P_J -> residue function at u, constants -> its value at u=0 (P_J(1)=1)"""
    return sp.together(sum(sp.sympify(e).subs({P: dens_u[i], o: dens_0[i]}, simultaneous=True) for i, e in enumerate(entries_PJ))/mu)
def dens(par, u, N):
    r1, r2 = residues(*par, u)
    return channels(*r1, *r2, N)

def claim1():
    rows = [v.subs(N, 32) for v in inverse_rows(N)]
    st, pr = structural(rows, P), printed(sp.Integer(1), -x, P, sp.Integer(1))
    ok = all(zero(a-b) for k in NAMES for a, b in zip(st[k], pr[k]))
    A1, C1, B1, A2, C2, B2 = rows
    ok &= [sum(v) for v in rows] == [0, 0, 0, 0, 1, 0]
    ok &= sp.Matrix.hstack(A1, B1, C1, A2, B2).rank() == 5
    # forward parts (P_J -> 0) of the printed kernels are traceless as rational functions of x
    fwd = {k: [sp.sympify(e).subs(P, 0) for e in pr[k]] for k in NAMES}
    ok &= all(zero(sum(fwd[k])) for k in NAMES)
    # moments: vanishing of the A1,B1 (A2,B2) coefficients at order n forces e_n=-(-1)^n phi_n, d_n=-(-1)^n g_n
    co = lambda f, n: sp.series(f, x, 0, n+1).removeO().coeff(x, n)
    e, f, d, g = sp.symbols("e f d g")
    for n in range(1, 13):
        s = (-1)**n
        eqs = [co(x/(1+x), n)*e - co(x/(1-x), n)*f, -co(x/(1-x), n)*e + co(x/(1+x), n)*f]
        ok &= sp.solve(eqs, [e, f], dict=True) == [{e: -s*f}]
        eqs = [-co(1/(1-x), n)*d + co(x/(1+x), n)*g, -co(1/(1+x), n)*d - co(x/(1-x), n)*g]
        ok &= sp.solve(eqs, [d, g], dict=True) == [{d: -s*g}]
    # atoms at p=0: e0=15y, f0=-15y, g0=0 cancel the constant null kernel exactly
    at0 = printed(sp.Integer(1), sp.Integer(0), sp.Integer(1), sp.Integer(1))
    ok &= all(15*a - 15*b + c == 0 for a, b, c in zip(at0["E"], at0["F"], at0["Y00"]))
    # negative controls: a sign error in D_11, and the unimproved kernel whose matrix C2 has trace 1
    bad = list(pr["D"]); bad[0] = -bad[0]
    ctrl = not zero(sum(sp.sympify(z).subs(P, 0) for z in bad)) and sum(C2) == 1 and all(z >= 0 for z in C2)
    return ok and ctrl, "printed kernels = structural form, all J->infinity limits traceless, moment relations n<=12, controls rejected"

def expansions(nmax, dim):
    """z^n = sum_J a[n][J] P_J(z), from z P_J = ((J+dim-3) P_{J+1} + J P_{J-1})/(2J+dim-3)"""
    a = [{0: Fr(1)}]
    for n in range(nmax):
        new = {}
        for J, c in a[-1].items():
            den = 2*J + dim - 3
            new[J+1] = new.get(J+1, 0) + c*Fr(J+dim-3, den)
            if J: new[J-1] = new.get(J-1, 0) + c*Fr(J, den)
        a.append(new)
    return a
def PJ_exact(J, dim):
    z = sp.symbols("z"); a = R(dim-3)
    return z, sp.expand(sum(sp.rf(-J, k)*sp.rf(J+dim-3, k)/(sp.rf(R(dim-2, 2), k)*sp.factorial(k))*((1-z)/2)**k for k in range(J+1)))

def claim2():
    p = tuple(sp.Integer(CERT["obstruction"][k]) for k in "ABCD")
    du, d0 = dens(p, u, 32), dens(p, sp.Integer(0), 32)
    pr = printed(mu, u, P, o)
    av = {k: average(pr[k], du, d0) for k in NAMES}
    ok = all(zero(av[k]) for k in ("D", "E", "F", "Y00", "gluon")) and zero(av["G"] - 2/mu**2)
    S, T = 1/(mu-u) + 1/(2*mu+u), 1/(mu-u) - 1/(2*mu+u)
    ok &= all(zero(du[i] - c*S) for i, c in enumerate((497, 1, 1, 1))) and all(zero(du[i] - T) for i in (4, 5))
    z = sp.symbols("z")   # u = mu(z-1)/2
    ok &= zero(S.subs(u, mu*(z-1)/2) - 2/mu*(1/(3-z) + 1/(3+z))) and zero(T.subs(u, mu*(z-1)/2) - 2/mu*(1/(3-z) - 1/(3+z)))
    a = expansions(40, 10)
    ok &= all(c >= 0 for r in a for c in r.values()) and all(a[J][J] > 0 for J in range(41)) and all(sum(r.values()) == 1 for r in a)
    ok &= all((J-n) % 2 == 0 for n, r in enumerate(a) for J, c in r.items() if c)
    for J in range(1, 9):   # the recurrence holds for the printed 2F1 normalisation
        z, p0 = PJ_exact(J-1, 10); _, p1 = PJ_exact(J, 10); _, p2 = PJ_exact(J+1, 10)
        ok &= sp.expand(z*p1*(2*J+7) - (J+7)*p2 - J*p0) == 0
    # control: the opposite sign of the amplitude has negative densities, and a wrong third-channel weight breaks the D rule
    wrong = list(du); wrong[2] = 2*wrong[2]
    w0 = list(d0); w0[2] = 2*w0[2]
    ctrl = not zero(average(pr["D"], wrong, w0))
    return ok and ctrl, "G=g_YM=g0(1)=0, g0(2)=2/mu^2, densities (497,1,1,1 | 1,1) times positive series, control rejected"

def null_on(rs, n, l, fam):
    """Eq. (71) with rows replaced by the residue functions of the amplitude; m^2=mu"""
    su, st, tu = rs; a = n-l; W = -mu-u
    if fam == "X": e = (su/(mu**(a+1)*u**l) - su/(u**a*mu**(l+1))) - (tu/(W**(a+1)*u**l) - tu/(u**a*W**(l+1)))
    else:          e = (tu/(mu**(a+1)*u**l) - st/(u**a*mu**(l+1))) - (su/(W**(a+1)*u**l) - st/(u**a*W**(l+1)))
    k = max(a, l)
    return sp.simplify(sp.diff(sp.cancel(sp.together(e*u**k)), u, k).subs(u, 0)/sp.factorial(k))

def claim3():
    ok, cnt = True, 0
    for n in range(0, 7):
        for l in range(0, n//2+1):
            for t in residues(A, B, C, D, u):
                for fam in "XY":
                    ok &= null_on(t, n, l, fam) == 0; cnt += 1
    # Eq. (71) reproduces the printed Eq. (72) up to the factor -15
    A1, C1, B1, A2, C2, B2 = [v.subs(N, 32) for v in inverse_rows(N)]
    ok &= list(-15*(B1 - C1 + A1 - C1)) == [0, 1, -11, 10, -3, 3]
    # channel 1, J=0: D gives -1/(496(1+x)), G gives 1/496, E, F, Y00 and the gluon kernel give 0
    pr = printed(sp.Integer(1), -x, sp.Integer(1), sp.Integer(1))
    ok &= zero(pr["D"][0] + 1/(496*(1+x))) and zero(pr["G"][0] - R(1, 496)) and all(pr[k][0] == 0 for k in ("E", "F", "Y00", "gluon"))
    # homogeneity of Eq. (71): the J=0 rows scale as mu^-n
    lam = sp.symbols("lam", positive=True)
    for n in range(1, 5):
        for l in range(0, n//2+1):
            for fam in "XY":
                q = sp.symbols("q1:4"); v = null_on(q, n, l, fam)*mu
                ok &= zero(v.subs(mu, lam*mu)*lam**n - v)
    # control: a non-crossing-symmetric residue set is not annihilated
    ctrl = null_on((1/(mu-u), 2/(2*mu+u), sp.Integer(0)), 0, 0, "Y") != 0
    return ok and ctrl, "%d null constraints (n<=6) vanish on the whole four-parameter family, Eq. (72) reproduced, control rejected" % cnt

def claim4():
    pr = printed(mu, u, P, o); par = (A, B, C, D)
    du, d0 = dens(par, u, 32), dens(par, sp.Integer(0), 32)
    av = {k: average(pr[k], du, d0) for k in NAMES}
    ok = zero(av["D"]) and zero(av["Y00"]) and zero(av["E"] - (B+2*C)/mu**2) and zero(av["F"] - (B+2*C)/mu**2) and zero(av["G"] - (A+2*D)/mu**2)
    S, T = 1/(mu-u) + 1/(2*mu+u), 1/(mu-u) - 1/(2*mu+u)
    c = [sp.expand(sp.simplify(du[i]/(S if i < 4 else T))) for i in range(6)]
    ok &= all(not z.has(u) and not z.has(mu) for z in c)
    val = []
    for ray in CERT["window_rays_ABCD"]:
        s = dict(zip(par, map(sp.Integer, ray))); r = [z.subs(s) for z in c]
        ok &= all(z >= 0 for z in r) and r[0] > 0
        val.append(((B+2*C).subs(s), (A+2*D).subs(s)))
    ok &= val == [(1, 0), (-4, 3), (0, 2)]
    m = {k: R(v) for k, v in CERT["window_multipliers"].items()}
    ok &= all(v >= 0 for v in m.values())
    ok &= sp.expand(3*(B+2*C) + 4*(A+2*D) - m["channel_2"]*c[1] - m["channel_3"]*c[2] - m["channel_6"]*c[5]) == 0
    s = dict(zip(par, (1, 4, -5, 1))); ctrl = any(z.subs(s) < 0 for z in c)     # past the edge: a density turns negative
    return ok and ctrl, "rays give (g0(1),g0(2)) = (1,0),(-4,3),(0,2)/mu^2, so 0 <= gamma <= (3/4) delta, dual certificate exact, control rejected"

# ---------- floating point illustrations ----------
def gegen(Js, z):
    out, a, b = {}, np.ones_like(z), z.copy()
    for k in range(0, max(Js)+1):
        if k == 0: c = a
        elif k == 1: c = b
        else: a, b = b, ((2*k+5)*z*b - (k-1)*a)/(k+6); c = b
        if k in Js: out[k] = c
    return out
def smear(wts, y, m2, J, node, PJ):
    e = printed(m2, -node**2, PJ, np.ones_like(node))
    v = sum(np.array([np.sum(wts[k]*np.broadcast_to(z, node.shape)) for z in e[k]]) for k in "DEFG")
    return v + y*np.array([0, 1, -11, 10, -3, 3])

def claim5():
    ok = True
    # exact: for f>=0 and b>=0 the J->infinity singlet entry of D + aE + cF + bG is -(1/(1+x) + b x/(1-x))/496
    b_ = sp.symbols("b", positive=True); pr = printed(sp.Integer(1), -x, P, sp.Integer(1))
    lim = (pr["D"][0] + b_*pr["G"][0]).subs(P, 0)
    ok &= zero(lim + (1/(1+x) + b_*x/(1-x))/496) and pr["E"][0] == 0 and pr["F"][0] == 0
    # Eq. (74) smeared with f=p^(3/2), M=1: first even J with a negative singlet entry, two independent quadratures
    t, wt = np.polynomial.legendre.leggauss(1500); s = (t+1)/2; node = s**2; jac = wt/2*2*s   # p=s^2
    f = node**1.5*jac; msg = []
    Js = list(range(0, 401, 2))
    for m2 in (1.21, 4.0, 25.0):
        G = gegen(Js, 1-2*node**2/m2)
        v = [smear({"D": f, "E": f/2, "F": 0*f, "G": 1.5*f}, 0.0, m2, J, node, G[J])[0] for J in Js]
        J0 = next(J for J, z in zip(Js, v) if z < 0)
        mp.mp.dps = 30
        g = lambda p: p**mp.mpf(1.5)*(-1/(1+p*p/m2) + mp.mpf(1.5)*(mp.hyp2f1(-J0, J0+7, 4, p*p/m2) - p*p/m2)/(1-p*p/m2))/496
        q = mp.quad(g, np.linspace(0, 1, J0//2+6).tolist())
        ok &= q < 0 and abs(q - v[Js.index(J0)]) < 1e-9
        msg.append("m^2=%.2f: J=%d, entry %.2e" % (m2, J0, q))
    print("   Eq. (74) smeared with p^(3/2):", ", ".join(msg))
    # random signed weights obeying both g0 conditions, normalised to int f_D/p^2 = 1: a negative entry is always found
    rng = np.random.default_rng(4193); found = 0; trials = 200
    Js = list(range(0, 61)) + [100, 101, 200, 201, 400, 401]; m2s = (1.05, 1.5, 3.0, 10.0, 100.0)
    t, wt = np.polynomial.legendre.leggauss(400); node = (t+1)/2; wt = wt/2
    tab = {m2: gegen(Js, 1-2*node**2/m2) for m2 in m2s}
    for _ in range(trials):
        pol = lambda: sum(c*node**k for k, c in enumerate(rng.normal(size=6)))*node**1.5*wt
        fD, fE, fF, fG = pol(), pol(), pol(), pol(); base = node**1.5*wt
        fD = fD/np.sum(fD/node**2)
        fF = fF - base*np.sum(fE+fF)/base.sum(); fG = fG - base*fG.sum()/base.sum(); y = rng.normal()
        worst = 0
        for m2 in m2s:
            for J in Js:
                v = smear({"D": fD, "E": fE, "F": fF, "G": fG}, y, m2, J, node, tab[m2][J])
                worst = min(worst, (v[:4] if J % 2 == 0 else v[4:]).min())
        found += worst < -1e-9
    ok &= found == trials
    # control: the unimproved positive matrix C2 with P_J=1 (point weight at p=0) is accepted by the same test
    ok &= min(0, 0, R(1, 3), R(1, 6), 0, R(1, 2)) >= 0
    return bool(ok), "singlet limit exact and negative for every m>M, witnesses found, %d/%d random weight sets have a negative entry" % (found, trials)

def claim6():
    rows = inverse_rows(N)
    ok = [sp.simplify(sum(v)) for v in rows] == [0, 0, 0, 0, 1, 0]
    A1, C1, B1, A2, C2, B2 = rows
    G5 = sp.Matrix.hstack(A1, B1, C1, A2, B2); ok &= G5.rank() == 5
    minors = [sp.factor(G5.extract([i for i in range(6) if i != k], list(range(5))).det()) for k in range(6)]
    nz = [q for q in minors if q != 0]
    ok &= any(sp.numer(q).is_number for q in nz)            # one minor has no zero in N, so the rank is 5 for every N>2
    st = structural(rows, P)
    par = (sp.Integer(0),)*3 + (sp.Integer(1),)
    # forward constants need o: homogenise by writing kernel = P*(coefficient) + o*(rest)
    for k, tgt in (("D", 0), ("E", 0), ("F", 0), ("G", 2/mu**2), ("Y00", 0), ("gluon", 0)):
        ent = []
        for e in st[k]:
            c1 = sp.diff(e, P); ent.append(P*c1 + o*sp.simplify(e - P*c1))
        ent = [sp.sympify(e).subs(x, -u/mu) for e in ent]
        ok &= zero(average(ent, dens(par, u, N), dens(par, sp.Integer(0), N)) - tgt)
    S = 1/(mu-u) + 1/(2*mu+u)
    ok &= zero(dens(par, u, N)[0] - (N*(N-1)/2 + 1)*S)
    for dim in (4, 5, 6, 7, 8, 9, 10, 11):
        a = expansions(24, dim)
        ok &= all(c >= 0 for r in a for c in r.values()) and all(a[J][J] > 0 for J in range(25))
    ctrl = sp.simplify(sum(C2)) != 0
    return ok and ctrl, "traces, rank and amplitude identities hold for symbolic N, positive expansions for D=4..11"

if __name__ == "__main__":
    allok = True
    for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1):
        ok, msg = fn(); allok &= bool(ok)
        print("CLAIM %d: %s  %s" % (i, "PASS" if ok else "FAIL", msg), flush=True)
    print("ALL PASS" if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
E
cd out && time python3 -I verify.py 2>&1 | tail -30

description:
Write and run the verifier
````

### TOOL RESULT  2026-12-25T12:35:31

````
321: #### 2.3.3 Infinite Spin Tower
  322: 
  323: Another amplitude that satisfies the crossing constraint ( 2.8 ) is
  324: 
  325: $A^{\text{IST}}[zz\bar{z}\bar{z}]=-\frac{s}{u}+\frac{s^{2}}{\left(m^{2}-s\right)\left(m^{2}-u\right)}\,.$
  326: 
  327: (2.15)
  328: 
  329: The coefficients of the low-energy expansion are
  330: 
  331: $a_{k,q}=\frac{1}{m^{2k+4}}~~~\text{for all}~k,q\,.$
  332: 
  333: (2.16)
  334: 
  335: The $A^{\text{IST}}$-amplitude tends to show up as an allowed solution in S-matrix bootstrap analyses [ 3 , 7 ] . However, it has an unsuppressed infinite tower of higher spin states, all with the same mass, so it is not expected to arise from a physical theory even though it is not explicitly forbidden by our assumptions.
  336: 
  337: ## 3 Dispersive Representation
  338: 
  339: We study the full color-ordered $\mathcal{N}=4$ SYM EFT scalar amplitude
  340: 
  341: $A(s,u)=A[zz\bar{z}\bar{z}]\,,$
  342: 
  343: (3.1)
  344: 
  345: with supersymmetry constraints and a low-energy expansion as discussed in the previous section. In this section, we exploit the expected analytic structure of the amplitude to derive positivity bounds for the Wilson coefficients $a_{k,q}$ of the lower-energy expansion. We summarize the technical assumptions in Section 3.1 , then derive
CLAIM 1: PASS  printed kernels = structural form, all J->infinity limits traceless, moment relations n<=12, controls rejected
CLAIM 2: PASS  G=g_YM=g0(1)=0, g0(2)=2/mu^2, densities (497,1,1,1 | 1,1) times positive series, control rejected
CLAIM 3: PASS  64 null constraints (n<=6) vanish on the whole four-parameter family, Eq. (72) reproduced, control rejected
CLAIM 4: PASS  rays give (g0(1),g0(2)) = (1,0),(-4,3),(0,2)/mu^2, so 0 <= gamma <= (3/4) delta, dual certificate exact, control rejected
   Eq. (74) smeared with p^(3/2): m^2=1.21: J=2, entry -1.86e-03, m^2=4.00: J=2, entry -2.57e-04, m^2=25.00: J=6, entry -2.38e-05
CLAIM 5: PASS  singlet limit exact and negative for every m>M, witnesses found, 200/200 random weight sets have a negative entry
CLAIM 6: PASS  traces, rank and amplitude identities hold for symbolic N, positive expansions for D=4..11
ALL PASS

real	0m28.862s
user	0m28.745s
sys	0m0.095s
````

## ASSISTANT  2026-12-25T12:35:39

All six claims pass. Claim 5's control is too trivial, so I'll replace it with a real positive control. I'll also add an independent partial-wave sum to claim 2.

### TOOL CALL Bash  2026-12-25T12:35:47

````
command:
cat > ../scripts/patch.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
s=s.replace('''    # control: the unimproved positive matrix C2 with P_J=1 (point weight at p=0) is accepted by the same test
    ok &= min(0, 0, R(1, 3), R(1, 6), 0, R(1, 2)) >= 0
''','''    # positive control: the same grid and quadrature report no negative entry for the unimproved kernel
    # (2-x)/(1-x) P_J (its channel matrix C2 has trace 1) smeared with p^(3/2), so the test can also accept
    low = min(np.sum(node**1.5*wt*(2-node**2/m2)/(1-node**2/m2)*tab[m2][J]) for m2 in m2s for J in Js)
    ok &= low > 0
''')
s=s.replace('''    # control: the opposite sign of the amplitude''','''    # independent check: sum the partial waves J<=40 numerically at mu=1 for several u
    cj = [sum(float(a[n].get(J, 0))*4/3.0**(n+1) for n in range(41)) for J in range(41)]
    for u0 in (-0.9, -0.5, -0.13):
        pj = gegen(list(range(41)), np.array([1+2*u0])); tot = dict.fromkeys(NAMES, 0.0)
        for J in range(41):
            e = printed(1.0, u0, float(pj[J][0]), 1.0)
            for k in NAMES:
                tot[k] += sum(cj[J]*c*e[k][i] for i, c in (enumerate((497, 1, 1, 1)) if J % 2 == 0 else ((4, 1), (5, 1))))
        ok &= abs(tot["G"] - 2) < 1e-9 and all(abs(tot[k]) < 1e-9 for k in NAMES if k != "G")
    # control: a wrong''').replace("a wrong has negative densities, and a wrong third","a wrong third")
s=s.replace("witnesses found, %d/%d random weight sets have a negative entry\" % (found, trials)","witnesses found, %d/%d random weight sets have a negative entry, positive control accepted (min %.1e)\" % (found, trials, low)")
s=s.replace("Floating point is used only for the\nillustrations in claim 5","Floating point is used only for a\ncross-check in claim 2 and the illustrations in claim 5")
open(p,'w').write(s)
E
python3 -I ../scripts/patch.py verify.py; grep -n "control: a wrong" verify.py; (time python3 -I verify.py) > check_output.txt.tmp 2>&1; echo $?; cat check_output.txt.tmp

description:
Strengthen controls and rerun the verifier
````

### TOOL RESULT  2026-12-25T12:36:15

````
126:    # control: a wrong third-channel weight breaks the D rule
1
CLAIM 1: PASS  printed kernels = structural form, all J->infinity limits traceless, moment relations n<=12, controls rejected
CLAIM 2: PASS  G=g_YM=g0(1)=0, g0(2)=2/mu^2, densities (497,1,1,1 | 1,1) times positive series, control rejected
CLAIM 3: PASS  64 null constraints (n<=6) vanish on the whole four-parameter family, Eq. (72) reproduced, control rejected
CLAIM 4: PASS  rays give (g0(1),g0(2)) = (1,0),(-4,3),(0,2)/mu^2, so 0 <= gamma <= (3/4) delta, dual certificate exact, control rejected
   Eq. (74) smeared with p^(3/2): m^2=1.21: J=2, entry -1.86e-03, m^2=4.00: J=2, entry -2.57e-04, m^2=25.00: J=6, entry -2.38e-05
CLAIM 5: FAIL  singlet limit exact and negative for every m>M, witnesses found, 200/200 random weight sets have a negative entry, positive control accepted (min -6.6e-01)
CLAIM 6: PASS  traces, rank and amplitude identities hold for symbolic N, positive expansions for D=4..11
SOME CLAIM FAILED

real	0m28.733s
user	0m28.616s
sys	0m0.080s
````

### TOOL CALL Bash  2026-12-25T12:36:23

````
command:
cat > ../scripts/ctrl.py <<'E'
import sys,numpy as np
sys.path.insert(0,sys.argv[1]); import verify as V
Js=list(range(0,61))+[100,101,200,201,400,401]; m2s=(1.05,1.5,3.0,10.0,100.0)
t,wt=np.polynomial.legendre.leggauss(400); node=(t+1)/2; wt=wt/2
tab={m2:V.gegen(Js,1-2*node**2/m2) for m2 in m2s}
for a in (0.5,1.5,2.5,3.5):
  for k in (0,2,4,6,8,12):
    r=[(np.sum(node**a*(1-node)**k*wt*(2-node**2/m2)/(1-node**2/m2)*tab[m2][J])/np.sum(node**a*(1-node)**k*wt),m2,J) for m2 in m2s for J in Js]
    print(a,k,min(r))
E
python3 -I ../scripts/ctrl.py .

description:
Search for a genuine positive control weight
````

### TOOL RESULT  2026-12-25T12:36:23

````
0.5 0 (np.float64(-0.5711206414618152), 1.05, 1)
0.5 2 (np.float64(0.002399064864110679), 1.05, 401)
0.5 4 (np.float64(0.004918773781228279), 1.05, 401)
0.5 6 (np.float64(0.007945745281600579), 1.05, 401)
0.5 8 (np.float64(0.011389826194527417), 1.05, 401)
0.5 12 (np.float64(0.01930625816120373), 1.05, 401)
1.5 0 (np.float64(-1.6544399494719324), 1.05, 1)
1.5 2 (np.float64(2.134613518006934e-05), 1.05, 401)
1.5 4 (np.float64(6.313101115255237e-05), 1.05, 401)
1.5 6 (np.float64(0.00013317775725163968), 1.05, 401)
1.5 8 (np.float64(0.0002354983875757812), 1.05, 401)
1.5 12 (np.float64(0.000549728132948784), 1.05, 401)
2.5 0 (np.float64(-2.511366798846207), 1.05, 1)
2.5 2 (np.float64(1.71166504606075e-07), 1.05, 401)
2.5 4 (np.float64(6.900174003574959e-07), 1.05, 401)
2.5 6 (np.float64(1.8430106579886664e-06), 1.05, 401)
2.5 8 (np.float64(3.94341215133564e-06), 1.05, 401)
2.5 12 (np.float64(1.2396120052540596e-05), 1.05, 401)
3.5 0 (np.float64(-3.225572823183281), 1.05, 1)
3.5 2 (np.float64(1.2242905841739451e-09), 1.05, 401)
3.5 4 (np.float64(6.456695665860457e-09), 1.05, 401)
3.5 6 (np.float64(2.1311763076117775e-08), 1.05, 401)
3.5 8 (np.float64(5.4306567171780296e-08), 1.05, 401)
3.5 12 (np.float64(2.2551056223862807e-07), 1.05, 401)
````

## ASSISTANT  2026-12-25T12:36:27

`p^(3/2)(1-p)^2` is a real positive control: the same test accepts it for the unimproved kernel. I'll use it, and also check that Eq. (74) still fails with this good wavepacket. Then the write-up.

### TOOL CALL Bash  2026-12-25T12:37:41

````
command:
cat > ../scripts/patch2.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("smeared with p^(3/2), so the test can also accept","smeared with p^(3/2)(1-p)^2, while Eq. (74) with the same weight fails")
rep("low = min(np.sum(node**1.5*wt*(2","good = node**1.5*(1-node)**2*wt\n    low = min(np.sum(good*(2")
rep("    ok &= low > 0\n","    ok &= low > 0\n    s74 = min(smear({'D': good, 'E': good/2, 'F': 0*good, 'G': 1.5*good}, 0.0, m2, J, node, tab[m2][J])[0] for m2 in m2s for J in Js if J % 2 == 0)\n    ok &= s74 < -1e-6\n")
open(p,'w').write(s)
E
python3 -I ../scripts/patch2.py verify.py && rm -f check_output.txt.tmp; rm -rf __pycache__
cat > proof.md <<'E'
# No positive graviton normalization from the zero-subtraction supergluon kernels

## 0. Setting and notation

All equation numbers refer to Boisvert, Knop and Rastelli, arXiv:2606.09980. Write `mu = m^2` for the exchanged mass squared, `u = -p^2`, `q = p^2` and `x = p^2/mu`. For `mu > M^2` and `0 <= p <= M` we have `0 <= x < 1`. `P_J = P_J(1-2x)` is the Gegenbauer polynomial of `D = 10`, normalized to `P_J(1) = 1`. Channels 1 to 4 carry even `J`, channels 5 and 6 carry odd `J`. `N = 32`. Section 7 treats general `N` and `D`.

**Weights.** `f_D, f_E, f_F, f_G` are finite real signed measures on `[0,M]`. Integrable functions `f(p) dp` are included, and so are point weights such as `delta(p-M)`. We assume that `f_D/p^2` is a finite signed measure, which is what a finite normalization `8 pi G int f_D/p^2` needs. In particular `f_D` has no atom at `p = 0`. `y` is a real number. Remark 1.2 shows that for functions these assumptions follow from finiteness of the smeared kernel.

**Smeared kernel.**
`K(mu,J) = int f_D DD + int f_E EE + int f_F FF + int f_G GG + y Y00`,
with the diagonal matrices `DD, EE, FF, GG, Y00` of Eqs. (67), (94), (95), (96) and (72). Its low-energy side is
`8 pi G int f_D/p^2 + gamma g0^(1) + delta g0^(2)`, with `gamma = int (f_E + f_F)` and `delta = int f_G`.

**Channel rows.** Inverting Eqs. (48) and (49) writes each colour-stripped amplitude as a combination of the six channels. Let `A_i, B_i, C_i` be the vectors of coefficients of `M^(i)(s,u)`, `M^(i)(t,u)`, `M^(i)(s,t)`, for `i = 1, 2`. For `N = 32`:

| row | channels 1 to 6 | sum |
|---|---|---|
| `A_1` | (0, 1, -1, 0, 1, -1)/15 | 0 |
| `B_1` | (0, 0, 10, -10, 0, 0)/15 | 0 |
| `C_1` | (0, 1, -1, 0, -1, 1)/15 | 0 |
| `A_2` | (0, 0, 1/3, 1/6, 0, -1/2) | 0 |
| `B_2` | (1/496, -1/240, 1/465, 0, 0, 0) | 0 |
| `C_2` | (0, 0, 1/3, 1/6, 0, 1/2) | 1 |

`A_1, B_1, C_1, A_2, B_2` are linearly independent.

**Structural form.** The printed kernels are exactly

- `DD = (2-x)/(1-x) P_J C_2 - A_2/(1-x) - B_2/(1+x)`
- `EE = P_J A_1 + P_J/(1-x) B_1 + x/(1+x) A_1 - x/(1-x) B_1`
- `FF = (2-x)/(1-x) P_J C_1 - x/(1-x) A_1 + x/(1+x) B_1`
- `GG = P_J A_2 + P_J/(1-x) B_2 + x/(1+x) A_2 - x/(1-x) B_2`
- `Y00 = 15 (2 C_1 - A_1 - B_1)`

These are identities of rational functions in `x` and `P_J`, checked entry by entry in exact arithmetic (claim 1 of `verify.py`).

**Two facts on P_J.** For `-1 <= z <= 1`, DLMF 18.10.4 with `alpha = 3` gives, for `z = cos(theta)`,
`P_J(z) = c int_0^pi (cos(theta) + i sin(theta) cos(phi))^J sin(phi)^6 d phi`, with `c > 0` fixed by `P_J(1) = 1`.
The base has squared modulus `1 - sin(theta)^2 sin(phi)^2 <= 1`. Hence

(P1) `|P_J(z)| <= 1` on `[-1,1]`.

(P2) If `-1 < z < 1`, the modulus is below 1 for every `phi` in `(0,pi)`, so `P_J(z) -> 0` as `J -> infinity` by dominated convergence.

## 1. Rigidity: the kernels of the problem admit no positive combination at all

**Theorem 1.** Let `K` be as above. Suppose there is `mu_0 >= M^2` such that for every `mu > mu_0` all diagonal entries of `K(mu,J)` are nonnegative for all sufficiently large allowed `J`. Then `f_D, f_E, f_F, f_G` vanish on `(0,M]`, and `K = 0` identically. In particular `int f_D/p^2 = 0`.

No condition on `gamma` or `delta` is assumed. The hypothesis is weaker than positivity for all `m >= M` and all spins.

*Proof.*

Step 1 (large spin). Fix `mu > mu_0`. Let `e_0, phi_0, g_0` be the atoms of `f_E, f_F, f_G` at `p = 0`. For `0 < p <= M` we have `0 < x < 1`, so `P_J(1-2x) -> 0` by (P2). The coefficients of the structural form are bounded on `[0,M]` for fixed `mu > M^2`, so by (P1) and dominated convergence each entry of `K(mu,J)` converges as `J -> infinity`. At `p = 0` we have `x = 0` and `P_J = 1`. The limit is the vector

`L(mu) = a_1 A_1 + b_1 B_1 + c_1 C_1 + a_2 A_2 + b_2 B_2`,

where, with integrals over `(0,M]`,

- `a_1 = e_0 - 15y + int f_E x/(1+x) - int f_F x/(1-x)`
- `b_1 = e_0 - 15y - int f_E x/(1-x) + int f_F x/(1+x)`
- `c_1 = 2 phi_0 + 30y`
- `a_2 = g_0 - int f_D/(1-x) + int f_G x/(1+x)`
- `b_2 = g_0 - int f_D/(1+x) - int f_G x/(1-x)`

The row `C_2` drops out because it only multiplies `P_J` in `DD`, and `f_D` has no atom at 0.

Step 2 (trace). Every entry of `L(mu)` is a limit of nonnegative numbers, taken along even `J` in channels 1 to 4 and along odd `J` in channels 5 and 6. So `L(mu) >= 0` entrywise. The five rows in `L(mu)` have entry sum 0, so the entries of `L(mu)` sum to 0. Hence `L(mu) = 0`. By linear independence `a_1 = b_1 = c_1 = a_2 = b_2 = 0` for every `mu > mu_0`.

Step 3 (moments). Let `e_n, phi_n, d_n, g_n` be the integrals of `p^(2n)` over `(0,M]` against `f_E, f_F, f_D, f_G`. For `mu > mu_0` the geometric series in `x <= M^2/mu < 1` converge uniformly in `p`, so `a_1, b_1, a_2, b_2` are convergent power series in `1/mu`. All their coefficients vanish.

- Order 0: `e_0 = 15y`, `g_0 = d_0`. Also `c_1 = 0` gives `phi_0 = -15y`.
- Order `n >= 1` of `a_1`: `-(-1)^n e_n - phi_n = 0`. So `e_n = -(-1)^n phi_n`. The coefficient of `b_1` gives the same relation.
- Order `n >= 1` of `a_2`: `-d_n - (-1)^n g_n = 0`. So `d_n = -(-1)^n g_n`. The coefficient of `b_2` gives the same relation.

(Here `d_0` denotes the integral of `f_D` over `(0,M]`.)

Step 4 (reflection). Push the measures to the variable `q = p^2` in `(0,M^2]`. Let `nu` be the sum of `f_E` and of the reflection of `f_F` under `q -> -q`. This is a finite signed measure on `[-M^2,M^2]`, and `int q^n d nu = e_n + (-1)^n phi_n = 0` for all `n >= 1`. So the measure `q nu` annihilates all polynomials. By the Weierstrass theorem `q nu = 0`, so `nu` vanishes away from `q = 0`. The two parts of `nu` live on `q > 0` and on `q < 0`, which are disjoint. So `f_E = 0` and `f_F = 0` on `(0,M]`. The same argument with `d_n + (-1)^n g_n = 0` gives `f_D = 0` and `f_G = 0` on `(0,M]`.

Step 5 (what is left). Now `d_0 = 0`, so `g_0 = 0`. The remaining kernel is `15y EE(p=0) - 15y FF(p=0) + y Y00 = 15y (A_1 + B_1 - 2C_1) + 15y (2C_1 - A_1 - B_1) = 0`. So `K = 0`. QED.

**Corollary 1.1 (answer to the question).** No real weights and no null coefficient `y` give a positive semidefinite kernel with `8 pi int f_D/p^2 > 0`. This holds with the two `g0` conditions, and it also holds without them. So no mixed normalization such as Eq. (74) can be made positive with these kernels by any choice of wavepackets.

**Corollary 1.2 (a visible failure).** Let `f >= 0` be a nonzero measure on `(0,M]` with `f/p^2` finite, and let `a, c, y` be real and `b >= 0`. The singlet entry of `int f (DD + a EE + c FF + b GG) + y Y00` tends, as even `J -> infinity`, to
`-(1/496) int f [1/(1+x) + b x/(1-x)] < 0` for every `m > M`.
Indeed `EE_11 = FF_11 = (Y00)_11 = 0`, and the limits of `DD_11` and `GG_11` are read off from Eqs. (67) and (96). For Eq. (74) with `f = p^(3/2)`, `M = 1`, the entry is already negative at `J = 2` for `m^2 = 1.21` and `m^2 = 4`, and at `J = 6` for `m^2 = 25` (claim 5, floating point, two quadratures). So the failure is not confined to low mass.

**Remark 1.2 (integrability).** Suppose the weights are measurable functions, `f_D/p^2` is integrable, and each smeared diagonal entry converges absolutely for every `m > M`. Then all weights are integrable. Proof. `f_D` is integrable. At `J = 0` the integrand of `K_11` is `(-f_D/(1+x) + f_G)/496`, so `f_G` is integrable. Choose `mu` so large that `x <= 1/10`. After removing integrable `f_D` and `f_G` terms, the entry (2,2) at `J = 0` shows that `g = a f_E + 2 f_F` is integrable, with `a = 1 + x/(1+x)`. The entry (5,5) at `J = 1`, where `P_1 = 1-2x`, shows that `h = a' f_E - b' f_F` is integrable, with `a' = 1 - 2x + x/(1+x) > 0` and `b' = ((2-x)(1-2x) + x)/(1-x) > 0`. The determinant of this linear system has absolute value `a b' + 2a'`, which is bounded below by a positive constant on `0 <= x <= 1/10`, and the coefficients are bounded. So `f_E` and `f_F` are integrable. QED.

**Remark 1.3 (relation to the source).** The source notes that the forward matrices (68) and (72) are traceless, so they have no positive combination. It then says that the graviton sum rule must be added. Theorem 1 shows that adding it does not help. The only row with nonzero trace, `C_2`, enters `DD` multiplied by `P_J`, and this disappears at large spin.

**Remark 1.4 (gluon sum rule).** One may also add the kernel `mu P_J (A_1 - B_1)` of Eq. (65) with a weight `f_A` such that `f_A/p^2` is finite. It has no atom at 0, so it does not change `L(mu)`, and Steps 1 to 5 still give that all other terms vanish. What remains has entries `(1, -11, 10)` in channels 2, 3, 4 and `(1, -1)` in channels 5, 6 times `(mu/15) int f_A P_J`. Positivity forces `int f_A P_J(1-2x) = 0` for all `J`, when it is assumed for all `J`. As `P_J` has exact degree `J` in `x`, all moments of `f_A` vanish and `f_A = 0`.

## 2. An amplitude without gravity that fills all six channels

Theorem 1 uses only the null kernel (72). The problem also speaks of crossing null kernels in general. We now treat all of them by a dual certificate.

Fix `mu > M^2` and put, with `s+t+u = 0`,

`T_mu:  M^(1) = 0,   M^(2)(s,u) = [1/(mu-t)] [1/(mu-s) + 1/(mu-u)]`.

It is a variant of the known infinite spin tower amplitudes (Eq. (39) of the source, and Eq. (2.15) of arXiv:2310.10729).

**Lemma 2.** (a) `M^(2)` is symmetric in `s <-> u`, has no massless pole, and satisfies the Regge conditions (54). So `G = 0`, `g_YM = 0`, `g0^(1) = 0`, and `g0^(2) = 2/mu^2`.
(b) All its states have mass `m^2 = mu`. Its partial-wave densities are strictly positive in every channel at every allowed spin.
(c) With `<.>` the heavy average (64) on `T_mu`, `<DD> = <EE> = <FF> = <Y00> = 0`, `<GG> = 2/mu^2`, and the gluon kernel (65) also averages to 0, for every `u` in `[-M^2,0]`.

*Proof.* (a) At fixed `u`, as `s -> infinity`, `M^(2)(s,u)`, `M^(2)(t,u) = [1/(mu-s)][1/(mu-t)+1/(mu-u)]` and `M^(2)(s,t) = [1/(mu-u)][1/(mu-s)+1/(mu-t)]` all tend to 0. The value at `s = t = u = 0` is `2/mu^2`.

(b) At `s = mu` put `v = 1/(mu-u)` and `v' = 1/(mu-t) = 1/(2mu+u)`. The residues of `M^(2)(s,u)`, `M^(2)(s,t)`, `M^(2)(t,u)` in the form `r/(mu-s)` are `v'`, `v`, `v+v'`. By Eq. (49) the channel residues are

`(497, 1, 1, 1) (v+v')` in channels 1 to 4, and `(1, 1) (v-v')` in channels 5 and 6,

since `N(N-1)/2 + 1 = 497`. With `u = mu(z-1)/2`,
`v + v' = (4/mu) sum_{n even} z^n/3^(n+1)` and `v - v' = (4/mu) sum_{n odd} z^n/3^(n+1)`.
The recurrence `z P_J = [(J+7) P_{J+1} + J P_{J-1}]/(2J+7)` has nonnegative coefficients. By induction `z^n = sum_J a_{nJ} P_J(z)` with `a_{nJ} >= 0`, `a_{nJ} = 0` unless `J <= n` and `J = n mod 2`, and `a_{JJ} > 0`. At `z = 1` we get `sum_J a_{nJ} = 1`. So `v + v'` has coefficients `c_J = (4/mu) sum_{n even} a_{nJ}/3^(n+1) > 0` for every even `J`, and `v - v'` likewise for every odd `J`. Moreover `sum_J c_J < infinity`, so the expansions converge absolutely and uniformly on `[-1,1]`.

(c) Each printed entry has the form `alpha(mu,u) P_J + beta(mu,u)`. Let `r_R(u)` be the channel residue. Averaging replaces `P_J` by `r_R(u)` and the constant `1 = P_J(1)` by `r_R(0)`, and divides by `mu`. The interchange is justified by absolute convergence. The six statements become identities of rational functions in `mu` and `u`. They are checked symbolically (claim 2). As an example, for `Y00` the sum is proportional to `(1 - 11 + 10)(v+v')(0) + (-3+3)(v-v')(0) = 0`. QED.

## 3. No-go with arbitrary crossing null kernels

**Definition.** A null kernel is a diagonal matrix function `H(mu,J)` with `sum_J c_J |H_RR(mu,J)| < infinity` in every channel and `<H> = 0` on `T_mu`, for every `mu > M^2`. Here `c_J` are the coefficients of Lemma 2. A kernel that is null on all amplitudes obeying the assumptions of the source, with convergent average, has this property because `T_mu` obeys these assumptions.

**Lemma 3.** Every finite linear combination of the kernels `X^(i)_{n,l}`, `Y^(i)_{n,l}` of Eq. (71), within the ranges of Table 1, is a null kernel.

*Proof.* The entries of (71) are polynomials in `J(J+7)` at fixed `mu`. The coefficients satisfy `c_J <= (4/mu) sum_{n >= J} 3^(-n-1)`, which decays like `3^(-J)`. So the sums converge. Put `a = n - l >= 0`. Let `F(s,u)` be `M^(i)(s,u)` in the `X` case and `M^(i)(t,u)` in the `Y` case, and let `F'(s,u) = F(u,s)`. In the `X` case `F' = F`. In the `Y` case `F'(s,u) = M^(i)(s,t)`, by the symmetry (53). On `T_mu`, at fixed small `u`, `F` and `F'` tend to 0 as `s -> infinity`, by Lemma 2(a). So the integral of
`(1/(su)) [F(s,u)/(s^a u^l) - F'(s,u)/(u^a s^l)]`
over a large circle in `s` tends to 0. The poles in `s` are at `s = mu`, at `t = mu` (that is `s = -mu-u`), and at `s = 0`. The sum of the first two residues, followed by the residue at `u = 0`, is minus the averaged kernel (71), up to the common normalization. The residue at `s = 0` followed by that at `u = 0` is `F_{a,l} - F'_{l,a}`, where `F_{j,k}` is the coefficient of `s^j u^k` of `F` at the origin. `F` is regular there. Since `F'_{l,a} = F_{a,l}`, this is 0. Hence the average of (71) vanishes. QED.

Claim 3 repeats this check directly from Eq. (71) for all `n <= 6`, and confirms that (71) gives (72) up to the factor -15.

**Theorem 2.** Let `K = int f_D DD + int f_E EE + int f_F FF + int f_G GG + H` with weights as in Section 0 and `H` a null kernel. One may also add the gluon kernel (65) with a weight `f_A` such that `f_A/p^2` is finite. Suppose `K(mu,J) >= 0` for all `mu > M^2` and all allowed `J`. Then:

1. `delta = int f_G >= 0`.
2. If `delta = 0`, then `K(mu,J) = 0` for all `mu > M^2`, all channels and all allowed `J`.
3. If `delta = 0` and `H` is a finite combination of the kernels (71), then `f_D = 0`.
4. If `delta = 0` and `H` is any null kernel, then the low-energy side of `K` vanishes on every amplitude on which the averaged identity for `K` holds. If `gamma = 0`, the gluon coefficient `int f_A/p^2` is 0, and the identity holds on one amplitude with `G != 0`, then `int f_D/p^2 = 0`.

So normalization by `G` alone is impossible, with or without higher null constraints.

*Proof.* Fix `mu > M^2`. For `p` in `[0,M]` the kernel entries are bounded uniformly in `J` by (P1), the measures are finite, and `sum_J c_J < infinity`. By Fubini the average on `T_mu` may be taken under the smearing integral. Lemma 2(c) and the definition of `H` give `<K> = 2 delta/mu^2`. On the other hand `<K>` is `1/mu` times a sum over channels and spins of `K_RR(mu,J) >= 0` with strictly positive coefficients. This proves 1. If `delta = 0`, every term vanishes, which proves 2.

For 3, take channel 1 and `J = 0`, where `P_0 = 1`. From Eqs. (67) and (94) to (96), `DD_11 = -1/(496(1+x))`, `GG_11 = 1/496`, and `EE_11 = FF_11 = 0`. The gluon kernel has entry 0 in channel 1. The entries of `X^(i)_{n,l}` and `Y^(i)_{n,l}` at `J = 0` are homogeneous in `mu` of degree `-n`, because (71) is a residue at `u = 0` of a function that is homogeneous in `(mu,u)`. Let `n_0` be the largest `n` in `H`. Then for all `mu > M^2`

`0 = 496 K_11(mu,0) = - int f_D/(1 + q/mu) + delta + sum_{n <= n_0} k_n mu^(-n)`

with real constants `k_n`. Expanding in `1/mu`, the order `n > n_0` gives `int q^n f_D = 0`. So the finite measure `q^(n_0+1) f_D` annihilates all polynomials in `q`, and it is 0 by the Weierstrass theorem. Thus `f_D` is supported at `p = 0`, where it has no atom. So `f_D = 0`.

For 4, the low-energy side equals `<K>` on such an amplitude, and `K = 0`. With `gamma = delta = 0` and no gluon term the low-energy side is `8 pi G int f_D/p^2`. QED.

## 4. A window for mixed normalizations with higher null constraints

Theorem 1 excludes mixed normalizations built from (67), (72) and (94) to (96). With higher null constraints they are not excluded, but they are restricted. Here the gluon sum rule (65) is not used. Consider the family

`M^(1) = B a(s,u) + C b(s,u)`, `M^(2) = A a(s,u) + D b(s,u)`, with `a = 1/((mu-s)(mu-u))` and `b = [1/(mu-t)][1/(mu-s)+1/(mu-u)]`.

Again `G = 0`. All colour-stripped functions tend to 0 at large `s` and fixed `u`, so the proof of Lemma 3 applies. The exact averages are `<DD> = <Y00> = 0`, `<EE> = <FF> = (B+2C)/mu^2 = g0^(1)` and `<GG> = (A+2D)/mu^2 = g0^(2)` (claim 4). The densities are, times `v+v'` in channels 1 to 4 and `v-v'` in channels 5 and 6,

- `r_1 = A + 31B/2 + 16C + 497D`
- `r_2 = A + 15B/2 + 8C + D`
- `r_3 = A + C/2 + D`
- `r_4 = A - C + D`
- `r_5 = -A + 15(B-C)/2 + D`
- `r_6 = -A + D`

**Theorem 3.** Let `K` be as in Theorem 2 without the gluon kernel, with `H` null on the whole family (true for finite combinations of (71)). If `K >= 0`, then `0 <= gamma <= (3/4) delta`. If in addition `H` is a finite combination of (71) and `f_D != 0`, then `0 < gamma < (3/4) delta`.

*Proof.* If all `r_R >= 0`, averaging gives `gamma (B+2C) + delta (A+2D) >= 0`. Take `(A,B,C,D) = (0,1,0,0)`. The densities are `(31/2, 15/2, 0, 0, 15/2, 0)`, so `gamma >= 0`. Take `(1,4,-4,1)`. The densities are `(496, 0, 0, 6, 60, 0)`, so `3 delta - 4 gamma >= 0`. If `gamma = 0` or `gamma = (3/4) delta`, the corresponding average is 0. Since `r_1 > 0` in both cases, `K_11(mu,0) = 0` for all `mu > M^2`. The argument for part 3 of Theorem 2 then gives `f_D = 0`. (There `delta` need not vanish, since it only enters at order 0.) QED.

The window is the best that this family gives, because
`3(B+2C) + 4(A+2D) = (2/5) r_2 + (28/5) r_3 + 2 r_6`,
so `3 g0^(1) + 4 g0^(2) >= 0` on the family. Other amplitudes with `G = 0` may shrink it. The ratio `gamma/delta = 1/3` of Eq. (74) lies inside the window, so (74) is not excluded by Theorem 3. It is excluded by Theorem 1 unless higher null constraints are added.

## 5. The short strict version

Two published facts already give a weaker statement. The Type I amplitude has `G = 0`, `g0^(2) = 0`, `g0^(1) = zeta(2)` (source, Eqs. (58) and (59)). So a strictly positive kernel normalized by `G` alone would have a positive average equal to 0. This does not settle the question, because the question asks for a positive semidefinite kernel, and Type I only populates channels 1, 2 and 5. It also needs the exchange of the level sum with the smearing.

## 6. Closest earlier results

- arXiv:2606.09980, Section 3.3. It poses the question, observes that the forward matrices are traceless, reports that no positive smeared combination was found, and says this "does not constitute a proof of impossibility".
- arXiv:2411.04857, Section III and Table 3. Exchange in channels 1, 2 and 5 alone forces `G = 0`, from twice-subtracted sum rules. It does not discuss smeared normalization kernels.
- Infinite spin tower amplitudes are known. The variant with `M^(1) = 0`, `G = 0` and all six densities positive, and its use as a certificate here, were not found in the literature searched.
- That a functional vanishes on a solution with zero normalization is a standard duality idea.

New here: Theorem 1, Theorem 2 with its certificate `T_mu`, and Theorem 3.

## 7. General N and D

Define the kernels by the structural form of Section 0 with the rows obtained from Eqs. (48) and (49) at general `N > 2`, and let `P_J` be the Gegenbauer polynomial for spacetime dimension `D >= 4`.

- The sums are again 0 for `A_1, B_1, C_1, A_2, B_2` and 1 for `C_2`, and the five rows are independent for every `N > 2` (claim 6, symbolic in `N`).
- (P1) and (P2) hold for `D >= 4`, by the same formula with `sin(phi)^(D-4)`.
- The recurrence becomes `z P_J = [(J+D-3) P_{J+1} + J P_{J-1}]/(2J+D-3)`, with nonnegative coefficients and a positive leading one.
- On `T_mu` the channel 1 factor is `N(N-1)/2 + 1` and the other five are 1. The averages of Lemma 2(c) are unchanged (claim 6, symbolic in `N`).
- In channel 1 at `J = 0`, only `B_2` has a nonzero first entry, `2/(N(N-1))`, and it multiplies `-1/(1+x)` in `DD` and `1` in `GG`.

So Theorems 1 and 2 hold for all these `N` and `D`. Theorem 3 is stated for `N = 32` only.

## 8. What stays open

Whether a mixed normalization with `f_D != 0` and `0 < gamma < (3/4) delta` becomes positive once higher null constraints from (71) are added is not decided. This is a different question from the one posed, which asks for `G` alone.
E
(python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt; ls)

description:
Finalize verifier, write proof, run checks
````

### TOOL RESULT  2026-12-25T12:38:10

````
exit 0
CLAIM 1: PASS  printed kernels = structural form, all J->infinity limits traceless, moment relations n<=12, controls rejected
CLAIM 2: PASS  G=g_YM=g0(1)=0, g0(2)=2/mu^2, densities (497,1,1,1 | 1,1) times positive series, control rejected
CLAIM 3: PASS  64 null constraints (n<=6) vanish on the whole four-parameter family, Eq. (72) reproduced, control rejected
CLAIM 4: PASS  rays give (g0(1),g0(2)) = (1,0),(-4,3),(0,2)/mu^2, so 0 <= gamma <= (3/4) delta, dual certificate exact, control rejected
   Eq. (74) smeared with p^(3/2): m^2=1.21: J=2, entry -1.86e-03, m^2=4.00: J=2, entry -2.57e-04, m^2=25.00: J=6, entry -2.38e-05
CLAIM 5: PASS  singlet limit exact and negative for every m>M, witnesses found, 200/200 random weight sets have a negative entry, positive control accepted (min 1.1e-06)
CLAIM 6: PASS  traces, rank and amplitude identities hold for symbolic N, positive expansions for D=4..11
ALL PASS
certificate.json
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-25T12:38:29

All pass, and I've re-read each proof step against the algebra. Now a final issue check and one more prior-work search, then the remaining deliverables.

### TOOL CALL Bash  2026-12-25T12:38:32

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-4193 | head -5; rmdir out/src out/runs 2>/dev/null; grep -n ';' out/proof.md | head; grep -nE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]' out/*.md out/verify.py | head
P=/TOOLS/read_paper.py; python3 -I $P 2612.07900 | sed -n 1,9p | cut -c1-1300; python3 -I $P 2612.07900 --grep "gluon|color|SO\(|traceless|positive semidef" | head -8 | cut -c1-250
python3 -c "import sys,sympy,numpy,mpmath;print(sys.version.split()[0],sympy.__version__,numpy.__version__,mpmath.__version__)"

description:
Recheck public issues and scan files for forbidden text
````

### TOOL CALL WebSearch  2026-12-25T12:38:33

````
query:
"supergluon" OR "gluon" dispersive bootstrap SO(N) representation channels "graviton" sum rule cannot be normalized by Newton constant proof no positive functional G=0 amplitude all channels 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T12:38:34

````
query:
Boisvert Knop Rastelli heterotic string bootstrap follow-up coupled gluon graviton system normalization by G positivity notes github.io zenodo December 2026

mode:
standard
````

### TOOL RESULT  2026-12-25T12:38:35

````
Fri Dec 25 12:38:32 UTC 2026
0 issue(s) name PC-4193
cache file: /PAPERS/2612.07900.txt (3615 lines)
# Analytic constraints on elastic scattering amplitudes with helicity

arXiv:2612.07900 (fetched 2026-12-25)

## Abstract

We derive bounds on the masses and spins exchanged in four-dimensional photon and graviton scattering from analyticity, crossing symmetry, spectral positivity, and polynomial Regge boundedness. We work in a weak-coupling regime in which the amplitudes are meromorphic below a cutoff, with finitely many isolated massive levels and finite spin support at each level; a continuum is allowed above the cutoff. In the opposite-helicity channel, the maximum spin at each mass level obeys a sequential bound determined by lower-mass spins, Regge growth, and massless exchange. Crossing further requires sufficiently high-spin equal-helicity states to be accompanied by opposite-helicity states of at least the same spin at an equal or lower mass. We define the spin-$J$ threshold mass as the first mass supporting spin at least $J$. Starting at a spin fixed by Regge growth and massless exchange, the even-spin threshold masses in the opposite-helicity channel form a concave sequence, while each intervening odd-spin threshold mass is at least the average of its neighboring even-spin threshold masses. For weakly-coupled gravity satisfying two subtractions, the opposite-helicity spin-six threshold mass is at most twice the spin-four threshold mass. Under the same assumptions, the spin-four threshold m

3.12.9 1.14.0 2.3.4 1.4.1
````

### TOOL RESULT  2026-12-25T12:38:41

````
Web search results for query: "Boisvert Knop Rastelli heterotic string bootstrap follow-up coupled gluon graviton system normalization by G positivity notes github.io zenodo December 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2606.09980"},{"title":"Conformal bootstrap and Heterotic string Gepner models","url":"https://arxiv.org/pdf/2406.15144"},{"title":"Cornering the Heterotic String","url":"https://arxiv.org/pdf/2610.12318"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2406.12959"},{"title":"aainstitutetext: C. N. Yang Institute for Theoretical Physics, Stony Brook University,","url":"https://arxiv.org/html/2406.12959v1"},{"title":"$\\alpha'$-Bootstrap","url":"https://arxiv.org/pdf/2607.05487"},{"title":"13130 2025 Article 25598","url":"https://scoap3-prod-backend.s3.cern.ch/media/harvested_files/10.1007/JHEP02(2025)157/13130_2025_Article_25598.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/JHEP05(2024)289"},{"title":"Where is tree-level heterotic string theory?","url":"https://arxiv.org/pdf/2606.09980"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2406.15144"}]

The search found the main paper but no follow-up note. I found nothing on GitHub Pages or Zenodo, and nothing dated December 2026.

- **The paper:** Boisvert, Knop, and Rastelli posted "Where is tree-level heterotic string theory?" on arXiv (2606.09980) on 8 June 2026. It extends the tree-level S-matrix bootstrap to ten-dimensional half-maximal supersymmetric theories, including the heterotic string. Authors: Mathieu Boisvert, Waltraut Knop, Leonardo Rastelli.
- **The gluon result:** The abstract reports that in the gluon sector, the non-planar problem conflicts with the trace decomposition of the EFT data. That conflict blocks a direct normalization by G or g_YM. The authors suggest a coupled gluon/graviton bootstrap as a way to constrain the relative strength of gauge and gravitational interactions (a coupled gluon/graviton bootstrap may be necessary to directly constrain the relative strength of gauge and gravitational interactions).
- **Overall conclusion:** The authors say their results support linear Regge trajectories as a robust feature of the tree-level quantum-gravity bootstrap (our results support the emergence of linear Regge trajectories as a robust feature of the tree-level quantum-gravity bootstrap).
- **Predecessor:** The 2025 JHEP paper "Where is tree-level string theory?" by Albert, Knop, and Rastelli covers the maximal-supergravity case. It also reports a novel extremal solution with a single linear Regge trajectory (we uncover a novel extremal solution of the bootstrap problem, which appears to contain a single linear Regge trajectory, with the same slope as string theory).

I could not confirm a GitHub Pages note, a Zenodo record, or a December 2026 follow-up. The user should check arXiv listings or the authors' pages directly.


````

### TOOL RESULT  2026-12-25T12:38:41

````
Web search results for query: ""supergluon" OR "gluon" dispersive bootstrap SO(N) representation channels "graviton" sum rule cannot be normalized by Newton constant proof no positive functional G=0 amplitude all channels 2026"

Links: [{"title":"Where is tree-level heterotic string theory?","url":"https://arxiv.org/pdf/2606.09980"},{"title":"Where is tree-level heterotic string theory?","url":"https://arxiv.org/html/2606.09980"},{"title":"CALT-TH 2022-17 Graviton partial waves and causality in higher dimensions","url":"https://arxiv.org/pdf/2205.01495"},{"title":"¿Dónde está la teoría de cuerdas heterótica a nivel de árbol?","url":"https://www.alphaxiv.org/es/abs/2606.09980"},{"title":"Bootstrapping $\\mathcal{N} = 4$ sYM correlators using Integrability and Localization","url":"https://arxiv.org/pdf/2412.00249"},{"title":"A Dispersive Bootstrap for the Virasoro-Shapiro Amplitude","url":"https://arxiv.org/pdf/2606.19283"},{"title":"Bootstrapping Gravity with Crossing Symmetric Dispersion Relations","url":"https://arxiv.org/pdf/2506.09884"},{"title":"JHEP04(2025)016 Published for SISSA by","url":"https://inspirehep.net/files/aa96c6f9d5ea2dca557bdff9f82f30ae"},{"title":"Charge Completeness from Gravity and an Empty Higher-Spin Mass Window","url":"https://arxiv.org/pdf/2612.13057"}]

The search turned up one paper that matches your query closely: "Where is tree-level heterotic string theory?" (arXiv 2606.09980). It does not contain a formal proof of the claim you describe, so treat this as a reported obstruction rather than a theorem.

- **Obstruction:** The paper says the gluon problem shows a tension between representation-channel positivity and the trace decomposition of the EFT data. This obstructs a direct normalization by G or g_(YM), and a coupled gluon/graviton bootstrap may be needed to constrain the relative strength of gauge and gravitational interactions.
- **Mixed-sign kernels:** The sum rules are matrix-valued, and the corresponding matrices contain entries of mixed sign across the six representation channels. That mixing is what the paper identifies as the main obstruction in the gluon analysis.
- **Graviton sum rule:** The authors state that they are presently unable to use the graviton sum rule as a normalization condition either. This is a statement of current inability, not a proof that no positive functional exists.
- **Six channels:** The gluon amplitude is decomposed into six representation channels of the SO(N) gauge group, a Spanish-language summary that matches the paper's framing.

The search did not return anything on a "G=0" amplitude or a statement covering all channels, so I could not confirm those parts of your query. The paper itself, at arxiv.org/abs/2606.09980, is the place to check the exact claims.


````

## ASSISTANT  2026-12-25T12:38:44

No issue and no paper states the result. One new hit (arXiv:2612.13057) needs a quick look while I write the remaining files.

### TOOL CALL Bash  2026-12-25T12:39:15

````
command:
cd /WORK
P=/TOOLS/read_paper.py; python3 -I $P 2612.13057 | sed -n 1,9p | cut -c1-1200; for w in supergluon smear traceless SO\( "normaliz"; do echo "- $w"; python3 -I $P 2612.13057 --grep "$w" | head -4 | cut -c1-260; done
cat > out/README.md <<'E'
# No positive graviton normalization in the zero-subtraction supergluon bootstrap

**Answer: no.** The question is whether real smearing weights on `0 <= p <= M` can turn the zero-subtraction kernels of arXiv:2606.09980 (Eqs. (67), (72), (94) to (96)) into a finite positive semidefinite kernel normalized by `G` alone. They cannot. Two independent arguments are given.

1. **Rigidity.** In the kernel class named in the problem, the only positive semidefinite smeared kernel is `K = 0`. No condition on the `g0` coefficients is needed, so mixed normalizations such as Eq. (74) of the source are excluded too. Reason: at fixed mass and `J -> infinity` the Legendre-type polynomial drops out for `p > 0`, and what remains is a traceless diagonal matrix. If it is nonnegative it is zero at every mass, and a moment argument then removes all weights.
2. **Certificate against higher null constraints.** The amplitude `M^(1) = 0`, `M^(2)(s,u) = [1/(mu-t)][1/(mu-s)+1/(mu-u)]` has `G = g_YM = g0^(1) = 0` and `g0^(2) = 2/mu^2`, and its densities are strictly positive in all six channels at every allowed spin. A positive kernel with zero `g0^(2)` coefficient must vanish on it, for every `mu > M^2`. So adding any crossing null kernels does not help a normalization by `G` alone.

## Claims

1. The printed kernels have large-spin limits that are traceless for every mass, and this forces every smeared positive semidefinite combination to vanish (Theorem 1).
2. The amplitude above has `G = g_YM = g0^(1) = 0`, `g0^(2) = 2/mu^2`, and strictly positive densities in all six channels (Lemma 2).
3. It is annihilated by all null constraints of Eq. (71). Hence no normalization by `G` alone exists with higher null constraints added (Lemma 3, Theorem 2).
4. With finitely many higher null constraints, a positive normalization that contains `G` must satisfy `0 < gamma < (3/4) delta`, where `gamma` and `delta` are the coefficients of `g0^(1)` and `g0^(2)` (Theorem 3, without the gluon sum rule).
5. For `D + aE + cF + bG` with `b >= 0` and any nonnegative wavepacket, the singlet entry is negative at large even spin for every mass `m > M`. For Eq. (74) with `p^(3/2)` this happens already at `J = 2` for `m^2 = 1.21 M^2`.
6. Claims 1 to 3 hold for every `N > 2` and every spacetime dimension `D >= 4`, with the kernels defined by the same sum rules.

## Hypotheses

The weights are finite real signed measures (functions and point weights are included), and `f_D/p^2` is finite. Positivity is used only for `m > M`. In claim 1 it is used only for large `m` and large `J`. In claim 3 a null kernel must have a convergent average on the amplitude, which is automatic for finite combinations of Eq. (71). For infinite sums it is an assumption.

## Reproduce

`python3 -I verify.py` (needs sympy, numpy, mpmath, under one minute). It reads `certificate.json` and prints one line per claim. The output is in `check_output.txt`. The proof is in `proof.md`.

## Closest earlier results

arXiv:2606.09980, Section 3.3, poses the question, notes that the forward matrices are traceless, and says that its failed search "does not constitute a proof of impossibility". arXiv:2411.04857, Table 3, shows that exchange in channels 1, 2 and 5 alone forces `G = 0`. Infinite spin tower amplitudes are known. New here are the three theorems and the use of the amplitude above as a certificate.

## What stays open

Whether a mixed normalization inside the window of claim 4 becomes positive when higher null constraints are added. The question as posed asks for `G` alone and is settled.
E
cat >> out/log.md <<'E'
- 2026-12-25 12:27 UTC. Session start. Public issue search: 0 issues on this problem. Read the kernels, sum rules and null constraints in the source.
- 2026-12-25 12:30 UTC. Changed route. Found an amplitude with G=0 and positive density in all six channels. All its averages were checked symbolically.
- 2026-12-25 12:32 UTC. Found the large-spin trace argument. It shows that the kernel class of the problem has no nonzero positive semidefinite element, with no condition on the g0 coefficients. This also explains why the earlier small linear program returned 0 without these conditions.
- 2026-12-25 12:33 UTC. Checked 48 null constraints on the four-parameter family. Fresh web searches found no earlier statement of the result.
- 2026-12-25 12:36 UTC. First full run of the checker passed. Dead end: the first positive control in claim 5 (unimproved kernel with p^(3/2)) was not positive at low mass. It was replaced by p^(3/2)(1-p)^2, which is positive on the test grid.
- 2026-12-25 12:38 UTC. Proof written and read again step by step. Final checker run passed. Public issue search repeated: 0 issues.
E
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final literature search repeated (exact claim, follow-ups, personal pages and Zenodo). Nothing found that states the result. Deliverables written." >> out/log.md
cat >> out/sources.md <<'E'

Opened in the proof session:
- https://arxiv.org/abs/2606.09980. Sections 2.3.1, 3.1 to 3.3, Appendices A and B. All kernels, Eqs. (39), (48), (49), (54), (58), (59), (64) to (74), (93) to (96).
- https://arxiv.org/abs/2411.04857. Section III, for the comparison with Table 3.
- https://arxiv.org/abs/2310.10729 (Flattening of the EFT-Hedron). Section 2.3.3, Eq. (2.15). The known infinite spin tower amplitude.
- https://dlmf.nist.gov/18.10. Formula 18.10.4, Laplace-type integral for ultraspherical polynomials.
- https://arxiv.org/abs/2604.15235 (Sampling the Graviton Pole). Abstract and word search. No statement on this question.
- https://arxiv.org/abs/2612.07900 (Analytic constraints on elastic scattering amplitudes with helicity). Abstract and word search. No statement on this question.
- https://arxiv.org/abs/2612.13057 (Charge Completeness from Gravity). Abstract and word search. No statement on this question.
- https://arxiv.org/abs/2412.13368 (Bootstrapping Extremal Scalar Amplitudes). Abstract only.
E
cat > /tmp/mk4193.py <<'E'
import json,sys
r={
[setup field],"claim":"full solution",
"title":"No: smeared zero-subtraction supergluon kernels are never positive, so G alone cannot normalize",
"open_part":"The existence question itself: can real smearing weights make the kernels of Eqs. (67), (72), (94)-(96) of arXiv:2606.09980 positive semidefinite with normalization by G alone. The source states that its failed search \"does not constitute a proof of impossibility\".",
"builds_on":"None",
"result":"The answer is no. Theorem 1: for finite real signed weights (functions or point weights) with $f_D/p^2$ finite, and any coefficient of the null kernel (72), the only positive semidefinite smeared kernel is K = 0, so $8\\pi\\int f_D/p^2 > 0$ is impossible. No condition on the $g_0$ coefficients is needed, so mixed normalizations such as Eq. (74) are excluded as well, and positivity is only used at large mass and large spin. The reason is that at fixed mass and large spin every kernel tends to a traceless diagonal matrix, which must then vanish at every mass, and a moment argument removes all weights. Theorem 2 covers higher crossing null constraints, using the amplitude $M^{(1)}=0$, $M^{(2)}(s,u)=\\frac{1}{\\mu-t}(\\frac{1}{\\mu-s}+\\frac{1}{\\mu-u})$. It has $G=g_{YM}=g_0^{(1)}=0$, $g_0^{(2)}=2/\\mu^2$ and strictly positive densities in all six channels at every allowed spin, so a positive kernel with zero $g_0^{(2)}$ coefficient must vanish. Theorem 3: with finitely many higher null constraints of Eq. (71), and without the gluon sum rule, a positive normalization containing G needs a $g_0^{(1)}$ coefficient strictly between 0 and 3/4 of the $g_0^{(2)}$ coefficient. Theorems 1 and 2 hold for every N > 2 and every spacetime dimension D >= 4.",
"checker_note":"verify.py checks all kernel identities, traces, moment relations, amplitude averages and 64 null constraints in exact arithmetic, with negative controls. A floating-point test finds a negative entry for each of 200 random weight sets and accepts a positive control.",
"sources":[
"Boisvert, Knop, Rastelli, Where is tree-level heterotic string theory?, arXiv:2606.09980, https://arxiv.org/abs/2606.09980, kernels, sum rules, null constraints, open statement in Section 3.3",
"Spectral Constraints on Theories of Colored Particles and Gravity, arXiv:2411.04857, https://arxiv.org/abs/2411.04857, Section III and Table 3, closest channel statement",
"Flattening of the EFT-Hedron, arXiv:2310.10729, https://arxiv.org/abs/2310.10729, Section 2.3.3, known infinite spin tower amplitude",
"NIST DLMF, formula 18.10.4, https://dlmf.nist.gov/18.10, integral representation of ultraspherical polynomials",
"Cornering the Heterotic String, arXiv:2610.12318, https://arxiv.org/abs/2610.12318, checked for overlap, none found"],
"software":"Python 3.12.9, sympy 1.14.0, numpy 2.3.4, mpmath 1.4.1",
"notes":[
"Method: large-spin limit at fixed mass, trace, reflected moment problem. Then an explicit dual certificate amplitude for higher null constraints.",
"Hypotheses: finite signed measures as weights, f_D/p^2 finite, positivity for m > M. Null kernels must have a convergent zero average on the certificate amplitude, which is proved for finite combinations of Eq. (71) and assumed for infinite sums.",
"Open: whether a mixed normalization inside the window of Theorem 3 becomes positive with higher null constraints. The posed question asks for G alone.",
"Closest earlier result: arXiv:2606.09980, Section 3.3, notes that the forward matrices are traceless and reports a failed search without proof. New: the no-go with smearing, for all weights.",
"arXiv:2411.04857, Table 3, shows that exchange in channels 1, 2, 5 alone forces G = 0. It has no statement on smeared kernels. The certificate here fills all six channels with G = 0."],
[setup field]}
assert len(r["title"])<=110 and ';' not in json.dumps(r)
json.dump(r,open(sys.argv[1],'w'),indent=1)
E
python3 -I /tmp/mk4193.py out/summary.json && rm /tmp/mk4193.py
grep -n ';' out/*.md | head; rm -rf out/__pycache__; ls out; echo "12:40 all deliverables written, verdict [setup value]" >> notes.md; tail -3 out/log.md | cut -c1-120

description:
Write README, log, sources and result file
````

### TOOL RESULT  2026-12-25T12:39:16

````
cache file: /PAPERS/2612.13057.txt (2469 lines)
# Charge Completeness from Gravity and an Empty Higher-Spin Mass Window

arXiv:2612.13057 (fetched 2026-12-25)

## Abstract

We show that standard S-matrix assumptions and gravity strongly constrain the allowed spectrum of charged particles, and derive simple spectral conditions that imply the Completeness Hypothesis. For SU$(2)$, we show a missing isospin requires isospin-one particles of every odd spin in precise mass windows. If even one window is empty the spectrum must contain every isospin, proving completeness. We extend the mass test to other compact connected groups, exhibit the required mass ordering in a heterotic string spectrum, and show how it can follow from supersymmetry. Completeness holds, for example, whenever a neutral particle of spin $\ell>2$ is among the lightest existing states.

- supergluon
- smear
- traceless
 2364: symmetric-traceless representation. The Gram determinant of $q,P_{\perp},\zeta$ is $tx^{2}\neq 0$.
- SO(
- normaliz
   91: of degree $\ell_{\nu}$, normalized by $G_{\nu}(0)=1$.
  123: The normalization gives $\langle 1/(-t)\rangle_{Q}=1$, while the
  191: normalized by $2B_{n}(t)\doteq[z^{n}]\mathcal{M}_{0}(z,t)$ for even
 1442: $G_{\nu}$ is the normalized angular polynomial, and
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
- 2026-12-25 12:36 UTC. First full run of the checker passed. Dead end: the first positive control in claim 5 (unimprove
- 2026-12-25 12:38 UTC. Proof written and read again step by step. Final checker run passed. Public issue search repeate
- 2026-12-25 12:39 UTC. Final literature search repeated (exact claim, follow-ups, personal pages and Zenodo). Nothing f
````

## ASSISTANT  2026-12-25T12:39:18

Done.

## USER  2026-12-25T12:53:49

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T12:53:54

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-4193 | head -5; ls -la out

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-25T12:53:55

````
Fri Dec 25 12:53:54 UTC 2026
  57 1258 7075 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2606.09980, Section 3.3. It notes that the forward matrices are traceless, reports a failed search with power-law wavepackets, and says this "does not constitute a proof of impossibility".
[setup line removed]

# Review report for PC-4193

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Kernels of Eqs. (67), (72), (94) to (96), u = -p^2, N = 32, D = 10 | same kernels | I typed them again from the source. They agree with the checker's copy and reproduce Eq. (68) in the forward limit. |
| Can real weights on 0 <= p <= M give a finite positive semidefinite kernel for every m >= M and every allowed spin? | settled, answer no | Theorem 1. The only such kernel is K = 0. |
| Normalization by G alone: 8 pi int f_D/p^2 > 0 and both g0 coefficients zero | settled, answer no | Corollary 1.1. Theorem 2 part 3 gives the same answer when finitely many null constraints of Eq. (71) are added. |

Nothing was narrowed. The proof uses less than the question grants (positivity only for m > M, large m and large J, and no g0 condition). The weights are finite signed measures, which includes every function whose smeared entries converge absolutely (Remark 1.2). The class of kernels is the one the problem names. "Full solution" is the right claim type.

## What I checked and how

1. Statement. The model, the kernels and the conventions are those of the problem. The source text of Sections 3.2, 3.3 and Appendix B was read from the paper cache.
2. Proof of Theorem 1, with my own code (`ref/mine.py`, exact arithmetic, kernels typed from the source and not from the submission).
   - Forward limits give diag(0,1,9,-10,1,-1)/15, diag(0,2,-2,0,-2,2)/15 and diag(15,-31,2496,1240,0,-3720)/7440, as in Eq. (68).
   - With P_J set to 0 the traces of D, E, F and G vanish identically in x. The trace of the P_J coefficient is (2-x)/(1-x) for D and 0 for the others.
   - Order 0 of the large-spin limit gives e0 = 15y, phi0 = -15y, g0 = d0. At each order n = 1 to 8 the 6 by 4 coefficient matrix has rank 2, with null vectors e_n = -(-1)^n phi_n and d_n = -(-1)^n g_n. This is what Step 3 says.
   - Step 4 (reflection and Weierstrass) and Step 5 were checked by hand. E(0) - F(0) = -Y00/15 holds.
   - (P1) and (P2): the integral formula agrees with the 2F1 form to 12 digits at J = 3, 8, 40. The recurrence used is correct.
   - Numeric illustration at m^2 = 1.21 with f = p^(3/2) for Eq. (74): the six limits sum to 5e-32, the singlet limit is -2.1332e-3 and equals the formula of Corollary 1.2, and J = 300 agrees with the limit to four digits.
3. Proof of Theorem 2 (`ref/mine2.py`, mpmath at 30 digits). I projected the residues of the certificate amplitude on Gegenbauer polynomials (J up to 44) and summed the printed kernels.
   - mu = 1.3, u = -0.7: averages of D, E, F, Y00 and the gluon kernel are 0 to 12 digits, G gives 1.183431952663 = 2/mu^2.
   - mu = 2, u = -1: the same, G gives 0.5.
   - All densities at allowed spins are positive. Densities at forbidden spins vanish.
   - Rays of Theorem 3: (1,4,-4,1) gives E = F = -2.366863905325 and G = 1.775147928994, which are -4/mu^2 and 3/mu^2. (0,1,0,0) gives 0.591715976331 and 0.
   - Lemma 3 was read line by line. The contour argument only needs that the functions tend to 0 at large s, which holds. Part 3 of Theorem 2 (homogeneity, moments of f_D) is correct.
4. Checker. `python3 -I verify.py` in a copy: exit 0 in 28.6 s, ALL PASS, output identical to `check_output.txt`. The CLAIM lines test what they say and each has a negative control. Claims 1, 3, 4 and 6 are exact. Claim 2 is exact with a float cross-check. Claim 5 has one exact identity and float illustrations.
   - Rounding audit. No floating point value enters a proof step. Float lines: 118 to 125 (cross-check, tolerance 1e-9), 205 to 236 (witnesses, random tests, positive contr
[... 3719 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:54:15

````
command:
cd /WORK; cat out/log.md; echo; TZ=UTC ls -l --time-style='+%H:%M:%S' scripts notes.md out notes_plan.md notes_literature.md notes_statement.md | awk '{print $6,$7}'; grep -n "Remark 1.2\|^## 4\|^Again\|^\*\*Theorem 3\|^The window\|^Theorem 1 excludes\|^It is a variant\|^- Infinite spin\|^New here\|^Define the kernels\|^So Theorems 1\|^Claim 3 repeats\|^Whether a mixed" out/proof.md; grep -n "msg.append\|positive control accepted\|m = {k: R\|atoms at p=0" out/verify.py

description:
Compare log times with file times and locate edit points
````

### TOOL RESULT  2026-12-25T12:54:15

````
# Log
- 2026-12-25 07:38 UTC. Read the problem entry and the source paper. No earlier solution was found in the public issue search or in three web searches.
- 2026-12-25 07:38 UTC. Found a short impossibility argument from channels 1, 2 and 5. The graviton kernel cancels in 31 K_11 + 15 K_22.
- 2026-12-25 07:38 UTC. Checked the printed kernels against the Type I and heterotic amplitudes. They agree after one overall sign in the printed heterotic amplitude is flipped.
- 2026-12-25 07:38 UTC. Dead end: a small linear program with point masses gave 0 with and without the coupling conditions, so it is not evidence.
- 2026-12-25 12:26 UTC. Prior-work search. No proof or construction found. The channel mechanism is public: arXiv:2411.04857, Table 3, shows that exchange in channels 1, 2 and 5 alone forces G=0. The Type I amplitude with G=0 is in the source paper. The smeared semidefinite no-go is not stated in any paper opened.
- 2026-12-25 12:26 UTC. Checked with sympy that the {1,2,5} vector of that table is annihilated by rows 1, 2 and 5 of its Eq. (24) for general n. A first check had rows and columns swapped and was discarded.
- 2026-12-25 12:26 UTC. Checked the 12 records that cite the source paper: 8 by text search, 4 by title only. None addresses the question.
- 2026-12-25 12:27 UTC. Session start. Public issue search: 0 issues on this problem. Read the kernels, sum rules and null constraints in the source.
- 2026-12-25 12:30 UTC. Changed route. Found an amplitude with G=0 and positive density in all six channels. All its averages were checked symbolically.
- 2026-12-25 12:32 UTC. Found the large-spin trace argument. It shows that the kernel class of the problem has no nonzero positive semidefinite element, with no condition on the g0 coefficients. This also explains why the earlier small linear program returned 0 without these conditions.
- 2026-12-25 12:33 UTC. Checked 48 null constraints on the four-parameter family. Fresh web searches found no earlier statement of the result.
- 2026-12-25 12:36 UTC. First full run of the checker passed. Dead end: the first positive control in claim 5 (unimproved kernel with p^(3/2)) was not positive at low mass. It was replaced by p^(3/2)(1-p)^2, which is positive on the test grid.
- 2026-12-25 12:38 UTC. Proof written and read again step by step. Final checker run passed. Public issue search repeated: 0 issues.
- 2026-12-25 12:39 UTC. Final literature search repeated (exact claim, follow-ups, personal pages and Zenodo). Nothing found that states the result. Deliverables written.

07:38:53 notes_statement.md
12:39:16 notes.md
07:38:49 notes_plan.md
12:26:45 notes_literature.md
 
 
 
12:39:16 README.md
12:35:02 certificate.json
12:38:09 check_output.txt
12:39:16 log.md
12:37:41 proof.md
12:39:16 summary.json
12:39:16 sources.md
12:37:41 verify.py
 
 
 
12:26:41 check_v125.py
12:36:23 ctrl.py
12:35:47 patch.py
12:37:41 patch2.py
07:37:32 probe.py
12:32:15 t1.py
12:30:20 tower.py
7:**Weights.** `f_D, f_E, f_F, f_G` are finite real signed measures on `[0,M]`. Integrable functions `f(p) dp` are included, and so are point weights such as `delta(p-M)`. We assume that `f_D/p^2` is a finite signed measure, which is what a finite normalization `8 pi G int f_D/p^2` needs. In particular `f_D` has no atom at `p = 0`. `y` is a real number. Remark 1.2 shows that for functions these assumptions follow from finiteness of the smeared kernel.
87:**Remark 1.2 (integrability).** Suppose the weights are measurable functions, `f_D/p^2` is integrable, and each smeared diagonal entry converges absolutely for every `m > M`. Then all weights are integrable. Proof. `f_D` is integrable. At `J = 0` the integrand of `K_11` is `(-f_D/(1+x) + f_G)/496`, so `f_G` is integrable. Choose `mu` so large that `x <= 1/10`. After removing integrable `f_D` and `f_G` terms, the entry (2,2) at `J = 0` shows that `g = a f_E + 2 f_F` is integrable, with `a = 1 + x/(1+x)`. The entry (5,5) at `J = 1`, where `P_1 = 1-2x`, shows that `h = a' f_E - b' f_F` is integr
[... 2750 more characters cut ...]
````

## ASSISTANT  2026-12-25T12:54:20

The log was in order, but it repeated time stamps, and my 12:30, 12:32 and 12:36 entries were estimates. I'll restate them from file times and say so in the log. Applying all the fixes now.

### TOOL CALL Bash  2026-12-25T12:54:52

````
command:
cd /WORK; cat > scripts/fix.py <<'E'
import json,sys
def edit(p,reps):
    s=open(p).read()
    for a,b in reps:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
O=sys.argv[1]
edit(O+'/verify.py',[
("import json, os, random, sys\n","import json, os, sys\nfrom decimal import Decimal, ROUND_CEILING, ROUND_FLOOR\n"),
("def claim1():","""def up(v, digits=4):      # decimal string >= v, for upper bounds
    d = Decimal(str(v)); return "%.3e" % d.quantize(Decimal(1).scaleb(d.adjusted() - digits + 1), rounding=ROUND_CEILING)
def down(v, digits=4):    # decimal string <= v, for lower bounds
    d = Decimal(str(v)); return "%.3e" % d.quantize(Decimal(1).scaleb(d.adjusted() - digits + 1), rounding=ROUND_FLOOR)

def claim1():"""),
("    # atoms at p=0: e0=15y","""    # the same relations read off directly from the six printed diagonal entries with P_J -> 0
    for n in range(1, 9):
        tot = [e*co(fwd["E"][i], n) + f*co(fwd["F"][i], n) + d*co(fwd["D"][i], n) + g*co(fwd["G"][i], n) for i in range(6)]
        s = (-1)**n
        ok &= sp.solve(tot, [e, d], dict=True) == [{e: -s*f, d: -s*g}]
    # atoms at p=0: e0=15y"""),
("    m = {k: R(v) for k, v in CERT[\"window_mult","""    # the gluon kernel averages to (B-C)/(mu-u) while g_YM=0: members with B != C violate the strict Regge condition
    ok &= zero(av["gluon"] - (B-C)/(mu-u))
    m = {k: R(v) for k, v in CERT["window_mult"""),
('entry %.2e" % (m2, J0, q))','entry <= %s" % (m2, J0, up(q)))'),
("positive control accepted (min %.1e)\" % (found, trials, low)","positive control accepted (min >= %s)\" % (found, trials, down(low))"),
("moment relations n<=12, controls","moment relations n<=12 (n<=8 also from the printed entries), controls"),
])
edit(O+'/proof.md',[
("Remark 1.2 shows that for functions these assumptions follow from finiteness of the smeared kernel.","Remark 1.2 shows that for functions these assumptions follow when `f_D/p^2` is integrable and every smeared entry converges absolutely. Weights whose smearing integrals converge only conditionally are not treated."),
("It is a variant of the known infinite spin tower amplitudes (Eq. (39) of the source, and Eq. (2.15) of arXiv:2310.10729).","Since `(mu-s) + (mu-u) = 2mu + t`, it can be written as\n\n`M^(2)(s,u) = (2mu + t)/((mu-s)(mu-t)(mu-u))`.\n\nSo it is a close relative of the known infinite spin tower amplitude, Eq. (39) of the source, which has the same denominator (at `mu = M^2`) and a constant numerator. A planar version is Eq. (2.15) of arXiv:2310.10729."),
("With higher null constraints they are not excluded, but they are restricted. Here the gluon sum rule (65) is not used. Consider the family","With higher null constraints this section does not exclude them, but it restricts them. Consider the family"),
("**Theorem 3.** Let `K`","**Role of this family.** Members with `B != C` do not belong to the setting of the source. For them `s M^(1)(s,u)` tends to `(C-B)/(mu-u)`, not to 0, so the strict Regge condition on the single-trace part in Eq. (54) fails. In line with this, the gluon kernel (65) averages to `(B-C)/(mu-u)` although `g_YM = 0` (claim 4). Both rays used below have `B != C`. They serve only as certificates for functionals built from the kernels (67), (71), (72) and (94) to (96), whose averages they reproduce exactly. They are not claimed to be amplitudes of the stated setting, and Theorem 3 does not apply when the gluon sum rule is added. Theorems 1 and 2 do not use them. The certificate `T_mu` has `B = C = 0` and satisfies Eq. (54).\n\n**Theorem 3.** Let `K`"),
("New here: Theorem 1, Theorem 2 with its certificate `T_mu`, and Theorem 3.","New here: Theorem 1, Theorem 2 with its certificate `T_mu`, and Theorem 3. The proof of Theorem 1 is short, and its starting point (traceless forward matrices) is in the source. The new steps are the large-spin limit of the smeared kernels at every fixed mass, which removes the only row with nonzero trace, and the reflected moment argument, which turns the vanishing limit into vanishing weights.\n\nThe program checks the algebra. The analytic steps (dominated convergence, the Weierstrass theorem and the reflection) are proved in this text only."),
("let `P_J` be the Gegenbauer polynomial for spacetime dimension `D >= 4`.","let `P_J` be the Gegenbauer polynomial for spacetime dimension `D >= 4`. This is a definition. Only the case `N = 32`, `D = 10` was compared with printed kernels of the source."),
("is not decided. This is a different question","is not decided. Infinite sums of null constraints are covered by Theorem 2 only when their average on `T_mu` converges to 0, and part 3 of Theorem 2 is proved for finite combinations only. Neither point is part of the question as posed. The first is a different question"),
(" from the one posed, which asks for `G` alone."," from the one posed, which asks for `G` alone."),
])
edit(O+'/README.md',[
("with the kernels defined by the same sum rules.","with the kernels defined by the structural form in Section 7 of `proof.md`. Only `N = 32`, `D = 10` was compared with the printed kernels of the source."),
("(Theorem 3, without the gluon sum rule).","(Theorem 3, without the gluon sum rule). The amplitudes used here have `B != C` in the notation of the proof and violate the strict Regge condition on the single-trace part. They are certificates for functionals, not amplitudes of the stated setting. The main answer does not use this claim."),
("and strictly positive densities in all six channels (Lemma 2).","and strictly positive densities in all six channels (Lemma 2). It equals `(2mu+t)/((mu-s)(mu-t)(mu-u))`, a close relative of the infinite spin tower, Eq. (39) of the source."),
("and `f_D/p^2` is finite. Positivity","and `f_D/p^2` is finite. Every set of weight functions with `f_D/p^2` integrable and absolutely convergent smeared entries is covered (Remark 1.2 of the proof). Weights whose smearing converges only conditionally are not treated. Positivity"),
("The output is in `check_output.txt`.","The output is in `check_output.txt`. The program checks the algebra exactly and adds floating-point illustrations. The analytic steps (dominated convergence, Weierstrass, reflection) are in the proof only."),
("New here are the three theorems and the use of the amplitude above as a certificate.","New here are the three theorems and the use of the amplitude above as a certificate. The proof is short and starts from the traceless forward matrices noted in the source. The new part is the step to smeared kernels at every mass and to arbitrary weights."),
("when higher null constraints are added. The question","when higher null constraints are added. Infinite sums of null constraints without a convergent average on the certificate amplitude are not covered. The question"),
])
p=O+'/summary.json'; r=json.load(open(p))
def sub(k,a,b):
    assert r[k].count(a)==1,a; r[k]=r[k].replace(a,b)
sub('result',"Theorem 3: with finitely many higher null constraints of Eq. (71), and without the gluon sum rule, a positive","Theorem 3, a side result that the answer does not use: with finitely many higher null constraints of Eq. (71), and without the gluon sum rule, a positive")
sub('result',"every spacetime dimension D >= 4.","every spacetime dimension D >= 4, with the kernels defined by the structural form given in the proof.")
sub('checker_note',"verify.py checks","The analytic steps are in the proof, and verify.py checks")
n=r['notes']
n[1]="Hypotheses: finite signed measures as weights, f_D/p^2 finite, positivity for m > M. Weight functions are covered when f_D/p^2 is integrable and the smeared entries converge absolutely. Conditionally convergent smearing is not treated."
n.insert(2,"Null kernels must have a convergent zero average on the certificate amplitude. This is proved for finite combinations of Eq. (71) and assumed for infinite sums.")
n.insert(3,"The certificate amplitude equals (2mu+t)/((mu-s)(mu-t)(mu-u)), a close relative of the infinite spin tower, Eq. (39) of arXiv:2606.09980.")
n.insert(4,"Theorem 3 uses amplitudes that violate the strict Regge condition on the single-trace part. They are certificates for functionals, not amplitudes of the stated setting.")
n.insert(5,"General N and D: only N = 32, D = 10 was compared with the printed kernels of the source.")
n[-2]=n[-2].replace("New: the no-go with smearing, for all weights.","New: the large-spin limit of the smeared kernels at every mass, and the moment argument that removes all weights. The proof is short.")
assert ';' not in json.dumps(r) and len(r['title'])<=110
json.dump(r,open(p,'w'),indent=1)
open(O+'/log.md','w').write("""# Log
Times come from `date -u` readings or from file times. Entries of the proof session were corrected on 2026-12-25 at 12:55 UTC, because some had been estimates. Entries with the same time were merged.

- 2026-12-25 07:38 UTC. End of the planning step, four results. (a) Read the problem entry and the source paper. No earlier solution was found in the public issue search or in three web searches. (b) Found a short impossibility argument from channels 1, 2 and 5. The graviton kernel cancels in 31 K_11 + 15 K_22. (c) Checked the printed kernels against the Type I and heterotic amplitudes. They agree after one overall sign in the printed heterotic amplitude is flipped. (d) Dead end: a small linear program with point masses gave 0 with and without the coupling conditions, so it was not used as evidence.
- 2026-12-25 12:26 UTC. End of the prior-work search, three results. (a) No proof or construction found. The channel mechanism is public: arXiv:2411.04857, Table 3, shows that exchange in channels 1, 2 and 5 alone forces G=0. The Type I amplitude with G=0 is in the source paper. (b) Checked with sympy that the {1,2,5} vector of that table is annihilated by rows 1, 2 and 5 of its Eq. (24) for general n. A first check had rows and columns swapped and was discarded. (c) Checked the 12 records that cite the source paper, 8 by text search and 4 by title only. None addresses the question.
- 2026-12-25 12:27 UTC. Start of the proof session. Public issue search: 0 issues. Read the kernels, sum rules and null constraints in the source.
- 2026-12-25 12:30 UTC. Changed route. Tested an amplitude with G=0 and positive density in all six channels. All its averages agree symbolically.
- 2026-12-25 12:32 UTC. Tested the large-spin trace argument and 48 null constraints on the four-parameter family. The kernel class of the problem has no nonzero positive semidefinite element, with no condition on the g0 coefficients. This also explains the zero of the earlier linear program.
- 2026-12-25 12:33 UTC. Web searches repeated. No earlier statement of the result.
- 2026-12-25 12:35 UTC. First full run of the checker passed.
- 2026-12-25 12:36 UTC. Dead end: a new positive control in claim 5 (unimproved kernel with p^(3/2)) was not positive at low mass, so that run failed. It was replaced by p^(3/2)(1-p)^2, which is positive on the test grid.
- 2026-12-25 12:38 UTC. Proof written and read again step by step. Checker passed. Public issue search: 0 issues. Literature search repeated (exact claim, follow-ups, personal pages and Zenodo). Nothing found that states the result.
- 2026-12-25 12:39 UTC. Deliverables written.
- 2026-12-25 12:53 UTC. Read the review report. Public issue search: 0 issues.
""")
E
python3 -I scripts/fix.py out && cd out && (python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt); rm -rf __pycache__; grep -n ';' *.md; date -u

description:
Apply all review fixes and rerun the checker
````

### TOOL RESULT  2026-12-25T12:55:24

````
exit 0
CLAIM 1: PASS  printed kernels = structural form, all J->infinity limits traceless, moment relations n<=12 (n<=8 also from the printed entries), controls rejected
CLAIM 2: PASS  G=g_YM=g0(1)=0, g0(2)=2/mu^2, densities (497,1,1,1 | 1,1) times positive series, control rejected
CLAIM 3: PASS  64 null constraints (n<=6) vanish on the whole four-parameter family, Eq. (72) reproduced, control rejected
CLAIM 4: PASS  rays give (g0(1),g0(2)) = (1,0),(-4,3),(0,2)/mu^2, so 0 <= gamma <= (3/4) delta, dual certificate exact, control rejected
   Eq. (74) smeared with p^(3/2): m^2=1.21: J=2, entry <= -1.856e-03, m^2=4.00: J=2, entry <= -2.571e-04, m^2=25.00: J=6, entry <= -2.380e-05
CLAIM 5: PASS  singlet limit exact and negative for every m>M, witnesses found, 200/200 random weight sets have a negative entry, positive control accepted (min >= 1.084e-06)
CLAIM 6: PASS  traces, rank and amplitude identities hold for symbolic N, positive expansions for D=4..11
ALL PASS
Fri Dec 25 12:55:24 UTC 2026
````

### TOOL CALL Bash  2026-12-25T12:55:31

````
command:
cd /WORK; cat >> out/log.md <<'E'
- 2026-12-25 12:55 UTC. Fixed all points of the report. General N and D wording now matches the proof. Theorem 3 now says that its amplitudes violate the strict Regge condition on the single-trace part and serve only as certificates, with an exact check of their gluon average. Reported witnesses are rounded towards the safe side. The scope of the weights (absolute convergence) and of infinite sums is stated. Added the closed form of the certificate amplitude, a second check of the moment relations from the printed entries, and a plain note on novelty. Checker rerun: all six claims pass.
E
echo "12:55 review fixes applied (scripts/fix.py), checker passes, verdict [setup value]" >> notes.md
python3 -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],'|',r['claim'],'|',len(r['notes']));print(r['result'][-420:])"
grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' -r out; sed -n '/^## 4/,/^\*Proof/p' out/proof.md | cut -c1-260; ls out

description:
Log the fixes and do a final consistency check
````

### TOOL RESULT  2026-12-25T12:55:31

````
[setup value] | full solution | 9
ish. Theorem 3, a side result that the answer does not use: with finitely many higher null constraints of Eq. (71), and without the gluon sum rule, a positive normalization containing G needs a $g_0^{(1)}$ coefficient strictly between 0 and 3/4 of the $g_0^{(2)}$ coefficient. Theorems 1 and 2 hold for every N > 2 and every spacetime dimension D >= 4, with the kernels defined by the structural form given in the proof.
## 4. A window for mixed normalizations with higher null constraints

Theorem 1 excludes mixed normalizations built from (67), (72) and (94) to (96). With higher null constraints this section does not exclude them, but it restricts them. Consider the family

`M^(1) = B a(s,u) + C b(s,u)`, `M^(2) = A a(s,u) + D b(s,u)`, with `a = 1/((mu-s)(mu-u))` and `b = [1/(mu-t)][1/(mu-s)+1/(mu-u)]`.

Again `G = 0`. All colour-stripped functions tend to 0 at large `s` and fixed `u`, so the proof of Lemma 3 applies. The exact averages are `<DD> = <Y00> = 0`, `<EE> = <FF> = (B+2C)/mu^2 = g0^(1)` and `<GG> = (A+2D)/mu^2 = g0^(2)` (claim 4). The densities are, 

- `r_1 = A + 31B/2 + 16C + 497D`
- `r_2 = A + 15B/2 + 8C + D`
- `r_3 = A + C/2 + D`
- `r_4 = A - C + D`
- `r_5 = -A + 15(B-C)/2 + D`
- `r_6 = -A + D`

**Role of this family.** Members with `B != C` do not belong to the setting of the source. For them `s M^(1)(s,u)` tends to `(C-B)/(mu-u)`, not to 0, so the strict Regge condition on the single-trace part in Eq. (54) fails. In line with this, the gluon kernel 

**Theorem 3.** Let `K` be as in Theorem 2 without the gluon kernel, with `H` null on the whole family (true for finite combinations of (71)). If `K >= 0`, then `0 <= gamma <= (3/4) delta`. If in addition `H` is a finite combination of (71) and `f_D != 0`, then

*Proof.* If all `r_R >= 0`, averaging gives `gamma (B+2C) + delta (A+2D) >= 0`. Take `(A,B,C,D) = (0,1,0,0)`. The densities are `(31/2, 15/2, 0, 0, 15/2, 0)`, so `gamma >= 0`. Take `(1,4,-4,1)`. The densities are `(496, 0, 0, 6, 60, 0)`, so `3 delta - 4 gamma 
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-25T12:55:33

Done.
