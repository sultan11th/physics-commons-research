# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91485. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T06:13:49 to 2026-12-30T07:02:39.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-30T06:13:49

[Instruction text removed. It starts the work on PC-91485 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T06:13:52

````
command:
cd /WORK/PC-9014388; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-9014388 | head -40
````

### TOOL CALL Bash  2026-12-30T06:13:53

````
command:
cd /WORK/PC-9014388; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-30T06:13:53

````
Wed Dec 30 06:13:52 UTC 2026
.:
total 164
drwxrwxr-x    7 user user  4096 Dec 30 06:13 .
drwxrwxr-x 1540 user user 69632 Dec 30 06:12 ..
-rw-rw-r--    1 user user  5494 Dec 30 04:13 notes_statement.md
-rw-rw-r--    1 user user 10320 Dec 30 06:06 code_search.md
drwxrwxr-x    5 user user  4096 Dec 30 06:12 dl
drwxrwxr-x    2 user user  4096 Dec 30 04:03 input
drwxrwxr-x    2 user user  4096 Dec 30 04:13 out
-rw-rw-r--    1 user user  4342 Dec 30 04:13 notes_plan.md
-rw-rw-r--    1 user user  8049 Dec 30 06:13 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 06:13 probe
drwxrwxr-x    2 user user  4096 Dec 30 06:12 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 30 04:03 .
drwxrwxr-x 7 user user 4096 Dec 30 06:13 ..
-rw-rw-r-- 1 user user    2 Dec 30 04:03 accepted_results.json
-rw-rw-r-- 1 user user 6508 Dec 30 04:03 problem.json
-rw-rw-r-- 1 user user 1592 Dec 30 04:03 proposal_comments.md
-rw-rw-r-- 1 user user 7304 Dec 30 04:03 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 30 04:03 related_index.md
-rw-rw-r-- 1 user user    2 Dec 30 04:03 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 04:13 .
drwxrwxr-x 7 user user 4096 Dec 30 06:13 ..
-rw-rw-r-- 1 user user 1411 Dec 30 06:13 log.md
-rw-rw-r-- 1 user user 2673 Dec 30 06:13 sources.md
   57   728  4342 notes_plan.md
   56   865  5494 notes_statement.md
   43  1254  8049 notes_literature.md
  156  2847 17885 total
0 issue(s) name PC-9014388
````

### TOOL RESULT  2026-12-30T06:13:53

````
[setup line removed]

## Main target
Theorem (to prove). lim (T_n - n/2)/n^{1/3} exists. It equals c* = L*/2, where L* is the infimum of L such that there is a path
of probability densities rho(s,y), 0<=s<=1/2, and a leftward current J with
rho_s = J_y, J >= rho_y^2/(4 rho) - rho_yy/3 (weak sense), supp rho(0+) in (-inf,0], supp rho(1/2-) in [-L,inf).
So the answer is YES, with a variational formula for the limit.

## What counts as settled
A complete proof that liminf = limsup for all n and all measurable controls |u_j|<=1. The value of c* is a bonus, not required.

## Routes
Route A (best): convex reformulation, then compactness (liminf) and smoothing by convolution (limsup).
1. T_n is a convex feasibility problem in (p,F): p_j=x_j^2, F_j=2u_j x_j x_{j+1}, |F_j|<=2 sqrt(p_j p_{j+1}). KNOWN (proposers' Section 5).
2. Lumping the tails j<=0 and j>=n makes endpoints exact, on the whole lattice Z. KNOWN (Haselgrove, proposers' Section 5).
3. Action bound: sum_j p_j j gives int [sum (x_j-x_{j+1})^2 + 2 sum (1-u_j) x_j x_{j+1}] dt <= 2T-n (signs can be taken >=0). ROUTINE.
4. Tightness: exponential moments forward from the source, backward from the target, rate mu^3/12 per unit s. ROUTINE (Section 1-2 there).
5. liminf >= c*: Helly in s for monotone test functions, lower semicontinuity of the convex Fisher term. ROUTINE but must be
   written with care (J is a measure, leftward jumps in s are allowed, endpoint supports from the moments with mu -> infinity).
6. Smoothing in y and s keeps J >= rho_y^2/(4rho)-rho_yy/3 by Jensen, because the right side is convex and translation invariant. ROUTINE.
7. limsup <= c*: turn the smoothed path (full tails) into one with compact support [A(s),B(s)], B(0)<=eps, A(1/2)>=-L-eps, at cost
   o(1). OPEN, plausible plan in notes_statement.md. This is the single hard step.
8. Put the compact path on the lattice by the cell lemma. KNOWN for edges d^4, ROUTINE for d^p with p>4.
Route B: same, but replace step 7 by convolving a slightly slowed rho with a compact moving packet k. The identity gives slack
   kappa(1-kappa)/4 * int rho k (rho'/rho-k'/k)^2 plus the slack of k. Open: gaps of rho, where J>0 but rho*k=0. Closed if the constraint
   F_j>=-2sqrt(p_j p_{j+1}) can be dropped (moving left faster never helps). That claim is unproved.
Route C: duality or a direct comparison c(n) <= c(m)+eps for n>>m. Open: a lattice path of size m has no smoothness. Weakest route.

## Probe (scripts in probe/, logs in runs/)
- Optimised controls for n=8,16,32,64 (split-step, L-BFGS, u in [0,1]). The least undelivered probability at T=n/2+c n^{1/3} is almost
  independent of n for c<=0.85 (at c=0.8: 10^-1.60, -1.66, -1.66, -1.62). It drops to rounding level at c=0.89 for n=16,32,64
  and at c=0.90 for n=8. At c=0.88 it is not zero (10^-3 to 10^-7). So c is about 0.88 to 0.90 at every n tried.
  Numerical evidence only. dt error is not removed, and runs below the threshold hit time or tolerance limits.
- This is far below C_0=1.771. No sign of two subsequences.
- Smoothed optimal paths (c=0.8) satisfy the limit inequality: min (J-I+rho''/3)/rho = 0.41 (n=32) and 0.43 (n=64) at width 0.5.
  At width 0.3 it is -0.19 (n=32) and +0.10 (n=64), -5.0 for n=8, where lattice corrections are large.
- Lattice edge inequality for f=d^p holds numerically for p=4,5,6,8,12, with slack of order (h/d)^2 when p>4.
- Cut identity (notes_statement.md) confirmed symbolically.
- No counterexample seen. The step 7 estimate was worked out by hand only, not tested numerically.

## The bar
0.31 <= liminf <= limsup < C_0=(3/4)(4 pi^2/3)^{1/3} (proposers' proof, eq. (2)). Existence unknown. Two quick searches found nothing newer.

## Open statement
"We do not know whether all near-optimal paths yield a common limiting cost in that frame." (proof.md, "What remains", pinned repository.)
Also proof.md, page 1: "Open question. Does the limit ... exist?"

## Risks
- Step 7: truncation needs several small parameters in the righ
[... 341 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T06:13:53

````
command:
cd /WORK/PC-9014388; head -c 14000 notes_statement.md; echo; echo =====PRIOR; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-30T06:13:53

````
# Brief for PC-9014388
## Exact statement
Open chain, sites 0..n, hbar=1, H_{j,j+1}=u_j(t) real measurable, |u_j|<=1 a.e., all bonds may be on together. In psi_j=(-i)^j x_j:
x_j' = u_{j-1}x_{j-1} - u_j x_{j+1}, x(0)=e_0, x(T)=+-e_n. T_n = infimum of T.
Question: does lim (T_n-n/2)/n^{1/3} exist? "A proof or disproof suffices." A positive answer must cover all large n.
## Bar
Proposers' proof (dl/repo/proof.md, lines 21-34, eq. (2)): 31/100 <= liminf <= limsup < C_0=(3/4)(4pi^2/3)^{1/3}=1.771. Existence open.
Goal: YES, limit = c* = L*/2 (variational problem below).
## Set-up
p_j=x_j^2, F_j=2u_j x_j x_{j+1}, p_j'=F_{j-1}-F_j, |F_j|<=2sqrt(p_j p_{j+1}) (concave, homogeneous, so feasible (p,F) form a convex set).
Conversely u_j=F_j/(2sqrt(p_j p_{j+1})), 0 where the denominator is 0 (proof.md lines 197-204). On Z: start supp p in j<=0, end supp p in j>=n.
Lump both tails into sites 0 and n (lines 205-222). This only increases the denominators.
Scaling: h=n^{-1/3}, y=h(j-2t), s=t/n, T=n/2+c n^{1/3} gives s in [0,1/2+o(1)] and end support y>=-2c.
Lattice identity: 2sqrt(p_j p_{j+1}) = p_j+p_{j+1}-(sqrt p_{j+1}-sqrt p_j)^2. For a test function Phi increasing in y:
sum p_j(Phi_{j+1}-Phi_{j-1}) gives 2Phi'+Phi'''/3 in the limit. Result: rho_s=J_y, J = rho_y^2/(4rho) - rho_yy/3 + g, g>=0 a measure.
Write I=rho_y^2/(4rho), Psi=J-I+rho_yy/3>=0. I is jointly convex, so Psi>=0 is closed under mixtures, translations, weak limits.
## liminf >= c*
- Take a subsequence reaching the liminf (bounded by C_0). Action: int int I + g <= 2c.
- Right tails: d/dt sum e^{lam j}p_j <= 4 sinh(lam/2) sum e^{lam j}p_j, so int e^{mu y}rho(s) <= e^{mu^3 s/12} from the source. Mirror from the target
  under (y,s)->(-L-y,1/2-s), which preserves the constraint. As s->0 with mu->inf this gives supp rho(0+) in y<=0. Same at the end.
- For increasing Phi with bounded derivatives, int Phi rho is BV in s (g has finite mass). Use Helly on a countable dense set.
- Time jumps are possible. They move mass left only.
## limsup <= c*: the hard step (hand sketch, NOT proved)
Given a feasible path for L with L/2<c*+eps:
1. Convolve in y with a smoothed exponential kernel (rate mu, full support), and in s with a kernel of width delta. Psi>=0 stays.
   Extending slightly past s=0 and s=1/2 is needed: move rho(0)*k left at a constant speed V with V k >= I(k)-k''/3.
   Costs vanish. The scaling y->a y, s->a^3 s then restores the length 1/2.
2. Tails are then exactly exponential in effect (rho(s) has all exponential moments), and |J|<=C_delta*rho/mu in the tails.
   Aim for mu^3 delta >> 1 (for example mu=delta^{-1/2}).
3. Cut on the right: f=rho*chi, chi=(1-q)^p, q=e^{-nu d}, d=B(s)-y, B(0)=eps, B'=K mu^2 with K a constant (K>1/4 seems needed so
   that the mass near the front stays a pure e^{-mu y} tail). Mirror on the left near s=1/2.
   Identity (checked): with a=rho'/rho, b=chi'/chi, M(f)=f''/3-f'^2/(4f): M(rho chi)/(rho chi) = M(rho)/rho + ab/6 + b^2/12 + b'/3.
   With a=-mu, nu=mu/4 and p large the gain is about c*p*mu^2*e^{-mu d/4}. It should beat the loss, about C*mu^2*e^{-mu d} (front motion and J).
   At the edge b^2/12+b'/3 = (p^2/12-p/3)/d^2 > 0 for p>4.
4. Give the cut mass back NEAR the front (small overshoot of chi above 1, a distance K'/mu inside, amplitude about e^{-K'}). Do not renormalise
   globally: rho can be as small as e^{-mu D} in a gap in the middle, and a global correction would swamp it there. Needs mu*eps >> K'.
5. The result is smooth, positive on (A(s),B(s)), compact, edges d^p, Psi(f)+c0 f>0 with c0 small. Apply the cell lemma.
Alternative to 3-4 (route B): (1-kappa)-slowed rho convolved with a compact packet k. Slack kappa(1-kappa)/4 int rho k (a-b)^2. Works if the lower
bound F_j>=-2sqrt can be dropped, or if gaps are filled. Check whether "faster leftward motion never helps" has a short proof.
Do step 3-4 FIRST. Test it numerically on one explicit rho before writing.
## Cell lemma (dl/repo/proof.md lines 223-283)
f=g^4/Z on (A,B), simple zeros, 
[... 9554 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T06:13:56

````
command:
cd /WORK/PC-9014388; cat input/proposal_issue.md | cut -c1-1500; cat input/proposal_comments.md | cut -c1-700; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:900]) for k,v in d.items()})"
````

### TOOL RESULT  2026-12-30T06:13:56

````
# [Newly posed problem] Does the first correction to the fastest exact state transfer time on a chain converge under independent bond limits?

### Origin

Newly posed from my own research

### Field

Quantum dynamics and control, exact state transfer in spin chains

### Statement

In the single-excitation sector of an open chain with sites $0,\ldots,n$, take $\hbar=1$ and let the only allowed nonzero Hamiltonian entries be $H_{j,j+1}(t)=H_{j+1,j}(t)=u_j(t)$ for $0\le j<n$. Choose real measurable controls independently with $|u_j(t)|\le1$ almost everywhere. All bonds can be active simultaneously.

Starting at site 0, let $T_n$ be the infimum of times for exact arrival at site $n$ up to phase. Equivalently, in amplitudes $\psi_j=(-i)^j x_j$, solve
$$
 \dot x_j=u_{j-1}x_{j-1}-u_jx_{j+1},\qquad
 x(0)=e_0,\qquad x(T)=\pm e_n ,
$$
omitting terms outside the chain, with $e_j$ the coordinate vectors.

**Does the limit**
$$
          \lim_{n\to\infty}\frac{T_n-n/2}{n^{1/3}}
$$
**exist?** A proof or disproof suffices.

### Best known result

