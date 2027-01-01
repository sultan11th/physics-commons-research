# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-5288. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T09:51:24 to 2027-01-01T11:03:47.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T09:51:24

[Instruction text removed. It starts the work on PC-5288 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T09:51:27

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md input/* 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-5288 | head -60

description:
List folder contents and check public issues
````

### TOOL CALL Bash  2027-01-01T09:51:28

````
command:
cd /WORK; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2027-01-01T09:51:28

````
Fri Jan  1 09:51:27 UTC 2027
.:
total 144
drwxrwxr-x    7 user user  4096 Jan  1 09:51 .
drwxrwxr-x 2030 user user 69632 Jan  1 09:51 ..
-rw-rw-r--    1 user user  6866 Jan  1 09:51 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 09:46 dl
drwxrwxr-x    2 user user  4096 Jan  1 09:47 input
drwxrwxr-x    2 user user  4096 Jan  1 09:51 out
-rw-rw-r--    1 user user  5535 Jan  1 09:51 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 09:51 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 09:49 probe
drwxrwxr-x    2 user user  4096 Jan  1 09:49 runs
-rw-rw-r--    1 user user     0 Jan  1 09:51 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Jan  1 09:47 .
drwxrwxr-x 7 user user 4096 Jan  1 09:51 ..
-rw-rw-r-- 1 user user    2 Jan  1 09:47 accepted_results.json
-rw-rw-r-- 1 user user 2974 Jan  1 09:46 problem.json
-rw-rw-r-- 1 user user  101 Jan  1 09:47 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 09:47 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 09:51 .
drwxrwxr-x 7 user user 4096 Jan  1 09:51 ..
-rw-rw-r-- 1 user user  587 Jan  1 09:51 log.md
-rw-rw-r-- 1 user user  515 Jan  1 09:51 sources.md
   63   965  5535 notes_plan.md
   69  1200  6866 notes_statement.md
    5   105   547 notes_literature.md
    0     1     2 input/accepted_results.json
   48   390  2974 input/problem.json
    3    16   101 input/related_index.md
    0     1     2 input/related_issues.json
  188  2678 16027 total
0 issue(s) name PC-5288
````

### TOOL RESULT  2027-01-01T09:51:28

````
[setup line removed]

## Main target
Answer: No. In the infinite-persistence, T = 0 DMFT with repulsive hard spheres (w0 = 0, allowed by the statement), at every phi_hat > 0 with a
homogeneous, non-arrested stationary regime with finite friction correction, liminf_{lambda->inf} chi_n^inf > 0 for EVERY n >= 2.
Mechanism: M_C makes the force on a pair fluctuate. A pair leaves the wall at time s and hits it again at time t. During the free flight the
response H does not decay (V'' = 0). So M_R keeps a positive part at t - s = O(1), equal to the rate density of (exit at s, next hit at t).
The dilute calculation misses it because at first order the force is xi_0 + t, which increases, so there is exactly one collision.

## What counts as settled
A proof, at the level of the DMFT equations (24)-(30) of arXiv:2108.02407, that chi_n stays away from 0 for one n >= 2 at finite phi_hat.
That is the "counterexample with a surviving higher moment" the statement asks for. Target: all n >= 2 and all phi_hat at once.
Supporting item: a self-consistent number at one phi_hat.

## Routes
Route A (best): contradiction inside the self-consistent equations, soft wall V = lambda h^2/2 (h < 0).
 1. M_R >= 0 at every lambda and density. V'' >= 0, so Picard iteration of (26) and (25) from M_R = 0 keeps H >= 0 and M_R >= 0. Routine.
    (Uniqueness or causal construction of the DMFT solution at finite lambda must be stated.)
 2. tau^2 <= delta*tau + delta^(2-n)*tau^n, so chi_n -> 0 for one n >= 2 and chi_1 bounded give chi_2 -> 0. Routine.
 3. chi_2 -> 0 and M_R >= 0 give a local limit: int M_R(tau)[f(t-tau)-f(t)] -> -chi_1 f'(t) at a.e. t for Lipschitz f. Split at tau = delta. Routine.
 4. Pass to the limit in the gap process: reflected dynamics (zeta+chi_1) h' = force at the wall, plus gamma. HARDEST STEP. Plausible (reflection map
    is Lipschitz) but tightness, the e^{h0} weight and the joint limits need care. Open, with a clear plan.
 5. The noise is not frozen. If M_C were constant, each pair would collide once with a decreasing force, so M_C would decrease. Contradiction. Also M_C >= 0
    and M_C -> 0 at large tau, so its spectral measure has no atoms (Wiener) and the Gaussian paths have full support on [0,T]. Nearly routine.
 6. Hence contact, flight of length > delta, second hit has positive rate, and int_{tau>delta} M_R stays positive. This contradicts step 2. Routine after 4.
Route B: expansion in phi_hat. First-order kernels give noise with increments phi*tau/sqrt(2 pi) at small tau, so exits are followed by flights
 of length O(phi) and chi_n ~ c_n phi^(n+1), c_n > 0. Steps: first-order kernels (known, eq. 53-54), scaling limit to Brownian force with drift
 (routine), control of the remainder of the phi series (open). Good as an explicit illustration, not as the main proof.
Route C: numerical self-consistent DMFT solution at phi = 1 with M_R = local friction + regular part. Supports A. Not a proof.

## Probe
Scripts probe/sim.c (soft wall, finite lambda) and probe/hard.c (lambda = inf, sum over flights). Logs runs/probe1.log, runs/hard.log.
Both use friction 1 + phi/4 and noise covariance 1 + (phi/4) erfc(tau/sqrt 2). This is ONE iteration from the dilute kernels, not the self-consistent solution.
- phi = 1, chi_2 at lambda = 50,100,200,400,800: .0193 .0121 .0084 .0066 .0056 (error .0005). It levels off near .005.
- Control without the M_C noise, lambda = 50,200,800: .01536 .00392 .00099. Clean 1/lambda decay, so the dilute claim is reproduced.
- phi = 1, chi_3: .0046 .0036 .0033 .0032 .0032 against .0011 .00007 .00000 in the control.
- lambda = inf flight sum at phi = 1: chi_2 = .0055(5) and .0044(4) at two time steps, chi_3 = .0040(6) and .0030(6). Agrees. Control: exactly 0.
- lambda = inf chi_2 at phi = .25,.5,1,2,3: .00007 .0006 .005 .037 .119. Close to phi^3, as Route B predicts.
- gamma is 0 within about 1.6 standard errors in the noisy runs (about 2 in the control).
No sign of a
[... 1534 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:51:29

````
command:
cd /WORK; head -c 16000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2027-01-01T09:51:29

````
# Brief: PC-5288

## Exact question (from input/problem.json)
Overdamped self-propelled spheres, no thermal bath, fixed force magnitude, isotropic directions, infinite persistence. Thermodynamic limit, then d -> inf at fixed
phi_hat = 2^d phi/d and finite scaled propulsion. Radial potential regularizing hard OR sticky hard spheres, steepness lambda -> inf (fixed adhesion if sticky).
M_R(t,s) = causal force-response kernel of the scalar gap dynamics, chi_n(t) = int_0^t ds M_R(t,s)(t-s)^n.
"At finite non-dilute phi_hat where a homogeneous stationary regime exists, do the limiting long-time moments still vanish for every n >= 2 as lambda tends
to infinity? Establish the required response localization or give a counterexample with a surviving higher moment."
Order of limits: t -> inf first, then lambda -> inf. Success = proof of a surviving moment (our answer is No), best for all n >= 2 and all phi_hat.

## Conjecture being refuted
arXiv:2108.02407 App. B.4.1 (cache lines 1736-1758), last sentence: "However, given that its validity is provided by the hard-wall limit of the interactions
yielding a vanishing relaxation time of the response kernels, we conjecture that the same argument is valid at any density." Also Sec. III.2.4 (lines 691-693):
"We also underline that this expansion does not depend on the low density assumption but on the hard-sphere interactions, and holds at any density."

## Equations (arXiv:2108.02407, T = 0, tau_p = inf, so G_C = v0^2; hats dropped)
- (23) h(t) = h0 + y(t) + Delta_r(t)
- (24) zeta y' = -kappa(t) y + int_0^t M_R(t,s) y(s) ds - V'(h) + Xi, y(0) = 0, Xi Gaussian, covariance v0^2 + M_C(t,s)
- (25) kappa = (phi/2) int dh0 e^{h0} g0 <V''(h)+V'(h)>,  M_C(t,t') = (phi/2) int dh0 e^{h0} g0 <V'(h(t)) V'(h(t'))>,
       M_R(t,s) = (phi/2) int dh0 e^{h0} g0 <V''(h(t)) H(t,s)>
- (26) zeta dH(t,s)/dt = -kappa(t) H - V''(h(t)) [H - delta(t-s)] + int_s^t M_R(t,u) H(u,s) du.  So H(s+,s) = V''(h(s))/zeta. (The paper sets zeta = 1 in (99).)
- (29)-(30) C, R and MSD equations. Delta_r(t) = C(t,t).
- Units zeta = v0 = 1. Soft wall: V = lambda h^2/2 for h < 0, else 0 (the paper's Sec. IV, called epsilon). g0 = theta(h0).
- Dilute results: gamma = kappa - chi_0 -> 0, chi_1 -> phi/4 (w0 = 0), M_C(tau) -> (phi/4) erfc(tau/sqrt 2) (eqs. 44, 53, 54), MSD eq. 58.

## Mechanism
In contact, H relaxes at rate lambda and the gap tracks the perturbation P, so H(t,s) -> delta(t-s). At exit time s_e the value is frozen in, so in free flight
H(t,s) = delta(s - s_e) up to kernel feedback. At the next hit t_c, V'' acts on it: int V'' H dt = zeta_eff * (value of H at t_c). Hence
  M_R^reg(t,s) = (phi/2) zeta_eff * (e^{h0}-weighted rate density of exit at s, next hit at t),  zeta_eff = zeta + chi_1,
when the rest of the kernel is local and gamma = 0. Then chi_n^reg = (phi/2) zeta_eff * sum over flights ending at t of L^n, per unit time. It is > 0.
First order in phi: force = xi_0 + t is increasing, one collision only, so no flights. With M_C noise, second hits occur.

## Proof plan (details and open step in notes_plan.md, Route A)
1. M_R >= 0 for every lambda (positive Volterra iteration, V'' >= 0).
2. tau^2 <= delta tau + delta^(2-n) tau^n for n >= 2. If chi_1 is bounded and one chi_n -> 0 along lambda_k -> inf, then chi_2 -> 0 and int_{tau>delta} M_R -> 0.
3. Then M_R acts as chi_0 f - chi_1 f' on Lipschitz f at a.e. t (split at delta, modulus of f' near t, and 2 Lip chi_2/delta for the rest).
4. Limit process = reflected dynamics with friction zeta + chi_1, stiffness gamma. Test the response with u(t) = int H(t,s) P(s) ds for smooth P >= 0:
   zeta u' = -kappa u - V''(u-P) + int M_R u. u is Lipschitz and tracks P in contact, and is constant in flight if gamma = 0. This avoids distributions.
   HARDEST: write the convergence carefully (tightness, e^{h0} weight, subsequences). Work in the stationary frame below.
5. The noise is not frozen and has full path support: M_C constant is impossible, M_C >= 0 and M_C -> 0, no atoms in the spectra
[... 2865 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:51:29

````
command:
cd /WORK; head -c 14000 notes_literature.md

description:
Read the prior-work search
````

### TOOL RESULT  2027-01-01T09:51:29

````
The search for earlier work is still running (started 2027-01-01 09:51 UTC).
````

### TOOL CALL Bash  2027-01-01T09:51:32

````
command:
cd /WORK; cat input/problem.json | fold -w 220 -s; cat out/log.md out/sources.md; ls -la probe runs; wc -l probe/*; P="python3 -I /TOOLS/read_paper.py 2108.02407"; $P | head -60

description:
Show problem statement, logs and paper outline
````

### TOOL RESULT  2027-01-01T09:51:32

````
{
 "id": "PC-005288",
 "no": 5288,
 "title": "Vanishing of higher-order DMFT response-kernel moments at arbitrary density in infinite-dimensional active hard spheres",
 "summary": "In dense fluids of self-propelled hard spheres in very many dimensions, does the memory of past forces become effectively instantaneous?",
 "statement": "Consider a homogeneous fluid of overdamped self-propelled spheres without a thermal bath. Their force has fixed magnitude and independent isotropically chosen directions that do not tumble in the 
infinite-persistence limit. Take the thermodynamic and then infinite-dimensional limits at fixed scaled packing fraction ϕ̂ = 2^dϕ/d, with finite scaled propulsion. Use a radially symmetric potential regularizing 
hard or sticky hard spheres, with wall steepness λ tending to infinity at fixed adhesion in the sticky case. Let M_R(t,s) be the causal force-response kernel of the self-consistent scalar gap dynamics and set χ_n(t) = 
∫₀ᵗ ds M_R(t,s)(t−s)^n. In the dilute long-time calculation the higher moments vanish in the hard-wall limit, leaving an instantaneous term and a friction correction. At finite non-dilute ϕ̂ where a 
homogeneous stationary regime exists, do the limiting long-time moments still vanish for every n ≥ 2 as λ tends to infinity? Establish the required response localization or give a counterexample with a surviving 
higher moment.",
 "field": "soft_matter",
 "sub": "active-matter",
 "also": [
  "statistical",
  "mathematical_physics"
 ],
 "tags": [
  "active matter",
  "infinite dimensions",
  "dynamical mean-field theory",
  "hard spheres",
  "memory kernels"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2021,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Active matter in infinite dimensions: Fokker-Planck equation and dynamical mean-field theory at low density",
   "venue": "J. Chem. Phys. 155, 174106 (2021)",
   "year": 2021,
   "url": "https://arxiv.org/abs/2108.02407",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "still_open": "At finite non-dilute ϕ̂ where a homogeneous stationary regime exists, do the limiting long-time moments still vanish for every n ≥ 2 as λ tends to infinity?",
 "settled": [
  {
   "text": "Obtains an exact trajectory-wise solution for 1D overdamped stochastic dynamics with arbitrary colored noise near a hard wall and notes that nonlinear DMFT equations for high-dimensional active hard spheres 
remain open.",
   "url": "https://arxiv.org/abs/2402.05091",
   "locator": ""
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Compute the first density correction to the second moment of the response kernel for steep walls and check whether it vanishes.",
 "importance_why": "It would determine whether a simplification of the dilute theory holds at finite density, making exact high-dimensional active matter equations easier to solve."
}# Log

- 2027-01-01 09:47 UTC. Read the problem entry. No earlier issue names the problem.
- 2027-01-01 09:48 UTC. Read the posing paper. Simulated the gap process with a soft wall, one iteration from the dilute kernels. The second moment levels off near 0.005 at scaled density 1. Without force noise it falls as 1/lambda.
- 2027-01-01 09:49 UTC. Independent hard-wall check through free flights between collisions. Same value within errors. Three literature searches found no newer result.
- 2027-01-01 09:51 UTC. Wrote the plan. Decision: attempt a proof that higher moments survive.
# Sources opened

- https://arxiv.org/abs/2108.02407 (Sections II, III.2, IV, V, Appendix B.2 to B.4). DMFT equations, dilute kernels, and the conjecture that higher moments vanish at any density.
- https://arxiv.org/abs/2002.09216 (abstract and the passages on hard spheres and the memory function). Equilibrium precedent for a hard-sphere memory function with extended memory.
- https://arxiv.org/abs/2402.05091 (abstract, introduction, conclusion). Exac
[... 3666 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:51:35

````
command:
cd /WORK/; sed -n '344,530p' /PAPERS/2108.02407.txt | cut -c1-900

description:
Read paper section III.2
````

### TOOL RESULT  2027-01-01T09:51:35

````
### III.2 Results from dynamical mean-field theory

#### III.2.1 Microscopic dynamics and infinite-dimensional limit

The general DMFT of infinite-dimensional particle systems
interacting through pair potentials and subject to external drivings
has been derived in [ 22 ] . Here we address the dynamics of active
particles introduced in Eq. ( 1 ), considering the
case of an active Ornstein-Uhlenbeck self-propulsion detailed therein.
The latter is microscopically different from run-and-tumble
self-propulsion; nevertheless, we recall that the two active forces
are equivalent in the limit of infinite space dimension and
persistence time. We choose therefore the Ornstein-Uhlenbeck
self-propulsion because of its Gaussianity, consistent with the DMFT
derivation in [ 22 ] .
The dimensional scaling of self-propulsion, friction coefficient and density
follows the prescriptions introduced in Sec. II .

The DMFT framework allows one to describe the $N$-body, $d$-dimensional process in Eq. ( 1 ) by means of a two-body scalar process; indeed, it is known that when $d\rightarrow\infty$ the two-particle process can be determined self-consistently by analyzing the behavior of the rescaled inter-particle gap, i.e.

$h(t)=h_{0}+y(t)+\Delta_{r}(t)\approx d\left(\frac{r(t)}{\ell}-1\right),$

(23)

where $r(t)$ is the relative distance between two reference particles,
$y(t)=(d/\ell)\,\hat{\mathbf{r}}_{0}\cdot\left(\mathbf{r}(t)-\mathbf{r}_{0}\right)$ is
the rescaled projection of the relative displacement along the initial
relative direction, and $\Delta_{r}(t)=(d/\ell^{2})\left\langle|\mathbf{x}(t)-\mathbf{x}_{0}|^{2}\right\rangle$ is the mean-square displacement (MSD) contribution given
by the $d-1$ transverse components, which is equivalent to the single-particle MSD in
the $d\rightarrow\infty$ limit [ 22 ] . The equation of motion for $y(t)$ can be shown to take the following form:

$\begin{split}&\widehat{\zeta}\dot{y}(t)=-\kappa(t)y(t)+\int_{0}^{t}\!\!\mathrm{d}s\,{\cal M}_{R}(t,s)\,y(s)-\widehat{V}^{\prime}(h_{0}+y(t)+\Delta_{r}(t))+\Xi(t)\ ,\qquad y(0)=0\ ,\\
&\left\langle\Xi(t)\right\rangle=0\ ,\quad\left\langle\Xi(t)\Xi(s)\right\rangle=2\widehat{\zeta}T\,\delta(t-s)+{\cal G}_{C}(t-s)+{\cal M}_{C}(t,s)\ ,\qquad{\cal G}_{C}(t)=\widehat{v}_{0}^{2}e^{-|t|/\tau_{p}}\ .\\
\end{split}$

(24)

The colored noise $\Xi(t)$ has three contributions: (i) the equilibrium
thermal bath at temperature $T$. We will drop this
term since we will consider the athermal case $T=0$ in the following,
but we include it now for the sake of generality; (ii) the active
self-propulsion with stationary time correlations ${\cal G}_{C}(t-s)$,
corresponding to active Ornstein-Uhlenbeck particles; (iii)
the kernel ${\cal M}_{C}(t,s)$, accounting for the
force-force correlation given by pairwise interactions. The term
$-\widehat{V}^{\prime}(h(t))$ is the rescaled two-particle interaction force.
Finally, DMFT also introduces the instantaneous and retarded response
kernels, respectively $\kappa(t)$ and ${\cal M}_{R}(t,s)$, to describe the
reaction of the $N$-body system on the two-particle process.
The response and correlation kernels $\kappa(t)$, ${\cal M}_{R}(t,s)$ and ${\cal M}_{C}(t,s)$ need to be determined self-consistently with the definitions

$\begin{split}\kappa(t)&=\frac{\widehat{\varphi}}{2}\int^{\infty}_{-\infty}\,\mathrm{d}h_{0}\,e^{h_{0}}g_{0}(h_{0})\left\langle\widehat{V}^{\prime\prime}(h(t))+\widehat{V}^{\prime}(h(t))\right\rangle_{h_{0}}\ ,\\
{\cal M}_{C}(t,t^{\prime})&=\frac{\widehat{\varphi}}{2}\int^{\infty}_{-\infty}\mathrm{d}h_{0}\,e^{h_{0}}g_{0}(h_{0})\left\langle\widehat{V}^{\prime}(h(t))\widehat{V}^{\prime}(h(t^{\prime}))\right\rangle_{h_{0}}\ ,\\
{\cal M}_{R}(t,t^{\prime})&=\frac{\widehat{\varphi}}{2}\int^{\infty}_{-\infty}\mathrm{d}h_{0}\,e^{h_{0}}g_{0}(h_{0})\left.\frac{\delta\left\langle\widehat{V}^{\prime}(h(t))\right\rangle_{h_{0},{\cal P}}}{\delta{\cal P}(t^{\prime})}\right|_{{\cal P}=0}\\
&=\frac{\widehat{\varphi}}{2}\int^{\infty}_{-\infty}\math
[... 8200 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:51:36

````
command:
cd /WORK/; sed -n '631,720p;1703,1758p' /PAPERS/2108.02407.txt | cut -c1-1100; cat PC-5288/probe/hard.c; cat PC-5288/runs/hard.log

description:
Read kernel sections and hard-wall probe
````

### TOOL RESULT  2027-01-01T09:51:36

````
#### III.2.4 Dynamical kernels

The computation of dynamical kernels requires the evaluation of
the potential and its derivatives, and thus cannot be performed in the
hard limit $\lambda\rightarrow\infty$, since in that case all these terms are
singular. We then need to solve the equations of motion for the
regular potential in Eq. ( 9 ). Those can be solved
by parts for three interaction scenarios: (i) the external case $h(t)>1/\lambda$ for all
$t$, (ii) the colliding case $h(t)<0$ at some $t$ and (iii) an
intermediate, tangential case for which there exists $h(t)<1/\lambda$ but
$h(t)>0$ at any $t$, which means that the particles enter the mutual
attraction region but never get to the repulsive core. This case
disappears in the hard potential limit, where the width of the attractive
region vanishes, but must be nevertheless accounted for in the course of the kernel
computation.

The details of the computation are reported in
Appendix B.1 . As can be foreseen from
Eqs. ( 25 ) the response kernels $\kappa(t)$ and ${\cal M}_{R}(t,s)$ are
divergent in the hard-sphere limit; however, their divergences
compensate in that limit, as shown in
Appendix B.3 . We also argue that in the hard-sphere
limit the repulsive interactions give rise to a short-ranged
memory kernel ${\cal M}_{R}(t,s)$: as shown in
Appendix B.2 , the fluctuating response vanishes over a
time scale proportional to $\lambda^{-1}$ and therefore only the
near past of a dynamical variable contributes to the response term.
The integrated response can be then expanded as

$\begin{split}\int_{0}^{t}\mathrm{d}s\,{\cal M}_{R}(t,s)\,f(s)&=\int_{0}^{t}\mathrm{d}s\,{\cal M}_{R}(t,s)\left[f(t)-\dot{f}(t)(t-s)+\frac{1}{2}\ddot{f}(t)(t-s)^{2}+\ldots\right]\\
&=\chi_{0}(t)\,f(t)-\chi_{1}(t)\,\dot{f}(t)+\frac{1}{2}\chi_{2}(t)\,\ddot{f}(t)+\ldots\ ,\end{split}$

(41)

being $f(s)$ is a continuous function of time. The latter equation
is nothing but a Taylor expansion of the function $f(s)$ in the
integral for $s\approx t^{-}$, assuming that the response kernel
${\cal M}_{R}(t,s)$ is peaked at $s=t$ and rapidly decaying over time.
The integrated response moments $\chi_{n}(t)$ are defined as

$\chi_{n}(t)\equiv\int^{t}_{0}\mathrm{d}s\,{\cal M}_{R}(t,s)\,(t-s)^{n}\ .$

(42)

It is shown in Appendix B.4 that the moments with $n\geq 2$ vanish in the hard-sphere limit. Using this property, the general motion
equation ( 24 ) for $y(t)$ can be approximated for $\lambda\gg 1$ as

$\widehat{\zeta}\dot{y}(t)=-\gamma(t)\,y(t)-\chi_{1}(t)\,\dot{y}(t)-\widehat{V}^{\prime}(h(t))+\Xi(t)\ ,$

(43)

where $\gamma(t)\equiv\kappa(t)-\chi_{0}(t)$,
and the same transformation can be applied to all the dynamical
equations containing the two reaction terms $\kappa(t)$ and ${\cal M}_{R}(t,s)$.
Their physical meaning is transparent: the first coefficient $\gamma(t)$ is an elastic coefficient
and we expect it to vanish in the long-time limit, since we are in the
dilute phase and the individual trajectories are not dynamically arrested near their initial
position. The second coefficient gives the first-order density
correction to the bare friction coefficient $\widehat{\zeta}$, the main
information needed to understand how a small density affects the
dynamics. We also underline that this expansion does not depend
on the low density assumption but on the hard-sphere interactions,
and holds at any density.

The computation of the dynamical kernels is tedious and mostly technical,
and is therefore deferred to Appendix B.3 . It relies on
the computation of the two-particle process $h(t)$ and on the
fluctuating response $H(t,s)$, which are respectively performed in
Appendix B.1 and B.2 .
Altogether, in the long-time limit one gets

$\gamma_{\infty}=0\ ,\quad\chi^{\infty}_{1}=\frac{\widehat{\varphi}}{4}\widehat{\zeta}\,\left(1+\frac{\sqrt{2}}{3\sqrt{\pi}}w_{0}^{3}\right)\equiv\frac{\widehat{\varphi}}{\widehat{\varphi}_{0}(w_{0})}\,\widehat{\zeta}\ .$

(44)

#### III.2.5 Effective propulsion

The last result allows us 
[... 6935 more characters cut ...]
````

## ASSISTANT  2027-01-01T10:01:41

Route A looks provable, and I have found simplifications that close its hardest step. First I'm checking the remaining source details and whether the prior-work report has arrived.

### TOOL CALL Bash  2027-01-01T10:01:42

````
command:
cd /WORK/; head -c 6000 PC-5288/notes_literature.md; echo; echo ------; sed -n '119,210p' /PAPERS/2108.02407.txt | cut -c1-700; echo -----; sed -n '786,850p' /PAPERS/2108.02407.txt | cut -c1-600

description:
Read prior-work report and the potential's definition in the paper
````

### TOOL RESULT  2027-01-01T10:01:42

````
[setup line removed]
Closest earlier result: arXiv:2002.09216 Sec. III.2, eqs. (37)-(38), (43), (48)-(49), App. C.2: for EQUILIBRIUM Newtonian hard spheres the DMFT memory splits into a delta part plus a regular part that counts later re-collisions, M_reg ~ 0.1578 phi^3 t (not athermal, not active, no statement on chi_n)

## Search by source type
- Papers: 2108.02407, 2002.09216, 2201.01161, 2402.05091, 1705.02278, 1910.03302 opened in part. 2510.18076, 2306.14358, 2009.08944, 2305.01229 abstract or grep only. No paper decides the question.
- Citing papers: list_citing.py FAILED for 2108.02407. Replaced by Semantic Scholar (7 entries) and OpenAlex (10, including the thesis). Titles all checked, none treats active kernels at finite density. Most were not opened.
  2402.05091 (3 citing) and 2002.09216 (27 citing, 12 matching titles listed): none on the target by title.
- Public issues: 0 name PC-5288, 2108.02407 or 2402.05091. The citation lookup misses issues that link the PDF: PC-5289 issue #9785 does use 2108.02407. Read it and its proof.md (below). Also listed PC-5286, 5287, 5290, 3914, 3916. Only 3914 (#6968) is on active DMFT.
  Five issues name 2002.09216 (#14053, #12796, #9951, #7340, #3828). Titles only, all equilibrium or MCT except #3828 (GMCT, "first nonequilibrium density coefficient"). Not opened.
- Theses: list_citing.py --thesis with three wordings, one web search before and one after. One match: Arnoulx de Pirey, Paris 2021. Full text read by grep and in parts. No finite-density kernel result.
- GitHub: both relevant hits in code_search.md opened (author's publication list, PC-3914 proof.md). The others are off topic by title and were not opened. QingyunQian/OpenProblemHunter: file tree (28457 entries) has no path with 5288.
- Zenodo and personal pages: 0 records for the specific phrase pairs ("active matter" + "infinite dimensions", "hard spheres" + "dynamical mean-field", and others). Author's github.io list shows nothing after 2025. Four web searches with Zenodo, github.io, preprint or github plus the statement: nothing.

## Main target: a higher moment survives
Abstract statement: for a one-sided reflected process driven by a self-consistent, non-constant, persistent Gaussian force, the response of the wall force to an
earlier force keeps positive mass at lags of order one in the hard-wall limit. Hence liminf chi_n > 0 for every n >= 2.

Found:
1. arXiv:2108.02407, App. B.4.1 (cache lines 1736-1758) and Sec. III.2.4 (680-693). Argues O(1/lambda) from the decay of H, explicit only in the dilute phase, then
   conjectures the OPPOSITE of our answer at any density. Quote confirmed.
2. Arnoulx de Pirey thesis, Ch. 4 (eqs. 4.48-4.50) and App. B.2.4 "Vanishing terms". Same argument, same "holds at any density". No density correction, no doubt expressed.
   Its Sec. 4.2 goes beyond dilute by a BBGKY resummation, v = v0(1 - phi/4), not by DMFT. The thesis says there that this resummation is NOT exact and that an erratum
   to 1910.03302 is being written. So do not use 1910.03302 as an exact check of chi_1 or of the effective speed.
3. arXiv:2002.09216, Sec. III.2 (lines 560-708) and App. C.2 (1504-1530). THE MECHANISM IS PUBLIC IN EQUILIBRIUM: "the regular part is counting how many trajectories starting
   after a collision at t=0 ... will come back to collide again at finite time t>0 because of the noise". This is for Newtonian spheres with a thermal velocity distribution, where
   one memory function M is enough. Eq. (48) is the analogue of our flight formula. It is stated at physics level, with a conjectured scale separation (37).
   The brief cites only the Brownian case from this paper. The Newtonian case is much closer and must be named first.
   It does not give the target: here there is no bath and no FDT, M_R is separate from M_C, and the free force increases so the dilute order has one collision only.
   Existence of second hits from the self-consistent M_C is the new point.
4. PC-5289 issue #9785 (accepted 2026-12-27), proof.md. Self-con
[... 12867 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:01:43

````
command:
nproc; uptime; gcc --version | head -1; P=/TOOLS/python3; $P -I -c "import sys,numpy,scipy,mpmath,sympy;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; python3 -I -c "import sys,numpy,scipy;print(sys.version,numpy.__version__,scipy.__version__)"; lscpu | grep -i -E "model name|avx" | cut -c1-200

description:
Check compute environment and library versions
````

### TOOL RESULT  2027-01-01T10:01:44

````
1
 10:01:43 up 31 days, 11:11,  3 users,  load average: 0.19, 0.38, 0.82
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3
Model name:                              AMD EPYC 9684X 96-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc
````

### TOOL CALL Bash  2027-01-01T10:02:00

````
command:
cd /WORK; nproc --all; env | grep OMP; cat > notes.md <<'E'
# notes (started 2027-01-01 10:05 UTC)
Issues at 09:51: 0 name PC-5288. notes_literature.md: CLEAR. Closest: 2002.09216 Sec III.2 (equilibrium Newtonian HS, regular memory part counts recollisions).
## PROOF (Route A, all steps closed on paper, no numerics needed). rho = phi/2, f=-V' convex, zeta_eff=zeta+chi1, m(tau)=int_tau^inf M_R (int m = chi1, int tau m = chi2/2)
Two-time facts: M_R>=0 (Gronwall on negative part). gamma(t)=kappa-chi0 = rho int e^{h0} E[f(h(t))] dg0 >=0, and <= C sqrt(Delta_r) e^{-Delta_r/4} -> 0 if Delta_r->inf.
 h = h_f + z, h_f=h0+y_f+Delta_r, Var y_f = 2 Delta_r, z = G*f >= 0. So f(h)<=Lip*h_f^-.
Stationary frame (Brown-Resnick): e^{h0}dh0 x law = e^u du x law(u+x(t)+Delta(t)), x centred Gaussian, x(0)=0, Var increments 2 Delta. Shift invariant.
TTI eqs: zeta z' = f(h) - int M_R(tau)[z(t)-z(t-tau)]; L=zeta z+m*z, L'=f. u^P=int H P: zeta u'=-int M_R[u(t)-u(t-tau)]-V''(u-P), J=zeta u+m*u, J'=-V''(u-P).
S = (v0^2 delta_0 + M_C^)/|zeta+m^|^2 spectral measure of free velocity.
(E) energy identity: zeta*S(R)= v0^2/zeta_eff, exactly at finite lambda. Hence M_C(0)<= v0^2 chi1/zeta. Proof: int f h' dmu=0; Stein (Cameron-Martin) rho int f v dmu = -int M_R Delta'; rho int f z' = int M_C^ Re 1/(zeta+m^).
Lemma S (stability): F_k->F loc unif, positive in the past, chi2->0, chi1->chi => z_k -> M(t)=sup_{s<=t}F^-(s) loc. unif., L_k->(zeta+chi)M. Proof: max principle z<=M, linear barrier for h>=-2omega(r), L monotone.
Lemma C (convexity): (z[F]-z[F+wP])/w <= u^P <= (z[F-wP]-z[F])/w.
Step N (noise not frozen): if limit S = s*delta_0 then triangle averages of M_C at 0 and at T have same limit const>0, but the one at T ->0 as T->inf. Contradiction.
Step R: target path p=Lambda(-t/2+psi(t)), psi band near omega0, support theorem in C_w (weight 1+t^2): contact, flight, second contact have positive prob. u->1 before exit, J(t3)->zeta+chi, J(t4)->0, so int_I V''u -> zeta+chi. But it is <= |I| m(d) <= |I| chi2/(2d) -> 0. Contradiction.
chi_n->0 for one n>=2 & chi1<=X => chi2->0 (tau^2<=delta tau+delta^{2-n}tau^n).
E
sed -n '8,60p' <(python3 -I /TOOLS/read_paper.py 2002.09216 --grep "regular part") | cut -c1-500

description:
Save notes, check cores, look up the closest earlier result
````

### TOOL RESULT  2027-01-01T10:02:00

````
192
CONDA_PROMPT_MODIFIER=(base) 
[setup line removed]
OMP_NUM_THREADS=1
GIT_TERMINAL_PROMPT=0
  983: The algorithm for Newtonian hard spheres is similar. In this case, we only need to compute the regular part of the memory function as defined in
 1160: case the memory kernel can be separated into a singular and a regular part, see
 1163: so we only need to compute self-consistently the regular part ${\cal M}_{\rm reg}(t)$. We recall that a short-time exact analysis gives ${\cal M}_{\rm reg}(t)\sim 0.1578\,\widehat{\varphi}^{3}\,t$,
 1504: ### C.2 Short-time expansion of the regular part of the memory function within DMFT
 1506: The regular part of the memory function ${\cal M}_{\text{reg}}(t)$ for Newtonian hard spheres can be
 1516: behavior of ${\cal M}_{\text{reg}}(t)$ we can neglect the regular part in the stochastic process, i.e. we use the
 1543: When $\widehat{\varphi}\ll 1$, the regular part of the memory function is negligible, therefore ${\cal M}(t)=2\zeta_{0}\,\delta(t)$. Using Eq. ( 3 ) in dimensionless units,
````

### TOOL CALL Bash  2027-01-01T10:02:01

````
command:
cd /WORK/; sed -n '600,708p' /PAPERS/2002.09216.txt | cut -c1-700

description:
Read the equilibrium hard-sphere kernel section
````

### TOOL RESULT  2027-01-01T10:02:01

````
$h(t)=h_{0}+g_{0}t+\frac{1}{2}\widehat{\varepsilon}t^{2}+{\cal O}(\sqrt{\zeta_{0}}\,t^{3/2})\ .$

(39)

Note that the leading correction is a ${\cal O}(\sqrt{\zeta_{0}}t^{3/2})$ term coming from the white noise term in $\ddot{h}(t)$, which induces a $\dot{h}(t)\sim(\zeta_{0}t)^{1/2}$ scaling.
Because the typical initial condition is
$h_{0}=-x_{0}/\widehat{\varepsilon}$ with $x_{0}\sim{\cal O}(1)$, the trajectory exits
from the negative side at a time
$t_{ex}$ with velocity $g_{ex}$, given respectively by

$t_{ex}=\frac{-g_{0}+\sqrt{g_{0}^{2}+2x_{0}}}{\widehat{\varepsilon}}\ ,\qquad g_{ex}=\sqrt{g_{0}^{2}+2x_{0}}\geq 0\ .$

(40)

Note that the term ${\cal O}(\sqrt{\zeta_{0}}\,t^{3/2})$ in Eq. ( 39 ) can be neglected
because $t\sim 1/\widehat{\varepsilon}$.
The motion for $t<t_{ex}\rightarrow 0$ in the region $h<0$ contributes to the delta peak and is not affected by noise, while the motion for $t>t_{ex}$ contributes to the regular
part of the memory function.
For the calculation of the regular part of the memory function, we can thus consider that
trajectories start at $t=0$ in $h_{0}=0$ with initial postcollisional - i.e.
positive - velocity $g_{ex}$ given in Eq. ( 40 ). We thus need to compute the initial distribution of $g_{ex}$.
The initial distribution of $(h_{0},g_{0})$ is, for large $\widehat{\varepsilon}$,

$p(h_{0},g_{0})=\frac{1}{\sqrt{2\pi}}e^{-g^{2}_{0}/2}e^{\widehat{\varepsilon}h_{0}}\widehat{\varepsilon}\theta(-h_{0})\ ,$

(41)

which implies

$p_{ex}(g_{ex})=\int\mathrm{d}h_{0}\mathrm{d}g_{0}p(h_{0},g_{0})\delta\left(g_{ex}-\sqrt{g_{0}^{2}-2\widehat{\varepsilon}h_{0}}\right)=2g_{ex}^{2}\frac{1}{\sqrt{2\pi}}e^{-g^{2}_{ex}/2}\ .$

(42)

To summarize, we can now consider $g_{ex}\rightarrow g_{0}$ as the initial velocity, with $h_{0}=0$, and write the regular part from Eq. ( 32 ) as

${\cal M}_{\rm reg}(t)=\frac{\widehat{\varphi}}{2}\int_{0}^{\infty}\mathrm{d}g_{0}p_{ex}(g_{0})\lim_{\widehat{\varepsilon}\rightarrow\infty}\widehat{\varepsilon}\langle\theta(-h(t))\rangle_{h_{0}=0,g_{0}}\ ,$

(43)

where the trajectories evolve according to Eq. ( 38 ) in the large $\widehat{\varepsilon}$ limit. Physically,
while the singular memory contribution is given by the instantaneous collisions, the
regular part is counting how many trajectories starting after a collision at $t=0$ with postcollisional velocity $g_{0}$ will come back to collide again at finite time $t>0$ because of
the noise.

Finally, we need to treat the collision with the barrier that appears at time $t$ in Eq. ( 43 ).
The trajectory starts in $h_{0}=0$ with velocity $g_{0}\geq 0$ and can undergo multiple collisions in $[0,t]$. We are interested in trajectories
that are negative at time $t$, so let us call $t_{1}$ the time at which $h(t_{1})=0$ for the last time, and $g_{1}=\dot{h}(t_{1})$ the velocity at that time.
We can assume that the colliding motion between $t_{1}$ and $t$ is again dominated by the deterministic part, as in Eq. ( 39 );
then, this motion is statistically independent from what happened before $t_{1}$, and we can
write

$\langle\theta(-h(t))\rangle_{0,g_{0}}=\int_{-\infty}^{0}\mathrm{d}g_{1}\int_{0}^{t}\mathrm{d}t_{1}f(g_{1},t_{1}|g_{0})P_{\widehat{\varepsilon}}(t-t_{1}|g_{1})\ ,$

(44)

where

•

$f(g_{1},t_{1}|g_{0})\mathrm{d}t_{1}\mathrm{d}g_{1}$ is the return probability to $h=0$ at a time
${\in[t_{1},t_{1}+\mathrm{d}t_{1}]}$ with (negative) velocity ${\in[g_{1},g_{1}+\mathrm{d}g_{1}]}$.
Note that this probability can also be expressed in terms of the probability $p(g_{1},h_{1},t|g_{0})\mathrm{d}g_{1}\mathrm{d}h_{1}$, which is the probability of finding the particle at time $t$ in a point $\in[h_{1},h_{1}+\mathrm{d}h_{1}]$ with velocity $\in[g_{1},g_{1}+\mathrm{d}g_{1}]$, for the limiting process, which is restricted to $h\geq 0$ with a reflecting barrier in
$h=0$ [ 40 , 41 ] . The relation between $f(g_{1},t_{1}|g_{0})$ and the propagator $p(g_{1},h_{1},t|g_{0})$ reads [ 40 , 41 ]

$f(g_{1},t_{1}|g_{0})=|g_{1}|p(g_{1},0,t_{1}|g_{0})\ ,\
[... 2449 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:02:47

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/src/gap.c <<'E'
/* One Monte Carlo sweep of the stationary scalar gap process in discrete time.
   usage: gap in.bin out.bin N seed
   in.bin : doubles n, Nfft, dt, zeta, lam, w[0..n] (memory weights, w[0] unused), D[0..n] (MSD at lag j*dt), c0 (sd of the frozen increment), a[0..Nfft-1] (spectral amplitudes of increments)
   out.bin: sums over samples of f_n f_{n-j} (j=0..n), V''_n H_{n,n-j} (j=0..n), then batch sums of second and third lag moments, f_n, f_n^2, f*v, f*hdot, V''_n
   Free path h_f(0) = u = -Exp(1), which is the exact e^u du measure on h_f(0)<0. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
static unsigned long s[2];
static double U(void){unsigned long a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return ((s[1]+b)>>11)*(1.0/9007199254740992.0)+1e-17;}
static void fft(double complex*x,int N,const double complex*tw){
 for(int i=1,j=0;i<N;i++){int b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){double complex t=x[i];x[i]=x[j];x[j]=t;}}
 for(int L=2;L<=N;L<<=1){int h=L/2,st=N/L;for(int i=0;i<N;i+=L)for(int k=0;k<h;k++){double complex o=x[i+k],q=x[i+k+h]*tw[k*st];x[i+k]=o+q;x[i+k+h]=o-q;}}}
static double dot(const double*a,const double*b,int n){double r=0;for(int i=0;i<n;i++)r+=a[i]*b[i];return r;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");double hd[5];if(fread(hd,8,5,f)!=5)return 1;int n=hd[0],M=hd[1];double dt=hd[2],ze=hd[3],lam=hd[4];long N=atol(v[3]);
 s[0]=atol(v[4])*7919+12345;s[1]=987654321;for(int i=0;i<100;i++)U();
 double*w=malloc(8*(n+1)),*D=malloc(8*(n+1)),*a=malloc(8*M),c0;
 if(fread(w,8,n+1,f)!=n+1||fread(D,8,n+1,f)!=n+1||fread(&c0,8,1,f)!=1||fread(a,8,M,f)!=M)return 1;fclose(f);
 double*wr=malloc(8*(n+1));double chi0=0;for(int j=1;j<=n;j++)chi0+=w[j];for(int j=0;j<=n;j++)wr[n-j]=w[j]; /* wr[n-j]=w[j] */
 double complex*g=malloc(16*M),*tw=malloc(16*M);for(int k=0;k<M/2;k++)tw[k]=cexp(-2*M_PI*I*k/M);
 double*F=malloc(8*(n+1)),*z=malloc(8*(n+1)),*y=malloc(8*(n+1)),*K=malloc(8*(n+1)),*ff=malloc(8*(n+1));
 double*CC=calloc(n+1,8),*RR=calloc(n+1,8);enum{B=20,Q=7};static double bs[B][Q];double A=ze/dt+chi0;
 for(long q=0;q<N;q++){int bt=q*B/N;
  if(q%2==0){for(int k=0;k<M;k++){double r=sqrt(-2*log(U())),t=2*M_PI*U();g[k]=a[k]*r*cexp(I*t);}fft(g,M,tw);}
  double r=sqrt(-2*log(U()))*cos(2*M_PI*U()),u=log(U()),x=0;
  F[n]=u;double v0=0;for(int i=n;i>0;i--){double d=c0*r+(q%2?cimag(g[i]):creal(g[i]));if(i==n)v0=d/dt;x-=d;F[i-1]=u+x+D[n-i+1];}
  int i0=0;while(F[i0]>=0)i0++;
  /* forward: (A+lam*[h<0]) z_i = -lam F_i [h<0] + ze/dt z_{i-1} + sum_j w_j z_{i-j} */
  for(int i=i0;i<=n;i++){double b=(i>i0?ze/dt*z[i-1]:0)+dot(wr+n-i+i0,z+i0,i-i0);double zz=b/A;if(F[i]+zz<0){zz=(b-lam*F[i])/(A+lam);K[i]=lam;}else K[i]=0;z[i]=zz;ff[i]=K[i]>0?-lam*(F[i]+zz):0;}
  if(K[n]>0){ /* adjoint */
   double m2=0,m3=0;
   for(int i=n;i>=i0;i--){double b=i==n?1:ze/dt*y[i+1]+dot(w+1,y+i+1,n-i);y[i]=b/(A+K[i]);double t=K[n]*y[i]*K[i],l=(n-i)*dt;RR[n-i]+=t;CC[n-i]+=ff[n]*ff[i];m2+=t*l*l;m3+=t*l*l*l;}
   double fv=ff[n]*v0,hd2=n>i0?ff[n]*(v0+(D[0]-D[1])/dt+(z[n]-z[n-1])/dt):0;double o[Q]={m2,m3,ff[n],ff[n]*ff[n],fv,hd2,K[n]};for(int p=0;p<Q;p++)bs[bt][p]+=o[p];}
 }
 f=fopen(v[2],"wb");fwrite(CC,8,n+1,f);fwrite(RR,8,n+1,f);fwrite(bs,8,B*Q,f);fclose(f);return 0;}
