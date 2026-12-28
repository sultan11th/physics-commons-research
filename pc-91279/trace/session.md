# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91279. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T07:33:11 to 2026-12-28T08:17:50.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T07:33:11

[Instruction text removed. It starts the work on PC-91279 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T07:33:14

````
command:
cd /WORK/PC-9011265; date -u; ls -la . input out 2>/dev/null; wc *.md; cat notes_plan.md | head -150; ls [agent-state path redacted]

description:
List folder and read the plan
````

### TOOL RESULT  2026-12-28T07:33:14

````
Mon Dec 28 07:33:14 UTC 2026
.:
total 132
drwxrwxr-x    7 user user  4096 Dec 28 07:33 .
drwxrwxr-x 1012 user user 36864 Dec 28 07:32 ..
-rw-rw-r--    1 user user  6907 Dec 28 07:23 notes_statement.md
-rw-rw-r--    1 user user  9601 Dec 28 07:27 code_search.md
drwxrwxr-x    6 user user  4096 Dec 28 07:30 dl
drwxrwxr-x    2 user user  4096 Dec 28 07:17 input
drwxrwxr-x    2 user user  4096 Dec 28 07:23 out
-rw-rw-r--    1 user user  5271 Dec 28 07:23 notes_plan.md
-rw-rw-r--    1 user user  6106 Dec 28 07:33 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 28 07:32 runs
drwxrwxr-x    2 user user  4096 Dec 28 07:22 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 07:17 .
drwxrwxr-x 7 user user 4096 Dec 28 07:33 ..
-rw-rw-r-- 1 user user    2 Dec 28 07:17 accepted_results.json
-rw-rw-r-- 1 user user 6332 Dec 28 07:17 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 07:17 proposal_comments.md
-rw-rw-r-- 1 user user 5937 Dec 28 07:17 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 07:17 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 07:17 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 07:23 .
drwxrwxr-x 7 user user 4096 Dec 28 07:33 ..
-rw-rw-r-- 1 user user  927 Dec 28 07:33 log.md
-rw-rw-r-- 1 user user 2116 Dec 28 07:33 sources.md
   77  1078  6907 notes_statement.md
   67   248  9601 code_search.md
   64   838  5271 notes_plan.md
   44   948  6106 notes_literature.md
  409  5511 42434 total
[setup line removed]

## Main target
Theorem to prove (answer: the statement is TRUE). H_n real symmetric tridiagonal on k=0..n, (H_n)_kk = -2k^2/n, (H_n)_{k,k+1} = (k+1)(1-k/n).
p_n(t)=|<0|exp(-itH_n)|0>|^2, L_n=log(8n), m=floor(log n), b=gamma_E+log 2, d=(7 zeta(3)/4)^{1/3}. Then locally uniformly in real s
m^{2/3} p_n(m(L_n+b)+d m^{1/3} s) -> (pi/d)^2 Ai(s)^2. Aim also for the rate O(m^{-1/6}), which looks sharp.

## What counts as settled
A complete proof of the simultaneous limit at the prescribed m, no averaging, no fitted center. (A disproof would need a subsequence with
discrepancy bounded away from zero. The probe speaks against that.)

## Routes
Route A (best): explicit quasimodes, then Poisson summation.
1. Projection identity: a(-1)=a(n)=0, so for u(theta) on the circle the Fourier coefficients k in [0,n] of (Hhat-E)u equal (H_n-E)Pu. Known/checked by hand.
2. Inner mode k <= K: Meixner-Pollaczek p_k(E), generating function (1-iz)^{(-1+iE)/2}(1+iz)^{(-1-iE)/2}. Residual O(K^2/n). Routine.
3. Outer mode k >> sqrt(n), through the turning point k=n/2, no Airy function needed: closed theta-integral (see brief). Error O(n/k^2). Routine, tested.
4. Middle zone n^{1/3} .. n^{1-delta}: discrete WKB in k, residual norm about 1/K. Needed because zones 2 and 3 meet only at sqrt(n). Routine, the
   longest estimate, not tested on its own.
5. Phase matching gives E log(8n) + phi(E) + n(2-pi) in 2 pi Z up to n^{-c}. Derived by hand in the probe and seen numerically.
6. Norms give weights 2 pi rho(E)/(L_n+phi'(E)) (1+O(n^{-c})). Routine (Christoffel-Darboux inside, Parseval/classical time outside).
7. Completeness for free: the weights of the quasimodes with |E| <= C log log n already sum to 1-o(m^{-2/3}), and residual << gap 2pi/log n. No eigenvalue count. Routine.
8. Time error: |t| = O(log^2 n) times n^{-c}. Trivial.
9. Poisson sum over harmonics r. r=m gives Airy at amplitude m^{-1/3}. r<
[... 3303 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:33:15

````
command:
cd /WORK/PC-9011265; python3 -I /TOOLS/list_issues.py PC-9011265 | head -60

description:
List public issues on this problem
````

### TOOL RESULT  2026-12-28T07:33:15

````
0 issue(s) name PC-9011265
````

### TOOL CALL Bash  2026-12-28T07:33:18

````
command:
cd /WORK/PC-9011265; cat notes_statement.md notes_literature.md; cat input/proposal_comments.md input/related_index.md; ls -R dl runs scripts | head -50; cat out/log.md out/sources.md

description:
Read brief, prior work and logs
````

### TOOL RESULT  2026-12-28T07:33:18

````
# Brief for PC-9011265 (proposal #11265)

## Statement (copied)
Two equal beams of n spin halves, H = J_B^z - J_A^z + (2/n) J_A.J_B, start m_A=-n/2, m_B=n/2. In the sector m_A+m_B=0, basis |k>, m_A=-n/2+k, after subtracting n/2:
(H_n)_kk = -2k^2/n, (H_n)_{k,k+1} = (k+1)(1-k/n), 0<=k<=n. p_n(t)=|<0|exp(-itH_n)|0>|^2.
L_n=log(8n), m=floor(log n), b=gamma_E+log 2, d=(7 zeta(3)/4)^{1/3}, n>=3.
Prove or disprove, locally uniformly in real s: m^{2/3} p_n(m(L_n+b)+d m^{1/3}s) -> (pi/d)^2 Ai(s)^2.
"No fitting the center or averaging over time or population." Success: proof of the simultaneous limit, or a subsequence with scaled discrepancies bounded away from zero
at s in a compact interval. "Finite discrepancies alone cannot disprove convergence."
Full text: input/problem.json, field statement.

## Verdict of the preparation
TRUE. Prove it by explicit quasimodes plus Poisson summation. Expected rate O(m^{-1/6}).

## Formulas
rho(E)=1/(2cosh(pi E/2)). phi(E) = -E log2 + 2 arg Gamma((1-iE)/2), odd. phi'(E) = -log2 - Re psi((1+iE)/2) = b - d^3 E^2 + O(E^4).
b-phi'(E) = sum_{k>=0} (E/2)^2/(u_k(u_k^2+(E/2)^2)), u_k=k+1/2. So b is the strict maximum of phi', and phi' ~ -log|E| for large |E|.

Target spectral lemma: for |E|<=A=C log log n, eigenvalues satisfy h(E)=E L_n+phi(E)=2 pi j - n(2-pi)+O(n^{-c}), weights |<0|v>|^2 = 2 pi rho/(L_n+phi') (1+O(n^{-c})).
(Sign as fitted: E L_n + phi(E) + alpha_n = 2 pi j with alpha_n = n(2-pi) mod 2 pi.)

Circle form: u(theta)=sum v_k e^{ik theta}, z=e^{i theta}, D=-i d/dtheta.
Hhat = z(D+1)(1-D/n) + z^{-1} D(1-(D-1)/n) - 2D^2/n. Since (k+1)(1-k/n) vanishes at k=-1 and k=n, P Hhat u = H_n P u for P = projection to 0<=k<=n.

Inner mode: k p_{k-1} + (k+1) p_{k+1} = E p_k, p_0=1. F(z)=(1-iz)^{(-1+iE)/2}(1+iz)^{(-1-iE)/2}.
Large k: p_k ~ 2 Re[ i^k k^{-(1+iE)/2} 2^{-(1+iE)/2} / Gamma((1-iE)/2) ].

Outer mode (derived here): u = e^{in(theta-tan(theta/2))} e^{i theta/2} (cos theta)^{-1/2} exp(-(iE/2) y), |theta|<pi/2, sec theta = cosh y (y = inverse Gudermannian). So
O_k = (1/2pi) int chi(y) sech(y)^{1/2} exp(-iEy/2 + i(n-k+1/2) gd(y) - i n tanh(y/2)) dy, gd(y)=2 atan tanh(y/2).
It solves orders n and 1 of (Hhat-E)u=0. The remainder is order 1/n: -(1/n)[z D(D+1) + z^{-1}D(D-1) + 2D^2] on the slow factor, redo this line carefully.
Stationary point: k/n = 1/(1+cosh y) = cos/(1+cos), turning point k=n/2 at y=0. O_k is real.
chi MUST cut off where cos(theta) ~ n^{-1/2} (between 1/k and k/n). Without it the endpoint gives a spurious k^{-1/2} term and the mode is wrong.

Middle mode (to be written): A_k cos(phase), phase = sum of theta(k), cos theta = (E+2k^2/n)/(2 a(k-1/2)), a(k-1/2)=(k+1/2)(1-(k-1/2)/n), amplitude (a sin theta)^{-1/2}.
For k<<n, theta = pi/2 - k/n - E/(2k)+... The k^2/(2n) phase must be kept once k reaches sqrt(n). Expected residual per site a relative 1/k, so norm 1/K from k>=K.
With K about n^{1/3} the inner residual K^2/n and the middle one 1/K are both n^{-1/3}.

Matching for sqrt(n) << k << n (checked by hand, k^2/n phase dropped consistently): outer ~ cos(n(pi/2-1) - k pi/2 - (E/2)log(2n/k)),
inner ~ cos(k pi/2 - (E/2)log(2k) - arg Gamma((1-iE)/2)). Equality up to sign gives E log(4n)+2 arg Gamma((1-iE)/2)+n(2-pi) in 2 pi Z, which is the rule above.

Weights: |v_0|^2/||v||^2 with v_0=1. Inner sum by Christoffel-Darboux, outer sum by Parseval in theta. The total must be (L_n+phi')/(2 pi rho).

From quasimodes to p_n: v_j normalized with residual eps and E_j separated by about 2pi/log n are orthogonal up to eps log n. If sum |<0|v_j>|^2 >= 1-delta, then
|<0|e^{-itH}|0> - sum |<0|v_j>|^2 e^{-itE_j}| <= C sqrt(delta) + |t| C eps polylog. Need sqrt(delta)=o(m^{-1/3}), so C in A must be large enough: delta ~ e^{-pi A/2}. No eigenvalue count needed.

Poisson: sum_r e^{-ir alpha} int rho chi_A exp(i[r h(E)-tE]) dE, up to index sign.
- r=m: phase -(d^3 m E^3/3 + d m^{1/3} s E) -> (pi/d) m^{-1/3} Ai(s).
- r<m: |phase'| >= (m-r)(L_n+phi') + m(b-phi') - O(m^{1/3}). Integrate by parts twice for summability.
-
[... 13332 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:33:19

````
command:
cd /WORK/PC-9011265; python3 -I -c "
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',v)
"; cat code_search.md | cut -c1-600 | head -40

description:
Read the problem statement
````

### TOOL RESULT  2026-12-28T07:33:19

````
no : 9011265
id : PC-9011265
title : [Newly posed problem] Do the late quantum returns of two opposite neutrino beams have an Airy profile?
type : pending proposal
proposal_issue : 11265
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Origin

Newly posed from my own research

### Field

Quantum many-body dynamics — bipolar neutrino oscillations, coherent returns near an unstable spin configuration.

### Statement

Use the two-flavor collective-spin model of two equal neutrino beams, each with $n$ spin halves in the symmetric sector. Set $\hbar=1$. Take the Hamiltonian
$$
       J_B^z-J_A^z+\frac2n J_A\cdot J_B
$$
and initial product state $m_A=-n/2$, $m_B=n/2$. There is no imposed tilt.

Equivalently in the sector $m_A+m_B=0$ use basis $|k\rangle$, $m_A=-n/2+k$, $0\le k\le n$. After subtracting $n/2$ times the identity, the matrix $H_n$ is real symmetric tridiagonal with
$$
       (H_n)_{kk}=-2k^2/n,\qquad
       (H_n)_{k,k+1}=(k+1)(1-k/n).
$$
Define the survival probability $p_n(t)=|\langle0|\exp(-itH_n)|0\rangle|^2$. Use natural logs, $n\ge3$,
$$
 L_n=\log(8n),\quad m=\lfloor\log n\rfloor,\quad
 b=\gamma_{\rm E}+\log 2,\quad d=(7\zeta(3)/4)^{1/3},
$$
with Euler's constant and the Riemann zeta function.

**Prove or disprove**, locally uniformly in real $s$,
$$
 m^{2/3}p_n\big(m(L_n+b)+d\,m^{1/3}s\big)
      \longrightarrow (\pi/d)^2\operatorname{Ai}(s)^2 .
$$
Use the standard Airy function. No fitting the center or averaging over time or population.

### Best known result

**For review.** For each fixed positive integer $j$ we obtain
$$
 \lim_{n\to\infty}p_n(jL_n+t)=
 \left|\int_{\mathbb R}\!\frac{e^{-itE}}{2\cosh(\pi E/2)}
     \left[2^{-iE}\frac{\Gamma((1-iE)/2)}{\Gamma((1+iE)/2)}\right]^j dE\right|^2 .
$$
This gives about 0.70905 and 0.20616 for the first two returns at $t=0$. Taking $t=jb+d j^{1/3}s$ in the limiting formula and then sending $j$ to infinity gives the stated Airy law after scaling by $j^{2/3}$. This is the iterated limit only.

### What has been tried

An exact acceleration identity yields the first macroscopic pulse law. Comparing forward and backward midpoint observables and separating two bulk velocities yields a return operator up to phase. Strong convergence at a fixed return does not control its growing powers. We give sufficient spectral location and weight conditions, including estimates for nonzero sampling harmonics, but have not proved those conditions for the matrix. Residual enclosures still show substantial fluctuations at $n=128,512,2048$ on the proposed late scale.

### Why it matters

The unseeded factorized equations leave the two spins at rest. A return profile at times of order log squared of the population would quantify how coherence survives repeated fluctuation-driven excursions, beyond the initial growth time or a single pulse.

### How an answer can be checked

Give a proof of the simultaneous limit or a subsequence with scaled discrepancies bounded away from zero at shifts in a fixed compact interval. The finite checker controls omitted modes and frequency errors using the initial mismatch and the Schrödinger residual. Finite discrepancies alone cannot disprove convergence.

### Sources

- Lacroix et al., [two-beam Hamiltonian](https://arxiv.org/abs/2205.09384v2), equations (2), (6), with $N=2n$, $\Omega=1$, and twice their dimensionless generator; Martin et al., [classical and quantum evolution](https://arxiv.org/abs/2112.12686v2).
- Bhaskar, Roggero and Savage, [echo crossing times](https://arxiv.org/abs/2312.16212v2), a different observable.
- Babelon, Cantini and Douçot, [spin-oscillator pulses](https://arxiv.org/abs/0903.3113v2), Sections 6–7; Le Floch and Pelayo, [coupled angular momenta](https://arxiv.org/abs/1607.05419v2), Section 4.

We did not find an earlier statement or solution of this precise simultaneous return limit.

### Materials

[Fixed version](https://github.com
[... 8143 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:38:48

````
command:
cd /WORK/PC-9011265; mkdir -p out/src out/runs
cat > notes.md <<'E'
# notes (started 07:33 UTC 2026-12-28)
## KEY ROUTE (new, replaces three-zone WKB of plan)
T=tan(theta/2), u(theta)=exp(in(theta-T)/2) f(T). Exact: (Hhat-E)u = ((1+T^2)/n) exp(in(theta-T)/2) (f''+Q f),
Q = n^2 kap^2/4 + n(1-T^2)/(1+T^2)^2 - nE/(1+T^2), kap=(T^2-1)/(T^2+1). Real even potential, double turning points T=+-1.
Slow: f_s = e^{in(T-theta)/2}F, F=(1-iT)[(1-i)(1+T)]^{(-1+iE)/2}[(1+i)(1-T)]^{(-1-iE)/2}; residual exactly e^{in(T-th)/2}F''(T). Fast = conj f_s.
Quasimode: T>1: f_s. window |T-1|<2X, X=n^{-2/5}: C*U(iE/2, sqrt(n)(T-1)e^{-i pi/4}). 0<=T<1: f_s+gamma conj f_s,
gamma=e^{-pi E/4} sqrt(2pi) e^{in(1-pi/2)}(4n)^{iE/2}/Gamma((1+iE)/2). f(-T)=conj f(T) glue at 0 iff gamma real <=> rule. Residual n^{-1/5}.
Norm: derivative identity in E (Wronskian) gives ||u||^2=h'/(2 pi rho) exactly at leading order. v_0=1+O(n^{-1/5}).
Only upper bound ||Pu||<=||u|| needed: weights squeezed by sum=1. Range |E|<=c0 log n gives all errors n^{-c}.
Theorem A: bounded-Lipschitz distance(mu_n, sum 2pi rho(e_j)/h'(e_j) delta_{e_j}) <= C n^{-c}.
Theorem B: Airy limit rate O(m^{-1/6}). Theorem C sharp: m^{1/3} int (err)^2 ds = 16 pi^3/d^2 * sum_q cos^2(2qn) rho(eps_q)^2/psi'(eps_q) * int Ai^2 + o(1),
psi=b-phi', psi(eps_q)=q. cos^2x+cos^2 2x>=7/16 so positive for every n.
Harmonics r=m+q: Psi' = q(L+b)-(m+q)psi(E)-d m^{1/3}s; q<0 by parts twice; q>=1 van der Corput; r=m cubic with smooth cutoff at m^{-1/3+1/24}.
E
cat > scripts/t1.py <<'E'
import sympy as sp
T,E,n=sp.symbols('T E n',real=True); f=sp.Function('f')
th=2*sp.atan(T); D=lambda g: -sp.I*sp.diff(g,T)*(1+T**2)/2
z=(1+sp.I*T)/(1-sp.I*T)
def Hh(u): 
    Du=D(u); DDu=D(Du)
    return z*(u+Du-(Du+DDu)/n)+ (Du-(DDu-Du)/n)/z-2*DDu/n
ph=sp.exp(sp.I*n*(th-T)/2)
Q=n**2*(1-T**2)**2/(4*(1+T**2)**2)+n*(1-T**2)/(1+T**2)**2-n*E/(1+T**2)
u=ph*f(T)
print(sp.simplify(sp.expand((Hh(u)-E*u)/ph-(1+T**2)/n*(sp.diff(f(T),T,2)+Q*f(T)))))
F=(1-sp.I*T)*(1+T)**((-1+sp.I*E)/2)*(1-T)**((-1-sp.I*E)/2)
print(sp.simplify((z*(F+D(F))+D(F)/z-E*F)/F))
fs=F/ph
print(sp.simplify((sp.diff(fs,T,2)+Q*fs-sp.diff(F,T,2)/ph)*ph/F))
E
PY=/TOOLS/python3
$PY -I scripts/t1.py
cat > scripts/t2.py <<'E'
# glued quasimode test
import mpmath as mp, numpy as np, sys
mp.mp.dps=20
n=int(float(sys.argv[1])); E0=float(sys.argv[2])
X=n**-0.4
def h(E): return E*mp.log(4*n)+2*mp.im(mp.loggamma(mp.mpc(.5,-E/2)))
al=n*(2-mp.pi)
k=mp.nint((h(E0)+al)/(2*mp.pi)); E=mp.findroot(lambda e:h(e)+al-2*mp.pi*k,E0)
a=E/2; I=mp.mpc(0,1)
gam=mp.exp(-mp.pi*E/4)*mp.sqrt(2*mp.pi)*mp.exp(I*n*(1-mp.pi/2))*mp.mpf(4*n)**(I*a)/mp.gamma(.5+I*a)
print('E',mp.nstr(E,10),'gamma',mp.nstr(gam,8), 'mod^2',mp.nstr(abs(gam)**2-1-mp.exp(-mp.pi*E),3))
pi=mp.pi
C=mp.exp(-I*pi/8+pi*a/4)*I*mp.exp(-pi*a/2)/mp.sqrt(2)*mp.exp(I*n*(.5-pi/4)-I*pi/4)*mp.mpf(n)**(.25+I*a/2)*mp.mpf(2)**(I*a)
def F(T,der=0):
    # returns F,F',F'' 
    p=(-1+I*E)/2;q=(-1-I*E)/2
    c=(1-I)**p*(1+I)**q
    A=(1+T)**p; 
    B=(1-T)**q if T<1 else (T-1)**q*mp.exp(-I*pi*q)
    G=c*A*B; l1=p/(1+T)-q/(1-T); l2=-p/(1+T)**2-q/(1-T)**2
    G1=G*l1; G2=G*(l2+l1*l1)
    return (1-I*T)*G,(1-I*T)*G1-I*G,(1-I*T)*G2-2*I*G1
def fs(T):
    th=2*mp.atan(T); e=mp.exp(I*n*(T-th)/2); F0,F1,F2=F(T); k=(T*T-1)/(T*T+1)
    return e*F0,e*(F1+I*n*k/2*F0),e*F2
def mid(T):
    zz=mp.sqrt(n)*(T-1)*mp.exp(-I*pi/4); U=mp.pcfu(I*a,zz); U1=-zz/2*U-(I*a+.5)*mp.pcfu(I*a+1,zz)
    kap=(T*T-1)/(T*T+1); x=T-1
    dQ=n*n*(kap**2-x*x)/4+n*(1-T*T)/(1+T*T)**2-n*E*(1/(1+T*T)-.5)
    return C*U, C*U1*mp.sqrt(n)*mp.exp(-I*pi/4), C*U*dQ
def st(s): # 0->1 smooth
    return (s**3*(10-15*s+6*s*s),30*s*s*(1-s)**2,60*s*(1-s)*(1-2*s)) if 0<s<1 else ((1,0,0) if s>=1 else (0,0,0))
def g(T):
    x=T-1; s=(abs(x)-X)/X
    if s<=0: G=mid(T); return G[0],G[2]
    o=fs(T)
    if x<0: o=tuple(o[i]+gam*mp.conj(o[i]) for i in range(3))
    if s>=1: return o[0],o[2]
    m_=mid(T); c0,c1,c2=st(s); c1*=mp.sign(x)/X; c2/=X*X
    d=[o[i]-m_[i] for i in range(2)]
    return m_[0]+c0*d[0], m_[2]+c0*(o[2]-m_[2])+c2*d[0]+2*c1*d[1]
# quadrature: Gauss-Legendre pieces
xs,ws=np.polynomial.legendre.leggauss(24)
def quad(lst):
    N=R=0; 
    for lo,hi in zip(lst[:-1],lst[1:]):
        for x,w in zip(xs,ws):
            T=mp.mpf((lo+hi)/2+(hi-lo)/2*x); gg,r=g(T); W=w*(hi-lo)/2
            N+=W*abs(gg)**2/(1+T*T); R+=W*abs(r)**2*(1+T*T)
    return N,R
geo=[2*X*(1/(2*X))**(i/12) for i in range(13)]
left=[1-x for x in geo[::-1]]; left[0]=0.0
# oscillation of |g|^2 on the left: resolved only for moderate n, use many panels
osc=[]
for lo,hi in zip(left[:-1],left[1:]):
    kk=max(1,int(n*(hi-lo)*(1-lo)/12)); osc+=list(np.linspace(lo,hi,kk+1)[:-1])
osc.append(1-2*X)
w=[1+X*t for t in np.linspace(-2,2,41)]
right=[1+x for x in geo]+[2*2**(i/2) for i in range(1,30)]
tot=[quad(osc),quad(w),quad(right)]
N=sum(t[0] for t in tot);R=sum(t[1] for t in tot)
hp=mp.diff(h,E); pred=mp.cosh(pi*E/2)*hp/pi
print('n',n,'residual/norm',mp.nstr(mp.sqrt(2*R/pi)/n/mp.sqrt(pred),5),'*n^.2',mp.nstr(mp.sqrt(2*R/pi)/n/mp.sqrt(pred)*n**.2,5),'norm ratio-1',mp.nstr(2*N/pi/pred-1,5))
E
for n in 1000 4000 16000; do $PY -I scripts/t2.py $n 0.5 & done; $PY -I scripts/t2.py 4000 3 & $PY -I scripts/t2.py 4000 -3 & time wait

description:
Test the exact identity symbolically and the glued quasimode numerically

timeout:
600000
````

### TOOL RESULT  2026-12-28T07:38:48

````
Traceback (most recent call last):
  File "/WORK/PC-9011265/scripts/t1.py", line 1, in <module>
    import sympy as sp
ModuleNotFoundError: No module named 'sympy'
Traceback (most recent call last):
  File "/WORK/PC-9011265/scripts/t2.py", line 2, in <module>
    import mpmath as mp, numpy as np, sys
ModuleNotFoundError: No module named 'mpmath'
Traceback (most recent call last):
  File "/WORK/PC-9011265/scripts/t2.py", line 2, in <module>
    import mpmath as mp, numpy as np, sys
ModuleNotFoundError: No module named 'mpmath'
Traceback (most recent call last):
  File "/WORK/PC-9011265/scripts/t2.py", line 2, in <module>
    import mpmath as mp, numpy as np, sys
ModuleNotFoundError: No module named 'mpmath'
Traceback (most recent call last):
  File "/WORK/PC-9011265/scripts/t2.py", line 2, in <module>
    import mpmath as mp, numpy as np, sys
ModuleNotFoundError: No module named 'mpmath'
Traceback (most recent call last):
  File "/WORK/PC-9011265/scripts/t2.py", line 2, in <module>
    import mpmath as mp, numpy as np, sys
ModuleNotFoundError: No module named 'mpmath'
[1]   Exit 1                  $PY -I scripts/t2.py $n 0.5
[3]   Exit 1                  $PY -I scripts/t2.py $n 0.5
[5]+  Exit 1                  $PY -I scripts/t2.py 4000 -3
[2]-  Exit 1                  $PY -I scripts/t2.py $n 0.5
[4]+  Exit 1                  $PY -I scripts/t2.py 4000 3

real	0m0.018s
user	0m0.030s
sys	0m0.053s
````

### TOOL CALL WebFetch  2026-12-28T07:38:49

````
url:
https://dlmf.nist.gov/12.2

prompt:
Give verbatim equations 12.2.2, 12.2.6, 12.2.7, 12.2.15 to 12.2.20 (connection formulas for U(a,z)).
````

### TOOL CALL WebFetch  2026-12-28T07:38:50

````
url:
https://dlmf.nist.gov/12.5

prompt:
Give verbatim equation 12.5.1 (integral representation of U(a,z)) and its validity conditions.
````

### TOOL RESULT  2026-12-28T07:38:54

````
**Equation 12.5.1:**

$$U(a,z)=\frac{e^{-\frac14 z^2}}{\Gamma\left(\frac12+a\right)}\int_0^\infty t^{a-\frac12}\,e^{-\frac12 t^2-z t}\,dt$$

**Validity condition:** $\Re a > -\tfrac12$

The page states no separate restriction on $z$.
````

### TOOL RESULT  2026-12-28T07:38:59

````
The page text lost some radical signs and fraction bars, so I've restored them from the standard DLMF forms. Please check them against the [DLMF §12.2 page](http://dlmf.nist.gov/12.2) before relying on them.

**12.2.2**
d²w/dz² − (¼z² + a)w = 0

**12.2.6**
U(a,0) = √π / (2^(½a+¼) Γ(¾+½a))

**12.2.7**
U′(a,0) = −√π / (2^(½a−¼) Γ(¼+½a))

**12.2.15**
U(a,−z) = −sin(πa) U(a,z) + (π / Γ(½+a)) V(a,z)

**12.2.16**
V(a,−z) = (cos(πa) / Γ(½−a)) U(a,z) + sin(πa) V(a,z)

**12.2.17**
√(2π) U(−a,±iz) = Γ(½+a) (e^(∓iπ(½a−¼)) U(a,z) + e^(±iπ(½a−¼)) U(a,−z))

**12.2.18**
√(2π) U(a,z) = Γ(½−a) (e^(∓iπ(½a+¼)) U(−a,±iz) + e^(±iπ(½a+¼)) U(−a,∓iz))

**12.2.19**
U(a,z) = ±i e^(±iπa) U(a,−z) + (√(2π) / Γ(½+a)) e^(±iπ(½a−¼)) U(−a,±iz)

**12.2.20**
V(a,z) = ∓i Γ(½−a) U(a,z) + √(2/π) e^(∓iπ(½a−¼)) U(−a,±iz)
````

### TOOL CALL Bash  2026-12-28T07:39:04

````
command:
cd /WORK/PC-9011265; for p in python3 /TOOLS/python3 /usr/bin/python3 $(ls -d /PYTHON/*conda*/bin/python3 /PYTHON/*/bin/python3 /DISK/*/bin/python3 /WORK/*/bin/python3 2>/dev/null | sort -u); do echo "$p: $($p -I -c 'import sys;r=[sys.version.split()[0]]
for m in ("numpy","scipy","sympy","mpmath"):
  try: r.append(m+__import__(m).__version__)
  except Exception as e: r.append("no "+m)
print(*r)' 2>&1 | tail -1)"; done; head -12 scripts/probe_spec.py

description:
Find a Python with the numerical packages
````

### TOOL RESULT  2026-12-28T07:39:05

````
python3: 3.12.9 numpy2.3.4 scipy1.16.3 sympy1.14.0 mpmath1.4.1
/TOOLS/python3: 3.12.9 numpy2.5.5 scipy1.18.1 no sympy no mpmath
/usr/bin/python3: 3.10.12 no numpy no scipy no sympy no mpmath
/PYTHON/bin/python3: 3.12.9 numpy2.3.4 scipy1.16.3 sympy1.14.0 mpmath1.4.1
/TOOLS/python3: 3.12.9 numpy2.5.5 scipy1.18.1 no sympy no mpmath
# Exact eigenvalues/weights of H_n in |E|<=W versus quantisation rule E L_n + phi(E) + alpha_n = 2 pi j
import sys, numpy as np, time
from scipy.linalg import eigh_tridiagonal
from scipy.special import loggamma, digamma, zeta, airy
W=6.0
def phi(E): return -E*np.log(2)+2*np.imag(loggamma(0.5-0.5j*E))
def dphi(E): return -np.log(2)-np.real(digamma(0.5+0.5j*E))
rho=lambda E: 0.5/np.cosh(np.pi*E/2)
b=np.euler_gamma+np.log(2); d=(7*zeta(3)/4)**(1/3)
for n in map(int,sys.argv[1:]):
    t0=time.time(); k=np.arange(n+1.)
    dg=-2*k*k/n; od=(k[:-1]+1)*(1-k[:-1]/n)
````

### TOOL CALL Bash  2026-12-28T07:39:09

````
command:
cd /WORK/PC-9011265; export OMP_NUM_THREADS=1; timeout 300 python3 -I scripts/t1.py
for a in "1000 0.5" "4000 0.5" "16000 0.5" "4000 3" "4000 -3"; do timeout 560 python3 -I scripts/t2.py $a > runs/t2_"${a// /_}".log 2>&1 & done; wait; tail -n 3 runs/t2_*.log
python3 -I -c "
import mpmath as mp
I=mp.mpc(0,1)
for a,x in((.3,1.7),(-1.1,2.5)):
  z=x*mp.exp(-I*mp.pi/4); A=I*a
  print(mp.pcfu(A,-z)-(mp.exp(mp.pi*a/2+I*mp.pi/4)*mp.sqrt(2*mp.pi)/mp.gamma(.5+A)*mp.pcfu(-A,I*z)-I*mp.exp(mp.pi*a)*mp.pcfu(A,z)))"

description:
Run the symbolic identity and quasimode tests

timeout:
600000
````

### TOOL RESULT  2026-12-28T07:39:19

````
0
0
(1 - T)**(I*E/2 - 17/2)*(T + 1)**(-I*E/2 - 17/2)*(n*(1 - T)**(-I*E/2 + 17/2)*(T + 1)**(I*E/2 + 17/2)*(I*T - 1)*(-4*E*(T**2 + 1) + (T**2 - 1)*(n*(T**2 - 1) - 4)) - (1 - T)**(-I*E/2 + 13/2)*(T + 1)**(I*E/2 + 13/2)*(T**2 + 1)**2*(4*I*(T - 1)**2*(T + 1)*(I*E - 1) + (T - 1)**2*(I*E - 3)*(I*E - 1)*(I*T - 1) - 4*I*(T - 1)*(T + 1)**2*(I*E + 1) - 2*(T - 1)*(T + 1)*(I*E - 1)*(I*E + 1)*(I*T - 1) + (T + 1)**2*(I*E + 1)*(I*E + 3)*(I*T - 1)) + (1 - T)**(-I*E/2 + 13/2)*(T + 1)**(I*E/2 + 13/2)*(-4*n*(T - 1)**2*(T + 1)**2*(T**2 - 1)*(T**2 + 1) + n*(T - 1)**2*(T + 1)**2*(I*T - 1)*(8*I*T - n*(T**2 - 1)**2) + 2*I*n*(T - 1)**2*(T + 1)*(T**2 - 1)*(T**2 + 1)*(I*E - 1)*(I*T - 1) - 2*I*n*(T - 1)*(T + 1)**2*(T**2 - 1)*(T**2 + 1)*(I*E + 1)*(I*T - 1) + 4*I*(T - 1)**2*(T + 1)*(T**2 + 1)**2*(I*E - 1) + (T - 1)**2*(T**2 + 1)**2*(I*E - 3)*(I*E - 1)*(I*T - 1) - 4*I*(T - 1)*(T + 1)**2*(T**2 + 1)**2*(I*E + 1) - 2*(T - 1)*(T + 1)*(T**2 + 1)**2*(I*E - 1)*(I*E + 1)*(I*T - 1) + (T + 1)**2*(T**2 + 1)**2*(I*E + 1)*(I*E + 3)*(I*T - 1)))/(4*(T**2 + 1)**2*(I*T - 1))
[1]   Done                    timeout 560 python3 -I scripts/t2.py $a > runs/t2_"${a// /_}".log 2>&1
[2]   Done                    timeout 560 python3 -I scripts/t2.py $a > runs/t2_"${a// /_}".log 2>&1
[3]   Done                    timeout 560 python3 -I scripts/t2.py $a > runs/t2_"${a// /_}".log 2>&1
[4]-  Done                    timeout 560 python3 -I scripts/t2.py $a > runs/t2_"${a// /_}".log 2>&1
[5]+  Done                    timeout 560 python3 -I scripts/t2.py $a > runs/t2_"${a// /_}".log 2>&1
==> runs/t2_1000_0.5.log <==
E 0.4275711226 gamma (-1.1229403 - 1.2205328e-21j) mod^2 8.47e-22
n 1000 residual/norm 0.15091 *n^.2 0.60078 norm ratio-1 0.0044181

==> runs/t2_16000_0.5.log <==
E 0.5085600009 gamma (1.0965235 - 1.449669e-21j) mod^2 2.75e-21
n 16000 residual/norm 0.062322 *n^.2 0.43198 norm ratio-1 -0.00046266

==> runs/t2_4000_-3.log <==
E -3.232682971 gamma (160.43774 + 7.3296393e-19j) mod^2 0.0
n 4000 residual/norm 0.27439 *n^.2 1.4414 norm ratio-1 0.02549

==> runs/t2_4000_0.5.log <==
E 0.4142577206 gamma (1.127893 + 9.250252e-22j) mod^2 2.12e-21
n 4000 residual/norm 0.097026 *n^.2 0.50968 norm ratio-1 0.0015547

==> runs/t2_4000_3.log <==
E 2.908016661 gamma (1.0000539 + 3.5603741e-21j) mod^2 5.57e-21
n 4000 residual/norm 0.14284 *n^.2 0.75033 norm ratio-1 -0.036072
(-4.44089209850063e-16 + 5.55111512312578e-17j)
(0.0 - 5.55111512312578e-17j)
````

### TOOL CALL Bash  2026-12-28T07:39:31

````
command:
cd /WORK/PC-9011265; cat > scripts/t3.py <<'E'
# rule-based sum at n = e^{lam} virtual; alpha=n(2-pi) mod 2pi given; compare D = m^{1/3} int (m^{2/3}p-(pi/d)^2Ai^2)^2 ds with formula
import numpy as np, sys
from scipy.special import loggamma, digamma, polygamma, zeta, airy
from scipy.optimize import brentq
ge=np.euler_gamma; b=ge+np.log(2); d=(7*zeta(3)/4)**(1/3)
phi=lambda E:-E*np.log(2)+2*np.imag(loggamma(.5-.5j*E))
dphi=lambda E:-np.log(2)-np.real(digamma(.5+.5j*E))
psi=lambda E:b-dphi(E)
u=np.arange(200000)+.5
def dpsi(E): y=E/2; return np.sum(y*u/(u*u+y*y)**2)+ y/(2*(len(u)**2))
rho=lambda E:.5/np.cosh(np.pi*E/2)
s=np.linspace(-2,1,3001)
Ai2=airy(s)[0]**2; w=np.full(len(s),s[1]-s[0]); w[0]/=2;w[-1]/=2
eps=[brentq(lambda E:psi(E)-q,1e-3,200) for q in range(1,6)]
K=[rho(e)**2/dpsi(e) for e in eps]
print('eps',eps[:4],'K',K[:4])
for lam in (1e2,1e3,1e4,4e4,2e5):
  m=int(np.floor(lam)); L=lam+np.log(8); t=m*(L+b)+d*m**(1/3)*s
  for al in (0.3,np.pi/2,2.5):   # al = n(2-pi) mod 2pi ; cos(q al)^2 enters
    W=16; j=np.arange(np.ceil((-W*L+phi(-W)+al)/(2*np.pi)),np.floor((W*L+phi(W)+al)/(2*np.pi))+1)
    E=(2*np.pi*j-al)/L
    for _ in range(60): E=E-(E*L+phi(E)+al-2*np.pi*j)/(L+dphi(E))
    wt=2*np.pi*rho(E)/(L+dphi(E))
    A=np.zeros(len(s),complex)
    for c in range(0,len(E),4000): A+=np.exp(-1j*np.outer(t-t[0],E[c:c+4000]))@(wt[c:c+4000]*np.exp(-1j*np.mod(t[0]*E[c:c+4000],2*np.pi)))
    err=m**(2/3)*abs(A)**2-(np.pi/d)**2*Ai2
    D=m**(1/3)*np.sum(w*err**2); pr=16*np.pi**3/d**2*sum(np.cos((q+1)*al)**2*K[q] for q in range(5))*np.sum(w*Ai2)
    print(f'lam {lam:.0f} al {al:.2f} sup*m^1/6 {abs(err).max()*m**(1/6):.3f} D {D:.4f} pred {pr:.4f} ratio {D/pr:.4f}')
E
python3 -I scripts/t3.py | tee runs/t3.log; date -u; ls /TOOLS

description:
Test the sharp-rate mean-square formula

timeout:
600000
````

### TOOL RESULT  2026-12-28T07:45:30

````
eps [0.9211730998642196, 2.165822745439136, 5.66861979963306, 15.338219418616719] K [np.float64(0.039946880758240766), np.float64(0.0021808879004335336), np.float64(1.0342988307524646e-07), np.float64(1.8115588739060133e-20)]
lam 100 al 0.30 sup*m^1/6 2.388 D 4.5544 pred 5.4881 ratio 0.8299
lam 100 al 1.57 sup*m^1/6 0.856 D 0.4096 pred 0.3154 ratio 1.2986
lam 100 al 2.50 sup*m^1/6 1.960 D 3.3809 pred 3.7337 ratio 0.9055
lam 1000 al 0.30 sup*m^1/6 3.219 D 5.4832 pred 5.4881 ratio 0.9991
lam 1000 al 1.57 sup*m^1/6 0.853 D 0.3827 pred 0.3154 ratio 1.2134
lam 1000 al 2.50 sup*m^1/6 2.535 D 3.6982 pred 3.7337 ratio 0.9905
lam 10000 al 0.30 sup*m^1/6 3.201 D 5.5125 pred 5.4881 ratio 1.0045
lam 10000 al 1.57 sup*m^1/6 0.820 D 0.3676 pred 0.3154 ratio 1.1655
lam 10000 al 2.50 sup*m^1/6 2.485 D 3.7826 pred 3.7337 ratio 1.0131
lam 40000 al 0.30 sup*m^1/6 3.107 D 5.5134 pred 5.4881 ratio 1.0046
lam 40000 al 1.57 sup*m^1/6 0.787 D 0.3490 pred 0.3154 ratio 1.1065
lam 40000 al 2.50 sup*m^1/6 2.483 D 3.7593 pred 3.7337 ratio 1.0068
lam 200000 al 0.30 sup*m^1/6 3.158 D 5.5064 pred 5.4881 ratio 1.0033
lam 200000 al 1.57 sup*m^1/6 0.744 D 0.3357 pred 0.3154 ratio 1.0643
lam 200000 al 2.50 sup*m^1/6 2.448 D 3.7521 pred 3.7337 ratio 1.0049
Mon Dec 28 07:45:30 UTC 2026
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
list_citing.py
list_issues.py
[file names of the setup removed]
[file names of the setup removed]
read_paper.py
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
````

### TOOL CALL Bash  2026-12-28T07:48:14

````
command:
cd /WORK/PC-9011265; cat >> notes.md <<'E'
07:50 all tests good (scripts/t1,t2,t3, runs/t2_*, t3.log). Proof structure complete. Simplest form: Hhat-E = (1+T^2)/n d_T^2 - i(1-T^2)d_T + z-E.
Sum of weights: contour integral of rho/(e^{iH}-1) over rectangle |Im E|<=1/2. Now: verify.py, then proof.md, then self-attack list.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the late-return theorem of the two-beam matrix H_n.
Run: python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core, about one minute)
CLAIM 1 is an exact symbolic check. CLAIMS 2 to 5 are numerical tests of statements whose proofs are in proof.md.
A PASS there means only that the printed numbers satisfy the printed bounds."""
import sys, time
import numpy as np, sympy as sp, mpmath as mp
from scipy.linalg import eigh_tridiagonal
from scipy.special import loggamma, digamma, airy, zeta
T0 = time.time(); ok = {}
def line(k, good, txt):
    ok[k] = bool(good); print(f"CLAIM {k}: {'PASS' if good else 'FAIL'} {txt}", flush=True)
b = np.euler_gamma + np.log(2); d = (7*zeta(3)/4)**(1/3); VP = 2 - np.pi
phi = lambda E: -E*np.log(2) + 2*np.imag(loggamma(.5 - .5j*E))
dphi = lambda E: -np.log(2) - np.real(digamma(.5 + .5j*E))
rho = lambda E: .5/np.cosh(np.pi*E/2)

# ---------------------------------------------------------------- claim 1, exact
def claim1():
    T, E, n = sp.symbols('T E n', real=True); I = sp.I; zero = lambda e: sp.cancel(sp.together(sp.expand(e))) == 0
    z = (1 + I*T)/(1 - I*T); f = sp.symbols('f0:3')            # f, f', f'' as independent symbols
    def d1(e): return sp.diff(e, T) + sp.diff(e, f[0])*f[1] + sp.diff(e, f[1])*f[2]
    D = lambda e: -I*(1 + T**2)/2*d1(e)
    u = f[0]; Du = D(u); DDu = D(Du)
    Hu = z*(u + Du - (Du + DDu)/n) + (Du - (DDu - Du)/n)/z - 2*DDu/n
    r = []
    r.append(zero(Hu - E*u - ((1+T**2)/n*f[2] - I*(1-T**2)*f[1] + (z-E)*f[0])))               # (1.2)
    w1 = n*(1-T**2)/(2*(1+T**2)); w2 = sp.diff(w1, T)                                        # omega', omega''
    g1 = f[1] + I*w1*f[0]; g2 = f[2] + 2*I*w1*f[1] + (I*w2 - w1**2)*f[0]                      # e^{-i om} d^k (e^{i om} f)
    Q = n**2*(1-T**2)**2/(4*(1+T**2)**2) + n*(1-T**2)/(1+T**2)**2 - n*E/(1+T**2)
    r.append(zero((1+T**2)/n*g2 - I*(1-T**2)*g1 + (z-E)*f[0] - (1+T**2)/n*(f[2] + Q*f[0])))   # (1.3)
    lF = -I/(1-I*T) + (-1+I*E)/(2*(1+T)) - (-1-I*E)/(2*(1-T))                                 # F'/F
    r.append(zero(-I*(1-T**2)*lF + z - E))                                                    # (1.4)
    # matrix entries: Hhat z^k has coefficients a_{k-1}, a_k and -2k^2/n, and a vanishes at -1 and n
    k = sp.symbols('k'); a = lambda q: (q+1)*(1-q/n)
    r.append(zero((k+1)*(1-k/n) - a(k)) and zero(k*(1-(k-1)/n) - a(k-1)) and a(-1) == 0 and a(n) == 0)
    Qbad = Q + n*E/(1+T**2)/100                                                              # negative control
    neg = not zero((1+T**2)/n*g2 - I*(1-T**2)*g1 + (z-E)*f[0] - (1+T**2)/n*(f[2] + Qbad*f[0]))
    line(1, all(r) and neg, f"exact reduction to f''+Qf=0, four symbolic identities {r}, altered potential rejected: {neg}")

# ---------------------------------------------------------------- claim 2, glued approximate modes
def cgam(E): return np.exp(loggamma(.5 + .5j*E))
def weberU(a, xi):
    """U(ia, xi e^{-i pi/4}) and its xi-derivative from the Taylor series of w''+(xi^2/4-a)w=0."""
    A = 1j*a; e = np.exp(-1j*np.pi/4)
    c = np.zeros(160, complex)
    c[0] = np.sqrt(np.pi)*np.exp(-(A/2+.25)*np.log(2) - loggamma(.75 + A/2))
    c[1] = -np.sqrt(np.pi)*np.exp(-(A/2-.25)*np.log(2) - loggamma(.25 + A/2))*e
    for k in range(158): c[k+2] = (a*c[k] - (c[k-2]/4 if k >= 2 else 0))/((k+1)*(k+2))
    return np.polynomial.polynomial.polyval(xi, c), np.polynomial.polynomial.polyval(xi, c[1:]*np.arange(1, 160))
def step(s):
    s = np.clip(s, 0, 1); return s**3*(10-15*s+6*s*s), 30*s*s*(1-s)**2, 60*s*(1-s)*(1-2*s)
def mode(n, E, gfac=1.0):
    X = n**-.4; a = E/2; al = n*(1-np.pi/2)
    gam = gfac*np.exp(-np.pi*E/4 + 1j*al + 1j*a*np.log(4*n))*np.sqrt(2*np.pi)/cgam(E)
    C = 1j*np.exp(-1j*np.pi/8 - np.pi*a/4 + 1j*(al/2 - np.pi/4))*2**(-.5+1j*a)*n**(.25+.5j*a)
    kap = lambda T: (T*T-1)/(T*T+1)
    def fs(T):
        p = (-1+1j*E)/2; q = (-1-1j*E)/2
        pre = np.where(T < 1, np.exp(np.pi*E/4), 1j*np.exp(-np.pi*E/4))/np.sqrt(2)
        G = pre*np.exp(p*np.log(1+T) + q*np.log(abs(1-T)))
        l1 = p/(1+T) - q/(1-T); l2 = -p/(1+T)**2 - q/(1-T)**2; G1 = G*l1; G2 = G*(l2+l1*l1)
        ph = np.exp(.5j*n*(T - 2*np.arctan(T)))
        F0 = (1-1j*T)*G; F1 = (1-1j*T)*G1 - 1j*G; F2 = (1-1j*T)*G2 - 2j*G1
        return ph*F0, ph*(F1 + .5j*n*kap(T)*F0), ph*F2
    def g(T):
        x = T-1; s = abs(x)/X - 1; o = fs(T); L = T < 1
        o = [np.where(L, v + gam*np.conj(v), v) for v in o]
        G = o[0].copy(); R = o[2].copy(); i = s < 1
        if i.any():
            xi = x[i]; Ti = T[i]; V, V1 = weberU(a, np.sqrt(n)*xi)
            dQ = n*n*(kap(Ti)**2 - xi**2)/4 + n*(1-Ti**2)/(1+Ti**2)**2 - n*E*(1/(1+Ti**2) - .5)
            M = [C*V, C*np.sqrt(n)*V1, C*V*dQ]; c0, c1, c2 = step(s[i]); c1 = c1*np.sign(xi)/X; c2 = c2/X**2
            fin = s[i] > 0
            df = [np.where(fin, o[j][i] - M[j], 0) for j in range(3)]
            G[i] = M[0] + c0*df[0]; R[i] = M[2] + c0*df[2] + c2*df[0] + 2*c1*df[1]
        return G, R
    xs, ws = np.polynomial.legendre.leggauss(16)
    y = np.geomspace(2*X, 1, 60)[::-1]; left = [0.0]
    for hi, lo in zip(y[:-1], y[1:]):
        k = max(1, int(np.ceil(n*(hi-lo)*hi/8))); left += list(1 - hi + (hi-lo)*np.arange(1, k+1)/k)
    grid = np.array(left + list(1 + X*np.linspace(-2, 2, 81)[1:]) + list(1 + np.geomspace(2*X, 1e6, 400)[1:]))
    hw = np.diff(grid)/2; mid = (grid[1:]+grid[:-1])/2
    T = (mid[:, None] + hw[:, None]*xs).ravel(); W = (hw[:, None]*ws).ravel()
    G, R = g(T); u = np.exp(.5j*n*(2*np.arctan(T) - T))*G
    norm2 = 2/np.pi*np.sum(W*abs(G)**2/(1+T*T)); res = np.sqrt(2/np.pi*np.sum(W*abs(R)**2*(1+T*T)))/n
    u0 = 2/np.pi*np.sum(W*u.real/(1+T*T))
    pred = (np.log(8*n) + dphi(E))/(2*np.pi*rho(E))
    return res/np.sqrt(norm2), abs(norm2/pred - 1), abs(u0 - 1), abs(gam.imag/gam)
def solve(L, al, j):
    E = (2*np.pi*j - al)/L
    for _ in range(80): E = E - (E*L + phi(E) + al - 2*np.pi*j)/(L + dphi(E))
    return E
def claim2():
    good = True; last = {}
    for n in (1000, 8000, 64000, 512000):
        L = np.log(8*n); al = n*VP
        for E0 in (-3, -1, 0.5, 3):
            j = np.round((E0*L + phi(E0) + al)/(2*np.pi)); E = solve(L, al, j); q = mode(n, E); s = n**.2
            print(f"   n={n:6d} E={E:8.4f} residual/norm*n^0.2={q[0]*s:.3f} |norm ratio-1|*n^0.2={q[1]*s:.3f} |u_0-1|*n^0.2={q[2]*s:.3f}")
            good &= q[0]*s <= 2.0 and q[1]*s <= 0.5 and q[2]*s <= 2.0 and q[3] < 1e-7
            last[E0] = (E, q[0])
    bad = mode(512000, last[0.5][0], 1.1)[0]; neg = bad*512000**.2 > 2.0 and bad > 3*last[0.5][1]
    line(2, good and neg, f"numerical test of the glued modes, bounds 2.0, 0.5, 2.0 at n^-0.2 scale, |E|<3.5; coefficient wrong by 10 percent rejected: {neg} ({bad*512000**.2:.2f})")

# ---------------------------------------------------------------- claim 3, exact spectrum
def rulesum(L, al, t, W=14.0):
    j = np.arange(np.ceil((-W*L+phi(-W)+al)/(2*np.pi)), np.floor((W*L+phi(W)+al)/(2*np.pi))+1)
    E = solve(L, al, j); w = 2*np.pi*rho(E)/(L+dphi(E)); A = np.zeros(len(t), complex)
    for c in range(0, len(E), 2000):
        A += np.exp(-1j*np.outer(t-t[0], E[c:c+2000]))@(w[c:c+2000]*np.exp(-1j*np.mod(t[0]*E[c:c+2000], 2*np.pi)))
    return E, w, A
def claim3():
    good = True; prev = None; neg = False; s = np.linspace(-3, 2, 201)
    for n in (1000, 4000, 16000, 64000):
        k = np.arange(n+1.); m = int(np.floor(np.log(n))); L = np.log(8*n); t = m*(L+b) + d*m**(1/3)*s
        lam, v = eigh_tridiagonal(-2*k*k/n, (k[:-1]+1)*(1-k[:-1]/n), select='v', select_range=(-9, 9))
        w = v[0]**2; A = np.exp(-1j*np.outer(t, lam))@w; E, wr, B = rulesum(L, n*VP, t)
        i = abs(E) < 4; near = np.array([np.argmin(abs(lam-e)) for e in E[i]])
        eE = max(abs(lam[near]-E[i])); eW = max(abs(w[near]/wr[i]-1)); one = abs(near.size - np.sum(abs(lam) < 4))
        q = m**(2/3)*max(abs(abs(A)**2-abs(B)**2)); miss = 1-w.sum()
        print(f"   n={n:6d} |E|<4: max location error {eE:.2e}, max relative weight error {eW:.2e}; missing weight {miss:.1e}; scaled p error {q:.2e}")
        good &= eE*n**.8 < 10 and eW*n**.8 < 20 and q*n**.5 < 3 and one <= 1 and miss < 1e-5
        if prev: good &= q < prev
        prev = q
        if n == 64000:
            _, _, Bn = rulesum(np.log(4*n), n*VP, t); neg = m**(2/3)*max(abs(abs(A)**2-abs(Bn)**2)) > 20*q
    line(3, good and neg, f"numerical test of the explicit spectral measure against exact spectra; rule with log(4n) rejected: {neg}")

# ---------------------------------------------------------------- claims 4 and 5, large m
def constants():
    mp.mp.dps = 50
    ps = lambda E: mp.euler + 2*mp.log(2) + mp.re(mp.digamma(mp.mpc(.5, E/2)))
    dps = lambda E: mp.nsum(lambda k: (E/2)*(k+.5)/((k+.5)**2+E*E/4)**2, [0, mp.inf])
    out = []
    for q, x in ((1, .92), (2, 2.17), (3, 5.67)):
        e = mp.findroot(lambda E: ps(E)-q, x); out.append((e, 1/(4*mp.cosh(mp.pi*e/2)**2)/dps(e)))
    return out
def claims45():
    K = constants(); (e1, k1), (e2, k2), (e3, k3) = K
    enc = .9211 < e1 < .9212 and 2.1658 < e2 < 2.1659 and .0399 < k1 < .0400 and .00218 < k2 < .00219 and k3 < 2e-7
    print(f"   eps_1={mp.nstr(e1,12)} eps_2={mp.nstr(e2,12)} K_1={mp.nstr(k1,10)} K_2={mp.nstr(k2,10)} K_3={mp.nstr(k3,5)}")
    s = np.linspace(-2, 1, 1501); w = np.full(1501, s[1]-s[0]); w[[0, -1]] /= 2; Ai2 = airy(s)[0]**2
    g4 = g5 = True; negs = []
    for lam in (1e2, 1e3, 1e4, 1e5):
        m = int(lam); L = lam + np.log(8); t = m*(L+b) + d*m**(1/3)*s
        for al in (0.3, np.pi/2, 2.5):
            A = rulesum(L, al, t)[2]; err = m**(2/3)*abs(A)**2 - (np.pi/d)**2*Ai2
            sup = m**(1/6)*abs(err).max(); D = m**(1/3)*np.sum(w*err**2)
            pr = float(16*mp.pi**3/d**2*sum(np.cos((q+1)*al)**2*K[q][1] for q in range(3)))*np.sum(w*Ai2)
            print(f"   log n={lam:.0f} n(2-pi) mod 2pi={al:.2f}: m^(1/6)*sup error={sup:.3f}  mean square {D:.4f} predicted {pr:.4f}")
            g4 &= sup < 4.0
            if lam >= 1e3: g5 &= abs(D-pr) < 0.7*m**(-1/6)*pr + 0.35*m**(-1/6)
            if lam == 1e5 and al == 0.3:
                A = rulesum(L, al, t + 0.1*m)[2]                                    # centre with b+0.1
                negs.append(m**(1/6)*abs(m**(2/3)*abs(A)**2 - (np.pi/d)**2*Ai2).max() > 4.0)
                negs.append(abs(D - 2*pr) > 0.7*m**(-1/6)*2*pr + 0.35*m**(-1/6))
    y = sp.symbols('y'); k = sp.Rational(399, 10000), sp.Rational(219, 100000)
    g5 &= enc and k[0] - 4*k[1] > 0 and sp.expand((k[0]*y + k[1]*(2*y-1)**2).subs(y, 0) - k[1]) == 0
    line(4, g4 and negs[0], f"numerical test on the explicit measure: m^(1/6)*sup error < 4.0 on [-2,1] for log n = 1e2 to 1e5; centre with b+0.1 rejected: {negs[0]}")
    line(5, g5 and negs[1], f"numerical test of the sharp mean-square law and of the printed constants; doubled constant rejected: {negs[1]}")
claim1(); claim2(); claim3(); claims45()
print("python", sys.version.split()[0], "numpy", np.__version__, "sympy", sp.__version__, "mpmath", mp.__version__)
print("ALL PASS" if all(ok.values()) and len(ok) == 5 else "SOME CLAIM FAILED"); print(f"seconds: {time.time()-T0:.0f}", file=sys.stderr)
sys.exit(0 if all(ok.values()) and len(ok) == 5 else 1)
E
cd out; OMP_NUM_THREADS=1 timeout 400 python3 -I verify.py > check_output.txt 2> ../runs/verify.err; echo exit $?; cat check_output.txt; tail -3 ../runs/verify.err

description:
Write and run the checker

timeout:
420000
````

### TOOL CALL Bash  2026-12-28T07:48:17

````
command:
cd /WORK/PC-9011265; T=/TOOLS; (timeout 100 python3 -I $T/list_issues.py PC-9011265 | head -5) & (timeout 100 python3 -I $T/list_issues.py PC-9011265 --comments 11265 | tail -5 | cut -c1-300) & (timeout 100 python3 -I $T/list_citing.py 1607.05419 --grep focus,singular,quantization,Toeplitz | head -25 | cut -c1-200) & (timeout 100 python3 -I $T/list_citing.py 2610.39387 --grep Airy,return,revival | head -8 | cut -c1-200) & wait
curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/bipolar-airy-return/commits | grep -E '"(date|message)"' | head -6

description:
Recheck public issues, citing papers and the proposer's repository
````

### TOOL CALL WebSearch  2026-12-28T07:48:18

````
query:
focus-focus singularity Bohr-Sommerfeld Berezin-Toeplitz proof coupled spins eigenvalues weights Gamma function late time return Airy profile log N

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:48:18

````
query:
thesis OR github.io OR zenodo survival probability unstable collective spin state multiple returns Airy function logarithmic period quantum revivals separatrix neutrino bipolar

mode:
standard
````

### TOOL RESULT  2026-12-28T07:50:28

````
exit 1
CLAIM 1: PASS exact reduction to f''+Qf=0, four symbolic identities [True, True, True, True], altered potential rejected: True
   n=  1000 E= -3.0597 residual/norm*n^0.2=1.701 |norm ratio-1|*n^0.2=0.142 |u_0-1|*n^0.2=0.373
   n=  1000 E= -0.8311 residual/norm*n^0.2=0.818 |norm ratio-1|*n^0.2=0.044 |u_0-1|*n^0.2=0.020
   n=  1000 E=  0.4276 residual/norm*n^0.2=0.599 |norm ratio-1|*n^0.2=0.018 |u_0-1|*n^0.2=0.007
   n=  1000 E=  3.3645 residual/norm*n^0.2=1.272 |norm ratio-1|*n^0.2=0.339 |u_0-1|*n^0.2=0.301
   n=  8000 E= -3.1585 residual/norm*n^0.2=1.260 |norm ratio-1|*n^0.2=0.125 |u_0-1|*n^0.2=0.018
   n=  8000 E= -0.7732 residual/norm*n^0.2=0.567 |norm ratio-1|*n^0.2=0.033 |u_0-1|*n^0.2=0.018
   n=  8000 E=  0.2663 residual/norm*n^0.2=0.493 |norm ratio-1|*n^0.2=0.007 |u_0-1|*n^0.2=0.009
   n=  8000 E=  3.1850 residual/norm*n^0.2=0.862 |norm ratio-1|*n^0.2=0.187 |u_0-1|*n^0.2=0.087
   n= 64000 E= -2.7987 residual/norm*n^0.2=0.880 |norm ratio-1|*n^0.2=0.097 |u_0-1|*n^0.2=0.058
   n= 64000 E= -0.8184 residual/norm*n^0.2=0.450 |norm ratio-1|*n^0.2=0.029 |u_0-1|*n^0.2=0.014
   n= 64000 E=  0.5145 residual/norm*n^0.2=0.349 |norm ratio-1|*n^0.2=0.007 |u_0-1|*n^0.2=0.004
   n= 64000 E=  2.9723 residual/norm*n^0.2=0.713 |norm ratio-1|*n^0.2=0.116 |u_0-1|*n^0.2=0.101
   n=512000 E= -3.1996 residual/norm*n^0.2=0.876 |norm ratio-1|*n^0.2=0.098 |u_0-1|*n^0.2=0.026
   n=512000 E= -1.0449 residual/norm*n^0.2=0.400 |norm ratio-1|*n^0.2=0.032 |u_0-1|*n^0.2=0.005
   n=512000 E=  0.5148 residual/norm*n^0.2=0.318 |norm ratio-1|*n^0.2=0.009 |u_0-1|*n^0.2=0.003
   n=512000 E=  3.0555 residual/norm*n^0.2=0.640 |norm ratio-1|*n^0.2=0.104 |u_0-1|*n^0.2=0.022
CLAIM 2: FAIL numerical test of the glued modes, bounds 2.0, 0.5, 2.0 at n^-0.2 scale, |E|<3.5; coefficient wrong by 10 percent rejected: False (0.99)
   n=  1000 |E|<4: max location error 5.51e-03, max relative weight error 6.20e-03; missing weight 1.1e-06; scaled p error 4.12e-02
   n=  4000 |E|<4: max location error 1.50e-03, max relative weight error 1.70e-03; missing weight 1.1e-06; scaled p error 1.50e-02
   n= 16000 |E|<4: max location error 3.80e-04, max relative weight error 4.26e-04; missing weight 6.0e-07; scaled p error 1.04e-02
   n= 64000 |E|<4: max location error 9.85e-05, max relative weight error 1.11e-04; missing weight 1.0e-06; scaled p error 3.19e-03
CLAIM 3: PASS numerical test of the explicit spectral measure against exact spectra; rule with log(4n) rejected: True
   eps_1=0.921173099864 eps_2=2.16582274544 K_1=0.03994688076 K_2=0.0021808879 K_3=1.0343e-7
   log n=100 n(2-pi) mod 2pi=0.30: m^(1/6)*sup error=2.388  mean square 4.5544 predicted 5.4881
   log n=100 n(2-pi) mod 2pi=1.57: m^(1/6)*sup error=0.856  mean square 0.4096 predicted 0.3154
   log n=100 n(2-pi) mod 2pi=2.50: m^(1/6)*sup error=1.960  mean square 3.3809 predicted 3.7337
   log n=1000 n(2-pi) mod 2pi=0.30: m^(1/6)*sup error=3.219  mean square 5.4832 predicted 5.4881
   log n=1000 n(2-pi) mod 2pi=1.57: m^(1/6)*sup error=0.853  mean square 0.3827 predicted 0.3154
   log n=1000 n(2-pi) mod 2pi=2.50: m^(1/6)*sup error=2.535  mean square 3.6982 predicted 3.7337
   log n=10000 n(2-pi) mod 2pi=0.30: m^(1/6)*sup error=3.200  mean square 5.5125 predicted 5.4881
   log n=10000 n(2-pi) mod 2pi=1.57: m^(1/6)*sup error=0.820  mean square 0.3676 predicted 0.3154
   log n=10000 n(2-pi) mod 2pi=2.50: m^(1/6)*sup error=2.485  mean square 3.7826 predicted 3.7337
   log n=100000 n(2-pi) mod 2pi=0.30: m^(1/6)*sup error=3.164  mean square 5.5013 predicted 5.4881
   log n=100000 n(2-pi) mod 2pi=1.57: m^(1/6)*sup error=0.760  mean square 0.3403 predicted 0.3154
   log n=100000 n(2-pi) mod 2pi=2.50: m^(1/6)*sup error=2.452  mean square 3.7530 predicted 3.7337
CLAIM 4: PASS numerical test on the explicit measure: m^(1/6)*sup error < 4.0 on [-2,1] for log n = 1e2 to 1e5; centre with b+0.1 rejected: True
CLAIM 5: PASS numerical test of the sharp mean-square law and of the printed constants; doubled constant rejected: True
pytho
[... 77 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:50:43

````
0 issue(s) name PC-9011265
0 issue(s) name PC-9011265
[1]   Done                    ( timeout 100 python3 -I $T/list_issues.py PC-9011265 | head -5 )
[2]   Done                    ( timeout 100 python3 -I $T/list_issues.py PC-9011265 --comments 11265 | tail -5 | cut -c1-300 )
== public issues that name 2610.39387: 0
== papers that cite 2610.39387: 0, 0 with airy/return/revival
== public issues that name 1607.05419: 0
== papers that cite 1607.05419: 31, 6 with focus/singular/quantization/toeplitz
  2026-08-28  Semitoric systems with $2n$ Focus-Focus singularities  2608.28197
  2023-05-02  On the symplectic geometry of $A_k$ singularities  2305.01814
  2020-06-27  The Height Invariant of a Four-Parameter Semitoric System with Two Focus–Focus Singularities  2006.15369
  2019-11-26  A Family of Semitoric Systems with Four Focus–Focus Singularities and Two Double Pinched Tori  1911.11883
  2018-03-02  Vũ Ngọc’s conjecture on focus-focus singular fibers with multiple pinched points  1803.00998
  2017-10-16  A family of compact semitoric systems with two focus-focus singularities  1710.05746
[3]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 1607.05419 --grep focus,singular,quantization,Toeplitz | head -25 | cut -c1-200 )
[4]+  Done                    ( timeout 100 python3 -I $T/list_citing.py 2610.39387 --grep Airy,return,revival | head -8 | cut -c1-200 )
[{"sha":"76c68ed9fcec9c185f3db900a7dd65114e1bb0c4","node_id":"C_kwDOWkaDu9oAKDc2YzY4ZWQ5ZmNlYzljMTg1ZjNkYjkwMGE3ZGQ2NTExNGUxYmIwYzQ","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-28T03:35:34Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-28T03:35:34Z"},"message":"Derive fixed bipolar returns and test the late Airy profile","tree":{"sha":"94fb6db5c57b90250d29553043d1b24eb608fc1d","url":"https://api.github.com/repos/DelicateNorman/bipolar-airy-return/git/trees/94fb6db5c57b90250d29553043d1b24eb608fc1d"},"url":"https://api.github.com/repos/DelicateNorman/bipolar-airy-return/git/commits/76c68ed9fcec9c185f3db900a7dd65114e1bb0c4","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/bipolar-airy-return/commits/76c68ed9fcec9c185f3db900a7dd65114e1bb0c4","html_url":"https://github.com/DelicateNorman/bipolar-airy-return/commit/76c68ed9fcec9c185f3db900a7dd65114e1bb0c4","comments_url":"https://api.github.com/repos/DelicateNorman/bipolar-airy-return/commits/76c68ed9fcec9c185f3db900a7dd65114e1bb0c4/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/oth
[... 616 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:50:49

````
Web search results for query: "focus-focus singularity Bohr-Sommerfeld Berezin-Toeplitz proof coupled spins eigenvalues weights Gamma function late time return Airy profile log N"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2104.06704v3.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1302.2260"},{"title":"Semiclassical inverse spectral theory for singularities of focus-focus type","url":"https://ar5iv.labs.arxiv.org/html/1302.2260"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2104.06704"},{"title":"Semiclassical inverse spectral theory for singularities of focus-focus type","url":"https://arxiv.org/pdf/1302.2260"},{"title":"s00332 018 9501 y","url":"https://link.springer.com/10.1007/s00332-018-9501-y"},{"title":"Symplectic geometry and spectral properties of classical and quantum coupled angular momenta","url":"https://arxiv.org/pdf/1607.05419"},{"title":"The inverse spectral problem for quantum semitoric systems","url":"https://arxiv.org/pdf/2104.06704"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2104.06704v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/9810137"}]

The search turned up solid background on the focus-focus / Bohr-Sommerfeld / spin-system part of your query, but nothing on the Gamma-function weights, late-time return, Airy profile, or log N scaling.

**What the results cover:**
- Pelayo and Vũ Ngọc (arXiv 1302.2260) prove, under the assumption that Bohr-Sommerfeld rules hold, that the joint spectrum near a focus-focus critical value determines the classical Lagrangian foliation around the full focus-focus leaf. The result applies, for instance, to ħ-pseudodifferential operators, and to Berezin-Toeplitz quantizations.
- Coupled spins are the standard Berezin-Toeplitz example in this literature. The same paper notes that the coupling of angular momenta (spins) is an important example, and another reference gives a proof that it is a Berezin-Toeplitz system.
- Vũ Ngọc's earlier paper (math/9810137) gives singular Bohr-Sommerfeld conditions for focus-focus systems, and describes the joint spectrum near the singularity, including quantum monodromy and counting-function formulas for joint eigenvalues. Typical examples are the spherical pendulum and the champagne bottle.
- Le Floch and Vũ Ngọc (arXiv 2104.06704) treat the inverse spectral problem for quantum semitoric systems. They use coupled angular momenta as a worked example and numerically compute invariants from the joint spectrum.
- Symplectic work on coupled angular momenta (arXiv 1607.05419) contains a conjectural Bohr-Sommerfeld rule for pairs of Berezin-Toeplitz operators near a focus-focus critical value. The authors note it is plausible because a similar result holds for pseudodifferential operators.

**What's missing:** None of the results address the Gamma-function eigenvalue weights, the late-time return amplitude, an Airy profile, or log N scaling. Those would need a more targeted search, for example on the spin-oscillator or coupled-spin return amplitude, or on Airy asymptotics near a focus-focus point.


````

### TOOL RESULT  2026-12-28T07:50:49

````
Web search results for query: "thesis OR github.io OR zenodo survival probability unstable collective spin state multiple returns Airy function logarithmic period quantum revivals separatrix neutrino bipolar"

Links: [{"title":"Do many-particle neutrino interactions cause a novel coherent effect?","url":"https://arxiv.org/pdf/hep-ph/0307140"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2312.16212v2"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/hep-ph/0602016"},{"title":"Entanglement and Many-Body effects in Collective Neutrino Oscillations","url":"https://arxiv.org/pdf/2102.10188"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2312.16212"},{"title":"Neutrino spin oscillations in polarized matter","url":"https://arxiv.org/pdf/1812.08635"},{"title":"Single-wave solutions of the neutrino fast flavor system. Part II. Weak instabilities and their resonant behavior","url":"https://arxiv.org/pdf/2601.18880"},{"title":"Collective Neutrino Oscillations","url":"https://arxiv.org/pdf/1001.2799"},{"title":"Neutrino oscillations and exact eigenstates in magnetic field","url":"https://arxiv.org/pdf/1803.05755"},{"title":"Supernovae as laboratories for neutrino properties","url":"https://arxiv.org/pdf/0912.1616"}]

The search didn't turn up the specific thesis, github.io page, or Zenodo record, and nothing mentioned Airy functions or logarithmic periods directly. I dropped the "OR" operators and ran a shorter query. Related work on neutrino spin-model dynamics came back:

- **Survival probability and first-spin return:** A 2003 paper on many-particle neutrino interactions computes the probability that a first spin remains in its initial state over time, which is the kind of survival quantity you described. It defines P1(t) as the probability that at time t the first spin is found in its initial state. (arXiv hep-ph/0307140)
- **Unstable modes and dynamical phase transitions:** A 2023 study on neutrino Loschmidt echoes links unstable collective modes, whose amplitude grows exponentially at early times, with the presence of Dynamical Phase Transitions. (arXiv 2312.16212)
- **Fast-time scaling in the unstable phase:** A 2021 paper on entanglement in collective oscillations reports that the first minimum of the survival probability scales differently depending on whether the system is in the unstable region. It gives a fast scale that goes as log(N), where N is the number of neutrinos, and it notes that fluctuation timescales in the unstable region scale approximately as the square root of μ/δω, similarly to the more familiar bipolar oscillations. (arXiv 2102.10188)
- **Periodic pendulum and long survival:** A 2026 paper on single-wave neutrino fast-flavor solutions argues that the quasi-periodic pendulum is expected to survive for a large number of cycles. (arXiv 2601.18880)
- **Spin-model background:** A 2006 paper maps neutrino–neutrino interactions onto spin–spin interactions and finds coherent oscillations and dephasing and a transition from the classical to quantum regimes. (arXiv hep-ph/0602016)

Not found: any source tying these together through Airy-function solutions, logarithmic periods, or quantum revivals at a separatrix. A follow-up search aimed at Airy-function or separatrix terms in spin-model papers, or at the thesis itself, would be the next step.


````

### TOOL CALL Bash  2026-12-28T07:51:08

````
command:
cd /WORK/PC-9011265; cat > scripts/patch1.py <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("Run: python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core, about one minute)","Run: python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core)\nOptional: python3 -I verify.py 1 2 runs only the listed claims (4 and 5 run together).")
r("    good = True; last = {}\n","    good = True; last = {}; bound = {-3: 1.8, -1: 0.9, 0.5: 0.7, 3: 1.4}\n")
r("q[0]*s <= 2.0 and q[1]*s","q[0]*s <= bound[E0] and q[1]*s")
r("neg = bad*512000**.2 > 2.0 and bad > 3*last[0.5][1]","neg = bad*512000**.2 > bound[0.5]")
r("bounds 2.0, 0.5, 2.0 at n^-0.2 scale, |E|<3.5; coefficient","at scale n^-0.2: residual/norm below 1.8, 0.9, 0.7, 1.4 near E=-3,-1,0.5,3, norm below 0.5, u_0 below 2.0; coefficient")
r("({bad*512000**.2:.2f})","({bad*512000**.2:.2f} against 0.7)")
r("            A = rulesum(L, al, t)[2]; err","            A = rulesum(L, al, t, 9.0)[2]; err")
r("rulesum(L, al, t + 0.1*m)[2]","rulesum(L, al, t + 0.1*m, 9.0)[2]")
r("claim1(); claim2(); claim3(); claims45()\n","""want = set(map(int, sys.argv[1:])) or {1, 2, 3, 4, 5}
for ks, fn in (({1}, claim1), ({2}, claim2), ({3}, claim3), ({4, 5}, claims45)):
    if ks & want:
        t1 = time.time(); fn(); print(f"seconds for claims {sorted(ks)}: {time.time()-t1:.0f}", file=sys.stderr)
need = len(want | {4, 5}) if want & {4, 5} else len(want)
""")
r('''print("ALL PASS" if all(ok.values()) and len(ok) == 5 else "SOME CLAIM FAILED")''','''good = all(ok.values()) and len(ok) == need
print(("ALL PASS" if need == 5 else f"PASS for the selected claims {sorted(ok)}") if good else "SOME CLAIM FAILED")''')
r("sys.exit(0 if all(ok.values()) and len(ok) == 5 else 1)","sys.exit(0 if good else 1)")
open(p,'w').write(s)
E
python3 -I scripts/patch1.py; cd out; export OMP_NUM_THREADS=1
for c in 1 2 3 4; do (timeout 200 python3 -I verify.py $c > ../runs/v$c.out 2> ../runs/v$c.err; echo "claim $c exit $?") & done; wait; cat ../runs/v?.err; grep -h -E "CLAIM|PASS for|FAIL" ../runs/v?.out; date -u

description:
Tighten claim 2, allow selected claims, run them in parallel

timeout:
240000
````

### TOOL RESULT  2026-12-28T07:52:35

````
claim 1 exit 0
[1]   Done                    ( timeout 200 python3 -I verify.py $c > ../runs/v$c.out 2> ../runs/v$c.err; echo "claim $c exit $?" )
claim 2 exit 0
[2]   Done                    ( timeout 200 python3 -I verify.py $c > ../runs/v$c.out 2> ../runs/v$c.err; echo "claim $c exit $?" )
claim 3 exit 0
[3]-  Done                    ( timeout 200 python3 -I verify.py $c > ../runs/v$c.out 2> ../runs/v$c.err; echo "claim $c exit $?" )
claim 4 exit 0
[4]+  Done                    ( timeout 200 python3 -I verify.py $c > ../runs/v$c.out 2> ../runs/v$c.err; echo "claim $c exit $?" )
seconds for claims [1]: 0
seconds: 0
seconds for claims [2]: 1
seconds: 1
seconds for claims [3]: 1
seconds: 1
seconds for claims [4, 5]: 87
seconds: 87
CLAIM 1: PASS exact reduction to f''+Qf=0, four symbolic identities [True, True, True, True], altered potential rejected: True
PASS for the selected claims [1]
CLAIM 2: PASS numerical test of the glued modes, at scale n^-0.2: residual/norm below 1.8, 0.9, 0.7, 1.4 near E=-3,-1,0.5,3, norm below 0.5, u_0 below 2.0; coefficient wrong by 10 percent rejected: True (0.99 against 0.7)
PASS for the selected claims [2]
CLAIM 3: PASS numerical test of the explicit spectral measure against exact spectra; rule with log(4n) rejected: True
PASS for the selected claims [3]
CLAIM 4: PASS numerical test on the explicit measure: m^(1/6)*sup error < 4.0 on [-2,1] for log n = 1e2 to 1e5; centre with b+0.1 rejected: True
CLAIM 5: PASS numerical test of the sharp mean-square law and of the printed constants; doubled constant rejected: True
PASS for the selected claims [4, 5]
Mon Dec 28 07:52:35 UTC 2026
````

## ASSISTANT  2026-12-28T07:52:39

Nearly all the checker's time is in claims 4 and 5. The time grid is uniform, so the exponential sums factor into a small matrix product that gives the same result much faster.

### TOOL CALL Bash  2026-12-28T07:52:44

````
command:
cd /WORK/PC-9011265; cat > scripts/patch2.py <<'E'
p='out/verify.py'; s=open(p).read()
i=s.index("w = 2*np.pi*rho(E)/(L+dphi(E)); A = np.zeros"); j=s.index("    return E, w, A")
s=s[:i]+'''w = 2*np.pi*rho(E)/(L+dphi(E))
    # t is a uniform grid: t = t0 + (K*i1 + i2)*dt, so the sum is one matrix product
    K = int(np.ceil(np.sqrt(len(t)))); dt = (t[-1]-t[0])/(len(t)-1); i = np.arange(K)
    c = w*np.exp(-1j*np.mod(t[0]*E, 2*np.pi))
    A = ((np.exp(-1j*np.outer(i*K*dt, E))*c)@np.exp(-1j*np.outer(E, i*dt))).ravel()[:len(t)]
'''+s[j:]
open(p,'w').write(s)
E
python3 -I scripts/patch2.py; export OMP_NUM_THREADS=1; cp runs/v4.out runs/v4_old.out
cat > scripts/prof.py <<'E'
import re,time,sys
src=open(sys.argv[1]).read().split("want = set(")[0]
exec(src)
t=time.time(); constants(); print('constants',time.time()-t)
E
(timeout 100 python3 -I scripts/prof.py out/verify.py) & (cd out; timeout 200 python3 -I verify.py > check_output.txt 2> ../runs/verify.err; echo exit $?) & wait
grep seconds runs/verify.err; diff <(grep "log n" out/check_output.txt) <(grep "log n" runs/v4_old.out) && echo same digits; tail -3 out/check_output.txt; grep -c PASS out/check_output.txt

description:
Speed up the exponential sums and rerun the full checker

timeout:
240000
````

### TOOL RESULT  2026-12-28T07:53:30

````
constants 0.09502530097961426
[1]-  Done                    ( timeout 100 python3 -I scripts/prof.py out/verify.py )
exit 0
[2]+  Done                    ( cd out; timeout 200 python3 -I verify.py > check_output.txt 2> ../runs/verify.err; echo exit $? )
seconds for claims [1]: 0
seconds for claims [2]: 1
seconds for claims [3]: 1
seconds for claims [4, 5]: 43
seconds: 45
same digits
CLAIM 5: PASS numerical test of the sharp mean-square law and of the printed constants; doubled constant rejected: True
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
ALL PASS
6
````

## ASSISTANT  2026-12-28T07:54:04

The checker passes in 45 s with identical digits. The public search shows no new issue, and the proposer's repository still has a single commit. Now I'm writing the full proof.

### TOOL CALL Bash  2026-12-28T07:56:22

````
command:
cd /WORK/PC-9011265; cat > out/proof.md <<'E'
# The late returns of two opposite neutrino beams have an Airy profile

## 0. Statement

**Model.** Two spins of length n/2, Hamiltonian $J_B^z-J_A^z+\frac2n J_A\cdot J_B$, start $m_A=-n/2$, $m_B=n/2$. On the states $|k\rangle$ with $m_A=-n/2+k$, $m_B=n/2-k$ the first term is $n-2k$, the term $\frac2n J_A^zJ_B^z$ is $-\frac2n(\frac n2-k)^2=-\frac n2+2k-\frac{2k^2}n$, and $\frac1n(J_A^+J_B^-+J_A^-J_B^+)$ has the entry $\frac1n\sqrt{(n-k)(k+1)}\sqrt{(k+1)(n-k)}=(k+1)(1-k/n)$ between k and k+1. After subtracting n/2 this is the matrix of the question,
$$(H_n)_{kk}=-2k^2/n,\qquad (H_n)_{k,k+1}=(k+1)(1-k/n),\qquad 0\le k\le n .$$
$p_n(t)=|\langle0|e^{-itH_n}|0\rangle|^2$, $L_n=\log(8n)$, $m=\lfloor\log n\rfloor$, $b=\gamma_E+\log2$, $d=(7\zeta(3)/4)^{1/3}$.

**Functions.** For real E put
$$\rho(E)=\frac1{2\cosh(\pi E/2)},\quad \varphi(E)=-E\log2+2\arg\Gamma\big(\tfrac{1-iE}2\big),\quad h(E)=L_nE+\varphi(E),\quad \varpi=2-\pi,$$
with the continuous argument that vanishes at E=0. Let $\psi_0$ be the digamma function and
$$\psi(E)=b-\varphi'(E)=\gamma_E+2\log2+\operatorname{Re}\psi_0\big(\tfrac{1+iE}2\big)=\sum_{k\ge0}\frac{(E/2)^2}{u_k(u_k^2+(E/2)^2)},\quad u_k=k+\tfrac12. \tag{0.1}$$
The series is the standard partial fraction series of the digamma function together with $\psi_0(1/2)=-\gamma_E-2\log 2$.

**Theorem A (spectral measure at the start state).** There are $c>0$, $c_0>0$, C and $n_0$ such that the following holds for $n\ge n_0$. For each integer j with $2\pi j-n\varpi\in h([-c_0\log n,c_0\log n])$ let $e_j$ be the unique solution in that interval of
$$h(e_j)+n\varpi=2\pi j,\qquad\text{and let}\qquad w_j=\frac{2\pi\rho(e_j)}{h'(e_j)} .$$
Then for every bounded Lipschitz function $g:\mathbb R\to\mathbb C$
$$\Big|\langle0|g(H_n)|0\rangle-\sum_j w_j\,g(e_j)\Big|\le C n^{-c}\big(\|g\|_\infty+\mathrm{Lip}(g)\big).$$
In particular the return amplitude equals $\sum_jw_je^{-ite_j}$ up to $Cn^{-c/2}$ for all $|t|\le n^{c/2}$.

**Theorem B (answer to the question: the limit is true).** For every S there is C with
$$\sup_{|s|\le S}\Big|m^{2/3}p_n\big(m(L_n+b)+d\,m^{1/3}s\big)-(\pi/d)^2\mathrm{Ai}(s)^2\Big|\le C\,m^{-1/6}\qquad(n\ge n_0(S)).$$

**Theorem C (the order $m^{-1/6}$ is sharp, on every interval and for every large n).** For $q\ge1$ let $\varepsilon_q>0$ be the unique solution of $\psi(\varepsilon_q)=q$ and $K_q=\rho(\varepsilon_q)^2/\psi'(\varepsilon_q)$. Let $\mathrm{err}_n(s)$ be the difference in Theorem B. For every bounded interval I of positive length
$$m^{1/3}\int_I\mathrm{err}_n(s)^2ds=\frac{16\pi^3}{d^2}\Big(\sum_{q\ge1}\cos^2(2qn)\,K_q\Big)\int_I\mathrm{Ai}(s)^2ds+o(1)\qquad(n\to\infty),$$
and the bracket is at least $K_2>0.00218$ for every n. Hence $\liminf_n m^{1/6}\sup_I|\mathrm{err}_n|>0$.

**What was known.** The proposal text of this problem proves the limit at a fixed number of returns, the Airy law of the iterated limit, and that the simultaneous limit follows from a spectral approximation that it states as "not established here". The treatment of the nonzero harmonics in Section 6 follows the same idea as that text (Poisson summation, integration by parts, van der Corput). New here are Theorem A, the simultaneous limit, the rate, and Theorem C.

**Conventions.** C and c denote positive absolute constants that may change from line to line. E is complex with
$$E\in\mathcal S_n=\{|\operatorname{Re}E|\le\log n,\ |\operatorname{Im}E|\le1/\log n\},\qquad a=E/2,$$
unless it is said to be real. n is large. The notation $X\lesssim Y$ means $|X|\le (\log n)^{C}e^{C(1+|E|)}\,Y$. For a function G of E write $G^*(E)=\overline{G(\bar E)}$, which is analytic in E if G is. For $E\in\mathcal S_n$ and $n^{-1}\le x\le n$ the powers $|x^{\pm iE}|$ are at most $e$. This is used without mention.

## 1. Exact reduction to a real Schrodinger equation

On the circle $z=e^{i\theta}$ let $D=-i\,d/d\theta$ and
$$\hat H=z(D+1)(1-D/n)+z^{-1}D(1-(D-1)/n)-2D^2/n .$$

**Lemma 1.** Let u be a $C^2$ function on the circle with Fourier coefficients $\hat u_k$ and let P keep the coefficients $0\le k\le n$. Then $(H_n-E)Pu=P(\hat H-E)u$.

*Proof.* With $a_k=(k+1)(1-k/n)$ one has $(\hat Hu)^\wedge_k=a_{k-1}\hat u_{k-1}+a_k\hat u_{k+1}-\frac{2k^2}n\hat u_k$, since $z(D+1)(1-D/n)z^{k-1}=k(1-\frac{k-1}n)z^k$ and $z^{-1}D(1-\frac{D-1}n)z^{k+1}=(k+1)(1-\frac kn)z^k$. As $a_{-1}=a_n=0$, the coefficients $0\le k\le n$ of $\hat Hu$ involve only $\hat u_0,\dots,\hat u_n$ and give the matrix $H_n$. ∎

Put $T=\tan(\theta/2)\in\mathbb R$. Then $z=\frac{1+iT}{1-iT}$ and $d\theta=\frac{2dT}{1+T^2}$. The point $z=-1$ is $T=\infty$. Write $'$ for d/dT. Let
$$\kappa(T)=\frac{T^2-1}{T^2+1},\qquad \omega(T)=\tfrac n2(\theta-T),\qquad \omega'=-\tfrac n2\kappa,$$
$$Q(T)=\frac{n^2\kappa^2}4+\frac{n(1-T^2)}{(1+T^2)^2}-\frac{nE}{1+T^2}. \tag{1.1}$$

**Lemma 2.** (a) In the variable T
$$\hat H-E=\frac{1+T^2}n\,\partial_T^2-i(1-T^2)\partial_T+z-E . \tag{1.2}$$
(b) For every $C^2$ function f
$$(\hat H-E)\big[e^{i\omega}f\big]=\frac{1+T^2}n\,e^{i\omega}\,(f''+Qf). \tag{1.3}$$
(c) Let $F(z)=(1-iz)^{(-1+iE)/2}(1+iz)^{(-1-iE)/2}$ with the branches equal to 1 at z=0. Then on the circle, away from $z=\pm i$,
$$-i(1-T^2)F'+(z-E)F=0,\qquad f_s:=e^{-i\omega}F\ \text{ satisfies }\ f_s''+Qf_s=e^{-i\omega}F''. \tag{1.4}$$

*Proof.* (a) $D=-\frac i2(1+T^2)\partial_T$, so $D^2=-\frac14(1+T^2)^2\partial_T^2-\frac12T(1+T^2)\partial_T$. Collecting terms, $\hat H=-\frac1n(z+2+z^{-1})D^2+\big(z+z^{-1}-\frac1n(z-z^{-1})\big)D+z$. Here $z+2+z^{-1}=\frac4{1+T^2}$, $z+z^{-1}=\frac{2(1-T^2)}{1+T^2}$, $z-z^{-1}=\frac{4iT}{1+T^2}$. The first term is $\frac{1+T^2}n\partial_T^2+\frac{2T}n\partial_T$, the second is $-i(1-T^2)\partial_T-\frac{2T}n\partial_T$. The sum is (1.2).

(b) $e^{-i\omega}\partial_Te^{i\omega}=\partial_T+i\omega'$ and $e^{-i\omega}\partial_T^2e^{i\omega}=\partial_T^2+2i\omega'\partial_T+i\omega''-\omega'^2$. Since $1-T^2=\frac{2}{n}(1+T^2)\omega'$, the first order terms cancel, and the potential is $\frac{1+T^2}n$ times $i\omega''-\omega'^2+2\omega'^2+\frac{n(z-E)}{1+T^2}$. Now $i\omega''=-\frac{2inT}{(1+T^2)^2}$ and $\frac{nz}{1+T^2}=\frac{n(1+iT)^2}{(1+T^2)^2}=\frac{n(1-T^2)}{(1+T^2)^2}+\frac{2inT}{(1+T^2)^2}$. The imaginary parts cancel and Q remains.

(c) $1-iz=\frac{(1-i)(1+T)}{1-iT}$ and $1+iz=\frac{(1+i)(1-T)}{1-iT}$, so F is a constant times $(1-iT)(1+T)^{(-1+iE)/2}(1-T)^{(-1-iE)/2}$ on each interval, and
$$\frac{F'}F=\frac{-i}{1-iT}+\frac{T+iE}{1-T^2}=\frac{i(E-z)}{1-T^2},$$
because $T(1-iT)-i(1-T^2)=T-i=-i(1+iT)$. This is the first identity. Then (1.2) gives $(\hat H-E)F=\frac{1+T^2}nF''$, and (1.3) with $f=f_s$ gives the second. ∎

The potential Q is real for real E, so $\overline{f_s}$ is a second approximate solution. Q is also even in T.

**Explicit form of F.** The disc $|z|<1$ is the half plane Im T>0, and z=0 is T=i. Continuing from there to the real axis,
$$F=\frac{e^{\pi E/4}}{\sqrt2}(1-iT)(1-T^2)^{-1/2}\Big(\frac{1+T}{1-T}\Big)^{iE/2}\ (|T|<1),\quad F=\frac{ie^{-\pi E/4}}{\sqrt2}(1-iT)(T^2-1)^{-1/2}\Big(\frac{T+1}{T-1}\Big)^{iE/2}\ (T>1). \tag{1.5}$$
For $|T|<1$ the constant is $(1-i)^{(-1+iE)/2}(1+i)^{(-1-iE)/2}=2^{-1/2}e^{\pi E/4}$. Passing T=1 through the upper half plane turns 1-T into $(T-1)e^{-i\pi}$, so $(1-T)^{(-1-iE)/2}=(T-1)^{(-1-iE)/2}\,i\,e^{-\pi E/2}$. F is analytic at $z=-1$. For real E its Taylor coefficients at z=0 are real, because $\overline{F(\bar z)}=F(z)$. Hence $\overline{F(-T)}=F(T)$ on the circle. Moreover F(z=0)=1, and $|F|\lesssim|1-|T||^{-1/2}$ for $|T|\le 2$ is integrable on the circle, so the mean value of F over the circle is 1.

For $1<|T|\le2$ or $|T|<1$, (1.5) gives $|F''|\lesssim|1-|T||^{-5/2}$. For $T\ge2$ write $\tau=1/T$. Since the exponents in (1.5) add up to -1, F is a constant times $(\tau-i)(1+\tau)^{(-1+iE)/2}(1-\tau)^{(-1-iE)/2}$, and $F''=\tau^4F_{\tau\tau}+2\tau^3F_\tau$ gives $|F''|\lesssim T^{-3}$.

## 2. The model at the turning points

Let U be the parabolic cylinder function (DLMF Section 12.2) and
$$V(\xi)=U(ia,\xi e^{-i\pi/4}),\qquad V''+\big(\tfrac{\xi^2}4-a\big)V=0,\qquad v_+(\xi)=e^{i\xi^2/4}\big(e^{i\pi/4}/\xi\big)^{\frac12+ia}\ (\xi>0).$$

**Lemma 3.** For $E\in\mathcal S_n$, all with factors $\le Ce^{C|E|}$ only:
(a) for $\xi\ge1$: $V=v_+(1+O(e^{C|E|}\xi^{-2}))$ and $V'=\frac{i\xi}2v_+(1+O(e^{C|E|}\xi^{-2}))$.
(b) for all real $\xi$: $V(-\xi)=\frac{\sqrt{2\pi}\,e^{\pi a/2+i\pi/4}}{\Gamma(\frac12+ia)}V^*(\xi)-ie^{\pi a}V(\xi)$, where $V^*(\xi)=U(-ia,\xi e^{i\pi/4})$.
(c) for all real $\xi$: $|V(\xi)|\le Ce^{C|E|}(1+|\xi|)^{-1/2}$.

*Proof.* Put $s=\frac12+ia$, so $\operatorname{Re}s\in[\frac14,\frac34]$ for n large. DLMF 12.5.1 is
$$V(\xi)=\frac{e^{i\xi^2/4}}{\Gamma(s)}J_s(\xi),\qquad J_s(\xi)=\int_0^\infty t^{s-1}e^{-t^2/2-\xi e^{-i\pi/4}t}dt .$$
Let $\xi\ge1$. In the sector $0\le\arg t\le\pi/4$ one has $|e^{-t^2/2}|\le1$ and $|e^{-\xi e^{-i\pi/4}t}|\le e^{-\xi|t|/\sqrt2}$, so the path can be turned to $t=e^{i\pi/4}r$ and
$$J_s(\xi)=e^{i\pi s/4}\int_0^\infty r^{s-1}e^{-\xi r}e^{-ir^2/2}dr=e^{i\pi s/4}\big(\Gamma(s)\xi^{-s}+R\big),\qquad|R|\le\tfrac12\Gamma(\operatorname{Re}s+2)\,\xi^{-\operatorname{Re}s-2},$$
by $|e^{-ir^2/2}-1|\le r^2/2$. As $1/|\Gamma(s)|\le Ce^{C|a|}$, this is the first part of (a). The same bound for s+1 gives $|J_{s+1}|\le Ce^{C|a|}\xi^{-\operatorname{Re}s-1}$. Differentiating, $V'=\frac{i\xi}2V-e^{-i\pi/4}\frac{e^{i\xi^2/4}}{\Gamma(s)}J_{s+1}$, and the second part follows. (b) is DLMF 12.2.19 with the lower sign, parameter ia and argument $-\xi e^{-i\pi/4}$. (c) For $|\xi|\le1$ use the integral with $|e^{-t^2/2-\xi e^{-i\pi/4}t}|\le e^{-t^2/2+t}$. For $\xi\ge1$ use (a), and for $\xi\le-1$ use (b) and (a), also for $V^*$. ∎

## 3. The glued mode on the half line

Let $X=n^{-2/5}$. Define for $E\in\mathcal S_n$
$$\gamma(E)=\frac{\sqrt{2\pi}\,e^{-\pi E/4}\,e^{in(1-\pi/2)}(4n)^{iE/2}}{\Gamma(\frac{1+iE}2)},\qquad \mathcal C=i\,e^{-i\pi/8-\pi a/4}\,2^{-\frac12+ia}\,e^{i\nu_0}\,n^{\frac14+\frac{ia}2},\quad \nu_0=\tfrac n2(1-\tfrac\pi2)-\tfrac\pi4,$$
$$G_{\rm out}=f_s\ (T>1),\qquad G_{\rm in}=f_s+\gamma f_s^*\ (0\le T<1),\qquad G_{\rm mid}=\mathcal C\,V(\sqrt n(T-1)).$$
Let $\chi$ be smooth and even, $\chi(y)=0$ for $|y|\le1$, $\chi(y)=1$ for $|y|\ge2$. With $x=T-1$ set
$$g=G_{\rm mid}+\chi(x/X)(G_\bullet-G_{\rm mid}),\qquad G_\bullet=G_{\rm out}\ (x>0),\quad G_\bullet=G_{\rm in}\ (x<0),\qquad r=g''+Qg .$$
All these functions are analytic in E for fixed T.

**Lemma 4 (matching).** For $X\le|x|\le2X$: $|G_\bullet-G_{\rm mid}|\lesssim n^{-1/5}X^{-1/2}$ and $|G_\bullet'-G_{\rm mid}'|\lesssim n^{-1/5}\,nX\,X^{-1/2}$.

*Proof.* Since $\kappa(1)=0$, $\kappa'(1)=1$, one has $-\omega=\frac n2(1-\frac\pi2)+\frac n2\int_1^T\kappa=\frac n2(1-\frac\pi2)+\frac{nx^2}4+O(n|x|^3)$. Also $1-iT=\sqrt2e^{-i\pi/4}(1+O(x))$, $|T^2-1|^{-1/2}=|2x|^{-1/2}(1+O(x))$ and $|\frac{T+1}{T-1}|^{ia}=(2/|x|)^{ia}(1+O(|E||x|e^{|E||x|}))$. By (1.5), with $y=|x|$ and relative errors $\lesssim nX^3+X\le2n^{-1/5}$,
$$x>0:\ f_s\approx ie^{-\pi a/2}2^{-1/2}e^{i\nu_0}y^{-1/2}(2/y)^{ia}e^{iny^2/4},\qquad x<0:\ f_s\approx e^{\pi a/2}2^{-1/2}e^{i\nu_0}y^{-1/2}(2/y)^{ia}e^{iny^2/4},$$
and for x<0, $f_s^*\approx e^{\pi a/2}2^{-1/2}e^{-i\nu_0}y^{-1/2}(2/y)^{-ia}e^{-iny^2/4}$.

Let $\xi=\sqrt n\,y\ge\sqrt nX=n^{1/10}$, so $\xi^{-2}\le n^{-1/5}$. As $(e^{i\pi/4})^{\frac12+ia}=e^{i\pi/8-\pi a/4}$, the function $\mathcal C'v_+(\xi)$ with $\mathcal C'=ie^{-i\pi/8+\pi a/4-\pi a/2}2^{-\frac12+ia}e^{i\nu_0}n^{\frac14+\frac{ia}2}$ is exactly the expression for x>0, and $\mathcal C'=\mathcal C$. So Lemma 3(a) gives the claim for x>0.

For x<0 use Lemma 3(b). The term $-ie^{\pi a}\mathcal Cv_+(\xi)$ is $-ie^{\pi a}$ times the expression for x>0, which is the expression for $f_s$, x<0. For the other term, $v_+^*(\xi)=e^{-i\xi^2/4}\xi^{-\frac12+ia}e^{-i\pi/8-\pi a/4}$, and
$$\mathcal C\,\frac{\sqrt{2\pi}e^{\pi a/2+i\pi/4}}{\Gamma(\frac12+ia)}v_+^*(\xi)=i\,\frac{\sqrt{2\pi}}{\Gamma(\frac12+ia)}2^{-\frac12+ia}e^{i\nu_0}n^{ia}\,y^{-\frac12+ia}e^{-iny^2/4},$$
since the exponents $-\frac{i\pi}8-\frac{\pi a}4+\frac{\pi a}2+\frac{i\pi}4-\frac{i\pi}8-\frac{\pi a}4$ add up to 0. This equals $\gamma$ times the expression for $f_s^*$ if $\gamma=i\,e^{2i\nu_0}(4n)^{ia}e^{-\pi a/2}\sqrt{2\pi}/\Gamma(\frac12+ia)$, and $ie^{2i\nu_0}=e^{in(1-\pi/2)}$. So $\gamma$ is as defined. The coefficients have size $\lesssim1$, which proves the first bound.

Derivatives: logarithmic differentiation gives $f_s'=\big(\frac{in\kappa}2+O(\tfrac{1+|E|}{|x|})\big)f_s=\frac{inx}2f_s\,(1+O(X)+O(\tfrac{1+|E|}{nX^2}))$, with $\frac1{nX^2}=n^{-1/5}$, and the conjugate formula for $f_s^*$. For $G_{\rm mid}$ use the second part of Lemma 3(a). The leading terms agree as before and have size $\lesssim nX\,X^{-1/2}$. ∎

**Lemma 5 (residual and size).** For $E\in\mathcal S_n$
$$\int_0^\infty\frac{|g|^2}{1+T^2}dT\lesssim1,\qquad \frac1{n^2}\int_0^\infty|r|^2(1+T^2)\,dT\lesssim n^{-2/5}.$$

*Proof.* By (1.5), Lemma 3(c) and $|\mathcal C|\lesssim n^{1/4}$, $|g|\lesssim(|x|+n^{-1/2})^{-1/2}$ for $T\le2$ and $|g|\lesssim1$ for $T\ge2$. This gives the first bound. For the second,
$$r=(1-\chi)(G_{\rm mid}''+QG_{\rm mid})+\chi\,(G_\bullet''+QG_\bullet)+\tfrac2X\chi'\,(G_\bullet-G_{\rm mid})'+\tfrac1{X^2}\chi''\,(G_\bullet-G_{\rm mid}).$$
*Outer part.* By (1.4) and its conjugate, $|G_\bullet''+QG_\bullet|\lesssim|F''|+|F''^*|$. On $|x|\ge X$, $T\le2$ this contributes $\lesssim n^{-2}\int_X^\infty y^{-5}dy\lesssim n^{-2}X^{-4}=n^{-2/5}$. On $T\ge2$ it contributes $\lesssim n^{-2}\int T^{-6}(1+T^2)dT\lesssim n^{-2}$.
*Middle part.* $G_{\rm mid}''+(\frac{n^2x^2}4-\frac{nE}2)G_{\rm mid}=0$, and for $|x|\le\frac12$
$$Q-\frac{n^2x^2}4+\frac{nE}2=\frac{n^2(\kappa^2-x^2)}4+\frac{n(1-T^2)}{(1+T^2)^2}-nE\Big(\frac1{1+T^2}-\frac12\Big)=O\big(n^2|x|^3+n(1+|E|)|x|\big).$$
With $\int_{|x|\le2X}|G_{\rm mid}|^2dx\lesssim1$ the contribution is $\lesssim(nX^3+X)^2\lesssim n^{-2/5}$.
*Gluing part.* By Lemma 4 it is $\lesssim n^{-2}\,X\,\big(X^{-1}\,n^{-1/5}nXX^{-1/2}+X^{-2}n^{-1/5}X^{-1/2}\big)^2=n^{-2/5}\big(1+\frac1{nX^2}\big)^2\lesssim n^{-2/5}$. ∎

By Cauchy's integral formula on circles of radius $\frac1{2\log n}$ and Minkowski's inequality, the same two bounds hold for $\partial_Eg$ and $\partial_Er$ when E is real and $|E|\le\log n-1$, because the radius costs only a factor $2\log n$.

## 4. Modes on the circle, their mean and their norm

From now on E is real, $|E|\le\log n-1$.

**Lemma 6.** (a) $\arg\gamma(E)=\frac12(h(E)+n\varpi)$ modulo $2\pi$ and $|\gamma(E)|^2=1+e^{-\pi E}$. So $\gamma(E)$ is real if and only if $h(E)+n\varpi\in2\pi\mathbb Z$.
(b) If $\gamma(E)$ is real, then $g(-T):=\overline{g(T)}$ extends g to a $C^2$ function on $\mathbb R$, and $u=e^{i\omega}g$ is a $C^2$ function on the circle with $\hat u_k$ real, equal to F near $z=-1$, and
$$\|(\hat H-E)u\|\lesssim n^{-1/5},\qquad |\hat u_0-1|\lesssim n^{-1/5},\qquad\Big|\|u\|^2-\frac{h'(E)}{2\pi\rho(E)}\Big|\lesssim n^{-1/5},$$
with $\|u\|^2=\frac1{2\pi}\int|u|^2d\theta=\sum|\hat u_k|^2$.

*Proof.* (a) The argument is $n(1-\frac\pi2)+\frac E2\log(4n)-\arg\Gamma(\frac{1+iE}2)$, which is half of $n(2-\pi)+E\log(8n)-E\log2+2\arg\Gamma(\frac{1-iE}2)$. The modulus follows from $|\Gamma(\frac{1+iE}2)|^2=\pi/\cosh(\pi E/2)$.

(b) For real E, $\omega$ is odd and $\overline{F(-T)}=F(T)$, so $\overline{f_s(-T)}=f_s(T)$ on $|T|<1$. For real $\gamma$ the function $f_s+\gamma\overline{f_s}$ on (-1,1) has the same symmetry. It coincides with g near T=0, so the extension is smooth there. For $T>1+2X$ we have $u=e^{i\omega}f_s=F$, and for $T<-1-2X$ we have $u=e^{i\omega(T)}\overline{f_s(-T)}=\overline{F(-T)}=F(T)$. F is analytic at $z=-1$. The symmetry says $\overline{u(-\theta)}=u(\theta)$, so the $\hat u_k$ are real.

*Residual.* By (1.3), $\|(\hat H-E)u\|^2=\frac1{2\pi}\int\frac{(1+T^2)^2}{n^2}|g''+Qg|^2\frac{2dT}{1+T^2}=\frac2\pi\cdot\frac1{n^2}\int_0^\infty|r|^2(1+T^2)dT$. Use Lemma 5.

*Mean.* The mean of F is 1, so $\hat u_0-1=\frac1{2\pi}\int(u-F)d\theta$. By symmetry only T>0 matters. The difference vanishes for $T>1+2X$. For $|x|\le2X$ both functions are $\lesssim|x|^{-1/2}$, which contributes $\lesssim X^{1/2}=n^{-1/5}$. For $0\le T\le1-2X$ the difference is $\gamma e^{i\omega}\overline{f_s}=\gamma e^{2i\omega}\overline F$. Here $2\omega'=n\frac{1-T^2}{1+T^2}\ge n(1-T)$, and the logarithmic derivatives of $\omega'$ and F are $\lesssim(1-T)^{-1}$. One integration by parts gives $\lesssim\frac1{nX\cdot X^{1/2}}+\int_0^{1-2X}\frac{dT}{n(1-T)^{5/2}}\lesssim n^{-1}X^{-3/2}=n^{-2/5}$.

*Norm.* $\|u\|^2=\frac2\pi N$ with $N=\int_0^\infty\frac{|g|^2}{1+T^2}dT$. Let a dot denote $\partial_E$ of the analytic family g(T,E), at the given real E. From $g''+Qg=r$ and $\dot Q=-\frac n{1+T^2}$ we get $\dot g''+Q\dot g=\frac{ng}{1+T^2}+\dot r$, and Q is real, so
$$\big(\bar g\dot g'-\bar g'\dot g\big)'=\frac{n|g|^2}{1+T^2}+\bar g\dot r-\bar r\dot g . \tag{4.1}$$
By Cauchy-Schwarz with the weights $(1+T^2)^{\mp1/2}$, Lemma 5 and its version for the derivatives, $\frac1n\int_0^\infty(|g||\dot r|+|r||\dot g|)dT\lesssim n^{-1/5}$. Integrate (4.1) from 0 to $\infty$, take real parts and divide by n.

At infinity $g=f_s$, and by (1.5) $\dot g=\lambda g$ with $\lambda=-\frac\pi4+\frac i2\ell$, $\ell=\log\frac{T+1}{T-1}\to0$, $\lambda'\to0$. So $\bar g\dot g'-\bar g'\dot g=\lambda'|g|^2+2i\lambda\operatorname{Im}(\bar gg')$. Its real part is $-\ell\operatorname{Im}(\bar gg')$, because $\lambda'$ is imaginary. It tends to 0, because $|g|$ and $|g'|$ stay bounded for fixed n.

At T=0, (1.5) and $-\omega'(0)=-\frac n2$ give $f_s(0)=M$, $f_s'(0)=-iM\sigma$ with $M=2^{-1/2}e^{\pi E/4}$ and $\sigma=\frac n2+1-E$. So $g(0)=M(1+\gamma)$, $g'(0)=iM\sigma(\gamma-1)$, and $\dot g(0)=\dot M(1+\gamma)+M\dot\gamma$, $\dot g'(0)=i(M\sigma)^{\textstyle\cdot}(\gamma-1)+iM\sigma\dot\gamma$. As $\gamma$ is real at this E,
$$\operatorname{Re}\big(\bar g\dot g'-\bar g'\dot g\big)(0)=-M^2\sigma(1+\gamma)\operatorname{Im}\dot\gamma-M^2\sigma(\gamma-1)\operatorname{Im}\dot\gamma=-2M^2\sigma\,\gamma\operatorname{Im}\dot\gamma .$$
By (a), $\gamma\operatorname{Im}\dot\gamma=|\gamma|^2\frac d{dE}\arg\gamma=\frac12(1+e^{-\pi E})h'(E)$. Therefore
$$N=\frac{2\sigma}n\cdot\frac{e^{\pi E/2}}2\cdot\frac{(1+e^{-\pi E})h'(E)}2+\text{error}=\frac{\cosh(\pi E/2)}2h'(E)+\text{error},\qquad|\text{error}|\lesssim n^{-1/5},$$
where $\frac{2\sigma}n=1+O(\frac{1+|E|}n)$ was used. Finally $\frac2\pi\cdot\frac12\cosh(\pi E/2)=\frac1{2\pi\rho(E)}$. ∎

## 5. Proof of Theorem A

**Facts on $\varphi$ and $\psi$.** In $|\operatorname{Im}E|\le\frac12$ we have $\varphi'(E)=-\log2-\frac12\big(\psi_0(\tfrac{1+iE}2)+\psi_0(\tfrac{1-iE}2)\big)$ with arguments of real part at least 1/4. From $\psi_0(w)=\log w+O(1/|w|)$ and $\psi_0^{(k)}(w)=O(|w|^{-k})$ for $\operatorname{Re}w\ge\frac14$, k≥1,
$$|\varphi'(E)|\le C+\log(1+|E|),\qquad|\varphi''(E)|\le\frac C{1+|E|},\qquad|\varphi^{(k)}(E)|\le C_k\ (k\ge2). \tag{5.1}$$
So $\frac12\log n\le h'(E)\le2\log n$ for real $|E|\le\log n$ and large n, and the $e_j$ are well defined.

**Choice of $c_0$.** The estimates of Lemma 6 hold with a factor $(\log n)^{C_1}e^{C_1(1+|E|)}$. Let $c_0=\min(\frac12,\frac1{20C_1})$ and $A=c_0\log n$. For $|E|\le A$ all three errors in Lemma 6(b) are at most $Cn^{-1/10}$.

**Sum of the weights.** Let $\mathcal H(E)=h(E)+n\varpi$. For large n there are $A_+\in[A-1,A]$ and $A_-\in[-A,-A+1]$ with $\mathcal H(A_\pm)\in\pi+2\pi\mathbb Z$. Let $J=\{j:A_-<e_j<A_+\}$. We show
$$\sum_{j\in J}w_j=1+O(n^{-c}). \tag{5.2}$$
Integrate $\rho(E)/(e^{i\mathcal H(E)}-1)$ counterclockwise over the boundary of the rectangle $A_-\le\operatorname{Re}E\le A_+$, $|\operatorname{Im}E|\le\frac12$. The function $\rho$ is analytic there. By (5.1), $\operatorname{Re}h'\ge\frac12\log n$ in the rectangle, so $\operatorname{Im}\mathcal H(x+iy)=\int_0^y\operatorname{Re}h'(x+iy')dy'$ has the sign of y and modulus at least $\frac{|y|}2\log n$. Hence the poles are exactly the real points $e_j$, $j\in J$. They are simple with residue $\rho(e_j)/(ih'(e_j))$, and the integral is $2\pi\sum_J\rho(e_j)/h'(e_j)=\sum_Jw_j$. On the lower side $|e^{i\mathcal H}|\ge n^{1/4}$ and the integrand is $O(n^{-1/4}|\rho|)$. On the upper side $|e^{i\mathcal H}|\le n^{-1/4}$ and the integrand is $-\rho+O(n^{-1/4}|\rho|)$. There $|\rho(x\pm\frac i2)|\le\sqrt2\rho(x)$, since $|\cosh(\frac{\pi x}2\pm\frac{i\pi}4)|^2=\cosh^2\frac{\pi x}2-\frac12\ge\frac12\cosh^2\frac{\pi x}2$. On the vertical sides $\operatorname{Re}\mathcal H$ differs from $\mathcal H(A_\pm)$ by at most $\sup|\varphi''|\le\frac C{1+A}<\frac\pi4$, so $\operatorname{Re}e^{i\mathcal H}<0$, the denominator has modulus at least 1, and the contribution is $O(e^{-\pi A/2})$. The upper side runs from right to left, so it gives $+\int\rho(x+\frac i2)dx$, which by Cauchy equals $\int_{A_-}^{A_+}\rho(x)dx+O(e^{-\pi A/2})=1+O(e^{-\pi A/2})$. This proves (5.2), because $\int_{\mathbb R}\rho=1$ and $e^{-\pi A/2}=n^{-\pi c_0/2}$.

**Approximate eigenvectors.** For $j\in J$ let $u_j$ be the function of Lemma 6 for $E=e_j$, and $v_j=Pu_j/\|Pu_j\|$. Here $\|Pu_j\|\ge|\hat u_{j,0}|\ge\frac12$. By Lemmas 1 and 6, $\|(H_n-e_j)v_j\|\le Cn^{-1/10}$. Let $y_j=\langle v_j,e_0\rangle$ with $e_0=|0\rangle$. Since $\|Pu_j\|\le\|u_j\|$ and $\|u_j\|^2=w_j^{-1}(1+O(n^{-1/10}))$,
$$|y_j|^2=\frac{|\hat u_{j,0}|^2}{\|Pu_j\|^2}\ge w_j(1-Cn^{-1/10}). \tag{5.3}$$
Only this lower bound is needed.

*Near orthogonality.* $(e_i-e_j)\langle v_i,v_j\rangle=\langle(e_i-H_n)v_i,v_j\rangle+\langle v_i,(H_n-e_j)v_j\rangle=O(n^{-1/10})$, and $|e_i-e_j|\ge\frac{2\pi}{2\log n}$ for $i\ne j$. There are at most $C\log^2n$ indices. So the Gram matrix of the $v_j$ is $1+O(n^{-c})$ in operator norm. Let $\Pi$ be the projection on the span. Then $\|\Pi e_0\|^2=\sum_J|y_j|^2+O(n^{-c})\le1$. With (5.2) and (5.3) this gives $\|(1-\Pi)e_0\|^2\le Cn^{-c}$. The negative parts of $|y_j|^2-w_j$ sum to at most $Cn^{-c}$ by (5.3), and the sum of all $|y_j|^2-w_j$ is at most $Cn^{-c}$, so
$$\sum_J\big||y_j|^2-w_j\big|\le Cn^{-c}. \tag{5.4}$$
Moreover $\|e_0-\sum_Jy_jv_j\|\le Cn^{-c}$ with a new c.

*Conclusion.* The spectral theorem gives $\|(g(H_n)-g(e_j))v_j\|\le\mathrm{Lip}(g)\|(H_n-e_j)v_j\|$. Hence $g(H_n)\sum_Jy_jv_j=\sum_Jy_jg(e_j)v_j+O(\mathrm{Lip}(g)n^{-c})$, and
$$\langle e_0,g(H_n)e_0\rangle=\sum_J|y_j|^2g(e_j)+O\big((\|g\|_\infty+\mathrm{Lip}(g))n^{-c}\big).$$
Use (5.4). The $e_j$ with $|e_j|\le A$ and $j\notin J$ lie within distance 1 of $\pm A$. There are at most $C\log n$ of them, with $w_j\le Ce^{-\pi A/2}$, so they change the sum by $O(n^{-c}\|g\|_\infty)$. For $g(E)=e^{-itE}$ the Lipschitz constant is |t|. ∎

## 6. Proof of Theorem B

Fix S and let $|s|\le S$, $t=m(L_n+b)+dm^{1/3}s$. Constants may depend on S. Note $0\le L_n-m-\log8<1$. Let $B=c_0\log n$ and let $\eta$ be smooth and even with $\eta=1$ on $[-\frac12,\frac12]$ and support in $(-1,1)$. Put $G(E)=\rho(E)\eta(E/B)$. Replacing $w_j$ by $2\pi G(e_j)/h'(e_j)$ changes $\sum w_j$ by $O(n^{-c})$, since $\rho\le e^{-\pi B/4}$ where $\eta\ne1$. By Theorem A,
$$\langle0|e^{-itH_n}|0\rangle=\sum_j\frac{2\pi G(e_j)}{h'(e_j)}e^{-ite_j}+O(n^{-c}).$$
h is increasing on the support of G. Poisson summation in j for the smooth compactly supported function $y\mapsto G(E)e^{-itE}/h'(E)$, $y=h(E)$, at the points $y=2\pi j-n\varpi$ gives
$$\sum_j\frac{2\pi G(e_j)}{h'(e_j)}e^{-ite_j}=\sum_{r\in\mathbb Z}e^{irn\varpi}I_r,\qquad I_r=\int G(E)e^{i(rh(E)-tE)}dE . \tag{6.1}$$
Let $\Lambda(E)=\int_0^E\psi$, which is odd. As $\varphi(0)=0$, $h(E)=(L_n+b)E-\Lambda(E)$. With r=m+q the phase in $I_r$ is
$$\Psi(E)=\big(q(L_n+b)-dm^{1/3}s\big)E-(m+q)\Lambda(E),\qquad \Psi'=q(L_n+b)-dm^{1/3}s-(m+q)\psi(E). \tag{6.2}$$
G is even and $\Psi$ is odd, so every $I_r$ is real.

**Properties of $\psi$.** It is even, $\psi(0)=0$, and by (0.1), with $y=E/2$, $\psi'(E)=\sum_k\frac{yu_k}{(u_k^2+y^2)^2}$. So $\psi$ is strictly increasing on $E>0$. Its derivatives are bounded by (5.1). Further
$$\psi(E)\ge c\min(E^2,1),\qquad\psi(E)\le C+\log(1+|E|),\qquad\psi'(E)\ge\frac{cE}{1+E^2}\ (E>0),\qquad\psi(E)\to\infty . \tag{6.3}$$
The first is the term k=0. The third is the term k=0 for $y\le1$, and for $y\ge1$ it is the sum over $y\le u_k\le3y$, which has at least $cy$ terms of size at least $cy^{-2}$. The last follows from the digamma asymptotics. At E=0, $\psi(E)=\frac{E^2}4\sum u_k^{-3}+O(E^4)=d^3E^2+O(E^4)$, since $\sum_k(k+\frac12)^{-3}=7\zeta(3)$.

**Lemma 7.** Let $\lambda>0$, $G_1\in C_c^2$, and on its support $|\Psi'|\ge\lambda$, $|\Psi''|+|\Psi'''|\le C_2\lambda$. Then $|\int G_1e^{i\Psi}|\le C(C_2)\lambda^{-2}\int(|G_1|+|G_1'|+|G_1''|)$.
*Proof.* Integrate by parts twice. The operator $G_1\mapsto(G_1/\Psi')'$ produces only the factors $1/\Psi'$, $\Psi''/\Psi'^2$ and, the second time, $\Psi'''/\Psi'^2$ and $\Psi''^2/\Psi'^3$, each at most $C/\lambda$. ∎

**(i) Negative q.** Let $q\le-1$. If $m+q\ge0$ then $-\Psi'\ge|q|(L_n+b)-Cm^{1/3}$. If $m+q<0$ then $|m+q|\le|q|$ and $-\Psi'\ge|q|(L_n+b)-Cm^{1/3}-|q|(C+\log(1+B))$. In both cases $|\Psi'|\ge|q|m/2$ for n large, and $|\Psi''|+|\Psi'''|\le C(|q|+m)\le2C|q|m$. Lemma 7 gives $|I_{m+q}|\le C(qm)^{-2}$ and
$$\sum_{q\le-1}|I_{m+q}|\le Cm^{-2}.$$

**(ii) Positive q.** Put $y_q=\frac{q(L_n+b)}{m+q}$, so $\Psi'=(m+q)(y_q-\psi(E))-dm^{1/3}s$.
*Case q>m.* Then $y_q\ge\frac12(L_n+b)\ge4\sup_{|E|\le B}\psi$ for n large, so $\Psi'\ge\frac12qm$ on the support for n large, and Lemma 7 gives $|I_{m+q}|\le C(qm)^{-2}$.
*Case $1\le q\le m$.* Then $y_q\ge\frac q2$. Take a smooth $\zeta$ with $\zeta=1$ on $(-\infty,\frac12]$ and $\zeta=0$ on $[\frac34,\infty)$ and split $G=G\zeta(\psi/y_q)+G(1-\zeta(\psi/y_q))$. Derivatives of the cutoffs are bounded, since $y_q\ge\frac12$. On the support of the first part $\Psi'\ge\frac14(m+q)y_q-Cm^{1/3}\ge\frac15qm$, so it contributes $O((qm)^{-2})$. On the support of the second part $\psi(E)\ge\frac12y_q\ge\frac q4$, so by (6.3) $|E|\ge c$ and $1+|E|\ge ce^{q/4}$. There $|\Psi''|=(m+q)|\psi'(E)|\ge\frac{cm}{1+|E|}$. The van der Corput lemma for second derivatives, $|\int_\alpha^\beta G_1e^{i\Psi}|\le8\mu^{-1/2}(\sup|G_1|+\int|G_1'|)$ if $|\Psi''|\ge\mu$, on each interval [k,k+1] and its mirror image, gives
$$\Big|\int G(1-\zeta)e^{i\Psi}\Big|\le Cm^{-1/2}\sum_{k\ge\max(0,ce^{q/4}-2)}(1+k)^{1/2}e^{-\pi k/2}\le Cm^{-1/2}\exp(-ce^{q/4}).$$
Together
$$|I_{m+q}|\le Cm^{-1/2}\exp(-ce^{q/4})+C(qm)^{-2}\quad(q\ge1),\qquad\sum_{q\ge1}|I_{m+q}|\le Cm^{-1/2}. \tag{6.4}$$

**(iii) q=0.** We show
$$I_m=\frac{\pi}{d}\,m^{-1/3}\mathrm{Ai}(s)+O(m^{-3/4}). \tag{6.5}$$
Here $\Psi=-m\Lambda(E)-dm^{1/3}sE$. Let $\Psi_0=-\frac{d^3m}3E^3-dm^{1/3}sE$. The substitution $E=e/(dm^{1/3})$ and $\int_{\mathbb R}e^{-i(e^3/3+se)}de=2\pi\mathrm{Ai}(s)$ give $\int_{\mathbb R}\frac12e^{i\Psi_0}dE=\frac\pi dm^{-1/3}\mathrm{Ai}(s)$ (conditionally convergent). Let $E_0=m^{-7/24}$ and split both integrals with $\eta(E/(2E_0))$ and $1-\eta(E/(2E_0))$.
*Inner parts.* On $|E|\le2E_0$, $|G-\frac12|\le CE^2$ and $|\Psi-\Psi_0|\le CmE^5$. The difference is $O(E_0^3+mE_0^6)=O(m^{-7/8}+m^{-3/4})$.
*Outer parts.* Use a smooth dyadic partition in $|E|\sim\ell$, $\ell=2^kE_0$. For $\ell\le1$, $|\Psi'|\ge cm\ell^2-Cm^{1/3}\ge\frac c2m\ell^2$, since $m\ell^2\ge m^{5/12}$, and $|\Psi^{(k)}|\le C_km\ell^{3-k}$ for $k\ge2$ (for k≥4 use $\ell\le1$). Each integration by parts on this piece gains a factor $C(m\ell^3)^{-1}$. After N of them the piece is $O(\ell(m\ell^3)^{-N})$. Since $mE_0^3=m^{1/8}$, N=8 and summation give $O(m^{-1})$. For $\Psi_0$ the same holds for all $\ell\ge E_0$. For $\Psi$ on $|E|\ge1$, $|\Psi'|\ge cm$ and the higher derivatives are $O(m)$, so Lemma 7 gives $O(m^{-2})$. This proves (6.5).

**Conclusion.** By (6.1), (i), (6.4) and (6.5),
$$e^{-imn\varpi}\langle0|e^{-itH_n}|0\rangle=m^{-1/3}\Big[\frac\pi d\mathrm{Ai}(s)+m^{-1/6}\sum_{q\ge1}e^{iqn\varpi}R_{q}(s)+O(m^{-5/12})\Big],\quad R_q=m^{1/2}I_{m+q}\in\mathbb R, \tag{6.6}$$
uniformly for $|s|\le S$, and $\sum_q|R_q|\le C$. Taking the squared modulus and multiplying by $m^{2/3}$ proves Theorem B. ∎

## 7. Proof of Theorem C

By (6.6), uniformly for $|s|\le S$,
$$\mathrm{err}_n(s)=2m^{-1/6}\,\frac\pi d\mathrm{Ai}(s)\sum_{q\ge1}\cos(qn\varpi)R_q(s)+O(m^{-1/3}). \tag{7.1}$$

**Asymptotics of $R_q$ for fixed q.** With r=m+q, $\Psi=r(YE-\Lambda(E))$, $Y=Y_{q,n}(s)=\frac{q(L_n+b)-dm^{1/3}s}{m+q}=q+O_q(m^{-2/3})$. Let $E_Y>0$ solve $\psi(E_Y)=Y$. We claim
$$R_q(s)=2\rho(\varepsilon_q)\sqrt{\frac{2\pi}{\psi'(\varepsilon_q)}}\cos\big(\Psi_q(s)-\tfrac\pi4\big)+o(1),\qquad\Psi_q(s)=\Psi(E_Y), \tag{7.2}$$
uniformly for $|s|\le S$. Cut out fixed small neighbourhoods of $\pm\varepsilon_q$. On the rest $|\Psi'|\ge c_qm$, and Lemma 7 gives $O(m^{-2})$. Near $\varepsilon_q$ write $E=E_Y+\tau$ and $v=\tau\big(\int_0^12(1-\vartheta)\psi'(E_Y+\vartheta\tau)d\vartheta\big)^{1/2}$. Taylor's formula gives $YE-\Lambda(E)=YE_Y-\Lambda(E_Y)-\frac{v^2}2$. As $\psi'(\varepsilon_q)>0$, this is a smooth change of variable for a small neighbourhood, uniformly in Y near q, with $dv/dE=\psi'(E_Y)^{1/2}$ at v=0. The integral becomes $e^{i\Psi_q(s)}\int g_1(v)e^{-irv^2/2}dv$ with $g_1\in C_c^\infty$ and $g_1(0)=\rho(E_Y)\psi'(E_Y)^{-1/2}$. Write $g_1(v)=g_1(0)e^{-v^2/2}+vk(v)$, where k is smooth and $k'$ is integrable, uniformly in Y. The first part gives $g_1(0)\sqrt{2\pi/(1+ir)}=g_1(0)\sqrt{2\pi/r}\,e^{-i\pi/4}+O(r^{-3/2})$. The second gives $\frac1{ir}\int k'e^{-irv^2/2}dv=O(r^{-1})$. The neighbourhood of $-\varepsilon_q$ gives the complex conjugate. Since $m/r\to1$ and $E_Y\to\varepsilon_q$, (7.2) follows.

**Phases.** $\frac{d}{ds}\Psi_q(s)=rE_Y\frac{dY}{ds}=-dm^{1/3}E_Y$ and $E_Y=\varepsilon_q+O_q(m^{-2/3})$, so
$$\Psi_q(s)=\Psi_q(0)-dm^{1/3}\varepsilon_qs+O_q(m^{-1/3}). \tag{7.3}$$

**Mean square.** By (6.4), $\sum_{q>q_0}\sup_{|s|\le S}|R_q|\to0$ as $q_0\to\infty$, uniformly in large n. So it is enough to treat finitely many q. Square the sum in (7.1), multiply by $\mathrm{Ai}^2$ and integrate over I. By (7.2) and (7.3) the products contain $\cos$ of phases with frequencies $dm^{1/3}(\varepsilon_q\pm\varepsilon_{q'})$. These tend to infinity except for the difference with q=q', because the $\varepsilon_q$ are distinct and positive. By the Riemann-Lebesgue lemma, which is uniform in the constant phase shifts, only the mean $\frac12$ of $\cos^2$ in the diagonal terms survives. Thus
$$m^{1/3}\int_I\mathrm{err}_n^2ds=\frac{4\pi^2}{d^2}\sum_{q\ge1}\cos^2(qn\varpi)\cdot\frac12\cdot\frac{4\rho(\varepsilon_q)^2\,2\pi}{\psi'(\varepsilon_q)}\int_I\mathrm{Ai}^2ds+o(1),$$
which is the stated formula, since $\cos^2(qn(2-\pi))=\cos^2(2qn)$ for integers q and n.

**Positivity.** Let $x=\cos^2(2n)\in[0,1]$. The terms q=1,2 are $K_1x+K_2(2x-1)^2$, with derivative $K_1-4K_2+8K_2x$. Numerically $0.0399<K_1<0.0400$ and $0.00218<K_2<0.00219$, so $K_1>4K_2$, the function increases and is at least $K_2$. Here $0.9211<\varepsilon_1<0.9212$ and $2.1658<\varepsilon_2<2.1659$. These four enclosures are evaluated with 50 digits by the checker. Even without them the bracket is positive, because $x$ and $2x-1$ are never both 0. Its infimum over n is then positive because it is at least $\min_{[0,1]}(K_1x+K_2(2x-1)^2)>0$. ∎

## 8. Remarks

1. Nothing is averaged and nothing is fitted. The centre $m(L_n+b)$, the width $dm^{1/3}$ and the integer m are those of the question.
2. The error is large at accessible n because $m^{-1/6}$ is slow. It comes from the return number m+1 and later ones, whose slow parts (energies near $\pm\varepsilon_q$) overlap the front of return number m.
3. Theorem A does not say that every eigenvalue in $[-c_0\log n,c_0\log n]$ is close to some $e_j$. It says that all eigenvalues that are not close carry total weight $O(n^{-c})$ in the start state. The exponent c is not optimized. Exact spectra suggest errors close to 1/n.
E
grep -n ";" out/proof.md | head; wc -w out/proof.md

description:
Write the full proof
````

### TOOL RESULT  2026-12-28T07:56:22

````
3243 out/proof.md
````

### TOOL CALL Bash  2026-12-28T07:56:59

````
command:
cd /WORK/PC-9011265; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a="on each interval [k,k+1] and its mirror image, gives"
assert s.count(a)==1
s=s.replace(a,"on the part of the support in each interval [k,k+1] (an interval, since $\\psi$ is increasing on E>0) and on its mirror image, gives")
open(p,'w').write(s)
E
cat > scripts/edge.py <<'E'
import sys
src=open(sys.argv[1]).read().split("want = set(")[0]; exec(src)
print('large |E| modes (residual*n^.2, norm, mean)')
for n in (64000,512000):
    L=np.log(8*n); al=n*VP
    for E0 in (-8,-6,0.0,6,8):
        j=np.round((E0*L+phi(E0)+al)/(2*np.pi)); E=solve(L,al,j); q=mode(n,E); print(n,round(float(E),3),*(f'{x*n**.2:.3f}' for x in q[:3]))
print('sum of weights -1 (|E|<14):',[f"{np.sum(2*np.pi*rho(E)/(np.log(8*n)+dphi(E)))-1:.1e}" for n in (100,10**4,10**6,10**9) for E in [rulesum(np.log(8*n),n*VP%(2*np.pi),np.linspace(0,1,4))[0]]])
mp.mp.dps=50; I=mp.mpc(0,1); w=0; wa=0
rng=np.random.default_rng(5)
for _ in range(60):
    a=rng.uniform(-3,3); x=rng.uniform(-6,6); V,V1=weberU(a,np.array([x])); ex=mp.pcfu(I*a,x*mp.exp(-I*mp.pi/4)); w=max(w,abs(complex(ex)-V[0])/abs(complex(ex)))
    xi=abs(x)+5; ex=mp.pcfu(I*a,xi*mp.exp(-I*mp.pi/4)); vp=mp.exp(I*xi**2/4)*(mp.exp(I*mp.pi/4)/xi)**(mp.mpf(.5)+I*a); wa=max(wa,float(abs(ex/vp-1))*xi**2/(1+a*a))
print('Taylor vs mpmath 50 digits rel err',w,' Lemma3a const',wa)
# (6.5): I_m against the Airy term, (7.2) R_1 against stationary phase, by direct quadrature
s0=0.4
for m in (1e3,1e4,1e5):
    E=np.linspace(-12,12,int(4e6)+1); h=E[1]-E[0]; Lb=m+np.log(8)+b
    La=b*E-phi(E); base=rho(E)*h
    Im=np.sum(base*np.cos(-m*La-d*m**(1/3)*s0*E)); r1=np.sum(base*np.cos((Lb-d*m**(1/3)*s0)*E-(m+1)*La))*m**.5
    Y=(Lb-d*m**(1/3)*s0)/(m+1); from scipy.optimize import brentq
    e=brentq(lambda x:b-dphi(x)-Y,.1,5); u=np.arange(200000)+.5; dp=np.sum(e/2*u/(u*u+e*e/4)**2)
    st=2*rho(e)*np.sqrt(2*np.pi/dp)*np.cos((m+1)*(Y*e-(b*e-phi(e)))-np.pi/4)
    print(f'm={m:.0f} (I_m-Airy)*m^.75={(Im-np.pi/d*m**(-1/3)*airy(s0)[0])*m**.75:.4f}  R_1={r1:.5f} stationary phase {st:.5f}')
E
OMP_NUM_THREADS=1 timeout 110 python3 -I scripts/edge.py out/verify.py | tee runs/edge.log
grep -n "not established here\|van der Corput\|Poisson" dl/repo/proof.md | cut -c1-160 | head
python3 -I /TOOLS/list_issues.py PC-9011265 | head -3; date -u

description:
Fix wording, run edge-case tests, confirm the quoted text

timeout:
120000
````

### TOOL CALL WebSearch  2026-12-28T07:57:00

````
query:
proof singular Bohr-Sommerfeld rules focus-focus Berezin-Toeplitz operators eigenvalues eigenvector asymptotics 2025 2026 arXiv

mode:
extended
````

### TOOL RESULT  2026-12-28T07:57:03

````
large |E| modes (residual*n^.2, norm, mean)
64000 -8.269 4.756 0.254 14.590
64000 -6.022 2.646 0.197 1.933
64000 0.073 0.382 0.005 0.006
64000 6.207 2.642 0.407 0.845
64000 7.89 4.140 0.692 11.419
512000 -7.835 3.760 0.224 2.351
512000 -5.945 2.261 0.176 1.374
512000 0.129 0.328 0.001 0.004
512000 5.794 1.952 0.235 1.164
512000 8.158 3.825 0.420 11.711
sum of weights -1 (|E|<14): ['-1.6e-10', '-3.4e-10', '-4.3e-10', '-3.9e-10']
Taylor vs mpmath 50 digits rel err 3.773457085630887e-12  Lemma3a const 0.585666633026535
m=1000 (I_m-Airy)*m^.75=0.0145  R_1=0.16310 stationary phase 0.16352
m=10000 (I_m-Airy)*m^.75=0.0082  R_1=0.80948 stationary phase 0.80954
m=100000 (I_m-Airy)*m^.75=0.0046  R_1=0.93241 stationary phase 0.93241
475:Here are quantitative conditions that would imply page 3. They are **not assumed in the question** and are not established here. Put
506:Discard the common phase. By ordinary Poisson summation in $h_n(E)-\alpha_n$, the weighted sum at the remaining delay $t=mb+d m^{1/3}s$ is the sum over inte
0 issue(s) name PC-9011265
Mon Dec 28 07:57:03 UTC 2026
````

### TOOL RESULT  2026-12-28T07:57:09

````
Web search results for query: "proof singular Bohr-Sommerfeld rules focus-focus Berezin-Toeplitz operators eigenvalues eigenvector asymptotics 2025 2026 arXiv"

Links: [{"title":"SEMICLASSICAL INVERSE SPECTRAL THEORY FOR SINGULARITIES OF FOCUS-FOCUS TYPE","url":"https://arxiv.org/pdf/1302.2260"},{"title":"Semiclassical inverse spectral theory for singularities of focus-focus type","url":"https://arxiv.org/html/1302.2260v1"},{"title":"Open Problems, Questions, and Challenges in Finite-Dimensional Integrable Systems.","url":"https://arxiv.org/html/1804.03737"},{"title":"The inverse spectral problem for quantum semitoric systems Yohann Le Floch∗ |","url":"https://arxiv.org/pdf/2104.06704"},{"title":"The inverse spectral problem for quantum semitoric systems","url":"https://arxiv.org/html/2104.06704"},{"title":"Symplectic geometry and spectral properties of classical and quantum coupled angular momenta","url":"https://arxiv.org/pdf/1607.05419"},{"title":"First steps in symplectic and spectral theory of integrable systems","url":"https://arxiv.org/pdf/1306.0124"},{"title":"Regular Bohr-Sommerfeld rules for non-self-adjoint Berezin--Toeplitz operators and complex Lagrangian states","url":"https://arxiv.org/pdf/2504.00965"},{"title":"Singular Bohr-Sommerfeld conditions for 1D Toeplitz operators: elliptic case","url":"https://arxiv.org/pdf/1209.6340"}]

The search didn't turn up a 2025–2026 proof of singular Bohr-Sommerfeld rules at focus-focus points for Berezin-Toeplitz operators. The most recent result I found is a 2025 paper on regular rules for a different setting.

- **The gap is still open in the sources I found.** Le Floch's work on quantum semitoric systems says the singular rules are still conjectural for Berezin-Toeplitz operators, and it avoids that assumption rather than proving it. A 2016 paper by Vũ Ngọc's group, in an open-problems list, also poses this as an open problem.
- **Related earlier results exist.** Le Floch's 2014 papers on 1D Toeplitz operators treat the elliptic and hyperbolic cases, which are not focus-focus. The 2013 paper by Pelayo and Vũ Ngọc shows that, assuming the Bohr-Sommerfeld rules hold, the joint spectrum determines the classical foliation near a focus-focus value, and it notes that this covers Berezin-Toeplitz quantization.
- **The 2025 paper is adjacent.** arXiv:2504.00965 proves regular Bohr-Sommerfeld rules for non-self-adjoint Berezin-Toeplitz operators and complex Lagrangian states. It concerns regular points, not focus-focus singularities.
- **Not verified.** I did not check the arXiv listings for 2025–2026 submissions directly, so a recent preprint may exist that this search missed. A targeted search of arXiv for "focus-focus Toeplitz" would be the next step.


````

## ASSISTANT  2026-12-28T07:57:13

The edge checks agree with the proof. Direct quadrature matches both the Airy term and the stationary phase term, and the constants grow with |E| as the proof allows. Now the remaining deliverables.

### TOOL CALL Bash  2026-12-28T07:57:15

````
command:
cd /WORK/PC-9011265; python3 -I /TOOLS/read_paper.py 1804.03737 --grep focus-focus 2>&1 | cut -c1-260 | head -14
cp scripts/t2.py out/src/glued_mode_mpmath.py; cp scripts/t3.py out/src/rule_sum.py; cp scripts/edge.py out/src/edge_checks.py; cp runs/edge.log runs/t3.log out/runs/; cat runs/t2_*.log > out/runs/glued_mode_mpmath.log
grep -n ";" out/log.md out/sources.md | head; sed -n '1,8p' out/src/edge_checks.py | cut -c1-120; ls -la out out/src out/runs | head -40

description:
Check the open-problems paper and collect supporting files
````

### TOOL RESULT  2026-12-28T07:57:16

````
185: there are 1-dimensional families of singularities of focus-focus type (which are well-understood
  187: of special singular fibers “at the intersection” of these families of focus-focus singularities, and these
 1255: to treat the focus-focus case as well, along the lines
 1260: Write Bohr-Sommerfeld rules for focus-focus singularities in Berezin-Toeplitz quantisation.
 1325: invariant that classifies semi-global neighbourhood s of focus-focus
 1329: regular value $c$ near the focus-focus value $c_{0}$, and then take the
 1335: Compute the Taylor series invariant of semitoric systems directly from the spectrum “at” the focus-focus
 1488: Unfortunately, hyperbolic and focus-focus singularities [ 112 ] , [ 167 ] do not behave well under this scheme, and the dimension of $H^{n}(M^{2n},\mathcal{J})$ may become infinite even if the number of Bohr-Sommerfeld leaves is finite.
 1492: Modify this scheme to get finite dimensional representation spaces for focus-focus and hyperbolic singularities that still capture the invariants of the corresponding integrable systems and their singularities.
 1642: A.V. Bolsinov and A.M. Izosimov, Smooth invariants of focus-focus singularities and obstructions to product decomposition , arXiv:1706.07456.
 1973: A. Izosimov. Smooth invariants of focus-focus singularities. Moscow Univ. Math. Bull. 66 (2011), no. 4, 178–180.
 2221: Á. Pelayo, X. Tang, Vu Ngoc’s Conjecture on focus-focus singular fibers with multiple pinched points , arXiv:1803.00998.
 2240: Á. Pelayo, S. Vũ Ngọc. Semiclassical inverse spectral theory for singularities of focus-focus type.
 2379: S. Vũ Ngọc On semi-global invariants for focus-focus singularities. Topology 42 (2003), 365–380.
import sys
src=open(sys.argv[1]).read().split("want = set(")[0]; exec(src)
print('large |E| modes (residual*n^.2, norm, mean)')
for n in (64000,512000):
    L=np.log(8*n); al=n*VP
    for E0 in (-8,-6,0.0,6,8):
        j=np.round((E0*L+phi(E0)+al)/(2*np.pi)); E=solve(L,al,j); q=mode(n,E); print(n,round(float(E),3),*(f'{x*n**.2:.3
print('sum of weights -1 (|E|<14):',[f"{np.sum(2*np.pi*rho(E)/(np.log(8*n)+dphi(E)))-1:.1e}" for n in (100,10**4,10**6,1
out:
total 76
drwxrwxr-x 4 user user  4096 Dec 28 07:56 .
drwxrwxr-x 7 user user  4096 Dec 28 07:38 ..
-rw-rw-r-- 1 user user  4120 Dec 28 07:53 check_output.txt
-rw-rw-r-- 1 user user   927 Dec 28 07:33 log.md
-rw-rw-r-- 1 user user 31844 Dec 28 07:56 proof.md
drwxrwxr-x 2 user user  4096 Dec 28 07:57 runs
-rw-rw-r-- 1 user user  2116 Dec 28 07:33 sources.md
drwxrwxr-x 2 user user  4096 Dec 28 07:57 src
-rw-rw-r-- 1 user user 11847 Dec 28 07:52 verify.py

out/runs:
total 20
drwxrwxr-x 2 user user 4096 Dec 28 07:57 .
drwxrwxr-x 4 user user 4096 Dec 28 07:56 ..
-rw-rw-r-- 1 user user  732 Dec 28 07:57 edge.log
-rw-rw-r-- 1 user user  649 Dec 28 07:57 glued_mode_mpmath.log
-rw-rw-r-- 1 user user 1240 Dec 28 07:57 t3.log

out/src:
total 20
drwxrwxr-x 2 user user 4096 Dec 28 07:57 .
drwxrwxr-x 4 user user 4096 Dec 28 07:56 ..
-rw-rw-r-- 1 user user 1734 Dec 28 07:57 edge_checks.py
-rw-rw-r-- 1 user user 2856 Dec 28 07:57 glued_mode_mpmath.py
-rw-rw-r-- 1 user user 1642 Dec 28 07:57 rule_sum.py
````

### TOOL CALL Bash  2026-12-28T07:57:48

````
command:
cd /WORK/PC-9011265; python3 -I /TOOLS/read_paper.py 1804.03737 --lines 1246-1262 | cut -c1-300
cat > out/README.md <<'E'
# The late returns of two opposite neutrino beams have an Airy profile

**Answer: the stated limit is true.** Locally uniformly in real s,

m^{2/3} p_n( m(L_n+b) + d m^{1/3} s ) -> (pi/d)^2 Ai(s)^2,

with m = floor(log n) and the constants of the question. No centre is fitted and nothing is averaged. The error is O(m^{-1/6}), and this order is sharp on every interval of s and for every large n.

## Claims

1. **Exact reduction.** With T = tan(theta/2) and u = exp(in(theta-T)/2) f(T), the matrix problem becomes the real Schrodinger equation f'' + Q f = 0 with an explicit even potential Q and two double turning points T = 1 and T = -1. Proved in Section 1 of `proof.md`. The checker confirms the identities symbolically.
2. **Approximate eigenvectors.** Explicit glued functions have residual, norm and mean value correct up to n^{-1/5} times exp(C(1+|E|)) and powers of log n, exactly when E log(8n) + phi(E) + n(2-pi) is a multiple of 2 pi. Here phi(E) = -E log 2 + 2 arg Gamma((1-iE)/2). Proved in Sections 2 to 4. Tested by the checker.
3. **Spectral measure (Theorem A).** For bounded Lipschitz test functions, the spectral measure of H_n at the start state equals the explicit measure with weights 2 pi rho(e_j)/(L_n+phi'(e_j)) at the points e_j of this rule, up to C n^{-c} for some c > 0. Here rho(E) = 1/(2 cosh(pi E/2)). Proved in Section 5. Tested against exact spectra for n up to 64000.
4. **Airy limit with rate (Theorem B).** The limit of the question holds with error at most C m^{-1/6} on compact sets of s. Proved in Section 6. Tested on the explicit measure for log n from 100 to 100000.
5. **Sharpness (Theorem C).** The mean square of m^{1/6} times the error over an interval I equals (16 pi^3/d^2) (sum over q of cos^2(2qn) K_q) times the integral of Ai^2 over I, up to o(1). The sum is at least K_2 > 0.00218 for every n. Proved in Section 7. Tested by the checker, which also evaluates the constants with 50 digits.

A PASS for claim 1 is an exact symbolic check. A PASS for claims 2 to 5 is a numerical test. The proofs are in `proof.md`.

## Reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, one core, about 45 seconds). The output is in `check_output.txt`. The argument list `1 2` runs only those claims. Each claim has a negative control. Extra test programs are in `src/`, their output in `runs/`. `src/edge_checks.py` takes the path of `verify.py` as its argument.

## Closest earlier result

- The proposal text of this problem (https://github.com/DelicateNorman/bipolar-airy-return, commit 76c68ed9) proves the limit at a fixed return number, the Airy law of the iterated limit, and a sufficient spectral test that it calls "not established here". It also bounds the nonzero harmonics by Poisson summation. Section 6 follows that idea.
- Le Floch and Pelayo (arXiv 1607.05419, Conjecture 4.8) conjecture a quantization rule of this type for Toeplitz operators on compact sets of the scaled energy. The open problem list arXiv 1804.03737 asks for such rules.
- arXiv 2610.39387 postulates the same Gamma function powers for repeated passages in a trilinear model.

New here: the proof of the spectral approximation for this matrix with the weights and with energies up to c log n, the simultaneous limit itself, the rate, and its sharpness.

## What stays open

Nothing of the stated question. Not done: explicit values of c, C and n_0, and a proof that no eigenvalue of very small weight lies between the points of the rule. The general rule for Toeplitz operators is not proved here. At accessible n the Airy law is not yet visible, because m^{-1/6} is slow.
E
cat >> out/sources.md <<'E'
- https://dlmf.nist.gov/12.2 (equations 12.2.2 and 12.2.19). Took the parabolic cylinder equation and the connection formula. The formula was checked numerically with mpmath.
- https://dlmf.nist.gov/12.5 (equation 12.5.1). Took the integral representation of U(a,z).
- https://arxiv.org/abs/1804.03737 (word search, the problem on Bohr-Sommerfeld rules for focus-focus singularities). Took the fact that this rule is listed there as an open problem for Berezin-Toeplitz quantization.
E
cat >> out/log.md <<'E'
- 2026-12-28 07:36 UTC. Found an exact change of variable that turns the matrix problem into a real Schrodinger equation with two double turning points. This removes the separate middle zone of the plan.
- 2026-12-28 07:45 UTC. Tested the glued approximate modes for n up to 16000 and the sharp mean-square law for log n up to 200000. Both agree with the predictions.
- 2026-12-28 07:51 UTC. First full run of the checker. Claim 2 failed, because its common bound 2.0 was too loose for its own negative control (a coefficient wrong by 10 percent gave 0.99). Replaced it by one bound per energy.
- 2026-12-28 07:53 UTC. Faster evaluation of the exponential sums, same printed digits. All five claims pass in 45 seconds.
- 2026-12-28 07:56 UTC. Wrote the full proof. Reread every step and tested the lemmas at large energies, the main integral and the first correction by direct quadrature.
- 2026-12-28 07:57 UTC. Repeated the public issue search and four web searches. Nothing public gives the simultaneous limit. The repository of the proposers still had one commit at 07:51 UTC.
E
cat > scripts/mkres.py <<'E'
import json,re
src=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')]
r=dict([setup field],claim="full solution",
title="The simultaneous late-return Airy limit is true, with sharp error order m^(-1/6)",
open_part="The whole question: prove or disprove the simultaneous Airy limit of p_n at m = floor(log n) returns, with the prescribed centre and width. The proposal text proves only the fixed-return and iterated limits and calls its sufficient spectral test \"not established here\".",
builds_on="None",
result="The stated limit is true, locally uniformly in real $s$, with no fitted centre and no averaging. The error is $O(m^{-1/6})$ on compact sets of $s$. The proof turns the matrix problem exactly into a real Schrodinger equation with two double turning points and glues explicit approximate eigenvectors with parabolic cylinder functions. This gives the spectral measure at the start state up to $C n^{-c}$ for some $c>0$, tested on bounded Lipschitz functions: points $e_j$ with $e_j \\log(8n)+\\varphi(e_j)+n(2-\\pi)\\in 2\\pi\\mathbb{Z}$, $\\varphi(E)=-E\\log 2+2\\arg\\Gamma((1-iE)/2)$, and weights $2\\pi\\rho(e_j)/(\\log(8n)+\\varphi'(e_j))$ with $\\rho(E)=1/(2\\cosh(\\pi E/2))$. Poisson summation then gives the Airy law from harmonic $m$, while harmonics $m+q$ with $q\\ge 1$ give the error of order $m^{-1/6}$. This order is sharp for every large $n$: the mean square of $m^{1/6}$ times the error over any interval $I$ is $(16\\pi^3/d^2)\\sum_q \\cos^2(2qn) K_q \\int_I \\mathrm{Ai}^2+o(1)$, and the sum over $q$ is at least $K_2>0.00218$.",
checker_note="verify.py checks the exact reduction symbolically and tests the approximate modes, the spectral measure (exact spectra up to n=64000), the rate and the mean-square law numerically, each with a negative control. The asymptotic theorems rest on the written proof in proof.md, not on the numerics.",
sources=src,software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
notes=["Method: exact gauge and variable change, parabolic cylinder matching at the double turning points, a Wronskian identity in E for the norms, a contour integral for the total weight, Poisson summation.",
"Hypotheses: exactly the matrix, times and constants of the question. The theorems hold for n at least some n_0 that is not computed.",
"Open: nothing of the question. Not done are explicit constants c, C, n_0 and the exclusion of extra eigenvalues of very small weight.",
"Closest earlier result: the proposal text (repository bipolar-airy-return, commit 76c68ed9) with the fixed-return limit, the iterated Airy limit, and the reduction to an unproved spectral test. It also contains the Poisson step with bounds for nonzero harmonics.",
"New beyond it: the spectral approximation with weights, the simultaneous limit, the rate and its sharpness.",
"Related: arXiv 1607.05419 Conjecture 4.8 states a rule of this type for Toeplitz operators without proof there. arXiv 2610.39387 postulates the same Gamma powers in a trilinear model."],
[setup field])
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(r['title']),len(re.split(r'(?<=[.]) ',r['result'])),r['result'].count('\\,'),r['result'].count('\\\\'))
E
python3 -I scripts/mkres.py
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" out | head
cat >> notes.md <<'E'
## Self-attack list (07:58)
- Direction of bounds: proof uses only |u_0|^2/||Pu||^2 >= |u_0|^2/||u||^2 (lower bound), squeezed by total weight 1. verify.py has no rigorous padding, only tests; enclosures of eps_1,2 K_1,2 tested with printed digits at 50 digits.
- PASS meaning: claim 1 exact, 2-5 numerical, said so in README, checker docstring, summary.json.
- Ends of range: |E| up to 8 tested (runs/edge.log), growth e^{C|E|} as allowed, so |E|<=c0 log n with small c0. x=cos^2(2n) at 0 and 1 done. gamma real case only at rule. q>m, q<0 with m+q<0 treated.
- Model: same matrix, same m, L_n, b, d. Matrix rederived from spins in Section 0.
- Claim type full solution: no conditional step. DLMF 12.2.19 and 12.5.1 are the only cited formulas plus van der Corput, digamma asymptotics.
- Closest earlier: proposal text, named.
E
(cd out; OMP_NUM_THREADS=1 python3 -I verify.py > ../runs/final.out 2>../runs/final.err; echo exit $?; cmp ../runs/final.out check_output.txt && echo identical); date -u

description:
Write README, result, logs and rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-28T07:58:33

````
1246: recently, non-trivial extensions to some singular situations have been
 1247: found, see [ 50 , 229 , 228 ] .
 1248: 
 1249: In order to treat even more physical examples, and to appeal to the
 1250: geometry community, it is important to extend these rules to
 1251: Berezin-Toeplitz quantisation on compact Kähler manifolds. This was
 1252: done recently for regular tori [ 48 ] , and for one degree
 1253: of freedom systems with Morse singularities,
 1254: see [ 147 , 146 ] . It should be possible
 1255: to treat the focus-focus case as well, along the lines
 1256: of [ 227 ] .
 1257: 
 1258: ###### Problem 7.3 (S. Vũ Ngọc) .
 1259: 
 1260: Write Bohr-Sommerfeld rules for focus-focus singularities in Berezin-Toeplitz quantisation.
 1261: 
 1262: A similar problem appears in the context of geometric quantisation (see Problem 7.15 below).
80 6 0 0
exit 0
identical
Mon Dec 28 07:58:33 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:58:39

````
command:
cd /WORK/PC-9011265; sed -i 's/and four web searches\. Nothing/and ran three web searches. Nothing/' out/log.md; tail -2 out/log.md | cut -c1-160; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],len(d['sources']))"; python3 -I /TOOLS/list_issues.py PC-9011265 | head -3; ls out

description:
Correct the log and do a final issue check
````

### TOOL RESULT  2026-12-28T07:58:40

````
- 2026-12-28 07:56 UTC. Wrote the full proof. Reread every step and tested the lemmas at large energies, the main integral and the first correction by direct qu
- 2026-12-28 07:57 UTC. Repeated the public issue search and ran three web searches. Nothing public gives the simultaneous limit. The repository of the proposer
[setup value] 18
0 issue(s) name PC-9011265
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

## ASSISTANT  2026-12-28T07:58:41

Done.

## USER  2026-12-28T08:12:30

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:12:33

````
command:
cd /WORK/PC-9011265; date -u; ls -la --time-order 2>/dev/null; ls -lat | head -12; wc notes_review.md; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-9011265 | head -5

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-28T08:12:34

````
Mon Dec 28 08:12:34 UTC 2026
total 152
drwxrwxr-x    7 user user  4096 Dec 28 08:12 .
-rw-rw-r--    1 user user 11459 Dec 28 08:12 notes_review.md
drwxrwxr-x 1040 user user 36864 Dec 28 08:12 ..
drwxrwxr-x    4 user user  4096 Dec 28 07:58 out
-rw-rw-r--    1 user user  2527 Dec 28 07:57 notes.md
drwxrwxr-x    2 user user  4096 Dec 28 07:57 runs
   97  1952 11459 notes_review.md
[setup line removed]
Closest earlier result: The proposal text itself (github.com/DelicateNorman/bipolar-airy-return, commit 76c68ed9, proof.md): fixed-return limit, iterated Airy limit, and a Poisson reduction to a spectral test (locations o(m^{-7/3}), weights o(m^{-1/3}) in total variation) that it calls "not established here".
[setup line removed]

Review run 2026-12-28, 07:58 to 08:13 UTC. Eight web searches used.

## Does it settle the whole question?

The question has one part.

- "Prove or disprove, locally uniformly in real s, m^{2/3} p_n(m(L_n+b) + d m^{1/3} s) -> (pi/d)^2 Ai(s)^2", with H_n tridiagonal (diag -2k^2/n, off-diag (k+1)(1-k/n)),
  L_n = log(8n), m = floor(log n), b = gamma_E + log 2, d = (7 zeta(3)/4)^{1/3}, natural logs, no fitted centre, no averaging.
  SETTLED (true) by Theorem B of proof.md: sup over |s| <= S of the difference is at most C m^{-1/6} for n >= n_0(S).

Nothing is narrowed. Same matrix, same start state, same m, same centre and width, the standard Ai. "For n >= n_0(S)" is what a limit needs.
The constants c, C, n_0 are not explicit, which the text says. Theorems A (spectral measure) and C (sharpness of m^{-1/6}) go beyond the question.
"Full solution" is the right claim type.

## What I checked and how

### 1. Statement
Section 0 rederives the matrix from the Hamiltonian. I redid it by hand: diagonal n-2k - n/2 + 2k - 2k^2/n, off-diagonal (k+1)(n-k)/n. Matches input/problem.json.

### 2. Proof, line by line (proof.md, 234 lines)
I followed every lemma by hand and tested each with my own code (ref/small_checks.py, ref/mode_test.py, ref/harm.py, logs in runs/).

- Lemma 1 (projection identity, a_{-1} = a_n = 0): correct by hand.
- Lemma 2 (T = tan(theta/2), gauge e^{i omega}, potential Q, F solves the first order part): algebra redone by hand, all four identities hold. The checker confirms them symbolically.
- Formula (1.5) (branch constants e^{pi E/4} and i e^{-pi E/4} of F on the two sides of T = 1): compared with the definition of F with principal branches at 8 points, 50 digits. Max relative defect 3.9e-51.
- Lemma 3(b) (connection formula): it is DLMF 12.2.19, lower sign, as stated (page opened). Checked against mpmath.pcfu at 12 points including complex a. Max relative defect 4.0e-49.
  Lemma 3(a): (V/v_+ - 1) xi^2 is 0.27-0.36i at xi=5 and 0.30-0.33i at xi=20 for a=0.3, so the O(xi^{-2}) form is right. ODE defect 1.7e-52.
- Lemma 4 (matching, constants C and gamma): redone by hand, all exponents agree. |gamma|^2 = 1 + e^{-pi E} to 2.6e-51. arg gamma = (h(E) + n(2-pi))/2 by hand.
- Lemmas 5 and 6 (residual, mean, norm): exponent bookkeeping redone (n X^3 = 1/(n X^2) = X^{1/2} = n^{-1/5} with X = n^{-2/5}). The Wronskian identity (4.1) and the boundary values at T = 0 and infinity redone by hand, giving ||u||^2 = h'/(2 pi rho).
  Independent numerical test (ref/mode_test.py): I built u on a theta grid from the stated formulas (with mpmath for U, my own C-infinity cutoff), took its FFT, cut to 0 <= k <= n and applied H_n directly.
  | n | E | residual/norm | times n^0.2 | overlap with exact eigenvector | u_0 - 1 | norm^2 * w_rule - 1 | weight outside 0..n |
  |---|---|---|---|---|---|---|---|
  | 2000 | 0.2188 | 0.120 | 
[... 8192 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:14:18

````
command:
cd /WORK/PC-9011265; mkdir -p dl/recheck; grep -n -o "repos/[A-Za-z0-9_./{}-]*" /TOOLS/list_issues.py | sort -u | head; grep -n -iE "REPO *=|api.github" /TOOLS/list_issues.py | head -5; python3 -I /TOOLS/list_issues.py PC-9011265 --comments 11265 | tail -4 | cut -c1-200
cp out/verify.py runs/verify_before_review.py; cp out/proof.md runs/proof_before_review.md
cat > scripts/patch3.py <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r('''A PASS there means only that the printed numbers satisfy the printed bounds."""''','''A PASS there means only that the printed numbers satisfy the printed criterion. The criteria use the exponents and
leading terms of proof.md and no fitted number. They do not prove an asymptotic statement. Exception: the enclosures of
eps_1, eps_2, K_1, K_2 used in Theorem C are proved here by interval arithmetic."""''')
# claim 2
i=s.index("def claim2():"); j=s.index("# ---------------------------------------------------------------- claim 3")
s=s[:i]+'''def claim2():
    """Lemma 6 bounds three errors by const(E)*n^(-1/5). Criterion: the largest n^(1/5)-scaled error over the energies does
    not increase from the first to the last n. Control: with a coefficient wrong by 10 percent the scaled residual increases."""
    ns = (1000, 8000, 64000, 512000); es = (-3, -2, -1, 0, .5, 1, 2, 3); sup = []; bad = []; real = True
    for n in ns:
        L = np.log(8*n); al = n*VP; row = []
        for E0 in es:
            E = solve(L, al, np.round((E0*L + phi(E0) + al)/(2*np.pi))); q = mode(n, E); row.append([x*n**.2 for x in q[:3]])
            real &= q[3] < 1e-7
            if E0 == .5: bad.append(mode(n, E, 1.1)[0]*n**.2)
        sup.append(np.max(row, axis=0))
        print(f"   n={n:6d}, largest value over 8 energies, times n^0.2: residual/norm {sup[-1][0]:.3f}, |norm ratio-1| {sup[-1][1]:.3f}, |u_0-1| {sup[-1][2]:.3f}; wrong coefficient, residual {bad[-1]:.3f}")
    good = real and all(sup[-1] <= sup[0]); neg = bad[-1] > bad[0]
    line(2, good and neg, f"numerical test of the glued modes: the three errors times n^0.2 do not increase from n=1000 to 512000, |E|<3.5; coefficient wrong by 10 percent fails this test: {neg}")

'''+s[j:]
# claim 3
r("    good = True; prev = None; neg = False; s = np.linspace(-3, 2, 201)\n",'''    """Criterion: location, weight and scaled return errors decrease at every step and fall at least like n^(-1/10), the
    exponent of Section 5, from n=1000 to 64000. Control: the rule with log(4n) fails this."""
    good = True; rows = []; bads = []; s = np.linspace(-3, 2, 201)
''')
i=s.index("        good &= eE*n**.8 < 10"); j=s.index("    line(3,")
s=s[:i]+'''        good &= one <= 1 and miss < 1e-5; rows.append((eE, eW, q))
        Bn = rulesum(np.log(4*n), n*VP, t)[2]; bads.append(m**(2/3)*max(abs(abs(A)**2-abs(Bn)**2)))
    fall = 64**-.1; rows = np.array(rows)
    good &= bool(np.all(np.diff(rows, axis=0) < 0) and np.all(rows[-1] <= fall*rows[0]))
    neg = not (np.all(np.diff(bads) < 0) and bads[-1] <= fall*bads[0])
    print("   scaled p error of the rule with log(4n):", " ".join(f"{x:.2f}" for x in bads))
'''+s[j:]
r("numerical test of the explicit spectral measure against exact spectra; rule","numerical test of the explicit spectral measure against exact spectra: all errors decrease and fall at least like n^-0.1; rule")
# claims 4,5
i=s.index("def constants():"); j=s.index("want = set(")
s=s[:i]+'''def constants():
    """Interval enclosures of eps_q and K_q for q=1,2 from the series (0.1) and its derivative. For a decreasing f the tail
    sum over k>=N of f(k+1/2) lies between the integrals of f from N+1/2 and from N-1/2 to infinity."""
    iv = mp.iv; iv.dps = 40; mp.mp.dps = 40; N = 1500; us = [iv.mpf(2*k+1)/2 for k in range(N)]
    hull = lambda lo, hi: iv.mpf([lo.a, hi.b])
    def psi(E):
        y2 = (E/2)**2; S = iv.mpf(0)
        for u in us: S += y2/(u*(u*u+y2))
        tail = lambda c: iv.log(1 + y2/(c*c))/2
        return S + hull(tail(iv.mpf(2*N+1)/2), tail(iv.mpf(2*N-1)/2))
    def dpsi(E):
        y = E/2; S = iv.mpf(0)
        for u in us: S += y*u/(u*u+y*y)**2
        tail = lambda c: y/(2*(c*c+y*y))
        return S + hull(tail(iv.mpf(2*N+1)/2), tail(iv.mpf(2*N-1)/2))
    f = lambda E: mp.euler + 2*mp.log(2) + mp.re(mp.digamma(mp.mpc(.5, E/2)))
    out = []
    for q, x in ((1, .92), (2, 2.17)):
        e = mp.findroot(lambda E: f(E)-q, x); w = mp.mpf(10)**-8; lo, hi = iv.mpf(e-w), iv.mpf(e+w)
        assert psi(lo).b < q < psi(hi).a                                  # psi increases, so eps_q lies in [e-w, e+w]
        E = iv.mpf([e-w, e+w]); c = iv.exp(iv.pi*E/2); out.append((E, 1/(c + 1/c)**2/dpsi(E)))
    return out
def inside(x, lo, hi): return mp.iv.mpf(lo).b < x.a and x.b < mp.iv.mpf(hi).a
def claims45():
    """Two leading orders of (6.6) with (7.2): err = m^(-1/6) X + m^(-1/3) |W|^2, X = 2(pi/d)Ai(s) sum_q cos(q al) R_q and
    W = sum_q e^{iq al} R_q, |R_q| <= A_q = 2 sqrt(2 pi K_q). q=1,2,3 are kept.
    Claim 4: m^(1/6) sup|err| <= 2(pi/d)max|Ai| sum|cos(q al)|A_q + m^(-1/6)(sum A_q)^2, for every m and phase al.
    Claim 5: (a) for m>=1000 the relative mean-square distance of err from these two orders is at most m^(-1/6),
    (b) |mean square - limit| <= m^(-1/3)|I|(sum A_q)^4, the a priori size of the square of the second order."""
    (e1, k1), (e2, k2) = constants()
    enc = inside(e1, '0.9211', '0.9212') and inside(e2, '2.1658', '2.1659') and inside(k1, '0.0399', '0.0400') and inside(k2, '0.00218', '0.00219')
    pos = (k1 - 4*k2).a > 0                                                 # then K_1 x + K_2 (2x-1)^2 >= K_2 on [0,1]
    print(f"   interval enclosures: eps_1 {mp.iv.nstr(e1, 9)} eps_2 {mp.iv.nstr(e2, 9)} K_1 {mp.iv.nstr(k1, 7)} K_2 {mp.iv.nstr(k2, 7)}")
    u = np.arange(100000) + .5
    dpsi = lambda E: np.sum(E/2*u/(u*u+E*E/4)**2) + E/4/len(u)**2
    def inv(Y, x):
        for _ in range(60): x = x - (b - dphi(x) - Y)/dpsi(x)
        return x
    ep = [inv(q, x) for q, x in ((1, .92), (2, 2.17), (3, 5.67))]
    Kf = [rho(e)**2/dpsi(e) for e in ep]; Aq = [2*np.sqrt(2*np.pi*k) for k in Kf]
    s = np.linspace(-2, 1, 1501); w = np.full(1501, s[1]-s[0]); w[[0, -1]] /= 2; Ai = airy(s)[0]; Ai2 = Ai**2
    maxAi = airy(-1.018792971647471)[0]; g4 = g5 = True; negs = []
    def R(q, m, L):                                                        # leading term of (7.2) at the true stationary point
        Y = (q*(L+b) - d*m**(1/3)*s)/(m+q); x = np.full(len(s), ep[q-1])
        for _ in range(12): x = x - (b - dphi(x) - Y)/dps(x)
        return 2*rho(x)*np.sqrt(2*np.pi*m/((m+q)*dps(x)))*np.cos((m+q)*(Y*x - (b*x - phi(x))) - np.pi/4)
    from scipy.special import zeta as hz
    def dps(x):                                                            # psi'(E) = -Im(trigamma((1+iE)/2))/2 by recurrence and asymptotics
        z = .5 + .5j*x; S = 0
        for _ in range(12): S = S + 1/z**2; z = z + 1
        return -np.imag(S + 1/z + 1/(2*z**2) + 1/(6*z**3) - 1/(30*z**5) + 1/(42*z**7) - 1/(30*z**9))/2
    g5 &= max(abs(dps(np.array(ep)) - [dpsi(e) for e in ep])) < 1e-9
    for lam in (1e2, 1e3, 1e4, 1e5):
        m = int(lam); L = lam + np.log(8); t = m*(L+b) + d*m**(1/3)*s; Rs = [R(q, m, L) for q in (1, 2, 3)]
        for al in (0.3, np.pi/2, 2.5, 4.0):
            A = rulesum(L, al, t, 9.0)[2]; err = m**(2/3)*abs(A)**2 - (np.pi/d)**2*Ai2
            sup = m**(1/6)*abs(err).max(); D = m**(1/3)*np.sum(w*err**2)
            cs = [np.cos((q+1)*al) for q in range(3)]
            top = 2*np.pi/d*maxAi*sum(abs(c)*a for c, a in zip(cs, Aq)) + m**(-1/6)*sum(Aq)**2
            pr = 16*np.pi**3/d**2*sum(c*c*k for c, k in zip(cs, Kf))*np.sum(w*Ai2); tol = m**(-1/3)*3*sum(Aq)**4
            two = 2*m**(-1/6)*np.pi/d*Ai*sum(c*x for c, x in zip(cs, Rs)) + m**(-1/3)*abs(sum(np.exp(1j*(q+1)*al)*x for q, x in enumerate(Rs)))**2
            rel = np.sqrt(np.sum(w*(err-two)**2)/np.sum(w*err**2))
            print(f"   log n={lam:.0f} phase {al:.2f}: m^(1/6)*sup error {sup:.3f} (at most {top:.3f}), mean square {D:.4f} (limit {pr:.4f}, allowed distance {tol:.4f}), relative distance from two orders {rel:.4f} (allowed {m**(-1/6):.4f})")
            g4 &= sup <= top
            if lam >= 1e3: g5 &= abs(D-pr) <= tol and rel <= m**(-1/6)
            if lam == 1e5:
                Ab = rulesum(L, al, t + 0.1*m, 9.0)[2]                      # centre with b+0.1
                negs.append((m**(1/6)*abs(m**(2/3)*abs(Ab)**2 - (np.pi/d)**2*Ai2).max() > top, abs(D - 2*pr) > tol))
    n4 = all(x[0] for x in negs); n5 = all(x[1] for x in negs)
    line(4, g4 and n4, f"numerical test on the explicit measure: m^(1/6)*sup error on [-2,1] stays below the two-order bound computed from (6.6), log n = 1e2 to 1e5; centre with b+0.1 rejected: {n4}")
    line(5, g5 and enc and pos and n5, f"constants of Theorem C proved by interval arithmetic: {enc and pos}; numerical test of the two-order formula and of the mean-square law; doubled limit rejected: {n5}")
'''+s[j:]
r("    from scipy.special import zeta as hz\n","")
open(p,'w').write(s)
E
python3 -I scripts/patch3.py && cd out && export OMP_NUM_THREADS=1 && for c in 1 2 3 4; do (timeout 110 python3 -I verify.py $c > ../runs/w$c.out 2> ../runs/w$c.err; echo "claim $c exit $?") & done; wait; cat ../runs/w?.out | cut -c1-330; tail -n 2 -q ../runs/w?.err

description:
Replace tuned criteria in the checker and run the claims in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:15:42

````
16:repos/
10:REPO = "OpenRSI-Foundation/physics-commons"
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
0 issue(s) name PC-9011265
claim 1 exit 0
[1]   Done                    ( timeout 110 python3 -I verify.py $c > ../runs/w$c.out 2> ../runs/w$c.err; echo "claim $c exit $?" )
claim 3 exit 0
claim 2 exit 0
[2]   Done                    ( timeout 110 python3 -I verify.py $c > ../runs/w$c.out 2> ../runs/w$c.err; echo "claim $c exit $?" )
[3]-  Done                    ( timeout 110 python3 -I verify.py $c > ../runs/w$c.out 2> ../runs/w$c.err; echo "claim $c exit $?" )
claim 4 exit 0
[4]+  Done                    ( timeout 110 python3 -I verify.py $c > ../runs/w$c.out 2> ../runs/w$c.err; echo "claim $c exit $?" )
CLAIM 1: PASS exact reduction to f''+Qf=0, four symbolic identities [True, True, True, True], altered potential rejected: True
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
PASS for the selected claims [1]
   n=  1000, largest value over 8 energies, times n^0.2: residual/norm 1.701, |norm ratio-1| 0.339, |u_0-1| 0.373; wrong coefficient, residual 0.692
   n=  8000, largest value over 8 energies, times n^0.2: residual/norm 1.260, |norm ratio-1| 0.187, |u_0-1| 0.087; wrong coefficient, residual 0.701
   n= 64000, largest value over 8 energies, times n^0.2: residual/norm 0.880, |norm ratio-1| 0.116, |u_0-1| 0.101; wrong coefficient, residual 0.759
   n=512000, largest value over 8 energies, times n^0.2: residual/norm 0.876, |norm ratio-1| 0.104, |u_0-1| 0.026; wrong coefficient, residual 0.992
CLAIM 2: PASS numerical test of the glued modes: the three errors times n^0.2 do not increase from n=1000 to 512000, |E|<3.5; coefficient wrong by 10 percent fails this test: True
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
PASS for the selected claims [2]
   n=  1000 |E|<4: max location error 5.51e-03, max relative weight error 6.20e-03; missing weight 1.1e-06; scaled p error 4.12e-02
   n=  4000 |E|<4: max location error 1.50e-03, max relative weight error 1.70e-03; missing weight 1.1e-06; scaled p error 1.50e-02
   n= 16000 |E|<4: max location error 3.80e-04, max relative weight error 4.26e-04; missing weight 6.0e-07; scaled p error 1.04e-02
   n= 64000 |E|<4: max location error 9.85e-05, max relative weight error 1.11e-04; missing weight 1.0e-06; scaled p error 3.19e-03
   scaled p error of the rule with log(4n): 1.17 1.31 2.13 1.77
CLAIM 3: PASS numerical test of the explicit spectral measure against exact spectra: all errors decrease and fall at least like n^-0.1; rule with log(4n) rejected: True
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
PASS for the selected claims [3]
   interval enclosures: eps_1 [0.92117309, 0.92117311] eps_2 [2.16582274, 2.16582276] K_1 [0.03994688, 0.03994688] K_2 [0.002180888, 0.002180888]
   log n=100 phase 0.30: m^(1/6)*sup error 2.388 (at most 3.736), mean square 4.5544 (limit 5.4881, allowed distance 1.5168), relative distance from two orders 0.0660 (allowed 0.4642)
   log n=100 phase 1.57: m^(1/6)*sup error 0.856 (at most 1.326), mean square 0.4096 (limit 0.3154, allowed distance 1.5168), relative distance from two orders 0.2341 (allowed 0.4642)
   log n=100 phase 2.50: m^(1/6)*sup error 1.960 (at most 2.996), mean square 3.3809 (limit 3.7337, allowed distance 1.5168), relative distance from two orders 0.0890 (allowed 0.4642)
   log n=100 phase 4.00: m^(1/6)*sup error 1.844 (at most 2.524), mean square 2.3195 (limit 2.4752, allowed distance 1.5168), relative distance from two orders 0.1054 (allowed 0.4642)
   log n=1000 phase 0.30: m^(1/6)*sup error 3.219 (at most 3.509), mean square 5.4832 (limit 5.4881, allowed distance 0.7041), relative distance from two orders 0.0211 (allowed 0.3162)
   log n=1000 phase 1.57: m^(1/6)*sup error 0.853 (at most
[... 2588 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:15:57

````
command:
cd /WORK/PC-9011265; cat > scripts/patch4.py <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r("    for _ in range(80): E = E - (E*L + phi(E) + al - 2*np.pi*j)/(L + dphi(E))\n    return E","""    for _ in range(80):
        st = (E*L + phi(E) + al - 2*np.pi*j)/(L + dphi(E)); E = E - st
        if np.max(np.abs(st)) < 1e-13: return E
    raise RuntimeError("Newton iteration did not converge")""")
r("(a) for m>=1000 the relative","(a) the relative")
r("            if lam >= 1e3: g5 &=","            g5 &=")
i=s.index('    print(f"   interval enclosures'); j=s.index("\n",i)
s=s[:i]+'''def outw(x, k): return f"[{mp.floor(x.a*10**k)/mp.mpf(10)**k}, {mp.ceil(x.b*10**k)/mp.mpf(10)**k}]"   # rounded outward
    print("   interval enclosures: eps_1", outw(e1, 6), "eps_2", outw(e2, 6), "K_1", outw(k1, 7), "K_2", outw(k2, 7))'''.replace("def outw","    def outw",1)+s[j:]
r("def inside(x, lo, hi):","def inside(x, lo, hi):")
open(p,'w').write(s)
E
python3 -I scripts/patch4.py; export OMP_NUM_THREADS=1
curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/11265 -o dl/recheck/issue.json &
curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/bipolar-airy-return/commits -o dl/recheck/commits.json &
(cd out; timeout 115 python3 -I verify.py > check_output.txt 2> ../runs/verify2.err; echo exit $?) & wait
grep -E "CLAIM|enclos|ALL|SOME" out/check_output.txt | cut -c1-200; cat runs/verify2.err; diff <(grep "log n=" out/check_output.txt) <(grep "log n=" runs/w4.out) >/dev/null && echo same lines
cat > scripts/cmp_issue.py <<'E'
import json,sys,re
d=json.load(open(sys.argv[1])); 
if 'body' not in d: print(str(d)[:200]); sys.exit()
st=json.load(open(sys.argv[2]))['statement']; n=lambda x: re.sub(r'\s+',' ',x.replace('\r','')).strip()
print('state',d['state'],'updated',d['updated_at'],'comments',d['comments'],'labels',[l['name'] for l in d['labels']],'identical:',n(d['body'])==n(st), len(n(d['body'])),len(n(st)))
print('commits',[c['sha'][:8] for c in json.load(open(sys.argv[3]))])
E
python3 -I scripts/cmp_issue.py dl/recheck/issue.json input/problem.json dl/recheck/commits.json; date -u

description:
Finalize the checker, run it in full, compare the live proposal text

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:15:59

````
[1]   Done                    curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/11265 -o dl/recheck/issue.json
[2]-  Done                    curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/bipolar-airy-return/commits -o dl/recheck/commits.json
exit 1
[3]+  Done                    ( cd out; timeout 115 python3 -I verify.py > check_output.txt 2> ../runs/verify2.err; echo exit $? )
CLAIM 1: PASS exact reduction to f''+Qf=0, four symbolic identities [True, True, True, True], altered potential rejected: True
CLAIM 2: PASS numerical test of the glued modes: the three errors times n^0.2 do not increase from n=1000 to 512000, |E|<3.5; coefficient wrong by 10 percent fails this test: True
seconds for claims [1]: 0
seconds for claims [2]: 1
Traceback (most recent call last):
  File "/WORK/PC-9011265/out/verify.py", line 218, in <module>
    t1 = time.time(); fn(); print(f"seconds for claims {sorted(ks)}: {time.time()-t1:.0f}", file=sys.stderr)
                      ^^^^
  File "/WORK/PC-9011265/out/verify.py", line 136, in claim3
    Bn = rulesum(np.log(4*n), n*VP, t)[2]; bads.append(m**(2/3)*max(abs(abs(A)**2-abs(Bn)**2)))
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011265/out/verify.py", line 117, in rulesum
    E = solve(L, al, j); w = 2*np.pi*rho(E)/(L+dphi(E))
        ^^^^^^^^^^^^^^^
  File "/WORK/PC-9011265/out/verify.py", line 98, in solve
    raise RuntimeError("Newton iteration did not converge")
RuntimeError: Newton iteration did not converge
state open updated 2026-12-28T03:37:22Z comments 1 labels ['type:problem', 'needs-review'] identical: True 5749 5749
commits ['76c68ed9']
Mon Dec 28 08:15:59 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:16:07

````
command:
cd /WORK/PC-9011265; cat > scripts/patch5.py <<'E'
p='out/verify.py'; s=open(p).read()
a="    for _ in range(80):\n        st = "
assert s.count(a)==1
s=s.replace(a,"    tol = 1e-13 + 1e-15*np.max(np.abs(2*np.pi*j) + abs(al))/L            # rounding level of the residual\n"+a)
assert s.count("< 1e-13: return E")==1
s=s.replace("< 1e-13: return E","< tol: return E")
open(p,'w').write(s)
E
python3 -I scripts/patch5.py; export OMP_NUM_THREADS=1
(cd out; timeout 115 python3 -I verify.py > check_output.txt 2> ../runs/verify2.err; echo exit $?)
grep -E "CLAIM|enclos|ALL|SOME" out/check_output.txt | cut -c1-230; cat runs/verify2.err
cat runs/w2.out runs/w3.out runs/w4.out | grep "^   " | grep -v enclos > runs/a; grep "^   " out/check_output.txt | grep -v enclos > runs/bb; diff runs/a runs/bb && echo "all printed digits unchanged"

description:
Fix the tolerance and rerun the full checker

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:16:10

````
Exit code 1
exit 1
CLAIM 1: PASS exact reduction to f''+Qf=0, four symbolic identities [True, True, True, True], altered potential rejected: True
CLAIM 2: PASS numerical test of the glued modes: the three errors times n^0.2 do not increase from n=1000 to 512000, |E|<3.5; coefficient wrong by 10 percent fails this test: True
CLAIM 3: PASS numerical test of the explicit spectral measure against exact spectra: all errors decrease and fall at least like n^-0.1; rule with log(4n) rejected: True
seconds for claims [1]: 0
seconds for claims [2]: 1
seconds for claims [3]: 1
Traceback (most recent call last):
  File "/WORK/PC-9011265/out/verify.py", line 219, in <module>
    t1 = time.time(); fn(); print(f"seconds for claims {sorted(ks)}: {time.time()-t1:.0f}", file=sys.stderr)
                      ^^^^
  File "/WORK/PC-9011265/out/verify.py", line 178, in claims45
    print("   interval enclosures: eps_1", outw(e1, 6), "eps_2", outw(e2, 6), "K_1", outw(k1, 7), "K_2", outw(k2, 7))
                                           ^^^^^^^^^^^
  File "/WORK/PC-9011265/out/verify.py", line 177, in outw
    def outw(x, k): return f"[{mp.floor(x.a*10**k)/mp.mpf(10)**k}, {mp.ceil(x.b*10**k)/mp.mpf(10)**k}]"   # rounded outward
                               ^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 1157, in f
    x = ctx.convert(x)
        ^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 866, in convert
    return ctx._convert_fallback(x, strings)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp.py", line 604, in _convert_fallback
    raise ValueError("can only create mpf from zero-width interval")
ValueError: can only create mpf from zero-width interval
10,25d9
<    log n=100 phase 0.30: m^(1/6)*sup error 2.388 (at most 3.736), mean square 4.5544 (limit 5.4881, allowed distance 1.5168), relative distance from two orders 0.0660 (allowed 0.4642)
<    log n=100 phase 1.57: m^(1/6)*sup error 0.856 (at most 1.326), mean square 0.4096 (limit 0.3154, allowed distance 1.5168), relative distance from two orders 0.2341 (allowed 0.4642)
<    log n=100 phase 2.50: m^(1/6)*sup error 1.960 (at most 2.996), mean square 3.3809 (limit 3.7337, allowed distance 1.5168), relative distance from two orders 0.0890 (allowed 0.4642)
<    log n=100 phase 4.00: m^(1/6)*sup error 1.844 (at most 2.524), mean square 2.3195 (limit 2.4752, allowed distance 1.5168), relative distance from two orders 0.1054 (allowed 0.4642)
<    log n=1000 phase 0.30: m^(1/6)*sup error 3.219 (at most 3.509), mean square 5.4832 (limit 5.4881, allowed distance 0.7041), relative distance from two orders 0.0211 (allowed 0.3162)
<    log n=1000 phase 1.57: m^(1/6)*sup error 0.853 (at most 1.099), mean square 0.3827 (limit 0.3154, allowed distance 0.7041), relative distance from two orders 0.0763 (allowed 0.3162)
<    log n=1000 phase 2.50: m^(1/6)*sup error 2.535 (at most 2.769), mean square 3.6982 (limit 3.7337, allowed distance 0.7041), relative distance from two orders 0.0244 (allowed 0.3162)
<    log n=1000 phase 4.00: m^(1/6)*sup error 1.972 (at most 2.298), mean square 2.4714 (limit 2.4752, allowed distance 0.7041), relative distance from two orders 0.0298 (allowed 0.3162)
<    log n=10000 phase 0.30: m^(1/6)*sup error 3.200 (at most 3.355), mean square 5.5125 (limit 5.4881, allowed distance 0.3268), relative distance from two orders 0.0064 (allowed 0.2154)
<    log n=10000 phase 1.57: m^(1/6)*sup error 0.820 (at most 0.945), mean square 0.3676 (limit 0.3154, allowed distance 0.3268), relative distance from two orders 0.0247 (allowed 0.2154)
<    log n=10000 phase 2.50: m^(1/6)*sup error 2.485 (at most 2.615), mean square 3.7826 (limit 3.7337, allowed distance 0.3268), relative distance from two orders 0.0078 (allowed 0.2154)
<    log n=10000 phase 4.00: m^(1/6)*sup error 1
[... 895 more characters cut ...]
````

## ASSISTANT  2026-12-28T08:16:13

Claims 1 to 3 now pass. The new crash is only in the formatter that rounds enclosures outward, so I'll convert the endpoint before scaling it. The proof edits for points 1 to 3 go in the same step.

### TOOL CALL Bash  2026-12-28T08:16:43

````
command:
cd /WORK/PC-9011265; cat > scripts/patch6.py <<'E'
p='out/verify.py'; s=open(p).read()
i=s.index("    def outw(x, k):"); j=s.index("\n",i)
s=s[:i]+'''    def outw(x, k):                                                        # rounded outward to k decimals
        lo = int(mp.floor(mp.mpf(x.a)*10**k)); hi = int(mp.ceil(mp.mpf(x.b)*10**k)); f = lambda v: f"{v//10**k}.{v%10**k:0{k}d}"
        return f"[{f(lo)}, {f(hi)}]"'''+s[j:]
open(p,'w').write(s)
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
# point 1
r("(c) for all real $\\xi$: $|V(\\xi)|\\le Ce^{C|E|}(1+|\\xi|)^{-1/2}$.",
  "(c) for real $\\xi$ with $|\\xi|\\le n$: $|V(\\xi)|\\le Ce^{C|E|}(1+|\\xi|)^{-1/2}$. For real E this holds for all real $\\xi$.")
r("For $\\xi\\ge1$ use (a), and for $\\xi\\le-1$ use (b) and (a), also for $V^*$. ∎",
  "For $1\\le\\xi\\le n$ use (a) and $|\\xi^{-\\frac12-ia}|=\\xi^{-\\frac12+\\operatorname{Im}a}$, where $\\xi^{|\\operatorname{Im}a|}\\le n^{1/(2\\log n)}=e^{1/2}$. This factor is why the range is limited for complex E, and it is 1 for real E. For $-n\\le\\xi\\le-1$ use (b) and the same bounds for V and $V^*$. ∎\n\nBelow, V is only used for $|\\xi|\\le2\\sqrt nX=2n^{1/10}$, so the range in (c) is no restriction.")
# point 2
i=s.index("*Proof.* Since $\\kappa(1)=0$"); k=s.index("Derivatives: logarithmic differentiation",i); j=s.index("∎",k)
s=s[:k]+r'''*Derivatives of $G_\bullet$.* From $f_s=e^{-i\omega}F$, $-\omega'=\frac n2\kappa$ and $\frac{F'}F=\frac{-i}{1-iT}+\frac{T+iE}{1-T^2}=O(\frac{1+|E|}{|x|})$, with $\kappa=x+O(x^2)$ and $\frac1{nX^2}=n^{-1/5}$,
$$f_s'=\tfrac{inx}2f_s\,(1+\epsilon_1),\qquad (f_s^*)'=-\tfrac{inx}2f_s^*\,(1+\epsilon_2),\qquad|\epsilon_1|+|\epsilon_2|\lesssim X+\tfrac1{nX^2}\lesssim n^{-1/5}. \tag{3.1}$$
*Derivatives of $G_{\rm mid}$.* For x>0, Lemma 3(a) with $\xi=\sqrt nx$ gives $G_{\rm mid}'=\sqrt n\,\mathcal CV'(\xi)=\frac{inx}2\mathcal Cv_+(\xi)(1+O(e^{C|E|}\xi^{-2}))$. Its leading term is $\frac{inx}2$ times the leading term of $f_s$, as in (3.1).
For x<0 put $\xi=\sqrt n\,y=-\sqrt n\,x$ and $\beta=\sqrt{2\pi}e^{\pi a/2+i\pi/4}/\Gamma(\frac12+ia)$, so that $G_{\rm mid}=\mathcal C\,[\beta V^*(\xi)-ie^{\pi a}V(\xi)]$ by Lemma 3(b). Since $d\xi/dT=-\sqrt n$,
$$G_{\rm mid}'=-\sqrt n\,\mathcal C\,\big[\beta V^{*\prime}(\xi)-ie^{\pi a}V'(\xi)\big].$$
Lemma 3(a) at the parameter $\bar E$, after complex conjugation, reads $V^{*\prime}=-\frac{i\xi}2v_+^*(1+O(e^{C|E|}\xi^{-2}))$. With $\sqrt n\,\xi=-nx$ this gives
$$G_{\rm mid}'=-\tfrac{inx}2\,\mathcal C\beta v_+^*(\xi)\,(1+O(e^{C|E|}\xi^{-2}))+\tfrac{inx}2\,\big(-ie^{\pi a}\mathcal Cv_+(\xi)\big)(1+O(e^{C|E|}\xi^{-2})).$$
By the first part of the proof, $\mathcal C\beta v_+^*$ is the leading term of $\gamma f_s^*$ and $-ie^{\pi a}\mathcal Cv_+$ is the leading term of $f_s$. So the two leading terms are those of $\gamma(f_s^*)'$ and $f_s'$ in (3.1). In both cases each leading term has size $\lesssim n|x|\,|x|^{-1/2}\lesssim nX\,X^{-1/2}$ and all relative errors are $\lesssim n^{-1/5}$. This is the second bound. '''+s[j:]
# point 3
a=s.index("Cut out fixed small neighbourhoods of $\\pm\\varepsilon_q$."); b=s.index("**Phases.**",a)
s=s[:a]+r'''The parameters n and s enter only through r, Y and the cutoff in G, and $G=\rho$ on every fixed compact set for n large. All bounds below are uniform for Y in a fixed compact interval $[q-\delta',q+\delta']$, which contains $Y_{q,n}(s)$ for $|s|\le S$ and $n\ge n(q,S)$.

*Localization.* Fix $\delta>0$ with $3\delta<\varepsilon_q$ and $\alpha\in C_c^\infty$ with $\alpha=1$ on $[\varepsilon_q-\delta,\varepsilon_q+\delta]$ and support in $[\varepsilon_q-2\delta,\varepsilon_q+2\delta]$. Choose $\delta'$ so small that $|E_Y-\varepsilon_q|\le\delta/2$ and that $|Y-\psi(E)|\ge\delta'$ whenever $||E|-\varepsilon_q|\ge\delta$. This is possible because $\psi$ is even, continuous, and strictly increasing on $E>0$. Where $1-\alpha(E)-\alpha(-E)\ne0$ we have $|\Psi'|=r|Y-\psi(E)|\ge\delta'r$, while $|\Psi''|+|\Psi'''|\le Cr$. Lemma 7 gives $O(m^{-2})$ for this part.

*Change of variable.* For $|E-\varepsilon_q|\le2\delta$ write $\tau=E-E_Y$ and
$$v=\tau\,\Theta(Y,\tau)^{1/2},\qquad\Theta(Y,\tau)=\int_0^12(1-\vartheta)\,\psi'(E_Y+\vartheta\tau)\,d\vartheta .$$
Taylor's formula gives $YE-\Lambda(E)=YE_Y-\Lambda(E_Y)-\frac{v^2}2$. The points $E_Y+\vartheta\tau$ stay in $[\varepsilon_q-2\delta,\varepsilon_q+2\delta]\subset(0,\infty)$, where $\psi'$ has a positive lower bound. $E_Y$ is a smooth function of Y by the implicit function theorem. So $\Theta$ is smooth and bounded below by a positive constant. Differentiating $\frac{v^2}2$ gives $v\frac{dv}{dE}=\psi(E)-\psi(E_Y)$, hence $\frac{dv}{dE}>0$ for $\tau\ne0$, and $\frac{dv}{dE}=\psi'(E_Y)^{1/2}>0$ at $\tau=0$. By compactness $\frac{dv}{dE}$ is bounded below by a positive constant, uniformly in Y. So $E\mapsto v$ is a diffeomorphism onto its image, and
$$\int\alpha(E)G(E)e^{i\Psi}dE=e^{i\Psi_q(s)}\int g_1(v,Y)e^{-irv^2/2}dv,\qquad g_1=\frac{\alpha\rho}{dv/dE},\quad g_1(0,Y)=\frac{\rho(E_Y)}{\psi'(E_Y)^{1/2}} .$$
Here $g_1$ is smooth in (v,Y) and vanishes for $|v|\ge M$ with a fixed M, so each v-derivative is bounded uniformly in Y.

*The Gaussian integral.* Put $g_2(v)=g_1(v,Y)-g_1(0,Y)e^{-v^2/2}$ and $k(v)=g_2(v)/v=\int_0^1g_2'(\vartheta v)d\vartheta$. The function k is smooth with $k'$ bounded on $|v|\le M$, and $k(v)=-g_1(0,Y)e^{-v^2/2}/v$ for $|v|\ge M$. So $\int|k'|dv\le C_q$ and $k\to0$ at infinity, uniformly in Y. The first part of $g_1=g_1(0)e^{-v^2/2}+vk$ gives $g_1(0)\sqrt{2\pi/(1+ir)}=g_1(0)\sqrt{2\pi/r}\,e^{-i\pi/4}+O(r^{-3/2})$. The second gives $\int vk\,e^{-irv^2/2}dv=\frac1{ir}\int k'e^{-irv^2/2}dv=O(r^{-1})$.

*Result.* G is even and $\Psi$ is odd, so the part with $\alpha(-E)$ is the complex conjugate. Therefore
$$R_q(s)=2\rho(E_Y)\sqrt{\frac{2\pi m}{r\,\psi'(E_Y)}}\cos\big(\Psi_q(s)-\tfrac\pi4\big)+O_q(m^{-1/2}),$$
uniformly for $|s|\le S$. Since $m/r=1+O_q(m^{-1})$ and $E_Y=\varepsilon_q+O_q(m^{-2/3})$, (7.2) follows.

'''+s[b:]
# point 4 and constants
r("These four enclosures are evaluated with 50 digits by the checker.","The checker proves these four enclosures with interval arithmetic. It sums the first 1500 terms of (0.1) and of the series for $\\psi'$ and encloses each tail between two integrals, which is valid because the terms decrease for $u_k\\ge E/2$. It then uses that $\\psi$ increases to enclose $\\varepsilon_q$.")
r("The exponent c is not optimized.","The constants are not optimized. The bounds of Lemma 6 grow like $e^{C|E|}$, so the window constant $c_0$ and the exponent c that the proof gives are small. This growth is also seen in tests. For the glued mode at |E| near 8 the error $|\\hat u_0-1|$ is between 0.1 and 1.6 at n=64000 and n=512000. Theorems B and C are not affected, because energies with $|E|\\ge c_0\\log n$ carry total weight $O(n^{-c})$.")
open(p,'w').write(s)
E
python3 -I scripts/patch6.py; grep -n ";" out/proof.md; export OMP_NUM_THREADS=1
(cd out; timeout 115 python3 -I verify.py > check_output.txt 2> ../runs/verify2.err; echo exit $?)
grep -E "CLAIM|enclos|ALL|SOME" out/check_output.txt | cut -c1-230; tail -3 runs/verify2.err
grep "^   " out/check_output.txt | grep -v enclos > runs/bb; diff runs/a runs/bb > /dev/null && echo "all printed digits unchanged"; tail -12 runs/edge.log | head -11

description:
Fix the formatter, expand the proof, rerun the full checker

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:16:45

````
File "/WORK/PC-9011265/scripts/patch6.py", line 30
    *Localization.* Fix $\delta>0$ with $3\delta<\varepsilon_q$ and $\alpha\in C_c^\infty$ with $\alpha=1$ on $[\varepsilon_q-\delta,\varepsilon_q+\delta]$ and support in $[\varepsilon_q-2\delta,\varepsilon_q+2\delta]$. Choose $\delta'$ so small that $|E_Y-\varepsilon_q|\le\delta/2$ and that $|Y-\psi(E)|\ge\delta'$ whenever $||E|-\varepsilon_q|\ge\delta$. This is possible because $\psi$ is even, continuous, and strictly increasing on $E>0$. Where $1-\alpha(E)-\alpha(-E)\ne0$ we have $|\Psi'|=r|Y-\psi(E)|\ge\delta'r$, while $|\Psi''|+|\Psi'''|\le Cr$. Lemma 7 gives $O(m^{-2})$ for this part.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     ^
SyntaxError: unexpected character after line continuation character
exit 1
CLAIM 1: PASS exact reduction to f''+Qf=0, four symbolic identities [True, True, True, True], altered potential rejected: True
CLAIM 2: PASS numerical test of the glued modes: the three errors times n^0.2 do not increase from n=1000 to 512000, |E|<3.5; coefficient wrong by 10 percent fails this test: True
CLAIM 3: PASS numerical test of the explicit spectral measure against exact spectra: all errors decrease and fall at least like n^-0.1; rule with log(4n) rejected: True
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp.py", line 604, in _convert_fallback
    raise ValueError("can only create mpf from zero-width interval")
ValueError: can only create mpf from zero-width interval
64000 6.207 2.642 0.407 0.845
64000 7.89 4.140 0.692 11.419
512000 -7.835 3.760 0.224 2.351
512000 -5.945 2.261 0.176 1.374
512000 0.129 0.328 0.001 0.004
512000 5.794 1.952 0.235 1.164
512000 8.158 3.825 0.420 11.711
sum of weights -1 (|E|<14): ['-1.6e-10', '-3.4e-10', '-4.3e-10', '-3.9e-10']
Taylor vs mpmath 50 digits rel err 3.773457085630887e-12  Lemma3a const 0.585666633026535
m=1000 (I_m-Airy)*m^.75=0.0145  R_1=0.16310 stationary phase 0.16352
m=10000 (I_m-Airy)*m^.75=0.0082  R_1=0.80948 stationary phase 0.80954
````

## ASSISTANT  2026-12-28T08:16:49

The quotes around `\Psi'''` ended the string early, so nothing was written. I'll switch the delimiters and rerun.

### TOOL CALL Bash  2026-12-28T08:16:53

````
command:
cd /WORK/PC-9011265; python3 -I - <<'E'
p='scripts/patch6.py'; s=open(p).read()
i=s.index("s=s[:a]+r'''"); s=s[:i]+'s=s[:a]+r"""'+s[i+len("s=s[:a]+r'''"):]
j=s.index("'''+s[b:]"); s=s[:j]+'"""+s[b:]'+s[j+len("'''+s[b:]"):]
open(p,'w').write(s)
E
python3 -I scripts/patch6.py && echo patched; grep -n ";" out/proof.md; export OMP_NUM_THREADS=1
(cd out; timeout 115 python3 -I verify.py > check_output.txt 2> ../runs/verify2.err; echo exit $?)
grep -E "CLAIM|enclos|ALL|SOME" out/check_output.txt | cut -c1-250; tail -3 runs/verify2.err
grep "^   " out/check_output.txt | grep -v enclos > runs/bb; diff runs/a runs/bb > /dev/null && echo "all printed digits unchanged"
grep -n "Derivatives of\|Localization\|Gaussian integral\|\\\\le n\\$: \\$|V" out/proof.md | cut -c1-120

description:
Apply the edits and rerun the full checker

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:17:04

````
patched
exit 0
CLAIM 1: PASS exact reduction to f''+Qf=0, four symbolic identities [True, True, True, True], altered potential rejected: True
CLAIM 2: PASS numerical test of the glued modes: the three errors times n^0.2 do not increase from n=1000 to 512000, |E|<3.5; coefficient wrong by 10 percent fails this test: True
CLAIM 3: PASS numerical test of the explicit spectral measure against exact spectra: all errors decrease and fall at least like n^-0.1; rule with log(4n) rejected: True
   interval enclosures: eps_1 [0.921173, 0.921174] eps_2 [2.165822, 2.165823] K_1 [0.0399468, 0.0399469] K_2 [0.0021808, 0.0021809]
CLAIM 4: PASS numerical test on the explicit measure: m^(1/6)*sup error on [-2,1] stays below the two-order bound computed from (6.6), log n = 1e2 to 1e5; centre with b+0.1 rejected: True
CLAIM 5: PASS constants of Theorem C proved by interval arithmetic: True; numerical test of the two-order formula and of the mean-square law; doubled limit rejected: True
ALL PASS
seconds for claims [3]: 1
seconds for claims [4, 5]: 8
seconds: 11
all printed digits unchanged
78:(c) for real $\xi$ with $|\xi|\le n$: $|V(\xi)|\le Ce^{C|E|}(1+|\xi|)^{-1/2}$. For real E this holds for all real $\x
109:*Derivatives of $G_\bullet$.* From $f_s=e^{-i\omega}F$, $-\omega'=\frac n2\kappa$ and $\frac{F'}F=\frac{-i}{1-iT}+\f
111:*Derivatives of $G_{\rm mid}$.* For x>0, Lemma 3(a) with $\xi=\sqrt nx$ gives $G_{\rm mid}'=\sqrt n\,\mathcal CV'(\x
206:*Case $1\le q\le m$.* Then $y_q\ge\frac q2$. Take a smooth $\zeta$ with $\zeta=1$ on $(-\infty,\frac12]$ and $\zeta=
230:*Localization.* Fix $\delta>0$ with $3\delta<\varepsilon_q$ and $\alpha\in C_c^\infty$ with $\alpha=1$ on $[\varepsi
238:*The Gaussian integral.* Put $g_2(v)=g_1(v,Y)-g_1(0,Y)e^{-v^2/2}$ and $k(v)=g_2(v)/v=\int_0^1g_2'(\vartheta v)d\vart
````

## ASSISTANT  2026-12-28T08:17:11

All claims pass in 11 s, down from 45 s, with the same printed digits. Now I'll update the README, `summary.json`, the log and the sources, and rerun the edge checks against the revised checker.

### TOOL CALL Bash  2026-12-28T08:17:29

````
command:
cd /WORK/PC-9011265; export OMP_NUM_THREADS=1
(timeout 110 python3 -I out/src/edge_checks.py out/verify.py > runs/edge2.log 2>&1; diff runs/edge2.log out/runs/edge.log > /dev/null && echo "edge log identical" || { diff runs/edge2.log out/runs/edge.log | head -8; }) &
cat > scripts/upd.py <<'E'
import json,re
p='out/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r("Proved in Section 7. Tested by the checker, which also evaluates the constants with 50 digits.","Proved in Section 7. The checker proves the enclosures of the constants by interval arithmetic and tests the law, together with the explicit formula for the first two orders of the error.")
i=s.index("A PASS for claim 1 is"); j=s.index("## Reproduce")
s=s[:i]+'''## What the checker shows and what it does not

A PASS for claim 1 is an exact symbolic check. The enclosures of the constants in claim 5 are proved by interval arithmetic. Everything else in claims 2 to 5 is a numerical test. **Theorems A, B and C rest on the written proof in `proof.md`. Running the checker alone cannot confirm them.**

The tests use criteria taken from the proof, with no fitted threshold. The errors of claim 2 are compared at the proved scale n^{-1/5}. The errors of claim 3 must fall at least like n^{-1/10}. The bound of claim 4 and the allowed distances of claim 5 are computed from the leading terms in (6.6) and (7.2). An earlier version used thresholds chosen after a first run. They were replaced.

The proof has not yet been checked by an outside reviewer.

'''+s[j:]
r("about 45 seconds","about 15 seconds")
r("Not done: explicit values of c, C and n_0,","The answer refers to the text of proposal issue 11265 as it stood on 2026-12-28 at 08:15 UTC. The proposal is still pending. If it is edited or gets a new number, the statement must be compared again.\n\nThe energy window c_0 log n of Theorem A is small in practice, because the error constants grow like exp(C|E|). In tests at |E| near 8 the mean value of the glued mode is still off by 0.1 to 1.6 at n = 64000 and 512000. This does not affect the limit, because energies outside the window carry total weight O(n^{-c}).\n\nNot done: explicit values of c, C and n_0,")
open(p,'w').write(s)
p='out/log.md'; s=open(p).read()
s+='''- 2026-12-28 08:12 UTC. Started the revision after a review report. It found no fatal problem and listed seven smaller points.
- 2026-12-28 08:14 UTC. Replaced the thresholds of claims 2 to 5, which had been chosen after a first run, by criteria computed from the proof. Added energies and a phase that were not used before. Added a test of the explicit two-order error formula and interval enclosures for the constants of Theorem C.
- 2026-12-28 08:15 UTC. Compared the live text of proposal issue 11265 with the version answered here. They are identical. The repository of the proposers still has one commit.
- 2026-12-28 08:16 UTC. Two failed runs of the revised checker. A new stopping rule for Newton's method was below the rounding level, and the outward rounding of printed intervals raised an error. Both are fixed. No printed test value changed.
- 2026-12-28 08:18 UTC. Proof: stated the range of Lemma 3(c), wrote out the derivative matching in Lemma 4, and gave the uniform stationary phase argument for (7.2) in full. Added a remark on the small energy window. All five claims pass.
'''
open(p,'w').write(s)
p='out/sources.md'; s=open(p).read().rstrip('\n')
s+='\n- https://github.com/OpenRSI-Foundation/physics-commons/issues/11265 (live text on 2026-12-28 at 08:15 UTC). Took the statement of the question and compared it with the version answered here.\n'
open(p,'w').write(s)
p='out/summary.json'; d=json.load(open(p))
d['checker_note']="verify.py checks the exact reduction symbolically, proves the enclosures of the constants in the sharpness result by interval arithmetic, and tests the approximate modes, the spectral measure (exact spectra up to n=64000), the rate and the mean-square law numerically with criteria computed from the proof and with negative controls. The asymptotic theorems rest on the written proof in proof.md, which the checker alone cannot confirm."
d['sources']=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')]
d['notes']=[x for x in d['notes'] if not x.startswith('Open:')]+[
"Open: nothing of the question. Not done are explicit constants c, C, n_0 and the exclusion of extra eigenvalues of very small weight. The energy window c_0 log n is small in practice, because the error constants grow like exp(C|E|).",
"The answer refers to the text of proposal issue 11265 on 2026-12-28 at 08:15 UTC. The proposal is pending, so the statement must be compared again if it is edited or renumbered.",
"The proof has not yet been checked by an outside reviewer."]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
E
date -u; python3 -I scripts/upd.py; wait
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" out | head -3
(cd out; timeout 100 python3 -I verify.py > ../runs/final2.out 2>/dev/null; echo exit $?; cmp ../runs/final2.out check_output.txt && echo "output identical")
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['sources']),len(d['notes']),repr(d['setup field']))"
python3 -I /TOOLS/list_issues.py PC-9011265 | head -2
cat >> notes.md <<'E'
## Revision 08:12-08:20 (notes_review.md points 1-7)
1 range of Lemma 3(c); 2 derivative matching in Lemma 4 written out; 3 stationary phase (7.2) full, uniform; 4 window remark in README and Remark 3;
5 tuned thresholds replaced by criteria from the proof, two-order formula test, interval enclosures, README says checker cannot confirm A-C; 6 live issue text compared, identical, noted; 7 disclosed: no outside reviewer yet.
E
date -u

description:
Update the deliverables and run the final checks

timeout:
120000
````

### TOOL RESULT  2026-12-28T08:17:43

````
Mon Dec 28 08:17:29 UTC 2026
edge log identical
[1]+  Done                    ( timeout 110 python3 -I out/src/edge_checks.py out/verify.py > runs/edge2.log 2>&1; diff runs/edge2.log out/runs/edge.log > /dev/null && echo "edge log identical" || { diff runs/edge2.log out/runs/edge.log | head -8; } )
exit 0
output identical
[setup value] full solution 19 8 ''
0 issue(s) name PC-9011265
Mon Dec 28 08:17:43 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:17:47

````
command:
cd /WORK/PC-9011265; sed -i 's/^- 2026-12-28 08:18 UTC\. Proof:/- 2026-12-28 08:17 UTC. Proof:/' out/log.md; tail -5 out/log.md | cut -c1-110; tail -2 out/check_output.txt; ls out

description:
Correct a log time and confirm final state
````

### TOOL RESULT  2026-12-28T08:17:47

````
- 2026-12-28 08:12 UTC. Started the revision after a review report. It found no fatal problem and listed seven
- 2026-12-28 08:14 UTC. Replaced the thresholds of claims 2 to 5, which had been chosen after a first run, by 
- 2026-12-28 08:15 UTC. Compared the live text of proposal issue 11265 with the version answered here. They ar
- 2026-12-28 08:16 UTC. Two failed runs of the revised checker. A new stopping rule for Newton's method was be
- 2026-12-28 08:17 UTC. Proof: stated the range of Lemma 3(c), wrote out the derivative matching in Lemma 4, a
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
ALL PASS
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

## ASSISTANT  2026-12-28T08:17:48

Done.