The cube-root width of a fast packet already appears in high-fidelity transport [1,3]. Optimized pulses have also been studied numerically for near-perfect transfer [10]. Exact transfer with static couplings has a different speed limit [5]. For the time-dependent problem here our [proof for review](https://github.com/DelicateNorman/exact-transfer-delay/blob/ef9d5b501e98622c542afe9593faa0c0d077126a/proof.pdf) gives
$$
 \frac{31}{100}\le
 \liminf_{n\to\infty}\frac{T_n-n/2}{n^{1/3}}
 \le
 \limsup_{n\to\infty}\frac{T_n-n/2}{n^{1/3}}
 < C_0,\qquad C_0=\frac34(4\pi^2/3)^{1/3}.
$$
It also gives the exact coefficient $C_0$ for the restricted class of repeated translations in Section 4.

### What has been tried

A pair of exponential moments, controlled from opposite ends of the transfer, gives a differential inequality in the tilt. A polynomial comparison curve proves the lower bound. For a packet confined to a strip of width $L$ moving at speed $v$ and repeating its probability profile after every one-site advance, a moving cotangent weight bounds $v$. Timing the full strip from first contact with the source to last contact with the target yields $C_0$ after optimizing $L$. We use the endpoint reduction of [2] to implement such paths.

A deformation of the packet that solves a linear dispersive equation to first order gives a strictly smaller delay at order $n^{1/3}$. We have no matching lower bound for unrestricted paths. Concatenating transfers gives subadditivity of $T_n$, which controls the leading speed but leaves this correction undetermined.

Our earlier question [9] and the calculations in [7,8] use a global sum-of-squares budget. The present per-bond limit permits extended packets with many strong couplings.

### Why it matters

The leading speed alone misses the cost of emitting and recapturing an exact state. A limiting delay coefficient would give a common performance target for chains with many independently tunable couplers.

### How an answer can be checked

A positive answer must control all large chain lengths and the infimum over the stated controls. A negative answer could separate the optimal normalized delays on two infinite subsequences. The [integer verifier](https://github.com/DelicateNorman/exact-transfer-delay/blob/ef9d5b501e98622c542afe9593faa0c0d077126a/verify.py) checks a [certificate](https://github.com/DelicateNorman/exact-transfer-delay/blob/ef9d5b501e98622c542afe9593faa0c0d077126a/bounds.json) for the lower bound. [Independent checks](https://github.com/DelicateNorman/exact-transfer-delay/blob/ef9d5b501e98622c542afe9593faa0c0d077126a/independent.py) recover its coefficients by rational interpolation, verify several identities and numerically propagate five finite strip protocols. These finite tests alone do not imply convergence.

### Sources

1. T. J. Osborne and N. Linden, [The Propagation of Quantum Information Through a Spin System](https://arxiv.org/abs/quant-ph/031214
[... 6224 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T06:13:57

````
command:
cd /WORK/PC-9014388; sed -n '1,60p;150,380p' dl/repo/proof.md; cat out/log.md out/sources.md
````

### TOOL RESULT  2026-12-30T06:13:57

````
# Shaping a wave at the speed limit

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)

Consider one excitation on a chain of sites $0,\ldots,n$. In units with $\hbar=1$, the only nonzero Hamiltonian entries allowed are
$$
 H_{j,j+1}(t)=H_{j+1,j}(t)=u_j(t),\qquad |u_j(t)|\le1 .
$$
The real measurable couplings can be chosen independently. In the gauge $\psi_j=(-i)^j x_j$ the Schrödinger equation is
$$
                 \dot x_j=u_{j-1}x_{j-1}-u_jx_{j+1}, \tag{1}
$$
with nonexistent terms omitted. Starting at $x(0)=e_0$, let $T_n$ be the infimum of the times for exact arrival $x(T)=e_n$ or $-e_n$. Every finite chain permits such a transfer, by a sequence of two-site rotations. All solutions from this initial state are real and have norm one.

**Open question.** Does the limit
$$
                \lim_{n\to\infty}\frac{T_n-n/2}{n^{1/3}}
$$
exist? The time, the controls and the number of simultaneously active bonds may all depend on $n$.

## Results for review

Write $C_0=\frac34(4\pi^2/3)^{1/3}$. We prove
$$
 \boxed{\displaystyle
  \frac{31}{100}\ \le\
  \liminf_{n\to\infty}\frac{T_n-n/2}{n^{1/3}}
  \ \le\
  \limsup_{n\to\infty}\frac{T_n-n/2}{n^{1/3}}
  \ <\ C_0 .} \tag{2}
$$
We also obtain $C_0$ as the optimal coefficient for a class of protocols based on translating a confined packet by one site repeatedly. Section 4 gives the precise restriction. The strict upper bound in (2) uses a packet that changes shape during its traversal. In particular the improvement is on the scale of the first correction to the travel time.

\newpage

# 1. Two sides of a moving distribution

Let $p_j=x_j^2$ for a transfer in time $T$. Extend $p$ and $x$ by zero outside the chain. The probability current across bond $j$ is
$$
           J_j=2u_j x_j x_{j+1},\qquad
           \dot p_j=J_{j-1}-J_j . \tag{3}
$$
Consequently $d(\sum j p_j)/dt=\sum J_j\le2$ and $T\ge n/2$. All derivatives in physical time can be taken almost everywhere.

We will apply this speed argument to exponentially tilted distributions. Put $W=n^{1/3}$, $s>0$, $\lambda=s/W$, and
$$
 M(t,\lambda)=\sum_j p_j(t)e^{\lambda j},\qquad
 y_j(t,\lambda)=\frac{e^{\lambda j/2}x_j(t)}{\sqrt{M(t,\lambda)}},
 \qquad
 D(t,\lambda)=2-2\sum_j u_j y_j y_{j+1}.
$$
For both signs of $\lambda$, $\sum_j y_j^2=1$ and
$$
             D(t,\lambda)\ge
       \sum_j (|y_j|-|y_{j+1}|)^2,\qquad
 \partial_t\log M(t,\lambda)=
       2\sinh(\lambda/2)\,[2-D(t,\lambda)] . \tag{4}
$$

Write $V(t,\lambda)$ for the variance of the site under the probabilities $y_j^2$. Then
The collection of probability is feasible. Keep the original currents at each internal cut of the finite chain. The new endpoint probabilities are at least the old ones. Hence (3) holds with $|J_j|\le2\sqrt{p_j p_{j+1}}$ for the new probabilities. Section 5 explains how this gives controls.

## A speed bound within the strip

Set $\theta=\pi/(L+2)$ and $\theta_j=\theta(j-vt-a+1)$. For the occupied sites put $g_j=-\cot\theta_j$. These angles are between $\theta$ and $\pi-\theta$. For differentiation one may extend the cotangent expression smoothly outside this angle interval, keeping its values and derivatives on it. Since currents vanish if either site is empty, (3) gives
$$
 \frac d{dt}\sum_j g_jp_j
 \le -v\theta\sum_j z_j^2
           +2\sin\theta\sum_j z_j z_{j+1},
 \qquad z_j=\sqrt{p_j}/\sin\theta_j
$$
on the strip, with $z_j=0$ elsewhere. This uses $g_{j+1}-g_j=\sin\theta/(\sin\theta_j\sin\theta_{j+1})$ on neighboring occupied sites.

\newpage

There are at most $\lfloor L\rfloor+1$ consecutive sites available. The largest eigenvalue of the adjacency matrix on $m$ sites is $2\cos(\pi/(m+1))$, by the sine basis. Hence the right hand side is at most
$$
        (-v\theta+\sin(2\theta))\sum_j z_j^2 .
$$
The weighted sum on the left returns to its original value in one step, and $\sum_j z_j^2\ge1$. Consequently
$$
                      v\le\frac{\sin(2\theta)}{\theta}. \tag{9}
$$

## Attaining the coefficient

For integer $L\ge3$, set $
[... 17653 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T06:32:28

````
command:
cd /WORK/PC-9014388; cat > notes.md <<'E'
# notes (working memory)
Session start 2026-12-30 06:13 UTC.
## PROOF FOUND (on paper, 06:45?). Answer YES. Structure:
No compactness/gap problem if [0,s0] and [1/2-s0,1/2] of the input path are thrown away.
0. (p,F) cone on Z. Lump tails. Transfer e_0->e_N in N/2+C1 N^{1/3}+C1 (sin^2 strip). DOMINANCE LEMMA: if q <=_st p then p -> q shifted by N in same time
   (monotone coupling + mixture of point transfers): leftward is free.
1. G=right mass. Continuum condition: G_s <= M(f)=f''/3-f'^2/(4f). Fine lattice h=1/W: F=2hf+h^3 G_s, need |F|<=2sqrt(P-P+).
2. Profile phi(z)=c((z1-z)/(z1+15))^6 (z+15)^6 q^-15 exp(-(4/3)q^{3/2}), q-15/sqrt q=z, on (-15,z1). U(S,y)=S^{-1/3}phi(y S^{-1/3}) strictly feasible:
   R=a'+a^2/4-z>=5q^{-1/2}. Tail = e^{-(4/3)z^{3/2}} up to polynomial.
3. Coarse m-path * k (k=lam/2 sech^2(lam y)) gives rho: G_s<=M(rho)+C eta^2 rho, tails exp(-mu y+mu^3 s/12), mu<=lam. shift left delta1=R0 s0^{1/3}, drift c0.
4. Middle phase [s0,S-s0]: f=(1-2k)[rho X_R X_L + beta w's]+k U_R+k U_L, U_R(s,y)=U(s-s0+lam^-3,y-y_R), y_R=lam^2 s0/4, cut B(s)=y_R+1/lam+lam^2(s-s0+lam^-3)/4,
   k=exp(-lam^3 s0/6-lam delta1/2).
5. Start phase: U from S2 tiny to s0+S2 (supp<=eps at start), state A >=_st middle state at s0. Dominance lemma. End phase = mirror.
6. n->inf last. Gives limsup c_n <= c_m+eps for m>=M(eps). So limit exists.
Theorem 2 (bonus): limit = L*/2, class of measure paths mu_s with moment bounds and G(s'')-G(s')<=int M(mu*k_lam). Same proof with time average.
E
which python3; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; sed -n 135,150p dl/repo/proof.md
````

### TOOL RESULT  2026-12-30T06:32:28

````
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1

This proves the lower bound in (2), since a failure for infima would give such a sequence by approximating the infima.

\newpage

# 4. The cost of a repeated packet

Here is a precise translation benchmark. On the infinite chain take a unit state satisfying (1), with the same bounds on all couplings, and probabilities $p_j$ such that
$$
 p_{j+1}(t+1/v)=p_j(t),\qquad
             p_j(t)=0\quad\text{unless}\quad
             a\le j-vt\le a+L.
$$
These conditions hold for all real $t$, where $v>0$, $L>0$ and $a$ are constants. The packet may change during each step. For a protocol on $0,\ldots,n$ collect all probability at and to the left of site 0 into that site, and similarly at the right end. Time the journey from $a+L+vt=0$ to $a+vt=n$. Call this a strip protocol. Its duration is $(n+L)/v$. An $O(1)$ adjustment of the two strip endpoints at bounded nonzero speed would leave the asymptotic comparison unchanged.

The collection of probability is feasible. Keep the original currents at each internal cut of the finite chain. The new endpoint probabilities are at least the old ones. Hence (3) holds with $|J_j|\le2\sqrt{p_j p_{j+1}}$ for the new probabilities. Section 5 explains how this gives controls.
````

### TOOL CALL Bash  2026-12-30T06:32:47

````
command:
mkdir -p /WORK/PC-9014388/probe2 && cd /WORK/PC-9014388/probe2 && cat > t1.py <<'E'
import numpy as np
from scipy.optimize import brentq
def q_of(z):
    z=np.asarray(z,float); q=np.maximum(z,1.0)+1
    for _ in range(200):
        f=q-15/np.sqrt(q)-z; q=np.maximum(q-f/(1+7.5*q**-1.5),0.3)
    return q
def R(z,z1):
    q=q_of(z);d=z1-z;u=z+15
    a=-6/d+6/u-2*np.sqrt(q)
    ap=-6/d**2-6/u**2-(1/(1+7.5*q**-1.5))/np.sqrt(q)
    return ap+a*a/4-z,q
for z1 in (64,100,1e3,1e5):
    t=np.concatenate([np.logspace(-8,0,2000),np.linspace(1,z1+14,200000),z1+15-np.logspace(-8,0,2000)])
    r,q=R(t-15,z1); k=np.argmin(r*np.sqrt(q)); print(z1,"min R*sqrt q",(r*np.sqrt(q))[k],"at z",t[k]-15,"min R",r.min(),q.min())
# numeric M check on finite differences
def logphi(z,z1):
    q=q_of(z); return 6*np.log((z1-z)/(z1+15))+6*np.log(z+15)-15*np.log(q)-(4/3)*q**1.5
z=np.linspace(-14,60,9);e=1e-4
a=(logphi(z+e,64)-logphi(z-e,64))/(2*e)
q=q_of(z);print(np.max(np.abs(a-(-6/(64-z)+6/(z+15)-2*np.sqrt(q)))))
# dominance logs: s0, R0, lam
def logG(z,z1):  # log of int_z^z1 phi0, unnormalised, vector grid
    pass
def test(s0,R0,lam):
    z1=lam**2+10; L3=s0**(1/3)
    g=np.concatenate([np.linspace(-15+1e-9,30,40001),np.geomspace(30.001,z1-1e-9,2000001)])
    lp=logphi(g,z1); 
    seg=np.logaddexp(lp[1:],lp[:-1])-np.log(2)+np.log(np.diff(g))
    lG=np.concatenate([np.logaddexp.accumulate(seg[::-1])[::-1],[-np.inf]]); Z=lG[0]; lG=lG-Z
    lgA=lambda y: np.interp(y/L3,g,lG,left=0.0)
    d1=R0*L3; yR=lam**2*s0/4; lk=-lam**3*s0/6-lam*d1/2
    y=np.linspace(-15*L3,yR+4/lam,20001)
    x=np.clip(np.maximum(y,L3),None,yR); mu=2*np.sqrt(x/s0)
    lrho=np.log(4)-mu*(y+d1)+mu**3*s0/12
    m1=np.max(lrho-lgA(y))
    v=np.linspace(-15/lam,(z1-1e-6)/lam,20001)
    lU=lk+np.interp(v*lam,g,lG,left=0.0); yy=yR+v
    m2=np.max((lU-lgA(yy)))
    # cut: log(kappa U)-log(rho) at the cut region
    S=np.geomspace(lam**-3,1,400); m3=np.inf
    for w in np.linspace(0,4/lam,9):
        yc=yR+lam**2*S/4+w; ze=(yc-yR)/S**(1/3)
        lUU=lk-np.log(S)/3+logphi(ze,z1)-Z
        lr=np.log(4*lam)-lam*(yc+d1)+(s0+S-lam**-3)*lam**3/12
        m3=min(m3,np.min(lUU-lr))
    print("s0",s0,"R0",R0,"lam",lam,"log Z",Z,"max log rho/A",m1,"max log kU/A",m2,"min log kU/rho at cut",m3,"/log lam",m3/np.log(lam))
for s0,R0,lam in [(0.1,10,100),(0.1,10,200),(0.1,10,400),(0.01,10,400),(0.01,10,1600),(1e-3,20,3000)]: test(s0,R0,lam)
E
python3 t1.py
````

### TOOL RESULT  2026-12-30T06:33:05

````
64 min R*sqrt q 11.71953566914564 at z -13.93762968814844 min R 2.671668522860955 0.8910043523159425
100 min R*sqrt q 11.662991267793002 at z 12.68282341411707 min R 2.0923494053789256 0.8910043523159425
1000.0 min R*sqrt q 9.380482575456186 at z 88.56676283381418 min R 0.6097990108789304 0.8910043523159425
100000.0 min R*sqrt q 8.145042012322856 at z 1171.6600433002166 min R 0.05991394678130746 0.8910043523159425
1.995403309251742e-08
s0 0.1 R0 10 lam 100 log Z 1.9766923186548544 max log rho/A 19.125673070388107 max log kU/A -152.20247919971007 min log kU/rho at cut 122.07992500075488 /log lam 26.50931888949534
s0 0.1 R0 10 lam 200 log Z 1.9780450092233168 max log rho/A 18.975979394826798 max log kU/A -371.10392645405955 min log kU/rho at cut 340.9675117551815 /log lam 64.35392373962847
s0 0.1 R0 10 lam 400 log Z 1.9783839547207969 max log rho/A 19.04620705807103 max log kU/A -825.4742820283864 min log kU/rho at cut 791.9509472250938 /log lam 132.179860366087
s0 0.01 R0 10 lam 400 log Z 1.9783839547207969 max log rho/A 19.11045604772375 max log kU/A -341.72845675719145 min log kU/rho at cut 294.5201185140759 /log lam 49.15661541488011
s0 0.01 R0 10 lam 1600 log Z 1.978489938740485 max log rho/A 16.882371551286536 max log kU/A -1611.3371066683903 min log kU/rho at cut 1560.8395515680313 /log lam 211.56011886310648
s0 0.001 R0 20 lam 3000 log Z 1.9784949953274726 max log rho/A -1.5525741247363243 max log kU/A -2890.173092689365 min log kU/rho at cut 2825.348150253296 /log lam 352.88763929214593
````

### TOOL CALL Bash  2026-12-30T06:38:30

````
command:
cd /WORK/PC-9014388; date -u; cat >> notes.md <<'E'
Refined plan (07:0x): prove one theorem: lim = L*/2. Part A (liminf, compactness of coarse paths*k_1, Helly) gives class path with L=2 liminf. Part B (limsup): any class path (time averaged, conv k_lam)
goes through construction. Class: mu_s prob. measures, supp mu_0 in (-inf,0], supp mu_{1/2} in [-L,inf), G_lam(s'')-G_lam(s')<=int M(mu*k_lam) for all lam. Corollaries: u in [0,1] same limit,
approximate transfer with error->0 same limit. probe2/t1.py: profile inequality min R sqrt q>=8, dominance and cut comparison ok in logs (R0=20).
Parameters: S1=lam^-3, chi=1-int 140x^3(1-x)^3, C1=11 for strip transfer. Writing out/proof.md.
E
cat > out/proof.md <<'E'
# The first correction to the fastest exact transfer time converges

## 0. Statement

**Setting.** The chain has sites $0,\ldots,n$. The controls $u_j(t)$, $0\le j<n$, are real, measurable, and $|u_j(t)|\le 1$. The amplitudes solve
$$\dot x_j=u_{j-1}x_{j-1}-u_jx_{j+1},\qquad x(0)=e_0,\qquad x(T)=\pm e_n .\tag{0.1}$$
$T_n$ is the infimum of the possible $T$, and $c_n=(T_n-n/2)/n^{1/3}$.

**Notation.** For a positive $C^2$ function $f$ of $y\in\mathbb R$ put
$$M(f)=\frac{f''}{3}-\frac{(f')^2}{4f}.$$
For $\lambda>0$ let $k_\lambda(y)=\frac\lambda2\operatorname{sech}^2(\lambda y)$. This is a probability density.

**The limit class.** For $L\ge0$ let $\mathcal A_L$ be the set of families $(\mu_s)_{0\le s\le1/2}$ of probability measures on $\mathbb R$, Borel in $s$, such that

* (A1) $\mu_0$ is supported in $(-\infty,0]$ and $\mu_{1/2}$ is supported in $[-L,\infty)$,
* (A2) for every $\lambda>0$, with $\rho_\lambda(s,\cdot)=\mu_s*k_\lambda$ and $G_\lambda(s,y)=\int_y^\infty\rho_\lambda(s,z)\,dz$, one has for all $y$ and all $s'<s''$
$$G_\lambda(s'',y)-G_\lambda(s',y)\le\int_{s'}^{s''}M(\rho_\lambda(s,\cdot))(y)\,ds .\tag{0.2}$$

In words, mass has to get from the left of $0$ to the right of $-L$, and the current to the right is at most $M$. Put $L^*=\inf\{L\ge0:\mathcal A_L\neq\emptyset\}$.

**Theorem 1.** The limit $\lim_{n\to\infty}c_n$ exists. It is finite and equals $L^*/2$, and the infimum $L^*$ is attained.

**Theorem 2.** (a) The limit is the same if the controls are restricted to $0\le u_j\le1$. (b) Let $T_n^\varepsilon$ be the infimum of the times at which $|x_n(T)|^2\ge1-\varepsilon$ can be reached. Then
$$\lim_{\varepsilon\to0}\liminf_{n\to\infty}\frac{T^\varepsilon_n-n/2}{n^{1/3}}=\lim_{\varepsilon\to0}\limsup_{n\to\infty}\frac{T^\varepsilon_n-n/2}{n^{1/3}}=\lim_{n\to\infty}c_n .$$

Zhang and Cui proved $31/100\le\liminf c_n\le\limsup c_n<C_0=\frac34(4\pi^2/3)^{1/3}$. With Theorem 1 this gives $31/100\le\lim c_n<C_0$. Theorem 1 does not use their bounds. Theorem 2(b) uses only that $\lim c_n>0$, which follows from their lower bound.

**Plan.** Section 1 collects facts on the lattice. Section 2 proves $L^*\le2\liminf c_n$ by compactness. Sections 3 to 7 prove $\limsup c_n\le L/2$ for every $L$ with $\mathcal A_L\ne\emptyset$. The difficulty there is that a smoothed limit path has tails at all distances, while an exact transfer has to start from a compactly supported state. The solution has three parts. First, moving mass to the left in the moving frame costs nothing (Lemma 4). Second, the first and the last short piece of the limit path are thrown away and replaced by an explicit self-similar spreading packet. Third, in the middle the tails are cut at a front that moves with the group speed of the tail, on top of a second, exponentially small, self-similar packet.

**Constants.** $C,c>0$ are universal constants that may change from line to line. $C_\lambda$ may depend on $\lambda$ and on parameters fixed before $\lambda$.

---

## 1. Facts on the lattice

A *path* on an interval of times is a family $p(t)=(p_j(t))_{j\in\mathbb Z}$ of probability vectors with $p_j=0$ outside a finite set of sites that does not depend on $t$, absolutely continuous in $t$, and measurable currents $F_j(t)$ with
$$\dot p_j=F_{j-1}-F_j,\qquad |F_j|\le2\sqrt{p_jp_{j+1}}\qquad\text{for almost every }t .\tag{1.1}$$
A path is called *positive* if $F_j\ge0$ for all $j$. We also use nonnegative vectors of total mass different from one.

**Lemma 1 (controls and currents).** Let $n\ge1$. If a path on $[0,T]$ has $p(0)$ supported in $\{j\le0\}$ and $p(T)$ supported in $\{j\ge n\}$, then $T_n\le T$. If the path is positive, controls in $[0,1]$ suffice. Conversely every solution of (0.1) gives a path with $p_j=x_j^2$, $F_j=2u_jx_jx_{j+1}$, $p(0)=e_0$, $p(T)=e_n$.

*Proof.* The converse is a direct computation. For the first part collect the tails (Haselgrove, and Zhang and Cui, Section 5): $\hat p_0=\sum_{j\le0}p_j$, $\hat p_j=p_j$ for $0<j<n$, $\hat p_n=\sum_{j\ge n}p_j$, with the same $F_0,\ldots,F_{n-1}$ and all other currents zero. The equations hold, and the bounds hold because $\hat p_j\ge p_j$. Now $\hat p(0)=e_0$ and $\hat p(T)=e_n$. Put $x_j=\sqrt{\hat p_j}$ and $u_j=F_j/(2x_jx_{j+1})$, with $u_j=0$ where the denominator vanishes. Then $|u_j|\le1$. For $\epsilon>0$ the function $\sqrt{\hat p_j+\epsilon}$ has derivative at most $(|F_{j-1}|+|F_j|)/(2\sqrt{\hat p_j+\epsilon})\le x_{j-1}+x_{j+1}\le2$ in absolute value. Letting $\epsilon\to0$, $x_j$ is Lipschitz. Where $x_j>0$ the equation (0.1) follows from division by $2x_j$. On the set $\{x_j=0\}$ the derivative of $x_j$ is zero almost everywhere, and the right side of (0.1) is zero because $u_{j-1}=u_j=0$ there. $\square$

**Lemma 2 (operations).** (a) Sums with nonnegative coefficients of families satisfying (1.1) satisfy (1.1). (b) Translations by integers preserve (1.1). (c) If $(p,F)$ is a path on $[0,T]$, then $p^\sharp_j(t)=p_{-j}(T-t)$, $F^\sharp_j(t)=F_{-j-1}(T-t)$ is a path. (d) Paths can be concatenated if the states agree. (e) A state can rest, with $F=0$. All five operations preserve positivity.

*Proof.* (a) By the Cauchy-Schwarz inequality $\sum_ia_i\sqrt{p^i_jp^i_{j+1}}\le\sqrt{\sum_i a_ip^i_j}\sqrt{\sum_i a_ip^i_{j+1}}$. (c) $\dot p^\sharp_j=-(F_{-j-1}-F_{-j})=F_{-j}-F_{-j-1}=F^\sharp_{j-1}-F^\sharp_j$. The rest is clear. $\square$

By (c) and Lemma 1, or by collecting at an earlier site, $T_n\le T_{n'}$ for $n\le n'$.

**Lemma 3 (point transfers).** With $C_1=11$, for every integer $N\ge0$ there is a positive path from $e_0$ to $e_N$ of duration $\tau_N:=N/2+C_1(N^{1/3}+1)$.

*Proof.* This is the strip protocol of Zhang and Cui, Section 4. We include the argument. For $N=0$ rest. Let $N\ge1$, $\ell=\lceil N^{1/3}\rceil+2\ge3$, $\theta=\pi/\ell$, $v=\sin(2\theta)/\theta$ and $b_j(t)=\sin^2(\theta(j-vt))$. Since $\sin^2(x-\theta)-\sin^2(x+\theta)=-\sin(2x)\sin(2\theta)$, we have $\dot b_j=b_{j-1}-b_{j+1}$. Let $p_j=\frac{8}{3\ell}b_j^2$ for the sites with $0<j-vt<\ell$ and $p_j=0$ otherwise. The sum of $\sin^4$ over one period is $3\ell/8$, hence $\sum p_j=1$. At times when $vt$ is not an integer there are $\ell$ occupied sites $a,\ldots,a+\ell-1$, and $b_{a-1}=b_{a+\ell-1}$ by periodicity. Put $F_j=\frac{16}{3\ell}(b_jb_{j+1}-b_ab_{a+\ell-1})$ for $a\le j\le a+\ell-2$ and $F_j=0$ otherwise. Then $\dot p_j=F_{j-1}-F_j$, and $F_j\le2\sqrt{p_jp_{j+1}}$. For $F_j\ge0$ write $z=j-vt$, $z_a=a-vt\in(0,1)$, so that $z\in[z_a,z_a+\ell-2]$. We have
$$2\sin(\theta z)\sin(\theta(z+1))=\cos\theta-\cos(\theta(2z+1)),\qquad 2\sin(\theta z_a)\sin(\theta(1-z_a))=\cos(\theta(2z_a-1))-\cos\theta .$$
The first expression is smallest at an end of the interval, where $\cos(\theta(2z+1))$ equals $\cos(\theta(1+2z_a))$ or $\cos(\theta(3-2z_a))$. The first expression is at least the second, because $\cos(\theta(2z_a+1))+\cos(\theta(2z_a-1))=2\cos\theta\cos(2\theta z_a)\le2\cos\theta$ and $\cos(\theta(3-2z_a))+\cos(\theta(1-2z_a))=2\cos\theta\cos(2\theta(1-z_a))\le2\cos\theta$. Squaring gives $b_jb_{j+1}\ge b_ab_{a+\ell-1}$.

Start when the strip lies in $\{j\le0\}$ with right end $0$ and stop when its left end is $N$. The duration is $(N+\ell)/v$. All Taylor coefficients of $x/\sin x$ are nonnegative, so $(x/\sin x-1)/x^2$ increases on $(0,\pi)$. At $x=2\pi/3$ this gives $1/v\le\frac12(1+2\theta^2)$ for $\theta\le\pi/3$. Hence the duration is at most $\frac N2+\frac12\big(\ell+2\pi^2(N+\ell)/\ell^2\big)$. With $\ell\le N^{1/3}+3$ and $(N+\ell)/\ell^2\le N^{1/3}+1/3$ this is at most $N/2+11(N^{1/3}+1)$. Collect the tails at $0$ and $N$ as in Lemma 1, and rest for the remaining time. $\square$

For probability vectors $p,q$ on $\mathbb Z$ write $q\preceq p$ if $\sum_{i\ge k}q_i\le\sum_{i\ge k}p_i$ for all $k$.

**Lemma 4 (moving left is free).** Let $p,q$ have finite supports in an interval of length at most $N$, and let $q\preceq p$. Then there is a positive path of duration $\tau_N$ from $p$ to $q(\cdot-N)$.

*Proof.* The monotone coupling gives weights $\pi(i,i')\ge0$ with marginals $p$ and $q$ and $\pi(i,i')=0$ unless $i'\le i$. For each such pair $0\le i'+N-i\le N$. Lemma 3 and resting give a positive path from $e_i$ to $e_{i'+N}$ of duration $\tau_N$, since $\tau_N$ increases with $N$. Take the mixture of these paths with weights $\pi$ (Lemma 2(a)). $\square$

In a frame moving with speed $2$ the state $q$ is delayed by $2\tau_N-N=2C_1(N^{1/3}+1)$ only.

---

## 2. Compactness: $L^*\le2\liminf c_n$

**Elementary facts on $k_\lambda$.** All derivatives of $\operatorname{sech}^2$ are polynomials in $\tanh$ times $\operatorname{sech}^2$. Hence $|k_\lambda^{(i)}|\le C\lambda^ik_\lambda$ for $i\le6$ and $k_\lambda(y+v)\le Ck_\lambda(y)$ for $|v|\le2/\lambda$. If $\rho=\mu*k_\lambda$ with a probability measure $\mu$, then
$$|\partial_y^i\rho|\le C\lambda^i\rho\ (i\le6),\qquad \rho(y+v)\le C\rho(y)\ (|v|\le2/\lambda),\qquad |M(\rho)|\le C\lambda^2\rho,\qquad\rho\le C\lambda G,\quad \rho\le C\lambda(1-G),\tag{2.1}$$
where $G(y)=\int_y^\infty\rho$. The last two follow from $\rho(y)\le C\lambda\int_y^{y+1/\lambda}\rho$ and its mirror image. For $|\mu|<2\lambda$,
$$\int e^{\mu y}k_\lambda(y)\,dy=\frac{\pi\mu/(2\lambda)}{\sin(\pi\mu/(2\lambda))},\quad\text{which is at most }\pi/2\text{ for }|\mu|\le\lambda .\tag{2.2}$$
The Fourier transform of $k_\lambda$, $\frac{\pi\xi}{2\lambda}/\sinh\frac{\pi\xi}{2\lambda}$, has no zero.

**Lemma 5 (one step of coarse graining).** Let $(p,F)$ be a path on $[0,T]$, let $\eta\in(0,1]$, $z_j(t)=\eta(j-2t)$, $s=\eta^3t$, and
$$\rho(s,y)=\sum_jp_j(t)k_\lambda(y-z_j(t)),\qquad G(s,y)=\int_y^\infty\rho(s,z)\,dz .$$
Then for almost every $s$ and all $y$, $\partial_sG\le M(\rho)+C_\lambda\eta^2\rho$.

*Proof.* Let $K(y)=\int_y^\infty k_\lambda$, so $G=\sum_jp_jK(y-z_j)$. Since $\dot z_j=-2\eta$,
$$\eta^3\partial_sG=\sum_jF_j\kappa_j-2\eta\rho,\qquad \kappa_j=K(y-z_{j+1})-K(y-z_j)=\int_0^\eta k_\lambda(y-z_j-r)\,dr>0 .$$
Write $k_j=k_\lambda(y-z_j-\eta/2)$ and $k_j''=k_\lambda''(y-z_j-\eta/2)$. Taylor expansion at the midpoint and (2.1) give $\kappa_j=\eta k_j+\frac{\eta^3}{24}k_j''+O_\lambda(\eta^5)k_j$. Put $\Delta_j=\sqrt{p_{j+1}}-\sqrt{p_j}$ and $\rho_\pm=\rho(y\pm\eta/2)$. Then $\rho_-=\sum_jp_jk_j$ and $\rho_+=\sum_jp_{j+1}k_j$, and the same holds with $k''$ and $\rho''$. Using $F_j\le2\sqrt{p_jp_{j+1}}=p_j+p_{j+1}-\Delta_j^2$,
$$\sum_jF_j\kappa_j\le\eta(\rho_++\rho_-)+\frac{\eta^3}{24}(\rho''_++\rho''_-)+C_\lambda\eta^5\rho-(1-C_\lambda\eta^2)\,\eta D,\qquad D=\sum_j\Delta_j^2k_j .$$
By Cauchy-Schwarz, $(\rho_+-\rho_-)^2=\big(\sum_j\Delta_j(\sqrt{p_{j+1}}+\sqrt{p_j})k_j\big)^2\le D\cdot2(\rho_++\rho_-)$. Taylor expansion gives
$$\rho_++\rho_-=2\rho+\tfrac{\eta^2}4\rho''+O_\lambda(\eta^4)\rho,\qquad D\ge\frac{(\rho_+-\rho_-)^2}{2(\rho_++\rho_-)}\ge\eta^2\frac{(\rho')^2}{4\rho}-C_\lambda\eta^4\rho .$$
Also $D\le2(\rho_++\rho_-)\le C_\lambda\rho$. If $1-C_\lambda\eta^2\geq 0$ we insert the lower bound for $D$ and get
$$\eta^3\partial_sG\le\eta^3\Big(\tfrac14+\tfrac1{12}\Big)\rho''-\eta^3\frac{(\rho')^2}{4\rho}+C_\lambda\eta^5\rho=\eta^3M(\rho)+C_\lambda\eta^5\rho .$$
If $1-C_\lambda\eta^2<0$, then $\eta$ is bounded below by a constant depending on $\lambda$, and the claim follows with a larger $C_\lambda$ from $\sum_jF_j\kappa_j\le C_\lambda\rho$. $\square$

**Lemma 6 (compactness).** Let $n_i\to\infty$, $\varepsilon_i\in[0,1)$, $\varepsilon_i\to0$. Let $(p^i,F^i)$ be paths on $[0,T_i]$ with $p^i(0)=e_0$ and $\sum_{j\ge n_i}p^i_j(T_i)\ge1-\varepsilon_i$, where $T_i=n_i/2+\gamma_in_i^{1/3}$, $\gamma_i\ge0$ and $\gamma_i\to\gamma<\infty$. Then $\mathcal A_{2\gamma}\ne\emptyset$.

*Proof.* Take $\eta_i=n_i^{-1/3}$ in Lemma 5, so that $s$ runs through $[0,S_i]$ with $S_i=T_i/n_i\ge1/2$ and $S_i\to1/2$. At $s=0$ the coarse measure $\mu^i_s=\sum_jp^i_j\delta_{z_j}$ is $\delta_0$. At $s=S_i$ it has mass at least $1-\varepsilon_i$ in $[-2\gamma_i,\infty)$, because $z_{n_i}(T_i)=-2\gamma_i$. Write $\rho^i_\lambda,G^i_\lambda$ for the functions of Lemma 5.

*Tightness.* By Lemma 5 and (2.1), $\partial_sG^i_\lambda\le C_\lambda\rho^i_\lambda\le C_\lambda G^i_\lambda$ and $-\partial_s(1-G^i_\lambda)=\partial_sG^i_\lambda\le C_\lambda(1-G^i_\lambda)$. By Gronwall's inequality, for $s\le S_i$,
$$G^i_\lambda(s,y)\le e^{C_\lambda s}G^i_\lambda(0,y),\qquad 1-G^i_\lambda(s,y)\le e^{C_\lambda(S_i-s)}\big(1-G^i_\lambda(S_i,y)\big).\tag{2.3}$$
The first right side tends to $0$ as $y\to\infty$, uniformly in $i$ and $s$. In the second one, $1-G^i_\lambda(S_i,y)\le\varepsilon_i+\int_{-\infty}^{y+2\gamma_i}k_\lambda$. So for every $s$ the sequence $\mu^i_s$, $i\to\infty$, is tight (use $\lambda=1$).

*Convergence.* For $\lambda=1$ the functions $s\mapsto G^i_1(s,y)-Cs$ are nonincreasing and bounded on $[0,1/2]$. By Helly's theorem and a diagonal argument there is a subsequence such that $G^i_1(s,y)$ converges for all $s\in[0,1/2]$ and all rational $y$. For fixed $s$, any two weak limit points $\mu,\mu'$ of $\mu^i_s$ satisfy $\mu*k_1=\mu'*k_1$, hence $\mu=\mu'$ because the Fourier transform of $k_1$ has no zero. So $\mu^i_s$ converges weakly to a probability measure $\mu_s$ for every $s\in[0,1/2]$, along one subsequence. Limits of Borel families are Borel.

*The limit is in the class.* For every $\lambda$, weak convergence gives $\partial_y^k\rho^i_\lambda(s,y)\to\partial^k_y\rho_\lambda(s,y)$ and $G^i_\lambda(s,y)\to G_\lambda(s,y)$ for all $s,y$, with $\rho_\lambda>0$. Integrate Lemma 5 from $s'$ to $s''$. Since $|M(\rho^i_\lambda)|\le C_\lambda$, dominated convergence yields (0.2). Clearly $\mu_0=\delta_0$. By (2.3) with $s=1/2$ and $S_i\to1/2$, $1-G_\lambda(1/2,y)\le\int_{-\infty}^{y+2\gamma}k_\lambda$ for all $y$ and $\lambda$. For $\lambda\to\infty$ this gives $\mu_{1/2}((-\infty,y))=0$ for $y<-2\gamma$. $\square$

**Corollary 7.** $\liminf c_n$ is finite and $\mathcal A_{2\liminf c_n}\ne\emptyset$. In particular $L^*\le2\liminf c_n<\infty$.

*Proof.* By Lemmas 1 and 3, $c_n\le C$. By (1.1), $\frac{d}{dt}\sum jp_j=\sum F_j\le\sum(p_j+p_{j+1})=2$, so $T_n\ge n/2$ and $c_n\ge0$. Choose $n_i$ with $c_{n_i}\to\liminf c_n$ and paths with $T_i\le T_{n_i}+1$. Apply Lemma 6 with $\varepsilon_i=0$. $\square$

**Lemma 8 (tails of the class).** Let $(\mu_s)\in\mathcal A_L$. For all $\mu>0$ and $s\in[0,1/2]$
$$\int e^{\mu y}\,d\mu_s\le e^{\mu^3s/12},\qquad\int e^{-\mu(y+L)}\,d\mu_s\le e^{\mu^3(1/2-s)/12} .$$

*Proof.* Take $\lambda>\mu$ and write $\rho=\rho_\lambda$, $G=G_\lambda$. By (0.2) and (2.1), $G(s,y)\le G(0,y)+C_\lambda\int_0^sG(r,y)dr$, so $G(s,y)\le e^{C_\lambda s}G(0,y)$. Since $\mu_0$ lives on $(-\infty,0]$ and $\mu<2\lambda$, $E(s)=\int e^{\mu y}\rho(s,y)dy=\mu\int e^{\mu y}G(s,y)dy$ is finite and bounded in $s$. Multiply (0.2) for $s'=0$ by $\mu e^{\mu y}$ and integrate. Two integrations by parts give $\int e^{\mu y}\rho''=\mu^2\int e^{\mu y}\rho$. Cauchy-Schwarz gives $\mu^2\big(\int e^{\mu y}\rho\big)^2=\big(\int e^{\mu y}\rho'\big)^2\le\int e^{\mu y}\frac{(\rho')^2}{\rho}\int e^{\mu y}\rho$. So $\int e^{\mu y}M(\rho)\,dy\le(\frac{\mu^2}3-\frac{\mu^2}4)\int e^{\mu y}\rho\,dy$ and
$$E(s)\le E(0)+\frac{\mu^3}{12}\int_0^sE(r)\,dr,\qquad\text{hence}\qquad E(s)\le E(0)e^{\mu^3s/12}.$$
$E(s)$ is $\int e^{\mu y}d\mu_s$ times the factor (2.2), which cancels, and $\int e^{\mu y}d\mu_0\le1$. The second bound follows from the first applied to the mirrored family below. $\square$

**Mirror symmetry.** For $(\mu_s)\in\mathcal A_L$ let $\mu^\sharp_s$ be the image of $\mu_{1/2-s}$ under $y\mapsto-y-L$. Then $(\mu^\sharp_s)\in\mathcal A_L$. Indeed $G^\sharp_\lambda(s,y)=1-G_\lambda(1/2-s,-y-L)$, so increments of $G^\sharp_\lambda$ in $s$ equal increments of $G_\lambda$ over the reflected time interval, and $M$ commutes with reflections.

---

## 3. A self-similar packet with an optimal tail

**The profile.** For $\zeta>-15$ let $q=q(\zeta)>0$ be the solution of $q-15q^{-1/2}=\zeta$. The left side increases in $q$, so $q$ is smooth and increasing. At $q=1$ the left side is $-14$, and at $q=0.89$ it is below $-15$, so $q>0.89$. For $\zeta_1\ge64$ define on $(-15,\zeta_1)$
$$\varphi(\zeta)=\frac1Z\Big(\frac{\zeta_1-\zeta}{\zeta_1+15}\Big)^6(\zeta+15)^6\,q^{-15}\,e^{-\frac43q^{3/2}},\qquad \varphi=0\text{ elsewhere},\qquad\int\varphi=1,$$
and $\Gamma(\zeta)=\int_\zeta^\infty\varphi$.

**Lemma 9.** Let $\zeta_1\ge64$.

(i) On $(-15,\zeta_1)$: $\ M(\varphi)-\frac\zeta3\varphi\ \ge\ \frac53q^{-1/2}\varphi$.

(ii) For $\zeta\ge0$: $\ \varphi\le Ce^{-\frac43\zeta^{3/2}}$ and $\Gamma\le Ce^{-\frac43\zeta^{3/2}}$.

(iii) For $0\le\zeta\le\zeta_1-1$: $\ \varphi\ge c(1+\zeta)^{-15}\big(\frac{\zeta_1-\zeta}{\zeta_1}\big)^6e^{-\frac43\zeta^{3/2}}$. For $0\le\zeta\le\zeta_1/2$: $\ \Gamma\ge c(1+\zeta)^{-16}e^{-\frac43\zeta^{3/2}}$.

The constants do not depend on $\zeta_1$.

*Proof.* (i) Let $u=\zeta+15$, $d=\zeta_1-\zeta$. From $d\zeta/dq=1+\frac{15}2q^{-3/2}$,
$$\frac{d}{d\zeta}\Big(-\frac43q^{3/2}-15\ln q\Big)=-2\sqrt q\,\Big(1+\tfrac{15}2q^{-3/2}\Big)\frac{dq}{d\zeta}=-2\sqrt q .$$
So $a:=\varphi'/\varphi=\frac6u-\frac6d-2\sqrt q$. Since $M(\varphi)/\varphi=\frac{a'}3+\frac{a^2}{12}$, we need $R:=a'+\frac{a^2}4-\zeta\ge5q^{-1/2}$. With $q'=dq/d\zeta\in(0,1)$ and $q-\zeta=15q^{-1/2}$, expansion of the square gives
$$R=(15-q')q^{-1/2}+\frac3{u^2}-\frac{6\sqrt q}u+\frac3{d^2}+\frac{6\sqrt q}d-\frac{18}{ud}.$$
*Case $q\ge1$.* Then $u=q+15(1-q^{-1/2})\ge q$, so $6\sqrt q/u\le6q^{-1/2}$ and $R\ge8q^{-1/2}+\frac6d(\sqrt q-\frac3u)$. If $q\ge3^{2/3}$ the last bracket is at least $\sqrt q-3/q\ge0$. If $1\le q<3^{2/3}<2.1$, then $\zeta<2.1$, $d>61$ and the last term is at least $-\frac{12}{61}>-0.2$, while $3q^{-1/2}>2$. In both cases $R\ge5q^{-1/2}$. *Case $0.89<q<1$.* Then $\zeta<0$, $d\ge64$, and
$$\frac3{u^2}-\frac{6\sqrt q}u-\frac{18}{ud}\ge\frac3{u^2}-\frac{6.3}u\ge-\frac{6.3^2}{12}>-3.4,$$
so $R\ge14q^{-1/2}-3.4\ge5q^{-1/2}$.

(ii), (iii) $Z\le\int_{-15}^\infty(\zeta+15)^6q^{-15}e^{-\frac43q^{3/2}}d\zeta<\infty$, and $Z$ is at least the integral over $[0,1]$, where the first factor is at least $(63/79)^6$. So $c\le Z\le C$. For $\zeta\ge0$ we have $q\ge\zeta$ and $q\ge q(0)=15^{2/3}>6$, so $(\zeta+15)^6q^{-15}\le C$ and the bound on $\varphi$ in (ii) follows. For $\Gamma$ use $x^{3/2}\ge\zeta^{3/2}+(x-\zeta)^{3/2}$ for $x\ge\zeta$. For (iii), convexity of $x^{3/2}$ gives $q^{3/2}-\zeta^{3/2}\le\frac32\sqrt q\,(q-\zeta)=\frac{45}2$, and $q\le\zeta+7$. This gives the lower bound for $\varphi$. Integrate it over $[\zeta,\zeta+x]$ with $x=(1+\zeta)^{-1/2}\leq 1$, where $(\zeta+x)^{3/2}\le\zeta^{3/2}+\frac32x(1+\zeta)^{1/2}=\zeta^{3/2}+\frac32$. $\square$

**The packet.** For $S>0$ put $U(S,y)=S^{-1/3}\varphi(yS^{-1/3})$. Its right mass is $\int_y^\infty U=\Gamma(yS^{-1/3})$, with $S$-derivative $\frac{\zeta}{3S}U$ at $\zeta=yS^{-1/3}$. Since $M(U)=S^{-1}\cdot S^{-1/3}M(\varphi)(\zeta)$, Lemma 9(i) says
$$\partial_S\int_y^\infty U\ \le\ M(U)-\frac{5}{3S\sqrt{q(\zeta)}}\,U\qquad\text{inside the support}.\tag{3.1}$$

---

## 4. From densities to the fine lattice

Let $W$ be large, $h=1/W$. For a density $f(s,y)$ with right mass $G^f$ let
$$P_i(t)=\int_{(i-X(t))h}^{(i+1-X(t))h}f(s,y)\,dy,\qquad s=s_a+t/W^3,\quad X(t)=X_a+2t,\qquad i\in\mathbb Z .\tag{4.1}$$
The current through the cut between $i$ and $i+1$ is the time derivative of the mass to the right of $y=(i+1-X)h$. As $\dot y=-2h$ and $\dot s=h^3$, it is
$$F=2hf(s,y)+h^3\partial_sG^f(s,y).\tag{4.2}$$
Let $P_-[f]=\int_{y-h}^yf$, $P_+[f]=\int_y^{y+h}f$. The conditions (1.1) hold if $|F|\le2\sqrt{P_-P_+}$ at every cut. By Lemma 2(a) it is enough to split $f$ and $F$ into finitely many nonnegative parts and to compare the sums.

**Lemma 10.** (a) Suppose $f>0$ on $[y-h,y+h]$ and $|\partial^i_yf|\le Kf(y)$ there for $i\le4$. Then for $h\le h_0(K)$: $\ 2\sqrt{P_-P_+}\ge2hf+h^3M(f)-C(K)h^5f$ at $y$.

(b) Suppose $g\ge0$ is $C^2$ on $[y-r-h,y+r+h]$, with $h\leq r$, $|g|\le K_0$ and $|g''|\le K_2$ there. Put $K=K_2+2K_0/r^2$. Then $2\sqrt{P_-[g]P_+[g]}\ge2hg(y)-Kh^3$.

(c) Suppose $g(z)=z^6e^{A(z)}$ for $0<z\le r$ and $g(z)=0$ for $z\le0$, with $|A'|,|A''|\le K$. There is $D_0=D_0(K,r)>0$ such that for $0<z\le D_0$ and $0<h\le D_0$, with $D=\max(z,h)$, the masses at the cut $z$ satisfy $2\sqrt{P_-P_+}\ge2hg(z)\big(1+\frac{h^2}{6D^2}\big)$.

*Proof.* (a) $P_\pm=hf\pm\frac{h^2}2f'+\frac{h^3}6f''\pm\frac{h^4}{24}f'''+O(h^5f)$, so $P_-P_+=h^2f^2+h^4\big(\frac{ff''}3-\frac{(f')^2}4\big)+O(h^6f^2)$. Take the square root.

(b) First, $|g'|^2\le2gK$ on $[y-h,y+h]$. At such a point $x$, for $0<v\le r$ and a suitable sign, $0\le g(x\pm v)\le g(x)-|g'(x)|v+\frac K2v^2$. If $g(x)>0$ take $v=\sqrt{2g(x)/K}\le r$. If $g(x)=0$ let $v\to0$. So $\sqrt g$ is Lipschitz with constant $\sqrt{K/2}$. Next $P_-+P_+=\int_0^h(g(y+v)+g(y-v))dv\ge2hg(y)-\frac{h^3}3K$. By the triangle inequality in $L^2(0,h)$, $(\sqrt{P_+}-\sqrt{P_-})^2\le\int_0^h(\sqrt{g(y+v)}-\sqrt{g(y-v)})^2dv\le\int_0^h4v^2\frac K2dv=\frac{2h^3}3K$. Now use $2\sqrt{P_-P_+}=P_-+P_+-(\sqrt{P_+}-\sqrt{P_-})^2$.

(c) *Pure power.* Let $A=0$ and $\varrho=z/h$. Then $P_-P_+/(hg)^2=\Pi(\varrho)=\frac{(\varrho^7-(\varrho-1)_+^7)((\varrho+1)^7-\varrho^7)}{49\varrho^{12}}$. For $\varrho\ge1$ the numerator is
$$49\varrho^{12}+49\varrho^{10}+49\varrho^8-35\varrho^6+21\varrho^4-7\varrho^2+1\ge49\varrho^{12}+49\varrho^{10}.$$
For $\varrho\le1$, $\Pi=\frac1{49}\big((1+\varrho)^7\varrho^{-5}-\varrho^2\big)$ decreases in $\varrho$, so $\Pi\ge\Pi(1)=127/49>2$. Hence $\Pi\ge1+h^2/D^2$ in all cases.

*General case.* Let $b=A'(z)$. On $|x-z|\le h$ with $0<x\leq r$, $A(x)\ge A(z)+b(x-z)-\frac K2h^2$. With $e^x\ge1+x$,
$$P_-P_+\ge e^{2A(z)-Kh^2}\int_0^h\!\!\int_0^h(z-v)_+^6(z+v')^6\big(1+b(v'-v)\big)dv\,dv'=e^{2A(z)-Kh^2}I_-I_+\big(1+b(m_+-m_-)\big),$$
where $I_\pm$ are the pure masses and $m_\pm\in[0,h]$ are the means of $v$ under the two weights. If $z\ge2h$, a weight on $[0,h]$ whose maximum is at most $1+\epsilon$ times its minimum has a mean within $\epsilon h$ of $h/2$. The two weights have $\epsilon\le(1+h/z)^6-1\le21h/z$ and $\epsilon\le(1-h/z)^{-6}-1\le126h/z$. So $|m_+-m_-|\le147h^2/z$. If $z<2h$, $|m_+-m_-|\le h\le2h^2/D$. Therefore
$$\frac{P_-P_+}{(hg)^2}\ge\Big(1-Kh^2-\frac{147Kh^2}D\Big)\Big(1+\frac{h^2}{D^2}\Big)\ge1+\frac{h^2}{D^2}\big(1-2KD^2-294KD\big)\ge1+\frac{h^2}{2D^2}$$
for $D\le D_0$. Finally $\sqrt{1+x}\ge1+x/3$ for $0\le x\le1$. $\square$

**Corollary 11 (the packet on the lattice).** Let $0<S_a<S_b$ and $\zeta_1\ge64$ be fixed. For $h$ small enough the cell masses (4.1) of $U$ with $s=S\in[S_a,S_b]$ form a positive path, for every offset $X_a$. Moreover at every cut, $2\sqrt{P_-P_+}\ge F+\frac{h^3}2\cdot\frac{5}{3S\sqrt{q}}U$ if the cut has $\zeta\in[0,\zeta_1-1]$.

*Proof.* By (4.2), $F=2hU(1+\frac{h^2\zeta}{6S})$, which is nonnegative for small $h$ because $\zeta\geq-15$. Near each end of its support $U$ has the form of Lemma 10(c) in the distance $z$ to that end, with $r$ and $K$ uniform for $S\in[S_a,S_b]$. By symmetry the lemma applies at both ends. It gives $2\sqrt{P_-P_+}\ge2hU(1+\frac{h^2}{6D^2})\ge F$ for cuts at distance at most $D_1$, if $D_1\le D_0$ and $D_1^{-2}\ge\sup|\zeta|/S$, and $h\leq D_1$. At all other cuts in the support $|\partial_y^iU|\le KU$ on $[y-h,y+h]$ with a uniform $K$ when $h\le D_1/2$. Lemma 10(a) and (3.1) give $2\sqrt{P_-P_+}\ge F+h^3\big(\frac{5}{3S\sqrt q}-Ch^2\big)U$, which is at least $F+\frac{h^3}{2}\frac{5}{3S\sqrt q}U$ for small $h$. The cuts with $\zeta\in[0,\zeta_1-1]$ are of this second type once $D_1<S_a^{1/3}$. At cuts outside the support $F=0$. $\square$

---

## 5. Parameters and the smoothed input path

Let $(\mu_s)\in\mathcal A_L$. We shall prove $\limsup c_n\le L/2$. Parameters are fixed in this order.

* $R_0\ge17$ is a large universal constant, chosen in Lemma 13.
* $0<s_0<1/8$ is arbitrary. It tends to zero at the very end. Put $\delta=R_0s_0^{1/3}$.
* $\lambda$ is large, depending on $s_0$ and $L$. Put $\zeta_1=\lambda^2+10$ in the profile $\varphi$, and
$$y_R=\tfrac14\lambda^2s_0,\qquad\kappa=\exp\big(-\tfrac16\lambda^3s_0-\tfrac12\lambda\delta\big),\qquad\varpi=\min(s_0,\lambda^{-3}).$$
* $W=1/h$ is large, depending on all the other parameters.

**Input density.** For $s\in[s_0,\frac12-s_0]$ let
$$\rho(s,y)=\frac1\varpi\int_{-\varpi/2}^{\varpi/2}(\mu_{s+r}*k_\lambda)(y+\delta+s_0s)\,dr,\qquad G(s,y)=\int_y^\infty\rho(s,z)dz .$$

**Lemma 12.** (a) $\rho$ is a convolution of a probability measure with $k_\lambda$, so (2.1) holds. It is continuous in $(s,y)$ and positive.

(b) $G$ is Lipschitz in $s$. There is a countable set of $s$ outside of which $G(\cdot,y)$ is differentiable in $s$ for all $y$, and there
$$-C_\lambda\le\partial_sG\le M(\rho)-s_0\rho .$$

(c) For $0<\mu\le\lambda$: $\ G(s,y)\le2\exp\big(-\mu(y+\delta)+\frac{\mu^3s}{12}\big)$.

(d) Let $L'=L+2\delta+\frac{s_0}2$. The density built from the mirrored family $\mu^\sharp$ is $\rho^\sharp(s,y)=\rho(\frac12-s,-y-L')$.

*Proof.* (a) is clear, continuity in $s$ comes from the average. (b) By (0.2) and (2.1), $s\mapsto G_\lambda(s,y)-C_\lambda s$ is nonincreasing, so $G_\lambda(\cdot,y)$ has at most countably many discontinuities. The functions $G_\lambda(s,\cdot)$ are Lipschitz uniformly in $s$. So outside a countable set $\mathcal N$ of times $G_\lambda(\cdot,y)$ is continuous for all $y$ (consider rational $y$ first). Let $\bar G(s,y)=\frac1\varpi\int_{-\varpi/2}^{\varpi/2}G_\lambda(s+r,y)dr$ and let $\bar\rho=-\partial_y\bar G$. If $s\pm\frac\varpi2\notin\mathcal N$, then
$$\partial_s\bar G=\frac1\varpi\Big(G_\lambda(s+\tfrac\varpi2,y)-G_\lambda(s-\tfrac\varpi2,y)\Big)\le\frac1\varpi\int_{-\varpi/2}^{\varpi/2}M(\rho_\lambda(s+r,\cdot))(y)\,dr\le M(\bar\rho)(y).$$
The last step is Jensen's inequality, because $(\rho,\rho')\mapsto(\rho')^2/\rho$ is convex on $\rho>0$ and $\rho''$ enters linearly. Also $|\partial_s\bar G|\le1/\varpi$. The shift adds $-s_0\rho$, since $G(s,y)=\bar G(s,y+\delta+s_0s)$. This function is differentiable in $(s,y)$ jointly at these $s$, because $\partial_y\bar G$ is continuous. (c) By Lemma 8 and (2.2), $\int e^{\mu(y+\delta+s_0s)}\rho\,dy\le\frac\pi2\exp(\frac{\mu^3}{12}(s+\frac\varpi2))\le\frac\pi2e^{1/24}e^{\mu^3s/12}\le2e^{\mu^3s/12}$. Use Markov's inequality and $s_0s\ge0$. (d) By definition $\rho^\sharp(s,y)=\frac1\varpi\int(\mu_{1/2-s-r}*k_\lambda)(-(y+\delta+s_0s)-L)dr$, and $-(y+\delta+s_0s)-L=(-y-L')+\delta+s_0(\frac12-s)$. $\square$

---

## 6. The middle phase

Let $w(x)=140x^3(1-x)^3$ on $[0,1]$, zero elsewhere, and $\chi(x)=1-\int_{-\infty}^xw$. So $\chi=1$ for $x\le0$, $\chi=0$ for $x\ge1$, and both are $C^2$. For $s\in[s_0,\frac12-s_0]$ put
$$\sigma=s-s_0+\lambda^{-3},\qquad B(s)=y_R+\frac1\lambda+\frac{\lambda^2\sigma}4,\qquad X_R=\chi(\lambda(y-B)),\qquad w_R=\lambda w(\lambda(y-B)-1),$$
$$\beta_R(s)=\int\rho(1-X_R)\,dy,\qquad U_R(s,y)=U(\sigma,y-y_R).$$
Define $X_L,w_L,\beta_L,U_L$ as the mirror images: apply the same definitions to $\rho^\sharp$ and substitute $(s,y)\to(\frac12-s,-y-L')$. The state of the middle phase is
$$f=(1-2\kappa)\,g+\kappa U_R+\kappa U_L,\qquad g=\rho X_RX_L+\beta_Rw_R+\beta_Lw_L .$$

The regions of the right cut lie in $y\ge y_R$ and those of the left cut in $y\le-L'-y_R$. Hence $1-X_RX_L=(1-X_R)+(1-X_L)$ and $f$ is a probability density. It has compact support. The construction is mirror symmetric: the construction for $\mu^\sharp$ gives $f^\sharp(s,y)=f(\frac12-s,-y-L')$. The supports of $U_R$ and $U_L$ satisfy $\operatorname{supp}U_R\subset[y_R-15,\infty)$ and $\operatorname{supp}U_L\subset(-\infty,-L'-y_R+15]$, as $\sigma\le1$. We take $\lambda$ so large that $y_R\ge40$.

**Proposition 12'.** If $\lambda\ge\lambda_0(s_0,L)$ and then $h\le h_0$, the cell masses (4.1) of $f$, $s_a=s_0$, form a positive path for $s\in[s_0,\frac12-s_0]$ and any offset.

*Proof.* Let $H(s,y)=\int_y^\infty g$. By Corollary 11 the parts $\kappa U_R$, $\kappa U_L$ satisfy (1.1) with nonnegative currents.

*Between the cuts.* Let $y$ be in the interval from $\frac1\lambda$ to the right of the left cut position to $B-\frac1\lambda$. There $g=\rho$ on $[y-h,y+h]$ and $H=G$. By Lemma 10(a) with (2.1), and Lemma 12(b),
$$2\sqrt{P_-[g]P_+[g]}\ge2h\rho+h^3M(\rho)-C_\lambda h^5\rho\ge2h\rho+h^3\partial_sG+h^3(s_0-C_\lambda h^2)\rho .$$
So the upper bound holds for small $h$. On this compact set of $(s,y)$ the function $\rho$ is bounded below by a positive constant, hence $2h\rho+h^3\partial_sG\ge2h\rho-C_\lambda h^3\ge0$ for small $h$.

*At the right cut.* Let $y\ge B-\frac1\lambda$. Put
$$E(s)=\exp\big(-\tfrac16\lambda^3s_0-\lambda\delta-\tfrac16\lambda^3\sigma\big).$$
Since $s\le s_0+\sigma$ and $\lambda B=\frac14\lambda^3s_0+1+\frac14\lambda^3\sigma$, Lemma 12(c) with $\mu=\lambda$ gives $G(s,y)\le CE$ for $y\ge B-\frac3\lambda$. By (2.1), $|\partial_y^i\rho|\le C\lambda^{i+1}E$ there. Also $\beta_R\le G(s,B)\le CE$. Hence
$$|\partial_y^ig|\le C\lambda^{i+1}E\qquad(y\ge B-\tfrac3\lambda,\ i=0,1,2).\tag{6.1}$$

*Claim:* $\partial_sH\le C\lambda^3E$ for $y\ge B-\frac1\lambda$. For $y\le B$ we have $H=G$ and $\partial_sG\le M(\rho)\le C\lambda^2\rho\le C\lambda^3E$. In general, integration by parts with $\partial_s\rho=-\partial_y\partial_sG$ (in integrated form) gives
$$\beta_R'=-\int\partial_sG\,\partial_yX_R\,dy-\int\rho\,\partial_sX_R\,dy,$$
and, with $W_R(y)=\int_y^\infty w_R$,
$$\partial_sH=X_R\,\partial_sG+\int_y^\infty\partial_sG\,\partial_zX_R\,dz+\int_y^\infty\rho\,\partial_sX_R\,dz+\beta_R'W_R+\beta_R\,\partial_sW_R .$$
Here $\partial_yX_R\le0$ and $\partial_sX_R=-\lambda B'\chi'\ge0$. For $B\le y\le B+\frac1\lambda$, $W_R=1$ and $\partial_sW_R=0$, so
$$\partial_sH=X_R\,\partial_sG+\int_{-\infty}^y\partial_sG\,|\partial_zX_R|\,dz-\int_{-\infty}^y\rho\,\partial_sX_R\,dz .$$
The last term is not positive. Since $\partial_sG\le C\lambda^3E$ on the support of $\partial_zX_R$ and $\int|\partial_zX_R|=1$, the claim holds. For $y\ge B+\frac1\lambda$ the terms with $X_R$ vanish and $\partial_sH=\beta_R'W_R+\beta_RB'w_R$. The formula for $\beta_R'$ gives $\beta_R'\le C\lambda^3E$, and $\beta_RB'w_R\le CE\cdot\lambda^2\cdot\lambda$. This proves the claim. The point is that only the upper bound of $\partial_sG$ enters. By the lower bound in Lemma 12(b) the same formulas give $\partial_sH\ge-C_\lambda$.

*The second packet dominates.* Let $B-\frac1\lambda\le y\le B+\frac3\lambda$. Then $y-y_R=\frac{\lambda^2\sigma}4+v$ with $0\le v\le\frac4\lambda$. The function $x\mapsto\frac43x^{3/2}\sigma^{-1/2}$ has first derivative $\lambda$ at $x=\lambda^2\sigma/4$ and second derivative $(x\sigma)^{-1/2}\le\frac2{\lambda\sigma}$ for $x\ge\lambda^2\sigma/4$. As $\sigma\ge\lambda^{-3}$,
$$\frac43\frac{(y-y_R)^{3/2}}{\sigma^{1/2}}\le\frac{\lambda^3\sigma}6+\lambda v+\frac{v^2}{\lambda\sigma}\le\frac{\lambda^3\sigma}6+20 .$$
The variable $\zeta=(y-y_R)\sigma^{-1/3}$ satisfies $0\le\zeta\le\frac{\lambda^2}4+4\le\frac{\zeta_1}{2}$. By Lemma 9(iii), $U_R\ge c\lambda^{-30}e^{-\lambda^3\sigma/6}$ (we used $\sigma\le1$). Hence
$$\kappa U_R\ge c\lambda^{-30}e^{\lambda\delta/2}E .\tag{6.2}$$

*Conclusion at the right cut.* For $B-\frac1\lambda\le y\le B+\frac3\lambda$ apply Lemma 10(b) to $g$ with $r=\frac1\lambda$. By (6.1), $K\le C\lambda^3E$. So
$$2hg+h^3\partial_sH\le2\sqrt{P_-[g]P_+[g]}+C\lambda^3Eh^3 .$$
By Corollary 11 and $q\le\zeta+7\leq \lambda^2$, $2\sqrt{P_-[U_R]P_+[U_R]}$ exceeds the current of $U_R$ by at least $\frac{h^3}{2\lambda}U_R$. By (6.2), $\kappa\frac{1}{2\lambda}U_R\ge C\lambda^3E$ if $\lambda$ is large. This is the only place where $\lambda$ must be large compared with $1/\delta$. So the sum of the two currents is at most the sum of the two bounds, and by Lemma 2(a) the upper bound in (1.1) holds. The total current is at least $\kappa hU_R-C_\lambda h^3$, up to nonnegative terms, and $U_R$ is bounded below by a positive constant in this region, so it is nonnegative for small $h$. For $y>B+\frac3\lambda$, $g=0$ on the cells next to the cut and $H=0$, so only $U_R$ is present.

*At the left cut* the statement is the mirror image. Reflection and time reversal map (4.1) for $f^\sharp$ to (4.1) for $f$, with some other offset, by Lemma 2(c). $\square$

---

## 7. Start, end and conclusion

**Lemma 13 (the start packet dominates).** Let $S_2=(\delta/\zeta_1)^3$. If $R_0$ is a sufficiently large universal constant and $\lambda\ge\lambda_0(s_0,L)$, then
$$\int_y^\infty f(s_0,z)\,dz\le\int_y^\infty U(s_0+S_2,z)\,dz\qquad\text{for all }y .$$

*Proof.* Write $\Gamma_A(y)$ for the right side and $\zeta=ys_0^{-1/3}$. For large $\lambda$, $S_2/s_0=(R_0/\zeta_1)^3$ is so small that $(s_0+S_2)^{1/3}\le\frac{16}{15}s_0^{1/3}$. For $y\ge0$, $\Gamma_A(y)\ge\Gamma(\zeta)$. The support of $f(s_0,\cdot)$ lies in $y\le y_R+\zeta_1/\lambda$, because $\sigma=\lambda^{-3}$ at $s=s_0$ and $B(s_0)+\frac2\lambda<y_R+\frac{\zeta_1}{\lambda}$. In this range $\zeta\le\zeta_1/2$ for large $\lambda$, as $s_0^{2/3}\le\frac14$. So by Lemma 9(iii), with a universal $c_3>0$,
$$\Gamma_A(y)\ge c_3(1+\zeta)^{-16}e^{-\frac43\zeta^{3/2}}\qquad(0\le y\le y_R+\zeta_1/\lambda).\tag{7.1}$$

*(0)* For $y\le-15(s_0+S_2)^{1/3}$, $\Gamma_A(y)=1$. From now on $y>-15(s_0+S_2)^{1/3}\geq-16s_0^{1/3}>-8$. There $U_L=0$ and, for $y\le B$, $H(s_0,y)=G(s_0,y)$. We show $H\le\frac12\Gamma_A$ and $\kappa\int_y^\infty U_R\le\frac12\Gamma_A$.

*(1) $y\le0$.* $\Gamma_A(y)\ge\Gamma_A(0)\ge c_3$. Lemma 12(c) with $\mu=s_0^{-1/3}\le\lambda$ gives $H\le2\exp(-(R_0-16)+\frac1{12})\le\frac{c_3}2$ for $R_0$ large. Also $\kappa\le\frac{c_3}2$.

*(2) $0\le y\le y_R$, the part $H$.* Take $x=\max(\zeta,1)$ and $\mu=2\sqrt x\,s_0^{-1/3}$ in Lemma 12(c). For $\zeta\le\frac14\lambda^2s_0^{2/3}$, which is $y\le y_R$, and $\lambda\geq 2s_0^{-1/3}$ this is allowed. The exponent is
$$-2\sqrt x(\zeta+R_0)+\tfrac23x^{3/2}\le-\tfrac43\zeta^{3/2}-2R_0\sqrt x+\tfrac23 .$$
For $\zeta\ge1$ this is an identity without the $\frac23$. For $\zeta<1$ it holds since $2\zeta\ge\frac43\zeta^{3/2}$. So $H\le2e^{2/3}e^{-2R_0\sqrt x}e^{-\frac43\zeta^{3/2}}\le\frac12c_3(1+\zeta)^{-16}e^{-\frac43\zeta^{3/2}}$ if $R_0$ is a large universal constant. This fixes $R_0$.

*(3) $y_R\le y\le B(s_0)+\frac2\lambda$, the part $H$.* Here $H(s_0,y)\le H(s_0,y_R)=G(s_0,y_R)\le2\exp(-\lambda y_R-\lambda\delta+\frac{\lambda^3s_0}{12})=2\exp(-\frac{\lambda^3s_0}6-\lambda\delta)$. Let $v=y-y_R\le\frac4\lambda$. For large $\lambda$, $y\le4y_R$ and
$$\tfrac43y^{3/2}s_0^{-1/2}\le\tfrac43y_R^{3/2}s_0^{-1/2}+2\sqrt{y/s_0}\,v\le\tfrac{\lambda^3s_0}6+2\lambda v\le\tfrac{\lambda^3s_0}6+8 .$$
By (7.1), $\Gamma_A(y)\ge c\,\lambda^{-32}e^{-\lambda^3s_0/6}$, which is at least $2H$ for large $\lambda$. For larger $y$, $H=0$.

*(4) The part $\kappa U_R$.* For $0\leq y\le y_R$, $\Gamma_A(y)\ge\Gamma_A(y_R)\ge c\lambda^{-32}e^{-\lambda^3s_0/6}\ge2\kappa$ for large $\lambda$. For $y=y_R+v$ with $0\le v\le\zeta_1/\lambda$, Lemma 9(ii) gives $\kappa\int_y^\infty U_R=\kappa\Gamma(\lambda v)\le C\kappa e^{-\frac43(\lambda v)^{3/2}}$. Let
$$\mathcal D(v)=\tfrac43\big((y_R+v)^{3/2}-y_R^{3/2}\big)s_0^{-1/2}-\tfrac43(\lambda v)^{3/2},\qquad\mathcal D'(v)=2\sqrt{(y_R+v)/s_0}-2\sqrt{\lambda^3v}.$$
If $\lambda^3\ge2/s_0$ and $v\ge\frac1{2\lambda}$, then $v(\lambda^3-\frac1{s_0})\ge\frac{\lambda^2}4=\frac{y_R}{s_0}$, so $\mathcal D'\le0$. For $v\le\frac1{2\lambda}$ and large $\lambda$, $\mathcal D(v)\le2\sqrt{4y_R/s_0}\,v\le1$. Hence $\mathcal D\le1$ throughout. By (7.1), $\Gamma_A(y)\ge c\lambda^{-32}e^{-\lambda^3s_0/6-1-\frac43(\lambda v)^{3/2}}\ge2\kappa\Gamma(\lambda v)$ for large $\lambda$, since $\kappa=e^{-\lambda^3s_0/6-\lambda\delta/2}$. $\square$

**Assembly.** Let $\tau>0$ be small and $N=\lceil2\tau W^3\rceil$. Let $W$ be large. Consider the following positive path. States are cell masses (4.1) with a running offset $X$.

1. *Start.* The packet $U(S,\cdot)$ for $S$ from $S_2$ to $S_2+s_0$, with initial offset $X_0=-W\delta$. Duration $W^3s_0$. The initial support is $y\le\zeta_1S_2^{1/3}=\delta$, that is, sites $i<X_0+W\delta=0$. This is a path by Corollary 11.
2. *Exchange.* The cell masses of $U(s_0+S_2,\cdot)$ dominate those of $f(s_0,\cdot)$ with the same offset, by Lemma 13 at the cell boundaries. Both have supports of length $O_\lambda(W)\le N$. Lemma 4 leads to the cell masses of $f(s_0,\cdot)$ with the offset increased by $N$. Duration $\tau_N$.
3. *Middle.* The path of Proposition 12' from $s_0$ to $\frac12-s_0$. Duration $W^3(\frac12-2s_0)$.
4. *Exchange and end.* The mirror images of steps 2 and 1 for the family $\mu^\sharp$. By Lemma 2(c) they lead from the cell masses of $f(\frac12-s_0,\cdot)$ to a state supported in $y\ge-L'-\delta$. The offset of the mirrored steps is chosen to fit. This is possible since Corollary 11 and Lemma 13 hold for all offsets.

The total duration is $T=\frac12W^3+2\tau_N=\frac12W^3+N+2C_1(N^{1/3}+1)$. The offset grows by $2$ per unit time in steps with a packet or with $f$, and by $N$ in each exchange. So the final offset is $X_0+W^3+2N$, and the final sites satisfy $i+1>X_0+W^3+2N-W(L'+\delta)$. So all of them are at least
$$n(W)=\big\lfloor W^3+2N-W(L'+2\delta)\big\rfloor-1 .$$
By Lemma 1, $T_{n(W)}\le T$, so
$$T_{n(W)}-\frac{n(W)}2\le\frac W2(L'+2\delta)+2C_1(N^{1/3}+1)+1 .$$

**All $n$.** The function $n(W)$ tends to infinity and is eventually nondecreasing with jumps at most $4$. So for every large $n$ there is $W$ with $n\le n(W)\le n+4$. By monotonicity $T_n\le T_{n(W)}$. Since $N\ge0$, $W^3\le n(W)+W(L'+2\delta)+2$, thus $\limsup W/n^{1/3}\le1$. Since $N^{1/3}\le(2\tau)^{1/3}W+1$,
$$\limsup_{n\to\infty}c_n\le\frac{L'+2\delta}2+2C_1(2\tau)^{1/3} .$$
All other parameters are fixed here, and only $W\to\infty$ with $n$. Let $\tau\to0$, then $s_0\to0$. Since $L'=L+2\delta+\frac{s_0}2$ and $\delta=R_0s_0^{1/3}$, we get $\limsup c_n\le L/2$.

**Proof of Theorem 1.** The last bound holds whenever $\mathcal A_L\ne\emptyset$, so $\limsup c_n\le L^*/2$. Corollary 7 gives $\mathcal A_{2\liminf c_n}\ne\emptyset$, so $L^*\le2\liminf c_n$. Hence $\liminf c_n=\limsup c_n=L^*/2$, and the infimum is attained. $\square$

**Proof of Theorem 2.** (a) The path of the assembly is positive, so by Lemma 1 the upper bound holds for controls in $[0,1]$. The lower bound holds because fewer controls are allowed.

(b) Let $c^*=\lim c_n$. Clearly $T^\varepsilon_n\le T_n$, so the limits superior are at most $c^*$. All quantities are monotone in $\varepsilon$, so the limits $\varepsilon\to0$ exist. Suppose $\lim_{\varepsilon\to0}\liminf_nc_n^\varepsilon<c^*$, where $c^\varepsilon_n=(T^\varepsilon_n-n/2)/n^{1/3}$. Then there are $\varepsilon_i\to0$, $n_i\to\infty$ and paths starting from $e_0$ with $p_{n_i}(T_i)\ge1-\varepsilon_i$ and $\limsup_i(T_i-n_i/2)/n_i^{1/3}\le c^*-\epsilon$ for some $\epsilon\in(0,c^*)$. This uses $c^*>0$. If $T_i<n_i/2+(c^*-\epsilon)n_i^{1/3}$, let the state rest until that time. After passing to later indices all paths have duration $n_i/2+\gamma_in_i^{1/3}$ with $\gamma_i\ge0$ and $\gamma_i\to c^*-\epsilon$. Lemma 6 gives $\mathcal A_{2c^*-2\epsilon}\ne\emptyset$, which contradicts $L^*=2c^*$. $\square$

---

## 8. What is used, and what stays open

The only outside inputs to Theorem 1 are standard analysis facts (Helly, Gronwall, monotone coupling). The current form of the problem, the collection of tails and the strip protocol are due to the cited earlier work and are reproved here. Theorem 2(b) also uses $\liminf c_n\ge31/100$ of Zhang and Cui, only through $c^*>0$.

The proof does not give the number $L^*$, a rate of convergence, or a description of the minimizers. The best proved bounds on the limit remain $31/100\le L^*/2<C_0$.
E
grep -n ';' out/proof.md | head
````

### TOOL RESULT  2026-12-30T06:38:30

````
Wed Dec 30 06:38:30 UTC 2026
````

### TOOL CALL Bash  2026-12-30T06:40:48

````
command:
cd /WORK/PC-9014388/out; sed -i "s/Proposition 12'/Proposition 13/g; s/Lemma 13/Lemma 14/g" proof.md; grep -n 'Lemma 14\|Proposition 13' proof.md | cut -c1-90
cat > verify.py <<'E'
"""Checks for 'The first correction to the fastest exact transfer time converges'.

Theorems 1 and 2 (claims 1 and 2) rest on the written proof in proof.md.  The program
tests the explicit inequalities and constructions that the proof is made of.  Each line
says what was tested.  Run: python3 -I verify.py   (numpy and mpmath, about a minute)
"""
import sys
from fractions import Fraction
import numpy as np
import mpmath as mp

mp.mp.dps = 50
RNG = np.random.default_rng(20261230)
results, notes = {}, []


def say(text):
    print(text, flush=True)


# ---------------------------------------------------------------- profile (Section 3)
def q_of(z, k=15.0):
    """Solve q - k/sqrt(q) = z by Newton's method."""
    z = np.asarray(z, float)
    q = np.maximum(z, 1.0) + 1.0
    for _ in range(60):
        q = np.maximum(q - (q - k / np.sqrt(q) - z) / (1 + 0.5 * k * q**-1.5), 0.3)
    return q


def log_phi(z, z1, k=15.0, edge=6):
    """Logarithm of the profile without the normalisation 1/Z."""
    q = q_of(z, k)
    return edge * np.log((z1 - z) / (z1 + 15)) + edge * np.log(z + 15) - k * np.log(q) - 4 / 3 * q**1.5


def R_of(z, z1, k=15.0):
    """R = a' + a^2/4 - z with a = (log phi)', from the derivatives, not from the expanded form."""
    q = q_of(z, k)
    dq = 1 / (1 + 0.5 * k * q**-1.5)
    a = 6 / (z + 15) - 6 / (z1 - z) - 2 * np.sqrt(q)
    da = -6 / (z + 15)**2 - 6 / (z1 - z)**2 - dq / np.sqrt(q)
    return da + a * a / 4 - z, q


def grid(z1, n=60000):
    e = np.geomspace(1e-7, 1, 3000)
    return np.concatenate([-15 + e, np.linspace(-13.999, min(z1 - 1.001, 200), n),
                           np.geomspace(min(z1 - 1.001, 200), z1 - 1.0005, n), z1 - e[::-1]])


def check_profile():
    ok, worst = True, np.inf
    for z1 in (64.0, 65.0, 80.0, 200.0, 1e3, 1e4, 1e6):
        r, q = R_of(grid(z1), z1)
        worst = min(worst, float(np.min(r * np.sqrt(q))))
    ok &= worst >= 5
    # the logarithmic derivative of the closed form, by differences in 50 digits
    dev = 0
    for z0 in (-14.5, -3, 0, 5, 40, 63):
        z0, z1 = mp.mpf(z0), mp.mpf(64)
        def lp(x):
            qq = mp.findroot(lambda t: t - 15 / mp.sqrt(t) - x, mp.mpf(float(q_of(float(x)))))
            return 6 * mp.log((z1 - x) / (z1 + 15)) + 6 * mp.log(x + 15) - 15 * mp.log(qq) - mp.mpf(4) / 3 * qq**1.5
        e = mp.mpf(10)**-15
        d = (lp(z0 + e) - lp(z0 - e)) / (2 * e)
        qq = mp.findroot(lambda t: t - 15 / mp.sqrt(t) - z0, mp.mpf(float(q_of(float(z0)))))
        dev = max(dev, abs(d - (6 / (z0 + 15) - 6 / (z1 - z0) - 2 * mp.sqrt(qq))))
    ok &= dev < mp.mpf(10)**-20
    # negative control: without the term 15/sqrt(q) the inequality fails
    r, _ = R_of(grid(1e3), 1e3, k=1e-9)
    neg = float(np.min(r)) < 0
    say(f"  profile: smallest sampled R*sqrt(q) = {worst:.3f} (needed 5), derivative error {mp.nstr(dev, 2)}")
    say(f"  negative control, profile without the 15/sqrt(q) term violates the inequality: {neg}")
    return ok and neg


# ---------------------------------------------------------------- lattice facts (Sections 1, 2, 4)
def polymul(a, b):
    c = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def check_edge_polynomial():
    from math import comb
    A = [Fraction(0)] * 8
    B = [Fraction(0)] * 8
    for i in range(8):
        A[i] -= comb(7, i) * (-1)**(7 - i)
        B[i] += comb(7, i)
    A[7] += 1
    B[7] -= 1
    c = polymul(A, B)
    want = {12: 49, 10: 49, 8: 49, 6: -35, 4: 21, 2: -7, 0: 1}
    ok = all(c[i] == want.get(i, 0) for i in range(len(c)))
    ok &= Fraction(2**7 - 1, 49) > 2
    say(f"  edge polynomial of Lemma 10(c), exact coefficients: {ok}")
    return ok


def strip(l, t):
    """First site, probabilities and inner currents of the strip protocol with integer width l."""
    th = np.pi / l
    v = np.sin(2 * th) / th
    a = int(np.floor(v * t)) + 1
    j = np.arange(a, a + l)
    b = np.sin(th * (j - v * t))**2
    return a, 8 / (3 * l) * b**2, 16 / (3 * l) * (b[:-1] * b[1:] - b[0] * b[-1]), v


def check_strip():
    ok = True
    for l in (3, 4, 5, 7, 12, 40):
        for t in RNG.uniform(0, 20, 200):
            a, p, F, v = strip(l, t)
            ok &= abs(p.sum() - 1) < 1e-12 and F.min() > -1e-14
            ok &= bool(np.all(F <= 2 * np.sqrt(p[:-1] * p[1:]) + 1e-14))
            e = 1e-6
            if np.floor(v * (t - e)) == np.floor(v * (t + e)):
                dp = (strip(l, t + e)[1] - strip(l, t - e)[1]) / (2 * e)
                G = np.concatenate([[0], F, [0]])
                ok &= np.max(np.abs(dp - (G[:-1] - G[1:]))) < 1e-7
    for N in [1, 2, 3, 5, 8, 9, 27, 28, 10**3, 10**4, 10**6, 10**9]:
        l = next(m for m in range(int(N**(1 / 3)) - 1, 10**7) if m >= 1 and m**3 >= N) + 2
        th = np.pi / l
        ok &= (N + l) * th / np.sin(2 * th) <= N / 2 + 11 * (N**(1 / 3) + 1)
    return ok


def amplitude_run(N, l):
    """Integrate the amplitude equation with the controls obtained from the collected strip path."""
    v = strip(l, 0.0)[3]
    T = (N + l) / v
    shift = l            # site j of the chain is site j + l of the strip run

    def controls(t):
        a, p, F, _ = strip(l, t)
        P, J = np.zeros(N + 1), np.zeros(N)
        for i in range(l):
            P[min(max(a + i - shift, 0), N)] += p[i]
        for i in range(l - 1):
            s = a + i - shift
            if 0 <= s < N:
                J[s] = F[i]
        d = 2 * np.sqrt(P[:-1] * P[1:])
        return np.divide(J, d, out=np.zeros(N), where=d > 0)

    def rhs(u, x):
        y = np.zeros(N + 1)
        y[1:] += u * x[:-1]
        y[:-1] -= u * x[1:]
        return y
    x = np.zeros(N + 1)
    x[0] = 1
    cuts = [k / v for k in range(0, N + l + 1)]
    lo, hi = 1.0, 0.0
    for t0, t1 in zip(cuts[:-1], cuts[1:]):
        m = 60
        dt = (t1 - t0) / m
        for i in range(m):
            t = t0 + i * dt
            ua, ub, uc = controls(t + 1e-12), controls(t + dt / 2), controls(t + dt - 1e-12)
            lo, hi = min(lo, ub.min()), max(hi, ub.max())
            k1 = rhs(ua, x)
            k2 = rhs(ub, x + dt / 2 * k1)
            k3 = rhs(ub, x + dt / 2 * k2)
            k4 = rhs(uc, x + dt * k3)
            x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x[-1]**2, lo, hi, T


def check_exchange():
    ok = True
    for _ in range(200):
        n = 30
        p = RNG.dirichlet(np.full(n, 0.3))
        # q: move random parts of p to the left
        q = np.zeros(n)
        for i in range(n):
            w = RNG.dirichlet(np.full(i + 1, 0.3))
            q[:i + 1] += p[i] * w
        i, k, left = n - 1, n - 1, True
        pp, qq = p.copy(), q.copy()
        while i >= 0 and k >= 0:            # monotone coupling from the right
            m = min(pp[i], qq[k])
            if m > 1e-13:
                left &= k <= i
            pp[i] -= m
            qq[k] -= m
            if pp[i] <= qq[k]:
                i -= 1
            else:
                k -= 1
        ok &= left
    return ok


def check_coarse():
    """Lemma 5 at fixed time: (d_s G - M(rho)) / (eta^2 rho) stays bounded as eta decreases."""
    sup = {}
    y = np.linspace(-6, 6, 241)

    def k(x):
        return 0.5 / np.cosh(x)**2
    for eta in (0.4, 0.2, 0.1, 0.05):
        worst = -np.inf
        for trial in range(40):
            z = np.arange(-4, 4, eta)
            if trial % 4 == 0:
                p = np.exp(-z**2 / RNG.uniform(0.1, 4))
            elif trial % 4 == 1:
                p = RNG.random(z.size)**RNG.integers(1, 12)
            elif trial % 4 == 2:
                p = np.where(RNG.random(z.size) < 0.2, RNG.random(z.size), 0) + 1e-9
            else:
                p = np.exp(RNG.uniform(-8, 8) * z)
            p = p / p.sum()
            u = 1.0 if trial % 2 else RNG.uniform(-1, 1, z.size - 1)
            F = 2 * u * np.sqrt(p[:-1] * p[1:])
            Y = y[:, None] - z[None, :]
            th = np.tanh(Y)
            s2 = 1 / np.cosh(Y)**2
            rho = (k(Y) * p).sum(1)
            r1 = (-s2 * th * p).sum(1)
            r2 = ((2 * s2 * th**2 - s2 * s2) * p).sum(1)
            kap = 0.5 * (np.tanh(Y[:, :-1]) - np.tanh(Y[:, 1:]))
            # far from a site the difference of tanh loses digits, use the product form
            kap = 0.5 * np.sinh(eta) / (np.cosh(Y[:, :-1]) * np.cosh(Y[:, 1:]))
            Gs = ((kap * F).sum(1) - 2 * eta * rho) / eta**3
            M = r2 / 3 - r1**2 / (4 * rho)
            worst = max(worst, float(np.max((Gs - M) / (eta**2 * rho))))
        sup[eta] = worst
    ok = max(sup.values()) < 1.0
    say("  coarse graining: largest (d_s G - M)/(eta^2 rho) for eta = 0.4, 0.2, 0.1, 0.05: "
        + ", ".join(f"{v:.3f}" for v in sup.values()))
    return ok


# ---------------------------------------------------------------- packet on a lattice (Corollary 11)
GX, GW = np.polynomial.legendre.leggauss(12)


def packet_margin(S, z1, rel_h, off, edge=6, k=15.0):
    """Smallest (2 sqrt(P-P+) - F)/(2 h U) over all cuts inside the support, and the smallest F."""
    h = rel_h * S**(1 / 3)
    c = (np.arange(int(np.floor(-15 / rel_h)) - 2, int(np.ceil(z1 / rel_h)) + 2) + off) * rel_h
    c = c[(c > -15) & (c < z1)]
    l0 = log_phi(c, z1, k, edge)

    def mass(lo, hi):
        lo, hi = np.maximum(lo, -15), np.minimum(hi, z1)
        x = (hi + lo)[:, None] / 2 + (hi - lo)[:, None] / 2 * GX
        x = np.clip(x, -15 + 1e-14, z1 - 1e-12)
        return ((hi - lo)[:, None] / 2 * GW * np.exp(log_phi(x, z1, k, edge) - l0[:, None])).sum(1) / rel_h
    root = np.sqrt(mass(c - rel_h, c) * mass(c, c + rel_h))
    cur = 1 + h**2 * c / (6 * S)
    return float(np.min(root - cur)), float(np.min(cur))


def check_packet():
    ok, worst = True, np.inf
    for z1 in (64.0, 150.0):
        for S in (1e-4, 0.03, 1.0):
            for rel_h in (1 / 200, 1 / 400):
                for off in (0.0, 0.03, 0.31, 0.5, 0.97):
                    m, f = packet_margin(S, z1, rel_h, off)
                    worst = min(worst, m)
                    ok &= m > 0 and f > 0
    neg = packet_margin(1.0, 64.0, 1 / 400, 0.31, edge=3)[0] < 0
    say(f"  packet on the lattice: smallest margin over all cuts {worst:.2e} (must be positive)")
    say(f"  negative control, the same packet with cubic ends violates the current bound: {neg}")
    return ok and neg


# ---------------------------------------------------------------- start comparison (Lemma 14, (6.2))
def compare(s0, R0, lam, shift=1.0):
    """Logarithms of the three ratios in Lemma 14 and (6.2).  shift=0 removes the delay delta."""
    z1, l3 = lam**2 + 10, s0**(1 / 3)
    g = np.concatenate([np.linspace(-15 + 1e-9, 30, 20001), np.geomspace(30.001, z1 - 1e-9, 500001)])
    lp = log_phi(g, z1)
    # lower sums for the packet that has to dominate, trapezoid for the normalisation
    dl = np.log(np.diff(g))
    low = np.minimum(lp[1:], lp[:-1]) + dl
    lG = np.append(np.logaddexp.accumulate(low[::-1])[::-1], -np.inf)
    up = np.maximum(lp[1:], lp[:-1]) + dl
    lZ = np.logaddexp.reduce(up)
    uG = np.append(np.logaddexp.accumulate(up[::-1])[::-1], -np.inf) - np.logaddexp.reduce(low)
    delta = R0 * l3
    S2 = (delta / z1)**3
    lA = lambda y: np.interp(y / (s0 + S2)**(1 / 3), g, lG - lZ, left=(lG - lZ)[0])
    yR, lk = lam**2 * s0 / 4, -lam**3 * s0 / 6 - lam * delta / 2
    y = np.linspace(-15 * (s0 + S2)**(1 / 3), yR, 40001)
    x = np.maximum(y / l3, 1.0)
    mu = np.minimum(2 * np.sqrt(x) / l3, lam)
    m1 = np.max(np.log(2) - mu * (y + shift * delta) + mu**3 * s0 / 12 - lA(y))
    y = yR + np.linspace(0, 4 / lam, 101)
    m1 = max(m1, np.max(np.log(2) - lam * (yR + shift * delta) + lam**3 * s0 / 12 - lA(y)))
    v = np.linspace(0, (z1 - 1e-6) / lam, 40001)
    m2 = max(np.max(lk + np.interp(v * lam, g, uG) - lA(yR + v)), lk - lA(np.array([yR]))[0])
    m3 = np.inf
    for sig in np.geomspace(lam**-3, 1, 300):
        yc = yR + lam**2 * sig / 4 + np.linspace(0, 4 / lam, 9)
        lU = lk - np.log(sig) / 3 + log_phi((yc - yR) / sig**(1 / 3), z1) - lZ
        lE = -lam**3 * s0 / 6 - shift * lam * delta - lam**3 * sig / 6
        m3 = min(m3, float(np.min(lU - lE)) - 4 * np.log(lam))
    return float(m1), float(m2), float(m3)


def check_compare():
    ok = True
    for s0, R0, lam in [(0.1, 25, 300), (0.01, 25, 800), (0.001, 25, 2500), (1e-6, 25, 20000)]:
        a, b, c = compare(s0, R0, lam)
        good = a < np.log(0.5) and b < np.log(0.5) and c > 0
        ok &= good
        say(f"  s0={s0:g} R0={R0} lambda={lam}: log(H/A) <= {a:.2f}, log(kappa U/A) <= {b:.1f}, "
            f"log(kappa U/(lambda^4 E)) >= {c:.1f}: {good}")
    a, _, c = compare(0.1, 25, 300, shift=0.0)
    neg = a > 0 and c < 0
    say(f"  negative control, without the delay delta both comparisons fail: {neg}")
    return ok and neg


# ---------------------------------------------------------------- the right cut on the lattice (Section 6)
def gl_nodes(n):
    x, w = [], []
    for i in range(n):
        r = mp.findroot(lambda t: mp.legendre(n, t), mp.cos(mp.pi * (i + mp.mpf(3) / 4) / (n + mp.mpf(1) / 2)))
        d = n * (r * mp.legendre(n, r) - mp.legendre(n - 1, r)) / (r * r - 1)
        x.append(r)
        w.append(2 / ((1 - r * r) * d * d))
    return x, w


def check_cut():
    """Worst admissible tail rho = lambda G, G = 2 exp(-lambda (y+delta+s0 s) + lambda^3 s/12).
    The currents are time differences of the mass to the right of a moving cut."""
    x12, w12 = gl_nodes(14)
    m = mp.mpf
    s0, R0, lam = m(1) / 10, 25, m(300)
    delta = R0 * mp.cbrt(s0)
    z1, yR = lam**2 + 10, lam**2 * s0 / 4
    kap0 = mp.exp(-lam**3 * s0 / 6 - lam * delta / 2)
    h = 1 / lam**3 / 20

    def quad(f, a, b, n=1):
        tot = m(0)
        for i in range(n):
            lo, hi = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            tot += (hi - lo) / 2 * sum(w * f((hi + lo) / 2 + (hi - lo) / 2 * x) for x, w in zip(x12, w12))
        return tot

    def q(z):
        t = m(float(q_of(float(z))))
        for _ in range(4):
            t -= (t - 15 / mp.sqrt(t) - z) / (1 + m(15) / 2 * t**(-m(3) / 2))
        return t

    def phi0(z):
        t = q(z)
        return ((z1 - z) / (z1 + 15) * (z + 15))**6 * t**-15 * mp.exp(-m(4) / 3 * t * mp.sqrt(t))
    Z = quad(phi0, m(-15), m(0), 10) + quad(phi0, m(0), m(30), 20)
    W0 = lambda x: 1 - (35 * x**4 - 84 * x**5 + 70 * x**6 - 20 * x**7) if 0 < x < 1 else m(x <= 0)
    w0 = lambda x: 140 * x**3 * (1 - x)**3 if 0 < x < 1 else m(0)
    B = lambda s: yR + 1 / lam + lam**2 * (s - s0 + lam**-3) / 4
    G = lambda s, y: 2 * mp.exp(-lam * (y + delta + s0 * s) + lam**3 * s / 12)

    def beta(s):
        return quad(lambda x: G(s, B(s) + x / lam) * w0(x), m(0), m(1), 2)

    def g(s, y, b):
        x = lam * (y - B(s))
        return lam * G(s, y) * W0(x) + b * lam * w0(x - 1)

    def H(s, y, b):
        x = lam * (y - B(s))
        tail = m(0)
        if x < 1:            # integral of rho X_R from y, by parts
            tail = G(s, y) * W0(x) - quad(lambda t: G(s, B(s) + t / lam) * w0(t), max(x, m(0)), m(1), 2)
        return tail + b * W0(x - 1)

    def test(kap):
        worst, low = mp.inf, mp.inf
        for s in (s0, s0 + lam**-3, m('0.25'), m('0.4')):
            sig = s - s0 + lam**-3
            b, c3 = beta(s), mp.cbrt(sig)
            for i in range(17):
                y = B(s) + (-1 + m(4) * i / 16) / lam
                dt = m(10)**-12                       # in units of the time W^3 s, y moves by -2h dt
                hp = H(s + h**3 * dt, y - 2 * h * dt, beta(s + h**3 * dt))
                hm = H(s - h**3 * dt, y + 2 * h * dt, beta(s - h**3 * dt))
                Fg = (hp - hm) / (2 * dt)
                U = lambda t: phi0((t - yR) / c3) / (Z * c3)
                FU = 2 * h * U(y) * (1 + h * h * (y - yR) / c3 / (6 * sig))
                Pg = [quad(lambda t: g(s, t, b), y - h, y), quad(lambda t: g(s, t, b), y, y + h)]
                PU = [quad(U, y - h, y), quad(U, y, y + h)]
                P = [Pg[r] + kap * PU[r] for r in (0, 1)]
                F = Fg + kap * FU
                worst = min(worst, (2 * mp.sqrt(P[0] * P[1]) - F) / (h**3 * kap * U(y)))
                low = min(low, F)
        return worst, low
    a, low = test(kap0)
    neg = test(kap0 * mp.exp(-lam * delta))[0] < 0
    say(f"  right cut, lambda=300, 68 cuts, 50 digits: smallest margin/(h^3 kappa U) = {mp.nstr(a, 4)}, "
        f"smallest current positive: {low > 0}")
    say(f"  negative control, second packet too small: the bound fails: {neg}")
    return a > 0 and low > 0 and neg


def main():
    say("Profile (Lemma 9)")
    c3 = check_profile()
    say("Lattice lemmas (Lemmas 3, 4, 5, 10)")
    e, st, ex, co = check_edge_polynomial(), check_strip(), check_exchange(), check_coarse()
    say(f"  strip protocol currents, balance and duration bound with C1 = 11: {st}")
    say(f"  monotone coupling moves mass to the left only: {ex}")
    fid, lo, hi, T = amplitude_run(12, 4)
    run = fid > 1 - 1e-6 and lo >= -1e-12 and hi <= 1 + 1e-12
    say(f"  amplitude equation, 12 bonds, T = {T:.3f}: arrival probability 1 - {1 - fid:.1e}, "
        f"controls in [{lo:.3f}, {hi:.3f}]")
    say("Packet on the lattice (Corollary 11)")
    pk = check_packet()
    say("Start and cut comparisons (Lemma 14, inequality (6.2))")
    cp = check_compare()
    say("Middle phase at the cut (Proposition 13)")
    cut = check_cut()
    everything = c3 and e and st and ex and co and run and pk and cp and cut
    lines = [
        (1, everything, "existence and formula of the limit REST ON THE WRITTEN PROOF. Tested: all ingredients below passed"),
        (2, run and st and pk and cut, "controls in [0,1] and vanishing error REST ON THE WRITTEN PROOF. Tested: all constructed currents are nonnegative"),
        (3, c3, "profile inequality of Lemma 9(i) on dense grids for seven values of zeta_1"),
        (4, e and st and ex and co and run, "edge polynomial (exact), point transfers, exchange, coarse graining (samples)"),
        (5, cp, "start packet dominates and second packet dominates at the cut, four parameter sets"),
        (6, pk and cut, "lattice current bound for the packet at every cut and for the truncated tail at the cut (samples)"),
    ]
    for n, good, text in lines:
        say(f"CLAIM {n}: {'PASS' if good else 'FAIL'} ({text})")
    return 0 if all(g for _, g, _ in lines) else 1


if __name__ == "__main__":
    sys.exit(main())
E
time timeout 300 python3 -I verify.py
````

### TOOL RESULT  2026-12-30T06:41:17

````
Exit code 1
186:* $R_0\ge17$ is a large universal constant, chosen in Lemma 14.
220:**Proposition 13.** If $\lambda\ge\lambda_0(s_0,L)$ and then $h\le h_0$, the cell mass
256:**Lemma 14 (the start packet dominates).** Let $S_2=(\delta/\zeta_1)^3$. If $R_0$ is a
281:2. *Exchange.* The cell masses of $U(s_0+S_2,\cdot)$ dominate those of $f(s_0,\cdot)$ 
282:3. *Middle.* The path of Proposition 13 from $s_0$ to $\frac12-s_0$. Duration $W^3(\fr
283:4. *Exchange and end.* The mirror images of steps 2 and 1 for the family $\mu^\sharp$.
Profile (Lemma 9)
  profile: smallest sampled R*sqrt(q) = 8.046 (needed 5), derivative error 1.6e-29
  negative control, profile without the 15/sqrt(q) term violates the inequality: True
Lattice lemmas (Lemmas 3, 4, 5, 10)
  edge polynomial of Lemma 10(c), exact coefficients: True
  coarse graining: largest (d_s G - M)/(eta^2 rho) for eta = 0.4, 0.2, 0.1, 0.05: -0.099, -0.169, -3.161, -11.226
  strip protocol currents, balance and duration bound with C1 = 11: True
  monotone coupling moves mass to the left only: True
  amplitude equation, 12 bonds, T = 12.566: arrival probability 1 - 4.8e-10, controls in [0.000, 1.000]
Packet on the lattice (Corollary 11)
  packet on the lattice: smallest margin over all cuts -1.25e-02 (must be positive)
  negative control, the same packet with cubic ends violates the current bound: True
Start and cut comparisons (Lemma 14, inequality (6.2))
  s0=0.1 R0=25 lambda=300: log(H/A) <= -11.77, log(kappa U/A) <= -1618.6, log(kappa U/(lambda^4 E)) >= 1589.9: True
  s0=0.01 R0=25 lambda=800: log(H/A) <= -11.56, log(kappa U/A) <= -2014.8, log(kappa U/(lambda^4 E)) >= 1982.1: True
  s0=0.001 R0=25 lambda=2500: log(H/A) <= -12.24, log(kappa U/A) <= -2909.5, log(kappa U/(lambda^4 E)) >= 2927.6: True
/WORK/PC-9014388/out/verify.py:34: RuntimeWarning: divide by zero encountered in log
  return edge * np.log((z1 - z) / (z1 + 15)) + edge * np.log(z + 15) - k * np.log(q) - 4 / 3 * q**1.5
  s0=1e-06 R0=25 lambda=20000: log(H/A) <= -12.08, log(kappa U/A) <= -2318.4, log(kappa U/(lambda^4 E)) >= 2256.9: True
  negative control, without the delay delta both comparisons fail: True
Middle phase at the cut (Proposition 13)
  right cut, lambda=300, 68 cuts, 50 digits: smallest margin/(h^3 kappa U) = 8.899e+16, smallest current positive: True
  negative control, second packet too small: the bound fails: False
CLAIM 1: FAIL (existence and formula of the limit REST ON THE WRITTEN PROOF. Tested: all ingredients below passed)
CLAIM 2: FAIL (controls in [0,1] and vanishing error REST ON THE WRITTEN PROOF. Tested: all constructed currents are nonnegative)
CLAIM 3: PASS (profile inequality of Lemma 9(i) on dense grids for seven values of zeta_1)
CLAIM 4: PASS (edge polynomial (exact), point transfers, exchange, coarse graining (samples))
CLAIM 5: PASS (start packet dominates and second packet dominates at the cut, four parameter sets)
CLAIM 6: FAIL (lattice current bound for the packet at every cut and for the truncated tail at the cut (samples))

real	0m29.457s
user	0m24.466s
sys	0m4.969s
````

### TOOL CALL Bash  2026-12-30T06:41:44

````
command:
cd /WORK/PC-9014388/out; python3 - <<'E'
s=open('proof.md').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r(r"with $S$-derivative $\frac{\zeta}{3S}U$ at $\zeta=yS^{-1/3}$. Since $M(U)=S^{-1}\cdot S^{-1/3}M(\varphi)(\zeta)$, Lemma 9(i) says",
  r"with $S$-derivative $\frac{\zeta}{3S}\varphi(\zeta)=\frac{\zeta}{3S^{2/3}}U$ at $\zeta=yS^{-1/3}$. Since $M(U)=S^{-1/3}S^{-2/3}M(\varphi)(\zeta)=S^{-1}M(\varphi)(\zeta)$, Lemma 9(i) divided by $S$ says")
r(r"M(U)-\frac{5}{3S\sqrt{q(\zeta)}}\,U",r"M(U)-\frac{5}{3S^{2/3}\sqrt{q(\zeta)}}\,U")
r(r"F+\frac{h^3}2\cdot\frac{5}{3S\sqrt{q}}U$",r"F+\frac{h^3}2\cdot\frac{5}{3S^{2/3}\sqrt{q}}U$")
r(r"F=2hU(1+\frac{h^2\zeta}{6S})",r"F=2hU(1+\frac{h^2\zeta}{6S^{2/3}})")
r(r"D_1^{-2}\ge\sup|\zeta|/S$",r"D_1^{-2}\ge\sup|\zeta|S^{-2/3}$")
r(r"F+h^3\big(\frac{5}{3S\sqrt q}-Ch^2\big)U",r"F+h^3\big(\frac{5}{3S^{2/3}\sqrt q}-Ch^2\big)U")
r(r"F+\frac{h^3}{2}\frac{5}{3S\sqrt q}U",r"F+\frac{h^3}{2}\frac{5}{3S^{2/3}\sqrt q}U")
open('proof.md','w').write(s)
v=open('verify.py').read()
def r2(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
r2("cur = 1 + h**2 * c / (6 * S)","cur = 1 + h**2 * c / (6 * S**(2 / 3))")
r2("(1 + h * h * (y - yR) / c3 / (6 * sig))","(1 + h * h * (y - yR) / c3 / (6 * c3**2))")
a=v.index("    x, w = [], []\n    for i in range(n):"); b=v.index("    return x, w\n",a)
v=v[:a]+"""    x, w = [], []
    for r in np.polynomial.legendre.leggauss(n)[0]:
        r = mp.mpf(float(r))
        for _ in range(4):          # Newton steps from the double precision node
            d = n * (r * mp.legendre(n, r) - mp.legendre(n - 1, r)) / (r * r - 1)
            r -= mp.legendre(n, r) / d
        d = n * (r * mp.legendre(n, r) - mp.legendre(n - 1, r)) / (r * r - 1)
        x.append(r)
        w.append(2 / ((1 - r * r) * d * d))
    assert abs(sum(w) - 2) < mp.mpf(10)**-40
"""+v[b:]
r2("        x = np.clip(x, -15 + 1e-14, z1 - 1e-12)\n","        x = np.clip(x, -15 + 1e-14, z1 - 1e-12)      # nodes of cells beyond the ends have weight zero\n")
r2("g = np.concatenate([np.linspace(-15 + 1e-9, 30, 20001), np.geomspace(30.001, z1 - 1e-9, 500001)])",
   "g = np.concatenate([np.linspace(-15 + 1e-9, 30, 20001), np.geomspace(30.001, z1 - 1e-6, 500001)])")
open('verify.py','w').write(v)
E
grep -n 'S}\\sqrt\|/(3S\|{3S}\|{6S}' proof.md; time timeout 200 python3 -I verify.py | grep -v '^  s0'
````

### TOOL CALL Bash  2026-12-30T06:41:45

````
command:
cd /WORK/PC-9014388; date -u; python3 -I /TOOLS/list_issues.py PC-9014388 | head; python3 -I /TOOLS/list_issues.py PC-9014388 --comments 14388 | cut -c1-300 | tail -8; python3 -I /TOOLS/read_paper.py quant-ph/0404152 --grep tail 2>&1 | head -20
````

### TOOL RESULT  2026-12-30T06:42:13

````
143:**The packet.** For $S>0$ put $U(S,y)=S^{-1/3}\varphi(yS^{-1/3})$. Its right mass is $\int_y^\infty U=\Gamma(yS^{-1/3})$, with $S$-derivative $\frac{\zeta}{3S}\varphi(\zeta)=\frac{\zeta}{3S^{2/3}}U$ at $\zeta=yS^{-1/3}$. Since $M(U)=S^{-1/3}S^{-2/3}M(\varphi)(\zeta)=S^{-1}M(\varphi)(\zeta)$, Lemma 9(i) divided by $S$ says
Profile (Lemma 9)
  profile: smallest sampled R*sqrt(q) = 8.046 (needed 5), derivative error 1.6e-29
  negative control, profile without the 15/sqrt(q) term violates the inequality: True
Lattice lemmas (Lemmas 3, 4, 5, 10)
  edge polynomial of Lemma 10(c), exact coefficients: True
  coarse graining: largest (d_s G - M)/(eta^2 rho) for eta = 0.4, 0.2, 0.1, 0.05: -0.099, -0.169, -3.161, -11.226
  strip protocol currents, balance and duration bound with C1 = 11: True
  monotone coupling moves mass to the left only: True
  amplitude equation, 12 bonds, T = 12.566: arrival probability 1 - 4.8e-10, controls in [0.000, 1.000]
Packet on the lattice (Corollary 11)
  packet on the lattice: smallest margin over all cuts 1.74e-06 (must be positive)
  negative control, the same packet with cubic ends violates the current bound: True
Start and cut comparisons (Lemma 14, inequality (6.2))
  negative control, without the delay delta both comparisons fail: True
Middle phase at the cut (Proposition 13)
  right cut, lambda=300, 68 cuts, 50 digits: smallest margin/(h^3 kappa U) = 0.06493, smallest current positive: True
  negative control, second packet too small: the bound fails: True
CLAIM 1: PASS (existence and formula of the limit REST ON THE WRITTEN PROOF. Tested: all ingredients below passed)
CLAIM 2: PASS (controls in [0,1] and vanishing error REST ON THE WRITTEN PROOF. Tested: all constructed currents are nonnegative)
CLAIM 3: PASS (profile inequality of Lemma 9(i) on dense grids for seven values of zeta_1)
CLAIM 4: PASS (edge polynomial (exact), point transfers, exchange, coarse graining (samples))
CLAIM 5: PASS (start packet dominates and second packet dominates at the cut, four parameter sets)
CLAIM 6: PASS (lattice current bound for the packet at every cut and for the truncated tail at the cut (samples))

real	0m29.077s
user	0m24.239s
sys	0m4.816s
````

### TOOL RESULT  2026-12-30T06:42:14

````
Wed Dec 30 06:42:13 UTC 2026
0 issue(s) name PC-9014388
0 issue(s) name PC-9014388
  646: For the sake of clarity, we describe the method in detail for a
  949: detailed comments on the original manuscript, and for helpful and
````

### TOOL CALL Bash  2026-12-30T06:42:27

````
command:
cd /WORK/PC-9014388/out; python3 - <<'E'
v=open('verify.py').read()
def r2(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
r2("    y = np.linspace(-6, 6, 241)\n","    y = np.linspace(-3, 3, 121)\n")
r2("            z = np.arange(-4, 4, eta)\n","            z = np.arange(-40, 40, eta) if trial % 4 == 3 else np.arange(-4, 4, eta)\n")
r2("p = np.exp(RNG.uniform(-8, 8) * z)","p = np.exp(RNG.uniform(-1, 1) * z)      # nearly saturates the inequality")
r2("            kap = 0.5 * (np.tanh(Y[:, :-1]) - np.tanh(Y[:, 1:]))\n            # far from a site the difference of tanh loses digits, use the product form\n","            # difference of tanh in product form, without loss of digits\n")
r2('''    ok = max(sup.values()) < 1.0
''','''    ok = 0 < max(sup.values()) < 1.0
''')
open('verify.py','w').write(v)
E
(python3 -I verify.py > check_output.txt; echo exit $? ) ; grep -n 'coarse\|CLAIM' check_output.txt | cut -c1-150
````

### TOOL CALL Bash  2026-12-30T06:42:29

````
command:
cd /WORK/PC-9014388; P=/TOOLS/read_paper.py; python3 -I $P quant-ph/0404152 --grep encod 2>&1 | cut -c1-160 | head -30; for a in quant-ph/0404152 2611.41638 0807.4025; do echo "== $a"; python3 -I /TOOLS/list_citing.py $a --grep converge,limit,asymptotic,bounded,coupling 2>&1 | cut -c1-170 | tail -12; done
````

### TOOL CALL WebSearch  2026-12-30T06:42:30

````
query:
exact state transfer spin chain bounded time-dependent couplings minimal time n/2 + c n^{1/3} limit exists variational formula Fisher information Airy

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T06:42:31

````
query:
doctoral thesis quantum speed limit state transfer chain time-dependent couplings asymptotic N^{1/3} correction optimal transfer time

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T06:42:31

````
query:
github.io OR zenodo "state transfer" chain "n^{1/3}" delay bounded couplings convergence proof "exact transfer" wave speed limit

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T06:42:32

````
query:
discrete dynamical optimal transport flux bound 2 sqrt(p_j p_{j+1}) scaling limit moving frame third order dispersive Fisher information current constraint Gamma-convergence

mode:
standard
````

### TOOL RESULT  2026-12-30T06:43:04

````
exit 0
6:  coarse graining: largest (d_s G - M)/(eta^2 rho) for eta = 0.4, 0.2, 0.1, 0.05: 0.001, 0.001, 0.001, 0.001
22:CLAIM 1: PASS (existence and formula of the limit REST ON THE WRITTEN PROOF. Tested: all ingredients below passed)
23:CLAIM 2: PASS (controls in [0,1] and vanishing error REST ON THE WRITTEN PROOF. Tested: all constructed currents are nonnegative)
24:CLAIM 3: PASS (profile inequality of Lemma 9(i) on dense grids for seven values of zeta_1)
25:CLAIM 4: PASS (edge polynomial (exact), point transfers, exchange, coarse graining (samples))
26:CLAIM 5: PASS (start packet dominates and second packet dominates at the cut, four parameter sets)
27:CLAIM 6: PASS (lattice current bound for the packet at every cut and for the truncated tail at the cut (samples))
````

### TOOL RESULT  2026-12-30T06:43:12

````
1: # Optimal state encoding for quantum walks and quantum communication over spin systems
    7: Recent work has shown that a simple chain of interacting spins can be used as a medium for high-fidelity quantum communication. We describe a scheme for 
   11: # Optimal state encoding for quantum walks and quantum communication over spin
   32: spins each, with the sender encoding the message state onto the
   34: encoding that maximises the fidelity of communication, using a
   37: fidelity in a rather different circumstance: where no encoding of
   99: pulse over time. Using this state for the encoding of the
  101: the encoding of $|0\rangle$, an arbitrary qubit can be sent with
  113: Bob controls some other given subset. How does Alice encode the
  122: maximum-fidelity encoding of the $|1\rangle$ message basis state,
  124: encoding for the $|0\rangle$ basis state is fixed to the all-down
  135: use encoding of initial states, but relies on Alice and Bob
  142: optimal initial-state encoding scheme. This method has the
  152: message encoding. Sec. III describes our scheme for
  216: ## II The optimal encoding scheme
  222: $|\mathbf{0}\rangle_{A}$ (the “ ENC ” stands for “encoded”).
  277: encodings $|1_{ENC}\rangle$ that belong to the $\mathcal{H}^{(1)}$
  324: appropriate initial encoding $|1_{ENC}\rangle$ for the $|1\rangle$
  329: choice for the “encoding” of the $|0\rangle$ qubit basis state
  333: allowing an encoding for $|0\rangle$ other than the all-zero
  335: for finding the encoding simple and efficient. The simplification
  338: We now show that the encoding $|1_{ENC}\rangle$ which maximises
  349: reflects all the possible encodings that Alice could use for the
  353: in $\mathcal{B}$ represents an encoding for $|1\rangle$ that gives
  367: initial encoding for the $|1\rangle$ state is a matter of finding
  395: initial state $|1_{ENC}\rangle_{A}\otimes|\mathbf{0}\rangle_{\bar{A}}=\vec{w}_{1}$ to encode $|1\rangle$.
  399: she uses the all-down state to encode the $|00\rangle$ basis
  400: state, then she should use the encodings $\vec{w}_{1}$, $\vec{w}_{2}$,
  452: encoding $\vec{w}_{1}$. Ignoring solutions in the other subspaces
  470: To demonstrate the use of the SVD optimal-encoding technique, we
== quant-ph/0404152
== public issues that name quant-ph/0404152: 0
== papers that cite quant-ph/0404152: 55, 0 with converge/limit/asymptotic/bounded/coupling
== 2611.41638
== public issues that name 2611.41638: 0
== papers that cite 2611.41638: 0, 0 with converge/limit/asymptotic/bounded/coupling
== 0807.4025
== public issues that name 0807.4025: 0
== papers that cite 0807.4025: 16, 1 with converge/limit/asymptotic/bounded/coupling
  2009-05-25  Computation on spin chains with limited access  0905.4070
````

### TOOL RESULT  2026-12-30T06:43:18

````
Web search results for query: "doctoral thesis quantum speed limit state transfer chain time-dependent couplings asymptotic N^{1/3} correction optimal transfer time"

Links: [{"title":"Export citation","url":"https://journals.aps.org/prl/abstract/10.1103/mxrq-7rl4"},{"title":"time optimal transfer of the quantum state in long qubit arrays","url":"https://lims.ac.uk/documents/time-optimal-transfer-of-the-quantum-state-in-long-qubit-arrays.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2303.04804v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0603179.pdf"},{"title":"Automatic spin-chain learning to explore the quantum speed limit","url":"https://arxiv.org/pdf/1802.09248"},{"title":"Quantum Speed Limits for Quantum Information Processing Tasks","url":"https://arxiv.org/pdf/1612.04767"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10488306"},{"title":"Quantum Speed Limit for Perfect State Transfer in One Dimension","url":"https://ar5iv.labs.arxiv.org/html/quant-ph/0603179"},{"title":"close this message","url":"https://arxiv.org/abs/quant-ph/0603179"},{"title":"Quantum Speed Limit for Perfect State Transfer in One Dimension","url":"https://arxiv.org/pdf/quant-ph/0603179"}]

I ran one search and did not find a doctoral thesis or any source stating an N^{1/3} correction to the optimal transfer time, so that part of your query is unconfirmed.

The closest match is a recent paper, "Time-Optimal Transfer of the Quantum State in Long Qubit Arrays" by Stepanenko, Chernova, and Gorlach. It treats nearest-neighbour qubit arrays with time-varying couplings under a fixed sum of squared couplings, and derives an optimal control strategy that simultaneously achieves maximal fidelity and minimal transfer time, reaching the quantum speed limit. It also reports that the transfer time scales linearly with the length N of the array. That is a linear scaling in N, not an N^{1/3} correction. I could not access the full text to check for a correction term.

Related background:
- Yung (2006) gives a speed limit for perfect state transfer in one dimension, with the optimal couplings matching the same as that describing spin precession in a static magnetic field.
- Jameson et al. (2024) study time optimal quantum state transfer in a fully-connected quantum computer, which is a different geometry from a chain.

I did not find a doctoral thesis matching your description. If you have a specific author or institution, a targeted search on the thesis repository or arXiv would be the next step.


````

### TOOL RESULT  2026-12-30T06:43:18

````
Web search results for query: "github.io OR zenodo "state transfer" chain "n^{1/3}" delay bounded couplings convergence proof "exact transfer" wave speed limit"

Links: [{"title":"Fast state transfer via loop weights","url":"https://arxiv.org/html/2601.20237v1"},{"title":"A quantum state transfer protocol with Ising Hamiltonians","url":"https://arxiv.org/pdf/2510.07481"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2601.20237"},{"title":"Fault-Tolerant Exact State Transmission","url":"https://arxiv.org/pdf/1205.0462"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2412.02321"},{"title":"Interplay between speed and fidelity in off-resonant quantum-state transfer protocols","url":"https://arxiv.org/pdf/1803.10007"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2501.11933"},{"title":"The Limits of Quantum State Transfer for Field-Free Heisenberg Chains","url":"https://ar5iv.labs.arxiv.org/html/1906.06223"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1906.06223v1"},{"title":"Quantum Physics","url":"https://web3.arxiv.org/abs/1906.06223v1"}]

I ran one search. It did not turn up anything on github.io or Zenodo, on delay-bounded couplings, or on a wave-speed limit. It returned quantum spin-chain state transfer papers, which are related but not the same topic.

- **Loop weights (Lippner & Shi, arXiv 2601.20237):** The paper reports high-fidelity transfer in roughly almost-linear time by adding magnetic fields at the second and second-to-last nodes. For n = Ω(1/ε) there is a Q = O(√n/ε) such that the transfer reaches fidelity at least 1 − ε, in time t0 < O(n/ε). The exact-transfer time follows from the eigenvalue gap, t0 = π/(λ1 − λ2).
- **Chen et al. inhomogeneity effect:** The same paper cites Chen et al. for showing that high fidelity state transfer can be achieved in polynomial time by applying inhomogeneities near, but not exactly at, the two ends.
- **Ising-chain protocol (arXiv 2510.07481):** For a uniform chain, the fidelity decreases as N^{-1/3} for longer chains. A bounded-coupling Heisenberg design gives perfect transfer at t = τ = π/λ for any chain length, and the authors note that the available coupling strengths are typically bounded in realistic systems.
- **Limits of field-free chains (Kay, arXiv 1906.06223):** The paper states that there are no sets of coupling strengths such that the evolution perfectly transfers a quantum state between the two ends of the chain without the addition of magnetic fields.
- **Coupling caps (arXiv 2412.02321):** This work says that its model's coupling strengths are capped and do not become excessively large as the number of sites grows.

If you need the github.io, Zenodo, or delay-bounded/wave-speed material specifically, a follow-up search with different terms, such as "discrete wave propagation delay bound coupled oscillators", would be needed.


````

### TOOL RESULT  2026-12-30T06:43:18

````
Web search results for query: "discrete dynamical optimal transport flux bound 2 sqrt(p_j p_{j+1}) scaling limit moving frame third order dispersive Fisher information current constraint Gamma-convergence"

Links: [{"title":"discrete to continuum limits of optimal transport with linear growth on periodic graphs","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D2FBCC15E5F1E29EB17BFAB2BED51783/S0956792524000810a.pdf/discrete-to-continuum-limits-of-optimal-transport-with-linear-growth-on-periodic-graphs.pdf"},{"title":"Discretization of Flux-Limited Gradient Flows: ΓΓ\\Gamma-convergence and numerical schemes","url":"https://ar5iv.arxiv.org/html/1910.09843"},{"title":"2026 EuropJourAppliedMath Portinale","url":"https://research-explorer.ista.ac.at/download/18706/22386/2026_EuropJourAppliedMath_Portinale.pdf"},{"title":"Discretization of Flux-Limited Gradient Flows: $\\Gamma$-convergence and numerical schemes","url":"https://arxiv.org/pdf/1910.09843"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1809.01092v1"},{"title":"Scaling limits of discrete optimal transport","url":"https://ar5iv.labs.arxiv.org/html/1809.01092"},{"title":"1. Introduction","url":"https://www.cambridge.org/core/product/D2FBCC15E5F1E29EB17BFAB2BED51783/core-reader"},{"title":"Stochastic homogenization of dynamical discrete optimal transport","url":"https://arxiv.org/pdf/2411.04157"},{"title":"Scaling limits of discrete optimal transport","url":"https://arxiv.org/pdf/1809.01092"},{"title":"Homogenisation of dynamical optimal transport on periodic graphs","url":"https://arxiv.org/pdf/2110.15321"}]

The single search didn't turn up a source for the specific combination in your query. It returned adjacent literature on discrete-to-continuum limits of dynamical optimal transport, but nothing that mentions the $2\sqrt{p_j p_{j+1}}$ flux bound, a moving frame, a third-order dispersive term, or a Fisher information current constraint.

What it did find:

- **Discrete-to-continuum limits with linear growth:** Portinale and Quattrocchi (2024) prove Gamma-convergence for discrete dynamical transport problems with linear-growth costs on periodic graphs. That extends earlier work by Kopfer, Maas and Portinale, which assumed superlinear growth. Their paper is in the European Journal of Applied Mathematics (2024), and it covers scaling limits of 1-Wasserstein transport problems.
- **Scaling limits on meshes:** Gladbach, Kopfer and Maas show an asymptotic upper bound for the discrete transport metric in terms of the 2-Wasserstein distance. The corresponding lower bound may fail in general, but it holds under an isotropy assumption on the mesh, which turns out to be essentially necessary.
- **Homogenisation on periodic graphs:** Gamma-convergence results for dynamical optimal transport on periodic graphs appear in arXiv 2110.15321. That work includes a scaling discussion for Wasserstein-type cost functions.
- **Flux-limited gradient flows:** Matthes's paper (arXiv 1910.09843) proves Gamma-convergence for a chain of JKO steps in a joint limit of spatial refinement and vanishing entropic regularization. It studies nonlinear diffusion with flux limitation, which is the closest match to the "flux bound" part of your query.

Suggested next steps: search for the flux-limited or "flux bound" discrete JKO/Benamou–Brenier literature, or for discrete Fisher information and third-order (Korteweg-type or dispersive) lattice limits, which may use different terminology.


````

### TOOL RESULT  2026-12-30T06:43:18

````
Web search results for query: "exact state transfer spin chain bounded time-dependent couplings minimal time n/2 + c n^{1/3} limit exists variational formula Fisher information Airy"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2303.04804v2"},{"title":"Fast state transfer via loop weights","url":"https://arxiv.org/html/2601.20237v1"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2501.11933"},{"title":"Export citation","url":"https://journals.aps.org/prl/abstract/10.1103/mxrq-7rl4"},{"title":"time optimal transfer of the quantum state in long qubit arrays","url":"https://lims.ac.uk/documents/time-optimal-transfer-of-the-quantum-state-in-long-qubit-arrays.pdf"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10488306"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2601.20237"},{"title":"Automatic spin-chain learning to explore the quantum speed limit","url":"https://arxiv.org/pdf/1802.09248"},{"title":"Exact State Revival in a Spin Chain with Next-To-Nearest Neighbour Interactions","url":"https://arxiv.org/pdf/1610.04796"},{"title":"Asymptotically perfect efficient quantum state transfer across uniform chains with two impurities","url":"https://arxiv.org/pdf/1511.00038"}]

I didn't find a source matching the full query. No result mentions an n/2 + c·n^{1/3} minimal-time limit, an Airy-type asymptotic, or a Fisher-information variational formula. The closest hits are below.

- **Closest match, bounded couplings:** Stepanenko, Chernova and Gorlach (PRL, DOI 10.1103/mxrq-7rl4) treat a nearest-neighbour qubit array where the couplings are time-dependent and the sum of their squares is bounded. They identify the optimal protocol with the quantum speed limit, and the transfer time grows linearly with chain length. Time-Optimal Transfer of the Quantum State in Long Qubit Arrays is the title, and the transfer time scales linearly with the length N of the array. This is the only result that fits the time-dependent, bounded-coupling setting, but it does not give the n/2 + c·n^{1/3} constant or the Airy analysis.
- **Magnetic-field protocols with polynomial time:** Lippner and Shi ("Fast state transfer via loop weights," arXiv 2601.20237, January 2026) use a uniform chain with fields at the second and second-to-last nodes. Their result gives fidelity 1−ε in time O(n/ε), which is a bound rather than an exact minimal-time expansion.
- **Time-optimal QST with long-range interactions:** Jameson et al. (Quantum Sci. Technol. 2024) study optimal-control speed limits for time-dependent Hamiltonians in fully connected systems. Their results are about lower bounds, not the Airy-type expansion.

For the specific asymptotic, a follow-up search on the Airy or cube-root correction in quantum speed limits for spin chains, or on Fisher-information bounds for state transfer, might find the source. Those papers may not be indexed under these terms.


````

### TOOL CALL Bash  2026-12-30T06:43:42

````
command:
cd /WORK/PC-9014388; P=/TOOLS/read_paper.py; python3 -I $P quant-ph/0404152 --grep '(1[5-9])\|(2[0-2])\|control' 2>&1 | cut -c1-200 | head -30; python3 -I $P quant-ph/0404152 --lines 640-740 2>&1 | cut -c1-220 | head -90; python3 -c "
import mpmath as m;m.mp.dps=20;print(m.mpf(3)/4*m.cbrt(4*m.pi**2/3), m.pi/m.sqrt(2)-1, (m.pi/m.sqrt(2)-1)/m.cbrt(2))"
````

### TOOL RESULT  2026-12-30T06:43:42

````
640: Figure 5:
  641: This is a modified version of Figure ( 4 ). Calculating
  642: the optimal initial encoded state on this system will help Alice
  643: and Bob derive suitable control functions for their actual
  644: physical setup in Figure ( 4 ).
  645: 
  646: For the sake of clarity, we describe the method in detail for a
  647: less general configuration, the 1D $XY$ chain. The derivation is
  648: simpler in this case because, as we shall see, the magnetic
  649: control is not needed. The system Hamiltonian is given by
  650: 
  651: $\displaystyle H(t)$
  652: $\displaystyle=$
  653: $\displaystyle\sum_{j=2}^{N-2}J_{j}\left[\sigma^{x}_{j}\sigma^{x}_{j+1}+\sigma^{y}_{j}\sigma^{y}_{j+1}\right]$
  654: 
  655: (22)
  656: 
  657: $\displaystyle\hskip 14.22636pt+J_{A}(t)\left(\sigma^{x}_{1}\sigma^{x}_{2}+\sigma^{y}_{1}\sigma^{y}_{2}\right)$
  658: 
  659: $\displaystyle\hskip 14.22636pt+J_{B}(t)\left(\sigma^{x}_{N-1}\sigma^{x}_{N}+\sigma^{y}_{N-1}\sigma^{y}_{N}\right).$
  660: 
  661: That is, there are some arbitrary fixed $J_{j}$ that specify the
  662: strengths of the $XY$ couplings over the bulk of the chain. The
  663: strengths at the first and last links can be varied over time by
  664: Alice and Bob.
  665: 
  666: We write down a Hamiltonian $\tilde{H}$ of a modified system,
  667: where we have extended the length of the chain in both directions
  668: by adding $N_{P}$ phantom spins to both Alice and Bob’s sides. The
  669: new coupling strengths are chosen to be $1$, and the two strengths
  670: that were time-varying in the original system are now also fixed
  671: at one. So that we can use the same numbering system for the spins
  672: as in Eq. ( 22 ), we let the indices of the spins range into the
  673: negative in the modified system, running from $1-N_{P}$ to $N+N_{P}$.
  674: The modified Hamiltonian is written simply as
  675: 
  676: $\tilde{H}=\sum_{j=1-{N_{P}}}^{N+N_{P}-1}J_{j}\left[\sigma^{x}_{j}\sigma^{x}_{j+1}+\sigma^{y}_{j}\sigma^{y}_{j+1}\right],$
  677: 
  678: (23)
  679: 
  680: where we have extended the definition of $J_{j}$ so that it equals
  681: $1$ for $j=(1-N_{P}),\dots,1$ and for $j=(N-1),\dots,(N+N_{P}-1)$.
  682: 
  683: Next, using the SVD method, we find the best encoded initial state
  684: on the set of spins from index $(1-N_{P})$ to $1$, while assuming
  685: that the target set of spins ranges from $N$ to $(N+N_{P}-1)$. That
  686: is, we are imagining a “modified Alice” that controls the first
  687: $(N_{P}+1)$ spins and a “modified Bob” that controls the last
  688: $(N_{P}+1)$ spins of this extended chain. Recall that the SVD method
  689: depends on a choice of total communication time $T$. As in the
  690: example earlier, we may wish to search over a range of values of
  691: $T$ to find the most suitable value. It is important for the
  692: procedure at hand that we restrict ourselves to states in the
  693: $\mathcal{H}^{(1)}$ subspace (whereas before this restriction was just a
  694: way of making the solution much faster to compute). So, we
  695: calculate $\vec{w}_{1}(T)$, the first right-singular-vector of
  696: $P_{\mathcal{B}\cap\mathcal{H}^{(1)}}e^{-i\tilde{H}^{(1)}T}P_{\mathcal{A}\cap\mathcal{H}^{(1)}}$, where $\tilde{H}^{(1)}$ is the part of $\tilde{H}$
  697: that acts on the $\mathcal{H}^{(1)}$ subspace.
  698: 
  699: Then, we need to be able to calculate the evolution of the state
  700: $\vec{w}_{1}$, over a range of times $t$ from $0$ to $T$. Let
  701: $|\psi(0)\rangle$=$\vec{w}_{1}(T)$, and
  702: $|\psi(t)\rangle=e^{-iH^{(1)}t}|\psi(0)\rangle$. As earlier, the
  703: evolving state is a series of complex coefficients $\psi_{j}(t)$,
  704: where $j$ is the index to a spin site, ranging from $(1-N_{P})$ to
  705: $(N+N_{P}-1)$. We need to know $\psi_{1}(t)$ and $\psi_{N}(t)$ for every
  706: value of $t$ that we wish to calculate $J_{A}(t)$ and $J_{B}(t)$ for.
  707: 
  708: Similarly we use $\phi_{j}(t)$, $j=1,\dots,N$ to denote the
  
[... 1358 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T06:43:49

````
command:
cd /WORK/PC-9014388; cat > probe2/indep.py <<'E'
# independent numeric attack: Lemma 10(b),(c) on random functions, Lemma 8-type growth, mirror identity; plain quadrature, no shared code
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(5)
bad=0;w=9
for t in range(300):
    a=rng.normal(size=6);ph=rng.uniform(0,6.28,6);k=rng.uniform(.3,3,6)
    g0=lambda x:(a*np.cos(k*x+ph)).sum()
    g=lambda x:g0(x)**2 if t%2 else max(g0(x),0)**3
    y=rng.uniform(-3,3);h=10**rng.uniform(-3,-.5);r=1.0
    if t%3==0:                       # cut at a zero of g
        xs=np.linspace(-3,3,4001);v=[g0(x) for x in xs];i=np.where(np.diff(np.sign(v)))[0]
        if len(i):y=xs[i[0]]
    xs=np.linspace(y-r-h,y+r+h,4001);v=np.array([g(x) for x in xs]);K0=v.max();K2=np.abs(np.gradient(np.gradient(v,xs),xs))[3:-3].max()
    K=(K2+2*K0/r**2)*1.001
    pm=quad(g,y-h,y,epsabs=1e-15)[0];pp=quad(g,y,y+h,epsabs=1e-15)[0]
    m=2*np.sqrt(max(pm*pp,0))-(2*h*g(y)-K*h**3)
    w=min(w,m/(K*h**3+1e-300)); bad+=m<-1e-13
print("10b bad",bad,"min margin/Kh^3",w)
bad=0;w=9
for t in range(2000):
    b,c=rng.uniform(-3,3,2);A=lambda x:b*np.sin(x+c)
    z=10**rng.uniform(-5,-2.7);h=z*10**rng.uniform(-1.5,3)
    if h>2e-3: h=2e-3
    g=lambda x:x**6*np.exp(A(x))
    lo=max(z-h,0);x,W=np.polynomial.legendre.leggauss(10)
    I=lambda p,q:(q-p)/2*(W*g((p+q)/2+(q-p)/2*x)).sum()
    q=np.sqrt(I(lo,z)*I(z,z+h))/(h*g(z));D=max(z,h)
    m=(q-1)/(h*h/D/D)*6; w=min(w,m); bad+=m<1
print("10c bad",bad,"min (ratio-1)*6D^2/h^2",w)
E
python3 probe2/indep.py
````

### TOOL RESULT  2026-12-30T06:43:54

````
10b bad 0 min margin/Kh^3 0.0
10c bad 0 min (ratio-1)*6D^2/h^2 2.9948877163304446
````

### TOOL CALL Bash  2026-12-30T06:44:10

````
command:
cd /WORK/PC-9014388/out; python3 - <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("By (c) and Lemma 1, or by collecting at an earlier site, $T_n\\le T_{n'}$ for $n\\le n'$.","If $n\\le n'$, then $T_n\\le T_{n'}$: apply Lemma 1 with $n$ to the path of a transfer to $n'$.")
r("If $g(x)>0$ take $v=\\sqrt{2g(x)/K}\\le r$. If $g(x)=0$ let $v\\to0$.","If $g(x)>0$ take $v=\\sqrt{2g(x)/K}$, which is at most $r$ because $K\\ge2K_0/r^2$. This gives $|g'(x)|\\le\\sqrt{2g(x)K}$. If $g(x)=0$ let $v\\to0$. (If $K=0$ then $g=0$ and there is nothing to prove.)")
r("In general, integration by parts with $\\partial_s\\rho=-\\partial_y\\partial_sG$ (in integrated form) gives","In general, integration by parts gives $\\beta_R=-\\int G\\,\\partial_yX_R\\,dy$ and $\\int_y^\\infty\\rho X_R=GX_R+\\int_y^\\infty G\\,\\partial_zX_R\\,dz$. Differentiate in $s$ and integrate the terms with $\\partial_s\\partial_yX_R$ by parts once more. This gives")
r("The solution has three parts. First, moving","The solution has three parts. First, shifting")
r("collect the tails (Haselgrove, and Zhang and Cui, Section 5)","collect the tails (the idea is in Haselgrove, where the added sites are called phantom spins, and in this form in Zhang and Cui, Section 5)")
s+="""
**Sources.** X. Zhang and Z. Cui, *Shaping a wave at the speed limit*, https://github.com/DelicateNorman/exact-transfer-delay (commit ef9d5b501e98622c542afe9593faa0c0d077126a). H. L. Haselgrove, *Optimal state encoding for quantum walks and quantum communication over spin systems*, https://arxiv.org/abs/quant-ph/0404152.
"""
open('proof.md','w').write(s)
v=open('verify.py').read()
def r2(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
r2('''def check_packet():
    ok, worst = True, np.inf
''','''def check_packet():
    ok, worst = True, np.inf
    # the S-derivative of the right mass, by differences, against zeta U/(3 S^(2/3)), unnormalised
    def mass(S, y, z1=64.0):
        e = np.linspace(y / S**(1 / 3), z1, 400)
        x = (e[1:] + e[:-1])[:, None] / 2 + (e[1:] - e[:-1])[:, None] / 2 * GX
        return float(((e[1:] - e[:-1])[:, None] / 2 * GW * np.exp(log_phi(x, z1))).sum())
    for S, y in ((0.02, 0.5), (0.3, 2.0), (1.0, -3.0)):
        e, z = 1e-5 * S, y / S**(1 / 3)
        num = (mass(S + e, y) - mass(S - e, y)) / (2 * e)
        ok &= abs(num / (z * np.exp(float(log_phi(z, 64.0))) * S**(-1 / 3) / (3 * S**(2 / 3))) - 1) < 1e-6
    say(f"  formula for the time derivative of the right mass of the packet: {ok}")
''')
open('verify.py','w').write(v)
E
python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-170; grep -n ';' proof.md; date -u; python3 -V; python3 -c "import numpy,mpmath;print(numpy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-30T06:44:39

````
exit 0
Profile (Lemma 9)
  profile: smallest sampled R*sqrt(q) = 8.046 (needed 5), derivative error 1.6e-29
  negative control, profile without the 15/sqrt(q) term violates the inequality: True
Lattice lemmas (Lemmas 3, 4, 5, 10)
  edge polynomial of Lemma 10(c), exact coefficients: True
  coarse graining: largest (d_s G - M)/(eta^2 rho) for eta = 0.4, 0.2, 0.1, 0.05: 0.001, 0.001, 0.001, 0.001
  strip protocol currents, balance and duration bound with C1 = 11: True
  monotone coupling moves mass to the left only: True
  amplitude equation, 12 bonds, T = 12.566: arrival probability 1 - 4.8e-10, controls in [0.000, 1.000]
Packet on the lattice (Corollary 11)
  formula for the time derivative of the right mass of the packet: True
  packet on the lattice: smallest margin over all cuts 1.74e-06 (must be positive)
  negative control, the same packet with cubic ends violates the current bound: True
Start and cut comparisons (Lemma 14, inequality (6.2))
  s0=0.1 R0=25 lambda=300: log(H/A) <= -11.77, log(kappa U/A) <= -1618.6, log(kappa U/(lambda^4 E)) >= 1589.9: True
  s0=0.01 R0=25 lambda=800: log(H/A) <= -11.56, log(kappa U/A) <= -2014.8, log(kappa U/(lambda^4 E)) >= 1982.1: True
  s0=0.001 R0=25 lambda=2500: log(H/A) <= -12.24, log(kappa U/A) <= -2909.5, log(kappa U/(lambda^4 E)) >= 2927.6: True
  s0=1e-06 R0=25 lambda=20000: log(H/A) <= -12.08, log(kappa U/A) <= -2318.4, log(kappa U/(lambda^4 E)) >= 2256.9: True
  negative control, without the delay delta both comparisons fail: True
Middle phase at the cut (Proposition 13)
  right cut, lambda=300, 68 cuts, 50 digits: smallest margin/(h^3 kappa U) = 0.06493, smallest current positive: True
  negative control, second packet too small: the bound fails: True
CLAIM 1: PASS (existence and formula of the limit REST ON THE WRITTEN PROOF. Tested: all ingredients below passed)
CLAIM 2: PASS (controls in [0,1] and vanishing error REST ON THE WRITTEN PROOF. Tested: all constructed currents are nonnegative)
CLAIM 3: PASS (profile inequality of Lemma 9(i) on dense grids for seven values of zeta_1)
CLAIM 4: PASS (edge polynomial (exact), point transfers, exchange, coarse graining (samples))
CLAIM 5: PASS (start packet dominates and second packet dominates at the cut, four parameter sets)
CLAIM 6: PASS (lattice current bound for the packet at every cut and for the truncated tail at the cut (samples))
Wed Dec 30 06:44:39 UTC 2026
Python 3.12.9
2.3.4 1.4.1
````

### TOOL CALL Bash  2026-12-30T06:45:06

````
command:
cd /WORK/PC-9014388/out; python3 - <<'E'
v=open('verify.py').read()
def r2(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
r2('log(H/A) <= {a:.2f}, log(kappa U/A) <= {b:.1f}, "','largest sampled log(H/A) {a:.2f} and log(kappa U/A) {b:.1f}, "')
r2('f"log(kappa U/(lambda^4 E)) >= {c:.1f}: {good}"','f"smallest sampled log(kappa U/(lambda^4 E)) {c:.1f}: {good}"')
r2('dominates at the cut, four parameter sets"','dominates at the cut, four parameter sets (samples)"')
open('verify.py','w').write(v)
E
cat > README.md <<'E'
# The first correction to the fastest exact transfer time converges

**Question.** A chain has sites 0 to n and controls |u_j(t)| <= 1 on each bond. T_n is the least time for exact transfer from site 0 to site n. Does (T_n - n/2)/n^{1/3} converge?

**Answer. Yes.** The limit exists for the full sequence and all measurable controls. It equals L*/2, where L* is the least value of an explicit variational problem for probability measures on the line. The complete proof is in `proof.md`.

**The variational problem.** Mass must move from the half line y <= 0 at time s = 0 to the half line y >= -L at time s = 1/2. For every smoothing of the path by a sech^2 kernel, the smoothed density rho and its mass G to the right of y must satisfy dG/ds <= rho''/3 - (rho')^2/(4 rho), in integrated form. L* is the least L for which such a path exists.

## Claims

1. (Theorem 1, written proof) lim (T_n - n/2)/n^{1/3} exists, is finite and equals L*/2. The least value L* is attained.
2. (Theorem 2, written proof) The limit is the same for controls restricted to 0 <= u_j <= 1. It is also the double limit for transfer with error eps when first n tends to infinity and then eps tends to 0. The second statement uses that the limit is positive, which is due to Zhang and Cui.
3. (Lemma 9) An explicit self-similar packet with compact support satisfies the limiting current inequality with strict slack, and its tail is optimal up to a power.
4. (Lemmas 3, 4, 5, 10) Facts on the lattice: point transfers in time N/2 + 11(N^{1/3}+1), free exchange of a state for one further to the left, the coarse graining inequality, and the current bound near the ends of a packet.
5. (Lemma 14 and inequality (6.2)) The packet emitted from the source dominates the state of the middle phase, and a second, exponentially small packet dominates the tail where it is cut.
6. (Corollary 11 and Proposition 13) The packet and the truncated path respect the bond limits on a fine lattice.

Claims 1 and 2 rest on the written proof. The program cannot test a limit. For them it reports only that the ingredients pass. For claims 3 to 6 it tests samples, except for the edge polynomial, which is checked in exact arithmetic. These claims are also proved in `proof.md`.

## Idea of the proof

* Lower bound: transfers of near-optimal length, rescaled, have a limit path by compactness, and the limit path is admissible in the variational problem.
* Upper bound: take any admissible path. Its smoothed version has tails everywhere, but an exact transfer must start and end with compact support. The first and last short pieces of the path are discarded and replaced by the explicit packet. This works because replacing a state by one that is further to the left costs no time in the moving frame at this order. In the middle, each tail is cut at a front moving with the group speed of the tail, on top of the second packet.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about half a minute on one core). The output is in `check_output.txt`. The program contains five negative controls.

## What was known and what is new

The closest earlier result is X. Zhang and Z. Cui, "Shaping a wave at the speed limit". They proved 0.31 <= liminf <= limsup < C_0 = (3/4)(4 pi^2/3)^{1/3} < 1.771 and stated the existence of the limit as open. The current form of the problem, the collection of the tails at the ends (an idea of Haselgrove), the strip protocol, and a cell lemma for smooth packets are theirs. New here are the existence of the limit, the formula L*/2, the compactness argument, the truncation, the explicit packet, and Theorem 2. A related law d/2 + Theta(d^{1/3}) for a sensing task with an operator norm limit (A. Scorchsoft repository, SENSOR.md) treats a different constraint and leaves convergence open.

## What stays open

The value of L*, a rate of convergence, and the shape of the minimizers. The best proved bounds on the limit are still 0.31 <= limit < 1.771.
E
sed -i 's/(A. Scorchsoft repository, SENSOR.md)/(repository andrew-scorchsoft\/physics, SENSOR.md)/' README.md
python3 - <<'E'
s=open('sources.md').read()
a="  Taken: the introduction and the start of Section III on end control. Its equations (17) to (21) were not checked at this step.\n"
assert a in s
s=s.replace(a,"  Taken: the introduction and the section on end control. It adds phantom spins at both ends and lets the controlled end couplings reproduce the evolution of the longer chain on the inner sites. This is the idea behind collecting the tails.\n")
open('sources.md','w').write(s)
E
cat >> log.md <<'E'
- 2026-12-30 06:14 UTC. Start of the main session. Public issue search: no answer posted.
- 2026-12-30 06:20 to 06:38 UTC. Routes for the truncation step. Cutting the smoothed path at a front and returning the mass by a global renormalisation fails where the density has gaps. Filling the gaps by an extra broad density fails because the filler cannot return to the target. Joining a forward and a backward path at half time works only with extra fillers. The solution discards the first and last short pieces of the limit path, replaces them by an explicit self-similar packet, and uses that moving mass to the left is free.
- 2026-12-30 06:38 UTC. First complete written proof.
- 2026-12-30 06:42 UTC. The checker found an error in the formula for the time derivative of the right mass of the packet (a factor S to the power 1/3). Corrected in the proof and in the program. The argument is unchanged, since only the sign of the slack matters.
- 2026-12-30 06:43 UTC. Independent random tests of the lattice lemmas passed. Four fresh web searches (exact claim, thesis, personal pages and Zenodo, general theorem) and citation lists found no earlier answer. The end control section of Haselgrove was read.
- 2026-12-30 06:44 UTC. Full run of the checker passed. A direct test of the corrected formula was added.
E
python3 -I verify.py > check_output.txt; echo exit $?; grep -c PASS check_output.txt; grep -n ';' README.md log.md sources.md proof.md check_output.txt | head; cat ../code_search.md | grep -i -n 'sensor' | head -5; date -u
````

### TOOL RESULT  2026-12-30T06:45:36

````
exit 0
6
Wed Dec 30 06:45:36 UTC 2026
````

### TOOL CALL Bash  2026-12-30T06:46:04

````
command:
cd /WORK/PC-9014388/out; sed -i 's/contains five negative controls/contains four negative controls/' README.md; cp ../probe2/indep.py /tmp/x_indep_unused 2>/dev/null; rm -f /tmp/x_indep_unused; mkdir -p src runs; cp ../probe2/indep.py src/random_lemma10.py; python3 -I src/random_lemma10.py > runs/random_lemma10.txt; cat runs/random_lemma10.txt
python3 - <<'E'
import json
src=[
"X. Zhang and Z. Cui, Shaping a wave at the speed limit, https://github.com/DelicateNorman/exact-transfer-delay/blob/ef9d5b501e98622c542afe9593faa0c0d077126a/proof.md, the question, the bounds 31/100 and C_0, the current form, the collection of tails, the strip protocol, the cell lemma",
"H. L. Haselgrove, quant-ph/0404152, https://arxiv.org/abs/quant-ph/0404152, end control with phantom spins, the idea behind collecting the tails",
"Continuous family of time-optimal control protocols for various constraints, arXiv 2611.41638, https://arxiv.org/abs/2611.41638, the same limit per bond for 3 and 4 sites, no asymptotics",
"A. Kay, Interfacing with Hamiltonian Dynamics, arXiv 0807.4025, https://arxiv.org/abs/0807.4025, approximate transfer in time O(N + N^{1/3} log eps)",
"D185. A sensor with time to change its settings, https://github.com/andrew-scorchsoft/physics/blob/HEAD/explorations/observer-limits/SENSOR.md, a related d/2 + Theta(d^{1/3}) law under a different constraint, convergence left open",
"L. Banchi and coauthors, arXiv 1105.6058, https://arxiv.org/abs/1105.6058, N^{1/3} arrival delay for a static chain",
"Homogenisation of dynamical optimal transport on periodic graphs, arXiv 2110.15321, https://arxiv.org/abs/2110.15321, abstract and introduction, leading order limits of discrete transport"]
d=dict([setup field],claim="full solution",
title="Yes, (T_n-n/2)/n^{1/3} converges, and the limit is the value of an explicit variational problem",
open_part="The question whether the limit of (T_n-n/2)/n^{1/3} exists for independently bounded, measurable, time-dependent couplings. The proposers state it as open after proving 0.31 <= liminf <= limsup < C_0.",
builds_on="None",
result="The limit of $(T_n-n/2)/n^{1/3}$ exists, for the full sequence of chain lengths and all measurable controls. It equals $L^*/2$, where $L^*$ is the least lag of a path of probability measures that starts in $y\\le 0$ at $s=0$, ends in $y\\ge -L$ at $s=1/2$, and whose smoothed density $\\rho$ with right mass $G$ satisfies $\\partial_s G\\le \\rho''/3-(\\rho')^2/(4\\rho)$ in integrated form. The least value is attained. The lower bound follows by compactness of rescaled near-optimal transfers. For the upper bound every admissible path is turned into exact transfers on all long chains: its first and last short pieces are replaced by an explicit self-similar packet, and its tails are cut at a moving front on top of a second, exponentially small packet. The limit is the same for controls restricted to $0\\le u_j\\le 1$, and the same for transfer with error tending to zero after $n$ tends to infinity. With the bounds of Zhang and Cui the limit lies between 0.31 and 1.771. Its exact value stays open.",
checker_note="The theorem rests on the written proof in proof.md. verify.py tests its explicit inequalities and constructions on samples, one polynomial identity in exact arithmetic, and four negative controls, and it says for each claim what was tested.",
sources=src,software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, scipy 1.16.3 (only for src/random_lemma10.py)",
notes=["Method: convex current formulation, compactness for the lower bound, explicit self-similar packet and free leftward exchange for the upper bound",
"Hypotheses: exactly those of the question, real measurable controls with |u_j| <= 1, all n",
"The statement on vanishing error uses that the limit is positive, which follows from the lower bound 31/100 of Zhang and Cui",
"Open: the value of L*, a rate of convergence, the shape of the minimizers",
"Closest earlier result: X. Zhang and Z. Cui, bounds 0.31 <= liminf <= limsup < C_0 < 1.771, existence stated as open. New: existence, the formula, the compactness argument, the truncation, the explicit packet",
"The current form, the collection of tails, the strip protocol and the first cell lemma are due to earlier work and are credited"],
[setup field])
assert len(d['title'])<=110,len(d['title'])
t=json.dumps(d,indent=1,ensure_ascii=False); assert ';' not in t
open('summary.json','w').write(t)
E
cat >> ../notes.md <<'E'
## Self-review checklist (06:50)
- Direction of bounds: Gamma_A lower sums/upper norm in compare(); H, U upper sums. C1=11 upper (10.37 N^{1/3}+4.8). R>=5/sqrt q proven, sampled 8.05. Only upper bound of G_s used in claim of Prop 13.
- Printed numbers: C_0=1.77068.. <1.771 ok. 0.31 lower ok.
- PASS wording: claims 1,2 say REST ON WRITTEN PROOF. - Ends of ranges: sigma=lam^-3, S->1, zeta_1=64, N=0,1, y at ends, K=0 in Lemma 10(b) done.
- Model: same T_n, all measurable controls, all n (monotone T_n + jumps<=4). - Claim type: full solution. - Closest earlier named.
- Found and fixed: S-derivative factor S^{2/3}.
E
cat >> log.md <<'E'
- 2026-12-30 06:47 UTC. Report files written. Last public issue search before finishing: no answer posted.
E
grep -n ';' log.md README.md | head -3; python3 -I /TOOLS/list_issues.py PC-9014388 | head -3; python3 -I /TOOLS/list_issues.py PC-9014388 --comments 14388 | cut -c1-200 | tail -4; ls; sed -n 218,252p proof.md
````

### TOOL RESULT  2026-12-30T06:46:10

````
10b bad 0 min margin/Kh^3 0.0
10c bad 0 min (ratio-1)*6D^2/h^2 2.9948877163304446
0 issue(s) name PC-9014388
0 issue(s) name PC-9014388
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
The regions of the right cut lie in $y\ge y_R$ and those of the left cut in $y\le-L'-y_R$. Hence $1-X_RX_L=(1-X_R)+(1-X_L)$ and $f$ is a probability density. It has compact support. The construction is mirror symmetric: the construction for $\mu^\sharp$ gives $f^\sharp(s,y)=f(\frac12-s,-y-L')$. The supports of $U_R$ and $U_L$ satisfy $\operatorname{supp}U_R\subset[y_R-15,\infty)$ and $\operatorname{supp}U_L\subset(-\infty,-L'-y_R+15]$, as $\sigma\le1$. We take $\lambda$ so large that $y_R\ge40$.

**Proposition 13.** If $\lambda\ge\lambda_0(s_0,L)$ and then $h\le h_0$, the cell masses (4.1) of $f$, $s_a=s_0$, form a positive path for $s\in[s_0,\frac12-s_0]$ and any offset.

*Proof.* Let $H(s,y)=\int_y^\infty g$. By Corollary 11 the parts $\kappa U_R$, $\kappa U_L$ satisfy (1.1) with nonnegative currents.

*Between the cuts.* Let $y$ be in the interval from $\frac1\lambda$ to the right of the left cut position to $B-\frac1\lambda$. There $g=\rho$ on $[y-h,y+h]$ and $H=G$. By Lemma 10(a) with (2.1), and Lemma 12(b),
$$2\sqrt{P_-[g]P_+[g]}\ge2h\rho+h^3M(\rho)-C_\lambda h^5\rho\ge2h\rho+h^3\partial_sG+h^3(s_0-C_\lambda h^2)\rho .$$
So the upper bound holds for small $h$. On this compact set of $(s,y)$ the function $\rho$ is bounded below by a positive constant, hence $2h\rho+h^3\partial_sG\ge2h\rho-C_\lambda h^3\ge0$ for small $h$.

*At the right cut.* Let $y\ge B-\frac1\lambda$. Put
$$E(s)=\exp\big(-\tfrac16\lambda^3s_0-\lambda\delta-\tfrac16\lambda^3\sigma\big).$$
Since $s\le s_0+\sigma$ and $\lambda B=\frac14\lambda^3s_0+1+\frac14\lambda^3\sigma$, Lemma 12(c) with $\mu=\lambda$ gives $G(s,y)\le CE$ for $y\ge B-\frac3\lambda$. By (2.1), $|\partial_y^i\rho|\le C\lambda^{i+1}E$ there. Also $\beta_R\le G(s,B)\le CE$. Hence
$$|\partial_y^ig|\le C\lambda^{i+1}E\qquad(y\ge B-\tfrac3\lambda,\ i=0,1,2).\tag{6.1}$$

*Claim:* $\partial_sH\le C\lambda^3E$ for $y\ge B-\frac1\lambda$. For $y\le B$ we have $H=G$ and $\partial_sG\le M(\rho)\le C\lambda^2\rho\le C\lambda^3E$. In general, integration by parts gives $\beta_R=-\int G\,\partial_yX_R\,dy$ and $\int_y^\infty\rho X_R=GX_R+\int_y^\infty G\,\partial_zX_R\,dz$. Differentiate in $s$ and integrate the terms with $\partial_s\partial_yX_R$ by parts once more. This gives
$$\beta_R'=-\int\partial_sG\,\partial_yX_R\,dy-\int\rho\,\partial_sX_R\,dy,$$
and, with $W_R(y)=\int_y^\infty w_R$,
$$\partial_sH=X_R\,\partial_sG+\int_y^\infty\partial_sG\,\partial_zX_R\,dz+\int_y^\infty\rho\,\partial_sX_R\,dz+\beta_R'W_R+\beta_R\,\partial_sW_R .$$
Here $\partial_yX_R\le0$ and $\partial_sX_R=-\lambda B'\chi'\ge0$. For $B\le y\le B+\frac1\lambda$, $W_R=1$ and $\partial_sW_R=0$, so
$$\partial_sH=X_R\,\partial_sG+\int_{-\infty}^y\partial_sG\,|\partial_zX_R|\,dz-\int_{-\infty}^y\rho\,\partial_sX_R\,dz .$$
The last term is not positive. Since $\partial_sG\le C\lambda^3E$ on the support of $\partial_zX_R$ and $\int|\partial_zX_R|=1$, the claim holds. For $y\ge B+\frac1\lambda$ the terms with $X_R$ vanish and $\partial_sH=\beta_R'W_R+\beta_RB'w_R$. The formula for $\beta_R'$ gives $\beta_R'\le C\lambda^3E$, and $\beta_RB'w_R\le CE\cdot\lambda^2\cdot\lambda$. This proves the claim. The point is that only the upper bound of $\partial_sG$ enters. By the lower bound in Lemma 12(b) the same formulas give $\partial_sH\ge-C_\lambda$.

*The second packet dominates.* Let $B-\frac1\lambda\le y\le B+\frac3\lambda$. Then $y-y_R=\frac{\lambda^2\sigma}4+v$ with $0\le v\le\frac4\lambda$. The function $x\mapsto\frac43x^{3/2}\sigma^{-1/2}$ has first derivative $\lambda$ at $x=\lambda^2\sigma/4$ and second derivative $(x\sigma)^{-1/2}\le\frac2{\lambda\sigma}$ for $x\ge\lambda^2\sigma/4$. As $\sigma\ge\lambda^{-3}$,
$$\frac43\frac{(y-y_R)^{3/2}}{\sigma^{1/2}}\le\frac{\lambda^3\sigma}6+\lambda v+\frac{v^2}{\lambda\sigm
[... 1405 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T06:46:20

````
command:
cd /WORK/PC-9014388/out; sed -i 's/This is the only place where \$\\lambda\$ must be large compared with \$1\/\\delta\$\./Here, as in Lemma 14, the gain $e^{\\lambda\\delta\/2}$ comes from the delay $\\delta$./' proof.md; grep -c 'as in Lemma 14, the gain' proof.md
echo '
`src/random_lemma10.py` is a separate random test of Lemma 10(b) and 10(c), with its output in `runs/random_lemma10.txt`.' > /tmp/pc9014388_add.txt; sed -i '/^The output is in\|^`python3 -I verify.py`/r /tmp/pc9014388_add.txt' README.md; rm /tmp/pc9014388_add.txt
D=$(date -u +%H:%M); sed -i "s/^- 2026-12-30 06:47 UTC\./- 2026-12-30 $D UTC./" log.md; tail -2 log.md | cut -c1-80; sed -n 36,46p README.md; python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt | cut -c1-14; python3 -I -c "import json;print(json.load(open('summary.json'))['setup field'])"; rm -rf __pycache__; date -u; grep -rn 'notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]' . | head
````

### TOOL RESULT  2026-12-30T06:46:49

````
1
- 2026-12-30 06:44 UTC. Full run of the checker passed. A direct test of the cor
- 2026-12-30 06:46 UTC. Report files written. Last public issue search before fi

The value of L*, a rate of convergence, and the shape of the minimizers. The best proved bounds on the limit are still 0.31 <= limit < 1.771.
exit 0
CLAIM 1: PASS 
CLAIM 2: PASS 
CLAIM 3: PASS 
CLAIM 4: PASS 
CLAIM 5: PASS 
CLAIM 6: PASS 
[setup value]
Wed Dec 30 06:46:49 UTC 2026
````

## ASSISTANT  2026-12-30T06:46:51

Done.

## USER  2026-12-30T06:59:03

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T06:59:07

````
command:
cd /WORK/PC-9014388; date -u; ls -la . out | head -50; wc notes_review.md; head -c 24000 notes_review.md
````

### TOOL RESULT  2026-12-30T06:59:07

````
Wed Dec 30 06:59:07 UTC 2026
.:
total 184
drwxrwxr-x    8 user user  4096 Dec 30 06:59 .
drwxrwxr-x 1576 user user 69632 Dec 30 06:59 ..
-rw-rw-r--    1 user user  5494 Dec 30 04:13 notes_statement.md
-rw-rw-r--    1 user user 10320 Dec 30 06:06 code_search.md
drwxrwxr-x    5 user user  4096 Dec 30 06:12 dl
drwxrwxr-x    2 user user  4096 Dec 30 04:03 input
-rw-rw-r--    1 user user  2745 Dec 30 06:46 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 06:46 out
-rw-rw-r--    1 user user  4342 Dec 30 04:13 notes_plan.md
-rw-rw-r--    1 user user  8049 Dec 30 06:13 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 06:13 probe
drwxrwxr-x    2 user user  4096 Dec 30 06:43 probe2
-rw-rw-r--    1 user user  7895 Dec 30 06:59 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 30 06:12 runs

out:
total 96
drwxrwxr-x 4 user user  4096 Dec 30 06:46 .
drwxrwxr-x 8 user user  4096 Dec 30 06:59 ..
-rw-rw-r-- 1 user user  4091 Dec 30 06:46 README.md
-rw-rw-r-- 1 user user  2485 Dec 30 06:46 check_output.txt
-rw-rw-r-- 1 user user  2830 Dec 30 06:46 log.md
-rw-rw-r-- 1 user user 40356 Dec 30 06:46 proof.md
-rw-rw-r-- 1 user user  3988 Dec 30 06:46 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 06:46 runs
-rw-rw-r-- 1 user user  2785 Dec 30 06:45 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 06:46 src
-rw-rw-r-- 1 user user 19456 Dec 30 06:45 verify.py
  62 1375 7895 notes_review.md
[setup line removed]
Closest earlier result: X. Zhang and Z. Cui, "Shaping a wave at the speed limit" (github.com/DelicateNorman/exact-transfer-delay, commit ef9d5b50, eq. (2)): 31/100 <= liminf <= limsup < C_0 = 1.7707, existence of the limit stated as open
[setup line removed]

# Review report, PC-9014388 (2026-12-30, 06:47 to 06:58 UTC)

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Open chain, sites 0..n, hbar=1, only H_{j,j+1}=u_j(t), real measurable, independent, abs(u_j) <= 1 a.e., all bonds may be active | same model, no narrowing | proof.md Section 0 and Lemma 1 (both directions between controls and currents) |
| T_n = infimum of times for exact arrival at site n up to phase, x(T) = +-e_n | same quantity | Lemma 1. The lower bound uses any solution of (0.1). The upper bound builds x >= 0 with x(T) = e_n |
| Does lim (T_n - n/2)/n^{1/3} exist? Proof or disproof | settled, answer yes | Theorem 1: full sequence of n, all measurable controls. liminf side by Corollary 7, limsup side by Sections 3 to 7 |

No "for large n" restriction beyond what a limit means, no extra hypothesis, no changed norm. The value L*/2 is a bonus and is not computed. "Full solution" is the right claim type.

## What I checked and how

Proof, line by line (all of proof.md, 308 lines). I rederived by hand:
- Lemma 1 (tail collection, Lipschitz x_j, equation on the zero set). Lemma 2(c) index check. Lemma 3 (current balance at interior and end sites, duration bound: 1/v <= (1+1.29 theta^2)/2, total <= N/2 + 10.4 N^{1/3} + 4.8). Lemma 4 (monotone coupling, distances in [0,N]).
- Lemma 5: full expansion. Coefficients 1/4 + 1/12 = 1/3 for rho'' and 1/4 for rho'^2/rho. Cross-check of M: for the free Airy front (u = 1, rho = a^2, a_s = -a
[... 5987 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T06:59:08

````
command:
cd /WORK/PC-9014388; python3 -I /TOOLS/list_issues.py PC-9014388 | head -5; python3 -I /TOOLS/list_issues.py PC-9014388 --comments 14388 | cut -c1-400 | tail -8
````

### TOOL RESULT  2026-12-30T06:59:09

````
0 issue(s) name PC-9014388
0 issue(s) name PC-9014388
````

### TOOL CALL Bash  2026-12-30T06:59:56

````
command:
cd /WORK/PC-9014388/out; cp -r . ../out_before_review; python3 - <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# 1 positivity
r("It is finite and equals $L^*/2$, and the infimum $L^*$ is attained.","It is finite and positive, it equals $L^*/2$, and the infimum $L^*$ is attained.")
r("Theorem 1 does not use their bounds. Theorem 2(b) uses only that $\\lim c_n>0$, which follows from their lower bound.","Neither theorem uses their bounds. Positivity of the limit, which Theorem 2(b) needs, is proved in Lemma 8'.")
r("**Mirror symmetry.** For","""**Lemma 8' (positivity).** $\\mathcal A_0=\\emptyset$.

*Proof.* Let $(\\mu_s)\\in\\mathcal A_0$. Adding the two bounds of Lemma 8 with $L=0$ gives $\\int\\cosh(\\mu y)\\,d\\mu_s\\le e^{\\mu^3/24}$ for all $\\mu>0$ and all $s$. Since $\\cosh x\\ge1+x^2/2$, $\\int y^2\\,d\\mu_s\\le2(e^{\\mu^3/24}-1)/\\mu^2$, which tends to $0$ as $\\mu\\to0$. So $\\mu_s=\\delta_0$ for all $s$, $\\rho_\\lambda=k_\\lambda$, and the left side of (0.2) is $0$. But $k_\\lambda'(0)=0$ and $k_\\lambda''(0)=-\\lambda^3$, so $M(k_\\lambda)(0)=-\\lambda^3/3<0$, and (0.2) fails at $y=0$. $\\square$

**Mirror symmetry.** For""")
i=s.index("**Lemma 8 (tails of the class).**"); 
r("Hence $\\liminf c_n=\\limsup c_n=L^*/2$, and the infimum is attained. $\\square$","Hence $\\liminf c_n=\\limsup c_n=L^*/2$, and the infimum is attained. By Lemma 8' it is not attained at $0$, so $L^*>0$. $\\square$")
r("This uses $c^*>0$.","This uses $c^*>0$, which is part of Theorem 1.")
r(" Theorem 2(b) also uses $\\liminf c_n\\ge31/100$ of Zhang and Cui, only through $c^*>0$."," The numerical bounds of Zhang and Cui are quoted for comparison only.")
r("The only outside inputs to Theorem 1 are","The only outside inputs to Theorems 1 and 2 are")
# 3 Lemma 5
r("and $k_\\lambda(y+v)\\le Ck_\\lambda(y)$ for $|v|\\le2/\\lambda$.","and $|(\\ln k_\\lambda)'|\\le2\\lambda$, so $k_\\lambda(y+v)\\le e^{2\\lambda|v|}k_\\lambda(y)$ for all $v$. The factor is at most a universal constant for $|v|\\le2/\\lambda$, and at most $C_\\lambda=e^{2\\lambda}$ for $|v|\\le1$.")
r("Taylor expansion at the midpoint and (2.1) give $\\kappa_j","All shifts below are at most $\\eta\\le1$. So every Taylor remainder is bounded with $k_\\lambda(y+v)\\le e^{2\\lambda}k_\\lambda(y)$, also when $\\eta>2/\\lambda$, and this factor goes into $C_\\lambda$. Taylor expansion at the midpoint gives $\\kappa_j")
# 4 Lemma 3
r("For probability vectors $p,q$ on $\\mathbb Z$ write","*Remark.* The constant $C_1=11$ is not optimized, and the bound exceeds the true duration of the strip protocol by an amount of order $N^{1/3}$. Only the form $N/2+O(N^{1/3}+1)$ is used, because the exchanges in Section 7 have $N\\le2\\tau W^3+1$ with $\\tau\\to0$.\n\nFor probability vectors $p,q$ on $\\mathbb Z$ write")
# 6 class
r("**Theorem 1.** The limit","""*Remark on (A2).* The smoothing only gives a meaning to the inequality $\\partial_sG\\le M(\\rho)$ for measures. If $\\mu_s$ has a smooth positive density $\\rho$ with bounded derivatives and integrable $M(\\rho)$ which satisfies $\\partial_sG\\le M(\\rho)$ pointwise, then (A2) holds, because $M$ is concave and homogeneous of degree one, so $M(\\rho)*k_\\lambda\\le M(\\rho*k_\\lambda)$ by Jensen's inequality. We do not evaluate $L^*$.

**Theorem 1.** The limit""")
open('proof.md','w').write(s)

v=open('verify.py').read()
def r2(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
r2('''"existence and formula of the limit REST ON THE WRITTEN PROOF. Tested: all ingredients below passed"''','''"existence, positivity and formula of the limit are proved in proof.md, not tested. All ingredients tested below passed"''')
r2('''"controls in [0,1] and vanishing error REST ON THE WRITTEN PROOF. Tested: all constructed currents are nonnegative"''','''"controls in [0,1] and vanishing error are proved in proof.md, not tested. All constructed currents tested were nonnegative"''')
r2('''        say(f"CLAIM {n}: {'PASS' if good else 'FAIL'} ({text})")''','''        # claims 1 and 2 are theorems about a limit, a program cannot pass them
        word = "FAIL (an ingredient failed)" if not good else "PROOF ONLY" if n <= 2 else "PASS"
        say(f"CLAIM {n}: {word} ({text})")''')
r2("says what was tested.","says what was tested, and claims 1 and 2 are reported as PROOF ONLY.")
open('verify.py','w').write(v)

t=open('README.md').read()
def r3(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r3("L* is the least L for which such a path exists.","L* is the least L for which such a path exists. We do not evaluate L*.")
r3("exists, is finite and equals L*/2.","exists, is finite and positive, and equals L*/2.")
r3(" The second statement uses that the limit is positive, which is due to Zhang and Cui."," The second statement needs that the limit is positive. This is proved here (Lemma 8'), so it does not depend on the lower bound 0.31 of Zhang and Cui, which is not peer reviewed.")
r3("The program cannot test a limit. For them it reports only that the ingredients pass.","The program cannot test a limit. It reports them as PROOF ONLY, or as FAIL if one of the tested ingredients fails.")
r3("## What was known and what is new\n","""An end-to-end numerical run of the construction is not possible, because Lemma 14 and inequality (6.2) need very large lambda. A reader who wants to check the new part first should start with Proposition 13 (at the right cut) and Lemma 14, case (4).

## What was known and what is new
""")
r3("## What stays open\n","""The question is new. It was posed on 2026-12-30 by Zhang and Cui, together with their bounds. We found no older source that states it, so its open status rests on their note and on our own literature search.

## What stays open
""")
open('README.md','w').write(t)

l=open('log.md').read()
a="- 2026-12-30 06:20 to 06:38 UTC. Routes for the truncation step."
assert l.count(a)==1
l=l.replace(a,"- 2026-12-30 06:38 UTC. Summary of the routes tried for the truncation step since the start of the session.")
open('log.md','w').write(l)

import json
d=json.load(open('summary.json'))
def sub(k,a,b):
    assert d[k].count(a)==1,a; d[k]=d[k].replace(a,b)
sub('result',"exists, for the full sequence","exists and is positive, for the full sequence")
sub('result',"Its exact value stays open.","The number $L^*$ is not evaluated.")
sub('checker_note',"and it says for each claim what was tested.","and it reports the two theorems as PROOF ONLY.")
n=d['notes']; i=[k for k,x in enumerate(n) if x.startswith("The statement on vanishing error")][0]
n[i]="Positivity of the limit is proved here (Lemma 8'), so no result depends on the unrefereed bound 31/100 of Zhang and Cui"
n.append("The question was posed on 2026-12-30 by Zhang and Cui. No older source stating it was found")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
time python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt; rm -rf __pycache__
grep -n ';' README.md log.md sources.md proof.md summary.json check_output.txt | head
grep -n '31/100\|not peer\|06:20\|Lemma 8' proof.md README.md log.md summary.json | cut -c1-170; date -u
````

### TOOL RESULT  2026-12-30T07:00:25

````
real	0m29.199s
user	0m24.213s
sys	0m4.966s
exit 0
CLAIM 1: PROOF ONLY (existence, positivity and formula of the limit are proved in proof.md, not tested. All ingredients tested below passed)
CLAIM 2: PROOF ONLY (controls in [0,1] and vanishing error are proved in proof.md, not tested. All constructed currents tested were nonnegative)
CLAIM 3: PASS (profile inequality of Lemma 9(i) on dense grids for seven values of zeta_1)
CLAIM 4: PASS (edge polynomial (exact), point transfers, exchange, coarse graining (samples))
CLAIM 5: PASS (start packet dominates and second packet dominates at the cut, four parameter sets (samples))
CLAIM 6: PASS (lattice current bound for the packet at every cut and for the truncated tail at the cut (samples))
proof.md:28:Zhang and Cui proved $31/100\le\liminf c_n\le\limsup c_n<C_0=\frac34(4\pi^2/3)^{1/3}$. With Theorem 1 this gives $31/100\le\lim c_n<C_0$. Neither theorem uses
proof.md:110:**Lemma 8 (tails of the class).** Let $(\mu_s)\in\mathcal A_L$. For all $\mu>0$ and $s\in[0,1/2]$
proof.md:117:**Lemma 8' (positivity).** $\mathcal A_0=\emptyset$.
proof.md:119:*Proof.* Let $(\mu_s)\in\mathcal A_0$. Adding the two bounds of Lemma 8 with $L=0$ gives $\int\cosh(\mu y)\,d\mu_s\le e^{\mu^3/24}$ for all $\mu>0$ and all $
proof.md:214:The last step is Jensen's inequality, because $(\rho,\rho')\mapsto(\rho')^2/\rho$ is convex on $\rho>0$ and $\rho''$ enters linearly. Also $|\partial_s\bar G
proof.md:302:**Proof of Theorem 1.** The last bound holds whenever $\mathcal A_L\ne\emptyset$, so $\limsup c_n\le L^*/2$. Corollary 7 gives $\mathcal A_{2\liminf c_n}\ne\
proof.md:314:The proof does not give the number $L^*$, a rate of convergence, or a description of the minimizers. The best proved bounds on the limit remain $31/100\le L^
README.md:12:2. (Theorem 2, written proof) The limit is the same for controls restricted to 0 <= u_j <= 1. It is also the double limit for transfer with error eps when fi
summary.json:10:  "X. Zhang and Z. Cui, Shaping a wave at the speed limit, https://github.com/DelicateNorman/exact-transfer-delay/blob/ef9d5b501e98622c542afe9593faa0c0d077
summary.json:22:  "Positivity of the limit is proved here (Lemma 8'), so no result depends on the unrefereed bound 31/100 of Zhang and Cui",
Wed Dec 30 07:00:25 UTC 2026
````

## ASSISTANT  2026-12-30T07:01:11

The rerun exits 0. Before logging, I'm checking the text I added against the surrounding proof, especially Lemma 8' and the Lemma 3 remark.

### TOOL CALL Bash  2026-12-30T07:01:12

````
command:
cd /WORK/PC-9014388/out; sed -n '12,42p' proof.md | cut -c1-1100; echo ------; sed -n '104,124p' proof.md; echo -----; grep -n 'C_1\|\\tau W^3\|tau W' proof.md | cut -c1-420
````

### TOOL RESULT  2026-12-30T07:01:12

````
**The limit class.** For $L\ge0$ let $\mathcal A_L$ be the set of families $(\mu_s)_{0\le s\le1/2}$ of probability measures on $\mathbb R$, Borel in $s$, such that

* (A1) $\mu_0$ is supported in $(-\infty,0]$ and $\mu_{1/2}$ is supported in $[-L,\infty)$,
* (A2) for every $\lambda>0$, with $\rho_\lambda(s,\cdot)=\mu_s*k_\lambda$ and $G_\lambda(s,y)=\int_y^\infty\rho_\lambda(s,z)\,dz$, one has for all $y$ and all $s'<s''$
$$G_\lambda(s'',y)-G_\lambda(s',y)\le\int_{s'}^{s''}M(\rho_\lambda(s,\cdot))(y)\,ds .\tag{0.2}$$

In words, mass has to get from the left of $0$ to the right of $-L$, and the current to the right is at most $M$. Put $L^*=\inf\{L\ge0:\mathcal A_L\neq\emptyset\}$.

*Remark on (A2).* The smoothing only gives a meaning to the inequality $\partial_sG\le M(\rho)$ for measures. If $\mu_s$ has a smooth positive density $\rho$ with bounded derivatives and integrable $M(\rho)$ which satisfies $\partial_sG\le M(\rho)$ pointwise, then (A2) holds, because $M$ is concave and homogeneous of degree one, so $M(\rho)*k_\lambda\le M(\rho*k_\lambda)$ by Jensen's inequality. We do not evaluate $L^*$.

**Theorem 1.** The limit $\lim_{n\to\infty}c_n$ exists. It is finite and positive, it equals $L^*/2$, and the infimum $L^*$ is attained.

**Theorem 2.** (a) The limit is the same if the controls are restricted to $0\le u_j\le1$. (b) Let $T_n^\varepsilon$ be the infimum of the times at which $|x_n(T)|^2\ge1-\varepsilon$ can be reached. Then
$$\lim_{\varepsilon\to0}\liminf_{n\to\infty}\frac{T^\varepsilon_n-n/2}{n^{1/3}}=\lim_{\varepsilon\to0}\limsup_{n\to\infty}\frac{T^\varepsilon_n-n/2}{n^{1/3}}=\lim_{n\to\infty}c_n .$$

Zhang and Cui proved $31/100\le\liminf c_n\le\limsup c_n<C_0=\frac34(4\pi^2/3)^{1/3}$. With Theorem 1 this gives $31/100\le\lim c_n<C_0$. Neither theorem uses their bounds. Positivity of the limit, which Theorem 2(b) needs, is proved in Lemma 8'.

**Plan.** Section 1 collects facts on the lattice. Section 2 proves $L^*\le2\liminf c_n$ by compactness. Sections 3 to 7 prove $\limsup c_n\le L/2$ for every $L$ with $\mathcal A_L\ne\emptyset$. The difficulty there is that a smoothed limit path has tails at all distances, while an exact transfer has to start from a compactly supported state. The solution has three parts. First, shifting mass to the left in the moving frame costs nothing (Lemma 4). Second, the first and the last short piece of the limit path are thrown away and replaced by an explicit self-similar spreading packet. Third, in the middle the tails are cut at a front that moves with the group speed of the tail, on top of a second, exponentially small, self-similar packet.

**Constants.** $C,c>0$ are universal constants that may change from line to line. $C_\lambda$ may depend on $\lambda$ and on parameters fixed before $\lambda$.

---

## 1. Facts on the lattice

A *path* on an interval of times is a family $p(t)=(p_j(t))_{j\in\mathbb Z}$ of probability vectors with $p_j=0$ outside a finite set of sites that does not depend on $t$, absolutely continuous in $t$, and measurable currents $F_j(t)$ with
$$\dot p_j=F_{j-1}-F_j,\qquad |F_j|\le2\sqrt{p_jp_{j+1}}\qquad\text{for almost every }t .\tag{1.1}$$
A path is called *positive* if $F_j\ge0$ for all $j$. We also use nonnegative vectors of total mass different from one.

**Lemma 1 (controls and currents).** Let $n\ge1$. If a path on $[0,T]$ has $p(0)$ supported in $\{j\le0\}$ and $p(T)$ supported in $\{j\ge n\}$, then $T_n\le T$. If the path is positive, controls in $[0,1]$ suffice. Conversely every solution of (0.1) gives a path with $p_j=x_j^2$, $F_j=2u_jx_jx_{j+1}$, $p(0)=e_0$, $p(T)=e_n$.
------
*The limit is in the class.* For every $\lambda$, weak convergence gives $\partial_y^k\rho^i_\lambda(s,y)\to\partial^k_y\rho_\lambda(s,y)$ and $G^i_\lambda(s,y)\to G_\lambda(s,y)$ for all $s,y$, with $\rho_\lambda>0$. Integrate Lemma 5 from $s'$ to $s''$. Since $|M(\rho^i_\lambda)|\le C_\lambda$, dominated convergence yields (0.2). Clearly $\mu_0=\delta_0$. By (2.3) wit
[... 3867 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T07:01:13

````
command:
cd /WORK/PC-9014388/out; sed -n '286,316p' proof.md | cut -c1-1500; echo; echo -----README; cat README.md; echo ----; tail -8 log.md | cut -c1-400; echo; diff -rq . ../out_before_review
````

### TOOL RESULT  2026-12-30T07:01:13

````
**Assembly.** Let $\tau>0$ be small and $N=\lceil2\tau W^3\rceil$. Let $W$ be large. Consider the following positive path. States are cell masses (4.1) with a running offset $X$.

1. *Start.* The packet $U(S,\cdot)$ for $S$ from $S_2$ to $S_2+s_0$, with initial offset $X_0=-W\delta$. Duration $W^3s_0$. The initial support is $y\le\zeta_1S_2^{1/3}=\delta$, that is, sites $i<X_0+W\delta=0$. This is a path by Corollary 11.
2. *Exchange.* The cell masses of $U(s_0+S_2,\cdot)$ dominate those of $f(s_0,\cdot)$ with the same offset, by Lemma 14 at the cell boundaries. Both have supports of length $O_\lambda(W)\le N$. Lemma 4 leads to the cell masses of $f(s_0,\cdot)$ with the offset increased by $N$. Duration $\tau_N$.
3. *Middle.* The path of Proposition 13 from $s_0$ to $\frac12-s_0$. Duration $W^3(\frac12-2s_0)$.
4. *Exchange and end.* The mirror images of steps 2 and 1 for the family $\mu^\sharp$. By Lemma 2(c) they lead from the cell masses of $f(\frac12-s_0,\cdot)$ to a state supported in $y\ge-L'-\delta$. The offset of the mirrored steps is chosen to fit. This is possible since Corollary 11 and Lemma 14 hold for all offsets.

The total duration is $T=\frac12W^3+2\tau_N=\frac12W^3+N+2C_1(N^{1/3}+1)$. The offset grows by $2$ per unit time in steps with a packet or with $f$, and by $N$ in each exchange. So the final offset is $X_0+W^3+2N$, and the final sites satisfy $i+1>X_0+W^3+2N-W(L'+\delta)$. So all of them are at least
$$n(W)=\big\lfloor W^3+2N-W(L'+2\delta)\big\rfloor-1 .$$
By Lemma 1, $T_{n(W)}\le T$, so
$$T_{n(W)}-\frac{n(W)}2\le\frac W2(L'+2\delta)+2C_1(N^{1/3}+1)+1 .$$

**All $n$.** The function $n(W)$ tends to infinity and is eventually nondecreasing with jumps at most $4$. So for every large $n$ there is $W$ with $n\le n(W)\le n+4$. By monotonicity $T_n\le T_{n(W)}$. Since $N\ge0$, $W^3\le n(W)+W(L'+2\delta)+2$, thus $\limsup W/n^{1/3}\le1$. Since $N^{1/3}\le(2\tau)^{1/3}W+1$,
$$\limsup_{n\to\infty}c_n\le\frac{L'+2\delta}2+2C_1(2\tau)^{1/3} .$$
All other parameters are fixed here, and only $W\to\infty$ with $n$. Let $\tau\to0$, then $s_0\to0$. Since $L'=L+2\delta+\frac{s_0}2$ and $\delta=R_0s_0^{1/3}$, we get $\limsup c_n\le L/2$.

**Proof of Theorem 1.** The last bound holds whenever $\mathcal A_L\ne\emptyset$, so $\limsup c_n\le L^*/2$. Corollary 7 gives $\mathcal A_{2\liminf c_n}\ne\emptyset$, so $L^*\le2\liminf c_n$. Hence $\liminf c_n=\limsup c_n=L^*/2$, and the infimum is attained. By Lemma 8' it is not attained at $0$, so $L^*>0$. $\square$

**Proof of Theorem 2.** (a) The path of the assembly is positive, so by Lemma 1 the upper bound holds for controls in $[0,1]$. The lower bound holds because fewer controls are allowed.

(b) Let $c^*=\lim c_n$. Clearly $T^\varepsilon_n\le T_n$, so the limits superior are at most $c^*$. All quantities are monotone in $\varepsilon$, so the limits $\varepsilon\to0$ exist. Suppose $\lim_{\varepsilon\to0}\liminf_nc_n^\varepsilon<c^*$, where $c^\varepsilon_n=(T^\varepsilon_n-n/2)/n^{1/3}$. Then there are $\varepsilon_i\to0$, $n_i\to\infty$ and paths starting from $e_0$ with $p_{n_i}(T_i)\ge1-\varepsilon_i$ and $\limsup_i(T_i-n_i/2)/n_i^{1/3}\le c^*-\epsilon$ for some $\epsilon\in(0,c^*)$. This uses $c^*>0$, which is part of Theorem 1. If $T_i<n_i/2+(c^*-\epsilon)n_i^{1/3}$, let the state rest until that time. After passing to later indices all paths have duration $n_i/2+\gamma_in_i^{1/3}$ with $\gamma_i\ge0$ and $\gamma_i\to c^*-\epsilon$. Lemma 6 gives $\mathcal A_{2c^*-2\epsilon}\ne\emptyset$, which contradicts $L^*=2c^*$. $\square$

---

## 8. What is used, and what stays open

The only outside inputs to Theorems 1 and 2 are standard analysis facts (Helly, Gronwall, monotone coupling). The current form of the problem, the collection of tails and the strip protocol are due to the cited earlier work and are reproved here. The numerical bounds of Zhang and Cui are quoted for comparison only.

The proof does not give the number $L^*$, a rate of convergence, or a description of the
[... 7057 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T07:01:14

````
command:
cd /WORK/PC-9014388/out; python3 -c "
import json;d=json.load(open('summary.json'))
for k in ('verdict','claim','title','open_part','builds_on','result','checker_note','notes'):print(k,':',d[k],'\n')
print(len(d['title']))"; sed -n '86,103p' proof.md | cut -c1-1300; grep -n '31/100\|0\.31' sources.md README.md | cut -c1-300
````

### TOOL RESULT  2026-12-30T07:01:14

````
verdict : [setup value] 

claim : full solution 

title : Yes, (T_n-n/2)/n^{1/3} converges, and the limit is the value of an explicit variational problem 

open_part : The question whether the limit of (T_n-n/2)/n^{1/3} exists for independently bounded, measurable, time-dependent couplings. The proposers state it as open after proving 0.31 <= liminf <= limsup < C_0. 

builds_on : None 

result : The limit of $(T_n-n/2)/n^{1/3}$ exists and is positive, for the full sequence of chain lengths and all measurable controls. It equals $L^*/2$, where $L^*$ is the least lag of a path of probability measures that starts in $y\le 0$ at $s=0$, ends in $y\ge -L$ at $s=1/2$, and whose smoothed density $\rho$ with right mass $G$ satisfies $\partial_s G\le \rho''/3-(\rho')^2/(4\rho)$ in integrated form. The least value is attained. The lower bound follows by compactness of rescaled near-optimal transfers. For the upper bound every admissible path is turned into exact transfers on all long chains: its first and last short pieces are replaced by an explicit self-similar packet, and its tails are cut at a moving front on top of a second, exponentially small packet. The limit is the same for controls restricted to $0\le u_j\le 1$, and the same for transfer with error tending to zero after $n$ tends to infinity. With the bounds of Zhang and Cui the limit lies between 0.31 and 1.771. The number $L^*$ is not evaluated. 

checker_note : The theorem rests on the written proof in proof.md. verify.py tests its explicit inequalities and constructions on samples, one polynomial identity in exact arithmetic, and four negative controls, and it reports the two theorems as PROOF ONLY. 

notes : ['Method: convex current formulation, compactness for the lower bound, explicit self-similar packet and free leftward exchange for the upper bound', 'Hypotheses: exactly those of the question, real measurable controls with |u_j| <= 1, all n', "Positivity of the limit is proved here (Lemma 8'), so no result depends on the unrefereed bound 31/100 of Zhang and Cui", 'Open: the value of L*, a rate of convergence, the shape of the minimizers', 'Closest earlier result: X. Zhang and Z. Cui, bounds 0.31 <= liminf <= limsup < C_0 < 1.771, existence stated as open. New: existence, the formula, the compactness argument, the truncation, the explicit packet', 'The current form, the collection of tails, the strip protocol and the first cell lemma are due to earlier work and are credited', 'The question was posed on 2026-12-30 by Zhang and Cui. No older source stating it was found'] 

[setup field] :

95
Write $k_j=k_\lambda(y-z_j-\eta/2)$ and $k_j''=k_\lambda''(y-z_j-\eta/2)$. All shifts below are at most $\eta\le1$. So every Taylor remainder is bounded with $k_\lambda(y+v)\le e^{2\lambda}k_\lambda(y)$, also when $\eta>2/\lambda$, and this factor goes into $C_\lambda$. Taylor expansion at the midpoint gives $\kappa_j=\eta k_j+\frac{\eta^3}{24}k_j''+O_\lambda(\eta^5)k_j$. Put $\Delta_j=\sqrt{p_{j+1}}-\sqrt{p_j}$ and $\rho_\pm=\rho(y\pm\eta/2)$. Then $\rho_-=\sum_jp_jk_j$ and $\rho_+=\sum_jp_{j+1}k_j$, and the same holds with $k''$ and $\rho''$. Using $F_j\le2\sqrt{p_jp_{j+1}}=p_j+p_{j+1}-\Delta_j^2$,
$$\sum_jF_j\kappa_j\le\eta(\rho_++\rho_-)+\frac{\eta^3}{24}(\rho''_++\rho''_-)+C_\lambda\eta^5\rho-(1-C_\lambda\eta^2)\,\eta D,\qquad D=\sum_j\Delta_j^2k_j .$$
By Cauchy-Schwarz, $(\rho_+-\rho_-)^2=\big(\sum_j\Delta_j(\sqrt{p_{j+1}}+\sqrt{p_j})k_j\big)^2\le D\cdot2(\rho_++\rho_-)$. Taylor expansion gives
$$\rho_++\rho_-=2\rho+\tfrac{\eta^2}4\rho''+O_\lambda(\eta^4)\rho,\qquad D\ge\frac{(\rho_+-\rho_-)^2}{2(\rho_++\rho_-)}\ge\eta^2\frac{(\rho')^2}{4\rho}-C_\lambda\eta^4\rho .$$
Also $D\le2(\rho_++\rho_-)\le C_\lambda\rho$. If $1-C_\lambda\eta^2\geq 0$ we insert the lower bound for $D$ and get
$$\eta^3\partial_sG\le\eta^3\Big(\tfrac14+\tfrac1{12}\Big)\rho''-\eta^3\frac{(\rho')^2}{4\rho}+C_\lambda\eta^5\rho=\eta^3M(\rho)+C_\lambda\eta^5\rho .$$
If $1-C_\lambda\eta^2<0$, then $\eta$ is bo
[... 2957 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T07:01:35

````
command:
cd /WORK/PC-9014388; grep -n '^\*\*Lemma 5' out/proof.md | cut -c1-700; grep -no '2026-12-[0-9T:Z]*' input/problem.json out/sources.md notes_literature.md notes_statement.md | sort | uniq -c | head -20
mkdir -p probe3; cat > probe3/t.py <<'E'
# independent test: Lemma 5 for large lambda and eta>2/lambda, and Lemma 8' ingredient
import numpy as np, mpmath as mp
rng=np.random.default_rng(5)
def lk(y,l): a=np.abs(l*y); return np.log(l/2)-2*(a+np.log1p(np.exp(-2*a))-np.log(2))
w=0
for l in (.5,3,5,10,40):
    y=rng.uniform(-6,6,200000); v=rng.uniform(-1,1,200000)
    w=max(w,np.max(lk(y+v,l)-lk(y,l)-2*l*np.abs(v)))
print('max log ratio minus 2 lambda|v|:',w)
mp.mp.dps=30
for l in (1,5,20):
    k=lambda y:l/mp.mpf(2)*mp.sech(l*y)**2
    print('M(k)(0)/lambda^3',mp.nstr((mp.diff(k,0,2)/3-mp.diff(k,0)**2/(4*k(mp.mpf(0))))/l**3,12))
# (dG/ds - M(rho))/(eta^2 rho) with saturated currents; must stay bounded per lambda
for l in (1,3,5,8,12):
    out=[]
    for eta in (1,.7,.5,.3,.1,.03):
        r=-1e99
        for t in range(300):
            m=rng.integers(1,30); lp=rng.normal(0,rng.choice([.1,1,4]),m); 
            if t%3==0: lp=-rng.uniform(0,2*l*eta)*np.arange(m)
            p=np.zeros(m+2);p[1:-1]=np.exp(lp-lp.max());p/=p.sum()
            z=eta*(np.arange(m+2)-m/2); F=2*np.sqrt(p[:-1]*p[1:])
            y=rng.uniform(z[0]-1,z[-1]+1,40)[:,None]
            T=np.tanh(l*(y-z)); k=l/2*(1-T*T); k1=-2*l*T*k; k2=-2*l*l*(1-T*T)*k-2*l*T*k1
            rho=k@p; M=(k2@p)/3-(k1@p)**2/(4*rho)
            # sites z_j(t)=eta(j-2t)+c, ds=eta^3 dt : dG/ds=eta^-3[sum F_j kappa_j-2 eta rho]
            kap=.5*(np.tanh(l*(y-z[:-1]))-np.tanh(l*(y-z[1:])))
            dG=(kap@F-2*eta*rho)/eta**3
            r=max(r,np.max((dG-M)/(eta**2*rho)))
        out.append(float(r))
    print('lambda',l,'needed C / e^{2 lambda}lambda^5:',['%.2e'%(x/(np.exp(2*l)*l**5)) for x in out],'raw max %.3g'%max(out))
E
time python3 -I probe3/t.py
````

### TOOL RESULT  2026-12-30T07:01:35

````
80:**Lemma 5 (one step of coarse graining).** Let $(p,F)$ be a path on $[0,T]$, let $\eta\in(0,1]$, $z_j(t)=\eta(j-2t)$, $s=\eta^3t$, and
      1 notes_literature.md:11:2026-12-30
      1 notes_literature.md:4:2026-12-30
/WORK/PC-9014388/probe3/t.py:26: RuntimeWarning: invalid value encountered in divide
  rho=k@p; M=(k2@p)/3-(k1@p)**2/(4*rho)
max log ratio minus 2 lambda|v|: 9.237055564881302e-14
M(k)(0)/lambda^3 -0.333333333333
M(k)(0)/lambda^3 -0.333333333333
M(k)(0)/lambda^3 -0.333333333333
lambda 1 needed C / e^{2 lambda}lambda^5: ['1.12e-02', '6.43e-04', '3.62e-05', '-5.52e-03', '-3.34e+01', '-1.02e+04'] raw max 0.0826
lambda 3 needed C / e^{2 lambda}lambda^5: ['5.28e-05', '7.53e-05', '7.23e-05', '4.45e-05', '-2.12e-05', '-3.41e-01'] raw max 7.38
lambda 5 needed C / e^{2 lambda}lambda^5: ['3.17e-07', '4.76e-07', '7.18e-07', '7.79e-07', '4.88e-09', '-1.65e-04'] raw max 53.6
lambda 8 needed C / e^{2 lambda}lambda^5: ['4.16e-09', '4.11e-09', '6.19e-10', '1.15e-09', '1.22e-09', '-5.19e-09'] raw max 1.21e+03
lambda 12 needed C / e^{2 lambda}lambda^5: ['2.33e-12', '3.03e-13', '3.83e-13', '1.58e-13', '1.88e-13', '1.73e-11'] raw max 1.14e+05

real	0m0.677s
user	0m0.620s
sys	0m0.056s
````

## ASSISTANT  2026-12-30T07:01:41

Some batches in that test were silently dropped, because the kernel underflows at large λ. I'll redo it with scaled kernels so every sample counts, and check what the date rests on.

### TOOL CALL Bash  2026-12-30T07:01:51

````
command:
cd /WORK/PC-9014388; sed -n '4p;11p' notes_literature.md | cut -c1-500; grep -rn -i 'pushed\|posted\|created_at\|commit.*date\|hours' notes_literature.md notes_statement.md out/sources.md input/problem.json notes_review.md | cut -c1-260 | head; 
cat > out/src/coarse_large_lambda.py <<'E'
"""Random test of Lemma 5 (coarse graining), also for eta > 2/lambda, with kernels scaled to avoid underflow.
Prints the largest sampled (dG/ds - M(rho)) / (eta^2 rho), which the lemma bounds by a constant for each lambda.
Also tests k(y+v) <= exp(2 lambda |v|) k(y), and M(k)(0) = -lambda^3/3 (Lemma 8')."""
import numpy as np

rng = np.random.default_rng(11)
LN2 = np.log(2.0)


def lcosh(x):
    a = np.abs(x)
    return a + np.log1p(np.exp(-2 * a)) - LN2


worst = -np.inf
for lam in (0.5, 3, 5, 12, 40):
    y, v = rng.uniform(-6, 6, 200000), rng.uniform(-1, 1, 200000)
    worst = max(worst, np.max(2 * lcosh(lam * y) - 2 * lcosh(lam * (y + v)) - 2 * lam * np.abs(v)))
print(f"largest sampled ln k(y+v) - ln k(y) - 2 lambda |v|: {worst:.2e} (at most 0 up to rounding)")

for lam in (1.0, 5.0, 20.0):
    h = 1e-3 / lam
    k = lambda y: lam / 2 / np.cosh(lam * y) ** 2
    print(f"lambda {lam:4.0f}: M(k)(0)/lambda^3 = {(k(h) - 2 * k(0) + k(-h)) / h**2 / 3 / lam**3:.6f} (expected -1/3)")

etas = (1.0, 0.7, 0.5, 0.3, 0.1, 0.05)
print("eta      " + " ".join(f"{e:9.2f}" for e in etas))
bad = 0
for lam in (1, 3, 5, 8, 12):
    row = []
    for eta in etas:
        best = -np.inf
        for t in range(600):
            m = int(rng.integers(1, 30))
            if t % 3 == 0:
                lp = -rng.uniform(0, 2 * lam * eta) * np.arange(m)
            else:
                lp = rng.normal(0, rng.choice([0.1, 1, 4]), m)
            p = np.zeros(m + 2)
            p[1:-1] = np.exp(lp - lp.max())
            p /= p.sum()
            z = eta * (np.arange(m + 2) - m / 2)
            y = rng.uniform(z[0] - 1, z[-1] + 1, 40)[:, None]
            x = lam * (y - z)
            lk = -2 * lcosh(x)
            top = np.max(lk[:, 1:-1], axis=1, keepdims=True)
            k = lam / 2 * np.exp(lk - top)
            T = np.tanh(x)
            r0 = k @ p
            r1 = (-2 * lam * T * k) @ p
            r2 = ((6 * T * T - 2) * lam**2 * k) @ p
            # current through the bond: integral of k over one cell, by the exact formula
            kap = 0.5 * np.sinh(lam * eta) * np.exp(-lcosh(x[:, :-1]) - lcosh(x[:, 1:]) - top)
            dG = (kap @ (2 * np.sqrt(p[:-1] * p[1:])) - 2 * eta * r0) / eta**3
            q = (dG - r2 / 3 + r1**2 / (4 * r0)) / (eta**2 * r0)
            bad += int(np.sum(~np.isfinite(q)))
            best = max(best, float(np.max(q)))
        row.append(best)
    print(f"lambda {lam:2d}" + " ".join(f"{v:9.2e}" for v in row))
print("samples that were not finite:", bad)
E
python3 -I out/src/coarse_large_lambda.py | tee out/runs/coarse_large_lambda.txt
````

### TOOL RESULT  2026-12-30T07:01:53

````
Search done 2026-12-30, from 06:06 UTC. No source found that proves, disproves or sketches existence of the limit.
- GitHub: two relevant repositories. (1) The proposers' own: one commit (2026-12-30 00:47 UTC), proof.md identical to our copy, no follow-up among the names of their 60 most recently pushed repositories. (2) andrew-scorchsoft/physics, explorations/observer-limits/SENSOR.md and explorations/diamond-observers/WINDOW.md (28 Dec 2026): a related d/2 + Theta(d^{1/3}) law for another task, see below. Its PULSE.md and README.md (many-particle chain detector, square-root-log and log savings) are a diffe
notes_literature.md:11:- GitHub: two relevant repositories. (1) The proposers' own: one commit (2026-12-30 00:47 UTC), proof.md identical to our copy, no follow-up among the names of their 60 most recently pushed repositories. (2) andrew-scorchsoft/physics, explorations/
notes_literature.md:43:The main target, yes. Only the full existence proof is worth it. The main risk is timing: the proposal is hours old and its authors hold several of the ingredients. Check the issue and the repository again just before release.
notes_review.md:56:7. The "open" status rests on a note posted about six hours before this result, by the proposers themselves. No older literature states the question. This is a fact about the problem, not a defect of the result.
largest sampled ln k(y+v) - ln k(y) - 2 lambda |v|: 9.24e-14 (at most 0 up to rounding)
lambda    1: M(k)(0)/lambda^3 = -0.333333 (expected -1/3)
lambda    5: M(k)(0)/lambda^3 = -0.333333 (expected -1/3)
lambda   20: M(k)(0)/lambda^3 = -0.333333 (expected -1/3)
eta           1.00      0.70      0.50      0.30      0.10      0.05
lambda  1 3.13e-02  4.76e-03  8.26e-04 -2.68e-02 -2.23e+02 -8.01e+03
lambda  3 5.17e+00  7.39e+00  7.10e+00  1.53e+00 -2.51e+00 -1.32e+03
lambda  5 2.14e+01  3.27e+01  4.94e+01  5.45e+01  5.47e-01 -1.36e+02
lambda  8 3.37e+02  1.43e+02  1.81e+02  3.36e+02  3.91e+01 -2.65e+00
lambda 12 1.26e+04  1.99e+03  8.11e+02  1.05e+03  1.21e+03  6.34e+01
samples that were not finite: 0
````

### TOOL CALL Bash  2026-12-30T07:02:05

````
command:
cd /WORK/PC-9014388/out; python3 -I /TOOLS/list_issues.py PC-9014388 | head -5
python3 - <<'E'
import json,subprocess
def ed(f,ps):
    s=open(f).read()
    for a,b in ps:
        assert s.count(a)==1,(f,a); s=s.replace(a,b)
    open(f,'w').write(s)
ed('proof.md',[(", and the bound exceeds the true duration of the strip protocol by an amount of order $N^{1/3}$. Only",", and the bound is not meant to be sharp. Only")])
ed('README.md',[("It was posed on 2026-12-30 by Zhang and Cui, together with their bounds.","It was posed by Zhang and Cui together with their bounds, in a repository commit of 2026-12-30."),
("is not possible, because","is out of reach, because"),
("with its output in `runs/random_lemma10.txt`.","with its output in `runs/random_lemma10.txt`. `src/coarse_large_lambda.py` is a separate random test of Lemma 5 for lambda up to 12, also with eta > 2/lambda, with its output in `runs/coarse_large_lambda.txt`.")])
ed('summary.json',[("The question was posed on 2026-12-30 by Zhang and Cui.","The question was posed by Zhang and Cui in a repository commit of 2026-12-30.")])
E
(time python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep 'real\|exit'
D=$(date -u '+%Y-%m-%d %H:%M')
cat >> log.md <<E

- $D UTC. Revision after an independent review, which found no broken step and listed seven points. (1) Positivity of the limit is now proved (Lemma 8'), so Theorem 2(b) no longer uses the unrefereed lower bound 0.31. (2) The program reports claims 1 and 2 as PROOF ONLY instead of PASS, because it cannot test a limit. (3) Lemma 5 now names the factor e^{2 lambda} in the Taylor remainder, which also covers eta > 2/lambda. (4) A remark says that the constant in Lemma 3 is not sharp and need not be. (5) The log entry with a time range now has a single time, the end of that step. (6) The role of the smoothing is explained, and the README and the result say that L* is not evaluated. (7) The README says that the question is new and rests on the note of its proposers.
- $D UTC. New random test of Lemma 5 for large lambda. A first version lost samples to underflow and was replaced by one with scaled kernels. All samples are finite and the ratio stays bounded for each lambda.
- $D UTC. Checker rerun: exit code 0, claims 3 to 6 PASS, claims 1 and 2 PROOF ONLY, all four negative controls fire. Public issue search repeated: no answer posted.
E
grep CLAIM check_output.txt | cut -c1-60; grep -ci 'negative control' check_output.txt; grep -i 'control' check_output.txt | cut -c1-140
python3 -c "import json;d=json.load(open('summary.json'));print(d['setup field'],len(d))"
grep -n ';' *.md summary.json check_output.txt runs/*.txt | head -5; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md' . | head
cat >> ../notes.md <<E

## Review fixes ($D UTC)
All 7 points of notes_review.md fixed. New Lemma 8' (A_0 empty) gives c*>0 without Zhang-Cui. Copy of the state before the review: out_before_review/.
verify.py now prints "CLAIM 1/2: PROOF ONLY" (reviewer's wording). This departs from the PASS/FAIL line format of the folder standard on purpose.
E
ls . src runs; date -u
````

### TOOL RESULT  2026-12-30T07:02:35

````
0 issue(s) name PC-9014388
real	0m29.440s
exit 0
CLAIM 1: PROOF ONLY (existence, positivity and formula of th
CLAIM 2: PROOF ONLY (controls in [0,1] and vanishing error a
CLAIM 3: PASS (profile inequality of Lemma 9(i) on dense gri
CLAIM 4: PASS (edge polynomial (exact), point transfers, exc
CLAIM 5: PASS (start packet dominates and second packet domi
CLAIM 6: PASS (lattice current bound for the packet at every
4
  negative control, profile without the 15/sqrt(q) term violates the inequality: True
  amplitude equation, 12 bonds, T = 12.566: arrival probability 1 - 4.8e-10, controls in [0.000, 1.000]
  negative control, the same packet with cubic ends violates the current bound: True
  negative control, without the delay delta both comparisons fail: True
  negative control, second packet too small: the bound fails: True
CLAIM 2: PROOF ONLY (controls in [0,1] and vanishing error are proved in proof.md, not tested. All constructed currents tested were nonnegat
[setup value] 11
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
coarse_large_lambda.txt
random_lemma10.txt

src:
coarse_large_lambda.py
random_lemma10.py
Wed Dec 30 07:02:35 UTC 2026
````

## ASSISTANT  2026-12-30T07:02:36

Done.
