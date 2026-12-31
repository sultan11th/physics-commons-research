# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91261. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T10:23:45 to 2026-12-31T12:14:51.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T10:23:45

[Instruction text removed. It starts the work on PC-91261 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T10:23:48

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-91261 | head -60; ls [agent-state path redacted]

description:
List folder contents, check public issues
````

### TOOL CALL Bash  2026-12-31T10:23:49

````
command:
cd /WORK; head -c 9000 notes_plan.md; echo; echo =======; head -c 12000 notes_statement.md

description:
Read plan and brief
````

### TOOL RESULT  2026-12-31T10:23:49

````
Thu Dec 31 10:23:48 UTC 2026
.:
total 208
drwxrwxr-x    6 user user  4096 Dec 31 10:23 .
drwxrwxr-x 1820 user user 69632 Dec 31 10:22 ..
-rw-rw-r--    1 user user  6875 Dec 31 10:14 notes_statement.md
-rw-rw-r--    1 user user  2093 Dec 28 07:33 closure.py
-rw-rw-r--    1 user user  9079 Dec 31 10:17 code_search.md
-rw-rw-r--    1 user user   659 Dec 28 07:33 cut.py
drwxrwxr-x    8 user user  4096 Dec 31 10:20 dl
drwxrwxr-x    2 user user  4096 Dec 28 07:25 input
drwxrwxr-x    2 user user  4096 Dec 28 07:37 out
-rw-rw-r--    1 user user  5890 Dec 28 20:27 notes_plan.md
-rw-rw-r--    1 user user   487 Dec 28 07:31 plate.py
-rw-rw-r--    1 user user  5186 Dec 31 10:23 notes_literature.md
-rw-rw-r--    1 user user  4799 Dec 28 07:31 probe.py
-rw-rw-r--    1 user user  5061 Dec 28 07:31 probe2.py
-rw-rw-r--    1 user user  5393 Dec 28 07:35 probe3.py
drwxrwxr-x    3 user user  4096 Dec 31 10:21 runs
-rw-rw-r--    1 user user     0 Dec 31 10:23 setup_record.json.lock

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 07:25 .
drwxrwxr-x 6 user user 4096 Dec 31 10:23 ..
-rw-rw-r-- 1 user user    2 Dec 28 07:25 accepted_results.json
-rw-rw-r-- 1 user user 6485 Dec 28 07:25 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 07:25 proposal_comments.md
-rw-rw-r-- 1 user user 6346 Dec 28 07:25 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 07:25 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 07:25 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 07:37 .
drwxrwxr-x 6 user user 4096 Dec 31 10:23 ..
-rw-rw-r-- 1 user user 1482 Dec 31 10:23 log.md
   72  1252  6875 notes_statement.md
   67   248  9079 code_search.md
   81  1069  5890 notes_plan.md
   45   806  5186 notes_literature.md
    0     1     2 input/accepted_results.json
    8   677  6485 input/problem.json
   14   140   856 input/proposal_comments.md
   84   726  6346 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  534  7460 56069 total
#12539 by yuema137, 2026-12-29T01:48:07Z, labels type:solution,no-checker,accepted
  [PC-91261] Solution: An eighth-order bound on the advantage of breaking axial symmetry
  Result: Both suprema are $\pi\chi^7/69672960+O(\chi^8)$ as $\chi\downarrow0$. In particular $0\le R-R_{\rm ax}=O(\chi^8)$. 

1 issue(s) name PC-91261
````

### TOOL RESULT  2026-12-31T10:23:49

````
[setup line removed]

## Main target
Theorem to prove: there is a finite chi with R_ax(chi) < R(chi). So the answer to "Is R_ax(chi) = R(chi) for every finite chi > 0?" is NO.
Large contrast is the regime. The expected gap is big (factor about 35 to 50 in the probe), not marginal.

## What counts as settled
A proof of a strict gap at one contrast. An existence proof ("for some chi", by contradiction from equality at all large chi) answers the question as stated.
An explicit chi with a certified lower bound for R above a certified upper bound for R_ax would be stronger. It is not required.
Equality at small chi alone, or a numerical gap alone, does not count.

## Routes
Mechanism: an axial microstructure has eps_phiphi = arithmetic mean >= both meridian eigenvalues. A general one can conduct along tilted meridian needles with almost no azimuthal response. The azimuthal response of the horizontal dipoles only costs force.

### Route A (best): contradiction as chi -> infinity
Assume R_ax = R for all large chi. Notation is in notes_statement.md (f = m=1 potential amplitude, f' = its derivative in a, k = eps_phiphi - 1).
1. Relaxation: R is a maximum over H-limits, R_ax over axial H-limits with k = chi*theta >= lambda_max(B). KNOWN tools (Murat-Tartar), ROUTINE to adapt.
2. R(chi) is bounded, and tends to R_inf = sup over all bounded tensor fields eps >= I. ROUTINE (needs realisation of every such tensor at large chi).
3. The axial optimum is then optimal in the full class. Cutting thin vacuum slits normal to phi must not help. This gives pointwise tr(S(eps-I)) >= k^2 |s_phi| where s_phi = f f'/rho^2 < 0. ROUTINE (lamination formula).
4. chi R'(chi) controls the integral of k^2 |f f'|/rho^2, and R is bounded, so this integral tends to 0 along a sequence. PLAUSIBLE, needs care (scaling eps-I must stay inside the closure at larger chi, or use the derivative of a fixed microstructure).
5. |f'| <= C f on z <= 0, uniform in the design, by comparison. ROUTINE. Hence D'_phi = k f'/rho -> 0 in L2.
6. So k can be set to 0 at no cost: F(B,k) - F(B,0) = 2<D'_phi, E_phi(B,0)> -> 0. Short argument. Azimuthal current is useless in the limit.
7. The induced m=1 charge on each meridian blade must then escape to infinity. A cut of the blades at radius L raises F by about c/L with c > 0. OPEN: sign and lower bound of c, control of the m=0 loss (expected L^-3), and the axis. This is the one hard step.
8. The cut design is admissible in the full class and beats R_inf. Contradiction.

### Route B: certified numbers at one chi (for example chi = 100 or 1000)
1. Lower bound for R from an explicit tilted-needle design with trial fields. ROUTINE, the design is dilute.
2. Upper bound for R_ax over all axial designs, below about 3e-5. OPEN: a dual bound for a difference of two energies, using k >= lambda_max(B). The slack is a factor of 10 or more, but it is unknown whether the dual is that tight.
3. Interval check. ROUTINE.

### Route C: equality for all chi
Contradicted by the probe. At small chi equality looks plausible (the leading problem has a unique axial maximiser), but that is only a side result.

## Probe
Finite-volume solver on the meridian plane (m=0 and m=1), adjoint gradient, L-BFGS. Gradient matches finite differences. A filled half-space gives -6.36 against the exact -6.28 at chi=1.
All values are local optima on coarse grids (620 design cells, one check with 1232). They are not bounds.

Cone model (any tensor with trace <= s, axial means k >= lambda_max(B)):
| s | axial | full |
|---|---|---|
| 1 | 3.9e-6 | 3.7e-5 |
| 10 | 4.3e-6 | not run |
| 30 | 4.1e-6 (4.4e-6 on finer grid) | 9.2e-5 (8.9e-5 on finer grid) |
| 1000 | 4.6e-6 | 1.54e-4 |

Attainable two-phase tensors at finite chi (cylinder families only):
| chi | axial | full |
|---|---|---|
| 3 | 1.18e-7 | 1.29e-7 |
| 10 | 1.16e-6 | 3.44e-6 |
| 100 | 1.3e-6 | 6.6e-5 |
| 1000 | -2e-8 (stuck) | 1.5e-4 |

- The axial value saturates. The full optimum has no
[... 8773 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:23:50

````
command:
cd /WORK; head -c 9000 notes_literature.md; echo; echo =====; head -c 5000 input/problem.json; echo; head -c 3000 input/related_index.md

description:
Read prior work and problem
````

### TOOL RESULT  2026-12-31T10:23:50

````
[setup line removed]
Closest earlier result: Yue Ma, public issue #12539 (accepted 2026-12-29), file axial.md, opening statement: 0 <= R - R_ax = O(chi^8) as chi -> 0. It says it does "not establish equality or a strict gap at any fixed contrast".

- Papers: opened 1911.10295 (lines 355-400), 2412.01483 (keyword lines), abstracts and headings of 2602.20203, 2011.11870, 1709.08814, 1103.4386, 1112.1348, 2612.39214, 1701.07939, 2607.07218. No axial versus unrestricted comparison of suprema seen.
- Citing papers: ran for 1911.10295 (17, INSPIRE only), 2412.01483 (2, INSPIRE only), 1410.8049 (1), 1111.4224 (25), with title filters. No title on this question. INSPIRE lists can be incomplete.
- Public issues: PC-91261 has only #12539. The proposal #11291 has two comments, both automatic or administrative, with no proof or sketch. Searches "casimir repulsion", "Casimir-Polder", "axial symmetry dielectric" gave no other issue on it. The site page says "Open: no solution is known", with 1 accepted community result.
- Theses: nine thesis searches (titles only). One match opened: P. Venkataram, Princeton 2020, handle 88435/dsp01b8515r315, PDF pages 140-152 by keyword. It repeats the bounds of 1911.10295. No axial comparison seen.
- GitHub: code_search.md has only keyword noise (repository names and Casimir keywords checked, no file opened). Repository searches "casimir repulsion" and "casimir-polder" gave only the proposer's repository, still at its single commit cf80f0f5. The first 400 repositories of the proposer by creation date were filtered by name. dielectric-force-sign (README read) is about two charged spheres, another question. The solver's repository tree has no newer file named for this problem.
- Zenodo and personal pages: two Zenodo queries, two web searches aimed at Zenodo, github.io and 2026 preprints. Nothing on this question. 25732030 (flat gap attraction) is another question, judged by title only.

## Main target: strict gap at some finite contrast

Abstract statement: maximise a difference-type functional 2 chi <D, (I + chi M P M)^{-1} M G> over all characteristic functions M in a half-space, with rotation-invariant data. Then for some finite chi the supremum over rotation-invariant M is strictly smaller than the supremum over all M. In homogenization words: the axisymmetric relaxed problem, whose azimuthal eigenvalue is the arithmetic mean, is strictly worse than the full one.

Searched: the physics question directly (isotropic atom, non-axisymmetric dielectric, optimal geometry), the mathematics (symmetry breaking in two-phase conductor design, relaxation with several state equations, azimuthal laminates, ribs in axisymmetric structures), and the sources above.

Found:
- 1911.10295, lines 388-392: optimal structures are expected to "look very different from the high-symmetry geometries proposed thus far". This is an expectation about inverse design, not a theorem, and it does not compare axial with non-axial designs. The thesis repeats it (PDF page 152). Quote it, since a reviewer may call the answer expected.
- 2412.01483: numerical design for a probe polarised along x, ring-like result. No isotropic trace, no bound.
- 2602.20203: atom off the axis of a ring. The body stays axial. Not the same question.
- Symmetry breaking for two-phase problems in a ball is known (1701.07939 torsion, 2607.07218 Robin eigenvalue, abstracts read). These have other functionals and a volume constraint, and do not give the target as a corollary. They are precedents to cite. "Symmetry breaking in optimal design" is not new as a phenomenon.
- Proposer's proof.md, section 25: "We have not found an exact fixed-contrast symmetrization or a rigorously separated pair of bounds."

Still new: the whole answer NO, by any proof of a strict gap at one contrast.

## Route B: explicit contrast with certified bounds

Abstract statement: at one given chi, a certified lower bound for R lies above a certified upper bound for R_ax.
Same searches. The bounds of 1911.10295 cover 
[... 6251 more characters cut ...]
````

## ASSISTANT  2026-12-31T11:17:23

The main point so far is a shortcut in Route A: in the limit, `f'` must vanish on all the material. I'm saving it, along with the obstacles, before going further.

### TOOL CALL Bash  2026-12-31T11:17:29

````
command:
cd /WORK; cat >> notes.md <<'E'
# notes (session started 2026-12-31 10:23 UTC)
Public issue check 10:23: only #12539 (partial, O(chi^8)). Target open.

## Facts for Route A (chi -> inf), derived by hand, not yet written out
Mask level, A axial near-optimal in full class, tau=log chi.
F1. T_chi G: d^j/dtau^j of <D,TG> bounded uniformly in chi (T commutes with (1+chi MPM)^-1). R nondecreasing (HS spheres), bounded.
    So limsup dF/dtau <= 0, i.e. chi int_A tr S -> <=0. Holds for ALL chi->inf, no subsequence.
F2. Slits (normal n): int_A w(chi trS + chi^2 n.Sn) >= -small. Choose n with n.Sn<=0: chi int_A |S| -> 0, chi^2 int_A (S)^- -> 0.
F3. Needles in vacuum: S^+ -> 0 in L1loc(z<0). So limit f*f'* <= 0.
F4. |f'| <= C f outside B(e3,1/2) (comparison; f >= grounded half space value). So chi int_A f'^2/rho^2 -> 0.
F5. Hence f' is the m=1 GROUNDED solution on the whole material set Sigma in the limit.
    For BOUNDED eps (no loss of compactness): f'=0 on supp => p'=0 => f'=f0' != 0. Contradiction at once.
F6. For grounded Sigma: Q' = half-plane charge of f' > 0 strictly: reduite U of the m=1 superharmonic function 1, U=N[lam], lam>=0,
    d_rho U(0,a) strictly decreasing in a. Compact Sigma: far field of f' is alpha1' rho/r^3, alpha1'>0, contradicts F3.
Obstacle: Sigma noncompact (blades to infinity, conductance growing outward) + axis wires (leak of m=1 potential through the core).
E
date -u

description:
Save key insights to notes
````

### TOOL RESULT  2026-12-31T11:17:29

````
Thu Dec 31 11:17:29 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:23:59

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## State after second long think
T1 (container theorem, looks fully provable): Omega axial bounded container, positive distance from axis. If R_ax^Om(chi)>0 for some chi then R_ax^Om(chi) < R^Om(chi) for ALL large chi.
  Proof: assume equality along chi_n->inf. F1,F2,F4 => int_A K'^- -> 0 (K'=chi f'/rho on A) and chi int_A f'^2 -> 0.
  Test m=1 eq with 1: int K' = - int (f'-f0')/rho drho dz =: -N. So N <= o(1).
  Limit f'_* : f'_*=0 where response sits, v=f'_*-f0' >=0 by max principle => N_* > 0 unless v=0; v=0 => no response => F->0, contradiction.
Whole question: remaining obstacle = escape of the m=1 charge to infinity or into the axis.
  Infinity: cap (blades, r in [L,2L]) + cut costs L^-3, gains 2 Q Phi / C. Axis: C ~ L log(1/rho2) while m=0 cost of clearing a tube is ~1/log(1/rho2).
Trick: any FINITE modification realizable at contrast K*chi (K fixed) gains only o(1), since R(K chi)-R(chi)->0.
E
grep -n "^#" dl/repo/proof.md | head -40; ls dl dl/repo

description:
Save state, check time and proposer's proof headings
````

### TOOL RESULT  2026-12-31T11:23:59

````
Thu Dec 31 11:23:59 UTC 2026
1:# Must the best repeller be sought in 3D?
3:## Isotropic Casimir–Polder response at zero Matsubara frequency
20:# 1. Exact question
41:# 2. Physical normalization
64:# 3. Basic estimates and sign
88:# 4. Results for review
113:# 5. A uniform expansion
136:# 6. Truncating arbitrary shapes
163:# 7. Where can a repeller live?
188:# 8. The projection in stretched coordinates
210:# 9. Separating the mean
232:# 10. A uniform commutator
251:# 11. The sharp local bound
274:# 12. Maximization and integration
299:# 13. A physical-space layer lemma
316:# 14. Gradient and curl estimates
343:# 15. Recovery and necessity
362:# 16. Exact response of fine layers
388:# 17. Passing through the inverse
419:# 18. Why the tilt matters
443:# 19. Positivity for all finite contrasts
463:# 20. A finite-period trial polarization
492:# 21. Two projection errors
519:# 22. A specified binary geometry
543:# 23. Independent checks
557:# 24. Relation to prior work
569:# 25. What would settle the question?
dl:
ax
fs
issue
repo
thesis
yuema

dl/repo:
README.md
log.md
proof.md
````

### TOOL CALL Bash  2026-12-31T11:31:07

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## BREAKTHROUGH PLAN (full answer NO), third long think
Budget: any modification of the axial near-optimiser that is a bounded tensor >= I gains at most R_inf - F(A_n) = o(1), whatever contrast it needs. So a FIXED gain (indep. of n) is a contradiction.
G. Gain lemma (m=1). phi = f'. In limit phi=0 on A, |phi|<=C f. For test U (0<=U<=1) with finite energy b'(U) in the slit design (k=0),
   optimal obstacle design (keep f_new <= cU on A by azimuthal conductor k') gains >= c0 (int U dmu')^2 / b'(U). mu' = charge of f'. int 1 dmu' = int (f'-f0')/rho > 0.
   Proof idea: d = cU - f_new >=0 on A, b(d) + src(d) = c b(U,d) => src(d) <= c^2 b(U)/2, and |mu'| <= C nu.
I. Infinity: cap = meridian-conducting blades on r in (L,2L), nothing outside. m=0 cost C L^-3. U=1 inside, b'(U) ~ L + axis term.
X. Axis: excise T={rho<P(z)}, put N thin off-axis tubes on the ring rho=P, tube j wired to blades with phi in sector j (horizontal leads).
   Each tube carries a stretched copy of the content of T: log r = s log rho, s>=N. m=0 form reproduced EXACTLY (e_rho=(s/N)(1+chi 1_A), e_z huge, all >= 1).
   No azimuthal leak in the core any more. Extra cost: only vacuum energy of the emptied T with boundary data g(P(z),z) <= C * (energy of g in the log-shell at P).
   Choose P(z)=exp(-I (1+|z|)^(-3/2)); shells: int dI cost(I) <= C so liminf I*cost(I)=0; b'(U) <= C(I+L); L = I^(1/2). Gain c/(I+L) > cost.
Order: I, L, then N, then n -> infinity.
E

description:
Save the full proof plan with timestamp
````

### TOOL RESULT  2026-12-31T11:31:07

````
Thu Dec 31 11:31:07 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:39:17

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## CLEAN PROOF for bounded axial container Omega with dist(Omega, axis)>0 (complete on paper)
a. Realisation: every bounded tensor E>=I (E=I off Omega) has F(E) <= R_inf^Om = lim R^Om(chi). Rank-3 laminate with vacuum matrix:
   th (A-I)^-1 = I/chi + (1-th) sum m_i e_i e_i, so eigenvalues b_i>0 for th=(1+3/chi)/(1+sum 1/b_i), all chi large.
b. A_n axial, F(A_n)->R_inf. For every B-dot with |B-dot|<=B: |F''|<=C, so sup |2 int B-dot grad u . grad u'| -> 0. Azimuthal choice: chi int_A |f phi|/rho -> 0. (phi=f')
c. |phi|<=C f => chi int_A phi^2/rho -> 0.
d. v=phi-f0'. Test with v^-: ||v^-||->0 because f0'<=-m on Omega.
e. Gain lemma EXACT at finite n: slit design + obstacle penalty chi (w-cU)^+ on A. gain/2 = c M - (chi int_A |phi| d) >= c M - C c^2 b(U), M=-chi int_A phi U/rho = int v dLU.
   U=min(1, rho/rho0, K rho/r^3) supersolution, =1 on Omega.
f. gain->0 => M->0 => v=0 on {U=1} => v=0 in z>0 => <D1,T D1> -> 0 => W0 -> 0 (trial g0*clip(phi/f0')) => F->0. So R_inf^Om=0.
=> if F>0 for some design in Omega: R_ax^Om(chi)<R^Om(chi) for all large chi.
Whole question needs: L*cost(cap at L)->0 and the axis. Axis: copies trick. Infinity: chains/N0 channels, open (see long think 4).
E

description:
Record clean container proof and time
````

### TOOL RESULT  2026-12-31T11:39:17

````
Thu Dec 31 11:39:17 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:45:55

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## Long think 5: contrast-increment trick (IMPORTANT)
I1. Tensor on A with meridian eigenvalue chi and azimuthal kappa in [chi/(1+h), chi] is a rank-3 laminate at contrast chi+h (exact, from m_i>=0).
    So R(chi+h) >= F(any such tensor). Boundedness of R makes sum over chi of [R(chi+1)-R(chi)] finite.
I2. Gain lemma with base kappa=chi/2, penalty (chi/2)(w-cU)^+: gain >= c M^2/q0(U), M=-chi int_A phi U/rho, q0(U)<=C chi if U fixed.
    M = int v dLU + chi int_A rho grad phi . grad U  <-- the second term is only zero if U is constant on A. (I first forgot it.)
I3. Saint-Venant for ISOTROPIC axial masks, m=1: energy in rho<s is <= C s^2, energy in r>R is <= C R^-2, uniform in chi, A.
    => flux of f' into tube rho<s is <= C s (chi H)^(1/2). So U=1 for rho>chi^-1 works near the axis: q0 <= C chi log chi.
    => R(chi+1) - R_ax(chi) >= c/(chi log chi), sum diverges => EVERY BOUNDED CONTAINER (axis included): gap for arbitrarily large chi.
Infinity still open: f' current may run to radius R_chi with log R_chi ~ sqrt(log chi) in conductors of growing thickness.
Pair condition (limit, z<0): (Dg)(Dg')+(Df)(Dphi)<=0 for all pairs x,y (thin wires).  Discrete lemma: antitone potentials + j j'>=0 at nodes => one vanishes.
E

description:
Save contrast-increment trick and time
````

### TOOL RESULT  2026-12-31T11:45:55

````
Thu Dec 31 11:45:55 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:54:39

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'

# FULL PROOF FOUND (12:0x UTC): answer NO. No container needed. Use this version, it replaces everything above.
Thm: exists c, chi*: R(chi+1)-R_ax(chi) >= c/(chi log chi) for chi>=chi*. R bounded, nondecreasing => Sum_n [R(n)-R_ax(n)] = infinity => strict gap at infinitely many integers.
Notation meridian half plane rho>0; <a,b>=int rho grad a.grad b + ab/rho; phi=f'=v+f0'; f0'=3rho(z-1)/r^5; zeta=f0'(rho,-|z|); Phi=v+zeta (=phi in z<=0);
 a=1+chi 1_A; <Phi,X>_a = int s X(rho,0) drho, s=6rho^2(rho^2-4)/(1+rho^2)^{7/2}, S=int|s|.
1 Layering lemma (self-contained proof, div-curl for p(N psi)). Sheets normal e_phi at contrast chi+1, theta=chi/(chi+1): eigenvalues (chi,chi,chi/2). Rank-3: (chi,chi,chi). So R(chi+1)>=F(E'), E'=k=chi/2 on A n {phi<0}.
2 Positivity: sheets I-e(x)e at tan(theta)>6.33, first order in theta. r^-6(5-3c^2). R>0 for every chi even.
3 gain exact = 2 pi chi int_{A} w phi^- /rho, w>=f (less absorption), f>=phi^-/C0 (comparison outside B(e3,1/2)) => G:=chi int_A (phi^-)^2/rho <= C gain.
4 T_tau: int_{Phi^-<tau} a rho|grad Phi|^2 <= tau S. log test: int_{tau<Phi^-<s1} a rho|grad Phi|^2/Phi^- <= S log(s1/tau).
  => chi int_{A,phi^->tau}|grad phi| <= (S log(s1/tau) G/tau)^{1/2}. tau=sqrt(eps)/chi, gain<=eps/(chi log chi) => ->0.
5 Decay: weight e^{2 kap l}, l=hyperbolic distance (metric |dx|/rho) from (1,0), kap=3/4: int a e^{2kap l}(rho|grad Phi|^2+Phi^2/rho)<=C uniform. Circle: int = 2 pi sinh l.
6 U_L(l) cutoff. phi^+ : test (1-U)min(Phi^+/tau,1): -int a rho grad Phi^+.grad U <= int_{|log rho|>L}|s|.
7 => limsup int v U_L/rho <= e_L->0. v^-: test U_{L'}^2 v^-, uses f0'^2<=phi^2 on {v<0}, G->0.
8 => v_n->0 weakly, H1=-<v_n,zeta>->0, F1->0; m=0 trial g0(1-chi_c(1-lam*eta)), eta=clip(phi/f0',0,1), lam cuts axis (log) and infinity => W0->0 => F0->0. Contradiction with F(A_n)>=R(1)-o(1)>0.
E
python3 -I /TOOLS/list_issues.py PC-91261 2>&1 | cut -c1-300 | head -20
python3 -I - <<'E'
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:1800])
E
cat out/log.md | head -40; ls out runs

description:
Save the full proof plan, recheck public issues, read problem statement and log
````

### TOOL RESULT  2026-12-31T11:54:40

````
Thu Dec 31 11:54:39 UTC 2026
#12539 by yuema137, 2026-12-29T01:48:07Z, labels type:solution,no-checker,accepted
  [PC-91261] Solution: An eighth-order bound on the advantage of breaking axial symmetry
  Result: Both suprema are $\pi\chi^7/69672960+O(\chi^8)$ as $\chi\downarrow0$. In particular $0\le R-R_{\rm ax}=O(\chi^8)$. 

1 issue(s) name PC-91261
no : 9011291
id : PC-9011291
title : [Newly posed problem] Can breaking axial symmetry improve static Casimir–Polder repulsion?
type : pending proposal
proposal_issue : 11291
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Origin

Newly posed from my own research

### Field

Fluctuation forces — electric zero Matsubara mode, dielectric design, homogenization.

### Statement

Place a fixed isotropically polarizable electric dipole probe at unit height in vacuum. A design is any bounded measurable set $A\subset\{x\in\mathbb R^3:x_3\le 0\}$ of nonmagnetic dielectric, with scalar relative permittivity $1+\chi$ inside and 1 outside, $0<\chi<\infty$. Let $M$ multiply by its indicator. No common container, material budget, connectedness or feature scale is imposed.

Write $v=e_3$ and, on the lower half-space, put
$$
G_a(x)=\nabla_x\nabla_x^T |x-av|^{-1},\qquad
G=G_1,\quad D=\partial_aG_a|_{a=1}.
$$
Extend these fields by zero above the plane. Let $P$ be the whole-space orthogonal projection with Fourier symbol $kk^T/|k|^2$ for $k\ne0$, acting columnwise. The normalized upward force in the static electric term is
$$
 F_\chi(A)=2\chi\langle D,(I+\chi MPM)^{-1}MG\rangle
$$
with the real $L^2$ Frobenius pairing. We optimize this component only; lateral force is allowed.

Let $R(\chi)$ be the supremum of $F_\chi$ over those designs and $R_{\rm ax}(\chi)$ its supremum when $M$ depends only on cylindrical radius and height a.e. **Is $R_{\rm ax}(\chi)=R(\chi)$ for every finite $\chi>0$?** Neither supremum need be attained for the question to make sense.

### Best known result

Venkataram et al. derive bounds allowing repulsion even with an isotropic probe. The numerical inverse design example of Kilianski et al. uses a selected polarization. Neither compares the two binary design suprema.

**Results for review.** Both suprema are strictly positive and finite at every positive finite contrast, and
$$
 R_{\rm ax}(\chi)\sim R(\chi)\sim \pi\chi^7/69\,672\,960\qquad(\chi\downarrow0).
$$
For $\chi=1$ a sp
# Log

- 2026-12-28 07:25 UTC. Read the problem and the discussion. No earlier answer found.
- 2026-12-28 07:30 UTC. Opened the sources. Two web searches found no comparison of axial and general designs.
- 2026-12-28 07:31 UTC. Built a relaxed solver for the two angular sectors. Gradient and half-space checks passed. General designs beat axial ones by a factor of 10 to 22.
- 2026-12-28 07:32 UTC. High contrast, finer grid and conductor-like starts. The gap stays. Conducting plates with holes and rings all attract.
- 2026-12-28 07:33 UTC. Cutting a conducting plate at radius L raises the force by about c/L once azimuthal conduction is removed. First finite-contrast runs were invalid because of a variable name clash. They were repeated.
- 2026-12-28 07:34 UTC. Finite-contrast tensors. Small gap at contrast 3, factor 3 at contrast 10, large gap at contrast 100. Axial runs at contrast 100 and 1000 converged poorly.
- 2026-12-28 07:36 UTC. Longer restarts at high contrast. Best axial value 4.6e-6, best general value 1.54e-4. These are local optima, not bounds.
- 2026-12-28 07:37 UTC. Decision to attempt a proof of a strict gap at large contrast.

## 2026-12-31 10:23 UTC: prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages. No source compares the axial and unrestricted suprema at fixed contrast. The closest is issue #12539, which bounds the difference by O(chi^8) at small contrast. The main target stays open.
out:
log.md
sources.md

runs:
ax_1.log
ax_100
[... 944 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:54:41

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91261 --comments 11291 2>&1 | cut -c1-1500 | tail -30; grep -n "^#" dl/repo/proof.md | head -40; grep -n -i "tensor\|laminat\|homogen\|relax" dl/repo/proof.md | head -20; grep -n -i "http\|arxiv" notes_literature.md | cut -c1-200 | head -40

description:
Read proposal comments, headings of the proposer's proof and prior sources
````

### TOOL RESULT  2026-12-31T11:54:42

````
#12539 by yuema137, 2026-12-29T01:48:07Z, labels type:solution,no-checker,accepted
  [PC-91261] Solution: An eighth-order bound on the advantage of breaking axial symmetry
  Result: Both suprema are $\pi\chi^7/69672960+O(\chi^8)$ as $\chi\downarrow0$. In particular $0\le R-R_{\rm ax}=O(\chi^8)$. 

1 issue(s) name PC-91261
1:# Must the best repeller be sought in 3D?
3:## Isotropic Casimir–Polder response at zero Matsubara frequency
20:# 1. Exact question
41:# 2. Physical normalization
64:# 3. Basic estimates and sign
88:# 4. Results for review
113:# 5. A uniform expansion
136:# 6. Truncating arbitrary shapes
163:# 7. Where can a repeller live?
188:# 8. The projection in stretched coordinates
210:# 9. Separating the mean
232:# 10. A uniform commutator
251:# 11. The sharp local bound
274:# 12. Maximization and integration
299:# 13. A physical-space layer lemma
316:# 14. Gradient and curl estimates
343:# 15. Recovery and necessity
362:# 16. Exact response of fine layers
388:# 17. Passing through the inverse
419:# 18. Why the tilt matters
443:# 19. Positivity for all finite contrasts
463:# 20. A finite-period trial polarization
492:# 21. Two projection errors
519:# 22. A specified binary geometry
543:# 23. Independent checks
557:# 24. Relation to prior work
569:# 25. What would settle the question?
58:Equivalently take the trace of the scattered static electric dipole Green tensor with a minus sign. The scalar polarizability, thermal weight and Coulomb normalization do not affect the comparison. The projector itself has eigenvalues zero and one, with no extra Coulomb factor.
364:Now fix any $0<\chi<\infty$, a single physical block $\Omega$ away from the axis and a constant fill $0<t<1$. Define the tensor field
378:The inverse is a contraction. Uniqueness follows also by pairing the homogeneous equation on the block with $B^{-1}\bar p$, using strict positivity there. Consequently
421:Set $a_\nu=e\cdot\nu=(\sqrt{1-c^2}+c)/\sqrt2$. From the differentiated tensor of page 4,
459:The limit does not supply an explicit starting index. To exhibit one fully specified binary geometry we next use a different fill and estimate all errors at a finite period, without substituting a homogenized material for the actual design.
````

### TOOL CALL Bash  2026-12-31T11:55:56

````
command:
cd /WORK; mkdir -p test; cat > test/t1.py <<'E'
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
nr,nz=150,160
re=np.exp(np.linspace(np.log(3e-3),np.log(300),nr+1)); r=np.sqrt(re[1:]*re[:-1])
t=np.linspace(-1,1,nz+1); ze=0.02*np.sinh(np.arcsinh(300/0.02)*t); ze[nz//2]=0; z=.5*(ze[1:]+ze[:-1])
R,Z=np.meshgrid(r,z,indexing='ij'); dr=np.diff(re);dz=np.diff(ze); DR,DZ=np.meshgrid(dr,dz,indexing='ij')
idx=np.arange(nr*nz).reshape(nr,nz)
def edges(a):  # conductances of form int a rho |grad|^2
    cr=re[1:-1,None]*dz[None,:]/(r[1:]-r[:-1])[:,None]*.5*(a[1:]+a[:-1])
    cz=(R*DR)[:,1:]/(z[1:]-z[:-1])[None,:]*.5*(a[:,1:]+a[:,:-1])
    return cr,cz
def form(a,g):
    cr,cz=edges(a)
    I=np.r_[idx[:-1].ravel(),idx[:,:-1].ravel()];J=np.r_[idx[1:].ravel(),idx[:,1:].ravel()];c=np.r_[cr.ravel(),cz.ravel()]
    m=(g*DR*DZ/R).ravel()
    n=nr*nz
    K=sp.coo_matrix((np.r_[c,c,-c,-c],(np.r_[I,J,I,J],np.r_[I,J,J,I])),shape=(n,n)).tocsc()+sp.diags(m)
    return K.tocsc()
rr=np.sqrt(R**2+(Z-1)**2); f0=(R/rr**3).ravel(); f0p=(3*R*(Z-1)/rr**5).ravel()
low=(Z<0).ravel()
rm=np.sqrt(R**2+(np.abs(Z)+1)**2); zeta=(-3*R*(np.abs(Z)+1)/rm**5).ravel()
K1=form(np.ones((nr,nz)),np.ones((nr,nz)))
print('|zeta|^2',zeta@(K1@zeta),'(1.5)','S',np.abs(K1@zeta).sum())
S=np.abs(K1@zeta).sum()
hyp=np.arccosh(1+((R-1)**2+Z**2)/(2*R)).ravel()
def mask():
    A=np.zeros((nr,nz),bool)
    for _ in range(rng.integers(1,12)):
        i0=rng.integers(0,nr);j0=rng.integers(0,nz//2);w=rng.integers(1,70);h=rng.integers(1,30)
        if rng.random()<.5:w=rng.integers(1,4)
        else:h=rng.integers(1,4)
        A[i0:i0+w,j0:min(j0+h,nz//2)]=1
    return A
for k in range(8):
    A=mask();chi=10.**rng.integers(0,7)
    B=form(chi*A,chi*A); K=K1+B
    sol=sl.splu(K)
    # only values of f0 on edges touching A matter; edges lie in z<=0 or cross plane, use zeta-type extension
    v=sol.solve(-(B@f0p)); phi=v+f0p; h=sol.solve(-(B@f0)); f=h+f0
    Phi=v+zeta
    # f with half azimuth on phi<0
    neg=(phi<0).reshape(nr,nz)
    B2=form(chi*A,chi*A*(1-.5*neg)); h2=sl.spsolve(K1+B2,-(B2@f0)); w=h2+f0
    F=2*f0p@(B@f); F2=2*f0p@(B2@w)
    a=A.ravel(); az=(DR*DZ/R).ravel()
    g=chi*np.sum((a*w*np.maximum(-phi,0)*az))
    G=chi*np.sum(a*np.maximum(-phi,0)**2*az)
    vm=np.maximum(-v,0)
    out=[F2-F,g,(w-f)[low].min(), f[low].min(), (np.abs(phi)/f)[low].max(), v@(K1@v)+phi@(B@phi), -v@(K1@zeta), np.sqrt(vm@(K1@vm))]
    # trunc and log tests
    P=np.maximum(-Phi,0); tt=[]
    for tau in (1e-1,1e-3,1e-5):
        T=np.minimum(P,tau); tt.append(T@(K@T)/(tau*S))
        # log test with edges
        s1=P.max(); X=np.log(np.clip(P,tau,s1)/tau) if s1>tau else 0*P
        tt.append((P@(K@X))/(S*np.log(max(s1/tau,1.0001))))
    kap=.75; e=np.exp(kap*np.minimum(hyp,30))
    ga=np.exp(kap*hyp)*Phi; dec=ga@(K@ga)
    print('chi%g'%chi,' '.join('%.3g'%x for x in out),'|',' '.join('%.2f'%x for x in tt),'| dec %.3g'%dec)
E
PY=/TOOLS/python3; OMP_NUM_THREADS=1 $PY -I test/t1.py 1; OMP_NUM_THREADS=1 $PY -I test/t1.py 2; date -u

description:
Numerical test of the lemmas on random axial masks
````

### TOOL RESULT  2026-12-31T11:55:58

````
|zeta|^2 1.4934007691593194 (1.5) S 2.5955222005693903
chi10 0.0315 0.0315 5.53e-11 -4.16e-07 3.1 0.123 0.123 0.0104 | 0.59 0.73 0.05 0.80 0.00 0.79 | dec 5.63
chi10 0.0626 0.0626 1.44e-10 -1.83e-08 14.9 0.291 0.291 0.0173 | 0.61 0.70 0.05 0.79 0.00 0.78 | dec 4.98
chi1e+06 5.48e-09 5.48e-09 4.07e-15 -7.45e-06 14.9 2.71e-09 2.7e-09 0 | 0.57 0.75 0.06 0.80 0.19 0.79 | dec 6.17
chi100 0.0661 0.0661 2.64e-11 -0.00185 122 0.591 0.591 0 | 0.75 0.66 0.07 0.81 0.00 0.82 | dec 3.35
chi1 0.00782 0.00782 1.88e-12 1.35e-10 3.01 0.0401 0.0401 0.00788 | 0.57 0.75 0.06 0.80 0.00 0.79 | dec 5.99
chi100 0.0999 0.0999 7.93e-12 -0.000937 257 0.355 0.354 0 | 0.63 0.71 0.12 0.81 0.01 0.81 | dec 4.74
chi10 0.0058 0.0058 1.04e-11 1.46e-10 3.02 0.0152 0.0152 0.0185 | 0.58 0.74 0.06 0.80 0.01 0.79 | dec 6.1
chi1000 5.98e-08 5.98e-08 9.79e-11 -1.08e-11 3 4.98e-09 4.98e-09 1.18e-05 | 0.57 0.75 0.06 0.80 0.00 0.79 | dec 6.17
|zeta|^2 1.4934007691593194 (1.5) S 2.5955222005693903
chi100 0.0654 0.0654 2.09e-10 -0.00141 52.8 0.526 0.525 0.00984 | 0.73 0.55 0.06 0.75 0.00 0.76 | dec 3.62
chi1000 0.0689 0.0689 4.34e-12 -0.000215 223 0.797 0.797 0 | 0.67 0.42 0.05 0.70 0.01 0.74 | dec 3.49
chi10000 1.05e-07 1.05e-07 1.43e-11 -8.89e-06 14.4 1.42e-08 1.42e-08 0 | 0.57 0.75 0.06 0.80 0.00 0.79 | dec 6.17
chi100 0.00219 0.00219 1.25e-10 -0.00107 14.7 0.0104 0.0104 0.00251 | 0.58 0.74 0.08 0.81 0.00 0.79 | dec 6.01
chi100 0.0656 0.0656 2.19e-13 -0.000616 110 0.398 0.397 0 | 0.71 0.69 0.11 0.81 0.00 0.82 | dec 3.92
chi10 0.00964 0.00964 9.52e-11 -7.21e-08 3.05 0.026 0.026 0.0258 | 0.59 0.74 0.06 0.80 0.01 0.79 | dec 6.07
chi1e+06 5.99e-08 5.99e-08 2.07e-14 -0.000149 149 0.000826 0.000826 0 | 0.57 0.75 0.07 0.81 0.01 0.80 | dec 6.14
chi100000 0.00272 0.00272 6.82e-13 -0.00245 367 1.44 1.43 0.000391 | 93.75 0.09 6053.15 297.50 46.33 3191.69 | dec 373
Thu Dec 31 11:55:58 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:56:09

````
command:
cd /WORK; python3 -I - <<'E'
s=open('test/t1.py').read()
s=s.replace("hyp=np.arccosh","""LU1=sl.splu(K1)
jz=np.argmin(abs(z-1)); ir=0
b=np.zeros(nr*nz); b[idx[ir,jz]]=1; bp=np.zeros(nr*nz); bp[idx[ir,jz+1]]+=1; bp[idx[ir,jz-1]]-=1
q0=LU1.solve(b); q1=LU1.solve(bp)/(z[jz+1]-z[jz-1])
i=np.where((R.ravel()>.2)&(R.ravel()<5)&low)[0]
c=np.sum(f0[i]*q0[i])/np.sum(q0[i]**2); print('dev',np.abs(c*q0[i]/f0[i]-1).max(),np.abs(c*q1[i]/f0p[i]-1).max())
f0=c*q0; f0p=c*q1
zz=f0p.reshape(nr,nz).copy(); zz[:,nz//2:]=zz[:,:nz//2][:,::-1]; zeta=zz.ravel()
S=np.abs(K1@zeta).sum(); print('disc S',S, zeta@(K1@zeta))
hyp=np.arccosh""",1)
open('test/t2.py','w').write(s)
E
PY=/TOOLS/python3; OMP_NUM_THREADS=1 $PY -I test/t2.py 1; OMP_NUM_THREADS=1 $PY -I test/t2.py 2; date -u

description:
Repeat test with discretely harmonic source fields
````

### TOOL RESULT  2026-12-31T11:56:11

````
|zeta|^2 1.4934007691593194 (1.5) S 2.5955222005693903
dev 1.4082815087024887 0.844208269701491
disc S 2.5844006169599805 1.5544197489761098
chi10 0.0309 0.0309 5.9e-11 6.02e-10 3.21 0.123 0.123 0.0104 | 0.59 0.74 0.05 0.80 0.00 0.80 | dec 6.51
chi10 0.0613 0.0613 1.46e-10 4.18e-10 3.26 0.294 0.294 0.0176 | 0.61 0.71 0.05 0.80 0.00 0.79 | dec 5.74
chi1e+06 4.83e-09 4.83e-09 5.26e-15 4.38e-15 3.15 2.35e-09 2.34e-09 0 | 0.57 0.75 0.06 0.81 0.17 0.80 | dec 7.11
chi100 0.0655 0.0655 2.57e-11 2.71e-10 3.58 0.606 0.606 0 | 0.75 0.67 0.07 0.82 0.00 0.83 | dec 3.73
chi1 0.00798 0.00798 1.85e-12 6.36e-10 3.16 0.042 0.042 0.00805 | 0.57 0.75 0.05 0.81 0.00 0.80 | dec 6.9
chi100 0.1 0.1 7.18e-12 1.9e-11 3.36 0.363 0.362 0 | 0.63 0.71 0.12 0.82 0.01 0.82 | dec 5.46
chi10 0.00563 0.00563 9.54e-12 6.46e-10 3.17 0.0149 0.0149 0.0185 | 0.58 0.75 0.06 0.81 0.01 0.80 | dec 7.03
chi1000 5.29e-08 5.29e-08 1e-10 4.73e-10 3.15 4.32e-09 4.32e-09 1.11e-05 | 0.57 0.75 0.05 0.81 0.00 0.80 | dec 7.11
|zeta|^2 1.4934007691593194 (1.5) S 2.5955222005693903
dev 1.4082815087024887 0.844208269701491
disc S 2.5844006169599805 1.5544197489761098
chi100 0.0626 0.0626 2.03e-10 2.49e-10 3.63 0.519 0.519 0.00965 | 0.72 0.57 0.06 0.76 0.00 0.77 | dec 4.08
chi1000 0.066 0.066 4.21e-12 1.07e-11 3.62 0.786 0.786 0 | 0.67 0.44 0.05 0.71 0.01 0.75 | dec 4.23
chi10000 9.35e-08 9.35e-08 1.37e-11 1.59e-10 3.15 1.26e-08 1.26e-08 0 | 0.57 0.75 0.05 0.81 0.00 0.80 | dec 7.11
chi100 0.002 0.002 1.57e-10 1.03e-10 3.19 0.00965 0.00965 0.00239 | 0.58 0.75 0.08 0.81 0.00 0.80 | dec 6.87
chi100 0.0657 0.0657 2.15e-13 4.19e-12 3.48 0.412 0.412 0 | 0.70 0.69 0.11 0.82 0.00 0.83 | dec 4.39
chi10 0.00904 0.00904 9.11e-11 5.63e-10 3.18 0.0242 0.0242 0.0245 | 0.58 0.75 0.06 0.81 0.01 0.80 | dec 6.99
chi1e+06 5.48e-08 5.48e-08 1.98e-14 2.26e-11 3.16 0.00077 0.00077 0 | 0.57 0.75 0.07 0.81 0.01 0.81 | dec 7.08
chi100000 0.00266 0.00266 7.9e-13 1.22e-13 4.18 1.49 1.48 0.000397 | 91.21 0.10 5846.68 287.77 46.53 3099.20 | dec 398
Thu Dec 31 11:56:11 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:56:17

````
command:
cd /WORK; python3 -I - <<'E'
s=open('test/t2.py').read()
s=s.replace("    I=np.r_[idx","    if a[0,-1]==0: cz[:,nz//2-1]=0\n    I=np.r_[idx",1)
open('test/t2.py','w').write(s)
E
PY=/TOOLS/python3; for i in 2 3 4 5 6; do OMP_NUM_THREADS=1 $PY -I test/t2.py $i | grep chi > test/o$i & done; wait; cat test/o*|sort -t'|' -k2 | tail -42| cut -c1-190; date -u

description:
Fix plane-crossing edges and rerun random tests
````

### TOOL RESULT  2026-12-31T11:56:18

````
[1]   Done                    OMP_NUM_THREADS=1 $PY -I test/t2.py $i | grep chi > test/o$i
[2]   Done                    OMP_NUM_THREADS=1 $PY -I test/t2.py $i | grep chi > test/o$i
[3]   Done                    OMP_NUM_THREADS=1 $PY -I test/t2.py $i | grep chi > test/o$i
[4]-  Done                    OMP_NUM_THREADS=1 $PY -I test/t2.py $i | grep chi > test/o$i
[5]+  Done                    OMP_NUM_THREADS=1 $PY -I test/t2.py $i | grep chi > test/o$i
chi100000 0.00265 0.00265 7.89e-13 1.22e-13 4.18 1.47 1.47 0.000395 | 0.15 0.10 0.68 0.26 0.02 0.51 | dec 0.553
chi1e+06 9.05e-05 9.05e-05 1.12e-19 3.5e-17 3.97 1.12 1.12 0 | 0.54 0.42 0.13 0.63 0.27 0.71 | dec 1.98
chi1 0.000517 0.000517 5.99e-12 6.34e-10 3.15 0.00313 0.00313 0.00457 | 0.57 0.75 0.05 0.81 0.00 0.80 | dec 7.09
chi10000 9.35e-08 9.35e-08 1.37e-11 1.59e-10 3.15 1.26e-08 1.26e-08 0 | 0.57 0.75 0.05 0.81 0.00 0.80 | dec 7.11
chi100000 8.27e-10 8.27e-10 1.86e-14 2.42e-14 3.15 5.77e-07 5.77e-07 0 | 0.57 0.75 0.05 0.81 0.01 0.80 | dec 7.11
chi10 0.000655 0.000655 1.84e-11 5.17e-10 3.19 0.00526 0.00526 9.58e-05 | 0.57 0.75 0.06 0.81 0.00 0.80 | dec 6.89
chi100 0.00495 0.00495 1.91e-10 3.27e-10 3.17 0.018 0.018 0.0365 | 0.57 0.75 0.06 0.81 0.01 0.80 | dec 7.02
chi10 7.44e-06 7.44e-06 2.79e-11 3.22e-10 3.15 6.43e-06 6.43e-06 0 | 0.57 0.75 0.06 0.81 0.01 0.80 | dec 7.11
chi1e+06 5.48e-08 5.48e-08 1.98e-14 2.26e-11 3.16 0.00077 0.00077 0 | 0.57 0.75 0.07 0.81 0.01 0.81 | dec 7.08
chi1000 7.37e-05 7.37e-05 5.53e-11 9.5e-12 3.18 0.00209 0.00209 5.79e-05 | 0.57 0.75 0.08 0.81 0.01 0.80 | dec 6.82
chi10000 8.42e-05 8.42e-05 4.42e-14 9.37e-15 3.16 0.000343 0.000343 0 | 0.57 0.75 0.09 0.82 0.02 0.81 | dec 7.06
chi100 0.000487 0.000487 6.37e-10 3.45e-10 3.16 0.0031 0.0031 0.000548 | 0.57 0.75 0.10 0.82 0.01 0.81 | dec 7.01
chi1 0.00781 0.00781 6.63e-12 6.41e-10 3.13 0.0478 0.0478 0.023 | 0.57 0.76 0.05 0.81 0.00 0.80 | dec 6.91
chi1 0.0051 0.0051 3.25e-11 6.2e-10 3.14 0.0297 0.0297 0.00517 | 0.57 0.76 0.05 0.81 0.00 0.80 | dec 6.99
chi1 0.00263 0.00263 1.19e-12 6.38e-10 3.15 0.0161 0.0161 0.005 | 0.57 0.76 0.05 0.81 0.00 0.80 | dec 7.05
chi10 0.0474 0.0474 4.34e-12 6.25e-10 3.14 0.184 0.184 0.00673 | 0.57 0.76 0.06 0.82 0.01 0.81 | dec 6.2
chi1e+06 9.81e-08 9.81e-08 2.18e-14 1.74e-12 3.3 0.0221 0.0221 0 | 0.58 0.75 0.06 0.81 0.01 0.80 | dec 6.28
chi10 0.00904 0.00904 9.11e-11 5.63e-10 3.18 0.0242 0.0242 0.0245 | 0.58 0.75 0.06 0.81 0.01 0.80 | dec 6.99
chi100 0.002 0.002 1.57e-10 1.03e-10 3.19 0.00965 0.00965 0.00239 | 0.58 0.75 0.08 0.81 0.00 0.80 | dec 6.87
chi1e+06 1.08e-07 1.08e-07 7.48e-22 7.82e-23 3.3 0.00926 0.00926 0 | 0.58 0.75 0.08 0.81 0.02 0.81 | dec 6.53
chi10 0.00289 0.00289 4.35e-11 4.11e-10 3.17 0.00879 0.00879 0.00146 | 0.58 0.75 0.08 0.82 0.01 0.81 | dec 7.02
chi100 0.0134 0.0134 5.3e-10 5.74e-10 3.25 0.0719 0.0719 0.000905 | 0.59 0.74 0.12 0.82 0.01 0.82 | dec 6.02
chi10 0.00727 0.00727 5.98e-11 2.33e-10 3.2 0.0252 0.0252 0 | 0.59 0.75 0.08 0.82 0.01 0.82 | dec 6.92
chi1000 0.000298 0.000298 2.94e-14 1.19e-13 3.4 0.0523 0.0523 0 | 0.60 0.75 0.12 0.81 0.02 0.80 | dec 5.75
chi100 0.0116 0.0116 2.22e-11 1.86e-10 3.32 0.0528 0.0528 0 | 0.61 0.74 0.09 0.83 0.01 0.83 | dec 6.3
chi100000 0.000132 0.000132 8.86e-16 1.4e-12 3.25 0.062 0.062 0 | 0.62 0.74 0.09 0.83 0.06 0.83 | dec 6.71
chi1000 0.000518 0.000518 2.94e-12 8.43e-11 3.32 0.0961 0.0961 0 | 0.62 0.75 0.12 0.82 0.02 0.81 | dec 5.79
chi1000 0.0739 0.0739 9.48e-14 2.48e-12 3.53 0.491 0.491 0 | 0.63 0.64 0.07 0.80 0.00 0.82 | dec 3.82
chi10 0.0669 0.0669 5.63e-11 5.82e-10 3.26 0.325 0.325 0.00455 | 0.65 0.73 0.05 0.81 0.01 0.80 | dec 5.5
chi100000 0.000709 0.000709 1.73e-15 4.04e-14 3.82 1.01 1.01 0 | 0.66 0.36 0.39 0.70 0.06 0.78 | dec 3.03
chi1000 0.0143 0.0143 2.62e-11 5.04e-12 3.75 0.452 0.452 0.0038 | 0.66 0.63 0.15 0.78 0.01 0.78 | dec 3.92
chi1000 0.066 0.066 4.21e-12 1.07e-11 3.62 0.786 0.786 0 | 0.67 0.44 0.05 0.71 0.01 0.75 | dec 4.23
chi100 0.0624 0.0624 2.03e-10 2.49e-10 3.63 0.518 0.518 0.00963 | 0.69 0.
[... 778 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:59:24

````
command:
cd /WORK; echo "12:xx lemmas tested numerically (test/t2.py), all hold. C0 observed <=4.2 vs 7 proved. Writing out/proof.md." >> notes.md
cat > out/proof.md <<'E'
# Breaking axial symmetry gives strictly more static Casimir-Polder repulsion at arbitrarily large contrasts

## 0. Statement

Notation of the question. The probe sits at $e_3=(0,0,1)$. A design is a bounded measurable set $A\subset\{x_3\le0\}$ with relative permittivity $1+\chi$. $F_\chi(A)$ is the normalized upward force, $R(\chi)$ is its supremum over all designs, $R_{ax}(\chi)$ is its supremum over axially symmetric designs.

**Theorem.** (a) $R$ is nondecreasing, bounded, and $R(\chi)\ge R(1)>0$ for $\chi\ge1$.
(b) There are constants $c>0$ and $\chi_*\ge2$ such that for every real $\chi\ge\chi_*$
$$R(\chi+1)-R_{ax}(\chi)\ \ge\ \frac{c}{\chi\log\chi}.$$
(c) Consequently $\sum_{n\ge1}\,[R(n)-R_{ax}(n)]=\infty$. So $R_{ax}(n)<R(n)$ for infinitely many integers $n$. The set of real $\chi$ with $R_{ax}(\chi)<R(\chi)$ has infinite Lebesgue measure.

**The answer to the question is therefore No.** The constants $c,\chi_*$ come from a compactness argument and are not explicit.

**Proof of (c) from (a) and (b).** For integers $m\ge\chi_*$ and $N>m$,
$$\sum_{n=m}^{N}[R(n)-R_{ax}(n)]=\sum_{n=m}^{N}[R(n+1)-R_{ax}(n)]-[R(N+1)-R(m)]\ \ge\ \sum_{n=m}^{N}\frac{c}{n\log n}-\sup R .$$
The right side tends to infinity because $\sum 1/(n\log n)$ diverges and $\sup R<\infty$. All terms are nonnegative, so infinitely many are positive. For the second statement integrate over $\chi$ instead of summing: $\int_m^N[R(\chi)-R_{ax}(\chi)]d\chi\ge\int_m^N\frac{c\,d\chi}{\chi\log\chi}-\sup R$, because $\int_m^N[R(\chi+1)-R(\chi)]d\chi\le\int_N^{N+1}R\le\sup R$. The integrand is bounded, so it is positive on a set of infinite measure. (For fixed $A$ the function $\chi\mapsto F_\chi(A)$ is continuous, so $R$ and $R_{ax}$ are lower semicontinuous and hence measurable. The empty design gives $R_{ax}\ge0$.) $\square$

**Idea of (b).** Suppose a nearly optimal axial design has nearly no room for improvement. Cutting it by thin meridional slits lowers its azimuthal conduction, and this is worth contrast $+1$ only. The resulting gain has an exact formula. If the gain is $o(1/(\chi\log\chi))$, then the induced charge of the height derivative of the horizontal dipole field can neither be neutralized inside the design nor escape through conductors to the axis or to infinity. Then this charge vanishes, the design becomes invisible for both dipole orientations, and its force tends to zero. This contradicts (a).

## 1. Tensor designs

Let $r=|x-ae_3|$ and $u_i^a(x)=(x-ae_3)_i/r^3=-\partial_i r^{-1}$, $i=1,2,3$. The columns of $G$ and $D$ are $-\nabla u_i$ and $-\nabla u_i'$ on $\{x_3\le0\}$, where $u_i=u_i^1$ and the prime is $\partial_a$ at $a=1$. The sign cancels in every pairing below. Multiply $u_i$ by a smooth cutoff that is 1 near $\{x_3\le0\}$ and 0 near the probe. This changes nothing on the design, so we may treat $\nabla u_i,\nabla u_i'$ as gradients in $L^2(\mathbb R^3)$ whenever they are multiplied by a field supported in the lower half-space.

A *tensor design* is a bounded measurable field $B\ge0$ of symmetric matrices with bounded support in $\{x_3\le0\}$. For $u$ with $\nabla u\in L^2$ let $w\in\dot H^1$ be the solution of
$$\int\nabla w\cdot\nabla X+\int B(\nabla u+\nabla w)\cdot\nabla X=0\quad\text{for all }X\in\dot H^1, \tag{1.1}$$
which exists and is unique by Lax-Milgram, and set $q=\nabla u+\nabla w$, $T_B\nabla u=Bq$. For $B=\chi1_AI$, (1.1) says $\nabla w=-P(\chi1_Aq)$, so $1_Aq=1_A\nabla u-\chi MPM q$ and $1_Aq=(I+\chi MPM)^{-1}M\nabla u$. Hence with
$$F(B)=2\sum_{i=1}^3\int\nabla u_i'\cdot T_B\nabla u_i\,dx \tag{1.2}$$
we have $F(\chi1_AI)=F_\chi(A)$.

**Lemma 1 (basic facts).** (i) $T_B$ is symmetric and nonnegative, and $\int\nabla u\cdot T_B\nabla u=\min_{w}\{\int B|\nabla u+\nabla w|^2+\int|\nabla w|^2\}$, where $B|\xi|^2$ stands for $B\xi\cdot\xi$.
(ii) If $u$ is one of $u_i,u_i'$, then $\int\nabla u\cdot T_B\nabla u\le\int|\nabla\bar u|^2<\infty$ with $\bar u(x)=u(x_1,x_2,-|x_3|)$. So $|F(B)|$ is bounded by a constant independent of $B$.
(iii) For two tensor designs, $F(B')-F(B)=2\sum_i\int(B'-B)\hat q_i\cdot p_i$, where $\hat q_i$ is the field $q$ for $u_i$ and $B'$, and $p_i$ is the field $q$ for $u_i'$ and $B$.

*Proof.* (i) Let $q,\tilde q$ belong to $u,\tilde u$ with correctors $w,\tilde w$. By (1.1), $\int\nabla\tilde u\cdot Bq=\int\tilde q\cdot Bq-\int\nabla\tilde w\cdot Bq=\int\tilde q\cdot Bq+\int\nabla\tilde w\cdot\nabla w$, which is symmetric, and nonnegative for $\tilde u=u$. For $\tilde u=u$ it is the value of the functional at $w$. The functional is convex with Euler equation (1.1), so this value is the minimum. (ii) Use the trial function $w=-\bar u$, for which $\nabla u+\nabla w=0$ on $\{x_3<0\}$. The function $\bar u$ only uses values of $u$ in the lower half-space, where $u_i$ and $u_i'$ are smooth with square integrable gradient. The bound for $F$ follows from the Cauchy-Schwarz inequality for the form $T_B$. (iii) Drop the index. Let $q=\nabla u+\nabla w$ and $p=\nabla u'+\nabla y$ be the fields for $B$, and $\hat q=\nabla u+\nabla\hat w$ the field for $B'$. By (1.1) for $\hat w$ with $X=y$, $\int B'\hat q\cdot\nabla u'=\int B'\hat q\cdot p-\int B'\hat q\cdot\nabla y=\int B'\hat q\cdot p+\int\nabla\hat w\cdot\nabla y$. By (1.1) for $y$ with $X=\hat w$, $\int B\hat q\cdot p=\int Bp\cdot\nabla u+\int Bp\cdot\nabla\hat w=\int Bp\cdot\nabla u-\int\nabla y\cdot\nabla\hat w$. By symmetry $\int Bp\cdot\nabla u=\int Bq\cdot\nabla u'$. Adding, $\int B'\hat q\cdot\nabla u'-\int Bq\cdot\nabla u'=\int(B'-B)\hat q\cdot p$. $\square$

## 2. Fine layers

Let $\psi$ be either a linear function $x\cdot e$ with $|e|=1$, or $\psi=\varphi/2\pi$, where $\varphi\in(0,2\pi)$ is the azimuthal angle. In both cases $\psi$ is smooth with $\nabla\psi\ne0$ on an open set $O$ with complement of measure zero. Put $e=\nabla\psi/|\nabla\psi|$. For $0<p<1$ and integers $N\ge1$ let $p_N(x)=1$ if the fractional part of $N\psi(x)$ is less than $p$, and $p_N(x)=0$ otherwise.

**Lemma 2 (layers).** Let $B$ be a tensor design and $S$ a bounded measurable set such that on $S$ the vector $e$ is an eigenvector of $B$, $Be=be$. Let $B_N=B$ off $S$ and $B_N=p_NB$ on $S$. Let $B_*=B$ off $S$, and on $S$ let $B_*=pB$ on $e^\perp$ and $B_*e=b_*e$ with
$$\frac1{1+b_*}=\frac p{1+b}+1-p. \tag{2.1}$$
Then $F(B_N)\to F(B_*)$.

*Proof.* Fix $u$ among the $u_i$. Let $w_N,q_N$ belong to $B_N$ and put $\tau_N=\nabla w_N+B_Nq_N$. By (1.1) $\operatorname{div}\tau_N=0$, and testing with $w_N$ bounds $\nabla w_N$ and $q_N,\tau_N$ in $L^2$. Pass to a subsequence with $w_N\rightharpoonup w$ in $\dot H^1$, $w_N\to w$ in $L^2_{loc}$, $\tau_N\rightharpoonup\tau$. Let $q=\nabla u+\nabla w$. Note $p_N\rightharpoonup p$ weakly-* in $L^\infty$.

*Tangential components.* Let $t$ be a smooth vector field with compact support in $O$ and $t\cdot\nabla\psi=0$. As $p_N-p$ is a function of $\psi$, $\operatorname{div}((p_N-p)t)=(p_N-p)\operatorname{div}t$ in the sense of distributions. So $\int(p_N-p)t\cdot\nabla w_N=-\int w_N(p_N-p)\operatorname{div}t\to0$, because $w_N$ converges strongly on the support of $t$. Such $t$ are dense in the $L^2$ fields orthogonal to $e$, and $(p_N-p)\nabla w_N$ is bounded in $L^2$. Hence $\int p_Nt\cdot q_N\to p\int t\cdot q$ for every $t\in L^2$ with $t\perp e$ and compact support.

*Normal component.* Let $Q$ be the 1-periodic Lipschitz function with $Q'=1_{[0,p)}-p$ on $(0,1)$ and $Q(0)=0$. Then $\nabla[Q(N\psi)]=N(p_N-p)\nabla\psi$ on $O$. For $\zeta\in C_c^\infty(O)$, since $\operatorname{div}\tau_N=0$,
$\int\zeta(p_N-p)\nabla\psi\cdot\tau_N=\frac1N\int\zeta\nabla[Q(N\psi)]\cdot\tau_N=-\frac1N\int Q(N\psi)\nabla\zeta\cdot\tau_N\to0$. By density, $\int p_N\eta\,e\cdot\tau_N\to p\int\eta\,e\cdot\tau$ for all $\eta\in L^2$ with compact support.

*Conclusion.* On $S$ let $t\perp e$. Then $t\cdot B_Nq_N=p_N(Bt)\cdot q_N$ with $Bt\perp e$, so its weak limit is $p(Bt)\cdot q=t\cdot B_*q$. For the normal part let $j_N=e\cdot(\tau_N+\nabla u)=(1+p_Nb)\,e\cdot q_N$, with weak limit $j=e\cdot(\tau+\nabla u)$. Then $e\cdot q_N=(1-p_N\frac b{1+b})j_N$, and the normal component step (together with $p_N\rightharpoonup p$ for the fixed function $e\cdot\nabla u$) gives $e\cdot q=(1-\frac{pb}{1+b})j=j/(1+b_*)$. So $e\cdot B_Nq_N=j_N-e\cdot q_N\rightharpoonup j-e\cdot q=b_*\,e\cdot q$. Off $S$ the coefficient is fixed. Therefore $B_Nq_N\rightharpoonup B_*q$ weakly in $L^2$ and $\tau=\nabla w+B_*q$. This field is divergence free, so $w$ solves (1.1) for $B_*$. The solution is unique, so the whole sequence converges, and (1.2) converges. $\square$

**Lemma 3 (realization).** Let $0<\chi<\chi'$.
(i) $R(\chi)\le R(\chi')$.
(ii) Let $A$ be a bounded measurable subset of $\{x_3\le0\}$ and $A_1\subset A$ measurable. Let $B'$ be the tensor design which is $\chi I$ on $A\setminus A_1$, and on $A_1$ has eigenvalue $\chi$ on the plane spanned by $e_\rho,e_3$ and $\chi/2$ in the azimuthal direction $e_\varphi$. Then $F(B')\le R(\chi+1)$.
(iii) If $B$ equals on a bounded measurable set $S\subset\{x_3\le0\}$ the matrix $p\chi(I-e\otimes e)+\frac{p\chi}{1+(1-p)\chi}e\otimes e$ with a constant unit vector $e$ and $0<p<1$, and $B=0$ off $S$, then $F(B)\le R(\chi)$.

*Proof.* Solving (2.1) gives $b_*=pb/(1+(1-p)b)$. So one layering step turns a positive matrix $B$ with eigenvector $e$ into $B_*$ with
$$pB_*^{-1}=B^{-1}+(1-p)\,e\otimes e. \tag{2.2}$$
(iii) is Lemma 2 for $B=\chi1_SI$, because every $B_N$ is a design with contrast $\chi$.
For (i) and (ii) let $m=\frac{\chi'-\chi}{\chi'(\chi+3)}$. Then $0<3m<1$, since $3(\chi'-\chi)<\chi'(\chi+3)$. Define $p_1=1-m$, $p_1p_2=1-2m$, $p_1p_2p_3=1-3m$, so $p_j\in(0,1)$. Start from $\chi'I$ and apply (2.2) with $(p_1,e_1),(p_2,e_2),(p_3,e_3)$ in the Cartesian directions. This gives matrices $\chi'I=B^{(0)},B^{(1)},B^{(2)},B^{(3)}$, all diagonal, and
$(1-3m)(B^{(3)})^{-1}=\frac1{\chi'}I+(1-p_1)e_1\otimes e_1+p_1(1-p_2)e_2\otimes e_2+p_1p_2(1-p_3)e_3\otimes e_3=(\frac1{\chi'}+m)I$. The definition of $m$ gives $\frac{1-3m}\chi=\frac1{\chi'}+m$, so $B^{(3)}=\chi I$.
*Claim.* For $j=0,1,2,3$ and all disjoint bounded measurable $S,S'\subset\{x_3\le0\}$, the tensor design $B^{(j)}1_S+\chi'I1_{S'}$ has $F\le R(\chi')$. For $j=0$ it is a design with contrast $\chi'$. If the claim holds for $j$, apply Lemma 2 with the set $S$ to $B^{(j)}1_S+\chi'I1_{S'}$ with direction $e_{j+1}$. Each $B_N$ has the form of the claim for $j$ with $S$ replaced by $S\cap\{p_N=1\}$. So the limit satisfies $F\le R(\chi')$, which is the claim for $j+1$.
With $j=3$, $S'=\emptyset$ we get (i). For (ii) let $\chi'=\chi+1$, $S=A\setminus A_1$ and take $\chi I1_S+\chi'I1_{A_1\cap\{p_N=1\}}$ with $\psi=\varphi/2\pi$ and $p=\chi/(\chi+1)$. The claim with $j=3$ and $S'=A_1\cap\{p_N=1\}$ bounds $F$ by $R(\chi+1)$. By Lemma 2 the limit $N\to\infty$ has on $A_1$ the eigenvalue $p\chi'=\chi$ on $e_\varphi^\perp$, and by (2.2) $\frac1{b_*}=\frac1p(\frac1{\chi+1}+1-p)=\frac{\chi+1}\chi\cdot\frac2{\chi+1}=\frac2\chi$ in the direction $e_\varphi$. $\square$

**Lemma 4 (positivity).** $R(1)>0$.

*Proof.* Use Lemma 3 (iii) with $\chi=1$, a small ball $S$, and $p\to0$. On $S$, $B=p\,(I-e\otimes e)+\frac p{2-p}e\otimes e=p(I-\frac12e\otimes e)+O(p^2)$. The solution of (1.1) has $\|\nabla w\|\le\|B\nabla u\|=O(p)$, so $T_B\nabla u=B\nabla u+O(p^2)$ and
$$F(B)=p\int_S\partial_a\Big|_{a=1}\sum_i\big(|\nabla u_i^a|^2-\tfrac12(e\cdot\nabla u_i^a)^2\big)dx+O(p^2).$$
The matrix with columns $\nabla u_i^a$ is $r^{-3}(I-3\hat X\hat X^T)$ with $X=x-ae_3$, $\hat X=X/r$. So $\sum_i|\nabla u_i^a|^2=6r^{-6}$ and $\sum_i(e\cdot\nabla u_i^a)^2=(1+3(e\cdot\hat X)^2)r^{-6}$, and the integrand is the derivative of $Q(a)=\frac{11}2r^{-6}-\frac32(e\cdot X)^2r^{-8}$. Take $e=(1,0,1)/\sqrt2$ and the point $x_0=(40,0,0)$. There $X=(40,0,-a)$, $r^2=1600+a^2$, $(e\cdot X)^2=(40-a)^2/2$, and
$$Q'(1)=r^{-8}\Big[-33+\tfrac32\cdot39+\frac{6\cdot39^2}{1601}\Big]>31\,r^{-8}>0 .$$
By continuity the derivative is positive on a small ball $S\subset\{x_3<0\}$ near $x_0$. So $F(B)>0$ for small $p$, and $R(1)\ge F(B)>0$. $\square$

Part (a) of the Theorem is Lemma 3 (i), Lemma 1 (ii) and Lemma 4.

## 3. Axial designs in the half-plane

Let $A$ be an axial design, $\chi>0$. Use cylindrical coordinates $(\rho,\varphi,z)$ and the half-plane $\Pi=\{\rho>0\}$. We write $A$ also for its section in $\Pi$, and $\int$ for $\int d\rho\,dz$. Let $r^2=\rho^2+(z-1)^2$ and
$$f_0=\rho r^{-3},\quad f_0'=3\rho(z-1)r^{-5},\quad g_0=(z-1)r^{-3},\quad g_0'=\partial_ag_0^a|_{a=1}.$$
So $u_1=f_0\cos\varphi$, $u_2=f_0\sin\varphi$, $u_3=g_0$, and $f_0'<0$ for $z<1$.

Let $\mathcal H$ be the Hilbert space of functions $X$ on $\Pi$ with $\|X\|^2=\langle X,X\rangle<\infty$, where
$$\langle X,Y\rangle=\int\rho\nabla X\cdot\nabla Y+\frac{XY}\rho,\qquad \langle X,Y\rangle_A=\chi\int_A\rho\nabla X\cdot\nabla Y+\frac{XY}\rho .$$
Then $\int_{\mathbb R^3}|\nabla(X\cos\varphi)|^2=\pi\|X\|^2$. Truncations of elements of $\mathcal H$ stay in $\mathcal H$. By uniqueness in (1.1) the fields for $u_1,u_1'$ are the gradients of $f\cos\varphi$ and $\phi\cos\varphi$ with
$$f=f_0+h,\quad \phi=f_0'+v,\quad h,v\in\mathcal H,\qquad \langle h,X\rangle+\langle f,X\rangle_A=0,\quad \langle v,X\rangle+\langle\phi,X\rangle_A=0\quad(X\in\mathcal H). \tag{3.1}$$
The dipole along $e_2$ gives the same with $\sin\varphi$. Let $a=1+\chi1_A$ and $\langle X,Y\rangle_a=\langle X,Y\rangle+\langle X,Y\rangle_A$.

**The layer potential.** Let $\zeta(\rho,z)=f_0'(\rho,-|z|)$ and $\Phi=\zeta+v\in\mathcal H$. Then $\Phi=\phi$ for $z\le0$. As $f_0'$ solves $-\operatorname{div}(\rho\nabla f_0')+f_0'/\rho=0$ for $z<0$, integration by parts on both sides of $z=0$ gives $\langle\zeta,X\rangle=\int_0^\infty s(\rho)X(\rho,0)d\rho$ with
$$s(\rho)=2\rho\,\partial_zf_0'(\rho,0)=\frac{6\rho^2(\rho^2-4)}{(1+\rho^2)^{7/2}} .$$
Together with (3.1), and since $\zeta=f_0'$ on $A$,
$$\langle\Phi,X\rangle_a=\int_0^\infty s(\rho)X(\rho,0)\,d\rho\qquad(X\in\mathcal H). \tag{3.2}$$
An antiderivative of $s$ is $-2\rho^3(4+\rho^2)(1+\rho^2)^{-5/2}$. So $S:=\int_0^\infty|s|d\rho=\frac{256}{5^{5/2}}-2<2.6$. Also
$$\|\zeta\|^2=\int_0^\infty s\,\zeta(\rho,0)d\rho=18\int_0^\infty\frac{\rho^3(4-\rho^2)}{(1+\rho^2)^6}d\rho=9\int_0^\infty\frac{t(4-t)}{(1+t)^6}dt=\frac32 .$$

**Lemma 5 (energy).** Let $H=\|v\|^2+\langle\phi,\phi\rangle_A$. Then $H\le\frac32$ and $H=-\langle v,\zeta\rangle$.

*Proof.* By Lemma 1 (i) divided by $\pi$, $H=\min_{w\in\mathcal H}\{\|w\|^2+\langle f_0'+w,f_0'+w\rangle_A\}$, and $w=-\zeta$ gives $H\le\|\zeta\|^2$. By (3.1) with $X=v$, $H=\langle\phi,\phi-v\rangle_A=\langle\phi,f_0'\rangle_A=\langle\phi,\zeta\rangle_A=-\langle v,\zeta\rangle$. $\square$

**Lemma 6 (comparison).** We have $f\ge0$, $|\phi|\le7f$ on $\{z\le0\}$, and $|\phi|\le26$ on $\{z\le0\}$. These bounds hold for all $\chi$ and all axial $A$.

*Proof.* Let $K$ be the half disc $\{r<\frac12\}$ in $\Pi$. It lies in $z>\frac12$. The function $V=v\cos\varphi$ is harmonic in $x_3>0$ and $\int|\nabla V|^2=\pi\|v\|^2\le\frac32\pi$. For $|x-e_3|\le\frac12$ the ball of radius $\frac12$ about $x$ lies in $\{x_3>0\}$, so the mean value property gives $|\nabla V(x)|\le(\pi/6)^{-1/2}(\frac32\pi)^{1/2}=3$. As $V=0$ on the axis, $|v|\le3\rho$ on $\bar K$. In the same way $|h|\le C_A\rho$ on $\bar K$ with some constant depending on $A$.

*Sign of $f$.* Near the source $f\ge\rho(r^{-3}-C_A)>0$. So $f^-=\max(-f,0)$ vanishes near the source, and $f^-\le|h|$ since $f_0\ge0$. Hence $f^-\in\mathcal H$ (away from the source $f_0$ has finite energy). As $f_0$ solves the homogeneous equation away from the source, $\langle f_0,f^-\rangle=0$, and (3.1) gives $\langle f,f^-\rangle_a=0$. This equals $-\langle f^-,f^-\rangle_a$, so $f^-=0$.

*Lower bound on $\partial K$.* Let $r_+^2=\rho^2+(z+1)^2$ and $f_D=\rho(r^{-3}-r_+^{-3})$, the potential above a grounded plane. In $z>0$ the difference $f-f_D=h+\rho r_+^{-3}$ has finite energy, solves the homogeneous equation with coefficient 1, and equals $f\ge0$ on $z=0$. Testing with its negative part shows $f\ge f_D$ in $z>0$. On $\partial K$, $r=\frac12$ and $r_+\ge\frac32$, so $f\ge(8-\frac8{27})\rho=\frac{208}{27}\rho$.

*Comparison outside $K$.* On $\partial K$, $|f_0'|\le3\rho r^{-4}=48\rho$, so $|\phi|\le51\rho\le7\cdot\frac{208}{27}\rho\le7f$. Let $\sigma=\pm1$, $P=7f+\sigma\phi$ on $\Pi\setminus K$. Then $P\ge0$ on $\partial K$. The function $P^-$, extended by zero to $K$, lies in $\mathcal H$ because all four functions $f_0,f_0',h,v$ have finite energy off $K$. As before $\langle P,P^-\rangle_a=0$, so $P^-=0$. Next, $|\phi|\le51\rho\le25.5$ on $\partial K$. Let $Y=(\sigma\phi-26)^+$ on $\Pi\setminus K$ and $Y=0$ on $K$. Then $Y\in\mathcal H$ and $0=\langle\sigma\phi,Y\rangle_a=\int a\rho|\nabla Y|^2+a\sigma\phi Y/\rho$, where both terms are nonnegative. So $Y=0$. $\square$

**Lemma 7 (exact gain).** Let $\phi^-=\max(-\phi,0)$, $\Gamma=\chi\int_A\frac{(\phi^-)^2}\rho$. Then $R(\chi+1)-F_\chi(A)\ \ge\ \frac{2\pi}7\,\Gamma$.

*Proof.* Let $A_1=A\cap\{\phi<0\}$ and let $B'$ be the tensor design of Lemma 3 (ii). It is axial with the same coefficients in the meridional directions. The field of $u_3$ has no azimuthal component, so it does not contribute to Lemma 1 (iii). For $u_1$ let $w\cos\varphi$ be the potential of $B'$ (with $w-f_0\in\mathcal H$). The azimuthal components of the two fields are $-w\sin\varphi/\rho$ and $-\phi\sin\varphi/\rho$. So by Lemma 1 (iii), with two horizontal orientations,
$$F(B')-F_\chi(A)=2\cdot2\cdot\pi\int_{A_1}\Big(-\frac\chi2\Big)\frac{w\phi}{\rho^2}\rho\,d\rho dz=2\pi\chi\int_A\frac{w\phi^-}\rho .$$
We show $w\ge f$. Let $\langle\cdot,\cdot\rangle_{a'}$ be the form of $B'$. For $X\in\mathcal H$, (3.1) for $w$ and for $f$ gives $\langle w-f,X\rangle_{a'}=\langle f,X\rangle_A-\langle f,X\rangle_{B'}=\frac\chi2\int_{A_1}fX/\rho$, where $\langle\cdot,\cdot\rangle_{B'}$ is the part of the form that carries $B'$. With $X=(w-f)^-$ the left side is $-\langle X,X\rangle_{a'}\le0$ and the right side is $\ge0$. So $X=0$. By Lemma 6, $w\ge f\ge\phi^-/7$ on $A$. With $F(B')\le R(\chi+1)$ the claim follows. $\square$

## 4. Uniform estimates

Write $\Phi^\pm=\max(\pm\Phi,0)$, so $\Phi=\Phi^+-\Phi^-$.

**Lemma 8 (truncation and logarithm).** For $0<\tau<26$,
$$\int_{\{\Phi^-<\tau\}}a\rho|\nabla\Phi^-|^2\le\tau S,\qquad \int_{\{\tau<\Phi^-<26\}}a\rho\frac{|\nabla\Phi^-|^2}{\Phi^-}\le S\log\frac{26}\tau .$$
Consequently
$$\chi\int_{A\cap\{\phi^->\tau\}}|\nabla\phi^-|\,\le\Big(S\log\frac{26}\tau\cdot\frac\Gamma\tau\Big)^{1/2}. \tag{4.1}$$

*Proof.* Put $X=\min(\Phi^-,\tau)$ in (3.2): $\int a\rho\nabla\Phi^-\cdot\nabla X+a\Phi^-X/\rho=-\int sX\le\tau S$. Then put $X=\log^+(\min(\Phi^-,26)/\tau)$, which lies in $\mathcal H$ because $\log^+t\le t$ and $X$ is a Lipschitz function of $\Phi^-$ that vanishes at 0. This gives $\int_{\{\tau<\Phi^-<26\}}a\rho|\nabla\Phi^-|^2/\Phi^-+\int a\Phi^-X/\rho\le S\log(26/\tau)$. All terms on the left are nonnegative. On $A$ we have $\Phi=\phi$ and $\phi^-\le26$, and the gradient vanishes a.e. on $\{\phi^-=26\}$. By Cauchy-Schwarz the left side of (4.1) is at most $(\chi\int_{A\cap\{\tau<\phi^-<26\}}\rho|\nabla\phi^-|^2/\phi^-)^{1/2}(\chi\int_{A\cap\{\phi^->\tau\}}\phi^-/\rho)^{1/2}$, and the last integral is at most $\Gamma/\tau$. $\square$

**Hyperbolic distance.** Let $\ell(\rho,z)$ be the distance from $(1,0)$ in the metric $|dx|/\rho$ on $\Pi$. Then $|\nabla\ell|=1/\rho$ a.e. and $\ell(\rho,0)=|\log\rho|$. The circle $\{\ell=t\}$ is a Euclidean circle of radius $\sinh t$, and with $d\rho dz=\rho^2dA_{hyp}$ we get for functions of $\ell$
$$\int_\Pi\frac{k(\ell)}\rho\,d\rho dz=\int_0^\infty k(t)\,2\pi\sinh t\,dt, \tag{4.2}$$
because $\int_{\ell=t}\rho\,ds_{hyp}$ is the Euclidean length $2\pi\sinh t$.

**Lemma 9 (decay).** There is a number $C_1$, independent of $A$ and $\chi$, with
$$\int a\,e^{\frac32\ell}\Big(\rho|\nabla\Phi|^2+\frac{\Phi^2}\rho\Big)\le C_1 .$$

*Proof.* Let $\kappa=\frac34$, $\omega=\min(\ell,m)$, $Y=e^{\kappa\omega}\Phi$. The function $X=e^{2\kappa\omega}\Phi$ lies in $\mathcal H$ because $\omega$ is bounded and $|\nabla\omega|\le1/\rho$. The identity $\nabla\Phi\cdot\nabla(e^{2\kappa\omega}\Phi)=|\nabla Y|^2-\kappa^2|\nabla\omega|^2Y^2$ and (3.2) give
$$\int a\Big(\rho|\nabla Y|^2+(1-\kappa^2)\frac{Y^2}\rho\Big)\le\int_0^\infty|s|e^{\kappa\omega}|Y(\rho,0)|d\rho\le\Big(\int_0^\infty s^2e^{2\kappa|\log\rho|}d\rho\Big)^{1/2}\Big(\int_0^\infty Y(\rho,0)^2d\rho\Big)^{1/2}.$$
The first factor is finite, as $s=O(\rho^2)$ at 0 and $s=O(\rho^{-3})$ at infinity. For the second, $\int Y(\rho,0)^2d\rho\le\int_{z<0}2|YY_z|\le\|Y\|^2$. So $\|Y\|_a\le C$ with $C$ independent of $m,A,\chi$. Finally $e^{\kappa\omega}\nabla\Phi=\nabla Y-\kappa Y\nabla\omega$. Let $m\to\infty$. $\square$

For $A=\emptyset$ we have $\Phi=\zeta$. So the same bound holds for $\zeta$, and for $v=\Phi-\zeta$ with $a$ replaced by 1 and a larger constant.

**Cutoffs.** For $L\ge1$ let $U_L=1$ for $\ell\le L$, $U_L=L+1-\ell$ for $L\le\ell\le L+1$, $U_L=0$ for $\ell\ge L+1$. It has compact support in $\Pi$ and $\rho|\nabla U_L|\le1$. By (4.2)
$$\int\rho|\nabla U_L|^2+\frac{U_L^2}\rho\le c_L:=4\pi\cosh(L+1),\qquad \int_{\{\ell>L\}}\frac{e^{-\frac32\ell}}\rho\le2\pi e^{-L/2}. \tag{4.3}$$
By $e_L$ we denote numbers, possibly different at each place, that depend only on $L$ and tend to 0 as $L\to\infty$. By Lemma 9, (4.3) and Cauchy-Schwarz
$$\int\rho|\nabla\Phi^\pm||\nabla U_L|\le e_L,\qquad\int\rho|\nabla v||\nabla U_L|\le e_L. \tag{4.4}$$

**Lemma 10 (positive part).** $-\langle\phi^+,U_L\rangle_A\le e_L$.

*Proof.* Let $\theta=\min(\Phi^+/\tau,1)$ with $\tau>0$, and $X=(1-U_L)\theta$. Then $X\in\mathcal H$, since $\theta\le\Phi^+/\tau$ and $|\nabla X|\le|\nabla\theta|+\theta/\rho$. In (3.2)
$$\int a\rho\,\theta\,\nabla\Phi^+\cdot\nabla(1-U_L)+\int a\rho(1-U_L)\nabla\Phi^+\cdot\nabla\theta+\int\frac{a\Phi^+X}\rho=\int sX(\rho,0)d\rho\le\int_{|\log\rho|>L}|s|d\rho=e_L .$$
The second and third terms are nonnegative. Let $\tau\to0$. Then $\theta\to1$ on $\{\Phi^+>0\}$, and by dominated convergence $-\int a\rho\nabla\Phi^+\cdot\nabla U_L\le e_L$. Subtract the part with coefficient 1 using (4.4). This gives $-\chi\int_A\rho\nabla\phi^+\cdot\nabla U_L\le e_L$. The remaining part $-\chi\int_A\phi^+U_L/\rho$ of $-\langle\phi^+,U_L\rangle_A$ is $\le0$. $\square$

## 5. Proof of part (b)

Assume (b) is false. Then there are $\chi_n\to\infty$ with $\chi_n\log\chi_n\,[R(\chi_n+1)-R_{ax}(\chi_n)]\to0$. Choose axial designs $A_n$ with $F_{\chi_n}(A_n)\ge R_{ax}(\chi_n)-\chi_n^{-2}$. All objects of Sections 3 and 4 now carry the index $n$, which we often omit. By Lemma 7
$$\Gamma_n\le\frac{\varepsilon_n}{\chi_n\log\chi_n},\qquad\varepsilon_n\to0, \tag{5.1}$$
and by enlarging $\varepsilon_n$ we may assume $\varepsilon_n\ge1/\log\chi_n$. In the following $o(1)$ is meant for $n\to\infty$ with $L$ (and $L'$) fixed.

**Step 1.** *For every fixed $L$: $\int v_nU_L/\rho\le e_L+o(1)$.*
By (3.1) with $X=U_L$ and (4.4),
$$\int\frac{vU_L}\rho\le\langle v,U_L\rangle+e_L=-\langle\phi,U_L\rangle_A+e_L=\langle\phi^-,U_L\rangle_A-\langle\phi^+,U_L\rangle_A+e_L .$$
The $\phi^+$ term is $\le e_L$ by Lemma 10. It remains to show $\langle\phi^-,U_L\rangle_A\le o(1)$. First,
$\chi\int_A\phi^-U_L/\rho\le\Gamma^{1/2}(\chi c_L)^{1/2}\le(c_L\varepsilon_n/\log\chi_n)^{1/2}\to0$.
Second, let $\tau_n=\sqrt{\varepsilon_n}/\chi_n$. Since $\rho|\nabla U_L|\le1$, (4.1) and (5.1) give
$$\chi\int_{A\cap\{\phi^->\tau_n\}}\rho|\nabla\phi^-||\nabla U_L|\le\Big(S\log\frac{26\chi_n}{\sqrt{\varepsilon_n}}\cdot\frac{\varepsilon_n}{\chi_n\log\chi_n}\cdot\frac{\chi_n}{\sqrt{\varepsilon_n}}\Big)^{1/2}=\Big(S\sqrt{\varepsilon_n}\,\frac{\log(26\chi_n/\sqrt{\varepsilon_n})}{\log\chi_n}\Big)^{1/2}\to0,$$
because $\varepsilon_n^{-1/2}\le(\log\chi_n)^{1/2}$ makes the last quotient bounded. Third, by Lemma 8 and Cauchy-Schwarz
$$\chi\int_{A\cap\{\phi^-<\tau_n\}}\rho|\nabla\phi^-||\nabla U_L|\le(\tau_nS)^{1/2}(\chi_nc_L)^{1/2}=(S\,c_L)^{1/2}\varepsilon_n^{1/4}\to0 .$$
On $\{\phi^-=\tau_n\}$ the gradient vanishes a.e. This proves Step 1.

**Step 2.** *The negative part $v_n^-=\max(-v_n,0)$ tends to 0 in $L^2_{loc}(\Pi)$.*
Fix $L'$ and let $\eta=U_{L'}$. Test (3.1) with $X=\eta^2v^-$. Since $\nabla v^-\cdot\nabla(\eta^2v^-)=|\nabla(\eta v^-)|^2-(v^-)^2|\nabla\eta|^2$,
$$\|\eta v^-\|^2=\int\rho(v^-)^2|\nabla\eta|^2+\chi\int_A\Big(\rho\nabla\phi\cdot\nabla(\eta^2v^-)+\frac{\phi\,\eta^2v^-}\rho\Big).$$
The first term is $\le\int_{\ell>L'}v^2/\rho\le e_{L'}$ by Lemma 9. The integrand over $A$ vanishes unless $v<0$. There $\phi=f_0'+v<f_0'<0$, so $\phi^-\ge|f_0'|$, $v^-\le\phi^-$ and $\nabla v^-=\nabla f_0'-\nabla\phi$. The term with $\phi\eta^2v^-$ is $\le0$, and
$$\rho\nabla\phi\cdot\nabla(\eta^2v^-)\le\rho\eta^2|\nabla\phi||\nabla f_0'|+2\rho\eta|\nabla\eta|\,\phi^-|\nabla\phi| .$$
The second term integrates over $\chi\int_A$ to at most $\chi\int_{A\cap\{\ell>L'\}}(\rho|\nabla\phi|^2+\phi^2/\rho)\le e_{L'}$ by Lemma 9. On the compact set $\operatorname{supp}\eta\cap\{z\le0\}$ we have $\rho^2|\nabla f_0'|^2\le C_{L'}(f_0')^2\le C_{L'}(\phi^-)^2$ where $v<0$. So the first term contributes at most $(\chi\int_A\rho|\nabla\phi|^2)^{1/2}(C_{L'}\Gamma)^{1/2}\le(\frac32C_{L'}\Gamma_n)^{1/2}\to0$. Hence $\limsup_n\|U_{L'}v_n^-\|^2\le e_{L'}$. For a compact set $K\subset\Pi$ and all large $L'$, $\int_K(v_n^-)^2\le C_K\|U_{L'}v_n^-\|^2$. Let $n\to\infty$ and then $L'\to\infty$.

**Step 3.** *$v_n\rightharpoonup0$ in $\mathcal H$, and $H_n\to0$.*
By Lemma 5, $\|v_n\|^2\le\frac32$. Let $v_\infty$ be a weak limit of a subsequence. The convergence is strong in $L^2_{loc}(\Pi)$, so $v_\infty\ge0$ by Step 2. By Step 1, $\int_{\ell<L}v_\infty/\rho\le\int v_\infty U_L/\rho=\lim\int v_nU_L/\rho\le e_L$. Let $L\to\infty$: $\int_\Pi v_\infty/\rho=0$, so $v_\infty=0$. Every subsequence has such a further subsequence, so $v_n\rightharpoonup0$. By Lemma 5, $H_n=-\langle v_n,\zeta\rangle\to0$, because $\zeta$ is a fixed element of $\mathcal H$.

**Step 4 (horizontal dipoles).** The contribution of $u_1$ to $F$ is $2\int\nabla u_1'\cdot T\nabla u_1\le2(\int\nabla u_1'\cdot T\nabla u_1')^{1/2}(\int\nabla u_1\cdot T\nabla u_1)^{1/2}=2(\pi H_n)^{1/2}(\int\nabla u_1\cdot T\nabla u_1)^{1/2}$ by Lemma 1 (i). The last factor is bounded by Lemma 1 (ii). So this contribution tends to 0, and so does that of $u_2$.

**Step 5 (vertical dipole).** We show $W_n:=\int\nabla u_3\cdot T\nabla u_3\to0$. By Lemma 1 (i) and rotation symmetry
$$W_n\le2\pi\Big\{\chi_n\int_{A_n}\rho|\nabla w|^2+\int\rho|\nabla(w-g_0)|^2\Big\}$$
for every $w$ with $w-g_0$ of finite energy. Fix $0<\delta<\frac12$. Let $\lambda=\lambda_1(\rho)\lambda_2$, where $\lambda_1=0$ for $\rho\le\delta^2$, $\lambda_1=1$ for $\rho\ge\delta$, $\lambda_1=\log(\rho/\delta^2)/\log(1/\delta)$ in between, and $\lambda_2=\min(1,\max(0,2-\delta\sqrt{\rho^2+z^2}))$. Let $\beta(z)$ be smooth, $\beta=1$ for $z\le\frac14$, $\beta=0$ for $z\ge\frac12$, $0\le\beta\le1$. For $z<\frac12$ let $\eta_n=\min(1,\max(0,\phi_n/f_0'))$, so $1-\eta_n=\min(1,\max(0,v_n/|f_0'|))$. Take
$$w=g_0\,(1-\beta(1-\lambda\eta_n)).$$
*Vacuum term.* $w-g_0=-g_0\beta(1-\lambda)-g_0\beta\lambda(1-\eta_n)$. The first function does not depend on $n$. On the support of $\beta$, $|g_0|\le Cr^{-2}$, $|\nabla g_0|\le Cr^{-3}$, and $r\ge\frac12$. Its energy is at most
$$C\int_{\{\rho<\delta\}\cup\{\sqrt{\rho^2+z^2}>1/\delta\},\,z<1/2}\rho\,(r^{-6}+r^{-4}1_{1/4<z<1/2})+C\int\rho\,r^{-4}(|\nabla\lambda_1|^2+|\nabla\lambda_2|^2)\ \le\ \frac C{\log(1/\delta)}+C\delta ,$$
where $\int\rho|\lambda_1'|^2d\rho=1/\log(1/\delta)$ and $|\nabla\lambda_2|\le\delta$ on a set where $\sqrt{\rho^2+z^2}\in[1/\delta,2/\delta]$. The second function lives on the compact set $\rho\ge\delta^2$, $\sqrt{\rho^2+z^2}\le2/\delta$, $z\le\frac12$, where $|f_0'|$ is bounded below by a positive constant. So its energy is at most $C_\delta\|v_n\|^2\le C_\delta H_n\to0$.
*Term on $A_n$.* There $\beta=1$, $w=g_0\lambda\eta_n$. On the same compact set $\eta_n^2\le\phi_n^2/(f_0')^2\le C_\delta\phi_n^2$, and $|\nabla\eta_n|\le C_\delta(|\nabla\phi_n|+|\phi_n|)$ a.e. So $\chi_n\int_{A_n}\rho|\nabla w|^2\le C_\delta\langle\phi_n,\phi_n\rangle_{A_n}\le C_\delta H_n\to0$.
So $\limsup W_n\le C/\log(1/\delta)+C\delta$ for every small $\delta$, that is $W_n\to0$. As in Step 4 the contribution of $u_3$ to $F$ is at most $2W_n^{1/2}(\int\nabla u_3'\cdot T\nabla u_3')^{1/2}\le CW_n^{1/2}\to0$.

**Conclusion.** $\limsup F_{\chi_n}(A_n)\le0$, so $\limsup R_{ax}(\chi_n)\le0$. By part (a), $R(\chi_n+1)-R_{ax}(\chi_n)\ge R(1)-o(1)$ is bounded below by a positive number. This contradicts the choice of $\chi_n$. $\square$

## 6. Remarks

1. No container, volume, connectedness or feature size enters. The designs $A_n$ may be unbounded in the limit and may touch the axis and the plane $z=0$. The estimates of Section 4 are uniform for this reason.
2. The proof gives no explicit contrast at which the gap is strict, and no lower bound for the first such contrast.
3. It is not proved that the gap is strict for every large $\chi$, nor what happens at moderate contrast. For small $\chi$ public issue #12539 of the Physics Commons shows $0\le R-R_{ax}=O(\chi^8)$ with both suprema equal to $\pi\chi^7/69672960+O(\chi^8)$. This is compatible with the Theorem.
4. Since $\sum1/(n\log^2n)$ converges, (c) also gives $R(n)-R_{ax}(n)>1/(n\log^2n)$ for infinitely many integers $n$.
E
grep -n ";" out/proof.md | head; head -c 3500 out/sources.md; date -u

description:
Write the full proof and check for semicolons
````

### TOOL RESULT  2026-12-31T11:59:24

````
# Sources opened

- https://arxiv.org/abs/1911.10295 (Venkataram, Molesky, Chao, Rodriguez). Abstract and the passage on the isotropic case. Upper bounds on repulsion stay positive for isotropic dipoles. No axial comparison.
- https://arxiv.org/abs/2412.01483 (Kilianski, Cisowski, Bennett). Abstract. Inverse design finds a ring-like repulsive geometry.
- https://arxiv.org/abs/1410.8049 (Bimonte, Emig). Abstract. Background only.
- https://arxiv.org/abs/1111.4224 (Milton et al.). Abstract. Background only.
- https://github.com/DelicateNorman/axial-casimir-repulsion/tree/cf80f0f5e2ec0b5836f50540a743f416c5172b4d (proposer's analysis). Headings and section 25. Small-contrast asymptotics for both classes and a list of what would settle the question.

## Prior-work search, 2026-12-31
- https://github.com/OpenRSI-Foundation/physics-commons/issues/11291 : the question, leading small-contrast coefficient for both suprema.
- https://github.com/DelicateNorman/axial-casimir-repulsion/blob/cf80f0f5e2ec0b5836f50540a743f416c5172b4d/proof.md : section 25, what would settle the question.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/12539 and https://github.com/yuema137/physics-commons-tasks/blob/b7dbf4110b4e03f5953efc00a5fb716b1eee977a/results/pc-091261-axial-remainder/axial.md : difference of the suprema is O(chi^8) as chi goes to 0. No statement at fixed contrast.
- https://arxiv.org/abs/1911.10295 : concluding discussion. Bounds do not exclude repulsion. Optimal structures are expected to differ from high-symmetry geometries.
- https://arxiv.org/abs/2412.01483 : numerical inverse design for a probe polarised along x, ring-like result.
- https://theses-dissertations.princeton.edu/handle/88435/dsp01b8515r315 : P. Venkataram, thesis, Princeton 2020, PDF pages 140 to 152 searched by keyword. Same bounds as arXiv:1911.10295.
- https://arxiv.org/abs/2602.20203 : abstract only. Atom off the axis of a ring.
- https://arxiv.org/abs/1701.07939 and https://arxiv.org/abs/2607.07218 : abstracts only. Symmetry breaking in other two-phase design problems in a ball.
Thu Dec 31 11:59:24 UTC 2026
````

### TOOL CALL Bash  2026-12-31T12:00:45

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the theorem on axial and unrestricted static Casimir-Polder repulsion.

The theorem itself (claim 1) is a written proof in proof.md. This program checks its ingredients:
exact rational and symbolic identities, and every inequality of Sections 3 and 4 on random axial
masks in an independent finite-volume model. Run: python3 -I verify.py  (numpy, scipy, sympy, mpmath).
"""
import sys
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl
import sympy as sy
import mpmath as mp

RES = {}


def say(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- claim 2: layers (exact) + 2D test
def layer(diag, j, p):
    """One layering step with vacuum, normal e_j, volume fraction p. Input and output: diagonal of B."""
    out = [p * b for b in diag]
    out[j] = 1 / (p / (1 + diag[j]) + (1 - p)) - 1
    return out


def polar_energy(sig_r, sig_p, re, nph):
    """Energy of the potential equal to x on the outer circle. sig arrays: (nr, nphi)."""
    nr = len(re) - 1
    r = .5 * (re[1:] + re[:-1])
    dr = np.diff(re)
    dp = 2 * np.pi / nph
    ph = (np.arange(nph) + .5) * dp
    idx = np.arange(nr * nph).reshape(nr, nph)
    cr = re[1:-1, None] * dp / (dr[:-1, None] / (2 * sig_r[:-1]) + dr[1:, None] / (2 * sig_r[1:]))
    nxt = np.roll(np.arange(nph), -1)
    cp = (dr / (r * dp))[:, None] * 2 / (1 / sig_p + 1 / sig_p[:, nxt])
    I = np.r_[idx[:-1].ravel(), idx.ravel()]
    J = np.r_[idx[1:].ravel(), idx[:, nxt].ravel()]
    c = np.r_[cr.ravel(), cp.ravel()]
    n = nr * nph
    K = sp.coo_matrix((np.r_[c, c, -c, -c], (np.r_[I, J, I, J], np.r_[I, J, J, I])), shape=(n, n)).tocsc()
    cb = re[-1] * dp / (dr[-1] / 2) * sig_r[-1]
    ub = re[-1] * np.cos(ph)
    d = np.zeros(n)
    d[idx[-1]] = cb
    rhs = np.zeros(n)
    rhs[idx[-1]] = cb * ub
    u = sl.spsolve(K + sp.diags(d), rhs)
    return float(u @ (K @ u) + np.sum(cb * (u[idx[-1]] - ub) ** 2))


def claim2():
    ok = True
    for chi in [Fr(1, 7), Fr(1), Fr(5, 2), Fr(40), Fr(10**6)]:
        for up in [Fr(1), Fr(1, 9), Fr(30)]:
            c2 = chi + up
            m = (c2 - chi) / (c2 * (chi + 3))
            p1 = 1 - m
            p2 = (1 - 2 * m) / p1
            p3 = (1 - 3 * m) / (p1 * p2)
            ok &= all(0 < p < 1 for p in (p1, p2, p3))
            B = [c2] * 3
            for j, p in enumerate((p1, p2, p3)):
                B = layer(B, j, p)
            ok &= B == [chi] * 3
        B = layer([chi + 1] * 3, 2, chi / (chi + 1))
        ok &= B == [chi, chi, chi / 2]
    # negative control: a wrong volume fraction must not give (chi, chi, chi/2)
    ok &= layer([Fr(4)] * 3, 2, Fr(1, 2)) != [3, 3, Fr(3, 2)]
    # independent test of the layer limit in two dimensions: ring 1<rho<2 cut into N sectors
    re = np.linspace(0, 4, 81)
    rc = .5 * (re[1:] + re[:-1])
    ring = (rc > 1) & (rc < 2)
    errs = []
    for N in (8, 16, 32, 64):
        nph = 8 * N
        on = (np.arange(nph) % 8) < 6            # p = 3/4 = chi/(chi+1), chi = 3
        s = np.ones((len(rc), nph))
        s[np.ix_(ring, on)] = 5.0                # contrast chi + 1 = 4
        t_r = np.ones((len(rc), nph))
        t_p = np.ones((len(rc), nph))
        t_r[ring] = 4.0
        t_p[ring] = 2.5
        errs.append(abs(polar_energy(s, s, re, nph) / polar_energy(t_r, t_p, re, nph) - 1))
    say("  layer test, relative energy errors for N=8,16,32,64:", " ".join("%.2e" % e for e in errs))
    ok &= all(errs[i + 1] < errs[i] for i in range(3)) and errs[-1] < 5e-3
    return bool(ok)


# ---------------------------------------------------------------- claim 3: R(1) > 0, exact
def claim3():
    ok = True
    a, x1, x3 = sy.symbols("a x1 x3", real=True)
    x2 = sy.Integer(0)
    X = sy.Matrix([x1, x2, x3 - a])
    y = sy.symbols("y1:4", real=True)
    r = sy.sqrt(sum(t**2 for t in y))
    e = sy.Matrix([1, 0, 1]) / sy.sqrt(2)
    G = sy.Matrix(3, 3, lambda i, j: sy.diff(y[i] / r**3, y[j]))
    dens = sum(G[i, j]**2 for i in range(3) for j in range(3)) - sy.Rational(1, 2) * sum(
        (G[i, :] * e)[0]**2 for i in range(3))
    dens = dens.subs(dict(zip(y, X)))
    d = sy.diff(dens, a)
    val = sy.nsimplify(sy.simplify(d.subs({x1: 40, x3: 0, a: 1})))
    r2 = Fr(1601)
    hand = Fr(-33) + Fr(3, 2) * 39 + Fr(6 * 39**2, 1601)
    ok &= sy.simplify(val - sy.Rational(hand.numerator, hand.denominator) / 1601**4) == 0
    ok &= hand > 31
    say("  derivative at (40,0,0) times r^8 =", hand, "= %.4f" % float(hand))
    # negative control: at (2,0,0) the same layers are attracted
    neg = d.subs({x1: 2, x3: 0, a: 1})
    ok &= bool(sy.N(neg) < 0)
    return bool(ok)


# ---------------------------------------------------------------- claim 4: constants
def claim4():
    ok = True
    p, z, t = sy.symbols("p z t", positive=True)
    zz = sy.symbols("zz", real=True)
    h = sy.symbols("h", real=True)
    f0 = p / (p**2 + (zz - h)**2)**sy.Rational(3, 2)
    f0p = sy.diff(f0, h).subs(h, 1)
    ok &= sy.simplify(f0p - 3 * p * (zz - 1) / (p**2 + (zz - 1)**2)**sy.Rational(5, 2)) == 0
    L = -sy.diff(p * sy.diff(f0p, p), p) - sy.diff(p * sy.diff(f0p, zz), zz) + f0p / p
    ok &= sy.simplify(L) == 0
    s = 2 * p * sy.diff(f0p, zz).subs(zz, 0)
    ok &= sy.simplify(s - 6 * p**2 * (p**2 - 4) / (1 + p**2)**sy.Rational(7, 2)) == 0
    A = -2 * p**3 * (4 + p**2) / (1 + p**2)**sy.Rational(5, 2)
    ok &= sy.simplify(sy.diff(A, p) - s) == 0
    ok &= sy.limit(A, p, sy.oo) == -2 and A.subs(p, 0) == 0
    S = -2 * A.subs(p, 2) - 2
    ok &= sy.simplify(S - (sy.Integer(256) / 5**sy.Rational(5, 2) - 2)) == 0 and bool(S < sy.Rational(26, 10))
    z2 = sy.integrate(9 * t * (4 - t) / (1 + t)**6, (t, 0, sy.oo))
    ok &= z2 == sy.Rational(3, 2)
    mp.mp.dps = 30
    q = mp.quad(lambda x: 6 * x**2 * (x**2 - 4) / (1 + x**2)**3.5 * (-3 * x) / (1 + x**2)**2.5, [0, 1, 2, 5, mp.inf])
    ok &= abs(q - mp.mpf(3) / 2) < mp.mpf(10)**-12
    say("  S =", sy.N(S, 8), " |zeta|^2 =", z2)
    # sphere of radius 1/2: |phi| <= (48+3) rho, f >= (208/27) rho, 51 <= 7*208/27, 51/2 <= 26
    ok &= Fr(3) * 2**4 == 48 and Fr(6) * Fr(3, 2) == 9      # (6/pi)*(3 pi/2) = 9 = 3^2
    ok &= Fr(8) - Fr(8, 27) == Fr(208, 27) and 51 <= 7 * Fr(208, 27) and Fr(51, 2) <= 26
    # hyperbolic circle about (1,0): Euclidean circle, centre cosh(l), radius sinh(l)
    rng = np.random.default_rng(5)
    for _ in range(200):
        l, th = rng.uniform(0, 6), rng.uniform(0, 2 * np.pi)
        x, y = np.cosh(l) + np.sinh(l) * np.cos(th), np.sinh(l) * np.sin(th)
        ok &= abs(np.arccosh(1 + ((x - 1)**2 + y**2) / (2 * x)) - l) < 1e-5
    return bool(ok)


# ---------------------------------------------------------------- claim 5: finite-volume model
class Model:
    def __init__(self, nr=120, nz=130):
        self.nr, self.nz = nr, nz
        re = np.exp(np.linspace(np.log(4e-3), np.log(250), nr + 1))
        t = np.linspace(-1, 1, nz + 1)
        ze = 0.02 * np.sinh(np.arcsinh(250 / 0.02) * t)
        ze[nz // 2] = 0
        self.r = np.sqrt(re[1:] * re[:-1])
        self.z = .5 * (ze[1:] + ze[:-1])
        self.R, self.Z = np.meshgrid(self.r, self.z, indexing="ij")
        self.DR, self.DZ = np.meshgrid(np.diff(re), np.diff(ze), indexing="ij")
        self.re, self.dz = re, np.diff(ze)
        self.idx = np.arange(nr * nz).reshape(nr, nz)
        i = self.idx
        self.I = np.r_[i[:-1].ravel(), i[:, :-1].ravel()]
        self.J = np.r_[i[1:].ravel(), i[:, 1:].ravel()]
        one = np.ones((nr, nz))
        self.low = (self.Z < 0).ravel()
        self.az = (self.DR * self.DZ / self.R).ravel()
        self.K1, self.c1 = self.form(one, one, False)
        # discrete horizontal dipole near (0,1) and its height derivative
        jz = int(np.argmin(abs(self.z - 1)))
        b, bp = np.zeros(nr * nz), np.zeros(nr * nz)
        b[i[0, jz]] = 1
        bp[i[0, jz + 1]] += 1
        bp[i[0, jz - 1]] -= 1
        lu = sl.splu(self.K1)
        q0, q1 = lu.solve(b), lu.solve(bp) / (self.z[jz + 1] - self.z[jz - 1])
        ex = (self.R / np.sqrt(self.R**2 + (self.Z - 1)**2)**3).ravel()
        w = np.where((self.R.ravel() > .2) & (self.R.ravel() < 5) & self.low)[0]
        c = np.sum(ex[w] * q0[w]) / np.sum(q0[w]**2)
        self.f0, self.f0p = c * q0, c * q1
        zz = self.f0p.reshape(nr, nz).copy()
        zz[:, nz // 2:] = zz[:, :nz // 2][:, ::-1]
        self.zeta = zz.ravel()
        self.s = self.K1 @ self.zeta
        self.S = np.abs(self.s).sum()
        self.ell = np.arccosh(1 + ((self.R - 1)**2 + self.Z**2) / (2 * self.R)).ravel()

    def form(self, al, ga, design):
        r, z = self.r, self.z
        cr = self.re[1:-1, None] * self.dz[None, :] / (r[1:] - r[:-1])[:, None] * .5 * (al[1:] + al[:-1])
        cz = (self.R * self.DR)[:, 1:] / (z[1:] - z[:-1])[None, :] * .5 * (al[:, 1:] + al[:, :-1])
        if design:
            cz[:, self.nz // 2 - 1] = 0          # design forces live below the plane only
        c = np.r_[cr.ravel(), cz.ravel()]
        n = self.nr * self.nz
        K = sp.coo_matrix((np.r_[c, c, -c, -c], (np.r_[self.I, self.J, self.I, self.J],
                                                 np.r_[self.I, self.J, self.J, self.I])), shape=(n, n)).tocsc()
        return (K + sp.diags((ga * self.DR * self.DZ / self.R).ravel())).tocsc(), c


def claim5():
    rng = np.random.default_rng(20261231)
    M = Model()
    say("  model: S = %.3f (exact 2.579...), |zeta|^2 = %.3f (exact 3/2)" % (M.S, M.zeta @ M.s))
    ok = abs(M.S - 2.5795) < .15 and abs(M.zeta @ M.s - 1.5) < .15
    worst = dict(gain=0., wf=1., C0=0., H=0., trunc=0., log=0., flux=0., dec=0., plus=-1.)
    ctrl_sign = ctrl_c0 = 0
    nd = 30
    for k in range(nd):
        A = np.zeros((M.nr, M.nz), bool)
        for _ in range(rng.integers(1, 12)):
            i0, j0 = rng.integers(0, M.nr), rng.integers(0, M.nz // 2)
            w, h = rng.integers(1, 60), rng.integers(1, 25)
            if rng.random() < .5:
                w = rng.integers(1, 4)
            else:
                h = rng.integers(1, 4)
            A[i0:i0 + w, j0:min(j0 + h, M.nz // 2)] = 1
        chi = 10.0**(k % 7)
        B, cB = M.form(chi * A, chi * A, True)
        K = M.K1 + B
        lu = sl.splu(K)
        v, f = lu.solve(-(B @ M.f0p)), lu.solve(-(B @ M.f0)) + M.f0
        phi, Phi = v + M.f0p, v + M.zeta
        a = A.ravel()
        neg = (phi < 0).reshape(A.shape)
        pm, pp = np.maximum(-phi, 0), np.maximum(phi, 0)
        F = 2 * np.pi * M.f0p @ (B @ f) * 2       # two horizontal orientations
        # forward solve of the cut design and the exact gain formula
        B2, _ = M.form(chi * A, chi * A * (1 - .5 * neg), True)
        w = sl.spsolve(M.K1 + B2, -(B2 @ M.f0)) + M.f0
        F2 = 2 * np.pi * M.f0p @ (B2 @ w) * 2
        gain = 2 * np.pi * chi * np.sum(a * w * pm * M.az)
        Gam = chi * np.sum(a * pm**2 * M.az)
        scale = abs(F) + abs(F2) + 1e-9
        worst["gain"] = max(worst["gain"], abs(F2 - F - gain) / scale)
        worst["wf"] = min(worst["wf"], float((w - f)[M.low].min()), float(f[M.low].min()))
        rat = float((np.abs(phi) / f)[M.low].max())
        worst["C0"] = max(worst["C0"], rat)
        ctrl_c0 += rat > 1
        ok &= gain >= 2 * np.pi / 7 * Gam * (1 - 1e-9)
        # negative control: cutting where phi > 0 lowers the force
        if (A & ~neg).any():
            B3, _ = M.form(chi * A, chi * A * (1 - .5 * ~neg), True)
            w3 = sl.spsolve(M.K1 + B3, -(B3 @ M.f0)) + M.f0
            ctrl_sign += 2 * np.pi * M.f0p @ (B3 @ w3) * 2 < F
        H = v @ (M.K1 @ v) + phi @ (B @ phi)
        worst["H"] = max(worst["H"], abs(H + v @ M.s))
        ok &= H <= M.zeta @ M.s * (1 + 1e-9)
        P = np.maximum(-Phi, 0)
        top = 26.0
        for tau in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
            T = np.minimum(P, tau)
            worst["trunc"] = max(worst["trunc"], T @ (K @ T) / (tau * M.S))
            X = np.log(np.clip(P, tau, top) / tau)
            worst["log"] = max(worst["log"], P @ (K @ X) / (M.S * np.log(top / tau)))
            # estimate (4.1), edges with both ends in A and both values above tau
            dP = np.abs(P[M.I] - P[M.J])
            rho_e = .5 * (M.R.ravel()[M.I] + M.R.ravel()[M.J])
            inn = a[M.I] & a[M.J] & (np.minimum(P[M.I], P[M.J]) > tau) & (cB > 0)
            dist = np.hypot(M.R.ravel()[M.I] - M.R.ravel()[M.J], M.Z.ravel()[M.I] - M.Z.ravel()[M.J])
            left = np.sum((cB * dP * dist / rho_e)[inn])
            right = np.sqrt(M.S * np.log(top / tau) * Gam / tau)
            if left > 0:
                worst["flux"] = max(worst["flux"], left / right / np.sqrt(2))
        g = np.exp(.75 * M.ell) * Phi
        worst["dec"] = max(worst["dec"], float(g @ (K @ g)))
        for L in (2., 3., 4.):
            U = np.clip(L + 1 - M.ell, 0, 1)
            tail = np.abs(M.s)[M.ell > L].sum()
            PP = np.maximum(Phi, 0)
            # Lemma 10 before subtracting the vacuum part
            c_all = M.c1 + cB
            val = -np.sum(c_all * (PP[M.I] - PP[M.J]) * (U[M.I] - U[M.J]))
            worst["plus"] = max(worst["plus"], val - tail)
    say("  %d random axial masks, contrasts 1 to 1e6" % nd)
    say("  gain formula, relative error %.1e. min of w-f and f: %.1e. max |phi|/f: %.2f (proved 7)"
        % (worst["gain"], worst["wf"], worst["C0"]))
    say("  |H + <v,zeta>| %.1e. truncation ratio %.3f, log ratio %.3f, (4.1) ratio %.3f (all must be <= 1)"
        % (worst["H"], worst["trunc"], worst["log"], worst["flux"]))
    say("  weighted energy, maximum %.2f. Lemma 10 excess %.1e (must be <= 0 up to rounding)"
        % (worst["dec"], worst["plus"]))
    ok &= worst["gain"] < 1e-7 and worst["wf"] > -1e-9 and worst["C0"] <= 7 and worst["H"] < 1e-6
    ok &= worst["trunc"] <= 1 + 1e-9 and worst["log"] <= 1 + 1e-9 and worst["flux"] <= 1
    ok &= worst["dec"] < 20 and worst["plus"] < 1e-6
    say("  negative controls: cut on phi>0 lowers the force in %d cases, constant 1 instead of 7 fails in %d of %d"
        % (ctrl_sign, ctrl_c0, nd))
    ok &= ctrl_sign > 0 and ctrl_c0 > 0
    return bool(ok)


def claim1(others):
    # arithmetic of the telescoping step: partial sums of 1/(n log n) exceed log log (N+1) - log log 2
    ok = all(others)
    s = 0.0
    for n in range(2, 200001):
        s += 1 / (n * np.log(n))
    ok &= s > np.log(np.log(200001)) - np.log(np.log(2))
    return bool(ok)


if __name__ == "__main__":
    NAMES = {
        1: "No, R_ax < R at arbitrarily large contrasts [written proof in proof.md. Tested here: only its ingredients 2 to 5 and the comparison sum]",
        2: "layer formulas exact in rational arithmetic, layer limit seen in a 2D test",
        3: "sign of the first-order force of far tilted layers, exact, so R(1) > 0 by Lemma 4",
        4: "source, S < 2.6, |zeta|^2 = 3/2, comparison constant 7, hyperbolic circles",
        5: "exact gain formula and the inequalities of Lemmas 5 to 10 on random axial masks [numerical test, the proof is written]",
    }
    for n, fn in ((2, claim2), (3, claim3), (4, claim4), (5, claim5)):
        RES[n] = fn()
        say("CLAIM %d: %s  %s" % (n, "PASS" if RES[n] else "FAIL", NAMES[n]))
    RES[1] = claim1(list(RES.values()))
    say("CLAIM 1: %s  %s" % ("PASS" if RES[1] else "FAIL", NAMES[1]))
    sys.exit(0 if all(RES.values()) else 1)
E
cd out; PY=/TOOLS/python3; python3 -I -c "import scipy,sympy,mpmath" 2>&1|tail -1; time OMP_NUM_THREADS=1 $PY -I verify.py > /tmp/v91261.log 2>&1; tail -30 /tmp/v91261.log

description:
Write and run the self-contained checker

timeout:
600000
````

### TOOL RESULT  2026-12-31T12:00:45

````
real	0m0.199s
user	0m0.175s
sys	0m0.024s
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 13, in <module>
    import sympy as sy
ModuleNotFoundError: No module named 'sympy'
````

### TOOL CALL WebSearch  2026-12-31T12:00:46

````
query:
Casimir-Polder repulsion isotropic dipole optimal design axial symmetry versus non-axisymmetric dielectric structure strict gap proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T12:00:46

````
query:
optimal design two-phase conductivity symmetry breaking axisymmetric domain non-axisymmetric optimal laminate high contrast azimuthal slits relaxation homogenization electrostatic force dipole

mode:
standard
````

### TOOL RESULT  2026-12-31T12:00:52

````
Web search results for query: "Casimir-Polder repulsion isotropic dipole optimal design axial symmetry versus non-axisymmetric dielectric structure strict gap proof"

Links: [{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2011.11871"},{"title":"Casimir-Polder energy for axially symmetric systems","url":"https://arxiv.org/pdf/1709.08814"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1202.6415.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1202.6415"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1709.08814"},{"title":"Geometrical dependence in Casimir-Polder repulsion","url":"https://ar5iv.labs.arxiv.org/html/2011.11870"},{"title":"Repulsive Casimir and Casimir-Polder Forces","url":"https://ar5iv.labs.arxiv.org/html/1202.6415"},{"title":"Repulsive long-range forces between anisotropic atoms and dielectrics","url":"https://ar5iv.labs.arxiv.org/html/1112.1348"},{"title":"Fundamental limits to attractive and repulsive Casimir--Polder forces","url":"https://arxiv.org/pdf/1911.10295"},{"title":"Casimir-Polder repulsion: Polarizable atoms, cylinders, spheres, and ellipsoids","url":"https://arxiv.org/pdf/1111.4224"}]

The search didn't turn up a strict gap proof for non-axisymmetric optimal designs. It did surface related work on axisymmetric and anisotropic cases.

- **Axisymmetric systems:** Shajesh, Parashar and Brevik (arXiv:1709.08814) develop a formalism for Casimir-Polder energies in axially symmetric media. They argue that for a dipole on the symmetry axis with its polarizability along that axis, only the m=0 azimuthal mode contributes, which makes the calculation tractable.
- **Repulsion with axial symmetry:** Marchetta, Parashar and colleagues (arXiv:2011.11870) study repulsion for an anisotropically polarizable atom on the axis of an annular disc. A companion paper (arXiv:2011.11871) notes that a closed-form analytic result for this setup remains elusive.
- **Isotropic dipoles:** The bounds paper (arXiv:1911.10295) reports that in the few geometries where repulsion is predicted for strongly anisotropic dipoles, it is prohibited for isotropic dipoles, but our upper bounds do not rule out the existence of other repulsive geometries even for isotropic dipoles. This is the closest result to your question, and it is a bound-based result rather than a full optimal-design proof.
- **Earlier background:** Milton et al. (arXiv:1202.6415) survey the repulsion literature, and their discussion of a circular aperture is the classic exactly solvable case, where the dipole is repelled when it is close enough to the aperture.

Gap: I found no source proving that a non-axisymmetric dielectric structure cannot beat an axisymmetric one for an isotropic dipole. A follow-up search on the 1911.10295 bounds and any later optimal-design work by the same group would be the next step.


````

### TOOL RESULT  2026-12-31T12:00:52

````
Web search results for query: "optimal design two-phase conductivity symmetry breaking axisymmetric domain non-axisymmetric optimal laminate high contrast azimuthal slits relaxation homogenization electrostatic force dipole"

Links: [{"title":"Bounds on strong field magneto-transport in three-dimensional composites","url":"https://ar5iv.arxiv.org/html/1105.3858"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/15918?nt=1"},{"title":"temple.edu","url":"https://sites.temple.edu/yury/files/2023/06/optdes.pdf"},{"title":"Homogenization of high-contrast two-phase conductivities perturbed by a magnetic field. Comparison between dimension two and dimension three","url":"https://arxiv.org/pdf/1109.4355"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1302.7222"},{"title":"Symmetry-breaking and local stability of a two-phase eigenvalue problem in optimal insulation","url":"https://arxiv.org/pdf/2607.07218"},{"title":"rd.springer.com","url":"https://rd.springer.com/chapter/10.1007/978-1-4684-9286-6_3"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10225136"},{"title":"Shape optimization of a weighted two-phase Dirichlet eigenvalue","url":"https://arxiv.org/pdf/2001.02958"},{"title":"Locally optimal configurations for the two-phase torsion problem in the ball","url":"https://arxiv.org/pdf/1701.07939"}]

The search didn't turn up the specific paper your query describes. Nothing I found combines axisymmetric domains, azimuthal slits, and electrostatic force dipoles. The results fall into a few related areas.

- **Two-phase optimal design via homogenization:** Grabovsky's paper on two-phase conducting composites frames the problem as choosing where two conductors go in a domain, and it relies on the relaxation idea that composite microstructures can be needed in the optimum. One application is the design of materials optimal with respect to oscillations. The Allaire chapter notes that a two-phase problem seeks the optimal distribution of two components in a given domain that minimizes a criterion computed through the solution of a PDE. It also says that when one phase's conductivity goes to zero, that weak phase mimics voids or holes with insulating boundary conditions.

- **Symmetry breaking in optimal two-phase problems:** A paper on the two-phase torsion problem in a ball reports that depending on the ratio of the conductivities a symmetry breaking phenomenon occurs. That is the closest match to your symmetry-breaking question, though it concerns a ball rather than a general axisymmetric domain. A separate 2026 arXiv paper on symmetry breaking in a two-phase eigenvalue problem for optimal insulation may also be relevant.

- **High-contrast, non-symmetric conductivities:** Several results address high-contrast two-phase composites with non-symmetric conductivity, often in cylindrical or columnar geometries. One columnar study determines the effective conductivities of non-periodic high-contrast two-phase cylindrical composites placed in a constant magnetic field. These are related to your query's axisymmetric and high-contrast elements, but they involve magnetic fields rather than electrostatic force dipoles or slits.

- **Gaps:** I found nothing on azimuthal slits, electrostatic force dipoles, or the specific "optimal laminate" result for non-axisymmetric domains. A more targeted search on the slit or force-dipole terminology, or on the authors of a candidate paper, would be the next step.


````

### TOOL CALL Bash  2026-12-31T12:00:57

````
command:
cd /WORK/out; PY=/TOOLS/python3; which python3; python3 -V; head -1 /tmp/v91261.log; time env OMP_NUM_THREADS=1 $PY -I verify.py > /tmp/v91261.log 2>&1; echo exit $?; tail -30 /tmp/v91261.log

description:
Run the checker with the project environment

timeout:
600000
````

### TOOL RESULT  2026-12-31T12:00:58

````
/PYTHON/bin/python3
Python 3.12.9
Traceback (most recent call last):

real	0m0.198s
user	0m0.158s
sys	0m0.040s
exit 1
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 13, in <module>
    import sympy as sy
ModuleNotFoundError: No module named 'sympy'
````

### TOOL CALL Bash  2026-12-31T12:01:01

````
command:
cd /WORK/out; for p in /TOOLS/python3 python3 /usr/bin/python3; do echo $p; for m in numpy scipy sympy mpmath; do $p -I -c "import $m;print('$m',$m.__version__)" 2>&1|tail -1; done; done; ls -d /WORK/*env* ; grep -rl "import sympy" ../../*/out/verify.py 2>/dev/null | head -5

description:
Check which interpreters have the libraries
````

### TOOL RESULT  2026-12-31T12:01:02

````
/TOOLS/python3
numpy 2.5.5
scipy 1.18.1
ModuleNotFoundError: No module named 'sympy'
ModuleNotFoundError: No module named 'mpmath'
python3
numpy 2.3.4
scipy 1.16.3
sympy 1.14.0
mpmath 1.4.1
/usr/bin/python3
ModuleNotFoundError: No module named 'numpy'
ModuleNotFoundError: No module named 'scipy'
ModuleNotFoundError: No module named 'sympy'
ModuleNotFoundError: No module named 'mpmath'
/WORK/other-env
../../PC-14214/out/verify.py
../../PC-15239/out/verify.py
../../PC-2412/out/verify.py
../../PC-3636/out/verify.py
../../PC-3841/out/verify.py
````

## ASSISTANT  2026-12-31T12:01:04

The default `python3` has all four libraries, so I use that.

### TOOL CALL Bash  2026-12-31T12:01:05

````
command:
cd /WORK/out; time env OMP_NUM_THREADS=1 python3 -I verify.py > /tmp/v91261.log 2>&1; echo exit $?; tail -30 /tmp/v91261.log; date -u

description:
Run the checker with the default interpreter

timeout:
600000
````

### TOOL RESULT  2026-12-31T12:01:09

````
real	0m4.340s
user	0m4.113s
sys	0m0.224s
exit 1
  layer test, relative energy errors for N=8,16,32,64: 2.12e-03 8.95e-04 1.66e-04 2.74e-04
CLAIM 2: FAIL  layer formulas exact in rational arithmetic, layer limit seen in a 2D test
  derivative at (40,0,0) times r^8 = 99903/3202 = 31.2002
CLAIM 3: PASS  sign of the first-order force of far tilted layers, exact, so R(1) > 0 by Lemma 4
  S = 2.5794672  |zeta|^2 = 3/2
CLAIM 4: PASS  source, S < 2.6, |zeta|^2 = 3/2, comparison constant 7, hyperbolic circles
  model: S = 2.566 (exact 2.579...), |zeta|^2 = 1.503 (exact 3/2)
  30 random axial masks, contrasts 1 to 1e6
  gain formula, relative error 3.2e-10. min of w-f and f: 2.0e-19. max |phi|/f: 4.03 (proved 7)
  |H + <v,zeta>| 3.2e-13. truncation ratio 0.757, log ratio 0.644, (4.1) ratio 0.091 (all must be <= 1)
  weighted energy, maximum 6.73. Lemma 10 excess -1.1e-03 (must be <= 0 up to rounding)
  negative controls: cut on phi>0 lowers the force in 19 cases, constant 1 instead of 7 fails in 30 of 30
CLAIM 5: PASS  exact gain formula and the inequalities of Lemmas 5 to 10 on random axial masks [numerical test, the proof is written]
CLAIM 1: FAIL  No, R_ax < R at arbitrarily large contrasts [written proof in proof.md. Tested here: only its ingredients 2 to 5 and the comparison sum]
Thu Dec 31 12:01:09 UTC 2026
````

### TOOL CALL Bash  2026-12-31T12:01:16

````
command:
cd /WORK; cat > test/lay.py <<'E'
import importlib.util,sys,numpy as np
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
for nr,c in ((80,8),(160,8),(160,16),(320,16),(320,32)):
    re=np.linspace(0,4,nr+1);rc=.5*(re[1:]+re[:-1]);ring=(rc>1)&(rc<2);o=[]
    for N in (8,16,32,64):
        n=c*N;on=(np.arange(n)%c)<3*c//4
        s=np.ones((nr,n));s[np.ix_(ring,on)]=5.;a=np.ones((nr,n));b=a.copy();a[ring]=4;b[ring]=2.5
        o.append(v.polar_energy(s,s,re,n)/v.polar_energy(a,b,re,n)-1)
    print(nr,c,' '.join('%.3e'%x for x in o))
E
time python3 -I test/lay.py out/verify.py

description:
Study grid dependence of the layer test

timeout:
600000
````

### TOOL RESULT  2026-12-31T12:01:51

````
80 8 2.122e-03 8.953e-04 1.663e-04 -2.736e-04
160 8 2.220e-03 1.077e-03 4.534e-04 8.492e-05
160 16 3.331e-03 1.629e-03 7.041e-04 1.829e-04
320 16 3.369e-03 1.701e-03 8.262e-04 3.556e-04
320 32 3.773e-03 1.902e-03 9.190e-04 3.937e-04

real	0m34.782s
user	0m30.228s
sys	0m4.497s
````

### TOOL CALL Bash  2026-12-31T12:02:00

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/verify.py').read()
s=s.replace("re = np.linspace(0, 4, 81)","re = np.linspace(0, 4, 321)")
s=s.replace("nph = 8 * N\n        on = (np.arange(nph) % 8) < 6 ","nph = 16 * N\n        on = (np.arange(nph) % 16) < 12 ")
s=s.replace("ok &= all(errs[i + 1] < errs[i] for i in range(3)) and errs[-1] < 5e-3","ok &= all(errs[i + 1] < .6 * errs[i] for i in range(3)) and errs[-1] < 1e-3")
open('out/verify.py','w').write(s)
E
(cd out; env OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?) &
T=/TOOLS
python3 -I $T/list_issues.py PC-91261 --comments 11291 > test/iss.txt 2>&1 &
python3 -I $T/list_citing.py 1911.10295 --grep axial,axisymm,symmetr,isotropic > test/c1.txt 2>&1 &
python3 -I $T/list_citing.py 2412.01483 --grep axial,axisymm,symmetr,isotropic > test/c2.txt 2>&1 &
python3 -I $T/read_paper.py 1911.10295 --grep isotropic > test/p1.txt 2>&1 &
wait; cat out/check_output.txt | cut -c1-200; for f in iss c1 c2 p1; do echo "== $f"; cut -c1-260 test/$f.txt | tail -14; done; wc -l runs/i12539.txt; date -u

description:
Rerun checker and run the final citation and issue searches in parallel

timeout:
300000
````

### TOOL CALL WebSearch  2026-12-31T12:02:01

````
query:
doctoral thesis Casimir-Polder repulsion isotropic polarizability inverse design axisymmetric structure bounds static zero Matsubara frequency

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T12:02:02

````
query:
github.io OR Zenodo "Casimir-Polder" repulsion "axial symmetry" optimal dielectric design isotropic dipole non-axial better than axial 2026

mode:
standard
````

### TOOL RESULT  2026-12-31T12:02:13

````
exit 0
[1]   Done                    ( cd out; env OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $? )
[2]   Done                    python3 -I $T/list_issues.py PC-91261 --comments 11291 > test/iss.txt 2>&1
[3]   Done                    python3 -I $T/list_citing.py 1911.10295 --grep axial,axisymm,symmetr,isotropic > test/c1.txt 2>&1
[4]-  Done                    python3 -I $T/list_citing.py 2412.01483 --grep axial,axisymm,symmetr,isotropic > test/c2.txt 2>&1
[5]+  Done                    python3 -I $T/read_paper.py 1911.10295 --grep isotropic > test/p1.txt 2>&1
  layer test, relative energy errors for N=8,16,32,64: 3.37e-03 1.70e-03 8.26e-04 3.56e-04
CLAIM 2: PASS  layer formulas exact in rational arithmetic, layer limit seen in a 2D test
  derivative at (40,0,0) times r^8 = 99903/3202 = 31.2002
CLAIM 3: PASS  sign of the first-order force of far tilted layers, exact, so R(1) > 0 by Lemma 4
  S = 2.5794672  |zeta|^2 = 3/2
CLAIM 4: PASS  source, S < 2.6, |zeta|^2 = 3/2, comparison constant 7, hyperbolic circles
  model: S = 2.566 (exact 2.579...), |zeta|^2 = 1.503 (exact 3/2)
  30 random axial masks, contrasts 1 to 1e6
  gain formula, relative error 3.2e-10. min of w-f and f: 2.0e-19. max |phi|/f: 4.03 (proved 7)
  |H + <v,zeta>| 3.2e-13. truncation ratio 0.757, log ratio 0.644, (4.1) ratio 0.091 (all must be <= 1)
  weighted energy, maximum 6.73. Lemma 10 excess -1.1e-03 (must be <= 0 up to rounding)
  negative controls: cut on phi>0 lowers the force in 19 cases, constant 1 instead of 7 fails in 30 of 30
CLAIM 5: PASS  exact gain formula and the inequalities of Lemmas 5 to 10 on random axial masks [numerical test, the proof is written]
CLAIM 1: PASS  No, R_ax < R at arbitrarily large contrasts [written proof in proof.md. Tested here: only its ingredients 2 to 5 and the comparison sum]
== iss
#12539 by yuema137, 2026-12-29T01:48:07Z, labels type:solution,no-checker,accepted
  [PC-91261] Solution: An eighth-order bound on the advantage of breaking axial symmetry
  Result: Both suprema are $\pi\chi^7/69672960+O(\chi^8)$ as $\chi\downarrow0$. In particular $0\le R-R_{\rm ax}=O(\chi^8)$. 

1 issue(s) name PC-91261
== c1
== public issues that name 1911.10295: 0
== papers that cite 1911.10295: 26, 2 with axial/axisymm/symmetr/isotropic
  2022-09-01  Sign inversion in the lateral van der Waals force between an anisotropic particle and a plane with a hemispherical protuberance: a  2209.00547
  2020-11-24  Geometrical dependence in Casimir-Polder repulsion: Anisotropically polarizable atom and anisotropically polarizable annular diele  2011.11871
== c2
== public issues that name 2412.01483: 0
== papers that cite 2412.01483: 3, 0 with axial/axisymm/symmetr/isotropic
== p1
   98: geometries involving highly anisotropic dipolar bodies and metals with
  139: isotropic), and the choice of domain enclosing the macroscopic body,
  186: (homogeneous, local, isotropic) susceptibility $\chi$. Our goal then
  280: force (blue and red lines) on a nondispersive anisotropic dipole of
  288: but plotted against $\chi_{0}$ for the isotropic case
  302: as a function of $\chi_{0}$ for the isotropic case $\alpha_{\perp}=\alpha_{\parallel}$ (b). As expected, for any nonzero $\chi_{0}$ and
  323: geometries where repulsion is predicted for strongly anisotropic
  324: dipoles, it is prohibited for isotropic dipoles, but our upper bounds
  326: isotropic dipoles. Finally, we point out that the magnitude of the
  338: corresponding to a static anisotropic polarizability ratio
  365: $20\penalty\ \mathrm{nm}$, respectively) using the anisotropic
  381: anisotropic dipolar body by a macroscopic body of susceptibility
  395: repulsive CP forces even for relatively isotropic dipoles like Rydberg
  525: long-range forces between anisotropic atoms and dielectrics,” Phys. Rev. A 85 , 012523 (2012) .
7 runs/i12539.txt
Thu Dec 31 12:02:13 UTC 2026
````

### TOOL RESULT  2026-12-31T12:02:19

````
Web search results for query: "doctoral thesis Casimir-Polder repulsion isotropic polarizability inverse design axisymmetric structure bounds static zero Matsubara frequency"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2412.01483"},{"title":"Algorithmic Discovery of Casimir-Polder Forces: Repulsion in the Ground State","url":"https://arxiv.org/html/2412.01483v1"},{"title":"Quantum Physics","url":"https://arxiv.org/abs/2412.01483"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1910.00389v2"},{"title":"New Journal of Physics (Jan 2020)","url":"https://doaj.org/article/75e7f5df854942948332b96633353d82"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1910.00389"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1202.6415v1"},{"title":"Fundamental limits to attractive and repulsive Casimir--Polder forces","url":"https://arxiv.org/pdf/1911.10295"},{"title":"Passive-reflector bounds and robust bilateral nonequilibrium Casimir repulsion","url":"https://arxiv.org/pdf/2610.02471"},{"title":"gla.ac.uk","url":"https://eprints.gla.ac.uk/303802/1/303802.pdf"}]

I didn't find the doctoral thesis you're describing. The search turned up related work on inverse design and Casimir-Polder (CP) repulsion, but nothing that matches the specific combination of isotropic polarizability, axisymmetric geometry, and static zero-Matsubara-frequency bounds.

- **Closest match on method:** A 2024 arXiv preprint by Kilianski, Cisowski, and Bennett (Glasgow) describes an algorithm that starts from an arbitrary geometry and deforms it into one producing a repulsive CP force on a ground-state atom. The primary barrier is that calculating the CP force is computationally expensive for anything but the simplest geometries, largely because of the required integral over imaginary frequencies. The resulting geometry is reminiscent of the ring-like geometries previously used to induce repulsion.
- **Foundational inverse-design work:** Bennett and Buhmann (arXiv 1910.00389, later in New Journal of Physics) present a very general formulation of inverse design applicable to atomic interactions in external environments, with explicit formulae for Casimir-Polder forces.
- **Review:** A 2023 Physics Reports review by the same group covers Casimir–Polder forces, described in terms of the dyadic Green's tensor, including a section on ground-state CP potential.
- **Bounds and repulsion background:** Milton et al.'s review (arXiv 1202.6415) notes that repulsion occurs for wedge-shaped and cylindrical conductors, provided the geometry is sufficiently asymmetric. Separately, Rahi, Kardar, and Emig (PRL 2010) are cited for constraints on stable equilibria with fluctuation-induced forces, which is relevant to bounds.

To find the thesis, try searching a university repository (such as Glasgow's eTheses service) with the author names from the papers above, or search for "Casimir-Polder" with "thesis" and "Glasgow." The search results did not confirm whether a thesis on these exact topics exists.


````

### TOOL RESULT  2026-12-31T12:02:20

````
Web search results for query: "github.io OR Zenodo "Casimir-Polder" repulsion "axial symmetry" optimal dielectric design isotropic dipole non-axial better than axial 2026"

Links: [{"title":"Algorithmic Discovery of Casimir-Polder Forces: Repulsion in the Ground State","url":"https://arxiv.org/html/2412.01483v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1911.10295"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1202.6415v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.20203"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2506.20327v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2506.20327v1"},{"title":"Algorithmic Discovery of Casimir-Polder forces: Repulsion in the Ground State","url":"https://arxiv.org/pdf/2412.01483"},{"title":"Casimir-Polder attraction-repulsion crossover criterion","url":"https://arxiv.org/pdf/1507.02647"},{"title":"Casimir-Polder repulsion: Polarizable atoms, cylinders, spheres, and ellipsoids","url":"https://arxiv.org/pdf/1111.4224"},{"title":"Casimir repulsion between metallic objects in vacuum","url":"https://arxiv.org/pdf/1003.3487"}]

I found no sources matching the exact combination of github.io, Zenodo, non-axial optimal design, and 2026. I dropped the OR operators and ran a simpler search, so the results below are the closest matches.

- **Isotropic dipoles can be repelled.** Venkataram, Molesky, Chao, and Rodriguez report that the possibility of repulsion is observed even for isotropic dipoles, and is routinely found to be several orders of magnitude larger than any known design. This is a 2019 preprint, so it predates your 2026 window.
- **Inverse design for repulsion.** Kilianski, Cisowski, and Bennett present a geometry that leads to a repulsive Casimir-Polder force on a ground-state atom, found with an algorithm that will end up deforming the shape into one exhibiting Casimir-Polder repulsion.
- **Off-axis equilibria (2026).** The most relevant 2026 hit is Warnakulasooriya et al. (dated February 25, 2026), on a unipolarizable atom and ring. Their abstract refers to equilibrium points off the axis of symmetry, which bears on your non-axial question. I only saw fragments, so I can't confirm the details of their result.
- **Axial limits.** Milton et al. state that the Casimir-Polder force between an anisotropic atom and an anisotropic dielectric semispace does not exhibit repulsion. Their study also finds that repulsion does not occur outside a sphere, while it does occur for a trajectory that does not intersect a conducting cylinder.

Gaps: I found nothing on github.io or Zenodo, and nothing that directly compares non-axial and axial optimal designs for isotropic dipoles in 2026. A follow-up search for the Warnakulasooriya paper's full text or for 2026 inverse-design preprints would be the next step.


````

### TOOL CALL Bash  2026-12-31T12:02:36

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/read_paper.py 1911.10295 --lines 316-330; python3 -I $T/read_paper.py 2610.02471 2>&1 | cut -c1-1600 | head -20; cat runs/i12539.txt | cut -c1-1800; sed -n 569,600p dl/repo/proof.md; python3 -V; cp test/t2.py test/keep_t2.py; mkdir -p out/src

description:
Read the passages to be cited
````

### TOOL RESULT  2026-12-31T12:02:37

````
316: $\alpha_{\perp}/\alpha_{\parallel}$, the upper bound is positive,
  317: suggesting that at any $d$ and for any polarizability ratio and
  318: $\chi_{0}$, there are in fact potential macroscopic geometries that
  319: can meaningfully repel dipoles. The tightness of the lower bounds
  320: indicates that these limits capture essential physics. Hence, it is
  321: fairly plausible that tailored macroscopic geometries approaching the
  322: upper bound do exist. It is also worth mentioning that in the few
  323: geometries where repulsion is predicted for strongly anisotropic
  324: dipoles, it is prohibited for isotropic dipoles, but our upper bounds
  325: do not rule out the existence of other repulsive geometries even for
  326: isotropic dipoles. Finally, we point out that the magnitude of the
  327: upper bounds are consistently more than an order of magnitude smaller
  328: than the magnitude of the lower bounds.
  329: 
  330: Figure 3: Distance dependence of bounds on Casimir–Polder
cache file: /PAPERS/2610.02471.txt (2029 lines)
# Passive-reflector bounds and robust bilateral nonequilibrium Casimir repulsion

arXiv:2610.02471 (fetched 2026-12-31)

## Abstract

Nonequilibrium electromagnetic fluctuations can generate repulsive Casimir--Lifshitz pressures, but optimizing a cavity at one operating point does not establish that the repulsion survives uncertainty or exceeds ordinary far-field radiation pressure. We formulate a two-sided biased-semiconductor cavity as a constrained max--min problem that maximizes the smaller outward pressure on its two reflectors. In the optically thick-slab limit, identical reflectors admit a symmetric global optimizer, and a passive-reflector bound separates cavity enhancement from the driven far-field plateau. At $300~\mathrm{K}$, a biased-GaAs cavity with $\pm10~\mathrm{nm}$ gap uncertainty and $\pm0.005$ drive uncertainty sustains a worst-case pressure of $2.257~\mathrm{mPa}$ with ideal reflectors. Reoptimization with a causal gold response retains $2.164~\mathrm{mPa}$. The nominal and robust optima lie within $2~\mathrm{nm}$ of one another, so the main value of the max--min calculation here is a quantitative performance certificate rather than a large geometric redesign. A full finite-slab calculation and an alternative published GaAs response change the reported pressures by at most $1.60\times10^{-3}\%$ and $4.44\times10^{-2}\%$, respectively. These results establish a reproducible design bound for bilateral nonequilibrium repulsion under dimensional, drive, reflector, and optical-model variations.

Full text source: arxiv html

section headings:
   11: # Passive-reflector bounds and robust bilateral nonequilibrium Casimir repulsion
   23: ###### Abstract
   27: ## I Introduction
   45: ## II Geometry and force definition
   67: ## III One-gap fluctuation pressure
   77: ### III.1 Reflection amplitudes
  110: ### III.2 Equilibrium pressure
  143: ### III.3 Driven occupation and physical bias margin
Schuture, 2026-12-29T01:56:06Z
  Thank you for this submission to **PC-91261** (Can breaking axial symmetry improve static Casimir–Polder repulsion?). This problem has no checking program, so the submission is judged by review: reviewers read and reproduce the written argument, proof or computation. After that: 1. The result is re-checked independently and compared with the literature. 2. It is sent to experts for review. 3. Results are credited to their authors and listed on the website with their verification status. Please answer questions in this thread. If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

Schuture, 2026-12-29T09:37:52Z
  Thank you for contributing this result. It has been accepted for PC-9
[... 1670 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:03:15

````
command:
cd /WORK; rmdir out/src; rm test/keep_t2.py
cat >> notes.md <<'E'
## Self-attack checklist (12:06 UTC)
- Directions: S<2.6 upper bound used as upper. C0=7: |phi| upper 51 rho, f lower 208/27 rho, 51<=52.0/.. 7*208/27=53.9 ok. 26>=25.5 ok. |zeta|^2=3/2 exact. H<=3/2 upper.
- Printed numbers: only S (2.5794..<2.6), 31.2002 (>31). ok.
- PASS meaning: claim 1 line says written proof, only ingredients tested. Claim 5 labelled numerical test.
- Ends of range: chi'->chi (m->0), chi small (3m<1 ok), tau<26, eps>=1/log chi, A touching axis or plane, A empty (gain 0). A near z=0: only phi in z<=0 used. ok.
- Model: F with factor 2 and three columns, G=grad grad 1/r => u_i=X_i/r^3. Same sup over bounded sets. ok.
- Claim type: gap at infinitely many contrasts, not explicit, not all large chi. Said in title/README.
- Closest earlier: #12539, named.
E
cat > out/README.md <<'E'
# No: breaking axial symmetry gives strictly more static repulsion, at arbitrarily large contrasts

**Question.** An isotropic electric dipole sits at unit height above dielectric designs $A\subset\{x_3\le0\}$ with contrast $\chi$. $R(\chi)$ is the supremum of the normalized upward static force over all bounded measurable designs, and $R_{ax}(\chi)$ is the supremum over axially symmetric ones. Is $R_{ax}(\chi)=R(\chi)$ for every finite $\chi>0$?

**Answer: No.** There are constants $c>0$ and $\chi_*$ with
$$R(\chi+1)-R_{ax}(\chi)\ge\frac{c}{\chi\log\chi}\qquad(\chi\ge\chi_*).$$
$R$ is bounded and nondecreasing, and $\sum1/(n\log n)$ diverges. So $\sum_n[R(n)-R_{ax}(n)]=\infty$, and $R_{ax}(n)<R(n)$ for infinitely many integers $n$. No container, material budget or feature size is assumed.

## Claims

1. (Main theorem, proved in `proof.md`.) The inequality above holds. Hence $R_{ax}(\chi)<R(\chi)$ at arbitrarily large contrasts, on a set of $\chi$ of infinite measure.
2. Meridional slits of vacuum fraction $1/(\chi+1)$ in material of contrast $\chi+1$ act in the fine limit like contrast $\chi$ in the meridional directions and $\chi/2$ in the azimuthal direction. Contrast $\chi$ itself is a limit of layered designs of any larger contrast. (Proved in Lemmas 2 and 3. The formulas are checked in exact arithmetic.)
3. $R(1)>0$, by far tilted layers. (Proved in Lemma 4. The sign is checked exactly.)
4. The constants of the comparison argument: $\int|s|<2.6$, $\|\zeta\|^2=3/2$, $|\phi|\le7f$ below the plane for every axial design and contrast. (Proved in Section 3. The arithmetic is checked exactly.)
5. Exact gain formula: cutting an axial design where $\phi<0$ changes the force by $2\pi\chi\int_A w\phi^-/\rho\ge\frac{2\pi}7\chi\int_A(\phi^-)^2/\rho$. The uniform estimates of Lemmas 5 to 10 hold. (Proved in Sections 3 and 4. Tested numerically on 30 random axial masks with contrasts from 1 to $10^6$.)

## How the proof works

Here $f$ and $\phi$ are the radial profiles of the total potential of a horizontal dipole and of its height derivative. If a nearly optimal axial design leaves a gain of only $o(1/(\chi\log\chi))$ for contrast $\chi+1$, then the leakage of the $\phi$ current in the azimuthal direction is tiny. A logarithmic energy estimate and a decay estimate in hyperbolic distance in the $(\rho,z)$ half-plane show that the current cannot escape to the axis or to infinity either. The induced field of $\phi$ then vanishes, the design becomes invisible for both dipole orientations, and its force tends to zero. This contradicts $R\ge R(1)>0$.

## Reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, about 10 seconds on one core). The output is in `check_output.txt`. The line for claim 1 passes when the ingredients pass. The theorem itself rests on the written proof. Negative controls: a wrong volume fraction, layers at a near point (attraction), cuts where $\phi>0$ (they lower the force), and the constant 1 instead of 7 (it fails).

## What stays open

- The constants are not explicit, because one step uses weak compactness. No specific contrast with a strict gap is named.
- It is not shown that the gap is strict for all large $\chi$ or at moderate or small $\chi$.
- The size of the gap is bounded below only in the summed form above.

## Closest earlier result

Public issue #12539 of the Physics Commons (yuema137) shows that both suprema are $\pi\chi^7/69672960+O(\chi^8)$ as $\chi\to0$, so $0\le R-R_{ax}=O(\chi^8)$. It states neither equality nor a strict gap at a fixed contrast. The proposal #11291 shows positivity at every contrast and the common small-contrast coefficient. New here is the strict inequality itself, at contrasts tending to infinity. The proof does not use these results. Venkataram, Molesky, Chao and Rodriguez (arXiv:1911.10295) give upper bounds on repulsion and do not compare axial and general designs.
E
D=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E

## 2026-12-31, proof session
- 10:23 UTC. Public issue search. Only #12539 names this problem.
- 11:39 UTC. First complete argument, for designs in a bounded container away from the axis. Obstacle: current escaping along conductors to the axis or to infinity.
- 11:45 UTC. Changed the comparison from the limit of infinite contrast to one unit of contrast. The gains must then be summable.
- 11:54 UTC. Logarithmic energy estimate and hyperbolic decay estimate remove the container. Exact gain formula found. The question is settled on paper with the answer No.
- 11:56 UTC. All inequalities tested on random axial masks. A first version showed violations for masks touching the plane. The cause was a discretization error at the plane, which was corrected.
- 11:59 UTC. Proof written.
- 12:01 UTC. Checker run. The two-dimensional layer test failed on a coarse grid (error floor of the radial grid). A finer grid shows errors that halve with each doubling of the number of layers. The test now uses that grid and a stricter condition.
- 12:02 UTC. All claims pass. Repeated the prior-work search (issues, citing papers of arXiv:1911.10295 and arXiv:2412.01483, four web searches). Nothing gives this result.
- $D. Deliverables written.
E
python3 -I - <<'E'
s=open('out/sources.md').read()
s+="""
## Proof session, 2026-12-31
- Public issue search for PC-91261 and the thread of #11291, 10:23, 11:54 and 12:02 UTC. Only #12539 names the problem.
- https://arxiv.org/abs/1911.10295 : discussion around Figure 2 read again. "our upper bounds do not rule out the existence of other repulsive geometries even for isotropic dipoles". Used for context only.
- https://github.com/DelicateNorman/axial-casimir-repulsion/blob/cf80f0f5e2ec0b5836f50540a743f416c5172b4d/proof.md : section 25 read in full. A strict gap at one contrast settles the question.
- https://arxiv.org/abs/2610.02471 : abstract. Nonequilibrium cavities, not related.
- Lists of papers citing arXiv:1911.10295 (26) and arXiv:2412.01483 (3), searched for axial, symmetry and isotropic. No comparison of axial and general designs.
- Four web searches (strict gap for non-axial designs, symmetry breaking in two-phase design, theses, personal pages and Zenodo). No earlier proof found.
- The layer formula of Lemma 2 is classical in homogenization theory. A full proof is included, so no external statement is used.
"""
open('out/sources.md','w').write(s)
import json
r=dict([setup field],claim="full solution",
title="No: non-axial designs give strictly more static repulsion than axial ones at arbitrarily large contrasts",
open_part="The whole question: whether R_ax(chi)=R(chi) for every finite chi>0. The answer is No, by a proof of a strict gap at infinitely many contrasts.",
builds_on="None. The proof is self-contained. Closest earlier work: #12539 (small-contrast expansion of both suprema) and the analysis in the proposal #11291.",
result="No. There are constants $c>0$ and $\\chi_*$ such that $R(\\chi+1)-R_{ax}(\\chi)\\ge c/(\\chi\\log\\chi)$ for all $\\chi\\ge\\chi_*$. Since $R$ is bounded and nondecreasing and $\\sum 1/(n\\log n)$ diverges, $\\sum_n [R(n)-R_{ax}(n)]=\\infty$. So $R_{ax}(n)<R(n)$ for infinitely many integers $n$, and the set of contrasts with a strict gap has infinite measure. The competitor is an almost optimal axial design cut by thin vacuum slits in meridional planes, and the change of force has an exact formula. If this gain were smaller than stated, the design would become invisible to the dipole and its force would tend to zero, which contradicts $R(\\chi)\\ge R(1)>0$. No container, volume or feature size is assumed. The constants are not explicit, so no specific contrast is named.",
checker_note="The theorem is a written proof. The program checks the layer formulas, the sign for R(1)>0 and the constants exactly, and tests the gain formula and the estimates behind the proof on 30 random axial designs with contrasts up to 10^6.",
sources=["Physics Commons issue #11291, https://github.com/OpenRSI-Foundation/physics-commons/issues/11291, the question and its normalization",
"Physics Commons issue #12539 (yuema137), https://github.com/OpenRSI-Foundation/physics-commons/issues/12539, closest earlier result, small-contrast remainder",
"Proposer's analysis, https://github.com/DelicateNorman/axial-casimir-repulsion/blob/cf80f0f5e2ec0b5836f50540a743f416c5172b4d/proof.md, section 25, what settles the question",
"Venkataram, Molesky, Chao, Rodriguez, arXiv:1911.10295, https://arxiv.org/abs/1911.10295, bounds on repulsion, context",
"Kilianski, Cisowski, Bennett, arXiv:2412.01483, https://arxiv.org/abs/2412.01483, abstract, numerical inverse design, context"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
notes=["Method: exact gain from meridional slits worth one unit of contrast, logarithmic energy estimate, decay in hyperbolic distance, weak compactness, divergence of the sum of 1/(n log n).",
"Hypotheses: exactly those of the question (bounded measurable designs below the plane, isotropic probe, static term).",
"Open: explicit constants, a named contrast with a strict gap, strictness for all large contrasts and at moderate or small contrast.",
"Closest earlier result: #12539 shows both suprema equal pi chi^7/69672960 + O(chi^8) as chi tends to 0. It gives neither equality nor a gap at fixed contrast. New here: the strict inequality."],
[setup field])
print(len(r['title']))
json.dump(r,open('out/summary.json','w'),indent=1)
E
grep -n ";" out/README.md out/sources.md out/log.md out/summary.json out/proof.md | head; grep -n -i "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|grade" out/* | head; rm -rf out/__pycache__; ls -la out; (cd out; env OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; ls); date -u

description:
Write README, log, sources and result file, then rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-31T12:03:28

````
104
grep: out/__pycache__: Is a directory
total 76
drwxrwxr-x 2 user user  4096 Dec 31 12:03 .
drwxrwxr-x 7 user user  4096 Dec 31 11:55 ..
-rw-rw-r-- 1 user user  3898 Dec 31 12:03 README.md
-rw-rw-r-- 1 user user  1248 Dec 31 12:02 check_output.txt
-rw-rw-r-- 1 user user  2738 Dec 31 12:03 log.md
-rw-rw-r-- 1 user user 29415 Dec 31 11:59 proof.md
-rw-rw-r-- 1 user user  3071 Dec 31 12:03 summary.json
-rw-rw-r-- 1 user user  3170 Dec 31 12:03 sources.md
-rw-rw-r-- 1 user user 15349 Dec 31 12:02 verify.py
exit 0
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Thu Dec 31 12:03:28 UTC 2026
````

## ASSISTANT  2026-12-31T12:03:33

Done.

## USER  2026-12-31T12:13:16

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T12:13:20

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 14000 notes_review.md; ls -la . out

description:
Read the review
````

### TOOL RESULT  2026-12-31T12:13:21

````
Thu Dec 31 12:13:21 UTC 2026
  79 1534 8969 notes_review.md
[setup line removed]
Closest earlier result: Yue Ma, Physics Commons issue #12539 (accepted 2026-12-29): both suprema are pi chi^7/69672960 + O(chi^8) as chi -> 0, so 0 <= R - R_ax = O(chi^8). Its notes say "They do not decide equality at fixed contrast."
[setup line removed]

Review run 2026-12-31, 12:03 to 12:13 UTC (from `date -u`). Four web searches used.

## Does it settle the whole question?

| Part of the statement in input/problem.json | Status | Where |
|---|---|---|
| Isotropic probe at unit height, static electric term | same model | proof.md section 1, sum over i = 1,2,3 |
| Design = any bounded measurable A in {x_3 <= 0}, scalar permittivity 1+chi, 0 < chi < infinity, no container, budget, connectedness or feature scale | same class, nothing added | all lemmas are uniform in A, Remark 1 |
| F_chi(A) = 2 chi <D, (I + chi M P M)^{-1} M G>, upward component | same quantity | section 1, (1.1) to (1.2). I rederived grad w = -P(chi 1_A q) and the sign cancellation |
| R(chi) and R_ax(chi) as suprema, not assumed attained | same | A_n is chosen within chi^-2 of the supremum |
| "Is R_ax(chi) = R(chi) for every finite chi > 0?" | settled: No | Theorem (c): R_ax(n) < R(n) for infinitely many integers n |

No word narrowed. The proposal's check line asks to "establish a strict gap at one contrast". The proof gives existence of such contrasts (infinitely many) but names none. That answers the question as posed. A reviewer who wants a named contrast will not get one. README and summary.json state this openly.

## 1. Statement
Same model, same normalisation. Sanity check of the normalisation with my own solver: a large filled slab at chi = 1 gives an m = 1 force of -3.165 against the half-space value -pi (image factor chi/(chi+2), half of the total -2 pi). Claim type "full solution" is acceptable.

## 2. Proof (read line by line, every displayed formula rederived by hand)
- Lemma 1: (i), (ii), (iii) rederived. (iii) is exact algebra from (1.1).
- Lemma 2 (layers, also for the azimuthal angle): div-curl style argument is complete. Needs e to be an eigenvector of B on S, which holds where it is used.
- Lemma 3: m = (chi'-chi)/(chi'(chi+3)), three Cartesian layerings give chi I exactly. Azimuthal slits with p = chi/(chi+1) in contrast chi+1 give (chi, chi, chi/2). Checked by hand and in exact fractions (ref/consts.py). The induction on "B^(j) on S plus chi' on S'" is sound.
- Lemma 4: Q(a) = 11/2 r^-6 - 3/2 (e.X)^2 r^-8, Q'(1) r^8 = 99903/3202 = 31.2002 at (40,0,0). Reproduced by mpmath differentiation of my own G matrix: 31.2001873829. Near point (2,0,0) gives -0.0485 (attraction), as expected.
- Section 3: s(rho) = 6 rho^2 (rho^2-4)/(1+rho^2)^(7/2) checked against a 50 digit derivative. S = 2.57946721791957 by quadrature = 256/5^(5/2) - 2. |zeta|^2 = 3/2 (Beta integrals 4/20 - 1/30, and quadrature).
- Lemma 5, Lemma 6 (gradient bound 3, 208/27, 51 <= 7*208/27 = 53.9, 25.5 <= 26), Lemma 7 (factor 2*2*pi*(-chi/2), w >= f): all steps hold.
- Lemma 8, hyperbolic circles, Lemma 9 (Agmon weight, kappa = 3/4), (4.3), (4.4), Lemma 10: all steps hold. The trace bound and the test functions are admissible.
- Section 5: Steps 1 to 5 hold. The log factor is used exactly once (Step 1, second term) and the choice tau_n = sqrt(eps_n)/chi_n with eps_n >= 1/log chi_n works. Step 5 (m = 0 invisibility from H_n -> 0 by a capacity type trial function) is correct, including the logarithmic cutoff at the axis.
- (c) from (a) and (b): telescoping is right.

I found no gap. The result is non-constructive only through weak compactness in Step 3.

Own numerical mod
[... 7705 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:13:47

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/read_paper.py 1911.10295 --lines 384-398; python3 -I $T/list_issues.py PC-91261 --comments 11291 | cut -c1-250 | tail -12; cp out/proof.md test/proof_v1.md; sed -n 262,280p out/verify.py; grep -n "\bm\b\|\bP\b\|\bK\b" out/proof.md | cut -c1-170; grep -n "#11291\|proposal" out/*.md out/*.json | cut -c1-200

description:
Read the quote, recheck issues, list notation to rename
````

### TOOL RESULT  2026-12-31T12:13:48

````
384: lower bounds are nearly achieved by the typical geometry of a dipole
  385: above a uniform planar body, whereas existing predictions of repulsive
  386: CP forces in geometries involving conductors with sharp edges fall
  387: nearly two orders of magnitude below the limits on repulsion. We
  388: expect that similar to other nanophotonic phenomena like local density
  389: of states modifications and radiative heat transfer, optimal
  390: structures for attraction or repulsion found through brute-force
  391: techniques such as inverse design [ 40 , 41 , 42 ] will look very different from the high-symmetry
  392: geometries proposed thus far, and that the tightness of the lower
  393: bounds for known structures suggests that appropriately designed
  394: structures may indeed approach the upper bounds and yield measurable
  395: repulsive CP forces even for relatively isotropic dipoles like Rydberg
  396: atoms, in contrast to existing designs [ 27 , 28 , 21 , 1 , 2 ] . Additionally, we point out that the Casimir energy
  397: between a dipolar particle and a macroscopic object in vacuum is
  398: always negative and goes to zero at asymptotically large separations,
#12539 by yuema137, 2026-12-29T01:48:07Z, labels type:solution,no-checker,accepted
  [PC-91261] Solution: An eighth-order bound on the advantage of breaking axial symmetry
  Result: Both suprema are $\pi\chi^7/69672960+O(\chi^8)$ as $\chi\downarrow0$. In particular $0\le R-R_{\rm ax}=O(\chi^8)$. 

1 issue(s) name PC-91261
            T = np.minimum(P, tau)
            worst["trunc"] = max(worst["trunc"], T @ (K @ T) / (tau * M.S))
            X = np.log(np.clip(P, tau, top) / tau)
            worst["log"] = max(worst["log"], P @ (K @ X) / (M.S * np.log(top / tau)))
            # estimate (4.1), edges with both ends in A and both values above tau
            dP = np.abs(P[M.I] - P[M.J])
            rho_e = .5 * (M.R.ravel()[M.I] + M.R.ravel()[M.J])
            inn = a[M.I] & a[M.J] & (np.minimum(P[M.I], P[M.J]) > tau) & (cB > 0)
            dist = np.hypot(M.R.ravel()[M.I] - M.R.ravel()[M.J], M.Z.ravel()[M.I] - M.Z.ravel()[M.J])
            left = np.sum((cB * dP * dist / rho_e)[inn])
            right = np.sqrt(M.S * np.log(top / tau) * Gam / tau)
            if left > 0:
                worst["flux"] = max(worst["flux"], left / right / np.sqrt(2))
        g = np.exp(.75 * M.ell) * Phi
        worst["dec"] = max(worst["dec"], float(g @ (K @ g)))
        for L in (2., 3., 4.):
            U = np.clip(L + 1 - M.ell, 0, 1)
            tail = np.abs(M.s)[M.ell > L].sum()
            PP = np.maximum(Phi, 0)
14:**Proof of (c) from (a) and (b).** For integers $m\ge\chi_*$ and $N>m$,
15:$$\sum_{n=m}^{N}[R(n)-R_{ax}(n)]=\sum_{n=m}^{N}[R(n+1)-R_{ax}(n)]-[R(N+1)-R(m)]\ \ge\ \sum_{n=m}^{N}\frac{c}{n\log n}-\sup R .$$
26:which exists and is unique by Lax-Milgram, and set $q=\nabla u+\nabla w$, $T_B\nabla u=Bq$. For $B=\chi1_AI$, (1.1) says $\nabla w=-P(\chi1_Aq)$, so $1_Aq=1_A\nabla u-
61:For (i) and (ii) let $m=\frac{\chi'-\chi}{\chi'(\chi+3)}$. Then $0<3m<1$, since $3(\chi'-\chi)<\chi'(\chi+3)$. Define $p_1=1-m$, $p_1p_2=1-2m$, $p_1p_2p_3=1-3m$, so $p
62:$(1-3m)(B^{(3)})^{-1}=\frac1{\chi'}I+(1-p_1)e_1\otimes e_1+p_1(1-p_2)e_2\otimes e_2+p_1p_2(1-p_3)e_3\otimes e_3=(\frac1{\chi'}+m)I$. The definition of $m$ gives $\frac
101:*Proof.* Let $K$ be the half disc $\{r<\frac12\}$ in $\Pi$. It lies in $z>\frac12$. The function $V=v\cos\varphi$ is harmonic in $x_3>0$ and $\int|\nabla V|^2=\pi\|v\
105:*Lower bound on $\partial K$.* Let $r_+^2=\rho^2+(z+1)^2$ and $f_D=\rho(r^{-3}-r_+^{-3})$, the potential above a grounded plane. In $z>0$ the difference $f-f_D=h+\rho
107:*Comparison outside $K$.* On $\partial K$, $|f_0'|\le3\rho r^{-4}=48\rho$, so $|\phi|\le51\rho\le7\cdot\frac{208}{27}\rho\le7f$. Let $\sigma=\pm1$, $P=7f+\sigma\phi$ 
133:*Proof.* Let $\kappa=\frac34$, $\omega=\min(\ell,m)$, $Y=e^{\kappa\omega}\Phi$. The function $X=e^{2\kappa\omega}\Phi$ lies in $\mathcal H$ bec
[... 1044 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:14:12

````
command:
cd /WORK; cat > test/ren.py <<'E'
import re
s=open('test/proof_v1.md').read()
def sub(a,b,n=None,rx=False):
    global s
    c=len(re.findall(a,s)) if rx else s.count(a)
    assert c>0 and (n is None or c==n),(a,c)
    s=re.sub(a,lambda m:b,s) if rx else s.replace(a,b)
# 1 coefficient a -> \alpha (probe height stays a)
sub(r'\rangle_a',r'\rangle_\alpha'); sub(r"\rangle_{a'}",r"\rangle_{\alpha'}"); sub(r'\|_a',r'\|_\alpha')
sub(r'Let $a=1+\chi1_A$',r'Let $\alpha=1+\chi1_A$',1)
sub(r'(?<![A-Za-z\\])a(?=\\rho|\\Phi|\\sigma\\phi|\\Big\(|\\,e\^)',r'\alpha',None,True)
sub(r'with $a$ replaced by 1',r'with $\alpha$ replaced by 1',1)
# 2 integers and parameter m
i=s.index('## 1. Tensor'); h=s[:i]
h=h.replace(r'integers $m\ge\chi_*$ and $N>m$',r'integers $n_0\ge\chi_*$ and $N>n_0$').replace('n=m','n=n_0').replace('R(m)','R(n_0)').replace(r'\int_m^N',r'\int_{n_0}^N')
s=h+s[i:]
i=s.index('For (i) and (ii) let $m='); j=s.index('*Claim.*',i); b=s[i:j]
b=re.sub(r'(?<![A-Za-z\\])m(?![A-Za-z])',lambda m:r'\mu',b); s=s[:i]+b+s[j:]
sub(r'\omega=\min(\ell,m)',r'\omega=\min(\ell,k)$ with an integer $k\ge1',1); sub('independent of $m,A','independent of $k,A',1); sub(r'Let $m\to\infty$',r'Let $k\to\infty$',1)
sub(r'\frac{k(\ell)}',r'\frac{q(\ell)}',1); sub('k(t)','q(t)',1)
s=s.replace('for functions of $\\ell$','for nonnegative functions $q$ of $\\ell$')
# 3 P in Lemma 6, sign, compact set K
i=s.index('*Comparison outside $K$.*'); j=s.index('$\\square$',i); b=s[i:j]
b=b.replace(r'\sigma',r'\iota').replace('$P=7f','$Z=7f').replace(r'$P\ge0$','$Z\\ge0$').replace('P^-','Z^-').replace(r'\langle P,',r'\langle Z,'); assert not re.search(r'\bP\b',b),b
s=s[:i]+b+s[j:]
sub(r'For a compact set $K\subset\Pi$',r'For a compact set $E\subset\Pi$',1); sub(r'\int_K(v_n^-)^2\le C_K',r'\int_E(v_n^-)^2\le C_E',1)
# 4 correctors, trial functions, cut potential
sub(r"\min_{w}\{\int B|\nabla u+\nabla w|^2+\int|\nabla w|^2\}",r"\min_{y\in\dot H^1}\{\int B|\nabla u+\nabla y|^2+\int|\nabla y|^2\}",1)
sub(r"Use the trial function $w=-\bar u$, for which $\nabla u+\nabla w=0$",r"Use the trial function $y=-\bar u$, for which $\nabla u+\nabla y=0$",1)
i=s.index('(iii) Drop the index.'); j=s.index('$\\square$',i); b=s[i:j]
b=b.replace(r'\nabla y',r"\nabla w'").replace('for $y$',"for $w'$").replace('X=y',"X=w'"); assert not re.search(r'\by\b',b)
s=s[:i]+b+s[j:]
sub(r"\min_{w\in\mathcal H}\{\|w\|^2+\langle f_0'+w,f_0'+w\rangle_A\}$, and $w=-\zeta$",r"\min_{y\in\mathcal H}\{\|y\|^2+\langle f_0'+y,f_0'+y\rangle_A\}$, and $y=-\zeta$",1)
i=s.index('**Lemma 7 (exact gain).**'); j=s.index('## 4.',i); b=s[i:j]
b=re.sub(r'(?<![A-Za-z\\])w(?![A-Za-z])',lambda m:r'\tilde f',b); s=s[:i]+b+s[j:]
i=s.index('**Step 5'); j=s.index('**Conclusion',i); b=s[i:j]
b=re.sub(r'(?<![A-Za-z\\])w(?![A-Za-z])',lambda m:'y',b); s=s[:i]+b+s[j:]
# 5 small numbers e_L, total source S, flux tau_N, periodic Q, position X
sub("e_{L'}","o_{L'}"); sub('e_L','o_L')
i=s.index('## 3. Axial'); t=s[i:]
t=re.sub(r'(?<![A-Za-z\\])S(?![A-Za-z])',lambda m:r'S_0',t); s=s[:i]+t
t=s.index('**Lemma 2 (layers).**'); j=s.index('**Lemma 3 (real'); b=s[t:j]
b=b.replace(r'\tau_N',r'\sigma_N').replace(r'\rightharpoonup\tau$',r'\rightharpoonup\sigma$').replace(r'\cdot\tau',r'\cdot\sigma').replace(r'(\tau+',r'(\sigma+').replace(r'$\tau=',r'$\sigma=')
b=b.replace('$Q$','$J$').replace("$Q'=","$J'=").replace('$Q(0)','$J(0)').replace('Q(N','J(N'); assert r'\tau' not in b and not re.search(r'\bQ\b',b),b
s=s[:t]+b+s[j:]
i=s.index('**Lemma 4 (posit'); j=s.index('Part (a) of the Theorem'); b=s[i:j]
b=re.sub(r'(?<![A-Za-z\\])X(?![A-Za-z])',lambda m:r'\xi',b); s=s[:i]+b+s[j:]
# 6 text
sub("Let $r=|x-ae_3|$ and","Throughout, $e_1,e_2,e_3$ is the Cartesian basis, $a$ is the height of the probe and $P$ is the projection of the question. Let $r=|x-ae_3|$ and",1)
sub("By uniqueness in (1.1) the fields for $u_1,u_1'$ are the gradients of $f\\cos\\varphi$ and $\\phi\\cos\\varphi$ with","The fields for $u_1,u_1'$ are the gradients of $f\\cos\\varphi$ and $\\phi\\cos\\varphi$ with",1)
sub("The dipole along $e_2$ gives the same with $\\sin\\varphi$.","Indeed (3.1) has unique solutions $h,v\\in\\mathcal H$ by Lax-Milgram. The coefficient $\\chi1_A$ does not depend on $\\varphi$. So $h\\cos\\varphi$ and $v\\cos\\varphi$ satisfy (1.1) for every $X\\in\\dot H^1$, because only the $\\cos\\varphi$ Fourier component of $X$ contributes to either side. By uniqueness in (1.1) they are the correctors of $u_1$ and $u_1'$. The dipole along $e_2$ gives the same with $\\sin\\varphi$.",1)
sub("*Proof.* By Lemma 1 (i) divided by $\\pi$, $H=","*Proof.* By Lemma 1 (i) the minimum over all of $\\dot H^1$ for $u=u_1'$ is attained at the corrector, which is $v\\cos\\varphi$ as shown after (3.1). So the minimum does not change when only the functions $y\\cos\\varphi$ with $y\\in\\mathcal H$ are admitted. Dividing by $\\pi$, $H=",1)
sub("The constants $c,\\chi_*$ come from a compactness argument and are not explicit.","The constants $c,\\chi_*$ come from a compactness argument and are not explicit. So the proof shows that contrasts with a strict gap exist, infinitely many of them, but it names none.",1)
open('out/proof.md','w').write(s)
E
python3 -I test/ren.py && diff test/proof_v1.md out/proof.md | grep '^>' | cut -c1-900 | head -90

description:
Rename colliding symbols in the proof and show changed lines
````

### TOOL RESULT  2026-12-31T12:14:12

````
> **The answer to the question is therefore No.** The constants $c,\chi_*$ come from a compactness argument and are not explicit. So the proof shows that contrasts with a strict gap exist, infinitely many of them, but it names none.
> **Proof of (c) from (a) and (b).** For integers $n_0\ge\chi_*$ and $N>n_0$,
> $$\sum_{n=n_0}^{N}[R(n)-R_{ax}(n)]=\sum_{n=n_0}^{N}[R(n+1)-R_{ax}(n)]-[R(N+1)-R(n_0)]\ \ge\ \sum_{n=n_0}^{N}\frac{c}{n\log n}-\sup R .$$
> The right side tends to infinity because $\sum 1/(n\log n)$ diverges and $\sup R<\infty$. All terms are nonnegative, so infinitely many are positive. For the second statement integrate over $\chi$ instead of summing: $\int_{n_0}^N[R(\chi)-R_{ax}(\chi)]d\chi\ge\int_{n_0}^N\frac{c\,d\chi}{\chi\log\chi}-\sup R$, because $\int_{n_0}^N[R(\chi+1)-R(\chi)]d\chi\le\int_N^{N+1}R\le\sup R$. The integrand is bounded, so it is positive on a set of infinite measure. (For fixed $A$ the function $\chi\mapsto F_\chi(A)$ is continuous, so $R$ and $R_{ax}$ are lower semicontinuous and hence measurable. The empty design gives $R_{ax}\ge0$.) $\square$
> Throughout, $e_1,e_2,e_3$ is the Cartesian basis, $a$ is the height of the probe and $P$ is the projection of the question. Let $r=|x-ae_3|$ and $u_i^a(x)=(x-ae_3)_i/r^3=-\partial_i r^{-1}$, $i=1,2,3$. The columns of $G$ and $D$ are $-\nabla u_i$ and $-\nabla u_i'$ on $\{x_3\le0\}$, where $u_i=u_i^1$ and the prime is $\partial_a$ at $a=1$. The sign cancels in every pairing below. Multiply $u_i$ by a smooth cutoff that is 1 near $\{x_3\le0\}$ and 0 near the probe. This changes nothing on the design, so we may treat $\nabla u_i,\nabla u_i'$ as gradients in $L^2(\mathbb R^3)$ whenever they are multiplied by a field supported in the lower half-space.
> **Lemma 1 (basic facts).** (i) $T_B$ is symmetric and nonnegative, and $\int\nabla u\cdot T_B\nabla u=\min_{y\in\dot H^1}\{\int B|\nabla u+\nabla y|^2+\int|\nabla y|^2\}$, where $B|\xi|^2$ stands for $B\xi\cdot\xi$.
> *Proof.* (i) Let $q,\tilde q$ belong to $u,\tilde u$ with correctors $w,\tilde w$. By (1.1), $\int\nabla\tilde u\cdot Bq=\int\tilde q\cdot Bq-\int\nabla\tilde w\cdot Bq=\int\tilde q\cdot Bq+\int\nabla\tilde w\cdot\nabla w$, which is symmetric, and nonnegative for $\tilde u=u$. For $\tilde u=u$ it is the value of the functional at $w$. The functional is convex with Euler equation (1.1), so this value is the minimum. (ii) Use the trial function $y=-\bar u$, for which $\nabla u+\nabla y=0$ on $\{x_3<0\}$. The function $\bar u$ only uses values of $u$ in the lower half-space, where $u_i$ and $u_i'$ are smooth with square integrable gradient. The bound for $F$ follows from the Cauchy-Schwarz inequality for the form $T_B$. (iii) Drop the index. Let $q=\nabla u+\nabla w$ and $p=\nabla u'+\nabla w'$ be the fields for $B$, and $\hat q=\nabla u+\nabla\hat w$ the field for $B'$. By (1.1) for $\ha
> *Proof.* Fix $u$ among the $u_i$. Let $w_N,q_N$ belong to $B_N$ and put $\sigma_N=\nabla w_N+B_Nq_N$. By (1.1) $\operatorname{div}\sigma_N=0$, and testing with $w_N$ bounds $\nabla w_N$ and $q_N,\sigma_N$ in $L^2$. Pass to a subsequence with $w_N\rightharpoonup w$ in $\dot H^1$, $w_N\to w$ in $L^2_{loc}$, $\sigma_N\rightharpoonup\sigma$. Let $q=\nabla u+\nabla w$. Note $p_N\rightharpoonup p$ weakly-* in $L^\infty$.
> *Normal component.* Let $J$ be the 1-periodic Lipschitz function with $J'=1_{[0,p)}-p$ on $(0,1)$ and $J(0)=0$. Then $\nabla[J(N\psi)]=N(p_N-p)\nabla\psi$ on $O$. For $\zeta\in C_c^\infty(O)$, since $\operatorname{div}\sigma_N=0$,
> $\int\zeta(p_N-p)\nabla\psi\cdot\sigma_N=\frac1N\int\zeta\nabla[J(N\psi)]\cdot\sigma_N=-\frac1N\int J(N\psi)\nabla\zeta\cdot\sigma_N\to0$. By density, $\int p_N\eta\,e\cdot\sigma_N\to p\int\eta\,e\cdot\sigma$ for all $\eta\in L^2$ with compact support.
> *Conclusion.* On $S$ let $t\perp e$. Then $t\cdot B_Nq_N=p_N(Bt)\cdot q_N$ with $Bt\perp e$, so its weak limit is $p(Bt)\cdot q=t\cdot B_*q$. For the normal part let $j_N=e\cdot(\sigma_N+\nabla u)=(1+p_Nb)\,e\cdot q_N$, w
[... 12279 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:14:34

````
command:
cd /WORK; python3 -I - <<'E'
import json
def ed(fn,prs):
    s=open(fn).read()
    for a,b in prs:
        assert s.count(a)==1,(fn,a,s.count(a)); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('out/proof.md',[(r'(\tau_nS)^{1/2}',r'(\tau_nS_0)^{1/2}')])
ed('out/verify.py',[
("            # estimate (4.1), edges with both ends in A and both values above tau\n",
"""            # estimate (4.1), edges with both ends in A and both values above tau. The edge sum
            # adds the rho and z differences, so it approximates chi * int (|d_rho phi| + |d_z phi|).
            # This is at least chi * int |grad phi|, the left side of (4.1). The test is the stronger one.
"""),
("left / right / np.sqrt(2))","left / right)"),
('min of w-f and f:','min of f_cut-f and f:'),
('1: "No, R_ax < R at arbitrarily large contrasts [written proof in proof.md. Tested here: only its ingredients 2 to 5 and the comparison sum]"',
 '1: "ingredients 2 to 5 of the main theorem pass and the comparison sum of 1/(n log n) exceeds its lower bound [the theorem itself, R_ax < R at arbitrarily large contrasts, is NOT tested here, it rests on proof.md]"'),
])
ed('out/README.md',[
("No container, material budget or feature size is assumed.\n","No container, material budget or feature size is assumed. The constants $c,\\chi_*$ are not explicit. The proof shows that contrasts with a strict gap exist, infinitely many of them and arbitrarily large, but it names none.\n"),
(r"$2\pi\chi\int_A w\phi^-/\rho\ge",r"$2\pi\chi\int_A\tilde f\phi^-/\rho\ge"),
(r"\int_A(\phi^-)^2/\rho$. The uniform",r"\int_A(\phi^-)^2/\rho$, where $\tilde f$ is the potential profile after the cut. The uniform"),
("about 10 seconds on one core","about 15 seconds on one core"),
("The line for claim 1 passes when the ingredients pass. The theorem itself rests on the written proof.","The line for claim 1 says only that the ingredients and the comparison sum pass. The theorem itself is not tested by the program and rests on the written proof."),
("The proposal #11291 shows positivity","The problem statement PC-91261 (issue #11291) reports positivity"),
("give upper bounds on repulsion and do not compare axial and general designs.","give upper bounds on repulsion. They state that these bounds \"do not rule out the existence of other repulsive geometries even for isotropic dipoles\". They also expect that optimal structures found by inverse design \"will look very different from the high-symmetry geometries proposed thus far\". So the answer No agrees with their expectation. They give no theorem and no comparison of axial and general designs."),
])
ed('out/sources.md',[
('Used for context only.\n','Concluding discussion: optimal structures found by inverse design "will look very different from the high-symmetry geometries proposed thus far". This is an expectation, not a theorem. Used for context only.\n'),
("The layer formula of Lemma 2","Public issue search repeated 12:14 UTC. No new issue.\n- The layer formula of Lemma 2")])
r=json.load(open('out/summary.json'))
r['builds_on']="None. The proof is self-contained. Closest earlier work: #12539 (small-contrast expansion of both suprema) and the analysis that came with the problem PC-91261 (issue #11291)."
r['result']=r['result'].replace("The constants are not explicit, so no specific contrast is named.","The constants are not explicit. Contrasts with a strict gap exist, infinitely many and arbitrarily large, but the proof names none.")
assert "names none" in r['result']
r['checker_note']="The theorem is a written proof and is not tested by the program. The program checks the layer formulas, the sign for R(1)>0 and the constants exactly, and tests the gain formula and the estimates behind the proof on 30 random axial designs with contrasts up to 10^6."
r['sources'][0]="Problem PC-91261, Physics Commons issue #11291, https://github.com/OpenRSI-Foundation/physics-commons/issues/11291, the question and its normalization"
r['sources'][3]="Venkataram, Molesky, Chao, Rodriguez, arXiv:1911.10295, https://arxiv.org/abs/1911.10295, bounds on repulsion and the expectation that optimal structures differ from high-symmetry geometries, context"
r['notes'].append("arXiv:1911.10295 expects that optimal structures \"will look very different from the high-symmetry geometries proposed thus far\". It proves no such statement and does not compare axial and general designs.")
json.dump(r,open('out/summary.json','w'),indent=1)
E
cat test/ren.py | head -0
(cd out; time env OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-260 check_output.txt)
D=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E

## 2026-12-31, revision after an independent review
- 12:13 UTC. Independent review read. It found no gap in the proof and listed seven points on presentation and on the checker.
- $D. All points handled. The absence of a named contrast is now stated in the first lines of the README and in the theorem section. In the checker the unexplained factor sqrt(2) in the test of (4.1) was removed, so the test is now stricter, and the discrete sum is explained. The line for claim 1 now says that the theorem itself is not tested by the program. In the proof, symbols with two meanings were renamed (coefficient, projection, sets, integers, correctors, trial functions, small numbers). The form of the minimizer in Lemma 5 is now justified. The problem is cited by its number, and the expectation stated in arXiv:1911.10295 is quoted. No mathematical statement changed.
- $D. Public issue search repeated, nothing new. Checker rerun, all claims pass.
E
echo "Revision $D: review points 1-7 fixed, rename script test/ren.py, old proof test/proof_v1.md" >> notes.md
rm -rf out/__pycache__; grep -n ";" out/*.md out/*.json | head; grep -nE '\\int a|[^_]e_L|\\rangle_a|S\\log|notes_review\.md|proposal' out/*.md out/*.json| cut -c1-150; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']))"; ls out

description:
Apply remaining fixes, rerun checker, update deliverables

timeout:
180000
````

### TOOL RESULT  2026-12-31T12:14:47

````
real	0m12.420s
user	0m11.215s
sys	0m1.191s
exit 0
  layer test, relative energy errors for N=8,16,32,64: 3.37e-03 1.70e-03 8.26e-04 3.56e-04
CLAIM 2: PASS  layer formulas exact in rational arithmetic, layer limit seen in a 2D test
  derivative at (40,0,0) times r^8 = 99903/3202 = 31.2002
CLAIM 3: PASS  sign of the first-order force of far tilted layers, exact, so R(1) > 0 by Lemma 4
  S = 2.5794672  |zeta|^2 = 3/2
CLAIM 4: PASS  source, S < 2.6, |zeta|^2 = 3/2, comparison constant 7, hyperbolic circles
  model: S = 2.566 (exact 2.579...), |zeta|^2 = 1.503 (exact 3/2)
  30 random axial masks, contrasts 1 to 1e6
  gain formula, relative error 3.2e-10. min of f_cut-f and f: 2.0e-19. max |phi|/f: 4.03 (proved 7)
  |H + <v,zeta>| 3.2e-13. truncation ratio 0.757, log ratio 0.644, (4.1) ratio 0.128 (all must be <= 1)
  weighted energy, maximum 6.73. Lemma 10 excess -1.1e-03 (must be <= 0 up to rounding)
  negative controls: cut on phi>0 lowers the force in 19 cases, constant 1 instead of 7 fails in 30 of 30
CLAIM 5: PASS  exact gain formula and the inequalities of Lemmas 5 to 10 on random axial masks [numerical test, the proof is written]
CLAIM 1: PASS  ingredients 2 to 5 of the main theorem pass and the comparison sum of 1/(n log n) exceeds its lower bound [the theorem itself, R_ax < R at arbitrarily large contrasts, is NOT tested here, it rests on proof.md]
[setup value] full solution 104
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-31T12:14:49

Done.