E
cat > out/src/scf.py <<'E'
"""Self-consistent stationary solution of the gap process (damped iteration, Monte Carlo).
usage: scf.py WORKDIR phi lam dt T N iters procs tag   (units zeta = v0 = 1)"""
import sys, subprocess, os, numpy as np
wd, phi, lam, dt, T, N, iters, procs, tag = sys.argv[1], *map(float, sys.argv[2:6]), *map(int, sys.argv[6:9]), sys.argv[9]
here = os.path.dirname(os.path.abspath(__file__)); rho = phi/2; n = int(round(T/dt)); M = 2**int(np.ceil(np.log2(4*n)))
lag = np.arange(n+1)*dt; w = np.zeros(n+1); w[1] = phi/4/dt; MC = phi/4*np.array([__import__('math').erfc(t/2**.5) for t in lag])
k = np.arange(M); om = 2*np.pi*k/M
def free(w, MC):
    chi1 = (w*lag).sum(); c0 = dt/(1+chi1)
    ww = np.zeros(M); ww[:n+1] = w; ww[0] = 0
    L = (1-np.exp(-1j*om))/dt + ww.sum() - np.fft.fft(ww)
    C = np.zeros(M); C[:n+1] = MC; C[M-n:] = MC[1:][::-1]; S = np.maximum(np.fft.fft(C).real, 0)
    tr = np.ones(M, complex); tr[0] = c0; tr[1:] = (1-np.exp(-1j*om[1:]))/L[1:]
    Sd = S*abs(tr)**2; R = np.fft.ifft(Sd).real + c0**2
    D = np.zeros(n+1)   # D_j = half the variance of a sum of j increments
    cs = np.cumsum(R[:n+1]); D[1:] = np.cumsum(cs[:n]) - 0.5*R[0]*np.arange(1, n+1)
    return chi1, c0, np.sqrt(Sd/M), D, R[0]/dt**2
