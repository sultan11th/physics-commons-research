# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91260. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T11:49:32 to 2026-12-28T12:14:41.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T11:49:32

[Instruction text removed. It starts the work on PC-91260 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T11:49:35

````
command:
cd /WORK/PC-9011289; date -u; ls -la . input out dl 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9011289 | head -40; cat [agent-state path redacted] 2>/dev/null | head
````

### TOOL CALL Bash  2026-12-28T11:49:36

````
command:
cd /WORK/PC-9011289; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-28T11:49:36

````
Mon Dec 28 11:49:35 UTC 2026
.:
total 124
drwxrwxr-x    7 user user  4096 Dec 28 11:49 .
drwxrwxr-x 1093 user user 36864 Dec 28 11:49 ..
-rw-rw-r--    1 user user  7182 Dec 28 11:39 notes_statement.md
-rw-rw-r--    1 user user  2963 Dec 28 11:43 code_search.md
drwxrwxr-x    5 user user  4096 Dec 28 11:46 dl
drwxrwxr-x    2 user user  4096 Dec 28 11:32 input
drwxrwxr-x    2 user user  4096 Dec 28 11:39 out
-rw-rw-r--    1 user user  4349 Dec 28 11:39 notes_plan.md
-rw-rw-r--    1 user user  5391 Dec 28 11:49 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 11:38 probe
drwxrwxr-x    2 user user  4096 Dec 28 11:48 runs

dl:
total 20
drwxrwxr-x 5 user user 4096 Dec 28 11:46 .
drwxrwxr-x 7 user user 4096 Dec 28 11:49 ..
drwxrwxr-x 2 user user 4096 Dec 28 11:46 gh
drwxrwxr-x 2 user user 4096 Dec 28 11:48 ofarrell
drwxrwxr-x 2 user user 4096 Dec 28 11:47 zen

input:
total 80
drwxrwxr-x 2 user user  4096 Dec 28 11:32 .
drwxrwxr-x 7 user user  4096 Dec 28 11:49 ..
-rw-rw-r-- 1 user user     2 Dec 28 11:32 accepted_results.json
-rw-rw-r-- 1 user user  6714 Dec 28 11:32 problem.json
-rw-rw-r-- 1 user user  1028 Dec 28 11:32 proposal_comments.md
-rw-rw-r-- 1 user user 46741 Dec 28 11:32 proposal_issue.md
-rw-rw-r-- 1 user user    70 Dec 28 11:32 related_index.md
-rw-rw-r-- 1 user user     2 Dec 28 11:32 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 11:39 .
drwxrwxr-x 7 user user 4096 Dec 28 11:49 ..
-rw-rw-r-- 1 user user  790 Dec 28 11:49 log.md
-rw-rw-r-- 1 user user 1461 Dec 28 11:49 sources.md
   73  1381  7182 notes_statement.md
   19   104  2963 code_search.md
   56   753  4349 notes_plan.md
   42   826  5391 notes_literature.md
    0     1     2 input/accepted_results.json
    8   724  6714 input/problem.json
   16   173  1028 input/proposal_comments.md
  159  5190 46741 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  531 11564 88991 total
0 issue(s) name PC-9011289
````

### TOOL RESULT  2026-12-28T11:49:36

````
[setup line removed]

## Main target
Theorem (answer YES). There is a finite tuple f in A_poly = R[X, 1/n]^{G_tot} such that for every compact K in X32+, every G_tot-invariant
e in C^1(X32+) and every eps > 0 some polynomial psi has ||psi(f) - e||_{C^1(K)} <= eps. The preparation produced a proof sketch of the
whole statement (notes_statement.md). It has been checked by hand once and numerically in parts. It is not yet written out in full.

## What counts as settled
A complete self-contained proof of YES, on all compact K including m = 0 and |m| = n, in C^1, with a proved finite f. Existence of f is
enough by the proposal. C^0 only, interior only, or separation only does not count.

## Routes
Route A (YES, preferred). Four steps.
1. Interior: for det rho > 0 every invariant is a C^1 function of (rho, grad n, Dm, S), S = det(rho) T_cov, modulo a compact group. Known
   (Hilbert, polynomial C^1 density, averaging). The functions used here are cut off at det rho >= c, so they extend by zero. Routine.
2. Boundary rigidity: continuity of the gradient along gauge parameters d = s/t (rho = diag(N, t^2)) forces the boundary gradient into
   a small explicit form. Was the hard step. Argument found, to be written with care.
3. Matching: n, |grad n|^2, tau-tilde, det rho, Tr S, grad n . grad det rho realize every such boundary gradient. Routine.
4. Cutoff: the remainder vanishes on the boundary with gradient <= eps there. Cut it with chi(omega/delta), where
   omega^2 = det^2 + |grad det|^2 + |m x Dm|^2 is smooth and comparable to the distance to the boundary along a slice. On compacts
   omega <= C sqrt(det), so what is left lives at det >= c and step 1 applies. Routine once 2 is done.
Route B (NO by a boundary gradient outside the span of the feature gradients). Closed by step 2: no such gradient exists.
Route C (NO by a non-affine profile det * h(T_cov)). Closed: such functions are not C^1 (probe 1, part 4).

## Probe
- probe/probe1.py, runs/probe1.log. Listed features are invariant to 1.6e-13 (gauge, rotation, time reversal). At saturated points
  the features vanishing there have gradient only along rho_22 and Re X_22, as step 2 predicts. tau-tilde = 2 T_uu + (3/8)|grad n|^2/n
  there. max omega/sqrt(det) = 2.69 on 4000 samples (n = 1, tau = 1/2). det * Tr T_cov^2 has path-dependent gradient limits (1.16, 1.144, 0.91).
- probe/probe3.py, runs/probe3_*.log. For a C^1 invariant with rapid oscillation in T_cov, gradient, |e|/omega and the gradient after cutoff
  all fall together (1.9 to 0.06, 0.30 to 0.0096, 2.0 to 0.068 for delta 1e-1 to 1e-4).
- probe/probe2.py used exponent 1.2, which is not C^1 (its gradient grows like t^{-0.1}). That run is a dead end, not evidence against the claim.
- No counterexample found. The numerics support the steps. They do not prove them.

## The bar
- No earlier answer: no related issue, no accepted result, and two web searches found nothing on this question.
- The proposal itself proves YES on compacts inside |m| < n (item 4) and lists the rank data. That part is not new.
- Closest general theory: approximation by invariant polynomials for compact or linearly reductive groups (arXiv:2104.12733, Sec. 4).
- Schwarz 1975 and Dufresne-Kohls 2010 are cited by the proposal. They were not opened here.

## Open statement
None found for the exact question in the literature. General version, arXiv:2104.12733, Sec. 7: "Although proved for complex-valued functions
invariant under linearly reductive groups over C and real-valued functions invariant under compact groups over R, the case of a general group is yet
to be solved." (C and R are blackboard letters in the source.) The proposal itself calls the boundary case "completely open".

## Risks
- A gap in step 2 at edges: T_uu = 0, grad n = 0, or the sweep of T_ud and T_dd. Continuity seems to cover them. Write each case.
- The proposal is pending. It may be rejected or reworded.
- A reviewer may call it soft analysis. An explicit gen
[... 348 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:49:36

````
command:
cd /WORK/PC-9011289; head -c 16000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-28T11:49:36

````
# Brief: PC-9011289 (proposal 11289, pending). Target: prove YES.

## Exact statement (input/proposal_issue.md, "Exact realizable 1-jet domain" to "Question")
X = (rho, X_1, X_2, X_3, tau) in R^32. rho = (n + m.sigma)/2 and tau are Hermitian 2x2. X_nu is complex 2x2 with X_nu + X_nu^+ = d_nu rho.
rho = P P^+, X_nu = Q_nu P^+, tau = 1/2 sum Q_nu Q_nu^+.
X32+ (n > 0): (i) rho >= 0, (ii) ker rho in ker X_nu, (iii) T_cov = tau - 1/2 sum X_nu rho^+ X_nu^+ >= 0 (rho^+ pseudo-inverse here).
Gauge: rho -> U rho U^+, X_nu -> U (X_nu + i g_nu rho) U^+, tau -> U [tau + 1/2 sum (i g X^+ - i X g + g rho g)] U^+, g_nu Hermitian.
SO(3)_orb rotates the index nu. Time reversal: M -> sigma_y M^* sigma_y on every block.
A_poly = R[X, 1/n]^{G_tot}. C^1(X32+)^{G_tot}: invariant on X32+, with a C^1 extension to an open neighbourhood in {n > 0}.
||h||_{C^1(K)} = sup|h| + sup|grad_X h|_2.
QUESTION: is there a finite f in A_poly^D such that for every compact K in X32+, every e in C^1(X32+)^{G_tot}, every eps > 0, a polynomial psi
gives ||psi(f) - e||_{C^1(K)} <= eps? Success for YES: f explicit or proved to exist, full proof, all K (m = 0 and |m| = n included).
Interior density makes grad e unique on X32+ (proposal item 1). X32+ is closed in {n > 0}.

## Features (all in A_poly, invariance checked to 1.6e-13)
S = det(rho) tau - 1/2 sum X adj(rho) X^+ (= det(rho) T_cov inside). D_nu m = d_nu m + (2/n) J_nu x m.
grad det = (n grad n - m . Dm)/2 (vector in nu).
tautilde = tau - |j|^2/2n + m.tauvec/n - |J|^2/2n + |grad m|^2/8n.
f := 1/n, tautilde, and Hilbert generators of R[rho, grad n, Dm, S]^{K_cpt}, K_cpt = SO(3)_orb x SO(3)_spin x Z_2^T acting linearly on V' = R^20.
It contains n, det rho, |grad n|^2, Tr S, grad n . grad det, |m x Dm|^2 (as polynomials in f).

## Proof sketch
Coordinates near |m| = n (spin frame along m, after bounded gauge moves): rho = diag(N, t^2), X = [[x0, t q1],[0, t(p + i s)]], x0, p, s in R^3,
q1 in C^3, T = T_cov >= 0. Here tau = T + 1/2 x x^+/N + 1/2 q q^+, q = (q1, p + i s). The gauge g = diag(0, d), d = -s/t, removes s and leaves
rho, x0, q1, p, T fixed. So s is pure gauge, with parameter that blows up as t -> 0. It stays bounded because |q|^2 <= 2 Tr tau.
Boundary point X0: rho = diag(N,0), X = [[x0,0],[0,0]], tau = Tb + 1/2 x x^+/N. The sequence above tends to X0 with Tb = T + 1/2 q q^+.
Changing s with T, q1, p fixed gives Tb_ud -> Tb_ud - (i/2) q1.s and Tb_dd -> Tb_dd + |s|^2/2 (from s = 0). Tb_uu is fixed.

Step A (values). By continuity e(X0) does not change under these moves, so on the boundary e = e_b(N, |x0|^2, Tb_uu), e_b in C^1.
 If Tb_uu = 0 then Tb_ud = 0. Subtract e_b(n, |grad n|^2, tautilde-combination). On the boundary tautilde = 2 Tb_uu + (3/8)|grad n|^2/n (numerical,
 derive it) and grad n = 2 x0. This composite is a C^1 function of features, so polynomials in f approximate it. Now e = 0 on the boundary.
Step B (gradient at X0). e = 0 on the boundary, so the gradient vanishes on tangent directions (N, x, tau, spin rotations). What is left:
 r = d/d rho_22, beta_nu for X_22, alpha_nu for X_12 (a complex covector, spin charged).
 B1. The stabilizer g = diag(0,d) of X0 acts on normal directions by dX_22 = i d d(rho_22). Invariance gives Im beta = 0.
 B2. Pull back the gradient by d = s/t and let t -> 0. alpha_nu(Tb^s) = lim(alpha'_nu + s_nu kappa_t), kappa_t scalar and independent of s.
     The only orbital vector at X0 is x0, so alpha is parallel to x0. Take s orthogonal to x0: kappa -> 0. Then alpha does not change under the moves,
     so it depends on Tb_uu only, and spin charge forces alpha = 0. If x0 = 0 then alpha = 0 at once.
 B3. Re beta is unchanged by the moves, so beta = B(N,|x0|^2,Tb_uu) x0 with beta continuous.
 B4. r(Tb^s) = lim(a_t + b_t.s + c_t|s|^2/2), a quadratic with isotropic second part. Take Re q1, Im q1 independent (needs Tb_uu > 0). s orthogonal
     to both gives slope c in Tb_dd. q1.s covers C, so the slope r1 does not depend on Tb_ud. Then r - r1 Tb_dd is affine in Tb_ud and
   
[... 8581 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:49:39

````
command:
cd /WORK/PC-9011289; grep -n '^#' input/proposal_issue.md; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
print({k:(v if len(str(v))<200 else str(v)[:3500]) for k,v in d.items()})"; cat out/log.md out/sources.md; cat input/proposal_comments.md | head -c 1100
````

### TOOL RESULT  2026-12-28T11:49:39

````
1:# [New problem] On the realizable 1-jet SCDFT+MGGA domain {n > 0, |m| <= n}, does a finite n^{-k}-rational U(1)×SU(2)- and SO(3)×Z_2^T-invariant basis C^1-approximate every G_tot-invariant C^1 energy density on compact subsets?
3:### Field
7:### Statement
71:### Best known result
87:### Why it matters
91:### How an answer can be checked
98:### Sources
135:### Materials
139:### Tools used
143:### AI trajectory
147:### Contributors
151:### Confirmation
156:### Credit consent
{'no': 9011289, 'id': 'PC-9011289', 'title': '[New problem] On the realizable 1-jet SCDFT+MGGA domain {n > 0, |m| <= n}, does a finite n^{-k}-rational U(1)×SU(2)- and SO(3)×Z_2^T-invariant basis C^1-approximate every G_tot-invariant C^1 energy density on compact subsets?', 'type': 'pending proposal', 'proposal_issue': 11289, 'note': 'Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.', 'statement': "### Field\n\nMachine-learning density-functional theory and mathematical physics of noncollinear magnetism (equivariant neural exchange-correlation functionals, spin-current DFT, spin-orbit coupling, local $U(1)\\times SU(2)$ gauge covariance, zero-net-torque conservation, Kramers degeneracy, non-reductive invariant theory)\n\n### Statement\n\n**Physical motivation: local gauge covariance, zero-net-torque conservation, and Kramers degeneracy in neural XC functionals.** State-of-the-art nonlocal deep-learning exchange-correlation (XC) functionals such as EG-XC (Gao, Eberhard, and Günnemann 2025) and Skala (Luise et al. 2026)—alongside $E(3)$-equivariant DFT Hamiltonian networks such as DeepH-E3 (Gong et al. 2023)—achieve remarkable accuracy using $SO(3)$- or $E(3)$-equivariant architectures, yet existing neural XC functionals operate on scalar or collinear spin densities $(n_\\uparrow, n_\\downarrow, \\nabla n_\\uparrow, \\nabla n_\\downarrow, \\tau_\\uparrow, \\tau_\\downarrow)$ rather than the full noncollinear two-component spin-current DFT (SCDFT) variables needed for spin-orbit coupling (SOC), chiral magnets, and spin dynamics. Conversely, hand-crafted noncollinear approximations face a sharp tension between exact symmetries and noncollinear physics:\n\n1. *Source-free projected SDFT fields break global spin-rotation invariance and zero-net-torque conservation.* Enforcing $\\nabla\\cdot\\mathbf{B}_{\\mathrm{xc}} = 0$ (Sharma et al. 2018; Moore et al. 2025) empirically improves noncollinear ground states, yet Livshits and Baer (2026) proved that no differentiable functional $E_{\\mathrm{xc}}[n, \\vec{m}]$ obeying global $SO(3)$ spin-rotation invariance can yield a source-free $\\mathbf{B}_{\\mathrm{xc}}$ identically (unless $\\mathbf{B}_{\\mathrm{xc}}$ is uniform or zero), producing $\\sim 1\\,\\mathrm{eV}$ rigid-rotation errors and $175\\,\\mathrm{meV}$ spurious magnetic anisotropy on $\\mathrm{Mn}_2$. In the dynamical regime, Bologa and Ullrich (2024) showed that the source-free construction violates Larmor's theorem and turns ferromagnetic magnon dispersions linear in $q$ rather than quadratic.\n2. *Local $U(1)\\times SU(2)$-invariant SCDFT meta-GGAs restore exact torque balance and Kramers degeneracy, but current forms use restricted scalar ingredients.* Within two-component generalized Kohn–Sham (GKS) SCDFT (Vignale and Rasolt 1987, 1988; Bencheikh 2003; Pittalis, Vignale, and Eich 2017; Desmarais et al. 2024a, 2024b, 2024c, 2025, 2026; Huebsch, Tran, and Marsman 2026), exact local $U(1)\\times SU(2)$ gauge invariance constrains the XC torque density so that adiabatic spin dynamics involves only physical currents and spin torques (Desmarais et al. 2026), while global $SO(3)\\times\\mathbb{Z}_2^T$ invariance guarantees zero net XC torque and exact Kramers doubling at time-reversal-invariant states. However, existing noncollinear SCDFT functionals (`JSCAN`, `NCMSCAN`, `LFNCBR89-NCCS`) all depend on the paramagnetic spin current $\\vec{\\mathbf{J}}_\\nu$ solely through $|\\vec{\\math
[... 3800 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:49:39

````
command:
cd /WORK/PC-9011289; cat -n input/proposal_issue.md | cut -c1-2500 | sed -n '1,75p'
````

### TOOL RESULT  2026-12-28T11:49:39

````
1	# [New problem] On the realizable 1-jet SCDFT+MGGA domain {n > 0, |m| <= n}, does a finite n^{-k}-rational U(1)×SU(2)- and SO(3)×Z_2^T-invariant basis C^1-approximate every G_tot-invariant C^1 energy density on compact subsets?
     2	
     3	### Field
     4	
     5	Machine-learning density-functional theory and mathematical physics of noncollinear magnetism (equivariant neural exchange-correlation functionals, spin-current DFT, spin-orbit coupling, local $U(1)\times SU(2)$ gauge covariance, zero-net-torque conservation, Kramers degeneracy, non-reductive invariant theory)
     6	
     7	### Statement
     8	
     9	**Physical motivation: local gauge covariance, zero-net-torque conservation, and Kramers degeneracy in neural XC functionals.** State-of-the-art nonlocal deep-learning exchange-correlation (XC) functionals such as EG-XC (Gao, Eberhard, and Günnemann 2025) and Skala (Luise et al. 2026)—alongside $E(3)$-equivariant DFT Hamiltonian networks such as DeepH-E3 (Gong et al. 2023)—achieve remarkable accuracy using $SO(3)$- or $E(3)$-equivariant architectures, yet existing neural XC functionals operate on scalar or collinear spin densities $(n_\uparrow, n_\downarrow, \nabla n_\uparrow, \nabla n_\downarrow, \tau_\uparrow, \tau_\downarrow)$ rather than the full noncollinear two-component spin-current DFT (SCDFT) variables needed for spin-orbit coupling (SOC), chiral magnets, and spin dynamics. Conversely, hand-crafted noncollinear approximations face a sharp tension between exact symmetries and noncollinear physics:
    10	
    11	1. *Source-free projected SDFT fields break global spin-rotation invariance and zero-net-torque conservation.* Enforcing $\nabla\cdot\mathbf{B}_{\mathrm{xc}} = 0$ (Sharma et al. 2018; Moore et al. 2025) empirically improves noncollinear ground states, yet Livshits and Baer (2026) proved that no differentiable functional $E_{\mathrm{xc}}[n, \vec{m}]$ obeying global $SO(3)$ spin-rotation invariance can yield a source-free $\mathbf{B}_{\mathrm{xc}}$ identically (unless $\mathbf{B}_{\mathrm{xc}}$ is uniform or zero), producing $\sim 1\,\mathrm{eV}$ rigid-rotation errors and $175\,\mathrm{meV}$ spurious magnetic anisotropy on $\mathrm{Mn}_2$. In the dynamical regime, Bologa and Ullrich (2024) showed that the source-free construction violates Larmor's theorem and turns ferromagnetic magnon dispersions linear in $q$ rather than quadratic.
    12	2. *Local $U(1)\times SU(2)$-invariant SCDFT meta-GGAs restore exact torque balance and Kramers degeneracy, but current forms use restricted scalar ingredients.* Within two-component generalized Kohn–Sham (GKS) SCDFT (Vignale and Rasolt 1987, 1988; Bencheikh 2003; Pittalis, Vignale, and Eich 2017; Desmarais et al. 2024a, 2024b, 2024c, 2025, 2026; Huebsch, Tran, and Marsman 2026), exact local $U(1)\times SU(2)$ gauge invariance constrains the XC torque density so that adiabatic spin dynamics involves only physical currents and spin torques (Desmarais et al. 2026), while global $SO(3)\times\mathbb{Z}_2^T$ invariance guarantees zero net XC torque and exact Kramers doubling at time-reversal-invariant states. However, existing noncollinear SCDFT functionals (`JSCAN`, `NCMSCAN`, `LFNCBR89-NCCS`) all depend on the paramagnetic spin current $\vec{\mathbf{J}}_\nu$ solely through $|\vec{\mathbf{J}}|^2$, enforcing $\vec{J}_\nu\times\vec{A}_{\mathrm{xc},\nu} = \vec{0}$ pointwise, and in the 2026 VASP benchmark (Huebsch et al. 2026) do not uniformly outperform locally collinear functionals across equilibrium volumes, band gaps, and local moments. Meanwhile, locally collinear extensions suffer low-spin derivative singularities (Gaul 2026).
    13	
    14	When designing expressive **$SO(3)\times\mathbb{Z}_2^T$-equivariant neural meta-GGA XC functionals** $E_{\mathrm{xc}}^\theta[\Phi] = \int_\Omega \psi_\theta(\mathbf{f}(X[\Phi](\mathbf{r})))\,d^3r$ (in Hartree atomic units $\hbar = m_e = e = 1$), feeding a *finite* basis $\mathbf{f} = (f_1, \dots, f_D)$ of globally smooth ($n^{
[... 20587 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:53:13

````
command:
cd /WORK/PC-9011289; cat > notes.md <<'E'
# notes (session start 2026-12-28 11:49Z)
Own re-derivation of all steps by hand OK (no gap). Simplifications over brief:
- A = (Tr(rho tau) + 1/2 Re sum Tr X_nu^2 - |grad n|^2/4)/n is invariant, = Tb_uu on boundary. (replaces tautilde)
- L_nu = rho X_nu + X_nu^+ rho is shift invariant, polynomial. Use W=(rho,L,S) dim 20. Section X#=1/2 rho^-1 L.
- d_nu = 2 Re Tr(adj(rho) X_nu), G = grad n . d. f = {1/n, A, |grad n|^2, G} + Hilbert gens of R[W]^{Kcpt}.
- explicit gens via FFT SO(3) twice: orb: |l0|^2,y=M^T l0,C=M^T M,detM,c=cof(M)^T l0. spin: tr C^k, v C^k w, det[C^i v,C^j w,C^k u], v in m,s,y,c.
- brief says B(N,|x0|^2,a) continuous: not needed/false at x0=0 maybe. Approximate the equivariant field beta by polynomials and average.
- e1 = E(n,grad n/2,A), extend E to a<0 by 2E(0)-E(|a|). exactly equal e on boundary.
- cutoff: enlarge K to K1 (nbhd in X32+) so gradients agree. omega^2 = det^2+|d|^2+sum|m x l_nu|^2.
E
python3 -V; python3 -I -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; /TOOLS/python3 -I -c "import sys,numpy;print(sys.version,numpy.__version__)"; nproc; echo "- $(date -u +%FT%TZ) Re-derived the whole argument by hand. Found simpler invariants L and A. Started the checker." >> out/log.md
````

### TOOL RESULT  2026-12-28T11:53:13

````
Python 3.12.9
2.3.4 1.16.3 1.14.0 1.4.1
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.5.5
1
````

### TOOL CALL Bash  2026-12-28T11:55:06

````
command:
cd /WORK/PC-9011289; mkdir -p out/runs; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the C^1 density theorem on the realizable 1-jet domain X32+.

Run: python3 -I verify.py      (about one minute, needs numpy)
Exact parts use fractions.Fraction or arithmetic modulo a prime.
Coordinates of X (32 reals):
  0..3   rho_11, rho_22, Re rho_12, Im rho_12
  4+8k.. X_k entries 11,12,21,22 as (Re, Im) pairs, k = 0,1,2
  28..31 tau_11, tau_22, Re tau_12, Im tau_12
Every PASS line says what the program tests. The theorem itself rests on proof.md.
"""
import itertools
import random
import sys
from fractions import Fraction as F

import numpy as np

random.seed(20261228)
NV = 32
OK = {}


def record(k, cond, what):
    OK.setdefault(k, True)
    if not cond:
        OK[k] = False
        print("   FAILED:", what)


# ---------------------------------------------------------------- dual numbers
class Dual:
    """value and gradient, over any field"""
    __slots__ = ("v", "g")

    def __init__(self, v, g):
        self.v, self.g = v, g

    def __add__(s, o):
        if isinstance(o, Dual):
            return Dual(s.v + o.v, [a + b for a, b in zip(s.g, o.g)])
        return Dual(s.v + o, s.g)
    __radd__ = __add__

    def __neg__(s):
        return Dual(-s.v, [-a for a in s.g])

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, Dual):
            a, b = s.v, o.v
            return Dual(a * b, [(a * y if y else 0) + (b * x if x else 0) for x, y in zip(s.g, o.g)])
        return Dual(s.v * o, [a * o for a in s.g])
    __rmul__ = __mul__

    def inv(s):
        w = 1 / s.v
        return Dual(w, [-w * w * a for a in s.g])


def inv(x):
    return x.inv() if isinstance(x, Dual) else 1 / x


def seed(vals):
    k = len(vals)
    return [Dual(v, [1 if i == j else 0 for j in range(k)]) for i, v in enumerate(vals)]


# ------------------------------------------------------- 2x2 complex matrices
# a matrix is ((a,b),(c,d)) with entries (re, im)
def cm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def ca(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mm(A, B):
    return [[ca(cm(A[i][0], B[0][j]), cm(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]


def ma(A, B):
    return [[ca(A[i][j], B[i][j]) for j in range(2)] for i in range(2)]


def ms(c, A):
    return [[(c * A[i][j][0], c * A[i][j][1]) for j in range(2)] for i in range(2)]


def mi(A):   # i*A
    return [[(-A[i][j][1], A[i][j][0]) for j in range(2)] for i in range(2)]


def dag(A):
    return [[(A[j][i][0], -A[j][i][1]) for j in range(2)] for i in range(2)]


def adj(A):
    return [[A[1][1], (-A[0][1][0], -A[0][1][1])], [(-A[1][0][0], -A[1][0][1]), A[0][0]]]


def tr(A):
    return ca(A[0][0], A[1][1])


def herm(a, c, br, bi):
    return [[(a, 0), (br, bi)], [(br, -bi), (c, 0)]]


def pauli(H):   # H = (h0 + h.sigma)/2
    return H[0][0][0] + H[1][1][0], [2 * H[0][1][0], -2 * H[0][1][1], H[0][0][0] - H[1][1][0]]


def unpack(x):
    rho = herm(*x[0:4])
    X = []
    for k in range(3):
        y = x[4 + 8 * k: 12 + 8 * k]
        X.append([[(y[0], y[1]), (y[2], y[3])], [(y[4], y[5]), (y[6], y[7])]])
    return rho, X, herm(*x[28:32])


def pack(rho, X, tau):
    def h(H):
        return [H[0][0][0], H[1][1][0], H[0][1][0], H[0][1][1]]
    out = h(rho)
    for M in X:
        for i in range(2):
            for j in range(2):
                out += [M[i][j][0], M[i][j][1]]
    return out + h(tau)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def det3(a, b, c):
    return dot(a, cross(b, c))


# ------------------------------------------------------------------- features
HALF, QUART = F(1, 2), F(1, 4)


def core(x):
    """n, det, grad n, d, L_nu, S, A, G from the 32 coordinates"""
    rho, X, tau = unpack(x)
    n = rho[0][0][0] + rho[1][1][0]
    detr = rho[0][0][0] * rho[1][1][0] - (rho[0][1][0] * rho[0][1][0] + rho[0][1][1] * rho[0][1][1])
    ar = adj(rho)
    gn = [2 * tr(M)[0] for M in X]
    d = [2 * tr(mm(ar, M))[0] for M in X]
    L = [ma(mm(rho, M), dag(mm(rho, M))) for M in X]
    S = ms(detr, tau)
    B = tr(mm(rho, tau))[0]
    for M in X:
        S = ma(S, ms(-HALF, mm(mm(M, ar), dag(M))))
        B = B + HALF * tr(mm(M, M))[0]
    ni = inv(n)
    A = (B - QUART * dot(gn, gn)) * ni
    return dict(n=n, det=detr, gn=gn, d=d, L=L, S=S, A=A, G=dot(gn, d), ni=ni, gn2=dot(gn, gn))


def wpoint(c, rho):
    """coordinates of W: n, m, l0 (orbital vector), M (rows orbital, columns spin), s0, s"""
    n, m = pauli(rho)
    lp = [pauli(L) for L in c["L"]]
    s0, s = pauli(c["S"])
    return n, m, [q[0] for q in lp], [q[1] for q in lp], s0, s


def cayley(w):
    """the 257 generators of R[W]^{SO(3)orb x SO(3)spin}: list of (value) in a fixed order"""
    n, m, l0, M, s0, s = w
    col = [[M[i][a] for i in range(3)] for a in range(3)]
    y = [dot(l0, col[a]) for a in range(3)]
    C = [[dot(col[a], col[b]) for b in range(3)] for a in range(3)]
    detM = det3(*col)
    c = [det3(l0, col[1], col[2]), det3(l0, col[2], col[0]), det3(l0, col[0], col[1])]

    def ap(v):
        return [dot(C[a], v) for a in range(3)]
    vec = []
    for v in (m, s, y, c):
        v1 = ap(v)
        vec.append([v, v1, ap(v1)])
    C2 = [ap([C[a][b] for a in range(3)]) for b in range(3)]
    out = [n, s0, dot(l0, l0), C[0][0] + C[1][1] + C[2][2], C2[0][0] + C2[1][1] + C2[2][2],
           dot(C2[0], C[0]) + dot(C2[1], C[1]) + dot(C2[2], C[2]), detM]
    for i in range(4):
        for j in range(i, 4):
            for k in range(3):
                out.append(dot(vec[i][0], vec[j][k]))
    flat = [vec[i][k] for i in range(4) for k in range(3)]
    for a, b in itertools.combinations(range(12), 2):
        cr = cross(flat[a], flat[b])
        for e in range(b + 1, 12):
            out.append(dot(cr, flat[e]))
    return out


def gen_meta():
    """names, parity under time reversal, degree in W, kind"""
    vn, vp, vd = ["m", "s", "y", "c"], [1, 1, 1, 0], [1, 1, 2, 3]
    meta = [("n", 0, 1, "s"), ("s0", 0, 1, "s"), ("|l0|^2", 0, 2, "s"), ("trC", 0, 2, "s"), ("trC^2", 0, 4, "s"),
            ("trC^3", 0, 6, "s"), ("detM", 1, 3, "s")]
    for i in range(4):
        for j in range(i, 4):
            for k in range(3):
                meta.append((f"{vn[i]}.C^{k}{vn[j]}", (vp[i] + vp[j]) % 2, vd[i] + vd[j] + 2 * k, "dot"))
    fl = [(f"C^{k}{vn[i]}", vp[i], vd[i] + 2 * k) for i in range(4) for k in range(3)]
    for a, b, e in itertools.combinations(range(12), 3):
        t = (fl[a], fl[b], fl[e])
        meta.append(("det[" + ",".join(z[0] for z in t) + "]", sum(z[1] for z in t) % 2, sum(z[2] for z in t), "det"))
    return meta


META = gen_meta()


def final_list():
    """T-even generators: even ones, and products of two odd ones that are not both triple products"""
    lst = [(i,) for i, q in enumerate(META) if q[1] == 0]
    odd = [i for i, q in enumerate(META) if q[1] == 1]
    for a in range(len(odd)):
        for b in range(a, len(odd)):
            if not (META[odd[a]][3] == "det" and META[odd[b]][3] == "det"):
                lst.append((odd[a], odd[b]))
    return lst


FINAL = final_list()

# --------------------------------------------------------------- group action


def rq(k=5):
    return F(random.randint(-9 * k, 9 * k), random.randint(1, k))


def unit_quat():
    while True:
        q = [F(random.randint(-4, 4)) for _ in range(4)]
        N = sum(a * a for a in q)
        if N:
            break
    a, b, c, d = q     # the square of q divided by |q|^2 is a rational unit quaternion
    return [(a * a - b * b - c * c - d * d) / N, 2 * a * b / N, 2 * a * c / N, 2 * a * d / N]


def su2(q):
    a, b, c, d = q
    return [[(a, b), (c, d)], [(-c, d), (a, -b)]]


def rot(q):
    a, b, c, d = q
    return [[a * a + b * b - c * c - d * d, 2 * (b * c - a * d), 2 * (b * d + a * c)],
            [2 * (b * c + a * d), a * a - b * b + c * c - d * d, 2 * (c * d - a * b)],
            [2 * (b * d - a * c), 2 * (c * d + a * b), a * a - b * b - c * c + d * d]]


def act(x, U, g, R):
    """rotate the index nu by R, shift by g_nu, conjugate by U"""
    rho, X, tau = unpack(x)
    X = [ma(ma(ms(R[i][0], X[0]), ms(R[i][1], X[1])), ms(R[i][2], X[2])) for i in range(3)]
    t = tau
    Y = []
    for M, h in zip(X, g):
        t = ma(t, ms(HALF, ma(ma(mi(mm(h, dag(M))), ms(-1, mi(mm(M, h)))), mm(mm(h, rho), h))))
        Y.append(ma(M, mi(mm(h, rho))))
    Ud = dag(U)
    return pack(mm(mm(U, rho), Ud), [mm(mm(U, M), Ud) for M in Y], mm(mm(U, t), Ud))


def treverse(x):
    sy = [[(0, 0), (0, -1)], [(0, 1), (0, 0)]]

    def T(H):
        cc = [[(H[i][j][0], -H[i][j][1]) for j in range(2)] for i in range(2)]
        return mm(mm(sy, cc), sy)
    rho, X, tau = unpack(x)
    return pack(T(rho), [T(M) for M in X], T(tau))


def random_g():
    return [herm(rq(), rq(), rq(), rq()) for _ in range(3)]


def all_values(x):
    c = core(x)
    rho = unpack(x)[0]
    return [c["ni"], c["A"], c["gn2"], c["G"]] + cayley(wpoint(c, rho)), c


# =================================================================== CLAIM 1
def claim1():
    for trial in range(6):
        x = [rq() for _ in range(NV)]
        if x[0] + x[1] == 0:
            continue
        v, c = all_values(x)
        qU, qR, g = unit_quat(), unit_quat(), random_g()
        x2 = act(x, su2(qU), g, rot(qR))
        v2, c2 = all_values(x2)
        record(1, v == v2, "generators change under gauge and rotation")
        # shift alone leaves L, S-conjugation, grad n and d fixed as matrices
        one = [[F(int(i == j)) for j in range(3)] for i in range(3)]
        x3 = act(x, su2([F(1), F(0), F(0), F(0)]), g, one)
        c3 = core(x3)
        record(1, c3["L"] == c["L"] and c3["gn"] == c["gn"] and c3["d"] == c["d"] and c3["S"] == c["S"], "shift")
        v4, _ = all_values(treverse(x))
        record(1, v4[:4] == v[:4], "time reversal, first four")
        record(1, all(b == (-a if q[1] else a) for a, b, q in zip(v[4:], v4[4:], META)), "time reversal parity")
    # negative control: sum Tr X^+X is not gauge invariant
    x = [rq() for _ in range(NV)]
    x2 = act(x, su2(unit_quat()), random_g(), rot(unit_quat()))
    bad = [sum(a * a for a in z[4:28]) for z in (x, x2)]
    record(1, bad[0] != bad[1], "negative control: Tr X^+X passed as invariant")
    print(f"   {len(META)} generators before time reversal, {len(FINAL)} after it, D = {len(FINAL) + 4}")
    print("   negative control: sum Tr X^+X changes under the gauge group, as it must")


# =================================================================== CLAIM 2
P = 1048573


def invariant_dims(dmax):
    """dimension of T-even SO(3)xSO(3) invariants in Sym^d(W), by characters"""
    def add(a, b, s=1):
        r = dict(a)
        for k, v in b.items():
            r[k] = r.get(k, 0) + s * v
        return r

    def mul(a, b):
        r = {}
        for (i, j), v in a.items():
            for (k, l), w in b.items():
                r[(i + k, j + l)] = r.get((i + k, j + l), 0) + v * w
        return r

    def ch(k, eps):
        e = eps ** k
        r = {(0, 0): 2}
        for j in (-k, 0, k):
            r = add(r, {(0, j): 2 * e})            # m, s
            r = add(r, {(j, 0): 1})                # l0
            for i in (-k, 0, k):
                r = add(r, {(i, j): e})            # M
        return r
    tot = []
    for eps in (1, -1):
        h = [{(0, 0): F(1)}]
        for d in range(1, dmax + 1):
            r = {}
            for k in range(1, d + 1):
                r = add(r, mul(h[d - k], ch(k, eps)))
            h.append({k: v / d for k, v in r.items()})
        # Weyl integration: multiplicity of the trivial representation
        tot.append([q.get((0, 0), 0) - q.get((1, 0), 0) - q.get((0, 1), 0) + q.get((1, 1), 0) for q in h])
    return [int((a + b) / 2) for a, b in zip(*tot)]


def rank_mod(Mx):
    Mx = Mx.copy() % P
    r = 0
    for c in range(Mx.shape[1]):
        piv = np.nonzero(Mx[r:, c])[0]
        if len(piv) == 0:
            continue
        p = r + piv[0]
        if p != r:
            Mx[[r, p]] = Mx[[p, r]]
        Mx[r] = Mx[r] * pow(int(Mx[r, c]), -1, P) % P
        rows = np.nonzero(Mx[r + 1:, c])[0] + r + 1
        Mx[rows] = (Mx[rows] - Mx[rows, c][:, None] * Mx[r]) % P
        r += 1
        if r == Mx.shape[0]:
            break
    return r


class ModArr:
    """vectorised arithmetic modulo P"""
    __slots__ = ("a",)

    def __init__(self, a):
        self.a = a % P

    def __add__(s, o):
        return ModArr(s.a + (o.a if isinstance(o, ModArr) else o))
    __radd__ = __add__

    def __mul__(s, o):
        return ModArr(s.a * (o.a if isinstance(o, ModArr) else o))
    __rmul__ = __mul__

    def __neg__(s):
        return ModArr(-s.a)

    def __sub__(s, o):
        return s + (-o)


def claim2(dmax=6):
    dims = invariant_dims(dmax)
    npts = max(dims) + 12
    rng = np.random.default_rng(5)
    w = [ModArr(rng.integers(0, P, npts)) for _ in range(20)]
    pt = (w[0], w[1:4], w[4:7], [w[7:10], w[10:13], w[13:16]], w[16], w[17:20])
    val = cayley(pt)
    gens = []
    for t in FINAL:
        deg = sum(META[i][2] for i in t)
        if deg <= dmax:
            a = val[t[0]].a
            for i in t[1:]:
                a = a * val[i].a % P
            gens.append((deg, a))
    gens.sort(key=lambda q: q[0])
    got = []
    for d in range(1, dmax + 1):
        proj = np.zeros((npts, npts), dtype=np.int64)     # random projection of the monomial columns
        count = 0

        def rec(i, left, cur):
            nonlocal count
            if left == 0:
                count += 1
                proj[:] = (proj + cur[:, None] * rng.integers(0, P, npts)[None, :]) % P
                return
            for j in range(i, len(gens)):
                if gens[j][0] > left:
                    break
                rec(j, left - gens[j][0], cur * gens[j][1] % P)
        rec(0, d, np.ones(npts, dtype=np.int64))
        rk = rank_mod(proj)
        got.append(rk)
        record(2, rk == dims[d], f"degree {d}: rank {rk}, dimension {dims[d]}")
    print("   dimensions of the invariants of degree 1..%d by characters: %s" % (dmax, dims[1:]))
    print("   ranks of the products of the listed generators:            %s" % got)
    # negative control: without the pairing m.s the list must fall short in degree 2
    drop = [g for g, t in zip([sum(META[i][2] for i in t) for t in FINAL], FINAL) if g == 2 and META[t[0]][0] != "m.C^0s"]
    n2 = 3 + len(drop)       # n^2, n s0, s0^2 and the remaining quadratic generators
    record(2, n2 < dims[2], "negative control")
    print(f"   negative control: without m.s only {n2} of {dims[2]} quadratic invariants are reached")


# =================================================================== CLAIM 3
def slice_point(N, x0, a, w, c):
    """boundary point rho = diag(N,0), X = x0 e1e1^+, T = [[a,w],[w*,c]]"""
    z = [F(0)] * NV
    z[0] = N
    for k in range(3):
        z[4 + 8 * k] = x0[k]
    z[28] = a + dot(x0, x0) / (2 * N)
    z[29], z[30], z[31] = c, w[0], w[1]
    return z


def normal_jet(D, N, x0):
    """split a gradient at a slice point: (list that must vanish, Re beta, r)"""
    zero = [D[0]] + D[28:32]
    beta = []
    s12 = [F(0), F(0)]
    for k in range(3):
        g = D[4 + 8 * k: 12 + 8 * k]
        zero += [g[0], g[1], g[2], g[3], g[4], g[5], g[7]]
        beta.append(g[6])
    zero += D[2:4] + s12
    zero += cross(beta, x0)
    return zero, beta, D[1]


def claim3():
    npt = 0
    for trial in range(2):
        N = F(random.randint(1, 5), random.randint(1, 3))
        x0 = [rq(2) for _ in range(3)] if trial else [F(0)] * 3
        a = F(random.randint(1, 5), 2)
        # E_h and its gradient in (N, x0, a): differentiate h along Y(N,x,a)
        p = seed([N] + x0 + [a])
        zero = Dual(F(0), [0] * 5)
        y = [zero] * NV
        y[0] = p[0]
        for k in range(3):
            y[4 + 8 * k] = p[1 + k]
        y[28] = p[4] + HALF * dot(p[1:4], p[1:4]) * p[0].inv()
        Eh, _ = all_values(y)
        jets = []
        # (w, c) with a c >= |w|^2, several w and c
        wc = [((F(0), F(0)), F(0)), ((F(0), F(0)), F(1)), ((a / 2, F(0)), F(1)), ((F(0), a / 3), F(2)),
              ((a / 2, -a / 2), a / 2 + 1)]
        for w, c in wc:
            npt += 1
            assert a * c >= w[0] ** 2 + w[1] ** 2
            X = seed(slice_point(N, x0, a, w, c))
            h, cr = all_values(X)
            arg = [cr["n"]] + [HALF * g for g in cr["gn"]] + [cr["A"]]
            row = []
            record(3, [q.v for q in arg] == [N] + x0 + [a], "A or grad n has the wrong boundary value")
            for hh, E in zip(h, Eh):
                record(3, hh.v == E.v, "value depends on w or c")
                D = list(hh.g)
                for e_i, q in zip(E.g, arg):
                    if e_i:
                        D = [u - e_i * v for u, v in zip(D, q.g)]
                z, beta, r = normal_jet(D, N, x0)
                record(3, all(t == 0 for t in z), "a forbidden gradient component is not zero")
                row.append((beta, r))
            jets.append(row)
        for i in range(len(Eh)):
            r0 = jets[0][i][1]
            r1 = jets[1][i][1] - r0
            for (w, c), row in zip(wc, jets):
                record(3, row[i][0] == jets[0][i][0], "beta depends on w or c")
                record(3, row[i][1] == r0 + r1 * c, "r is not affine in T_dd or depends on T_ud")
    print(f"   {len(Eh)} generators, {npt} exact boundary points, all gradients have the form of Theorem B")
    # negative control: tau_22^2 (not invariant) and the profile c^2 of det*Tr T^2
    X = seed(slice_point(F(1), [F(1), F(0), F(0)], F(1), (F(0), F(0)), F(1)))
    z, _, _ = normal_jet((X[29] * X[29]).g, F(1), [F(1), F(0), F(0)])
    record(3, any(t != 0 for t in z), "negative control 1")
    prof = [F(c) ** 2 for c in (0, 1, 2)]
    record(3, prof[2] != prof[0] + (prof[1] - prof[0]) * 2, "negative control 2")
    print("   negative controls: tau_22^2 is rejected, the quadratic profile of det*Tr(T^2) is rejected")


# =================================================================== CLAIM 4
def claim4():
    for trial in range(20):
        N, a, c = [F(random.randint(1, 9), random.randint(1, 4)) for _ in range(3)]
        x0 = [rq(3) for _ in range(3)]
        w = (F(0), F(0)) if trial % 2 else (a * F(1, 3), F(0))
        if a * c < w[0] ** 2:
            w = (F(0), F(0))
        x = seed(slice_point(N, x0, a, w, c))
        q = core(x)
        trS = tr(q["S"])[0]
        x2 = dot(x0, x0)
        e22 = [F(int(i == 1)) for i in range(NV)]
        rx = [F(0)] * NV
        for k in range(3):
            rx[4 + 8 * k + 6] = x0[k]
        record(4, q["det"].v == 0 and trS.v == 0 and q["G"].v == 0, "values")
        record(4, q["det"].g == [N * t for t in e22], "D det")
        record(4, trS.g == [N * (a + c) * t for t in e22], "D Tr S")
        record(4, q["G"].g == [4 * N * u + 4 * x2 * t for u, t in zip(rx, e22)], "D G")
        # prescribed jet (r0 + r1 c, b x0)
        r0, r1, b = rq(), rq(), rq()
        ni = q["ni"]
        Pp = (b * QUART) * ni * q["G"] + (r0 - r1 * a - b * x2 / N) * ni * q["det"] + r1 * ni * trS
        record(4, Pp.g == [b * u + (r0 + r1 * c) * t for u, t in zip(rx, e22)], "matching")
        wrong = (b * QUART) * ni * q["G"] + (r0 - r1 * a) * ni * q["det"] + r1 * ni * trS
        if b * x2 != 0:
            record(4, wrong.g != [b * u + (r0 + r1 * c) * t for u, t in zip(rx, e22)], "negative control")
    print("   20 exact boundary points. Negative control: dropping the correction |x0|^2 b/N breaks the match")


# =================================================================== CLAIM 5
def omega2(q, rho):
    m = pauli(rho)[1]
    r = q["det"] * q["det"] + dot(q["d"], q["d"])
    for L in q["L"]:
        z = cross(m, pauli(L)[1])
        r = r + dot(z, z)
    return r


def claim5():
    for trial in range(200):
        N = F(random.randint(2, 9), random.randint(1, 4))
        t = F(random.randint(1, 60), 100) * min(N, 1)
        if t * t > N / 4:
            t = N / (4 * max(N, 1))
        x0, p, u, v = [[rq(3) / 9 for _ in range(3)] for _ in range(4)]
        k1, k2, k3 = [rq(3) / 9 for _ in range(3)]
        T = [k1 * k1 + 1, k2 * k2 + k3 * k3, (k1 * k2), (k1 * k3)]     # positive semidefinite
        s = [rq(3) for _ in range(3)]

        def point(th, s):
            """rho = diag(N, th t^2), X = [[x0, th t q1],[0, th(t p + i t s)]], tau as at th = 1"""
            z = [F(0)] * NV
            z[0], z[1] = N, th * t * t
            for k in range(3):
                z[4 + 8 * k] = x0[k]
                z[6 + 8 * k], z[7 + 8 * k] = th * t * u[k], th * t * v[k]
                z[10 + 8 * k], z[11 + 8 * k] = th * t * p[k], th * t * s[k]
            z[28] = T[0] + dot(x0, x0) / (2 * N) + (dot(u, u) + dot(v, v)) / 2
            z[29] = T[1] + (dot(p, p) + dot(s, s)) / 2
            z[30] = T[2] + (dot(u, p) + dot(v, s)) / 2      # q1 (p - i s)/2
            z[31] = T[3] + (dot(v, p) - dot(u, s)) / 2
            return z
        nul = [F(0)] * 3
        full, sl = point(F(1), s), point(F(1), nul)
        g = [herm(F(0), -s[k] / t, F(0), F(0)) for k in range(3)]
        one = [[F(int(i == j)) for j in range(3)] for i in range(3)]
        record(5, act(full, su2([F(1), F(0), F(0), F(0)]), g, one) == sl, "gauge move to the slice s = 0")
        q = core(sl)
        w1 = omega2(q, unpack(sl)[0])
        # exact slice formulas
        q12 = dot(u, u) + dot(v, v)
        dd = [2 * (t * t * x0[k] + N * t * p[k]) for k in range(3)]
        record(5, w1 == (N * t * t) ** 2 + dot(dd, dd) + 4 * N * N * (N - t * t) ** 2 * t * t * q12, "omega formula")
        # length of the segment against omega:  t^2 = det/N, |tp| <= |d|/2N + t^2|x0|/N, |t q1| = .../(2N(N-t^2))
        len2 = t ** 4 + t * t * (dot(p, p) + q12)
        bound = w1 * (F(1) / N ** 2 + 2 * (F(1) / (4 * N * N) + dot(x0, x0) / N ** 4) + F(1) / (4 * N * N * (N - t * t) ** 2))
        record(5, len2 <= bound, "segment longer than C omega")
        for th in (F(1, 3), F(1, 50)):
            z = point(th, nul)
            z[28:32] = sl[28:32]
            q2 = core(z)
            # S/det - theta-dependence: T_theta = T + (1-theta) q q^+/2 must be >= 0
            S = q2["S"]
            dt = q2["det"]
            Tt = [S[0][0][0] / dt, S[1][1][0] / dt, S[0][1][0] / dt, S[0][1][1] / dt]
            want = [T[0] + (1 - th) * q12 / 2, T[1] + (1 - th) * dot(p, p) / 2,
                    T[2] + (1 - th) * dot(u, p) / 2, T[3] + (1 - th) * dot(v, p) / 2]
            record(5, Tt == want, "T along the segment")
            record(5, want[0] >= 0 and want[0] * want[1] >= want[2] ** 2 + want[3] ** 2, "segment leaves the domain")
            record(5, omega2(q2, unpack(z)[0]) <= w1 * 4, "omega grows along the segment")
    print("   200 exact random slices: gauge move, omega formula, realizable segment, length bound")


# =================================================================== CLAIM 6
def sample(rng, tmin):
    """float point of a compact set in X32+, with det rho down to about tmin^2"""
    n = rng.uniform(0.6, 1.4)
    t = 10 ** rng.uniform(np.log10(tmin), np.log10(0.7))
    Pm = np.zeros((2, 4), complex)
    Pm[0, 0], Pm[1, 1] = 1, t
    Pm *= np.sqrt(n / (1 + t * t))
    Q = rng.normal(size=(3, 2, 4)) + 1j * rng.normal(size=(3, 2, 4))
    Q *= np.sqrt(2 * rng.uniform(0.1, 1.0) / np.sum(abs(Q) ** 2))
    H = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    U = np.linalg.qr(H)[0]
    Pm, Q = U @ Pm, U @ Q
    r = Pm @ Pm.conj().T
    X = [Q[k] @ Pm.conj().T for k in range(3)]
    ta = sum(Q[k] @ Q[k].conj().T for k in range(3)) / 2
    out = [r[0, 0].real, r[1, 1].real, r[0, 1].real, r[0, 1].imag]
    for M in X:
        for i in range(2):
            for j in range(2):
                out += [M[i, j].real, M[i, j].imag]
    return [float(q) for q in out + [ta[0, 0].real, ta[1, 1].real, ta[0, 1].real, ta[0, 1].imag]]


def claim6():
    global HALF, QUART
    HALF, QUART = 0.5, 0.25
    rng = np.random.default_rng(11)

    def table(num, tmin):
        rows = []
        for _ in range(num):
            x = seed(sample(rng, tmin))
            q = core(x)
            S = tr(q["S"])[0]
            om = omega2(q, unpack(x)[0])
            J = np.array([q["det"].g, S.g, q["A"].g], float)
            rows.append((q["det"].v, S.v, q["A"].v, J, om.v, np.array(om.g, float)))
        return rows
    # target: u^{3/2} cos(v/u) + u sin 2A, with u = det rho, v = Tr S. It is C^1 and not C^2 at u = 0.

    def target(u, v, a):
        th = v / u
        return (u ** 1.5 * np.cos(th) + u * np.sin(2 * a),
                np.array([1.5 * u ** .5 * np.cos(th) + u ** .5 * th * np.sin(th) + np.sin(2 * a),
                          -u ** .5 * np.sin(th), 2 * u * np.cos(2 * a)]))
    train, test = table(1500, 1e-3), table(1500, 1e-3)

    def design(rows, deg):
        ex = [(i, j, k) for i in range(deg + 1) for j in range(deg + 1 - i) for k in range(deg + 1 - i - j)]
        A, b = [], []
        ex = np.array(ex, float)
        for u, v, a, J, _, _ in rows:
            z = np.array([4 * u, 4 * v, a])
            pw = np.prod(z ** ex, axis=1)
            dz = []
            for m in range(3):
                e2 = ex.copy()
                e2[:, m] = np.maximum(e2[:, m] - 1, 0)
                dz.append(ex[:, m] * np.prod(z ** e2, axis=1) * (4, 4, 1)[m])
            Rf = np.linalg.qr(J.T, mode="r")            # |J^T w| = |R w|
            A.append(np.vstack([pw[None, :], Rf @ np.array(dz)]))
            val, g = target(u, v, a)
            b.append(np.concatenate([[val], Rf @ g]))
        return np.array(A), np.array(b)
    errs = []
    for deg in (1, 2, 4, 6, 8):
        A, b = design(train, deg)
        co = np.linalg.lstsq(A.reshape(-1, A.shape[2]), b.reshape(-1), rcond=1e-13)[0]
        At, bt = design(test, deg)
        res = At @ co - bt
        errs.append((deg, float(np.max(abs(res[:, 0]) + np.linalg.norm(res[:, 1:], axis=1)))))
    print("   polynomial degree and largest C^1 error on 1500 fresh points:", ", ".join(f"{d}: {e:.3f}" for d, e in errs))
    record(6, errs[-1][1] < 0.35 * errs[0][1], "error does not fall")
    # cutoff: R = u^{3/2} cos(v/u) vanishes with its gradient on the boundary. sup |D(R chi)| must fall with delta.
    sup = []
    pts = table(3000, 1e-5)
    for dl in (1e-1, 1e-2, 1e-3, 1e-4):
        best = 0.0
        for u, v, a, J, om, dom in pts:
            z = om / dl ** 2
            if z >= 1:
                continue
            chi, dchi = (1.0, 0.0) if z < .25 else (lambda y: (1 - 3 * y * y + 2 * y ** 3, (-6 * y + 6 * y * y) / .75))((z - .25) / .75)
            th = v / u
            R = u ** 1.5 * np.cos(th)
            g = np.array([1.5 * u ** .5 * np.cos(th) + u ** .5 * th * np.sin(th), -u ** .5 * np.sin(th)])
            best = max(best, float(np.linalg.norm(chi * (g @ J[:2]) + R * dchi * dom / dl ** 2)))
        sup.append(best)
    print("   sup |D(R chi)| for cutoff 1e-1, 1e-2, 1e-3, 1e-4:", ", ".join(f"{q:.4f}" for q in sup))
    record(6, all(b < a for a, b in zip(sup, sup[1:])) and sup[-1] < .2 * sup[0], "cutoff error does not fall")


TEXT = {
    1: "the listed features are G_tot-invariant (exact test at random rational points and group elements)",
    2: "the listed generators span all K_cpt-invariants of W up to degree 6 (ranks modulo a prime, all degrees by proof.md)",
    3: "boundary values and gradients of all listed generators have the form of Theorem B (exact, general case by proof.md)",
    4: "det, Tr S and G realize every boundary jet of Theorem B (exact test of the formulas)",
    5: "slice, segment and omega estimates of the cutoff lemma (exact test on random slices, general case by proof.md)",
    6: "numerical illustration of the density theorem only. The theorem itself (answer YES) is proved in proof.md",
}

if __name__ == "__main__":
    for k, fn in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1):
        OK.setdefault(k, True)
        fn()
        print(f"CLAIM {k}: {'PASS' if OK[k] else 'FAIL'} - {TEXT[k]}", flush=True)
    sys.exit(0 if all(OK.values()) else 1)
E
cd out; time timeout 900 python3 -I verify.py > runs/v1.log 2>&1; tail -40 runs/v1.log | cut -c1-300
````

### TOOL RESULT  2026-12-28T11:55:20

````
real	0m14.720s
user	0m14.577s
sys	0m0.123s
   257 generators before time reversal, 1301 after it, D = 1305
   negative control: sum Tr X^+X changes under the gauge group, as it must
CLAIM 1: PASS - the listed features are G_tot-invariant (exact test at random rational points and group elements)
   dimensions of the invariants of degree 1..6 by characters: [2, 8, 16, 44, 85, 196]
   ranks of the products of the listed generators:            [2, 8, 16, 44, 85, 196]
   negative control: without m.s only 7 of 8 quadratic invariants are reached
CLAIM 2: PASS - the listed generators span all K_cpt-invariants of W up to degree 6 (ranks modulo a prime, all degrees by proof.md)
   261 generators, 10 exact boundary points, all gradients have the form of Theorem B
   negative controls: tau_22^2 is rejected, the quadratic profile of det*Tr(T^2) is rejected
CLAIM 3: PASS - boundary values and gradients of all listed generators have the form of Theorem B (exact, general case by proof.md)
   20 exact boundary points. Negative control: dropping the correction |x0|^2 b/N breaks the match
CLAIM 4: PASS - det, Tr S and G realize every boundary jet of Theorem B (exact test of the formulas)
   200 exact random slices: gauge move, omega formula, realizable segment, length bound
CLAIM 5: PASS - slice, segment and omega estimates of the cutoff lemma (exact test on random slices, general case by proof.md)
   polynomial degree and largest C^1 error on 1500 fresh points: 1: 1.536, 2: 0.451, 4: 0.398, 6: 0.968, 8: 11.819
   FAILED: error does not fall
   sup |D(R chi)| for cutoff 1e-1, 1e-2, 1e-3, 1e-4: 0.5434, 0.0366, 0.0031, 0.0004
CLAIM 6: FAIL - numerical illustration of the density theorem only. The theorem itself (answer YES) is proved in proof.md
````

### TOOL CALL Bash  2026-12-28T11:55:40

````
command:
cd /WORK/PC-9011289/out; cat > ../edit1.py <<'E'
s=open('verify.py').read()
i=s.index("    train, test = table(1500, 1e-3), table(1500, 1e-3)")
j=s.index("    # cutoff: R = u^{3/2} cos(v/u) vanishes")
new='''    # Explicit approximants: Chebyshev interpolation of (u^2+h^2)^{3/4} cos(v/(u^2+h^2)^{1/2}) in (u,v) and of sin 2A.
    # On the sampled compact set n <= 1.4 and tau <= 1, so 0 <= u, v <= 1/2 and -5 <= A <= 2.
    ch = np.polynomial.chebyshev
    test = table(4000, 1e-4)
    record(6, all(0 <= q[0] <= .5 and 0 <= q[1] <= .5 and -5 <= q[2] <= 2 for q in test), "ranges")

    def cheb2(f, m):
        nd = ch.chebpts1(m + 1)
        V = np.linalg.inv(ch.chebvander(nd, m))
        return V @ f((nd[:, None] + 1) / 4, (nd[None, :] + 1) / 4) @ V.T
    U, Vv, Aa = (np.array([q[i] for q in test]) for i in range(3))
    Js = np.array([q[3] for q in test])
    tv, tg = target(U, Vv, Aa)
    errs = []
    for h, m in ((.3, 6), (.1, 14), (.03, 40), (.01, 120), (.003, 400)):
        cf = cheb2(lambda u, v: (u * u + h * h) ** .75 * np.cos(v / np.sqrt(u * u + h * h)), m)
        sa = ch.chebinterpolate(lambda z: np.sin(3.5 * z - 1.5 * 2 / 2 * 1.0 + 0 * z - 1.5), max(8, m))
        a1, b1, c1 = 4 * U - 1, 4 * Vv - 1, (Aa + 1.5) / 3.5
        pa, dpa = ch.chebval(c1, SA(h, m)), ch.chebval(c1, ch.chebder(SA(h, m))) / 3.5
        val = ch.chebval2d(a1, b1, cf) + U * pa
        g = np.array([4 * ch.chebval2d(a1, b1, ch.chebder(cf, axis=0)) + pa,
                      4 * ch.chebval2d(a1, b1, ch.chebder(cf, axis=1)), U * dpa])
        err = abs(val - tv) + np.linalg.norm(np.einsum("ip,pij->pj", g - tg, Js), axis=1)
        errs.append((2 * m, float(np.max(err))))
    print("   degree of the explicit polynomial and largest C^1 error on 4000 points:", ", ".join(f"{d}: {e:.3f}" for d, e in errs))
    record(6, all(b[1] < a[1] for a, b in zip(errs, errs[1:])) and errs[-1][1] < .2 * errs[0][1], "error does not fall")
'''
# clean form of the sin 2A interpolant
new=new.replace("        sa = ch.chebinterpolate(lambda z: np.sin(3.5 * z - 1.5 * 2 / 2 * 1.0 + 0 * z - 1.5), max(8, m))\n",
"        sa = ch.chebinterpolate(lambda z: np.sin(2 * (3.5 * z - 1.5)), m)\n").replace("SA(h, m)","sa")
s=s[:i]+new+s[j:]
open('verify.py','w').write(s)
E
python3 -I ../edit1.py; time python3 -I verify.py > runs/v1.log 2>&1; tail -7 runs/v1.log | cut -c1-300
````

### TOOL RESULT  2026-12-28T11:55:58

````
real	0m18.226s
user	0m18.101s
sys	0m0.104s
   20 exact boundary points. Negative control: dropping the correction |x0|^2 b/N breaks the match
CLAIM 4: PASS - det, Tr S and G realize every boundary jet of Theorem B (exact test of the formulas)
   200 exact random slices: gauge move, omega formula, realizable segment, length bound
CLAIM 5: PASS - slice, segment and omega estimates of the cutoff lemma (exact test on random slices, general case by proof.md)
   degree of the explicit polynomial and largest C^1 error on 4000 points: 12: 1.048, 28: 0.216, 80: 0.111, 240: 0.061, 800: 0.035
   sup |D(R chi)| for cutoff 1e-1, 1e-2, 1e-3, 1e-4: 0.5434, 0.0351, 0.0045, 0.0004
CLAIM 6: PASS - numerical illustration of the density theorem only. The theorem itself (answer YES) is proved in proof.md
````

### TOOL CALL Bash  2026-12-28T11:57:59

````
command:
cd /WORK/PC-9011289; date -u; cat >> notes.md <<'E'
- verify.py written, all 6 claims pass (18 s). LSQ demo in claim 6 overfitted, replaced by explicit Chebyshev approximants.
- D=1305 = 4 + 1301. Rank check of generators vs Molien up to degree 6 equal.
- Next: independent test probe/indep.py, final prior search, proof.md, README, summary.json.
E
cat > probe/indep.py <<'E'
# independent test: raw Pauli formulas of the problem, finite differences, non-polynomial C^1 invariants
import numpy as np
rng=np.random.default_rng(3)
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def fields(rho,X,tau):
    n=np.trace(rho).real; m=np.array([np.trace(rho@a).real for a in s])
    dr=X+np.conj(np.transpose(X,(0,2,1))); jj=(X-np.conj(np.transpose(X,(0,2,1))))/2j   # j_nu as matrix = (j + J.s)/2
    gn=np.array([np.trace(a).real for a in dr]); gm=np.array([[np.trace(d@a).real for a in s] for d in dr])
    j=np.array([np.trace(a).real for a in jj]); J=np.array([[np.trace(d@a).real for a in s] for d in jj])
    t=np.trace(tau).real; tv=np.array([np.trace(tau@a).real for a in s])
    return n,m,gn,gm,j,J,t,tv
def tautilde(*a):
    n,m,gn,gm,j,J,t,tv=fields(*a)
    return t-(j@j)/2/n+m@tv/n-(J**2).sum()/2/n+(gm**2).sum()/8/n
def Amine(rho,X,tau):
    n=np.trace(rho).real; gn=2*np.trace(X,axis1=1,axis2=2).real
    return (np.trace(rho@tau).real+.5*sum(np.trace(x@x).real for x in X)-gn@gn/4)/n,gn,n
def pt(N,t,x,q,p,sv,T):
    X=np.zeros((3,2,2),complex); X[:,0,0]=x; X[:,0,1]=t*q; X[:,1,1]=t*(p+1j*sv)
    Q=np.array([q,p+1j*sv]); tau=T+.5*[email redacted]().T; tau=tau.astype(complex); tau[0,0]+=x@x/2/N
    return np.diag([N,t*t]).astype(complex),X,tau
w=0
for _ in range(200):
    P=rng.normal(size=(2,5))+1j*rng.normal(size=(2,5)); Q=rng.normal(size=(3,2,5))+1j*rng.normal(size=(3,2,5))
    a=([email redacted]().T,np.array([[email redacted]().T for q in Q]),sum([email redacted]().T for q in Q)/2)
    A,gn,n=Amine(*a); w=max(w,abs(A-(tautilde(*a)/2-3*gn@gn/16/n)))
print("A vs tautilde/2-3|grad n|^2/16n:",w)
# e: non polynomial C^1 invariant built with eigenvalues of T_cov and |D n| type data
def e(rho,X,tau):
    u=np.linalg.det(rho).real; T=tau-.5*sum([email redacted](rho)@x.conj().T for x in X)
    lam=np.linalg.eigvalsh((T+T.conj().T)/2)[1]; A,gn,n=Amine(rho,X,tau)
    dd=np.array([2*np.trace(np.array([[rho[1,1],-rho[0,1]],[-rho[1,0],rho[0,0]]])@x).real for x in X])
    trS=u*np.trace(T).real
    return u*np.sin(A+gn@gn)+trS*np.exp(-A)/n+np.tanh(gn@gn)*(gn@dd)+u**1.6*np.cos(3*lam)
def grad(a,h=1e-6):
    rho,X,tau=a; out={}
    def diff(f): return (e(*f(h))-e(*f(-h)))/2/h
    E=lambda i,j,c:(np.eye(2)[:,[i]]@np.eye(2)[[j],:])*c
    out['r22']=diff(lambda h:(rho+h*E(1,1,1),X,tau)); out['r11']=diff(lambda h:(rho+h*E(0,0,1),X,tau))
    out['r12']=[diff(lambda h:(rho+h*(E(0,1,c)+E(1,0,np.conj(c))),X,tau)) for c in(1,1j)]
    def dx(i,j,c,k):
        def f(h):
            Y=X.copy(); Y[k]=Y[k]+h*E(i,j,c); return rho,Y,tau
        return diff(f)
    for i in(0,1):
        for j in(0,1): out[f'X{i+1}{j+1}']=np.array([[dx(i,j,c,k) for k in range(3)] for c in(1,1j)])
    out['tau']=[diff(lambda h:(rho,X,tau+h*M)) for M in(E(0,0,1),E(1,1,1),E(0,1,1)+E(1,0,1),E(0,1,1j)+E(1,0,-1j))]
    return out
N=1.1;x=np.array([.3,-.2,.5]);a0=.8
for t in (3e-2,1e-2):
  print("t",t); res=[]
  for c,wf in((.1,0),(.6,0),(1.2,0),(.6,.6),(1.2,-.5j)):
    ww=wf*np.sqrt(a0*c); T=np.array([[a0,ww],[np.conj(ww),c]])*1.0
    # realise the same boundary T through a random split T0 + QQ^+/2 with s nonzero
    z=np.zeros(3); a=pt(N,t,x,z+0j,z,z,T); g=grad(a,h=1e-3*t*t)
    bad=max(np.abs(np.concatenate([np.ravel(g[k]) for k in('r11','r12','X11','X12','X21','tau')])).max(),np.abs(g['X22'][1]).max())
    b=g['X22'][0]; res.append((c,g['r22'])); print(" c %.1f |w| %.2f forbidden %.4f beta/x %s r %.4f"%(c,abs(ww),bad,np.round(b/x,4),g['r22']))
E
python3 -I probe/indep.py
T=/TOOLS
python3 -I $T/list_issues.py PC-9011289 | head; python3 -I $T/list_issues.py PC-9011289 --comments 11289 | head -c 600; python3 -I $T/read_paper.py 2106.06610 --grep "First Fundamental" | head -20 | cut -c1-500
for q in 2506.19458 2104.12733 1101.4623; do echo "== $q"; timeout 100 python3 -I $T/list_citing.py $q --grep invariant,gauge,noncollinear,approximation,C^1 2>&1 | cut -c1-180 | head -14; done
````

### TOOL CALL WebSearch  2026-12-28T11:57:59

````
query:
C^1 approximation by invariant polynomials non-reductive group unipotent shifts closed semialgebraic set boundary finite generating invariants density

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:58:00

````
query:
complete basis of U(1)xSU(2) gauge invariant ingredients spin-current density functional meta-GGA noncollinear invariants universal approximation 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:58:01

````
query:
doctoral thesis noncollinear spin-current density functional theory gauge invariant kinetic energy density invariants machine learning functional github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-28T11:59:52

````
Mon Dec 28 11:57:59 UTC 2026
A vs tautilde/2-3|grad n|^2/16n: 8.881784197001252e-15
t 0.03
 c 0.1 |w| 0.00 forbidden 0.0018 beta/x [3.9999 3.9999 3.9999] r 2.5713
 c 0.6 |w| 0.00 forbidden 0.0019 beta/x [4.0003 4.0003 4.0003] r 2.7947
 c 1.2 |w| 0.00 forbidden 0.0020 beta/x [4.0007 4.0007 4.0007] r 3.0579
 c 0.6 |w| 0.42 forbidden 0.0019 beta/x [4.0003 4.0003 4.0003] r 2.7882
 c 1.2 |w| 0.49 forbidden 0.0020 beta/x [4.0007 4.0007 4.0007] r 3.0793
t 0.01
 c 0.1 |w| 0.00 forbidden 0.0002 beta/x [3.9985 3.9985 3.9985] r 2.5857
 c 0.6 |w| 0.00 forbidden 0.0002 beta/x [3.9985 3.9985 3.9985] r 2.8102
 c 1.2 |w| 0.00 forbidden 0.0002 beta/x [3.9985 3.9985 3.9985] r 3.0784
 c 0.6 |w| 0.42 forbidden 0.0002 beta/x [3.9985 3.9985 3.9985] r 2.8085
 c 1.2 |w| 0.49 forbidden 0.0002 beta/x [3.9985 3.9985 3.9985] r 3.0841
0 issue(s) name PC-9011289
0 issue(s) name PC-9011289
  148: Our characterization is based on simple mathematical observations. The first is the First Fundamental Theorem of Invariant Theory for O($d$): a function of vector inputs returns an invariant scalar if and only if it can be written as a function only of the invariant scalar products of the input vect
  249: ###### Lemma 1 (First Fundamental Theorem for O($d$)) :
  264: ###### Lemma 2 (First Fundamental Theorem for SO($d$)) :
 1549: It follows from the First Fundamental Theorem for O($d$) that $\overline{h}$ is a polynomial in the inner products $\langle{v_{i}},{v_{j}}\rangle$, $\langle{v_{t}},{y}\rangle$, and $\langle{y},{y}\rangle$. On the other hand, by its definition, it is homogeneous of degree 1 in the coordinates of $y$.
 1603: For the same reason as before, it is SO($d$)-invariant. It follows from the First Fundamental Theorem for SO($d$) that $\overline{h}$ is a polynomial in the dot products $\langle v_{i},v_{j}\rangle$, $\langle v_{t},y\rangle$, $\langle y,y\rangle$, and the $d\times d$ subdeterminants $\det(v_{i_{1}}\
 1684: The proof follows the pattern of the proof of Proposition 4 . The claim for polynomial $h$ follows in exactly the same manner, because there is a First Fundamental Theorem for the Lorentz group precisely analogous to Lemma 1 —in fact, both are consequences of the First Fundamental Theorem for O($d$,
== 2506.19458
== public issues that name 2506.19458: 1
  #11289 2026-12-28  [New problem] On the realizable 1-jet SCDFT+MGGA domain {n > 0, |m| <= n}, does a finite n^{-k}-rational U(1)×SU(2)- and SO(3)×Z_2  type:problem,needs-review
== papers that cite 2506.19458: FAILED, use a web search for the title instead
== 2104.12733
== public issues that name 2104.12733: 0
== papers that cite 2104.12733 (INSPIRE only, the list can be incomplete, so add a web search for the title): 3, 1 with invariant/gauge/noncollinear/approximation/c^1
  2024-01-27  Canonical Construction of Invariant Differential Operators: A Review  
== 1101.4623
== public issues that name 1101.4623: 0
== papers that cite 1101.4623: 0, 0 with invariant/gauge/noncollinear/approximation/c^1
````

### TOOL RESULT  2026-12-28T11:59:58

````
Web search results for query: "doctoral thesis noncollinear spin-current density functional theory gauge invariant kinetic energy density invariants machine learning functional github.io OR zenodo"

Links: [{"title":"Capturing spin-torque effects with a semilocal exchange-correlation functional","url":"https://arxiv.org/html/2501.04124v1"},{"title":"Exchange-correlation torques from gauge symmetries","url":"https://arxiv.org/html/2506.19458v1"},{"title":"Capturing spin-torque effects with a semilocal exchange-correlation functional","url":"https://ar5iv.labs.arxiv.org/html/2501.04124"},{"title":"Physical spin torques from exactly constrained exchange-correlation torques","url":"https://arxiv.org/html/2506.19458v4"},{"title":"Spin-currents via the gauge-principle for meta-generalized-gradient exchange-correlation functionals","url":"https://arxiv.org/html/2401.07581v2"},{"title":"Meta-Generalized-Gradient Approximation made Magnetic","url":"https://arxiv.org/html/2409.15201v4"},{"title":"Exchange torque in noncollinear spin density functional theory with a semilocal exchange functional","url":"https://arxiv.org/pdf/2208.07729"},{"title":"U(1)×\\timesSU(2) Gauge Invariance Made Simple for Density Functional Approximations","url":"https://ar5iv.arxiv.org/html/1704.07304"},{"title":"Gauge-Invariant Formulation of Spin-Current-Density Functional Theory","url":"https://arxiv.org/pdf/0902.0374"},{"title":"Non-collinear density functional theory","url":"https://arxiv.org/pdf/2110.09897"}]

I ran one search and did not find a doctoral thesis matching your query, nor any github.io or zenodo pages. The results are research papers on spin-current density functional theory (SCDFT), which covers the same ground.

- **Semilocal functional for spin torque (arXiv 2501.04124):** The authors add spin-current dependence to a semilocal exchange-correlation functional and implement it in VASP. Their work addresses the missing spin torque in earlier approaches.
- **Gauge-invariant kinetic energy (arXiv 0902.0374):** Abedinpour, Vignale and Tokatly build a U(1)×SU(2)-invariant functional using an "invariant vorticity" variable, illustrated for a 2D electron gas with spin-orbit coupling.
- **Making meta-GGA functionals spin-current aware (arXiv 2401.07581):** This paper adds an explicit spin-current dependence to the SCAN functional, which it calls JSCAN, while keeping SU(2) gauge invariance.
- **Gauge-invariant kinetic energy in noncollinear exchange (arXiv 2208.07729):** This paper builds a gauge-invariant kinetic energy density and uses it in noncollinear exchange and correlation functionals.
- **Fixing gauge invariance simply (arXiv 1704.07304):** The authors generate gauge-invariant functionals from existing ones by substituting a minimal gauge-covariant kinetic energy density.

None of these is a thesis, and none addresses machine-learned functionals. If you want the thesis, try searching a university repository directly with the author's name, or add "thesis" with "zenodo" and a specific functional name such as JSCAN.


````

### TOOL RESULT  2026-12-28T11:59:58

````
Web search results for query: "complete basis of U(1)xSU(2) gauge invariant ingredients spin-current density functional meta-GGA noncollinear invariants universal approximation 2026"

Links: [{"title":"Meta-Generalized-Gradient Approximation made Magnetic","url":"https://arxiv.org/html/2409.15201v1"},{"title":"Meta-Generalized-Gradient Approximation made Magnetic","url":"https://arxiv.org/html/2409.15201v4"},{"title":"Exchange-correlation torques from gauge symmetries","url":"https://arxiv.org/html/2506.19458v1"},{"title":"Physical spin torques from exactly constrained exchange-correlation torques","url":"https://arxiv.org/html/2506.19458v4"},{"title":"# arXiv:2501.04124v1 [cond-mat.mtrl-sci] 7 Jan 2025 arXiv:2501.04124v1 [cond-mat.mtrl-sci] 7 Jan 2025","url":"https://web3.arxiv.org/pdf/2501.04124"},{"title":"Physical spin torques from exactly constrained exchange-correlation torques","url":"https://arxiv.org/pdf/2506.19458"},{"title":"Spin-currents via the gauge-principle for meta-generalized-gradient exchange-correlation functionals","url":"https://arxiv.org/html/2401.07581v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2409.15201"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2401.07581v1"},{"title":"Noncollinear Magnetism in Density Functional Calculations","url":"https://arxiv.org/pdf/cond-mat/0612604"}]

The search turned up a cluster of related papers from Jacques K. and collaborators on gauge-invariant functionals, but nothing that directly matches your query. I found no 2026 paper on a complete invariant basis, and nothing on universal approximation.

- **Gauge invariance as a constraint:** Papers in this line treat U(1)×SU(2) gauge invariance as the key exact condition for building approximate functionals. One source says the gauge invariance of the exact xc-energy functional is thus the most important exact constraint for guiding the construction of magnetic approximations.
- **Gauge-invariant meta-GGA variables:** A January 2026 version of the spin-torque paper reports that the τ̃ variable is the cornerstone of the recent U(1)×SU(2) gauge-invariant extension of the electron localization function to non-collinear states. It also says it enters the definition of the gauge invariant extension of the SCAN functional (the non-collinear-mSCAN, or briefly mSCAN).
- **Spin-current extension of SCAN:** A 2024 preprint extends SCAN with spin-current dependence while keeping SU(2) invariance, reporting an explicit dependence on spin currents in the SCAN functional (here called JSCAN).
- **Full SCDFT functional:** A VASP implementation paper describes a functional that depends on the 2×2 spin density, the 2×2 kinetic-energy density, and the three vector components of the 2×2 paramagnetic spin-current density.
- **Torques:** The spin-torque work says that any xc-energy functional that is U(1)×SU(2) gauge invariant satisfies the required torque conditions, making gauge invariance a key exact condition for any admissible xc functional approximation.

For the "complete basis" and "universal approximation" aspects of your query, you would need a more targeted search, such as the specific arXiv listing or author names for a 2026 paper.


````

### TOOL RESULT  2026-12-28T11:59:59

````
Web search results for query: "C^1 approximation by invariant polynomials non-reductive group unipotent shifts closed semialgebraic set boundary finite generating invariants density"

Links: [{"title":"ora.ox.ac.uk","url":"https://ora.ox.ac.uk/objects/uuid:[id]/files/m4f1a8cdd238edfe165e44e7a51e219b3"},{"title":"no code implementations • 2 Mar 2024 • Soumya Ganguly, Khoa Tran, Rahul Sarkar","url":"https://cs.paperswithcode.com/author/soumya-ganguly"},{"title":"Invariant polynomials and machine learning","url":"https://arxiv.org/pdf/2104.12733"},{"title":"Graded unipotent groups and Grosshans theory","url":"https://arxiv.org/pdf/1511.06983"},{"title":"Non-reductive geometric invariant theory and Thom polynomials","url":"https://arxiv.org/pdf/2012.06425"},{"title":"Constructing quotients of algebraic varieties by linear algebraic group actions","url":"https://arxiv.org/pdf/1512.02997"},{"title":"Invariants for non-reductive group actions","url":"https://arxiv.org/pdf/1305.4099"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2312.16647"},{"title":"Approximation in algebraic groups","url":"https://en.wikipedia.org/wiki/Approximation_in_algebraic_groups"},{"title":"Variation of Non-reductive Geometric Invariant Theory","url":"https://arxiv.org/pdf/1712.02576"}]

The search didn't turn up a source that addresses this exact problem (C^1 approximation by invariant polynomials for non-reductive groups with unipotent shifts and a semialgebraic boundary). The closest material is background on the surrounding questions.

- **Density of invariant polynomials:** One paper frames the question as whether invariant polynomials are dense in continuous invariant functions, noting that there are known examples where the subalgebra of invariant polynomials fails to separate the orbits. That suggests density can fail even before smoothness is considered.
- **Higher-order approximation:** A 2024 paper reports results on uniform C^k approximation of G-invariant functions by G-invariant polynomials, but for finite subgroups of the symmetric group, not the non-reductive setting you describe.
- **Non-reductive invariants and finite generation:** The algebra of invariants is not necessarily finitely generated as a graded algebra when H is not reductive. The classic counterexample is Nagata's, which demonstrates that the ring of invariants for a non-reductive group need not be finitely generated.
- **Grosshans-type conditions:** Graded unipotent radicals are the usual route to finite generation. One Oxford/ETH paper studies families of subgroups H of reductive groups G, where H is neither reductive nor unipotent, which possess a property related to the Grosshans property.
- **Semialgebraic sets:** A 2023 arXiv paper on equivariant approximation of symmetric semialgebraic sets is related in spirit but does not cover C^1 density of invariant polynomials.

For the specific result, I'd suggest searching for "Grosshans" or "non-reductive GIT" together with "Whitney" or "Stone-Weierstrass," or looking for papers on invariant-polynomial approximation of smooth invariant functions.


````

### TOOL CALL Bash  2026-12-28T12:00:06

````
command:
cd /WORK/PC-9011289; T=/TOOLS
python3 -I $T/read_paper.py 2106.06610 --lines 262-275 | cut -c1-900
python3 -I $T/read_paper.py 2403.01339 | head -30 | cut -c1-1500
python3 -I $T/read_paper.py 2104.12733 --lines 389-395 | cut -c1-1200
cat >> notes.md <<'E'
- probe/indep.py (raw Pauli formulas, finite differences, nonpolynomial e): forbidden components ->0, beta || x0 constant, r affine in T_dd and independent of w. OK.
- final prior search 12:00Z: no issue, no paper. FFT for SO(d): cite 2106.06610 Lemma 2.
E
````

### TOOL RESULT  2026-12-28T12:00:08

````
262: The classical theorem also includes the fact that if $f$ is polynomial (in the entries of the $v_{j}$’s), then $g$ can be taken to be polynomial. In Section 5 we observe that the function $g$ can be determined by a small subset of the scalars $v_{i}^{\top}v_{j}$. There is an analogous statement for SO($d$) (again see [ 94 , Section II.A.9] ):
  263: 
  264: ###### Lemma 2 (First Fundamental Theorem for SO($d$)) :
  265: 
  266: If $f$ is an SO($d$)-invariant scalar function of vector inputs $v_{1},v_{2},.\,.\,,v_{n}\in\mathbb{R}^{d}$, then $f(v_{1},v_{2},.\,.\,,v_{n})$ can be written as a function of the scalar products of the $v_{i}$ and the $d\times d$ subdeterminants of the $d\times n$ matrix $V$.
  267: 
  268: ###### Lemma 3 :
  269: 
  270: If $h$ is an O($d$)-equivariant vector function of $n$ vector inputs $v_{1},v_{2},.\,.\,,v_{n}$, then $h(v_{1},v_{2},.\,.\,,v_{n})$ must lie in the subspace spanned by the input vectors $v_{1},v_{2},.\,.\,,v_{n}$.
  271: 
  272: Let $\{w_{1},.\,.\,,w_{r}\}\subset\mathbb{R}^{d}$ be an orthonormal basis of the orthogonal complement to span($v_{1},.\,.\,,v_{n}$). Then we can write $h(v_{1},.\,.\,,v_{n})=\sum_{t=1}^{n}\alpha_{t}v_{t}+\sum_{t=1}^{r}\beta_{t}w_{t}$ for some choice of $\alpha_{t},\beta_{t}$. We claim that the equivariance of $h$ implies $\beta_{t}=0$ for $t=1,.\,.\,,r$: Consider $\hat{Q}\in O(d)$ such that $\hat{Q}(v)=v$ for all span($v_{1},.\,.\,,v_{n}$), and
  273: $\hat{Q}(w)=-w$ for all $w$ in the orthogonal complement.
  274: 
  275: Since $(\hat{Q}v_{1},.\,.\,,\hat{Q}v_{n})=(v_{1},.\,.\,,v_{n})$ we have $h(\hat{Q}v_{1},.\,.\,,\hat{Q}v_{n})=\sum_{t=1}^{d}\alpha_{t}v_{t}+\sum_{t=1}^{r}\beta_{t}w_{t}$ while $\hat{Q}(h(v_{1},.\,.\,,v_{n}))=\sum_{t=1}^{d}\alpha_{t}v_{t}-\sum_{t=1}^{r}\beta_{t}w_{t}$. Therefore equivariance implies that all $\beta_{t}=0$.
cache file: /PAPERS/2403.01339.txt (1913 lines)
# Uniform $\mathcal{C}^k$ Approximation of $G$-Invariant and Antisymmetric Functions, Embedding Dimensions, and Polynomial Representations

arXiv:2403.01339 (fetched 2026-12-28)

## Abstract

For any subgroup $G$ of the symmetric group $\mathcal{S}_n$ on $n$ symbols, we present results for the uniform $\mathcal{C}^k$ approximation of $G$-invariant functions by $G$-invariant polynomials. For the case of totally symmetric functions ($G = \mathcal{S}_n$), we show that this gives rise to the sum-decomposition Deep Sets ansatz of Zaheer et al. (2018), where both the inner and outer functions can be chosen to be smooth, and moreover, the inner function can be chosen to be independent of the target function being approximated. In particular, we show that the embedding dimension required is independent of the regularity of the target function, the accuracy of the desired approximation, as well as $k$. Next, we show that a similar procedure allows us to obtain a uniform $\mathcal{C}^k$ approximation of antisymmetric functions as a sum of $K$ terms, where each term is a product of a smooth totally symmetric function and a smooth antisymmetric homogeneous polynomial of degree at most $\binom{n}{2}$. We also provide upper and lower bounds on $K$ and show that $K$ is independent of the regularity of the target function, the desired approximation accuracy, and $k$.

Full text source: arxiv html

section headings:
   31: ###### Abstract
   37: ###### keywords
   41: ## 1 Introduction
   53: ### 1.1 Background
   57: ###### Definition 1 ($G$-invariant function) .
   67: ###### Definition 2 (Totally symmetric function) .
   71: ###### Definition 3 ($n$-antisymmetric function) .
   83: ###### Definition 4 (Inner, Outer Functions, Embedding dimension) .
  123: ###### Theorem 5 .
  141: ###### Theorem 6 .
  149: ###### Theorem 7 .
  159: ### 1.2 Our contributions
  175: ### 1.3 Structure of the paper
  183: ## 2 $\mathcal{C}^{k}$ approximation of $G$-invariant and $n$-antisymmetric functions
  187: ### 2.1 Notation
  194: ###### Definition 8 ($\mathcal{C}^{k}$ norm) .
  218:
[... 2761 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:02:33

````
command:
cd /WORK/PC-9011289/out; cat > proof.md <<'E'
# A finite invariant dictionary is C^1-dense on the whole realizable 1-jet domain

## 0. Setting and notation

$X=(\rho,X_1,X_2,X_3,\tau)$, where $\rho,\tau$ are Hermitian 2x2 matrices and $X_\nu$ are complex 2x2 matrices. This is $\mathbb R^{32}$.
$n=\operatorname{Tr}\rho$. $M$ denotes the realizable domain $\mathcal X_{32}^+$ and $G$ denotes $G_{\rm tot}$. By item 1 of the problem statement, $X\in M$ iff
$n>0$, $\rho\ge0$, $\ker\rho\subset\ker X_\nu$ and $T(X):=\tau-\frac12\sum_\nu X_\nu\rho^+X_\nu^\dagger\ge0$. The matrix $T$ is called $\mathcal T_{\rm cov}$ there.

The group acts by three kinds of maps, and $G$ is generated by them:
- shifts $\Gamma_g$ with $g_\nu$ Hermitian: $\rho\mapsto\rho$, $X_\nu\mapsto X_\nu+ig_\nu\rho$, $\tau\mapsto\tau+\frac12\sum_\nu(ig_\nu X_\nu^\dagger-iX_\nu g_\nu+g_\nu\rho g_\nu)$,
- $U\in SU(2)$ acting by $H\mapsto UHU^\dagger$ on all blocks. (Phases act trivially, so $U\in U(2)$ is allowed.) Rotations $R\in SO(3)_{\rm orb}$ act on the index $\nu$,
- time reversal $\Phi(H)=\sigma_yH^*\sigma_y$ on all blocks.

We use the norm $|X|^2=|\rho|_F^2+\sum|X_\nu|_F^2+|\tau|_F^2$. The coordinates $(n,\vec m,\nabla n,\nabla\vec m,j,\vec J,\tau,\vec\tau)$ of the problem
are a fixed linear image of these, so the two $C^1(K)$ norms are equivalent with absolute constants. For Hermitian $H$ write $H=\frac12(h_0+\vec h\cdot\vec\sigma)$.
$E_{11},E_{22}$ are the diagonal matrix units. $\partial M:=\{X\in M:\det\rho=0\}$ is the saturated part $|\vec m|=n$. $M^\circ:=\{X:\rho>0,\,T(X)>0\}$.

**Facts used throughout.**
(F1) $M$ is closed in $\{n>0\}$ and $M^\circ$ is open in $\mathbb R^{32}$ and dense in $M$ (item 1 of the problem). For density: $X_\varepsilon=(\rho+\varepsilon,X_\nu,\tau+\varepsilon)$ has
$X_\nu(\rho+\varepsilon)^{-1}X_\nu^\dagger\le X_\nu\rho^+X_\nu^\dagger$ because $X_\nu=X_\nu\rho^+\rho$, so $T(X_\varepsilon)\ge T(X)+\varepsilon>0$.
For closedness: $X=(PP^\dagger,Q_\nu P^\dagger,\frac12\sum Q_\nu Q_\nu^\dagger)$ with $P,Q_\nu\in\mathbb C^{2\times4}$, $|P|_F^2=n$ and $\sum|Q_\nu|_F^2=2\operatorname{Tr}\tau$. Bounded sequences of such $(P,Q)$ have convergent subsequences.
(F2) If $e$ is $C^1$ on a neighbourhood of $M$, its gradient $De(X)$ at $X\in M$ depends only on $e|_M$, by (F1). If $e|_M$ is $G$-invariant, then for $g\in G$ and $X\in M$
$$De(gX)\circ Dg(X)=De(X).\tag{0.1}$$
On $M^\circ$ this is the chain rule, since $g$ maps $M^\circ$ onto itself. On $M$ it follows by continuity.

$C^1(M)^G$ is the space of the question. For $e\in C^1(M)^G$ and a finite tuple $\mathbf f$ we say that $e$ is *approximable* if for every compact $K\subset M$ and every $\varepsilon>0$ there is a real polynomial $\psi$ with
$\|\psi\circ\mathbf f-e\|_{C^1(K)}\le\varepsilon$.

### The dictionary

Put, for $\nu=1,2,3$,
$$L_\nu=\rho X_\nu+X_\nu^\dagger\rho,\quad S=\det(\rho)\,\tau-\tfrac12\sum_\nu X_\nu\operatorname{adj}(\rho)X_\nu^\dagger,\quad \partial_\nu n=2\operatorname{Re}\operatorname{Tr}X_\nu,\quad d_\nu=2\operatorname{Re}\operatorname{Tr}(\operatorname{adj}(\rho)X_\nu),$$
$$A=\frac1n\Big(\operatorname{Tr}(\rho\tau)+\tfrac12\operatorname{Re}\sum_\nu\operatorname{Tr}X_\nu^2-\tfrac14|\nabla n|^2\Big),\qquad \mathcal G=\nabla n\cdot d .$$
($d_\nu$ is the derivative $\partial_\nu\det\rho$.) Let $W=\{(\rho,L_1,L_2,L_3,S)\}\cong\mathbb R^{20}$ be the space of five Hermitian matrices, and let $\pi(X)=(\rho,L(X),S(X))$, a polynomial map $\mathbb R^{32}\to W$.
$K_{\rm cpt}=SO(3)_{\rm orb}\times SO(3)_{\rm spin}\times\mathbb Z_2^T$ acts on $W$ linearly and orthogonally, by rotation of $\nu$, by conjugation and by $\Phi$. Let $q_1,\dots,q_m$ generate $\mathbb R[W]^{K_{\rm cpt}}$. (Hilbert's theorem gives a finite set. Section 8 gives an explicit one with $m=1301$.) Define
$$\mathbf f=\big(\tfrac1n,\;A,\;|\nabla n|^2,\;\mathcal G,\;q_1\circ\pi,\dots,q_m\circ\pi\big),\qquad D=m+4 .$$
The functions $n$, $\det\rho=\frac14(n^2-|\vec m|^2)$ and $\operatorname{Tr}S$ are polynomials in the $q_j\circ\pi$.

> **Theorem A (answer YES).** All components of $\mathbf f$ lie in $\mathcal A_{\rm poly}$. For every compact $K\subset\mathcal X_{32}^+$, every $e\in C^1(\mathcal X_{32}^+)^{G_{\rm tot}}$ and every $\varepsilon>0$ there is a polynomial $\psi$ with $\|\psi\circ\mathbf f-e\|_{C^1(K)}\le\varepsilon$. With the generators of Section 8, $D=1305$.

For $N>0$, $x\in\mathbb R^3$ and a Hermitian matrix $T\ge0$ define the *boundary slice point*
$$Y(N,x,T)=\big(NE_{11},\;x_\nu E_{11},\;T+\tfrac{|x|^2}{2N}E_{11}\big)\in\partial M .$$

> **Theorem B (boundary jets).** (a) For $e\in C^1(M)^G$ the value $e(Y(N,x,T))$ depends only on $(N,|x|,T_{11})$. (b) If moreover $e=0$ on $\partial M$, there are continuous functions $r_0,r_1$ and a continuous vector field $\beta$ of $(N,x,a)\in(0,\infty)\times\mathbb R^3\times[0,\infty)$, with $r_i(N,Rx,a)=r_i(N,x,a)$ and $\beta(N,Rx,a)=R\beta(N,x,a)$ for $R\in SO(3)$, such that
> $$De(Y(N,x,T))[\delta]=\big(r_0+r_1T_{22}\big)\,\delta\rho_{22}+\sum_\nu\beta_\nu\operatorname{Re}\delta X_{\nu,22},\qquad r_i=r_i(N,x,T_{11}),\ \beta=\beta(N,x,T_{11}).$$

## 1. The features are invariant

**Lemma 1.** $L_\nu,S,\partial_\nu n,d_\nu,A$ are unchanged by shifts. Under $U$ and $\Phi$ the matrices $L_\nu,S$ transform like $\rho$, and $\partial_\nu n,d_\nu,A$ are unchanged. Under $R$ the index $\nu$ rotates. Hence all components of $\mathbf f$ lie in $\mathcal A_{\rm poly}$.

*Proof.* Shifts. $\rho X_\nu$ changes by $i\rho g_\nu\rho$, which is anti-Hermitian, so $L_\nu=\rho X_\nu+(\rho X_\nu)^\dagger$ is fixed. $\operatorname{Tr}X_\nu$ changes by $i\operatorname{Tr}(g_\nu\rho)$ and $\operatorname{Tr}(\operatorname{adj}(\rho)X_\nu)$ by $i\det(\rho)\operatorname{Tr}g_\nu$. Both are imaginary, so $\partial_\nu n$ and $d_\nu$ are fixed.
For invertible $\rho$ we have $S=\det(\rho)(\tau-\frac12\sum X_\nu\rho^{-1}X_\nu^\dagger)$, and
$(X_\nu+ig_\nu\rho)\rho^{-1}(X_\nu^\dagger-i\rho g_\nu)=X_\nu\rho^{-1}X_\nu^\dagger-iX_\nu g_\nu+ig_\nu X_\nu^\dagger+g_\nu\rho g_\nu$, which is twice the $\nu$-term in the change of $\tau$ plus $X_\nu\rho^{-1}X_\nu^\dagger$. So $S$ is fixed for invertible $\rho$ and, being polynomial, always.
For $A$: $\operatorname{Tr}(\rho\tau)$ changes by $\frac12\sum_\nu[i\operatorname{Tr}(\rho g_\nu X_\nu^\dagger)-i\operatorname{Tr}(\rho X_\nu g_\nu)+\operatorname{Tr}(\rho g_\nu\rho g_\nu)]$. And $\operatorname{Tr}X_\nu^2$ changes by $2i\operatorname{Tr}(\rho X_\nu g_\nu)-\operatorname{Tr}(\rho g_\nu\rho g_\nu)$, whose real part is $i\operatorname{Tr}(\rho X_\nu g_\nu)-i\operatorname{Tr}(\rho g_\nu X_\nu^\dagger)-\operatorname{Tr}(\rho g_\nu\rho g_\nu)$, because $\overline{\operatorname{Tr}(\rho X_\nu g_\nu)}=\operatorname{Tr}(g_\nu X_\nu^\dagger\rho)=\operatorname{Tr}(\rho g_\nu X_\nu^\dagger)$. Half of this cancels the change of $\operatorname{Tr}(\rho\tau)$.

$U$, $R$, $\Phi$. The formulas are covariant under conjugation, and $\nu$ is contracted in $S$, $A$, $|\nabla n|^2$ and $\mathcal G$. $\Phi$ satisfies $\Phi(HK)=\Phi(H)\Phi(K)$, $\Phi(H^\dagger)=\Phi(H)^\dagger$, $\operatorname{Tr}\Phi(H)=\overline{\operatorname{Tr}H}$ and $\Phi(\operatorname{adj}\rho)=\operatorname{adj}\Phi(\rho)$. So $L_\nu,S$ go to $\Phi(L_\nu),\Phi(S)$, and the real quantities $\partial_\nu n,d_\nu,A$ are fixed. Therefore $\pi$ is $K_{\rm cpt}$-equivariant and shift invariant, and $q_j\circ\pi$ is $G$-invariant. All components are polynomials in $X$ and $1/n$. $\square$

(Remark. $A=\frac12\widetilde\tau-\frac{3}{16n}|\nabla n|^2$ with the $\widetilde\tau$ of the problem statement. This was checked numerically only and is not used.)

## 2. Slices

For $N\ge t^2>0$, $x,p\in\mathbb R^3$, $q\in\mathbb C^3$ and $T\ge0$ put $Q_\nu=(q_\nu,p_\nu)^{\mathsf T}\in\mathbb C^2$ and, for $\theta\in[0,1]$,
$$Z^\theta=\Big(\begin{pmatrix}N&0\\0&\theta t^2\end{pmatrix},\ \begin{pmatrix}x_\nu&\theta tq_\nu\\0&\theta tp_\nu\end{pmatrix},\ T+\tfrac{|x|^2}{2N}E_{11}+\tfrac12\sum_\nu Q_\nu Q_\nu^\dagger\Big),\qquad Z:=Z^1 .$$

**Lemma 2.** (a) $Z^\theta\in M$ for all $\theta\in[0,1]$, and $Z^0=Y(N,x,T+\frac12\sum Q_\nu Q_\nu^\dagger)$.
(b) Every $X\in M$ with $\det\rho>0$ has the form $X=gZ$ with $g\in G$.
(c) Every $X\in\partial M$ has the form $X=gY(N,x,T)$ with $g\in G$.
(d) Let $K_1\subset M$ be compact. The parameters in (b) can be chosen in a compact set $\mathcal P$ depending only on $K_1$ (with $t^2\in[0,N]$ and $N$ bounded below by $\frac12\min_{K_1}n$). In (c) the element $g$ and the parameters $(N,x,T)$ can be chosen in compact sets depending only on $K_1$. The set $K_2:=\{Z^\theta:\text{parameters in }\mathcal P,\ \theta\in[0,1]\}$ is a compact subset of $M$. After enlarging $\mathcal P$ it contains all $Y(N,x,T)$ needed in (c).

*Proof.* (a) For $\theta>0$, $X_\nu\rho^{-1}X_\nu^\dagger=\frac{x_\nu^2}{N}E_{11}+\theta Q_\nu Q_\nu^\dagger$. So $T(Z^\theta)=T+\frac{1-\theta}2\sum Q_\nu Q_\nu^\dagger\ge0$. For $\theta=0$ the kernel condition holds and $T(Z^0)=T+\frac12\sum Q_\nu Q_\nu^\dagger$.
(b) Conjugate $\rho$ to $\operatorname{diag}(N,t^2)$ with $N\ge t^2>0$. Write $X_\nu=\hat Q_\nu\rho^{1/2}$, so $\frac12\sum_\nu\hat Q_\nu\hat Q_\nu^\dagger\le\tau$ and $\sum|\hat Q_\nu|_F^2\le2\operatorname{Tr}\tau$. The shift by $g_\nu$ adds $i\begin{pmatrix}g_{11}N&g_{12}t^2\\ \bar g_{12}N&g_{22}t^2\end{pmatrix}$ to $X_\nu$. Take $g_{11}=-\operatorname{Im}X_{\nu,11}/N$, $\bar g_{12}=iX_{\nu,21}/N$ and $g_{22}=-\operatorname{Im}\hat Q_{\nu,22}/t$. Then $X_{\nu,21}$ and the imaginary parts of $X_{\nu,11},X_{\nu,22}$ become 0. This is the form of $Z$ with $x_\nu=\operatorname{Re}X_{\nu,11}$, $p_\nu=\operatorname{Re}\hat Q_{\nu,22}$, $q_\nu=\hat Q_{\nu,12}+t\overline{X_{\nu,21}}/N$, and $T=T(X)$ in the rotated frame, which shifts do not change.
(c) Conjugate $\rho$ to $NE_{11}$. The kernel condition gives $X_{\nu,12}=X_{\nu,22}=0$. The same $g_{11},g_{12}$ with $g_{22}=0$ remove $X_{\nu,21}$ and $\operatorname{Im}X_{\nu,11}$. What is left is $Y(N,x,T)$ with $T=T(X)$.
(d) On $K_1$ the numbers $n$, $1/n$, $|X_\nu|$ and $\operatorname{Tr}\tau$ are bounded, $n/2\le N\le n$ and $0\le T\le\tau$. The formulas in (b) bound $x,p,q$, and those in (c) bound $g$ and $x$. $K_2$ is a continuous image of a compact set and lies in $M$ by (a). A point $Y(N,x,T)$ is $Z^0$ with $q=p=0$. $\square$

In (b) the element $g$ is not bounded, because $g_{22}$ contains $1/t$. This is the non-compact direction of the problem.

For $d\in\mathbb R^3$ let $\Gamma_d$ be the shift with $g_\nu=d_\nu E_{22}$. It is a linear map of $\mathbb R^{32}$. Direct computation gives
$$\begin{aligned}&\rho,\ X_{\nu,11},\ X_{\nu,12},\ \tau_{11}\ \text{fixed},\qquad X_{\nu,21}\mapsto X_{\nu,21}+id_\nu\rho_{21},\qquad X_{\nu,22}\mapsto X_{\nu,22}+id_\nu\rho_{22},\\ &\tau_{12}\mapsto\tau_{12}-\tfrac i2\sum_\nu d_\nu X_{\nu,12},\qquad \tau_{22}\mapsto\tau_{22}+\sum_\nu d_\nu\operatorname{Im}X_{\nu,22}+\tfrac12|d|^2\rho_{22}.\end{aligned}\tag{2.1}$$

## 3. Boundary values: proof of Theorem B(a)

Fix $N,x$, a matrix $T_0\ge0$ and $q\in\mathbb C^3$. For $s\in\mathbb R^3$ and small $t>0$ let
$$Z(t,s)=\Big(\operatorname{diag}(N,t^2),\ \begin{pmatrix}x_\nu&tq_\nu\\0&its_\nu\end{pmatrix},\ \tfrac{|x|^2}{2N}E_{11}+T(s)\Big),\qquad T(s)=T_0+\begin{pmatrix}\frac12|q|^2&-\frac i2q\cdot s\\ \frac i2\overline{q\cdot s}&\frac12|s|^2\end{pmatrix},$$
where $q\cdot s=\sum q_\nu s_\nu$. By (2.1), $Z(t,s)=\Gamma_{s/t}Z(t,0)$. By Lemma 2(a), $Z(t,0)\in M$, so $Z(t,s)\in M$. As $t\to0$, $Z(t,s)\to Y(N,x,T(s))$. By invariance and continuity
$$e(Y(N,x,T(s)))=e(Y(N,x,T(0)))\quad\text{for all }s.\tag{3.1}$$

**Lemma 3.** Let $T=\begin{pmatrix}a&w\\\bar w&c\end{pmatrix}\ge0$. There are $q\in\mathbb C^3$ and $s\in\mathbb R^3$ such that, with $T_0=0$, $T(0)=aE_{11}$ and $T(s)=T$.

*Proof.* We need $|q|^2=2a$, $|s|^2=2c$ and $q\cdot s=2iw$. If $c=0$ then $w=0$. Take $s=0$ and any $q$ with $|q|^2=2a$. If $c>0$ take any $s$ with $|s|^2=2c$ and $q=2iw\,s/|s|^2+q'$ with $q'\cdot s=0$. The first part has square norm $4|w|^2/(2c)=2|w|^2/c\le2a$, because $|w|^2\le ac$. Choose $|q'|^2=2a-2|w|^2/c$. $\square$

So $e(Y(N,x,T))=e(Y(N,x,aE_{11}))=:E(N,x,a)$ with $a=T_{11}$. Rotations give $E(N,Rx,a)=E(N,x,a)$. This proves Theorem B(a). $\square$

**Lemma 4.** For every $e\in C^1(M)^G$ there is an approximable $e_1\in C^1(M)^G$ with $e_1=e$ on $\partial M$.

*Proof.* $Y(N,x,aE_{11})$ is a smooth function of $(N,x,a)$ with values in $M$ for $a\ge0$. Since $e$ is $C^1$ near $M$, $E$ is $C^1$ on $(0,\infty)\times\mathbb R^3\times[0,\infty)$. For $a<0$ set $E(N,x,a)=2E(N,x,0)-E(N,x,-a)$. At $a=0$ the values and all first derivatives from both sides agree, so $E$ is $C^1$ on $(0,\infty)\times\mathbb R^3\times\mathbb R$, and it is still rotation invariant in $x$. Put $e_1(X)=E(n,\frac12\nabla n,A)$. It is $C^1$ on $\{n>0\}$ and $G$-invariant by Lemma 1.
At $Y(N,x,T)$ we have $n=N$, $\nabla n=2x$, $\operatorname{Tr}(\rho\tau)=NT_{11}+\frac12|x|^2$ and $\operatorname{Tr}X_\nu^2=x_\nu^2$. So $A=\frac1N(NT_{11}+\frac12|x|^2+\frac12|x|^2-|x|^2)=T_{11}$. Hence $e_1=e$ at all $Y(N,x,T)$, and on $\partial M$ by Lemma 2(c).
Approximability: let $K$ be compact. By Lemma 8 below there are polynomials $P(N,x,a)$ arbitrarily close to $E$ in $C^1$ on a compact set $B$ that is rotation invariant in $x$ and contains the image of $K$. Averaging over $SO(3)$ keeps the error, since $E$ and $B$ are invariant. An $SO(3)$-invariant polynomial in $x$ is a polynomial in $|x|^2$: its restriction to the axis $(u,0,0)$ is even in $u$ because a rotation by $\pi$ reverses this axis, and the restriction determines it. So the average is $\bar P(N,|x|^2,a)$, and $\bar P(n,\frac14|\nabla n|^2,A)$ is a polynomial in $\mathbf f$ that is close to $e_1$ in $C^1(K)$ by the chain rule. $\square$

## 4. Boundary gradients: proof of Theorem B(b)

Let $e\in C^1(M)^G$ vanish on $\partial M$. Write $\ell_T=De(Y(N,x,T))$. For any $X\in M$ write the coefficients of $De(X)$ as follows: $r$ for $\delta\rho_{22}$, $\operatorname{Re}\sum\bar\beta_\nu\delta X_{\nu,22}$, $\operatorname{Re}\sum\bar\alpha_\nu\delta X_{\nu,12}$, $\operatorname{Re}(\bar\kappa\,\delta\tau_{12})$, $\mu\,\delta\tau_{22}$, and further terms that we do not name. Here $\alpha,\beta\in\mathbb C^3$, $\kappa\in\mathbb C$ and $r,\mu\in\mathbb R$.

**Step 1 (tangent directions).** *$\ell_T$ vanishes on $\delta\tau$, $\delta X_{\nu,11}$, $\delta X_{\nu,21}$, $\delta\rho_{11}$, and on the vectors with $\delta\rho_{12}=\sqrt N\bar v$, $\delta X_{\nu,12}=x_\nu\bar v/\sqrt N$ and all other components zero ($v\in\mathbb C$).*
Let first $T>0$. For $\varphi,\chi_\nu\in\mathbb C^2$ near $\varphi=\sqrt N(1,0)^{\mathsf T}$, $\chi_\nu=\frac{x_\nu}{\sqrt N}(1,0)^{\mathsf T}$ and for $\tau$ near its value, the point $(\varphi\varphi^\dagger,\chi_\nu\varphi^\dagger,\tau)$ lies in $\partial M$, because its $T$-matrix is $\tau-\frac12\sum\chi_\nu\chi_\nu^\dagger>0$. So $\ell_T$ vanishes on all derivatives of this map. Varying $\tau$ gives $\delta\tau$. Varying $\chi_\nu$ gives $\delta X_{\nu,11}$ and $\delta X_{\nu,21}$. Varying $\varphi$ by $(u,0)$ with real $u$ gives $\delta\rho_{11}$ together with a $\delta X_{\nu,11}$ part. Varying $\varphi$ by $(0,v)$ gives the last family. For general $T\ge0$ replace $T$ by $T+\varepsilon I$ and let $\varepsilon\to0$.

**Step 2 ($\beta$ is real).** $\Gamma_d$ fixes $Y(N,x,T)$ for every $d$, since there $\rho_{21}=\rho_{22}=0$ and $X_{\nu,12}=X_{\nu,22}=0$. By (0.1), $\ell_T\circ\Gamma_d=\ell_T$. Apply this to $\delta\rho_{22}=1$. By (2.1) and Step 1 the image contributes $r+\operatorname{Re}\sum\bar\beta_\nu id_\nu$. So $\sum d_\nu\operatorname{Im}\beta_\nu=0$ for all $d$, that is, $\operatorname{Im}\beta=0$.

**Step 3 (transport of the gradient).** Take $Z(t,s)=\Gamma_{s/t}Z(t,0)$ from Section 3. Let $r',\beta',\alpha',\kappa',\mu'$ be the coefficients of $De(Z(t,0))$ and $r^s,\beta^s,\alpha^s$ those of $De(Z(t,s))=De(Z(t,0))\circ\Gamma_{-s/t}$. From (2.1) with $d=-s/t$,
$$\alpha^s=\alpha'-\tfrac i2\,\tfrac{\kappa'}t\,s,\qquad \beta^s=\beta'-i\mu'\tfrac st,\qquad r^s=r'-\tfrac1t\operatorname{Im}\beta'\cdot s+\tfrac{\mu'}{2t^2}|s|^2 .\tag{4.1}$$
As $t\to0$, $De(Z(t,s))\to\ell_{T(s)}$ for every fixed $s$, including $s=0$.

**Step 4 ($\alpha=0$).** Rotations about the axis $x$ fix $Y(N,x,T)$ and rotate $\alpha$. So $\alpha$ is a complex multiple of $x$ if $x\ne0$, and $\alpha=0$ if $x=0$. Let $x\neq0$ and take $s\ne0$ orthogonal to $x$ in (4.1). The vectors $\alpha^s-\alpha'$ converge to a multiple of $x$ and are multiples of $s$. So the limit is 0 and $\kappa'/t\to0$. The number $\kappa'$ does not depend on $s$. Hence $\alpha(T(s))=\alpha(T(0))$ for all $s\in\mathbb R^3$. With Lemma 3, $\alpha(T)=\alpha(aE_{11})$. The matrix $U=\operatorname{diag}(e^{i\phi},1)$ fixes $Y(N,x,aE_{11})$ and multiplies $\delta X_{\nu,12}$ by $e^{i\phi}$. By (0.1), $\alpha(aE_{11})=e^{-i\phi}\alpha(aE_{11})$ for all $\phi$, so $\alpha=0$.
By Step 1, $\ell_T$ then also vanishes on $\delta\rho_{12}$. So $\ell_T[\delta]=r(T)\,\delta\rho_{22}+\sum\beta_\nu(T)\operatorname{Re}\delta X_{\nu,22}$.

**Step 5 ($\beta$ depends only on $T_{11}$).** By (4.1), $\operatorname{Re}\beta^s=\operatorname{Re}\beta'$. In the limit, with Step 2, $\beta(T(s))=\beta(T(0))$. By Lemma 3, $\beta(T)=\beta(aE_{11})=:\beta(N,x,a)$. It is continuous because $De$ is, and (0.1) for rotations gives $\beta(N,Rx,a)=R\beta(N,x,a)$. In particular $\beta$ is a multiple of $x$, and $\beta=0$ for $x=0$.

**Step 6 ($r$ is affine in $T_{22}$ and does not depend on $T_{12}$).** Fix $N,x$ and $a>0$. Write $F(w,c)=r(T)$ for $T=\begin{pmatrix}a&w\\\bar w&c\end{pmatrix}$ on the closed set $\Omega=\{ac\ge|w|^2\}$. Take $T_0=0$, $\phi\in\mathbb R$, $\eta\in[0,1)$ and
$$q=e^{i\phi}\big(\sqrt{a(1+\eta)},\ i\sqrt{a(1-\eta)},\ 0\big),\qquad |q|^2=2a .$$
By (4.1) the limit of $r^s-r'$ exists for all $s$. Taking the odd and the even part in $s$, there are $b\in\mathbb R^3$ and $k\in\mathbb R$, independent of $s$, with
$$F(w(s),\tfrac12|s|^2)=F(0,0)+b\cdot s+\tfrac k2|s|^2,\qquad w(s)=-\tfrac i2e^{i\phi}\big(\sqrt{a(1+\eta)}\,s_1+i\sqrt{a(1-\eta)}\,s_2\big).$$
For $s=(0,0,\pm1)$ the left sides are equal, so $b_3=0$. The map $(s_1,s_2)\mapsto w$ is a real-linear bijection onto $\mathbb C$. So $b\cdot s=\Lambda(w)$ with a real-linear $\Lambda$, and
$$F(w,c)=F(0,0)+\Lambda(w)+kc\quad\text{on }\Omega_{\eta,\phi}=\{(w,c):c\ge\tfrac12(s_1^2+s_2^2)\},\tag{4.2}$$
since $s_3$ is free. Each $\Omega_{\eta,\phi}$ contains a neighbourhood of $(0,1)$. Hence the affine functions in (4.2) agree on an open set for any two choices of $(\eta,\phi)$, so $\Lambda$ and $k$ do not depend on $(\eta,\phi)$. The sets $\Omega_{\eta,\phi}$ cover the interior of $\Omega$: given $ac>|w|^2$, choose $\phi$ with $w=-\frac i2e^{i\phi}\cdot2|w|$. Then $s_2=0$, $s_1=2|w|/\sqrt{a(1+\eta)}$, and the condition is $c\ge2|w|^2/(a(1+\eta))$, which holds for $\eta$ close to 1. So $F=F(0,0)+\Lambda(w)+kc$ on the interior of $\Omega$, and on $\Omega$ by continuity.
$U=\operatorname{diag}(e^{i\phi},1)$ maps $Y(N,x,T)$ to the point with $w$ replaced by $e^{i\phi}w$ and leaves $\delta\rho_{22}$ fixed. So $F(e^{i\phi}w,c)=F(w,c)$ and $\Lambda=0$.
Put $r_0(N,x,a)=r(aE_{11})$ and $r_1(N,x,a)=r(aE_{11}+E_{22})-r(aE_{11})$ for all $a\ge0$. They are continuous and rotation invariant, and $r(T)=r_0+r_1T_{22}$ for $a>0$. For $a=0$ positivity forces $w=0$, and the formula follows from $a\to0^+$ at fixed $c$. $\square$

## 5. The features realize all boundary jets

**Lemma 5.** $\det\rho$, $\operatorname{Tr}S$ and $\mathcal G$ vanish on $\partial M$, and at $Y=Y(N,x,T)$
$$D\det\rho=N\,\delta\rho_{22},\qquad D\operatorname{Tr}S=N(T_{11}+T_{22})\,\delta\rho_{22},\qquad D\mathcal G=4N\sum_\nu x_\nu\operatorname{Re}\delta X_{\nu,22}+4|x|^2\delta\rho_{22}.$$

*Proof.* At $Y$, $\operatorname{adj}\rho=NE_{22}$ and $X_\nu=x_\nu E_{11}$. So $\det\rho=0$, $S=0$ and $d_\nu=0$. By invariance (Lemmas 1 and 2(c)) the three functions vanish on $\partial M$. The first formula is clear. For the second, $X_\nu\operatorname{adj}(\rho)=0$ at $Y$, so only the variation of $\operatorname{adj}\rho$ contributes to the second term of $S$, and $(\delta\operatorname{adj}\rho)_{11}=\delta\rho_{22}$. This gives $D\operatorname{Tr}S=(N\operatorname{Tr}\tau-\frac12|x|^2)\delta\rho_{22}$ with $\operatorname{Tr}\tau=T_{11}+T_{22}+\frac{|x|^2}{2N}$. For the third, $\delta d_\nu=2\operatorname{Re}(N\delta X_{\nu,22}+x_\nu\delta\rho_{22})$, $d_\nu=0$ and $\partial_\nu n=2x_\nu$. $\square$

**Lemma 6.** Let $e\in C^1(M)^G$ vanish on $\partial M$. Let $C$ be a compact set of parameters $(N,x,T)$ with $N>0$ and $T\ge0$, and let $\eta>0$. There is a polynomial $P$ in $\mathbf f$ that vanishes on $\partial M$ with $|D(e-P)(Y(N,x,T))|\le\eta$ for all $(N,x,T)\in C$.

*Proof.* We may enlarge $C$ so that it is invariant under rotations of $x$. Let $C'$ be its image under $(N,x,T)\mapsto(N,x,T_{11})$. Let $\varepsilon'>0$. By the Weierstrass theorem there are polynomials within $\varepsilon'$ of $r_0,r_1$ and of the components of $\beta$ on $C'$. Average the first two over $SO(3)$, and replace the third, $V$, by $\int R^{-1}V(N,Rx,a)\,dR$. By the transformation rules the errors stay at most $\sqrt3\,\varepsilon'$. The averages of the first two are polynomials $R_0,R_1$ in $(N,|x|^2,a)$ (proof of Lemma 4). The averaged field $\bar V$ is an equivariant polynomial field. Rotations about $x$ show that $\bar V(x)$ is a multiple of $x$. The polynomial $x\cdot\bar V$ is invariant and vanishes at $x=0$, so it equals $|x|^2B(N,|x|^2,a)$ with a polynomial $B$, and $\bar V=Bx$. Put, with $R_0,R_1,B$ evaluated at $(n,\frac14|\nabla n|^2,A)$,
$$P=\frac1n\Big[\tfrac14B\,\mathcal G+\Big(R_0-AR_1-\frac{|\nabla n|^2}{4n}B\Big)\det\rho+R_1\operatorname{Tr}S\Big].$$
$P$ is a polynomial in $\mathbf f$ and vanishes on $\partial M$. Since the three factors vanish at $Y$, only their derivatives count. By Lemma 5 and $A(Y)=T_{11}$,
$$DP(Y)=B\sum x_\nu\operatorname{Re}\delta X_{\nu,22}+\Big[\frac{|x|^2}NB+R_0-T_{11}R_1-\frac{|x|^2}NB+R_1(T_{11}+T_{22})\Big]\delta\rho_{22}=\sum(Bx)_\nu\operatorname{Re}\delta X_{\nu,22}+(R_0+R_1T_{22})\delta\rho_{22}.$$
Compare with Theorem B(b). The difference is at most $\sqrt3\,\varepsilon'(2+\max_C|T_{22}|)$. Choose $\varepsilon'$ small. $\square$

## 6. Cutoff near the boundary

Define $\omega\ge0$ by $\omega^2=(\det\rho)^2+|d|^2+\sum_\nu|\vec m\times\vec l_\nu|^2$, where $L_\nu=\frac12(l_{0\nu}+\vec l_\nu\cdot\vec\sigma)$. $\omega^2$ is a $G$-invariant polynomial in $X$.
On the slice, for $0\le\theta\le1$, $L_{\nu,12}=\theta Ntq_\nu$, $|\vec m\times\vec l_\nu|=2|N-\theta t^2||L_{\nu,12}|$ and $d_\nu=2\theta(t^2x_\nu+Ntp_\nu)$. So
$$\omega(Z^\theta)^2=\theta^2\big[N^2t^4+4|t^2x+Ntp|^2+4N^2(N-\theta t^2)^2t^2|q|^2\big].\tag{6.1}$$

**Lemma 7.** Let $K_1\subset M$ be compact. There are constants $C_*,c_*>0$ depending only on $K_1$ with the following property. Let $R\in C^1(M)^G$ vanish on $\partial M$, let $\eta>0$, and let $|DR|\le\eta$ on $K_2\cap\partial M$, with $K_2$ from Lemma 2(d). Then there are $\delta>0$ and $R'\in C^1(M)^G$ with $\|R-R'\|_{C^1(K_1)}\le C_*\eta$ and $R'(X)=0$ for all $X\in K_1$ with $\det\rho<c_*\delta^2$.

*Proof.* $C_1,C_2,\dots$ denote constants $\geq1$ depending only on $K_1$.

(i) *Size of $\omega$.* Every $X\in K_1$ with $\det\rho>0$ is $gZ$ with parameters in $\mathcal P$. By (6.1), $\omega(X)=\omega(Z)\le C_1t$. As $\det\rho=Nt^2$, we get $\det\rho\ge4c_*\omega^2$ on $K_1$ for a suitable $c_*>0$. On $\partial M$ all terms of $\omega$ vanish: at $Y$ we have $d=0$ and $L_\nu=2Nx_\nu E_{11}$, which is parallel to $\rho$. In $M\setminus\partial M$, $\omega\ge\det\rho>0$.
Let $\delta_1=\frac1{16}\min_{K_1}n^2$. If $\omega(X)\le\delta_1$, then $t^2\le\omega/N\le N/4$, because $N\ge n/2$ gives $N^2/4\ge\delta_1$. Then (6.1) with $\theta=1$ gives $t|p|\le\frac{\omega}{2N}+\frac{|x|\omega}{N^2}$ and $t|q|\le\frac{\omega}{2N(N-t^2)}\le\frac{2\omega}{3N^2}$. Therefore
$$t^2+t|p|+t|q|\le C_2\,\omega(X).\tag{6.2}$$
Also $N-\theta t^2\le\frac43(N-t^2)$, so $\omega(Z^\theta)\le\frac43\omega(X)$ for $\theta\in[0,1]$.

(ii) *Size of $DR$.* By Lemma 2(c),(d) and (0.1), $|DR|\le C_3\eta$ on $K_1\cap\partial M$. The set $\{X\in K_1\cup K_2:|DR(X)|\ge2C_3\eta\}$ is compact and does not meet $\partial M$, so $\omega$ has a positive lower bound on it. Hence there is $\delta_2>0$ with $|DR|\le2C_3\eta$ on $(K_1\cup K_2)\cap\{\omega\le\delta_2\}$.

(iii) *Size of $R$.* Let $\delta=\min(\delta_1,\frac34\delta_2)$ and $X\in K_1$ with $0<\omega(X)\le\delta$. The path $\theta\mapsto Z^\theta$ lies in $K_2\cap\{\omega\le\delta_2\}$, has constant speed at most $t^2+t|q|+t|p|$, and ends at $Z^0\in\partial M$, where $R=0$. So by (6.2)
$$|R(X)|=|R(Z)|\le2C_3\eta\,C_2\,\omega(X).$$
This is the only place where the unbounded part of $G$ is used, and it costs nothing because $R$ and $\omega$ are invariant.

(iv) *Cutoff.* Let $\chi\in C^\infty(\mathbb R,[0,1])$ with $\chi=1$ on $(-\infty,\frac14]$ and $\chi=0$ on $[1,\infty)$. Put $R'=R\,(1-\chi(\omega^2/\delta^2))\in C^1(M)^G$. On $K_1$, $R-R'=R\chi$ is supported in $\{\omega\le\delta\}$. $\omega^2$ is a sum of squares of polynomials $u_i$, so $|D\omega^2|=2|\sum u_iDu_i|\le C_4\omega$ on $K_1$. Then on $K_1\cap\{\omega\le\delta\}$
$$|D(R\chi)|\le|DR|+|R|\,|\chi'|\,\frac{|D\omega^2|}{\delta^2}\le2C_3\eta+2C_3C_2\eta\,\omega\cdot\max|\chi'|\cdot\frac{C_4\omega}{\delta^2}\le C_5\eta,$$
and $|R\chi|\le2C_3C_2\eta\,\delta\le C_6\eta$, since $\delta\le\delta_1$. If $X\in K_1$ and $R'(X)\ne0$, then $\omega^2>\delta^2/4$, so $\det\rho\ge4c_*\omega^2>c_*\delta^2$ by (i). $\square$

$C_*$ does not depend on $R$, $\eta$ or $\delta$. So $\eta$ can be fixed first.

## 7. The interior part

**Lemma 8 ($C^1$ Weierstrass theorem).** Let $h$ be $C^1$ on an open set $O\subset\mathbb R^k$ and let $B\subset O$ be compact. For every $\varepsilon>0$ there is a polynomial $p$ with $\sup_B|p-h|+\sup_B|Dp-Dh|\le\varepsilon$.

*Proof.* Multiply $h$ by a smooth function that is 1 near $B$ and has compact support in $O$. So let $h\in C^1_c(\mathbb R^k)$. Let $\varrho$ be such that $B$ and the support of $h$ lie in the ball of radius $\varrho/2$ about 0. Let $J_j(v)=c_j(1-|v|^2/\varrho^2)^j$ for $|v|\le\varrho$ and 0 otherwise, with integral 1. These kernels concentrate at 0. For $|w|\le\varrho/2$, $(h*J_j)(w)=\int h(v)c_j(1-|w-v|^2/\varrho^2)^jdv$ is a polynomial in $w$, since $|w-v|\le\varrho$ on the support of $h$. And $h*J_j\to h$, $D(h*J_j)=(Dh)*J_j\to Dh$ uniformly. $\square$

**Lemma 9.** Let $K\subset M$ be compact, $r>0$ such that $K_1=\{X\in M:\operatorname{dist}(X,K)\le r\}$ is compact, $\kappa>0$, and $R'\in C^1(M)^G$ with $R'(X)=0$ for all $X\in K_1$ with $\det\rho<\kappa$. For every $\varepsilon>0$ there is $\bar p\in\mathbb R[W]^{K_{\rm cpt}}$ with $\|\bar p\circ\pi-R'\|_{C^1(K)}\le\varepsilon$.

*Proof.* For $\rho>0$ let
$$\sigma(\rho,L,S)=\Big(\rho,\ \tfrac12\rho^{-1}L_\nu,\ \tfrac{S}{\det\rho}+\tfrac18\sum_\nu\rho^{-1}L_\nu\rho^{-1}L_\nu\rho^{-1}\Big).$$
It is smooth, $K_{\rm cpt}$-equivariant, and $T(\sigma(\rho,L,S))=S/\det\rho$. So $\sigma$ maps $\{\rho>0,S\ge0\}$ into $M$.
*Every $X\in M$ with $\det\rho>0$ is shift equivalent to $\sigma(\pi(X))$.* Indeed $\rho X_\nu-\frac12L_\nu=\frac12(\rho X_\nu-X_\nu^\dagger\rho)=:iH_\nu$ with $H_\nu$ Hermitian. So $X_\nu=\frac12\rho^{-1}L_\nu+ig_\nu\rho$ with $g_\nu=\rho^{-1}H_\nu\rho^{-1}$ Hermitian. The shift by $-g_\nu$ takes $X_\nu$ to $\frac12\rho^{-1}L_\nu$ and keeps $\rho$ and $S$. As $\tau$ is determined by $\rho,X_\nu,S$, the result is $\sigma(\pi(X))$.

Let $U\supset M$ be open such that $R'$ is $C^1$ on $U$. Let $\zeta\in C^\infty(\mathbb R)$ with $\zeta=0$ on $(-\infty,\kappa/2]$ and $\zeta=1$ on $[\kappa,\infty)$. Let $W_+=\{(\rho,L,S):\rho\ge0,\operatorname{Tr}\rho>0,S\ge0\}$. Let $O_1=\{\rho>0,\ \sigma\in U\}$ and $O_2=\{\operatorname{Tr}\rho>0,\det\rho<\kappa/2\}$. Both are open and $W_+\subset O_1\cup O_2$. Define $H=\zeta(\det\rho)\,R'\circ\sigma$ on $O_1$ and $H=0$ on $O_2$. The definitions agree on $O_1\cap O_2$. So $H$ is $C^1$ on $O_1\cup O_2$. It is $K_{\rm cpt}$-invariant on $W_+$, which is the closure of its interior in $\{\operatorname{Tr}\rho>0\}$. So $DH$ is equivariant on $W_+$.
For $X\in K_1$ we have $R'(X)=H(\pi(X))$: if $\det\rho=0$ both sides are 0. If $\det\rho>0$ then $R'(X)=R'(\sigma(\pi(X)))$, and $\zeta(\det\rho)R'(X)=R'(X)$ by hypothesis. $K_1$ contains a relative neighbourhood of $K$ in $M$, and $M^\circ$ is dense in $M$. So also $DR'=D(H\circ\pi)$ on $K$.

$B=K_{\rm cpt}\cdot\pi(K)\subset W_+$ is compact. By Lemma 8 there is a polynomial $p$ with $C^1(B)$ distance at most $\varepsilon'$ from $H$. Its average $\bar p$ over $K_{\rm cpt}$ (normalized Haar measure) has at most the same distance, because $B$ is invariant, the action is orthogonal, $H$ is invariant and $DH$ is equivariant on $B$. Then $\|\bar p\circ\pi-R'\|_{C^1(K)}\le(1+\sup_K\|D\pi\|)\,\varepsilon'$. $\square$

### Proof of Theorem A

Membership in $\mathcal A_{\rm poly}$ is Lemma 1. Let $K,e,\varepsilon$ be given. Since $M$ is closed in $\{n>0\}$ there is $r>0$ such that $K_1$ in Lemma 9 is compact. Take $C_*,c_*$ from Lemma 7 and $K_2$ from Lemma 2(d).
1. Let $e_1$ be as in Lemma 4. Then $e-e_1\in C^1(M)^G$ vanishes on $\partial M$. Let $P_1$ be a polynomial in $\mathbf f$ with $\|P_1-e_1\|_{C^1(K)}\le\varepsilon/3$.
2. $K_2\cap\partial M$ consists of the points $Z^0$, with parameters in $\mathcal P$, and of the points $Z^\theta$ with $\theta t=0$. They are all of the form $Y(N,x,T)$ with $(N,x,T)$ in a compact set. By Lemma 6 there is a polynomial $P_2$ in $\mathbf f$, zero on $\partial M$, such that $R:=e-e_1-P_2$ satisfies $|DR|\le\eta:=\varepsilon/(3C_*)$ on $K_2\cap\partial M$.
3. $R\in C^1(M)^G$ vanishes on $\partial M$. Lemma 7 gives $\delta$ and $R'$ with $\|R-R'\|_{C^1(K_1)}\le\varepsilon/3$ and $R'=0$ on $K_1\cap\{\det\rho<c_*\delta^2\}$.
4. Lemma 9 with $\kappa=c_*\delta^2$ gives $\bar p$ with $\|\bar p\circ\pi-R'\|_{C^1(K)}\le\varepsilon/3$. As $\bar p$ is a polynomial in $q_1,\dots,q_m$, $\bar p\circ\pi$ is a polynomial in $\mathbf f$.

So $P_1+P_2+\bar p\circ\pi$ is a polynomial in $\mathbf f$ within $\varepsilon$ of $e$ in $C^1(K)$. The tuple $\mathbf f$ does not depend on $K$, $e$ or $\varepsilon$. $\blacksquare$

## 8. An explicit list of generators

Coordinates on $W$: $n$ and $\vec m$ for $\rho$, $l_0\in\mathbb R^3$ (orbital vector) and the 3x3 matrix $\Lambda=(l_{\nu a})$ for $L_\nu=\frac12(l_{0\nu}+\vec l_\nu\cdot\vec\sigma)$, $s_0$ and $\vec s$ for $S$. $SO(3)_{\rm orb}$ acts on $\nu$, $SO(3)_{\rm spin}$ on $\vec m$, $\vec s$ and the index $a$. Time reversal changes the sign of $\vec m,\vec s,\Lambda$. Let $\Lambda_1,\Lambda_2,\Lambda_3$ be the columns of $\Lambda$ and put
$$y=\Lambda^{\mathsf T}l_0,\qquad C=\Lambda^{\mathsf T}\Lambda,\qquad c=(\det[l_0,\Lambda_2,\Lambda_3],\det[l_0,\Lambda_3,\Lambda_1],\det[l_0,\Lambda_1,\Lambda_2]).$$

**Lemma 10.** (a) $\mathbb R[W]^{SO(3)\times SO(3)}$ is generated by the 257 polynomials: $n$, $s_0$, $|l_0|^2$, $\det\Lambda$, $\operatorname{tr}C^k$ ($k=1,2,3$), $v\cdot C^kw$ for the 10 unordered pairs $v,w\in\{\vec m,\vec s,y,c\}$ and $k=0,1,2$, and $\det[g_1,g_2,g_3]$ for the 220 three-element subsets of $\{C^kv:k=0,1,2,\ v=\vec m,\vec s,y,c\}$.
(b) $\mathbb R[W]^{K_{\rm cpt}}$ is generated by the time-even ones among them and by the products of two time-odd ones that are not both of the type $\det[g_1,g_2,g_3]$. This list has 1301 elements. (Odd are $\det\Lambda$ and all expressions with an odd number of the vectors $\vec m,\vec s,y$.)

*Proof.* We use the first fundamental theorem for $SO(3)$ (Weyl): polynomial invariants of vectors in $\mathbb R^3$ are polynomials in the dot products and the 3x3 determinants. A product of two determinants is a Gram determinant, so each monomial can be taken with at most one determinant.
(a) *Orbital step.* The $SO(3)_{\rm orb}$-invariants of $l_0,\Lambda_1,\Lambda_2,\Lambda_3$ are generated by $|l_0|^2$, the entries of $y$ and $C$, $\det\Lambda$ and the entries of $c$. So the polynomial ring in $n,s_0,|l_0|^2,\det\Lambda$, three vectors' worth of variables for each of $\vec m,\vec s,y,c$ and a symmetric matrix $C$ maps onto $\mathbb R[W]^{SO(3)_{\rm orb}}$. This map is $SO(3)_{\rm spin}$-equivariant ($c$ is a vector under proper rotations). By averaging, spin invariants are images of spin invariants.
*Spin step.* It remains to find the $SO(3)$-invariants of a symmetric matrix $C$ and vectors $v_1,\dots,v_4$. Take such an invariant, homogeneous of degree $k$ in $C$, and polarize it to an invariant $I(C_1,\dots,C_k,v)$, symmetric and multilinear in $C_1,\dots,C_k$. For $C_i=u_iu_i^{\mathsf T}$ it is an invariant of the vectors $u_i,v_j$, of degree exactly 2 in each $u_i$. So it is a linear combination of products of dot products and at most one determinant in which each $u_i$ occurs exactly twice. Join the two occurrences of each $u_i$. Each product then becomes a product of factors of the forms $\operatorname{tr}(C_{i_1}\cdots C_{i_j})$, $v\cdot C_{i_1}\cdots C_{i_j}w$, $\det[C_{i_1}\cdots v,\,C_{j_1}\cdots w,\,C_{k_1}\cdots z]$ and $\sum_{abe}\varepsilon_{abe}(C_{i_1}\cdots C_{i_j})_{ab}(C_{k_1}\cdots v)_e$. These expressions are multilinear in the $C_i$, and the matrices $uu^{\mathsf T}$ span the symmetric matrices, so the identity holds for all symmetric $C_i$. Put $C_i=C$. The last form vanishes because $C^j$ is symmetric. By the Cayley-Hamilton theorem powers $C^k$ with $k\ge3$ reduce to $k\le2$ in the second and third form, and $\operatorname{tr}C^k$ with $k\ge4$ reduces to $k\le3$. A determinant with two equal columns is 0 and a permutation changes only the sign. This leaves the list.
(b) By averaging over $\mathbb Z_2^T$, the even invariants are spanned by the monomials in the 257 generators with an even number of odd factors. If two odd factors are of type $\det[g_1,g_2,g_3]$, replace their product by the Gram determinant. Its entries $C^iv\cdot C^jw=v\cdot C^{i+j}w$ are polynomials in the generators that are not of this type. Every monomial of the result is even, because parity is multiplicative on the graded polynomial ring in the generators and the product was even. (Replace each generator by itself times its parity sign and keep the even part.) After finitely many steps each monomial has at most one odd factor of determinant type. The number of odd factors is even, so they can be paired as in the statement. The program `verify.py` counts 1301. $\square$

The list is explicit but not minimal. `verify.py` compares it in degrees 1 to 6 with the dimensions computed from characters. They agree.

## 9. Relation to known results and scope

- Known before, from the problem statement: closedness of $M$, the matrices $T$ and $S$, the interior case $|\vec m|<n$. The new part is everything at $|\vec m|=n$: Theorem B, Lemmas 5 to 7, and so Theorem A.
- Tougeron's closure theorem (stated in arXiv:1101.4623, Theorem 6.1) describes the $C^\infty$ closure of the algebra generated by an injective smooth map. Here $\mathbf f$ is constant on gauge orbits, the class is $C^1$ and $M$ is a closed set with boundary, so it does not apply.
- arXiv:2104.12733, Section 7, says that for approximation by invariant polynomials "the case of a general group is yet to be solved" and gives a counterexample for $\mathbb R^\times$. So Theorem A does not follow from a general principle. Uniform $C^k$ approximation by invariant polynomials for permutation groups is in arXiv:2403.01339.
- Not claimed: finite generation of $\mathcal A_{\rm poly}$, minimality of $D$, density in $C^2$, or approximation rates.
E
grep -n ';' proof.md | head; grep -c . proof.md
````

### TOOL RESULT  2026-12-28T12:02:33

````
36:$$\mathbf f=\big(\tfrac1n,\;A,\;|\nabla n|^2,\;\mathcal G,\;q_1\circ\pi,\dots,q_m\circ\pi\big),\qquad D=m+4 .$$
42:$$Y(N,x,T)=\big(NE_{11},\;x_\nu E_{11},\;T+\tfrac{|x|^2}{2N}E_{11}\big)\in\partial M .$$
149
````

### TOOL CALL Bash  2026-12-28T12:03:17

````
command:
cd /WORK/PC-9011289/out; cat > ../edit2.py <<'E'
p=open('proof.md').read()
def r(a,b):
    global p
    assert p.count(a)==1,(p.count(a),a[:60]); p=p.replace(a,b)
p=p.replace(r'\;','\\ ')
i=p.index("If two odd factors are of type"); j=p.index("After finitely many steps each monomial")
p=p[:i]+r"""If two odd factors are of type $\det[g_1,g_2,g_3]$ and $\det[g_1',g_2',g_3']$, replace their product by the Gram determinant $\det(g_i\cdot g_j')$. Each term of its expansion is a product of three dot products that uses each of the six vectors once, so it is even. Each dot product is $C^iv\cdot C^jw=v\cdot C^{i+j}w$, and by the Cayley-Hamilton theorem (whose coefficients are polynomials in $\operatorname{tr}C^k$, hence even) it is a polynomial in generators that are not of determinant type, with every term of the same parity as the dot product. So all new monomials again have an even number of odd factors and fewer factors of determinant type. """+p[j:]
r("three vectors' worth of variables for each of $\\vec m,\\vec s,y,c$","a vector variable for each of $\\vec m,\\vec s,y,c$")
r("generate it.\n","generate it.\n") if "generate it.\n" in p else None
open('proof.md','w').write(p)
v=open('verify.py').read()
a='omega2(q2, unpack(z)[0]) <= w1 * 4, "omega grows along the segment"'
assert a in v
v=v.replace(a,'omega2(q2, unpack(z)[0]) <= w1 * F(16, 9), "omega^2 grows by more than (4/3)^2 along the segment"')
a='errs[-1][1] < .2 * errs[0][1], "error does not fall")'
assert v.count(a)==1
v=v.replace(a,'errs[-1][1] < .04, "error does not fall below 0.04")')
a='sup[-1] < .2 * sup[0], "cutoff error does not fall")'
assert v.count(a)==1
v=v.replace(a,'sup[-1] < .001, "cutoff error does not fall below 0.001")')
v=v.replace("(about one minute, needs numpy)","(about 20 seconds, needs numpy)")
open('verify.py','w').write(v)
E
python3 -I ../edit2.py && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n CLAIM check_output.txt | cut -c1-60; tail -4 check_output.txt | cut -c1-200; grep -n ';' proof.md | head -3; rm -f runs/v1.log; rmdir runs; ls
D=$(date -u +%FT%TZ)
cat >> log.md <<E
- $D Checker with six claims finished. Generator list agrees with the character count in degrees 1 to 6.
- $D Dead end: a least-squares fit as illustration in claim 6 overfitted at high degree (largest error 11.8 at degree 8). Replaced by explicit Chebyshev approximants, whose error falls.
- $D Independent finite-difference test on a non-polynomial invariant, from the raw formulas of the problem: the boundary gradient has the form of Theorem B.
- $D Repeated the search for prior work (public issues, papers, theses, personal pages, Zenodo). Nothing found that answers the question.
- $D Full proof written and checked line by line. Theorem A (answer Yes), Theorem B (boundary jets), explicit dictionary with D = 1305.
E
cat >> sources.md <<'E'
- Problem statement and proposal text, Physics Commons issue 11289. Definitions, items 1 to 4 (closedness, covariant matrices, interior case).
- https://arxiv.org/abs/2106.06610 (Lemmas 1 and 2). Statement of the first fundamental theorem for O(d) and SO(d), used in Lemma 10. The original source is Weyl, The Classical Groups, not opened.
- https://arxiv.org/abs/2403.01339 (abstract). Uniform C^k approximation by invariant polynomials for subgroups of the symmetric group.
E
cat >> ../notes.md <<'E'
## Checklist of step 3 (all done)
- Bounds: only allowances in verify.py: 16/9 on omega^2 along segment (upper, (4/3)^2, proof Lemma 7 i), len2 bound (upper, from triangle ineq). No stored decimals in proofs.
- Printed numbers: README quotes only 0.04 and 0.001, tested in claim 6.
- PASS meaning: claim lines say exact test / illustration, theorem by proof.md.
- Lemma ends: T_11=0 (w=0, limit), x=0 (alpha=beta=0), c=0 (Lemma 3), N=t^2 (m=0) fine, theta=0, omega=0. Checked by hand.
- Model: same X, group, C^1 norm (equivalent coordinates), all compacts, f fixed before K,e,eps.
- Claim type: full solution. Closest earlier: proposal item 4 (interior), Tougeron, 2104.12733.
E
````

### TOOL RESULT  2026-12-28T12:03:35

````
exit 0
3:CLAIM 1: PASS - the listed features are G_tot-invariant (e
7:CLAIM 2: PASS - the listed generators span all K_cpt-invar
10:CLAIM 3: PASS - boundary values and gradients of all list
12:CLAIM 4: PASS - det, Tr S and G realize every boundary je
14:CLAIM 5: PASS - slice, segment and omega estimates of the
17:CLAIM 6: PASS - numerical illustration of the density the
CLAIM 5: PASS - slice, segment and omega estimates of the cutoff lemma (exact test on random slices, general case by proof.md)
   degree of the explicit polynomial and largest C^1 error on 4000 points: 12: 1.048, 28: 0.216, 80: 0.111, 240: 0.061, 800: 0.035
   sup |D(R chi)| for cutoff 1e-1, 1e-2, 1e-3, 1e-4: 0.5434, 0.0351, 0.0045, 0.0004
CLAIM 6: PASS - numerical illustration of the density theorem only. The theorem itself (answer YES) is proved in proof.md
check_output.txt
log.md
proof.md
sources.md
verify.py
````

### TOOL CALL Bash  2026-12-28T12:04:06

````
command:
cd /WORK/PC-9011289/out; cat > ../mk.py <<'E'
import json,re
p=open('proof.md').read()
a="We use the first fundamental theorem for $SO(3)$ (Weyl): "
assert a in p
p=p.replace(a,"We use the first fundamental theorem for $SO(3)$ (due to Weyl, stated in arXiv:2106.06610, Lemma 2): ")
open('proof.md','w').write(p)
open('README.md','w').write(r"""# Answer YES: a finite invariant dictionary is C^1-dense up to and including |m| = n

**Question (proposal 11289).** Is there one finite tuple $\mathbf f$ of $n^{-k}$-rational $G_{tot}$-invariants on the realizable domain
$\{n>0, |m|\le n\}$ whose polynomials approximate every $G_{tot}$-invariant $C^1$ function in $C^1(K)$ for every compact $K$?

**Answer: yes.** An explicit tuple has $D = 1305$ components: $1/n$, $A$, $|\nabla n|^2$, $\nabla n\cdot d$ and 1301 polynomials in
the shift-invariant matrices $\rho$, $L_\nu = \rho X_\nu + X_\nu^\dagger\rho$, $S = \det(\rho)\tau - \frac12\sum X_\nu \mathrm{adj}(\rho) X_\nu^\dagger$. Here
$A = [\mathrm{Tr}(\rho\tau) + \frac12 \mathrm{Re}\sum \mathrm{Tr} X_\nu^2 - \frac14|\nabla n|^2]/n$ and $d_\nu = 2\mathrm{Re}\,\mathrm{Tr}(\mathrm{adj}(\rho)X_\nu)$.
All compact sets are covered, including those with $m = 0$ and $|m| = n$. No extra hypothesis is needed.

## Why it is true
At $|m| = n$ the gauge parameter that acts on the empty spin channel can go to infinity while the densities stay bounded.
Continuity of the gradient along these moves is very restrictive. An invariant that vanishes on the boundary has there the gradient
$(r_0 + r_1 T_{22})\,\delta\rho_{22} + \beta\cdot \mathrm{Re}\,\delta X_{22}$, where $r_0, r_1, \beta$ depend only on $n$, $\nabla n$ and $T_{11}$ (Theorem B).
Exactly these gradients are realized by $\det\rho$, $\mathrm{Tr} S$ and $\nabla n\cdot d$. The rest is cut off near the boundary with an
error that does not depend on the cutoff width, and the remaining part is handled by a compact group.

## Claims
1. The listed features are invariant under the full group. (Proved: Lemma 1. Exact test.)
2. The 1301 polynomials generate all invariants of the compact group on $(\rho, L, S)$. (Proved: Lemma 10. Test: ranks equal the character count in degrees 1 to 6.)
3. Boundary rigidity, Theorem B: values and gradients of $C^1$ invariants at $|m| = n$ have the form above. (Proved: Sections 3 and 4. Exact test on the 261 generators before time reversal.)
4. $\det\rho$, $\mathrm{Tr} S$, $\nabla n\cdot d$ realize every such gradient. (Proved: Lemmas 5 and 6. Exact test of the formulas.)
5. Cutoff estimate with a constant independent of the width. (Proved: Lemma 7. Exact test of the slice identities and bounds.)
6. Theorem A, the answer YES. (Proved in `proof.md`. The program only illustrates it: for one invariant that is $C^1$ and not $C^2$, the largest $C^1$ error
   of explicit polynomials on 4000 sampled points falls below 0.04, and the cutoff error falls below 0.001.)

## Reproduce
`python3 -I verify.py` (numpy, about 20 seconds, one core). It exits 0 only if all six lines say PASS. Saved output: `check_output.txt`.
The program does not check the written proof. It tests its formulas. Negative controls are in claims 1 to 4.

## Closest earlier results
- The proposal itself (item 4) has the answer on compact sets with $|m| < n$ and the matrices $S$ and $T_{cov}$. It calls $|m| = n$ open. New here: everything at $|m| = n$.
- Tougeron's closure theorem (as stated in arXiv:1101.4623, Theorem 6.1) needs an injective smooth map, so it does not apply to gauge invariants.
- arXiv:2104.12733, Section 7, says of approximation by invariant polynomials that "the case of a general group is yet to be solved". We settle this group and domain, not the general case.

## What stays open
Finite generation of the algebra $\mathcal A_{poly}$, the smallest $D$, density in $C^2$, and approximation rates. None of these is part of the question.
""")
src=[
"Physics Commons issue 11289 (problem statement), https://github.com/ (issue 11289 of the Physics Commons), definitions and items 1 to 4",
"Villar et al., arXiv:2106.06610, https://arxiv.org/abs/2106.06610, Lemmas 1 and 2 (first fundamental theorem for O(d) and SO(d)), used in Lemma 10",
"arXiv:2104.12733, Invariant polynomials and machine learning, https://arxiv.org/abs/2104.12733, Section 7 (general group unsolved, counterexample)",
"arXiv:1101.4623, https://arxiv.org/abs/1101.4623, Section 6 (statement of Tougeron's closure theorem), for comparison",
"arXiv:2403.01339, https://arxiv.org/abs/2403.01339, abstract (C^k approximation for permutation groups), for comparison",
"arXiv:2510.19053, https://arxiv.org/abs/2510.19053, Proposition 4.1 (Schwarz's theorem fails for a discrete Lorentz group), for comparison",
"arXiv:alg-geom/9506001, https://arxiv.org/abs/alg-geom/9506001, Theorems 1.2 and 1.3 (C^k composite property with loss of derivatives), for comparison",
"arXiv:1302.0639, https://arxiv.org/abs/1302.0639, introduction (finite separating sets), for comparison",
"arXiv:2506.19458, https://arxiv.org/abs/2506.19458, abstract (U(1)xSU(2) invariance as an exact constraint)",
"arXiv:1704.07304, https://arxiv.org/abs/1704.07304, abstract and part of Section IV (gauge-invariant functional forms)"]
src[0]="Problem statement, Physics Commons issue 11289, definitions and items 1 to 4 (closedness, covariant matrices, interior case)"
R=dict([setup field],claim="full solution",
title="Yes: an explicit finite invariant dictionary (D = 1305) is C^1-dense on all compacts, |m| = n included",
open_part="The whole yes/no question. The part that was open is the spin-saturated boundary |m| = n, where the gauge orbits drop dimension and the group is not reductive.",
builds_on="None",
result=r"The answer is Yes. We give one explicit tuple $\mathbf f$ of $D = 1305$ invariants, polynomial in $X$ and $1/n$, such that polynomials in $\mathbf f$ approximate every $G_{tot}$-invariant $C^1$ function in $C^1(K)$ for every compact $K$ in the realizable domain, including $m = 0$ and $|m| = n$. The tuple consists of $1/n$, an invariant $A$ that equals the occupied entry $T_{11}$ of the covariant kinetic matrix at $|m| = n$, $|\nabla n|^2$, $\nabla n\cdot\nabla\det\rho$, and 1301 generators of the compact-group invariants of $\rho$, $L_\nu = \rho X_\nu + X_\nu^\dagger\rho$ and $S_{cov}$. The key step is a rigidity theorem at $|m| = n$. If an invariant $C^1$ function vanishes on the boundary, its gradient there is $(r_0 + r_1 T_{22})\delta\rho_{22} + \beta\cdot \mathrm{Re}\,\delta X_{22}$ with $r_0, r_1, \beta$ depending only on $n$, $\nabla n$ and $T_{11}$. These gradients are exactly the ones realized by $\det\rho$, $\mathrm{Tr} S_{cov}$ and $\nabla n\cdot\nabla\det\rho$. A cutoff whose error constant does not depend on its width then reduces the problem to $\det\rho\ge c > 0$, where only a compact group is left.".replace(r"\,"," "),
checker_note="verify.py tests invariance, the boundary gradients of 261 generators, the matching formulas and the slice identities in exact arithmetic, and compares the generator list with character counts up to degree 6. The theorem itself rests on the written proof, and the program only illustrates it numerically.",
sources=src,software="Python 3.12.9, numpy 2.3.4",
notes=["Method: continuity of the gradient along unbounded gauge moves, matching of boundary jets, invariant cutoff, averaging over the compact group.",
"Hypotheses: exactly those of the question. The tuple does not depend on K, on the function or on the accuracy.",
"Closest earlier result: item 4 of the proposal, which has Yes on compact sets inside |m| < n. New here: the boundary |m| = n (Theorem B, Lemmas 5 to 7), and an explicit dictionary.",
"Tougeron's closure theorem (stated in arXiv:1101.4623) needs an injective smooth map and does not apply. arXiv:2104.12733 Section 7 states that approximation by invariant polynomials for a general group is yet to be solved.",
"Stays open: finite generation of the full invariant algebra, the smallest D, density in C^2, rates. None is part of the question.",
"The problem was a pending proposal when this was written."],[setup field])
assert len(R['title'])<=110
json.dump(R,open('summary.json','w'),indent=1)
for f in('README.md','proof.md','log.md','sources.md','summary.json','check_output.txt'):
    t=open(f).read()
    print(f,[t[max(0,m.start()-30):m.end()+20] for m in re.finditer(r';|notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|preparation|\\,',t)][:4])
E
python3 -I ../mk.py; python3 -I /TOOLS/list_issues.py PC-9011289 | head -5; python3 -I /TOOLS/read_paper.py 2106.06610 | sed -n 2,6p | cut -c1-200; python3 -I /TOOLS/read_paper.py 2104.12733 | sed -n 2,3p | cut -c1-200
````

### TOOL RESULT  2026-12-28T12:04:07

````
README.md [']/n$ and $d_\\nu = 2\\mathrm{Re}\\,\\mathrm{Tr}(\\mathrm{', 'e gradient\n$(r_0 + r_1 T_{22})\\,\\delta\\rho_{22} + \\b', '_{22} + \\beta\\cdot \\mathrm{Re}\\,\\delta X_{22}$, wher']
proof.md ['c m|=n$. $M^\\circ:=\\{X:\\rho>0,\\,T(X)>0\\}$.\n\n**Facts ', '\\dagger\\rho,\\quad S=\\det(\\rho)\\,\\tau-\\tfrac12\\sum_\\n', 'delta]=\\big(r_0+r_1T_{22}\\big)\\,\\delta\\rho_{22}+\\sum', "$s$ with $|s|^2=2c$ and $q=2iw\\,s/|s|^2+q'$ with $q'"]
log.md []
sources.md []
summary.json []
check_output.txt []
0 issue(s) name PC-9011289
# Scalars are universal: Equivariant machine learning, structured like classical physics

arXiv:2106.06610 (fetched 2026-12-28)

## Abstract
# Invariant polynomials and machine learning
````

## ASSISTANT  2026-12-28T12:04:14

One negative control in claim 3 is too weak: it only checks that a hard-coded quadratic isn't affine. I'm replacing it with one computed from the actual function, and tightening two README sentences.

### TOOL CALL Bash  2026-12-28T12:04:23

````
command:
cd /WORK/PC-9011289/out; cat > ../edit3.py <<'E'
v=open('verify.py').read()
a='''    prof = [F(c) ** 2 for c in (0, 1, 2)]
    record(3, prof[2] != prof[0] + (prof[1] - prof[0]) * 2, "negative control 2")
'''
assert v.count(a)==1
v=v.replace(a,'''    # det*Tr(T^2) = Tr(S^2)/det is invariant and continuous but not C^1. Near the boundary (rho_22 = 10^-6) its
    # rho_22-derivative is not affine in T_22, while the one of det*Tr T = Tr S is.
    second = []
    for fn in (lambda q: tr(mm(q["S"], q["S"]))[0] * inv(q["det"]), lambda q: tr(q["S"])[0]):
        r = []
        for c in (0, 1, 2):
            z = slice_point(F(1), [F(0)] * 3, F(1), (F(0), F(0)), F(c))
            z[1] = F(1, 10 ** 6)
            r.append(fn(core(seed(z))).g[1])
        second.append(r[2] - 2 * r[1] + r[0])
    record(3, abs(second[0]) > 1 and second[1] == 0, "negative control 2")
''')
v=v.replace("the quadratic profile of det*Tr(T^2) is rejected","det*Tr(T^2), which is not C^1, fails the affine test")
open('verify.py','w').write(v)
r=open('README.md').read()
def s(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
s("Exactly these gradients are realized by $\\det\\rho$, $\\mathrm{Tr} S$ and $\\nabla n\\cdot d$.","All these gradients are matched, to any accuracy, by combinations of $\\det\\rho$, $\\mathrm{Tr} S$ and $\\nabla n\\cdot d$ with coefficients polynomial in the dictionary.")
s("realize every such gradient. (","match every such gradient to any accuracy, and exactly when its coefficients are polynomials. (")
open('README.md','w').write(r)
j=open('summary.json').read()
a="These gradients are exactly the ones realized by"
assert a in j
j=j.replace(a,"All these gradients are matched, to any accuracy, by polynomial combinations of")
j=j.replace("combinations of $\\\\det\\\\rho$, $\\\\mathrm{Tr} S_{cov}$ and $\\\\nabla n\\\\cdot\\\\nabla\\\\det\\\\rho$.","combinations of $\\\\det\\\\rho$, $\\\\mathrm{Tr} S_{cov}$ and $\\\\nabla n\\\\cdot\\\\nabla\\\\det\\\\rho$ with coefficients polynomial in $\\\\mathbf f$.")
open('summary.json','w').write(j)
E
python3 -I ../edit3.py; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; sed -n 8,10p check_output.txt; grep -c 'CLAIM .: PASS' check_output.txt; python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['result'][-520:]);print(len(d['title']))"
echo "- $(date -u +%FT%TZ) Last public issue search: nothing on this problem. Negative control of claim 3 now computed from the function itself. Deliverables final." >> log.md; ls -la; echo "- DONE, all deliverables final" >> ../notes.md
````

### TOOL RESULT  2026-12-28T12:04:42

````
exit 0
   261 generators, 10 exact boundary points, all gradients have the form of Theorem B
   negative controls: tau_22^2 is rejected, det*Tr(T^2), which is not C^1, fails the affine test
CLAIM 3: PASS - boundary values and gradients of all listed generators have the form of Theorem B (exact, general case by proof.md)
6
n the boundary, its gradient there is $(r_0 + r_1 T_{22})\delta\rho_{22} + \beta\cdot \mathrm{Re} \delta X_{22}$ with $r_0, r_1, \beta$ depending only on $n$, $\nabla n$ and $T_{11}$. All these gradients are matched, to any accuracy, by polynomial combinations of $\det\rho$, $\mathrm{Tr} S_{cov}$ and $\nabla n\cdot\nabla\det\rho$ with coefficients polynomial in $\mathbf f$. A cutoff whose error constant does not depend on its width then reduces the problem to $\det\rho\ge c > 0$, where only a compact group is left.
102
total 100
drwxrwxr-x 2 user user  4096 Dec 28 12:04 .
drwxrwxr-x 7 user user  4096 Dec 28 12:04 ..
-rw-rw-r-- 1 user user  3677 Dec 28 12:04 README.md
-rw-rw-r-- 1 user user  1702 Dec 28 12:04 check_output.txt
-rw-rw-r-- 1 user user  1881 Dec 28 12:04 log.md
-rw-rw-r-- 1 user user 35853 Dec 28 12:04 proof.md
-rw-rw-r-- 1 user user  4254 Dec 28 12:04 summary.json
-rw-rw-r-- 1 user user  1937 Dec 28 12:03 sources.md
-rw-rw-r-- 1 user user 29116 Dec 28 12:04 verify.py
````

## ASSISTANT  2026-12-28T12:04:43

Done.

## USER  2026-12-28T12:13:45

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T12:13:48

````
command:
cd /WORK/PC-9011289; date -u; wc notes_review.md; head -c 16000 notes_review.md; ls -la . out | head -50; python3 -I /TOOLS/list_issues.py PC-9011289 | head -8
````

### TOOL RESULT  2026-12-28T12:13:49

````
Mon Dec 28 12:13:48 UTC 2026
  83 1568 9050 notes_review.md
[setup line removed]
Closest earlier result: Item 4 of the proposal itself (GitHub issue 11289, 2026-12-28): Yes on compact sets inside |m| < n by Hilbert and Schwarz for the compact group. Nothing public on |m| = n. General theory (arXiv:2104.12733, closing section) covers compact and linearly reductive groups only.
[setup line removed]

# Review report, PC-9011289 (proposal 11289), 2026-12-28 12:05 to 12:16 UTC

## 1. Does it settle the whole question?

The question has one part, a yes/no. I copy it in pieces.

- "closed realizable domain X32+, including m = 0 and |m| = n". Settled. Theorem A is stated for every compact K in X32+. The boundary is handled by Theorem B and Lemmas 5 to 7. m = 0 is an interior point for the compact group argument (Lemma 9) and needs nothing special.
- "G_tot = (SO(3)_spin x| R^12) x| (SO(3)_orb x Z_2^T) as specified". Settled. Same action (Section 0 of the proof). I rebuilt the action from the problem text and the features are invariant to 1e-12 (T1 below).
- "finite tuple f in (A_poly)^D". Settled. D = 1305, explicit. All components are polynomials in X and 1/n (Lemma 1).
- "for every compact K, every e in C^1(X32+)^{G_tot} (C^1 extension to a neighbourhood in {n > 0}), every eps". Settled. No hypothesis is added. Invariance is used on X32+ only, as in the question. f does not depend on K, e or eps.
- "a polynomial psi with ||psi(f) - e||_{C^1(K)} <= eps". Settled. The approximant P_1 + P_2 + pbar(pi) is a polynomial in f. The norm is the one of the question up to a fixed linear change of coordinates.

No word was narrowed. "full solution" is the right claim type.

## 2. Proof (read line by line)

I found no gap. Notes per step.

- Lemma 1 (invariance). Checked by hand (shift terms) and numerically. Correct.
- Lemma 2 (slices). The gauge choice in (b) is right: g_12 removes X_21 and adds t^2 conj(X_21)/N to X_12. Parameters are bounded on compacts because |Qhat|^2 <= 2 Tr tau. T(Z^theta) = T + (1 - theta)/2 sum QQ^+ confirmed numerically (3e-15).
- (2.1) and Z(t,s) = Gamma_{s/t} Z(t,0). Rederived by hand and confirmed numerically (4e-15).
- Theorem B(a), Lemma 3, Lemma 4. Correct. The reflection E(a) -> 2E(0) - E(-a) is C^1. A = T_11 on the slice (checked, 1e-16).
- Theorem B(b). Step 1: dimension count 19 tangent + 13 normal = 32 agrees. Step 2: correct sign. Step 3: I rederived all three lines of (4.1). Step 4: the argument "multiple of s and multiple of x, s orthogonal to x" is valid over C because s and x are real and independent. Step 6: odd and even parts give b and k, b_3 = 0, the sets Omega_{eta,phi} cover the interior of {ac >= |w|^2}, phase rotation kills Lambda. The case a = 0 follows by continuity. Correct.
- Lemma 5, Lemma 6. Formulas rederived by hand and by finite differences (T3). The algebra of DP(Y) is right.
- Lemma 7 (cutoff). (6.1) confirmed numerically. The chain of constants is sound: C_* depends on K_1 only, delta is chosen after eta. The path Z^theta stays in K_2 and in {omega <= delta_2} by the factor 4/3.
- Lemma 8, Lemma 9. Standard. H is C^1 on an open set that contains W_+, and DH is equivariant on W_+ because W_+ is the closure of its interior.
- Order of choices in the proof of Theorem A: K, r, K_1, (C_*, c_*, K_2), eta, P_2, R, delta, R', kappa, pbar. No circularity.
- Lemma 10. The orbital step and the polarization step are correct. I recounted the list by hand: even generators 6 + 21 + 109 = 136, odd non-determinant 10, odd determinant 111, so 136 + 55 + 1110 = 1301. Theorem A does not depend on Lemma 10 (Hilbert finiteness is enough). Only the number D = 1305 does.

## 3. My own numbers (ref/ref_check.py, runs/ref_check.log)

Written from the problem text (n, m, j, J, tautilde, D_nu m, S_cov) and from the definitions in the proof. numpy floats, finite differences.

- T1. 19 scalar invariants (tautilde, |Dm|^2, Tr S, A, G, det, omega^2, mixed ones, one with det Lambda) under 200 random 
[... 7242 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:13:55

````
command:
cd /WORK/PC-9011289; T=/TOOLS
python3 -I $T/read_paper.py 2104.12733 | grep -nE '^ *[0-9]+: #' | cut -c1-120 | tail -30; python3 -I $T/read_paper.py 2106.06610 --lines 247-262 | cut -c1-500
grep -n 'Section 7\|2104.12733' out/*.md out/summary.json | cut -c1-260; grep -n '261' out/README.md out/summary.json out/verify.py | cut -c1-220; grep -n 'Weyl' out/* | cut -c1-260; grep -n '2401.07581\|1101.4623' out/* | cut -c1-200
````

### TOOL RESULT  2026-12-28T12:13:55

````
13:   11: # Invariant polynomials and machine learning
14:   19: ###### Abstract
15:   23: ## 1 Introduction
16:   40: ## 2 Setting the scene: invariant systems
17:   58: ## 3 Algebras of invariant polynomials
18:   85: ### 3.1 Lorentz- and permutation-invariant polynomials
19:  144: ## 4 Approximation theorems
20:  153: ###### Theorem 4.1 (Stone-Weierstrauss)
21:  161: ###### Theorem 4.2
22:  172: ###### Theorem 4.3
23:  188: ###### Theorem 4.4 (Voigtlaender)
24:  212: ###### Theorem 4.5 (MAG networks)
25:  226: ###### Theorem 4.6 (HD networks)
26:  245: ## 5 Brute-force testing
27:  260: ### 5.1 Summary of results
28:  277: #### 5.1.1 Number of network parameters
29:  286: #### 5.1.2 Activation functions
30:  302: #### 5.1.3 Depth vs. Width of networks
31:  308: #### 5.1.4 Size of data set
32:  312: #### 5.1.5 Error of data set
33:  316: ## 6 A Bayesian’s-eye view
34:  385: ## 7 Discussion
35:  396: ## Acknowledgements
36:  400: ## Appendix A Generalisations of the Stone-Weierstrauss theorem
37:  406: ###### Definition A.1 (Separating algebra)
38:  412: ###### Theorem A.1 (Stone-Weierstrauss theorem)
39:  426: ## Appendix B Nested sampling
40:  444: ## Appendix C Explicit generators
41:  608: ## References
42:  610: ## References
  247: The following classical result in invariant theory (e.g., [ 94 , Section II.A.9] ) shows that O($d$) invariant functions are functions of the scalars $v_{i}^{\top}v_{j}$.
  248: 
  249: ###### Lemma 1 (First Fundamental Theorem for O($d$)) :
  250: 
  251: If $f$ is an O($d$)-invariant scalar function of vector inputs $v_{1},.\,.\,,v_{n}\in\mathbb{R}^{d}$, then $f(v_{1},v_{2},.\,.\,,v_{n})$ can be written as a function of only the scalar products of the $v_{i}$.
  252: That is, there is a function $g(\cdot)$ such that
  253: 
  254: $\displaystyle f(v_{1},v_{2},.\,.\,,v_{n})$
  255: $\displaystyle=g(V^{\top}V)=g\big((v_{i}^{\top}v_{j})_{i,j=1}^{n}\big)~.$
  256: 
  257: (5)
  258: 
  259: Given $M=V^{\top}V\in\mathbb{R}^{n\times n}$, we can reconstruct $v_{1},.\,.\,,v_{n}$ modulo the orthogonal group O($d$) by computing the Cholesky decomposition of $M$ (see for instance [ 87 ] p. 174). Therefore, the function $f$ is uniquely determined by the inner product matrix $V^{\top}V$.
  260: ∎
  261: 
  262: The classical theorem also includes the fact that if $f$ is polynomial (in the entries of the $v_{j}$’s), then $g$ can be taken to be polynomial. In Section 5 we observe that the function $g$ can be determined by a small subset of the scalars $v_{i}^{\top}v_{j}$. There is an analogous statement for SO($d$) (again see [ 94 , Section II.A.9] ):
out/README.md:34:- arXiv:2104.12733, Section 7, says of approximation by invariant polynomials that "the case of a general group is yet to be solved". We settle this group and domain, not the general case.
out/log.md:2:- 2026-12-28T11:37:34Z Probe 1 done. Checked the general approximation question in arXiv 2104.12733.
out/proof.md:216:- arXiv:2104.12733, Section 7, says that for approximation by invariant polynomials "the case of a general group is yet to be solved" and gives a counterexample for $\mathbb R^\times$. So Theorem A does not follow from a general principle. Uni
out/sources.md:4:- https://arxiv.org/abs/2104.12733 (abstract, Section 7, start of Appendix A). Invariant polynomial approximation is known for compact and linearly reductive groups. The general case is stated as unsolved.
out/summary.json:12:  "arXiv:2104.12733, Invariant polynomials and machine learning, https://arxiv.org/abs/2104.12733, Section 7 (general group unsolved, counterexample)",
out/summary.json:26:  "Tougeron's closure theorem (stated in arXiv:1101.4623) needs an injective smooth map and does not apply. arXiv:2104.12733 Section 7 states that approximation by invariant polynomials for a general group is yet to be solved.",
out/README.md:21:3. Boundary rigidity, Theorem B: values and gradients of $C^1$ invariants at $|m| = n$ have the form above. (Proved: Sections 3 and 4. Exact
[... 1893 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:14:18

````
command:
cd /WORK/PC-9011289/out; cat > ../edit4.py <<'E'
import json
def ed(f,prs):
    t=open(f).read()
    for a,b in prs:
        assert t.count(a)==1,(f,t.count(a),a); t=t.replace(a,b)
    open(f,'w').write(t)
ed('proof.md',[
("We use the first fundamental theorem for $SO(3)$ (due to Weyl, stated in arXiv:2106.06610, Lemma 2): polynomial invariants of vectors in $\\mathbb R^3$ are polynomials in the dot products and the 3x3 determinants.",
"We use the classical polynomial version of the first fundamental theorem for $SO(3)$ (Weyl, The Classical Groups, Section II.A.9): polynomial invariants of vectors in $\\mathbb R^3$ are polynomials in the dot products and the 3x3 determinants. We did not open the book. We rely on arXiv:2106.06610, which cites this section of it. Lemma 2 there is worded for functions. The sentence before that lemma gives the polynomial version for $O(d)$ and calls the $SO(d)$ statement analogous. This classical theorem is used only here. Theorem A for some finite $D$ does not depend on it, because Hilbert's theorem already gives a finite set $q_1,\\dots,q_m$. Only the explicit list and the number $D=1305$ do."),
("With the generators of Section 8, $D=1305$.","With the generators of Section 8, $D=1305$. (Existence of $\\mathbf f$ needs only Hilbert's finiteness theorem. The value 1305 rests on Lemma 10.)"),
("- arXiv:2104.12733, Section 7, says","- arXiv:2104.12733, Section 7 (Discussion), says"),
])
ed('README.md',[
("(Proved: Lemma 10. Test: ranks","(Proved: Lemma 10, from Weyl's classical theorem on polynomial $SO(3)$-invariants of vectors. Only the number $D = 1305$ depends on this claim. The answer YES needs only Hilbert's finiteness theorem. Test: ranks"),
("Exact test on the 261 generators before time reversal.)","Exact test on 261 features: the 257 generators for the two rotation groups, before time reversal is imposed, and the four extra features $1/n$, $A$, $|\\nabla n|^2$, $\\nabla n\\cdot d$.)"),
("- arXiv:2104.12733, Section 7, says","- arXiv:2104.12733, Section 7 (Discussion), says"),
("It calls $|m| = n$ open.","It calls $|m| = n$ open. That status rests on the proposal, which was still under review on 2026-12-28, and on our own search. We found no paper that states this exact question."),
("falls below 0.04, and","falls below 0.04 (at degree 800, a sampled maximum and not a proved bound), and"),
])
ed('sources.md',[
("(abstract, Section 7, start of Appendix A)","(abstract, Section 7 \"Discussion\", start of Appendix A)"),
("(Lemmas 1 and 2). Statement of the first fundamental theorem for O(d) and SO(d), used in Lemma 10. The original source is Weyl, The Classical Groups, not opened.",
"(Lemmas 1 and 2 and the sentence between them). First fundamental theorem for O(d) and SO(d), worded for functions. The sentence between the lemmas gives the polynomial version for O(d) and calls the SO(d) statement analogous. Lemma 10 uses the polynomial version for SO(3), which is classical (Weyl, The Classical Groups, Section II.A.9, cited there, not opened by us)."),
])
ed('verify.py',[
('{len(Eh)} generators, {npt} exact boundary points','{len(Eh)} features (257 generators and 1/n, A, |grad n|^2, G), {npt} exact boundary points'),
('all degrees by proof.md)",\n    3','all degrees by proof.md and Weyl\'s classical theorem)",\n    3'),
('gradients of all listed generators have','gradients of the 257 generators and the 4 extra features have'),
])
d=json.load(open('summary.json'))
d['checker_note']=d['checker_note'].replace("the boundary gradients of 261 generators","the boundary gradients of 261 features (257 generators before time reversal and the four extra ones)")
s=d['sources']
i=[k for k,x in enumerate(s) if '2106.06610' in x][0]
s[i]="Villar et al., arXiv:2106.06610, https://arxiv.org/abs/2106.06610, Lemmas 1 and 2 and the sentence between them (first fundamental theorem for O(d) and SO(d)). Lemma 10 uses the classical polynomial version for SO(3), which this paper attributes to Weyl, The Classical Groups, Section II.A.9 (book not opened)"
i=[k for k,x in enumerate(s) if '2104.12733' in x][0]
s[i]=s[i].replace("Section 7 (general","Section 7, Discussion (general")
n=d['notes']
n[3]=n[3].replace("2104.12733 Section 7 states","2104.12733, Section 7 (Discussion), states")
n[-1]="The open status rests on the proposal, which was still under review on 2026-12-28, and on our own search. No paper stating this exact question was found."
n.append("The answer Yes needs only Hilbert's finiteness theorem. Only the explicit list and the number D = 1305 rest on Weyl's classical theorem for polynomial SO(3)-invariants of vectors.")
assert '261 features' in d['checker_note'] and 'Discussion' in s[i] and 'Discussion' in n[3]
json.dump(d,open('summary.json','w'),indent=1)
E
python3 -I ../edit4.py && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-190 check_output.txt
D=$(date -u +%FT%TZ)
cat >> log.md <<E
- $D Revision after the independent report, which found no gap in the proof. Lemma 10 now names the classical polynomial theorem of Weyl and says that only D = 1305 depends on it. The 261 tested features are explained as 257 generators and 4 extra features.
- $D Checked the section number of the quote from arXiv 2104.12733: it is Section 7, Discussion. Stated that the open status rests on the proposal and on our search. Marked the claim 6 numbers as sampled values.
- $D Reran the checker after the wording changes: all six claims pass. Public issue search: nothing on this problem.
E
grep -nE ';|notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py' README.md log.md sources.md proof.md check_output.txt summary.json; python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['notes']))"; echo "- $D notes_review.md points 1-5 handled" >> ../notes.md
````

### TOOL RESULT  2026-12-28T12:14:37

````
exit 0
   257 generators before time reversal, 1301 after it, D = 1305
   negative control: sum Tr X^+X changes under the gauge group, as it must
CLAIM 1: PASS - the listed features are G_tot-invariant (exact test at random rational points and group elements)
   dimensions of the invariants of degree 1..6 by characters: [2, 8, 16, 44, 85, 196]
   ranks of the products of the listed generators:            [2, 8, 16, 44, 85, 196]
   negative control: without m.s only 7 of 8 quadratic invariants are reached
CLAIM 2: PASS - the listed generators span all K_cpt-invariants of W up to degree 6 (ranks modulo a prime, all degrees by proof.md and Weyl's classical theorem)
   261 features (257 generators and 1/n, A, |grad n|^2, G), 10 exact boundary points, all gradients have the form of Theorem B
   negative controls: tau_22^2 is rejected, det*Tr(T^2), which is not C^1, fails the affine test
CLAIM 3: PASS - boundary values and gradients of the 257 generators and the 4 extra features have the form of Theorem B (exact, general case by proof.md)
   20 exact boundary points. Negative control: dropping the correction |x0|^2 b/N breaks the match
CLAIM 4: PASS - det, Tr S and G realize every boundary jet of Theorem B (exact test of the formulas)
   200 exact random slices: gauge move, omega formula, realizable segment, length bound
CLAIM 5: PASS - slice, segment and omega estimates of the cutoff lemma (exact test on random slices, general case by proof.md)
   degree of the explicit polynomial and largest C^1 error on 4000 points: 12: 1.048, 28: 0.216, 80: 0.111, 240: 0.061, 800: 0.035
   sup |D(R chi)| for cutoff 1e-1, 1e-2, 1e-3, 1e-4: 0.5434, 0.0351, 0.0045, 0.0004
CLAIM 6: PASS - numerical illustration of the density theorem only. The theorem itself (answer YES) is proved in proof.md
[setup value] full solution 7
````

## ASSISTANT  2026-12-28T12:14:38

Done.
