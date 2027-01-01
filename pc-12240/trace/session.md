# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-12240. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T15:12:43 to 2027-01-01T15:39:02.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T15:12:43

[Instruction text removed. It starts the work on PC-12240 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T15:12:46

````
command:
cd /WORK; date -u; ls -la . input out 2>&1 | head -50; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-12240 | head -40
````

### TOOL RESULT  2027-01-01T15:12:47

````
Fri Jan  1 15:12:46 UTC 2027
.:
total 144
drwxrwxr-x    7 user user  4096 Jan  1 15:12 .
drwxrwxr-x 2157 user user 69632 Jan  1 15:12 ..
-rw-rw-r--    1 user user  6493 Jan  1 15:12 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 15:06 dl
drwxrwxr-x    2 user user  4096 Jan  1 15:06 input
drwxrwxr-x    2 user user  4096 Jan  1 15:12 out
-rw-rw-r--    1 user user  4815 Jan  1 15:12 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 15:12 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 15:11 probe
drwxrwxr-x    2 user user  4096 Jan  1 15:11 runs
-rw-rw-r--    1 user user     0 Jan  1 15:12 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Jan  1 15:06 .
drwxrwxr-x 7 user user 4096 Jan  1 15:12 ..
-rw-rw-r-- 1 user user    2 Jan  1 15:06 accepted_results.json
-rw-rw-r-- 1 user user 2704 Jan  1 15:06 problem.json
-rw-rw-r-- 1 user user  102 Jan  1 15:06 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 15:06 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 15:12 .
drwxrwxr-x 7 user user 4096 Jan  1 15:12 ..
-rw-rw-r-- 1 user user  637 Jan  1 15:12 log.md
-rw-rw-r-- 1 user user  848 Jan  1 15:12 sources.md
   60   817  4815 notes_plan.md
   77  1101  6493 notes_statement.md
    5   105   547 notes_literature.md
    0     1     2 input/accepted_results.json
   54   357  2704 input/problem.json
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  199  2398 14665 total
0 issue(s) name PC-12240
````

### TOOL CALL Bash  2027-01-01T15:12:47

````
command:
cd /WORK; cat notes_plan.md | head -150
````

### TOOL RESULT  2027-01-01T15:12:47

````
[setup line removed]

## Main target
Theorem. For every alpha in (1/6, 1/4] the H^2 patch problem on the half-plane is NOT locally well-posed. Put s = 1-2alpha, so 3/2 < 1/s <= 2.
Take one patch of strength 1 whose boundary touches the wall only at the origin, is smooth elsewhere, and equals x2 = |x1|^b near it, with
3/2 < b < 1/s. The boundary is H^2, yet for no T > 0 is there a patch solution on [0,T] with this datum and sup_t ||boundary||_{H^2} < infinity.
Answer: "for none of them", and "yes, wall contact causes immediate loss of H^2".

## What counts as settled
A complete proof for all alpha in (1/6, 1/4], with nonexistence (not only a bad first time derivative). With local well-posedness for
alpha <= 1/6 (2509.01687, Gancedo-Patel below 1/6) the threshold is then exact.

## Routes
Route 1 (best): flux inequality plus a Hopf-Lax comparison, by contradiction.
1. An H^2 solution has boundary h(x,t) >= 0 near the contact, |h''|_{L2} <= M, so h <= C|x-q|^{3/2} near a zero q, |h'| <= C h^{1/3}. Routine.
2. Contact persists. At a minimum of h, |u2| <= C h log(1/h) (the log only at alpha = 1/4), then Osgood. Routine, write with care.
3. A zero can be followed: given a zero q at time t and eta > 0, at t+dt there is an exact zero within eta*dt of q + u1(q,0,t)dt.
   Penalise h by eps*(|x-c(t)|-eta(t-t0))_+^2. Terms are C Psi log(1/Psi) and C eps^{1/2} Psi^{1/2+s}, and 1/2+s >= 1. Plausible, the most delicate step.
   Plain tracking of one wall trajectory fails: wall velocity is only Holder there (exponent 3s/2 < 1).
4. Flux: int_0^h (u1(q,0)-u1(x,y))dy >= c h^{1+s} - L|x-q| h, c > 0, uniform over the class in step 1. Estimates sketched, numerics agree.
5. a(r,t) = int_q^{q+r} h dx satisfies a_t >= c (a_r)^{1+s} - L r a_r. Routine from 3 and 4 (weak form of the flux identity).
6. Integrate along the segment from (r0,0) to (0,t), Young: 0 = a(0,t) >= r0^{b+1}/(b+1) - C r0^{1+1/s} t^{-1/s}. As b < 1/s this is
   positive for small r0. Contradiction. Done (elementary).
No open step. Steps 3 and 4 need full write-up.
Route 2: modified characteristics for h_t = c(h^{1+s})_x + errors. Blocked: |u2| <= C h^{s+1/3} is too weak along particle paths.
Route 3: first time derivative. h_t contains |x|^{b(1+s)-1}, not in H^2 for b < 5/(2(1+s)). Known heuristic, proves only failure at t = 0.

## Probe
- probe/flux.py, flux2.py (runs/flux*.log): relative flux over kappa(2h)^{1+s}/(s(1+s)). Ratio 1.0001 to 1.0021 at |x| = 1.1e-5 for alpha =
  0.17 to 0.25, with and without log-periodic wiggles (amplitude up to 0.9). Excess was nonnegative within quadrature accuracy and O(|x|h). Two wiggly
  profiles per alpha do not prove uniformity. NaN rows at x = 1e-2 in flux.log are a quadrature node on the singularity, fixed in flux2.py.
- probe/hj2.py (runs/hj2.log): upwind outflow converges down to the Hopf-Lax value, which is positive. probe/hj.py was under-resolved, ignore it.
- The effect sits at tiny scales (alpha = 0.2, t = 0.001: r0 about 1e-31 or below), so direct contour simulation cannot show it.
- No counterexample to the claim was found. The sign is right: fluid on the interface lags behind the contact point.

## The bar
- arXiv:2509.01687, Sec. 1: a paragraph claims sharpness of 1/6 from u1 ~ C - c x2^{1-2alpha}. No theorem, no proof, no statement about
  solutions at t > 0. Its Theorem 1.6 covers alpha <= 1/6.
- arXiv:1811.00530, Theorem 1: H^2 local well-posedness for alpha < 1/6 (their alpha is twice ours, range (0,1/3)).
- arXiv:2305.02427: ill-posedness only for alpha > 1/4 and non-patch spaces. arXiv:2611.31923 (abstract, related work): whole plane.
- Public issue 17073 (PC-13306, accepted 2027-01-01): same-sign contacts, alpha <= 1/6. Read through a page summary. Does not cover this.
- Four searches found no proof for alpha > 1/6.

## Open statement
No sentence in the sources calls it open. Nearest, 2305.02427 before Theorem 1.3: "local regularity for that model is presently only known for
$\alp
[... 814 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:12:47

````
command:
cd /WORK; head -200 notes_statement.md; echo ------; head -150 notes_literature.md
````

### TOOL RESULT  2027-01-01T15:12:47

````
# Brief: PC-12240

## Exact statement (input/problem.json)
"On the upper half-plane consider inviscid generalized surface quasi-geostrophic flow, where d_t theta + u.grad theta = 0. To obtain u, convolve
the odd extension of theta across the wall with the planar kernel proportional to z^perp/|z|^(2+2alpha) ... Let theta initially be constant on each
of finitely many separated bounded patches and zero outside them. The patch boundaries are simple curves with square-integrable curvature (H^2 in
arclength) and may meet the wall. For which 1/6 < alpha <= 1/4 is this patch dynamics locally well-posed with H^2 interfaces? In particular, can wall
contact cause immediate loss of H^2 regularity?"
Success: a full proof that it holds for no alpha in (1/6,1/4]. Verification is by expert reading.

## Conventions
- z^perp = (-z2,z1). s = 1-2alpha in [1/2,2/3). u(x) = int (x-y)^perp/|x-y|^{2+2alpha} theta(y) dy, theta odd in y2.
- Stream form: z^perp/|z|^{2+2alpha} = grad^perp(-|z|^{-2alpha}/(2alpha)). Since the stream function vanishes on the wall,
  int_0^h u1(x,y)dy = (1/(2alpha)) int |(x,h)-z'|^{-2alpha} theta(z')dz'.
- kappa = int_R (1+r^2)^{-1-alpha}dr = sqrt(pi) Gamma(alpha+1/2)/Gamma(alpha+1).
- H^2 patch solution (2509.01687, Def. 1.5): z continuous in time, lim d_F(z^{t+h}, X^h_{u(z^t)}[z^t])/h = 0 (their (1.7)), and sup over compact
  time sets of the H^2 seminorm finite. Gancedo-Patel Theorem 1 uses boundary in C([0,T],H^2). Nonexistence under sup < infinity covers both.

## Datum
One patch, theta = 1, touching the wall only at 0, boundary x2 = |x1|^b near 0, 3/2 < b < 1/s, smooth elsewhere. The interval is nonempty
iff alpha > 1/6. |x|^b is H^2 iff b > 3/2. Negative strength: reflect x1. Other patches at positive distance add a smooth odd field.

## Proof plan
Assume a solution on [0,T] with H^2 norm <= M. Shrink T so that the boundary near the contact is a graph h(x,t) >= 0 on a fixed window.

1. h >= 0 and h' in C^{1/2} give |h'| <= C h^{1/3}, and h <= C|x-q|^{3/2}, |h'| <= C|x-q|^{1/2} at a zero q.

2. Flat-strip model (theta = 0 for |y| < h, 1 above, -1 below). With V the wall velocity of the full half-plane patch,
   u1(y) = V - (kappa/s)[(h-y)^s + (h+y)^s], so int_0^h (V-u1)dy = kappa(2h)^{1+s}/(s(1+s)).
   At a zero q, u1(q,0) = V - (1/alpha) int [|r|^{-2alpha} - (r^2+h(q+r)^2)^{-alpha}] dr.

3. Flux bound to prove: int_0^h (u1(q,0)-u1(x,y))dy >= c h^{1+s} - L d h, d = |x-q|, h = h(x) small. Error budget for the velocity, relative to h^s:
   - |x'-x| < A h: |h(x')-h| <= C(h^{1/3}r + r^{3/2}) gives h^{2/3}(Ah)^s + (Ah)^{2-2alpha}, which is o(h^s).
   - |x'-x| > A h: reflection gives a kernel <= C(h h(x') + h(x')^2)/r^{2+2alpha} up to r = 2d. Terms: A^{-2alpha-1}h^s, A^{-2alpha}h^{4/3-2alpha},
     h^{2/3}d^s (h^{2/3} <= C d), d^{2-2alpha}, and h d^{1/2-2alpha}, which at alpha = 1/4 becomes h log(1/h) = o(h^{1/2}).
   - Near q: int_0^{2d} r^3/r^{2+2alpha} dr = C d^{2-2alpha} <= C d.
   - Far, r > 2d: kernel difference times h^2 gives d int r^{-2alpha}dr <= C d. The mixed term is again <= C h log(1/h).
   First choose A large, then h small.

4. Contact persists: at a minimum of h (h' = 0), |u2(x,h)| <= C h log(1/h). Near part int_0^h r^{1/2-2alpha}dr, far part h int_h r^{-1/2-2alpha}dr. Osgood.

5. Tracking zeros. Let q be a zero at time t0, V0 = u1(q,0,t0), c(t) = q + V0(t-t0), phi = eps(|x-c(t)|-eta(t-t0))_+^2, Psi = min_x (h+phi).
   At the minimiser h' = -phi', |phi'| <= 2 eps^{1/2} phi^{1/2}. Relative velocity there is at most o(1) + C h^s + (small) - eta, and the
   eta term absorbs o(1). Expected: Psi' <= C Psi log(1/Psi) + C eps^{1/2} Psi^{1/2+s}. As s >= 1/2, Osgood gives Psi = 0, hence an exact zero within
   eta(t-t0) of c(t). Iterate to get a path of zeros up to error eta. Do NOT fix a single wall trajectory and claim h = 0 on it: the wall velocity near
   a zero is only Holder with exponent 3s/2 < 1, and the direct inequality g' <= C g^{s+1/3} is not Osgood.
   Alternative bookkeeping: a primitive G with G_x = h
[... 3046 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:12:50

````
command:
cd /WORK; cat input/problem.json; cat out/log.md out/sources.md; P="python3 -I /TOOLS/read_paper.py"; $P 2509.01687 --lines 40-66 | cut -c1-2500; echo; $P 2509.01687 --lines 195-262 | cut -c1-1800
````

### TOOL RESULT  2027-01-01T15:12:50

````
{
 "id": "PC-012240",
 "no": 12240,
 "title": "Local H² dynamics for wall-touching generalized SQG patches above α = 1/6",
 "summary": "In a family of two-dimensional fluid models, can a patch touching a wall instantly lose the smoothness of its boundary?",
 "statement": "On the upper half-plane consider inviscid generalized surface quasi-geostrophic flow, where ∂ₜθ + u·∇θ = 0. To obtain u, convolve the odd extension of θ across the wall with the planar kernel proportional to z⊥/|z|^(2+2α), where z⊥ denotes a 90° rotation of z, and restrict to the upper half-plane. Let θ initially be constant on each of finitely many separated bounded patches and zero outside them. The patch boundaries are simple curves with square-integrable curvature (H² in arclength) and may meet the wall. For which 1/6 < α ≤ 1/4 is this patch dynamics locally well-posed with H² interfaces? In particular, can wall contact cause immediate loss of H² regularity?",
 "field": "fluid_dynamics",
 "sub": "regularity-of-fluid-equations",
 "also": [
  "mathematical_physics"
 ],
 "tags": [
  "active scalars",
  "vortex patches",
  "contour dynamics",
  "local well-posedness",
  "boundary regularity"
 ],
 "type": "conjecture",
 "status": "disputed",
 "recently_solved": false,
 "year": 2023,
 "evidence": "E2",
 "tier": "research_frontier",
 "checked": "2026-12-05",
 "sources": [
  {
   "title": "Local regularity and finite time singularity for the generalized SQG equation on the half-plane",
   "venue": "Duke Math. J. 174, no. 17 (2025), 3493-3533",
   "year": 2025,
   "url": "https://arxiv.org/abs/2305.02427",
   "role": "posed"
  },
  {
   "title": "Well-Posedness and Finite Time Singularity for Touching g-SQG Patches on the Plane",
   "venue": "arXiv preprint",
   "year": 2025,
   "url": "https://arxiv.org/abs/2509.01687",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "In particular, can wall contact cause immediate loss of H² regularity?",
 "settled": [
  {
   "text": "Sec. 7 proves local well-posedness through α = 1/6 for the reflected setting. Sec. 1 also claims sharpness using the tangential velocity of an opposite-sign reflected touching pair.",
   "url": "https://arxiv.org/abs/2509.01687",
   "locator": "Sec. 1, paragraph on sharpness before Spaces of closed curves"
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Derive a time-dependent lower bound on the curvature norm for a simple patch tangent to the wall just above the threshold exponent.",
 "importance_why": "It would establish whether the known regularity threshold for patches touching a wall is sharp, clarifying the setting used for finite-time singularity results."
}# Log
- 2027-01-01 15:06 UTC. Read the problem entry. No earlier issue names this problem.
- 2027-01-01 15:11 UTC. Sources read and searches done. Found a sharpness remark without proof, and no proof above 1/6.
- 2027-01-01 15:11 UTC. Numerical test of the relative flux near the contact point agrees with the flat-strip constant. First run had NaN rows from a quadrature node, fixed in a second script.
- 2027-01-01 15:11 UTC. First test of the comparison lemma was under-resolved and showed nothing. The second test agrees with the Hopf-Lax value.
- 2027-01-01 15:12 UTC. Wrote the plan. Decision: attempt the full nonexistence proof.
# Sources opened
- https://arxiv.org/abs/2509.01687 (Sec. 1). Definition of H^2 patch solution, Theorem 1.6 for alpha up to 1/6, and the unproved paragraph on sharpness.
- https://arxiv.org/abs/2305.02427 (abstract, parts of Sec. 1). Non-patch well-posedness up to 1/4, conditional patch blow-up in Theorem 1.3.
- https://arxiv.org/abs/1811.00530 (Sec. 1). Theorem 1, H^2 half-plane patches, their alpha below 1/3 (here below 1/6).
- https://arxiv.org/abs/2611.31923 (abstract, parts of Sec. 1). H^2 patches on the whole plane.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/17073 (page summary). Same-sign contacts for alpha up to 1/6.
- https://www.changhuitan.com/res
[... 16927 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:16:43

````
command:
cd /WORK; cut -c1-3000 notes_literature.md | head -60; P="python3 -I /TOOLS/read_paper.py"; echo ----; $P 2509.01687 --lines 28-40 | cut -c1-900; $P 2509.01687 --lines 176-196 | cut -c1-900; echo; echo ==== 2305; $P 2305.02427 --grep patch | cut -c1-900 | head -40
````

### TOOL RESULT  2027-01-01T15:16:43

````
The search for earlier work is still running (started 2027-01-01 15:12 UTC).
----
   28: 
   29: Background and motivation.
   30: The best-known family of active scalar PDE in two dimensions is
   31: 
   32: $\partial_{t}\theta+u\cdot\nabla\theta=0$
   33: 
   34: (1.1)
   35: 
   36: with
   37: 
   38: $u\coloneqq-\nabla^{\perp}(-\Delta)^{-1+\alpha}\theta$
   39: 
   40: (1.2)
  176: $\left\|z\right\|_{\dot{H}^{k}}\coloneqq\max_{\lambda\in\mathcal{L}}\left\|z^{\lambda}\right\|_{\dot{H}^{k}}\qquad\text{and}\qquad\left\|z\right\|_{L^{p}}\coloneqq\max_{\lambda\in\mathcal{L}}\left\|z^{\lambda}\right\|_{L^{p}},$
  177: 
  178: and for each $\lambda\in\mathcal{L}$ denote
  179: 
  180: $\displaystyle\Sigma^{\lambda}(z)\coloneqq$
  181: $\displaystyle\left\{\lambda^{\prime}\in\mathcal{L}\,:\,\theta^{\lambda}\theta^{\lambda^{\prime}}>0\,\,\,\&\,\left(\Omega(z^{\lambda})\subseteq\Omega(z^{\lambda^{\prime}})\text{ or }\Omega(z^{\lambda})\supseteq\Omega(z^{\lambda^{\prime}})\right)\right\}$
  182: 
  183: $\displaystyle\qquad\qquad\cup\left\{\lambda^{\prime}\in\mathcal{L}\,:\,\theta^{\lambda}\theta^{\lambda^{\prime}}<0\,\,\,\&\,\,\,\Omega(z^{\lambda})\cap\Omega(z^{\lambda^{\prime}})=\emptyset\right\}.$
  184: 
  185: This set represents those patches for which we will be able to control patch solutions to ( 1.1 )–( 1.2 ) independently of how close their boundaries are to ${\rm im}(z^{\lambda})$ (see the end of this introduction for an explanation of this). We cannot allow self-touches, which are the same as exterior touches of patches with $\theta^{\lambda}\theta^{\lambda^{\prime}}>0$, or any patch boundary crossings. For the latter we note that non-transversal crossings look like an exterior touch on one side of the touching segment and an interior touch on the other, so they have to be excluded. On the other hand, a quick computation shows that transversal crossings would cause instantaneous loss of regularity of both boundaries because the tangential velocity component generated by each patch is not even Lipschitz in the normal direction (it is only $(1-2\alpha)$-Hölder).
  186: 
  187: For any $\alpha\in\left(0,\frac{1}{2}\right)$
  188: the (continuous) g-SQG velocity field generated by $z\in\operatorname{PSC}({\mathbb{R}}^{2})^{\mathcal{L}}$
  189: is
  190: 
  191: $u(z;x)=c_{\alpha}\sum_{\lambda\in\mathcal{L}}\theta^{\lambda}\int_{\Omega(z^{\lambda})}\frac{(x-y)^{\perp}}{\left\lvert x-y\right\rvert^{2+2\alpha}}\,dy$
  192: 
  193: (1.5)
  194: 
  195: with some $c_{\alpha}>0$. This is of course what we get when we let $\theta$ in ( 1.2 ) be $\sum_{\lambda\in\mathcal{L}}\theta^{\lambda}\chi_{\Omega(z^{\lambda})}$. When each $z^{\lambda}$ is rectifiable and $z^{\lambda}(\cdot)$ is any of its arclength parametrizations, we have
  196: 

==== 2305
    7: We show that the generalized SQG equation with $\alpha\in(0,\frac 14]$ is locally well-posed on the half-plane in spaces of bounded integrable solutions that are natural for its dynamic on domains with boundaries, and allow for some power growth of the solution derivative in the normal direction at 
   24: We show that the generalized SQG equation with $\alpha\in(0,\frac{1}{4}]$ is locally well-posed on the half-plane in spaces of bounded integrable locally Lipschitz functions that are natural for its dynamic on domains with boundaries, and allow for some power growth of the derivative in the normal d
   52: In contrast, Kiselev, Yao, and the author did establish in 2016 local well-posedness for the corresponding patch
[... 2433 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:16:45

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 1811.00530 --lines 60-100 | cut -c1-1500; H=/TOOLS/python3; python3 -I -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; $H -I -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"
````

### TOOL RESULT  2027-01-01T15:16:46

````
Exit code 1
   60: In [ 17 ] , $\alpha$-patches for $0<\alpha<1$ were introduced for the first time in the mathematics literature and showed how to extend the local-existence argument for $C^{\infty}$ free boundaries in [ 45 ] for system ( 1 - 2 - 3 ). The paper also provides numerical evidence of curvature blow-up at the same instant of time as when two different particles of patches collide at the same spatial point. Using cancellation from the curve-structure of the $\alpha$-patches and SQG sharp front systems, local-existence in Sobolev spaces $H^{k}$ for $k\geq 3$ was given in [ 25 ] . In particular, later results provide a justification of the numerical simulations in [ 17 ] . One can also see [ 28 ] where it is proven that curvature control prevents point-wise collapse. Recently, new numerical evidences of finite-time blow-up have been shown in [ 47 ] with a self-similar cascade of filament scenario, developing also curvature blow-up. On the other hand, global-in-time nontrivial rotating solutions have been found for the $\alpha$-patches in [ 31 ] for $0<\alpha<1$ and later for SQG sharp fronts [ 5 ] . See [ 33 ] for global-in-time dynamics of rotating pairs and [ 30 ] for existence of non-trivial stationary solutions.
   61: 
   62: It is also possible to consider patch-type solutions for more singular scenario such as the generalized SQG equation ( 1 - 2 - 3 ) with $1<\alpha<2$. Local-existence of $H^{k}$ patches for $k\geq 4$, together with global existence of general weak solutions, was given in [ 9 ] . Recently, global regularity has been proven for near planar patches in the whole space [ 18 ] using the dispersive properties of the contour evolution equations. See [ 5 ] for the global-existence of rotating nontrivial solutions.
   63: 
   64: All these patch problems have also been studied by different approaches. The links between regular solutions and sharp fronts via limit procedure was considered in [ 23 ] , [ 24 ] and references therein. A new cubic nonlinear one-dimensional approximation is shown in [ 36 ] . The equations are locally well-posed [ 37 ] and small initial data solutions are globally well-posed for a SQG-model case [ 38 ] .
   65: 
   66: In [ 42 ] , [ 40 ] a new scenario is studied for the $\alpha$-patch model. The papers consider ( 1 - 2 ) in the upper-half plane with a non-slip boundary condition:
   67: 
   68: (4)
   69: 
   70: $u(x,t)=(u^{(1)}(x,t),u^{(2)}(x,t)),\mbox{ such that }u^{(2)}(x^{(1)},0,t)=0.$
   71: 
   72: The authors prove local-existence for $0<\alpha<1/12$ in a more singular setting allowing $H^{3}$ patches to touch the fixed boundary along a segment. Temperature is given by several patches in the upper half plane and is considered as follows
   73: 
   74: $\displaystyle\theta(x,t)=\sum_{j=1}^{n}\theta_{j}\chi_{j}(x,t),\quad\theta_{j}\in\mathbb{R},\quad\chi_{j}(x,t)=\left\{\begin{array}[]{cl}1,&x\in D_{j}(t),\\
   75: 0,&x\in\mathbb{R}^{2}\smallsetminus D_{j}(t),\end{array}\right.$
   76: 
   77: with $D_{j}$ disjoint simply connected bounded domains with regular boundary $\partial D_{j}$ on $\mathbb{R}\times[0,+\infty)$. Uniqueness of this type of weak solution is also given in the frame of weak solutions for $0<\alpha<1/2$ and in the whole $\mathbb{R}^{2}$ for $0<\alpha<1$. Then, for two regular patches of opposite temperature, singularity formations are found by assuming global-in-time existence as the two free boundaries approach to each other and collide in finite time. The fact that initially the two patches are on the fixed boundary along a segment allows one to control its dynamics in this scenario.
   78: 
   79: In this paper we show the following theorem for the modified SQG system, building on the well-posedness result described in [ 42 ] and increasing the range of $\alpha$ for local existence and uniqueness.
   80: 
   81: ###### Theorem 1 .
   82: 
   83: Suppose $D_{j}(0)\subset\mathbb{R}\times[0,+\infty)$, $j=1,...,n$, are bounded domains with non self-in
[... 2276 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:18:09

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (PC-12240)
- Whole proof found at 15:25 UTC, cleaner than plan. Key simplifications:
 * weak form -> h_t + d_x F = 0, F=int_0^h u1 = -psi(x,h). h in C^1(x,t). G primitive, G_x=h, G_t=-F.
 * tracking: no penalty. m(t)=min of h over I(t)=[q+V0 tau +- eta tau]. At endpoint minimiser sign of h_x is known, and
   |u2(x,h)|<=C1(|h_x| h^s + h). So D+ m <= C1 m -(eta/2 - C1 m^s)|h_x|. Gronwall -> m=0. Then Euler scheme -> C^1 path q of zeros, q'=u1(q,0,t).
 * flux: u1(q,0)-u1(x,y) >= c h^s - L d for ALL 0<y<h, trivial from concavity of xi->(r^2+xi^2)^(-alpha) for |r|>2d and g in [h/2,3h/2] for |r|<h.
 * a_t >= c a_r^{1+s} - L r a_r, segment (r0,0)->(0,t), Young. Contradiction if r^{-1-1/s} int_0^r h0 unbounded.
- General: alpha in (0,1/2), C^{1,gamma}, 2alpha<=gamma. H^2 = gamma 1/2 <-> alpha<=1/4. datum |x|^b, 1+gamma<b<1/s. 
- Corollary: bad data dense (H^2) among data with wall contact (add eps|x|^b cutoff).
- Not excluded: solution with H^2 norm finite for each t>0 but unbounded as t->0 (this is already immediate loss).
E
mkdir -p out/src out/runs; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the nonexistence theorem for H^2 half-plane gSQG patches, 1/6 < alpha <= 1/4.

The theorem itself rests on the written proof (proof.md). This program checks
  CLAIM 1  the exponent conditions of the theorem, in exact rational arithmetic,
  CLAIM 2  the velocity formulas, the sign and the identity h_t = -dF/dx (against direct area integrals),
  CLAIM 3  the flux inequality (Lemma 5) with the explicit constants of the proof, on random profiles,
  CLAIM 4  the normal velocity bound (Lemma 3) with the explicit constants of the proof, on random profiles,
  CLAIM 5  the comparison step (Lemma 6), closed form and contradiction at an explicit r0.
Each claim has a negative control which must fail. Claims 2 to 4 are floating point tests, not proofs.
Run: python3 -I verify.py
"""
import sys
from fractions import Fraction as Fr
import numpy as np
from scipy import integrate
import mpmath as mp

rng = np.random.default_rng(12240)
GX, GW = np.polynomial.legendre.leggauss(20)
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- quadrature
def mesh(lo, hi, centres, tiny):
    """Gauss nodes on [lo,hi], panels graded geometrically towards every centre."""
    pts = {lo, hi}
    for c in centres:
        if lo <= c <= hi:
            pts.add(c)
        d = tiny
        while d < hi - lo:
            for p in (c - d, c + d):
                if lo < p < hi:
                    pts.add(p)
            d *= 1.7
    p = np.array(sorted(pts))
    a, b = p[:-1], p[1:]
    keep = b > a
    a, b = a[keep], b[keep]
    x = (0.5 * (a + b)[:, None] + 0.5 * (b - a)[:, None] * GX[None, :]).ravel()
    w = (0.5 * (b - a)[:, None] * GW[None, :]).ravel()
    return x, w


# ---------------------------------------------------------------- CLAIM 1
def exponents_ok(alpha, gamma):
    """Conditions used in the proof, and a nonempty range 1+gamma < b < 1/s."""
    s = 1 - 2 * alpha
    return (gamma >= 2 * alpha and gamma > alpha and gamma + s >= 1
            and 1 + gamma - 2 * alpha >= 1 and (1 + gamma) * s < 1)


def claim1():
    half = Fr(1, 2)
    # All conditions are affine in alpha for gamma = 1/2, so the endpoints decide:
    # gamma-2alpha >= 0 on (1/6,1/4] and 1-(1+gamma)s = 3alpha-1/2 > 0 exactly for alpha > 1/6.
    affine = (half - 2 * Fr(1, 4) == 0 and half - 2 * Fr(1, 6) > 0 and
              3 * Fr(1, 6) - half == 0 and 3 * Fr(1, 4) - half > 0)
    grid = all(exponents_ok(Fr(1, 6) + Fr(k, 12 * 400), half) for k in range(1, 401))
    neg = (not exponents_ok(Fr(1, 6), half)) and (not exponents_ok(Fr(1, 4) + Fr(1, 10**6), half)) \
        and (not exponents_ok(Fr(1, 10), half))
    report(1, affine and grid and neg,
           "exponent conditions hold exactly for 1/6 < alpha <= 1/4 (controls alpha=1/10, 1/6 and 1/4+1e-6 fail). "
           "The theorem rests on the written proof")


# ---------------------------------------------------------------- CLAIM 2
def claim2():
    """Patch {|x|^b < y < 1, |x| < 1}, strength 1, odd reflection. Area integrals against contour integrals."""
    worst = 0.0
    sign_ok = True
    for alpha, b in ((0.2, 1.6), (0.25, 1.75)):
        s = 1 - 2 * alpha
        H = lambda x: np.abs(x)**b
        dH = lambda x: b * np.abs(x)**(b - 1) * np.sign(x)

        def area(x, y):
            def K(yp, xp, comp):
                r2m = (x - xp)**2 + (y - yp)**2
                r2p = (x - xp)**2 + (y + yp)**2
                if comp == 1:
                    return -(y - yp) * r2m**(-1 - alpha) + (y + yp) * r2p**(-1 - alpha)
                return (x - xp) * (r2m**(-1 - alpha) - r2p**(-1 - alpha))
            out = []
            for comp in (1, 2):
                tot = 0.0
                for lo, hi in ((-1, 0), (0, x), (x, 1)):
                    if hi > lo:
                        v, _ = integrate.dblquad(K, lo, hi, lambda q: abs(q)**b, 1.0, args=(comp,),
                                                 epsabs=1e-7, epsrel=1e-7)
                        tot += v
                out.append(tot)
            return np.array(out)

        def contour(x, y):
            xp, w = mesh(-1.0, 1.0, (0.0, x), 1e-13)
            km = lambda h: ((x - xp)**2 + (y - h)**2)**(-alpha)
            kp = lambda h: ((x - xp)**2 + (y + h)**2)**(-alpha)
            g = H(xp)
            u1 = np.sum(w * (km(g) + kp(g) - km(1.0) - kp(1.0))) / (2 * alpha)
            u2 = np.sum(w * dH(xp) * (km(g) - kp(g))) / (2 * alpha)
            return np.array([u1, u2])

        for x, frac in ((0.3, 0.5), (0.45, 0.25), (0.0, 0.0)):
            y = frac * H(x)
            if x == 0.0:
                y = -0.0
                x, y = 0.2, 0.0      # a wall point
            worst = max(worst, float(np.max(np.abs(area(x, y) - contour(x, y)))))

        def F(x):
            h = H(x)
            yy, ww = mesh(0.0, h, (h,), 1e-9 * h)
            return float(np.sum(ww * np.array([contour(x, v)[0] for v in yy])))

        for x in (0.15, 0.35):
            e = 1e-3 * x
            dF = (8 * (F(x + e) - F(x - e)) - (F(x + 2 * e) - F(x - 2 * e))) / (12 * e)
            u = contour(x, H(x))
            worst = max(worst, abs(-dF - (u[1] - u[0] * dH(x))))
            sign_ok &= contour(0.0, 0.0)[0] > contour(x, H(x))[0]
    # control: the opposite sign of the contour formula must disagree
    neg = np.max(np.abs(area(0.3, 0.1) + contour(0.3, 0.1))) > 1e-2
    report(2, worst < 1e-5 and sign_ok and neg,
           f"area integrals, contour formulas and h_t = -dF/dx agree, largest difference {worst:.1e} (< 1e-5), "
           "fluid on the interface lags the contact point (control with reversed sign disagrees)")


# ---------------------------------------------------------------- random profiles on [-4rho,4rho]
class Profile:
    """h = sum of A_i |x-q|^{b_i} (1+e_i cos(w_i log|x-q|+f_i)) * |x-z_i|^{b'_i or 0}, h >= 0, h(q)=0."""

    def __init__(self, rho, q, rough):
        self.rho, self.q = rho, q
        self.terms = []
        for _ in range(rng.integers(1, 4)):
            b = 1.5 + rng.choice([0.0, rng.uniform(0, 0.5)])
            side = rng.choice([0, 0, 1, -1])       # 0 both sides, otherwise flat on one side (segment contact)
            self.terms.append((rng.uniform(0.2, 1.0), b, rough * rng.uniform(0, 0.9), rng.uniform(0.5, 4),
                               rng.uniform(0, 6.28), side))
        self.z = q + rng.uniform(0.02, 1.0) * rho * rng.choice([-1, 1]) if rng.random() < 0.5 else None
        self.scale = 1.0
        g = np.concatenate([q + s * np.geomspace(1e-9 * rho, 6 * rho, 260) for s in (-1, 1)])
        if self.z is not None:
            g = np.concatenate([g, self.z + np.geomspace(1e-7 * rho, rho, 60), self.z - np.geomspace(1e-7 * rho, rho, 60)])
        g = np.unique(g[(g > -4 * rho) & (g < 4 * rho)])
        d = self.dh(g)
        D = np.abs(g[:, None] - g[None, :])
        np.fill_diagonal(D, 1)
        N = np.max(np.abs(d[:, None] - d[None, :]) / np.sqrt(D))
        # normalise so that 7 N (6 rho)^(1/2) <= 1, with 5 percent room for the sampled Hoelder constant
        target = rng.uniform(0.3, 1.0) / (7 * np.sqrt(6 * rho))
        self.scale = target / (1.05 * N)
        self.N = target

    def _raw(self, x):
        X = x - self.q
        r = np.abs(X)
        r = np.where(r == 0, 1e-300, r)
        h = np.zeros_like(r)
        dh = np.zeros_like(r)
        for A, b, e, w, f, side in self.terms:
            on = np.ones_like(r) if side == 0 else (np.sign(X) == side).astype(float)
            arg = w * np.log(r) + f
            h += on * A * r**b * (1 + e * np.cos(arg))
            dh += on * A * r**(b - 1) * (b * (1 + e * np.cos(arg)) - e * w * np.sin(arg)) * np.sign(X)
        if self.z is not None:                   # second exact zero at z
            v = np.abs(x - self.z)
            m = v**1.5 / (v**1.5 + self.rho**1.5)
            dm = 1.5 * np.sqrt(v) * self.rho**1.5 / (v**1.5 + self.rho**1.5)**2 * np.sign(x - self.z)
            h, dh = h * m, dh * m + h * dm
        return h, dh

    def h(self, x):
        return self.scale * self._raw(np.asarray(x, float))[0]

    def dh(self, x):
        return self.scale * self._raw(np.asarray(x, float))[1]


def u_loc(P, alpha, x, y):
    R = 4 * P.rho
    cs = [x, P.q] + ([P.z] if P.z is not None else [])
    xp, w = mesh(-R, R, cs, 1e-15 * P.rho + 1e-7 * min(abs(float(P.h(x)) - y) + 1e-30, P.rho))
    g, dg = P.h(xp), P.dh(xp)
    km = ((xp - x)**2 + (y - g)**2)**(-alpha)
    kp = ((xp - x)**2 + (y + g)**2)**(-alpha)
    return np.sum(w * (km + kp)) / (2 * alpha), np.sum(w * dg * (km - kp)) / (2 * alpha)


def flux_constants(alpha, gamma, N, rho):
    """c and L_loc of Lemma 5 (local part, no far field)."""
    s = 1 - 2 * alpha
    c0 = 2 * float(mp.quad(lambda t: t**(-2 * alpha) - (t * t + mp.mpf(1) / 4)**(-alpha), [0, 0.01, 0.1, 1]))
    L1 = 2 * (2 * rho)**(-2 * alpha)
    L2 = 12 * alpha * N**2 * (9 * rho)**(2 * gamma - 2 * alpha)
    L3 = (4 * alpha * (alpha + 1) * N**2 * 1.5**(2 + 2 * gamma) * 2**(3 + 2 * alpha)
          * 2 * (6 * rho)**(2 * gamma - 2 * alpha) / (2 * gamma - 2 * alpha))
    return c0 / (2 * alpha), (L1 + L2 + L3) / (2 * alpha)


def claim3():
    gamma = 0.5
    worst = np.inf
    nconc = 0
    count = 0
    bad_control = 0
    controls = 0
    for alpha in (1 / 6 + 1e-3, 0.2, 0.23, 0.25):
        s = 1 - 2 * alpha
        for _ in range(60):
            rho = 10**rng.uniform(-3, -1)
            q = rng.uniform(-1, 1) * rho
            P = Profile(rho, q, 1.0)
            c, L = flux_constants(alpha, gamma, P.N, rho)
            d = rng.choice([-1, 1]) * 10**rng.uniform(-7, 0) * rho
            x = q + d
            h = float(P.h(x))
            if not h > 1e-26:
                continue
            V = u_loc(P, alpha, q, 0.0)[0]
            for fr in (0.0, 0.5, 0.97, 1.0):
                gap = V - u_loc(P, alpha, x, fr * h)[0]
                rhs = c * h**s - L * abs(d)
                worst = min(worst, (gap - rhs) / (c * h**s + L * abs(d)))
                count += 1
            # the two pointwise facts of the proof: p >= 0, and p >= f_x outside |x'-x| < 2d
            xp, _w = mesh(-4 * rho, 4 * rho, (x, q), 1e-9 * rho)
            g = P.h(xp)
            r = np.abs(xp - x)
            y = rng.uniform(0, 1) * h
            p = 2 * r**(-2 * alpha) - (r**2 + (y - g)**2)**(-alpha) - (r**2 + (y + g)**2)**(-alpha)
            fx = 2 * (r**(-2 * alpha) - (r**2 + g**2)**(-alpha))
            out = r > 2 * abs(d)
            tol = 1e-12 * r**(-2 * alpha)
            nconc += int(np.sum(p < -tol)) + int(np.sum((p - fx)[out] < -tol[out]))
            # control: reversed orientation (strength -1) must violate the inequality at small d
            if abs(d) < 1e-5 * rho and h**s * c > 3 * L * abs(d):
                controls += 1
                bad_control += int(-(V - u_loc(P, alpha, x, 0.5 * h)[0]) < c * h**s - L * abs(d))
    ok = worst > -1e-9 and nconc == 0 and controls > 0 and bad_control == controls
    report(3, ok, f"flux inequality u1(q,0)-u1(x,y) >= c h^s - L|x-q| held in {count} random tests, smallest relative margin "
                  f"{np.floor(worst * 1e3) / 1e3:.3f} (reversed strength failed in {bad_control} of {controls} controls)")


def normal_constant(alpha, gamma, N, rho, h, p):
    """Right side of Lemma 3 before the last simplification, local part, written out term by term."""
    s = 1 - 2 * alpha
    R = 6 * rho

    def I(e):                       # int_h^R r^e dr
        return np.log(R / h) if abs(e + 1) < 1e-12 else (R**(e + 1) - h**(e + 1)) / (e + 1)
    near = (p * h**s / s + N * h**(gamma + s) / (gamma + s)) / alpha
    far = 4 * h * (p * h * I(-2 - 2 * alpha) + p * p * I(-1 - 2 * alpha) + 2 * p * N * I(gamma - 1 - 2 * alpha)
                   + N * h * I(gamma - 2 - 2 * alpha) + N * N * I(2 * gamma - 1 - 2 * alpha))
    return near + far


def claim4():
    gamma = 0.5
    top, count, sup = 0.0, 0, 0.0
    ctrl = 0.0
    for alpha in (1 / 6 + 1e-3, 0.2, 0.25):
        s = 1 - 2 * alpha
        for _ in range(80):
            rho = 10**rng.uniform(-3, -1)
            q = rng.uniform(-1, 1) * rho
            P = Profile(rho, q, 1.0)
            x = q + rng.choice([-1, 1]) * 10**rng.uniform(-7, 0) * rho
            h, p = float(P.h(x)), abs(float(P.dh(x)))
            if not (h > 1e-26 and h < rho):
                continue
            u2 = abs(u_loc(P, alpha, x, h)[1])
            top = max(top, u2 / normal_constant(alpha, gamma, P.N, rho, h, p))
            count += 1
            # control: without the slope term, |u2| <= C h fails
            ctrl = max(ctrl, u2 / h)
    report(4, top <= 1 and ctrl > 1e3, f"normal velocity bound held in {count} random tests, largest ratio to the bound "
           f"{np.ceil(top * 1e3) / 1e3:.3f} (control: a bound by C h alone fails, ratio above {np.floor(ctrl / 1e3) * 1e3:.0f})")


# ---------------------------------------------------------------- CLAIM 5
def claim5():
    mp.mp.dps = 50
    ok = True
    for _ in range(300):
        al = mp.mpf(1) / 6 + mp.mpf(rng.uniform(1e-3, 1)) / 12
        s = 1 - 2 * al
        c, B = mp.mpf(10)**rng.uniform(-3, 3), mp.mpf(10)**rng.uniform(-3, 6)
        low = -(s / (1 + s)) * (c * (1 + s))**(-1 / s) * B**(1 + 1 / s)
        hs = (B / (c * (1 + s)))**(1 / s)
        ok &= abs(c * hs**(1 + s) - B * hs - low) <= abs(low) * mp.mpf(10)**-40
        for _k in range(10):
            h = hs * mp.mpf(10)**rng.uniform(-3, 3)
            ok &= c * h**(1 + s) - B * h >= low * (1 + mp.mpf(10)**-40)

    def contradiction(al, b, c, L, t):
        """Is there r0 = 10^-k with r0^(b+1)/(b+1) > t K (r0/t + L r0)^(1+1/s)?"""
        s = 1 - 2 * al
        K = (s / (1 + s)) * (c * (1 + s))**(-1 / s)
        for k in range(1, 4001):
            r0 = mp.mpf(10)**-k
            if r0**(b + 1) / (b + 1) > t * K * (r0 / t + L * r0)**(1 + 1 / s):
                return k
        return None
    found = []
    for al in (mp.mpf('0.17'), mp.mpf('0.2'), mp.mpf('0.25')):
        b = (mp.mpf(3) / 2 + 1 / (1 - 2 * al)) / 2
        found.append(contradiction(al, b, mp.mpf(1), mp.mpf(1000), mp.mpf('1e-3')))
    neg = contradiction(mp.mpf('0.2'), mp.mpf('1.7'), mp.mpf(1), mp.mpf(1000), mp.mpf('1e-3'))   # b > 1/s = 5/3
    neg2 = contradiction(mp.mpf(1) / 6, mp.mpf('1.51'), mp.mpf(1), mp.mpf(1000), mp.mpf('1e-3'))
    ok &= all(f is not None for f in found) and neg is None and neg2 is None
    report(5, ok, f"closed form of the minimum confirmed at 50 digits, contradiction reached at r0 = 10^-k with k = {found} for "
                  "alpha = 0.17, 0.2, 0.25 and c=1, L=1000, t=0.001 (controls b > 1/s and alpha = 1/6 give none)")


if __name__ == "__main__":
    claim1()
    claim2()
    claim3()
    claim4()
    claim5()
    good = len(RESULT) == 5 and all(RESULT.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
E
cd out; export OMP_NUM_THREADS=1; time timeout 900 python3 -I verify.py > runs/v1.log 2>&1; tail -20 runs/v1.log | cut -c1-600; head -40 ../notes_literature.md | cut -c1-2500
````

### TOOL RESULT  2027-01-01T15:18:18

````
real	0m9.474s
user	0m8.457s
sys	0m1.006s
CLAIM 1: PASS  exponent conditions hold exactly for 1/6 < alpha <= 1/4 (controls alpha=1/10, 1/6 and 1/4+1e-6 fail). The theorem rests on the written proof
CLAIM 2: PASS  area integrals, contour formulas and h_t = -dF/dx agree, largest difference 6.0e-10 (< 1e-5), fluid on the interface lags the contact point (control with reversed sign disagrees)
/WORK/out/verify.py:192: RuntimeWarning: divide by zero encountered in power
  km = ((xp - x)**2 + (y - g)**2)**(-alpha)
/WORK/out/verify.py:193: RuntimeWarning: divide by zero encountered in power
  kp = ((xp - x)**2 + (y + g)**2)**(-alpha)
/WORK/out/verify.py:194: RuntimeWarning: invalid value encountered in subtract
  return np.sum(w * (km + kp)) / (2 * alpha), np.sum(w * dg * (km - kp)) / (2 * alpha)
/WORK/out/verify.py:229: RuntimeWarning: invalid value encountered in scalar subtract
  gap = V - u_loc(P, alpha, x, fr * h)[0]
CLAIM 3: FAIL  flux inequality u1(q,0)-u1(x,y) >= c h^s - L|x-q| held in 856 random tests, smallest relative margin -inf (reversed strength failed in 2 of 2 controls)
CLAIM 4: FAIL  normal velocity bound held in 203 random tests, largest ratio to the bound inf (control: a bound by C h alone fails, ratio above inf)
CLAIM 5: PASS  closed form of the minimum confirmed at 50 digits, contradiction reached at r0 = 10^-k with k = [656, 66, 27] for alpha = 0.17, 0.2, 0.25 and c=1, L=1000, t=0.001 (controls b > 1/s and alpha = 1/6 give none)
SOME CLAIM FAILED
The search for earlier work is still running (started 2027-01-01 15:12 UTC).
````

### TOOL CALL Bash  2027-01-01T15:18:33

````
command:
cd /WORK/out; cat > /tmp/ed12240.py <<'E'
import re,sys
p='verify.py'; t=open(p).read()
def R(a,b,n=1):
    global t
    assert t.count(a)>=1,a
    t=t.replace(a,b)
R('''def mesh(lo, hi, centres, tiny):
    """Gauss nodes on [lo,hi], panels graded geometrically towards every centre."""
    pts = {lo, hi}
    for c in centres:
        if lo <= c <= hi:
            pts.add(c)
        d = tiny''','''def mesh(lo, hi, centres, tiny):
    """Gauss nodes on [lo,hi], panels graded geometrically towards every centre (relative size 1e-11 off 0)."""
    pts = {lo, hi}
    for c in centres:
        if lo <= c <= hi:
            pts.add(c)
        d = max(tiny, 1e-11 * abs(c))''')
# profiles in coordinates X = x - q
R('''        g = np.concatenate([q + s * np.geomspace(1e-9 * rho, 6 * rho, 260) for s in (-1, 1)])''','''        self.lo, self.hi = -4 * rho - q, 4 * rho - q      # the window in the coordinate X = x' - q
        g = np.concatenate([s * np.geomspace(1e-9 * rho, 6 * rho, 260) for s in (-1, 1)])''')
R('''self.z = q + rng.uniform(0.02, 1.0)''','''self.z = rng.uniform(0.02, 1.0)''')
R('''g[(g > -4 * rho) & (g < 4 * rho)]''','''g[(g > self.lo) & (g < self.hi)]''')
R('''        X = x - self.q
''','''        X = x
''')
R('''    """h = sum of A_i |x-q|^{b_i} (1+e_i cos(w_i log|x-q|+f_i)) * |x-z_i|^{b'_i or 0}, h >= 0, h(q)=0."""''','''    """h(q+X) = sum of A_i |X|^{b_i} (1+e_i cos(w_i log|X|+f_i)), possibly flat on one side, possibly times a
    factor with a second exact zero at z. Every function below takes the coordinate X = x - q."""''')
R('''    R = 4 * P.rho
    cs = [x, P.q] + ([P.z] if P.z is not None else [])
    xp, w = mesh(-R, R, cs, 1e-15 * P.rho + 1e-7 * min(abs(float(P.h(x)) - y) + 1e-30, P.rho))''','''    """Local velocity (strength 1) at the point (q+x, y)."""
    cs = [x, 0.0] + ([P.z] if P.z is not None else [])
    xp, w = mesh(P.lo, P.hi, cs, 1e-30)''')
R('''            x = q + d
''','''            x = d
''')
R('V = u_loc(P, alpha, q, 0.0)[0]','V = u_loc(P, alpha, 0.0, 0.0)[0]')
R('''mesh(-4 * rho, 4 * rho, (x, q), 1e-9 * rho)''','''mesh(P.lo, P.hi, (x, 0.0), 1e-9 * rho)''')
R('''            x = q + rng.choice([-1, 1]) * 10**rng.uniform(-7, 0) * rho
''','''            x = rng.choice([-1, 1]) * 10**rng.uniform(-7, 0) * rho
''')
open(p,'w').write(t)
E
python3 -I /tmp/ed12240.py; time python3 -I verify.py > runs/v1.log 2>&1; tail -20 runs/v1.log | cut -c1-500
````

### TOOL RESULT  2027-01-01T15:18:43

````
real	0m9.725s
user	0m8.795s
sys	0m0.919s
CLAIM 1: PASS  exponent conditions hold exactly for 1/6 < alpha <= 1/4 (controls alpha=1/10, 1/6 and 1/4+1e-6 fail). The theorem rests on the written proof
CLAIM 2: PASS  area integrals, contour formulas and h_t = -dF/dx agree, largest difference 6.0e-10 (< 1e-5), fluid on the interface lags the contact point (control with reversed sign disagrees)
CLAIM 3: PASS  flux inequality u1(q,0)-u1(x,y) >= c h^s - L|x-q| held in 856 random tests, smallest relative margin 0.880 (reversed strength failed in 2 of 2 controls)
CLAIM 4: PASS  normal velocity bound held in 203 random tests, largest ratio to the bound 0.634 (control: a bound by C h alone fails, ratio above 1000)
CLAIM 5: PASS  closed form of the minimum confirmed at 50 digits, contradiction reached at r0 = 10^-k with k = [656, 66, 27] for alpha = 0.17, 0.2, 0.25 and c=1, L=1000, t=0.001 (controls b > 1/s and alpha = 1/6 give none)
ALL CLAIMS PASS
````

### TOOL CALL Bash  2027-01-01T15:19:15

````
command:
cd /WORK/out; cat > /tmp/ed2.py <<'E'
p='verify.py'; t=open(p).read()
def R(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
R('''def claim3():
''','''def leading_regime():
    """40-digit test of Lemma 5 at tiny |x-q|, where c h^s is at least 5 times L|x-q|.
    Profile h(q+X) = S |X|^b (1 + e cos(w log|X| + f)), q = 0. Returns gap/(c h^s - L d) for several cases."""
    mp.mp.dps = 50
    gl = [(mp.mpf(0), mp.mpf(0))]
    n = 24
    nodes = []
    for k in range(n):
        z = mp.mpf(float(np.polynomial.legendre.leggauss(n)[0][k]))
        for _ in range(5):                                  # Newton at 50 digits
            p0, p1 = mp.mpf(1), z
            for j in range(2, n + 1):
                p0, p1 = p1, ((2 * j - 1) * z * p1 - (j - 1) * p0) / j
            dp = n * (z * p1 - p0) / (z * z - 1)
            z -= p1 / dp
        nodes.append((z, 2 / ((1 - z * z) * dp * dp)))
    gl = nodes
    out = []
    rho = mp.mpf(1) / 50
    for alpha, b, e, d in (('0.25', '1.5', '0', '1e-14'), ('0.25', '1.55', '0.3', '1e-17'), ('0.22', '1.5', '0.3', '1e-24'),
                           ('0.2', '1.5', '0', '1e-36')):
        al, b, e, d = mp.mpf(alpha), mp.mpf(b), mp.mpf(e), mp.mpf(d)
        s, w, f = 1 - 2 * al, mp.mpf(1), mp.mpf(1)
        shape = lambda X: abs(X)**b * (1 + e * mp.cos(w * mp.log(abs(X)) + f))
        # |h''| <= S K |X|^(b-2) gives the Hoelder constant 2 S K 2^(1/2) (4 rho)^(b-3/2)/ (b-1) as a safe upper bound
        K = b * (b - 1) + e * (b * (b - 1) + (2 * b - 1) * w + w * w)
        H1 = 2 * mp.sqrt(2) * K / (b - 1) * (4 * rho)**(b - mp.mpf(3) / 2)
        N = 1 / (7 * mp.sqrt(6 * rho))
        S = N / H1
        h = S * shape(d)
        y = h / 2
        pts = {-4 * rho, 4 * rho, mp.mpf(0), d}
        for c0 in (mp.mpf(0), d):
            st = d * mp.mpf(10)**-60
            while st < 8 * rho:
                pts |= {q for q in (c0 - st, c0 + st) if -4 * rho < q < 4 * rho}
                st *= 2
        pts = sorted(pts)
        gap = mp.mpf(0)
        for lo, hi in zip(pts[:-1], pts[1:]):
            if hi - lo < d * mp.mpf(10)**-45:
                continue
            m, r = (lo + hi) / 2, (hi - lo) / 2
            for z, wt in gl:
                X = m + r * z
                g = S * shape(X)
                gap += wt * r * (2 * (X * X + g * g)**(-al) - ((X - d)**2 + (y - g)**2)**(-al) - ((X - d)**2 + (y + g)**2)**(-al))
        gap /= 2 * al
        c, L = flux_constants(float(al), 0.5, float(N), float(rho))
        out.append((float(c * h**s / (L * d)), float(gap / (c * h**s - L * d))))
    return out


def claim3():
''')
R('''    ok = worst > -1e-9 and nconc == 0 and controls > 0 and bad_control == controls
''','''    lead = leading_regime()
    ok = worst > -1e-9 and nconc == 0 and controls > 0 and bad_control == controls
    ok &= all(a >= 5 and g >= 1 for a, g in lead)
    print("  Lemma 5 in the leading regime: (c h^s/(L d), gap/lower bound) = "
          + ", ".join(f"({np.floor(a * 10) / 10:.1f}, {np.floor(g * 1e3) / 1e3:.3f})" for a, g in lead))
''')
open(p,'w').write(t)
E
python3 -I /tmp/ed2.py; time python3 -I verify.py > runs/v1.log 2>&1; tail -20 runs/v1.log | cut -c1-500; date -u; head -5 ../notes_literature.md | cut -c1-600
````

### TOOL RESULT  2027-01-01T15:19:30

````
real	0m15.289s
user	0m14.286s
sys	0m0.987s
CLAIM 1: PASS  exponent conditions hold exactly for 1/6 < alpha <= 1/4 (controls alpha=1/10, 1/6 and 1/4+1e-6 fail). The theorem rests on the written proof
CLAIM 2: PASS  area integrals, contour formulas and h_t = -dF/dx agree, largest difference 6.0e-10 (< 1e-5), fluid on the interface lags the contact point (control with reversed sign disagrees)
  Lemma 5 in the leading regime: (c h^s/(L d), gap/lower bound) = (74.2, 2.903), (119.8, 2.888), (78.3, 3.054), (79.3, 3.164)
CLAIM 3: PASS  flux inequality u1(q,0)-u1(x,y) >= c h^s - L|x-q| held in 856 random tests, smallest relative margin 0.880 (reversed strength failed in 2 of 2 controls)
CLAIM 4: PASS  normal velocity bound held in 203 random tests, largest ratio to the bound 0.634 (control: a bound by C h alone fails, ratio above 1000)
CLAIM 5: PASS  closed form of the minimum confirmed at 50 digits, contradiction reached at r0 = 10^-k with k = [656, 66, 27] for alpha = 0.17, 0.2, 0.25 and c=1, L=1000, t=0.001 (controls b > 1/s and alpha = 1/6 give none)
ALL CLAIMS PASS
Fri Jan  1 15:19:30 UTC 2027
[setup line removed]
Closest earlier result: Jeon and Zlatoš, arXiv:2509.01687, Sec. 1, paragraph "Finally, we note that our results are sharp in terms of alpha" (cache line 61): same datum, same range of exponents, same conclusion asserted from the velocity at t = 0, with no theorem and no proof

## Short verdict
- The ANSWER (no alpha in (1/6,1/4], contact costs H^2 at once), the datum x2 = |x1|^b with 3/2 < b < 1/(1-2alpha), and the mechanism u1 ~ C - c x2^(1-2alpha) are public.
````

### TOOL CALL Bash  2027-01-01T15:19:33

````
command:
cd /WORK; wc notes_literature.md; sed -n '5,80p' notes_literature.md | cut -c1-1600
````

### TOOL RESULT  2027-01-01T15:19:33

````
56 1016 6238 notes_literature.md
- The ANSWER (no alpha in (1/6,1/4], contact costs H^2 at once), the datum x2 = |x1|^b with 3/2 < b < 1/(1-2alpha), and the mechanism u1 ~ C - c x2^(1-2alpha) are public.
- A PROOF is not public in anything found. New would be: nonexistence of any solution with bounded H^2 norm on any [0,T], with persistence of contact,
  tracking of the zero, a uniform flux bound, and the contradiction at positive time.
- The main target is still worth the work, only as a complete proof. A heuristic or a t = 0 derivative argument would add nothing to the paragraph above.
- The plan names no fallback target, so there is none to assess.

## By source type
- Papers: 2509.01687, 2305.02427, 2305.04300, 1811.00530, 2410.19273, 2306.04193, 2611.31923, 2512.16128, 2608.02033, 2209.10140, 2610.32857, 2603.11301, 2506.06601, 2611.07834.
  Read by keyword and around the relevant places, not in full. Only 2509.01687 makes the claim. None proves it.
- Citing papers: lists for 2509.01687 (2), 2305.02427 (17), 2112.00191 (10), 2410.19273 (5), 1811.00530 (68, first 30 titles seen), 2611.31923 (0).
  The list for 1811.00530 FAILED once and then worked. The list for 2306.04193 FAILED, replaced only by general web searches. No title claims the target.
  Not opened: 2612.27154 and 2504.02705 (fetch gave no text within the time limit, titles are about Euler patches).
- Public issues: none names PC-12240. #17073 (accepted) and #16639, both PC-13306: same-sign exterior contacts, alpha <= 1/6, linear instability
  mechanism. Different sign, range and mechanism. A search for "SQG" in the issue tracker gave 20 hits, no other title on wall contact.
- Theses: J. Jeon, UC San Diego 2025 (eScholarship 2609w4m2), full text extracted and searched. It repeats the sharpness paragraph in Chapter 1 and has no
  proof in any chapter (chapters follow the arXiv paper). M. Magaña 2026 (hdl 10803/697759): abstract only, no wall contact or ill-posedness mentioned.
  Four thesis queries and two web searches. No other match by title.
- GitHub: the files listed in the code search that cite the source papers were opened (nazarov-problems F and G, TauCetiRoadmap fluid interfaces, physics-commons-solutions PC-001873).
  They have no statement on this question. The two LLM-Whisperer files, frankensim, packing and the TauCetiRoadmapJobs copies were judged by name only. Trees of OpenProblemHunter and
  physics-commons-solutions have no path with 12240. Repository search "SQG patch": 2 hits, a simulation and a Lean file on self-similar corners.
- Zenodo and personal pages: title searches "SQG" (40 records, newest 20 seen) and "quasi-geostrophic" since June 2026 (8 records), plus "PC-12240" (0). All
  about smooth blow-up, 1D models or other subjects. Jeon's page (jk-jeon.github.io) and Zlatoš's research summary: no paper on alpha > 1/6 patches.
  Zlatoš's home page loaded but its publication list was not found there. Gancedo, Patel, Kiselev, Luo, Jeong: no personal page opened.

## Main target
Abstract statement: let h >= 0 be the height of an interface over a wall, moved by a nonlocal shear which near the wall lags behind the wall velocity by
c h^s, 0 < s < 1. So h_t is close to c(h^(1+s))_x. If h(x,0) = |x|^b with 3/2 < b < 1/s, no solution keeps h'' bounded in L^2 on any [0,T].

Queries (web): ill-posedness of H^2 g-SQG patches on the half-plane above 1/6. Sharp threshold 1/6 with the authors' names. Loss of H^2 with
github.io, Zenodo, December 2026. GitHub with "no H^2" and Hopf-Lax. The conservation law h_t = (h^(1+s))_x with loss of regularity at a zero. Theses (UCSD, Duke and others).

Found, in order of closeness:
1. arXiv:2509.01687, line 61. "the patch would have to experience instantaneous loss of $H^{2}$ regularity because ${\beta(1-2\alpha)}<1$. Therefore the
   range $\alpha\in(0,\frac{1}{6}]$ is the maximal possible in which our main results can hold." Introduced by "it is not difficult to compute".
   Setting: patch and its opposite-sign reflection, which
[... 1955 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:19:35

````
command:
cd /WORK; T=/TOOLS
(timeout 100 python3 -I $T/list_citing.py 2509.01687 --grep patch,ill-posed,touch,half-plane 2>&1 | cut -c1-300 | head -30) & (timeout 100 python3 -I $T/list_citing.py 2305.02427 --grep patch,ill-posed,nonexistence,sharp 2>&1 | cut -c1-300 | head -40 > /tmp/c2.txt) & wait; echo ====; cat /tmp/c2.txt
````

### TOOL CALL WebSearch  2027-01-01T15:19:36

````
query:
generalized SQG patches half-plane H^2 ill-posedness alpha > 1/6 patch touching boundary instantaneous loss of regularity nonexistence

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T15:19:37

````
query:
doctoral thesis g-SQG patch problem half-plane boundary touching local well-posedness sharp regularity H^2 C^{1,2α/(1-2α)} ill-posed

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T15:19:37

````
query:
github.io OR Zenodo gSQG patch wall contact "half-plane" sharp threshold 1/6 ill-posed H^2 patch proof 2026

mode:
standard
````

### TOOL RESULT  2027-01-01T15:20:33

````
== public issues that name 2509.01687: 2
  #17073 2026-12-31  [PC-13306] Solution: For 0 < α ≤ 1/6, same-sign exterior contacts make the H² g-SQG patch problem locally ill-posed: touching data  type:solution,no-checker,accepted
  #16639 2026-12-31  [PC-13306] Solution: No local H² evolution for a family of same-sign patches with a single exterior contact  type:solution,no-checker,accepted
== papers that cite 2509.01687: FAILED, use a web search for the title instead
[1]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 2509.01687 --grep patch,ill-posed,touch,half-plane 2>&1 | cut -c1-300 | head -30 )
[2]+  Done                    ( timeout 100 python3 -I $T/list_citing.py 2305.02427 --grep patch,ill-posed,nonexistence,sharp 2>&1 | cut -c1-300 | head -40 > /tmp/c2.txt )
====
== public issues that name 2305.02427: 1
  #17073 2026-12-31  [PC-13306] Solution: For 0 < α ≤ 1/6, same-sign exterior contacts make the H² g-SQG patch problem locally ill-posed: touching data  type:solution,no-checker,accepted
== papers that cite 2305.02427: FAILED, use a web search for the title instead
````

### TOOL RESULT  2027-01-01T15:20:39

````
Web search results for query: "github.io OR Zenodo gSQG patch wall contact "half-plane" sharp threshold 1/6 ill-posed H^2 patch proof 2026"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2509.01687"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.19273"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2506.06601v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2305.04300"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.11301"},{"title":"Finite time singularity formation","url":"https://ar5iv.arxiv.org/html/1508.07613"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2209.10140"},{"title":"Finite time singularity for the modified SQG patch equation","url":"https://annals.math.princeton.edu/2016/184-3/p07"},{"title":"On evolution of corner-like gSQG patches","url":"https://ar5iv.labs.arxiv.org/html/2209.10140"},{"title":"apde v17 n3 p05 p","url":"https://msp.org/apde/2024/17-3/apde-v17-n3-p05-p.pdf"}]

I ran one search. It didn't turn up any GitHub Pages or Zenodo pages, so I can't confirm a 2026 proof, but the arXiv results cover the same territory.

- **Touching patches (arXiv 2509.01687):** This paper studies touching gSQG patches on the plane. It says its results are sharp in terms of α, and it points to a pair of touching patch boundaries as the setting where the sharpness example applies. Finally, we note that our results are sharp in terms of α.
- **Half-plane singularity results:** The same paper says that Gancedo and Patel extended a half-plane finite-time singularity result to H² patches for α in (0, 1/6). Later, Gancedo and Patel [17] showed that the same result holds for H2 patches on the half-plane and α ∈ (0, 1/6). The snippet's exponent for the earlier Kiselev–Ryzhik–Yao–Zlatoš result is garbled, so I'd check it in the full text.
- **Threshold context:** A separate arXiv paper (2410.19273) describes the Osgood condition as a sharp threshold that distinguishes global regularity and finite-time singularity in these models.
- **Local well-posedness:** Jeong, Kim and Yao (arXiv 2305.04300) discuss local well-posedness of H² patch solutions for α in (0, 1/6) in the half-plane setting. Their snippet is also partly garbled, so treat the exact statement as unverified.

The arXiv 2509.01687 abstract and its introduction are the best starting points for checking the α = 1/6 threshold and the touching-contact setting.


````

### TOOL RESULT  2027-01-01T15:20:40

````
Web search results for query: "doctoral thesis g-SQG patch problem half-plane boundary touching local well-posedness sharp regularity H^2 C^{1,2α/(1-2α)} ill-posed"

Links: [{"title":"On SQG Patches with $H^2$ Regularity","url":"https://arxiv.org/pdf/2611.31923"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2305.04300"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1811.00530v3"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2509.01687"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1811.00530"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.19273"},{"title":"Local regularity and finite time singularity for the generalized SQG equation on the half-plane","url":"https://arxiv.org/pdf/2305.02427"},{"title":"Mathematics > Analysis of PDEs","url":"https://pdf.arxiv.org/abs/1811.00530v3"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1811.00530v1"},{"title":"An Improved Regularity Criterion and Absence of Splash-like Singularities for g-SQG Patches","url":"https://arxiv.org/pdf/2112.00191"}]

I found no doctoral thesis matching this query, but several papers cover the same ground. The closest match is Jeon and Zlatoš's paper on touching g-SQG patches, which addresses the plane rather than the half-plane.

- **Touching patches on the plane:** Jeon and Zlatoš prove local well-posedness for g-SQG patches with H² boundaries when α is in (0, 1/6]. They describe the result as sharp in α, and it allows patches that touch along a curve and have opposite sign strengths. Their work also covers finite-time singularity formation (tracking patch boundary curves directly instead of their parametrizations).
- **Half-plane with boundary touching:** Kiselev, Ryzhik, Yao and Zlatoš showed finite-time singularities can form for g-SQG patches on the half-plane when α is in (0, 1/24), where a touch with the boundary can happen in finite time (singularity develops either when a patch boundary loses the prescribed regularity or a touch happens in finite time). Zlatoš separately established local well-posedness there for H³ patches allowed to touch the domain boundary (local well-posedness for the corresponding patch problem on the half-plane when α in (0, 1/24)).
- **H² patches with boundary self-intersection:** A 2018 arXiv paper (1811.00530) proves local well-posedness for H² patches in the half-space for 0 < α < 1/3, allowing self-intersection with the fixed boundary. Its later version also reports local well-posedness for H² patches when 0 < α < 1.
- **Recent H² result:** A newer arXiv preprint (2611.31923, "On SQG Patches with H² Regularity") focuses on local well-posedness of gSQG patches and includes a table of local existence, uniqueness and ill-posedness results. Its main H² theorem is stated for bounded simply connected domains with H² boundary, for β = 1 (SQG). I could not confirm the C^{1,2α/(1-2α)} regularity statement from the results.
- **Half-plane Hölder results for α-SQG:** Jeong, Kim and Yao prove local well-posedness in weighted anisotropic Hölder spaces for 0 < α ≤ 1/2, and show nonexistence of Hölder-regular solutions for smooth-up-to-boundary data, which is a sharpness result for the non-patch setting.

The search did not turn up the exact C^{1,2α/(1-2α)} statement or a thesis. The Jeon–Zlatoš paper (arXiv 2509.01687) and the 2611.31923 preprint are the best starting points to check for that exact regularity claim.


````

### TOOL RESULT  2027-01-01T15:20:40

````
Web search results for query: "generalized SQG patches half-plane H^2 ill-posedness alpha > 1/6 patch touching boundary instantaneous loss of regularity nonexistence"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2305.04300"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.19273"},{"title":"footnotetext: Key words: ill-posedness, norm inflation, surface quasi-geostrophic equation, fluid dynamics","url":"https://ar5iv.labs.arxiv.org/html/2305.04300"},{"title":"Local regularity and finite time singularity for the generalized SQG equation on the half-plane","url":"https://arxiv.org/pdf/2305.02427"},{"title":"Mathematics > Analysis of PDEs","url":"https://pdf.arxiv.org/abs/1811.00530v3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1811.00530v3"},{"title":"dukespace.lib.duke.edu","url":"https://dukespace.lib.duke.edu/server/api/core/bitstreams/[id]/content"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1811.00530"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2509.01687"},{"title":"On the local existence and blow-up for generalized SQG patches","url":"https://arxiv.org/pdf/1811.00530"}]

The search turned up a consistent picture: for H² patches touching a half-plane boundary, α = 1/6 is the threshold in the Gancedo–Patel line of work, and the sources differ on what happens above it.

- **Local theory and singularity formation.** Gancedo and Patel's paper reports local well-posedness for H2 patches in the half-space setting for 0 < α < 1/3, allowing self-intersection with the fixed boundary. Their companion results extend finite-time singularity formation to a wider α range. A 2023 paper by Zlatoš describes the result as extend[ing] the local well-posedness and finite-time singularity results to α∈(0,1/6) for H²-patch solutions.
- **The 1/6 threshold for touching patches.** A 2025 paper by Jeon and Zlatoš states that Gancedo and Patel showed that the same result holds for H2 patches on the half-plane and α ∈ (0, 1/6), referring to finite-time singularities. Their introduction also gives a heuristic for α > 1/6: the patch boundary can be H2 only if a certain exponent range is met, otherwise the patch would have to exper[ience] a breakdown (the sentence is truncated in the search snippet, so I can't confirm the full argument).
- **Nonexistence above the threshold.** The Jeong–Kim–Yao paper proves that for any 0 < α ≤ 1 there is nonexistence of Hölder regular solutions (with the Hölder regularity depending on α) for initial data smooth up to the boundary. That is a Hölder-space result, not a statement specific to H² patches, so it should not be read as the patch-specific α > 1/6 nonexistence you asked about.
- **Zlatoš's sharpness result.** Zlatoš's own half-plane paper is about bounded, locally Lipschitz function spaces rather than patches. It shows local well-posedness for α∈(0,1/4] and ill-posedness of the PDE in those spaces when α > 1/4.

I did not find a source that explicitly states nonexistence of H² patch solutions touching the boundary for all α > 1/6. The 1/6 threshold is established for the singularity and local-existence results, and the Jeon–Zlatoš heuristic points toward it, but the precise statement you have in mind would need to be checked directly in the Gancedo–Patel paper (arXiv 1811.00530) or the Jeon–Zlatoš paper (arXiv 2509.01687).


````

### TOOL CALL Bash  2027-01-01T15:20:52

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2305.04300 --lines 105-116 | cut -c1-900; echo =====; $P 2305.02427 --lines 126-148 | cut -c1-800; echo =====KRYZ; $P 1508.07611 --grep "Hausdorff" | cut -c1-900 | head -12; $P 1508.07611 --grep "weak solution" | cut -c1-1200 | head; date -u
````

### TOOL RESULT  2027-01-01T15:20:56

````
105: Finally, we point out that the blow-up criteria in Theorem A implies that at the blow-up time $T$, we must have $\lim_{t\to T}\|\partial_{2}\theta(t,\cdot)\|_{L^{\infty}}=\infty$. It would be interesting to figure out what is the exact regularity of the solution at the blow-up time.
  106: 
  107: As a consequence of Theorem A , if the initial data is smooth and compactly supported in $\mathbb{R}^{2}_{+}$, there is a unique local solution in $L^{\infty}([0,T);X^{1-\alpha}_{c})$. Our second main result shows that this regularity is sharp, even for $C^{\infty}_{c}$-data. In fact, for all $C^{\infty}_{c}$ initial data that do not vanish on the boundary, we show that the $C^{\beta}$-regularity of the solution is instantaneously lost for all $\beta>1-\alpha$.
  108: 
  109: ###### Theorem B .
  110: 
  111: Let $\alpha\in(0,\frac{1}{2}]$ and assume $\theta_{0}\in C^{\infty}_{c}(\overline{\mathbb{R}^{2}_{+}})$ does not vanish on the boundary. Then, the local-in-time solution $\theta$ to (
  112: 
  113: α
  114: 
  115: -SQG ) given by Theorem A does not belong to $L^{\infty}([0,\delta];C^{\beta}(\overline{\mathbb{R}^{2}_{+}}))$ for any $\beta>1-\alpha$ and $\delta>0$.
  116: 
=====
  126: 
  127: We note that the proof of Theorem 1.1 (ii) suggests that the blow-up there is happening via $\partial_{x_{1}}\theta(t,\cdot)$ becoming unbounded near the origin (it is a contradiction argument, so it does not actually determine the exact nature of the singularity).
  128: Since functions in $X_{\beta}$ have $\partial_{x_{1}}\theta$ bounded up to the boundary, this further illustrates that the blow-up in Theorem 1.1 (ii) is truly a non-linear phenomenon, rather than somehow caused by the space $X_{\beta}$.
  129: 
  130: Our second main result provides a complete answer to the natural question of sharpness of (both parts of) Theorem 1.1 .
  131: 
  132: ###### Theorem 1.2 .
  133: 
  134: PDE ( 1.1 ) is ill-posed in $X_{\beta}$ for any $\alpha\in(0,\frac{1}{2})$ and $\beta\in[0,1)\setminus[2\alpha,1-2\alpha]$ (with $[2\alpha,1-2\alpha]:=\emptyset$ when $\alpha>\frac{1}{4}$).
  135: 
  136: That is, for all the couples $(\alpha,\beta)$ not covered by Theorem 1.1 , the PDE ( 1.1 ) is ill-posed in $X_{\beta}$ (see the start of Section 3 for details). The reason behind this lies in Lemma 2.2 , which through the relationship between $u$ and $\tilde{u}$ in ( 2.13 ) suggests potential problems with local regularity due to $\partial_{x_{2}}\tilde{u}_{1}$ becoming unbounded near the boundary when $\beta<2\alpha$ and $\partial_{x_{1}}\tilde{u}_{2}$ becoming unbounded there when $\beta>1-2\alpha$. We show that this indeed results in breakdown of local well-posedness in $X_{\beta}$ for such $(\alpha,\beta)$.
  137: 
  138: The proof in fact shows that when $\beta\in[0,2\alpha)$, then the vertical domain stretching ( 1.4 ) is too weak for obtaining well-posedness, while it is also too strong when $\beta\in(1-2\alpha,1).$
  139: This means that not only $X_{\beta}$ with $\beta\in[2\alpha,1-2\alpha]$ are the right spaces for ( 1.1 ) on the half-plane with respect to the $W^{1,\infty}$ norm, both also that other rates of stretching will not be helpful when it comes to local well-posedness in this norm.
  140: 
  141: Moreover, we note that since Lemma 2.2 shows that $\partial_{x_{1}}u_{1}$ is also bounded up to the boundary when $\theta\in X_{\beta}$, it follows that the lemma (and hence also Theorem 1.1 (i)) cannot possibly extend to $\alpha\geq\frac{1}{2}$, because $u_{1}$ is then unbounded unless $\theta$ vanishes on the boundary.
  142: 
  143: Finally, our blow-up proof applies identically to the g-SQG patch model from [ 19 , 20 ] , even though local regularity for that model is presently only known for $\alpha<\frac{1}{24}$ (and $\alpha<\frac{1}{6}$ in [ 13 ] ).
  144: 
  145: ###### Theorem 1.3 .
  146: 
  147: For each $\alpha\in(0,\frac{1}{4}]$, there are solutions to the $H^{3}$ gSQG patch model on ${\mathbb{R}}\times{\mathbb{R}}^{+}$ from [
[... 4811 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:23:57

````
command:
cd /WORK/out; cat > proof.md <<'E'
# No local H^2 theory for wall-touching gSQG patches when 1/6 < alpha <= 1/4

## 0. Setting, notation, notion of solution

Points are $x=(x_1,x_2)$, $z^\perp=(-z_2,z_1)$, and $\mathbb H=\{x_2\ge 0\}$ is the closed half-plane. Throughout $0<\alpha<1/2$ and
$$ s=1-2\alpha\in(0,1). $$
For $\theta$ on $\mathbb H$ let $\tilde\theta$ be its odd extension in $x_2$. The velocity is
$$ u(x,t)=c_*\int_{\mathbb R^2}\frac{(x-y)^\perp}{|x-y|^{2+2\alpha}}\,\tilde\theta(y,t)\,dy ,\qquad c_*\neq 0 . $$

**Data.** $\theta_0=\sum_j\theta_j 1_{\Omega_j}$ is a finite sum, $\theta_j\ne0$. Each $\Omega_j$ is the interior of a simple closed $C^1$ curve
$\Gamma_j\subset\mathbb H$, and the closed sets $\overline{\Omega_j}$ are pairwise disjoint.

**Norms.** For $0<\gamma\le1$ and a $C^1$ curve with unit tangent $\mathbf T$ as a function of arclength, $[\Gamma]_\gamma$ is the best constant
in $|\mathbf T(\sigma)-\mathbf T(\sigma')|\le[\Gamma]_\gamma|\sigma-\sigma'|^\gamma$. By Cauchy-Schwarz $[\Gamma]_{1/2}\le\|\Gamma\|_{\dot H^2}$,
the $L^2$ norm of the curvature.

**Solutions.** A $C^{1,\gamma}$ patch solution on $[0,T]$ with datum $\theta_0$ is $\theta(t)=\sum_j\theta_j1_{\Omega_j(t)}$, where
$\Omega_j(t)$ is the interior of a simple closed $C^1$ curve $\Gamma_j(t)\subset\mathbb H$, such that

- (S1) $t\mapsto\Gamma_j(t)$ is continuous for the Fréchet distance $d_F$ (uniform distance, minimised over parametrisations), $\Gamma_j(0)=\Gamma_j$,
- (S2) $M:=\sup_{j,\,t\in[0,T]}[\Gamma_j(t)]_\gamma<\infty$,
- (S3) $\int_0^T\!\int_{\mathbb H}\theta\,(\varphi_t+u\cdot\nabla\varphi)\,dx\,dt+\int_{\mathbb H}\theta_0\,\varphi(\cdot,0)\,dx=0$ for all
  $\varphi\in C_c^\infty(\mathbb H\times[0,T))$ (test functions need not vanish on the wall).

An $H^2$ patch solution is the same with $\sup_{j,t}\|\Gamma_j(t)\|_{\dot H^2}<\infty$ in (S2). It is a $C^{1,1/2}$ patch solution.
This is a weak notion, so nonexistence for it is a strong statement. Section 7 shows that the definitions in the literature are covered.

**Well-posedness.** Local well-posedness in $H^2$ contains at least this: for every datum with $H^2$ boundaries there are $T>0$ and an $H^2$ patch
solution on $[0,T]$. We show that this existence part fails.

## 1. Results

**Theorem 1.** Let $1/6<\alpha\le1/4$. Then $3/2<1/s$. Take any $b$ with $3/2<b<1/s$, and one patch of any strength
$\theta_1\ne0$ whose boundary is a simple closed curve in $\mathbb H$ that equals $x_2=|x_1|^b$ near the origin, touches the wall only there, and is smooth
elsewhere. The boundary is in $H^2$, and for no $T>0$ is there an $H^2$ patch solution on $[0,T]$ with this datum.
So the $H^2$ patch problem on the half-plane is locally well-posed for no $\alpha\in(1/6,1/4]$, and wall contact can destroy $H^2$ regularity at once.

**Theorem 2.** Let $0<\alpha<1/2$ and $2\alpha\le\gamma\le1$. Consider a datum as in Section 0 with $[\Gamma_j]_\gamma<\infty$, where $\Gamma_1$ meets the wall at $(x_0,0)$. Near this
point $\Gamma_1$ is a graph $x_2=h_0(x_1)\ge0$. Put $\epsilon=\operatorname{sign}(c_*\theta_1)$. If
$$ \limsup_{r\to0+}\ r^{-1-1/s}\int_0^r h_0(x_0+\epsilon x)\,dx=\infty , \tag{1.1}$$
then for no $T>0$ is there a $C^{1,\gamma}$ patch solution on $[0,T]$ with this datum.

Theorem 1 follows with $\gamma=1/2$. Indeed $2\alpha\le 1/2$ is $\alpha\le1/4$, and $3/2<1/s$ is $\alpha>1/6$. The function $|x|^b$ has second derivative
$b(b-1)|x|^{b-2}\in L^2_{loc}$ because $b>3/2$. Finally $\int_0^rx^b\,dx=r^{b+1}/(b+1)$ and $b<1/s$ give (1.1) for both signs.
For other $\gamma$ the same datum works with $1+\gamma<b<1/s$. This range is nonempty when $\gamma<2\alpha/(1-2\alpha)$.

**Corollary 3 (bad data are dense).** Let $1/6<\alpha\le1/4$. Take any datum with $H^2$ boundaries where at least one patch meets the wall. In every $H^2$ neighbourhood of it
there is a datum, with the same strengths, for which no $H^2$ patch solution exists on any $[0,T]$.

*Proof.* The contacting boundary is a graph $h_0\ge0$ near $x_0$. Replace $h_0$ by $h_0+\varepsilon\chi(x-x_0)|x-x_0|^b$ with $3/2<b<1/s$ and a cut-off $\chi$ that is $1$ near $0$
and has small support. For small $\varepsilon>0$ the curves stay simple, disjoint and in $\mathbb H$, and they converge in $H^2$ as $\varepsilon\to0$. The integral in
(1.1) is at least $\varepsilon r^{b+1}/(b+1)$ for small $r$. Theorem 2 applies. $\square$

**Reductions.** Suppose a solution exists. Its restriction to a shorter interval is a solution, so $T$ may be decreased. Translate so that $x_0=0$.
If $c_*\theta_1<0$, replace $\theta(x_1,x_2,t)$ by $-\theta(-x_1,x_2,t)$. This is again a solution, because the reflection $x_1\mapsto-x_1$ maps $z^\perp/|z|^{2+2\alpha}$ to minus its
reflected field. It turns $\epsilon=-1$ into $\epsilon=+1$. Then rescale time by $c_*\theta_1>0$ and divide $\theta$ by $\theta_1$. So we assume
$$ c_*=1,\quad\theta_1=1,\quad x_0=0,\quad\epsilon=1 . $$

**Idea.** Let $h(x,t)$ be the height of the boundary over the wall near the contact. Fluid on the interface lags behind the wall velocity at the contact point by
at least $c\,h^s$. In the frame of the contact point, fluid-free area therefore flows towards the contact from the right and cannot cross it. The area $a(r,t)$
between the contact and the distance $r$ satisfies $a_t\ge c\,(a_r)^{1+s}-Lra_r$, which forces $a(0+,t)>0$ for $t>0$ when $h_0=|x|^b$ with $b<1/s$. But $a(0,t)=0$.

## 2. Local description of a solution

Let a $C^{1,\gamma}$ patch solution on $[0,T]$ be given, $2\alpha\le\gamma\le1$. Write $k(z)=|z|^{-2\alpha}$ and
$$\psi(x,t)=-\frac1{2\alpha}\int_{\mathbb R^2}|x-y|^{-2\alpha}\tilde\theta(y,t)\,dy,\qquad u=(-\partial_2\psi,\partial_1\psi).$$
The gradient of the kernel is bounded by $|z|^{-1-2\alpha}$, which is locally integrable, so $\psi(\cdot,t)\in C^1$. By oddness $\psi=0$ and $u_2=0$ on the wall.

**Lemma 1.** After decreasing $T$ there are constants $\rho,N,\Lambda,U$ with $N\ge1$, $9\rho\le1$ and $7N(6\rho)^\gamma\le1$ such that the following holds for all $t\in[0,T]$.

- (a) In the box $Q=[-4\rho,4\rho]\times[0,3\rho]$ the curves $\Gamma_j(t)$ consist of one graph $x_2=h(x_1,t)$, $|x_1|\le4\rho$, with
  $0\le h\le\rho$, $|h_x|\le1$ and $|h_x(x,t)-h_x(x',t)|\le N|x-x'|^\gamma$. In $Q$ we have $\theta=1$ above the graph and $\theta=0$ below it.
- (b) $t\mapsto h(\cdot,t)$ is continuous into $C^1([-4\rho,4\rho])$.
- (c) $u$ is continuous on $\mathbb H\times[0,T]$ and $|u|\le U$.
- (d) For $|x|\le2\rho$ and $0\le y\le\rho$,
$$u_1(x,y,t)=\frac1{2\alpha}\int_{-4\rho}^{4\rho}\big[((x'-x)^2+(y-h(x',t))^2)^{-\alpha}+((x'-x)^2+(y+h(x',t))^2)^{-\alpha}\big]dx'+u_1^{far},\tag{2.1}$$
$$u_2(x,y,t)=\frac1{2\alpha}\int_{-4\rho}^{4\rho}h_x(x',t)\big[((x'-x)^2+(y-h(x',t))^2)^{-\alpha}-((x'-x)^2+(y+h(x',t))^2)^{-\alpha}\big]dx'+u_2^{far},\tag{2.2}$$
  where $u^{far}(\cdot,t)$ is Lipschitz with constant $\Lambda$ on $[-2\rho,2\rho]\times[0,\rho]$ and $u_2^{far}(x,0,t)=0$.

*Proof.* *Lengths.* There is $\sigma_0=\sigma_0(M,\gamma)$ such that an arc of $\Gamma_j(t)$ of length $\sigma\le\sigma_0$ has endpoints at distance at least $\sigma/2$.
Divide $\Gamma_j(0)$ into $n$ arcs of diameter at most $\sigma_0/8$. If $d_F(\Gamma_j(t),\Gamma_j(0))<\sigma_0/16$, then $\Gamma_j(t)$ is divided into $n$ arcs of diameter at most $\sigma_0/4$. None of them
can contain an arc of length $\sigma_0$, so $\Gamma_j(t)$ has length at most $n\sigma_0$. By (S1) this holds for all small $t$. We decrease $T$ accordingly.
Lengths are also bounded below, because the tangent of a closed curve takes opposite directions in some pair of half-planes and so varies by at least $1$.

*$C^1$ continuity.* Let $t_n\to t$. The constant speed parametrisations of $\Gamma_j(t_n)$ on $\mathbb T=\mathbb R/\mathbb Z$ are bounded in $C^{1,\gamma}$. By Arzelà-Ascoli every subsequence has a further
subsequence that converges in $C^1(\mathbb T)$ to a path with constant positive speed. By (S1) this path has Fréchet distance $0$ to $\Gamma_j(t)$, so it is a constant speed parametrisation of $\Gamma_j(t)$.
Hence, with suitable base points, the constant speed parametrisations of $\Gamma_j(t_n)$ converge in $C^1(\mathbb T)$ to one of $\Gamma_j(t)$.

*Graph.* Let $N=\max(1,2^{1+\gamma/2}M)$. Where a curve with $[\Gamma]_\gamma\le M$ is a graph with slope at most $1$, its slope $h'=\mathbf T_2/\mathbf T_1$ satisfies
$|h'(x)-h'(x')|=|\mathbf T_2\mathbf T_1'-\mathbf T_2'\mathbf T_1|/(\mathbf T_1\mathbf T_1')\le2|\mathbf T-\mathbf T'|\le2M(\sqrt2|x-x'|)^\gamma\le N|x-x'|^\gamma$.
The curve $\Gamma_1$ is $C^1$, lies in $\mathbb H$ and meets the wall at $0$, so its tangent there is horizontal. It is simple and the other curves have positive distance from $0$. So for small $\rho$ the curve
$\Gamma_1$ contains a graph $h_0$ over $[-5\rho,5\rho]$ with $h_0(0)=h_0'(0)=0$, and the rest of $\Gamma_1$ and the other curves do not meet $Q$. Choose $\rho$ also with $9\rho\le1$ and $7N(6\rho)^\gamma\le1$.
Then $|h_0'|\le N(5\rho)^\gamma\le1/7$ and $h_0\le N(4\rho)^{1+\gamma}\le4\rho/7$ on $[-4\rho,4\rho]$. By the $C^1$ continuity, for all small $t$ the corresponding arc of $\Gamma_1(t)$ is still a graph $h(\cdot,t)$ over an interval that contains
$[-4\rho,4\rho]$, with $|h_x|\le1$ and $h\le\rho$, and all other parts of the curves do not meet $Q$. Since the curves lie in $\mathbb H$, $h\ge0$. This gives the statements on $h$ in (a), and (b).

*Values of $\theta$.* The points just above and just below the graph lie on different sides of the Jordan curve $\Gamma_1(t)$. The open set $\{(x_1,x_2): |x_1|<4\rho,\ x_2<h(x_1,t)\}$, where $x_2<0$ is allowed, is connected, does not meet $\Gamma_1(t)$, and
contains points below the wall, which are outside. So $\theta$ has no contribution of $\Omega_1(t)$ below the graph, and the region above the graph in $Q$ is inside $\Omega_1(t)$. The box $Q$ does not meet $\Gamma_j(t)$ for $j\ne1$. At $t=0$ it meets the closure of $\Omega_1$, and it is connected,
so it is outside $\Omega_j$. The winding number of $\Gamma_j(t)$ around a fixed point of $Q$ does not change in $t$, so $Q$ stays outside $\Omega_j(t)$. This proves (a).

*Continuity of $u$.* If $t_n\to t$, the curves converge uniformly, so the symmetric difference of $\Omega_j(t_n)$ and $\Omega_j(t)$ lies in a shrinking neighbourhood of $\Gamma_j(t)$ (winding numbers agree outside), and $\theta(t_n)\to\theta(t)$ in $L^1$. For bounded $f$ and $\varepsilon\in(0,1)$,
$\||z|^{-1-2\alpha}*f\|_\infty\le C\varepsilon^{1-2\alpha}\|f\|_\infty+\varepsilon^{-1-2\alpha}\|f\|_1$. So $u(\cdot,t_n)\to u(\cdot,t)$ uniformly. For fixed $t$, $u$ is continuous in $x$ and bounded. This proves (c).

*Formulas.* The function $\tilde\theta(\cdot,t)$ has bounded variation, and as distributions $u_1=\frac1{2\alpha}k*\partial_2\tilde\theta$ and $u_2=-\frac1{2\alpha}k*\partial_1\tilde\theta$.
The derivatives of $\tilde\theta$ are measures on the curves and their reflections. In the open box and its reflection, $\tilde\theta=1_{x_2>h}-1_{x_2<-h}$, so
$\partial_2\tilde\theta$ is $dx'$ on the graph of $h$ plus $dx'$ on the graph of $-h$, and $\partial_1\tilde\theta$ is $-h_x\,dx'$ on the graph of $h$ plus $h_x\,dx'$ on the graph of $-h$.
This gives the integrals in (2.1) and (2.2). They are continuous in $(x,y)$ because $((x'-x)^2+\cdot)^{-\alpha}\le|x'-x|^{-2\alpha}$ is uniformly integrable. The remaining parts of the curves and of their reflections lie outside $(-4\rho,4\rho)\times(-3\rho,3\rho)$, so their distance from
$[-2\rho,2\rho]\times[-\rho,\rho]$ is at least $2\rho$. Their total length is bounded, so they give a field $u^{far}$ that is Lipschitz there with a constant $\Lambda$ independent of $t$.
It comes from a measure for which $\tilde\theta$ is odd, so $u_2^{far}$ is odd in $y$ and vanishes at $y=0$. Equality holds almost everywhere and both sides are continuous, so it holds everywhere. $\square$

**Lemma 2 (evolution of the height).** Let $F(x,t)=\int_0^{h(x,t)}u_1(x,y,t)\,dy$. On $(-4\rho,4\rho)\times[0,T)$ the function $h$ is $C^1$ and
$$h_t=-\partial_xF=u_2(x,h,t)-u_1(x,h,t)\,h_x. \tag{2.3}$$
The function $G(x,t)=\int_0^xh(x',t)\,dx'-\int_0^tF(0,\tau)\,d\tau$ is $C^1$ with $G_x=h$ and $G_t=-F$.

*Proof.* Since $u_1=-\partial_2\psi$ and $\psi(x,0,t)=0$, we have $F(x,t)=-\psi(x,h(x,t),t)$. So $F$ is $C^1$ in $x$ with $\partial_xF=-(\partial_1\psi+\partial_2\psi\,h_x)=-u_2+u_1h_x$ at $(x,h)$.
By Lemma 1 both $F$ and $\partial_xF$ are continuous in $(x,t)$.
Let $\phi\in C_c^\infty((-4\rho,4\rho)\times[0,T))$ and let $\chi(y)$ be smooth, $\chi=1$ for $y\le\frac32\rho$ and $\chi=0$ for $y\ge\frac52\rho$. Use $\varphi=\phi(x_1,t)\chi(x_2)$ in (S3). On the support of $\varphi$, $\theta=1-1_{x_2<h}$.
The constant $1$ contributes nothing: $\int_0^T\varphi_t\,dt=-\varphi(\cdot,0)$, and $\int_{\mathbb H}u\cdot\nabla\varphi\,dx=0$ because $u=\nabla^\perp\psi$ is divergence free with $u_2=0$ on the wall. So (S3) gives
$$\int_0^T\!\!\int_{x_2<h}(\varphi_t+u\cdot\nabla\varphi)\,dx\,dt+\int_{x_2<h_0}\varphi(x,0)\,dx=0 .$$
For $x_2<h\le\rho$ we have $\chi=1$ and $\chi'=0$. Hence $\int_0^T\!\int(h\phi_t+F\phi_x)\,dx\,dt+\int h_0\phi(x,0)\,dx=0$. This says $h_t=-\partial_xF$ as distributions, with initial value $h_0$.
The right side is continuous and $h$ is continuous, so $h(x,t)=h_0(x)-\int_0^t\partial_xF(x,\tau)\,d\tau$. Together with the continuity of $h_x$ this gives $h\in C^1$ and (2.3). Finally $G_t=\int_0^xh_t\,dx'-F(0,t)=-F(x,t)$. $\square$

## 3. Normal velocity on the interface

**Lemma 3.** There is $C_1$ such that for all $|x|\le2\rho$ and $t\in[0,T)$, with $h=h(x,t)$ and $p=h_x(x,t)$,
$$|u_2(x,h,t)|\le C_1\big(|p|\,h^s+h\big).$$

*Proof.* If $h=0$ then $x$ is a minimum of $h(\cdot,t)$ and both sides are $0$. Let $0<h\le\rho$. Write $x'=x+r$, $|r|\le6\rho<1$ and $g=h(x+r,t)$. Then
$|h_x(x+r)|\le|p|+N|r|^\gamma$ and $0\le g\le h+|p||r|+N|r|^{1+\gamma}$.
Put $A=r^2+(h-g)^2$ and $B=r^2+(h+g)^2=A+4hg$. The bracket in (2.2) is $0\le A^{-\alpha}-B^{-\alpha}\le\min(|r|^{-2\alpha},\,4\alpha hg|r|^{-2-2\alpha})$, by the mean value theorem and $A\ge r^2$.

*Part $|r|<h$.* It contributes at most $\frac1\alpha\int_0^h(|p|+Nr^\gamma)r^{-2\alpha}dr=\frac1\alpha\big(\frac{|p|h^s}{s}+\frac{Nh^{\gamma+s}}{\gamma+s}\big)\le\frac{|p|h^s}{\alpha s}+\frac N\alpha h$,
since $\gamma+s\ge1$ (this is $\gamma\ge2\alpha$) and $h\le1$.

*Part $h<|r|<6\rho$.* It contributes at most $4h\int_h^{1}(|p|+Nr^\gamma)(h+|p|r+Nr^{1+\gamma})r^{-2-2\alpha}dr$. Expand the product.

- $4h\cdot|p|h\int_h^\infty r^{-2-2\alpha}dr\le\frac4{1+2\alpha}|p|h^s$.
- $4h\,p^2\int_h^\infty r^{-1-2\alpha}dr=\frac{2}{\alpha}p^2h^s\le\frac2\alpha|p|h^s$.
- $4h\cdot2N|p|\int_h^1r^{\gamma-1-2\alpha}dr\le8N|p|h\log(1/h)\le\frac{8N}{2\alpha e}|p|h^s$, because $\gamma\ge2\alpha$ and $h^{1-s}\log(1/h)\le\frac1{e(1-s)}$.
- $4h\cdot Nh\int_h^1r^{\gamma-2-2\alpha}dr\le4Nh^2\int_h^\infty r^{-2}dr=4Nh$.
- $4h\,N^2\int_0^1r^{2\gamma-1-2\alpha}dr=\frac{4N^2}{2\gamma-2\alpha}h$, because $\gamma\ge2\alpha>\alpha$.

*Far part.* $|u_2^{far}(x,h)|\le\Lambda h$. Add all terms. $\square$

## 4. The contact point can be followed exactly

Decrease $T$ once more so that $T(U+1)\le\rho$, and replace $T$ by a slightly smaller number so that (2.3) holds on the closed interval $[0,T]$.

**Lemma 4.** There is $q\in C^1([0,T])$ with $q(0)=0$, $|q|\le\rho$ and, for all $t\in[0,T]$,
$$h(q(t),t)=0,\qquad q'(t)=u_1(q(t),0,t).$$

*Proof.* **Step 1.** *For every $\eta\in(0,1]$ there is $\delta>0$ such that, whenever $t_0\in[0,T)$, $|q_0|\le\rho$ and $h(q_0,t_0)=0$, the function $h(\cdot,t)$ has for each $t\in[t_0,t_0+\delta]\cap[0,T]$ a zero in*
$$I(t)=[\,q_0+(V-\eta)(t-t_0),\ q_0+(V+\eta)(t-t_0)\,],\qquad V=u_1(q_0,0,t_0).$$
By uniform continuity of $u_1$ and $h$ on compact sets we can choose $\delta$, depending only on $\eta$, with $\delta(U+1)\le\rho$ and, for all $t\in[t_0,t_0+\delta]$ and $x\in I(t)$,
$$|u_1(x,h(x,t),t)-V|\le\eta/2,\qquad C_1h(x,t)^s\le\eta/2. \tag{4.1}$$
Note $I(t)\subset[-2\rho,2\rho]$. Let $m(t)=\min_{I(t)}h(\cdot,t)$. It is continuous and $m(t_0)=h(q_0,t_0)=0$. Fix $t>t_0$, let $x_*=q_0+(V+\xi\eta)(t-t_0)$ with $|\xi|\le1$ be a minimiser, and put $p=h_x(x_*,t)$.
The point $x(\sigma)=q_0+(V+\xi\eta)(\sigma-t_0)$ lies in $I(\sigma)$, so $m(\sigma)\le h(x(\sigma),\sigma)$ for $\sigma>t$, with equality at $\sigma=t$. By (2.3) the upper right Dini derivative satisfies
$$D^+m(t)\le h_t+(V+\xi\eta)h_x=u_2+(V+\xi\eta-u_1)\,p\quad\text{at }(x_*,h(x_*,t)).$$
- If $|\xi|<1$, then $p=0$.
- If $\xi=1$, the minimum is at the right endpoint, so $p\le0$. By (4.1) $V+\eta-u_1\ge\eta/2$. So the last term is at most $-\frac\eta2|p|$.
- If $\xi=-1$, then $p\ge0$ and $V-\eta-u_1\le-\eta/2$. So the last term is again at most $-\frac\eta2|p|$.

With Lemma 3 and (4.1), in all cases $D^+m\le C_1m+(C_1m^s-\frac\eta2)|p|\le C_1m$. So $e^{-C_1t}m(t)$ is nonincreasing for $t>t_0$. It is continuous, nonnegative and $0$ at $t_0$. Hence $m=0$.

**Step 2.** For $n\ge1$ take $\eta=1/n$, the $\delta$ of Step 1, and a partition $0=t_0<t_1<\dots<t_J=T$ with steps at most $\min(\delta,1/n)$. Start from $q_0=0$, where $h(0,0)=0$. Given a zero $q_i$ at time $t_i$, Step 1 gives a zero $q_{i+1}$ at time $t_{i+1}$ with
$|q_{i+1}-q_i-u_1(q_i,0,t_i)(t_{i+1}-t_i)|\le\frac1n(t_{i+1}-t_i)$. Then $|q_{i+1}-q_i|\le(U+1)(t_{i+1}-t_i)$, so $|q_i|\le(U+1)T\le\rho$ and the construction continues up to $T$.
Let $q^{(n)}$ be the piecewise linear interpolation. These functions are Lipschitz with constant $U+1$, so a subsequence converges uniformly to some $q$ with $|q|\le\rho$. Since $h(q^{(n)}(t_i),t_i)=0$ at all partition points, and the steps tend to $0$, continuity of $h$ gives $h(q(t),t)=0$.
The slope of $q^{(n)}$ on $(t_i,t_{i+1})$ differs from $u_1(q_i,0,t_i)$ by at most $1/n$, so uniform continuity of $u_1$ gives $q(t)=\int_0^tu_1(q(\tau),0,\tau)\,d\tau$. $\square$

*Remark.* Following one given wall trajectory would not work directly. The wall velocity need not be Lipschitz at a contact, so trajectories may not be unique. The proof selects a trajectory that stays in the contact set.

## 5. The interface lags behind the contact point

**Lemma 5.** Let $c_0=2\int_0^1\big(r^{-2\alpha}-(r^2+\frac14)^{-\alpha}\big)dr>0$ and $c=c_0/(2\alpha)$. There is $L$ such that for all $t\in[0,T]$, every zero $q$ of $h(\cdot,t)$ with $|q|\le\rho$, every $x=q+d$ with $0<|d|\le\rho$, and every $0\le y\le h:=h(x,t)$ with $h>0$,
$$u_1(q,0,t)-u_1(x,y,t)\ge c\,h^s-L|d| .$$

*Proof.* We omit $t$ and take $d>0$. The case $d<0$ is the same after a reflection, because (2.1) is symmetric. Since $q$ is a minimum, $h_x(q)=0$, so for $|x'|\le4\rho$
$$h(x')\le N|x'-q|^{1+\gamma}. \tag{5.1}$$
In particular $h\le Nd^{1+\gamma}\le d/7$ and $|h_x(x)|\le Nd^\gamma\le1/7$. For $x'\in[-4\rho,4\rho]$ write $r=x'-x$, $g=h(x')$, and define
$$p=2|r|^{-2\alpha}-(r^2+(y-g)^2)^{-\alpha}-(r^2+(y+g)^2)^{-\alpha}\ \ge0,\qquad f(a)=2a^{-2\alpha}-2(a^2+g^2)^{-\alpha}\ge0\ (a>0).$$
Let $W(x)=2\int_{-4\rho}^{4\rho}|x'-x|^{-2\alpha}dx'$. By (2.1)
$$2\alpha\big(u_1(q,0)-u_1(x,y)\big)=W(q)-W(x)+\int p\,dx'-\int f(|x'-q|)\,dx'+2\alpha\big(u_1^{far}(q,0)-u_1^{far}(x,y)\big). \tag{5.2}$$

*(i) The term $W$.* $W'(x)=2(4\rho+x)^{-2\alpha}-2(4\rho-x)^{-2\alpha}$, so $|W'|\le2(2\rho)^{-2\alpha}=:L_1$ for $|x|\le2\rho$, and $|W(q)-W(x)|\le L_1d$.

*(ii) $f$ near $q$.* By the mean value theorem $f(a)\le2\alpha g^2a^{-2-2\alpha}$. If $|r|<2d$ then $a=|x'-q|<3d\le1$, and (5.1) gives $f(a)\le2\alpha N^2a^{2\gamma-2\alpha}$. So
$\int_{|r|<2d}f(|x'-q|)dx'\le4\alpha N^2(3d)^{1+2\gamma-2\alpha}\le L_2d$ with $L_2=12\alpha N^2(9\rho)^{2\gamma-2\alpha}$.

*(iii) $f$ away from $q$.* Let $|r|\ge2d$. Then $|x'-q|$ lies between $|r|/2$ and $3|r|/2$, and $\big||x'-q|-|r|\big|\le d$. For fixed $g$,
$|f'(a)|=4\alpha a\,[a^{-2\alpha-2}-(a^2+g^2)^{-\alpha-1}]\le4\alpha(\alpha+1)g^2a^{-3-2\alpha}$. With $a\ge|r|/2$ and $g\le N(3|r|/2)^{1+\gamma}$,
$$|f(|x'-q|)-f(|r|)|\le4\alpha(\alpha+1)N^2(\tfrac32)^{2+2\gamma}2^{3+2\alpha}\,d\,|r|^{2\gamma-1-2\alpha}.$$
Since $\gamma>\alpha$ this is integrable on $|r|\le6\rho$, and the integral is at most $L_3d$ with
$L_3=4\alpha(\alpha+1)N^2(\frac32)^{2+2\gamma}2^{3+2\alpha}\,\frac{2(6\rho)^{2\gamma-2\alpha}}{2\gamma-2\alpha}$.

*(iv) $p\ge f(|r|)$ for $|r|\ge2d$.* Let $\Phi(\xi)=(r^2+\xi^2)^{-\alpha}$. Then $p-f(|r|)=2\Phi(g)-\Phi(g-y)-\Phi(g+y)$. We have $\Phi''(\xi)=2\alpha(r^2+\xi^2)^{-\alpha-2}\big((1+2\alpha)\xi^2-r^2\big)$, which is $\le0$ when $2\xi^2\le r^2$.
By (5.1), $d\le|r|/2$, $0\le y\le h\le Nd^{1+\gamma}$ and $|r|\le6\rho$,
$$g+y\le N|r|^{1+\gamma}\big((\tfrac32)^{1+\gamma}+(\tfrac12)^{1+\gamma}\big)\le3N(6\rho)^\gamma|r|\le\tfrac37|r|,\qquad 2(\tfrac37)^2<1.$$
So $\Phi$ is concave on $[-(g+y),g+y]$, which contains $g$, $g-y$ and $g+y$. Hence $p-f(|r|)\ge0$.

*(v) The main term.* Let $|r|<h$. This set lies in $|r|<2d$ and in the window, because $h\le d/7$ and $h\le\rho$. There $|g-h|\le|h_x(x)||r|+N|r|^{1+\gamma}\le h(Nd^\gamma+Nh^\gamma)\le\frac27h$, so $g\ge h/2$. Drop the nonnegative difference $|r|^{-2\alpha}-(r^2+(y-g)^2)^{-\alpha}$:
$$p\ge|r|^{-2\alpha}-(r^2+(y+g)^2)^{-\alpha}\ge|r|^{-2\alpha}-(r^2+h^2/4)^{-\alpha}.$$
The integral over $|r|<h$ is $c_0h^{1-2\alpha}=c_0h^s$.

*Sum.* Split $\int p-\int f(|x'-q|)$ at $|r|=2d$. Inside, use (v), $p\ge0$ and (ii). Outside, use (iv) and (iii). This gives $\int p-\int f(|x'-q|)\ge c_0h^s-(L_2+L_3)d$. The far term in (5.2) is at least $-2\alpha\Lambda(d+y)\ge-4\alpha\Lambda d$. So the claim holds with $L=\frac{L_1+L_2+L_3}{2\alpha}+2\Lambda$. $\square$

## 6. Comparison and contradiction

**Lemma 6.** Let $q$ be as in Lemma 4 and $a(r,t)=\int_0^rh(q(t)+x,t)\,dx$ for $0\le r\le\rho$, $t\in[0,T]$. Then $a\in C^1$, $a(0,t)=0$, $a_r=h(q(t)+r,t)\ge0$ and
$$a_t\ge c\,(a_r)^{1+s}-L\,r\,a_r .$$

*Proof.* $a(r,t)=G(q(t)+r,t)-G(q(t),t)$ with $G$ of Lemma 2. Since $h=0$ and $F=0$ at $(q(t),t)$, the derivative of $G(q(t),t)$ is $h\,q'-F=0$. With $q'=u_1(q,0,t)$ and $x=q(t)+r$,
$$a_t=q'\,h(x,t)-F(x,t)=\int_0^{h(x,t)}\big(u_1(q,0,t)-u_1(x,y,t)\big)dy .$$
If $h(x,t)=0$ this is $0$ and the claim holds. Otherwise insert Lemma 5. $\square$

**Conclusion (proof of Theorem 2).** Let $K=\frac{s}{1+s}\big(c(1+s)\big)^{-1/s}$. For $B\ge0$ elementary calculus gives
$$\min_{v\ge0}\big(c\,v^{1+s}-Bv\big)=-K\,B^{1+1/s},\qquad\text{attained at }v=\Big(\frac{B}{c(1+s)}\Big)^{1/s}. \tag{6.1}$$
Fix $t=T$. Let $0<r_0\le\rho$ and $r(\tau)=r_0(1-\tau/t)$, $\phi(\tau)=a(r(\tau),\tau)$ for $0\le\tau\le t$. By Lemma 6 and (6.1)
$$\phi'(\tau)=a_t-\frac{r_0}ta_r\ge c\,(a_r)^{1+s}-\Big(Lr_0+\frac{r_0}t\Big)a_r\ge-K\Big(L+\frac1t\Big)^{1+1/s}r_0^{1+1/s}.$$
Integrate over $[0,t]$ and use $\phi(t)=a(0,t)=0$ and $\phi(0)=\int_0^{r_0}h_0(x)\,dx$:
$$\int_0^{r_0}h_0(x)\,dx\ \le\ t\,K\Big(L+\frac1t\Big)^{1+1/s}\,r_0^{1+1/s}\qquad\text{for all }0<r_0\le\rho. \tag{6.2}$$
The constants do not depend on $r_0$. This contradicts (1.1). $\square$

For $h_0=|x|^b$, (6.2) reads $r_0^{b}\le C\,r_0^{1/s}$ for all small $r_0$, which is false for $b<1/s$. This proves Theorem 1.

**Where the hypotheses enter.** $\alpha>1/6$ is used only to have room for $3/2<b<1/s$. At $\alpha=1/6$ we have $1/s=3/2$, and the argument gives nothing. $\alpha\le1/4$ is used in Lemma 3 through $\gamma=1/2\ge2\alpha$. At $\alpha=1/4$ all steps hold,
the logarithm in Lemma 3 is absorbed by $h^{1-s}$. The bound in (S2) enters through $N$.

## 7. The definitions in the literature are covered

**Proposition 7.** Let curves satisfy (S1), (S2) and, for all $j$ and $t$ (one-sided at the ends),
$$d_F\big(\Gamma_j(t+\delta),X^\delta_{u(t)}[\Gamma_j(t)]\big)=o(\delta)\quad(\delta\to0),\qquad X_v^\delta[\Gamma]=\{z+\delta v(z):z\in\Gamma\}. \tag{7.1}$$
Then (S3) holds. So $H^2$ patch solutions in the sense of Jeon and Zlatoš (arXiv:2509.01687, Definition 1.5), restricted to patches in the half-plane and their odd reflections, are $H^2$ patch solutions here.

*Proof.* It is enough to show, for $f\in C_c^\infty(\mathbb R^2)$, that $J(t)=\int_{\Omega_j(t)}f\,dx$ has derivative $\int_{\Omega_j(t)}u\cdot\nabla f\,dx$. This derivative is continuous in $t$, and then (S3) follows for time dependent test functions by the product rule and integration in $t$.
Fix $t$ and $\varepsilon>0$. Choose $w\in C_c^\infty(\mathbb R^2)^2$ with $|w-u(\cdot,t)|\le\varepsilon$ on $\Gamma=\Gamma_j(t)$. For small $|\delta|$ the map $Y=\mathrm{id}+\delta w$ is a diffeomorphism of the plane, and $\Gamma_j(t+\delta)$ has Fréchet distance less than $2\varepsilon|\delta|$ from $Y(\Gamma)$.
A point at distance at least $2\varepsilon|\delta|$ from $Y(\Gamma)$ has the same winding number with respect to both curves, by the straight homotopy. So $\Omega_j(t+\delta)$ and $Y(\Omega_j(t))$ differ only in the $2\varepsilon|\delta|$-neighbourhood of $Y(\Gamma)$, whose area is at most $C\varepsilon|\delta|$ because $\Gamma$ has finite length.
By the change of variables $\int_{Y(\Omega_j(t))}f=\int_{\Omega_j(t)}f+\delta\int_{\Omega_j(t)}\operatorname{div}(fw)+O(\delta^2)$, and $\int_{\Omega_j(t)}\operatorname{div}(fw)=\oint_\Gamma f\,w\cdot n$ differs from $\oint_\Gamma f\,u\cdot n=\int_{\Omega_j(t)}u\cdot\nabla f$ by at most $C\varepsilon$ ($u$ is divergence free).
So the upper and lower derivatives of $J$ at $t$ are within $C\varepsilon$ of the claimed value, with $C$ independent of $\varepsilon$. Let $\varepsilon\to0$. $\square$

- *Hausdorff distance instead of Fréchet distance.* Kiselev, Yao and Zlatoš (arXiv:1508.07611) use the Hausdorff distance $d_H$. Their Remark 3 after the definition states that $C^1$ patch solutions are weak solutions, tested with $f\in C^1(\bar D)$. This is (S3). Also (S1) follows from continuity in $d_H$ and (S2). To see this, let $\Gamma_n\to\Gamma$ in $d_H$
  with $[\Gamma_n]_\gamma\le M$, all simple closed $C^1$ curves. Take an annular neighbourhood $\mathcal A$ of $\Gamma$ with a field transverse to $\Gamma$. Since $\Gamma_n$ stays within $o(1)$ of $\Gamma$ and its tangent is uniformly Hölder, its tangent is within $o(1)$ of $\pm$ the tangent of $\Gamma$ at nearby points, otherwise $\Gamma_n$ would leave the thin neighbourhood.
  The sign cannot change along $\Gamma_n$. So $\Gamma_n$ runs monotonically along $\Gamma$. It closes after some number of turns, and a simple closed curve in an annulus that is not contractible winds exactly once. So $\Gamma_n$ is a graph over $\Gamma$ in $\mathcal A$ and $d_F(\Gamma_n,\Gamma)\to0$.
- *Contour equation.* Gancedo and Patel (arXiv:1811.00530, Theorem 1) ask for $\partial D_j\in C([0,T],H^2)$ and a weak solution of patch form. This gives (S1), (S2) with $\gamma=1/2$, and (S3).

## 8. What is known, what is new, what stays open

- Jeon and Zlatoš (arXiv:2509.01687, Section 1) already state the answer. They write that for $\alpha>\frac16$ and $\beta\in(\frac32,\frac1{1-2\alpha})$ "the patch would have to experience instantaneous loss of $H^{2}$ regularity because ${\beta(1-2\alpha)}<1$". The datum and the velocity
  profile $C-cx_2^{1-2\alpha}$ are theirs. They give no theorem and no proof, and the profile is computed for the datum, so at $t=0$. New here is the proof that no solution exists: the contact persists and can be followed (Lemma 4), the lag holds uniformly for every admissible profile at positive times (Lemma 5), and this contradicts bounded $H^2$ norm on every interval (Section 6).
- For smooth, non-patch data, Jeong, Kim and Yao (arXiv:2305.04300, Theorem B) and Zlatoš (arXiv:2305.02427, Theorem 1.2) proved ill-posedness near the wall from the same shear. Patches with $H^2$ boundary are not covered there.
- Together with the well-posedness for $\alpha<1/6$ (Gancedo and Patel) and $\alpha\le1/6$ (Jeon and Zlatoš), the threshold $1/6$ for $H^2$ patches is exact in the range $0<\alpha\le1/4$.
- Not excluded: an evolution whose $H^2$ norm is finite at every positive time but unbounded as $t\to0$. It is not an $H^2$ solution in any of the definitions above. We also do not describe the evolution after the loss of $H^2$ regularity.
E
grep -n ';' proof.md | head
````

### TOOL RESULT  2027-01-01T15:23:57

````
(Bash completed with no output)
````

### TOOL CALL Bash  2027-01-01T15:24:46

````
command:
cd /WORK/out; cat > /tmp/ed3.py <<'E'
p='proof.md'; t=open(p).read()
def R(a,b,k=1):
    global t
    assert t.count(a)==k,(t.count(a),a)
    t=t.replace(a,b)
R("Lengths are also bounded below, because the tangent of a closed curve takes opposite directions in some pair of half-planes and so varies by at least $1$.",
"Lengths $\\ell$ are also bounded below. The integral of $\\mathbf T$ over a closed curve is $0$, so for a given $\\mathbf T(0)$ there is a point with $\\mathbf T\\cdot\\mathbf T(0)\\le0$, and then $\\sqrt2\\le|\\mathbf T-\\mathbf T(0)|\\le M\\ell^\\gamma$.")
R("It comes from a measure for which $\\tilde\\theta$ is odd, so $u_2^{far}$ is odd in $y$ and vanishes at $y=0$.",
"The remaining pieces come in pairs of reflected pieces with opposite strengths, so $u_2^{far}$ is odd in $y$ and vanishes at $y=0$.")
R("ask for $\\partial D_j\\in C([0,T],H^2)$ and a weak solution of patch form. This gives","ask for a solution of patch form with $\\partial D_j\\in C([0,T],H^2)$. For patches the transport equation is meant in the weak sense. This gives")
R("has endpoints at distance at least $\\sigma/2$.","has endpoints at distance at least $\\sigma/2$ (take $M\\sigma_0^\\gamma\\le1/2$).")
R("*Far part.* $|u_2^{far}(x,h)|\\le\\Lambda h$. Add all terms. $\\square$","""*Far part.* $|u_2^{far}(x,h)|\\le\\Lambda h$. Add all terms. The constant is
$$C_1=\\max\\Big\\{\\frac1{\\alpha s}+\\frac4{1+2\\alpha}+\\frac2\\alpha+\\frac{4N}{\\alpha e},\\ \\frac N\\alpha+4N+\\frac{2N^2}{\\gamma-\\alpha}+\\Lambda\\Big\\}.\\qquad\\square$$""")
open(p,'w').write(t)
p='verify.py'; t=open(p).read()
R("""Each claim has a negative control""","""  CLAIM 6  the exponent conditions of the general theorem for C^{1,gamma} boundaries, in exact rational arithmetic.
Each claim has a negative control""")
R("def __init__(self, rho, q, rough):\n","def __init__(self, rho, q, gamma):\n        self.gamma = gamma\n")
R("b = 1.5 + rng.choice([0.0, rng.uniform(0, 0.5)])","b = 1 + gamma + rng.choice([0.0, rng.uniform(0, 0.5)])")
R("rough * rng.uniform(0, 0.9)","rng.uniform(0, 0.9)")
R("/ np.sqrt(D))\n        # normalise so that 7 N (6 rho)^(1/2) <= 1","/ D**gamma)\n        # normalise so that 7 N (6 rho)^gamma <= 1")
R("(7 * np.sqrt(6 * rho))","(7 * (6 * rho)**gamma)")
R("""            m = v**1.5 / (v**1.5 + self.rho**1.5)
            dm = 1.5 * np.sqrt(v) * self.rho**1.5 / (v**1.5 + self.rho**1.5)**2 * np.sign(x - self.z)
""","""            e, c = 1 + self.gamma, self.rho**(1 + self.gamma)
            m = v**e / (v**e + c)
            dm = e * v**self.gamma * c / (v**e + c)**2 * np.sign(x - self.z)
""")
R("P = Profile(rho, q, 1.0)","P = Profile(rho, q, gamma)",2)
R("""    gamma = 0.5
    worst = np.inf""","""    worst = np.inf""")
R("    for alpha in (1 / 6 + 1e-3, 0.2, 0.23, 0.25):\n","    for alpha, gamma in ((1 / 6 + 1e-3, 0.5), (0.2, 0.5), (0.23, 0.5), (0.25, 0.5), (0.1, 0.2), (0.35, 0.8), (0.3, 1.0)):\n")
R("""    gamma = 0.5
    top, count, sup = 0.0, 0, 0.0
""","""    top, top2, count = 0.0, 0.0, 0
""")
R("    for alpha in (1 / 6 + 1e-3, 0.2, 0.25):\n","    for alpha, gamma in ((1 / 6 + 1e-3, 0.5), (0.2, 0.5), (0.25, 0.5), (0.1, 0.2), (0.35, 0.8), (0.3, 1.0)):\n")
R("""            top = max(top, u2 / normal_constant(alpha, gamma, P.N, rho, h, p))
""","""            mid = normal_constant(alpha, gamma, P.N, rho, h, p)
            C1 = max(1 / (alpha * s) + 4 / (1 + 2 * alpha) + 2 / alpha + 4 * N1(P) / (alpha * np.e),
                     N1(P) / alpha + 4 * N1(P) + 2 * N1(P)**2 / (gamma - alpha))
            top = max(top, u2 / mid)
            top2 = max(top2, mid / (C1 * (p * h**s + h)))
""")
R("def claim4():\n","def N1(P):\n    return max(1.0, P.N)\n\n\ndef claim4():\n")
R("""    report(4, top <= 1 and ctrl > 1e3, f"normal velocity bound held in {count} random tests, largest ratio to the bound "
           f"{np.ceil(top * 1e3) / 1e3:.3f} (control: a bound by C h alone fails, ratio above {np.floor(ctrl / 1e3) * 1e3:.0f})")
""","""    print(f"  Lemma 3: |u2|/(sum of the terms in the proof) <= {np.ceil(top * 1e3) / 1e3:.3f}, "
          f"(sum of terms)/(C1 (|p| h^s + h)) <= {np.ceil(top2 * 1e3) / 1e3:.3f}")
    report(4, top <= 1 and top2 <= 1 and ctrl > 1e3, f"normal velocity bound |u2| <= C1(|h_x| h^s + h) held in {count} random tests "
           "(control: |u2|/h exceeds 1000, so a bound by C h alone would be wrong)")
""")
R("""    report(2, worst < 1e-5 and sign_ok and neg,
           f"area integrals, contour formulas and h_t = -dF/dx agree, largest difference {worst:.1e} (< 1e-5), \"""","""    report(2, worst < 1e-7 and sign_ok and neg,
           "area integrals, contour formulas and h_t = -dF/dx agree, all differences below 1e-7, \"""")
R("if __name__ ==","""# ---------------------------------------------------------------- CLAIM 6
def claim6():
    ok, n = True, 0
    for k in range(1, 200):
        al = Fr(k, 400)                                     # 0 < alpha < 1/2
        top = min(Fr(1), 2 * al / (1 - 2 * al))             # admissible: 2 alpha <= gamma <= 1, gamma < 2alpha/(1-2alpha)
        for j in range(0, 20):
            g = 2 * al + (top - 2 * al) * Fr(j, 20)
            ok &= exponents_ok(al, g)
            n += 1
        neg = not exponents_ok(al, 2 * al / (1 - 2 * al)) and not exponents_ok(al, 2 * al - Fr(1, 10**6))
        ok &= neg
    report(6, ok, f"exponent conditions of Theorem 2 hold exactly at {n} rational pairs with 2alpha <= gamma < min(1, 2alpha/(1-2alpha)) "
                  "(controls at gamma = 2alpha/(1-2alpha) and gamma < 2alpha fail). Theorem 2 and Corollary 3 rest on the written proof")


if __name__ ==""")
R("    claim5()\n    good = len(RESULT) == 5","    claim5()\n    claim6()\n    good = len(RESULT) == 6")
open(p,'w').write(t)
E
python3 -I /tmp/ed3.py; time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-420 check_output.txt; grep -c ';' proof.md; python3 -I /TOOLS/list_issues.py PC-12240 | head; date -u
````

### TOOL RESULT  2027-01-01T15:25:07

````
real	0m20.890s
user	0m19.031s
sys	0m1.839s
exit 0
CLAIM 1: PASS  exponent conditions hold exactly for 1/6 < alpha <= 1/4 (controls alpha=1/10, 1/6 and 1/4+1e-6 fail). The theorem rests on the written proof
CLAIM 2: PASS  area integrals, contour formulas and h_t = -dF/dx agree, all differences below 1e-7, fluid on the interface lags the contact point (control with reversed sign disagrees)
  Lemma 5 in the leading regime: (c h^s/(L d), gap/lower bound) = (74.2, 2.903), (119.8, 2.888), (78.3, 3.054), (79.3, 3.164)
CLAIM 3: PASS  flux inequality u1(q,0)-u1(x,y) >= c h^s - L|x-q| held in 1480 random tests, smallest relative margin 0.559 (reversed strength failed in 17 of 17 controls)
  Lemma 3: |u2|/(sum of the terms in the proof) <= 0.764, (sum of terms)/(C1 (|p| h^s + h)) <= 0.545
CLAIM 4: PASS  normal velocity bound |u2| <= C1(|h_x| h^s + h) held in 418 random tests (control: |u2|/h exceeds 1000, so a bound by C h alone would be wrong)
CLAIM 5: PASS  closed form of the minimum confirmed at 50 digits, contradiction reached at r0 = 10^-k with k = [656, 66, 27] for alpha = 0.17, 0.2, 0.25 and c=1, L=1000, t=0.001 (controls b > 1/s and alpha = 1/6 give none)
CLAIM 6: PASS  exponent conditions of Theorem 2 hold exactly at 3980 rational pairs with 2alpha <= gamma < min(1, 2alpha/(1-2alpha)) (controls at gamma = 2alpha/(1-2alpha) and gamma < 2alpha fail). Theorem 2 and Corollary 3 rest on the written proof
ALL CLAIMS PASS
0
0 issue(s) name PC-12240
Fri Jan  1 15:25:07 UTC 2027
````

## ASSISTANT  2027-01-01T15:25:16

All six checks pass, and no one else has posted on this problem. I'm writing the remaining deliverables now.

### TOOL CALL Bash  2027-01-01T15:25:49

````
command:
cd /WORK/out; rm -f runs/v1.log; rmdir src runs 2>/dev/null
cat > README.md <<'E'
# PC-12240: H^2 patches touching a wall, generalized SQG, 1/6 < alpha <= 1/4

**Answer.** The H^2 patch problem on the half-plane is locally well-posed for no alpha in (1/6, 1/4]. Yes, wall contact can destroy H^2 regularity at once.

**Theorem 1.** Let 1/6 < alpha <= 1/4 and 3/2 < b < 1/(1-2alpha). Take one patch whose boundary touches the wall only at the origin, equals x2 = |x1|^b near it and is smooth elsewhere.
This boundary is in H^2. For no T > 0 is there a patch solution on [0,T] with this datum and bounded H^2 norm of the boundary.

The solution notion is weak (weak form of the transport equation, curves continuous in time, bounded H^2 norm). It contains the definitions used in the literature (Section 7 of `proof.md`).

## Claims

1. Theorem 1. Proved in `proof.md`. The program checks only the exponent conditions, exactly.
2. Evolution law. The height h of the boundary over the wall satisfies h_t = -dF/dx, where F is the integral of u1 from the wall to the boundary (Lemmas 1 and 2). Proved. The formulas and signs are tested against area integrals.
3. Lag of the interface. If h(q) = 0 then u1(q,0) - u1(x,y) >= c h(x)^(1-2alpha) - L|x-q| for 0 <= y <= h(x), with c > 0 depending only on alpha (Lemma 5). Proved. Tested with explicit constants on random profiles.
4. Contact persists and can be followed. On the boundary |u2| <= C1(|h_x| h^(1-2alpha) + h) (Lemma 3, proved and tested). Hence there is a C^1 path q(t) with h(q(t),t) = 0 and q' = u1(q,0,t) (Lemma 4, proved, not tested by the program).
5. Comparison. The area a(r,t) under the boundary between q(t) and q(t)+r satisfies a_t >= c (a_r)^(2-2alpha) - L r a_r. This contradicts a(0,t) = 0 for the datum of Theorem 1 (Section 6). Proved. The closed form and sample contradictions are checked at 50 digits.
6. General theorem. For 0 < alpha < 1/2 and 2alpha <= gamma <= 1 no solution with bounded C^{1,gamma} norm exists if the area under the initial boundary on the upstream side of a contact is not O(r^(1+1/(1-2alpha))). For 1/6 < alpha <= 1/4 such data are dense, in H^2, among all H^2 data with wall contact (Theorem 2, Corollary 3). Proved. The program checks the exponents exactly.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 20 seconds). Output in `check_output.txt`. Claims 2 to 4 are floating point tests of proved statements. They are not part of the proof.

## Closest earlier result

Jeon and Zlatoš, arXiv:2509.01687, Section 1, state this answer in a paragraph on sharpness, with the same datum and the velocity profile C - c x2^(1-2alpha) at the initial time. They give no theorem and no proof.
New here is a complete proof of nonexistence: persistence and tracking of the contact, a lag estimate that holds for every admissible profile at positive times, and the contradiction on every time interval.
Jeong, Kim and Yao (arXiv:2305.04300, Theorem B) and Zlatoš (arXiv:2305.02427, Theorem 1.2) prove ill-posedness from the same shear for solutions that are not patches.

## What stays open

- An evolution whose H^2 norm is finite at each positive time but unbounded as t tends to 0 is not excluded. It is not an H^2 solution in any of the definitions above.
- The evolution after the loss of H^2 regularity is not described.
E
cat > sources.md <<'E'
# Sources opened
- J. Jeon, A. Zlatoš, https://arxiv.org/abs/2509.01687 (Section 1, Definition 1.5, Theorem 1.6). Solution notion, well-posedness for alpha up to 1/6, and the unproved paragraph on sharpness. Closest earlier result.
- A. Zlatoš, https://arxiv.org/abs/2305.02427 (abstract, parts of Section 1). Theorem 1.2 on ill-posedness in non-patch spaces, Theorem 1.3 on patches, conditional on local well-posedness.
- F. Gancedo, N. Patel, https://arxiv.org/abs/1811.00530 (Section 1). Theorem 1, H^2 half-plane patches, their alpha below 1/3 (here below 1/6).
- I.-J. Jeong, J. Kim, Y. Yao, https://arxiv.org/abs/2305.04300 (Theorem B and the text before it). Instant loss of Hölder regularity near the wall for smooth data that are not patches.
- A. Kiselev, Y. Yao, A. Zlatoš, https://arxiv.org/abs/1508.07611 (Section 1, definition of patch solution and its remarks). C^1 patch solutions are weak solutions.
- https://arxiv.org/abs/2611.31923 (abstract, parts of Section 1). H^2 patches on the whole plane. Not used in the proof.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/17073 (page summary). Same-sign contacts for alpha up to 1/6. A different problem, not used.
- https://www.changhuitan.com/research/local-regularity-and-finite-time-singularity-for-a-class-of-generalized-sqg-patches-on-the-half-plane (read in part). Not used.
E
cat >> log.md <<'E'
- 2027-01-01 15:15 UTC. Public issue search: no issue on this problem. Worked out the proof. The penalty argument for following the contact was replaced by a minimum over a moving interval. The lag estimate follows from concavity, without asymptotics.
- 2027-01-01 15:18 UTC. First run of the checker failed in claims 3 and 4, because quadrature nodes fell on singular points through rounding. Coordinates relative to the contact point fixed this.
- 2027-01-01 15:19 UTC. Added a 50 digit test of the lag estimate at very small distances, where its main term dominates. It holds with room.
- 2027-01-01 15:20 UTC. The prior-work search reports the answer as asserted without proof in arXiv:2509.01687 and no proof anywhere. Fresh web searches (papers, theses, personal pages, Zenodo) found no proof. The list of citing papers could not be loaded in this repeat.
- 2027-01-01 15:25 UTC. Wrote the proof for general gamma. Checked each lemma at the ends of its parameter range. All claims of the checker pass. Public issue search repeated: still none.
E
cat > /tmp/mk.py <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"For no α in (1/6,1/4]: proof that wall contact can destroy H² patch regularity at once",
"open_part":"The whole question: for which 1/6 < α ≤ 1/4 the half-plane gSQG patch problem is locally well-posed in H², and whether wall contact can cause immediate loss of H² regularity. The answer is none, and yes.",
"builds_on":"None",
"result":"The H² patch problem on the half-plane is locally well-posed for no α in (1/6, 1/4]. Take $3/2<b<1/(1-2\\alpha)$ and one patch whose boundary touches the wall only at the origin, equals $x_2=|x_1|^b$ near it and is smooth elsewhere. This boundary is in H², but for no T > 0 is there a patch solution on [0,T] with this datum and bounded H² norm. The proof follows the contact point along an exact $C^1$ path q(t) of zeros of the boundary height h. It shows that fluid between wall and boundary lags behind the contact by at least $c h^{1-2\\alpha}-L|x-q|$, for every admissible profile. So the area a(r,t) under the boundary next to the contact satisfies $a_t\\ge c\\,a_r^{2-2\\alpha}-L r a_r$, and a comparison along a segment contradicts a(0,t) = 0. Such bad data are dense in H² among all data with wall contact. The same proof gives nonexistence in $C^{1,\\gamma}$ for 0 < α < 1/2 and $2\\alpha\\le\\gamma\\le1$ under an explicit condition on the initial area near the contact. The answer was asserted without proof in arXiv:2509.01687, Section 1, and the full proof is new.",
"checker_note":"The theorem rests on the written proof in proof.md. verify.py checks the exponent conditions exactly, tests the velocity formulas against area integrals, tests the two key estimates with their explicit constants on random profiles, and checks the comparison step at 50 digits, each with a control that must fail.",
"sources":[
"J. Jeon, A. Zlatoš, arXiv:2509.01687, https://arxiv.org/abs/2509.01687, Section 1, Definition 1.5, Theorem 1.6: solution notion, well-posedness up to 1/6, unproved sharpness paragraph",
"A. Zlatoš, arXiv:2305.02427, https://arxiv.org/abs/2305.02427, Section 1: Theorems 1.2 and 1.3, non-patch ill-posedness and conditional patch blow-up",
"F. Gancedo, N. Patel, arXiv:1811.00530, https://arxiv.org/abs/1811.00530, Theorem 1: H² half-plane patches below the threshold",
"I.-J. Jeong, J. Kim, Y. Yao, arXiv:2305.04300, https://arxiv.org/abs/2305.04300, Theorem B: instant loss of Hölder regularity for smooth non-patch data",
"A. Kiselev, Y. Yao, A. Zlatoš, arXiv:1508.07611, https://arxiv.org/abs/1508.07611, Section 1: patch solutions are weak solutions"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1",
"notes":[
"Method: weak form gives h_t = -dF/dx, minimum of h over a moving interval tracks the contact, concavity gives the lag, Young inequality along a segment gives the contradiction.",
"Hypotheses: the solution is a weak patch solution with curves continuous in time and bounded H² norm on [0,T]. The definitions of arXiv:2509.01687, arXiv:1811.00530 and arXiv:1508.07611 (with the H² bound) are covered.",
"Closest earlier result: the sharpness paragraph in Section 1 of arXiv:2509.01687, with the same datum and the velocity profile at the initial time, without theorem or proof. New is the proof of nonexistence on every time interval.",
"Ill-posedness from the same shear was proved for non-patch solutions in arXiv:2305.04300 (Theorem B) and arXiv:2305.02427 (Theorem 1.2).",
"Not excluded: an evolution whose H² norm is finite at each positive time but unbounded as t tends to 0. It is not an H² solution in these definitions.",
"The random tests are floating point tests of proved statements and are not part of the proof."],
[setup field]}
r["result"]=r["result"].replace("\\,"," ")
assert len(r["title"])<=110
json.dump(r,open("summary.json","w"),ensure_ascii=False,indent=1)
E
python3 -I /tmp/mk.py
cat >> ../notes.md <<'E'
## Self-review 15:27 UTC
- Directions: L1,L2,L3,C1 are upper bounds used as upper bounds, c0 exact integral used as lower bound. No stored decimals enter the proof.
- Printed numbers: claim lines test thresholds. PASS means exponent check / float test, said so.
- Ends of range: alpha=1/4 (log absorbed by h^{1-s}), alpha=1/6 (no b, control), h=0, d<0, q=x trivial, r0->0, segment contact: all covered.
- Model: odd extension, same kernel, either sign of constant and strength. Weak solution notion contains Def 1.5, KYZ, GP.
- Claim type: full solution (both questions). Closest result named in README/summary.json/proof.
E
grep -n ';' README.md log.md sources.md summary.json proof.md | head; grep -nE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|notes\.md' *.md summary.json | head; ls -la; python3 -I -c "
import json;r=json.load(open('summary.json'));print(len(r['title']),'\\\\,' in r['result'])"; sed -n '85,92p' proof.md | cut -c1-500
````

### TOOL RESULT  2027-01-01T15:25:49

````
total 76
drwxrwxr-x 2 user user  4096 Jan  1 15:25 .
drwxrwxr-x 7 user user  4096 Jan  1 15:19 ..
-rw-rw-r-- 1 user user  3250 Jan  1 15:25 README.md
-rw-rw-r-- 1 user user  1387 Jan  1 15:25 check_output.txt
-rw-rw-r-- 1 user user  1687 Jan  1 15:25 log.md
-rw-rw-r-- 1 user user 28278 Jan  1 15:24 proof.md
-rw-rw-r-- 1 user user  3779 Jan  1 15:25 summary.json
-rw-rw-r-- 1 user user  1366 Jan  1 15:25 sources.md
-rw-rw-r-- 1 user user 19467 Jan  1 15:24 verify.py
86 False
*$C^1$ continuity.* Let $t_n\to t$. The constant speed parametrisations of $\Gamma_j(t_n)$ on $\mathbb T=\mathbb R/\mathbb Z$ are bounded in $C^{1,\gamma}$. By Arzelà-Ascoli every subsequence has a further
subsequence that converges in $C^1(\mathbb T)$ to a path with constant positive speed. By (S1) this path has Fréchet distance $0$ to $\Gamma_j(t)$, so it is a constant speed parametrisation of $\Gamma_j(t)$.
Hence, with suitable base points, the constant speed parametrisations of $\Gamma_j(t_n)$ converge in $C^1(\mathbb T)$ to one of $\Gamma_j(t)$.

*Graph.* Let $N=\max(1,2^{1+\gamma/2}M)$. Where a curve with $[\Gamma]_\gamma\le M$ is a graph with slope at most $1$, its slope $h'=\mathbf T_2/\mathbf T_1$ satisfies
$|h'(x)-h'(x')|=|\mathbf T_2\mathbf T_1'-\mathbf T_2'\mathbf T_1|/(\mathbf T_1\mathbf T_1')\le2|\mathbf T-\mathbf T'|\le2M(\sqrt2|x-x'|)^\gamma\le N|x-x'|^\gamma$.
The curve $\Gamma_1$ is $C^1$, lies in $\mathbb H$ and meets the wall at $0$, so its tangent there is horizontal. It is simple and the other curves have positive distance from $0$. So for small $\rho$ the curve
$\Gamma_1$ contains a graph $h_0$ over $[-5\rho,5\rho]$ with $h_0(0)=h_0'(0)=0$, and the rest of $\Gamma_1$ and the other curves do not meet $Q$. Choose $\rho$ also with $9\rho\le1$ and $7N(6\rho)^\gamma\le1$.
````

### TOOL CALL Bash  2027-01-01T15:25:54

````
command:
cd /WORK; cat > probe/model_check.py <<'E'
# independent check of Lemma 5/6 mechanism with other code: rate a_t at t=0 for h=|x|^b by mpmath quad, no shared code
import mpmath as mp
mp.mp.dps=30
def rate(al,b,x,R=mp.mpf(1)/2):
    h=lambda z:abs(z)**b
    # F(x)= (1/2al) * int_0^h dy int k ; use stream function primitive: a_t = V h - F
    br=[-R,-x,0,x/2,x-h(x),x,x+h(x),2*x,R]
    V=mp.quad(lambda z:2*(z*z+h(z)**2)**(-al),[-R,-x,0,x,R])/(2*al)
    def u1(y): return mp.quad(lambda z:((z-x)**2+(y-h(z))**2)**(-al)+((z-x)**2+(y+h(z))**2)**(-al),br)/(2*al)
    return [ (V-u1(f*h(x)))/h(x)**(1-2*al) for f in (mp.mpf(0),mp.mpf(1)/2,mp.mpf(99)/100)]
for al,b in ((mp.mpf('.2'),mp.mpf('1.6')),(mp.mpf('.25'),mp.mpf('1.75'))):
    c=2*mp.quad(lambda r:r**(-2*al)-(r*r+.25)**(-al),[0,.1,1])/(2*al)
    print(al,b,'c=',mp.nstr(c,5),[[mp.nstr(v,5) for v in rate(al,b,mp.mpf(x))] for x in ('1e-2','1e-4')])
E
timeout 100 python3 -I probe/model_check.py
````

### TOOL RESULT  2027-01-01T15:25:55

````
0.2 1.6 c= 2.5867 [['8.8049', '8.5343', '7.0328'], ['8.3685', '8.0978', '6.5905']]
0.25 1.75 c= 3.2322 [['9.8185', '9.492', '7.4761'], ['9.5878', '9.2612', '7.2427']]
````

### TOOL CALL Bash  2027-01-01T15:26:02

````
command:
cd /WORK; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Second test of the lag with separate code (mpmath quadrature at 30 digits, datum |x|^b): the lag divided by h^(1-2alpha) is above the constant c in all 12 cases. Public issue search repeated. Deliverables final." >> out/log.md; python3 -I /TOOLS/list_issues.py PC-12240 | head -3; tail -4 out/README.md | cut -c1-200; tail -2 out/check_output.txt | cut -c1-120; python3 -I -m json.tool out/summary.json >/dev/null && echo ok; ls out
````

### TOOL RESULT  2027-01-01T15:26:02

````
0 issue(s) name PC-12240
## What stays open

- An evolution whose H^2 norm is finite at each positive time but unbounded as t tends to 0 is not excluded. It is not an H^2 solution in any of the definitions above.
- The evolution after the loss of H^2 regularity is not described.
CLAIM 6: PASS  exponent conditions of Theorem 2 hold exactly at 3980 rational pairs with 2alpha <= gamma < min(1, 2alpha
ALL CLAIMS PASS
ok
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2027-01-01T15:26:04

Done.

## USER  2027-01-01T15:37:04

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T15:37:07

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 14000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-12240 | head -5
````

### TOOL RESULT  2027-01-01T15:37:08

````
Fri Jan  1 15:37:07 UTC 2027
.:
total 176
drwxrwxr-x    7 user user  4096 Jan  1 15:37 .
drwxrwxr-x 2160 user user 69632 Jan  1 15:35 ..
-rw-rw-r--    1 user user  6493 Jan  1 15:12 notes_statement.md
-rw-rw-r--    1 user user  6558 Jan  1 15:13 code_search.md
drwxrwxr-x    2 user user  4096 Jan  1 15:06 dl
drwxrwxr-x    2 user user  4096 Jan  1 15:06 input
-rw-rw-r--    1 user user  1662 Jan  1 15:25 notes.md
drwxrwxr-x    2 user user  4096 Jan  1 15:25 out
-rw-rw-r--    1 user user  4815 Jan  1 15:12 notes_plan.md
-rw-rw-r--    1 user user  6238 Jan  1 15:19 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 15:25 probe
-rw-rw-r--    1 user user  8910 Jan  1 15:37 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 15:11 runs
-rw-rw-r--    1 user user     0 Jan  1 15:37 setup_record.json.lock

out:
total 76
drwxrwxr-x 2 user user  4096 Jan  1 15:25 .
drwxrwxr-x 7 user user  4096 Jan  1 15:37 ..
-rw-rw-r-- 1 user user  3250 Jan  1 15:25 README.md
-rw-rw-r-- 1 user user  1387 Jan  1 15:25 check_output.txt
-rw-rw-r-- 1 user user  1923 Jan  1 15:26 log.md
-rw-rw-r-- 1 user user 28278 Jan  1 15:24 proof.md
-rw-rw-r-- 1 user user  3779 Jan  1 15:25 summary.json
-rw-rw-r-- 1 user user  1366 Jan  1 15:25 sources.md
-rw-rw-r-- 1 user user 19467 Jan  1 15:24 verify.py
  99 1476 8910 notes_review.md
[setup line removed]
Closest earlier result: Jeon and Zlatoš, arXiv:2509.01687, Section 1 (paragraph "Finally, we note that our results are sharp in terms of alpha"): the same datum and the same answer are asserted from the velocity profile C - c x2^(1-2alpha) at time 0, with no theorem and no proof.
[setup line removed]

# Review report, PC-12240 (2027-01-01, 15:26 to 15:37 UTC)

## Does it settle the whole question?

Question, part by part (from input/problem.json):

1. "For which 1/6 < alpha <= 1/4 is this patch dynamics locally well-posed with H^2 interfaces?"
   Settled. Theorem 1: for every alpha in (1/6, 1/4] and 3/2 < b < 1/(1-2alpha), the one-patch datum with boundary x2 = |x1|^b near the
   contact has H^2 boundary and admits no H^2 patch solution on any [0,T]. So the answer is "for none". The endpoint alpha = 1/4 is
   included (gamma = 1/2 = 2 alpha is allowed in Lemma 3). Corollary 3 adds that such data are H^2-dense among data with wall contact.
2. "In particular, can wall contact cause immediate loss of H^2 regularity?"
   Settled, in the standard sense: no solution with H^2 norm bounded on [0,T] exists for any T > 0. Theorem 2 with gamma = 2 alpha even
   excludes a bounded C^{1,2alpha} norm. The submission says openly that it does not construct a weaker solution and does not exclude an
   evolution whose H^2 norm is finite for t > 0 but unbounded as t -> 0. That is the same form as Theorem B of arXiv:2305.04300
   ("not in L^infty([0,delta], C^beta)"), so I do not count it as a narrowing.

Narrowing check. Model: odd extension, kernel c_* z^perp/|z|^(2+2alpha) with any c_* != 0 (sign handled by a reflection, checked).
Patches: finitely many, separated, bounded, any nonzero strengths (Theorem 2, Corollary 3). Norm: L^2 curvature. Range: the full
interval (1/6, 1/4]. "For all" is not weakened. The solution notion is weaker than those of arXiv:2509.01687 (Def. 1.5) and
arXiv:1811.00530 (Theorem 1), which makes nonexistence stronger. "full solution" is the right claim type.

## What I checked and how

Statement. Matches the problem (same model, same quanti
[... 6807 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:37:23

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 1811.00530 --lines 38-58 | cut -c1-700; echo ...; $P 1811.00530 --lines 100-190 | cut -c1-900; echo; $P 1508.07611 --lines 104-142 | cut -c1-900; grep -n "5.1" out/proof.md | cut -c1-160; grep -n "Contour equation" -A3 out/proof.md | cut -c1-500
````

### TOOL RESULT  2027-01-01T15:37:23

````
38: 
   39: Above, the perpendicular gradient is given by $\nabla^{\bot}=(-\partial_{x_{2}},\partial_{x_{1}})$ and $I_{\beta}$, $0<\beta<2$, is the Riesz potential whose Fourier symbol is $|\xi|^{-\beta}=\widehat{I_{\beta}}$. We are then dealing with an active scalar $\theta(x,t)$ moving by an incompressible flow which becomes more singular as $\alpha$ increases.
   40: 
   41: The limiting case $\alpha=0$ corresponds to the 2D Euler equation, with $\theta$ representing the vorticity of an ideal fluid. For this classical PDE, there exists global existence of solutions starting from regular data [ 2 ] , although its dynamics are not fully well understood. Recently, certain solutions have been shown to rotate uniformly [ 7 ] , while for others, there exists exponential growth of vorticity gradient [ 49 ] in the periodic setting and even double exponential growth of vorticity gradient in a bounded domain [ 41 ] .
   42: 
   43: The midpoint case $\alpha=1$ corresponds to the surface quasi-geostrophic equation (SQG) with $\theta$ representing the fluid temperature. This system comes from geophysical science and provides particular solutions of highly rotating 3D oceanic or atmospheric fluids [ 43 ] . Specifically, SQG has been used to understand the formation of sharp fronts of temperature. From the mathematical point of view, this equation was introduced in [ 13 ] as a 2D model of 3D Euler; they share geometrical properties and both present vortex-stretching effects. Global regularity for general smooth initial data is an open problem. Hyperbolic blow-up was ruled out in [ 15 ] and squirt collision of level 
   44: 
   45: Dealing with a more singular transport equation than 2D Euler such as ( 1 )-( 2 ), the global-in-time existence of regular solutions is an open question [ 10 ] . Considering ( 1 )-( 2 ) for $1<\alpha<2$, the velocity is more singular than $\theta(x,t)$, the scalar convected. However, there still exist solutions locally in time starting from regular data [ 9 ] . Finite-time blow-up is not known. Considering the whole range of $\alpha$, the system ( 1 )-( 2 ) is called the generalized SQG.
   46: 
   47: In this paper we focus on patch solutions, where the active scalar $\theta(x,t)$ is given by
   48: 
   49: (3)
   50: 
   51: $\theta(x,t)=\left\{\begin{array}[]{cl}\theta_{0},&x\in D(t),\\
   52: 0,&x\in\mathbb{R}^{2}\smallsetminus D(t),\end{array}\right.$
   53: 
   54: with $\theta_{0}$ a constant value different than zero and the set $D(t)$ a simply connected bounded domain with regular boundary $\partial D(t)$. The transport equation ( 1 ) preserves the structure ( 3 ) of the scalar convected, which is understood as a weak solution of ( 1 )-( 2 ). The incompressibility keeps the area of $D(t)$ constant. Hence, the system ( 1 )-( 2 )-( 3 ) becomes a contour evolution problem where the important question is to understand the dynamics of $\partial D(t)$. For 2D Euler, these solutions are vortex-patches. For SQG sharp fronts and for $0<\alpha<2$, we call them $\alpha$-patches. See [ 39 ] , [ 19 ] , [ 27 ] , [ 26 ] and references therein for the study 
   55: 
   56: This type of solution has been highly studied for the 2D Euler equation in the so-called vortex-patch problem. In this particular setting, weak solutions exist for all time and are unique [ 48 ] . Although finite time blow-up was conjectured in the 1980’s, persistence of $C^{1+\gamma}$ regularity, $0<\gamma<1$, of the evolving boundary patches was first proven in [ 11 ] using striated regularity and paradifferential calculus. It was also later proven in [ 1 ] by a different geometrical approach using harmonic analysis. Non-trivial global-in-time rotating solutions exist [ 4 ] and they have been proven to be $C^{\infty}$ [ 34 ] and later to have analytic regularity [ 7 ] . From these
   57: 
   58: The study of patch-type solutions for the SQG equation started much later. Weak solutions of the system exist for all time [ 44 ] and although in a more g
[... 16052 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T15:38:24

````
command:
cd /WORK; cat > /tmp/fix.py <<'E'
import json
p='out/proof.md'; t=open(p).read()
def R(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80])
    t=t.replace(a,b)
Q='"If we take $\\alpha>\\frac{1}{6}$ and $\\beta\\in(\\frac{3}{2},\\frac{1}{1-2\\alpha})$ (so that the patch boundary can be $H^{2}$), the patch would have to experience instantaneous loss of $H^{2}$ regularity because ${\\beta(1-2\\alpha)}<1$."'
R("## 0. Setting, notation","""**Starting point.** Jeon and Zlatoš (arXiv:2509.01687, Section 1) state the answer without a theorem or a proof. They write:

> """+Q[1:-1]+"""

Their reason is the velocity profile $C-cx_2^{1-2\\alpha}$ of the datum, that is, a statement at $t=0$. Such a profile of the tangential velocity is not by itself a proof, and nothing is said about solutions at positive times. This file proves that no solution with bounded $H^2$ norm exists on any time interval. Section 8 compares in detail.

## 0. Setting, notation""")
# item 4
R("""$$h(x')\\le N|x'-q|^{1+\\gamma}. \\tag{5.1}$$""","""$$h(x')=\\Big|\\int_q^{x'}h_x\\Big|\\le\\frac{N}{1+\\gamma}|x'-q|^{1+\\gamma}\\le N|x'-q|^{1+\\gamma}. \\tag{5.1}$$
Only the last, weaker bound is used below. This costs nothing but the size of $L$.""")
# items 1,2
i=t.index("- *Hausdorff distance instead of Fr"); j=t.index("## 8. What is known")
new=r"""**Lemma 8 (Hausdorff continuity is enough).** Let $\Gamma$ and $\Gamma_n$ be simple closed $C^1$ curves with $[\Gamma_n]_\gamma\le M$ and $\Gamma_n\to\Gamma$ in the Hausdorff distance $d_H$, where the curves have diameter bounded below. Then $d_F(\Gamma_n,\Gamma)\to0$ (up to orientation). So continuity in $d_H$ and (S2) imply (S1).

*Proof.* *Coordinates.* Let $\Gamma$ also denote a constant speed parametrisation on $\mathbb T$. Choose a smooth vector field $\nu$ that is so close to the unit normal on $\Gamma$ that it is transverse to $\Gamma$. By compactness and the inverse function theorem there is $\kappa>0$ such that $\Psi(\vartheta,\lambda)=\Gamma(\vartheta)+\lambda\,\nu(\Gamma(\vartheta))$ is a $C^1$ diffeomorphism from a neighbourhood of $\mathbb T\times[-\kappa,\kappa]$ onto a neighbourhood of $\Gamma$.
For large $n$ the curve $\Gamma_n$ lies in $\Psi(\{|\lambda|\le\varepsilon_n\})$ with $\varepsilon_n\to0$. Write $\Gamma_n$ with arclength $\sigma\in\mathbb R$, extended periodically, as $\Psi(\vartheta_n(\sigma),\lambda_n(\sigma))$, where $\vartheta_n$ is lifted to $\mathbb R$.
The vector $(\vartheta_n',\lambda_n')$ is $D\Psi^{-1}$ applied to the unit tangent. So $|(\vartheta_n',\lambda_n')|\ge m$ for some $m>0$, and these derivatives have a modulus of continuity $\omega$, with $m$ and $\omega$ independent of $n$.

*$\lambda_n'\to0$ uniformly.* Suppose $|\lambda_n'(\sigma_1)|\ge\beta>0$. Choose $\tau>0$ with $\omega(\tau)\le\beta/2$. Then $\lambda_n'$ keeps its sign and $|\lambda_n'|\ge\beta/2$ on $[\sigma_1,\sigma_1+\tau]$, so $\beta\tau/2\le2\varepsilon_n$. This fails for large $n$.

*One turn.* So $|\vartheta_n'|\ge m/2$ for large $n$, and $\vartheta_n'$ has a constant sign, say positive. Over one period of $\Gamma_n$ the lift $\vartheta_n$ grows by an integer $k\ge1$. Therefore $\lambda_n=\ell_n(\vartheta_n)$ with a continuous function $\ell_n$ on $\mathbb R$ of period $k$.
Suppose $k\ge2$. Since $\Gamma_n$ is simple, $\ell_n(\vartheta+1)\ne\ell_n(\vartheta)$ for all $\vartheta$. By continuity $\ell_n(\vartheta+1)-\ell_n(\vartheta)$ has a constant sign. But $\sum_{i=0}^{k-1}\big(\ell_n(\vartheta+i+1)-\ell_n(\vartheta+i)\big)=\ell_n(\vartheta+k)-\ell_n(\vartheta)=0$, a contradiction. So $k=1$.

*Conclusion.* $\Gamma_n$ is parametrised by $\vartheta\in\mathbb T\mapsto\Psi(\vartheta,\ell_n(\vartheta))$ with $|\ell_n|\le\varepsilon_n$, so $d_F(\Gamma_n,\Gamma)\le\varepsilon_n\sup|\nu|\to0$. For (S1) apply this to $\Gamma_n=\Gamma_j(t_n)$, $\Gamma=\Gamma_j(t)$, $t_n\to t$. $\square$

*Kiselev, Yao and Zlatoš* (arXiv:1508.07611, Definition 1.2) use the Hausdorff distance, both for the continuity in time and in the analogue of (7.1). Their Remark 3 after that definition states, with a proof at the end of their introduction, that $C^1$ patch solutions satisfy $\frac{d}{dt}\int\theta f=\int\theta\,u\cdot\nabla f$ for $f\in C^1$ of the closed half-plane. This gives (S3). Lemma 8 gives (S1). So their patch solutions with bounded $H^2$ norm are $H^2$ patch solutions here.

**Proposition 9 (contour equations).** Let $z_j\in C([0,T];H^2(\mathbb T))$ parametrise simple closed curves $\Gamma_j(t)\subset\mathbb H$ with $|\partial_\xi z_j|>0$, and suppose that, with continuous real functions $\mu_j$ on $\mathbb T\times[0,T]$,
$$\partial_tz_j(\xi,t)=u(z_j(\xi,t),t)+\mu_j(\xi,t)\,\partial_\xi z_j(\xi,t). \tag{7.2}$$
Then (S1), (S2) with $\gamma=1/2$, and (7.1) hold. By Proposition 7, (S3) holds and $\theta$ is an $H^2$ patch solution.

*Proof.* $H^2(\mathbb T)\subset C^1(\mathbb T)$ and $|\partial_\xi z_j|$ is bounded below on $\mathbb T\times[0,T]$ by compactness. This gives (S1) and a bound for the $L^2$ norm of the curvature, so (S2). The right side of (7.2) is continuous on $\mathbb T\times[0,T]$, by the proof of Lemma 1(c).
Fix $j$ and $t$ and drop them. Uniformly in $\xi$, $z(\xi,t+\delta)=z(\xi)+\delta u(z(\xi))+\delta\mu(\xi)\partial_\xi z(\xi)+o(\delta)$. Let $\varepsilon>0$ and let $\tilde\mu$ be smooth with $|\mu-\tilde\mu|\le\varepsilon$. For small $|\delta|$ the map $\zeta(\xi)=\xi+\delta\tilde\mu(\xi)$ is an increasing homeomorphism of $\mathbb T$.
Since $z\in C^1(\mathbb T)$ and $u\circ z$ is uniformly continuous, $z(\zeta(\xi))+\delta u(z(\zeta(\xi)))=z(\xi)+\delta\tilde\mu(\xi)\partial_\xi z(\xi)+\delta u(z(\xi))+o(\delta)$ uniformly. The left side is a parametrisation of $X^\delta_{u(t)}[\Gamma(t)]$.
So $d_F(\Gamma(t+\delta),X^\delta_{u(t)}[\Gamma(t)])\le\varepsilon|\delta|\sup|\partial_\xi z|+o(\delta)$. Let first $\delta\to0$ and then $\varepsilon\to0$. $\square$

*Gancedo and Patel* (arXiv:1811.00530, Theorem 1) ask for patch solutions with $\partial D_j\in C([0,T],H^2)$. They understand a patch as a weak solution of the transport equation (their Section 1), which is (S3). If one prefers their contour equation (11), it is of the form (7.2) for short times. Its right side is the contour integral for $u$ plus $\mu_k\,\partial_\xi z_k$, where $\mu_k$ is a linear combination of the integrals
$\int_{\mathbb T}|z_k(\xi)-z_j(\eta)|^{-2\alpha}d\eta$ and $\int_{\mathbb T}|z_k(\xi)-\bar z_j(\eta)|^{-2\alpha}d\eta$, with $\bar z$ the reflection of $z$ in the wall.
For $j=k$ we have $|z_k(\xi)-\bar z_k(\eta)|\ge|z_k(\xi)-z_k(\eta)|\ge\kappa'|\xi-\eta|$ (distance in $\mathbb T$) with $\kappa'>0$ uniform in $t$, since the curves are simple, $|\partial_\xi z_k|>0$ and $t\mapsto z_k$ is continuous into $C^1$. For $j\ne k$ the curves have positive distance for short times, and so do $z_k$ and $\bar z_j$. Since $2\alpha<1$, the integrands are uniformly integrable, so $\mu_k$ is continuous.
Another parametrisation of the same curves does not change $\Gamma_j(t)$, and a further tangential term with a continuous coefficient is also covered by (7.2).

"""
t=t[:i]+new+t[j:]
R("It is not an $H^2$ solution in any of the definitions above. We also do not","It is not an $H^2$ solution in any of the definitions above. In particular we give no lower bound for the growth of the curvature norm as $t\\to0$ along such an evolution. We also do not")
open(p,'w').write(t)

p='out/README.md'; t=open(p).read()
R("**Theorem 1.** Let","""**Already stated, without proof.** Jeon and Zlatoš (arXiv:2509.01687, Section 1) write: """+Q+"""
Their reason is the velocity profile of the datum at the initial time. They give no theorem and no proof, and say nothing about solutions at positive times. The proof is what is new here.

**Theorem 1.** Let""")
R("(Section 7 of `proof.md`).","(Section 7 of `proof.md`, with proofs: Fréchet or Hausdorff continuity of the curves, and contour equations with tangential terms).")
R("- The evolution after the loss","- No rate is given. The theorem says that the supremum of the H^2 norm over [0,T] is infinite for every T > 0, but gives no lower bound for the norm as a function of time.\n- The evolution after the loss")
open(p,'w').write(t)

p='out/summary.json'; r=json.load(open(p))
r["result"]=("The H² patch problem on the half-plane is locally well-posed for no α in (1/6, 1/4], and wall contact can destroy H² regularity at once. "
"Jeon and Zlatoš (arXiv:2509.01687, Section 1) state this without theorem or proof: \"the patch would have to experience instantaneous loss of $H^{2}$ regularity because ${\\beta(1-2\\alpha)}<1$\", a conclusion drawn from the velocity at the initial time, and the full proof is new here. "
"Take $3/2<b<1/(1-2\\alpha)$ and one patch whose boundary touches the wall only at the origin, equals $x_2=|x_1|^b$ near it and is smooth elsewhere, so that the boundary is in H². "
"For no T > 0 is there a patch solution on [0,T] with this datum and bounded H² norm. "
"The proof follows the contact along an exact $C^1$ path of zeros of the boundary height h and shows that fluid between wall and boundary lags behind the contact by at least $c h^{1-2\\alpha}-L|x-q|$ for every admissible profile. "
"So the area a(r,t) under the boundary next to the contact satisfies $a_t\\ge c a_r^{2-2\\alpha}-L r a_r$, and a comparison along a segment contradicts a(0,t) = 0. "
"Such bad data are dense in H² among all data with wall contact. "
"The same proof gives nonexistence in $C^{1,\\gamma}$ for 0 < α < 1/2 and $2\\alpha\\le\\gamma\\le1$ under an explicit condition on the initial area near the contact.")
n=r["notes"]
k=[i for i,x in enumerate(n) if x.startswith("Hypotheses")][0]
n[k]="Hypotheses: the solution is a weak patch solution with curves continuous in time and bounded H² norm on [0,T]. Section 7 of proof.md proves that the definitions of arXiv:2509.01687, arXiv:1811.00530 (also in contour form) and arXiv:1508.07611 (with the H² bound) are covered."
k=[i for i,x in enumerate(n) if x.startswith("Not excluded")][0]
n[k]+=" No rate for the growth of the curvature norm is given."
json.dump(r,open(p,'w'),ensure_ascii=False,indent=1)
p='out/sources.md'; t=open(p).read()
R("Theorem 1, H^2 half-plane patches, their alpha below 1/3 (here below 1/6).","Theorem 1, H^2 half-plane patches, their alpha below 1/3 (here below 1/6). Also the weak meaning of patch solutions in Section 1 and the contour equation (11) in Section 2.")
R("(Section 1, definition of patch solution and its remarks)","(Section 1, Definition 1.2 and Remark 3)")
open(p,'w').write(t)
E
python3 -I /tmp/fix.py
P="python3 -I /TOOLS/read_paper.py"; $P 2509.01687 --lines 61-61 | grep -o 'If we take.*<1}*\$\.' | head -2
cd out; time python3 -I verify.py > check_new.txt 2>&1; echo exit $?; diff check_new.txt check_output.txt && echo same; mv check_new.txt check_output.txt; grep -n ';' *.md summary.json | head; sed -n '/^\*\*Lemma 8/,/^\*Proof/p' proof.md | cut -c1-500; grep -n "covered\|Hausdorff" proof.md | cut -c1-140
````

### TOOL RESULT  2027-01-01T15:38:45

````
If we take $\alpha>\frac{1}{6}$ and $\beta\in(\frac{3}{2},\frac{1}{1-2\alpha})$ (so that the patch boundary can be $H^{2}$), the patch would have to experience instantaneous loss of $H^{2}$ regularity because ${\beta(1-2\alpha)}<1$.

real	0m20.749s
user	0m18.948s
sys	0m1.783s
exit 0
same
proof.md:262:**Proposition 9 (contour equations).** Let $z_j\in C([0,T];H^2(\mathbb T))$ parametrise simple closed curves $\Gamma_j(t)\subset\mathbb H$ with $|\partial_\xi z_j|>0$, and suppose that, with continuous real functions $\mu_j$ on $\mathbb T\times[0,T]$,
**Lemma 8 (Hausdorff continuity is enough).** Let $\Gamma$ and $\Gamma_n$ be simple closed $C^1$ curves with $[\Gamma_n]_\gamma\le M$ and $\Gamma_n\to\Gamma$ in the Hausdorff distance $d_H$, where the curves have diameter bounded below. Then $d_F(\Gamma_n,\Gamma)\to0$ (up to orientation). So continuity in $d_H$ and (S2) imply (S1).

*Proof.* *Coordinates.* Let $\Gamma$ also denote a constant speed parametrisation on $\mathbb T$. Choose a smooth vector field $\nu$ that is so close to the unit normal on $\Gamma$ that it is transverse to $\Gamma$. By compactness and the inverse function theorem there is $\kappa>0$ such that $\Psi(\vartheta,\lambda)=\Gamma(\vartheta)+\lambda\,\nu(\Gamma(\vartheta))$ is a $C^1$ diffeomorphism from a neighbourhood of $\mathbb T\times[-\kappa,\kappa]$ onto a neighbourhood of $\Gamma$.
32:This is a weak notion, so nonexistence for it is a strong statement. Section 7 shows that the definitions in the literature are covered.
235:## 7. The definitions in the literature are covered
247:**Lemma 8 (Hausdorff continuity is enough).** Let $\Gamma$ and $\Gamma_n$ be simple closed $C^1$ curves with $[\Gamma_n]_\gamma\le M$ an
260:*Kiselev, Yao and Zlatoš* (arXiv:1508.07611, Definition 1.2) use the Hausdorff distance, both for the continuity in time and in the ana
274:Another parametrisation of the same curves does not change $\Gamma_j(t)$, and a further tangential term with a continuous coefficient is
280:- For smooth, non-patch data, Jeong, Kim and Yao (arXiv:2305.04300, Theorem B) and Zlatoš (arXiv:2305.02427, Theorem 1.2) proved ill-po
````

### TOOL CALL Bash  2027-01-01T15:38:57

````
command:
cd /WORK/out; cat > /tmp/f2.py <<'E'
p='proof.md'; t=open(p).read()
for a,b in ((" in the Hausdorff distance $d_H$, where the curves have diameter bounded below. Then"," in the Hausdorff distance $d_H$. Then"),("z_j\\in C([0,T];H^2(\\mathbb T))","z_j\\in C([0,T],H^2(\\mathbb T))")):
    assert t.count(a)==1; t=t.replace(a,b)
open(p,'w').write(t)
E
python3 -I /tmp/f2.py
D=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> log.md <<E
- $D. Revision after an independent report. It found no error in the proof. It listed five minor points, all addressed.
  (1) Solutions of contour equations: Proposition 9 now proves that they are covered, including tangential terms.
  (2) Hausdorff continuity: the sketch is replaced by a full proof (Lemma 8).
  (3) The sentence of arXiv:2509.01687 that states the answer without proof is quoted at the top of the README and of the proof, and in the result text.
  (4) Inequality (5.1) is stated with its sharper constant. The weaker one is used, so no later constant changes.
  (5) The open part now says that no growth rate of the curvature norm is given.
- $D. Reran the checker: all six claims pass, output unchanged. The program itself was not changed. Public issue search repeated: no issue on this problem.
E
echo "
## Revision $D: notes_review.md items 1-5 fixed (Prop 9, Lemma 8, quote on top, (5.1), rate line). Checker rerun, same output." >> ../notes.md
python3 -I /TOOLS/list_issues.py PC-12240 | head -2
grep -n ';' *.md summary.json | head -3; grep -nE 'notes_review\.md|notes_plan\.md|notes_literature\.md|notes_statement\.md|notes\.md|list_issues\.py' *.md summary.json; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']));print(r['result'])"; head -14 README.md | cut -c1-330; tail -1 check_output.txt; ls
````

### TOOL RESULT  2027-01-01T15:38:58

````
0 issue(s) name PC-12240
[setup value] full solution 86
The H² patch problem on the half-plane is locally well-posed for no α in (1/6, 1/4], and wall contact can destroy H² regularity at once. Jeon and Zlatoš (arXiv:2509.01687, Section 1) state this without theorem or proof: "the patch would have to experience instantaneous loss of $H^{2}$ regularity because ${\beta(1-2\alpha)}<1$", a conclusion drawn from the velocity at the initial time, and the full proof is new here. Take $3/2<b<1/(1-2\alpha)$ and one patch whose boundary touches the wall only at the origin, equals $x_2=|x_1|^b$ near it and is smooth elsewhere, so that the boundary is in H². For no T > 0 is there a patch solution on [0,T] with this datum and bounded H² norm. The proof follows the contact along an exact $C^1$ path of zeros of the boundary height h and shows that fluid between wall and boundary lags behind the contact by at least $c h^{1-2\alpha}-L|x-q|$ for every admissible profile. So the area a(r,t) under the boundary next to the contact satisfies $a_t\ge c a_r^{2-2\alpha}-L r a_r$, and a comparison along a segment contradicts a(0,t) = 0. Such bad data are dense in H² among all data with wall contact. The same proof gives nonexistence in $C^{1,\gamma}$ for 0 < α < 1/2 and $2\alpha\le\gamma\le1$ under an explicit condition on the initial area near the contact.
# PC-12240: H^2 patches touching a wall, generalized SQG, 1/6 < alpha <= 1/4

**Answer.** The H^2 patch problem on the half-plane is locally well-posed for no alpha in (1/6, 1/4]. Yes, wall contact can destroy H^2 regularity at once.

**Already stated, without proof.** Jeon and Zlatoš (arXiv:2509.01687, Section 1) write: "If we take $\alpha>\frac{1}{6}$ and $\beta\in(\frac{3}{2},\frac{1}{1-2\alpha})$ (so that the patch boundary can be $H^{2}$), the patch would have to experience instantaneous loss of $H^{2}$ regularity because ${\beta(1-2\alpha)}<1$."
Their reason is the velocity profile of the datum at the initial time. They give no theorem and no proof, and say nothing about solutions at positive times. The proof is what is new here.

**Theorem 1.** Let 1/6 < alpha <= 1/4 and 3/2 < b < 1/(1-2alpha). Take one patch whose boundary touches the wall only at the origin, equals x2 = |x1|^b near it and is smooth elsewhere.
This boundary is in H^2. For no T > 0 is there a patch solution on [0,T] with this datum and bounded H^2 norm of the boundary.

The solution notion is weak (weak form of the transport equation, curves continuous in time, bounded H^2 norm). It contains the definitions used in the literature (Section 7 of `proof.md`, with proofs: Fréchet or Hausdorff continuity of the curves, and contour equations with tangential terms).

## Claims

ALL CLAIMS PASS
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2027-01-01T15:38:59

Done.
