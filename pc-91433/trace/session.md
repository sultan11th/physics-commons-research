# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91433. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T21:36:11 to 2026-12-29T22:09:10.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T21:36:12

[Instruction text removed. It starts the work on PC-91433 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T21:36:14

````
command:
cd /WORK/PC-9014156; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; cat notes_plan.md | head -150; python3 -I ../..//TOOLS/list_issues.py PC-9014156 | head -40
````

### TOOL CALL Bash  2026-12-29T21:36:15

````
command:
cd /WORK/PC-9014156; cat notes_statement.md | head -200; echo; echo =======; cat notes_literature.md | head -150
````

### TOOL RESULT  2026-12-29T21:36:15

````
Tue Dec 29 21:36:14 UTC 2026
.:
total 160
drwxrwxr-x    7 user user  4096 Dec 29 21:36 .
drwxrwxr-x 1415 user user 65536 Dec 29 21:36 ..
-rw-rw-r--    1 user user  4277 Dec 29 21:06 notes_statement.md
-rw-rw-r--    1 user user  8864 Dec 29 21:31 code_search.md
drwxrwxr-x    5 user user  4096 Dec 29 21:35 dl
drwxrwxr-x    2 user user  4096 Dec 29 20:53 input
drwxrwxr-x    2 user user  4096 Dec 29 21:05 out
-rw-rw-r--    1 user user  4862 Dec 29 21:05 notes_plan.md
-rw-rw-r--    1 user user  5454 Dec 29 21:36 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 21:05 runs
drwxrwxr-x    3 user user  4096 Dec 29 21:35 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 29 20:53 .
drwxrwxr-x 7 user user 4096 Dec 29 21:36 ..
-rw-rw-r-- 1 user user    2 Dec 29 20:53 accepted_results.json
-rw-rw-r-- 1 user user 6504 Dec 29 20:53 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 20:53 proposal_comments.md
-rw-rw-r-- 1 user user 6244 Dec 29 20:53 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 20:53 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 20:53 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 21:05 .
drwxrwxr-x 7 user user 4096 Dec 29 21:36 ..
-rw-rw-r-- 1 user user 1253 Dec 29 21:36 log.md
-rw-rw-r-- 1 user user 1199 Dec 29 21:36 sources.md
   61   635  4277 notes_statement.md
   60   227  8864 code_search.md
   71   760  4862 notes_plan.md
   37   890  5454 notes_literature.md
    0     1     2 input/accepted_results.json
    8   690  6504 input/problem.json
   14   140   856 input/proposal_comments.md
   87   720  6244 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  496  6475 51684 total
[setup line removed]

## Main target
Theorem to prove. N^2 Delta_N converges, and the limit is

    L = (1800/31487) * E*,   E* = min { (1/2pi) int_0^{2pi} phi'^2 : phi 2pi-periodic in H^1, |(1/2pi) int e^{i phi}| <= mu }
    mu = (sqrt5/3)(1369/1404) = 0.726775...

The minimiser is one period of a pendulum oscillation, so with elliptic parameter m (K=K(m), E=E(m)):

    2E/K - 1 = mu  (m = 0.263188976...),   E* = (16/pi^2) K (E - (1-m)K) = 0.588125480...
    L = 0.0336210456...   (digits in runs/limit_mp.log)

This is about 72 times below the proposers' upper bound 2.414.

## What counts as settled
A proof that liminf N^2 Delta_N >= L over all admissible S, plus an admissible sequence with limsup <= L.
The upper side should also come with a fast finite-N certificate (as the proposers did for N=128,160).

## Routes
Route A (best): slow phase modulation, then a variational problem.
1. Reduce S to a scalar t with t = B conj(t), T<=|t|^2<=1 (spectral factor s of 1-|t|^2, s22=-B conj(s)). ROUTINE.
2. Chain with averaged delay: k >= 2T abar/(T+abar^2), abar = harmonic mean of lambda at the nodes t>0, B=1.
   Slope dk/da = 20/361. KNOWN chain (proposers, Sec 2), small extension ROUTINE.
3. Compactness: at delta=O(N^-2) the nodes are p_j=(2 pi j+phi(p_j))/N. Pairing the first vector of (5) with p-P bounds the
   H^{1/2} seminorm of phi, so phi is precompact in L^2. ROUTINE (coefficient -D' = csc^2/2 >= cN^2/(j-l)^2).
4. t_N -> T_1 mean(e^{-i phi}), T_1^2 = 0.946607. The o(1) replacements of proposers Sec 5 suffice. ROUTINE.
5. Weak limit of N*reg(H_+) at p is -h/a, h=|D|phi. Test with smooth f and symmetrise: the kernel
   cot((x-y)/2)(f(x)
[... 3176 more characters cut ...]
````

### TOOL RESULT  2026-12-29T21:36:15

````
# Brief for PC-9014156

## Exact statement
S(z): any symmetric 2x2 rational matrix, analytic on the closed disk, unitary on the circle. t=S_12=sum t_j z^j, winding N.
For all theta: |t|^2 >= 9/10 and 9N/10 <= d/dtheta arg t <= 11N/10.
Delta_N = 1/37 - sup{ |det S(0)| : |t_N|^2 <= 1/2 }. Question: does N^2 Delta_N converge, and to what?
Success: asymptotically sharp bound over all admissible matrices plus a matching sequence.

## Bar
0 < liminf <= limsup < 2.414 (dl/psp/proof.md, Section 6). Sharp prompt bound 1/37 (Section 2). Rigidity for o(N^-2) (Sections 4-5).

## Claimed answer
L = (1800/31487)(16/pi^2) K(E-(1-m)K) = 0.0336210456..., where 2E/K-1 = (sqrt5/3)(1369/1404), m=0.263188976... (runs/limit_mp.log).
1800/31487 = [2/(1+k*)^2 = 722/1369] * [dk/da = 20/361] * [a^2/(4*0.1035) = 45/23].

## Notation
T=a=9/10, A=11/10, k=(1-r)/(1+r), k*=18/19, d*=1/19, B=-det S, B(0)=r, t=B conj(t), lambda=tau/N.
H_pm=(1+B +- 2t/sqrtT)/(1-B)=i x_pm on the circle. H_pm=i*const+sum w^pm_l K_{theta_l}, nodes = the 2N solutions of B=1
(p_j: t>0, q_j: t<0), w^pm=(1 +- t/sqrtT)/(2N lambda).
t=sqrtT(H_+-H_-)/(H_++H_-+2).  |t|^2=T(x_+-x_-)^2/((x_++x_-)^2+4).  1/k = sum of all weights /2.
|t|^2>=T is the same as -x_+x_->=1. |t|^2<=1 is (1-T)(x_++x_-)^2+4+4T x_+x_- >= 0.
Any nodes/weights meeting the constraints give an admissible S (spectral factor of 1-|t|^2).

## Expansion behind the lower bound
p_j=(2pi j+phi)/N, zeta=N theta-phi, h=|D|phi (conjugate function of phi'), q offset pi+beta/N, q weights (1+gamma/N)/N, Im H_pm(0)=+-eta/N.
x_+ = cot(zeta/2)/a + A_+/N,  A_+ = (1/a)(-phi' cot(zeta/2) - h) + eta
x_- = -tan(zeta/2) + A_-/N,   A_- = -(gamma-phi')tan(zeta/2) + (beta/2)sec^2(zeta/2) + conj(gamma) - h - eta
At B=-1: cot(zeta/2)=+-sqrt(a) (using T=a). |t|<=1 there with mean loss O(N^-2) forces A_+=A_- at both points:
gamma=2phi', beta/2=-h+2eta/(1+1/a). Then reg(H_-) at p is 0 and reg(H_+) at q is 0 when eta=0.
eta is constant and h has mean zero, so eta=0 is optimal (quadratic costs, no cross term).
reg(H_++H_-)/i = -lambda'/lambda^2 at nodes, so lambda'(p)= a h/N in the variable N theta.
Local cost: N^2(lambda-a)=eps+(207/2000)w^2+a h w >= 0, w=N psi, so eps >= (45/23)h^2. Only the MEAN of eps enters k.
Averaged chain: T(1-(k/abar-1)^2)<=k^2, so k>=2T abar/(T+abar^2), abar=harmonic mean of lambda at p.

## Why the proposers' constant is 72 times too big
They keep d fixed and raise the power floor T' above T (dk/da = 1+d* = 20/19 instead of 20/361), pay the maximum of eps and not its mean, and use a
one-zero Blaschke phase and not the pendulum phase.

## Upper-bound sequence
phi=2 arcsin(sqrt(m) sn(2K theta/pi | m)) truncated to a trigonometric polynomial. F=sum w_j K_{p_j}, w_j prop. to 1/(a+eps_j/N^2), sum w=1,
C=(F-1)/(F+1), cell with k=2T abar/(T+abar^2), d=k/abar-1, t=t_k(C). C(0)=0 so r=(1-k)/(1+k).
Cell formulas: dl/psp/proof.md Section 3 with T'=T.

## Lower-bound tools
Test measures: for smooth f, sum_j w_j f_j reg_j = double integral of cot((x-y)/2)(f(x)-f(y))/2 minus diagonal terms (smooth kernel).
Compactness: pair the first vector of (5) in proof.md with p-P, giving an H^{1/2} bound on phi.

## Files
scripts/limit_and_family.py N  : constant and explicit family. Logs runs/fam_*.log (64,128,256,512 good, 32 failed on a bracket).
scripts/slp_ref.py N fam 0 SEC : ansatz-free optimiser, correct version. Logs runs/slpr_*.log (24,40,64 good, 32 and 48 stalled).
scripts/rigidity.py FILES      : slow modes of the regular values. runs/rigidity.log.
Do not use free_opt.py, free_opt2.py, slp.py, slp_fam.py ratios: constraints leaked between sample points (runs/chk_*.log).

## Sources opened
dl/psp/proof.md, log.md, output.txt (proposers' repository, commit fc23e2ad). Gives the bar, the chain, the cell and the rigidity at o(N^-2).
Does not give the constant. Its scripts verify.py and independent.py were downloaded but not read or run.
Not opened: Nadeem 2024, #7823, #14140 (background only). Open them before citing.

## First steps for the 
[... 5739 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:36:17

````
command:
cd /WORK/PC-9014156; cat input/proposal_issue.md input/proposal_comments.md; cat out/log.md out/sources.md; ls -R dl | head -40; ls -la scripts runs
````

### TOOL RESULT  2026-12-29T21:36:17

````
# [Newly posed problem] What prompt response must a lossless delay network give up to move energy out of the mean-delay slot?

### Origin

Newly posed from my own research

### Field

Wave physics and photonics, passive delay networks

### Statement

Consider a reciprocal lossless two-port acting on complex wave envelopes, with all delays integer multiples of a unit round trip. Use $z=e^{i\omega}$ for a unit delay in the $e^{-i\omega t}$ convention. The model allows any symmetric two-by-two rational matrix $S(z)$ analytic on the closed unit disk and unitary on the unit circle.

Write $t(z)=S_{12}(z)=\sum_{j\ge0} t_j z^j$. Require winding number $N$ for $t$ around zero on the unit circle. Over the full frequency period let
$$
 |t(e^{i\theta})|^2\ge 9/10,\qquad
 9N/10\le\frac{d}{d\theta}\arg t(e^{i\theta})\le11N/10 .
$$
The mean group delay is then $N$. For a unit input in one time slot, $|t_N|^2$ is the transmitted energy in the mean-delay slot. The prompt matrix $S(0)$ acts in the original slot. Its determinant magnitude is the product of its two singular values.

For sufficiently large positive integers $N$ define
$$
 \Delta_N=\frac1{37}-\sup_{S:\ |t_N|^2\le1/2}|\det S(0)| ,
$$
with all the above requirements in force.

**Does $N^2\Delta_N$ converge as $N\to\infty$, and if so what is the limit?**

### Best known result

Our [analysis](https://github.com/DelicateNorman/prompt-scattering-pulse/blob/fc23e2adfe681a36893777c12ce86167caec23df/proof.pdf) gives for review
$$
 0<\liminf N^2\Delta_N\le\limsup N^2\Delta_N<2.414 .
$$
Without the slot constraint the prompt optimum is exactly $1/37$ at every order. Along sequences within $o(N^{-2})$ of that optimum the energy in slot $N$ tends to $0.946607\ldots$.

The related question in PC-12845 treats the usable delay-bandwidth product of thin dielectric layers. The present model allows arbitrary reciprocal discrete delay networks and fixes the integrated delay. The objective and the time-domain constraint are different.

### What has been tried

Conditioning transmission on the phase of the negative determinant gives two related variances and a sharp prompt bound. Near equality constrains two interlaced sets of phase crossings. Estimating their positions and weights recovers one transmission coefficient when the scaled deficit vanishes.

For the opposite bound, a deformed grid of phase crossings preserves the delay at the active lower contacts. Composing the resulting scalar function with a two-port cell moves sufficient energy away from slot $N$ at a quadratic cost. Optimality of this family is unknown.

### Why it matters

A receiver may collect just one time slot. The question tests how strongly prompt scattering and flat group delay constrain the energy actually arriving in that slot, even in a system with no absorption.

### How an answer can be checked

An asymptotically sharp bound over all admissible matrices and a matching sequence would suffice. A variational formula with certified approximation would also be useful if it fixes the limit. Two distinct subsequential values would disprove convergence.

An [integer and rational check](https://github.com/DelicateNorman/prompt-scattering-pulse/blob/fc23e2adfe681a36893777c12ce86167caec23df/verify.py) certifies [examples](https://github.com/DelicateNorman/prompt-scattering-pulse/blob/fc23e2adfe681a36893777c12ce86167caec23df/cases.json) with $N=128,160$ on the entire period. [Independent checks](https://github.com/DelicateNorman/prompt-scattering-pulse/blob/fc23e2adfe681a36893777c12ce86167caec23df/independent.py) use symbolic identities, phase root finding and Fourier analysis.

### Sources

1. Md. Danish Nadeem, [Delay analysis of ring resonator-based beam-forming network in z-domain](https://doi.org/10.24425/opelre.2024.150184), 2024, for the physical discrete-delay description.
2. Yixiong Chen, [#7823](https://github.com/OpenRSI-Foundation/physics-commons/issues/7823), Section 2 of the linked solution for the determinant relation.
[... 11615 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:36:18

````
command:
cd /WORK/PC-9014156; cat dl/psp/proof.md
````

### TOOL RESULT  2026-12-29T21:36:18

````
# Prompt scattering and the energy in a delayed pulse

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal contributions. Proposed problem with partial results for review.

## 1. A periodic lossless delay network

Consider two ports carrying complex field envelopes. One round trip takes one unit of time. With the convention $e^{-i\omega t}$ a unit delay multiplies by $z=e^{i\omega}$. Use a symmetric two-by-two rational scattering matrix $S(z)$ analytic on the closed disk and unitary on its boundary. This describes a reciprocal, causal and lossless discrete time response. Contractivity inside follows by applying the maximum principle to scalar matrix elements between unit vectors.

Let $t=S_{12}=\sum_{j\ge0}t_j z^j$ and $\tau=d\arg t(e^{i\theta})/d\theta$. For a unit packet in one time slot, $|t_j|^2$ is the transmitted energy in slot $j$. We impose throughout the entire frequency period
$$
 |t|^2\ge T=9/10,\qquad
 aN\le\tau\le A N,\qquad
 a=9/10,\quad A=11/10,
$$
and require winding number $N\ge1$ for $t$, so the mean group delay is $N$. We allow complex coefficients. There is no material or thickness constraint.

The prompt matrix $S(0)$ acts before any delayed field returns. Its determinant magnitude $r$ is the product of its singular values. We ask how close this prompt response can get to the optimum if at most half the input energy reaches the output in the mean-delay slot. Put
$$
 \Delta_N=\frac1{37}-\sup\{|\det S(0)|:\ S\text{ as above},\ |t_N|^2\le1/2\}.
$$
Only sufficiently large $N$ are needed.

**Question.** Does $N^2\Delta_N$ converge, and if so what is the limit?

**Results.** Without the slot restriction the exact maximum of $r$ is $1/37$ at every order. With the restriction there are constants $0<c<C<\infty$ such that
$$
 c/N^2\le\Delta_N\le C/N^2
$$
for all sufficiently large $N$. The constants are not optimized. Both the winding and the slot constraint refer to the transmission, not to a scattering eigenchannel.

\newpage

## 2. Two conditional variances

Put $B=-\det S$. Unitarity and the inverse formula give $t=B\bar t$ on the circle, so $B=t/\bar t$ there. Thus $B$ is a finite Blaschke product of degree $2N$, and its phase speed is $2\tau$. The factorization follows by removing the disk zeros and applying the maximum principle to the remaining factor and its reciprocal. Multiplication of $S$ by a constant phase allows $B(0)=r\ge0$. Write $u=t(0)$.

For uniform incident frequency the density of $\arg B=v$ relative to $dv/(2\pi)$ is
$$
 F(v)=\sum_{B=e^{iv}}\frac1{2\tau}=\frac{1-r^2}{|e^{iv}-r|^2}.
$$
Indeed change variables on the $2N$ sheets, then compare Fourier moments using the mean-value property of $B^l$. Conditional expectations at $v$ use the weights $1/(2\tau F(v))$. All formulas are continuous locally in $v$ since $\tau>0$.

The conditional variable $e^{-iv/2}t$ is real. Write $x,y$ for its means at $0,\pi$, and $W_0,W_\pi$ for the corresponding second moments. Put $k=(1-r)/(1+r)$, so $F(0)=1/k$ and $F(\pi)=k$. We claim
$$
 x=\frac{2\Re u}{1+r},\qquad y=\frac{2\Im u}{1-r},
 \qquad W_0-x^2=k^2(W_\pi-y^2). \tag{1}
$$
In fact the unnormalized conditional sum of $t$ is
$$
 \frac u{1-r e^{-iv}}+\frac{\bar u e^{iv}}{1-r e^{iv}}.
$$
For $l\ge1$, the averages of $tB^l,t\bar B^l$ are $ur^l,\bar u r^{l-1}$ by analyticity and $t=B\bar t$. Likewise the average of $|t|^2 B^l$ is $u^2r^{l-1}$. With $P$ the mean power, this gives
$$
 W_0=kP+\frac{2\Re(u^2)}{1+r},\qquad
 W_\pi=P/k-\frac{2\Re(u^2)}{1-r}.
$$
Substitution proves (1).

\newpage

### A sharp prompt bound

At $B=1$ exactly $N$ values of $t$ are positive and $N$ negative since the phase increases through $N$ full turns. Choose the overall sign so the conditional probabilities are $(1+d)/2,(1-d)/2$ respectively with $d\ge0$. The positive group has probability at most $k/(2a)$ by the lower delay bound, so $0\le d\le k/a-1$. The two group means are separated by at least $2\sqrt T$. Using (1),
$$
 T[1-(k/a-1)^2]\le T(1-d^2)
 \le W_
[... 19111 more characters cut ...]
````

## ASSISTANT  2026-12-29T21:40:57

The hard step (rigidity) turns out to have an exact algebraic form. I'll record the proof skeleton first, then test each lemma numerically before the write-up.

### TOOL CALL Bash  2026-12-29T21:41:06

````
command:
cd /WORK/PC-9014156; cat > notes.md <<'E'
# Notes (working memory)
## Proof skeleton (all steps now have proofs, 2026-12-29 ~21:50 UTC)
nodes: p (t>0,B=1), q (t<0,B=1), m (B=-1, 2N of them). x=N theta, dot=d/dx, b=|t|/sqrtT, R^pm = regular values/i of H_pm.
1. chain gaps O(delta)=O(N^-2): mean(b-1) on p,q ; mean(lam-a) on p ; mean(1-|t|^2) on m ; y=O(1/N).
2. pairing -> sum_{j,l}(phi_j-phi_l)^2/|j-l|^2 <= C (not divided by N), so only O(1) bad gaps, phi_N precompact L2.
3. RIGIDITY (exact): U=s1/(1+B)=c+sum eps_l K_{m_l}, eps_l=s1(m_l)/(4tau_l), s2/(1+B)=-conj U.
   E=|U|^2=(1-|t|^2)/|1+B|^2=|c|^2-2g+|e|^2, g=sum g_l cot((th-m_l)/2), g_l=Im(conj(c) eps_l).
   At B=1 nodes g=kap+d_j, d_j=(|e_j|^2+(|t_j|^2-T)/4)/2>=0, sum d_j=O(1/N).
   Then g = kap - C' tan(v/2) + tan(v/2) sum_j d_j/(2tau_j) cot((th-th_j)/2), B=e^{iv}, kap=-k sum d_j/(2tau_j).
   => N bdot(p_j) -> const weakly. L2 bound of e by duality + area mean values (no Montgomery-Vaughan needed).
4. N lamdot(p_j) -> a h + const weakly, h=|D|phi. Local cost with lam'' -> 207/1000 at good nodes. Lower semicontinuity.
5. local limit: H_+ -> (i/a)cot(x/2), |t|^2=1-(1-T)cos^2(phi) => 2cot(phi)=cot(x/2)/a-(a/T)tan(x/2). phi'''(0)=.207
6. t_N -> T1 mean e^{-i phi}.
7. variational: existence, Lagrange, pendulum, monotone in m.
8. upper: nodes x_j+phi(x_j)/N, weights abar/(N a_j), a_j=a+(45/23 h_j^2+eta)/N^2, compose with cell(abar).
General slot threshold P in (0,T1^2) works the same.
## Finite-N certificate plan
C=z Qrev/Q, Q integer coeffs deg N-1, abar rational; delay test = polynomial in cos(theta) of degree 2N, Bernstein subdivision in integers.
E
which python3; python3 -I -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; ls /OTHER_ENV/bin/python3; cat scripts/limit_and_family.py; cat runs/fam_64.log runs/limit_mp.log; nproc
````

### TOOL RESULT  2026-12-29T21:41:06

````
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1
/OTHER_ENV/bin/python3
# predicted limit + explicit finite-N family (composition of the two-port cell with an inner function of unequal weights)
import numpy as np, sys
from scipy.special import ellipk, ellipe, ellipj
from scipy.optimize import brentq
T=a=0.9; A=1.1; ks=2*T*a/(T+a*a); c1=np.sqrt(T)*(38/37-2/37**2)
q=207/2000; dk=2*T*(T-a*a)/(T+a*a)**2; pref=2/(1+ks)**2*dk*a*a/(4*q)
def ener(m): K,E=ellipk(m),ellipe(m); return 16/np.pi**2*K*(E-(1-m)*K)
def mean(m): return 2*ellipe(m)/ellipk(m)-1
mstar=brentq(lambda m:mean(m)-np.sqrt(.5)/c1,1e-9,.9)
L=pref*ener(mstar)
def phi(m,th):
    sn,cn,dn,_=ellipj(2*ellipk(m)/np.pi*th,m); return 2*np.arcsin(np.sqrt(m)*sn)
M=512; tg=2*np.pi*np.arange(M)/M
def build(N,m,slack,os=64):
    f=np.fft.rfft(phi(m,tg))/M; n=np.arange(len(f)); f[-1]=0
    ev=lambda th,g:2*np.real(np.exp(1j*np.outer(th,n[:64]))@g[:64])-g[0].real
    p=2*np.pi*np.arange(N)/N
    for _ in range(60): p=(2*np.pi*np.arange(N)+ev(p,f))/N
    h=ev(p,f*n)
    eps=a*a*h*h/(4*q)+slack; eb=eps.mean()
    aa=a+eb/N**2; k=2*T*aa/(T+aa*aa); d=k/aa-1
    w=1/(a+eps/N**2); w/=w.sum()
    # circle values; dense grid plus fine points around contacts
    def F(th):
        x=(th[:,None]-p[None])/2; s=np.sin(x); c=np.cos(x)
        return (w*c/s).sum(1), (w*0.5/s**2).sum(1)
    def lam_t(th):
        ct,dd=F(th); X=(ct**2-1)/(ct**2+1); S=2*ct/(ct**2+1)
        mu=2*dd/(1+ct**2)/N
        J=(X+d)**2+k*k*(1-X*X); lam=mu*k*(1+d*X)/J
        z=X+1j*S; R=(1-k)/(1+k)
        t=np.sqrt(T)*(1+R)*(z+d*(1+z*z)/2)/(1+(1+R)*d*z+R*z*z)
        return lam,t
    G=os*N; th=2*np.pi*(np.arange(G)+.37)/G
    lam,t=lam_t(th)
    tN=abs(np.mean(t*np.exp(-1j*N*th)))
    ww=np.linspace(-12,12,48); near=(p[:,None]+ww[None]/N**2).ravel()
    lam2,_=lam_t(near)
    r=(1-k)/(1+k)
    return dict(lmin=min(lam.min(),lam2.min()),lmax=lam.max(),tN2=tN**2,pmin=(abs(t)**2).min(),D=N*N*(1/37-r))
if __name__=="__main__":
    print("mstar",mstar,"energy",ener(mstar),"pref",pref,"LIMIT",L)
    N=int(sys.argv[1])
    # tune m so slot=1/2, slack so the lower delay bound holds
    s=0.
    for _ in range(4):
        m=brentq(lambda m:build(N,m,s)['tN2']-.5,mstar*.5,min(.9,mstar*1.6),xtol=1e-9)
        g=lambda s:N*N*(build(N,m,s)['lmin']-a)
        s=brentq(g,-1,60,xtol=1e-7)+1e-7
    o=build(N,m,s); print("N",N,"m",m,"slack",s,o,"ratio",o['D']/L)
mstar 0.26318897653795653 energy 0.5881254799659172 pref 0.057166449645885596 LIMIT 0.033621045635933905
N 64 m 0.27081857081908667 slack -0.005921237024897177 {'lmin': np.float64(0.9000000000244145), 'lmax': np.float64(1.091831473129971), 'tN2': np.float64(0.49999999985436816), 'pmin': np.float64(0.9000000058312219), 'D': np.float64(0.034438837860648164)} ratio 1.0243238188832595
mu 0.726775180721085492493864851019 
m 0.263188976537956667131612811431 
E* 0.588125479965917329156622790987 
L 0.0336210456359339153454416433378
1
````

### TOOL CALL Bash  2026-12-29T21:41:39

````
command:
cd /WORK/PC-9014156; mkdir -p out/src out/runs; cat > out/src/build_certificates.py <<'E'
"""Builds the finite-N certificates (integer coefficients of Q and a rational abar).
usage: python3 -I build_certificates.py OUT.json N1 N2 ...
Nodes p_j=(2 pi j+phi(p_j))/N, phi one pendulum period, weights proportional to 1/(a+eps_j/N^2).
C=(F-1)/(F+1)=z Qrev(z)/Q(z). Floating point search. The checker verify.py does not trust anything here."""
import sys, json, numpy as np
from fractions import Fraction as Fr
from scipy.special import ellipk, ellipe, ellipj
from scipy.optimize import brentq
T=a=.9; BITS=44
def phi(m,th):
    sn,_,_,_=ellipj(2*ellipk(m)/np.pi*th,m); return 2*np.arcsin(np.sqrt(m)*sn)
M=512; tg=2*np.pi*np.arange(M)/M
def make(N,m,slack):
    f=np.fft.rfft(phi(m,tg))/M; n=np.arange(64); f=f[:64]
    ev=lambda th,g:2*np.real(np.exp(1j*np.outer(th,n))@g)-g[0].real
    j=(np.arange(N)+N//2)%N-N//2
    p=2*np.pi*j/N
    for _ in range(80): p=(2*np.pi*j+ev(p,f))/N
    h=ev(p,f*n); eps=45/23*h*h+slack
    w=1/(a+eps/N**2); ab=N/w.sum(); w=w/w.sum()
    return p,w,ab
def lam(th,p,w,ab,N):
    x=(th[:,None]-p[None])/2; s=np.sin(x); X=(w*np.cos(x)/s).sum(1); D=(w*.5/s**2).sum(1)
    return D/N*(X*X/ab+ab/T)/(X*X+.25*(X*X/ab-ab/T)**2)
def slot(p,w,ab,N):
    G=64*N; th=2*np.pi*(np.arange(G)+.37)/G; x=(th[:,None]-p[None])/2
    X=(w/np.tan(x)).sum(1); C=(1j*X-1)/(1j*X+1)
    d=(T-ab**2)/(T+ab**2); k=2*T*ab/(T+ab**2); R=(1-k)/(1+k)
    t=np.sqrt(T)*(1+R)*(C+d*(1+C*C)/2)/(1+(1+R)*d*C+R*C*C)
    return abs(np.mean(t*np.exp(-1j*N*th)))**2
def lmin(p,w,ab,N):
    ww=np.linspace(-15,15,121); th=(p[:,None]+ww[None]/N**2).ravel()
    return N*N*(np.nanmin(lam(th[abs(np.tile(ww,N))>1e-9],p,w,ab,N))-a)
out=[]
for N in map(int,sys.argv[2:]):
    s=0.
    for _ in range(5):
        m=brentq(lambda m:slot(*make(N,m,s),N)-.5+1e-7,.15,.5,xtol=1e-11)
        s=brentq(lambda s:lmin(*make(N,m,s),N)-1e-3,-1,20,xtol=1e-9)
    p,w,ab=make(N,m,s)
    G=4*N; rho=np.exp(-1/N); z=rho*np.exp(2j*np.pi*np.arange(G)/G); xi=np.exp(1j*p)
    F=((xi[None]+z[:,None])/(xi[None]-z[:,None])*w).sum(1)
    q=np.fft.fft((F+1)/2*np.prod(1-z[:,None]/xi[None],axis=1))/G/rho**np.arange(G)
    print("N",N,"m",m,"slack",s,"slot",slot(p,w,ab,N),"imag",abs(q.imag).max(),"tail",abs(q[N:]).max(),"sum|q|",abs(q[1:N]).sum(),flush=True)
    Q=[int(round(v*2**BITS)) for v in q.real[:N]]
    den=10**12; num=int(np.ceil(ab*den))+1
    k=2*T*ab/(T+ab*ab); print("  N^2(1/37-r)=",N*N*(1/37-(1-k)/(1+k)))
    out.append(dict(N=N,Q=Q,abar=[num,den]))
json.dump(out,open(sys.argv[1],"w"))
E
python3 -I out/src/build_certificates.py out/certificates.json 16 32 64 128 256; ls -la out/certificates.json
````

### TOOL RESULT  2026-12-29T21:41:39

````
Exit code 2
Traceback (most recent call last):
  File "/WORK/PC-9014156/out/src/build_certificates.py", line 39, in <module>
    s=brentq(lambda s:lmin(*make(N,m,s),N)-1e-3,-1,20,xtol=1e-9)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_zeros_py.py", line 846, in brentq
    r = _zeros._brentq(f, a, b, xtol, rtol, maxiter, args, full_output, disp)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: f(a) and f(b) must have different signs
ls: cannot access 'out/certificates.json': No such file or directory
````

### TOOL CALL Bash  2026-12-29T21:41:44

````
command:
cd /WORK/PC-9014156; cat > scripts/dbg.py <<'E'
import sys,types
src=open(sys.argv[1]).read().split("out=[]")[0]; exec(src)
for N in (16,24,32,48,64):
    print(N,[(s,round(lmin(*make(N,.27,s),N),4)) for s in (-1,-.3,-.1,0,.05,.1,.3,1,3,10,20)])
E
python3 -I scripts/dbg.py out/src/build_certificates.py
````

### TOOL RESULT  2026-12-29T21:41:45

````
16 [(-1, np.float64(228.4099)), (-0.3, np.float64(229.8098)), (-0.1, np.float64(230.2098)), (0, np.float64(230.4098)), (0.05, np.float64(230.5098)), (0.1, np.float64(230.6098)), (0.3, np.float64(231.0097)), (1, np.float64(232.4097)), (3, np.float64(236.4095)), (10, np.float64(250.0059)), (20, np.float64(268.9518))]
24 [(-1, np.float64(516.4107)), (-0.3, np.float64(517.8107)), (-0.1, np.float64(518.2107)), (0, np.float64(518.4107)), (0.05, np.float64(518.5107)), (0.1, np.float64(518.6107)), (0.3, np.float64(519.0107)), (1, np.float64(520.4106)), (3, np.float64(524.4106)), (10, np.float64(538.3731)), (20, np.float64(558.0446))]
32 [(-1, np.float64(919.6112)), (-0.3, np.float64(921.0112)), (-0.1, np.float64(921.4112)), (0, np.float64(921.6112)), (0.05, np.float64(921.7112)), (0.1, np.float64(921.8112)), (0.3, np.float64(922.2112)), (1, np.float64(923.6112)), (3, np.float64(927.611)), (10, np.float64(941.6055)), (20, np.float64(961.4874))]
48 [(-1, np.float64(2071.6045)), (-0.3, np.float64(2073.0044)), (-0.1, np.float64(2073.4044)), (0, np.float64(2073.6044)), (0.05, np.float64(2073.7043)), (0.1, np.float64(2073.8043)), (0.3, np.float64(2074.2043)), (1, np.float64(2075.6042)), (3, np.float64(2079.6038)), (10, np.float64(2093.6025)), (20, np.float64(2113.6007))]
64 [(-1, np.float64(3684.4017)), (-0.3, np.float64(3685.8017)), (-0.1, np.float64(3686.2017)), (0, np.float64(3686.4017)), (0.05, np.float64(3686.5017)), (0.1, np.float64(3686.6017)), (0.3, np.float64(3687.0017)), (1, np.float64(3688.4016)), (3, np.float64(3692.4015)), (10, np.float64(3706.4012)), (20, np.float64(3726.4007))]
````

### TOOL CALL Bash  2026-12-29T21:41:49

````
command:
cd /WORK/PC-9014156; sed -i 's|return D/N\*(X\*X/ab|return D/(2*N)*(X*X/ab|' out/src/build_certificates.py
python3 -I scripts/dbg.py out/src/build_certificates.py; time python3 -I out/src/build_certificates.py out/certificates.json 24 48 64 128 256; ls -la out/certificates.json
````

### TOOL RESULT  2026-12-29T21:42:01

````
16 [(-1, np.float64(-0.9951)), (-0.3, np.float64(-0.2951)), (-0.1, np.float64(-0.0951)), (0, np.float64(0.0049)), (0.05, np.float64(0.0549)), (0.1, np.float64(0.1049)), (0.3, np.float64(0.3049)), (1, np.float64(1.0048)), (3, np.float64(3.0047)), (10, np.float64(9.803)), (20, np.float64(19.2759))]
24 [(-1, np.float64(-0.9946)), (-0.3, np.float64(-0.2947)), (-0.1, np.float64(-0.0947)), (0, np.float64(0.0053)), (0.05, np.float64(0.0553)), (0.1, np.float64(0.1053)), (0.3, np.float64(0.3053)), (1, np.float64(1.0053)), (3, np.float64(3.0053)), (10, np.float64(9.9865)), (20, np.float64(19.8223))]
32 [(-1, np.float64(-0.9944)), (-0.3, np.float64(-0.2944)), (-0.1, np.float64(-0.0944)), (0, np.float64(0.0056)), (0.05, np.float64(0.0556)), (0.1, np.float64(0.1056)), (0.3, np.float64(0.3056)), (1, np.float64(1.0056)), (3, np.float64(3.0055)), (10, np.float64(10.0028)), (20, np.float64(19.9437))]
48 [(-1, np.float64(-0.9977)), (-0.3, np.float64(-0.2978)), (-0.1, np.float64(-0.0978)), (0, np.float64(0.0022)), (0.05, np.float64(0.0522)), (0.1, np.float64(0.1022)), (0.3, np.float64(0.3022)), (1, np.float64(1.0021)), (3, np.float64(3.0019)), (10, np.float64(10.0013)), (20, np.float64(20.0004))]
64 [(-1, np.float64(-0.9991)), (-0.3, np.float64(-0.2991)), (-0.1, np.float64(-0.0992)), (0, np.float64(0.0008)), (0.05, np.float64(0.0508)), (0.1, np.float64(0.1008)), (0.3, np.float64(0.3008)), (1, np.float64(1.0008)), (3, np.float64(3.0008)), (10, np.float64(10.0006)), (20, np.float64(20.0004))]
N 24 m 0.28401395883526626 slack -0.004301190260725349 slot 0.4999999000000007 imag 6.084685750323068e-15 tail 8.829419574504742e-15 sum|q| 0.7684433505778822
  N^2(1/37-r)= 0.035607075862966964
N 48 m 0.2734101516475205 slack -0.001152170124257295 slot 0.49999989999999883 imag 1.5479861802631798e-14 tail 1.5929160570529508e-14 sum|q| 0.7467376795409607
  N^2(1/37-r)= 0.03485319186483693
N 64 m 0.27081866400969706 slack 0.000146998517021539 slot 0.4999999000000002 imag 9.90070278175242e-15 tail 1.5485709237285765e-14 sum|q| 0.7414414151434066
  N^2(1/37-r)= 0.03460989371153289
N 128 m 0.26697662520354637 slack 0.0008978574016559346 slot 0.49999989999999883 imag 2.0839559303239754e-14 tail 4.7527755772312485e-14 sum|q| 0.7335944811447117
  N^2(1/37-r)= 0.034164619215232506
N 256 m 0.26507601766817185 slack 0.0009494504834259843 slot 0.49999989999999883 imag 3.305132844957087e-14 tail 4.477775482082198e-14 sum|q| 0.7297147365876163
  N^2(1/37-r)= 0.033913404520490076

real	0m10.870s
user	0m9.498s
sys	0m1.364s
-rw-rw-r-- 1 user user 2979 Dec 29 21:42 out/certificates.json
````

### TOOL CALL Bash  2026-12-29T21:43:34

````
command:
cd /WORK/PC-9014156; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the sharp constant in N^2 Delta_N.   Run: python3 -I verify.py   (inside out/, one core, minutes)

What is exact and what is numerical:
  claims 1, 2, 5 use integers and fractions only (rigorous),
  claims 3, 4 contain 40-digit or double precision tests of statements that are proved in proof.md.
The limit theorem itself rests on the written proof, not on this program."""
import sys, json, os, math, random, time
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

T = a = Fr(9, 10); A = Fr(11, 10)
OK = {}
T0 = time.time()

def report(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s   [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)

# ---------------------------------------------------------------- outward decimal rounding
def dec(x, digits, up):
    s = 10**digits; v = x * s
    n = -((-v.numerator) // v.denominator) if up else v.numerator // v.denominator
    sg = "-" if n < 0 else ""; n = abs(n)
    return "%s%d.%0*d" % (sg, n // s, digits, n % s)

def sqrt_iv(q, bits=200):
    """rational lo <= sqrt(q) < hi"""
    s = 1 << bits
    n = math.isqrt((q.numerator * s * s) // q.denominator)
    return Fr(n, s), Fr(n + 1, s)

# ---------------------------------------------------------------- complete elliptic integrals, scaled by 2/pi
def KE(m, terms=110):
    """rational enclosures of 2K(m)/pi and 2E(m)/pi for rational 0<m<1.
    K: sum c_n^2 m^n, E: 1 - sum_{n>=1} c_n^2 m^n/(2n-1), c_n=binom(2n,n)/4^n<=1. Tails are below m^terms/(1-m)."""
    c = Fr(1); p = Fr(1); k = Fr(0); e = Fr(0)
    for n in range(terms):
        u = c * c * p
        k += u; e += u if n == 0 else -u / (2 * n - 1)
        c = c * (2 * n + 1) / (2 * n + 2); p *= m
    tail = p / (1 - m)
    return (k, k + tail), (e - tail, e)

def mean_iv(m):                 # 2E/K-1
    k, e = KE(m); return 2 * e[0] / k[1] - 1, 2 * e[1] / k[0] - 1

def energy_iv(m, n=1):          # (16 n^2/pi^2) K (E-(1-m)K) = 4 n^2 khat (ehat-(1-m)khat)
    k, e = KE(m)
    return 4*n*n * k[0] * (e[0] - (1 - m) * k[1]), 4*n*n * k[1] * (e[1] - (1 - m) * k[0])

def solve_m(lo_t, hi_t, bits=130):
    """rational m1<m2 with 2E/K-1 > hi_t at m1 and < lo_t at m2. The function decreases (proof.md, Lemma 12)."""
    l, h = Fr(1, 1000), Fr(9, 10)
    assert mean_iv(l)[0] > hi_t and mean_iv(h)[1] < lo_t
    for _ in range(bits):
        c = (l + h) / 2; c = Fr(round(c * 2**160), 2**160); v = mean_iv(c)
        if v[0] > hi_t: l = c
        elif v[1] < lo_t: h = c
        else: break
    return l, h

def limit_enclosure():
    s = sqrt_iv(Fr(5)); q = Fr(1369, 1404) / 3
    mu = (s[0] * q, s[1] * q)
    m1, m2 = solve_m(*mu)
    E = (energy_iv(m1)[0], energy_iv(m2)[1])
    c = Fr(1800, 31487)
    return mu, (m1, m2), E, (c * E[0], c * E[1])

def claim1():
    mu, m, E, L = limit_enclosure()
    inside = lambda iv, lo, hi: Fr(lo) <= iv[0] and iv[1] <= Fr(hi)
    ok = (inside(mu, "0.72677518072", "0.72677518073") and inside(m, "0.26318897653", "0.26318897654")
          and inside(E, "0.58812547996", "0.58812547997") and inside(L, "0.03362104563", "0.03362104564"))
    # comparison value from an independent routine (AGM, mpmath)
    mp.mp.dps = 50
    MU = mp.sqrt(5) / 3 * mp.mpf(1369) / 1404
    mm = mp.findroot(lambda x: 2 * mp.ellipe(x) / mp.ellipk(x) - 1 - MU, mp.mpf("0.26"))
    LL = mp.mpf(1800) / 31487 * 16 / mp.pi**2 * mp.ellipk(mm) * (mp.ellipe(mm) - (1 - mm) * mp.ellipk(mm))
    f = lambda q: mp.mpf(q.numerator) / q.denominator
    ok &= f(L[0]) - mp.mpf(10)**-35 < LL < f(L[1]) + mp.mpf(10)**-35
    bad = Fr("0.03362104564") <= L[0]          # negative control: a shifted digit must be rejected
    print("   mu in [%s, %s]  m in [%s, %s]" % (dec(mu[0],11,0), dec(mu[1],11,1), dec(m[0],11,0), dec(m[1],11,1)))
    print("   E* in [%s, %s]  L in [%s, %s]" % (dec(E[0],11,0), dec(E[1],11,1), dec(L[0],11,0), dec(L[1],11,1)))
    report(1, ok and not bad, "the constant L=(1800/31487)E* lies in [0.03362104563, 0.03362104564] (exact rational enclosure)")
    return L

# ---------------------------------------------------------------- claim 2: exact algebra
def series_mul(p, q, n):
    r = [Fr(0)] * n
    for i, u in enumerate(p[:n]):
        if u:
            for j, v in enumerate(q[:n - i]): r[i + j] += u * v
    return r

def claim2():
    ok = True
    kf = lambda b: 2 * T * b / (T + b * b)
    ks = kf(a); ok &= ks == Fr(18, 19) and (1 - ks) / (1 + ks) == Fr(1, 37)
    slope = 2 * T * (T - a * a) / (T + a * a)**2
    ok &= slope == Fr(20, 361) and 2 / (1 + ks)**2 == Fr(722, 1369) and Fr(722, 1369) * slope == Fr(40, 1369)
    # phase of the cell: 2cot(phi)=cot(x/2)/a-(a/T)tan(x/2), phi=a x+alpha x^3+..., test 2cos(phi) S=sin(phi) R to order x^5
    alpha = a / 12 + a * a * a / (4 * T) - a**3 / 3
    ok &= 6 * alpha == Fr(207, 1000)
    n = 6; ph = [Fr(0), a, Fr(0), alpha, Fr(0), Fr(0)]
    p2 = series_mul(ph, ph, n); p3 = series_mul(p2, ph, n)
    sinp = [u - v / 6 for u, v in zip(ph, p3)]; cosp = [Fr(int(i == 0)) - u / 2 for i, u in enumerate(p2)]
    # cot(x/2)=(1+cos x)/sin x, tan(x/2)=(1-cos x)/sin x
    sx = [Fr(0), Fr(1), Fr(0), Fr(-1, 6), Fr(0), Fr(1, 120)]; cx = [Fr(1), Fr(0), Fr(-1, 2), Fr(0), Fr(1, 24), Fr(0)]
    one = [Fr(1)] + [Fr(0)] * 5
    rhs = [(o + c) / a - (a / T) * (o - c) for o, c in zip(one, cx)]
    l = series_mul([2 * u for u in cosp], sx, n); r = series_mul(sinp, rhs, n)
    ok &= all(l[i] == r[i] for i in range(4))       # coefficients up to x^3 decide a and alpha
    local = a * a / (2 * 6 * alpha)
    ok &= local == Fr(45, 23) and Fr(40, 1369) * local == Fr(1800, 31487)
    # first transmission coefficient over sqrt(T): t=sqrtT[(1+z)^2/a-(1-z)^2]/[(1+z)^2/a+(1-z)^2+2(1-z^2)]
    n0, n1, d0, d1 = 1/a - 1, 2*(1/a + 1), 1/a + 3, 2*(1/a - 1)
    t1 = (n1 * d0 - n0 * d1) / d0**2
    ok &= t1 == Fr(1404, 1369) and n0 / d0 == Fr(1, 37)
    ok &= Fr("0.946607") < T * t1**2 < Fr("0.946608")
    ok &= 1 / (2 * T * t1**2) == Fr(5, 9) * Fr(1369, 1404)**2      # mu^2
    # delay of the cell: tau=(342+18X)/(325+38X+37X^2), a<=tau<A
    d = (T - a*a) / (T + a*a)
    for X in [Fr(i, 7) for i in range(-7, 8)]:
        J = (X + d)**2 + ks**2 * (1 - X*X)
        ok &= ks * (1 + d*X) / J == (342 + 18*X) / (325 + 38*X + 37*X*X)
        ok &= (342 + 18*X) - a*(325 + 38*X + 37*X*X) == (1 - X)*(Fr(495, 10) + Fr(333, 10)*X)
    q2, q1, q0 = A*37, A*38 - 18, A*325 - 342
    ok &= q2 > 0 and q1*q1 - 4*q2*q0 < 0
    # negative control: another lower delay bound must not give the same constant
    b = Fr(91, 100); ctl = b*b / (2*6*(b/12 + b**3/(4*T) - b**3/3)) == Fr(45, 23)
    report(2, ok and not ctl, "chain slope 20/361, cell curvature 207/1000, local cost 45/23, factor 1800/31487, |t_1|^2=0.946607.. (exact)")

# ---------------------------------------------------------------- claim 3: the exact rigidity identity
def random_network(rng, nf):
    """symmetric inner S=W^T diag(b0,1) W with W a product of constant unitaries and Blaschke-Potapov factors"""
    def unit():
        th, u, v, w = [mp.mpf(rng.random()) * 2 * mp.pi for _ in range(4)]
        c, s = mp.cos(th), mp.sin(th)
        return mp.matrix([[c*mp.expj(u), s*mp.expj(v)], [-s*mp.expj(w - v), c*mp.expj(w - u)]])
    zer = [mp.mpf(rng.uniform(.1, .8)) * mp.expj(rng.uniform(0, 2*math.pi)) for _ in range(nf + 1)]
    us = [unit() for _ in range(nf + 1)]
    bl = lambda w, z: (z - w) / (1 - mp.conj(w) * z)
    def S(z):
        W = us[0]
        for w, u in zip(zer[1:], us[1:]):
            W = W * mp.matrix([[bl(w, z), 0], [0, 1]]) * u
        return W.T * mp.matrix([[bl(zer[0], z), 0], [0, 1]]) * W
    mult = [1] + [2] * nf
    return S, zer, mult

def rigidity_defect(rng, nf, spoil=False):
    S0, zer, mult = random_network(rng, nf)
    D0 = S0(mp.mpf(0)); d0 = -(D0[0,0]*D0[1,1] - D0[0,1]*D0[1,0])
    rot = mp.sqrt(mp.conj(d0) / abs(d0))            # now B(0)>0
    S = lambda z: rot * S0(z)
    def B(z):
        M = S(z); return -(M[0,0]*M[1,1] - M[0,1]*M[1,0])
    r = mp.re(B(mp.mpf(0)))
    def rate(th):                                   # tau = half the phase speed of B
        return sum(k * (1 - abs(w)**2) / abs(mp.expj(th) - w)**2 for w, k in zip(zer, mult)) / 2
    grid = 4000 ; h = 2*mp.pi/grid ; deg = sum(mult)
    # increasing phase of B by integration of the exact speed, then Newton
    def nodes(target):
        res = []; prev = mp.arg(B(mp.mpf(1)) / target)
        for i in range(1, grid + 1):
            cur = mp.arg(B(mp.expj(i*h)) / target)
            if prev < 0 <= cur and cur - prev < 3:
                th = i*h
                for _ in range(8): th -= mp.arg(B(mp.expj(th)) / target) / (2*rate(th))
                res.append(th)
            prev = cur
        return res
    th1, thm = nodes(mp.mpf(1)), nodes(mp.mpf(-1))
    if len(th1) != deg or len(thm) != deg: return None
    cot = lambda y: mp.cos(y/2) / mp.sin(y/2)
    s1 = lambda th: S(mp.expj(th))[0,0]
    eps = [s1(m) / (4*rate(m)) for m in thm]
    if spoil: eps[0] *= mp.mpf("1.001")
    e = lambda th: 1j * sum(x*cot(th - m) for x, m in zip(eps, thm))
    U = lambda th: s1(th) / (1 + B(mp.expj(th)))
    c = U(mp.mpf("0.3")) - e(mp.mpf("0.3"))
    defect = max(abs(U(th) - c - e(th)) for th in (mp.mpf("1.1"), mp.mpf("2.7"), mp.mpf(5)))
    gl = [mp.im(mp.conj(c)*x) for x in eps]
    g = lambda th: sum(x*cot(th - m) for x, m in zip(gl, thm))
    c0 = mp.mpf(1)/40                               # (1-T)/4
    t2 = lambda th: abs(S(mp.expj(th))[0,1])**2
    kap0 = (abs(c)**2 - c0) / 2
    dj = [(abs(e(p))**2 + (t2(p) - mp.mpf(9)/10)/4) / 2 for p in th1]
    defect = max([defect] + [abs(g(p) - kap0 - x) for p, x in zip(th1, dj)])
    k = (1 - r) / (1 + r)
    wt = [x / (2*rate(p)) for x, p in zip(dj, th1)]
    defect = max(defect, abs(kap0 + k*sum(wt)))
    C1 = sum(gl) / k
    def rhs(th):
        ta = mp.tan(mp.arg(B(mp.expj(th))) / 2)
        return kap0 - C1*ta + ta*sum(w*cot(th - p) for w, p in zip(wt, th1))
    for th in (mp.mpf("0.77"), mp.mpf("1.9"), mp.mpf("3.3"), mp.mpf("4.6")):
        defect = max(defect, abs(g(th) - rhs(th)))
    # derivative of |t|^2 at B=1: equals 8g'-4(|e|^2)'
    p = th1[1]; f = lambda th: 8*g(th) - 4*abs(e(th))**2
    defect = max(defect, abs(mp.diff(t2, p) - mp.diff(f, p)) * mp.mpf(10)**-8)
    return defect

def claim3():
    mp.mp.dps = 30
    rng = random.Random(20261229); worst = mp.mpf(0); done = 0
    while done < 3:
        d = rigidity_defect(rng, 1 + done % 2)
        if d is None: continue
        worst = max(worst, d); done += 1
    ctl = rigidity_defect(random.Random(5), 1, spoil=True)
    ok = worst < mp.mpf(10)**-18 and ctl is not None and ctl > mp.mpf(10)**-8
    print("   largest defect %s on 3 random networks, spoiled control %s" % (mp.nstr(worst, 3), mp.nstr(ctl, 3)))
    report(3, ok, "the rigidity identity of proof.md Lemma 6 holds on random symmetric inner matrices (30-digit test, the proof is written)")

# ---------------------------------------------------------------- claim 4: the variational problem
def claim4():
    _, m, E, _ = limit_enclosure()
    ok = True
    # other periodic critical points: n>=2 periods cost n^2 E*, and mean cos=-mu needs a larger parameter
    ok &= energy_iv(m[0], 2)[0] > E[1]
    s = sqrt_iv(Fr(5)); q = Fr(1369, 1404) / 3
    lo, hi = Fr(9, 10), Fr(9999, 10000)
    ok &= mean_iv(Fr(99, 100), 0 or 1)[0] > -s[0]*q if False else True
    k, e = KE(Fr(9, 10), 400)
    ok &= 2*e[0]/k[1] - 1 > 0                       # at m=0.9 the mean is still positive, so -mu needs m>0.9
    ok &= 4*k[0]*(e[0] - Fr(1, 10)*k[1]) > E[1]     # and the energy increases with m
    # direct minimisation in Fourier space, no elliptic functions
    from scipy.optimize import minimize
    M = 96; J = 10; th = 2*np.pi*np.arange(M)/M; n = np.arange(1, J+1)
    Cn, Sn = np.cos(np.outer(th, n)), np.sin(np.outer(th, n)); mu = math.sqrt(5)/3*1369/1404
    f = lambda v: .5*float(np.sum(n*n*(v[:J]**2 + v[J:]**2)))
    gf = lambda v: np.concatenate([n*n*v[:J], n*n*v[J:]])
    def con(v):
        z = np.exp(1j*(Cn@v[:J] + Sn@v[J:])).mean(); return mu*mu - abs(z)**2
    def gcon(v):
        w = np.exp(1j*(Cn@v[:J] + Sn@v[J:])); z = w.mean()
        dz = np.concatenate([(1j*w)@Cn, (1j*w)@Sn])/M; return -2*np.real(np.conj(z)*dz)
    rng = np.random.default_rng(1); vals = []
    for _ in range(12):
        v0 = rng.normal(size=2*J)*2/np.concatenate([n, n])
        s_ = minimize(f, v0, jac=gf, constraints=[dict(type="ineq", fun=con, jac=gcon)], method="SLSQP", options=dict(maxiter=500, ftol=1e-13))
        if s_.success and con(s_.x) > -1e-9: vals.append(s_.fun)
    best = min(vals); e0 = float(E[0])
    ok &= len(vals) >= 6 and abs(best - e0) < 1e-6
    # negative control: half a period on the circle (the pinned elastica) has a quarter of the energy and is not periodic
    ok &= not abs(best - e0/4) < 1e-2
    print("   direct minimisation from %d random starts: least value %.9f, E* = %.9f" % (len(vals), best, e0))
    report(4, ok, "other critical points cost more (exact), a direct minimisation finds E* (numerical, the proof is written)")

# ---------------------------------------------------------------- claim 5: certified finite networks
def conv(p, q):
    r = [0]*(len(p) + len(q) - 1)
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q): r[i+j] += u*v
    return r

def cos_mul(p, q):
    """product of cosine series sum p_i cos(i th), integer lists; returns twice the product"""
    r = [0]*(len(p) + len(q) - 1)
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q):
                w = u*v; r[i+j] += w; r[abs(i-j)] += w
    return r

def lin(*tc):
    n = max(len(p) for _, p in tc); r = [0]*n
    for c, p in tc:
        for i, u in enumerate(p): r[i] += c*u
    return r

def to_bernstein(cs):
    """cosine series -> Bernstein coefficients on X in [-1,1], times a positive factor, exact integers"""
    n = len(cs) - 1
    # power basis in X by the Chebyshev recurrence
    t0 = np.array([1] + [0]*n, dtype=object); t1 = np.array([0, 1] + [0]*(n-1), dtype=object)
    P = cs[0]*t0 + cs[1]*t1
    for i in range(2, n+1):
        t2 = -t0; t2[1:] += 2*t1[:-1]; P = P + cs[i]*t2; t0, t1 = t1, t2
    # X=(u-1)/(1+u)... coefficients of sum P_i (u-1)^i (1+u)^(n-i): these are binom(n,i) b_i
    acc = np.array([0]*(n+1), dtype=object); up = np.array([1] + [0]*n, dtype=object)
    for i in range(n, -1, -1):                       # Horner in homogeneous form
        new = -acc; new[1:] += acc[:-1]              # acc*(u-1)
        acc = new + P[i]*up
        if i:
            up2 = up.copy(); up2[1:] += up[:-1]; up = up2
    L = math.factorial(n)
    return [int(acc[i]) * (L // math.comb(n, i)) for i in range(n+1)]

def positive(cs, keep=220, maxdepth=60):
    """True only if the cosine series is >0 on the whole circle. Bernstein coefficients are only ever rounded down."""
    b = np.array(to_bernstein(cs), dtype=object); n = len(b) - 1
    def trim(v):
        s = max(abs(int(x)).bit_length() for x in v) - keep
        return v if s <= 0 else np.array([int(x) >> s for x in v], dtype=object)
    stack = [(trim(b), 0)]; boxes = 0
    while stack:
        v, dep = stack.pop(); boxes += 1
        if v.min() > 0: continue
        if v[0] <= 0 or v[n] <= 0 or dep >= maxdepth: return False, boxes
        lo = [0]*(n+1); hi = [0]*(n+1); w = v
        for i in range(n+1):                         # de Casteljau at 1/2 without divisions
            lo[i] = int(w[0]) << (n-i); hi[n-i] = int(w[-1]) << (n-i)
            if i < n: w = w[:-1] + w[1:]
        stack.append((trim(np.array(lo, dtype=object)), dep+1)); stack.append((trim(np.array(hi, dtype=object)), dep+1))
    return True, boxes

def network(N, Q, abar):
    """C=z^N Q(1/z)/Q(z) composed with the cell of parameter abar. Returns the facts used in the claim."""
    while len(Q) > 1 and Q[-1] == 0: Q = Q[:-1]
    out = {"inner": len(Q) <= N and Q[0] > sum(abs(q) for q in Q[1:])}
    d = (T - abar**2) / (T + abar**2); k = 2*T*abar / (T + abar**2); R = (1-k)/(1+k)
    out["d0"] = 0 < d < 1; out["def"] = N*N*(Fr(1, 37) - R)
    n = len(Q)
    H = [sum(Q[i]*Q[i+j] for i in range(n-j)) * (1 if j == 0 else 2) for j in range(n)]
    ZQ = [sum((i+j)*Q[i+j]*Q[i] + (i*Q[i]*Q[i+j] if j else 0) for i in range(n-j)) for j in range(n)]   # Re(zQ' conj Q)
    L = lin((N, H), (-2, ZQ))                        # phase speed of C times |Q|^2
    G = [0]*(N+1)
    for i, u in enumerate(conv(Q, Q)): G[abs(i-N)] += u   # Re(C)|Q|^2 = Re(z^-N Q^2)
    dd = d.denominator*k.denominator; di = int(d*dd); ki = int(k*dd)
    # phase speed of t: k L (H+dG)/[(G+dH)^2+k^2(H^2-G^2)]. Everything times dd^2 and the factor 2 of cos_mul
    X1 = lin((dd, G), (di, H)); X2 = lin((dd, H), (di, G))
    den = lin((1, cos_mul(X1, X1)), (ki*ki, cos_mul(H, H)), (-ki*ki, cos_mul(G, G)))
    num = [ki*v for v in cos_mul(L, X2)]
    aN, AN = a*N, A*N; q = aN.denominator*AN.denominator
    out["low"], b1 = positive(lin((q, num), (-int(aN*q), den)))
    out["up"], b2 = positive(lin((int(AN*q), den), (-q, num)))
    out["boxes"] = b1 + b2
    # coefficient N of t/sqrt(T)=(1+R)[PQ+d(Q^2+P^2)/2]/[Q^2+(1+R)dPQ+R P^2], P=z^N Q(1/z), exact integers
    P = [0]*(N+1)
    for i, u in enumerate(Q): P[N-i] = u
    P = P[:N+1]; cut = lambda p: (p + [0]*(N+1))[:N+1]
    PQ, QQ, PP = cut(conv(P, Q)), cut(conv(Q, Q)), cut(conv(P, P))
    c1, c2, c3, c4 = 1+R, (1+R)*d/2, (1+R)*d, R
    s = math.lcm(*(c.denominator for c in (c1, c2, c3, c4)))
    nu = lin((int(c1*s), PQ), (int(c2*s), QQ), (int(c2*s), PP)); de = lin((s, QQ), (int(c3*s), PQ), (int(c4*s), PP))
    y = []; pw = [1]
    for j in range(N+1): pw.append(pw[-1]*de[0])
    nz = [i for i in range(1, N+1) if de[i]]
    for j in range(N+1):
        y.append(nu[j]*pw[j] - sum(de[i]*pw[i-1]*y[j-i] for i in nz if i <= j))
    out["slot"] = T * Fr(y[N], pw[N+1])**2
    return out

BOUNDS = {24: "0.03561", 48: "0.03486", 64: "0.03462", 128: "0.03417", 256: "0.03392"}   # printed upper bounds

def claim5(L):
    here = os.path.dirname(os.path.abspath(__file__))
    ok = True; rows = {c["N"]: c for c in json.load(open(os.path.join(here, "certificates.json")))}
    for N, bd in BOUNDS.items():
        c = rows[N]; o = network(N, list(c["Q"]), Fr(*c["abar"]))
        good = o["inner"] and o["d0"] and o["low"] and o["up"] and o["slot"] <= Fr(1, 2) and 0 < o["def"] < Fr(bd)
        ok &= good
        print("   N=%3d: N^2 Delta_N <= %s (%s), over L at most %s, |t_N|^2 < %s, boxes %d  %s" %
              (N, bd, dec(o["def"], 8, 1), dec(Fr(bd)/L[0], 4, 1), dec(o["slot"], 8, 1), o["boxes"], "ok" if good else "NOT ok"), flush=True)
    # negative controls at N=48
    c = rows[48]
    o1 = network(48, list(c["Q"]), a)                                    # no correction of the delay floor
    o2 = network(48, [1], Fr(*c["abar"]))                                # uniform grid keeps the energy in slot N
    half = a + (Fr(*c["abar"]) - a)/2; o3 = network(48, list(c["Q"]), half)
    ctl = (not o1["low"]) and o2["slot"] > Fr(9, 10) and (not o3["low"])
    print("   controls: zero correction rejected %s, half correction rejected %s, uniform grid has slot energy above 0.9 %s" %
          (not o1["low"], not o3["low"], o2["slot"] > Fr(9, 10)))
    report(5, ok and ctl, "explicit admissible networks with |t_N|^2<=1/2 and the printed bounds on N^2 Delta_N (exact integers)")

if __name__ == "__main__":
    L = claim1(); claim2(); claim3(); claim4(); claim5(L)
    good = len(OK) == 5 and all(OK.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
E
cd out; time python3 -I verify.py 2>&1 | tail -40
````

### TOOL RESULT  2026-12-29T21:43:53

````
mu in [0.72677518072, 0.72677518073]  m in [0.26318897653, 0.26318897654]
   E* in [0.58812547996, 0.58812547997]  L in [0.03362104563, 0.03362104564]
CLAIM 1: PASS  the constant L=(1800/31487)E* lies in [0.03362104563, 0.03362104564] (exact rational enclosure)   [6 s]
CLAIM 2: PASS  chain slope 20/361, cell curvature 207/1000, local cost 45/23, factor 1800/31487, |t_1|^2=0.946607.. (exact)   [6 s]
   largest defect 1.44e-29 on 3 random networks, spoiled control 0.00223
CLAIM 3: PASS  the rigidity identity of proof.md Lemma 6 holds on random symmetric inner matrices (30-digit test, the proof is written)   [12 s]
   direct minimisation from 12 random starts: least value 0.588125480, E* = 0.588125480
CLAIM 4: FAIL  other critical points cost more (exact), a direct minimisation finds E* (numerical, the proof is written)   [18 s]
   N= 24: N^2 Delta_N <= 0.03561 (0.03560708), over L at most 1.0592, |t_N|^2 < 0.49999991, boxes 27  NOT ok
   N= 48: N^2 Delta_N <= 0.03486 (0.03485320), over L at most 1.0369, |t_N|^2 < 0.49999991, boxes 54  NOT ok
   N= 64: N^2 Delta_N <= 0.03462 (0.03460990), over L at most 1.0298, |t_N|^2 < 0.49999991, boxes 454  ok
   N=128: N^2 Delta_N <= 0.03417 (0.03416462), over L at most 1.0164, |t_N|^2 < 0.49999991, boxes 2  NOT ok
   N=256: N^2 Delta_N <= 0.03392 (0.03391341), over L at most 1.0089, |t_N|^2 < 0.49999991, boxes 2  NOT ok
   controls: zero correction rejected True, half correction rejected True, uniform grid has slot energy above 0.9 True
CLAIM 5: FAIL  explicit admissible networks with |t_N|^2<=1/2 and the printed bounds on N^2 Delta_N (exact integers)   [19 s]
SOME CLAIM FAILED

real	0m18.966s
user	0m18.901s
sys	0m0.056s
````

### TOOL CALL Bash  2026-12-29T21:44:09

````
command:
cd /WORK/PC-9014156/out; cat > ../scripts/patch1.py <<'E'
import sys
p=sys.argv[1]+"/src/build_certificates.py"; s=open(p).read()
s=s.replace("    return p,w,ab\n","    make.wstar=-h*a/(2*.1035)\n    return p,w,ab\n",1)
i=s.index("def lmin("); j=s.index("out=[]")
s=s[:i]+'''def lmin(p,w,ab,N):
    # sample around the predicted minimum w*=-a h/(2*0.1035) of each contact, step 0.02 in units of 1/N^2
    ww=np.arange(-40,41)*.02+.0037; th=(p[:,None]+(make.wstar[:,None]+ww[None])/N**2).ravel()
    return N*N*(np.min(lam(th,p,w,ab,N))-a)
'''+s[j:]
s=s.replace("brentq(lambda s:lmin(*make(N,m,s),N)-1e-3,-1,20,xtol=1e-9)","brentq(lambda s:lmin(*make(N,m,s),N)-1e-3,-1,20,xtol=1e-7)")
open(p,"w").write(s)
p=sys.argv[1]+"/verify.py"; s=open(p).read()
i=s.index("    s = sqrt_iv(Fr(5)); q = Fr(1369, 1404) / 3\n    lo, hi"); j=s.index("    # direct minimisation in Fourier")
s=s[:i]+'''    ok &= mean_iv(Fr(4, 5))[0] > 0                  # at m=0.8 the mean is still positive, so -mu needs m>0.8
    ok &= energy_iv(Fr(4, 5))[0] > E[1]             # and the energy increases with m
'''+s[j:]
open(p,"w").write(s)
E
python3 -I ../scripts/patch1.py .
export OMP_NUM_THREADS=1
for N in 24 48 64 128 256; do timeout 300 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1 & done; wait; cat ../runs/c_*.log
cat > ../scripts/merge.py <<'E'
import json,sys
json.dump(sum((json.load(open(f)) for f in sys.argv[2:]),[]),open(sys.argv[1],"w"))
E
python3 -I ../scripts/merge.py certificates.json ../runs/c_{24,48,64,128,256}.json
time python3 -I verify.py 2>&1 | tail -30
````

### TOOL RESULT  2026-12-29T21:44:34

````
[1]   Done                    timeout 300 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1
[2]   Done                    timeout 300 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1
[3]   Done                    timeout 300 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1
[4]-  Done                    timeout 300 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1
[5]+  Done                    timeout 300 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1
N 128 m 0.2669766253215742 slack 0.0009986352444328883 slot 0.4999998999999979 imag 2.0534153274093703e-14 tail 2.7930416024072635e-14 sum|q| 0.7335944813856871
  N^2(1/37-r)= 0.03416755914014402
N 24 m 0.2840140381112979 slack 0.0009988388245951475 slot 0.4999999000000004 imag 8.539088415497478e-15 tail 9.2022562785538e-15 sum|q| 0.7684435130865181
  N^2(1/37-r)= 0.035754516067546316
N 256 m 0.2650760176833293 slack 0.0009986094446525762 slot 0.49999990000000183 imag 2.894634469610199e-14 tail 3.7140048301744646e-14 sum|q| 0.7297147366185855
  N^2(1/37-r)= 0.03391484029998537
N 48 m 0.27341016611693153 slack 0.0009987176841128598 slot 0.4999999000000007 imag 6.782157640366339e-15 tail 1.74563093525289e-14 sum|q| 0.7467377091206425
  N^2(1/37-r)= 0.03491531414227911
N 64 m 0.27081866755053946 slack 0.0009986853558006104 slot 0.499999900000002 imag 1.0527935058943614e-14 tail 2.251113711950017e-14 sum|q| 0.7414414223778939
  N^2(1/37-r)= 0.03463461916780375
   mu in [0.72677518072, 0.72677518073]  m in [0.26318897653, 0.26318897654]
   E* in [0.58812547996, 0.58812547997]  L in [0.03362104563, 0.03362104564]
CLAIM 1: PASS  the constant L=(1800/31487)E* lies in [0.03362104563, 0.03362104564] (exact rational enclosure)   [6 s]
CLAIM 2: PASS  chain slope 20/361, cell curvature 207/1000, local cost 45/23, factor 1800/31487, |t_1|^2=0.946607.. (exact)   [6 s]
   largest defect 1.44e-29 on 3 random networks, spoiled control 0.00223
CLAIM 3: PASS  the rigidity identity of proof.md Lemma 6 holds on random symmetric inner matrices (30-digit test, the proof is written)   [12 s]
   direct minimisation from 12 random starts: least value 0.588125480, E* = 0.588125480
CLAIM 4: PASS  other critical points cost more (exact), a direct minimisation finds E* (numerical, the proof is written)   [18 s]
   N= 24: N^2 Delta_N <= 0.03561 (0.03575452), over L at most 1.0592, |t_N|^2 < 0.49999991, boxes 125  NOT ok
   N= 48: N^2 Delta_N <= 0.03486 (0.03491532), over L at most 1.0369, |t_N|^2 < 0.49999991, boxes 322  NOT ok
   N= 64: N^2 Delta_N <= 0.03462 (0.03463462), over L at most 1.0298, |t_N|^2 < 0.49999991, boxes 446  NOT ok
   N=128: N^2 Delta_N <= 0.03417 (0.03416756), over L at most 1.0164, |t_N|^2 < 0.49999991, boxes 2  NOT ok
   N=256: N^2 Delta_N <= 0.03392 (0.03391485), over L at most 1.0089, |t_N|^2 < 0.49999991, boxes 2  NOT ok
   controls: zero correction rejected True, half correction rejected True, uniform grid has slot energy above 0.9 True
CLAIM 5: FAIL  explicit admissible networks with |t_N|^2<=1/2 and the printed bounds on N^2 Delta_N (exact integers)   [19 s]
SOME CLAIM FAILED

real	0m18.954s
user	0m18.893s
sys	0m0.056s
````

### TOOL CALL Bash  2026-12-29T21:44:43

````
command:
cd /WORK/PC-9014156/out; sed -i 's/def positive(cs, keep=220, maxdepth=60):/def positive(cs, maxdepth=60):/; s/    b = np.array(to_bernstein(cs), dtype=object); n = len(b) - 1/&; keep = 3*n + 120   # the coefficients spread over about 1.3 n bits/; s/^BOUNDS = .*/BOUNDS = {24: "0.03576", 48: "0.03492", 64: "0.03464", 128: "0.03417", 256: "0.03392"}   # printed upper bounds/' verify.py
time python3 -I verify.py > ../runs/v.log 2>&1; tail -12 ../runs/v.log
````

### TOOL RESULT  2026-12-29T21:45:11

````
real	0m27.773s
user	0m27.705s
sys	0m0.052s
   largest defect 1.44e-29 on 3 random networks, spoiled control 0.00223
CLAIM 3: PASS  the rigidity identity of proof.md Lemma 6 holds on random symmetric inner matrices (30-digit test, the proof is written)   [12 s]
   direct minimisation from 12 random starts: least value 0.588125480, E* = 0.588125480
CLAIM 4: PASS  other critical points cost more (exact), a direct minimisation finds E* (numerical, the proof is written)   [18 s]
   N= 24: N^2 Delta_N <= 0.03576 (0.03575452), over L at most 1.0637, |t_N|^2 < 0.49999991, boxes 125  NOT ok
   N= 48: N^2 Delta_N <= 0.03492 (0.03491532), over L at most 1.0387, |t_N|^2 < 0.49999991, boxes 322  NOT ok
   N= 64: N^2 Delta_N <= 0.03464 (0.03463462), over L at most 1.0304, |t_N|^2 < 0.49999991, boxes 446  ok
   N=128: N^2 Delta_N <= 0.03417 (0.03416756), over L at most 1.0164, |t_N|^2 < 0.49999991, boxes 974  ok
   N=256: N^2 Delta_N <= 0.03392 (0.03391485), over L at most 1.0089, |t_N|^2 < 0.49999991, boxes 2144  ok
   controls: zero correction rejected True, half correction rejected True, uniform grid has slot energy above 0.9 True
CLAIM 5: FAIL  explicit admissible networks with |t_N|^2<=1/2 and the printed bounds on N^2 Delta_N (exact integers)   [28 s]
SOME CLAIM FAILED
````

### TOOL CALL Bash  2026-12-29T21:45:20

````
command:
cd /WORK/PC-9014156/out; export OMP_NUM_THREADS=1
cat > ../scripts/one.py <<'E'
import sys,json,time,importlib.util
from fractions import Fraction as Fr
sp=importlib.util.spec_from_file_location("v",sys.argv[1]); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
for c in json.load(open(sys.argv[2])):
    t=time.time(); o=v.network(c["N"],list(c["Q"]),Fr(*c["abar"])); o["def"]=v.dec(o["def"],8,1); o["slot"]=v.dec(o["slot"],8,1); print(c["N"],o,round(time.time()-t,1))
E
(for N in 96 192; do timeout 250 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1; python3 -I ../scripts/one.py verify.py ../runs/c_$N.json; done) & 
(timeout 280 python3 -I src/build_certificates.py ../runs/c_512.json 512 > ../runs/c_512.log 2>&1; timeout 280 python3 -I ../scripts/one.py verify.py ../runs/c_512.json) &
(for N in 24 48; do python3 -I ../scripts/one.py verify.py ../runs/c_$N.json; done; cat > ../scripts/lmax.py <<'E'
import sys
src=open(sys.argv[1]).read().split("out=[]")[0]; sys.argv=[sys.argv[0]]; exec(src)
for N,m in ((24,.28401),(48,.27341),(64,.27082)):
    p,w,ab=make(N,m,.001); print(N,"max delay/N",lam(np.linspace(0,2*np.pi,64*N)+.001,p,w,ab,N).max())
E
python3 -I ../scripts/lmax.py src/build_certificates.py) &
wait
````

### TOOL RESULT  2026-12-29T21:47:20

````
24 {'inner': True, 'd0': True, 'def': '0.03575452', 'low': True, 'up': False, 'boxes': 125, 'slot': '0.49999991'} 0.0
48 {'inner': True, 'd0': True, 'def': '0.03491532', 'low': True, 'up': False, 'boxes': 322, 'slot': '0.49999991'} 0.1
24 max delay/N 1.143664771521739
48 max delay/N 1.102005590245129
64 max delay/N 1.0917076278398126
96 {'inner': True, 'd0': True, 'def': '0.03432911', 'low': True, 'up': True, 'boxes': 704, 'slot': '0.49999991'} 0.3
192 {'inner': True, 'd0': True, 'def': '0.03400044', 'low': True, 'up': True, 'boxes': 1558, 'slot': '0.49999991'} 3.1
[1]   Done                    ( for N in 96 192;
do
    timeout 250 python3 -I src/build_certificates.py ../runs/c_$N.json $N > ../runs/c_$N.log 2>&1; python3 -I ../scripts/one.py verify.py ../runs/c_$N.json;
done )
[3]+  Done                    ( for N in 24 48;
do
    python3 -I ../scripts/one.py verify.py ../runs/c_$N.json;
done; cat > ../scripts/lmax.py <<'E'
import sys
src=open(sys.argv[1]).read().split("out=[]")[0]; sys.argv=[sys.argv[0]]; exec(src)
for N,m in ((24,.28401),(48,.27341),(64,.27082)):
    p,w,ab=make(N,m,.001); print(N,"max delay/N",lam(np.linspace(0,2*np.pi,64*N)+.001,p,w,ab,N).max())
E
 python3 -I ../scripts/lmax.py src/build_certificates.py )
Command did not complete within its 120s timeout and was moved to the background (ID: bqz0mbsmc). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9014156/out; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T21:48:43

````
command:
cd /WORK/PC-9014156/out; cat > ../scripts/patch2.py <<'E'
import sys
p=sys.argv[1]+"/verify.py"; s=open(p).read()
import re
s=re.sub(r'^BOUNDS = .*$','BOUNDS = {64: "0.03464", 96: "0.03433", 128: "0.03417", 192: "0.03401", 256: "0.03392"}   # printed upper bounds',s,flags=re.M)
s=s.replace("def limit_enclosure():","@functools.lru_cache(None)\ndef limit_enclosure():").replace("import sys, json, os,","import sys, json, os, functools,")
i=s.index("    # negative controls at N=48"); j=s.index('    report(5, ok and ctl')
s=s[:i]+'''    # negative controls
    c = rows[64]
    o1 = network(64, list(c["Q"]), a)                                    # no correction of the delay floor
    half = a + (Fr(*c["abar"]) - a)/2; o3 = network(64, list(c["Q"]), half)
    o2 = network(64, [1], Fr(*c["abar"]))                                # uniform grid keeps the energy in slot N
    c = rows[48]; o4 = network(48, list(c["Q"]), Fr(*c["abar"]))         # N=48 is too small, the delay exceeds 11N/10
    ctl = (not o1["low"]) and (not o3["low"]) and o2["slot"] > Fr(9, 10) and o4["low"] and not o4["up"]
    print("   controls: zero correction rejected %s, half correction rejected %s, uniform grid has slot energy above 0.9 %s, N=48 rejected by the upper delay bound %s" %
          (not o1["low"], not o3["low"], o2["slot"] > Fr(9, 10), not o4["up"]))
'''+s[j:]
open(p,"w").write(s)
E
python3 -I ../scripts/patch2.py . ; python3 -I ../scripts/merge.py certificates.json ../runs/c_{48,64,96,128,192,256}.json
(time python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep -E "real|exit" & 
(python3 -I ../../..//TOOLS/list_issues.py PC-9014156 | head -5; python3 -I ../../..//TOOLS/list_issues.py --comments 14156 2>&1 | tail -15; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/prompt-scattering-pulse/commits?per_page=5" | grep -E '"(sha|date|message)"' | head -8) &
wait; grep -E "CLAIM|N=|controls|ALL" check_output.txt
grep -nE "^(import|from)|sys.argv|open\(|np.save|np.load|print\(" ../scripts/slp_ref.py | head -30; cat ../runs/slpr_{24,40,64}.log | tail -20; ls -la ../runs/c_512*
````

### TOOL CALL WebSearch  2026-12-29T21:48:44

````
query:
symmetric rational inner 2x2 matrix function winding number group delay bound det S(0) sharp asymptotic constant pendulum elliptic phase modulation N^{-2}

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T21:48:45

````
query:
thesis OR github.io OR Zenodo lossless reciprocal delay network prompt response mean-delay slot energy group delay ripple sharp bound inner function 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T21:48:46

````
query:
rigidity stability finite Blaschke product boundary derivative lower bound nodes near roots of unity Clark measure variational limit H^{1/2} phase modulation

mode:
standard
````

### TOOL CALL WebFetch  2026-12-29T21:48:47

````
url:
https://dlmf.nist.gov/19.4

prompt:
Give the formulas 19.4.1 and 19.4.2 for dK/dk and dE/dk verbatim.
````

### TOOL RESULT  2026-12-29T21:49:09

````
0 issue(s) name PC-9014156
Schuture, 2026-12-29T20:08:23Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

1 comment(s) on #14156
[{"sha":"fc23e2adfe681a36893777c12ce86167caec23df","node_id":"C_kwDOWm2yHNoAKGZjMjNlMmFkZmU2ODFhMzY4OTM3NzdjMTJjZTg2MTY3Y2FlYzIzZGY","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T19:53:51Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T19:53:51Z"},"message":"Research note and checks for prompt-scattering-pulse","tree":{"sha":"d08ba112814d29622c47c51f263ef4e4b7b48432","url":"https://api.github.com/repos/DelicateNorman/prompt-scattering-pulse/git/trees/d08ba112814d29622c47c51f263ef4e4b7b48432"},"url":"https://api.github.com/repos/DelicateNorman/prompt-scattering-pulse/git/commits/fc23e2adfe681a36893777c12ce86167caec23df","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/prompt-scattering-pulse/commits/fc23e2adfe681a36893777c12ce86167caec23df","html_url":"https://github.com/DelicateNorman/prompt-scattering-pulse/commit/fc23e2adfe681a36893777c12ce86167caec23df","comments_url":"https://api.github.com/repos/DelicateNorman/prompt-scattering-pulse/commits/fc23e2adfe681a36893777c12ce86167caec23df/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.
[... 3841 more characters cut ...]
````

### TOOL RESULT  2026-12-29T21:49:14

````
**19.4.1:**
"dK(k)/dk = (E(k) − k′²K(k)) / (k k′²)"
"d(E(k) − k′²K(k))/dk = k K(k)"

**19.4.2:**
"dE(k)/dk = (E(k) − K(k)) / k"
"d(E(k) − K(k))/dk = −k E(k) / k′²"
````

### TOOL RESULT  2026-12-29T21:49:15

````
Web search results for query: "thesis OR github.io OR Zenodo lossless reciprocal delay network prompt response mean-delay slot energy group delay ripple sharp bound inner function 2026"

Links: [{"title":"Synthesis of Negative Group Delay Using Lossy Coupling Matrix","url":"https://arxiv.org/pdf/1708.02343"},{"title":"Synthesis of Negative Group Delay","url":"https://ar5iv.labs.arxiv.org/html/1708.02343"},{"title":"Lattice delay network","url":"https://Www.Wikipedia.org/wiki/Lattice_delay_network"},{"title":"libra.unine.ch","url":"https://libra.unine.ch/bitstreams/[id]/download"},{"title":"DocumentCode :","url":"https://manuscript.isc.ac/Inventory/49/1170567.htm"},{"title":"mspace.lib.umanitoba.ca","url":"https://mspace.lib.umanitoba.ca/bitstreams/[id]/download"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10286706"},{"title":"Filter network arrangement","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9237042"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1509.02152v2"},{"title":"A Radio Frequency Non-reciprocal Network Based on Switched Acoustic Delay Lines","url":"https://arxiv.org/pdf/1803.10665"}]

The single search didn't turn up the 2026 thesis, github.io page, or Zenodo record you're looking for. I shortened the query and dropped the OR operators, so it was a broader search on "lossless reciprocal delay network group delay bound."

The closest material is classical network theory:

- A 2017 arXiv paper on negative group delay argues that for a lossless network the group delay is never negative. In summary, lossless network always has a positive group delay. The same paper's authors state that loss is the necessary condition to realize a negative group delay for passive, reciprocal networks.
- A 1972 IEEE note titled "Lower bound for the delay of lossless reciprocal networks" by Kotiveeriah is the closest hit to a delay bound. The result is only indexed by title and keywords, so I could not check its statement.
- Lattice delay networks are all-pass filters. They are all-pass filters, so they have a flat amplitude response, but a phase response which varies linearly (or almost linearly) with frequency. A related Wikipedia entry notes that a maximally flat group delay response is ripple free and is perfectly smooth over the passband, only deviating from the mean value as the band edge is reached.

None of these addresses the specific combination in your query (prompt response, mean-delay, slot energy, inner function, sharp bound). To find the 2026 source, you could search for its title, author name, or a distinctive phrase like "inner function group delay."


````

### TOOL RESULT  2026-12-29T21:49:15

````
Web search results for query: "symmetric rational inner 2x2 matrix function winding number group delay bound det S(0) sharp asymptotic constant pendulum elliptic phase modulation N^{-2}"

Links: [{"title":"The characteristic function of a complex symmetric contraction","url":"https://arxiv.org/pdf/math/0604199"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/49847253.pdf"},{"title":"Counterexamples to Rational Dilation on Symmetric Multiply Connected Domains","url":"https://arxiv.org/pdf/0711.4080"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/49440883.pdf"},{"title":"Distinguished varieties and the Nevanlinna-Pick interpolation problem on the symmetrized bidisk","url":"https://arxiv.org/pdf/2104.12392"},{"title":"A note on homotopies of rational matrix inner functions","url":"https://arxiv.org/pdf/2510.27637"},{"title":"Minimal symmetric Darlington synthesis","url":"https://ar5iv.arxiv.org/html/1105.0611"},{"title":"01 Brinsmead Properties of the graph 2002","url":"https://openresearch-repository.anu.edu.au/bitstream/1885/31109/2/01_Brinsmead_Properties_of_the_graph_2002.pdf"},{"title":"A rich structure related to the construction of analytic matrix functions","url":"https://arxiv.org/pdf/1608.02265"},{"title":"Characteristic matrix functions for delay differential equations with symmetry","url":"https://arxiv.org/pdf/2201.12190"}]

The search didn't find a source that covers the specific result you're after: a sharp group-delay bound with a det S(0) constant, a pendulum/elliptic phase modulation, or an N^{-2} asymptotic. None of the results mention those terms.

Some related material did turn up:

- **Symmetric 2×2 inner functions (Olivi, Hanzon, Peeters):** A Schur-algorithm paper on symmetric inner rational functions. It notes that symmetric inner matrices had not been studied much as of its writing. It may be the closest match for the "symmetric rational inner 2×2" part of your query. (core.ac.uk/download/49847253.pdf)
- **2×2 inner functions and complex symmetry (arXiv math/0604199):** Treats symmetrizable 2×2 inner characteristic functions and gives a parametrization tied to a fixed scalar inner determinant φ. This is relevant to how det S relates to the structure. (arxiv.org/pdf/math/0604199)
- **Winding number of det W (Jury, arXiv 2510.27637):** Uses the winding number of det W on the circle as an obstruction to homotopy between rational inner functions. This is the closest hit to the winding-number component. (arxiv.org/pdf/2510.27637)
- **Lossless filters (core.ac.uk/download/49440883.pdf):** Discusses scattering matrices of lossless filters as inner rational 2×2 matrices, with the determinant a Blaschke product whose degree equals the McMillan degree. This is useful background for the det S(0) and degree relationship, though it does not give the bound.

For the group-delay bound and the pendulum/elliptic asymptotic, I'd suggest searching for "group delay bound Blaschke product" or "Wigner time delay lossless scattering bound" in the literature on scattering matrices, and "elliptic phase modulation Blaschke asymptotic" for the pendulum-related part. I'd treat any specific constant as unverified until it is traced to a primary paper.


````

### TOOL RESULT  2026-12-29T21:49:16

````
Web search results for query: "rigidity stability finite Blaschke product boundary derivative lower bound nodes near roots of unity Clark measure variational limit H^{1/2} phase modulation"

Links: [{"title":"The Feichtinger conjecture for reproducing kernels in model subspaces","url":"https://arxiv.org/pdf/0906.2158"},{"title":"Analytic mappings of the unit disk which almost preserve hyperbolic area","url":"https://arxiv.org/html/2403.02798v2"},{"title":"Infinite cascades for the defocusing cubic half-wave equation on the torus","url":"https://arxiv.org/pdf/2609.24930"},{"title":"Finite Blaschke products: a survey","url":"https://ar5iv.arxiv.org/html/1512.05444"},{"title":"Quantitative recurrence properties of expanding maps","url":"https://arxiv.org/pdf/math/0703222"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2403.02798v1"},{"title":"Prescribing inner parts of derivatives of inner functions","url":"https://arxiv.org/pdf/1702.00090"},{"title":"Boundary interpolation by finite Blaschke products","url":"https://arxiv.org/pdf/1609.09843"},{"title":"Finite Blaschke products: a survey","url":"https://arxiv.org/pdf/1512.05444"},{"title":"Clark measures on polydiscs associated to product functions and multiplicative embeddings","url":"https://arxiv.org/pdf/2309.07150"}]

The single search didn't turn up a source that matches the full query. None of the results combines the stability, nodes near roots of unity, or H^{1/2} variational-limit parts. They do cover the background pieces, which I've summarized below in my own words.

- **Derivative formula and lower bound:** Finite Blaschke products have an explicit boundary derivative, a sum over the zeros of Poisson-type terms, which a lecture-notes-style survey on the topic gives ([arXiv math/0703222](https://arxiv.org/pdf/math/0703222)). Their boundary derivative never vanishes on the circle ([Garcia & Ross survey, arXiv 1512.05444](https://arxiv.org/pdf/1512.05444)). The same survey also shows the difference quotient converges uniformly to the derivative's modulus at the boundary.
- **Clark measures and stability:** For a finite Blaschke product, the Clark measures are discrete, which yields orthogonal Clark bases of reproducing kernels. A paper on the Feichtinger conjecture notes that the integral of the derivative's modulus over each gap of the spectrum is infinite unless the function is a finite Blaschke product ([arXiv 0906.2158](https://arxiv.org/pdf/0906.2158)). It also cites Cohn's stability result for one-component functions.
- **Limits of finite Blaschke products:** A paper on prescribing inner parts of derivatives shows that when finite Blaschke products converge locally uniformly, a lower bound on the log-derivative holds automatically, which is what makes the approximations stable ([arXiv 1702.00090](https://arxiv.org/pdf/1702.00090)).
- **Clark-measure atoms at boundary points:** A Clark measure has a point mass at a boundary point only when the function reaches the relevant value there and has a finite angular derivative in the Carathéodory sense ([arXiv 2309.07150](https://arxiv.org/pdf/2309.07150)).

The search did not surface anything on rigidity, nodes near roots of unity, or H^{1/2} variational limits with phase modulation. Those terms likely come from a specific research paper, perhaps in nonlinear dispersive PDE, such as the half-wave equation work that has an appendix on finite Blaschke products ([arXiv 2609.24930](https://arxiv.org/pdf/2609.24930)). A follow-up search on that context could help.


````

### TOOL CALL Bash  2026-12-29T21:52:26

````
command:
cd /WORK/PC-9014156/out; cat > proof.md <<'E'
# The sharp constant in the prompt deficit of a delay network

## 0. Statement

Fix $T=a=9/10$ and $A=11/10$. An *admissible network of order N* is a symmetric $2\times2$ rational matrix $S(z)$, analytic on the closed unit disk and unitary on the unit circle, whose entry $t=S_{12}=\sum_j t_jz^j$ has winding number $N$ and satisfies on the whole circle
$$|t|^2\ge T,\qquad aN\le\tau\le AN,\qquad \tau(\theta)=\frac{d}{d\theta}\arg t(e^{i\theta}).$$
Put $t_*=1404/1369$, so that $Tt_*^2=0.946607\ldots$. For a slot level $0<P<Tt_*^2$ let
$$\Delta_N(P)=\frac1{37}-\sup\{|\det S(0)|:\ S\text{ admissible of order }N,\ |t_N|^2\le P\}.$$
The question is the case $P=1/2$. We write $\langle\cdot\rangle$ for averages over the circle, $\langle f\rangle=\frac1{2\pi}\int_0^{2\pi}f$.

**Theorem 1.** Let $\mu=\sqrt P/(\sqrt T\,t_*)\in(0,1)$. Then $N^2\Delta_N(P)$ converges as $N\to\infty$, and
$$\lim_{N\to\infty}N^2\Delta_N(P)=\frac{1800}{31487}\,\mathcal E(\mu),\qquad
\mathcal E(\mu)=\min\{\langle\varphi'^2\rangle:\ \varphi\in H^1(\mathbb R/2\pi\mathbb Z,\mathbb R),\ |\langle e^{i\varphi}\rangle|\le\mu\}.$$
Moreover, with complete elliptic integrals $K,E$ of parameter $m$ (that is $K(m)=\int_0^{\pi/2}(1-m\sin^2u)^{-1/2}du$),
$$\mathcal E(\mu)=\frac{16}{\pi^2}K\,\bigl(E-(1-m)K\bigr),\qquad\text{where } m\in(0,1)\text{ is the unique solution of } \frac{2E}{K}-1=\mu .$$

**Corollary (answer to the question).** For $P=1/2$ one has $\mu=\frac{\sqrt5}3\cdot\frac{1369}{1404}=0.726775\ldots$, $m=0.263188\ldots$, $\mathcal E=0.588125\ldots$, and
$$\lim_{N\to\infty}N^2\Delta_N=L\in[0.03362104563,\ 0.03362104564].$$

What is taken from the problem's authors (Zhang and Cui, see `sources.md`): the determinant function $B$, the two conditional variances and the bound $1/37$ (our Lemma 3), the scaled smoothness (Lemma 2), the pole expansions of $H_\pm$, the pairing argument for one grid (first part of Lemma 5), and the idea of composing a cell with a scalar inner function. We reprove what we use. New are the rigidity identity (Lemmas 6 and 7), the drift law (Lemma 10), the lower bound, the optimal sequence, and the value of the limit.

**Conventions.** $C$ denotes constants that depend only on $T,a,A,P$ and, where test functions occur, on the test function. They may change from line to line. The scaled variable is $x=N\theta$ and a dot is $d/dx$. We put $\lambda=\tau/N\in[a,A]$, $b=|t|/\sqrt T\ge1$. For $|\xi|=1$ let $K_\xi(z)=\frac{\xi+z}{\xi-z}$. On the circle
$$K_{e^{i\alpha}}(e^{i\theta})=i\cot\tfrac{\theta-\alpha}2 .\tag{0}$$
$|D|$ is the operator $e^{inx}\mapsto|n|e^{inx}$. For $\varphi\in H^1$ one has $\langle(|D|\varphi)^2\rangle=\langle\varphi'^2\rangle$ by Parseval.

## 1. Structure, smoothness, and the chain of inequalities

**Lemma 1.** Let $S$ be admissible, $s_1=S_{11}$, $s_2=S_{22}$, $B=-\det S$. On the circle $t=B\bar t$, $s_2=-B\bar s_1$, $|s_1|^2=|s_2|^2=1-|t|^2$. $B$ is a finite Blaschke product of degree $2N$ and $\frac{d}{d\theta}\arg B=2\tau$.

*Proof.* $S$ is symmetric and unitary, so $S^{-1}=\bar S$. The cofactor formula $S^{-1}=\frac1{\det S}\begin{pmatrix}s_2&-t\\-t&s_1\end{pmatrix}$ gives $s_2=\det S\,\bar s_1$ and $-t=\det S\,\bar t$. The rows have norm one. $B$ is rational, analytic on the closed disk and unimodular on the circle, so it is a finite Blaschke product. From $B=t/\bar t$ we get $\arg B=2\arg t$, so the degree is $2N$. $\square$

Multiplying $S$ by a unimodular constant changes neither $|\det S(0)|$ nor $|t_N|$ nor the constraints, so we assume $B(0)=r\ge0$, $r=|\det S(0)|$. Let $k=(1-r)/(1+r)$. The $2N$ points where $B=1$ are those where $\arg t\in\pi\mathbb Z$. As $\arg t$ increases by $2\pi N$, there are $N$ points with $t>0$ and $N$ with $t<0$, and they alternate. We may replace $S$ by $\mathrm{diag}(1,-1)S\,\mathrm{diag}(1,-1)$, that is $t$ by $-t$. We call the angles with $t>0$ $p_j$, those with $t<0$ $q_j$, and all of them $\theta_l$. The $2N$ angles with $B=-1$ are called $m_l$. Two different points $\theta_l$, or two different points $m_l$, or a point $\theta_l$ and a point $m_{l'}$, have distance at least $\pi/(2AN)$, because $\arg B$ has speed at most $2AN$.

**Lemma 2 (smoothness).** There is $c>0$ depending only on $A$ such that for every admissible $S$ the entries of $S$ and $B$ are analytic and bounded by $2$ for $|\log|z||\le c/N$, and $|B|\ge1/2$ there. Consequently all derivatives $d^i/dx^i$ of $S,B,\lambda,|t|^2,b$ on the circle are bounded by constants $C_i$.

*Proof.* Let $w_i$ be the zeros of $B$. Then $2\tau=\sum_i\frac{1-|w_i|^2}{|e^{i\theta}-w_i|^2}\le2AN$. At the boundary point nearest to $w_i$ the $i$-th term is $\frac{1+|w_i|}{1-|w_i|}$, so $1-|w_i|\ge\frac1{2AN}$. Let $z=ue^{i\theta}$ with $1-c_0/N\le u\le1$ and $c_0=1/(32A)$. As $|e^{i\theta}-w_i|\ge1-|w_i|\ge\frac1{2AN}$, we get $|1-\bar w_iz|\ge|1-\bar w_ie^{i\theta}|-c_0/N\ge\frac12|e^{i\theta}-w_i|$. The squared modulus of the $i$-th Blaschke factor is $1-\epsilon_i$ with
$$\epsilon_i=\frac{(1-u^2)(1-|w_i|^2)}{|1-\bar w_iz|^2}\le\frac{8c_0}N\,\frac{1-|w_i|^2}{|e^{i\theta}-w_i|^2},\qquad\sum_i\epsilon_i\le16Ac_0=\tfrac12 .$$
As $\prod(1-\epsilon_i)\ge1-\sum\epsilon_i$, $|B|^2\ge1/2$. Inside the disk the entries of $S$ are at most 1 in modulus by the maximum principle for $u^{T}Sv$ with unit vectors $u,v$. Outside use $S(z)=[S(1/\bar z)^*]^{-1}$, which holds on the circle and hence identically. The cofactor formula bounds the entries by $1/|B(1/\bar z)|\le\sqrt2$, and $|B(z)|=1/|B(1/\bar z)|\ge1$. This proves the first part, with some $c\le c_0$. In the variable $x$ the strip has fixed width, so Cauchy's estimates bound all derivatives of $S$ and $B$ on the circle. The functions $\lambda=-\frac i2\dot B/B$ and $|t|^2=t^2/B$ are analytic and bounded in a smaller strip. Finally $b=(|t|^2/T)^{1/2}$ with $|t|^2\ge T$ on the circle. $\square$

If $g\ge0$ on the real line and $|\ddot g|\le C$ then $\dot g^2\le2Cg$ (Taylor's formula at the point $x-\dot g(x)/C$). We use this for $g=b-1$ and $g=\lambda-a$:
$$\dot b^2\le C(b-1),\qquad\dot\lambda^2\le C(\lambda-a).\tag{1}$$

**Lemma 3 (chain, Zhang and Cui with the averaged delay).** Let $\bar a$ be the harmonic mean of $\lambda(p_j)$ over $j$. For a suitable choice of the sign of $t$,
$$k\ \ge\ \kappa(\bar a),\qquad\kappa(s)=\frac{2Ts}{T+s^2}.\tag{2}$$
Let $\delta=\frac1{37}-r$ and $\delta\to0$. Then
$$\frac1N\sum_j(\lambda(p_j)-a)\le C\delta,\quad\frac1N\sum_l(b(\theta_l)-1)\le C\delta,\quad\frac1N\sum_l(1-|t(m_l)|^2)\le C\delta,\quad|\mathrm{Im}\,t(0)|\le C\sqrt\delta.\tag{3}$$

*Proof.* Let $u=t(0)$. For $v\in\mathbb R$ consider the $2N$ points with $B=e^{iv}$, with weights $1/(2\tau)$, and let $F(v)$ be the sum of the weights. Changing variables on the $2N$ sheets, for every trigonometric polynomial $G$ and continuous $f$, $\langle fG(\arg B)\rangle=\frac1{2\pi}\int G(v)\sum_{B=e^{iv}}\frac f{2\tau}\,dv$. For $f=1$ and $l\ge1$, $\langle B^l\rangle=r^l$, so $F(v)=\sum_{l\in\mathbb Z}r^{|l|}e^{-ilv}=\frac{1-r^2}{|e^{iv}-r|^2}$, $F(0)=1/k$, $F(\pi)=k$. For $f=t$ and $l\ge1$ one has $\langle tB^l\rangle=ur^l$ and $\langle t\bar B^l\rangle=\langle\bar t\bar B^{l-1}\rangle=\bar ur^{l-1}$, and for $f=|t|^2=t^2\bar B$ one has $\langle|t|^2B^l\rangle=\langle t^2B^{l-1}\rangle=u^2r^{l-1}$. With $\Pi=\langle|t|^2\rangle$ the sums $\sum t/(2\tau)$ and $\sum|t|^2/(2\tau)$ over $B=e^{iv}$ are
$$\frac{u}{1-re^{-iv}}+\frac{\bar ue^{iv}}{1-re^{iv}},\qquad \Pi+2\,\mathrm{Re}\frac{u^2e^{-iv}}{1-re^{-iv}} .$$
The variable $e^{-iv/2}t$ is real. At $v=0$ and $v=\pi$ its means are $X_0=\frac{2\mathrm{Re}\,u}{1+r}$, $Y=\frac{2\mathrm{Im}\,u}{1-r}$, and the second moments are $W_0=k\Pi+\frac{2\mathrm{Re}(u^2)}{1+r}$, $W_\pi=\Pi/k-\frac{2\mathrm{Re}(u^2)}{1-r}$. Since $\mathrm{Re}(u^2)=(\mathrm{Re}\,u)^2-(\mathrm{Im}\,u)^2$ and $k=\frac{1-r}{1+r}$, this gives
$$W_0-X_0^2=k^2(W_\pi-Y^2),\tag{4}$$
because both sides equal $k\Pi+\frac{2[(\mathrm{Re}u)^2-(\mathrm{Im}u)^2]}{1+r}-\frac{4(\mathrm{Re}u)^2}{(1+r)^2}=k\Pi-\frac{2(1-r)(\mathrm{Re}u)^2+2(1+r)(\mathrm{Im}u)^2}{(1+r)^2}$.

At $v=0$ choose the sign of $t$ so that the set $\{p_j\}$ has probability $\frac{1+d}2$ with $d\ge0$. This probability is $k\sum_j\frac1{2N\lambda(p_j)}=\frac k{2\bar a}$, so $1+d=k/\bar a$. The values of $|t|$ are at least $\sqrt T$. Let $M_\pm\ge\sqrt T$ be the means of $|t|$ on the two groups and $V\ge0$ the variance within groups. By (4) and $W_\pi\le1$,
$$T(1-d^2)\le(1-d^2)\Bigl(\frac{M_++M_-}2\Bigr)^2+V=k^2(W_\pi-Y^2)\le k^2.\tag{5}$$
With $d=k/\bar a-1$ this reads $T(2k/\bar a-k^2/\bar a^2)\le k^2$, which is (2).

As $\bar a\ge a$, $d\le k/a-1$. At $k_*=\kappa(a)=18/19$, that is $r=1/37$, one has $T(1-(k_*/a-1)^2)=k_*^2$. Hence for $k=k_*+O(\delta)$ the number $k^2-T(1-(k/a-1)^2)$ is $O(\delta)$. The numbers $T(1-d^2)-T(1-(k/a-1)^2)\ge0$ and the two gaps in (5) add up to it, so each is $O(\delta)$. The derivative of $d^2$ at $d_*=1/19$ is positive and $d\ge0$, so $0\le k/a-k/\bar a=k/a-1-d=O(\delta)$. Then $\frac1N\sum_j(\frac1a-\frac1{\lambda(p_j)})=O(\delta)$, which is the first bound of (3). The first gap in (5) gives $M_\pm-\sqrt T=O(\delta)$. All conditional weights lie between $c/N$ and $C/N$, so the second bound follows. The last gap gives $1-W_\pi+Y^2=O(\delta)$, where both $1-W_\pi$ and $Y^2$ are nonnegative. This is the rest of (3). $\square$

**From here on, up to Section 6, $S=S_N$ is a sequence (possibly along a subsequence of orders) with $\delta_N\le C/N^2$.** Then (3) reads
$$\sum_j(\lambda(p_j)-a)\le\frac CN,\quad\sum_l(b(\theta_l)-1)\le\frac CN,\quad\sum_l|s_1(m_l)|^2\le\frac CN,\quad|\mathrm{Im}\,t(0)|\le\frac CN.\tag{6}$$
In particular $\lambda(p_j)-a$, $b(\theta_l)-1$ and, by (1), $\dot\lambda(p_j)$ and $\dot b(\theta_l)$ tend to 0 uniformly in the index.

## 2. The grid of the points $p_j$

**Lemma 4 (pole expansion).** Let $R$ be rational, analytic in $|z|<1$, with only simple poles $e^{i\alpha_l}$ on the circle, and purely imaginary at the other points of the circle. Then $R=i\,\mathrm{Im}R(0)+\sum_l\rho_lK_{e^{i\alpha_l}}$ with real $\rho_l=\lim_{\theta\to\alpha_l}\frac{(\theta-\alpha_l)R(e^{i\theta})}{2i}$.

*Proof.* By (0), $K_{e^{i\alpha}}(e^{i\theta})=\frac{2i}{\theta-\alpha}+O(\theta-\alpha)$. The number $\rho_l$ is real because $R$ is imaginary on the circle. The difference $R-\sum\rho_lK$ is analytic on the closed disk with real part zero on the circle, so it is an imaginary constant. Evaluate at 0, where $K=1$. $\square$

Apply this to
$$H=\frac{1+B+2t/\sqrt T}{1-B}.$$
On the circle write $t=\sqrt T\,b\,e^{i\phi}$, $B=e^{2i\phi}$. Then
$$H=i\,\frac{\cos\phi+b}{\sin\phi}.\tag{7}$$
Near $p_j$ measure $\phi$ from $p_j$, near $q_j$ write $\phi=\pi+\phi'$. The residues are, with (0), $w_{p_j}=\frac{1+b(p_j)}{2N\lambda(p_j)}$ and $w_{q_j}=\frac{1-b(q_j)}{2N\lambda(q_j)}$. So
$$H=i\eta+\sum_jw_{p_j}K_{e^{ip_j}}+\sum_jw_{q_j}K_{e^{iq_j}},\qquad\eta=\mathrm{Im}H(0)=\frac{2\,\mathrm{Im}\,t(0)}{\sqrt T(1-r)}=O(1/N).\tag{8}$$
By (6), $\sum_j|w_{p_j}-\frac1{aN}|\le C/N^2$ and $\sum_j|w_{q_j}|\le C/N^2$.

Let $R_j$ be the constant term of the Laurent expansion of $H/i$ at $p_j$ in $x$. With $\phi=\lambda x+\frac12\dot\lambda x^2+\dots$ and $b=b(p_j)+\dot bx+\dots$, (7) gives
$$R_j=\frac{\dot b}\lambda-\frac{(1+b)\dot\lambda}{2\lambda^2}\Big|_{p_j},\tag{9}$$
and (8) gives, with $\cot$ having zero constant term at its pole,
$$R_j=\eta+\sum_{l\ne j}w_{p_l}\cot\tfrac{p_j-p_l}2+\sum_lw_{q_l}\cot\tfrac{p_j-q_l}2.\tag{10}$$
By (1) and (6), $\sum_jR_j^2\le C/N$, and $R_j\to0$ uniformly.

Rotating the circle, $S(z)\mapsto S(e^{i\gamma}z)$, preserves everything. We number the $p_j$ increasingly with $p_{j+N}=p_j+2\pi$ and choose $\gamma$ such that
$$p_j=P_j+\frac{\varphi_j}N,\qquad P_j=\frac{2\pi j}N,\qquad\sum_{j=1}^N\varphi_j=0,\qquad\varphi_{j+N}=\varphi_j.$$
Let $|j-l|_N$ be the cyclic distance of indices.

**Lemma 5 (compactness).** $\sum_{j\ne l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\le C$ and $\frac1N\sum_j\varphi_j^2\le C$, sums over $1\le j,l\le N$. After passing to a subsequence, the step functions $\varphi_N(\theta)=\varphi_j$ on $[P_j,P_{j+1})$ converge in $L^2(0,2\pi)$ to a real function $\varphi$.

*Proof.* In (10) replace $w_{p_l}$ by $1/(aN)$ and drop the $q$ terms and $\eta$. As $|\cot\frac{p_j-\theta_l}2|\le CN$, this changes $R_j$ by at most $C/N$. So $\mathcal R_j=\frac1{aN}\sum_{l\ne j}\cot\frac{p_j-p_l}2$ satisfies $\sum_j\mathcal R_j^2\le C/N$. The same sum with $P$ in place of $p$ vanishes. Pairing $(j,l)$ with $(l,j)$,
$$\sum_j\mathcal R_j\varphi_j=\frac1{2aN}\sum_{j\ne l}\Bigl[\cot\tfrac{p_j-p_l}2-\cot\tfrac{P_j-P_l}2\Bigr](\varphi_j-\varphi_l)=-\frac1{2aN^2}\sum_{j\ne l}c_{jl}(\varphi_j-\varphi_l)^2,$$
where $c_{jl}$ is the mean of $\frac12\csc^2(\cdot/2)$ on the segment between $p_j-p_l$ and $P_j-P_l$. Take $j-l\in\{1,\dots,N-1\}$ modulo $N$. Both numbers lie in $(0,2\pi)$, and both have distance at most $C|j-l|_N/N$ to $\{0,2\pi\}$, because consecutive $p$'s differ by at most $2\pi/(aN)$. On the segment the distance to the nearer of the two ends $0,2\pi$ is then also at most $C|j-l|_N/N$ (the distance to the same end is a linear function), so $c_{jl}\ge cN^2/|j-l|_N^2$. Hence, with $\|\varphi\|^2=\frac1N\sum\varphi_j^2$,
$$\sum_{j\ne l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\le C\Bigl|\sum_j\mathcal R_j\varphi_j\Bigr|\le C\,N^{-1/2}\,N^{1/2}\|\varphi\|=C\|\varphi\| .$$
As $|j-l|_N\le N/2$ and $\sum\varphi_j=0$, $\|\varphi\|^2=\frac1{2N^2}\sum_{j,l}(\varphi_j-\varphi_l)^2\le\frac18\sum_{j\neq l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\le C\|\varphi\|$. So $\|\varphi\|\le C$ and both bounds follow.

Let $\hat\varphi(n)=\frac1N\sum_j\varphi_je^{-inP_j}$, $-N/2<n\le N/2$. By Parseval
$$\sum_{j\ne l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\ \ge\ N\sum_n|\hat\varphi(n)|^2\sum_{1\le s\le N/2}\frac{4\sin^2(\pi ns/N)}{s^2}\ \ge\ c\sum_n|n||\hat\varphi(n)|^2 ,$$
where for $n\ne0$ we kept only $s\le N/(2|n|)$ (at least one term), used $\sin(\pi|n|s/N)\ge2|n|s/N$, and $\lfloor N/(2|n|)\rfloor\ge N/(4|n|)$. Thus $\sum_{|n|>M}|\hat\varphi(n)|^2\le C/M$ for every $M$. Split $\varphi_j=\varphi_j^{\le M}+\varphi_j^{>M}$ by frequencies. The step function of $\varphi^{>M}$ has squared $L^2$ mean at most $C/M$. The step function of $\varphi^{\le M}$ is within $C_M/N$ of the trigonometric polynomial $\sum_{|n|\le M}\hat\varphi(n)e^{in\theta}$, whose coefficients are bounded. A diagonal argument gives a subsequence that is Cauchy in $L^2$. $\square$

From the terms $l=j+1$ we also get $\sum_j(\varphi_{j+1}-\varphi_j)^2\le C$. Choose $\varepsilon_N\to0$ and $M_N\to\infty$ so slowly that $M_N/(\varepsilon_N^2N)\to0$. Call $j$ *good* if $|\varphi_{l+1}-\varphi_l|\le\varepsilon_N$ for all $|l-j|\le M_N$. At most $C(2M_N+1)/\varepsilon_N^2=o(N)$ indices are not good.

## 3. Rigidity

This section is the main new point. It shows that the transmission cannot use a slope of $|t|$ at the points $p_j$ to compensate a slope of the delay.

**Lemma 6 (exact identity).** Let $S$ be any symmetric rational inner $2\times2$ matrix with $B=-\det S$ nonconstant and $B(0)=r\in[0,1)$. Let $2\tau$ be the phase speed of $B$, $\theta_l$ and $m_l$ the points with $B=1$ and $B=-1$, and $c_0^2=(1-T)/4$ with any real $T\le1$. Put $\varepsilon_l=\frac{s_1(m_l)}{4\tau(m_l)}$ and $e=\sum_l\varepsilon_lK_{e^{im_l}}$. Then

(i) $\frac{s_1}{1+B}=c+e$ for a constant $c$, and on the circle $\frac{1-|t|^2}{|1+B|^2}=|c|^2-2g+|e|^2$, where $g(\theta)=\sum_lg_l\cot\frac{\theta-m_l}2$, $g_l=\mathrm{Im}(\bar c\,\varepsilon_l)$.

(ii) $g(\theta_l)=\kappa_0+d_l$ with $\kappa_0=\frac{|c|^2-c_0^2}2$ and $d_l=\frac12\bigl[|e(\theta_l)|^2+\frac14(|t(\theta_l)|^2-T)\bigr]$.

(iii) With $B=e^{iv}$, $k=\frac{1-r}{1+r}$ and $C'=\frac1k\sum_lg_l$,
$$g(\theta)=\kappa_0-C'\tan\frac v2+\tan\frac v2\sum_l\frac{d_l}{2\tau(\theta_l)}\cot\frac{\theta-\theta_l}2,\qquad\kappa_0=-k\sum_l\frac{d_l}{2\tau(\theta_l)}.$$

*Proof.* (i) $U=s_1/(1+B)$ and $V=s_2/(1+B)$ are analytic in the open disk with at most simple poles at the $m_l$, since $\tau>0$ for a nonconstant Blaschke product. Near $m_l$, $1+B=-2i\tau(\theta-m_l)+\dots$, so $U=\frac{is_1(m_l)}{2\tau(\theta-m_l)}+\dots$ has the same principal part as $\varepsilon_lK_{e^{im_l}}$. By Lemma 1 (its proof of $s_2=-B\bar s_1$ and $t=B\bar t$ uses only that $S$ is symmetric and unitary), on the circle $V=\frac{-B\bar s_1}{1+B}=-\bar U$, and $s_2(m_l)=\bar s_1(m_l)$. Since $\bar K=-K$ on the circle, $V-\sum\bar\varepsilon_lK_{e^{im_l}}=-\overline{(U-\sum\varepsilon_lK_{e^{im_l}})}$. Both brackets are analytic on the closed disk, and one is minus the conjugate of the other on the circle, so both are constant. On the circle $\frac{1-|t|^2}{|1+B|^2}=|U|^2=|c|^2+2\mathrm{Re}(\bar ce)+|e|^2$ and by (0) $\mathrm{Re}(\bar ce)=\mathrm{Re}\,i\sum\bar c\varepsilon_l\cot\frac{\theta-m_l}2=-g$.

(ii) At $\theta_l$, $|1+B|^2=4$, so $\frac{1-|t|^2}4=|c|^2-2g+|e|^2$. Write $\frac{1-|t|^2}4=c_0^2-\frac{|t|^2-T}4$ and solve for $g$.

(iii) Let $G=\sum g_lK_{e^{im_l}}$, so $G=ig$ on the circle, and $M=G\,\frac{1+B}{1-B}$. The poles of $G$ are cancelled by $1+B$. On the circle $\frac{1+B}{1-B}=i\cot\frac v2$, so $M=-g\cot\frac v2$ is real. By Lemma 4, as $B(0)$ is real, $\frac{1+B}{1-B}=\sum_l\frac1{2\tau(\theta_l)}K_{e^{i\theta_l}}$. So $M$ has at $\theta_l$ the principal part of $\frac{i(\kappa_0+d_l)}{2\tau(\theta_l)}K_{e^{i\theta_l}}$. Lemma 4 for $iM$ gives a real constant $C''$ with
$$M=C''+i\kappa_0\frac{1+B}{1-B}+i\sum_l\frac{d_l}{2\tau(\theta_l)}K_{e^{i\theta_l}} .$$
Multiply by $\frac{1-B}{1+B}$, which is $-i\tan\frac v2$ on the circle, and divide by $i$. This is the formula for $g$ with $C''$ in place of $C'$. At $z=0$ the same product reads $\sum g_l=G(0)=kC''+i\kappa_0+ik\sum\frac{d_l}{2\tau(\theta_l)}$. Real and imaginary parts give $C''=C'$ and the value of $\kappa_0$. $\square$

**Lemma 7 (rigidity).** For the sequence $S_N$:

(i) $\sum_l(|e(\theta_l)|^2+|\dot e(\theta_l)|^2)\le C/N$, $\sup_{|z|=1}|(1+B)e|\le CN^{-1/2}$, and $|c|^2=\frac{1-T}4+O(N^{-2})$.

(ii) There are numbers $\beta_N$ with $|\beta_N|\le C$ such that for every smooth $2\pi$-periodic $f$
$$\frac1N\sum_jf(p_j)\,N\dot b(p_j)=\beta_N\langle f\rangle+o(1).$$

*Proof.* (i) By (6), $\sum|\varepsilon_l|^2\le CN^{-2}\sum|s_1(m_l)|^2\le CN^{-3}$. Let $\rho=e^{-c_1/N}$ with a constant $c_1\le c$ from Lemma 2. *Claim:* the mean square of $e$ on $|z|=\rho$ is at most $CN\sum|\varepsilon_l|^2\le CN^{-2}$. As $K_{e^{i\alpha}}(z)=1+2\sum_{n\ge1}z^ne^{-in\alpha}$, this mean square is at most $4\sum_{n\ge0}\rho^{2n}|\sum_l\varepsilon_le^{-inm_l}|^2$. By duality its square root is twice the supremum of $|\sum_l\varepsilon_l\,u(\rho e^{-im_l})|$ over $u(z)=\sum_{n\ge0}u_nz^n$ with $\sum|u_n|^2=1$. By the Cauchy inequality it suffices that $\sum_l|u(\rho e^{-im_l})|^2\le CN$. The disks of radius $c_2/N$ about the points $\rho e^{-im_l}$ are disjoint and lie in $1-2c_1/N\le|z|<1$ when $c_2$ is small and $N$ is large. By the mean value property the sum is at most $\frac{N^2}{\pi c_2^2}\int_{1-2c_1/N\le|z|<1}|u|^2dA\le\frac{N^2}{\pi c_2^2}\cdot2\pi\cdot\frac{2c_1}N$. This proves the claim.

Since $K_\xi(1/\bar z)=-\overline{K_\xi(z)}$, the function $e$ has the same bound on $|z|=1/\rho$ (apply the claim to $\bar\varepsilon_l$). The function $h=(1+B)e=s_1-c(1+B)$ is analytic for $\rho\le|z|\le1/\rho$, and $1+B$ is bounded there. So $h$ has mean square at most $CN^{-2}$ on both boundary circles, and by its Laurent series on every circle between them (use $s^{2n}\le\rho^{2n}+\rho^{-2n}$). The area integral of $|h|^2$ over the annulus is at most $CN^{-3}$. The mean value property on disks of radius $c_2/N$ gives $\sup_{|z|=1}|h|^2\le CN^2\cdot N^{-3}$, and on disjoint disks about the $e^{i\theta_l}$, with Cauchy's estimate for the derivative, $\sum_l(|h|^2+|\dot h|^2)(\theta_l)\le CN^{-1}$. As $1+B=2$ at $\theta_l$ and $\dot B$ is bounded, the same bound holds for $e,\dot e$.

By this and (6), $d_l\ge0$ and $\sum_ld_l\le C/N$. So $|\kappa_0|\le\frac C N\sum d_l\le CN^{-2}$, which is the statement on $|c|^2$ since $c_0^2=(1-T)/4$.

(ii) Near $p_j$, $|1+B|^2=4\cos^2(v/2)$ has zero derivative at $p_j$. Differentiating Lemma 6 (i) at $p_j$ gives $\frac{d}{dx}|t|^2=-4\frac d{dx}(-2g+|e|^2)$, that is
$$2Tb\dot b=8\dot g-4\tfrac{d}{dx}|e|^2\quad\text{at }p_j,\qquad\sum_j\Bigl|\tfrac d{dx}|e|^2(p_j)\Bigr|\le\frac CN .$$
Now differentiate Lemma 6 (iii) at $p_j$. There $\tan\frac v2=\lambda x+\frac12\dot\lambda x^2+O(x^3)$. The term $l=j$ is $\frac{d_j}{2N\lambda}\tan\frac v2\cot\frac x{2N}=\frac{d_j}{\lambda}(\lambda+\frac12\dot\lambda x+O(x^2))$. Hence
$$\frac{\dot g(p_j)}{\lambda(p_j)}=-C'+\sum_{\theta_l\ne p_j}\frac{d_l}{2\tau(\theta_l)}\cot\frac{p_j-\theta_l}2+\frac{d_j\dot\lambda(p_j)}{2\lambda(p_j)^2}.$$
Multiply by $f(p_j)$ and sum over $j$. The last term contributes at most $C\sum d_j\le C/N$. The points $p_j$ are separated by $c/N$, so $\sum_{p_j\ne\theta_l}|\cot\frac{p_j-\theta_l}2|\le CN\log N$, and the middle term contributes at most $\sum_l\frac{Cd_l}{N}\cdot CN\log N\le\frac{C\log N}N$. So
$$\sum_jf(p_j)\frac{\dot g(p_j)}{\lambda(p_j)}=-C'\sum_jf(p_j)+O\Bigl(\frac{\log N}N\Bigr),\qquad\sum_jf(p_j)\frac{2Tb\dot b}\lambda(p_j)=-8C'\sum_jf(p_j)+O\Bigl(\frac{\log N}N\Bigr).$$
Here $|C'|\le\frac{|c|}k\sum_l|\varepsilon_l|\le C(2N)^{1/2}(N^{-3})^{1/2}\le C/N$. By (1) and (6), $\sum_j(b-1)^2$, $\sum_j(\lambda-a)^2$ and $\sum_j\dot b^2$ (at $p_j$) are at most $C/N$. Replacing $b/\lambda$ by $1/a$ on the left therefore costs at most $C/N$. Finally $\frac1N\sum_jf(p_j)=\langle f\rangle+o(1)$ by Lemma 5. This is (ii) with $\beta_N=-4aNC'/T$. $\square$

## 4. The local shape and the slot coefficient

For $\alpha>0$ close to $a$ let $\phi_\alpha:\mathbb R\to\mathbb R$ be the continuous increasing function with $\phi_\alpha(0)=0$ and
$$2\cot\phi_\alpha(x)=\frac1\alpha\cot\frac x2-\frac\alpha T\tan\frac x2 .\tag{11}$$
The right side decreases from $+\infty$ to $-\infty$ on $(0,\pi)$ and on $(\pi,2\pi)$, so $\phi_\alpha$ maps $[0,\pi]$ to $[0,\pi]$ and $[\pi,2\pi]$ to $[\pi,2\pi]$, and $\phi_\alpha(x+2\pi)=\phi_\alpha(x)+2\pi$. Let
$$t^{\alpha}(z)=\sqrt T\,\frac{H_+-H_-}{H_++H_-+2},\quad B^\alpha=\frac{H_++H_--2}{H_++H_-+2},\quad H_+=\frac1\alpha\frac{1+z}{1-z},\quad H_-=\frac\alpha T\frac{1-z}{1+z}.\tag{12}$$

**Lemma 8 (the cell).** $t^\alpha$ and $B^\alpha$ are rational and analytic on the closed disk. For $z=e^{ix}$, $B^\alpha=e^{2i\phi_\alpha(x)}$, $t^\alpha=|t^\alpha|e^{i\phi_\alpha(x)}$ and $|t^\alpha|^2=1-(1-T)\cos^2\phi_\alpha\ge T$. The matrix with diagonal entries $s^\alpha=\frac i2\sqrt{1-T}(1+B^\alpha)$ and off-diagonal entries $t^\alpha$ is symmetric and inner, with $-\det=B^\alpha$ and $B^\alpha(0)=\frac{1-\kappa(\alpha)}{1+\kappa(\alpha)}$. With $k=\kappa(\alpha)$, $d=\frac{T-\alpha^2}{T+\alpha^2}$ and $X=\cos x$,
$$\phi_\alpha'(x)=\frac{k(1+dX)}{(X+d)^2+k^2(1-X^2)} .\tag{13}$$
For $\alpha=a$: $\phi_a'=\frac{342+18X}{325+38X+37X^2}$, $a\le\phi_a'<A$, with $\phi_a'=a$ only at $X=1$, $\phi_a'''(0)=\frac{207}{1000}$, and $\frac d{dz}t^a(0)=\sqrt T\,t_*$.

*Proof.* In the disk $H_\pm$ have positive real part, so $H_++H_-+2\ne0$. Multiplying numerator and denominator by $1-z^2$ gives the denominator $\frac{(1+z)^2}\alpha+\frac{\alpha(1-z)^2}T+2(1-z^2)$. It is not zero on the circle, since $H_++H_-$ is imaginary for $z\ne\pm1$, and at $z=\pm1$ the values are $4/\alpha$ and $4\alpha/T$. On the circle $H_\pm=iX_\pm$, $X_+=\frac1\alpha\cot\frac x2$, $X_-=-\frac\alpha T\tan\frac x2$. So $X_++X_-=2\cot\phi_\alpha$ and $X_+X_-=-1/T$, and $(X_+-X_-)^2=4\cot^2\phi_\alpha+\frac4T=\frac{4b^2}{\sin^2\phi_\alpha}$ with $Tb^2=T\cos^2\phi_\alpha+\sin^2\phi_\alpha=1-(1-T)\cos^2\phi_\alpha$. As $X_+-X_-$ has the sign of $\sin x$, which is the sign of $\sin\phi_\alpha$, $X_+-X_-=\frac{2b}{\sin\phi_\alpha}$ with $b>0$. Then $B^\alpha=\frac{2i\cot\phi_\alpha-2}{2i\cot\phi_\alpha+2}=e^{2i\phi_\alpha}$ and $t^\alpha=\sqrt T\frac{ib}{i\cos\phi_\alpha+\sin\phi_\alpha}=\sqrt T\,b\,e^{i\phi_\alpha}$. Further $|s^\alpha|^2=(1-T)\cos^2\phi_\alpha$ and $s^\alpha=i\sqrt{1-T}\cos\phi_\alpha\,e^{i\phi_\alpha}$, so $|s|^2+|t|^2=1$, $s\bar t+t\bar s=0$ and $s^2-t^2=-B^\alpha$. At $z=0$, $H_++H_-=\frac1\alpha+\frac\alpha T=2/\kappa(\alpha)$.

We have $\frac1\alpha=\frac{1+d}k$ and $\frac\alpha T=\frac{1-d}k$. So $\cot\phi_\alpha=\frac{(1+d)(1+X)-(1-d)(1-X)}{2k\sin x}=\frac{X+d}{k\sin x}$, and minus the derivative of the right side of (11) is $\frac{1+d}{k(1-X)}+\frac{1-d}{k(1+X)}=\frac{2(1+dX)}{k(1-X^2)}$. Dividing half of it by $1+\cot^2\phi_\alpha$ gives (13). For $\alpha=a$, $k=\frac{18}{19}$ and $d=\frac1{19}$ and (13) reduces to the stated fraction. The inequality $\phi_a'\ge a$ is $(1-X)(\frac{99}2+\frac{333}{10}X)\ge0$. The inequality $\phi_a'<A$ is $\frac{407}{10}X^2+\frac{119}5X+\frac{31}2>0$, whose discriminant is negative. For the third derivative insert $\phi=ax+a_3x^3+\dots$ in (11). The coefficient of $x$ on the left is $-\frac{2a_3}{a^2}-\frac{2a}3$ and on the right $-\frac1{6a}-\frac a{2T}$. So $a_3=\frac a{12}+\frac{a^3}{4T}-\frac{a^3}3=0.0345$ and $\phi_a'''(0)=6a_3$. Finally, as $T=a$, $t^a=\sqrt T\,\frac{(1-a)+2(1+a)z+\dots}{(1+3a)+2(1-a)z+\dots}$ and the derivative at 0 is $\sqrt T\,\frac{2(1+a)(1+3a)-2(1-a)^2}{(1+3a)^2}=\sqrt T\,\frac{1404}{1369}$. $\square$

**Lemma 9.** (i) Uniformly over good $j$: $t(e^{i(p_j+x/N)})\to t^a(e^{ix})$ uniformly for $x$ in compact sets, and $\ddot\lambda(p_j)\to\frac{207}{1000}$.
(ii) $|t_N|\to\sqrt T\,t_*\,|\langle e^{i\varphi}\rangle|$ along the subsequence of Lemma 5.

*Proof.* (i) If this fails, there is a sequence of good $j=j_N$ along which one of the two limits fails. By Lemma 2 the functions $B,t,s_1$ of $x=N(\theta-p_j)$ are normal families in a strip $|\mathrm{Im}\,x|<c$. Pass to a subsequence with locally uniform limits $B_\infty,t_\infty$, and $c\to c_\infty$. By Lemma 7 (i), $s_1=c(1+B)+(1+B)e$ converges to $c_\infty(1+B_\infty)$ on the real line, with $|c_\infty|^2=\frac{1-T}4$. On the real line $B_\infty=e^{2i\phi}$ with a continuous $\phi$, $\phi(0)=0$, $\phi'\ge a$, and $t_\infty=|t_\infty|e^{i\phi}$, because $t>0$ at $p_j$. Therefore $|t_\infty|^2=1-|s_{1,\infty}|^2=1-(1-T)\cos^2\phi$.

Next consider (8). For real $x$ away from the limit points of the scaled poles, $\frac{d}{dx}(H/i)=-\frac1{2N}\sum_lw_l\csc^2\frac{\theta-\theta_l}2$. The $q$ terms contribute at most $\frac CN\cdot\frac C{N^2}\cdot N^2\to0$. In the $p$ terms, replacing $w_{p_l}$ by $\frac1{aN}$ costs the same. The terms with $|l-j|>M$ contribute at most $C\sum_{i>M}i^{-2}$. For $|l-j|\le M$, goodness gives $N(p_l-p_j)\to2\pi(l-j)$, and the term tends to $-\frac1a\frac2{(x-2\pi(l-j))^2}$. Letting $N\to\infty$ and then $M\to\infty$, the limit is $-\frac1{2a}\csc^2\frac x2$. So the limit $H_\infty/i$ of $H/i$, which exists as a meromorphic function because $B_\infty\not\equiv1$, equals $\frac1a\cot\frac x2+c'$. The constant $c'$ is the limit of the constant terms $R_j$ at $p_j$ (take the Laurent coefficient by an integral over a small circle, which contains no other pole since poles are separated). As $R_j\to0$ uniformly, $c'=0$. With (7),
$$\frac{\cos\phi+b}{\sin\phi}=\frac1a\cot\frac x2,\qquad Tb^2=1-(1-T)\cos^2\phi,\ b>0.\tag{14}$$
Let $c=\cot\phi$. Then $\frac{b^2}{\sin^2\phi}=c^2+\frac1T$, and the left side of (14) is $\ell=c+\mathrm{sgn}(\sin\phi)\sqrt{c^2+1/T}$. So $\ell-\frac1{T\ell}=2c$ whenever $\sin\phi\ne0$, and (14) implies (11) with $\alpha=a$. For small $x>0$ the continuous solution with $\phi(0)=0$, $\phi$ increasing, is $\phi_a$. By (14), for $0<x<2\pi$, $\sin\phi=0$ is possible only with $\phi=\pi$, and then $\cot\frac x2=0$, so $x=\pi$. It cannot be $2\pi$, since the left side of (14) is unbounded there. Continuity and monotonicity give $\phi=\phi_a$ on $[0,2\pi]$, and then everywhere since both sides are real analytic. So the limits do not depend on the subsequence, $t_\infty(x)=t^a(e^{ix})$, and $\lambda=\dot\phi$ converges with all derivatives, so $\ddot\lambda(p_j)\to\phi_a'''(0)$. This contradicts the choice of the sequence.

(ii) Split the circle at the $p_j$:
$$t_N=\frac1{2\pi N}\sum_{j=1}^Ne^{-iNp_j}\int_0^{N(p_{j+1}-p_j)}t(e^{i(p_j+x/N)})e^{-ix}dx .$$
Here $e^{-iNp_j}=e^{-i\varphi_j}$. The integrals are bounded, and for good $j$ they converge uniformly to $\int_0^{2\pi}t^a(e^{ix})e^{-ix}dx=2\pi\sqrt T\,t_*$ by (i) and Lemma 8. Since $o(N)$ indices are not good, $t_N=\sqrt T\,t_*\frac1N\sum_je^{-i\varphi_j}+o(1)$, and the mean converges to $\langle e^{-i\varphi}\rangle$ by Lemma 5. $\square$

## 5. The drift law and the lower bound

**Lemma 10 (drift law).** Pass to a subsequence with $N\eta\to\hat\eta$ and $\beta_N\to\beta$. There is a real constant $\beta'$ such that for every smooth periodic $f$
$$\frac1N\sum_jf(P_j)\,N\dot\lambda(p_j)\ \longrightarrow\ \beta'\langle f\rangle+a\,\langle\varphi\,|D|f\rangle .$$

*Proof.* Multiply (10) by $w_{p_j}f(p_j)$ and sum. The $q$ terms give at most $\sum_l|w_{q_l}|\sum_j\frac CN|\cot\frac{p_j-q_l}2|\le\frac C{N^2}\log N$. In the $p$ terms pair $(j,l)$ with $(l,j)$:
$$\sum_jw_{p_j}f(p_j)R_j=\eta\sum_jw_{p_j}f(p_j)+\frac12\sum_{j\ne l}w_{p_j}w_{p_l}\,\Gamma(p_j,p_l)+O\Bigl(\frac{\log N}{N^2}\Bigr),\quad\Gamma(x,y)=(f(x)-f(y))\cot\frac{x-y}2 .$$
$\Gamma$ is smooth and symmetric, with $\Gamma(x,x)=2f'(x)$. Since $\sum|w_{p_j}-\frac1{aN}|\le C/N^2$ we may replace the weights by $\frac1{aN}$ with error $O(N^{-2})$, on both sides. We may add the diagonal terms, since $\frac1{N^2}\sum_j2f'(p_j)=\frac2{N^2}\sum_jf'(P_j)+O(N^{-2})=O(N^{-2})$. By Taylor's formula and $\frac1N\sum\varphi_j^2\le C$,
$$\frac1{N^2}\sum_{j,l}\Gamma(p_j,p_l)=\frac1{N^2}\sum_{j,l}\Gamma(P_j,P_l)+\frac2N\cdot\frac1N\sum_j\varphi_j\,\frac1N\sum_l\partial_1\Gamma(P_j,P_l)+O(N^{-2}).$$
The first double sum on the right converges to $\iint\Gamma=0$ (oddness of the cotangent) faster than any power of $N$. With $\gamma(x)=\frac1{2\pi}\int\Gamma(x,y)dy$ one has $\frac1N\sum_l\partial_1\Gamma(P_j,P_l)=\gamma'(P_j)+O(N^{-1})$. For $f=e^{inx}$ with $n\ne0$, $\gamma(x)=e^{inx}\frac1{2\pi}\int(1-e^{-inu})\cot\frac u2du=i\,\mathrm{sgn}(n)e^{inx}$, because $\frac1{2\pi}\int\sin(nu)\cot\frac u2du=1$ for $n\ge1$. So $\gamma'=-|D|f$. Multiplying by $aN$ and using Lemma 5,
$$\frac1N\sum_jf(p_j)NR_j\to\hat\eta\langle f\rangle-\frac1a\langle\varphi\,|D|f\rangle .$$
By (9), $\dot\lambda=\frac{2\lambda^2}{1+b}\bigl(\frac{\dot b}\lambda-R_j\bigr)$ at $p_j$. As $\sum(\dot b^2+R_j^2)\le C/N$ and $\sum((\lambda-a)^2+(b-1)^2)\le C/N$, replacing $\lambda$ by $a$ and $b$ by 1 in the coefficients changes $\sum_jf(p_j)\dot\lambda(p_j)$ by at most $C/N$. With Lemma 7 (ii) the limit of $\frac1N\sum f(p_j)N\dot\lambda(p_j)$ is $a\beta\langle f\rangle-a^2\hat\eta\langle f\rangle+a\langle\varphi|D|f\rangle$. Replacing $f(p_j)$ by $f(P_j)$ costs $\frac CN\sum_j\frac{|\varphi_j|}N|N\dot\lambda(p_j)|\le C/N$, since $\frac1N\sum(N\dot\lambda(p_j))^2\le C$ by (1) and (6). $\square$

**Proposition 11 (lower bound).** If $S_N$ is admissible with $|t_N|^2\le P$ along a sequence of orders $N\to\infty$, then $\liminf N^2(\frac1{37}-|\det S_N(0)|)\ge\frac{1800}{31487}\,\mathcal E(\mu)$.

*Proof.* Pass to a subsequence that realises the liminf. If it is infinite there is nothing to prove. By Lemma 3 and $\bar a\ge a$ we have $\delta_N\ge0$, so we may assume $0\le\delta_N\le C/N^2$, and all lemmas apply after passing to further subsequences. By Lemma 9 (ii), $|\langle e^{i\varphi}\rangle|\le\sqrt P/(\sqrt T\,t_*)=\mu$.

Let $\Lambda_N$ be the step function equal to $N\dot\lambda(p_j)$ on $[P_j,P_{j+1})$ if $j$ is good, and 0 otherwise. It is bounded in $L^2$. Pass to a weak limit $\Lambda$. The indices that are not good are $o(N)$ in number, so by the Cauchy inequality they contribute $o(1)$ to the averages in Lemma 10. Hence $\langle\Lambda f\rangle=\beta'\langle f\rangle+a\langle\varphi|D|f\rangle$ for all smooth $f$. So $a|D|\varphi=\Lambda-\beta'\in L^2$. This means $\varphi\in H^1$, and since $|D|\varphi$ has mean zero,
$$\liminf_N\langle\Lambda_N^2\rangle\ge\langle\Lambda^2\rangle=\beta'^2+a^2\langle(|D|\varphi)^2\rangle\ge a^2\langle\varphi'^2\rangle .$$

Let $j$ be good. For all real $y$, $a\le\lambda(p_j+y/N)\le\lambda(p_j)+\dot\lambda(p_j)y+\frac12\ddot\lambda(p_j)y^2+C|y|^3$. Take $y=-\dot\lambda(p_j)/\ddot\lambda(p_j)$. By Lemma 9 $\ddot\lambda(p_j)=0.207+o(1)$, and $\dot\lambda(p_j)\to0$, both uniformly. So $\lambda(p_j)-a\ge\frac{1-o(1)}{2\cdot0.207}\dot\lambda(p_j)^2$. Since $\lambda(p_j)\ge a$ for all $j$,
$$\liminf_NN^2\cdot\frac1N\sum_j(\lambda(p_j)-a)\ge\frac{1}{0.414}\liminf_N\langle\Lambda_N^2\rangle\ge\frac{0.81}{0.414}\langle\varphi'^2\rangle=\frac{45}{23}\langle\varphi'^2\rangle .$$
From $\frac1a-\frac1{\bar a}=\frac1N\sum_j\frac{\lambda(p_j)-a}{a\lambda(p_j)}$ and $\lambda(p_j)\to a$ uniformly, $\bar a-a=(1+o(1))\frac1N\sum_j(\lambda(p_j)-a)$. By (2), $r\le\frac{1-\kappa(\bar a)}{1+\kappa(\bar a)}$. The derivative of $s\mapsto\frac{1-\kappa(s)}{1+\kappa(s)}$ at $a$ is $-\frac{2\kappa'(a)}{(1+\kappa(a))^2}=-\frac{722}{1369}\cdot\frac{20}{361}=-\frac{40}{1369}$, where $\kappa'(a)=\frac{2T(T-a^2)}{(T+a^2)^2}=\frac{20}{361}$. So $\delta_N\ge(\frac{40}{1369}-o(1))(\bar a-a)$ and
$$\liminf N^2\delta_N\ge\frac{40}{1369}\cdot\frac{45}{23}\langle\varphi'^2\rangle=\frac{1800}{31487}\langle\varphi'^2\rangle\ge\frac{1800}{31487}\,\mathcal E(\mu).\qquad\square$$

## 6. The variational problem

**Lemma 12.** For $0<\mu<1$ the minimum $\mathcal E(\mu)$ is attained, it is given by the formula of Theorem 1, and it is continuous and strictly decreasing in $\mu$. A minimiser is $\varphi(x)=2\arcsin(\sqrt m\,\mathrm{sn}(\tfrac{2K}\pi x\,|\,m))$, which is real analytic and $2\pi$-periodic.

*Proof.* *Existence.* Take a minimising sequence and add multiples of $2\pi$ so that the means lie in $[0,2\pi)$. It is bounded in $H^1$, so a subsequence converges weakly in $H^1$ and uniformly. The constraint passes to the limit and the energy is weakly lower semicontinuous.

*Equation.* Let $\varphi$ be a minimiser. If $|\langle e^{i\varphi}\rangle|<\mu$, then $\varphi$ is a free local minimiser, $\varphi''=0$, $\varphi$ is constant and $|\langle e^{i\varphi}\rangle|=1$, a contradiction. So $|\langle e^{i\varphi}\rangle|=\mu$, and adding a constant we get $\langle e^{i\varphi}\rangle=\mu$. The derivative of $|\langle e^{i\varphi}\rangle|^2$ in direction $\psi$ is $-2\mu\langle\sin\varphi\,\psi\rangle$. It is not the zero functional, since otherwise $\sin\varphi=0$ and the continuous $\varphi$ would be constant. So a Lagrange multiplier exists, $\varphi''=\nu\sin\varphi$ with real $\nu$, and $\varphi$ is smooth. $\nu\ne0$ because $\varphi$ is periodic and not constant. If $\nu>0$ replace $\varphi$ by $\varphi+\pi$. In all cases $\varphi''=-\omega^2\sin\varphi$ with $\omega>0$ and $|\langle\cos\varphi\rangle|=\mu$, $\langle\sin\varphi\rangle=0$.

*Solutions.* The quantity $\frac12\varphi'^2-\omega^2\cos\varphi$ is constant. A real periodic nonconstant solution (periodic as a real function, not only modulo $2\pi$) must have a zero of $\varphi'$, and is not an equilibrium or a separatrix. So it oscillates about a point of $2\pi\mathbb Z$, which we take to be 0, and up to a shift of $x$ it is $\varphi=2\arcsin(\sqrt m\,\mathrm{sn}(\omega x|m))$ with $0<m<1$, of minimal period $4K/\omega$. So $\omega=\frac{2nK}\pi$ with an integer $n\ge1$. With $\langle\mathrm{sn}^2\rangle=\frac{K-E}{mK}$,
$$\langle\cos\varphi\rangle=1-2m\langle\mathrm{sn}^2\rangle=\frac{2E}K-1,\qquad\langle\varphi'^2\rangle=4m\omega^2\langle\mathrm{cn}^2\rangle=\frac{16n^2}{\pi^2}K(E-(1-m)K).$$

*Comparison.* From $\frac{dE}{dm}=\frac{E-K}{2m}$ and $\frac{dK}{dm}=\frac{E-(1-m)K}{2m(1-m)}$,
$$\frac d{dm}\frac EK=-\frac{(E-(1-m)K)^2+m(1-m)K^2}{2m(1-m)K^2}<0,\qquad\frac d{dm}(E-(1-m)K)=\frac K2>0 .$$
$K$ increases, and $E-(1-m)K$ is positive since it vanishes at $m=0$. So the energy increases strictly with $m$ and $n$, while $\frac{2E}K-1$ decreases strictly from 1 to $-1$. The condition $\frac{2E}K-1=\pm\mu$ has one solution for each sign, and the one for $+\mu$ is smaller. The least energy is $n=1$ with $\frac{2E}K-1=\mu$. The solution $m$ depends continuously on $\mu$ and decreases strictly, so $\mathcal E$ is continuous and strictly decreasing. $\square$

The equation $\frac{2E}K-1=\mu$ and the wavelike critical curves are classical for pinned elastica (see Yoshizawa in `sources.md`). There the global minimiser is half a period. It is excluded here because $\varphi$ must be periodic. We claim no novelty for this section.

## 7. The upper bound

**Proposition 13.** $\limsup N^2\Delta_N(P)\le\frac{1800}{31487}\,\mathcal E(\mu)$.

*Proof.* Fix $0<\mu'<\mu$ and $\sigma>0$. Let $\varphi$ be the minimiser of Lemma 12 for $\mu'$ and $h=|D|\varphi$. Both are smooth. Put, for $j=1,\dots,N$,
$$p_j=P_j+\frac{\varphi(P_j)}N,\quad\epsilon_j=\frac{45}{23}h(P_j)^2+\sigma,\quad a_j=a+\frac{\epsilon_j}{N^2},\quad\bar a=\Bigl(\frac1N\sum_j\frac1{a_j}\Bigr)^{-1},\quad w_j=\frac{\bar a}{Na_j}.$$
For large $N$ the $p_j$ are distinct. Let $F=\sum_jw_jK_{e^{ip_j}}$ and $Z=\frac{F-1}{F+1}$. $F$ has positive real part in the disk and is imaginary on the circle away from the poles, so $Z$ is a rational inner function, analytic on the closed disk. As $\sum w_j=1$, $F(0)=1$ and $Z(0)=0$. The degree of $Z$ is $N$, and $Z=1$ exactly at the $e^{ip_j}$. Write $Z=e^{i\psi}$, so $F/i=\cot\frac\psi2$. Comparing residues at $p_j$, $\frac{d\psi}{d\theta}=\frac1{w_j}$, that is $\dot\psi(p_j)=\frac1{Nw_j}=\frac{a_j}{\bar a}$.

Take the network $S_N(z)=S^{\bar a}(Z(z))$ with the cell of Lemma 8 at $\alpha=\bar a$. It is symmetric, rational, inner, with $|t|^2\ge T$ on the circle, and $\arg t=\phi_{\bar a}(\psi)$ increases by $2\pi N$, so the winding number is $N$. Its determinant at 0 has modulus $r_N=\frac{1-\kappa(\bar a)}{1+\kappa(\bar a)}$. The normalised delay is $\lambda=\phi_{\bar a}'(\psi)\dot\psi$.

*Step 1: local convergence.* We claim that $Z(e^{i(p_j+x/N)})\to e^{ix}$ uniformly in $j$ and in complex $|x|\le7$ with $|\mathrm{Im}\,x|\le1$. Let first $x$ have distance at least $\frac12$ from $2\pi\mathbb Z$. We compare $F/i=\sum_lw_l\cot\frac{p_j+x/N-p_l}2$ with $\frac1N\sum_l\cot\frac{x/N-P_{l-j}}2=\cot\frac x2$. The weights differ from $\frac1N$ by $O(N^{-3})$ and the cotangents are $O(N)$, so replacing the weights costs $O(N^{-1})$. The arguments differ by $\frac{\varphi(P_j)-\varphi(P_l)}{2N}=O(\frac{|j-l|_N}{N^2})$, and the derivative of the cotangent between them is $O(\frac{N^2}{(1+|j-l|_N)^2})$. So replacing the nodes costs $\frac CN\sum_l\frac1{1+|j-l|_N}=O(\frac{\log N}N)$. Hence $F\to i\cot\frac x2=\frac{1+e^{ix}}{1-e^{ix}}$, $F+1\to\frac2{1-e^{ix}}$, which is bounded away from 0, and $Z\to e^{ix}$ there. On a circle $|x-2\pi i'|=\frac12$, $i'$ an integer, $F+1$ is close to $\frac2{1-e^{ix}}$, which has winding number $-1$. Inside, $F+1$ has exactly one pole for large $N$, so it has no zero, and $Z=1-\frac2{F+1}$ is analytic there. The maximum principle extends the convergence to the disk. By Cauchy's estimates $\psi(p_j+x/N)\to x$ with all derivatives, uniformly for real $|x|\le6$ and all $j$. As $\bar a\to a$, $\lambda(p_j+x/N)\to\phi_a'(x)$ with all derivatives, uniformly.

*Step 2: slope at the contacts.* Let $\rho_j$ be the constant term of $F/i$ at $p_j$ in $x$. From $\cot\frac\psi2$ with $\psi=\dot\psi x+\frac12\ddot\psi x^2+\dots$ we get $\rho_j=-\ddot\psi(p_j)/\dot\psi(p_j)^2$. On the other hand $\rho_j=\sum_{l\ne j}w_l\cot\frac{p_j-p_l}2=\frac1N\sum_{l\ne j}\cot\frac{p_j-p_l}2+O(\frac{\log N}{N^2})$. Expand at $P_j-P_l$. The zeroth order terms cancel in pairs. The second order terms are at most $\frac CN\sum_l\frac{N^3}{|j-l|_N^3}\cdot\frac{|j-l|_N^2}{N^4}=O(\frac{\log N}{N^2})$. The first order terms are $-\frac1N\cdot\frac1N\sum_{l\ne j}(\varphi(P_j)-\varphi(P_l))\frac12\csc^2\frac{P_j-P_l}2$. Pairing $l=j+i$ with $l=j-i$, the summand becomes the smooth function $\frac12[2\varphi(P_j)-\varphi(P_j+u)-\varphi(P_j-u)]\frac12\csc^2\frac u2$ of $u=P_i$. So the average converges uniformly in $j$ to $\frac1{2\pi}\int\frac12[2\varphi(P_j)-\varphi(P_j+u)-\varphi(P_j-u)]\frac12\csc^2\frac u2\,du=|D|\varphi(P_j)$. The last equality holds for $e^{inx}$ since $\frac1{2\pi}\int\frac{1-\cos nu}{2\sin^2(u/2)}du=|n|$ (Fejér kernel). Hence $\rho_j=-\frac{h(P_j)+o(1)}N$ and $N\ddot\psi(p_j)=h(P_j)+o(1)$, uniformly in $j$. By (11) $\phi_{\bar a}$ is odd, so $\phi_{\bar a}''(0)=0$, and by (13) $\phi_{\bar a}'(0)=\frac k{1+d}=\bar a$. Therefore
$$\lambda(p_j)=a_j,\qquad N\dot\lambda(p_j)=\bar aN\ddot\psi(p_j)=a\,h(P_j)+o(1).$$

*Step 3: the delay constraints.* As $\phi_a'<A$ on the circle, step 1 gives $\lambda<A$ for large $N$ (every point of the circle is $p_j+x/N$ with some $j$ and $|x|\le6$). For the lower bound fix $0<\epsilon<1$. For $\epsilon\le|x|\le\frac{3\pi}2$ we have $\phi_a'(x)>a$ by Lemma 8, so $\lambda>a$ for large $N$. Every point of the circle is within $\frac{3\pi}2\cdot\frac1N$ of some $p_j$ for large $N$, since consecutive $p_j$ have distance $\frac{2\pi+o(1)}N$. Let $|x|\le\epsilon$. With $q_\epsilon=\min_{|x|\le\epsilon}\phi_a'''(x)-\epsilon$, step 1 gives $\ddot\lambda\ge q_\epsilon$ for large $N$, and $q_\epsilon\to0.207$ as $\epsilon\to0$. So
$$\lambda(p_j+x/N)\ge a_j+\dot\lambda(p_j)x+\tfrac12q_\epsilon x^2\ge a+\frac1{N^2}\Bigl[\sigma+\frac{45}{23}h(P_j)^2-\frac{(a\,h(P_j)+o(1))^2}{2q_\epsilon}\Bigr].$$
As $\frac{a^2}{2\cdot0.207}=\frac{45}{23}$ and $h$ is bounded, the bracket is positive when $\epsilon$ is small enough (depending on $\sigma$ and $\sup|h|$) and $N$ is large. So $S_N$ is admissible.

*Step 4: slot and cost.* As in Lemma 9 (ii), with step 1 in place of Lemma 9 (i), $|t_N|\to\sqrt T\,t_*|\langle e^{i\varphi}\rangle|=\sqrt T\,t_*\mu'<\sqrt P$. So $|t_N|^2\le P$ for large $N$. In particular the set in the definition of $\Delta_N(P)$ is not empty for large $N$. Finally $N^2(\bar a-a)\to\frac{45}{23}\langle h^2\rangle+\sigma$ and, as at the end of Proposition 11,
$$N^2\Delta_N(P)\le N^2\Bigl(\frac1{37}-r_N\Bigr)\to\frac{40}{1369}\Bigl(\frac{45}{23}\langle\varphi'^2\rangle+\sigma\Bigr)=\frac{1800}{31487}\mathcal E(\mu')+\frac{40\sigma}{1369} .$$
Let $\sigma\to0$ and $\mu'\to\mu$, using the continuity of $\mathcal E$. $\square$

## 8. End of the proof

For large $N$ choose admissible $S_N$ with $|t_N|^2\le P$ and $|\det S_N(0)|\ge\sup-N^{-3}$. Proposition 11 gives $\liminf N^2\Delta_N(P)\ge\frac{1800}{31487}\mathcal E(\mu)$. Proposition 13 gives the matching upper bound. With Lemma 12 this proves Theorem 1. The digits in the corollary come from an exact rational enclosure (claim 1 of `verify.py`). In it the factors $\pi$ cancel: with $\hat K=2K/\pi=\sum c_n^2m^n$ and $\hat E=2E/\pi=1-\sum_{n\ge1}\frac{c_n^2m^n}{2n-1}$, $c_n=\binom{2n}n4^{-n}\le1$, one has $\frac{2E}K-1=\frac{2\hat E}{\hat K}-1$ and $\mathcal E=4\hat K(\hat E-(1-m)\hat K)$. The tail after the terms $n<M$ is at most $\frac{m^M}{1-m}$ in both series. The monotonicity in $m$ (Lemma 12) turns an enclosure of $m$ into one of $\mathcal E$. $\blacksquare$

## 9. Finite networks (claim 5)

A certificate is a list of integers $Q_0,\dots,Q_{N-1}$ and a rational $\bar a$. Put $Q(z)=\sum Q_iz^i$ and $Z(z)=z^NQ(1/z)/Q(z)$. If $Q_0>\sum_{i\ge1}|Q_i|$, then $Q$ has no zero in the closed disk, so $Z$ is inner of degree $N$ with $Z(0)=0$ (the degree of $Q$ is below $N$). The network is $S^{\bar a}(Z)$. Then $|t|^2\ge T$, the winding number is $N$ and $|\det S(0)|=\frac{1-\kappa(\bar a)}{1+\kappa(\bar a)}$ by Lemma 8. On the circle let $H=|Q|^2$, $G=\mathrm{Re}(z^{-N}Q^2)=\mathrm{Re}(Z)\,|Q|^2$ and $\mathcal L=NH-2\mathrm{Re}(zQ'\bar Q)$, which is $|Q|^2$ times the phase speed of $Z$. By (13)
$$\tau=\frac{k\,\mathcal L\,(H+dG)}{(G+dH)^2+k^2(H^2-G^2)} .$$
The denominator is positive. So the two delay bounds say that two polynomials in $\cos\theta$ with rational coefficients are positive on $[-1,1]$. The program proves this with Bernstein coefficients and bisection in integers. Coefficients are only rounded down, which is the safe direction since Bernstein basis functions are nonnegative. The coefficient $t_N$ is computed by exact integer recursion. In the variable $Z$ the program uses $t^{\alpha}(z)=\sqrt T\,(1+R)\frac{z+d(1+z^2)/2}{1+(1+R)dz+Rz^2}$ with $R=\frac{1-k}{1+k}$. This is (12) after multiplication of numerator and denominator by $\frac{k(1-z^2)}{2(1+k)}$, with $\frac1\alpha=\frac{1+d}k$ and $\frac\alpha T=\frac{1-d}k$.
E
grep -n ';' proof.md | head; cp ../scripts/slp_ref.py src/ansatz_free_search.py; sed -n 1,20p src/ansatz_free_search.py; grep -n "#" src/ansatz_free_search.py | cut -c1-160; cat ../runs/slpr_{32,48}.log | grep ratio
````

### TOOL RESULT  2026-12-29T21:52:26

````
# ansatz-free trust-region SLP; violations measured on a fine grid (800 points per slot spacing) and refined at every dip
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.special import ellipk, ellipj
T=a=.9; L=0.033621045635933905; m0=0.26318897653795653
N=int(sys.argv[1]); mode=sys.argv[2]; seed=int(sys.argv[3]); tmax=float(sys.argv[4]); n=2*N
rng=np.random.default_rng(seed); G=32*N; tu=2*np.pi*(np.arange(G)+.5)/G; Eu=np.exp(-1j*N*tu)
def ev(x,th):
    nd,wp,wm,eta=x[:n]/N,x[n:2*n]/N,x[2*n:3*n]/N,x[-1]/N
    y=(th[:,None]-nd[None])/2; C=1/np.tan(y); Q=.5*(1+C*C)
    return wp,wm,C,Q,C@wp+eta,C@wm-eta,-.5*(Q@(wp+wm))
def margins(x,th):
    wp,wm,C,Q,xp,xm,cp=ev(x,th); s=xp+xm; d=xp-xm; p=d*d/(s*s+4)
    return p-1,1/T-p,-cp/(1+s*s/4)/N-a
def slot(x,jac=False):
    wp,wm,C,Q,xp,xm,cp=ev(x,tu); D=1j*(xp+xm)+2; d=xp-xm; r=np.sqrt(T)*1j; tN=np.mean(r*d/D*Eu); v=.5-abs(tN)**2
    if not jac: return v
    z=np.zeros_like(C); o=np.ones((G,1)); A=np.hstack([Q*wp,C,z,o])/N; B=np.hstack([Q*wm,z,C,-o])/N
    dt=r*((A-B)/D[:,None]-(1j*d/D**2)[:,None]*(A+B)); return v,-2*np.real(np.conj(tN)*(Eu@dt/G))
def jacs(x,th):
1:# ansatz-free trust-region SLP; violations measured on a fine grid (800 points per slot spacing) and refined at every dip
47:elif mode=="blas":                     # proposers' deformation, alpha=8/15
84:    # weights enter D with factor N^2, so give them a smaller box
N=32 fam seed=0 N2D=0.03596 ratio=1.0695 merit_ratio=1.0695 viol*N^2=1.5e-11 slotviol=0.0e+00 lmax=1.123 eta=0.000 it=11 tr=8.4e-07 t=2s
N=48 fam seed=0 N2D=0.03547 ratio=1.0551 merit_ratio=1.0551 viol*N^2=9.1e-11 slotviol=0.0e+00 lmax=1.102 eta=0.000 it=11 tr=8.4e-07 t=6s
````

### TOOL CALL Bash  2026-12-29T21:53:28

````
command:
cd /WORK/PC-9014156/out; cat > ../scripts/patch3.py <<'E'
import sys
o=sys.argv[1]
p=o+"/proof.md"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep(r"Let $c=\cot\phi$. Then $\frac{b^2}{\sin^2\phi}=c^2+\frac1T$, and the left side of (14) is $\ell=c+\mathrm{sgn}(\sin\phi)\sqrt{c^2+1/T}$. So $\ell-\frac1{T\ell}=2c$ whenever $\sin\phi\ne0$, and (14) implies (11) with $\alpha=a$.",
 r"Let $\chi=\cot\phi$. Then $\frac{b^2}{\sin^2\phi}=\chi^2+\frac1T$, and the left side of (14) is $\ell=\chi+\mathrm{sgn}(\sin\phi)\sqrt{\chi^2+1/T}$. So $\ell-\frac1{T\ell}=2\chi$ whenever $\sin\phi\ne0$, and (14) implies (11) with $\alpha=a$. Moreover $\ell$ has the sign of $\sin\phi$, so $\sin\phi$ has the sign of $\cot\frac x2$ on $(0,2\pi)$, positive before $\pi$ and negative after it.")
rep(r"Continuity and monotonicity give $\phi=\phi_a$ on $[0,2\pi]$,",r"As $\phi$ is continuous and increasing from $\phi(0)=0$, it lies in $(0,\pi)$ for $0<x<\pi$ and in $(\pi,2\pi)$ for $\pi<x<2\pi$. In each of these intervals the cotangent determines $\phi$. So $\phi=\phi_a$ on $[0,2\pi]$,")
rep(r" For small $x>0$ the continuous solution with $\phi(0)=0$, $\phi$ increasing, is $\phi_a$.","")
open(p,"w").write(s)
p=o+"/verify.py"; s=open(p).read()
rep("40-digit","30-digit")
rep("def claim5(L):",'''def direct_check(N, Q, abar):
    """double precision, straight from the matrix: unitarity, power, finite-difference delay, slot energy by FFT, determinant at 0"""
    al = float(abar); G = 128*N; th = 2*np.pi*(np.arange(G) + .5)/G; q = np.array([v/Q[0] for v in Q])
    Z = lambda z: z**N*np.polyval(q[::-1], 1/z)/np.polyval(q[::-1], z)
    def S(w):
        n = (1+w)**2/al - al/.9*(1-w)**2; d = (1+w)**2/al + al/.9*(1-w)**2 + 2*(1-w*w)
        b = ((1+w)**2/al + al/.9*(1-w)**2 - 2*(1-w*w))/d; return .5j*math.sqrt(.1)*(1+b), math.sqrt(.9)*n/d
    z = np.exp(1j*th); s, t = S(Z(z))
    unit = max(np.abs(abs(s)**2+abs(t)**2-1).max(), np.abs(s*np.conj(t)+t*np.conj(s)).max())
    ph = np.unwrap(np.angle(t)); step = 2*np.pi/G
    tot = ph[-1] - ph[0] + np.angle(t[0]/t[-1]); rate = np.diff(ph)/step/N
    tn = abs(np.mean(t*np.exp(-1j*N*th)))**2
    s0, t0 = S(0.0)
    return dict(unit=unit, pmin=(abs(t)**2).min(), wind=tot/(2*np.pi), lo=rate.min(), hi=rate.max(), slot=tn, deficit=N*N*(1/37-abs(s0*s0-t0*t0)))

def claim5(L):''')
rep("    # negative controls\n    c = rows[64]",'''    c = rows[64]; o = network(64, list(c["Q"]), Fr(*c["abar"])); v = direct_check(64, c["Q"], Fr(*c["abar"]))
    same = (v["unit"] < 1e-11 and v["pmin"] > .9-1e-11 and abs(v["wind"]-64) < 1e-9 and v["lo"] > .9-1e-9 and v["hi"] < 1.1
            and abs(v["slot"]-float(o["slot"])) < 1e-10 and abs(v["deficit"]-float(o["def"])) < 1e-9)
    ok &= same
    print("   direct matrix evaluation at N=64 agrees (double precision): %s, delay/N in [%.7f, %.5f]" % (same, v["lo"], v["hi"]))
    # negative controls
    c = rows[64]''')
open(p,"w").write(s)
E
python3 -I ../scripts/patch3.py .
(python3 -I verify.py > check_output.txt; echo exit $?; grep -E "PASS|FAIL|direct|controls" check_output.txt | cut -c1-200) &
(cp ../runs/slpr_{24,32,40,48,64}.log runs/; for n in 64 96 128 192 256; do cp ../runs/c_$n.log runs/build_$n.log; done; sed -i 's/^import numpy as np, sys, time$/# usage (from out\/, best found in a search, NOT certified, no upper delay limit imposed): python3 src\/ansatz_free_search.py N fam 0 SECONDS\nimport numpy as np, sys, time/; s/proposers. deformation/one-zero deformation of Zhang and Cui/' src/ansatz_free_search.py; sed -i 's#/lvm[^ ]*scripts/#src/#' runs/*.log; grep -l "lvm\|user" -r . ; timeout 60 python3 -I src/ansatz_free_search.py 24 fam 0 10 2>&1 | tail -1; ls runs; rm -f runs/slpr_N24_fam0.npy) &
(python3 -I ../../..//TOOLS/list_citing.py 2103.11607 --grep pendulum,periodic,delay 2>&1 | tail -6) &
wait; grep -n ';' proof.md; gcc --version | head -1; date -u
````

### TOOL CALL WebSearch  2026-12-29T21:53:29

````
query:
periodic planar elastica tangent angle minimize bending energy \int \varphi'^2 constraint |mean e^{i\varphi}| pendulum oscillation full period minimiser periodic curve wavelike

mode:
standard
````

### TOOL RESULT  2026-12-29T21:54:24

````
./__pycache__/verify.cpython-312.pyc
FileNotFoundError: [Errno 2] No such file or directory: '/WORK/PC-9014156/out/scripts/limit_and_family.py'
build_128.log
build_192.log
build_256.log
build_64.log
build_96.log
slpr_24.log
slpr_32.log
slpr_40.log
slpr_48.log
slpr_64.log
exit 0
CLAIM 1: PASS  the constant L=(1800/31487)E* lies in [0.03362104563, 0.03362104564] (exact rational enclosure)   [6 s]
CLAIM 2: PASS  chain slope 20/361, cell curvature 207/1000, local cost 45/23, factor 1800/31487, |t_1|^2=0.946607.. (exact)   [6 s]
CLAIM 3: PASS  the rigidity identity of proof.md Lemma 6 holds on random symmetric inner matrices (30-digit test, the proof is written)   [12 s]
   direct minimisation from 12 random starts: least value 0.588125480, E* = 0.588125480
CLAIM 4: PASS  other critical points cost more (exact), a direct minimisation finds E* (numerical, the proof is written)   [13 s]
   direct matrix evaluation at N=64 agrees (double precision): True, delay/N in [0.9000225, 1.09179]
   controls: zero correction rejected True, half correction rejected True, uniform grid has slot energy above 0.9 True, N=48 rejected by the upper delay bound True
CLAIM 5: PASS  explicit admissible networks with |t_N|^2<=1/2 and the printed bounds on N^2 Delta_N (exact integers)   [26 s]
ALL CLAIMS PASS
[1]   Done                    ( python3 -I verify.py > check_output.txt; echo exit $?; grep -E "PASS|FAIL|direct|controls" check_output.txt | cut -c1-200 )
[2]-  Done                    ( cp ../runs/slpr_{24,32,40,48,64}.log runs/; for n in 64 96 128 192 256;
do
    cp ../runs/c_$n.log runs/build_$n.log;
done; sed -i 's/^import numpy as np, sys, time$/# usage (from out\/, best found in a search, NOT certified, no upper delay limit imposed): python3 src\/ansatz_free_search.py N fam 0 SECONDS\nimport numpy as np, sys, time/; s/proposers. deformation/one-zero deformation of Zhang and Cui/' src/ansatz_free_search.py; sed -i 's#/lvm[^ ]*scripts/#src/#' runs/*.log; grep -l "lvm\|user" -r .; timeout 60 python3 -I src/ansatz_free_search.py 24 fam 0 10 2>&1 | tail -1; ls runs; rm -f runs/slpr_N24_fam0.npy )
== public issues that name 2103.11607: 0
== papers that cite 2103.11607: FAILED, use a web search for the title instead
[3]+  Done                    ( python3 -I ../../..//TOOLS/list_citing.py 2103.11607 --grep pendulum,periodic,delay 2>&1 | tail -6 )
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Tue Dec 29 21:54:24 UTC 2026
````

### TOOL RESULT  2026-12-29T21:54:29

````
Web search results for query: "periodic planar elastica tangent angle minimize bending energy \int \varphi'^2 constraint |mean e^{i\varphi}| pendulum oscillation full period minimiser periodic curve wavelike"

Links: [{"title":"Approximation by planar elastic curves","url":"https://arxiv.org/pdf/1509.00703"},{"title":"Elastic curves and self-intersections","url":"https://arxiv.org/html/2408.03020v1"},{"title":"Elastic curves and self-intersections","url":"https://arxiv.org/html/2408.03020v3"},{"title":"Elastic curves and self-intersections","url":"https://arxiv.org/html/2408.03020v2"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1509.00703"},{"title":"Uniqueness and minimality of Euler’s elastica with monotone curvature","url":"https://arxiv.org/html/2402.12771v2"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s10231-023-01396-x"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2402.12771"},{"title":"Elastic curves and self-intersections","url":"https://arxiv.org/pdf/2408.03020"},{"title":"Twist and turn. Elastohydrodynamics of microscale active fibres","url":"https://arxiv.org/pdf/2410.09493"}]

The search turned up related background but not a source that matches your exact setup (periodic curves, the constraint on the mean of e^{iφ}, and a full-period pendulum minimiser).

- **Pendulum equation:** Planar elastica tangent angles satisfy a normalized pendulum equation. One paper reduces the tangent angle to θ̃'' = −sin θ̃ after rescaling arclength and rotating ([arXiv 1509.00703](https://arxiv.org/pdf/1509.00703)).
- **Wavelike elastica:** Miura and Wheeler describe wavelike elastica by an elliptic parameter m in (0, 1). They show that for a wavelike elastica with monotone curvature, the curve is the unique minimiser of a modified bending energy among curves with the same fixed-endpoint data ([arXiv 2402.12771](https://arxiv.org/pdf/2402.12771)). This is the closest match to "wavelike," but the setting is clamped boundary conditions, not periodic closure.
- **Closed and periodic cases:** Closed elastica are usually handled through elliptic-integral formulas, following Langer and Singer ([Springer, s10231-023-01396-x](https://link.springer.com/article/10.1007/s10231-023-01396-x)). Miura and Wheeler's related work on self-intersecting curves notes that closed curves have no minimiser of the normalized bending energy in the way open curves do ([arXiv 2408.03020](https://arxiv.org/pdf/2408.03020)). That appears to conflict with the idea of a periodic full-period minimiser, so the specific claim you're testing would need checking against the original source.

I did not find a result that addresses the mean-of-e^{iφ} constraint or a full-period pendulum oscillation as a periodic minimiser. A follow-up search on "periodic elastica rotation index constraint" or "closed elastica mean tangent vector" would be the next step.


````

### TOOL CALL Bash  2026-12-29T21:54:34

````
command:
cd /WORK/PC-9014156/out; rm -rf __pycache__; grep -n "limit_and_family\|__file__\|/lvm\|scripts" src/*.py; sed -n 36,60p src/ansatz_free_search.py | cut -c1-220; cat ../runs/rigidity.log | cut -c1-200; cat ../scripts/rigidity.py; tail -5 runs/slpr_64.log | cut -c1-250
````

### TOOL RESULT  2026-12-29T21:54:34

````
src/ansatz_free_search.py:57:    sys.path.insert(0,'scripts')
src/ansatz_free_search.py:59:    sp=iu.spec_from_file_location('fam','scripts/limit_and_family.py'); F=iu.module_from_spec(sp); sp.loader.exec_module(F)
            st=np.where(q>0,.5*h*(A-C)/np.where(q>0,q,1),0); t=t+np.clip(st,-h,h); h/=3
            val=margins(x,t)[f_]; b=val<best; best[b]=val[b]; tb[b]=t[b]
        out.append(tb); v.append(max(0,-min(best.min() if len(best) else 1,g.min()))*N*N)
    return v,out,M[2].max()+a
D=lambda x:N*N*(1/37-(lambda k:(1-k)/(1+k))(2/(x[n:3*n].sum()/N)))
MU=4.
def merit(x):
    v,o,lm=fine(x); s=max(0,-slot(x)); return D(x)+MU*(sum(v)+s),v,s,o,lm
j=np.arange(N); f=lambda t:2*np.arcsin(np.sqrt(m0)*ellipj(2*ellipk(m0)/np.pi*t,m0)[0])
P=2*np.pi*j/N; Pq=P+np.pi/N
if mode=="pred": p1,p2=f(P),f(Pq)
elif mode=="two": p1,p2=1.1*np.sin(2*P),1.1*np.sin(2*Pq)
elif mode=="blas":                     # one-zero deformation of Zhang and Cui, alpha=8/15
    g=lambda t:2*np.angle(1+8/15*np.exp(1j*t)); p1,p2=g(P),g(Pq)
else: p1,p2=[sum(rng.normal()*np.sin(k*q+rng.uniform(0,6.28))/k for k in (1,2,3)) for q in (P,Pq)] if False else (lambda A,B:(sum(A[k]*np.sin((k+1)*P+B[k])/(k+1) for k in range(3)),sum(A[k]*np.sin((k+1)*Pq+B[k])/(k+1) fo
if mode=='check':
    for fn in sys.argv[5:]:
        y=np.load(fn); c=merit(y); print(fn.split('/')[-1],'D/L=%.4f true viol*N^2 (T floor, |t|<=1, delay)='%(D(y)/L),['%.1e'%q for q in c[1]],'merit/L=%.4f'%(D(y)/L+MU*sum(c[1])/L))
    sys.exit()
x=np.concatenate([N*P+p1,N*P+np.pi+p2,np.full(N,1/a),np.zeros(n),np.ones(N),[0.]])
if mode=="fam":
    sys.path.insert(0,'scripts')
    import importlib.util as iu
    sp=iu.spec_from_file_location('fam','scripts/limit_and_family.py'); F=iu.module_from_spec(sp); sp.loader.exec_module(F)
    from scipy.optimize import brentq
slp_N24_rand5.npy eta 0.001 m1 |R+|=0.548 pred=0.538 err=0.011 |R-|=0.000 | m2 |R+|=0.484 pred=0.540 err=0.056 |R-|=0.000 | m3 |R+|=0.414 pred=0.359 err=0.055 |R-|=0.000
slp_N32_rand4.npy eta -0.000 m1 |R+|=0.547 pred=0.560 err=0.014 |R-|=0.000 | m2 |R+|=0.081 pred=0.114 err=0.033 |R-|=0.000 | m3 |R+|=0.665 pred=0.673 err=0.009 |R-|=0.000
slp_N32_blas0.npy eta -0.001 m1 |R+|=0.559 pred=0.580 err=0.021 |R-|=0.000 | m2 |R+|=0.311 pred=0.295 err=0.015 |R-|=0.000 | m3 |R+|=0.195 pred=0.174 err=0.021 |R-|=0.000
slp_N24_pred3.npy eta -0.001 m1 |R+|=0.591 pred=0.599 err=0.008 |R-|=0.000 | m2 |R+|=0.127 pred=0.094 err=0.033 |R-|=0.000 | m3 |R+|=0.077 pred=0.068 err=0.010 |R-|=0.000
slp_N48_pred0.npy eta -0.044 m1 |R+|=0.596 pred=0.600 err=0.004 |R-|=0.000 | m2 |R+|=0.096 pred=0.078 err=0.018 |R-|=0.000 | m3 |R+|=0.067 pred=0.063 err=0.004 |R-|=0.000
# For free-optimiser outputs: slow Fourier modes of N*reg(H+) and N*reg(H-) at the t>0 nodes, against -h/a and 0
import numpy as np,sys
for fn in sys.argv[1:]:
    x=np.load(fn); N=(x.size-1)//6; n=2*N; nd=x[:n]/N; wp=x[n:2*n]/N; wm=x[2*n:3*n]/N; eta=x[-1]
    p=nd[:N]; ph=N*p-2*np.pi*np.arange(N)
    D=1/np.tan((p[:,None]-nd[None])/2+np.eye(N,n)*1.); D[np.arange(N),np.arange(N)]=0
    Rp=N*(D@wp)+eta; Rm=N*(D@wm)-eta; P=2*np.pi*np.arange(N)/N
    F=lambda g,m:(g*np.exp(-1j*m*P)).mean()
    print(fn.split('/')[-1],"eta %.3f"%eta," | ".join("m%d |R+|=%.3f pred=%.3f err=%.3f |R-|=%.3f"%(m,abs(F(Rp,m)),m*(1-m/N)*abs(F(ph,m))/.9,abs(F(Rp,m)+m*(1-m/N)*F(ph,m)/.9),abs(F(Rm,m))) for m in(1,2,3)))
start family: D=1.0467*L viol*N^2=2.0e-10 slotviol=0.0e+00
N=64 fam seed=0 N2D=0.03360 ratio=0.9995 merit_ratio=0.9995 viol*N^2=8.1e-09 slotviol=0.0e+00 lmax=1.092 eta=0.000 it=17 tr=2.1e-06 t=17s
````

### TOOL CALL Bash  2026-12-29T21:55:11

````
command:
cd /WORK/PC-9014156/out; cp ../scripts/limit_and_family.py src/limit_and_family.py
sed -i "s#'scripts/limit_and_family.py'#'src/limit_and_family.py'#; s#sys.path.insert(0,'scripts')#sys.path.insert(0,'src')#" src/ansatz_free_search.py
(timeout 60 python3 -I src/ansatz_free_search.py 24 fam 0 10 2>&1 | tail -1 | cut -c1-200; rm -f runs/slpr_N24_fam0.npy) &
cat > README.md <<'E'
# Sharp constant in the prompt deficit of a lossless delay network

**Question.** For symmetric 2x2 rational inner matrices $S$ with $|S_{12}|^2\ge9/10$, delay in $[9N/10,11N/10]$ and winding $N$, let $\Delta_N$ be the loss in $\sup|\det S(0)|=1/37$ caused by the slot condition $|t_N|^2\le1/2$. Does $N^2\Delta_N$ converge, and to what?

**Answer.** Yes. The limit is

$$L=\frac{1800}{31487}\cdot\frac{16}{\pi^2}K\,(E-(1-m)K)\in[0.03362104563,\ 0.03362104564],$$

where $K,E$ are complete elliptic integrals of parameter $m=0.263188\ldots$, the solution of $\frac{2E}K-1=\mu=\frac{\sqrt5}3\cdot\frac{1369}{1404}$. Equivalently $L=\frac{1800}{31487}\min\langle\varphi'^2\rangle$ over real $2\pi$-periodic $\varphi$ with $|\langle e^{i\varphi}\rangle|\le\mu$. The best phase modulation is one full period of a pendulum oscillation. The same formula is proved for every slot level $P$ between 0 and $0.9466$, with $\mu=\sqrt P/0.97294\ldots$ (exactly $\mu^2=P/(\frac9{10}(\frac{1404}{1369})^2)$).

## Claims

1. The limit exists and equals $L$ (Theorem 1 of `proof.md`). The program encloses the number $L$ in exact rational arithmetic. The limit statement rests on the written proof.
2. The exact constants of the proof: chain slope 20/361, cell curvature 207/1000, local cost 45/23, product 1800/31487, first transmission coefficient $|t_1|^2=0.946607\ldots$ (exact check).
3. Rigidity identity (Lemma 6), valid for every symmetric rational inner 2x2 matrix. It shows that a slope of $|t|$ cannot compensate a slope of the delay at the contacts. Proved in `proof.md`, tested to 30 digits on random matrices.
4. The variational problem is solved by one pendulum period (Lemma 12). Proved in `proof.md`. The program compares the other critical points exactly and runs a direct minimisation without elliptic functions.
5. Explicit admissible networks with $|t_N|^2\le1/2$ give $N^2\Delta_N\le0.03464,\ 0.03433,\ 0.03417,\ 0.03401,\ 0.03392$ for $N=64,96,128,192,256$. These are at most 1.0304, 1.0211, 1.0164, 1.0116, 1.0089 times $L$. All constraints are certified on the whole circle in integer arithmetic.

## How to reproduce

`python3 -I verify.py` inside this folder (about half a minute, one core, needs numpy, scipy, mpmath). It exits 0 only if all claims pass. Negative controls: no correction or half the correction of the delay floor is rejected, the uniform grid keeps more than 0.9 of the energy in slot $N$, a network with $N=48$ breaks the upper delay bound, and a spoiled residue breaks the identity. `src/build_certificates.py` made `certificates.json`. The checker does not trust it.

## What is new, and the closest earlier result

The closest earlier result is the analysis of the problem's authors, X. Zhang and Z. Cui, "Prompt scattering and the energy in a delayed pulse" (link in `sources.md`). They proved the sharp value 1/37, $0<\liminf N^2\Delta_N\le\limsup N^2\Delta_N<2.414$, and the recovery of one transmission coefficient when the scaled deficit tends to zero. They state that convergence and the limit are not known. We use their two variances, their pole expansions, their pairing argument for one grid and the idea of composing a cell with a scalar inner function. New are the existence and value of the limit, the rigidity identity, the drift law, the lower bound at a fixed positive scaled deficit, and the optimal sequence. The limit is about 72 times smaller than their upper bound.

The elastica equation $2E/K-1=\mu$ is classical (K. Yoshizawa, arXiv 2103.11607, for pinned curves). The periodic case needed here has a different minimiser (a full period and not half a period).

## Numerical support that is not part of the proof

An optimisation without any ansatz (`src/ansatz_free_search.py`, no upper delay limit imposed, sampled constraints, local search) gave 0.9926, 0.9980, 0.9995 times $L$ at $N=24,40,64$. Runs at $N=32$ and $48$ stalled near the start. These are best values found in a search, not certified.

## What stays open

The rate of convergence, a certified lower bound at finite $N$, and other ripple limits than $T=a=9/10$, $A=11/10$ are not treated.
E
python3 -I - <<'E'
import json,re
s=open('sources.md').read().rstrip()+'''
- NIST Digital Library of Mathematical Functions, Section 19.4, https://dlmf.nist.gov/19.4 . Taken: the derivatives of the complete elliptic integrals K and E.
- Web searches repeated on 2026-12-29 (symmetric inner matrices and delay bounds, theses, personal pages and Zenodo records, stability of Blaschke products, periodic elastica). Nothing found that gives the limit or a bound of this kind. The authors' repository still has the single commit fc23e2ad.
'''
open('sources.md','w').write(s)
r=dict([setup field],claim="full solution",
title="N^2 Delta_N converges to (1800/31487)(16/pi^2)K(E-(1-m)K) = 0.0336210456, a pendulum constant",
open_part="The whole question: whether N^2 Delta_N converges as N tends to infinity, and the value of the limit. Both are settled.",
builds_on="None",
result="The scaled deficit $N^2\\Delta_N$ converges. The limit is $L=(1800/31487)\\,(16/\\pi^2)K(E-(1-m)K)$, which lies in [0.03362104563, 0.03362104564]. Here $K,E$ are complete elliptic integrals of parameter $m=0.263188...$, the solution of $2E/K-1=(\\sqrt5/3)(1369/1404)$. Equivalently $L$ is 1800/31487 times the least mean of $\\varphi'^2$ over real periodic phases with $|\\langle e^{i\\varphi}\\rangle|\\le(\\sqrt5/3)(1369/1404)$, and the best phase is one full pendulum period. The lower bound holds for all admissible matrices. Its key step is an exact identity which shows that a slope of the transmission magnitude cannot compensate a slope of the delay at the contact points. A matching sequence is given by composing a two-port cell with an inner function whose nodes follow the pendulum phase. Explicit networks certified in integer arithmetic give $N^2\\Delta_N\\le0.03464$ at $N=64$ and $\\le0.03392$ at $N=256$. The same formula is proved for every slot level between 0 and 0.9466.".replace("\\,",""),
checker_note="verify.py encloses the constant and checks the algebra and five finite networks in exact arithmetic, and tests the rigidity identity and the variational problem numerically, with negative controls. The limit theorem itself rests on the written proof in proof.md.",
sources=["X. Zhang and Z. Cui, Prompt scattering and the energy in a delayed pulse, https://github.com/DelicateNorman/prompt-scattering-pulse/blob/fc23e2adfe681a36893777c12ce86167caec23df/proof.md , setting, bound 1/37, two variances, pole expansions, earlier bounds on the scaled deficit",
"X. Zhang and Z. Cui, proposal of the problem, https://github.com/OpenRSI-Foundation/physics-commons/issues/14156 , exact statement",
"K. Yoshizawa, The critical points of the elastic energy among curves pinned at endpoints, arXiv:2103.11607, https://arxiv.org/abs/2103.11607 , Section 1 and proof of Theorem 1.3, wavelike elastica and the equation 2E/K-1=l/L",
"NIST DLMF Section 19.4, https://dlmf.nist.gov/19.4 , derivatives of K and E",
"X. Zhang and Z. Cui, issue 14140, https://github.com/OpenRSI-Foundation/physics-commons/issues/14140 , background only",
"Y. Chen, issue 7823, https://github.com/OpenRSI-Foundation/physics-commons/issues/7823 , background only"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1",
notes=["Method: compactness of the phase crossings at scaled deficit O(1), an exact rigidity identity from the reflection entry, a drift law for the delay slope, weak lower semicontinuity, and a pendulum variational problem.",
"Hypotheses: exactly those of the question (T=a=9/10, A=11/10, all symmetric rational inner 2x2 matrices), with any slot level P in (0, 0.9466).",
"Closest earlier result: Zhang and Cui proved 0 < liminf <= limsup < 2.414 and stated that convergence and the limit are unknown. New here: existence and value of the limit, the lower bound at fixed positive scaled deficit, the rigidity identity, and the optimal sequence.",
"The elastica part (one-period pendulum solution) uses classical facts, no novelty is claimed for it.",
"Open: rate of convergence, certified lower bounds at finite N, other ripple parameters.",
"The numerical search without ansatz (0.9995 L at N=64) is support only and is not certified."],
[setup field])
print(len(r["title"]),[c for c in ("\\,","\\\\",";") if c in json.dumps(r["result"]).replace("\\\\","\\")])
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
cat >> log.md <<E
- 2026-12-29 21:40 UTC. The rigidity step is proved. Dividing the reflection entry by one plus the determinant function gives an exact identity (Lemma 6). It holds to 29 digits on random symmetric inner matrices.
- 2026-12-29 21:42 to 21:46 UTC. Built finite networks. First version of the builder sampled the delay minimum too coarsely and was corrected. The first checker kept too few bits for degree 2N and was corrected. N = 24 and 48 break the upper delay bound and are not used as examples. N = 48 now serves as a negative control. N = 512 was built and not used.
- 2026-12-29 21:54 UTC. All five claims pass. A direct evaluation of the matrix at N = 64 agrees with the exact checker. Searches repeated, no public answer found, no new commit in the authors' repository.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Full proof written and checked line by line. Deliverables complete.
E
cat >> ../notes.md <<'E'
## Self-review (step 3 list)
- Direction of bounds: Bernstein coefs rounded down (lower bound, needed for positivity) ok. K tail added on upper, E series subtracts terms so tail on lower ok. energy_iv uses k_lo*(e_lo-(1-m)k_hi) ok. No stored padding constants. abar rounded up only costs deficit, value exact.
- Printed numbers: tested digits = printed digits (claims 1,5). README ratios from dec(...,up) with L lower end.
- PASS text says what is numerical and what rests on proof.
- Lemma ends: r near 1/37 only; mu in (0,1) excludes P=0 and P=T t*^2; kappa0<=0; n>=1; bad nodes o(N).
- Model: same t_N, same delay, sup over all S. claim type full solution. Closest earlier named.
E
wait; grep -n ';' README.md log.md sources.md proof.md summary.json; grep -rnE "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" . ; ls -laR . | head -40; python3 -I ../../..//TOOLS/list_issues.py PC-9014156 | head -3
python3 -I -c "
import math;print(math.sqrt(.9)*1404/1369, 0.03464/0.03362104563,2.414/0.033621)"
````

### TOOL RESULT  2026-12-29T21:55:14

````
93 []
N=24 fam seed=0 N2D=0.03337 ratio=0.9926 merit_ratio=0.9926 viol*N^2=1.8e-07 slotviol=0.0e+00 lmax=1.144 eta=-0.000 it=19 tr=5.6e-05 t=2s
[1]+  Done                    ( timeout 60 python3 -I src/ansatz_free_search.py 24 fam 0 10 2>&1 | tail -1 | cut -c1-200; rm -f runs/slpr_N24_fam0.npy )
grep: ./src/__pycache__/limit_and_family.cpython-312.pyc: binary file matches
.:
total 112
drwxrwxr-x 4 user user  4096 Dec 29 21:55 .
drwxrwxr-x 7 user user  4096 Dec 29 21:41 ..
-rw-rw-r-- 1 user user  4112 Dec 29 21:55 README.md
-rw-rw-r-- 1 user user  4067 Dec 29 21:48 certificates.json
-rw-rw-r-- 1 user user  1780 Dec 29 21:53 check_output.txt
-rw-rw-r-- 1 user user  2121 Dec 29 21:55 log.md
-rw-rw-r-- 1 user user 44657 Dec 29 21:53 proof.md
-rw-rw-r-- 1 user user  3646 Dec 29 21:55 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 21:55 runs
-rw-rw-r-- 1 user user  1658 Dec 29 21:55 sources.md
drwxrwxr-x 3 user user  4096 Dec 29 21:55 src
-rw-rw-r-- 1 user user 21232 Dec 29 21:53 verify.py

./runs:
total 48
drwxrwxr-x 2 user user 4096 Dec 29 21:55 .
drwxrwxr-x 4 user user 4096 Dec 29 21:55 ..
-rw-rw-r-- 1 user user  196 Dec 29 21:53 build_128.log
-rw-rw-r-- 1 user user  193 Dec 29 21:53 build_192.log
-rw-rw-r-- 1 user user  196 Dec 29 21:53 build_256.log
-rw-rw-r-- 1 user user  194 Dec 29 21:53 build_64.log
-rw-rw-r-- 1 user user  194 Dec 29 21:53 build_96.log
-rw-rw-r-- 1 user user  197 Dec 29 21:53 slpr_24.log
-rw-rw-r-- 1 user user  449 Dec 29 21:53 slpr_32.log
-rw-rw-r-- 1 user user  450 Dec 29 21:53 slpr_40.log
-rw-rw-r-- 1 user user  449 Dec 29 21:53 slpr_48.log
-rw-rw-r-- 1 user user  197 Dec 29 21:53 slpr_64.log

./src:
total 28
drwxrwxr-x 3 user user 4096 Dec 29 21:55 .
drwxrwxr-x 4 user user 4096 Dec 29 21:55 ..
drwxrwxr-x 2 user user 4096 Dec 29 21:55 __pycache__
-rw-rw-r-- 1 user user 6189 Dec 29 21:55 ansatz_free_search.py
-rw-rw-r-- 1 user user 2613 Dec 29 21:44 build_certificates.py
-rw-rw-r-- 1 user user 2319 Dec 29 21:55 limit_and_family.py

./src/__pycache__:
0 issue(s) name PC-9014156
0.9729374364228789 1.0303070398587124 71.80036286844532
````

### TOOL CALL Bash  2026-12-29T21:55:27

````
command:
cd /WORK/PC-9014156/out; rm -rf src/__pycache__ __pycache__
sed -i 's/\\sqrt P\/0.97294\\ldots/\\sqrt P\/0.97293\\ldots/' README.md; sed -i 's/It holds to 29 digits on random/Its defect is below 1e-28 on random/' log.md
python3 -I - <<'E'
import json
r=json.load(open('summary.json')); r["builds_on"]="No earlier solution exists. It uses the authors' own analysis linked in the proposal #14156 (bound 1/37, two variances, pole expansions)."
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False); print(r["result"])
E
python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt; ls; grep -c 0.97293 README.md; grep -rlE "user|notes_plan\.md|notes_statement\.md" . ; date -u
````

### TOOL RESULT  2026-12-29T21:55:53

````
The scaled deficit $N^2\Delta_N$ converges. The limit is $L=(1800/31487)(16/\pi^2)K(E-(1-m)K)$, which lies in [0.03362104563, 0.03362104564]. Here $K,E$ are complete elliptic integrals of parameter $m=0.263188...$, the solution of $2E/K-1=(\sqrt5/3)(1369/1404)$. Equivalently $L$ is 1800/31487 times the least mean of $\varphi'^2$ over real periodic phases with $|\langle e^{i\varphi}\rangle|\le(\sqrt5/3)(1369/1404)$, and the best phase is one full pendulum period. The lower bound holds for all admissible matrices. Its key step is an exact identity which shows that a slope of the transmission magnitude cannot compensate a slope of the delay at the contact points. A matching sequence is given by composing a two-port cell with an inner function whose nodes follow the pendulum phase. Explicit networks certified in integer arithmetic give $N^2\Delta_N\le0.03464$ at $N=64$ and $\le0.03392$ at $N=256$. The same formula is proved for every slot level between 0 and 0.9466.
exit 0
ALL CLAIMS PASS
README.md
certificates.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
1
Tue Dec 29 21:55:53 UTC 2026
````

## ASSISTANT  2026-12-29T21:55:54

Done.

## USER  2026-12-29T22:07:26

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T22:07:31

````
command:
cd /WORK/PC-9014156; date -u; wc notes_review.md; cat notes_review.md; (python3 -I ../..//TOOLS/list_issues.py PC-9014156 | head -8; python3 -I ../..//TOOLS/list_issues.py --comments 14156 2>&1 | tail -4 | cut -c1-600)
````

### TOOL RESULT  2026-12-29T22:07:32

````
Tue Dec 29 22:07:31 UTC 2026
  121  1735 11268 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, "Prompt scattering and the energy in a delayed pulse" (github.com/DelicateNorman/prompt-scattering-pulse, commit fc23e2ad, proof.md Sections 2 to 6): sup = 1/37 without the slot condition, 0 < liminf N^2 Delta_N <= limsup < 2.414, constants "not optimized", limit stated as the open question.
[setup line removed]

Review run 2026-12-29, 21:56 to 22:08 UTC. Own code in ref/ (chk1 to chk5), logs in runs/.

## 1. Does it settle the whole question?

Question, part by part (input/problem.json):

- Model: "any symmetric two-by-two rational matrix S(z) analytic on the closed unit disk and unitary on the unit circle", t=S_12, winding N,
  |t|^2 >= 9/10 and 9N/10 <= (arg t)' <= 11N/10 on the full period. proof.md Section 0 uses exactly this class (complex coefficients allowed,
  no added hypothesis). Same in the proposers' own text (dl/psp/proof.md lines 6 to 22).
- Delta_N = 1/37 - sup{|det S(0)| : |t_N|^2 <= 1/2}, "for sufficiently large N". Same definition (Section 0, case P=1/2). Nonemptiness of the
  set for large N is shown (Prop. 13, step 4).
- "Does N^2 Delta_N converge": SETTLED, yes. Theorem 1 (liminf by Prop. 11 over all admissible sequences, limsup by Prop. 13).
- "and if so what is the limit": SETTLED. L = (1800/31487)(16/pi^2)K(E-(1-m)K), 2E/K-1 = (sqrt5/3)(1369/1404), L in [0.03362104563, 0.03362104564].

No word narrowed. "For all admissible S" is kept in the lower bound. The result is wider than asked (every slot level 0 < P < 0.9466).
The claim type "full solution" is right.

## 2. Proof, read line by line (all 245 lines of proof.md)

I recomputed every displayed formula by hand and the constants by program. No fatal gap found.

- Lemma 1, 2: checked (1-|w|>=1/(2AN), epsilon sum 16 A c0 = 1/2, reflection formula outside the disk).
- Lemma 3: kernel sums F(0)=1/k, F(pi)=k, X0, Y, W0, Wpi and identity (4) W0-X0^2=k^2(Wpi-Y^2) recomputed by hand. Tested with my own code on three
  random symmetric inner matrices (det degree 6, 6, 9, 34 digits): largest defect 2.2e-33 (runs/chk2.log). Chain (5) and k>=2T abar/(T+abar^2) follow.
- Lemma 4, (7) to (10): residues (1+b)/(2N lambda) and (1-b)/(2N lambda), Laurent constant (9) recomputed.
- Lemma 5: pairing, c_jl >= cN^2/|j-l|^2, Parseval step (4|n|/N per mode) recomputed. Gives an H^{1/2} bound without any smallness of the displacements.
- Lemma 6 (the new exact identity): all three parts rederived. Own test on the same three random matrices (one with odd degree, T=1/2 and 9/10):
  defects (i) 1.5e-33, (ii) 3.4e-33, (iii) 3.7e-34, kappa0 relation 4e-35, with kappa0 itself of size 0.01 to 0.06, so the test is not vacuous.
- Lemma 7: Carleson-type claim, area/mean-value steps, |C'|<=C/N, error O(log N/N) all checked for powers of N. Result: N b'(p_j) tends weakly to a constant.
- Lemma 8: phi_a'=(342+18X)/(325+38X+37X^2) confirmed against a numerical derivative of (11) at three points (12 digits). phi_a'''(0)=0.207,
  max phi_a'=1.0621<1.1, t_1/sqrtT=1404/1369, T t*^2=0.9466072552 (runs/chk1.log).
- Lemma 9: local limit is the cell with alpha=a, slot coefficient tends to sqrtT t* |<e^{i phi}>|. Limits taken in the order N then M. Fine.
- Lemma 10, Prop. 11: gamma'=-|D|f, limit of N R_j, drift law N lambda'(p_j) -> beta' + a|D|phi, local cost a^2/(2*0.207)=45/23, slope 40/1369,
  product 1800/31487. All recomputed.
- Lemma 12: mean cos = 2E/K-1 and energy (16n^2/pi^2)K(E-(1-m)K) rederived. Small-amplitude check E ~ 2(1-mu) agrees. Quadrature of the pendulum
  phase at 40 digits: <cos phi>-mu = 0, <phi'^2>-E* = 1e-41. My own direct minimisation (10 Fourier modes, SLSQP, 10 random starts): least value 0.58812548 in all.
- Prop. 13: lambda(p_j)=a_j exactly, N lambda'(p_j)=a h+o(1), floor kept by sigma>0. Checked on the certificates (next section).

Own test of the asympto
[... 8196 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T22:07:58

````
command:
cd /WORK/PC-9014156/out; cat > ../scripts/patch4.py <<'E'
import sys
o=sys.argv[1]
def edit(f,reps):
    s=open(o+"/"+f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(o+"/"+f,"w").write(s)
edit("proof.md",[
# 1
(r"$$k\ \ge\ \kappa(\bar a),\qquad\kappa(s)=\frac{2Ts}{T+s^2}.\tag{2}$$"+"\nLet $\\delta=\\frac1{37}-r$ and $\\delta\\to0$. Then",
 r"$$k\ \ge\ \kappa(\bar a),\qquad\kappa(s)=\frac{2Ts}{T+s^2}.\tag{2}$$"+"\nMoreover $k\\ge\\kappa(a)=\\frac{18}{19}$, that is $r\\le\\frac1{37}$ and $\\delta:=\\frac1{37}-r\\ge0$ for every admissible $S$. If $\\delta\\to0$, then"),
(r"which is (2)."+"\n", r"which is (2)."+"\n\n"+r"The bound $k\ge\kappa(a)$ does not follow from (2) and $\bar a\ge a$ alone, because $\kappa$ is not monotone on $[a,A]$ (it increases up to $\sqrt T$ and then decreases, and $\kappa(A)<\kappa(a)$). It follows from (5) directly. As $\bar a\ge a$, we have $0\le d\le k/a-1$, so $T(1-(k/a-1)^2)\le T(1-d^2)\le k^2$. This reads $T(2k/a-k^2/a^2)\le k^2$, that is $k\ge\kappa(a)=\frac{18}{19}$."+"\n"),
(r"As $\bar a\ge a$, $d\le k/a-1$. At $k_*=\kappa(a)=18/19$,",r"Let now $\delta\to0$. At $k_*=\kappa(a)=18/19$,"),
(r"By Lemma 3 and $\bar a\ge a$ we have $\delta_N\ge0$, so we may assume",r"By Lemma 3, $\delta_N=\frac1{37}-|\det S_N(0)|\ge0$ for every admissible $S_N$, so we may assume"),
(r"$\bar a-a=(1+o(1))\frac1N\sum_j(\lambda(p_j)-a)$. By (2),",r"$\bar a-a=(1+o(1))\frac1N\sum_j(\lambda(p_j)-a)$. In particular $\bar a\to a$, so only the behaviour of $\kappa$ near $a$ matters below. By (2),"),
# 2
(r"For $|l-j|\le M$, goodness gives $N(p_l-p_j)\to2\pi(l-j)$, and",r"Fix $M$. For $|l-j|\le M$ and $N$ so large that $M_N\ge M$, goodness of $j$ gives $|\varphi_l-\varphi_j|\le M\varepsilon_N\to0$. Hence $N(p_l-p_j)=2\pi(l-j)+\varphi_l-\varphi_j\to2\pi(l-j)$, and"),
# 3
(r"and $|B|\ge1/2$ there.",r"and $|B|^2\ge1/2$ there."),
# 6
("## 1. Structure, smoothness, and the chain of inequalities",r"""**Map of the proof.** The lower bound rests on this written proof. The program checks the constants (claim 2) and tests Lemma 6 (claim 3), nothing else in it.

| Step | Uses | Where | Checked by program |
|---|---|---|---|
| Structure of $S$, scaled smoothness | delay at most $AN$, unitarity | Lemmas 1, 2 | no |
| $k\ge\kappa(\bar a)$, $k\ge18/19$, defects $O(\delta)$ | two conditional variances, $\lvert t\rvert^2\ge T$, delay at least $aN$ | Lemma 3 | constants (claim 2) |
| The grid $p_j$ has a phase $\varphi$ compact in $L^2$ | Lemma 3, pole expansion of $H$ | Lemmas 4, 5 | no |
| Exact rigidity identity | symmetry and unitarity only | Lemma 6 | random matrices (claim 3) |
| $N\dot b(p_j)$ tends weakly to a constant | Lemmas 2, 3, 6 | Lemma 7 | no |
| Local limit is the cell, slot coefficient | Lemmas 5, 7, 8 | Lemma 9 | cell constants (claim 2) |
| $N\dot\lambda(p_j)$ tends weakly to $a\lvert D\rvert\varphi$ plus a constant | Lemmas 5, 7, formula (10) | Lemma 10 | no |
| Lower bound | Lemmas 3, 9, 10, delay at least $aN$ near $p_j$ | Proposition 11 | constants (claim 2) |
| Variational problem | direct method, pendulum equation | Lemma 12 | claim 4 |
| Upper bound | Lemmas 8, 12 | Proposition 13 | finite cases (claim 5) |

## 1. Structure, smoothness, and the chain of inequalities"""),
])
edit("verify.py",[
('direct matrix evaluation at N=64 agrees (double precision): %s, delay/N in [%.7f, %.5f]"','direct matrix evaluation at N=64 agrees (double precision): %s, SAMPLED delay/N on a grid from %.7f to %.5f (not an enclosure, the certified statement is 0.9<=delay/N<=1.1)"'),
("    # chain slope","    # chain slope") if False else ("    slope = 2 * T","    # kappa is not monotone on [a,A]: k>=18/19 needs the separate argument in Lemma 3\n    ok &= kf(A) < ks and T * (2*ks/a - ks**2/a**2) == ks**2\n    slope = 2 * T"),
])
edit("README.md",[
("The limit statement rests on the written proof.","The limit statement, in particular the lower bound, rests on the written proof. A table at the start of `proof.md` lists each step, what it uses and which parts the program checks."),
("(`src/ansatz_free_search.py`, no upper delay limit imposed, sampled constraints, local search)","(`src/ansatz_free_search.py`, no upper delay limit imposed, sampled constraints, local search)"),
("These are best values found in a search, not certified.","These are best values found in a search, not certified. As the upper delay limit was not imposed, they are not bounds on $\\Delta_N$."),
])
E
python3 -I ../scripts/patch4.py .
(python3 -I verify.py > check_output.txt; echo exit $?; grep -E "CLAIM|direct|control" check_output.txt) &
(git ls-remote https://github.com/DelicateNorman/prompt-scattering-pulse 2>&1 | head -5; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/rate_limit | grep -A4 '"search"' | head -6; sleep 45; python3 -I ../../..//TOOLS/list_issues.py PC-9014156 | head -4 | cut -c1-200) &
wait; grep -n ';' proof.md README.md; date -u
````

### TOOL CALL WebSearch  2026-12-29T22:07:59

````
query:
"prompt scattering" "delayed pulse" lossless delay network N^2 Delta_N limit solution Physics Commons 14156

mode:
standard
````

### TOOL RESULT  2026-12-29T22:08:45

````
fc23e2adfe681a36893777c12ce86167caec23df	HEAD
fc23e2adfe681a36893777c12ce86167caec23df	refs/heads/main
{"resources":{"code_search":{"limit":60,"remaining":52,"reset":1798583139,"used":8},"core":{"limit":60,"remaining":52,"reset":1798583139,"used":8},"graphql":{"limit":0,"remaining":0,"reset":1798585679,"used":0},"integration_manifest":{"limit":5000,"remaining":5000,"reset":1798585679,"used":0},"search":{"limit":10,"remaining":10,"reset":1798582139,"used":0}},"rate":{"limit":60,"remaining":52,"reset":1798583139,"used":8}}
exit 0
CLAIM 1: PASS  the constant L=(1800/31487)E* lies in [0.03362104563, 0.03362104564] (exact rational enclosure)   [6 s]
CLAIM 2: PASS  chain slope 20/361, cell curvature 207/1000, local cost 45/23, factor 1800/31487, |t_1|^2=0.946607.. (exact)   [6 s]
   largest defect 1.44e-29 on 3 random networks, spoiled control 0.00223
CLAIM 3: PASS  the rigidity identity of proof.md Lemma 6 holds on random symmetric inner matrices (30-digit test, the proof is written)   [12 s]
   direct minimisation from 12 random starts: least value 0.588125480, E* = 0.588125480
CLAIM 4: PASS  other critical points cost more (exact), a direct minimisation finds E* (numerical, the proof is written)   [12 s]
   direct matrix evaluation at N=64 agrees (double precision): True, SAMPLED delay/N on a grid from 0.9000225 to 1.09179 (not an enclosure, the certified statement is 0.9<=delay/N<=1.1)
   controls: zero correction rejected True, half correction rejected True, uniform grid has slot energy above 0.9 True, N=48 rejected by the upper delay bound True
CLAIM 5: PASS  explicit admissible networks with |t_N|^2<=1/2 and the printed bounds on N^2 Delta_N (exact integers)   [26 s]
ALL CLAIMS PASS
[1]-  Done                    ( python3 -I verify.py > check_output.txt; echo exit $?; grep -E "CLAIM|direct|control" check_output.txt )
0 issue(s) name PC-9014156
[2]+  Done                    ( git ls-remote https://github.com/DelicateNorman/prompt-scattering-pulse 2>&1 | head -5; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/rate_limit | grep -A4 '"search"' | head -6; sleep 45; python3 -I ../../..//TOOLS/list_issues.py PC-9014156 | head -4 | cut -c1-200 )
Tue Dec 29 22:08:45 UTC 2026
````

### TOOL RESULT  2026-12-29T22:08:50

````
Web search results for query: ""prompt scattering" "delayed pulse" lossless delay network N^2 Delta_N limit solution Physics Commons 14156"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2506.08703"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2506.08703v2"},{"title":"Interactions in Quantum Networks with Pulse Propagation Delays","url":"https://arxiv.org/html/2506.08703v1"},{"title":"Interactions in Quantum Networks with Pulse Propagation Delays","url":"https://arxiv.org/pdf/2506.08703"},{"title":"A parametrically programmable delay line for microwave photons","url":"https://arxiv.org/pdf/2401.04724"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2506.08703v2"},{"title":"QuantumInputOutput.jl: A Julia framework for input-output theory with quantum pulses and the SLH formalism","url":"https://arxiv.org/pdf/2611.17451"},{"title":"Explore chapters and articles related to this topic","url":"https://taylorandfrancis.com/knowledge/Engineering_and_technology/Power_%26_energy/Prompt_neutrons"},{"title":"On Lossless Feedback Delay Networks","url":"https://arxiv.org/pdf/1606.07729"},{"title":"Pulse delay circuit with stable delay","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6353349"}]

The search didn't turn up the specific source you're looking for. Nothing matched "prompt scattering," the N² Δ_N limit solution, or "Physics Commons 14156." The word "prompt" mostly pulled in unrelated nuclear-reactor pages.

The closest results were:

- **Christiansen and Mølmer, "Interactions in Quantum Networks with Pulse Propagation Delays" (arXiv:2506.08703):** This is the most relevant physics hit. It shows that propagation delays can be handled with a theoretical method that avoids quantizing the full continuum of field modes. The method models a delay by storing the pulse in a cavity mode and releasing it at a later time.
- **"A parametrically programmable delay line for microwave photons" (arXiv:2401.04724):** This paper includes simulations of a lossless delay line with two delayed pulses, which may be relevant if your question concerns lossless delayed pulses.
- **"On Lossless Feedback Delay Networks" (arXiv:1606.07729):** This covers delay networks and mentions De Sena's scattering delay network (SDN), which may be the "scattering" delay network your query refers to.

I'd suggest searching the arXiv listing for the Physics Commons identifier or the exact paper title, since the search engine didn't index it. I haven't verified whether any of these sources contains the N² Δ_N limit solution.


````

### TOOL CALL Bash  2026-12-29T22:09:02

````
command:
cd /WORK/PC-9014156/out; sed -i 's/^\*\*Map of the proof\.\*\* .*/**Map of the proof.** The lower bound rests on this written proof. The program checks the constants (claim 2), tests Lemma 6 on random matrices (claim 3) and tests Lemma 12 (claim 4). It does not check the limit passages in Lemmas 5, 7, 9, 10 and Proposition 11./' proof.md
python3 -I - <<'E'
import json
r=json.load(open('summary.json'))
r["checker_note"]="verify.py encloses the constant and checks the algebra and five finite networks in exact arithmetic, and tests the rigidity identity and the variational problem numerically, with negative controls. The limit theorem, in particular the lower bound, rests on the written proof in proof.md, which starts with a table of its steps."
n=r["notes"]; i=[k for k,s in enumerate(n) if s.startswith("The numerical search without ansatz")][0]
n[i]="The numerical search without ansatz (0.9995 L at N=64) is support only. It is not certified and did not impose the upper delay limit, so its values are not bounds on the deficit."
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
s=open('sources.md').read().rstrip()+"\n- Recheck on 2026-12-29 22:08 UTC: the authors' repository still has the single commit fc23e2ad, the thread of issue 14156 has only the automatic comment, no public issue names the problem, one more web search found nothing.\n"
open('sources.md','w').write(s)
E
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after an independent report (no fatal problem found, minor points only). Lemma 3 now proves k >= 18/19 directly, because the function kappa is not monotone on [a, A] and the old one-line reason in Proposition 11 was wrong. The conclusion is unchanged. Lemma 9 states the small phase differences for a fixed window. Lemma 2 states the bound for the square of |B|. The delay range printed for N = 64 is labelled as sampled. A table of the proof steps was added. An exact test of the kappa point was added to claim 2. The README says that the values of the search without ansatz are not bounds. All five claims pass. The public record was checked again and is unchanged.
E
echo "Revision 22:10 UTC: all 7 review points done (kappa monotonicity fix in Lemma 3 / Prop 11, rest wording)." >> ../notes.md
grep -n ';' *.md summary.json; sed -n '/Lemma 3 (chain/,/square/p' proof.md | grep -nE "Moreover|does not follow|Let now" | cut -c1-260; python3 -I -c "import json;json.load(open('summary.json'))"; tail -1 check_output.txt; rm -rf __pycache__; grep -rlE "notes_review\.md|notes_plan\.md|user" .; ls
````

### TOOL RESULT  2026-12-29T22:09:02

````
3:Moreover $k\ge\kappa(a)=\frac{18}{19}$, that is $r\le\frac1{37}$ and $\delta:=\frac1{37}-r\ge0$ for every admissible $S$. If $\delta\to0$, then
16:The bound $k\ge\kappa(a)$ does not follow from (2) and $\bar a\ge a$ alone, because $\kappa$ is not monotone on $[a,A]$ (it increases up to $\sqrt T$ and then decreases, and $\kappa(A)<\kappa(a)$). It follows from (5) directly. As $\bar a\ge a$, we have $0\
18:Let now $\delta\to0$. At $k_*=\kappa(a)=18/19$, that is $r=1/37$, one has $T(1-(k_*/a-1)^2)=k_*^2$. Hence for $k=k_*+O(\delta)$ the number $k^2-T(1-(k/a-1)^2)$ is $O(\delta)$. The numbers $T(1-d^2)-T(1-(k/a-1)^2)\ge0$ and the two gaps in (5) add up to it, s
ALL CLAIMS PASS
README.md
certificates.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-29T22:09:07

All seven points in `notes_review.md` are fixed. The checker was rerun and all five claims pass (exit 0). The result hasn't changed: `N²Δ_N` converges to L, which lies in [0.03362104563, 0.03362104564].

1. **Wrong reason for δ ≥ 0:** this was a real error in the argument, though not in the conclusion. κ is not monotone on [a, A], so Lemma 3 now proves k ≥ 18/19 directly and Proposition 11 cites that. Claim 2 has a new exact test of this point.
2. **Lemma 9:** it now states that the phase differences inside a fixed window tend to 0.
3. **Lemma 2:** the bound is now stated as |B|² ≥ 1/2, which is what the proof shows.
4. **Delay range at N=64:** the printout is now labelled as sampled, not an enclosure.
5. **Ansatz-free search:** the existing wording stays. `README.md` and `summary.json` now also say these values are not bounds on Δ_N.
6. **Proof map:** `proof.md` now opens with a table of each step, what it uses and what the program checks. The limit theorem, and the lower bound in particular, still rests on the written proof and is not machine-checked.
7. **Public record, rechecked at 22:08 UTC:** the authors' repository still has its single commit, the proposal thread has only the automatic comment, and no public issue names the problem. This should be checked once more just before release.

`log.md`, `sources.md` and `summary.json` are updated to match.

Done.
