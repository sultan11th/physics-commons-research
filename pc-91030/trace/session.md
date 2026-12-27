# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91030. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T23:26:38 to 2026-12-27T00:56:53.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-26T23:26:39

[Instruction text removed. It starts the work on PC-91030 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T23:26:41

````
command:
cd /WORK/PC-9009180; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9009180 | head -40; cat notes_plan.md

description:
List folder, check public issues, read plan
````

### TOOL RESULT  2026-12-26T23:26:42

````
Sat Dec 26 23:26:42 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 26 23:26 .
drwxrwxr-x 701 user user 36864 Dec 26 23:25 ..
-rw-rw-r--   1 user user  7675 Dec 26 18:27 notes_statement.md
-rw-rw-r--   1 user user  9790 Dec 26 18:32 code_search.md
drwxrwxr-x   4 user user  4096 Dec 26 18:33 dl
drwxrwxr-x   2 user user  4096 Dec 26 16:37 input
drwxrwxr-x   2 user user  4096 Dec 26 18:27 out
-rw-rw-r--   1 user user  7597 Dec 26 18:27 notes_plan.md
-rw-rw-r--   1 user user  4701 Dec 26 18:35 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 26 18:35 runs
drwxrwxr-x   2 user user  4096 Dec 26 18:26 work

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 26 16:37 .
drwxrwxr-x 7 user user 4096 Dec 26 23:26 ..
-rw-rw-r-- 1 user user    2 Dec 26 16:37 accepted_results.json
-rw-rw-r-- 1 user user 6551 Dec 26 16:37 problem.json
-rw-rw-r-- 1 user user  855 Dec 26 16:37 proposal_comments.md
-rw-rw-r-- 1 user user 7618 Dec 26 16:37 proposal_issue.md
-rw-rw-r-- 1 user user   69 Dec 26 16:37 related_index.md
-rw-rw-r-- 1 user user    2 Dec 26 16:37 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 26 18:27 .
drwxrwxr-x 7 user user 4096 Dec 26 23:26 ..
-rw-rw-r-- 1 user user 1357 Dec 26 18:35 log.md
-rw-rw-r-- 1 user user 2095 Dec 26 18:35 sources.md
  108  1444  7597 notes_plan.md
   92  1501  7675 notes_statement.md
   43   766  4701 notes_literature.md
  243  3711 19973 total
0 issue(s) name PC-9009180
[setup line removed]

## Main target

Theorem to prove. With R_0(d) and Delta R(d) as defined in the problem (dimensionless ODE formulation, both squares kept),
R_0(d) < Delta R(d) for every integer 4 <= d <= 45, and R_0(d) > Delta R(d) for every integer d >= 46.

The numerics say the statement is true. This would be a computer-assisted proof, not a counterexample.

## What counts as settled

- A certified upper bound R_0 < Delta R for each of the 42 integers d = 4..45, with the momentum tail bounded from above.
- A certified lower bound R_0 > Delta R for each integer 46 <= d < d_0. The tail and any other positive piece may be dropped.
- A proof with explicit constants that R_0 > Delta R for all d >= d_0. A realistic d_0 is 200 to 1000.
- All three parts are needed. The finite checks alone are a partial result and are not the target.

## Routes

Notation: eps = 1/d, b = u^2, rho = eps + b, h = eps/2 + b/4, L = 1 + |log rho|,
D = (1+b)^2 w(X)^4 [(L U)^2 + pi^2 (L G)^2], and
D_app = h^-2 (1 + 2 eps + b log 2 - 2 eps^2/h). Then R_0/Delta R = eps^1.5 lam/(pi sqrt2 (1-eps)^2) * int_0^inf D du.

### Route A (preferred): validated finite checks plus an effective large-d bound

1. Enclose D(eps,u) at a point by interval arithmetic. Flux ratio on the exterior, Frobenius series at the horizon, Taylor steps to X.
   ROUTINE. A prototype works (see Probe). It still lacks a rigorous remainder for the Frobenius series.
2. Enclose the momentum integral on 0 < u < U. Gauss-Legendre with the analytic (Bernstein ellipse) error bound, from complex interval
   enclosures of D, or Taylor jets in u. KNOWN theorem, ROUTINE implementation.
3. Upper bound of the tail for d = 4..45. With t = x-1, m = w^2/w_h^2, n = F'/(b w_h^2), the energy
   Z^2 + (t m/(b n)) Z'^2 is decreasing in t when t m n is increasing. This bounds D by C/u^2 with explicit C. ROUTINE. The bound must hold uniformly
   for u >= U, so it needs an interval treatment in 1/b on a fixed range of y = b t.
[... 5573 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T23:26:42

````
command:
cd /WORK/PC-9009180; cat notes_statement.md; echo; echo =====; cat notes_literature.md; ls notes.md 2>/dev/null

description:
Read brief and prior-work search
````

### TOOL RESULT  2026-12-26T23:26:42

````
Exit code 2
# Brief for PC-9009180

## Exact statement

Prove or disprove, for integer d: R_0 < Delta R for 4 <= d <= 45, and R_0 > Delta R for d >= 46. One reversed or equal comparison is a
counterexample. d = boundary spacetime dimension. d = 3 is excluded. The gravitational prescription is taken as given.

Definitions (copied from the problem, `input/problem.json`, field `statement`):
- eps = 1/d, lam = 1 - 2 eps, c = (1-eps)/(2 lam), X = 1 + 1/lam, v_E = X^(eps-1)/sqrt(lam).
- For u > 0: w = x^lam/(x^lam + u^2), P = (1-x) w^2, F = c w - w^2/2, ODE (P Z')' = F' Z on 0 < x <= X, primes d/dx.
- G analytic at x = 1 with G(1) = 1. U bounded at x = 0, and U + G log|1-x| extends as one analytic function through x = 1.
- LZ = Z(X) - X Z'(X)/(1-eps).
- Delta R = v_E (d-1)^1.5.
- R_0 = v_E lam/(pi sqrt(2(1-eps))) * int_0^inf (1+u^2)^2 w(X)^4 [(LU)^2 + pi^2 (LG)^2] du. Both squares are required.

Success = all three parts: certified signs for d = 4..45 (upper bound, tail included), certified signs for 46 <= d < d_0 (lower bound, tail may
be dropped), and a proof for all d >= d_0 with explicit constants. The problem accepts a proof from the ODE form. A partial result is not the target.

## The bar

- Note, eq. (2) and section 10 (`dl/note/proof.md`, lines 23-31 and 346-375): R_0/Delta R = 1 + (2 log 2 - 1)/d + O(d^-1.5), no effective cutoff.
- Note, section 11 and `dl/note/results.csv`: uncertified gaps, -0.01291 at 45 and +0.00232 at 46.
- arXiv 2612.31489 Table 1 (paper cache `/PAPERS/2612.31489.txt`, from line 637): R_0 for d = 3..10. d = 4: 2.3883504, d = 10: 13.844313.

## Formulas to start from

b = u^2, al = eps/(2 lam), c = 1/2 + al, g = 1 - w = b/(b + x^lam), w_h = 1/(1+b), rho = eps + b, h = eps/2 + b/4.
- R_0/Delta R = eps^1.5/(pi sqrt2) * lam/(1-eps)^2 * int D du. D is the integrand above including (1+b)^2 w(X)^4.
- Exterior: r = P Z'/Z, r' = F' - r^2/P, 0 <= r <= F. With r = w (al + g/2 - v) and s = log x:
  dv/ds = (x + b x^(2 eps)) H^2/(1-x) - lam g v, H = al + g/2 - v. Start: v in [0, al + b w_h/2] at very negative s. Two solutions
  approach each other with rate lam g + (x + b x^(2 eps))(H1 + H2)/(1-x) >= lam g, so the start error dies.
- Horizon: t = x - 1, m = w^2/w_h^2, q = F'/w_h^2, (t m Z')' = -q Z. phi = t m Z'. G = sum g_n t^n, phi_{n+1} = -(q G)_n/(n+1).
  K = -G log|t| + A, A(0) = 0, (t m A')' = -q A + m G' + (m G)'.
- Matching at x_m < 1: P Z' = -w_h^2 phi. tau = -(r K + w_h^2 phi_K)/(r G + w_h^2 phi_G), U = K + tau G.
- Radius of convergence at x = 1 is at most 1 (branch point at x = 0). X - 1 = 1/lam is in (1, 2], so step from t_m = min(0.4, 4/(1+b)) to X.
- D_app = h^-2 (1 + 2 eps + b log 2 - 2 eps^2/h). int D_app du = pi sqrt2 eps^-1.5 [1 + (2 log 2 - 1) eps] exactly in this form (check it by
  the substitution u = sqrt(2 eps) y, note section 10).
- Sign condition for large d, up to the exact prefactor lam/(1-eps)^2 = 1 - eps^2/(1-eps)^2:
  E = int (D - D_app) du > -(2 log 2 - 1) pi sqrt2 sqrt d.

## Suggested plan of work

1. Finish the point enclosure: add a rigorous tail for the Frobenius series (write G = polynomial + t^(N+1) [-R, R] and check a contraction).
   Replace or justify libm calls under upward rounding. Scale the interior vector as (Z, phi/sqrt(b ...)) or use a QR frame to stop the growth at
   large u.
2. Quadrature error: analytic Gauss bound from complex interval enclosures of D on ellipses around the panels of `t2.py` (first edge
   0.5 sqrt(2/d), then ratio 1.6). A crude sup is enough, since convergence is about 1e-13 with 12 nodes. The enclosure must also show that
   r G + w_h^2 phi_G has no zero in the complex region. Treat [0, first edge] as an ordinary panel (D depends on u only through b = u^2, so check
   analyticity at u = 0 for fixed eps > 0).
3. Lower bounds for 46 <= d < d_0 on [0, 32] or less. At d = 46 the margin without tail is 0.001376 out of 153.26, so the total relative error
   must stay below 9e-6. Larger d is easier.
4. Upper bounds for 4 <= d <= 45. Need int_32^in
[... 6039 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T23:26:45

````
command:
cd /WORK/PC-9009180; sed -n '55,92p' notes_statement.md; ls -laR work runs dl | head -60; cat input/proposal_comments.md; head -c 3000 input/problem.json

description:
Read rest of brief, list prototype files and problem
````

### TOOL RESULT  2026-12-26T23:26:46

````
U^2 + pi^2 G^2 plus the derivative part is pi^2 (J0^2+Y0^2+J1^2+Y1^2), which is 9.36 at y = 1 and 4.51 at y = 4. D u^2 is then at most about
   8 times that. Larger y0 is better (En falls like 8.9/sqrt(y0)). With y0 = 16, U near 150 should be enough. Make it uniform in 1/b by
   intervals, including tau + log b from the exterior.
5. Large d. Split at b_1 (0.01 is a reasonable start).
   - b <= b_1: track constants through (9)-(14) of the note (`dl/note/proof.md`, lines 210-345). Only a lower bound on D is needed, so only an
     upper bound on j. The matching at x_0 = 1/2 and the propagation to X are ordinary Taylor expansions in (eps, b), so interval jets of
     order 3 give the constants.
   - b >= b_1: lower bound on D - D_app over boxes in (eps, u), eps in [0, 1/d_0], with mean value forms. Beyond u = 4 drop D (this costs about 0.56
     in E at large d) and integrate D_app exactly.
   - Budget: E is about -10.6 at d = 200, and -24.3 is allowed. At d = 1000, -54.3 is allowed.
6. Write one checker program per claim, each fast.

## Source notes

- `dl/note/proof.md` (proposers' note, github.com/DelicateNorman/sound-crossing at commit bea5a616). Derivation of the scaled problem (sections 1-2),
  existence and positivity (3-4), tail bound C/u^2 without constant (5), uniform expansion (6-9), coefficient (10). No constants anywhere. I read all of it
  and did not check every estimate by hand. Recheck each one that is used.
- `dl/note/static.cpp`, `spectrum.py`, `results.csv`: their Runge-Kutta solver and table. Good for cross-checks only.
- arXiv 2612.31489, sections 5.1, 5.3, 9.2 read. Gives eq. (50) for R_0, Table 1, the k^-3 decay of the integrand, and the remark that a large-d
  expansion may give R_0 analytically. It does not mention a crossing.

## What was computed (folder `work/`, logs in `runs/`)

- `st.hpp`: templated solver (double and interval). Interval type stores (-lo, hi) with upward rounding, so call fesetround(FE_UPWARD) first. Taylor
  order 22, Frobenius order 60, a priori Picard boxes. Known gaps: Frobenius remainder missing, libm accuracy assumed (1e-15 relative widening).
- `p1.cpp` builds `p1.so`. Command: g++ -O2 -march=native -frounding-math -shared -fPIC -o work/p1.so work/p1.cpp
- `t1.py`: point enclosures against the proposers' solver. All agree.
- `t2.py MODE work/p1.so`: `sum` (gaps and E), `iv` (interval node sums), `rem` (D - D_app over log), `tail`, `wide` (u-interval widths).
  Results in `runs/sum.log`, `runs/iv.log`, `runs/rem.log`, `runs/tail.log`, `runs/wide.log`.
- `t3.py`: constant in (11) at x_0 = 1/2 is at most 0.13 in 24 cases, and t m n is increasing in all sampled cases (`runs/t3.log`).
- `p4.cpp`: eps-interval test (`runs/p4.log`). printf rounds upward there, so u = 0.1 is printed as 0.2 and widths 1e-5, 1e-4 as 2e-5, 2e-4.
- Relative width for a u-interval of relative half-width f is about 4 f at u = 0.05, 42 f at 0.2, 136 f at 1, and over 1e4 f at 4 (d = 46).

## Pitfalls already met

- The interval Riccati step must use the centred form with the contraction factor. The naive form expands and blows up.
- At large u the exterior step must scale like sqrt((1-x)/b), and smaller still during the start transient.
- At d = 4 the start of the exterior must be at s near -40/lam, because the decay rate is only lam.
dl:
total 16
drwxrwxr-x 4 user user 4096 Dec 26 18:33 .
drwxrwxr-x 7 user user 4096 Dec 26 23:26 ..
drwxrwxr-x 2 user user 4096 Dec 26 18:21 note
drwxrwxr-x 2 user user 4096 Dec 26 18:35 prior1

dl/note:
total 60
drwxrwxr-x 2 user user  4096 Dec 26 18:21 .
drwxrwxr-x 4 user user  4096 Dec 26 18:33 ..
-rw-rw-r-- 1 user user  6666 Dec 26 18:21 README.md
-rw-rw-r-- 1 user user  1412 Dec 26 18:21 algebra.py
-rw-rw-r-- 1 user user 21228 Dec 26 18:21 proof.md
-rw-rw-r-- 1 user user  6144 Dec 26 18:21 results.csv
-rw-rw-r-- 1 user user  1853 Dec 26 18:21 spectrum.py
-rw-rw-r-- 1 user user  2056 Dec 26 18:21 static.cpp

dl/prior1:
total 3
[... 6037 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T23:26:46

````
command:
cd /WORK/PC-9009180; sed -n '100,376p' dl/note/proof.md

description:
Read the proposers' large-d proof
````

### TOOL RESULT  2026-12-26T23:26:46

````
The bracket in $b_c$ reduces to $k^2/(d-1)$ since
$dX/2+(d-1)(1-X)=0$. Hence $b_c/a_c=r_c/(d-1)$. With $\chi=\lambda/[2(1-\epsilon)]$ we have
$$
 \mathcal L Z= Z(X)-\frac{X}{1-\epsilon}Z'(X),\quad
 \Phi[Z]=\chi b w(X)^2\mathcal L Z,\qquad N_h=\chi b^2 w_h^2 .
$$
Thus (4) is exactly
$$
 \begin{aligned}
 D_\epsilon(u)&=(1+b)^2w(X)^4
 \left[(\mathcal L U)^2+\pi^2(\mathcal L G)^2\right],\\
 R_0&=\frac{v_E\lambda}{\pi\sqrt{2(1-\epsilon)}}\int_0^\infty D_\epsilon(u)\,du,\\
 \frac{R_0}{\Delta R}&=\frac{\epsilon^{3/2}}{\pi\sqrt2}
 \frac{\lambda}{(1-\epsilon)^2}\int_0^\infty D_\epsilon(u)\,du .
 \end{aligned} \tag{6}
$$
The last rational prefactor $\lambda/(1-\epsilon)^2$ has no linear term. The delicate region of the integral will be $b=O(\epsilon)$, or $k$ of order $\sqrt d$.

\newpage

# 3. The source-free exterior solution

For fixed $b>0$ and $0<\epsilon\le1/4$ there is a solution $Z$ with $Z(0)=1$ and $(PZ')(0)=0$. Indeed solve
$$
 Z(x)=1+\int_0^x\frac{1}{P(t)}\int_0^t F'(s)Z(s)\,ds\,dt .
$$
The kernel in this iteration has integrated absolute bound $C\int_0^x t^{-\lambda}dt$ near zero, so contraction works locally. Conversely for a bounded solution the flux has a finite limit by integrability of $F'$. A nonzero limit would give divergence since $2\lambda\ge1$. Zero limiting flux implies the same integral representation with an arbitrary constant, by integrability of $t^{-\lambda}$. This proves uniqueness up to normalization, including the borderline $d=4$.

## A positive residual

Let
$$
 S=\tfrac12 w(w_h-w),\qquad H=\alpha+\tfrac12(1-w_h).
$$
Then $F-S=Hw$. The residual has a useful sign:
$$
 \begin{aligned}
 Q&=F'-S'-S^2/P=Hw'-\frac{(w_h-w)^2}{4(1-x)},\\
 \frac{Q}{w'}&=H-\frac{b x^{1-\lambda}(1-x^\lambda)^2}
                   {4\lambda(1+b)^2(1-x)}
 \ \ge\ \alpha+\frac{b}{2(1+b)}
             -\frac{b}{4\lambda(1+b)^2}>0 .
 \end{aligned} \tag{7}
$$
Here $1/2\le\lambda<1$ and $1-x^\lambda\le1-x$.

While $Z>0$, take $r_*=PZ'/Z$, a flux ratio (not a radial coordinate). Then
$$
 r_*'=F'-r_*^2/P,\qquad
 (r_*-S)'=Q-\frac{r_*+S}{P}(r_*-S). \tag{8}
$$
Both ratios $r_*/P$ and $S/P$ are integrable at zero for fixed parameters. The integrating factor in (8) gives $r_*>S\ge0$ throughout the exterior: $Z$ is increasing and cannot have a first zero. Also $r_*\le F$ by the first equation. Besides ruling out radial zeros, these inequalities will control a boundary layer in the matching calculation.

\newpage

# 4. Horizon matching and bounded momentum ranges

Put $t=x-1$ and $m=w^2/w_h^2$. At the horizon (5) reads
$$
 (t m Z')'=-F'Z/w_h^2 .
$$
Its exponents are both zero. Use the analytic solution $G$ with $G(1)=1$, and the solution $K=-G\log|t|+K_a$ with $K_a$ analytic and $K_a(1)=0$. These bases depend analytically on parameters near any point with $0\le\epsilon\le1/4$, $0\le b<\infty$. To see this, integrate the displayed equation twice for $G$ with zero initial flux. This is a contraction on a sufficiently small disk with analytic coefficients since integration of the right side cancels the $1/t$ in the second integration. A second solution is $-G$ times a primitive of $1/(tmG^2)$, with the regular part of the primitive zero at the origin. Continue on either side by ordinary differential equations, in particular to $x_0=1/2$ and $X$.

## No regular exterior resonance

Let $Y>0$ solve $Y'/Y=S/P$ on $[x_0,1]$; the quotient extends at 1. For $V=Z/Y$,
$$
 (PY^2 V')'=QY^2 V .
$$
Normalize $Z(x_0)=1$. The initial flux of $V$ is $Y(x_0)(r_*(x_0)-S(x_0))>0$. It stays positive and increasing. Since $P$ has a simple zero, $Z$ cannot be regular at the horizon. Its coefficient of $K$ is positive. Thus the solution $U=K+\tau G$ exists uniquely, for real $\tau$.

## Uniformity away from the joint origin

For $0<b\le B$ and $\epsilon+b\ge\eta>0$, the gap $r_*(x_0)-S(x_0)$ is bounded below uniformly. Indeed integrate (8). If $b\ge\eta/2$, restrict the integral to $[1/4,1/2]$, where (7) and $w'$ have positive lower bounds and the damping is bounded. Othe
[... 10968 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T23:38:43

````
command:
cd /WORK/PC-9009180; cat out/log.md | head -20; mkdir -p dev out/src out/runs; python3 -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"; nproc; grep -n "46\b" dl/note/results.csv | head -3; head -2 dl/note/results.csv
cat > notes.md <<'E'
# notes (working memory)
Start 23:26 UTC Dec 26. Deadline explore 02:40, end 03:25.
## Reformulation (s = log x)
beta=b e^{-lam s}, E=e^{-lam s}, w=1/(1+beta), g=1-w, kap=e^{-s}-1, p=w^2 kap, (p Z')'=F_s Z, ' = d/ds
Riccati rh=Z'/Z: rh' = -rh^2+(1/(1-x)-2lam g)rh+lam l (c-w)/(1-x), l=b x^{2eps}
sh=a(E-1)/(2kap), a=b/(1+b); y=kap w^2(rh-sh): y'=w^2 E A-(y/(kap w^2)+2sh)y, A=b eps/2+a^2(lam(1+b)/2-eta/4), eta=(E-1)^2/(kap E) in [0,1)
Plan: trapezoid rule in v, u=scale*log(1+e^v): error exp(-2 pi a/h) * integral of |D| on line Im v=a.
 lower bounds: truncated sum is a lower bound automatically. 
 analyticity: cone lemma (y stays in a cone for complex b in a sector). Harnack gives size.
 Solver: exterior Taylor steps in s for rh (start r0 bracket), Frobenius at s=0 radius >= pi, G,K at s_X.
 Tail for d<=45: WKB energy. Large d: corner b<=b1 supersolution r0 - int E0 mu, b>=b1 eps-ball.
E

description:
Check tools and start notes
````

### TOOL RESULT  2026-12-26T23:38:44

````
- 2026-12-26 18:21 UTC. Read the problem entry and the review thread. No solution posted. Not a quick exit.
- 2026-12-26 18:23 UTC. Read the proposers' note in full and the relevant sections of arXiv 2612.31489 (5.1, 5.3, 9.2). Started an own solver, Frobenius series at the horizon plus Taylor steps, templated over double and interval types.
- 2026-12-26 18:27 UTC. Dead ends in the interval solver: the naive Riccati step expands instead of contracting, and fixed steps fail at large momentum. Fixed with a centred form and a step rule.
- 2026-12-26 18:27 UTC. Own double precision gaps: -0.0129127 at d = 45 and +0.0023227 at d = 46. Interval values at the quadrature nodes keep both signs, with quadrature and series remainders not yet enclosed.
- 2026-12-26 18:27 UTC. Tested the large-d remainder, the tail energy and an interval in 1/d. All leave room for explicit constants. Two web searches found no other work on the comparison.
- 2026-12-26 18:27 UTC. Decision: attempt.
- 2026-12-26 18:35 UTC. Prior-work search done (papers, citing papers, public issues, theses, GitHub, Zenodo, personal pages). No public proof of the sign pattern was found. Closest is the proposers' note, which proves eventual dominance without a cutoff. Weak spots: loose Zenodo matching, three GitHub repository searches without a usable reply, no thesis chapter opened.
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1
1
19:21,46.27719129476485,45.831665017001676,45.8325755494647,-0.4446157453001476,-0.20176096236763907,0.034905807166111885
37:39,119.26435316869484,119.15537105968343,119.15631320412574,-0.1080399645691017,-0.035329572552455946,0.01382814703446672
39:41,128.6869793870145,128.61044966622717,128.61139357852193,-0.07558580849257623,-0.024081831456122194,0.012832283102446246
d,sound,raw32,static,gap,scaled,half_share
4,3.2237097954706253,2.387786614121677,2.388350032741094,-0.8353597627295315,-1.0365198057259724,0.43778868957713135
````

### TOOL CALL Bash  2026-12-26T23:39:02

````
command:
cd /WORK/PC-9009180; cat > dev/fl.py <<'E'
import numpy as np
# float / complex prototype. arrays over points. eps,b arrays (complex b allowed)
def qcoef(s0,N):
    q=np.zeros(N,dtype=complex); q[0]=1/(1-np.exp(s0))
    for n in range(N-1): q[n+1]=(np.dot(q[:n+1],q[n::-1])-q[n])/(n+1)
    return q
def conv(a,b,n): return np.einsum('ij,ij->i',a[:,:n+1],b[:,n::-1])
def wcoef(lam,b,s0,N):
    w=np.zeros((len(b),N),dtype=complex); w[:,0]=1/(1+b*np.exp(-lam*s0))
    for n in range(N-1): w[:,n+1]=lam*(w[:,n]-conv(w,w,n))/(n+1)
    return w
def step(eps,b,s0,H,rh,N=40):
    lam=1-2*eps;c=(1-eps)/(2*lam)
    w=wcoef(lam,b,s0,N);q=qcoef(s0,N)[None,:].repeat(len(b),0)
    l=np.zeros_like(w);l[:,0]=b*np.exp(2*eps*s0)
    for n in range(N-1): l[:,n+1]=l[:,n]*2*eps/(n+1)
    cw=-w.copy();cw[:,0]+=c
    t=np.stack([conv(cw,q,n) for n in range(N)],1)
    a0=lam[:,None]*np.stack([conv(t,l,n) for n in range(N)],1)
    a1=q-2*lam[:,None]*(-w);a1[:,0]-=2*lam
    z=np.zeros((len(b),N+2),dtype=complex);z[:,0]=1;z[:,1]=rh
    dz=np.zeros_like(z);dz[:,0]=rh
    for n in range(N):
        z[:,n+2]=(conv(a1,dz,n)+conv(a0,z,n))/((n+2)*(n+1)); dz[:,n+1]=(n+2)*z[:,n+2]
    pw=H**np.arange(N+2)
    return (dz[:,:N+1]@pw[:N+1])/(z@pw)
def frob(eps,b,N=70):
    lam=1-2*eps;c=(1-eps)/(2*lam)
    w=wcoef(lam,b,0.0,N)
    # 1/(1-x) = -1/s + qt(s);  qt'=? use s/(1-e^s): coefficients by division
    import math
    f=np.array([1/math.factorial(k+1) for k in range(N+1)]) # (e^s-1)/s
    r=np.zeros(N+1);r[0]=1
    for n in range(1,N+1): r[n]=-np.dot(f[1:n+1],r[n-1::-1])
    # 1/(1-x)=-r(s)/s ; p'/p=-1/(1-x)+2lam g = 1/s + at
    M=len(b)
    at=np.repeat(r[None,1:],M,0).astype(complex)-2*lam[:,None]*w; at[:,0]+=2*lam
    l=np.zeros_like(w);l[:,0]=b
    for n in range(N-1): l[:,n+1]=l[:,n]*2*eps/(n+1)
    cw=-w.copy();cw[:,0]+=c
    R=np.repeat(r[None,:N],M,0).astype(complex)
    t=np.stack([conv(cw,R,n) for n in range(N)],1)
    nu=-lam[:,None]*np.stack([conv(t,l,n) for n in range(N)],1) # s*lam*l*(c-w)/(1-x)
    G=np.zeros((M,N+1),dtype=complex);A=np.zeros_like(G);G[:,0]=1
    dG=np.zeros_like(G);dA=np.zeros_like(G) # s*Z' coefs n*g_n
    for n in range(1,N+1):
        G[:,n]=(-conv(at,dG,n-1)+conv(nu,G,n-1))/n**2; dG[:,n]=n*G[:,n]
        A[:,n]=(-conv(at,dA,n-1)+conv(nu,A,n-1)+2*n*G[:,n]+conv(at,G,n-1))/n**2; dA[:,n]=n*A[:,n]
    def ev(s):
        s=np.broadcast_to(np.asarray(s,float),(M,));pw=s[:,None]**np.arange(N+1)
        g=(G*pw).sum(1);gp=(dG*pw).sum(1)/s;a=(A*pw).sum(1);ap=(dA*pw).sum(1)/s
        L=np.log(abs(s)); return g,gp,a-g*L,ap-gp*L-g/s
    return ev
def D(eps,b,N=40,NF=70,full=False,s0=None):
    b=np.asarray(b,dtype=complex);eps=np.broadcast_to(np.asarray(eps,float),b.shape)
    lam=1-2*eps;c=(1-eps)/(2*lam)
    grid=[-1.1,-1.7,-2.6,-3.8,-5.0,-6.2,-7.4,-8.6,-9.8,-11,-12.2,-13.4,-14.6,-15.8,-17,-18.2]
    if s0: 
        while grid[-1]>s0: grid.append(grid[-1]-1.2)
    grid=grid[::-1];s=grid[0];x=np.exp(s);w=1/(1+b*np.exp(-lam*s));g=1-w
    Fl=c*w-w*w/2; r0=np.where(abs(b)<1,Fl-x*g/4,Fl); rh=r0/(w*w*(np.exp(-s)-1))
    for s,s1 in zip(grid[:-1],grid[1:]): rh=step(eps,b,s,s1-s,rh,N)
    ev=frob(eps,b,NF);g,gp,k,kp=ev(-1.1)
    tau=(kp-rh*k)/(rh*g-gp)
    X=1+1/lam;sX=np.log(X);g,gp,k,kp=ev(sX)
    LG=g-gp/(1-eps);LK=k-kp/(1-eps);LU=LK+tau*LG
    wX=1/(1+b*np.exp(-lam*sX))
    DD=(1+b)**2*wX**4*(LU**2+np.pi**2*LG**2)
    return (DD,tau,LG,LK,rh) if full else DD
def gap(d,h=0.2,sc=1.0,vmin=-14,U=30):
    eps=1/d;lam=1-2*eps
    v=np.arange(vmin,40,h);u=sc*np.log1p(np.exp(v));v=v[u<U];u=u[u<U]
    du=sc/(1+np.exp(-v))
    val=D(eps,u*u,NF=100).real
    return h*(val*du).sum(),val,u
def ratio(d,I): 
    e=1/d;return e**1.5/(np.pi*2**.5)*(1-2*e)/(1-e)**2*I
if __name__=='__main__':
    import time
    for d in (4,10,45,46,1000):
        for h in (0.4,0.2,0.1):
            t=time.time();I,val,u=gap(d,h,U=16);
            X=1+1/(1-2/d);vE=X**(1/d-1)/np.sqrt(1-2/d);DR=vE*(d-1)**1.5
            tail=17.77/2/16**2
            print(d,h,len(u),ratio(d,I)*DR,(ratio(d,I)-1)*DR,(ratio(d,I+tail)-1)*DR,'%.2fs'%(time.time()-t))
E
python3 -I dev/fl.py

description:
Prototype floating solver with trapezoid rule and compare gaps
````

### TOOL RESULT  2026-12-26T23:39:03

````
4 0.4 75 2.3860372397411367 -0.8376725557294885 -0.8348744377264388 0.03s
4 0.2 150 2.386065696589478 -0.8376440988811472 -0.8348459808780975 0.04s
4 0.1 300 2.386079786872839 -0.8376300085977862 -0.8348318905947364 0.08s
10 0.4 75 13.840882890868178 -0.7088327095977385 -0.7052828427057962 0.03s
10 0.2 150 13.840922726309843 -0.7087928741560733 -0.705243007264131 0.04s
10 0.1 300 13.840942380568782 -0.708773219897134 -0.7052233530051901 0.08s
45 0.4 75 148.21676876567983 -0.017376761726606394 -0.013542712396807209 0.03s
45 0.2 150 148.2167529443793 -0.017392583027146875 -0.013558533697347691 0.04s
45 0.1 300 148.2167430576631 -0.017402469743343064 -0.013568420413543877 0.08s
46 0.4 75 153.26100320072945 -0.0021710459704796393 0.0016646055675072643 0.03s
46 0.2 150 153.26098444320243 -0.002189803497492144 0.0016458480404947598 0.04s
46 0.1 300 153.26097300555543 -0.0022012411444772193 0.0016344103935096845 0.08s
1000 0.4 75 15803.26155468446 4.629521413903775 4.633424172103602 0.03s
1000 0.2 150 15803.227984375166 4.595951104610061 4.599853862813396 0.04s
1000 0.1 300 15803.210277963464 4.578244692907251 4.582147451107078 0.08s
````

### TOOL CALL Bash  2026-12-26T23:39:15

````
command:
cd /WORK/PC-9009180; cat > dev/t1.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
from fl import *
for d in (4,45,46,1000):
    r=[]
    for h in (1.2,1.0,.8,.6,.5,.4,.3,.2,.1):
        I,val,u=gap(d,h,vmin=-24,U=18); r.append(I)
    # note cut at U differs by h; use smooth compare: add tail estimate val*u^3/(2u^2)
        r[-1]+=val[-1]*u[-1]/2-h*val[-1]*0.5
    print(d,['%.2e'%(x/r[-1]-1) for x in r], ratio(d,r[-1])-1)
# complex line sizes
for d in (4,46,1000,10**5):
    eps=1/d
    for a in (.25,.5,.75,1.0,1.25):
        h=.1;v=np.arange(-20,17,h)+1j*a;u=np.log1p(np.exp(v));du=1/(1+np.exp(-v));k=u.real<16
        D1=D(eps,(u*u)[k],NF=100);D0=D(eps,(abs(u)**2)[k],NF=100)
        N=h*abs(D1*du[k]).sum();I=h*(D0*abs(du[k])).real.sum()
        print(d,a,'N/I=%.3g'%(N/I),'max ratio %.3g'%max(abs(D1)/D0.real))
E
python3 -I dev/t1.py dev

description:
Test trapezoid convergence and complex line growth
````

### TOOL RESULT  2026-12-26T23:39:21

````
4 ['6.65e-05', '4.87e-07', '-1.25e-06', '-5.10e-07', '-3.43e-07', '-2.12e-07', '-1.13e-07', '-4.24e-08', '0.00e+00'] -0.2591301212029853
45 ['-3.14e-03', '-2.89e-05', '3.89e-05', '1.49e-07', '-1.56e-08', '-3.87e-09', '-1.92e-09', '-4.40e-10', '0.00e+00'] -8.711272330763631e-05
46 ['-3.18e-03', '1.88e-05', '3.52e-05', '2.64e-07', '-2.03e-08', '-3.74e-09', '-1.96e-09', '-5.43e-10', '0.00e+00'] 1.5152286093389478e-05
1000 ['1.73e-03', '-5.37e-04', '9.01e-05', '-2.01e-06', '-9.59e-08', '9.60e-10', '8.17e-11', '4.52e-11', '0.00e+00'] 0.0003125002852930603
4 0.25 N/I=1.01 max ratio 1.03
4 0.5 N/I=1.06 max ratio 1.12
4 0.75 N/I=1.15 max ratio 1.31
4 1.0 N/I=1.3 max ratio 1.68
4 1.25 N/I=1.56 max ratio 2.46
46 0.25 N/I=1.03 max ratio 1.05
46 0.5 N/I=1.11 max ratio 1.23
46 0.75 N/I=1.28 max ratio 1.63
46 1.0 N/I=1.62 max ratio 2.62
46 1.25 N/I=2.4 max ratio 5.78
1000 0.25 N/I=1.03 max ratio 1.06
1000 0.5 N/I=1.13 max ratio 1.28
1000 0.75 N/I=1.35 max ratio 1.81
1000 1.0 N/I=1.8 max ratio 3.23
1000 1.25 N/I=2.98 max ratio 8.87
100000 0.25 N/I=1.03 max ratio 1.06
100000 0.5 N/I=1.14 max ratio 1.3
100000 0.75 N/I=1.36 max ratio 1.86
100000 1.0 N/I=1.85 max ratio 3.4
100000 1.25 N/I=3.16 max ratio 10.1
````

### TOOL CALL Bash  2026-12-26T23:41:33

````
command:
cd /WORK/PC-9009180; cat >> notes.md <<'E'
## KEY FIND (00:1x UTC): linear-b form (cf. glueball eq. Brower-Mathur-Tan, r^d-form)
(kap y')' = [n0 b E - v x/(1-x/X)^2] y, n0=(1-eps)/2, v=2(X-1)/X^2, exponents -1,2 at x=X.
y=y0 f, y0 = b=0 solution (1+al x)/(1-x/X): (kap y0^2 f')' = n0 b E y0^2 f. Weyl/Stieltjes in b. D ~ |f_+(X)|^2 * factor (TO CHECK)
Float prototype dev/fl.py: trapezoid h=.4 already 1e-8 accurate; N/I ratios on Im v=a tiny.
E
cat > dev/sy.py <<'E'
import sympy as sp
x,X,al=sp.symbols('x X alpha');v=2*(X-1)/X**2
y=(1+al*x)/(1-x/X)
D=lambda f:x*sp.diff(f,x)
r=sp.factor(sp.simplify(D((1/x-1)*D(y))+v*x/(1-x/X)**2*y))
print(r); print(sp.solve(sp.Poly(sp.numer(sp.together(r)),x).coeffs(),al))
E
python3 -I dev/sy.py

description:
Record key idea and find zero mode symbolically
````

### TOOL RESULT  2026-12-26T23:41:33

````
-X*x*(X*alpha - 2*alpha - 1)/(-X + x)**2
{alpha: 1/(X - 2)}
````

### TOOL CALL Bash  2026-12-26T23:42:02

````
command:
cd /WORK/PC-9009180; cat > dev/t2.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
from fl import D
import mpmath as mp
mp.mp.dps=20
def Df(eps,b):
    eps=mp.mpf(eps);b=mp.mpf(b);lam=1-2*eps;mu=2*eps/lam;X=2+mu;n0=(1-eps)/2
    P=lambda x:(1-x)*(x+mu)**2/(x*(X-x)**2); W=lambda x:n0*x**(-lam)*(x+mu)**2/(X-x)**2
    # (P x f_x) x-derivative *x = b W f ; start f~x
    def rhs(x,Y): return [Y[1]/(P(x)*x), b*W(x)*Y[0]/x]
    from scipy.integrate import solve_ivp
    import numpy as np
    fl=lambda x,Y:[float(t) for t in rhs(mp.mpf(x),[mp.mpf(q) for q in Y])]
    x0=1e-9; s=solve_ivp(fl,(x0,0.7),[x0,float(P(mp.mpf(x0)))*x0],method='LSODA',rtol=1e-11,atol=1e-30)
    f,ph=s.y[:,-1]
    # Frobenius in t=x-1 numerically via mp.taylor of coefficients
    N=60
    # (x P f')' = bW/x f ; xP = t*pp, pp=-(x+mu)^2/(X-x)^2
    pp=[c for c in mp.taylor(lambda t:-(1+t+mu)**2/(X-1-t)**2,0,N)]
    q=[b*c for c in mp.taylor(lambda t:n0*(1+t)**(-lam-1)*(1+t+mu)**2/(X-1-t)**2,0,N)]
    g=[mp.mpf(1)];a=[mp.mpf(0)]
    # t^2 pp g'' ... flux phi_n+1 = conv(q,g)_n/(n+1)
    def nxt(z,extra):
        n=len(z)-1
        rhsv=(mp.fsum(q[k]*z[n-k] for k in range(n+1))+extra)/(n+1)
        # flux coefficient of t^{n+1}: sum pp_k (n+1-k) z_{n+1-k} = rhsv - (extra parts)
        return rhsv,n
    for n in range(N-1):
        r,_=nxt(g,0); s_=mp.fsum(pp[k]*(n+1-k)*g[n+1-k] for k in range(1,n+2)); g.append((r-s_)/(pp[0]*(n+1)))
    for n in range(N-1):
        # K=-G log t + A: L[-G log t] = -(pp G)' - pp G'
        ex=mp.fsum(pp[k]*g[n+1-k] for k in range(n+2))*(n+1)+mp.fsum(pp[k]*(n+1-k)*g[n+1-k] for k in range(n+2))
        r,_=nxt(a,ex); s_=mp.fsum(pp[k]*(n+1-k)*a[n+1-k] for k in range(1,n+2)); a.append((r-s_)/(pp[0]*(n+1)))
    ev=lambda z,t:mp.polyval(z[::-1],t); 
    t=mp.mpf('-0.3');xx=1+t;G=ev(g,t);A=ev(a,t);Gp=mp.diff(lambda t:ev(g,t),t);Ap=mp.diff(lambda t:ev(a,t),t)
    K=A-G*mp.log(-t);Kp=Ap-Gp*mp.log(-t)-G/t; r=ph/f/(P(xx)*xx)
    tau=(Kp-r*K)/(r*G-Gp)
    # f at X: P has double pole, exps 0,3 so f(X) finite; continue by ODE from t=.3 to X-1e-4
    t=mp.mpf('0.3');out=[]
    for z in ('G','K'):
        if z=='G': Y=[ev(g,t),mp.diff(lambda t:ev(g,t),t)]
        else: Y=[ev(a,t)-ev(g,t)*mp.log(t), mp.diff(lambda t:ev(a,t)-ev(g,t)*mp.log(t),t)]
        Y=[float(Y[0]),float(Y[1]*P(1+t)*(1+t))]
        s=solve_ivp(fl,(1.3,float(X)-1e-4),Y,method='LSODA',rtol=1e-11,atol=1e-12); out.append(s.y[0,-1])
    G,K=out;return tau,(K+tau*G)**2+mp.pi**2*G**2
for e in (.25,.1,1/46,.001):
    for b in (1e-3,.01,.1,1,9):
        d=D(e,[b],s0=-24)[0].real;tau,q=Df(e,b);print(e,b,d,mp.nstr(q,12),mp.nstr(d/q,12))
E
python3 -I dev/t2.py dev

description:
Compare D with linear-spectral form numerically
````

### TOOL RESULT  2026-12-26T23:42:06

````
0.25 0.001 37.94882918623128 37.9488291933 0.999999999814
0.25 0.01 37.2100383469133 37.2100383526 0.999999999847
0.25 0.1 30.887223214355345 30.8872232202 0.999999999812
0.25 1 8.917856006846447 8.91785601033 0.99999999961
0.25 9 0.5112379094551189 0.511237911124 0.999999996737
0.1 0.001 323.3826329839362 323.382633006 0.999999999933
0.1 0.01 302.12305012821264 302.123050151 0.999999999926
0.1 0.1 170.9312346146223 170.931234645 0.99999999982
0.1 1 16.62454656826919 16.6245465828 0.999999999127
0.1 9 0.627239873457689 0.627239878179 0.999999992473
0.021739130434782608 0.001 7761.395622292724 7761.39562228 1.0
0.021739130434782608 0.01 5475.398638130485 5475.39863952 0.999999999745
0.021739130434782608 0.1 836.5277499522903 836.527750159 0.999999999752
0.021739130434782608 1 22.46598931482777 22.4659893409 0.999999998838
0.021739130434782608 9 0.6789991631316142 0.678999170159 0.999999989651
0.001 0.001 1777815.0605902825 1777815.06149 0.999999999497
0.001 0.01 112022.00203996056 112022.002118 0.999999999307
0.001 0.1 1642.5680240222148 1642.56802447 0.999999999727
0.001 1 24.26555954633546 24.2655595769 0.999999998738
0.001 9 0.6918670244276325 0.691867032156 0.999999988829
````

### TOOL CALL Bash  2026-12-26T23:43:24

````
command:
cd /WORK/PC-9009180; cat >> notes.md <<'E'
## EXACT: D(eps,b) = f_U(X)^2+pi^2 f_G(X)^2, factor exactly 1 (numerically to 1e-9, need map proof)
mu=2eps/lam, X=2+mu, p=(1-x)(x+mu)^2/(X-x)^2, q=n0 x^(-lam-1)(x+mu)^2/(X-x)^2, (p f_x)_x = b q f, f~x at 0, U+G log|1-x| analytic.
eps=0: D_0=16 pi [Gam(nu/2+1)/Gam((nu+1)/2)]^2/b^2, b=2nu(nu+1).
Guess map: f=(1+b)[a Z+2 kap w^2 Z_s], a=w^2+w g (X-x)/(X-1)?
E
cat > dev/map.py <<'E'
import sympy as sp
x,mu,B,k0=sp.symbols('x mu beta k0',positive=True)  # B = b E
lam=1/(1+mu);X=2+mu;eps=(1-lam)/2;c=(1-eps)/(2*lam);n0=(1-eps)/2
d=lambda F:x*sp.diff(F,x)-lam*B*sp.diff(F,B)
w=1/(1+B);g=1-w;kap=1/x-1
a1=1/(1-x)-2*lam*g; a0=sp.simplify(lam*B*(c-w)/kap)
P=kap*(x+mu)**2/(X-x)**2; bW=n0*B*(x+mu)**2/(X-x)**2
u=sp.Symbol('u')
A=w**2+w*g*u; Bc=2*kap*w**2
# unknown a: from E: f=A Z+Bc Z'; flux C,D
def test(A,Bc):
    C=P*(d(A)+Bc*a0);D=P*(A+d(Bc)+Bc*a1)
    return sp.factor(sp.together(d(C)+D*a0-bW*A)),sp.factor(sp.together(C+d(D)+D*a1-bW*Bc))
print(test(w**2+w*g*(X-x)/(X-1),Bc))
# general: A=w^2(k0(x)+k1(x) B)
k0=sp.Function('k0')(x);k1=sp.Function('k1')(x)
r=test(w**2*(k0+k1*B),Bc)
n=sp.numer(sp.together(r[1]));pl=sp.Poly(sp.expand(n),B)
for cc in pl.all_coeffs(): print(sp.factor(cc))
E
python3 -I dev/map.py

description:
Search the exact map between the two formulations
````

### TOOL RESULT  2026-12-26T23:43:26

````
(beta*(mu + x)*(beta**2*mu**5 + 2*beta**2*mu**4*x**2 - beta**2*mu**4*x + 7*beta**2*mu**4 - 8*beta**2*mu**3*x**3 + 21*beta**2*mu**3*x**2 - 7*beta**2*mu**3*x + 16*beta**2*mu**3 + 2*beta**2*mu**2*x**4 - 39*beta**2*mu**2*x**3 + 71*beta**2*mu**2*x**2 - 18*beta**2*mu**2*x + 12*beta**2*mu**2 + 10*beta**2*mu*x**4 - 73*beta**2*mu*x**3 + 108*beta**2*mu*x**2 - 28*beta**2*mu*x + 10*beta**2*x**4 - 50*beta**2*x**3 + 68*beta**2*x**2 - 24*beta**2*x + 2*beta*mu**5 + 4*beta*mu**4*x**2 - 4*beta*mu**4*x + 12*beta*mu**4 - 16*beta*mu**3*x**3 + 36*beta*mu**3*x**2 - 26*beta*mu**3*x + 34*beta*mu**3 + 4*beta*mu**2*x**4 - 60*beta*mu**2*x**3 + 102*beta*mu**2*x**2 - 70*beta*mu**2*x + 56*beta*mu**2 + 10*beta*mu*x**4 - 70*beta*mu*x**3 + 94*beta*mu*x**2 - 56*beta*mu*x + 40*beta*mu - 2*beta*x**4 + 6*beta*x**3 - 24*beta*x**2 + 24*beta*x + mu**5 + 2*mu**4*x**2 - 3*mu**4*x + 5*mu**4 - 8*mu**3*x**3 + 15*mu**3*x**2 - 7*mu**3*x + 6*mu**3 + 2*mu**2*x**4 - 21*mu**2*x**3 + 19*mu**2*x**2 + 8*mu**2*x - 4*mu**2 - 9*mu*x**3 - 2*mu*x**2 + 20*mu*x - 8*mu - 4*x**3 + 4*x**2)/(2*x*(beta + 1)**4*(mu + 1)**3*(-mu + x - 2)**3), 2*(mu + x)*(x - 1)*(beta**2*mu**3*x - 2*beta**2*mu**2*x**2 + 5*beta**2*mu**2*x + beta**2*mu*x**3 - 6*beta**2*mu*x**2 + 8*beta**2*mu*x + beta**2*x**3 - 4*beta**2*x**2 + 4*beta**2*x + 3*beta*mu**3*x - beta*mu**3 - 2*beta*mu**2*x**2 + 12*beta*mu**2*x - 4*beta*mu**2 + beta*mu*x**3 - 5*beta*mu*x**2 + 14*beta*mu*x - 4*beta*mu + 2*beta*x + 2*mu**3*x + 6*mu**2*x + 6*mu*x + 2*x)/(x*(beta + 1)**3*(mu + 1)**2*(-mu + x - 2)**3))
-2*x*(mu + 1)*(mu + x)*(x - 1)*(-mu**2*Derivative(k1(x), x) - 2*mu*k1(x) - 2*mu*Derivative(k1(x), x) + x**2*Derivative(k1(x), x) - 2*x*Derivative(k1(x), x) - 2*k1(x))
-2*(mu + x)*(x - 1)*(-mu**3*x*Derivative(k0(x), x) - mu**3*x*Derivative(k1(x), x) - 2*mu**2*x*k0(x) - 2*mu**2*x*k1(x) - 3*mu**2*x*Derivative(k0(x), x) - 3*mu**2*x*Derivative(k1(x), x) - mu**2*k0(x) + mu**2*k1(x) + mu**2 + mu*x**3*Derivative(k0(x), x) + mu*x**3*Derivative(k1(x), x) - 2*mu*x**2*Derivative(k0(x), x) - 2*mu*x**2*Derivative(k1(x), x) - 4*mu*x*k0(x) - 4*mu*x*k1(x) - 2*mu*x*Derivative(k0(x), x) - 2*mu*x*Derivative(k1(x), x) - 2*mu*k0(x) + 2*mu*k1(x) + 2*mu + x**3*Derivative(k0(x), x) + x**3*Derivative(k1(x), x) + x**2*k0(x) - x**2*k1(x) - 2*x**2*Derivative(k0(x), x) - 2*x**2*Derivative(k1(x), x) - x**2 - 4*x*k0(x) + 2*x)
-2*x*(mu + 1)*(mu + x)*(x - 1)*(-mu**2*Derivative(k0(x), x) - 2*mu*k0(x) - 2*mu*Derivative(k0(x), x) + x**2*Derivative(k0(x), x) - 2*x*Derivative(k0(x), x) - 2*k0(x))
````

### TOOL CALL Bash  2026-12-26T23:43:36

````
command:
cd /WORK/PC-9009180; cat >> dev/map.py <<'E'
print('----')
c0,c1=sp.symbols('c0 c1')
for (m,) in ((1,),):
    pl2=[sp.factor(cc.subs({k0:c0*(X-x)/(x+mu),k1:c1*(X-x)/(x+mu)}).doit()) for cc in pl.all_coeffs()]
    print(pl2)
# general m0,m1
m0=sp.Function('m0')(x);m1=sp.Function('m1')(x)
r=test(w**2*(k0+k1*B),kap*w**2*(m0+m1*B))
for e in r:
    pl=sp.Poly(sp.expand(sp.numer(sp.together(e))),B)
    print(len(pl.all_coeffs()));print(sp.factor(pl.all_coeffs()[0]));print(sp.factor(pl.all_coeffs()[-1]))
E
python3 -I dev/map.py | sed -n '/----/,$p' | cut -c1-900

description:
Solve the general map ansatz
````

### TOOL RESULT  2026-12-26T23:43:44

````
----
[0, 2*(mu + x)*(x - 1)*(-mu + x - 2)*(-c0*mu + c0*x - 2*c0 + c1*mu - c1*x + 2*c1 + mu + x), 0]
5
-(mu + 2)*(mu + x)*(-2*mu**3*x**2*Derivative(m1(x), x) + 2*mu**3*x*Derivative(m1(x), x) - mu**3*m1(x) - 4*mu**2*x**2*m1(x) - 6*mu**2*x**2*Derivative(m1(x), x) + 5*mu**2*x*m1(x) + 6*mu**2*x*Derivative(m1(x), x) - 4*mu**2*m1(x) + 2*mu*x**4*Derivative(m1(x), x) - 6*mu*x**3*Derivative(m1(x), x) - 7*mu*x**2*m1(x) + 8*mu*x*m1(x) + 4*mu*x*Derivative(m1(x), x) - 4*mu*m1(x) + 2*x**4*Derivative(m1(x), x) - x**3*m1(x) - 6*x**3*Derivative(m1(x), x) + 4*x**2*Derivative(m1(x), x))
-4*x**2*(mu + 1)**2*(mu + x)*(-mu**2*x*Derivative(k0(x), (x, 2)) - mu**2*Derivative(k0(x), x) + mu**2*Derivative(k0(x), (x, 2)) - 4*mu*x*Derivative(k0(x), x) - 2*mu*x*Derivative(k0(x), (x, 2)) + 2*mu*Derivative(k0(x), x) + 2*mu*Derivative(k0(x), (x, 2)) + x**3*Derivative(k0(x), (x, 2)) + x**2*Derivative(k0(x), x) - 3*x**2*Derivative(k0(x), (x, 2)) - 6*x*Derivative(k0(x), x) + 2*x*Derivative(k0(x), (x, 2)) + 4*Derivative(k0(x), x))
3
(mu + x)*(x - 1)*(-mu**4*x**3*Derivative(m1(x), (x, 2)) + 2*mu**4*x**2*Derivative(k1(x), x) - mu**4*x**2*Derivative(m1(x), x) + mu**4*x**2*Derivative(m1(x), (x, 2)) - 4*mu**3*x**3*Derivative(m1(x), x) - 4*mu**3*x**3*Derivative(m1(x), (x, 2)) + 4*mu**3*x**2*k1(x) + 8*mu**3*x**2*Derivative(k1(x), x) + 2*mu**3*x**2*Derivative(m1(x), x) + 4*mu**3*x**2*Derivative(m1(x), (x, 2)) - mu**3*x*m1(x) - 2*mu**3*x*Derivative(m1(x), x) + mu**3*m1(x) + mu**2*x**5*Derivative(m1(x), (x, 2)) - 2*mu**2*x**4*Derivative(k1(x), x) + mu**2*x**4*Derivative(m1(x), x) - 3*mu**2*x**4*Derivative(m1(x), (x, 2)) + 4*mu**2*x**3*Derivative(k1(x), x) - 14*mu**2*x**3*Derivative(m1(x), x) - 3*mu**2*x**3*Derivative(m1(x), (x, 2)) + 12*mu**2*x**2*k1(x) + 4*mu**2*x**2*m1(x) + 10*mu**2*x**2*Derivative(k1(x), x) + 13*mu**2*x**2*Derivative(m1(x), x) + 5*mu**2*x**2*Derivative(m1(x), (x, 2)) - 8*mu**2*x*m1(x) - 6*mu**2*x*Derivativ
x**2*(mu + 1)**2*(mu + x)*(x - 1)*(-mu**2*x*Derivative(m0(x), (x, 2)) + 2*mu**2*Derivative(k0(x), x) - mu**2*Derivative(m0(x), x) + mu**2*Derivative(m0(x), (x, 2)) - 4*mu*x*Derivative(m0(x), x) - 2*mu*x*Derivative(m0(x), (x, 2)) + 4*mu*k0(x) + 4*mu*Derivative(k0(x), x) + 2*mu*Derivative(m0(x), x) + 2*mu*Derivative(m0(x), (x, 2)) + x**3*Derivative(m0(x), (x, 2)) - 2*x**2*Derivative(k0(x), x) + x**2*Derivative(m0(x), x) - 3*x**2*Derivative(m0(x), (x, 2)) + 4*x*Derivative(k0(x), x) - 6*x*Derivative(m0(x), x) + 2*x*Derivative(m0(x), (x, 2)) + 4*k0(x) + 4*Derivative(m0(x), x))
````

### TOOL CALL Bash  2026-12-26T23:44:02

````
command:
cd /WORK/PC-9009180; cat > dev/t3.py <<'E'
import mpmath as mp
mp.mp.dps=30
def ser(pp,q,N=90):
    # (t pp f')' = q f ; log solution K=-G log|t|+A
    g=[mp.mpf(1)];a=[mp.mpf(0)]
    for n in range(N-1):
        r=mp.fsum(q[k]*g[n-k] for k in range(n+1))/(n+1); s=mp.fsum(pp[k]*(n+1-k)*g[n+1-k] for k in range(1,n+2)); g.append((r-s)/(pp[0]*(n+1)))
    for n in range(N-1):
        ex=mp.fsum(pp[k]*g[n+1-k] for k in range(n+2))*(n+1)+mp.fsum(pp[k]*(n+1-k)*g[n+1-k] for k in range(n+2))
        r=(mp.fsum(q[k]*a[n-k] for k in range(n+1))+ex)/(n+1); s=mp.fsum(pp[k]*(n+1-k)*a[n+1-k] for k in range(1,n+2)); a.append((r-s)/(pp[0]*(n+1)))
    return g,a
def evl(ga,t):
    g,a=ga;G=mp.polyval(g[::-1],t);Gp=mp.polyval([n*g[n] for n in range(len(g)-1,0,-1)],t);A=mp.polyval(a[::-1],t);Ap=mp.polyval([n*a[n] for n in range(len(a)-1,0,-1)],t)
    L=mp.log(abs(t));return G,Gp,A-G*L,Ap-Gp*L-G/t
def ext(P,Q,x1,x0,y0,n=60):
    # taylor-free: use mp.odefun
    f=mp.odefun(lambda x,Y:[Y[1]/P(x),Q(x)*Y[0]],x0,y0,tol=mp.mpf(10)**-22);return f(x1)
def pair(eps,b,xs):
    eps=mp.mpf(eps);b=mp.mpf(b);lam=1-2*eps;mu=2*eps/lam;X=2+mu;n0=(1-eps)/2;c=(1-eps)/(2*lam);N=90
    wf=lambda x:x**lam/(x**lam+b)
    pf=lambda x:-(x+mu)**2/(X-x)**2; qf=lambda x:b*n0*x**(-lam-1)*(x+mu)**2/(X-x)**2
    pz=lambda x:-wf(x)**2*(1+b)**2; qz=lambda x:(1+b)**2*mp.diff(lambda y:c*wf(y)-wf(y)**2/2,x)
    qz=lambda x:(1+b)**2*lam*wf(x)*(1-wf(x))*(c-wf(x))/x
    T=lambda F:mp.taylor(lambda t:F(1+t),0,N,method='quad',radius=mp.mpf('0.45')) if 0 else mp.taylor(lambda t:F(1+t),0,N)
    mp.mp.dps=60
    sf=ser(T(pf),T(qf));sz=ser(T(pz),T(qz))
    mp.mp.dps=30
    x0=mp.mpf('1e-7');xm=mp.mpf('0.65')
    # exterior start: f~x ; Z: use F bracket r=F
    yf=ext(lambda x:(x-1)*pf(x),qf,xm,x0,[x0,(1-x0)*mu**2/X**2*1])
    F=(c*wf(x0)-wf(x0)**2/2)*(1+b)**2
    yz=ext(lambda x:(x-1)*pz(x),qz,xm,x0,[mp.mpf(1),F])
    out=[]
    taus=[]
    for ga,y,PP in ((sf,yf,pf),(sz,yz,pz)):
        G,Gp,K,Kp=evl(ga,xm-1);r=y[1]/y[0]/((xm-1)*PP(xm));taus.append((Kp-r*K)/(r*G-Gp))
    for x in xs:
        G,Gp,K,Kp=evl(sf,x-1);g,gp,k,kp=evl(sz,x-1)
        U=K+taus[0]*G;u=k+taus[1]*g;up=kp+taus[1]*gp
        # G=A g+B x gp ; U=A u+B x up
        S=mp.matrix([[g,x*gp],[u,x*up]]);sol=mp.lu_solve(S,mp.matrix([G,U]))
        be=b*x**(-lam);out.append((x,be,sol[0]*(1+be)**2/(1+b),sol[1]*(1+be)**2/(1+b)/(1/x-1),taus[0]-taus[1]))
    return out
if __name__=='__main__':
    xs=[mp.mpf('0.75'),mp.mpf('1.3')]
    for e in ('0.25','0.05'):
        for b in ('0.3','1','2','3'):
            for o in pair(e,b,xs): print(e,b,*[mp.nstr(v,11) for v in o])
E
time python3 -I dev/t3.py

description:
Numerically extract the map coefficients
````

### TOOL RESULT  2026-12-26T23:45:43

````
0.25 0.3 0.75 0.34641016151 1.4453844932 -0.57142807826 3.6643346829e-7
0.25 0.3 1.3 0.26311740579 1.194478083 0.52173959477 3.6643346829e-7
0.25 1 0.75 1.1547005384 2.4846149851 -0.57142840665 7.0785924464e-8
0.25 1 1.3 0.87705801931 1.6482602717 0.52173925576 7.0785924464e-8
0.25 2 0.75 2.3094010768 3.9692299626 -0.57142852297 1.1457069312e-8
0.25 2 1.3 1.7541160386 2.2965205478 0.52173915608 1.1457069312e-8
0.25 3 0.75 3.4641016151 5.4538449379 -0.57142855405 2.5384436966e-9
0.25 3 1.3 2.6311740579 2.9447808243 0.5217391367 2.5384436966e-9
0.05 0.3 0.75 0.38865666315 1.6143282631 -1.161289795 3.9272869481e-7
0.05 0.3 1.3 0.23690391492 1.1361731243 0.85039420519 3.9272869481e-7
0.05 1 0.75 1.2955222105 3.0477609134 -1.1612903199 1.1365806783e-9
0.05 1 1.3 0.78967971639 1.4539103882 0.85039370284 1.1365806783e-9
0.05 2 0.75 2.591044421 5.0955218267 -1.1612903226 3.0451254557e-12
0.05 2 1.3 1.5793594328 1.9078207763 0.85039370079 3.0451254557e-12
0.05 3 0.75 3.8865666315 7.14328274 -1.1612903226 2.5400989261e-14
0.05 3 1.3 2.3690391492 2.3617311645 0.85039370079 2.5400989261e-14

real	1m40.488s
user	1m40.423s
sys	0m0.020s
````

### TOOL CALL Bash  2026-12-26T23:49:57

````
command:
cd /WORK/PC-9009180; date -u; cat >> notes.md <<'E'
## EXACT MAP (numerics 1e-10, verify symbolically in map2.py)
f=(1+b)w^2{[1+beta (X-x)/(x+mu)] Z - 4 kap (1-x)/(x+mu) Z_s}, beta=b x^-lam. At X: f=(1+b)w_X^2 LZ. G->G, U->U, D=f_U(X)^2+pi^2 f_G(X)^2.
1/p = 1/(1-x)+4(1+mu)/(x+mu)^2. tau0(b=0)=4/mu. D(b=0)=(4/mu+2-log(1+mu))^2+pi^2.
P=p/x, W=xq: (P f_s)_s=bW f. y=y0 f, y0=(x+mu)/(X-x), L=y0'/y0=2x(1+mu)/((x+mu)(X-x)).
chi=phi/y0 (phi=P f_s): chi''+lam chi'+[V - n0 b E/kap]chi=0, V=2 mu x/(x+mu)^2 (X disappears), chi_U(1)=1, chi_G=n0 b(s+..)
D=[lam X^(1+lam)/((1-eps) b)]^2 (chi_U(X)^2+pi^2 chi_G(X)^2)
Y=y'/y: Y'=-Y^2+Y/(1-x)+[n0 l-2(X-1)x^2/(X-x)^2]/(1-x). Bracket 1<=Y<=1+n0 l+2x for x<=.1. f'/f=Y-L. chi'/chi=n0 b E/(kap(Y-L))-L.
tau(b)=lim f+log(1-x) with unit flux: Stieltjes: C_delta(b)=int dnu(t)/(1+bt) => |tau(b)-tau(R)|<=sec(th/2)|R-b|/(R-B)(tau(B)-tau(R)), B=|b|<R.
Energy interior: e=|f|^2+|phi|^2/(B Pi W), e'<=2|Im u| sqrt(W/Pi) e. J=int sqrt(W/Pi)<=1.55 => |f_G(X)|<=exp(J|Im u|).
## PLAN pieces
P1 d=4..~300: trapezoid in v, u=log(1+e^v), error via N=int|D| on Im v=a (a=1); lower bounds drop tails.
P3 tail d<=45: WKB energy in chi form, z=int sqrt(Q0), M_zz/M=(k x^lam/(n0 b))[3r^2/16+r(2-lam)/8+3lam^2/16], r=1/(x-1).
P4 eps in (0,1/d0]: corner b<=0.1 by order-3 jets of j=1/tau (W=D-D_app bounded), b>=0.1 eps-ball + Gauss-Legendre.
E
cat > dev/map2.py <<'E'
import sympy as sp
x,mu,B=sp.symbols('x mu beta',positive=True)
lam=1/(1+mu);X=2+mu;eps=(1-lam)/2;c=(1-eps)/(2*lam);n0=(1-eps)/2
d=lambda F:x*sp.diff(F,x)-lam*B*sp.diff(F,B)
w=1/(1+B);g=1-w;kap=1/x-1
a1=1/(1-x)-2*lam*g; a0=lam*B*(c-w)/kap
P=kap*(x+mu)**2/(X-x)**2; bW=n0*B*(x+mu)**2/(X-x)**2
A=w**2*(1+B*(X-x)/(x+mu)); Bc=-4*w**2*kap*(1-x)/(x+mu)
C=P*(d(A)+Bc*a0);D=P*(A+d(Bc)+Bc*a1)
print(sp.simplify(sp.together(d(C)+D*a0-bW*A)),sp.simplify(sp.together(C+d(D)+D*a1-bW*Bc)))
# chi equation from f: phi=C.. ; check chi''+lam chi' +(V-n0 b E/kap)chi=0 given phi'=bW f, phi=P f'
y0=(x+mu)/(X-x); L=sp.together(d(y0)/y0)
# chi=phi/y0 ; chi' = bW f/y0 - L chi ; chi''= (bW/y0)' f + (bW/y0) phi/P - L' chi - L chi'
f,ph=sp.symbols('f phi')
chi=ph/y0; c1=bW*f/y0-L*chi; c2=d(bW/y0)*f+bW/y0*ph/P-d(L)*chi-L*c1
V=2*mu*x/(x+mu)**2
print(sp.simplify(sp.together(c2+lam*c1+(V-n0*B/kap)*chi)), sp.simplify(L-2*x*(1+mu)/((x+mu)*(X-x))))
print(sp.simplify(1/(x*P)-1/(1-x)-4*(1+mu)/(x+mu)**2))
E
python3 -I dev/map2.py

description:
Save notes and verify the exact map symbolically
````

### TOOL RESULT  2026-12-26T23:49:58

````
Sat Dec 26 23:49:57 UTC 2026
0 0
0 0
0
````

### TOOL CALL Bash  2026-12-26T23:51:11

````
command:
cd /WORK/PC-9009180; cat > dev/core.py <<'E'
import numpy as np, mpmath as mp, math
mp.mp.dps=30
U=2.0**-53; TINY=1e-290; UP=1+2.0**-48
class B:
    """ball: the true value lies in [c-e, c+e]. All operations add a bound for the rounding error."""
    __slots__=('c','e')
    def __init__(s,c,e=0.0): s.c=np.asarray(c,float); s.e=np.broadcast_to(np.asarray(e,float),s.c.shape)
    def __add__(a,b):
        b=ball(b); c=a.c+b.c; return B(c,(a.e+b.e+U*abs(c))*UP+TINY)
    __radd__=__add__
    def __neg__(a): return B(-a.c,a.e)
    def __sub__(a,b): return a+(-ball(b))
    def __rsub__(a,b): return ball(b)+(-a)
    def __mul__(a,b):
        b=ball(b); c=a.c*b.c; return B(c,(abs(a.c)*b.e+a.e*(abs(b.c)+b.e)+U*abs(c))*UP+TINY)
    __rmul__=__mul__
    def inv(b):
        m=abs(b.c)*(1-4*U)-b.e
        if not np.all(m>0): raise ZeroDivisionError('ball contains zero')
        c=1/b.c; return B(c,(b.e/(abs(b.c)*m)+2*U*abs(c))*UP+TINY)
    def __truediv__(a,b): return a*ball(b).inv()
    def __rtruediv__(a,b): return ball(b)*a.inv()
    def __getitem__(s,i): return B(s.c[i],s.e[i])
    def lo(s): return s.c-s.e-2*U*(abs(s.c)+s.e)-TINY
    def hi(s): return s.c+s.e+2*U*(abs(s.c)+s.e)+TINY
    def mag(s): return (abs(s.c)+s.e)*UP+TINY
def ball(x):
    if isinstance(x,B): return x
    return B(np.asarray(x,float),0.0)      # floats and small integers are exact
def hull(lo,hi):
    lo=np.asarray(lo,float);hi=np.asarray(hi,float);c=(lo+hi)/2;return B(c,(np.maximum(hi-c,c-lo)+4*U*(abs(lo)+abs(hi)))*UP+TINY)
def mpfun(f,x):
    """monotone function f through mpmath with 30 digits at both ends of the ball"""
    lo=[];hi=[]
    for c,e in zip(np.ravel(x.c),np.ravel(x.e)):
        a=f(mp.mpf(float(c))-mp.mpf(float(e))); b=a if e==0 else f(mp.mpf(float(c))+mp.mpf(float(e)))
        a,b=(a,b) if a<=b else (b,a)
        lo.append(float(a));hi.append(float(b))
    lo=np.array(lo).reshape(x.c.shape);hi=np.array(hi).reshape(x.c.shape)
    return hull(lo-2*U*abs(lo),hi+2*U*abs(hi))
bexp=lambda x:mpfun(mp.exp,ball(x)); blog=lambda x:mpfun(mp.log,ball(x))
def conv(a,b,n):
    """n-th coefficient of the product of two series, arrays (M,N)"""
    ac=a.c[...,:n+1];bc=b.c[...,n::-1] if n+1<=b.c.shape[-1] else None
    ae=a.e[...,:n+1];be=b.e[...,n::-1]
    c=np.einsum('...j,...j->...',ac,bc); A=abs(ac);Bb=abs(bc)
    s1=np.einsum('...j,...j->...',A+ae,Bb+be); s2=np.einsum('...j,...j->...',A,Bb)
    return B(c,((s1-s2)+(6*n+30)*U*s1)*UP+TINY)
class Ser:
    """growing coefficient array"""
    def __init__(s,M,N): s.c=np.zeros((M,N));s.e=np.zeros((M,N))
    def set(s,n,b): s.c[:,n]=b.c; s.e[:,n]=b.e
    def __getitem__(s,n): return B(s.c[:,n],s.e[:,n])
    def scaled(s,n,k): s.c[:,n]=k
def horner(S,N,h):
    """sum_{n<N} S_n h^n, h ball of shape (M,) or scalar"""
    r=S[N-1]
    for n in range(N-2,-1,-1): r=r*h+S[n]
    return r
def dhorner(S,N,h):
    r=S[N-1]*float(N-1)
    for n in range(N-2,0,-1): r=r*h+S[n]*float(n)
    return r
class Par:
    """quantities that depend on eps only. eps is a ball array (one entry per dimension or eps cell)"""
    def __init__(s,eps):
        s.eps=eps; s.lam=1-2.0*eps; s.n0=(1-eps)*0.5
        s.mu=2.0*eps/s.lam; s.X=2+s.mu
        s.mu=B(s.mu.c,s.mu.e); s.sX=blog(s.X)
    @staticmethod
    def dims(ds):
        return Par(ball(1.0)/ball(np.array(ds,float)))
def geom(q,N):
    """upper bounds for sum_{m>=N} q^m and sum_{m>=N} m q^(m-1)"""
    a=q**N/(1-q); return a*1.0000001,(N*q**(N-1)/(1-q)+q**N/(1-q)**2)*1.0000001
def ext_tables(P,grid,N):
    """per eps cell, for every step: q1 series, T1, T2 with T=b T1-T2"""
    M=len(P.eps.c);tab=[]
    for s0,s1 in zip(grid[:-1],grid[1:]):
        bs=ball(s0); x0=bexp(np.full(M,s0)); q=Ser(M,N);a=Ser(M,N);l=Ser(M,N);v=Ser(M,N);T1=Ser(M,N);T2=Ser(M,N)
        q.set(0,1/(1-x0)); a.set(0,x0/(P.X-x0)); l.set(0,bexp(2.0*P.eps*s0))
        for n in range(N-1):
            q.set(n+1,(conv(q,q,n)-q[n])/float(n+1)); a.set(n+1,(conv(a,a,n)+a[n])/float(n+1)); l.set(n+1,l[n]*(2.0*P.eps)/float(n+1))
        for n in range(N): v.set(n,conv(a,a,n)*(2.0*(P.X-1)))
        for n in range(N): T1.set(n,conv(q,l,n)*P.n0); T2.set(n,conv(q,v,n))
        H=s1-s0; r=min(0.8*abs(s0),2.6*H)
        # majorants at s0+r (all Taylor coefficients of q,l,v are nonnegative)
        xr=bexp(np.full(M,s0+r)); qr=1/(1-xr); t1=qr*P.n0*bexp(2.0*P.eps*(s0+r)); ar=xr/(P.X-xr); t2=qr*2.0*(P.X-1)*ar*ar
        k0=bexp(np.full(M,-s0))-1;k1=bexp(np.full(M,-s1))-1
        tab.append((s0,s1,r,q,T1,T2,qr.hi(),t1.hi(),t2.hi(),(k0/k1)))
    return tab
def take(S,idx):
    R=Ser.__new__(Ser);R.c=S.c[idx];R.e=S.e[idx];return R
def exterior(P,tab,idx,b,N):
    """enclosure of Y=y'/y at the end of the grid for points with eps cell idx and b (ball)"""
    s0=tab[0][0]; x0=bexp(ball(s0)).hi(); assert x0<=0.1
    el=bexp(2.0*P.eps*s0)[idx]
    lo=np.ones(len(idx)); De=(P.n0[idx]*b*el+2*x0).hi()
    for (s0,s1,r,q,T1,T2,qr,t1,t2,kr) in tab:
        H=s1-s0; Q=take(q,idx); T=Ser(len(idx),N)
        tt1=take(T1,idx);tt2=take(T2,idx)
        X=B(tt1.c,tt1.e)*B(b.c[:,None],b.e[:,None])-B(tt2.c,tt2.e); T.c=X.c;T.e=np.array(X.e)
        y=Ser(len(idx),N+2);dy=Ser(len(idx),N+1); y.c[:,0]=1;y.c[:,1]=lo;dy.c[:,0]=lo
        for n in range(N):
            z=(conv(Q,dy,n)+conv(T,y,n))/float(n+1); dy.set(n+1,z); y.set(n+2,z/float(n+2))
        Tr=(ball(t1[idx])*b.mag()+ball(t2[idx])).hi(); rr=r*(1+1e-14)
        n=N; cond=rr*qr[idx]/(n+2)+rr*rr*Tr/((n+2)*(n+1.0))
        if not np.all(cond<0.999): raise ValueError('tail condition, s0=%g worst %g'%(s0,cond.max()))
        C=np.zeros(len(idx))
        for m in range(N+2): C=np.maximum(C,(abs(y.c[:,m])+y.e[:,m])*rr**m*(1+1e-12))
        g0,g1=geom(H/r*(1+1e-14),N+2)
        yH=horner(y,N+2,ball(H)); dH=dhorner(y,N+2,ball(H))
        yH=B(yH.c,yH.e+C*g0); dH=B(dH.c,dH.e+C*g1/r*(1+1e-14))
        Y=dH/yH; assert np.all(yH.lo()>0)
        De=(ball(De)*kr[idx]/(yH*yH)).hi()+2*Y.e*(1+1e-14); lo=Y.lo()
    return hull(lo,lo+De*(1+1e-14)+1e-300)
def frob_tables(P,N):
    M=len(P.eps.c); a=Ser(M,N+1); a.set(0,P.lam)
    for n in range(N): a.set(n+1,(a[n]-conv(a,a,n))/float(n+1))
    # s/(e^s-1): Bernoulli numbers, exact rationals
    bn=[mp.bernoulli(k)/mp.factorial(k) for k in range(N)]; ber=Ser(M,N)
    for k in range(N): ber.c[:,k]=float(bn[k]);ber.e[:,k]=abs(float(bn[k]))*4*U
    l=Ser(M,N);l.set(0,ball(np.ones(M)))
    for n in range(N-1): l.set(n+1,l[n]*(2.0*P.eps)/float(n+1))
    K1=Ser(M,N);K2=Ser(M,N)
    for n in range(N): K1.set(n,conv(ber,l,n)*P.n0)
    for n in range(1,N): K2.set(n,a[n]*(2.0*n))
    return K1,K2
def frob(P,ft,idx,b,N,sm,r=2.2):
    K1,K2=ft;M=len(idx);k1=take(K1,idx);k2=take(K2,idx); lam=P.lam[idx]
    X=B(k1.c,k1.e)*B(b.c[:,None],b.e[:,None])+B(k2.c,k2.e);K=Ser(M,N);K.c=X.c;K.e=np.array(X.e)
    c=Ser(M,N+1);A=Ser(M,N+1); c.c[:,1]=1; A.c[:,0]=1; C=-(P.n0[idx]*b)
    for n in range(1,N):
        c.set(n+1,-(lam*c[n]*float(n)+conv(K,c,n))/float(n*(n+1)))
        A.set(n+1,-(lam*A[n]*float(n)+conv(K,A,n)+C*(c[n+1]*float(2*n+1)+lam*c[n]))/float(n*(n+1)))
    # majorant of |K_k| r^k: n0 b e^{2 eps r}(2+r/2-(r/2)cot(r/2)) + r*7.0/(1-r/2.6)
    Kr=(P.n0[idx]*b*bexp(2.0*P.eps*r)[idx]).hi()*(2+r/2-(r/2)/math.tan(r/2))*(1+1e-12)+r*7.0/(1-r/2.6)*(1+1e-12)
    n=N; th=lam.hi()*r/(n+1)+r*Kr/(n*(n+1.0))
    if not np.all(th<0.9): raise ValueError('frobenius tail %g'%th.max())
    C1=np.zeros(M);C2=np.zeros(M)
    for m in range(N+1):
        C1=np.maximum(C1,(abs(c.c[:,m])+c.e[:,m])*r**m*(1+1e-12)); C2=np.maximum(C2,(abs(A.c[:,m])+A.e[:,m])*r**m*(1+1e-12))
    C2=np.maximum(C2,C.mag()*C1*((2*n+1)+r)/(n*(n+1.0))/(1-th)*(1+1e-12))
    def ev(s,ls):
        h=abs(s.c)+s.e; g0,g1=geom(h/r*(1+1e-14),N+1)
        x1=horner(c,N+1,s);d1=dhorner(c,N+1,s);xa=horner(A,N+1,s);da=dhorner(A,N+1,s)
        x1=B(x1.c,x1.e+C1*g0);d1=B(d1.c,d1.e+C1*g1/r*(1+1e-14));xa=B(xa.c,xa.e+C2*g0);da=B(da.c,da.e+C2*g1/r*(1+1e-14))
        return x1,d1,xa+C*ls*x1,da+C*(ls*d1+x1/s)
    return ev
GRID=[-26.,-17.,-11.,-7.2,-4.7,-3.1,-2.0,-1.25]
def Dball(P,tabs,ft,idx,b,NF,N,sm):
    Y=exterior(P,tabs,idx,b,N)
    xm=bexp(ball(sm)); km=1/xm-1; Em=bexp(-(P.lam*sm))
    L=2.0*xm*(1+P.mu)/((xm+P.mu)*(P.X-xm)); r=Y-L[idx]
    if not np.all(r.lo()>0): raise ValueError('flux ratio not positive')
    u=P.n0[idx]*b*Em[idx]/(km*r)-L[idx]
    ev=frob(P,ft,idx,b,NF,sm); M=len(idx)
    x1,d1,xl,dl=ev(ball(np.full(M,sm)),blog(ball(-sm)))
    tau=(dl-u*xl)/(u*x1-d1)
    sX=P.sX[idx]; x1,d1,xl,dl=ev(sX,blog(P.sX)[idx])
    XL=P.lam*bexp((1+P.lam)*P.sX)              # lam X^(1+lam)
    U_=XL[idx]*(xl+tau*x1)/(2.0*P.n0[idx]*b); G_=XL[idx]*x1*0.5
    pi=B(math.pi,2e-16)
    return U_*U_+pi*pi*G_*G_, U_, G_
E
cat > dev/t5.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import time
from core import *; import fl
ds=[4,10,45,46,300];P=Par.dims(ds)
N=34;NF=60;t=time.time();tab=ext_tables(P,GRID,N);ft=frob_tables(P,NF);print('tables',time.time()-t)
bs=[1e-9,1e-5,1e-3,.1,1.,9.,36.]
idx=np.repeat(np.arange(len(ds)),len(bs));b=ball(np.tile(bs,len(ds)))
t=time.time();D,U_,G_=Dball(P,tab,ft,idx,b,NF,N,GRID[-1]);print(time.time()-t)
F=fl.D(np.array([1/d for d in ds])[idx],b.c,s0=-24,NF=90).real
for i in range(len(idx)): print(ds[idx[i]],b.c[i],D.c[i],'rel err %.1e'%(D.e[i]/D.c[i]),'vs float %.1e'%(F[i]/D.c[i]-1))
E
python3 -I dev/t5.py dev

description:
Write rigorous ball solver and test it against the float prototype
````

### TOOL RESULT  2026-12-26T23:51:11

````
Exit code 1
tables 0.06526637077331543
Traceback (most recent call last):
  File "/WORK/PC-9009180/dev/t5.py", line 7, in <module>
    t=time.time();D,U_,G_=Dball(P,tab,ft,idx,b,NF,N,GRID[-1]);print(time.time()-t)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9009180/dev/core.py", line 152, in Dball
    Y=exterior(P,tabs,idx,b,N)
      ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9009180/dev/core.py", line 108, in exterior
    if not np.all(cond<0.999): raise ValueError('tail condition, s0=%g worst %g'%(s0,cond.max()))
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: tail condition, s0=-26 worst 6.56408
````

### TOOL CALL Bash  2026-12-26T23:51:23

````
command:
cd /WORK/PC-9009180; python3 - <<'E'
p='dev/core.py';s=open(p).read()
s=s.replace("GRID=[-26.,-17.,-11.,-7.2,-4.7,-3.1,-2.0,-1.25]","""GRID=[-26.,-17.,-11.,-7.2,-4.7,-3.1,-2.0,-1.25]                      # b <= 1
GRID2=[-14.,-11.5,-9.,-6.8,-5.,-3.6,-2.5,-1.75,-1.25]                # 1 < b <= 40
GRID3=[-5.,-4.2,-3.5,-2.9,-2.4,-2.0,-1.6,-1.25]                      # 40 < b <= 400""")
open(p,'w').write(s)
E
cat > dev/t5.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import time
from core import *; import fl
ds=[4,10,45,46,300];P=Par.dims(ds)
for G,N,NF,bs in ((GRID,34,60,[1e-12,1e-9,1e-5,1e-3,.1,1.]),(GRID2,34,64,[1.01,4.,9.,36.,40.]),(GRID3,40,90,[41.,100.,225.,400.])):
    t=time.time();tab=ext_tables(P,G,N);ft=frob_tables(P,NF)
    idx=np.repeat(np.arange(len(ds)),len(bs));b=ball(np.tile(bs,len(ds)))
    t1=time.time();D,U_,G_=Dball(P,tab,ft,idx,b,NF,N,G[-1]);t2=time.time()
    F=fl.D(np.array([1/d for d in ds])[idx],b.c,s0=-24,NF=110).real
    print('time tables %.2f solve %.3f n=%d'%(t1-t,t2-t1,len(idx)))
    for i in range(len(idx)):
        if ds[idx[i]] in (4,46,300): print(ds[idx[i]],b.c[i],'%.12g'%D.c[i],'rel err %.1e'%(D.e[i]/D.c[i]),'vs float %.1e'%(F[i]/D.c[i]-1))
E
python3 -I dev/t5.py dev

description:
Add grids for larger b and retest
````

### TOOL RESULT  2026-12-26T23:51:24

````
time tables 0.07 solve 0.056 n=30
4 1e-12 38.0460204763 rel err 5.6e-01 vs float -3.6e-04
4 1e-09 38.0322952767 rel err 4.8e-04 vs float -1.1e-07
4 1e-05 38.0314552484 rel err 4.8e-08 vs float -6.6e-11
4 0.001 37.9488291879 rel err 5.7e-10 vs float -4.3e-11
4 0.1 30.8872232154 rel err 8.0e-11 vs float -3.3e-11
4 1.0 8.9178560069 rel err 1.3e-11 vs float -6.3e-12
46 1e-12 8102.91425808 rel err 1.0e-01 vs float -1.3e-04
46 1e-09 8101.87056452 rel err 1.0e-04 vs float -8.1e-08
46 1e-05 8098.35444063 rel err 1.2e-08 vs float -6.4e-11
46 0.001 7761.39562275 rel err 1.7e-09 vs float -5.9e-11
46 0.1 836.527749953 rel err 4.0e-10 vs float -1.4e-12
46 1.0 22.4659893148 rel err 1.7e-11 vs float -1.2e-15
300 1e-12 357601.751403 rel err 1.7e-02 vs float 1.2e-05
300 1e-09 357605.760975 rel err 1.7e-05 vs float 6.4e-09
300 1e-05 356544.994738 rel err 1.3e-08 vs float -6.0e-11
300 0.001 271055.578278 rel err 9.7e-09 vs float -4.6e-11
300 0.1 1506.48682542 rel err 5.2e-10 vs float 5.3e-12
300 1.0 24.0574202943 rel err 1.9e-11 vs float -3.3e-16
time tables 0.07 solve 0.062 n=25
4 1.01 8.82993413688 rel err 2.9e-11 vs float -1.6e-11
4 4.0 1.62982437902 rel err 3.2e-11 vs float 3.8e-13
4 9.0 0.511237909455 rel err 4.9e-12 vs float -2.0e-15
4 36.0 0.0657568413179 rel err 3.4e-10 vs float -8.9e-14
4 40.0 0.0561926933006 rel err 4.7e-10 vs float 9.6e-14
46 1.01 22.1002041182 rel err 5.9e-11 vs float -2.1e-11
46 4.0 2.39831040452 rel err 1.6e-13 vs float 2.2e-16
46 9.0 0.678999163132 rel err 1.6e-12 vs float -4.1e-15
46 36.0 0.082186654625 rel err 2.1e-10 vs float -2.7e-13
46 40.0 0.070091011831 rel err 3.3e-10 vs float 9.7e-13
300 1.01 23.6511965297 rel err 1.7e-11 vs float -2.8e-12
300 4.0 2.45685966629 rel err 1.4e-13 vs float 4.4e-16
300 9.0 0.690435986767 rel err 1.7e-12 vs float -2.8e-15
300 36.0 0.0832141510443 rel err 2.1e-10 vs float 5.0e-13
300 40.0 0.0709573072535 rel err 3.2e-10 vs float 3.8e-13
time tables 0.08 solve 0.072 n=20
4 41.0 0.054159673315 rel err 1.3e-07 vs float 1.0e-13
4 100.0 0.0142806531577 rel err 1.4e-07 vs float -1.6e-10
4 225.0 0.0042382447787 rel err 1.7e-04 vs float -3.4e-08
4 400.0 0.00178906227462 rel err 1.8e-01 vs float -6.5e-05
46 41.0 0.0675251882906 rel err 3.8e-10 vs float 7.1e-13
46 100.0 0.017619278098 rel err 6.0e-08 vs float 2.2e-11
46 225.0 0.0052079664186 rel err 7.9e-05 vs float 1.3e-07
46 400.0 0.00219529816827 rel err 6.6e-02 vs float 5.8e-05
300 41.0 0.0683576614859 rel err 3.7e-10 vs float 7.6e-13
300 100.0 0.0178235305735 rel err 6.2e-08 vs float 1.1e-10
300 225.0 0.0052668642004 rel err 7.5e-05 vs float 1.1e-08
300 400.0 0.00221985449769 rel err 6.2e-02 vs float -2.6e-05
````

### TOOL CALL Bash  2026-12-26T23:54:42

````
command:
cd /WORK/PC-9009180; date -u; cat >> notes.md <<'E'
## STATUS 00:2x: dev/core.py = rigorous ball solver (Par, ext_tables, exterior, frob, Dball, GRID/2/3), tested, rel err <1e-8 for 1e-5<=b<=100. Needs u<=19.
## Trapezoid error constants (a=1, |arg u|<=1, |Im u|<=1), J<=1.55 (check), t=x-1, t_b=1/(8max(1,B)), Khat=K+G log t_b:
 |G-1|<=.922Bt, |Khat(tb)|<=1.0596, |flux Khat|<=1.2248, |p|q*B>=.03704 => sqrt(e_Khat)<=6.452
 B>=1: x2=1+(1+mu)/2 (y0=3), then chi energy to X: |D|<=1.3e5 M^2/B, M=6.452+pi+|tau+log 8B|
 tau real B>=1: -log B-2.28<=tau<=-log B+8.92; tau<=4/mu; tau<=12.9/B (B<=1). trial functions.
 B<=1: |D|<=(113+11.4 tau+)^2.  |du|<=1.851 d|u|. total N ~ 8e8+1.9e4 mu^-1.5
## Tail (large real b): sigma=n0 b s, delta=1/(n0 b) ball; chi'/chi in [S-m,S], S=sqrt(n0 b E/kap), m=lam/4+1/(4(1-x))+.05; energy psi=M chi; two-sided via Wronskian.
## CORNER (large d): tau >= 4/X - b Qll + N1^2/Dn, N1=2/X-b Qlk, Dn=mu/(2X)+b Qkk (trial l+A k, l=-log(1-x), k=(1+mu)x/(x+mu))
 Qkk=n0 m^2 int x^{2eps}/(X-x)^2, m=1+mu; Qlk=n0 m int x^{2eps}(1+mu/x) l/(X-x)^2; Qll=n0 int x^{2eps}(1+mu/x)^2 l^2/(X-x)^2
 G(X)>=1-b Gam, Gam=int_1^X (1/|p|) int_1^x q; K(X)>=2-log m - b C_K. D>=(K+tau G)^2+pi^2G^2.
E
cat > dev/t6.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np, fl
from scipy.integrate import quad
def consts(eps):
    lam=1-2*eps;mu=2*eps/lam;X=2+mu;m=1+mu;n0=(1-eps)/2
    l=lambda x:-np.log1p(-x)
    f=lambda g:quad(g,0,1,epsabs=1e-12,limit=400)[0]
    Qkk=n0*m*m*f(lambda x:x**(2*eps)/(X-x)**2);Qlk=n0*m*f(lambda x:x**(2*eps)*(1+mu/x)*l(x)/(X-x)**2);Qll=n0*f(lambda x:x**(2*eps)*(1+mu/x)**2*l(x)**2/(X-x)**2)
    q=lambda t:n0*(1+t)**(2*eps-2)*((m+t)/(m-t))**2; ip=lambda t:((m-t)/(m+t))**2/t
    K0=lambda t:-np.log(t)+4*t/(1+t+mu)
    Gam=quad(lambda t:ip(t)*quad(q,0,t)[0],0,m*(1-1e-9))[0];CK=quad(lambda t:ip(t)*quad(lambda s:q(s)*K0(s),0,t)[0],0,m*(1-1e-9))[0]
    return mu,X,m,Qkk,Qlk,Qll,Gam,CK
for eps in (1/46,1/100,1/300,1e-3,1e-5):
    mu,X,m,Qkk,Qlk,Qll,Gam,CK=consts(eps);print('eps',eps,'Q',Qkk,Qlk,Qll,Gam,CK)
    b=np.array([1e-3*eps,.1*eps,.5*eps,2*eps,10*eps,.01,.1,.3,.5,1.,2.]);b.sort()
    tau=4/X-b*Qll+(2/X-b*Qlk)**2/(mu/(2*X)+b*Qkk);G=1-b*Gam;K=2-np.log(m)-b*CK
    Dl=(K+tau*G)**2+np.pi**2*G**2;h=eps/2+b/4;Da=(1+2*eps+b*np.log(2)-2*eps**2/h)/h**2
    D=fl.D(eps,b,s0=-26).real
    for i in range(len(b)): print('  b=%.3g D=%.6g W=%.4f Wlow=%.4f'%(b[i],D[i],D[i]-Da[i],Dl[i]-Da[i]))
E
python3 -I dev/t6.py dev

description:
Test explicit lower bound for the small-momentum corner
````

### TOOL RESULT  2026-12-26T23:54:43

````
Sat Dec 26 23:54:42 UTC 2026
eps 0.021739130434782608 Q 0.24264237293470914 0.3451976368102034 0.8160819762509262 0.15618804510114026 0.48673764429725536
  b=2.17e-05 D=8094.23 W=5.8252 Wlow=5.8252
  b=0.00217 D=7388.63 W=1.9589 Wlow=1.7409
  b=0.01 D=5475.4 W=-5.6603 Wlow=-8.5537
  b=0.0109 D=5310.33 W=-6.1281 Wlow=-9.3870
  b=0.0435 D=2170.14 W=-9.6334 Wlow=-22.3059
  b=0.1 D=836.528 W=-7.8845 Wlow=-22.0278
  b=0.217 D=271.451 W=-5.9028 Wlow=-15.4752
  b=0.3 D=163.049 W=-5.1757 Wlow=-12.3142
  b=0.5 D=70.7653 W=-4.1564 Wlow=-7.9808
  b=1 D=22.466 W=-2.9995 Wlow=-4.2933
  b=2 D=7.24089 W=-2.0619 Wlow=-2.8968
eps 0.01 Q 0.24657244760358282 0.34598925440157624 0.8195463936894934 0.15466884620602578 0.4854404139417533
  b=1e-05 D=39167.7 W=5.8237 Wlow=5.8236
  b=0.001 D=35651.7 W=1.8748 Wlow=1.3047
  b=0.005 D=25375.1 W=-6.3923 Wlow=-14.8743
  b=0.01 D=17773 W=-9.4888 Wlow=-29.1475
  b=0.02 D=10128.5 W=-10.1010 Wlow=-43.1419
  b=0.1 D=1196.3 W=-6.6448 Wlow=-34.3947
  b=0.1 D=1196.3 W=-6.6448 Wlow=-34.3947
  b=0.3 D=186.879 W=-4.5970 Wlow=-14.4677
  b=0.5 D=76.9501 W=-3.8212 Wlow=-8.6343
  b=1 D=23.4707 W=-2.8632 Wlow=-4.3192
  b=2 D=7.42058 W=-2.0134 Wlow=-2.8566
eps 0.0033333333333333335 Q 0.2488490507433411 0.3463882674535289 0.8214963670074724 0.15383545185222278 0.48473232852298986
  b=3.33e-06 D=357252 W=5.8230 Wlow=5.8228
  b=0.000333 D=324638 W=1.8255 Wlow=-0.0743
  b=0.00167 D=229738 W=-6.5509 Wlow=-34.7375
  b=0.00667 D=90405.5 W=-10.3989 Wlow=-120.3841
  b=0.01 D=58066.2 W=-9.8293 Wlow=-136.1645
  b=0.0333 D=10268.3 W=-7.1960 Wlow=-105.6855
  b=0.1 D=1506.49 W=-5.4401 Wlow=-47.7766
  b=0.3 D=202.42 W=-4.1750 Wlow=-16.0685
  b=0.5 D=80.7354 W=-3.5969 Wlow=-9.0809
  b=1 D=24.0574 W=-2.7792 Wlow=-4.3381
  b=2 D=7.52322 W=-1.9850 Wlow=-2.8331
eps 0.001 Q 0.24965381476505874 0.34651900014829484 0.8221761230940834 0.15354859544532978 0.48448923140278694
  b=1e-06 D=3.98803e+06 W=5.8228 Wlow=5.8220
  b=0.0001 D=3.62181e+06 W=1.8079 Wlow=-4.7617
  b=0.0005 D=2.55781e+06 W=-6.6080 Wlow=-103.9914
  b=0.002 D=1.00138e+06 W=-10.5096 Wlow=-390.7837
  b=0.01 D=112022 W=-7.4208 Wlow=-355.9720
  b=0.01 D=112022 W=-7.4208 Wlow=-355.9720
  b=0.1 D=1642.57 W=-4.8542 Wlow=-54.3489
  b=0.3 D=208.252 W=-4.0052 Wlow=-16.7060
  b=0.5 D=82.1101 W=-3.5112 Wlow=-9.2512
  b=1 D=24.2656 W=-2.7485 Wlow=-4.3454
  b=2 D=7.55924 W=-1.9748 Wlow=-2.8248
eps 1e-05 Q 0.24999653430300547 0.3465730486689957 0.82246412552934 0.15342762935540208 0.48438681828650304
  b=1e-08 D=3.99592e+10 W=4.1344 Wlow=5.7456
  b=1e-06 D=3.62805e+10 W=0.4834 Wlow=-665.4856
  b=5e-06 D=2.55998e+10 W=-7.2346 Wlow=-9894.2485
  b=2e-05 D=1.00001e+10 W=-10.8982 Wlow=-38633.9227
  b=0.0001 D=1.1112e+09 W=-7.5276 Wlow=-35766.2498
  b=0.01 D=160465 W=-4.9793 Wlow=-609.8645
  b=0.1 D=1705.69 W=-4.5662 Wlow=-57.5302
  b=0.3 D=210.792 W=-3.9291 Wlow=-16.9896
  b=0.5 D=82.7015 W=-3.4736 Wlow=-9.3258
  b=1 D=24.3543 W=-2.7353 Wlow=-4.3486
  b=2 D=7.57454 W=-1.9705 Wlow=-2.8212
````

### TOOL CALL Bash  2026-12-26T23:55:04

````
command:
cd /WORK/PC-9009180; cat > dev/t7.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np, fl
from scipy.integrate import quad
from t6c import consts
def tl(eps,b,beta):
    lam=1-2*eps;mu=2*eps/lam;X=2+mu;m=1+mu;n0=(1-eps)/2
    f=lambda g:quad(lambda s:g(np.exp(s))*np.exp(s),-60,0,epsabs=1e-13,epsrel=1e-11,limit=600,points=[-20,-10,-5,-2,-1,np.log(mu)])[0]
    k=lambda x:m*x**(1+beta)/(x+mu); kp=lambda x:m*x**beta*(beta*x+mu*(1+beta))/(x+mu)**2
    p=lambda x:(1-x)*(x+mu)**2/(X-x)**2; q=lambda x:n0*x**(2*eps-2)*(x+mu)**2/(X-x)**2; l=lambda x:-np.log1p(-x)
    Plk=f(lambda x:(x+mu)**2/(X-x)**2*kp(x));Pkk=f(lambda x:p(x)*kp(x)**2)
    Qkk=f(lambda x:q(x)*k(x)**2);Qlk=f(lambda x:q(x)*k(x)*l(x));Qll=f(lambda x:q(x)*l(x)**2)
    return 4/X-b*Qll+(1-Plk-b*Qlk)**2/(Pkk+b*Qkk)
for eps in (1/46,1/300,1e-3,1e-5):
    mu,X,m,_,_,_,Gam,CK=consts(eps);print('eps',eps)
    b=np.array([.1*eps,.5*eps,2*eps,10*eps,.01,.1,.3,.5,1.]);b.sort()
    D=fl.D(eps,b,s0=-26).real;h=eps/2+b/4;Da=(1+2*eps+b*np.log(2)-2*eps**2/h)/h**2;G=1-b*Gam;K=2-np.log(m)-b*CK
    r=[]
    for bt in (lambda b:b/2,lambda b:(np.sqrt(1+4*b*(1-eps)/2)-1)/2):
        tau=np.array([tl(eps,x,bt(x)) for x in b]);r.append((K+tau*G)**2+np.pi**2*G**2-Da)
    for i in range(len(b)): print('  b=%.3g W=%.4f Wlow=%.4f %.4f'%(b[i],D[i]-Da[i],r[0][i],r[1][i]))
E
python3 - <<'E'
s=open('/WORK/PC-9009180/dev/t6.py').read()
open('/WORK/PC-9009180/dev/t6c.py','w').write(s.split('for eps in')[0].replace('import sys;sys.path.insert(0,sys.argv[1])\n',''))
E
python3 -I -W ignore dev/t7.py dev

description:
Test improved trial function for the lower bound
````

### TOOL RESULT  2026-12-26T23:55:05

````
eps 0.021739130434782608
  b=0.00217 W=1.9589 Wlow=1.9532 1.9547
  b=0.01 W=-5.6603 Wlow=-5.7408 -5.7165
  b=0.0109 W=-6.1281 Wlow=-6.2195 -6.1916
  b=0.0435 W=-9.6334 Wlow=-10.0901 -9.9098
  b=0.1 W=-7.8845 Wlow=-8.6240 -8.2696
  b=0.217 W=-5.9028 Wlow=-6.8192 -6.3292
  b=0.3 W=-5.1757 Wlow=-6.1351 -5.6210
  b=0.5 W=-4.1564 Wlow=-5.1408 -4.6541
  b=1 W=-2.9995 Wlow=-3.9267 -3.6342
eps 0.0033333333333333335
  b=0.000333 W=1.8255 Wlow=1.8240 1.8243
  b=0.00167 W=-6.5509 Wlow=-6.5762 -6.5713
  b=0.00667 W=-10.3989 Wlow=-10.5389 -10.5055
  b=0.01 W=-9.8293 Wlow=-10.0238 -9.9731
  b=0.0333 W=-7.1960 Wlow=-7.5652 -7.4349
  b=0.1 W=-5.4401 Wlow=-6.0014 -5.7447
  b=0.3 W=-4.1750 Wlow=-4.9971 -4.5793
  b=0.5 W=-3.5969 Wlow=-4.5140 -4.0797
  b=1 W=-2.7792 Wlow=-3.7108 -3.4198
eps 0.001
  b=0.0001 W=1.8079 Wlow=1.8071 1.8072
  b=0.0005 W=-6.6080 Wlow=-6.6227 -6.6212
  b=0.002 W=-10.5096 Wlow=-10.5964 -10.5861
  b=0.01 W=-7.4208 Wlow=-7.6585 -7.6164
  b=0.01 W=-7.4208 Wlow=-7.6585 -7.6164
  b=0.1 W=-4.8542 Wlow=-5.3815 -5.1585
  b=0.3 W=-4.0052 Wlow=-4.8064 -4.4073
  b=0.5 W=-3.5112 Wlow=-4.4179 -3.9930
  b=1 W=-2.7485 Wlow=-3.6802 -3.3899
eps 1e-05
  b=1e-06 W=0.4834 Wlow=1.7999 1.7999
  b=5e-06 W=-7.2346 Wlow=-6.6426 -6.6426
  b=2e-05 W=-10.8982 Wlow=-10.6208 -10.6207
  b=0.0001 W=-7.5276 Wlow=-7.6976 -7.6972
  b=0.01 W=-4.9793 Wlow=-5.2618 -5.2359
  b=0.1 W=-4.5662 Wlow=-5.0794 -4.8732
  b=0.3 W=-3.9291 Wlow=-4.7212 -4.3307
  b=0.5 W=-3.4736 Wlow=-4.3758 -3.9551
  b=1 W=-2.7353 Wlow=-3.6669 -3.3770
````

### TOOL CALL Bash  2026-12-26T23:56:24

````
command:
cd /WORK/PC-9009180; date -u; cat >> notes.md <<'E'
## CORNER SOLVED (explicit): trial l + A k, k=m x^(1+be)/(x+mu), be=b/2, m=1+mu, X=2+mu, LX=log(X/m)
 S/m^2=int{be^2 x^(2be)(1-x)/(X-x)^2+mu x^(1+2be)/(X-x)^3+b n0 x^(2eps+2be)/(X-x)^2} EXACT (parts), use x^c<=1+c ln x+c^2 ln^2x/2
 S<= m^2{be^2(LX-1/X)+mu[1/(2m^2X)-2be L3+2be^2 M]+b n0[1/(mX)-(2eps+2be)L2+(2eps+2be)^2/2 M]}, L2=LX/X, L3=(1/m-LX)/(2X), M=.5823 (2 Li2(1/2)/2)
 N>=1-be(1-m LX)-mu(1+be)/X-b n0 m[LX/m+mu pi^2/6]; Qll<=n0[pi^2/6+2mu*2zeta(3)+mu^2 pi^2/3]
 tau>=4/X-b Qll+N^2/S. G>=1-b n0 m X^(2eps)(1-ln2). K>=2-ln m-b n0 m X^(2eps)(4-2ln2-pi^2/6)
 Then D>=D_app-12 for b<=1, eps<=1/400 suffices: E>=-12-int_1^inf D_app(16.5) > -34.3. => d0=400, dims 4..400 by certified sums.
E
cat > dev/t8.py <<'E'
import numpy as np
def Dlow(eps,b):
    lam=1-2*eps;mu=2*eps/lam;X=2+mu;m=1+mu;n0=(1-eps)/2;LX=np.log(X/m);be=b/2;M=.5823
    L2=LX/X;L3=(1/m-LX)/(2*X);c=2*eps+2*be;P2=np.pi**2
    S=m*m*(be**2*(LX-1/X)+mu*(1/(2*m*m*X)-2*be*L3+2*be**2*M)+b*n0*(1/(m*X)-c*L2+c*c/2*M))
    N=1-be*(1-m*LX)-mu*(1+be)/X-b*n0*m*(LX/m+mu*P2/6)
    Qll=n0*(P2/6+2*mu*2*1.2020569+mu**2*P2/3)
    tau=4/X-b*Qll+N*N/S;G=1-b*n0*m*X**(2*eps)*(1-np.log(2));K=2-np.log(m)-b*n0*m*X**(2*eps)*(4-2*np.log(2)-P2/6)
    return (K+tau*G)**2+P2*G*G,tau,N,G,K
def Dapp(eps,b): h=eps/2+b/4;return (1+2*eps+b*np.log(2)-2*eps**2/h)/h**2
if __name__=='__main__':
    for eps in (1/46,1/100,1/200,1/400,1e-3,1e-4):
        b=np.concatenate([[1e-9*eps],eps*np.logspace(-2,2,17),np.logspace(-2,.5,26)]);b.sort();D=Dlow(eps,b);W=D[0]-Dapp(eps,b)
        i=np.argmin(W);print(eps,'min W %.3f at b=%.3g'%(W[i],b[i]),'W(b): ',' '.join('%.3g:%.2f'%(b[j],W[j]) for j in range(0,len(b),4)))
E
python3 -I dev/t8.py

description:
Test fully explicit lower bound in the corner
````

### TOOL RESULT  2026-12-26T23:56:24

````
Sat Dec 26 23:56:24 UTC 2026
0.021739130434782608 min W -31.431 at b=0.0794 W(b):  2.17e-11:5.87 0.00122:2.26 0.01:-14.25 0.02:-22.85 0.0387:-29.10 0.0687:-31.36 0.126:-30.56 0.251:-26.84 0.501:-20.23 1:-10.30 2:-3.76
0.01 min W -29.858 at b=0.0316 W(b):  1e-11:5.87 0.000562:2.27 0.00562:-16.43 0.0158:-27.23 0.0316:-29.86 0.0562:-29.13 0.1:-26.99 0.2:-23.94 0.398:-20.06 0.794:-12.82 1.58:-4.75
0.005 min W -29.139 at b=0.0158 W(b):  5e-12:5.87 0.000281:2.28 0.00281:-16.28 0.0126:-28.83 0.0251:-28.59 0.05:-26.12 0.0889:-23.86 0.158:-21.99 0.316:-19.75 0.631:-14.99 1.58:-4.60
0.0025 min W -28.763 at b=0.00791 W(b):  2.5e-12:5.87 0.000141:2.28 0.00141:-16.20 0.01:-28.61 0.02:-26.51 0.0398:-23.69 0.0791:-21.54 0.141:-20.38 0.251:-19.35 0.631:-14.60 1.58:-4.52
0.001 min W -28.533 at b=0.00316 W(b):  1e-12:5.87 5.62e-05:2.28 0.000562:-16.15 0.00562:-27.50 0.0158:-23.30 0.0316:-21.04 0.0562:-19.88 0.1:-19.26 0.251:-18.55 0.631:-14.36 1.58:-4.47
0.0001 min W -28.393 at b=0.000316 W(b):  1e-13:5.87 5.62e-06:2.28 5.62e-05:-16.12 0.000562:-27.32 0.00562:-19.37 0.0158:-18.21 0.0398:-17.95 0.1:-18.10 0.251:-18.05 0.631:-14.21 1.58:-4.45
````

### TOOL CALL Bash  2026-12-26T23:56:45

````
command:
cd /WORK/PC-9009180; python3 - <<'E'
s=open('dev/t8.py').read()
s=s.replace("    S=m*m*(be**2*(LX-1/X)+","    Li=P2/12-np.log(2)**2/2;L1=Li-1.3863*mu/(2*X)-m*L2\n    S=m*m*(be**2*(LX-1/X)-2*be**3*L1+2*be**4*M+")
s=s.replace("N=1-be*(1-m*LX)","N=1-be*(1-m*LX)+m*be**2*(LX-Li)-m*be**3/2*M")
s=s.replace("if __name__","from scipy.integrate import quad\nif __name__")
s=s.replace("        i=np.argmin(W)","        I=quad(lambda t:(Dlow(eps,np.exp(2*t))[0]-Dapp(eps,np.exp(2*t)))*np.exp(t),-20,0,limit=300)[0];J=quad(lambda u:Dapp(eps,u*u),1,np.inf)[0];print('int W 0..1 %.2f, tail Dapp %.2f total %.2f need %.2f'%(I,J,I-J,-np.pi*2**.5*(2*np.log(2)-1-eps/(1-2*eps))/eps**.5))\n        i=np.argmin(W)")
open('dev/t8.py','w').write(s)
E
python3 -I dev/t8.py | cut -c1-330

description:
Tighten explicit bound and integrate it
````

### TOOL RESULT  2026-12-26T23:56:45

````
int W 0..1 -19.44, tail Dapp 16.06 total -35.50 need -10.96
0.021739130434782608 min W -29.350 at b=0.0631 W(b):  2.17e-11:5.87 0.00122:2.26 0.01:-14.16 0.02:-22.49 0.0387:-28.07 0.0687:-29.32 0.126:-27.42 0.251:-23.55 0.501:-18.98 1:-10.67 2:-3.71
int W 0..1 -17.50, tail Dapp 16.25 total -33.75 need -16.71
0.01 min W -27.716 at b=0.0251 W(b):  1e-11:5.87 0.000562:2.27 0.00562:-16.28 0.0158:-26.28 0.0316:-27.60 0.0562:-25.48 0.1:-22.20 0.2:-18.99 0.398:-17.13 0.794:-12.93 1.58:-4.84
int W 0..1 -15.92, tail Dapp 16.34 total -32.26 need -23.95
0.005 min W -27.023 at b=0.0126 W(b):  5e-12:5.87 0.000281:2.28 0.00281:-16.12 0.0126:-27.02 0.0251:-25.05 0.05:-20.88 0.0889:-17.74 0.158:-15.88 0.316:-15.36 0.631:-14.15 1.58:-4.70
int W 0..1 -14.63, tail Dapp 16.38 total -31.01 need -34.10
0.0025 min W -26.396 at b=0.00791 W(b):  2.5e-12:5.87 0.000141:2.28 0.00141:-16.04 0.01:-25.63 0.02:-21.64 0.0398:-17.31 0.0791:-14.46 0.141:-13.51 0.251:-13.76 0.631:-13.68 1.58:-4.64
int W 0..1 -13.38, tail Dapp 16.41 total -29.78 need -54.13
0.001 min W -26.146 at b=0.00316 W(b):  1e-12:5.87 5.62e-05:2.28 0.000562:-15.99 0.00562:-23.54 0.0158:-16.74 0.0316:-13.47 0.0562:-11.99 0.1:-11.55 0.251:-12.72 0.631:-13.38 1.58:-4.59
int W 0..1 -11.76, tail Dapp 16.42 total -28.19 need -171.58
0.0001 min W -25.995 at b=0.000316 W(b):  1e-13:5.87 5.62e-06:2.28 5.62e-05:-15.96 0.000562:-23.33 0.00562:-10.97 0.0158:-9.37 0.0398:-9.17 0.1:-9.97 0.251:-12.07 0.631:-13.20 1.58:-4.57
````

### TOOL CALL Bash  2026-12-26T23:56:58

````
command:
cd /WORK/PC-9009180; python3 - <<'E'
s=open('dev/t8.py').read()
s=s.replace("2*be**2*M)+b*n0","2*be**2*.0555)+b*n0")
s=s.replace("-m*be**3/2*M","-m*be**3/2*.09+m*mu*(1+be)*(be*L2-be**2/2*M)").replace("mu*P2/6)","mu*.9635)")
open('dev/t8.py','w').write(s)
E
python3 -I dev/t8.py | cut -c1-330

description:
Tighten remaining crude constants
````

### TOOL RESULT  2026-12-26T23:56:58

````
int W 0..1 -12.92, tail Dapp 16.06 total -28.98 need -10.96
0.021739130434782608 min W -15.804 at b=0.0687 W(b):  2.17e-11:5.87 0.00122:3.15 0.01:-8.13 0.02:-12.85 0.0387:-15.34 0.0687:-15.80 0.126:-15.60 0.251:-15.55 0.501:-15.06 1:-9.77 2:-3.76
int W 0..1 -12.20, tail Dapp 16.25 total -28.45 need -16.71
0.01 min W -14.578 at b=0.0251 W(b):  1e-11:5.87 0.000562:3.17 0.00562:-9.32 0.0158:-14.23 0.0316:-14.45 0.0562:-13.80 0.1:-13.25 0.2:-13.35 0.398:-14.00 0.794:-11.66 1.58:-4.71
int W 0..1 -11.72, tail Dapp 16.34 total -28.06 need -23.95
0.005 min W -14.090 at b=0.01 W(b):  5e-12:5.87 0.000281:3.18 0.00281:-9.18 0.0126:-14.07 0.0251:-13.16 0.05:-12.11 0.0889:-11.70 0.158:-11.94 0.316:-13.00 0.631:-12.78 1.58:-4.57
int W 0..1 -11.37, tail Dapp 16.38 total -27.75 need -34.10
0.0025 min W -13.809 at b=0.00445 W(b):  2.5e-12:5.87 0.000141:3.18 0.00141:-9.12 0.01:-13.19 0.02:-11.90 0.0398:-10.92 0.0791:-10.63 0.141:-11.05 0.251:-12.07 0.631:-12.57 1.58:-4.49
int W 0..1 -11.06, tail Dapp 16.41 total -27.46 need -54.13
0.001 min W -13.689 at b=0.00178 W(b):  1e-12:5.87 5.62e-05:3.18 0.000562:-9.08 0.00562:-12.30 0.0158:-10.41 0.0316:-9.77 0.0562:-9.69 0.1:-10.07 0.251:-11.74 0.631:-12.44 1.58:-4.45
int W 0..1 -10.69, tail Dapp 16.42 total -27.11 need -171.58
0.0001 min W -13.616 at b=0.000178 W(b):  1e-13:5.87 5.62e-06:3.18 5.62e-05:-9.05 0.000562:-12.15 0.00562:-8.79 0.0158:-8.52 0.0398:-8.76 0.1:-9.64 0.251:-11.54 0.631:-12.36 1.58:-4.42
````

### TOOL CALL Bash  2026-12-26T23:59:09

````
command:
cd /WORK/PC-9009180; date -u; cat >> notes.md <<'E'
## 00:0x FINAL CONSTANTS (use these)
 c+ : tau<=-ln B+10.6, tau>=-ln B-2.82 (B>=1). B<=1: tau<=min(4/mu,14.63/B). |D|<=5.76e8/B (B>=1), |D|<=31300+259.5 tau^2 (B<=1). N<=1.5e9 for d<=400, h=.22 error 2N/(e^(2pi/h)-1)=.0012
 b<=1: D(b)<=D(0)=(4/mu+2-ln m)^2+pi^2 (small u upper). d=46 small u lower: Dlow.
 Corner: dev/t8.py formula (M3=.0555, .0901, .9635) W>=-16 for b<=1, eps<=1/401; E>=-16-16.45 > -34.1. d>=401 done. Effective: ratio>=1+(2ln2-1)/d-7.4 d^-1.5.
 Tail nodes 16<u<=100 pointwise WKB (sigma0=36), last cell u>100 with delta ball sigma0=4.
 Final checker: out/verify.py = core + jets + tail.
E
cat > dev/corner.py <<'E'
# ---- second order jets in two variables, coefficients are balls -------------------------------
class J2:
    """value and first and second partial derivatives (v,x,y,xx,xy,yy)"""
    def __init__(s,v,x=0.0,y=0.0,xx=0.0,xy=0.0,yy=0.0): s.t=tuple(ball(a) for a in (v,x,y,xx,xy,yy))
    def __add__(a,b): b=j2(b); return J2(*[p+q for p,q in zip(a.t,b.t)])
    __radd__=__add__
    def __neg__(a): return J2(*[-p for p in a.t])
    def __sub__(a,b): return a+(-j2(b))
    def __rsub__(a,b): return j2(b)+(-a)
    def __mul__(a,b):
        if not isinstance(b,J2): return J2(*[p*b for p in a.t])
        a0,ax,ay,axx,axy,ayy=a.t;b0,bx,by,bxx,bxy,byy=b.t
        return J2(a0*b0,a0*bx+ax*b0,a0*by+ay*b0,a0*bxx+2.0*(ax*bx)+axx*b0,a0*bxy+ax*by+ay*bx+axy*b0,a0*byy+2.0*(ay*by)+ayy*b0)
    __rmul__=__mul__
    def comp(a,f0,f1,f2):
        v,x,y,xx,xy,yy=a.t; return J2(f0,f1*x,f1*y,f2*x*x+f1*xx,f2*x*y+f1*xy,f2*y*y+f1*yy)
    def inv(a): i=a.t[0].inv(); return a.comp(i,-(i*i),2.0*(i*i*i))
    def log(a): i=a.t[0].inv(); return a.comp(blog(a.t[0]),i,-(i*i))
    def exp(a): e=bexp(a.t[0]); return a.comp(e,e,e)
    def __truediv__(a,b): return a*j2(b).inv()
    def __rtruediv__(a,b): return j2(b)*a.inv()
def j2(x): return x if isinstance(x,J2) else J2(x)
def mpball(v): v=mp.mpf(v);return B(float(v),abs(float(v))*4*U)
LN2=mpball(mp.log(2));PI2=mpball(mp.pi**2);LI=mpball(mp.pi**2/12-mp.log(2)**2/2);Z3=mpball(mp.zeta(3))
def Dlow_scaled(s,om):
    """s^2 D_low and s^2 D_app as functions of s=mu+b and om=mu/s (mu=s om, b=s(1-om))"""
    th=1-om; mu=s*om; b=s*th; be=b*0.5; m=1+mu; X=2+mu; eps=mu/(2*m) if isinstance(mu,J2) else mu/(2.0*m); n0=(1-eps)*0.5
    im=1/m; iX=1/X
    LX=(X*im).log() if isinstance(s,J2) else blog(X*im)
    M=0.5823; L2=LX*iX; L3=(im-LX)*iX*0.5; L1=LI-1.3863*mu*iX*0.5-m*L2; c=2.0*eps+2.0*be
    Sh=m*m*( be*(th*0.5)*(LX-iX-2.0*be*L1+2.0*M*be*be) + om*(im*im*iX*0.5-2.0*be*L3+2.0*0.0555*be*be) + th*n0*(im*iX-c*L2+c*c*(0.5*M)) )
    N=1-be*(1-m*LX)+m*be*be*(LX-LI)-m*be*be*be*(0.5*0.0901)-mu*(1+be)*iX+m*mu*(1+be)*(be*L2-be*be*(0.5*M))-b*n0*m*(LX*im+mu*0.9635)
    Qll=n0*(PI2/6.0+4.0*Z3*mu+mu*mu*(PI2/3.0))
    T=s*(4.0*iX-b*Qll)+N*N/Sh
    pw=(2.0*eps*(X.log() if isinstance(s,J2) else blog(X))); pw=pw.exp() if isinstance(s,J2) else bexp(pw)
    G=1-b*n0*m*pw*(1-LN2); K=2-(m.log() if isinstance(s,J2) else blog(m))-b*n0*m*pw*(4-2*LN2-PI2/6.0)
    dl=(s*K+T*G); dl=dl*dl+PI2*(s*G)*(s*G)
    hh=om*im*0.25+th*0.25; ih=1/hh
    da=(1+2.0*eps+b*LN2-2.0*eps*(om*im*0.5)*ih)*ih*ih
    return dl,da,N,G,K,T
def corner_check(eps0=1.0/401,C=16.0,smax=1.01):
    """D_low - D_app >= -C for 0<b<=1, 0<eps<=eps0. Returns (ok, worst lower bound, number of boxes)"""
    mu0=2*eps0/(1-2*eps0)*(1+1e-12)
    # box A: s in [0,s0], F=s^2(D_low-D_app) vanishes to second order at s=0 (symbolic check), so F/s^2 = F_ss/2 at an intermediate point
    s0=0.004;n=100;e=np.linspace(0,1,n+1);om=hull(e[:-1],e[1:]);S=hull(np.zeros(n),np.full(n,s0));one=ball(np.ones(n))
    dl,da,N,G,K,T=Dlow_scaled(J2(S,one),J2(om,0.0,one)); F=dl-da
    w=[(F.t[3]*0.5).lo().min()]; pos=min(N.t[0].lo().min(),G.t[0].lo().min(),K.t[0].lo().min(),T.t[0].lo().min()); cnt=n
    a=[];b=[];c=[];d=[]; s=s0
    while s<smax:
        s1=s*1.06; top=min(1.0,mu0/s); k=30
        g=np.linspace(0,top,k+1); a+=[s]*k;b+=[s1]*k;c+=list(g[:-1]);d+=list(g[1:]); s=s1
    a,b,c,d=map(np.array,(a,b,c,d)); cs=(a+b)/2;co=(c+d)/2; one=ball(np.ones(len(a)))
    Fc=Dlow_scaled(J2(ball(cs),one),J2(ball(co),0.0,one)); Fc=(Fc[0]-Fc[1]).t
    bx=Dlow_scaled(J2(hull(a,b),one),J2(hull(c,d),0.0,one)); Fb=(bx[0]-bx[1]).t
    rs=(b-a)/2*(1+1e-10);ro=(d-c)/2*(1+1e-10)
    low=Fc[0].lo()-(Fc[1].mag()*rs+Fc[2].mag()*ro+0.5*(Fb[3].mag()*rs*rs+2*Fb[4].mag()*rs*ro+Fb[5].mag()*ro*ro))*(1+1e-10)
    low=np.where(low<0,low/a**2,low/b**2)*(1+1e-10)
    w.append(low.min()); pos=min(pos,min(q.t[0].lo().min() for q in bx[2:])); cnt+=len(a)
    return (min(w)>=-C and pos>0),min(w),pos,cnt,w
E
cat > dev/t9.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import time
from core import *
exec(open(sys.argv[1]+'/corner.py').read())
import t8
for eps,b in ((1/500,.3),(1/1000,.002),(.01,.7)):
    mu=2*eps/(1-2*eps);r=Dlow_scaled(ball([mu+b]),ball([mu/(mu+b)]));s2=(mu+b)**2
    print(r[0].c/s2,t8.Dlow(eps,b)[0],r[1].c/s2,t8.Dapp(eps,b))
t=time.time();print(corner_check(),time.time()-t)
E
python3 -I dev/t9.py dev

description:
Write and run the rigorous large-d corner check
````

### TOOL RESULT  2026-12-26T23:59:10

````
Exit code 1
Sat Dec 26 23:59:09 UTC 2026
[197.45114442] 197.45125617548092 [209.80590218] 209.80590218318713
[1001372.55488831] 1001372.5548885113 [1001386.29436112] 1001386.2943611199
[33.8133329] 33.813486879709714 [46.42258998] 46.42258997780404
Traceback (most recent call last):
  File "/WORK/PC-9009180/dev/t9.py", line 8, in <module>
    t=time.time();print(corner_check(),time.time()-t)
                        ^^^^^^^^^^^^^^
  File "<string>", line 46, in corner_check
  File "<string>", line 30, in Dlow_scaled
  File "/WORK/PC-9009180/dev/core.py", line 12, in __sub__
    def __sub__(a,b): return a+(-ball(b))
                                 ^^^^^^^
  File "/WORK/PC-9009180/dev/core.py", line 29, in ball
    return B(np.asarray(x,float),0.0)      # floats and small integers are exact
             ^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'J2'
````

### TOOL CALL Bash  2026-12-26T23:59:15

````
command:
cd /WORK/PC-9009180; python3 - <<'E'
s=open('dev/core.py').read()
s=s.replace("""    def __add__(a,b):
        b=ball(b)""","""    def __add__(a,b):
        if hasattr(b,'t'): return NotImplemented      # leave jets to their own class
        b=ball(b)""").replace("    def __sub__(a,b): return a+(-ball(b))","    def __sub__(a,b): return NotImplemented if hasattr(b,'t') else a+(-ball(b))").replace("""    def __mul__(a,b):
        b=ball(b)""","""    def __mul__(a,b):
        if hasattr(b,'t'): return NotImplemented
        b=ball(b)""").replace("    def __truediv__(a,b): return a*ball(b).inv()","    def __truediv__(a,b): return NotImplemented if hasattr(b,'t') else a*ball(b).inv()")
open('dev/core.py','w').write(s)
E
python3 -I dev/t9.py dev

description:
Fix operator dispatch and rerun corner check
````

### TOOL RESULT  2026-12-26T23:59:16

````
[197.45114442] 197.45125617548092 [209.80590218] 209.80590218318713
[1001372.55488831] 1001372.5548885113 [1001386.29436112] 1001386.2943611199
[33.8133329] 33.813486879709714 [46.42258998] 46.42258997780404
(np.False_, np.float64(-35.71269184088934), np.float64(0.5102482074700615), 2950, [np.float64(-35.71269184088934), np.float64(-18.844609384720137)]) 0.4474008083343506
````

### TOOL CALL Bash  2026-12-26T23:59:21

````
command:
cd /WORK/PC-9009180; for a in "0.004;n=400 1.03 60" "0.001;n=400 1.04 50" "0.0003;n=600 1.03 80"; do set -- $a; sed "s/s0=0.004;n=100/s0=$1/; s/s1=s\*1.06/s1=s*$2/; s/k=30/k=$3/" dev/corner.py > /tmp/c_$$.py; sed "s#sys.argv\[1\]+'/corner.py'#sys.argv[2]#" dev/t9.py > dev/t9b.py; python3 -I dev/t9b.py dev /tmp/c_$$.py | tail -1; done; rm /tmp/c_$$.py

description:
Compare corner check subdivisions
````

### TOOL RESULT  2026-12-26T23:59:28

````
(np.False_, np.float64(-21.848755339964367), np.float64(0.5020357102060748), 11680, [np.float64(-21.848755339964367), np.float64(-14.98343818788462)]) 1.5847570896148682
(np.False_, np.float64(-17.906334473473613), np.float64(0.5019557764931839), 9250, [np.float64(-17.906334473473613), np.float64(-17.722948254739467)]) 1.2437994480133057
(np.False_, np.float64(-17.19910310493943), np.float64(0.5110211346932018), 22600, [np.float64(-16.02611319881882), np.float64(-17.19910310493943)]) 2.9885127544403076
````

### TOOL CALL Bash  2026-12-26T23:59:56

````
command:
cd /WORK/PC-9009180; sed -i 's/s0=0.004;n=100/s0=0.0004;n=700/; s/s1=s\*1.06/s1=s*1.025/; s/k=30/k=60/; s/C=16.0/C=17.0/' dev/corner.py; python3 -I dev/t9.py dev | tail -1
cat > dev/tail.py <<'E'
def sqrtb(a):
    lo=np.sqrt(np.maximum(a.lo(),0))*(1-4*U);hi=np.sqrt(a.hi())*(1+4*U);return hull(lo,hi)
def atanb(a): return mpfun(mp.atan,a)
def tail_D(P,idx,delta,sig0,N=80,dcell=False):
    """two-sided bound for D at b=1/(n0 delta) from the horizon series in sigma=n0 b s and the WKB energy.
       delta: ball array. sig0: array. returns (lo,hi) of D"""
    M=len(idx); K1,K2=P.tt; k1=take(K1,idx);k2=take(K2,idx); lam=P.lam[idx]
    K=Ser(M,N); dp=ball(np.ones(M)); 
    for k in range(N):
        t=k1[k]*dp
        if k>=1: t=t+k2[k]*dp*delta          # K2_k = V_{k-1}
        K.set(k,t); dp=dp*delta
    c=Ser(M,N+1);A=Ser(M,N+1);c.c[:,1]=1;A.c[:,0]=1; ld=lam*delta
    for n in range(1,N):
        c.set(n+1,-(ld*c[n]*float(n)+conv(K,c,n))/float(n*(n+1)))
        A.set(n+1,-(ld*A[n]*float(n)+conv(K,A,n)-(c[n+1]*float(2*n+1)+ld*c[n]))/float(n*(n+1)))
    r=2.2*np.maximum(sig0,9.0); dr=delta.mag()*r*(1+1e-12)
    if not np.all(dr<2.2): raise ValueError('delta r')
    Kr=(bexp(2.0*P.eps[idx]*ball(dr))).hi()*(2+dr/2-np.where(dr>1e-3,(dr/2)/np.tan(np.maximum(dr,1e-3)/2),1-dr*dr/12*1.01))*(1+1e-10)+dr*delta.mag()*7.0/(1-dr/2.6)*(1+1e-10)
    th=ld.hi()*r/(N+1)+r*Kr/(N*(N+1.0))
    if not np.all(th<0.9): raise ValueError('tail series %g'%th.max())
    C1=np.zeros(M);C2=np.zeros(M)
    for m in range(N+1):
        C1=np.maximum(C1,(abs(c.c[:,m])+c.e[:,m])*r**m*(1+1e-12));C2=np.maximum(C2,(abs(A.c[:,m])+A.e[:,m])*r**m*(1+1e-12))
    C2=np.maximum(C2,C1*((2*N+1)+r)/(N*(N+1.0))/(1-th)*(1+1e-12))
    def ev(s):
        h=abs(s);g0,g1=geom(h/r*(1+1e-14),N+1);sb=ball(s)
        x1=horner(c,N+1,sb);d1=dhorner(c,N+1,sb);xa=horner(A,N+1,sb);da=dhorner(A,N+1,sb)
        x1=B(x1.c,x1.e+C1*g0);d1=B(d1.c,d1.e+C1*g1/r*(1+1e-14));xa=B(xa.c,xa.e+C2*g0);da=B(da.c,da.e+C2*g1/r*(1+1e-14))
        ls=blog(ball(h)); return x1,d1,xa-ls*x1,da-(ls*d1+x1/sb)
    def quo(y):    # (e^y-1)/y on a ball of nonnegative y, increasing
        f=lambda v:mp.mpf(1) if v<=0 else mp.expm1(v)/v
        lo=[float(f(mp.mpf(float(v)))) for v in np.maximum(y.lo(),0)];hi=[float(f(mp.mpf(float(v)))) for v in y.hi()]
        return hull(np.array(lo)*(1-4*U),np.array(hi)*(1+4*U))
    # exterior log derivative at sigma=-9: S-m <= v <= S
    y=delta*9.0; q=quo(y); S=sqrtb(bexp(lam*y)/(9.0*q)); mm=delta*(lam*0.25+0.05)+(bexp(y)/q)/36.0
    v=hull((S-mm).lo(),S.hi())
    x1,d1,xl,dl=ev(np.full(M,-9.0)); tau=(dl-v*xl)/(v*x1-d1)
    x1,d1,xl,dl=ev(sig0); xu=xl+tau*x1; du=dl+tau*d1
    y=delta*ball(sig0); q=quo(y); s0b=ball(sig0)
    if not np.all(y.hi()<P.sX[idx].lo()): raise ValueError('sigma0 beyond X')
    # Q = delta E/khat, khat=1-e^{-y}: delta/khat = e^y/(sig0*q)
    Q=bexp((1-lam)*y)/(s0b*q); Mh=bexp(lam*y)*sqrtb(Q); m1=ld*0.25-1/(4.0*s0b*q); iq=1/Q
    fu=du+m1*xu; f1=d1+m1*x1
    En=Mh*(xu*xu+fu*fu*iq+PI2*(x1*x1+f1*f1*iq))
    # integral of |M_zz/M|+V/Q along the way to X
    t0=y*q; tX=P.X[idx]-1; rt0=sqrtb(t0+(1e-300)); rtX=sqrtb(tX); sd=sqrtb(delta)
    pA=0.375*(1/sqrtb(s0b*q))                        # sqrt(delta)*(3/8)/sqrt(t0)
    if not dcell: pA=pA-0.375*sd/rtX
    at0=atanb(rt0) if not dcell else ball(np.zeros(M)); V=np.minimum(0.5,(2.0*P.mu[idx]).hi())
    pB=sd*(2-lam)*0.25*(atanb(rtX)-at0); pC=sd*(0.1875*lam*lam+V)*2.0*((rtX-atanb(rtX))-((rt0-at0) if not dcell else 0.0))
    w=np.maximum((pA+pB+pC).hi(),0); Eh=(ball(En.hi())*bexp(ball(w))).hi()
    pi2=(4*PI2).lo(); disc=sqrtb(ball(Eh)*ball(Eh)-pi2); hi=((ball(Eh)+disc)*0.5).hi(); lo=np.maximum((4*PI2/ (2.0*(ball(Eh)+disc))).lo(),0)
    X=P.X[idx];sX=P.sX[idx]; MX=bexp(lam*sX)*sqrtb(bexp(-(lam*sX))/(1-1/X))   # M(X)^2/sqrt(delta)
    pre=P.lam[idx]*bexp((1+lam)*sX)*0.5; pre=pre*pre/MX                       # D = pre*delta^(3/2)*|psi|^2
    return pre*ball(lo),pre*ball(hi),En
def tail_tables(P,N=80):
    K1,K2=frob_tables(P,N); T=Ser(len(P.eps.c),N); i=1/P.n0
    for k in range(N): T.set(k,K1[k]*i)
    P.tt=(T,K2)
E
cat > dev/t10.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import time
from core import *; import fl
exec(open(sys.argv[1]+'/corner.py').read());exec(open(sys.argv[1]+'/tail.py').read())
ds=[4,10,45,46];P=Par.dims(ds);tail_tables(P)
us=[14.,16.,18.,30.,60.,100.]
idx=np.repeat(np.arange(4),len(us));u=np.tile(us,4);b=ball(u*u);de=1/(P.n0[idx]*b)
sg=np.minimum(36.,0.5/de.hi())
t=time.time();lo,hi,En=tail_D(P,idx,de,sg);print(time.time()-t)
sc=de*sqrtb(de);lo=(lo*sc).lo();hi=(hi*sc).hi()
ref=fl.D(P.eps.c[idx],b.c,s0=-24,NF=120,N=45).real
for i in range(len(idx)): print(ds[idx[i]],u[i],'D u^3 in [%.4f, %.4f]'%(lo[i]*u[i]**3,hi[i]*u[i]**3),'float %.4f'%(ref[i]*u[i]**3),'En/2pi %.5f +- %.1e'%(En.c[i]/2/np.pi,En.e[i]))
# last cell
idx=np.arange(4);dm=(1/(P.n0*ball(1e4))).hi();lo,hi,En=tail_D(P,idx,hull(np.zeros(4),dm),np.full(4,4.0),dcell=True)
print('cell u>100: D u^3 <=',(hi*(1/(P.n0*sqrtb(P.n0)))).hi(),En.c/2/np.pi,En.e)
E
python3 -I dev/t10.py dev

description:
Write two-sided large-momentum tail bound and test it
````

### TOOL RESULT  2026-12-26T23:59:59

````
(np.False_, np.float64(-17.587153089717866), np.float64(0.5059235723179851), 19780, [np.float64(-15.825012649761641), np.float64(-17.587153089717866)]) 2.649038791656494
0.04038262367248535
4 14.0 D u^3 in [9.5385, 21.5060] float 14.3013 En/2pi 1.00000 +- 7.1e-03
4 16.0 D u^3 in [9.3852, 21.8573] float 14.3063 En/2pi 1.00000 +- 6.9e-03
4 18.0 D u^3 in [9.3261, 21.9960] float 14.3097 En/2pi 1.00000 +- 6.7e-03
4 30.0 D u^3 in [9.3820, 21.8649] float 15.9039 En/2pi 1.00000 +- 6.4e-03
4 60.0 D u^3 in [9.6106, 21.3447] float 1927427304518420737335761180760735744.0000 En/2pi 1.00000 +- 6.2e-03
4 100.0 D u^3 in [9.7433, 21.0541] float 2281302387409180587488798679931344646128160476020221097300884619775002898428067840.0000 En/2pi 1.00000 +- 6.2e-03
10 14.0 D u^3 in [12.0048, 23.0273] float 16.6442 En/2pi 1.00000 +- 6.5e-04
10 16.0 D u^3 in [11.7195, 23.5879] float 16.6401 En/2pi 1.00000 +- 1.8e-03
10 18.0 D u^3 in [11.5731, 23.8864] float 16.6372 En/2pi 1.00000 +- 2.9e-03
10 30.0 D u^3 in [11.3897, 24.2708] float 1912.9696 En/2pi 1.00000 +- 5.1e-03
10 60.0 D u^3 in [11.4369, 24.1708] float 54572169422124538754523545838026752.0000 En/2pi 1.00000 +- 5.9e-03
10 100.0 D u^3 in [11.4885, 24.0623] float 1030368043525607917938432646097132121310781088091157721792000503021603014494321115136.0000 En/2pi 1.00000 +- 6.1e-03
45 14.0 D u^3 in [13.5427, 22.7105] float 17.5766 En/2pi 1.00000 +- 3.3e-03
45 16.0 D u^3 in [13.1922, 23.3140] float 17.5675 En/2pi 1.00000 +- 1.1e-03
45 18.0 D u^3 in [12.9710, 23.7117] float 17.5611 En/2pi 1.00000 +- 1.3e-03
45 30.0 D u^3 in [12.4962, 24.6124] float 513.7831 En/2pi 1.00000 +- 4.6e-03
45 60.0 D u^3 in [12.3134, 24.9779] float 92510254500787221489452879431335936.0000 En/2pi 1.00000 +- 5.8e-03
45 100.0 D u^3 in [12.2704, 25.0654] float 2007619714397410313445797997804737555788254145403241784564931153043808610392717674938368.0000 En/2pi 1.00000 +- 6.0e-03
46 14.0 D u^3 in [13.5510, 22.7102] float 17.5819 En/2pi 1.00000 +- 3.3e-03
46 16.0 D u^3 in [13.2000, 23.3140] float 17.5728 En/2pi 1.00000 +- 1.1e-03
46 18.0 D u^3 in [12.9785, 23.7120] float 17.5665 En/2pi 1.00000 +- 1.2e-03
46 30.0 D u^3 in [12.5022, 24.6153] float 486.5420 En/2pi 1.00000 +- 4.6e-03
46 60.0 D u^3 in [12.3182, 24.9830] float 44556459844326212235170290541264896.0000 En/2pi 1.00000 +- 5.8e-03
46 100.0 D u^3 in [12.2747, 25.0714] float 2079948249469883108680577368640266086938946238220383386342912223386458277568745207496704.0000 En/2pi 1.00000 +- 6.0e-03
cell u>100: D u^3 <= [28.31182984 33.13157584 34.93337943 34.94399752] [1.00025752 1.0002576  1.00025762 1.00025762] [0.09091026 0.15470089 0.18026824 0.18041466]
````

### TOOL CALL Bash  2026-12-27T00:01:14

````
command:
cd /WORK/PC-9009180; date -u; sed -i 's/s1=s\*1.025/s1=s*1.02/; s/k=60/k=80/' dev/corner.py
cat > dev/head.py <<'E'
#!/usr/bin/env python3
"""Certificate for: R_0 < Delta R for 4 <= d <= 45 and R_0 > Delta R for every integer d >= 46.
Run:  python3 -I verify.py        (numpy, scipy, sympy, mpmath, about one minute on one core)
The statements and lemma numbers refer to proof.md. All inequalities that enter the proof are checked in
ball arithmetic: every number is a centre with a radius, and every operation adds a bound for its rounding error.
exp, log and atan come from mpmath with 30 digits and are widened."""
import sys, time
E
cat > dev/main.py <<'E'
# ================= claim 1: exact reformulation ====================================================
def claim1():
    import sympy as sp
    x,mu,Be,b=sp.symbols('x mu beta b',positive=True)
    lam=1/(1+mu);X=2+mu;eps=(1-lam)/2;c=(1-eps)/(2*lam);n0=(1-eps)/2;m=1+mu
    d=lambda F:x*sp.diff(F,x)-lam*Be*sp.diff(F,Be)              # d/ds with s=log x and beta=b x^(-lam)
    z=lambda e:sp.simplify(sp.together(e))==0
    ok=[z(X-1-1/lam)]
    w=1/(1+Be);g=1-w;kap=1/x-1
    # the original equation in s: Z''=a1 Z'+a0 Z
    F=c*w-w**2/2;p=w**2*kap
    a1=1/(1-x)-2*lam*g;a0=lam*Be*(c-w)/kap
    ok+=[z(d(p)+p*a1),z(d(F)-p*a0)]
    P=kap*(x+mu)**2/(X-x)**2;bW=n0*Be*(x+mu)**2/(X-x)**2
    A=w**2*(1+Be*(X-x)/(x+mu));Q=-4*w**2*kap*(1-x)/(x+mu)       # f=(1+b)(A Z+Q Z')
    C=P*(d(A)+Q*a0);D=P*(A+d(Q)+Q*a1)                           # P f'=(1+b)(C Z+D Z')
    ok+=[z(d(C)+D*a0-bW*A),z(C+d(D)+D*a1-bW*Q)]                 # (P f')'=b W f
    ok+=[z(A.subs(x,X)-w**2),z(Q.subs(x,X)+w**2/(1-eps)),z(A.subs(x,1)*(1+Be)-1),z(Q.subs(x,1))]
    ok+=[z(1/(x*P)-1/(1-x)-4*m/(x+mu)**2)]
    y0=(x+mu)/(X-x);L=2*x*m/((x+mu)*(X-x));V=2*mu*x/(x+mu)**2
    f,ph=sp.symbols('f phi')                                    # chi=phi/y0, phi=P f'
    chi=ph/y0;c1=bW*f/y0-L*chi;c2=d(bW/y0)*f+bW/y0*ph/P-d(L)*chi-L*c1
    ok+=[z(d(y0)/y0-L),z(c2+lam*c1+(V-n0*Be/kap)*chi)]
    # y=y0 f: kap y''=... with v=2(X-1)/X^2
    v=2*(X-1)*x/(X-x)**2; ok+=[z(d(kap*d(y0))+v*y0)]
    # integration by parts used for the trial function (Lemma 6), and F=O(s^2) in the corner box
    be=sp.symbols('be',positive=True)
    ok+=[z((sp.diff(x**(2*be)*mu*x/(x+mu),x)-x**(2*be)*(2*be*mu/(x+mu)+mu**2/(x+mu)**2))/x**(2*be)),
         z(sp.diff((1-x)/(X-x)**2,x)+(mu+x)/(X-x)**3)]
    s,om=sp.symbols('s om',positive=True);M,LI_,z3,k1,k2,k3=sp.symbols('M LI z3 k1 k2 k3')
    mu_=s*om;b_=s*(1-om);b2=b_/2;m=1+mu_;X=2+mu_;ep=mu_/(2*m);n0=(1-ep)/2;LX=sp.log(X/m);L2=LX/X;L3=(1/m-LX)/(2*X);L1=LI_-k1*mu_/X-m*L2;cc=2*ep+2*b2
    Sh=m**2*(b2*(1-om)/2*(LX-1/X-2*b2*L1+2*M*b2**2)+om*(1/(2*m**2*X)-2*b2*L3+k2*b2**2)+(1-om)*n0*(1/(m*X)-cc*L2+cc**2*M/2))
    N=1-b2*(1-m*LX)+m*b2**2*(LX-LI_)-m*b2**3*k3-mu_*(1+b2)/X+m*mu_*(1+b2)*(b2*L2-b2**2*M/2)-b_*n0*m*(LX/m+mu_*sp.Symbol('k4'))
    T=s*(4/X-b_*n0*(sp.pi**2/6+4*z3*mu_+mu_**2*sp.pi**2/3))+N**2/Sh
    G=1-b_*n0*m*X**(2*ep)*(1-sp.log(2));K=2-sp.log(m)-b_*n0*m*X**(2*ep)*(4-2*sp.log(2)-sp.pi**2/6)
    hh=om/(4*m)+(1-om)/4;F=(s*K+T*G)**2+sp.pi**2*s**2*G**2-(1+2*ep+b_*sp.log(2)-2*ep*om/(2*m)/hh)/hh**2
    ok+=[z(F.subs(s,0)),z(sp.expand_log(sp.diff(F,s).subs(s,0),force=True))]
    return all(ok),len(ok)
def original_D(d,u):
    """independent floating point value: the original equation for Z, integrated along a path that passes the horizon
    in the upper half plane, normalised with the conserved Wronskian"""
    from scipy.integrate import solve_ivp
    e=1/d;lam=1-2*e;c=(1-e)/(2*lam);b=u*u;X=1+1/lam
    w=lambda x:x**lam/(x**lam+b)
    def rhs(x,Y): W=w(x);return np.array([Y[1]/((1-x)*W*W),lam*W*(1-W)*(c-W)/x*Y[0]])
    s0=-34.0;x0=math.exp(s0);Y=np.array([1.0+0j,c*w(x0)-w(x0)**2/2])
    kw=dict(method='DOP853',rtol=1e-12,atol=1e-200)
    r=solve_ivp(lambda s,Y:rhs(np.exp(s),Y)*np.exp(s),(s0,math.log(0.5)),Y,**kw);Y=r.y[:,-1]
    Y=Y/abs(Y[0]);kw['atol']=1e-14
    pth=lambda a:1+0.5*np.exp(1j*(math.pi-a)); r=solve_ivp(lambda a,Y:rhs(pth(a),Y)*(-0.5j*np.exp(1j*(math.pi-a))),(0,math.pi),Y,**kw);Y=r.y[:,-1]
    r=solve_ivp(lambda x,Y:rhs(x+0j,Y),(1.5,X),Y,**kw);Z,q=r.y[:,-1];W=w(X);dZ=q/((1-X)*W*W)
    return (1+b)**2*W**4*abs(Z-X*dZ/(1-e))**2*math.pi/(1+b)**2/abs((np.conj(Z)*q).imag)
# ================= claim 2: quadrature error =======================================================
H=mp.mpf(22)/100
def claim2():
    """constants of Lemmas 3 to 5. Everything here is elementary, the numbers are recomputed with upward slack"""
    ok=[];up=lambda v:float(v)*(1+1e-9)
    # J(eps)=sqrt(n0) int_1^X x^(eps-1)(x-1)^(-1/2)dx <= sqrt(n0) X^eps 2 atan sqrt(X-1), on cells of eps
    g=np.linspace(0,0.25,2001);J=0
    for a,b in zip(g[:-1],g[1:]):
        X=2+2*b/(1-2*b);J=max(J,math.sqrt((1-a)/2)*X**b*2*math.atan(math.sqrt(X-1)))
    J=up(J);ok.append(J<=1.55);J=1.55
    qmax=0.5*(9/7)**2;kG=qmax/(1-qmax/8);ok.append(kG/8<0.1153)                  # |G-1|<=kG B t
    gmin=1-kG/8;Gm=1+kG/8;k1=4/8/gmin**2+kG/8*(1+Gm)/gmin**2                       # |K/G+log t|<=k1
    Kh=Gm*k1;fl=1+kG/8*(k1+1);pq=0.375*(8/9)**2/8;eK=up(math.sqrt(Kh**2+fl**2/pq));ok.append(eK<=6.46)
    cp=0.375;e1=math.sin(1);sec=1/math.cos(1)
    # real bounds for tau on B>=1
    I34=4*2*(1-.5**.5)-4*(2/3)*(1-.5**1.5)+.4*(1-.5**2.5)                          # int_{1/2}^1 (2-x)^2 x^(-1/2) dx
    cplus=up(2*(8/3)*I34/0.5-math.log(2)-1.5+8/3);c=4/3;cminus=up(math.log(4)+0.5*(16/9)*(2+2*c+c*c)/4)
    ok+= [cplus<=10.7,cminus<=2.85]
    # region B>=1
    M=eK+math.pi+sec*(5/3)*(cplus+cminus+math.log(4))+cplus+math.log(2)
    Ex=math.sqrt((4.5**2*1.0)/9+ (1.5+4*4.5/3)**2/0.375)                           # |chi|<=1.5 sqrt(B) M, |chi'|<=7.5 B M
    D2=16*(Ex*math.sqrt(1.5)*math.exp(0.24))**2*M*M*math.exp(2*J)
    # region B<=1
    kk=eK*math.exp(e1*J);tk=sec*(5/3)*math.exp(e1*J);t4=max(cplus-math.log(4),cminus+math.log(4))
    A0=kk+(sec*(5/3)*(cminus+math.log(4))+t4+math.log(8)+math.pi)*math.exp(e1*J)
    cs=1/((3/8)*0.5**.5/3)-math.log(2)+4
    N=lambda mu:sec*(D2+2*A0**2+2*tk**2*(4/3)*(4/mu)**1.5*math.sqrt(cs))
    Nmax=up(max(N(2*e/(1-2*e)) for e in (1/400,1/4)));ok.append(Nmax<=1.5e9)
    err=float(2*mp.mpf('1.5e9')/(mp.exp(2*mp.pi/H)-1))*(1+1e-9)
    return all(ok),err,Nmax
# ================= claims 3 and 4: sums ============================================================
def nodes(n0,n1):
    n=np.arange(n0,n1+1);u=[mp.log1p(mp.exp(H*int(k))) for k in n];w=[H/(1+mp.exp(-H*int(k))) for k in n]
    f=lambda L:B(np.array([float(v) for v in L]),np.array([abs(float(v))*4*U for v in L]))
    return n,f(u),f(w)
def bsum(x,idx,M,lower):
    """directed sum of the ball array x over the points of each dimension"""
    v=x.lo() if lower else x.hi(); out=np.zeros(M);a=np.zeros(M);k=np.bincount(idx,minlength=M).max()
    np.add.at(out,idx,v);np.add.at(a,idx,abs(v)); s=(k+2)*2*U*a+1e-280
    return out-s if lower else out+s
def certify(ds,upper,pi_factor=1.0):
    """enclosure (lower, upper) of R_0/Delta R for the dimensions ds. upper=False: only lower bounds, tails dropped"""
    P=Par.dims(ds);M=len(ds);vlo=-12 if upper else -13;n0=int(vlo/0.22);umax=16.0 if upper else 6.3
    n,u,w=nodes(n0,80);k=u.c<=umax;n,u,w=n[k],u[k],w[k];b=u*u
    lo=np.zeros(M);hi=np.zeros(M)
    groups=[(GRID,34,60,(b.c<=1)),(GRID2,34,64,(b.c>1)&(b.c<=40)),(GRID3,42,92,(b.c>40))]
    for gr,N,NF,sel in groups:
        j=np.nonzero(sel)[0]
        if len(j)==0: continue
        tab=ext_tables(P,gr,N);ft=frob_tables(P,NF)
        I=np.repeat(np.arange(M),len(j));Jn=np.tile(j,M)
        for a in range(0,len(I),4000):
            i=I[a:a+4000];q=Jn[a:a+4000];D,U_,G_=Dball(P,tab,ft,i,b[q],NF,N,gr[-1])
            if pi_factor!=1.0: D=U_*U_+(PI2*pi_factor)*G_*G_        # only for the negative control
            t=D*w[q];lo+=bsum(t,i,M,True);hi+=bsum(t,i,M,False)
    if upper:
        # small u: D(b)<=D(0) for b<=1 (Lemma 7), and D>=D_low at fifty more nodes
        D0=4.0/P.mu+2-blog(1+P.mu);D0=D0*D0+PI2
        hi+=(D0*float(H*mp.exp(H*(n0-1))/(1-mp.exp(-H))*(1+mp.mpf('1e-12')))).hi()
        ns,us,ws=nodes(n0-50,n0-1);I=np.repeat(np.arange(M),50);q=np.tile(np.arange(50),M);bb=us[q]*us[q];mu=P.mu[I]
        r=Dlow_scaled(mu+bb,mu/(mu+bb));ok=(r[2].lo()>0)&(r[3].lo()>0)&(r[4].lo()>0)&(r[5].lo()>0)
        t=r[0]/((mu+bb)*(mu+bb))*ws[q];lo+=bsum(B(np.where(ok,t.lo(),0.0)),I,M,True)
        # large u: 16<u<=100 at the nodes, the rest with one enclosure for all b>=10^4
        n2,u2,w2=nodes(n[-1]+1,int(100/0.22));tail_tables(P);I=np.repeat(np.arange(M),len(n2));q=np.tile(np.arange(len(n2)),M)
        for a in range(0,len(I),4000):
            i=I[a:a+4000];j=q[a:a+4000];de=1/(P.n0[i]*u2[j]*u2[j]);l,h,_=tail_D(P,i,de,np.minimum(36.0,0.5/de.hi()))
            sc=de*sqrtb(de)*w2[j];lo+=bsum(l*sc,i,M,True);hi+=bsum(h*sc,i,M,False)
        ul=u2.lo()[-1];vl=float(H)*n2[-1];dm=(1/(P.n0*ball(ul*ul*(1-1e-12)))).hi()
        l,h,_=tail_D(P,np.arange(M),hull(np.zeros(M),dm),np.full(M,4.0),dcell=True)
        hi+=(h/(P.n0*sqrtb(P.n0))).hi()/(2*vl*vl)*(1+1e-9)          # u>=v and sum_{n>n1} h v_n^-3 <= 1/(2 v_n1^2)
    e=P.eps;pre=e*sqrtb(e)*P.lam/((1-e)*(1-e))/(sqrtb(ball(2.0))*mpball(mp.pi))
    return (pre*(ball(lo)-QERR)).lo(),(pre*(ball(hi)+QERR)).hi() if upper else None,P
def main():
    global QERR
    t0=time.time();res={}
    def out(n,ok,txt): res[n]=bool(ok);print('CLAIM %s: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',txt,time.time()-t0),flush=True)
    ok,k=claim1()
    ds=[4,7,20,45,46,300];us=[0.03,0.3,1.0,2.5];P=Par.dims(ds);wr=0;ins=True
    for gr,N,NF,uu in ((GRID,34,60,us[:3]),(GRID2,34,64,us[3:])):
        i=np.repeat(np.arange(len(ds)),len(uu));uv=np.tile(uu,len(ds));D,_,_=Dball(P,ext_tables(P,gr,N),frob_tables(P,NF),i,ball(uv)*ball(uv),NF,N,gr[-1])
        for a in range(len(i)): wr=max(wr,abs(original_D(ds[i[a]],uv[a])/D.c[a]-1))
    out(1,ok and wr<1e-7,'exact map to an equation linear in b: %d symbolic identities, original equation agrees at 24 points to %.1e'%(k,wr))
    ok,QERR,Nm=claim2();out(2,ok,'trapezoid error of the momentum integral <= %.5f for 4<=d<=400 (step 0.22, line integral <= %.2e)'%(QERR,Nm))
    lo3,_,_=certify(list(range(46,401)),False)
    loA,hiA,P=certify(list(range(4,47)),True)
    l46=np.concatenate([[max(lo3[0],loA[-1])],lo3[1:]])
    out(3,np.all(l46>1),'R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+%.3e. smallest d*(ratio-1) for d>=47: %.4f'%(l46[0]-1,min((l46[1:]-1)*np.arange(47,401))))
    out(4,np.all(hiA[:-1]<1),'R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-%.3e, d=44: <= 1-%.3e'%(1-hiA[-2],1-hiA[-3]))
    okc,wm,pos,cnt,_=corner_check();e=1/401;need=math.pi*math.sqrt(2)*(2*math.log(2)-1-e/(1-2*e))/math.sqrt(e);loss=17+16*((1+2*e)/3+math.log(2))
    out(5,okc and loss<need*(1-1e-9),'R_0/Delta R > 1 for all d>=401: D-D_app >= %.2f on 0<b<=1 (%d boxes, bound -17 used), loss %.2f < %.2f'%(wm,cnt,loss,need))
    X=P.X;vE=bexp((P.eps-1)*P.sX)/sqrtb(P.lam);dv=ball(np.arange(4,47)-1.0);DR=vE*dv*sqrtb(dv)
    gl=np.array([(DR*ball(x)-DR).lo() for x in [loA]][0]);gh=np.array([(DR*ball(x)-DR).hi() for x in [hiA]][0])
    out(6,gl[-2]>-0.02 and gh[-2]<0 and gl[-1]>0 and gh[-1]<0.006,'R_0-Delta R in [%.5f, %.5f] at d=45 and in [%.5f, %.5f] at d=46'%(gl[-2],gh[-2],gl[-1],gh[-1]))
    # negative controls: false statements must not be certified
    bad1=certify([45],False)[0][0]>1; bad2=certify([47],False,pi_factor=0.9)[0][0]>1; bad3=corner_check(C=5.0)[0]; bad4=np.any(hiA[-1]<1)
    print('NEGATIVE CONTROL: %s  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46: all refused)'%('PASS' if not(bad1 or bad2 or bad3 or bad4) else 'FAIL'))
    good=all(res.values()) and not(bad1 or bad2 or bad3 or bad4)
    for i in (0,6,41,42): print('   d=%d ratio in [%.8f, %.8f]'%(i+4,loA[i],hiA[i]))
    print('ALL CLAIMS PASS' if good else 'NOT ALL CLAIMS PASS','%.0fs'%(time.time()-t0));sys.exit(0 if good else 1)
if __name__=='__main__': main()
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py; cd out; (time timeout 110 python3 -I verify.py) 2>&1 | tail -30

description:
Assemble the full checker and run it

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:01:38

````
Sun Dec 27 00:01:14 UTC 2026
CLAIM 1: PASS  exact map to an equation linear in b: 17 symbolic identities, original equation agrees at 24 points to 1.1e-11  [2s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 0.00118 for 4<=d<=400 (step 0.22, line integral <= 1.13e+09)  [2s]
CLAIM 3: FAIL  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+6.890e-06. smallest d*(ratio-1) for d>=47: -0.0028  [14s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.599e-05, d=44: <= 1-1.862e-04  [14s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss 33.45 < 34.15  [19s]
CLAIM 6: PASS  R_0-Delta R in [-0.01418, -0.01126] at d=45 and in [0.00106, 0.00397] at d=46  [19s]
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46: all refused)
   d=4 ratio in [0.74058609, 0.74127959]
   d=10 ratio in [0.95143415, 0.95163210]
   d=45 ratio in [0.99990435, 0.99992401]
   d=46 ratio in [1.00000689, 1.00002591]
NOT ALL CLAIMS PASS 24s

real	0m23.816s
user	0m22.061s
sys	0m1.739s
````

## ASSISTANT  2026-12-27T00:02:44

The checker now runs in 24 s. Every claim passes except claim 3, where I cut the sum for $d$ just above 46 too early. I'm raising that cutoff now.

### TOOL CALL Bash  2026-12-27T00:02:48

````
command:
cd /WORK/PC-9009180; date -u
python3 - <<'E'
s=open('dev/main.py').read()
s=s.replace("def certify(ds,upper,pi_factor=1.0):","def certify(ds,upper,pi_factor=1.0,umax=16.0):")
s=s.replace(";umax=16.0 if upper else 6.3\n","\n")
s=s.replace("lo3,_,_=certify(list(range(46,401)),False)","lo3=np.concatenate([certify(list(range(46,91)),False)[0],certify(list(range(91,401)),False,umax=6.3)[0]])")
open('dev/main.py','w').write(s)
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py; cd out; (time timeout 110 python3 -I verify.py) 2>&1 | tail -18
cd ..; python3 -I /TOOLS/list_issues.py PC-9009180 | tail -4;python3 -I /TOOLS/list_issues.py PC-9009180 --comments 9180 | cut -c1-600 | tail -15; wc -l out/verify.py dev/*.py|tail -30

description:
Fix the cutoff, rerun the checker, check public issues

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:03:13

````
Sun Dec 27 00:02:48 UTC 2026
CLAIM 1: PASS  exact map to an equation linear in b: 17 symbolic identities, original equation agrees at 24 points to 1.1e-11  [2s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 0.00118 for 4<=d<=400 (step 0.22, line integral <= 1.13e+09)  [2s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+6.890e-06. smallest d*(ratio-1) for d>=47: 0.0034  [14s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.599e-05, d=44: <= 1-1.862e-04  [14s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss 33.45 < 34.15  [18s]
CLAIM 6: PASS  R_0-Delta R in [-0.01418, -0.01126] at d=45 and in [0.00106, 0.00397] at d=46  [18s]
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46: all refused)
   d=4 ratio in [0.74058609, 0.74127959]
   d=10 ratio in [0.95143415, 0.95163210]
   d=45 ratio in [0.99990435, 0.99992401]
   d=46 ratio in [1.00000689, 1.00002591]
ALL CLAIMS PASS 24s

real	0m23.720s
user	0m22.185s
sys	0m1.518s
0 issue(s) name PC-9009180
0 issue(s) name PC-9009180
  446 out/verify.py
  168 dev/core.py
   59 dev/corner.py
   85 dev/fl.py
    7 dev/head.py
  152 dev/main.py
   30 dev/map.py
   18 dev/map2.py
    6 dev/sy.py
   17 dev/t1.py
   14 dev/t10.py
   47 dev/t2.py
   48 dev/t3.py
   11 dev/t5.py
   19 dev/t6.py
   11 dev/t6c.py
   20 dev/t7.py
   17 dev/t8.py
    8 dev/t9.py
    8 dev/t9b.py
   60 dev/tail.py
 1251 total
````

## ASSISTANT  2026-12-27T00:03:17

All claims pass. Before writing the proof I'm auditing the checker line by line against the lemmas, since the hand-derived constants carry the argument.

### TOOL CALL Bash  2026-12-27T00:03:18

````
command:
cd /WORK/PC-9009180; cat dev/core.py

description:
Read the solver for the audit
````

### TOOL RESULT  2026-12-27T00:03:18

````
import numpy as np, mpmath as mp, math
mp.mp.dps=30
U=2.0**-53; TINY=1e-290; UP=1+2.0**-48
class B:
    """ball: the true value lies in [c-e, c+e]. All operations add a bound for the rounding error."""
    __slots__=('c','e')
    def __init__(s,c,e=0.0): s.c=np.asarray(c,float); s.e=np.broadcast_to(np.asarray(e,float),s.c.shape)
    def __add__(a,b):
        if hasattr(b,'t'): return NotImplemented      # leave jets to their own class
        b=ball(b); c=a.c+b.c; return B(c,(a.e+b.e+U*abs(c))*UP+TINY)
    __radd__=__add__
    def __neg__(a): return B(-a.c,a.e)
    def __sub__(a,b): return NotImplemented if hasattr(b,'t') else a+(-ball(b))
    def __rsub__(a,b): return ball(b)+(-a)
    def __mul__(a,b):
        if hasattr(b,'t'): return NotImplemented
        b=ball(b); c=a.c*b.c; return B(c,(abs(a.c)*b.e+a.e*(abs(b.c)+b.e)+U*abs(c))*UP+TINY)
    __rmul__=__mul__
    def inv(b):
        m=abs(b.c)*(1-4*U)-b.e
        if not np.all(m>0): raise ZeroDivisionError('ball contains zero')
        c=1/b.c; return B(c,(b.e/(abs(b.c)*m)+2*U*abs(c))*UP+TINY)
    def __truediv__(a,b): return NotImplemented if hasattr(b,'t') else a*ball(b).inv()
    def __rtruediv__(a,b): return ball(b)*a.inv()
    def __getitem__(s,i): return B(s.c[i],s.e[i])
    def lo(s): return s.c-s.e-2*U*(abs(s.c)+s.e)-TINY
    def hi(s): return s.c+s.e+2*U*(abs(s.c)+s.e)+TINY
    def mag(s): return (abs(s.c)+s.e)*UP+TINY
def ball(x):
    if isinstance(x,B): return x
    return B(np.asarray(x,float),0.0)      # floats and small integers are exact
def hull(lo,hi):
    lo=np.asarray(lo,float);hi=np.asarray(hi,float);c=(lo+hi)/2;return B(c,(np.maximum(hi-c,c-lo)+4*U*(abs(lo)+abs(hi)))*UP+TINY)
def mpfun(f,x):
    """monotone function f through mpmath with 30 digits at both ends of the ball"""
    lo=[];hi=[]
    for c,e in zip(np.ravel(x.c),np.ravel(x.e)):
        a=f(mp.mpf(float(c))-mp.mpf(float(e))); b=a if e==0 else f(mp.mpf(float(c))+mp.mpf(float(e)))
        a,b=(a,b) if a<=b else (b,a)
        lo.append(float(a));hi.append(float(b))
    lo=np.array(lo).reshape(x.c.shape);hi=np.array(hi).reshape(x.c.shape)
    return hull(lo-2*U*abs(lo),hi+2*U*abs(hi))
bexp=lambda x:mpfun(mp.exp,ball(x)); blog=lambda x:mpfun(mp.log,ball(x))
def conv(a,b,n):
    """n-th coefficient of the product of two series, arrays (M,N)"""
    ac=a.c[...,:n+1];bc=b.c[...,n::-1] if n+1<=b.c.shape[-1] else None
    ae=a.e[...,:n+1];be=b.e[...,n::-1]
    c=np.einsum('...j,...j->...',ac,bc); A=abs(ac);Bb=abs(bc)
    s1=np.einsum('...j,...j->...',A+ae,Bb+be); s2=np.einsum('...j,...j->...',A,Bb)
    return B(c,((s1-s2)+(6*n+30)*U*s1)*UP+TINY)
class Ser:
    """growing coefficient array"""
    def __init__(s,M,N): s.c=np.zeros((M,N));s.e=np.zeros((M,N))
    def set(s,n,b): s.c[:,n]=b.c; s.e[:,n]=b.e
    def __getitem__(s,n): return B(s.c[:,n],s.e[:,n])
    def scaled(s,n,k): s.c[:,n]=k
def horner(S,N,h):
    """sum_{n<N} S_n h^n, h ball of shape (M,) or scalar"""
    r=S[N-1]
    for n in range(N-2,-1,-1): r=r*h+S[n]
    return r
def dhorner(S,N,h):
    r=S[N-1]*float(N-1)
    for n in range(N-2,0,-1): r=r*h+S[n]*float(n)
    return r
class Par:
    """quantities that depend on eps only. eps is a ball array (one entry per dimension or eps cell)"""
    def __init__(s,eps):
        s.eps=eps; s.lam=1-2.0*eps; s.n0=(1-eps)*0.5
        s.mu=2.0*eps/s.lam; s.X=2+s.mu
        s.mu=B(s.mu.c,s.mu.e); s.sX=blog(s.X)
    @staticmethod
    def dims(ds):
        return Par(ball(1.0)/ball(np.array(ds,float)))
def geom(q,N):
    """upper bounds for sum_{m>=N} q^m and sum_{m>=N} m q^(m-1)"""
    a=q**N/(1-q); return a*1.0000001,(N*q**(N-1)/(1-q)+q**N/(1-q)**2)*1.0000001
def ext_tables(P,grid,N):
    """per eps cell, for every step: q1 series, T1, T2 with T=b T1-T2"""
    M=len(P.eps.c);tab=[]
    for s0,s1 in zip(grid[:-1],grid[1:]):
        bs=ball(s0); x0=bexp(np.full(M,s0)); q=Ser(M,N);a=Ser(M,N);l=Ser(M,N);v=Ser(M,N);T1=Ser(M,N);T2=Ser(M,N)
        q.set(0,1/(1-x0)); a.set(0,x0/(P.X-x0)); l.set(0,bexp(2.0*P.eps*
[... 5014 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:03:18

````
command:
cd /WORK/PC-9009180; cat dev/corner.py dev/tail.py; wc notes.md

description:
Read the corner and tail code for the audit
````

### TOOL RESULT  2026-12-27T00:03:18

````
# ---- second order jets in two variables, coefficients are balls -------------------------------
class J2:
    """value and first and second partial derivatives (v,x,y,xx,xy,yy)"""
    def __init__(s,v,x=0.0,y=0.0,xx=0.0,xy=0.0,yy=0.0): s.t=tuple(ball(a) for a in (v,x,y,xx,xy,yy))
    def __add__(a,b): b=j2(b); return J2(*[p+q for p,q in zip(a.t,b.t)])
    __radd__=__add__
    def __neg__(a): return J2(*[-p for p in a.t])
    def __sub__(a,b): return a+(-j2(b))
    def __rsub__(a,b): return j2(b)+(-a)
    def __mul__(a,b):
        if not isinstance(b,J2): return J2(*[p*b for p in a.t])
        a0,ax,ay,axx,axy,ayy=a.t;b0,bx,by,bxx,bxy,byy=b.t
        return J2(a0*b0,a0*bx+ax*b0,a0*by+ay*b0,a0*bxx+2.0*(ax*bx)+axx*b0,a0*bxy+ax*by+ay*bx+axy*b0,a0*byy+2.0*(ay*by)+ayy*b0)
    __rmul__=__mul__
    def comp(a,f0,f1,f2):
        v,x,y,xx,xy,yy=a.t; return J2(f0,f1*x,f1*y,f2*x*x+f1*xx,f2*x*y+f1*xy,f2*y*y+f1*yy)
    def inv(a): i=a.t[0].inv(); return a.comp(i,-(i*i),2.0*(i*i*i))
    def log(a): i=a.t[0].inv(); return a.comp(blog(a.t[0]),i,-(i*i))
    def exp(a): e=bexp(a.t[0]); return a.comp(e,e,e)
    def __truediv__(a,b): return a*j2(b).inv()
    def __rtruediv__(a,b): return j2(b)*a.inv()
def j2(x): return x if isinstance(x,J2) else J2(x)
def mpball(v): v=mp.mpf(v);return B(float(v),abs(float(v))*4*U)
LN2=mpball(mp.log(2));PI2=mpball(mp.pi**2);LI=mpball(mp.pi**2/12-mp.log(2)**2/2);Z3=mpball(mp.zeta(3))
def Dlow_scaled(s,om):
    """s^2 D_low and s^2 D_app as functions of s=mu+b and om=mu/s (mu=s om, b=s(1-om))"""
    th=1-om; mu=s*om; b=s*th; be=b*0.5; m=1+mu; X=2+mu; eps=mu/(2*m) if isinstance(mu,J2) else mu/(2.0*m); n0=(1-eps)*0.5
    im=1/m; iX=1/X
    LX=(X*im).log() if isinstance(s,J2) else blog(X*im)
    M=0.5823; L2=LX*iX; L3=(im-LX)*iX*0.5; L1=LI-1.3863*mu*iX*0.5-m*L2; c=2.0*eps+2.0*be
    Sh=m*m*( be*(th*0.5)*(LX-iX-2.0*be*L1+2.0*M*be*be) + om*(im*im*iX*0.5-2.0*be*L3+2.0*0.0555*be*be) + th*n0*(im*iX-c*L2+c*c*(0.5*M)) )
    N=1-be*(1-m*LX)+m*be*be*(LX-LI)-m*be*be*be*(0.5*0.0901)-mu*(1+be)*iX+m*mu*(1+be)*(be*L2-be*be*(0.5*M))-b*n0*m*(LX*im+mu*0.9635)
    Qll=n0*(PI2/6.0+4.0*Z3*mu+mu*mu*(PI2/3.0))
    T=s*(4.0*iX-b*Qll)+N*N/Sh
    pw=(2.0*eps*(X.log() if isinstance(s,J2) else blog(X))); pw=pw.exp() if isinstance(s,J2) else bexp(pw)
    G=1-b*n0*m*pw*(1-LN2); K=2-(m.log() if isinstance(s,J2) else blog(m))-b*n0*m*pw*(4-2*LN2-PI2/6.0)
    dl=(s*K+T*G); dl=dl*dl+PI2*(s*G)*(s*G)
    hh=om*im*0.25+th*0.25; ih=1/hh
    da=(1+2.0*eps+b*LN2-2.0*eps*(om*im*0.5)*ih)*ih*ih
    return dl,da,N,G,K,T
def corner_check(eps0=1.0/401,C=17.0,smax=1.01):
    """D_low - D_app >= -C for 0<b<=1, 0<eps<=eps0. Returns (ok, worst lower bound, number of boxes)"""
    mu0=2*eps0/(1-2*eps0)*(1+1e-12)
    # box A: s in [0,s0], F=s^2(D_low-D_app) vanishes to second order at s=0 (symbolic check), so F/s^2 = F_ss/2 at an intermediate point
    s0=0.0004;n=700;e=np.linspace(0,1,n+1);om=hull(e[:-1],e[1:]);S=hull(np.zeros(n),np.full(n,s0));one=ball(np.ones(n))
    dl,da,N,G,K,T=Dlow_scaled(J2(S,one),J2(om,0.0,one)); F=dl-da
    w=[(F.t[3]*0.5).lo().min()]; pos=min(N.t[0].lo().min(),G.t[0].lo().min(),K.t[0].lo().min(),T.t[0].lo().min()); cnt=n
    a=[];b=[];c=[];d=[]; s=s0
    while s<smax:
        s1=s*1.02; top=min(1.0,mu0/s); k=80
        g=np.linspace(0,top,k+1); a+=[s]*k;b+=[s1]*k;c+=list(g[:-1]);d+=list(g[1:]); s=s1
    a,b,c,d=map(np.array,(a,b,c,d)); cs=(a+b)/2;co=(c+d)/2; one=ball(np.ones(len(a)))
    Fc=Dlow_scaled(J2(ball(cs),one),J2(ball(co),0.0,one)); Fc=(Fc[0]-Fc[1]).t
    bx=Dlow_scaled(J2(hull(a,b),one),J2(hull(c,d),0.0,one)); Fb=(bx[0]-bx[1]).t
    rs=(b-a)/2*(1+1e-10);ro=(d-c)/2*(1+1e-10)
    low=Fc[0].lo()-(Fc[1].mag()*rs+Fc[2].mag()*ro+0.5*(Fb[3].mag()*rs*rs+2*Fb[4].mag()*rs*ro+Fb[5].mag()*ro*ro))*(1+1e-10)
    low=np.where(low<0,low/a**2,low/b**2)*(1+1e-10)
    w.append(low.min()); pos=min(pos,min(q.t[0].lo().min() for q in bx[2:])); cnt+=len(a)
    return (min(w)>=-C and pos>0),min(w),pos,cnt,w
def sqrtb(a):
    lo=np.sqrt(np.maximum(a.lo(),0
[... 3873 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:03:19

````
command:
cd /WORK/PC-9009180; cat notes.md

description:
Read working notes with the lemma derivations
````

### TOOL RESULT  2026-12-27T00:03:19

````
# notes (working memory)
Start 23:26 UTC Dec 26. Deadline explore 02:40, end 03:25.
## Reformulation (s = log x)
beta=b e^{-lam s}, E=e^{-lam s}, w=1/(1+beta), g=1-w, kap=e^{-s}-1, p=w^2 kap, (p Z')'=F_s Z, ' = d/ds
Riccati rh=Z'/Z: rh' = -rh^2+(1/(1-x)-2lam g)rh+lam l (c-w)/(1-x), l=b x^{2eps}
sh=a(E-1)/(2kap), a=b/(1+b); y=kap w^2(rh-sh): y'=w^2 E A-(y/(kap w^2)+2sh)y, A=b eps/2+a^2(lam(1+b)/2-eta/4), eta=(E-1)^2/(kap E) in [0,1)
Plan: trapezoid rule in v, u=scale*log(1+e^v): error exp(-2 pi a/h) * integral of |D| on line Im v=a.
 lower bounds: truncated sum is a lower bound automatically. 
 analyticity: cone lemma (y stays in a cone for complex b in a sector). Harnack gives size.
 Solver: exterior Taylor steps in s for rh (start r0 bracket), Frobenius at s=0 radius >= pi, G,K at s_X.
 Tail for d<=45: WKB energy. Large d: corner b<=b1 supersolution r0 - int E0 mu, b>=b1 eps-ball.
## KEY FIND (00:1x UTC): linear-b form (cf. glueball eq. Brower-Mathur-Tan, r^d-form)
(kap y')' = [n0 b E - v x/(1-x/X)^2] y, n0=(1-eps)/2, v=2(X-1)/X^2, exponents -1,2 at x=X.
y=y0 f, y0 = b=0 solution (1+al x)/(1-x/X): (kap y0^2 f')' = n0 b E y0^2 f. Weyl/Stieltjes in b. D ~ |f_+(X)|^2 * factor (TO CHECK)
Float prototype dev/fl.py: trapezoid h=.4 already 1e-8 accurate; N/I ratios on Im v=a tiny.
## EXACT: D(eps,b) = f_U(X)^2+pi^2 f_G(X)^2, factor exactly 1 (numerically to 1e-9, need map proof)
mu=2eps/lam, X=2+mu, p=(1-x)(x+mu)^2/(X-x)^2, q=n0 x^(-lam-1)(x+mu)^2/(X-x)^2, (p f_x)_x = b q f, f~x at 0, U+G log|1-x| analytic.
eps=0: D_0=16 pi [Gam(nu/2+1)/Gam((nu+1)/2)]^2/b^2, b=2nu(nu+1).
Guess map: f=(1+b)[a Z+2 kap w^2 Z_s], a=w^2+w g (X-x)/(X-1)?
## EXACT MAP (numerics 1e-10, verify symbolically in map2.py)
f=(1+b)w^2{[1+beta (X-x)/(x+mu)] Z - 4 kap (1-x)/(x+mu) Z_s}, beta=b x^-lam. At X: f=(1+b)w_X^2 LZ. G->G, U->U, D=f_U(X)^2+pi^2 f_G(X)^2.
1/p = 1/(1-x)+4(1+mu)/(x+mu)^2. tau0(b=0)=4/mu. D(b=0)=(4/mu+2-log(1+mu))^2+pi^2.
P=p/x, W=xq: (P f_s)_s=bW f. y=y0 f, y0=(x+mu)/(X-x), L=y0'/y0=2x(1+mu)/((x+mu)(X-x)).
chi=phi/y0 (phi=P f_s): chi''+lam chi'+[V - n0 b E/kap]chi=0, V=2 mu x/(x+mu)^2 (X disappears), chi_U(1)=1, chi_G=n0 b(s+..)
D=[lam X^(1+lam)/((1-eps) b)]^2 (chi_U(X)^2+pi^2 chi_G(X)^2)
Y=y'/y: Y'=-Y^2+Y/(1-x)+[n0 l-2(X-1)x^2/(X-x)^2]/(1-x). Bracket 1<=Y<=1+n0 l+2x for x<=.1. f'/f=Y-L. chi'/chi=n0 b E/(kap(Y-L))-L.
tau(b)=lim f+log(1-x) with unit flux: Stieltjes: C_delta(b)=int dnu(t)/(1+bt) => |tau(b)-tau(R)|<=sec(th/2)|R-b|/(R-B)(tau(B)-tau(R)), B=|b|<R.
Energy interior: e=|f|^2+|phi|^2/(B Pi W), e'<=2|Im u| sqrt(W/Pi) e. J=int sqrt(W/Pi)<=1.55 => |f_G(X)|<=exp(J|Im u|).
## PLAN pieces
P1 d=4..~300: trapezoid in v, u=log(1+e^v), error via N=int|D| on Im v=a (a=1); lower bounds drop tails.
P3 tail d<=45: WKB energy in chi form, z=int sqrt(Q0), M_zz/M=(k x^lam/(n0 b))[3r^2/16+r(2-lam)/8+3lam^2/16], r=1/(x-1).
P4 eps in (0,1/d0]: corner b<=0.1 by order-3 jets of j=1/tau (W=D-D_app bounded), b>=0.1 eps-ball + Gauss-Legendre.
## STATUS 00:2x: dev/core.py = rigorous ball solver (Par, ext_tables, exterior, frob, Dball, GRID/2/3), tested, rel err <1e-8 for 1e-5<=b<=100. Needs u<=19.
## Trapezoid error constants (a=1, |arg u|<=1, |Im u|<=1), J<=1.55 (check), t=x-1, t_b=1/(8max(1,B)), Khat=K+G log t_b:
 |G-1|<=.922Bt, |Khat(tb)|<=1.0596, |flux Khat|<=1.2248, |p|q*B>=.03704 => sqrt(e_Khat)<=6.452
 B>=1: x2=1+(1+mu)/2 (y0=3), then chi energy to X: |D|<=1.3e5 M^2/B, M=6.452+pi+|tau+log 8B|
 tau real B>=1: -log B-2.28<=tau<=-log B+8.92; tau<=4/mu; tau<=12.9/B (B<=1). trial functions.
 B<=1: |D|<=(113+11.4 tau+)^2.  |du|<=1.851 d|u|. total N ~ 8e8+1.9e4 mu^-1.5
## Tail (large real b): sigma=n0 b s, delta=1/(n0 b) ball; chi'/chi in [S-m,S], S=sqrt(n0 b E/kap), m=lam/4+1/(4(1-x))+.05; energy psi=M chi; two-sided via Wronskian.
## CORNER (large d): tau >= 4/X - b Qll + N1^2/Dn, N1=2/X-b Qlk, Dn=mu/(2X)+b Qkk (trial l+A k, l=-log(1-x), k=(1+mu)x/(x+mu))
 Qkk=n0 m^2 int x^{2eps}/(X-x)^2, m=1+mu; Qlk=n0 m int x^{2eps}(1+mu/x) l/(X-x)^2; Qll=n0 int x^{2eps}(1+mu/
[... 1409 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:03:23

````
command:
cd /WORK/PC-9009180; wc notes_statement.md notes_literature.md notes_plan.md input/*; python3 -c "
import json;p=json.load(open('input/problem.json'));print(p.keys())
for k,v in p.items(): print('##',k,':',str(v)[:3500])" | cut -c1-3600 | head -90

description:
Read the problem statement again
````

### TOOL RESULT  2026-12-27T00:03:23

````
92  1501  7675 notes_statement.md
   43   766  4701 notes_literature.md
  108  1444  7597 notes_plan.md
    0     1     2 input/accepted_results.json
    8   671  6551 input/problem.json
   14   140   855 input/proposal_comments.md
  108   879  7618 input/proposal_issue.md
    1    12    69 input/related_index.md
    0     1     2 input/related_issues.json
  374  5415 35070 total
dict_keys(['no', 'id', 'title', 'type', 'proposal_issue', 'note', 'statement'])
## no : 9009180
## id : PC-9009180
## title : [Newly posed problem] Does the static contribution to holographic capacity growth overtake sound exactly at dimension 46?
## type : pending proposal
## proposal_issue : 9180
## note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
## statement : ### Origin

Newly posed from my own research

### Field

High-energy theory; holographic entanglement, black branes and hydrodynamic fluctuations.

### Statement

In Virrueta's prescription for half-space capacity growth in a holographic thermofield double, does the zero-frequency contribution first overtake sound at **boundary spacetime dimension 46**, and stay larger forever? Precisely, prove or disprove

$$
R_0<\Delta R\quad(4\le d\le45),\qquad
R_0>\Delta R\quad(d\ge46)
$$

for integer $d$, with both contributions in units of the entropy growth rate. One reversed or equal comparison is a counterexample. Take the gravitational prescription below as given. The mixed boundary condition in $d=3$ is excluded.

Use a planar Schwarzschild-AdS black brane of horizon radius one in Einstein gravity, $16\pi G_N=1$. The following dimensionless formulation specifies the entire comparison. Set

$$
\epsilon=1/d,\quad \lambda=1-2\epsilon,\quad c=\frac{1-\epsilon}{2\lambda},\quad
X=1+\frac1\lambda,\quad v_E=\frac{X^{\epsilon-1}}{\sqrt\lambda}.
$$

For each $u>0$ (momentum divided by $\sqrt{d(d-1)/2}$), use $x=r^{-d}$ and

$$
w=\frac{x^\lambda}{x^\lambda+u^2},\quad P=(1-x)w^2,\quad
F=cw-\frac12w^2,\qquad (P Z')'=F'Z,
$$

where primes are $x$ derivatives. On $0<x\le X$ take the following two real solutions across the regular singular point $x=1$:

* $G$ is analytic there, $G(1)=1$.
* $U$ is bounded at $x=0$ and $U+G\log|1-x|$ extends as a single analytic function through $x=1$.

Define $\mathcal L Z=Z(X)-XZ'(X)/(1-\epsilon)$ and

$$
\begin{aligned}
\Delta R&=v_E(d-1)^{3/2},\\
R_0&=\frac{v_E\lambda}{\pi\sqrt{2(1-\epsilon)}}\int_0^\infty
(1+u^2)^2w(X)^4\left[(\mathcal L U)^2+\pi^2(\mathcal L G)^2\right]\,du .
\end{aligned}
$$

Both squares are required. The second comes from continuing the static propagator through the horizon.

### Best known result

[Virrueta, Table 1 and Section 9.2](https://arxiv.org/pdf/2612.31489v1) gives the decomposition, the sound term and numerical $R_0$ through $d=10$, and suggests studying large $d$. Throughout that table $R_0<\Delta R$. The threshold above is our own question.

Our attached result for review is

$$
\frac{R_0}{\Delta R}=1+\frac{2\log 2-1}{d}+O(d^{-3/2}).
$$

In particular $R_0-\Delta R=(\log 2-1/2)\sqrt d+O(1)$, so the ordering must eventually be the opposite of that in the table. No effective cutoff follows here. Sections 1–5 derive the scaled problem, prove the horizon normalization is possible and control the large-momentum tail. Sections 6–10 obtain the correction with an integrable remainder.

### What has been tried

At fixed scaled momentum the pointwise limit misses the dominant part of the integral near $u\sim d^{-1/2}$. We used a flux ratio to handle the simultaneous exterior boundary layer and matched its logarithmic coefficient through order two. The leading terms alone give equal contributions.

Two numerical methods give $R_0-\Delta R$ about $-0.01291$ at 45 and $+0.00232$ at 46. The first uses the dimensionless equation; the second integrates the linear radial field and flux and applies the original area coefficients. The finite scan includes every integer 4 through 48. It is not an enclosure. 
[... 305 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:03:24

````
command:
cd /WORK/PC-9009180; cat notes_statement.md | cut -c1-900 | head -90; echo ------; cut -c1-500 out/log.md | tail -30; echo -----; cut -c1-300 out/sources.md; cat dev/map2.py

description:
Read brief, existing log and sources
````

### TOOL RESULT  2026-12-27T00:03:24

````
# Brief for PC-9009180

## Exact statement

Prove or disprove, for integer d: R_0 < Delta R for 4 <= d <= 45, and R_0 > Delta R for d >= 46. One reversed or equal comparison is a
counterexample. d = boundary spacetime dimension. d = 3 is excluded. The gravitational prescription is taken as given.

Definitions (copied from the problem, `input/problem.json`, field `statement`):
- eps = 1/d, lam = 1 - 2 eps, c = (1-eps)/(2 lam), X = 1 + 1/lam, v_E = X^(eps-1)/sqrt(lam).
- For u > 0: w = x^lam/(x^lam + u^2), P = (1-x) w^2, F = c w - w^2/2, ODE (P Z')' = F' Z on 0 < x <= X, primes d/dx.
- G analytic at x = 1 with G(1) = 1. U bounded at x = 0, and U + G log|1-x| extends as one analytic function through x = 1.
- LZ = Z(X) - X Z'(X)/(1-eps).
- Delta R = v_E (d-1)^1.5.
- R_0 = v_E lam/(pi sqrt(2(1-eps))) * int_0^inf (1+u^2)^2 w(X)^4 [(LU)^2 + pi^2 (LG)^2] du. Both squares are required.

Success = all three parts: certified signs for d = 4..45 (upper bound, tail included), certified signs for 46 <= d < d_0 (lower bound, tail may
be dropped), and a proof for all d >= d_0 with explicit constants. The problem accepts a proof from the ODE form. A partial result is not the target.

## The bar

- Note, eq. (2) and section 10 (`dl/note/proof.md`, lines 23-31 and 346-375): R_0/Delta R = 1 + (2 log 2 - 1)/d + O(d^-1.5), no effective cutoff.
- Note, section 11 and `dl/note/results.csv`: uncertified gaps, -0.01291 at 45 and +0.00232 at 46.
- arXiv 2612.31489 Table 1 (paper cache `/PAPERS/2612.31489.txt`, from line 637): R_0 for d = 3..10. d = 4: 2.3883504, d = 10: 13.844313.

## Formulas to start from

b = u^2, al = eps/(2 lam), c = 1/2 + al, g = 1 - w = b/(b + x^lam), w_h = 1/(1+b), rho = eps + b, h = eps/2 + b/4.
- R_0/Delta R = eps^1.5/(pi sqrt2) * lam/(1-eps)^2 * int D du. D is the integrand above including (1+b)^2 w(X)^4.
- Exterior: r = P Z'/Z, r' = F' - r^2/P, 0 <= r <= F. With r = w (al + g/2 - v) and s = log x:
  dv/ds = (x + b x^(2 eps)) H^2/(1-x) - lam g v, H = al + g/2 - v. Start: v in [0, al + b w_h/2] at very negative s. Two solutions
  approach each other with rate lam g + (x + b x^(2 eps))(H1 + H2)/(1-x) >= lam g, so the start error dies.
- Horizon: t = x - 1, m = w^2/w_h^2, q = F'/w_h^2, (t m Z')' = -q Z. phi = t m Z'. G = sum g_n t^n, phi_{n+1} = -(q G)_n/(n+1).
  K = -G log|t| + A, A(0) = 0, (t m A')' = -q A + m G' + (m G)'.
- Matching at x_m < 1: P Z' = -w_h^2 phi. tau = -(r K + w_h^2 phi_K)/(r G + w_h^2 phi_G), U = K + tau G.
- Radius of convergence at x = 1 is at most 1 (branch point at x = 0). X - 1 = 1/lam is in (1, 2], so step from t_m = min(0.4, 4/(1+b)) to X.
- D_app = h^-2 (1 + 2 eps + b log 2 - 2 eps^2/h). int D_app du = pi sqrt2 eps^-1.5 [1 + (2 log 2 - 1) eps] exactly in this form (check it by
  the substitution u = sqrt(2 eps) y, note section 10).
- Sign condition for large d, up to the exact prefactor lam/(1-eps)^2 = 1 - eps^2/(1-eps)^2:
  E = int (D - D_app) du > -(2 log 2 - 1) pi sqrt2 sqrt d.

## Suggested plan of work

1. Finish the point enclosure: add a rigorous tail for the Frobenius series (write G = polynomial + t^(N+1) [-R, R] and check a contraction).
   Replace or justify libm calls under upward rounding. Scale the interior vector as (Z, phi/sqrt(b ...)) or use a QR frame to stop the growth at
   large u.
2. Quadrature error: analytic Gauss bound from complex interval enclosures of D on ellipses around the panels of `t2.py` (first edge
   0.5 sqrt(2/d), then ratio 1.6). A crude sup is enough, since convergence is about 1e-13 with 12 nodes. The enclosure must also show that
   r G + w_h^2 phi_G has no zero in the complex region. Treat [0, first edge] as an ordinary panel (D depends on u only through b = u^2, so check
   analyticity at u = 0 for fixed eps > 0).
3. Lower bounds for 46 <= d < d_0 on [0, 32] or less. At d = 46 the margin without tail is 0.001376 out of 153.26, so the total relative error
   must stay below 9e-6. Larger d is easier.
4. Upper bounds for 4 <= d <= 45. Need int_32^inf D du <= 0.
[... 7910 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:08:49

````
command:
cd /WORK/PC-9009180; date -u
python3 - <<'E'
s=open('dev/core.py').read()
s=s.replace("De=(ball(De)*kr[idx]/(yH*yH)).hi()+2*Y.e*(1+1e-14); lo=Y.lo()","De=(ball(De)*kr[idx]/(yH*yH)).hi()+4*Y.e; lo=Y.lo()      # Y.e >= 2U|Y|, so 4 Y.e covers Y.hi()-lo")
s=s.replace("H=s1-s0; r=min(0.8*abs(s0),2.6*H)\n","H=s1-s0; r=min(0.8*abs(s0),2.6*H); assert H<0.7*r\n")
s=s.replace("s0=tab[0][0]; x0=bexp(ball(s0)).hi(); assert x0<=0.1","s0=tab[0][0]; x0=float(bexp(ball(s0)).hi()); assert x0<=0.1")
open('dev/core.py','w').write(s)
m=open('dev/main.py').read()
m=m.replace("""# ================= claim 2: quadrature""","""def exact_D4(u):
    '''D for d=4 with 130 digits: power series in sqrt(x) at x=0, Frobenius series at x=1. No code shared with the solver'''
    with mp.workdps(130):
        b=mp.mpf(u)**2;lam=mp.mpf(1)/2;n0=mp.mpf(3)/8;X=mp.mpf(3);sm=mp.mpf(-1);N=560;M=300;z=mp.exp(sm/2)
        R=(9,-6,1);Pq=(9,-15,7,-1);a=[mp.mpf(0)]*(N+1);a[2]=mp.mpf(1)
        for n in range(3,N+1):
            t=mp.mpf(0)
            for j in range(1,4):
                k=n-2*j
                if k>=2: t+=Pq[j]*mp.mpf(k*k)/4*a[k]-(R[j]*mp.mpf(k)/2*a[k] if j<3 else 0)
            for j in range(3):
                k=n-1-2*j
                if k>=2: t-=n0*b*R[j]*a[k]
            if n>=6: t+=4*a[n-4]
            a[n]=-t/(9*mp.mpf(n*n)/4-9*mp.mpf(n)/2)
        y=mp.fsum(a[n]*z**n for n in range(N+1));dy=mp.fsum(a[n]*z**n*n/2 for n in range(N+1));x=mp.exp(sm)
        L=4*x/((x+1)*(3-x));v=n0*b*mp.exp(-lam*sm)/((1/x-1)*(dy/y-L))-L
        # s*(1/2)/cosh^2(s/2) = s*V and s e^{s/2}/(e^s-1) = (s/2)/sinh(s/2)
        co=[mp.mpf(0)]*(M+1);sh=[mp.mpf(0)]*(M+1)
        for k in range(0,M+1,2): co[k]=mp.mpf(1)/(mp.factorial(k)*2**k);sh[k]=mp.mpf(1)/(mp.factorial(k+1)*2**k)
        def inv(p):
            r=[1/p[0]]
            for n in range(1,M+1): r.append(-mp.fsum(p[k]*r[n-k] for k in range(2,n+1,2))/p[0])
            return r
        ic=inv(co);V=[mp.fsum(ic[k]*ic[n-k] for k in range(0,n+1,2))/2 for n in range(M)];i_s=inv(sh)
        K=[n0*b*i_s[k]+(V[k-1] if k else 0) for k in range(M)]
        c=[mp.mpf(0),mp.mpf(1)];A=[mp.mpf(1),mp.mpf(0)]
        for n in range(1,M):
            c.append(-(lam*n*c[n]+mp.fsum(K[k]*c[n-k] for k in range(n+1)))/(n*(n+1)))
            A.append(-(lam*n*A[n]+mp.fsum(K[k]*A[n-k] for k in range(n+1))-n0*b*((2*n+1)*c[n+1]+lam*c[n]))/(n*(n+1)))
        def ev(s):
            f=mp.fsum(c[n]*s**n for n in range(M));df=mp.fsum(n*c[n]*s**(n-1) for n in range(1,M));ls=mp.log(abs(s))
            g=mp.fsum(A[n]*s**n for n in range(M));dg=mp.fsum(n*A[n]*s**(n-1) for n in range(1,M));return f,df,g-n0*b*ls*f,dg-n0*b*(ls*df+f/s)
        f,df,g,dg=ev(sm);t=(dg-v*g)/(v*f-df);f,df,g,dg=ev(mp.log(3));q=lam*X**(1+lam)/(2*n0*b)
        return q*q*((g+t*f)**2+(mp.pi*n0*b*f)**2)
def selftest():
    '''enclosures against 50 digits: elementary functions at random and extreme arguments, the solver and the tail bound at d=4'''
    rng=np.random.default_rng(1);ok=True;cnt=0
    with mp.workdps(50):
        for fb,fm,ar in ((bexp,mp.exp,np.concatenate([rng.uniform(-30,30,60),[-600.,600.,1e-300,-1e-17,0.0]])),(blog,mp.log,np.concatenate([10**rng.uniform(-12,12,60),[1+2**-52,1-2**-53,1e-280,1e280,2.0]])),
                         (atanb,mp.atan,np.concatenate([10**rng.uniform(-8,8,60),[0.0,1e-300,1e300,1.0]])),(sqrtb,mp.sqrt,np.concatenate([10**rng.uniform(-12,12,60),[1e-280,1e280,1.0]]))):
            er=np.where(rng.random(len(ar))<0.5,0.0,abs(ar)*1e-9);r=fb(B(ar,er))
            for i in range(len(ar)):
                for sg in (-1,0,1):
                    t=fm(mp.mpf(float(ar[i]))+sg*mp.mpf(float(er[i])));cnt+=1
                    ok&=bool(mp.mpf(float(r.c[i]))-mp.mpf(float(r.e[i]))<=t<=mp.mpf(float(r.c[i]))+mp.mpf(float(r.e[i])))
    P=Par.dims([4]);wid=0
    for gr,N,NF,us in ((GRID,34,60,(1e-4,0.011,0.27,0.93)),(GRID2,34,64,(1.7,5.9)),(GRID3,42,92,(7.1,15.6))):
        D,_,_=Dball(P,ext_tables(P,gr,N),frob_tables(P,NF),np.zeros(len(us),int),ball(np.array(us))*ball(np.array(us)),NF,N,gr[-1])
        for i,u in enumerate(us): t=exact_D4(u);cnt+=1;ok&=bool(D.lo()[i]<=t<=D.hi()[i]);wid=max(wid,D.e[i]/D.c[i])
    tail_tables(P)
    for u in (16.3,31.0):
        de=1/(P.n0*(ball(np.array([u]))*ball(np.array([u]))));l,h,_=tail_D(P,np.zeros(1,int),de,np.minimum(36.0,0.5/de.hi()));sc=de*sqrtb(de)
        t=exact_D4(u);cnt+=1;ok&=bool((l*sc).lo()[0]<=t<=(h*sc).hi()[0])
    return ok,cnt
# ================= claim 2: quadrature""")
m=m.replace("""    out(1,ok and wr<1e-7,'exact map to an equation linear in b: %d symbolic identities, original equation agrees at 24 points to %.1e'%(k,wr))
""","""    out(1,ok and wr<1e-7,'exact map to an equation linear in b: %d symbolic identities, original equation agrees at 24 points to %.1e'%(k,wr))
    st,cnt=selftest();print('SELF TEST: %s  %d enclosures contain the 50 digit value  [%.0fs]'%('PASS' if st else 'FAIL',cnt,time.time()-t0),flush=True);res['self']=st
""")
m=m.replace("the rest with one enclosure for all b>=10^4","all later nodes with one enclosure for b >= u_last^2")
m=m.replace("        # small u: D(b)<=D(0) for b<=1 (Lemma 7), and D>=D_low at fifty more nodes\n","""        # small u: D(b)<=D(0) for b<=1 (needs the two positivity conditions), and D>=D_low at fifty more nodes
        pw=P.n0*(1+P.mu)*bexp(2.0*P.eps*P.sX);assert np.all((1-pw*(1-LN2)).lo()>0) and np.all((2-blog(1+P.mu)-pw*(4-2*LN2-PI2/6.0)).lo()>0)
""")
open('dev/main.py','w').write(m)
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py; cd out; (time timeout 118 python3 -I verify.py) 2>&1 | tail -18

description:
Tighten rounding, add 50 digit self tests, rerun the checker

timeout:
120000
````

### TOOL CALL Bash  2026-12-27T00:08:50

````
command:
cd /WORK/PC-9009180; sed -n 1,85p dev/fl.py; cat dev/t10.py | head -14

description:
Look at the floating prototype for the attack tests
````

### TOOL RESULT  2026-12-27T00:09:16

````
Sun Dec 27 00:08:49 UTC 2026
CLAIM 1: PASS  exact map to an equation linear in b: 17 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [5s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 0.00118 for 4<=d<=400 (step 0.22, line integral <= 1.13e+09)  [5s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+6.888e-06. smallest d*(ratio-1) for d>=47: 0.0034  [17s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.599e-05, d=44: <= 1-1.862e-04  [17s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss 33.45 < 34.15  [21s]
CLAIM 6: PASS  R_0-Delta R in [-0.01418, -0.01126] at d=45 and in [0.00106, 0.00397] at d=46  [21s]
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46: all refused)
   d=4 ratio in [0.74058609, 0.74127959]
   d=10 ratio in [0.95143415, 0.95163210]
   d=45 ratio in [0.99990435, 0.99992401]
   d=46 ratio in [1.00000689, 1.00002591]
ALL CLAIMS PASS 26s

real	0m26.662s
user	0m24.861s
sys	0m1.778s
````

### TOOL RESULT  2026-12-27T00:09:16

````
import numpy as np
# float / complex prototype. arrays over points. eps,b arrays (complex b allowed)
def qcoef(s0,N):
    q=np.zeros(N,dtype=complex); q[0]=1/(1-np.exp(s0))
    for n in range(N-1): q[n+1]=(np.dot(q[:n+1],q[n::-1])-q[n])/(n+1)
    return q
def conv(a,b,n): return np.einsum('ij,ij->i',a[:,:n+1],b[:,n::-1])
def wcoef(lam,b,s0,N):
    w=np.zeros((len(b),N),dtype=complex); w[:,0]=1/(1+b*np.exp(-lam*s0))
    for n in range(N-1): w[:,n+1]=lam*(w[:,n]-conv(w,w,n))/(n+1)
    return w
def step(eps,b,s0,H,rh,N=40):
    lam=1-2*eps;c=(1-eps)/(2*lam)
    w=wcoef(lam,b,s0,N);q=qcoef(s0,N)[None,:].repeat(len(b),0)
    l=np.zeros_like(w);l[:,0]=b*np.exp(2*eps*s0)
    for n in range(N-1): l[:,n+1]=l[:,n]*2*eps/(n+1)
    cw=-w.copy();cw[:,0]+=c
    t=np.stack([conv(cw,q,n) for n in range(N)],1)
    a0=lam[:,None]*np.stack([conv(t,l,n) for n in range(N)],1)
    a1=q-2*lam[:,None]*(-w);a1[:,0]-=2*lam
    z=np.zeros((len(b),N+2),dtype=complex);z[:,0]=1;z[:,1]=rh
    dz=np.zeros_like(z);dz[:,0]=rh
    for n in range(N):
        z[:,n+2]=(conv(a1,dz,n)+conv(a0,z,n))/((n+2)*(n+1)); dz[:,n+1]=(n+2)*z[:,n+2]
    pw=H**np.arange(N+2)
    return (dz[:,:N+1]@pw[:N+1])/(z@pw)
def frob(eps,b,N=70):
    lam=1-2*eps;c=(1-eps)/(2*lam)
    w=wcoef(lam,b,0.0,N)
    # 1/(1-x) = -1/s + qt(s);  qt'=? use s/(1-e^s): coefficients by division
    import math
    f=np.array([1/math.factorial(k+1) for k in range(N+1)]) # (e^s-1)/s
    r=np.zeros(N+1);r[0]=1
    for n in range(1,N+1): r[n]=-np.dot(f[1:n+1],r[n-1::-1])
    # 1/(1-x)=-r(s)/s ; p'/p=-1/(1-x)+2lam g = 1/s + at
    M=len(b)
    at=np.repeat(r[None,1:],M,0).astype(complex)-2*lam[:,None]*w; at[:,0]+=2*lam
    l=np.zeros_like(w);l[:,0]=b
    for n in range(N-1): l[:,n+1]=l[:,n]*2*eps/(n+1)
    cw=-w.copy();cw[:,0]+=c
    R=np.repeat(r[None,:N],M,0).astype(complex)
    t=np.stack([conv(cw,R,n) for n in range(N)],1)
    nu=-lam[:,None]*np.stack([conv(t,l,n) for n in range(N)],1) # s*lam*l*(c-w)/(1-x)
    G=np.zeros((M,N+1),dtype=complex);A=np.zeros_like(G);G[:,0]=1
    dG=np.zeros_like(G);dA=np.zeros_like(G) # s*Z' coefs n*g_n
    for n in range(1,N+1):
        G[:,n]=(-conv(at,dG,n-1)+conv(nu,G,n-1))/n**2; dG[:,n]=n*G[:,n]
        A[:,n]=(-conv(at,dA,n-1)+conv(nu,A,n-1)+2*n*G[:,n]+conv(at,G,n-1))/n**2; dA[:,n]=n*A[:,n]
    def ev(s):
        s=np.broadcast_to(np.asarray(s,float),(M,));pw=s[:,None]**np.arange(N+1)
        g=(G*pw).sum(1);gp=(dG*pw).sum(1)/s;a=(A*pw).sum(1);ap=(dA*pw).sum(1)/s
        L=np.log(abs(s)); return g,gp,a-g*L,ap-gp*L-g/s
    return ev
def D(eps,b,N=40,NF=70,full=False,s0=None):
    b=np.asarray(b,dtype=complex);eps=np.broadcast_to(np.asarray(eps,float),b.shape)
    lam=1-2*eps;c=(1-eps)/(2*lam)
    grid=[-1.1,-1.7,-2.6,-3.8,-5.0,-6.2,-7.4,-8.6,-9.8,-11,-12.2,-13.4,-14.6,-15.8,-17,-18.2]
    if s0: 
        while grid[-1]>s0: grid.append(grid[-1]-1.2)
    grid=grid[::-1];s=grid[0];x=np.exp(s);w=1/(1+b*np.exp(-lam*s));g=1-w
    Fl=c*w-w*w/2; r0=np.where(abs(b)<1,Fl-x*g/4,Fl); rh=r0/(w*w*(np.exp(-s)-1))
    for s,s1 in zip(grid[:-1],grid[1:]): rh=step(eps,b,s,s1-s,rh,N)
    ev=frob(eps,b,NF);g,gp,k,kp=ev(-1.1)
    tau=(kp-rh*k)/(rh*g-gp)
    X=1+1/lam;sX=np.log(X);g,gp,k,kp=ev(sX)
    LG=g-gp/(1-eps);LK=k-kp/(1-eps);LU=LK+tau*LG
    wX=1/(1+b*np.exp(-lam*sX))
    DD=(1+b)**2*wX**4*(LU**2+np.pi**2*LG**2)
    return (DD,tau,LG,LK,rh) if full else DD
def gap(d,h=0.2,sc=1.0,vmin=-14,U=30):
    eps=1/d;lam=1-2*eps
    v=np.arange(vmin,40,h);u=sc*np.log1p(np.exp(v));v=v[u<U];u=u[u<U]
    du=sc/(1+np.exp(-v))
    val=D(eps,u*u,NF=100).real
    return h*(val*du).sum(),val,u
def ratio(d,I): 
    e=1/d;return e**1.5/(np.pi*2**.5)*(1-2*e)/(1-e)**2*I
if __name__=='__main__':
    import time
    for d in (4,10,45,46,1000):
        for h in (0.4,0.2,0.1):
            t=time.time();I,val,u=gap(d,h,U=16);
            X=1+1/(1-2/d);vE=X**(1/d-1)/np.sqrt(1-2/d);DR=vE*(d-1)**1.5
            tail=17.77/2/16**2
            print(d,h,len(u),ratio(d,I)*DR,(ratio(d,I)-1)*DR,(ratio(d,I+tail)-1)*DR,
[... 937 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:09:45

````
command:
cd /WORK/PC-9009180; date -u
cat > dev/a1.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import numpy as np,fl
sec=1/np.cos(1)
for d in (4,10,46,400):
    e=1/d;mu=2*e/(1-2*e)
    mx=0
    for eta in (1.0,0.5,-1.0):
        v=np.arange(-12,14.01,0.05)+1j*eta;u=np.log1p(np.exp(v));k=abs(u)<14;v=v[k];u=u[k];b=u*u;B=abs(b)
        D,tau,G,K,_=fl.D(e,b,NF=110,N=45,full=True,s0=-24)
        dp=1/(1+np.exp(-v));N=(abs(D*dp)).sum()*0.05
        J=1.55;big=B>=1
        print(d,eta,'N=%.3g'%N,'max|D|B(B>=1)=%.3g'%(abs(D)*B)[big].max(),'max|D|(B<=1)/(31300+260tau^2)=%.3g'%(abs(D)[~big]/(31300+260*np.minimum(4/mu,14.63/B[~big])**2)).max(),
          '|G|/e^(J Im u) %.3g'%(abs(G)/np.exp(J*abs(u.imag))).max(),'arg u in [%.2f,%.2f]'%(np.angle(u).min(),np.angle(u).max()),'dv phi/d|u| %.3f'%((abs(dp[1:-1])*0.1)/(abs(u[2:])-abs(u[:-2]))).max(),
          'K+G log tb: %.3g'%abs(K+G*np.log(1/(8*np.maximum(1,B))))[big].max())
    B=np.logspace(-6,2.2,60);D,tau,G,K,_=fl.D(e,B+0j,NF=110,N=45,full=True,s0=-24);tau=tau.real
    print('  real: tau+lnB in [%.3f,%.3f] (B>=1), max tau/min(4/mu,14.63/B)=%.3f, D/D0 max(b<=1) %.4f, G in[%.3f,%.3f] K min(b<=1) %.3f'%((tau+np.log(B))[B>=1].min(),(tau+np.log(B))[B>=1].max(),(tau/np.minimum(4/mu,14.63/B))[B<=1].max(),
      (D.real/((4/mu+2-np.log(1+mu))**2+np.pi**2))[B<=1].max(),G.real.min(),G.real.max(),K.real[B<=1].min()))
E
cat > dev/a2.py <<'E'
# corner lemma: integral identities and constants with mpmath, random mu, b
import mpmath as mp,random
mp.mp.dps=20;random.seed(3);q=lambda f:mp.quad(f,[0,1e-3,.05,.5,.95,.999,1]);l=mp.log
print('M',q(lambda x:l(x)**2/(2-x)**2),'M3',q(lambda x:x*l(x)**2/(2-x)**3),q(lambda x:x*l(x)**2/(2-x)**2),q(lambda x:-l(1-x)/(x*(2-x)**2)))
print(q(lambda t:l(t)**2/(1+t)**2)-mp.pi**2/6,q(lambda x:l(1-x)**2/x)-2*mp.zeta(3),q(lambda x:l(1-x)**2/x**2)-mp.pi**2/3)
k0=lambda z:-l(z-1)+4-4/z
print('CK',mp.quad(lambda z:k0(z)*(k0(z)-2)/(2-z)**2,[1,1.001,1.1,1.5,1.9,1.99])-(4-2*l(2)-mp.pi**2/6),'(cut at 1.99)')
for _ in range(6):
    mu=mp.mpf(random.choice([random.uniform(0,1),random.uniform(0,.01)]));b=mp.mpf(random.uniform(0,1));be=b/2;m=1+mu;X=2+mu;ep=mu/(2*m);n0=(1-ep)/2;LX=l(X/m);L2=LX/X;L3=(1/m-LX)/(2*X);LI=mp.pi**2/12-l(2)**2/2;L1=LI-1.3863*mu/(2*X)-m*L2
    p=lambda x:(1-x)*((x+mu)/(X-x))**2;Q=lambda x:n0*x**(2*ep-2)*((x+mu)/(X-x))**2;kk=lambda x:m*x**(1+be)/(x+mu);dk=lambda x:m*x**be*(be*x+mu*(1+be))/(x+mu)**2
    S=q(lambda x:p(x)*dk(x)**2+b*Q(x)*kk(x)**2);S2=m*m*q(lambda x:be**2*x**(2*be)*(1-x)/(X-x)**2+mu*x**(1+2*be)/(X-x)**3+b*n0*x**(2*ep+2*be)/(X-x)**2)
    N=1-q(lambda x:((x+mu)/(X-x))**2*dk(x))-b*q(lambda x:-Q(x)*l(1-x)*kk(x));Qll=q(lambda x:Q(x)*l(1-x)**2)
    c=2*ep+2*be;Sh=m*m*(be*be*(LX-1/X-2*be*L1+2*.5823*be*be)+mu*(1/(2*m*m*X)-2*be*L3+2*.0555*be*be)+b*n0*(1/(m*X)-c*L2+c*c*.5823/2))
    Nl=1-be*(1-m*LX)+m*be*be*(LX-LI)-m*be**3*.5*.0901-mu*(1+be)/X+m*mu*(1+be)*(be*L2-be*be*.5823/2)-b*n0*m*(LX/m+mu*.9635)
    print('mu %.4f b %.4f'%(mu,b),'S id %.1e'%abs(S/S2-1),'S<=up',S<=Sh*(1+1e-9),'N>=low',N>=Nl-1e-9,'slack %.2e %.2e'%(Sh/S-1,N-Nl),'Qll ok',Qll<=n0*(mp.pi**2/6+4*mp.zeta(3)*mu+mu*mu*mp.pi**2/3)*(1+1e-12))
E
cat > dev/a3.py <<'E'
# tail lemma: exterior log derivative bracket and D between bounds, floats; and D>=D_low at random points (large and small d)
import sys;sys.path.insert(0,sys.argv[1]);import numpy as np
exec(open(sys.argv[1]+'/../out/verify.py').read().split("if __name__=='__main__'")[0])
import fl
from scipy.integrate import solve_ivp
wmin=9;w2=9
for d in (4,5,10,46):
  for b in (256.,2000.,1e4):
    e=1/d;lam=1-2*e;mu=2*e/lam;n0=(1-e)/2;S=lambda s:np.sqrt(n0*b*np.exp(-lam*s)/np.expm1(-s))
    f=lambda s,R:-R*R-lam*R-2*mu*np.exp(s)/(np.exp(s)+mu)**2+S(s)**2
    s1=-9/(n0*b);r=solve_ivp(f,(-25,s1),[S(-25.)],method='LSODA',rtol=1e-9,atol=1e-11,dense_output=True)
    s=-np.exp(np.linspace(np.log(20),np.log(-s1),4000));R=r.sol(s)[0];m=lam/4+1/(4*(-np.expm1(s)))+.05
    wmin=min(wmin,(S(s)-R).min());w2=min(w2,(R-(S(s)-m)).min())
print('bracket margins S-R %.4f, R-(S-m) %.4f (both must be >0)'%(wmin,w2))
rng=np.random.default_rng(5);bad=0;mr=9;mW=99
for k in range(12):
    dd=np.exp(rng.uniform(np.log(4),np.log(5000),40)) if k%2 else np.exp(rng.uniform(np.log(401),np.log(1e5),40));mu=2/dd/(1-2/dd);b=np.exp(rng.uniform(np.log(1e-6),0,40))
    D=fl.D(1/dd,b+0j,NF=80,s0=-26).real;s=ball(mu)+ball(b);r=Dlow_scaled(s,ball(mu)/s);v=np.all([q.lo()>0 for q in r[2:]],0);low=r[0].c/s.c**2;app=r[1].c/s.c**2
    bad+=(D[v]<low[v]*(1-1e-9)).sum();mr=min(mr,(D[v]/low[v]).min());big=dd>=401;mW=min([mW]+list((D-app)[big]))
print('D>=D_low violations',bad,'min ratio %.6f'%mr,'min D-D_app for d>=401, b<=1: %.2f (bound -17)'%mW)
E
for i in 1 2 3; do (OMP_NUM_THREADS=1 timeout 110 python3 -I dev/a$i.py $PWD/dev > dev/a$i.log 2>&1; echo "a$i exit $?" >> dev/a$i.log)& done; wait; tail -n 22 dev/a1.log dev/a2.log dev/a3.log; date -u

description:
Run three independent attack tests in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:09:47

````
Sun Dec 27 00:09:45 UTC 2026
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 110 python3 -I dev/a$i.py $PWD/dev > dev/a$i.log 2>&1; echo "a$i exit $?" >> dev/a$i.log )
[2]-  Done                    ( OMP_NUM_THREADS=1 timeout 110 python3 -I dev/a$i.py $PWD/dev > dev/a$i.log 2>&1; echo "a$i exit $?" >> dev/a$i.log )
[3]+  Done                    ( OMP_NUM_THREADS=1 timeout 110 python3 -I dev/a$i.py $PWD/dev > dev/a$i.log 2>&1; echo "a$i exit $?" >> dev/a$i.log )
==> dev/a1.log <==
4 1.0 N=39.1 max|D|B(B>=1)=13.1 max|D|(B<=1)/(31300+260tau^2)=0.0011 |G|/e^(J Im u) 1 arg u in [0.07,1.00] dv phi/d|u| 1.049 K+G log tb: 9.9
4 0.5 N=31.5 max|D|B(B>=1)=9.7 max|D|(B<=1)/(31300+260tau^2)=0.00107 |G|/e^(J Im u) 1 arg u in [0.04,0.50] dv phi/d|u| 1.011 K+G log tb: 6.34
4 -1.0 N=39.1 max|D|B(B>=1)=13.1 max|D|(B<=1)/(31300+260tau^2)=0.0011 |G|/e^(J Im u) 1 arg u in [-1.00,-0.07] dv phi/d|u| 1.049 K+G log tb: 9.9
  real: tau+lnB in [-0.161,0.811] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 1.0000, G in[-1.247,1.086] K min(b<=1) 1.037
10 1.0 N=195 max|D|B(B>=1)=18.7 max|D|(B<=1)/(31300+260tau^2)=0.00353 |G|/e^(J Im u) 1 arg u in [0.07,1.00] dv phi/d|u| 1.049 K+G log tb: 8.16
10 0.5 N=147 max|D|B(B>=1)=16.9 max|D|(B<=1)/(31300+260tau^2)=0.00333 |G|/e^(J Im u) 1 arg u in [0.04,0.50] dv phi/d|u| 1.011 K+G log tb: 5.58
10 -1.0 N=195 max|D|B(B>=1)=18.7 max|D|(B<=1)/(31300+260tau^2)=0.00353 |G|/e^(J Im u) 1 arg u in [-1.00,-0.07] dv phi/d|u| 1.049 K+G log tb: 8.16
  real: tau+lnB in [-0.338,1.626] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 1.0000, G in[-0.930,1.218] K min(b<=1) 1.534
46 1.0 N=2.25e+03 max|D|B(B>=1)=20.7 max|D|(B<=1)/(31300+260tau^2)=0.00442 |G|/e^(J Im u) 1 arg u in [0.07,1.00] dv phi/d|u| 1.049 K+G log tb: 7.34
46 0.5 N=1.54e+03 max|D|B(B>=1)=21.5 max|D|(B<=1)/(31300+260tau^2)=0.00396 |G|/e^(J Im u) 1 arg u in [0.04,0.50] dv phi/d|u| 1.011 K+G log tb: 4.99
46 -1.0 N=2.25e+03 max|D|B(B>=1)=20.7 max|D|(B<=1)/(31300+260tau^2)=0.00442 |G|/e^(J Im u) 1 arg u in [-1.00,-0.07] dv phi/d|u| 1.049 K+G log tb: 7.34
  real: tau+lnB in [-0.419,2.074] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 1.0000, G in[-1.104,1.000] K min(b<=1) 1.707
400 1.0 N=6.3e+04 max|D|B(B>=1)=21.1 max|D|(B<=1)/(31300+260tau^2)=0.00453 |G|/e^(J Im u) 1 arg u in [0.07,1.00] dv phi/d|u| 1.049 K+G log tb: 7.08
400 0.5 N=4.02e+04 max|D|B(B>=1)=22.7 max|D|(B<=1)/(31300+260tau^2)=0.00386 |G|/e^(J Im u) 1 arg u in [0.04,0.50] dv phi/d|u| 1.011 K+G log tb: 4.75
400 -1.0 N=6.3e+04 max|D|B(B>=1)=21.1 max|D|(B<=1)/(31300+260tau^2)=0.00453 |G|/e^(J Im u) 1 arg u in [-1.00,-0.07] dv phi/d|u| 1.049 K+G log tb: 7.08
  real: tau+lnB in [-0.438,2.187] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 0.9996, G in[-1.115,1.000] K min(b<=1) 1.744
a1 exit 0

==> dev/a2.log <==
M 0.5822405264650125059 M3 0.055453327047466401757 0.090054665713944609924 0.96342386534805756839
1.6940658945086006781e-21 0.0 3.3881317890172013563e-21
CK -8.4173597684984795649e-6 (cut at 1.99)
mu 0.0054 b 0.9159 S id 2.5e-21 S<=up True N>=low True slack 4.98e-01 3.30e-02 Qll ok True
mu 0.4741 b 0.9088 S id 1.3e-20 S<=up True N>=low True slack 1.63e+00 2.66e-01 Qll ok True
mu 0.4692 b 0.9956 S id 1.7e-21 S<=up True N>=low True slack 2.04e+00 3.00e-01 Qll ok True
mu 0.0084 b 0.3971 S id 1.3e-19 S<=up True N>=low True slack 4.00e-02 6.84e-03 Qll ok True
mu 0.8610 b 0.8680 S id 2.9e-20 S<=up True N>=low True slack 2.61e+00 5.73e-01 Qll ok True
mu 0.5232 b 0.1594 S id 2.2e-19 S<=up True N>=low True slack 5.61e-02 3.51e-02 Qll ok True
a2 exit 0

==> dev/a3.log <==
bracket margins S-R 0.0602, R-(S-m) 0.0361 (both must be >0)
D>=D_low violations 0 min ratio 1.000000 min D-D_app for d>=401, b<=1: -10.69 (bound -17)
a3 exit 0
Sun Dec 27 00:09:47 UTC 2026
````

### TOOL CALL Bash  2026-12-27T00:10:02

````
command:
cd /WORK/PC-9009180; head -3 dl/note/results.csv; sed -n 637,665p /WORK/PC-9009180//PAPERS/2612.31489.txt 2>/dev/null | cut -c1-200 || true; ls -a | head -30
cat > dev/a4.py <<'E'
import sys,csv;D0=sys.argv[1];sys.path.insert(0,D0);import numpy as np
src=open(D0+'/../out/verify.py').read().split("if __name__=='__main__'")[0];exec(src)
import fl
for d in (4,10,46,400):
    e=1/d;lam=1-2*e;X=1+1/lam
    for eta in (0.0,1.0):
        v=np.arange(-10,12,0.1)+1j*eta;u=np.log1p(np.exp(v));b=u*u
        D,tau,G,K,_=fl.D(e,b,NF=110,N=45,full=True,s0=-24);fac=(1+b)/(1+b*X**-lam)**2;fG=fac*G;fK=fac*K;B=abs(b)
        print(d,eta,'max |f_G|/e^(1.55|Im u|) = %.6f'%(abs(fG)/np.exp(1.55*abs(u.imag))).max(),'f_G min real %.3f'%fG.real.min(),'|K+G log t_b|/e^(J) %.3f (<=6.46)'%(abs(fK+fG*np.log(1/(8*np.maximum(1,B))))/np.exp(1.55*abs(u.imag))).max())
_,QERR,_=claim2()
ds=list(range(4,49));lo,hi,P=certify(ds,True)
ok=0;n=0
for r in csv.DictReader(open(sys.argv[2])):
    ks=list(r); d=int(float(r[ks[0]]))
    if d in ds:
        dr=float(P.X.c[d-4]**(1/d-1)/np.sqrt(1-2/d)*(d-1)**1.5); g=[float(r[k]) for k in ks if 'gap' in k.lower() or 'diff' in k.lower()]
        n+=1;ok+=bool(g and (lo[d-4]-1)*dr<=g[0]<=(hi[d-4]-1)*dr)
print('published gaps inside enclosure',ok,'of',n,ks)
for d,R in ((4,2.3883504),(10,13.844313)):
    dr=float(P.X.c[d-4]**(1/d-1)/np.sqrt(1-2/d)*(d-1)**1.5);print(d,lo[d-4]*dr,R,hi[d-4]*dr)
E
OMP_NUM_THREADS=1 timeout 100 python3 -I dev/a4.py $PWD/dev $PWD/dl/note/results.csv 2>&1 | tail -14

description:
Repeat the bound test and compare with published values

timeout:
110000
````

### TOOL RESULT  2026-12-27T00:10:03

````
d,sound,raw32,static,gap,scaled,half_share
4,3.2237097954706253,2.387786614121677,2.388350032741094,-0.8353597627295315,-1.0365198057259724,0.43778868957713135
5,4.712369929157641,3.8899589757689412,3.890618445789932,-0.8217514833677093,-0.8719089287570014,0.30964211089605936
.
..
notes_statement.md
code_search.md
dev
dl
input
notes.md
out
notes_plan.md
notes_literature.md
runs
work
10 0.0 max |f_G|/e^(1.55|Im u|) = 1.000000 f_G min real -0.134 |K+G log t_b|/e^(J) 1.322 (<=6.46)
10 1.0 max |f_G|/e^(1.55|Im u|) = 0.999941 f_G min real -0.234 |K+G log t_b|/e^(J) 0.394 (<=6.46)
46 0.0 max |f_G|/e^(1.55|Im u|) = 1.000000 f_G min real -0.131 |K+G log t_b|/e^(J) 1.269 (<=6.46)
46 1.0 max |f_G|/e^(1.55|Im u|) = 0.999941 f_G min real -0.222 |K+G log t_b|/e^(J) 0.368 (<=6.46)
400 0.0 max |f_G|/e^(1.55|Im u|) = 1.000000 f_G min real -0.130 |K+G log t_b|/e^(J) 1.258 (<=6.46)
400 1.0 max |f_G|/e^(1.55|Im u|) = 0.999941 f_G min real -0.220 |K+G log t_b|/e^(J) 0.363 (<=6.46)
Traceback (most recent call last):
  File "/WORK/PC-9009180/dev/a4.py", line 11, in <module>
    ds=list(range(4,49));lo,hi,P=certify(ds,True)
                                 ^^^^^^^^^^^^^^^^
  File "<string>", line 444, in certify
  File "<string>", line 81, in dims
  File "<string>", line 37, in ball
TypeError: isinstance() arg 2 must be a type, a tuple of types, or a union
````

### TOOL CALL Bash  2026-12-27T00:10:04

````
command:
cd /WORK/PC-9009180; T=/TOOLS; timeout 100 python3 -I $T/list_citing.py 2612.31489 --grep static,capacity,sound,Renyi 2>&1 | cut -c1-220 | tail -20; cat notes_literature.md | cut -c1-420 | head -45

description:
Search papers citing the source and reread the prior-work notes

timeout:
110000
````

### TOOL RESULT  2026-12-27T00:10:05

````
== public issues that name 2612.31489: 0
== papers that cite 2612.31489: 0, 0 with static/capacity/sound/renyi
[setup line removed]
Closest earlier result: X. Zhang and Z. Cui, "When does the static term overtake sound?" (github.com/DelicateNorman/sound-crossing, commit bea5a616, 26 December 2026), eq. (2) and section 10: R_0/Delta R = 1 + (2 log 2 - 1)/d + O(d^-1.5), with no effective cutoff.

## Sources searched

- Papers: arXiv 2612.31489 (origin), 2202.04079, 1807.07357, 2509.25360, 1502.02820, 1602.05752, 1705.00486, 2508.07290, 2608.26377, 1612.00082. None compares R_0 with Delta R beyond d = 10. I read abstracts, headings and word searches, and longer passages only in 2612.31489.
- Citing papers: 2612.31489 has no citing paper in the index. The lists for 2202.04079, 1807.07357, 2509.25360 and 1502.02820 show no title on this comparison except 2612.31489 itself. Two of these lists were filtered by title words (1807.07357 and 1502.02820).
- Public issues: none names PC-9009180, 2612.31489, 2202.04079, 1807.07357, 2509.25360 or 1502.02820. The proposal thread has one automatic comment. No reviewer has proved, sketched or removed anything.
- Theses: seven index searches and two web searches. No title on the static part of capacity growth. The closest title was H. Jiang, "On entanglement dynamics in holographic theories" (Oxford, 2025). I read only its abstract: it treats entropy and reflected entropy, not capacity. I opened no thesis chapter.
- GitHub: the only relevant match in the code search list is the proposers' repository. It has one commit and no issues. I looked through the names of the 606 public repositories of that account and saw no second one on this question. I downloaded five other matches that looked like papers and a word search found nothing related. The other matches I judged by name only. Three repository searches gave no usable count 
- Zenodo and personal pages: three Zenodo queries and three web searches aimed at Zenodo, github.io and home pages. Nothing relevant. The Zenodo queries matched very loosely (thousands of hits, newest eight seen), so they are weak evidence.
- Not checked: the Discoveries page of the site, and the ancillary notebook of arXiv 2612.31489.

## Main target: sign pattern for every integer d >= 4

Abstract statement: a one-parameter family of singular second-order linear ODEs (parameter eps = 1/d) defines a positive integral I(eps) over
momentum of a quadratic form in two solutions fixed at a regular singular point. Show that I(1/d) minus an explicit function is negative for
integers 4 <= d <= 45 and positive for all integers d >= 46.

Searched: the comparison itself, the threshold 46, large-d static response of the planar AdS black brane, capacity growth in the thermofield
double, and validated numerics for parameter-dependent ODEs with a regular singular point.

Found:
- arXiv 2612.31489, Table 1 (cache lines 637-698): uncertified numerical R_0 for d = 3 to 10. Section 9.2 (cache line 1080) says that R_0 "is known only numerically" and that "A large-$d$ expansion of the static problem may give it analytically."
- Proposers' note, eq. (2) and section 10: a written proof that R_0 > Delta R for all sufficiently large d. Its constant is not tracked. The note says that it "does not exclude a delayed or repeated crossing."
- Proposers' note, section 11 and table: uncertified values for each integer 4 to 48 and some larger d, about -0.0129 at 45 and +0.0023 at 46.
- Large-D literature (1502.02820, 1602.05752, 1705.00486, 2508.07290): quasinormal modes, effective equations and static Love numbers. I found no integral of this kind and no effective error constant there.
- Validated ODE methods are standard. I found no general theorem that gives the target as a corollary.

Still new: the certified signs for d = 4 to 45, the certified signs from 46 to a cutoff, and an explicit cutoff. Together they settle the question.
Not new: the expansion, its coefficient 2 log 2 - 1, eventual dominance, and the numerical loc
[... 771 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:10:07

````
command:
UA='Mozilla/5.0 (compatible; generic-research-client)'; for u in "https://api.github.com/repos/DelicateNorman/sound-crossing/commits?per_page=5" "https://api.github.com/repos/DelicateNorman/sound-crossing/contents" "https://zenodo.org/api/records?q=%22capacity+of+entanglement%22+holographic+black+brane&size=5&sort=mostrecent"; do echo "== $u"; curl -s -m 30 -A "$UA" "$u" | python3 -I -c "
import sys,json
try: j=json.load(sys.stdin)
except Exception as e: print('no json',e);sys.exit()
if isinstance(j,dict) and 'hits' in j:
  for h in j['hits']['hits']: print(h['metadata'].get('publication_date'),h['metadata']['title'][:120])
elif isinstance(j,list):
  for c in j: print(c.get('name') or (c['sha'][:8]+' '+c['commit']['author']['date']+' '+c['commit']['message'][:80]))
else: print(str(j)[:200])"; done

description:
Recheck the proposers' repository and Zenodo
````

### TOOL CALL WebSearch  2026-12-27T00:10:08

````
query:
holographic Rényi capacity growth thermofield double static contribution versus sound, dimension threshold d=46, large d expansion black brane zero-frequency

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T00:10:08

````
query:
static gravitational perturbation planar Schwarzschild-AdS zero frequency sound channel master field exact transformation "linear in momentum squared" glueball equation Sturm-Liouville large dimension proof thesis

mode:
standard
````

### TOOL RESULT  2026-12-27T00:10:10

````
== https://api.github.com/repos/DelicateNorman/sound-crossing/commits?per_page=5
bea5a616 2026-12-26T14:32:39Z Compare static and sound terms in holographic capacity growth
== https://api.github.com/repos/DelicateNorman/sound-crossing/contents
README.md
algebra.py
compare.py
gap.png
layout.tex
plot.py
proof.md
proof.pdf
radial.py
results.csv
spectrum.py
static.cpp
trace.jsonl
== https://zenodo.org/api/records?q=%22capacity+of+entanglement%22+holographic+black+brane&size=5&sort=mostrecent
2026-12-25 Lived Experiences of Incarcerated Fathers in Maintaining Paternal Roles: A Phenomenological Study in Nueva Vizcaya Provi
2026-12-27 In vitro antibacterial activity of three commercial detergents and three essential oils against tomato bacterial wilt an
2026-12-26 Filtered, finite-temperature, and multi-cut spectral form factors on the ramp and plateau for orthogonal polynomial ense
2026-12-29 Integrated Multitrophic Aquaculture as an Artificial Ecosystem Asset
2026-12-25 The Carapace as Cosmos — Morla: the adept and the horse before the world-bearing tortoise
````

### TOOL RESULT  2026-12-27T00:10:15

````
Web search results for query: "static gravitational perturbation planar Schwarzschild-AdS zero frequency sound channel master field exact transformation "linear in momentum squared" glueball equation Sturm-Liouville large dimension proof thesis"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2202.04079"},{"title":"Exact Planar Black Hole in AdS-Einstein-Scalar Gravity with IR-Emergent Nearly Conformal Fluid","url":"https://arxiv.org/pdf/2606.31901"},{"title":"Conformal boundaries and the photon sphere of AdS black holes","url":"https://arxiv.org/pdf/2610.40778"},{"title":"Estimating Quantum Gravity Corrections to Correlators near Black Holes","url":"https://arxiv.org/pdf/2405.17570"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1005.4075"},{"title":"Probing Pole Skipping through Scalar-Gauss-Bonnet coupling","url":"https://arxiv.org/pdf/2301.03984"},{"title":"High Energy Physics - Theory","url":"https://arxiv.org/abs/hep-th/0612065"},{"title":"Low-lying gravitational modes in the scalar sector of the global A​d​S4𝐴𝑑subscript𝑆4AdS_{4} black hole","url":"https://ar5iv.arxiv.org/html/hep-th/0612065"},{"title":"Holographic Interpretation of Acoustic Black Holes","url":"https://arxiv.org/pdf/1508.01735"},{"title":"Causality and the AdS Dirichlet problem","url":"https://arxiv.org/pdf/1201.1233"}]

The search didn't turn up the specific result you're after: no source describes an exact transformation of the zero-frequency static sound-channel perturbation into a master field equation that is linear in momentum squared, nor a Sturm-Liouville large-dimension proof tied to glueball spectra.

What the results do cover:

- **Sound-channel master variables:** A 2010 paper on the sound channel of holographic gauge-invariant variables notes that the appropriate choice of gauge-invariant variables (master fields) matters for quasinormal frequencies to reproduce the field theory spectrum (arXiv:1005.4075). A 2012 paper gives explicit gauge-invariant scalar-channel master fields for Schwarzschild-AdS5 (arXiv:1201.1233), which may help you check any transformation.
- **Planar black hole sound modes:** An arXiv paper (2202.04079) describes sound and shear modes in holography as linearized metric perturbations over planar Schwarzschild-AdS black holes, and it mentions additional spatially homogeneous zero modes in the gravitational problem, which is relevant to your zero-frequency setup.
- **Master equations at zero momentum:** A recent paper (arXiv:2606.31901) reduces a coupled scalar–gravity channel to a single master equation, but it is restricted to zero momentum and is described as a consistency check rather than a proof.
- **Glueball and large-dimension links:** None of the results address glueball spectra, large-dimension limits, or a Sturm-Liouville proof. Searching for the Sturm-Liouville structure of holographic master equations or for glueball spectra in AdS black brane backgrounds would be a sensible next step.


````

### TOOL RESULT  2026-12-27T00:10:15

````
Web search results for query: "holographic Rényi capacity growth thermofield double static contribution versus sound, dimension threshold d=46, large d expansion black brane zero-frequency"

Links: [{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.26051v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2305.00157"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1606.08443v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1606.08443v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.26051"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1606.08443v3"},{"title":"Butterflies with rotation and charge","url":"https://arxiv.org/pdf/1604.04099"},{"title":"A Holographic Proof of R\\'enyi Entropic Inequalities","url":"https://arxiv.org/pdf/1606.08443"},{"title":"link.springer.com","url":"https://link.springer.com/10.1007/JHEP10(2022)072"},{"title":"Upper bounds of holographic entanglement entropy growth rate for thermofield double states","url":"https://arxiv.org/pdf/2205.15154"}]

The single search didn't turn up anything on the specific questions in your query: the d=46 threshold, the static versus sound split, or large-d zero-frequency black brane results. The closest hits are about related topics.

- **Capacity and operator growth in a traversable wormhole.** A 2026 preprint links the channel capacity of a Gao-Jafferis-Wall-style traversable wormhole to the time derivative of an out-of-time-ordered correlator, so to operator size growth in the holographic dual. Its growth is bounded by the Einstein gravity value, and stringy corrections give submaximal chaos and slower capacity growth (We show that this capacity is governed by the time derivative of an out-of-time-ordered correlator, hence by operator size growth in the holographic dual, and that its growth is bounded above by the Einstein gravity limit.).
- **Capacity of entanglement.** Nakaguchi and Nishioka define a holographic capacity of entanglement and use it to prove Rényi entropic inequalities. They treat the Rényi parameter as an inverse temperature (Regarding the Rényi parameter as an inverse temperature, we reformulate the entropies in analogy with statistical mechanics). Their paper includes gravity-dual calculations and large- and small-n limits, but the results I saw don't mention d=46.
- **Hyperbolic space volume in even dimensions.** One snippet gives the regularized volume of hyperbolic space for even d, which is the kind of input that appears in capacity calculations. It does not address a dimension threshold.

I found no source on a static versus sound (zero-frequency) decomposition of the thermofield double capacity, and no large-d expansion of black brane results. A more targeted search, such as "large D black brane quasinormal modes" or "sound mode Rényi entropy holography", might find those papers.


````

## ASSISTANT  2026-12-27T00:10:37

The published gaps are the last comparison left. My test script overwrote a class name, so I'm fixing that, and pulling the constants I need for the written proof.

### TOOL CALL Bash  2026-12-27T00:10:44

````
command:
cd /WORK/PC-9009180; date -u
sed -i 's/B=abs(b)$/Bm=abs(b)/; s/np.maximum(1,B)/np.maximum(1,Bm)/' dev/a4.py; sed -i 's/^    \(.*\)B=abs(b)\(.*\)$/    \1Bm=abs(b)\2/' dev/a4.py
cat > out/src/table.py <<'E'
"""Writes the certified enclosures of R_0/Delta R for d = 4..46 and the certified lower bounds for d = 47..400.
Run: python3 -I src/table.py verify.py runs/enclosures.csv   (from inside out/). Uses the functions of verify.py."""
import sys
code=open(sys.argv[1]).read().split("if __name__=='__main__'")[0];ns={};exec(code,ns)
_,ns['QERR'],_=ns['claim2']()
a=list(range(4,47));lo,hi,_=ns['certify'](a,True);b=list(range(46,91));c=list(range(91,401))
l2=ns['certify'](b,False)[0];l3=ns['certify'](c,False,umax=6.3)[0]
with open(sys.argv[2],'w') as f:
    f.write('d,ratio_lower,ratio_upper\n')
    # one unit in the last printed digit is added outward
    for d,x,y in zip(a,lo,hi): f.write('%d,%.9f,%.9f\n'%(d,x-1e-9,y+1e-9))
    for d,x in list(zip(b,l2))[1:]+list(zip(c,l3)): f.write('%d,%.9f,\n'%(d,x-1e-9))
E
cat > dev/a5.py <<'E'
import sys;exec(open(sys.argv[1]).read().split("if __name__=='__main__'")[0].replace("    return all(ok),err,Nmax","    print({k:(round(float(v),5) if abs(v)<1e4 else '%.4g'%v) for k,v in locals().items() if isinstance(v,(float,int)) and k not in 'abX'});print(ok);return all(ok),err,Nmax"))
claim2();ok,w,pos,cnt,ws=corner_check();print(w,pos,cnt,ws)
E
(OMP_NUM_THREADS=1 timeout 100 python3 -I dev/a4.py $PWD/dev $PWD/dl/note/results.csv > dev/a4.log 2>&1)& (cd out; OMP_NUM_THREADS=1 timeout 100 python3 -I src/table.py verify.py runs/enclosures.csv)& OMP_NUM_THREADS=1 python3 -I dev/a5.py out/verify.py; wait; tail -5 dev/a4.log; sed -n '2p;42,48p;90,94p;398p' out/runs/enclosures.csv

description:
Compare with published gaps, write the enclosure table, print lemma constants

timeout:
110000
````

### TOOL RESULT  2026-12-27T00:10:56

````
Sun Dec 27 00:10:44 UTC 2026
{'J': 1.55, 'qmax': 0.82653, 'kG': 0.92176, 'gmin': 0.88478, 'Gm': 1.11522, 'k1': 0.95003, 'Kh': 1.05949, 'fl': 1.22468, 'pq': 0.03704, 'eK': 6.45124, 'cp': 0.375, 'e1': 0.84147, 'I34': 0.94858, 'cplus': 10.59168, 'c': 1.33333, 'cminus': 2.81839, 'M': 66.5199, 'Ex': 12.33896, 'kk': 23.77304, 't4': 9.20538, 'Nmax': '1.128e+09', 'err': 0.00118, 'A0': 124.73042, 'D2': '5.8e+08', 'cs': 14.62056, 'sec': 1.85082, 'tk': 11.3672}
[True, True, True, True, True, True]
-15.825012649761641 0.5112662326089221 32380 [np.float64(-15.825012649761641), np.float64(-15.63348488042952)]
[1]-  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 -I dev/a4.py $PWD/dev $PWD/dl/note/results.csv > dev/a4.log 2>&1 )
[2]+  Done                    ( cd out; OMP_NUM_THREADS=1 timeout 100 python3 -I src/table.py verify.py runs/enclosures.csv )
400 0.0 max |f_G|/e^(1.55|Im u|) = 1.000000 f_G min real -0.130 |K+G log t_b|/e^(J) 1.258 (<=6.46)
400 1.0 max |f_G|/e^(1.55|Im u|) = 0.999941 f_G min real -0.220 |K+G log t_b|/e^(J) 0.363 (<=6.46)
published gaps inside enclosure 45 of 45 ['d', 'sound', 'raw32', 'static', 'gap', 'scaled', 'half_share']
4 2.3874346221497005 2.3883504 2.3896702807834056
10 13.84309630863413 13.844313 13.845976467198744
4,0.740586086,0.741279593
44,0.999793512,0.999813846
45,0.999904345,0.999924008
46,1.000006887,1.000025911
47,1.000072457,
48,1.000160857,
49,1.000242864,
50,1.000318999,
92,1.001246235,
93,1.001249511,
94,1.001252440,
95,1.001255039,
96,1.001257326,
400,1.000622658,
````

## ASSISTANT  2026-12-27T00:11:16

All 45 published gaps and both values from the source paper fall inside my certified enclosures. The mathematics is settled, so I'm writing the full proof now.

### TOOL CALL Bash  2026-12-27T00:14:02

````
command:
cd /WORK/PC-9009180; cat > out/proof.md <<'E'
# The static term overtakes sound exactly at dimension 46

## 0. Statement

Notation of the problem: $\epsilon=1/d$, $\lambda=1-2\epsilon$, $c=(1-\epsilon)/(2\lambda)$, $X=1+1/\lambda$, $v_E=X^{\epsilon-1}/\sqrt\lambda$,
$w=x^\lambda/(x^\lambda+u^2)$, $F=cw-w^2/2$, and $((1-x)w^2Z')'=F'Z$ on $0<x\le X$. $G$ is analytic at $x=1$ with $G(1)=1$. $U$ is bounded at
$x=0$ and $U+G\log|1-x|$ is analytic at $x=1$. $\mathcal LZ=Z(X)-XZ'(X)/(1-\epsilon)$, $\Delta R=v_E(d-1)^{3/2}$, and
$$R_0=\frac{v_E\lambda}{\pi\sqrt{2(1-\epsilon)}}\int_0^\infty D\,du,\qquad D=(1+u^2)^2w(X)^4\left[(\mathcal LU)^2+\pi^2(\mathcal LG)^2\right].$$

**Theorem.** (a) $R_0<\Delta R$ for every integer $4\le d\le45$. (b) $R_0>\Delta R$ for every integer $d\ge46$.
(c) For every integer $d\ge401$, $R_0/\Delta R\ge1+(2\log2-1)/d-7.6\,d^{-3/2}$ and this is larger than 1.
(d) $R_0-\Delta R\in[-0.01418,-0.01126]$ at $d=45$ and $R_0-\Delta R\in[0.00106,0.00397]$ at $d=46$.

So the answer to the question is yes.

Since $d-1=(1-\epsilon)/\epsilon$,
$$\frac{R_0}{\Delta R}=\frac{\epsilon^{3/2}\lambda}{\pi\sqrt2(1-\epsilon)^2}\,I_0,\qquad I_0=\int_0^\infty D\,du. \tag{1}$$

**Plan.** Section 1 maps the problem exactly to an equation that is linear in $b=u^2$. Sections 2 to 4 use this to bound $D$ in a complex sector,
so that the trapezoidal rule has an explicit error (Section 5). Sections 6 and 7 give explicit lower and upper bounds for small $b$.
Section 8 encloses $D$ at the nodes. Sections 9 and 10 bound the tail. Section 11 treats all $d\ge401$ at once. Section 12 collects the proof.

**Further notation.** $b=u^2$, $B=|b|$, $s=\log x$, $\mu=2\epsilon/\lambda$, $m=1+\mu=1/\lambda$, so $X=1+m=2+\mu$, and $n_0=(1-\epsilon)/2$.
For $d\ge4$: $0<\mu\le1$, $1<m\le2$, $\tfrac12\le\lambda<1$, $\tfrac38\le n_0<\tfrac12$. A subscript $s$ is a derivative in $s$. $\kappa=1/x-1$ and
$\hat\kappa=-\kappa$ (positive for $x>1$). $E=x^{-\lambda}$, $\beta=bE$, so $w=1/(1+\beta)$. Useful: $E/\kappa=x^{2\epsilon}/(1-x)$, $\kappa_s/\kappa=-1/(1-x)$.

## 1. Exact reformulation

Define for $0<x<X$
$$p=(1-x)\frac{(x+\mu)^2}{(X-x)^2},\quad q=n_0x^{-\lambda-1}\frac{(x+\mu)^2}{(X-x)^2},\quad P=\frac px,\quad W=xq,\quad y_0=\frac{x+\mu}{X-x},\quad
L=\frac{(y_0)_s}{y_0}=\frac{2mx}{(x+\mu)(X-x)}.$$

**Lemma 1.** For a solution $Z$ of the original equation put
$$f=(1+b)w^2\left\{\Big[1+\beta\frac{X-x}{x+\mu}\Big]Z-\frac{4\kappa(1-x)}{x+\mu}Z_s\right\}. \tag{2}$$
Then $(pf')'=b\,q\,f$, that is $(Pf_s)_s=bWf$. Let $f_G,f_U$ be the images of $G,U$. Then $f_G$ is the solution analytic at 1 with $f_G(1)=1$. $f_U$ is the
unique solution with $f_U\to0$ at $x=0$ such that $f_U+f_G\log|1-x|$ is analytic at $x=1$. Moreover
$$D=f_U(X)^2+\pi^2f_G(X)^2 .$$

*Proof.* In the variable $s$ the original equation is $Z_{ss}=a_1Z_s+a_0Z$ with $a_1=\frac1{1-x}-2\lambda(1-w)$ and $a_0=\lambda\beta(c-w)/\kappa$.
Write (2) as $f=(1+b)(AZ+QZ_s)$. Then $Pf_s=(1+b)(CZ+D_1Z_s)$ with $C=P(A_s+Qa_0)$, $D_1=P(A+Q_s+Qa_1)$, and $(Pf_s)_s=bWf$ is equivalent to
the two identities $C_s+D_1a_0=bWA$ and $C+(D_1)_s+D_1a_1=bWQ$. All of these are identities of rational functions in $x,\mu,\beta$ with the derivation
$x\partial_x-\lambda\beta\partial_\beta$. The checker verifies them symbolically (claim 1), together with
$A(X)=w(X)^2$, $Q(X)=-w(X)^2/(1-\epsilon)$, $(1+b)A(1)=1$, $Q(1)=0$. As $Z_s(X)=XZ'(X)$, the values at $X$ give $f(X)=(1+b)w(X)^2\mathcal LZ$. This is the formula for $D$.

At $x=1$: $f_G(1)=1$ and $f_G$ is analytic. Write $U=-G\log|1-x|+A_0$ with $A_0$ analytic. Then $f_U=-f_G\log|1-x|+{}$analytic, because the only extra term is
$(1+b)QG\,x/(1-x)$ and $Q$ has a double zero at $x=1$.

At $x\to0$: $w=O(x^\lambda)$. The flux $j=(1-x)w^2Z'=\kappa w^2Z_s$ satisfies $j_s=F_sZ$ with $F_s=O(x^\lambda)$. As $U$ is bounded, $j$ has a limit. If the limit
were not zero, $U$ would grow like $\int ds/(\kappa w^2)$, and $1/(\kappa w^2)$ is of the order $x^{1-2\lambda}$ with $1-2\lambda\le0$ for $d\ge4$, so this integral diverges.
Hence $j\to0$ and $j=O(x^\lambda)$. The two terms in (2) are $O(w^2\beta/\mu)=O(x^\lambda)$ and $O(j/\mu)=O(x^\lambda)$, so $f_U=O(x^\lambda)$.

Uniqueness. Let $f$ be a solution with $f=O(x^\lambda)$ at 0 and flux $\phi=pf'$. Then $\phi'=bqf=O(1/x)$, so $\phi=O(1+|\log x|)$ and $f=O(x(1+|\log x|))$. Then $qf$ is integrable and $\phi$ has a limit $\phi(0)$.
The Volterra equation $f(x)=\int_0^x\frac1{p}\big(\phi(0)+b\int_0^tqf\big)dt$ is a contraction on a short interval in the norm $\sup|f|/x$, because $\int_0q(t)t\,dt<\infty$. So $f$ is determined by $\phi(0)$ up to
a factor. In particular the solutions with $f(0)=0$ form a line. A solution on this line with $\phi(1)=0$ is zero for $b>0$, since
$\int_0^1(p f'^2+bqf^2)dx=[\phi f]_0^1=0$. A solution with $f+f_G\log|1-x|$ analytic has $\phi(1)=\lim(1-x)\cdot\frac1{1-x}=1$. So $f_U$ is unique. $\square$

**Conventions.** $\phi=pf'=Pf_s$ is the flux. $f_G$ has flux zero at $x=1$ and $f_U$ has flux 1 there. Let $K$ be the solution with $K+f_G\log|1-x|$ analytic and
zero at $x=1$. Then $f_U=K+\tau f_G$ with $\tau(b)=\lim_{x\to1}\big(f_U+\log|1-x|\big)$. From now on $G$ means $f_G$. So
$$D(b)=(K(X)+\tau G(X))^2+\pi^2G(X)^2. \tag{3}$$

**The function $\chi$.** Put $\chi=\phi/y_0$. Then (symbolic check, claim 1)
$$\chi_{ss}+\lambda\chi_s+\Big[V-\frac{n_0bE}\kappa\Big]\chi=0,\qquad V=\frac{2\mu x}{(x+\mu)^2}. \tag{4}$$
The point $X$ is not singular here. From $\phi_s=bWf$ one gets $f=(\chi_s+L\chi)(X-x)/((x+\mu)n_0bE)$, hence
$$f(X)=\frac{\lambda X^{1+\lambda}}{(1-\epsilon)b}\chi(X),\qquad \frac{\lambda X^{1+\lambda}}{1-\epsilon}=2(1+m)^{1/m}\le4 . \tag{5}$$
Since $y_0(1)=1$: $\chi_U(0)=1$ and $\chi_G=n_0b\,(s+O(s^2))$, and $\chi_U+\chi_G\log|s|$ is analytic at $s=0$, because $\log|1-x|-\log|s|=\log((e^s-1)/s)$ is analytic. The function
$V=1/(2\cosh^2((s-\log\mu)/2))$ satisfies $0<V\le\frac12$ on the real line, $V\le2\mu$ for $x\ge1$, and
$$|V|\le\frac1{2\cos^2(\varphi/2)}\quad\text{for }|\mathrm{Im}\,s|\le\varphi<\pi, \tag{6}$$
because $|\cosh(z/2)|^2=\cosh^2(\mathrm{Re}\,z/2)-\sin^2(\mathrm{Im}\,z/2)$.

**The case $b=0$.** With unit flux $f'=1/p=\frac1{1-x}+\frac{4m}{(x+\mu)^2}$. So $\tau(0)=4m/\mu-4=4/\mu$, and $K_0(x)=-\log|x-1|+4-\frac{4m}{x+\mu}$, $K_0(X)=2-\log m$.

## 2. Real and complex $b$: the function $\tau$

**Lemma 2.** $\tau$ is analytic on $\mathbb C\setminus(-\infty,0]$ and extends continuously to $b=0$ along $b\ge0$. It is nonincreasing on $[0,\infty)$, so $\tau(b)\le4/\mu$ there. For $|\arg b|=\theta<\pi$, $B=|b|$ and $R>B$,
$$|\tau(b)-\tau(R)|\le\frac1{\cos(\theta/2)}\,\frac{|R-b|}{R-B}\,\big(\tau(B)-\tau(R)\big). \tag{7}$$
*Proof.* Fix $\delta\in(0,1)$ and $e=1-\delta$. Let $H$ be the Hilbert space of functions on $(0,e)$ with $f(0)=0$ and norm $\|f\|^2=\int_0^ep|f'|^2dx<\infty$. On $(0,e)$ $p$ is bounded below, so $|f(x)|^2\le C_1x\|f\|^2$, and
$\int_0^eq|f|^2\le C_2\|f\|^2$ since $\int_0x^{-\lambda}dx<\infty$. Hence $\langle Tf,g\rangle=\int_0^eqf\bar g$ defines a bounded operator $T\ge0$, and $f(e)=\langle f,\eta\rangle$ for some $\eta\in H$. The solution of
$(pf')'=bqf$ with $f(0)=0$ and $\phi(e)=1$ is $f=(1+bT)^{-1}\eta$ for $b\notin(-\infty,0)$. So its value at $e$ is
$C_\delta(b)=\int\frac{d\nu(t)}{1+bt}$ with a finite positive measure $\nu$ on $[0,\|T\|]$. It is nonincreasing for $b\ge0$. Further $|1+bt|\ge\cos(\theta/2)(1+Bt)$, because $|1+re^{i\theta}|^2=(1+r)^2-4r\sin^2(\theta/2)$. Therefore
$$|C_\delta(b)-C_\delta(R)|\le\int\frac{|R-b|\,t\,d\nu}{|1+bt|(1+Rt)}\le\frac{|R-b|}{\cos(\theta/2)(R-B)}\int\frac{(R-B)\,t\,d\nu}{(1+Bt)(1+Rt)}=\frac{|R-b|}{\cos(\theta/2)(R-B)}\big(C_\delta(B)-C_\delta(R)\big).$$
Let $f_b$ be a nonzero solution with $f_b(0)=0$. Its flux at 1 is not zero for $b\notin(-\infty,0)$: otherwise $\int_0^1(p|f'|^2+bq|f|^2)=0$, which is impossible. Normalise the flux at 1 to 1. Then $f_b(e)=-\log\delta+\tau(b)+o(1)$ and $\phi_b(e)=1+O(\delta|\log\delta|)$, so
$C_\delta(b)+\log\delta\to\tau(b)$. The inequalities pass to the limit. Analyticity holds because $\tau$ is a quotient of functions analytic in $b$ whose denominator, the flux at 1, does not vanish. $\square$

**Lemma 3.** Let $b=B>0$ be real. Then $-\log B-2.85\le\tau(B)\le-\log B+10.7$ for $B\ge1$, and $\tau(B)\le14.63/B$ for $B\le1$.

*Proof.* We use two variational principles for $C_\delta$. For $g\in H$: $C_\delta\ge2g(e)-\int(pg'^2+bqg^2)$, with equality for the solution. For absolutely continuous $\sigma$ on $[0,e]$ with
$\sigma(e)=1$ that vanishes near 0: $C_\delta\le\int\big(\frac{\sigma^2}p+\frac{\sigma'^2}{bq}\big)$. The second follows from $\frac{\sigma^2}p\ge2\sigma f'-pf'^2$, $\frac{\sigma'^2}{bq}\ge2\sigma'f-bqf^2$ and $\int(\sigma f)'=C_\delta$.

*Upper bound, $B\ge1$.* Let $t_1=1/(2B)\le\frac12$ and $\sigma_0=1-(1-x)/t_1$ on $[1-t_1,1]$, zero elsewhere, $\sigma=\sigma_0/\sigma_0(e)$, and let $\delta\to0$. The factor $\sigma_0(e)^{-2}=1+O(\delta)$ does not matter in the limit.
(i) $\int\sigma_0^2/(1-x)=\log(t_1/\delta)-\frac32+o(1)$. (ii) $\frac{4m}{(x+\mu)^2}$ is decreasing in $\mu$ for $x\le1$, so it is at most $4/x^2\le16$, and $\int16\sigma_0^2=16t_1/3\le\frac83$.
(iii) $\frac1q=\frac{x^{\lambda+1}}{n_0}\big(\frac{X-x}{x+\mu}\big)^2\le\frac83(2-x)^2x^{-1/2}$, because $\frac{2+\mu-x}{x+\mu}$ is decreasing in $\mu$ and $\lambda\ge\frac12$. This bound is decreasing in $x$, so its mean over $[1-t_1,1]$ is at most its mean over
$[\frac12,1]$, which is $\frac83\cdot2I$ with $I=\int_{1/2}^1(2-x)^2x^{-1/2}dx\le0.9486$. So $\int\frac{\sigma_0'^2}{Bq}\le\frac1{Bt_1}\cdot\frac83\cdot2I=\frac{32}3I$. In total $\tau\le-\log B-\log2-\frac32+\frac83+\frac{32}3I\le-\log B+10.6$.

*Lower bound, $B\ge1$.* Let $t_1=1/(4B)$, $g=0$ on $[0,1-t_1]$ and $g'=1/p$ on $[1-t_1,e]$. Then $2g(e)-\int pg'^2=g(e)\ge\log(t_1/\delta)$. With $t=1-x$, $g\le\log(t_1/t)+\int_{3/4}^14x^{-2}dx=\log(t_1/t)+\frac43$. On $[\frac34,1]$ $q\le\frac12\cdot\frac{16}9$, because
$x+\mu\le X-x$ and $x^{-\lambda-1}\le x^{-2}$. And $\int_0^{t_1}(\log\frac{t_1}t+\frac43)^2dt=t_1(2+\frac83+\frac{16}9)$. So $\tau\ge-\log B-\log4-\frac89\cdot\frac14\cdot\frac{58}9\ge-\log B-2.82$.

*Upper bound, $B\le1$.* The solution with unit flux at 1 is increasing and its flux is increasing. So $1\ge B\int_{1/2}^1qf\ge Bf(\frac12)\int_{1/2}^1q$. Here $q\ge\frac38x^{1-\lambda}(2-x)^{-2}$, since $\frac{x+\mu}{X-x}\ge\frac x{2-x}$, and $x^{1-\lambda}\ge2^{-1/2}$. So
$\int_{1/2}^1q\ge\frac38\cdot2^{-1/2}\cdot\frac13$ and $f(\frac12)\le11.32/B$. Finally $f(e)-f(\frac12)\le\int_{1/2}^e\frac{dx}p\le\log\frac1{2\delta}+4$. So $\tau\le11.32/B+3.31\le14.63/B$. $\square$

## 3. Solutions beyond the horizon for complex $b$

For $x>1$ write $|p|=-p$ and $\Pi=|p|/x$. The equation reads $f_s=-\phi/\Pi$, $\phi_s=bWf$. The product $\Pi W=|p|q=n_0x^{-\lambda-1}(x-1)y_0^4$ is increasing on $(1,X)$, because its logarithmic derivative in $x$ is at least
$\frac1{x-1}-\frac2x+\frac4{x+\mu}+\frac4{X-x}>0$ (use $2x\ge x+\mu$). For $\mathcal N>0$ let $e=|f|^2+\frac{|\phi|^2}{\mathcal N\Pi W}$. Then
$$e_s\le\frac2\Pi\mathrm{Re}\Big[\bar\phi f\Big(\frac b{\mathcal N}-1\Big)\Big]\le\Big|\frac b{\mathcal N}-1\Big|\sqrt{\mathcal N}\,\sqrt{W/\Pi}\;e. \tag{8}$$
Write $b=u^2$ with $u=\sqrt B\,e^{i\theta/2}$. For $\mathcal N=B$ the factor is $2\sin(|\theta|/2)\sqrt B=2|\mathrm{Im}\,u|$. The total "length" is
$$J=\int_0^{\log X}\sqrt{W/\Pi}\,ds=\sqrt{n_0}\int_1^Xx^{\epsilon-1}(x-1)^{-1/2}dx\le\sqrt{n_0}X^\epsilon\,2\arctan\sqrt{X-1}\le1.55 , \tag{9}$$
checked on 2000 cells in $\epsilon\in[0,\frac14]$ (claim 2). Since $e_G=1$ at $s=0$, (8) gives $|G|\le e^{J|\mathrm{Im}\,u|}$ on $[1,X]$, and $|G|\le1$ for real $b>0$.

**Near the horizon.** Let $t=x-1$, $t_b=\frac1{8\max(1,B)}$, $\hat K=K+G\log t_b$. For $0<t\le t_b$: $\frac1{|p|}=\frac1t-\frac{4m}{(x+\mu)^2}\le\frac1t$ and $q\le q_*=\frac12(\frac97)^2$. From $G-1=-\int\frac1{|p|}\int bqG$ we get $|G-1|\le k_GBt$ with
$k_G=q_*/(1-q_*/8)\le0.922$. So $g_-:=1-k_G/8\le|G|\le1+k_G/8=:g_+$. The Wronskian gives $(K/G)'=-\frac1{|p|G^2}$, hence with $\frac{4m}{(x+\mu)^2}\le4$
$$\Big|\frac KG+\log t\Big|\le\int_0^t\Big|\frac1{|p|G^2}-\frac1{t'}\Big|dt'\le k_1:=\frac{4/8+(k_G/8)(1+g_+)}{g_-^2}\le0.951 .$$
So $|\hat K(t_b)|\le g_+k_1\le1.06$. The flux of $\hat K$ is $1+b\int q\hat K$, and $|\hat K|\le g_+(k_1+\log(t_b/t))$, so at $t_b$ it is at most $1+\frac{q_*g_+}8(k_1+1)\le1.225$. Finally $\mathcal N|p|q\ge\frac38(\frac89)^2\frac18\ge0.0370$ at $t_b$
with $\mathcal N=\max(1,B)$. Together $\sqrt{e_{\hat K}(t_b)}\le e_K:=6.46$ (computed value 6.4513).

## 4. Bound for $D$ in the sector $|\arg b|\le2$, $|\mathrm{Im}\,u|\le1$

Note $f_U=\hat K+(\tau-\log t_b)G$ and $|D|\le(|f_U(X)|+\pi|G(X)|)^2$. Put $\Sigma=1/\cos1$, so $1/\cos(\theta/2)\le\Sigma$.

**Lemma 4.** (a) If $B\ge1$ then $|D|\le D_2/B$ with $D_2\le5.9\cdot10^8$. (b) If $B\le1$ then $|D|\le2A_0^2+2k_\tau^2\,(\tau^+)^2$ with $A_0\le124.8$, $k_\tau\le11.37$, $\tau^+=\min(4/\mu,14.63/B)$.

*Proof of (a).* Use (7) with $R=4B$: $|R-b|/(R-B)\le\frac53$. By Lemma 3 $|\tau(b)+\log8B|\le\Sigma\frac53(c_++c_-+\log4)+c_++\log2$ with $c_+=10.592$ and $c_-=2.819$. So with $\mathcal N=B$ the solutions $f_U$ and $\pi G$ together satisfy
$\sqrt{e_U}+\pi\sqrt{e_G}\le M e^{\mathcal J(x)}$ on $[1+t_b,X)$, where $\mathcal J(x)=|\mathrm{Im}\,u|\int_0^{\log x}\sqrt{W/\Pi}ds$ and $M=e_K+\pi+|\tau+\log8B|\le66.6$. At $X$ the factor $(X-x)^{-4}$ in $\Pi W$ is not a problem for $f$, but we need $\chi$ to be able to gain the factor $1/B$. Let $x_2=1+\frac m2$. There $y_0=3$.
Let $\chi$ belong to $f_U$ or $\pi G$, and let $M'$ be the bound of its $\sqrt e$ at $x_2$. Then:
$|\chi|=|\phi|/3\le\frac13\sqrt{B\,n_0x_2^{-\lambda-1}\frac m2\,81}\;M'\le1.5\sqrt B\,M'$, as $n_0x_2^{-\lambda-1}\frac m2\le\frac12(x_2-1)x_2^{-3/2}\le0.18$ for $x_2\in[1.5,2]$. Next $\chi_s=bWf/y_0-L\chi$, $W/y_0=3n_0x_2^{-\lambda}\le1.5$ and $L=\frac{8x_2}{3m}=\frac8{3m}+\frac43\le4$. So $|\chi_s|\le7.5BM'$.

On $[x_2,X]$ put $\mathcal Q=n_0E/\hat\kappa=W/\Pi$ and $e_\chi=|\chi|^2+\frac{|\chi_s|^2}{B\mathcal Q}$. From (4), $\mathcal Q_s/\mathcal Q=-\lambda-\frac1{x-1}$, and so
$$(e_\chi)_s\le\Big[2|\mathrm{Im}\,u|\sqrt{\mathcal Q}+\Big(\frac1{x-1}-\lambda\Big)^++\frac V{\sqrt{B\mathcal Q}}\Big]e_\chi .$$
Here $\int\frac{ds}{x-1}=\log\frac{x-1}x\big|_{x_2}^X=\log\frac{2+m}{1+m}\le\log\frac32$. $\mathcal Q$ is decreasing, so $\mathcal Q\ge\mathcal Q(X)=n_0X^{1-\lambda}/m\ge\frac3{16}$, and $\log(X/x_2)\le\log\frac32$, so $\frac12\int V/\sqrt{\mathcal Q}\,ds\le\frac12\cdot\frac12\cdot2.31\cdot0.406\le0.24$. At $x_2$, $\mathcal Q\ge n_0\ge\frac38$ since $x_2-1\le1$.
So $\sqrt{e_\chi(x_2)}\le\sqrt B\,M'(2.25+56.25\cdot\frac83)^{1/2}\le12.34\sqrt B\,M'$, and $|\chi(X)|\le12.34\sqrt{1.5}\,e^{0.24}e^{|\mathrm{Im}\,u|J}\sqrt B\,M_0'$, where $M'_0$ is the constant before the growth factor $e^{\mathcal J}$. Adding the two solutions and using (5):
$|D|\le\frac{16}{B^2}\,B\,(12.34\sqrt{1.5}e^{0.24})^2M^2e^{2J}=D_2/B$.

*Proof of (b).* Take $\mathcal N=1$ in (8). For $B\le1$, $|\theta|\le2$ we have $|b-1|\le2\sin1$ (the maximum of the convex function is at the corner $B=1$, $|\theta|=2$). So all $\sqrt e$ grow by at most $e^{J\sin1}$. Also $\log t_b=-\log8$. Use (7) with $R=4$: $\frac{|4-b|}{4-B}\le\frac53$, $\tau(B)\le\tau^+$ and
$-\tau(4)\le\log4+c_-$, $|\tau(4)|\le\max(c_+-\log4,c_-+\log4)=:t_4$. So $\sqrt{|D|}\le A_0+k_\tau\tau^+$ with $k_\tau=\Sigma\frac53e^{J\sin1}$ and $A_0=e^{J\sin1}\big[e_K+\Sigma\frac53(\log4+c_-)+t_4+\log8+\pi\big]$. $\square$

## 5. The trapezoidal rule

Substitute $u=\log(1+e^v)$, so $I_0=\int_{\mathbb R}\Psi(v)dv$ with $\Psi(v)=D(u(v)^2)\varrho(v)$, $\varrho=\frac{du}{dv}=\frac1{1+e^{-v}}$. The step is $h=0.22$.

**Lemma 5.** For $4\le d\le400$: $\big|h\sum_{n\in\mathbb Z}\Psi(nh)-I_0\big|\le\dfrac{2N}{e^{2\pi/h}-1}\le0.00119$ with $N=1.5\cdot10^9$.

*Proof.* Let $v=\xi+i\eta$, $0\le\eta\le1$ (the case $\eta<0$ is the complex conjugate). As $\cos\eta>0$, $|1+e^{-v}|\ge\max(1,e^{-\xi})$, so $|\varrho|\le\min(1,e^\xi)$. Also $\arg\varrho\in[0,\eta]$. Since $u=\int_{-\infty}^\xi\varrho(\xi'+i\eta)d\xi'$, $\arg u\in[0,\eta]$ and $|u|\le e^\xi$. Moreover
$\mathrm{Im}\,u=\arg(1+e^v)\in[0,\eta]$. So $b=u^2$ lies in the region of Lemma 4, where $D$ is analytic by Lemma 2 (the functions $K(X),G(X)$ are entire in $b$). The two factors $\varrho$ and $u$ have arguments that differ by at most 1, so $\frac{d|u|}{d\xi}\ge|\varrho|\cos1$. Therefore on each line
$$\int|\Psi|d\xi\le\Sigma\int_0^\infty\sup|D|\,d\rho\le\Sigma\Big[2A_0^2+2k_\tau^2\int_0^\infty\min\Big(\frac4\mu,\frac{14.63}{\rho^2}\Big)^2d\rho+D_2\int_1^\infty\frac{d\rho}{\rho^2}\Big]=\Sigma\Big[2A_0^2+\frac83k_\tau^2\Big(\frac4\mu\Big)^{3/2}\sqrt{14.63}+D_2\Big].$$
This is decreasing in $\mu$, and at $d=400$ it is at most $1.13\cdot10^9\le N$ (claim 2). Also $\Psi\to0$ uniformly in the strip as $\xi\to\pm\infty$ by Lemma 4 and $|\varrho|\le e^\xi$.

The function $\Psi(v)/(e^{2\pi iv/h}-1)$ has residue $\frac h{2\pi i}\Psi(nh)$ at $v=nh$. Integrate it around rectangles with vertical sides at $\pm(k+\frac12)h$ and horizontal sides $\mathrm{Im}\,v=\pm1$ and let $k\to\infty$:
$h\sum\Psi(nh)=\int_{\mathrm{Im}\,v=-1}\frac{\Psi\,dv}{e^{2\pi iv/h}-1}-\int_{\mathrm{Im}\,v=1}\frac{\Psi\,dv}{e^{2\pi iv/h}-1}$. On the lower line $|e^{2\pi iv/h}|=e^{2\pi/h}$. On the upper line $\frac1{\zeta-1}=-1-\frac\zeta{1-\zeta}$ with $|\zeta|=e^{-2\pi/h}$, and the term $-1$ gives $\int_{\mathrm{Im}\,v=1}\Psi=I_0$.
Both remaining integrals are at most $N/(e^{2\pi/h}-1)$. $\square$

All $\Psi(nh)$ are positive. So any partial sum minus $0.00119$ is a lower bound for $I_0$.

## 6. A lower bound for $\tau$ by a trial function

Let $b>0$, $\omega=b/2$, $\mathcal L_X=\log(X/m)$, $L_2=\mathcal L_X/X$, $L_3=\frac{1/m-\mathcal L_X}{2X}$, $\mathrm{Li}=\frac{\pi^2}{12}-\frac{\log^22}2=\mathrm{Li}_2(\frac12)$, $L_1=\mathrm{Li}-1.3863\frac\mu{2X}-mL_2$, $M_*=0.5823$, $\gamma=2\epsilon+2\omega$ and
$$\bar S=m^2\Big\{\omega^2\big[\mathcal L_X-\tfrac1X-2\omega L_1+2M_*\omega^2\big]+\mu\big[\tfrac1{2m^2X}-2\omega L_3+0.111\,\omega^2\big]+bn_0\big[\tfrac1{mX}-\gamma L_2+\tfrac{\gamma^2}2M_*\big]\Big\},$$
$$\underline N=1-\omega(1-m\mathcal L_X)+m\omega^2(\mathcal L_X-\mathrm{Li})-\tfrac{0.0901}2m\omega^3-\tfrac{\mu(1+\omega)}X+m\mu(1+\omega)\big(\omega L_2-\tfrac{M_*}2\omega^2\big)-bn_0m\big(\tfrac{\mathcal L_X}m+0.9635\mu\big).$$

**Lemma 6.** If $\underline N>0$ then $\tau(b)\ge\underline\tau:=\dfrac4X-bn_0\Big(\dfrac{\pi^2}6+4\zeta(3)\mu+\dfrac{\pi^2}3\mu^2\Big)+\dfrac{\underline N^2}{\bar S}$.

*Proof.* In the first principle of Lemma 3 take $g=\ell+Ak$ with $\ell=-\log(1-x)$, $k=\frac{mx^{1+\omega}}{x+\mu}$, $k(1)=1$, and let $\delta\to0$. All integrals below are over $(0,1)$. As $(X-x)^2-(x+\mu)^2=4m(1-x)$,
$$2\ell(e)-\int_0^ep\ell'^2+\log\delta=\log\tfrac1\delta-\int_0^e\Big(\frac1{1-x}-\frac{4m}{(X-x)^2}\Big)\to4m\Big(\frac1m-\frac1X\Big)=\frac4X .$$
So $\tau\ge\frac4X-bQ_{\ell\ell}+2AN-A^2S$ with $Q_{\ell\ell}=\int q\ell^2$, $N=1-\int p\ell'k'-b\int q\ell k$, $S=\int pk'^2+b\int qk^2$. The choice $A=N/S$ gives $N^2/S$. It remains to show $Q_{\ell\ell}\le n_0(\dots)$, $N\ge\underline N$ and $S\le\bar S$. We use
$x^a\le1+a\log x+\frac{a^2}2\log^2x$ for $0<x\le1$, $a\ge0$, that is $e^{-y}\le1-y+\frac{y^2}2$ for $y\ge0$, and the elementary integrals
$$\int\frac{dx}{(X-x)^2}=\frac1{mX},\quad\int\frac{x\,dx}{(X-x)^2}=\frac1m-\mathcal L_X,\quad\int\frac{(1-x)dx}{(X-x)^2}=\mathcal L_X-\frac1X,\quad\int\frac{x\,dx}{(X-x)^3}=\frac1{2m^2X},$$
$$\int\frac{-\log x\,dx}{(X-x)^2}=L_2,\quad\int\frac{-x\log x\,dx}{(X-x)^3}=L_3,\quad\int\frac{-\log x\,dx}{X-x}=\mathrm{Li}_2(\tfrac1X),\quad\int\frac{\log^2x\,dx}{(X-x)^2}=\frac2X\mathrm{Li}_2(\tfrac1X)\le\mathrm{Li}_2(\tfrac12)<M_* .$$
(Antiderivatives: $\frac x{X(X-x)}$ of $(X-x)^{-2}$ and $\frac{x^2}{2X(X-x)^2}$ of $x(X-x)^{-3}$, then integration by parts.) The constants $\int\frac{x\log^2x}{(2-x)^3}=0.05545\ldots<0.0555$, $\int\frac{x\log^2x}{(2-x)^2}=0.09005\ldots<0.0901$ and $\int\frac{-\log(1-x)}{x(2-x)^2}=0.96342\ldots<0.9635$ bound the same integrals with $2$ replaced by $X\ge2$.

*$Q_{\ell\ell}$.* $q\ell^2=n_0x^{2\epsilon}(1+\frac\mu x)^2\frac{\ell^2}{(X-x)^2}$. Use $\int\frac{\ell^2}{(2-x)^2}=\frac{\pi^2}6$, and with $X-x\ge1$, $\int\frac{\ell^2}x=2\zeta(3)$ and $\int\frac{\ell^2}{x^2}=\frac{\pi^2}3$.

*$N$.* $k'=mx^\omega\frac{\omega x+\mu(1+\omega)}{(x+\mu)^2}$ and $p\ell'=y_0^2$, so $\int p\ell'k'=m\omega\int\frac{x^{1+\omega}}{(X-x)^2}+m\mu(1+\omega)\int\frac{x^\omega}{(X-x)^2}$. Expand $x^\omega$. In the first integral
$-\int\frac{x\log x}{(X-x)^2}=X L_2-\mathrm{Li}_2(\frac1X)\ge\mathcal L_X-\mathrm{Li}$. And $\int q\ell k=n_0m\int x^{2\epsilon+\omega}(1+\frac\mu x)\frac\ell{(X-x)^2}\le n_0m\big(\frac{\mathcal L_X}m+0.9635\mu\big)$, where $\int\frac\ell{(X-x)^2}=\int\frac{1-x}{m(X-x)}\frac{dx}{1-x}=\frac{\mathcal L_X}m$.

*$S$.* $pk'^2=m^2x^{2\omega}\frac{1-x}{(X-x)^2}\big(\omega+\frac\mu{x+\mu}\big)^2$. Since $\frac d{dx}\big[x^{2\omega}\frac{\mu x}{x+\mu}\big]=x^{2\omega}\big[\frac{2\omega\mu}{x+\mu}+\frac{\mu^2}{(x+\mu)^2}\big]$ and $\frac d{dx}\frac{1-x}{(X-x)^2}=-\frac{x+\mu}{(X-x)^3}$, integration by parts gives exactly
$$S=m^2\int\Big\{\omega^2x^{2\omega}\frac{1-x}{(X-x)^2}+\mu\frac{x^{1+2\omega}}{(X-x)^3}+bn_0\frac{x^{2\epsilon+2\omega}}{(X-x)^2}\Big\}dx .$$
Expand the powers. In the first term $-\int\frac{(1-x)\log x}{(X-x)^2}=\mathrm{Li}_2(\frac1X)-mL_2\ge L_1$, because $\mathrm{Li}_2'(z)=-\frac{\log(1-z)}z$ is increasing and equals $2\log2<1.3863$ at $\frac12$, and $\frac12-\frac1X=\frac\mu{2X}$. $\square$

The checker confirms the two derivative identities symbolically.

## 7. Small real $b$: values at $X$

Let $r_1=n_0mX^{2\epsilon}$, $\underline G=1-br_1(1-\log2)$ and $\underline K=2-\log m-br_1\big(4-2\log2-\frac{\pi^2}6\big)$.

**Lemma 7.** Let $b>0$ and $\underline G>0$, $\underline K>0$. Then $\underline G\le G(X)\le1$ and $\underline K\le K(X)\le2-\log m$. Hence:
(a) if also $\underline N>0$ and $\underline\tau>0$, $D(b)\ge D_{\rm low}:=(\underline K+\underline\tau\,\underline G)^2+\pi^2\underline G^2$.
(b) if $b\le1$, $D(b)\le D_0:=(\frac4\mu+2-\log m)^2+\pi^2$.

*Proof.* For $x>1$: $q\le n_0X^{2\epsilon}m^2(X-x)^{-2}$, since $x^{-\lambda-1}=x^{2\epsilon-2}$ and $\frac{x+\mu}x\le m$. $G=1-b\int_1^x\frac1{|p|}\int_1^{x'}qG$. While $G>0$ it is decreasing and at most 1, so
$$1-G\le bn_0X^{2\epsilon}m^2\int_1^X\frac{(X-x)^2}{(x-1)(x+\mu)^2}\cdot\frac{x-1}{m(X-x)}dx=br_1\int_1^X\frac{X-x}{(x+\mu)^2}dx=br_1(1-\log2).$$
As the right side is less than 1, $G$ has no zero on $[1,X]$. In the same way $K=K_0-b\int_1^x\frac1{|p|}\int_1^{x'}qK$, and $K_0$ is decreasing with $K_0(X)=2-\log m$. While $K>0$ we have $K\le K_0$ and
$K\ge K_0-b\int\frac1{|p|}\int qK_0$. The right side is decreasing in $x$. Put $x+\mu=mz$, $1\le z\le2$, and $k_0(z)=-\log(z-1)+4-\frac4z\ge K_0$. The double integral up to $X$ is at most $r_1C$ with
$$C=\int_1^2\frac{(2-z)^2}{(z-1)z^2}\int_1^z\frac{k_0(z')}{(2-z')^2}dz'dz .$$
Let $g=2-\frac2z-\log z$, so $g(1)=0$, $g'=\frac{2-z}{z^2}$, and note $k_0'=-\frac{(2-z)^2}{(z-1)z^2}$. The inner integral is $k_0\frac{z-1}{2-z}+g$. So $C=\int k_0g'-\int k_0'g=[k_0g]_1^2-2\int k_0'g=2(1-\log2)+2\int_1^2\big(\frac1{z-1}-\frac4{z^2}\big)g\,dz$. Here
$\int\frac g{z-1}=2\log2-\frac{\pi^2}{12}$ and $4\int\frac g{z^2}=2\log2-1$. Hence $C=4-2\log2-\frac{\pi^2}6$. So the lower bound for $K$ is at least $\underline K>0$ on $(1,X]$ and $K$ has no zero there.
(a) follows from (3) and Lemma 6. (b): by Lemma 2 $\tau\le\frac4\mu$, so $K+\tau G\le2-\log m+\frac4\mu$. By Lemmas 2 and 3 $\tau(b)\ge\tau(1)\ge-2.85$, so $K+\tau G\ge-2.85>-\frac4\mu$. $\square$

For $4\le d\le46$ and $b\le1$ the checker confirms $\underline G>0$ and $\underline K>0$ in ball arithmetic.

## 8. Enclosures of $D$ at given real $b$

All numbers are balls (centre, radius) in double precision. Each operation adds a bound for its rounding error (IEEE arithmetic, rounding to nearest). $\exp$, $\log$, $\arctan$ are evaluated by mpmath with 30 digits at both ends of the ball and widened. The self-test compares all of them, and $D$ itself, with 50-digit values.

**Lemma 8 (exterior).** Let $y=y_0f$, where $f$ is the solution with $f(0)=0$, and $Y=y_s/y$. Then with $l=bx^{2\epsilon}$
$$Y_s=-Y^2+\frac Y{1-x}+\frac1{1-x}\Big[n_0l-\frac{2(X-1)x^2}{(X-x)^2}\Big], \tag{10}$$
and $1\le Y\le1+n_0l+2x$ for $x\le0.1$. If $\hat Y$ solves (10) with $\hat Y(s_0)\le Y(s_0)$ and $\hat y$ is the solution of the linear equation with $\hat y(s_0)=1$, $\hat y_s(s_0)=\hat Y(s_0)$, and $\hat y(s_1)>0$, then
$0\le Y(s_1)-\hat Y(s_1)\le\dfrac{\kappa(s_0)}{\kappa(s_1)}\dfrac{Y(s_0)-\hat Y(s_0)}{\hat y(s_1)^2}$.

*Proof.* The equation for $y$ is $(\kappa y_s)_s=\big[n_0bE-\frac{2(X-1)x}{(X-x)^2}\big]y$ (the case $b=0$ is an identity in claim 1, and the term with $b$ follows from $(Py_0^{-2}\,y_0^2f_s)_s=bWf$ and $P=\kappa y_0^2$, $W=n_0Ey_0^2$). This gives (10). Write $\Phi(Y)$ for the right side of (10). $Y\to1$ as $s\to-\infty$ because $f$ is asymptotically a multiple of $x$.
*Lower bound.* $(1-x)\Phi(1)=x+n_0l-\frac{2(X-1)x^2}{(X-x)^2}\ge0$ since $(X-x)^2-2(X-1)x\ge X(X-0.4)>0$. So $z=Y-1$ satisfies $z_s\ge-(Y+1-\frac1{1-x})z$. The coefficient tends to 1 at $-\infty$ and $z\to0$ there, so $z$ times the integrating factor starts at 0 and is nondecreasing. Hence $z\ge0$.
*Upper bound.* Let $a=n_0l$ and $\bar Y=1+a+2x$. Then $\bar Y_s\ge2x$ and
$(1-x)(\bar Y_s-\Phi(\bar Y))\ge2x(1-x)+(1-x)\bar Y^2-\bar Y-a=3x(1-2x)+2ax(1-2x)+(1-x)(a^2+4x^2)\ge0$. The same comparison applies.
*Difference.* Let $y$ be normalised by $y(s_0)=1$. $\kappa(y_s\hat y-y\hat y_s)$ is constant, so $\kappa y\hat y(Y-\hat Y)$ is constant. As $(\hat y/y)_s\le0$ and $\hat y(s_1)>0$, $0<\hat y\le y$ on $[s_0,s_1]$. $\square$

*Taylor steps.* With $q_1=\frac1{1-x}$, $a=\frac x{X-x}$, $l$ we have $(q_1)_s=q_1^2-q_1$, $a_s=a^2+a$, $l_s=2\epsilon l$, so their Taylor coefficients at $s_0<0$ follow from recursions and are all nonnegative. $y_{ss}=q_1y_s+Ty$, $T=q_1(n_0l-2(X-1)a^2)$. Let $y=\sum y_nh^n$, let $r<|s_0|$, and let $\bar q,\bar T$ be the values at $s_0+r$ of $q_1$ and of
$q_1(n_0l+2(X-1)a^2)$. Let $C=\max_{n\le N+1}|y_n|r^n$ for the computed coefficients. If $\frac{r\bar q}{N+2}+\frac{r^2\bar T}{(N+1)(N+2)}\le1$, then $|y_n|r^n\le C$ for all $n$, by induction in $(n+1)(n+2)y_{n+2}=\sum_k\big[q_{1,k}(n-k+1)y_{n-k+1}+T_ky_{n-k}\big]$. So the tails of $y$ and $y_s$ at $h=H<r$ are bounded by geometric series.

*Frobenius series at $s=0$.* Multiply (4) by $s$. $-sE/\kappa=\frac{s}{e^s-1}e^{2\epsilon s}$, so $s\chi_{ss}+\lambda s\chi_s+K(s)\chi=0$ with $K=n_0b\frac s{e^s-1}e^{2\epsilon s}+sV$. $V=2a_s$ for $a=\frac x{x+\mu}$, $a_s=a-a^2$. There are solutions $\chi_1=s+\sum_{n\ge2}c_ns^n$ and $\chi_2=1+\sum_{n\ge2}A_ns^n-n_0b\,\chi_1\log|s|$ with
$$n(n+1)c_{n+1}=-\lambda nc_n-\sum_kK_kc_{n-k},\qquad n(n+1)A_{n+1}=-\lambda nA_n-\sum_kK_kA_{n-k}+n_0b\big[(2n+1)c_{n+1}+\lambda c_n\big].$$
Then $\chi_G=n_0b\chi_1$ and $\chi_U=\chi_2+\tau'\chi_1$ for a constant $\tau'$ that is found from the exterior value
$$\frac{\chi_s}\chi=\frac{n_0bE}{\kappa(Y-L)}-L\quad\text{at }s=-1.25 .$$
($f_s/f=Y-L>0$ is checked.) For the tails let $r=2.2$. The series $\frac s{e^s-1}$ has $\sum|B_k|r^k/k!=2+\frac r2-\frac r2\cot\frac r2$. By (6) with $\varphi=2.6$ and Cauchy's estimate the coefficients of $V$ are at most $7.0\cdot2.6^{-k}$. So
$\sum|K_k|r^k\le\bar K:=n_0be^{2\epsilon r}(2+\frac r2-\frac r2\cot\frac r2)+\frac{7r}{1-r/2.6}$. With $\vartheta=\frac{\lambda r}{N+1}+\frac{r\bar K}{N(N+1)}<0.9$ and $C_1=\max_{n\le N}|c_n|r^n$, induction gives $|c_n|r^n\le C_1$ for all $n$. For $A_n$ the same holds with
$C_2=\max\big(\max_{n\le N}|A_n|r^n,\ \frac{n_0bC_1(2N+1+r)}{N(N+1)(1-\vartheta)}\big)$. The series are used at $s=-1.25$ and at $s=\log X\le\log3$, both inside $|s|<2.2$. Then (5) gives $D$.

The tables use $N=34$ or $42$ Taylor terms, $60$ to $92$ Frobenius terms, and start at $s=-26$, $-14$ or $-5$ for $b\le1$, $b\le40$, $b\le400$.

## 9. Large real $b$: the logarithmic derivative outside

**Lemma 9.** Let $d\ge4$, $b\ge256$, $S=\sqrt{n_0bE/\kappa}$, $q_1=\frac1{1-x}$ and $m_1=\frac\lambda4+\frac{q_1}4+\eta$ with $\eta=0.05$. For $s<0$ the solution $\chi_U$ satisfies $S-m_1\le(\chi_U)_s/\chi_U\le S$.

*Proof.* $R=\chi_s/\chi$ solves $R_s=\Phi_1(R):=-R^2-\lambda R-V+S^2$. As $s\to-\infty$, $S\to0$ and $R\to0$ (from $R=bWf/\phi-L$ with $f=O(x)$, $W=O(x^{-\lambda})$, $\phi\to\phi(0)>0$). Also $S_s=\frac S2(q_1-\lambda)$.
*Upper bound.* $S_s-\Phi_1(S)=\frac S2(q_1+\lambda)+V>0$. So $z=S-R$ has $z_s\ge-(S+R+\lambda)z$ with a coefficient that tends to $\lambda>0$, and $z\to0$. Hence $z\ge0$.
*Lower bound.* With $(q_1)_s=q_1^2-q_1$,
$$\Phi_1(S-m_1)-(S-m_1)_s=2\eta S-V-\Big[-\tfrac3{16}q_1^2+q_1\big(\tfrac14+\tfrac\eta2-\tfrac\lambda8\big)+\eta^2-\tfrac{\lambda\eta}2-\tfrac3{16}\lambda^2\Big].$$
The bracket is decreasing in $q_1\ge1$ (its derivative is at most $-0.375+0.275$). At $q_1=1$ it is $0.09-0.15\lambda-0.1875\lambda^2<0$ for $\lambda\ge\frac12$. It remains to show $2\eta S=0.1S\ge V$. Put $x=\mu z$. $S^2\ge n_0bx^{2\epsilon}\ge96\,\mu^{2\epsilon}z^{2\epsilon}$ and
$\mu^{2\epsilon}\ge(2\epsilon)^{2\epsilon}\ge e^{-1/e}\ge0.692$. So $0.1S\ge0.815\min(1,z^{1/4})$, because $2\epsilon\le\frac12$. And $V=\frac{2z}{(1+z)^2}\le\min(\frac12,2z)$. For $z\ge\frac14$, $0.815\cdot0.707\ge\frac12$. For $z<\frac14$, $0.815z^{1/4}\ge2z$ as $z^{3/4}\le0.354$. So $S-m_1$ is a subsolution.
At $-\infty$ $R-(S-m_1)$ tends to a positive number, and the comparison gives $R\ge S-m_1$. $\square$

## 10. Large real $b$: two-sided bound for $D$

Use $\sigma=n_0bs$ and $\delta=\frac1{n_0b}$. Then (4) becomes $\sigma\chi_{\sigma\sigma}+\lambda\delta\sigma\chi_\sigma+\tilde K(\sigma)\chi=0$ with $\tilde K_k=\delta^k\big[\frac s{e^s-1}e^{2\epsilon s}\big]_k+\delta^{k+1}V_{k-1}$. The Frobenius series of Section 8 is used in $\sigma$ with the same tail argument. Lemma 9 at $\sigma=-9$ replaces the exterior solution
(there $\chi_\sigma/\chi=\delta\chi_s/\chi$). This encloses $\chi_U$ and $\chi_G=\sigma+\dots$ and their $\sigma$-derivatives at a point $\sigma_0>0$ with $\delta\sigma_0<\log X$.

**Lemma 10.** Let $\mathcal Q_0=n_0bE/\hat\kappa$, $M^2=x^\lambda\delta\sqrt{\mathcal Q_0}$, $\psi=M\chi$, $z=\int\sqrt{\mathcal Q_0}ds$, and
$\mathcal E=\psi_U^2+(\psi_U)_z^2+\pi^2\big(\psi_G^2+(\psi_G)_z^2\big)$ at $\sigma_0$. Let $t_0=e^{\delta\sigma_0}-1$, $t_X=X-1$ and
$$\varpi=\sqrt\delta\Big\{\tfrac38\big(t_0^{-1/2}-t_X^{-1/2}\big)+\tfrac{2-\lambda}4\big[\arctan\sqrt t\big]_{t_0}^{t_X}+2\big(\tfrac3{16}\lambda^2+\min(\tfrac12,2\mu)\big)\big[\sqrt t-\arctan\sqrt t\big]_{t_0}^{t_X}\Big\},\quad\bar{\mathcal E}=\mathcal Ee^\varpi .$$
Then with $a_+=\frac12\big(\bar{\mathcal E}+\sqrt{\bar{\mathcal E}^2-4\pi^2}\big)$ and $a_-=\pi^2/a_+$,
$$\Big(\frac{\lambda X^{1+\lambda}}2\Big)^2\frac{\delta^2}{M(X)^2}\,a_-\le D\le\Big(\frac{\lambda X^{1+\lambda}}2\Big)^2\frac{\delta^2}{M(X)^2}\,a_+,\qquad M(X)^2=\sqrt\delta\,X^\lambda\sqrt{\frac{X^{-\lambda}}{1-1/X}} .$$

*Proof.* (4) is $\frac{\mathcal Q_0}{M^2}(M^2\chi_z)_z+(\mathcal Q_0+V)\chi=0$, so $\psi_{zz}+\psi=\big(\frac{M_{zz}}M-\frac V{\mathcal Q_0}\big)\psi$. With $r=\frac1{x-1}$: $(\log\mathcal Q_0)_s=-\lambda-r$, $r_s=-(r+r^2)$, $\frac{M_s}M=\frac{\lambda-r}4$, and
$$\frac{M_{zz}}M=\frac1{\mathcal Q_0}\Big[\frac{(\lambda-r)^2}{16}+\frac{r+r^2}4+\frac{(\lambda-r)(\lambda+r)}8\Big]=\frac1{\mathcal Q_0}\Big[\frac{3r^2}{16}+\frac{(2-\lambda)r}8+\frac{3\lambda^2}{16}\Big]>0 .$$
So $|\mathcal E_z|\le\big(\frac{M_{zz}}M+\frac V{\mathcal Q_0}\big)\mathcal E$. Since $dz=\sqrt{\mathcal Q_0}ds$, the logarithm of $\mathcal E$ changes by at most $\int\big[\dots+V\big]\mathcal Q_0^{-1/2}ds$. Now $\mathcal Q_0^{-1/2}ds=\sqrt\delta\sqrt{x-1}\,x^{(\lambda-3)/2}dx\le\sqrt\delta\frac{\sqrt t}{1+t}dt$ with $t=x-1$. Using $\int\frac{t^{-3/2}}{1+t}\le\int t^{-3/2}$, $\int\frac{t^{-1/2}dt}{1+t}=2\arctan\sqrt t$,
$\int\frac{\sqrt t\,dt}{1+t}=2(\sqrt t-\arctan\sqrt t)$ we get at most $\varpi$. The Wronskian $\psi_U(\psi_G)_z-\psi_G(\psi_U)_z=x^\lambda(\chi_U\chi_{G,\sigma}-\chi_G\chi_{U,\sigma})$ is constant and equals 1 (its value at $\sigma\to0$). So the complex function
$\psi_U+i\pi\psi_G$ satisfies $|\psi|^2|\psi_z|^2\ge\pi^2$ and $|\psi|^2+|\psi_z|^2\le\bar{\mathcal E}$ at $X$. Hence $a=|\psi(X)|^2$ obeys $a+\pi^2/a\le\bar{\mathcal E}$, that is $a_-\le a\le a_+$. By (5) and $\frac1{(1-\epsilon)b}=\frac\delta2$, $D=\big(\frac{\lambda X^{1+\lambda}}2\big)^2\delta^2\frac a{M(X)^2}$. $\square$

For $16<u\le100$ the bounds are evaluated at the nodes with $\sigma_0=\min(36,\frac1{2\delta})$. For all later nodes one evaluation with the ball $0\le\delta\le\delta_{\max}$ and $\sigma_0=4$ gives $D\le C_du^{-3}$. If $v_*$ is the last node, then $u\ge v$ and $\varrho\le1$ give
$h\sum_{v_n>v_*}\varrho D\le C_dh\sum_{v_n>v_*}v_n^{-3}\le\frac{C_d}{2v_*^2}$.

## 11. All $d\ge401$

Let $\mathsf h=\frac\epsilon2+\frac b4$ and $D_{\rm app}=\mathsf h^{-2}\big(1+2\epsilon+b\log2-\frac{2\epsilon^2}{\mathsf h}\big)$. This is the comparison function of the proposers' note. With $\int_0^\infty\frac{du}{(u^2+a^2)^2}=\frac\pi{4a^3}$, $\int\frac{u^2du}{(u^2+a^2)^2}=\frac\pi{4a}$, $\int\frac{du}{(u^2+a^2)^3}=\frac{3\pi}{16a^5}$ and $a^2=2\epsilon$,
$$\int_0^\infty D_{\rm app}du=\pi\sqrt2\,\epsilon^{-3/2}\big[1+(2\log2-1)\epsilon\big]\quad\text{exactly.} \tag{11}$$
**Lemma 11.** $D-D_{\rm app}\ge-17$ for $0<b\le1$ and $0<\epsilon\le\frac1{401}$.

*Proof.* By Lemma 7(a) it is enough to show $D_{\rm low}-D_{\rm app}\ge-17$ together with $\underline N,\underline G,\underline K,\underline\tau>0$. Put $\rho=\mu+b$, $\mu=\rho o$, $b=\rho(1-o)$, $0\le o\le1$. $\bar S/\rho$ and $\mathsf h/\rho$ are smooth and positive functions of $(\rho,o)$, so
$\mathcal F(\rho,o)=\rho^2(D_{\rm low}-D_{\rm app})$ is smooth on the closed region. Symbolically $\mathcal F(0,o)=0$ and $\partial_\rho\mathcal F(0,o)=0$ for all $o$ (claim 1 block of the checker, valid for all values of the numerical constants of Lemma 6). So for $\rho\le0.0004$, $D_{\rm low}-D_{\rm app}=\frac12\partial_\rho^2\mathcal F$ at an intermediate point, which is enclosed on
700 cells in $o$ by second order automatic differentiation in ball arithmetic. For $0.0004\le\rho\le1.01$ the region $\mu\le\mu(\frac1{401})$, $b\le1$ is covered by boxes (ratio 1.02 in $\rho$, 80 cells in $o$), and on each box $\mathcal F$ is bounded below by its second order Taylor formula at the centre, with the second derivatives enclosed on the whole box. There are 32380 cells.
The smallest lower bound is $-15.83$, and all four quantities are positive. $\square$

Consequently, as $D\ge0$ and $D_{\rm app}\le\frac{16}{u^4}(1+2\epsilon+u^2\log2)$,
$$I_0\ge\int_0^1D\,du\ge\int_0^\infty D_{\rm app}du-17-16\Big[\frac{1+2\epsilon}3+\log2\Big]=:\int_0^\infty D_{\rm app}du-\Lambda,\qquad\Lambda\le33.46 .$$
Since $\frac\lambda{(1-\epsilon)^2}=1-\frac{\epsilon^2}{(1-\epsilon)^2}$, (1) and (11) give
$$\frac{R_0}{\Delta R}\ge\Big(1-\frac{\epsilon^2}{(1-\epsilon)^2}\Big)\Big(1+(2\log2-1)\epsilon-\frac{\Lambda}{\pi\sqrt2}\epsilon^{3/2}\Big). \tag{12}$$
The right side is larger than 1 if and only if $\Lambda<\pi\sqrt2\,\epsilon^{-1/2}\big(2\log2-1-\frac\epsilon\lambda\big)$, since $\frac{(1-\epsilon)^2}\lambda=1+\frac{\epsilon^2}\lambda$. The right side of this condition decreases in $\epsilon$ and $\Lambda$ increases in $\epsilon$. At $\epsilon=\frac1{401}$ the values are $33.46$ and $34.14$. So $R_0>\Delta R$ for all $d\ge401$.
For (c): $\frac{33.46}{\pi\sqrt2}\le7.532$, and the second factor in (12) is at most $1+0.387\epsilon$, so the first factor costs at most $\epsilon^2\cdot1.007\le0.051\,\epsilon^{3/2}$. The sum is below $7.6\,\epsilon^{3/2}$. The bound (12) itself is larger than 1, which is the last statement of (c).

## 12. Proof of the theorem

*(a), $4\le d\le45$.* $I_0\le h\sum\Psi(nh)+0.00119$ by Lemma 5. The sum is bounded above by four parts. Nodes with $v<-11.8$ or so (all have $b\le1$): $D\le D_0$ (Lemma 7(b)) and $\varrho\le e^v$, a geometric series. Nodes up to $u=16$: enclosures of Section 8. Nodes with $16<u\le100$: Lemma 10. Later nodes: the bound at the end of Section 10. With (1), all upper bounds are below 1.
The largest is at $d=45$: $R_0/\Delta R\le1-7.59\cdot10^{-5}$.

*(b), $46\le d\le400$.* $I_0\ge$ (partial sum of lower bounds) $-0.00119$. For $d=46$ the nodes up to $u=100$ are used, with $D\ge D_{\rm low}$ at fifty nodes of very small $u$. The result is $R_0/\Delta R\ge1+6.88\cdot10^{-6}$. For $47\le d\le90$ the nodes up to $u=16$ and for $91\le d\le400$ those up to $u=6.3$ are enough. The lower bounds of the ratio are at least $1+7.2\cdot10^{-5}$.
All bounds are listed in `runs/enclosures.csv`.

*(b) and (c), $d\ge401$.* Section 11.

*(d)* Multiply the enclosures of $R_0/\Delta R-1$ at $d=45,46$ by $\Delta R$. $\square$

## 13. What is new and what is not

The closest earlier result is the note of X. Zhang and Z. Cui, "When does the static term overtake sound?" (github.com/DelicateNorman/sound-crossing, commit bea5a616). It proves $R_0/\Delta R=1+(2\log2-1)/d+O(d^{-3/2})$ without an effective constant or cutoff, and it gives an uncertified numerical table that locates the crossing. The question, the function $D_{\rm app}$, its integral (11),
the coefficient and the numerical location are theirs. The table of J. Virrueta (arXiv 2612.31489) for $d\le10$ is numerical. New here are the exact map of Lemma 1 to an equation linear in $u^2$, the explicit error bounds that follow from it, the certified signs for $4\le d\le400$, and the explicit inequality for $d\ge401$. Together they decide every integer $d\ge4$.
The question for non-integer $d$ (a single crossing of the continuous function) is not treated.
E
grep -n ';' out/proof.md | cut -c1-160

description:
Write the full proof document
````

### TOOL RESULT  2026-12-27T00:14:02

````
104:$$e_s\le\frac2\Pi\mathrm{Re}\Big[\bar\phi f\Big(\frac b{\mathcal N}-1\Big)\Big]\le\Big|\frac b{\mathcal N}-1\Big|\sqrt{\mathcal N}\,\sqrt{W/\Pi}\;e. \tag{8}
124:$|\chi|=|\phi|/3\le\frac13\sqrt{B\,n_0x_2^{-\lambda-1}\frac m2\,81}\;M'\le1.5\sqrt B\,M'$, as $n_0x_2^{-\lambda-1}\frac m2\le\frac12(x_2-1)x_2^{-3/2}\le0.18
````

### TOOL CALL Bash  2026-12-27T00:15:04

````
command:
cd /WORK/PC-9009180; date -u
python3 - <<'E'
s=open('out/proof.md').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("\\sqrt{W/\\Pi}\\;e. \\tag{8}","\\sqrt{W/\\Pi}\\ e. \\tag{8}")
r("81}\\;M'","81}\\ M'")
r("For $\\mathcal N>0$ let $e=|f|^2+\\frac{|\\phi|^2}{\\mathcal N\\Pi W}$. Then","For $\\mathcal N>0$ let $e=|f|^2+\\frac{|\\phi|^2}{\\mathcal N\\Pi W}$. The derivative of $1/(\\Pi W)$ is negative and is dropped. With $2|f||\\phi|\\le\\sqrt{\\mathcal N\\Pi W}\\,e$ we get")
r("So $0.1S\\ge0.815\\min(1,z^{1/4})$, because $2\\epsilon\\le\\frac12$.","So $0.1S\\ge0.815\\,z^\\epsilon\\ge0.815\\min(1,z^{1/4})$, because $0<\\epsilon\\le\\frac14$.")
r("The bound (12) itself is larger than 1, which is the last statement of (c).","It is also smaller than $(2\\log2-1)\\epsilon$ for $d\\ge401$, because $7.6/\\sqrt{401}<0.3796<2\\log2-1$. This is the last statement of (c).")
r("Nodes with $v<-11.8$ or so (all have $b\\le1$)","Nodes with $v\\le-12.1$ (they have $b\\le1$)")
r("Nodes up to $u=16$: enclosures of Section 8.","Nodes with $v\\ge-11.88$ and $u\\le16$: enclosures of Section 8.")
r("(the case $b=0$ is an identity in claim 1, and the term with $b$ follows from $(Py_0^{-2}\\,y_0^2f_s)_s=bWf$ and $P=\\kappa y_0^2$, $W=n_0Ey_0^2$)","(insert $y=y_0f$: $P=\\kappa y_0^2$ and $W=n_0Ey_0^2$ give $(\\kappa y_s)_s=y_0^{-1}(Pf_s)_s+f\\,(\\kappa(y_0)_s)_s$, and $(\\kappa(y_0)_s)_s=-\\frac{2(X-1)x}{(X-x)^2}y_0$ is an identity in claim 1)")
r("\\frac{\\lambda X^{1+\\lambda}}{1-\\epsilon}=2(1+m)^{1/m}\\le4 . \\tag{5}$$","\\frac{\\lambda X^{1+\\lambda}}{1-\\epsilon}=2(1+m)^{1/m}\\le4 , \\tag{5}$$\nsince $\\log(1+m)/m$ is decreasing and $m\\ge1$.")
open('out/proof.md','w').write(s)
h=open('dev/head.py').read().replace("about one minute on one core","about half a minute on one core").replace("Certificate for: R_0 < Delta R for 4 <= d <= 45 and R_0 > Delta R for every integer d >= 46.","Certificate for: R_0 < Delta R for 4 <= d <= 45 and R_0 > Delta R for every integer d >= 46.\nCode shared by several claims sits in the class B (balls), the solver, the class J2 (jets) and the tail bound.")
open('dev/head.py','w').write(h)
E
grep -c ';' out/proof.md; awk -F, 'NR>1&&$1>46{if(!m||$2<m){m=$2;d=$1}}END{print "min lower d>=47:",m,d}' out/runs/enclosures.csv; awk -F, 'NR>1&&$1<46{if($3>m){m=$3;d=$1}}END{print "max upper d<=45:",m,d}' out/runs/enclosures.csv
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py; cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt | cut -c1-220; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"

description:
Apply the proof corrections and produce the final checker output

timeout:
120000
````

### TOOL CALL Bash  2026-12-27T00:15:07

````
command:
cd /WORK/PC-9009180; T=/TOOLS; python3 -I $T/list_issues.py PC-9009180 | tail -3; python3 -I $T/list_issues.py PC-9009180 --comments 9180 | tail -3 | cut -c1-300; grep -rhoiE 'https?://[^ )"]*(discover|commons)[^ )"]*' input notes_plan.md notes_statement.md code_search.md | sort -u | head; UA='Mozilla/5.0 (compatible; generic-research-client)'; curl -s -m 30 -A "$UA" "https://api.github.com/search/repositories?q=holographic+capacity+static+sound+in:name,description,readme&sort=updated&per_page=8" | python3 -I -c "
import sys,json;j=json.load(sys.stdin);print(j.get('total_count'),j.get('message'));[print(r['full_name'],r['updated_at'],(r['description'] or '')[:90]) for r in j.get('items',[])]"

description:
Recheck public issues, the proposal thread and repositories
````

### TOOL CALL WebSearch  2026-12-27T00:15:07

````
query:
doctoral thesis capacity of entanglement growth rate thermofield double black brane general dimension static perturbation Rényi entropy fluctuations hydrodynamic sound

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T00:15:08

````
query:
"sound of Rényi growth" OR "When does the static term overtake sound" holographic capacity github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-27T00:15:30

````
Sun Dec 27 00:15:04 UTC 2026
0
min lower d>=47: 1.000072457 47
max upper d<=45: 0.999924008 45
exit 0
CLAIM 1: PASS  exact map to an equation linear in b: 17 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [5s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 0.00118 for 4<=d<=400 (step 0.22, line integral <= 1.13e+09)  [5s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+6.888e-06. smallest d*(ratio-1) for d>=47: 0.0034  [17s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.599e-05, d=44: <= 1-1.862e-04  [17s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss 33.45 < 34.15  [21s]
CLAIM 6: PASS  R_0-Delta R in [-0.01418, -0.01126] at d=45 and in [0.00106, 0.00397] at d=46  [21s]
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46: all refused)
   d=4 ratio in [0.74058609, 0.74127959]
   d=10 ratio in [0.95143415, 0.95163210]
   d=45 ratio in [0.99990435, 0.99992401]
   d=46 ratio in [1.00000689, 1.00002591]
ALL CLAIMS PASS 26s
3.12.9 2.3.4 1.16.3 1.14.0 1.4.1
````

### TOOL RESULT  2026-12-27T00:15:32

````
0 issue(s) name PC-9009180
0 issue(s) name PC-9009180
407 None
oaustegard/experiments 2026-12-13T05:31:06Z Experiments ran with Claude as https://muninn.austegard.com
bm6k4rc72b-droid/coach-colin-ai-command-center 2026-12-10T22:00:49Z Luxury AI agent command center for Coach Colin — interactive agent map, workflows, and voi
blxxd-bvrn/thewrldos 2026-11-26T00:48:12Z A free compatibility monster that's made to last (THIS IS STILL A WORK IN PROGRESS, TAKE T
kevin9327/kevin9327 2026-12-17T04:42:15Z Profile README: Blender-rendered hero loop, self-hosted stats card, animated 3D contributi
NY1024/AgentSafety-Papers 2026-12-23T01:22:17Z Daily Tracking of LLM Agent Security Papers on arXiv
SajjadPSavoji/awesome-wsp 2026-12-10T11:37:59Z Awesome WSP: a curated list of weight-space programming (mirror of SajjadPSavoji/awesome-w
SajjadPSavoji/awesome-weight-space-programming 2026-12-20T19:52:25Z A curated list of weight-space programming: LLMs that read, edit and write the weights of 
x-krizn/minuteman-v-2 2026-11-14T12:20:56Z game and engine hobby project. ai maintained codebase via ai studio (gemini). original sto
````

### TOOL RESULT  2026-12-27T00:15:38

````
Web search results for query: ""sound of Rényi growth" OR "When does the static term overtake sound" holographic capacity github.io OR zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2203.17264v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2203.17264v1"},{"title":"Condensed Matter > Statistical Mechanics","url":"https://web3.arxiv.org/abs/2203.17264v2"},{"title":"Bounds on Rényi entropy growth in many-body quantum systems","url":"https://inspirehep.net/arxiv/2212.07444"},{"title":"ycdh z8zf","url":"https://journals.aps.org/prx/pdf/10.1103/ycdh-z8zf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1606.08443v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1901.10502v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1901.10502v2"},{"title":"The Capacity of Entanglement and Holographic Entropies at Finite Resources","url":"https://arxiv.org/pdf/2608.26377"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1606.08443v1"}]

The search didn't find the exact phrases "sound of Rényi growth" or "When does the static term overtake sound," and no github.io or Zenodo pages came up. The results were mostly arXiv and journal papers on Rényi entropy growth and holographic capacity:

- **Rényi entropy growth in integrable models:** Bertini, Klobas, Alba, Lagnese, and Calabrese (arXiv:2203.17264) give an exact formula for the slope of Rényi entropy growth in integrable models. They show that the slope of Rényi entropies can be determined by means of a spacetime duality transformation.
- **Bounds on Rényi growth:** Published in Phys. Rev. A 109, 042404 (2024), this paper proves rigorous bounds on the growth of Rényi entropies associated with any subsystem of a general lattice quantum many-body system.
- **Holographic capacity of entanglement:** Nakaguchi and Nishioka (arXiv:1606.08443) examine a few examples of the capacity of entanglement in detail. Their paper is a holographic proof of Rényi entropic inequalities, with the capacity treated as a heat-capacity analogue.
- **Possibly relevant:** A recent arXiv entry titled "The Capacity of Entanglement and Holographic Entropies at Finite Resources" (arXiv:2608.26377) discusses the capacity of entanglement in a holographic setting. I did not check its content against the specific phrases in your query.

To locate the exact source, you could try searching for the phrases on Google Scholar or with a site-restricted query, or search the arXiv listing directly for "static term" with "sound" and "holographic." I'd treat the Rényi-growth papers above as topical matches only, not confirmed sources for the phrases.


````

### TOOL RESULT  2026-12-27T00:15:38

````
Web search results for query: "doctoral thesis capacity of entanglement growth rate thermofield double black brane general dimension static perturbation Rényi entropy fluctuations hydrodynamic sound"

Links: [{"title":"link.springer.com","url":"https://link.springer.com/10.1007/JHEP10(2022)072"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1612.00082"},{"title":"arxiv.org","url":"https://arxiv.org/html/2401.04706v3"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2401.04706v2"},{"title":"On entanglement spreading from holography","url":"https://ar5iv.arxiv.org/html/1612.00082"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1612.00082"},{"title":"Journal of High Energy Physics (Oct 2022)","url":"https://doaj.org/article/2eeb10420ef44adf8cf555735d86c858"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2401.04706"},{"title":"Time Evolution of Entanglement Entropy","url":"https://ar5iv.arxiv.org/html/1303.1080"},{"title":"Local quenches and quantum chaos from higher spin perturbations","url":"https://arxiv.org/pdf/1707.07166"}]

The search didn't turn up the doctoral thesis you're describing, or anything on Rényi entropy fluctuations or hydrodynamic sound in this setup. I used a shortened query, so the results cover the nearby literature:

- **Entanglement growth in thermofield double states:** Hartman and Maldacena's paper on time evolution of entanglement entropy from black hole interiors is the foundational reference. It treats the thermofield double state of a CFT dual to an eternal black hole and finds linear growth in time, tied to the growth of the interior along spacelike slices (The authors compute the time-dependent entanglement entropy of a CFT starting from simple states, including the thermofield double; the entropy grows linearly in time.). The rate is set by the thermal entropy density and a speed parameter v≤1 that measures how fast entanglement spreads.
- **Bounds on the growth rate:** Li and Yang study upper bounds on holographic entanglement growth for thermofield double states. They conjecture that, for static planar or spherically symmetric Schwarzschild-AdS black holes of the same mass or entropy density, the vacuum AdS black hole gives the maximal growth rate.
- **Black brane geometry and entanglement velocity:** Mezei and Stanford-type analyses of holographic entanglement spreading (arXiv:1612.00082) work on the planar black brane with horizon at z=1. They introduce the entanglement velocity v_E and prove inequalities relating v_E to its Schwarzschild value, including a computation of how close Ryu-Takayanagi surfaces approach the horizon of a static black brane.
- **Rényi entropies:** A 2010s-era paper on local quenches and higher-spin perturbations gives a Rényi-entropy calculation for the forward-evolved thermofield double, using twist-operator correlators at order μ². I'd treat it as a lead rather than a match for your topic.

For the specific combination you described (general dimension, static perturbations, Rényi fluctuations, and hydrodynamic sound modes), I'd try searching for the thesis by its university repository or for "entanglement velocity sound modes black brane" directly.


````

### TOOL CALL Bash  2026-12-27T00:15:45

````
command:
cd /WORK/PC-9009180; T=/TOOLS; python3 -I $T/read_paper.py hep-th/0003115 2>&1 | cut -c1-900 | head -40; python3 -I $T/read_paper.py hep-th/0003115 --grep "r\^2 - \|S_4\|equation for\|scalar" 2>&1 | cut -c1-240 | head -30

description:
Open the glueball spectrum paper to check the known static equation
````

### TOOL CALL Bash  2026-12-27T00:15:46

````
command:
cd /WORK/PC-9009180; grep -nE 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/lvm' -r out | head; ls -la out out/src out/runs; wc -c out/verify.py; sed -n 1,12p out/log.md | cut -c1-100; ls work runs | head -40

description:
Check the public folder for private names
````

### TOOL RESULT  2026-12-27T00:15:47

````
cache file: /PAPERS/hep_th_0003115.txt (2289 lines)
# Glueball Spectrum for QCD from AdS Supergravity Duality

arXiv:hep-th/0003115 (fetched 2026-12-27)

## Abstract

We present the analysis of the complete glueball spectrum for the $AdS^7$ black hole supergravity dual of $QCD_4$ in strong coupling limit: $g^2 N \to \infty$. The bosonic fields in the supergravity multiplet lead to 6 independent wave equations contributing to glueball states with $J^{PC} = 2^{++},1^{+-}, 1^{--}$, $0^{++}$ and $0^{-+}$. We study the spectral splitting and degeneracy patterns for both $QCD_4$ and $QCD_3$. Despite the expected limitations of a leading order strong coupling approximation, the pattern of spins, parities and mass inequalities bear a striking resemblance to the known $QCD_4$ glueball spectrum as determined by lattice simulations at weak coupling.

Full text source: arxiv html

section headings:
   11: # Glueball Spectrum for QCD from $AdS$ Supergravity Duality Thanks:
   39: ###### Abstract
   54: ## 1 Introduction
  196: ## 2 Glueball Spectrum for $QCD_{4}$
  221: ### 2.1 Spin and Degeneracy of Glueball States
  315: #### 2.1.1 Metric fluctuations
  397: #### 2.1.2 Three-form fields
  449: ### 2.2 Wave Equations and $QCD_{4}$ Glueball Spectra
  687: ## 3 Glueball Spectrum for $QCD_{3}$
  717: ### 3.1 Spin and Degeneracy of Glueball States
  798: #### 3.1.1 Metric fluctuations
  834: #### 3.1.2 Two-form fields
  898: #### 3.1.3 Scalar fields
  910: ### 3.2 Wave Equations and $QCD_{3}$ Glueball Spectrum
 1109: ## 4 Parity and Charge Conjugation assignments
 1117: ### 4.1 $QCD_{4}$
 1214: #### 4.1.1 Graviton couplings
 1253: #### 4.1.2 Two-form, three-form fields, and volume scalar
 1308: ### 4.2 $QCD_{3}$
 1345: #### 4.2.1 Graviton, dilaton and axion states
 1371: #### 4.2.2 Two-form fields and volume scalar
 1412: ## 5 Discussion
 1420: ### 5.1 Comparison with Lattice Glueball Spectrum
 1495: ### 5.2 Constituent Gluon Picture
 1626: ### 5.3 Strong coupling Expansion for Pomeron Intercept
 1691: ## Appendix A Wave Equations
 1865: ## Appendix B WKB and Variational Estimates
 1880: ### B.1 Variational Estimates for $m_{0}^{2}$:
````

### TOOL RESULT  2026-12-27T00:15:47

````
out:
total 104
drwxrwxr-x 4 user user  4096 Dec 27 00:15 .
drwxrwxr-x 8 user user  4096 Dec 26 23:38 ..
-rw-rw-r-- 1 user user  1102 Dec 27 00:15 check_output.txt
-rw-rw-r-- 1 user user  1357 Dec 26 18:35 log.md
-rw-rw-r-- 1 user user 38006 Dec 27 00:15 proof.md
drwxrwxr-x 2 user user  4096 Dec 27 00:10 runs
-rw-rw-r-- 1 user user  2095 Dec 26 18:35 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 00:10 src
-rw-rw-r-- 1 user user 33065 Dec 27 00:15 verify.py

out/runs:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 00:10 .
drwxrwxr-x 4 user user 4096 Dec 27 00:15 ..
-rw-rw-r-- 1 user user 7146 Dec 27 00:10 enclosures.csv

out/src:
total 12
drwxrwxr-x 2 user user 4096 Dec 27 00:10 .
drwxrwxr-x 4 user user 4096 Dec 27 00:15 ..
-rw-rw-r-- 1 user user  810 Dec 27 00:10 table.py
33065 out/verify.py
- 2026-12-26 18:21 UTC. Read the problem entry and the review thread. No solution posted. Not a quic
- 2026-12-26 18:23 UTC. Read the proposers' note in full and the relevant sections of arXiv 2612.314
- 2026-12-26 18:27 UTC. Dead ends in the interval solver: the naive Riccati step expands instead of 
- 2026-12-26 18:27 UTC. Own double precision gaps: -0.0129127 at d = 45 and +0.0023227 at d = 46. In
- 2026-12-26 18:27 UTC. Tested the large-d remainder, the tail energy and an interval in 1/d. All le
- 2026-12-26 18:27 UTC. Decision: attempt.
- 2026-12-26 18:35 UTC. Prior-work search done (papers, citing papers, public issues, theses, GitHub
runs:
iv.log
p4.log
prior_1502.02820.txt
prior_1602.05752.txt
prior_1612.00082.txt
prior_1705.00486.txt
prior_2508.07290.txt
prior_2512.10912.txt
prior_2608.26377.txt
prior_c1.txt
prior_c2.txt
prior_g_1502.02820.txt
prior_g_1602.05752.txt
prior_g_1612.00082.txt
prior_g_1705.00486.txt
prior_g_2508.07290.txt
prior_g_2512.10912.txt
prior_g_2608.26377.txt
prior_t1.txt
prior_t2.txt
prior_urls.txt
rem.log
sum.log
t3.log
t5.log
tail.log
wide.log

work:
dbg
dbg.cpp
p1.cpp
p1.so
p4
p4.cpp
patch.py
st.hpp
t1.py
t2.py
````

### TOOL CALL Bash  2026-12-27T00:15:51

````
command:
cd /WORK/PC-9009180; T=/TOOLS; python3 -I $T/read_paper.py hep-th/0003115 --lines 449-530 | cut -c1-330 | grep -v '^\s*$' | head -45; python3 -I $T/read_paper.py hep-th/0003115 --lines 1691-1865 | cut -c1-400 | grep -v '^\s*$' | grep -nE "S_|scalar|h_\{|gauge|=" | head -40

description:
Read the scalar graviton wave equation in that paper
````

### TOOL RESULT  2026-12-27T00:15:51

````
449: ### 2.2 Wave Equations and $QCD_{4}$ Glueball Spectra
  450: 
  451: The wave equations for the metric fluctuations for $QCD_{4}$ have been
  452: obtained in Ref. [ 12 ] by analyzing the linearized
  453: Einstein equations about the ${\bf AdS^{7}\times S^{4}}$ black hole background
  454: which leads to three independent equations, $T_{4}$, $V_{4}$ and
  455: $S_{4}$ [ 10 , 12 ] . Here we complete the spectral analysis giving
  456: the numerical values for all glueball masses. Fluctuations $N_{4}$,
  457: $M_{4}$ and $L_{4}$ can be found similarly, leading again to all together six
  458: independent equations for $QCD_{4}$, expressed in a manifestly hermitian form:
  459: 
  460: $\displaystyle-$
  461: $\displaystyle{d\over dr}(r^{7}-r){d\over dr}T_{4}(r)-(m^{2}r^{3})T_{4}(r)=0\;,$
  462: 
  463: (14)
  464: 
  465: $\displaystyle-$
  466: $\displaystyle{d\over dr}(r^{7}-r){d\over dr}V_{4}(r)-(m^{2}r^{3}-{9\over r(r^{6}-1)})V_{4}(r)=0\;,$
  467: 
  468: $\displaystyle-$
  469: $\displaystyle{d\over dr}(r^{7}-r){d\over dr}S_{4}(r)-(m^{2}r^{3}+{432r^{5}\over(5r^{6}-2)^{2}})S_{4}(r)=0\;,$
  470: 
  471: $\displaystyle-$
  472: $\displaystyle{d\over dr}(r^{7}-r){d\over dr}N_{4}(r)-(m^{2}r^{3}-27r^{5}+{9\over r})N_{4}(r)=0\;,$
  473: 
  474: $\displaystyle-$
  475: $\displaystyle{d\over dr}(r^{7}-r){d\over dr}M_{4}(r)-(m^{2}r^{3}-27r^{5}-{9r^{5}\over r^{6}-1})M_{4}(r)=0\;,$
  476: 
  477: $\displaystyle-$
  478: $\displaystyle{d\over dr}(r^{7}-r){d\over dr}L_{4}(r)-(m^{2}r^{3}-72r^{5})L_{4}(r)=0\;.$
  479: 
  480: We shall provide a more detailed discussion on how these equations can be
  481: obtained in Appendix A, while concentrating here on establishing our
  482: normalization
  483: convention.
  484: 
  485: Consider first metric perturbations of the form
  486: 
  487: $h_{\mu\nu}=\epsilon_{\mu\nu}(r)e^{ik_{4}x_{4}}\;,$
  488: 
  489: (15)
  490: 
  491: with all other fields set to zero. We shall further fix gauge to
  492: $h_{4\mu}=0$, and from the linearized Einstein’s equation, we
  493: determine the discrete spectrum with $k_{4}=im$. Because of the $SO(4)$
7: 1697: $ds^{2}=(r^{2}-{1\over r^{2}})d\tau^{2}+r^{2}\sum_{i=1,2,3}dx_{i}^{2}+(r^{2}-{1\over r^{2}})^{-1}dr^{2}+d\Omega_{5}^{2}\;,$
13: 1703: The simplest equation is the scalar wave equation for the dilaton and the
16: 1706: $\phi_{,\mu}{}^{;\mu}={1\over\sqrt{-g}}[\;\phi_{,\mu}g^{\mu\nu}\sqrt{-g}\;]_{,\nu}=0\;.$
22: 1712: $\phi=T_{3}(r)e^{ik_{3}x_{3}}\;,$
26: 1716: with zero momentum and mass, $m=ik_{3}$ providing the equation (8) for $T_{3}$
30: 1720: each point of space time, provides another scalar mode. This scalar
33: 1723: ${1\over\sqrt{-g}}[\;\phi_{,\mu}g^{\mu\nu}\sqrt{-g}\;]_{,\nu}-32\;\phi=0\;,$
37: 1727: $\phi=L_{3}(r)e^{ik_{3}x_{3}}\;$, which reduces to the equation (8) for
43: 1733: a single complex field, $\tilde{B}_{\mu\nu}=B_{\mu\nu}+iC_{\mu\nu}$. It was shown in
46: 1736: $({\rm Max}-k(k+4))\tilde{B}_{\mu\nu}+2i\epsilon_{\mu\nu}{}^{\rho\lambda\sigma}\partial_{\rho}\tilde{B}_{\lambda\sigma}=0\;,$
50: 1740: for $k=0,1,\cdots$ harmonics on $S^{5}$.
53: 1743: ${\rm Max}\tilde{B}_{\mu\nu}=H_{\mu\nu\lambda}{}^{;\lambda}\;.$
59: 1749: $H_{\mu\nu\lambda}=\partial_{\mu}\tilde{B}_{\nu\lambda}+\partial_{\nu}\tilde{B}_{\lambda\mu}+\partial_{\lambda}\tilde{B}_{\mu\nu}\;.$
67: 1757: $(2kI+i*D)\tilde{B}_{\mu\nu}^{(1)}=0,~~~~(2(k+4)I-i*D)\tilde{B}_{\mu\nu}^{(2)}=0\;,$
71: 1761: where $(*DB)_{\mu\nu}=\epsilon_{\mu\nu}{}^{\rho\lambda\sigma}\partial_{\rho}\tilde{B}_{\lambda\sigma}$ and $I$ is the identity matrix.
76: 1766: $({\rm Max}-k^{2})\tilde{B}_{\mu\nu}^{(1)}=0,~~~~({\rm Max}-(k+4)^{2})\tilde{B}_{\mu\nu}^{(2)}=0\;.$
81: 1771: the sphere, so we can take $k=0$. It can be shown that the first class
82: 1772: of solutions, $\tilde{B}_{\mu\nu}^{(1)}$, are pure gauge, so we are only
92: 1782: $\tilde{B}_{12}=N_{3}(r)r^{2}e^{ik_{3}x_{3}}$
103: 1793: similar to our earlier scalar mode $T_{3}$. In a similar manner we can
113: 1803: expanded around the given b
[... 1387 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:16:13

````
command:
cd /WORK/PC-9009180
python3 - <<'E'
m=open('dev/main.py').read()
m=m.replace("    # integration by parts used for the trial function","    r=sp.symbols('r',positive=True);sb={x:r**-6,mu:sp.Rational(1,2)}   # d=6: the known glueball equation S_4 (hep-th/0003115, eq. (14))\n    ok+=[z((36/r*v).subs(sb)-432*r**5/(5*r**6-2)**2)]\n    # integration by parts used for the trial function")
open('dev/main.py','w').write(m)
s=open('out/proof.md').read()
a="New here are the exact map of Lemma 1 to an equation linear in $u^2$, the explicit"
assert a in s
s=s.replace(a,"""Static scalar graviton equations that are linear in the momentum squared are known from the supergravity glueball literature. For $d=6$ the equation for $y=y_0f$ in Lemma 8 is,
with $x=r^{-6}$, the equation for $S_4$ in (14) of R. C. Brower, S. D. Mathur and C.-I. Tan (hep-th/0003115): the term $\\frac{36}r\\cdot\\frac{2(X-1)x}{(X-x)^2}$ is their $\\frac{432r^5}{(5r^6-2)^2}$ (identity in claim 1). New here are the map (2) from the capacity problem to this type of equation for every $d$, the exact identity (3) for the integrand, the explicit""")
open('out/proof.md','w').write(s)
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py
cp dev/fl.py out/src/float_solver.py
sed 's/import numpy as np,fl/import numpy as np,float_solver as fl/; s/D,tau,G,K,_=fl.D(e,b,NF=110,N=45,full=True,s0=-24)$/&;fc=(1+b)\/(1+b*(2+mu)**(-1\/(1+mu)))**2;G=fc*G;K=fc*K/; s/D,tau,G,K,_=fl.D(e,B+0j,NF=110,N=45,full=True,s0=-24);/&fc=(1+B)\/(1+B*(2+mu)**(-1\/(1+mu)))**2;G=fc*G;K=fc*K;/' dev/a1.py > out/src/test_sector_bounds.py
cp dev/a2.py out/src/test_trial_function.py
sed "s#'/../out/verify.py'#'/../verify.py'#; s/^import fl$/import float_solver as fl/" dev/a3.py > out/src/test_tail_and_corner.py
sed -i 's/import sys;sys.path/# floating point tests of Lemmas 3, 4 and 7 on complex and real b. Run from out: python3 -I src\/test_sector_bounds.py src\nimport sys;sys.path/' out/src/test_sector_bounds.py
sed -i '1s/.*/# tests of Lemma 6 with mpmath at random mu and b. Run from out: python3 -I src\/test_trial_function.py/' out/src/test_trial_function.py
sed -i '1s/.*/# floating point tests of Lemmas 7, 9 and 11. Run from out: python3 -I src\/test_tail_and_corner.py src/' out/src/test_tail_and_corner.py
cd out; export OMP_NUM_THREADS=1
(python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )& for t in test_sector_bounds test_trial_function test_tail_and_corner; do (timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?")& done; wait; cut -c1-150 check_output.txt | head -4; grep real: runs/test_sector_bounds.log; tail -3 runs/test_tail_and_corner.log; grep -c True runs/test_trial_function.log; rm -rf src/__pycache__; date -u

description:
Add the known-equation identity, package the tests, run everything in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:16:39

````
test_trial_function exit 0
test_tail_and_corner exit 0
test_sector_bounds exit 0
verify exit 0
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
[2]   Done                    ( timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[3]-  Done                    ( timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[4]+  Done                    ( timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
CLAIM 1: PASS  exact map to an equation linear in b: 18 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [5s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 0.00118 for 4<=d<=400 (step 0.22, line integral <= 1.13e+09)  [5s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+6.888e-06. smallest d*(ratio-1) for d>=47: 0.0034  [17s]
  real: tau+lnB in [-0.161,0.811] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 1.0000, G in[-0.142,1.000] K min(b<=1) 0.844
  real: tau+lnB in [-0.338,1.626] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 1.0000, G in[-0.124,1.000] K min(b<=1) 1.336
  real: tau+lnB in [-0.419,2.074] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 1.0000, G in[-0.127,1.000] K min(b<=1) 1.522
  real: tau+lnB in [-0.438,2.187] (B>=1), max tau/min(4/mu,14.63/B)=1.000, D/D0 max(b<=1) 0.9996, G in[-0.128,1.000] K min(b<=1) 1.563
bracket margins S-R 0.0602, R-(S-m) 0.0361 (both must be >0)
D>=D_low violations 0 min ratio 1.000000 min D-D_app for d>=401, b<=1: -10.69 (bound -17)
6
Sun Dec 27 00:16:39 UTC 2026
````

### TOOL CALL Bash  2026-12-27T00:16:48

````
command:
cd /WORK/PC-9009180; TZ=UTC ls -l --time-style='+%F %H:%M' dev/*.py | awk '{print $6,$7,$8}' | sort | head -30
python3 - <<'E'
m=open('dev/main.py').read()
a="loss=17+16*((1+2*e)/3+math.log(2))\n"
assert a in m
m=m.replace(a,a+"    eff=loss/(math.pi*math.sqrt(2))+math.sqrt(e)/(1-e)**2*(1+0.387*e)          # R_0/Delta R >= 1+(2 log 2-1)/d-eff*d^(-3/2)\n    okc=okc and eff<7.6 and 7.6*math.sqrt(e)<2*math.log(2)-1-1e-9\n")
m=m.replace("loss %.2f < %.2f'%(wm,cnt,loss,need))","loss %.2f < %.2f. ratio >= 1+(2log2-1)/d-7.6 d^(-3/2)'%(wm,cnt,loss,need))")
open('dev/main.py','w').write(m)
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py; cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E 'CLAIM|TEST|CONTROL' check_output.txt | cut -c1-200

description:
Check the effective inequality in claim 5 and rerun, list file times for the log

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:17:15

````
2026-12-26 23:39 dev/fl.py
2026-12-26 23:39 dev/t1.py
2026-12-26 23:41 dev/sy.py
2026-12-26 23:42 dev/t2.py
2026-12-26 23:43 dev/map.py
2026-12-26 23:44 dev/t3.py
2026-12-26 23:49 dev/map2.py
2026-12-26 23:51 dev/t5.py
2026-12-26 23:54 dev/t6.py
2026-12-26 23:55 dev/t6c.py
2026-12-26 23:55 dev/t7.py
2026-12-26 23:56 dev/t8.py
2026-12-26 23:59 dev/t10.py
2026-12-26 23:59 dev/t9.py
2026-12-26 23:59 dev/t9b.py
2026-12-26 23:59 dev/tail.py
2026-12-27 00:01 dev/corner.py
2026-12-27 00:08 dev/core.py
2026-12-27 00:09 dev/a1.py
2026-12-27 00:09 dev/a2.py
2026-12-27 00:09 dev/a3.py
2026-12-27 00:10 dev/a4.py
2026-12-27 00:10 dev/a5.py
2026-12-27 00:15 dev/head.py
2026-12-27 00:16 dev/main.py
exit 0
CLAIM 1: PASS  exact map to an equation linear in b: 18 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [5s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 0.00118 for 4<=d<=400 (step 0.22, line integral <= 1.13e+09)  [5s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+6.888e-06. smallest d*(ratio-1) for d>=47: 0.0034  [17s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.599e-05, d=44: <= 1-1.862e-04  [17s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss 33.45 < 34.15. ratio >= 1+(2log2-1)/d-7.6 d^(-3/2)  [21s]
CLAIM 6: PASS  R_0-Delta R in [-0.01418, -0.01126] at d=45 and in [0.00106, 0.00397] at d=46  [21s]
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46: all refused)
ALL CLAIMS PASS 26s
````

### TOOL CALL Bash  2026-12-27T00:17:49

````
command:
cd /WORK/PC-9009180/out
cat > README.md <<'E'
# The static term overtakes sound exactly at dimension 46

**Result.** For the holographic capacity growth problem as stated, $R_0<\Delta R$ for every integer $4\le d\le45$ and $R_0>\Delta R$ for every integer
$d\ge46$. The answer to the question is yes. No comparison is reversed or equal.

## Claims

1. **Exact reformulation.** With $b=u^2$ an explicit first order map takes the static equation to $(pf')'=b\,q\,f$, which is linear in $b$, and the integrand of $R_0$
   becomes exactly $f_U(X)^2+\pi^2f_G(X)^2$ (Lemma 1).
2. **Explicit quadrature error.** After $u=\log(1+e^v)$ the trapezoidal rule with step 0.22 has error at most 0.00119 for the momentum integral, for all $4\le d\le400$ (Lemmas 2 to 5).
3. **$R_0>\Delta R$ for $46\le d\le400$.** At $d=46$: $R_0/\Delta R\ge1+6.88\cdot10^{-6}$. For $47\le d\le400$: at least $1+7.2\cdot10^{-5}$.
4. **$R_0<\Delta R$ for $4\le d\le45$**, large-momentum tail included. The closest case is $d=45$: $R_0/\Delta R\le1-7.59\cdot10^{-5}$.
5. **$R_0>\Delta R$ for all $d\ge401$**, with $R_0/\Delta R\ge1+(2\log2-1)/d-7.6\,d^{-3/2}>1$.
6. **Enclosures at the crossing.** $R_0-\Delta R\in[-0.01418,-0.01126]$ at $d=45$ and $R_0-\Delta R\in[0.00106,0.00397]$ at $d=46$.

Claims 3, 4 and 5 together settle every integer $d\ge4$. The proof is in `proof.md`. It is computer assisted: the finite part and one inequality on a compact region are checked in ball arithmetic.

## How to reproduce

```
cd out
python3 -I verify.py        # about 30 seconds on one core, needs numpy, scipy, sympy, mpmath
```

The program prints one line per claim and exits with 0 only if all pass. It compares its enclosures with 50-digit values from separate code at $d=4$, and it checks that four false statements are refused. The saved output is `check_output.txt`.

- `runs/enclosures.csv`: certified bounds of $R_0/\Delta R$ for $d=4,\dots,46$ (two-sided) and $d=47,\dots,400$ (lower), written by `src/table.py`.
- `src/float_solver.py`, `src/test_*.py`: floating point tests of the lemmas with a solver of the original equation. They are not part of the proof. Logs are in `runs/`.

## Closest earlier result

X. Zhang and Z. Cui, "When does the static term overtake sound?" (github.com/DelicateNorman/sound-crossing), prove $R_0/\Delta R=1+(2\log2-1)/d+O(d^{-3/2})$ without an effective cutoff and give an uncertified numerical table for $4\le d\le48$. The expansion, its coefficient and the numerical location of
the crossing are theirs. New here: the exact map, explicit error bounds, certified signs for $4\le d\le400$ and an explicit cutoff with an effective inequality. For $d=6$ the linear equation is the known scalar glueball equation $S_4$ of hep-th/0003115.

## What stays open

Nothing for integer $d\ge4$. A single crossing of the continuous function of real $d$ is not shown here. The gravitational prescription is taken as given, as the problem asks.
E
cat >> log.md <<'E'
- 2026-12-26 23:26 UTC. New session. Public issue search: nobody has posted on this problem.
- 2026-12-26 23:39 UTC. Floating point prototype for complex momentum. With u = log(1+e^v) the trapezoidal rule converges very fast (step 0.4 already gives eight digits), so a strip bound was chosen instead of panel quadrature.
- 2026-12-26 23:41 to 23:49 UTC. Found an equation that is linear in b = u^2 and an explicit map from the original equation to it. The integrand becomes f_U(X)^2 + pi^2 f_G(X)^2. First seen numerically to 1e-10, then checked symbolically.
- 2026-12-26 23:51 UTC. First ball arithmetic solver works. Dead end: one grid for all momenta fails at large b, because the Taylor tail condition is violated. Fixed with three grids.
- 2026-12-26 23:54 to 23:56 UTC. Large d: a trial function without the factor x^(b/2) leaves an error of order 1/(mu+b) in the lower bound. With this factor the difference to the comparison function stays bounded.
- 2026-12-26 23:59 UTC. Two-sided bound for large momentum from an energy and the Wronskian. It contains the floating point values.
- 2026-12-27 00:01 UTC. All parts assembled in one checker. First run: the bound for d >= 401 passes with constant 17 after a finer box cover. The sums for d just above 46 were cut at too small momentum and failed. Cutoff raised.
- 2026-12-27 00:02 UTC. All claims pass. Public issue search and proposal thread: nothing new.
- 2026-12-27 00:08 UTC. Audit of the code against the lemmas. One rounding term in the exterior step was slightly too small and was enlarged. Added self-tests with 50 digits, including a separate power series solution at d = 4. All pass.
- 2026-12-27 00:10 UTC. Attack on the lemmas with floating point tests: complex strip bounds, bounds for tau, trial function, large-momentum bracket, corner bound. No violation. All 45 published gaps (d = 4 to 48) and the values of Table 1 of arXiv 2612.31489 at d = 4 and 10 lie inside the certified enclosures.
- 2026-12-27 00:11 to 00:15 UTC. Proof written. Fresh search for prior work: citing papers, repositories, Zenodo, theses, personal pages. Nothing that gives the result. The proposers' repository still has its single commit.
- 2026-12-27 00:16 UTC. Found that for d = 6 the linear equation is the scalar glueball equation S_4 of hep-th/0003115. Credited, and the identity was added to claim 1.
E
cat >> sources.md <<'E'

Opened in the last session.

- R. C. Brower, S. D. Mathur, C.-I. Tan, Glueball spectrum for QCD from AdS supergravity duality, https://arxiv.org/abs/hep-th/0003115. Read the abstract and section 2.2 and searched appendix A. Took equation (14) for S_4,
  which is the case d = 6 of the linear equation used here.
- Checked again on 27 December 2026: the commit list and file list of https://github.com/DelicateNorman/sound-crossing (one commit, bea5a616). The published gaps in results.csv were compared with the certified enclosures.
- Searched again on 27 December 2026, nothing relevant found: papers citing arXiv 2612.31489 (none), a GitHub repository search, a Zenodo search (matched loosely, weak evidence), and four web searches (threshold and large dimension, exact static master
  equation, theses, personal pages). The results were judged by title and search summary only.
E
cat > /tmp/mk_9180.py <<'E'
import json,sys
r={[setup field],"claim":"full solution",
"title":"R_0 < Delta R for 4<=d<=45 and R_0 > Delta R for every integer d>=46, so the threshold 46 is exact",
"open_part":"The whole question: whether the static contribution stays below sound for every integer 4<=d<=45 and above it for every integer d>=46. The answer is yes.",
"builds_on":"None",
"result":"For every integer $4\\le d\\le45$ we have $R_0<\\Delta R$, and for every integer $d\\ge46$ we have $R_0>\\Delta R$. The proof maps the static equation exactly to an equation that is linear in $u^2$, where the integrand of $R_0$ becomes $f_U(X)^2+\\pi^2f_G(X)^2$. This gives an explicit error bound for the trapezoidal rule in the momentum integral. Ball arithmetic then certifies the sign for every $4\\le d\\le400$, with the large-momentum tail included where an upper bound is needed. At the crossing $R_0-\\Delta R$ lies in $[-0.01418,-0.01126]$ for $d=45$ and in $[0.00106,0.00397]$ for $d=46$. For every $d\\ge401$ an explicit trial function gives $R_0/\\Delta R\\ge1+(2\\log2-1)/d-7.6d^{-3/2}>1$. The expansion with this coefficient, without an explicit constant or cutoff, was proved before by the proposers of the problem.",
"checker_note":"One program checks all six claims in about 30 seconds on one core with outward rounding, tests 781 enclosures against 50-digit values (including separate power series code at d=4), and refuses four false statements. All 45 gaps published by the proposers lie inside the certified enclosures.",
"sources":["J. Virrueta, The sound of Renyi growth, arXiv 2612.31489, https://arxiv.org/abs/2612.31489, definition of R_0, Table 1, section 9.2 (R_0 'is known only numerically')",
"X. Zhang and Z. Cui, When does the static term overtake sound?, https://github.com/DelicateNorman/sound-crossing (commit bea5a616), scaled problem, expansion without effective constant, comparison function, uncertified table",
"R. C. Brower, S. D. Mathur, C.-I. Tan, Glueball spectrum for QCD from AdS supergravity duality, https://arxiv.org/abs/hep-th/0003115, equation (14) for S_4, the d=6 case of the linear equation"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
"notes":["Method: exact map to a Sturm-Liouville equation linear in u^2, trapezoidal rule with a proved strip bound, ball arithmetic, WKB energy bound for the tail, variational trial function for large d.",
"Hypotheses: integer d>=4 and the dimensionless formulation of the problem, with the gravitational prescription taken as given.",
"Closest earlier result: the note of Zhang and Cui, which proves R_0/Delta R = 1+(2 log 2-1)/d+O(d^(-3/2)) without a cutoff and locates the crossing numerically.",
"New beyond it: certified signs for 4<=d<=400, an explicit inequality for d>=401, and the exact reformulation behind both.",
"For d=6 the linear equation is the known scalar glueball equation S_4 of hep-th/0003115. The map from the capacity problem and the identity for the integrand are new to our knowledge.",
"Not treated: a single crossing for non-integer d."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
E
python3 -I /tmp/mk_9180.py summary.json; rm /tmp/mk_9180.py
python3 -c "
import json;r=json.load(open('summary.json'));print(len(r['title']),r['result'].count('. ')+1);assert ';' not in json.dumps(r) and '\\\\\\\\,' not in r['result']"
grep -n ';' README.md log.md sources.md proof.md summary.json | head; grep -nEi 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/lvm|the plan' -r . | head; grep -n '#.*;' verify.py | cut -c1-140 | head; python3 -I /TOOLS/list_issues.py PC-9009180 | tail -1; python3 -I /TOOLS/list_issues.py PC-9009180 --comments 9180 | tail -1 | cut -c1-200; date -u

description:
Write README, log, sources and result file, then run consistency checks
````

### TOOL RESULT  2026-12-27T00:17:50

````
98 7
0 issue(s) name PC-9009180
0 issue(s) name PC-9009180
Sun Dec 27 00:17:50 UTC 2026
````

## ASSISTANT  2026-12-27T00:18:01

One last addition: the proof should say how the final tail evaluation drops two terms, which only makes the bound larger. The question is fully settled and all deliverables are in `out/`.

### TOOL CALL Bash  2026-12-27T00:18:04

````
command:
cd /WORK/PC-9009180/out
python3 - <<'E'
s=open('proof.md').read()
a="with the ball $0\\le\\delta\\le\\delta_{\\max}$ and $\\sigma_0=4$ gives $D\\le C_du^{-3}$."
assert s.count(a)==1
s=s.replace(a,a+" There the terms $-t_X^{-1/2}$ and those at $t_0$ in the brackets of $\\varpi$ are dropped, which only increases $\\varpi$.")
open('proof.md','w').write(s)
E
grep -c ';' proof.md; python3 -c "import json;print(json.load(open('summary.json'))['setup field'])"; tail -1 check_output.txt; ls; du -sh .; echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final checker run passes, deliverables complete, public issue search still empty." >> log.md
echo "
## 00:18 UTC DONE. All claims pass, deliverables complete in out/. Verdict [setup value], full solution." >> ../notes.md

description:
Final proof sentence and closing checks
````

### TOOL RESULT  2026-12-27T00:18:04

````
0
[setup value]
ALL CLAIMS PASS 26s
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
148K	.
````

## ASSISTANT  2026-12-27T00:18:06

Done.

## USER  2026-12-27T00:35:30

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T00:35:34

````
command:
cd /WORK/PC-9009180; date -u; ls -la; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the reviewer's list of problems
````

### TOOL RESULT  2026-12-27T00:35:34

````
Sun Dec 27 00:35:34 UTC 2026
total 160
drwxrwxr-x   8 user user  4096 Dec 27 00:35 .
drwxrwxr-x 713 user user 36864 Dec 27 00:34 ..
-rw-rw-r--   1 user user  7675 Dec 26 18:27 notes_statement.md
-rw-rw-r--   1 user user  9790 Dec 26 18:32 code_search.md
drwxrwxr-x   3 user user  4096 Dec 27 00:10 dev
drwxrwxr-x   4 user user  4096 Dec 26 18:33 dl
drwxrwxr-x   2 user user  4096 Dec 26 16:37 input
-rw-rw-r--   1 user user  5512 Dec 27 00:18 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 00:17 out
-rw-rw-r--   1 user user  7597 Dec 26 18:27 notes_plan.md
-rw-rw-r--   1 user user  4701 Dec 26 18:35 notes_literature.md
-rw-rw-r--   1 user user 10773 Dec 27 00:35 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 26 18:35 runs
drwxrwxr-x   2 user user  4096 Dec 26 18:26 work
   95  1914 10773 notes_review.md
[setup line removed]
Closest earlier result: X. Zhang and Z. Cui, "When does the static term overtake sound?", github.com/DelicateNorman/sound-crossing (one commit): R_0/Delta R = 1 + (2 log 2 - 1)/d + O(d^(-3/2)) with no effective cutoff, and uncertified gaps -0.01291216 and +0.00232326 at d = 45, 46.
[setup line removed]

# Review report, PC-9009180 (pending proposal 9180)

## Summary

The main theorem survived every test I could make in the time. I found no error in parts (a), (b), (c), which are the whole question.
I hold the result for one reason. Theorem (d) and Claim 6 state the enclosure of R_0 - Delta R at d = 46 as [0.00106, 0.00397].
The checker certifies only [0.00105566, 0.00397098]. Both ends were rounded inward, so the stated line is not what the certificate proves.
The fix takes minutes and does not touch any sign. The result stays strictly new after it.

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| R_0 < Delta R for every integer 4 <= d <= 45 | settled | Theorem (a), Claim 4. Upper bounds with tail included, largest at d = 45: ratio <= 0.9999240065 |
| R_0 > Delta R for every integer d >= 46 ("stay larger forever") | settled | Theorem (b). Claim 3 for 46 <= d <= 400 (d = 46: ratio >= 1.0000068879), Claim 5 for d >= 401 |
| "One reversed or equal comparison is a counterexample" | settled | all inequalities are strict with certified margins |
| Model: the dimensionless formulation, both squares, d = 3 excluded, prescription taken as given | not narrowed | same epsilon, lambda, c, X, v_E, w, P, F, G, U, L, Delta R, R_0 as in the problem. Lemma 1 proves that U is unique |

No "for all" was turned into "for large". No hypothesis was added. Integer d >= 4 is the range of the question. "Full solution" is the right claim type.

## What I checked and how

All code is mine unless stated, in `ref/`. Logs are in `runs/`.

1. Checker run. `python3 -I verify.py` in a copy: exit 0 in 26 s, ALL CLAIMS PASS, output identical to `check_output.txt` apart from timings.
2. Lemma 1 (exact map). I solved the original equation of the problem (Riccati from x = 0, Frobenius series at x = 1 for G and the logarithmic solution,
   Runge-Kutta to X, then L U and L G) and, separately, the linear equation (p f')' = b q f. The two values of D a
[... 8226 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:35:49

````
command:
cd /WORK/PC-9009180; T=/TOOLS
for p in hep-th/9908196 hep-th/9908175; do echo "=== $p"; python3 -I $T/read_paper.py $p 2>&1 | cut -c1-1000 | head -34; done; f=/PAPERS; grep -nE '432|\(5 ?r|p\+1|p \+ 1|S_\{?4|d-1|\(d-' $f/hep_th_9908196.txt | cut -c1-200 | head -30; echo ==; grep -nEi 'arbitrary|general p|scalar|\(p-|p\+1' $f/hep_th_9908175.txt | cut -c1-200 | head -40

description:
Open the two glueball papers the reviewer named
````

### TOOL CALL Bash  2026-12-27T00:35:53

````
command:
cd /WORK/PC-9009180; cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py | cmp - out/verify.py && echo same; grep -n '0\.22\|22)/100\|QERR\|def out\|out(' dev/main.py | cut -c1-260; python3 -I $PWD/../..//TOOLS/list_issues.py PC-9009180 | tail -1;  python3 -I ../..//TOOLS/list_issues.py PC-9009180 --comments 9180 | tail -1; grep -rnE '0\.22|0\.0011|1\.5\\?cdot|1\.13|7\.59|6\.88|7\.2|0\.0141|0\.0112|0\.0010|0\.0039|33\.4|34\.1|11\.88|12\.1|N=34|-15\.83' out/proof.md out/README.md out/summary.json | cut -c1-150

description:
Locate every place that states an affected number
````

### TOOL RESULT  2026-12-27T00:35:53

````
=== hep-th/9908196
cache file: /PAPERS/hep_th_9908196.txt (1405 lines)
# Discrete Spectrum of the Graviton in the $AdS^5$ Black Hole Background

arXiv:hep-th/9908196 (fetched 2026-12-27)

## Abstract

The discrete spectrum of fluctuations of the metric about an $AdS^5$ black hole background are found. These modes are the strong coupling limit of so called glueball states in a dual 3-d Yang-Mills theory with quantum numbers $J^{PC} = 2^{++}, 1^{-+}, 0^{++}$. For the ground state modes, we find the mass relation: $m(0^{++}) < m(2^{++}) < m(1^{-+})$. Contrary to expectation, the mass of our new $0^{++}$ state ($m^2=5.4573$) associated with the graviton is smaller than the mass of the $0^{++}$ state ($m^2=11.588$) from the dilaton. In fact the dilatonic excitations are exactly degenerate with our tensor $2^{++}$ states. We find that variational methods gives remarkably accurate mass estimates for all three low-lying levels while a WKB treatment describes the higher modes well.

Full text source: arxiv html

section headings:
=== hep-th/9908175
cache file: /PAPERS/hep_th_9908175.txt (1746 lines)
# Spin-Two Glueballs, Positive Energy Theorems and the AdS/CFT Correspondence

arXiv:hep-th/9908175 (fetched 2026-12-27)

## Abstract

We determine the spectrum of graviton excitations in the background geometry of the AdS soliton in p+2 dimensions. Via the AdS/CFT correspondence this corresponds to determining the spectrum of spin two excitations in the dual effective p-dimensional field theories For the cases of D3- and M5-branes these are the spin two glueballs of QCD_3 and QCD_4 respectively. For all values of p we find an exact degeneracy of the spectra of these tensor states and certain scalar excitations. Our results also extend the perturbative proof of a positive energy conjecture for asymptotically locally AdS spacetimes (originally proposed for p=3) to an arbritrary number of dimensions.

Full text source: arxiv html

section headings:
   43: ## 1 Introduction
  142: ## 2 Review of Scalar Spectra
  352: ## 3 The Graviton Spectrum
  417: ### 3.1 Simple Transverse Traceless Polarizations
  527: ### 3.2 Exotic Polarizations
  761: ## 4 Positive Energy Conjecture
 1008: ## 5 Discussion
 1318: ## Appendix A Appendix
 1532: ## References
427:$\eqalign{p_{2}(r)&=r^{2}(r^{4}-1)^{2}[3(r^{4}-1)+m^{2}r^{2}]\cr p_{1}(r)&=r(r^{4}-1)[3(r^{4}-1)(5r^{4}+3)+m^{2}r^{2}(7r^{4}+5)]\cr p_{0}(r)&=9(r^{4}-1)^{3}+2m^{2}r^{2}(3+2r^{4}+3r^{8})+m^{4}r^{4}
969:$\eqalign{r^{2}(r^{4}-1)^{2}&[-m^{2}r^{2}-3(r^{4}-1)]\tilde{q}_{1,rr}\cr+r(r^{4}-1)&[-2m^{4}r^{4}-m^{2}r^{2}(17r^{4}-5)-3(r^{4}-1)(9r^{4}-1)]\tilde{q}_{1,r}\cr-[m^{6}r^{6}+4m^{4}&r^{4}(3r^{4}-1)+4
1013:$\eqalign{r^{2}(r^{4}-1)^{2}(3(r^{4}-1)+&m^{2}r^{2})q_{3,rr}+r(r^{4}-1)[3(r^{4}-1)(5r^{4}+3)+m^{2}r^{2}(7r^{4}+5)]q_{3,r}\cr+[9(r^{4}-1)^{3}+&2m^{2}r^{2}(3+2r^{4}+3r^{8})+m^{4}r^{4}(r^{4}-1)]q_{3
==
7:We determine the spectrum of graviton excitations in the background geometry of the AdS soliton in p+2 dimensions. Via the AdS/CFT correspondence this corresponds to determining the spectrum of spin
38:of these tensor states and certain scalar excitations.
41:$p$=3) to an arbitrary number of dimensions.
72:In this case, the additional fermions and scalars appearing in the
98:of scalar glueballs for QCD 3,4 was been calculated [ 7 ] , and
100:techniques [ 14 , 15 , 16 ] . A similar scalar spectrum was calculated
101:for arbitrary D$p$-branes in ref. [ 10 ] .
109:$p$, we find a surprising degeneracy between the spin-two states and scalar
110:excitations associated with a minimally coupled massless scalar field propagating
137:dual to the AdS soliton in arbitrary dimensions. In
139:energy conjecture of ref. [ 13 ] extended to arbitrary
142:## 2 Review of Scalar Spectra
169:$\displaystyle{\rm with}\ f(r)=\left(1-\frac{R^{p+1}}{r^{p+1}}\right)$
179:$\beta=\frac{4\pi L^{2}}{(p+1)R}$
199:Scalar glueball spectra have also been analyzed in detail in
204:scalar field propagating in 
[... 2289 more characters cut ...]
````

### TOOL RESULT  2026-12-27T00:35:55

````
same
111:H=mp.mpf(22)/100
152:    P=Par.dims(ds);M=len(ds);vlo=-12 if upper else -13;n0=int(vlo/0.22)
174:        n2,u2,w2=nodes(n[-1]+1,int(100/0.22));tail_tables(P);I=np.repeat(np.arange(M),len(n2));q=np.tile(np.arange(len(n2)),M)
182:    return (pre*(ball(lo)-QERR)).lo(),(pre*(ball(hi)+QERR)).hi() if upper else None,P
184:    global QERR
186:    def out(n,ok,txt): res[n]=bool(ok);print('CLAIM %s: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',txt,time.time()-t0),flush=True)
192:    out(1,ok and wr<1e-7,'exact map to an equation linear in b: %d symbolic identities, original equation agrees at 24 points to %.1e'%(k,wr))
194:    ok,QERR,Nm=claim2();out(2,ok,'trapezoid error of the momentum integral <= %.5f for 4<=d<=400 (step 0.22, line integral <= %.2e)'%(QERR,Nm))
198:    out(3,np.all(l46>1),'R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+%.3e. smallest d*(ratio-1) for d>=47: %.4f'%(l46[0]-1,min((l46[1:]-1)*np.arange(47,401))))
199:    out(4,np.all(hiA[:-1]<1),'R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-%.3e, d=44: <= 1-%.3e'%(1-hiA[-2],1-hiA[-3]))
203:    out(5,okc and loss<need*(1-1e-9),'R_0/Delta R > 1 for all d>=401: D-D_app >= %.2f on 0<b<=1 (%d boxes, bound -17 used), loss %.2f < %.2f. ratio >= 1+(2log2-1)/d-7.6 d^(-3/2)'%(wm,cnt,loss,need))
206:    out(6,gl[-2]>-0.02 and gh[-2]<0 and gl[-1]>0 and gh[-1]<0.006,'R_0-Delta R in [%.5f, %.5f] at d=45 and in [%.5f, %.5f] at d=46'%(gl[-2],gh[-2],gl[-1],gh[-1]))
0 issue(s) name PC-9009180
0 issue(s) name PC-9009180
out/proof.md:12:(d) $R_0-\Delta R\in[-0.01418,-0.01126]$ at $d=45$ and $R_0-\Delta R\in[0.00106,0.00397]$ at $d=46$.
out/proof.md:138:Substitute $u=\log(1+e^v)$, so $I_0=\int_{\mathbb R}\Psi(v)dv$ with $\Psi(v)=D(u(v)^2)\varrho(v)$, $\varrho=\frac{du}{dv}=\frac1{1+e^
out/proof.md:140:**Lemma 5.** For $4\le d\le400$: $\big|h\sum_{n\in\mathbb Z}\Psi(nh)-I_0\big|\le\dfrac{2N}{e^{2\pi/h}-1}\le0.00119$ with $N=1.5\cdot1
out/proof.md:145:This is decreasing in $\mu$, and at $d=400$ it is at most $1.13\cdot10^9\le N$ (claim 2). Also $\Psi\to0$ uniformly in the strip as $
out/proof.md:151:All $\Psi(nh)$ are positive. So any partial sum minus $0.00119$ is a lower bound for $I_0$.
out/proof.md:225:The tables use $N=34$ or $42$ Taylor terms, $60$ to $92$ Frobenius terms, and start at $s=-26$, $-14$ or $-5$ for $b\le1$, $b\le40$, 
out/proof.md:268:The smallest lower bound is $-15.83$, and all four quantities are positive. $\square$
out/proof.md:271:$$I_0\ge\int_0^1D\,du\ge\int_0^\infty D_{\rm app}du-17-16\Big[\frac{1+2\epsilon}3+\log2\Big]=:\int_0^\infty D_{\rm app}du-\Lambda,\qq
out/proof.md:274:The right side is larger than 1 if and only if $\Lambda<\pi\sqrt2\,\epsilon^{-1/2}\big(2\log2-1-\frac\epsilon\lambda\big)$, since $\f
out/proof.md:275:For (c): $\frac{33.46}{\pi\sqrt2}\le7.532$, and the second factor in (12) is at most $1+0.387\epsilon$, so the first factor costs at 
out/proof.md:279:*(a), $4\le d\le45$.* $I_0\le h\sum\Psi(nh)+0.00119$ by Lemma 5. The sum is bounded above by four parts. Nodes with $v\le-12.1$ (they
out/proof.md:280:The largest is at $d=45$: $R_0/\Delta R\le1-7.59\cdot10^{-5}$.
out/proof.md:282:*(b), $46\le d\le400$.* $I_0\ge$ (partial sum of lower bounds) $-0.00119$. For $d=46$ the nodes up to $u=100$ are used, with $D\ge D_
out/README.md:10:2. **Explicit quadrature error.** After $u=\log(1+e^v)$ the trapezoidal rule with step 0.22 has error at most 0.00119 for the momentu
out/README.md:11:3. **$R_0>\Delta R$ for $46\le d\le400$.** At $d=46$: $R_0/\Delta R\ge1+6.88\cdot10^{-6}$. For $47\le d\le400$: at least $1+7.2\cdot1
out/README.md:12:4. **$R_0<\Delta R$ for $4\le d\le45$**, large-momentum tail included. The closest case is $d=45$: $R_0/\Delta R\le1-7.59\cdot10^{-5}
out/README.md:14:6. **Enclosures at the crossing.** $R_0-\Delta R\in[-0.01418,-0.01126]$ at $d=45$ and $R_0-\Delta R\in[0.00106,0.00397]$ at $d=46$.
out/summary.json:7: "result": "For every integer $4\\le d\\le45$ we have $R_0<\\Delta R$, and for every integer $d\\ge46$ we have $R_0>\\Delta R$. T
[... 2 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:35:58

````
command:
f=/PAPERS; sed -n 527,665p $f/hep_th_9908175.txt | grep -v '^\s*$' | cut -c1-900 | head -70

description:
Read the general-p exotic polarisation section
````

### TOOL RESULT  2026-12-27T00:35:58

````
### 3.2 Exotic Polarizations
The remaining linearized graviton solutions come in two categories.
The first would appear as vectors in the dual field theory, and they
may be given with the same ansatz as in eq. ( 20 )
$H_{ab}=\varepsilon_{ab}\,{r^{2}\over L^{2}}H(r)$
(29)
however, in this case the nonvanishing components of the polarization tensor take
the form
$\varepsilon_{\tau\mu}=\varepsilon_{\mu\tau}=v_{\mu}\ ,\qquad{\rm with}\ k\cdot v=0\ {\rm and}\ v\cdot v=1\ .$
(30)
Thus this vector solution contains $(p-1)$ independent modes.
Substituting into the equations of motion ( 17 )
now yields the radial equation
$\frac{\partial^{2}H(r)}{\partial r^{2}}+\frac{(p+2)}{r}\frac{\partial H(r)}{\partial r}+\frac{M^{2}L^{4}r^{p-3}}{\left(r^{p+1}-R^{p+1}\right)}H(r)=0\ .$
(31)
Using
the field redefinition $H(r)=\alpha(r)\phi(r)$ where now $\alpha(r)=\sqrt{\frac{r-R}{r^{p+2}}}$
and again changing variables to the $y$ coordinate as before, we find a
Schrödinger-like equation where the potential is given by:
$V(y)=\frac{1}{4}+\frac{p(p+2)e^{2y}}{4\left(1+e^{y}\right)^{2}}-\frac{M^{2}L^{4}}{R^{2}}\frac{e^{2y}\left(1+e^{y}\right)^{p-3}}{\left(1+e^{y}\right)^{p+1}-1}$
(32)
Figure 2: Plot of the effective potential $V(y)$ in eq. ( 32 )
for $p=3$ and $\frac{M^{2}L^{4}}{R^{2}}=50$. There are two classical
turning points for finite values of $y$.
This potential has the following asymptotic forms,
$\displaystyle V(y\gg 0)$
$\displaystyle=$
$\displaystyle\frac{(p+1)^{2}}{4}-\frac{p(p+2)}{2}e^{-y}+\left(\frac{p(p+2)}{4}-\frac{M^{2}L^{4}}{R^{2}}\right)e^{-2y}+\ldots$
$\displaystyle V(y\ll 0)$
$\displaystyle=$
$\displaystyle\frac{1}{4}-\frac{M^{2}L^{4}}{R^{2}}e^{y}+\ldots$
(33)
and thus has classical turning points located at:
$\displaystyle y_{+}$
$\displaystyle=$
$\displaystyle\log{\frac{2ML^{2}}{(p+1)R}}$
$\displaystyle y_{-}$
$\displaystyle=$
$\displaystyle-\log{\frac{4M^{2}L^{4}}{R^{2}(p+1)}}$
(34)
Note in this case that the inner turning point, $r_{-}$
(given in terms of the original $r$ coordinate),
is situated away from the surface $r=R$. Given these results,
the WKB mass spectrum is:
$M^{2}(p)=n\left(n+\frac{p+5}{4}\right)\frac{16\pi^{3}}{\beta^{2}}\left(\frac{\Gamma\left(\frac{3+p}{2(p+1)}\right)}{\Gamma\left(\frac{1}{p+1}\right)}\right)^{2}+O(n^{0})\ .$
(35)
Note that this WKB result is very similar to that for the scalars
(and transverse traceless gravitons) given in eq. ( 13 ),
with the only difference being in the coefficient of the $O(n)$ term.
For the cases of interest for QCD 3,4 , this expression yields
$\displaystyle M^{2}(p=3)$
$\displaystyle\simeq$
$\displaystyle\frac{56.67}{\beta^{2}}n\left(n+2\right)+O(n^{0})$
$\displaystyle M^{2}(p=5)$
$\displaystyle\simeq$
$\displaystyle\frac{65.86}{\beta^{2}}n\left(n+\frac{5}{2}\right)+O(n^{0})$
(36)
and so these vector excitations are slightly heavier than the tensors or
scalars. The latter applies generally for $p<7$, while in fact the
vectors become lighter for $p>7$. At $p=7$, one finds that the
vector spectrum here is degenerate with that for the scalars, however,
this is a degeneracy which only holds within the approximations of our
WKB calculation. Since the effective potentials ( 7 ) and
( 32 ) remain different for $p=7$, this degeneracy should be lifted
by higher order corrections, but we can not say which set of states will
give the heavier spectrum.
The last polarization is diagonal and would appear as a scalar
excitation in the $p$-dimensional field theory.
To construct this final solution of the linearized equations
of motion ( 17 ), we begin with the following ansatz:
````

### TOOL CALL Bash  2026-12-27T00:36:00

````
command:
f=/PAPERS; grep -nE '0\^\{\+\+\}|three|eq.*\(1[0-9]\)|\^\{2\}\)\^\{2\}|5\.45|-1\)\^\{2\}' $f/hep_th_9908196.txt | cut -c1-220 | sed -n 1,40p; grep -nE '64|3r\^|r\^\{4\}-1\)\^' $f/hep_th_9908196.txt | cut -c1-260 | head -20

description:
Find the scalar graviton equation in the d=4 paper
````

### TOOL RESULT  2026-12-27T00:36:00

````
7:The discrete spectrum of fluctuations of the metric about an $AdS^5$ black hole background are found. These modes are the strong coupling limit of so called glueball states in a dual 3-d Yang-Mills theory with quantum 
38:Yang-Mills theory with quantum numbers $J^{PC}=2^{++},1^{-+},0^{++}$ . For the ground state modes, we find the mass relation:
39:$m(0^{++})<m(2^{++})<m(1^{-+})$ . Contrary to expectation, the
40:mass of our new $0^{++}$ state ( $m^{2}=5.4573$ ) associated with the
41:graviton is smaller than the mass of the $0^{++}$ state ( $m^{2}=11.588$ )
45:for all three low-lying levels while a WKB treatment
61:mass spectrum for $0^{++}$ states associated with $Tr[F^{2}]$ at strong
82:$2^{++}$, $1^{-+}$, $0^{++}$ in a 3-d Yang Mills theory [10]. Contrary to
83:expectations, we find that the mass gap defined by the lowest $0^{++}$
90:$m(0^{++})<m({\tilde{0}}^{++})=m(2^{++})<m(1^{-+}),$
117:In sec II, we derive three different wave equations that arise from
427:$\eqalign{p_{2}(r)&=r^{2}(r^{4}-1)^{2}[3(r^{4}-1)+m^{2}r^{2}]\cr p_{1}(r)&=r(r^{4}-1)[3(r^{4}-1)(5r^{4}+3)+m^{2}r^{2}(7r^{4}+5)]\cr p_{0}(r)&=9(r^{4}-1)^{3}+2m^{2}r^{2}(3+2r^{4}+3r^{8})+m^{4}r^{4}(r^{4}-1).\cr}$
431:To calculate the discrete spectrum for our three equation, one must
474:$J^{PC}=0^{++}$
479:5.4573
603:$m^{2}_{S,0}=5.4573$. An improved
627:force” necessary in forming “zero-energy” bound states. For all three
689:We have carried out this WKB analysis for all three cases, and have obtained
720:all three distinct modes. Interestingly, except for the lowest scalar
750:Appendix C that, for all three cases, each
775:Eq. (4.1). More generally, since $V(x;m^{2})\rightarrow m^{2}V_{0}(x)$ for all three cases, this explains our finding that the
820:$m(0^{--})/m(0^{++})=1.45\pm 0.03$, found in weak coupling lattice simulations and the ratio,
821:$m(0^{--})/m(0^{++})\simeq 1.50$, found at strong coupling
825:$0^{++}$ state will somewhat upset this quantitative correspondence.
833:$0^{++}$ state should couple to
852:$0^{++}$ state: $m(0^{++})\simeq\sqrt{5.457}~b\simeq 2.3~b$. This
887:$m(0^{++})<m({\tilde{0}}^{++})=m(2^{++})<m(1^{-+})$
934:$q_{3}=-{1\over(r^{4}-1)^{2}(3r^{4}-1)}[2r^{8}q_{2}(r)-r^{5}(r^{4}-1)q_{2,r}(r)+4(r^{4}-1)q_{1}(r)]e^{-mx_{3}}$
945:$\eqalign{r^{3}(r^{4}-1)^{2}&[m^{2}r^{2}+3(r^{4}-1)]q_{1,rrr}\cr+r^{2}(r^{4}-1)&[-m^{4}r^{4}+2m^{2}r^{2}(r^{4}+5)+3r^{2}(r^{4}-1)^{2}(3r^{4}+5)]q_{1,rr}\cr+r[-4m^{4}r^{4}+&m^{2}r^{2}(23-6r^{4}-r^{8})-3(r^{4}-1)^{2}(3
948:three constants of integration) instead of a second order system as in the
969:$\eqalign{r^{2}(r^{4}-1)^{2}&[-m^{2}r^{2}-3(r^{4}-1)]\tilde{q}_{1,rr}\cr+r(r^{4}-1)&[-2m^{4}r^{4}-m^{2}r^{2}(17r^{4}-5)-3(r^{4}-1)(9r^{4}-1)]\tilde{q}_{1,r}\cr-[m^{6}r^{6}+4m^{4}&r^{4}(3r^{4}-1)+4m^{2}r^{2}(5r^{4}-1)
1007:$q_{2}=-{r^{5}(r^{4}-1)q_{1,r}+2r^{8}q_{1}\over(r^{4}-1)^{2}(3r^{4}-1)}$
1013:$\eqalign{r^{2}(r^{4}-1)^{2}(3(r^{4}-1)+&m^{2}r^{2})q_{3,rr}+r(r^{4}-1)[3(r^{4}-1)(5r^{4}+3)+m^{2}r^{2}(7r^{4}+5)]q_{3,r}\cr+[9(r^{4}-1)^{3}+&2m^{2}r^{2}(3+2r^{4}+3r^{8})+m^{4}r^{4}(r^{4}-1)]q_{3}=0.\cr}$
1167:The resulting effective potentials for all three cases are:
1178:(a) $m^{2}\rightarrow\infty$: For all three
427:$\eqalign{p_{2}(r)&=r^{2}(r^{4}-1)^{2}[3(r^{4}-1)+m^{2}r^{2}]\cr p_{1}(r)&=r(r^{4}-1)[3(r^{4}-1)(5r^{4}+3)+m^{2}r^{2}(7r^{4}+5)]\cr p_{0}(r)&=9(r^{4}-1)^{3}+2m^{2}r^{2}(3+2r^{4}+3r^{8})+m^{4}r^{4}(r^{4}-1).\cr}$
934:$q_{3}=-{1\over(r^{4}-1)^{2}(3r^{4}-1)}[2r^{8}q_{2}(r)-r^{5}(r^{4}-1)q_{2,r}(r)+4(r^{4}-1)q_{1}(r)]e^{-mx_{3}}$
938:$\eqalign{4r(3r^{4}-1)q_{1,r}+3r^{5}(r^{4}+1)q_{2,r}&-8(3r^{4}+1)q_{1}\cr-[6r^{4}(r^{4}-1)&+m^{2}{r^{6}(3r^{4}-1)\over r^{4}-1}]q_{2}=0\cr}$
940:$\eqalign{3r^{2}(r^{8}-1)q_{1,rr}+r[3(r^{4}+3)&(r^{4}+1)-4m^{2}r^{2}]q_{1,r}\cr+[-12(r^{4}+1)^{2}&+m^{2}r^{2}(3r^{4}-1)]q_{1}-m^{2}r^{6}[m^{2}{r^{2}\over r^{4}-1}+3]q_{2}=0\cr}$
945:$\eqalign{r^{3}(r^{4}-1)^{2}&[m^{2}r^{2}+3(r^{4}-1)]q_{1,rrr}\cr+r^{2}(r^{4}-1)&[-m^{4}r^{4}+2m^{2}r^{2}(r^{4}+5)+3r^{2}(r^{4}-1)^{2}(3r^{4}+5)]q_{1,rr}\cr+r[-4m
[... 774 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:36:04

````
command:
f=/PAPERS; sed -n 662,760p $f/hep_th_9908175.txt | grep -v '^\s*$' | cut -c1-900 | head -60; echo =====; sed -n 910,945p $f/hep_th_0003115.txt | grep -v '^\s*$' | cut -c1-300; echo ====; sed -n 1818,1832p $f/hep_th_0003115.txt

description:
Read the general-p scalar equation and the d=4 one
````

### TOOL RESULT  2026-12-27T00:36:04

````
while the function $d(r)$ is determined by $b(r)$ and $H(r)$ through the
relation
$\displaystyle d(r)=-\frac{r^{2}}{2L^{2}M^{2}}\frac{\partial b(r)}{\partial r}+\frac{(p+1)r^{2}R^{p+1}}{2\left(2pr^{p+1}-(p-1)R^{p+1}\right)L^{2}M^{2}}\frac{\partial H(r)}{\partial r}$
$\displaystyle+\frac{p(p+1)^{2}r^{p+2}R^{p+1}H(r)}{\left(2pr^{p+1}-(p-1)R^{p+1}\right)^{2}L^{2}M^{2}}\ .$
(39)
Hence one has the freedom to choose $d(r)$ by making the appropriate choice
for the functional form of $b(r)$. For the present calculations, a convenient
choice is to eliminate the derivative terms appearing in eq. ( 39 ), which
allows one to express the polarization tensor explicitly in terms of $H(r)$.
This gauge choice is accomplished by choosing
$b(r)=-\frac{(p+1)R^{p+1}}{2pr^{p+1}-(p-1)R^{p+1}}H(r)$
(40)
which yields
$d(r)=\frac{2p(p+1)^{2}r^{p+2}R^{p+1}H(r)}{M^{2}L^{2}\left(2pr^{p+1}-(p-1)R^{p+1}\right)^{2}}\ .$
(41)
An alternative choice is
to set $b(r)=-a(r)$, for which the diagonal components of the polarization
along the $x^{\mu}$ directions have the form $\varepsilon_{\mu\nu}\propto\eta_{\mu\nu}$.
Thus this choice makes manifest the Lorentz invariance of
this polarization in the $p$ dimensions of the field theory --- otherwise
it would only be Lorentz invariant up to a gauge transformation ---
and so it is obvious that these modes are actually dual to
scalar excitations in the field theory. 5 5
5
Note that with $b=-a$
in eq. ( 37 ), there are still the off-diagonal components $H_{r\mu}\propto k_{\mu}$,
but they do not
constitute an independent vector. Further one could remove these components with
an infinitesimal diffeomorphism with $v_{a}=-d(r)\exp(ik\cdot x)\,\delta^{r}_{a}$, but then
the ansatz for the diagonal components becomes even more complicated.
Using the results in eq. ( 38 ), the coupled set of
equations ( 17 ) reduce to a single second order linear
ODE for the function $H(r)$ which upon redefining $H(r)$ by
$H(r)=\eta(r)\psi(r)$ where
$\eta(r)=\sqrt{\frac{r-R}{r(r^{p+1}-R^{p+1})}}$
(42)
and changing to the $y$ coordinate of the previous sections takes the
standard Schrödinger form ( 6 ) with a potential given by
$\displaystyle V(y)$
$\displaystyle=$
$\displaystyle\frac{1}{4}+\frac{e^{2y}\left(p(p+2)\left(1+e^{y}\right)^{2(p+1)}-2p(p+2)\left(1+e^{y}\right)^{p+1}-1\right)}{4\left(1+e^{y}\right)^{2}\left(\left(1+e^{y}\right)^{p+1}-1\right)^{2}}$
(43)
$\displaystyle\ -\frac{M^{2}L^{4}}{R^{2}}\frac{e^{2y}\left(1+e^{y}\right)^{p-3}}{\left(1+e^{y}\right)^{p+1}-1}-{2(p-1)(p+1)^{3}\left(1+e^{y}\right)^{p-1}e^{2y}\over\left(\left(1+e^{y}\right)^{p+1}-1\right)\left(2p\left(1+e^{y}\right)^{p+1}-p+1\right)^{2}}\ \ .$
The potential is written here in a way so that it only differs from the
scalar potential ( 7 ) by the addition of the last term.
Figure 3: Plot of the effective potential $V(y)$ in eq. ( 43 )
for $p=3$ and $\frac{M^{2}L^{4}}{R^{2}}=50$. Note the similarity
to fig. ( 1 ).
In the asymptotic regions, the potential has the following forms
$\displaystyle V(y\gg 0)$
$\displaystyle=$
$\displaystyle\frac{(p+1)^{2}}{4}-\frac{p(p+2)}{2}e^{-y}+\left(\frac{3p(p+2)}{4}-\frac{M^{2}L^{4}}{R^{2}}\right)e^{-2y}+\ldots$
$\displaystyle V(y\ll 0)$
$\displaystyle=$
$\displaystyle-\left((7p-10)+\frac{M^{2}L^{4}}{(p+1)^{2}R^{2}}\right)e^{y}+\ldots$
(44)
As can be seen in eq. ( 44 ), the behavior for large positive $y$ is
identical to that given in eq. ( 8 ) thus the turning point
is given by $y_{+}$ in
eq. ( 9 ). However, the behavior for large negative $y$ is
=====
### 3.2 Wave Equations and $QCD_{3}$ Glueball Spectrum
Metric fluctuations for $QCD_{3}$ have been obtained previously by
analyzing the linearized Einstein equations about the ${\bf AdS^{5}\times S^{5}}$ black hole background which leads to three independent equations,
$T_{3}$, $V_{3}$ and $S_{3}$ [ 10 , 11 , 12 ] . Fluctuations
$N_{3}$, $M_{3}$ and
$L_{3}$ can be found similarly, leading to all together six independent
equations for $QCD_{3}$. From the equation of
motion, we determine the
di
[... 1847 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:37:02

````
command:
cd /WORK/PC-9009180; cp dev/main.py dev/main_v1.py; cp out/runs/enclosures.csv dev/enclosures_v1.csv
python3 - <<'E'
import re
m=open('dev/main.py').read()
def r(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a[:80]); m=m.replace(a,b)
# known equation, every d
r("""    ok+=[z((36/r*v).subs(sb)-432*r**5/(5*r**6-2)**2)]
""","""    ok+=[z((36/r*v).subs(sb)-432*r**5/(5*r**6-2)**2)]
    d_,t=sp.symbols('d t',positive=True);p_=d_-1          # every d: last term of the potential (43) in hep-th/9908175, r^d=t, times -(r^(d+1)-r)/e^(2y)
    ok+=[z((d_**2/r*v).subs({x:1/t,mu:2/(d_-2)})-r*(t-1)*2*(p_-1)*(p_+1)**3*(t/r**2)/((t-1)*(2*p_*t-p_+1)**2))]
""")
a=m.index("H=mp.mpf(22)/100");b=m.index("# ================= claims 3 and 4: sums")
m=m[:a]+'''H=mp.mpf(1)/5
from fractions import Fraction
def dec(x,k,up):
    """decimal string with k digits after the point, rounded up or down exactly"""
    n=Fraction(float(x))*10**k;n=math.ceil(n) if up else math.floor(n);s='-' if n<0 else '';n=abs(n)
    return '%s%d.%0*d'%(s,n//10**k,k,n%10**k)
def sci(x,k,up):
    """the same for positive x in the form a.bcde-n"""
    e=math.floor(math.log10(x));n=Fraction(float(x))/Fraction(10)**e*10**k;n=math.ceil(n) if up else math.floor(n);return '%d.%0*de%+03d'%(n//10**k,k,n%10**k,e)
le=lambda x,s: Fraction(float(np.max(x.hi() if isinstance(x,B) else x)))<=Fraction(s)      # x <= the decimal s, exact comparison
ge=lambda x,s: Fraction(float(np.min(x.lo() if isinstance(x,B) else x)))>=Fraction(s)
def claim2():
    """constants of Sections 2 to 5 in ball arithmetic. Every number that the text states is tested, and later steps use the stated number"""
    ok=[];b=lambda s:mpball(mp.mpf(s));pi=mpball(mp.pi);l2=LN2;l4=2*LN2;l8=3*LN2;sq=sqrtb
    g=np.linspace(0,0.25,2001);e=hull(g[:-1],g[1:]);X=2+2.0*e/(1-2.0*e)
    ok.append(le(sq((1-e)*0.5)*bexp(e*blog(X))*2.0*atanb(sq(X-1)),'1.55'));J=b('1.55')
    qm=ball(81.0)/98.0;kG=qm/(1-qm/8.0);gp=1+kG/8.0;gm=1-kG/8.0;k1=(0.5+kG/8.0*(1+gp))/(gm*gm);Kh=gp*k1;fl=1+qm*gp/8.0*(k1+1);pq=ball(3.0)/8.0*64.0/81.0/8.0
    eK=sq(Kh*Kh+fl*fl/pq);ok+=[le(kG,'0.922'),le(k1,'0.951'),le(Kh,'1.06'),le(fl,'1.225'),ge(pq,'0.0370'),le(eK,'6.46')];eK=b('6.46')
    h=sq(ball(0.5));I=8.0*(1-h)-ball(8.0)/3.0*(1-h*0.5)+0.4*b('1')*(1-h*0.25)*1.0;I=8.0*(1-h)-ball(8.0)/3.0*(1-h*0.5)+b('0.4')*(1-h*0.25)
    cp=ball(32.0)/3.0*I-l2-1.5+ball(8.0)/3.0;cm=l4+ball(8.0)/9.0*0.25*58.0/9.0;cs1=1/(ball(3.0)/8.0*h/3.0);cs=cs1+4-l2
    ok+=[le(I,'0.9486'),le(cp,'10.592'),le(cm,'2.819'),le(cs1,'11.32'),le(4-l2,'3.31'),le(cs,'14.63')];cp=b('10.592');cm=b('2.819');cs=b('14.63')
    S=1/mpball(mp.cos(1));s1=mpball(mp.sin(1));f=S*5.0/3.0
    M=eK+pi+f*(cp+cm+l4)+cp+l2;Ex=sq(b('2.25')+b('56.25')*8.0/3.0);v=0.25/sq(ball(3.0)/16.0)*blog(ball(1.5))
    ok+=[le(M,'66.6'),le(Ex,'12.34'),le(v,'0.24')];M=b('66.6');y=b('12.34')*sq(ball(1.5))*bexp(b('0.24'));D2=16.0*y*y*M*M*bexp(2.0*J)
    gr=bexp(J*s1);t4=np.maximum((cp-l4).hi(),(cm+l4).hi());A0=gr*(eK+f*(l4+cm)+ball(t4)+l8+pi);kt=f*gr
    ok+=[le(D2,'590000000'),le(A0,'124.8'),le(kt,'11.37')];A0=b('124.8');kt=b('11.37')
    q=398.0*ball(2.0);N=S*(2.0*A0*A0+ball(8.0)/3.0*kt*kt*q*sq(q)*sq(cs)+D2)          # 4/mu=2(d-2), largest at d=400
    ok+=[le(N,'1130000000')];er=(2.0*b('1.13e9')/(bexp(ball(10.0)*pi)-1)).hi();ok.append(le(er,'0.0000514'))
    return all(ok),float(ball(5.14e-5).hi()),float(N.hi()),float(er),len(ok)
'''+m[b:]
r("n0=int(vlo/0.22)","n0=5*vlo                     # v>=-12 or v>=-13")
r("n,u,w=nodes(n0,80)","n,u,w=nodes(n0,90)")
r("nodes(n[-1]+1,int(100/0.22))","nodes(n[-1]+1,500)")
r("vl=float(H)*n2[-1]","vl=0.2*(1-1e-15)*n2[-1]")
r("ok,QERR,Nm=claim2();out(2,ok,'trapezoid error of the momentum integral <= %.5f for 4<=d<=400 (step 0.22, line integral <= %.2e)'%(QERR,Nm))",
  "ok,QERR,Nm,er,nc=claim2();out(2,ok,'trapezoid error of the momentum integral <= %s for 4<=d<=400 (step 0.2, line integral <= %s). %d stated constants tested in ball arithmetic'%(sci(er,2,True),sci(Nm,2,True),nc))")
a=m.index("    out(3,np.all(l46>1)");b=m.index("    # negative controls: false")
m=m[:a]+"""    k=np.argmin(l46[1:])
    out(3,ge(l46[0],1+Fraction(LOW46)) and ge(l46[1:],1+Fraction(LOW47)),'R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+%s. 47<=d<=400: >= 1+%s, smallest at d=%d'%(sci(l46[0]-1,2,False),sci(l46[1+k]-1,2,False),47+k))
    out(4,le(hiA[:-2],1-Fraction(UP44)) and le(hiA[-2],1-Fraction(UP45)),'R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-%s, 4<=d<=44: <= 1-%s'%(sci(1-hiA[-2],2,False),sci(1-hiA[:-2].max(),2,False)))
    okc,wm,pos,cnt,_=corner_check();e=ball(1.0)/401.0;pi=mpball(mp.pi);r2=sqrtb(ball(2.0));se=sqrtb(e)
    need=pi*r2*(2.0*LN2-1-e/(1-2.0*e))/se;loss=17+16.0*((1+2.0*e)/3.0+LN2);eff=loss/(pi*r2)+se/((1-e)*(1-e))*(1+ball(0.3863)*e)
    okc=okc and le(-wm,'15.83') and le(loss,'33.46') and ge(need,'34.14') and le(eff,'7.6') and le(ball(7.6000001)*se-2.0*LN2+1,'0')
    out(5,okc,'R_0/Delta R > 1 for all d>=401: D-D_app >= %s on 0<b<=1 (%d boxes, bound -17 used), loss <= %s < %s. ratio >= 1+(2log2-1)/d-%s d^(-3/2)'%(dec(wm,2,False),cnt,dec(loss.hi(),2,True),dec(need.lo(),2,False),dec(eff.hi(),1,True)))
    X=P.X;vE=bexp((P.eps-1)*P.sX)/sqrtb(P.lam);dv=ball(np.arange(4,47)-1.0);DR=vE*dv*sqrtb(dv);gl=(DR*(ball(loA)-1)).lo();gh=(DR*(ball(hiA)-1)).hi()
    inside=lambda s45,s46: ge(gl[-2],s45[0]) and le(gh[-2],s45[1]) and ge(gl[-1],s46[0]) and le(gh[-1],s46[1])
    out(6,inside(GAP45,GAP46),'R_0-Delta R in [%s, %s] at d=45 and in [%s, %s] at d=46. Tested: inside [%s, %s] and [%s, %s]'%(dec(gl[-2],7,False),dec(gh[-2],7,True),dec(gl[-1],7,False),dec(gh[-1],7,True),*GAP45,*GAP46))
"""+m[b:]
r("bad4=np.any(hiA[-1]<1)\n","bad4=np.any(hiA[-1]<1); bad5=inside(GAP45,('0.0022','0.0024'))\n")
r("R_0<Delta R at d=46: all refused)'%('PASS' if not(bad1 or bad2 or bad3 or bad4) else 'FAIL'))","R_0<Delta R at d=46, a gap interval at d=46 that is too narrow: all refused)'%('PASS' if not(bad1 or bad2 or bad3 or bad4 or bad5) else 'FAIL'))")
r("not(bad1 or bad2 or bad3 or bad4)\n","not(bad1 or bad2 or bad3 or bad4 or bad5)\n")
r("print('   d=%d ratio in [%.8f, %.8f]'%(i+4,loA[i],hiA[i]))","print('   d=%d ratio in [%s, %s]'%(i+4,dec(loA[i],8,False),dec(hiA[i],8,True)))")
r("original equation agrees at 24 points to %.1e'%(k,wr)","original equation agrees at 24 points to %s'%(k,sci(wr,1,True))")
r("def main():\n","""# the numbers stated in the text. The claims test exactly these
LOW46,LOW47,UP45,UP44='0.00000688','0.000072','0.0000759','0.000186'
GAP45=('-0.01418','-0.01126');GAP46=('0.00105','0.00398')
def main():
""")
m=m.replace("0.4*b('1')*(1-h*0.25)*1.0;I=8.0*(1-h)-ball(8.0)/3.0*(1-h*0.5)+","")
open('dev/main.py','w').write(m)
t=open('out/src/table.py').read();t=t.replace("_,ns['QERR'],_=ns['claim2']()","ns['QERR']=ns['claim2']()[1]");open('out/src/table.py','w').write(t)
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py; cd out; export OMP_NUM_THREADS=1; (python3 -I src/table.py verify.py runs/enclosures.csv)& timeout 115 python3 -I verify.py > ../dev/chk.txt 2>&1; echo exit $?; wait; cut -c1-330 ../dev/chk.txt | tail -20; sed -n '43,46p' runs/enclosures.csv

description:
Rewrite the affected checker parts and run it

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:37:29

````
[1]+  Done                    ( python3 -I src/table.py verify.py runs/enclosures.csv )
exit 1
CLAIM 1: PASS  exact map to an equation linear in b: 19 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [5s]
CLAIM 2: FAIL  trapezoid error of the momentum integral <= 5.14e-05 for 4<=d<=400 (step 0.2, line integral <= 1.14e+09). 21 stated constants tested in ball arithmetic  [5s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+7.65e-06. 47<=d<=400: >= 1+7.32e-05, smallest at d=47  [18s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.67e-05, 4<=d<=44: <= 1-1.86e-04  [18s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss <= 33.46 < 34.14. ratio >= 1+(2log2-1)/d-7.6 d^(-3/2)  [22s]
CLAIM 6: PASS  R_0-Delta R in [-0.0140615, -0.0113807] at d=45 and in [0.0011733, 0.0038551] at d=46. Tested: inside [-0.01418, -0.01126] and [0.00105, 0.00398]  [22s]
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46, a gap interval at d=46 that is too narrow: all refused)
   d=4 ratio in [0.74061293, 0.74125356]
   d=10 ratio in [0.95144168, 0.95162475]
   d=45 ratio in [0.99990513, 0.99992323]
   d=46 ratio in [1.00000765, 1.00002516]
NOT ALL CLAIMS PASS 27s
45,0.999905139,0.999923225
46,1.000007655,1.000025154
47,1.000073210,
48,1.000161592,
````

### TOOL CALL Bash  2026-12-27T00:37:56

````
command:
cd /WORK/PC-9009180
python3 - <<'E'
m=open('dev/main.py').read()
for a,b in (("le(N,'1130000000')","le(N,'1200000000')"),("b('1.13e9')","b('1.2e9')"),("le(er,'0.0000514')","le(er,'0.0000546')"),("ball(5.14e-5)","ball(5.46e-5)"),
 ("'0.00000688','0.000072','0.0000759','0.000186'","'0.00000764','0.000073','0.0000766','0.000186'"),("('-0.01418','-0.01126');GAP46=('0.00105','0.00398')","('-0.01407','-0.01138');GAP46=('0.00117','0.00386')")):
    assert m.count(a)==1,a; m=m.replace(a,b)
open('dev/main.py','w').write(m)
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py
cat > out/src/test_horizon_constants.py <<'E'
# floating point test of the constants in Sections 3 and 4: direct integration beyond the horizon at complex b=u^2 with u=log(1+e^v).
# Run from the folder of verify.py: python3 -I src/test_horizon_constants.py . Prints the largest value found next to the stated bound.
import numpy as np
from scipy.integrate import solve_ivp
mx={k:0.0 for k in ('kG 0.922','k1 0.951','Khat 1.06','flux 1.225','eK 6.46','J 1.55','growth 1','chi2 1.5','dchi2 7.5','chiX 1','K1 1')};pqmin=9
for d in (4,5,8,46,400):
    e=1/d;lam=1-2*e;mu=2*e/lam;m=1+mu;X=2+mu;n0=(1-e)/2
    q=lambda x:n0*x**(-lam-1)*((x+mu)/(X-x))**2;pa=lambda x:(x-1)*((x+mu)/(X-x))**2
    xx=1+(np.linspace(0,1,20001)[1:]**2)*(X-1);J=np.sqrt(n0)*np.sum(2*np.sqrt(X-1)/20000*((1+((np.arange(20000)+.5)/20000)**2*(X-1))**(e-1)));mx['J 1.55']=max(mx['J 1.55'],J)
    for eta in (0.0,0.5,1.0):
        for xi in (-6.,-2.,-.5,.3,1.,2.,4.,7.):
            u=np.log1p(np.exp(xi+1j*eta));b=u*u;B=abs(b);t0=1e-10;q1=q(1.0);tb=1/(8*max(1,B));Nn=max(1.,B)
            f=lambda x,y:[-y[1]/pa(x),b*q(x)*y[0],-y[3]/pa(x),b*q(x)*y[2]]
            y0=np.array([1-b*q1*t0,b*q1*t0,-np.log(t0),1+b*q1*t0*(1-np.log(t0))],complex);x2=1+m/2;xe=X-1e-4
            g=lambda z,y:[v*(np.exp(z)) for v in f(1+np.exp(z),y)]                     # z=log t
            ts=np.log(np.concatenate([np.geomspace(1e-6,tb,25),[x2-1,xe-1]]));r=solve_ivp(g,(np.log(t0),ts[-1]),y0,t_eval=ts,method='DOP853',rtol=1e-10,atol=1e-12)
            t=np.exp(ts[:25]);G,fG,K,fK=r.y
            mx['kG 0.922']=max(mx['kG 0.922'],(abs(G[:25]-1)/(B*t)).max());mx['k1 0.951']=max(mx['k1 0.951'],abs(K[:25]/G[:25]+np.log(t)).max())
            Kh=K+G*np.log(tb);fh=fK+fG*np.log(tb);mx['Khat 1.06']=max(mx['Khat 1.06'],abs(Kh[24]));mx['flux 1.225']=max(mx['flux 1.225'],abs(fh[24]))
            PW=lambda x:pa(x)*q(x);pqmin=min(pqmin,Nn*PW(1+tb));en=lambda i,F,P:np.sqrt(abs(F[i])**2+abs(P[i])**2/(Nn*PW(1+np.exp(ts[i]))));eK=en(24,Kh,fh);mx['eK 6.46']=max(mx['eK 6.46'],eK)
            rate=abs(u.imag) if B>=1 else np.sin(1.0);gr=np.exp(rate*J)
            for F,P,s in ((G,fG,1.0),(Kh,fh,eK)):
                mx['growth 1']=max(mx['growth 1'],en(25,F,P)/(gr*s),en(26,F,P)/(gr*s))
                if B>=1:
                    Mp=en(25,F,P);L=2*x2*m/((x2+mu)*(X-x2));c=P[25]/3;dc=b*x2*q(x2)*F[25]/3-L*c
                    mx['chi2 1.5']=max(mx['chi2 1.5'],abs(c)/np.sqrt(B)/Mp);mx['dchi2 7.5']=max(mx['dchi2 7.5'],abs(dc)/B/Mp)
                    cX=P[26]*(X-xe)/(xe+mu);mx['chiX 1']=max(mx['chiX 1'],abs(cX)/(12.34*1.5**.5*np.exp(.24)*gr*np.sqrt(B)*s))
print('smallest N|p|q at t_b %.4f (stated >= 0.0370)'%pqmin)
bad=pqmin<0.0370
for k,v in mx.items():
    if k=='K1 1': continue
    n,s=k.split();bad|=v>float(s)*(1+1e-6);print('%-7s largest %.4f, stated bound %s'%(n,v,s))
print('FAIL' if bad else 'PASS')
E
cd out; export OMP_NUM_THREADS=1
(timeout 100 python3 -I src/test_horizon_constants.py > runs/test_horizon_constants.log 2>&1)& (python3 -I src/table.py verify.py runs/enclosures.csv)& timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; wait; cut -c1-330 check_output.txt; cat runs/test_horizon_constants.log | tail -14

description:
Correct the stated constants, rerun, and test the hand constants directly

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:38:24

````
[1]-  Done                    ( timeout 100 python3 -I src/test_horizon_constants.py > runs/test_horizon_constants.log 2>&1 )
[2]+  Done                    ( python3 -I src/table.py verify.py runs/enclosures.csv )
exit 0
CLAIM 1: PASS  exact map to an equation linear in b: 19 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [5s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 5.46e-05 for 4<=d<=400 (step 0.2, line integral <= 1.14e+09). 21 stated constants tested in ball arithmetic  [5s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+7.65e-06. 47<=d<=400: >= 1+7.32e-05, smallest at d=47  [18s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.67e-05, 4<=d<=44: <= 1-1.86e-04  [18s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss <= 33.46 < 34.14. ratio >= 1+(2log2-1)/d-7.6 d^(-3/2)  [22s]
CLAIM 6: PASS  R_0-Delta R in [-0.0140619, -0.0113804] at d=45 and in [0.0011729, 0.0038555] at d=46. Tested: inside [-0.01407, -0.01138] and [0.00117, 0.00386]  [22s]
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46, a gap interval at d=46 that is too narrow: all refused)
   d=4 ratio in [0.74061285, 0.74125364]
   d=10 ratio in [0.95144166, 0.95162477]
   d=45 ratio in [0.99990513, 0.99992323]
   d=46 ratio in [1.00000765, 1.00002516]
ALL CLAIMS PASS 28s
smallest N|p|q at t_b 0.0472 (stated >= 0.0370)
kG      largest 0.4988, stated bound 0.922
k1      largest 0.4442, stated bound 0.951
Khat    largest 0.4445, stated bound 1.06
flux    largest 1.0691, stated bound 1.225
eK      largest 4.8088, stated bound 6.46
J       largest 1.2773, stated bound 1.55
growth  largest 0.8109, stated bound 1
chi2    largest 1.0674, stated bound 1.5
dchi2   largest 1.5760, stated bound 7.5
chiX    largest 0.0134, stated bound 1
PASS
````

## ASSISTANT  2026-12-27T00:38:37

Everything passes, and every hand constant holds with room in direct integration at complex $b$. I'm updating the text files so that each stated number is one the checker tests.

### TOOL CALL Bash  2026-12-27T00:38:57

````
command:
cd /WORK/PC-9009180/out
sed -i "s/,'K1 1')/)/; /if k=='K1 1': continue/d" src/test_horizon_constants.py
python3 - <<'E'
import json,re
def edit(fn,L):
    s=open(fn).read()
    for a,b in L:
        assert s.count(a)>=1,(fn,a[:90]); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('proof.md',[
("[-0.01418,-0.01126]","[-0.01407,-0.01138]"),("[0.00106,0.00397]","[0.00117,0.00386]"),
("The step is $h=0.22$.","The step is $h=0.2$."),
("\\le0.00119$ with $N=1.5\\cdot10^9$","\\le5.46\\cdot10^{-5}$ with $N=1.2\\cdot10^9$"),
("at $d=400$ it is at most $1.13\\cdot10^9\\le N$ (claim 2)","at $d=400$ it is at most $N=1.2\\cdot10^9$ (claim 2)"),
("minus $0.00119$ is","minus $5.46\\cdot10^{-5}$ is"),
("h\\sum\\Psi(nh)+0.00119$","h\\sum\\Psi(nh)+5.46\\cdot10^{-5}$"),
("(partial sum of lower bounds) $-0.00119$","(partial sum of lower bounds) $-5.46\\cdot10^{-5}$"),
("Nodes with $v\\le-12.1$","Nodes with $v\\le-12.2$"),("Nodes with $v\\ge-11.88$ and $u\\le16$","Nodes with $v\\ge-12$ and $u\\le16$"),
("Nodes with $16<u\\le100$: Lemma 10.","Nodes with $u>16$ and $v\\le100$: Lemma 10."),
("For $16<u\\le100$ the bounds are evaluated","For $u>16$ and $v\\le100$ the bounds are evaluated"),
("the nodes up to $u=100$ are used","the nodes up to $v=100$ are used"),
("R_0/\\Delta R\\le1-7.59\\cdot10^{-5}$","R_0/\\Delta R\\le1-7.66\\cdot10^{-5}$"),("\\ge1+6.88\\cdot10^{-6}$","\\ge1+7.64\\cdot10^{-6}$"),
("at least $1+7.2\\cdot10^{-5}$","at least $1+7.3\\cdot10^{-5}$"),
("e_K:=6.46$ (computed value 6.4513).","e_K:=6.46$. All constants of this and the next section are recomputed with outward rounding in claim 2, which tests each stated number."),
("All bounds are listed in `runs/enclosures.csv`.","All bounds are listed in `runs/enclosures.csv`. Every decimal bound in this text is rounded outward, and claims 2 to 6 test the decimals as they are stated here."),
])
s=open('proof.md').read()
a=s.index("Static scalar graviton equations that are linear");b=s.index("the exact identity (3) for the integrand")
s=s[:a]+"""The linear equation itself is known. For every $d$ the equation for $y=y_0f$ in Lemma 8 is the scalar graviton equation of the AdS soliton found by N. R. Constable and R. C. Myers (hep-th/9908175, section 3.2). With $x=r^{-d}$, $p=d-1$ and unit horizon radius,
the last term of their potential (43) is the term $\\frac{2(X-1)x}{(X-x)^2}$ here, and their mass parameter is $M^2L^4=-d^2n_0b$. For $d=6$ it is also the equation for $S_4$ in (14) of R. C. Brower, S. D. Mathur and C.-I. Tan (hep-th/0003115). Both identities are part of claim 1.
To our knowledge the following is new: the map (2) from the capacity problem, with the horizon and boundary data, to this known equation, """+s[b:]
open('proof.md','w').write(s)
edit('README.md',[
("[-0.01418,-0.01126]","[-0.01407,-0.01138]"),("[0.00106,0.00397]","[0.00117,0.00386]"),("step 0.22 has error at most 0.00119","step 0.2 has error at most $5.46\\cdot10^{-5}$"),
("1+6.88\\cdot10^{-6}","1+7.64\\cdot10^{-6}"),("1+7.2\\cdot10^{-5}","1+7.3\\cdot10^{-5}"),("1-7.59\\cdot10^{-5}","1-7.66\\cdot10^{-5}"),
("cd out\npython3 -I verify.py        # about","python3 -I verify.py        # from the folder that contains verify.py, about"),
("checks that four false statements are refused.","checks that five false statements are refused. Printed bounds are rounded outward, and the claims test the decimals stated here."),
("New here: the exact map, explicit","New here: the exact map from the capacity problem, explicit"),
("For $d=6$ the linear equation is the known scalar glueball equation $S_4$ of hep-th/0003115.","The linear equation that the map leads to is known: it is the scalar graviton equation of the AdS soliton in hep-th/9908175 (for every $d$), and for $d=6$ the equation $S_4$ of hep-th/0003115."),
])
j=json.load(open('summary.json'))
j['builds_on']="No earlier submission. It uses the comparison function and the large-d expansion from the note attached to the proposal (issue 9180)."
j['result']=j['result'].replace("[-0.01418,-0.01126]","[-0.01407,-0.01138]").replace("[0.00106,0.00397]","[0.00117,0.00386]").replace("maps the static equation exactly to an equation that is linear in $u^2$","maps the static equation exactly to a known equation that is linear in $u^2$")
j['checker_note']="One program checks all six claims in about 30 seconds on one core. It rounds outward, tests the decimals stated here, compares 781 enclosures with 50-digit values (including separate power series code at d=4), and refuses five false statements. All 45 gaps published by the proposers lie inside the certified enclosures."
j['sources'].append("N. R. Constable and R. C. Myers, Spin-two glueballs, positive energy theorems and the AdS/CFT correspondence, https://arxiv.org/abs/hep-th/9908175, section 3.2 and equation (43), the linear equation for every d")
j['notes']=[("The linear equation is known: scalar graviton equation of the AdS soliton, hep-th/9908175 equation (43) for every d, and S_4 of hep-th/0003115 for d=6. The map from the capacity problem to it and the identity for the integrand are new to our knowledge." if 'S_4' in n else n) for n in j['notes']]
j['notes']=[n.replace("and the exact reformulation behind both","and the exact map behind both") for n in j['notes']]
json.dump(j,open('summary.json','w'),indent=1,ensure_ascii=False)
E
grep -n 'Constable' sources.md summary.json | head -3; sed -n 288,300p proof.md | cut -c1-600
# published gaps against the new table, and stale numbers
python3 - ../dl/note/results.csv <<'E'
import csv,sys,math
en={int(r['d']):r for r in csv.DictReader(open('runs/enclosures.csv'))};n=ok=0
for r in csv.DictReader(open(sys.argv[1])):
    d=int(r['d'])
    if d in en:
        dr=float(r['sound']);g=float(r['gap']);lo=(float(en[d]['ratio_lower'])-1)*dr;up=en[d]['ratio_upper'];n+=1;ok+=lo<=g and (not up or g<=(float(up)-1)*dr)
print('published gaps consistent',ok,'of',n)
E
grep -nE '0\.22|0\.00119|6\.88|7\.59|0\.01418|0\.01126|0\.00106|0\.00397|1\.5\\cdot10\^9|1\.13' proof.md README.md summary.json verify.py | cut -c1-140; date -u

description:
Update proof, README and result file, then look for stale numbers
````

### TOOL RESULT  2026-12-27T00:38:57

````
summary.json:13:  "N. R. Constable and R. C. Myers, Spin-two glueballs, positive energy theorems and the AdS/CFT correspondence, https://arxiv.org/abs/hep-th/9908175, section 3.2 and equation (43), the linear equation for every d"

## 13. What is new and what is not

The closest earlier result is the note of X. Zhang and Z. Cui, "When does the static term overtake sound?" (github.com/DelicateNorman/sound-crossing, commit bea5a616). It proves $R_0/\Delta R=1+(2\log2-1)/d+O(d^{-3/2})$ without an effective constant or cutoff, and it gives an uncertified numerical table that locates the crossing. The question, the function $D_{\rm app}$, its integral (11),
the coefficient and the numerical location are theirs. The table of J. Virrueta (arXiv 2612.31489) for $d\le10$ is numerical. The linear equation itself is known. For every $d$ the equation for $y=y_0f$ in Lemma 8 is the scalar graviton equation of the AdS soliton found by N. R. Constable and R. C. Myers (hep-th/9908175, section 3.2). With $x=r^{-d}$, $p=d-1$ and unit horizon radius,
the last term of their potential (43) is the term $\frac{2(X-1)x}{(X-x)^2}$ here, and their mass parameter is $M^2L^4=-d^2n_0b$. For $d=6$ it is also the equation for $S_4$ in (14) of R. C. Brower, S. D. Mathur and C.-I. Tan (hep-th/0003115). Both identities are part of claim 1.
To our knowledge the following is new: the map (2) from the capacity problem, with the horizon and boundary data, to this known equation, the exact identity (3) for the integrand, the explicit error bounds that follow from it, the certified signs for $4\le d\le400$, and the explicit inequality for $d\ge401$. Together they decide every integer $d\ge4$.
The question for non-integer $d$ (a single crossing of the continuous function) is not treated.
published gaps consistent 48 of 48
Sun Dec 27 00:38:57 UTC 2026
````

### TOOL CALL Bash  2026-12-27T00:39:22

````
command:
cd /WORK/PC-9009180/out; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('proof.md').read()
a="With $x=r^{-d}$, $p=d-1$ and unit horizon radius,\nthe last term of their potential (43) is the term $\\frac{2(X-1)x}{(X-x)^2}$ here, and their mass parameter is $M^2L^4=-d^2n_0b$."
assert a in s
s=s.replace(a,"With $x=r^{-d}$, their dimension parameter equal to $d-1$, and unit horizon radius and length $L$,\nthe last term of their potential (43) corresponds to the term $\\frac{2(X-1)x}{(X-x)^2}$ here, and their mass parameter is $M^2=-d^2n_0b$.")
s=s.replace("Both identities are part of claim 1.","The identities for this term, for every $d$ and for $d=6$, are part of claim 1.")
open('proof.md','w').write(s)
open('../dev/gaps.py','w').write('''import sys,csv
ns={};exec(open(sys.argv[1]).read().split("if __name__=='__main__'")[0],ns);ns['QERR']=ns['claim2']()[1]
ds=list(range(4,49));lo,hi,_=ns['certify'](ds,True);ok=n=0
for r in csv.DictReader(open(sys.argv[2])):
    d=int(r['d'])
    if d in ds: n+=1;q=float(r['sound']);ok+=(lo[d-4]-1)*q<=float(r['gap'])<=(hi[d-4]-1)*q
print('two-sided, published gaps inside',ok,'of',n)
''')
E
python3 -I ../dev/gaps.py verify.py ../dl/note/results.csv & 
for t in test_sector_bounds test_trial_function test_tail_and_corner test_horizon_constants; do (timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?")& done
timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?"; wait; rm -rf src/__pycache__
tail -1 check_output.txt; tail -1 runs/test_horizon_constants.log; tail -1 runs/test_tail_and_corner.log
cat >> log.md <<'E'
- 2026-12-27 00:35 UTC. A review report on the first version found one wrong statement. The enclosure of R_0 - Delta R at d = 46 was printed as [0.00106, 0.00397], but the checker certified only [0.00105566, 0.00397098]. Both ends had been rounded inward. No sign is affected.
- 2026-12-27 00:36 UTC. Opened hep-th/9908175 and hep-th/9908196. The first contains the linear equation used here for every d (its equation (43)), not only d = 6. The novelty statement was narrowed to the map from the capacity problem and the identity for the integrand, and the general identity was added to claim 1.
- 2026-12-27 00:37 UTC. Checker changed. Printed bounds are rounded outward exactly. Claims 2 to 6 test the decimals stated in the text. The constants of Sections 2 to 5 are computed in ball arithmetic. The step of the trapezoidal rule is 0.2 instead of 0.22.
- 2026-12-27 00:37 UTC. First run of the new version failed in claim 2: with all constants replaced by their stated rounded values the line integral is 1.14e9, not at most 1.13e9 as the text had said. The text and the checker now use 1.2e9, which gives an error of at most 5.46e-5.
- 2026-12-27 00:38 UTC. All claims pass. New enclosures of R_0 - Delta R: [-0.01407, -0.01138] at d = 45 and [0.00117, 0.00386] at d = 46. New floating point test of every constant of Sections 3 and 4 by direct integration at complex momentum: no violation.
E
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final run of the checker and of all tests passes. The 45 published gaps for d = 4 to 48 were compared again with two-sided enclosures. README, proof, sources and result file updated." >> log.md
cat >> sources.md <<'E'

Opened for the revision.

- N. R. Constable, R. C. Myers, Spin-two glueballs, positive energy theorems and the AdS/CFT correspondence, https://arxiv.org/abs/hep-th/9908175. Read the abstract, section 3.2 and equation (4). Took equation (43), the scalar graviton
  equation of the AdS soliton in any dimension. It is the linear equation of Lemma 8 here.
- R. C. Brower, S. D. Mathur, C.-I. Tan, Discrete spectrum of the graviton in the AdS5 black hole background, https://arxiv.org/abs/hep-th/9908196. Read the abstract and searched the equations. It treats d = 4 only, in another gauge. Nothing was used from it.
E
grep -c ';' proof.md README.md log.md sources.md summary.json; grep -rnEi 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/lvm' . | head -3
python3 -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),len(r['sources']),r['result'][520:900])"
T=/TOOLS; python3 -I $T/list_issues.py PC-9009180 | tail -1; python3 -I $T/list_issues.py PC-9009180 --comments 9180 | tail -1
echo "
## Revision 00:35-00:40 UTC: all six reviewer items fixed. Step 0.2, N=1.2e9, QERR 5.46e-5, gaps [-.01407,-.01138], [.00117,.00386]. y-equation known for all d (hep-th/9908175 eq 43)." >> ../notes.md; date -u

description:
Final parallel run of checker and tests, update log and sources, recheck issues

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:39:50

````
test_trial_function exit 0
test_tail_and_corner exit 0
test_sector_bounds exit 0
two-sided, published gaps inside 45 of 45
test_horizon_constants exit 0
[1]   Done                    python3 -I ../dev/gaps.py verify.py ../dl/note/results.csv
[2]   Done                    ( timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[3]   Done                    ( timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[4]-  Done                    ( timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[5]+  Done                    ( timeout 100 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
verify exit 0
ALL CLAIMS PASS 27s
PASS
D>=D_low violations 0 min ratio 1.000000 min D-D_app for d>=401, b<=1: -10.69 (bound -17)
proof.md:0
README.md:0
log.md:0
sources.md:0
summary.json:0
[setup value] full solution 98 4 in $[-0.01407,-0.01138]$ for $d=45$ and in $[0.00117,0.00386]$ for $d=46$. For every $d\ge401$ an explicit trial function gives $R_0/\Delta R\ge1+(2\log2-1)/d-7.6d^{-3/2}>1$. The expansion with this coefficient, without an explicit constant or cutoff, was proved before by the proposers of the problem.
0 issue(s) name PC-9009180
0 issue(s) name PC-9009180
Sun Dec 27 00:39:50 UTC 2026
````

## ASSISTANT  2026-12-27T00:39:52

Done.

## USER  2026-12-27T00:53:21

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T00:53:24

````
command:
cd /WORK/PC-9009180; date -u; ls -la --time-style='+%F %H:%M' notes_review.md setup_record.json out [setup file] dl ref 2>/dev/null; wc notes_review.md; head -c 15000 notes_review.md

description:
Read the new reviewer report
````

### TOOL RESULT  2026-12-27T00:53:25

````
Sun Dec 27 00:53:25 UTC 2026
-rw-rw-r-- 1 user user  8033 2026-12-27 00:53 notes_review.md

dl:
total 16
drwxrwxr-x 4 user user 4096 2026-12-26 18:33 .
drwxrwxr-x 8 user user 4096 2026-12-27 00:53 ..
drwxrwxr-x 2 user user 4096 2026-12-26 18:21 note
drwxrwxr-x 2 user user 4096 2026-12-26 18:35 prior1

out:
total 116
drwxrwxr-x 4 user user  4096 2026-12-27 00:17 .
drwxrwxr-x 8 user user  4096 2026-12-27 00:53 ..
-rw-rw-r-- 1 user user  3144 2026-12-27 00:38 README.md
-rw-rw-r-- 1 user user  1306 2026-12-27 00:39 check_output.txt
-rw-rw-r-- 1 user user  5426 2026-12-27 00:39 log.md
-rw-rw-r-- 1 user user 39137 2026-12-27 00:39 proof.md
-rw-rw-r-- 1 user user  3566 2026-12-27 00:38 summary.json
drwxrwxr-x 2 user user  4096 2026-12-27 00:37 runs
-rw-rw-r-- 1 user user  3592 2026-12-27 00:39 sources.md
drwxrwxr-x 2 user user  4096 2026-12-27 00:39 src
-rw-rw-r-- 1 user user 35198 2026-12-27 00:37 verify.py
  58 1502 8033 notes_review.md
[setup line removed]
Closest earlier result: X. Zhang and Z. Cui, "When does the static term overtake sound?" (github.com/DelicateNorman/sound-crossing, one commit, fetched 2026-12-27): R_0/Delta R = 1 + (2 log 2 - 1)/d + O(d^-3/2) with no effective cutoff, plus an uncertified table for d = 4 to 48. Its README calls the crossing at 46 "a numerical prediction".
[setup line removed]

# Review report, PC-9009180

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| R_0 < Delta R for every integer 4 <= d <= 45 | settled | Theorem (a), checker claim 4. Upper bound with the large-momentum tail included. Closest case d = 45, ratio <= 1 - 7.66e-5. |
| R_0 > Delta R for every integer d >= 46 ("stay larger forever") | settled | Theorem (b). Claim 3 for 46 <= d <= 400 (d = 46: ratio >= 1 + 7.64e-6). Claim 5 for all d >= 401 by an explicit inequality. |
| No reversed or equal comparison | settled | All inequalities are strict with certified margins. |
| Model and conventions | not narrowed | Same dimensionless equation, same U and G, both squares, same Delta R, integer d >= 4, d = 3 excluded as the problem says. No added hypothesis. No "for large d" in place of "for all d". |

The claim "full solution" is right. The one thing left out (real, non-integer d) is not part of the question and the text says so.

## What I checked and how

All code is my own, in `ref/`. Logs are in `runs/`.

1. Statement. I wrote a solver of the original equation ((1-x) w^2 Z')' = F' Z from the problem text (`ref/mysolve.py`). It takes the bounded solution from x near 0, continues it above x = 1 (this gives a multiple of U + i pi G) and normalises by the flux. It does not use the map of Lemma 1. Changing the path radius, the start point and the tolerance moves D by at most 1e-10 relative for d <= 400.
2. Key numbers recomputed (trapezoid rule in v, step 0.2, nodes v = -20 to 40, inverse-cube tail from D u^3 at u = 40):
   - d = 4: R_0 = 2.3883503. d = 10: R_0 = 13.8443126. Table 1 of arXiv 2612.31489 has 2.3883504 and 13.844313.
   - d = 45: ratio 0.999912889, gap -0.012913. Certified enclosure [0.99990513, 0.99992323]. Inside.
   - d = 46: ratio 1.000015154, gap +0.002323. Certified enclosure [1.00000765, 1.00002516]. Inside.
   - d = 47: ratio 1.000109852 (claimed >= 1 + 7.3e-5). d = 400: ratio 1.000666.
3. Lemma 1 and Section 8 (map and point enclosures). At 510 points (10 dimensions from 4 to 400, u from 2e-6 to 16) the checker's ball for D contains my value from the original equation. 0 outside. So the map, the horizon normalisation and the enclosures agree with the problem as stated.
4. Lemma 5 (trapezoid error <= 5.46e-5). At d = 46 the sums with step 0.2 and 0.1 differ by 1.45e-5, and 1.44e-5 of that is the different end of the two node sets. The true error is be
[... 5150 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:53:59

````
command:
cd /WORK/PC-9009180; cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py | cmp - out/verify.py && echo same
cp dev/main.py dev/main_v2.py;cp dev/core.py dev/core_v2.py;cp dev/tail.py dev/tail_v2.py;cp dev/corner.py dev/corner_v2.py
grep -nE 'g0|g1' dev/core.py dev/tail.py | cut -c1-230; grep -nE '10\.7|2\.85|10\.6|2\.82|10\.592|2\.819|45 (gaps|published)|All 45' out/*.md out/summary.json out/verify.py | cut -c1-210
python3 - <<'E'
import csv
print([ (int(r['d']),round(float(r['gap']),7)) for r in csv.DictReader(open('dl/note/results.csv')) if int(r['d'])<=48][-4:])
E
grep -nE 'loA|hiA|lo3|P\.X|arange\(4' dev/main.py | cut -c1-200

description:
Locate the lines to change
````

### TOOL RESULT  2026-12-27T00:53:59

````
same
dev/core.py:113:        g0,g1=geom(H/r*(1+1e-14),N+2)
dev/core.py:115:        yH=B(yH.c,yH.e+C*g0); dH=B(dH.c,dH.e+C*g1/r*(1+1e-14))
dev/core.py:147:        h=abs(s.c)+s.e; g0,g1=geom(h/r*(1+1e-14),N+1)
dev/core.py:149:        x1=B(x1.c,x1.e+C1*g0);d1=B(d1.c,d1.e+C1*g1/r*(1+1e-14));xa=B(xa.c,xa.e+C2*g0);da=B(da.c,da.e+C2*g1/r*(1+1e-14))
dev/tail.py:4:def tail_D(P,idx,delta,sig0,N=80,dcell=False):
dev/tail.py:6:       delta: ball array. sig0: array. returns (lo,hi) of D"""
dev/tail.py:17:    r=2.2*np.maximum(sig0,9.0); dr=delta.mag()*r*(1+1e-12)
dev/tail.py:27:        h=abs(s);g0,g1=geom(h/r*(1+1e-14),N+1);sb=ball(s)
dev/tail.py:29:        x1=B(x1.c,x1.e+C1*g0);d1=B(d1.c,d1.e+C1*g1/r*(1+1e-14));xa=B(xa.c,xa.e+C2*g0);da=B(da.c,da.e+C2*g1/r*(1+1e-14))
dev/tail.py:39:    x1,d1,xl,dl=ev(sig0); xu=xl+tau*x1; du=dl+tau*d1
dev/tail.py:40:    y=delta*ball(sig0); q=quo(y); s0b=ball(sig0)
dev/tail.py:42:    # Q = delta E/khat, khat=1-e^{-y}: delta/khat = e^y/(sig0*q)
out/log.md:17:- 2026-12-27 00:10 UTC. Attack on the lemmas with floating point tests: complex strip bounds, bounds for tau, trial function, large-momentum bracket, corner bound. No violation. All 45 published g
out/log.md:26:- 2026-12-27 00:39 UTC. Final run of the checker and of all tests passes. The 45 published gaps for d = 4 to 48 were compared again with two-sided enclosures. README, proof, sources and result fil
out/proof.md:85:**Lemma 3.** Let $b=B>0$ be real. Then $-\log B-2.85\le\tau(B)\le-\log B+10.7$ for $B\ge1$, and $\tau(B)\le14.63/B$ for $B\le1$.
out/proof.md:93:$[\frac12,1]$, which is $\frac83\cdot2I$ with $I=\int_{1/2}^1(2-x)^2x^{-1/2}dx\le0.9486$. So $\int\frac{\sigma_0'^2}{Bq}\le\frac1{Bt_1}\cdot\frac83\cdot2I=\frac{32}3I$. In total $\tau\le-\log B-
out/proof.md:96:$x+\mu\le X-x$ and $x^{-\lambda-1}\le x^{-2}$. And $\int_0^{t_1}(\log\frac{t_1}t+\frac43)^2dt=t_1(2+\frac83+\frac{16}9)$. So $\tau\ge-\log B-\log4-\frac89\cdot\frac14\cdot\frac{58}9\ge-\log B-2.
out/proof.md:122:*Proof of (a).* Use (7) with $R=4B$: $|R-b|/(R-B)\le\frac53$. By Lemma 3 $|\tau(b)+\log8B|\le\Sigma\frac53(c_++c_-+\log4)+c_++\log2$ with $c_+=10.592$ and $c_-=2.819$. So with $\mathcal N=B$ th
out/proof.md:195:(a) follows from (3) and Lemma 6. (b): by Lemma 2 $\tau\le\frac4\mu$, so $K+\tau G\le2-\log m+\frac4\mu$. By Lemmas 2 and 3 $\tau(b)\ge\tau(1)\ge-2.85$, so $K+\tau G\ge-2.85>-\frac4\mu$. $\squa
out/summary.json:8: "checker_note": "One program checks all six claims in about 30 seconds on one core. It rounds outward, tests the decimals stated here, compares 781 enclosures with 50-digit values (including 
out/verify.py:428:    ok+=[le(I,'0.9486'),le(cp,'10.592'),le(cm,'2.819'),le(cs1,'11.32'),le(4-l2,'3.31'),le(cs,'14.63')];cp=b('10.592');cm=b('2.819');cs=b('14.63')
[(45, -0.0129117), (46, 0.0023238), (47, 0.0173961), (48, 0.03231)]
200:    lo3=np.concatenate([certify(list(range(46,91)),False)[0],certify(list(range(91,401)),False,umax=6.3)[0]])
201:    loA,hiA,P=certify(list(range(4,47)),True)
202:    l46=np.concatenate([[max(lo3[0],loA[-1])],lo3[1:]])
205:    out(4,le(hiA[:-2],1-Fraction(UP44)) and le(hiA[-2],1-Fraction(UP45)),'R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-%s, 4<=d<=44: <= 1-%s'%(sci(1-hiA[-2],2,False),sci(1-hiA[:-2].max(),2,False)))
210:    X=P.X;vE=bexp((P.eps-1)*P.sX)/sqrtb(P.lam);dv=ball(np.arange(4,47)-1.0);DR=vE*dv*sqrtb(dv);gl=(DR*(ball(loA)-1)).lo();gh=(DR*(ball(hiA)-1)).hi()
214:    bad1=certify([45],False)[0][0]>1; bad2=certify([47],False,pi_factor=0.9)[0][0]>1; bad3=corner_check(C=5.0)[0]; bad4=np.any(hiA[-1]<1); bad5=inside(GAP45,('0.0022','0.0024'))
217:    for i in (0,6,41,42): print('   d=%d ratio in [%s, %s]'%(i+4,dec(loA[i],8,False),dec(hiA[i],8,True)))
````

### TOOL CALL Bash  2026-12-27T00:54:02

````
command:
UA='Mozilla/5.0 (compatible; generic-research-client)'; curl -s -m 30 -A "$UA" "https://api.github.com/repos/DelicateNorman/sound-crossing/commits?per_page=5" | python3 -I -c "
import sys,json
for c in json.load(sys.stdin): print(c['sha'][:8],c['commit']['author']['date'],c['commit']['message'][:80])"; curl -s -m 30 -A "$UA" "https://api.github.com/users/DelicateNorman/repos?sort=pushed&per_page=6" | python3 -I -c "
import sys,json
for c in json.load(sys.stdin): print(c['name'],c['pushed_at'],(c['description'] or '')[:90])"; T=/TOOLS; python3 -I $T/list_issues.py PC-9009180 | tail -1; python3 -I $T/list_issues.py PC-9009180 --comments 9180 | tail -1;python3 -I $T/list_citing.py 2612.31489 --grep static,sound 2>&1 | head -2

description:
Recheck the proposers' repository and the public issues
````

### TOOL RESULT  2026-12-27T00:54:06

````
bea5a616 2026-12-26T14:32:39Z Compare static and sound terms in holographic capacity growth
reactor-trough 2026-12-27T00:50:13Z 
contact-memory 2026-12-27T00:34:58Z 
pc-5526 2026-12-27T00:28:56Z 
liouville-tank 2026-12-27T00:21:07Z 
radial-fingers 2026-12-27T00:09:28Z 
ion-cover 2026-12-26T23:53:11Z 
0 issue(s) name PC-9009180
0 issue(s) name PC-9009180
== public issues that name 2612.31489: 0
== papers that cite 2612.31489: 0, 0 with static/sound
````

## ASSISTANT  2026-12-27T00:54:12

The proposers' repository still has its single commit and nobody has posted. Making the changes now.

### TOOL CALL Bash  2026-12-27T00:54:58

````
command:
cd /WORK/PC-9009180
python3 - <<'E'
import csv
def edit(fn,L):
    s=open(fn).read()
    for a,b in L:
        assert s.count(a)==1,(fn,s.count(a),a[:90]); s=s.replace(a,b)
    open(fn,'w').write(s)
# 1. direction of the slack factor
edit('dev/corner.py',[("    low=np.where(low<0,low/a**2,low/b**2)*(1+1e-10)\n","    low=np.where(low<0,low/a**2*(1+1e-10),low/b**2*(1-1e-10))      # both signs are moved down\n")])
# 2. all additions of a series tail go through one outward rounded function
edit('dev/core.py',[("def conv(a,b,n):","def grow(b,x):\n    \"\"\"add the bound x >= 0 of a series tail to the radius\"\"\"\n    return B(b.c,(b.e+x)*UP+TINY)\ndef conv(a,b,n):"),
 ("yH=B(yH.c,yH.e+C*g0); dH=B(dH.c,dH.e+C*g1/r*(1+1e-14))","yH=grow(yH,C*g0); dH=grow(dH,C*g1/r*(1+1e-14))"),
 ("x1=B(x1.c,x1.e+C1*g0);d1=B(d1.c,d1.e+C1*g1/r*(1+1e-14));xa=B(xa.c,xa.e+C2*g0);da=B(da.c,da.e+C2*g1/r*(1+1e-14))","x1=grow(x1,C1*g0);d1=grow(d1,C1*g1/r*(1+1e-14));xa=grow(xa,C2*g0);da=grow(da,C2*g1/r*(1+1e-14))")])
edit('dev/tail.py',[("x1=B(x1.c,x1.e+C1*g0);d1=B(d1.c,d1.e+C1*g1/r*(1+1e-14));xa=B(xa.c,xa.e+C2*g0);da=B(da.c,da.e+C2*g1/r*(1+1e-14))","x1=grow(x1,C1*g0);d1=grow(d1,C1*g1/r*(1+1e-14));xa=grow(xa,C2*g0);da=grow(da,C2*g1/r*(1+1e-14))")])
gaps=[round(float(r['gap']),7) for r in csv.DictReader(open('dl/note/results.csv')) if 4<=int(r['d'])<=48];assert len(gaps)==45
lit=',\n  '.join(','.join('%.7f'%g for g in gaps[i:i+9]) for i in range(0,45,9))
edit('dev/main.py',[
("def selftest():",'''def D_complex(d,u):
    """D at complex u from the original equation of the problem. The bounded solution is continued above and below x=1.
    This gives multiples of U+i pi G and U-i pi G. The Wronskian of the two fixes the factor. Lemma 1 is not used"""
    from scipy.integrate import solve_ivp
    e=1/d;lam=1-2*e;c=(1-e)/(2*lam);b=u*u;X=1+1/lam;kw=dict(method='DOP853',rtol=1e-11)
    def rhs(x,Y): W=1/(1+b*x**(-lam));return np.array([Y[1]/((1-x)*W*W),lam*W*(1-W)*(c-W)/x*Y[0]])
    w0=1/(1+b*np.exp(34.0*lam));Y=solve_ivp(lambda s,Y:rhs(np.exp(s),Y)*np.exp(s),(-34.0,math.log(0.5)),np.array([1.0+0j,c*w0-w0**2/2]),atol=1e-200,**kw).y[:,-1];Y=Y/abs(Y[0]);r=[]
    for sg in (1,-1):
        p=lambda a:1+0.5*np.exp(1j*sg*(math.pi-a));V=solve_ivp(lambda a,Y:rhs(p(a),Y)*(-1j*sg)*(p(a)-1),(0,math.pi),Y,atol=1e-14,**kw).y[:,-1]
        Z,q=solve_ivp(lambda x,Y:rhs(x+0j,Y),(1.5,X),V,atol=1e-14,**kw).y[:,-1];W=1/(1+b*X**(-lam));r.append((Z,q,Z-X*q/((1-X)*W*W)/(1-e)))
    (Z1,q1,L1),(Z2,q2,L2)=r;return W**4*L1*L2*math.pi*2j/(Z2*q1-Z1*q2)
def lemma4_test():
    """floating point test of Lemma 4 at complex b on lines Im v=1/2 and 1. Returns the largest |D|/bound for B>=1 and B<=1 and the error at real b"""
    m1=m2=0.0;P=Par.dims([4,46]);dv=0.0
    for d in (4,10,46,400):
        for eta in (0.5,1.0):
            for xi in (-4.0,-2.0,-0.7,0.3,1.0,2.5,4.0):
                u=np.log1p(np.exp(xi+1j*eta));Bb=abs(u)**2;D=abs(D_complex(d,u));t=min(2.0*(d-2),14.63/Bb)
                if Bb>=1: m1=max(m1,D*Bb/5.9e8)
                else: m2=max(m2,D/(2*124.8**2+2*11.37**2*t*t))
    D,_,_=Dball(P,ext_tables(P,GRID,34),frob_tables(P,60),np.array([0,1]),ball(np.array([0.49,0.49])),60,34,GRID[-1])
    for i,d in enumerate((4,46)): dv=max(dv,abs(D_complex(d,0.7+0j)/D.c[i]-1))
    return m1,m2,dv
def selftest():'''),
("print('SELF TEST: %s","m1,m2,dv=lemma4_test();ok4=m1<1 and m2<1 and dv<1e-7;res['lemma4']=ok4\n    print('LEMMA 4 TEST: %s  original equation at 56 complex b: |D|/bound <= %s for |b|>=1 and <= %s for |b|<=1  [%.0fs]'%('PASS' if ok4 else 'FAIL',sci(m1,1,True),sci(m2,1,True),time.time()-t0),flush=True)\n    print('SELF TEST: %s"),
("    loA,hiA,P=certify(list(range(4,47)),True)\n","    lo48,hi48,P=certify(list(range(4,49)),True);loA=lo48[:43];hiA=hi48[:43]\n"),
("dv=ball(np.arange(4,47)-1.0);DR=vE*dv*sqrtb(dv);gl=(DR*(ball(loA)-1)).lo();gh=(DR*(ball(hiA)-1)).hi()\n","dv=ball(np.arange(4,49)-1.0);DR=vE*dv*sqrtb(dv);gl=(DR*(ball(lo48)-1)).lo();gh=(DR*(ball(hi48)-1)).hi()\n    nin=int(np.sum((gl<=np.array(PUBLISHED))&(np.array(PUBLISHED)<=gh)));gl=gl[:43];gh=gh[:43]\n"),
("    # negative controls: false","    print('CROSS CHECK: %s  %d of 45 published uncertified values of R_0-Delta R (d=4..48) lie inside the certified enclosures'%('PASS' if nin==45 else 'FAIL',nin));res['published']=nin==45\n    # negative controls: false"),
("def main():\n","# R_0-Delta R for d=4..48 from the table of Zhang and Cui (results.csv, commit bea5a616), rounded to 7 digits. Used only for the cross check\nPUBLISHED=["+lit+"]\ndef main():\n"),
])
E
cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py
sed -i "s/a=list(range(4,47));/a=list(range(4,49));/; s/list(zip(b,l2))\[1:\]/list(zip(b,l2))[3:]/; s/for d = 4..46 and the certified lower bounds for d = 47..400/for d = 4..48 and the certified lower bounds for d = 49..400/" out/src/table.py
cat > out/src/test_sector_bounds.py <<'E'
# Floating point tests of Lemmas 2, 3, 4 and 7 on a grid of complex and real b. Run from the folder of verify.py: python3 -I src/test_sector_bounds.py src
# K, G and tau are those of the linear equation. float_solver.py solves the original equation, fc converts its values at X.
import sys;sys.path.insert(0,sys.argv[1]);import numpy as np,float_solver as fl
bad=False
def check(name,v,lim):
    global bad
    ok=v<=lim*(1+1e-6);bad|=not ok;print('   %-58s %.4g  (limit %.4g) %s'%(name,v,lim,'ok' if ok else 'VIOLATED'))
def solve(d,b):
    mu=2/(d-2);D,tau,G,K,_=fl.D(1/d,b,NF=110,N=45,full=True,s0=-24);fc=(1+b)/(1+b*(2+mu)**(-1/(1+mu)))**2;return D,tau,fc*G,fc*K
for d in (4,5,10,46,400):
    mu=2/(d-2);print('d =',d)
    v=np.concatenate([np.arange(-12,14,0.05)+1j*eta for eta in (0.25,0.5,0.75,1.0)]);u=np.log1p(np.exp(v));k=abs(u)<14;v=v[k];u=u[k];b=u*u;B=abs(b);D,tau,G,K=solve(d,b);big=B>=1
    check('Lemma 4(a): max |D| B/D_2, complex b',(abs(D)*B)[big].max()/5.9e8,1)
    check('Lemma 4(b): max |D|/(2A_0^2+2k^2 tau+^2), complex b',(abs(D)/(2*124.8**2+2*11.37**2*np.minimum(4/mu,14.63/B)**2))[~big].max(),1)
    check('Section 3: max |G(X)| exp(-1.55|Im u|), |b|>=1',(abs(G)/np.exp(1.55*abs(u.imag)))[big].max(),1)
    R=np.where(big,4*B,4.0);k=R<190;tB=solve(d,B[k]+0j)[1].real;tR=solve(d,R[k]+0j)[1].real
    check('Lemma 2: max of left side/right side of (7)',(abs(tau[k]-tR)*np.cos(np.angle(b[k])/2)*(R-B)[k]/(abs(R-b)[k]*(tB-tR))).max(),1)
    B=np.logspace(-6,2.2,80);D,tau,G,K=solve(d,B+0j);tau=tau.real;G=G.real;K=K.real;h=tau+np.log(B)
    check('Lemma 3: max tau+log B, B>=1',h[B>=1].max(),10.592);check('Lemma 3: max -(tau+log B), B>=1',-h[B>=1].min(),2.819);check('Lemma 3: max tau B, B<=1',(tau*B)[B<=1].max(),14.63)
    check('Lemma 2: max tau mu/4',(tau*mu/4).max(),1);k=B<=1
    check('Lemma 7: max D/D_0, b<=1',D.real[k].max()/((4/mu+2-np.log(1+mu))**2+np.pi**2),1);check('Lemma 7: max |G(X)|, b<=1',abs(G[k]).max(),1);check('Lemma 7: max K(X)/(2-log m), b<=1',K[k].max()/(2-np.log(1+mu)),1);check('Lemma 7: max -K(X), b<=1',-K[k].min(),0)
print('FAIL' if bad else 'PASS')
E
cat > out/src/test_large_d.py <<'E'
# 40 digit test of Lemmas 6, 7 and 11 at very large d, where double precision is too noisy. Independent code (mpmath, scalar).
# Run from the folder of verify.py: python3 -I src/test_large_d.py
import mpmath as mp
mp.mp.dps=40;l=mp.log;pi=mp.pi
def conv(a,b,n): return mp.fdot((a[k],b[n-k]) for k in range(n+1))
def D_exact(d,b):
    e=mp.mpf(1)/d;lam=1-2*e;mu=2*e/lam;m=1+mu;X=2+mu;n0=(1-e)/2;s=mp.mpf(-64);Y=mp.mpf(1);N=70
    while s<-1.3:                                             # y''=q y'+q (n0 b x^(2e)-2(X-1)a^2) y, start error decays like exp(-64)
        H=min(-s*mp.mpf('0.33'),-mp.mpf('1.25')-s);x=mp.exp(s);q=[1/(1-x)];a=[x/(X-x)];p=[mp.exp(2*e*s)]
        for n in range(N): q.append((conv(q,q,n)-q[n])/(n+1));a.append((conv(a,a,n)+a[n])/(n+1));p.append(p[n]*2*e/(n+1))
        r=[n0*b*p[n]-2*(X-1)*conv(a,a,n) for n in range(N)];T=[conv(q,r,n) for n in range(N)];y=[mp.mpf(1),Y];dy=[Y]
        for n in range(N): z=(conv(q,dy,n)+conv(T,y,n))/(n+1);dy.append(z);y.append(z/(n+2))
        Y=mp.polyval(dy[::-1],H)/mp.polyval(y[::-1],H);s+=H
    x=mp.exp(s);v=n0*b*mp.exp(-lam*s)/((1/x-1)*(Y-2*x*m/((x+mu)*(X-x))))-2*x*m/((x+mu)*(X-x));M=95
    a=[1/m]
    for n in range(M): a.append((a[n]-conv(a,a,n))/(n+1))
    f=[mp.mpf(1)/mp.factorial(k+1) for k in range(M+1)];i=[mp.mpf(1)]
    for n in range(1,M): i.append(-mp.fdot((f[k],i[n-k]) for k in range(1,n+1)))
    p=[(2*e)**k/mp.factorial(k) for k in range(M)];K=[n0*b*conv(i,p,n)+2*n*a[n] for n in range(M)];c=[mp.mpf(0),mp.mpf(1)];A=[mp.mpf(1),mp.mpf(0)]
    for n in range(1,M): c.append(-(lam*n*c[n]+conv(K,c,n))/(n*(n+1)));A.append(-(lam*n*A[n]+conv(K,A,n)-n0*b*((2*n+1)*c[n+1]+lam*c[n]))/(n*(n+1)))
    def ev(s):
        P=lambda t:mp.polyval(t[::-1],s);dc=[n*c[n] for n in range(1,M+1)];dA=[n*A[n] for n in range(1,M+1)];L=l(abs(s));return P(c),P(dc),P(A)-n0*b*L*P(c),P(dA)-n0*b*(L*P(dc)+P(c)/s)
    f1,d1,g1,h1=ev(s);t=(h1-v*g1)/(v*f1-d1);f1,d1,g1,h1=ev(l(X));q=lam*X**(1+lam)/(2*n0*b);return q*q*((g1+t*f1)**2+(pi*n0*b*f1)**2)
def D_low(d,b):
    e=mp.mpf(1)/d;mu=2*e/(1-2*e);m=1+mu;X=2+mu;n0=(1-e)/2;w=b/2;LX=l(X/m);L2=LX/X;L3=(1/m-LX)/(2*X);Li=pi**2/12-l(2)**2/2;Ms=mp.mpf('0.5823');L1=Li-mp.mpf('1.3863')*mu/(2*X)-m*L2;g=2*e+2*w
    S=m*m*(w*w*(LX-1/X-2*w*L1+2*Ms*w*w)+mu*(1/(2*m*m*X)-2*w*L3+mp.mpf('0.111')*w*w)+b*n0*(1/(m*X)-g*L2+g*g*Ms/2))
    N=1-w*(1-m*LX)+m*w*w*(LX-Li)-mp.mpf('0.0901')/2*m*w**3-mu*(1+w)/X+m*mu*(1+w)*(w*L2-Ms/2*w*w)-b*n0*m*(LX/m+mp.mpf('0.9635')*mu)
    T=4/X-b*n0*(pi**2/6+4*mp.zeta(3)*mu+pi**2/3*mu**2)+N*N/S;r=n0*m*X**(2*e);G=1-b*r*(1-l(2));K=2-l(m)-b*r*(4-2*l(2)-pi**2/6);assert min(N,T,G,K)>0;return (K+T*G)**2+(pi*G)**2
ex=D_exact(mp.mpf(46),mp.mpf(1));print('d=46, u=1: D = %s'%mp.nstr(ex,14));bad=False;w1=w2=mp.mpf(100);n=0
for d in (401,5000,20000,10**5,10**6):
    d=mp.mpf(d);e=1/d
    for b in [mp.mpf(c)/d for c in ('0.05','1','8','60')]+[mp.mpf('0.000025'),mp.mpf('0.01'),mp.mpf('0.2'),mp.mpf(1)]:
        D=D_exact(d,b);h=e/2+b/4;app=(1+2*e+b*l(2)-2*e*e/h)/h**2;x1=D-D_low(d,b);x2=D-app;w1=min(w1,x1);w2=min(w2,x2);n+=1;bad|=bool(x1<0 or x2<-17)
print('%d points, d from 401 to 10^6: min(D-D_low) = %s (must be >= 0), min(D-D_app) = %s (must be >= -17)'%(n,mp.nstr(w1,5),mp.nstr(w2,6)))
print('FAIL' if bad else 'PASS')
E
cd out; export OMP_NUM_THREADS=1
for t in test_sector_bounds test_trial_function test_tail_and_corner test_horizon_constants test_large_d; do (timeout 110 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?")& done
(python3 -I src/table.py verify.py runs/enclosures.csv; echo table $?)&
timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?"; wait; rm -rf src/__pycache__
cut -c1-260 check_output.txt; tail -4 runs/test_large_d.log; grep -c ok runs/test_sector_bounds.log; grep VIOL runs/test_sector_bounds.log; tail -1 runs/test_sector_bounds.log; tail -1 runs/test_horizon_constants.log; tail -1 runs/test_tail_and_corner.log; sed -n '44,48p' runs/enclosures.csv

description:
Apply all code fixes, add tests, run everything in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:55:27

````
test_trial_function exit 0
test_tail_and_corner exit 0
test_large_d exit 0
test_sector_bounds exit 0
test_horizon_constants exit 0
table 0
[1]   Done                    ( timeout 110 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[2]   Done                    ( timeout 110 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[3]   Done                    ( timeout 110 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[4]   Done                    ( timeout 110 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[5]-  Done                    ( timeout 110 python3 -I src/$t.py src > runs/$t.log 2>&1; echo "$t exit $?" )
[6]+  Done                    ( python3 -I src/table.py verify.py runs/enclosures.csv; echo table $? )
verify exit 1
CLAIM 1: PASS  exact map to an equation linear in b: 19 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
LEMMA 4 TEST: FAIL  original equation at 56 complex b: |D|/bound <= 2.7e-08 for |b|>=1 and <= 4.4e-03 for |b|<=1  [6s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [6s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 5.46e-05 for 4<=d<=400 (step 0.2, line integral <= 1.14e+09). 21 stated constants tested in ball arithmetic  [6s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+7.65e-06. 47<=d<=400: >= 1+7.32e-05, smallest at d=47  [20s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.67e-05, 4<=d<=44: <= 1-1.86e-04  [20s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss <= 33.46 < 34.14. ratio >= 1+(2log2-1)/d-7.6 d^(-3/2)  [24s]
CLAIM 6: PASS  R_0-Delta R in [-0.0140619, -0.0113804] at d=45 and in [0.0011729, 0.0038555] at d=46. Tested: inside [-0.01407, -0.01138] and [0.00117, 0.00386]  [24s]
CROSS CHECK: PASS  45 of 45 published uncertified values of R_0-Delta R (d=4..48) lie inside the certified enclosures
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46, a gap interval at d=46 that is too narrow: all refused)
   d=4 ratio in [0.74061285, 0.74125364]
   d=10 ratio in [0.95144166, 0.95162477]
   d=45 ratio in [0.99990513, 0.99992323]
   d=46 ratio in [1.00000765, 1.00002516]
NOT ALL CLAIMS PASS 29s
d=46, u=1: D = 22.465989314828
40 points, d from 401 to 10^6: min(D-D_low) = 0.049326 (must be >= 0), min(D-D_app) = -10.3186 (must be >= -17)
PASS
60
PASS
PASS
D>=D_low violations 0 min ratio 1.000000 min D-D_app for d>=401, b<=1: -10.69 (bound -17)
46,1.000007652,1.000025156
47,1.000102589,1.000119534
48,1.000190583,1.000207002
49,1.000243580,
50,1.000319698,
````

### TOOL CALL Bash  2026-12-27T00:55:34

````
command:
cd /WORK/PC-9009180/out; cat > ../dev/a7.py <<'E'
import sys;exec(open(sys.argv[1]).read().split("if __name__=='__main__'")[0])
P=Par.dims([4,46]);D,_,_=Dball(P,ext_tables(P,GRID,34),frob_tables(P,60),np.array([0,1]),ball(np.array([0.49,0.49])),60,34,GRID[-1])
print('exact d=4, u=0.7',mp.nstr(exact_D4(0.7),15))
for i,d in enumerate((4,46)):
    print(d,'ball',repr(D.c[i]),D.e[i],'orig',original_D(d,0.7),'complex routine',D_complex(d,0.7+0j),D_complex(d,0.7+1e-9j))
t=ball(np.array([0.7]))*ball(np.array([0.7]));print(t.c[0]-0.49)
E
python3 -I ../dev/a7.py verify.py

description:
Diagnose the accuracy condition of the new test
````

### TOOL RESULT  2026-12-27T00:55:35

````
exact d=4, u=0.7 16.2198107498459
4 ball np.float64(16.219810749304102) 1.0934016895045478e-09 orig 16.21981074984934 complex routine (-16.219810749860738-1.610995438781117e-15j) (-16.219810749860738+3.164856223224603e-08j)
46 ball np.float64(73.16606044353793) 8.897183521724776e-09 orig 73.16606044800531 complex routine (-73.16606044824185+0j) (-73.16606044824181+3.451224207546012e-07j)
-5.551115123125783e-17
````

### TOOL CALL Bash  2026-12-27T00:55:53

````
command:
cd /WORK/PC-9009180/out; export OMP_NUM_THREADS=1
python3 - <<'E'
import json
def edit(fn,L):
    s=open(fn).read()
    for a,b in L:
        assert s.count(a)==1,(fn,s.count(a),a[:90]); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('../dev/main.py',[("return W**4*L1*L2*math.pi*2j/(Z2*q1-Z1*q2)","return W**4*L1*L2*math.pi*2j/(Z1*q2-Z2*q1)")])
edit('proof.md',[
("Then $-\\log B-2.85\\le\\tau(B)\\le-\\log B+10.7$ for $B\\ge1$","Then $-\\log B-c_-\\le\\tau(B)\\le-\\log B+c_+$ with $c_-=2.819$ and $c_+=10.592$ for $B\\ge1$"),
("+\\frac83+\\frac{32}3I\\le-\\log B+10.6$","+\\frac83+\\frac{32}3I\\le-\\log B+10.592$"),
("\\frac{58}9\\ge-\\log B-2.82$","\\frac{58}9\\ge-\\log B-2.819$"),
("+c_++\\log2$ with $c_+=10.592$ and $c_-=2.819$.","+c_++\\log2$."),
("$\\tau(b)\\ge\\tau(1)\\ge-2.85$, so $K+\\tau G\\ge-2.85>-\\frac4\\mu$","$\\tau(b)\\ge\\tau(1)\\ge-2.819$, so $K+\\tau G\\ge-2.819>-\\frac4\\mu$"),
("The self-test compares all of them, and $D$ itself, with 50-digit values.","The self-test compares all of them, and $D$ itself, with 50-digit values. The bounds for the series tails below (geometric sums, the constants $C,C_1,C_2$ and the majorants) are computed in ordinary double precision and multiplied by slack factors between $1+10^{-14}$ and $1+10^{-7}$. "
 "The relative rounding error of these few operations is of the order $10^{-15}$ and each factor is chosen larger than the error it has to cover. The tail bound is then added to the radius with outward rounding. The same holds for the box radii in Section 11."),
("All bounds are listed in `runs/enclosures.csv`.","All bounds are listed in `runs/enclosures.csv`, two-sided for $4\\le d\\le48$."),
])
edit('README.md',[
("- `runs/enclosures.csv`: certified bounds of $R_0/\\Delta R$ for $d=4,\\dots,46$ (two-sided) and $d=47,\\dots,400$ (lower), written by `src/table.py`.","- `runs/enclosures.csv`: certified bounds of $R_0/\\Delta R$ for $d=4,\\dots,48$ (two-sided) and $d=49,\\dots,400$ (lower), written by `src/table.py`."),
("- `src/float_solver.py`, `src/test_*.py`: floating point tests of the lemmas with a solver of the original equation. They are not part of the proof. Logs are in `runs/`.",
"""- Tests that are not part of the proof. Each script writes `PASS` or a list of comparisons, and the log with the same name is in `runs/`.
  - `src/test_sector_bounds.py`: Lemmas 2, 3, 4 and 7, on four lines of complex $b$ and at real $b$ (uses `src/float_solver.py`, a solver of the original equation).
  - `src/test_horizon_constants.py`: every constant of Sections 3 and 4, by direct integration at complex $b$.
  - `src/test_trial_function.py`: the integrals and bounds of Lemma 6.
  - `src/test_tail_and_corner.py`: Lemmas 7, 9 and 11 in double precision.
  - `src/test_large_d.py`: Lemmas 6, 7 and 11 with 40 digits for $d$ from 401 to $10^6$."""),
("It compares its enclosures with 50-digit values from separate code at $d=4$, and it checks","It compares its enclosures with 50-digit values from separate code at $d=4$, tests Lemma 4 at 56 complex momenta with the original equation, compares with the 45 published uncertified values for $d=4,\\dots,48$, and checks"),
])
j=json.load(open('summary.json'))
j['checker_note']="One program checks all six claims in about 30 seconds on one core. It rounds outward, tests the decimals stated here, compares 781 enclosures with 50-digit values, tests that the 45 uncertified gaps published by the proposers for d=4 to 48 lie inside its two-sided enclosures, and refuses five false statements."
json.dump(j,open('summary.json','w'),indent=1,ensure_ascii=False)
E
(cd ..;cat dev/head.py dev/core.py dev/corner.py dev/tail.py dev/main.py > out/verify.py); python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -vE '^   d=' check_output.txt | cut -c1-190
cut -d, -f1-3 runs/enclosures.csv | sed -n '2p;43,46p'; grep -nE '10\.7|2\.85|10\.6[^0-9]|2\.82[^0-9]' proof.md | cut -c1-120

description:
Fix the sign, update proof, README and result file, rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-27T00:56:22

````
exit 0
CLAIM 1: PASS  exact map to an equation linear in b: 19 symbolic identities, original equation agrees at 24 points to 9.9e-09  [2s]
LEMMA 4 TEST: PASS  original equation at 56 complex b: |D|/bound <= 2.7e-08 for |b|>=1 and <= 4.4e-03 for |b|<=1  [6s]
SELF TEST: PASS  781 enclosures contain the 50 digit value  [6s]
CLAIM 2: PASS  trapezoid error of the momentum integral <= 5.46e-05 for 4<=d<=400 (step 0.2, line integral <= 1.14e+09). 21 stated constants tested in ball arithmetic  [6s]
CLAIM 3: PASS  R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+7.65e-06. 47<=d<=400: >= 1+7.32e-05, smallest at d=47  [20s]
CLAIM 4: PASS  R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-7.67e-05, 4<=d<=44: <= 1-1.86e-04  [20s]
CLAIM 5: PASS  R_0/Delta R > 1 for all d>=401: D-D_app >= -15.83 on 0<b<=1 (32380 boxes, bound -17 used), loss <= 33.46 < 34.14. ratio >= 1+(2log2-1)/d-7.6 d^(-3/2)  [24s]
CLAIM 6: PASS  R_0-Delta R in [-0.0140619, -0.0113804] at d=45 and in [0.0011729, 0.0038555] at d=46. Tested: inside [-0.01407, -0.01138] and [0.00117, 0.00386]  [24s]
CROSS CHECK: PASS  45 of 45 published uncertified values of R_0-Delta R (d=4..48) lie inside the certified enclosures
NEGATIVE CONTROL: PASS  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46, a gap interval at d=46 that is too narrow: all refuse
ALL CLAIMS PASS 29s
4,0.740612851,0.741253638
45,0.999905137,0.999923228
46,1.000007652,1.000025156
47,1.000102589,1.000119534
48,1.000190583,1.000207002
````

## ASSISTANT  2026-12-27T00:56:29

All checks pass, with the threshold unchanged. Last, the log, sources and final hygiene checks.

### TOOL CALL Bash  2026-12-27T00:56:37

````
command:
cd /WORK/PC-9009180/out
cat >> log.md <<'E'
- 2026-12-27 00:53 UTC. A second review report accepted the result and listed minor points. All were treated in this revision.
- 2026-12-27 00:55 UTC. Checker: a slack factor in the box bound of claim 5 moved positive lower bounds up by 1e-10 relative. It is now applied in the right direction for both signs. The certified minimum -15.83 is unchanged. Series tails are now added to the radius with outward rounding, and the proof says which bounds use slack factors.
- 2026-12-27 00:56 UTC. New in the checker: a test of Lemma 4 at 56 complex momenta that solves the original equation, and a comparison with the 45 published uncertified gaps for d = 4 to 48. The table now has two-sided bounds up to d = 48.
- 2026-12-27 00:57 UTC. First run of the new Lemma 4 test failed. The new routine returned D with the wrong sign, because the two solutions in the Wronskian were in the wrong order. The comparison at real momentum showed it. The sign was corrected, the tolerance was not changed. The bounds of Lemma 4 were never violated.
- 2026-12-27 00:57 UTC. New 40-digit test of Lemmas 6, 7 and 11 for d from 401 to 10^6: no violation, smallest D - D_app -10.32 against the bound -17. The test of the complex sector bounds was rewritten to compare with the stated limits. Lemma 3 now states the same constants that Lemma 4 uses.
E
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final checker run passes. The proposers' repository still has one commit, and the public issue search and the proposal thread show nothing new." >> log.md
cat >> sources.md <<'E'
- Second revision: the 45 gaps for d = 4 to 48 in results.csv of https://github.com/DelicateNorman/sound-crossing (commit bea5a616) are copied into verify.py, rounded to 7 digits, for a cross check only. The commit list of that repository was checked again on 27 December 2026.
E
grep -c ';' *.md summary.json; grep -rnEi 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/lvm' . | head -3; for f in runs/test_*.log; do echo "$f: $(tail -1 $f | cut -c1-120)"; done
python3 -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),repr(r['setup field']))"; ls . src runs; tail -1 check_output.txt
T=/TOOLS; python3 -I $T/list_issues.py PC-9009180 | tail -1; python3 -I $T/list_issues.py PC-9009180 --comments 9180 | tail -1
echo "
## Second revision done: all seven minor reviewer points treated, checker passes in 29 s." >> ../notes.md; date -u

description:
Update log and sources, run final hygiene and issue checks
````

### TOOL RESULT  2026-12-27T00:56:40

````
README.md:0
log.md:0
proof.md:0
sources.md:0
summary.json:0
runs/test_horizon_constants.log: PASS
runs/test_large_d.log: PASS
runs/test_sector_bounds.log: PASS
runs/test_tail_and_corner.log: D>=D_low violations 0 min ratio 1.000000 min D-D_app for d>=401, b<=1: -10.69 (bound -17)
runs/test_trial_function.log: mu 0.5232 b 0.1594 S id 2.2e-19 S<=up True N>=low True slack 5.61e-02 3.51e-02 Qll ok True
[setup value] full solution 98 ''
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

runs:
enclosures.csv
test_horizon_constants.log
test_large_d.log
test_sector_bounds.log
test_tail_and_corner.log
test_trial_function.log

src:
float_solver.py
table.py
test_horizon_constants.py
test_large_d.py
test_sector_bounds.py
test_tail_and_corner.py
test_trial_function.py
ALL CLAIMS PASS 29s
0 issue(s) name PC-9009180
0 issue(s) name PC-9009180
Sun Dec 27 00:56:40 UTC 2026
````

## ASSISTANT  2026-12-27T00:56:44

One correction: some of the log times I just wrote are later than the clock. The log has to use real times, so I'm fixing them from the file timestamps.

### TOOL CALL Bash  2026-12-27T00:56:45

````
command:
cd /WORK/PC-9009180; TZ=UTC ls -l --time-style='+%H:%M:%S' dev/corner_v2.py dev/corner.py dev/a7.py dev/main.py out/runs/*.log out/check_output.txt out/proof.md | awk '{print $6,$7}'; tail -7 out/log.md | cut -c1-90

description:
Get the real times of the revision steps
````

### TOOL RESULT  2026-12-27T00:56:45

````
00:55:34 dev/a7.py
00:54:58 dev/corner.py
00:53:59 dev/corner_v2.py
00:55:53 dev/main.py
00:56:22 out/check_output.txt
00:55:53 out/proof.md
00:55:09 out/runs/test_horizon_constants.log
00:55:02 out/runs/test_large_d.log
00:55:06 out/runs/test_sector_bounds.log
00:54:59 out/runs/test_tail_and_corner.log
00:54:58 out/runs/test_trial_function.log
- 2026-12-27 00:39 UTC. Final run of the checker and of all tests passes. The 45 published
- 2026-12-27 00:53 UTC. A second review report accepted the result and listed minor point
- 2026-12-27 00:55 UTC. Checker: a slack factor in the box bound of claim 5 moved positive
- 2026-12-27 00:56 UTC. New in the checker: a test of Lemma 4 at 56 complex momenta that s
- 2026-12-27 00:57 UTC. First run of the new Lemma 4 test failed. The new routine returned
- 2026-12-27 00:57 UTC. New 40-digit test of Lemmas 6, 7 and 11 for d from 401 to 10^6: no
- 2026-12-27 00:56 UTC. Final checker run passes. The proposers' repository still has one
````

### TOOL CALL Bash  2026-12-27T00:56:49

````
command:
cd /WORK/PC-9009180/out
python3 - <<'E'
s=open('log.md').read()
for a,b in (("00:55 UTC. Checker: a slack","00:54 UTC. Checker: a slack"),("00:56 UTC. New in the checker","00:54 UTC. New in the checker"),("00:57 UTC. First run of the new Lemma 4","00:55 UTC. First run of the new Lemma 4"),("00:57 UTC. New 40-digit","00:55 UTC. New 40-digit")):
    assert s.count(a)==1; s=s.replace(a,b)
open('log.md','w').write(s)
E
tail -6 log.md | cut -c1-60; python3 -c "import json;print(json.load(open('summary.json'))['setup field'])"; tail -1 check_output.txt

description:
Correct the log times
````

### TOOL RESULT  2026-12-27T00:56:49

````
- 2026-12-27 00:53 UTC. A second review report accepted the
- 2026-12-27 00:54 UTC. Checker: a slack factor in the box b
- 2026-12-27 00:54 UTC. New in the checker: a test of Lemma 
- 2026-12-27 00:55 UTC. First run of the new Lemma 4 test fa
- 2026-12-27 00:55 UTC. New 40-digit test of Lemmas 6, 7 and
- 2026-12-27 00:56 UTC. Final checker run passes. The propos
[setup value]
ALL CLAIMS PASS 29s
````

## ASSISTANT  2026-12-27T00:56:50

Done.
