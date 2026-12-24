# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90770. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T22:44:59 to 2026-12-24T00:42:34.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T22:45:00

[Instruction text removed. It starts the work on PC-90770 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T22:45:02

````
command:
cd /WORK/PC-9005747; date -u; ls -la . input out 2>/dev/null; wc *.md; python3 -I /TOOLS/list_issues.py PC-9005747 | head -40; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-23T22:45:03

````
Wed Dec 23 22:45:02 UTC 2026
.:
total 92
drwxrwxr-x   7 user user  4096 Dec 23 22:44 .
drwxrwxr-x 281 user user 12288 Dec 23 22:38 ..
-rw-rw-r--   1 user user  6590 Dec 23 22:38 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 23 22:43 dl
drwxrwxr-x   2 user user  4096 Dec 23 22:31 input
drwxrwxr-x   2 user user  4096 Dec 23 22:38 out
-rw-rw-r--   1 user user  7629 Dec 23 22:38 notes_plan.md
-rw-rw-r--   1 user user  8710 Dec 23 22:44 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 22:37 probe
drwxrwxr-x   2 user user  4096 Dec 23 22:38 runs

input:
total 56
drwxrwxr-x 2 user user  4096 Dec 23 22:31 .
drwxrwxr-x 7 user user  4096 Dec 23 22:44 ..
-rw-rw-r-- 1 user user     2 Dec 23 22:31 accepted_results.json
-rw-rw-r-- 1 user user  6755 Dec 23 22:31 problem.json
-rw-rw-r-- 1 user user  1464 Dec 23 22:31 proposal_comments.md
-rw-rw-r-- 1 user user 22694 Dec 23 22:31 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 23 22:31 related_index.md
-rw-rw-r-- 1 user user     2 Dec 23 22:31 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 22:38 .
drwxrwxr-x 7 user user 4096 Dec 23 22:44 ..
-rw-rw-r-- 1 user user 1506 Dec 23 22:44 log.md
-rw-rw-r-- 1 user user 2058 Dec 23 22:44 sources.md
   53  1261  6590 notes_statement.md
   65  1391  7629 notes_plan.md
  112  1444  8710 notes_literature.md
  370  6110 35148 total
0 issue(s) name PC-9005747
[setup line removed]

## Main target
For the flat-band single-impurity Anderson model of the statement, for every U >= 0, real eps_d and Delta > 0: all limits (L, then beta, then D, then omega to 0+) exist, G(i omega) is never 0, Im Sigma(i0+) = 0, and n = 1/2 - (1/pi) arctan((eps_d + Re Sigma(i0+))/Delta).

## What counts as settled
A complete written proof of items 1 to 3 for all parameters and in the stated order of limits, or a proof of the exact negation. Weak coupling only, the symmetric point only, or D = infinity only are partial results and not the target.

## Routes

### Route A (best): occupation-path measure, exact phase identity, no broken spin symmetry
Write S(i omega) := 1 - 2i Delta G(i omega) for omega > 0. Items 2 and 3 are together equivalent to S(i0+) = exp(2 pi i n) with 0 < n < 1.
- A1. Positive path measure. Each spin species is a free fermion problem on an open chain (Lanczos form), so the law of the path n_sigma(t) is positive, and U enters as exp(-U int n_up n_down dt). G(i omega) is the average over the n_down path of the free propagator in the potential U n_down(t). Routine.
- A2. Correlation inequality. After n_down -> 1 - n_down the measure should satisfy FKG for every eps_d and Zeeman field b (height functions of the chain world lines, nearest-neighbour convex interaction). Routine, to be written with care. Signs checked by exact diagonalization.
- A3. No local moment. The limit b -> 0+ taken after beta -> infinity gives zero impurity magnetization M. This is the hardest step, see below. Open in the literature as far as I found, with a concrete idea for every sub-step.
- A4. Unique zero-temperature path law. FKG plus M = 0 makes the largest and smallest limit laws agree, so the beta -> infinity limit is unique and ergodic. Routine in the Ising style (monotone boundary conditions, M as the one-sided derivative of the ground-state energy). The bath replaces the usual DLR description, so this needs care.
- A5. Limit D -> infinity. The bound in
[... 5576 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:45:03

````
command:
cd /WORK/PC-9005747; head -c 9000 notes_statement.md; echo; echo =====; head -c 9000 notes_literature.md; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-23T22:45:03

````
# Brief for PC-9005747 (Friedel sum rule, Anderson impurity model)

## Exact statement
Source: `input/problem.json`, field `statement`, same text in `input/proposal_issue.md`.
- eps_k = -D + (2D/L)(k - 1/2), k = 1..L. U >= 0, eps_d real, Delta > 0, zero field, chemical potential 0.
- H = eps_d (n_up + n_dn) + U n_up n_dn + sum eps_k c^dag_k c_k + sqrt(2 D Delta/(pi L)) sum (c^dag_k d + d^dag c_k).
- G_{L,D,beta}(i w_n) = - int_0^beta dtau e^{i w_n tau} <d(tau) d^dag>, w_n = (2n+1) pi/beta, n >= 0. n_{L,D,beta} = <n_{d sigma}>.
- Limits in this order: (1) L -> inf at each n. (2) beta -> inf, with G_D(i omega) the limit along every beta_j -> inf and every m_j >= 0 with (2 m_j + 1) pi/beta_j -> omega > 0, the same for all sequences. (3) D -> inf.
- Sigma(i omega) = i omega - eps_d + i Delta - 1/G(i omega), omega > 0. Sigma(i0+) = limit omega -> 0+.
- Prove for all parameters: 1. all limits exist, G(i omega) != 0, Sigma(i0+) exists in C. 2. Im Sigma(i0+) = 0. 3. n = 1/2 - (1/pi) arctan((eps_d + Re Sigma(i0+))/Delta), arctan in (-pi/2, pi/2).
- The exact negation also settles it.
- Not allowed as assumptions: convergent bare or skeleton series beyond what is proved, a Luttinger-Ward functional, a vanishing Luttinger integral, a regular low-frequency expansion, completeness of Bethe states. Numerics and fixed-temperature results are not answers. If another regularization is used, its relation to this one must be proved.
- Step 2 must hold for every D > 0.

## Bar
- U = 0 is elementary: G = 1/(i omega + i Delta - eps_d).
- One-body scattering version: arXiv:1111.5939 (abstract).
- U > 0: no proof found (four web searches and the proposer's list).

## Proof plan with formulas
1. S(i omega) = 1 - 2i Delta G(i omega). At U = 0, S(i0+) = (eps_d + i Delta)/(eps_d - i Delta) = exp(2 pi i n). In general, S(i0+) = exp(2 pi i n) with 0 < n < 1 gives G(i0+)^{-1} = i Delta - Delta cot(pi n), that is Im Sigma = 0 and eps_d + Re Sigma = Delta cot(pi n), which is item 3.
2. Path measure. For each spin, bath plus level is an open chain after Lanczos, so the path n_sigma(t) has a positive law nu. Full law: nu(n_up) nu(n_dn) exp(-U int n_up n_dn) / Z, with eps_d and the field b included in nu.
3. G(i omega) = average over the n_dn path of the free propagator with potential U n_dn(t).
4. Wide band: nu has the Cauchy form (Delta/pi)^k prod |t_i - t_j|^{+-1}, + for equal kinks and - for opposite kinks. It needs a cutoff at short distance, since the kink rate grows like Delta log D.
5. Identity (T = 0): 2R int_0^inf e^{-2 R omega} S(i omega) d omega = E[exp(i int n(t) 2R/(t^2+R^2) dt)].
   Finite beta: <u,(1 - 2i Delta G_phi) u>/<u,u> = E_phi[exp(i int n W)], u_n = exp(-w_n R) for n >= 0, W(t) = (2 pi/beta) sum_k exp(-2 pi |k| R/beta) e^{2 pi i k t/beta}.
   It holds for each fixed potential phi(t), so it holds after averaging over the other spin. Origin: inserting psi_out(R) psi_in^dag(-R) multiplies the Cauchy product by prod ((z - t_j)/(w - t_j))^{+-1}, z = iR, w = -iR.
6. Ergodicity gives variance of int n W -> 0 as R -> inf, so the right side tends to exp(2 pi i n). Only a Cesaro decay of the truncated correlation is needed.
7. |S| <= 1 on Re omega > 0 and S is analytic there. Scaling limits of S(lambda omega) have Laplace transform const/s, so S(i omega) -> exp(2 pi i n).
8. Uniqueness of the T = 0 law from FKG (flip n_dn) and M = 0. With s1 = 2 n_up - 1 and s2 = 1 - 2 n_dn, U couples s1 and s2 ferromagnetically, b acts on s1 + s2, eps_d + U/2 acts on s1 - s2. The symmetry (s1, s2) -> (-s2, -s1) exchanges the largest and smallest laws at b = 0. M is the right derivative of the ground-state energy in b (up to sign and factor).
9. M = 0 by the logarithmic Mermin-Wagner argument:
   - C = S_d^+ + int h(nu x) S^+(x) dx, A = S_d^-, [C, A] = 2 S_d^z, [H, C] = nu B + field term of size b, B = spin current smeared with h'(nu x).
   - chi_AA(nu) >= c M^2/nu for b <= nu <= 1 needs <{B, B^dag}> <= const. The C C^dag susceptibility is then O(1/nu) by using the
[... 11306 more characters cut ...]
````

## ASSISTANT  2026-12-23T23:18:07

I have a new route for the crux (no local moment), so I am saving it to the notes before going on.

### TOOL CALL Bash  2026-12-23T23:18:17

````
command:
cd /WORK/PC-9005747; date -u; cat > notes.md <<'E'
# NOTES (working memory) session start 2026-12-23 22:45 UTC
## Main discovery: M=0 by a Goldstone argument (replaces plan step A3, works at every finite D)
Notation: bath field on k in (-D,D) (L=inf), f0 = const, V d^+ c(f0)+h.c., Omega = GNS ground state at b=0 obtained as b->0+ limit (law P_+).
chi^2+chi~^2=1, chi smooth cutoff in |k|<D/2, h_R(x)=h(x/R) smooth, =1 near 0.
Q_R^a = S_d^a + c^+ [chi h_R chi + chi~ h_R chi~] c (a = +,-,z).
1. in/out fields: c_out/in(f)=norm lim (Cook, trivially convergent as ||d||<=1, f in C_c^inf(-D,D)). Covariant, CAR, and H>=0 => Omega is vacuum for both.
2. For x>=1: c[chi delta_x] = c_out + e(x), ||e(x)||<=C_N(1+x)^-N. (x<=-1: c_in.) So ||(Q_R-Q_1)Omega|| <= C uniformly in R
   (free variance = H^{1/2} norm of h_R-h_1 on each half line, bounded). Edge part |k|>D/4 by pull-through c_k Omega=-V(H+k)^{-1}d Omega.
   => sup_R ||Q_R^a Omega|| < inf (a=z after subtracting the mean).
3. ||[H,Q_R]Omega|| -> 0. So weak limits of Q_R^{+-}Omega are zero-energy vectors y with spin -+1.
   2M = <Q^-Om,S_d^- Om>-<S_d^+Om,Q^+Om>. If M != 0 then some y != 0 : a second ground state in the same GNS space.
4. Q^z_{R'} Omega -> (m/2) Omega weakly (sector S^z=0 has unique zero vector by ergodicity of P_+ ???check), so on y Q^z -> m/2 -+ 1.
   FKG for heights (law of y between P_- and P_+): m/2-1 >= -m/2 => m>=1.
5. But m <= N_free(eps)-N_free(eps+U) < 1 (given the n_dn path, the up charge is monotone in the potential 0<=U n_dn<=U), N_free(e)=1/2-arctan(e/Delta)/pi.
   Contradiction => M=0. The free spin (Delta=0) and ferro Kondo are correctly NOT excluded: there m=1 allowed.
Heights must be nonneg combos: chain basis of the flat band = Legendre polynomials; K=exp(-Leg/R^2) is diagonal kappa_j=exp(-j(j+1)/R^2), K f0=f0.
## Other steps
- FKG => superadditivity: E_beta[exp(d int_0^T f)] <= exp(T(p_beta(d)-p_beta(0))) for increasing f, beta=kT. Gives ergodicity of P_+.
- D=inf: exact unimodular identity (Cauchy), Friedel by ergodicity (plan A6-A8).
## OPEN TECHNICAL POINTS
(a) limit beta->inf independent of the sequence beta_j (laws along different sequences are not FKG comparable). Need p_beta(b, delta f) to converge: near-additivity of log Z_imp.
(b) D->inf at T=0: uniqueness, uniform in D (compactness along D_n, same Goldstone argument at D=inf).
(c) smoothed charge: chain-diagonal kernel vs chi h_R chi kernel; make them the same or compare.
E
````

### TOOL RESULT  2026-12-23T23:18:17

````
Wed Dec 23 23:18:17 UTC 2026
````

## ASSISTANT  2026-12-23T23:24:51

The Goldstone idea holds up. The remaining gap is that the limit must not depend on the sequence beta_j, and I found a way through it. Saving that before I verify anything.

### TOOL CALL Bash  2026-12-23T23:24:56

````
command:
cd /WORK/PC-9005747; date -u; cat >> notes.md <<'E'
## Point (a): independence of the sequence beta_j. Idea found (2D domination)
- Impurity free energy F_beta converges: replace the bath by L levels, Lambda_theta=(1-theta)Lambda_L+theta Lambda, |G|<=1/|w-Im Lambda| (Mori/Schur), error int dw log(1/w)=O(D/L) UNIFORM in beta. Good for energies, NOT enough for laws/G (G is not a derivative of a convex function).
- Laws: chain world lines (sites 0..inf) are a LOCAL 2D Gibbs measure (hop rates t_j), heights h_j(t) anchored h=0 at left. Any two limit laws P,P' (sequences beta_j, beta'_j) are Gibbs for the same local specification.
- Compare P with P'_eps (up chemical potential +eps, down -eps on ALL sites). On the column j=R: h_R <= h'_R except on a time set of density <= exp(-c R log R)
  (given n_dn path, h_up <= free one; free number at equal time = sum of independent Bernoulli with variance ~log R).
  N''=max(N,N'_eps): strip law monotone in the boundary column; strip law with N'' versus N' : relative entropy density <= poly(R) exp(-cR log R) -> 0.
  Donsker-Varadhan: E_P f <= (1/d)[p'_eps(d)-p'_eps(0)] + small, by Jensen over N' and superadditivity (FKG).
- So P <= P'_+ := lim_{eps->0+} P'_eps for any two sequences, hence P_+ is the same for all sequences, and M(P_+)=0 => all laws equal.
- TODO: use the eps-field (or b-field) consistently in the Goldstone step; do D->inf (b) with a similar domination or directly compactness.
E
````

### TOOL RESULT  2026-12-23T23:24:56

````
Wed Dec 23 23:24:56 UTC 2026
````

## ASSISTANT  2026-12-23T23:34:31

The full proof chain now closes on paper, and both limit problems have short solutions. I am recording it in detail before I test the lemmas.

### TOOL CALL Bash  2026-12-23T23:34:44

````
command:
cd /WORK/PC-9005747; date -u; cat >> notes.md <<'E'
# FULL PROOF OUTLINE (supersedes the above where different)
Order on paths: (n_up, -n_dn) and heights (h_j,up, -h_j,dn). Chain = Lanczos form, site 0 = d, sites>=1 = bath (Legendre chain), hops t_j>0.
f = bounded increasing functional of finite time range of chain-height paths. p_beta(delta)=(1/beta)log(Z[tilt exp(delta int f)]/Z_bath), convex in delta (all real) and in fields b.
L1 FKG for heights (lattice condition, local weights). Conditional on n_dn path: up law monotone (decreasing) in potential phi=U n_dn. Also bath-only <= Q_up <= 1+bath-only (eps->+-inf).
L2 lim_beta p_beta(delta) EXISTS for every tilt f, every D: (i) remove bath modes |eps|<lam: error <= C sqrt(lam), since ||V_low||=C sqrt(lam) and
   trace Hoelder + entrywise positivity handles the tilt (blocks T_f with exp(-C)e^{-H}<=T_f<=exp(C)e^{-H} entrywise). (ii) gapped bath -> finitely many levels, dK<=eta e^{-lam tau/2},
   |G_theta|<=C by Hoelder, uniform in beta. (iii) finite system: limit trivial.
L3 p_D(delta)-p_D(0) is Cauchy as D->inf uniformly in beta (f of the n_0 path only): d/dD = (Delta/pi) sum int e^{-D tau}[W_delta-W_0], W=W_> + W_<, W(0)=1, |W(tau)-1|<=C tau(1+log(D/tau)..)
   from the linear bath equation of motion + kink rate <= C(1+log D) (log-convexity in log Delta).
L4 No moment, uniform: b->0 gives <S_j^z>->0 (j fixed, D fixed) and M_D(b)->0 uniformly in D>=D0. Proof in GNS space (or ultraproduct over D_n,b_n), K>=0, P=proj on ker K:
   z-part: Q_R=S^z-type sum kappa_j n_j, chain diagonal. <Qx,KQx>=1/2<[Q,[K,Q]]>=O(sum t_j (dkappa)^2)->0 for x in ker K. ||Q_R x|| bounded by L1 sandwich.
     C=w-lim P Q_R P. On span of C_t..C_t Omega spectrum of C in [-(1-c)/2,(1-c)/2] (time averages + sandwich by static free laws phi=0, phi=U), 1-c=N_free(eps)-N_free(eps+U).
     X=P S_d^- P: C X = X(C-1). So x=P S^-Omega has C <= (1-c)/2-1; but sandwich for the inserted law gives <x,Cx> >= -(1-c)/2 |x|^2. So P S^{-+}Omega=0.
   pm-part: Q_R^{pm} with kernel chi h_R chi + chi~ h_rho chi~; ||Q_R Om||<=C by in/out fields; K Q_R Om->0; so Q_R^{pm}Om -> ker K weakly, and
     2M=<Q_R^- Om,S^- Om>-<S^+Om,Q_R^+ Om> -> 0.
L5 Uniqueness: P limit law, Q limit of tilted laws delta->0+, Q>=P, E_Q s<= [p(b)-p(0)]/b -> 0 => Q=P (strict order + equal means) => E_P f = p'(0): independent of sequence. Same for D->inf.
   At finite D use all chain heights => state on neutral local algebra unique => omega_D unique => G_D(i w) by spectral measures (weak convergence).
L6 D=inf: exact identity 2R int e^{-2Rw}S(iw)dw=E exp(i int n W_R). LD: E_P e^{delta int_0^T f}<=e^{T(p(delta)-p(0))} (association) => time averages concentrate => S(i0+)=e^{2 pi i n}, 0<n<1.
E
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M UTC'): complete proof plan found. New route for the absence of a moment: SU(2) charges on slowly growing regions, zero-energy vectors, and an occupation sandwich. The earlier logarithmic Mermin-Wagner sketch was dropped because it would also apply to a free spin.
E
tail -5 out/log.md; cat out/sources.md | head -30; ls probe runs dl
````

### TOOL RESULT  2026-12-23T23:34:44

````
Wed Dec 23 23:34:44 UTC 2026
- 2026-12-23 22:38 UTC: wrote the plan. Verdict: attempt.
- 2026-12-23 22:44 UTC: prior-work search done. Web searches, arXiv papers, Zenodo, GitHub and the public issue search show no proof for U > 0. Closest is the Langreth argument, which uses the Luttinger-Ward functional.
- 2026-12-23 22:44 UTC: found a problem in the sketched no-local-moment argument. As written it would also apply to a free spin (Delta = 0), where the moment stays. The argument needs Delta > 0 in another place. Not resolved.
- 2026-12-23 22:44 UTC: found that the 1988 paper on the 1/r^2 Ising chain calls the energy-entropy mechanism insufficient. The fallback route needs a check.
- 2026-12-23 23:34 UTC: complete proof plan found. New route for the absence of a moment: SU(2) charges on slowly growing regions, zero-energy vectors, and an occupation sandwich. The earlier logarithmic Mermin-Wagner sketch was dropped because it would also apply to a free spin.
# Sources opened
- https://arxiv.org/abs/1710.02948 (Oguri, Hewson). Read: model section up to the phase-shift equation. Took: Hamiltonian, wide-band condition, Green's function and phase-shift conventions, statement of the Friedel sum rule.
- https://arxiv.org/abs/1703.01807 (Curtin, Nishikawa, Hewson, Crow). Read: abstract and passages found by the word Friedel. Took: role of the Luttinger integral, a case where it is not zero.
- https://arxiv.org/abs/1111.5939 (Kohmoto, Koma, Nakamura). Read: abstract. Took: the one-body rule is proved for potential scattering.
- https://arxiv.org/abs/1003.1867 (Kopietz and others). Read: abstract. Took: scope of the Ward-identity derivation.
- https://comptes-rendus.academie-sciences.fr/physique/item/10.1016/j.crhy.2015.12.005.pdf (Georges 2016). Read: Appendix B. Took: the Langreth argument, its use of the Luttinger-Ward functional and the anomaly remark.
- https://www.math.ucla.edu/~lchayes/lchayes_website_folder/v_old_publications_folder/accn.pdf (Aizenman, Chayes, Chayes, Newman 1988). Read: abstract and pp. 6-7. Took: bound on the magnetization jump, limits of the energy-entropy argument.
- https://arxiv.org/abs/2011.04642 (Duminil-Copin, Garban, Tassion). Read: Section 1, Theorems 1 and 4, Corollary 5. Took: beta M^2 >= 1 when M > 0.
- https://arxiv.org/abs/2501.19362 (Betz, Hinrichs, Kraft, Polzer). Read: parts of the introduction and the end of Section 3. Took: summary of the 1989 results of Spohn, remark on boundary conditions.
- https://arxiv.org/abs/2611.07933 (Africani, Essl, Toschi, Fabrizio). Read: abstract and passages found by word search. Took: the Luttinger integral is a zero-frequency boundary term.
- https://arxiv.org/abs/1506.04381 (Benfatto, Gallavotti, Jauslin). Read: abstract. Took: Kondo effect proved in a hierarchical model.
- https://arxiv.org/abs/0807.0073. Read: Section II.2.1. Took: the Fermi-liquid ground state is an assumption there.
- https://arxiv.org/abs/cond-mat/0608473. Read: abstract and introduction. Took: a derived multiorbital form of the rule.
dl:
pdf1
web1
web2

probe:
cauchy_identity.py
ed_correlations.py
pauli_kernel.py

runs:
cauchy.log
ed.log
pauli.log
````

### TOOL CALL Bash  2026-12-23T23:41:04

````
command:
cd /WORK/PC-9005747; date -u; cat >> notes.md <<'E'
# CORRECTIONS / DETAILS (checked on paper 23:50)
- ERROR FOUND: sup_R||Q_R^{+-}Omega||<inf is NOT provable by in/out fields (H^{1/2} norm of plateau [1,R] with edge scale 1 grows like log R). Replacement for the pm part:
  K(q_R+eta_R)=currents_R Omega, ||eta_R||<=C_N R^-N, q_R=w-lim_{rho} Q_{R,rho}Omega. Spectrally 1_{dE}(currents) = E-independent vectors times g(ER): 
  <y_R,S^-Om>=int_{E>0} E^{-1}[g(ER) alpha - conj g(ER) beta](dE), g(s)=-int_0^inf h'(y)e^{isy}dy, g(0)=1, g(inf)=0,
  alpha/beta = spectral measures <1_{dE} j_out/in(0)Om,S^-Om>, |alpha(A)|<= (C int_A E dE)^{1/2} mu(A)^{1/2}.
  E^{-1}(alpha-beta) finite near 0 (from one fixed R0). Re part ->0 by dominated convergence, Im part <= C mu((0,delta])^{1/2}+o(1). Atom at 0 absent by z-part. So M=0.
- z part simplified, NO spectral theory: F=lim_T <S^-Om,e^{-TK}S^-Om>=|x|^2, x=P S^-Om.
  a_R=<x,Q_R x> >= -theta_R F, b_R=<S^-Om,P S^- P Q_R Om> <= theta_R F (path law with inserted S^-, sandwich by static free laws phi=0,U),
  a_R-b_R -> -F ([Q_R,S^-]=-S^-, weak convergence (1-P)Q_R x->0). 2 theta=N(eps)-N(eps+U)<1 => F=0.
  Q_R=(1/2)sum kappa_j(n_up-n_dn), kappa_j=(1-j/R)_+. Energy: <Qx,KQx>=(1/2)<x,[Q,[K,Q]]x> <= C max(t)/R.
  Second moment: sandwich between bath-only -1/2,+1/2; Var_bath<=C since |P_ij|<=C/|i-j| (Legendre).
  Mean: Tr kappa(P_e-1/2)=(1/2pi)int G_d(iw)[1+v^2 sum kappa_j u_{j-1}(iw)^2]dw, u_j ~ sqrt(2j+1) Q_j(iw/D), alternating partial sums bounded
  (Heine formula Q_j(iy)=(-i)^{j+1}int (y+sqrt(1+y^2)cosh th)^{-j-1}dth). Limit N(e)-1/2, N(e)=1/2-arctan(e/Delta)/pi.
  Site j insertions: use sigma_j^- with the finite string (local), entrywise |c-string| bound => P S_j^- Om=0.
  Low-energy lemma: free Fock space, unit vectors with energy ->0 look like the vacuum on local observables.
- Uniform in D: ultraproduct of the GNS spaces along (D_n,b_n), R=rho D_n, x=[e^{-T_n K_n}S^-Om_n], T_n->inf slowly.
E
````

### TOOL RESULT  2026-12-23T23:41:04

````
Wed Dec 23 23:41:04 UTC 2026
````

### TOOL CALL Bash  2026-12-23T23:45:29

````
command:
cd /WORK/PC-9005747; date -u; cat >> notes.md <<'E'
# FINAL PROOF STRUCTURE (23:55) -- replaces L2, L5(a), L6 above
S3 Forced-plus ground states (finite D). Fock space F=impurity x bath vacuum Fock, H(b) bounded below, phi=|up>x vac, psi_T=e^{-TH}phi. E(b)=inf spec H(b) (concave).
   P^{T,+}: law with s=+ (n_up=1,n_dn=0) forced outside [-T,T] = <phi e^{-2TH} phi> path law. Decreasing in T (FKG). P_max(b)=lim. omega_max=lim <psi_T,.psi_T>/|psi_T|^2 is a ground state.
   -(1/2T)log<phi e^{-2TH}phi> -> E(b): inf supp mu_phi = inf spec: local vectors B phi compared entrywise by box editing, kink number tail (kappa^m/m!), M=eta T.
   So E_{Pmax(0)} s <= (E(0)-E(b))/b <= E_{Pmax(b)}s -> 0 (Theorem no moment). Same for h_j,up-h_j,dn, all j.
S5 Any thermal limit law P (b=0, any beta_j): P_beta <= P_beta(.|forced plus outside [-T,T]) -> P^{T,+}. So P_min<=P<=P_max, means equal => P unique on all chain heights => state unique => G_D(iw), n_D.
   NO thermodynamic limit of tilted pressures needed for (a).
S6 D->inf: circle beta=2N l_beta, block tilts f (reflection symmetric, increasing, Lipschitz in L^1 of the n_0 path). Trace Hoelder + entrywise: Z[ins]<=e^{2m|d||f|}prod|A_i| Z.
   d/dD log Z=(Delta/pi)/(1+e^{-beta D}) sum_s int int e^{-D tau}[W_> + W_<], |W_>+W_< -1|<=C tau(1+sqrt D) (kink operator norm v~sqrt D). So p_{beta,D}(d)-p_{beta,D}(0) is Cauchy, error D^{-1/2}, uniform in beta.
   Xi_D(d)=ultrafilter-lim_beta; E_Q f=Xi_inf'(0) for each limit law Q of P_{D_n} (order + uniform no-moment). LLN from association: E e^{d F_T}<=e^{T Xi(d)}.
S7 Identity for every D by a gauge transformation: e^{i int n W} = potential iW; d->e^{i alpha}d, alpha'=W, e^{i alpha}=(t-iR)/(t+iR):
   K(t-t')(e^{i(alpha(t)-alpha(t'))}-1) = rank one (D=inf part) + short range O(e^{-D|tau|}) => E_{P_D}[exp(i int n W_R)] = 2R int e^{-2Rw}S_D(iw)dw + O_R(1/D). Periodic version with sines.
   LLN => S(i0+)=e^{2 pi i n}. N(eps+U)<=n<=N(eps), so 0<n<1. Im G<0 since spectral mass is tight: mu(|E|>y)<=C/y.
No Cauchy determinants, no strip argument needed.
E
cat probe/cauchy_identity.py | head -40; tail -5 runs/cauchy.log; /TOOLS/python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 -c "import numpy,scipy,sys;print(sys.version,numpy.__version__,scipy.__version__)"
````

### TOOL RESULT  2026-12-23T23:45:29

````
Wed Dec 23 23:45:29 UTC 2026
# Wide band, one spin species, arbitrary time-dependent real potential phi(t) on a circle of length beta.
# LHS = <u,(1-2i Delta G_phi)u>/<u,u>, u_n=exp(-w_n R), n>=0,  G_phi=(i w + i Delta sgn w - eps - phi)^-1
# RHS = E_phi[exp(i int n(t) W(t) dt)], W = periodic Poisson kernel, int W = 2 pi
#     = exp(i pi) det(M - iW... )/det(M) with symmetric frequency cutoff (n-1/2 convention)
import numpy as np
def test(beta,Delta,eps,R,modes,N):
    n=np.arange(-N,N); w=(2*n+1)*np.pi/beta
    M0=np.diag(1j*w+1j*Delta*np.sign(w)-eps).astype(complex)
    d=n[:,None]-n[None,:]
    phi=np.zeros_like(M0)
    for k,a in modes.items():
        phi+=a*(d==k)+(np.conj(a)*(d==-k) if k else 0)
    M=M0-phi
    G=np.linalg.inv(M)
    u=np.where(w>0,np.exp(-np.clip(w,0,None)*R),0)
    out={}
    lhs=1-2j*Delta*(u@G@u)/(u@u)
    What=(2*np.pi/beta)*np.exp(-2*np.pi*np.abs(d)*R/beta)
    for s in (1,-1):
        # weight exp(-int phi n) -> exp(-int (phi - i s W) n)
        s1,l1=np.linalg.slogdet(M+1j*s*What); s0,l0=np.linalg.slogdet(M)
        out[s]=np.exp(1j*s*np.pi)*s1/s0*np.exp(l1-l0)
    return lhs,out
rng=np.random.default_rng(1)
for (beta,Delta,eps,R) in [(10,1,.7,.5),(10,1,.7,2.),(20,.6,-1.1,1.),(20,.6,-1.1,4.)]:
    modes={0:rng.normal()}
    for k in range(1,6): modes[k]=rng.normal()+1j*rng.normal()
    for N in (100,200,400,800):
        l,o=test(beta,Delta,eps,R,modes,N)
        print(beta,Delta,eps,R,N,'LHS',np.round(l,5),'RHS+',np.round(o[1],5),'RHS-',np.round(o[-1],5))
20 0.6 -1.1 1.0 800 LHS (-0.36503-0.67603j) RHS+ (-0.37203-0.67581j) RHS- (-0.37203+0.67581j)
20 0.6 -1.1 4.0 100 LHS (-0.62791+0.61962j) RHS+ (-0.68027+0.57737j) RHS- (-0.68027-0.57737j)
20 0.6 -1.1 4.0 200 LHS (-0.62791+0.61962j) RHS+ (-0.65497+0.59859j) RHS- (-0.65497-0.59859j)
20 0.6 -1.1 4.0 400 LHS (-0.62791+0.61962j) RHS+ (-0.64162+0.60917j) RHS- (-0.64162-0.60917j)
20 0.6 -1.1 4.0 800 LHS (-0.62791+0.61962j) RHS+ (-0.63481+0.61442j) RHS- (-0.63481-0.61442j)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3
````

### TOOL CALL Bash  2026-12-23T23:45:36

````
command:
cd /WORK/PC-9005747; mkdir -p out/src out/runs; cat > out/src/ed_checks.py <<'E'
# Exact diagonalization tests of lemmas used in the proof (small chains, both spins, thermal circle).
import numpy as np, itertools, sys
from scipy.linalg import expm
rng=np.random.default_rng(1)
def ops(M):
    sz=np.diag([1.,-1.]); a=np.array([[0,1.],[0,0]]); I=np.eye(2)
    out=[]
    for j in range(M):
        m=np.array([[1.]])
        for i in range(M): m=np.kron(m, sz if i<j else (a if i==j else I))
        out.append(m)
    return out
def model(S,eps,U,b,v,t):
    # S = sites per spin; order: up chain 0..S-1 then down chain 0..S-1 ; hopping sign negative => nonneg off-diagonal of -H
    c=ops(2*S); H=np.zeros((4**S,)*2)
    n=[x.T@x for x in c]
    for s in range(2):
        o=s*S
        H+= (eps-(b if s==0 else -b))*n[o]
        for j in range(S-1):
            h=v if j==0 else t[j-1]
            H-= h*(c[o+j].T@c[o+j+1]+c[o+j+1].T@c[o+j])
    H+=U*n[0]@n[S]
    return H,c,n
bad=0; worst=1; badm=0
for trial in range(40):
    S=int(rng.integers(2,4)); eps=rng.uniform(-3,2); U=rng.uniform(0,6); v=rng.uniform(.3,2); t=rng.uniform(.3,1.5,S)
    H,c,n=model(S,eps,U,0.0,v,t); beta=rng.uniform(1,8)
    w,V=np.linalg.eigh(H)
    E=lambda x:(V*np.exp(-x*(w-w[0])))@V.T
    hu=[sum(n[:j+1]) for j in range(S)]; hd=[-sum(n[S:S+j+1]) for j in range(S)]
    hs=hu+hd; Z=np.trace(E(beta))
    for A in hs:
        for B in hs:
            tau=rng.uniform(0,beta)
            cov=np.trace(E(beta-tau)@A@E(tau)@B)/Z-np.trace(E(beta)@A)*np.trace(E(beta)@B)/Z**2
            worst=min(worst,cov); bad+=cov<-1e-10
print('FKG two-time height covariances: violations',bad,'min',worst)
E
sed -i 's/^#.*Exact/# Exact/' out/src/ed_checks.py; OMP_NUM_THREADS=2 /TOOLS/python3 -I out/src/ed_checks.py
````

### TOOL RESULT  2026-12-23T23:45:37

````
FKG two-time height covariances: violations 0 min 1.0661027616265528e-10
````

### TOOL CALL Bash  2026-12-23T23:56:54

````
command:
cd /WORK/PC-9005747; date -u; python3 -I /TOOLS/list_issues.py PC-9005747 | tail -3; python3 -I /TOOLS/list_issues.py --comments 5747 2>&1 | tail -5 | cut -c1-600
grep -n -i -A12 "statement\|question" notes_statement.md | cut -c1-400 | head -50
cat >> notes.md <<'E'
# REVISED FINAL STRUCTURE (00:10) -- supersedes S3 above (forced-plus dropped: inf supp gap)
A. Order: heights (h_up,-h_dn), insertions of S^-,S^+,d,d^dag allowed (shifts of all columns).
B. Tilted pressures p(f,b) converge in beta (cylinder increasing reflection-symmetric f of n_0 paths, block length l_j=beta_j/N_j, N_j even). (i) low modes: C sqrt(lam) by Hoelder, (ii) high modes: L1 norm of kernel change, (iii) finite system. Only n_0 paths needed: the n_0 law determines the state on the neutral algebra (iterated commutators of n_0 generate it) => G_D.
C. No moment, D_n>=D0,b_n->0. z part with kappa_j=r^j, 1-r=1/(rho D). Sum (2j+1)(-r)^j q_j^2 = int int (X-r)/(X+r)^2 bounded by pi^2/4, limit trivial. Order of limits: n->inf with T_n->inf slowly at fixed rho, then rho->inf, s=sqrt(rho): |<y,(1-e^{-sK})z>|<=sqrt(s)|K^{1/2}y||z|.
   pm part for the weak* limit state omega on CAR(C+L2(R)) (dynamics converges strongly, D=inf allowed). y_R = "S_tot - B_out - B_in" with exact in/out bilinears chi w chi. K y_R = -currents exactly. Edge |k|>c: pull-through, |c_dn(k')c_up(k)Omega|<=g^2(1/k+1/k')/(k+k').
D. d_D of log(Z_f/Z_0)/beta <= C(1+sqrt D)/D^2.  Xi_D -> Xi_inf uniformly in (f,b).
E. Phase identity on the circle for finite D, error e^{C/D}-1 (expand around K^alpha, not K). LLN by association. S_lambda(w)=S(lambda w) normal family => S(i0+)=e^{2 pi i n}.
Sigma_D = U n + (w,(z-L')^{-1}w), |w|<=U => bounds, G nonzero.
E
````

### TOOL RESULT  2026-12-23T23:56:56

````
Wed Dec 23 23:56:54 UTC 2026
0 issue(s) name PC-9005747
Schuture, 2026-12-23T18:55:36Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so th

1 comment(s) on #5747
3:## Exact statement
4:Source: `input/problem.json`, field `statement`, same text in `input/proposal_issue.md`.
5-- eps_k = -D + (2D/L)(k - 1/2), k = 1..L. U >= 0, eps_d real, Delta > 0, zero field, chemical potential 0.
6-- H = eps_d (n_up + n_dn) + U n_up n_dn + sum eps_k c^dag_k c_k + sqrt(2 D Delta/(pi L)) sum (c^dag_k d + d^dag c_k).
7-- G_{L,D,beta}(i w_n) = - int_0^beta dtau e^{i w_n tau} <d(tau) d^dag>, w_n = (2n+1) pi/beta, n >= 0. n_{L,D,beta} = <n_{d sigma}>.
8-- Limits in this order: (1) L -> inf at each n. (2) beta -> inf, with G_D(i omega) the limit along every beta_j -> inf and every m_j >= 0 with (2 m_j + 1) pi/beta_j -> omega > 0, the same for all sequences. (3) D -> inf.
9-- Sigma(i omega) = i omega - eps_d + i Delta - 1/G(i omega), omega > 0. Sigma(i0+) = limit omega -> 0+.
10-- Prove for all parameters: 1. all limits exist, G(i omega) != 0, Sigma(i0+) exists in C. 2. Im Sigma(i0+) = 0. 3. n = 1/2 - (1/pi) arctan((eps_d + Re Sigma(i0+))/Delta), arctan in (-pi/2, pi/2).
11-- The exact negation also settles it.
12-- Not allowed as assumptions: convergent bare or skeleton series beyond what is proved, a Luttinger-Ward functional, a vanishing Luttinger integral, a regular low-frequency expansion, completeness of Bethe states. Numerics and fixed-temperature results are not answers. If another regularization is used, its relation to this one must be proved.
13-- Step 2 must hold for every D > 0.
14-
15-## Bar
16-- U = 0 is elementary: G = 1/(i omega + i Delta - eps_d).
````

### TOOL CALL Bash  2026-12-23T23:57:05

````
command:
cd /WORK/PC-9005747; cat > probe/t1.py <<'E'
# numerical attack on lemmas of the z part, free-fermion side (Legendre chain)
import numpy as np
def chain(e,Delta,D,M):
    j=np.arange(1,M); off=np.concatenate([[np.sqrt(2*D*Delta/np.pi)],D*j/np.sqrt(4*j*j-1.)])
    h=np.diag(off,1); h=h+h.T; h[0,0]=e; return h
def proj(h):
    w,V=np.linalg.eigh(h); V=V[:,w<0]; return V@V.T
N=lambda e,D:.5-np.arctan(e/D)/np.pi
M=1600
for (eps,U,Del,D) in [(-1,2,.5,1.),(-1,2,.5,5.),(-1.5,4,.3,20.),(.3,3,1,2.)]:
    P0=proj(chain(eps,Del,D,M)); P1=proj(chain(eps+U,Del,D,M))
    d=np.diag(P0-P1)
    for q in (20,80,200):
        r=1-1/q; k=r**np.arange(M+0); 
        k=k[:len(d)]
        var=.5*np.sum((k[:,None]-k[None,:])**2*P0**2)
        print(eps,U,Del,D,'R',q,'Tr',round(float(k@d),5),'limit',round(N(eps,Del)-N(eps+U,Del),5),'var',round(float(var),3))
Pb=proj(chain(0,1,1.,1601)[1:,1:]); i=np.arange(1600); dd=np.abs(i[:,None]-i[None,:])
print('max |P_ij||i-j|',(np.abs(Pb)*dd)[:800,:800].max())
E
OMP_NUM_THREADS=3 python3 -I probe/t1.py
cat > probe/t2.py <<'E'
# second-order Friedel check at D=inf: ImSigma2(i0)=0 and int G0^2 (Sigma2(iw)-Sigma2(0)) dw = 0
import numpy as np
from scipy.integrate import quad
def run(e,Del):
    # tau grid by exponential map, energies by tan map
    x,wx=np.polynomial.legendre.leggauss(400)
    th=(x+1)*np.pi/4; 
    E=np.tan(th)**2; wE=wx*np.pi/4*2*np.tan(th)/np.cos(th)**2
    rho=lambda E:Del/np.pi/((E-e)**2+Del**2)
    s,ws=np.polynomial.legendre.leggauss(1200); u=(s*22)-2; tau=np.exp(u); wt=ws*22*tau
    Gp=np.array([np.sum(wE*rho(E)*np.exp(-E*t)) for t in tau]); Gm=np.array([np.sum(wE*rho(-E)*np.exp(-E*t)) for t in tau])
    # Sigma2(tau>0) = -Gp^2 Gm, Sigma2(-tau)= +Gm^2 Gp
    sp=-Gp**2*Gm; sm=Gm**2*Gp
    S=lambda w:np.sum(wt*(np.exp(1j*w*tau)*sp+np.exp(-1j*w*tau)*sm))
    S0=S(0.); 
    G0=lambda w:1/(1j*w-e+1j*Del)
    v=lambda z:(lambda w:2*(G0(w)**2*(S(w)-S0)).real*np.exp(z))(np.exp(z))
    I=quad(v,-14,9,limit=200,epsabs=1e-9)[0]; I2=quad(lambda z:2*(G0(np.exp(z))**2).real*np.exp(z),-14,14,limit=200)[0]
    return S0,I/(2*np.pi),I2/(2*np.pi)*abs(S0)
for e,D in [(-.7,.5),(.4,1.),(1.5,.6)]: print(e,D,run(e,D))
E
OMP_NUM_THREADS=2 python3 -I probe/t2.py
````

### TOOL RESULT  2026-12-23T23:57:10

````
Traceback (most recent call last):
  File "/WORK/PC-9005747/probe/t1.py", line 16, in <module>
    var=.5*np.sum((k[:,None]-k[None,:])**2*P0**2)
                  ~~~~~~~~~~~~~~~~~~~~~~~~^~~~~~
ValueError: operands could not be broadcast together with shapes (1600,1600) (1601,1601) 
/WORK/PC-9005747/probe/t2.py:18: IntegrationWarning: The maximum number of subdivisions (200) has been achieved.
  If increasing the limit yields no improvement it is advised to analyze 
  the integrand in order to determine the difficulties.  If the position of a 
  local difficulty can be determined (singularity, discontinuity) one will 
  probably gain from splitting up the interval and calling the integrator 
  on the subranges.  Perhaps a special-purpose integrator should be used.
  I=quad(v,-14,9,limit=200,epsabs=1e-9)[0]; I2=quad(lambda z:2*(G0(np.exp(z))**2).real*np.exp(z),-14,14,limit=200)[0]
-0.7 0.5 (np.complex128(0.0333075512588468+0j), -1.3249305937691022e-06, np.float64(-0.007163591568300761))
0.4 1.0 (np.complex128(-0.015752635252640694+0j), 6.2449169232771e-07, np.float64(-0.004322596274582991))
1.5 0.6 (np.complex128(-0.01500581752781852+0j), 5.925293354970933e-07, np.float64(-0.0010980431231290503))
````

### TOOL CALL Bash  2026-12-23T23:57:13

````
command:
cd /WORK/PC-9005747; sed -i 's/k=r\*\*np.arange(M+0); /k=r**np.arange(len(d))/; s/^        k=k\[:len(d)\]$//' probe/t1.py; sed -i 's/i=np.arange(1600)/i=np.arange(len(Pb))/' probe/t1.py; OMP_NUM_THREADS=4 python3 -I probe/t1.py
````

### TOOL RESULT  2026-12-23T23:57:18

````
-1 2 0.5 1.0 R 20 Tr 0.71217 limit 0.70483 var 0.05
-1 2 0.5 1.0 R 80 Tr 0.72038 limit 0.70483 var 0.05
-1 2 0.5 1.0 R 200 Tr 0.74194 limit 0.70483 var 0.049
-1 2 0.5 5.0 R 20 Tr 0.70958 limit 0.70483 var 0.057
-1 2 0.5 5.0 R 80 Tr 0.71995 limit 0.70483 var 0.052
-1 2 0.5 5.0 R 200 Tr 0.74191 limit 0.70483 var 0.05
-1.5 4 0.3 20.0 R 20 Tr 0.90064 limit 0.89915 var 0.057
-1.5 4 0.3 20.0 R 80 Tr 0.90429 limit 0.89915 var 0.053
-1.5 4 0.3 20.0 R 200 Tr 0.91181 limit 0.89915 var 0.05
0.3 3 1 2.0 R 20 Tr 0.31063 limit 0.31357 var 0.055
0.3 3 1 2.0 R 80 Tr 0.29807 limit 0.31357 var 0.051
0.3 3 1 2.0 R 200 Tr 0.27443 limit 0.31357 var 0.05
max |P_ij||i-j| 0.6159840384317947
````

### TOOL CALL Bash  2026-12-23T23:57:28

````
command:
cd /WORK/PC-9005747; cat > probe/t3.py <<'E'
# order with insertions, static sandwich, tilted Hoelder bound, by exact diagonalization
import numpy as np
rng=np.random.default_rng(7)
def cops(M):
    sz=np.diag([1.,-1.]); a=np.array([[0,1.],[0,0]]); out=[]
    for j in range(M):
        m=np.array([[1.]])
        for i in range(M): m=np.kron(m, sz if i<j else (a if i==j else np.eye(2)))
        out.append(m)
    return out
S=3; C=cops(2*S); Nn=[c.T@c for c in C]
C1=cops(S); N1=[c.T@c for c in C1]
def H2(e,U,b,v,t):
    H=np.zeros((4**S,)*2)
    for s in (0,1):
        o=s*S; H+=(e-(b if s==0 else -b))*Nn[o]
        for j in range(S-1): H-=(v if j==0 else t[j-1])*(C[o+j].T@C[o+j+1]+C[o+j+1].T@C[o+j])
    return H+U*Nn[0]@Nn[S]
def H1(e,v,t):
    H=e*N1[0]
    for j in range(S-1): H=H-(v if j==0 else t[j-1])*(C1[j].T@C1[j+1]+C1[j+1].T@C1[j])
    return H
def ex(H):
    w,V=np.linalg.eigh(H); w0=w[0]; return lambda x:(V*np.exp(-x*(w-w0)))@V.T
sm=C[S].T@C[0]; sp=sm.T
hu=[sum(Nn[:j+1]) for j in range(S)]; hd=[-sum(Nn[S:S+j+1]) for j in range(S)]; hs=hu+hd
res={'cov':1,'insup':1,'inslo':1,'covneg':1}
for tr in range(60):
    e=rng.uniform(-3,2);U=rng.uniform(0,6);b=rng.uniform(-.5,.5);v=rng.uniform(.3,2);t=rng.uniform(.3,1.5,S);beta=rng.uniform(2,10)
    E=ex(H2(e,U,b,v,t)); T=rng.uniform(.1,.5)*beta; 
    # insertion: S^- at time 0, S^+ at time T; observables at times inside / outside
    def corr(ops): # list (time,op) sorted decreasing time; cyclic
        ops=sorted(ops,key=lambda x:-x[0]); M=E(beta-ops[0][0]+ops[-1][0])@ops[0][1]
        for (t1,_),(t2,o2) in zip(ops,ops[1:]): M=M@E(t1-t2)@o2
        return np.trace(M)
    Zi=corr([(T,sp),(0,sm)])
    for A in hs:
        for B in hs:
            t1,t2=rng.uniform(0,beta,2)
            c=corr([(T,sp),(0,sm),(t1,A),(t2,B)])/Zi-corr([(T,sp),(0,sm),(t1,A)])*corr([(T,sp),(0,sm),(t2,B)])/Zi**2
            res['cov']=min(res['cov'],c)
    # sandwich for up heights: compare with single species at e-b and e-b+U with d at 0, d^dag at T
    for (en,key,sg) in ((e-b,'insup',1),(e-b+U,'inslo',-1)):
        F=ex(H1(en,v,t)); d=C1[0]
        for j in range(S):
            t1=rng.uniform(0,T); A=sum(N1[:j+1])
            f=np.trace(F(beta-T)@d.T@F(T-t1)@A@F(t1)@d)/np.trace(F(beta-T)@d.T@F(T)@d)
            g=corr([(T,sp),(t1,hu[j]),(0,sm)])/Zi
            res[key]=min(res[key],sg*(f-g))
print(res)
E
OMP_NUM_THREADS=3 python3 -I probe/t3.py
cat > probe/t4.py <<'E'
# phase identity on the circle, finite D, arbitrary phi, with hybridization kernel of band [-D,D] (discrete frequencies)
import numpy as np
def run(beta,Del,eps,R,D,modes,N):
    n=np.arange(-N,N); w=(2*n+1)*np.pi/beta
    Lam=-1j*(2*Del/np.pi)*np.arctan2(D,np.abs(w))*np.sign(w)
    M0=np.diag(1j*w-eps-Lam).astype(complex); d=n[:,None]-n[None,:]
    for k,a in modes.items(): M0=M0-(a*(d==k)+(np.conj(a)*(d==-k) if k else 0))
    G=np.linalg.inv(M0); u=np.where(w>0,np.exp(-np.clip(w,0,None)*R),0); lhs=1-2j*Del*(u@G@u)/(u@u)
    What=(2*np.pi/beta)*np.exp(-2*np.pi*np.abs(d)*R/beta)
    s1,l1=np.linalg.slogdet(M0+1j*What); s0,l0=np.linalg.slogdet(M0)
    return lhs,np.exp(1j*np.pi)*s1/s0*np.exp(l1-l0)
rng=np.random.default_rng(3); modes={0:.4}
for k in range(1,5): modes[k]=.6*(rng.normal()+1j*rng.normal())
for D in (2,4,8,16):
    o=[run(12.,.8,-.6,1.,D,modes,N)[1] for N in (200,400,800)]; l=run(12.,.8,-.6,1.,D,modes,400)[0]
    ext=2*o[2]-o[1]; print(D,np.round(l,4),np.round(ext,4),'err*D',round(D*abs(l-ext),3), 'ctrl',round(abs(l-np.conj(ext)),3))
E
OMP_NUM_THREADS=4 python3 -I probe/t4.py
````

### TOOL RESULT  2026-12-23T23:57:34

````
{'cov': np.float64(6.188492163161641e-09), 'insup': np.float64(3.6921889585039835e-05), 'inslo': np.float64(2.0388213273214717e-07), 'covneg': 1}
2 (-0.4573+0.4847j) (-0.2972+0.4553j) err*D 0.326 ctrl 0.954
4 (-0.4333+0.462j) (-0.3431+0.4488j) err*D 0.365 ctrl 0.915
8 (-0.4213+0.4522j) (-0.3722+0.4465j) err*D 0.395 ctrl 0.9
16 (-0.4153+0.4477j) (-0.3892+0.4453j) err*D 0.419 ctrl 0.893
````

### TOOL CALL Bash  2026-12-24T00:02:26

````
command:
cd /WORK/PC-9005747; rm -f out/src/ed_checks.py; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Numerical checks of the six claims in README.md / proof.md. Run: python3 -I verify.py
The theorem is proved in proof.md. This program tests the lemmas and the final rule on random or generic
instances. It is floating point evidence, not part of the proof. Needs numpy only. Exit 0 iff all claims pass."""
import sys
import numpy as np
PI = np.pi
OK = {}

def report(n, ok, text):
    OK[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

def Nfree(e, Del):
    return 0.5 - np.arctan(e / Del) / PI

# ---------- exact diagonalization tools (Jordan-Wigner) ----------
def cops(M):
    sz = np.diag([1., -1.]); a = np.array([[0, 1.], [0, 0]]); out = []
    for j in range(M):
        m = np.array([[1.]])
        for i in range(M):
            m = np.kron(m, sz if i < j else (a if i == j else np.eye(2)))
        out.append(m)
    return out

def heat(H):
    w, V = np.linalg.eigh(H); w0 = w[0]
    return lambda x: (V * np.exp(-x * (w - w0))) @ V.T

# ---------- claim 1: order with and without spin flips ----------
S = 3
C = cops(2 * S); NN = [c.T @ c for c in C]
C1 = cops(S); N1 = [c.T @ c for c in C1]

def H2(e, U, b, v, t):
    H = np.zeros((4 ** S,) * 2)
    for s in (0, 1):
        o = s * S
        H += (e - (b if s == 0 else -b)) * NN[o]
        for j in range(S - 1):
            H -= (v if j == 0 else t[j - 1]) * (C[o + j].T @ C[o + j + 1] + C[o + j + 1].T @ C[o + j])
    return H + U * NN[0] @ NN[S]

def H1(e, v, t):
    H = e * N1[0]
    for j in range(S - 1):
        H = H - (v if j == 0 else t[j - 1]) * (C1[j].T @ C1[j + 1] + C1[j + 1].T @ C1[j])
    return H

def corr(E, beta, ops):
    ops = sorted(ops, key=lambda x: -x[0])
    M = E(beta - ops[0][0] + ops[-1][0]) @ ops[0][1]
    for (t1, _), (t2, o2) in zip(ops, ops[1:]):
        M = M @ E(t1 - t2) @ o2
    return np.trace(M)

def claim1():
    rng = np.random.default_rng(11)
    sm = C[S].T @ C[0]; sp = sm.T
    hu = [sum(NN[:j + 1]) for j in range(S)]
    hs = hu + [-sum(NN[S:S + j + 1]) for j in range(S)]
    mincov = mincovins = minsand = 1.0; control = 0
    for tr in range(80):
        e = rng.uniform(-3, 2); U = rng.uniform(0, 6); b = rng.uniform(-.5, .5)
        v = rng.uniform(.3, 2); t = rng.uniform(.3, 1.5, S); beta = rng.uniform(2, 10)
        E = heat(H2(e, U, b, v, t)); T = rng.uniform(.1, .5) * beta
        Z = np.trace(E(beta)); ins = [(T, sp), (0., sm)]; Zi = corr(E, beta, ins)
        for A in hs:
            for B in hs:
                t1, t2 = rng.uniform(0, beta, 2)
                c0 = corr(E, beta, [(t1, A), (t2, B)]) / Z - corr(E, beta, [(t1, A)]) * corr(E, beta, [(t2, B)]) / Z ** 2
                ci = (corr(E, beta, ins + [(t1, A), (t2, B)]) / Zi
                      - corr(E, beta, ins + [(t1, A)]) * corr(E, beta, ins + [(t2, B)]) / Zi ** 2)
                mincov = min(mincov, c0); mincovins = min(mincovins, ci)
        for en, sg in ((e - b, 1), (e - b + U, -1)):
            F = heat(H1(en, v, t)); d = C1[0]
            for j in range(S):
                t1 = rng.uniform(0, beta)
                f = corr(F, beta, [(T, d.T), (0., d), (t1, sum(N1[:j + 1]))]) / corr(F, beta, [(T, d.T), (0., d)])
                g = corr(E, beta, ins + [(t1, hu[j])]) / Zi
                minsand = min(minsand, sg * (f - g))
        if tr < 20:   # negative control: attractive interaction violates the order
            En = heat(H2(e, -abs(U) - 1, b, v, t)); Zn = np.trace(En(beta))
            c = corr(En, beta, [(.3 * beta, hs[0]), (0., hs[S])]) / Zn - np.trace(En(beta) @ hs[0]) * np.trace(En(beta) @ hs[S]) / Zn ** 2
            control += c < -1e-9
    ok = mincov > -1e-10 and mincovins > -1e-10 and minsand > -1e-10 and control >= 15
    report(1, ok, f"min covariance {mincov:.1e}, with spin flips {mincovins:.1e}, min sandwich margin {minsand:.1e}; "
                  f"control U<0 violates the order in {control}/20 cases")

# ---------- claim 2: displaced charge below one, uniformly in D ----------
def leg(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return a + (b - a) * (x + 1) / 2, w * (b - a) / 2

def chain(e, Del, D, M):
    j = np.arange(1, M)
    off = np.concatenate([[np.sqrt(2 * D * Del / PI)], D * j / np.sqrt(4. * j * j - 1)])
    h = np.diag(off, 1); h = h + h.T; h[0, 0] = e
    return h

def proj(h):
    w, V = np.linalg.eigh(h); V = V[:, w < 0]
    return V @ V.T

def charge(e, e2, Del, D, r):
    th, wt = leg(60, 0., 18.); lw, ww = leg(400, -12., 12.); om = D * np.exp(lw)
    ch = np.cosh(th); tot = 0.
    for o, w in zip(om, ww * om):
        y = o / D; x = y + np.sqrt(1 + y * y) * ch; X = np.outer(x, x)
        Sr = 1 - (2 * Del / (PI * D)) * (wt @ (r * (X - r) / (X + r) ** 2) @ wt)
        L = 1j * (2 * Del / PI) * np.arctan(D / o)
        tot += w * Sr * (1 / (1j * o - e + L) - 1 / (1j * o - e2 + L)).real / PI
    return tot

def claim2():
    worst_formula = worst_limit = 0.; vmax = 0.; M = 1000
    for (e, U, Del, D) in [(-1, 2, .5, 1.), (-1.5, 4, .3, 20.), (.3, 3, 1., 3.)]:
        dg = []; r = 1 - 1 / 25.
        for m in (M, M + 1):       # average over the parity of the chain length
            P0 = proj(chain(e, Del, D, m)); P1 = proj(chain(e + U, Del, D, m)); k = r ** np.arange(len(P0))
            dg.append(k @ np.diag(P0 - P1)); vmax = max(vmax, .5 * np.sum((k[:, None] - k[None, :]) ** 2 * P0 ** 2))
        worst_formula = max(worst_formula, abs(np.mean(dg) - charge(e, e + U, Del, D, r)))
        worst_limit = max(worst_limit, abs(charge(e, e + U, Del, D, 1 - 1e-6) - (Nfree(e, Del) - Nfree(e + U, Del))))
    Pb = proj(chain(0., 1., 1., 1201)[1:, 1:]); i = np.arange(len(Pb))
    pm = (np.abs(Pb) * np.abs(i[:, None] - i[None, :]))[:500, :500].max()
    control = Nfree(-1, 1e-9) - Nfree(1, 1e-9)       # free spin: hybridization -> 0, the charge reaches 1
    ok = worst_formula < 2e-3 and worst_limit < 1e-4 and pm <= 1 and vmax < 1 and control > 1 - 1e-6
    report(2, ok, f"formula vs diagonalization {worst_formula:.1e}, limit error {worst_limit:.1e}, max|P_ij||i-j| {pm:.3f}, "
                  f"variance <= {vmax:.3f}; control free spin gives {control:.6f}")

# ---------- claim 3: exact operator estimates behind the Goldstone argument ----------
def claim3():
    rng = np.random.default_rng(5); r1 = r2 = 0.; dc = 0.; comm = 0.
    M = 4; c = cops(2 * M); up = c[:M]; dn = c[M:]
    for tr in range(12):
        eps = rng.uniform(-2, 1); U = rng.uniform(0, 5); g = rng.uniform(.2, 1.5); k = np.array([-rng.uniform(.2, 1), rng.uniform(.2, 1), rng.uniform(1, 2)])
        H = U * up[0].T @ up[0] @ dn[0].T @ dn[0]
        for s in (up, dn):
            H = H + eps * s[0].T @ s[0] + sum(k[j] * s[j + 1].T @ s[j + 1] + g * (s[j + 1].T @ s[0] + s[0].T @ s[j + 1]) for j in range(3))
        w, V = np.linalg.eigh(H); Om = V[:, 0]
        for j in (1, 2):
            r1 = max(r1, np.linalg.norm(up[j + 1] @ Om) * k[j] / g)
            for l in (1, 2):
                r2 = max(r2, np.linalg.norm(dn[l + 1] @ up[j + 1] @ Om) * k[j] * k[l] / g ** 2)
        kap = rng.normal(size=(3, 3)); kap = kap + kap.T
        T = dn[0].T @ up[0] + sum(kap[i, j] * dn[i + 1].T @ up[j + 1] for i in range(3) for j in range(3))
        cb = sum((k[i] - k[j]) * kap[i, j] * dn[i + 1].T @ up[j + 1] for i in range(3) for j in range(3))
        rv = 1 - kap.sum(axis=1)
        rhs = cb + g * sum(rv[i] * (dn[i + 1].T @ up[0] - dn[0].T @ up[i + 1]) for i in range(3))
        comm = max(comm, np.abs(H @ T - T @ H - rhs).max())
    for D in (1., 10., 1000.):                    # double commutator of the diagonal charge, times rho
        for rho in (5., 50., 500.):
            r = 1 - 1 / (rho * D); j = np.arange(0, int(60 * rho * D) + 2)
            t = np.where(j == 0, np.sqrt(2 * D / PI), D * np.maximum(j, 1) / np.sqrt(4. * np.maximum(j, 1) ** 2 - 1))
            dc = max(dc, rho * np.sum(t * (r ** j - r ** (j + 1)) ** 2))
    ok = r1 <= 1 + 1e-9 and r2 <= 1 + 1e-9 and comm < 1e-10 and dc < 2
    report(3, ok, f"|c(k)Om| k/g <= {r1:.3f}, |c(k')c(k)Om| kk'/g^2 <= {r2:.3f}, commutator formula error {comm:.1e}, "
                  f"rho*double commutator <= {dc:.3f}")

# ---------- claim 4: phase identity for an arbitrary path of the other spin ----------
def ident(beta, Del, eps, R, D, modes, N):
    n = np.arange(-N, N); w = (2 * n + 1) * PI / beta
    Lam = -1j * (2 * Del / PI) * np.arctan(D / np.abs(w)) * np.sign(w) if np.isfinite(D) else -1j * Del * np.sign(w)
    A = np.diag(1j * w - eps - Lam).astype(complex); d = n[:, None] - n[None, :]
    for k, a in modes.items():
        A = A - (a * (d == k) + (np.conj(a) * (d == -k) if k else 0))
    G = np.linalg.inv(A); u = np.where(w > 0, np.exp(-np.clip(w, 0, None) * R), 0)
    lhs = 1 - 2j * Del * (u @ G @ u) / (u @ u)
    W = (2 * PI / beta) * np.exp(-2 * PI * np.abs(d) * R / beta)
    s1, l1 = np.linalg.slogdet(A + 1j * W); s0, l0 = np.linalg.slogdet(A)
    return lhs, -s1 / s0 * np.exp(l1 - l0)

def claim4():
    rng = np.random.default_rng(3); worst = 0.; ctrl = 9.; exact = 0.
    for tr in range(3):
        beta = rng.uniform(8, 14); Del = rng.uniform(.4, 1.); eps = rng.uniform(-1.5, -.4); R = rng.uniform(.5, 1.5)
        modes = {0: rng.uniform(0, .5)}
        for k in range(1, 5):
            modes[k] = .5 * (rng.normal() + 1j * rng.normal())
        for D in (4., 16., 64., np.inf):
            a = [ident(beta, Del, eps, R, D, modes, N) for N in (150, 300, 600)]
            rhs = (8 * a[2][1] - 6 * a[1][1] + a[0][1]) / 3        # Richardson in the frequency cutoff
            err = abs(a[2][0] - rhs)
            if np.isfinite(D) and D < 60:
                worst = max(worst, err / (np.exp(4 * Del / D) - 1))
            if not np.isfinite(D):
                exact = max(exact, err); ctrl = min(ctrl, abs(a[2][0] - np.conj(rhs)))
    ok = worst < 1 and exact < 1e-3 and ctrl > .05
    report(4, ok, f"error/(e^(4 Delta/D)-1) <= {worst:.3f} for finite D, error {exact:.1e} at D=inf; control (conjugate phase) misses by {ctrl:.2f}")

# ---------- claim 5: tilted traces: Hoelder bound and removal of the cutoff ----------
def claim5():
    rng = np.random.default_rng(9); ratio = 0.; wr = 0.
    d = C[0]; Hs = []
    for tr in range(25):
        e = rng.uniform(-2, 1); U = rng.uniform(0, 5); v = rng.uniform(.3, 2); t = rng.uniform(.3, 1.5, S)
        H = H2(e, U, 0., v, t); E = heat(H); l = rng.uniform(.5, 2); del_ = rng.uniform(0, 1.)
        s = NN[0] - NN[S]; F = np.diag(np.exp(del_ * np.diag(s)))      # f = delta*s at the middle of the block
        T = E(l / 2) @ F @ E(l / 2); N = 8; TN2 = np.linalg.matrix_power(T, N - 2); Z = np.trace(TN2 @ T @ T)
        for _ in range(8):
            a = rng.uniform(0, l / 2); q = rng.uniform(0, l / 2)
            X = E(a) @ d @ E(l / 2 - a) @ F @ E(l / 2); Y = E(l / 2) @ F @ E(q) @ d.T @ E(l / 2 - q)
            ratio = max(ratio, abs(np.trace(TN2 @ X @ Y)) / Z / np.exp(4 * del_))
        nc = np.linalg.norm(H @ d - d @ H, 2)
        for tau in (.01, .05, .2):
            if tau < l / 2:
                X = lambda A, B: np.trace(TN2 @ T @ E(l / 2) @ F @ E(l / 2 - tau) @ A @ E(tau) @ B)
                wr = max(wr, abs((X(d, d.T) + X(d.T, d)) / Z - 1) / (2 * tau * nc * np.exp(4 * del_)))
    # rate: int_0^inf e^{-D tau} min(1, tau (1+sqrt D)) d tau <= (1+sqrt D)/D^2, integrable at infinity
    x, w = leg(4000, 0., 60.); rate = max(np.sum(w * np.exp(-x) * np.minimum(1, x / D * (1 + np.sqrt(D)))) / D / ((1 + np.sqrt(D)) / D ** 2) for D in (1., 1e2, 1e4, 1e6))
    ok = ratio <= 1 and wr <= 1 and rate <= 1 + 1e-6
    report(5, ok, f"tilted correlator/bound <= {ratio:.3f}, |W(tau)-1|/bound <= {wr:.3f}, rate ratio <= {rate:.4f}")

# ---------- claim 6: final rule, U=0 exactly and to second order in U at D=infinity ----------
def second(e, Del):
    th, wt = leg(300, 0., PI / 2); E = np.tan(th) ** 2; wE = wt * 2 * np.tan(th) / np.cos(th) ** 2
    rho = lambda x: Del / PI / ((x - e) ** 2 + Del ** 2)
    u, wu = leg(1200, -24., 18.); tau = np.exp(u); wtau = wu * tau
    ex = np.exp(-np.outer(tau, E)); gp = ex @ (wE * rho(E)); gm = ex @ (wE * rho(-E))
    sp = -gp ** 2 * gm; sm = gm ** 2 * gp
    Sg = lambda w: np.sum(wtau * (np.exp(1j * w * tau) * sp + np.exp(-1j * w * tau) * sm))
    S0 = np.sum(wtau * (sp + sm))
    z, wz = leg(500, -14., 5.); om = np.exp(z)
    G0 = 1 / (1j * om - e + 1j * Del); Sw = np.array([Sg(o) for o in om])
    dn = np.sum(wz * om * (G0 ** 2 * Sw).real) / PI                      # second order change of n from Sigma_2
    pred = -Del / PI / (e ** 2 + Del ** 2) * S0                          # N'(e) Sigma_2(i0)
    return dn, pred, abs(Sw[0].imag), S0

def claim6():
    w0 = 0.
    for e, Del in ((-1.3, .7), (.4, .2)):                               # U = 0: Sigma = 0, n = N(e) by the spectral integral
        x, w = leg(4000, 0., 1.); y = x / (1 - x) ; n = np.sum(w / (1 - x) ** 2 * Del / PI / ((y + e) ** 2 + Del ** 2))
        w0 = max(w0, abs(n - Nfree(e, Del)))
    err = im = 0.; ctrl = 9.
    for e, Del in ((-.7, .5), (.4, 1.), (1.5, .6), (-.25, .3)):
        dn, pred, i0, S0 = second(e, Del)
        err = max(err, abs(dn - pred) / abs(pred)); im = max(im, i0 / abs(S0)); ctrl = min(ctrl, abs(dn + pred) / abs(pred))
    ok = w0 < 1e-6 and err < 3e-3 and im < 1e-3 and ctrl > 1
    report(6, ok, f"U=0 error {w0:.1e}; order U^2: relative error of the rule {err:.1e}, |Im Sigma_2(i0+)/Sigma_2(0)| {im:.1e}; "
                  f"control (sign of Re Sigma flipped) misses by {ctrl:.2f}")

if __name__ == "__main__":
    for f in (claim1, claim2, claim3, claim4, claim5, claim6):
        f()
    good = len(OK) == 6 and all(OK.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py
````

### TOOL RESULT  2026-12-24T00:02:58

````
Exit code 1
CLAIM 1: PASS  min covariance 2.7e-09, with spin flips 6.3e-10, min sandwich margin 3.7e-05; control U<0 violates the order in 20/20 cases
CLAIM 2: FAIL  formula vs diagonalization 1.0e-02, limit error 4.0e-05, max|P_ij||i-j| 0.613, variance <= 0.057; control free spin gives 1.000000
CLAIM 3: PASS  |c(k)Om| k/g <= 0.670, |c(k')c(k)Om| kk'/g^2 <= 0.209, commutator formula error 3.8e-15, rho*double commutator <= 0.349
CLAIM 4: PASS  error/(e^(4 Delta/D)-1) <= 0.188 for finite D, error 3.9e-06 at D=inf; control (conjugate phase) misses by 0.37
CLAIM 5: PASS  tilted correlator/bound <= 0.531, |W(tau)-1|/bound <= 0.268, rate ratio <= 1.0000
CLAIM 6: PASS  U=0 error 2.1e-13; order U^2: relative error of the rule 3.7e-05, |Im Sigma_2(i0+)/Sigma_2(0)| 3.0e-06; control (sign of Re Sigma flipped) misses by 2.00
SOME CLAIM FAILED

real	0m32.071s
user	0m30.465s
sys	0m1.415s
````

## ASSISTANT  2026-12-24T00:03:03

Claim 2 disagrees at the 1e-2 level. I'll find out whether the formula, the quadrature or the finite chain causes it before changing anything.

### TOOL CALL Bash  2026-12-24T00:03:08

````
command:
cd /WORK/PC-9005747; cat > probe/t5.py <<'E'
import sys, importlib.util, numpy as np
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
i=int(sys.argv[1]); e,U,Del,D=[(-1,2,.5,1.),(-1.5,4,.3,20.),(.3,3,1.,3.)][i]
r=1-1/25.
def S_direct(o,J=4000): # direct Legendre sum via chain resolvent, solve tridiagonal system
    from numpy.linalg import solve
    h=v.chain(0.,1.,D,1200)[1:,1:]; g=np.linalg.solve(1j*o*np.eye(len(h))-h,np.eye(len(h))[:,0])
    return 1+2*D*Del/np.pi*np.sum(r**np.arange(1,len(h)+1)*g*g)
def S_quad(o,n,top):
    th,wt=v.leg(n,0.,top); y=o/D; x=y+np.sqrt(1+y*y)*np.cosh(th); X=np.outer(x,x); return 1-(2*Del/(np.pi*D))*(wt@(r*(X-r)/(X+r)**2)@wt)
for o in (.05*D,.3*D,2*D): print(i,'S',o,S_direct(o),S_quad(o,60,18.),S_quad(o,400,30.))
print(i,'charge',v.charge(e,e+U,Del,D,r))
for M in (400,401,800,801,1600,1601):
    k=r**np.arange(M+1); 
    P0=v.proj(v.chain(e,Del,D,M));P1=v.proj(v.chain(e+U,Del,D,M)); k=k[:len(P0)]; print(i,M,[email redacted](P0-P1))
E
for i in 0 1 2; do OMP_NUM_THREADS=1 python3 -I probe/t5.py $i > runs/t5_$i.log 2>&1 & done; wait; cat runs/t5_*.log
````

### TOOL RESULT  2026-12-24T00:03:12

````
[1]   Done                    OMP_NUM_THREADS=1 python3 -I probe/t5.py $i > runs/t5_$i.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 python3 -I probe/t5.py $i > runs/t5_$i.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 python3 -I probe/t5.py $i > runs/t5_$i.log 2>&1
0 S 0.05 (0.686858927917932+0j) 0.6868589561941488 0.6868589279181809
0 S 0.3 (0.7140529288572555+0j) 0.7140529516687134 0.7140529288574742
0 S 2.0 (0.9387114191262704+0j) 0.9387114229862358 0.9387114191263147
0 charge 0.7078327528896267
0 400 0.7257345655317373
0 401 0.6652122547303894
0 800 0.7167952434881915
0 801 0.6864784437840699
0 1600 0.7123191634270261
0 1601 0.6971468148498734
1 S 1.0 (0.990605767837538+0j) 0.9906057686858245 0.9906057678375454
1 S 6.0 (0.9914215878657177+0j) 0.9914215885500614 0.9914215878657242
1 S 40.0 (0.9981613425737881+0j) 0.9981613426895871 0.9981613425737894
1 charge 0.8992403094629051
1 400 0.9058419549286016
1 401 0.8418062228591654
1 800 0.9025580532161112
1 801 0.8704462079154831
1 1600 0.9009183376946998
1 1601 0.8848394086490217
2 S 0.15000000000000002 (0.7912392852786244+0j) 0.7912393041294326 0.7912392852787873
2 S 0.8999999999999999 (0.8093686192381702+0j) 0.809368634445809 0.8093686192383162
2 S 6.0 (0.9591409460841803+0j) 0.9591409486574906 0.9591409460842099
2 charge 0.31431728026113603
2 400 0.29348755836177587
2 401 0.29583513628717983
2 800 0.30386128379927163
2 801 0.3050654626726248
2 1600 0.30907967224082156
2 1601 0.30968943442015723
````

### TOOL CALL Bash  2026-12-24T00:03:23

````
command:
cd /WORK/PC-9005747; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace("vmax = 0.; M = 1000\n","vmax = 0.\n")
s=s.replace("""        for m in (M, M + 1):       # average over the parity of the chain length
""","""        for m in (400, 800):       # the error of the truncated chain is of order 1/m at fixed parity
""")
s=s.replace("abs(np.mean(dg) - charge(e, e + U, Del, D, r))","abs(2 * dg[1] - dg[0] - charge(e, e + U, Del, D, r))")
s=s.replace("""    for f in (claim1, claim2, claim3, claim4, claim5, claim6):
        f()
    good = len(OK) == 6 and all(OK.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")""","""    allc = (claim1, claim2, claim3, claim4, claim5, claim6)
    pick = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]      # optional: run only some claims
    for i in pick:
        allc[i - 1]()
    good = len(OK) == len(set(pick)) and all(OK.values())
    print(("ALL CLAIMS PASS" if len(set(pick)) == 6 else "SELECTED CLAIMS PASS") if good else "SOME CLAIM FAILED")""")
open(p,'w').write(s)
E
cd out; for i in 1 2 3 4 5; do ( /usr/bin/time -f "claim $i %es" env OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/v$i.log 2>&1 ) & done; wait; OMP_NUM_THREADS=1 python3 -I verify.py 6 > ../runs/v6.log 2>&1; cat ../runs/v[1-6].log; date -u
cat >> log.md <<'E'
E
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'): public issue search repeated, no issue on this problem. Proof structure revised: the forced boundary construction was dropped because of a gap in a ground state energy comparison, and replaced by convergent tilted pressures. Checker written. First version of claim 2 failed (1.0e-2) because a truncated chain has an error of order 1/length. The formula itself agreed with the direct Legendre sum to 1e-8. The check now extrapolates in the chain length, threshold unchanged." >> log.md
````

### TOOL RESULT  2026-12-24T00:03:45

````
[1]   Done                    ( /usr/bin/time -f "claim $i %es" env OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/v$i.log 2>&1 )
[2]   Done                    ( /usr/bin/time -f "claim $i %es" env OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/v$i.log 2>&1 )
[3]   Done                    ( /usr/bin/time -f "claim $i %es" env OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/v$i.log 2>&1 )
[4]-  Done                    ( /usr/bin/time -f "claim $i %es" env OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/v$i.log 2>&1 )
[5]+  Done                    ( /usr/bin/time -f "claim $i %es" env OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/v$i.log 2>&1 )
CLAIM 1: PASS  min covariance 2.7e-09, with spin flips 6.3e-10, min sandwich margin 3.7e-05; control U<0 violates the order in 20/20 cases
SELECTED CLAIMS PASS
claim 1 2.18s
CLAIM 2: PASS  formula vs diagonalization 8.2e-05, limit error 4.0e-05, max|P_ij||i-j| 0.613, variance <= 0.057; control free spin gives 1.000000
SELECTED CLAIMS PASS
claim 2 1.52s
CLAIM 3: PASS  |c(k)Om| k/g <= 0.670, |c(k')c(k)Om| kk'/g^2 <= 0.209, commutator formula error 3.8e-15, rho*double commutator <= 0.349
SELECTED CLAIMS PASS
claim 3 1.87s
CLAIM 4: PASS  error/(e^(4 Delta/D)-1) <= 0.188 for finite D, error 3.9e-06 at D=inf; control (conjugate phase) misses by 0.37
SELECTED CLAIMS PASS
claim 4 12.12s
CLAIM 5: PASS  tilted correlator/bound <= 0.531, |W(tau)-1|/bound <= 0.268, rate ratio <= 1.0000
SELECTED CLAIMS PASS
claim 5 5.14s
CLAIM 6: PASS  U=0 error 2.1e-13; order U^2: relative error of the rule 3.7e-05, |Im Sigma_2(i0+)/Sigma_2(0)| 3.0e-06; control (sign of Re Sigma flipped) misses by 2.00
SELECTED CLAIMS PASS
Thu Dec 24 00:03:45 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:05:45

````
command:
cd /WORK/PC-9005747; cat >> notes.md <<'E'
# (00:25) uniqueness without limit laws: E_P F <= l[p(d f)-p(0)]/d <= E_P F + C(m(b)+d/b), f = shift-averaged F. Uniform in D. LLN uniform in D by Chernoff. Moments of int nW converge, no path continuity needed. Writing out/proof.md now (parts 1..3).
E
sed -i 's/for D in (4., 16., 64., np.inf):/for D in (4., 16., np.inf):/; s/if np.isfinite(D) and D < 60:/if np.isfinite(D):/' out/verify.py
cat > out/proof.md <<'E'
# The Friedel sum rule for the flat-band single-impurity Anderson model

## 0. Statement, conventions, plan

Fix $U\ge0$, $\varepsilon\in\mathbb R$ (the level $\varepsilon_d$), $\Delta>0$. For $D>0$, $L\ge1$ let $\varepsilon_k=-D+(2D/L)(k-1/2)$ and
$$H=\varepsilon(n_\uparrow+n_\downarrow)+Un_\uparrow n_\downarrow+\sum_{k\sigma}\varepsilon_kc^*_{k\sigma}c_{k\sigma}+\sqrt{2D\Delta/(\pi L)}\sum_{k\sigma}(c^*_{k\sigma}d_\sigma+d^*_\sigma c_{k\sigma}).$$
$G_{L,D,\beta}(i\omega_n)=-\int_0^\beta d\tau\,e^{i\omega_n\tau}\langle d_\sigma(\tau)d_\sigma^*\rangle$ and $n_{L,D,\beta}=\langle d^*_\sigma d_\sigma\rangle$. The limits are taken in the order $L\to\infty$, then $\beta\to\infty$, then $D\to\infty$. Put $N(e)=\frac12-\frac1\pi\arctan(e/\Delta)$.

**Theorem.** (a) For every $D>0$ the limits $G_D(i\omega)$ and $n_D$ exist, along every $\beta_j\to\infty$ and all Matsubara frequencies $\omega_{(j)}\to\omega>0$, and do not depend on the sequence. The limits $G(i\omega)=\lim_DG_D(i\omega)$ and $n=\lim_Dn_D$ exist, and $G(i\omega)\neq0$. (b) $\Sigma(i\omega)=i\omega-\varepsilon+i\Delta-1/G(i\omega)$ has a limit $\Sigma(i0^+)\in\mathbb C$ as $\omega\downarrow0$. (c) $\mathrm{Im}\,\Sigma(i0^+)=0$. (d) $n=\frac12-\frac1\pi\arctan\frac{\varepsilon+\mathrm{Re}\,\Sigma(i0^+)}{\Delta}$. Also $0<N(\varepsilon+U)\le n\le N(\varepsilon)<1$.

No expansion in $U$, no Luttinger-Ward functional, no Luttinger integral and no regularity of $\Sigma$ at low frequency is used.

**Plan.** The occupation paths $n_\uparrow(\tau),n_\downarrow(\tau)$ carry a positive measure with an order (Section 2). A Goldstone argument shows that ground states carry no local moment, uniformly in $D$ (Sections 4 and 5). Order plus no moment gives uniqueness of the path law and a law of large numbers for $\int n_\uparrow$ (Sections 6 and 7). An exact phase identity then turns the law of large numbers into $1-2i\Delta G(i0^+)=e^{2\pi in}$ (Section 8), which is the theorem (Section 9).

**Notation.** $g=\sqrt{\Delta/\pi}$. $D_0>0$ is fixed and $D\ge D_0$. $C,c>0$ are constants that depend only on $\varepsilon,U,\Delta,D_0$ and change from line to line. Inner products are linear on the right. $c(f)=\int\bar f(k)c(k)dk$ for $f\in L^2$. $s=n_\uparrow-n_\downarrow$, $S^-=d_\downarrow^*d_\uparrow$, $S^+=d^*_\uparrow d_\downarrow$. $H(b)=H-bs$ for a field $b\in\mathbb R$ on the impurity. $\mathrm{ad}_H(A)=[H,A]$.

## 1. The states

**1.1 Algebra.** Let $\mathfrak h_D=\mathbb C\oplus L^2(-D,D)$ and let $\mathcal A_D$ be the CAR algebra over $\mathfrak h_D\otimes\mathbb C^2$. The infinite system has the one-particle operator $h_D(a,\psi)=(\varepsilon a+g\int\psi,\ k\psi+ga1)$, which is bounded, and the bounded interaction $Un_\uparrow n_\downarrow-bs$. The finite system embeds exactly: put $c_{k}=c(\sqrt{L/2D}\,1_{I_k})$ with $I_k$ the interval of length $2D/L$ around $\varepsilon_k$. Then $\sqrt{2D\Delta/(\pi L)}\sum_kc_k=g\,c(1)$, and the bath energy becomes multiplication by the step function $\varepsilon_L(k)$ with $|\varepsilon_L(k)-k|\le D/L$. Bath modes orthogonal to the $1_{I_k}$ are decoupled and do not change expectations of the original operators.

**Lemma 1.** For fixed $\beta,D,b$ the thermal states converge as $L\to\infty$ in norm on $\mathcal A_D$, and so do $G_{L,D,\beta}$ and $n_{L,D,\beta}$.

*Proof.* Let $\omega^0$ be the quasi-free thermal state with symbol $(1+e^{\beta h})^{-1}$ and $\alpha^0$ its dynamics. The thermal state is $\omega^0(\Gamma A)/\omega^0(\Gamma)$ with $\Gamma=T\exp(-\int_0^\beta\alpha^0_{i\tau}(Un_\uparrow n_\downarrow-bs)d\tau)$, a series that converges in norm because $h$ is bounded. Symbol and series are norm continuous in $h$, and $\|h_{D,L}-h_D\|\le D/L$. In finite volume $\omega^0(\Gamma)\ge e^{-\beta(U+|b|)}$, so the denominator stays away from 0. The correlation $\langle d(\tau)d^*\rangle$ converges uniformly in $\tau\in[0,\beta]$ for the same reason. ∎

The dynamics $\alpha_z(A)=e^{izH}Ae^{-izH}$ is norm analytic for all $z\in\mathbb C$ on polynomials in $c(f),d$ (Dyson series of a bounded perturbation around a bounded one-particle generator). We write $A(\tau)=e^{\tau H}Ae^{-\tau H}$.

**1.2 Ground states.** Let $\mathcal G(D,b)$ be the set of weak* limits of the thermal states at $(D,b)$ along sequences $\beta_j\to\infty$. It is not empty by compactness. By the standard theorem on limits of KMS states (Bratteli and Robinson, vol. 2, Prop. 5.3.23 and Def. 5.3.18) each $\omega\in\mathcal G(D,b)$ is a ground state: in its GNS representation with vector $\Omega$ there is a self-adjoint $K\ge0$ with $K\Omega=0$ and $\alpha_t(A)\Omega=e^{itK}A\Omega$. Imaginary time correlations converge as well, since $\alpha_{i\tau}$ maps polynomials into $\mathcal A_D$ by norm convergent series. For $\tau_i\ge0$ the thermal correlation of $A_0,\dots,A_m$ at imaginary time distances $\tau_1,\dots,\tau_m$ tends to $\langle A_0^*\Omega,e^{-\tau_1K}A_1e^{-\tau_2K}\cdots e^{-\tau_mK}A_m\Omega\rangle$.

**1.3 The chain.** Orthonormalize $1,k,k^2,\dots$ in $L^2(-D,D)$: $p_j(k)=\sqrt{(2j+1)/(2D)}\,P_j(k/D)$ with Legendre polynomials $P_j$. Site 0 is $d$ and site $j+1$ is $c(p_j)$. In this basis $h_D$ is tridiagonal with diagonal $(\varepsilon,0,0,\dots)$ and off-diagonal $t_0=v:=\sqrt{2D\Delta/\pi}$, $t_j=Dj/\sqrt{4j^2-1}\le D$ for $j\ge1$. For finite $L$ the same construction with the discrete measure gives a chain with $L+1$ sites and positive hoppings that converge to $t_j$. The gauge change $c_j\to(-1)^jc_j$ makes all hopping matrix elements of $-H$ nonnegative. We write $n_{j\sigma}$ for the occupation of site $j$, so $n_{0\sigma}=n_\sigma$.

## 2. Order

Let $h_{j\sigma}=\sum_{i<j}n_{i\sigma}$ for $j\ge1$ (heights). For finite $L$ order the sites as up-chain, then down-chain. In the occupation basis $\langle\eta'|e^{-\beta H}|\eta\rangle$ is a sum over paths of the heights. A hop between sites $j-1$ and $j$ changes only $h_{j\sigma}$, by $\pm1$. An open chain never permutes particles, so traces have no signs.

An **insertion** is one of the following. For two species, $S^-$ at some times and $S^+$ at others, alternating around the circle. For one species, $d$ and $d^*$, alternating. In the Jordan-Wigner representation $d_\uparrow$ has no string, and $S^-=\Theta B$, $S^+=B^{T}\Theta$, where $\Theta=(-1)^{N_\uparrow}$ commutes with $H$ and $B$ has entries in $\{0,1\}$. Hence $S^+e^{-TH}S^-=B^Te^{-TH}B$, and the path weights with insertions are nonnegative. An insertion of $d$ lowers all heights $h_j$, $j\ge1$, by one at its time. $d^*$ raises them. $S^-$ lowers all $h_{j\uparrow}$ and raises all $h_{j\downarrow}$.

Order configurations by the coordinates $(h_{j\uparrow}(\tau),-h_{j\downarrow}(\tau))$. A function is increasing if it is increasing in each of these.

**Proposition 2.** With or without insertions the path measure is associated: $E[FG]\ge E[F]E[G]$ for bounded increasing $F,G$ that depend on finitely many times. The same holds for one species with a time-dependent real level $\varphi(\tau)$. Consequently
(i) a tilt by $e^F$ with $F$ increasing raises the law in the stochastic order, in particular the law is increasing in $b$,
(ii) for one species the law of the heights is decreasing in $\varphi$,
(iii) given the down path, the up heights have the one-species law with $\varphi=\varepsilon-b+Un_\downarrow(\tau)$ and the same insertion. So this law lies between the ones with constant levels $\varepsilon-b+U$ (lower) and $\varepsilon-b$ (upper). Given the up path, the down heights lie between the laws with levels $\varepsilon+b+U$ and $\varepsilon+b$.

*Proof.* Replace $e^{-\delta H}$ by the product over bonds of $1+\delta t_j(\text{hop}_j)$ times the diagonal factor $e^{-\delta(\cdot)}$. The products converge to $e^{-\beta H}$ as $\delta\to0$. The discrete weight of integer heights is a product of one-body factors, of indicator factors $1[0\le h_{j+1}-h_j\le1]$ at equal times (with $h_0=0$), of factors $u(h_j(\tau')-h_j(\tau))$ at consecutive times with $u(0)=1$, $u(\pm1)=\delta t_j\le1$, $u=0$ otherwise, or $u=1_{\{0\}}$ for columns that do not move, and of $e^{-\delta Un_\uparrow n_\downarrow}$. An insertion replaces $h_j(\tau')-h_j(\tau)$ by $h_j(\tau')-h_j(\tau)\pm1$ in factors $1_{\{0\}}$. All functions $u$ and $1_{[0,1]}$ are log-concave on $\mathbb Z$ without internal zeros. For log-concave $u$ and integers $x_a,x_b,y_a,y_b$ one has $u(x_a\vee y_a-x_b\vee y_b)\,u(x_a\wedge y_a-x_b\wedge y_b)\ge u(x_a-x_b)u(y_a-y_b)$, because the two arguments on the left lie between the two on the right and have the same sum. The coordinates $-h_{j\downarrow}$ have factors of the same type. With $x=h_{1\uparrow}=n_\uparrow$ and $y=-h_{1\downarrow}=-n_\downarrow$ the interaction factor is $e^{\delta Uxy}$, which is log-supermodular for $U\ge0$. So the weight $w$ satisfies $w(x\vee y)w(x\wedge y)\ge w(x)w(y)$ and the FKG theorem gives association. It survives the limits $\delta\to0$, $L\to\infty$, $\beta\to\infty$. (i) is association with $G=e^F$. The field enters as $b\int s$, which is increasing. (ii) Going from $\varphi$ to $\varphi'\ge\varphi$ multiplies the weight by $e^{-\int(\varphi'-\varphi)n}$, a decreasing function. (iii) The up weight given the down path contains it only through $e^{-U\int n_\uparrow n_\downarrow}$. Now use (ii) and $0\le Un_\downarrow\le U$. ∎

By spin symmetry $E_{b=0}[s]=0$, and by (i) $E_b[s]\ge0$ for $b\ge0$.

## 3. One free species

Let $h_e$ be $h_D$ with level $e$ in a compact interval $I$ that contains a neighbourhood of $[\varepsilon,\varepsilon+U]$, $P_e=1_{(-\infty,0)}(h_e)$, $G_e(z)=(z-e-\Lambda_D(z))^{-1}$ with $\Lambda_D(z)=\frac\Delta\pi\int_{-D}^D\frac{dk}{z-k}$. For $\omega>0$, $\Lambda_D(i\omega)=-i\frac{2\Delta}\pi\arctan\frac D\omega$, hence
$$|G_e(i\omega)|\le\big(\omega+\tfrac{2\Delta}\pi\arctan\tfrac D\omega\big)^{-1}\le\frac{C}{1+\omega}.\tag{3.1}$$
Let $\kappa_j=r^j$, $0<r<1$, $N_\kappa=\sum_{j\ge0}\kappa_jn_j$. Since $N_\kappa=\sum_{j\ge0}(\kappa_j-\kappa_{j+1})h_{j+1}$, it is increasing.

**Lemma 3 (displaced charge).** $\sum_j\kappa_j(P_e-P_{e'})_{jj}\to N(e)-N(e')$ as $r\to1$, uniformly in $D\ge D_0$ and $e,e'\in I$.

*Proof.* Zero is not an eigenvalue of $h_e$ (Lemma 4), so $P_e=\frac12+\frac1{2\pi}\mathrm{PV}\int(i\omega-h_e)^{-1}d\omega$. With $u_j(z)=\langle p_0,(z-k)^{-1}p_j\rangle=\frac{\sqrt{2j+1}}DQ_j(z/D)$, where $Q_j(\zeta)=\frac12\int_{-1}^1\frac{P_j(t)}{\zeta-t}dt$, the resolvent formula gives $[(z-h_e)^{-1}-(z-h_{e'})^{-1}]_{j+1,j+1}=v^2u_j(z)^2[G_e-G_{e'}](z)$. So
$$\sum_j\kappa_j(P_e-P_{e'})_{jj}=\frac1{2\pi}\int[G_e-G_{e'}](i\omega)S_r(i\omega)d\omega,\qquad S_r=1+\frac{2\Delta}{\pi D}\sum_{j\ge0}r^{j+1}(2j+1)Q_j(i\omega/D)^2.$$
For $y=\omega/D>0$ the Laplace integral $Q_j(\zeta)=\int_0^\infty(\zeta+\sqrt{\zeta^2-1}\cosh\theta)^{-j-1}d\theta$ gives $Q_j(iy)=(-i)^{j+1}\int_0^\infty x(\theta)^{-j-1}d\theta$ with $x(\theta)=y+\sqrt{1+y^2}\cosh\theta\ge\cosh\theta$. With $X=x(\theta)x(\theta')$ and $\sum_j(2j+1)a^j=(1+a)/(1-a)^2$ at $a=-r/X$,
$$S_r(i\omega)=1-\frac{2\Delta}{\pi D}\int_0^\infty\!\!\int_0^\infty\frac{r(X-r)}{(X+r)^2}\,d\theta d\theta'.$$
The integrand is between 0 and $1/X\le1/(\cosh\theta\cosh\theta')$, and its $r$-derivative is at most $C/X$ in absolute value. As $\int_0^\infty d\theta/\cosh\theta=\pi/2$, we get $|S_r|\le C$ and $|S_r-S_1|\le C(1-r)$. For $\omega>0$ the sum converges at $r=1$, so $S_1=1+v^2\langle p_0,(i\omega-k)^{-2}p_0\rangle=1-\Lambda_D'(i\omega)=\partial_zG_e^{-1}(i\omega)$. By (3.1) $|G_e-G_{e'}|=|e-e'||G_eG_{e'}|\le C(1+\omega)^{-2}$, so the left side converges uniformly to $\frac1\pi\mathrm{Re}\int_0^\infty(G_e\partial_zG_e^{-1}-G_{e'}\partial_zG_{e'}^{-1})(i\omega)d\omega$. The integrand is $\frac1i\frac d{d\omega}\log(G_e^{-1}/G_{e'}^{-1})$, the ratio tends to 1 as $\omega\to\infty$ and to $(i\Delta-e)/(i\Delta-e')$ as $\omega\to0$. So the value is $-\frac1\pi[\arg(-e+i\Delta)-\arg(-e'+i\Delta)]=N(e)-N(e')$. ∎

**Lemma 4 (local density).** Let $\mu_{ij}$ be the spectral measures of $h_e$. On $|E|\le D/2$: $d\mu_{jj}/dE\le C/D$ for $j\ge1$ and $d\mu_{00}/dE\le1/(\pi\Delta)$. On $|E|\le\min(D_0/2,1)$: $d\mu_{00}/dE\ge c$.

*Proof.* For $|E|<D$, $\mathrm{Im}\,\Lambda_D(E+i0)=-\Delta$ and $\mathrm{Re}\,\Lambda_D(E)=\frac\Delta\pi\log\frac{D+E}{D-E}$. So $|G_e(E+i0)|\le1/\Delta$ and $d\mu_{00}/dE=\frac\Delta\pi[(E-e-\mathrm{Re}\Lambda_D)^2+\Delta^2]^{-1}$, which gives the claims for $\mu_{00}$. With $x=E/D$, $|x|\le\frac12$, the density of $\mu_{j+1,j+1}$ is at most $p_j(E)^2+\frac1\pi v^2|u_j(E+i0)|^2|G_e|$. Bernstein's inequality $P_j(x)^2\le\frac2{\pi(j+1/2)}(1-x^2)^{-1/2}$ gives $p_j(E)^2\le C/D$. For the second term use the Laplace integral at $x+i0$: $|x+i\sqrt{1-x^2}\cosh\theta|^2=x^2+(1-x^2)\cosh^2\theta\ge\frac14+\frac34\cosh^2\theta\ge\cosh^{3/2}\theta$, so $|Q_j(x+i0)|\le\int_0^\infty(1+\theta^2/2)^{-3(j+1)/4}d\theta\le C/\sqrt{j+1}$. Hence $v^2|u_j|^2=\frac{2\Delta}{\pi D}(2j+1)|Q_j|^2\le C/D$. ∎

**Lemma 5 (moments).** Let $c_\kappa$ be the mean of $\sum_{j\ge1}\kappa_jn_j$ in the ground state of the bath alone. In the free ground state with level $e\in I$, $E|N_\kappa-c_\kappa|^4\le C$ uniformly in $r,D$. The same bound holds for the law $\langle\psi,\cdot\,\psi\rangle/\|\psi\|^2$ at the time in the middle between an insertion $d$ and an insertion $d^*$ at time distance $2T$, that is $\psi=e^{-TK}d\Omega$, and for $\psi=e^{-TK}d^*\Omega$.

*Proof.* Bath alone: with $P=1_{k<0}$ in the basis $p_j$, the variance is $V=\frac12\sum_{ij}(\kappa_i-\kappa_j)^2|P_{ij}|^2$. The Legendre equation gives $\int_{-1}^0P_iP_j=[P_i(0)P_j'(0)-P_j(0)P_i'(0)]/((i-j)(i+j+1))$ for $i\ne j$. This is 0 for equal parity. For $i$ even and $j$ odd use $P_i'(0)=0$, $P_j(0)=0$, $|P_i(0)|\le(i+1)^{-1/2}$ and $|P_j'(0)|=j|P_{j-1}(0)|\le j^{1/2}$. So $|P_{ij}|\le\frac12\sqrt{(2i+1)(2j+1)}\sqrt{j/(i+1)}\,/(|i-j|(i+j+1))\le1/|i-j|$. As $|\kappa_i-\kappa_{i+m}|\le r^i\min(1,(1-r)m)$, $V\le\sum_ir^{2i}\sum_{m\ge1}\min(m^{-2},(1-r)^2)\le C$. For a quasi-free state with projection $P$ write $N_\kappa-E[N_\kappa]=A^*+A+B$ on its Fock space, where $A^*$ creates pairs with a kernel of Hilbert-Schmidt norm $\sqrt V$, and $B$ conserves the number of quasi-particles. On vectors with at most $m$ quasi-particles $\|A^*\|,\|A\|\le(m+1)\sqrt V$ and $\|B\|\le m$. So $\|(N_\kappa-E[N_\kappa])^2\psi\|\le C(1+V)\|\psi\|$ if $\psi$ has at most one quasi-particle. This gives the fourth moment for the bath. Letting the level tend to $+\infty$ and to $-\infty$ in Proposition 2(ii) (at fixed $\beta,L$, then $L,\beta\to\infty$) the heights $h_j$, $j\ge1$, of the free state with level $e$ lie between those of the bath alone (site 0 empty) and one plus those. So $N_\kappa$ lies stochastically between $X$ and $1+X$ with $X$ the bath variable. This bounds its fourth moment and its variance, and $|E[N_\kappa]-c_\kappa|\le1$. The same quasi-particle estimate, now with $P_e$, covers $\psi$, a one-quasi-particle vector. ∎

**Lemma 6 (insertions far away).** Let $\rho\ge2/D_0$ and $r=1-1/(\rho D)$. In the free state with level $e\in I$ consider insertions $d$ at time 0 and $d^*$ at time $\tau$. (i) If $\tau=2T$, the mean of $N_\kappa$ at time $T$ differs from $E[N_\kappa]$ by at most $C(1+\rho)/T$ for $T\ge1$. (ii) The mean of $N_\kappa$ at time $-T'$ differs from $E[N_\kappa]$ by at most $C(1+\rho)/T'$ for $\tau,T'\ge1$. The same holds with $d,d^*$ exchanged.

*Proof.* Let $A(T)=\int_{E<0}e^{-T|E|}d\mu_{00}$ and $a_j^\pm(T)=\int_{\pm E>0}e^{-T|E|}d\mu_{0j}$. By Lemma 4 $c/T\le A(T)\le C/T$ for $T\ge1$. By Cauchy-Schwarz for the spectral measures, Lemma 4, $\sum_j\kappa_j=\rho D$ and $\mu_{jj}(\mathbb R)=1$,
$$\sum_j\kappa_j|a_j^\pm(T)|^2\le\frac CT\Big[\frac CT+\rho D\Big(\frac C{DT}+e^{-TD/2}\Big)\Big]\le\frac{C(1+\rho)}{T^2}.$$
Wick's theorem gives in (i) the difference $-\sum_j\kappa_j|a^-_j(T)|^2/A(2T)$ and in (ii) a difference of absolute value at most $\sum_j\kappa_j|a_j^-(\tau+T')||a_j^+(T')|/A(\tau)\le C(1+\rho)\tau/((\tau+T')T')$. The exchanged case has $E>0$ and $E<0$ exchanged. ∎
E
grep -c ';' out/proof.md; wc -w out/proof.md
````

### TOOL RESULT  2026-12-24T00:05:45

````
0
1805 out/proof.md
````

### TOOL CALL Bash  2026-12-24T00:07:09

````
command:
cd /WORK/PC-9005747; cat >> out/proof.md <<'E'

## 4. No spin flip at zero energy

**Theorem 7 (no moment).** $\hat m(b):=\sup_{D\ge D_0}\sup_{\omega\in\mathcal G(D,b)}\omega(s)\to0$ as $b\downarrow0$.

If this fails there are $M>0$, $b_n\downarrow0$, $D_n\ge D_0$ and $\omega_n\in\mathcal G(D_n,b_n)$ with $\omega_n(s)\ge2M$. We fix these, write $\Omega_n,K_n$ for the GNS objects, and pass to subsequences freely. Sections 4 and 5 derive a contradiction.

**Proposition 8.** $\lim_{T\to\infty}\limsup_n\langle S^\mp\Omega_n,e^{-TK_n}S^\mp\Omega_n\rangle=0$.

*Proof.* Take $S^-$ and let $z_n=S^-\Omega_n$, $F_n(T)=\langle z_n,e^{-TK_n}z_n\rangle\le1$. $F_n$ is nonincreasing in $T$. Suppose the claim is false. By Helly's theorem we may assume $F_n(T)\to F(T)$ for all $T>0$ with $F(T)\downarrow F>0$ as $T\to\infty$. Since the convergence holds at each fixed $T$, there are $T_n\to\infty$, growing slowly enough, with $F_n(T_n)\to F$ and $F_n(2T_n)\to F$. Put $x_n=e^{-T_nK_n}z_n$, so $\|x_n\|^2=F_n(2T_n)\to F$. In the same way $W_n(T)=\langle S^+x_n,e^{-TK_n}S^+x_n\rangle\to W(T)\downarrow W$ and there are $\tilde T_n\to\infty$ with $W_n(\tilde T_n),W_n(2\tilde T_n)\to W$.

Fix $\rho\ge2/D_0$, $r_n=1-1/(\rho D_n)$, $\kappa_j=r_n^j$ and
$$Q=Q_{n,\rho}=\tfrac12\sum_{j\ge0}\kappa_j(n_{j\uparrow}-n_{j\downarrow})\in\mathcal A_{D_n},$$
a norm convergent sum. As $\kappa_0=1$, $[Q,S^-]=-S^-$. Hence
$$\langle x_n,QS^-\Omega_n\rangle-\langle x_n,S^-Q\Omega_n\rangle=-\langle x_n,z_n\rangle=-F_n(T_n).\tag{4.1}$$

*Bounds on $Q$.* $\|Q\Omega_n\|$, $\|Qx_n\|$ and $\|Q^2x_n\|$ are bounded by $C$. Indeed $Q=\frac12(N_{\kappa\uparrow}-c_\kappa)-\frac12(N_{\kappa\downarrow}-c_\kappa)$. The number $\langle x_n,Q^4x_n\rangle/\|x_n\|^2$ is the mean of $Q^4$ in the path law with insertions $S^-$ and $S^+$ at time distance $2T_n$, at the middle time. By Proposition 2(iii), given the path of one spin, $N_\kappa$ of the other spin lies stochastically between two free variables with the corresponding insertions and levels in $I$. By Lemma 5 their centred fourth moments are at most $C$. The case of $\Omega_n$ is the same without insertions.

*Energy of $Q$.* $Q$ commutes with $Un_\uparrow n_\downarrow$ and $s$. The double commutator $[Q,[H,Q]]$ is $\frac14$ of the second quantization of the matrix with entries $-(\kappa_i-\kappa_j)^2(h_{D_n})_{ij}$ for both spins. With $t_j\le CD_n$ its norm is at most $CD_n\sum_j(\kappa_j-\kappa_{j+1})^2\le CD_n(1-r_n)=C/\rho$. For $x$ in the domain of $K$, $\langle Qx,KQx\rangle=\frac12\langle x,[Q,[H,Q]]x\rangle+\mathrm{Re}\langle Q^2x,Kx\rangle$. With $K_n\Omega_n=0$ and $\|K_nx_n\|\le1/(eT_n)$ we get
$$\|K_n^{1/2}Q\Omega_n\|^2\le C/\rho,\qquad\limsup_n\|K_n^{1/2}Qx_n\|^2\le C/\rho.\tag{4.2}$$

*Insertion of $e^{-TK}$.* For $s_0>0$ and $T_n\ge s_0$ write $1-e^{-T_nK_n}=(1-e^{-s_0K_n})+(e^{-s_0K_n}-e^{-T_nK_n})$. Since $(1-e^{-u})^2\le u$ for $u\ge0$, $|\langle y,(1-e^{-s_0K})w\rangle|\le\sqrt{s_0}\|K^{1/2}y\|\|w\|$. Also $\|(e^{-s_0K_n}-e^{-T_nK_n})z_n\|^2=F_n(2s_0)-2F_n(s_0+T_n)+F_n(2T_n)$, and its limsup is at most $F(2s_0)-F$ because $F_n(2T_n)\le F_n(s_0+T_n)$. So
$$\langle x_n,Qz_n\rangle=\langle Qx_n,z_n\rangle=a_n+\epsilon_n,\quad a_n=\langle x_n,Qx_n\rangle,\quad\limsup_n|\epsilon_n|\le C\big[\sqrt{s_0/\rho}+(F(2s_0)-F)^{1/2}\big].$$
In the same way, applied to the vectors $Q\Omega_n$ and $S^+x_n$,
$$\langle x_n,S^-Q\Omega_n\rangle=\langle S^+x_n,Q\Omega_n\rangle=b_n'+\epsilon_n',\quad b_n'=\langle z_n,e^{-T_nK_n}S^-e^{-\tilde T_nK_n}Q\Omega_n\rangle,$$
with $\limsup_n|\epsilon'_n|\le C[\sqrt{s_0/\rho}+(W(2s_0)-W)^{1/2}]$.

*Order.* $a_n/F_n(2T_n)$ is the mean of $Q$ at the middle time between the insertions. $b'_n/F_n(T_n)$ is the mean of $Q$ at the time $\tilde T_n$ before an interval of length $T_n$ between the insertions. By Proposition 2(iii) and Lemma 6 both are, up to $C(1+\rho)(T_n^{-1}+\tilde T_n^{-1})$, between $\mp\frac12\sum_j\kappa_j(P_{\varepsilon-|b_n|}-P_{\varepsilon+U+|b_n|})_{jj}$. By Lemma 3 this is $\mp(\theta+o(1))$ as $n\to\infty$ and then $\rho\to\infty$ (note $1-r_n\le1/(\rho D_0)$), where
$$2\theta=N(\varepsilon)-N(\varepsilon+U)<1.$$
*Conclusion.* (4.1) gives $F=\lim F_n(T_n)=\lim(-a_n+b_n'-\epsilon_n+\epsilon_n')\le2\theta F+o_\rho(1)+C[2\sqrt{s_0/\rho}+(F(2s_0)-F)^{1/2}+(W(2s_0)-W)^{1/2}]$. The functions $F,W$ do not depend on $\rho$. With $s_0=\sqrt\rho\to\infty$ we get $F\le2\theta F$, so $F=0$, a contradiction. For $S^+$ use $[Q,S^+]=S^+$. The same bounds give $F=\lim(a_n-b_n')\le2\theta F$. ∎

*Remark.* This is the only place where $\Delta>0$ enters through $2\theta<1$. For a free spin ($\Delta=0$, $\varepsilon<0<\varepsilon+U$) one has $2\theta=1$, and there the moment does not vanish.

## 5. The transverse charge

**5.1 Limit state.** By compactness $D_n\to D\in[D_0,\infty]$. Let $\mathcal A$ be the CAR algebra over $(\mathbb C\oplus L^2(\mathbb R))\otimes\mathbb C^2$. Extend $h_{D_n}$ to $\mathbb C\oplus L^2(\mathbb R)$ by multiplication by $k$ on $|k|\ge D_n$, and $\omega_n$ by the product with the decoupled vacuum there. We may assume $\omega_n\to\omega$ weak* on $\mathcal A$.

*The dynamics converges.* The resolvent of $h_{D_n}$ maps $(a,\psi)$ to $(a',\frac{\psi+ga'1_n}{z-k})$ with $a'=G_n(z)(a+g\int\frac{1_n\psi}{z-k}dk)$, $1_n=1_{(-D_n,D_n)}$, $G_n(z)=(z-\varepsilon-\Lambda_{D_n}(z))^{-1}$. It converges strongly to the operator $R(z)$ of the same form with $D$ in place of $D_n$, where $\Lambda_\infty(z)=\mp i\Delta$ for $\pm\mathrm{Im}z>0$. $R$ satisfies the resolvent equation and $R(z)^*=R(\bar z)$. If $R(z)(a,\psi)=0$ then $a'=0$, so $\psi=0$, so $a=0$. Hence $R$ is the resolvent of a self-adjoint operator $h_D$, and $e^{ith_{D_n}}\to e^{ith_D}$ strongly, locally uniformly in $t$. With the Dyson series in the bounded terms $Un_\uparrow n_\downarrow-b_ns$ the automorphisms $\alpha^{(n)}_t$ of $\mathcal A$ converge strongly, locally uniformly in $t$, to a strongly continuous group $\alpha_t$ (with $b=0$).

*The limit is a ground state.* $\omega$ is $\alpha$-invariant, and $\omega(A^*\alpha_t(A))=\lim\omega_n(A^*\alpha_t^{(n)}(A))$ is the Fourier transform of a measure on $[0,\infty)$. So its GNS representation has $K\ge0$, $K\Omega=0$, $e^{itK}A\Omega=\alpha_t(A)\Omega$. The spectral measures of $K_n$ at $S^\mp\Omega_n$ converge weakly to the ones of $K$ at $S^\mp\Omega$. So $\langle S^\mp\Omega,e^{-TK}S^\mp\Omega\rangle=\lim_n\langle S^\mp\Omega_n,e^{-TK_n}S^\mp\Omega_n\rangle$, and Proposition 8 yields
$$1_{\{0\}}(K)S^-\Omega=1_{\{0\}}(K)S^+\Omega=0.\tag{5.1}$$
Since $S^+S^--S^-S^+=s$, it remains to show $\omega(s)=0$, because $\omega(s)=\lim\omega_n(s)\ge2M$.

**5.2 Outgoing and incoming fields.** Let $f\in C_c^\infty(-D,D)$. From $[H,c_\sigma(k)]=-kc_\sigma(k)-gd_\sigma$ one gets, for each $D_n$ and then in the limit,
$$\alpha_t(c_\sigma(e^{-ikt}f))=c_\sigma(f)-ig\int_0^t\Big(\int\bar f(k)e^{iks'}dk\Big)\alpha_{s'}(d_\sigma)ds'.\tag{5.2}$$
The inner integral decays faster than any power of $s'$. So $c_{out}(f)=\lim_{t\to+\infty}$ and $c_{in}(f)=\lim_{t\to-\infty}$ of (5.2) exist in norm. They satisfy the CAR, extend to $f\in L^2(-D,D)$, and $\alpha_t(c_{out}(f))=c_{out}(e^{ikt}f)$, same for $in$. If $f$ is supported in $k>0$ then $c_{out}(f)\Omega=0$. Indeed for a test function $\phi$ with $\int\bar\phi(t)e^{ikt}dt=1$ on the support of $f$ and $\hat\phi(E)=\int\phi(t)e^{itE}dt=0$ for $E\ge0$, $c_{out}(f)\Omega=\int\phi(t)e^{itK}c_{out}(f)\Omega dt=\hat\phi(K)c_{out}(f)\Omega=0$. Similarly $c^*_{out}(f)\Omega=0$ for $f$ supported in $k<0$. So $\Omega$ is the Fock vacuum (filled negative momenta) of the outgoing fields, and of the incoming fields. All this also holds for $\omega_n$ with $\alpha^{(n)}$.

Let $\chi\in C_c^\infty(\mathbb R)$ be even, $0\le\chi\le1$, $\chi=1$ on $|k|\le\nu:=D_0/4$, $\chi=0$ on $|k|\ge D_0/2$, with $\tilde\chi=\sqrt{1-\chi^2}$ smooth. Let $f_x(k)=\chi(k)e^{-ikx}$. By (5.2), for every $m$ and $x\ge1$,
$$\|c_{out}(f_x)-c(f_x)\|+\|c_{in}(f_{-x})-c(f_{-x})\|\le2g\int_0^\infty\Big|\int\chi(k)e^{ik(s'+x)}dk\Big|ds'\le C_mx^{-m}.\tag{5.3}$$
For a bounded $w$ with compact support put $B(w)=\frac1{2\pi}\int w(x)c^*_\downarrow(f_x)c_\uparrow(f_x)dx=c_\downarrow^*(\chi w\chi)c_\uparrow$, where $w$ in the last expression acts by multiplication in the position $x$ conjugate to $k$ (kernel $\frac1{2\pi}\int w(x)e^{-i(k-k')x}dx$). $B_{out}(w)$ and $B_{in}(w)$ are the same with $c_{out},c_{in}$. As $e^{ikt}f_x=f_{x-t}$, $\alpha_t(B_{out}(w))=B_{out}(w(\cdot+t))$, so for smooth $w$
$$KB_{out}(w)\Omega=-iB_{out}(w')\Omega,\qquad KB_{in}(w)\Omega=-iB_{in}(w')\Omega.\tag{5.4}$$

**5.3 The high momenta.** **Lemma 9.** In the state $\omega_n$ let $\mathcal E$ be a trace class operator on $L^2(-D_n,D_n)$ with kernel supported in $|k|,|k'|\ge\nu$, with blocks $\mathcal E^{\pm\pm}$ according to the signs of $k,k'$. Then $\|c^*_\downarrow\mathcal Ec_\uparrow\Omega_n\|\le C(\|\mathcal E^{++}\|+\|\mathcal E^{--}\|+\|\mathcal E^{+-}\|_1+\|\mathcal E^{-+}\|_1)$, with $C$ independent of $n$.

*Proof.* The off-diagonal blocks are clear since $\|c^*_\downarrow\mathcal Ec_\uparrow\|\le\|\mathcal E\|_1$. For $f$ supported in $k\ge\nu$, $c_{out}(f)\Omega_n=0$ and (5.2) give $c_\uparrow(f)\Omega_n=\int\bar f(k)\Phi(k)dk$ with $\Phi(k)=-g(K_n+k)^{-1}d_\uparrow\Omega_n$, so $\|\Phi(k)\|\le g/k$. The same argument for the product: $\frac d{ds'}\alpha_{s'}(c_\downarrow(e^{-iks'}f')c_\uparrow(e^{-iks'}f))$ contains one factor $d$ and one factor $c$, and the limit at $s'=\infty$ kills $\Omega_n$. This gives $c_\downarrow(f')c_\uparrow(f)\Omega_n=\iint\bar f'(k')\bar f(k)\Phi_2(k',k)$ with
$$\Phi_2(k',k)=g^2(K_n+k+k')^{-1}\big[d_\downarrow(K_n+k)^{-1}d_\uparrow-d_\uparrow(K_n+k')^{-1}d_\downarrow\big]\Omega_n$$
up to a global sign, hence $\|\Phi_2(k',k)\|\le\frac{g^2}{k+k'}\big(\frac1k+\frac1{k'}\big)=\frac{g^2}{kk'}$. Let $\{e_i\}$ be an orthonormal basis of $L^2(\nu,D_n)$ and $\Psi_i=c_\uparrow(\mathcal E^{++*}e_i)\Omega_n$. Then $Y=c^*_\downarrow\mathcal E^{++}c_\uparrow\Omega_n=\sum_ic_\downarrow^*(e_i)\Psi_i$ and by the CAR
$$\|Y\|^2=\sum_i\|\Psi_i\|^2-\sum_{ij}\langle c_\downarrow(e_j)\Psi_i,c_\downarrow(e_i)\Psi_j\rangle\le\sum_i\|\Psi_i\|^2+\sum_{ij}\|c_\downarrow(e_j)\Psi_i\|^2.$$
The first sum is the squared norm of $(\mathcal E^{++}\otimes1)\Phi$ in $L^2(\nu,D_n)\otimes\mathcal H$, at most $\|\mathcal E^{++}\|^2g^2/\nu$. The second is at most $\|\mathcal E^{++}\|^2\iint\|\Phi_2\|^2\le\|\mathcal E^{++}\|^2g^4/\nu^2$. For $\mathcal E^{--}$ write $c_\downarrow^*(k)c_\uparrow(k')=-c_\uparrow(k')c^*_\downarrow(k)$ and repeat the argument with holes. ∎

**5.4 The approximate charge.** Let $h\in C_c^\infty(\mathbb R)$ be even, $0\le h\le1$, $h=1$ on $[-1,1]$, $h=0$ off $[-2,2]$, $h_R(x)=h(x/R)$. Let $\tilde\chi_n=\tilde\chi1_n$ and for $\rho\ge1$
$$T_{n,\rho}=S^-+B(h_\rho)+c^*_\downarrow\tilde\chi_nh_\rho\tilde\chi_nc_\uparrow\in\mathcal A,\qquad\eta_{n,\rho}=c^*_\downarrow\tilde\chi_nh_\rho\tilde\chi_nc_\uparrow\Omega_n.$$
The operators $\chi h_\rho\chi$, $\tilde\chi_nh_\rho\tilde\chi_n$ are products of two Hilbert-Schmidt operators, so trace class. The blocks of $\tilde\chi_nh_\rho\tilde\chi_n$ with $k,k'$ of opposite sign have the kernel $\frac{1}{2\pi}\hat h_\rho(k-k')$ times factors at most 1, with $|k-k'|=|k|+|k'|\ge2\nu$ and $\hat h_\rho(q)=\rho\hat h(\rho q)$. A smooth kernel $\mathcal M$ on $(\nu,\infty)\times(-\infty,-\nu)$ that decays with its derivatives is a superposition of the rank one kernels $1_{(\nu,p)}\otimes1_{(-q,-\nu)}$ with weight $\partial\partial\mathcal M$, so its trace norm is at most $\iint|\partial_p\partial_q\mathcal M|\sqrt{pq}$, here $\le C_m\rho^{-m}$. Lemma 9 gives $\|\eta_{n,\rho}\|\le C$, uniformly in $n$ and $\rho$. The same holds with $h_\rho'$ in place of $h_\rho$, with the bound $C/\rho$.

*Commutator.* $[k,h_\rho]=-ih'_\rho$. $S^-$ and the bath bilinears commute with $Un_\uparrow n_\downarrow$, and $-b_n[s,S^-]=2b_nS^-$. For the hybridization, $[V,T_{n,\rho}]=g\,(c_\downarrow^*(\mathsf r)d_\uparrow-d_\downarrow^*c_\uparrow(\mathsf r))$ with $\mathsf r=1_n-(\chi h_\rho\chi+\tilde\chi_nh_\rho\tilde\chi_n)1_n=\chi(1-h_\rho)\chi+\tilde\chi_n(1-h_\rho)\tilde\chi_n1_n$ (as functions of $k$, using $\chi^2+\tilde\chi^2=1$). The Fourier transform of $\chi$ decays fast, and the one of $\tilde\chi_n1_n$ is bounded by $C/|x|$ for $|x|\ge1$, uniformly in $n$. So $\|\mathsf r\|\le C\rho^{-1/2}$, and altogether
$$K_nT_{n,\rho}\Omega_n=-iB(h'_\rho)\Omega_n+e_{n,\rho},\qquad\|e_{n,\rho}\|\le C(\rho^{-1/2}+b_n).\tag{5.5}$$

*Limit $n\to\infty$.* For $A\in\mathcal A$, $|\langle A\Omega_n,\eta_{n,\rho}\rangle|\le C\omega_n(A^*A)^{1/2}$. Along a subsequence, common to all $\rho\in\mathbb N$ and a countable dense set of $A$, the left side converges. By Riesz there is $\eta_\rho\in\mathcal H_\omega$ with $\langle A\Omega,\eta_\rho\rangle=\lim_n\langle A\Omega_n,\eta_{n,\rho}\rangle$ and $\|\eta_\rho\|\le C$. Put $v_\rho=S^-\Omega+B(h_\rho)\Omega+\eta_\rho$. For $\phi\in C_c^\infty(\mathbb R)$ let $A_\phi^{(n)}=\int\phi(t)\alpha_t^{(n)}(A)dt$ and $A_\phi=\int\phi(t)\alpha_t(A)dt$. Then $K_nA^{(n)}_\phi\Omega_n=i\int\phi'(t)\alpha^{(n)}_t(A)dt\,\Omega_n$, and $A^{(n)}_\phi\to A_\phi$, $A^{(n)}_{\phi'}\to A_{\phi'}$ in norm. Passing to the limit in $\langle K_nA_\phi^{(n)}\Omega_n,T_{n,\rho}\Omega_n\rangle=\langle A^{(n)}_\phi\Omega_n,K_nT_{n,\rho}\Omega_n\rangle$ with (5.5) gives $\langle KA_\phi\Omega,v_\rho\rangle=\langle A_\phi\Omega,-iB(h_\rho')\Omega+e_\rho\rangle$ with $\|e_\rho\|\le C\rho^{-1/2}$. The vectors $A_\phi\Omega$ span a core of $K$ (dense and invariant under $e^{itK}$). So $v_\rho$ is in the domain of $K$ and
$$Kv_\rho=-iB(h_\rho')\Omega+e_\rho,\qquad\|e_\rho\|\le C\rho^{-1/2}.\tag{5.6}$$

*Removal of $\rho$.* Fix $R\ge1$, $\rho>2R$, and $u=h_\rho-h_R$, supported in $R\le|x|\le2\rho$, $u=u^++u^-$ according to the sign of $x$. By (5.3)
$$\|B(u)-B_{out}(u^+)-B_{in}(u^-)\|\le C_mR^{-m}\quad\text{for all }\rho.\tag{5.7}$$
Put $y_{R,\rho}=v_\rho-B_{out}(u^+)\Omega-B_{in}(u^-)\Omega$. It equals $S^-\Omega+B(h_R)\Omega+\eta_\rho$ up to an error bounded by (5.7), so its norm is bounded uniformly in $\rho$. By (5.4), (5.6) and (5.3) applied to $h'_\rho$, $Ky_{R,\rho}=J_R+o(1)$ in norm as $\rho\to\infty$, with
$$J_R=-i\big[B_{out}(h_R'1_{x>0})+B_{in}(h'_R1_{x<0})\big]\Omega.$$
A weak limit point $y_R=y_R^-$ of $y_{R,\rho}$ then satisfies exactly, because the graph of $K$ is weakly closed,
$$Ky_R=J_R.\tag{5.8}$$

*The moment.* Let $y_R^+$ be built in the same way from $T_{n,\rho}^*$ (up and down exchanged). The bath bilinears commute with $S^\pm$, so $\langle T_{n,\rho}\Omega_n,S^-\Omega_n\rangle-\langle S^+\Omega_n,T_{n,\rho}^*\Omega_n\rangle=\omega_n([T_{n,\rho}^*,S^-])=\omega_n([S^+,S^-])=\omega_n(s)$. In the limit $\omega(s)=\langle v^-_\rho,S^-\Omega\rangle-\langle S^+\Omega,v^+_\rho\rangle$. The subtracted terms contribute $\omega([B_{out}(u^+)^*+B_{in}(u^-)^*,S^-])$, which is $O(R^{-m})$ by (5.7) because $B(u)^*$ commutes with $S^-$. So
$$\omega(s)=\langle y_R^-,S^-\Omega\rangle-\langle S^+\Omega,y_R^+\rangle+O(R^{-m}).\tag{5.9}$$

**5.5 End of the proof of Theorem 7.** We show $\langle y_R,z\rangle\to0$ as $R\to\infty$ for $z=S^-\Omega$. The other term is the same with the spins exchanged. Let $E(\cdot)$ be the spectral measure of $K$ and $\mu(A)=\langle z,E(A)z\rangle$. By (5.1) $\mu(\{0\})=0$.

By 5.2, $\Psi\mapsto\iint_{k>0,k'<0}\Psi(k,k')c^*_{out,\downarrow}(k)c_{out,\uparrow}(k')\Omega$ is an isometry from $L^2$ that carries multiplication by $k-k'=k+|k'|$ to $K$. Let $\mathsf G_{out}$ be the image of $\frac1{2\pi}\chi(k)\chi(k')$ and define $\mathsf G_{in}$ likewise. Since $c^*_\downarrow c_\uparrow$ has no vacuum part, $B_{out}(w)\Omega=\hat w(K)\mathsf G_{out}$ with $\hat w(E)=\int w(x)e^{-iEx}dx$. With $\gamma(q)=-\int_0^\infty h'(y)e^{-iqy}dy$ and $h'$ odd,
$$J_R=i\big[\gamma(RK)\mathsf G_{out}-\overline{\gamma}(RK)\mathsf G_{in}\big].$$
Here $\gamma=\gamma_1-i\gamma_2$ with real $\gamma_1,\gamma_2$, $\gamma_1(0)=1$, $|\gamma_1|\le C$, $\gamma_1(q)\to0$ as $q\to\infty$, and $|\gamma_2(q)|\le C\min(q,1/q)$. Let $\alpha(A)=\langle\mathsf G_{out},E(A)z\rangle$, $\beta(A)=\langle\mathsf G_{in},E(A)z\rangle$, complex measures of finite total variation on $[0,D_0]$. The measure of pairs with $k+|k'|\in dE$ is $E\,dE$, so $\|E(A)\mathsf G_{out}\|^2\le\int_AEdE$ and, by Cauchy-Schwarz over partitions,
$$|\alpha|(A)+|\beta|(A)\le C\Big(\int_AEdE\Big)^{1/2}\mu(A)^{1/2}.\tag{5.10}$$
By (5.8), for Borel sets $A\subset(0,\infty)$ away from 0,
$$\langle y_R,E(A)z\rangle=-i\int_AE^{-1}\big[\gamma_1(RE)\,d(\alpha-\beta)+i\gamma_2(RE)\,d(\alpha+\beta)\big].\tag{5.11}$$
*The $\gamma_2$ part.* For $\delta>0$ and $A_i=(2^{-i-1}\delta,2^{-i}\delta]$, (5.10) gives $\int_{A_i}E^{-1}|\gamma_2(RE)|d(|\alpha|+|\beta|)\le C\min(q_i,1/q_i)\mu(A_i)^{1/2}$ with $q_i=2^{-i}\delta R$. As $\sum_i\min(q_i,1/q_i)^2\le C$, the integral over $(0,\delta]$ is at most $C\mu((0,\delta])^{1/2}$, uniformly in $R$. Over $(\delta,\infty)$ it is at most $\frac C{\delta^2R}$.
*The $\gamma_1$ part.* The left side of (5.11) is a measure of total variation at most $\|y_R\|\|z\|<\infty$. Take $R=1$. With the bound on the $\gamma_2$ part, $E^{-1}\gamma_1(E)(\alpha-\beta)$ has finite total variation near 0. As $\gamma_1\ge\frac12$ near 0, $E^{-1}|\alpha-\beta|$ is a finite measure on $(0,\infty)$. This measure does not depend on $R$, so $\int E^{-1}\gamma_1(RE)d(\alpha-\beta)\to0$ as $R\to\infty$ by dominated convergence.

Since $E(\{0\})z=0$, $\limsup_R|\langle y_R,z\rangle|\le C\mu((0,\delta])^{1/2}$ for every $\delta>0$, so the limit is 0. By (5.9) $\omega(s)=0$. This contradicts $\omega(s)\ge2M$ and proves Theorem 7. ∎
E
grep -n ';' out/proof.md | head; date -u
````

### TOOL RESULT  2026-12-24T00:07:09

````
Thu Dec 24 00:07:09 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:09:20

````
command:
cd /WORK/PC-9005747; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a=s.index("By the standard theorem on limits of KMS states"); b=s.index("Imaginary time correlations converge as well")
s=s[:a]+r"""Each $\omega\in\mathcal G(D,b)$ is a ground state: in its GNS representation with vector $\Omega$ there is a self-adjoint $K\ge0$ with $K\Omega=0$ and $\alpha_t(A)\Omega=e^{itK}A\Omega$. Indeed $\omega$ is invariant, and for the thermal state $\omega_\beta(A^*\alpha_t(A))=\int e^{itE}d\nu_\beta(E)$, $\omega_\beta(\alpha_t(A)A^*)=\int e^{itE}d\nu'_\beta(E)$ with $d\nu_\beta=e^{\beta E}d\nu_\beta'$ (the KMS condition, first in finite volume). So $\nu_\beta((-\infty,-\delta])\le e^{-\beta\delta}\|A\|^2$, and in the limit $\beta\to\infty$ the measure lives on $[0,\infty)$. """+s[b:]
open(p,'w').write(s)
E
cat >> out/proof.md <<'E'

## 6. Uniqueness at finite $D$

In this section $\beta=N\ell$ with $N$ even. Let $F$ be a bounded increasing function of $(n_\uparrow,n_\downarrow)$ at times $t_1<\dots<t_m$ in $[\ell/4,\ell/2]$. Let $\theta_uF$ be $F$ with all times shifted by $u$ and $\mathcal RF$ be $F$ with the times reflected, $t\to\ell-t$. Put
$$f=\frac2\ell\int_0^{\ell/4}(\theta_uF+\mathcal R\theta_uF)\,du.$$
This function of the path on the block $[0,\ell]$ is increasing and reflection symmetric. Let $f_i$ be its copy in block $i$ and
$$p_\beta(\delta,b)=\frac1\beta\log\frac{Z_\beta(\delta,b)}{Z_{bath}},\qquad Z_\beta(\delta,b)=Z_\beta\,E_\beta\Big[e^{\delta\sum_if_i+b\int_0^\beta s}\Big],$$
where $E_\beta$ is the law with $b=0$. $p_\beta$ is convex. $E_\beta^{\delta,b}$ denotes the tilted law.

**Lemma 10.** For $0<\delta,b\le1$ and with $C_F$ depending on $m,\ell,\|F\|$ only,
$$E_\beta[F]\le\frac{\ell}{\delta}[p_\beta(\delta,0)-p_\beta(0,0)]\le E_\beta[F]+C_F\big(E^{0,b}_\beta[s]+\delta/b\big).$$
*Proof.* The law $E_\beta$ is invariant under translations and reflections ($H$ has real matrix elements), so $E_\beta[f]=E_\beta[F]$. By convexity the middle term lies between $E_\beta[f]$ and $E_\beta^{\delta,0}[f]$. By Proposition 2(i) the tilted law dominates $E_\beta$. Take a monotone coupling $x\ge y$ of the values at the times $t_i+u$. Then $|E^{\delta,0}_\beta[\theta_uF]-E_\beta[\theta_uF]|\le2\|F\|\,\mathrm{Prob}(x\ne y)\le2\|F\|\sum_iE^{\delta,0}_\beta[s(t_i+u)]$, because $s$ is the sum of the two coordinates $n_\uparrow,-n_\downarrow$, a difference in a coordinate is at least 1, and $E_\beta[s]=0$. The average over $u$, and the reflected term treated in the same way, give at most $C_F\,\ell^{-1}\int_0^\ell E_\beta^{\delta,0}[s(t)]dt=C_F\partial_bp_\beta(\delta,0)$. By convexity in $b$ and $|\partial_\delta p_\beta|\le2\|F\|/\ell$, $\partial_bp_\beta(\delta,0)\le b^{-1}[p_\beta(\delta,b)-p_\beta(\delta,0)]\le b^{-1}[p_\beta(0,b)-p_\beta(0,0)]+4\delta\|F\|/(\ell b)\le E_\beta^{0,b}[s]+4\delta\|F\|/(\ell b)$. ∎

**Lemma 11 (tilted traces).** Let $\langle X_1(\tau_1)X_2(\tau_2)\rangle_\delta$ be the correlation of two bounded operators in the trace that defines $Z_\beta(\delta,0)$, $0\le\delta\le1$, $N\ge4$. It is at most $C_F\|X_1\|\|X_2\|$, with $C_F$ independent of $\beta,L,D$ and of all parameters of $H$.

*Proof.* Take $L$ finite. $Z_\beta(\delta,0)=\mathrm{Tr}\,\mathcal T^N$ with the block operator $\mathcal T=\sum_k\frac{\delta^k}{k!}\,[f^k]$, where $[f^k]$ is an average, over shifts, of products of factors $e^{-\tau_iH}$ with $\sum\tau_i=\ell$ and of occupation projections. The number of terms is at most $(2\cdot4^m)^k$ with coefficients at most $\|F\|^k$. $\mathcal T$ is real symmetric because $f$ is reflection symmetric. In the occupation basis $\mathcal T\ge e^{-\delta\|F\|}e^{-\ell H}\ge0$ entrywise, so $\mathrm{Tr}\,\mathcal T^N\ge e^{-N\|F\|}\mathrm{Tr}\,e^{-\beta H}$. Let $\|X\|_N=(\mathrm{Tr}|X|^N)^{1/N}$. As $N$ is even, $\|\mathcal T\|_N^N=\mathrm{Tr}\,\mathcal T^N$. If operators $X$ are inserted in a block, Hölder's inequality with exponents $\ell N/\tau_i$ for the factors $e^{-\tau_iH}$ bounds the $\|\cdot\|_N$ norm of the block by $e^{2\cdot4^m\|F\|}\prod\|X\|\,(\mathrm{Tr}\,e^{-\beta H})^{1/N}\le C_F\prod\|X\|\,\|\mathcal T\|_N$. Hölder's inequality for the product of $N$ blocks, at most two of them modified, gives the claim. ∎

**Lemma 12.** Fix $D$. Let $N\to\infty$ through even numbers, $\ell_N\to\ell>0$, $\beta=N\ell_N$, and let $F$ be rescaled, with times $t_i\ell_N/\ell$. Then $p_\beta(\delta,0)$ converges for every $0\le\delta\le1$, to a limit that does not depend on the sequence.

*Proof.* Integrating out the bath, $Z_\beta(\delta,0)/Z_{bath}$ depends on the bath only through the kernel $K(\tau)=\int\nu(dk)\frac{e^{-k\tau}}{1+e^{-\beta k}}$, $0<\tau<\beta$, extended antiperiodically, where $\nu=g^21_{(-D,D)}dk$: the bath contributes the factor $T\exp\sum_\sigma\iint d_\sigma^*(t)K(t-t')d_\sigma(t')dtdt'$. (i) Let $V_\lambda$ be the part of the hybridization with $|k|<\lambda$. $\|V_\lambda\|\le C\sqrt\lambda$. Multiply it by $\vartheta\in[0,1]$. The chain construction works for each $\vartheta$ (with real diagonal terms), so Lemma 11 gives $|\partial_\vartheta\log Z|\le\beta C_F\|V_\lambda\|$. Removing the modes $|k|<\lambda$ from the hybridization changes $p_\beta$ by at most $C_F\sqrt\lambda$. (ii) Replace the measure $g^2dk$ on $\lambda<|k|<D$ by finitely many point masses with mesh $\eta$. For $|k|\ge\lambda$, $|\partial_k\frac{e^{-k\tau}}{1+e^{-\beta k}}|\le C_\lambda(e^{-\lambda\tau/2}+e^{-\lambda(\beta-\tau)/2})$, so the kernel changes by $\delta K$ with $\int_0^\beta|\delta K|\le C_{\lambda,D}\eta$. The kernels $K+\vartheta\delta K$, $0\le\vartheta\le1$, belong to baths with a positive measure $\nu$, so Lemma 11 applies and $|\partial_\vartheta\log Z|\le2\beta C_F\int_0^\beta|\delta K|$. (iii) For a bath with finitely many coupled levels $Z=\mathrm{Tr}\,\mathcal T^N$ in finite dimension, up to decoupled modes that cancel, with $\mathcal T=\mathcal T_{\ell_N}$ self-adjoint and norm continuous in $\ell_N$, and $N$ even. So $\frac1N\log\mathrm{Tr}\,\mathcal T^N\to\log\|\mathcal T_\ell\|$. The logarithm of $Z_{bath}$ divided by $N$ converges too. Hence the upper and lower limits of $p_\beta(\delta,0)$ over all such sequences differ by at most $C_F\sqrt\lambda+C_F C_{\lambda,D}\eta$. Let $\eta\to0$, then $\lambda\to0$. ∎

**Proposition 13.** For every $D>0$: for each finite set of times the joint law of $(n_\uparrow,n_\downarrow)$ under $E_\beta$ converges as $\beta\to\infty$, along every sequence, to the same limit $E_D$. $\mathcal G(D,0)$ states coincide on operators invariant under the two particle number symmetries. $n_D$ and $G_D(z)=\lim_\beta G_\beta(z)$ exist, locally uniformly in $\mathrm{Im}\,z>0$.

*Proof.* Apply Section 4 and 5 with $D_0=D$. The functions $\prod_{i\in A}n_\uparrow(t_i)\prod_{i\in B}(1-n_\downarrow(t_i))$ are increasing and span all functions of finitely many occupations. By translation invariance and for $\ell$ large their times lie in $[\ell/4,\ell/2]$. Given $\beta_j\to\infty$ choose even $N_j$ with $\ell_j=\beta_j/N_j\to\ell$. Under $E_\beta$, $\mathrm{Prob}(n_\sigma(t)\ne n_\sigma(t'))\le2|t-t'|\|[H,n_\sigma]\|\le C_D|t-t'|$, so the rescaling of times does not matter in the limit. By compactness $\limsup_\beta E_\beta^{0,b}[s]\le\hat m(b)$. Lemma 10 with $\delta=b^2$ and Lemma 12 show that the limit points of $E_\beta[F]$, over all sequences, differ by at most $C_F(\hat m(b)+b)$. Now $b\to0$ and Theorem 7 give the first claim.

By 1.2 the limit law determines $\omega(n_{\sigma_0}\alpha_{i\tau_1}(n_{\sigma_1})\alpha_{i(\tau_1+\tau_2)}(n_{\sigma_2})\cdots)$ for $\tau_i\ge0$ and $\omega\in\mathcal G(D,0)$. These are entire functions of the $\tau_i$, so $\omega$ is determined on the norm closed algebra $\mathcal B$ generated by all $\alpha_t(n_\sigma)$, $t\in\mathbb R$. $\mathcal B$ is closed under $\mathrm{ad}_H$ on polynomials. $[H,n_{0\sigma}]$ is a multiple of $c_1^*c_0-c_0^*c_1$ (spin $\sigma$ omitted), and its commutator with $n_0$ is a multiple of $c_1^*c_0+c_0^*c_1$. So $c_0^*c_1,c_1^*c_0\in\mathcal B$, then $c_1^*c_0c_0^*c_1=n_1(1-n_0)$ and $c_0^*c_1c_1^*c_0=n_0(1-n_1)$ are in $\mathcal B$, and $n_1=n_1(1-n_0)+n_0-n_0(1-n_1)\in\mathcal B$. $[H,n_1]$ now gives $c_1^*c_2-c_2^*c_1$, and by induction all $c_{i\sigma}^*c_{j\sigma}\in\mathcal B$. They generate all operators invariant under both number symmetries. In particular $\{d_\sigma,\alpha_t(d_\sigma^*)\}\in\mathcal B$, and $\omega_\beta(\{d_\sigma,\alpha_t(d_\sigma^*)\})=\int e^{itE}\varrho_\beta(dE)$ converges for every $t$ to a continuous function. So the probability measures $\varrho_\beta$ converge weakly to some $\varrho_D$, and $G_\beta(z)=\int\frac{\varrho_\beta(dE)}{z-E}\to\int\frac{\varrho_D(dE)}{z-E}$ locally uniformly in $\mathrm{Im}z>0$. This covers all Matsubara sequences with $\omega_{(j)}\to\omega>0$. ∎

**Lemma 14 (self-energy bounds).** For $0<\beta\le\infty$ and $\mathrm{Im}z>0$, $G_\beta(z)^{-1}=z-\varepsilon-\Lambda_D(z)-\Sigma_\beta(z)$ with $\Sigma_\beta(z)=U\langle n\rangle+\sigma_\beta(z)$, $\mathrm{Im}\,\sigma_\beta\le0$, $|\sigma_\beta(z)|\le U^2/(4\mathrm{Im}z)$. In particular $|G_\beta(i\omega)|\le(\omega+\frac{2\Delta}\pi\arctan\frac D\omega)^{-1}$.

*Proof.* On $\mathcal A_D$ use the inner product $\langle A|B\rangle=\omega_\beta(A^*B+BA^*)$. By stationarity $\mathcal L=\mathrm{ad}_H$ is symmetric and generates the unitary group $\alpha_t$ on the completion. $G_\beta(z)=\langle d^*|(z-\mathcal L)^{-1}d^*\rangle$. The vectors $d_\sigma^*$ and $c_\sigma^*(f)$ satisfy $\langle d^*|d^*\rangle=1$, $\langle c^*(f)|c^*(f')\rangle=\langle f,f'\rangle$, $\langle d^*|c^*(f)\rangle=0$. Moreover $\mathcal Lc^*_\sigma(f)=c_\sigma^*(kf)+g(\int f)d_\sigma^*$ and $\mathcal Ld_\sigma^*=\varepsilon d_\sigma^*+Un_{-\sigma}d_\sigma^*+gc_\sigma^*(1)$. The vector $w=U(n_{-\sigma}-\langle n\rangle)d_\sigma^*$ is orthogonal to $d_\sigma^*$ and to all $c^*_\sigma(f)$, and $\|w\|^2=U^2(\langle n\rangle-\langle n\rangle^2)\le U^2/4$. Let $\mathcal Q$ be the projection orthogonal to $d^*_\sigma$. $\mathcal{QLQ}$ is self-adjoint and leaves the space of the $c_\sigma^*(f)$ and its orthogonal complement in the range of $\mathcal Q$ invariant. The Schur complement formula gives the claim with $\sigma_\beta(z)=\langle w|(z-\mathcal{QLQ})^{-1}w\rangle$. The last bound follows from $\mathrm{Im}\,G_\beta(i\omega)^{-1}\ge\omega+\frac{2\Delta}\pi\arctan\frac D\omega$. ∎

## 7. Removal of the band cutoff and the law of large numbers

**Lemma 15.** Let $D'>D\ge D_0$, $\beta=N\ell$, and $q_{\beta,D}(\delta)=p_{\beta,D}(\delta,0)-p_{\beta,D}(0,0)$. Then $|q_{\beta,D'}(\delta)-q_{\beta,D}(\delta)|\le C_FD^{-1/2}$, uniformly in $\beta\ge4\ell$, $0\le\delta\le1$, $D'$.

*Proof.* $\partial_DK(\tau)=\frac{g^2}{1+e^{-\beta D}}(e^{-D\tau}+e^{-D(\beta-\tau)})$ for $0<\tau<\beta$. Hence
$$\partial_D\log\frac{Z_\beta(\delta,0)}{Z_{bath}}=\pm\frac{g^2}{1+e^{-\beta D}}\sum_\sigma\int_0^\beta d\tau_0\int_0^\beta d\tau\,e^{-D\tau}W_\delta(\tau_0,\tau),$$
$W_\delta(\tau_0,\tau)=\langle d_\sigma(\tau_0+\tau)d_\sigma^*(\tau_0)+d_\sigma^*(\tau_0+\tau)d_\sigma(\tau_0)\rangle_\delta$, with one overall sign. The interchange is justified by the norm convergent expansion in $K$. $W_\delta(\tau_0,0)=1$ and $|W_\delta|\le C_F$ by Lemma 11. If no projection in the expansion of the tilt has its time in $(\tau_0,\tau_0+\tau)$, the $\tau$-derivative of the integrand is the insertion of $[H,d]$ or $[H,d^*]$, of norm at most $C(1+g\sqrt{2D})$. In the term of order $k$ of the tilt expansion of a block there are at most $km$ projection times, so the measure of the $\tau_0$ in a block for which one of them lies in $(\tau_0,\tau_0+\tau)$ is at most $2km\tau$. Summing over $k$ as in Lemma 11, $\frac1\beta\int_0^\beta|W_\delta(\tau_0,\tau)-1|d\tau_0\le C_F\tau(1+\sqrt D)$. The same holds for $\delta=0$. So $|\partial_Dq_{\beta,D}(\delta)|\le C_F\int_0^\infty e^{-D\tau}\tau(1+\sqrt D)d\tau\le C_FD^{-3/2}$. Integrate over $D$. ∎

**Proposition 16.** For every function $F$ of finitely many occupations, $\lim_{D\to\infty}E_D[F]$ exists. In particular $n=\lim_Dn_D$ exists. Moreover, uniformly in $D\ge D_0$,
$$\zeta(T):=\sup_{D\ge D_0}E_D\Big|\frac1T\int_0^Tn_\uparrow(t)dt-n_D\Big|\to0\quad(T\to\infty).$$
*Proof.* For the first claim take $F$ increasing. Let $\beta\to\infty$ in Lemma 10 with $\delta=b^2$: $|E_D[F]-\ell b^{-2}q_D(b^2)|\le C_F(\hat m(b)+b)$ with $q_D=\lim_\beta q_{\beta,D}$ (Lemma 12). By Lemma 15 $q_D(b^2)$ converges as $D\to\infty$. So the oscillation of $E_D[F]$ as $D\to\infty$ is at most $C_F(\hat m(b)+b)$ for each $b$, hence 0 by Theorem 7.

For the second claim use the tilt $e^{\delta\int_0^\beta n_\uparrow}$ with $0<|\delta|\le1$ and $\pi_\beta(\delta)=\frac1\beta\log E_\beta[e^{\delta\int_0^\beta n_\uparrow}]$. As in Lemma 10, for $\delta>0$ the tilted law dominates $E_\beta$, and in a monotone coupling the increase of $n_\uparrow$ is at most the increase of $s$. So $n_\beta\le\pi_\beta(\delta)/\delta\le n_\beta+E_\beta^{0,b}[s]+\delta/b$ for $0<b\le1$. For $\delta<0$ the tilted law is dominated by $E_\beta$, and the field $-b$ gives $n_\beta\ge\pi_\beta(\delta)/\delta\ge n_\beta-E_\beta^{0,b}[s]-|\delta|/b$. For $\beta=qT$ with integer $q$, association and translation invariance give $E_\beta[e^{\delta\int_0^Tn_\uparrow}]^q\le E_\beta[e^{\delta\int_0^\beta n_\uparrow}]$, so $E_\beta[e^{\delta\int_0^Tn_\uparrow}]\le e^{T\pi_\beta(\delta)}$. Let $q\to\infty$. (The left side is a convergent series of integrals of finite time correlations, so it converges to $E_D$.) With $b=|\delta|^{1/2}$ and $\lambda(\delta)=\hat m(|\delta|^{1/2})+|\delta|^{1/2}$ we get $E_D[e^{\delta\int_0^T(n_\uparrow-n_D)}]\le e^{T|\delta|\lambda(\delta)}$ for both signs. By Markov's inequality $\mathrm{Prob}_D(|\frac1T\int_0^Tn_\uparrow-n_D|\ge a)\le2e^{-T|\delta|(a-\lambda(\delta))}$. Given $a>0$ choose $\delta$ with $\lambda(\delta)<a/2$. ∎

## 8. The phase identity

For $R>0$ let $W_R(t)=\frac{2R}{t^2+R^2}$, with $\int W_R=2\pi$, and $S_D(\omega)=1-2i\Delta G_D(i\omega)$.

**Proposition 17.** For every $D>0$, $R>0$
$$\Big|E_D\big[e^{i\int n_\uparrow(t)W_R(t)dt}\big]-2R\int_0^\infty e^{-2R\omega}S_D(\omega)d\omega\Big|\le e^{4\Delta/D}-1.$$

*Proof.* Work first at finite $\beta$ with $W(t)=\sum_{j\in\mathbb Z}W_R(t+j\beta)$, $\int_0^\beta W=2\pi$, $\alpha'=W$. Set $c=\pi R/\beta$. Then $e^{i\alpha(t)}=-\sin(\frac{\pi t}\beta-ic)/\sin(\frac{\pi t}\beta+ic)$.

*Step 1.* In the expansion in $K$ the path $n_\uparrow$ is 1 from each $d_\uparrow^*(t)$ to the next $d_\uparrow(t')$. So $e^{i\int n_\uparrow W}=\prod e^{i\alpha(t')-i\alpha(t)}$ over the vertices (if there is no vertex, the factor is $1$ since $\int W=2\pi$). Hence $E_\beta[e^{i\int n_\uparrow W}]=Z[K^\alpha]/Z[K]$, where the kernel of the up spin is $K^\alpha(t,t')=K(t-t')e^{i\alpha(t')-i\alpha(t)}$ and the one of the down spin is unchanged.

*Step 2.* For $D=\infty$ the kernel would be $K_\infty(\tau)=\frac{\Delta}{\beta\sin(\pi\tau/\beta)}$. With $a=\pi t/\beta$, $a'=\pi t'/\beta$ the identity $\sin(a'-ic)\sin(a+ic)-\sin(a'+ic)\sin(a-ic)=-i\sinh(2c)\sin(a-a')$ gives
$$K_\infty(t-t')(e^{i\alpha(t')-i\alpha(t)}-1)=\varrho_1(t,t'):=-\frac{i\Delta\sinh2c}{\beta}\,\frac1{\sin(a-ic)}\,\frac1{\sin(a'+ic)},$$
a kernel of rank one. So $K^\alpha=K+\varrho_1+\varsigma$ with $\varsigma=(K-K_\infty)(e^{i\alpha(t')-i\alpha(t)}-1)$.

*Step 3.* $Z[K+\varrho_1]/Z[K]=\sum_m\frac1{m!}\int\prod_{i\le m}\varrho_1(t_i,t_i')\langle T\prod_id_\uparrow^*(t_i)d_\uparrow(t'_i)\rangle$. For $m\ge2$ the terms vanish, because $\prod\varrho_1$ is symmetric and the correlation is antisymmetric in the $t_i$. For $m=1$ use $\langle Td^*(t)d(t')\rangle=G_\beta(t'-t)$, $\frac1{\sin(a-ic)}=2i\sum_{n\ge0}e^{-i\omega_nt-\omega_nR}$ and its complex conjugate, and $\sum_{n\ge0}e^{-2\omega_nR}=1/(2\sinh2c)$. The result is
$$\frac{Z[K+\varrho_1]}{Z[K]}=1-4i\Delta\sinh(2c)\sum_{n\ge0}e^{-2\omega_nR}G_\beta(i\omega_n)=2\sinh(2c)\sum_{n\ge0}e^{-2\omega_nR}[1-2i\Delta G_\beta(i\omega_n)].$$

*Step 4.* $Z[K+\varrho_1]=Z[K^\alpha-\varsigma]$. Expand in $-\varsigma$ around $K^\alpha$. The correlations with kernel $K^\alpha$, divided by $Z[K]$, are thermal traces with kernel $K$ and the insertion of $T\exp(i\int Wn_\uparrow)$ and of operators $d,d^*$. The insertions have norm at most 1, so by Hölder's inequality these correlations are at most 1. Hence $|Z[K^\alpha-\varsigma]-Z[K^\alpha]|/Z[K]\le e^{\|\varsigma\|_1}-1$ with $\|\varsigma\|_1=\iint|\varsigma|$. For $0<\tau<\beta$, $0\le K_\infty(\tau)-K(\tau)=g^2\int_{|k|>D}\frac{e^{-k\tau}}{1+e^{-\beta k}}dk\le g^2\big[\frac{e^{-D\tau}}\tau+\frac{e^{-D(\beta-\tau)}}{\beta-\tau}\big]$. The phase factor minus 1 is at most the integral of $W$ over the arc from $t'$ to $t$ and also at most the integral over the complementary arc, since $\int W=2\pi$. The integral over $t'$ of the integral of $W$ over an arc of length $\tau$ is $2\pi\tau$. So $\|\varsigma\|_1\le g^2\cdot2\cdot2\pi\int_0^\infty e^{-D\tau}d\tau=4\Delta/D$.

*Step 5.* Let $\beta\to\infty$. Expanding the exponential, $E_\beta[e^{i\int n_\uparrow W}]$ is an absolutely convergent series of integrals of $E_\beta[\prod n_\uparrow(t_i)]$ against $\prod W(t_i)$, and $W\to W_R$ in $L^1$ (on $[-\beta/2,\beta/2]$). So it converges to $E_D[e^{i\int n_\uparrow W_R}]$ by Proposition 13. The sum in Step 3 is a Riemann sum with uniformly bounded terms (Lemma 14) and converges to $2R\int_0^\infty e^{-2R\omega}S_D(\omega)d\omega$. ∎

## 9. Proof of the Theorem

**(a)** The statements at finite $D$ are Lemma 1 and Proposition 13. By Proposition 16 and the expansion of the exponential, $E_D[e^{i\int n_\uparrow W_R}]$ converges as $D\to\infty$ for every $R>0$, and so does $\int_0^\infty e^{-2R\omega}S_D(\omega)d\omega$ by Proposition 17. By Lemma 14 the functions $z\mapsto G_D(z)$ are bounded by $1/\mathrm{Im}z$ on the upper half plane, and on $z=i\omega$ they are bounded by a constant uniformly in $D\ge D_0$, $\omega>0$. By Montel's theorem every sequence $D_j\to\infty$ has a subsequence along which $G_{D_j}(z)$ converges locally uniformly. The Laplace transforms of two such limits on the imaginary axis agree for all $R>0$, so the limits agree. Hence $G(z)=\lim_DG_D(z)$ exists for $\mathrm{Im}z>0$. By Lemma 14 and $\Lambda_D(z)\to-i\Delta$,
$$G(z)^{-1}=z-\varepsilon+i\Delta-\Sigma(z),\qquad\mathrm{Im}\,\Sigma(z)\le0,\qquad|\Sigma(z)|\le U+\frac{U^2}{4\mathrm{Im}z}.\tag{9.1}$$
(The $\Sigma_D(z)$ are locally bounded, so $G_D^{-1}$ is locally bounded and $G\ne0$.) At $z=i\omega$ this $\Sigma$ is the one of the Theorem.

**(b), (c), (d)** Let $\mathcal S(z)=1-2i\Delta G(z)$. With $G^{-1}=X+iY$, $Y\ge\Delta$ by (9.1), and $|\mathcal S|=\frac{|X+i(Y-2\Delta)|}{|X+iY|}\le1$. Let $D\to\infty$ in Proposition 17:
$$2R\int_0^\infty e^{-2R\omega}\mathcal S(i\omega)d\omega=\lim_{D\to\infty}E_D[e^{i\int n_\uparrow W_R}].\tag{9.2}$$
As $W_R$ is even and decreasing in $|t|$, $\int n_\uparrow W_R=\int_0^\infty(-W_R'(T))\int_{-T}^Tn_\uparrow(t)dt\,dT$, so by Proposition 16
$$E_D\Big|\int n_\uparrow W_R-2\pi n_D\Big|\le\int_0^\infty(-W'_R(T))\,2T\zeta(2T)\,dT=\int_0^\infty(-W_1'(q))\,2q\,\zeta(2qR)\,dq,$$
which tends to 0 as $R\to\infty$, uniformly in $D\ge D_0$ ($\zeta\le1$ and $\int_0^\infty(-W_1'(q))2q\,dq=2\pi$). So the right side of (9.2) tends to $e^{2\pi in}$ as $R\to\infty$.

Consider $\mathcal S_\lambda(z)=\mathcal S(\lambda z)$ for $\lambda\downarrow0$. These functions are analytic and bounded by 1 in $\mathrm{Im}z>0$. Let $\mathcal S_0$ be a locally uniform limit along a sequence $\lambda_j\to0$. By (9.2) with $R/\lambda_j$ in place of $R$, $2R\int_0^\infty e^{-2R\omega}\mathcal S_0(i\omega)d\omega=e^{2\pi in}$ for every $R>0$. So $\mathcal S_0\equiv e^{2\pi in}$. All limit points agree, and therefore
$$1-2i\Delta G(i\omega)\to e^{2\pi in}\qquad(\omega\downarrow0).\tag{9.3}$$
By Proposition 2(iii) $n_D$ lies between the free occupations with levels $\varepsilon+U$ and $\varepsilon$. For a free level $e$ the occupation is $\frac12+\frac1\pi\mathrm{Re}\int_0^\infty G_e(i\omega)d\omega\to N(e)$ as $D\to\infty$, by (3.1) and dominated convergence ($|\mathrm{Re}\,G_e|\le|e||G_e|^2$). So $0<N(\varepsilon+U)\le n\le N(\varepsilon)<1$ and $e^{2\pi in}\ne1$. By (9.3) $G(i0^+)=\frac{1-e^{2\pi in}}{2i\Delta}\ne0$. As $\frac1{1-e^{i\vartheta}}=\frac12+\frac i2\cot\frac\vartheta2$,
$$\frac1{G(i0^+)}=i\Delta-\Delta\cot(\pi n),\qquad\Sigma(i0^+)=-\varepsilon+i\Delta-\frac1{G(i0^+)}=-\varepsilon+\Delta\cot(\pi n)\in\mathbb R.$$
So the limit exists and $\mathrm{Im}\,\Sigma(i0^+)=0$. Finally $\cot(\pi n)=(\varepsilon+\mathrm{Re}\,\Sigma(i0^+))/\Delta$ and $0<n<1$ give $\pi n=\frac\pi2-\arctan\frac{\varepsilon+\mathrm{Re}\,\Sigma(i0^+)}\Delta$. ∎

*Check of the orientation.* For $U=0$, $1-2i\Delta G(i0^+)=(\varepsilon+i\Delta)/(\varepsilon-i\Delta)=e^{2i\arg(\varepsilon+i\Delta)}$ and $\arg(\varepsilon+i\Delta)=\pi N(\varepsilon)$, in agreement with (9.3).
E
grep -n ';' out/proof.md | head; date -u; wc -w out/proof.md
````

### TOOL RESULT  2026-12-24T00:09:20

````
Thu Dec 24 00:09:20 UTC 2026
5632 out/proof.md
````

## ASSISTANT  2026-12-24T00:10:00

Proof written, and my line-by-line attack found no gap, only a few places that need another sentence. Next: patch those, repeat the prior-work search and the issue check, and run the full checker.

### TOOL CALL Bash  2026-12-24T00:10:05

````
command:
cd /WORK/PC-9005747; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("$p_\\beta$ is convex. $E_\\beta^{\\delta,b}$ denotes the tilted law.","$p_\\beta$ is convex. $E_\\beta^{\\delta,b}$ denotes the tilted law. All these objects are limits $L\\to\\infty$ of the finite ones, and all bounds below are uniform in $L$.")
r("On vectors with at most $m$ quasi-particles $\\|A^*\\|,\\|A\\|\\le(m+1)\\sqrt V$ and $\\|B\\|\\le m$.","On vectors with at most $m$ quasi-particles $\\|A\\|\\le\\sqrt{Vm/2}$ (singular value decomposition of the kernel, and the number of pairs is at most $m/2$), so $\\|A^*\\|\\le\\sqrt{V(m+2)/2}$, and $\\|B\\|\\le m$.")
r("The number of terms is at most $(2\\cdot4^m)^k$ with coefficients at most $\\|F\\|^k$.","For fixed shifts the number of terms is at most $(2\\cdot4^m)^k$, with coefficients at most $\\|F\\|^k$ in absolute value.")
r("These are entire functions of the $\\tau_i$,","These are entire functions of the $\\tau_i$ (Section 1.1),")
open(p,'w').write(s)
E
( cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt ) &
python3 -I /TOOLS/list_issues.py PC-9005747 | tail -2 &
wait; date -u; sed -n '1,60p' out/sources.md | cut -c1-260
````

### TOOL CALL WebSearch  2026-12-24T00:10:06

````
query:
rigorous proof Friedel sum rule Anderson impurity model without Luttinger-Ward functional nonperturbative theorem flat band

mode:
extended
````

### TOOL CALL WebSearch  2026-12-24T00:10:06

````
query:
github.io OR zenodo proof Friedel sum rule single-impurity Anderson model "Friedel sum rule" rigorous Goldstone FKG imaginary-time paths

mode:
standard
````

### TOOL CALL WebSearch  2026-12-24T00:10:07

````
query:
mathematical physics theorem Anderson impurity or Kondo model ground state singlet absence of local moment rigorous proof infinite bath gapless spin-boson uniqueness Luttinger theorem nonperturbative Friedel phase shift

mode:
standard
````

### TOOL RESULT  2026-12-24T00:10:33

````
0 issue(s) name PC-9005747
exit 0
CLAIM 1: PASS  min covariance 2.7e-09, with spin flips 6.3e-10, min sandwich margin 3.7e-05; control U<0 violates the order in 20/20 cases
CLAIM 2: PASS  formula vs diagonalization 8.2e-05, limit error 4.0e-05, max|P_ij||i-j| 0.613, variance <= 0.057; control free spin gives 1.000000
CLAIM 3: PASS  |c(k)Om| k/g <= 0.670, |c(k')c(k)Om| kk'/g^2 <= 0.209, commutator formula error 3.8e-15, rho*double commutator <= 0.349
CLAIM 4: PASS  error/(e^(4 Delta/D)-1) <= 0.188 for finite D, error 3.9e-06 at D=inf; control (conjugate phase) misses by 0.37
CLAIM 5: PASS  tilted correlator/bound <= 0.531, |W(tau)-1|/bound <= 0.268, rate ratio <= 1.0000
CLAIM 6: PASS  U=0 error 2.1e-13; order U^2: relative error of the rule 3.7e-05, |Im Sigma_2(i0+)/Sigma_2(0)| 3.0e-06; control (sign of Re Sigma flipped) misses by 2.00
ALL CLAIMS PASS
[1]-  Done                    ( cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt )
[2]+  Done                    python3 -I /TOOLS/list_issues.py PC-9005747 | tail -2
Thu Dec 24 00:10:33 UTC 2026
# Sources opened
- https://arxiv.org/abs/1710.02948 (Oguri, Hewson). Read: model section up to the phase-shift equation. Took: Hamiltonian, wide-band condition, Green's function and phase-shift conventions, statement of the Friedel sum rule.
- https://arxiv.org/abs/1703.01807 (Curtin, Nishikawa, Hewson, Crow). Read: abstract and passages found by the word Friedel. Took: role of the Luttinger integral, a case where it is not zero.
- https://arxiv.org/abs/1111.5939 (Kohmoto, Koma, Nakamura). Read: abstract. Took: the one-body rule is proved for potential scattering.
- https://arxiv.org/abs/1003.1867 (Kopietz and others). Read: abstract. Took: scope of the Ward-identity derivation.
- https://comptes-rendus.academie-sciences.fr/physique/item/10.1016/j.crhy.2015.12.005.pdf (Georges 2016). Read: Appendix B. Took: the Langreth argument, its use of the Luttinger-Ward functional and the anomaly remark.
- https://www.math.ucla.edu/~lchayes/lchayes_website_folder/v_old_publications_folder/accn.pdf (Aizenman, Chayes, Chayes, Newman 1988). Read: abstract and pp. 6-7. Took: bound on the magnetization jump, limits of the energy-entropy argument.
- https://arxiv.org/abs/2011.04642 (Duminil-Copin, Garban, Tassion). Read: Section 1, Theorems 1 and 4, Corollary 5. Took: beta M^2 >= 1 when M > 0.
- https://arxiv.org/abs/2501.19362 (Betz, Hinrichs, Kraft, Polzer). Read: parts of the introduction and the end of Section 3. Took: summary of the 1989 results of Spohn, remark on boundary conditions.
- https://arxiv.org/abs/2611.07933 (Africani, Essl, Toschi, Fabrizio). Read: abstract and passages found by word search. Took: the Luttinger integral is a zero-frequency boundary term.
- https://arxiv.org/abs/1506.04381 (Benfatto, Gallavotti, Jauslin). Read: abstract. Took: Kondo effect proved in a hierarchical model.
- https://arxiv.org/abs/0807.0073. Read: Section II.2.1. Took: the Fermi-liquid ground state is an assumption there.
- https://arxiv.org/abs/cond-mat/0608473. Read: abstract and introduction. Took: a derived multiorbital form of the rule.
````

### TOOL RESULT  2026-12-24T00:10:39

````
Web search results for query: "github.io OR zenodo proof Friedel sum rule single-impurity Anderson model "Friedel sum rule" rigorous Goldstone FKG imaginary-time paths"

Links: [{"title":"arxiv.org","url":"https://br.arxiv.org/pdf/math-ph/0508030"},{"title":"Variational cluster approach to the single impurity Anderson model","url":"https://arxiv.org/pdf/1110.4533"},{"title":"Friedel Sum Rule for Anderson's Model of Localized Impurity States","url":"https://scilit.com/publications/bc0f27f4ecfa14f92f48cd1ecfc85fbd"},{"title":"Jacques Friedel and the physics of metals and alloys","url":"https://arxiv.org/pdf/1810.02736"},{"title":"Non-perturbative conserving approximations and Luttinger's sum rule","url":"https://arxiv.org/pdf/0704.0249"},{"title":"Non-interacting single-impurity Anderson model: solution without using the equation-of-motion method","url":"https://arxiv.org/pdf/1512.00173"},{"title":"Local quantum phase transition in the pseudogap Anderson model: scales, scaling and quantum critical dynamics","url":"https://arxiv.org/pdf/cond-mat/0311237"},{"title":"Numerical Renormalization Group Calculations for the Self-energy of the impurity Anderson model","url":"https://arxiv.org/pdf/cond-mat/9804224"},{"title":"A finite-frequency functional RG approach to the single impurity Anderson model","url":"https://arxiv.org/pdf/0806.0246"},{"title":"The asymmetric single-impurity Anderson model - the modified perturbation theory","url":"https://arxiv.org/pdf/cond-mat/9905089"}]

The search found no github.io or Zenodo pages, and nothing on Goldstone or FKG methods or imaginary-time path proofs. The results are mostly papers on the Friedel sum rule in general or in the Anderson model, not a rigorous single-impurity Anderson model proof via those methods.

- **Rigorous infinite-volume result (Koma, math-ph/0508030):** The paper treats a single electron in an impurity potential and defines "excess charge" directly in infinite volume. It proves the sum rule for that definition, which relates the excess charge to phase shifts. This is the closest match to "rigorous," but it covers a one-particle model, not the interacting Anderson model. We examine the Friedel sum rule which states that the "excess charge" due to a single impurity is tied to scattering phase shifts. Its method is a trace formula, not path integrals.
- **Interacting case (Langreth 1966, cited in a Friedel review):** The proof for the interacting Anderson model came from general Ward identities, not from path integrals. One review states that the proof was given by Langreth making use of general Ward identities. The original paper is Phys. Rev. 150, 516 (1966), and its abstract says the result is valid even when all many-body correlations are taken into account.
- **Caveats from numerical work:** Some papers note that approximate methods can violate the sum rule. One says the Friedel sum rule and hence Luttinger theorem is not satsified by approximate theories in general.

For the Goldstone/FKG/imaginary-time angle, the search would need to be rerun with terms like "Goldstone" or "FKG" plus "Anderson model" or "Friedel" and "arXiv," or the Zenodo and github.io sources would need to be checked directly.


````

### TOOL RESULT  2026-12-24T00:10:39

````
Web search results for query: "rigorous proof Friedel sum rule Anderson impurity model without Luttinger-Ward functional nonperturbative theorem flat band"

Links: [{"title":"The beauty of impurities: Two revivals of Friedel's virtual bound-state concept","url":"https://comptes-rendus.academie-sciences.fr/physique/item/10.1016/j.crhy.2015.12.005.pdf"},{"title":"· Progre.ss of Theoretical Physics, VoL 54, No. 4, October 1975","url":"https://academic.oup.com/ptp/article-pdf/54/4/967/5311944/54-4-967.pdf"},{"title":"Extremely Correlated Fermi Liquid study of the 𝑈=∞ Anderson Impurity Model","url":"https://arxiv.org/html/1307.3492"},{"title":"(PDF) The beauty of impurities: Two revivals of Friedel's virtual bound-state concept","url":"https://www.researchgate.net/publication/289991438_The_beauty_of_impurities_Two_revivals_of_Friedel's_virtual_bound-state_concept"},{"title":"Friedel Sum Rule for Anderson's Model of Localized Impurity States","url":"https://link.aps.org/doi/10.1103/PhysRev.150.516"},{"title":"Friedel Sum Rule for Anderson's Model of Localized Impurity States","url":"https://dx.doi.org/10.1103/PhysRev.150.516"},{"title":"The atomic approach of the Anderson model for the U finite case: application to a quantum dot","url":"https://arxiv.org/pdf/0911.4466"},{"title":"Jacques Friedel and the physics of metals and alloys","url":"https://arxiv.org/pdf/1810.02736"},{"title":"Extremely Correlated Fermi Liquid study of the U=infinity Anderson Impurity Model","url":"https://arxiv.org/pdf/1307.3492"}]

The search found the original Langreth proof, but nothing on a proof that avoids the Luttinger-Ward functional or on the flat-band case.

- **Langreth's proof is the standard reference.** Langreth's 1966 paper, derives the Friedel sum rule for Anderson's model of localized impurity states in metals, and the result is valid even when all many-body correlations are taken into account.
- **It relies on Luttinger-Ward machinery.** One review states that Langreth's proof is non-perturbative, applies at T=0, and uses the formalism of Luttinger and Ward. So the proof you asked about, one that avoids the Luttinger-Ward functional, is not what this source describes.
- **Other treatments follow the same logic.** A 1975 Progress of Theoretical Physics paper says it follows Langreth and proves the Friedel sum rule for the single-band Anderson model at zero temperature using the perturbation expansion. A separate source notes that the theorem is proven for the AIM at finite U by adapting the argument of Luttinger and Ward.
- **Validity at infinite U is assumed, not proven.** An extremely correlated Fermi liquid study says it assumes that the Friedel sum rule also holds in the extreme correlation limit U → ∞.
- **Gaps:** None of the results address flat bands, and I found no source claiming a rigorous proof that avoids the Luttinger-Ward functional. A follow-up search on "Friedel sum rule flat band" or "Friedel sum rule Luttinger-Ward alternative proof" might help, or you could check Langreth's 1966 paper directly.


````

### TOOL RESULT  2026-12-24T00:10:39

````
Web search results for query: "mathematical physics theorem Anderson impurity or Kondo model ground state singlet absence of local moment rigorous proof infinite bath gapless spin-boson uniqueness Luttinger theorem nonperturbative Friedel phase shift"

Links: [{"title":"doi.org","url":"https://doi.org/10.1103/physrevb.55.3042"},{"title":"The one dimensional Kondo lattice model at partial band filling","url":"https://arxiv.org/pdf/cond-mat/0502069"},{"title":"Spectroscopy of the Kondo Problem in a Box","url":"https://arxiv.org/pdf/cond-mat/0601274"},{"title":"Generalized Calogero-Sutherland models for Kondo physics in the Luttinger liquid","url":"https://arxiv.org/pdf/2204.04669"},{"title":"collections.lib.utah.edu","url":"https://collections.lib.utah.edu/dl_files/c8/63/c863080187468d576b7fad58edb0c4db1e3bef26.pdf"},{"title":"The ground state of the Kondo model with large spin","url":"https://ar5iv.labs.arxiv.org/html/cond-mat/9703145"},{"title":"## **Spectroscopy of the Kondo Problem in a Box**","url":"https://publikationen.bibliothek.kit.edu/1000006849/913661"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/9703145"},{"title":"Solution of one-dimensional Kondo lattice model, ground state calculation","url":"https://arxiv.org/pdf/2309.08525"},{"title":"The ground state of the Kondo model with large spin","url":"https://arxiv.org/pdf/cond-mat/9703145"}]

The single search didn't turn up a rigorous proof that matches your full query. It found finite-size and lattice results that use positivity arguments, but nothing on the infinite-bath, gapless case.

- **Finite Kondo-type systems:** A Kaul, Zaránd, Chandrasekharan, Ullmo, and Baranger paper proves an exact theorem on the ground-state spin of a small dot coupled to a reservoir, for arbitrary coupling. The argument is a Marshall-sign-style positivity argument, and it shows the ground state is a singlet for odd electron number. The expansion of the ground state in the basis has strictly positive coefficients, so the ground state is always a spin singlet for N odd. The same paper notes that the Anderson-model extension is straightforward. (Source: arxiv cond-mat/0601274, a "Spectroscopy of the Kondo Problem in a Box" preprint.)
- **Kondo lattice:** Work in Phys. Rev. B 55, 3042 (1997) proves the half-filled Kondo lattice ground state is unique and a spin singlet, using reflection positivity on bipartite lattices. It is proved that the ground state of the half-filled Kondo lattice is unique and spin singlet.
- **Large-spin Kondo:** Shen (cond-mat/9703145) proves a nondegenerate ground state apart from SU(2) degeneracy at half filling, using similar methods. The paper notes that rigorous results are hard to get when the impurity spin is large.
- **Older point-impurity result:** A 1967 Phys. Rev. Lett. paper (Utah collection) argues by positivity and orthogonality of ground states that a nondegenerate ground state must be a singlet for point impurities. This is the classical Marshall-type route, not a treatment of the infinite-bath limit.

What I did not find: a nonperturbative proof of the Kondo singlet in the thermodynamic limit, the Friedel sum rule or Luttinger-theorem connection, or a uniqueness result for the gapless spin-boson model. Those would likely need targeted searches on the mathematical-physics literature (for example, Bethe-ansatz rigor, Fermi-liquid theory, or spin-boson ground-state results).


````

### TOOL CALL Bash  2026-12-24T00:11:08

````
command:
cd /WORK/PC-9005747; cat > out/src/hirsch_fye.py <<'E'
# Independent nonperturbative test of the final rule at D=infinity: Hirsch-Fye quantum Monte Carlo (numpy only).
# usage: python3 -I hirsch_fye.py eps U Delta beta slices sweeps seed   -> prints one line of raw estimates
import sys, numpy as np
eps,U,Del,beta=map(float,sys.argv[1:5]); L,sweeps,seed=map(int,sys.argv[5:8]); rng=np.random.default_rng(seed)
x,w=np.polynomial.legendre.leggauss(1500); th=x*np.pi/2; E0=np.tan(th)          # energies, measure rho dE
def g0(e,tau):      # <d(tau) d^*> of the free level, 0<=tau<=beta
    E=e+Del*np.tan(th)
    a=np.where(E>0,np.exp(-np.outer(tau,np.maximum(E,0)))/(1+np.exp(-beta*np.abs(E))),np.exp(np.outer(beta-tau,np.minimum(E,0)))/(1+np.exp(-beta*np.abs(E))))
    return a@(w/2)
dt=beta/L; tau=np.arange(L+1)*dt; g=g0(eps+U/2,tau)
idx=np.arange(L)[:,None]-np.arange(L)[None,:]; G0=np.where(idx>=0,g[np.abs(idx)],-g[L-np.abs(idx)])
lam=np.arccosh(np.exp(dt*U/2)); s=rng.choice([-1,1],L)
def full(sig):
    return np.linalg.solve(np.eye(L)-(G0-np.eye(L))*(np.exp(lam*sig*s)-1)[None,:],G0)
G=[full(1),full(-1)]; acc=np.zeros(L); cnt=0; bins=[]
for sw in range(sweeps):
    for i in range(L):
        v=[np.exp(-2*lam*sg*s[i])-1 for sg in (1,-1)]; r=[1+(1-G[a][i,i])*v[a] for a in (0,1)]; R=r[0]*r[1]
        if rng.random()<R/(1+R):
            for a in (0,1):
                c=G[a][:,i].copy(); c[i]-=1; G[a]+=np.outer(c*(v[a]/r[a]),G[a][i])
            s[i]=-s[i]
    if sw%50==49: G=[full(1),full(-1)]
    if sw>=sweeps//10:
        M=(G[0]+G[1])/2
        for k in range(L): acc[k]+=(np.trace(M,-k)-(np.trace(M,L-k) if k else 0))/L
        cnt+=1
gt=np.append(acc/cnt,0); gt[L]=1-gt[0]; n=gt[L]
e1=eps+U*n; ref=g0(e1,tau); d=gt-ref; wt=np.full(L+1,dt); wt[0]=wt[-1]=dt/2; S=[]
for m in range(3):
    om=(2*m+1)*np.pi/beta; Gi=1/(1j*om-e1+1j*Del)-np.sum(wt*np.exp(1j*om*tau)*d); S.append(1-2j*Del*Gi)
print(eps,U,Del,beta,L,seed,"n %.5f"%n,"S0 %.5f %.5f S1 %.5f %.5f"%(S[0].real,S[0].imag,S[1].real,S[1].imag),flush=True)
E
export OMP_NUM_THREADS=1
( timeout 20 python3 -I out/src/hirsch_fye.py -1 0 1 16 64 20 1; timeout 60 python3 -I out/src/hirsch_fye.py -1.5 3 1 16 64 300 1 ) &
python3 -I /TOOLS/read_paper.py math-ph/0508030 | head -20 | cut -c1-900 &
python3 -I /TOOLS/read_paper.py cond-mat/0601274 | head -14 | cut -c1-900 &
wait; date -u
````

### TOOL RESULT  2026-12-24T00:11:09

````
-1.0 0.0 1.0 16.0 64 1 n 0.74898 S0 0.01586 -0.82262 S1 0.09843 -0.56736
cache file: /PAPERS/cond_mat_0601274.txt (186 lines)
# Spectroscopy of the Kondo Problem in a Box

arXiv:cond-mat/0601274 (fetched 2026-12-24)

## Abstract

Motivated by experiments on double quantum dots, we study the problem of a single magnetic impurity confined in a finite metallic host. We prove an exact theorem for the ground state spin, and use analytic and numerical arguments to map out the spin structure of the excitation spectrum of the many-body Kondo-correlated state, throughout the weak to strong coupling crossover. These excitations can be probed in a simple tunneling-spectroscopy transport experiment; for that situation we solve rate equations for the conductance.

Full text source: arxiv html

section headings:
   11: # Spectroscopy of the Kondo Problem in a Box
   23: ###### Abstract
-1.5 3.0 1.0 16.0 64 1 n 0.50000 S0 -0.52502 -0.00000 S1 -0.10162 -0.00000
[1]   Done                    ( timeout 20 python3 -I out/src/hirsch_fye.py -1 0 1 16 64 20 1; timeout 60 python3 -I out/src/hirsch_fye.py -1.5 3 1 16 64 300 1 )
[3]+  Done                    python3 -I /TOOLS/read_paper.py cond-mat/0601274 | head -14 | cut -c1-900
cache file: /PAPERS/math_ph_0508030.txt (782 lines)
# Friedel Sum Rule as a Trace Formula

arXiv:math-ph/0508030 (fetched 2026-12-24)

## Abstract

We examine the Friedel sum rule which states that the "excess charge" due to a single impurity potential in a metal is equal to a sum of phase shifts for scatterings of electrons by the impurity. For finite volume, the ``excess charge" is given by the difference between total numbers of levels in the Fermi sea with and without the impurity potential. However, a sequence of the "excess charge" for finite volume is not necessarily bounded in the infinite volume limit, as was pointed out by Kirsch. In order to circumvent this difficulty, we define "excess charge" directly for the infinite volume. The Friedel sum rule is proven to hold for the "excess charge" thus defined.

Full text source: arxiv html

section headings:
   38: ## 1 Introduction
   67: ## 2 Model and the results
   90: ###### Theorem 2.1
  102: ###### Theorem 2.2
  165: ## 3 Proof of Theorem 2.1
  493: ## 4 Proof of Theorem 2.2
  729: ## References
[2]+  Done                    python3 -I /TOOLS/read_paper.py math-ph/0508030 | head -20 | cut -c1-900
Thu Dec 24 00:11:09 UTC 2026
````

## ASSISTANT  2026-12-24T00:11:13

Both U=0 and the particle-hole symmetric point come out right. Next, asymmetric interacting points, five in parallel.

### TOOL CALL Bash  2026-12-24T00:11:19

````
command:
cd /WORK/PC-9005747; export OMP_NUM_THREADS=1; P="python3 -I out/src/hirsch_fye.py"
( time ( $P 0 3 1 40 100 2500 1 > out/runs/hf1.txt & $P 0 3 1 40 160 1500 2 > out/runs/hf2.txt & $P -0.6 2.5 0.8 40 100 2500 3 > out/runs/hf3.txt & $P -0.6 2.5 0.8 40 160 1500 4 > out/runs/hf4.txt & $P -3.2 4 1 40 160 1500 5 > out/runs/hf5.txt & wait ) ) 2>&1 | grep real
cat > out/src/hf_eval.py <<'E'
# extrapolates S(i omega) = 1 - 2 i Delta G(i omega) linearly in omega to 0 and compares with exp(2 pi i n)
import sys, numpy as np
for f in sys.argv[1:]:
    t=open(f).read().split(); e,U,D,b=map(float,t[:4]); L=int(t[4]); n=float(t[7]); S0=complex(float(t[9]),float(t[10])); S1=complex(float(t[12]),float(t[13]))
    l0,l1=np.log(S0),np.log(S1); l=(3*l0-l1)/2; ph=(l.imag/(2*np.pi))%1; N=lambda x:.5-np.arctan(x/D)/np.pi
    print(f"eps={e} U={U} Delta={D} beta={b} slices={L}: n={n:.4f}  phase/2pi={ph:.4f}  |S(0)|={np.exp(l.real):.4f}  |S(w0)|={abs(S0):.4f}  free range [{N(e+U):.4f},{N(e):.4f}]  Hartree {[0]and round(float(__import__('functools').reduce(lambda x,_:.5*x+.5*N(e+U*x),range(200),.5)),4)}")
E
python3 -I out/src/hf_eval.py out/runs/hf*.txt | tee out/runs/hf_summary.txt; date -u
````

### TOOL RESULT  2026-12-24T00:11:28

````
real	0m8.826s
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=100: n=0.3200  phase/2pi=0.3071  |S(0)|=0.9550  |S(w0)|=0.8490  free range [0.1024,0.5000]  Hartree 0.2785
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=160: n=0.3094  phase/2pi=0.3047  |S(0)|=0.9778  |S(w0)|=0.8703  free range [0.1024,0.5000]  Hartree 0.2785
eps=-0.6 U=2.5 Delta=0.8 beta=40.0 slices=100: n=0.4054  phase/2pi=0.4050  |S(0)|=0.9836  |S(w0)|=0.7782  free range [0.1269,0.7048]  Hartree 0.3739
eps=-0.6 U=2.5 Delta=0.8 beta=40.0 slices=160: n=0.4014  phase/2pi=0.4034  |S(0)|=0.9767  |S(w0)|=0.7742  free range [0.1269,0.7048]  Hartree 0.3739
eps=-3.2 U=4.0 Delta=1.0 beta=40.0 slices=160: n=0.6160  phase/2pi=0.6179  |S(0)|=0.9736  |S(w0)|=0.8007  free range [0.2852,0.9036]  Hartree 0.6613
Thu Dec 24 00:11:28 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:11:39

````
command:
cd /WORK/PC-9005747; export OMP_NUM_THREADS=1; P="python3 -I out/src/hirsch_fye.py"
sed -i 's/"S0 %.5f %.5f S1 %.5f %.5f"%(S\[0\].real,S\[0\].imag,S\[1\].real,S\[1\].imag)/"S0 %.5f %.5f S1 %.5f %.5f S2 %.5f %.5f"%tuple(y for z in S for y in (z.real,z.imag))/' out/src/hirsch_fye.py
rm out/runs/hf1.txt out/runs/hf2.txt out/runs/hf3.txt out/runs/hf4.txt out/runs/hf5.txt
time ( $P 0 3 1 40 100 14000 1 > out/runs/hf_a100.txt & $P 0 3 1 40 160 7000 2 > out/runs/hf_a160.txt & $P 0 3 1 40 240 3500 3 > out/runs/hf_a240.txt & $P -0.6 2.5 0.8 40 100 14000 4 > out/runs/hf_b100.txt & $P -0.6 2.5 0.8 40 160 7000 5 > out/runs/hf_b160.txt & wait )
cat > out/src/hf_eval.py <<'E'
# usage: python3 -I hf_eval.py files. Quadratic extrapolation of log S(i omega), S = 1 - 2 i Delta G(i omega), to omega = 0.
# The rule predicts |S(0)| = 1 and phase/2pi = n. The last lines extrapolate linearly in dt^2 per parameter set.
import sys, numpy as np
rows={}
for f in sys.argv[1:]:
    t=open(f).read().split(); e,U,D,b=map(float,t[:4]); L=int(t[4]); n=float(t[7])
    S=[complex(float(t[i]),float(t[i+1])) for i in (9,12,15)]; l=np.log(S); x=(15*l[0]-10*l[1]+3*l[2])/8
    y=.5
    for _ in range(300): y=.5*y+.5*(.5-np.arctan((e+U*y)/D)/np.pi)
    r=(n,(x.imag/(2*np.pi))%1,np.exp(x.real)); rows.setdefault((e,U,D,b,round(y,4)),[]).append(((b/L)**2,)+r)
    print(f"eps={e} U={U} Delta={D} beta={b} slices={L}: n={r[0]:.4f} phase/2pi={r[1]:.4f} |S(0)|={r[2]:.4f}")
for k,v in rows.items():
    a=np.array(sorted(v)); c=[np.polyfit(a[:,0],a[:,i],1)[1] for i in (1,2,3)]
    print(f"dt->0 at eps={k[0]} U={k[1]} Delta={k[2]}: n={c[0]:.4f} phase/2pi={c[1]:.4f} |S(0)|={c[2]:.4f} (Hartree value of n: {k[4]})")
E
python3 -I out/src/hf_eval.py out/runs/hf_*.txt > /tmp/s$$ ; ls out/runs; cat /tmp/s$$; cp /tmp/s$$ out/runs/hf_summary.txt; rm /tmp/s$$
````

### TOOL RESULT  2026-12-24T00:12:34

````
real	0m55.058s
user	3m8.898s
sys	0m0.360s
Traceback (most recent call last):
  File "/WORK/PC-9005747/out/src/hf_eval.py", line 6, in <module>
    t=open(f).read().split(); e,U,D,b=map(float,t[:4]); L=int(t[4]); n=float(t[7])
                              ^^^^^^^
ValueError: could not convert string to float: 'eps=0.0'
hf_a100.txt
hf_a160.txt
hf_a240.txt
hf_b100.txt
hf_b160.txt
hf_summary.txt
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=100: n=0.3198 phase/2pi=0.3043 |S(0)|=0.9595
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=160: n=0.3099 phase/2pi=0.3028 |S(0)|=0.9884
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=240: n=0.3051 phase/2pi=0.3014 |S(0)|=0.9898
eps=-0.6 U=2.5 Delta=0.8 beta=40.0 slices=100: n=0.4054 phase/2pi=0.3982 |S(0)|=0.9789
eps=-0.6 U=2.5 Delta=0.8 beta=40.0 slices=160: n=0.4013 phase/2pi=0.3968 |S(0)|=0.9795
````

## ASSISTANT  2026-12-24T00:12:36

The crash was only my glob picking up the old summary file. Re-running the evaluation on the raw files:

### TOOL CALL Bash  2026-12-24T00:12:38

````
command:
cd /WORK/PC-9005747; python3 -I out/src/hf_eval.py out/runs/hf_a*.txt out/runs/hf_b*.txt | tee out/runs/hf_summary.txt; P=/TOOLS/read_paper.py
sed -n '70,125p' /PAPERS/math_ph_0508030.txt | cut -c1-500; python3 -I $P cond-mat/0601274 --grep theorem | cut -c1-500 | head -12
````

### TOOL RESULT  2026-12-24T00:12:38

````
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=100: n=0.3198 phase/2pi=0.3043 |S(0)|=0.9595
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=160: n=0.3099 phase/2pi=0.3028 |S(0)|=0.9884
eps=0.0 U=3.0 Delta=1.0 beta=40.0 slices=240: n=0.3051 phase/2pi=0.3014 |S(0)|=0.9898
eps=-0.6 U=2.5 Delta=0.8 beta=40.0 slices=100: n=0.4054 phase/2pi=0.3982 |S(0)|=0.9789
eps=-0.6 U=2.5 Delta=0.8 beta=40.0 slices=160: n=0.4013 phase/2pi=0.3968 |S(0)|=0.9795
dt->0 at eps=0.0 U=3.0 Delta=1.0: n=0.3025 phase/2pi=0.3011 |S(0)|=0.9996 (Hartree value of n: 0.2785)
dt->0 at eps=-0.6 U=2.5 Delta=0.8: n=0.3986 phase/2pi=0.3958 |S(0)|=0.9799 (Hartree value of n: 0.3739)
on ${\bf R}^{3}$. The Hamiltonian $H$ is

$H=-\Delta+V.$

(2.1)

We assume that $V$ is bounded and of compact support.
Let $P$ be the projection on energies smaller than the Fermi energy $E_{\rm F}$.
We denote by $H_{0}=-\Delta$ the Hamiltonian without the impurity potential,
and denote by $Q$ the corresponding projection on energies smaller than
the same Fermi energy $E_{\rm F}$. We also denote by $x=(x_{1},x_{2},x_{3})\in{\bf R}^{3}$
the coordinate of the electron.
Let $\chi_{R}$ be the characteristic function of the ball defined by
$B_{R}=\{x\in{\bf R}^{3}|\>|x|\leq R\}$ centered at $x=0$ with the radius $R>0$,
where $|x|:=\sqrt{x_{1}^{2}+x_{2}^{2}+x_{3}^{2}}$. We define the excess charge by

$Z:=\lim_{R\uparrow\infty}{\rm Tr}\>\chi_{R}(P-Q)\chi_{R}.$

(2.2)

###### Theorem 2.1

The limit, $\lim_{R\uparrow\infty}{\rm Tr}\>\chi_{R}(P-Q)\chi_{R}$, exists
for all the Fermi energy $E_{\rm F}>0$.

The proof will be given in Section 3 .

The Friedel sum rule [ 4 , 7 ] gives a relation between
excess charge $Z$ and the number of bound states and
phase shifts for a spherical potential $V$.
The precise statement is as follows:

###### Theorem 2.2

Assume that the impurity potential $V$ is spherical, i.e.,
$V$ is a function of the single variable $|x|$.
Let $N_{b}(E_{\rm F})$ be the number of the bound states of the Hamiltonian $H$ with
the energy smaller than the Fermi energy $E_{\rm F}>0$,
and let $\eta_{\ell}(k)$ be the phase shifts of the scattering states
with angular momentum $\ell$ and with wavenumber $k$.
We choose the phase shift $\eta_{\ell}(k)$ to be continuous in all $k$
with $\lim_{k\rightarrow\infty}\eta_{\ell}(k)=0$ for all $\ell$.
Then

$\lim_{R\uparrow\infty}{\rm Tr}\>\chi_{R}(P-Q)\chi_{R}=N_{b}(E_{\rm F})+\frac{1}{\pi}\sum_{\ell=0}^{\infty}(2\ell+1)\left[\eta_{\ell}(k_{\rm F})-\eta_{\ell}(0)\right],$

(2.3)

where $k_{F}$ is the Fermi wavenumber, i.e., $k_{\rm F}=\sqrt{E_{\rm F}}$.

The proof will be given in Section 4 .

Remark: 1. Since the Friedel formula ( 2.3 ) states that
the difference between the two bulk quantities is related to
the boundary quantities, the formula can be geometrically interpreted
as an analogue of the Gauss or Stokes theorem .
    7: Motivated by experiments on double quantum dots, we study the problem of a single magnetic impurity confined in a finite metallic host. We prove an exact theorem for the ground state spin, and use analytic and numerical arguments to map out the spin structure of the excitation spectrum of the many-b
   25: Motivated by experiments on double quantum dots, we study the problem of a single magnetic impurity confined in a finite metallic host. We prove an exact theorem for the ground state spin, and use analytic and numerical arguments to map out the spin structure of the excitation spectrum of the many-b
   34: In this paper we elucidate the manifestations of the strongly correlated Kondo state in the excitation spectrum of these finite size systems. The excitations can easily be obtained through measurements of the tunneling spectrum in both semiconductor systems [ 5 ] and metallic nano-particles [ 2 ] . 
   49: Ground state spin of $H_{\text{R-S}}$— We now prove an exact theorem for the ground state spin of the system described by Eq. ( 1 ). To simplify the ensuing discussion, we divide $H_{\rm R-S}$ into diagonal and off-diagonal par
[... 2157 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T00:13:01

````
command:
cd /WORK/PC-9005747; grep -n -i "langreth\|anomal" notes_statement.md notes_literature.md | cut -c1-420 | head -14; sed -n 1,37p /PAPERS/math_ph_0508030.txt | grep -i -n "koma\|author\|kohmoto" | head; tail -5 out/log.md | cut -c1-300; cat > /tmp/pc_tail.md <<'E'

## 10. Relation to earlier results, and scope

*Langreth 1966.* The rule for the Anderson model goes back to D. C. Langreth, Phys. Rev. 150, 516. The argument as presented by A. Georges (C. R. Physique 17, 430 (2016), Appendix B) writes the density as $\frac1{2\pi}\int d\omega\,G(1-\partial\Sigma)$ plus $\frac1{2\pi}\int d\omega\,G\,\partial\Sigma$. The second integral vanishes if a Luttinger-Ward functional $\Phi$ with $\Sigma=\delta\Phi/\delta G$ exists and is regular, and if $\mathrm{Im}\,\Sigma(i0^+)=0$. These are the points that are not proved there. The proof above uses neither. It replaces the functional by an exact identity between $G$ and the full counting statistics of the occupation path (Proposition 17), and it derives $\mathrm{Im}\,\Sigma(i0^+)=0$ from the law of large numbers. With the Theorem at hand, the vanishing of the Luttinger integral in this model is a consequence.

*One-body results.* For potential scattering of one electron the sum rule is a theorem (math-ph/0508030, arXiv:1111.5939). Here this is only the case $U=0$.

*Finite systems.* Positivity arguments for the ground state spin of an impurity coupled to a finite reservoir are known (cond-mat/0601274 for the Kondo model). They do not control the infinite bath, where a moment could reappear. Theorem 7 excludes this. For $\Delta=0$ it is false.

*Hypotheses.* The proof uses $U\ge0$ (order), $\Delta>0$ (Lemma 3, $2\theta<1$), spin symmetry at zero field, and the flat symmetric band with chemical potential 0. Nothing is claimed for $U<0$, a magnetic field, other band shapes, more orbitals, or about rates: the proof gives no rate for $\omega\to0$ and no Fermi liquid expansion of $\Sigma$.

*Standard facts used without proof:* the FKG theorem on finite distributive lattices, the existence of monotone couplings (Strassen), Hölder's inequality for traces, Wick's theorem, the convergence theorem for resolvents and unitary groups (Trotter and Kato), the theorems of Helly, Montel, Riesz and Lévy, Laplace's integrals for $P_j,Q_j$ and Bernstein's inequality for $P_j$.
E
cat /tmp/pc_tail.md >> out/proof.md; rm /tmp/pc_tail.md; grep -n ';' out/proof.md | head -3
````

### TOOL RESULT  2026-12-24T00:13:02

````
notes_literature.md:2:CLOSEST: Langreth 1966 (Phys. Rev. 150, 516) as reproduced in A. Georges, C. R. Physique 17 (2016) 430, Appendix B, eqs. (47)-(53): same rule at all U, but it uses the Luttinger-Ward functional and sets a possible anomaly aside, which the problem statement excludes as a proof
notes_literature.md:13:- Langreth 1966, original not opened. A search result shows its abstract, which claims validity with all many-body
notes_literature.md:16:  "leaving aside the (exotic but documented in other systems [65]) possibility of an anomaly". Existence of the
notes_literature.md:17:  limits is not treated. A reviewer may still say "Langreth proved this", so the write-up must answer this first.
notes_literature.md:99:- Physics: Friedel sum rule with rigorous proof, all U, Langreth, Ward identity, Luttinger integral, 2026.
notes_literature.md:111:- Not done: citing papers of Langreth 1966, individual home pages of people in the field, the original texts of
notes_literature.md:112:  Langreth 1966 and Spohn 1989.
13:Mahito Kohmoto
18:Tohru Koma
23:e-mail: [email redacted]
- 2026-12-23 22:44 UTC: prior-work search done. Web searches, arXiv papers, Zenodo, GitHub and the public issue search show no proof for U > 0. Closest is the Langreth argument, which uses the Luttinger-Ward functional.
- 2026-12-23 22:44 UTC: found a problem in the sketched no-local-moment argument. As written it would also apply to a free spin (Delta = 0), where the moment stays. The argument needs Delta > 0 in another place. Not resolved.
- 2026-12-23 22:44 UTC: found that the 1988 paper on the 1/r^2 Ising chain calls the energy-entropy mechanism insufficient. The fallback route needs a check.
- 2026-12-23 23:34 UTC: complete proof plan found. New route for the absence of a moment: SU(2) charges on slowly growing regions, zero-energy vectors, and an occupation sandwich. The earlier logarithmic Mermin-Wagner sketch was dropped because it would also apply to a free spin.
- 2026-12-24 00:03 UTC: public issue search repeated, no issue on this problem. Proof structure revised: the forced boundary construction was dropped because of a gap in a ground state energy comparison, and replaced by convergent tilted pressures. Checker written. First version of claim 2 failed (1
````

### TOOL CALL Bash  2026-12-24T00:13:31

````
command:
cd /WORK/PC-9005747; sed -n 5,18p notes_literature.md | cut -c1-500; python3 -I - <<'E'
import json
p='out/proof.md'; s=open(p).read()
a="These are the points that are not proved there. The proof above uses neither."
assert a in s
s=s.replace(a,"The text sets the possibility of an anomaly aside and does not treat the existence of the limits. (The original 1966 paper was not opened here, it is cited after Georges.) The proof above does not use a functional.")
open(p,'w').write(s)
open('out/sources.md','a').write("""- https://arxiv.org/abs/math-ph/0508030 (Kohmoto, Koma, Friedel Sum Rule as a Trace Formula). Read: abstract, Section 2 with Theorems 2.1 and 2.2. Took: the one-electron rule is proved, scope only potential scattering.
- https://arxiv.org/abs/cond-mat/0601274 (Kaul and others, Spectroscopy of the Kondo Problem in a Box). Read: abstract and the passages with the word theorem. Took: a positivity theorem for the ground state spin of a finite system.
- Not opened, cited after Georges 2016: D. C. Langreth, Phys. Rev. 150, 516 (1966).
- Searches repeated on 2026-12-24: one web search on the exact claim, one for personal pages and Zenodo records, one for the general theorem behind it (no local moment, singlet ground state with an infinite bath), and the public issue search. No proof for U > 0 was found.
""")
open('out/README.md','w').write(r"""# Friedel sum rule for the flat-band single-impurity Anderson model

**Result.** For all $U\ge0$, all real $\varepsilon_d$ and all $\Delta>0$ the limits $L\to\infty$, then $\beta\to\infty$ (every sequence, all Matsubara sequences), then $D\to\infty$ exist, $G(i\omega)\ne0$, $\Sigma(i0^+)$ exists, $\mathrm{Im}\,\Sigma(i0^+)=0$, and
$$n=\frac12-\frac1\pi\arctan\frac{\varepsilon_d+\mathrm{Re}\,\Sigma(i0^+)}{\Delta}.$$
The full proof is in `proof.md`. It is a proof on paper. It has not been formally verified or refereed.

**What is new.** The known argument for this rule is Langreth 1966 (reproduced in Georges, C. R. Physique 17, 430 (2016), Appendix B). It uses a Luttinger-Ward functional, sets a possible anomaly aside, and does not treat the existence of the limits. The proof here uses no functional, no Luttinger integral, no expansion in $U$ and no assumption on $\Sigma$ at low frequency. It has three new parts: absence of a local moment in the infinite bath, uniformly in the band cutoff, a proof that all limits exist, and an exact phase identity.

## Claims

1. **Order.** The paths of $(n_\uparrow,-n_\downarrow)$ and all heights of the bath chain are associated, also with spin flips inserted. Given one spin, the other lies between free laws with levels $\varepsilon_d$ and $\varepsilon_d+U$ (Proposition 2).
2. **Displaced charge.** The charge difference between these free laws tends to $N(\varepsilon_d)-N(\varepsilon_d+U)<1$, uniformly in $D$, with $N(e)=\frac12-\frac1\pi\arctan(e/\Delta)$ (Lemmas 3 to 6).
3. **No local moment.** The impurity moment of ground states in a field $b$ tends to 0 as $b\to0^+$, uniformly in $D\ge D_0$ (Theorem 7, by a Goldstone argument).
4. **Phase identity.** For every $D,R>0$, $E_D[\exp(i\int n_\uparrow W_R)]=2R\int_0^\infty e^{-2R\omega}(1-2i\Delta G_D(i\omega))d\omega$ up to an error of at most $e^{4\Delta/D}-1$, where $W_R(t)=2R/(t^2+R^2)$ (Proposition 17).
5. **Limits.** The limits $\beta\to\infty$ and $D\to\infty$ of all occupation correlations and of $G$ exist and do not depend on the sequence (Propositions 13 and 16).
6. **Friedel rule.** $1-2i\Delta G(i0^+)=e^{2\pi in}$ with $0<n<1$. This gives the result above (Section 9).

All six are proved in `proof.md`.

## Checks

`python3 -I verify.py` (numpy, one core, under one minute) prints one line per claim. It is floating point evidence for the lemmas, not a part of the proof:

- claim 1 by exact diagonalization, with the control $U<0$, which violates the order,
- claim 2 by diagonalizing chains, with the free spin as control, where the charge difference reaches 1,
- claim 3 only through the operator estimates used in its proof, not through the moment itself,
- claim 4 for random paths of the other spin, with the conjugate phase as control,
- claim 5 only through the trace bounds used in its proof,
- claim 6 at $U=0$ and to second order in $U$, with a flipped sign as control.

`src/hirsch_fye.py` is a separate Monte Carlo test at infinite bandwidth without any expansion in $U$ (`src/hf_eval.py` evaluates it, results in `runs/hf_summary.txt`). At $\beta=40$, extrapolated in the time step, it gives

| $\varepsilon_d,U,\Delta$ | $n$ | phase$/2\pi$ | $|S(0)|$ | Hartree $n$ |
|---|---|---|---|---|
| 0, 3, 1 | 0.3025 | 0.3011 | 0.9996 | 0.2785 |
| -0.6, 2.5, 0.8 | 0.3986 | 0.3958 | 0.9799 | 0.3739 |

The rule predicts equal second and third columns and $|S(0)|=1$. No error bars were computed. The remaining differences are of the size expected from finite temperature, the two extrapolations and statistics, but this was not analysed further.

## What stays open

Nothing in the stated question. Not covered: $U<0$, a magnetic field, other band shapes or fillings, several orbitals, rates of convergence, and the Fermi liquid expansion of $\Sigma$ beyond its value at $i0^+$.
""")
json.dump({
[setup field],"claim":"full solution",
"title":"The Friedel sum rule holds for the flat-band Anderson impurity at all U >= 0, with all limits proved",
"open_part":"The whole question: existence of all limits in the stated order, Im Sigma(i0+) = 0 and the Friedel rule, for all U >= 0, real eps_d and Delta > 0.",
"builds_on":"None",
"result":"For every $U\\ge0$, real $\\varepsilon_d$ and $\\Delta>0$ the limits $L\\to\\infty$, then $\\beta\\to\\infty$ along every sequence, then $D\\to\\infty$ exist, $G(i\\omega)\\ne0$, and $\\Sigma(i0^+)$ exists with $\\mathrm{Im}\\,\\Sigma(i0^+)=0$ and $n=1/2-(1/\\pi)\\arctan((\\varepsilon_d+\\mathrm{Re}\\,\\Sigma(i0^+))/\\Delta)$. The proof uses no Luttinger-Ward functional, no Luttinger integral, no series in $U$ and no regularity of $\\Sigma$. First, the occupation paths of the impurity form an associated (FKG) measure, and each spin lies between free laws with levels $\\varepsilon_d$ and $\\varepsilon_d+U$. Second, a Goldstone argument with this order shows that ground states have no local moment, uniformly in the cutoff $D$. It needs $\\Delta>0$ because the displaced charge between the two free laws is below 1. Third, order without a moment gives unique limits and a law of large numbers for the time average of $n_\\uparrow(\\tau)$. Fourth, an exact identity expresses $1-2i\\Delta G$ through $E[\\exp(i\\int n_\\uparrow W)]$ with a Lorentzian $W$ of integral $2\\pi$, with error at most $e^{4\\Delta/D}-1$. Together they give $1-2i\\Delta G(i0^+)=e^{2\\pi in}$ with $0<n<1$, which is the rule.".replace("\\,",""),
"checker_note":"verify.py tests the lemmas behind the six claims by exact diagonalization, quadrature and determinants, with negative controls, and the rule itself at U = 0 and to second order in U. This is numerical evidence: the theorem rests on the written proof, which has not been formally verified. A separate Hirsch-Fye Monte Carlo run agrees with the rule at two interacting points.",
"sources":[l[2:].strip() for l in open('out/sources.md') if l.startswith('- http')],
"software":"Python 3.12.9, numpy 2.3.4",
"notes":["Method: order of world lines, Goldstone argument for the impurity spin, convexity of tilted pressures, rank one phase identity.",
"Hypotheses: U >= 0, Delta > 0, zero field, flat symmetric band, chemical potential 0.",
"Closest earlier result: Langreth 1966 (cited after Georges 2016, Appendix B), which uses a Luttinger-Ward functional, sets a possible anomaly aside and does not treat the limits. New here: no functional, existence of all limits, absence of a local moment in the infinite bath.",
"One-electron versions are proved in math-ph/0508030 and arXiv:1111.5939. They cover only U = 0.",
"Not covered: U < 0, magnetic field, other bands, several orbitals, rates, the Fermi liquid expansion beyond i0+."],
[setup field]},open('out/summary.json','w'),indent=1)
E
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'): full proof written. Prior-work searches repeated (web, personal pages and Zenodo, general theorem, public issues), nothing on the claim for U > 0. Independent Monte Carlo test at infinite bandwidth run for two interacting points, consistent with the rule. The first evaluation run stopped on a file name error and was repeated on the same raw data." >> out/log.md
grep -c 'Kohmoto' out/summary.json; grep -n ';' out/README.md out/summary.json out/sources.md out/log.md | head; grep -n -i "notes_plan.md\|notes_statement.md\|notes_literature.md\|notes.md\|claude.md\|list_issues.py\|user" -r out | head; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(len(d['title']),'\\\\,' in d['result'],len(d['sources']))"
````

### TOOL RESULT  2026-12-24T00:13:31

````
plan look doubtful for reasons met during the search. See "Warnings for the next stage".

## Target 1 (main): the rule for every U >= 0, eps_d, Delta > 0
**Abstract statement.** Two copies of a free fermion level coupled to a flat band interact only through U n_1 n_2 on
the level. Then the zero-temperature scattering amplitude S = 1 - 2i Delta G(i0+) exists, has modulus 1, and equals
exp(2 pi i n) with n the level occupation.

**Found**
- Langreth 1966, original not opened. A search result shows its abstract, which claims validity with all many-body
  correlations. The proof was read in Georges 2016, Appendix B (`dl/pdf1/cr.txt` lines 776-822). It calls the proof
  "non-perturbative". The key step is that the Luttinger-Ward functional does not change under a frequency shift,
  "leaving aside the (exotic but documented in other systems [65]) possibility of an anomaly". Existence of the
  limits is not treated. A reviewer may still say "Langreth proved this", so the write-up must answer this first.
- arXiv:1111.5939 (Kohmoto, Koma, Nakamura), abstract: the rule is proved for potential scattering. No interaction.
2
grep: out/__pycache__/verify.cpython-312.pyc: binary file matches
100 False 14
````

### TOOL CALL Bash  2026-12-24T00:13:43

````
command:
cd /WORK/PC-9005747; sed -n 9,26p /PAPERS/math_ph_0508030.txt; ls out/__pycache__; rm -r out/__pycache__; ls -l --time-sort=yes out out/src out/runs 2>/dev/null | cut -c20-120 || ls -lt out; [ out/check_output.txt -nt out/verify.py ] && echo fresh; tail -1 out/check_output.txt
python3 -I /TOOLS/list_issues.py PC-9005747 | tail -1 & python3 -I /TOOLS/list_issues.py --comments 5747 | grep -c '^[A-Za-z].*, 20' & wait; grep -n "seminorm\|TODO\|??" out/proof.md | head -3; date -u
````

### TOOL RESULT  2026-12-24T00:13:44

````
Full text source: arxiv html

Friedel Sum Rule as a Trace Formula

Mahito Kohmoto

The Institute for Solid State Physics, The University of Tokyo,
5-1-5 Kashiwanoha, Kashiwa, Chiba 277-8581, JAPAN

Tohru Koma

Department of Physics, Gakushuin University,
Mejiro, Toshima-ku, Tokyo 171-8588, JAPAN

e-mail: [email redacted]

We examine the Friedel sum rule which states
that the “excess charge” due to a single impurity potential
verify.cpython-312.pyc
fresh
ALL CLAIMS PASS
1
0 issue(s) name PC-9005747
[1]-  Done                    python3 -I /TOOLS/list_issues.py PC-9005747 | tail -1
[2]+  Done                    python3 -I /TOOLS/list_issues.py --comments 5747 | grep -c '^[A-Za-z].*, 20'
Thu Dec 24 00:13:44 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:13:48

````
command:
cd /WORK/PC-9005747; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'): last public issue search, no issue on this problem and no new comment on the proposal. All six checks pass. Deliverables final." >> out/log.md; echo "# DONE $(date -u): all deliverables written, verdict [setup value] full solution" >> notes.md; ls out out/src out/runs; du -sh out; grep -c ';' out/log.md
````

### TOOL RESULT  2026-12-24T00:13:48

````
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
hf_a100.txt
hf_a160.txt
hf_a240.txt
hf_b100.txt
hf_b160.txt
hf_summary.txt

out/src:
hf_eval.py
hirsch_fye.py
140K	out
0
````

## ASSISTANT  2026-12-24T00:13:49

Done.

## USER  2026-12-24T00:29:57

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-24T00:29:58

````
command:
cd /WORK/PC-9005747; date -u; wc notes_review.md; cat notes_review.md | cut -c1-3000 | head -150
````

### TOOL RESULT  2026-12-24T00:29:59

````
Thu Dec 24 00:29:59 UTC 2026
  71 1677 9379 notes_review.md
[setup line removed]
Closest earlier result: Langreth 1966 (Phys. Rev. 150, 516, not opened by me), a derivation that needs a Luttinger-Ward functional. arXiv:1710.02948 Sec. 2 states the rule without proof. Rigorous proofs exist only for one-body potential scattering (arXiv:1111.5939).
[setup line removed]

# Review report for PC-9005747 (Friedel sum rule, flat-band Anderson impurity)

## Level of assurance, stated first

I found no fatal problem. The checker passes when I run it. I found no public proof for U > 0.
This is a 264-line proof of a statement that the proposal lists as open, read in one short session. I checked the logical chain of every section and re-derived the steps listed below. I did not re-derive every estimate. The steps I only read are listed under "Not re-derived". A reading of Sections 4 and 5 by an outside expert is advised before the word "theorem" is used without the caveat above.

## Does it settle the whole question?

| Part of the Task | Status | Claim that settles it |
|---|---|---|
| Limit L to infinity of G and n at fixed D, beta | settled | Lemma 1 (norm convergence, bounded one-particle operator) |
| Limit beta to infinity of n, for every D > 0 | settled | Proposition 13 (applied with D_0 = D) |
| G_D(i omega) along every beta_j and every Matsubara sequence, same limit | settled | Proposition 13 (weak convergence of the spectral measure, locally uniform in Im z > 0) |
| Limit D to infinity of n_D and G_D(i omega) | settled | Proposition 16, Proposition 17 and Section 9(a) (Montel plus uniqueness of the Laplace transform) |
| G(i omega) not 0 | settled | (9.1), Im of 1/G at least Delta |
| Sigma(i0+) exists in C | settled | (9.3) and the lines after it |
| Im Sigma(i0+) = 0 | settled | same place, Sigma(i0+) = -eps + Delta cot(pi n) |
| n = 1/2 - (1/pi) arctan((eps_d + Re Sigma(i0+))/Delta) | settled | same place, with 0 < N(eps+U) <= n <= N(eps) < 1 fixing the branch |

Parameter range: all U >= 0, all real eps_d, all Delta > 0, as asked. Order of limits as asked. Same Hamiltonian, same discretization, same G, same Sigma. No hypothesis was added. None of the forbidden assumptions is used (no series in U, no Luttinger-Ward functional, no Luttinger integral, no low-frequency expansion). "Full solution" is the right claim type if the proof is right.

## What I checked and how

Statement. Compared Section 0 of the proof with the problem text line by line: same model, same quantities, same conventions. The spectral form of G used in Proposition 13 equals the Matsubara integral of the statement.

Proof, by section.
- Section 2 (order). Checked the height coordinates, the absence of signs for the open chain, the sign of the spin-flip insertions, and the lattice condition for each factor. Own test (`ref/test_ab.py`, log `runs/test_ab.log`): exact diagonalization with 1 to 3 bath sites per spin, random hoppings, bath energies, field, temperature and insertion times. The mean of a weighted occupation sum of one spin, with S^- and S^+ inserted, was compared with the two free one-species values (levels eps -+ b and eps -+ b + U, insertions d and d^*). 145 cases, at the middle time and before the pair. No violation. Smallest margin 4.7e-07.
  Note on my own work: my first run reported violations. The cause was a bug in my test (a negative time interval when beta was smaller than the sum of the two insertion distances). After the fix there are none.
- Section 3, Lemma 3 (displaced charge). Own code (`ref/test_b2.py`): Legendre chain, eps = -0.7, eps' = 1.4, Delta = 1, D = 5. The truncated chain has an error of order 1/length, as the submission log says. Extrapolated in the length (750, 1500, 3000 sites): 0.49801 (r
[... 5431 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T00:30:16

````
command:
cd /WORK/PC-9005747; export OMP_NUM_THREADS=1
cat > out/src/hf_batch.sh <<'E'
#!/bin/sh
# usage: sh hf_batch.sh SEED OUTFILE [PYTHON]   runs all parameter sets for one seed, one line per run
s=$1; o=$2; py=${3:-python3}; h=$(dirname "$0")/hirsch_fye.py; : > "$o"; i=0
for p in "0 3 1" "-0.6 2.5 0.8"; do
 for b in "20 50 6000" "20 80 4000" "20 120 2500" "40 100 5000" "40 160 3000" "40 240 2000"; do
  i=$((i+1)); $py -I "$h" $p $b $((1000*s+i)) >> "$o" || exit 1
 done
done
echo done >> "$o"
E
for s in 11 12 13 14 15; do nohup sh out/src/hf_batch.sh $s out/runs/hf_seed$s.txt > runs/hfb$s.log 2>&1 & done
python3 -I /TOOLS/list_issues.py PC-9005747 | tail -1
grep -n "decoupled vacuum\|Let \$f\\\\in C_c\|For \$f\$ supported in \$k\\\\ge\|Replace \$e^{-\\\\delta H}\|For a quasi-free state\|So \$\\\\|(N_\\\\kappa\|Letting the level\|The same quasi-particle" out/proof.md | cut -c1-160
grep -n "^\*Proof.\* Replace" out/proof.md; awk '/^\*Proof.\* Bath alone/' out/proof.md
````

### TOOL RESULT  2026-12-24T00:30:17

````
0 issue(s) name PC-9005747
44:*Proof.* Replace $e^{-\delta H}$ by the product over bonds of $1+\delta t_j(\text{hop}_j)$ times the diagonal factor $e^{-\delta(\cdot)}$. The products conve
68:*Proof.* Bath alone: with $P=1_{k<0}$ in the basis $p_j$, the variance is $V=\frac12\sum_{ij}(\kappa_i-\kappa_j)^2|P_{ij}|^2$. The Legendre equation gives $\
110:**5.1 Limit state.** By compactness $D_n\to D\in[D_0,\infty]$. Let $\mathcal A$ be the CAR algebra over $(\mathbb C\oplus L^2(\mathbb R))\otimes\mathbb C^2$
118:**5.2 Outgoing and incoming fields.** Let $f\in C_c^\infty(-D,D)$. From $[H,c_\sigma(k)]=-kc_\sigma(k)-gd_\sigma$ one gets, for each $D_n$ and then in the l
129:*Proof.* The off-diagonal blocks are clear since $\|c^*_\downarrow\mathcal Ec_\uparrow\|\le\|\mathcal E\|_1$. For $f$ supported in $k\ge\nu$, $c_{out}(f)\Om
44:*Proof.* Replace $e^{-\delta H}$ by the product over bonds of $1+\delta t_j(\text{hop}_j)$ times the diagonal factor $e^{-\delta(\cdot)}$. The products converge to $e^{-\beta H}$ as $\delta\to0$. The discrete weight of integer heights is a product of one-body factors, of indicator factors $1[0\le h_{j+1}-h_j\le1]$ at equal times (with $h_0=0$), of factors $u(h_j(\tau')-h_j(\tau))$ at consecutive times with $u(0)=1$, $u(\pm1)=\delta t_j\le1$, $u=0$ otherwise, or $u=1_{\{0\}}$ for columns that do not move, and of $e^{-\delta Un_\uparrow n_\downarrow}$. An insertion replaces $h_j(\tau')-h_j(\tau)$ by $h_j(\tau')-h_j(\tau)\pm1$ in factors $1_{\{0\}}$. All functions $u$ and $1_{[0,1]}$ are log-concave on $\mathbb Z$ without internal zeros. For log-concave $u$ and integers $x_a,x_b,y_a,y_b$ one has $u(x_a\vee y_a-x_b\vee y_b)\,u(x_a\wedge y_a-x_b\wedge y_b)\ge u(x_a-x_b)u(y_a-y_b)$, because the two arguments on the left lie between the two on the right and have the same sum. The coordinates $-h_{j\downarrow}$ have factors of the same type. With $x=h_{1\uparrow}=n_\uparrow$ and $y=-h_{1\downarrow}=-n_\downarrow$ the interaction factor is $e^{\delta Uxy}$, which is log-supermodular for $U\ge0$. So the weight $w$ satisfies $w(x\vee y)w(x\wedge y)\ge w(x)w(y)$ and the FKG theorem gives association. It survives the limits $\delta\to0$, $L\to\infty$, $\beta\to\infty$. (i) is association with $G=e^F$. The field enters as $b\int s$, which is increasing. (ii) Going from $\varphi$ to $\varphi'\ge\varphi$ multiplies the weight by $e^{-\int(\varphi'-\varphi)n}$, a decreasing function. (iii) The up weight given the down path contains it only through $e^{-U\int n_\uparrow n_\downarrow}$. Now use (ii) and $0\le Un_\downarrow\le U$. ∎
*Proof.* Bath alone: with $P=1_{k<0}$ in the basis $p_j$, the variance is $V=\frac12\sum_{ij}(\kappa_i-\kappa_j)^2|P_{ij}|^2$. The Legendre equation gives $\int_{-1}^0P_iP_j=[P_i(0)P_j'(0)-P_j(0)P_i'(0)]/((i-j)(i+j+1))$ for $i\ne j$. This is 0 for equal parity. For $i$ even and $j$ odd use $P_i'(0)=0$, $P_j(0)=0$, $|P_i(0)|\le(i+1)^{-1/2}$ and $|P_j'(0)|=j|P_{j-1}(0)|\le j^{1/2}$. So $|P_{ij}|\le\frac12\sqrt{(2i+1)(2j+1)}\sqrt{j/(i+1)}\,/(|i-j|(i+j+1))\le1/|i-j|$. As $|\kappa_i-\kappa_{i+m}|\le r^i\min(1,(1-r)m)$, $V\le\sum_ir^{2i}\sum_{m\ge1}\min(m^{-2},(1-r)^2)\le C$. For a quasi-free state with projection $P$ write $N_\kappa-E[N_\kappa]=A^*+A+B$ on its Fock space, where $A^*$ creates pairs with a kernel of Hilbert-Schmidt norm $\sqrt V$, and $B$ conserves the number of quasi-particles. On vectors with at most $m$ quasi-particles $\|A\|\le\sqrt{Vm/2}$ (singular value decomposition of the kernel, and the number of pairs is at most $m/2$), so $\|A^*\|\le\sqrt{V(m+2)/2}$, and $\|B\|\le m$. So $\|(N_\kappa-E[N_\kappa])^2\psi\|\le C(1+V)\|\psi\|$ if $\psi$ has at most one quasi-particle. This gives the fourth moment for the bath. Letting the level tend to $+\infty$ and to $-\infty$ in Proposition 2(ii) (at fixed $\beta,L$, then $L,\beta\to\infty$) the heights $h_j$, $j\ge1$, of the free state with level $e$ lie between those of the bath alone (site 0 empty) and one plus those. So $N_\kappa$ lies stocha
[... 236 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T00:31:07

````
command:
cd /WORK/PC-9005747; cp out/proof.md runs/proof_before_review.md; cp out/verify.py runs/verify_before_review.py
cat > probe/edit.py <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# 1
r(r"and $\omega_n$ by the product with the decoupled vacuum there.", r"and $\omega_n$ by the product with the ground state of these decoupled modes, the filled Fermi sea: modes with $k\le-D_n$ are occupied and modes with $k\ge D_n$ are empty, for both spins. In this product state every excitation of the added modes has energy $|k|\ge0$, so the extended $\omega_n$ is again a ground state. The operators used at finite $n$ in 5.2 to 5.4 involve only modes with $|k|<D_n$.")
# 2
r(r"All this also holds for $\omega_n$ with $\alpha^{(n)}$.", r"By continuity in $f$ these two statements hold for all $f\in L^2(-D,D)$ supported in $k\ge0$, respectively $k\le0$. All this also holds for $\omega_n$ with $\alpha^{(n)}$ and $D_n$.")
r(r"For $f$ supported in $k\ge\nu$, $c_{out}(f)\Omega_n=0$ and (5.2) give", r"First let $f\in C_c^\infty(\nu,D_n)$. Then $c_{out}(f)\Omega_n=0$ and (5.2) give")
r(r"so $\|\Phi(k)\|\le g/k$. The same argument for the product:", r"so $\|\Phi(k)\|\le g/k$. This formula extends to all $f\in L^2(\nu,D_n)$, up to the band edge: $C_c^\infty(\nu,D_n)$ is dense, the left side is bounded by $\|f\|$, and the right side by $\|f\|(\int_\nu^\infty g^2k^{-2}dk)^{1/2}$. The same argument for the product, first for $f,f'\in C_c^\infty(\nu,D_n)$:")
r(r"=\frac{g^2}{kk'}$. Let $\{e_i\}$", r"=\frac{g^2}{kk'}$. Both sides are bounded by $C\|f\|\|f'\|$, since $\iint_{k,k'\ge\nu}(kk')^{-2}=\nu^{-2}$, so this formula too extends to all $f,f'\in L^2(\nu,D_n)$. Let $\{e_i\}$")
# 3
a=s.index(r"*Proof.* Replace $e^{-\delta H}$ by the product"); b=s.index(r"For log-concave $u$ and integers")
s=s[:a]+r"""*Proof.* *Discretization.* Take $L$ finite and number the bonds of both chains $1,\dots,m$. Bond $i$ joins the sites $j-1$ and $j$ of one spin, and its hop $\mathsf h_i$ has matrix elements in $\{0,1\}$. Replace $e^{-\delta H}$ by the ordered product $(1+\delta t_{(1)}\mathsf h_1)(1+\delta t_{(2)}\mathsf h_2)\cdots(1+\delta t_{(m)}\mathsf h_m)\,e^{-\delta\mathsf V}$, where $t_{(i)}$ is the hopping of bond $i$ and $\mathsf V$ is the diagonal part of $H$. It equals $e^{-\delta H}+O(\delta^2)$, so its powers converge to $e^{-\beta H}$ as $\delta\to0$. Insert a full set of occupation states between any two neighbouring factors. This gives $m+1$ intermediate time slices per step $\delta$, and in the transition between two neighbouring slices exactly one factor acts: one bond, or the diagonal factor, or an insertion. A configuration assigns to each slice $a$ the integers $h_{j\sigma}(a)$, $j\ge1$, with $h_{0\sigma}=0$.

*Weight.* The weight of a configuration is the product of the following factors. (1) For each slice and each $j$ the indicator $1[0\le h_{j+1,\sigma}(a)-h_{j\sigma}(a)\le1]$, which says that the configuration is an occupation state. (2) For the transition $a\to a'$ at which the bond between $j-1$ and $j$ of spin $\sigma$ acts, the factor $u(h_{j\sigma}(a')-h_{j\sigma}(a))$ with $u(0)=1$, $u(\pm1)=\delta t_{(i)}\le1$ and $u=0$ otherwise. A matrix element of $1+\delta t_{(i)}\mathsf h_i$ is 1 if nothing moves and $\delta t_{(i)}$ if one particle crosses the bond, which changes only this height, by $\pm1$. If the move is not possible, one of the indicators (1) vanishes. (3) For every height that does not move in a transition, the factor $1_{\{0\}}(h_{j\sigma}(a')-h_{j\sigma}(a))$. (4) For a transition with an insertion, the factors $1_{\{0\}}(h_{j\sigma}(a')-h_{j\sigma}(a)\pm1)$ for all $j\ge1$, with the sign given above. (5) For a transition with the diagonal factor, one-body factors that depend on a single occupation, and $e^{-\delta Un_\uparrow n_\downarrow}$. The one-body factors of site 0 depend on $h_{1\sigma}(a)$ alone. The bath sites have diagonal energy 0. (If they have energies $x_j$, as in Lemma 12, the factor is $e^{-\delta x_j(h_{j+1}(a)-h_j(a))}$, a product of functions of single heights.) So each of (1) to (4) is a function of the difference of two integer coordinates.

*Lattice condition.* All functions $u$, $1_{\{0\}}(\cdot\pm1)$ and $1_{[0,1]}$ are log-concave on $\mathbb Z$ without internal zeros. """+s[b:]
# 4
a=s.index(r"*Proof.* Bath alone: with $P=1_{k<0}$"); b=s.index(r"**Lemma 6 (insertions far away).**")
s=s[:a]+r"""*Proof.* The steps are used in the order (a) to (e).

(a) *Quasi-particle estimate.* Consider a quasi-free state given by a projection $P$ with $V:=\mathrm{Var}(N_\kappa)=\|(1-P)\kappa P\|_2^2<\infty$ (Hilbert-Schmidt norm). On its Fock space of quasi-particles (particles in the range of $1-P$, holes in the range of $P$) write $N_\kappa-E[N_\kappa]=A^*+A+B$. Here $A^*=\sum_is_ia_i^*b_i^*$ creates pairs, with $s_i$ the singular values of $(1-P)\kappa P$ and $\sum_is_i^2=V$, and $B$ is the difference of the second quantizations of $(1-P)\kappa(1-P)$ on particles and of $P\kappa P$ on holes. Let $\psi$ have at most $m$ quasi-particles. By Cauchy-Schwarz $\|A\psi\|\le\sum_is_i\|b_ia_i\psi\|\le\sqrt V(\sum_i\langle\psi,a_i^*a_ib_i^*b_i\psi\rangle)^{1/2}\le\sqrt{Vm/2}\,\|\psi\|$, because $\sum_ia_i^*a_ib_i^*b_i$ is at most the number of particles and at most the number of holes. $A^*$ is the adjoint of $A$ restricted to at most $m+2$ quasi-particles, so $\|A^*\psi\|\le\sqrt{V(m+2)/2}\,\|\psi\|$. Since $0\le\kappa\le1$, $\|B\psi\|\le m\|\psi\|$. Applying this twice, with $m\le1$ and then $m\le3$,
$$\|(N_\kappa-E[N_\kappa])^2\psi\|\le C(1+V)\|\psi\|\quad\text{if }\psi\text{ has at most one quasi-particle.}\tag{3.2}$$

(b) *Variance of the bath alone.* With $P=1_{k<0}$ in the basis $p_j$, $V=\frac12\sum_{ij}(\kappa_i-\kappa_j)^2|P_{ij}|^2$. The Legendre equation gives $\int_{-1}^0P_iP_j=[P_i(0)P_j'(0)-P_j(0)P_i'(0)]/((i-j)(i+j+1))$ for $i\ne j$. This is 0 for equal parity. For $i$ even and $j$ odd use $P_i'(0)=0$, $P_j(0)=0$, $|P_i(0)|\le(i+1)^{-1/2}$ and $|P_j'(0)|=j|P_{j-1}(0)|\le j^{1/2}$. So $|P_{ij}|\le\frac12\sqrt{(2i+1)(2j+1)}\sqrt{j/(i+1)}\,/(|i-j|(i+j+1))\le1/|i-j|$. As $|\kappa_i-\kappa_{i+m}|\le r^i\min(1,(1-r)m)$, $V\le\sum_ir^{2i}\sum_{m\ge1}\min(m^{-2},(1-r)^2)\le C$.

(c) *Fourth moment of the bath alone.* Let $X=\sum_{j\ge1}\kappa_jn_j$ in the ground state of the bath, so $c_\kappa=E[X]$. By (b) and (3.2) with $\psi$ the vacuum, $E|X-c_\kappa|^4\le C$.

(d) *Sandwich, the free state with level $e$.* Let the level tend to $+\infty$ and to $-\infty$ in Proposition 2(ii), at fixed $\beta,L$, and then $L,\beta\to\infty$. The heights $h_j$, $j\ge1$, of the free state with level $e$ lie stochastically between those of the bath alone (site 0 empty) and one plus those (site 0 occupied). So $N_\kappa$ lies stochastically between $X$ and $1+X$. By monotone couplings $E|N_\kappa-c_\kappa|^4\le E|X-c_\kappa|^4+E|1+X-c_\kappa|^4\le C$, which is the first claim. It also gives $|E[N_\kappa]-c_\kappa|\le1$ and the bound needed next: the variance $V_e$ of $N_\kappa$ in the state with projection $P_e$ is at most $E|N_\kappa-c_\kappa|^2\le C$.

(e) *One insertion.* In the state with projection $P_e$ the vectors $\psi=e^{-TK}d\Omega$ and $\psi=e^{-TK}d^*\Omega$ have exactly one quasi-particle. By (d) $V_e\le C$, so (3.2) with $P=P_e$ gives $\|(N_\kappa-E[N_\kappa])^2\psi\|^2\le C\|\psi\|^2$, and $|E[N_\kappa]-c_\kappa|\le1$ gives the claim. ∎

"""+s[b:]
# details the report marked as read only
r(r"For $|k|\ge\lambda$, $|\partial_k\frac{e^{-k\tau}}{1+e^{-\beta k}}|\le C_\lambda(e^{-\lambda\tau/2}+e^{-\lambda(\beta-\tau)/2})$,", r"For $k\ge\lambda$, $|\partial_k\frac{e^{-k\tau}}{1+e^{-\beta k}}|\le\tau e^{-k\tau}+\beta e^{-\beta k}\le C_\lambda(e^{-\lambda\tau/2}+e^{-\lambda\beta/2})\le2C_\lambda e^{-\lambda\tau/2}$, and $k\le-\lambda$ is the same with $\tau$ and $\beta-\tau$ exchanged. So the derivative is at most $2C_\lambda(e^{-\lambda\tau/2}+e^{-\lambda(\beta-\tau)/2})$ for $|k|\ge\lambda$,")
r(r"A smooth kernel $\mathcal M$ on $(\nu,\infty)\times(-\infty,-\nu)$ that decays with its derivatives is a superposition of the rank one kernels $1_{(\nu,p)}\otimes1_{(-q,-\nu)}$ with weight $\partial\partial\mathcal M$, so its trace norm is at most $\iint|\partial_p\partial_q\mathcal M|\sqrt{pq}$, here $\le C_m\rho^{-m}$.", r"For a smooth kernel that decays with its derivatives, $\mathcal M(k,-k')=\int_k^\infty\int_{k'}^\infty\partial_p\partial_q\mathcal M(p,-q)\,dq\,dp$ for $k,k'>\nu$. This is a superposition of the rank one kernels $1_{(\nu,p)}(k)1_{(\nu,q)}(k')$, of trace norm at most $\sqrt{pq}$, so $\|\mathcal M\|_1\le\iint_{p,q>\nu}|\partial_p\partial_q\mathcal M(p,-q)|\sqrt{pq}\,dpdq$. Here $\mathcal M(p,-q)=\frac\rho{2\pi}\hat h(\rho(p+q))$, the mixed derivative is $\frac{\rho^3}{2\pi}\hat h''(\rho(p+q))$ with $p+q\ge2\nu$, and $\hat h''$ decays faster than any power. So the bound is $\le C_m\rho^{-m}$ for every $m$.")
open(p,'w').write(s)
v='out/verify.py'; t=open(v).read()
def q(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
q('''The theorem is proved in proof.md. This program tests the lemmas and the final rule on random or generic
instances. It is floating point evidence, not part of the proof.''','''The theorem is proved in proof.md. This program does not test the theorem itself. It is floating point evidence, not
part of the proof. Claims 1, 2, 4: the statement of the lemma is tested on instances. Claims 3 and 5: ONLY auxiliary
operator bounds used in the proofs are tested, not the absence of a moment and not the existence of the limits.
Claim 6: ONLY U = 0 and the order U^2 are tested. PASS means that these tests passed.''')
q('report(3, ok, f"','report(3, ok, f"[auxiliary bounds only, the absence of a moment is not tested] ')
q('report(5, ok, f"','report(5, ok, f"[auxiliary bounds only, the existence of the limits is not tested] ')
q('report(6, ok, f"','report(6, ok, f"[U=0 and order U^2 only] ')
q('"ALL CLAIMS PASS"','"ALL CLAIMS PASS (numerical tests of the scope stated in each line, not a test of the theorem)"')
open(v,'w').write(t)
E
python3 -I probe/edit.py && grep -c ';' out/proof.md; for i in 1 2 3 4 5; do ( cd out; OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/w$i.log ) & done; wait $(jobs -p | tail -5); cat runs/w?.log | cut -c1-200; wc -l out/runs/hf_seed*.txt | tail -6; date -u
````

### TOOL RESULT  2026-12-24T00:31:17

````
0
[1]   Done                    ( cd out; OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/w$i.log )
[2]   Done                    ( cd out; OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/w$i.log )
[3]   Done                    ( cd out; OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/w$i.log )
[4]-  Done                    ( cd out; OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/w$i.log )
[5]+  Done                    ( cd out; OMP_NUM_THREADS=1 python3 -I verify.py $i > ../runs/w$i.log )
CLAIM 1: PASS  min covariance 2.7e-09, with spin flips 6.3e-10, min sandwich margin 3.7e-05; control U<0 violates the order in 20/20 cases
SELECTED CLAIMS PASS
CLAIM 2: PASS  formula vs diagonalization 8.2e-05, limit error 4.0e-05, max|P_ij||i-j| 0.613, variance <= 0.057; control free spin gives 1.000000
SELECTED CLAIMS PASS
CLAIM 3: PASS  [auxiliary bounds only, the absence of a moment is not tested] |c(k)Om| k/g <= 0.670, |c(k')c(k)Om| kk'/g^2 <= 0.209, commutator formula error 3.8e-15, rho*double commutator <= 0.349
SELECTED CLAIMS PASS
CLAIM 4: PASS  error/(e^(4 Delta/D)-1) <= 0.188 for finite D, error 3.9e-06 at D=inf; control (conjugate phase) misses by 0.37
SELECTED CLAIMS PASS
CLAIM 5: PASS  [auxiliary bounds only, the existence of the limits is not tested] tilted correlator/bound <= 0.531, |W(tau)-1|/bound <= 0.268, rate ratio <= 1.0000
SELECTED CLAIMS PASS
   5 out/runs/hf_seed11.txt
   5 out/runs/hf_seed12.txt
   5 out/runs/hf_seed13.txt
   5 out/runs/hf_seed14.txt
   5 out/runs/hf_seed15.txt
  25 total
Thu Dec 24 00:31:17 UTC 2026
````

## ASSISTANT  2026-12-24T00:31:21

While the Monte Carlo finishes, I'll write its evaluation with the analysis as fixed above.

### TOOL CALL Bash  2026-12-24T00:31:29

````
command:
cd /WORK/PC-9005747; cat > out/src/hf_stats.py <<'E'
# usage: python3 -I hf_stats.py seedfile1 seedfile2 ...   (files written by hf_batch.sh, one independent seed each)
# Per seed and temperature: S(i omega)=1-2i Delta G(i omega), quadratic extrapolation of log S in omega to 0, then a linear
# fit in dt^2 of n, phase/2pi, |S(0)|. Then linear extrapolation in T^2 from beta = 20, 40. Mean and standard error over seeds.
# The rule predicts phase/2pi - n = 0 and |S(0)| = 1 at T = 0. Errors shown are statistical only.
import sys, numpy as np
from collections import defaultdict
data = defaultdict(lambda: defaultdict(list))
for k, f in enumerate(sys.argv[1:]):
    for line in open(f):
        t = line.split()
        if t[0] == 'done':
            continue
        e, U, D, b = map(float, t[:4]); L = int(t[4]); S = np.array([complex(float(t[i]), float(t[i + 1])) for i in (9, 12, 15)])
        l = np.log(S); x = (15 * l[0] - 10 * l[1] + 3 * l[2]) / 8
        ph = (x.imag / (2 * np.pi)) % 1; n = float(t[7])
        data[(e, U, D)][(k, b)].append(((b / L) ** 2, n, ph, ph - n, np.exp(x.real)))
def show(tag, a):
    a = np.array(a); m = a.mean(0); s = a.std(0, ddof=1) / np.sqrt(len(a))
    print(tag, "  ".join(f"{nm}={m[i]:.4f}+-{s[i]:.4f}" for i, nm in enumerate(("n", "phase/2pi", "phase/2pi-n", "|S(0)|"))), f"({len(a)} seeds)")
for p, d in data.items():
    e, U, D = p; y = .5
    for _ in range(300):
        y = .5 * y + .5 * (.5 - np.arctan((e + U * y) / D) / np.pi)
    print(f"eps={e} U={U} Delta={D}   Hartree n={y:.4f}")
    ks = sorted({k for k, _ in d}); fit = {}
    for (k, b), v in d.items():
        v = np.array(sorted(v)); fit[k, b] = np.array([np.polyfit(v[:, 0], v[:, i], 1)[1] for i in range(1, 5)])
    for b in (20., 40.):
        show(f"  beta={b:.0f}, dt->0:   ", [fit[k, b] for k in ks])
    show("  T->0 (T^2), dt->0:", [(4 * fit[k, 40.] - fit[k, 20.]) / 3 for k in ks])
E
for i in $(seq 1 28); do [ $(grep -l done out/runs/hf_seed1?.txt | wc -l) = 5 ] && break; sleep 15; done; date -u; wc -l out/runs/hf_seed1?.txt | tail -1; cat runs/hfb*.log | head -3; python3 -I out/src/hf_stats.py out/runs/hf_seed1?.txt

timeout:
480000
````

### TOOL RESULT  2026-12-24T00:32:59

````
Thu Dec 24 00:32:59 UTC 2026
  65 total
eps=0.0 U=3.0 Delta=1.0   Hartree n=0.2785
  beta=20, dt->0:    n=0.3029+-0.0003  phase/2pi=0.3009+-0.0005  phase/2pi-n=-0.0019+-0.0003  |S(0)|=1.0211+-0.0025 (5 seeds)
  beta=40, dt->0:    n=0.3022+-0.0001  phase/2pi=0.3008+-0.0002  phase/2pi-n=-0.0014+-0.0001  |S(0)|=1.0037+-0.0009 (5 seeds)
  T->0 (T^2), dt->0: n=0.3020+-0.0003  phase/2pi=0.3007+-0.0004  phase/2pi-n=-0.0013+-0.0002  |S(0)|=0.9979+-0.0013 (5 seeds)
eps=-0.6 U=2.5 Delta=0.8   Hartree n=0.3739
  beta=20, dt->0:    n=0.3994+-0.0002  phase/2pi=0.3834+-0.0009  phase/2pi-n=-0.0159+-0.0008  |S(0)|=1.2251+-0.0167 (5 seeds)
  beta=40, dt->0:    n=0.3985+-0.0002  phase/2pi=0.3951+-0.0003  phase/2pi-n=-0.0033+-0.0002  |S(0)|=0.9747+-0.0065 (5 seeds)
  T->0 (T^2), dt->0: n=0.3982+-0.0002  phase/2pi=0.3990+-0.0004  phase/2pi-n=0.0009+-0.0004  |S(0)|=0.8912+-0.0111 (5 seeds)
````

### TOOL CALL Bash  2026-12-24T00:33:16

````
command:
cd /WORK/PC-9005747; export OMP_NUM_THREADS=1
cat > runs/b80.sh <<'E'
s=$1; o=out/runs/hf_b80_seed$s.txt; : > $o; i=0
for p in "-0.6 2.5 0.8"; do for b in "80 200 4000" "80 320 1500" "80 480 800"; do i=$((i+1)); python3 -I out/src/hirsch_fye.py $p $b $((1000*s+i)) >> $o; done; done; echo done >> $o
E
for s in 21 22 23 24 25; do nohup sh runs/b80.sh $s > runs/hfb80_$s.log 2>&1 & done
cat > probe/extrap.py <<'E'
# which extrapolation from 3 Matsubara frequencies is reliable? exact answer known: |S(0)|=1
import numpy as np
def ex(D,b,Ginv):
    w=(2*np.arange(3)+1)*np.pi/b; gi=Ginv(w); S=1-2j*D/gi; q=lambda f:(15*f[0]-10*f[1]+3*f[2])/8
    a=np.exp(q(np.log(S))); c=1-2j*D/q(gi); return S,a,c
for name,D,F,exact in [
 ("U=0, e=0.25",.8,lambda w:1j*w-.25+.8j,None),
 ("U=0, e=0.05",.8,lambda w:1j*w-.05+.8j,None),
 ("model Z=0.4, e=0.25",.8,lambda w:1j*w-.25+.8j+1.5j*w/(1+w),None)]:
    s0=1-2j*D/F(np.array([0.]))[0]
    for b in (20,40,80):
        S,a,c=ex(D,b,F); p=lambda z:(np.angle(z)/2/np.pi)%1
        print(name,'beta',b,'|S(w_n)|',np.round(abs(S),3),'| log S: |S0|=%.4f dphase=%.4f | 1/G: |S0|=%.4f dphase=%.4f'%(abs(a),p(a)-p(s0),abs(c),p(c)-p(s0)))
E
python3 -I probe/extrap.py
````

### TOOL RESULT  2026-12-24T00:33:16

````
U=0, e=0.25 beta 20 |S(w_n)| [0.697 0.319 0.156] | log S: |S0|=1.0582 dphase=-0.0221 | 1/G: |S0|=1.0000 dphase=0.0000
U=0, e=0.25 beta 40 |S(w_n)| [0.836 0.579 0.392] | log S: |S0|=0.9952 dphase=-0.0010 | 1/G: |S0|=1.0000 dphase=0.0000
U=0, e=0.25 beta 80 |S(w_n)| [0.914 0.764 0.636] | log S: |S0|=0.9994 dphase=-0.0001 | 1/G: |S0|=1.0000 dphase=0.0000
U=0, e=0.05 beta 20 |S(w_n)| [0.673 0.261 0.033] | log S: |S0|=0.7070 dphase=-0.0597 | 1/G: |S0|=1.0000 dphase=0.0000
U=0, e=0.05 beta 40 |S(w_n)| [0.822 0.546 0.344] | log S: |S0|=0.9871 dphase=-0.0004 | 1/G: |S0|=1.0000 dphase=0.0000
U=0, e=0.05 beta 80 |S(w_n)| [0.907 0.744 0.607] | log S: |S0|=0.9987 dphase=-0.0000 | 1/G: |S0|=1.0000 dphase=0.0000
model Z=0.4, e=0.25 beta 20 |S(w_n)| [0.426 0.165 0.306] | log S: |S0|=1.2279 dphase=0.1559 | 1/G: |S0|=0.9367 dphase=-0.0001
model Z=0.4, e=0.25 beta 40 |S(w_n)| [0.649 0.278 0.153] | log S: |S0|=1.0893 dphase=-0.0171 | 1/G: |S0|=0.9867 dphase=-0.0000
model Z=0.4, e=0.25 beta 80 |S(w_n)| [0.803 0.526 0.344] | log S: |S0|=0.9929 dphase=-0.0009 | 1/G: |S0|=0.9978 dphase=-0.0000
````

### TOOL CALL Bash  2026-12-24T00:33:28

````
command:
cd /WORK/PC-9005747; python3 -I - <<'E'
p='out/src/hf_stats.py'; s=open(p).read()
a=s.index("# Per seed and temperature"); b=s.index("import sys")
s=s[:a]+'''# S(i omega) = 1 - 2i Delta G(i omega) at the three lowest Matsubara frequencies is extrapolated quadratically to omega = 0,
# method A: log S, method B: 1/G. Then a linear fit in dt^2 for each seed and temperature. Mean and standard error over seeds.
# Method A was fixed before these runs. It failed, because log S is singular near a zero of S, which lies at small omega for a
# resonance near the Fermi level. At U=0, where the rule is exact, A is wrong by up to 30 percent and B is exact (control below).
# The rule predicts phase/2pi - n = 0 and |S(0)| = 1 at temperature 0. The errors shown are statistical only.
'''+s[b:]
s=s.replace("""        l = np.log(S); x = (15 * l[0] - 10 * l[1] + 3 * l[2]) / 8
        ph = (x.imag / (2 * np.pi)) % 1; n = float(t[7])
        data[(e, U, D)][(k, b)].append(((b / L) ** 2, n, ph, ph - n, np.exp(x.real)))
""","""        row = [(b / L) ** 2, float(t[7])]
        for z in extrapolate(S, D):
            ph = (np.angle(z) / (2 * np.pi)) % 1; row += [ph - row[1], abs(z)]
        data[(e, U, D)][(k, b)].append(row)
""")
s=s.replace("data = defaultdict","""q = lambda f: (15 * f[0] - 10 * f[1] + 3 * f[2]) / 8
def extrapolate(S, D):
    return np.exp(q(np.log(S))), 1 - 2j * D / q(2j * D / (1 - S))
data = defaultdict""",1)
s=s.replace('("n", "phase/2pi", "phase/2pi-n", "|S(0)|")','("n", "A: phase/2pi-n", "|S(0)|", "B: phase/2pi-n", "|S(0)|")').replace("range(1, 5)","range(1, 6)")
a=s.index("    ks = sorted("); s=s[:a]+'''    fit = defaultdict(list)
    for (k, b), v in d.items():
        v = np.array(sorted(v)); fit[b].append([np.polyfit(v[:, 0], v[:, i], 1)[1] for i in range(1, 6)])
    for b in sorted(fit):
        show(f"  beta={b:.0f}, dt->0:", fit[b])
print("control U=0, Delta=0.8, exact G, exact answer 0 and 1:")
for e in (.25, .05):
    for b in (20, 40, 80):
        G = 1 / (1j * (2 * np.arange(3) + 1) * np.pi / b - e + .8j); r = []
        for z in extrapolate(1 - 1.6j * G, .8):
            r += [(np.angle(z) / (2 * np.pi)) % 1 - .5 + np.arctan(e / .8) / np.pi, abs(z)]
        print(f"  e={e} beta={b}: A: phase/2pi-n={r[0]:.4f} |S(0)|={r[1]:.4f}  B: phase/2pi-n={r[2]:.4f} |S(0)|={r[3]:.4f}")
'''
open(p,'w').write(s)
E
for i in $(seq 1 24); do [ $(grep -l done out/runs/hf_b80_seed*.txt | wc -l) = 5 ] && break; sleep 10; done
cat runs/hfb80*.log | head; python3 -I out/src/hf_stats.py out/runs/hf_seed1?.txt out/runs/hf_b80_seed2?.txt; date -u

timeout:
270000
````

### TOOL RESULT  2026-12-24T00:36:08

````
eps=0.0 U=3.0 Delta=1.0   Hartree n=0.2785
  beta=20, dt->0: n=0.3029+-0.0003  A: phase/2pi-n=-0.0019+-0.0003  |S(0)|=1.0211+-0.0025  B: phase/2pi-n=-0.0021+-0.0001  |S(0)|=0.9947+-0.0026 (5 seeds)
  beta=40, dt->0: n=0.3022+-0.0001  A: phase/2pi-n=-0.0014+-0.0001  |S(0)|=1.0037+-0.0009  B: phase/2pi-n=-0.0014+-0.0000  |S(0)|=1.0017+-0.0009 (5 seeds)
eps=-0.6 U=2.5 Delta=0.8   Hartree n=0.3739
  beta=20, dt->0: n=0.3994+-0.0002  A: phase/2pi-n=-0.0159+-0.0008  |S(0)|=1.2251+-0.0167  B: phase/2pi-n=-0.0022+-0.0001  |S(0)|=0.9553+-0.0128 (5 seeds)
  beta=40, dt->0: n=0.3985+-0.0002  A: phase/2pi-n=-0.0033+-0.0002  |S(0)|=0.9747+-0.0065  B: phase/2pi-n=-0.0011+-0.0001  |S(0)|=0.9792+-0.0064 (5 seeds)
  beta=80, dt->0: n=0.3982+-0.0003  A: phase/2pi-n=-0.0005+-0.0001  |S(0)|=0.9997+-0.0052  B: phase/2pi-n=-0.0006+-0.0000  |S(0)|=1.0006+-0.0052 (5 seeds)
control U=0, Delta=0.8, exact G, exact answer 0 and 1:
  e=0.25 beta=20: A: phase/2pi-n=-0.0221 |S(0)|=1.0582  B: phase/2pi-n=0.0000 |S(0)|=1.0000
  e=0.25 beta=40: A: phase/2pi-n=-0.0010 |S(0)|=0.9952  B: phase/2pi-n=0.0000 |S(0)|=1.0000
  e=0.25 beta=80: A: phase/2pi-n=-0.0001 |S(0)|=0.9994  B: phase/2pi-n=0.0000 |S(0)|=1.0000
  e=0.05 beta=20: A: phase/2pi-n=-0.0597 |S(0)|=0.7070  B: phase/2pi-n=0.0000 |S(0)|=1.0000
  e=0.05 beta=40: A: phase/2pi-n=-0.0004 |S(0)|=0.9871  B: phase/2pi-n=0.0000 |S(0)|=1.0000
  e=0.05 beta=80: A: phase/2pi-n=-0.0000 |S(0)|=0.9987  B: phase/2pi-n=0.0000 |S(0)|=1.0000
Thu Dec 24 00:36:08 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:36:18

````
command:
cd /WORK/PC-9005747; export OMP_NUM_THREADS=1
mkdir -p runs/superseded; mv out/runs/hf_a*.txt out/runs/hf_b1*.txt out/runs/hf_summary.txt out/src/hf_eval.py runs/superseded/
cp runs/b80.sh out/src/hf_batch80.sh; python3 -I - <<'E'
open('out/src/hf_batch80.sh','w').write('''#!/bin/sh
# usage: sh hf_batch80.sh SEED OUTFILE EPS U DELTA [PYTHON]   beta = 80, three time steps, one line per run
s=$1; o=$2; p="$3 $4 $5"; py=${6:-python3}; h=$(dirname "$0")/hirsch_fye.py; : > "$o"; i=0
for b in "80 200 4000" "80 320 1500" "80 480 800"; do
 i=$((i+1)); $py -I "$h" $p $b $((1000*s+i)) >> "$o" || exit 1
done
echo done >> "$o"
''')
E
for s in 31 32 33 34; do sh out/src/hf_batch80.sh $s out/runs/hf_b80_seed$s.txt 0 3 1 & done
sh out/src/hf_batch80.sh 35 out/runs/hf_b80_seed35.txt 0 3 1 &
wait; python3 -I out/src/hf_stats.py out/runs/hf_seed1?.txt out/runs/hf_b80_seed??.txt > out/runs/hf_summary.txt; sed -n 1,9p out/runs/hf_summary.txt; date -u; grep -n "Monte\|hirsch\|hf_" out/README.md out/proof.md out/summary.json | cut -c1-140

timeout:
300000
````

### TOOL CALL Bash  2026-12-24T00:36:19

````
command:
cd /WORK/PC-9005747/out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt; [ -d __pycache__ ] && rm -r __pycache__; sed -n '/^## Checks/,/^## What stays/p' README.md | head -8 | cut -c1-120; cat log.md | tail -3 | cut -c1-160
````

### TOOL RESULT  2026-12-24T00:39:11

````
[1]   Done                    sh out/src/hf_batch80.sh $s out/runs/hf_b80_seed$s.txt 0 3 1
[2]   Done                    sh out/src/hf_batch80.sh $s out/runs/hf_b80_seed$s.txt 0 3 1
[5]+  Done                    sh out/src/hf_batch80.sh 35 out/runs/hf_b80_seed35.txt 0 3 1
[3]-  Done                    sh out/src/hf_batch80.sh $s out/runs/hf_b80_seed$s.txt 0 3 1
[4]+  Done                    sh out/src/hf_batch80.sh $s out/runs/hf_b80_seed$s.txt 0 3 1
eps=0.0 U=3.0 Delta=1.0   Hartree n=0.2785
  beta=20, dt->0: n=0.3029+-0.0003  A: phase/2pi-n=-0.0019+-0.0003  |S(0)|=1.0211+-0.0025  B: phase/2pi-n=-0.0021+-0.0001  |S(0)|=0.9947+-0.0026 (5 seeds)
  beta=40, dt->0: n=0.3022+-0.0001  A: phase/2pi-n=-0.0014+-0.0001  |S(0)|=1.0037+-0.0009  B: phase/2pi-n=-0.0014+-0.0000  |S(0)|=1.0017+-0.0009 (5 seeds)
  beta=80, dt->0: n=0.3020+-0.0001  A: phase/2pi-n=-0.0012+-0.0000  |S(0)|=1.0001+-0.0016  B: phase/2pi-n=-0.0012+-0.0000  |S(0)|=0.9999+-0.0016 (5 seeds)
eps=-0.6 U=2.5 Delta=0.8   Hartree n=0.3739
  beta=20, dt->0: n=0.3994+-0.0002  A: phase/2pi-n=-0.0159+-0.0008  |S(0)|=1.2251+-0.0167  B: phase/2pi-n=-0.0022+-0.0001  |S(0)|=0.9553+-0.0128 (5 seeds)
  beta=40, dt->0: n=0.3985+-0.0002  A: phase/2pi-n=-0.0033+-0.0002  |S(0)|=0.9747+-0.0065  B: phase/2pi-n=-0.0011+-0.0001  |S(0)|=0.9792+-0.0064 (5 seeds)
  beta=80, dt->0: n=0.3982+-0.0003  A: phase/2pi-n=-0.0005+-0.0001  |S(0)|=0.9997+-0.0052  B: phase/2pi-n=-0.0006+-0.0000  |S(0)|=1.0006+-0.0052 (5 seeds)
control U=0, Delta=0.8, exact G, exact answer 0 and 1:
Thu Dec 24 00:39:11 UTC 2026
out/README.md:31:`src/hirsch_fye.py` is a separate Monte Carlo test at infinite bandwidth without any expansion in $U$ (`src/hf_eval.py` eva
out/proof.md:251:**(a)** The statements at finite $D$ are Lemma 1 and Proposition 13. By Proposition 16 and the expansion of the exponential
out/proof.md:279:*Standard facts used without proof:* the FKG theorem on finite distributive lattices, the existence of monotone couplings (
out/summary.json:8: "checker_note": "verify.py tests the lemmas behind the six claims by exact diagonalization, quadrature and determinants,
````

### TOOL RESULT  2026-12-24T00:39:39

````
exit 0
ALL CLAIMS PASS (numerical tests of the scope stated in each line, not a test of the theorem)
## Checks

`python3 -I verify.py` (numpy, one core, under one minute) prints one line per claim. It is floating point evidence for 

- claim 1 by exact diagonalization, with the control $U<0$, which violates the order,
- claim 2 by diagonalizing chains, with the free spin as control, where the charge difference reaches 1,
- claim 3 only through the operator estimates used in its proof, not through the moment itself,
- claim 4 for random paths of the other spin, with the conjugate phase as control,
- 2026-12-24 00:03 UTC: public issue search repeated, no issue on this problem. Proof structure revised: the forced boundary construction was dropped because of
- 2026-12-24 00:13 UTC: full proof written. Prior-work searches repeated (web, personal pages and Zenodo, general theorem, public issues), nothing on the claim 
- 2026-12-24 00:13 UTC: last public issue search, no issue on this problem and no new comment on the proposal. All six checks pass. Deliverables final.
````

### TOOL CALL Bash  2026-12-24T00:39:50

````
command:
cd /WORK/PC-9005747; export OMP_NUM_THREADS=1
cat > probe/dt.py <<'E'
import sys, glob, numpy as np
from collections import defaultdict
q=lambda f:(15*f[0]-10*f[1]+3*f[2])/8; R=defaultdict(list)
for f in sorted(glob.glob('out/runs/hf_seed1?.txt')+glob.glob('out/runs/hf_b80_seed??.txt')+sys.argv[1:]):
    for l in open(f):
        t=l.split()
        if t[0]=='done': continue
        e,U,D,b=map(float,t[:4]); L=int(t[4]); S=np.array([complex(float(t[i]),float(t[i+1])) for i in (9,12,15)]); z=1-2j*D/q(2j*D/(1-S)); n=float(t[7])
        R[e,b,round(b/L,4)].append((n,(np.angle(z)/2/np.pi)%1-n,abs(z)))
for (e,b) in sorted({k[:2] for k in R}):
    dts=sorted({k[2] for k in R if k[:2]==(e,b)}); m={d:np.mean(R[e,b,d],0) for d in dts}; s={d:np.std(R[e,b,d],0,ddof=1)/np.sqrt(len(R[e,b,d])) for d in dts}
    print(e,b,' '.join(f'dt={d}: {m[d][1]:+.5f}({s[d][1]:.5f})' for d in dts))
    x=np.array(dts)**2; y=np.array([m[d][1] for d in dts]); w=np.array([s[d][1] for d in dts])
    for name,X in (('lin3',np.polyfit(x[:3],y[:3],1)[1]),('two smallest',(x[1]*y[0]-x[0]*y[1])/(x[1]-x[0])),('quad',np.polyfit(x,y,2)[2])): print('    ',name,'%+.5f'%X,end='')
    A=np.linalg.inv(np.vander(x[:3],3,increasing=True))[0]; print('  quad stat err %.5f'%np.sqrt(np.sum((A*w[:3])**2)))
E
python3 -I probe/dt.py
( for s in 41 42 43 44 45; do ( : > out/runs/hf_fine_seed$s.txt; for b in "40 320 1200" "40 480 700"; do python3 -I out/src/hirsch_fye.py 0 3 1 $b $((s*1000+${b#* * })) >> out/runs/hf_fine_seed$s.txt; done; echo done >> out/runs/hf_fine_seed$s.txt ) & done; wait ); date -u; python3 -I probe/dt.py out/runs/hf_fine_seed4?.txt | grep -A1 "^0.0 40"

timeout:
300000
````

### TOOL RESULT  2026-12-24T00:41:46

````
-0.6 20.0 dt=0.1667: -0.00281(0.00007) dt=0.25: -0.00394(0.00020) dt=0.4: -0.00634(0.00014)
     lin3 -0.00217     two smallest -0.00191     quad -0.00181  quad stat err 0.00030
-0.6 40.0 dt=0.1667: -0.00172(0.00004) dt=0.25: -0.00290(0.00011) dt=0.4: -0.00541(0.00009)
     lin3 -0.00106     two smallest -0.00078     quad -0.00068  quad stat err 0.00017
-0.6 80.0 dt=0.1667: -0.00132(0.00004) dt=0.25: -0.00237(0.00003) dt=0.4: -0.00494(0.00003)
     lin3 -0.00061     two smallest -0.00049     quad -0.00044  quad stat err 0.00010
0.0 20.0 dt=0.1667: -0.00434(0.00010) dt=0.25: -0.00786(0.00006) dt=0.4: -0.01601(0.00004)
     lin3 -0.00213     two smallest -0.00153     quad -0.00129  quad stat err 0.00023
0.0 40.0 dt=0.1667: -0.00367(0.00002) dt=0.25: -0.00708(0.00003) dt=0.4: -0.01528(0.00001)
     lin3 -0.00142     two smallest -0.00094     quad -0.00075  quad stat err 0.00005
0.0 80.0 dt=0.1667: -0.00341(0.00003) dt=0.25: -0.00687(0.00002) dt=0.4: -0.01504(0.00001)
     lin3 -0.00118     two smallest -0.00064     quad -0.00043  quad stat err 0.00006
Thu Dec 24 00:41:46 UTC 2026
0.0 40.0 dt=0.0833: -0.00119(0.00006) dt=0.125: -0.00237(0.00004) dt=0.1667: -0.00367(0.00002) dt=0.25: -0.00708(0.00003) dt=0.4: -0.01528(0.00001)
     lin3 -0.00042     two smallest -0.00025     quad -0.00051  quad stat err 0.00016
````

### TOOL CALL Bash  2026-12-24T00:42:18

````
command:
cd /WORK/PC-9005747
python3 -I - <<'E'
s=open('probe/dt.py').read()
s=s.replace("import sys, glob, numpy as np","""# usage: python3 -I hf_dt.py files...   Time step dependence of phase/2pi - n (1/G extrapolation in omega, see hf_stats.py).
# Per parameter set and beta: value (standard error over seeds) at each dt, then three fits in dt^2 to dt = 0:
# linear in the three smallest steps, linear in the two smallest, and quadratic in all steps with the listed statistical error.
import sys, numpy as np""")
s=s.replace("for f in sorted(glob.glob('out/runs/hf_seed1?.txt')+glob.glob('out/runs/hf_b80_seed??.txt')+sys.argv[1:]):","for f in sys.argv[1:]:")
s=s.replace("A=np.linalg.inv(np.vander(x[:3],3,increasing=True))[0]; print('  quad stat err %.5f'%np.sqrt(np.sum((A*w[:3])**2)))","A=np.linalg.pinv(np.vander(x,3,increasing=True))[0]; print('  quad stat err %.5f'%np.sqrt(np.sum((A*w)**2)))")
s=s.replace("print(e,b,","print('eps=%g beta=%g'%(e,b),")
open('out/src/hf_dt.py','w').write(s)
E
F=$(ls out/runs/hf_*seed*.txt | grep -v fine); python3 -I out/src/hf_dt.py out/runs/hf_*seed*.txt | tee out/runs/hf_dt_summary.txt
python3 -I - <<'E'
import json,datetime
p='out/README.md'; s=open(p).read()
a=s.index("`python3 -I verify.py` (numpy"); b=s.index("- claim 1 by exact")
s=s[:a]+"""**`verify.py` is not a test of the theorem.** The theorem rests on the written proof. `python3 -I verify.py` (numpy, one core, under one minute) prints one line per claim, and each line says what was tested. PASS means that these floating point tests passed:

"""+s[b:]
a=s.index("- claim 3 only"); b=s.index("- claim 4 for")
s=s[:a]+"- claim 3: only auxiliary operator bounds used in the proof. The absence of a moment is not tested,\n"+s[b:]
a=s.index("- claim 5 only"); b=s.index("## What stays open")
s=s[:a]+r"""- claim 5: only auxiliary trace bounds used in the proof. The existence of the limits is not tested,
- claim 6: only at $U=0$ and to second order in $U$, with a flipped sign as control.

### Monte Carlo test of the rule without an expansion in $U$

`src/hirsch_fye.py` is a separate Hirsch-Fye simulation at infinite bandwidth. It shares no code with `verify.py`. Let $S=1-2i\Delta G$. The rule predicts $|S(i0^+)|=1$ and phase$/2\pi=n$ at temperature 0. Each entry uses five independent seeds. Errors in brackets are one standard error (statistical only), in units of the last digits.

| $\varepsilon_d,U,\Delta$ | $\beta$ | $n$ | abs $S(0)$ | phase$/2\pi-n$, linear fit in $dt^2$ | same, quadratic fit |
|---|---|---|---|---|---|
| 0, 3, 1 | 20 | 0.3029(3) | 0.9947(26) | -0.0021(1) | -0.0013(2) |
| 0, 3, 1 | 40 | 0.3022(1) | 1.0017(9) | -0.0014(1) | FINE |
| 0, 3, 1 | 80 | 0.3020(1) | 0.9999(16) | -0.0012(1) | -0.0004(1) |
| -0.6, 2.5, 0.8 | 20 | 0.3994(2) | 0.9553(128) | -0.0022(1) | -0.0018(3) |
| -0.6, 2.5, 0.8 | 40 | 0.3985(2) | 0.9792(64) | -0.0011(1) | -0.0007(2) |
| -0.6, 2.5, 0.8 | 80 | 0.3982(3) | 1.0006(52) | -0.0006(1) | -0.0004(1) |

How to read it. For comparison, the Hartree values of $n$ are 0.2785 and 0.3739. At $\beta=80$, $|S(0)|$ agrees with 1 within one standard error at both points. The phase differences are larger than their statistical errors, so the agreement in the phase is not a purely statistical statement. They decrease when the temperature or the time step is lowered. For the first point at $\beta=40$ the values at $dt=0.4,0.25,0.167,0.125,0.083$ are -0.0153, -0.0071, -0.0037, -0.0024, -0.0012, and a linear fit to the two smallest steps gives -0.0003. The remaining difference in the phase, at most 0.0005 at $\beta=80$ after the quadratic fit, is comparable to the spread between the fits. No bound on this systematic error is claimed.

An earlier version of this table was wrong in its method. It extrapolated $\log S$ in frequency, which is singular near a zero of $S$, and gave no error bars. That method misses the exact answer by up to 30 percent at $U=0$. The runs above were first planned with it, and it gave $|S(0)|=0.89\pm0.01$ for the second point after an extrapolation in the temperature. The table now uses the extrapolation of $1/G$, which is exact at $U=0$. The change was made after the first runs were seen. The $\beta=80$ runs were done after this change or were started while it was being tested. `runs/hf_summary.txt` shows both methods and the control. `runs/hf_dt_summary.txt` shows the time step dependence.

To repeat: `sh src/hf_batch.sh SEED OUT`, `sh src/hf_batch80.sh SEED OUT EPS U DELTA`, then `src/hf_stats.py` and `src/hf_dt.py` on the output files. The files `runs/hf_fine_seed*.txt` are direct calls of `src/hirsch_fye.py` with 320 and 480 slices at $\beta=40$.

"""+s[b:]
t=[l for l in open('out/runs/hf_dt_summary.txt')]; i=[k for k,l in enumerate(t) if l.startswith('eps=0 beta=40')][0]
v=t[i+1].split(); q=float(v[v.index('quad')+1]); e=float(v[-1]); s=s.replace("FINE",f"{q:.4f}({max(1,round(e*1e4))}), five steps")
s=s.replace("It is a proof on paper. It has not been formally verified or refereed.","It is a proof on paper. It has not been formally verified or refereed, and a reading of Sections 4 and 5 by an outside expert is advised.")
s=s.replace("The known argument for this rule is Langreth 1966 (reproduced in Georges, C. R. Physique 17, 430 (2016), Appendix B).","The known argument for this rule is Langreth 1966 (Phys. Rev. 150, 516, not opened here, cited after Georges, C. R. Physique 17, 430 (2016), Appendix B).")
open(p,'w').write(s)
p='out/summary.json'; d=json.load(open(p))
d["checker_note"]="verify.py is not a test of the theorem, which rests on the written proof (not formally verified or refereed). It tests the lemmas behind claims 1, 2 and 4, only auxiliary bounds for claims 3 and 5, and the rule itself only at U = 0 and to second order in U, with negative controls. A separate Monte Carlo test at two interacting points gives |S(0)| = 1 within one standard error at beta = 80 and phase/2pi - n of at most 0.0005 after a quadratic fit in the time step, with systematic errors not bounded."
d["notes"]=[n for n in d["notes"]]+["Status: proof on paper, not formally verified or refereed. Langreth 1966 was not opened."]
json.dump(d,open(p,'w'),indent=1)
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
open('out/log.md','a').write(f"""- {now}: revision after the report. No claim changed. Proof: Section 5.1 now names the filled Fermi sea for the added modes. The pull-through formulas of Lemma 9 are extended by continuity to square integrable f up to the band edge. Proposition 2 has explicit intermediate time slices with one bond each. Lemma 5 is reordered into steps (a) to (e), with the variance bound for the state with an impurity level before its use. The kernel bound in Lemma 12 and the trace norm bound in Section 5.4 are written out.
- {now}: checker: each line now states its scope, and the header says that it is not a test of the theorem. Rerun, all six pass.
- {now}: Monte Carlo test redone with five seeds, three temperatures and up to five time steps. Dead end found: the earlier table extrapolated log S, which is singular near a zero of S. With error bars this gave |S(0)| = 0.89 +- 0.01 at the second point. The same method fails at U = 0, where the answer is exact. It was replaced by the extrapolation of 1/G, and the old table was withdrawn. A phase difference of -0.0012 at the first point that did not vanish with temperature was traced to the time step fit by runs with finer steps.
""")
E
grep -n ';' out/README.md out/summary.json out/log.md out/proof.md out/sources.md; grep -n "five steps\|FINE" out/README.md; grep -rn -i "notes_review.md\|notes_plan.md\|notes_statement.md\|notes.md\|user" out | head -3; python3 -I -c "import json;json.load(open('out/summary.json'))"; cat out/runs/hf_dt_summary.txt | grep -A1 beta=80; tail -1 out/check_output.txt; [ out/check_output.txt -nt out/verify.py ] && echo fresh; python3 -I /TOOLS/list_issues.py PC-9005747 | tail -1; ls out out/src; du -sh out
````

### TOOL RESULT  2026-12-24T00:42:19

````
eps=-0.6 beta=20 dt=0.1667: -0.00281(0.00007) dt=0.25: -0.00394(0.00020) dt=0.4: -0.00634(0.00014)
     lin3 -0.00217     two smallest -0.00191     quad -0.00181  quad stat err 0.00030
eps=-0.6 beta=40 dt=0.1667: -0.00172(0.00004) dt=0.25: -0.00290(0.00011) dt=0.4: -0.00541(0.00009)
     lin3 -0.00106     two smallest -0.00078     quad -0.00068  quad stat err 0.00017
eps=-0.6 beta=80 dt=0.1667: -0.00132(0.00004) dt=0.25: -0.00237(0.00003) dt=0.4: -0.00494(0.00003)
     lin3 -0.00061     two smallest -0.00049     quad -0.00044  quad stat err 0.00010
eps=0 beta=20 dt=0.1667: -0.00434(0.00010) dt=0.25: -0.00786(0.00006) dt=0.4: -0.01601(0.00004)
     lin3 -0.00213     two smallest -0.00153     quad -0.00129  quad stat err 0.00023
eps=0 beta=40 dt=0.0833: -0.00119(0.00006) dt=0.125: -0.00237(0.00004) dt=0.1667: -0.00367(0.00002) dt=0.25: -0.00708(0.00003) dt=0.4: -0.01528(0.00001)
     lin3 -0.00042     two smallest -0.00025     quad -0.00051  quad stat err 0.00005
eps=0 beta=80 dt=0.1667: -0.00341(0.00003) dt=0.25: -0.00687(0.00002) dt=0.4: -0.01504(0.00001)
     lin3 -0.00118     two smallest -0.00064     quad -0.00043  quad stat err 0.00006
38:| 0, 3, 1 | 40 | 0.3022(1) | 1.0017(9) | -0.0014(1) | -0.0005(1), five steps |
eps=-0.6 beta=80 dt=0.1667: -0.00132(0.00004) dt=0.25: -0.00237(0.00003) dt=0.4: -0.00494(0.00003)
     lin3 -0.00061     two smallest -0.00049     quad -0.00044  quad stat err 0.00010
--
eps=0 beta=80 dt=0.1667: -0.00341(0.00003) dt=0.25: -0.00687(0.00002) dt=0.4: -0.01504(0.00001)
     lin3 -0.00118     two smallest -0.00064     quad -0.00043  quad stat err 0.00006
ALL CLAIMS PASS (numerical tests of the scope stated in each line, not a test of the theorem)
fresh
0 issue(s) name PC-9005747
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
hf_batch.sh
hf_batch80.sh
hf_dt.py
hf_stats.py
hirsch_fye.py
224K	out
````

### TOOL CALL Bash  2026-12-24T00:42:25

````
command:
cd /WORK/PC-9005747; grep -c 'tag{3.2}' out/proof.md; grep -n "filled Fermi sea\|up to the band edge\|m+1\$ intermediate\|(e) \*One insertion" out/proof.md | cut -c1-90; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'): public issue search repeated, no issue on this problem. Deliverables final." >> out/log.md; echo "# $(date -u): all 7 points of review fixed, MC redone with 1/G extrapolation, verdict [setup value]" >> notes.md
````

### TOOL RESULT  2026-12-24T00:42:25

````
1
44:*Proof.* *Discretization.* Take $L$ finite and number the bonds of both chains $1,\dots
83:(e) *One insertion.* In the state with projection $P_e$ the vectors $\psi=e^{-TK}d\Omeg
125:**5.1 Limit state.** By compactness $D_n\to D\in[D_0,\infty]$. Let $\mathcal A$ be the
144:*Proof.* The off-diagonal blocks are clear since $\|c^*_\downarrow\mathcal Ec_\uparrow
````

## ASSISTANT  2026-12-24T00:42:31

All seven points in the review are fixed, and none of them changed a claim. I reran the checker and all six lines pass.

**Proof (points 1 to 4)**
- **Section 5.1:** it now says that the added modes carry the filled Fermi sea.
- **Lemma 9:** its formulas are extended by continuity up to the band edge.
- **Proposition 2:** the intermediate time slices, with one bond each, are now explicit.
- **Lemma 5:** the steps now come in the order they are used, with the variance bound first.
- **Extra detail:** I also wrote out two estimates the reviewer had only read, the kernel bound in Lemma 12 and the trace norm bound in Section 5.4.

**Checker scope (point 5)**
- The checker is not a test of the theorem, and its output, the README and `summary.json` now say so.
- Claims 3 and 5 test only auxiliary bounds. Claim 6 tests only U = 0 and second order in U.

**Monte Carlo table (point 6)**
- **The old table was flawed:** its frequency extrapolation is wrong by up to 30% at U = 0, where the exact answer is known. With error bars, it gave |S(0)| = 0.89 ± 0.01 at the second point, where the rule predicts 1.
- **Replacement:** I switched to an extrapolation that is exact at U = 0, after seeing the first results. The README and log say this.
- **|S(0)|:** at the lowest temperature it is 0.9999 ± 0.0016 and 1.0006 ± 0.0052 at the two points, in agreement with the rule.
- **Phase:** it differs from the predicted value by about 0.0004, which is more than the statistical error. The difference shrinks with smaller time steps and lower temperature, but I have no bound on the remaining systematic error.

**Langreth 1966 (point 7)**
- The note that the paper was not opened stays, and it is now also in `summary.json`.

The result still rests on a written proof that has not been refereed or formally verified. The README now passes on the reviewer's advice to have an outside expert read Sections 4 and 5. A new search of the public issues found nothing on this problem.

Done.
