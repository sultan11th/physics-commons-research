# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90744. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T23:42:42 to 2026-12-24T00:51:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T23:42:42

[Instruction text removed. It starts the work on PC-90744 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T23:42:45

````
command:
cd /WORK/PC-9005754; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9005754 | head -40; ls [agent-state path redacted]

description:
List folder contents, sizes, and current public issues
````

### TOOL CALL Bash  2026-12-23T23:42:46

````
command:
cd /WORK/PC-9005754; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-23T23:42:46

````
Wed Dec 23 23:42:45 UTC 2026
.:
total 92
drwxrwxr-x   6 user user  4096 Dec 23 23:42 .
drwxrwxr-x 285 user user 12288 Dec 23 23:11 ..
-rw-rw-r--   1 user user  7085 Dec 23 22:55 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 23:40 dl
drwxrwxr-x   2 user user  4096 Dec 23 22:48 input
drwxrwxr-x   2 user user  4096 Dec 23 23:42 out
-rw-rw-r--   1 user user  7031 Dec 23 22:55 notes_plan.md
-rw-rw-r--   1 user user  7110 Dec 23 23:42 notes_literature.md
-rw-rw-r--   1 user user  1928 Dec 23 22:52 probe.py
-rw-rw-r--   1 user user  2030 Dec 23 22:53 probe2.py
drwxrwxr-x   2 user user  4096 Dec 23 22:53 runs

input:
total 56
drwxrwxr-x 2 user user  4096 Dec 23 22:48 .
drwxrwxr-x 6 user user  4096 Dec 23 23:42 ..
-rw-rw-r-- 1 user user     2 Dec 23 22:48 accepted_results.json
-rw-rw-r-- 1 user user  6599 Dec 23 22:48 problem.json
-rw-rw-r-- 1 user user  1027 Dec 23 22:48 proposal_comments.md
-rw-rw-r-- 1 user user 22656 Dec 23 22:48 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 23 22:48 related_index.md
-rw-rw-r-- 1 user user     2 Dec 23 22:48 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 23:42 .
drwxrwxr-x 6 user user 4096 Dec 23 23:42 ..
-rw-rw-r-- 1 user user 1298 Dec 23 23:42 log.md
-rw-rw-r-- 1 user user 1677 Dec 23 23:42 sources.md
  100  1295  7031 notes_plan.md
   89  1302  7085 notes_statement.md
   73  1120  7110 notes_literature.md
  262  3717 21226 total
0 issue(s) name PC-9005754
````

### TOOL RESULT  2026-12-23T23:42:46

````
[setup line removed]

## Main target

Prove (No), in the strong form: for every lambda > 0 (hence for arbitrarily small lambda), almost surely
H = V + lambda T_dip on l^2(Z^3) does not have pure point spectrum. Here V is i.i.d. uniform on [-1,1] and
K(n) = (|n|^2 - 3 n_3^2)/|n|^5, K(0) = 0. The Task needs only a sequence lambda_k -> 0.

## What counts as settled

A complete written proof that for lambda_k -> 0, with positive probability, the continuous spectral subspace is not {0}.
Finite boxes, level statistics and resonance counting do not count. A changed kernel or a changed law does not count.
A proof conditional on the open step below is a partial result and is not the target.

## Routes

### Route A (best): localization forces zero charge, analyticity forbids it

Notation. z = E + i eta, G = (H - z)^{-1}, M is a large constant. For a site x, G_xx = 1/(V_x - c_x) with c_x
independent of V_x, and Im c_x = eta W_x with W_x = sum_y |G(x,y)|^2 / |G_xx|^2.
The charge is Q_x(z) = lim_R sum_y G(x,y) theta(y/R), and q_x = Q_x / G_xx is independent of V_x.
F(z) = E Q_0(z). All of these depend on the direction or shape used at long wavelength, which must be fixed once.

1. Assume pure point spectrum. Then for a.e. E, almost surely, sup over eta of ||G(0,., E+i eta)|| is finite.
   Known type (finite point-mass sums, Simon-Wolff circle of ideas). Direct proof is routine, and the norm increases as eta falls.
2. Resonance count without independence. The number of y with |G(0,y)| >= 1 is at most ||G(0,.)||^2. Resample V_y alone.
   This gives sum_y E[ min(|b_y|,1) 1(good_y) ] <= C_M over |b_y| >> eta, where G(0,y) = b_y/(V_y - c_y). Routine, short.
   It is uniform in eta and covers |y| up to about eta^(-1/3).
3. Hence there are scales R -> infinity where the shell sums of |b_y| are o(1/log R), over windows of many dyadic shells.
   Routine (a divergent harmonic-type sum against a convergent one). The log pays for the 1/t tails of 1/(V_y - c_y).
4. Screening. Pair (V - z)u + lambda T u = delta_0, u = G(0,.), with chi(y/R), chi supported in an annulus.
   T chi_R is close to a smooth function with non-zero value at 0. So the smoothed charge of u at scale R tends to 0.
   Routine. This is where the r^-3 kernel with a bounded and discontinuous symbol enters.
5. OPEN STEP. Pass from the charge at scale R ~ eta^(-1/3) to the full charge: Q_0(E + i eta) -> 0 in probability
   along some eta_k -> 0, for E in a set of positive measure. See Probe for the plan.
6. Uniform bound E[|q_x|^2 / W_x] <= C from the Ward identity E|Q_0|^2 = Im F / eta and averaging over V_x.
   Routine except when Re c_x is near or outside [-1,1]. On the region where W <= M this bounds E|Q|^p for p < 1.
7. For fixed omega, Q_0 is analytic in the upper half-plane. Work in the sawtooth region above the set of good E, where
   ||G(0,.)|| <= C M everywhere. Steps 5 and 6 with the two-constants theorem give Q_0 = 0 identically.
   Known tools (harmonic measure on Lipschitz domains, as in the Privalov uniqueness theorem). Assembly is routine.
8. Q_0(z) ~ -1/z for large Im z. Contradiction. Routine.

One open step. Steps 1 to 4 and 6 to 8 are sketched, not written out as proofs.

### Route B: second moment for resonances (as in resonant delocalization on trees)

Lower bound the probability of infinitely many resonances with a given site.
Needs E|b_y| >= c |y|^-3 (open) and a pair estimate for two resonances (open). Two open steps. Worse than A.

### Route C: prove (Yes)

Fractional moments and multiscale analysis both stop at r = d. The probe and the physics both point to (No).
No idea for the main step. Not recommended.

## Probe

Scripts `probe.py` and `probe2.py`, logs in `runs/`. Open boxes of side 8 and 12, so this is small-size evidence only.

- Effective hopping b_y between two sites (lambda = 0.03, 0.1, 0.3). The ratio |b_y|/(lambda |K(y)|) does not shrink with
  distance. At side 12 its median at distance 5 to 7.5 is 2.1, 8
[... 3030 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:42:47

````
command:
cd /WORK/PC-9005754; head -c 16000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-23T23:42:47

````
# Brief: 3D dipolar Anderson model at the marginal exponent

## Exact statement

- V_x, x in Z^3, i.i.d. uniform on [-1,1]. K(n) = (|n|^2 - 3 n_3^2)/|n|^5 for n != 0 (Euclidean norm), K(0) = 0.
- (T u)(x) = sum_y K(x-y) u(y), H_{lambda,omega} = V_omega + lambda T on l^2(Z^3). H is bounded and self-adjoint.
- (Yes): there is lambda_0 > 0 such that for every lambda in (0,lambda_0), H has pure point spectrum for a.e. omega.
- (No): for every lambda_0 > 0 there is lambda in (0,lambda_0) such that, with positive probability, H does not have pure point spectrum.
- Pure point spectrum: l^2(Z^3) has an orthonormal basis of eigenvectors of H (no continuous subspace).
- Success is a full proof of one side. For (No): a sequence lambda_k -> 0 suffices, and one non-zero continuous spectral component
  suffices for each. The event has probability 0 or 1. Excluded: other kernels, laws or lattices, finite-box statements, numerics.
- The symbol may be used only through a.e. values.

## Symbol facts (from `input/problem.json`, field `statement`)

- K-hat is bounded, 2 pi-periodic, real-analytic away from 2 pi Z^3.
- K-hat(t u) -> (4 pi/3)(3 u_3^2 - 1) as t -> 0. It depends on the direction, so it has no limit at 0.
- min = -5.3535773687 at (pi,pi,0), max = 9.6874430388 at (0,0,pi) (the proposer's numbers, not rechecked).
- |K(n)| <= 2 |n|^-3. K is in l^2 and not in l^1. Its absolute sum grows like log R.

## The bar

- arXiv:2612.05335 (Jiang, Shi), Theorem 1.1: localization at small lambda for r > d/rho. Text cache
  `/PAPERS/2612.05335.txt`, line 103. Theorem 1.2 at line 113. Remark 1.4 at lines 133 to 143.
- Remark 1.4 conjectures failure of localization at r = d for some model with bounded density. No proof is known for this kernel.

## Route to try: (No) by contradiction, for any fixed lambda

Setup: z = E + i eta, G = (H - z)^{-1}, u = G(0,.).

Exact facts (elementary, checked numerically where noted):
- G_xx = 1/(V_x - c_x), c_x independent of V_x, Im c_x = eta W_x, W_x = sum_y |G(x,y)|^2/|G_xx|^2 >= 1 (checked).
- Removing site y: u = u^(y) + u_y w^(y), w^(y) = G(y,.)/G_yy, both u^(y) and w^(y) independent of V_y (checked).
  ||w^(y)||^2 = W_y. Also u_y = b_y/(V_y - c_y) with b_y independent of V_y.
- Q_x = sum_y G(x,y) (smoothed limit), q_x = Q_x/G_xx independent of V_x.
- Ward: E|Q_0|^2 = Im F(z)/eta, F(z) = E Q_0(z). F is a Herglotz function of a probability measure (spectral density at q -> 0 along a direction).

Step 1. Pure point implies sup_eta ||G(0,., E+i eta)|| < infinity for a.e. E, a.s. Note ||G(0,., z)||^2 = int d mu_0(t)/|t-z|^2 rises as eta falls.
Write this out. For pure point mu = sum a_n delta_{E_n} the claim concerns sum a_n/(E_n-E)^2, and finiteness for a.e. E is NOT automatic for
one fixed mu. Use the Simon-Wolff criterion: spectral averaging over V_0 plus rank-one theory.

Step 2 (counting lemma). #{y : |u_y| >= 1} <= ||u||^2. On the event ||u^(y)|| <= M, W_y <= M, |Re c_y| <= 1 - delta and eta W_y << |b_y| << 1,
the V_y-measure of {1 <= |u_y| <= 2} is at least c|b_y|, and there ||u|| <= M + 2 sqrt(M).
So sum_y E[|b_y| 1(event_y)] <= C_M, uniformly in eta. It reaches |y| ~ eta^(-1/3) if b_y ~ |y|^-3.

Step 3. With beta_k the shell sum at |y| ~ 2^k, sum_{k <= K} beta_k <= C with K ~ log2(1/eta)/3.
So min_k k beta_k is small like 1/log K. The same holds for windows of J consecutive shells.
The factor k is needed because sum |u_y| over a shell loses a log (tail 1/t of 1/(V_y - c_y)).

Step 4 (screening). lambda <u, T chi_R> = - sum_y (V_y - z) u_y chi_R(y) for chi_R(y) = chi(y/R) with chi(0) = 0 (chi in an annulus).
T chi_R is approximately theta(y/R), theta = PV K * chi, theta(0) = int K chi, chosen non-zero, with |theta| <= C|y|^-3 at infinity.
The right side is small by step 3. So the smoothed charge of u at scale R is small in probability on the good set.

Step 5 (OPEN). Show Q_0(E + i eta_k) -> 0 in probability on the good set, for E in a set of positive measure.
- Ball of radius r0 = eta^(-1/3-a
[... 3057 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:42:47

````
command:
cd /WORK/PC-9005754; head -c 14000 notes_literature.md

description:
Read the prior-work search
````

### TOOL RESULT  2026-12-23T23:42:47

````
[setup line removed]
Closest earlier result: Aizenman and Warzel, "Boosted Simon-Wolff Spectral Criterion and Resonant Delocalization", arXiv:1412.3681, Theorem 3.2 (general resonant criterion for continuous spectrum. Its tunnelling hypotheses are not verified there for hopping r^-d on Z^d). The open conjecture itself is arXiv:2612.05335, Remark 1.4.

Search date: 2026-12-23. No source found proves, disproves or sketches the target. This is a negative search result, not a proof of novelty.

## Main target (No, strong form)

**Abstract statement.** Let V be i.i.d. with bounded density on Z^d. Let A be a bounded convolution operator whose kernel decays exactly
like |n|^-d and whose symbol is bounded but has a direction-dependent jump at one point. Then V + lambda A almost surely
has a non-zero continuous spectral subspace, for every lambda > 0 (the Task needs only some sequence lambda_k -> 0).

**Found: nothing that gives it.** What comes nearest:

1. arXiv:2612.05335 (Jiang, Shi). Read cache lines 80-143. Localization for r > d (Theorem 1.1, bounded density) and at r = d/rho only for rho < 1
   (Theorem 1.2). Remark 1.4 conjectures failure at r = d for some model. No delocalization proof. Semantic Scholar lists no citing paper.
2. arXiv:1412.3681 (Aizenman, Warzel). Read lines 479-1018 in part (statements, second-moment proof, discussion). Theorem 3.2: for a
   homogeneous operator on a transitive graph with i.i.d. potential of regular density, continuous spectrum in I follows from
   A1 (the typical tunnelling t summed over the sphere diverges, and T -> 0), A2 (sum of T(x,y) over the sphere is at most C times the sum of t),
   and A3 (positive density of states), on a set of E of positive measure. Lemma 3.5 is a two-site resonance bound that needs only bounded densities.
   Worked example in the paper: regular trees. I saw no treatment of power-law hopping on Z^d in the parts read.
3. arXiv:2609.33084 (Poisson statistics and dynamical delocalization for long-range models). Read lines 181-262. Theorem 1.6: high moments of position are
   infinite, for hopping |n|^-(d+2 beta) with beta > d/2, in a regime where the spectrum is pure point. Different range of r and a different
   notion of delocalization. It has lower bounds on fractional moments of G (its Theorem 4.4, cited in Remark 1.7, proof not read).
4. Weak-disorder theorems. The openai/math catalogue (CONTENTS.md, family 261) lists absolutely continuous spectrum at weak disorder for the lattice Anderson
   model in d >= 3. Zenodo 25007886 (Pei, 2026-12-09) extends it to finite-range hopping with a unique non-degenerate band minimum.
   Only the catalogue entry and the Zenodo description were read. Neither covers r^-3 hopping or small lambda. They matter only for the
   large-lambda end of the strong form "for every lambda". arXiv:2612.36895 (abstract) is finite volume and weak disorder.
5. Physics. arXiv:1604.01493 (lines 365-404) finds numerically that 3D dipolar hopping behaves differently from isotropic r^-3. arXiv:2205.14715
   (abstract) finds fractal delocalized states for the 2D dipolar analogue. Both are numerics and scaling, not proofs. The prediction (No)
   is therefore not new. Levitov's 1989 and 1990 papers were not opened. They are known here only through citing papers.
6. arXiv:2610.09582 (abstract) treats critical hopping in one dimension and proves absence of absolutely continuous spectrum. It leaves pure point against
   singular continuous open. No conflict with the target.

**Still new:** the whole statement, for this kernel or for any translation-invariant kernel at r = d with bounded density.

[section on alternative targets removed]

[... 3109 more characters cut ...]
````

## ASSISTANT  2026-12-24T00:10:27

The plan's open step can partly be bypassed, so I am saving the reduction and its exact obstacle before going further.

### TOOL CALL Bash  2026-12-24T00:10:37

````
command:
cd /WORK/PC-9005754; cat > notes.md <<'EOF'
# notes (memory file, not public). Session start 2026-12-23 23:42 UTC
Notation: z=E+i eta, G=(H-z)^-1, u=G(0,.), G_xx=1/(V_x-c_x), W_x=||G(x,.)||^2/|G_xx|^2, Im c_x=eta W_x, c_x'(z) bounded by W_x,
Q_x=<delta_x,G theta_R> (theta_R macro test function at scale R, NO eta-R matching needed), q_x=Q_x/G_xx. t(M)=P(W_0(E+i0)>M).

## Improvements on Route A found so far (thinking, not written proofs)
N1. Q_R(z)=<delta_0,G_z theta_R> is analytic for each fixed R. So take eta tiny (eta=R^-10) at the bottom line and let R->inf. The plan's
    step 5 (eta^-1/3 vs 1/eta gap) is replaced by an "exit cost" question, see O1.
N2. Domain D={W_x<=M, |Re c_x|<=1-delta, eta<=h} made Lipschitz by cones. D, q_x, c_x are independent of V_x. Step 6 (E|q|^2/W<=C, integrated in E,
    averaged over shift a of theta) holds on D since |Re c|<=1-delta there. Start point z0=E0+ih with E0 density point, so exit prob delta(h,M)->0 as h->0.
N3. Large Im z: E_a|<delta_0,(G+1/z)theta_a>|^2<=C||H||^2/Y^4, so Q_R(iY) is not small. Contradiction if Q_R->0 with positive prob.
N4. Positive prob of |Re c_0(E+i0)|<1 for positive measure of E: from E Im G_00 -> (pi/2)P(|c_0|<1) and total mass 1.
N5. Bad y (W_y>M or Re c_y near/outside edge): L2 bound E|<delta_0,G chi_R 1_bad>|^2 1(good_0)<= C_{M0} P(bad). Small constant, NO rate.
## Obstacle O1 (exit cost)
    Two-constants bound: log|Q(z0)| <= (1-d) log eps + sum_k p_k log(C/p_k), p_k=P(exit D at height 2^-k), sum p_k<=d.
    Second term can be d*log K (K = number of scales ~ log R). eps from resonance counting is only ~1/log K, from bad sites only sqrt(t(M)), no rate.
    Rademacher-Menshov type maximal bound would give d*loglog K. log-integrability of W would remove the problem.
    Self-consistent picture (if b_xy ~ q_x q_y |x-y|^-3): gain log(1/e_K), cost sum_k e_k^2 log(1/e_k), sum e_k^2<=d => wins. Needs factorization
    at the critical scale R~eta^-1/3 with RELATIVE error, unproved.
EOF
echo "- $(date -u +'%F %H:%M') UTC. Started. Reworked the best route of the plan on paper, reduced its open step to a bound on harmonic measure of exits." >> out/log.md; date -u; tail -5 out/log.md

description:
Save working notes and log the first step
````

### TOOL RESULT  2026-12-24T00:10:37

````
Thu Dec 24 00:10:37 UTC 2026
- 2026-12-23 22:55. Plan written. One open step remains in the best route.
- 2026-12-23 23:42. Prior-work search finished (arXiv, Zenodo, GitHub, web, public issue search). No proof or disproof at r = d found.
  Closest method: the resonant delocalization criterion of arXiv:1412.3681, Theorem 3.2. It was not found applied to r^-d hopping on Z^d.
  Its two-site bound (Lemma 3.5) may supply the pair estimate in the second-moment route. The tunnelling bounds remain open.
- 2026-12-24 00:10 UTC. Started. Reworked the best route of the plan on paper, reduced its open step to a bound on harmonic measure of exits.
````

### TOOL CALL Bash  2026-12-24T00:19:17

````
command:
cd /WORK/PC-9005754; cat >> notes.md <<'EOF'

## Second round (much stronger reduction, still paper sketches)
K = log2 R. Bottom line eta0=R^-10. "D" = domain where site is good (W<=M, |Re c|<=1-delta, eta<=h, coned). All bounds are averaged over E and over shifts.
N6. Only a RATE K^-c at the bottom is needed: exit cost by Jensen/entropy <= d*log(CK/d), d=exit prob ->0 as h->0 with M fixed. So K^-c (any c>0) beats it.
N7. BEST FUNCTION: f(z)=R^3 G(0,x';z), x' uniform in a shell |x'|~R, both 0 and x' good. No charges, no bad-y problem.
    Bottom: counting lemma sum_y E[|b_0y|;good]<=C_M gives P(|f|>K^-1/2)<=C K^-1/2 for typical k<=K. OK.
    Top: f(iY) ~ lambda R^3 K(x')/Y^2, not small. OK. (Isotropic r^-3: top is ~1/log^2 R, r>d: top ->0, so no false theorem.)
    Exits at eta<R^-3: |b|>=C eta covered by counting, |b|<C eta trivially gives |f|<=C. OK.
    EXITS AT eta in [R^-3,h]: need P(R^3|b_0x'(z)|>B; D)<=K^C B^-c. OPEN = Obstacle O2. (L2 only gives R^3|b|<=(eta R^3)^1/2.)
N8. Identity: for chi(0)=0, chi(x)=1: G(0,x)=lambda <u_0,[T,chi]u_x>-type bilinear form (macro current). [T,chi] has singular values n^-1/3 (order -1),
    not trace class. If it were nuclear O(1), then ||chi_A G C G chi_B||_HS <= eta^-1 * nuc(C) * sup J, J=R^-3 Im<theta,G theta> (E-mean bounded), and
    resampling V_0,V_x' into eta-windows gives O2. So O2 fails only because of the near-diagonal (short hop) part of [T,chi].
N9. Vector function A(z)=(eps_n <u_0,a_n>)_n of macro charges has bounded exit moments at ALL heights, top nonzero. Its bottom smallness is the issue there.
    Identity used: Phi=Im G_{z'} theta, (H-z)Phi = O(eta')G^*theta, so |lambda<u,[T,chi_R]Phi>| <= ||u 1_shell|| sqrt(D' J), eta'=D'R^-3.
    Determinants det[<delta_{x_i},G theta_j>] are analytic, nonzero at iY: J on a fixed n-dim macro space is >=K^-c'.
EOF
echo "- $(date -u +'%F %H:%M') UTC. New main function chosen: the rescaled off-diagonal Green function of two good sites. One estimate at intermediate heights is missing." >> out/log.md; date -u

description:
Save the stronger reduction to the notes
````

### TOOL RESULT  2026-12-24T00:19:17

````
Thu Dec 24 00:19:17 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:24:59

````
command:
cd /WORK/PC-9005754; cat >> notes.md <<'EOF'

## Third round
N10. THEOREM B (looks fully provable, short): if pure point AND shell-averaged E|G_z(0,y)|^s <= C (log|y|)^c0 |y|^{-3s} for all z near the axis (some s>0, c0 small),
    contradiction. Proof: f(z)=R^3 G(0,x';z). E log|f| on the line eta0 >= value at iY >= -C (subharmonic). Counting lemma: P(|f|<=K^-1/2)>=p0>0, upper moment
    gives E log+|f|<=(c0/s) log K. So -C <= -p0/2 log K + (c0/s) log K + C. No domain D, no edge problem (only good pairs are used, positive fraction enough).
    So: natural power-law upper bound FORCES delocalization, for every lambda. Conditional, so not the Task.
N11. "Edges": if Re c_x is outside [-1,1], V_x cannot make x resonant, and E|q|^2/W<=C is not available there. Only matters for charge functions.
N12. Dimension-count idea: m_x = macro density of u_x, x good. R^3G(x,x')~0 for good pairs means span{m_x} is isotropic for the antisymmetric forms [T,chi],
    while determinants say the span is almost everything. Fails because the high-frequency (short-hop) part of the current is not controlled.
N13. Eigenfunction form: sum_{m!=n} lam^2 |<psi_m,D_q psi_n>|^2/(E_m-E_n)^2 -> 0 under pure point, D_q has symbol jump part (|q|^3) and short-hop part (|q|^2).
    No tool found against cancellation of the two parts.
## Fallback: Theorem B is conditional. Prior-work search says conditional versions are not worth submitting.
EOF
echo "- $(date -u +'%F %H:%M') UTC. A conditional theorem works: the natural upper bound on Green function moments forces continuous spectrum. The upper bound itself is not proved." >> out/log.md; date -u
python3 -I /TOOLS/list_issues.py PC-9005754 | head; sed -n 1,30p probe.py

description:
Save third-round notes, check time and public issues
````

### TOOL RESULT  2026-12-24T00:24:59

````
Thu Dec 24 00:24:59 UTC 2026
0 issue(s) name PC-9005754
"""Finite-box probe. H = V + lam*K (open box). Effective tunnelling b_{0y}, charges of eigenvectors."""
import sys, numpy as np
from scipy.linalg import inv, eigh
L=int(sys.argv[1]); lam=float(sys.argv[2]); reps=int(sys.argv[3]); seed=int(sys.argv[4])
rng=np.random.default_rng(seed)
g=np.arange(L); X=np.array(np.meshgrid(g,g,g,indexing='ij')).reshape(3,-1).T
D=X[:,None,:]-X[None,:,:]; r2=(D**2).sum(-1).astype(float); np.fill_diagonal(r2,1)
K=(r2-3*D[:,:,2]**2)/r2**2.5; np.fill_diagonal(K,0); del D
N=L**3; o=int(np.argmin(((X-L//2)**2).sum(1))); r=np.sqrt(((X-X[o])**2).sum(1))
ratio={}; Qr=[]; G2=[]; w=[]
bins=[(1,1.5),(1.5,3),(3,5),(5,7.5)]
for t in range(reps):
    V=rng.uniform(-1,1,N); E=rng.uniform(-.5,.5)
    H=lam*K+np.diag(V)
    G=inv(H-E*np.eye(N),check_finite=False)
    # use several centres
    for c in rng.choice(np.where((abs(X-(L-1)/2)<L/4).all(1))[0],20,replace=False):
        rc=np.sqrt(((X-X[c])**2).sum(1))
        m=(rc>0)&(abs(K[c])>.3/np.maximum(rc,1)**3)
        b=G[c]/(G[c,c]*np.diag(G)-G[c]**2+1e-300)
        for B in bins:
            s=m&(rc>=B[0])&(rc<B[1]); ratio.setdefault(B,[]).extend(abs(b[s])/(lam*abs(K[c][s])))
        R=L/4; th=np.exp(-(rc/R)**2/2); Qr.append(abs((G[c]*th).sum()/G[c,c])); G2.append((G[c]**2).sum())
    e,U=eigh(H,check_finite=False); w+=list(U.sum(0)**2)
print(f"L={L} lam={lam} reps={reps}")
for B in bins:
    a=np.array(ratio[B]); print(" r in",B,"|b|/(lam|K|) quantiles 10,50,90:",np.round(np.quantile(a,[.1,.5,.9]),3),"P(<0.1)=%.3f"%(a<.1).mean(),"mean min(.,10)=%.3f"%np.minimum(a,10).mean())
Q=np.array(Qr); print(" |Q_R/G00| q10,50,90",np.round(np.quantile(Q,[.1,.5,.9]),3),"P(<0.1)=%.3f"%(Q<.1).mean()," median sum G^2 %.2f"%np.median(G2))
w=np.array(w); print(" eigenvector charge^2: mean %.4f median %.4f q10 %.4f"%(w.mean(),np.median(w),np.quantile(w,.1))," weight in >5: %.3f  >10: %.3f >20: %.3f"%tuple(w[w>c].sum()/w.sum() for c in(5,10,20)))
````

### TOOL CALL Bash  2026-12-24T00:28:09

````
command:
cd /WORK/PC-9005754; cat >> notes.md <<'EOF'
## Decision 00:35 UTC: write Theorem B in unconditional form (core = log-moment lower bound in a pure point phase). Claim "partial result".
Top bound uses a_{AB}(R)<=||B||a_A(R/4)+C||A||a_B(R/2), a_A(R)^2=E sum_{|y|>=R}|A(0,y)|^2, so H^n(0,y) is of size C^n R^-3 in mean square.
EOF
cat > out/proof.md <<'EOF'
# Pure point spectrum at the marginal exponent forces anomalous decay

## 0. Setting and results

$V_x$, $x\in\mathbb Z^3$, are i.i.d. uniform on $[-1,1]$. $K(n)=(|n|^2-3n_3^2)/|n|^5$ for $n\ne0$ and $K(0)=0$.
$(Tu)(x)=\sum_yK(x-y)u(y)$ and $H=V+\lambda T$ on $\ell^2(\mathbb Z^3)$ with a fixed real $\lambda\neq0$.
For $\mathrm{Im} z>0$ put $G_z=(H-z)^{-1}$. $H$ is real and symmetric, so $G_z(x,y)=G_z(y,x)$.
$\mu_{0y}$ is the spectral measure of $H$ for the pair $\delta_0,\delta_y$, and $|\mu_{0y}|$ is its total variation. If the spectrum is pure
point and simple, then $|\mu_{0y}|=\sum_n|\psi_n(0)\psi_n(y)|$ (the eigenfunction correlator).
$P_Y(E)=\frac1\pi\frac{Y}{E^2+Y^2}$ is the Poisson kernel.

For $R=2^k$, $k\ge2$, let $A_R=\{y: R\le y_1\le 5R/4,\ |y_2|\le R,\ |y_3|\le R/3\}$. Write $\mathrm{Av}_{y}$ for the average over $y\in A_R$.

**Theorem 1.** Let $\lambda\ne0$ and suppose that $H$ has pure point spectrum almost surely. Then there are $c>0$, $C<\infty$, $Y\geq1$,
$k_0$ and $K_0$, depending only on $\lambda$, with the following property. For every $K\ge K_0$ there is a set $B_K\subset\{k_0,\dots,K\}$ with at most
$CK^{3/4}$ elements, such that for all $k\in\{k_0,\dots,K\}\setminus B_K$, with $R=2^k$ and $\eta=2^{-4K}$,
$$\mathrm{Av}_{y}\,\mathbb E\int\log^+\!\big(R^3|G_{E+i\eta}(0,y)|\big)\,P_Y(E)\,dE\ \ge\ c\log K-C .$$

**Corollary 2.** Under the same hypothesis, for each $s\in(0,1]$ and the same $k$,
$\mathrm{Av}_y\,\mathbb E\int(R^3|G_{E+i\eta}(0,y)|)^sP_Y(E)dE\ge e^{-sC}K^{cs}-1$.

**Corollary 3.** Under the same hypothesis there are $c',C'>0$ with $\mathrm{Av}_y\,R^3\,\mathbb E|\mu_{0y}|(\mathbb R)\ge c'(\log R)^{2c}-C'$
for all $R=2^k$ with $k$ in a set of integers of density one.

**Corollary 4 (criterion for the negative answer).** Let $\lambda\ne0$. If $\mathbb E|\mu_{0y}|(\mathbb R)\le C|y|^{-3}$ for all $y\ne0$, or if this holds only
on average over $A_R$ for a set of scales $R=2^k$ of positive upper density in $k$, then almost surely $H$ does not have pure point spectrum.

So at $r=d=3$ an upper bound of the size of the hopping itself does not prove localization. It excludes it.
What is not proved: whether such an upper bound holds for some small $\lambda$. The question of the problem stays open.

Remark on generality. The proof uses only these facts about $K$ (in dimension $d$, with 3 replaced by $d$): $K$ is real and even, $K(0)=0$, $T$ is bounded,
$|K(n)|\le C|n|^{-d}$, and $|K|\ge c_0R^{-d}$ on a subset $A_R$ of $\{R\le|y|\le2R\}$ with at least $c_0R^d$ points.
It does not apply to $|n|^{-d}$ itself, because then $T$ is unbounded. It does not apply to $r>d$, because then the lower bound on $A_R$ fails.

## 1. Facts on the kernel

**Lemma 1.** (a) On $A_R$: $R\le|y|\le2R$, $K(y)\ge\frac1{12}R^{-3}$, and $|A_R|\ge R^3/4$. (b) $|K(n)|\le2|n|^{-3}$. (c) $T$ is bounded.

*Proof.* (a) $|y|\ge y_1\ge R$ and $|y|^2\le(25/16+1+1/9)R^2<4R^2$. Also $y_3^2\le R^2/9\le|y|^2/9$, so $K(y)\ge\frac23|y|^{-3}\ge\frac1{12}R^{-3}$.
The number of values of $y_1$ is $R/4+1$, of $y_2$ is $2R+1$, of $y_3$ is $2\lfloor R/3\rfloor+1\ge(2R-1)/3\ge7R/12$ for $R\ge4$. The product is at
least $\frac R4\cdot2R\cdot\frac{7R}{12}\ge R^3/4$.
(b) $-2|n|^2\le|n|^2-3n_3^2\le|n|^2$.
(c) It is enough to bound the truncated symbols $m_L(\xi)=\sum_{0<|n|\le L}K(n)e^{in\cdot\xi}$ uniformly in $L$ and $\xi\in[-\pi,\pi]^3\setminus\{0\}$, because the truncated operators
converge to $T$ on finitely supported vectors. By permuting coordinates, $\sum_{|n|=\rho}(|n|^2-3n_3^2)=0$ for every $\rho$. Let $N=\min(L,1/|\xi|)$. $K$ is even, so the part $|n|\le N$ equals
$\sum_{0<|n|\le N}K(n)(\cos n\cdot\xi-1)$, which is at most $\sum_{0<|n|\le N}|n|^{-3}|n|^2|\xi|^2\le CN^2|\xi|^2\le C$. If $N<L$, let $S=\sum_{N<|n|\le L}K(n)e^{in\cdot\xi}$ and
choose $j$ with $|\xi_j|\ge|\xi|/\sqrt3$. In $(e^{i\xi_j}-1)S=\sum_n[K(n-e_j)1_{N<|n-e_j|\le L}-K(n)1_{N<|n|\le L}]e^{in\cdot\xi}$ the terms with both indicators equal to one
are at most $C|n|^{-4}$ and sum to at most $C/\max(N,1)$. The other terms lie within distance 1 of the spheres of radius $N$ and $L$ and sum to at most $C/\max(N,1)$ as well. Since
$|e^{i\xi_j}-1|\ge\frac2\pi|\xi_j|\ge c|\xi|$ and $|\xi|\max(N,1)\ge1$, $|S|\le C$. $\square$

Put $h=1+|\lambda|\|T\|$, so $\|H\|\le h$.

## 2. The value high above the axis

For a random operator $A$ whose law is invariant under translations, with $A(x,y)=A(y,x)$, let $a_A(R)^2=\mathbb E\sum_{|y|\ge R}|A(0,y)|^2$ for real $R>0$.

**Lemma 2.** Let $A,B$ be polynomials in $H$. Then $a_{AB}(R)\le\|B\|_\infty a_A(R/4)+C_\varphi\|A\|_\infty a_B(R/2)$, where $\|\cdot\|_\infty$ is the essential supremum of the operator norm and
$C_\varphi$ is an absolute constant.

*Proof.* Fix a smooth even $\varphi:\mathbb R^3\to[0,1]$ with $\varphi=1$ on $|\xi|\le1/4$ and $\varphi=0$ for $|\xi|\ge1/2$. Let $A^n(x,y)=\varphi((x-y)/R)A(x,y)$ and $A^f=A-A^n$. Writing $\varphi$ as a
Fourier integral shows that $A^n$ is an average of the operators $e^{-ip\cdot x/R}Ae^{ip\cdot x/R}$ against $(2\pi)^{-3}\hat\varphi(p)dp$. So $\|A^n\|\le C_\varphi\|A\|$ with $C_\varphi=(2\pi)^{-3}\|\hat\varphi\|_1$.
Now $AB=A^fB+A^nB$. First, $\sum_y|(A^fB)(0,y)|^2\le\|B\|^2\sum_a|A^f(0,a)|^2\le\|B\|^2\sum_{|a|\ge R/4}|A(0,a)|^2$.
Second, if $|y|\ge R$ and $A^n(0,a)\neq0$, then $|a|\le R/2$ and $|y-a|\ge R/2$. So $(A^nB)(0,y)=(A^nB^F)(0,y)$ with $B^F(a,y)=B(a,y)1_{|a-y|\ge R/2}$. By translation invariance of the law,
$\mathbb E\sum_y|(A^nB^F)(0,y)|^2=\mathbb E\sum_y|(A^nB^F)(y,0)|^2=\mathbb E\|A^nB^F\delta_0\|^2\le C_\varphi^2\|A\|_\infty^2\,\mathbb E\|B^F\delta_0\|^2=C_\varphi^2\|A\|_\infty^2a_B(R/2)^2$.
The triangle inequality in $L^2$ finishes the proof. $\square$

**Lemma 3.** There is $C_2\ge1$ with $a_{H^n}(R)\le C_2^nR^{-3/2}$ for all $n\ge1$ and $R>0$.

*Proof.* Let $\alpha_n=\sup_{R>0}R^{3/2}a_{H^n}(R)$. For $n=1$, $a_H(R)^2=\lambda^2\sum_{|y|\ge R,\,y\neq0}K(y)^2\le C\lambda^2R^{-3}$ for $R\ge1$, and it is constant for $0<R\le1$. So $\alpha_1<\infty$.
Lemma 2 with $A=H$ and $B=H^n$ gives $\alpha_{n+1}\le8h^n\alpha_1+2^{3/2}C_\varphi h\,\alpha_n$. Induction gives a geometric bound. $\square$

**Lemma 4.** There are $Y_0$ and $C_4$ such that for $Y\ge Y_0$, $0<\eta\le1$ and $R=2^k\ge4$,
$$\mathrm{Av}_y\,\mathbb P\Big(R^3|G_{i(Y+\eta)}(0,y)|<\frac{|\lambda|}{96Y^2}\Big)\le\frac{C_4}{Y^2}.$$

*Proof.* Let $z=i(Y+\eta)$ and $Y\ge2C_2+2h$. Then $G_z=-\sum_{n\ge0}H^nz^{-n-1}$. For $y\neq0$, $G_z(0,y)=-\lambda K(y)z^{-2}-r(y)$ with $r=\sum_{n\ge2}H^n(0,y)z^{-n-1}$.
By Lemma 3, $(\mathbb E\sum_{|y|\ge R}|r(y)|^2)^{1/2}\le\sum_{n\ge2}C_2^nY^{-n-1}R^{-3/2}\le2C_2^2Y^{-3}R^{-3/2}$. As $|A_R|\ge R^3/4$, $\mathrm{Av}_y\mathbb E\,R^6|r(y)|^2\le16C_2^4Y^{-6}$.
By Lemma 1 and $(Y+\eta)^2\le4Y^2$ the main term satisfies $R^3|\lambda K(y)z^{-2}|\ge|\lambda|/(48Y^2)$. The event forces $R^3|r(y)|\ge|\lambda|/(96Y^2)$.
Chebyshev's inequality gives the claim. $\square$

## 3. Removing one site

Fix $z=E+i\eta$, $\eta>0$, and a site $y$. Write $G=G_z$. Since $\mathrm{Im}\,G(y,y)>0$, we can define
$$c_y=V_y-\frac1{G(y,y)},\quad w^{(y)}=\frac{G(y,\cdot)}{G(y,y)},\quad W_y=\|w^{(y)}\|^2,\quad b_y=\frac{G(0,y)}{G(y,y)},\quad u=G(0,\cdot),\quad u^{(y)}=u-u(y)w^{(y)}\ (y\ne0).$$

**Lemma 5.** (a) $c_y,w^{(y)},W_y,b_y,u^{(y)}$ do not depend on $V_y$. (b) $u(y)=b_y/(V_y-c_y)$. (c) $\mathrm{Im}\,c_y=\eta W_y$.
(d) For fixed $E$ and $\omega$, $W_y(E+i\eta)$ and $\|G_{E+i\eta}\delta_0\|$ do not decrease when $\eta$ decreases.

*Proof.* Let $H'$ be $H$ with $V_y$ replaced by $V_y+t$, and $G'$ its resolvent. The resolvent identity gives $G'=G-\frac{t}{1+tG(y,y)}G\delta_y\delta_y^{T}G$. So $G'(y,\cdot)=G(y,\cdot)/(1+tG(y,y))$. This gives
$1/G'(y,y)=1/G(y,y)+t$ and the invariance of $c_y$, $w^{(y)}$, $W_y$ and $b_y$. Next, $u'=u-\frac{t\,G(0,y)}{1+tG(y,y)}G(y,\cdot)$. The two vectors $u-u(y)w^{(y)}$ and $u'-u'(y)w^{(y)}$ differ by a multiple of $w^{(y)}$
and both vanish at $y$, where $w^{(y)}(y)=1$. So they are equal. (b) follows from the definitions. (c) $\mathrm{Im}\,c_y=\mathrm{Im}\,G(y,y)/|G(y,y)|^2$ and $\mathrm{Im}\,G(y,y)=\eta\|G(y,\cdot)\|^2$.
(d) $\|G_{E+i\eta}\delta_0\|^2=\int d\mu_{00}(t)/((t-E)^2+\eta^2)$. For $W_y$: let $\hat H$ be the restriction of $H$ to $\ell^2(\mathbb Z^3\setminus\{y\})$ and $\tau=\lambda K(\cdot-y)$. The equation $(H-z)G\delta_y=\delta_y$ gives
$w^{(y)}=-(\hat H-z)^{-1}\tau$ off $y$. So $W_y=1+\|(\hat H-z)^{-1}\tau\|^2$, which has the same monotonicity. $\square$

**Lemma 6 (counting resonances).** Let $M\ge1$, $0<\delta<1$, $\eta>0$, and let $\mathcal E_y$ be the event $\{W_y\le M,\ |\mathrm{Re}\,c_y|\le1-\delta,\ \|u^{(y)}\|\le M\}$ at $z=E+i\eta$. Then
$$\sum_{y\ne0}\mathbb E\big[|b_y|\,1_{\mathcal E_y}1(2\eta M\le|b_y|\le\delta)\big]\le 40M^2 .$$

*Proof.* The event $\mathcal E_y'=\mathcal E_y\cap\{2\eta M\le|b_y|\le\delta\}$ does not depend on $V_y$. Let $J_y$ be the set of $v$ with $\frac12|b_y|\le|v-\mathrm{Re}\,c_y|\le|b_y|$. On $\mathcal E_y'$ it lies in $[-1,1]$ and has length $|b_y|$, so
$\mathbb P(V_y\in J_y\,|\,V_x,x\ne y)=|b_y|/2$. On $\mathcal E'_y\cap\{V_y\in J_y\}$ we have $\mathrm{Im}\,c_y=\eta W_y\le\frac12|b_y|$. So $|u(y)|=|b_y|/|V_y-c_y|$ lies in $[(5/4)^{-1/2},2]$, and
$\|u\|\le\|u^{(y)}\|+|u(y)|\sqrt{W_y}\le M+2\sqrt M\le3M$. The number of $y$ with $|u(y)|^2\ge4/5$ is at most $\frac54\|u\|^2$. So
$\frac12\sum_y\mathbb E[|b_y|1_{\mathcal E_y'}]\le\mathbb E\big[\#\{y:|u(y)|^2\ge4/5\}1(\|u\|\le3M)\big]\le\frac{45}4M^2$, and $\frac{45}{2}M^2\le40M^2$. $\square$

## 4. Consequences of pure point spectrum

From here on $H$ has pure point spectrum almost surely.

**Lemma 7.** For almost every $E$, almost surely, $\sup_{\eta>0}\|G_{E+i\eta}\delta_0\|<\infty$ and $\sup_{\eta>0}W_0(E+i\eta)<\infty$, and
$c_0(E+i\eta)$ has a finite real limit $c_0(E+i0)$ as $\eta\to0$.

*Proof.* Fix $(V_x)_{x\ne0}$ outside a null set. Let $H_v$ be $H$ with $V_0=v$ and $\mu_v$ the spectral measure of $H_v$ for $\delta_0$. For almost every $v\in[-1,1]$, $H_v$ has pure point spectrum. Let
$g(z)=\langle\delta_0,(H_0-z)^{-1}\delta_0\rangle$ and $S(E)=\sup_\eta\|(H_0-E-i\eta)^{-1}\delta_0\|^2=\int d\mu_0(t)/(t-E)^2$. Let $N=\{E:S(E)=\infty\}$.
(i) No $E\in N$ is an atom of $\mu_v$ with $v\ne0$. Indeed, let $H_v\psi=E\psi$ with $\psi(0)\ne0$. Then $(H_0-E)\psi=-v\psi(0)\delta_0$. So $\delta_0=(H_0-E)\phi$ with $\phi\in\ell^2$, and
$\int d\mu_0/(t-E)^2=\int_{t\ne E}d\mu_\phi(t)<\infty$. Here $\mu_0=(t-E)^2\mu_\phi$ has no atom at $E$. This contradicts $E\in N$.
(ii) Hence $\mu_v(N)=0$ for almost every $v\in[-1,1]$, because $\mu_v$ is purely atomic.
(iii) Spectral averaging: for Borel $B$, $\int_{-1}^1\mu_v(B)dv=\int_B\rho(E)dE$ for some density $\rho$, and we need $\rho>0$ almost everywhere on a suitable part of $N$. The Poisson integral of $\int_{-1}^1\mu_vdv$ at $E+i\eta$ is
$\frac1\pi\int_{-1}^1\mathrm{Im}\frac1{v+1/g(z)}dv$. This is at most 1, so the averaged measure is absolutely continuous, and $\rho(E)$ is the limit of this expression as $\eta\to0$, for almost every $E$. For almost every $E$ the limit $g(E+i0)$ exists, finite and nonzero.
Put $a=-1/g(E+i0)$. If $\mathrm{Im}\,a>0$ then $\rho(E)>0$. If $a$ is real and $|a|<1$ then $\rho(E)=1$.
So $|N\cap\{\mathrm{Im}\,a>0\text{ or }|a|<1\}|=0$.
(iv) It remains to treat real $a$ with $|a|\ge1$. $|a|=1$ holds only on a null set of $E$, because $-1/g\mp1$ is a non-constant Herglotz function. Let $D$ be the set of $E\in N$ with $a$ real and $|a|>1$. Suppose that, with positive
probability, $|D|>0$. This part is handled in Lemma 8 by changing the potential at a second site. $\square$ (completed by Lemma 8)
EOF
date -u

description:
Write first half of the proof
````

### TOOL RESULT  2026-12-24T00:28:09

````
Thu Dec 24 00:28:09 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:29:22

````
command:
cd /WORK/PC-9005754/out; python3 -I - "$PWD/proof.md" <<'PY'
import sys
p=sys.argv[1]; s=open(p).read()
s=s[:s.index("## 4. Consequences")]
s=s.replace(r"\ge c'(\log R)^{2c}-C'",r"\ge c'(\log R)^{c}-C'")
s+=r'''## 4. Consequences of pure point spectrum

From here on $H$ has pure point spectrum almost surely.

**Lemma 7.** For almost every $E$ the following holds almost surely. The limit $a=c_0(E+i0)$ exists, is real and $|a|\ne1$. If $|a|<1$, then $\sup_{\eta>0}W_0(E+i\eta)<\infty$ and
$\sup_{\eta>0}\|G_{E+i\eta}\delta_0\|<\infty$.

*Proof.* By Fubini's theorem we may fix $(V_x)_{x\ne0}$ outside a null set and prove the claim for almost every $E$ and almost every $V_0$. Let $H_v$ be $H$ with $V_0=v$ and $\mu_v$ its spectral measure for $\delta_0$. For almost
every $v\in[-1,1]$, $\mu_v$ is purely atomic. Let $g(z)=\langle\delta_0,(H_0-z)^{-1}\delta_0\rangle$. By Lemma 5, $c_0(z)=-1/g(z)$, and $\langle\delta_0,(H_v-z)^{-1}\delta_0\rangle=1/(v-c_0(z))$.
$c_0$ is analytic with $\mathrm{Im}\,c_0>0$. So for almost every $E$ the limits $g(E+i0)$ and $a=c_0(E+i0)$ exist, are finite, and differ from $0$ and from $\pm1$ respectively. (A function with positive imaginary part
has finite and nonzero boundary values almost everywhere. Apply this to $g$ and to $c_0\mp1$.)
Let $S(E)=\sup_{\eta>0}\|(H_0-E-i\eta)^{-1}\delta_0\|^2=\int d\mu_0(t)/(t-E)^2$ and $N=\{E:S(E)=\infty\}$.

(i) No $E\in N$ is an atom of $\mu_v$ for $v\ne0$. Let $H_v\psi=E\psi$ with $\psi(0)\neq0$. Then $(H_0-E)\psi=-v\psi(0)\delta_0$. So $\delta_0=(H_0-E)\phi$ with $\phi\in\ell^2$, and
$d\mu_0(t)=(t-E)^2d\mu_\phi(t)$, where $\mu_\phi$ is the spectral measure of $\phi$ for $H_0$. In particular $\mu_0(\{E\})=0$ and $S(E)\le\|\phi\|^2<\infty$. So $E\notin N$.

(ii) So $\mu_v(N)=0$ for almost every $v\in[-1,1]$, and $\bar\mu(N)=0$ for $\bar\mu=\int_{-1}^1\mu_vdv$.

(iii) The Poisson integral of $\bar\mu$ at $E+i\eta$ is $\frac1\pi\int_{-1}^1\mathrm{Im}\frac{1}{v-c_0(E+i\eta)}dv\le1$. So $\bar\mu$ is absolutely continuous, and its density is almost everywhere the limit as $\eta\to0$. The limit is positive
if $\mathrm{Im}\,a>0$, and it equals 1 if $a$ is real with $|a|<1$. By (ii), almost every $E$ with $\mathrm{Im}\,a>0$ or $|a|<1$ satisfies $S(E)<\infty$.

(iv) If $S(E)<\infty$ then $\mathrm{Im}\,g(E+i\eta)\le\eta S(E)\to0$. So $g(E+i0)$ and $a$ are real. Hence $\mathrm{Im}\,a>0$ happens only on a null set of $E$.
Let $a$ be real with $|a|<1$ and $S(E)<\infty$. By Lemma 5, $W_0$ does not depend on $V_0$. So $W_0(E+i\eta)=\|(H_0-E-i\eta)^{-1}\delta_0\|^2/|g(E+i\eta)|^2$ stays bounded as $\eta\to0$, and by monotonicity its supremum is finite.
Finally $\|G_{E+i\eta}\delta_0\|^2=W_0/|V_0-c_0(E+i\eta)|^2$ has a finite limit if $V_0\ne a$, which holds for almost every $V_0$. By monotonicity the supremum over $\eta$ is this limit. $\square$

Let $J=[-h-1,h+1]$ and $|J|=2h+2$.

**Lemma 8.** $\int_J\mathbb P(|c_0(E+i0)|<1)\,dE\ge2$.

*Proof.* $\int_{\mathbb R}\mathbb E\,\mathrm{Im}\,G_{E+i\eta}(0,0)dE=\pi$. The part outside $J$ is at most $\int_{|E|>h+1}\eta(|E|-h)^{-2}dE=2\eta$. With $c_0(E+i\eta)=\alpha+i\beta$, $\beta>0$, averaging over $V_0$ alone gives
$\frac12\int_{-1}^1\frac{\beta\,dv}{(v-\alpha)^2+\beta^2}\le\frac\pi2$. By Lemma 7, for almost every $E$, almost surely $\beta\to0$ and $\alpha\to a$ with $|a|\neq1$. Then this average tends to $\frac\pi2$ if $|a|<1$ and to $0$ if $|a|>1$.
Dominated convergence on $J$ gives $\pi=\frac\pi2\int_J\mathbb P(|a|<1)dE$. $\square$

For $M\ge1$, $0<\delta<1$ and $0<\eta_0\le1$ let $g_y(E)$ be the event
$$\sup_{\eta>0}W_y(E+i\eta)\le M,\quad \sup_{\eta>0}\|G_{E+i\eta}\delta_y\|\le M/2,\quad \sup_{0<\eta\le\eta_0}|\mathrm{Re}\,c_y(E+i\eta)|\le1-\delta .$$
By Lemmas 7 and 8 and monotone convergence we can fix $M,\delta,\eta_0$, depending only on $\lambda$, with $\int_J\mathbb P(g_0(E))dE\ge1$. By the Cauchy-Schwarz inequality
$$2\kappa:=\int_J\mathbb P(g_0(E))^2dE\ge1/|J|>0 .$$

**Lemma 9.** $\int_J\mathrm{Av}_y\,\mathbb P(g_0(E)\cap g_y(E))\,dE\to2\kappa$ as $R=2^k\to\infty$.

*Proof.* $g_y(E)$ is the translate of $g_0(E)$ by $y$, and $A_R$ is the set of lattice points of a box whose three sides tend to infinity. By von Neumann's mean ergodic theorem (the convergence is uniform in the position of the box, since a
translation is an isometry of $L^2$) and the ergodicity of the i.i.d. field, $\mathrm{Av}_y1_{g_y(E)}\to\mathbb P(g_0(E))$ in $L^2(\mathbb P)$. Multiply by $1_{g_0(E)}$, take expectations, and use dominated convergence in $E$. $\square$

## 5. The Green function is small at many pairs

Fix $K$ and $\eta=2^{-4K}\le\eta_0$. All quantities are at $z=E+i\eta$, with $E\in J$. The sets $A_{2^k}$ are disjoint for different $k$, because $2^k\le y_1\le\frac54 2^k$. Let
$$\beta_k=\int_J\sum_{y\in A_{2^k}}\mathbb E\big[|b_y|1_{\mathcal E_y}1(2\eta M\le|b_y|\le\delta)\big]dE .$$
Lemma 6 gives $\sum_k\beta_k\le40M^2|J|$. Let $B_K=\{k\le K:\beta_k>K^{-3/4}\}$. Then $|B_K|\le40M^2|J|K^{3/4}$.

**Lemma 10.** There are $k_0,K_0$ such that for $K\ge K_0$ and $k\in\{k_0,\dots,K\}\setminus B_K$, with $R=2^k$,
$$\int_J\mathrm{Av}_y\,\mathbb P\big(R^3|G_{E+i\eta}(0,y)|\le K^{-1/4}\big)dE\ge\kappa .$$

*Proof.* Work on $g_0(E)\cap g_y(E)$ and recall $u=G(0,\cdot)$, $\|u\|\le M/2$. We remove four exceptional events.

1. $|u(y)|>\sqrt M/2$. The number of such $y$ is at most $(M/2)^2\cdot4/M=M$. So the average over $A_R$ of its probability is at most $4MR^{-3}$. Outside it, $\|u^{(y)}\|\le\|u\|+|u(y)|\sqrt{W_y}\le M$, and $\mathcal E_y$ holds.
2. $|b_y|>\delta$. We may take $\eta M\le1$. Then $|V_y-c_y|\le1+1+\eta M\le3$, and $|b_y|\le3|u(y)|$. The number of $y$ with $|u(y)|>\delta/3$ is at most $9M^2/(4\delta^2)$. The averaged probability is at most $9M^2\delta^{-2}R^{-3}$.
3. $\mathcal E_y$ holds and $K^{-1/2}R^{-3}<|b_y|\le\delta$. For large $K$, $2\eta M=2M2^{-4K}\le K^{-1/2}2^{-3K}\le K^{-1/2}R^{-3}$. By Markov's inequality the average over $y$ and the integral over $J$ of its probability is at most
$\frac4{R^3}K^{1/2}R^3\beta_k\le4K^{-1/4}$.
4. $|V_y-\mathrm{Re}\,c_y|<K^{-1/4}$. As $c_y$ does not depend on $V_y$, the probability is at most $K^{-1/4}$.

Outside these events $R^3|G(0,y)|=R^3|b_y|/|V_y-c_y|\le K^{-1/2}K^{1/4}=K^{-1/4}$. So the left side of the lemma is at least $\int_J\mathrm{Av}_y\mathbb P(g_0\cap g_y)dE-|J|(4M+9M^2\delta^{-2})R^{-3}-(4+|J|)K^{-1/4}$. Use Lemma 9. $\square$

## 6. Proof of Theorem 1

Choose $Y\ge\max(Y_0,h+1)$ with $C_4/Y^2\le\kappa/(4\pi Y)$. Let $k,K$ be as in Lemma 10 and $y\in A_R$. The function $F_y(z)=R^3G_z(0,y)$ is analytic, and bounded for $\mathrm{Im}z\ge\eta$. So $\log|F_y|$ is subharmonic and bounded above there, and
$$\log|F_y(i(Y+\eta))|\le\int\log|F_y(E+i\eta)|\,P_Y(E)\,dE. \tag{1}$$
Let $\mathcal A_y$ be the event $|F_y(i(Y+\eta))|\ge|\lambda|/(96Y^2)$ and $\mathcal S_y=\{E\in J:|F_y(E+i\eta)|\le K^{-1/4}\}$. On $\mathcal A_y$, (1) gives
$$\log\frac{|\lambda|}{96Y^2}\le-\frac{\log K}4\int_{\mathcal S_y}P_Y\,dE+\int\log^+|F_y(E+i\eta)|\,P_Y\,dE. \tag{2}$$
$P_Y\ge\frac1{2\pi Y}$ on $J$, since $|E|\le h+1\le Y$. By Lemma 10, $\mathrm{Av}_y\mathbb E\int_{\mathcal S_y}P_Y\ge\kappa/(2\pi Y)$. By Lemma 4 and $\int P_Y=1$ the part of this from the complement of $\mathcal A_y$ is at most $C_4/Y^2\le\kappa/(4\pi Y)$.
Multiply (2) by $1_{\mathcal A_y}$, take expectations and average:
$$\mathrm{Av}_y\mathbb E\int\log^+|F_y(E+i\eta)|P_Y\,dE\ge\frac{\kappa}{16\pi Y}\log K-\Big|\log\frac{|\lambda|}{96Y^2}\Big| .$$
This is Theorem 1 with $c=\kappa/(16\pi Y)$. $\square$

## 7. Proofs of the corollaries

**Corollary 2.** $s\log^+X\le\log(1+X^s)$ for $X\ge0$. Jensen's inequality for the probability measure given by $\mathrm{Av}_y$, $\mathbb P$ and $P_Y dE$ yields $s(c\log K-C)\le\log(1+\mathrm{Av}_y\mathbb E\int|F_y|^sP_Y)$. $\square$

**Corollary 3.** Let $\mu\ge0$ be a finite nonzero measure and $F(z)=\int d\mu(t)/(t-z)$. Then $F/i$ has positive real part, and the principal root $q=(F/i)^{1/2}$ satisfies $|q|\le\sqrt2\,\mathrm{Re}\,q$. $\mathrm{Re}\,q$ is harmonic and bounded for $\mathrm{Im}z\ge\eta$. So
$\int|F(E+i\eta)|^{1/2}P_YdE\le\sqrt2\,|F(i(Y+\eta))|^{1/2}\le\sqrt2(\mu(\mathbb R)/Y)^{1/2}$. $\mu_{0y}$ is a real signed measure. Its positive and negative parts together give
$\int|G_{E+i\eta}(0,y)|^{1/2}P_YdE\le2\sqrt2\,(|\mu_{0y}|(\mathbb R)/Y)^{1/2}$. With Corollary 2 for $s=1/2$, $Y\ge1$ and the Cauchy-Schwarz inequality,
$$e^{-C/2}K^{c/2}-1\le2\sqrt2\,\Big(\mathrm{Av}_y\,R^3\,\mathbb E|\mu_{0y}|(\mathbb R)\Big)^{1/2}.$$
Square this for $K$ large, and use $K\ge k=\log_2R$. For the density, take $K=2^j$ and $k\in(K/2,K]\setminus B_K$ for all large $j$. The omitted integers have density zero, because $|B_K|=O(K^{3/4})$. $\square$

**Corollary 4.** Suppose that $H$ does not almost surely fail to have pure point spectrum. The event of pure point spectrum is invariant under translations. So it has probability 1, and Corollary 3 applies. It says that
$\mathrm{Av}_yR^3\mathbb E|\mu_{0y}|(\mathbb R)\to\infty$ along a set of $k$ of density one. This contradicts a bound $\mathrm{Av}_yR^3\mathbb E|\mu_{0y}|(\mathbb R)\le C$ on a set of positive upper density. The pointwise bound implies the averaged one, because $|y|\ge R$ on $A_R$. $\square$

## 8. What stays open

The question asks for the spectral type for small $\lambda$. Theorem 1 does not decide it. By Corollary 4 the negative answer would follow from an upper bound of order $|y|^{-3}$ on the averaged correlator for a sequence $\lambda_k\to0$. We did not prove such a bound.
A pure point phase whose correlator exceeds $|y|^{-3}$ by a power of $\log|y|$ is not excluded.
'''
open(p,'w').write(s)
PY
grep -c . proof.md; grep -n ";" proof.md | head

description:
Rewrite the second half of the proof with the gap closed
````

### TOOL RESULT  2026-12-24T00:29:22

````
135
````

### TOOL CALL Bash  2026-12-24T00:30:28

````
command:
cd /WORK/PC-9005754/out; cat > verify.py <<'EOF'
"""Checks for 'Pure point spectrum at the marginal exponent forces anomalous decay'.
Run: python3 -I verify.py     Needs numpy. Exact integer/Fraction arithmetic where stated.
The theorem itself is proved in proof.md. This program tests the lemmas the proof rests on."""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(20261224)
ok = {}
def claim(n, good, text):
    ok[n] = bool(good); print(f"CLAIM {n}: {'PASS' if good else 'FAIL'}  {text}", flush=True)

# ---------- kernel
def kernel(D, r=3):
    n2 = (D**2).sum(0).astype(float); n2[n2 == 0] = np.inf
    return (1 - 3*D[2]**2/n2)/n2**(r/2)
def box(R):
    return [(a, b, c) for a in range(R, 5*R//4+1) for b in range(-R, R+1) for c in range(-(R//3), R//3+1)]

# CLAIM 1 (Lemma 1, exact integers): size of A_R, R<=|y|<=2R, K(y)>=1/(12 R^3), zero sums on spheres, |K|<=2|n|^-3
good = True
for R in (4, 8, 16, 32):
    A = box(R); good &= 4*len(A) >= R**3
    for y in A:
        n2 = sum(t*t for t in y); p = n2-3*y[2]**2
        good &= R*R <= n2 <= 4*R*R and p > 0 and (12*R**3*p)**2 >= n2**5
S = {}
for n in itertools.product(range(-12, 13), repeat=3):
    n2 = sum(t*t for t in n)
    if 0 < n2 <= 144:
        S[n2] = S.get(n2, 0)+n2-3*n[2]**2; good &= abs(n2-3*n[2]**2) <= 2*n2
good &= all(v == 0 for v in S.values())
# negative control: an anisotropic change of the coefficient 3 destroys the zero sums
bad = sum(1-2*n[2]**2 for n in itertools.product(range(-1, 2), repeat=3) if sum(t*t for t in n) == 1)
claim(1, good and bad != 0, "kernel lower bound and size of A_R (R=4..32), zero sums on spheres (exact), control rejected")

# ---------- CLAIM 2 (Lemma 5): one-site identities in exact complex rational arithmetic
class C:
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): return C(s.a+o.a, s.b+o.b)
    def __sub__(s, o): return C(s.a-o.a, s.b-o.b)
    def __mul__(s, o): return C(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    def inv(s): d = s.a**2+s.b**2; return C(s.a/d, -s.b/d)
    def n2(s): return s.a**2+s.b**2
    def __eq__(s, o): return s.a == o.a and s.b == o.b
def inverse(M):
    n = len(M); A = [r[:]+[C(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        p = next(r for r in range(i, n) if A[r][i].n2() != 0); A[i], A[p] = A[p], A[i]
        q = A[i][i].inv(); A[i] = [x*q for x in A[i]]
        for r in range(n):
            if r != i and A[r][i].n2() != 0:
                f = A[r][i]; A[r] = [x-f*y for x, y in zip(A[r], A[i])]
    return [r[n:] for r in A]
def one_site(T, V, E, eta, y):
    n = len(V); G = inverse([[C(T[i][j]+(V[i]-E if i == j else 0), -eta if i == j else 0) for j in range(n)] for i in range(n)])
    gi = G[y][y].inv(); w = [G[y][j]*gi for j in range(n)]; c = C(V[y])-gi
    uy = [G[0][j]-G[0][y]*w[j] for j in range(n)]
    return c, w, sum((t.n2() for t in w), Fr(0)), G[0][y]*gi, uy, G
good = True; control = False
for t in range(12):
    n = 6; q = lambda: Fr(int(rng.integers(-60, 61)), 60)
    T = [[Fr(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i): T[i][j] = T[j][i] = q()/2
    V = [q() for _ in range(n)]; E = q(); eta = Fr(1, int(rng.integers(5, 200))); y = int(rng.integers(1, n))
    r1 = one_site(T, V, E, eta, y); V2 = V[:]; V2[y] = V[y]+Fr(3, 7); r2 = one_site(T, V2, E, eta, y)
    good &= r1[0] == r2[0] and r1[2] == r2[2] and r1[3] == r2[3] and all(a == b for a, b in zip(r1[1]+r1[4], r2[1]+r2[4]))
    good &= r1[0].b == eta*r1[2] and r1[5][0][y]*(C(V[y])-r1[0]) == r1[3]
    good &= one_site(T, V, E, eta/3, y)[2] >= r1[2]
    control |= not (r1[5][0][y] == r2[5][0][y])       # u(y) itself must change
claim(2, good and control, "c_y, w, W_y, b_y, u^(y) do not depend on V_y, Im c_y = eta W_y, W_y monotone (exact), u(y) itself does")

# ---------- CLAIM 3 (Lemma 6): resonance window and the counting bound, dipolar boxes
def dip(L, lam):
    g = np.arange(L); X = np.array(np.meshgrid(g, g, g, indexing='ij')).reshape(3, -1)
    return X, lam*kernel(X[:, :, None]-X[:, None, :])
def sites(H, V, z, o):
    G = np.linalg.inv(H+np.diag(V)-z*np.eye(len(V))); d = np.diag(G)
    W = (abs(G)**2).sum(1)/abs(d)**2; b = G[o]/d; u = G[o]
    nu = np.sqrt(np.maximum((abs(u)**2).sum()-2*np.real(np.conj(u)*b*0+np.conj(b)*([email redacted]()).conj()*0), 0))
    U = u[None, :]-b[:, None]*G                        # rows u^(y), since w = G(y,.)/G(y,y)
    return G, V-1/d, W, b, np.sqrt((abs(U)**2).sum(1))
X, H = dip(7, 0.3); N = X.shape[1]; o = N//2; M, dl, eta = 4.0, 0.1, 1e-5
tested = 0; good = True; tot = []
for t in range(12):
    V = rng.uniform(-1, 1, N); E = rng.uniform(-.8, .8)
    G, c, W, b, nu = sites(H, V, E+1j*eta, o)
    ev = (W <= M) & (abs(c.real) <= 1-dl) & (nu <= M) & (abs(b) >= 2*eta*M) & (abs(b) <= dl); ev[o] = False
    tot.append(abs(b[ev]).sum())
    for y in rng.permutation(np.where(ev)[0])[:6]:
        V2 = V.copy(); V2[y] = c[y].real+rng.choice([-1, 1])*abs(b[y])*rng.uniform(.5, 1)
        u = np.linalg.solve(H+np.diag(V2)-(E+1j*eta)*np.eye(N), np.eye(N)[o])
        good &= abs(V2[y]) <= 1 and .8-1e-6 <= abs(u[y])**2 <= 4+1e-6 and np.linalg.norm(u) <= 3*M+1e-6; tested += 1
V2 = V.copy(); V2[y] = c[y].real+(20*abs(b[y])); u = np.linalg.solve(H+np.diag(V2)-(E+1j*eta)*np.eye(N), np.eye(N)[o])
ctrl = abs(u[y])**2 < .8                               # outside the window there is no resonance
claim(3, good and tested >= 30 and np.mean(tot) <= 40*M*M and ctrl,
      f"{tested} resampled resonances have 4/5<=|u(y)|^2<=4 and ||u||<=3M, mean sum {np.mean(tot):.2f} <= {40*M*M:.0f}, control outside window rejected")

# ---------- CLAIM 4 (Lemmas 2-4): size of the remainder high above the axis, boxes of side 48 by FFT
def top(r, lam, Y, L=48, reps=6):
    g = np.fft.fftfreq(2*L, 1/(2*L)).astype(int); D = np.array(np.meshgrid(g, g, g, indexing='ij'))
    k = kernel(D, r); k[abs(D).max(0) >= L] = 0; kh = np.fft.rfftn(k)
    T = lambda u: np.fft.irfftn(np.fft.rfftn(u, (2*L,)*3)*kh, (2*L,)*3)[:L, :L, :L]
    out = {R: [[], []] for R in (4, 8, 16)}; o = (L//2-10, L//2, L//2)
    for _ in range(reps):
        V = rng.uniform(-1, 1, (L,)*3); v = np.zeros((L,)*3); v[o] = 1; G = np.zeros((L,)*3, complex); z = 1j*Y
        for n in range(40): G -= v*z**(-n-1); v = V*v+lam*T(v)
        for R in out:
            A = np.array(box(R)).T; g0 = G[o[0]+A[0], o[1]+A[1], o[2]+A[2]]; m = -lam*kernel(A, r)/z**2
            out[R][0].append(np.mean(abs(R**3*(g0-m))**2)*Y**6); out[R][1].append(np.mean(R**3*abs(g0) >= lam/(96*Y*Y)))
    return {R: (np.mean(a), np.mean(b)) for R, (a, b) in out.items()}
lam, Y = 1.0, 30.0
a = top(3, lam, Y); b4 = top(6, lam, Y, reps=2)
rem = [a[R][0] for R in (4, 8, 16)]
good = max(rem) <= 4*rem[0] and all(a[R][1] >= .99 for R in a)
ctrl = b4[16][1] < .5                                  # for r=6 the rescaled Green function is too small at R=16
claim(4, good and ctrl, "Y^6 Av R^6|remainder|^2 at R=4,8,16: "+", ".join(f"{x:.1f}" for x in rem)+
      f", lower bound holds for {min(a[R][1] for R in a):.3f} of pairs, control r=6 rejected ({b4[16][1]:.2f})")

# ---------- CLAIM 5 (Section 6 and Corollary 3): Poisson inequality (1) and the square-root bound
def poisson(f, Y, n=400000):
    ph = (np.arange(n)+.5)/n*math.pi-math.pi/2; E = Y*np.tan(ph); s = 0.
    return np.mean(f(E))
X, H = dip(4, .5); N = X.shape[1]; good = True; gap = []
for t in range(6):
    V = rng.uniform(-1, 1, N); e, P = np.linalg.eigh(H+np.diag(V)); i, j = rng.choice(N, 2, replace=False)
    wt = P[i]*P[j]; eta = .02; Y = 3.
    F = lambda E: sum(w/(x-E-1j*eta) for w, x in zip(wt, e))
    lhs = math.log(abs((wt/(e-1j*(Y+eta))).sum())); rhs = poisson(lambda E: np.log(abs(F(E))), Y)
    gap.append(rhs-lhs); good &= rhs >= lhs-1e-3
    good &= poisson(lambda E: abs(F(E))**.5, Y) <= 2*math.sqrt(2)*math.sqrt(abs(wt).sum()/Y)*(1+1e-6)
# control: a function with a pole in the upper half-plane violates (1)
h = lambda z: 1/(z-1j)
ctrl = poisson(lambda E: np.log(abs(h(E))), 1.5) < math.log(abs(h(1.5j)))-1e-3
claim(5, good and ctrl, f"log|F(i(Y+eta))| <= Poisson mean (gaps {min(gap):.3f} to {max(gap):.3f}) and square-root bound, control with a pole rejected")

if all(ok.values()): print("ALL CLAIMS PASS"); sys.exit(0)
print("SOME CLAIM FAILED"); sys.exit(1)
EOF
PY=python3; python3 -I -c 'import numpy' 2>/dev/null || PY=/TOOLS/python3; echo $PY
time OMP_NUM_THREADS=1 $PY -I verify.py > check_output.txt 2>&1; echo exit $?; tail -20 check_output.txt

description:
Write and run the independent checker

timeout:
600000
````

### TOOL CALL Bash  2026-12-24T00:30:30

````
command:
P=/TOOLS/read_paper.py; for i in 1412.3681 2612.05335; do python3 -I $P $i | head -30 | cut -c1-300; done; python3 -I $P 2612.05335 --lines 100-143 | cut -c1-900; cat /WORK/PC-9005754/out/sources.md

description:
Open the two key papers and the current sources list
````

### TOOL CALL WebSearch  2026-12-24T00:30:31

````
query:
Anderson model long-range hopping critical decay |x|^{-d} eigenfunction correlator lower bound pure point spectrum resonances absence of localization rigorous 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-24T00:30:31

````
query:
subharmonicity Green function upper bound fractional moments implies continuous spectrum random Schrödinger operator dipolar hopping github.io OR Zenodo

mode:
standard
````

### TOOL RESULT  2026-12-24T00:30:35

````
python3

real	0m6.430s
user	0m6.147s
sys	0m0.180s
exit 1
CLAIM 1: PASS  kernel lower bound and size of A_R (R=4..32), zero sums on spheres (exact), control rejected
CLAIM 2: PASS  c_y, w, W_y, b_y, u^(y) do not depend on V_y, Im c_y = eta W_y, W_y monotone (exact), u(y) itself does
CLAIM 3: FAIL  0 resampled resonances have 4/5<=|u(y)|^2<=4 and ||u||<=3M, mean sum 0.00 <= 640, control outside window rejected
/WORK/PC-9005754/out/verify.py:104: DeprecationWarning: `axes` should not be `None` if `s` is not `None` (Deprecated in NumPy 2.0). In a future version of NumPy, this will raise an error and `s[i]` will correspond to the size along the transformed axis specified by `axes[i]`. To retain current behaviour, pass a sequence [0, ..., k-1] to `axes` for an array of dimension k.
  T = lambda u: np.fft.irfftn(np.fft.rfftn(u, (2*L,)*3)*kh, (2*L,)*3)[:L, :L, :L]
CLAIM 4: PASS  Y^6 Av R^6|remainder|^2 at R=4,8,16: 22.5, 23.6, 17.9, lower bound holds for 1.000 of pairs, control r=6 rejected (0.00)
CLAIM 5: PASS  log|F(i(Y+eta))| <= Poisson mean (gaps 0.242 to 1.051) and square-root bound, control with a pole rejected
SOME CLAIM FAILED
````

### TOOL RESULT  2026-12-24T00:30:35

````
cache file: /PAPERS/1412.3681.txt (1248 lines)
# Boosted Simon-Wolff Spectral Criterion and Resonant Delocalization

arXiv:1412.3681 (fetched 2026-12-23)

## Abstract

Discussed here are criteria for the existence of continuous components in the spectra of operators with random potential. First, the essential condition for the Simon-Wolff criterion is shown to be measurable at infinity. By implication, for the iid case and more generally potentials with the K-prop

Full text source: arxiv html

section headings:
   11: # Boosted Simon-Wolff Spectral Criterion
   21: ###### Abstract
   36: ## 1 Introduction
   84: ## 2 The Simon-Wolff spectral criterion and its boost
   86: ### 2.1 The Simon-Wolff sufficiency condition for continuous spectrum
  105: ###### Proposition 2.1 .
  143: ###### Proposition 2.2 (Simon - Wolff [ 16 , 17 ] ) .
  160: ### 2.2 The boost: a zero-one law
  164: ###### Definition 2.3 .
  177: ###### Theorem 2.4 .
  201: ### 2.3 Measurability at infinity
  231: ###### Lemma 2.5 .
  251: ###### Proof.
  347: ###### Proof of Theorem 2.4 .
  412: ### 2.4 A weak form of spectral dichotomy
  479: ## 3 Resonant delocalization
  489: ###### Definition 3.1 .
  529: ### 3.1 Rare but destabilizing resonances
cache file: /PAPERS/2612.05335.txt (3182 lines)
# Localization for Anderson Models with Power-Law Hopping at Non-Subcritical Decay Exponents

arXiv:2612.05335 (fetched 2026-12-23)

## Abstract

We consider the random operator $(H_{\lambda,\omega}u)(x)=\lambda\sum_{y\in\mathbb{Z}^d}T(x,y)u(y)+V_x(\omega)u(x)$, $x\in\mathbb{Z}^d$, $\lambda>0$, where the random variables $V_x$ are independent and identically distributed with a $\rho$-Hölder continuous law $\mu$, $0<\rho\le1$, and $T$ is a de

Full text source: arxiv html

section headings:
   11: # Localization for Anderson Models with Power-Law Hopping at Non-Subcritical Decay Exponents
   28: ###### Abstract.
   47: ###### Key words and phrases:
   50: ###### 2020 Mathematics Subject Classification
   53: ## 1. Introduction
   97: ### 1.1. Main results
  103: ###### Theorem 1.1 .
  113: ###### Theorem 1.2 .
  129: ###### Remark 1.3 .
  133: ###### Remark 1.4 .
  145: ### 1.2. Main ideas of the proof
  153: ### Organization of the paper
  157: ## 2. Notation, construction, and auxiliary results
  159: ### 2.1. Notation and conventions
  229: ### 2.2. Spectral averaging
  231: ###### Lemma 2.1 .
  254: ### 2.3. Schur complements and scales
  314: ### 2.4. The elimination procedure
  100: 
  101: $\ell^{1}_{\sigma}=\left\{u:\sum_{x}(1+|x|)^{\sigma}|u(x)|<\infty\right\},\qquad\ell^{1}_{\log,\sigma}=\left\{u:\sum_{x}[1+\log(1+|x|)]^{\sigma}|u(x)|<\infty\right\}.$
  102: 
  103: ###### Theorem 1.1 .
  104: 
  105: Let $0<\rho\leq 1$, suppose $r>d/\rho$, and fix $0<\sigma<r-d/\rho$. Assume ( 1.2 ) and
  106: 
  107: (1.4)
  108: 
  109: $S_{\mu}(h)\lesssim h^{\rho}\qquad\text{for sufficiently small }h>0.$
  110: 
  111: Then there exists $\lambda_{0}>0$ such that for every fixed $0<\lambda<\lambda_{0}$, almost surely $H_{\lambda,\omega}$ has pure point spectrum, all its eigenvalues are simple, and every eigenfunction belongs to $\ell^{1}_{\sigma}$.
  112: 
  113: ###### Theorem 1.2 .
  114: 
  115: Let $0<\rho<1$, suppose $r=d/\rho$, and fix $\sigma\geq 0$ and $\beta$ with
  116: 
  117: (1.5)
  118: 
  119: $\beta>3d+2+(2+\sigma)\rho.$
  120: 
  121: Assume ( 1.2 ) and
  122: 
  123: (1.6)
  124: 
  125: $S_{\mu}(h)\lesssim h^{\rho}[\log(1/h)]^{-\beta}\qquad\text{for sufficiently small }h>0.$
  126: 
  127: Then there exists $\lambda_{0}>0$ such that for every fixed $0<\lambda<\lambda_{0}$, almost surely $H_{\lambda,\omega}$ has pure point spectrum, all its eigenvalues are simple, and every eigenfunction belongs to $\ell^{1}_{\log,\sigma}$.
  128: 
  129: ###### Remark 1.3 .
  130: 
  131: Example A.1 gives an absolutely continuous probability measure satisfying ( 1.6 ), but not ( 1.4 ) with any exponent $\rho^{\prime}>\rho$. Thus, at $r=d
[... 2372 more characters cut ...]
````

### TOOL RESULT  2026-12-24T00:30:40

````
Web search results for query: "subharmonicity Green function upper bound fractional moments implies continuous spectrum random Schrödinger operator dipolar hopping github.io OR Zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0309018"},{"title":"Moment Analysis for Localization in Random Schrödinger Operators","url":"https://ar5iv.labs.arxiv.org/html/math-ph/0308023"},{"title":"Localization via fractional moments for models on \\mathbb{Z} with single-site potentials of finite support","url":"https://ar5iv.arxiv.org/html/0903.0492"},{"title":"Localization for Anderson Models with Power-Law Hopping at Non-Subcritical Decay Exponents","url":"https://arxiv.org/pdf/2612.05335"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/math-ph/0308023"},{"title":"222 2005 Article 463","url":"https://doc.rero.ch/record/319290/files/222_2005_Article_463.pdf"},{"title":"users.math.msu.edu","url":"https://users.math.msu.edu/users/jeffrey/Reprints/CMPV224P219.pdf"},{"title":"Anderson localization for a class of models with a sign-indefinite single-site potential via fractional moment method","url":"https://ar5iv.arxiv.org/html/1011.5648"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1104.2317"},{"title":"Localization in the Disordered Holstein model","url":"https://arxiv.org/pdf/1709.06621"}]

The search didn't turn up any github.io or Zenodo pages, so these are all arXiv, journal, or institutional sources.

- **Dipolar hopping setting:** A 2026 arXiv paper on power-law hopping notes that Disertori, Maturana Escobar, and Rojas-Molina bounded fractional moments of the Green's function for dipolar-hopping models at strong disorder. That bound is stated in terms of a long-range self-avoiding walk two-point function. Disertori, Maturana Escobar, and Rojas-Molina [DMERM24, Theorem 1] bounded fractional moments of the Green's function for this model at strong disorder in terms of the two-point function of a long-range self-avoiding walk.
- **Fractional moment method:** The foundational Aizenman–Elgart–Naboko–Schenker–Stolz paper (Inventiones 2006) treats the continuum case. Its key point is that these are derived through the analysis of fractional moments of the resolvent, which are finite due to the resonance-diffusing effects of the disorder.
- **From moments to spectrum:** Lattice results in the same line show that the exponential decay of the fractional moments of the Green function within the appropriate energy ranges is the core condition, with known implications including spectral localization. A 1D paper also states that the fractional moment approach yields that in a certain interval there is no continuous spectrum and all eigenfunctions decay exponentially almost surely.
- **Subharmonicity:** Subharmonicity of matrix-valued functions appears in Bourgain's treatment of sign-changing single-site potentials, where Bourgain uses analyticity and subharmonicity properties of the relevant matrix-functions. I did not find a source directly linking subharmonicity of the Green function to the fractional moment bound in the dipolar setting, so that connection is unverified here.


````

### TOOL RESULT  2026-12-24T00:30:41

````
Web search results for query: "Anderson model long-range hopping critical decay |x|^{-d} eigenfunction correlator lower bound pure point spectrum resonances absence of localization rigorous 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.18341v1"},{"title":"34h6 sn4p","url":"https://journals.aps.org/prresearch/pdf/10.1103/34h6-sn4p"},{"title":"Export citation","url":"https://journals.aps.org/prb/abstract/10.1103/g6rc-mxq2"},{"title":"Criticality without self-similarity: a 2D system with random long-range hopping","url":"https://arxiv.org/pdf/1101.2641"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2511.18341"},{"title":"Reuse & Permissions","url":"https://journals.aps.org/prresearch/abstract/10.1103/34h6-sn4p"},{"title":"bnr3 5dcw","url":"https://journals.aps.org/prb/pdf/10.1103/bnr3-5dcw"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2607.03472"},{"title":"Critical properties in long-range hopping Hamiltonians","url":"https://arxiv.org/pdf/cond-mat/0407168"},{"title":"Non-Lyapunov annealed decay for 1d Anderson eigenfunctions","url":"https://arxiv.org/pdf/2307.07626"}]

The search didn't turn up a rigorous paper proving a critical-decay |x|^{-d} eigenfunction correlator lower bound or a pure point/resonance result for this exact setting. The closest hits are:

- **Rigorous localization for long-range hopping (July 2026):** An arXiv preprint (2607.03472) proves localization near the spectral edge for the Anderson-Bernoulli model with long-range hopping on Z. The authors say it is the first localization result for the long-range Anderson model with pure Bernoulli potentials. I didn't see its correlator bounds, so I can't confirm whether it addresses the critical decay regime.
- **Physics literature on the critical regime:** A 2026 Phys. Rev. B paper (113, 144204) studies Anderson localization on high-dimensional graphs with distance-dependent hopping. It reports that a localized phase disappears beyond a critical hopping range, with a direct delocalized-to-localized transition and no intervening multifractal phase. This is numerical plus renormalized perturbation theory, not a rigorous proof.
- **Scaling argument:** One paper notes that spatial renormalization-group arguments suggest long-range perturbations break down at a threshold tied to the dimension d, with weak ergodicity in an intermediate range of exponents. That is the regime your query's |x|^{-d} decay points to, but it is a heuristic argument.
- **Numerics on 1D models (November 2025):** An arXiv preprint (2511.18341) uses exact diagonalization to map mobility edges and critical states when hopping and disorder correlations both decay as power laws.

For the rigorous critical-decay correlator bound, I'd suggest searching the arXiv math-ph and math.SP listings directly, or checking the references of 2607.03472, since its citations may point to the relevant work.


````

### TOOL CALL Bash  2026-12-24T00:30:54

````
command:
cd /WORK/PC-9005754/out; python3 -I - "$PWD/verify.py" <<'PY'
import sys
p=sys.argv[1]; s=open(p).read()
a=s.index("    nu = np.sqrt("); b=s.index("    U = u[None"); s=s[:a]+s[b:]
s=s.replace("X, H = dip(7, 0.3); N = X.shape[1]; o = N//2; M, dl, eta = 4.0, 0.1, 1e-5","X, H = dip(7, 0.03); N = X.shape[1]; o = N//2; M, dl, eta = 8.0, 0.1, 1e-6")
s=s.replace("for t in range(12):\n    V = rng.uniform(-1, 1, N); E","for t in range(30):\n    V = rng.uniform(-1, 1, N); E")
s=s.replace("V2 = V.copy(); V2[y] = c[y].real+(20*abs(b[y])); u =","V2 = V.copy(); V2[y] = c[y].real+20*abs(b[y]); u =")
s=s.replace("(2*L,)*3)*kh, (2*L,)*3)","(2*L,)*3, axes=(0, 1, 2))*kh, (2*L,)*3, axes=(0, 1, 2))")
open(p,'w').write(s)
PY
OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt
P=/TOOLS/read_paper.py
python3 -I $P 2612.05335 --grep Disertori | cut -c1-900 | head -20
python3 -I $P 1412.3681 --lines 479-528 | cut -c1-700 | head -40
python3 -I -c 'import sys,numpy;print(sys.version.split()[0],numpy.__version__)'

description:
Fix the claim 3 test, rerun the checker, look up the related paper

timeout:
600000
````

### TOOL CALL WebSearch  2026-12-24T00:30:54

````
query:
Disertori Maturana Escobar Rojas-Molina decay of the Green's function fractional Anderson model connection to long-range self-avoiding random walks arXiv

mode:
standard
````

### TOOL RESULT  2026-12-24T00:31:01

````
exit 0
CLAIM 1: PASS  kernel lower bound and size of A_R (R=4..32), zero sums on spheres (exact), control rejected
CLAIM 2: PASS  c_y, w, W_y, b_y, u^(y) do not depend on V_y, Im c_y = eta W_y, W_y monotone (exact), u(y) itself does
CLAIM 3: PASS  142 resampled resonances have 4/5<=|u(y)|^2<=4 and ||u||<=3M, mean sum 0.83 <= 2560, control outside window rejected
CLAIM 4: PASS  Y^6 Av R^6|remainder|^2 at R=4,8,16: 21.1, 22.5, 17.0, lower bound holds for 1.000 of pairs, control r=6 rejected (0.00)
CLAIM 5: PASS  log|F(i(Y+eta))| <= Poisson mean (gaps 0.153 to 2.325) and square-root bound, control with a pole rejected
ALL CLAIMS PASS
   82: The operator ( 1.1 ) includes the usual finite-range Anderson model and the fractional Anderson model. For $T=(-\Delta)^{s}$ with $0<s<1$, the off-diagonal matrix elements decay in magnitude as $|x-y|^{-d-2s}$ [ 6 , Theorem 2.2] , so ( 1.2 ) holds with $r=d+2s$. Disertori, Maturana Escobar, and Roja
 3031: M. Disertori, R. Maturana Escobar, and C. Rojas-Molina (2024)
  479: ## 3 Resonant delocalization
  480: 
  481: Delocalization in the presence of extensive disorder turned to be more elusive than Anderson localization. Challenges remain open at both the level of compelling physical argument and of mathematical existence proofs of spectral regimes with extended states for random Schrödinger operators in finite dimensions.
  482: In particular, the Bloch-Floquet mechanism for the formation of bands of ac spectrum for periodic operators
  483: is unstable with respect to even weak homogeneous disorder. That is drastically demonstrated by the one dimensional example, where at arbitrarily weak disorder the entire spectrum changes to pure point [ 11 , 9 ] .
  484: 
  485: In the following, we build on one of the very few effective arguments for the formation of continuous spectrum through local resonances to have emerged in mathematical works on delocalization.
  486: For simplicity, we focus on operators of the form ( 1.1 ) with independent and identically distributed (iid) potentials, whose single-site distribution is
  487: absolutely continuous with bounded density $\rho$, and assume homogeneity in the following sense.
  488: 
  489: ###### Definition 3.1 .
  490: 
  491: A self-adjoint random operator on a transitive graph $\mathbb{G}$
  492: is said to be homogenous if for each $T$ in a transitive collection of graph homomorphisms of $\mathbb{G}$
  493: the action of $T$ on $\mathbb{G}$ lifts to measure-preserving transformation on $\Omega$
  494: under which $H(T\omega)$ is unitarily equivalent to $H(\omega)$ and satisfies:
  495: 
  496: $\langle\delta_{T(x)},F(H(\omega))\delta_{{T(x)}}\rangle\ \stackrel{{\scriptstyle a.s.}}{{=}}\ \langle\delta_{x},F(H(T\omega))\,\delta_{x}\rangle\,,$
  497: 
  498: (3.1)
  499: 
  500: for all bounded continuous $F:\mathbb{R}\to\mathbb{R}$ and all $x\in\mathbb{G}$.
  501: 
  502: In this set-up, the mean density of states measure, which is generally defined by
  503: $\nu(I):=\mathbb{E}\left[\mu_{\delta_{x}}(I)\rangle\right]$, for Borel $I\subset\mathbb{R}$, does not depend on $x\in\mathbb{G}$,
  504: and is known to be absolutely continuous, with a bounded derivative satisfying
  505: 
  506: $n(E):=\frac{\nu(dE)}{dE}\ \leq\ \|\rho\|_{\infty}\,.$
  507: 
  508: (The function $n(E)$ is referred to as the density of states; the estimate is known as the Wegner bound, and its proof can be based on the spectral averaging principle [ 16 , 17 ] ).
  509: 
  510: By the zero-one law of Theorem 2.4 and the Simon-Wolff criterion, in order to establish the presence of continuous spectrum within an interval $I$ it suffices to prove that for a positive measure set of energies $E\in I$:
  511: 
  512: $\mathbb{P}\left\{\lim_{\eta\downarrow 0}\sum_{x}|G(0,x;E+i\eta;\omega)|^{2}=\infty\right\}\ >\ 0\,.$
  513: 
  514: (3.2)
  515: 
  516: where the sum can also be written as $\langle\delta_{0},(H(\omega)-E]^{2}+\eta^{2})^{-1}\,\delta_{0}\rangle$.
  517: The representat
[... 178 more characters cut ...]
````

### TOOL RESULT  2026-12-24T00:31:06

````
Web search results for query: "Disertori Maturana Escobar Rojas-Molina decay of the Green's function fractional Anderson model connection to long-range self-avoiding random walks arXiv"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2306.02860v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2306.02860v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2306.02860v1"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2306.02860"},{"title":"arxiv.org","url":"https://arxiv.org/html/2306.02860v2"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10145807"},{"title":"bonndoc.ulb.uni-bonn.de","url":"https://bonndoc.ulb.uni-bonn.de/xmlui/handle/20.500.11811/11118"},{"title":"A fractional Anderson model","url":"https://ar5iv.labs.arxiv.org/html/2205.01268"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.01584v1"},{"title":"Localization for Anderson Models with Power-Law Hopping at Non-Subcritical Decay Exponents","url":"https://arxiv.org/pdf/2612.05335"}]

The paper you're looking for is arXiv:2306.02860, "Decay of the Green's function of the fractional Anderson model and connection to long-range SAW" by Margherita Disertori, Roberto Maturana Escobar, and Constanza Rojas-Molina. It was first posted on June 5, 2023 and revised on March 4, 2024, and it was published in J. Stat. Phys. 191:33 (2024).

- **Main result:** The authors link the Green's function of the fractional Anderson model to the two-point function of a self-avoiding walk with long jumps. They adapt a strategy proposed by Schenker in 2015 (We prove a connection between the Green's function of the fractional Anderson model and the two point function of a self-avoiding random walk with long range jumps).
- **Bounds:** The connection lets them use self-avoiding walk results to improve earlier bounds at strong disorder. They also show that decay at strong disorder, for any 0 < α < 1, is arbitrarily close to the decay of the massive resolvent of the fractional Laplacian (abstract, arXiv listing).
- **Context:** The model is known to have pure point spectrum with polynomially decaying eigenfunctions at strong disorder, and the paper's bounds replace the exponential decay of the standard model with a polynomial one (ar5iv version). The authors conjecture that their decay rate is the optimal one obtainable by the Fractional Moment Method.
- **Related work:** Maturana Escobar's Bonn dissertation (2023) contains the same approach (bonndoc.ulb.uni-bonn.de listing). A 2026 paper on power-law hopping cites this work as [DMERM24] (arXiv:2612.05335).

I did not open the full text, so I have not checked the specific theorems or constants.


````

### TOOL CALL Bash  2026-12-24T00:31:50

````
command:
cd /WORK/PC-9005754/out; python3 -I - "$PWD" <<'PY'
import sys,json
d=sys.argv[1]+"/"; p=d+"verify.py"; s=open(p).read()
new='''# CLAIM 6 (Theorem 1 and corollaries): the argument is in proof.md. Here only its constants are recomputed, exactly.
def final_constant(bottom, lost): return Fr(1, 4)*(bottom-lost)      # in units of kappa/(pi Y)
good = final_constant(Fr(1, 2), Fr(1, 4)) == Fr(1, 16)                 # Section 6
good &= 2*Fr(5, 4)*9 <= 40                                             # Lemma 6
good &= Fr(1, 4)/Fr(1, 4) == 1 and 4*Fr(1, 4)*9 == 9                   # Lemma 10, items 1 and 2
good &= Fr(1, 12)/4 == Fr(1, 48) and Fr(1, 48)/2 == Fr(1, 96) and 4*2**2 == 16   # Lemma 4
good &= all(Fr(R, 4)*2*R*Fr(7*R, 12) >= Fr(R**3, 4) and Fr(2*R-1, 3) >= Fr(7*R, 12) for R in (2**k for k in range(2, 40)))
ctrl = final_constant(Fr(1, 2), Fr(1, 2)) == 0                         # losing all of the bottom set would give no theorem
claim(6, good and ctrl, "constants of the final argument recomputed exactly (the theorem itself is proved in proof.md, not by this program)")

'''
s=s.replace("if all(ok.values())",new+"if all(ok.values())"); open(p,'w').write(s)
open(d+"README.md","w").write('''# Partial result on the 3D dipolar Anderson model at the marginal exponent r = d = 3

**The question (pure point spectrum for all small coupling, or not) is not settled here.** What is proved is a constraint on any pure point phase, at every coupling.

## Result

Let H = V + lambda T on l^2(Z^3), V i.i.d. uniform on [-1,1], T the dipolar convolution K(n) = (|n|^2 - 3 n_3^2)/|n|^5, lambda any non-zero real number.
If H has pure point spectrum almost surely, then its eigenfunction correlator E|mu_0y|(R) is not O(|y|^-3). Averaged over explicit boxes A_R at distance R = 2^k, the quantity
R^3 E|mu_0y|(R) is at least c (log R)^c - C for a set of k of density one, with c > 0 depending on lambda. The same holds for fractional moments of the Green function.
Equivalently: an upper bound of order |y|^-3, the size of the hopping itself, forces continuous spectrum. So the negative answer to the question would follow from such an upper bound
for a sequence of couplings tending to 0. That upper bound is not proved here.

## Claims

1. Kernel facts: K >= 1/(12 R^3) on A_R, |A_R| >= R^3/4, zero sums on spheres, T bounded (Lemma 1).
2. One-site identities: c_y, w, W_y, b_y and u^(y) do not depend on V_y, and Im c_y = eta W_y (Lemma 5).
3. Resonance count: the sum over y of E|b_y| on the good event is at most 40 M^2, uniformly in eta (Lemma 6).
4. High above the axis, R^3 |G(0,y)| stays bounded below for most y in A_R, uniformly in R (Lemmas 2 to 4).
5. Poisson inequality for log|G(0,y)| and the square-root bound by the total variation of mu_0y (Section 6, Corollary 3).
6. Theorem 1 and Corollaries 2 to 4: pure point spectrum forces the anomalous lower bounds above, for every non-zero lambda.

All claims are proved in `proof.md`. `verify.py` tests claims 1 to 5 on exact or finite-size instances with negative controls. For claim 6 it only recomputes the constants. A program cannot check an
infinite-volume theorem, so claim 6 rests on the written proof. That proof has been checked only by its author (an AI agent), not by a second reader.

## Reproduce

`python3 -I verify.py` (needs numpy, takes well under one minute). Saved output: `check_output.txt`.

## Relation to earlier work

- Jiang and Shi (arXiv:2612.05335) prove localization for r > d with bounded density and conjecture in Remark 1.4 that it can fail at r = d. They give no result in that direction.
- The closest method is the resonant delocalization criterion of Aizenman and Warzel (arXiv:1412.3681, Theorem 3.2). It takes lower bounds on tunnelling as a hypothesis, together with an upper bound.
  Here the lower bound is not assumed. It comes from subharmonicity of log|G(0,y)| in the energy, and only the upper bound remains as a hypothesis.

## What stays open

- The question itself, for every small lambda.
- The upper bound of order |y|^-3 (or with a small enough power of log|y|) on the averaged correlator or on fractional moments.
- A pure point phase whose correlator exceeds |y|^-3 by a power of log|y| is not excluded.
''')
r={
[setup field],"claim":"partial result",
"title":"Partial: at r=d=3 pure point spectrum forces eigenfunction correlators larger than |y|^-3, for all lambda",
"open_part":"Whether the 3D dipolar Anderson model has pure point spectrum for all small coupling. This does not decide it. It proves a necessary condition for the positive answer and reduces the negative answer to an upper bound.",
"builds_on":"None",
"result":"Let $H=V+\\lambda T$ be the dipolar model of the problem, with any real $\\lambda\\neq0$. If $H$ has pure point spectrum almost surely, then the averaged eigenfunction correlator cannot be of order $|y|^{-3}$. Over explicit boxes $A_R$ at distance $R=2^k$, the average of $R^3 E|\\mu_{0y}|(R)$ is at least $c(\\log R)^c-C$ for a set of $k$ of density one, where $c>0$ depends on $\\lambda$. The same type of bound holds for all fractional moments of the Green function of order $s\\le1$. Equivalently, an upper bound of order $|y|^{-3}$, the size of the hopping itself, excludes pure point spectrum. So the negative answer would follow from such an upper bound for couplings tending to 0. That upper bound is not proved, and the question stays open.",
"checker_note":"verify.py tests the lemmas (exact arithmetic for the kernel facts and one-site identities, finite boxes for the resonance count, the expansion and the Poisson inequality) with negative controls. The theorem itself rests on the written proof in proof.md, for which the program only recomputes the constants.",
"sources":[
"H. Jiang and Y. Shi, Localization for Anderson Models with Power-Law Hopping at Non-Subcritical Decay Exponents, https://arxiv.org/abs/2612.05335, Theorems 1.1 and 1.2 and Remark 1.4: known range of localization and the conjecture at r = d",
"M. Aizenman and S. Warzel, Boosted Simon-Wolff Spectral Criterion and Resonant Delocalization, https://arxiv.org/abs/1412.3681, Sections 2 and 3 in part: closest method, resonant criterion for continuous spectrum"],
"software":"Python 3.12.9, numpy 2.3.4",
"notes":[
"Method: resonance counting makes R^3|G(0,y)| small at many pairs near the real axis, while subharmonicity of log|G(0,y)| and the bounded symbol keep its logarithmic mean bounded below. The difference must be paid by large values.",
"Hypotheses: V uniform on [-1,1], any non-zero real coupling, pure point spectrum almost surely. For the contrapositive: an averaged correlator bound of order |y|^-3 on scales of positive upper density.",
"Open: the question itself, and the upper bound of order |y|^-3 on the correlator for small coupling.",
"Closest earlier result: Aizenman and Warzel, arXiv:1412.3681, Theorem 3.2. New here: the lower tunnelling bound is derived, not assumed, and the case r = d on Z^3 is treated.",
"The proof has not been read by a second person. It was written and checked by an AI agent."],
[setup field]}
assert len(r["title"])<=110, len(r["title"])
r["result"]=r["result"].replace("E|\\mu_{0y}|(R)$","\\mathbb{E}|\\mu_{0y}|(\\mathbb{R})$")
json.dump(r,open(d+"summary.json","w"),indent=1)
PY
cat >> sources.md <<'EOF'
- Second search on 2026-12-24 (two web queries on correlator bounds at the critical exponent and on subharmonicity with fractional moments): no overlapping result found. The search listed
  arXiv:2306.02860 (Green function of the fractional Anderson model, hopping exponent above d). Only the search summary was seen, so it is not cited as opened.
- Aizenman and Warzel, arXiv:1412.3681: Section 3 up to equation (3.2) was opened again for the comparison in the README.
EOF
(time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt) 2>&1 | grep real; tail -3 check_output.txt
printf '%s\n' "- $(date -u +'%F %H:%M') UTC. Routes tried for the full question and where they stop. (1) Smoothed charges with analyticity: the cost of leaving the good energy region has no bound with a rate." \
"  (2) Rescaled Green function of two good sites: no upper bound at heights between R^-3 and 1. (3) Dimension count for macroscopic charge vectors: the short-hop part of the current is not controlled." \
"- $(date -u +'%F %H:%M') UTC. Proved instead: pure point spectrum forces correlators larger than |y|^-3. A gap for sites with self-energy outside [-1,1] was found and closed. Checker passes all six claims." \
"  The first run of the checker failed claim 3, because the test parameters produced no event to test. The parameters were changed (smaller coupling, larger M). The lemma was not changed." >> log.md
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]" *; grep -n ";" README.md log.md sources.md summary.json proof.md; date -u
python3 -I /TOOLS/list_issues.py PC-9005754 | head -5; python3 -I -c 'import json;j=json.load(open("summary.json"));print(j["proposal"] if "proposal" in j else j["result"])'; grep -oE '"(community_issue|proposal_issue)": *[^,]*' ../input/problem.json

description:
Write deliverables, rerun the checker, scan for forbidden text, recheck public issues

timeout:
300000
````

### TOOL RESULT  2026-12-24T00:31:58

````
real	0m7.347s
CLAIM 5: PASS  log|F(i(Y+eta))| <= Poisson mean (gaps 0.153 to 2.325) and square-root bound, control with a pole rejected
CLAIM 6: PASS  constants of the final argument recomputed exactly (the theorem itself is proved in proof.md, not by this program)
ALL CLAIMS PASS
Thu Dec 24 00:31:57 UTC 2026
0 issue(s) name PC-9005754
Let $H=V+\lambda T$ be the dipolar model of the problem, with any real $\lambda\neq0$. If $H$ has pure point spectrum almost surely, then the averaged eigenfunction correlator cannot be of order $|y|^{-3}$. Over explicit boxes $A_R$ at distance $R=2^k$, the average of $R^3 \mathbb{E}|\mu_{0y}|(\mathbb{R})$ is at least $c(\log R)^c-C$ for a set of $k$ of density one, where $c>0$ depends on $\lambda$. The same type of bound holds for all fractional moments of the Green function of order $s\le1$. Equivalently, an upper bound of order $|y|^{-3}$, the size of the hopping itself, excludes pure point spectrum. So the negative answer would follow from such an upper bound for couplings tending to 0. That upper bound is not proved, and the question stays open.
"proposal_issue": 5754
````

### TOOL CALL Bash  2026-12-24T00:32:30

````
command:
cd /WORK/PC-9005754; python3 -I /TOOLS/list_issues.py PC-9005754 --comments 5754 | cut -c1-600 | head -30
cat >> notes.md <<'EOF'
## State at the end
Theorem B is written and checked (out/). One more look at the full question: with domain D, charges Q_0 stay >= K^-(C d) on good sites, while the part of the screening sum carried by
sites with W_y<=K^c is <=K^-c'. So in a pure point phase all screening is done by very bad sites (W>=K^c), and P(W>=K^c)>=K^-(C'd). Missing: a contradiction from this.
Physically it is excluded only by a renormalization argument (random rotations of charges do not condense). No proof found. Edge sites in the charge version are also not written out.
EOF
echo "- $(date -u +'%F %H:%M') UTC. Last look at the full question gave no new step. Public issue search repeated: no other submission. Deliverables final." >> out/log.md
ls out; python3 -I -c 'import json;j=json.load(open("out/summary.json"));print(j['setup field'],"|",j["claim"],"|",j["title"])'

description:
Check the proposal thread, finish notes and log, list deliverables
````

### TOOL RESULT  2026-12-24T00:32:31

````
0 issue(s) name PC-9005754
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
[setup value] | partial result | Partial: at r=d=3 pure point spectrum forces eigenfunction correlators larger than |y|^-3, for all lambda
````

## ASSISTANT  2026-12-24T00:32:33

Done.

## USER  2026-12-24T00:48:06

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-24T00:48:10

````
command:
cd /WORK/PC-9005754; date -u; wc notes_review.md; head -c 16000 notes_review.md; ls -la . out | head -50

description:
Read the review and list the folder
````

### TOOL RESULT  2026-12-24T00:48:10

````
Thu Dec 24 00:48:10 UTC 2026
   98  1775 10083 notes_review.md
[setup line removed]
Closest earlier result: Aizenman and Warzel, arXiv:1412.3681, Theorem 3.2 (resonant criterion for continuous spectrum, with tunnelling bounds A1 to A3 as hypotheses, not verified there for r^-d hopping on Z^d). The open conjecture is Jiang and Shi, arXiv:2612.05335, Remark 1.4.
[setup line removed]

# Review report, PC-9005754

## Summary

The mathematics holds up. I read the proof line by line and found no broken step. The checker passes and matches the saved output.
I found no public result that contains the theorem.

The reason for HOLD is the headline. The title, the README and Corollaries 3 and 4 are built on the total-variation correlator
E|mu_0y|(R) and on the bound C|y|^-3. That form does not separate a pure point phase from anything else. An isolated pair of sites
already gives E|mu_0y| = 2t(log(2/t) - 1)(1 + o(1)) with t = lambda|K(y)|, which is larger than C|y|^-3 by a factor of order log|y|.
So the hypothesis of Corollary 4 is not expected to hold for any coupling, and the "criterion for the negative answer" is expected to be empty.
The real content is Theorem 1 and Corollary 2 with s < 1. The text must be rebuilt around them. This is a rewrite, not a new proof.

## Does it settle the whole question?

| Part of the question | Status | Claim that bears on it |
|---|---|---|
| Model: V i.i.d. uniform on [-1,1], dipolar kernel on Z^3, H = V + lambda T, lambda > 0 | same model, nothing narrowed | the result holds for every real lambda != 0 |
| (Yes): pure point spectrum almost surely for all lambda in (0, lambda_0) | not settled | Theorem 1 gives a necessary condition for pure point spectrum at a given lambda |
| (No): for every lambda_0 some lambda < lambda_0 without pure point spectrum | not settled | Corollary 4 is conditional on an upper bound that is not proved (and, in its stated form, not expected to hold) |

No word of the question was changed. The submission says plainly that the question stays open. "Partial result" is the right type.

## What I checked

**Proof (submission/proof.md).** Every lemma was followed by hand.

- Lemma 1: constants recomputed. On A_R the minimum of R^3 K is 0.2015 to 0.2183 for R = 4 to 64 (claimed: at least 1/12). |A_R|/R^3 is 0.8438, 0.4980, 0.4431, 0.3749, 0.3597 (claimed: at least 1/4).
  Sphere sums vanish exactly on all 189 shells up to radius 15. Truncated symbols: sup over 135 random (xi, L) is 8.913. The spherical sums at (0,0,pi) and (pi,pi,0) with L = 60 give 9.6888 and -5.3536 (problem statement: 9.68744 and -5.35358).
- Lemmas 2 to 4: the commutator-type splitting and the induction are correct (8 = 4^(3/2), and the factor 2^(3/2)). By exact inversion on an open box of side 13 at R = 4: the bound R^3|G| >= lambda/(96Y^2) holds for all pairs at (lambda, Y) = (1, 30), (1, 12), (0.1, 3), and Y^6 Av R^6|r|^2 = 14.4, 10.9, 0.002.
- Lemma 5: on a box of side 5 the quantities c_y, w, W_y, b_y, u^(y) move by at most 8.0e-13 when V_y moves by 0.61, while u(y) moves by 5.3e-2. Im c_y - eta W_y = 1.7e-14.
- Lemma 6: the chain of inequalities is correct (45/2 <= 40). On a box of side 6 with 400 samples the hits all satisfy 4/5 <= |u(y)|^2 <= 4 and the norm bound (worst 6.60 against 3M = 18). The identity P(V_y in J_y | rest) = |b_y|/2 is consistent with the sample (0.0051 against 0.0050 +- 0.005). The test is slack, as in the submission.
- Lemma 7: the Simon-Wolff type argument is complete as far as I can see (steps (i) to (iv), with Fubini in the right order).
- Lemma 8: finite-volume form tested exactly. The Lebesgue measure of {E : |c_0(E)| < 1} is 2.000000000 on three boxes (lambda = 0.05, 0.5, 3).
- Lemmas 9 and 10 and Section 6: the four exceptional events, the Markov step with beta_k, and the final constant kappa/(16 pi Y) are correct. Ineq
[... 7996 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T00:48:44

````
command:
cd /WORK/PC-9005754; P=/TOOLS/read_paper.py
python3 -I $P 2609.33084 --grep "Theorem 4.4" | cut -c1-500 | head -20; grep -n "Theorem 4.4\|Theorem 1.6\|(1.1)" /PAPERS/2609.33084.txt | cut -c1-160 | head
L=$(grep -n "^###### Theorem 4.4" /PAPERS/2609.33084.txt | cut -d: -f1); echo "line $L"; [ -n "$L" ] && sed -n "$((L-4)),$((L+30))p" /PAPERS/2609.33084.txt | cut -c1-700
grep -n "K" out/proof.md | grep -nE "K\^|B_K|K_0|log K|\\\\log K|4K|K\\\\ge|\\\\le ?K|,K|K\\$|3K|large \\\$K" | cut -c1-170 | head -60
python3 -I ../..//TOOLS/list_issues.py PC-9005754 | head -3; python3 -I ../..//TOOLS/list_issues.py PC-9005754 --comments 5754 | head -5 | cut -c1-300

description:
Open the comparison theorem and locate scale-index notation in the proof
````

### TOOL RESULT  2026-12-24T00:48:45

````
253: In our proof, we present a lower bound on the expectation of the fractional moments of the Green’s function which holds in arbitrary complex vicinities of $\Sigma_{\lambda}$, see Theorem 4.4 below. This lower bound might be of independent interest.
 1081: ###### Theorem 4.4 .
 1194: Under the conditions of Theorem 4.4 , the Green’s function second moments satisfy
 1259: As a consequence of Theorem 4.4 and Lemma 4.6 , we obtain a lower bound for the expectation of the $s$-power of the Green’s function.
 1299: We recall that spectral localization with polynomially decaying eigenfunctions holds for the fAM and lrAM at strong disorder, as shown in Section 2 . The most important consequence of Theorem 4.4 on the lower bounds for the Green’s function
 1377: Assume that $\beta>\frac{d}{2}$ . Let $\lambda_{1}>0$ and $m(\beta,d,B,s)>0$ be as in Theorem 4.4 . Let $\varepsilon>0$ , fix $\Sigma_{\beta}\subset I\subset\mathbb{R}$ , a bounded interval, and let $B$ be chosen so that
49:(1.1)
65:Jian and Sun [ 35 ] studied a similar model, also with a decay exponent much larger than $d$, prove polynomial localization at strong disorder by modifying t
77:numerical studies showed the existence of a transition in the eigenvalue statistics and eigenfunction localization, depending on the region of the spectrum t
177:For the model in ( 1.1 ), Yeung and Oono conjectured in [ 58 ] , based on numerical evidence, that the eigenfunctions do not decay exponentially and instead
231:###### Theorem 1.6 .
249:In Hypothesis 1.2 , the assumption of $\rho$ having compact support is made for convenience. Theorem 1.6 holds more generally under a suitable assumption on
253:In our proof, we present a lower bound on the expectation of the fractional moments of the Green’s function which holds in arbitrary complex vicinities of
257:As Theorem 1.6 covers a regime where the random operator is usually considered to be strongly localized, we expect that similar delocalization phenomena sho
259:To prove Theorem 1.6 , we consider the time-averaged moments of the $q$-th moments of the wave packets, given in ( 5.1 ), Section 5 . Note that dynamical lo
262:[ 40 , Section 7] , the authors study the behavior of the first moment of the position operator for the unperturbed fractional Laplacian $(-\Delta)^{\alpha}
line 1081

with the convention that for $k=0$, we have $H_{\Lambda\backslash\gamma([0,-1])}=H^{\Lambda}$.
Note that the SAW expansion expresses off-diagonal matrix elements in terms of diagonal matrix elements, which can be estimated as in Lemma 4.3 . We also observe that, since $T$ has nonzero matrix elements $T(0,k)$ for all $k\in\mathbb{Z}^{d}\setminus\{0\}$, the smallest SAW from $0$ to $n$ has one step.

###### Theorem 4.4 .

Let $\Lambda\subset\mathbb{Z}^{d}$, $B>0$ and $0,n\in\Lambda$ with $n\neq 0$. Fix $\beta>\frac{d}{2}$, and $s\in(\frac{2d}{d+2\beta},1)$. There exists $\lambda_{1}=\lambda_{1}(\beta,d,\rho,s,\|T\|_{s},B)>0$ such that for $\lambda>\lambda_{1}$ and $z\in\mathbb{C}^{+}\cap D(T(0,0),\lambda B)$ there exists $m(\beta,d,B,s)>0$ such that

(4.16)

$\left(\frac{m(\beta,d,B,s)}{\lambda^{2s}}\right)\frac{1}{\|n\|^{s(d+2\beta)}}\leq\mathbb{E}(|G_{\Lambda}(0,n;z)|^{s}).$

###### Proof.

1. For any path $\gamma$, let

$\mathcal{T}(\gamma):=(-1)^{|\gamma|}\prod^{|\gamma|}_{j=1}T(\gamma(j-1),\gamma(j)).$

There is exactly one path of length one in the SAW sum ( 4.14 ) given by $\gamma=\{\gamma(0)=0,\gamma(1)=n\}$.
Separating this term from the remainder of the sum we obtain

(4.17)

$\displaystyle G_{\Lambda}(0,n;z)$
$\displaystyle=$
$\displaystyle-T(0,n)G_{\Lambda}(0,0;z){G}_{\Lambda\backslash\{0\}}(n,n;z)$

$\displaystyle+$
$\displaystyle\sum^{SAW}_{\begin{subarray}{c}\gamma:0\mapsto n\\
|\gamma|\geq 2\end{subarray}}\mathcal{T}(\gamma)\prod^{|\gamma|}_{k=0}{G}_{\Lambda\backslash\gamma([0,k-1])}(\gamma(k),\gamma(k);z),$

Rearranging, and taking the $s$-power, we reach

$\displaystyle|T(0,n)|^{s}|G_{\Lambda}(0,0;z)|^{s}|{G}_{\Lambda\backslash\{0\}}(n,n
[... 2933 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T00:49:46

````
command:
cd /WORK/PC-9005754/out; python3 -I - "$PWD" <<'PY'
import sys
d=sys.argv[1]+"/"; p=d+"proof.md"; s=open(p).read()
i1=s.index("## 1. Facts on the kernel"); i5=s.index("## 5. The Green function"); i7=s.index("## 7. Proofs of the corollaries")
head=r'''# Pure point spectrum at r = d = 3 excludes fractional-moment bounds of the order of the hopping

## 0. Setting and results

$V_x$, $x\in\mathbb Z^3$, are i.i.d. uniform on $[-1,1]$. $K(n)=(|n|^2-3n_3^2)/|n|^5$ for $n\ne0$ and $K(0)=0$.
$(Tu)(x)=\sum_yK(x-y)u(y)$ and $H=V+\lambda T$ on $\ell^2(\mathbb Z^3)$ with a fixed real $\lambda\neq0$.
For $\mathrm{Im} z>0$ put $G_z=(H-z)^{-1}$. $H$ is real and symmetric, so $G_z(x,y)=G_z(y,x)$.
$P_Y(E)=\frac1\pi\frac{Y}{E^2+Y^2}$ is the Poisson kernel. The letter $K$ always denotes the kernel. Scales are $R=2^k$, and $m$ is the largest scale index in use.

For $R=2^k$, $k\ge2$, let $A_R=\{y: R\le y_1\le 5R/4,\ |y_2|\le R,\ |y_3|\le R/3\}$. Write $\mathrm{Av}_{y}$ for the average over $y\in A_R$.

**Theorem 1.** Let $\lambda\ne0$ and suppose that $H$ has pure point spectrum almost surely. Then there are $c>0$, $C<\infty$, $Y\geq1$,
$k_0$ and $m_0$, depending only on $\lambda$, with the following property. For every $m\ge m_0$ there is a set $B_m\subset\{1,\dots,m\}$ with at most
$Cm^{3/4}$ elements, such that for all $k\in\{k_0,\dots,m\}\setminus B_m$, with $R=2^k$ and $\eta=2^{-4m}$,
$$\mathrm{Av}_{y}\,\mathbb E\int\log^+\!\big(R^3|G_{E+i\eta}(0,y)|\big)\,P_Y(E)\,dE\ \ge\ c\log m-C .$$

**Corollary 2 (fractional moments).** Under the same hypothesis, for each $s\in(0,1)$ and the same $m,k,R,\eta$,
$$\mathrm{Av}_y\,\mathbb E\int(R^3|G_{E+i\eta}(0,y)|)^sP_Y(E)\,dE\ge e^{-sC}m^{cs}-1 .$$

**Corollary 3 (criterion against pure point spectrum).** Let $\lambda\neq0$. Suppose that for some $s\in(0,1)$, some $C'<\infty$ and a set of integers $k$ of positive upper density
$$\sup_{0<\eta\le1}\mathrm{Av}_y\,\mathbb E\int(R^3|G_{E+i\eta}(0,y)|)^s\,P_1(E)\,dE\le C' ,\qquad R=2^k .$$
Then almost surely $H$ does not have pure point spectrum. In particular this holds if $\mathbb E|G_z(0,y)|^s\le C|y|^{-3s}$ for all $y\ne0$ and all $z$ with $0<\mathrm{Im}z\le1$.

The last bound is the fractional-moment bound in the style of Aizenman and Molchanov, with the decay of the hopping itself. So at $r=d=3$ this bound and pure point spectrum exclude each other, at every coupling.

*What is not proved.* We do not know whether the hypothesis of Corollary 3 holds for any $\lambda$. Resonances at many scales could make these moments grow in every phase, and then Corollary 3 would decide nothing.
The question of the problem stays open.

*Generality.* The proof uses only these facts about $K$ (in dimension $d$, with 3 replaced by $d$): $K$ is real and even, $K(0)=0$, $T$ is bounded,
$|K(n)|\le C|n|^{-d}$, and $|K|\ge c_0R^{-d}$ on a subset $A_R$ of $\{R\le|y|\le2R\}$ with at least $c_0R^d$ points, for all large $R=2^k$. (Lemma 9 is written for boxes. For general $A_R$ see the remark after it.)
It does not apply to $|n|^{-d}$ itself, because then $T$ is unbounded. It does not apply to $r>d$, because then the lower bound on $A_R$ fails.

'''
mid=s[i1:i5]
mid=mid.replace("m_L(\\xi)","\\sigma_L(\\xi)")
old="Multiply by $1_{g_0(E)}$, take expectations, and use dominated convergence in $E$. $\\square$\n"
assert old in mid
mid=mid.replace(old,old+r'''
*Remark (general sets).* If $A_R$ is any set of lattice points with $|A_R|\to\infty$, the lemma still holds. The covariance of $1_{g_y(E)}$ and $1_{g_{y'}(E)}$ depends only on $y-y'$ and tends to 0 as $|y-y'|\to\infty$, because the i.i.d. field is mixing.
So the variance of $\mathrm{Av}_y1_{g_y(E)}$ tends to 0.
''')
sec56=s[i5:i7].replace("K","m")
old="So $\\log|F_y|$ is subharmonic and bounded above there, and\n"; assert old in sec56
sec56=sec56.replace(old,"The Poisson majorant of $\\log|F_y|$ gives\n")
old="Let $\\mathcal A_y$ be the event"; assert old in sec56
sec56=sec56.replace(old,r'''*Proof of (1).* Let $F=F_y$ and $\epsilon>0$. The function $v=\frac12\log(|F|^2+\epsilon)$ is subharmonic, continuous and bounded on $\{\mathrm{Im}z\ge\eta\}$. Let $p$ be the Poisson integral of its values on the line $\mathrm{Im}z=\eta$.
Then $v-p$ is subharmonic and bounded, with boundary values 0. By the Phragmén-Lindelöf maximum principle $v\le p$. At $z=i(Y+\eta)$ this reads $\log|F(z)|\le\int\frac12\log(|F(E+i\eta)|^2+\epsilon)P_Y(E)dE$. Let $\epsilon\to0$ and use monotone convergence. $\square$

Let $\mathcal A_y$ be the event''',1)
tail=r'''## 7. Proofs of the corollaries

**Corollary 2.** $s\log^+X\le\log(1+X^s)$ for $X\ge0$. Jensen's inequality for the probability measure given by $\mathrm{Av}_y$, $\mathbb P$ and $P_Y dE$ yields $s(c\log m-C)\le\log(1+\mathrm{Av}_y\mathbb E\int|F_y|^sP_Y\,dE)$. $\square$

**Corollary 3.** The event that $H$ has pure point spectrum is invariant under translations, so its probability is 0 or 1. Suppose it is 1. Let $D$ be the given set of $k$. There are $\epsilon>0$ and arbitrarily large $m$ with
$|D\cap\{1,\dots,m\}|\ge\epsilon m$. For large $m$ this exceeds $k_0+|B_m|$, so there is $k\in D\cap\{k_0,\dots,m\}$ outside $B_m$. Since $Y\ge1$, $P_Y\le Y\,P_1$. Corollary 2 at $\eta=2^{-4m}$ gives
$e^{-sC}m^{cs}-1\le YC'$. This is false for large $m$. So the probability is 0. For the last statement use $|y|\ge R$ on $A_R$ and $\int P_1=1$. $\square$

## 8. Why the exponent must be below one

**Lemma 11 (isolated pair).** Let $h=\begin{pmatrix}V_0&t\\t&V_1\end{pmatrix}$ with $V_0,V_1$ independent and uniform on $[-1,1]$ and $0<t\le1$. Let $g_z=(h-z)^{-1}(0,1)$ and let $\|\nu\|$ be the total variation of the spectral measure of $h$ for the pair $(0,1)$.

(a) $\mathbb E\|\nu\|=t\big(2\,\mathrm{arsinh}(1/t)-\sqrt{4+4t^2}+2t\big)=2t(\log(2/t)-1)(1+o(1))$ as $t\to0$.
(b) For $s\in(0,1)$ and every $z$ with $\mathrm{Im}z>0$, $\mathbb E|g_z|^s\le t^s/(1-s)^2$. So $\mathbb E\log^+(|g_z|/t)\le\frac1{s(1-s)^2}$.

*Proof.* (a) With $\Delta=|V_0-V_1|$ the two eigenvectors give $\|\nu\|=2t/\sqrt{\Delta^2+4t^2}$. The density of $\Delta$ is $(2-\Delta)/2$ on $[0,2]$. Integrate.
(b) $g_z=b/(V_1-c)$ with $b=-t/(V_0-z)$ and $c=z+t^2/(V_0-z)$, both independent of $V_1$. For every complex $c$, $\frac12\int_{-1}^1|v-c|^{-s}dv\le\frac12\int_{-1}^1|v|^{-s}dv=\frac1{1-s}$. Use this for $V_1$ and then for $V_0$.
The last bound follows from $\log^+X\le X^s/s$. $\square$

*Consequence.* Take $t=|\lambda K(y)|$. In an isolated pair the moments with $s<1$ and the logarithmic mean of $R^3|g_z|$ stay bounded on $A_R$. So the growth in Theorem 1 and Corollary 2 cannot come from resonances of isolated pairs.
The total variation behaves differently. It has the extra factor $\log|y|$ already for an isolated pair, whatever the spectral type of $H$ is.

**Remark 12 (the correlator, exponent one).** Let $\|\mu_{0y}\|$ be the total variation of the spectral measure of $H$ for $\delta_0,\delta_y$. If $H$ has pure point spectrum almost surely, then
$\mathrm{Av}_y\,R^3\,\mathbb E\|\mu_{0y}\|\ge c'(\log R)^{c}-C'$ for $R=2^k$ and $k$ in a set of density one, with $c$ from Theorem 1.
This is true but it does not separate phases. By Lemma 11(a) one expects a lower bound of order $\log R$ in every phase, and in particular one does not expect $\mathbb E\|\mu_{0y}\|\le C|y|^{-3}$ at any $\lambda\ne0$. This expectation is not proved here for the
infinite model. So the correlator form gives no usable criterion, and Corollary 3 is stated for $s<1$ only.

*Proof of the inequality.* Let $\mu\ge0$ be a finite nonzero measure and $F(z)=\int d\mu(t)/(t-z)$. Then $F/i$ has positive real part, and the principal root $q=(F/i)^{1/2}$ satisfies $|q|\le\sqrt2\,\mathrm{Re}\,q$. $\mathrm{Re}\,q$ is harmonic and bounded for $\mathrm{Im}z\ge\eta$. So
$\int|F(E+i\eta)|^{1/2}P_YdE\le\sqrt2\,|F(i(Y+\eta))|^{1/2}\le\sqrt2(\mu(\mathbb R)/Y)^{1/2}$. The positive and negative parts of the real measure $\mu_{0y}$ together give
$\int|G_{E+i\eta}(0,y)|^{1/2}P_YdE\le2\sqrt2\,(\|\mu_{0y}\|/Y)^{1/2}$. With Corollary 2 for $s=1/2$, $Y\ge1$ and the Cauchy-Schwarz inequality, $e^{-C/2}m^{c/2}-1\le2\sqrt2\,(\mathrm{Av}_yR^3\,\mathbb E\|\mu_{0y}\|)^{1/2}$.
Square this for $m$ large, and use $m\ge k=\log_2R$. For the density, take $m=2^j$ and $k\in(m/2,m]\setminus B_m$ for all large $j$. The omitted integers have density zero, because $|B_m|=O(m^{3/4})$. $\square$

## 9. What stays open

The question asks for the spectral type for small $\lambda$. Nothing here decides it. A proof of the hypothesis of Corollary 3 for a sequence $\lambda_k\to0$ would give the negative answer. We have no such proof and no evidence that the hypothesis holds.
A pure point phase in which the averaged fractional moments of $R^3|G(0,y)|$ grow at least like a small power of $\log R$ is not excluded.
'''
new=head+mid+sec56+tail
open(p,"w").write(new)

# checker: new numbering 1 theorem constants, 2 kernel+expansion, 3 one-site, 4 count, 5 Poisson, 6 pair
v=open(d+"verify.py").read()
def rep(a,b,n=1):
    global v
    assert v.count(a)>=1,a; v=v.replace(a,b)
rep('"""Checks for \'Pure point spectrum at the marginal exponent forces anomalous decay\'.','"""Checks for \'Pure point spectrum at r = d = 3 excludes fractional-moment bounds of the order of the hopping\'.')
a=v.index("# CLAIM 6 (Theorem 1"); b=v.index("if all(ok.values())"); c6=v[a:b]; v=v[:a]+v[b:]
c6=c6.replace("# CLAIM 6 (Theorem 1 and corollaries)","# CLAIM 1 (Theorem 1, Corollaries 2 and 3)").replace("claim(6,","claim(1,")
rep("# ---------- kernel\n",c6+"# ---------- kernel\n")
rep("# CLAIM 1 (Lemma 1, exact integers)","# CLAIM 2, first part (Lemma 1, exact integers)")
rep('claim(1, good and bad != 0, "kernel lower bound and size of A_R (R=4..32), zero sums on spheres (exact), control rejected")','kernel_ok = good and bad != 0')
rep("# ---------- CLAIM 2 (Lemma 5)","# ---------- CLAIM 3 (Lemma 5)"); rep("claim(2, good and control","claim(3, good and control")
rep("# ---------- CLAIM 3 (Lemma 6)","# ---------- CLAIM 4 (Lemma 6)"); rep("claim(3, good and tested","claim(4, good and tested")
rep("# ---------- CLAIM 4 (Lemmas 2-4)","# ---------- CLAIM 2, second part (Lemmas 2-4)")
rep('claim(4, good and ctrl, "Y^6','claim(2, kernel_ok and good and ctrl, "kernel facts on A_R (exact, R=4..32), Y^6')
rep("(Section 6 and Corollary 3)","(Section 6 and Remark 12)")
rep("if all(ok.values())",'''# ---------- CLAIM 6 (Lemma 11): isolated pair. The total variation has a logarithm, moments with s < 1 do not
def tv(t, n=200000):                                   # mean of 2t/sqrt(D^2+4t^2), D = 2t sinh(x), density (2-D)/2
    X = math.asinh(1/t); x = (np.arange(n)+.5)/n*X
    return np.mean((2-2*t*np.sinh(x))/2)*2*t*X
def tvf(t): return t*(2*math.asinh(1/t)-math.sqrt(4+4*t*t)+2*t)
def half(E, n=1500):                                   # nodes v-E with weights for the uniform law, v-E = +-w^2
    a = []; q = []
    for sg, top_ in ((1, 1-E), (-1, 1+E)):
        w = (np.arange(n)+.5)/n*math.sqrt(top_); a.append(sg*w*w); q.append(w*math.sqrt(top_)/n)
    return np.concatenate(a), np.concatenate(q)
def pair(f, t, E, eta):                                # mean of f(|g_z|/t)
    a, q = half(E); return q@f(1/abs((a[:, None]-1j*eta)*(a[None, :]-1j*eta)-t*t))@q
ts = (1e-1, 1e-2, 1e-3, 1e-4)
good = all(abs(tv(t)/tvf(t)-1) < 1e-6 for t in ts)
lead = [tvf(t)/t for t in ts]; good &= all(y-x > 4 for x, y in zip(lead, lead[1:]))     # grows by 2 log 10 = 4.6 per decade
mom = [pair(np.sqrt, t, E, 1e-7) for t in ts for E in (0., .4, .9)]
lg = [pair(lambda x: np.maximum(np.log(x), 0), t, E, 1e-7) for t in ts for E in (0., .4, .9)]
good &= max(mom) <= 4*(1+1e-3) and max(lg) <= 8
one = [pair(lambda x: x, 1e-4, 0., e) for e in (1e-1, 1e-2, 1e-3)]
ctrl = one[1] > 1.5*one[0] and one[2] > 1.5*one[1] and one[2] > 4      # s = 1 is not bounded
claim(6, good and ctrl, "isolated pair: E||nu||/t = "+", ".join(f"{x:.2f}" for x in lead)+f" for t=1e-1..1e-4 (grows), half moment <= {max(mom):.3f} (bound 4), log mean <= {max(lg):.3f} (bound 8), control s=1 rejected")

if len(ok) == 6 and all(ok.values())''')
open(d+"verify.py","w").write(v)
PY
(time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt) 2>&1 | grep -E "real|Err"; cat check_output.txt; sed -n '/^## 5/,/^## 7/p' proof.md | cut -c1-260 | head -70; grep -c "mu_{0y}|" proof.md

description:
Rebuild the proof text and checker around fractional moments, then run it

timeout:
600000
````

### TOOL RESULT  2026-12-24T00:49:55

````
Exit code 1
real	0m9.392s
CLAIM 1: PASS  constants of the final argument recomputed exactly (the theorem itself is proved in proof.md, not by this program)
CLAIM 3: PASS  c_y, w, W_y, b_y, u^(y) do not depend on V_y, Im c_y = eta W_y, W_y monotone (exact), u(y) itself does
CLAIM 4: PASS  142 resampled resonances have 4/5<=|u(y)|^2<=4 and ||u||<=3M, mean sum 0.83 <= 2560, control outside window rejected
CLAIM 2: PASS  kernel facts on A_R (exact, R=4..32), Y^6 Av R^6|remainder|^2 at R=4,8,16: 21.1, 22.5, 17.0, lower bound holds for 1.000 of pairs, control r=6 rejected (0.00)
CLAIM 5: PASS  log|F(i(Y+eta))| <= Poisson mean (gaps 0.153 to 2.325) and square-root bound, control with a pole rejected
CLAIM 6: PASS  isolated pair: E||nu||/t = 4.19, 8.62, 13.20, 17.81 for t=1e-1..1e-4 (grows), half moment <= 3.999 (bound 4), log mean <= 2.000 (bound 8), control s=1 rejected
ALL CLAIMS PASS
## 5. The Green function is small at many pairs

Fix $m$ and $\eta=2^{-4m}\le\eta_0$. All quantities are at $z=E+i\eta$, with $E\in J$. The sets $A_{2^k}$ are disjoint for different $k$, because $2^k\le y_1\le\frac54 2^k$. Let
$$\beta_k=\int_J\sum_{y\in A_{2^k}}\mathbb E\big[|b_y|1_{\mathcal E_y}1(2\eta M\le|b_y|\le\delta)\big]dE .$$
Lemma 6 gives $\sum_k\beta_k\le40M^2|J|$. Let $B_m=\{k\le m:\beta_k>m^{-3/4}\}$. Then $|B_m|\le40M^2|J|m^{3/4}$.

**Lemma 10.** There are $k_0,m_0$ such that for $m\ge m_0$ and $k\in\{k_0,\dots,m\}\setminus B_m$, with $R=2^k$,
$$\int_J\mathrm{Av}_y\,\mathbb P\big(R^3|G_{E+i\eta}(0,y)|\le m^{-1/4}\big)dE\ge\kappa .$$

*Proof.* Work on $g_0(E)\cap g_y(E)$ and recall $u=G(0,\cdot)$, $\|u\|\le M/2$. We remove four exceptional events.

1. $|u(y)|>\sqrt M/2$. The number of such $y$ is at most $(M/2)^2\cdot4/M=M$. So the average over $A_R$ of its probability is at most $4MR^{-3}$. Outside it, $\|u^{(y)}\|\le\|u\|+|u(y)|\sqrt{W_y}\le M$, and $\mathcal E_y$ holds.
2. $|b_y|>\delta$. We may take $\eta M\le1$. Then $|V_y-c_y|\le1+1+\eta M\le3$, and $|b_y|\le3|u(y)|$. The number of $y$ with $|u(y)|>\delta/3$ is at most $9M^2/(4\delta^2)$. The averaged probability is at most $9M^2\delta^{-2}R^{-3}$.
3. $\mathcal E_y$ holds and $m^{-1/2}R^{-3}<|b_y|\le\delta$. For large $m$, $2\eta M=2M2^{-4m}\le m^{-1/2}2^{-3m}\le m^{-1/2}R^{-3}$. By Markov's inequality the average over $y$ and the integral over $J$ of its probability is at most
$\frac4{R^3}m^{1/2}R^3\beta_k\le4m^{-1/4}$.
4. $|V_y-\mathrm{Re}\,c_y|<m^{-1/4}$. As $c_y$ does not depend on $V_y$, the probability is at most $m^{-1/4}$.

Outside these events $R^3|G(0,y)|=R^3|b_y|/|V_y-c_y|\le m^{-1/2}m^{1/4}=m^{-1/4}$. So the left side of the lemma is at least $\int_J\mathrm{Av}_y\mathbb P(g_0\cap g_y)dE-|J|(4M+9M^2\delta^{-2})R^{-3}-(4+|J|)m^{-1/4}$. Use Lemma 9. $\square$

## 6. Proof of Theorem 1

Choose $Y\ge\max(Y_0,h+1)$ with $C_4/Y^2\le\kappa/(4\pi Y)$. Let $k,m$ be as in Lemma 10 and $y\in A_R$. The function $F_y(z)=R^3G_z(0,y)$ is analytic, and bounded for $\mathrm{Im}z\ge\eta$. The Poisson majorant of $\log|F_y|$ gives
$$\log|F_y(i(Y+\eta))|\le\int\log|F_y(E+i\eta)|\,P_Y(E)\,dE. \tag{1}$$
*Proof of (1).* Let $F=F_y$ and $\epsilon>0$. The function $v=\frac12\log(|F|^2+\epsilon)$ is subharmonic, continuous and bounded on $\{\mathrm{Im}z\ge\eta\}$. Let $p$ be the Poisson integral of its values on the line $\mathrm{Im}z=\eta$.
Then $v-p$ is subharmonic and bounded, with boundary values 0. By the Phragmén-Lindelöf maximum principle $v\le p$. At $z=i(Y+\eta)$ this reads $\log|F(z)|\le\int\frac12\log(|F(E+i\eta)|^2+\epsilon)P_Y(E)dE$. Let $\epsilon\to0$ and use monotone convergence. 

Let $\mathcal A_y$ be the event $|F_y(i(Y+\eta))|\ge|\lambda|/(96Y^2)$ and $\mathcal S_y=\{E\in J:|F_y(E+i\eta)|\le m^{-1/4}\}$. On $\mathcal A_y$, (1) gives
$$\log\frac{|\lambda|}{96Y^2}\le-\frac{\log m}4\int_{\mathcal S_y}P_Y\,dE+\int\log^+|F_y(E+i\eta)|\,P_Y\,dE. \tag{2}$$
$P_Y\ge\frac1{2\pi Y}$ on $J$, since $|E|\le h+1\le Y$. By Lemma 10, $\mathrm{Av}_y\mathbb E\int_{\mathcal S_y}P_Y\ge\kappa/(2\pi Y)
[... 411 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T00:50:32

````
command:
cd /WORK/PC-9005754/out; python3 -I - "$PWD" <<'PY'
import sys,json
d=sys.argv[1]+"/"
s=open(d+"proof.md").read()
s=s.replace(r"Let $h=\begin{pmatrix}",r"Let $q=\begin{pmatrix}").replace("$g_z=(h-z)^{-1}(0,1)$","$g_z=(q-z)^{-1}(0,1)$").replace("spectral measure of $h$ for the pair $(0,1)$","spectral measure of $q$ for the pair $(0,1)$")
open(d+"proof.md","w").write(s)
v=open(d+"verify.py").read()
old='''    ok[n] = bool(good); print(f"CLAIM {n}: {'PASS' if good else 'FAIL'}  {text}", flush=True)'''
assert old in v
v=v.replace(old,'''    ok[n] = bool(good); lines[n] = f"CLAIM {n}: {'PASS' if good else 'FAIL'}  {text}"''').replace("ok = {}\n","ok = {}; lines = {}\n")
v=v.replace("if len(ok) == 6 and","for n in sorted(lines): print(lines[n])\nif len(ok) == 6 and")
open(d+"verify.py","w").write(v)
open(d+"README.md","w").write('''# Partial result on the 3D dipolar Anderson model at the marginal exponent r = d = 3

**The question (pure point spectrum for all small coupling, or not) is not settled here.** What is proved is a necessary condition for a pure point phase, at every non-zero coupling.

## Result

Let H = V + lambda T on l^2(Z^3), V i.i.d. uniform on [-1,1], T the dipolar convolution K(n) = (|n|^2 - 3 n_3^2)/|n|^5, lambda any non-zero real number. G_z is the resolvent (H - z)^-1.
Suppose that H has pure point spectrum almost surely. Then on a set of scales R = 2^k of density one the fractional moments of R^3 |G_z(0,y)| of each order s in (0,1), averaged over y in an explicit box A_R at distance R
and over the energy, are not bounded near the real axis. With k <= m and Im z = 2^(-4m) they are at least exp(-s C) m^(a s) - 1, and the mean of log^+(R^3 |G_z(0,y)|) is at least a log m - C. Here a > 0 and C depend only on lambda.

Consequence: the bound E|G_z(0,y)|^s <= C |y|^(-3s), uniform in 0 < Im z <= 1, for one s in (0,1), excludes pure point spectrum. This is the fractional-moment bound with the decay of the hopping itself.
**We do not know whether this bound holds for any lambda.** Resonances at many scales could make the moments grow in every phase, and then the criterion decides nothing.

Why s < 1: for an isolated pair of sites with coupling t the moments with s < 1 are at most t^s/(1-s)^2, uniformly in z. So the growth above cannot come from isolated pairs.
At exponent one the picture is different. The mean total variation of the spectral measure mu_0y (the eigenfunction correlator) is about 2t(log(2/t) - 1) for an isolated pair. It carries a factor log|y| that has nothing to do with the spectral type.
So a bound of order |y|^-3 on the correlator is not expected to hold at any coupling, and the correlator form of the theorem (Remark 12) does not separate phases.

## Claims

1. Theorem 1 with Corollaries 2 and 3: the growth of the logarithmic mean and of the fractional moments in a pure point phase, and the criterion against pure point spectrum, for every non-zero lambda.
2. Kernel facts, and the lower bound for R^3 |G(0,y)| high above the axis for most y in A_R, uniformly in R (Lemmas 1 to 4).
3. One-site identities: c_y, w, W_y, b_y and u^(y) do not depend on V_y, and Im c_y = eta W_y (Lemma 5).
4. Resonance count: the sum over y of E|b_y| on the good event is at most 40 M^2, uniformly in eta (Lemma 6).
5. Poisson inequality for log|G(0,y)|, and the square-root bound by the total variation of mu_0y (Section 6, Remark 12).
6. Isolated pair: the exact mean total variation has a logarithm, while moments with s < 1 and the logarithmic mean stay bounded (Lemma 11).

All claims are proved in `proof.md`. `verify.py` tests claims 2 to 6 on exact or finite-size instances with negative controls. For claim 1 it only recomputes the constants. A program cannot check an infinite-volume theorem, so claim 1 rests on the written proof.

## Reproduce

`python3 -I verify.py` (needs numpy, takes well under one minute). Saved output: `check_output.txt`.

## Relation to earlier work

- Jiang and Shi (arXiv:2612.05335) prove localization for r > d with bounded density. In Remark 1.4 they conjecture that at r = d there is a model with bounded density for which it fails at arbitrarily small coupling. They prove nothing in that direction.
- The closest method is the resonant delocalization criterion of Aizenman and Warzel (arXiv:1412.3681, Theorem 3.2). It assumes lower bounds on tunnelling together with an upper bound.
  Here the lower bound is not assumed. It comes from subharmonicity of log|G(0,y)| in the energy, and only an upper bound remains as a hypothesis.
- The nearest lower bound on fractional moments is Theorem 4.4 of arXiv:2609.33084. It is unconditional and pointwise, of the order of the hopping to the power s, for hopping exponents above 2d at strong disorder.
  There the spectrum is pure point. The bound here is for r = d and every non-zero coupling. It is averaged, it assumes pure point spectrum, and it exceeds the order of the hopping by a factor that grows with the scale.

## What stays open

- The question itself, for every small lambda.
- Whether the averaged fractional moments of R^3 |G_z(0,y)| are bounded for some small lambda. There is no proof and no evidence here in either direction.
- A pure point phase in which these moments grow at least like a small power of log R is not excluded.
''')
r=json.load(open(d+"summary.json"))
r.update({
"title":"Partial: at r=d=3 pure point spectrum excludes fractional-moment bounds of order |y|^-3s, any coupling",
"open_part":"Whether the 3D dipolar Anderson model has pure point spectrum for all small coupling. This is not decided. The result is a necessary condition for pure point spectrum at any given non-zero coupling.",
"result":"Let $H=V+\\lambda T$ be the dipolar model of the problem, with any real $\\lambda\\neq0$ and resolvent $G_z$. Suppose $H$ has pure point spectrum almost surely. Then, on a set of scales $R=2^k$ of density one, the fractional moments of $R^3|G_z(0,y)|$ of each order $s\\in(0,1)$, averaged over explicit boxes at distance $R$ and over the energy, are unbounded near the real axis. For $k\\le m$ and $\\mathrm{Im} z=2^{-4m}$ they are at least $e^{-sC}m^{as}-1$, where $a>0$ and $C$ depend only on $\\lambda$. So a uniform bound $\\mathbb{E}|G_z(0,y)|^s\\le C|y|^{-3s}$ for one $s\\in(0,1)$, the decay of the hopping itself, excludes pure point spectrum. An isolated pair of sites satisfies such a bound, so the growth cannot come from isolated pairs. It is not known whether the bound holds for any $\\lambda$, and it may fail in every phase. The question of the problem stays open.",
"checker_note":"verify.py tests the lemmas (exact arithmetic for the kernel facts and one-site identities, finite boxes for the resonance count, the expansion and the Poisson inequality, quadrature for the isolated pair) with negative controls. The theorem itself rests on the written proof in proof.md, for which the program only recomputes the constants.",
"notes":[
"Method: resonance counting makes R^3|G(0,y)| small at many pairs near the real axis, while subharmonicity of log|G(0,y)| and the bounded symbol keep its logarithmic mean bounded below. Large values elsewhere must compensate.",
"Hypotheses: V uniform on [-1,1], any non-zero real coupling, pure point spectrum almost surely. The contrapositive needs bounded averaged moments of one order s in (0,1) on scales of positive upper density.",
"Exponent one is excluded on purpose. The eigenfunction correlator has a factor log|y| already for an isolated pair, so a bound of order |y|^-3 on it is not expected at any coupling.",
"Open: the question itself, and whether the moment bound of order |y|^-3s holds for any small coupling. Multi-scale resonances may break it in every phase.",
"Closest earlier result: Aizenman and Warzel, arXiv:1412.3681, Theorem 3.2. New here: the lower tunnelling bound is derived, not assumed, and the case r = d on Z^3 is treated.",
"Nearest moment bound: arXiv:2609.33084, Theorem 4.4, for hopping exponents above 2d at strong disorder. It gives the order of the hopping. Here r = d, and the bound exceeds that order under the pure point hypothesis."]})
r["sources"]=r["sources"][:2]+["Poisson eigenvalue statistics and dynamical delocalization for fractional and long-range Anderson models, https://arxiv.org/abs/2609.33084, Section 1.3 and Theorem 4.4: nearest lower bound on fractional moments of the Green function"]
assert len(r["title"])<=110
json.dump(r,open(d+"summary.json","w"),indent=1)
t=open(d+"sources.md").read()
a="  Read: abstract, Section 1.3. Taken: Theorem 1.6 (infinite high moments for r > 2d, with pure point spectrum)."; assert a in t
t=t.replace(a,"  Read: abstract, Section 1.3, Theorem 4.4 (statement and start of the proof). Taken: Theorem 1.6 (infinite high moments for r > 2d, with pure point spectrum) and Theorem 4.4\n  (lower bound of the order of the hopping for fractional moments of the Green function, exponent above 2d, strong disorder).")
open(d+"sources.md","w").write(t)
PY
OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2> /tmp/pc9005754.err; echo "exit $?"; cat check_output.txt; wc -c < /tmp/pc9005754.err
{ echo "- $(date -u +'%F %H:%M') UTC. Revision after the report. The proof of Theorem 1 was found correct, but the headline was wrong in emphasis. The correlator has a factor log|y| already for an isolated pair of sites, so the old criterion"
  echo "  (correlator of order |y|^-3) is not expected to hold at any coupling. The stated result is now Theorem 1 with fractional moments of order s below 1. The old criterion was replaced by the fractional-moment one, and the correlator form became Remark 12."
  echo "  Added: Lemma 11 (isolated pair), a proof of the Poisson inequality, a remark on general sets in Lemma 9, the comparison with arXiv:2609.33084, Theorem 4.4, and a warning that the new hypothesis is not known to hold either."
  echo "  Notation cleaned (K is only the kernel, m is the largest scale index). Checker renumbered, claim 6 is new. All six claims pass. Public issue search repeated: no other submission."; } >> log.md
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md" *; grep -n ";" README.md log.md sources.md proof.md summary.json; grep -nE "K\^\{|K_0|B_K|log K|Corollary 4|anomalous" proof.md README.md summary.json verify.py
python3 -I -c 'import json;j=json.load(open("summary.json"));print(j['setup field'],j["claim"],len(j["title"]),len(j["result"].split(". ")))'

description:
Rewrite deliverables, rerun checker, scan for leftovers

timeout:
300000
````

### TOOL RESULT  2026-12-24T00:50:41

````
exit 0
CLAIM 1: PASS  constants of the final argument recomputed exactly (the theorem itself is proved in proof.md, not by this program)
CLAIM 2: PASS  kernel facts on A_R (exact, R=4..32), Y^6 Av R^6|remainder|^2 at R=4,8,16: 21.1, 22.5, 17.0, lower bound holds for 1.000 of pairs, control r=6 rejected (0.00)
CLAIM 3: PASS  c_y, w, W_y, b_y, u^(y) do not depend on V_y, Im c_y = eta W_y, W_y monotone (exact), u(y) itself does
CLAIM 4: PASS  142 resampled resonances have 4/5<=|u(y)|^2<=4 and ||u||<=3M, mean sum 0.83 <= 2560, control outside window rejected
CLAIM 5: PASS  log|F(i(Y+eta))| <= Poisson mean (gaps 0.153 to 2.325) and square-root bound, control with a pole rejected
CLAIM 6: PASS  isolated pair: E||nu||/t = 4.19, 8.62, 13.20, 17.81 for t=1e-1..1e-4 (grows), half moment <= 3.999 (bound 4), log mean <= 2.000 (bound 8), control s=1 rejected
ALL CLAIMS PASS
0
[setup value] partial result 102 8
````

## ASSISTANT  2026-12-24T00:50:48

Two wording fixes are left. The summary should state the exceptional set of scales exactly, and the disclosure of who wrote and checked the proof got lost in the rewrite.

### TOOL CALL Bash  2026-12-24T00:50:56

````
command:
cd /WORK/PC-9005754/out; python3 -I - "$PWD" <<'PY'
import sys,json
d=sys.argv[1]+"/"; s=open(d+"README.md").read()
def rep(s,a,b): assert a in s,a; return s.replace(a,b)
s=rep(s,"""Suppose that H has pure point spectrum almost surely. Then on a set of scales R = 2^k of density one the fractional moments of R^3 |G_z(0,y)| of each order s in (0,1), averaged over y in an explicit box A_R at distance R
and over the energy, are not bounded near the real axis. With k <= m and Im z = 2^(-4m) they are at least exp(-s C) m^(a s) - 1, and the mean of log^+(R^3 |G_z(0,y)|) is at least a log m - C. Here a > 0 and C depend only on lambda.""",
"""Suppose that H has pure point spectrum almost surely. Take the fractional moments of R^3 |G_z(0,y)| of order s in (0,1), averaged over y in an explicit box A_R at distance R = 2^k and over the energy, at Im z = 2^(-4m).
For large m and all k between a constant k_0 and m, except at most C m^(3/4) of them, these moments are at least exp(-s C) m^(a s) - 1, and the mean of log^+(R^3 |G_z(0,y)|) is at least a log m - C.
Here a > 0, C and k_0 depend only on lambda. So the moments are not bounded.""")
s=rep(s,"so claim 1 rests on the written proof.","so claim 1 rests on the written proof.\nThe proof was written by an AI agent. One internal report read it line by line and found no broken step. That was before Lemma 11, the new Corollary 3 and the proof of inequality (1) were added.")
open(d+"README.md","w").write(s)
r=json.load(open(d+"summary.json"))
r["result"]=rep(r["result"],"Then, on a set of scales $R=2^k$ of density one, the fractional moments of $R^3|G_z(0,y)|$ of each order $s\\in(0,1)$, averaged over explicit boxes at distance $R$ and over the energy, are unbounded near the real axis. For $k\\le m$ and $\\mathrm{Im} z=2^{-4m}$ they are at least $e^{-sC}m^{as}-1$, where $a>0$ and $C$ depend only on $\\lambda$.",
"Take the moments of $R^3|G_z(0,y)|$ of order $s\\in(0,1)$, averaged over explicit boxes at distance $R=2^k$ and over the energy, at $\\mathrm{Im} z=2^{-4m}$. For large $m$ and all $k_0\\le k\\le m$ except at most $Cm^{3/4}$ of them, they are at least $e^{-sC}m^{as}-1$, where $a>0$, $C$ and $k_0$ depend only on $\\lambda$.")
r["notes"].append("The proof was written by an AI agent and read once in an internal report, before Lemma 11, the new Corollary 3 and the proof of the Poisson inequality were added.")
json.dump(r,open(d+"summary.json","w"),indent=1)
PY
grep -n ";" README.md summary.json; python3 -I -c 'import json;print(json.load(open("summary.json"))["result"])'
echo "
## Revision $(date -u +'%F %H:%M') UTC: headline moved from the correlator (log|y| already for a pair) to moments s<1. See out/log.md." >> ../notes.md; ls

description:
Make the scale statement exact and restore the disclosure
````

### TOOL RESULT  2026-12-24T00:50:56

````
Let $H=V+\lambda T$ be the dipolar model of the problem, with any real $\lambda\neq0$ and resolvent $G_z$. Suppose $H$ has pure point spectrum almost surely. Take the moments of $R^3|G_z(0,y)|$ of order $s\in(0,1)$, averaged over explicit boxes at distance $R=2^k$ and over the energy, at $\mathrm{Im} z=2^{-4m}$. For large $m$ and all $k_0\le k\le m$ except at most $Cm^{3/4}$ of them, they are at least $e^{-sC}m^{as}-1$, where $a>0$, $C$ and $k_0$ depend only on $\lambda$. So a uniform bound $\mathbb{E}|G_z(0,y)|^s\le C|y|^{-3s}$ for one $s\in(0,1)$, the decay of the hopping itself, excludes pure point spectrum. An isolated pair of sites satisfies such a bound, so the growth cannot come from isolated pairs. It is not known whether the bound holds for any $\lambda$, and it may fail in every phase. The question of the problem stays open.
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-24T00:50:58

Done.
