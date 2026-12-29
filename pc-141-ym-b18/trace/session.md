# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-141. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T01:14:50 to 2026-12-29T02:54:49.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-29T01:14:50

[Instruction text removed. It starts the work on PC-141 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T01:14:53

````
command:
cd /WORK/PC-8100028; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-8100028 | head -40
````

### TOOL RESULT  2026-12-29T01:14:54

````
Tue Dec 29 01:14:53 UTC 2026
.:
total 140
drwxrwxr-x    6 user user  4096 Dec 29 01:14 .
drwxrwxr-x 1283 user user 57344 Dec 29 01:14 ..
-rw-rw-r--    1 user user 15311 Dec 29 00:59 notes_plan_review.md
-rw-rw-r--    1 user user  8258 Dec 29 00:59 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 29 00:59 dl
drwxrwxr-x    2 user user  4096 Dec 29 00:59 input
drwxrwxr-x    2 user user  4096 Dec 29 00:59 out
-rw-rw-r--    1 user user  7341 Dec 29 00:59 notes_plan.md
-rw-rw-r--    1 user user  2945 Dec 29 00:59 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 00:59 probe

input:
total 72
drwxrwxr-x 2 user user  4096 Dec 29 00:59 .
drwxrwxr-x 6 user user  4096 Dec 29 01:14 ..
-rw-rw-r-- 1 user user     2 Dec 29 00:59 accepted_results.json
-rw-rw-r-- 1 user user  2964 Dec 29 00:59 problem.json
-rw-rw-r-- 1 user user  4624 Dec 29 00:59 related_index.md
-rw-rw-r-- 1 user user 47666 Dec 29 00:59 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 29 00:59 .
drwxrwxr-x 6 user user 4096 Dec 29 01:14 ..
   142   2650  15311 notes_plan_review.md
    84   1470   8258 notes_statement.md
    76   1309   7341 notes_plan.md
    32    483   2945 notes_literature.md
     0      1      2 input/accepted_results.json
    11    310   2964 input/problem.json
    10    618   4624 input/related_index.md
    53   5218  47666 input/related_issues.json
   565  14458 103660 total
0 issue(s) name PC-8100028
````

### TOOL CALL Bash  2026-12-29T01:14:54

````
command:
cd /WORK/PC-8100028; cat notes_plan.md | head -150; ls [agent-state path redacted] | head
````

### TOOL RESULT  2026-12-29T01:14:54

````
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-141 and look for YM-B18 in the titles. Several people post on this collection every day.

## Main target
This replaces both readers' versions. It is cleaner, stronger and avoids their hard step.

3D compact U(1), weight exp(b sum_p cos theta_p), free finite box Lambda, rectangle C with integer sides R,T >= 1 in Lambda. K = K(b) = artanh(e^{-b}).
K_c is the critical coupling of the 3D Ising model (defined by m* > 0), b_c = -log tanh K_c = 1.5228 (numerical K_c = 0.22165).
1. For every 0 < b < b_c: 0 <= <cos theta_C> <= exp(-tau(K) RT) <= exp(-[2 (K-K_c)^2/K] RT), tau the 3D Ising +/- interface tension.
   Prefactor 1, c = 0, R_1 = 1, uniform in Lambda. With the rigorous K_c <= K1 = 0.25273101 the fully explicit version is exp(-[2 (K-K1)^2/K] RT) for b < 1.3964.
2. The bound is uniform in the coupling kappa >= 0 of an added charge-4 Higgs field. b_c is optimal for this: at kappa = infinity and b > b_c there is a perimeter lower bound.
3. Charge-2 loops have tension at least 2 tau. Groups in U(n) containing the scalars: defining loops <= n (or 2n) times the bound at b = n beta (or 2n beta).

## Plain words
In a lattice model of electromagnetism in three dimensions, the force between two opposite charges does not fall off with distance, and the strength of this force is the string tension.
We show that this tension is at least the cost per area of a wall between up and down regions in the ordinary 3D Ising magnet, and we give a one-line formula for it.
This gives a simple usable number at strong and middle coupling, where the general proof only gives an extremely small one, and it turns every bound on the Ising wall into a bound on confinement.

## Why it counts for the block
The block asks to sharpen the string-tension bound. #8703 stops at b = 0.480 and needs a perimeter constant 1.27. #7343 has c = 0 up to 0.0424. #7432 works at large b only.
Here c = 0, R_1 = 1 and no prefactor up to 1.5228. At b = 1 the bound is 0.140 (0.092 with K1). The 2D comparison is already negative there.

## Routes
1. Free U(1) box to Z4 closed 2-forms on a slab T^2 x [0,N]: done (Ginibre, quoted in arXiv:2611.38488 eq. (2.1)).
2. Duality to two Ising models with + top and bottom: done.
3. Chessboard estimate in the two lateral directions, prefactor 1: done, short proof in the brief (method: arXiv:math-ph/0610025 Section 5.3).
4. Full seam = Z^{+-}/Z^{++}: done, exact.
5. Lateral boundary and L to infinity at fixed N: routine.
6. d tau/dK >= 2 m*^2: known (Lebowitz-Pfister, as Theorem 8.2 of arXiv:2509.02850), reproved in the brief.
7. m*^2 >= 1-(K_c/K)^2: known (arXiv:1502.03050 Theorem 2.1). K_c <= K1: known (infrared bound).
8. Uniformity in kappa: done. Optimality at b_c: proof outlined, bookkeeping open (Lebowitz inequality near the wall, exponential decay of the ball magnetisation).
9. Charge 2 and U(n): routine.
The readers' hard step (flux weights of the gauge torus for Z4) is gone, because the slab ensemble 
[... 3340 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:54

````
command:
cd /WORK/PC-8100028; head -150 notes_statement.md; echo ------; head -120 notes_literature.md
````

### TOOL RESULT  2026-12-29T01:14:54

````
# Brief for the worker, block YM-B18

## Setting
- 3D compact U(1), weight exp(b sum_p cos theta_p), each plaquette once. Lambda is a finite box, free boundary, product Haar measure on links.
- C is a coordinate rectangle R x T, integer sides >= 1, spanned by the flat plaquette set S, |S| = RT. W_b(C) = <cos theta_C>.
- Dual coupling K(b) = artanh(e^{-b}). Equivalent: tanh K = e^{-b}, e^{-2K} = tanh(b/2). K decreases in b.
- Ising: weight exp(K sum_<xy> s_x s_y), each bond once. m*(K) = <s_0>^+. K_c = inf{K : m*(K) > 0}. Numerical value 0.2216546 (not rigorous).
  Rigorous: K_c <= K1 = 0.2527310098586630 (half the lattice Green integral, infrared bound).
- b_c = -log tanh K_c = 1.52283 (numerical K_c). b1 = -log tanh K1 = 1.396408 (rigorous). b_c > b1.

## Main theorem
A. For all 0 < b < b_c, all Lambda, all C in Lambda, R,T >= 1:
   0 <= W_b(C) <= exp(-tau(K) RT) <= exp(-s(b) RT), s(b) = 2 (K - K_c)^2 / K > 0, K = K(b),
   where tau is the 3D Ising +/- interface tension per unit area (normalised as -log(Z^{+-}/Z^{++})/area).
   No prefactor, no perimeter term, R_1 = 1. s decreases in K_c, so K_c may be replaced by K1 (range b < b1, all constants rigorous).
   For small b also s2(b) = log coth(b/2) - b (2D Onsager tension), use max(s, s2). Crossing at b = 0.7051 (K_c) or 0.7592 (K1).
B. (charge-4 Higgs) The same bound holds, uniformly in kappa in [0, infinity], with kappa sum_links cos(4 theta_l + phi_x - phi_y) added.
   It is sharp: for b > b_c the kappa = infinity model (Z4 Wilson) has a perimeter lower bound, so no tension bound uniform in kappa exists beyond b_c.
C. Charge 2 loops: W^{(2)} <= exp(-2 tau RT) for b < b_c.
D. U(n) and every closed G in U(n) containing the scalars, weight exp(beta sum Re Tr U_p): |<Tr U_C>| <= n W_{n beta}(C), so area law for n beta < b_c.
   (Statement of Tomar Prop. 9.1 has 2n and 2n beta. His proof gives n and n beta on the way. Reprove it or use 2n.)

## Proof of A
Step 1. Closed-form ensemble on a slab (replaces the gauge torus, no sum over flux sectors).
 X = T^2_{L1,L2} x [0,N], L1, L2 even and large, N large, Lambda inside X, S inside the plane x3 = j, 0 < j < N.
 G = {F in C^2(X; Z4) : dF = 0}, Haar measure times exp(b sum_p cos(pi F_p/2)). Observable cos((pi/2) F(S)).
 Claim: W_b(C) <= <cos((pi/2)F(S))>_G.
 Proof. For link fields on Lambda, F = dA is Haar on closed U(1) forms on Lambda. Closed U(1) forms on X restrict onto exactly these
 (a box is contractible, and A extends by zero). A surjective homomorphism maps Haar to Haar. So W_b(C) is the U(1) closed-form ensemble on X
 with coupling b on Lambda and 0 elsewhere. Ginibre (cos-type couplings, U(1)^cells) says that raising any coupling of cos(m.F) raises <cos(B.F)>.
 Raise b to its value on all of X, and add h cos((dF)_c) and h cos(4F_p), h to infinity. The limit is Haar on the finite group G (all Hessians equal by translation).
Step 2. Duality. Fourier weights of exp(b cos) on Z4: cosh^2(b/2) (1, t, t^2, t), t = tanh(b/2).
 The annihilator of G is the image of the boundary map from 3-chains, which is injective on X with heights 0 outside.
 So <..>_G = Z(seam on S)/Z for Z4 spins on T^2 x {1..N}, fixed to 0 below and above. The weight (1,t,t^2,t) is a product:
 spins (s1,s2) = two Ising models at K, + boundary at bottom and top. The seam replaces s_x.s_y on the bond over p in S by s_x.R s_y, R(s1,s2) = (-s2,s1).
Step 3. Chessboard. <prod_{p in S} d_p> <= <prod_{all p} d_p>^{RT/(L1 L2)}, d_p = exp(K(s_x.R s_y - s_x.s_y)) > 0.
 d_p is a real function of the spins in one column, so lattice reflections in x1, x2 through bond mid-planes only move it.
 The crossing weight exp(K s s') is reflection positive. The + boundary acts inside columns.
 1D lemma for even L (first in x1, then in x2): F(f_1..f_L) multilinear, translation invariant, |F(f)|^2 <= F(left half doubled) F(right half doubled).
 Put ||f|| = F(f..f)^{1/L} (positive here since f > 0). Among assignments from the normalised f_i maximise |F| = M >= 1, choose the maximiser wit
[... 7209 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:56

````
command:
cd /WORK/PC-8100028; cat notes_plan_review.md; ls -la probe dl; cat input/related_index.md
````

### TOOL RESULT  2026-12-29T01:14:56

````
[setup line removed]

Short reading of the verdict: Part 1 is true as written and its proof closes. I could not break any step and I found no earlier source that states it.
What does not survive is part of the sales pitch. [remark on odds removed].

## Most serious objection

The result is a short composition of classical steps, and the two features the plan uses to stand above the earlier posts are not real advances.

1. "Prefactor 1, c = 0, R_1 = 1" is automatic for this model. It needs no Ising input at all.
   The free-box loop increases with the box (Ginibre, stated as Theorem 2.1(b),(c) of arXiv:2611.38488), so W_Lambda(C) <= W_infinity(C).
   The infinite-volume Wilson state is reflection positive through site planes and through bond mid-planes. Cauchy-Schwarz gives
   W(R1+R2, T)^2 <= W(2 R1, T) W(2 R2, T) for R1, R2 both integer or both half-integer. So f(R) = -log W(R,T) is midpoint concave on the integers with f(0) = 0,
   hence f(R)/R is non-increasing, and the same holds in T. Result: W_Lambda(R,T) <= exp(-alpha RT) for all R,T >= 1 and all free boxes, with alpha the true string tension.
   So any asymptotic area law (Tomar's, or #8703's with its perimeter constant 1.27) upgrades at once to c = 0, R_1 = 1, prefactor 1, at the same sigma.
   This is the standard chessboard fact for lattice gauge theories (Osterwalder-Seiler, Seiler's monograph. I did not open them, the derivation above is mine and takes five lines).
   The checker of #7343 already wrote "c=0 alone is not a structural advance". A strict checker will say the same here, with more force.
   Consequence: the "Why it counts" paragraph of the plan (comparison with 1.27 and with c = 0 up to 0.0424) should be deleted. The only content is the number: alpha_U(1)(b) >= tau_Ising(K(b)) >= 2(K-K_c)^2/K.

2. That number is "Ginibre + Z4 = two Ising + Lebowitz-Pfister + Duminil-Copin-Tassion". Each link is in the literature in almost the needed form.
   - arXiv:2509.02850 Theorem 9.1 (credited to Lebowitz-Pfister): 3D Z2 gauge model, area law for every beta < beta_c, tension equal to the dual Ising surface tension. Theorem 8.2 there: d tau/d beta >= 2 J M^2.
   - arXiv:2402.06374 (NOT in the prior-work file): 3D compact U(1) with a charge-Q Higgs field. Eq. (9) and Appendix A: Z_{Z4}(K) = Z_{Z2}(K/2)^2 exactly,
     "equivalent to two decoupled Ising gauge models", transition of the Z4 gauge model at K_{Z4} = 2 K_{Z2} = 0.761413292(12) in their normalisation exp(2K Re Pi), which is b_c = 1.52283.
     Their phase diagram has the deconfinement line starting at [J = infinity, K_{Z_Q}]. So the physics of Part 2 (charge-4 Higgs, threshold exactly at b_c, sharp at kappa = infinity) is already described there.
   - The only new glue is the observation that the charge-1 Z4 loop is a seam that rotates the pair of Ising copies, plus chessboard and the gluing identity Z^{+-}/Z^{++}.
   A checker who names Lebowitz-Pfister and arXiv:2402.06374 can write "composition of known steps" exactly as for #8703. The difference to #8703 is that no shorter known route covers 0.88 < b < 1.52
   (slicing to the 2D XY model cannot pass the 2D transition near b = 1.12). That difference is what the B rests on.

3. The gain is on the easy side of the problem. The block is about every coupling and the hard regime is large b. The method stops at b_c = 1.5228 by its nature.
   The bound is also far from sharp: it vanishes quadratically at b_c while the true tension stays positive there (the plan's own Monte Carlo gives -log(W22)/4 = 0.47 at b = 1.3 against a bound 0.024).

## Check of the statement (what I recomputed)

Own code: code/chk.py, code/chk3.py, code/chk4.py. Logs in runs/. I did not look at the scripts of the test (none are in this folder).

- K(b) = artanh(e^{-b}) and e^{-2K} = tanh(b/2): agree to 1e-16.
- Lattice Green integral: int_0^inf e^{-3t} I_0(t)^3 dt = 0.5
[... 16768 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:58

````
command:
cd /WORK/PC-8100028; cat input/problem.json; echo; python3 -I /TOOLS/list_issues.py PC-141 | cut -c1-220 | grep -n -i -E "B18|string|area law|confin|issue\(s\)" | head -30; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 --version
````

### TOOL RESULT  2026-12-29T01:15:00

````
{
 "no": 8100028,
 "id": "PC-8100028",
 "title": "YM-B18: 3D U(1) Wilson-action confinement at every coupling",
 "type": "block of a collection",
 "field": "Yang-Mills",
 "status": "open",
 "parent": "PC-141",
 "block": "YM-B18",
 "statement": "site_difficulty: research problem / verification of claimed proof\n\nstatement: For compact $U(1)$ on the three-dimensional Wilson lattice, prove that there is an absolute $c$ such that for every $b>0$ there are $\\sigma(b)>0$ and $R_1(b)$ with $\\langle\\cos\\theta_{C_{R,T}}\\rangle_{\\Lambda,b}\\le\\exp[-\\sigma(b)RT+c(R+T)]$ whenever $\\min(R,T)\\ge R_1(b)$, for coordinate rectangles, uniformly in free finite boxes containing the loop.\n\nopen: Tomar (arXiv:2611.38488v1, Theorem 1.2; corrected Zenodo doi:10.5281/zenodo.23749879) claims this estimate. The formalization companion (doi:10.5281/zenodo.24628711) reports Lean checks and documents errors, gaps and missing hypotheses in the original version. Independent verification of the proof, encodings and physical correspondence is open.\n\ncontributions_wanted: [\"Reproduce the formal checks or sharpen the string-tension bound\"]\n\nsetting: [[\"Dimension\", \"3\"], [\"Group\", \"$U(1)$\"], [\"Action\", \"Wilson\"], [\"Observable\", \"Rectangular Wilson loops\"], [\"Coupling\", \"Every $b>0$\"], [\"Geometry and state\", \"Free finite boxes, uniformly in the box\"], [\"Spacing and limits\", \"Fixed spacing\"]]\n\ndepends_on: [\"YM-A1\", \"YM-A2\"]\n\nrefs: [{\"title\": \"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling\", \"venue\": \"arXiv:2611.38488v1\", \"year\": 2026, \"url\": \"https://arxiv.org/pdf/2611.38488v1\"}, {\"title\": \"Lean formalization of the 3D Wilson U(1) area law\", \"venue\": \"Author GitHub repository\", \"year\": 2026, \"url\": \"https://github.com/tejasvi/u1-wilson-area-law-lean\"}, {\"title\": \"A Lean 4 formalization of the area law for three-dimensional U(1) lattice gauge theory with the Wilson action\", \"venue\": \"Companion preprint, Zenodo DOI 10.5281/zenodo.23480809\", \"year\": 2026, \"url\": \"https://www.mefyi.com/papers/u1-wilson-area-law-lean/u1-wilson-area-law-lean.pdf\"}, {\"title\": \"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling\", \"venue\": \"Zenodo corrected version 4, doi:10.5281/zenodo.23749879\", \"year\": 2026, \"url\": \"https://zenodo.org/records/23749879\"}, {\"title\": \"A Lean 4 formalization of the area law for three-dimensional U(1) lattice gauge theory with the Wilson action\", \"venue\": \"Zenodo version 5 of the companion preprint (concept DOI 10.5281/zenodo.23480809), doi:10.5281/zenodo.24628711\", \"year\": 2026, \"url\": \"https://zenodo.org/records/24628711\"}]",
 [setup line removed]
}
158:  [PC-141] Solution (YM-C2): 3D SU(2) perimeter gain to beta_W^(5/16), Haar TV prefactor 29/20, and fractional-q conditional area law to rho=1/19 (partial result)
201:50 issue(s) name PC-141
2.3.4 1.16.3 1.14.0 1.4.1
Python 3.12.9
````

### TOOL CALL Bash  2026-12-29T01:15:08

````
command:
cd /WORK/PC-8100028; mkdir -p out/src out/runs; date -u; P=/TOOLS/read_paper.py; python3 -I $P 2611.38488 | head -60; python3 -I $P 2509.02850 --grep "Pfister" | cut -c1-400 | head -30; python3 -I $P 2402.06374 --grep "Z_4|decoupled" | cut -c1-300 | head
````

### TOOL RESULT  2026-12-29T01:15:09

````
Tue Dec 29 01:15:09 UTC 2026
cache file: /PAPERS/2611.38488.txt (7468 lines)
# Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling

arXiv:2611.38488 (fetched 2026-12-28)

## Abstract

We prove that three-dimensional U(1) lattice gauge theory with the Wilson action confines static charges at every coupling: rectangular Wilson loops obey an area law, uniformly in the finite box, with an explicit lower bound on the string tension at weak coupling. For the Villain action, confinement at every coupling is the theorem of Göpfert and Mack; for the Wilson action the question had remained open. The Wilson weight is a mixture of Villain weights, so Ginibre's inequality bounds the Wilson loop by an average of Villain loops at a coupling larger by a fixed factor, in which a sparse random set of plaquettes is frozen at angle zero; after this set is regularized, the multiscale analysis of Göpfert and Mack, made uniform in it, and a Peierls estimate give the area law. As corollaries, the area law holds at every coupling for all closed subgroups of U(n) containing the scalars, also with a Higgs field blind to the centre of U(n), and for the Georgi--Glashow model at infinite Higgs coupling.

Full text source: arxiv html

section headings:
   11: # Area law for three-dimensional U(1) lattice gauge theory with the
   19: ###### Abstract
   39: ## 1 Introduction
   41: ### 1.1 The model and the main result
   51: ###### Definition 1.1 (Wilson and Villain measures and the Wilson loop) .
   95: ###### Theorem 1.2 (Main theorem) .
  130: ###### Corollary 1.3 (Groups containing the scalars, with or without Higgs fields blind to the centre of U($n$)) .
  141: ###### Corollary 1.4 (Georgi–Glashow model at infinite Higgs coupling) .
  149: ### 1.2 Background
  181: ### 1.3 Strategy
  289: ### 1.4 Conventions
  305: ## 2 From the Wilson action to a diluted Villain model
  311: ##### Complexes and fields.
  329: ##### Ginibre’s inequality.
  343: ### 2.1 Monotonicity
  345: ###### Theorem 2.1 (Monotonicity for the Wilson action) .
  357: ###### Proof.
  367: ### 2.2 The Hartman–Watson mixture and the annealed coupling field
  369: ###### Lemma 2.2 (Hartman–Watson mixture) .
  381: ###### Proof.
  393: ###### Lemma 2.3 .
  406: ###### Proof.
  421: ##### The annealed coupling field.
  431: ###### Lemma 2.4 (Annealed coupling field) .
  445: ###### Proof.
  475: ###### Theorem 2.5 (Comparison with diluted Villain loops) .
  484: ###### Proof.
  496: ### 2.3 The density of frozen plaquettes
  507: ###### Lemma 2.6 .
  538: ###### Proof.
  553: ### 2.4 The dual representation and the frozen limit
  562: ###### Lemma 2.7 (Dual representation) .
  571: ###### Proof.
  593: ###### Lemma 2.8 .
  608: ###### Proof.
  620: ### 2.5 One box with insulating walls
  628: ###### Proposition 2.9 .
  636: ###### Proof.
  649: ##### Slit graphs.
  675: ##### Coarse and fine.
  695: ###### Proposition 2.10 (Frozen plaquettes as insulating walls) .
  702: ###### Proof.
  714: ###### Definition 2.11 (Min-cut area) .
  720: ## 3 The regularization: construction and main properties
  726: ### 3.1 Scales, the box, the grid
  728: ###### Definition 3.1 (Scales and units) .
  738: ###### Definition 3.2 (The box $\Lambda^{\circ}$) .
  742: ###### Lemma 3.3 .
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 84, in main
    print("%5d: %s" % (i, l))
BrokenPipeError: [Errno 32] Broken pipe
   62: More explicitly: the existing proof by Lebowitz and Pfister [ 71 ] of Wilson loop area-law confinement at
 1048: A key result of Lebowitz-Pfister [ 71 ] (proved through Lebowitz inequalities [ 69 , 70 ] and other auxiliary statements cited there) is that $\tau(\beta)>0$ holds over precisely the model’s low temperature regime, as defined by symmetry breaking, or equivalently stated the coexistence of two differ
 1075: The ar
[... 602 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-29T01:15:09

````
query:
Fröhlich 1979 "Confinement in Z_n lattice gauge theories implies confinement in SU(n) lattice Higgs theories" Physics Letters B 83 three-dimensional U(n)

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:15:10

````
query:
Grosse Lang Nicolai equivalence Z4 and Z2×Z2 lattice gauge theories

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:15:11

````
query:
Lebowitz Pfister 1981 "Surface tension and phase coexistence" Ising inequality area law gauge model three dimensions U(1) string tension

mode:
standard
````

### TOOL RESULT  2026-12-29T01:15:15

````
Web search results for query: "Fröhlich 1979 "Confinement in Z_n lattice gauge theories implies confinement in SU(n) lattice Higgs theories" Physics Letters B 83 three-dimensional U(n)"

Links: [{"title":"Confinement in Zn lattice gauge theories implies confinement in SU(n) lattice Higgs theories","url":"https://scilit.com/publications/d611fd32d3c818e33430f7636f91c0b7"},{"title":"Center group dominance in quark confinement","url":"https://arxiv.org/pdf/2106.14416"},{"title":"Phase Diagrams of Lattice Gauge Theories with Higgs Fields","url":"https://inspirehep.net/literature/132906"},{"title":"The Confinement Problem in Lattice Gauge Theory","url":"https://arxiv.org/pdf/hep-lat/0301023"},{"title":"Confinement in SU(NN) Lattice Gauge Theories","url":"https://inspirehep.net/literature/8495"},{"title":"On the Higgs-Confinement Complementarity","url":"https://ar5iv.arxiv.org/html/1506.00862"},{"title":"bib-pubdb1.desy.de","url":"https://bib-pubdb1.desy.de/record/396809/files/7912021.pdf"},{"title":"Separation-of-charge confinement and the Higgs transition in SU(3) gauge Higgs theory","url":"https://arxiv.org/pdf/2310.01354"},{"title":"What symmetry is actually broken in the Higgs phase of a gauge-Higgs theory?","url":"https://ar5iv.arxiv.org/html/1805.00985"},{"title":"A probabilistic mechanism for quark confinement","url":"https://arxiv.org/pdf/2006.16229"}]

The search turned up the paper's bibliographic record and several papers that cite it, but no full text or abstract for the 1979 article itself.

- **Publication record:** Scilit lists the paper as published in Physics Letters B, volume 83, issue 2, pages 195–198, dated May 1979, with DOI 10.1016/0370-2693(79)90684-1 (Published by Elsevier in Physics Letters B).
- **Main result as described by later authors:** A 2021 arXiv paper on center group dominance says Fröhlich's argument shows that the confinement result holds for closed loops. It states that confinement in Z_N lattice gauge theories implies confinement in SU(N) lattice Higgs theories, and that the argument extends the center-group dominance to an arbitrary closed loop composed of any number of loops.
- **Reference listings:** A 2020 arXiv paper on a probabilistic mechanism for quark confinement cites the work in its bibliography (Confinement in Z_n lattice gauge theories implies confinement in SU(n) lattice Higgs theories. Phys. Lett. B, 83 no. 2, 195–198.).
- **Not confirmed:** None of the results mention three-dimensional U(n) gauge theory, so I could not verify that part of your query. The related 1979 Fradkin–Shenker paper on lattice gauge theories with Higgs fields appears in the results, but it is a separate work.


````

### TOOL RESULT  2026-12-29T01:15:15

````
Web search results for query: "Grosse Lang Nicolai equivalence Z4 and Z2×Z2 lattice gauge theories"

Links: [{"title":"Deconfinement transitions in three-dimensional compact lattice Abelian Higgs models with multiple-charge scalar fields","url":"https://arxiv.org/pdf/2402.06374"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/0708.4129"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0903.4881"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/1011.4209"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1405.7890"},{"title":"Unconstrained Variables and Equivalence Relations for Lattice Gauge Theories","url":"https://arxiv.org/pdf/1011.4209"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2305.02400v1"},{"title":"Supersymmetry restoration in lattice formulations of 2D $\\mathcal{N}=(2,2)$ WZ model based on the Nicolai map","url":"https://arxiv.org/pdf/1011.0788"},{"title":"Lattice Gauge Theories and Spin Models","url":"https://arxiv.org/pdf/1604.00315"},{"title":"Mean Field Approaches to Lattice Gauge Theories: A Review","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11941648/"}]

The search didn't turn up the paper you're looking for, a work by Grosse, Lang and Nicolai on equivalence between Z4 and Z2×Z2 lattice gauge theories. The closest hit is an appendix in a 2024 paper on three-dimensional Abelian Higgs models. Its title is Relation between the Z4 and Z2 gauge models, which covers the Z4 case but not Z2×Z2 specifically. I didn't find the Grosse–Lang–Nicolai paper itself, so I can't confirm its results.

Other results were related but not on target:
- A 2011 paper by Stam Nicolis on unconstrained variables and equivalence relations for compact-group lattice gauge theories. It is by a different Nicolis and isn't the Grosse–Lang–Nicolai work.
- A 2023 paper on Z2 gauge theories with several copies of matter fields, which includes Z2×Z2×Z2 families. It is about a different setup.
- A 2007 paper by Damgaard and Matsuura on the equivalence between the link approach and orbifolding in supersymmetric lattice theories. It is not about Z4 or Z2×Z2 gauge groups.

To find the original paper, I'd suggest searching arXiv or INSPIRE-HEP for the authors' names together with "Z_4" or "orbifold" and "Nicolai map", since Nicolai-map work on lattice supersymmetry is their likely area.


````

### TOOL RESULT  2026-12-29T01:15:15

````
Web search results for query: "Lebowitz Pfister 1981 "Surface tension and phase coexistence" Ising inequality area law gauge model three dimensions U(1) string tension"

Links: [{"title":"Repository logo","url":"https://infoscience.epfl.ch/handle/20.500.14299/31855"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/entities/publication/[id]/statistics"},{"title":"jll.pub 233","url":"https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_233.pdf"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/0911.5232"},{"title":"infoscience.epfl.ch","url":"https://infoscience.epfl.ch/record/129794"},{"title":"Interface Free Energy or Surface Tension:","url":"https://ar5iv.labs.arxiv.org/html/0911.5232"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/BF01877515"},{"title":"www.unige.ch","url":"https://www.unige.ch/math/folks/velenik/thesis/these.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/0911.5232"},{"title":"Geometric analysis of Ising models, Part III","url":"https://arxiv.org/pdf/2509.02850"}]

The search confirmed the bibliographic details of the paper but did not return its content or anything on gauge models.

- **Publication:** Lebowitz and Pfister's "Surface tension and phase coexistence" appeared in Physical Review Letters, volume 46, issue 15, pages 1031-1033, in 1981. The DOI is 10.1103/PhysRevLett.46.1031.
- **Main result:** A 2025 paper on Ising models says the Lebowitz-Pfister result shows that the surface tension is positive exactly in the low-temperature regime where two translation-invariant states coexist. That source also cites a bound on the surface tension in terms of the magnetization (Lebowitz-Pfister [71], proved through Lebowitz inequalities).
- **Context:** A later Bricmont, Kuroda and Lebowitz paper notes that the ground states, and therefore the phases, are related by a symmetry of the Hamiltonian in the models where positive surface tension has been proven.
- **Not found:** Nothing in these results addresses the area law, gauge models, or U(1) string tension. Those topics would need a separate search, and I'd expect them to be treated in different literature rather than this 1981 paper.


````

### TOOL CALL Bash  2026-12-29T01:15:20

````
command:
cd /WORK/PC-8100028/dl; mkdir -p jll; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -s -A "$UA" https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/ | head -5; curl -s -A "$UA" "https://cmsr.rutgers.edu/people-cmsr/lebowitz" -o jll/index.html; for n in $(seq 185 214); do curl -s -A "$UA" -m 40 -o jll/$n.pdf https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_$n.pdf; done; which pdftotext; cd jll; for f in *.pdf; do pdftotext -l 1 $f - 2>/dev/null | tr '\n' ' ' | cut -c1-130 | sed "s/^/$f /"; echo; done
````

### TOOL CALL WebFetch  2026-12-29T01:15:21

````
url:
https://inspirehep.net/api/literature/145898?fields=titles,abstracts,documents,dois,urls,report_numbers

prompt:
Return all title, abstract, documents, urls, report numbers verbatim.
````

### TOOL CALL WebFetch  2026-12-29T01:15:22

````
url:
https://inspirehep.net/api/literature?q=a%20Grosse%20and%20a%20Lang%20and%20date%201981&fields=titles,abstracts,documents,urls,arxiv_eprints&size=10

prompt:
List all titles, abstracts, document urls verbatim.
````

### TOOL RESULT  2026-12-29T01:15:52

````
<!DOCTYPE html>
<html lang="en-gb" dir="ltr">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
````

### TOOL RESULT  2026-12-29T01:15:58

````
**Titles:**
- "Equivalence of the $Z$(4) and $Z$(2) X $Z$(2) Lattice Gauge Theories"
- "EQUIVALENCE OF THE Z(4) AND Z(2) x Z(2) LATTICE GAUGE THEORIES"

**Abstract (Elsevier):** The full abstract exceeds the 125-character quote limit, so I've quoted the opening and paraphrased the rest. The abstract begins "We prove the equivalence of the Z 4 and Z 2 × Z 2 lattice gauge theories in any dimension" and goes on to discuss some consequences of this result.

**Document URLs:** The record has no document files. It contains only these API links:
- https://inspirehep.net/api/literature/155673?format=bibtex
- https://inspirehep.net/api/literature/155673?format=latex-eu
- https://inspirehep.net/api/literature/155673?format=latex-us
- https://inspirehep.net/api/literature/155673?format=json
- https://inspirehep.net/api/literature/155673?format=json-expanded
- https://inspirehep.net/api/literature/155673?format=cv
- https://inspirehep.net/api/literature/?q=refersto%3Arecid%3A155673
````

### TOOL RESULT  2026-12-29T01:16:07

````
**Title**
"CONFINEMENT IN Z(N) LATTICE GAUGE THEORIES IMPLIES CONFINEMENT IN SU(N) LATTICE HIGGS THEORIES"

**Abstract**
The full abstract is longer than the 125-character quote limit, so it is given as excerpts with summary text between them:
- It opens by defining the setting: "Let G be an arbitrary compact Lie group with center Z ( G )."
- The main result concerns static quarks "transforming under a nontrivial representation of Z ( G ) are confined" in a pure Z(G) lattice gauge theory. The paper proves they are then also confined in lattice Higgs theories with gauge group G (including pure Yang-Mills), with Higgs scalars trivial on the center and coupling g = const g'.
- Consequences: "Permanent confinement of “fractionally charged” quarks" follows for any two-dimensional lattice gauge theory and for three-dimensional U(n) theories.

**Documents (references)**
1. G. Mack, on confinement of static quarks in two-dimensional lattice gauge theories (Commun. Math. Phys., forthcoming)
2. G. Mack and V.B. Petkova, comparison of Z₂ and SU(2) lattice gauge theories (preprint, Hamburg, 1978)
3. D. Brydges, J. Fröhlich, and E. Seiler, on diamagnetic and critical properties of Higgs lattice gauge theories (Nucl. Phys. B, forthcoming)
4. J. Fröhlich, on generalized nonlinear σ-models and Yang-Mills theory (Bielefeld Symposium proceedings, 1978)
5. M. Dubois-Violette and Y. Georgelin, on gauge theory in terms of projector-valued fields (preprint, Orsay, 1978)
6. H. Eichenherr, Ph.D. thesis (Heidelberg, 1978)
7. K. Wilson, Phys. Rev. D 10 (1974) 2445
8. J. Ginibre, Commun. Math. Phys. 16 (1970) 310
9. A. Messager, S. Miracle-Sole, and C. Pfister, Commun. Math. Phys. 58 (1978) 19
10. O. McBryan and T. Spencer, Commun. Math. Phys. 53 (1977) 299
11. J. Glimm and A. Jaffe, Phys. Lett. B 66 (1977) 67

References 7 through 11 link to INSPIRE records (IDs 89145, 121229, 4314, 4282), with reference 7 labeled "A D'Adda" in the source.

**URLs**
- Bibtex: https://inspirehep.net/api/literature/145898?format=bibtex
- LaTeX (EU): https://inspirehep.net/api/literature/145898?format=latex-eu
- LaTeX (US): https://inspirehep.net/api/literature/145898?format=latex-us
- JSON: https://inspirehep.net/api/literature/145898?format=json
- JSON expanded: https://inspirehep.net/api/literature/145898?format=json-expanded
- CV: https://inspirehep.net/api/literature/145898?format=cv
- Citations: https://inspirehep.net/api/literature/?q=refersto%3Arecid%3A145898

**Report numbers and identifiers**
The record has no arXiv or other report number. Its identifiers are:
- INSPIRE control number: 145898
- DOI: 10.1016/0370-2693(79)90684-1
- ADS: 1979PhLB...83..195F
- SPIRES: SPIRES-640573
- TeX key: Frohlich:1979fa

**Other details:** Author J. Frohlich (IHES, Bures-sur-Yvette). Published in Phys. Lett. B 83 (1979), pages 195–198. Citation count: 28.
````

### TOOL CALL Bash  2026-12-29T01:16:12

````
command:
cd /WORK/PC-8100028/dl/jll; which pdftotext mutool qpdf gs; ls -la | head -8; file *.pdf | awk -F: '{print $2}' | cut -c1-40 | sort | uniq -c; python3 -I -c "
import importlib
for m in ['fitz','pypdf','PyPDF2','pdfminer']:
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,'no')"; /TOOLS/python3 -I -c "
import importlib
for m in ['fitz','pypdf','PyPDF2','pdfminer','pypdfium2']:
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,'no')"
````

### TOOL RESULT  2026-12-29T01:16:12

````
/usr/bin/gs
total 752
drwxrwxr-x 2 user user  4096 Dec 29 01:15 .
drwxrwxr-x 3 user user  4096 Dec 29 01:15 ..
-rw-rw-r-- 1 user user 22973 Dec 29 01:15 185.pdf
-rw-rw-r-- 1 user user 22973 Dec 29 01:15 186.pdf
-rw-rw-r-- 1 user user 22973 Dec 29 01:15 187.pdf
-rw-rw-r-- 1 user user 22973 Dec 29 01:15 188.pdf
-rw-rw-r-- 1 user user 22973 Dec 29 01:15 189.pdf
     30  HTML document, Unicode text, UTF-8 text
fitz no
pypdf no
PyPDF2 no
pdfminer no
fitz no
pypdf no
PyPDF2 no
pdfminer no
pypdfium2 no
````

### TOOL CALL Bash  2026-12-29T01:16:17

````
command:
cd /WORK/PC-8100028/dl/jll; UA="Mozilla/5.0 (compatible; generic-research-client)"; B=https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications; (for u in jll.pub_233.pdf jll.pub_100.pdf jll.pub_200.pdf jll.pub_195.pdf; do curl -s -L -A "$UA" -m 20 -o t_$u -w "$u %{http_code} %{size_download} %{content_type}\n" $B/$u & done; wait); grep -o 'jll[^"]*pdf' index.html | head; grep -o 'href="[^"]*public[^"]*"' index.html | sort -u | head; gs --version
````

### TOOL CALL WebSearch  2026-12-29T01:16:18

````
query:
Lebowitz publications list cmsr.rutgers.edu "Surface Tension and Phase Coexistence" "On the Surface Tension of Lattice Systems" Bricmont Pfister jll.pub pdf

mode:
standard
````

### TOOL RESULT  2026-12-29T01:16:18

````
jll.pub_195.pdf 404 22973 text/html; charset=utf-8
jll.pub_100.pdf 404 22973 text/html; charset=utf-8
jll.pub_200.pdf 404 22973 text/html; charset=utf-8
jll.pub_233.pdf 404 22973 text/html; charset=utf-8
href="/research-cmsr/publications-cmsr"
9.55.0
````

### TOOL RESULT  2026-12-29T01:16:24

````
Web search results for query: "Lebowitz publications list cmsr.rutgers.edu "Surface Tension and Phase Coexistence" "On the Surface Tension of Lattice Systems" Bricmont Pfister jll.pub pdf"

Links: [{"title":"Repository logo","url":"https://infoscience.epfl.ch/handle/20.500.14299/31855"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/entities/publication/[id]/statistics"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/handle/20.500.14299/31847"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/entities/publication/[id]/statistics"},{"title":"On the Statistical Mechanics and Surface Tensions of Binary Mixtures","url":"https://arxiv.org/pdf/cond-mat/0502026"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/handle/20.500.14299/31848"},{"title":"On the Surface Tensions of Binary Mixtures","url":"https://arxiv.org/pdf/cond-mat/0502058"},{"title":"jll.pub 175","url":"https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_175.pdf"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/items/[id]?ln=en"},{"title":"jll.pub 233","url":"https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_233.pdf"}]

The search turned up several candidate papers matching your title fragments, but none of the results shows the exact "On the Surface Tension of Lattice Systems" Rutgers PDF.

- **"Surface tension and phase coexistence" (1981):** An EPFL record lists this as a Physical Review Letters paper by Lebowitz and Pfister, vol. 46, pp. 1031–1033 (DOI 10.1103/PhysRevLett.46.1031). Surface tension and phase coexistence, Lebowitz, Joel L. and Pfister, Charles-Edouard, 1981, Physical Review Letters.
- **"On the surface tensions of lattice systems":** A reference list in an arXiv paper cites this as Bricmont, Lebowitz and Pfister, Ann. N.Y. Acad. Sci. 337 (1980), 214. I did not find a Rutgers PDF for it.
- **Rutgers PDF jll.pub_175:** This is a Bricmont, Lebowitz and Pfister paper on analyticity of spatially inhomogeneous Gibbs states for the 3D Ising and Widom-Rowlinson models, with surface tension analyticity as a result. It is likely the Comm. Math. Phys. 1979 Part III paper, though the PDF itself does not state that.
- **Rutgers PDF jll.pub_233:** This is "Surface Tension and Phase Coexistence for General Lattice Systems" by Bricmont, Kuroda and Lebowitz, J. Stat. Phys. 33 (1983). It is the closest Rutgers match to your title fragment, and it concerns positivity of surface tension between coexisting phases in general lattice systems.

I did not verify the Rutgers listing page itself, so the exact publication-list entries are unconfirmed.


````

### TOOL CALL WebFetch  2026-12-29T01:16:27

````
url:
https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_200.pdf

prompt:
Give the title, authors, journal, year of this paper.
````

### TOOL CALL WebFetch  2026-12-29T01:16:28

````
url:
https://infoscience.epfl.ch/handle/20.500.14299/31855

prompt:
Title, abstract, any PDF link.
````

### TOOL RESULT  2026-12-29T01:16:28

````
The server returned HTTP 404 Not Found.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL WebFetch  2026-12-29T01:16:29

````
url:
https://bib-pubdb1.desy.de/record/396809/files/7912021.pdf

prompt:
Title, authors, and what is said about 3-dimensional U(1), Z_n, confinement, string tension comparisons.
````

### TOOL CALL WebSearch  2026-12-29T01:16:30

````
query:
Wilson loop string tension U(1) lattice gauge theory three dimensions lower bound "surface tension" Ising model Z(2) Z(4) Ginibre inequality comparison explicit

mode:
extended
````

### TOOL RESULT  2026-12-29T01:16:31

````
The web page content you provided is empty, so I can't identify a title or authors, or find anything about 3D U(1), Z_n, confinement, or string tension comparisons.

Please paste the article text and I'll summarize those points, using quotation marks for any exact wording and keeping quotes under 125 characters.
````

### TOOL RESULT  2026-12-29T01:16:32

````
**Title:** Surface tension and phase coexistence

**Abstract:** The page doesn't include the abstract.

**PDF link:** None is listed. The page offers a DOI link (https://doi.org/10.1103/PhysRevLett.46.1031) and an Infoscience handle (https://infoscience.epfl.ch/handle/20.500.14299/31855). The DOI may lead to the publisher's version, and the handle may lead to the repository record.
````

### TOOL RESULT  2026-12-29T01:16:37

````
Web search results for query: "Wilson loop string tension U(1) lattice gauge theory three dimensions lower bound "surface tension" Ising model Z(2) Z(4) Ginibre inequality comparison explicit"

Links: [{"title":"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/pdf/2611.38488"},{"title":"[2611.38488] Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/abs/2611.38488"},{"title":"Abelian lattice gauge theories in three dimensions Inaugural dissertation at","url":"http://wiese.itp.unibe.ch/theses/mariani_phd.pdf"},{"title":"On the spectrum and string tension of U(1) lattice gauge theory in 2+1 dimensions","url":"https://arxiv.org/pdf/1811.06280"},{"title":"Effective string description of the interquark potential in the 3D U(1) lattice gauge theory","url":"https://arxiv.org/pdf/1410.7436"},{"title":"A different kind of continuum limit for the three-dimensional U(1) gauge theory","url":"https://link.springer.com/article/10.1007/JHEP12(2026)061"},{"title":"A different kind of continuum limit for the three-dimensional U(1) gauge theory","url":"https://arxiv.org/html/2608.27976v1"},{"title":"Wilson loops in Ising lattice gauge theory Sourav Chatterjee Sourav Chatterjee","url":"https://souravchatterjee.su.domains/beam-isingym-trans.pdf"},{"title":"On the rigid string contribution to the interquark potential","url":"https://arxiv.org/pdf/1410.7433"}]

The search turned up a recent paper that matches the core of your query, but nothing on the Ginibre-inequality comparison with Z(2) or Z(4) models.

- **Main hit:** A recent arXiv preprint (2611.38488) proves that 3D U(1) lattice gauge theory with the Wilson action confines static charges at every coupling. It gives an explicit lower bound on the string tension at weak coupling, uniform in the finite box. For the Villain action, confinement at every coupling is the theorem of Göpfert and Mack; for the Wilson action the question had remained open. The paper's proof goes through comparison with Villain loops, and it notes that the Wilson loop is nondecreasing in β, which extends the resulting bound to all β.
- **Ising connection:** Chatterjee's slides on Wilson loops in Ising lattice gauge theory cite a known lower bound on Wilson loop expectations due to Seiler, with an upper bound due to Simon and Yaffe. They also say that when d = 3 and G = U(1), a lower bound was shown in the source, though the extracted text cuts off before the details. The slides do not appear to address Z(4) or Ginibre comparisons.
- **Surface-tension interpretation:** A thesis on 3D abelian lattice gauge theories describes the string tension as the interface tension for the global Z symmetry across the Wilson loop. That is a useful bridge to the Ising/Z(N) picture, but it is a physical interpretation rather than a proven comparison.
- **Numerical context:** Work on the 3D U(1) theory reports that Lattice Monte Carlo computations show that the string tension saturates the semi-classical lower bound, which is consistent with the rigorous bound but does not establish a comparison with discrete Z(N) models.

I did not find an explicit comparison of the U(1) string tension with Z(2) or Z(4) Ising-type models via Ginibre inequalities. If you need that, a targeted search on the Ginibre inequality for lattice gauge or Z(N) spin models would be the next step, or you could read the full text of 2611.38488 for its comparison section.


````

### TOOL CALL Bash  2026-12-29T01:19:33

````
command:
cd /WORK/PC-8100028; cat > notes.md <<'E'
# notes (session start 2026-12-29 01:14 UTC)
- Lit: Froehlich 1979 abstract (INSPIRE 145898): Z(G) confinement => G Higgs confinement, 3D U(n). Grosse-Lang-Nicolai (INSPIRE 155673) abstract: Z4 = Z2xZ2 any dimension. Lebowitz-Pfister 1981 not openable.
- NEW ROUTE (replaces Z4): integer heights dual, phi=h-1/2=s*a, Ising signs with J=1/2 log w(a-a')/w(a+a') >= kappa(b)=1/2 log(I0/I1) (log-concavity).
  Z01/Z00 = average over a of Z+-_J/Z++_J <= Ising ratio at kappa. Beats Z4: I1/I0<tanh(b/2). Chessboard = Schatten-Hoelder for A_i=T^.5 f_i T^.5.
E
cat > probe/new1.py <<'E'
import mpmath as mp, numpy as np, itertools
from scipy.special import iv
mp.mp.dps=30
Kc=mp.mpf('0.2216546'); K1=mp.mpf('0.2527310098586630')
kap=lambda b: mp.log(mp.besseli(0,b)/mp.besseli(1,b))/2
print('b*',mp.findroot(lambda b:kap(b)-Kc,1.7),'b1',mp.findroot(lambda b:kap(b)-K1,1.5),'2D',mp.findroot(lambda b:kap(b)-mp.log(1+mp.sqrt(2))/2,0.9))
for b in [.1,.3,.5,.7,.88,1,1.2,1.3,1.4,1.5,1.6,1.7]:
    k=kap(b);z=mp.atanh(mp.exp(-b));s=lambda K,c:2*(K-c)**2/K if K>c else mp.nan
    print(b,*[mp.nstr(v,6) for v in (k,z,s(k,Kc),s(k,K1),s(z,Kc),s(z,K1),2*k-mp.log(mp.coth(k)),2*z-mp.log(mp.coth(z)))])
# slab tests: LxM torus x N, heights cut |h|<=H. transfer in x3 direction
def slab(L1,L2,N,b,H,seam=(),j=1):
    sites=[(i,k) for i in range(L1) for k in range(L2)];n=len(sites);idx={s:i for i,s in enumerate(sites)}
    vals=np.arange(-H,H+2);m=len(vals) # symmetric about 1/2
    w=lambda d: iv(np.abs(d),b)/iv(0,b)
    lat=np.ones((m,)*n)
    for (i,k) in sites:
        for (p,q,L) in (((i+1)%L1,k,L1),(i,(k+1)%L2,L2)):
            sh1=[1]*n;sh1[idx[i,k]]=m;sh2=[1]*n;sh2[idx[p,q]]=m
            if idx[p,q]!=idx[i,k]: lat=lat*w(vals.reshape(sh1)-vals.reshape(sh2))
    def vert(v,sm):
        for a in range(n):
            M=w(vals[:,None]-vals[None,:]+(1 if a in sm else 0))
            v=np.moveaxis(np.tensordot(M,v,axes=(1,a)),0,a)
        return v
    def ends(sm):
        v=np.ones((m,)*n)
        for a in range(n):
            sh=[1]*n;sh[a]=m; v=v*w(vals+(1 if a in sm else 0)).reshape(sh)
        return v
    v=ends(())            # bottom 0
    for z in range(1,N+1):
        v=v*lat
        if z<N: v=vert(v,[idx[s] for s in seam] if z==j else [])
    return float((v*ends(())).sum()), float((v*w(vals-1).reshape([m]+[1]*(n-1))).sum()) if False else None
def Zends(L1,L2,N,b,H,top):  # top height value
    sites=L1*L2
    return None
def ising(L1,L2,N,K,top):
    n=L1*L2;S=np.array(list(itertools.product((1,-1),repeat=n)));E=np.zeros(len(S))
    for i in range(L1):
        for k in range(L2):
            a=i*L2+k
            for q in (((i+1)%L1)*L2+k,i*L2+(k+1)%L2):
                if q!=a:E+=S[:,a]*S[:,q]
    lat=np.exp(K*E);T=np.exp(K*(S@S.T));v=np.exp(K*S.sum(1))
    for z in range(1,N+1):
        v=v*lat
        if z<N:v=T@v
    return (v*np.exp(top*K*S.sum(1))).sum()
bad=0;c=0
for (L1,L2,N,H) in ((2,2,2,5),(2,2,3,5),(3,1,2,6),(3,2,2,3)):
  for b in (.3,.8,1.3,1.7,2.5,4.):
    n=L1*L2;S=[(i,k) for i in range(L1) for k in range(L2)]
    Z=slab(L1,L2,N,b,H)[0];full=slab(L1,L2,N,b,H,S)[0]/Z
    k=float(kap(b));R=ising(L1,L2,N,k,-1)/ising(L1,L2,N,k,1)
    kz=np.arctanh(np.exp(-b));Rz=(ising(L1,L2,N,kz,-1)/ising(L1,L2,N,kz,1))
    worst=0
    for r in range(1,n):
        for A in itertools.combinations(S,r):
            if n==6 and hash(A)%4: continue
            c+=1;x=slab(L1,L2,N,b,H,A)[0]/Z/full**(r/n);worst=max(worst,x);bad+=x>1+1e-9
    bad+=full>R*(1+1e-9)
    print((L1,L2,N),b,'U1 full %.5g Ising(kappa) %.5g Z4 %.5g chess worst %.5f'%(full,R,Rz,worst))
print('cases',c,'bad',bad)
E
time timeout 300 python3 -I probe/new1.py
````

### TOOL CALL WebSearch  2026-12-29T01:19:34

````
query:
integer-valued height function absolute value Ising random couplings interface step free energy lower bound Ising surface tension U(1) lattice gauge Wilson loop area law Bessel I_1/I_0

mode:
extended
````

### TOOL CALL WebSearch  2026-12-29T01:19:34

````
query:
XY model exponential decay "I_1" "I_0" height function dual Ising percolation comparison critical temperature lower bound absolute value FKG Lis van Engelenburg Lammers

mode:
standard
````

### TOOL RESULT  2026-12-29T01:19:36

````
b* 1.70037917079775758976727658235 b1 1.52902513278097114224014082078 2D 0.911658856602529159119669763416
0.1 1.49849 1.49828 2.17594 2.07131 2.17553 2.0709 2.89702 2.89657
0.3 0.954133 0.95229 1.12463 1.03123 1.12115 1.0278 1.60939 1.60458
0.5 0.708378 0.703415 0.66885 0.586167 0.659903 0.577513 0.921899 0.906829
0.7 0.554063 0.544764 0.398854 0.327764 0.383283 0.313101 0.422071 0.389527
0.88 0.455329 0.441374 0.239842 0.180291 0.218756 0.161252 0.0579728 0.00274851
1 0.403281 0.385968 0.163599 0.112405 0.139903 0.0919879 -0.153803 -0.228063
1.2 0.333952 0.310832 0.0755239 0.0395076 0.0511703 0.0217209 -0.465091 -0.578335
1.3 0.305629 0.279597 0.0461457 0.0183112 0.0240152 0.00516291 -0.604599 -0.740807
1.4 0.280689 0.251786 0.024832 0.0055694 0.00721177 nan -0.734921 -0.896428
1.5 0.258646 0.226948 0.0105807 0.000270499 0.000246917 nan -0.856963 -1.0461
1.6 0.2391 0.204709 0.00254563 nan nan nan -0.971482 -1.19058
1.7 0.221717 0.184757 3.48623e-8 nan nan nan -1.07912 -1.33049
(2, 2, 2) 0.3 U1 full 0.001458 Ising(kappa) 0.0014581 Z4 0.0014798 chess worst 0.75988
(2, 2, 2) 0.8 U1 full 0.064037 Ising(kappa) 0.064668 Z4 0.071861 chess worst 0.77004
(2, 2, 2) 1.3 U1 full 0.33103 Ising(kappa) 0.37295 Z4 0.46616 chess worst 0.83479
(2, 2, 2) 1.7 U1 full 0.54904 Ising(kappa) 0.70183 Z4 0.83501 chess worst 0.88618
(2, 2, 2) 2.5 U1 full 0.72463 Ising(kappa) 0.94905 Z4 0.99157 chess worst 0.92983
(2, 2, 2) 4.0 U1 full 0.83162 Ising(kappa) 0.9944 Z4 0.99994 chess worst 0.95832
(2, 2, 3) 0.3 U1 full 0.001945 Ising(kappa) 0.001945 Z4 0.001974 chess worst 0.70707
(2, 2, 3) 0.8 U1 full 0.086522 Ising(kappa) 0.087548 Z4 0.097399 chess worst 0.71658
(2, 2, 3) 1.3 U1 full 0.43188 Ising(kappa) 0.50059 Z4 0.61225 chess worst 0.79822
(2, 2, 3) 1.7 U1 full 0.64967 Ising(kappa) 0.84404 Z4 0.93624 chess worst 0.86384
(2, 2, 3) 2.5 U1 full 0.78822 Ising(kappa) 0.98831 Z4 0.99904 chess worst 0.91660
(2, 2, 3) 4.0 U1 full 0.87154 Ising(kappa) 0.99945 Z4 1 chess worst 0.95042
(3, 1, 2) 0.3 U1 full 0.010639 Ising(kappa) 0.010651 Z4 0.010776 chess worst 0.70501
(3, 1, 2) 0.8 U1 full 0.21075 Ising(kappa) 0.2237 Z4 0.24216 chess worst 0.79635
(3, 1, 2) 1.3 U1 full 0.5435 Ising(kappa) 0.67165 Z4 0.74221 chess worst 0.89158
(3, 1, 2) 1.7 U1 full 0.67909 Ising(kappa) 0.87302 Z4 0.93045 chess worst 0.92366
(3, 1, 2) 2.5 U1 full 0.79234 Ising(kappa) 0.97661 Z4 0.99542 chess worst 0.95111
(3, 1, 2) 4.0 U1 full 0.87265 Ising(kappa) 0.99686 Z4 0.99996 chess worst 0.97061
(3, 2, 2) 0.3 U1 full 3.2149e-05 Ising(kappa) 3.2151e-05 Z4 3.2872e-05 chess worst 0.83267
(3, 2, 2) 0.8 U1 full 0.0097468 Ising(kappa) 0.0098715 Z4 0.011625 chess worst 0.83148
(3, 2, 2) 1.3 U1 full 0.145 Ising(kappa) 0.17 Z4 0.25202 chess worst 0.85106
(3, 2, 2) 1.7 U1 full 0.37186 Ising(kappa) 0.53178 Z4 0.73223 chess worst 0.88629
(3, 2, 2) 2.5 U1 full 0.61149 Ising(kappa) 0.91842 Z4 0.987 chess worst 0.92640
(3, 2, 2) 4.0 U1 full 0.75664 Ising(kappa) 0.99141 Z4 0.99991 chess worst 0.95607
cases 336 bad 0

real	0m2.720s
user	0m1.523s
sys	0m1.194s
````

### TOOL RESULT  2026-12-29T01:19:41

````
Web search results for query: "integer-valued height function absolute value Ising random couplings interface step free energy lower bound Ising surface tension U(1) lattice gauge Wilson loop area law Bessel I_1/I_0"

Links: [{"title":"The BKT transition and surface tension differentiability","url":"https://arxiv.org/html/2605.28473"},{"title":"THE BKT TRANSITION AND SURFACE TENSION DIFFERENTIABILITY","url":"https://arxiv.org/pdf/2605.28473"},{"title":"The impact of disorder and non-convex interactions on delocalisation of height functions","url":"https://arxiv.org/pdf/2604.24743"},{"title":"The surface tension near criticality of the 2d-Ising model","url":"https://arxiv.org/pdf/math/0610636"},{"title":"The surface tension near criticality of the 2d-Ising model","url":"https://arxiv.org/html/math/0610636"},{"title":"Surface tension in the dilute Ising model. The Wulff construction.","url":"https://arxiv.org/html/0804.2208"},{"title":"Random-field random surfaces","url":"https://arxiv.org/pdf/2101.02199"},{"title":"Dimers and M-Curves","url":"https://arxiv.org/pdf/2402.08798"},{"title":"Asymptotics of Symmetric Polynomials: A Dynamical Point of view","url":"https://arxiv.org/pdf/2409.04621"}]

The search only partly covers your query. It turned up work on integer-valued height functions and random-coupling Ising surface tension, but nothing on U(1) lattice gauge Wilson loops or a step free energy bound involving I_1/I_0.

- **Height functions and the XY model:** One recent paper describes a duality that maps the two-dimensional XY model to an integer-valued height function on the faces of the square lattice, and links the BKT transition to a corner in the surface tension ([arxiv.org/html/2605.28473](https://arxiv.org/html/2605.28473)). A companion paper on disorder and delocalisation of height functions defines an XY height function using a modified Bessel function, with the identity it relies on holding for all β ≥ 0 ([arxiv.org/pdf/2604.24743](https://arxiv.org/pdf/2604.24743)). This is the closest match to the Bessel-function part of your query.
- **Random-coupling Ising surface tension:** A paper on the dilute Ising model with random ferromagnetic couplings proves convergence in probability of the surface tension and analyses its large deviations. It uses sub-additivity to obtain lower bounds ([arxiv.org/html/0804.2208](https://arxiv.org/html/0804.2208)).
- **Bessel functions in 2D Ising:** A paper on the 2D Ising model near criticality expresses correlations through Bessel functions and derives a surface tension lower bound via sub-additivity ([arxiv.org/pdf/math/0610636](https://arxiv.org/pdf/math/0610636)). It does not appear to treat the random-coupling case or the I_1/I_0 ratio.

The search did not return anything on U(1) lattice gauge theory, Wilson loops, or area laws. A follow-up search on those terms, or on the I_1/I_0 ratio as a step free energy, would be needed to cover the rest of the query.


````

### TOOL RESULT  2026-12-29T01:19:42

````
Web search results for query: "XY model exponential decay "I_1" "I_0" height function dual Ising percolation comparison critical temperature lower bound absolute value FKG Lis van Engelenburg Lammers"

Links: [{"title":"1 Introduction and Main Result","url":"https://link.springer.com/article/10.1007/s00220-022-04550-3"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2301.06905"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.28734"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2110.09465.pdf"},{"title":"1 Introduction and Main Result","url":"https://link.springer.com/10.1007/s00220-022-04550-3"},{"title":"An elementary proof of phase transition","url":"https://ar5iv.labs.arxiv.org/html/2110.09465"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.28473.pdf"},{"title":"Correlation comparisons and critical curves for disordered XY models","url":"https://arxiv.org/pdf/2609.14201"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.28734"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.24743"}]

The search turned up the relevant literature, but nothing that matches every detail in your query. In particular, I found no source that mentions the I_1/I_0 Bessel-function ratio.

- **Elementary proof (van Engelenburg and Lis):** This paper gives a power-law lower bound on the XY two-point function at low temperature using elementary methods, with the dual integer-valued height function as the main tool. Diederik van Engelenburg and Marcin Lis are the authors, at the University of Vienna. Its method rests on a new loop representation of spin correlations, a recent result of Lammers on delocalisation of general integer-valued height functions, and classical correlation inequalities.
- **Absolute-value FKG:** The Springer version of the Communications in Mathematical Physics paper says it shows that the height function possesses the crucial absolute-value-FKG property. A later paper notes that the height function side can be analysed via a percolation representation of the height function using the FKG inequality for the absolute value of the height function.
- **Exponential decay and the Lieb–Rivasseau inequality:** The same Communications in Mathematical Physics paper uses the Lieb–Rivasseau inequality to establish a sharp transition between exponential decay and nonsummability of correlations (similarly to the proof for the Ising model).
- **Correlation-length identity:** A 2023 arXiv preprint (2301.06905) proves that for any fixed inverse temperature β ∈ [0,∞), ξXY(β) = 2ξHeight(β).
- **Critical temperature comparisons:** A 2026 preprint (2609.14201) studies how the critical temperature of the XY model changes with percolation density. Its comparison has a temperature loss that tends to zero with the density loss, uniformly in the volume and in the locations of the two spins.

Your query's specific combination (I_1/I_0 ratios, an explicit exponential-decay comparison with a critical-temperature lower bound) may come from a source I did not reach. I'd check the 2609.14201 and 2605.28473 preprints directly, since they appear closest to the comparison you describe.


````

### TOOL CALL Bash  2026-12-29T01:20:02

````
command:
cd /WORK/PC-8100028; P=/TOOLS/read_paper.py; python3 -I $P 2611.38488 --lines 51-75 | cut -c1-700; echo; python3 -I $P 2611.38488 --lines 329-365 | cut -c1-900; echo ====; python3 -I $P 2611.38488 --grep "Proposition 9.1|contains the scalars|2n" | cut -c1-600 | head -12
````

### TOOL RESULT  2026-12-29T01:20:02

````
51: ###### Definition 1.1 (Wilson and Villain measures and the Wilson loop) .
   52: 
   53: A finite box $\Lambda\subset\mathbb{Z}^{3}$ is a cell complex with vertex set $\Lambda$,
   54: bonds (oriented edges) $e$ and plaquettes $p$ (free boundary conditions
   55: throughout); for $\theta\in(\mathbb{R}/2\pi\mathbb{Z})^{E(\Lambda)}$ and an oriented plaquette
   56: $p$, $\theta_{p}$ is the sum of $\theta_{e}$ around $\partial p$.
   57: 
   58: 1.
   59: 
   60: The Wilson measure at coupling $\beta>0$ (weak coupling means large $\beta$) and the
   61: Villain weight at coupling $\tau>0$ are
   62: 
   63: $\mu^{W}_{\Lambda,\beta}(d\theta)=\frac{1}{Z^{W}_{\Lambda,\beta}}\prod_{p}e^{\beta\cos\theta_{p}}\prod_{e}d\theta_{e},\qquad\tilde{v}_{\tau}(\theta)\propto\sum_{m\in\mathbb{Z}}e^{-\tau(\theta-2\pi m)^{2}/2};$
   64: 
   65: (1.1)
   66: 
   67: the Villain measure $\mu^{V}_{\Lambda,\tau}$ is $\mu^{W}_{\Lambda,\beta}$ with
   68: $e^{\beta\cos\theta_{p}}$ replaced by $\tilde{v}_{\tau}(\theta_{p})$.
   69: 
   70: 2.
   71: 
   72: For a rectangle $C=C_{R,T}$ of sides $R,T\in\mathbb{N}$ in a coordinate plane,
   73: an oriented closed lattice path, $\theta_{C}:=\sum_{e\in C}\theta_{e}$, and the
   74: Wilson loop expectation is $\langle\cos\theta_{C}\rangle^{W}_{\Lambda,\beta}$.
   75: 

  329: ##### Ginibre’s inequality.
  330: 
  331: Let $\mu\propto\exp(\sum_{A}J_{A}\cos(A\cdot\phi))\,d\phi$
  332: on a torus $\mathbb{T}^{m}$, where $A$ runs over a finite family of integer
  333: vectors and $J_{A}\geq 0$. Then for all integer vectors $B,B^{\prime}$
  334: 
  335: $\langle\cos(B\cdot\phi)\rangle_{\mu}\geq 0,\qquad\langle\cos(B\cdot\phi)\cos(B^{\prime}\cdot\phi)\rangle_{\mu}-\langle\cos(B\cdot\phi)\rangle_{\mu}\langle\cos(B^{\prime}\cdot\phi)\rangle_{\mu}\geq 0,$
  336: 
  337: (2.1)
  338: 
  339: by [ Gin70 , Propositions 2 and 3] applied to the torus of [ Gin70 , Example 4] ,
  340: with $S$ the set of functions $\cos(m\cdot\phi)$. In particular,
  341: $\partial\langle\cos(B\cdot\phi)\rangle_{\mu}/\partial J_{A}\geq 0$ for all integer vectors $B$.
  342: 
  343: ### 2.1 Monotonicity
  344: 
  345: ###### Theorem 2.1 (Monotonicity for the Wilson action) .
  346: 
  347: Let $C$ be an integer $1$-cycle supported in a box $\Lambda\subset\mathbb{Z}^{3}$, in the
  348: U(1) Wilson model with free boundary conditions. (a)
  349: $\langle e^{i\theta_{C}}\rangle^{W}_{\Lambda,\beta}=\langle\cos\theta_{C}\rangle^{W}_{\Lambda,\beta}\in[0,1]$.
  350: (b) $\langle\cos\theta_{C}\rangle^{W}_{\Lambda,\beta}$ is nondecreasing in $\beta$, and
  351: nondecreasing in $\Lambda$ under inclusion. (c) Along every increasing sequence
  352: of boxes $\Lambda_{k}$ exhausting $\mathbb{Z}^{3}$ the limit
  353: $\langle\cos\theta_{C}\rangle^{W}_{\beta}:=\lim_{k}\langle\cos\theta_{C}\rangle^{W}_{\Lambda_{k},\beta}$
  354: exists, equals the supremum of $\langle\cos\theta_{C}\rangle^{W}_{\Lambda,\beta}$ over all
  355: boxes $\Lambda$ containing the support of $C$, and is nondecreasing in $\beta$.
  356: 
  357: ###### Proof.
  358: 
  359: (a) and the monotonicity in $\beta$ are ( 2.1 ) with $J_{p}=\beta$,
  360: together with the substitution $\theta\mapsto-\theta$. For the volume monotonicity, let
  361: $\Lambda\subseteq\Lambda^{\prime}$ be boxes. The expectation on
  362: $\Lambda^{\prime}$ with coupling $s\in[0,\beta]$ on the plaquettes not in $\Lambda$ is
  363: nondecreasing in $s$ and equals the one on $\Lambda$ at $s=0$, where the edges
  364: outside $\Lambda$ interact with nothing. (c) follows, since each box lies in
  365: $\Lambda_{k}$ for large $k$.
====
````

### TOOL CALL Bash  2026-12-29T01:20:03

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 1502.03050 --grep "Theorem 2.1|beta_c\^2|sum_\{x,y|J_\{x|H_\{|coupling constants" | cut -c1-500 | head -20; echo =====; python3 -I $P math-ph/0610025 --grep "nfrared bound|Ising" | cut -c1-400 | head -24; echo ====; python3 -I $P 2509.02850 --lines 1025-1060 | cut -c1-900
````

### TOOL RESULT  2026-12-29T01:20:03

````
=====
====
 1025: Since Ising model’s surface tension will be invoked in the discussion which follows, let us briefly recall here some of the known results on this subject.
 1026: 
 1027: ### 8.1. Ising model’s surface tension
 1028: 
 1029: The ferromagnetic Ising model on $\mathbb{Z}^{d}$ with the nearest neighbor interaction $J_{x,y}=J\delta_{\|x-y\|,1}$ at low temperatures has two
 1030: extremal translation invariant states. These can be induced through the two extremal choices of the boundary conditions, one being $\sigma=+1$ other $\sigma=-1$. The surface tension between these two states is defined
 1031: as 4 4
 1032: 4
 1033: 
 1034: The limit in ( 8.12 ) exists irrespectively of the order in which $L,K\to\infty$, as can be seen through standard monotonicity arguments that are enabled by Griffith’s inequalities. :
 1035: 
 1036: $\tau(\beta)=\lim_{L\to\infty}\lim_{K\to\infty}\frac{-1}{(2L)^{d-1}}\ln\left[\frac{Z^{\pm}_{\Lambda_{L,K},\beta}}{Z^{+}_{\Lambda_{L,K},\beta}}\right]$
 1037: 
 1038: (8.12)
 1039: 
 1040: Existence of the limit defining $\tau$ was first proved in [ 1 ] . For $\beta$ at which it is strictly positive:
 1041: 
 1042: $\frac{Z^{\pm}_{\Lambda}(\beta)}{Z^{+}_{\Lambda}(\beta)}\approx e^{-\tau(\beta)\,\text{area}(\Lambda)}$
 1043: 
 1044: (8.13)
 1045: 
 1046: (in a suitable sense) with $\text{area}(\Lambda)=(2L)^{2}$.
 1047: 
 1048: A key result of Lebowitz-Pfister [ 71 ] (proved through Lebowitz inequalities [ 69 , 70 ] and other auxiliary statements cited there) is that $\tau(\beta)>0$ holds over precisely the model’s low temperature regime, as defined by symmetry breaking, or equivalently stated the coexistence of two different translation invariant states.
 1049: More explicitly :
 1050: 
 1051: ###### Theorem 8.2 ( [ 71 , 22 ] ) .
 1052: 
 1053: In the ferromagnetic n.n. Ising model on $\mathbb{Z}^{d}$:
 1054: 
 1055: $\tau(\beta)\leq 2J\beta M(\beta)^{2}\quad\mbox{and}\quad d\,\tau/d\,\beta\geq 2JM(\beta)^{2}\,,$
 1056: 
 1057: (8.14)
 1058: 
 1059: with $M(\beta)=\langle\sigma_{0}\rangle^{+}_{\beta}$ the model’s spontaneous magnetization and the derivative to be interpreted in the weak sense. And by implication
 1060:
````

### TOOL CALL Bash  2026-12-29T01:20:04

````
command:
P=/TOOLS/read_paper.py; for a in 2110.09465 2604.24743 1707.00520; do python3 -I $P $a | sed -n '1,14p' | cut -c1-900; python3 -I $P $a --grep "Ising|infrared|andom coupling" | cut -c1-260 | head -14; echo ======; done
````

### TOOL RESULT  2026-12-29T01:20:14

````
cache file: /PAPERS/2110.09465.txt (1563 lines)
# An elementary proof of phase transition in the planar XY model

arXiv:2110.09465 (fetched 2026-12-29)

## Abstract

Using elementary methods we obtain a power-law lower bound on the two-point function of the planar XY spin model at low temperatures. This was famously first rigorously obtained by Fröhlich and Spencer and establishes a Berezinskii-Kosterlitz-Thouless phase transition in the model. Our argument relies on a new loop representation of spin correlations, a recent result of Lammers on delocalisation of integer-valued height functions, and classical correlation inequalities.

Full text source: arxiv html

section headings:
   11: # An elementary proof of phase transition
   18: ###### Abstract.
======
cache file: /PAPERS/2604.24743.txt (3205 lines)
# The impact of disorder and non-convex interactions on delocalisation of height functions

arXiv:2604.24743 (fetched 2026-12-29)

## Abstract

We study the behaviour of four spins systems (the XY model, the Villain model, the XY height function and the integer-valued Gaussian free field) in the presence of a non-elliptic quenched disorder. In the article [DG25], it was shown that the phase transitions of the XY model (the Berezinskii-Kosterlitz-Thouless phase transition in $d = 2$ and the order/disorder phase transition when $d \geq 3$) persist on the infinite cluster of a supercritical Bernoulli percolation. A first objective of this article is to extend these results to the Villain model.

Our second objective is to analyse, for $d=2$, how the corresponding dual integer-valued height function models behave in the presence of a dual quenched disorder. These dual models are respectively the XY height function and the integer-valued Gaussian free field. Without disorder, these models are known to exhibit a phase transition in two dimensions called the roughening transition [FS81, Lam22b]. We show that this phase transition persists when the quenched disorder is given by enforcing $\varphi(x) = \varphi(y)$ independently with probability $\bar{p} < 1/2$ for neighboring sites $x, y$.

Finally, we apply our methods to integer-valued height functions with annealed Gaussian interactions and prove the existence of a (quantified) rough phase. This includes all potentials of the form $|\nabla h|^p$ for $p \in (0, 2]$, recovering recent results of [OS25].

Full text source: arxiv html
======
cache file: /PAPERS/1707.00520.txt (5624 lines)
# Lectures on the Ising and Potts models on the hypercubic lattice

arXiv:1707.00520 (fetched 2026-12-29)

## Abstract

Phase transitions are a central theme of statistical mechanics, and of probability more generally. Lattice spin models represent a general paradigm for phase transitions in finite dimensions, describing ferromagnets and even some fluids (lattice gases). It has been understood since the 1980s that random geometric representations, such as the random walk and random current representations, are powerful tools to understand spin models. In addition to techniques intrinsic to spin models, such representations provide access to rich ideas from percolation theory. In recent years, for two-dimensional spin models, these ideas have been further combined with ideas from discrete complex analysis. Spectacular results obtained through these connections include the proofs that interfaces of the two-dimensional Ising model have conformally invariant scaling limits given by SLE curves, that the connec

Full text source: arxiv html

section headings:
   11: # Lectures on the Ising and Potts models on the hypercubic lattice
   21: ###### Abstract
======
````

### TOOL CALL Bash  2026-12-29T01:20:18

````
command:
P=/TOOLS/read_paper.py; D=/PAPERS; python3 -I $P 1502.03050 >/dev/null; python3 -I $P math-ph/0610025 > /dev/null; ls $D | grep -E "1502.03050|0610025"; G(){ grep -n -i -E "$2" $D/$1.txt | cut -c1-420 | head -$3; }; G 1502.03050 "Theorem 2\.1|coupling constant|exp\(|ferromagnetic|beta_c\}?\^" 25; echo ====; G math-ph_0610025 "Ising|G_d|long-range order" 30; echo ===; G 2611.38488 "Proposition 9\.1|the scalars|2n" 14; echo ===; G 2110.09465 "Ising|absolute" 12; echo; G 2604.24743 "Ising|absolute" 12; echo ===; G 1707.00520 "nfrared|reflection" 20
````

### TOOL RESULT  2026-12-29T01:20:19

````
1502.03050.txt
math_ph_0610025.txt
11:For the Ising model, we prove finiteness of the susceptibility for $\beta<\beta_c$, and the mean-field lower bound $\langle \sigma_0\rangle_\beta^+\ge \sqrt{(\beta^2-\beta_c^2)/\beta^2}$ for $\beta>\beta_c$. For finite-range models, we also prove that the two-point correlations functions decay exponentially fast in the distance for $\beta<\beta_c$.
55:graph distance. Consider a set of coupling constants $(J_{x,y})_{x,y\in V}$ with
544:###### Theorem 2.1 .
567:The proof of Theorem 2.1 follows
580:In order to prove Theorem 2.1 , we show that
583:$\tilde{\beta_{c}}=\beta_{c}$, and thus Theorem 2.1 . The proof
584:of Theorem 2.1 proceeds in two steps.
1124:Theorem 2.1 hold with $\tilde{\beta_{c}}$ in place of
====
grep: /PAPERS/math-ph_0610025.txt: No such file or directory
===
7:We prove that three-dimensional U(1) lattice gauge theory with the Wilson action confines static charges at every coupling: rectangular Wilson loops obey an area law, uniformly in the finite box, with an explicit lower bound on the string tension at weak coupling. For the Villain action, confinement at every coupling is the theorem of Göpfert and Mack; for the Wilson action the question had remained open. The Wils
30:every coupling for all closed subgroups of U($n$) containing the scalars, also
130:###### Corollary 1.3 (Groups containing the scalars, with or without Higgs fields blind to the centre of U($n$)) .
137:$\min(R,T)\geq R_{1}(2n\beta)$ and every finite box $\Lambda\supseteq C$,
138:$\bigl|\langle\operatorname{Tr}\textstyle\prod_{e\in C}U_{e}\rangle_{G,\beta}\bigr|\leq 2n\exp\bigl(-\sigma(2n\beta)RT+c(R+T)\bigr)$;
165:containing the scalars [ Cha26 ] . Fröhlich’s comparison [ Frö79 ] bounds
168:$2n\beta$ [ Frö79 , (23), (24)] . Thus, through this comparison, an area law at every coupling for these groups
284:Theorem 1.2 , Corollaries 1.3 and 1.4 , Fröhlich’s comparison (Proposition 9.1 ) and all
1455:Both sides of the cut cross about $\rho/(9L_{c})$ disjoint shells around $x$, and in each shell the separator, which by Lemma 5.14 (e) contains all box bonds between the sides it separates, is large by a box Cheeger inequality. We carry this out briefly here, and in full in Section S2.3 . In a box $B=[n_{1}]\times[n_{2}]\times[n_{3}]\subset\mathbb{Z}^{3}$ (shell boxes need not be cubes), with $n:=\max_{i}n_{i}$,
1463:The $2n$ sides $U_{j_{i}}$, $U_{j_{i}}^{\prime}$ (at the respective times) are pairwise disjoint or nested (Lemma 4.27 (b)) and distinct, since the component of a later cut lies in one side of an earlier cut or outside its component. Hence the minimal sides, the leaves , are pairwise disjoint. We show that there are at least $n+1$ of them by adding the cuts in firing order. When a cut $j$ is added, its two sides
1527:We bound the units near $\Delta_{0}$ by the seal count or, through Lemma 4.25 , by comparison with the Phase-1 output. Let $U:=U(\Delta_{0})$, $m:=m(U_{2}(\Delta_{0}))$, $n:=n_{\mathrm{cut}}(U)$ and $i:=|\mathrm{ins}^{1}\cap E(U)|$. A seal bond with an end in a block $q$ lies on one of the six faces of $q$, and by Proposition 4.15 the face shared with $q^{\prime}$ carries at most $121(m_{q}+m_{q^{\prime}})$ of t
1981:(iv) Box faces. By the image representation of the box kernel (proof of Lemma D.2 ) and (L1), $v_{\Lambda^{\prime}}(x,x)-v(0)\leq C\sum_{F}d_{F}(x)^{-1}+3C_{\rm im}/\ell_{D}$, the sum over the faces $F$ of $\Lambda^{\prime}$, $d_{F}(x)$ the layer distance of $x$ from $F$, and the last term from the images other than the $26$ nearest ones, which have a coordinate at distance at least $2n_{\mu}\geq 2\ell_{D}$ from
4341:###### Proposition 9.1 (Fröhlich’s comparison) .
4349:$\Bigl|\Bigl\langle\operatorname{Tr}\prod_{e\in\ell}U_{e}\Bigr\rangle_{G,\beta}\Bigr|\leq 2n\,\langle\cos\theta_{\ell}\rangle^{W}_{X,2n\beta},$
===
53:To be more precise, we introduce a new loop representation for the two-point function in the XY model that can be used to transfer probabilist
[... 5881 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:20:22

````
command:
D=/PAPERS; sed -n '53,75p;540,566p' $D/1502.03050.txt | cut -c1-600; echo ====; sed -n '4335,4400p' $D/2611.38488.txt | cut -c1-900; echo ====; G(){ grep -n -i -E "$2" $D/$1.txt | cut -c1-350 | head -$3; }; G math_ph_0610025 "Ising|G_d|infrared bound" 40
````

### TOOL RESULT  2026-12-29T01:20:22

````
where $\mathrm{d}(\cdot,\cdot)$ is the
graph distance. Consider a set of coupling constants $(J_{x,y})_{x,y\in V}$ with
$J_{x,y}=J_{y,x}\geq 0$ for every $x$ and $y$ in $V$. We assume that the coupling
constants are invariant with respect to some transitively acting group.
More precisely, there exists a group $\Gamma$ of automorphisms acting
transitively on $V$ such that $J_{\gamma(x),\gamma(y)}=J_{x,y}$ for all $\gamma\in\Gamma$. We say that $(J_{x,y})_{x,y\in V}$ is finite-range if there
exists $R>0$ such that $J_{x,y}=0$ whenever $\mathrm{d}(x,y)>R$.

## 1 Bernoulli percolation

### 1.1 The main result

Let $\mathbb{P}_{\beta}$ be the bond percolation measure on $G$ defined as follows: for
$x,y\in V$, $\{x,y\}$ is open with probability $1-e^{-\beta J_{x,y}}$, and
closed with probability $e^{-\beta J_{x,y}}$. We say that $x$ and $y$ are
connected in $S\subset V$ if there exists a sequence of vertices
$(v_{k})_{0\leq k\leq K}$ in $S$ such that $v_{0}=x$, $v_{K}=y$, and $\{v_{k},v_{k+1}\}$
is open for every $0\leq k<K$. We denote this event by
$x\stackrel{{\scriptstyle S}}{{\longleftrightarrow}}y$. For $A\subset V$, we write
$x\stackrel{{\scriptstyle S}}{{\longleftrightarrow}}A$ for the event that $x$ is connected in
$S$ to a vertex in $A$. If $S=V$, we drop it from the notation. Finally, we set
$0\longleftrightarrow\infty$ if $0$ is connected to $\Lambda_{n}^{c}$ for all
Introduce

$\beta_{c}:=\inf\{\beta>0:\langle\sigma_{0}\rangle_{\beta}^{+}>0\}.$

###### Theorem 2.1 .

1.

For $\beta>\beta_{c}$ , $\langle\sigma_{0}\rangle_{\beta}^{+}\geq\sqrt{\frac{\beta^{2}-\beta_{c}^{2}}{\beta^{2}}}$ .

2.

For $\beta<\beta_{c}$ , the susceptibility is finite, i.e.

$\sum_{x\in V}\langle\sigma_{0}\sigma_{x}\rangle_{\beta}^{+}<\infty.$

3.

If $(J_{x,y})_{x,y\in V}$ is finite-range, then for any $\beta<\beta_{c}$ , there exists $c=c(\beta)>0$ such that

$\langle\sigma_{0}\sigma_{x}\rangle_{\beta}^{+}\leq e^{-c\mathrm{d}(0,x)}\hskip 10.00002pt\text{ for all }x\in V.$

This theorem was first proved in [ ABF87 ] for the Ising model on
the $d$-dimensional hypercubic lattice. The proof presented here
improves the constant in the mean-field lower bound, and extends to
general transitive graphs.

====
The central phases are described by a U(1) Wilson model with configuration-dependent couplings
at most $n\beta$ (Section 1.2 ), also in the presence of a Higgs term invariant
under the centre. Since the plaquettes of a finite $2$-complex are attached along
closed edge paths, $U_{p}$ (the ordered product of the links around $p$) and
$\theta_{p}$ are defined. We write $\operatorname{Tr}$ for the trace of $n\times n$ matrices.

###### Proposition 9.1 (Fröhlich’s comparison) .

Let $G\subseteq U(n)$ be a closed subgroup with $\{zI:\lvert z\rvert=1\}\subseteq G$,
$X$ a finite $2$-complex, and
$\mu_{G,\beta}(dU)\propto\prod_{p}\exp(\beta\operatorname{Re}\operatorname{Tr}U_{p})\prod_{e}dU_{e}$, $dU_{e}$ Haar
measure on $G$ (free boundary conditions). For every closed edge path
$\ell$ in $X$,

$\Bigl|\Bigl\langle\operatorname{Tr}\prod_{e\in\ell}U_{e}\Bigr\rangle_{G,\beta}\Bigr|\leq 2n\,\langle\cos\theta_{\ell}\rangle^{W}_{X,2n\beta},$

(9.1)

where the right side is the U(1) Wilson model on the same complex.

###### Proof.

Let $\nu$ be the law on $U(1)^{E(X)}\times G^{E(X)}$ with density proportional to
$\prod_{p}\exp(\beta\operatorname{Re}\operatorname{Tr}(\xi_{p}U_{p}))$, where $\xi_{e}=e^{i\phi_{e}}$ and
$\xi_{p}=e^{i\phi_{p}}$ is the product of the $\xi_{e}^{\pm 1}$ around $p$. Since
$\xi_{e}I\in G$ is central, its image under $(\xi,U)\mapsto\xi U$ is
$\mu_{G,\beta}$, and $\operatorname{Tr}\prod_{e\in\ell}(\xi_{e}U_{e})=e^{i\phi_{\ell}}\operatorname{Tr}\prod_{e\in\ell}U_{e}$.
Given $U$, $\xi$ has the law $\langle\cdot\rangle_{U}$ with density proportional to
$\prod_{p}\exp(\beta\lvert\operatorname{Tr}U_{p}\rvert\cos(\phi_{p}-\psi_{p}))$, where $\psi_{p}:=-\arg\operatorname{Tr}U_{p}$. Hence
$\lvert\langle\operatorname{Tr}\prod_{e\in\ell}U_{e}\rangle_{G
[... 12741 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:20:23

````
command:
D=/PAPERS; sed -n '86,94p;200,215p;228,262p;272,292p' $D/2110.09465.txt | cut -c1-600; echo; sed -n '1062,1080p' $D/2509.02850.txt | cut -c1-600; python3 -I /TOOLS/read_paper.py 2602.00436 | sed -n '1,12p' | cut -c1-1300
````

### TOOL RESULT  2026-12-29T01:20:23

````
We also establish positive association of its absolute value (the absolute-value-FKG property), and recall the delocalisation result of Lammers [ 22 ] .

•

In Section 3 we define a random collection of loops on the graph that carries probabilistic information about both the XY spins and the dual height function.
Although this is a well known object that goes back to the works of Symanzik [ 37 ] , and Brydges, Fröhlich and Spencer [ 9 ] , the formula that relates the two-point function
to the probability of two points being connected by a loop (Lemma 8 ) is new and crucial to our argument.

•
### 2.2. Absolute-value-FKG and dichotomy

In this section, we prove that the height function satisfies the absolute-value-FKG property, which is known to imply the following dichotomy.

Let $\Gamma=(V,E)$ be a translation invariant graph, and let $0$ be a chosen face of $\Gamma$.
Define $B_{n}$ to be the subgraph of $\Gamma$ induced by the vertices in $V$ that lie on at least one face of $\Gamma$ that is contained in the graph ball of radius $n$ on $\Gamma^{\dagger}$.
We introduce this slightly convoluted definition to guarantee the following three properties: $0$ belongs to all $B_{n}$, also $B_{n}\nearrow\Gamma$ as $n\to\infty$, and finally, the weak dual graph of $B_{n}$ (the dual graph with the vertex corresponding to the external face of $B_{n}$ removed) is a subgraph of $\Gamma^{\dagger}$.

###### Theorem 3 .

Consider the setup as above. Then
for every $\beta>0$, exactly one of the following two occurs:

(i)

(localisation) There exists a $C<\infty$ such that uniformly over all $n$ ,
The remainder of this section is devoted to proving the following version of the absolute-value-FKG property.

###### Proposition 4 .

Let $G=(V,E)$ be a finite graph and $U$ the set of its faces. Then for all $\beta>0$, and all $\Psi,\Phi:\mathbb{N}^{U}\to\mathbb{R}_{+}$ increasing functions,

$\mathbb{E}_{G,\beta}[\Psi(|h|)\Phi(|h|)]\geq\mathbb{E}_{G,\beta}[\Psi(|h|)]\mathbb{E}_{G,\beta}[\Phi(|h|)].$

The proposition is easiest to prove for small $\beta$. We extend this to general $\beta$ afterwards.

###### Lemma 5 .

The above holds true for all $\beta\leq 1$.

###### Proof.

We rely on a result of Lammers and Ott [ 23 , Theorem 2.8] , stating that if

$\displaystyle\mathcal{V}_{e}^{\beta}(k-1)-2\mathcal{V}_{e}^{\beta}(k)+\mathcal{V}_{e}^{\beta}(k+1)=-\log\Big(\frac{I_{k-1}(\beta)I_{k+1}(\beta)}{I_{k}(\beta)^{2}}\Big)$

is a nonincreasing function of $k$ on $\{0,1,\ldots\}$, then $\mathbb{P}_{G,\beta}$ is absolute-value-FKG. We define $r_{k}=\tfrac{1}{\beta}\frac{I_{k}(\beta)}{I_{k-1}(\beta)}$,
and need to show that $r_{k}^{2}\leq r_{k-1}r_{k+1}$ for all $k\geq 0$.
The well known recurrence relation

$I_{k-1}(\beta)=\tfrac{2k}{\beta}I_{k}(\beta)+I_{k+1}(\beta)\qquad\text{yields}\qquad r_{k}=(2k+\beta^{2}r_{k+1})^{-1}.$

Hence it is enough to prove that

$(2k+\epsilon_{k+1})(2(k+2)+\epsilon_{k+3})\leq(2(k+1)+\epsilon_{k+2})^{2},$

where $\epsilon_{k}=\beta^{2}r_{k}$. Using the Turán inequality ( 5 ), it follows that $0\leq r_{k+1}\leq r_{k}$, and therefore it is sufficient to establish that

$R_{k}:=(2k+\epsilon_{k+1})(2k+4+\epsilon_{k+1})-(2k+2)^{2}=4(k+1)\epsilon_{k+1}+\epsilon_{k+1}^{2}-4\leq 0.$

At the same time, simply using the definition of $r_{k+1}$ and comparing the Taylor expansions ( 4 ) of $I_{k+1}$ and $I_{k}$ term by term gives $\epsilon_{k+1}\leq\beta^{2}/(2k+2)$. Therefore, when $\beta\leq 1$, we have $R_{k}\leq\epsilon_{k+1}^{2}-2\leq 0$ for all $k\geq 0$, which concludes the proof.
$\sum_{m\in\mathbb{Z}}I_{k-m}(\beta)I_{m-l}(\beta^{\prime})=I_{k-l}(\beta+\beta^{\prime}).$

###### Proof.

This is a classical identity which follows from the fact that $I_{k}(\beta)/e^{\beta}=\mathbb{P}(Z-Z^{\prime}=k)$, where $Z,Z^{\prime}$ are independent Poisson random variables with mean $\beta/2$, and
the fact that a sum of independent Poisson random variables is Poisson.
∎

With this we can prove Proposition 4 .

###### Proof of Proposition 4 .
[... 4391 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:22:08

````
command:
cd /WORK/PC-8100028; cat >> notes.md <<'E'
- 336 float cases ok (probe/new1.py). b*=1.70038 (K_c=.2216546), b1=1.52903 (K1), 2D zero 0.91166. Z4 is the s->infinity cable limit of the same idea, so weaker.
PROOF PLAN (complete): (1) W_free box <= closed-form ensemble on X=T_L1xT_L2x[0,N] (Ginibre on torus U(1)^links x U(1)_flux). (2) dual heights, w=I_n(b), seam -1 on S.
 (3) Schatten-Hoelder in dir 1 then dir 2: Z_S/Z <= (Z_full/Z)^{|S|/L1L2}, any planar S. (4) shift: Z_full=Z^{0,1}. (5) signs about 1/2: J>=kappa, GKS. (6) torus->box cost 4(L1+L2)N kappa, L->inf N fixed.
 (7) pair lemma (p,q duplicates), columns telescope: D'>=2 L1L2 m*^2; DCT m*^2>=1-(Kc/K)^2; s=2(kappa-Kc)^2/kappa. (8) Kc<=K1 infrared. Upper: W>=(I1/I0)^|S| so sigma<=2kappa. 2D: s2=2kappa-log coth kappa.
 U(n): Tomar Prop 9.1 proof gives n, n beta. Obstacle beyond b*: worst case |phi|=1/2; iid gain tiny; all-b needs Goepfert-Mack scale xi.
E
D=/PAPERS; P=/TOOLS/read_paper.py; sed -n '60,75p;596,680p;735,800p' $D/math_ph_0610025.txt | grep -v '^$' | cut -c1-650; for a in 1806.03558 math/0610636; do echo "=== $a"; python3 -I $P $a | sed -n '2,9p' | cut -c1-900; done; grep -n -i -E "tanh|onsager" $D/math_0610636.txt | cut -c1-300 | head -14
````

### TOOL CALL WebSearch  2026-12-29T01:22:09

````
query:
Watson triple integral simple cubic lattice Green function closed form Gamma(1/24) Gamma(5/24) Gamma(7/24) Gamma(11/24) sqrt(6)/(32 pi^3) 1.5163860591

mode:
standard
````

### TOOL RESULT  2026-12-29T01:22:10

````
Lattice : We will take the $d$-dimensional hypercubic lattice $\mathbb{Z}^{d}$ as our underlying graph. This is the graph with vertices at all points in $\mathbb{R}^{d}$ with integer coordinates and edges between any nearest neighbor pair of vertices; i.e., those at Euclidean distance one. We will use $\langle x,y\rangle$ to denote an (unordered) nearest-neighbor pair.
•
Spins : At each $x\in\mathbb{Z}^{d}$ we will consider a spin $S_{x}$, by which we will mean a random variable taking values in a closed subset $\Omega$ of $\mathbb{R}^{\nu}$, for some $\nu\geq 1$. We will use $S_{x}\cdot S_{y}$ to denote a scalar product between $S_{x}$ and $S_{y}$ (Euclidean or otherwise).
•
Spin configurations : For $\Lambda\subset\mathbb{Z}^{d}$, we will refer to $S_{\Lambda}:=(S_{x})_{x\in\Lambda}$ as the spin configuration in $\Lambda$. We will be generically interested in describing the statistical properties of such spin configurations with respect to certain (canonical) measures.
•
Boundary conditions :
To describe the law of $S_{\Lambda}$, we will not be able to ignore that some spins are also outside $\Lambda$. We will refer to the configuration $S_{\Lambda^{\text{\rm c}}}$ of these spins as the boundary condition. The latter will usually be fixed and may often even be considered a parameter of the game. When both $S_{\Lambda}$ and $S_{\Lambda^{\text{\rm c}}}$ are known, we will write
### 3.2 Infrared bound
The principal claim of this section is that the finiteness of the integral in ( 3.6 ) is sufficient for the existence of a symmetry-breaking phase transition in many spin systems of the kind ( 3.1 ). The reason is the connection of the above random walk to the Gaussian free field ( 2.16 ) (GFF) with $\cmss P(x,y):=J_{xy}$. Indeed, consider the field in a square box $\Lambda$ with, say, zero boundary condition. It turns out that
$\text{Cov}_{\Lambda}(\phi_{x},\phi_{y})=\sum_{n\geq 0}\cmss P_{x}(X_{n}=y,\,\tau_{\Lambda^{\text{\rm c}}}=y)=\colon G_{\Lambda}(x,y)$
(3.12)
where $\tau_{\Lambda^{\text{\rm c}}}$ is the first exit time of the walk from $\Lambda$ and $G_{\Lambda}$ denotes the so called Green’s function in $\Lambda$. In particular, we have
${\text{\rm Var}}_{\Lambda}(\phi_{0})=G_{\Lambda}(0,0)$
(3.13)
which, as we will see, tends to the integral ( 3.6 ) as $\Lambda\uparrow\mathbb{Z}^{d}$. Since $E_{\Lambda}(\phi_{0})=0$ due to our choice of the boundary condition, we conclude
$(\phi_{0})\colon\Lambda\subset\mathbb{Z}^{d}\bigr\}$ $(X_{n})$ $\bigl\{\text{Law$ $ is tight iff $ $ is transient}$
(3.14)
Physicists actually prefer to think of this in terms of symmetry breaking: Formally, the Hamiltonian of the GFF is invariant under the transformation $\phi_{x}\to\phi_{x}+c$, i.e., the model possesses a global spin-translation symmetry. The symmetry group is not compact and so, to define the model even in finite volume, the symmetry needs to be broken by boundary conditions. The existence of a limit law for $\phi_{0}$ can be interpreted as the survival of the symmetry breaking in the thermodynamic limit — while non-existence means that the invariance is restored in this limit.
Our goal is to show that qualitatively the same conclusions hold also for the $O(n)$-spin system. Explicitly, we will prove:
###### Theorem 3.1
Let $(J_{xy})$ be one of the 3 interactions above. Then:
$O(n)$ $(J_{xy})$ $\begin{aligned} &\text{Global rotation symmetry}\\
&\text{of $ $-model is broken}\\
&\text{at low temperatures}\end{aligned}\qquad\Longleftrightarrow\qquad\begin{aligned} &\text{Random walk driven}\\
&\text{by $ $ is transient}\end{aligned}$
We begin with the proof of the implication $\Longleftarrow$. The principal tool will be our next theorem which, for technical reasons, is formulated for torus boundary conditions:
###### Theorem 3.2 (Infrared bound)
Let $L$ be an even integer and consider the model ( 3.1 ) on torus $\mathbb{T}_{L}$ with Gibbs measure $\mu_{L,\beta}$. Suppose $(J_{xy})$ is one of the three interactions above and let
$c_{L,\
[... 8940 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-29T01:22:10

````
query:
"string tension" "Ising" lower bound compact U(1) lattice gauge theory integer height "random cluster" OR "Edwards-Sokal" absolute value decomposition Wilson loop 2026 arXiv

mode:
extended
````

### TOOL RESULT  2026-12-29T01:22:17

````
Web search results for query: ""string tension" "Ising" lower bound compact U(1) lattice gauge theory integer height "random cluster" OR "Edwards-Sokal" absolute value decomposition Wilson loop 2026 arXiv"

Links: [{"title":"U(1) lattice gauge theory and string roughening on a triangular Rydberg array","url":"https://arxiv.org/html/2602.06123"},{"title":"U(1) lattice gauge theory and string roughening on a triangular Rydberg array","url":"https://arxiv.org/pdf/2602.06123"},{"title":"On the spectrum and string tension of U(1) lattice gauge theory in 2+1 dimensions","url":"https://arxiv.org/pdf/1811.06280"},{"title":"A different kind of continuum limit for the three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/2608.27976"},{"title":"A different kind of continuum limit for the three-dimensional U(1) gauge theory","url":"https://arxiv.org/html/2608.27976v1"},{"title":"[2608.27976] A different kind of continuum limit for the three-dimensional U(1) gauge theory","url":"https://arxiv.org/abs/2608.27976"},{"title":"Tensor network study of confining flux tubes and effective strings in (2+1)D compact U(1) gauge theory","url":"https://arxiv.org/pdf/2612.16889"},{"title":"Static quark potential and string tension for compact U(1) in (2+1) dimensions","url":"https://arxiv.org/pdf/hep-lat/0208047"},{"title":"A short proof of confinement in three-dimensional lattice gauge theories with a central U(1)","url":"https://arxiv.org/pdf/2602.00436"}]

The search did not turn up the specific paper you described. No result combines an Ising-model lower bound on compact U(1) string tension with a random-cluster or Edwards-Sokal decomposition or a Wilson-loop argument. The closest hit is a short 2026 proof of confinement, which cites an earlier rigorous result on string tension positivity.

- **Rigorous lower bound (closest match):** A 2026 note on 3D Wilson lattice gauge theory with a central U(1) factor reviews prior work. It says Göpfert and Mack showed string tension is positive for all couplings in a Villain-type formulation, which gives an area law and at least linear growth of the quark–antiquark potential Göpfert and Mack [3] proved positivity of the string tension for all couplings in a Villain-type formulation. This is the most relevant source for a lower bound, though it does not use an Ising mapping.
- **Recent string-tension numerics:** A 2026 paper on a modified action for 3D compact U(1) reports that the string tension in lattice units decreases with increasing β along its line of constant physics. It does not address rigorous bounds.
- **Tensor-network study:** A Lattice 2026 proceeding on (2+1)D compact U(1) uses matrix product states in a dual formulation and reports that the results for the confining potential and for the transverse profile of the confining flux tube show remarkable agreement with effective string theory predictions.
- **Older bounds:** A 2002 Monte Carlo study of (2+1)D compact U(1) extracted the static potential and string tension on anisotropic lattices, and it observed evidence of scaling in the string tension over a range of β values.

The 2026 search returned no Ising, random-cluster, or Edwards-Sokal results. A follow-up search on the arXiv listing for Göpfert and Mack's Villain-formulation positivity paper, or on "Edwards-Sokal representation U(1) gauge string tension bound," would be the next step.


````

### TOOL RESULT  2026-12-29T01:22:20

````
Web search results for query: "Watson triple integral simple cubic lattice Green function closed form Gamma(1/24) Gamma(5/24) Gamma(7/24) Gamma(11/24) sqrt(6)/(32 pi^3) 1.5163860591"

Links: [{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC431006"},{"title":"mathworld.wolfram.com","url":"https://mathworld.wolfram.com/WatsonsTripleIntegrals.html"},{"title":"Lattice Green functions in all dimensions","url":"https://arxiv.org/pdf/1004.1435"},{"title":"Dyadic Resolvent Representations of Self-Adjoint Operators: Propagator Expansions, Spectral Measures, and Zeta Functions","url":"https://arxiv.org/pdf/2607.21278"},{"title":"Effective Field Theory of Nucleon-Nucleon Scattering on Large Discrete Lattices","url":"https://arxiv.org/pdf/nucl-th/0509094"},{"title":"On the evaluation of generalized Watson integrals","url":"https://www.ams.org/journals/proc/2005-133-01/S0002-9939-04-07447-7"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1004.1435"},{"title":"70+ years of the Watson integrals","url":"https://portal.mardi4nfdi.de/wiki/Publication:658450"},{"title":"Exact Evaluation of The Resistance in an Infinite Face- Centered Cubic Network","url":"https://arxiv.org/pdf/1210.4725"},{"title":"Critical temperature of non-interacting Bose gases on disordered lattices","url":"https://arxiv.org/pdf/0810.0482"}]

The search supports the constant in your query. It is the simple cubic lattice Green function at z = 1, which equals Watson's integral in the normalization where the integrand is 1/(1 − (1/3)(cos u cos v + cos v cos w + cos w cos u)).

- **Value and closed form:** The Guttmann arXiv review gives the simple cubic value as about 1.516386 and writes it as (√3 − 1)/(32π³) times [Γ(1/24)Γ(11/24)]², which is a different-looking form. Its later text, which is also the source for the Glasser–Zucker simplification, gives √6/(96π³) [Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24)]². Your form, √6/(32π³) times the Gamma product, is cited directly in a Watson-function appendix that gives W(1) = √6/(32π³) Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24) ≃ 1.516386.
- **Normalization check:** MathWorld's Watson triple integral I₁, which has the 1/π³ prefactor, is √6/(96π³) Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24) with a value of 0.505462019.... Your constant is three times that, which matches 1.516386 ÷ 3 ≈ 0.505462. The 2026 dyadic-resolvent paper also gives the return Green function at the band edge z = 6 as half Watson's integral, √6/(192π³) Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24) = 0.2527310, which is consistent with the same normalization.
- **Discrepancy I could not resolve:** The Guttmann source's squared-product form and MathWorld's unsquared √6/(96π³) form cannot both be correct with the same Gamma product. A rough numerical estimate of the unsquared product gives roughly 0.52, consistent with 0.505, so the unsquared version looks right. The squared version would be far too large. This may be a typesetting or notation issue in the source, and I did not verify the exact form against Glasser–Zucker or Borwein–Zucker.
- **Background:** A new closed form expression for Watson's result on the simple cubic lattice is given in terms of gamma functions in Glasser and Zucker's paper, and Watson originally gave the result via the square of a complete elliptic integral in 1939.


````

### TOOL CALL Bash  2026-12-29T01:22:36

````
command:
D=/PAPERS; grep -n -E "\(3\.1\)|\(2\.1\)|\(2\.2\)|\(3\.4\)|\(3\.6\)" $D/math_ph_0610025.txt | head; sed -n '473,540p' $D/math_ph_0610025.txt | grep -v '^$' | cut -c1-420 | head -40; sed -n '680,700p' $D/math_ph_0610025.txt | cut -c1-300; for f in $D/*.txt; do grep -l -i "onsager" $f; done | head -40 | xargs grep -n -i -E "(surface|interface|line) tension.{0,200}(tanh|coth)|ln ?\\\\?tanh|log\\\\? ?\\\\tanh" | cut -c1-330 | head
````

### TOOL CALL WebSearch  2026-12-29T01:22:36

````
query:
Onsager exact interface tension two-dimensional Ising model square lattice axis direction "2K" "ln tanh" formula sigma = 2J - kT ln coth(J/kT) arXiv

mode:
standard
````

### TOOL CALL WebFetch  2026-12-29T01:22:37

````
url:
https://mathworld.wolfram.com/WatsonsTripleIntegrals.html

prompt:
Give the definition and closed form of I_3 (the one with 3 - cos u - cos v - cos w) and its numerical value.
````

### TOOL RESULT  2026-12-29T01:22:45

````
78:(2.1)
89:(2.2)
481:(3.1)
520:(3.4)
546:(3.6)
The goal of this section is to elucidate the significance of the infrared bound — postponing its proof and connection with reflection positivity until Section 5 — and the use thereof in the proofs of symmetry breaking via the mechanism of spin-wave condensation . The presence, and absence, of symmetry breaking in the $O(n)$-model with certain non-negative two-body interactions will be linked to recurrence vs tran
### 3.1 Random walk connections
Consider the model with the Hamiltonian
$H=-\frac{1}{2}\sum_{x,y}J_{xy}\,S_{x}\cdot S_{y}$
(3.1)
where the spins $S_{x}$ are a priori independent and distributed according to a measure $\mu_{0}$ which is supported in a compact set $\Omega\subset\mathbb{R}^{\nu}$. Assume that the interaction constants satisfy the following requirements:
(I1)
$J_{xx}=0$ and $J_{x,y}=J_{0,y-x}$
(I2)
$\sum_{x}|J_{0,x}|<\infty$ and $\sum_{x}J_{0,x}=1$
i.e., the coupling constants are translation invariant, absolutely summable and, for convenience, normalized to have unit strength. We will actually always restrict our attention to the following specific examples:
•
Nearest-neighbor interactions :
$J_{x,y}=\begin{cases}\frac{1}{2d},\qquad&\text{if }|x-y|=1,\\
0,\qquad&\text{otherwise}.\end{cases}$
(3.2)
•
Yukawa potentials :
$J_{x,y}=C\text{\rm e}^{-\mu|x-y|_{1}}$
(3.3)
with $\mu>0$ and $C>0$.
•
Power-law decaying potentials :
$J_{x,y}=\frac{C}{|x-y|_{1}^{s}}$
(3.4)
with $s>d$ and $C>0$.
On top of these, we will also permit:
•
Any convex combination of the three interactions above (with, of course, positive coefficients).
Note that we are using the $\ell_{1}$-distance (rather than the more natural $\ell_{2}$-distance). This is dictated by our methods of proof (see Lemma 8 ). Also note that the Yukawa potential is in the class of Kac models where the coupling constants take the form $J_{x,y}=\gamma^{d}f(\gamma(x-y))$ for some rapidly decaying function $f\colon\mathbb{R}^{d}\to[0,\infty)$ with unit $L^{1}$-norm.
A unifying feature of all three interactions is that $J_{xy}\geq 0$ which allows us to interpret the coupling constants as the transition probabilities of a random walk on $\mathbb{Z}^{d}$. Explicitly, consider a Markov chain $(X_{n})$ on $\mathbb{Z}^{d}$ with
$\cmss P_{z}(X_{n+1}=y|X_{n}=x):=J_{xy}$
(3.5)
where $\cmss P_{z}$ is the law of the chain started at site $z$. Of particular interest will be the question whether this random walk is recurrent or transient — i.e., whether a walk started at the origin returns there infinitely, or only finitely many times. Here is a criterion to this matter:
###### Lemma 3

Proof.
Let $\hat{S}_{k}:=\sum_{x\in\mathbb{T}_{L}}S_{x}\text{\rm e}^{\text{\rm i}\mkern 0.7muk\cdot x}$ be the Fourier coefficient of the decomposition of $(S_{x})$ into the so called spin waves . The IRB yields

$E_{\mu_{L,\beta}}|\hat{S}_{k}|^{2}\leq\frac{\nu}{2\beta}\,\frac{L^{d}}{1-\hat{J}(k)},\qquad k\in\mathbb{T}_{L}^{\star}\setminus\{0\}$

(3.20)

On the other hand, Parseval’s identity along with $|S_{x}|=1$ implies

$\sum_{k\in\mathbb{T}_{L}^{\star}}|\hat{S}_{k}|^{2}=L^{d}\sum_{x\in\mathbb{T}_{L}}|S_{x}|^{2}=L^{2d}$

(3.21)

The IRB makes no statement about $\hat{S}_{0}$ so we split it from the rest of the sum:

$\frac{1}{L^{2d}}|\hat{S}_{0}|^{2}=1-\frac{1}{L^{2d}}\sum_{k\in\mathbb{T}_{L}^{\star}\setminus\{0\}}|\hat{S}_{k}|^{2}$

(3.22)

Now take expectation and apply ( 3.20 ):
/PAPERS/1206.3736.txt:530:$K^{*}_{i}=-({1/2})\ln\tanh K_{i}$
````

### TOOL RESULT  2026-12-29T01:22:51

````
Web search results for query: "Onsager exact interface tension two-dimensional Ising model square lattice axis direction "2K" "ln tanh" formula sigma = 2J - kT ln coth(J/kT) arXiv"

Links: [{"title":"Universal Aspects of QCD-like Theories","url":"https://arxiv.org/pdf/1205.4205"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/9511003"},{"title":"Recent Results of Multimagnetical Simulations of the Ising Model","url":"https://arxiv.org/pdf/hep-lat/9207007"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/9511003v1"},{"title":"epljournal.edpsciences.org","url":"https://epljournal.edpsciences.org/10.1209/0295-5075/78/16004"},{"title":"Interface tension of the square lattice Ising model with next-nearest-neighbour interactions","url":"https://heibib.ub.uni-heidelberg.de/search/Record/1804363065"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2506.17170"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/9910168"},{"title":"arxiv.org","url":"https://arxiv.org/html/2506.17170v1"},{"title":"epl78 16004 2007","url":"https://www.physik.uni-leipzig.de/~janke/Paper/epl78_16004_2007.pdf"}]

I found one search result that gives the axis-direction formula you're after, plus a source that restates it in the same form as your query.

- **Straight (1,0) interface:** A 2012 review gives Onsager's result for the tension of a straight interface in the thermodynamic limit as σ = 2K + ln tanh K, in units of temperature (per kT). The authors note that they use K → K/2 here as compared to the general Potts model formulae, so check the coupling convention when you compare.
- **Equivalent form:** A 1992 lattice Monte Carlo paper writes the exact surface tension as 2β minus ln of (1 + e^(−2β))/(1 − e^(−2β)) for β ≥ β_c. That bracket equals coth β, so this is the same expression as your query's 2J − kT ln coth(J/kT), with β = J/kT.
- **Diagonal (1,1) interface:** The same 2012 review cites Baxter's book for the diagonal interface, which it gives as 2 ln sinh(2K).
- **Related work:** A 2007 EPL paper by Nußbaumer, Bittner and Janke notes that the Onsager formula is reproduced by a more general analytical expression only when there are nearest-neighbour couplings alone.

I did not find the original 1944 Onsager paper or a dedicated arXiv preprint deriving this formula, so the source for the axis-direction result is the secondary references above.


````

### TOOL RESULT  2026-12-29T01:22:52

````
**Definition:**

$$I_3=\frac{1}{\pi^3}\int_0^\pi\!\!\int_0^\pi\!\!\int_0^\pi \frac{du\,dv\,dw}{3-\cos u-\cos v-\cos w}$$

**Closed forms** (as listed on the page):

- Elliptic integral form:
$$I_3=\frac{4\left(18+12\sqrt{2}-10\sqrt{3}-7\sqrt{6}\right)\left[K\!\left((2-\sqrt{3})(\sqrt{3}-\sqrt{2})\right)\right]^2}{\pi^2}$$
where $K$ is the complete elliptic integral of the first kind.

- Theta function form:
$$I_3=\left(18+12\sqrt{2}-10\sqrt{3}-7\sqrt{6}\right)\theta_3^4\!\left(0,e^{-\pi\sqrt{6}}\right)$$

- Gamma function form:
$$I_3=\frac{\sqrt{6}}{96\pi^3}\,\Gamma\!\left(\tfrac{1}{24}\right)\Gamma\!\left(\tfrac{5}{24}\right)\Gamma\!\left(\tfrac{7}{24}\right)\Gamma\!\left(\tfrac{11}{24}\right)$$

**Numerical value:** $I_3 \approx 0.505462019\ldots$
````

### TOOL CALL Bash  2026-12-29T01:24:31

````
command:
cd /WORK/PC-8100028; D=/PAPERS; P=/TOOLS/read_paper.py; for a in hep-lat/9207007 1205.4205; do python3 -I $P $a | sed -n '2,5p' | cut -c1-200; done; grep -n -i "onsager" $D/hep_lat_9207007.txt $D/1205.4205.txt | cut -c1-420 | head; grep -n -A12 -i "exact.*tension\|onsager" $D/hep_lat_9207007.txt | grep -i -E "ln|log|beta" | head -8 | cut -c1-300
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the comparison of the 3D U(1) Wilson string tension with the 3D Ising interface tension.
Run: python3 -I verify.py   (standard library, numpy, mpmath)

Exact arithmetic: finite tests of the two inequalities behind Theorem 1 use rational numbers only.
Enclosures: Bessel functions by rational partial sums with a rational tail bound, logarithms,
square roots and exponentials by mpmath interval arithmetic (outward rounding).
Tests in floating point are called tests. They illustrate the written proof and are not part of it.
"""
import itertools, math, random, sys
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from mpmath import iv
iv.dps = 40
mp.mp.dps = 50
OK = {}
def claim(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text))
def info(*a): print("   ", *a)

# ---------------------------------------------------------------- enclosures
def bessel(n, b, terms=40):
    """Rational lower and upper bound for I_n(b), b a positive Fraction, b <= 10."""
    x = b / 2
    t = Fr(1)
    for k in range(1, n + 1): t = t * x / k
    s = Fr(0)
    for k in range(terms):
        s += t
        t = t * x * x / ((k + 1) * (k + 1 + n))
    q = x * x / ((terms + 1) * (terms + 1 + n))   # ratio of all later terms is at most q
    assert q < 1
    return s, s + t / (1 - q)
def I(a, b=None):
    """interval from Fractions or decimal strings"""
    b = a if b is None else b
    f = lambda v: iv.mpf(v.numerator) / iv.mpf(v.denominator) if isinstance(v, Fr) else iv.mpf(v)
    return iv.mpf([f(a).a, f(b).b])
def ratio(b):
    l0, u0 = bessel(0, b); l1, u1 = bessel(1, b)
    return I(l1 / u0, u1 / l0)
def kappa(b): return -iv.log(ratio(b)) / 2
def below(x, y): return x.b < y.a          # certain x < y
def s3(k, c): return 2 * (k - c) ** 2 / k  # used only when k > c
def s2(k): return 2 * k - iv.log((1 + iv.exp(-2 * k)) / (1 - iv.exp(-2 * k)))
def down(x, d):                            # lower end rounded down to d decimals, as Fraction
    m = math.floor(mp.mpf(x.a) * mp.mpf(10) ** d)
    return Fr(m, 10 ** d)

# K1 = (1/2) Watson integral, theta function form
q = iv.exp(-iv.pi * iv.sqrt(6))
th_lo = 1 + 2 * q + 2 * q ** 4
theta = iv.mpf([th_lo.a, (th_lo + 3 * q ** 9).b])       # tail 2(q^9+q^16+...) < 3 q^9
K1 = (18 + 12 * iv.sqrt(2) - 10 * iv.sqrt(3) - 7 * iv.sqrt(6)) * theta ** 4 / 2
KC = iv.mpf(['0.221654', '0.221655'])                   # contains the Monte Carlo value 0.221654626(5)

def test_enclosures():
    rnd = random.Random(5); ok = True
    for _ in range(300):
        b = Fr(rnd.randint(1, 10 ** 6), 10 ** 5); n = rnd.randint(0, 6)
        lo, hi = bessel(n, b); v = mp.besseli(n, mp.mpf(b.numerator) / b.denominator)
        ok &= mp.mpf(lo.numerator) / lo.denominator <= v * (1 + mp.mpf(10) ** -45)
        ok &= mp.mpf(hi.numerator) / hi.denominator >= v * (1 - mp.mpf(10) ** -45)
        k = kappa(b); w = mp.log(mp.besseli(0, mp.mpf(b.numerator) / b.denominator) / mp.besseli(1, mp.mpf(b.numerator) / b.denominator)) / 2
        ok &= k.a <= w <= k.b
    quad = mp.quad(lambda t: mp.exp(-3 * t) * mp.besseli(0, t) ** 3, [0, 1, 4, 16, 64]) 
    # tail of the time integral: e^{-t} I_0(t) = (2 pi t)^{-1/2}(1 + 1/(8t) + 9/(128 t^2) + ...)
    T = mp.mpf(64); c = (2 * mp.pi) ** (-mp.mpf(3) / 2)
    quad += c * (2 / mp.sqrt(T) + mp.mpf(3) / 8 * (mp.mpf(2) / 3) * T ** (-mp.mpf(3) / 2))
    ok &= abs(quad / 2 - mp.mpf(K1.a)) < mp.mpf(10) ** -5
    gam = mp.sqrt(6) / (192 * mp.pi ** 3) * mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(5) / 24) * mp.gamma(mp.mpf(7) / 24) * mp.gamma(mp.mpf(11) / 24)
    ok &= K1.a <= gam <= K1.b
    return bool(ok)

# ---------------------------------------------------------------- exact finite tests
def det(M):
    M = [r[:] for r in M]; d = Fr(1); n = len(M)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= f * M[i][c]
    return d
def rat_w(b, nmax):
    return [bessel(n, b)[0].limit_denominator(10 ** 9) for n in range(nmax + 1)]
def seam_Z(L1, L2, N, vals, w, S, j, bottom=0, top=0):
    """sum over heights in vals on T_L1 x T_L2 x {1..N}, exact, seam -1 on the bonds S between layers j and j+1"""
    n = L1 * L2; idx = lambda i, k: (i % L1) * L2 + k % L2
    lay = list(itertools.product(vals, repeat=n)); W = lambda d: w[abs(d)]
    bonds = [(idx(i, k), idx(i + 1, k)) for i in range(L1) for k in range(L2) if L1 > 1] + \
            [(idx(i, k), idx(i, k + 1)) for i in range(L1) for k in range(L2) if L2 > 1]
    g = []
    for h in lay:
        x = Fr(1)
        for a, c in bonds: x *= W(h[a] - h[c])
        g.append(x)
    def end(v, sm):
        r = []
        for h in lay:
            x = Fr(1)
            for a in range(n): x *= W(h[a] - v - (1 if a in sm else 0))
            r.append(x)
        return r
    v = [a * b for a, b in zip(end(bottom, S if j == 0 else ()), g)]
    pos = {h: i for i, h in enumerate(lay)}
    for z in range(1, N):                       # vertical bonds between layer z and z+1, one site at a time
        sm = S if z == j else ()
        cur = v
        for a in range(n):
            new = [Fr(0)] * len(lay)
            for i, h in enumerate(lay):
                if cur[i] == 0: continue
                for u in vals:
                    t = pos[h[:a] + (u,) + h[a + 1:]]
                    new[t] += cur[i] * W(u - h[a] - (1 if a in sm else 0))
            cur = new
        v = [a * b for a, b in zip(cur, g)]
    e = [Fr(1)] * len(lay)
    for i, h in enumerate(lay):
        for a in range(n): e[i] *= W(top - h[a] - (1 if (j == N and a in S) else 0))
    return sum(a * b for a, b in zip(v, e))
def chess_exact(L1, L2, N, vals, b, j):
    """(Z_S)^n <= (Z_full)^{|S|} Z^{n-|S|}, exact, all S.  Truncated heights keep the kernel positive definite."""
    w = rat_w(b, max(vals) - min(vals) + 2)
    m = len(vals)
    for r in range(1, m + 1):
        assert det([[w[abs(x - y)] for y in vals[:r]] for x in vals[:r]]) > 0
    n = L1 * L2; Z = seam_Z(L1, L2, N, vals, w, (), j); F = seam_Z(L1, L2, N, vals, w, tuple(range(n)), j)
    bad = cnt = 0
    for r in range(1, n):
        for S in itertools.combinations(range(n), r):
            if r > 1 and 0 not in S: continue   # translations
            cnt += 1; bad += seam_Z(L1, L2, N, vals, w, S, j) ** n > F ** r * Z ** (n - r)
    return cnt, bad
def ising_Z(L1, L2, N, r, top):
    """Ising sum with weight r per unequal bond (r = e^{-2K}), bottom +1, top given, exact"""
    return seam_Z(L1, L2, N, (0, 1), [Fr(1), r], (), 0, bottom=0, top=0 if top == 1 else 1)
def compare_exact(L1, L2, N, vals, b, fac=Fr(1)):
    """Z^{0,1}/Z^{0,0} <= Ising ratio at e^{-2K} = fac*w(1)/w(0), exact. vals symmetric about 1/2."""
    w = rat_w(b, max(vals) - min(vals) + 2)
    assert all(w[i] ** 2 >= w[i - 1] * w[i + 1] for i in range(1, len(w) - 1))
    a = seam_Z(L1, L2, N, vals, w, (), 0, 0, 1); z = seam_Z(L1, L2, N, vals, w, (), 0, 0, 0)
    r = fac * w[1] / w[0]
    return a * ising_Z(L1, L2, N, r, 1) <= z * ising_Z(L1, L2, N, r, -1)

# ---------------------------------------------------------------- floating point tests
def box_loops(A, B, C, b, H=6):
    """U(1) free box of A x B x C cubes: -log W for all rectangles in horizontal planes, by heights |h| <= H"""
    n = A * B; vals = np.arange(-H, H + 1); m = len(vals)
    w = lambda d: np.array([float(mp.besseli(int(abs(x)), b)) for x in np.ravel(d)]).reshape(np.shape(d))
    tab = {d: w(vals[:, None] - vals[None, :] - d) for d in (0, 1)}; e = {d: w(vals - d) for d in (0, 1)}
    em = w(vals + 1)
    lat = np.ones((m,) * n)
    def mul(v, vec, a):
        sh = [1] * n; sh[a] = m; return v * vec.reshape(sh)
    for i in range(A):
        for k in range(B):
            a = i * B + k
            for (di, dk) in ((1, 0), (0, 1)):
                if i + di < A and k + dk < B:
                    c = (i + di) * B + k + dk; sh = [1] * n; sh[a] = m; sh[c] = m
                    lat = lat * tab[0].reshape(sh)
            for miss in ((i == 0) + (i == A - 1) + (k == 0) + (k == B - 1)) * [0]: lat = mul(lat, e[0], a)
    def Z(S, j):
        v = np.ones((m,) * n)
        for a in range(n): v = mul(v, e[1] if (j == 0 and a in S) else e[0], a)
        for z in range(1, C + 1):
            v = v * lat
            for a in range(n):
                sm = z == j and a in S
                if z < C: v = np.moveaxis(np.tensordot(tab[1 if sm else 0], v, axes=(1, a)), 0, a)
                else: v = mul(v, em if sm else e[0], a)
        return float(v.sum())
    Z0 = Z((), 0); out = []
    for j in range(C + 1):
        for i0 in range(A):
            for i1 in range(i0, A):
                for k0 in range(B):
                    for k1 in range(k0, B):
                        S = [i * B + k for i in range(i0, i1 + 1) for k in range(k0, k1 + 1)]
                        out.append((len(S), -math.log(Z(S, j) / Z0)))
    return out
def ising_ratio(L1, L2, N, K):
    n = L1 * L2; S = np.array(list(itertools.product((1, -1), repeat=n))); E = np.zeros(len(S))
    for i in range(L1):
        for k in range(L2):
            E += S[:, i * L2 + k] * (S[:, ((i + 1) % L1) * L2 + k] + S[:, i * L2 + (k + 1) % L2])
    T = np.exp(K * (S @ S.T - n)); lat = np.exp(K * (E - 2 * n)); u = np.exp(K * (S.sum(1) - n)); d = np.exp(K * (-S.sum(1) - n))
    v = u * lat
    for z in range(1, N): v = (T @ v) * lat
    return float(v @ d) / float(v @ u)
def infrared_test():
    """4x4 torus, all k: c_hat(k) * 2K sum(1-cos k_i) <= 1, and the constant cannot be halved"""
    n = 16; S = np.array(list(itertools.product((1, -1), repeat=n)), dtype=np.int8).reshape(-1, 4, 4)
    E = (S * np.roll(S, 1, 1)).sum((1, 2)).astype(float) + (S * np.roll(S, 1, 2)).sum((1, 2)); worst = 0
    F = np.abs(np.fft.fft2(S)) ** 2 / n
    for K in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0):
        p = np.exp(K * (E - E.max())); p /= p.sum(); c = np.tensordot(p, F, axes=(0, 0))
        for a in range(4):
            for d in range(4):
                if a or d: worst = max(worst, c[a, d] * 2 * K * (2 - math.cos(math.pi * a / 2) - math.cos(math.pi * d / 2)))
    return worst
def pair_test(cases=300):
    """derivative lemma on random graphs of 5 spins: <xy>_A-<xy>_B >= |<x>_B<y>_A-<x>_A<y>_B|"""
    rng = np.random.default_rng(3); S = np.array(list(itertools.product((1, -1), repeat=5))); bad = 0
    for _ in range(cases):
        J = rng.uniform(0, 1.2, (5, 5)); J = np.triu(J, 1); h = rng.uniform(0, 1, 5)
        J2 = J * rng.uniform(-1, 1, (5, 5)); h2 = h * rng.uniform(-1, 1, 5)
        ex = []
        for JJ, hh in ((J, h), (J2, h2)):
            p = np.exp(np.einsum('ni,ij,nj->n', S, JJ, S) + S @ hh); p /= p.sum()
            ex.append((p @ S, np.einsum('n,ni,nj->ij', p, S, S)))
        (m, c), (m2, c2) = ex
        bad += np.any(c - c2 < np.abs(np.outer(m2, m) - np.outer(m, m2)) - 1e-12)
    return int(bad)

# ================================================================= run
BT = [Fr(x) for x in ('0.1', '0.3', '0.5', '0.7', '0.88', '1', '1.2', '1.3', '1.4', '1.5')]
# printed lower bounds for the tension (rounded down): with K1 (all constants proved) and with K_c <= 0.221655
P1 = dict(zip(BT, ('2.0713', '1.0312', '0.5861', '0.3277', '0.1802', '0.1124', '0.0395', '0.0183', '0.0055', '0.00027')))
PC = dict(zip(BT, ('2.1759', '1.1246', '0.6688', '0.3988', '0.2398', '0.1635', '0.0755', '0.0461', '0.0248', '0.0105')))

def claim1():
    enc = 0; bad = 0
    for b in (Fr(3, 10), Fr(1), Fr(17, 10), Fr(4)):
        for a in ((3, 1, 2, (-1, 0, 1), b, 1), (3, 1, 1, (-2, -1, 0, 1, 2), b, 0), (4, 1, 2, (0, 1), b, 1), (3, 3, 1, (0, 1), b, 0), (3, 2, 1, (-1, 0, 1), b, 1)):
            c, x = chess_exact(*a); enc += c; bad += x
    comp = [compare_exact(*a, b) for b in (Fr(1, 10), Fr(3, 10), Fr(1), Fr(17, 10), Fr(3), Fr(6)) for a in
            ((3, 1, 2, (-1, 0, 1, 2)), (3, 1, 1, (-2, -1, 0, 1, 2, 3)), (3, 2, 1, (-1, 0, 1, 2)), (2, 2, 2, (0, 1)), (2, 1, 3, (-2, -1, 0, 1, 2, 3)))]
    neg = [compare_exact(3, 1, 2, (-1, 0, 1, 2), b, Fr(4, 5)) for b in (Fr(1, 10), Fr(3, 10))]
    info("exact seam inequality: %d cases, %d violations" % (enc, bad))
    info("exact comparison with Ising: %d cases, %d violations" % (len(comp), comp.count(False)))
    info("negative control, e^{-2K} lowered by 20 percent: comparison fails in %d of %d cases" % (neg.count(False), len(neg)))
    fb = 0; fc = 0; worst = 9
    for b in (0.3, 0.7, 1.0, 1.3, 1.5, 1.7, 2.5):
        k = float(mp.log(mp.besseli(0, b) / mp.besseli(1, b)) / 2); lr = -math.log(ising_ratio(3, 3, 2, k)) / 9
        for ar, f in box_loops(2, 2, 2, b, 4 if b < 2 else 5):
            fc += 1; fb += f < ar * lr - 1e-9; worst = min(worst, f / (ar * lr))
    info("floating point test, U(1) loops in a free 2x2x2 box against the 3x3x2 Ising slab: %d loops, %d violations, smallest ratio of exponents %.4f" % (fc, fb, worst))
    claim(1, bad == 0 and all(comp) and not any(neg) and fb == 0,
          "finite tests of W <= (Z+-/Z++)^(|S|/L1L2) at kappa(b) (the inequality itself rests on the written proof)")
def claim2():
    ok = test_enclosures(); info("enclosures against 50-digit values:", ok)
    k1ok = K1.a > mp.mpf('0.25273100') and K1.b < mp.mpf('0.25273101')
    b1 = below(K1, kappa(Fr('1.5290'))) and below(kappa(Fr('1.5291')), K1)
    info("K1 in (0.25273100, 0.25273101):", bool(k1ok), "  zero of kappa(b)-K1 in (1.5290, 1.5291):", bool(b1))
    tab = True
    for b in BT:
        v = s3(kappa(b), K1); good = below(K1, kappa(b)) and v.a >= I(P1[b]).b; tab &= bool(good)
        info("b=%-5s kappa=%.5f  tension >= %s" % (float(b), float(kappa(b).a), P1[b]), "ok" if good else "WRONG")
    neg = below(K1, kappa(Fr('1.6')))
    info("negative control, kappa(1.6) > K1:", bool(neg))
    w = infrared_test(); p = pair_test()
    info("floating point tests: infrared bound on the 4x4 torus, largest ratio %.4f (above 0.5, at most 1). Pair lemma violations: %d" % (w, p))
    claim(2, ok and k1ok and b1 and tab and not neg and 0.5 < w <= 1 + 1e-9 and p == 0,
          "certified constants of the area law with rate 2(kappa-K1)^2/kappa for b <= 1.5290, K1 < 0.25273101")
def claim3():
    top = I('0.221655'); bot = I('0.221654')
    z = below(top, kappa(Fr('1.7003'))) and below(kappa(Fr('1.7004')), bot)
    info("if 0.221654 <= K_c <= 0.221655 the zero of kappa(b)-K_c is in (1.7003, 1.7004):", bool(z))
    tab = True
    for b in BT:
        v = s3(kappa(b), top); tab &= bool(v.a >= I(PC[b]).b)
    info("table with K_c <= 0.221655:", "  ".join("%s: %s" % (float(b), PC[b]) for b in BT), "ok" if tab else "WRONG")
    claim(3, z and tab, "range b < 1.7003 and rates with the critical coupling, for K_c in [0.221654, 0.221655] (Monte Carlo value, not proved)")
def claim4():
    ok = True
    for i in range(1, 401):
        b = Fr(i, 50)                                   # 0.02 ... 8
        t = (1 - iv.exp(-I(b))) / (1 + iv.exp(-I(b))); ok &= bool(below(ratio(b), t))
    kz = -iv.log((1 - iv.exp(-I(Fr(1)))) / (1 + iv.exp(-I(Fr(1))))) / 2
    a, c = s3(kappa(Fr(1)), I('0.221655')), s3(kz, I('0.221654'))
    g = a.a > mp.mpf('0.1635') and c.b < mp.mpf('0.1400')
    zz = -iv.log((1 - iv.exp(-I(Fr('1.5229')))) / (1 + iv.exp(-I(Fr('1.5229'))))) / 2
    g &= bool(below(zz, bot := I('0.221654')))
    info("I1/I0 < tanh(b/2) at 400 points b in [0.02, 8]:", ok, "  b=1: 0.1635 against at most 0.1400. Z4 range ends below 1.5229:", bool(g))
    claim(4, ok and g, "kappa(b) exceeds the coupling artanh(e^-b) of the Z4 comparison (400 points here, all b > 0 in the proof)")
def claim5():
    z = s2(kappa(Fr('0.9116'))).a > 0 and s2(kappa(Fr('0.9117'))).b < 0
    small = True
    for b in (Fr(1, 10), Fr(3, 10), Fr(1, 2)):
        k = kappa(b); lo, hi = s2(k), 2 * k; small &= bool(lo.a > 0 and hi.a > lo.b)
        info("b=%s: %.4f <= tension <= %.4f" % (float(b), math.floor(float(lo.a) * 1e4) / 1e4, math.ceil(float(hi.b) * 1e4) / 1e4))
    bad = 0; c = 0
    for b in (0.1, 0.3, 0.5, 0.9, 1.5):
        k = kappa(Fr(str(b))); lo = max(float(s2(k).a), float(s3(k, K1).a) if below(K1, k) else 0, 0)
        for ar, f in box_loops(2, 2, 2, b, 4):
            c += 1; bad += not (ar * lo - 1e-9 <= f <= ar * 2 * float(k.b) + 1e-9)
    info("floating point test of both sides in a free 2x2x2 box: %d loops, %d violations" % (c, bad))
    claim(5, z and small and bad == 0, "two-sided bound, upper end 2 kappa(b) = log(I0/I1), 2D lower bound positive up to b in (0.9116, 0.9117)")
def claim6():
    v = I('1.5290') / 2; ok = v.a >= mp.mpf('0.7645') and below(K1, kappa(Fr('1.5290')))
    t = s3(kappa(Fr('1')), K1)
    info("U(2): range beta <= 0.7645, and at beta = 0.5 the rate is at least 0.1124:", bool(ok and t.a > mp.mpf('0.1124')))
    claim(6, ok and t.a > mp.mpf('0.1124'), "numbers of the U(n) corollary (the reduction to U(1) is quoted)")
for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
good = len(OK) == 6 and all(OK.values())
print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
sys.exit(0 if good else 1)
E
cd out; time timeout 400 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-230 check_output.txt | tail -50
````

### TOOL RESULT  2026-12-29T01:25:04

````
# Recent Results of Multimagnetical Simulations of the Ising Model

arXiv:hep-lat/9207007 (fetched 2026-12-29)

# Universal Aspects of QCD-like Theories

arXiv:1205.4205 (fetched 2026-12-29)

/PAPERS/hep_lat_9207007.txt:200:from Onsager’s equation 7
/PAPERS/hep_lat_9207007.txt:340:7.  L. Onsager, Phys. Rev. 65 , 117 (1944).
/PAPERS/1205.4205.txt:2895:direction, with $\mu=\nu=1$ and thus $\sigma_{I}=-\sigma_{0}t\,+\,\cdots$, the asymptotic slope $\sigma_{0}$ follows from Onsager’s
/PAPERS/1205.4205.txt:2920:Many alternative and simplified derivations of Onsager’s result
/PAPERS/1205.4205.txt:2976:$(1,0)$ interface from Onsager, Eq. ( 123 ), and for the diagonal
/PAPERS/1205.4205.txt:4706:L. Onsager, Crystal statistics. 1. A Two-dimensional model with an order
202-$F^{s}\ =\ 2\beta-\ln\left[{1+e^{-2\beta}\over 1-e^{-2\beta}}\right],{}~~~(\beta\geq\beta_{c}).$
210-$\beta$

real	0m29.537s
user	0m29.458s
sys	0m0.064s
exit 1
    exact seam inequality: 1276 cases, 0 violations
    exact comparison with Ising: 30 cases, 0 violations
    negative control, e^{-2K} lowered by 20 percent: comparison fails in 2 of 2 cases
    floating point test, U(1) loops in a free 2x2x2 box against the 3x3x2 Ising slab: 189 loops, 0 violations, smallest ratio of exponents 1.0682
CLAIM 1: PASS  finite tests of W <= (Z+-/Z++)^(|S|/L1L2) at kappa(b) (the inequality itself rests on the written proof)
    enclosures against 50-digit values: True
    K1 in (0.25273100, 0.25273101): True   zero of kappa(b)-K1 in (1.5290, 1.5291): True
    b=0.1   kappa=1.49849  tension >= 2.0713 ok
    b=0.3   kappa=0.95413  tension >= 1.0312 ok
    b=0.5   kappa=0.70838  tension >= 0.5861 ok
    b=0.7   kappa=0.55406  tension >= 0.3277 ok
    b=0.88  kappa=0.45533  tension >= 0.1802 ok
    b=1.0   kappa=0.40328  tension >= 0.1124 ok
    b=1.2   kappa=0.33395  tension >= 0.0395 ok
    b=1.3   kappa=0.30563  tension >= 0.0183 ok
    b=1.4   kappa=0.28069  tension >= 0.0055 ok
    b=1.5   kappa=0.25865  tension >= 0.00027 ok
    negative control, kappa(1.6) > K1: False
    floating point tests: infrared bound on the 4x4 torus, largest ratio 0.8003 (above 0.5, at most 1). Pair lemma violations: 0
CLAIM 2: PASS  certified constants of the area law with rate 2(kappa-K1)^2/kappa for b <= 1.5290, K1 < 0.25273101
    if 0.221654 <= K_c <= 0.221655 the zero of kappa(b)-K_c is in (1.7003, 1.7004): True
    table with K_c <= 0.221655: 0.1: 2.1759  0.3: 1.1246  0.5: 0.6688  0.7: 0.3988  0.88: 0.2398  1.0: 0.1635  1.2: 0.0755  1.3: 0.0461  1.4: 0.0248  1.5: 0.0105 ok
CLAIM 3: PASS  range b < 1.7003 and rates with the critical coupling, for K_c in [0.221654, 0.221655] (Monte Carlo value, not proved)
    I1/I0 < tanh(b/2) at 400 points b in [0.02, 8]: True   b=1: 0.1635 against at most 0.1400. Z4 range ends below 1.5229: True
CLAIM 4: PASS  kappa(b) exceeds the coupling artanh(e^-b) of the Z4 comparison (400 points here, all b > 0 in the proof)
    b=0.1: 2.8970 <= tension <= 2.9970
    b=0.3: 1.6093 <= tension <= 1.9083
    b=0.5: 0.9218 <= tension <= 1.4168
    floating point test of both sides in a free 2x2x2 box: 135 loops, 0 violations
CLAIM 5: PASS  two-sided bound, upper end 2 kappa(b) = log(I0/I1), 2D lower bound positive up to b in (0.9116, 0.9117)
    U(2): range beta <= 0.7645, and at beta = 0.5 the rate is at least 0.1124: False
CLAIM 6: FAIL  numbers of the U(n) corollary (the reduction to U(1) is quoted)
SOME CLAIM FAILED
````

### TOOL CALL Bash  2026-12-29T01:25:21

````
command:
cd /WORK/PC-8100028/out; cat > ../probe/fix1.py <<'E'
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("            for miss in ((i == 0) + (i == A - 1) + (k == 0) + (k == B - 1)) * [0]: lat = mul(lat, e[0], a)\n",
"            for _ in range((i == 0) + (i == A - 1) + (k == 0) + (k == B - 1)):   # side faces, outside height 0\n                lat = mul(lat, e[0], a)\n")
r("    v = I('1.5290') / 2; ok = v.a >= mp.mpf('0.7645') and below(K1, kappa(Fr('1.5290')))\n",
  "    ok = below(K1, kappa(2 * Fr('0.7645')))\n")
r("range beta <= 0.7645, and","kappa(2 beta) > K1 at beta = 0.7645, and")
r("def pair_test(","""def strip_test():
    \"\"\"2D strips of width N, infinite length: tension from leading eigenvalues, decreasing in N, above 2K - log coth K\"\"\"
    bad = 0; last = 0
    for K in (0.5, 0.7, 1.0):
        lim = 2 * K - math.log(1 / math.tanh(K)); prev = 9
        for N in range(1, 9):
            S = np.array(list(itertools.product((1, -1), repeat=N))); lam = []
            for top in (1, -1):
                g = np.exp(K / 2 * (S[:, 0] + top * S[:, -1] + (S[:, 1:] * S[:, :-1]).sum(1)))
                lam.append(np.linalg.eigvalsh(g[:, None] * np.exp(K * (S @ S.T)) * g[None, :])[-1])
            t = math.log(lam[0] / lam[1]); bad += not (lim < t < prev); prev = t
        last = max(last, prev - lim)
    return bad, last
def pair_test(""")
r("    claim(5, z and small and bad == 0,","""    sb, gap = strip_test()
    info("floating point test of the quoted 2D formula on strips of width 1 to 8: %d violations, largest gap at width 8 %.4f" % (sb, gap))
    claim(5, z and small and bad == 0 and sb == 0,""")
open(p,'w').write(s)
E
python3 -I ../probe/fix1.py verify.py && time timeout 400 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E "CLAIM|strip|U\(2\)|ALL|Trace|Err" check_output.txt
````

### TOOL CALL WebSearch  2026-12-29T01:25:22

````
query:
thesis three-dimensional U(1) lattice gauge theory Wilson action string tension rigorous lower bound explicit intermediate coupling Ising surface tension correlation inequality

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:25:23

````
query:
github.io OR zenodo 2026 U(1) lattice gauge theory three dimensions area law explicit string tension bound "Ising" height function reflection sign Ising coupling log I_0/I_1

mode:
standard
````

### TOOL CALL Bash  2026-12-29T01:25:25

````
command:
cd /WORK/PC-8100028; T=/TOOLS; (python3 -I $T/list_citing.py 2611.38488 --grep Ising,tension,confine,height 2>&1 | cut -c1-220 | head -25) & (python3 -I $T/list_citing.py 2509.02850 --grep gauge,tension,height 2>&1 | cut -c1-220 | head -15) & (python3 -I $T/list_issues.py PC-141 | cut -c1-200 | grep -i -E "B18|issue\(s\)") & (python3 -I $T/read_paper.py 2611.38488 --lines 128-180 | cut -c1-900) & wait
````

### TOOL RESULT  2026-12-29T01:25:51

````
real	0m29.435s
user	0m29.368s
sys	0m0.051s
exit 0
CLAIM 1: PASS  finite tests of W <= (Z+-/Z++)^(|S|/L1L2) at kappa(b) (the inequality itself rests on the written proof)
CLAIM 2: PASS  certified constants of the area law with rate 2(kappa-K1)^2/kappa for b <= 1.5290, K1 < 0.25273101
CLAIM 3: PASS  range b < 1.7003 and rates with the critical coupling, for K_c in [0.221654, 0.221655] (Monte Carlo value, not proved)
CLAIM 4: PASS  kappa(b) exceeds the coupling artanh(e^-b) of the Z4 comparison (400 points here, all b > 0 in the proof)
    floating point test of the quoted 2D formula on strips of width 1 to 8: 0 violations, largest gap at width 8 0.1013
CLAIM 5: PASS  two-sided bound, upper end 2 kappa(b) = log(I0/I1), 2D lower bound positive up to b in (0.9116, 0.9117)
    U(2): kappa(2 beta) > K1 at beta = 0.7645, and at beta = 0.5 the rate is at least 0.1124: True
CLAIM 6: PASS  numbers of the U(n) corollary (the reduction to U(1) is quoted)
ALL CLAIMS PASS
````

### TOOL RESULT  2026-12-29T01:25:57

````
Web search results for query: "github.io OR zenodo 2026 U(1) lattice gauge theory three dimensions area law explicit string tension bound "Ising" height function reflection sign Ising coupling log I_0/I_1"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.00436"},{"title":"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/pdf/2611.38488"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.00436"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.00436v1"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP03(2025)130"},{"title":"A short proof of confinement in three-dimensional lattice gauge theories with a central U(1)\\mathrm{U}(1)","url":"https://arxiv.org/html/2602.00436v1"},{"title":"Static quark potential and string tension for compact U(1) in (2+1) dimensions","url":"https://arxiv.org/pdf/hep-lat/0208047"},{"title":"Conformal field theory and the hot phase of three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/1903.00491"},{"title":"On the rigid string contribution to the interquark potential","url":"https://arxiv.org/pdf/1410.7433"},{"title":"Semi-Abelian gauge theories, non-invertible symmetries, and string tensions beyond $N$-ality","url":"https://arxiv.org/pdf/2101.02227"}]

The search returned several relevant papers, but none of them mention the Ising coupling, height-function reflection sign, or log I_0/I_1 details from your query, so those remain unverified.

- **Tomar, "Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling"** (arXiv 2611.38488, with Zenodo DOI 10.5281/zenodo.23445737): the abstract claims an area law at every coupling with an explicit lower bound on the string tension. The method combines a Coulomb-gas representation, multiscale analysis, and a Peierls estimate. The listing shows "October 2026," and the arXiv number looks unusual, so check the paper directly before relying on it.
- **Chatterjee, "A short proof of confinement in three-dimensional lattice gauge theories with a central U(1)"** (arXiv 2602.00436, January 2026): this gives an explicit upper bound on rectangular Wilson loops for gauge groups containing the full scalar U(1) circle. It is a weaker, perimeter-type confinement bound, not a full area law. The paper also says the stronger area law for U(1) in d=3 is handled separately.
- **Göpfert and Mack (1981)** proved string-tension positivity for 3D U(1) with a Villain action at all couplings, as the Chatterjee paper notes. Chatterjee's paper does not claim the Wilson-action area law.
- **Older numerical and semi-classical work** (hep-lat/0208047, arXiv 1410.7433) gives a lower bound on the string tension for large β and Monte Carlo results showing the string tension saturates that bound.

For the Ising, height-function, and log I_0/I_1 aspects, a separate search would be needed.


````

### TOOL RESULT  2026-12-29T01:25:57

````
Web search results for query: "thesis three-dimensional U(1) lattice gauge theory Wilson action string tension rigorous lower bound explicit intermediate coupling Ising surface tension correlation inequality"

Links: [{"title":"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/pdf/2611.38488"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2503.05354"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.00436"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2503.05354"},{"title":"a3808a87 007f 437f a52e 623081537c37","url":"https://lup.lub.lu.se/record/[id]"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2503.05354"},{"title":"Hamiltonian Study of Improved $U(1$ Lattice Gauge Theory in Three Dimensions","url":"https://arxiv.org/pdf/hep-lat/0307029"},{"title":"The finite temperature ground state energy of the confining string in three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/2503.05354"},{"title":"On the rigid string contribution to the interquark potential","url":"https://arxiv.org/pdf/1410.7433"},{"title":"A different kind of continuum limit for the three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/2608.27976"}]

Search results on the 3D U(1) Wilson-action bound were mixed, and nothing addressed the Ising surface tension or correlation-inequality side of your query.

- **Most relevant, but unverified:** A preprint by Tejasvi Singh Tomar (arXiv 2611.38488, dated October 2026) claims an area law for the Wilson action at every coupling, with an explicit weak-coupling lower bound on the string tension. It is a single new preprint, and I could not confirm it has been peer reviewed or checked by others.
- **Existing rigorous bound:** A 2014 paper (arXiv 1410.7433) reports a lower bound on the string tension in this model, and states that Monte Carlo results saturate it. Another source (arXiv 2608.27976) gives a bound of the form a²σ ≥ c·a·m₀/(4π²β) in the weak-coupling regime.
- **Villain vs. Wilson:** Confinement for the Villain action was proven by Göpfert and Mack. Chatterjee (arXiv 2602.00436, February 2026) gives a short proof for the Wilson action when the gauge group contains the full circle of scalar matrices, with an upper bound on Wilson loops. It is not specific to U(1) string tension at intermediate coupling.
- **Intermediate coupling:** A 2003 Hamiltonian study (hep-lat/0307029) cites a rigorously shown roughening transition near β ≈ 0.8. It also gives numerical string-tension fits for 1.45 ≤ β ≤ 1.95.
- **Not found:** No search result gave an explicit intermediate-coupling rigorous bound or any link to Ising surface tension or correlation inequalities. A follow-up search on those terms (for example, Griffiths or Messager–Miracle-Solé–Pfister inequalities applied to U(1) gauge theory) would be needed.


````

### TOOL RESULT  2026-12-29T01:26:12

````
128: (Section S1.1.3 ).
  129: 
  130: ###### Corollary 1.3 (Groups containing the scalars, with or without Higgs fields blind to the centre of U($n$)) .
  131: 
  132: Let $G\subseteq U(n)$ be a closed subgroup with $\{zI:\lvert z\rvert=1\}\subseteq G$,
  133: in $d=3$ with the Wilson action $\beta\operatorname{Re}\operatorname{Tr}U_{p}$ (free boundary conditions),
  134: with or without a Higgs field coupled through any action that depends on the
  135: links only through $\rho(U_{e})$, $\rho$ a representation of $G$ trivial on the
  136: scalars. At every $\beta>0$ and all Higgs couplings, for every rectangle $C$ with
  137: $\min(R,T)\geq R_{1}(2n\beta)$ and every finite box $\Lambda\supseteq C$,
  138: $\bigl|\langle\operatorname{Tr}\textstyle\prod_{e\in C}U_{e}\rangle_{G,\beta}\bigr|\leq 2n\exp\bigl(-\sigma(2n\beta)RT+c(R+T)\bigr)$;
  139: in particular for U(2) with an adjoint Higgs field.
  140: 
  141: ###### Corollary 1.4 (Georgi–Glashow model at infinite Higgs coupling) .
  142: 
  143: The SU(2) lattice gauge theory with the Wilson action $\beta\cdot\frac{1}{2}\operatorname{Tr}U_{p}$
  144: and a unit adjoint Higgs field at hopping coupling $\kappa=\infty$, defined in
  145: each finite box as the limit $\kappa\to\infty$, is the U(1) Wilson model at
  146: coupling $\beta$, and it obeys the area law ( 1.2 ) at every
  147: $\beta>0$.
  148: 
  149: ### 1.2 Background
  150: 
  151: The Villain action. Göpfert and Mack [ GM82 ] made Polyakov’s
  152: mechanism rigorous for the Villain action. By duality the model is a Coulomb
  153: gas of monopoles, which they control by an iterated Mayer expansion down to
  154: the Debye scale [ GM81a ] and a single-scale expansion built on the analysis
  155: of Debye screening of Brydges and Federbush [ BF80 , Bry78 ] . Their Theorem 1
  156: is the large-$\beta$ bound $\alpha\geq c\,m_{D}\beta^{-1}$ [ GM82 , (1.9)] , with $m_{D}$ the Debye mass,
  157: and all couplings follow [ GM82 , Corollary 2] by the 3-dimensional version
  158: of Guth’s inequality [ Gut80 , Lemma 4.1] . The expansions use the Gaussian
  159: form of the dual weight: in [ GM82 , Appendix A] the Villain action is chosen
  160: explicitly, in place of their Wilson action (A.4).
  161: 
  162: The Wilson action. In three dimensions the rigorous results are the area
  163: law at strong coupling [ OS78 ] , for all compact groups, and logarithmic
  164: confinement bounds at all couplings, for U(1) [ GJ77 ] and for closed $G\subseteq U(n)$
  165: containing the scalars [ Cha26 ] . Fröhlich’s comparison [ Frö79 ] bounds
  166: the Wilson loop of such a group by a U(1) loop with the Wilson action
  167: $A^{\prime}=-\beta^{\prime}\sum_{p}\cos(\theta_{\partial p})$ of [ Frö79 , (6)] , at coupling
  168: $2n\beta$ [ Frö79 , (23), (24)] . Thus, through this comparison, an area law at every coupling for these groups
  169: requires the Wilson case of U(1), not the Villain case.
  170: This case is sometimes cited as known [ CNS25 , For26 , CPS25 ] , as is a mass gap for all $\beta$ [ Nis25 ] , but no proof for the
  171: Wilson action has been given: the expansions of [ GM82 ] do not apply to it as they stand, and whether the Villain result can be combined
  172: with Fröhlich’s comparison to give an area law for U($n$) with the Wilson action was left open in [ Cha26 , v2] .
  173: 
  174: Related work. The mixture of Lemma 2.2 is used to prove lower bounds
  175: for the XY model [ AHPS21 , Lemma 9.6] and the annealed Villain model
  176: [ DvEG26 ] . Here we use it for an upper bound. The same Bessel dual weights and their
  177: Gaussian mixture enter recent work on the critical planar XY model
  178: [ Ope26 , §2.1] . In four dimensions a Coulomb phase is
  179: proved for the Villain [ Gut80 , FS82 ] and the Wilson action [ Kin86 ] .
  180: 
== public issues that name 2611.38488: 0
== papers that cite 2611.38488: 4, 2 with ising/tension/confine/height
  2026  Electric flux confinement ('t Hooft) in three-dimen
[... 1610 more characters cut ...]
````

## ASSISTANT  2026-12-29T01:26:17

All six claims pass, and no newer post covers this block. One citing record, on 't Hooft electric flux in the Villain model, is close enough that I'll read its abstract before writing up.

### TOOL CALL WebFetch  2026-12-29T01:26:18

````
url:
https://zenodo.org/api/records/25578166

prompt:
Give the title, authors, date and the full description/abstract. Say whether it states any explicit numerical string tension bound, or any comparison with the Ising model.
````

### TOOL RESULT  2026-12-29T01:26:27

````
**Title:** Electric flux confinement ('t Hooft) in three-dimensional U(1) Villain lattice gauge theory at all couplings

**Author:** Sandhya Nossin (no affiliation listed)

**Date:** 23 December 2026 (Zenodo record 25578167, DOI 10.5281/zenodo.25578167, CC-BY-4.0)

**Abstract (paraphrased):** The paper studies 3D U(1) lattice gauge theory with Villain action on periodic boxes. For every coupling beta > 0, it claims the free energy of one unit of electric flux grows at least in proportion to the area the flux sweeps out, with a positive rate tau(beta), up to lower-order terms. Using the Borgs–Seiler order of limits, this gives a positive 't Hooft string tension at every coupling. Through comparison inequalities, 't Hooft confinement implies Polyakov and Wilson confinement. The weak-coupling input comes from a preprint by T. S. Tomar, extended from boxes to tori, and the extension to all couplings uses a monotonicity in beta derived from Ginibre's inequality.

The description also states that the work is not peer reviewed, that the checks so far are independent AI re-readings, and that the result depends on Tomar's unrefereed preprint. Tomar's finite-box results have a Lean 4 formalization, but the torus adaptation and the rest of the note are not machine-checked. It also says the question comes from the author's "law of the neutral," and that AI assistance (Claude) was used for write-up, literature checks, and re-readings, with the author responsible for the content.

**Numerical bound and Ising comparison:**
- **Explicit numerical string tension bound:** No. The description only asserts that tau(beta) is positive. It gives no explicit value or numerical bound.
- **Ising model comparison:** No. The description does not mention the Ising model.
````

### TOOL CALL Write  2026-12-29T01:27:54

````
file_path:
/WORK/PC-8100028/out/proof.md

content:
# The string tension of 3D U(1) lattice gauge theory is at least an Ising interface tension

This text gives the full argument for the results listed in `README.md` (PC-141, block YM-B18).

## 0. Setting and results

**Model.** $\Lambda$ is a finite box of $\mathbb{Z}^3$ with free boundary. The links carry independent Haar angles, and the weight is $\exp(b\sum_p\cos\theta_p)$ with $b>0$ and every plaquette counted once. $S$ is a finite non-empty set of plaquettes of $\Lambda$ in one coordinate plane, $|S|$ is its number of plaquettes, and $\theta_S=\sum_{p\in S}\theta_p$ with parallel orientations. If $S$ fills an $R\times T$ rectangle $C$, then $\theta_S=\theta_C$ and $|S|=RT$. Put $W_{\Lambda,b}(S)=\langle\cos\theta_S\rangle_{\Lambda,b}$. This is the quantity of the problem statement.

**Bessel weights.** $w(n)=I_n(b)$ for $n\in\mathbb{Z}$, so $e^{b\cos\theta}=\sum_n w(n)e^{in\theta}$. Put
$$\kappa(b)=\tfrac12\log\frac{I_0(b)}{I_1(b)},\qquad e^{-2\kappa(b)}=\frac{I_1(b)}{I_0(b)}.$$

**Ising model.** The weight is $\exp(K\sum_{\langle xy\rangle}s_xs_y)$, every nearest-neighbour bond counted once, on $\mathbb{Z}^3$. $m^*(K)=\langle s_0\rangle^+_K$ and $K_c=\inf\{K>0:m^*(K)>0\}$. For integers $L_1,L_2\ge3$, $N\ge1$ let $Z^{++}_{L_1,L_2,N}(K)$ and $Z^{+-}_{L_1,L_2,N}(K)$ be the partition functions on the slab $T_{L_1}\times T_{L_2}\times\{1,\dots,N\}$ (periodic in the first two directions), with fixed spins $+1$ in layer $0$ and fixed spins $+1$, respectively $-1$, in layer $N+1$. Define
$$\tau_N(K)=\limsup_{L_1=L_2\to\infty}\frac{-1}{L_1L_2}\log\frac{Z^{+-}_{L_1,L_2,N}(K)}{Z^{++}_{L_1,L_2,N}(K)},\qquad \tau(K)=\lim_{N\to\infty}\tau_N(K).$$
The limit exists because $\tau_N$ is non-increasing in $N$ (Lemma 5). This is the interface tension of the Ising model with periodic sides. The definition (8.12) in arXiv:2509.02850 uses other side conditions and another order of limits, and it is stated there that the order does not matter. None of the explicit bounds below uses the identification.

**Theorem 1 (comparison).** For all $b>0$, all $\Lambda$ and $S$ as above, and all $L_1,L_2\ge3$, $N$ so large that $\Lambda$ embeds in the slab,
$$0\le W_{\Lambda,b}(S)\le\Bigl(\frac{Z^{+-}_{L_1,L_2,N}(\kappa(b))}{Z^{++}_{L_1,L_2,N}(\kappa(b))}\Bigr)^{|S|/(L_1L_2)}.$$
Hence $W_{\Lambda,b}(S)\le\exp(-\tau(\kappa(b))\,|S|)$.

**Theorem 2 (explicit area law).** Let $b_*$ be the unique solution of $\kappa(b_*)=K_c$. For $0<b<b_*$, all $\Lambda$ and all $S$,
$$W_{\Lambda,b}(S)\le e^{-s(b)|S|},\qquad s(b)=\frac{2(\kappa(b)-K_c)^2}{\kappa(b)}>0 .$$
The same holds with $K_c$ replaced by $K_1=0.252731\ldots$ (half the lattice Green integral) for all $b$ with $\kappa(b)>K_1$, in particular for $0<b\le1.5290$. In this form every constant is proved.

**Theorem 3 (two sides, and the 2D bound).** For all $b>0$: $W_{\Lambda,b}(S)\ge e^{-2\kappa(b)|S|}$. For $\kappa(b)>\frac12\log(1+\sqrt2)$, that is for $b\le0.9116$, also $W_{\Lambda,b}(S)\le e^{-s_2(b)|S|}$ with $s_2(b)=2\kappa(b)-\log\coth\kappa(b)>0$.

**Proposition 4.** $I_1(b)/I_0(b)<\tanh(b/2)$ for all $b>0$. So $\kappa(b)$ is larger than $\operatorname{artanh}(e^{-b})$, the Ising coupling that comes out if one first replaces U(1) by its subgroup $\mathbb{Z}_4$.

**Corollary 5 (groups containing the scalars).** Let $G\subseteq U(n)$ be a closed group that contains all scalars of modulus one, with weight $\exp(\beta\sum_p\operatorname{Re}\operatorname{Tr}U_p)$ on $\Lambda$. Then $|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|\le n\,W_{\Lambda,n\beta}(C)$, so Theorems 1 to 3 at $b=n\beta$ bound rectangular loops of $G$.

Theorem 2 has no prefactor and no perimeter term. That feature is not special to this proof. For this model it follows from reflection positivity as soon as an asymptotic area law is known. The content is the value of the rate and the range of $b$.

## 1. Facts that are quoted

(Q1) *Ginibre's inequality* (Commun. Math. Phys. 16 (1970) 310, in the form (2.1) of arXiv:2611.38488). For a probability measure proportional to $\exp(\sum_AJ_A\cos(A\cdot\phi))d\phi$ on a torus, with finitely many integer vectors $A$ and $J_A\ge0$, every $\langle\cos(B\cdot\phi)\rangle$ with $B$ an integer vector is non-negative and non-decreasing in every $J_A$.

(Q2) *Mean-field lower bound* (Duminil-Copin and Tassion, arXiv:1502.03050, Theorem 2.1 item 1). $m^*(K)^2\ge1-(K_c/K)^2$ for $K>K_c$.

(Q3) *Onsager's tension*. For the square lattice Ising model with $K>\frac12\log(1+\sqrt2)$ the quantity $\tau$ defined as above, with one periodic direction, equals $2K-\log\coth K$. Used only for $s_2$ in Theorem 3.

(Q4) *Fröhlich's comparison*, as proved in Proposition 9.1 of arXiv:2611.38488. Its statement has the constants $2n$ and $2n\beta$, and its proof gives $n$ and $n\beta$. Used only for Corollary 5.

(Q5) *Watson's integral*: $\pi^{-3}\int_{[0,\pi]^3}(3-\cos u-\cos v-\cos w)^{-1}=(18+12\sqrt2-10\sqrt3-7\sqrt6)\,\theta_3(0,e^{-\pi\sqrt6})^4=0.505462\ldots$ Used only for the number $K_1$.

## 2. Correlation lemmas for the Ising model

Let $V$ be a finite set of $\pm1$ spins. System A has couplings $J_{xy}$ and fields $h_x$. System B has couplings $J'_{xy}$ and fields $h'_x$. Assume $|J'_{xy}|\le J_{xy}$ and $|h'_x|\le h_x$. Fixed boundary spins count as fields.

**Lemma 1.** For all $x\ne y$ in $V$:

(a) $|\langle s_x\rangle_B|\le\langle s_x\rangle_A$ and $|\langle s_xs_y\rangle_B|\le\langle s_xs_y\rangle_A$.

(b) $\langle s_xs_y\rangle_A-\langle s_xs_y\rangle_B\ge\bigl|\langle s_x\rangle_B\langle s_y\rangle_A-\langle s_x\rangle_A\langle s_y\rangle_B\bigr|$.

*Proof.* Take independent copies $s$ from A and $s'$ from B, and put $p_x=s_x+s'_x$, $q_x=s_x-s'_x$. Then
$$Js_xs_y+J's'_xs'_y=\tfrac14(J+J')(p_xp_y+q_xq_y)+\tfrac14(J-J')(p_xq_y+q_xp_y),\qquad hs_x+h's'_x=\tfrac12(h+h')p_x+\tfrac12(h-h')q_x.$$
All coefficients are $\ge0$. Expand the exponential of the total energy. Every term is a product over sites of $p_x^kq_x^l$ with a non-negative coefficient. For one site, summed over the four values of $(s_x,s'_x)$: $p_xq_x=0$ always, and the sums of $p_x^k$ and of $q_x^l$ vanish for odd powers and are non-negative for even powers. So every polynomial in the $p$ and $q$ with non-negative coefficients has a non-negative expectation. Now $s_x\pm s'_x$ are $p_x$ and $q_x$, $s_xs_y+s'_xs'_y=\frac12(p_xp_y+q_xq_y)$ and $s_xs_y-s'_xs'_y=\frac12(p_xq_y+q_xp_y)$. This gives (a). For (b) note $s'_xs_y-s_xs'_y=\frac12(p_xq_y-q_xp_y)$. Since $p_xq_y$ and $q_xp_y$ have non-negative expectations, the modulus of the expectation of their difference is at most the expectation of their sum, and by independence $\langle s'_xs_y-s_xs'_y\rangle=\langle s_x\rangle_B\langle s_y\rangle_A-\langle s_x\rangle_A\langle s_y\rangle_B$. ∎

**Lemma 2.** Give the slab of Section 0 (or any finite graph with fixed boundary spins) non-negative bond couplings $J=(J_e)$. Then $Z^{+-}_J/Z^{++}_J$ is non-increasing in every $J_e$.

*Proof.* The derivative of $\log Z^{+-}_J-\log Z^{++}_J$ in $J_e$ is the difference of the expectations of the bond energy in the two systems. A bond energy is $s_xs_y$ inside, $\pm s_x$ at the boundary. System B with $+-$ boundary has the same couplings and fields of the same modulus as system A with $++$ boundary. Lemma 1(a) shows that the difference is $\le0$. ∎

**Lemma 3.** Let $Q$ be a finite box with all outside neighbours fixed to $+1$ and coupling $K>0$ on every bond. Then $\langle s_x\rangle\ge m^*(K)$ for all $x\in Q$.

*Proof.* A larger box $Q'$ with plus boundary has a smaller magnetisation at $x$. Indeed a site field $h\ge0$ added on $Q'\setminus Q$ increases it by Lemma 1(a), and $h\to\infty$ gives the box $Q$. The limit over growing boxes is $m^*(K)$ by definition of the plus state and translation invariance. ∎

## 3. Proof of Theorem 1

**Step 1. From the free box to closed 2-forms on a slab.** Rotate so that $S$ is horizontal. Let $X=T_{L_1}\times T_{L_2}\times[0,N]$ be the cell complex whose cubes are indexed by $T_{L_1}\times T_{L_2}\times\{1,\dots,N\}$, with $\Lambda$ embedded in $X$. Let $P$ be the set of plaquettes of $X$, including those in the bottom and the top plane, and
$$\mathcal G=\{F\in U(1)^P: \text{the oriented sum of }F\text{ over the boundary of every cube is }0\},$$
a compact abelian group with Haar measure $dF$.

*Restriction to $\Lambda$.* On the box $\Lambda$ every closed 2-form is $dA$ for some link field $A$, because a box is contractible. So $A\mapsto dA$ is a surjective continuous homomorphism from $U(1)^{E(\Lambda)}$ to the closed forms on $\Lambda$, and it maps Haar measure to Haar measure. The restriction $\mathcal G\to\{\text{closed forms on }\Lambda\}$ is also surjective, since $A$ extends by $0$ to $X$. It also maps Haar measure to Haar measure. Therefore $W_{\Lambda,b}(S)$ is the expectation of $\cos F(S)$ under the measure on $\mathcal G$ with density proportional to $\exp(\sum_pb_p\cos F_p)$, where $b_p=b$ on the plaquettes of $\Lambda$ and $b_p=0$ on the others.

*Torus coordinates.* Fix a vertical column of $X$ and let $\omega$ be the integer cochain that is $1$ on the horizontal plaquettes of that column in all planes $0,\dots,N$ and $0$ on all other plaquettes. It is closed. The map $U(1)^{E(X)}\times U(1)\to\mathcal G$, $(A,\varphi)\mapsto dA+\varphi\omega$, is a homomorphism. It is surjective. Let $F\in\mathcal G$ and let $\varphi$ be its sum over the bottom torus. The second homology group of $X$ is generated by the bottom torus, so $F-\varphi\omega$ vanishes on every integral 2-cycle. Hence it factors through the boundary map on 2-chains, and the resulting homomorphism on the 1-boundaries extends to all 1-chains because $U(1)$ is divisible. That extension is a link field $A$ with $dA=F-\varphi\omega$. So Haar measure on $\mathcal G$ is the image of Haar measure on a torus, and every $F_p$ and $F(S)$ is an integer combination of the torus angles.

By (Q1) the expectation of $\cos F(S)$ is non-negative and does not decrease when all $b_p$ are raised to $b$. With $\langle\cdot\rangle_X$ for the measure with $b_p=b$ on all of $P$,
$$0\le W_{\Lambda,b}(S)\le\langle\cos F(S)\rangle_X. \tag{1}$$

**Step 2. Integer heights.** The characters of $U(1)^P$ are indexed by $n\in\mathbb{Z}^P$. $\mathcal G$ is the common kernel of the characters $\partial c$, $c$ a cube. So a character $n$ is trivial on $\mathcal G$ exactly when $n$ is in the group generated by the $\partial c$, that is $n=\partial h$ with $h\in\mathbb{Z}^{\text{cubes}}$. The map $h\mapsto\partial h$ is injective, since the bottom plaquettes read off the lowest layer of $h$, and then one goes up layer by layer. Expand each $e^{b\cos F_p}$ in its Fourier series. The coefficients are positive and summable, so sums and integrals can be exchanged. With $h=0$ outside $X$ and $w(-n)=w(n)$,
$$\langle\cos F(S)\rangle_X=\frac{Z_S}{Z_\emptyset},\qquad Z_S=\sum_h\prod_{p}w\bigl((\partial h)_p-1_S(p)\bigr). \tag{2}$$
Here $(\partial h)_p$ is the difference of the heights on the two sides of $p$. For a horizontal plaquette we orient it as (height above) minus (height below). So heights live on $T_{L_1}\times T_{L_2}\times\{1,\dots,N\}$, they are $0$ in the layers $0$ and $N+1$, and $S$ is a set of vertical bonds at one level $j$, between layers $j$ and $j+1$, $0\le j\le N$. The two sums converge because each vertical chain contributes at most $(\sum_nw(n))^{N+1}$ and the lateral factors are at most $I_0(b)$.

**Step 3. Spreading the seam.** *Claim:* with $F$ the set of all $L_1L_2$ vertical bonds at level $j$,
$$\frac{Z_S}{Z_\emptyset}\le\Bigl(\frac{Z_F}{Z_\emptyset}\Bigr)^{|S|/(L_1L_2)}. \tag{3}$$
Cut the slab into the $L_1$ slices with fixed first coordinate $i$. Let $\eta_i\in\mathcal H=\mathbb{Z}^{T_{L_2}\times\{1,\dots,N\}}$ be the heights in slice $i$. Let $g(\eta)>0$ be the product of all weights of bonds inside the slice, without seam, including the bonds to the layers $0$ and $N+1$. Let $f_i(\eta)>0$ be the product over the bonds of $S$ in slice $i$ of $w(\cdot-1)/w(\cdot)$. Let $\mathcal W$ be the operator on $\ell^2(\mathcal H)$ with kernel $\prod_yw(\eta_y-\eta'_y)$. It is a convolution operator. In Fourier space it is multiplication by $\prod_ye^{b\cos\theta_y}>0$, so $\mathcal W$ is bounded and positive. Put $A_i=\mathcal W^{1/2}gf_i\mathcal W^{1/2}$. This is a positive operator with trace $\sum_\eta g(\eta)f_i(\eta)w(0)^{L_2N}<\infty$. Hence $Z_S=\operatorname{Tr}\prod_i(gf_i\mathcal W)=\operatorname{Tr}(A_1\cdots A_{L_1})$. Hölder's inequality for the Schatten norms gives
$$Z_S\le\prod_{i=1}^{L_1}\bigl(\operatorname{Tr}A_i^{L_1}\bigr)^{1/L_1}=\prod_{i=1}^{L_1}\bigl(Z_{T_{L_1}\times P_i}\bigr)^{1/L_1},$$
where $P_i\subseteq T_{L_2}$ is the set of second coordinates of the bonds of $S$ in slice $i$. Now cut the slab with seam $T_{L_1}\times P_i$ into the $L_2$ slices with fixed second coordinate. The same argument gives $Z_{T_{L_1}\times P_i}\le Z_F^{|P_i|/L_2}Z_\emptyset^{1-|P_i|/L_2}$. Multiply over $i$ and use $\sum_i|P_i|=|S|$. This is (3).

**Step 4. The full seam is a step in the boundary height.** In $Z_F$ substitute $h\to h+1$ in all layers above level $j$. All lateral weights are unchanged, the seam disappears, and the top layer $N+1$ now has height $-1$. Reflect $h\to-h$. So $Z_F=Z^{0,1}$ and $Z_\emptyset=Z^{0,0}$, where $Z^{0,t}$ is the height partition function with height $0$ in layer $0$ and $t$ in layer $N+1$.

**Step 5. Signs around one half.** *Claim:*
$$\frac{Z^{0,1}}{Z^{0,0}}\le\frac{Z^{+-}_{L_1,L_2,N}(\kappa(b))}{Z^{++}_{L_1,L_2,N}(\kappa(b))}. \tag{4}$$
Write $h_x-\frac12=s_xa_x$ with $s_x=\pm1$ and $a_x\in\{\frac12,\frac32,\frac52,\dots\}$. This is a bijection, since $h_x-\frac12$ is never zero. The boundary heights $0$ and $1$ both have $a=\frac12$, with signs $-$ and $+$. For a bond $xy$ the height difference has modulus $|a_x-a_y|$ if $s_x=s_y$ and $a_x+a_y$ if $s_x\neq s_y$. So its weight is
$$\bigl(w(a_x-a_y)w(a_x+a_y)\bigr)^{1/2}\exp(J_{xy}s_xs_y),\qquad J_{xy}=J(a_x,a_y)=\tfrac12\log\frac{w(a_x-a_y)}{w(a_x+a_y)}.$$
Summing over the signs first, with $\Pi(a)>0$ the product of the prefactors,
$$Z^{0,1}=\sum_a\Pi(a)Z^{-+}_{J(a)},\qquad Z^{0,0}=\sum_a\Pi(a)Z^{--}_{J(a)}. \tag{5}$$
By global spin flip these are $Z^{+-}_{J(a)}$ and $Z^{++}_{J(a)}$. Lemma 4 below gives $J(a_x,a_y)\ge\kappa(b)$ for all bonds. By Lemma 2, $Z^{+-}_{J(a)}\le\rho\,Z^{++}_{J(a)}$ for every $a$, with $\rho$ the right side of (4). Insert this in (5).

**Lemma 4.** $J(a,a')\ge\kappa(b)$ for all $a,a'\in\{\frac12,\frac32,\dots\}$, with equality for $a=a'=\frac12$.

*Proof.* The sequence $w$ is log-concave: $w(n)^2\ge w(n-1)w(n+1)$. Indeed $e^{b\cos\theta}=\exp(\frac b2e^{i\theta})\exp(\frac b2e^{-i\theta})$, so $w$ is the convolution of the sequences $(b/2)^n/n!$ on $n\ge0$ and its reflection, both log-concave without gaps, and convolution preserves log-concavity. As $w$ is also even and positive, $w(n)/w(n+1)$ is non-decreasing in $n$, and $w$ is non-increasing on $n\ge0$. Let $a\ge a'$, $d=a-a'\ge0$. Then $a+a'=d+2a'$ with $2a'\ge1$ an integer, so
$$\frac{w(a-a')}{w(a+a')}\ge\frac{w(d)}{w(d+1)}\ge\frac{w(0)}{w(1)}=e^{2\kappa(b)}.\qquad∎$$

(1), (2), (3), Step 4 and (4) prove the first inequality of Theorem 1.

**Lemma 5.** $\tau_N(K)$ is non-increasing in $N$, and $\tau_N(K)\ge0$.

*Proof.* In the slab with $N+1$ layers let the bonds between layer $N+1$ and the fixed layer $N+2$ have coupling $J\ge K$. By Lemma 2 the ratio $Z^{+-}/Z^{++}$ does not increase in $J$. As $J\to\infty$, after dividing numerator and denominator by the same factor $e^{JL_1L_2}$, the layer $N+1$ becomes fixed to the boundary value and the ratio tends to that of the slab with $N$ layers, because the lateral bonds in the frozen layer cancel. So the ratio for $N$ is at most the ratio for $N+1$. The ratio is at most $1$, again by Lemma 2 with all couplings lowered to $0$. ∎

*End of the proof of Theorem 1.* For fixed large $N$ let $L_1=L_2\to\infty$ along a sequence that realises the limsup. Then $W_{\Lambda,b}(S)\le e^{-\tau_N(\kappa(b))|S|}\le e^{-\tau(\kappa(b))|S|}$. ∎

**Remark (other actions).** Steps 2 to 5 use only that $w$ is even, positive, summable, log-concave, and has a non-negative Fourier transform. So they hold for the Villain weight $w(n)=e^{-n^2/(2\beta_V)}$, with $\kappa=1/(4\beta_V)$.

## 4. Proof of Theorem 2

**Step 6. The derivative bound.** Fix $N$ and $\kappa=\kappa(b)$. Let $Q=\{1,\dots,L_1\}\times\{1,\dots,L_2\}\times\{1,\dots,N\}$. System A: all outside neighbours of $Q$ are $+1$. System B: layer $0$ is $+1$, layer $N+1$ is $-1$, and there are no bonds through the four side faces. Both have coupling $u$. Going from the periodic slab with $+-$ boundary to B removes $(L_1+L_2)N$ bonds. Going from the periodic slab with $++$ boundary to A removes the same number and adds $2(L_1+L_2)N$ boundary bonds. Each such change alters $\log Z$ by at most $u$. So
$$\log\frac{Z^{+-}_{L_1,L_2,N}(\kappa)}{Z^{++}_{L_1,L_2,N}(\kappa)}\le4(L_1+L_2)N\kappa-D(\kappa),\qquad D(u)=\log\frac{Z_A(u)}{Z_B(u)}. \tag{6}$$
$D(0)=0$, since both partition functions are $2^{|Q|}$ at $u=0$. $D'(u)$ is the sum over bonds of the energy in A minus the energy in B. The bonds through the side faces give $\langle s_x\rangle_A\ge0$, and the lateral bonds inside $Q$ give $\ge0$ by Lemma 1(a). Consider a vertical column. Write $\alpha_z=\langle s_z\rangle_A$ and $\langle s_z\rangle_B=r_z\alpha_z$, with $\alpha_0=\alpha_{N+1}=1$, $r_0=1$, $r_{N+1}=-1$. For $u>0$ all $\alpha_z$ are positive. Lemma 1(b), which is an equality for the two end bonds, gives for the bond between $z$ and $z+1$ a contribution of at least $\alpha_z\alpha_{z+1}|r_z-r_{z+1}|$. By Lemma 3, $\alpha_z\ge m^*(u)$. So the column contributes at least $m^*(u)^2\sum_{z=0}^N|r_z-r_{z+1}|\ge2m^*(u)^2$. There are $L_1L_2$ columns, hence
$$D(\kappa)\ge2L_1L_2\int_0^\kappa m^*(u)^2du. \tag{7}$$

**Step 7. The integral.** Let $\kappa>K_c$. By (Q2),
$$2\int_{K_c}^\kappa m^*(u)^2du\ge2\int_{K_c}^\kappa\Bigl(1-\frac{K_c^2}{u^2}\Bigr)du=2\Bigl(\kappa-2K_c+\frac{K_c^2}{\kappa}\Bigr)=\frac{2(\kappa-K_c)^2}{\kappa}=s(b).$$
With Theorem 1, (6) and (7), $W_{\Lambda,b}(S)\le\exp\bigl(-|S|\,[s(b)-4N\kappa(L_1+L_2)/(L_1L_2)]\bigr)$. The left side does not depend on $L_1,L_2$. Let $L_1=L_2\to\infty$ with $N$ fixed. This gives $W_{\Lambda,b}(S)\le e^{-s(b)|S|}$.

**The range of $b$.** $I_0'=I_1$ and $I_1(b)/I_0(b)$ is the mean of $\cos\theta$ under the density proportional to $e^{b\cos\theta}$. Its derivative in $b$ is the variance of $\cos\theta$, which is positive. It tends to $0$ as $b\to0$ and to $1$ as $b\to\infty$. So $\kappa$ is strictly decreasing from $\infty$ to $0$, $b_*$ is unique, and $\kappa(b)>K_c$ exactly for $b<b_*$.

**Replacing $K_c$ by $K_1$.** For fixed $\kappa$ the function $c\mapsto2(\kappa-c)^2/\kappa$ is decreasing on $0<c<\kappa$. So any upper bound for $K_c$ below $\kappa(b)$ may be used.

**Lemma 6.** $K_c\le K_1:=\frac12\,(2\pi)^{-3}\int_{[-\pi,\pi]^3}\frac{dk}{3-\cos k_1-\cos k_2-\cos k_3}$.

*Proof.* This is the infrared bound of Fröhlich, Simon and Spencer. The proof is written out to fix the constant. Let $T$ be the torus $(\mathbb{Z}/L)^3$, $L\ge4$ even, with coupling $K$. For real numbers $\ell=(\ell_e)$ on the oriented bonds put $Z(\ell)=\sum_s\exp(-\frac K2\sum_{e=xy}(s_x-s_y+\ell_e)^2)$.

*Gaussian domination: $Z(\ell)\le Z(0)$.* $Z$ is continuous and tends to $0$ as $|\ell|\to\infty$, since the spins are bounded. So it has a maximiser. Take one with the largest number of bonds with $\ell_e=0$. Suppose $\ell_e\ne0$ for some bond $e$. Cut the torus by the pair of planes orthogonal to $e$ that bisects $e$ and the opposite bonds. For every crossing bond use $e^{-\frac K2(\alpha-\beta)^2}=\int\gamma(dt)e^{it\alpha}e^{-it\beta}$ with a centred Gaussian probability measure $\gamma$, where $\alpha=s_x+\ell_e$ and $\beta=s_y$. This writes $Z(\ell)=\int\gamma^{\otimes}(dt)\,\mathcal A(t)\overline{\mathcal B(t)}$ with $\mathcal A$ and $\mathcal B$ depending on the two halves. The factors $e^{it\ell_e}$ have modulus one. By Cauchy-Schwarz $Z(\ell)^2\le Z(\ell^{(1)})Z(\ell^{(2)})$, where $\ell^{(1)}$ and $\ell^{(2)}$ are the reflections of $\ell$ from one half to the other, with $\ell=0$ on all crossing bonds. (The orientation of a reflected bond is reflected too, so $(s_x-s_y+\ell)^2$ goes to the same form.) Both are then maximisers. If $c_0$ of the $c$ crossing bonds and $n_1,n_2$ bonds in the two halves had $\ell=0$, the two new configurations have $c+2n_1$ and $c+2n_2$ zeros. Their mean is $c+n_1+n_2>c_0+n_1+n_2$, because $c_0<c$. This contradicts the choice of $\ell$. So the maximiser is $\ell=0$.

*Infrared bound.* Expand $Z(\varepsilon\ell)\le Z(0)$ to second order in $\varepsilon$. The first order vanishes by the symmetry $s\to-s$, and the second order gives $K\langle(\sum_e(s_x-s_y)\ell_e)^2\rangle\le\sum_e\ell_e^2$. The same holds for complex $\ell$ with moduli. Take $\ell_e=v_x-v_y$ with $v_x=e^{ik\cdot x}$, $k\ne0$, and $E(k)=2\sum_i(1-\cos k_i)$. Then $\sum_e(s_x-s_y)\ell_e=E(k)\sum_xs_xv_x$ and $\sum_e|\ell_e|^2=E(k)L^3$. So $\hat c(k):=L^{-3}\langle|\sum_xs_xe^{ik\cdot x}|^2\rangle\le\frac1{K\,E(k)}$.

*Long-range order.* By Parseval $L^{-3}\sum_k\hat c(k)=1$, so
$$\Bigl\langle\Bigl(L^{-3}\sum_xs_x\Bigr)^2\Bigr\rangle=L^{-3}\hat c(0)\ge1-\frac1{K}L^{-3}\sum_{k\ne0}\frac1{E(k)}\longrightarrow1-\frac{K_1}K\qquad(L\to\infty).$$
The sums converge to the integral, because $1/E(k)\le C|k|^{-2}$ is integrable in three dimensions. On the other hand take $x,y$ with disjoint boxes of radius $r$ around them that do not touch. Lemma 1(a), with infinite fields on all spins outside the two boxes, gives $\langle s_xs_y\rangle_T\le\langle s_0\rangle^+_{r}\langle s_0\rangle^+_{r}$, where $\langle\cdot\rangle^+_r$ is the box of radius $r$ with plus boundary. The remaining pairs are a fraction $O(r^3/L^3)$. So $1-K_1/K\le(\langle s_0\rangle_r^+)^2$, and $r\to\infty$ gives $m^*(K)^2\ge1-K_1/K$. This is positive for $K>K_1$, so $K_c\le K_1$. ∎

By (Q5) and interval arithmetic $0.25273100<K_1<0.25273101$, and $\kappa(1.5290)>K_1>\kappa(1.5291)$ (`verify.py`, claim 2). So the certified form covers $0<b\le1.5290$. With the Monte Carlo value $K_c=0.221654626(5)$ of arXiv:1806.03558, $1.7003<b_*<1.7004$ (claim 3). ∎

## 5. Proof of Theorem 3

*Lower bound on the loop.* By (Q1), applied on the free box with its link angles, $W_{\Lambda,b}(S)$ does not increase when the couplings of all plaquettes outside $S$ are lowered to $0$. The map from link fields to $(\theta_p)_{p\in S}$ is a surjective homomorphism onto $U(1)^S$, since the planar set $S$ carries no closed surface. Explicitly, order the plaquettes of $S$ by one coordinate of the plane. Each plaquette then has a link that no earlier plaquette contains. So under the remaining measure the $\theta_p$, $p\in S$, are independent with density proportional to $e^{b\cos\theta}$, and the expectation of $\cos\theta_S$ is $(I_1/I_0)^{|S|}=e^{-2\kappa(b)|S|}$.

*The 2D upper bound.* In the slab of Theorem 1 lower to $0$ the coupling of all bonds in direction 1. By Lemma 2 the ratio $Z^{+-}/Z^{++}$ does not decrease, and it becomes the $L_1$-th power of the ratio of a two-dimensional strip $T_{L_2}\times\{1,\dots,N\}$. So $W_{\Lambda,b}(S)\le(Z^{+-}_{2D}/Z^{++}_{2D})^{|S|/L_2}$. Let $L_2\to\infty$ and then use that the strip tension is non-increasing in $N$ (the proof of Lemma 5 works in every dimension), with the limit given by (Q3). The rate $2\kappa-\log\coth\kappa$ is increasing in $\kappa$ and vanishes at $\kappa=\frac12\log(1+\sqrt2)$. Its sign change as a function of $b$ is between $0.9116$ and $0.9117$ (claim 5). ∎

So for the string tension $\sigma(b)=\liminf-\frac1{RT}\log W$ this gives $\max(s,s_2)\le\sigma\le2\kappa$ where the lower ends apply. As $b\to0$, $2\kappa-s_2=\log\coth\kappa\to0$, so the two sides meet to leading order at strong coupling.

## 6. Proof of Proposition 4

Put $r=I_1/I_0$ and $t=\tanh(b/2)$. From $I_0'=I_1$ and $I_1'=I_0-I_1/b$, $r'=1-r^2-r/b$. Also $t'=(1-t^2)/2$. The series are $r=\frac b2-\frac{b^3}{16}+O(b^5)$ and $t=\frac b2-\frac{b^3}{24}+O(b^5)$, so $t>r$ for small $b>0$. Suppose $t=r$ at some first $b>0$. There $t'-r'\le0$. But at such a point
$$t'-r'=\frac tb-\frac{1-t^2}2=\frac{\tanh(b/2)}b-\frac1{2\cosh^2(b/2)}=\frac{\sinh b-b}{2b\cosh^2(b/2)}>0,$$
a contradiction. So $r<t$ for all $b>0$, and $e^{-2\operatorname{artanh}(e^{-b})}=\tanh(b/2)$ gives the statement on the couplings. ∎

For comparison: the dual weights of $\mathbb{Z}_4$ with the Wilson action are proportional to $(1,t,t^2,t)$, and the argument of Step 5 with heights modulo 4 then has the constant coupling $\operatorname{artanh}(e^{-b})$. This is the known equivalence of the $\mathbb{Z}_4$ model with two Ising models. It would give an area law for $b<1.5229$ with the Monte Carlo $K_c$ (claim 4), against $b<1.7003$ here.

## 7. Proof of Corollary 5

(Q4) gives $|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|\le n\,W_{\Lambda,n\beta}(C)$. Insert Theorems 1 to 3. For $n=2$ the certified range $n\beta\le1.5290$ is $\beta\le0.7645$ (claim 6). ∎

## 8. What stays open

The method gives nothing for $b\ge b_*$, because the bound $J\ge\kappa(b)$ is used at its worst value $a=a'=\frac12$ on all bonds. The problem asks for every $b>0$. For large $b$ this text adds nothing to the claimed theorem of arXiv:2611.38488, and it does not verify that theorem. The rate $s(b)$ vanishes at $b_*$ although the true tension is expected to stay positive.

````

### TOOL RESULT  2026-12-29T01:27:54

````
File created successfully at: /WORK/PC-8100028/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-29T01:28:27

````
command:
cd /WORK/PC-8100028; cat > out/src_mc.tmp <<'E'
E
rm out/src_mc.tmp
cat > out/src/link_mc.py <<'E'
"""Independent illustration: Metropolis on link angles of a free box with 2x2x2 cubes (3x3x3 sites).
No duality, no heights. Compares measured loops with the bounds of proof.md. Usage: python3 -I link_mc.py b seed"""
import sys, math, itertools, numpy as np
from scipy.special import iv
b = float(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
sites = list(itertools.product(range(3), repeat=3)); link = {}
step = lambda x, m: tuple(x[i] + (i == m) for i in range(3))
for x in sites:
    for m in range(3):
        if x[m] < 2: link[x, m] = len(link)
plaq = []
for x in sites:
    for m in range(3):
        for n in range(m + 1, 3):
            if x[m] < 2 and x[n] < 2:
                plaq.append(((link[x, m], 1), (link[step(x, m), n], 1), (link[step(x, n), m], -1), (link[x, n], -1)))
M = np.zeros((len(plaq), len(link)))
for i, p in enumerate(plaq):
    for l, s in p: M[i, l] = s
R = 4000; A = np.zeros((R, len(link))); touch = [np.nonzero(M[:, l])[0] for l in range(len(link))]
def loop(z, r, t):
    v = np.zeros(len(link))
    for i in range(r): v[link[(i, 0, z), 0]] += 1; v[link[(i, t, z), 0]] -= 1
    for k in range(t): v[link[(r, k, z), 1]] += 1; v[link[(0, k, z), 1]] -= 1
    return v
loops = {(z, r, t): loop(z, r, t) for z in (0, 1) for r, t in ((1, 1), (2, 1), (2, 2))}
acc = {k: [] for k in loops}; P = A @ M.T
for sweep in range(1300):
    for l in range(len(link)):
        d = rng.uniform(-2.2, 2.2, R) / max(1, b ** .5); T = touch[l]; new = P[:, T] + d[:, None] * M[T, l]
        ok = np.log(rng.random(R)) < b * (np.cos(new) - np.cos(P[:, T])).sum(1)
        A[:, l] += ok * d; P[:, T] = np.where(ok[:, None], new, P[:, T])
    if sweep >= 300 and sweep % 5 == 0:
        for k, v in loops.items(): acc[k].append(np.cos(A @ v))
kap = .5 * math.log(iv(0, b) / iv(1, b)); K1 = .25273101; s = 2 * (kap - K1) ** 2 / kap if kap > K1 else 0
for k, v in acc.items():
    c = np.array(v).mean(0); m, e = c.mean(), c.std() / R ** .5; a = k[1] * k[2]
    print("b=%.1f level %d %dx%d  W=%.5f +- %.5f   lower %.5f  upper %.5f  %s" % (b, *k, m, e, math.exp(-2 * kap * a), math.exp(-s * a), "ok" if math.exp(-2 * kap * a) - 4 * e <= m <= math.exp(-s * a) + 4 * e else "VIOLATION"))
E
for b in 0.5 1.0 1.4; do python3 -I out/src/link_mc.py $b 7 > out/runs/link_mc_$b.log 2>&1 & done
cat > probe/cmp.py <<'E'
import re,importlib.util,sys,io,contextlib,math
src=open(sys.argv[1]).read().split("# ================================================================= run")[0]
g={}; exec(compile(src,'v','exec'),g)
for b in (0.5,1.0,1.4):
    d=g['box_loops'](2,2,2,b,5); 
    # order: j,i0,i1,k0,k1
    it=iter(d); r={}
    for j in range(3):
        for i0 in range(2):
            for i1 in range(i0,2):
                for k0 in range(2):
                    for k1 in range(k0,2):
                        a,f=next(it)
                        if i0==0 and k0==0: r[j,i1+1,k1+1]=math.exp(-f)
    print(b,{k:round(v,5) for k,v in r.items() if k[0]<2 and k[1:] in((1,1),(2,1),(2,2))})
E
python3 -I probe/cmp.py out/verify.py & 
python3 -I - input/related_issues.json <<'E'
import json,sys,re
d=json.load(open(sys.argv[1])); d=d if isinstance(d,list) else list(d.values())
for x in d:
    t=json.dumps(x); n=x.get('number') or x.get('issue')
    print(n,[m.group(0)[:260] for m in re.finditer(r'[^.]{0,120}(sigma\(b\)|sigma\(1\)|string tension|every coupling)[^.]{0,140}',t)][:5])
E
wait; cat out/runs/link_mc_*.log
````

### TOOL RESULT  2026-12-29T01:29:11

````
4338 ['": "[PC-141] Solution: YM-B18 \\u2014 independent verification of the Lean proof of 3D U(1) Wilson-action confinement at every coupling", "labels": ["type:solution", "no-checker", "accepted"], "author": "itsalissonsilva", "created": "2026-12-20T17:26:26Z", "sta', 'dy": "Problem: PC-141 Yang\\u2013Mills existence and mass gap \\u2014 block YM-B18 \\"3D U(1) Wilson-action confinement at every coupling\\" (https://openrsi', ' Tomar, Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling: https://arxiv']
7343 [' Problem\\n\\nPC-141\\n\\n### Which open part does this address?\\n\\n`YM-B18` \\u2014 *3D $U(1)$ Wilson-action confinement at every coupling*\\n\\n### Earlier submissions this builds on\\n\\nBuilds on Physics Commons issue #4338 (independent Lean 4', '0424$) | Existential only (#4338); Tomar freezes $\\\\sigma(b) = \\\\sigma(b_0) < 10^{-400}$ for $b < b_0(K)$ with $c = c_N + 10$, $R_1 \\\\gg 1$ | Theorem 1: $\\\\le \\\\frac{729}{1024}(\\\\alpha_9 S(b))^{RT}$, ']
7432 ['foundation/openrsi-physics/#commons/p/PC-000141) (Roadmap node **YM-B18**: *3D U(1) Wilson-action confinement at every coupling*)\\n\\n### Which open part does this address?\\n\\nRoadmap node **`YM-B18`** (*Reproduce the formal checks or sharpen the string-tension', 'es used\\n\\n- Tejasvi Singh Tomar, *Area law for three-dimensional $U(1)$ lattice gauge theory with the Wilson action at every coupling*, arXiv:2611', 'ommons Issue `#4338` (*YM-B18 \\u2014 independent verification of the Lean proof of 3D U(1) Wilson-action confinement at every coupling*) and Issue `#7343` (*Non-asymptotic c=0 strong-coupling area law, Wilson-vs-Villain crossover, K_*=377']
8703 ['foundation/openrsi-physics/#commons/p/PC-000141) (roadmap block **`YM-B18`**: *3D U(1) Wilson-action confinement at every coupling*)\\n\\n### Which open part does this address?\\n\\nThis is a **partial result** toward **PC-141** (block **`YM-B18`**)', ' Tomar, *Area law for three-dimensional $U(1)$ lattice gauge theory with the Wilson action at every coupling*, `arXiv:2611']
0.5 {(0, 1, 1): 0.24327, (0, 2, 1): 0.05919, (0, 2, 2): 0.0035, (1, 1, 1): 0.24404, (1, 2, 1): 0.05957, (1, 2, 2): 0.00355}
1.0 {(0, 1, 1): 0.45987, (0, 2, 1): 0.21239, (0, 2, 2): 0.04566, (1, 1, 1): 0.47226, (1, 2, 1): 0.22471, (1, 2, 2): 0.05152}
1.4 {(0, 1, 1): 0.60606, (0, 2, 1): 0.37155, (0, 2, 2): 0.14275, (1, 1, 1): 0.63432, (1, 2, 1): 0.40916, (1, 2, 2): 0.17521}
[1]   Done                    python3 -I out/src/link_mc.py $b 7 > out/runs/link_mc_$b.log 2>&1
[2]   Done                    python3 -I out/src/link_mc.py $b 7 > out/runs/link_mc_$b.log 2>&1
[3]-  Done                    python3 -I out/src/link_mc.py $b 7 > out/runs/link_mc_$b.log 2>&1
[4]+  Done                    python3 -I probe/cmp.py out/verify.py
b=0.5 level 0 1x1  W=0.24260 +- 0.00076   lower 0.24250  upper 0.55646  ok
b=0.5 level 0 2x1  W=0.05864 +- 0.00080   lower 0.05881  upper 0.30964  ok
b=0.5 level 0 2x2  W=0.00421 +- 0.00080   lower 0.00346  upper 0.09588  ok
b=0.5 level 1 1x1  W=0.24529 +- 0.00075   lower 0.24250  upper 0.55646  ok
b=0.5 level 1 2x1  W=0.05969 +- 0.00080   lower 0.05881  upper 0.30964  ok
b=0.5 level 1 2x2  W=0.00435 +- 0.00079   lower 0.00346  upper 0.09588  ok
b=1.0 level 0 1x1  W=0.45960 +- 0.00066   lower 0.44639  upper 0.89368  ok
b=1.0 level 0 2x1  W=0.21229 +- 0.00077   lower 0.19926  upper 0.79867  ok
b=1.0 level 0 2x2  W=0.04565 +- 0.00080   lower 0.03971  upper 0.63787  ok
b=1.0 level 1 1x1  W=0.47162 +- 0.00065   lower 0.44639  upper 0.89368  ok
b=1.0 level 1 2x1  W=0.22403 +- 0.00077   lower 0.19926  upper 0.79867  ok
b=1.0 level 1 2x2  W=0.05052 +- 0.00080   lower 0.03971  upper 0.63787  ok
b=1.4 level 0 1x1  W=0.60648 +- 0.00055   lower 0.57042  upper 0.99445  ok
b=1.4 level 0 2x1  W=0.37182 +- 0.00069   lower 0.32538  upper 0.98892  ok
b=1.4 level 0 2x2  W=0.14397 +- 0.00077   lower 0.10587  upper 0.97797  ok
b=1.4 level 1 1x1  W=0.63444 +- 0.00054   lower 0.57042  up
[... 165 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:30:06

````
command:
cd /WORK/PC-8100028; D=/PAPERS; grep -n -i "Z_\?.\?4.*decoupled\|two decoupled\|0\.7614" $D/2402.06374.txt | cut -c1-350 | head -5
cat > out/README.md <<'E'
# PC-141, block YM-B18: the 3D U(1) string tension is at least an Ising interface tension

**Partial result.** The block asks for an area law at every coupling $b>0$ and invites sharper string-tension bounds.
This is a sharper bound on a bounded range of $b$, with a complete proof. It does not cover large $b$.

## Result

Compact U(1) on $\mathbb{Z}^3$, weight $\exp(b\sum_p\cos\theta_p)$, any free finite box, $C$ any coordinate rectangle $R\times T$ in it with $R,T\ge1$. Put $\kappa(b)=\frac12\log(I_0(b)/I_1(b))$ with Bessel functions $I_0,I_1$.

- **Comparison.** $0\le\langle\cos\theta_C\rangle\le\exp(-\tau(\kappa(b))RT)$ for every $b>0$, where $\tau(K)$ is the interface tension of the 3D Ising model at coupling $K$.
- **Explicit form.** $\langle\cos\theta_C\rangle\le\exp(-s(b)RT)$ with $s(b)=2(\kappa(b)-K_c)^2/\kappa(b)$ as long as $\kappa(b)>K_c$, the critical Ising coupling. With the Monte Carlo value of $K_c$ this is $b<1.7003$.
- **Form with proved constants only.** $K_c$ may be replaced by $K_1<0.25273101$. This covers $0<b\le1.5290$.
- **Other side.** $\langle\cos\theta_C\rangle\ge\exp(-2\kappa(b)RT)$ for every $b>0$.

Lower bounds for the tension (rounded down):

| b | with $K_1$ (proved) | with $K_c\le0.221655$ (Monte Carlo) |
|---|---|---|
| 0.3 | 1.0312 | 1.1246 |
| 0.5 | 0.5861 | 0.6688 |
| 0.88 | 0.1802 | 0.2398 |
| 1.0 | 0.1124 | 0.1635 |
| 1.2 | 0.0395 | 0.0755 |
| 1.4 | 0.0055 | 0.0248 |
| 1.5 | 0.00027 | 0.0105 |

## Idea

By duality the loop is a ratio of partition functions of integer heights $h$. A trace inequality spreads the seam over a whole plane, where it becomes a boundary step from height 0 to height 1. Write $h-\frac12=s\,a$ with a sign $s$ and $a>0$. Given $a$, the signs are an Ising ferromagnet, and log-concavity of $n\mapsto I_n(b)$ shows that every coupling is at least $\kappa(b)$. Correlation inequalities do the rest.

## Claims

1. Comparison theorem at $\kappa(b)$. Proved in `proof.md`, Section 3. The program tests its two inequalities exactly on small systems.
2. Explicit area law with proved constants for $0<b\le1.5290$. Proved in Section 4. The program certifies the numbers.
3. The range $b<1.7003$ and the rates for $K_c$ in $[0.221654,0.221655]$. This interval is a Monte Carlo value, not a theorem.
4. $I_1(b)/I_0(b)<\tanh(b/2)$ for all $b>0$. So the bound is stronger than the one through the subgroup $\mathbb{Z}_4$. Proved in Section 6.
5. The two-sided bound, and the rate $2\kappa-\log\coth\kappa$ from the 2D Ising model for $b\le0.9116$. Proved in Section 5, with Onsager's formula quoted.
6. For closed groups $G\subseteq U(n)$ that contain the scalars, the same bounds with prefactor $n$ at $b=n\beta$. Proved in Section 7 from a quoted comparison of Fröhlich.

## Reproduce

`python3 -I verify.py` in this folder. Python 3.12, numpy, mpmath, about 30 seconds on one core. The output is in `check_output.txt`. A PASS line covers what its text says. The theorems rest on `proof.md`. `src/link_mc.py` is an independent Monte Carlo illustration on link angles (output in `runs/`), not evidence for the proof.

## What is known and what is new

- Area law at every $b$ with very small constants: claimed by Tomar, arXiv:2611.38488 (not verified here). Issue #7432 enlarges its constants at large $b$.
- Strong coupling: issue #7343 ($b\le0.0424$) and issue #8703 ($b\le0.480$, with a perimeter constant). Slicing to the 2D XY model (arXiv:2602.00436 has the slicing) together with the Aizenman-Simon rotor comparison should reach about $b<0.88$. That is a short composition, and we have not found it written down.
- **Closest earlier result**: the area law of the 3D $\mathbb{Z}_2$ gauge model below its critical point with tension equal to the Ising surface tension, by Lebowitz and Pfister 1981, as described in arXiv:2509.02850 (Theorems 8.2 and 9.1). The derivative bound of our Section 4 is theirs. The step from $\mathbb{Z}_4$ to $\mathbb{Z}_2$ is also known (Grosse, Lang, Nicolai 1981, and arXiv:2402.06374). With Fröhlich's comparison from 1979 these suggest a U(1) bound for $b<1.5229$.
- New here: the direct sign decomposition of the U(1) heights with the coupling $\kappa(b)$, the inequality between the U(1) tension and the Ising tension at that coupling, and the closed formula. We found no earlier explicit bound for $0.88<b<1.70$.
- The absence of a prefactor and of a perimeter term is a standard effect of reflection positivity and is not claimed as an advance.

## What stays open

Every $b\ge1.7004$ (with proved constants every $b\ge1.5291$). The bound is not sharp near the end of its range, where it tends to 0. The verification of the all-coupling theorem of arXiv:2611.38488 is not addressed.
E
cat > out/sources.md <<'E'
# Sources opened

- T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488. Definition 1.1, inequality (2.1), Theorem 2.1, Section 1.2, Proposition 9.1 with proof. Used for the model, Ginibre's inequality and the U(n) comparison.
- H. Duminil-Copin and V. Tassion, arXiv:1502.03050, https://arxiv.org/abs/1502.03050. Theorem 2.1. Used for the lower bound on the magnetisation.
- Geometric analysis of Ising models, Part III, arXiv:2509.02850, https://arxiv.org/abs/2509.02850. Section 8.1, Theorem 8.2, Section 9. Used for the definition of the surface tension and for the description of the results of Lebowitz and Pfister.
- M. Biskup, Reflection positivity and phase transitions in lattice spin models, arXiv:math-ph/0610025, https://arxiv.org/abs/math-ph/0610025. Sections 3.1 to 3.3. Background on the infrared bound. Read with its Hamiltonian (3.1), the constant in (3.16) came out as half of the one we derive, so the bound is proved in full in `proof.md`, and a small torus test in `verify.py` confirms that our constant cannot be halved.
- A. M. Ferrenberg, J. Xu, D. P. Landau, arXiv:1806.03558, https://arxiv.org/abs/1806.03558. Abstract. Monte Carlo value K_c = 0.221654626(5).
- Watson's triple integrals, MathWorld, https://mathworld.wolfram.com/WatsonsTripleIntegrals.html. Closed forms of the third integral.
- Recent results of multimagnetical simulations of the Ising model, arXiv:hep-lat/9207007, https://arxiv.org/abs/hep-lat/9207007. Its statement of Onsager's formula for the 2D surface tension.
- D. van Engelenburg and M. Lis, arXiv:2110.09465, https://arxiv.org/abs/2110.09465. Section 2.2. Absolute-value FKG property of the same Bessel heights, the closest use of the absolute value of these heights. It is not used in the proof.
- A short proof of confinement in three-dimensional lattice gauge theories with a central U(1), arXiv:2602.00436, https://arxiv.org/abs/2602.00436. Abstract. Comparison.
- Deconfinement transitions in three-dimensional compact lattice Abelian Higgs models with multiple-charge scalar fields, arXiv:2402.06374, https://arxiv.org/abs/2402.06374. The relation between the Z4 and Z2 gauge models. Comparison.
- J. Froehlich, Phys. Lett. B 83 (1979) 195, abstract at https://inspirehep.net/literature/145898. Only the abstract was available.
- Equivalence of the Z(4) and Z(2) x Z(2) lattice gauge theories (Grosse, Lang, Nicolai), abstract at https://inspirehep.net/literature/155673. Only the abstract was available.
- S. Nossin, Zenodo record 25578167, https://zenodo.org/records/25578167. Description only. Villain action, electric flux, no explicit constants.
- Issues #4338, #7343, #7432, #8703 on this block. Comparison only.

Not available to us: the paper of Lebowitz and Pfister (Phys. Rev. Lett. 46 (1981) 1031) and the full texts of the two 1979 to 1981 papers above.
E
cat > notes_add.tmp <<'E'
## Self-review checklist (all done 2026-12-29)
- Directions: s decreases in K_c so upper bounds K1, 0.221655 used for lower rates. Z4 comparison uses K_c lower end for its upper value. b1 bracket both sides. Table P1/PC rounded down, tested against printed digits. K1 printed as open interval, tested.
- Theta tail 2(q^9+q^16+..)<3q^9 upper. Bessel tail geometric, rational. Gamma form at 50 digits inside K1 interval.
- PASS meaning: claims 1,2,5,6 texts say what rests on proof/quotes. Claim 3 says Monte Carlo K_c.
- Lemma ends: j=0, j=N (seam on boundary bond), N=1, a=a'=1/2 equality, u=0 all fine. L>=3 periodic.
- Model: same free box, same loop, each plaquette once. Independent link-angle MC agrees with duality to about 1.6 sigma or better, 18 loops.
- Claim type partial result. Closest: Lebowitz-Pfister Z2 via 2509.02850, named.
E
cat notes_add.tmp >> notes.md; rm notes_add.tmp
python3 -I - <<'E'
import json
r={
[setup field],"claim":"partial result",
"title":"3D U(1) string tension >= 3D Ising interface tension at K = log(I0/I1)/2, explicit area law for b <= 1.529",
"open_part":"PC-141, block YM-B18, the part that asks to sharpen the string-tension bound for the 3D U(1) Wilson action, uniformly in free finite boxes. It covers the bounded range b <= 1.5290 (b < 1.7003 with the Monte Carlo value of the Ising critical coupling), not every b.",
"builds_on":"None",
"result":"For compact U(1) on the 3D lattice with weight exp(b sum cos theta_p), let kappa(b) = (1/2) log(I_0(b)/I_1(b)). For every b > 0, every free finite box and every R x T rectangle in it, the Wilson loop is at most exp(-tau(kappa(b)) RT), where tau(K) is the interface tension of the 3D Ising model at coupling K. This gives the closed bound exp(-s(b) RT) with s(b) = 2 (kappa(b) - K_c)^2 / kappa(b) while kappa(b) > K_c, the critical Ising coupling. With the proved bound K_c <= K_1 < 0.25273101 in place of K_c, all constants are rigorous and the range is 0 < b <= 1.5290, for example tension at least 0.5861 at b = 0.5, 0.1124 at b = 1 and 0.0183 at b = 1.3. With the Monte Carlo value K_c in [0.221654, 0.221655] the range is b < 1.7003 and the rate at b = 1 is at least 0.1635. In the other direction the loop is at least exp(-2 kappa(b) RT) for every b > 0. The same bounds hold with prefactor n for closed subgroups of U(n) that contain the scalars, at b = n beta. Large b is not covered.",
"checker_note":"The theorems are proved in proof.md. verify.py tests the two key inequalities in exact rational arithmetic on small systems, certifies all printed constants with interval arithmetic, and includes negative controls.",
"sources":[
"T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488, model, Ginibre inequality (2.1), Theorem 2.1, Proposition 9.1",
"H. Duminil-Copin and V. Tassion, arXiv:1502.03050, https://arxiv.org/abs/1502.03050, Theorem 2.1, magnetisation bound",
"Geometric analysis of Ising models, Part III, arXiv:2509.02850, https://arxiv.org/abs/2509.02850, Theorems 8.2 and 9.1, surface tension and the results of Lebowitz and Pfister",
"M. Biskup, arXiv:math-ph/0610025, https://arxiv.org/abs/math-ph/0610025, Section 3, background on the infrared bound",
"A. M. Ferrenberg, J. Xu, D. P. Landau, arXiv:1806.03558, https://arxiv.org/abs/1806.03558, Monte Carlo value of K_c",
"MathWorld, Watson's Triple Integrals, https://mathworld.wolfram.com/WatsonsTripleIntegrals.html, closed form of the lattice Green integral",
"arXiv:hep-lat/9207007, https://arxiv.org/abs/hep-lat/9207007, Onsager's formula for the 2D surface tension",
"D. van Engelenburg and M. Lis, arXiv:2110.09465, https://arxiv.org/abs/2110.09465, absolute value of the Bessel heights, comparison only",
"arXiv:2602.00436, https://arxiv.org/abs/2602.00436, abstract, comparison only",
"arXiv:2402.06374, https://arxiv.org/abs/2402.06374, relation of the Z4 and Z2 gauge models, comparison only",
"J. Froehlich, Phys. Lett. B 83 (1979) 195, https://inspirehep.net/literature/145898, abstract only",
"Equivalence of the Z(4) and Z(2) x Z(2) lattice gauge theories, https://inspirehep.net/literature/155673, abstract only",
"S. Nossin, https://zenodo.org/records/25578167, description only, comparison"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, scipy 1.16.3 (only for the Monte Carlo illustration)",
"notes":[
"Method: dual integer heights, Schatten-Hoelder inequality to spread the seam, sign decomposition of h - 1/2 with Ising couplings at least kappa(b) by log-concavity of the Bessel weights, Lebowitz-Pfister derivative bound, Duminil-Copin and Tassion magnetisation bound",
"Hypotheses: Wilson action, dimension 3, free finite box, planar rectangle with integer sides at least 1",
"Open: all b >= 1.7004 (with proved constants all b >= 1.5291). The all-coupling theorem of arXiv:2611.38488 is not verified here",
"Closest earlier result: area law of the 3D Z2 gauge model below its critical point with the Ising surface tension (Lebowitz and Pfister 1981, as described in arXiv:2509.02850). New: the U(1) Wilson tension is bounded below by the Ising tension at kappa(b), which is stronger than going through Z4",
"Issues #7343 (b <= 0.0424), #8703 (b <= 0.480 with a perimeter constant) and #7432 (large b) are not used. No prefactor and no perimeter term is a standard effect of reflection positivity and not claimed as an advance",
"The range b < 1.7003 uses a numerical value of the Ising critical coupling"],
[setup field]}
assert len(r["title"])<=110,len(r["title"])
json.dump(r,open("out/summary.json","w"),indent=1)
E
cat > out/log.md <<E
# Log (UTC)

- 2026-12-29 01:14. Start. Read the plan, the prior-work search and the public posts on the block. No newer post on YM-B18.
- 2026-12-29. Literature: abstracts of Froehlich 1979 and of the Z4 and Z2 x Z2 equivalence. The 1981 paper of Lebowitz and Pfister could not be opened (the archive returned 404).
- 2026-12-29. Planned route: U(1) to Z4 to two Ising models. Replaced by a direct sign decomposition of the U(1) heights around 1/2. It is stronger for every b. First float test: 336 seam patterns, 0 violations.
- 2026-12-29. Constant of the infrared bound: the survey's constant, read in its own normalisation, differed from our derivation by a factor 2. Wrote out the full proof and added a torus test.
- 2026-12-29. First full run of the checker: claim 6 failed, because 1.5290/2 was compared with 0.7645 through a rounded interval. Replaced by exact fractions. Added a strip test of the quoted 2D formula. Second run: all claims pass.
- 2026-12-29. Dead ends beyond b = 1.70: using sites with |h - 1/2| > 1/2 with their worst conditional probability gains almost nothing. A bound for every b needs control up to the screening length, as in Goepfert and Mack.
- 2026-12-29. Monte Carlo on link angles in a free 2x2x2 box: agrees with the dual formula and with both bounds within the statistical error.
- $(date -u '+%Y-%m-%d %H:%M'). Repeated the search for prior work (public issue search, citing papers, web, theses, Zenodo). Nothing gives the bound. Wrote the deliverables.
E
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -1 check_output.txt) &
(python3 -I /TOOLS/list_issues.py PC-141 | grep -i -E "B18|issue\(s\)" | cut -c1-200; python3 -I /TOOLS/list_issues.py YM-B18 | cut -c1-160| head -8) & wait
grep -n ";" out/*.md out/summary.json | head; grep -n -i -E "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|8100028|attack" -r out | head; ls out out/runs out/src; date -u
````

### TOOL RESULT  2026-12-29T01:30:36

````
160:gauge model, but a particular one that is equivalent to two decoupled
295:$K_{{\mathbb{Z}}_{4}}=2K_{{\mathbb{Z}}_{2}}=0.761413292(12)$. For $Q>4$
50 issue(s) name PC-141
#11457 by TianyuCodings, 2026-12-28T07:42:44Z, labels type:solution,no-checker,accepted
  [PC-18] Solution: Stationary-mode non-existence for linearized Teukolsky perturbations of subextremal Kerr-AdS4 within the Hawking-Reall bound
  Result: We resolve the **linearized gravitational Teukolsky uniqueness problem** for four-dimensional subextremal Kerr–anti-de Sitter ($\mathrm{Kerr\text{--

1 issue(s) name PC-18
exit 0
ALL CLAIMS PASS
[1]-  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -1 check_output.txt )
[2]+  Done                    ( python3 -I /TOOLS/list_issues.py PC-141 | grep -i -E "B18|issue\(s\)" | cut -c1-200; python3 -I /TOOLS/list_issues.py YM-B18 | cut -c1-160 | head -8 )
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
link_mc_0.5.log
link_mc_1.0.log
link_mc_1.4.log

out/src:
link_mc.py
Tue Dec 29 01:30:36 UTC 2026
````

## ASSISTANT  2026-12-29T01:30:57

Done.

## USER  2026-12-29T01:41:36

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T01:41:40

````
command:
cd /WORK/PC-8100028; date -u; ls -la . out; wc notes_review.md; cat notes_review.md | head -200
````

### TOOL RESULT  2026-12-29T01:41:40

````
Tue Dec 29 01:41:40 UTC 2026
.:
total 160
drwxrwxr-x    6 user user  4096 Dec 29 01:41 .
drwxrwxr-x 1288 user user 57344 Dec 29 01:41 ..
-rw-rw-r--    1 user user 15311 Dec 29 00:59 notes_plan_review.md
-rw-rw-r--    1 user user  8258 Dec 29 00:59 notes_statement.md
drwxrwxr-x    3 user user  4096 Dec 29 01:15 dl
drwxrwxr-x    2 user user  4096 Dec 29 00:59 input
-rw-rw-r--    1 user user  2272 Dec 29 01:30 notes.md
drwxrwxr-x    4 user user  4096 Dec 29 01:30 out
-rw-rw-r--    1 user user  7341 Dec 29 00:59 notes_plan.md
-rw-rw-r--    1 user user  2945 Dec 29 00:59 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 01:28 probe
-rw-rw-r--    1 user user 11150 Dec 29 01:41 notes_review.md

out:
total 92
drwxrwxr-x 4 user user  4096 Dec 29 01:30 .
drwxrwxr-x 6 user user  4096 Dec 29 01:41 ..
-rw-rw-r-- 1 user user  4705 Dec 29 01:30 README.md
-rw-rw-r-- 1 user user  2633 Dec 29 01:30 check_output.txt
-rw-rw-r-- 1 user user  1485 Dec 29 01:30 log.md
-rw-rw-r-- 1 user user 25516 Dec 29 01:27 proof.md
-rw-rw-r-- 1 user user  4595 Dec 29 01:30 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 01:28 runs
-rw-rw-r-- 1 user user  2841 Dec 29 01:30 sources.md
drwxrwxr-x 2 user user  4096 Dec 29 01:28 src
-rw-rw-r-- 1 user user 18145 Dec 29 01:25 verify.py
   80  1940 11150 notes_review.md
[setup line removed]
Closest earlier result: Known composition U(1) <= Z4 (Ginibre) = two Z2 gauge models (Grosse-Lang-Nicolai 1981), with the Z2 area law at the Ising surface tension (Lebowitz-Pfister 1981, as in arXiv:2509.02850 Thm 8.2 and 9.1). It gives an area law for b < 1.5229 (b < 1.3964 with proved constants). Not found written for U(1). On the block: issue #8703 (b <= 0.480) and issue #7343 Theorem 2 (W >= (I1/I0)^{RT} for all b).
[setup line removed]

# Review report, PC-141 block YM-B18 (2026-12-29, 01:31 to 01:42 UTC)

## Does it settle the whole question?

Question, part by part:
1. "there is an absolute c such that for every b > 0 there are sigma(b) > 0 and R_1(b) with <cos theta_C> <= exp[-sigma(b) RT + c(R+T)] whenever min(R,T) >= R_1(b)".
   Partly settled. Theorem 2 gives it with c = 0, R_1 = 1, sigma(b) = 2(kappa(b)-K_1)^2/kappa(b) for 0 < b <= 1.5290 (all constants proved),
   and for b < 1.7003 if the Monte Carlo value of the 3D Ising K_c is accepted. Nothing for b >= 1.7004. "Every b" is narrowed to a bounded range.
2. "for coordinate rectangles": settled on that range (the proof covers any finite planar plaquette set S, so rectangles with R,T >= 1).
3. "uniformly in free finite boxes containing the loop": settled on that range (Theorem 1 holds for every free box, same model and same normalisation exp(b sum cos)).
4. Open line: "independent verification of the proof, encodings and physical correspondence" of Tomar: not touched (said plainly in README and proof.md Section 8).
5. Wanted: "sharpen the string-tension bound": this is what the result does, on a bounded range.
The label "partial result" in README.md and summary.json is right. No hidden narrowing found (model, quantity and box are those of problem.json).

## What I checked, with my own numbers (ref/mycheck.py, ref/mycheck.log)

Statement. Same model as problem.json. Claim type right.

Proof, line by line.
- Step 1 (free box to closed forms on the slab, Ginibre on the torus of (A, phi)): correct. H_2 
[... 8874 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:42:37

````
command:
cd /WORK/PC-8100028; D=/PAPERS; T=/TOOLS; python3 -I - input/related_issues.json <<'E'
import json,sys
d=json.load(open(sys.argv[1])); d=d if isinstance(d,list) else list(d.values())
for x in d:
    if (x.get('number') or x.get('issue'))==7343:
        t=json.dumps(x,ensure_ascii=False); i=t.find('Theorem 2')
        import re
        for m in list(re.finditer('Theorem 2|I_1\(b\)|I_1/I_0',t))[:9]: print('>>',t[max(0,m.start()-120):m.start()+380].replace('\\n',' ')); print()
E
python3 -I $T/read_paper.py 2101.05139 | sed -n '2,8p' | cut -c1-900; sed -n '970,984p' $D/2101.05139.txt | cut -c1-900
python3 -I $T/read_paper.py 1010.0526 | sed -n '2,8p' | cut -c1-900; grep -n -i -E "Theorem 1\.|correlation length|arcsinh|sinh" $D/1010.0526.txt | cut -c1-300 | head -20
sed -n '500,543p' $D/1502.03050.txt | grep -v '^$' | cut -c1-400
grep -n -E "Lambda_\{L,K\}|\\\\pm\}_" $D/2509.02850.txt | cut -c1-500 | head
ls -l --time-sort=yes --time-style=+%H:%M:%S out out/runs probe/new1.py probe/fix1.py probe/cmp.py notes.md 2>/dev/null || ls -l --time-style=+%H:%M:%S out out/runs out/src probe/new1.py probe/fix1.py probe/cmp.py
````

### TOOL CALL Bash  2026-12-29T01:42:38

````
command:
python3 -I /TOOLS/list_issues.py PC-141 | grep -i -E "B18|issue\(s\)" | cut -c1-200; date -u
````

### TOOL RESULT  2026-12-29T01:42:40

````
<stdin>:7: SyntaxWarning: invalid escape sequence '\('
>> (13e)$. 2. **Universal all-$b$ upper bound, strict 3D unit-cube enhancement, and Wilson-vs-Villain crossover brackets (Theorem 2):** Proves $\\sigma_{3D}^W(b) \\le -\\ln(I_1(b)/I_0(b))$ for every $b > 0$, proves strict 3D unit-cube enhancement $\\langle\\cos\\theta_{C_{1,1}}\\rangle_{\\Lambda,b} \\ge \\langle\\cos\\theta_{C_{1,1}}\\rangle_{Q,b} > I_1(b)/I_0(b)$, and brackets the exact sign-reversal couplings $b_{\\mathrm{cross}}(n)$ between Wilson $u_n^W(b) = I_n(b)/I_0(b)$ and Villain $u_n^V(b

>>  3D unit-cube enhancement, and Wilson-vs-Villain crossover brackets (Theorem 2):** Proves $\\sigma_{3D}^W(b) \\le -\\ln(I_1(b)/I_0(b))$ for every $b > 0$, proves strict 3D unit-cube enhancement $\\langle\\cos\\theta_{C_{1,1}}\\rangle_{\\Lambda,b} \\ge \\langle\\cos\\theta_{C_{1,1}}\\rangle_{Q,b} > I_1(b)/I_0(b)$, and brackets the exact sign-reversal couplings $b_{\\mathrm{cross}}(n)$ between Wilson $u_n^W(b) = I_n(b)/I_0(b)$ and Villain $u_n^V(b) = e^{-n^2/(2b)}$ character weights for $n = 1, 2,

>> be enhancement $\\langle\\cos\\theta_{C_{1,1}}\\rangle_{\\Lambda,b} \\ge \\langle\\cos\\theta_{C_{1,1}}\\rangle_{Q,b} > I_1(b)/I_0(b)$, and brackets the exact sign-reversal couplings $b_{\\mathrm{cross}}(n)$ between Wilson $u_n^W(b) = I_n(b)/I_0(b)$ and Villain $u_n^V(b) = e^{-n^2/(2b)}$ character weights for $n = 1, 2, 3$. 3. **Exact-rational audit of Tomar's $K_* = 377.38$ and Peierls-factor bottleneck diagnosis (Theorem 3):** Independently certifies $K_*^{\\mathrm{root}} \\in [377.36345, 377

>> 3\\%$ wider than degree-12 Kotecký–Preiss) and $>35\\%$ wider than naive degree-12 Fuss–Catalan $11^{11}/12^{12}$. - **Theorem 2 (All-coupling upper bound, 3D unit-cube enhancement, and Wilson-vs-Villain crossover):** For all $b > 0$, free boxes $\\Lambda \\subset \\mathbb{Z}^3$, and $n \\ge 1$:   1. $I_k(b)/I_{k-1}(b) < b/(2k)$ and Turán log-concavity $I_n(b)^2 > I_{n-1}(b)I_{n+1}(b) \\implies u_n(b) \\le u_1(b)^n$.   2. $\\langle\\cos\\theta_{C_{R,T}}\\rangle_{\\Lambda,b} \\ge (I_1(b)/I_0(b

>>  I_{n-1}(b)I_{n+1}(b) \\implies u_n(b) \\le u_1(b)^n$.   2. $\\langle\\cos\\theta_{C_{R,T}}\\rangle_{\\Lambda,b} \\ge (I_1(b)/I_0(b))^{RT} \\implies \\sigma_{3D}^W(b) \\le -\\ln(I_1(b)/I_0(b))$.   3. On any box $\\Lambda$ containing a unit cube $Q \\supset C_{1,1}$, $\\langle\\cos\\theta_{C_{1,1}}\\rangle_{\\Lambda,b} \\ge \\langle\\cos\\theta_{C_{1,1}}\\rangle_{Q,b} = \\frac{\\sum_{k\\in\\mathbb{Z}} I_{k+1}(b) I_k(b)^5}{\\sum_{k\\in\\mathbb{Z}} I_k(b)^6} > \\frac{I_1(b)}{I_0(b)}$.   4. $u_n^

>> . $\\langle\\cos\\theta_{C_{R,T}}\\rangle_{\\Lambda,b} \\ge (I_1(b)/I_0(b))^{RT} \\implies \\sigma_{3D}^W(b) \\le -\\ln(I_1(b)/I_0(b))$.   3. On any box $\\Lambda$ containing a unit cube $Q \\supset C_{1,1}$, $\\langle\\cos\\theta_{C_{1,1}}\\rangle_{\\Lambda,b} \\ge \\langle\\cos\\theta_{C_{1,1}}\\rangle_{Q,b} = \\frac{\\sum_{k\\in\\mathbb{Z}} I_{k+1}(b) I_k(b)^5}{\\sum_{k\\in\\mathbb{Z}} I_k(b)^6} > \\frac{I_1(b)}{I_0(b)}$.   4. $u_n^W(b) - u_n^V(b)$ reverses sign from positive to negative at

>> {1,1}}\\rangle_{Q,b} = \\frac{\\sum_{k\\in\\mathbb{Z}} I_{k+1}(b) I_k(b)^5}{\\sum_{k\\in\\mathbb{Z}} I_k(b)^6} > \\frac{I_1(b)}{I_0(b)}$.   4. $u_n^W(b) - u_n^V(b)$ reverses sign from positive to negative at $b_{\\mathrm{cross}}(1) \\in [0.2308, 0.2309]$, $b_{\\mathrm{cross}}(2) \\in [0.6905, 0.6906]$, $b_{\\mathrm{cross}}(3) \\in [1.4657, 1.4658]$. - **Theorem 3 (Certification & bottleneck diagnosis of Tomar's $K_* = 377.38$):** For $K(t) = e^t/(2t)$, $F_{\\mathrm{sp}}(t) = t(t-2)/4 + t e^{-t

>> t $b=0.01$; $>53\\%$ wider than Kotecký–Preiss | | All-$b$ upper bound & Wilson-vs-Villain | Not quantified in #4338 | Theorem 2: $\\sigma_{3D}^W(b) \\le -\\ln(I_1/I_0)$, strict 3D unit-cube enhancement, exact $b_{\\mathrm{cross}}(1,2,3)$ brackets | Exact two-sided framing and sign-reversal locus | | Weak-coupling $K_* = 377.38$ audit | `AreaLawExplicit` / `KStar.lean` unaudited in #4338 | Theorem 3: $K_*^{\\mathrm{
[... 9000 more characters cut ...]
````

### TOOL RESULT  2026-12-29T01:42:41

````
50 issue(s) name PC-141
Tue Dec 29 01:42:41 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:43:07

````
command:
cd /WORK/PC-8100028; D=/PAPERS; sed -n '96,122p' $D/1010.0526.txt | cut -c1-400
cat > probe/dual.py <<'E'
import numpy as np, itertools, math
def S(n): return np.array(list(itertools.product((1,-1),repeat=n)))
def tau(N,K):
    s=S(N); lam=[]
    for top in (1,-1):
        g=np.exp(K/2*(s[:,0]+top*s[:,-1]+(s[:,1:]*s[:,:-1]).sum(1)))
        lam.append(np.linalg.eigvalsh(g[:,None]*np.exp(K*(s@s.T))*g[None,:])[-1])
    return math.log(lam[0]/lam[1])
def gap(M,Kd):
    s=S(M); s=s[s[:,0]==1]; g=np.exp(Kd/2*(s[:,1:]*s[:,:-1]).sum(1)); A=np.exp(Kd*(s@s.T)); B=np.exp(-Kd*(s@s.T))
    e=np.linalg.eigvalsh(g[:,None]*(A+B)*g[None,:])[-1]; o=np.linalg.eigvalsh(g[:,None]*(A-B)*g[None,:])[-1]
    return math.log(e/o)
for K in (.45,.5,.7,1.0):
    Kd=math.atanh(math.exp(-2*K)); m=2*K-math.log(1/math.tanh(K)); x=math.sinh(2*Kd)
    print(K,'cosh form',math.acosh(x+1/x-1)-m,'gap-tau',max(abs(gap(N+1,Kd)-tau(N,K)) for N in range(1,8)),'tau8-m',tau(8,K)-m)
# slab with step (Dobrushin) sides vs periodic: r_dob(l,N) decreasing? r_dob(l,N)<=r_dob(l,N+2) adding one layer each end, 2D version by enumeration
def rdob(l,N,K,per=False):
    s=S(l); v={}
    out=[]
    for sgn in (1,-1):
        v=np.exp(K*s.sum(1))
        for z in range(1,N+1):
            side=(1 if z<=N//2 else sgn)
            lat=(s[:,1:]*s[:,:-1]).sum(1)+ (s[:,0]*s[:,-1] if per else side*(s[:,0]+s[:,-1]))
            v=v*np.exp(K*lat)
            if z<N: v=np.exp(K*(s@s.T))@v
        out.append((v*np.exp(sgn*K*s.sum(1))).sum())
    return out[1]/out[0]
bad=0
for K in (.2,.4,.6):
    for l in (2,3,4):
        r=[rdob(l,N,K) for N in (2,4,6,8)]; bad+=any(r[i]>r[i+1]+1e-13 for i in range(3))
        for M in (1,2): bad+= rdob(M*(l+1),4,K,True) < rdob(l,4,K)**M*math.exp(-2*K*M)-1e-13
print('bad',bad)
E
python3 -I probe/dual.py
````

### TOOL RESULT  2026-12-29T01:43:08

````
Beyond the determination of the critical inverse temperature, physicists
and mathematicians were interested in estimates for the correlation
between two spins, $\mathbb{E}_{\beta}[\sigma(a)\sigma(b)]$ (where
$\mathbb{E}_{\beta}$ denotes the Ising measure). McCoy and Wu
[ 12 ] derived a closed formula for the two-point function, and
an asymptotic analysis shows that it decays exponentially quickly when
$\beta<\beta_{c}$. In addition to this, it was noticed by Messikh
[ 13 ] that the rate of decay is connected to large deviations
estimates for the simple random walk. In this article, we present a
direct derivation of this link, which provides a quick proof of the
following theorem:

###### Theorem 2

Let $\beta<\beta_{c}$ and let $\mathbb{E}_{\beta}$ denote the (unique)
infinite-volume Ising measure at inverse temperature $\beta$; fix
$a=(a_{1},a_{2})\in\mathbb{L}$. Then

$\lim_{n\rightarrow\infty}-\frac{1}{n}\ln(\mathbb{E}_{\beta}[\sigma(0)\sigma(na)])=a_{1}\mathop{\operatorname{arcsinh}}sa_{1}+a_{2}\mathop{\operatorname{arcsinh}}sa_{2},$

where $s$ solves the equation

$\sqrt{1+(sa_{1})^{2}}+\sqrt{1+(sa_{2})^{2}}=\sinh 2\beta+\sinh^{-1}2\beta.$

Instead of working with the Ising model, we rather deal with its
random-cluster representation (known as the
0.45 cosh form -2.6922908347160046e-15 gap-tau 1.3877787807814457e-15 tau8-m 0.14861193876394463
0.5 cosh form 1.2490009027033011e-15 gap-tau 8.326672684688674e-16 tau8-m 0.1013127575626398
0.7 cosh form -1.1102230246251565e-16 gap-tau 1.6653345369377348e-15 tau8-m 0.03982891249011555
1.0 cosh form 0.0 gap-tau 1.5543122344752192e-15 tau8-m 0.01671452473709456
bad 0
````

## ASSISTANT  2026-12-29T01:43:31

Everything checks out to rounding error, so items 3, 4 and 6 become full proofs. Applying all the fixes now.

### TOOL CALL Bash  2026-12-29T01:44:47

````
command:
cd /WORK/PC-8100028; cat > probe/fix2.py <<'EOF'
import json
def edit(p,reps):
    s=open(p).read()
    for a,b in reps:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
def cut(s,a,b):
    i=s.index(a); return s[i:s.index(b,i)]
P='out/proof.md'; s=open(P).read()
old_def=cut(s,"The limit exists because $\\tau_N$ is non-increasing","**Theorem 1 (comparison).**")
old_t3=cut(s,"**Theorem 3 (two sides","**Proposition 4.**")
old_q3=cut(s,"(Q3) *Onsager","(Q4) *Fr")
old_s5=cut(s,"## 5. Proof of Theorem 3","## 6. Proof of Proposition 4")
edit(P,[
(old_def,r"""The limit exists because $\tau_N$ is non-increasing in $N$ (Lemma 5). Lemma 7 shows that $\tau(K)$ is the usual interface tension of the 3D Ising model, defined in (8.12) of arXiv:2509.02850 with step boundary conditions on the sides and with the height sent to infinity before the area. The explicit bounds below do not need Lemma 7.

"""),
("For all $b>0$, all $\\Lambda$ and $S$ as above, and all $L_1,L_2\\ge3$, $N$ so large that $\\Lambda$ embeds in the slab,","For all $b>0$, all $\\Lambda$ and $S$ as above, and all $L_1,L_2\\ge3$ and $N\\ge1$ that are large enough for $\\Lambda$ to embed in the slab $T_{L_1}\\times T_{L_2}\\times[0,N]$ with $S$ horizontal,"),
(old_t3,r"""**Theorem 3 (rate from the 2D Ising model).** For $\kappa(b)>\frac12\log(1+\sqrt2)$, in particular for $0<b\le0.9116$, $W_{\Lambda,b}(S)\le e^{-s_2(b)|S|}$ with $s_2(b)=2\kappa(b)-\log\coth\kappa(b)>0$. This is better than Theorem 2 only for small $b$ (below about $0.76$ when $K_1$ is used).

**Known bound on the other side.** $W_{\Lambda,b}(C)\ge(I_1(b)/I_0(b))^{RT}=e^{-2\kappa(b)RT}$ for every $b>0$ and every free box. This is item 2 of Theorem 2 of issue #7343 and a classical consequence of Ginibre's inequality. It is restated in Section 5 for comparison only and is not a result of this text.

"""),
("(Q2) *Mean-field lower bound* (Duminil-Copin and Tassion, arXiv:1502.03050, Theorem 2.1 item 1). $m^*(K)^2\\ge1-(K_c/K)^2$ for $K>K_c$.","(Q2) *Mean-field lower bound* (Duminil-Copin and Tassion, arXiv:1502.03050, Theorem 2.1 item 1). $m^*(K)^2\\ge1-(K_c/K)^2$ for $K>K_c$. In that paper the plus state is the limit $h\\downarrow0$ of the infinite-volume states with free boundary and field $h$. Here $\\langle\\cdot\\rangle^+$ is the limit of boxes with plus boundary. Lemma 3a shows that both give the same $m^*(K)$, so also the same $K_c$."),
(old_q3,r"""(Q3) *Exact correlation length of the planar Ising model* (Beffara and Duminil-Copin, arXiv:1010.0526, Theorem 2). For the square lattice Ising model at coupling $K'<\frac12\log(1+\sqrt2)$, $-\frac1n\log\langle s_0s_{ne_1}\rangle\to\mu(K')$, where $\cosh\mu(K')=\sinh2K'+\frac1{\sinh2K'}-1$ and $\mu(K')>0$. (Take $a=(1,0)$ there, so $\mu=\operatorname{arcsinh}s$ with $1+\sqrt{1+s^2}=\sinh2K'+1/\sinh2K'$.) Used only for Theorem 3.

"""),
("## 3. Proof of Theorem 1",r"""**Lemma 3a.** Let $K>0$. The limit of $\langle s_0\rangle$ over boxes with plus boundary equals $\lim_{h\downarrow0}M^f(h)$, where $M^f(h)$ is the infinite-volume limit of $\langle s_0\rangle$ over boxes with free boundary and field $h$ on every site.

*Proof.* For $h\ge0$ let $M^f(h)=\sup_\Lambda\langle s_0\rangle^{f}_{\Lambda,h}$ and $M^+(h)=\inf_\Lambda\langle s_0\rangle^+_{\Lambda,h}$. By Lemma 1(a) these are the infinite-volume limits, both are non-decreasing in $h$, and $M^f\le M^+$. The functions $|\Lambda|^{-1}\log Z_{\Lambda,h}$ are convex in $h$ and have the same limit $\psi(h)$ for both boundary conditions, since the boundary changes $\log Z$ by $O(|\partial\Lambda|)$. Their derivatives are the averages of $\langle s_x\rangle$ over $\Lambda$, which are at most $M^f(h)$ in the free case and at least $M^+(h)$ in the plus case. At every $h>0$ where the convex function $\psi$ is differentiable the derivatives converge to $\psi'(h)$. So $M^+(h)\le\psi'(h)\le M^f(h)$ and hence $M^f(h)=M^+(h)$ for all $h>0$ outside a countable set. By monotonicity $\lim_{h\downarrow0}M^f(h)=\lim_{h\downarrow0}M^+(h)=\inf_{h>0}\inf_\Lambda\langle s_0\rangle^+_{\Lambda,h}=\inf_\Lambda\inf_{h>0}\langle s_0\rangle^+_{\Lambda,h}=\inf_\Lambda\langle s_0\rangle^+_{\Lambda,0}$, where the last step is continuity in $h$ on a finite box. ∎

## 3. Proof of Theorem 1"""),
("**Remark (other actions).**",r"""**Lemma 7 (the tension is the usual one).** For even $\ell,N$ let $r(\ell,N)=Z^{\pm}/Z^+$ for the box $\{1,\dots,\ell\}^2\times\{1,\dots,N\}$ at coupling $K>0$, where in $Z^+$ all outside neighbours are $+1$, and in $Z^\pm$ the outside neighbours at heights $\le N/2$ are $+1$ and those at heights $>N/2$ are $-1$. Then $\lim_{N\to\infty}r(\ell,N)=:r(\ell,\infty)$ exists and $\lim_{\ell\to\infty}-\ell^{-2}\log r(\ell,\infty)=\tau(K)$. The left side is (8.12) of arXiv:2509.02850 with coupling $K$, up to a global spin flip.

*Proof.* (a) Lemma 2 and its proof also hold for fields: if in the system with boundary $+$ a field $h\ge0$ is raised at a site and in the other system the field $\varepsilon h$ with $\varepsilon=\pm1$, the ratio of the partition functions does not increase, because the derivative of its logarithm is $\varepsilon\langle s\rangle_B-\langle s\rangle_A\le0$. So freezing spins to the signs $\varepsilon$ in $Z^\pm$ and to $+1$ in $Z^+$ lowers the ratio.

(b) Take the box with $N+2$ layers and freeze its lowest and its highest layer to the sign of their outside neighbours. All bonds inside these layers and from them to the outside have the same energy in both systems and cancel. The ratio becomes $r(\ell,N)$. By (a) $r(\ell,N)\le r(\ell,N+2)\le1$. So $r(\ell,\infty)$ exists and $r(\ell,N)\le r(\ell,\infty)$.

(c) For fixed $N$ the change from step sides to periodic sides alters $\log Z$ by $O(KN\ell)$. So $\limsup_\ell-\ell^{-2}\log r(\ell,N)\le\tau_N(K)$, and with (b) $\limsup_\ell-\ell^{-2}\log r(\ell,\infty)\le\tau_N(K)$ for every even $N$. Let $N\to\infty$: the limsup is at most $\tau(K)$.

(d) Take the periodic slab with $L_1=L_2=L$ and even $N$. Let $M=\lfloor L/(\ell+1)\rfloor$. Choose $M^2$ disjoint squares of side $\ell$ in $T_L\times T_L$, no two of them adjacent, and freeze all $n_w=L^2-M^2\ell^2$ columns outside the squares, to $+1$ in $Z^{++}$, and to $+1$ at heights $\le N/2$ and $-1$ above in $Z^{+-}$. Every frozen column has exactly one bond that is satisfied in the first system and not in the second, and all other bonds between frozen or fixed spins are satisfied in both. With (a), $Z^{+-}/Z^{++}\ge r(\ell,N)^{M^2}e^{-2Kn_w}$. Divide by $L^2$ and let $L\to\infty$:
$$\tau_N(K)\le-\frac{\log r(\ell,N)}{(\ell+1)^2}+\frac{4K}{\ell+1}.$$
Let $N\to\infty$ and then $\ell\to\infty$. So $\tau(K)\le\liminf_\ell-\ell^{-2}\log r(\ell,\infty)$. With (c) the lemma follows. ∎

**Remark (other actions).**"""),
(old_s5,r"""## 5. Proof of Theorem 3, and the known bound on the other side

**Lemma 8.** Let $K>\frac12\log(1+\sqrt2)$. For $N\ge1$ let $Z^{++}_{2D},Z^{+-}_{2D}$ be the partition functions of the strip $T_{L}\times\{1,\dots,N\}$ with fixed layers $0$ and $N+1$, as before. Then $t_N:=\lim_{L\to\infty}-\frac1L\log(Z^{+-}_{2D}/Z^{++}_{2D})$ exists and $t_N\ge2K-\log\coth K$.

*Proof.* *Duality.* Let $K'<\frac12\log(1+\sqrt2)$ be given by $\tanh K'=e^{-2K}$. Let $G^*$ be the graph $T_L\times\{0,\dots,N\}$ whose sites are the faces between the columns and layers $0,\dots,N+1$ of the strip. The set of bonds with unequal spins is, as a set of dual bonds, an even subgraph of $G^*$, and this is a bijection from the spin configurations with top sign $+$ or $-$ to all even subgraphs. The top sign is $+$ if the subgraph crosses a vertical cut of $G^*$ an even number of times, and $-$ if odd. By the high-temperature expansion on $G^*$ (free at the rows $0$ and $N$),
$$\frac{Z^{+-}_{2D}}{Z^{++}_{2D}}=\frac{Z^*_{p}-Z^*_{a}}{Z^*_{p}+Z^*_{a}},$$
where $Z^*_p$ and $Z^*_a$ are the Ising partition functions at coupling $K'$ on $G^*$ with periodic and with antiperiodic boundary conditions around $T_L$. Let $T=D^{1/2}\bigl(e^{K's\cdot s'}\bigr)D^{1/2}$ be the transfer matrix in the direction of $T_L$ on $\{\pm1\}^{N+1}$, with $D$ the diagonal matrix of the bonds inside a column. It is positive definite and commutes with the global flip $\Pi$. $Z^*_p=\operatorname{Tr}T^L$ and $Z^*_a=\operatorname{Tr}\Pi T^L$. So the ratio is $\operatorname{Tr}_{odd}T^L/\operatorname{Tr}_{even}T^L$, and $t_N=\log(\lambda_e/\lambda_o)$ with $\lambda_e,\lambda_o$ the largest eigenvalues of $T$ on even and odd functions.

*The gap.* Let $\Psi$ be the Perron vector of $T$. It is positive and even, with eigenvalue $\lambda_e$. Let $\Phi$ be a normalised odd eigenvector for $\lambda_o$. The functions $s_A\Psi$, $s_A=\prod_{y\in A}s_y$ with $|A|$ odd, span all odd functions, so $c=\langle\Phi,s_A\Psi\rangle\ne0$ for some such $A$. In the infinite strip with rows $0,\dots,N$ and free boundary the correlation of $s_A$ in column $0$ with $s_A$ in column $x$ is therefore at least $c^2(\lambda_o/\lambda_e)^x$. In the random-cluster representation this correlation is the probability that every cluster contains an even number of the $2|A|$ points. As $|A|$ is odd, some cluster then contains points of both columns. So the correlation is at most the sum over $y,z\in A$ of $\langle s_{(0,y)}s_{(x,z)}\rangle$. By Lemma 1(a) each term is at most its value $g$ in the plane. There $g^2=\langle s_{(0,y)}s_{(x,z)}\rangle\langle s_{(x,z)}s_{(2x,y)}\rangle\le\langle s_{(0,y)}s_{(2x,y)}\rangle=:f(2x)$, by reflection in the column $x$ and the second Griffiths inequality $\langle s_Bs_{B'}\rangle\ge\langle s_B\rangle\langle s_{B'}\rangle$. The same inequality gives $f(n+n')\ge f(n)f(n')$, so $f(n)\le e^{-\mu(K')n}$ by (Q3). Hence $c^2(\lambda_o/\lambda_e)^x\le(N+1)^2e^{-\mu(K')x}$ for all $x$, and $t_N\ge\mu(K')$.

*The value.* Put $t=\tanh K$. Then $\sinh2K'=1/\sinh2K=(1-t^2)/(2t)$ and
$$\cosh\mu(K')=\frac{4t^2+(1-t^2)^2-2t(1-t^2)}{2t(1-t^2)}=\frac{t^2(1+t)^2+(1-t)^2}{2t(1-t^2)}=\cosh\log\frac{t(1+t)}{1-t}.$$
As $\frac{1+t}{1-t}=e^{2K}$, and $e^{2K}\tanh K>1$ for $K>\frac12\log(1+\sqrt2)$, $\mu(K')=2K+\log\tanh K=2K-\log\coth K$. ∎

*Proof of Theorem 3.* In the slab of Theorem 1 lower to $0$ the coupling of all bonds in direction 1. By Lemma 2 the ratio $Z^{+-}/Z^{++}$ does not decrease, and it becomes the $L_1$-th power of the ratio of the strip $T_{L_2}\times\{1,\dots,N\}$. So $W_{\Lambda,b}(S)\le(Z^{+-}_{2D}/Z^{++}_{2D})^{|S|/L_2}$. Let $L_2\to\infty$ with $N$ fixed and use Lemma 8 at $K=\kappa(b)$. The rate $2\kappa-\log\coth\kappa$ is increasing in $\kappa$ and vanishes at $\kappa=\frac12\log(1+\sqrt2)$. As a function of $b$ its sign changes between $0.9116$ and $0.9117$ (claim 5). ∎

**The known bound on the other side** (issue #7343, Theorem 2, item 2). By (Q1), applied on the free box with its link angles, $W_{\Lambda,b}(S)$ does not increase when the couplings of all plaquettes outside $S$ are lowered to $0$. The map from link fields to $(\theta_p)_{p\in S}$ is a surjective homomorphism onto $U(1)^S$: order the plaquettes of $S$ lexicographically, then each plaquette has a link that no earlier plaquette contains. So under the remaining measure the $\theta_p$, $p\in S$, are independent with density proportional to $e^{b\cos\theta}$, and the expectation of $\cos\theta_S$ is $(I_1/I_0)^{|S|}=e^{-2\kappa(b)|S|}$.

Together with Theorems 2 and 3 the string tension $\sigma(b)=\liminf-\frac1{RT}\log W$ lies between $\max(s,s_2)$ and $2\kappa$ where the lower ends apply. As $b\to0$, $2\kappa-s_2=\log\coth\kappa\to0$.

"""),
])
V='out/verify.py'
edit(V,[
("def pair_test(",r'''def dual_test():
    """Lemma 8: strip tension = gap of the dual free strip with N+1 sites, and mu(K') = 2K - log coth K. Largest error."""
    w = 0
    for K in (0.45, 0.5, 0.7, 1.0):
        Kd = math.atanh(math.exp(-2 * K)); x = math.sinh(2 * Kd)
        w = max(w, abs(math.acosh(x + 1 / x - 1) - 2 * K + math.log(1 / math.tanh(K))))
        for N in range(1, 7):
            S = np.array(list(itertools.product((1, -1), repeat=N))); lam = []
            for top in (1, -1):
                g = np.exp(K / 2 * (S[:, 0] + top * S[:, -1] + (S[:, 1:] * S[:, :-1]).sum(1)))
                lam.append(np.linalg.eigvalsh(g[:, None] * np.exp(K * (S @ S.T)) * g[None, :])[-1])
            S = np.array([s for s in itertools.product((1, -1), repeat=N + 1) if s[0] == 1])
            g = np.exp(Kd / 2 * (S[:, 1:] * S[:, :-1]).sum(1)); A = Kd * (S @ S.T)
            e, o = (np.linalg.eigvalsh(g[:, None] * (np.exp(A) + q * np.exp(-A)) * g[None, :])[-1] for q in (1, -1))
            w = max(w, abs(math.log(lam[0] / lam[1]) - math.log(e / o)))
    return w
def step_side_test():
    """Lemma 7 (b) and (d) in two dimensions, by transfer over the layers"""
    def r(l, N, K, per):
        S = np.array(list(itertools.product((1, -1), repeat=l))); out = []
        for sg in (1, -1):
            v = np.exp(K * S.sum(1))
            for z in range(1, N + 1):
                side = 1 if z <= N // 2 else sg
                v = v * np.exp(K * ((S[:, 1:] * S[:, :-1]).sum(1) + (S[:, 0] * S[:, -1] if per else side * (S[:, 0] + S[:, -1]))))
                if z < N: v = np.exp(K * (S @ S.T)) @ v
            out.append(float((v * np.exp(sg * K * S.sum(1))).sum()))
        return out[1] / out[0]
    bad = 0
    for K in (0.2, 0.4, 0.6):
        for l in (2, 3, 4):
            q = [r(l, N, K, False) for N in (2, 4, 6, 8)]; bad += any(q[i] > q[i + 1] * (1 + 1e-12) for i in range(3))
            for M in (1, 2): bad += r(M * (l + 1), 4, K, True) < r(l, 4, K, False) ** M * math.exp(-2 * K * M) * (1 - 1e-12)
    return bad
def pair_test('''),
("    g &= bool(below(zz, bot := I('0.221654')))\n","""    g &= bool(below(zz, I('0.221654')))
    kf = lambda b: -iv.log((1 - iv.exp(-I(b))) / (1 + iv.exp(-I(b)))) / 2
    p = s3(kf(Fr(1)), K1)
    g &= bool(below(K1, kf(Fr('1.3964'))) and below(kf(Fr('1.3965')), K1) and p.a > mp.mpf('0.0919') and p.b < mp.mpf('0.0920'))
    info("Z4 route with K1: range ends in (1.3964, 1.3965), rate at b=1 in (0.0919, 0.0920). Here 1.5290 and 0.1124")
"""),
("upper end 2 kappa(b) = log(I0/I1), 2D lower bound positive up to b in (0.9116, 0.9117)","PLACEHOLDER"),
("and bad == 0 and sb == 0,","and bad == 0 and sb == 0 and dt < 1e-9 and st == 0,"),
("the quoted 2D formula on strips","the bound of Lemma 8 on strips"),
])
t=open(V).read()
t=t.replace('"two-sided bound, PLACEHOLDER")','"rate 2 kappa - log coth kappa of Theorem 3, positive up to b in (0.9116, 0.9117) (the other side 2 kappa is known, issue #7343)")')
a='    claim(5, z and small'
assert t.count(a)==1 and 'PLACEHOLDER' not in t
t=t.replace(a,'''    dt = dual_test(); st = step_side_test()
    info("floating point tests of Lemma 8 (duality and value, largest error %.1e) and of Lemma 7 (%d violations)" % (dt, st))
'''+a)
open(V,'w').write(t)
R='out/README.md'; s=open(R).read()
old=cut(s,"- **Closest earlier result**","- The absence of a prefactor")
edit(R,[
("- **Other side.** $\\langle\\cos\\theta_C\\rangle\\ge\\exp(-2\\kappa(b)RT)$ for every $b>0$.\n","\nKnown, for comparison: $\\langle\\cos\\theta_C\\rangle\\ge\\exp(-2\\kappa(b)RT)$ for every $b>0$. This is Theorem 2 (item 2) of issue #7343 and a classical consequence of Ginibre's inequality. It is not a result of this submission.\n"),
("where $\\tau(K)$ is the interface tension of the 3D Ising model at coupling $K$.","where $\\tau(K)$ is the usual interface tension of the 3D Ising model at coupling $K$ (Lemma 7 of `proof.md` identifies the slab definition used in the proof with it)."),
("5. The two-sided bound, and the rate $2\\kappa-\\log\\coth\\kappa$ from the 2D Ising model for $b\\le0.9116$. Proved in Section 5, with Onsager's formula quoted.","5. The rate $2\\kappa-\\log\\coth\\kappa$ from the 2D Ising model for $0<b\\le0.9116$, better than claim 2 for $b$ below about $0.76$. Proved in Section 5 from duality and the exact 2D correlation length, quoted from arXiv:1010.0526."),
("- Strong coupling: issue #7343 ($b\\le0.0424$) and issue","- Strong coupling: issue #7343 (area law for $b\\le0.0424$, and the bound on the other side for every $b$) and issue"),
(old,r"""- **Closest earlier result**: a composition of known parts. Ginibre's inequality bounds the U(1) loop by the $\mathbb{Z}_4$ loop. The $\mathbb{Z}_4$ model is two $\mathbb{Z}_2$ gauge models (Grosse, Lang, Nicolai 1981, and arXiv:2402.06374). The 3D $\mathbb{Z}_2$ model has an area law below its critical point with the Ising surface tension (Lebowitz and Pfister 1981, as described in arXiv:2509.02850, Theorems 8.2 and 9.1). We did not find this composition written down for U(1). The derivative bound of our Section 4 is that of Lebowitz and Pfister. The gain over the composition:

| | range, proved constants | range, Monte Carlo $K_c$ | rate at $b=1$, proved |
|---|---|---|---|
| through $\mathbb{Z}_4$ | $b\le1.3964$ | $b<1.5229$ | 0.0919 |
| here | $b\le1.5290$ | $b<1.7003$ | 0.1124 |

- Known too: given $|h|$, the signs of an integer height function form a ferromagnetic Ising model whose couplings are set by $|h|$ (Lammers and Ott, arXiv:2101.05139).
- New here: the centring of that decomposition at $\frac12$, the uniform lower bound $\kappa(b)$ on the couplings from log-concavity of the Bessel weights, its use for the step free energy, and so the inequality between the U(1) and the Ising tension at $\kappa(b)$ with the closed formula. We found no earlier explicit bound for $0.88<b<1.70$.
"""),
])
S='out/sources.md'; s=open(S).read()
old=cut(s,"- D. van Engelenburg","- A short proof of confinement")
edit(S,[(old,"""- P. Lammers and S. Ott, arXiv:2101.05139, https://arxiv.org/abs/2101.05139. Abstract and the start of the proof of the absolute-value FKG property. It states that, given the absolute value of the heights, the signs form a ferromagnetic Ising model with couplings set by the absolute value. This is the closest earlier use of the decomposition.
- D. van Engelenburg and M. Lis, arXiv:2110.09465, https://arxiv.org/abs/2110.09465. Section 2.2. The same property for the Bessel heights dual to the XY model. Comparison.
- V. Beffara and H. Duminil-Copin, arXiv:1010.0526, https://arxiv.org/abs/1010.0526. Theorem 2. Exact correlation length of the planar Ising model, used for Theorem 3.
"""),
("Its statement of Onsager's formula for the 2D surface tension.","Its statement of Onsager's formula for the 2D surface tension. Cross-check only. The proof does not use it."),
("- Issues #4338, #7343, #7432, #8703 on this block. Comparison only.","- Issues #4338, #7343, #7432, #8703 on this block. Theorem 2 of #7343 contains the bound on the other side, which is restated with this reference. The others are for comparison only.")])
J='out/summary.json'; r=json.load(open(J))
x="In the other direction the loop is at least exp(-2 kappa(b) RT) for every b > 0. "
assert x in r["result"]; r["result"]=r["result"].replace(x,"")
r["builds_on"]="#7343, only for its Theorem 2 (the loop is at least (I_1/I_0)^{RT} for every b), which is restated for comparison and is not claimed here"
def sub(k,a,b):
    n=[i for i,v in enumerate(r[k]) if a in v]; assert len(n)==1,(k,a,n); r[k][n[0]]=b
sub("notes","Closest earlier result","Closest earlier result: the composition U(1) <= Z4 (Ginibre), Z4 = two Z2 gauge models (Grosse, Lang, Nicolai 1981, arXiv:2402.06374), Z2 area law with the Ising surface tension (Lebowitz and Pfister 1981, as described in arXiv:2509.02850). It would give b <= 1.3964 with proved constants and rate 0.0919 at b = 1. Here b <= 1.5290 and 0.1124")
sub("notes","Issues #7343","Known and only restated: the bound exp(-2 kappa(b) RT) from below (issue #7343, Theorem 2, and Ginibre). Issues #7343 (area law for b <= 0.0424), #8703 (b <= 0.480 with a perimeter constant) and #7432 (large b) are the earlier upper bounds on this block. No prefactor and no perimeter term is a standard effect of reflection positivity and not claimed as an advance")
r["notes"].insert(4,"New: the sign decomposition centred at height 1/2 with the uniform coupling bound kappa(b), used for the step free energy. The Ising law of the signs given the absolute heights is known (Lammers and Ott, arXiv:2101.05139)")
sub("sources","hep-lat/9207007","V. Beffara and H. Duminil-Copin, arXiv:1010.0526, https://arxiv.org/abs/1010.0526, Theorem 2, exact 2D correlation length")
r["sources"].insert(8,"P. Lammers and S. Ott, arXiv:2101.05139, https://arxiv.org/abs/2101.05139, Ising law of the signs of a height function given its absolute value")
r["sources"].append("Issue #7343 on this block, Theorem 2, the known bound on the other side")
r["sources"].append("arXiv:hep-lat/9207007, https://arxiv.org/abs/hep-lat/9207007, Onsager's formula for the 2D surface tension, cross-check only")
json.dump(r,open(J,'w'),indent=1)
open('out/log.md','w').write("""# Log (UTC)

Times marked "file" are the modification times of the files that the step wrote.

- 2026-12-29 01:14. Start. Read the plan, the prior-work search and the public posts on the block. No newer post on YM-B18.
- 2026-12-29 01:15. Literature: abstracts of Froehlich 1979 and of the Z4 and Z2 x Z2 equivalence. The 1981 paper of Lebowitz and Pfister could not be opened (the archive returned 404).
- 2026-12-29 01:19 (file). Planned route U(1) to Z4 to two Ising models replaced by a sign decomposition of the U(1) heights around 1/2. It is stronger for every b. First float test: 336 seam patterns, 0 violations.
- 2026-12-29, between 01:19 and 01:25. Constant of the infrared bound: the survey's constant, read in its own normalisation, differed from our derivation by a factor 2. Wrote out the full proof and added a torus test.
- 2026-12-29 01:25 (file). First full run of the checker: claim 6 failed, because 1.5290/2 was compared with 0.7645 through a rounded interval. Replaced by exact fractions. Added a strip test of the 2D formula. Second run: all claims pass.
- 2026-12-29 01:27 (file). Proof written. Dead ends beyond b = 1.70: using sites with |h - 1/2| > 1/2 with their worst conditional probability gains almost nothing by a rough estimate. A bound for every b needs control up to the screening length, as in Goepfert and Mack.
- 2026-12-29 01:29 (file). Monte Carlo on link angles in a free 2x2x2 box: agrees with the dual formula and with both bounds within the statistical error.
- 2026-12-29 01:30. Repeated the search for prior work (public issue search, citing papers, web, theses, Zenodo). Nothing gives the bound. Wrote the deliverables.
- 2026-12-29 01:41. Received the report. Main points: the bound on the other side is already Theorem 2 of issue #7343, and the sign decomposition as such is known (arXiv:2101.05139).
- 2026-12-29 01:42. Public issue search repeated: no newer post on YM-B18. Opened arXiv:2101.05139 and arXiv:1010.0526. Tested the new lemmas in floating point: no violation.
""")
EOF
python3 -I probe/fix2.py && cd out && (time python3 -I verify.py > check_output.txt 2>&1; echo exit $?); grep -E "CLAIM|Lemma|Z4 route|ALL|Error" check_output.txt | cut -c1-210
````

### TOOL RESULT  2026-12-29T01:45:17

````
real	0m29.762s
user	0m29.685s
sys	0m0.064s
exit 0
CLAIM 1: PASS  finite tests of W <= (Z+-/Z++)^(|S|/L1L2) at kappa(b) (the inequality itself rests on the written proof)
CLAIM 2: PASS  certified constants of the area law with rate 2(kappa-K1)^2/kappa for b <= 1.5290, K1 < 0.25273101
CLAIM 3: PASS  range b < 1.7003 and rates with the critical coupling, for K_c in [0.221654, 0.221655] (Monte Carlo value, not proved)
    Z4 route with K1: range ends in (1.3964, 1.3965), rate at b=1 in (0.0919, 0.0920). Here 1.5290 and 0.1124
CLAIM 4: PASS  kappa(b) exceeds the coupling artanh(e^-b) of the Z4 comparison (400 points here, all b > 0 in the proof)
    floating point test of the bound of Lemma 8 on strips of width 1 to 8: 0 violations, largest gap at width 8 0.1013
    floating point tests of Lemma 8 (duality and value, largest error 2.7e-15) and of Lemma 7 (0 violations)
CLAIM 5: PASS  rate 2 kappa - log coth kappa of Theorem 3, positive up to b in (0.9116, 0.9117) (the other side 2 kappa is known, issue #7343)
CLAIM 6: PASS  numbers of the U(n) corollary (the reduction to U(1) is quoted)
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-29T01:45:24

All claims pass. One number still needs checking: the "about 0.76" crossover came from the old Z4 table, not the new coupling. I'll recompute it and scan the texts for leftovers.

### TOOL CALL Bash  2026-12-29T01:45:27

````
command:
cd /WORK/PC-8100028; python3 -I -c "
import mpmath as mp
k=lambda b: mp.log(mp.besseli(0,b)/mp.besseli(1,b))/2
for c in ('0.25273101','0.221655'):
    c=mp.mpf(c); print(c, mp.findroot(lambda b: 2*k(b)-mp.log(mp.coth(k(b)))-2*(k(b)-c)**2/k(b),(0.6,0.85),solver='anderson'))
"
python3 -I -m json.tool out/summary.json > /dev/null && echo json ok; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(len(r['title']),r['builds_on'],len(r['notes']),len(r['sources']))"
grep -n ";" out/*.md out/summary.json | head; grep -rn -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|8100028|attack|ref/" out | head
grep -n -i -E "two-sided|two sides|Q3|0\.76|Onsager|not used|periodic sides|closest" out/*.md out/summary.json | cut -c1-170
sed -n '/Lemma 5\./,/^\*End/p' out/proof.md | head -12 | cut -c1-300
````

### TOOL RESULT  2026-12-29T01:45:28

````
0.25273101 0.778284981576147
0.221655 0.720296420601507
json ok
106 #7343, only for its Theorem 2 (the loop is at least (I_1/I_0)^{RT} for every b), which is restated for comparison and is not claimed here 7 16
out/README.md:38:5. The rate $2\kappa-\log\coth\kappa$ from the 2D Ising model for $0<b\le0.9116$, better than claim 2 for $b$ below about $0.76$. Proved in Section 5 fro
out/README.md:49:- **Closest earlier result**: a composition of known parts. Ginibre's inequality bounds the U(1) loop by the $\mathbb{Z}_4$ loop. The $\mathbb{Z}_4$ mode
out/log.md:9:- 2026-12-29 01:25 (file). First full run of the checker: claim 6 failed, because 1.5290/2 was compared with 0.7645 through a rounded interval. Replaced by e
out/proof.md:24:**Theorem 3 (rate from the 2D Ising model).** For $\kappa(b)>\frac12\log(1+\sqrt2)$, in particular for $0<b\le0.9116$, $W_{\Lambda,b}(S)\le e^{-s_2(b)|S|}
out/proof.md:40:(Q3) *Exact correlation length of the planar Ising model* (Beffara and Duminil-Copin, arXiv:1010.0526, Theorem 2). For the square lattice Ising model at c
out/proof.md:87:Here $(\partial h)_p$ is the difference of the heights on the two sides of $p$. For a horizontal plaquette we orient it as (height above) minus (height be
out/proof.md:124:(c) For fixed $N$ the change from step sides to periodic sides alters $\log Z$ by $O(KN\ell)$. So $\limsup_\ell-\ell^{-2}\log r(\ell,N)\le\tau_N(K)$, and
out/proof.md:169:*The gap.* Let $\Psi$ be the Perron vector of $T$. It is positive and even, with eigenvalue $\lambda_e$. Let $\Phi$ be a normalised odd eigenvector for $
out/proof.md:191:(Q4) gives $|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|\le n\,W_{\Lambda,n\beta}(C)$. Insert Theorems 1 to 3. For $n=2$ the certified range $n\beta\le
out/sources.md:9:- Recent results of multimagnetical simulations of the Ising model, arXiv:hep-lat/9207007, https://arxiv.org/abs/hep-lat/9207007. Its statement of Onsage
out/sources.md:10:- P. Lammers and S. Ott, arXiv:2101.05139, https://arxiv.org/abs/2101.05139. Abstract and the start of the proof of the absolute-value FKG property. It 
out/summary.json:25:  "arXiv:hep-lat/9207007, https://arxiv.org/abs/hep-lat/9207007, Onsager's formula for the 2D surface tension, cross-check only"
out/summary.json:32:  "Closest earlier result: the composition U(1) <= Z4 (Ginibre), Z4 = two Z2 gauge models (Grosse, Lang, Nicolai 1981, arXiv:2402.06374), Z2 area law w
**Lemma 5.** $\tau_N(K)$ is non-increasing in $N$, and $\tau_N(K)\ge0$.

*Proof.* In the slab with $N+1$ layers let the bonds between layer $N+1$ and the fixed layer $N+2$ have coupling $J\ge K$. By Lemma 2 the ratio $Z^{+-}/Z^{++}$ does not increase in $J$. As $J\to\infty$, after dividing numerator and denominator by the same factor $e^{JL_1L_2}$, the layer $N+1$ become

*End of the proof of Theorem 1.* For fixed large $N$ let $L_1=L_2\to\infty$ along a sequence that realises the limsup. Then $W_{\Lambda,b}(S)\le e^{-\tau_N(\kappa(b))|S|}\le e^{-\tau(\kappa(b))|S|}$. ∎
````

## ASSISTANT  2026-12-29T01:45:31

The crossover is at 0.778, not 0.76, so the old number (which the review also used) was wrong for the new coupling. I'll correct it, have the checker certify it, and rerun.

### TOOL CALL Bash  2026-12-29T01:45:39

````
command:
cd /WORK/PC-8100028; cat > probe/fix3.py <<'E'
def edit(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
edit('out/README.md',"about $0.76$","about $0.78$")
edit('out/proof.md',"(below about $0.76$ when $K_1$ is used)","(below about $0.78$ when $K_1$ is used, see claim 5)")
edit('out/verify.py',"    small = True\n","""    c1, c2 = kappa(Fr('0.77')), kappa(Fr('0.79'))
    x = below(s3(c1, K1), s2(c1)) and below(s2(c2), s3(c2, K1)); z = z and x
    info("the 2D rate is larger than the rate of claim 2 at b=0.77 and smaller at b=0.79:", bool(x))
    small = True
""")
open('out/log.md','a').write("""- 2026-12-29 (after 01:42). Changes: the bound on the other side is marked as known with its reference and taken out of the claims. The description of what is new is narrowed. Comparison table with the route through Z4 added, its numbers certified in claim 4. Theorem 1 now says that all three slab sizes must be large enough. Added Lemma 3a (the two definitions of the magnetisation agree), Lemma 7 (the slab tension is the usual interface tension) and Lemma 8 (2D strip tension from duality and the exact correlation length, replaces the quoted Onsager formula). Tests of Lemmas 7 and 8 added to the checker.
- 2026-12-29 (same step). Corrected one number: the 2D rate is the better one below b = 0.78, not 0.76. Now tested in claim 5.
""")
E
python3 -I probe/fix3.py; cat >> notes.md <<'E'
## Revision after notes_review.md (2026-12-29 01:41): all 10 items handled
1 lower bound known (#7343 Thm 2), out of claims. 2 cite 2101.05139, narrowed New. 3 Lemma 8 (proved from 1010.0526 Thm 2). 4 Lemma 3a. 5 Theorem 1 wording. 6 Lemma 7. 7 kept out of title. 8 log times from file mtimes. 9 "as described in". 10 gain table. Extra: 0.76 -> 0.78.
E
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c "PASS  " check_output.txt; tail -1 check_output.txt; grep "0.79" check_output.txt)
echo "- $(date -u '+%Y-%m-%d %H:%M'). Final run of the checker: all six claims pass, exit code 0. No printed constant of Theorems 1 and 2 changed." >> out/log.md
grep -n ";" out/*.md out/summary.json; tail -4 out/log.md | cut -c1-160
````

### TOOL RESULT  2026-12-29T01:46:09

````
exit 0
6
ALL CLAIMS PASS
    the 2D rate is larger than the rate of claim 2 at b=0.77 and smaller at b=0.79: True
- 2026-12-29 01:42. Public issue search repeated: no newer post on YM-B18. Opened arXiv:2101.05139 and arXiv:1010.0526. Tested the new lemmas in floating point:
- 2026-12-29 (after 01:42). Changes: the bound on the other side is marked as known with its reference and taken out of the claims. The description of what is n
- 2026-12-29 (same step). Corrected one number: the 2D rate is the better one below b = 0.78, not 0.76. Now tested in claim 5.
- 2026-12-29 01:46. Final run of the checker: all six claims pass, exit code 0. No printed constant of Theorems 1 and 2 changed.
````

## ASSISTANT  2026-12-29T01:46:10

Done.

## USER  2026-12-29T02:33:16

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T02:33:21

````
command:
cd /WORK/PC-8100028; date -u; ls -la --time-style=+%H:%M:%S . out out/*/ | grep -v '^d'; cat notes_review.md
````

### TOOL RESULT  2026-12-29T02:33:21

````
Tue Dec 29 02:33:21 UTC 2026
.:
total 168
-rw-rw-r--    1 user user 15311 00:59:43 notes_plan_review.md
-rw-rw-r--    1 user user  8258 00:59:43 notes_statement.md
-rw-rw-r--    1 user user  2617 01:45:39 notes.md
-rw-rw-r--    1 user user  7341 00:59:43 notes_plan.md
-rw-rw-r--    1 user user  2945 00:59:43 notes_literature.md
-rw-rw-r--    1 user user 15598 02:33:15 notes_review.md

out:
total 104
-rw-rw-r-- 1 user user  5639 01:45:39 README.md
-rw-rw-r-- 1 user user  2964 01:46:09 check_output.txt
-rw-rw-r-- 1 user user  2894 01:46:09 log.md
-rw-rw-r-- 1 user user 33306 01:45:39 proof.md
-rw-rw-r-- 1 user user  5439 01:44:47 summary.json
-rw-rw-r-- 1 user user  3448 01:44:47 sources.md
-rw-rw-r-- 1 user user 20951 01:45:39 verify.py

out/runs/:
total 20
-rw-rw-r-- 1 user user  450 01:29:11 link_mc_0.5.log
-rw-rw-r-- 1 user user  450 01:29:11 link_mc_1.0.log
-rw-rw-r-- 1 user user  450 01:29:08 link_mc_1.4.log

out/src/:
total 12
-rw-rw-r-- 1 user user 2208 01:28:27 link_mc.py
[setup line removed]
Closest earlier result: For the bound: the unwritten composition U(1) <= Z4 (Ginibre) + Z4 = two Z2 models + Lebowitz-Pfister (arXiv:2509.02850, Thm 8.2 and 9.1), which gives the Ising tension at artanh(e^-b), b < 1.5228. Written and public: issue #8703 (b <= 0.480). For the method: Rivera Ferraiuoli and Nissim, MIT SPUR 2024, Lemma 3.5 (same sign decomposition for the same dual height model, centred at an integer, no bound obtained). The submission does not cite it.
[setup line removed]

# Summary

The mathematics holds up. I found no error in the proof, the checker passes and reproduces `check_output.txt` byte for byte, and my own code reproduces every number. The result is strictly stronger than everything public that I could find. The hold is for two statements about prior work in the text that are wrong or too strong, and both can be repaired in about 15 minutes without touching the proof or the checker.

# Does it settle the whole question?

Question, part by part (from `input/problem.json`):

1. "there is an absolute c" such that the bound exp[-sigma(b) RT + c(R+T)] holds. Settled on the covered range with c = 0 (Theorem 2). Not narrowed.
2. "for every b > 0". Partly settled. Theorem 1 (comparison with the Ising ratio at kappa(b)) holds for every b, but it gives a positive rate only while kappa(b) > K_c. Proved constants: 0 < b <= 1.5290. Monte Carlo K_c: b < 1.7003. Every larger b is not touched. The README and Section 8 of the proof say so plainly.
3. "sigma(b) > 0 and R_1(b) with min(R,T) >= R_1(b)". Settled on the covered range with R_1 = 1 and explicit sigma(b) = 2(kappa - K_1)^2/kappa.
4. "coordinate rectangles". Settled, and slightly more (any planar set S of plaquettes).
5. "uniformly in free finite boxes containing the loop". Settled on the covered range. Same model, same weight exp(b sum cos theta_p), same observable.
6. Open line of the problem ("independent verification of the proof, encodings and physical correspondence" of Tomar). Not touched. The submission answers the "sharpen the string-tension bound" item of contributions_wanted only.

No hypothesis was added and no norm or model changed. "Partial result" is the right label.

# What I checked 
[... 13090 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:33:34

````
command:
cd /WORK/PC-8100028; mkdir -p dl/spur dl/gz; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -s -L -m 50 -A "$UA" -o dl/spur/p.pdf https://math.mit.edu/documents/spur/2024Ferraiuoli_Nissim.pdf & curl -s -L -m 50 -A "$UA" -o dl/gz/p.pdf "https://www.pnas.org/doi/pdf/10.1073/pnas.74.5.1800" & python3 -I /TOOLS/list_issues.py PC-141 | grep -i -E "B18|issue\(s\)" | cut -c1-200 & wait; file dl/*/p.pdf; gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/spur/p.txt dl/spur/p.pdf 2>&1 | tail -2; wc dl/spur/p.txt; head -45 dl/spur/p.txt | cut -c1-170; grep -n -E "Definition 3\.|Lemma 3\.|Theorem 3\.|unlikely|uniform|random coupling" dl/spur/p.txt | cut -c1-200
sed -n 95,128p /PAPERS/2611.38488.txt | cut -c1-600
````

### TOOL CALL WebFetch  2026-12-29T02:33:35

````
url:
https://pmc.ncbi.nlm.nih.gov/articles/PMC431006

prompt:
Title, authors, journal, year, abstract, and any formula for the simple cubic Watson integral in terms of Gamma functions or K, with its normalisation.
````

### TOOL RESULT  2026-12-29T02:33:37

````
50 issue(s) name PC-141
[1]   Done                    curl -s -L -m 50 -A "$UA" -o dl/spur/p.pdf https://math.mit.edu/documents/spur/2024Ferraiuoli_Nissim.pdf
[2]-  Done                    curl -s -L -m 50 -A "$UA" -o dl/gz/p.pdf "https://www.pnas.org/doi/pdf/10.1073/pnas.74.5.1800"
[3]+  Done                    python3 -I /TOOLS/list_issues.py PC-141 | grep -i -E "B18|issue\(s\)" | cut -c1-200
dl/gz/p.pdf:   HTML document, ASCII text, with very long lines (5230), with no line terminators
dl/spur/p.pdf: PDF document, version 1.5 (zip deflate encoded)
  514  3863 49271 dl/spur/p.txt
                           ONHEIGHTFUNCTIONSAND3DU(1)LATTICEGAUGETHEORY
                                               ENRIQUERIVERAFERRAIUOLI,RONNISSIM
                        Abstract. We study the duality relationship between three-dimensional Up1q lattice gauge the-
                        ory and random height functions. After reviewing past results, we outline possible directions
                        towards a new proof of the area law, and present a new qualitative result regarding level-set per-
                        colations of random height functions.
                                                          1. Introduction
                   Göpfert and Mack [GM82] showed that three-dimensional Up1q lattice gauge theory with Vil-
                lain actionfollowsthearealawandexhibitsexponentialdecayofcorrelationsatalltemperatures.
                With small modifications, this result holds for the Wilson action as well. Their idea was to start
                by making a duality transformation, so that the question becomes one about the integer-valued
                Gaussianfreefield, and then to transform it to a question about the Gaussian free field by insert-
                ing the integrality condition with δ functions and applying the Poisson summation formula. A
                similar representation was employed by Frölich and Spencer [FS82] to show that there is a phase
                transition in four dimensions.
                   Recently, Lammers[Lam23b]provedthattheexponentialdecay-polynomialdecayphasetran-
                sition for the XY model coincides with the localization-delocalization transition in a dual (two-
                dimensional) height functions model. He also provided a simple relationship between the expo-
                nential decay rates in the two models. Duality methods were also used directly in [vEL23b] to
                give an elementary proof that a transition occurs in the XY model, although not that the dual
                transition coincides.
                   WeoutlineanapproachtoextendthesenewideasinthedirectionofUp1qlatticegaugetheory.
                Todothis, we will consider integer-valued height functions models of the following form
                                                               1   ź ´Vph ´h q
                                                    µΛphq “             e     y  x ,
                                                              Z
                                                                Λ xyPE
                                                                      Λ
                                                            3
                   wherehereΛissomefinitesubsetofZ ,E areedges,andV issomesuper-Gaussianpotential
                                                                Λ
                function. In order for this measure to have finite mass, we also specify 0 boundary conditions. It
                wouldbeuseful to have
                                                       lim µ ph h q ď Ce´c|x|.
                                                          3  Λ   0 x
                                                       ΛÒZ
                Thisisknownfortheinteger-valuedGaussianfreefielddueto[GM82]. Innotationwewilldefine
                later, [Lam23a] proves that it is suffici
[... 2577 more characters cut ...]
````

### TOOL RESULT  2026-12-29T02:33:40

````
The content you provided is a browser verification page from pmc.ncbi.nlm.nih.gov. It says "Checking your browser before accessing pmc.ncbi.nlm.nih.gov ..." and contains no article, so I can't extract the title, authors, journal, year, abstract, or any formula for the simple cubic Watson integral.

If you paste the article text, or the page after the check completes, I can pull out those details and any Gamma-function or K-based expression with its normalisation.
````

### TOOL CALL Bash  2026-12-29T02:33:44

````
command:
cd /WORK/PC-8100028; sed -n '296,408p' dl/spur/p.txt | cut -c10-150; P=/TOOLS/read_paper.py; python3 -I $P 1004.1435 | sed -n '2,9p' | cut -c1-500; grep -n -E "Gamma|Watson|0\.505|1\.516" /PAPERS/1004.1435.txt | cut -c1-330 | head -14
````

### TOOL CALL Bash  2026-12-29T02:33:45

````
command:
cd /WORK/PC-8100028/out; grep -n -i -E "every constant is proved|sums converge|integrable in three|every b>0|embed" proof.md | cut -c1-260; sed -n 1,62p README.md; grep -n "Lammers" *.md summary.json | cut -c1-300
````

### TOOL RESULT  2026-12-29T02:33:45

````
Proof. The result follows immediately from from lemma 3.1, which is an equivalent notion in the
        settingofsuper-Gaussianpotentials. Seetheproofoflemma9.5in[Lam23a]formoredetails.                     □
        3.2. Percolation.
        Definition 3.4. (Level lines). For a P Z we define
                                     ˚     ˚     `                     ˘
                           L “txy PE :V |h ´a|`|h ´a| ďVpδh q`ρ u.
                            a              Λ        x           y                 xy     xy
          This is a percolation on dual plaquettes, where each plaquette is included if ‘the total energy
        ontheedgeismorethantheenergyitwouldtaketogofromh toatoh .’ Wealsolet
                                                             ď              x           y
                                                    L “ L.
                                                      ěa          b
        Its dual complement                                 běa
                             ˛                   `                     ˘
                            L “txyPE :V |h ´a|`|h ´a| ąVpδh q`ρ u
                             a             Λ        x           y                xy      xy
        alsoplaysanimportantroleandwillgiveusinformationaboutthetwo-pointcorrelationfunction.
        Thefollowing result is suggestive of this fact.
        Lemma3.5. (L˛ isarandomFK-Isingmodel). Conditional on |h´a|, the law of psgnph´aq,L˛q
                         a                                                                                    a
        is that of the Edwards-Sokal coupling of a percolation and an Ising model with coupling constants
                                    ˆ                                                       ˙
                                  1     `                     ˘      `                     ˘
                          K “ V |h ´a|`|h ´a| ´V |h ´a|´|h ´a|
                            xy    2         x           y               x           y
        and boundary conditions sgnpξxyq.
          The following is a qualitative result which seems to be in the right direction. A quantitative
        versionofthismightgiveexponentialdecayofthetwo-pointcovariancefunction. Itisessentialy
        a combination of arguments from [Lam23a] and [DGR+20].
        Theorem3.6. (Percolation occurs). For any super-Gaussian potential, L˛ and L percolate almost
                                                                                     1       0
        surely with respect to µ.
        Proof. Let 0 P T Ă Λ ⋐ Z3. By simple manipulations and lemma 3.5,
                                        L˛                   L˛                   ˛
                                         ě1                   ě1                 L
                                               c                   c              1    c
                                µΛ,0p0 ÐÝÑ T q ě µΛ,0p0 ÐÝÑ Λ q “ µΛ,0p0 ÐÑ Λ q
                                     `          ˛              ˘
                                               L
                                                1   c
                              “µ µ p0ÐÑΛ||h´1|q “µ p´sgnph ´1qq.
                                  Λ,0   Λ,0                          Λ,0          0
        Both sides of the inequality are written in terms of probabilities of local events. Taking Λ Ò Z3
        andkeeping T fixed,
                                               L˛
                                                ě1    c
                                         µp0 ÐÝÑ T q ě µp´sgnph ´1qq.
                                                                      0
        Since the law of h in µ is symmetric about 0 and log concave (see [She06]), the right-hand
                            0
                                                    3                  ˛
        side is strictly positive. Letting T Ò Z , we find that Lě1 percolates with 
[... 8016 more characters cut ...]
````

### TOOL RESULT  2026-12-29T02:33:45

````
16:**Theorem 1 (comparison).** For all $b>0$, all $\Lambda$ and $S$ as above, and all $L_1,L_2\ge3$ and $N\ge1$ that are large enough for $\Lambda$ to embed in the slab $T_{L_1}\times T_{L_2}\times[0,N]$ with $S$ horizontal,
22:The same holds with $K_c$ replaced by $K_1=0.252731\ldots$ (half the lattice Green integral) for all $b$ with $\kappa(b)>K_1$, in particular for $0<b\le1.5290$. In this form every constant is proved.
74:**Step 1. From the free box to closed 2-forms on a slab.** Rotate so that $S$ is horizontal. Let $X=T_{L_1}\times T_{L_2}\times[0,N]$ be the cell complex whose cubes are indexed by $T_{L_1}\times T_{L_2}\times\{1,\dots,N\}$, with $\Lambda$ embedded in $X$. 
87:Here $(\partial h)_p$ is the difference of the heights on the two sides of $p$. For a horizontal plaquette we orient it as (height above) minus (height below). So heights live on $T_{L_1}\times T_{L_2}\times\{1,\dots,N\}$, they are $0$ in the layers $0$ and
157:The sums converge to the integral, because $1/E(k)\le C|k|^{-2}$ is integrable in three dimensions. On the other hand take $x,y$ with disjoint boxes of radius $r$ around them that do not touch. Lemma 1(a), with infinite fields on all spins outside the two 
# PC-141, block YM-B18: the 3D U(1) string tension is at least an Ising interface tension

**Partial result.** The block asks for an area law at every coupling $b>0$ and invites sharper string-tension bounds.
This is a sharper bound on a bounded range of $b$, with a complete proof. It does not cover large $b$.

## Result

Compact U(1) on $\mathbb{Z}^3$, weight $\exp(b\sum_p\cos\theta_p)$, any free finite box, $C$ any coordinate rectangle $R\times T$ in it with $R,T\ge1$. Put $\kappa(b)=\frac12\log(I_0(b)/I_1(b))$ with Bessel functions $I_0,I_1$.

- **Comparison.** $0\le\langle\cos\theta_C\rangle\le\exp(-\tau(\kappa(b))RT)$ for every $b>0$, where $\tau(K)$ is the usual interface tension of the 3D Ising model at coupling $K$ (Lemma 7 of `proof.md` identifies the slab definition used in the proof with it).
- **Explicit form.** $\langle\cos\theta_C\rangle\le\exp(-s(b)RT)$ with $s(b)=2(\kappa(b)-K_c)^2/\kappa(b)$ as long as $\kappa(b)>K_c$, the critical Ising coupling. With the Monte Carlo value of $K_c$ this is $b<1.7003$.
- **Form with proved constants only.** $K_c$ may be replaced by $K_1<0.25273101$. This covers $0<b\le1.5290$.

Known, for comparison: $\langle\cos\theta_C\rangle\ge\exp(-2\kappa(b)RT)$ for every $b>0$. This is Theorem 2 (item 2) of issue #7343 and a classical consequence of Ginibre's inequality. It is not a result of this submission.

Lower bounds for the tension (rounded down):

| b | with $K_1$ (proved) | with $K_c\le0.221655$ (Monte Carlo) |
|---|---|---|
| 0.3 | 1.0312 | 1.1246 |
| 0.5 | 0.5861 | 0.6688 |
| 0.88 | 0.1802 | 0.2398 |
| 1.0 | 0.1124 | 0.1635 |
| 1.2 | 0.0395 | 0.0755 |
| 1.4 | 0.0055 | 0.0248 |
| 1.5 | 0.00027 | 0.0105 |

## Idea

By duality the loop is a ratio of partition functions of integer heights $h$. A trace inequality spreads the seam over a whole plane, where it becomes a boundary step from height 0 to height 1. Write $h-\frac12=s\,a$ with a sign $s$ and $a>0$. Given $a$, the signs are an Ising ferromagnet, and log-concavity of $n\mapsto I_n(b)$ shows that every coupling is at least $\kappa(b)$. Correlation inequalities do the rest.

## Claims

1. Comparison theorem at $\kappa(b)$. Proved in `proof.md`, Section 3. The program tests its two inequalities exactly on small systems.
2. Explicit area law with proved constants for $0<b\le1.5290$. Proved in Section 4. The program certifies the numbers.
3. The range $b<1.7003$ and the rates for $K_c$ in $[0.221654,0.221655]$. This interval is a Monte Carlo value, not a theorem.
4. $I_1(b)/I_0(b)<\tanh(b/2)$ for all $b>0$. So the bound is stronger than the one through the subgroup $\mathbb{Z}_4$. Proved in Section 6.
5. The rate $2\kappa-\log\coth\kappa$ from the 2D Ising model for $0<b\le0.9116$, better than claim 2 for $b$ below about $0.78$. Proved in Sec
[... 3737 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:34:34

````
command:
cd /WORK/PC-8100028; cat > probe/fix4.py <<'EOF'
import json
def edit(p,reps):
    s=open(p).read()
    for a,b in reps:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/proof.md',[
("that are large enough for $\\Lambda$ to embed in the slab $T_{L_1}\\times T_{L_2}\\times[0,N]$ with $S$ horizontal,","such that, with $S$ horizontal, the sides of $\\Lambda$ have at most $L_1-1$ and $L_2-1$ cells and its height has at most $N$ cells (so that $\\Lambda$ embeds in the slab $T_{L_1}\\times T_{L_2}\\times[0,N]$),"),
("In this form every constant is proved.","In this form no numerical input is used. The value of $K_1$ rests on a quoted classical identity, Watson's closed form (Q5)."),
("Used only for the number $K_1$.","This is Watson's result of 1939, quoted from the MathWorld page on Watson's triple integrals. The review arXiv:1004.1435 (Section 1.1) attributes it to Watson and gives the form $\\frac{\\sqrt3-1}{32\\pi^3}[\\Gamma(\\frac1{24})\\Gamma(\\frac{11}{24})]^2$ for three times this integral. `verify.py` checks that both forms agree to 40 digits, and compares with a quadrature. Used only for the number $K_1$."),
("The sums converge to the integral, because $1/E(k)\\le C|k|^{-2}$ is integrable in three dimensions.","The sums converge to the integral, for the following reason. Since $1-\\cos u\\ge2u^2/\\pi^2$ on $[-\\pi,\\pi]$, $1/E(k)\\le\\frac{\\pi^2}{4|k|^2}$. Fix $0<\\delta<1$. On $|k|\\ge\\delta$ the function $1/E$ is bounded and continuous, so there the Riemann sums converge. The part of the sum with $0<|k|<\\delta$ is small uniformly in $L$. Write $k=2\\pi n/L$ with $n\\in\\mathbb{Z}^3$. There are at most $26j^2$ points $n$ with $\\max_i|n_i|=j$, and $|n|\\ge j$ for them, so $\\sum_{0<|n|<R}|n|^{-2}\\le26R$. With $R=\\delta L/(2\\pi)$ this part is at most $L^{-3}\\frac{L^2}{16}\\cdot26\\frac{\\delta L}{2\\pi}<\\delta$. The integral over $|k|<\\delta$ is at most $(2\\pi)^{-3}\\frac{\\pi^2}4\\cdot4\\pi\\delta=\\delta/8$. Let $L\\to\\infty$ and then $\\delta\\to0$."),
("(1), (2), (3), Step 4 and (4) prove the first inequality of Theorem 1.","(1), (2), (3), Step 4 and (4) prove the first inequality of Theorem 1.\n\n*Relation to earlier work.* The same formula for the couplings, with $|h-a|$ for an integer $a$ in place of $|h-\\frac12|$, is Lemma 3.5 of Rivera Ferraiuoli and Nissim, On height functions and 3D U(1) lattice gauge theory (MIT SPUR 2024). At an integer centre a height can sit at the centre, and then its couplings are $0$. Section 4.1 of that paper names this as a reason why domination by one fixed Ising-type model seems unlikely. At the centre $\\frac12$ no height sits at the centre, no coupling vanishes, and Lemma 4 gives the uniform bound."),
])
R='out/README.md'; s=open(R).read()
def cut(a,b): i=s.index(a); return s[i:s.index(b,i)]
known=cut("- Known too: given","- The absence of a prefactor")
edit(R,[
("**Partial result.** The block asks for an area law at every coupling $b>0$ and invites sharper string-tension bounds.\nThis is a sharper bound on a bounded range of $b$, with a complete proof. It does not cover large $b$.",
 "**Partial result.** For every $b>0$ the U(1) string tension is at least the interface tension of the 3D Ising model at the coupling $\\kappa(b)=\\frac12\\log(I_0(b)/I_1(b))$. This gives an explicit area law on a bounded range of $b$.\nThe block asks for an area law at every coupling $b>0$ and invites sharper string-tension bounds. This result sharpens the bound. It does not give an area law for large $b$, where the Ising tension at $\\kappa(b)$ is zero."),
("- **Form with proved constants only.** $K_c$ may be replaced by $K_1<0.25273101$. This covers $0<b\\le1.5290$.","- **Form without numerical input.** $K_c$ may be replaced by $K_1<0.25273101$, half of the lattice Green integral. This covers $0<b\\le1.5290$. The value of $K_1$ uses Watson's closed form, a quoted classical identity."),
("shows that every coupling is at least $\\kappa(b)$. Correlation","shows that every coupling is at least $\\kappa(b)$, with equality when both heights are 0 or 1. The centre $\\frac12$ matters. At an integer centre a coupling is zero as soon as one height sits at the centre, and no uniform bound is possible. Correlation"),
("- Area law at every $b$ with very small constants: claimed by Tomar, arXiv:2611.38488 (not verified here). Issue #7432 enlarges its constants at large $b$.",
 "- Area law at every $b$ with explicit but extremely small constants: claimed by Tomar, arXiv:2611.38488, Theorem 1.2 (not verified here). Its bound (1.3) reads $\\sigma(b)\\ge5.4\\cdot10^{-24}(Kb)^{-1/2}e^{-2.49436Kb}$ for $K>377.38$ and $b\\ge\\beta_0(K)$, and for smaller $b$ it uses the value at $\\beta_0(K)$. Issue #7432 claims the condition $K>14.60$ in place of $K>377.38$ (not verified here)."),
("| through $\\mathbb{Z}_4$ | $b\\le1.3964$ | $b<1.5229$ | 0.0919 |","| through $\\mathbb{Z}_4$ (rounded up) | $b<1.3965$ | $b<1.5229$ | 0.0920 |"),
("| here | $b\\le1.5290$ | $b<1.7003$ | 0.1124 |","| here (rounded down) | $b\\le1.5290$ | $b<1.7003$ | 0.1124 |"),
(known,r"""- **Closest earlier use of the method**: E. Rivera Ferraiuoli and R. Nissim, On height functions and 3D U(1) lattice gauge theory (MIT SPUR 2024). They study the integer heights dual to 3D U(1) and look for a new proof of the area law. Their Lemma 3.5 says that, given $|h-a|$ for an integer $a$, the signs of $h-a$ are an Ising model with couplings of the same form as ours. Their Section 4.1 says that domination by one fixed model seems unlikely, since several couplings are expected to be zero. They do not obtain a bound on the string tension. The Ising law of the signs given $|h|$ is used earlier by Lammers and Ott, arXiv:2101.05139, centred at 0.
- New here: the half-integer centre, at which no coupling vanishes, the uniform lower bound $\kappa(b)$ on the couplings from log-concavity of the Bessel weights, its use for the step free energy, and so the inequality between the U(1) and the Ising tension at $\kappa(b)$ with the closed formula. We found no earlier bound of comparable size for $0.88<b<1.70$.
"""),
])
edit('out/sources.md',[
("This is the closest earlier use of the decomposition.","Centred at 0. Comparison."),
("- P. Lammers and S. Ott,","- E. Rivera Ferraiuoli and R. Nissim, On height functions and 3D U(1) lattice gauge theory, MIT SPUR 2024, https://math.mit.edu/documents/spur/2024Ferraiuoli_Nissim.pdf. Introduction, Definition 3.4, Lemma 3.5, Theorem 3.6, Section 4.1. This is the closest earlier use of the sign decomposition, for the same dual height model, centred at an integer. It contains no bound on the string tension. Nothing in the proof depends on it.\n- P. Lammers and S. Ott,"),
("Closed forms of the third integral.","Closed forms of the third integral, used for the number K_1.\n- Lattice Green functions in all dimensions, arXiv:1004.1435, https://arxiv.org/abs/1004.1435. Section 1.1. Attribution of the simple cubic integral to Watson 1939 and a second closed form, used as a check. The original papers of Watson and of Glasser and Zucker could not be opened."),
])
edit('out/verify.py',[
("    return bool(ok)\n\n# ---------------------------------------------------------------- exact finite tests","""    # second published form (arXiv:1004.1435, Section 1.1), for three times the integral
    gam2 = (mp.sqrt(3) - 1) / (32 * mp.pi ** 3) * (mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(11) / 24)) ** 2 / 6
    ok &= abs(gam2 - gam) < mp.mpf(10) ** -40
    return bool(ok)

# ---------------------------------------------------------------- exact finite tests"""),
('info("enclosures against 50-digit values:", ok)','info("enclosures against 50-digit values, two closed forms of K1 agree to 40 digits:", ok)'),
])
J='out/summary.json'; r=json.load(open(J))
def sub(k,a,b):
    n=[i for i,v in enumerate(r[k]) if v.startswith(a)]; assert len(n)==1,(k,a,n); r[k][n[0]]=b
sub("notes","Closest earlier result","Closest earlier result: the composition U(1) <= Z4 (Ginibre), Z4 = two Z2 gauge models (Grosse, Lang, Nicolai 1981, arXiv:2402.06374), Z2 area law with the Ising surface tension (Lebowitz and Pfister 1981, as described in arXiv:2509.02850), which we did not find written down for U(1). It would give b < 1.3965 without numerical input and a rate of at most 0.0920 at b = 1. Here b <= 1.5290 and 0.1124")
sub("notes","New: the sign","Closest earlier use of the method: E. Rivera Ferraiuoli and R. Nissim, On height functions and 3D U(1) lattice gauge theory (MIT SPUR 2024), Lemma 3.5, the same sign decomposition of the same dual heights at an integer centre, where couplings can vanish, without a bound on the tension. See also Lammers and Ott, arXiv:2101.05139. New: the centre 1/2, at which no coupling vanishes, the uniform bound kappa(b) from log-concavity, and its use for the step free energy")
r["notes"].append("The claimed all-coupling theorem of arXiv:2611.38488 has explicit but extremely small constants: 5.4e-24 (K b)^(-1/2) exp(-2.49436 K b) with K > 377.38 for large b, and issue #7432 claims K > 14.60. Neither is verified here")
r["notes"].append("The number K_1 uses Watson's closed form of the lattice Green integral, a quoted classical identity")
sub("sources","P. Lammers","P. Lammers and S. Ott, arXiv:2101.05139, https://arxiv.org/abs/2101.05139, Ising law of the signs of a height function given its absolute value, centred at 0")
r["sources"].insert(8,"E. Rivera Ferraiuoli and R. Nissim, On height functions and 3D U(1) lattice gauge theory, MIT SPUR 2024, https://math.mit.edu/documents/spur/2024Ferraiuoli_Nissim.pdf, Lemma 3.5 and Section 4.1, closest earlier use of the sign decomposition")
r["sources"].append("Lattice Green functions in all dimensions, arXiv:1004.1435, https://arxiv.org/abs/1004.1435, Section 1.1, attribution and second closed form of Watson's integral")
a="With the proved bound K_c <= K_1 < 0.25273101 in place of K_c, all constants are rigorous and the range is"; assert a in r["result"]
r["result"]=r["result"].replace(a,"With the proved bound K_c <= K_1 < 0.25273101 in place of K_c no numerical input is needed and the range is")
json.dump(r,open(J,'w'),indent=1)
EOF
python3 -I probe/fix4.py && (cd out; python3 -I verify.py > ../probe/new_out.txt 2>&1; echo exit $?; diff check_output.txt ../probe/new_out.txt; cp ../probe/new_out.txt check_output.txt; grep -c "^CLAIM .: PASS" check_output.txt; tail -1 check_output.txt)
N=$(date -u '+%Y-%m-%d %H:%M'); cat >> out/log.md <<E
- 2026-12-29 02:33. Received the second report. No error in the proof or the checker. Two statements about earlier work had to change.
- $N. Public issue search repeated: no newer post on YM-B18. Opened the MIT SPUR 2024 paper of Rivera Ferraiuoli and Nissim, which our searches had missed, and named it as the closest earlier use of the sign decomposition. Replaced "no earlier explicit bound" by "no earlier bound of comparable size" and gave the claimed constants of arXiv:2611.38488. Rounded the numbers of the Z4 route up. Stated the embedding condition of Theorem 1, completed the convergence step in Lemma 6, and marked Watson's closed form as quoted, with a second form as a check. The introduction of the README now starts with the comparison for every b.
- $N. Final run of the checker: all six claims pass, exit code 0. No printed bound of ours changed.
E
cat >> notes.md <<'E'
## Second revision (review of 02:33): P1 SPUR 2024 cited (Lemma 3.5, Sec 4.1), P2 wording and Tomar (1.3), M1-M5 done. M5's "equality case in two dimensions" NOT used: we have no such statement, only equality in Lemma 4 at a=a'=1/2.
E
python3 -I -m json.tool out/summary.json >/dev/null && echo json ok
grep -n ";" out/*.md out/summary.json; grep -rn -i -E "notes_plan\.md|notes_review\.md|8100028|attack|ref/" out; grep -n -E "0\.0919|1\.3964|no earlier explicit|every constant|proved constants" out/*.md out/summary.json | cut -c1-200
````

### TOOL RESULT  2026-12-29T02:35:14

````
exit 0
6c6
<     enclosures against 50-digit values: True
---
>     enclosures against 50-digit values, two closed forms of K1 agree to 40 digits: True
6
ALL CLAIMS PASS
json ok
out/README.md:35:2. Explicit area law with proved constants for $0<b\le1.5290$. Proved in Section 4. The program certifies the numbers.
out/README.md:51:| | range, proved constants | range, Monte Carlo $K_c$ | rate at $b=1$, proved |
out/README.md:62:Every $b\ge1.7004$ (with proved constants every $b\ge1.5291$). The bound is not sharp near the end of its range, where it tends to 0. The verification of the all-coupling theorem of a
out/log.md:19:- 2026-12-29 02:35. Public issue search repeated: no newer post on YM-B18. Opened the MIT SPUR 2024 paper of Rivera Ferraiuoli and Nissim, which our searches had missed, and named it as 
out/summary.json:33:  "Open: all b >= 1.7004 (with proved constants all b >= 1.5291). The all-coupling theorem of arXiv:2611.38488 is not verified here",
````

### TOOL CALL Bash  2026-12-29T02:35:19

````
command:
cd /WORK/PC-8100028/out; sed -i 's/and no uniform bound is possible\./and no positive uniform bound is possible./' README.md; grep -c "no positive uniform bound" README.md; tail -2 log.md | cut -c1-120; ls
````

### TOOL RESULT  2026-12-29T02:35:19

````
1
- 2026-12-29 02:35. Public issue search repeated: no newer post on YM-B18. Opened the MIT SPUR 2024 paper of Rivera Ferr
- 2026-12-29 02:35. Final run of the checker: all six claims pass, exit code 0. No printed bound of ours changed.
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-29T02:35:21

Done.

## USER  2026-12-29T02:49:42

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T02:49:46

````
command:
cd /WORK/PC-8100028; date -u; ls -la --time-style=+%H:%M:%S notes_review.md out; cat notes_review.md
````

### TOOL RESULT  2026-12-29T02:49:47

````
Tue Dec 29 02:49:47 UTC 2026
-rw-rw-r-- 1 user user 14267 02:49:41 notes_review.md

out:
total 108
drwxrwxr-x 4 user user  4096 02:35:19 .
drwxrwxr-x 6 user user  4096 02:49:41 ..
-rw-rw-r-- 1 user user  6947 02:35:19 README.md
-rw-rw-r-- 1 user user  3007 02:35:14 check_output.txt
-rw-rw-r-- 1 user user  3787 02:35:14 log.md
-rw-rw-r-- 1 user user 35027 02:34:34 proof.md
-rw-rw-r-- 1 user user  6505 02:34:34 summary.json
drwxrwxr-x 2 user user  4096 01:28:27 runs
-rw-rw-r-- 1 user user  4160 02:34:34 sources.md
drwxrwxr-x 2 user user  4096 01:28:27 src
-rw-rw-r-- 1 user user 21243 02:34:34 verify.py
[setup line removed]
Closest earlier result: Composition Ginibre (U(1) loop <= Z4 loop) + Z4 = two Z2 gauge models + Lebowitz-Pfister 1981 (Z2 tension = Ising surface tension, as described in arXiv:2509.02850 Thm 8.2, 9.1), which gives the same kind of bound at the smaller coupling artanh(e^-b), range b < 1.3965 proved. Not found written down for U(1). Closest use of the method: Rivera Ferraiuoli and Nissim, MIT SPUR 2024, Lemma 3.5 (sign decomposition at an integer centre, no tension bound). Closest accepted post: #8703 (b <= 0.480, with a perimeter constant).
[setup line removed]

Review session 2026-12-29, 02:35 to 02:49 UTC. Own code in `ref/` (test1.py, test2.py, test3.py, ivcheck.py, textcheck.py, pdftext.py).

## Does it settle the whole question?

| Part of the question | Status | Claim that covers it |
|---|---|---|
| "there is an absolute c" | settled on the covered range only | c = 0 (Theorem 2) |
| "for every b > 0" | NOT settled, narrowed | Theorem 2 holds for kappa(b) > K_c. Proved constants: 0 < b <= 1.5290. With Monte Carlo K_c: b < 1.7003. Theorem 1 holds for every b but is empty where the Ising tension is 0 |
| "sigma(b) > 0 and R_1(b)" | settled on the range | sigma = 2(kappa-K_1)^2/kappa, or 2 kappa - log coth kappa for b <= 0.9116. R_1 = 1 |
| "<cos theta_C> <= exp[-sigma RT + c(R+T)] whenever min(R,T) >= R_1" | settled on the range, in a stronger form (no perimeter term, any planar plaquette set S) | Theorems 1 to 3 |
| "coordinate rectangles, uniformly in free finite boxes containing the loop" | settled, same model and same quantity | Step 1 of the proof |
| "independent verification of the proof (Tomar), encodings and physical correspondence" | not touched | said so in the README, Section "What stays open" |

No word of the model was changed (Wilson weight exp(b sum cos), each plaquette once, free box, Haar links, <cos theta_C>). The range of b is narrowed, and the submission says so in its first paragraph. "Partial result" is the right type. The block's "contributions wanted" line asks to "sharpen the string-tension bound", which is what this does.

## What I checked and how

### 1. Statement
Same model and conventions as `input/problem.json`. Claim type "partial result" in README.md and summary.json. OK.

### 2. Proof, line by line (proof.md)
I read all of Sections 0 to 7. I found no error. Notes per step, with my own tests:

- Lemma 1 (duplicate variables, Ginibre/Lebowitz type). Proof correct. My enumeration on random graphs with |J'| <= J, |h'| <= h: 2941 pairs, 0 violations of (a) and (b) (`ref/test3.py`).
- Lemma 2 (Z+-/Z++ non-increasing in every coupling). Follows from Lemma 1(a), boundary bonds included. Correct.
- Lemmas 3, 3a. Correct. 3a is needed because Duminil-Copin and Tassion define the plus state as the h -> 0 limit of free states. I opened their Theorem 2.1 and the definition above it (lines 526 to 548 of the cached text) and the submission's reading is right. The bound is invariant under the convention for counting pairs, since it only involves beta_c/beta.
- Step 1 (free box to closed 2-
[... 10915 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:50:11

````
command:
cd /WORK/PC-8100028; T=/TOOLS
(python3 -I $T/list_issues.py PC-141 | grep -i -E "B18|issue\(s\)" | cut -c1-200) & 
(python3 -I $T/read_paper.py 2605.02156 > probe/s.txt 2>&1; sed -n '1,9p' probe/s.txt | cut -c1-1200; F=/PAPERS/2605.02156.txt; ls -la $F; grep -n -i -E "Ising|height function|string tension|1/2" $F | cut -c1-240 | head -25) &
cat > probe/t3.py <<'E'
import mpmath as mp, math, numpy as np
from scipy.special import iv
# K1 by one-dimensional quadrature: inner two integrals = 1/agm(a, sqrt(a^2-4)), a=3-cos u
mp.mp.dps=40
f=lambda u:(lambda d: 1/mp.agm(2+d,mp.sqrt(d*(4+d))))(2*mp.sin(u/2)**2)
q=mp.quad(f,[0,mp.mpf(1)/4,1,2,mp.pi])/mp.pi/2
g=mp.sqrt(6)/(192*mp.pi**3)*mp.gamma(mp.mpf(1)/24)*mp.gamma(mp.mpf(5)/24)*mp.gamma(mp.mpf(7)/24)*mp.gamma(mp.mpf(11)/24)
print('K1 quad',q,'diff',mp.nstr(q-g,5))
# 2D XY, free box of A x B faces, <cos(th_0-th_{R e1})> by heights (transfer over columns), bound exp(-s2 R)
def xy(A,B,b,R,j,H=5):
    v=np.arange(-H,H+1);m=len(v);w=lambda d:iv(np.abs(d),b)
    lay=np.array(np.meshgrid(*[v]*B,indexing='ij')).reshape(B,-1).T
    def col(s):
        x=np.vstack([0*lay[:,0],lay.T,0*lay[:,0]]);p=1
        for z in range(B+1):p=p*w(x[z+1]-x[z]-(1 if (s and z==j) else 0))
        return p
    T=1
    for z in range(B):T=T*w(lay[:,None,z]-lay[None,:,z])
    e=np.prod(w(lay),axis=1)
    def Z(R):
        u=e
        for i in range(A):
            u=u*col(i<R); u=(T@u) if i<A-1 else u
        return float(u@e)
    return Z(R)/Z(0)
bad=0
for b in (.2,.5,.8,.91):
    k=.5*math.log(iv(0,b)/iv(1,b));s=2*k-math.log(1/math.tanh(k))
    for A,B in ((1,1),(2,2),(4,2),(6,2)):
        for j in range(B+1):
            for R in range(1,A+1):
                W=xy(A,B,b,R,j,4);bad+=not((iv(1,b)/iv(0,b))**R-1e-9<=W<=math.exp(-s*R))
    print(b,'W(6x2,R=6,mid)',xy(6,2,b,6,1,4),'bound',math.exp(-6*s))
print('bad',bad)
E
timeout 100 python3 -I probe/t3.py & wait
````

### TOOL CALL WebSearch  2026-12-29T02:50:12

````
query:
rigorous lower bound critical inverse temperature planar XY model square lattice exponential decay beta < 0.88 Aizenman Simon improved "I_1" "I_0" sqrt(2)-1

mode:
standard
````

### TOOL RESULT  2026-12-29T02:50:13

````
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ls: cannot access '/PAPERS/2605.02156.txt': No such file or directory
grep: /PAPERS/2605.02156.txt: No such file or directory
K1 quad 0.2527310098586630030260020266135701299926 diff -5.7397e-42
0.2 W(6x2,R=6,mid) 1.3920922787977106e-06 bound 3.2159679155133227e-06
0.5 W(6x2,R=6,mid) 0.0008174857434915358 bound 0.003960469844135153
0.8 W(6x2,R=6,mid) 0.02155602065558387 bound 0.28025115292481406
0.91 W(6x2,R=6,mid) 0.046743586433500225 bound 0.9821707271817676
bad 0
50 issue(s) name PC-141
[1]   Done                    ( python3 -I $T/list_issues.py PC-141 | grep -i -E "B18|issue\(s\)" | cut -c1-200 )
[2]-  Done                    ( python3 -I $T/read_paper.py 2605.02156 > probe/s.txt 2>&1; sed -n '1,9p' probe/s.txt | cut -c1-1200; F=/PAPERS/2605.02156.txt; ls -la $F; grep -n -i -E "Ising|height function|string tension|1/2" $F | cut -c1-240 | head -25 )
[3]+  Done                    timeout 100 python3 -I probe/t3.py
````

### TOOL CALL Bash  2026-12-29T02:50:14

````
command:
cd /WORK/PC-8100028/out; grep -n -E "Corollary 5|Q4|Prop(osition)? 9\.1|0\.7645|n\\\\beta|n beta|prefactor .n|U\(2\)|U\(n\)" *.md summary.json verify.py | cut -c1-330; grep -n -E "after 01:42|same step" log.md | cut -c1-120; grep -n -B1 -A4 "quad = \|def down\|tail of the time" verify.py
````

### TOOL RESULT  2026-12-29T02:50:14

````
README.md:39:6. For closed groups $G\subseteq U(n)$ that contain the scalars, the same bounds with prefactor $n$ at $b=n\beta$. Proved in Section 7 from a quoted comparison of Fröhlich.
README.md:58:- The absence of a prefactor and of a perimeter term is a standard effect of reflection positivity and is not claimed as an advance.
log.md:9:- 2026-12-29 01:25 (file). First full run of the checker: claim 6 failed, because 1.5290/2 was compared with 0.7645 through a rounded interval. Replaced by exact fractions. Added a strip test of the 2D formula. Second run: all claims pass.
proof.md:30:**Corollary 5 (groups containing the scalars).** Let $G\subseteq U(n)$ be a closed group that contains all scalars of modulus one, with weight $\exp(\beta\sum_p\operatorname{Re}\operatorname{Tr}U_p)$ on $\Lambda$. Then $|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|\le n\,W_{\Lambda,n\beta}(C)$, so Theorems 1 to 3 at
proof.md:32:Theorem 2 has no prefactor and no perimeter term. That feature is not special to this proof. For this model it follows from reflection positivity as soon as an asymptotic area law is known. The content is the value of the rate and the range of $b$.
proof.md:42:(Q4) *Fröhlich's comparison*, as proved in Proposition 9.1 of arXiv:2611.38488. Its statement has the constants $2n$ and $2n\beta$, and its proof gives $n$ and $n\beta$. Used only for Corollary 5.
proof.md:191:## 7. Proof of Corollary 5
proof.md:193:(Q4) gives $|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|\le n\,W_{\Lambda,n\beta}(C)$. Insert Theorems 1 to 3. For $n=2$ the certified range $n\beta\le1.5290$ is $\beta\le0.7645$ (claim 6). ∎
sources.md:3:- T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488. Definition 1.1, inequality (2.1), Theorem 2.1, Section 1.2, Proposition 9.1 with proof. Used for the model, Ginibre's inequality and the U(n) comparison.
summary.json:7: "result": "For compact U(1) on the 3D lattice with weight exp(b sum cos theta_p), let kappa(b) = (1/2) log(I_0(b)/I_1(b)). For every b > 0, every free finite box and every R x T rectangle in it, the Wilson loop is at most exp(-tau(kappa(b)) RT), where tau(K) is the interface tension of the 3D Ising model at coupli
summary.json:10:  "T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488, model, Ginibre inequality (2.1), Theorem 2.1, Proposition 9.1",
summary.json:36:  "Known and only restated: the bound exp(-2 kappa(b) RT) from below (issue #7343, Theorem 2, and Ginibre). Issues #7343 (area law for b <= 0.0424), #8703 (b <= 0.480 with a perimeter constant) and #7432 (large b) are the earlier upper bounds on this block. No prefactor and no perimeter term is a standard effect o
verify.py:359:    ok = below(K1, kappa(2 * Fr('0.7645')))
verify.py:361:    info("U(2): kappa(2 beta) > K1 at beta = 0.7645, and at beta = 0.5 the rate is at least 0.1124:", bool(ok and t.a > mp.mpf('0.1124')))
verify.py:362:    claim(6, ok and t.a > mp.mpf('0.1124'), "numbers of the U(n) corollary (the reduction to U(1) is quoted)")
15:- 2026-12-29 (after 01:42). Changes: the bound on the other side is marked as known with its reference and taken out 
16:- 2026-12-29 (same step). Corrected one number: the 2D rate is the better one below b = 0.78, not 0.76. Now tested in
47-def s2(k): return 2 * k - iv.log((1 + iv.exp(-2 * k)) / (1 - iv.exp(-2 * k)))
48:def down(x, d):                            # lower end rounded down to d decimals, as Fraction
49-    m = math.floor(mp.mpf(x.a) * mp.mpf(10) ** d)
50-    return Fr(m, 10 ** d)
51-
52-# K1 = (1/2) Watson integral, theta function form
--
67-        ok &= k.a <= w <= k.b
68:    quad = mp.quad(lambda t: mp.exp(-3 * t) * mp.besseli(0, t) ** 3, [0, 1, 4, 16, 64]) 
69:    # tail of the time integral: e^{-t} I_0(t) = (2 pi t)^{-1/2}(1 + 1/(8t) + 9/(128 t^2) + ...)
70-    T = mp.mpf(64); c = (2 * mp.pi) ** (-mp.mpf(3) / 2)
71-    quad += c * (2 / mp.sqrt(T) + mp.mpf(3) / 8 * (mp.mpf(2) / 3) * T ** (-mp.mpf(3) / 2))
72-    ok &= abs(quad / 2 - mp.mpf(K1.a)) < mp.mpf(
[... 163 more characters cut ...]
````

### TOOL RESULT  2026-12-29T02:50:19

````
Web search results for query: "rigorous lower bound critical inverse temperature planar XY model square lattice exponential decay beta < 0.88 Aizenman Simon improved "I_1" "I_0" sqrt(2)-1"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2110.09465.pdf"},{"title":"van%20Engelenburg 2022 Communications%20in%20Mathematical%20Physics vor","url":"https://repositum.tuwien.at/bitstream/20.500.12708/139351/1/van%20Engelenburg-2022-Communications%20in%20Mathematical%20Physics-vor.pdf"},{"title":"1 Introduction and Main Result","url":"https://link.springer.com/10.1007/s00220-022-04550-3"},{"title":"1 Introduction and Main Result","url":"https://link.springer.com/article/10.1007/s00220-022-04550-3"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2301.06905"},{"title":"Phase transitions in generalized XY models","url":"https://arxiv.org/pdf/2608.04972"},{"title":"An elementary proof of phase transition","url":"https://ar5iv.labs.arxiv.org/html/2110.09465"},{"title":"Phase transitions for the $XY$ model in non-uniformly elliptic and Poisson-Voronoi environments","url":"https://arxiv.org/pdf/2311.16546"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.28473.pdf"},{"title":"unical.it","url":"https://www.mat.unical.it/~gianfelice/lavori/kacrot2s.pdf"}]

The single search didn't turn up the specific bound you asked about. None of the results mention a β < 0.88 threshold, the Aizenman–Simon I₁/I₀ formulation, or a sqrt(2)−1 expression, so I can't confirm those details.

What the results do cover is the general landscape:

- **Fröhlich and Spencer** were the first to rigorously prove a power-law lower bound at low temperatures, which established the BKT transition. Their work also derived analogous results for the Villain spin model.
- **Van Engelenburg and Lis** gave an elementary proof of the same low-temperature power-law lower bound. They use elementary methods to obtain it for the planar XY spin model. Their argument relies on the Lieb–Rivasseau and Messager–Miracle-Solé inequalities to turn the absence of exponential decay into a power-law bound.
- **Lammers** works on the square lattice and shows that for any fixed inverse temperature, the XY correlation length equals twice the height-function correlation length. The paper also notes that a unique critical inverse temperature exists separating the exponential-decay regime from the BKT regime.
- **Aizenman et al.** handled the analogous Villain model result, and the XY model was later covered as well.
- A recent preprint on the mass of the 2D XY model notes that Fröhlich and Spencer proved polynomial decay for sufficiently large β, which showed that the BKT inverse temperature lies in (0, ∞).

For the explicit numerical bound (β < 0.88) and the Aizenman–Simon I₁/I₀ analysis, I'd recommend checking the original Aizenman–Simon paper (1980s, on the Villain/XY models) or follow-up surveys directly, since this search didn't reach them.


````

### TOOL CALL Bash  2026-12-29T02:51:02

````
command:
cd /WORK/PC-8100028; sed -n '1,75p' notes_review.md | cut -c1-900; echo =====; sed -n '28,34p;40,44p;189,196p' out/proof.md; echo ====; sed -n '64,82p;345,375p' out/verify.py; grep -n "certified constants" out/verify.py
````

### TOOL RESULT  2026-12-29T02:51:03

````
[setup line removed]
Closest earlier result: Composition Ginibre (U(1) loop <= Z4 loop) + Z4 = two Z2 gauge models + Lebowitz-Pfister 1981 (Z2 tension = Ising surface tension, as described in arXiv:2509.02850 Thm 8.2, 9.1), which gives the same kind of bound at the smaller coupling artanh(e^-b), range b < 1.3965 proved. Not found written down for U(1). Closest use of the method: Rivera Ferraiuoli and Nissim, MIT SPUR 2024, Lemma 3.5 (sign decomposition at an integer centre, no tension bound). Closest accepted post: #8703 (b <= 0.480, with a perimeter constant).
[setup line removed]

Review session 2026-12-29, 02:35 to 02:49 UTC. Own code in `ref/` (test1.py, test2.py, test3.py, ivcheck.py, textcheck.py, pdftext.py).

## Does it settle the whole question?

| Part of the question | Status | Claim that covers it |
|---|---|---|
| "there is an absolute c" | settled on the covered range only | c = 0 (Theorem 2) |
| "for every b > 0" | NOT settled, narrowed | Theorem 2 holds for kappa(b) > K_c. Proved constants: 0 < b <= 1.5290. With Monte Carlo K_c: b < 1.7003. Theorem 1 holds for every b but is empty where the Ising tension is 0 |
| "sigma(b) > 0 and R_1(b)" | settled on the range | sigma = 2(kappa-K_1)^2/kappa, or 2 kappa - log coth kappa for b <= 0.9116. R_1 = 1 |
| "<cos theta_C> <= exp[-sigma RT + c(R+T)] whenever min(R,T) >= R_1" | settled on the range, in a stronger form (no perimeter term, any planar plaquette set S) | Theorems 1 to 3 |
| "coordinate rectangles, uniformly in free finite boxes containing the loop" | settled, same model and same quantity | Step 1 of the proof |
| "independent verification of the proof (Tomar), encodings and physical correspondence" | not touched | said so in the README, Section "What stays open" |

No word of the model was changed (Wilson weight exp(b sum cos), each plaquette once, free box, Haar links, <cos theta_C>). The range of b is narrowed, and the submission says so in its first paragraph. "Partial result" is the right type. The block's "contributions wanted" line asks to "sharpen the string-tension bound", which is what this does.

## What I checked and how

### 1. Statement
Same model and conventions as `input/problem.json`. Claim type "partial result" in README.md and summary.json. OK.

### 2. Proof, line by line (proof.md)
I read all of Sections 0 to 7. I found no error. Notes per step, with my own tests:

- Lemma 1 (duplicate variables, Ginibre/Lebowitz type). Proof correct. My enumeration on random graphs with |J'| <= J, |h'| <= h: 2941 pairs, 0 violations of (a) and (b) (`ref/test3.py`).
- Lemma 2 (Z+-/Z++ non-increasing in every coupling). Follows from Lemma 1(a), boundary bonds included. Correct.
- Lemmas 3, 3a. Correct. 3a is needed because Duminil-Copin and Tassion define the plus state as the h -> 0 limit of free states. I opened their Theorem 2.1 and the definition above it (lines 526 to 548 of the cached text) and the submission's reading is right. The bound is invariant under the convention for counting pairs, since it only involves beta_c/beta.
- Step 1 (free box to closed 2-forms on the slab, Ginibre). Correct. Restriction is a surjective homomorphism, Haar goes to Haar, the cocycle omega is closed and has period 1 on the torus, H_2 of the slab is generated by the torus. Ginibre in the form (2.1) of arXiv:2611.38488 (opened, lines 329 to 341) gives monotonicity in every coupling.
- Step 2 (duality to integer heights). Correct. The annihilator of the closed forms is the image of the boundary map from cubes, which is injective.
- Step 3 (seam spreading by Schatten-Hoelder). Correct. g f_i is bounded and summable, the transfer operator is a positive convolution operator, so A_i is positive and trace class. My test
[... 12822 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:51:04

````
command:
cd /WORK/PC-8100028/out; sed -n '30,75p' README.md | cut -c1-600; echo ====; python3 -I -c "
import json;d=json.load(open('summary.json'))
for k,v in d.items():
    if k!='sources': print(k,'::',v)" | cut -c1-3500; tail -5 log.md | cut -c1-500; tail -25 check_output.txt; tail -15 ../notes.md | cut -c1-300
````

### TOOL RESULT  2026-12-29T02:51:04

````
By duality the loop is a ratio of partition functions of integer heights $h$. A trace inequality spreads the seam over a whole plane, where it becomes a boundary step from height 0 to height 1. Write $h-\frac12=s\,a$ with a sign $s$ and $a>0$. Given $a$, the signs are an Ising ferromagnet, and log-concavity of $n\mapsto I_n(b)$ shows that every coupling is at least $\kappa(b)$, with equality when both heights are 0 or 1. The centre $\frac12$ matters. At an integer centre a coupling is zero as soon as one height sits at the centre, and no positive uniform bound is possible. Correlation inequali

## Claims

1. Comparison theorem at $\kappa(b)$. Proved in `proof.md`, Section 3. The program tests its two inequalities exactly on small systems.
2. Explicit area law with proved constants for $0<b\le1.5290$. Proved in Section 4. The program certifies the numbers.
3. The range $b<1.7003$ and the rates for $K_c$ in $[0.221654,0.221655]$. This interval is a Monte Carlo value, not a theorem.
4. $I_1(b)/I_0(b)<\tanh(b/2)$ for all $b>0$. So the bound is stronger than the one through the subgroup $\mathbb{Z}_4$. Proved in Section 6.
5. The rate $2\kappa-\log\coth\kappa$ from the 2D Ising model for $0<b\le0.9116$, better than claim 2 for $b$ below about $0.78$. Proved in Section 5 from duality and the exact 2D correlation length, quoted from arXiv:1010.0526.
6. For closed groups $G\subseteq U(n)$ that contain the scalars, the same bounds with prefactor $n$ at $b=n\beta$. Proved in Section 7 from a quoted comparison of Fröhlich.

## Reproduce

`python3 -I verify.py` in this folder. Python 3.12, numpy, mpmath, about 30 seconds on one core. The output is in `check_output.txt`. A PASS line covers what its text says. The theorems rest on `proof.md`. `src/link_mc.py` is an independent Monte Carlo illustration on link angles (output in `runs/`), not evidence for the proof.

## What is known and what is new

- Area law at every $b$ with explicit but extremely small constants: claimed by Tomar, arXiv:2611.38488, Theorem 1.2 (not verified here). Its bound (1.3) reads $\sigma(b)\ge5.4\cdot10^{-24}(Kb)^{-1/2}e^{-2.49436Kb}$ for $K>377.38$ and $b\ge\beta_0(K)$, and for smaller $b$ it uses the value at $\beta_0(K)$. Issue #7432 claims the condition $K>14.60$ in place of $K>377.38$ (not verified here).
- Strong coupling: issue #7343 (area law for $b\le0.0424$, and the bound on the other side for every $b$) and issue #8703 ($b\le0.480$, with a perimeter constant). Slicing to the 2D XY model (arXiv:2602.00436 has the slicing) together with the Aizenman-Simon rotor comparison should reach about $b<0.88$. That is a short composition, and we have not found it written down.
- **Closest earlier result**: a composition of known parts. Ginibre's inequality bounds the U(1) loop by the $\mathbb{Z}_4$ loop. The $\mathbb{Z}_4$ model is two $\mathbb{Z}_2$ gauge models (Grosse, Lang, Nicolai 1981, and arXiv:2402.06374). The 3D $\mathbb{Z}_2$ model has an area law below its critical point with the Ising surface tension (Lebowitz and Pfister 1981, as described in arXiv:2509.02850, Theorems 8.2 and 9.1). We did not find this composition written down for U(1). The derivative bound of our Section 4 is that of Lebowitz and Pfister. The gain over the composition:

| | range, proved constants | range, Monte Carlo $K_c$ | rate at $b=1$, proved |
|---|---|---|---|
| through $\mathbb{Z}_4$ (rounded up) | $b<1.3965$ | $b<1.5229$ | 0.0920 |
| here (rounded down) | $b\le1.5290$ | $b<1.7003$ | 0.1124 |

- **Closest earlier use of the method**: E. Rivera Ferraiuoli and R. Nissim, On height functions and 3D U(1) lattice gauge theory (MIT SPUR 2024). They study the integer heights dual to 3D U(1) and look for a new proof of the area law. Their Lemma 3.5 says that, given $|h-a|$ for an integer $a$, the signs of $h-a$ are an Ising model with couplings of the same form as ours. Their Section 4.1 says that domination by one fixed model seems unlikely, since several couplings are expected to be
[... 10326 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:51:06

````
command:
cd /WORK/PC-8100028; P=/TOOLS/read_paper.py; python3 -I $P 2611.38488 --grep "Proposition 9.1" | cut -c1-300 | head -20; ls -la /PAPERS/ 2>/dev/null | grep -E "2611.38488|2605.02156" ; which pdftotext gs
````

### TOOL RESULT  2026-12-29T02:51:06

````
Exit code 1
  284: Theorem 1.2 , Corollaries 1.3 and 1.4 , Fröhlich’s comparison (Proposition 9.1 ) and all
 4341: ###### Proposition 9.1 (Fröhlich’s comparison) .
 4383: Let $G$ be as in Proposition 9.1 , with the Wilson action
 4401: Proposition 9.1 applies to the joint law with the extra factor
-rw-rw-r--    1 user user     6229 Dec 29 02:50 2605.02156.pdf
-rw-rw-r--    1 user user   701143 Dec 28 23:18 2611.38488.txt
/usr/bin/gs
````

### TOOL CALL Bash  2026-12-29T02:51:09

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2611.38488 --lines 4335-4383 | cut -c1-900; python3 -I $P 2611.38488 --lines 326-343 | cut -c1-600; head -c 200 /PAPERS/2605.02156.pdf; sed -n '34,40p' ../out/proof.md | cut -c1-900; sed -n '50,64p' verify.py; sed -n '290,314p' verify.py
````

### TOOL RESULT  2026-12-29T02:51:10

````
4335: The central phases are described by a U(1) Wilson model with configuration-dependent couplings
 4336: at most $n\beta$ (Section 1.2 ), also in the presence of a Higgs term invariant
 4337: under the centre. Since the plaquettes of a finite $2$-complex are attached along
 4338: closed edge paths, $U_{p}$ (the ordered product of the links around $p$) and
 4339: $\theta_{p}$ are defined. We write $\operatorname{Tr}$ for the trace of $n\times n$ matrices.
 4340: 
 4341: ###### Proposition 9.1 (Fröhlich’s comparison) .
 4342: 
 4343: Let $G\subseteq U(n)$ be a closed subgroup with $\{zI:\lvert z\rvert=1\}\subseteq G$,
 4344: $X$ a finite $2$-complex, and
 4345: $\mu_{G,\beta}(dU)\propto\prod_{p}\exp(\beta\operatorname{Re}\operatorname{Tr}U_{p})\prod_{e}dU_{e}$, $dU_{e}$ Haar
 4346: measure on $G$ (free boundary conditions). For every closed edge path
 4347: $\ell$ in $X$,
 4348: 
 4349: $\Bigl|\Bigl\langle\operatorname{Tr}\prod_{e\in\ell}U_{e}\Bigr\rangle_{G,\beta}\Bigr|\leq 2n\,\langle\cos\theta_{\ell}\rangle^{W}_{X,2n\beta},$
 4350: 
 4351: (9.1)
 4352: 
 4353: where the right side is the U(1) Wilson model on the same complex.
 4354: 
 4355: ###### Proof.
 4356: 
 4357: Let $\nu$ be the law on $U(1)^{E(X)}\times G^{E(X)}$ with density proportional to
 4358: $\prod_{p}\exp(\beta\operatorname{Re}\operatorname{Tr}(\xi_{p}U_{p}))$, where $\xi_{e}=e^{i\phi_{e}}$ and
 4359: $\xi_{p}=e^{i\phi_{p}}$ is the product of the $\xi_{e}^{\pm 1}$ around $p$. Since
 4360: $\xi_{e}I\in G$ is central, its image under $(\xi,U)\mapsto\xi U$ is
 4361: $\mu_{G,\beta}$, and $\operatorname{Tr}\prod_{e\in\ell}(\xi_{e}U_{e})=e^{i\phi_{\ell}}\operatorname{Tr}\prod_{e\in\ell}U_{e}$.
 4362: Given $U$, $\xi$ has the law $\langle\cdot\rangle_{U}$ with density proportional to
 4363: $\prod_{p}\exp(\beta\lvert\operatorname{Tr}U_{p}\rvert\cos(\phi_{p}-\psi_{p}))$, where $\psi_{p}:=-\arg\operatorname{Tr}U_{p}$. Hence
 4364: $\lvert\langle\operatorname{Tr}\prod_{e\in\ell}U_{e}\rangle_{G,\beta}\rvert\leq n\sup_{U}\sup_{\alpha}\langle\cos(\phi_{\ell}-\alpha)\rangle_{U}$.
 4365: We bound $\langle\cos(\phi_{\ell}-\alpha)\rangle_{U}$ by $\langle\cos\theta_{\ell}\rangle^{W}_{X,n\beta}$
 4366: using [ MMSP78 , Proposition 1 and the remark after its proof, p. 21] , with
 4367: couplings $n\beta\geq\beta\lvert\operatorname{Tr}U_{p}\rvert$ on the plaquette vectors, where terms with the
 4368: same vector up to sign are combined. The remark
 4369: states this bound (p. 21) for every $\alpha$, as a particular case of Proposition 1, which gives it only for $\alpha$
 4370: equal to the phase of the interaction; for each
 4371: $\alpha$ it follows from the proof of Proposition 1, since for the edge vector
 4372: $M$ of $\ell$ and two copies $\phi,\phi^{\prime}$ of the angles
 4373: $\cos(M\cdot\phi)-\cos(M\cdot\phi^{\prime}-\alpha)=2\sin(M\cdot\Phi-\frac{\alpha}{2})\sin(M\cdot\Phi^{\prime}-\frac{\alpha}{2})$,
 4374: where $\Phi=\frac{1}{2}(\phi^{\prime}+\phi)$ and $\Phi^{\prime}=\frac{1}{2}(\phi^{\prime}-\phi)$. Consequently, the
 4375: left side of ( 9.1 ) is at most $n\langle\cos\theta_{\ell}\rangle^{W}_{X,n\beta}$,
 4376: which is at most the right side, since U(1) Wilson loops are nonnegative and
 4377: nondecreasing in the coupling by Ginibre’s inequality, on all finite complexes,
 4378: as in Theorem 2.1 (a), (b). The constants
 4379: $2n$ and $2n\beta$ in ( 9.1 ) are those of [ Frö79 , (23), (24)] .
 4380: 
 4381: ###### Corollary 9.2 (Corollary 1.3 ) .
 4382: 
 4383: Let $G$ be as in Proposition 9.1 , with the Wilson action
  326: $g_{X,\tau}(C;D):=\lim_{s\to\infty}\langle\cos\theta_{C}\rangle^{V}_{X,t^{\tau,D,s}}$
  327: exists by Lemma 2.3 , and the plaquettes of $D$ are frozen .
  328: 
  329: ##### Ginibre’s inequality.
  330: 
  331: Let $\mu\propto\exp(\sum_{A}J_{A}\cos(A\cdot\phi))\,d\phi$
  332: on a torus $\mathbb{T}^{m}$, where $A$ runs over a finite family of integer
  333: vectors and $J_{A}\geq 0$. Then for all integer vectors $B,B^{\prime}$
  334: 
  33
[... 4572 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:51:33

````
command:
cd /WORK/PC-8100028/out; ls -la --time-style=full-iso *.* runs src | cut -c30-90; grep -n -o -E ".{60}(Q4|Q5|2605\.02156|Messager|Fröhlich|Froehlich|0610025).{80}" *.md summary.json verify.py; grep -n "Lemma 9\|1e-5\|40 digits\|quadrature" *.md verify.py summary.json| cut -c1-200; grep -n "K_1" proof.md | cut -c1-260; sed -n '15,16p' log.md | cut -c1-300; sed -n '1,23p' verify.py; sed -n '196,206p' proof.md; date -u
````

### TOOL RESULT  2026-12-29T02:51:34

````
947 2026-12-29 02:35:19.873667964 +0000 README.md
007 2026-12-29 02:35:14.645608559 +0000 check_output.txt
787 2026-12-29 02:35:14.653608650 +0000 log.md
027 2026-12-29 02:34:34.409150516 +0000 proof.md
505 2026-12-29 02:34:34.421150652 +0000 summary.json
160 2026-12-29 02:34:34.421150652 +0000 sources.md
243 2026-12-29 02:34:34.421150652 +0000 verify.py



96 2026-12-29 01:28:27.209949076 +0000 .
96 2026-12-29 02:35:19.873667964 +0000 ..
50 2026-12-29 01:29:11.334390598 +0000 link_mc_0.5.log
50 2026-12-29 01:29:11.138388633 +0000 link_mc_1.0.log
50 2026-12-29 01:29:08.858365785 +0000 link_mc_1.4.log



96 2026-12-29 01:28:27.205949036 +0000 .
96 2026-12-29 02:35:19.873667964 +0000 ..
08 2026-12-29 01:28:27.205949036 +0000 link_mc.py
sources.md:6:and phase transitions in lattice spin models, arXiv:math-ph/0610025, https://arxiv.org/abs/math-ph/0610025. Sections 3.1 to 3.3. Background on the 
proof.md:44:(Q5) *Watson's integral*: $\pi^{-3}\int_{[0,\pi]^3}(3-\cos u-\cos v-\cos w)^{-1}=(18+12\sqrt2-10\sqrt3-7\sqrt6)\,\theta_3(0,e^{-\pi\sqrt6})^4=0.505462\ldots$ This is Watson's result of 193
verify.py:299:    ok = test_enclosures(); info("enclosures against 50-digit values, two closed forms of K1 agree to 40 digits:", ok)
22:The same holds with $K_c$ replaced by $K_1=0.252731\ldots$ (half the lattice Green integral) for all $b$ with $\kappa(b)>K_1$, in particular for $0<b\le1.5290$. In this form no numerical input is used. The value of $K_1$ rests on a quoted classical identity
24:**Theorem 3 (rate from the 2D Ising model).** For $\kappa(b)>\frac12\log(1+\sqrt2)$, in particular for $0<b\le0.9116$, $W_{\Lambda,b}(S)\le e^{-s_2(b)|S|}$ with $s_2(b)=2\kappa(b)-\log\coth\kappa(b)>0$. This is better than Theorem 2 only for small $b$ (belo
44:(Q5) *Watson's integral*: $\pi^{-3}\int_{[0,\pi]^3}(3-\cos u-\cos v-\cos w)^{-1}=(18+12\sqrt2-10\sqrt3-7\sqrt6)\,\theta_3(0,e^{-\pi\sqrt6})^4=0.505462\ldots$ This is Watson's result of 1939, quoted from the MathWorld page on Watson's triple integrals. The r
147:**Replacing $K_c$ by $K_1$.** For fixed $\kappa$ the function $c\mapsto2(\kappa-c)^2/\kappa$ is decreasing on $0<c<\kappa$. So any upper bound for $K_c$ below $\kappa(b)$ may be used.
149:**Lemma 6.** $K_c\le K_1:=\frac12\,(2\pi)^{-3}\int_{[-\pi,\pi]^3}\frac{dk}{3-\cos k_1-\cos k_2-\cos k_3}$.
158:$$\Bigl\langle\Bigl(L^{-3}\sum_xs_x\Bigr)^2\Bigr\rangle=L^{-3}\hat c(0)\ge1-\frac1{K}L^{-3}\sum_{k\ne0}\frac1{E(k)}\longrightarrow1-\frac{K_1}K\qquad(L\to\infty).$$
159:The sums converge to the integral, for the following reason. Since $1-\cos u\ge2u^2/\pi^2$ on $[-\pi,\pi]$, $1/E(k)\le\frac{\pi^2}{4|k|^2}$. Fix $0<\delta<1$. On $|k|\ge\delta$ the function $1/E$ is bounded and continuous, so there the Riemann sums converg
161:By (Q5) and interval arithmetic $0.25273100<K_1<0.25273101$, and $\kappa(1.5290)>K_1>\kappa(1.5291)$ (`verify.py`, claim 2). So the certified form covers $0<b\le1.5290$. With the Monte Carlo value $K_c=0.221654626(5)$ of arXiv:1806.03558, $1.7003<b_*<1.700
- 2026-12-29 (after 01:42). Changes: the bound on the other side is marked as known with its reference and taken out of the claims. The description of what is new is narrowed. Comparison table with the route through Z4 added, its numbers certified in claim 4. Theorem 1 now says that all three slab s
- 2026-12-29 (same step). Corrected one number: the 2D rate is the better one below b = 0.78, not 0.76. Now tested in claim 5.
#!/usr/bin/env python3
"""Checker for the comparison of the 3D U(1) Wilson string tension with the 3D Ising interface tension.
Run: python3 -I verify.py   (standard library, numpy, mpmath)

Exact arithmetic: finite tests of the two inequalities behind Theorem 1 use rational numbers only.
Enclosures: Bessel functions by rational partial sums with a rational tail bound, logarithms,
square roots and exponentials by mpmath interval arithmetic (outward rounding).
Tests in floating point are called tests. They illustrate the written proof and are not part of it
[... 800 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:52:15

````
command:
cd /WORK/PC-8100028; cat > probe/fix5.py <<'E'
import json,re
def ed(f,reps):
    s=open(f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
ed('out/proof.md',[
(r"so Theorems 1 to 3 at $b=n\beta$ bound rectangular loops of $G$.",
 r"so Theorems 1 to 3 at $b=n\beta$ bound rectangular loops of $G$. (The comparison is Fröhlich's. It is proved in full in Section 7.)"),
(r"(Q4) *Fröhlich's comparison*, as proved in Proposition 9.1 of arXiv:2611.38488. Its statement has the constants $2n$ and $2n\beta$, and its proof gives $n$ and $n\beta$. Used only for Corollary 5."+"\n\n",""),
("(Q5) *Watson's integral*","(Q4) *Watson's integral*"),
("`verify.py` checks that both forms agree to 40 digits, and compares with a quadrature. Used only for the number $K_1$.",
 r"`verify.py` checks that both forms agree to 40 digits. It also compares $K_1$ to 30 digits with a direct quadrature that does not use the closed form. For this, the integral over $v$ and $w$ is done first: for $a>2$, $\pi^{-2}\int_{[0,\pi]^2}(a-\cos v-\cos w)^{-1}dv\,dw=\frac2{\pi a}\mathbf K(2/a)=1/\operatorname{agm}(a,\sqrt{a^2-4})$, by the classical formula $\mathbf K(k)=\pi/(2\operatorname{agm}(1,\sqrt{1-k^2}))$. With $a=3-\cos u$ one integral over $u$ remains. The quadrature is a test, not an enclosure. The end point $1.5290$ in Theorem 2 leaves a margin $\kappa(1.5290)-K_1>5.0\cdot10^{-6}$, so it rests on the closed form. Used only for the number $K_1$."),
("By (Q5) and interval","By (Q4) and interval"),
(r"(Q4) gives $|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|\le n\,W_{\Lambda,n\beta}(C)$. Insert Theorems 1 to 3. For $n=2$ the certified range $n\beta\le1.5290$ is $\beta\le0.7645$ (claim 6). ∎",
 r"""The comparison is due to Fröhlich (1979). Proposition 9.1 of arXiv:2611.38488 states it with the constants $2n$ and $2n\beta$, and its proof, which quotes an inequality of Messager, Miracle-Sole and Pfister (1978), gives $n$ and $n\beta$. To depend on no quoted statement we prove the version used here, with the same duplicate angles as in that proof.

**Lemma 9 (phases and smaller couplings lower a loop).** Let $A$ run over a finite family of integer vectors in $\mathbb{Z}^m$, let $0\le J'_A\le J_A$, let $\psi_A$ and $\alpha$ be real, and let $B\in\mathbb{Z}^m$. Let $\langle\cdot\rangle_J$ and $\langle\cdot\rangle_{J',\psi}$ be the probability measures on the torus $(\mathbb{R}/2\pi\mathbb{Z})^m$ with densities proportional to $\exp(\sum_AJ_A\cos(A\cdot\phi))$ and $\exp(\sum_AJ'_A\cos(A\cdot\phi'-\psi_A))$. Then $\langle\cos(B\cdot\phi'-\alpha)\rangle_{J',\psi}\le\langle\cos(B\cdot\phi)\rangle_J$.

*Proof.* The difference of the right and the left side is a positive multiple of
$$\int\!\!\int\bigl[\cos(B\cdot\phi)-\cos(B\cdot\phi'-\alpha)\bigr]\exp\Bigl(\sum_AJ_A\cos(A\cdot\phi)+J'_A\cos(A\cdot\phi'-\psi_A)\Bigr)d\phi\,d\phi'.$$
The map $(\Phi,\Phi')\mapsto(\phi,\phi')=(\Phi-\Phi',\Phi+\Phi')$ is a continuous homomorphism of the torus of dimension $2m$ into itself. It is onto, because $\Phi=\frac12(\phi+\phi')$, $\Phi'=\frac12(\phi'-\phi)$ solves the equations for any real representatives. So it maps Haar measure to Haar measure, and we may integrate over $(\Phi,\Phi')$ instead. In these variables
$$\cos(B\cdot\phi)-\cos(B\cdot\phi'-\alpha)=2\sin(B\cdot\Phi-\tfrac\alpha2)\sin(B\cdot\Phi'-\tfrac\alpha2),$$
$$\cos(A\cdot\phi)+\cos(A\cdot\phi'-\psi_A)=2\cos(A\cdot\Phi-\tfrac{\psi_A}2)\cos(A\cdot\Phi'-\tfrac{\psi_A}2),$$
$$\cos(A\cdot\phi)=\cos(A\cdot\Phi)\cos(A\cdot\Phi')+\sin(A\cdot\Phi)\sin(A\cdot\Phi').$$
Write the exponent as $\sum_AJ'_A[\cos(A\cdot\phi)+\cos(A\cdot\phi'-\psi_A)]+(J_A-J'_A)\cos(A\cdot\phi)$. Every term is a sum of products $f(\Phi)f(\Phi')$ with real continuous $f$ on the torus and non-negative coefficients. This class is closed under sums and products, so the uniformly convergent power series of the exponential, multiplied by the first factor, is a sum of such products too. Each of them has the integral $(\int f)^2\ge0$. ∎

*Proof of Corollary 5.* Let $\xi_e=e^{i\phi_e}$ be independent uniform phases on the links of $\Lambda$, and let $U$ have independent Haar links on $G$. Since $\xi_eI\in G$, the links $\xi_eU_e$ are again independent Haar links. So $\langle\operatorname{Tr}U_C\rangle_{G,\beta}$ is the mean of $e^{i\phi_C}\operatorname{Tr}U_C$ under the joint law of $(\phi,U)$ with density proportional to $\prod_p\exp(\beta\operatorname{Re}(e^{i\phi_p}\operatorname{Tr}U_p))$, where $\phi_p$ and $\phi_C$ are the oriented sums of $\phi$ around $p$ and $C$. Choose $\gamma$ with $|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|=\langle\operatorname{Re}(e^{i\gamma}\operatorname{Tr}U_C)\rangle_{G,\beta}$. Given $U$, the angles $\phi$ have the law of Lemma 9 with $J'_p=\beta|\operatorname{Tr}U_p|\le n\beta$ and $\psi_p=-\arg\operatorname{Tr}U_p$. The integrand is $|\operatorname{Tr}U_C|\cos(\phi_C-\alpha)$ with $\alpha=-\gamma-\arg\operatorname{Tr}U_C$. By Lemma 9 with $J_p=n\beta$, the conditional mean of the cosine is at most $W_{\Lambda,n\beta}(C)$, which is non-negative by (Q1). Since $|\operatorname{Tr}U_C|\le n$, the claim follows. Now insert Theorems 1 to 3. For $n=2$ the certified range $n\beta\le1.5290$ is $\beta\le0.7645$ (claim 6). ∎"""),
])
ed('out/README.md',[
("Proved in Section 7 from a quoted comparison of Fröhlich.",
 "Proved in Section 7. The comparison with U(1) is Fröhlich's (1979) and is not new. We give a full proof with these constants, since Proposition 9.1 of arXiv:2611.38488 states it with $2n$ and $2n\\beta$."),
("about 30 seconds on one core","about 30 to 80 seconds on one core, depending on the load of the machine"),
("Proved in Section 4. The program certifies the numbers.",
 "Proved in Section 4. The program certifies the numbers. The end point 1.5290 has a margin of only $5.0\\cdot10^{-6}$ in $\\kappa$, so it rests on Watson's closed form of the lattice Green integral, a quoted classical identity. The program confirms it to 30 digits by a separate quadrature."),
("The verification of the all-coupling theorem of arXiv:2611.38488 is not addressed.",
 "The verification of the all-coupling theorem of arXiv:2611.38488 is not addressed. Matter fields and loops of higher charge are not treated."),
])
ed('out/sources.md',[("Used for the model, Ginibre's inequality and the U(n) comparison.",
 "Used for the model and Ginibre's inequality. The U(n) comparison (Fröhlich 1979, with an inequality of Messager, Miracle-Sole and Pfister 1978, both known to us only through this paper) is proved again in our Section 7, with the duplicate angles of that proof.")])
v=open('out/verify.py').read()
a=v.index("def down(x, d):"); b=v.index("# K1 = (1/2) Watson"); v=v[:a]+"\n"+v[b:]
a=v.index("    quad = mp.quad(lambda t"); b=v.index("    gam = mp.sqrt(6)")
v=v[:a]+'''    # direct quadrature without the closed form. The integral over two of the three momenta is
    # 1/agm(a, sqrt(a^2-4)) with a = 3 - cos u = 2 + d
    def inner(u):
        d = 2 * mp.sin(u / 2) ** 2
        return 1 / mp.agm(2 + d, mp.sqrt(d * (4 + d)))
    quad = mp.quad(inner, [0, mp.mpf(1) / 4, 1, 2, mp.pi]) / mp.pi / 2
    ok &= abs(quad - mp.mpf(K1.a)) < mp.mpf(10) ** -30
'''+v[b:]
open('out/verify.py','w').write(v)
ed('out/verify.py',[
("two closed forms of K1 agree to 40 digits:\", ok)",
 "two closed forms of K1 agree to 40 digits, direct quadrature to 30 digits:\", ok)\n    gap = kappa(Fr('1.5290')) - K1; gok = 5.0e-6 < gap.a and gap.b < 5.1e-6\n    info(\"margin kappa(1.5290) - K1 in (5.0e-6, 5.1e-6):\", bool(gok))"),
("claim(2, ok and k1ok","claim(2, ok and gok and k1ok"),
("for b <= 1.5290, K1 < 0.25273101\")","for b <= 1.5290, K1 < 0.25273101 (K1 by Watson's closed form, a quoted identity)\")"),
("def claim6():\n",'''def phase_test():
    """Lemma 9 on tori with 2 angles by a grid sum (spectrally accurate), and a control with J' > J."""
    N = 48; x = 2 * np.pi * np.arange(N) / N; X, Y = np.meshgrid(x, x, indexing='ij'); rs = np.random.RandomState(9)
    def mean(J, V, psi, B, al):
        w = np.exp(sum(j * np.cos(a * X + c * Y - p) for j, (a, c), p in zip(J, V, psi)))
        return float((w * np.cos(B[0] * X + B[1] * Y - al)).sum() / w.sum())
    bad = ctl = 0
    for _ in range(3000):
        m = rs.randint(1, 5); V = rs.randint(-2, 3, (m, 2)); B = rs.randint(-2, 3, 2); J = rs.rand(m) * 2
        W = mean(J, V, 0 * J, B, 0); psi = rs.rand(m) * 7; t = rs.rand(m) ** rs.choice([0.1, 1])
        best = max(mean(J * t, V, psi, B, al) for al in np.arange(8) * np.pi / 4)
        bad += best > W + 1e-9
        ctl += mean(J * 1.5, V, 0 * J, B, 0) > W + 1e-9
    return bad, ctl
def u2_test():
    """One plaquette with G = U(2): <Tr U> by the Weyl formula against 2 I_1(2 beta)/I_0(2 beta)."""
    N = 64; x = 2 * np.pi * np.arange(N) / N; X, Y = np.meshgrid(x, x, indexing='ij'); bad = 0; worst = 9
    for be in (0.1, 0.3, 0.5, 0.7645, 1.5, 3.0):
        w = np.exp(be * (np.cos(X) + np.cos(Y))) * (1 - np.cos(X - Y))
        t = float((w * (np.cos(X) + np.cos(Y))).sum() / w.sum()); r = 2 * float(mp.besseli(1, 2 * be) / mp.besseli(0, 2 * be))
        bad += t > r + 1e-9; worst = min(worst, r / t)
    return bad, worst
def claim6():
    pb, pc = phase_test(); ub, uw = u2_test()
    info("floating point test of Lemma 9 on 3000 random cases with two angles: %d violations. Control with larger couplings on the other side: %d violations" % (pb, pc))
    info("floating point test, one U(2) plaquette against 2 W at 2 beta: %d violations, smallest ratio %.4f" % (ub, uw))
'''),
("claim(6, ok and t.a > mp.mpf('0.1124'), \"numbers of the U(n) corollary (the reduction to U(1) is quoted)\")",
 "claim(6, ok and t.a > mp.mpf('0.1124') and pb == 0 and pc > 0 and ub == 0,\n          \"numbers of the U(n) corollary at b = n beta and tests of Lemma 9 (the reduction to U(1) rests on the written proof)\")"),
])
d=json.load(open('out/summary.json'))
r=d['result']; o="The same bounds hold with prefactor n for closed subgroups of U(n) that contain the scalars, at b = n beta."
assert r.count(o)==1
d['result']=r.replace(o,o[:-1]+" (Froehlich's comparison, proved here with these constants).")
i=[k for k,s in enumerate(d['notes']) if s.startswith('The number K_1 uses')]; assert len(i)==1
d['notes'][i[0]]="The number K_1 uses Watson's closed form of the lattice Green integral, a quoted classical identity, confirmed to 30 digits by a separate quadrature. The end point b = 1.5290 has a margin of 5.0e-6 in kappa and rests on it"
d['notes'].append("The comparison of U(n) with U(1) is Froehlich's (1979) and not new. Proposition 9.1 of arXiv:2611.38488 states it with 2n and 2n beta. Section 7 of proof.md proves it with n and n beta")
k=[j for j,s in enumerate(d['sources']) if '2611.38488' in s and 'Tomar' in s]; assert len(k)==1; print(d['sources'][k[0]])
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
ed('out/log.md',[("- 2026-12-29 (after 01:42). Changes","- 2026-12-29 01:44 (file times 01:44 to 01:45). Changes"),
("- 2026-12-29 (same step). Corrected","- 2026-12-29 01:45 (file). Corrected")])
E
head -3 out/summary.json | cut -c1-60; cp -r out probe/out_before5; python3 -I probe/fix5.py && cd out && (time python3 -I verify.py) > ../probe/v5.log 2>&1; echo exit $?; grep -n -E "CLAIM|PASS|Error|margin|Lemma 9|U\(2\)|enclosures|real|user" ../probe/v5.log
````

### TOOL RESULT  2026-12-29T02:53:02

````
{
 [setup field],
 "claim": "partial result",
T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488, model, Ginibre inequality (2.1), Theorem 2.1, Proposition 9.1
exit 1
5:CLAIM 1: PASS  finite tests of W <= (Z+-/Z++)^(|S|/L1L2) at kappa(b) (the inequality itself rests on the written proof)
6:    enclosures against 50-digit values, two closed forms of K1 agree to 40 digits, direct quadrature to 30 digits: False
7:    margin kappa(1.5290) - K1 in (5.0e-6, 5.1e-6): True
21:CLAIM 2: FAIL  certified constants of the area law with rate 2(kappa-K1)^2/kappa for b <= 1.5290, K1 < 0.25273101 (K1 by Watson's closed form, a quoted identity)
24:CLAIM 3: PASS  range b < 1.7003 and rates with the critical coupling, for K_c in [0.221654, 0.221655] (Monte Carlo value, not proved)
27:CLAIM 4: PASS  kappa(b) exceeds the coupling artanh(e^-b) of the Z4 comparison (400 points here, all b > 0 in the proof)
35:CLAIM 5: PASS  rate 2 kappa - log coth kappa of Theorem 3, positive up to b in (0.9116, 0.9117) (the other side 2 kappa is known, issue #7343)
36:    floating point test of Lemma 9 on 3000 random cases with two angles: 0 violations. Control with larger couplings on the other side: 1484 violations
37:    floating point test, one U(2) plaquette against 2 W at 2 beta: 0 violations, smallest ratio 1.4348
38:    U(2): kappa(2 beta) > K1 at beta = 0.7645, and at beta = 0.5 the rate is at least 0.1124: True
39:CLAIM 6: PASS  numbers of the U(n) corollary at b = n beta and tests of Lemma 9 (the reduction to U(1) rests on the written proof)
40:SOME CLAIM FAILED
42:real	0m47.046s
43:user	0m43.775s
````

## ASSISTANT  2026-12-29T02:53:06

Everything new passes (Lemma 9, the U(2) test, the margin line), except that the new K₁ quadrature check in claim 2 returns False. I'm finding out which part of it fails before I change anything.

### TOOL CALL Bash  2026-12-29T02:53:10

````
command:
cd /WORK/PC-8100028; sed -n '48,85p' out/verify.py; cat > probe/dbg.py <<'E'
import sys
s=open(sys.argv[1]).read(); s=s[:s.index("# ---------------------------------------------------------------- exact finite tests")]
exec(s)
for dps in (40,50,60):
    mp.mp.dps=dps
    f=lambda u:(lambda d:1/mp.agm(2+d,mp.sqrt(d*(4+d))))(2*mp.sin(u/2)**2)
    q,e=mp.quad(f,[0,mp.mpf(1)/4,1,2,mp.pi],error=True); q=q/mp.pi/2
    print(dps,mp.nstr(q-mp.mpf(K1.a),5),mp.nstr(e,3))
mp.mp.dps=50
print('K1 width',mp.nstr(mp.mpf(K1.b)-mp.mpf(K1.a),5))
g=mp.sqrt(6)/(192*mp.pi**3)*mp.gamma(mp.mpf(1)/24)*mp.gamma(mp.mpf(5)/24)*mp.gamma(mp.mpf(7)/24)*mp.gamma(mp.mpf(11)/24)
print(bool(K1.a<=g<=K1.b))
E
timeout 60 python3 -I probe/dbg.py out/verify.py
````

### TOOL RESULT  2026-12-29T02:53:10

````
# K1 = (1/2) Watson integral, theta function form
q = iv.exp(-iv.pi * iv.sqrt(6))
th_lo = 1 + 2 * q + 2 * q ** 4
theta = iv.mpf([th_lo.a, (th_lo + 3 * q ** 9).b])       # tail 2(q^9+q^16+...) < 3 q^9
K1 = (18 + 12 * iv.sqrt(2) - 10 * iv.sqrt(3) - 7 * iv.sqrt(6)) * theta ** 4 / 2
KC = iv.mpf(['0.221654', '0.221655'])                   # contains the Monte Carlo value 0.221654626(5)

def test_enclosures():
    rnd = random.Random(5); ok = True
    for _ in range(300):
        b = Fr(rnd.randint(1, 10 ** 6), 10 ** 5); n = rnd.randint(0, 6)
        lo, hi = bessel(n, b); v = mp.besseli(n, mp.mpf(b.numerator) / b.denominator)
        ok &= mp.mpf(lo.numerator) / lo.denominator <= v * (1 + mp.mpf(10) ** -45)
        ok &= mp.mpf(hi.numerator) / hi.denominator >= v * (1 - mp.mpf(10) ** -45)
        k = kappa(b); w = mp.log(mp.besseli(0, mp.mpf(b.numerator) / b.denominator) / mp.besseli(1, mp.mpf(b.numerator) / b.denominator)) / 2
        ok &= k.a <= w <= k.b
    # direct quadrature without the closed form. The integral over two of the three momenta is
    # 1/agm(a, sqrt(a^2-4)) with a = 3 - cos u = 2 + d
    def inner(u):
        d = 2 * mp.sin(u / 2) ** 2
        return 1 / mp.agm(2 + d, mp.sqrt(d * (4 + d)))
    quad = mp.quad(inner, [0, mp.mpf(1) / 4, 1, 2, mp.pi]) / mp.pi / 2
    ok &= abs(quad - mp.mpf(K1.a)) < mp.mpf(10) ** -30
    gam = mp.sqrt(6) / (192 * mp.pi ** 3) * mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(5) / 24) * mp.gamma(mp.mpf(7) / 24) * mp.gamma(mp.mpf(11) / 24)
    ok &= K1.a <= gam <= K1.b
    # second published form (arXiv:1004.1435, Section 1.1), for three times the integral
    gam2 = (mp.sqrt(3) - 1) / (32 * mp.pi ** 3) * (mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(11) / 24)) ** 2 / 6
    ok &= abs(gam2 - gam) < mp.mpf(10) ** -40
    return bool(ok)

# ---------------------------------------------------------------- exact finite tests
def det(M):
    M = [r[:] for r in M]; d = Fr(1); n = len(M)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
40 1.687e-30 1.0e-46
50 1.687e-30 1.0e-54
60 1.687e-30 1.0e-82
K1 width 2.5305e-30
True
````

### TOOL CALL Bash  2026-12-29T02:53:22

````
command:
cd /WORK/PC-8100028; cat > probe/fix6.py <<'E'
def ed(f,reps):
    s=open(f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
ed('out/verify.py',[
("    ok &= abs(quad - mp.mpf(K1.a)) < mp.mpf(10) ** -30\n","    ok &= K1.a <= quad <= K1.b                          # the enclosure K1 has width below 3e-30\n"),
("    ok &= K1.a <= gam <= K1.b\n","    ok &= K1.a <= gam <= K1.b and K1.b - K1.a < mp.mpf('3e-30') and abs(quad - gam) < mp.mpf(10) ** -40\n"),
("two closed forms of K1 agree to 40 digits, direct quadrature to 30 digits:","two closed forms of K1 and a direct quadrature agree to 40 digits:")])
ed('out/README.md',[("confirms it to 30 digits by","confirms it to 40 digits by")])
ed('out/proof.md',[("It also compares $K_1$ to 30 digits with a direct quadrature","It also compares $K_1$ to 40 digits with a direct quadrature")])
ed('out/summary.json',[("confirmed to 30 digits by","confirmed to 40 digits by")])
E
python3 -I probe/fix6.py
(cd out; python3 -I verify.py > check_output.txt 2>../probe/v6.err; echo "exit $?"; date -u; grep -E "CLAIM|enclosures|margin" check_output.txt | cut -c1-150; cat ../probe/v6.err) &
(echo "semicolons:"; grep -n ";" out/*.md out/summary.json out/check_output.txt | cut -c1-200; echo "names:"; grep -n -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|PC-8[123]|(Q5)|user|/lvm" -r out | cut -c1-200
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(len(d['title']),d['setup field'],d['claim'],len(d['result'].split('. ')))") &
(python3 -I /TOOLS/list_issues.py PC-141 > probe/iss.txt 2>&1; grep -i B18 probe/iss.txt | cut -c1-160; head -3 probe/iss.txt | cut -c1-200; date -u) &
wait; grep -n "U(n)\|quoted\|Fr..\?hlich" out/README.md out/sources.md | cut -c1-220
````

### TOOL RESULT  2026-12-29T02:54:15

````
semicolons:
names:
out/proof.md:22:The same holds with $K_c$ replaced by $K_1=0.252731\ldots$ (half the lattice Green integral) for all $b$ with $\kappa(b)>K_1$, in particular for $0<b\le1.5290$. In this form no numeric
106 [setup value] partial result 7
#12741 by sultan11th, 2026-12-29T02:37:10Z, labels type:solution,needs-review,no-checker
  [PC-141] Solution: YM-B16, SU(N) covariance decay for |beta_13|, |beta_23| <= 1/(400 sqrt N), any beta_12, every N >= 2
  Result: Consider SU(N) lattice Yang-Mills in a free box of $`\mathbb{Z}^3`$ with density $`\exp(N\sum_p \beta_p \mathrm{Re Tr} U_p)`$. The 12 couplings are arbitrary finite real numbers and the 13 a
Tue Dec 29 02:53:24 UTC 2026
exit 0
Tue Dec 29 02:54:15 UTC 2026
CLAIM 1: PASS  finite tests of W <= (Z+-/Z++)^(|S|/L1L2) at kappa(b) (the inequality itself rests on the written proof)
    enclosures against 50-digit values, two closed forms of K1 and a direct quadrature agree to 40 digits: True
    margin kappa(1.5290) - K1 in (5.0e-6, 5.1e-6): True
CLAIM 2: PASS  certified constants of the area law with rate 2(kappa-K1)^2/kappa for b <= 1.5290, K1 < 0.25273101 (K1 by Watson's closed form, a quote
CLAIM 3: PASS  range b < 1.7003 and rates with the critical coupling, for K_c in [0.221654, 0.221655] (Monte Carlo value, not proved)
CLAIM 4: PASS  kappa(b) exceeds the coupling artanh(e^-b) of the Z4 comparison (400 points here, all b > 0 in the proof)
CLAIM 5: PASS  rate 2 kappa - log coth kappa of Theorem 3, positive up to b in (0.9116, 0.9117) (the other side 2 kappa is known, issue #7343)
CLAIM 6: PASS  numbers of the U(n) corollary at b = n beta and tests of Lemma 9 (the reduction to U(1) rests on the written proof)
ALL CLAIMS PASS
[1]   Done                    ( cd out; python3 -I verify.py > check_output.txt 2> ../probe/v6.err; echo "exit $?"; date -u; grep -E "CLAIM|enclosures|margin" check_output.txt | cut -c1-150; cat ../probe/v6.err )
[2]-  Done                    ( echo "semicolons:"; grep -n ";" out/*.md out/summary.json out/check_output.txt | cut -c1-200; echo "names:"; grep -n -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|PC-8[123]|(Q5)|user|/lvm" -r out | cut -c1-200; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(len(d['title']),d['setup field'],d['claim'],len(d['result'].split('. ')))" )
[3]+  Done                    ( python3 -I /TOOLS/list_issues.py PC-141 > probe/iss.txt 2>&1; grep -i B18 probe/iss.txt | cut -c1-160; head -3 probe/iss.txt | cut -c1-200; date -u )
out/README.md:12:- **Form without numerical input.** $K_c$ may be replaced by $K_1<0.25273101$, half of the lattice Green integral. This covers $0<b\le1.5290$. The value of $K_1$ uses Watson's closed form, a quoted class
out/README.md:35:2. Explicit area law with proved constants for $0<b\le1.5290$. Proved in Section 4. The program certifies the numbers. The end point 1.5290 has a margin of only $5.0\cdot10^{-6}$ in $\kappa$, so it rests
out/README.md:38:5. The rate $2\kappa-\log\coth\kappa$ from the 2D Ising model for $0<b\le0.9116$, better than claim 2 for $b$ below about $0.78$. Proved in Section 5 from duality and the exact 2D correlation length, quo
out/README.md:39:6. For closed groups $G\subseteq U(n)$ that contain the scalars, the same bounds with prefactor $n$ at $b=n\beta$. Proved in Section 7. The comparison with U(1) is Fröhlich's (1979) and is not new. We g
out/sources.md:3:- T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488. Definition 1.1, inequality (2.1), Theorem 2.1, Section 1.2, Proposition 9.1 with proof. Used for the model and Ginibre's inequality. The
out/sources.md:17:- J. Froehlich, Phys. Lett. B 83 (1979) 195, abstract at https://inspirehep.net/literature/145898. Only the abstract was available.
````

### TOOL CALL Bash  2026-12-29T02:54:23

````
command:
cd /WORK/PC-8100028; cat > probe/fix7.py <<'E'
def ed(f,reps):
    s=open(f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
ed('out/proof.md',[("(Q5)","(Q4)")])
ed('out/sources.md',[("(Fröhlich 1979, with an inequality of Messager, Miracle-Sole and Pfister 1978, both known to us only through this paper)","(Fröhlich 1979, of which we saw the abstract, with an inequality of Messager, Miracle-Sole and Pfister 1978, known to us only through this paper)")])
E
python3 -I probe/fix7.py
wc -l probe/iss.txt; grep -c "^#" probe/iss.txt; grep -n -E "^#(4338|7343|7432|8703)\b|issue\(s\)" probe/iss.txt | cut -c1-200; tail -3 probe/iss.txt | cut -c1-200; grep "^#" probe/iss.txt | tail -2 | cut -c1-120
sed -n '1,200p' /TOOLS/list_issues.py | grep -n -E "per_page|argv|limit|search|\[:|user-agent|User-Agent" | cut -c1-200
````

### TOOL RESULT  2026-12-29T02:54:23

````
201 probe/iss.txt
50
201:50 issue(s) name PC-141
  Result: 1. **Theorem 1 (Sector-resolved $O(b^{-1/2})$ neutral time spectrum & finer coarse grids).** On every direct subsequential periodic limit $\mu$ of 4D defining $SU(3)$ Wilson theory ($\beta_W

50 issue(s) name PC-141
#8986 by xiaohuang-6, 2026-12-26T12:16:59Z, labels type:solution,no-checker,accepted
#8985 by xiaohuang-6, 2026-12-26T12:15:26Z, labels type:solution,no-checker,accepted
1:"""Public issues that name a problem, read without a login (GitHub search API, about 10 requests a minute).
11:UA = "Mozilla/5.0 (compatible; generic-research-client)"
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
20:        sys.exit("request failed: %s" % r.stdout[:200])
22:        print("%s, %s\n  %s\n" % (c["user"]["login"], c["created_at"], re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", "", c["body"], flags=re.S))[:2000]))
31:    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
39:        sys.exit("search failed: %s" % r.stdout[:200])
42:        if i["created_at"] < since or not re.search(r"\b%s\b" % pid, i["title"] + " " + (i["body"] or "")[:3000]):
45:        m = re.search(r"### Result\s*\n+(.*?)(?=\n### |\Z)", i["body"] or "", re.S)
47:              ",".join(l["name"] for l in i["labels"]) or "none", i["title"][:160], re.sub(r"\s+", " ", m.group(1))[:600] if m else "(no Result field)"))
52:    main(sys.argv[1:])
````

### TOOL CALL Bash  2026-12-29T02:54:25

````
command:
cd /WORK/PC-8100028; for q in YM-B18 PC-8100028; do python3 -I /TOOLS/list_issues.py $q 2>&1 | grep -E "^#|issue\(s\)|rror" | cut -c1-140 | head -8 & done; wait; grep -n -i "Lemma 9\|Corollary 5" out/proof.md | cut -c1-140; date -u
````

### TOOL RESULT  2026-12-29T02:54:26

````
0 issue(s) name PC-8100028
#11457 by TianyuCodings, 2026-12-28T07:42:44Z, labels type:solution,no-checker,accepted
1 issue(s) name PC-18
[1]-  Done                    python3 -I /TOOLS/list_issues.py $q 2>&1 | grep -E "^#|issue\(s\)|rror" | cut -c1-140 | head -8
[2]+  Done                    python3 -I /TOOLS/list_issues.py $q 2>&1 | grep -E "^#|issue\(s\)|rror" | cut -c1-140 | head -8
30:**Corollary 5 (groups containing the scalars).** Let $G\subseteq U(n)$ be a closed group that contains all scalars of modulus one, with w
189:## 7. Proof of Corollary 5
193:**Lemma 9 (phases and smaller couplings lower a loop).** Let $A$ run over a finite family of integer vectors in $\mathbb{Z}^m$, let $0\l
203:*Proof of Corollary 5.* Let $\xi_e=e^{i\phi_e}$ be independent uniform phases on the links of $\Lambda$, and let $U$ have independent Ha
Tue Dec 29 02:54:26 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:54:36

````
command:
cd /WORK/PC-8100028; grep -n "^REPO" /TOOLS/list_issues.py; cat > probe/b18.py <<'E'
import json,subprocess,re,sys
R=re.search(r'^REPO\s*=\s*"([^"]+)"',open(sys.argv[1]).read(),re.M).group(1)
for q in ('"YM-B18"','"compact U(1)" area law'):
    r=subprocess.run(["curl","-s","-G","-A","Mozilla/5.0 (compatible; generic-research-client)","--data-urlencode","q=repo:%s is:issue %s"%(R,q),"--data","per_page=100&sort=created&order=desc","https://api.github.com/search/issues"],capture_output=True,text=True)
    d=json.loads(r.stdout); print(q,d.get('total_count'),d.get('message'))
    for i in d.get('items',[])[:12]: print(' ',i['number'],i['created_at'],i['title'][:110])
E
python3 -I probe/b18.py /TOOLS/list_issues.py; date -u
cat >> notes.md <<'E'
## Third revision (review of 02:49, verdict [setup value]): all items handled
1 margin 5.0e-6: K1 now checked by 1D agm quadrature to 40 digits, PASS text names Watson's closed form, margin printed. (First try failed: tolerance 1e-30 against an enclosure of width 2.5e-30. Now containment.)
2 Corollary 5 kept with n, n beta, because it is now PROVED in full (Lemma 9, duplicate angles with phases). No cited inequality needed. Tests: 3000 random phase cases 0 violations, control violates, one U(2) plaquette ok.
3 down() removed. 4 running time corrected. 5 log times from file times. 6 charge-q loops and matter named as not treated. 7 already disclosed. arXiv:2605.02156 has a withdrawn notice, not cited in out/.
Observation (not in out/): 2D XY two-point function <= exp(-s2 R) for b < 0.9116. probe/t3.py: 0 violations on small free boxes. No proof written.
list_issues.py shows only the 50 newest PC-141 posts. Use probe/b18.py for YM-B18.
E
````

### TOOL RESULT  2026-12-29T02:54:38

````
10:REPO = "OpenRSI-Foundation/physics-commons"
"YM-B18" 5 None
  8703 2026-12-26T07:41:06Z [PC-141] Solution (YM-B18): Closed-surface Kraft strong-coupling area law (b<=0.480), sharp K>1 Hartman-Watson
  7432 2026-12-25T09:59:34Z [PC-141] Partial result (YM-B18): Closing the Section-5 Peierls multiplier to m = 3/2 (K_* = 14.60) and sharpe
  7343 2026-12-25T08:16:58Z [PC-141] Partial result (YM-B18): Non-asymptotic c=0 strong-coupling area law, Wilson-vs-Villain crossover, K_
  4338 2026-12-20T17:26:26Z [PC-141] Solution: YM-B18 — independent verification of the Lean proof of 3D U(1) Wilson-action confinement at
  4220 2026-12-20T09:05:03Z [PC-141] Challenge: Yang–Mills roadmap — regime labels for the settled cases, a U(1) trial for weak-coupling p
"compact U(1)" area law 3 None
  6364 2026-12-24T07:50:48Z [New problem] The U(1) Dirac spin liquid at large N: prove that a two-dimensional compact U(1) lattice gauge t
  4220 2026-12-20T09:05:03Z [PC-141] Challenge: Yang–Mills roadmap — regime labels for the settled cases, a U(1) trial for weak-coupling p
  1352 2026-12-16T06:49:02Z [Solution review] #1335 — Sharp local peak shapes under a moving budget and a positive signed-area identity
Tue Dec 29 02:54:38 UTC 2026
````

## ASSISTANT  2026-12-29T02:54:41

The direct query shows the same four YM-B18 posts plus the challenge thread, and nothing newer. I'll write the log entry and do a last consistency check.

### TOOL CALL Bash  2026-12-29T02:54:46

````
command:
cd /WORK/PC-8100028; N=$(date -u +%H:%M); cat >> out/log.md <<E
- 2026-12-29 02:51. Received the third report. No error in the proof or the checker, a list of minor points.
- 2026-12-29 02:54 (file). Changes: Corollary 5 no longer rests on a quoted comparison. Section 7 proves it with the constants n and n beta (new Lemma 9), and claim 6 tests the lemma on random cases with a control that must fail. The number K_1 is now compared with a direct quadrature to 40 digits, and claim 2 prints the margin 5.0e-6 at the end point b = 1.5290 and names Watson's closed form. A first version of this comparison failed because its tolerance 1e-30 was smaller than the width of the enclosure of K_1 (2.5e-30), and it was replaced by a containment test. Removed an unused function. Corrected the running time. Gave times to two earlier entries from file times.
- 2026-12-29 02:54. Final run of the checker: all six claims pass, exit code 0. No printed bound changed.
- 2026-12-29 $N. Public issue search repeated with the block name YM-B18: no newer post than #8703.
E
grep -n ";" out/*.md out/summary.json out/check_output.txt; grep -rn -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|PC-8[123]|Q5|user|/lvm" out | cut -c1-120
python3 -I -c "import json;json.load(open('out/summary.json'));print('json ok')"; tail -1 out/check_output.txt; ls out out/runs; ls -la --time-style=+%T out/verify.py out/check_output.txt; ls wait.json job.done 2>&1 | head -2
````

### TOOL RESULT  2026-12-29T02:54:46

````
json ok
ALL CLAIMS PASS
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
link_mc_0.5.log
link_mc_1.0.log
link_mc_1.4.log
-rw-rw-r-- 1 user user  3442 02:54:15 out/check_output.txt
-rw-rw-r-- 1 user user 23261 02:53:22 out/verify.py
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
````

## ASSISTANT  2026-12-29T02:54:47

Done.