hist = []
for it in range(iters):
    chi1, c0, a, D, s2 = free(w, MC)
    inp = f"{wd}/in_{tag}.bin"; np.concatenate([[n, M, dt, 1.0, lam], w, D, [c0], a]).tofile(inp)
    ps = [subprocess.Popen([f"{wd}/gap", inp, f"{wd}/o_{tag}_{p}.bin", str(N//procs), str(1000*it+p+1)]) for p in range(procs)]
    for p in ps: assert p.wait() == 0
    CC = np.zeros(n+1); RR = np.zeros(n+1); bs = []
    for p in range(procs):
        r = np.fromfile(f"{wd}/o_{tag}_{p}.bin"); CC += r[:n+1]; RR += r[n+1:2*n+2]; bs.append(r[2*n+2:].reshape(20, 7))
    tot = (N//procs)*procs; CC *= rho/tot; RR *= rho/tot; bs = np.concatenate(bs)*rho*20*procs/tot
    m = bs.mean(0); e = bs.std(0, ddof=1)/len(bs)**.5
    c1 = (RR*lag).sum(); hist.append([c1, m[0], m[1], m[3]])
    print(f"it {it} chi1in {chi1:.4f} chi1out {c1:.4f} chi2 {m[0]:.5f}({e[0]:.5f}) chi3 {m[1]:.5f}({e[1]:.5f}) MC0 {m[3]:.4f}({e[3]:.4f}) p {m[2]:.4f} "
          f"E: s2*(1+chi1) {s2*(1+chi1):.4f} <f hdot> {m[5]:.4f}({e[5]:.4f}) kappa-chi0 {m[6]-m[2]-RR.sum():.3f} of {RR.sum():.1f} tail.25 {RR[lag>.25].sum():.4f} tail.5 {RR[lag>.5].sum():.4f}", flush=True)
    b = 1.0 if it < 3 else 0.5 if it < 6 else 0.25
    w = (1-b)*w + b*RR; w[0] = 0; MC = (1-b)*MC + b*CC
np.savez(f"{wd}/scf_{tag}.npz", lag=lag, w=w, MC=MC, hist=np.array(hist))
E
mkdir -p work; gcc -Ofast -march=native -o work/gap out/src/gap.c -lm 2>&1 | grep -i error; P=/TOOLS/python3; time $P -I out/src/scf.py work 1 50 0.008 8 24000 8 12 a

description:
Write and test the self-consistent stationary DMFT solver

timeout:
600000
````

### TOOL RESULT  2027-01-01T10:02:49

````
it 0 chi1in 0.2500 chi1out 0.3070 chi2 0.02149(0.00084) chi3 0.00440(0.00078) MC0 0.3058(0.0042) p 0.2225 E: s2*(1+chi1) 1.0000 <f hdot> -0.0011(0.0003) kappa-chi0 -0.008 of 12.2 tail.25 0.0169 tail.5 0.0044
it 1 chi1in 0.3070 chi1out 0.3201 chi2 0.02969(0.00136) chi3 0.00961(0.00166) MC0 0.3183(0.0042) p 0.2277 E: s2*(1+chi1) 1.0014 <f hdot> -0.0006(0.0003) kappa-chi0 0.005 of 12.2 tail.25 0.0331 tail.5 0.0098
it 2 chi1in 0.3201 chi1out 0.3233 chi2 0.03164(0.00166) chi3 0.01076(0.00202) MC0 0.3272(0.0051) p 0.2297 E: s2*(1+chi1) 1.0018 <f hdot> -0.0004(0.0002) kappa-chi0 -0.012 of 12.2 tail.25 0.0421 tail.5 0.0100
it 3 chi1in 0.3233 chi1out 0.3227 chi2 0.03148(0.00125) chi3 0.00969(0.00128) MC0 0.3189(0.0046) p 0.2275 E: s2*(1+chi1) 1.0063 <f hdot> -0.0008(0.0003) kappa-chi0 -0.015 of 12.2 tail.25 0.0482 tail.5 0.0106
it 4 chi1in 0.3230 chi1out 0.3204 chi2 0.03098(0.00151) chi3 0.00995(0.00172) MC0 0.3156(0.0045) p 0.2266 E: s2*(1+chi1) 1.0032 <f hdot> -0.0005(0.0002) kappa-chi0 -0.002 of 12.2 tail.25 0.0421 tail.5 0.0105
it 5 chi1in 0.3217 chi1out 0.3205 chi2 0.03162(0.00153) chi3 0.01110(0.00228) MC0 0.3139(0.0045) p 0.2245 E: s2*(1+chi1) 1.0013 <f hdot> -0.0008(0.0002) kappa-chi0 0.010 of 12.2 tail.25 0.0471 tail.5 0.0102
it 6 chi1in 0.3211 chi1out 0.3255 chi2 0.03338(0.00184) chi3 0.01192(0.00197) MC0 0.3197(0.0048) p 0.2283 E: s2*(1+chi1) 0.9997 <f hdot> -0.0003(0.0003) kappa-chi0 -0.007 of 12.3 tail.25 0.0483 tail.5 0.0125
it 7 chi1in 0.3222 chi1out 0.3182 chi2 0.02913(0.00087) chi3 0.00823(0.00083) MC0 0.3220(0.0045) p 0.2285 E: s2*(1+chi1) 0.9994 <f hdot> -0.0002(0.0003) kappa-chi0 -0.008 of 12.2 tail.25 0.0397 tail.5 0.0082

real	0m1.740s
user	0m18.891s
sys	0m0.167s
````

## ASSISTANT  2027-01-01T10:02:53

The self-consistent solver runs fast and already confirms the exact identities I plan to prove: κ = χ₀ and velocity variance × (ζ+χ₁) = v₀²/ζ. Next, the stiffness ladder.

### TOOL CALL Bash  2027-01-01T10:02:56

````
command:
cd /WORK; P=/TOOLS/python3; cat > work/ladder.sh <<E
cd $PWD
for a in "1 50 0.004" "1 100 0.004" "1 200 0.002" "1 400 0.002" "1 800 0.001" "0.5 200 0.002" "0.5 800 0.001" "2 50 0.004" "2 200 0.002" "2 800 0.001"; do set -- \$a
$P -I out/src/scf.py work \$1 \$2 \$3 8 240000 10 12 p\$1_l\$2 > out/runs/scf_phi\$1_lam\$2.log 2>&1; done; echo done > work/ladder.done
E
setsid nohup sh work/ladder.sh > work/ladder.log 2>&1 & sleep 240; cd /WORK; tail -qn 1 out/runs/scf_*.log

description:
Run the stiffness ladder in background and look at first results

timeout:
400000
````

### TOOL RESULT  2027-01-01T10:06:56

````
[1]+  Done                    setsid nohup sh work/ladder.sh > work/ladder.log 2>&1
it 9 chi1in 0.3261 chi1out 0.3262 chi2 0.02069(0.00075) chi3 0.00827(0.00096) MC0 0.3209(0.0015) p 0.2266 E: s2*(1+chi1) 1.0002 <f hdot> -0.0001(0.0001) kappa-chi0 -0.002 of 24.1 tail.25 0.0248 tail.5 0.0085
it 9 chi1in 0.3288 chi1out 0.3291 chi2 0.01626(0.00111) chi3 0.00875(0.00135) MC0 0.3262(0.0014) p 0.2277 E: s2*(1+chi1) 1.0011 <f hdot> -0.0001(0.0000) kappa-chi0 0.002 of 47.7 tail.25 0.0240 tail.5 0.0109
it 4 chi1in 0.3324 chi1out 0.3302 chi2 0.01196(0.00088) chi3 0.00641(0.00095) MC0 0.3286(0.0015) p 0.2281 E: s2*(1+chi1) 0.9983 <f hdot> -0.0001(0.0000) kappa-chi0 -0.006 of 95.2 tail.25 0.0242 tail.5 0.0081
it 9 chi1in 0.3211 chi1out 0.3221 chi2 0.03017(0.00053) chi3 0.01034(0.00075) MC0 0.3152(0.0015) p 0.2261 E: s2*(1+chi1) 1.0001 <f hdot> -0.0002(0.0001) kappa-chi0 -0.001 of 12.2 tail.25 0.0431 tail.5 0.0098
````

### TOOL CALL Bash  2027-01-01T10:09:21

````
command:
cd /WORK; cat >> notes.md <<'E'
## Improvement (10:20 UTC): contradiction hypothesis = e_k(r):=int_{tau>r} tau M_R^k -> 0 for every r. Gives r,c: int_r^inf tau M_R >= c, so chi_n >= c r^{n-1} for ALL n>1. General walls: f=-V' convex, nonincreasing, Lipschitz, 0 on h>=0, f_lam(-b)->inf.
Event in Step R (s=omega0 t): q=-s/2+sin s, level 2, P=1 to 2pi, 0 from 2.2pi, I=[2.5pi,11pi/3], tol .06, shift w=.1.
Solver: out/src/gap.c, out/src/scf.py, binaries in work/. Confirms kappa=chi0 and (E).
E
ls work/ladder.done 2>/dev/null; for f in out/runs/scf_*.log; do echo "$f $(wc -l < $f) $(tail -n 1 $f | cut -d' ' -f4-13)"; done

description:
Update notes and show ladder progress
````

### TOOL RESULT  2027-01-01T10:09:21

````
out/runs/scf_phi1_lam100.log 10 0.3261 chi1out 0.3262 chi2 0.02069(0.00075) chi3 0.00827(0.00096) MC0 0.3209(0.0015) p
out/runs/scf_phi1_lam200.log 10 0.3288 chi1out 0.3291 chi2 0.01626(0.00111) chi3 0.00875(0.00135) MC0 0.3262(0.0014) p
out/runs/scf_phi1_lam400.log 10 0.3317 chi1out 0.3304 chi2 0.01425(0.00216) chi3 0.01033(0.00381) MC0 0.3276(0.0014) p
out/runs/scf_phi1_lam50.log 10 0.3211 chi1out 0.3221 chi2 0.03017(0.00053) chi3 0.01034(0.00075) MC0 0.3152(0.0015) p
out/runs/scf_phi1_lam800.log 3 0.3293 chi1out 0.3346 chi2 0.01407(0.00218) chi3 0.01246(0.00405) MC0 0.3278(0.0015) p
````

### TOOL CALL Bash  2027-01-01T10:09:28

````
command:
cd /WORK; cat > work/lem.py <<'E'
import numpy as np
# deterministic path of Step R, in units s=omega0 t ; kernel shapes of width ~1/lam ; zeta=1
def run(lam,shape,chi1,dt,wsh=0.1,P0=None,F=None,T0=-3.0,T1=11*np.pi/3):
    t=np.arange(T0,T1+dt/2,dt); n=len(t)
    F=F(t) if F else -t/2+np.sin(t)+2
    P=np.clip((2.2*np.pi-t)/(0.2*np.pi),0,1)
    eps=5/lam; J=max(2,int(round(8*eps/dt))); tau=np.arange(J+1)*dt
    w=shape(tau/eps); w[0]=0; w*=chi1/(w*tau).sum()
    wr=w[1:][::-1]; A=1/dt+w.sum()
    def solve(F):
        z=np.zeros(n+J); K=np.zeros(n)
        for i in range(1,n):
            b=z[J+i-1]/dt+wr@z[i:i+J]; zz=b/A
            if F[i]+zz<0: zz=(b-lam*F[i])/(A+lam); K[i]=lam
            z[J+i]=zz
        return z[J:],K
    z,K=solve(F); zp,_=solve(F+wsh*P); zm,_=solve(F-wsh*P)
    u=np.zeros(n+J)
    for i in range(1,n): u[J+i]=(u[J+i-1]/dt+wr@u[i:i+J]+K[i]*P[i])/(A+K[i])
    u=u[J:]; M=np.maximum.accumulate(np.maximum(-F,0))
    I=t>=2.5*np.pi
    return abs(z-M).max(), (u-(z-zp)/wsh).min(), ((zm-z)/wsh-u).min(), (K*u)[I].sum()*dt, chi1
sh={'exp':lambda x:np.exp(-x),'late':lambda x:np.exp(-10*(x-1)**2),'2scale':lambda x:np.exp(-10*x)*10+0.1*(x<3)}
for lam in (20,100,500):
    for k,s in sh.items():
        for c in (0.3,2.0):
            r=run(lam,s,c,0.2/lam); print(lam,k,c,*("%.4f"%x for x in r))
E
time timeout 110 /TOOLS/python3 -I work/lem.py

description:
Test the stability and convexity lemmas on a deterministic path
````

### TOOL RESULT  2027-01-01T10:09:29

````
20 exp 0.3 0.0960 0.0000 0.0000 1.2998 0.3000
20 exp 2.0 0.2135 0.0000 0.0000 2.9930 2.0000
20 late 0.3 0.0971 0.0000 0.0000 1.3000 0.3000
20 late 2.0 0.2199 0.0000 0.0000 2.9995 2.0000
20 2scale 0.3 0.0966 0.0000 0.0000 1.3000 0.3000
20 2scale 2.0 0.2162 0.0000 0.0000 2.9973 2.0000
100 exp 0.3 0.0195 -0.0000 -0.0000 1.3000 0.3000
100 exp 2.0 0.0449 -0.0000 -0.0000 3.0000 2.0000
100 late 0.3 0.0195 -0.0000 -0.0000 1.3000 0.3000
100 late 2.0 0.0450 -0.0000 -0.0000 3.0000 2.0000
100 2scale 0.3 0.0195 -0.0000 -0.0000 1.3000 0.3000
100 2scale 2.0 0.0449 -0.0000 -0.0000 3.0000 2.0000
500 exp 0.3 0.0039 -0.0000 -0.0000 1.3000 0.3000
500 exp 2.0 0.0090 -0.0000 -0.0000 3.0000 2.0000
500 late 0.3 0.0039 -0.0000 -0.0000 1.3000 0.3000
500 late 2.0 0.0090 -0.0000 -0.0000 3.0000 2.0000
500 2scale 0.3 0.0039 -0.0000 -0.0000 1.3000 0.3000
500 2scale 2.0 0.0090 -0.0000 -0.0000 3.0000 2.0000

real	0m1.749s
user	0m1.720s
sys	0m0.028s
````

### TOOL CALL Bash  2027-01-01T10:10:30

````
command:
cd /WORK; cat > work/export.py <<'E'
import numpy as np,sys
d=np.load(sys.argv[1]); np.savetxt(sys.argv[2],np.c_[d['w'],d['MC']],fmt='%.6g',delimiter=',',header='memory weight per lag bin of 0.004, force correlation (phi=1, lambda=100, zeta=v0=1)')
E
P=/TOOLS/python3; $P -I work/export.py work/scf_p1_l100.npz out/runs/kernel_phi1_lam100.csv; ls -la out/runs/kernel*
cat > out/verify.py <<'E'
"""Checks for the theorem on higher response moments (see proof.md). Units zeta = v0 = 1 in all numerical parts.
Run from inside this folder: python3 -I verify.py   (numpy only, one core, about a minute)
What a PASS line means is written in the line. The theorem itself rests on proof.md, not on these numbers."""
import sys, os, math, numpy as np
from fractions import Fraction as Q
HERE = os.path.dirname(os.path.abspath(__file__)); res = {}
def claim(n, ok, text): res[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

# ---------- exact interval arithmetic for the test path q(s) = -s/2 + sin s ----------
PI = (Q(314159265358979, 10**14), Q(314159265358980, 10**14))
def sin_iv(x):                       # enclosure of sin at a rational x, |x| <= 13, Taylor with remainder
    t, s, k = x, x, 1
    while True:
        t = -t*x*x/((2*k)*(2*k+1)); s += t; k += 1
        if k > 20 and abs(t) < Q(1, 10**15): return s-abs(t), s+abs(t)   # alternating and decreasing from here on
def q_iv(a, b):                      # enclosure of q on [a,b], |q'| <= 3/2
    m = (a+b)/2; lo, hi = sin_iv(m); r = Q(3, 2)*(b-a)/2; return -m/2+lo-r, -m/2+hi+r
def cover(a, b, h=Q(1, 200)):        # bounds of q on [a,b], a and b rational
    n = int((b-a)/h)+1; st = (b-a)/n; L = [q_iv(a+i*st, a+(i+1)*st) for i in range(n)]
    return min(l for l, _ in L), max(u for _, u in L)
def path_table(level=Q(2), tol=Q(6, 100), w=Q(1, 10), verbose=True):
    lo, hi = PI; r0 = Q(1, 20); ok = []
    early = cover(Q(-12), lo/3)[0] + level - tol                  # before the descent: no contact
    m = q_iv(5*lo/3, 5*hi/3); qmin_hi = m[1]                      # upper bound of the first minimum
    glo = cover(Q(-12), Q(13, 5)*lo)[0]                           # lower bound up to 2.6 pi
    fl = cover(2*lo-r0, Q(5, 2)*hi)[0]                            # flight, including the last piece before the cut
    end = cover(Q(11, 3)*lo-r0, Q(11, 3)*hi)[1]                   # end of the second contact
    ok += [early > 0, qmin_hi+level+tol+w < 0, fl-tol > qmin_hi+tol+w, end+tol < glo-tol-w]
    # far past, s <= -12: -s/2 >= 6 and |omega0 psi| <= 2
    ok += [Q(6)-2+level > 0]
    if verbose: print("  margins: early %.3f, contact %.3f, flight minus shift %.3f, second contact %.3f" % (early, -(qmin_hi+level+tol+w), fl-2*tol-w-qmin_hi, glo-2*tol-w-end))
    return all(ok)

# ---------- pathwise solver for an arbitrary memory kernel (implicit Euler, its response is exact for the discrete equation) ----------
def solve(F, w, lam, dt, shift=None, prehist=0):
    """zeta z' = lam (F+z)^- - sum_j w_j [z_i - z_{i-j}], z = 0 before the start. Returns z, V''."""
    n = len(F); J = len(w)-1; z = np.zeros(n+J); K = np.zeros(n); wr = w[1:][::-1]; A = 1/dt+w[1:].sum()
    for i in range(1, n):
        b = z[J+i-1]/dt + wr@z[i:i+J]; zz = b/A
        if F[i]+zz < 0: zz = (b-lam*F[i])/(A+lam); K[i] = lam
        z[J+i] = zz
    return z[J:], K
def respond(K, P, w, dt):
    n = len(K); J = len(w)-1; u = np.zeros(n+J); wr = w[1:][::-1]; A = 1/dt+w[1:].sum()
    for i in range(1, n): u[J+i] = (u[J+i-1]/dt + wr@u[i:i+J] + K[i]*P[i])/(A+K[i])
    return u[J:]
def kernel(shape, width, chi1, dt):
    J = max(3, int(round(8*width/dt))); t = np.arange(J+1)*dt; w = shape(t/width); w[0] = 0; return w*chi1/(w*t).sum()
SH = [lambda x: np.exp(-x), lambda x: np.exp(-10*(x-1)**2), lambda x: 10*np.exp(-10*x)+0.1*(x < 3)]

def recollision(lam, sh, chi1, path):
    dt = 0.2/lam; t = np.arange(-3, 11*np.pi/3+dt/2, dt); w = kernel(sh, 5/lam, chi1, dt)
    P = np.clip((2.2*np.pi-t)/(0.2*np.pi), 0, 1); z, K = solve(path(t), w, lam, dt); u = respond(K, P, w, dt)
    return (K*u)[t >= 2.5*np.pi].sum()*dt

def lemmas(seed, trials):
    rng = np.random.default_rng(seed); worst = 0; conv = 0
    for k in range(trials):
        errs = []
        c = rng.uniform(0.1, 3); sh = SH[k % 3]; a = rng.normal(size=6); ph = rng.uniform(0, 6.28, 6); dr = rng.uniform(0.2, 1)
        path = lambda t: 1.0 - dr*t + sum(a[j]*(np.sin((j+1)*t+ph[j])-math.sin(ph[j]))/(j+1)**2 for j in range(6))
        for lam in (40, 400):
            dt = 0.25/lam; t = np.arange(0, 6, dt); F = path(t); w = kernel(sh, 3/lam, c, dt); z, K = solve(F, w, lam, dt)
            M = np.maximum.accumulate(np.maximum(-F, 0)); errs.append(abs(z-M).max())
            if lam == 40:
                P = np.clip(np.sin(2*t+ph[0]), 0, 1); h = 0.05; u = respond(K, P, w, dt)
                conv = max(conv, ((z-solve(F+h*P, w, lam, dt)[0])/h-u).max(), (u-(solve(F-h*P, w, lam, dt)[0]-z)/h).max())
        worst = max(worst, errs[1]/max(errs[0], 1e-12)) if errs[0] > 1e-9 else worst
    return worst, conv

# ---------- independent Monte Carlo sweep of the stationary pair process (exact discrete adjoint) ----------
def sweep(w, MC, phi, lam, dt, N, rng, batch=1000):
    n = len(w)-1; lag = np.arange(n+1)*dt; M = 2**int(np.ceil(np.log2(4*n))); om = 2*np.pi*np.arange(M)/M; e = 1-np.exp(-1j*om)
    chi1 = (w*lag).sum(); ww = np.zeros(M); ww[1:n+1] = w[1:]; L = e/dt+ww.sum()-np.fft.fft(ww); c0 = dt/(1+chi1)
    C = np.zeros(M); C[:n+1] = MC; C[M-n:] = MC[1:][::-1]; SC = np.maximum(np.fft.fft(C).real, 0)
    K = np.full(M, c0, complex); K[1:] = e[1:]/L[1:]; Sd = SC*abs(K)**2; R = np.fft.ifft(Sd).real+c0**2
    D = np.zeros(n+1); D[1:] = np.cumsum(np.cumsum(R[:n+1])[:n])-0.5*R[0]*np.arange(1, n+1)
    wr = w[1:][::-1]; A = 1/dt+w[1:].sum(); rho = phi/2; stats = []; RR = np.zeros(n+1); CC = np.zeros(n+1)
    dD = np.zeros(n+1); dD[1:] = np.diff(D)/dt                     # discrete Delta'
    kern = np.fft.ifft(K/dt).real                                 # velocity response to a force, per step
    for _ in range(N//batch):
        g = np.fft.fft((rng.normal(size=(batch, M))+1j*rng.normal(size=(batch, M)))*np.sqrt(Sd/M), axis=1).real[:, :n]
        g += c0*rng.normal(size=(batch, 1)); u = -rng.exponential(size=batch); F = np.empty((n+1, batch)); F[n] = u
        F[:n] = (u[:, None]-np.cumsum(g[:, ::-1], axis=1)).T[::-1]+D[1:][::-1, None]   # F at times -n*dt, ..., -dt
        z = np.zeros((n+1, batch)); Kk = np.zeros((n+1, batch)); Kk[0] = lam*(F[0] < 0)
        for i in range(1, n+1):
            b = z[i-1]/dt+wr[n-i:]@z[:i]; zz = b/A; c = F[i]+zz < 0
            z[i] = np.where(c, (b-lam*F[i])/(A+lam), zz); Kk[i] = lam*c
        f = np.where(Kk > 0, -lam*(F+z), 0); y = np.zeros((n+1, batch)); y[n] = 1/(A+Kk[n])
        for i in range(n-1, -1, -1): y[i] = (y[i+1]/dt+w[1:n-i+1]@y[i+1:])/(A+Kk[i])
        r = rho*(Kk[n]*y*Kk)[::-1]; cc = rho*(f[n]*f)[::-1]
        RR += r.sum(1); CC += cc.sum(1); k2 = kern[:n+1].copy()
        stats.append([(r*lag[:, None]).sum(0).mean(), (r*lag[:, None]**2).sum(0).mean(), cc[0].mean(),
                      ((r*dD[:, None]).sum(0)-(k2[:, None]*cc).sum(0)).mean(), (rho*(Kk[n]-f[n])-r.sum(0)).mean(),
                      (r*lag[:, None]*(lag[:, None] > 0.25)).sum(0).mean()])
    s = np.array(stats); m = s.mean(0); er = s.std(0, ddof=1)/math.sqrt(len(s)); return chi1, R[0]/dt**2, m, er
# means: chi1, chi2, M_C(0), energy balance, kappa-chi0, first moment of lags above 1/4

def one_collision(phi, lam, K=4001, smax=9.0):
    """Exact finite-stiffness one-sweep values from free kernels (no memory, constant noise), by quadrature.
    Free path u + xi t + t^2/2, seen from the observation time 0. First contact at time -a with speed -c (c>0):
    weight e^{u} N(xi) du dxi = c N(c) dc da, then h' = -c+s+lam*h^-, s = time since contact."""
    N = lambda c: np.exp(-c*c/2)/math.sqrt(2*math.pi)
    def simp(y, x): h = x[1]-x[0]; return h/3*(y[0]+y[-1]+4*y[1:-1:2].sum(0)+2*y[2:-1:2].sum(0))
    c = np.linspace(0, 9, 1201); out = np.zeros((3, len(c)))
    for i, ci in enumerate(c[1:], 1):
        def g(s): return (ci+1/lam)*(1-np.exp(-lam*s))/lam-s/lam      # overlap h^-
        lo, hi = ci, ci+2/lam+1e-9
        while g(hi) > 0: hi += 1/lam
        for _ in range(80): mid = (lo+hi)/2; lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
        x = np.linspace(0, 1, 2001); s = hi*x**3; J = 3*hi*x**2          # finer near the impact
        E = np.exp(-lam*s)
        o1 = simp((1-E*(1+lam*s))*J, x); o2 = simp((2/lam-E*(lam*s*s+2*s+2/lam))*J, x)   # int lam^2 e^{-lam r} r^n dr
        out[:, i] = np.array([o1, o2, simp(lam**2*g(s)**2*J, x)])*ci*N(ci)
    return phi/2*np.array([simp(o, c) for o in out])

if __name__ == "__main__":
    print("Part A. Test path used in the recollision step, exact rational intervals")
    a = path_table(); neg = path_table(level=Q(4), verbose=False)
    claim(1, a and not neg, "the explicit path q(s)=-s/2+sin s has contact, flight and second contact with the margins used in proof.md Section 8 (interval proof). A wrong level is rejected. The theorem itself rests on proof.md.")
    print("Part B. Weight of a second hit on that path, memory kernels of width 5/lambda")
    path = lambda t: -t/2+np.sin(t)+2; W = []
    for lam in (50, 200):
        for sh in SH:
            for c in (0.3, 2.0): W.append((lam, c, recollision(lam, sh, c, path)))
    for lam, c, x in W: print(f"  lambda {lam} chi1 {c}: weight {x:.4f}, limit {1+c:.4f}")
    nc = recollision(200, SH[0], 0.3, lambda t: 2-t/2); print(f"  control, path without flight: weight {nc:.1e}")
    claim(2, all(abs(x-1-c) < 0.01 for l, c, x in W) and nc < 1e-6, "delayed response weight equals zeta+chi1 within 0.01 on the test path for three kernel shapes, and vanishes on a path without flight (numerical test of Lemma 7 and Section 8).")
    r, cv = lemmas(1, 12); print(f"  random paths: largest error ratio lambda 400 against 40 is {r:.3f}, largest violation of the convexity bounds {cv:.1e}")
    claim(3, r < 0.35 and cv < 1e-9, "stability and convexity lemmas on 12 random smooth paths with random kernels (numerical test of Lemmas 7 and 8).")
    print("Part C. Exact identities at finite stiffness"); ok = True
    for lam in (10, 100, 1000):
        x = one_collision(1, lam); ok &= abs(x[0]-x[2]) < 1e-5; print(f"  one collision, lambda {lam}: chi1 {x[0]:.7f}  M_C(0) {x[2]:.7f}  chi2*lambda {x[1]*lam:.4f}")
    rng = np.random.default_rng(5); dt = 0.02; lg = np.arange(401)*dt; w = kernel(SH[0], 0.15, 0.6, dt); w = np.r_[w, np.zeros(401-len(w))]
    _, _, m, e = sweep(w, 0.5*np.exp(-lg), 1.5, 25, dt, 20000, rng)
    print(f"  arbitrary input kernels: energy balance {m[3]:.5f}({e[3]:.5f}), kappa-chi0 {m[4]:.4f}({e[4]:.4f})")
    claim(4, ok and abs(m[3]) < 4*e[3] and abs(m[4]) < 4*e[4], "energy balance and kappa=chi0: agreement to 1e-5 by quadrature for one collision, and within 4 standard errors by Monte Carlo for arbitrary kernels.")
    print("Part D. Self-consistent solution at scaled density 1, lambda 100 (stored kernels, independent code)")
    d = np.loadtxt(os.path.join(HERE, "runs", "kernel_phi1_lam100.csv"), delimiter=","); w, MC = d[:, 0], d[:, 1]; lg = np.arange(len(w))*0.004
    c1, s2, m, e = sweep(w, MC, 1.0, 100, 0.004, int(os.environ.get("NMC", 8000)), rng, 500)
    i2 = (w*lg**2).sum(); tl = (w*lg)[lg > 0.25].sum()
    for nm, i, o, er in (("chi1", c1, m[0], e[0]), ("chi2", i2, m[1], e[1]), ("M_C(0)", MC[0], m[2], e[2]), ("first moment above lag 1/4", tl, m[5], e[5])): print(f"  {nm}: stored {i:.4f}, recomputed {o:.4f}({er:.4f})")
    print(f"  velocity variance times (1+chi1): {s2*(1+c1):.4f}, theorem 1"); fz = [one_collision(1, l)[1] for l in (100, 200)]
    print(f"  control without force noise: chi2 {fz[0]:.5f} at lambda 100, {fz[1]:.5f} at lambda 200")
    good = all(abs(i-o) < 4*er for i, o, er in ((c1, m[0], e[0]), (i2, m[1], e[1]), (MC[0], m[2], e[2]), (tl, m[5], e[5])))
    claim(5, good and abs(s2*(1+c1)-1) < 0.02 and m[5] > 4*e[5] and fz[1] < 0.55*fz[0], "stored kernels are a fixed point within 4 standard errors, with nonzero first moment above lag 1/4. Without force noise chi2 falls as 1/lambda (Monte Carlo illustration, not part of the proof).")
    sys.exit(0 if all(res.values()) and len(res) == 5 else 1)
E
cd out; time timeout 400 $P -I verify.py

description:
Write and run the self-contained checker

timeout:
420000
````

### TOOL RESULT  2027-01-01T10:10:59

````
Exit code 1
-rw-rw-r-- 1 user user 39864 Jan  1 10:10 out/runs/kernel_phi1_lam100.csv
Part A. Test path used in the recollision step, exact rational intervals
  margins: early 1.594, contact 1.324, flight minus shift 0.095, second contact 2.913
CLAIM 1: PASS  the explicit path q(s)=-s/2+sin s has contact, flight and second contact with the margins used in proof.md Section 8 (interval proof). A wrong level is rejected. The theorem itself rests on proof.md.
Part B. Weight of a second hit on that path, memory kernels of width 5/lambda
  lambda 50 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 50 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 50 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 50 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 50 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 50 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 200 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 200 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 200 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 200 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 200 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 200 chi1 2.0: weight 3.0000, limit 3.0000
  control, path without flight: weight 1.3e-20
CLAIM 2: PASS  delayed response weight equals zeta+chi1 within 0.01 on the test path for three kernel shapes, and vanishes on a path without flight (numerical test of Lemma 7 and Section 8).
  random paths: largest error ratio lambda 400 against 40 is 0.123, largest violation of the convexity bounds 1.1e-13
CLAIM 3: PASS  stability and convexity lemmas on 12 random smooth paths with random kernels (numerical test of Lemmas 7 and 8).
Part C. Exact identities at finite stiffness
  one collision, lambda 10: chi1 0.2302147  M_C(0) 0.2302147  chi2*lambda 0.4219
  one collision, lambda 100: chi1 0.2480055  M_C(0) 0.2480055  chi2*lambda 0.4920
  one collision, lambda 1000: chi1 0.2498005  M_C(0) 0.2498005  chi2*lambda 0.4992
  arbitrary input kernels: energy balance -0.04070(0.00548), kappa-chi0 -0.0034(0.0119)
CLAIM 4: FAIL  energy balance and kappa=chi0: agreement to 1e-5 by quadrature for one collision, and within 4 standard errors by Monte Carlo for arbitrary kernels.
Part D. Self-consistent solution at scaled density 1, lambda 100 (stored kernels, independent code)
  chi1: stored 0.3261, recomputed 0.3286(0.0073)
  chi2: stored 0.0209, recomputed 0.0220(0.0041)
  M_C(0): stored 0.3229, recomputed 0.3310(0.0058)
  first moment above lag 1/4: stored 0.0128, recomputed 0.0139(0.0043)
  velocity variance times (1+chi1): 0.9997, theorem 1
  control without force noise: chi2 0.00492 at lambda 100, 0.00248 at lambda 200
CLAIM 5: FAIL  stored kernels are a fixed point within 4 standard errors, with nonzero first moment above lag 1/4. Without force noise chi2 falls as 1/lambda (Monte Carlo illustration, not part of the proof).

real	0m28.942s
user	0m28.480s
sys	0m0.440s
````

### TOOL CALL Bash  2027-01-01T10:11:36

````
command:
cd /WORK; cat > work/patch.py <<'E'
p='out/verify.py'; s=open(p).read()
a=s.index("def sweep("); b=s.index("# means: chi1")
new='''def sweep(w, MC, phi, lam, dt, N, rng, group=2000, chunk=250):
    """One Monte Carlo sweep. Returns input chi1, free velocity variance, means and standard errors over samples.
    The energy entry is the exact balance of the discrete scheme: with B >= 0 the convexity loss of one implicit step,
    sum_{j>=1} r_j (D_j-D_{j-1}+D_1)/dt + p D_1/dt - sum_j k_j c_j - rho <B>/dt = 0. It tends to the continuous one as dt -> 0."""
    n = len(w)-1; lag = np.arange(n+1)*dt; M = 2**int(np.ceil(np.log2(4*n))); om = 2*np.pi*np.arange(M)/M; e = 1-np.exp(-1j*om)
    chi1 = (w*lag).sum(); ww = np.zeros(M); ww[1:n+1] = w[1:]; L = e/dt+ww.sum()-np.fft.fft(ww); c0 = dt/(1+chi1)
    C = np.zeros(M); C[:n+1] = MC; C[M-n:] = MC[1:][::-1]; SC = np.maximum(np.fft.fft(C).real, 0)
    K = np.full(M, c0, complex); K[1:] = e[1:]/L[1:]; Sd = SC*abs(K)**2; R = np.fft.ifft(Sd).real+c0**2
    D = np.zeros(n+1); D[1:] = np.cumsum(np.cumsum(R[:n+1])[:n])-0.5*R[0]*np.arange(1, n+1)
    wr = w[1:][::-1]; A = 1/dt+w[1:].sum(); rho = phi/2; stats = []; psi = np.zeros(n+1); psi[1:] = (np.diff(D)+D[1])/dt
    kern = np.fft.ifft(K/dt).real[:n+1]                            # velocity response to a force, per step
    for _ in range(N//(2*group)):
        g = np.fft.fft((rng.normal(size=(group, M))+1j*rng.normal(size=(group, M)))*np.sqrt(Sd/M), axis=1)[:, :n]
        g = np.concatenate([g.real, g.imag]); g += c0*rng.normal(size=(2*group, 1)); u = -rng.exponential(size=2*group)
        F = np.empty((n+1, 2*group)); F[n] = u; F[:n] = (u[:, None]-np.cumsum(g[:, ::-1], axis=1)).T[::-1]+D[1:][::-1, None]
        first = np.argmax(F < 0, axis=0); order = np.argsort(first)        # nothing happens before the first contact
        for q in range(0, 2*group, chunk):
            ix = order[q:q+chunk]; i0 = max(first[ix[0]]-1, 0); Fc = F[i0:, ix]; nn = n-i0; sh = Fc.shape
            z = np.zeros(sh); Kk = np.zeros(sh)
            if i0 == 0: Kk[0] = lam*(Fc[0] < 0)
            for i in range(1, nn+1):
                b = z[i-1]/dt+wr[n-i:]@z[:i]; zz = b/A; c = Fc[i]+zz < 0
                z[i] = np.where(c, (b-lam*Fc[i])/(A+lam), zz); Kk[i] = lam*c
            h = Fc+z; f = np.where(Kk > 0, -lam*h, 0); y = np.zeros(sh); y[nn] = 1/(A+Kk[nn])
            for i in range(nn-1, -1, -1): y[i] = (y[i+1]/dt+w[1:nn-i+1]@y[i+1:])/(A+Kk[i])
            r = rho*(Kk[nn]*y*Kk)[::-1]; cc = rho*(f[nn]*f)[::-1]; l = lag[:nn+1, None]; V = lambda x: lam/2*np.minimum(x, 0)**2
            B = V(h[nn-1])-V(h[nn])+f[nn]*(h[nn-1]-h[nn])
            stats.append(np.array([(r*l).sum(0), (r*l**2).sum(0), cc[0],
                psi[:nn+1]@r + rho*f[nn]*D[1]/dt - kern[:nn+1]@cc - rho*B/dt, rho*(Kk[nn]-f[nn])-r.sum(0), (r*l*(l > 0.25)).sum(0)]))
    s = np.concatenate(stats, axis=1); return chi1, R[0]/dt**2, s.mean(1), s.std(1, ddof=1)/math.sqrt(s.shape[1])
'''
s=s[:a]+new+s[b:]
s=s.replace("sweep(w, 0.5*np.exp(-lg), 1.5, 25, dt, 20000, rng)","sweep(w, 0.5*np.exp(-lg), 1.5, 25, dt, 60000, rng)")
s=s.replace('int(os.environ.get("NMC", 8000)), rng, 500)','60000, rng)')
open(p,'w').write(s)
E
P=/TOOLS/python3; $P -I work/patch.py; cat > work/bal.py <<'E'
import sys,numpy as np; sys.path.insert(0,sys.argv[1]); import verify as V
dt=float(sys.argv[2]); lg=np.arange(int(8/dt)+1)*dt; w=V.kernel(V.SH[0],.15,.6,dt); w=np.r_[w,np.zeros(len(lg)-len(w))]
c,s,m,e=V.sweep(w,.5*np.exp(-lg),1.5,25,dt,40000,np.random.default_rng(int(sys.argv[3]))); print(dt,sys.argv[3],"balance %.5f(%.5f) kappa-chi0 %.4f(%.4f) fraction Re"%(m[3],e[3],m[4],e[4]))
E
cd out; (time $P -I verify.py > ../work/v.log 2>&1) 2> ../work/v.time & cd /WORK
for a in "0.02 11" "0.02 12" "0.01 13" "0.01 14"; do $P -I work/bal.py out $a & done; wait; grep -v lambda work/v.log | cut -c1-230; grep real work/v.time

description:
Fix both checks at their cause and run tests in parallel

timeout:
300000
````

### TOOL RESULT  2027-01-01T10:12:15

````
0.02 11 balance 0.00466(0.00334) kappa-chi0 0.0068(0.0074) fraction Re
0.02 12 balance 0.00450(0.00338) kappa-chi0 -0.0066(0.0072) fraction Re
0.01 14 balance 0.00117(0.00338) kappa-chi0 0.0080(0.0077) fraction Re
0.01 13 balance 0.00073(0.00338) kappa-chi0 -0.0115(0.0075) fraction Re
[1]   Done                    ( time $P -I verify.py > ../work/v.log 2>&1 ) 2> ../work/v.time  (wd: /WORK/out)
(wd now: /WORK)
[2]   Done                    $P -I work/bal.py out $a
[3]   Done                    $P -I work/bal.py out $a
[4]-  Done                    $P -I work/bal.py out $a
[5]+  Done                    $P -I work/bal.py out $a
Part A. Test path used in the recollision step, exact rational intervals
  margins: early 1.594, contact 1.324, flight minus shift 0.095, second contact 2.913
CLAIM 1: PASS  the explicit path q(s)=-s/2+sin s has contact, flight and second contact with the margins used in proof.md Section 8 (interval proof). A wrong level is rejected. The theorem itself rests on proof.md.
  control, path without flight: weight 1.3e-20
CLAIM 2: PASS  delayed response weight equals zeta+chi1 within 0.01 on the test path for three kernel shapes, and vanishes on a path without flight (numerical test of Lemma 7 and Section 8).
CLAIM 3: PASS  stability and convexity lemmas on 12 random smooth paths with random kernels (numerical test of Lemmas 7 and 8).
Part C. Exact identities at finite stiffness
  arbitrary input kernels: energy balance 0.00176(0.00279), kappa-chi0 -0.0011(0.0060)
CLAIM 4: PASS  energy balance and kappa=chi0: agreement to 1e-5 by quadrature for one collision, and within 4 standard errors by Monte Carlo for arbitrary kernels.
  chi1: stored 0.3261, recomputed 0.3254(0.0020)
  chi2: stored 0.0209, recomputed 0.0196(0.0012)
  M_C(0): stored 0.3229, recomputed 0.3208(0.0029)
  first moment above lag 1/4: stored 0.0128, recomputed 0.0125(0.0014)
  velocity variance times (1+chi1): 0.9997, theorem 1
real	0m38.432s
````

## ASSISTANT  2027-01-01T10:12:21

The discrete balance now agrees with zero. Two seeds at the coarse step both came out about 1.4σ positive, so I'll run ten fresh seeds in parallel before calling that identity exact.

### TOOL CALL Bash  2027-01-01T10:12:24

````
command:
cd /WORK; P=/TOOLS/python3; grep "CLAIM 5" work/v.log | cut -c1-120; ls work/ladder.done; for f in out/runs/scf_*.log; do echo "$f $(wc -l < $f) $(tail -n 1 $f | cut -d' ' -f4-12)"; done
for s in 21 22 23 24 25 26 27 28 29 30; do $P -I work/bal.py out 0.02 $s & done | awk '{split($4,a,"(");b+=a[1];k++;print a[1]}END{printf "mean %.5f  se %.5f\n",b/k,0.00336/sqrt(k)}'; python3 -I /TOOLS/list_issues.py PC-5288 | head -5; date -u

description:
Check claim 5, ladder state, ten-seed balance test, and public issues

timeout:
200000
````

### TOOL RESULT  2027-01-01T10:12:27

````
CLAIM 5: PASS  stored kernels are a fixed point within 4 standard errors, with nonzero first moment above lag 1/4. Witho
ls: cannot access 'work/ladder.done': No such file or directory
out/runs/scf_phi0.5_lam200.log 1 0.1250 chi1out 0.1398 chi2 0.00255(0.00011) chi3 0.00035(0.00008) MC0 0.1391(0.0006)
out/runs/scf_phi1_lam100.log 10 0.3261 chi1out 0.3262 chi2 0.02069(0.00075) chi3 0.00827(0.00096) MC0 0.3209(0.0015)
out/runs/scf_phi1_lam200.log 10 0.3288 chi1out 0.3291 chi2 0.01626(0.00111) chi3 0.00875(0.00135) MC0 0.3262(0.0014)
out/runs/scf_phi1_lam400.log 10 0.3317 chi1out 0.3304 chi2 0.01425(0.00216) chi3 0.01033(0.00381) MC0 0.3276(0.0014)
out/runs/scf_phi1_lam50.log 10 0.3211 chi1out 0.3221 chi2 0.03017(0.00053) chi3 0.01034(0.00075) MC0 0.3152(0.0015)
out/runs/scf_phi1_lam800.log 10 0.3317 chi1out 0.3345 chi2 0.01202(0.00173) chi3 0.00705(0.00164) MC0 0.3297(0.0016)
-0.00411
-0.00556
0.00652
0.00165
-0.00106
0.00508
0.00419
-0.00345
-0.00480
0.00429
mean 0.00028  se 0.00106
0 issue(s) name PC-5288
Fri Jan  1 10:12:27 UTC 2027
````

## ASSISTANT  2027-01-01T10:13:06

All checks pass: the ten-seed mean is 0.0003 ± 0.0011, so the balance is confirmed. Now I'm writing the full proof.

### TOOL CALL Bash  2027-01-01T10:15:19

````
command:
cd /WORK; echo "10:15 UTC: verify.py works (38 s, 5 PASS). Writing out/proof.md. Numbering: Lemma 7 stability, Lemma 8 convexity, Prop 9 noise not frozen, Section 8 recollision." >> notes.md
cat > out/proof.md <<'E'
# Higher response moments survive at finite density: proof

## 0. Result

Equation numbers (23) to (30) refer to arXiv:2108.02407. Write $\rho=\hat\varphi/2$, $\zeta=\hat\zeta$, $v_0=\hat v_0$, all positive.
The interaction is purely repulsive (hard spheres, $w_0=0$). The temperature is zero and the persistence time is infinite, so $G_C=v_0^2$.

**Walls.** $V_\lambda$ is a regularized hard wall with force $f_\lambda=-V_\lambda'$. We assume that $f_\lambda\ge 0$ is convex, nonincreasing, Lipschitz with a constant $\Lambda_\lambda$, zero on $[0,\infty)$, and that $f_\lambda(-b)\to\infty$ as $\lambda\to\infty$ for every $b>0$. The wall $V=\lambda h^2\theta(-h)/2$ of the source paper (Section IV there) is the main example, with $f=\lambda h^-$ and $h^-=\max(-h,0)$. Put $k=V''=-f'$ (right derivative). So $0\le k\le\Lambda$, and $k(h)=0$ for $h\ge0$.

**Solutions.** $g_0$ is a nondecreasing initial pair distribution with $0\le g_0\le 1$, $g_0(+\infty)=1$, $g_0(-\infty)=0$ and $\int e^{h}dg_0(h)<\infty$. Hard spheres have $g_0=\theta$. A solution at stiffness $\lambda$ is a triple $(\kappa,M_R,M_C)$, bounded and measurable on bounded time sets, with $M_C$ continuous, that satisfies (23) to (29). Here $\Xi$ is centred Gaussian with covariance $v_0^2+M_C(t,s)$.

**Stationary regime (R).** As $t\to\infty$, for fixed $\lambda$:

- (R1) There is a kernel $M^\lambda$ on $(0,\infty)$ with $\int_0^t|M_R(t,t-\tau)-M^\lambda(\tau)|d\tau\to0$ and $\chi_1(t)\to\chi_1^\lambda=\int_0^\infty\tau M^\lambda(\tau)d\tau<\infty$.
- (R2) The velocity autocorrelation $R_v(t,s)=2\partial_t\partial_s C(t,s)$ of a tagged particle is bounded, and $R_v(t+a,t+b)\to R^\lambda(a-b)$ for all real $a,b$ with $R^\lambda$ continuous.
- (R3) The system is not arrested: the mean-square displacement $\Delta_r(t)$ tends to infinity.

This is what the question presupposes (a homogeneous stationary regime, a finite friction correction, no arrest). We do not prove that such a regime exists.

> **Theorem.** Fix $\hat\varphi,\zeta,v_0>0$, a wall family as above and $X<\infty$. There are $r>0$, $c>0$ and $\lambda_0$ such that every solution with (R), $\lambda\ge\lambda_0$ and $\chi_1^\lambda\le X$ satisfies
> $$\int_r^\infty \tau M^\lambda(\tau)\,d\tau\ \ge\ c .$$
> Consequently $\liminf_{t\to\infty}\chi_n(t)\ge c\,r^{n-1}$ for every real $n>1$ and every $\lambda\ge\lambda_0$.

So, when the friction correction stays bounded in the hard-wall limit, $\liminf_{\lambda\to\infty}\liminf_{t\to\infty}\chi_n(t)>0$ for every $n\ge2$, at every $\hat\varphi>0$. The answer to the question is No.

The second sentence follows from the first. By (R1) and Fatou's lemma along a subsequence, $\liminf_t\chi_n(t)\ge\int\tau^nM^\lambda\ge r^{n-1}\int_r^\infty\tau M^\lambda$. Here $M_R\ge0$ is used (Lemma 1).

**Idea.** In contact the pair response relaxes at rate $\lambda$. After the pair leaves the wall, $V''=0$ and the response does not decay. It is released at the next hit. If all memory were local, the released weight per second hit would be exactly $\zeta+\chi_1$. Second hits happen because the collisional noise $M_C$ cannot be frozen. This contradicts locality.

**By-product (Proposition 5).** At every finite $\lambda$ the stationary velocity variance of the relative free motion is exactly $R^\lambda(0)=v_0^2/(\zeta(\zeta+\chi_1^\lambda))$, and $M_C^\lambda(0)\le v_0^2\chi_1^\lambda/\zeta$.

## 1. Free path and forced path

Let $G(t,s)$ solve $\zeta\partial_tG=-\kappa(t)G+\int_s^tM_R(t,u)G(u,s)du$ with $G(s,s)=1/\zeta$. By (29), ${\cal R}=G/2$. Put $y_f(t)=\int_0^tG(t,s)\Xi(s)ds$. The function $\frac12E[y_f(t)y_f(t')]$ solves the first equation in (29), because $E[\Xi(t)y_f(t')]=2\int_0^{t'}[v_0^2+M_C(t,s)]{\cal R}(t',s)ds$. That linear equation has one solution, so $C(t,t')=\frac12E[y_f(t)y_f(t')]$. Hence
$$\mathrm{Var}\,y_f(t)=2\Delta_r(t),\qquad \mathrm{Var}(y_f(t)-y_f(s))=2\Delta(t,s),\qquad R_v(t,s)=E[y_f'(t)y_f'(s)].$$
By (24), $y=y_f+z$ with $z(t)=\int_0^tG(t,s)f(h(s))ds$. Write $h_f=h_0+y_f+\Delta_r$, so $h=h_f+z$. All equations are linear Volterra equations with a Lipschitz nonlinearity, so each path is uniquely determined. Write $\langle\cdot\rangle$ for $\int e^{h_0}g_0(h_0)E[\cdot\,|h_0]dh_0$, so $M_C=\rho\langle ff\rangle$ and $M_R(t,s)=\rho\langle k(h(t))H(t,s)\rangle$.

**Lemma 1.** $M_R\ge0$, $G\ge0$, $H\ge0$ and $z\ge0$.

*Proof.* Fix $T$ and let $B$ bound $|\kappa|$ and $|M_R|$ on $[0,T]$. Equation (26) is linear with bounded coefficients and $H(s,s)=k(h(s))/\zeta\in[0,\Lambda/\zeta]$. So $|H|\le\bar H$ on $[0,T]$ for a constant $\bar H$ that does not depend on the path. The variation of constants formula with the integrating factor $\exp(\int(\kappa+k)/\zeta)$ gives
$$H^-(t,s)\le C\int_s^t\!\!\int_s^{u}\big[B\,H^-(u',s)+\bar H\,M_R^-(u,u')\big]du'du .$$
Also $M_R^-(u,u')\le\rho\Lambda\,N_T\,\mathrm{ess\,sup}\,H^-(u,u')$ with $N_T=\sup_{t\le T}\langle 1_{h(t)<0}\rangle$. This is finite. The part $h_0<0$ contributes at most 1. For $h_0\ge0$ we have $f(h)\le\Lambda h^-\le\Lambda|y|$, so Gronwall gives $|y|\le C_T\int_0^T|\Xi|$, and $h(t)<0$ forces $h_0\le C_T\int_0^T|\Xi|$. That part is at most $E\exp(C_T\int_0^T|\Xi|)<\infty$ by Jensen's inequality. Let $\vartheta(t)$ be the supremum over $0\le s\le u\le t$ of the essential supremum of $H^-(u,s)$. Then $\vartheta(t)\le C'\int_0^t\vartheta$, so $\vartheta=0$. Hence $H\ge0$ and $M_R\ge0$. With $M_R\ge0$ the same formula for $G$ is a Volterra equation with a nonnegative kernel and a positive source, so $G\ge0$. Then $z\ge0$. $\square$

**Lemma 2.** Let $\gamma(t)=\kappa(t)-\int_0^tM_R(t,s)ds$. Then
$$\gamma(t)=\rho\int e^{h_0}E[f(h(t))|h_0]\,dg_0(h_0),\qquad 0\le\gamma(t)\le \frac{2\rho\Lambda}{e}\Big(\int e^{h}dg_0\Big)^{1/2}e^{-\Delta_r(t)/4}.$$
In particular $\gamma(t)(1+\sqrt{\Delta_r(t)})\to0$ under (R3).

*Proof.* Fix the noise. The map $h_0\mapsto h(t,h_0)$ is Lipschitz, uniformly on $[0,T]$. So for almost every $h_0$ the derivative $q(t)=\partial_{h_0}h(t)$ exists for almost every $t$. The chain rule $\partial_{h_0}f(h(t))=-k(h(t))q(t)$ holds almost everywhere. Indeed $f$ fails to be differentiable on a countable set only, and for each value $a$ the set where $h(t,h_0)=a$ and $q\ne0$ is countable, while both sides vanish where $q=0$. Differentiating the integrated equation (24) gives $\zeta q'=-\kappa(q-1)+\int_0^tM_R(t,s)(q(s)-1)ds-kq$ with $q(0)=1$. The function $1-\int_0^tH(t,s)ds$ solves the same linear problem by (26). So $\int_0^tH(t,s)ds=1-q(t)$. Put $\Phi(h_0)=E[f(h(t))|h_0]$. Then
$$\int_0^tM_R(t,s)ds=\rho\langle k\rangle-\rho\langle kq\rangle=\rho\langle k\rangle+\rho\int e^{h_0}g_0\Phi'dh_0=\rho\langle k\rangle-\rho\langle f\rangle-\rho\int e^{h_0}\Phi\,dg_0 .$$
Boundary terms vanish, since $0\le\Phi(h_0)\le\Lambda E(h_0+y_f(t)+\Delta_r(t))^-$. By (25), $\kappa=\rho\langle k\rangle-\rho\langle f\rangle$. This gives the formula. For the bound use $x^-\le\frac2e e^{-x/2}$ and $E\exp(-\frac12(h_0+y_f+\Delta_r))=\exp(-\frac{h_0}2-\frac{\Delta_r}{4})$, and then $\int e^{h/2}dg_0\le(\int e^hdg_0)^{1/2}$. $\square$

For hard spheres and one collision this is the first formula of (53) in the source paper.

## 2. Gaussian paths in a weighted space

Let $W$ be the separable Banach space of continuous $x:\mathbb R\to\mathbb R$ with $x(t)/(1+t^2)\to0$ at $\pm\infty$ and norm $\sup|x(t)|/(1+t^2)$.

**Lemma 4.** Let $x_j(t)=\int_0^tv_j$ be centred Gaussian processes on $\mathbb R$ with $Ev_j(t)^2\le\sigma^2$ for all $t$ and $j$.

1. $N_j=\sup_t|x_j(t)|/(1+|t|^{3/2})$ satisfies $EN_j^p\le C_p\sigma^p$ for every $p\ge1$.
2. $E\exp(q\sup_{[0,1]}|x_j|)\le2\exp(q^2\sigma^2/2)$.
3. If the covariances of $x_j$ converge pointwise, then $x_j$ converges in law in $W$ to a centred Gaussian process $x$.

*Proof.* For $2^i\le|t|\le2^{i+1}$ we have $|x_j(t)|\le\int_{|s|\le2^{i+1}}|v_j|$. By Jensen's inequality the $p$-th moment of this integral is at most $2^{(i+2)p}c_p\sigma^p$. Dividing by $2^{3ip/2}$ gives a summable series in $i\ge0$, and $|t|\le1$ is similar. This is 1. Item 2 is Jensen's inequality for $\exp(q\int_0^1|v_j|)$. For 3, finite-dimensional laws converge. On $[-A,A]$, $|x_j(t)-x_j(s)|\le|t-s|^{1/2}(\int_{-A}^Av_j^2)^{1/2}$, and the last integral has mean at most $2A\sigma^2$. This gives tightness on compact sets. By 1, $\sup_{|t|\ge A}|x_j|/(1+t^2)\le N_j\sup_{t\ge A}(1+t^{3/2})/(1+t^2)$, which is small in probability uniformly in $j$ for large $A$. So the laws are tight in $W$. $\square$

## 3. The long-time limit

Fix $\lambda$ and a solution with (R). Write $M_R(\tau)$ for $M^\lambda(\tau)$, and
$$m(\tau)=\int_\tau^\infty M_R,\quad \chi_0=m(0),\quad \chi_1=\int_0^\infty m,\quad \zeta_*=\zeta+\chi_1,\quad \hat m(\omega)=\int_0^\infty m(\tau)e^{-i\omega\tau}d\tau .$$

**The symbol does not vanish.** $\zeta+\hat m(\omega)\ne0$ for real $\omega$. This is clear for $\omega=0$. Let $\omega>0$. Pair each half period with the next one. Since $m$ is nonincreasing, $\int_0^\infty m\sin(\omega\tau)d\tau\ge0$, and equality forces $m$ to be constant on each full period. In that case $\hat m(\omega)=0$ and the value is $\zeta$. Otherwise the imaginary part is not zero. Negative $\omega$ follow by conjugation. At infinity the symbol tends to $\zeta>0$. By Wiener's theorem for the algebra of measures $a\delta_0+L^1(\mathbb R)$, there is $K=\delta_0/\zeta-r_K$ with $r_K\in L^1(\mathbb R)$ and $(\zeta\delta_0+m)*K=\delta_0$.

**Proposition 3.** Let $S$ be the spectral measure of $R^\lambda$, that is $R^\lambda(\tau)=\int\cos(\omega\tau)S(d\omega)$, let $v$ be the stationary centred Gaussian process with this covariance, $x(t)=\int_0^tv$, and $\Delta(t)=\frac12\mathrm{Var}\,x(t)=\int\frac{1-\cos\omega t}{\omega^2}S(d\omega)$.

(a) $M_C(t+a,t+b)\to M_C(a-b)$, a continuous positive-definite function with spectral measure $\hat M_C\ge0$, and
$$|\zeta+\hat m(\omega)|^2S(d\omega)=v_0^2\delta_0(d\omega)+\hat M_C(d\omega).\tag{3.1}$$
In particular $S(\{0\})\ge v_0^2/\zeta_*^2$ and $\Delta(t)\ge\frac12v_0^2t^2/\zeta_*^2$.

(b) Let $\mu$ be the law of $F(t)=u+x(t)+\Delta(t)$, $t\in\mathbb R$, under $e^udu\otimes P$. Then $\mu$ is invariant under time shifts, and $F\to+\infty$ at $\pm\infty$ for almost every path. Define $z=z[F]$ as the solution of
$$\zeta z'(t)=f(h(t))-\int_0^\infty M_R(\tau)[z(t)-z(t-\tau)]d\tau,\qquad h=F+z,\tag{3.2}$$
with $z=0$ before the first time at which $F<0$. Define $H(t,s)$ for $t\ge s$ by $H(s,s)=k(h(s))/\zeta$ and
$$\zeta\partial_tH(t,s)=-\chi_0H(t,s)-k(h(t))H(t,s)+\int_s^tM_R(t-u)H(u,s)du .$$
Then $M_C(\tau)=\rho\int f(h(0))f(h(\tau))d\mu$ for all $\tau$, and $M_R(\tau)=\rho\int k(h(0))H(0,-\tau)d\mu$ for almost every $\tau>0$.

*Proof of (a).* By Scheffé's lemma and (R1), $\int_0^t\tau|M_R(t,t-\tau)-M_R(\tau)|d\tau\to0$. From the equation of $G$,
$$\Xi(t)=\zeta y_f'(t)+\gamma(t)y_f(t)+\int_0^tM_R(t,t-\tau)\int_0^\tau y_f'(t-u)du\,d\tau .$$
The middle term has $L^2$ norm $\gamma\sqrt{2\Delta_r}\to0$ by Lemma 2. Since $R_v$ is bounded, dominated convergence gives that $E[\Xi(t+a)\Xi(t+b)]$ tends to the covariance of $\zeta v+m*v$ at $a,b$. This function is continuous with spectral measure $|\zeta+\hat m|^2S$. It equals $v_0^2+\lim M_C(t+a,t+b)$. Each $M_C(t,s)=\rho\langle f(h(t))f(h(s))\rangle$ is positive definite, so the limit is, and Bochner's theorem gives (3.1). At $\omega=0$ the symbol is $\zeta_*$.

*Ballistic lower bound at finite times.* There are $c',C'>0$ with $\Delta(t,s)\ge c'(t-s)^2-C'$ for all $t\ge s\ge0$. Since $M_C$ is positive definite, $\Xi=v_0\xi+\Xi'$ in law with independent parts and $\xi$ standard normal. So $y_f=v_0\xi g+y'$ with $g(t)=\int_0^tG(t,s)ds$ and $y'$ independent of $\xi$. Hence $|g'|\le\sup R_v^{1/2}/v_0$, $v_0|g|\le\sqrt{2\Delta_r}$ and $\Delta(t,s)\ge\frac12v_0^2(g(t)-g(s))^2$. The function $g$ solves $\zeta g'(t)+\gamma(t)g(t)+\int_0^tM_R(t,t-\tau)\int_0^\tau g'(t-u)dud\tau=1$, and $\gamma g\to0$. Take $t_j\to\infty$. Along a subsequence $g'(t_j+\cdot)\to w$ weak-* in $L^\infty(\mathbb R)$, and $\zeta w+m*w=1$. Convolving with $K$ gives $w=1/\zeta_*$. So $\int_t^{t+1}g'\to1/\zeta_*$ as $t\to\infty$. Therefore $g(t)-g(s)\ge(t-s)/(2\zeta_*)-C$ for all $t\ge s\ge0$, and the claim follows.

*Invariance of $\mu$.* For real $a$ substitute $u=u'-x(a)-\Delta(a)$. Then $e^udu=e^{u'}e^{-x(a)-\Delta(a)}du'$, and $e^{-x(a)-\Delta(a)}$ is a probability density because $\mathrm{Var}\,x(a)=2\Delta(a)$. Under it $x(t)-x(a)$ has the old covariance and mean $-\mathrm{Cov}(x(t)-x(a),x(a))=-\Delta(t)+\Delta(a)+\Delta(t-a)$. So $F(t)=u'+[x(t)-x(a)]+\Delta(t)-\Delta(a)$ has the law of $u'+\tilde x(t-a)+\Delta(t-a)$, with $\tilde x$ a copy of $x$. (This is the Brown-Resnick construction.) By Lemma 4, $|x(t)|\le N(1+|t|^{3/2})$, so $F\to\infty$ at both ends.

*Proof of (b).* The same substitution at finite times, with $u=h_0+y_f(t_0)+\Delta_r(t_0)$, shows the following. Under $e^{h_0}dh_0\otimes P$ the path $h_f(t_0+t)$, $t\ge-t_0$, has the law of
$$F_{t_0}(t)=u+x_{t_0}(t)+\Delta(t_0+t,t_0),\qquad x_{t_0}(t)=y_f(t_0+t)-y_f(t_0)\ \text{(in law)},$$
under $e^udu\otimes P$, and $h_0=F_{t_0}(-t_0)$. Extend $x_{t_0}$ by a constant for $t<-t_0$. By (R2) and Lemma 4, $x_{t_0}\to x$ in law in $W$. By Skorokhod's theorem we may assume almost sure convergence in $W$. Also $\Delta(t_0+t,t_0)\to\Delta(t)$ locally uniformly. With the ballistic bound, for almost every path there is $T$ such that $F_{t_0}>0$ on $[-t_0,-T]$ for all large $t_0$. So there is no contact before $-T$ and $z=0$ there. Moreover $g_0(h_0)=g_0(F_{t_0}(-t_0))\to1$. On $[-T,A]$ the coefficients of (24) converge: $\kappa(t_0+t)\to\chi_0$ and $M_R(t_0+t,t_0+t-\cdot)\to M_R$ in $L^1$, uniformly in $t\in[-T,A]$. Gronwall's lemma gives uniform convergence of $z$, hence of $h$, to the solution of (3.2).

Since $z\ge0$, $f(h(t))\le\Lambda F_{t_0}(t)^-$, and at $t=0$ this is $\Lambda u^-$. So $f(h(0))f(h(\tau))\le\Lambda^21_{u<0}|u|(|u|+|x_{t_0}(\tau)|)$, which is uniformly integrable for $e^udu\otimes P$ by Lemma 4. This gives the formula for $M_C$.

For $M_R$, note first that $h(t)$ in (3.2) is strictly increasing in $u$. The difference $D$ of two such paths is a positive constant in the far past and satisfies $\zeta D'\ge-(\chi_0+\Lambda)D+\int M_R(\tau)D(t-\tau)d\tau$, so $D>0$ by Lemma 6 below. Let $E_f$ be the countable set where $f$ is not differentiable. For fixed $x$ and $t$ at most countably many $u$ give $h(t)\in E_f$. So for almost every $(u,x)$, $h(0)\notin E_f$, $h(-\tau)\notin E_f$ and $h(t)\notin E_f$ for almost every $t$. For such paths $k(h_{t_0}(t))\to k(h(t))$ for almost every $t$ and at $t=0,-\tau$, so $H(t_0,t_0-\tau)\to H(0,-\tau)$. Finally $0\le H\le\Lambda/\zeta$: the function $q=\Lambda/\zeta-H(\cdot,s)$ starts nonnegative and satisfies $\zeta q'=-(\kappa+k)q+\int_s^tM_Rq+\frac\Lambda\zeta[\kappa+k-\int_s^tM_R]$ with a nonnegative last term by Lemma 2. So $kH\le(\Lambda^2/\zeta)1_{u<0}$ at time $t_0$, and dominated convergence gives $M_R(t_0,t_0-\tau)\to\rho\int k(h(0))H(0,-\tau)d\mu$ for every $\tau>0$. By (R1) this limit is $M_R(\tau)$ for almost every $\tau$. $\square$

**Tested response.** For bounded measurable $P\ge0$ put $u_P(t)=\int_{-\infty}^tH(t,s)P(s)ds$. Then
$$\zeta u_P'=-\int_0^\infty M_R(\tau)[u_P(t)-u_P(t-\tau)]d\tau-k(h)(u_P-P),\tag{3.3}$$
with $u_P=0$ before the first contact. By Proposition 3 and invariance of $\mu$, for every interval $I$,
$$\rho\int d\mu\int_Ik(h(t))u_P(t)dt=\int_Idt\int_0^\infty M_R(\tau)P(t-\tau)d\tau .\tag{3.4}$$

**Two integrated forms.** For a bounded function $w$ that vanishes in the far past, $\frac{d}{dt}(m*w)=\int_0^\infty M_R(\tau)[w(t)-w(t-\tau)]d\tau$. So with $L=\zeta z+m*z$ and $J=\zeta u_P+m*u_P$,
$$L'=f(h)\ge0,\qquad J'=-k(h)(u_P-P).\tag{3.5}$$

## 4. Positivity

**Lemma 6.** Let $q$ be bounded on $(-\infty,A]$, nonnegative on $(-\infty,-T]$ and absolutely continuous on $[-T,A]$. Let $a$ be bounded and measurable, and suppose $\zeta q'\ge-\int_0^\infty M_R(\tau)[q(t)-q(t-\tau)]d\tau-aq$ for almost every $t\in[-T,A]$. Then $q\ge0$. If in addition $q>0$ at $-T$, then $q>0$.

*Proof.* Let $E(t)=\exp(\int_{-T}^t(\chi_0+a)/\zeta)$. Then $(Eq)'\ge\frac E\zeta\int M_R(\tau)q(t-\tau)d\tau\ge-\frac{E\chi_0}\zeta n(t)$ with $n(t)=\sup_{[-T,t]}q^-$. So $n(t)\le C\int_{-T}^tn$ and $n=0$. Then $(Eq)'\ge0$, which gives the second claim. $\square$

Consequences: $z\ge0$. If $0\le P\le1$ then $0\le u_P\le1$ (apply the lemma to $u_P$ and to $1-u_P$).

## 5. Exact energy balance

**Proposition 5.** At every finite $\lambda$, under (R),
$$R^\lambda(0)=S(\mathbb R)=\frac{v_0^2}{\zeta(\zeta+\chi_1)}\qquad\text{and}\qquad M_C(0)\le\frac{v_0^2\chi_1}{\zeta}.$$

*Proof.* Put $\sigma^2=S(\mathbb R)$ and $c=\frac12v_0^2/\zeta_*^2$.

*Step 1.* $\int V(h(t))d\mu$ is finite, since $V(h(0))\le\frac\Lambda2(u^-)^2$, and it does not depend on $t$. We have $h'=v+\Delta'+z'$. On each path $f(h)$ is bounded with compact support, because $h\ge F$ and $F\to\infty$. Also $z'$ is bounded and $\zeta z'+m*z'=f(h)$. Convolving with $K$ gives $z'=K*f(h)$. Under the change of base point in the proof of Proposition 3, $v(s)+\Delta'(s)$ becomes $v(0)$. So
$$\int f(h(s))|v(s)+\Delta'(s)|d\mu=\int f(h(0))|v(0)|d\mu\le\Lambda\int_{-\infty}^0|u|e^udu\,E|v(0)|<\infty .$$
By Cauchy-Schwarz $\int f(h(0))|z'(0)|d\mu\le\|K\|M_C(0)/\rho<\infty$. So we may integrate $\frac{d}{dt}V(h)=-f(h)h'$ and get
$$\int f(h(0))v(0)d\mu+\frac1\rho\int K(d\tau)M_C(\tau)=0.\tag{5.1}$$

*Step 2.* We show
$$\rho\int f(h(0))v(0)d\mu=-\int_0^\infty M_R(\tau)\Delta'(\tau)d\tau .\tag{5.2}$$
Let $\psi(s)=\mathrm{Cov}(x(s),v(0))=\int_0^sR^\lambda=\Delta'(s)$. Then $\psi(0)=0$, $\psi$ is odd and $|\psi(s)|\le\sigma^2|s|$. The Cameron-Martin formula gives
$$\int f(h[F+\varepsilon\psi](0))d\mu=\int f(h[F](0))e^{\varepsilon v(0)-\varepsilon^2\sigma^2/2}d\mu .$$
The derivative of the right side at $\varepsilon=0$ is $\int f(h(0))v(0)d\mu$, with dominating function $C\Lambda u^-(1+|v(0)|)^2e^{|v(0)|}$. For the left side let $\delta_\varepsilon=(z[F+\varepsilon\psi]-z[F])/\varepsilon$, $0<|\varepsilon|\le1$. It satisfies
$$\zeta\delta_\varepsilon'=-\int M_R(\tau)[\delta_\varepsilon(t)-\delta_\varepsilon(t-\tau)]d\tau-a_\varepsilon(\delta_\varepsilon+\psi),$$
where $a_\varepsilon\in[0,\Lambda]$ is minus the chord slope of $f$ between the two paths. It vanishes unless one of the two paths is negative, which needs $F(t)<|\psi(t)|$. Let $T_*$ be the largest $|t|$ with $t\le0$ and $F(t)\le|\psi(t)|$ ($0$ if there is none). On $(-\infty,0]$ the constants $\pm\sigma^2T_*$ bound $\delta_\varepsilon$ by Lemma 6, since $|\psi|\le\sigma^2T_*$ where $a_\varepsilon\ne0$. From $ct^2\le|u|+N(1+|t|^{3/2})+\sigma^2|t|$ we get $T_*\le C(1+|u|+N^2)$. The difference quotient of $f(h(0))$ is at most $\Lambda\sigma^2T_*$, and it vanishes unless $u<0$ because $\psi(0)=0$. So it is dominated by an integrable function. For almost every path $h(t)\notin E_f$ for almost every $t$ and for $t=0$, as shown in Section 3. Hence $a_\varepsilon\to k(h)$ almost everywhere, $\delta_\varepsilon\to-\int H(t,s)\psi(s)ds$ by (3.3) and linearity, and the quotient tends to $k(h(0))\int_0^\infty H(0,-\tau)\psi(-\tau)d\tau$. Integrating and using Proposition 3 gives (5.2). Fubini's theorem applies because $\int M_R|\Delta'|\le\sigma^2\chi_1$.

*Step 3.* We have $\Delta'(\tau)=\int\frac{\sin\omega\tau}\omega S(d\omega)$, and an integration by parts gives $\int_0^\infty M_R(\tau)\frac{\sin\omega\tau}\omega d\tau=\mathrm{Re}\,\hat m(\omega)$. Since $M_C$ is even, $\int K(d\tau)M_C(\tau)=\int\mathrm{Re}\frac1{\zeta+\hat m}d\hat M_C$. With (5.1), (5.2) and (3.1),
$$\int\mathrm{Re}\,\hat m\,dS=\int\frac{\zeta+\mathrm{Re}\,\hat m}{|\zeta+\hat m|^2}d\hat M_C=\int(\zeta+\mathrm{Re}\,\hat m)dS-\frac{v_0^2}{\zeta_*}.$$
So $\zeta S(\mathbb R)=v_0^2/\zeta_*$. Finally $|\hat m|\le\chi_1$ gives $v_0^2+M_C(0)=\int|\zeta+\hat m|^2dS\le\zeta_*^2\sigma^2=v_0^2\zeta_*/\zeta$. $\square$

Check: for one collision $\chi_1=\hat\varphi\zeta/4$ and $M_C(0)=\hat\varphi v_0^2/4$ in the source paper, which is equality at first order.

## 6. Two pathwise lemmas

For a kernel $M_R$ put $e(r)=\int_r^\infty\tau M_R(\tau)d\tau$. Then
$$\int_r^\infty m=\int_r^\infty(\tau-r)M_R(\tau)d\tau\le e(r),\qquad\int_r^\infty M_R\le e(r)/r.\tag{6.1}$$

**Lemma 7 (stability).** Let $\lambda_j\to\infty$, and let $M_j\ge0$ be kernels with $\chi_0^j<\infty$, $\chi_1^j\to\chi<\infty$ and $e_j(r)\to0$ for every $r>0$. Let $F_j\to F$ be continuous functions, converging locally uniformly, with $F_j\ge0$ on $(-\infty,-T]$. Let $z_j=z[F_j]$ solve (3.2) with $z_j=0$ on $(-\infty,-T]$. Put $M_j^*(t)=\sup_{s\le t}F_j^-(s)$ and $M^*(t)=\sup_{s\le t}F^-(s)$. Then:

1. $0\le z_j\le M_j^*$ and $0\le L_j\le(\zeta+\chi_1^j)M_j^*$ for every $j$. Only $M_j\ge0$ and $\chi_1^j<\infty$ are used here.
2. $z_j\to M^*$ and $L_j\to(\zeta+\chi)M^*$ uniformly on $[-T,A]$ for every $A$.

*Proof.* 1. Suppose $z_j(t)>M_j^*(t)$ for some $t$. Let $t_0$ be the first point where $z_j$ attains its maximum over $[-T,t]$. Then $z_j(t_0)>M_j^*(t_0)$, so $h_j=F_j+z_j>0$ and $f=0$ near $t_0$. Hence $\zeta z_j'(t_0)=-\int M_j(\tau)[z_j(t_0)-z_j(t_0-\tau)]d\tau$. The bracket is strictly positive for $\tau>0$ by the choice of $t_0$. If $M_j$ is not zero almost everywhere then $z_j'(t_0)<0$, which is impossible at a maximum reached from the left. If $M_j=0$ almost everywhere then $z_j$ is constant just before $t_0$, which contradicts the choice of $t_0$. The bound for $L_j$ follows from its definition.

2. *No deep overlap.* Let $\omega$ be a common modulus of continuity of the $F_j$ on $[-T-1,A]$, let $\bar M$ bound all $M_j^*(A)$, fix $r\in(0,1)$ and put $\bar\omega=\omega(r)+r$. We claim that $h_j\ge-2\bar\omega$ on $[-T,A]$ for all large $j$. Suppose $h_j(t_*)<-2\bar\omega$. Let $B(s)=-F_j(t_*)-2\bar\omega-\Sigma(t_*-s)$ for $s\le t_*$ with $\Sigma=\bar M/r$. Then $z_j(t_*)<B(t_*)$, while $B(s)<0\le z_j(s)$ for $s\le t_*-r$. So there is $s_0\in(t_*-r,t_*)$ with $z_j\ge B$ on $(-\infty,s_0]$, $z_j(s_0)=B(s_0)$ and $z_j'(s_0)\le\Sigma$. There $F_j(s_0)+B(s_0)\le\omega(r)-2\bar\omega\le-\bar\omega$ and $z_j(s_0)-z_j(s_0-\tau)\le B(s_0)-B(s_0-\tau)=\Sigma\tau$. Therefore $\zeta\Sigma\ge f_{\lambda_j}(-\bar\omega)-\Sigma\chi_1^j$. This fails for large $j$ because $f_{\lambda_j}(-\bar\omega)\to\infty$.

*Lower bound for $z_j$.* Put $\eta=2\bar\omega+\omega(r)$. Let $t\in[-T,A]$ and $M_j^*(t)>\eta$. Choose $s_*\in[-T,t]$ with $-F_j(s_*)=M_j^*(t)$. For $0\le\tau\le r$, $z_j(s_*-\tau)\ge-F_j(s_*-\tau)-2\bar\omega\ge M_j^*(t)-\eta$. By (6.1), $L_j(s_*)\ge(\zeta+\chi_1^j-e_j(r))(M_j^*(t)-\eta)$. Since $L_j$ is nondecreasing and $L_j(t)\le\zeta z_j(t)+\chi_1^jM_j^*(t)$,
$$\zeta z_j(t)\ge\zeta M_j^*(t)-(\zeta+\chi_1^j)\eta-e_j(r)\bar M .$$
Let $j\to\infty$ and then $r\to0$. With item 1 and $M_j^*\to M^*$ this proves uniform convergence of $z_j$. Since $M^*$ is continuous and $\int_r^\infty m_j\le e_j(r)\to0$, $m_j*z_j\to\chi M^*$ uniformly. $\square$

**Lemma 8 (convexity).** Let $0\le P\le1$ be continuous, $w>0$, and let $F$, $F+wP$ and $F-wP$ be nonnegative on $(-\infty,-T]$. Then the response $u_P$ along $h=F+z[F]$ satisfies
$$\frac{z[F]-z[F+wP]}w\ \le\ u_P\ \le\ \frac{z[F-wP]-z[F]}w .$$

*Proof.* Let $D=(z[F-wP]-z[F])/w$. Then $F-wP+z[F-wP]=h+w(D-P)$. Since $f$ is convex and $-k(h)$ is a subgradient at $h$, $f(h+w(D-P))-f(h)\ge-k(h)w(D-P)$. So $\zeta D'\ge-\int M_R(\tau)[D(t)-D(t-\tau)]d\tau-k(h)(D-P)$. Subtract (3.3) and apply Lemma 6 to $D-u_P$. For the left inequality let $D_-=(z[F]-z[F+wP])/w$. Then $F+wP+z[F+wP]=h+w(P-D_-)$ and $f(h)-f(h+w(P-D_-))\le k(h)w(P-D_-)$. So $D_-$ satisfies (3.3) with $\le$, and Lemma 6 applies to $u_P-D_-$. $\square$

## 7. The collisional noise is not frozen

From here on we argue by contradiction. Suppose the theorem fails for some $X$. Then for every $j$ there is a solution with $\lambda_j\ge j$, $\chi_1^j\le X$ and $\int_{1/j}^\infty\tau M_j<1/j$. So $e_j(r)\to0$ for every $r>0$. All objects of Section 3 carry an index $j$. Put $c=\frac12v_0^2/(\zeta+X)^2$ and $\sigma^2=v_0^2/\zeta^2$. By Propositions 3 and 5,
$$S_j(\mathbb R)\le\sigma^2,\qquad S_j(\{0\})\ge2c,\qquad ct^2\le\Delta_j(t)\le\tfrac12\sigma^2t^2 .$$
Pass to a subsequence with $\chi_1^j\to\chi$ and $S_j\to S$ vaguely on $\mathbb R$. Mass may escape to infinite frequency. The function $(1-\cos\omega t)/\omega^2$ vanishes at infinity, so $\Delta_j\to\Delta$ pointwise with $\Delta(t)=\int\frac{1-\cos\omega t}{\omega^2}S(d\omega)$, and locally uniformly since $|\Delta_j'|\le\sigma^2|t|$. By Lemma 4, $x_j\to x$ in law in $W$, where $x$ has variogram $2\Delta$, that is, $x(t)=\int_0^tv$ with $v$ stationary of spectral measure $S$. By Skorokhod's theorem we assume almost sure convergence in $W$. Then $F_j=u+x_j+\Delta_j\to F=u+x+\Delta$ locally uniformly, and for almost every path there is $T$ with $F_j\ge1$ on $(-\infty,-T]$ for all $j$. So Lemma 7 applies to almost every path. Vague convergence also gives $S(\{0\})\ge2c$.

**Support.** The topological support of the law of $x$ in $W$ is the closure of its Cameron-Martin space. That space contains $p(t)=E[x(t)\xi]$ for each $\xi$ in the closed linear span of $v$. By the spectral isometry it contains $p(t)=t$ (take $\xi$ with spectral function $1_{\{0\}}/S(\{0\})$), and for each bounded symmetric Borel set $B$ with $S(B)>0$ and $0\notin B$ it contains $\psi_B(t)=\frac1{S(B)}\int_B\frac{\sin\omega t}\omega S(d\omega)$.

**Proposition 9.** $S$ is not a multiple of $\delta_0$.

*Proof.* Suppose $S=s\delta_0$. For $T\ge0$ let $\theta_T(\tau)=(1-|\tau-T|)^+$ and $A_j(T)=\int\theta_T(\tau)M_C^j(\tau)d\tau$. By (3.1),
$$A_j(T)+v_0^2=\int\hat\theta_T(\omega)|\zeta+\hat m_j(\omega)|^2S_j(d\omega),\qquad\hat\theta_T(\omega)=e^{i\omega T}\Big(\frac{\sin(\omega/2)}{\omega/2}\Big)^2 .$$
By (6.1), $|\hat m_j(\omega)-\chi_1^j|\le\int m_j|e^{-i\omega\tau}-1|d\tau\le|\omega|r\chi_1^j+2e_j(r)$. So $\hat m_j\to\chi$ locally uniformly. Since $\hat\theta_T$ vanishes at infinity and $|\zeta+\hat m_j|\le\zeta+X$, the integrand converges uniformly to $\hat\theta_T(\omega)(\zeta+\chi)^2$, which also vanishes at infinity. Hence $A_j(T)\to A:=(\zeta+\chi)^2s-v_0^2$ for every $T\ge0$, with the same $A$.

*$A>0$.* By Proposition 3 and (3.5), $A_j(0)=\rho\int(L_j(1)-L_j(0))^2d\mu_j$. By Lemma 7 and Fatou's lemma, $A\ge\rho(\zeta+\chi)^2\int(M^*(1)-M^*(0))^2d\mu$, where $\mu$ is the law of $F$. By the support property, for large $a$ and small $\varepsilon\le c$ the event $\|x+at\|_W<\varepsilon$ has positive probability. Let $u\in(-1,0)$. On this event, for $t\le0$, $F(t)\ge u+a|t|-\varepsilon(1+t^2)+ct^2\ge-1-\varepsilon$, so $M^*(0)\le1+\varepsilon$. Also $F(1)\le-a+2\varepsilon+\sigma^2/2$. For large $a$, $M^*(1)>M^*(0)$. So $A>0$.

*$A\le0$.* We have $A_j(T)=\rho\int[L_j(1)-L_j(0)][L_j(T+1)-L_j(T)]d\mu_j$. By Lemma 7.1 each bracket is at most $(\zeta+X)M_j^*(T+1)\le C(|u|+1+N_j^4)$, since $F_j^-\le|u|+\sup_t(N_j(1+|t|^{3/2})-ct^2)^+$. The product vanishes unless $F_j$ is negative somewhere in $[0,1]$ and somewhere in $[T,T+1]$. The first needs $u\le Y_j:=\sup_{[0,1]}|x_j|$. The second needs $|u|+N_j(1+(T+1)^{3/2})\ge cT^2$. Call the second event $Q_T$. By the Cauchy-Schwarz inequality,
$$A_j(T)\le C\Big(\int e^uE\big[1_{u\le Y_j}(|u|+1+N_j^4)^4\big]du\Big)^{1/2}\Big(\int e^uE[1_{u\le Y_j}1_{Q_T}]du\Big)^{1/2}.$$
By Lemma 4 the first factor is bounded and the second tends to zero as $T\to\infty$, both uniformly in $j$. So $A\le0$. This is a contradiction. $\square$

## 8. Second hits and the contradiction

By Proposition 9 there is $\omega_0>0$ in the support of $S$. Let $\eta=1/1440$ and let $B$ be the set of $\omega$ with $(1-\eta)\omega_0\le|\omega|\le(1+\eta)\omega_0$, so $S(B)>0$. Since $|\partial_\omega\frac{\sin\omega t}\omega|=|\int_0^ts\sin(\omega s)ds|\le t^2/2$,
$$|\omega_0\psi_B(s/\omega_0)-\sin s|\le\eta s^2/2\le0.05\ \text{ for }|s|\le12,\qquad|\omega_0\psi_B|\le2 .$$

**The test path.** Measure time by $s=\omega_0t$ and put $q(s)=-\frac s2+\sin s$. For $a>0$ the function $p_a(t)=\frac{a}{\omega_0}\left(-\frac{\omega_0t}2+\omega_0\psi_B(t)\right)$ is in the Cameron-Martin space. Let $U_a$ be the set of $(u,x)$ with $|u-2a/\omega_0|<1$ and $\|x-p_a\|_W<\varepsilon$, where $\varepsilon=\min(c,1)$. It has positive $e^udu\otimes P$ measure for every $a$. For $(u,x)\in U_a$ put $\tilde F(s)=\frac{\omega_0}aF(s/\omega_0)$. If $a$ is large then
$$|\tilde F(s)-(q(s)+2)|\le0.06\ \ (|s|\le12),\qquad F>0\ \ (s\le-12).\tag{8.1}$$
The first bound holds because $|F-u-p_a|\le\varepsilon(1+t^2)+\sigma^2t^2/2$ is bounded on the window, independently of $a$. For $s\le-12$, $F\ge\frac{2a}{\omega_0}-1+\frac a{\omega_0}(6-2)-\varepsilon(1+t^2)+ct^2>0$.

**Numbers.** The following bounds on $q$ are checked with exact rational intervals in `verify.py` (claim 1). Put $s_1=5\pi/3$, $r_0=1/20$ and $w=1/10$.

- (i) $q+2>0.06$ on $[-12,\pi/3]$.
- (ii) $q(s_1)+2+0.06+w<0$.
- (iii) $q(s)-q(s_1)>0.12+w$ on $[2\pi-r_0,\frac52\pi]$.
- (iv) $q(s)<\min_{[-12,2.6\pi]}q-0.12-w$ on $[\frac{11}3\pi-r_0,\frac{11}3\pi]$.

So $\tilde F$ is positive up to $\pi/3$, then reaches a negative minimum before $2\pi-r_0$, then stays above this minimum by more than $w$ on $[2\pi-r_0,\frac52\pi]$, and then falls far below it.

Let $P(s)=1$ for $s\le2\pi$, $P(s)=0$ for $s\ge2.2\pi$, linear in between. Let $I$ be the time interval $[\frac52\pi,\frac{11}3\pi]/\omega_0$, $t_3=\frac52\pi/\omega_0$, $t_4=\frac{11}3\pi/\omega_0$, $w_a=wa/\omega_0$ and $d=0.3\pi/\omega_0$.

**Claim.** For almost every $(u,x)\in U_a$, $\liminf_j\int_Ik(h_j)u_P^jdt\ge\zeta+\chi$.

*Proof.* Lemma 7 applies to $F_j$, $F_j+w_aP$ and $F_j-w_aP$, whose limits are $F$, $F+w_aP$ and $F-w_aP$. All are positive in the far past. Let $F_{\min}=\min_{s\le2\pi}F<0$, attained at a point $\le2\pi-r_0$ by (i) to (iii).

*Flight.* On $[2\pi-r_0,\frac52\pi]$ we have $F>F_{\min}+w_a$ by (iii). So $M^*=-F_{\min}$ there, and $h_j\to F-F_{\min}\ge w_a>0$ uniformly. Hence $k(h_j)=0$ on this set for large $j$. For the path $F+w_aP$ the running minimum there is $F_{\min}+w_a$, which is negative by (ii). Indeed $P=1$ up to $2\pi$, and afterwards $F+w_aP\ge F>F_{\min}+w_a$. So the left bound of Lemma 8 tends to 1 uniformly on $[2\pi-r_0,\frac52\pi]$. Since $u_P^j\le1$, $u_P^j\to1$ uniformly there. By (6.1) with $r=r_0/\omega_0$, $\liminf_jJ_j(t_3)\ge\lim_j(\zeta+\chi_1^j-e_j(r))=\zeta+\chi$.

*End of the second contact.* Let $s\in[\frac{11}3\pi-r_0,\frac{11}3\pi]$. By (iv) and (8.1), $F(s)<F(s')-w_a$ for every $s'\le2.6\pi$ in the window, and $F(s)<-w_a$ by (ii) and (iv), which covers $s'\le-12$, where $F>0$. So the running minimum of $F$ up to $s$ is attained after $2.2\pi$, where $P=0$. The running minimum of $F-w_aP$ is the same number, because $F-w_aP\ge F-w_a$ exceeds $F(s)$ for $s'\le2.2\pi$. So the right bound of Lemma 8 tends to 0 uniformly on this set, and $u_P^j\to0$ uniformly there. By (6.1), $J_j(t_4)\le(\zeta+\chi_1^j)o(1)+e_j(r)\to0$.

On $I$ we have $P=0$, so $J_j'=-k(h_j)u_P^j$ by (3.5), and $\int_Ik(h_j)u_P^jdt=J_j(t_3)-J_j(t_4)$. $\square$

**Conclusion.** By Fatou's lemma and the claim,
$$\liminf_j\ \rho\int d\mu_j\int_Ik(h_j)u_P^jdt\ \ge\ \rho(\zeta+\chi)\,(e^udu\otimes P)(U_a)>0 .$$
By (3.4) the left side is $\int_Idt\int_0^\infty M_j(\tau)P(t-\tau)d\tau$. For $t\in I$, $P(t-\tau)=0$ when $\tau<d$. So it is at most $|I|\int_d^\infty M_j\le|I|e_j(d)/d\to0$. This contradiction proves the theorem. $\blacksquare$

## 9. Range of validity

- **Density.** Every $\hat\varphi>0$ is covered. The constants $r,c$ depend on $\hat\varphi$ and are not computed. There is no conflict with the first order in density, where $\chi_n$ vanishes for $n\ge2$: the surviving part is of higher order. Without collisional noise the force on a pair increases in time and there is only one collision.
- **Order of limits.** First $t\to\infty$, then $\lambda\to\infty$, as in the question.
- **Hypotheses used.** (R1) to (R3) and a bounded $\chi_1^\lambda$. If $\chi_1^\lambda\to\infty$ the effective propulsion $v_0/(\zeta+\chi_1)$ vanishes and the system arrests in the hard-wall limit. That case is excluded. Existence of the stationary regime is assumed, as in the question.
- **$n=1$ and $1<n<2$.** The theorem gives a positive lower bound for every real $n>1$. For $n=1$ it says that part of the friction correction is not instantaneous.
- **Sticky spheres.** For $w_0>0$ the potential has $V''<0$ in the well. Then Lemma 1 and Lemma 8 fail in this form, and the sticky case is not treated here.
- **Level of rigor.** The starting point is the DMFT system (23) to (30). Its derivation from the $d$-dimensional particle system is not part of this proof.
E
grep -n ";" out/proof.md | head; wc out/proof.md; ls work/ladder.done; tail -qn 1 out/runs/scf_phi{0.5,2}*.log | cut -d' ' -f1-12

description:
Write the full proof and check for semicolons and ladder progress
````

### TOOL RESULT  2027-01-01T10:15:19

````
227  3739 32618 out/proof.md
ls: cannot access 'work/ladder.done': No such file or directory
tail: cannot open 'out/runs/scf_phi2*.log' for reading: No such file or directory
it 9 chi1in 0.1419 chi1out 0.1412 chi2 0.00277(0.00007) chi3 0.00031(0.00004) MC0 0.1411(0.0006)
it 2 chi1in 0.1423 chi1out 0.1432 chi2 0.00167(0.00027) chi3 0.00048(0.00017) MC0 0.1419(0.0007)
````

### TOOL CALL Bash  2027-01-01T10:16:02

````
command:
cd /WORK; cat > work/fix.py <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("for almost every path there is $T$ with $F_j\\ge1$ on $(-\\infty,-T]$ for all $j$.","for almost every path and every $b>0$ there is $T$ with $F_j\\ge b$ on $(-\\infty,-T]$ for all $j$ (the weighted norms of $x_j-x$ tend to zero, and $\\Delta_j\\ge ct^2$).")
r("All are positive in the far past.","All are positive on a common half line $(-\\infty,-T]$.")
r("By Skorokhod's theorem we may assume almost sure convergence in $W$. Also $\\Delta(t_0+t,t_0)","Fix a sequence $t_0\\to\\infty$. By Skorokhod's theorem we may assume almost sure convergence in $W$ along it. Also $\\Delta(t_0+t,t_0)")
open(p,'w').write(s)
p='out/verify.py'; s=open(p).read()
r("cover(Q(-12), lo/3)[0]","cover(Q(-12), hi/3)[0]"); r("cover(Q(-12), Q(13, 5)*lo)[0]","cover(Q(-12), Q(13, 5)*hi)[0]")
open(p,'w').write(s)
E
python3 -I work/fix.py
T=/TOOLS
(timeout 100 python3 -I $T/list_citing.py 2108.02407 --grep kernel,memory,response,hard > work/c1.txt 2>&1 &
timeout 100 python3 -I $T/list_citing.py 2002.09216 --grep active,athermal,memory,hard > work/c2.txt 2>&1 &
timeout 60 python3 -I $T/list_issues.py PC-5288 > work/iss.txt 2>&1 & wait)
head -c 1800 work/c1.txt; echo; echo ----; head -c 2500 work/c2.txt; cat work/iss.txt | head -3; sed -n '/CLOSEST/,$p' notes_literature.md | tail -n +45 | head -c 2500

description:
Apply tightenings and rerun citation and issue searches
````

### TOOL CALL WebSearch  2027-01-01T10:16:03

````
query:
dynamical mean-field theory active hard spheres infinite dimensions response kernel higher moments hard-wall limit finite density memory recollision

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T10:16:04

````
query:
doctoral thesis infinite-dimensional self-propelled hard spheres dynamical mean-field theory memory kernel M_R finite packing fraction infinite persistence athermal

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T10:16:04

````
query:
self-consistent Skorokhod reflected process Gaussian noise memory kernel response function pathwise derivative mean-field hard spheres infinite dimension github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2027-01-01T10:16:29

````
== public issues that name 2108.02407: 0
== papers that cite 2108.02407: 7, 2 with kernel/memory/response/hard
  2024-02-07  From an exact solution of dynamics in the vicinity of hard walls to extreme-value statistics of non-Markovian processes.  2402.05091
  2023-11-01  Jamming, relaxation, and memory in a minimally structured glass former.  10.1103/physreve.108.054102

----
== public issues that name 2002.09216: 5
  #14053 2026-12-29  [PC-3257] Solution: Structural origin and weak dimensional dependence of the non-Fickian onset in hard-sphere liquids  type:solution,no-checker,not-accepted
  #12796 2026-12-29  [PC-3247] Solution: Hard-sphere MCT vs exact d->inf Brownian DMFT: off-diagonal memory-kernel decomposition, crossover near d~7-10  type:solution,no-checker,accepted
  #9951 2026-12-26  [PC-3247] Solution: Mode-coupling memory-kernel errors for Brownian hard spheres: d→∞ decomposition and simulations in d = 3–6  type:solution,no-checker,accepted
  #7340 2026-12-25  [PC-1877] Partial result: quench-aging audit, fixed MC solver & equilibrated d=3-6 hard-sphere dynamics  type:solution,no-checker,not-accepted
  #3828 2026-12-19  [PC-3916] Solution: Finite-level arrest scaling, infinite-order diagonal GMCT obstruction, and first nonequilibrium density coeffi  type:solution,no-checker,accepted
== papers that cite 2002.09216: 27, 7 with active/athermal/memory/hard
  2024-09-18  Not-So-Glass-Like Caging and Fluctuations of an Active Matter Model.  2409.12037
  2024-05-01  Revised Enskog theory and molecular dynamics simulations of the viscosities and thermal conductivity of the hard-sphere fluid and   10.1103/physreve.109.054119
  2024-02-07  From an exact solution of dynamics in the vicinity of hard walls to extreme-value statistics of non-Markovian processes.  2402.05091
  2023-11-01  Jamming, relaxation, and memory in a minimally structured glass former.  10.1103/physreve.108.054102
  2021-11-26  The dimensional evolution of structure and dynamics in hard sphere liquids.  2111.13749
  2021-08-05  Active matter in infinite dimensions: Fokker-Planck equation and dynamical mean-field theory at low density.  2108.02407
  2021-04-01  Tagged-particle motion in quasi-confined colloidal hard-sphere liquids  2109.05497
0 issue(s) name PC-5288
Searched with the queries above. Not found. The equilibrium relative is C = 0.1578 phi^3 in 2002.09216. New, but weaker than the main target.

## Fallback: self-consistent number at one density (Route C)
Abstract statement: numerical fixed point of the two-time equations with lambda -> infinity and chi_2 > 0.
A finite-spring solution is public (#9785), a hard-wall one was not found. New only through the hard-wall limit and chi_2. Use as support, not as the result.

## Verdict
The main target is worth the work. No public source gives or sketches the answer. Main risk of a "known ingredients" remark: 2002.09216 Sec. III.2. Name it in the introduction and say what differs.
Limits of this search: no general web search can exclude a very recent page, and the citing tool failed for the source paper (replaced as above).
````

### TOOL RESULT  2027-01-01T10:16:35

````
Web search results for query: "doctoral thesis infinite-dimensional self-propelled hard spheres dynamical mean-field theory memory kernel M_R finite packing fraction infinite persistence athermal"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2108.02407v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2108.02407"},{"title":"Active matter in infinite dimensions: Fokker-Planck equation and dynamical mean-field theory at low density","url":"https://ar5iv.labs.arxiv.org/html/2108.02407"},{"title":"Active matter in infinite dimensions: Fokker–Planck equation and dynamical mean-field theory at low density","url":"https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi.dedup.....3f7d590d819e20e264dea00f11b19fcd"},{"title":"these arnoulxdepirey","url":"https://thibaut-arnoulxdepirey.github.io/these_arnoulxdepirey.pdf"},{"title":"Back to Search Start Over","url":"https://searchworks.jioinstitute.edu.in/articles/edsair__edsair.doi.dedup.....3f7d590d819e20e264dea00f11b19fcd"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2002.09216"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1808.00236v2"},{"title":"Active hard-spheres in infinitely many dimensions","url":"https://arxiv.org/pdf/1910.03302"},{"title":"Statistical Mechanics and Hydrodynamics of Self-Propelled Hard Spheres","url":"https://arxiv.org/pdf/1701.03450"}]

The search turned up a likely match for the thesis, but not the specific result on the memory kernel M_R at finite packing fraction.

- **The thesis:** A PhD thesis by Thibaut Arnoulx de Pirey, titled "Infinite dimensional active matter and stochastic calculus for path integration," was presented in November 2021 at Université de Paris. The first part deals with self-propelled particle systems. Its DMFT equations are first studied in the dilute limit. The thesis also covers the effective self-propulsion speed of active hard spheres, which decreases linearly with density.
- **Related papers:** The companion paper (arXiv 2108.02407) compares the Fokker-Planck equation and DMFT at low densities and infinite persistence time. The earlier paper by Arnoulx de Pirey, Lozano and van Wijland (arXiv 1910.03302) computes exactly the stationary state properties of active hard-spheres in infinite dimensions, including the structure factor and the pressure equation of state.
- **Gap:** None of the results I found describe the M_R memory kernel at finite packing fraction with infinite persistence. The search covered only the thesis abstract and the low-density work, so the finite-density kernel would need to be checked in the full thesis PDF (thibaut-arnoulxdepirey.github.io) or in the papers' full text.


````

### TOOL RESULT  2027-01-01T10:16:35

````
Web search results for query: "dynamical mean-field theory active hard spheres infinite dimensions response kernel higher moments hard-wall limit finite density memory recollision"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2108.02407v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2108.02407"},{"title":"Active matter in infinite dimensions: Fokker-Planck equation and dynamical mean-field theory at low density","url":"https://ar5iv.labs.arxiv.org/html/2108.02407"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2002.09216"},{"title":"Active matter in infinite dimensions: Fokker–Planck equation and dynamical mean-field theory at low density","url":"https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi.dedup.....3f7d590d819e20e264dea00f11b19fcd"},{"title":"Numerical solution of the dynamical mean field theory","url":"https://ar5iv.arxiv.org/html/2002.09216"},{"title":"Active hard-spheres in infinitely many dimensions","url":"https://arxiv.org/pdf/1910.03302"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10581765"},{"title":"Active matter in infinite dimensions: Fokker–Planck equation and dynamical mean-field theory at low density","url":"https://ouci.dntb.gov.ua/works/4VbKEjX4"},{"title":"Recent Applications of Dynamical Mean-Field Methods","url":"https://arxiv.org/pdf/2305.01229"}]

The search turned up the relevant literature, but nothing that directly covers higher moments, the hard-wall limit at finite density, or memory/recollision effects.

- **Closest match:** Arnoulx de Pirey, Manacorda, van Wijland and Zamponi (arXiv 2108.02407, J. Chem. Phys. 2021) compare a Fokker-Planck/kinetic approach with DMFT for self-propelled particles at low density in infinite dimensions. They solve the steady-state dynamics with both methods, showing the two approaches agree, and they also obtain the transient behavior when active hard spheres relax from equilibrium to the nonequilibrium steady state. This is limited to low density and infinite persistence time.
- **Stationary-state foundation:** Arnoulx de Pirey, Lozano and van Wijland (arXiv 1910.03302, PRL 2019) computed exactly the stationary-state structure factor and the pressure equation of state for active hard spheres in infinite dimensions.
- **Hard-sphere DMFT method:** Manacorda, Schehr and Zamponi (arXiv 2002.09216) derive the DMFT for hard spheres analytically as a non-trivial limit of the soft-sphere theory, since the soft-sphere approach only works for differentiable interaction potentials. This is the most relevant source for the hard-wall limit, though it concerns equilibrium liquids.
- **Memory kernel:** In that DMFT framework, the memory kernel determines all the dynamical observables, such as the scaled mean square displacement.
- **Finite-dimension check:** A separate study (par.nsf.gov/10581765) reports that simulations of hard spheres in moderately high dimensions align with the DMFT scenario.

Gaps: no result addressed higher moments of the response kernel, finite-density active hard-wall DMFT, or recollision memory terms. Searching for the active-matter DMFT papers on those specific points would be the next step.


````

### TOOL RESULT  2027-01-01T10:16:36

````
Web search results for query: "self-consistent Skorokhod reflected process Gaussian noise memory kernel response function pathwise derivative mean-field hard spheres infinite dimension github.io OR zenodo"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2002.09216"},{"title":"Numerical solution of the dynamical mean field theory","url":"https://ar5iv.arxiv.org/html/2002.09216"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1112.3242"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/download/pdf_1/euclid.ecp/1465315565"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2005.10057"},{"title":"SDE with oblique reflection on domains defined by multiple constraints","url":"https://ar5iv.arxiv.org/html/1112.3242"},{"title":"Infinite-dimensional diffusions and depletion interaction for a model of colloids","url":"https://arxiv.org/html/2502.15628v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0910.5394"},{"title":"Reflected Brownian motion","url":"https://en.wikipedia.org/wiki/Reflected_Brownian_motion"},{"title":"A path property of Dyson gaps, Plancherel measures for $Sp(\\infty)$, and random surface growth","url":"https://arxiv.org/pdf/1506.08742"}]

I ran one search. It did not turn up a GitHub Pages or Zenodo source, and no result combined all the elements of your query (response functions, pathwise derivatives, and Gaussian-noise memory kernels) in one place. The results cover the neighboring pieces:

- **DMFT for hard spheres in infinite dimensions:** Manacorda, Schehr and Zamponi (arXiv:2002.09216) numerically solve the dynamical mean-field theory of infinite-dimensional equilibrium liquids. They derive the hard-sphere case as a limit of soft spheres and present numerical results for the memory function and mean-square displacement. They present a numerical solution of the dynamical mean field theory of infinite-dimensional equilibrium liquids. They also discuss the case of hard spheres, for which they first derive analytically the dynamical mean field theory as a non-trivial limit of that of soft spheres. The memory kernel is the central object there, and the paper discusses both Brownian and Newtonian cases.

- **Reflected SDEs for hard-core dynamics:** Several papers treat hard-sphere dynamics as reflected stochastic differential equations. One (arXiv:1112.3242, later published in Electronic Communications in Probability) presents simple assumptions on the constraints defining a hard core dynamics for the associated reflected stochastic differential equation to have a unique strong solution. A related line of work, on infinite-dimensional diffusions for hard spheres (arXiv:2502.15628), notes that pathwise solutions of reflected stochastic differential equations have been constructed on finite-dimensional domains, and that Tanemura first used an infinite-dimensional reflected SDE for infinitely many identical Brownian hard balls.

- **Gap in coverage:** Nothing here addresses the self-consistent, Gaussian-noise formulation with pathwise response-function derivatives. For that, I'd suggest searching for DMFT papers on Brownian hard spheres or glassy dynamics that use the response-function formalism directly, or checking the authors' code or notebooks on GitHub Pages or Zenodo, which I could not reach with this search.


````

## ASSISTANT  2027-01-01T10:16:40

The repeat search finds nothing that answers the question. Next: the final checker run and the ladder summary.

### TOOL CALL Bash  2027-01-01T10:16:46

````
command:
cd /WORK/out; P=/TOOLS/python3; (python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/v.exit) & 
cat > src/table.py <<'E'
"""Summary of the self-consistent runs: mean and standard error over the sweeps 4 to 9 of each log."""
import glob, re, sys, numpy as np
for f in sorted(glob.glob(sys.argv[1]+"/scf_phi*_lam*.log"), key=lambda s: [float(x) for x in re.findall(r"[\d.]+\d", s.split("scf_")[1].replace(".log", ""))] if 0 else (float(s.split("phi")[1].split("_")[0]), float(s.split("lam")[1][:-4]))):
    L = [l for l in open(f) if l.startswith("it ")]
    if len(L) < 10: continue
    g = lambda key: np.array([float(re.search(key+r" (-?[\d.]+)", l).group(1)) for l in L[4:]])
    print(f.split("scf_")[1][:-4], *(f"{n} {g(k).mean():.4f}({g(k).std(ddof=1)/6**.5:.4f})" for n, k in (("chi1", "chi1out"), ("chi2", "chi2"), ("chi3", "chi3"), ("MC0", "MC0"), ("massabove.25", "tail.25"), ("s2(1+chi1)", r"E: s2\*\(1\+chi1\)"))))
E
wait; cat ../work/v.exit; grep CLAIM check_output.txt | cut -c1-60; $P -I src/table.py runs; ls ../work/ladder.done; ls runs; tail -qn1 runs/scf_phi2_*.log | cut -c1-90; date -u

description:
Run final checker and summarize the stiffness ladder

timeout:
200000
````

### TOOL RESULT  2027-01-01T10:17:24

````
[1]+  Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/v.exit )
exit 0
CLAIM 1: PASS  the explicit path q(s)=-s/2+sin s has contact
CLAIM 2: PASS  delayed response weight equals zeta+chi1 with
CLAIM 3: PASS  stability and convexity lemmas on 12 random s
CLAIM 4: PASS  energy balance and kappa=chi0: agreement to 1
CLAIM 5: PASS  stored kernels are a fixed point within 4 sta
phi0.5_lam200 chi1 0.1418(0.0001) chi2 0.0029(0.0001) chi3 0.0004(0.0000) MC0 0.1417(0.0002) massabove.25 0.0029(0.0001) s2(1+chi1) 1.0000(0.0001)
phi1_lam50 chi1 0.3212(0.0003) chi2 0.0296(0.0003) chi3 0.0098(0.0004) MC0 0.3174(0.0005) massabove.25 0.0416(0.0006) s2(1+chi1) 1.0000(0.0001)
phi1_lam100 chi1 0.3261(0.0003) chi2 0.0208(0.0003) chi3 0.0086(0.0003) MC0 0.3232(0.0005) massabove.25 0.0253(0.0005) s2(1+chi1) 0.9999(0.0001)
phi1_lam200 chi1 0.3289(0.0003) chi2 0.0155(0.0002) chi3 0.0083(0.0006) MC0 0.3277(0.0004) massabove.25 0.0240(0.0004) s2(1+chi1) 1.0003(0.0002)
phi1_lam400 chi1 0.3313(0.0003) chi2 0.0139(0.0005) chi3 0.0098(0.0012) MC0 0.3290(0.0004) massabove.25 0.0251(0.0006) s2(1+chi1) 0.9994(0.0002)
phi1_lam800 chi1 0.3326(0.0014) chi2 0.0112(0.0005) chi3 0.0071(0.0003) MC0 0.3304(0.0005) massabove.25 0.0247(0.0014) s2(1+chi1) 0.9987(0.0006)
ls: cannot access '../work/ladder.done': No such file or directory
kernel_phi1_lam100.csv
scf_phi0.5_lam200.log
scf_phi0.5_lam800.log
scf_phi1_lam100.log
scf_phi1_lam200.log
scf_phi1_lam400.log
scf_phi1_lam50.log
scf_phi1_lam800.log
tail: cannot open 'runs/scf_phi2_*.log' for reading: No such file or directory
Fri Jan  1 10:17:24 UTC 2027
````

### TOOL CALL Bash  2027-01-01T10:17:50

````
command:
cd /WORK; for p in $(ps -u $USER -o pid=,args= | awk '/work\/ladder.sh|scf.py work 0.5 800|gap work\/in_p0.5_l800/ && !/awk/{print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && { ps -o pid=,args= -p $p | cut -c1-80; kill $p; }; done; sleep 1; rm -f out/runs/scf_phi0.5_lam800.log
P=/TOOLS/python3
for a in "50 0.004" "200 0.002"; do set -- $a; nohup $P -I out/src/scf.py work 2 $1 $2 8 120000 10 6 p2_l$1 > out/runs/scf_phi2_lam$1.log 2>&1 & done
cat > out/src/table.py <<'E'
"""Summary of the self-consistent runs: mean and standard error over sweeps 4 to 9 of each log. usage: table.py RUNS_DIR"""
import glob, re, sys, numpy as np
key = lambda s: (float(s.split("phi")[1].split("_")[0]), float(s.split("lam")[1][:-4]))
COL = (("chi1", "chi1out"), ("chi2", "chi2"), ("chi3", "chi3"), ("MC0", "MC0"), ("massabove.25", "tail.25"), ("s2(1+chi1)", r"E: s2\*\(1\+chi1\)"))
for f in sorted(glob.glob(sys.argv[1]+"/scf_phi*_lam*.log"), key=key):
    L = [l for l in open(f) if l.startswith("it ")]
    if len(L) < 10: continue
    g = lambda k: np.array([float(re.search(k+r" (-?[\d.]+)", l).group(1)) for l in L[4:]])
    print(f.split("scf_")[1][:-4], *(f"{n} {g(k).mean():.4f}({g(k).std(ddof=1)/6**.5:.4f})" for n, k in COL))
E
cat > out/README.md <<'E'
# PC-5288: higher response moments survive at finite density

**Answer: No.** In the infinite-dimensional theory of athermal active hard spheres with infinite persistence, the moments $\chi_n$ with $n\ge2$ do not vanish in the hard-wall limit at finite density.

**Theorem.** Take purely repulsive spheres ($w_0=0$), any scaled density $\hat\varphi>0$ and any bound $X$ on the friction correction. There are $r>0$, $c>0$ and $\lambda_0$ such that every stationary, non-arrested solution of the DMFT equations with $\lambda\ge\lambda_0$ and $\chi_1\le X$ has $\int_r^\infty\tau M_R(\tau)d\tau\ge c$. So $\liminf_{t\to\infty}\chi_n(t)\ge c\,r^{n-1}$ for every $n\ge2$, uniformly in $\lambda\ge\lambda_0$.

This is the opposite of the conjecture in arXiv:2108.02407, last sentence of Appendix B.4.1: "However, given that its validity is provided by the hard-wall limit of the interactions yielding a vanishing relaxation time of the response kernels, we conjecture that the same argument is valid at any density."

**Why.** The response of a pair relaxes fast only while the pair is in contact. After the pair leaves the wall $V''=0$, and the response is carried unchanged to the next hit. If all memory were instantaneous, each second hit would release the weight $\zeta+\chi_1$ at a lag of order one. Second hits occur because the collisional noise $M_C$ cannot be frozen in time. At first order in density the force on a pair only increases, there is one collision, and the effect is absent.

## Claims

1. The theorem above. Proved in `proof.md` (Sections 1 to 8). `verify.py` checks with exact rational intervals the numbers of the explicit contact, flight and second-contact path used there.
2. If the memory were local, a second hit would release exactly $\zeta+\chi_1$. Proved in Section 8, tested numerically on that path.
3. Stability of the gap process in the hard-wall limit and two-sided convexity bounds for its response (Lemmas 7 and 8). Proved, and tested on random paths and kernels.
4. Exact identities at every finite $\lambda$: $\kappa=\int M_R$ in the stationary state, and the stationary velocity variance of the relative free motion is $v_0^2/(\zeta(\zeta+\chi_1))$, so $M_C(0)\le v_0^2\chi_1/\zeta$. Proved (Lemma 2, Proposition 5). The balances behind them are tested by quadrature and by Monte Carlo.
5. Illustration, Monte Carlo and not part of the proof: a self-consistent stationary solution at $\hat\varphi=1$.

## Numbers for claim 5 (units $\zeta=v_0=1$, standard errors in brackets)

@TABLE@

The mass of the response above lag 1/4 does not decrease from $\lambda=100$ to $800$, while $\chi_2$ levels off. Without the force noise $\chi_2$ falls as $1/\lambda$ (0.0049 at $\lambda=100$, 0.0025 at $\lambda=200$). The time step is 0.004 for $\lambda\le100$, 0.002 for $\lambda=200$ and $400$ and 0.001 for $\lambda=800$. No extrapolated hard-wall value is claimed. The errors are the scatter between damped sweeps and do not include the time-step error.

## Reproduce

`python3 -I verify.py` from inside this folder (numpy, one core, about 40 seconds). It prints one line per claim and exits 0 only if all pass. The output is in `check_output.txt`. The solver for the table is `src/gap.c` with the driver `src/scf.py`, and `src/table.py` summarizes the logs in `runs/`.

## Hypotheses and what stays open

- The existence of the stationary regime, a finite $\chi_1$ as $\lambda\to\infty$, and the absence of arrest are assumed, as in the question. Their precise form is (R1) to (R3) in `proof.md`.
- The starting point is the DMFT system (23) to (30) of arXiv:2108.02407. Its derivation from particles is not part of the proof.
- The sticky case $w_0>0$ is not treated. One family of potentials is enough for the answer No.
- The constants $r$ and $c$ are not explicit. The exact hard-wall value of $\chi_2$ at a given density stays open.

## Closest earlier results

- arXiv:2002.09216, Section III.2: for equilibrium Newtonian hard spheres the memory function has a regular part that counts later returns to the wall. The idea that returns produce regular memory is due to that paper. There the motion has a thermal bath, one memory function is enough, and nothing is said about the moments $\chi_n$.
- arXiv:2108.02407: the first order in density, where $\chi_n\to0$ for $n\ge2$, and the conjecture quoted above.
- New here: the answer for the athermal active case, the proof that self-consistency forces second hits, the result for all $n\ge2$ and all densities at once, and the identities of claim 4 at finite $\lambda$.
E
grep -n ";" out/README.md; tail -qn1 out/runs/scf_phi2*.log | cut -c1-80

description:
Stop my slow run, start density-2 runs, write README draft
````

### TOOL CALL Bash  2027-01-01T10:17:51

````
command:
cd /WORK; cat out/check_output.txt | cut -c1-260; grep -n "iid\|Brown-Resnick" out/proof.md | head -3; sed -n '1504,1530p' /PAPERS/2002.09216.txt | cut -c1-400

description:
Review checker output and the equilibrium appendix
````

### TOOL RESULT  2027-01-01T10:17:51

````
1092029 sh work/ladder.sh
````

### TOOL RESULT  2027-01-01T10:17:51

````
Part A. Test path used in the recollision step, exact rational intervals
  margins: early 1.594, contact 1.324, flight minus shift 0.095, second contact 2.913
CLAIM 1: PASS  the explicit path q(s)=-s/2+sin s has contact, flight and second contact with the margins used in proof.md Section 8 (interval proof). A wrong level is rejected. The theorem itself rests on proof.md.
Part B. Weight of a second hit on that path, memory kernels of width 5/lambda
  lambda 50 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 50 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 50 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 50 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 50 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 50 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 200 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 200 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 200 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 200 chi1 2.0: weight 3.0000, limit 3.0000
  lambda 200 chi1 0.3: weight 1.3000, limit 1.3000
  lambda 200 chi1 2.0: weight 3.0000, limit 3.0000
  control, path without flight: weight 1.3e-20
CLAIM 2: PASS  delayed response weight equals zeta+chi1 within 0.01 on the test path for three kernel shapes, and vanishes on a path without flight (numerical test of Lemma 7 and Section 8).
  random paths: largest error ratio lambda 400 against 40 is 0.123, largest violation of the convexity bounds 1.1e-13
CLAIM 3: PASS  stability and convexity lemmas on 12 random smooth paths with random kernels (numerical test of Lemmas 7 and 8).
Part C. Exact identities at finite stiffness
  one collision, lambda 10: chi1 0.2302147  M_C(0) 0.2302147  chi2*lambda 0.4219
  one collision, lambda 100: chi1 0.2480055  M_C(0) 0.2480055  chi2*lambda 0.4920
  one collision, lambda 1000: chi1 0.2498005  M_C(0) 0.2498005  chi2*lambda 0.4992
  arbitrary input kernels: energy balance 0.00176(0.00279), kappa-chi0 -0.0011(0.0060)
CLAIM 4: PASS  energy balance and kappa=chi0: agreement to 1e-5 by quadrature for one collision, and within 4 standard errors by Monte Carlo for arbitrary kernels.
Part D. Self-consistent solution at scaled density 1, lambda 100 (stored kernels, independent code)
  chi1: stored 0.3261, recomputed 0.3254(0.0020)
  chi2: stored 0.0209, recomputed 0.0196(0.0012)
  M_C(0): stored 0.3229, recomputed 0.3208(0.0029)
  first moment above lag 1/4: stored 0.0128, recomputed 0.0125(0.0014)
  velocity variance times (1+chi1): 0.9997, theorem 1
  control without force noise: chi2 0.00492 at lambda 100, 0.00248 at lambda 200
CLAIM 5: PASS  stored kernels are a fixed point within 4 standard errors, with nonzero first moment above lag 1/4. Without force noise chi2 falls as 1/lambda (Monte Carlo illustration, not part of the proof).
91:*Invariance of $\mu$.* For real $a$ substitute $u=u'-x(a)-\Delta(a)$. Then $e^udu=e^{u'}e^{-x(a)-\Delta(a)}du'$, and $e^{-x(a)-\Delta(a)}$ is a probability density because $\mathrm{Var}\,x(a)=2\Delta(a)$. Under it $x(t)-x(a)$ has the old covariance and mean $-\mathrm{Cov}(x(t)-x(a),x(a))=-\Delta(t)+\Delta(a)+\Delta(t-a)$. So $F(t)=u'+[x(t)-x(a)]+\Delta(t)-\Delta(a)$ has the law of $u'+\tilde x(t-a)+\Delta(t-a)$, with $\tilde x$ a copy of $x$. (This is the Brown-Resnick construction.) By Lemma 4, $|x(t)|\le N(1+|t|^{3/2})$, so $F\to\infty$ at both ends.
### C.2 Short-time expansion of the regular part of the memory function within DMFT

The regular part of the memory function ${\cal M}_{\text{reg}}(t)$ for Newtonian hard spheres can be
analytically computed for short times. Keeping only the leading short-time singularity ${\cal M}(t)=2\zeta_{0}\delta(t)$ as given in Eq. ( 34 ), the evolution of $h(t)$ reads

$\begin{split}\ddot{h}(t)+\zeta_{0}\dot{h}(t)&=1+\Xi(t)\ ,\quad h(t)>0\\
h(t=0)&=0\ ,\quad\dot{h}(t=0)=g_{0}\ ,\\
\langle\Xi(t)\Xi(u)\rangle&=2\zeta_{0}\delta(t-u)\ .\end{split}$

(89)

Because this white noise dominates at short times, we expect that in order to obtain the short-time
behavior of ${\cal M}_{\text{reg}}(t)$ we 
[... 1202 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:17:58

````
command:
cd /WORK; ls -la work/*.npz | awk '{print $6,$7,$8,$9}'; for p in $(pgrep -u $USER -f 'gap work|scf.py'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && ps -o pid=,ppid=,lstart=,args= -ww -p $p; done | cut -c1-170 | head -30; wc -l out/runs/*.log

description:
Check which of my solver processes are running
````

### TOOL RESULT  2027-01-01T10:18:00

````
Jan 1 10:02 work/scf_a.npz
Jan 1 10:13 work/scf_p0.5_l200.npz
Jan 1 10:17 work/scf_p0.5_l800.npz
Jan 1 10:04 work/scf_p1_l100.npz
Jan 1 10:06 work/scf_p1_l200.npz
Jan 1 10:07 work/scf_p1_l400.npz
Jan 1 10:03 work/scf_p1_l50.npz
Jan 1 10:12 work/scf_p1_l800.npz
1108358       1 Fri Jan  1 10:17:43 2027 /TOOLS/python3 -I out/src/scf.py work 2 50 0.004 8 240000 10 12 p2_l50
1108478       1 Fri Jan  1 10:17:51 2027 /TOOLS/python3 -I out/src/scf.py work 2 50 0.004 8 120000 10 6 p2_l50
1108479       1 Fri Jan  1 10:17:51 2027 /TOOLS/python3 -I out/src/scf.py work 2 200 0.002 8 120000 10 6 p2_l200
1108500 1108479 Fri Jan  1 10:17:51 2027 work/gap work/in_p2_l200.bin work/o_p2_l200_0.bin 20000 1
1108501 1108479 Fri Jan  1 10:17:51 2027 work/gap work/in_p2_l200.bin work/o_p2_l200_1.bin 20000 2
1108502 1108479 Fri Jan  1 10:17:51 2027 work/gap work/in_p2_l200.bin work/o_p2_l200_2.bin 20000 3
1108503 1108479 Fri Jan  1 10:17:51 2027 work/gap work/in_p2_l200.bin work/o_p2_l200_3.bin 20000 4
1108504 1108479 Fri Jan  1 10:17:51 2027 work/gap work/in_p2_l200.bin work/o_p2_l200_4.bin 20000 5
1108505 1108479 Fri Jan  1 10:17:51 2027 work/gap work/in_p2_l200.bin work/o_p2_l200_5.bin 20000 6
1108518 1108478 Fri Jan  1 10:17:55 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_0.bin 20000 1001
1108519 1108478 Fri Jan  1 10:17:55 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_1.bin 20000 1002
1108520 1108478 Fri Jan  1 10:17:55 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_2.bin 20000 1003
1108521 1108478 Fri Jan  1 10:17:55 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_3.bin 20000 1004
1108522 1108478 Fri Jan  1 10:17:55 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_4.bin 20000 1005
1108523 1108478 Fri Jan  1 10:17:55 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_5.bin 20000 1006
1108524 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_0.bin 20000 3001
1108525 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_1.bin 20000 3002
1108526 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_2.bin 20000 3003
1108527 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_3.bin 20000 3004
1108528 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_4.bin 20000 3005
1108529 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_5.bin 20000 3006
1108530 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_6.bin 20000 3007
1108531 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_7.bin 20000 3008
1108532 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_8.bin 20000 3009
1108533 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_9.bin 20000 3010
1108534 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_10.bin 20000 3011
1108535 1108358 Fri Jan  1 10:17:57 2027 work/gap work/in_p2_l50.bin work/o_p2_l50_11.bin 20000 3012
   10 out/runs/scf_phi0.5_lam200.log
   10 out/runs/scf_phi1_lam100.log
   10 out/runs/scf_phi1_lam200.log
   10 out/runs/scf_phi1_lam400.log
   10 out/runs/scf_phi1_lam50.log
   10 out/runs/scf_phi1_lam800.log
    0 out/runs/scf_phi2_lam200.log
    3 out/runs/scf_phi2_lam50.log
   63 total
````

### TOOL CALL Bash  2027-01-01T10:18:14

````
command:
cd /WORK; for m in 1108358 1108478; do [ "$(readlink /proc/$m/cwd)" = "$PWD" ] && { c=$(pgrep -P $m); kill $m $c; }; done; sleep 0.5
P=/TOOLS/python3; cat > work/rest.sh <<E
$P -I out/src/scf.py work 2 50 0.004 8 120000 10 6 q2_l50 > out/runs/scf_phi2_lam50.log 2>&1
while kill -0 1108479 2>/dev/null; do sleep 2; done
$P -I out/src/scf.py work 0.5 800 0.001 8 240000 10 12 q0.5_l800 > out/runs/scf_phi0.5_lam800.log 2>&1
touch work/rest.done
E
setsid nohup sh work/rest.sh > work/rest.log 2>&1 &
cd /WORK; cat >> notes.md <<'E'
10:20 UTC: proof.md written and self-reviewed, verify.py passes (exit 0). README has a @TABLE@ placeholder: fill from `table.py out/runs` when work/rest.done exists (phi2 runs, phi0.5 lam800 rerun).
Checklist (direction etc.):
- Stored constants: only pi bounds in verify.py (14 digits, lower 3.14159265358979 < pi < ...980) and margins .06,.12,.1. Each interval end used outward (fixed two ends, lo->hi).
- Printed numbers: Monte Carlo with standard errors, called illustration. No certified decimals claimed in text.
- PASS meaning: each line says what is tested and that the theorem rests on proof.md.
- Lemma ends: M_R=0 in Lemma 7 (treated), omega=0 and m constant on periods in symbol (treated), chi1=0 ok, u>0 and u<0 in Prop 9, 1<n<2 covered.
- Model: same limits (t first, then lambda), two-time DMFT, liminf by Fatou. Same M_R (rho<V''H>).
- Claim type: full solution (No, counterexample hard spheres). Conditional only on the regime the question presupposes. Sticky not treated.
- Closest: 2002.09216 III.2 named in README and summary.json.
E
$P -c "
from mpmath import mp,mpf,pi,sin,sqrt; mp.dps=50
print(mpf('3.14159265358979')<pi<mpf('3.14159265358980'))
q=lambda s:-s/2+sin(s); s1=5*pi/3
print([mp.nstr(x,8) for x in (q(s1), q(2*pi-mpf(1)/20)-q(s1), q(pi/3), q(11*pi/3), q(11*pi/3-mpf(1)/20), min(q(-12+k*mpf(1)/100) for k in range(2017)))])"

description:
Stop the two conflicting runs, queue clean reruns, and cross-check constants at 50 digits
````

### TOOL RESULT  2027-01-01T10:18:14

````
Exit code 1
[1]+  Done                    setsid nohup sh work/rest.sh > work/rest.log 2>&1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2027-01-01T10:18:21

````
command:
cd /WORK; cat > work/mp.py <<'E'
from mpmath import mp,mpf,pi,sin; mp.dps=50
print(mpf('3.14159265358979')<pi<mpf('3.14159265358980'))
q=lambda s:-s/2+sin(s); s1=5*pi/3; r=mpf(1)/20
print([mp.nstr(x,8) for x in (q(s1), q(2*pi-r)-q(s1), q(5*pi/2)-q(s1), q(pi/3), q(11*pi/3), q(11*pi/3-r), min(q(-12+k*mpf(1)/100) for k in range(2017)))])
E
python3 -I work/mp.py || python3 -I -c "import mpmath"; python3 -I -c "import numpy,sys;print(sys.version.split()[0],numpy.__version__)"; cat work/rest.log; ls work/rest.done; wc -l out/runs/scf_phi2*.log; pgrep -f "q2_l50|q0.5_l800" | head -3

description:
Cross-check constants with mpmath and confirm reruns are going
````

### TOOL RESULT  2027-01-01T10:18:21

````
True
['-3.4840193', '0.31744746', '0.55702846', '0.34242663', '-6.6256119', '-6.6245192', '-3.4840123']
3.12.9 2.3.4
ls: cannot access 'work/rest.done': No such file or directory
  2 out/runs/scf_phi2_lam200.log
  1 out/runs/scf_phi2_lam50.log
  3 total
1108729
1108775
1108776
````

## ASSISTANT  2027-01-01T10:18:24

The constants agree at 50 digits and the clean reruns are going. Now the remaining deliverables.

### TOOL CALL Bash  2027-01-01T10:18:43

````
command:
cd /WORK; cat > work/mk.py <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"No: for active hard spheres every moment chi_n, n>=2, survives the hard-wall limit at any finite density",
"open_part":"Whether the long-time moments chi_n of the DMFT force-response kernel vanish for every n >= 2 in the hard-wall limit at finite, non-dilute scaled density. The answer is No, by a proof for purely repulsive hard spheres at every density.",
"builds_on":"None",
"result":"The moments do not vanish. Take purely repulsive spheres without a bath at infinite persistence, any scaled density $\\hat\\varphi>0$ and any bound $X$. There are $r>0$, $c>0$ and $\\lambda_0$ such that every stationary, non-arrested solution of the DMFT equations with $\\lambda\\ge\\lambda_0$ and $\\chi_1\\le X$ has $\\int_r^\\infty\\tau M_R(\\tau)d\\tau\\ge c$. Hence $\\liminf_{t\\to\\infty}\\chi_n(t)\\ge c r^{n-1}$ for every $n\\ge2$, uniformly in $\\lambda\\ge\\lambda_0$. This refutes the conjecture at the end of Appendix B.4.1 of arXiv:2108.02407. The mechanism is a second hit: the pair response does not decay in free flight, and it is released at the next contact with weight $\\zeta+\\chi_1$ if all other memory is local. Self-consistency forces second hits because the collisional noise cannot be frozen in time. The proof also gives an exact identity at every finite $\\lambda$: the stationary velocity variance of the relative free motion is $v_0^2/(\\zeta(\\zeta+\\chi_1))$.",
"checker_note":"The theorem rests on the written proof. The program checks the explicit path of the proof with exact rational intervals, tests the two pathwise lemmas and the exact balances numerically, and recomputes a self-consistent Monte Carlo solution at scaled density 1 with independent code, with negative controls.",
"sources":[
"T. Arnoulx de Pirey, A. Manacorda, F. van Wijland, F. Zamponi, arXiv:2108.02407, https://arxiv.org/abs/2108.02407, DMFT equations (23) to (30), dilute kernels (44), (53), (54), and the conjecture at the end of Appendix B.4.1",
"A. Manacorda, G. Schehr, F. Zamponi, arXiv:2002.09216, https://arxiv.org/abs/2002.09216, Section III.2 and Appendix C.2, regular part of the equilibrium memory function from returns to the wall",
"arXiv:2402.05091, https://arxiv.org/abs/2402.05091, abstract, introduction and conclusion, exact one-dimensional dynamics near a hard wall for any noise"],
"software":"Python 3.12.9, numpy 2.3.4, gcc 11.4.0",
"notes":[
"Method: contradiction in the self-consistent equations. Local memory would give a reflected path limit, whose second hits carry response weight zeta+chi_1 at lags of order one.",
"Hypotheses: a stationary regime exists (kernel convergence in L1 with chi_1, convergence of the velocity autocorrelation), no arrest, chi_1 bounded as lambda grows. These are the premises of the question, stated as (R1) to (R3).",
"Walls: every regularization with a convex nonincreasing Lipschitz force that vanishes outside contact and diverges inside, including the harmonic wall of the source paper.",
"Not treated: sticky spheres with w0 > 0, explicit values of r and c, existence of the stationary regime, and the derivation of the DMFT equations from particles.",
"Closest earlier result: arXiv:2002.09216 Section III.2, where the memory function of equilibrium Newtonian hard spheres has a regular part that counts returns to the wall. New beyond it: the athermal active case with separate kernels, the proof that self-consistency forces second hits, and all n >= 2 at all densities.",
"The Monte Carlo numbers at scaled densities 0.5, 1 and 2 are an illustration and not part of the proof."],
[setup field]}
assert len(r["title"])<=110,len(r["title"])
json.dump(r,open("out/summary.json","w"),indent=1); print(len(r["title"]))
E
python3 -I work/mk.py
cat > out/sources.md <<'E'
# Sources opened

- https://arxiv.org/abs/2108.02407 (Sections II, III.2, IV, V, Appendix B.2 to B.4). DMFT equations (23) to (30), dilute kernels (44), (53), (54), and the conjecture that higher moments vanish at any density (last sentence of Appendix B.4.1).
- https://arxiv.org/abs/2002.09216 (abstract, Section III.2, Appendix C.2). Equilibrium precedent: the memory function of Newtonian hard spheres has a regular part that counts returns to the wall. Closest earlier result.
- https://arxiv.org/abs/2402.05091 (abstract, introduction, conclusion). Exact one-dimensional dynamics near a hard wall for any noise.

Standard theorems used by name in the proof, without a page reference: Wiener's theorem on inverses in the algebra of measures, Bochner's theorem, Skorokhod's representation theorem, the Cameron-Martin formula and the support theorem for Gaussian measures, Scheffé's lemma.

Searches: public issues on this problem (none at 09:51, 10:12 and 10:16 UTC on 2027-01-01), papers that cite 2108.02407 and 2002.09216, and web searches for papers, theses, personal pages and Zenodo records. No source found answers the question.
E
cat >> out/log.md <<'E'
- 2027-01-01 10:05 UTC. Proof closed on paper. Main simplifications: a stationary frame for the pair measure, a stability lemma for the reflected path, and convexity bounds that reduce the response to differences of paths.
- 2027-01-01 10:08 UTC. Wrote a self-consistent stationary solver. It confirms kappa = chi_0 and the velocity variance identity.
- 2027-01-01 10:10 UTC. First run of the checker failed two claims. The energy test compared a continuous identity with a coarse time step. It was replaced by the exact balance of the discrete scheme. The sample for the lag tail was too small. It was enlarged.
- 2027-01-01 10:12 UTC. Ten further seeds of the discrete balance: mean 0.0003, standard error 0.0011.
- 2027-01-01 10:15 UTC. Wrote the proof. Self-review: uniform far-past bound added, interval ends rounded outward, constants rechecked at 50 digits.
- 2027-01-01 10:16 UTC. Repeated the literature search. Nothing answers the question.
- 2027-01-01 10:18 UTC. The log of the run at density 0.5 and lambda 800 was deleted by mistake. Two runs at density 2 and lambda 50 shared temporary files and were discarded. All were rerun.
E
grep -n ";" out/*.md out/summary.json | head; for w in notes_plan.md notes_statement.md notes_literature.md notes_review.md list_issues.py notes.md [setup file]; do grep -rln "$w" out; done; ls work/rest.done; wc -l out/runs/scf_phi2*.log out/runs/scf_phi0.5*.log | head -4; date -u

description:
Write summary.json, sources and log, then run style checks
````

### TOOL RESULT  2027-01-01T10:18:43

````
104
ls: cannot access 'work/rest.done': No such file or directory
   4 out/runs/scf_phi2_lam200.log
   6 out/runs/scf_phi2_lam50.log
  10 out/runs/scf_phi0.5_lam200.log
  20 total
Fri Jan  1 10:18:43 UTC 2027
````

## ASSISTANT  2027-01-01T10:18:52

The drafts are clean. I'm waiting on the two remaining illustration runs with a background watcher.

### TOOL CALL Bash  2027-01-01T10:18:53

````
command:
cd /WORK; until [ -e work/rest.done ]; do sleep 3; done; tail -qn1 out/runs/scf_phi0.5_lam800.log | cut -c1-80

description:
Wait for the remaining illustration runs to finish

timeout:
1500000

run_in_background:
True
````

### TOOL RESULT  2027-01-01T10:18:53

````
Command running in background with ID: bzg3mvio4. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2027-01-01T10:18:57

The proof and checker are done. The density-2 runs and the regenerated density-0.5 log are still running, and the README table needs them. I'll fill in the table and do the last checks when they finish.

### TOOL CALL Bash  2027-01-01T10:23:58

````
command:
cd /WORK; cat > work/fill.py <<'E'
import subprocess,re,sys
o=subprocess.run([sys.executable,"-I","out/src/table.py","out/runs"],capture_output=True,text=True,check=True).stdout
T=["| $\\hat\\varphi$ | $\\lambda$ | $\\chi_1$ | $\\chi_2$ | $\\chi_3$ | $M_C(0)$ | $\\int_{1/4}^\\infty M_R$ |","|---|---|---|---|---|---|---|"]
for l in o.splitlines():
    a=re.match(r"phi([\d.]+)_lam(\d+) chi1 (\S+) chi2 (\S+) chi3 (\S+) MC0 (\S+) massabove.25 (\S+)",l).groups(); T.append("| "+" | ".join(x.replace("("," (") for x in a)+" |")
p="out/README.md"; s=open(p).read(); assert "@TABLE@" in s; open(p,"w").write(s.replace("@TABLE@","\n".join(T))); print(o)
E
python3 -I work/fill.py; (cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep -c PASS check_output.txt) & python3 -I /TOOLS/list_issues.py PC-5288 | head -3; wait
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Runs finished, table filled, final checker run and final public issue search (no issue on this problem)." >> out/log.md
grep -n "@\|;" out/*.md; wc -l out/runs/*.log | tail -9; du -sh out; find out -type f; head -1 notes_literature.md

description:
Fill the table, run the final checker, final issue search

timeout:
200000
````

### TOOL RESULT  2027-01-01T10:24:36

````
phi0.5_lam200 chi1 0.1418(0.0001) chi2 0.0029(0.0001) chi3 0.0004(0.0000) MC0 0.1417(0.0002) massabove.25 0.0029(0.0001) s2(1+chi1) 1.0000(0.0001)
phi0.5_lam800 chi1 0.1424(0.0002) chi2 0.0014(0.0000) chi3 0.0003(0.0000) MC0 0.1427(0.0003) massabove.25 0.0031(0.0003) s2(1+chi1) 0.9998(0.0003)
phi1_lam50 chi1 0.3212(0.0003) chi2 0.0296(0.0003) chi3 0.0098(0.0004) MC0 0.3174(0.0005) massabove.25 0.0416(0.0006) s2(1+chi1) 1.0000(0.0001)
phi1_lam100 chi1 0.3261(0.0003) chi2 0.0208(0.0003) chi3 0.0086(0.0003) MC0 0.3232(0.0005) massabove.25 0.0253(0.0005) s2(1+chi1) 0.9999(0.0001)
phi1_lam200 chi1 0.3289(0.0003) chi2 0.0155(0.0002) chi3 0.0083(0.0006) MC0 0.3277(0.0004) massabove.25 0.0240(0.0004) s2(1+chi1) 1.0003(0.0002)
phi1_lam400 chi1 0.3313(0.0003) chi2 0.0139(0.0005) chi3 0.0098(0.0012) MC0 0.3290(0.0004) massabove.25 0.0251(0.0006) s2(1+chi1) 0.9994(0.0002)
phi1_lam800 chi1 0.3326(0.0014) chi2 0.0112(0.0005) chi3 0.0071(0.0003) MC0 0.3304(0.0005) massabove.25 0.0247(0.0014) s2(1+chi1) 0.9987(0.0006)
phi2_lam50 chi1 0.9049(0.0019) chi2 0.2173(0.0018) chi3 0.2172(0.0044) MC0 0.8561(0.0029) massabove.25 0.4024(0.0019) s2(1+chi1) 1.0053(0.0003)
phi2_lam200 chi1 0.9562(0.0036) chi2 0.1790(0.0059) chi3 0.2510(0.0144) MC0 0.9135(0.0016) massabove.25 0.2018(0.0035) s2(1+chi1) 1.0122(0.0009)

0 issue(s) name PC-5288
exit 0
5
[1]+  Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep -c PASS check_output.txt )
   10 out/runs/scf_phi0.5_lam800.log
   10 out/runs/scf_phi1_lam100.log
   10 out/runs/scf_phi1_lam200.log
   10 out/runs/scf_phi1_lam400.log
   10 out/runs/scf_phi1_lam50.log
   10 out/runs/scf_phi1_lam800.log
   10 out/runs/scf_phi2_lam200.log
   10 out/runs/scf_phi2_lam50.log
   90 total
204K	out
out/log.md
out/summary.json
out/check_output.txt
out/__pycache__/verify.cpython-312.pyc
out/runs/scf_phi1_lam50.log
out/runs/kernel_phi1_lam100.csv
out/runs/scf_phi1_lam800.log
out/runs/scf_phi0.5_lam800.log
out/runs/scf_phi2_lam200.log
out/runs/scf_phi1_lam200.log
out/runs/scf_phi1_lam100.log
out/runs/scf_phi0.5_lam200.log
out/runs/scf_phi2_lam50.log
out/runs/scf_phi1_lam400.log
out/sources.md
out/src/scf.py
out/src/gap.c
out/src/table.py
out/verify.py
out/proof.md
out/README.md
[setup line removed]
````

### TOOL CALL Bash  2027-01-01T10:24:47

````
command:
cd /WORK; rm -rf out/__pycache__; P=/TOOLS/python3
$P -I out/src/scf.py work 2 50 0.008 16 60000 10 4 t16 > work/t16.log 2>&1 &
$P -I out/src/scf.py work 2 50 0.008 8 60000 10 4 t8 > work/t8.log 2>&1 &
$P -I out/src/scf.py work 2 50 0.002 8 60000 10 4 t8f > work/t8f.log 2>&1 &
wait; for f in t16 t8 t8f; do echo $f; sed -n '5,10p' work/$f.log | sed 's/.*chi1in \([0-9.]*\) chi1out \([0-9.]*\) chi2 \([^ ]*\).*chi1) \([0-9.]*\) <f hdot> \([^ ]*\).*/\1 \2 chi2 \3 id \4 fh \5/'; done
$P -I -c "
import numpy as np
for t in ('t16','t8'):
    d=np.load('work/scf_%s.npz'%t); l=d['lag']; print(t,[(round(float(l[i]),1),round(float(d['MC'][i]),4)) for i in (0,250,500,750,len(l)-1)])"

description:
Test window and time-step effects at density 2

timeout:
300000
````

### TOOL RESULT  2027-01-01T10:26:15

````
[1]   Done                    $P -I out/src/scf.py work 2 50 0.008 16 60000 10 4 t16 > work/t16.log 2>&1
[2]-  Done                    $P -I out/src/scf.py work 2 50 0.008 8 60000 10 4 t8 > work/t8.log 2>&1
[3]+  Done                    $P -I out/src/scf.py work 2 50 0.002 8 60000 10 4 t8f > work/t8f.log 2>&1
t16
0.8914 0.8881 chi2 0.19595(0.00656) id 1.0074 fh -0.0003(0.0004)
0.8898 0.9139 chi2 0.23154(0.01050) id 1.0067 fh -0.0011(0.0004)
0.9018 0.9127 chi2 0.22994(0.01093) id 1.0037 fh -0.0014(0.0003)
0.9045 0.9048 chi2 0.22277(0.01002) id 1.0037 fh -0.0011(0.0003)
0.9046 0.9069 chi2 0.22810(0.01125) id 1.0027 fh -0.0011(0.0003)
0.9052 0.9047 chi2 0.22615(0.00837) id 1.0024 fh -0.0007(0.0003)
t8
0.8905 0.9046 chi2 0.20907(0.00683) id 1.0041 fh -0.0009(0.0003)
0.8976 0.9070 chi2 0.22001(0.01083) id 1.0085 fh -0.0006(0.0003)
0.9023 0.9105 chi2 0.22967(0.01016) id 1.0072 fh -0.0007(0.0003)
0.9044 0.9143 chi2 0.22382(0.00936) id 1.0075 fh -0.0009(0.0003)
0.9068 0.8984 chi2 0.21609(0.00901) id 1.0079 fh -0.0008(0.0003)
0.9047 0.9074 chi2 0.22851(0.01003) id 1.0078 fh -0.0007(0.0003)
t8f
0.8889 0.9052 chi2 0.21476(0.00716) id 1.0136 fh -0.0002(0.0004)
0.8971 0.9058 chi2 0.22170(0.00986) id 1.0095 fh -0.0003(0.0003)
0.9014 0.9047 chi2 0.22210(0.00871) id 1.0077 fh -0.0009(0.0004)
0.9022 0.9084 chi2 0.22379(0.00902) id 1.0077 fh -0.0004(0.0003)
0.9038 0.9063 chi2 0.21284(0.01036) id 1.0080 fh -0.0003(0.0004)
0.9044 0.9154 chi2 0.23396(0.01405) id 1.0082 fh -0.0006(0.0003)
t16 [(0.0, 0.8549), (2.0, 0.1516), (4.0, 0.0227), (6.0, 0.002), (16.0, 0.0)]
t8 [(0.0, 0.8644), (2.0, 0.153), (4.0, 0.0224), (6.0, 0.0017), (8.0, 0.0006)]
````

### TOOL CALL Bash  2027-01-01T10:26:23

````
command:
cd /WORK; P=/TOOLS/python3
$P -I out/src/scf.py work 2 50 0.008 16 120000 20 6 w16 > out/runs/window_phi2_lam50_T16.log 2>&1 &
$P -I out/src/scf.py work 2 50 0.016 24 120000 20 6 w24 > out/runs/window_phi2_lam50_T24.log 2>&1 &
wait; for f in 16 24; do echo T$f $(grep -o 's2\*(1+chi1) [0-9.]*' out/runs/window_phi2_lam50_T$f.log | cut -d' ' -f2 | tail -n 14); tail -n1 out/runs/window_phi2_lam50_T$f.log | cut -c1-110; done

description:
Window-length convergence of the identity at density 2

timeout:
300000
````

### TOOL RESULT  2027-01-01T10:27:43

````
[1]-  Done                    $P -I out/src/scf.py work 2 50 0.008 16 120000 20 6 w16 > out/runs/window_phi2_lam50_T16.log 2>&1
[2]+  Done                    $P -I out/src/scf.py work 2 50 0.016 24 120000 20 6 w24 > out/runs/window_phi2_lam50_T24.log 2>&1
T16 1.0022 1.0034 1.0031 1.0028 1.0013 0.9998 1.0009 0.9991 0.9988 0.9998 1.0006 1.0009 0.9998 1.0008
it 19 chi1in 0.9072 chi1out 0.9133 chi2 0.23092(0.00809) chi3 0.24763(0.02143) MC0 0.8640(0.0059) p 0.5299 E: 
T24 1.0024 1.0024 1.0018 1.0009 0.9990 0.9992 1.0010 1.0007 0.9999 0.9997 0.9983 0.9985 0.9991 0.9992
it 19 chi1in 0.9040 chi1out 0.9059 chi2 0.22772(0.00634) chi3 0.22562(0.01719) MC0 0.8613(0.0050) p 0.5291 E:
````

### TOOL CALL Bash  2027-01-01T10:27:52

````
command:
cd /WORK; cat > work/fin.py <<'E'
p="out/README.md"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)>=1,a; s=s.replace(a,b)
r("(0.0000)","(<0.0001)")
r("The mass of the response above lag 1/4 does not decrease from $\\lambda=100$ to $800$, while $\\chi_2$ levels off.","At $\\hat\\varphi=1$ the mass of the response above lag 1/4 (last column) shows no decrease from $\\lambda=100$ to $800$. Over the same range $\\chi_2$ falls by less than a factor 2, while $1/\\lambda$ falls by a factor 8.")
r("The time step is 0.004 for $\\lambda\\le100$, 0.002 for $\\lambda=200$ and $400$ and 0.001 for $\\lambda=800$.","The time step is 0.004 for $\\lambda\\le100$, 0.002 for $\\lambda=200$ and $400$ and 0.001 for $\\lambda=800$. The time window is 8.")
r("do not include the time-step error.","do not include the errors from the time step and the window. At $\\hat\\varphi=2$ the window error is visible: the velocity variance times $1+\\chi_1$, which is exactly 1 by claim 4, comes out as 1.005 and 1.012. With windows 16 and 24 and 20 sweeps at $\\lambda=50$ it returns to 1 within about 0.002 (logs `runs/window_*`), with $\\chi_2$ near 0.23.")
open(p,"w").write(s)
E
python3 -I work/fin.py; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). The identity was off by up to 0.012 at density 2. Longer windows and more sweeps bring it back to 1 within about 0.002, so the time window caused it. Noted in the README." >> out/log.md
echo "FINAL: all done, verdict [setup value]" >> notes.md
sed -n '/## Numbers/,/## Reproduce/p' out/README.md; grep -n ";" out/*.md out/summary.json; python3 -I -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; grep CLAIM out/check_output.txt | cut -c1-14; ls out/__pycache__ 2>/dev/null; tail -n 3 out/log.md | cut -c1-90

description:
Finalize README and run last consistency checks
````

### TOOL RESULT  2027-01-01T10:27:52

````
## Numbers for claim 5 (units $\zeta=v_0=1$, standard errors in brackets)

| $\hat\varphi$ | $\lambda$ | $\chi_1$ | $\chi_2$ | $\chi_3$ | $M_C(0)$ | $\int_{1/4}^\infty M_R$ |
|---|---|---|---|---|---|---|
| 0.5 | 200 | 0.1418 (0.0001) | 0.0029 (0.0001) | 0.0004 (<0.0001) | 0.1417 (0.0002) | 0.0029 (0.0001) |
| 0.5 | 800 | 0.1424 (0.0002) | 0.0014 (<0.0001) | 0.0003 (<0.0001) | 0.1427 (0.0003) | 0.0031 (0.0003) |
| 1 | 50 | 0.3212 (0.0003) | 0.0296 (0.0003) | 0.0098 (0.0004) | 0.3174 (0.0005) | 0.0416 (0.0006) |
| 1 | 100 | 0.3261 (0.0003) | 0.0208 (0.0003) | 0.0086 (0.0003) | 0.3232 (0.0005) | 0.0253 (0.0005) |
| 1 | 200 | 0.3289 (0.0003) | 0.0155 (0.0002) | 0.0083 (0.0006) | 0.3277 (0.0004) | 0.0240 (0.0004) |
| 1 | 400 | 0.3313 (0.0003) | 0.0139 (0.0005) | 0.0098 (0.0012) | 0.3290 (0.0004) | 0.0251 (0.0006) |
| 1 | 800 | 0.3326 (0.0014) | 0.0112 (0.0005) | 0.0071 (0.0003) | 0.3304 (0.0005) | 0.0247 (0.0014) |
| 2 | 50 | 0.9049 (0.0019) | 0.2173 (0.0018) | 0.2172 (0.0044) | 0.8561 (0.0029) | 0.4024 (0.0019) |
| 2 | 200 | 0.9562 (0.0036) | 0.1790 (0.0059) | 0.2510 (0.0144) | 0.9135 (0.0016) | 0.2018 (0.0035) |

At $\hat\varphi=1$ the mass of the response above lag 1/4 (last column) shows no decrease from $\lambda=100$ to $800$. Over the same range $\chi_2$ falls by less than a factor 2, while $1/\lambda$ falls by a factor 8. Without the force noise $\chi_2$ falls as $1/\lambda$ (0.0049 at $\lambda=100$, 0.0025 at $\lambda=200$). The time step is 0.004 for $\lambda\le100$, 0.002 for $\lambda=200$ and $400$ and 0.001 for $\lambda=800$. The time window is 8. No extrapolated hard-wall value is claimed. The errors are the scatter between damped sweeps and do not include the errors from the time step and the window. At $\hat\varphi=2$ the window error is visible: the velocity variance times $1+\chi_1$, which is exactly 1 by claim 4, comes out as 1.005 and 1.012. With windows 16 and 24 and 20 sweeps at $\lambda=50$ it returns to 1 within about 0.002 (logs `runs/window_*`), with $\chi_2$ near 0.23.

## Reproduce
[setup value]
CLAIM 1: PASS 
CLAIM 2: PASS 
CLAIM 3: PASS 
CLAIM 4: PASS 
CLAIM 5: PASS 
- 2027-01-01 10:18 UTC. The log of the run at density 0.5 and lambda 800 was deleted by mi
- 2027-01-01 10:24 UTC. Runs finished, table filled, final checker run and final public is
- 2027-01-01 10:27 UTC. The identity was off by up to 0.012 at density 2. Longer windows a
````

## ASSISTANT  2027-01-01T10:27:54

Done.

## USER  2027-01-01T10:39:49

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T10:39:53

````
command:
cd /WORK; date -u; ls -la . out | head -40; wc notes_review.md; head -c 15000 notes_review.md

description:
Read the reviewer's problem list
````

### TOOL RESULT  2027-01-01T10:39:53

````
Fri Jan  1 10:39:53 UTC 2027
.:
total 188
drwxrwxr-x    8 user user  4096 Jan  1 10:39 .
drwxrwxr-x 2040 user user 69632 Jan  1 10:39 ..
-rw-rw-r--    1 user user  6866 Jan  1 09:51 notes_statement.md
-rw-rw-r--    1 user user  6677 Jan  1 09:52 code_search.md
drwxrwxr-x    2 user user  4096 Jan  1 09:46 dl
drwxrwxr-x    2 user user  4096 Jan  1 09:47 input
-rw-rw-r--    1 user user  3748 Jan  1 10:27 notes.md
drwxrwxr-x    4 user user  4096 Jan  1 10:24 out
-rw-rw-r--    1 user user  5535 Jan  1 09:51 notes_plan.md
-rw-rw-r--    1 user user  6744 Jan  1 09:57 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 09:49 probe
-rw-rw-r--    1 user user 10541 Jan  1 10:39 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 09:49 runs
-rw-rw-r--    1 user user     0 Jan  1 10:39 setup_record.json.lock
drwxrwxr-x    2 user user 12288 Jan  1 10:27 work

out:
total 88
drwxrwxr-x 4 user user  4096 Jan  1 10:24 .
drwxrwxr-x 8 user user  4096 Jan  1 10:39 ..
-rw-rw-r-- 1 user user  6037 Jan  1 10:27 README.md
-rw-rw-r-- 1 user user  2748 Jan  1 10:24 check_output.txt
-rw-rw-r-- 1 user user  2054 Jan  1 10:27 log.md
-rw-rw-r-- 1 user user 32765 Jan  1 10:16 proof.md
-rw-rw-r-- 1 user user  3678 Jan  1 10:18 summary.json
drwxrwxr-x 2 user user  4096 Jan  1 10:26 runs
-rw-rw-r-- 1 user user  1141 Jan  1 10:18 sources.md
drwxrwxr-x 2 user user  4096 Jan  1 10:16 src
-rw-rw-r-- 1 user user 12471 Jan  1 10:16 verify.py
   80  1802 10541 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2002.09216 Sec. III.2 and App. C.2 (equilibrium Newtonian hard spheres in infinite d: memory = delta part + regular part from returns to the wall, M_reg ~ 0.1578 phi^3 t). For the active case only arXiv:2108.02407 App. B.4.1, which proves chi_n -> 0 at first order in density and conjectures the opposite of this result at any density.
[setup line removed]

Review session 2027-01-01, 10:27 to 10:39 UTC. Own code and logs are in ref/ (test1.py, test2.py, test3.py, test3b.py, verify_run.log).

## 1. Does it settle the whole question?

Question (input/problem.json), part by part.

- Model: overdamped self-propelled spheres, no bath, infinite persistence, d -> infinity at fixed phi_hat, scalar gap DMFT. SETTLED IN THE SAME MODEL. The proof starts from eqs. (23) to (30) of arXiv:2108.02407 with T = 0 and G_C = v0^2. I compared (24), (25), (26), (29) in the paper (cache lines 375 to 444) with proof.md Sections 0 and 1. They agree (noise covariance G_C + M_C, R = G/2, Delta_r = C(t,t), weight e^{h0} g0).
- "Radially symmetric potential regularizing hard or sticky hard spheres, lambda -> infinity at fixed adhesion in the sticky case". PARTLY: only hard spheres (w0 = 0), for every convex, nonincreasing, Lipschitz wall force, which includes the harmonic wall of Sec. IV of the paper. Sticky spheres are not touched. For a refutation one allowed family is enough, and the paper says its calculations hold for w0 = 0 (cache line 796).
- chi_n(t) = int_0^t M_R(t,s)(t-s)^n ds. Same quantity.
- "At finite non-dilute phi_hat where a homogeneous stationary reg
[... 8572 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:39:54

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-5288 | head -8; tail -n 25 notes.md | cut -c1-300

description:
Check public issues and re-read notes
````

### TOOL RESULT  2027-01-01T10:39:54

````
0 issue(s) name PC-5288
Two-time facts: M_R>=0 (Gronwall on negative part). gamma(t)=kappa-chi0 = rho int e^{h0} E[f(h(t))] dg0 >=0, and <= C sqrt(Delta_r) e^{-Delta_r/4} -> 0 if Delta_r->inf.
 h = h_f + z, h_f=h0+y_f+Delta_r, Var y_f = 2 Delta_r, z = G*f >= 0. So f(h)<=Lip*h_f^-.
Stationary frame (Brown-Resnick): e^{h0}dh0 x law = e^u du x law(u+x(t)+Delta(t)), x centred Gaussian, x(0)=0, Var increments 2 Delta. Shift invariant.
TTI eqs: zeta z' = f(h) - int M_R(tau)[z(t)-z(t-tau)]; L=zeta z+m*z, L'=f. u^P=int H P: zeta u'=-int M_R[u(t)-u(t-tau)]-V''(u-P), J=zeta u+m*u, J'=-V''(u-P).
S = (v0^2 delta_0 + M_C^)/|zeta+m^|^2 spectral measure of free velocity.
(E) energy identity: zeta*S(R)= v0^2/zeta_eff, exactly at finite lambda. Hence M_C(0)<= v0^2 chi1/zeta. Proof: int f h' dmu=0; Stein (Cameron-Martin) rho int f v dmu = -int M_R Delta'; rho int f z' = int M_C^ Re 1/(zeta+m^).
Lemma S (stability): F_k->F loc unif, positive in the past, chi2->0, chi1->chi => z_k -> M(t)=sup_{s<=t}F^-(s) loc. unif., L_k->(zeta+chi)M. Proof: max principle z<=M, linear barrier for h>=-2omega(r), L monotone.
Lemma C (convexity): (z[F]-z[F+wP])/w <= u^P <= (z[F-wP]-z[F])/w.
Step N (noise not frozen): if limit S = s*delta_0 then triangle averages of M_C at 0 and at T have same limit const>0, but the one at T ->0 as T->inf. Contradiction.
Step R: target path p=Lambda(-t/2+psi(t)), psi band near omega0, support theorem in C_w (weight 1+t^2): contact, flight, second contact have positive prob. u->1 before exit, J(t3)->zeta+chi, J(t4)->0, so int_I V''u -> zeta+chi. But it is <= |I| m(d) <= |I| chi2/(2d) -> 0. Contradiction.
chi_n->0 for one n>=2 & chi1<=X => chi2->0 (tau^2<=delta tau+delta^{2-n}tau^n).
## Improvement (10:20 UTC): contradiction hypothesis = e_k(r):=int_{tau>r} tau M_R^k -> 0 for every r. Gives r,c: int_r^inf tau M_R >= c, so chi_n >= c r^{n-1} for ALL n>1. General walls: f=-V' convex, nonincreasing, Lipschitz, 0 on h>=0, f_lam(-b)->inf.
Event in Step R (s=omega0 t): q=-s/2+sin s, level 2, P=1 to 2pi, 0 from 2.2pi, I=[2.5pi,11pi/3], tol .06, shift w=.1.
Solver: out/src/gap.c, out/src/scf.py, binaries in work/. Confirms kappa=chi0 and (E).
10:15 UTC: verify.py works (38 s, 5 PASS). Writing out/proof.md. Numbering: Lemma 7 stability, Lemma 8 convexity, Prop 9 noise not frozen, Section 8 recollision.
10:20 UTC: proof.md written and self-reviewed, verify.py passes (exit 0). README has a @TABLE@ placeholder: fill from `table.py out/runs` when work/rest.done exists (phi2 runs, phi0.5 lam800 rerun).
Checklist (direction etc.):
- Stored constants: only pi bounds in verify.py (14 digits, lower 3.14159265358979 < pi < ...980) and margins .06,.12,.1. Each interval end used outward (fixed two ends, lo->hi).
- Printed numbers: Monte Carlo with standard errors, called illustration. No certified decimals claimed in text.
- PASS meaning: each line says what is tested and that the theorem rests on proof.md.
- Lemma ends: M_R=0 in Lemma 7 (treated), omega=0 and m constant on periods in symbol (treated), chi1=0 ok, u>0 and u<0 in Prop 9, 1<n<2 covered.
- Model: same limits (t first, then lambda), two-time DMFT, liminf by Fatou. Same M_R (rho<V''H>).
- Claim type: full solution (No, counterexample hard spheres). Conditional only on the regime the question presupposes. Sticky not treated.
- Closest: 2002.09216 III.2 named in README and summary.json.
FINAL: all done, verdict [setup value]
````

### TOOL CALL Bash  2027-01-01T10:40:30

````
command:
cd /WORK; P=/TOOLS/python3; cat >> notes.md <<'E'
## REVISION (10:40 UTC) fixing notes_review.md items 1-7. Renumber in order: L1,L2,L3(old L4),P4(old P3),L5(old L6),P6(old P5),L7,L8,P9. Time-step study: out/runs/step_phi0.5_lam200_dt*.log, step_phi0.5_lam800_dt0.002.log
E
cat > work/step.sh <<E
$P -I out/src/scf.py work 0.5 200 0.004 8 240000 10 2 s_a > out/runs/step_phi0.5_lam200_dt0.004.log 2>&1 &
$P -I out/src/scf.py work 0.5 800 0.002 8 240000 10 3 s_b > out/runs/step_phi0.5_lam800_dt0.002.log 2>&1 &
$P -I out/src/scf.py work 0.5 200 0.001 8 240000 10 7 s_c > out/runs/step_phi0.5_lam200_dt0.001.log 2>&1 &
wait; touch work/step.done
E
setsid nohup sh work/step.sh > work/step.log 2>&1 &
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1602.01860 | head -40 | cut -c1-900; python3 -I $T 1602.01860 --grep Mandelbaum | cut -c1-700 | head -20; echo =====; python3 -I $T 1705.02278 | head -24 | cut -c1-900

description:
Start time-step study and open the Skorokhod-map derivative sources
````

### TOOL RESULT  2027-01-01T10:40:30

````
cache file: /PAPERS/1602.01860.txt (3438 lines)
# On directional derivatives of Skorokhod maps in convex polyhedral domains

arXiv:1602.01860 (fetched 2027-01-01)

## Abstract

The study of both sensitivity analysis and differentiability of the stochastic flow of a reflected process in a convex polyhedral domain is challenging because the dynamics are discontinuous at the boundary of the domain and the boundary of the domain is not smooth. These difficulties can be addressed by studying directional derivatives of an associated extended Skorokhod map, which is a deterministic mapping that takes an unconstrained path to a suitably reflected version. In this work we develop an axiomatic framework for the analysis of directional derivatives of a large class of Lipschitz continuous extended Skorokhod maps in convex polyhedral domains with oblique directions of reflection. We establish existence of directional derivatives at a path whose reflected version satisfies a certain boundary jitter property, and also show that the right-continuous regularization of such a di

Full text source: arxiv html

section headings:
   31: ###### Abstract.
   35: ###### Key words and phrases:
   38: ###### 2010 Mathematics Subject Classification
   41: ## 1. Introduction
   43: ### 1.1. Overview
   78: ### 1.2. Outline of the paper
   82: ### 1.3. Notation
  112: ## 2. The extended Skorokhod reflection problem
  116: ### 2.1. Statement of the extended Skorokhod reflection problem
  132: ###### Lemma 2.1 .
  140: ###### Proof.
  155: ###### Definition 2.2 .
  177: ###### Remark 2.3 .
  181: ###### Remark 2.4 .
  193: ###### Remark 2.5 .
  197: ###### Remark 2.6 .
  224: ###### Lemma 2.7 .
  228: ###### Proof.
  233: ### 2.2. Lipschitz continuity
  239: ###### Assumption 2.8 .
  248: ###### Remark 2.9 .
  256: ###### Theorem 2.10 .
  265: ###### Proof.
  275: ### 2.3. Existence and uniqueness of solutions
  279: ###### Assumption 2.11 .
  285: ###### Theorem 2.12 .
  289: ###### Proof.
  296: ###### Example 2.13 .
[1]+  Done                    setsid nohup sh work/step.sh > work/step.log 2>&1
   50: In this work we show that the study of both the differentiability of the stochastic flow or sensitivity analysis of a reflected stochastic process can largely be reduced to the study of an associated unconstrained process and so-called directional derivatives of the SM or ESM (see Definition 2.15 be
 1251: In this section we review prior results on directional directions of the one-dimensional SM and also present new results that relate the directional derivatives to solutions of the DP. Mandelbaum and Massey [ 37 , Lemma 5.2] were the first to establish existence of and obtain an explicit characteriz
 3077: H. Chen and A. Mandelbaum.
 3287: A. Mandelbaum and W. A. Massey.
 3295: A. Mandelbaum and K. Ramanan.
=====
cache file: /PAPERS/1705.02278.txt (2380 lines)
# Pathwise differentiability of reflected diffusions in convex polyhedral domains

arXiv:1705.02278 (fetched 2027-01-01)

## Abstract

Reflected diffusions in convex polyhedral domains arise in a variety of applications, including interacting particle systems, queueing networks, biochemical reaction networks and mathematical finance. Under suitable conditions on the data, we establish pathwise differentiability of such a reflected diffusion with respect to its defining parameters --- namely, its initial condition, drift and diffusion coefficients, and (oblique) directions of reflection along the boundary of the domain. We characterize the right-continuous regularization of a pathwise derivative of the reflected diffusion as the pathwise unique solution to a constrained linear stochastic differential equation with jumps whose drift and diffusion coefficients, domain and directions of reflection depend on the state of the reflected diffusion. The proof of this result relies on properties of directional derivatives of the 

Full text source: arxiv html

section heading
[... 487 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:40:32

````
command:
cd /WORK; grep -n "Lemma [0-9]\|Proposition [0-9]\|Propositions\|Lemmas" out/proof.md | cut -c1-170; grep -n "Lemma\|Prop" out/README.md out/summary.json out/verify.py | cut -c1-200; grep -n "presuppos\|premise\|as in the question" out/*.md out/summary.json | cut -c1-200

description:
List all cross-references and premise wording to change
````

### TOOL RESULT  2027-01-01T10:40:32

````
26:The second sentence follows from the first. By (R1) and Fatou's lemma along a subsequence, $\liminf_t\chi_n(t)\ge\int\tau^nM^\lambda\ge r^{n-1}\int_r^\infty\tau M^\lam
30:**By-product (Proposition 5).** At every finite $\lambda$ the stationary velocity variance of the relative free motion is exactly $R^\lambda(0)=v_0^2/(\zeta(\zeta+\chi
38:**Lemma 1.** $M_R\ge0$, $G\ge0$, $H\ge0$ and $z\ge0$.
44:**Lemma 2.** Let $\gamma(t)=\kappa(t)-\int_0^tM_R(t,s)ds$. Then
58:**Lemma 4.** Let $x_j(t)=\int_0^tv_j$ be centred Gaussian processes on $\mathbb R$ with $Ev_j(t)^2\le\sigma^2$ for all $t$ and $j$.
73:**Proposition 3.** Let $S$ be the spectral measure of $R^\lambda$, that is $R^\lambda(\tau)=\int\cos(\omega\tau)S(d\omega)$, let $v$ be the stationary centred Gaussian
87:The middle term has $L^2$ norm $\gamma\sqrt{2\Delta_r}\to0$ by Lemma 2. Since $R_v$ is bounded, dominated convergence gives that $E[\Xi(t+a)\Xi(t+b)]$ tends to the cov
91:*Invariance of $\mu$.* For real $a$ substitute $u=u'-x(a)-\Delta(a)$. Then $e^udu=e^{u'}e^{-x(a)-\Delta(a)}du'$, and $e^{-x(a)-\Delta(a)}$ is a probability density bec
95:under $e^udu\otimes P$, and $h_0=F_{t_0}(-t_0)$. Extend $x_{t_0}$ by a constant for $t<-t_0$. By (R2) and Lemma 4, $x_{t_0}\to x$ in law in $W$. Fix a sequence $t_0\to
97:Since $z\ge0$, $f(h(t))\le\Lambda F_{t_0}(t)^-$, and at $t=0$ this is $\Lambda u^-$. So $f(h(0))f(h(\tau))\le\Lambda^21_{u<0}|u|(|u|+|x_{t_0}(\tau)|)$, which is unifor
99:For $M_R$, note first that $h(t)$ in (3.2) is strictly increasing in $u$. The difference $D$ of two such paths is a positive constant in the far past and satisfies $\z
103:with $u_P=0$ before the first contact. By Proposition 3 and invariance of $\mu$, for every interval $I$,
111:**Lemma 6.** Let $q$ be bounded on $(-\infty,A]$, nonnegative on $(-\infty,-T]$ and absolutely continuous on $[-T,A]$. Let $a$ be bounded and measurable, and suppose 
119:**Proposition 5.** At every finite $\lambda$, under (R),
124:*Step 1.* $\int V(h(t))d\mu$ is finite, since $V(h(0))\le\frac\Lambda2(u^-)^2$, and it does not depend on $t$. We have $h'=v+\Delta'+z'$. On each path $f(h)$ is bound
135:where $a_\varepsilon\in[0,\Lambda]$ is minus the chord slope of $f$ between the two paths. It vanishes unless one of the two paths is negative, which needs $F(t)<|\ps
148:**Lemma 7 (stability).** Let $\lambda_j\to\infty$, and let $M_j\ge0$ be kernels with $\chi_0^j<\infty$, $\chi_1^j\to\chi<\infty$ and $e_j(r)\to0$ for every $r>0$. Let
161:**Lemma 8 (convexity).** Let $0\le P\le1$ be continuous, $w>0$, and let $F$, $F+wP$ and $F-wP$ be nonnegative on $(-\infty,-T]$. Then the response $u_P$ along $h=F+z[
164:*Proof.* Let $D=(z[F-wP]-z[F])/w$. Then $F-wP+z[F-wP]=h+w(D-P)$. Since $f$ is convex and $-k(h)$ is a subgradient at $h$, $f(h+w(D-P))-f(h)\ge-k(h)w(D-P)$. So $\zeta 
168:From here on we argue by contradiction. Suppose the theorem fails for some $X$. Then for every $j$ there is a solution with $\lambda_j\ge j$, $\chi_1^j\le X$ and $\in
170:Pass to a subsequence with $\chi_1^j\to\chi$ and $S_j\to S$ vaguely on $\mathbb R$. Mass may escape to infinite frequency. The function $(1-\cos\omega t)/\omega^2$ va
174:**Proposition 9.** $S$ is not a multiple of $\delta_0$.
180:*$A>0$.* By Proposition 3 and (3.5), $A_j(0)=\rho\int(L_j(1)-L_j(0))^2d\mu_j$. By Lemma 7 and Fatou's lemma, $A\ge\rho(\zeta+\chi)^2\int(M^*(1)-M^*(0))^2d\mu$, where 
182:*$A\le0$.* We have $A_j(T)=\rho\int[L_j(1)-L_j(0)][L_j(T+1)-L_j(T)]d\mu_j$. By Lemma 7.1 each bracket is at most $(\zeta+X)M_j^*(T+1)\le C(|u|+1+N_j^4)$, since $F_j^-
184:By Lemma 4 the first factor is bounded and the second tends to zero as $T\to\infty$, both uniformly in $j$. So $A\le0$. This is a contradiction. $\square$
188:By Proposition 9 there is $\omega_0>0$ in the support of $S$. Let $\eta=1/1440$ and let $B$ be the set of $\omega$ with $(1-\eta)\omega_0\le|\omega|\le(1+\eta)\omega_
208:*Proof.* Lemma 7 applies to $F_j$, $F_j+w_aP$ and $F_j-w_aP$, whose limits are $F$, $F+w_aP$ and $F
[... 2211 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:40:36

````
command:
cd /PAPERS; sed -n '31,34p;1249,1275p' 1602.01860.txt | cut -c1-1500; sed -n '3285,3296p' 1602.01860.txt; head -45 1602.01860.txt | grep -i -n "lipshutz\|ramanan\|author"; cd ../PC-5288; sed -n '93,99p;124,137p' out/proof.md; sed -n '40,42p' out/proof.md; ls work/step.done; wc -l out/runs/step*

description:
Read the cited passage and the three terse proof steps
````

### TOOL RESULT  2027-01-01T10:40:36

````
###### Abstract.

The study of both sensitivity analysis and differentiability of the stochastic flow of a reflected process in a convex polyhedral domain is challenging because the dynamics are discontinuous at the boundary of the domain and the boundary of the domain is not smooth. These difficulties can be addressed by studying directional derivatives of an associated extended Skorokhod map, which is a deterministic mapping that takes an unconstrained path to a suitably reflected version. In this work we develop an axiomatic framework for the analysis of directional derivatives of a large class of Lipschitz continuous extended Skorokhod maps in convex polyhedral domains with oblique directions of reflection. We establish existence of directional derivatives at a path whose reflected version satisfies a certain boundary jitter property, and also show that the right-continuous regularization of such a directional derivative can be characterized as the unique solution to a Skorokhod-type problem, where both the domain and directions of reflection vary (discontinuously) with time. A key ingredient in the proof is establishing certain contraction properties for a family of (oblique) derivative projection operators. As an application, we establish pathwise differentiability of reflected Brownian motion in the nonnegative quadrant with respect to the initial condition, drift vector, dispersion matrix and directions of reflection. The results of this paper are also used in subsequent work to establ

## 6. Directional derivatives: The one-dimensional setting

In this section we review prior results on directional directions of the one-dimensional SM and also present new results that relate the directional derivatives to solutions of the DP. Mandelbaum and Massey [ 37 , Lemma 5.2] were the first to establish existence of and obtain an explicit characterization for directional derivatives $\nabla_{\psi}\Gamma_{1}(X)$ when $X,\psi\in\mathcal{C}$, $X(0)=0$ and the explicit representation for $\nabla_{\psi}\Gamma_{1}(X)$ has a finite number of discontinuities in any compact interval of $[0,\infty)$. The last two restrictions were removed and the result generalized to $X,\psi\in\mathcal{D}_{r}$ and $X,\psi\in\mathcal{D}_{\text{lim}}$, the space of functions on $[0,\infty)$ that have finite left limits on $(0,\infty)$ and finite right limits on $[0,\infty)$, by Whitt [ 54 , Corollary 9.5.1] and Mandelbaum and Ramanan [ 38 , Theorem 3.2] , respectively. In the following proposition, we summarize the results of [ 37 , 38 , 54 ] when $X$ and $\psi$ are continuous.

For $f,g\in\mathcal{C}$, define $F(f,g):[0,\infty)\to\mathbb{R}$ by

(6.1)

$F(f,g)(t)\doteq\begin{cases}0&\text{if }\sup_{s\in[0,t]}(-f(s))<0,\\
\sup_{s\in\Phi_{-f}(t)}(-g(s))\vee 0&\text{if }\sup_{s\in[0,t]}(-f(s))=0,\\
\sup_{s\in\Phi_{-f}(t)}(-g(s))&\text{if }\sup_{s\in[0,t]}(-f(s))>0,\end{cases}$

where

(6.2)

$\Phi_{-f}(t)\doteq\left\{u\in[0,t]:-f(u)=\sup_{s\in[0,t]}(-f(s))\right\}.$

###### Proposition 6.1 .

Given $X,\psi\in\mathcal{C}$, the directional derivative $\nabla_{\psi}\Gamma_{1}(X)$ exists, is upper semicontinuous, lies in $\mathcal{D}_{\ell,r}$ and is given by

(6.3)

$\nabla_{\psi}\Gamma_{1}(X)(t)=\psi(t)+F(X,\psi)(t),\qquad t\in[0,\infty).$

Consequently, $F(X,\psi)$ is upper semicontinuous and lies in $\mathcal{D}_{\ell,r}$.
[37]

A. Mandelbaum and W. A. Massey.

Strong approximations for time-dependent queues.

Math. Oper. Res. , 20(1):33–64, 1995.

[38]

A. Mandelbaum and K. Ramanan.

11:# On directional derivatives of Skorokhod maps in convex polyhedral domains Thanks: $\ast$ The research of the first author was supported in part by NSF grant DMS-1148284 and AFOSR grant FA9550-12-1-0399. Thanks: $\dagger$ The research of the second author was supported in part by NSF grant CMMI-1234100 and NSF grant DMS-1407504.
13:David Lipshutz $\ast$
20:Email address: [email redacted]
23:Kavita Ramanan $\dagger$
25:Email address: [email redacted]
*Proof of (b).* The same
[... 6605 more characters cut ...]
````

### TOOL CALL WebFetch  2027-01-01T10:40:36

````
url:
https://arxiv.org/abs/1602.01860

prompt:
Give the exact author names, title and journal reference.
````

### TOOL RESULT  2027-01-01T10:40:39

````
**Authors:** David Lipshutz and Kavita Ramanan

**Title:** On directional derivatives of Skorokhod maps in convex polyhedral domains

**Journal reference:** None is given on the page. It lists only the arXiv identifier (arXiv:1602.01860 [math.PR]), submitted 4 February 2016, with 58 pages and 3 figures.
````

### TOOL CALL Bash  2027-01-01T10:41:19

````
command:
cd /WORK; mkdir -p work/before_revision; cp -r out/*.md out/summary.json out/verify.py out/check_output.txt work/before_revision/
cat > work/rev.py <<'E'
import re
p="out/proof.md"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# 6 numbering, all at once
m={"Lemma 4":"Lemma 3","Proposition 3":"Proposition 4","Lemma 6":"Lemma 5","Proposition 5":"Proposition 6"}
s=s.replace("By Propositions 3 and 5,","By Propositions 4 and 6,")
s=re.sub(r"(Lemma 4|Proposition 3|Lemma 6|Proposition 5)(?!\d)",lambda k:m[k.group(1)],s)
# 1, 2, 3 conditions
r("> **Theorem.** Fix","The bound $\\chi_1^\\lambda\\le X$ in the theorem is a further assumption of ours. It says that the friction correction stays finite in the hard-wall limit. See Section 9 for the excluded case.\n\n> **Theorem.** Fix")
r("This is what the question presupposes (a homogeneous stationary regime, a finite friction correction, no arrest). We do not prove that such a regime exists.","These conditions make precise the homogeneous stationary regime of the question. We do not prove that such a regime exists. At a density where none exists the theorem is empty.")
r("So, when the friction correction stays bounded in the hard-wall limit, $\\liminf","So, at every density $\\hat\\varphi>0$ where solutions with (R) exist and their friction correction stays bounded in the hard-wall limit, $\\liminf")
r("for every $n\\ge2$, at every $\\hat\\varphi>0$. The answer to the question is No.","for every $n\\ge2$. Under these conditions the answer to the question is No.")
r("- **Density.** Every $\\hat\\varphi>0$ is covered.","- **Density.** Every $\\hat\\varphi>0$ where the hypotheses hold is covered.")
a=s.index("- **Hypotheses used.**"); b=s.index("- **$n=1$ and")
s=s[:a]+"""- **Existence.** The existence of a solution with (R) is assumed, as in the question. We do not prove it at any density.
- **Bounded friction correction.** This is an assumption of the theorem and not part of the wording of the question. If $\\chi_1^\\lambda\\to\\infty$ along some sequence $\\lambda\\to\\infty$, Proposition 6 gives a stationary velocity variance $v_0^2/(\\zeta(\\zeta+\\chi_1^\\lambda))\\to0$. The free motion then stops in the hard-wall limit, which is arrest. The behaviour of $\\chi_n$ for $n\\ge2$ in that case is open.
"""+s[b:]
# 7 terse steps: Lemma 1
r("For $h_0\\ge0$ we have $f(h)\\le\\Lambda h^-\\le\\Lambda|y|$, so Gronwall","For $h_0\\ge0$ we have $h\\ge y$ because $\\Delta_r\\ge0$, so $f(h)\\le\\Lambda h^-\\le\\Lambda|y|$. Gronwall")
r("Then $\\vartheta(t)\\le C'\\int_0^t\\vartheta$, so $\\vartheta=0$.","""This is a bounded nondecreasing function, hence measurable. For fixed $s$ and $u$, Fubini's theorem shows that for almost every path $H^-(u',s)\\le\\vartheta(u)$ for almost every $u'\\in[s,u]$. The bound on $M_R^-$ gives $M_R^-(u,u')\\le\\rho\\Lambda N_T\\vartheta(u)$ for every $u'\\le u$. Insert both bounds in the double integral. The inner integral is at most $T(B+\\rho\\Lambda N_T\\bar H)\\vartheta(u)$. So $H^-(t,s)\\le C'\\int_0^t\\vartheta(u)du$ for almost every path, with $C'$ independent of $s$ and $t$. The right side is nondecreasing in $t$, so $\\vartheta(t)\\le C'\\int_0^t\\vartheta$, and Gronwall's lemma gives $\\vartheta=0$.""")
# Prop 4(b)
r("With the ballistic bound, for almost every path there is $T$ such that $F_{t_0}>0$ on $[-t_0,-T]$ for all large $t_0$. So there is no contact before $-T$ and $z=0$ there.","""Write $\\epsilon_{t_0}=\\|x_{t_0}-x\\|_W\\to0$. The ballistic bound gives, for $-t_0\\le t\\le0$,
$$F_{t_0}(t)\\ge u-|x(t)|-\\epsilon_{t_0}(1+t^2)+c't^2-C'.$$
Since $x(t)=o(t^2)$, almost every path has a $T$ such that $F_{t_0}>0$ on $[-t_0,-T]$ for all large $t_0$. So there is no contact before $-T$ and $z=0$ there.""")
r("Gronwall's lemma gives uniform convergence of $z$, hence of $h$, to the solution of (3.2).","""Let $z_{t_0}$ and $z$ be the two solutions, which both vanish before $-T$. Subtract their equations and put $d(t)=\\sup_{[-T,t]}|z_{t_0}-z|$. The force terms differ by at most $\\Lambda|F_{t_0}-F|+\\Lambda d(t)$, and the memory terms by at most $Cd(t)$ plus a multiple of $\\sup_{[-T,A]}|z|$ times
$$\\eta_{t_0}=\\sup_{t\\in[-T,A]}\\Big(|\\kappa(t_0+t)-\\chi_0|+\\int|M_R(t_0+t,t_0+t-\\tau)-M_R(\\tau)|d\\tau\\Big)\\to0 .$$
So $d(t)\\le C\\int_{-T}^td+o(1)$, and Gronwall's lemma gives uniform convergence of $z_{t_0}$ to $z$ on $[-T,A]$. Hence $h_{t_0}=F_{t_0}+z_{t_0}\\to h$ uniformly there.""")
r("which is uniformly integrable for $e^udu\\otimes P$ by Lemma 3.","which is uniformly integrable for $e^udu\\otimes P$, because $E|x_{t_0}(\\tau)|^2\\le\\tau^2\\sup R_v$ is bounded and $\\int_{-\\infty}^0|u|^pe^udu<\\infty$ for every $p\\ge0$.")
r("For such paths $k(h_{t_0}(t))\\to k(h(t))$ for almost every $t$ and at $t=0,-\\tau$, so $H(t_0,t_0-\\tau)\\to H(0,-\\tau)$.","""The right derivative of a convex function is continuous at each point where the function is differentiable. So for such paths $k(h_{t_0}(t))\\to k(h(t))$ for almost every $t$ and at $t=0,-\\tau$. Let $H_{t_0}$ be the response along $h_{t_0}$ with time measured from $t_0$. Both $H_{t_0}(\\cdot,-\\tau)$ and $H(\\cdot,-\\tau)$ solve linear Volterra equations on $[-\\tau,0]$ with bounded coefficients. Their difference is bounded through Gronwall's lemma by
$$C\\Big(|k(h_{t_0}(-\\tau))-k(h(-\\tau))|+\\int_{-\\tau}^0|k(h_{t_0}(t))-k(h(t))|dt+\\eta_{t_0}\\Big),$$
which tends to zero by bounded convergence. So $H_{t_0}(0,-\\tau)\\to H(0,-\\tau)$.""")
# Prop 6 step 2
r("with dominating function $C\\Lambda u^-(1+|v(0)|)^2e^{|v(0)|}$.","since $f(h(0))\\le\\Lambda u^-$ and, for $0<|\\varepsilon|\\le1$, $|e^{\\varepsilon v(0)-\\varepsilon^2\\sigma^2/2}-1|/|\\varepsilon|\\le(|v(0)|+\\sigma^2)e^{|v(0)|+\\sigma^2}$ by the mean value theorem. The product is integrable because $v(0)$ is Gaussian and independent of $u$.")
r("From $ct^2\\le|u|+N(1+|t|^{3/2})+\\sigma^2|t|$ we get $T_*\\le C(1+|u|+N^2)$. The difference quotient of $f(h(0))$ is at most $\\Lambda\\sigma^2T_*$, and it vanishes unless $u<0$ because $\\psi(0)=0$. So it is dominated by an integrable function.","""At $|t|=T_*$ we have $ct^2\\le|u|+N(1+|t|^{3/2})+\\sigma^2|t|$ with $N=\\sup_t|x(t)|/(1+|t|^{3/2})$. One of the four terms $|u|$, $N$, $N|t|^{3/2}$, $\\sigma^2|t|$ is at least $ct^2/4$, so
$$T_*\\le\\Big(\\frac{4|u|}c\\Big)^{1/2}+\\Big(\\frac{4N}c\\Big)^{1/2}+\\frac{16N^2}{c^2}+\\frac{4\\sigma^2}c .$$
Since $\\psi(0)=0$, the difference quotient of $f(h(0))$ is at most $\\Lambda|\\delta_\\varepsilon(0)|\\le\\Lambda\\sigma^2T_*$, and it vanishes unless $F(0)=u<0$. So it is dominated by $\\Lambda\\sigma^2T_*1_{u<0}$, which does not depend on $\\varepsilon$. This is integrable for $e^udu\\otimes P$ because $N$ has all moments by Lemma 3.""")
r("Hence $a_\\varepsilon\\to k(h)$ almost everywhere, $\\delta_\\varepsilon\\to-\\int H(t,s)\\psi(s)ds$ by (3.3) and linearity,","Since $|z[F+\\varepsilon\\psi]-z[F]|\\le|\\varepsilon|\\sigma^2T_*$, the two paths converge to each other uniformly on $[-T_*,0]$. Hence $a_\\varepsilon\\to k(h)$ at almost every time. Both $\\delta_\\varepsilon$ and its limit vanish before $-T_*$, so Gronwall's lemma on $[-T_*,0]$ gives $\\delta_\\varepsilon\\to\\delta$, where $\\delta$ solves the same equation with $a_\\varepsilon$ replaced by $k(h)$. By (3.3) and linearity $\\delta(t)=-\\int H(t,s)\\psi(s)ds$,")
# 5 known derivative
r("## 7. The collisional noise is not frozen","""**Relation to known mathematics.** The limit $F\\mapsto F+M^*$ in Lemma 7 is the one-dimensional Skorokhod reflection map. Its directional derivatives are known. Mandelbaum and Massey (Math. Oper. Res. 20, 33, 1995) found them first, and Lipshutz and Ramanan review them in arXiv:1602.01860, Section 6, Proposition 6.1. In our notation, when $M^*(t)>0$, the derivative of $M^*(t)$ under $F\\to F-\\varepsilon P$ at $\\varepsilon=0^+$ is the maximum of $P$ over the times $s\\le t$ where $-F(s)=M^*(t)$. So it is constant in flight and is reset at the next record. Lemmas 7 and 8 show that the response $u_P$ of the regularized wall with a nonlocal memory kernel follows this rule in the limit, in the form needed below. The new part of the argument is not this rule but the self-consistency in Sections 7 and 8.

## 7. The collisional noise is not frozen""")
open(p,"w").write(s)
E
python3 -I work/rev.py && grep -n "^\*\*Lemma\|^\*\*Prop" out/proof.md | cut -c1-40; grep -c ";" out/proof.md; ls work/step.done; wc -l out/runs/step* | head -3

description:
Back up the files and apply the reviewer's fixes to the proof
````

### TOOL RESULT  2027-01-01T10:41:19

````
40:**Lemma 1.** $M_R\ge0$, $G\ge0$, $H\g
46:**Lemma 2.** Let $\gamma(t)=\kappa(t)
60:**Lemma 3.** Let $x_j(t)=\int_0^tv_j$
75:**Proposition 4.** Let $S$ be the spe
119:**Lemma 5.** Let $q$ be bounded on $
127:**Proposition 6.** At every finite $
158:**Lemma 7 (stability).** Let $\lambd
171:**Lemma 8 (convexity).** Let $0\le P
186:**Proposition 9.** $S$ is not a mult
0
ls: cannot access 'work/step.done': No such file or directory
  1 out/runs/step_phi0.5_lam200_dt0.001.log
  1 out/runs/step_phi0.5_lam200_dt0.004.log
  1 out/runs/step_phi0.5_lam800_dt0.002.log
````

## ASSISTANT  2027-01-01T10:41:26

The proof is updated. While the time-step runs continue, I'm updating the README, summary.json, sources and the checker's wording.

### TOOL CALL Bash  2027-01-01T10:41:41

````
command:
cd /WORK; cat > work/rev2.py <<'E'
import json
p="out/README.md"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("the moments $\\chi_n$ with $n\\ge2$ do not vanish in the hard-wall limit at finite density.","the moments $\\chi_n$ with $n\\ge2$ do not vanish in the hard-wall limit. This is proved for purely repulsive hard spheres, at every density where a stationary non-arrested regime exists and its friction correction $\\chi_1$ stays bounded in the hard-wall limit.\n\n**Two conditions to keep in mind.** The existence of such a regime is the premise of the question. It is not proved here, so the theorem may be empty at a given density. Bounded $\\chi_1$ is an assumption of ours. If $\\chi_1\\to\\infty$, the velocity variance of claim 4 tends to zero, which means arrest in the hard-wall limit. That case stays open.")
r("**Theorem.** Take purely repulsive spheres ($w_0=0$), any scaled density $\\hat\\varphi>0$ and any bound $X$ on the friction correction.","**Theorem.** Take purely repulsive spheres ($w_0=0$), a scaled density $\\hat\\varphi>0$ and a bound $X$ on the friction correction.")
r("Proved (Lemma 2, Proposition 5)","Proved (Lemma 2, Proposition 6)")
r("- The existence of the stationary regime, a finite $\\chi_1$ as $\\lambda\\to\\infty$, and the absence of arrest are assumed, as in the question. Their precise form is (R1) to (R3) in `proof.md`.","- Assumed, as in the question: a stationary regime without arrest exists. The precise form is (R1) to (R3) in `proof.md`.\n- Assumed in addition: $\\chi_1$ stays bounded as $\\lambda\\to\\infty$. The case $\\chi_1\\to\\infty$ (arrest in the hard-wall limit) is open.")
r("- New here:","- Known mathematics behind Lemmas 7 and 8: the directional derivative of the one-dimensional Skorokhod reflection map (Mandelbaum and Massey 1995, reviewed in arXiv:1602.01860, Section 6). It is constant in flight and is reset at the wall. The lemmas carry this rule over to regularized walls with a nonlocal memory kernel.\n- New here:")
r("the result for all $n\\ge2$ and all densities at once","the result for all $n\\ge2$ at once and at every density where the hypotheses hold")
open(p,"w").write(s)
p="out/summary.json"; d=json.load(open(p))
d["title"]="No: for hard spheres all chi_n, n>=2, survive at any density with a stationary regime and bounded chi_1"
assert len(d["title"])<=110
d["open_part"]="Whether the long-time moments chi_n of the DMFT force-response kernel vanish for every n >= 2 in the hard-wall limit at finite, non-dilute scaled density. The answer is No, proved for purely repulsive hard spheres at every density where a stationary non-arrested regime exists and chi_1 stays bounded in the hard-wall limit."
x=d["result"]; a="any scaled density $\\hat\\varphi>0$ and any bound $X$."; assert a in x
x=x.replace("The moments do not vanish. ","The moments do not vanish at any density where a stationary non-arrested regime exists and the friction correction $\\chi_1$ stays bounded in the hard-wall limit. ").replace(a,"a scaled density $\\hat\\varphi>0$ and a bound $X$.")
d["result"]=x
n=d["notes"]; i=[k for k,t in enumerate(n) if t.startswith("Hypotheses:")][0]
n[i]="Hypotheses: a stationary regime without arrest exists (kernel convergence in L1 with chi_1, convergence of the velocity autocorrelation). This is the premise of the question and is not proved, so the theorem may be empty at a given density."
n.insert(i+1,"Further assumption: chi_1 stays bounded as lambda grows. If chi_1 diverges, the exact identity makes the velocity variance vanish, which is arrest in the hard-wall limit. That case is open.")
n.insert(i+2,"Known ingredient: the directional derivative of the one-dimensional Skorokhod map (Mandelbaum and Massey 1995, reviewed in arXiv:1602.01860) is the limit rule behind Lemmas 7 and 8.")
j=[k for k,t in enumerate(n) if t.startswith("Closest")][0]; n[j]=n[j].replace("all n >= 2 at all densities","all n >= 2 at every density where the hypotheses hold")
d["sources"].append("D. Lipshutz, K. Ramanan, arXiv:1602.01860, https://arxiv.org/abs/1602.01860, abstract and Section 6 up to Proposition 6.1, derivatives of the one-dimensional Skorokhod map and the attribution to Mandelbaum and Massey")
json.dump(d,open(p,"w"),indent=1); print(len(d["title"]), d["result"].count(". ")+1)
p="out/sources.md"; s=open(p).read()
r("\nStandard theorems","- https://arxiv.org/abs/1602.01860 (abstract, Section 6 up to Proposition 6.1, reference list). Directional derivatives of the one-dimensional Skorokhod map. It attributes the first result to A. Mandelbaum and W. A. Massey, Strong approximations for time-dependent queues, Math. Oper. Res. 20, 33 (1995), which was not opened itself.\n- https://arxiv.org/abs/1705.02278 (abstract and headings only). Pathwise differentiability of reflected diffusions. Background, not used in the proof.\n\nStandard theorems")
open(p,"w").write(s)
E
python3 -I work/rev2.py; grep -rn ";" out/*.md out/summary.json; grep -n "as in the question\|premise\|at all dens\|any finite dens\|every \$.hat" out/*.md out/summary.json | cut -c1-170; grep -n "theorem\|density" out/verify.py | head; wc -l out/runs/step*|head -3; date -u

description:
Update README, summary.json and sources with conditions and citation
````

### TOOL RESULT  2027-01-01T10:41:41

````
103 8
out/README.md:5:**Two conditions to keep in mind.** The existence of such a regime is the premise of the question. It is not proved here, so the theorem may be empty at a
out/README.md:43:- Assumed, as in the question: a stationary regime without arrest exists. The precise form is (R1) to (R3) in `proof.md`.
out/proof.md:235:- **Order of limits.** First $t\to\infty$, then $\lambda\to\infty$, as in the question.
out/proof.md:236:- **Existence.** The existence of a solution with (R) is assumed, as in the question. We do not prove it at any density.
out/summary.json:18:  "Hypotheses: a stationary regime without arrest exists (kernel convergence in L1 with chi_1, convergence of the velocity autocorrelation). This is th
1:"""Checks for the theorem on higher response moments (see proof.md). Units zeta = v0 = 1 in all numerical parts.
3:What a PASS line means is written in the line. The theorem itself rests on proof.md, not on these numbers."""
125:    claim(1, a and not neg, "the explicit path q(s)=-s/2+sin s has contact, flight and second contact with the margins used in proof.md Section 8 (interval proof). A wrong level is rejected. The theorem itself rests on proof.md.")
143:    print("Part D. Self-consistent solution at scaled density 1, lambda 100 (stored kernels, independent code)")
148:    print(f"  velocity variance times (1+chi1): {s2*(1+c1):.4f}, theorem 1"); fz = [one_collision(1, l)[1] for l in (100, 200)]
  1 out/runs/step_phi0.5_lam200_dt0.001.log
  2 out/runs/step_phi0.5_lam200_dt0.004.log
  1 out/runs/step_phi0.5_lam800_dt0.002.log
Fri Jan  1 10:41:41 UTC 2027
````

### TOOL CALL Bash  2027-01-01T10:41:42

````
command:
cd /WORK; until [ -e work/step.done ]; do sleep 2; done; wc -l out/runs/step*

description:
Wait for the time-step study in the background

timeout:
2400000

run_in_background:
True
````

### TOOL RESULT  2027-01-01T10:41:42

````
Command running in background with ID: bibr41m6j. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2027-01-01T10:41:44

````
command:
cd /WORK/out; (python3 -I verify.py > ../work/check_new.txt 2>&1; echo "exit $?"); rm -rf __pycache__; diff ../work/check_new.txt check_output.txt && echo same; grep -c PASS ../work/check_new.txt; python3 -I -c "import json;print(json.load(open('summary.json'))['result'])"

description:
Rerun the checker and compare with the stored output

timeout:
200000
````

### TOOL RESULT  2027-01-01T10:42:23

````
exit 0
same
5
The moments do not vanish at any density where a stationary non-arrested regime exists and the friction correction $\chi_1$ stays bounded in the hard-wall limit. Take purely repulsive spheres without a bath at infinite persistence, a scaled density $\hat\varphi>0$ and a bound $X$. There are $r>0$, $c>0$ and $\lambda_0$ such that every stationary, non-arrested solution of the DMFT equations with $\lambda\ge\lambda_0$ and $\chi_1\le X$ has $\int_r^\infty\tau M_R(\tau)d\tau\ge c$. Hence $\liminf_{t\to\infty}\chi_n(t)\ge c r^{n-1}$ for every $n\ge2$, uniformly in $\lambda\ge\lambda_0$. This refutes the conjecture at the end of Appendix B.4.1 of arXiv:2108.02407. The mechanism is a second hit: the pair response does not decay in free flight, and it is released at the next contact with weight $\zeta+\chi_1$ if all other memory is local. Self-consistency forces second hits because the collisional noise cannot be frozen in time. The proof also gives an exact identity at every finite $\lambda$: the stationary velocity variance of the relative free motion is $v_0^2/(\zeta(\zeta+\chi_1))$.
````

## ASSISTANT  2027-01-01T10:42:26

The checker reruns with exit 0 and output identical to the stored file. The time-step study for item 4 is still running. When it ends I'll add the measured error to the README and close the log.

### TOOL CALL Bash  2027-01-01T10:47:56

````
command:
cd /WORK/out; date -u; ls -la ../work/step.done runs/; for f in runs/step_*.log runs/scf_phi0.5_lam200.log runs/scf_phi0.5_lam800.log; do echo "== $f"; tail -n 2 $f | cut -c1-300; done; cat src/table.py | head -40

description:
Check step-study logs and the table script
````

### TOOL RESULT  2027-01-01T10:47:56

````
Fri Jan  1 10:47:56 UTC 2027
-rw-rw-r-- 1 user user    0 Jan  1 10:47 ../work/step.done

runs/:
total 112
drwxrwxr-x 2 user user  4096 Jan  1 10:40 .
drwxrwxr-x 4 user user  4096 Jan  1 10:24 ..
-rw-rw-r-- 1 user user 39864 Jan  1 10:10 kernel_phi1_lam100.csv
-rw-rw-r-- 1 user user  2076 Jan  1 10:13 scf_phi0.5_lam200.log
-rw-rw-r-- 1 user user  2074 Jan  1 10:23 scf_phi0.5_lam800.log
-rw-rw-r-- 1 user user  2074 Jan  1 10:04 scf_phi1_lam100.log
-rw-rw-r-- 1 user user  2076 Jan  1 10:06 scf_phi1_lam200.log
-rw-rw-r-- 1 user user  2076 Jan  1 10:07 scf_phi1_lam400.log
-rw-rw-r-- 1 user user  2074 Jan  1 10:03 scf_phi1_lam50.log
-rw-rw-r-- 1 user user  2086 Jan  1 10:12 scf_phi1_lam800.log
-rw-rw-r-- 1 user user  2074 Jan  1 10:19 scf_phi2_lam200.log
-rw-rw-r-- 1 user user  2074 Jan  1 10:19 scf_phi2_lam50.log
-rw-rw-r-- 1 user user  2073 Jan  1 10:47 step_phi0.5_lam200_dt0.001.log
-rw-rw-r-- 1 user user  2074 Jan  1 10:44 step_phi0.5_lam200_dt0.004.log
-rw-rw-r-- 1 user user  2074 Jan  1 10:46 step_phi0.5_lam800_dt0.002.log
-rw-rw-r-- 1 user user  4158 Jan  1 10:27 window_phi2_lam50_T16.log
-rw-rw-r-- 1 user user  4157 Jan  1 10:27 window_phi2_lam50_T24.log
== runs/step_phi0.5_lam200_dt0.001.log
it 8 chi1in 0.1418 chi1out 0.1418 chi2 0.00268(0.00011) chi3 0.00031(0.00006) MC0 0.1418(0.0006) p 0.1064 E: s2*(1+chi1) 1.0006 <f hdot> 0.0000(0.0000) kappa-chi0 -0.004 of 24.5 tail.25 0.0029 tail.5 0.0004
it 9 chi1in 0.1418 chi1out 0.1422 chi2 0.00308(0.00018) chi3 0.00057(0.00013) MC0 0.1413(0.0007) p 0.1060 E: s2*(1+chi1) 1.0005 <f hdot> -0.0001(0.0000) kappa-chi0 0.006 of 24.4 tail.25 0.0043 tail.5 0.0010
== runs/step_phi0.5_lam200_dt0.004.log
it 8 chi1in 0.1417 chi1out 0.1417 chi2 0.00364(0.00033) chi3 0.00103(0.00046) MC0 0.1410(0.0008) p 0.1060 E: s2*(1+chi1) 1.0001 <f hdot> -0.0001(0.0000) kappa-chi0 0.000 of 24.5 tail.25 0.0038 tail.5 0.0008
it 9 chi1in 0.1417 chi1out 0.1422 chi2 0.00333(0.00012) chi3 0.00052(0.00010) MC0 0.1415(0.0005) p 0.1064 E: s2*(1+chi1) 1.0000 <f hdot> -0.0001(0.0000) kappa-chi0 0.001 of 24.6 tail.25 0.0035 tail.5 0.0007
== runs/step_phi0.5_lam800_dt0.002.log
it 8 chi1in 0.1426 chi1out 0.1431 chi2 0.00202(0.00032) chi3 0.00067(0.00026) MC0 0.1425(0.0006) p 0.1063 E: s2*(1+chi1) 1.0003 <f hdot> -0.0000(0.0000) kappa-chi0 -0.010 of 97.5 tail.25 0.0039 tail.5 0.0011
it 9 chi1in 0.1427 chi1out 0.1420 chi2 0.00162(0.00024) chi3 0.00040(0.00016) MC0 0.1415(0.0007) p 0.1059 E: s2*(1+chi1) 1.0001 <f hdot> -0.0000(0.0000) kappa-chi0 -0.002 of 97.4 tail.25 0.0024 tail.5 0.0011
== runs/scf_phi0.5_lam200.log
it 8 chi1in 0.1420 chi1out 0.1419 chi2 0.00308(0.00023) chi3 0.00061(0.00025) MC0 0.1418(0.0006) p 0.1063 E: s2*(1+chi1) 1.0001 <f hdot> -0.0000(0.0000) kappa-chi0 -0.001 of 24.5 tail.25 0.0030 tail.5 0.0009
it 9 chi1in 0.1419 chi1out 0.1412 chi2 0.00277(0.00007) chi3 0.00031(0.00004) MC0 0.1411(0.0006) p 0.1061 E: s2*(1+chi1) 1.0001 <f hdot> -0.0001(0.0000) kappa-chi0 0.001 of 24.5 tail.25 0.0027 tail.5 0.0003
== runs/scf_phi0.5_lam800.log
it 8 chi1in 0.1427 chi1out 0.1422 chi2 0.00147(0.00016) chi3 0.00030(0.00007) MC0 0.1416(0.0006) p 0.1059 E: s2*(1+chi1) 1.0004 <f hdot> -0.0000(0.0000) kappa-chi0 0.002 of 97.1 tail.25 0.0031 tail.5 0.0005
it 9 chi1in 0.1426 chi1out 0.1422 chi2 0.00127(0.00011) chi3 0.00021(0.00004) MC0 0.1422(0.0007) p 0.1063 E: s2*(1+chi1) 1.0002 <f hdot> -0.0000(0.0000) kappa-chi0 0.005 of 97.4 tail.25 0.0030 tail.5 0.0001
"""Summary of the self-consistent runs: mean and standard error over sweeps 4 to 9 of each log. usage: table.py RUNS_DIR"""
import glob, re, sys, numpy as np
key = lambda s: (float(s.split("phi")[1].split("_")[0]), float(s.split("lam")[1][:-4]))
COL = (("chi1", "chi1out"), ("chi2", "chi2"), ("chi3", "chi3"), ("MC0", "MC0"), ("massabove.25", "tail.25"), ("s2(1+chi1)", r"E: s2\*\(1\+chi1\)"))
for f in sorted(glob.glob(sys.argv[1]+"/scf_phi*_lam*.log"), key=key):
    L = [l for l in open(f) if l.start
[... 244 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:47:57

````
command:
cd /WORK/out; grep -n -i "table\|0.1427\|standard error\|sweeps" README.md proof.md | cut -c1-260; tail -n 12 log.md | cut -c1-400; grep -n "refutes" *.md summary.json | cut -c1-240; cat ../work/step.sh

description:
Locate table text, log tail and wording to adjust
````

### TOOL RESULT  2027-01-01T10:47:57

````
README.md:21:## Numbers for claim 5 (units $\zeta=v_0=1$, standard errors in brackets)
README.md:26:| 0.5 | 800 | 0.1424 (0.0002) | 0.0014 (<0.0001) | 0.0003 (<0.0001) | 0.1427 (0.0003) | 0.0031 (0.0003) |
README.md:35:At $\hat\varphi=1$ the mass of the response above lag 1/4 (last column) shows no decrease from $\lambda=100$ to $800$. Over the same range $\chi_2$ falls by less than a factor 2, while $1/\lambda$ falls by a factor 8. Without the force noise $\chi
README.md:39:`python3 -I verify.py` from inside this folder (numpy, one core, about 40 seconds). It prints one line per claim and exits 0 only if all pass. The output is in `check_output.txt`. The solver for the table is `src/gap.c` with the driver `src/scf.py
proof.md:50:*Proof.* Fix the noise. The map $h_0\mapsto h(t,h_0)$ is Lipschitz, uniformly on $[0,T]$. So for almost every $h_0$ the derivative $q(t)=\partial_{h_0}h(t)$ exists for almost every $t$. The chain rule $\partial_{h_0}f(h(t))=-k(h(t))q(t)$ holds almo
proof.md:105:For $M_R$, note first that $h(t)$ in (3.2) is strictly increasing in $u$. The difference $D$ of two such paths is a positive constant in the far past and satisfies $\zeta D'\ge-(\chi_0+\Lambda)D+\int M_R(\tau)D(t-\tau)d\tau$, so $D>0$ by Lemma 5 b
- 2027-01-01 09:48 UTC. Read the posing paper. Simulated the gap process with a soft wall, one iteration from the dilute kernels. The second moment levels off near 0.005 at scaled density 1. Without force noise it falls as 1/lambda.
- 2027-01-01 09:49 UTC. Independent hard-wall check through free flights between collisions. Same value within errors. Three literature searches found no newer result.
- 2027-01-01 09:51 UTC. Wrote the plan. Decision: attempt a proof that higher moments survive.
- 2027-01-01 10:05 UTC. Proof closed on paper. Main simplifications: a stationary frame for the pair measure, a stability lemma for the reflected path, and convexity bounds that reduce the response to differences of paths.
- 2027-01-01 10:08 UTC. Wrote a self-consistent stationary solver. It confirms kappa = chi_0 and the velocity variance identity.
- 2027-01-01 10:10 UTC. First run of the checker failed two claims. The energy test compared a continuous identity with a coarse time step. It was replaced by the exact balance of the discrete scheme. The sample for the lag tail was too small. It was enlarged.
- 2027-01-01 10:12 UTC. Ten further seeds of the discrete balance: mean 0.0003, standard error 0.0011.
- 2027-01-01 10:15 UTC. Wrote the proof. Self-review: uniform far-past bound added, interval ends rounded outward, constants rechecked at 50 digits.
- 2027-01-01 10:16 UTC. Repeated the literature search. Nothing answers the question.
- 2027-01-01 10:18 UTC. The log of the run at density 0.5 and lambda 800 was deleted by mistake. Two runs at density 2 and lambda 50 shared temporary files and were discarded. All were rerun.
- 2027-01-01 10:24 UTC. Runs finished, table filled, final checker run and final public issue search (no issue on this problem).
- 2027-01-01 10:27 UTC. The identity was off by up to 0.012 at density 2. Longer windows and more sweeps bring it back to 1 within about 0.002, so the time window caused it. Noted in the README.
summary.json:7: "result": "The moments do not vanish at any density where a stationary non-arrested regime exists and the friction correction $\\chi_1$ stays bounded in the hard-wall limit. Take purely repulsive spheres without a bath at inf
/TOOLS/python3 -I out/src/scf.py work 0.5 200 0.004 8 240000 10 2 s_a > out/runs/step_phi0.5_lam200_dt0.004.log 2>&1 &
/TOOLS/python3 -I out/src/scf.py work 0.5 800 0.002 8 240000 10 3 s_b > out/runs/step_phi0.5_lam800_dt0.002.log 2>&1 &
/TOOLS/python3 -I out/src/scf.py work 0.5 200 0.001 8 240000 10 7 s_c > out/runs/step_phi0.5_lam200_dt0.001.log 2>&1 &
wait; touch work/step.done
````

### TOOL CALL Bash  2027-01-01T10:48:03

````
command:
cd /WORK/out; for f in runs/*.log; do echo "$f | $(head -1 $f | cut -c1-200)"; done
cat > ../work/avg.py <<'E'
import glob,re,sys,numpy as np
C=(("chi1","chi1out"),("chi2","chi2"),("chi3","chi3"),("MC0","MC0"),("m.25","tail.25"),("s2",r"E: s2\*\(1\+chi1\)"))
for f in sys.argv[1:]:
    L=[l for l in open(f) if l.startswith("it ")][4:]
    g=lambda k:np.array([float(re.search(k+r" (-?[\d.]+)",l).group(1)) for l in L])
    d=g("MC0")-g("chi1out")
    print(f[5:-4],len(L),*(f"{n} {g(k).mean():.5f}({g(k).std(ddof=1)/len(L)**.5:.5f})" for n,k in C),f"MC0-chi1 {d.mean():.5f}({d.std(ddof=1)/len(L)**.5:.5f})")
E
PY=/TOOLS/python3
$PY -I ../work/avg.py runs/step_*.log runs/scf_*.log
sed -n 19,41p README.md
python3 -c "
import json;d=json.load(open('summary.json'))
print(d['result']);print(d['notes'])"

description:
Average the step study and show README table text
````

### TOOL RESULT  2027-01-01T10:48:03

````
runs/scf_phi0.5_lam200.log | it 0 chi1in 0.1250 chi1out 0.1398 chi2 0.00255(0.00011) chi3 0.00035(0.00008) MC0 0.1391(0.0006) p 0.1053 E: s2*(1+chi1) 1.0000 <f hdot> -0.0001(0.0000) kappa-chi0 0.002 of 24.5 tail.25 0.0025 tail.5 
runs/scf_phi0.5_lam800.log | it 0 chi1in 0.1250 chi1out 0.1399 chi2 0.00095(0.00010) chi3 0.00012(0.00004) MC0 0.1407(0.0007) p 0.1057 E: s2*(1+chi1) 1.0000 <f hdot> -0.0000(0.0000) kappa-chi0 0.001 of 97.7 tail.25 0.0013 tail.5 
runs/scf_phi1_lam100.log | it 0 chi1in 0.2500 chi1out 0.3097 chi2 0.01395(0.00054) chi3 0.00412(0.00057) MC0 0.3086(0.0013) p 0.2219 E: s2*(1+chi1) 1.0000 <f hdot> -0.0003(0.0001) kappa-chi0 -0.008 of 24.1 tail.25 0.0153 tail.5
runs/scf_phi1_lam200.log | it 0 chi1in 0.2500 chi1out 0.3110 chi2 0.01033(0.00111) chi3 0.00544(0.00169) MC0 0.3090(0.0014) p 0.2213 E: s2*(1+chi1) 1.0000 <f hdot> -0.0002(0.0000) kappa-chi0 0.005 of 48.0 tail.25 0.0130 tail.5 
runs/scf_phi1_lam400.log | it 0 chi1in 0.2500 chi1out 0.3118 chi2 0.00873(0.00159) chi3 0.00582(0.00245) MC0 0.3098(0.0014) p 0.2213 E: s2*(1+chi1) 1.0000 <f hdot> -0.0001(0.0000) kappa-chi0 0.003 of 95.8 tail.25 0.0123 tail.5 
runs/scf_phi1_lam50.log | it 0 chi1in 0.2500 chi1out 0.3063 chi2 0.02101(0.00042) chi3 0.00522(0.00046) MC0 0.3049(0.0013) p 0.2217 E: s2*(1+chi1) 1.0000 <f hdot> -0.0005(0.0001) kappa-chi0 -0.003 of 12.1 tail.25 0.0157 tail.5
runs/scf_phi1_lam800.log | it 0 chi1in 0.2500 chi1out 0.3125 chi2 0.00655(0.00142) chi3 0.00372(0.00139) MC0 0.3122(0.0015) p 0.2219 E: s2*(1+chi1) 1.0000 <f hdot> -0.0000(0.0000) kappa-chi0 -0.000 of 191.6 tail.25 0.0126 tail.
runs/scf_phi2_lam200.log | it 0 chi1in 0.5000 chi1out 0.7434 chi2 0.04621(0.00505) chi3 0.03645(0.00747) MC0 0.7343(0.0048) p 0.4783 E: s2*(1+chi1) 1.0000 <f hdot> -0.0005(0.0002) kappa-chi0 0.033 of 92.4 tail.25 0.0668 tail.5 
runs/scf_phi2_lam50.log | it 0 chi1in 0.5000 chi1out 0.7380 chi2 0.08916(0.00437) chi3 0.06392(0.00840) MC0 0.7276(0.0044) p 0.4805 E: s2*(1+chi1) 1.0000 <f hdot> -0.0011(0.0003) kappa-chi0 0.000 of 23.5 tail.25 0.0786 tail.5 
runs/step_phi0.5_lam200_dt0.001.log | it 0 chi1in 0.1250 chi1out 0.1402 chi2 0.00227(0.00010) chi3 0.00027(0.00006) MC0 0.1406(0.0007) p 0.1060 E: s2*(1+chi1) 1.0000 <f hdot> -0.0001(0.0000) kappa-chi0 -0.001 of 24.6 tail.25 0.0018 tail.5
runs/step_phi0.5_lam200_dt0.004.log | it 0 chi1in 0.1250 chi1out 0.1397 chi2 0.00272(0.00016) chi3 0.00037(0.00013) MC0 0.1395(0.0006) p 0.1055 E: s2*(1+chi1) 1.0000 <f hdot> -0.0001(0.0000) kappa-chi0 -0.001 of 24.6 tail.25 0.0017 tail.5
runs/step_phi0.5_lam800_dt0.002.log | it 0 chi1in 0.1250 chi1out 0.1401 chi2 0.00155(0.00035) chi3 0.00052(0.00033) MC0 0.1400(0.0006) p 0.1054 E: s2*(1+chi1) 1.0000 <f hdot> -0.0000(0.0000) kappa-chi0 0.003 of 97.6 tail.25 0.0022 tail.5 
runs/window_phi2_lam50_T16.log | it 0 chi1in 0.5000 chi1out 0.7348 chi2 0.09227(0.00521) chi3 0.07255(0.01349) MC0 0.7259(0.0044) p 0.4803 E: s2*(1+chi1) 1.0000 <f hdot> -0.0015(0.0003) kappa-chi0 -0.002 of 23.5 tail.25 0.0757 tail.5
runs/window_phi2_lam50_T24.log | it 0 chi1in 0.5000 chi1out 0.7318 chi2 0.08672(0.00307) chi3 0.04729(0.00566) MC0 0.7247(0.0049) p 0.4809 E: s2*(1+chi1) 1.0000 <f hdot> -0.0017(0.0003) kappa-chi0 0.003 of 23.7 tail.25 0.0916 tail.5 
step_phi0.5_lam200_dt0.001 6 chi1 0.14185(0.00011) chi2 0.00273(0.00007) chi3 0.00035(0.00005) MC0 0.14202(0.00027) m.25 0.00327(0.00024) s2 1.00028(0.00011) MC0-chi1 0.00017(0.00033)
step_phi0.5_lam200_dt0.004 6 chi1 0.14175(0.00012) chi2 0.00334(0.00008) chi3 0.00060(0.00009) MC0 0.14145(0.00019) m.25 0.00328(0.00024) s2 1.00010(0.00004) MC0-chi1 -0.00030(0.00016)
step_phi0.5_lam800_dt0.002 6 chi1 0.14268(0.00018) chi2 0.00181(0.00007) chi3 0.00057(0.00006) MC0 0.14255(0.00022) m.25 0.00318(0.00022) s2 1.00022(0.00004) MC0-chi1 -0.00013(0.00017)
scf_phi0.5_lam200 6 chi1 0.14182(0.00014) chi2 0.00290(0.00005) chi3 0.00042(0.00005) MC0 0.14173(0.00016) m.25 0.00287(0.00009) s2 0.99995(0.00006) MC0-chi1 -0.00008(0.00005)
scf_phi0.5_lam800 6 chi1 0.1424
[... 6546 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T10:48:14

````
command:
cd /WORK; export OMP_NUM_THREADS=1; PY=/TOOLS/python3
grep -n "argv\|Popen\|Pool\|workers\|range(" out/src/scf.py | head -20; uptime
cat > work/step2.sh <<E
$PY -I out/src/scf.py work 1 100 0.002 8 240000 10 11 s_d > out/runs/step_phi1_lam100_dt0.002.log 2>&1 &
$PY -I out/src/scf.py work 1 800 0.0005 8 240000 10 13 s_e > out/runs/step_phi1_lam800_dt0.0005.log 2>&1 &
wait; touch work/step2.done
E
setsid nohup sh work/step2.sh > work/step2.log 2>&1 &
sleep 75; cd /WORK; wc -l out/runs/step_phi1_*; ps -eo pid,pcpu,etimes,args | grep "s_[de]\b" | grep -v grep | cut -c1-120; cat work/step2.log

description:
Start two halved-time-step runs at density 1 and check progress
````

### TOOL CALL Bash  2027-01-01T10:48:16

````
command:
cd /WORK/out; grep -n -i "chi_2\|monte carlo\|illustrat\|simulat" proof.md README.md summary.json | cut -c1-330; grep -n -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|notes\.md|[setup file]|list_citing\.py|read_paper\.py" -r . | cut -c1-160

description:
Find text that relies on the numbers and any working-file names
````

### TOOL RESULT  2027-01-01T10:49:29

````
4:wd, phi, lam, dt, T, N, iters, procs, tag = sys.argv[1], *map(float, sys.argv[2:6]), *map(int, sys.argv[6:9]), sys.argv[9]
6:lag = np.arange(n+1)*dt; w = np.zeros(n+1); w[1] = phi/4/dt; MC = phi/4*np.array([__import__('math').erfc(t/2**.5) for t in lag])
7:k = np.arange(M); om = 2*np.pi*k/M
16:    cs = np.cumsum(R[:n+1]); D[1:] = np.cumsum(cs[:n]) - 0.5*R[0]*np.arange(1, n+1)
19:for it in range(iters):
22:    ps = [subprocess.Popen([f"{wd}/gap", inp, f"{wd}/o_{tag}_{p}.bin", str(N//procs), str(1000*it+p+1)]) for p in range(procs)]
25:    for p in range(procs):
 10:48:14 up 31 days, 11:58,  3 users,  load average: 7.27, 10.90, 8.28
[1]+  Done                    setsid nohup sh work/step2.sh > work/step2.log 2>&1
   6 out/runs/step_phi1_lam100_dt0.002.log
   1 out/runs/step_phi1_lam800_dt0.0005.log
   7 total
1137442  0.1      75 /TOOLS/python3 -I out/src/scf.py work 1 100 0.002 8 240000 10 
1137443  0.1      75 /TOOLS/python3 -I out/src/scf.py work 1 800 0.0005 8 240000 10
1137875  104       9 work/gap work/in_s_e.bin work/o_s_e_0.bin 18461 1001
1137876  104       9 work/gap work/in_s_e.bin work/o_s_e_1.bin 18461 1002
1137877  104       9 work/gap work/in_s_e.bin work/o_s_e_2.bin 18461 1003
1137878  104       9 work/gap work/in_s_e.bin work/o_s_e_3.bin 18461 1004
1137879  104       9 work/gap work/in_s_e.bin work/o_s_e_4.bin 18461 1005
1137880  104       9 work/gap work/in_s_e.bin work/o_s_e_5.bin 18461 1006
1137881  104       9 work/gap work/in_s_e.bin work/o_s_e_6.bin 18461 1007
1137882  104       9 work/gap work/in_s_e.bin work/o_s_e_7.bin 18461 1008
1137883  104       9 work/gap work/in_s_e.bin work/o_s_e_8.bin 18461 1009
1137884  104       9 work/gap work/in_s_e.bin work/o_s_e_9.bin 18461 1010
1137885  104       9 work/gap work/in_s_e.bin work/o_s_e_10.bin 18461 1011
1137886  104       9 work/gap work/in_s_e.bin work/o_s_e_11.bin 18461 1012
1137887  104       9 work/gap work/in_s_e.bin work/o_s_e_12.bin 18461 1013
1137889  108       8 work/gap work/in_s_d.bin work/o_s_d_0.bin 21818 6001
1137890  108       8 work/gap work/in_s_d.bin work/o_s_d_1.bin 21818 6002
1137891  108       8 work/gap work/in_s_d.bin work/o_s_d_2.bin 21818 6003
1137892  108       8 work/gap work/in_s_d.bin work/o_s_d_3.bin 21818 6004
1137893  108       8 work/gap work/in_s_d.bin work/o_s_d_4.bin 21818 6005
1137894  108       8 work/gap work/in_s_d.bin work/o_s_d_5.bin 21818 6006
1137895  108       8 work/gap work/in_s_d.bin work/o_s_d_6.bin 21818 6007
1137896  108       8 work/gap work/in_s_d.bin work/o_s_d_7.bin 21818 6008
1137897  108       8 work/gap work/in_s_d.bin work/o_s_d_8.bin 21818 6009
1137898  107       8 work/gap work/in_s_d.bin work/o_s_d_9.bin 21818 6010
1137899  108       8 work/gap work/in_s_d.bin work/o_s_d_10.bin 21818 6011
````

### TOOL RESULT  2027-01-01T10:49:29

````
README.md:18:4. Exact identities at every finite $\lambda$: $\kappa=\int M_R$ in the stationary state, and the stationary velocity variance of the relative free motion is $v_0^2/(\zeta(\zeta+\chi_1))$, so $M_C(0)\le v_0^2\chi_1/\zeta$. Proved (Lemma 2, Proposition 6). The balances behind them are tested by quadrature and by Mont
README.md:19:5. Illustration, Monte Carlo and not part of the proof: a self-consistent stationary solution at $\hat\varphi=1$.
README.md:23:| $\hat\varphi$ | $\lambda$ | $\chi_1$ | $\chi_2$ | $\chi_3$ | $M_C(0)$ | $\int_{1/4}^\infty M_R$ |
README.md:35:At $\hat\varphi=1$ the mass of the response above lag 1/4 (last column) shows no decrease from $\lambda=100$ to $800$. Over the same range $\chi_2$ falls by less than a factor 2, while $1/\lambda$ falls by a factor 8. Without the force noise $\chi_2$ falls as $1/\lambda$ (0.0049 at $\lambda=100$, 0.0025 at $\lambda=
README.md:47:- The constants $r$ and $c$ are not explicit. The exact hard-wall value of $\chi_2$ at a given density stays open.
summary.json:8: "checker_note": "The theorem rests on the written proof. The program checks the explicit path of the proof with exact rational intervals, tests the two pathwise lemmas and the exact balances numerically, and recomputes a self-consistent Monte Carlo solution at scaled density 1 with independent code, with negative 
summary.json:24:  "The Monte Carlo numbers at scaled densities 0.5, 1 and 2 are an illustration and not part of the proof."
````

### TOOL CALL Bash  2027-01-01T10:49:37

````
command:
cd /WORK; export OMP_NUM_THREADS=1; PY=/TOOLS/python3
if ps -p 1137443 -o args= | grep -q "s_e$"; then K=$(ps -o pid= --ppid 1137443); kill 1137443 $K; fi
sleep 1; ps -eo pid,args | grep "s_e" | grep -v grep | wc -l
timeout 110 sh -c 'until [ -e work/step2.done ]; do sleep 1; done'; ls work/step2.done
ps -eo args | grep -c "^work/gap"; rm -f work/o_s_e_*.bin work/in_s_e.bin out/runs/step_phi1_lam800_dt0.0005.log
setsid nohup sh -c "echo \$\$ > work/step3.pid; $PY -I out/src/scf.py work 1 800 0.0005 8 240000 10 12 s_e > out/runs/step_phi1_lam800_dt0.0005.log 2>&1; touch work/step3.done" > work/step3.log 2>&1 &
sleep 2; cd /WORK/out; $PY -I ../work/avg.py runs/step_phi1_lam100_dt0.002.log; ps -eo args | grep -c "^work/gap"; date -u

description:
Stop my oversized run, wait for the small one, restart with 12 workers

timeout:
150000
````

### TOOL CALL Bash  2027-01-01T10:49:39

````
command:
cd /WORK; timeout 590 sh -c 'until [ -e work/step3.done ]; do sleep 2; done'; ls work/step3.done; wc -l out/runs/step_phi1_lam800_dt0.0005.log; date -u

description:
Wait for the fine-step run

run_in_background:
True
````

### TOOL RESULT  2027-01-01T10:50:08

````
0
work/step2.done
0
[1]+  Done                    setsid nohup sh -c "echo \$\$ > work/step3.pid; $PY -I out/src/scf.py work 1 800 0.0005 8 240000 10 12 s_e > out/runs/step_phi1_lam800_dt0.0005.log 2>&1; touch work/step3.done" > work/step3.log 2>&1
step_phi1_lam100_dt0.002 6 chi1 0.32637(0.00023) chi2 0.02038(0.00029) chi3 0.00853(0.00045) MC0 0.32420(0.00058) m.25 0.02540(0.00038) s2 1.00022(0.00017) MC0-chi1 -0.00217(0.00050)
12
Fri Jan  1 10:50:08 UTC 2027
````

### TOOL RESULT  2027-01-01T10:50:08

````
Command running in background with ID: b4fqv37z8. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/out; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2027-01-01T10:50:12

````
command:
cd /WORK; ls -la --time-style=+%H:%M work/before_revision work/rev.py work/rev2.py work/step.sh | cut -c20-90; ls -la --time-style=+%H:%M out | cut -c20-90; tail -n 15 notes.md | cut -c1-300

description:
Read file times for the dated log entries
````

### TOOL RESULT  2027-01-01T10:50:12

````
user 8186 10:41 work/rev.py
 user 4931 10:41 work/rev2.py
 user  495 10:40 work/step.sh

n:

 user  4096 10:41 .
 user 12288 10:50 ..
 user  6037 10:41 README.md
 user  2748 10:41 check_output.txt
 user  2054 10:41 log.md
 user 32765 10:41 proof.md
 user  3678 10:41 summary.json
 user  1141 10:41 sources.md
 user 12471 10:41 verify.py

 user  4096 10:24 .
 user  4096 10:39 ..
 user  6972 10:41 README.md
 user  2748 10:24 check_output.txt
 user  2054 10:27 log.md
 user 36863 10:41 proof.md
 user  4540 10:41 summary.json
 user  4096 10:50 runs
 user  1627 10:41 sources.md
 user  4096 10:16 src
 user 12471 10:16 verify.py
## Improvement (10:20 UTC): contradiction hypothesis = e_k(r):=int_{tau>r} tau M_R^k -> 0 for every r. Gives r,c: int_r^inf tau M_R >= c, so chi_n >= c r^{n-1} for ALL n>1. General walls: f=-V' convex, nonincreasing, Lipschitz, 0 on h>=0, f_lam(-b)->inf.
Event in Step R (s=omega0 t): q=-s/2+sin s, level 2, P=1 to 2pi, 0 from 2.2pi, I=[2.5pi,11pi/3], tol .06, shift w=.1.
Solver: out/src/gap.c, out/src/scf.py, binaries in work/. Confirms kappa=chi0 and (E).
10:15 UTC: verify.py works (38 s, 5 PASS). Writing out/proof.md. Numbering: Lemma 7 stability, Lemma 8 convexity, Prop 9 noise not frozen, Section 8 recollision.
10:20 UTC: proof.md written and self-reviewed, verify.py passes (exit 0). README has a @TABLE@ placeholder: fill from `table.py out/runs` when work/rest.done exists (phi2 runs, phi0.5 lam800 rerun).
Checklist (direction etc.):
- Stored constants: only pi bounds in verify.py (14 digits, lower 3.14159265358979 < pi < ...980) and margins .06,.12,.1. Each interval end used outward (fixed two ends, lo->hi).
- Printed numbers: Monte Carlo with standard errors, called illustration. No certified decimals claimed in text.
- PASS meaning: each line says what is tested and that the theorem rests on proof.md.
- Lemma ends: M_R=0 in Lemma 7 (treated), omega=0 and m constant on periods in symbol (treated), chi1=0 ok, u>0 and u<0 in Prop 9, 1<n<2 covered.
- Model: same limits (t first, then lambda), two-time DMFT, liminf by Fatou. Same M_R (rho<V''H>).
- Claim type: full solution (No, counterexample hard spheres). Conditional only on the regime the question presupposes. Sticky not treated.
- Closest: 2002.09216 III.2 named in README and summary.json.
FINAL: all done, verdict [setup value]
## REVISION (10:40 UTC) fixing notes_review.md items 1-7. Renumber in order: L1,L2,L3(old L4),P4(old P3),L5(old L6),P6(old P5),L7,L8,P9. Time-step study: out/runs/step_phi0.5_lam200_dt*.log, step_phi0.5_lam800_dt0.002.log
````

### TOOL CALL Bash  2027-01-01T10:50:14

````
command:
cd /WORK/out; python3 -I - <<'E'
import json
s=open('summary.json').read()
a="This refutes the conjecture at the end of Appendix B.4.1 of arXiv:2108.02407."
b="For these regimes this contradicts the conjecture at the end of Appendix B.4.1 of arXiv:2108.02407."
assert s.count(a)==1
open('summary.json','w').write(s.replace(a,b)); d=json.loads(s.replace(a,b)); print(len(d['title']),d['title'])
E
ls -d __pycache__ src/__pycache__ 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-5288 2>&1 | tail -n 4 | cut -c1-300; date -u

description:
Adjust conjecture wording and search public issues
````

### TOOL RESULT  2027-01-01T10:50:15

````
103 No: for hard spheres all chi_n, n>=2, survive at any density with a stationary regime and bounded chi_1
0 issue(s) name PC-5288
Fri Jan  1 10:50:15 UTC 2027
````

### TOOL CALL Bash  2027-01-01T10:50:21

````
command:
cd /WORK; timeout 585 sh -c 'until [ -e work/step3.done ]; do sleep 2; done'; ls work/step3.done; wc -l out/runs/step_phi1_lam800_dt0.0005.log; date -u; /TOOLS/python3 -I work/avg.py out/runs/step_phi1_lam800_dt0.0005.log

description:
Wait for the fine-step run and average it

timeout:
600000
````

### TOOL RESULT  2027-01-01T11:00:07

````
ls: cannot access 'work/step3.done': No such file or directory
8 out/runs/step_phi1_lam800_dt0.0005.log
Fri Jan  1 11:00:06 UTC 2027
uns/step_phi1_lam800_dt0.0005 4 chi1 0.33203(0.00116) chi2 0.01026(0.00120) chi3 0.00703(0.00185) MC0 0.33098(0.00085) m.25 0.02205(0.00056) s2 0.99887(0.00039) MC0-chi1 -0.00105(0.00114)
````

## ASSISTANT  2027-01-01T11:00:09

Eight of ten sweeps are done, so about two and a half minutes remain.

### TOOL CALL Bash  2027-01-01T11:00:11

````
command:
cd /WORK; timeout 500 sh -c 'until [ -e work/step3.done ]; do sleep 1; done'; ls work/step3.done; date -u; cd out; /TOOLS/python3 -I ../work/avg.py runs/step_phi1_lam800_dt0.0005.log runs/scf_phi1_lam800.log; grep -o "chi2 [0-9.]*\|tail.25 [0-9.]*" runs/step_phi1_lam800_dt0.0005.log | paste - - | tail -6; cat src/table.py | wc -l; cat ../work/step3.log

description:
Wait for the last sweeps, then compare time steps

timeout:
510000
````

### TOOL RESULT  2027-01-01T11:02:28

````
work/step3.done
Fri Jan  1 11:02:27 UTC 2027
step_phi1_lam800_dt0.0005 6 chi1 0.33173(0.00087) chi2 0.01017(0.00076) chi3 0.00672(0.00120) MC0 0.33057(0.00093) m.25 0.02277(0.00165) s2 0.99925(0.00036) MC0-chi1 -0.00117(0.00135)
scf_phi1_lam800 6 chi1 0.33260(0.00139) chi2 0.01116(0.00053) chi3 0.00709(0.00028) MC0 0.33040(0.00049) m.25 0.02468(0.00140) s2 0.99873(0.00055) MC0-chi1 -0.00220(0.00127)
chi2 0.01363	tail.25 0.0231
chi2 0.00827	tail.25 0.0214
chi2 0.01025	tail.25 0.0229
chi2 0.00890	tail.25 0.0208
chi2 0.01033	tail.25 0.0302
chi2 0.00965	tail.25 0.0182
9
````

### TOOL CALL Bash  2027-01-01T11:02:52

````
command:
cd /WORK/out; PY=/TOOLS/python3
cat > ../work/rev3.py <<'E'
p='README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r(r"shows no decrease from $\lambda=100$ to $800$. Over the same range $\chi_2$ falls by less than a factor 2, while",
  r"shows no significant decrease from $\lambda=100$ to $800$. Over the same range $\chi_2$ falls by about a factor 2, while")
r(r"The errors are the scatter between damped sweeps and do not include the errors from the time step and the window.",
  r"The errors are the scatter over six damped sweeps. The sweeps are correlated, so these errors are rough, and they do not include the errors from the time step and the window.")
i=s.index("## Reproduce")
s=s[:i]+r"""In the row $\hat\varphi=0.5$, $\lambda=800$ the value of $M_C(0)$ lies above $\chi_1$ by 0.0003, although claim 4 gives $M_C(0)\le\chi_1$ in these units. The excess is about one combined standard error. It is noise and does not contradict the exact inequality.

The product $\lambda\,dt$ runs from 0.2 to 0.8 in the table, so the contact layer is only coarsely resolved. Four runs with another time step show the size of this error (logs `runs/step_*`, compared with the table rows marked with a star).

| $\hat\varphi$ | $\lambda$ | $dt$ | $\chi_1$ | $\chi_2$ | $M_C(0)$ | $\int_{1/4}^\infty M_R$ |
|---|---|---|---|---|---|---|
| 0.5 | 200 | 0.004 | 0.1418 (0.0001) | 0.0033 (0.0001) | 0.1415 (0.0002) | 0.0033 (0.0002) |
| 0.5 | 200 | 0.002* | 0.1418 (0.0001) | 0.0029 (0.0001) | 0.1417 (0.0002) | 0.0029 (0.0001) |
| 0.5 | 200 | 0.001 | 0.1419 (0.0001) | 0.0027 (0.0001) | 0.1420 (0.0003) | 0.0033 (0.0002) |
| 0.5 | 800 | 0.002 | 0.1427 (0.0002) | 0.0018 (0.0001) | 0.1426 (0.0002) | 0.0032 (0.0002) |
| 0.5 | 800 | 0.001* | 0.1424 (0.0002) | 0.0014 (<0.0001) | 0.1427 (0.0003) | 0.0031 (0.0003) |
| 1 | 100 | 0.004* | 0.3261 (0.0003) | 0.0208 (0.0003) | 0.3232 (0.0005) | 0.0253 (0.0005) |
| 1 | 100 | 0.002 | 0.3264 (0.0002) | 0.0204 (0.0003) | 0.3242 (0.0006) | 0.0254 (0.0004) |
| 1 | 800 | 0.001* | 0.3326 (0.0014) | 0.0112 (0.0005) | 0.3304 (0.0005) | 0.0247 (0.0014) |
| 1 | 800 | 0.0005 | 0.3317 (0.0009) | 0.0102 (0.0008) | 0.3306 (0.0009) | 0.0228 (0.0017) |

A coarse step makes $\chi_2$ too large, by more than the printed errors at $\hat\varphi=0.5$. At $\hat\varphi=0.5$, $\lambda=800$ halving the step lowers $\chi_2$ by about a quarter, and the remaining error of that row is not known. The values of $\chi_2$ at the largest $\lambda$ are therefore not converged, and the table alone does not show that $\chi_2$ has a positive limit. That statement rests on the proof. The changes in $\chi_1$, $M_C(0)$ and the response mass above lag 1/4 are within about two standard errors.

"""+s[i:]
r("`src/table.py` summarizes the logs in `runs/`.","`src/table.py` summarizes the logs in `runs/` (means and errors over sweeps 4 to 9).")
open(p,'w').write(s)
p='src/table.py'; s=open(p).read()
r('for f in sorted(glob.glob(sys.argv[1]+"/scf_phi*_lam*.log"), key=key):','for f in sorted(glob.glob(sys.argv[1]+"/scf_phi*_lam*.log"), key=key) + sorted(glob.glob(sys.argv[1]+"/step_*.log")):')
r('f.split("scf_")[1][:-4]','f.split("/")[-1][:-4]'); open(p,'w').write(s)
p='summary.json'; s=open(p).read()
r("The Monte Carlo numbers at scaled densities 0.5, 1 and 2 are an illustration and not part of the proof.",
  "The Monte Carlo numbers at scaled densities 0.5, 1 and 2 are an illustration and not part of the proof. They carry a time-step error, largest in chi_2 at large lambda, which the README reports.")
import json; json.loads(s); open(p,'w').write(s)
E
python3 -I ../work/rev3.py
cat >> log.md <<'E'
- 2027-01-01 10:41 UTC. Revision after an independent review. The title, the answer line and the theorem now carry both conditions: the stationary regime is the premise of the question and is not proved, and bounded chi_1 is an assumption of ours. Lemmas renumbered in order. Three short proof steps written out in full. The known derivative of the Skorokhod map is cited (arXiv:1602.01860, Section 6).
- 2027-01-01 10:41 UTC. Checker rerun after the text changes: exit 0, five PASS, output identical to the stored file.
- 2027-01-01 10:47 UTC. Time-step study at density 0.5 finished. A coarse step makes chi_2 too large by more than the printed errors. chi_1 and the response mass at long lags hardly move.
- 2027-01-01 10:49 UTC. Same test started at density 1. The first start of the run at lambda 800 used too many processes. It was stopped and restarted with 12.
- 2027-01-01 11:02 UTC. Test at density 1 finished. Two README sentences were too strong and were corrected: chi_2 falls by about a factor 2 from lambda 100 to 800 (not by less), and the long-lag mass shows no significant decrease. The step table and a note on the row at density 0.5 and lambda 800 were added.
E
$PY -I src/table.py runs | cut -c1-210
($PY -I verify.py > ../work/co.txt 2>&1; echo exit $?; grep -c "^CLAIM .*PASS" ../work/co.txt; cmp ../work/co.txt check_output.txt && echo identical)
echo semis; grep -n ";" *.md summary.json | cut -c1-120
echo names; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|notes\.md|[setup file]|user|read_paper\.py|list_citing\.py" . | cut -c1-140
grep -nE "Lemma 4|Lemma 6|Prop(osition)?\.? ?[35]\b" *.md summary.json | cut -c1-140
rm -rf __pycache__ src/__pycache__; python3 -I /TOOLS/list_issues.py PC-5288 2>&1 | tail -n 1; date -u; du -sh runs

description:
Apply README corrections, log entries, rerun checker and final checks

timeout:
200000
````

### TOOL RESULT  2027-01-01T11:03:31

````
scf_phi0.5_lam200 chi1 0.1418(0.0001) chi2 0.0029(0.0001) chi3 0.0004(0.0000) MC0 0.1417(0.0002) massabove.25 0.0029(0.0001) s2(1+chi1) 1.0000(0.0001)
scf_phi0.5_lam800 chi1 0.1424(0.0002) chi2 0.0014(0.0000) chi3 0.0003(0.0000) MC0 0.1427(0.0003) massabove.25 0.0031(0.0003) s2(1+chi1) 0.9998(0.0003)
scf_phi1_lam50 chi1 0.3212(0.0003) chi2 0.0296(0.0003) chi3 0.0098(0.0004) MC0 0.3174(0.0005) massabove.25 0.0416(0.0006) s2(1+chi1) 1.0000(0.0001)
scf_phi1_lam100 chi1 0.3261(0.0003) chi2 0.0208(0.0003) chi3 0.0086(0.0003) MC0 0.3232(0.0005) massabove.25 0.0253(0.0005) s2(1+chi1) 0.9999(0.0001)
scf_phi1_lam200 chi1 0.3289(0.0003) chi2 0.0155(0.0002) chi3 0.0083(0.0006) MC0 0.3277(0.0004) massabove.25 0.0240(0.0004) s2(1+chi1) 1.0003(0.0002)
scf_phi1_lam400 chi1 0.3313(0.0003) chi2 0.0139(0.0005) chi3 0.0098(0.0012) MC0 0.3290(0.0004) massabove.25 0.0251(0.0006) s2(1+chi1) 0.9994(0.0002)
scf_phi1_lam800 chi1 0.3326(0.0014) chi2 0.0112(0.0005) chi3 0.0071(0.0003) MC0 0.3304(0.0005) massabove.25 0.0247(0.0014) s2(1+chi1) 0.9987(0.0006)
scf_phi2_lam50 chi1 0.9049(0.0019) chi2 0.2173(0.0018) chi3 0.2172(0.0044) MC0 0.8561(0.0029) massabove.25 0.4024(0.0019) s2(1+chi1) 1.0053(0.0003)
scf_phi2_lam200 chi1 0.9562(0.0036) chi2 0.1790(0.0059) chi3 0.2510(0.0144) MC0 0.9135(0.0016) massabove.25 0.2018(0.0035) s2(1+chi1) 1.0122(0.0009)
step_phi0.5_lam200_dt0.001 chi1 0.1419(0.0001) chi2 0.0027(0.0001) chi3 0.0004(0.0000) MC0 0.1420(0.0003) massabove.25 0.0033(0.0002) s2(1+chi1) 1.0003(0.0001)
step_phi0.5_lam200_dt0.004 chi1 0.1417(0.0001) chi2 0.0033(0.0001) chi3 0.0006(0.0001) MC0 0.1414(0.0002) massabove.25 0.0033(0.0002) s2(1+chi1) 1.0001(0.0000)
step_phi0.5_lam800_dt0.002 chi1 0.1427(0.0002) chi2 0.0018(0.0001) chi3 0.0006(0.0001) MC0 0.1425(0.0002) massabove.25 0.0032(0.0002) s2(1+chi1) 1.0002(0.0000)
step_phi1_lam100_dt0.002 chi1 0.3264(0.0002) chi2 0.0204(0.0003) chi3 0.0085(0.0004) MC0 0.3242(0.0006) massabove.25 0.0254(0.0004) s2(1+chi1) 1.0002(0.0002)
step_phi1_lam800_dt0.0005 chi1 0.3317(0.0009) chi2 0.0102(0.0008) chi3 0.0067(0.0012) MC0 0.3306(0.0009) massabove.25 0.0228(0.0017) s2(1+chi1) 0.9992(0.0004)
exit 0
5
identical
semis
names
0 issue(s) name PC-5288
Fri Jan  1 11:03:31 UTC 2027
116K	runs
````

## ASSISTANT  2027-01-01T11:03:35

The checker passes, but comparing the new table with the script output shows slips of mine: three last digits were rounded the wrong way, and "Four runs" should be five. Fixing those.

### TOOL CALL Bash  2027-01-01T11:03:44

````
command:
cd /WORK/out; PY=/TOOLS/python3
cat > ../work/rev4.py <<'E'
import subprocess,sys,re,json
p='README.md'; s=open(p).read()
for a,b in (("| 0.5 | 200 | 0.004 | 0.1418 (0.0001) | 0.0033 (0.0001) | 0.1415","| 0.5 | 200 | 0.004 | 0.1417 (0.0001) | 0.0033 (0.0001) | 0.1414"),
            ("| 0.5 | 800 | 0.002 | 0.1427 (0.0002) | 0.0018 (0.0001) | 0.1426","| 0.5 | 800 | 0.002 | 0.1427 (0.0002) | 0.0018 (0.0001) | 0.1425"),
            ("Four runs with another time step show","Five runs with another time step show")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
out=subprocess.run([sys.executable,'-I','src/table.py','runs'],capture_output=True,text=True).stdout
T={}
std={('0.5','200'):'0.002',('0.5','800'):'0.001',('1','100'):'0.004',('1','800'):'0.001'}
for l in out.splitlines():
    n=l.split()[0]; m=re.match(r'(scf|step)_phi([\d.]+)_lam(\d+)(?:_dt([\d.]+))?',n)
    v=dict(re.findall(r'(\S+) (\d\.\d{4}\(\d\.\d{4}\))',l))
    dt=m[4] or std.get((m[2],m[3])); 
    if dt: T[(m[2],m[3],dt)]=[v[k] for k in('chi1','chi2','MC0','massabove.25')]
sec=s[s.index('Five runs'):]; n=bad=0
for row in re.findall(r'^\| ([\d.]+) \| (\d+) \| ([\d.]+)\*? \| (.*) \|$',sec,re.M):
    c=[x.replace(' ','').replace('<0.0001','0.0000') for x in row[3].split('|')]; n+=1
    if c!=T[row[:3]]: bad+=1; print('MISMATCH',row,T[row[:3]])
print('rows',n,'bad',bad)
E
$PY -I ../work/rev4.py
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Step table compared with the output of \`src/table.py\`, three last digits corrected. Final checker rerun: exit 0, five PASS, output identical to the stored file. Public issue search: no issue on this problem." >> log.md
echo "REVISION DONE $(date -u +%H:%M) UTC: all 7 items fixed. Step study also at phi=1 (README wording corrected). Verdict [setup value]." >> ../notes.md
$PY -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],'|',d['claim'],'|',len(d['title']),'|',repr(d['setup field']))"
grep -c ";" README.md log.md summary.json proof.md sources.md; ls; ps -eo args | grep -c "^work/gap"

description:
Correct digits, compare table with logs, finish log and notes
````

### TOOL RESULT  2027-01-01T11:03:44

````
rows 9 bad 0
[setup value] | full solution | 103 | ''
README.md:0
log.md:0
summary.json:0
proof.md:0
sources.md:0
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
0
````

## ASSISTANT  2027-01-01T11:03:45

Done.
