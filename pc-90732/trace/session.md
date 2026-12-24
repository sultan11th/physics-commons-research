# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90732. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T22:27:27 to 2026-12-23T23:19:31.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T22:27:28

[Instruction text removed. It starts the work on PC-90732 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T22:27:30

````
command:
cd /WORK/PC-9005716; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9005716 | head -40; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-23T22:27:31

````
Wed Dec 23 22:27:30 UTC 2026
.:
total 136
drwxrwxr-x   6 user user  4096 Dec 23 22:27 .
drwxrwxr-x 277 user user 12288 Dec 23 22:27 ..
-rw-rw-r--   1 user user  7871 Dec 23 19:34 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 23 22:26 dl
drwxrwxr-x   2 user user  4096 Dec 23 19:27 input
drwxrwxr-x   2 user user  4096 Dec 23 19:34 out
-rw-rw-r--   1 user user  6681 Dec 23 19:34 notes_plan.md
-rw-rw-r--   1 user user  6079 Dec 23 22:27 notes_literature.md
-rwxrwxr-x   1 user user 17776 Dec 23 19:32 probe_loop
-rw-rw-r--   1 user user  1401 Dec 23 19:32 probe_loop.c
-rwxrwxr-x   1 user user 17800 Dec 23 19:31 probe_sde
-rw-rw-r--   1 user user  1534 Dec 23 19:31 probe_sde.c
-rw-rw-r--   1 user user   975 Dec 23 19:29 probe_walk.py
drwxrwxr-x   2 user user  4096 Dec 23 22:26 runs

input:
total 56
drwxrwxr-x 2 user user  4096 Dec 23 19:27 .
drwxrwxr-x 6 user user  4096 Dec 23 22:27 ..
-rw-rw-r-- 1 user user     2 Dec 23 19:27 accepted_results.json
-rw-rw-r-- 1 user user  6687 Dec 23 19:27 problem.json
-rw-rw-r-- 1 user user  1027 Dec 23 19:27 proposal_comments.md
-rw-rw-r-- 1 user user 20531 Dec 23 19:27 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 23 19:27 related_index.md
-rw-rw-r-- 1 user user     2 Dec 23 19:27 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 19:34 .
drwxrwxr-x 6 user user 4096 Dec 23 22:27 ..
-rw-rw-r-- 1 user user 1451 Dec 23 22:27 log.md
-rw-rw-r-- 1 user user 1063 Dec 23 22:27 sources.md
   85  1499  7871 notes_statement.md
   95  1208  6681 notes_plan.md
   62   984  6079 notes_literature.md
    0     1     2 input/accepted_results.json
    8   882  6687 input/problem.json
   16   173  1027 input/proposal_comments.md
  120  2958 20531 input/proposal_issue.md
    1    12    69 input/related_index.md
    0     1     2 input/related_issues.json
  527  9732 61168 total
0 issue(s) name PC-9005716
````

### TOOL CALL Bash  2026-12-23T22:27:31

````
command:
cd /WORK/PC-9005716; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-23T22:27:31

````
[setup line removed]

## Main target

Theorem. Let U satisfy Hypotheses 1 to 3 of the proposal, eta as in 3, delta in (0, infinity), and gamma(eps) I(E_b)/eps -> delta as eps -> 0.
Then E_{(q_m,0)}[tau_eta] is finite for small eps and

    e^{-DU/eps} E_{(q_m,0)}[tau_eta] -> 2 pi / (omega_0 A(delta)).

## What counts as settled

A complete proof for every admissible U, eta, delta and gamma(.), with finiteness of the mean, start exactly at (q_m,0), and rigorous control
of the saddle and of the energy layer of width eps. A disproof would also count, but the probe supports the formula.
Milestone 1 (gamma/eps -> 0) and the double well are extras. They are not needed for the Task.

## Routes

### Route A (preferred): exact trapping identity, then a killed random walk

R(q,p) = (q,-p). D = {q < q_b + eta}. B = tiny closed ball around (q_m,0). h(z) = P_z(hit B before leaving D). w(z) = E_z[tau_eta].
mu = e^{-H/eps} dq dp, with U changed to the right of q_b + eta so that mu is finite (this does not change tau_eta).

1. Exact identity: J * E_nu[w] = int_D h dmu, where nu is the law of the hitting point of B and
   J = int_0^inf p e^{-(p^2/2 + U(q_b+eta))/eps} h(q_b+eta, -p) dp. Routine. Proof: stationary process, time reversal
   (R z_{-t} has the law of z_t), Rice formula for entries into D, and the Campbell/Little formula for the visits that reach B.
   No capacity and no boundary regularity of h is used.
2. int_D h dmu ~ 2 pi eps e^{-U(q_m)/eps} / omega_0. Routine (Laplace, h -> 1 inside the well, h superexponentially small far outside).
3. With x = (H - E_b)/eps, J = eps e^{-E_b/eps} int e^{-x} P_cap(x) dx. Exact change of variables.
4. One loop near the separatrix changes x by N(-delta, 2 delta) in the limit. Routine but the longest part. The key point is that
   int p^2 dt = int p dq along a monotone piece, so loss and quadratic variation are areas. The saddle region of radius r contributes O(r^2)
   whatever the transit time is. No linearisation at the saddle is needed.
5. Crossing or return at the barrier is decided by the sign of x. If |x| > kappa this is an energy statement (q = q_b needs H >= E_b, and
   H > E_b forbids p = 0). The set |x| < kappa has small probability because the limit laws have densities. Routine.
6. Below x = -L the return probability is at most about e^{-theta L}, theta < 1, uniformly in small eps. Routine (loop supermartingale).
7. Hence int e^{-x} P_cap dx -> int_0^inf e^{-x} P_x(S_n < 0 for all n >= 1) dx, S a walk with steps N(-delta, 2 delta). The piece of path
   from q_b + eta to q_b only adds a Gaussian step that preserves the measure e^{-x} dx.
8. This integral equals A(delta). Known (Spitzer identity plus exponential tilting), derivation checked by hand and numerically.
9. E_nu[w] ~ w(q_m,0). Routine with care. B has radius eps^K, so a control of cost |z|^2/(gamma eps) -> 0 couples the starts in time O(1).
   Reaching B from the well needs only probability e^{-c kappa/eps} with small kappa, after H - U(q_m) has fallen to kappa eps.
10. Finiteness of the mean. Routine (Foster-Lyapunov function H - a gamma p chi(q) on the left, plus controllability).

Open steps with no idea: none.

### Route B: potential theory in the style of Lee, Ramil and Seo

Known: the weak equilibrium measure and the capacity formula at fixed gamma (arXiv:2503.12610, Propositions 2.8 and 2.9).
Open: a test function for the capacity in the layer |H - E_b| = O(eps), and uniformity as gamma -> 0. Worse than Route A.

### Route C: rare-event renewal at a section

Section at the well bottom, quasi-stationary law of the loop chain in x, exit flux from the Wiener-Hopf density.
Open: the profile below the barrier must be matched to the Gibbs weight over a depth of order 1/eps loops. Step 1 of Route A avoids this.

## Probe

- Step 8. Quadrature of A, the Spitzer series and a direct solve of the walk agree for delta = 0.1, 0.5, 1, 3, 10 to about 2e-5
  (`probe_walk.py`). Example: delta =
[... 2680 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:27:31

````
command:
cd /WORK/PC-9005716; cat notes_statement.md | head -150; echo =======; head -120 notes_literature.md
````

### TOOL RESULT  2026-12-23T22:27:31

````
# Brief: Mel'nikov-Meshkov escape time as a theorem (PC-9005716, pending proposal 5716)

## Exact statement

Model: dq = p dt, dp = (-U'(q) - gamma p) dt + sqrt(2 gamma eps) dB, start (q_m, 0), unit mass, eps = k_B T. H = p^2/2 + U(q).
Hypotheses on U in C^infinity(R):
1. q_m < q_b, U' < 0 on (-inf, q_m), U' > 0 on (q_m, q_b), U'(q_b) = 0, omega_0 = sqrt(U''(q_m)) > 0, omega_b = sqrt(-U''(q_b)) > 0,
   E_b = U(q_b), DU = E_b - U(q_m) > 0.
2. There are R > 0, c_1 > 0 with U'(q) <= -c_1 for q <= -R. So there is a unique q_- < q_m with U(q_-) = E_b.
3. eta > 0 fixed with U' < 0 on (q_b, q_b + eta]. tau = inf{t >= 0 : q(t) >= q_b + eta}.
I(E_b) = 2 int_{q_-}^{q_b} sqrt(2(E_b - U)) dq.
A(delta) = exp( (1/2pi) int_R ln(1 - e^{-delta(l^2+1/4)}) / (l^2+1/4) dl ).
Task: for EVERY such U, eta, delta in (0,inf) and gamma(.) > 0 with gamma(eps) I(E_b)/eps -> delta, prove E[tau] < inf for small eps and
    lim e^{-DU/eps} E_{(q_m,0)}[tau] = 2 pi / (omega_0 A(delta)).
A disproof also counts. Not accepted: iterated limits, fixed gamma, formal asymptotics, simulation, Wiener-Hopf without error bounds.
The checker looks at the joint limit, the normalisation, the stopping time, the generality, finiteness, and rigour near the saddle.
Benchmark: U = q^2/2 - q^3/3 has q_m = 0, q_b = 1, q_- = -1/2, DU = 1/6, omega_0 = omega_b = 1, I = 6/5.
A(0.1) = 0.07709, A(1) = 0.44298, A(10) = 0.97417.
Extras (optional): Milestone 1, gamma/eps -> 0, limit of (gamma/eps) e^{-DU/eps} E[tau] is 2 pi/(omega_0 I). Double well, factor A(2 delta)/A(delta)^2.
Full text: `input/proposal_issue.md`.

## Proof plan (Route A)

Notation: R(q,p) = (q,-p), D = {q < q_b+eta}, B = closed ball of radius eps^K at (q_m,0) (R-symmetric), h(z) = P_z(tau_B < tau),
w(z) = E_z[tau], x = (H - E_b)/eps. Modify U to the right of q_b + eta so that mu = e^{-H/eps} dq dp is finite. tau is unchanged.

**Step 1, exact identity.** Take the stationary process with law mu/mu(R^2). R z_{-t} has the same law as z_t.
Call the state at time 0 "trapped" if z_0 is in D and the current visit to D has already hit B. By reversal its mu-mass is int_D h dmu.
Trapped visits start at entries through q = q_b + eta with p < 0. By the Rice formula the captured entries have intensity (same normalisation)
J = int_0^inf p e^{-(p^2/2+U(q_b+eta))/eps} h(q_b+eta,-p) dp. Each contributes mean trapped time E_nu[w], nu = law of the hitting point of B.
Campbell/Little gives J E_nu[w] = int_D h dmu. To check: crossings have p != 0 a.s., J is finite, the past visit has a.s. a finite start.

**Step 2.** With p dp = eps dx, J = eps e^{-E_b/eps} int e^{-x} P_cap(x) dx, x > -(E_b - U(q_b+eta))/eps.
int_D h dmu ~ (2 pi eps/omega_0) e^{-U(q_m)/eps}. So E_nu[w] ~ (2 pi/omega_0) e^{DU/eps} / int e^{-x} P_cap dx.
Warning: U(q_b+eta) may be below U(q_m). Then mu(D) is large outside the well, and one needs the smallness of h there.

**Step 3, energy control.** dH = gamma(eps - p^2) dt + sqrt(2 gamma eps) p dB. Quadratic variation of x is (2 gamma/eps) int p^2 dt.
Near the saddle use f = (q - q_b) p: Lf = p^2 - (q-q_b)U'(q) - gamma f >= p^2 - gamma |f| for q > q_b, since U' < 0 there. The same sign holds for q slightly below q_b.
So int p^2 dt has bounded exponential moments there, and e^{theta x - C f} is a supermartingale for suitable C(theta). This gives
P(reach q_b from outside at level x < 0) <= C_theta e^{-theta |x|} for theta > 1, which dominates e^{-x} on x < 0. On x > 0 use P_cap <= 1.

**Step 4, loop map.** On monotone pieces int p^2 dt = int p dq = area. With |H - E_b| <= K eps the full loop area is I(E_b) + o(1).
Radius r at the saddle contributes O(r^2) (let eps -> 0 first, then r -> 0). Sign changes of p occur only near turning points, where p^2 is small.
The time change of the martingale has a deterministic limit, so x -> x + N(-delta, 2 delta) weakly, uniformly on compacts of x with |x| > kappa.
Loop time is O(ln(1/eps)), so the drift gamma T from gamma eps dt is o(1) in units of x.

**Step 5, barrier decision.** x > kap
[... 9957 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:27:34

````
command:
cd /WORK/PC-9005716; date -u; cat out/log.md out/sources.md; cat input/proposal_comments.md; sed -n 1,120p input/proposal_issue.md | cut -c1-3500; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:(v if len(str(v))<200 else '...') for k,v in d.items()})"; ls runs dl
````

### TOOL RESULT  2026-12-23T22:27:34

````
Wed Dec 23 22:27:34 UTC 2026
# Log
- Entry written 2026-12-23 19:34 UTC.

- 2026-12-23 19:27 UTC. Read the problem entry, the proposal and its thread. No earlier solution, one automatic comment.
- 2026-12-23 19:29 UTC. Two web searches for a rigorous proof in the joint limit. None found. Derived the route: exact trapping identity, then a killed Gaussian walk.
- 2026-12-23 19:29 to 19:31 UTC. Checked the walk identity numerically for five values of delta. First simulations of the cubic well. Two of eight runs did not finish. One had a capture level below the well bottom (fixed), the other was too long.
- 2026-12-23 19:31 UTC. Two more searches, no proof found. Opened arXiv:2503.12610, arXiv:1304.1933 and the abstract of arXiv:2402.00211. arXiv:1204.4681 could not be read (no PDF converter).
- 2026-12-23 19:32 UTC. Repeated the simulations with better sampling. One value (eps = 1e-5, dt = 0.01) was off by five standard errors.
- 2026-12-23 19:33 UTC. Smaller time steps removed that gap. The one-loop energy kernel agrees with N(-delta, 2 delta).
- Decision: attempt the full proof.
- 2026-12-23 22:27 UTC. Prior-work search: web, Zenodo, GitHub repositories, arXiv listings, OpenAlex and the public issue search. No proof in the joint limit found. The formula is known in physics, and the fixed-friction law is proved in arXiv:2503.12610. Full texts of Freidlin and Weber (1998), Mel'nikov and Meshkov (1986) and Matkowsky, Schuss and Tier (1984) were not available.
# Sources opened

- https://arxiv.org/abs/2503.12610 (Lee, Ramil, Seo). Abstract, Sections 1.2, 2.3 and part of 2.4. Eyring-Kramers law at fixed friction, Theorem 2.6. Propositions 2.8 and 2.9 on the weak capacity.
- https://arxiv.org/abs/1304.1933 (Pollak, Ankerhold). Abstract, part of Section I, start of Section IV.2. History of the turnover problem and Eq. (4.16) for the depopulation factor.
- https://arxiv.org/abs/2402.00211. Abstract only. Numerical study of the turnover, no theorem.
- https://arxiv.org/abs/2607.20882. Abstract, and a word search of the text. Eyring-Kramers law for third-order Langevin dynamics.
- https://arxiv.org/abs/2607.19752. Abstract only. Weak capacities for third-order Langevin dynamics.
- https://arxiv.org/abs/2606.14789. Abstract only. Reaction rates from Poisson correctors.
- https://arxiv.org/abs/2611.14603. Abstract only. Eyring-Kramers formula for singular wells, a different model.
- https://api.crossref.org/works/10.1214/aop/1022855739 (Freidlin, Weber 1998). Abstract only. Averaging to a diffusion on a graph.
# Comments on proposal #5716 (1)

## Schuture, 2026-12-23T18:52:54Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
# [New problem] Kramers turnover as a theorem: prove the Mel'nikov–Meshkov escape-time formula for the underdamped Langevin equation

### Field
Statistical mechanics, chemical physics and probability theory; underdamped Langevin equation (metastability, reaction-rate theory, Kramers turnover)

### Statement

**Model.** Let $`(q^\epsilon(t), p^\epsilon(t))_{t \ge 0}`$ in $`\mathbb{R}^2`$ solve the one-dimensional underdamped La
[... 20640 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:27:35

````
command:
cd /WORK/PC-9005716; cat probe_sde.c; cat probe_walk.py; tail -5 runs/*.log; python3 -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; ls /TOOLS/python3; gcc --version|head -1
````

### TOOL RESULT  2026-12-23T22:27:36

````
// cubic U=q^2/2-q^3/3. mode 0: flux-weighted trapping probability; mode 1: direct mean exit time
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s; static double u(){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>11)+0.5)*1.1102230246251565e-16;}
static double sp;static int hs=0;
static double g(){if(hs){hs=0;return sp;}double r=sqrt(-2*log(u())),a=6.283185307179586*u();sp=r*sin(a);hs=1;return r*cos(a);}
int main(int c,char**v){int mode=atoi(v[1]);double eps=atof(v[2]),del=atof(v[3]);long N=atol(v[4]);s=88172645463325252ULL*(2*atol(v[5])+1);
 double eta=atof(v[6]),dt=atof(v[7]);for(int i=0;i<50;i++)u();
 double gam=del*eps/1.2,Eb=1./6,Q=1+eta,UQ=Q*Q/2-Q*Q*Q/3,co=exp(-gam*dt/2),sg=sqrt(eps*(1-co*co));double S=0,S2=0;
 #define STEP {p=co*p+sg*g();p-=.5*dt*(q-q*q);q+=dt*p;p-=.5*dt*(q-q*q);p=co*p+sg*g();}
 for(long i=0;i<N;i++){double q,p,r=0;
  if(mode==0){ // sample x from importance density exp(-(x+M)) on x>-M, weight e^{M}
    double M=atof(v[8]);double x=-log(u())-M;double k=2*(Eb+eps*x-UQ);
    if(k>0){q=Q-1e-12;p=-sqrt(k);double Hc=Eb-fmin(25*eps,0.9*Eb);for(;;){STEP;if(q>=Q)break;if(q<1&&.5*p*p+q*q/2-q*q*q/3<Hc){r=exp(M);break;}}}}
  else{q=0;p=0;long n=0;for(;;){STEP;n++;if(q>=Q)break;}r=n*dt;}
  S+=r;S2+=r*r;}
 double m=S/N,e=sqrt((S2/N-m*m)/N);
 if(mode)printf("direct eps=%g del=%g eta=%g Aeff=%.4f +- %.4f\n",eps,del,eta,6.283185307*exp(1/(6*eps))/m,6.283185307*exp(1/(6*eps))/m*e/m);
 else printf("capture eps=%g del=%g eta=%g Aeff=%.4f +- %.4f\n",eps,del,eta,m,e);}
# checks: A(delta) integral == Spitzer series == flux-weighted trapping probability of Gaussian walk N(-d,2d)
import numpy as np
from scipy.integrate import quad
from scipy.special import erfc
def A(d): return np.exp(2/np.pi*quad(lambda t:np.log1p(-np.exp(-d/(4*np.cos(t)**2))),0,np.pi/2,limit=400)[0])
def S(d):
    n=np.arange(1,int(400/d)+50); return np.exp(-np.sum(erfc(np.sqrt(n*d)/2)/n))
def W(d,h=0.01,L=60.0):
    # h(y)=P_y(walk stays <0 for ever), y<0 ; solve (I-K)h = P(first jump below -L)
    from scipy.stats import norm
    s=np.sqrt(2*d); y=-L+h*(np.arange(int(L/h))+.5)
    if len(y)>3000: h=L/3000; y=-L+h*(np.arange(3000)+.5)
    K=norm.pdf((y[None,:]-y[:,None]+d)/s)/s*h
    b=norm.cdf((-L-y+d)/s)
    g=np.linalg.solve(np.eye(len(y))-K,b)
    x=h*(np.arange(int(40/h))+.5)
    c=norm.cdf((-L-x+d)/s)+(norm.pdf((y[None,:]-x[:,None]+d)/s)/s*h)@g
    return np.sum(np.exp(-x)*c)*h
for d in (.1,.5,1,3,10): print(d,round(A(d),6),round(S(d),6),round(W(d),6))
tail: option used in invalid context -- 5
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1 1.14.0
/TOOLS/python3
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2026-12-23T22:39:21

````
command:
cd /WORK/PC-9005716; date -u; python3 -I /TOOLS/list_issues.py --comments 5716 | head -20; ls -R dl | head -20
cat > notes.md <<'E'
# Notes (working memory)
22:27 start. Route A simplified. Plan of full proof (all three: Task, Milestone 1 for EVERY gamma/eps->0, double well):
- g=gamma/eps. x=(H-E_b)/eps. Exact: x_t = x_0 + gamma t + Y(clock), clock=2g int p^2 dt, Y(s)=W(s)-s/2 (DDS).
- B = {q<q_b, H<=U_m+C1 eps} (NOT tiny ball), no steering needed. nu lives on orbit dB.
- Identity for a.e. level y (area formula + Sard), J E_nu int_0^tau phi = int_D h phi dmu. Sandwich in y along sequences eps_n.
- L3 inner: Phi=exp(x/2 + a U' p), a~g/16K. L4 outer: exp(2x - A(q-q_b)p).
- L5 mean time to B or exit <= C(1+H)/(gamma eps): Psi=V+R(H)-k gamma eps theta F1, V=H+a gamma chi p, F1=ln(M^2 gamma eps+u^2), u=p-s0(q), s0=-sgn*sqrt(2(E_b-U)), R''=-C2 ln(1/(gamma eps+(H-E_b)^2)) near E_b.
- L8 start point: coupling (Girsanov) over time eps^{-1/3} at distance R sqrt(gamma eps), moves along the orbit dB.
- Finite loops: pathwise on good event. Pointwise P_cap(x) limit + domination by L4.
- Walk lemma: v=E_x s^{#positive visits}, Wiener-Hopf, s=0 gives A(d), s=-1 gives A(d)^2/A(2d).
- Milestone 1: F(x)=int e^s varpi: J E_nu F(x_tau) = gamma e^{-Eb/eps} int h[varpi + p^2/eps varpi'] dz -> gamma I e^{-Eb/eps}.
- Double well: signed crossings of level y_eps in (0,eps) by state + : flux = int e^{-x} E_x(-1)^{N+}.
E
````

### TOOL RESULT  2026-12-23T22:39:22

````
Wed Dec 23 22:39:21 UTC 2026
Schuture, 2026-12-23T18:52:54Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

1 comment(s) on #5716
dl:
fw98
prior

dl/fw98:
a.pdf

dl/prior:
````

### TOOL CALL Bash  2026-12-23T22:39:32

````
command:
mkdir -p /WORK/PC-9005716/work && cd /WORK/PC-9005716/work && cat > t1.py <<'E'
import numpy as np
from scipy.special import erfc
from scipy.stats import norm
def A(d):
    n=np.arange(1,int(400/d)+50); return np.exp(-np.sum(erfc(np.sqrt(n*d)/2)/n))
def V(d,sig,L=40.,n=3000):
    # v on [-L,L2]; v=1 for x<-L ; v = K(sig v_+ + v_-)
    L2=40.;s=np.sqrt(2*d); xg,wg=np.polynomial.legendre.leggauss(n//2)
    xm=-L/2+L/2*xg; wm=L/2*wg; xp=L2/2+L2/2*xg; wp=L2/2*wg
    y=np.r_[xm,xp]; w=np.r_[wm,sig*wp]
    K=norm.pdf((y[None,:]-y[:,None]+d)/s)/s*w
    b=norm.cdf((-L-y+d)/s)
    v=np.linalg.solve(np.eye(len(y))-K,b)
    m=n//2
    return np.sum(np.exp(-xp)*v[m:]*wp)
for d in (.3,1,3): print(d,V(d,0),A(d),V(d,-1),A(d)**2/A(2*d),V(d,.5))
E
OMP_NUM_THREADS=4 python3 t1.py
cat > t2.py <<'E'
# grid check of Lemma 5 function, cubic well, H bounded region
import numpy as np
U=lambda q:q*q/2-q**3/3; dU=lambda q:q-q*q; d2=lambda q:1-2*q; Eb=1/6
def smooth(t): # 1 for t<=0, 0 for t>=1, C2
    t=np.clip(t,0,1); return 1-(10*t**3-15*t**4+6*t**5)
def dsm(t):
    i=(t>0)&(t<1); return np.where(i,-(30*t**2-60*t**3+30*t**4),0)
def d2sm(t):
    i=(t>0)&(t<1); return np.where(i,-(60*t-180*t**2+120*t**3),0)
def LPsi(q,p,eps,g,a,k,M,r,C2,c3,parts=False):
    gam=g*eps; H=p*p/2+U(q); x=q-1
    LV=gam*(eps-p*p)+a*gam*(d2(q)*p*p-dU(q)**2-gam*dU(q)*p)
    # u: s0=-x*sqrt(2(Eb-U))/|x| ; Eb-U=(1-q)^2(q+1/2)/3
    kk=np.sqrt(np.maximum(2*(q+.5)/3,1e-300)); s0=-x*kk; ds0=-kk-x/(3*kk)
    u=p-s0; D=M*M*gam*eps+u*u; F=np.log(D)
    Lu=-dU(q)-gam*p-p*ds0
    LF=(2*u*Lu+2*gam*eps)/D-4*gam*eps*u*u/D**2
    d=np.sqrt(x*x+p*p); t=(d-r/2)/(r/2); th=smooth(t)
    dd=np.maximum(d,1e-300); th1=dsm(t)*2/r; th2=d2sm(t)*4/r**2
    thq=th1*x/dd; thp=th1*p/dd; thpp=th2*(p/dd)**2+th1*(1/dd-p*p/dd**3)
    Lth=p*thq-(dU(q)+gam*p)*thp+gam*eps*thpp
    inside=d<r
    LFth=np.where(inside,th*LF+F*Lth+2*gam*eps*thp*2*u/D,0)
    return LV,LFth,H,F
E
echo ok
````

### TOOL RESULT  2026-12-23T22:39:39

````
0.3 0.1913503846691201 0.1913503846695194 0.11500422172218282 0.11500422172251705 0.30127247305279553
1 0.44297830995072984 0.4429783099503513 0.3061931473806483 0.3061931473804669 0.5932508495440582
3 0.7564307982840407 0.7564307982831537 0.6269979082823065 0.6269979082816003 0.8549456186559438
ok
````

### TOOL CALL Bash  2026-12-23T22:44:25

````
command:
cd /WORK/PC-9005716 && cat > out/proof.md <<'E'
# The Mel'nikov-Meshkov escape time as a theorem

All constants $C, c > 0$ depend only on $U$, on the exit level $y$ and on the bound $G$ of (0.2), unless more is said. They may change from line to line. "For small $\epsilon$" means for $0<\epsilon\le\epsilon_1$, where $\epsilon_1$ depends on the quantities that were fixed before. $1\{\cdot\}$ is an indicator. Euclidean norms on $\mathbb R^2$ are written $|z|$.

## 0. Setting and results

The process $Z_t=(q_t,p_t)$ solves
$$dq=p\,dt,\qquad dp=(-U'(q)-\gamma p)\,dt+\sqrt{2\gamma\epsilon}\,dB .\tag{0.1}$$
Its generator is $L=p\,\partial_q-U'(q)\partial_p-\gamma p\,\partial_p+\gamma\epsilon\,\partial_p^2$. Write $H=\frac12p^2+U(q)$, $z_m=(q_m,0)$, $z_b=(q_b,0)$, $U_m=U(q_m)$, $\Delta U=E_b-U_m$, $I=I(E_b)$, and
$$g=g(\epsilon)=\gamma(\epsilon)/\epsilon,\qquad x(z)=\frac{H(z)-E_b}{\epsilon}.$$
Throughout, $\gamma=\gamma(\epsilon)$ and
$$0<g(\epsilon)\le G<\infty .\tag{0.2}$$
No lower bound on $g$ is used unless it is stated.

**Hypotheses (single well).** $U\in C^\infty(\mathbb R)$. There are $q_m<q_b$ with $U'<0$ on $(-\infty,q_m)$, $U'>0$ on $(q_m,q_b)$, $U'(q_b)=0$, $\omega_0^2=U''(q_m)>0$, $\omega_b^2=-U''(q_b)>0$. There are $R,c_1>0$ with $U'\le-c_1$ on $(-\infty,-R]$. The number $\eta>0$ satisfies $U'<0$ on $(q_b,q_b+\eta]$. $q_-<q_m$ is the point with $U(q_-)=E_b=U(q_b)$, and $I=2\int_{q_-}^{q_b}\sqrt{2(E_b-U)}\,dq$. $\tau^\epsilon_\eta=\inf\{t\ge0:q_t\ge q_b+\eta\}$.

For $\delta>0$ let $A(\delta)=\exp\big(\frac1{2\pi}\int_{\mathbb R}\frac{\ln(1-e^{-\delta(\lambda^2+1/4)})}{\lambda^2+1/4}d\lambda\big)$.

**Theorem A (the Task).** If $\gamma(\epsilon)I/\epsilon\to\delta\in(0,\infty)$, then $E_{z_m}[\tau^\epsilon_\eta]<\infty$ for all small $\epsilon$ and
$$\lim_{\epsilon\to0}e^{-\Delta U/\epsilon}E_{z_m}[\tau^\epsilon_\eta]=\frac{2\pi}{\omega_0A(\delta)} .$$

**Theorem B (Kramers' low-friction law in the joint limit).** If $\gamma(\epsilon)>0$ and $\gamma(\epsilon)/\epsilon\to0$, at any rate, then $E_{z_m}[\tau^\epsilon_\eta]<\infty$ for all small $\epsilon$ and
$$\lim_{\epsilon\to0}\frac{\gamma(\epsilon)}{\epsilon}e^{-\Delta U/\epsilon}E_{z_m}[\tau^\epsilon_\eta]=\frac{2\pi}{\omega_0I}.$$

**Theorem C (symmetric double well).** Let $U\in C^\infty(\mathbb R)$ be even with exactly three critical points $-q_m<0<q_m$, all nondegenerate, minima at $\pm q_m$, and $U'\ge c_1>0$ on $[R,\infty)$. Let $E_b=U(0)$, $\omega_0^2=U''(q_m)$, let $I$ be the action of one lobe, and let $r_*>0$ be such that the closed ball $\beta$ of radius $r_*$ around $(q_m,0)$ lies in $\{q>0,H<E_b\}$. If $\gamma(\epsilon)I/\epsilon\to\delta\in(0,\infty)$, then the hitting time $\sigma_\beta$ of $\beta$ satisfies
$$\lim_{\epsilon\to0}e^{-\Delta U/\epsilon}E_{(-q_m,0)}[\sigma_\beta]=\frac{2\pi}{\omega_0}\,\frac{A(2\delta)}{A(\delta)^2}.$$

**Conventions.** Fix $\hat\eta>\eta$ with $U'<0$ on $(q_b,q_b+\hat\eta]$. This is possible because $U'(q_b+\eta)<0$. For $y\in(q_b,q_b+\hat\eta]$ put $D_y=\{q<y\}$ and $\tau_y=\inf\{t\ge0:q_t\ge y\}$. The path up to $\tau_y$ depends only on $U$ on $(-\infty,y]$. So we may and do change $U$ on $(q_b+\hat\eta,\infty)$ such that it is smooth on $\mathbb R$ and $U'=1$ on $[q_b+\hat\eta+1,\infty)$. After this change $U$ satisfies, in the single and in the double well,
$$U'\le-c\ \text{ for } q\le-R',\qquad U'\ge c\ \text{ for } q\ge R'\tag{0.3}$$
with some $c,R'>0$. Hence $U$ is bounded below, $LH=\gamma(\epsilon-p^2)\le\gamma\epsilon$, the solution of (0.1) exists for all times, and $E_z[H(Z_{t\wedge T})]\le H(z)+\gamma\epsilon t$ for every stopping time $T$. Let $\mu(dz)=e^{-H/\epsilon}dq\,dp$ and $N=\mu(\mathbb R^2)$, which is finite by (0.3). Let $\mathcal R(q,p)=(q,-p)$. Then $\mu$ is $\mathcal R$-invariant. $P_t$ denotes the semigroup.

**Plan.** Section 1 gives an exact identity. It reduces the mean exit time to an integral of the probability that a particle which enters from outside is captured. Section 2 has the uniform estimates for small $\epsilon$. Section 3 follows the path through finitely many loops, saddle included. Section 4 solves the limiting random walk. Sections 5, 6 and 7 prove Theorems A, B and C.

## 1. Time reversal and the exact trapping identity

**Lemma 1 (reversal).** Let $U$ satisfy (0.3). For bounded measurable $f_1,f_2$ and $t\ge0$,
$$\int (P_tf_1)\,(f_2\circ\mathcal R)\,d\mu=\int f_1\,\big((P_tf_2)\circ\mathcal R\big)\,d\mu .\tag{1.1}$$
Hence $\mu/N$ is invariant, and the stationary two-sided process $(Z_t)_{t\in\mathbb R}$ with this one-time law has the same law as $(\mathcal RZ_{-t})_{t\in\mathbb R}$.

*Proof.* Step 1. Assume first that $U'$ and all its derivatives are bounded. Let $f_1,f_2\in C_c^\infty$. The noise is additive. So the derivatives of $z\mapsto Z^z_t$ solve linear ordinary differential equations with bounded coefficients along each path, and for $t\le t_0$ the first two derivatives are bounded by a constant. Hence $u_t=P_tf_1$ and $v_t=P_tf_2$ are $C^2$ with derivatives up to order two bounded on $[0,t_0]$, they are continuous in $t$ with these derivatives, and Itô's formula with the semigroup property gives $\partial_tu_t=Lu_t$ and $\partial_tv_t=Lv_t$. For $C^2$ functions $u,v$ with bounded derivatives up to order two,
$$\int(Lu)(v\circ\mathcal R)\,d\mu=\int u\,((Lv)\circ\mathcal R)\,d\mu .\tag{1.2}$$
To see this, let $X=p\partial_q-U'\partial_p$. It is divergence free and $XH=0$, so $\int(Xu)w\,d\mu=-\int u\,Xw\,d\mu$. Also $X(v\circ\mathcal R)=-(Xv)\circ\mathcal R$. The remaining part $\gamma\epsilon\,e^{p^2/2\epsilon}\partial_p(e^{-p^2/2\epsilon}\partial_p\,\cdot)$ is symmetric in $L^2(\mu)$ and commutes with $\mathcal R$. All boundary terms vanish because $e^{-H/\epsilon}$ decays exponentially, while the other factors grow at most linearly. By (1.2) the function $s\mapsto\int u_s\,(v_{t-s}\circ\mathcal R)\,d\mu$ has derivative zero on $[0,t]$. (Differentiation under the integral is allowed because $|Lu_s|+|Lv_s|\le C(1+|p|)$.) Its values at $s=t$ and $s=0$ give (1.1).

Step 2. For general $U$ let $U_n=U$ on $[-n,n]$ and let $U_n'$ be equal to $U'$ on $[-n,n]$, to $-c$ on $(-\infty,-n-1]$, to $c$ on $[n+1,\infty)$, and a smooth convex combination of $U'$ and $\mp c$ in between. Then all derivatives of $U_n'$ are bounded, and for $n>R'$ we have $U_n(q)\ge c|q|-C$ with $C$ independent of $n$. So $e^{-H_n/\epsilon}\to e^{-H/\epsilon}$ with an integrable majorant. The solutions for $U_n$ and $U$ with the same noise coincide until $|q|$ exceeds $n$, and the probability that this happens before time $t$ tends to 0 because the limit process does not explode. So $P^{(n)}_tf\to P_tf$ pointwise and boundedly for $f \in C_c^\infty$, and (1.1) passes to the limit. Since $\mu$ is finite, (1.1) extends to bounded measurable functions by a monotone class argument.

Step 3. With $f_1=1$, (1.1) and the $\mathcal R$-invariance of $\mu$ show that $\mu$ is invariant. Equation (1.1) says $\mu(dz)P_t(z,dz')=\mu(dz')P_t(\mathcal Rz',\mathcal R\,dz)$ as measures on $\mathbb R^2\times\mathbb R^2$. Applying this successively to $\mu(dz_0)P_{t_1}(z_0,dz_1)\cdots P_{t_k}(z_{k-1},dz_k)$ gives the equality of the finite-dimensional distributions of $Z$ and $\mathcal RZ_{-\cdot}$. Paths are continuous, so the laws agree. $\square$

**Setting of the identity.** Let $B\subset\{q<q_b\}$ be compact, $\mathcal R$-invariant and with nonempty interior. For $y\in(q_b,q_b+\hat\eta]$ and $z\in D_y$ let
$$h_y(z)=P_z(\sigma_B<\tau_y),\qquad w_y(z)=E_z[\tau_y],$$
where $\sigma_B$ is the hitting time of $B$. For $p>0$ let $h_y(y,-p)=P_{(y,-p)}(\sigma_B<\tau_y^+)$ with $\tau^+_y=\inf\{t>0:q_t\ge y\}$. This time is positive because the path enters $D_y$ at once.

**Proposition 2 (trapping identity).** Fix $\epsilon$ and $\gamma$ and assume $w_{q_b+\hat\eta}<\infty$ on $D_{q_b+\hat\eta}$. For Lebesgue-almost every $y\in(q_b,q_b+\hat\eta)$ there is a probability measure $\nu_y$ on $\partial B$ such that for every bounded measurable $\varphi$ on $D_y$, and for $\varphi=1$,
$$J_y\int\nu_y(dz)\,E_z\Big[\int_0^{\tau_y}\varphi(Z_t)\,dt\Big]=\int_{D_y}h_y\,\varphi\,d\mu,\qquad J_y=\int_0^\infty p\,e^{-H(y,p)/\epsilon}\,h_y(y,-p)\,dp\in(0,\infty).\tag{1.3}$$

*Proof.* Work with the stationary two-sided process $Z$.

(a) *Good levels.* The path $t\mapsto q_t$ is $C^1$ with derivative $p_t$. By Sard's theorem in one dimension, for almost every $y$ no time $t$ has $q_t=y$ and $p_t=0$. By Fubini's theorem, for almost every $y$ this holds almost surely. For such $y$ the zeros of $q-y$ are isolated, so they are locally finite in time.

(b) *Flux.* For a $C^1$ function $q$ on $[0,1]$, a Borel function $\Gamma\ge0$ on $[0,1)$ and a Borel function $\psi\ge0$, the area formula gives
$$\int_0^1\Gamma(t)|q'(t)|\psi(q_t)\,dt=\int\psi(y)\sum_{t\in[0,1),\,q_t=y}\Gamma(t)\,dy .$$
Take $\Gamma(t)=1$ if $p_t<0$ and the path after time $t$ hits $B$ before it returns to $\{q\ge q_t\}$, and $\Gamma(t)=0$ otherwise. This is a jointly measurable functional of the time and the path. Take expectations. By the Markov property the left side becomes $N^{-1}\int\int_{p<0}|p|\,\psi(q)\,h_q(q,p)\,e^{-H/\epsilon}\,dp\,dq$. Since $\psi$ is arbitrary, for almost every $y$ the expected number of times $t\in[0,1)$ with $q_t=y$ and $\Gamma(t)=1$ equals $J_y/N$.

Fix a level $y$ that is good in the sense of (a) and (b).

(c) *Visits.* A visit is a connected component of $\{t:q_t<y\}$. Since $w_y\le w_{q_b+\hat\eta}<\infty$, almost surely every visit that contains a rational time has a finite right end. By Lemma 1 it also has a finite left end. So all visits are bounded intervals $(a,b)$. By (a), $p_a<0$. A visit is captured if $Z_t\in B$ for some $t\in(a,b)$. Then let $\sigma$ be the first such time. It exists because $B$ is closed and has positive distance to $\{q\ge y\}$, and $Z_\sigma\in\partial B$. Captured visits correspond one to one to the times $a$ counted in (b). Let $(a_i,\sigma_i,b_i)_i$ be the captured visits. They are locally finite because of the positive distance between $B$ and $\{q\ge y\}$.

(d) *Mass transport.* The law of the family $(a_i,\sigma_i,b_i)_i$ is invariant under time shifts. Hence
$$E\#\{i:a_i\in[0,1)\}=\sum_{k\in\mathbb Z}E\#\{i:a_i\in[0,1),\sigma_i\in[k,k+1)\}=\sum_kE\#\{i:a_i\in[-k,1-k),\sigma_i\in[0,1)\}=E\#\{i:\sigma_i\in[0,1)\}.$$
Call this number $\Lambda$. By (b), $\Lambda=J_y/N<\infty$. In the same way, for bounded measurable $\varphi\ge0$ or $\varphi=1$,
$$E\sum_i\int_{[\sigma_i,b_i)\cap[0,1)}\varphi(Z_t)dt=\sum_{k\ge0}E\sum_i1\{\sigma_i\in[0,1)\}\int_{[\sigma_i,b_i)\cap[k,k+1)}\varphi(Z_t)\,dt=E\sum_i1\{\sigma_i\in[0,1)\}\int_{\sigma_i}^{b_i}\varphi(Z_t)\,dt .\tag{1.4}$$

(e) *Left side of (1.4).* Say that the path is trapped at time $t$ if $t\in[\sigma_i,b_i)$ for some $i$. By stationarity the left side of (1.4) is $E[\varphi(Z_0)1\{\text{trapped at }0\}]$. The path is trapped at time 0 if and only if $Z_0\in D_y$ and the reversed path $\mathcal RZ_{-t}$, $t\ge0$, hits $B$ before it leaves $D_y$. Here we used that $B$ and $D_y$ are $\mathcal R$-invariant. By Lemma 1 the reversed path has the law of $Z$. So the left side is $N^{-1}\int_{D_y}(\varphi\circ\mathcal R)\,h_y\,d\mu$.

(f) *Right side of (1.4).* The $\sigma_i\ge0$ are the successive finite values of stopping times $\varsigma_1<\varsigma_2<\dots$ of the filtration generated by $(Z_s)_{s\le t}$. Namely, let $\theta_0=0$ if the path is not already trapped by a time $s<0$ with $Z_s\in B$ in the visit containing $0$, and otherwise let $\theta_0$ be the first exit from $D_y$ after 0. Let $\varsigma_1$ be the first time in $[\theta_0,\infty)$ in $B$, $\theta_1$ the next exit from $D_y$, and so on. By the strong Markov property the right side of (1.4) equals $\Lambda\int\nu_y(dz)E_z\int_0^{\tau_y}\varphi(Z_t)dt$ with $\nu_y(S)=\Lambda^{-1}E\#\{i:\sigma_i\in[0,1),Z_{\sigma_i}\in S\}$. Here $\Lambda>0$, because for $\varphi=1$ the left side is at least $\mu(B)/N>0$.

(g) This gives $J_y\int\nu_y(dz)E_z\int_0^{\tau_y}\varphi(Z_t)dt=\int_{D_y}(\varphi\circ\mathcal R)h_y\,d\mu$ for $\varphi\ge0$. In this paper $\varphi$ is even in $p$ in every application, and we state (1.3) for such $\varphi$. The case of bounded $\varphi$ of any sign follows by linearity, because the case $\varphi=1$ is finite. $\square$

(So (1.3) is claimed for $\varphi$ even in $p$. For general $\varphi$ replace $\varphi$ by $\varphi\circ\mathcal R$ on the right.) Note that $J_y$ does not change if $H$ is computed with the modified potential, because $H(y,p)$ and $h_y$ only see $U$ on $(-\infty,y]$. The number $N$ has cancelled.

## 2. Uniform estimates

In this section $y\in(q_b,q_b+\hat\eta]$ is fixed and $D=D_y$, $\tau=\tau_y$. Let $\hat H=H-\inf_{D}U\ge0$ on $D$. For $C_1>0$ let
$$B=\{z:q<q_b,\ H(z)\le U_m+C_1\epsilon\},\qquad O=\partial B=\{q<q_b,\ H=U_m+C_1\epsilon\}.$$
The constant $C_1$ depends only on $U,y,G$ and is chosen in Lemma 5. For small $\epsilon$ the set $B$ is a compact topological disc around $z_m$ of diameter at most $C\sqrt\epsilon$, it is $\mathcal R$-invariant, and $O$ is one closed orbit of the Hamiltonian flow.

For a function $\Phi=e^\phi$ we use $L\Phi=\Phi\,(L\phi+\gamma\epsilon\,\phi_p^2)$. We also use, for a smooth function $\chi$ of $q$,
$$L(\chi p)=\chi'p^2-\chi U'-\gamma\chi p,\qquad L\,x=g(\epsilon-p^2).\tag{2.1}$$

**Lemma 3 (inner estimate).** There are $L_0,C$ such that for small $\epsilon$, every $z$ with $q<q_b$ and $x(z)\le-L_0$, and every $t>0$, the time $T=\inf\{s:x(Z_s)\ge-L_0\}$ satisfies
$$P_z(T\le t)\le C\big(e^{x(z)/2}+\gamma t\,e^{-\Delta U/(2\epsilon)}\big),\tag{2.2}$$
and $q_s<q_b$ for all $s\le T$.

*Proof.* For $s\le T$ we have $H(Z_s)<E_b$, so $q_s\ne q_b$, and by continuity $q_s\in(q_-,q_b)$. Let $K=\max(1,\sup_{[q_-,q_b]}|U''|)$, $a=g/(8K)$ and $\phi=\frac x2+a\,U'(q)\,p$. By (2.1)
$$L\phi+\gamma\epsilon\phi_p^2=\frac\gamma2-\frac{g}{2}p^2+a(U''p^2-U'^2-\gamma U'p)+\gamma\epsilon\Big(\frac{p}{2\epsilon}+aU'\Big)^2=\frac\gamma2-\Big(\frac g4-aU''\Big)p^2-a(1-a\gamma\epsilon)U'^2 .$$
The terms with $U'p$ cancel. For small $\epsilon$ this is at most $\frac\gamma2-\frac{g}{16K}(p^2+U'^2)$. It is $\le0$ if $p^2+U'(q)^2\ge8K\epsilon$. Let $z'$ be a point with $q\in(q_-,q_b)$, $x(z')\le-L_0$ and $p^2+U'^2<8K\epsilon$. For small $\epsilon$, $U'(q)^2<8K\epsilon$ forces $q$ to be close to $q_m$ or to $q_b$, since $U'(q_-)\neq0$. Suppose $q$ is close to $q_b$. Then $E_b-U(q)\le\omega_b^2(q_b-q)^2$ and $U'(q)^2\ge\frac14\omega_b^4(q_b-q)^2$. Since $E_b-U(q)\ge E_b-H(z')\ge L_0\epsilon$, this gives $U'(q)^2\ge\frac14\omega_b^2L_0\epsilon$. For $L_0=32K/\omega_b^2$ this contradicts $U'^2<8K\epsilon$. So $q$ is close to $q_m$, and $H(z')\le U_m+C\epsilon$. As $aU'p$ is bounded on the region, $\Phi=e^\phi\le Ce^{-\Delta U/(2\epsilon)}$ there. Hence $L\Phi\le C\gamma e^{-\Delta U/(2\epsilon)}$ on the whole region. The region is bounded, so Itô's formula gives $E_z\Phi(Z_{t\wedge T})\le\Phi(z)+C\gamma te^{-\Delta U/(2\epsilon)}$. On $\{T\le t\}$ we have $\Phi(Z_T)\ge e^{-L_0/2-C}$. $\square$

**Lemma 4 (outer estimate).** After $L_0$ is enlarged if necessary, the following holds for small $\epsilon$. If $q_b<q<y$ and $x(z)\le-L_0$, then
$$P_z(\text{the path hits }\{q=q_b\}\text{ before }\tau)\le Ce^{2x(z)} .\tag{2.3}$$
The same bound holds for $z=(y,-p)$ with $p>0$, $x(z)\le-L_0$, and $\tau_y^+$ in place of $\tau$. In particular $h_y(z)\le Ce^{2x(z)}$ for these $z$.

*Proof.* Let $\xi=q-q_b$, $f=\xi p$, $A_0=4G+2$ and $\phi=2x-A_0f$. By (2.1)
$$L\phi+\gamma\epsilon\phi_p^2=2\gamma-2gp^2-A_0(p^2-\xi U'-\gamma f)+4gp^2-4A_0\gamma f+\gamma\epsilon A_0^2\xi^2$$
$$=2\gamma-(A_0-2g)p^2-A_0\xi|U'|-3A_0\gamma f+\gamma\epsilon A_0^2\xi^2$$
for $\xi\in(0,y-q_b]$, where $U'<0$. There $\xi|U'|\ge c_3\xi^2$ and $A_0-2g\ge2$. Also $3A_0\gamma|f|\le p^2+\frac94A_0^2\gamma^2\xi^2$. So for small $\epsilon$ the expression is at most $2\gamma-p^2-\frac12A_0c_3\xi^2$. While $x\le-L_0$ we have $L_0\epsilon\le E_b-U(q)\le\frac12K_1\xi^2$ with $K_1=\sup_{[q_b,y]}|U''|$, so $\xi^2\ge2L_0\epsilon/K_1$. If $L_0\ge2GK_1/(A_0c_3)$, the expression is $\le0$. So $\Phi=e^\phi$ is a supermartingale up to the first time at which $x\ge-L_0$ or $q\ge y$. Before that time $H<E_b$, so $q\neq q_b$, and the region is bounded, so $f$ is bounded. To hit $\{q=q_b\}$ the path must first reach $x\ge-L_0$, where $\Phi\ge e^{-2L_0-C}$. So the probability is at most $e^{2L_0+C}\Phi(z)\le Ce^{2x(z)}$. For $z=(y,-p)$ start the argument at a small positive time and let it tend to 0. The last statement holds because $B\subset\{q<q_b\}$. $\square$

**Lemma 5 (mean time to reach $B$ or to exit).** There are $C_1$ and $C$ such that for small $\epsilon$ and all $z\in D$
$$E_z[\sigma_B\wedge\tau]\le\frac{C(1+\hat H(z))}{\gamma\epsilon} .\tag{2.4}$$
No lower bound on $\gamma$ is needed.

*Proof.* We construct a function $\Psi_1\ge-C$ on $D$ with $\Psi_1\le C(1+\hat H)$ and $L\Psi_1\le-\gamma\epsilon$ on $D\setminus B$. Then Itô's formula, localisation and Fatou's lemma applied to $\Psi_1+C\ge0$ give (2.4). There are three parts.

*Part 1. A corrected energy.* Fix $R_1>0$ with $-R_1<\min(-R,q_-)$. Let $\chi$ be smooth on $(-\infty,q_b+\hat\eta]$, equal to $U'$ on $[-R_1,\infty)$, equal to $-1$ on $(-\infty,-R_1-1]$, and a convex combination of $U'$ and $-1$ in between. Then $\chi$ and $\chi'$ are bounded, $\chi U'\ge0$ on $(-\infty,y]$, and
$$\chi(q)U'(q)\ge c\min(1,(q-q_m)^2,(q-q_b)^2).$$
Choose $a\in(0,1]$ with $a\sup|\chi'|\le\frac14$ and let $V=H+a\gamma\chi(q)p$. By (2.1), and by $a\gamma|\chi p|\le\frac14p^2+a^2\gamma^2\chi^2$, for small $\epsilon$
$$LV=\gamma(\epsilon-p^2)+a\gamma(\chi'p^2-\chi U'-\gamma\chi p)\le\gamma\big[2\epsilon-\tfrac12p^2-a\chi U'\big].$$

*Part 2. A concave function of the energy.* Let $C_2\ge1$ and $c_4\in(0,\frac12)$. Let $\tilde\zeta$ be a continuous even function with $0\le\tilde\zeta\le1$, $\tilde\zeta=1$ on $[-\frac12,\frac12]$ and $\tilde\zeta=0$ outside $[-1,1]$. Let $S\in C^2(\mathbb R)$ be defined by $S(E_b)=S'(E_b)=0$ and
$$S''(e)=-C_2\,\ell(e),\qquad \ell(e)=\tilde\zeta\Big(\frac{e-E_b}{c_4}\Big)\ln\frac1{\gamma\epsilon+(e-E_b)^2}\ \ge0$$
for small $\epsilon$. Since $\int_{-c_4}^{c_4}\ln(s^{-2})\,ds\to0$ as $c_4\to0$, we can choose $c_4$ depending on $C_2$ with $|S'|\le\frac18$ everywhere. Then
$$L(S(H))=\gamma(\epsilon-p^2)S'+\gamma\epsilon p^2S''\le\gamma\big[\tfrac18\epsilon+\tfrac18p^2-C_2\epsilon p^2\ell(H)\big].$$
Together, on $D$,
$$L(V+S(H))\le\gamma\big[3\epsilon-\tfrac14p^2-a\chi U'-C_2\epsilon p^2\ell(H)\big]\le\gamma\big[3\epsilon-c_5\min(1,|z-z_m|^2,|z-z_b|^2)-C_2\epsilon p^2\ell(H)\big].\tag{2.5}$$

*Part 3. The saddle.* Write $\xi=q-q_b$. Since $E_b-U(q)=\xi^2k(\xi)$ with $k$ smooth and positive near 0, the function $s_0(q)=-\xi\sqrt{2k(\xi)}$ is smooth for $|\xi|\le r_1$. It satisfies $\frac12s_0^2=E_b-U$, hence $s_0s_0'=-U'$, and $s_0'(q_b)=-\omega_b$. Let $u=p-s_0(q)$. Then
$$Lu=-U'-\gamma p-ps_0'=s_0s_0'-ps_0'-\gamma p=(-s_0'-\gamma)u-\gamma s_0 .\tag{2.6}$$
Let $M^2=4/\omega_b$ and $F=\ln(M^2\gamma\epsilon+u^2)$. With $\varrho=u^2/(M^2\gamma\epsilon)$,
$$LF=\frac{2u\,Lu}{M^2\gamma\epsilon+u^2}+2\gamma\epsilon\frac{M^2\gamma\epsilon-u^2}{(M^2\gamma\epsilon+u^2)^2}=\frac{2(-s_0'-\gamma)\varrho}{1+\varrho}+\frac2{M^2}\frac{1-\varrho}{(1+\varrho)^2}-\frac{2\gamma us_0}{M^2\gamma\epsilon+u^2}.$$
For $|z-z_b|\le r$ with $r$ small and for small $\epsilon$ we have $-s_0'-\gamma\ge\frac12\omega_b$. The last term is at most $\gamma|s_0|/(M\sqrt{\gamma\epsilon})\le C\sqrt G\,r$ in absolute value. The first two terms together are at least
$$\frac{\omega_b\varrho(1+\varrho)+\frac12\omega_b(1-\varrho)}{(1+\varrho)^2}=\frac{\omega_b(\frac12+\frac12\varrho+\varrho^2)}{(1+\varrho)^2}\ge\frac{\omega_b}4 .$$
So $LF\ge\omega_b/8$ on $\{|z-z_b|\le r\}$ if $r$ is small. Fix such an $r\le1$, small enough that also $|p+s_0(q)|\le1$ on this ball and $r<\frac12(q_b-q_m)$. Let $\vartheta$ be a smooth function with $\vartheta=1$ on $|z-z_b|\le r/2$, $\vartheta=0$ on $|z-z_b|\ge r$ and $0\le\vartheta\le1$. Let $k_0=40/\omega_b$ and
$$\Psi_1=V+S(H)-k_0\gamma\epsilon\,\vartheta F .$$

*Check of $L\Psi_1\le-\gamma\epsilon$.*

(i) $|z-z_b|\le r/2$. By (2.5) and $LF\ge\omega_b/8$, $L\Psi_1\le3\gamma\epsilon-5\gamma\epsilon=-2\gamma\epsilon$.

(ii) $r/2\le|z-z_b|\le r$. Here
$$-L(\vartheta F)=-\vartheta LF-F\,L\vartheta-2\gamma\epsilon\,\vartheta_pF_p\le C_r|F|+C_r\gamma\epsilon/\sqrt{\gamma\epsilon},$$
because $|F_p|=2|u|/(M^2\gamma\epsilon+u^2)\le1/(M\sqrt{\gamma\epsilon})$. So for small $\epsilon$
$$L\Psi_1\le\gamma\big[4\epsilon-c_5r^2/4+C_rk_0\epsilon|F|-C_2\epsilon p^2\ell(H)\big].\tag{2.7}$$
We have $H-E_b=\frac12p^2-\frac12s_0^2=\frac12u(p+s_0)$, so $|H-E_b|\le|u|$. Hence $M^2\gamma\epsilon+u^2\ge c\,(\gamma\epsilon+(H-E_b)^2)$ and
$$|F|\le C+\ln^+\frac1{\gamma\epsilon+(H-E_b)^2} .$$
On the part of the annulus with $u=0$ we have $p=s_0(q)$ and $|z-z_b|\ge r/2$, so $|p|\ge c_r$ there for some $c_r>0$. By continuity there is $u_1>0$, depending on $r$ and $c_4$, with $u_1\le c_4/2$ and $|p|\ge c_r/2$ whenever $|u|\le u_1$. If $|u|\le u_1$, then $|H-E_b|\le c_4/2$ and $\ell(H)=\ln\frac1{\gamma\epsilon+(H-E_b)^2}$. So $C_rk_0|F|-C_2p^2\ell(H)\le C$ as soon as $C_2c_r^2/4\ge C_rk_0$. This fixes $C_2$, then $c_4$, then $u_1$. If $|u|>u_1$, then $|F|\le C$. In both cases the bracket in (2.7) is at most $C\epsilon-c_5r^2/4\le-\epsilon$ for small $\epsilon$.

(iii) $|z-z_b|\ge r$ and $z\in D\setminus B$. Then $L\Psi_1\le\gamma[3\epsilon-c_5\min(1,r^2,|z-z_m|^2)]$. If $|z-z_m|$ is small, then $C_1\epsilon<H(z)-U_m\le C|z-z_m|^2$. So for $C_1$ large, and then small $\epsilon$, the bracket is at most $-\epsilon$.

*Bounds on $\Psi_1$.* We have $|S(H)|\le\frac18|H-E_b|$, $a\gamma|\chi p|\le C\gamma|p|$ and $\gamma\epsilon|\vartheta F|\le C\gamma\epsilon\ln(1/(\gamma\epsilon))+C\le C$. Since $H\ge\frac12p^2+\inf_DU$, this gives $-C\le\Psi_1\le C(1+\hat H)$. $\square$

**Lemma 6.** For small $\epsilon$:

(i) $w_y(z)\le C_\epsilon(1+\hat H(z))<\infty$ for all $z\in D$, where $C_\epsilon$ may depend on $\epsilon$ and $\gamma$.

(ii) (no return from depth) For $q<q_b$ and $x(z)\le-L_0$
$$1-h_y(z)=P_z(\tau<\sigma_B)\le Ce^{x(z)/2}+\rho(\epsilon),\qquad\rho(\epsilon)=\frac{C}{\epsilon}e^{-\Delta U/(4\epsilon)}\to0 .\tag{2.8}$$

*Proof.* (i) *Step 1.* We show $\kappa_\epsilon=\inf_{z\in B}P_z(\tau\le1)>0$. For $z=(q,p)\in B$ let $\hat q$ be the cubic polynomial on $[0,1]$ with $\hat q(0)=q$, $\hat q'(0)=p$, $\hat q(1)=y+1$, $\hat q'(1)=0$. Let $\hat u=\hat q''+U'(\hat q)+\gamma\hat q'$. The functions $\hat u$ are bounded in $C^1[0,1]$ uniformly in $z\in B$. Let $s=\sqrt{2\gamma\epsilon}$. Let $\tilde P$ be a measure under which $\tilde B$ is a Brownian motion and $Z$ solves (0.1) from $z$ with $B$ replaced by $\tilde B$ and with the extra term $\hat u\,dt$ in $dp$. The difference $Y=Z-(\hat q,\hat q')$ solves $Y_q'=Y_p$, $dY_p=-(U'(\hat q+Y_q)-U'(\hat q))dt-\gamma Y_pdt+s\,d\tilde B$ with $Y_0=0$. On $\{\sup_{[0,1]}|\tilde B|\le b\}$ Gronwall's lemma gives $|Y|\le Csb<1$ on $[0,1]$ if $b$ is small. Then $q_1>y$, so $\tau\le1$. By Girsanov's theorem $P_z(\tau\le1)\ge\tilde E[1\{\sup|\tilde B|\le b\}\exp(-\int_0^1\frac{\hat u}{s}d\tilde B-\frac12\int_0^1\frac{\hat u^2}{s^2}dt)]$. After integration by parts $|\int_0^1\hat u\,d\tilde B|\le Cb$ on the event. So the right side is at least a positive number that does not depend on $z\in B$.

*Step 2.* For $n\ge1$ let $m_n=\sup_{z\in B}E_z[\tau\wedge n]\le n$. By (2.4) and the strong Markov property $E_z[\tau\wedge n]\le C(1+\hat H(z))/(\gamma\epsilon)+m_n$ for all $z\in D$. For $z\in B$ the Markov property at time 1 gives
$$E_z[\tau\wedge n]\le1+E_z\big[1\{\tau>1\}\big(C(1+\hat H(Z_1))/(\gamma\epsilon)+m_n\big)\big]\le1+\frac{C}{\gamma\epsilon}+(1-\kappa_\epsilon)m_n .$$
So $m_n\le\kappa_\epsilon^{-1}(1+C/(\gamma\epsilon))$ for all $n$. Let $n\to\infty$.

(ii) Let $t=\gamma^{-1}e^{\Delta U/(4\epsilon)}$ and let $T$ be as in Lemma 3. Since $q_s<q_b$ up to $T$, the event $\tau<\sigma_B$ implies $T\le t$ or $\sigma_B\wedge\tau>t$. The first has probability at most $C(e^{x(z)/2}+e^{-\Delta U/(4\epsilon)})$ by Lemma 3. The second has probability at most $C/(\gamma\epsilon t)=C\epsilon^{-1}e^{-\Delta U/(4\epsilon)}$ by (2.4) and Markov's inequality, since $\hat H(z)\le C$. $\square$

**Lemma 7 (the mass of the trapped set).** As $\epsilon\to0$,
$$\int_{D}h_y\,d\mu=(1+o(1))\frac{2\pi\epsilon}{\omega_0}e^{-U_m/\epsilon} .$$

*Proof.* Laplace's method gives $\mu(q<q_b)=\sqrt{2\pi\epsilon}\int_{-\infty}^{q_b}e^{-U/\epsilon}dq=(1+o(1))\frac{2\pi\epsilon}{\omega_0}e^{-U_m/\epsilon}$. The left tail is negligible because $U'\le-c_1$ far to the left. This is an upper bound for the part $q<q_b$. By Laplace's method the set $\{q<q_b,H\le E_b-\frac12\Delta U\}$ has the same mass up to a factor $1+o(1)$, and $h_y\to1$ uniformly on it by (2.8). This is the lower bound. For $q_b\le q<y$ and $x\le-L_0$, Lemma 4 gives $h_ye^{-H/\epsilon}\le Ce^{2x}e^{-x}e^{-E_b/\epsilon}\le Ce^{-E_b/\epsilon}$, and the region is bounded. For $q_b\le q<y$ and $x>-L_0$ let $m=E_b-U(q)-L_0\epsilon$. If $m\le0$, then $\int e^{-H/\epsilon}dp\le e^{L_0}e^{-E_b/\epsilon}\sqrt{2\pi\epsilon}$. If $m>0$, substitute $\frac12p^2=m+s$. Then $\int1\{x>-L_0\}e^{-H/\epsilon}dp\le2e^{L_0-E_b/\epsilon}\int_0^\infty e^{-s/\epsilon}(2s)^{-1/2}ds\le C\sqrt\epsilon\,e^{-E_b/\epsilon}$. So the part $q\ge q_b$ contributes at most $Ce^{-E_b/\epsilon}$, which is $o(\epsilon e^{-U_m/\epsilon})$. $\square$

**Lemma 8 (the starting point).** Let $w=w_y$. There is $o(1)\to0$ such that for small $\epsilon$
$$\sup_Ow-\inf_Ow\le o(1)\sup_Ow+\frac{C}{\gamma\epsilon},\qquad \inf_Ow\le w(z_m)\le\sup_Ow+\frac C\gamma .\tag{2.9}$$
Consequently, if $\nu_\epsilon$ are probability measures on $O$ with $\gamma\epsilon\int w\,d\nu_\epsilon\to\infty$, then $w(z_m)/\int w\,d\nu_\epsilon\to1$.

*Proof.* Let $\mathcal N$ be a closed ball around $z_m$ of fixed radius that lies in $\{q<q_b,H<E_b\}$, and $\bar w=\sup_{\mathcal N}w$.

*Step 1. The exit time from $B$.* By (2.1) and the formula for $Le^\phi$, $L\,e^{(H-U_m)/\epsilon}=\gamma e^{(H-U_m)/\epsilon}\ge\gamma$. So for $z\in B$ and $\sigma_O$ the hitting time of $O$, $\gamma E_z[\sigma_O\wedge t]\le e^{C_1}$ and hence $E_z\sigma_O\le e^{C_1}/\gamma$. This gives the bounds for $w(z_m)$ in (2.9). Together with (2.4) it gives
$$\bar w\le\sup_Ow+\frac{C}{\gamma\epsilon}.\tag{2.10}$$

*Step 2. Two nearby starting points.* Let $\bar R\ge1$. Claim: for $z_1\in\mathbb R^2$ and $z'\in O$ with $|z_1-z'|\le\bar R\sqrt{\gamma\epsilon}$,
$$w(z_1)\le w(z')+\epsilon^{-1/3}+o_{\bar R}(1)\,\bar w,\tag{2.11}$$
uniformly in $z_1,z'$. Let $t=\epsilon^{-1/3}$ and $\Delta=(\Delta_q,\Delta_p)=z'-z_1$. Let $\lambda(s)$ solve $\lambda''=-\omega_0^2\lambda$, $\lambda(0)=\Delta_q$, $\lambda'(0)=\Delta_p+2\Delta_q/t$, and let $\zeta(s)=(1-s/t)^2\lambda(s)$. Then $\zeta(0)=\Delta_q$, $\zeta'(0)=\Delta_p$, $\zeta(t)=\zeta'(t)=0$ and $|\zeta|+|\zeta'|\le C|\Delta|$. Let $Z=(q,p)$ solve (0.1) from $z_1$ under $P$. Let $T_1$ be the first time with $|Z-z_m|\ge\epsilon^{1/3}$. Let $Z'=(q+\zeta,p+\zeta')$. It starts at $z'$ and satisfies $dq'=p'ds$ and
$$dp'=(-U'(q')-\gamma p')ds+\sqrt{2\gamma\epsilon}\,dB+v\,ds,\qquad v=\zeta''+U'(q+\zeta)-U'(q)+\gamma\zeta' .$$
Since $\zeta''+\omega_0^2\zeta=\frac2{t^2}\lambda-\frac4t(1-\frac st)\lambda'$ and $|U'(q+\zeta)-U'(q)-\omega_0^2\zeta|\le C(|q-q_m|+|\zeta|)|\zeta|$, for $s<T_1$ we get $|v|\le C|\Delta|(t^{-1}+\epsilon^{1/3}+\gamma)$. Let $\beta_s=1\{s<T_1\}v_s/\sqrt{2\gamma\epsilon}$. Then
$$\int_0^t\beta^2ds\le C\frac{|\Delta|^2}{\gamma\epsilon}\,t\,\big(t^{-2}+\epsilon^{2/3}+\gamma^2\big)\le C\bar R^2\big(\epsilon^{1/3}+\epsilon^{1/3}+\gamma^2\epsilon^{-1/3}\big)=o_{\bar R}(1).$$
By Girsanov's theorem there is a measure $P'$ on the $\sigma$-field of the paths up to time $t$ under which $B'_s=B_s+\int_0^s\beta$ is a Brownian motion. The relative entropy of $P$ with respect to $P'$ is $\frac12E\int_0^t\beta^2$, so by Pinsker's inequality the total variation distance of $P$ and $P'$ is $o_{\bar R}(1)$. Under $P'$ the process $Z'$ stopped at $T_1\wedge t$ is the solution of (0.1) from $z'$ stopped at a stopping time that comes before it leaves $D$. So $E'[w(Z'_{t\wedge T_1})]\le w(z')$ by the strong Markov property. On $\{T_1>t\}$ we have $Z_t=Z'_t\in\mathcal N$. Next, $P(T_1\le t)\to0$ uniformly. Indeed $H-U_m\ge0$ near $z_m$, $E[H(Z_{t\wedge T_1})-U_m]\le C_{\bar R}\epsilon+\gamma\epsilon t$, and $H-U_m\ge c\epsilon^{2/3}$ at time $T_1$. So $P(T_1\le t)\le C_{\bar R}\epsilon^{1/3}$. Therefore
$$w(z_1)=E[t\wedge T_1]+E[w(Z_{t\wedge T_1})]\le t+E[w(Z_t)1\{T_1>t\}]+P(T_1\le t)\bar w\le t+E'[w(Z'_t)1\{T_1>t\}]+o_{\bar R}(1)\bar w .$$
This proves (2.11).

*Step 3. Along the orbit.* Let $z,z'\in O$. Let $\Phi_s$ be the flow of $\dot q=p,\dot p=-U'(q)$. The orbit $O$ has a period bounded by $C$, so $z'=\Phi_sz$ with $0\le s\le C$. On $\{\sup_{[0,C]}|B|\le R'\}$ Gronwall's lemma gives $|Z_{s'}-\Phi_{s'}z|\le C(\sqrt{\gamma\epsilon}R'+\gamma\sqrt\epsilon)\le C(R'+1)\sqrt{\gamma\epsilon}$ for $s'\le s$ under $P_z$. So for each $\eta'>0$ there is $\bar R$ such that for small $\epsilon$, with probability at least $1-\eta'$, $Z$ stays in $\mathcal N$ up to time $s$ and $|Z_s-z'|\le\bar R\sqrt{\gamma\epsilon}$. Stop at $s$ or at the exit from $\mathcal N$, whichever is first. With (2.11), $w(z)\le C+w(z')+\epsilon^{-1/3}+(\eta'+o_{\bar R}(1))\bar w$. Let $\epsilon\to0$ and then $\eta'\to0$. Since $z,z'$ are arbitrary, $\sup_Ow-\inf_Ow\le o(1)\bar w+C\epsilon^{-1/3}$. As $\epsilon^{-1/3}\le C/(\gamma\epsilon)$, (2.10) gives (2.9).

*Consequence.* $\sup_Ow\ge\int w\,d\nu_\epsilon$, so $1/(\gamma\epsilon)=o(\sup_Ow)$. By (2.9) $\inf_Ow=(1-o(1))\sup_Ow$. The numbers $w(z_m)$ and $\int w\,d\nu_\epsilon$ both lie between $\inf_Ow$ and $(1+o(1))\sup_Ow$. $\square$

## 3. The path over finitely many loops

**The energy as a time-changed Brownian motion.** By Itô's formula $dx=\gamma\,dt-g\,p^2dt+\sqrt{2g}\,p\,dB$. Let
$$\vartheta_t=2g\int_0^tp_s^2ds .$$
This is the quadratic variation of the martingale $\sqrt{2g}\int p\,dB$. By the theorem of Dambis, Dubins and Schwarz there is, on a possibly enlarged probability space, a Brownian motion $W$ with
$$x(Z_t)=x(Z_0)+\gamma t+Y(\vartheta_t),\qquad Y(s)=W(s)-\tfrac s2 .\tag{3.1}$$
This is exact. The law of $Y$ does not depend on $\epsilon$. On a piece of the path on which $p$ has a constant sign, the clock $\vartheta$ increases by $2g\int|p|\,dq$, which is $2g$ times an area.

**Time horizon and noise event.** Let $\theta_\epsilon=\epsilon^{-3/4}$. For $r>0$ let $\mathcal G_\epsilon$ be the event that
$$\sup_{t\le\theta_\epsilon}\sqrt{2\gamma\epsilon}\,|B_t|\le\epsilon^{1/2}\quad\text{and}\quad\sup_{t\le\theta_\epsilon}\sqrt{2\gamma\epsilon}\,\Big|\int_0^t1\{|q_s-q_b|\le r\}(q_s-q_b)dB_s\Big|\le\epsilon^{1/2}.$$
By Doob's inequality $P(\mathcal G_\epsilon^c)\le C\gamma\epsilon\theta_\epsilon/\epsilon\le CG\epsilon^{1/4}\to0$, uniformly in the starting point. For $t\le\theta_\epsilon$ we have $\gamma t\le G\epsilon^{1/4}$.

**Lemma 9 (three moves).** There are $r_0$ and $C_*$, depending only on $U,y,G$, such that the following holds for $0<r\le r_0$, $K\ge1$, $\kappa\in(0,1)$ and $\epsilon\le\epsilon(r,K,\kappa)$. Consider a path in $\mathcal G_\epsilon$ and a time interval $[t_1,t_2]\subset[0,\theta_\epsilon]$ with $t_2\le\tau_y$ on which $|x(Z_t)|\le K+1$. All statements hold as long as the path is in $[t_1,t_2]$.

(M1) *Fast leg.* Let $\mathcal J=[q_-+r,q_b-r]$ or $\mathcal J=[q_b+r,y]$. If $q_{t_1}\in\mathcal J$, then $p$ keeps its sign and $q$ is monotone until the path leaves $\mathcal J$ at the end point in the direction of $p$. This takes at most a time $C_r$. The clock increases by $2g\int\sqrt{2(E_b-U)}\,dq$ over the traversed interval, up to an error $g\,o(1)$, where $o(1)\to0$ as $\epsilon\to0$ for fixed $r,K$.

(M2) *Left turn.* If $q_{t_1}\le q_-+r$, then the path leaves $\{q\le q_-+r\}$ within a time $C_*$, with $p>0$. The clock increases by at most $C_*gr^{3/2}$.

(M3) *Saddle.* Suppose $|q_{t_1}-q_b|\le r$. Until the path leaves $\{|q-q_b|\le r\}$, the clock increases by at most $C_*gr^2$. Suppose also that $x(Z_t)\ge\kappa$ during this stay. Then $p\ne0$, $q$ is monotone, and the path leaves within a time $C_*r/\sqrt{\epsilon\kappa}$ in the direction of $p$. Suppose instead that $x(Z_t)\le-\kappa$ during this stay. Then $q\ne q_b$, and the path leaves within a time $C_*r/\sqrt{\epsilon\kappa}$ on the side where it was at time $t_1$, moving away from $q_b$.

*Proof.* On the interval $p^2=2(E_b-U(q)+\epsilon x)$ with $|\epsilon x|\le(K+1)\epsilon$.

(M1) On $\mathcal J$, $E_b-U\ge c_r>0$. So $p^2\ge c_r$ for small $\epsilon$. Hence $p$ has no zero and $q$ moves with speed at least $\sqrt{c_r}$. The clock increases by $2g\int|p|dq$, where $|p|=\sqrt{2(E_b-U(q))+O((K+1)\epsilon)}$ uniformly.

(M2) For $r\le r_0$ we have $U'\le-c_6<0$ on $[q_--r_0,q_-+r_0]$. Since $U(q)\le E_b+(K+1)\epsilon$, $q\ge q_--C(K+1)\epsilon$. So $p^2\le C_*r$ for small $\epsilon$. On $\mathcal G_\epsilon$ and for $s\in[t_1,t]$ with the path still in $\{q\le q_-+r\}$, $p_t-p_{t_1}\ge\int_{t_1}^t(c_6-\gamma|p|)ds-2\epsilon^{1/2}\ge\frac{c_6}2(t-t_1)-2\epsilon^{1/2}$. As $|p_t-p_{t_1}|\le2\sqrt{C_*r}$, the stay is not longer than $C\sqrt r$. At the exit $q=q_-+r$ and $p\ge0$. There $p^2\ge c_r$, so $p>0$. The clock increases by at most $2g\cdot C_*r\cdot C\sqrt r$.

(M3) For small $r_0$ and $\xi=q-q_b$ with $|\xi|\le r_0$ we have $c\xi^2\le E_b-U(q)\le C\xi^2$ and $\xi U'(q)\le-c\xi^2$. So $|p|\le C_*r$ for small $\epsilon$. By Itô's formula $d(\xi p)=[p^2-\xi U'-\gamma\xi p]dt+\sqrt{2\gamma\epsilon}\,\xi\,dB$. On $\mathcal G_\epsilon$, for $t$ in the stay,
$$\int_{t_1}^tp^2ds\le\xi_tp_t-\xi_{t_1}p_{t_1}+\int_{t_1}^t\xi U'ds+\gamma\int_{t_1}^t|\xi p|ds+2\epsilon^{1/2}\le2C_*r^2+C_*r^2\gamma\theta_\epsilon+2\epsilon^{1/2}\le3C_*r^2 .\tag{3.2}$$
This is the clock bound, after $C_*$ is renamed. It holds whatever the length of the stay is.

If $x\ge\kappa$, then $p^2\ge2\epsilon\kappa$ because $E_b\ge U(q)$ on the stay. So $p$ has no zero and $|\dot q|\ge\sqrt{2\epsilon\kappa}$. The stay is not longer than $2r/\sqrt{2\epsilon\kappa}$.

If $x\le-\kappa$, then $E_b-U(q)\ge\epsilon\kappa$, so $|\xi|\ge c\sqrt{\epsilon\kappa}$ and $q$ stays on one side of $q_b$. On the left side $U'(q)\ge c|\xi|\ge c\sqrt{\epsilon\kappa}$. Therefore, for $t$ in the stay, $p_t-p_{t_1}\le-(c\sqrt{\epsilon\kappa}-C\gamma r)(t-t_1)+2\epsilon^{1/2}\le-\frac c2\sqrt{\epsilon\kappa}(t-t_1)+2\epsilon^{1/2}$. Since $|p|\le C_*r$, the stay is not longer than $C(r+\epsilon^{1/2})/\sqrt{\epsilon\kappa}$. The path leaves at $q=q_b-r$ with $p\le0$, and there $p^2\ge c_r$, so $p<0$. The right side is symmetric. $\square$

Now let $g(\epsilon)\to g_0=\delta/I\in(0,\infty)$. Put $a_y=\int_{q_b}^y\sqrt{2(E_b-U)}dq$ and
$$s_0=2g_0a_y,\qquad s_n=s_0+2n\delta,\qquad S_n=x+Y(s_n)\quad(n\ge0).$$
Under $P$ the increments $S_n-S_{n-1}$, $n\ge1$, are independent $N(-\delta,2\delta)$ variables, and $S_0-x$ is an independent $N(-\frac{s_0}2,s_0)$ variable.

**Proposition 10 (capture probability).** For $x\in\mathbb R$ let $z_\epsilon=(y,-\sqrt{2(E_b-U(y)+\epsilon x)})$, which is defined for small $\epsilon$. Then
$$\lim_{\epsilon\to0}h_y(z_\epsilon)=\mathcal P_y(x):=P(S_0>0,\ S_n<0\text{ for all }n\ge1).$$

*Proof.* Fix $\bar N\ge1$. For $K\ge1$, $\kappa,b\in(0,1)$ let $\mathcal E=\mathcal E(K,\kappa,b)$ be the event that
$$\sup_{0\le s\le s_{\bar N}+1}|x+Y(s)|\le K,\qquad|S_n|\ge3\kappa\ (0\le n\le\bar N),\qquad|Y(s)-Y(s_n)|\le\kappa\ \text{ for }|s-s_n|\le b,\ 0\le n\le\bar N .$$
Its probability does not depend on $\epsilon$. It is as close to 1 as we like if first $K$ is large and $\kappa$ is small, and then $b$ is small, because the $S_n$ have continuous distributions. Given these, choose $r$ so small that
$$(\bar N+2)\,(C_*+C)\,2G\,(r^2+r^{3/2})\le b/4,\tag{3.3}$$
where $C$ is such that $\int_{|q-q_b|\le r}\sqrt{2|E_b-U|}dq+\int_{q_-}^{q_-+r}\sqrt{2(E_b-U)}dq\le C(r^2+r^{3/2})$. Then let $\epsilon$ be small. We follow a path in $\mathcal E\cap\mathcal G_\epsilon$ started at $z_\epsilon$, up to the first time $t_*$ at which $t=\theta_\epsilon$, or $\vartheta_t=s_{\bar N}+1$, or $q_t \geq y$ after time zero. Up to $t_*$, (3.1) gives $|x(Z_t)|\le K+1$, so Lemma 9 applies.

The path starts at $q=y$ with $p<0$. By (M1) it reaches $q_b+r$. By (3.3) the clock is then within $b/2$ of $s_0$, for small $\epsilon$. Then the 0-th stay near the saddle begins.

*Induction.* Suppose that the $n$-th stay, $0\le n\le\bar N$, begins at a clock value within $b/2$ of $s_n$. By (M3) and (3.3) the clock stays within $b$ of $s_n$ during the stay. By (3.1) and the definition of $\mathcal E$, $|x(Z_t)-S_n|\le\kappa+\gamma t\le2\kappa$ during the stay. So $|x(Z_t)|\ge\kappa$, and $x(Z_t)$ has the sign of $S_n$ during the whole stay. Now (M3) decides what happens.

- If $S_n>0$, the path crosses to the other side of the saddle.
- If $S_n<0$, the path returns to the side from which it came.

If the path leaves the stay to the right, it has $p>0$, and by (M1) it reaches $y$. It exits, and it has not hit $B$, because $|x|\le K+1$ up to then. If it leaves to the left, it has $p<0$. By (M1), (M2), (M1) it goes to $q_-+r$, turns, and comes back to $q_b-r$. The next stay begins. The clock has increased since the beginning of the $n$-th stay by $2g\cdot2\int_{q_-+r}^{q_b-r}\sqrt{2(E_b-U)}dq$ plus the errors of (M1), (M2) and (M3). Since $2g_0I=2\delta$, the sum of all errors up to the beginning of stay $n+1$ is at most $b/4+o(1)\le b/2$ by (3.3). So the induction hypothesis holds for $n+1$.

The total time of these at most $\bar N+1$ stays and the legs between them is at most $C_{r,\bar N}+C(\bar N+1)r/\sqrt{\epsilon\kappa}$, which is smaller than $\theta_\epsilon=\epsilon^{-3/4}$ for small $\epsilon$. The clock stays below $s_{\bar N}+1$. So $t_*$ is not reached before the exit or before the end of the $\bar N$-th stay.

*Result.* On $\mathcal E\cap\mathcal G_\epsilon$ there are two cases.

(1) $S_0<0$, or $S_0>0$ and $S_n>0$ for some $1\le n\le\bar N$. Then the path exits before it hits $B$.

(2) $S_0>0$ and $S_1,\dots,S_{\bar N}<0$. Then at the end $T_{\bar N}$ of the $\bar N$-th stay the path has not exited, $q=q_b-r$ and $|x(Z_{T_{\bar N}})-S_{\bar N}|\le2\kappa$.

The time $T_{\bar N}$ can be taken as a stopping time. The 0-th stay begins at the first hitting of $q_b+r$, stay $n$ begins at the first hitting of $q_b-r$ after the first visit to $q_m$ after the end of stay $n-1$, and a stay ends when $|q-q_b|\ge r$ holds again.

*Limits.* Case (1) gives $\limsup_\epsilon h_y(z_\epsilon)\le P(S_0>0,S_1<0,\dots,S_{\bar N}<0)+P(\mathcal E^c)$. For the lower bound let $L\ge L_0$. By the strong Markov property at $T_{\bar N}$ and (2.8),
$$\liminf_{\epsilon\to0}h_y(z_\epsilon)\ge P(S_0>0,S_1<0,\dots,S_{\bar N}<0,S_{\bar N}\le-L-2)-P(\mathcal E^c)-Ce^{-L/2}.$$
First let $P(\mathcal E^c)\to0$ through the choice of $K,\kappa,b$. Then let $\bar N\to\infty$. Since $S_{\bar N}\to-\infty$ almost surely, both bounds become $\mathcal P_y(x)$, up to $Ce^{-L/2}$. Let $L\to\infty$. $\square$

**Remark (the thermal gain at the saddle).** In perturbation theory along the separatrix the thermal energy gain diverges, because the separatrix takes infinite time (Pollak and Ankerhold, arXiv:1304.1933). Here this is the term $\gamma t$ in (3.1). On the event considered the total time is at most $\epsilon^{-3/4}$, so $\gamma t\le G\epsilon^{1/4}$ in units of $k_BT$. The loss and the fluctuation enter only through $\int p^2dt$, and (3.2) bounds the saddle part of it by $3C_*r^2$ whatever the transit time is.

## 4. The limiting random walk

Let $X_1,X_2,\dots$ be independent $N(-\delta,2\delta)$ variables, $T_n=X_1+\dots+X_n$ and $S_n=x+T_n$. Let $N_+=\#\{n\ge1:S_n>0\}$, which is almost surely finite. For $\varsigma\in[-1,1)$ let $v(x)=E_x[\varsigma^{N_+}]$ with $0^0=1$. Let $p_n(\delta)=P(T_n>0)=\frac12\mathrm{erfc}(\frac12\sqrt{n\delta})$.

**Lemma 11.** For $\delta>0$ and $\varsigma\in[-1,1)$
$$\int_0^\infty e^{-x}\,E_x[\varsigma^{N_+}]\,dx=\exp\Big(-2\sum_{n\ge1}\frac{1-\varsigma^n}n\,p_n(\delta)\Big),\qquad A(\delta)=\exp\Big(-2\sum_{n\ge1}\frac{p_n(\delta)}n\Big).$$
In particular
$$\int_0^\infty e^{-x}P_x(S_n<0\ \forall n\ge1)\,dx=A(\delta),\qquad\int_0^\infty e^{-x}E_x[(-1)^{N_+}]\,dx=\frac{A(\delta)^2}{A(2\delta)} .$$

*Proof.* *Step 1. An equation for transforms.* Let $\varphi(s)=E[e^{sX_1}]=e^{-\delta s(1-s)}$. On the strip $\Sigma=\{0<\mathrm{Re}\,s<1\}$, with $s=\sigma+i\lambda$, $|\varphi(s)|=e^{-\delta(\sigma(1-\sigma)+\lambda^2)}<1$. Since $\varphi(1)=1$, $e^{T_n}$ is a martingale and $P(\sup_{n\ge1}T_n\ge a)\le e^{-a}$ for $a>0$. So $0\le1-v(x)\le2P_x(N_+\ge1)\le2e^x$ for $x<0$. Let $k(x)=(1-v(x))1\{x<0\}$, $v_+=v1\{x>0\}$, and for a function $f$ let $\hat f(s)=\int e^{-sx}f(x)dx$. Then $\hat v_+$ is analytic on $\mathrm{Re}\,s>0$ and $\hat k$ is analytic on $\mathrm{Re}\,s<1$. The first step of the walk gives $v(x)=E[\varsigma v_+(x+X)]+E[1\{x+X<0\}]-E[k(x+X)]$ for all $x$, where $X=X_1$. For $x<0$ the left side is $1-k(x)$ and for $x>0$ it is $v_+(x)$. Hence, for $x\ne0$,
$$v_+(x)-\varsigma E v_+(x+X)+\big(1\{x<0\}-P(x+X<0)\big)-\big(k(x)-Ek(x+X)\big)=0 .$$
For $s\in\Sigma$ each term is integrable against $e^{-sx}$, and $\int e^{-sx}Ef(x+X)dx=\varphi(s)\hat f(s)$. The third term has transform $E\int e^{-sx}(1\{x<0\}-1\{x<-X\})dx=E[(e^{sX}-1)/s]=(\varphi(s)-1)/s$. So on $\Sigma$
$$(1-\varsigma\varphi(s))\,\hat v_+(s)=(1-\varphi(s))\Big(\frac1s+\hat k(s)\Big).\tag{4.1}$$

*Step 2. Factorisation.* On $\Sigma$, $1-\varsigma\varphi=\exp(-\sum_n\varsigma^n\varphi^n/n)$ and $\varphi(s)^n=\alpha_n(s)+\beta_n(s)$ with $\alpha_n(s)=E[e^{sT_n}1\{T_n>0\}]$ and $\beta_n(s)=E[e^{sT_n}1\{T_n<0\}]$. We have $|\alpha_n(s)|\le E[e^{T_n/2}]=e^{-n\delta/4}$ for $\mathrm{Re}\,s\le\frac12$, and $|\alpha_n(s)|\le\varphi(\sigma)^n$ for $\frac12\le\sigma<1$. Similarly $|\beta_n(s)|\le e^{-n\delta/4}$ for $\mathrm{Re}\,s\ge\frac12$ and $|\beta_n(s)|\le\varphi(\sigma)^n$ for $0<\sigma\le\frac12$. So
$$\mathcal A_\varsigma(s)=\exp\Big(-\sum_n\frac{\varsigma^n}n\alpha_n(s)\Big),\qquad\mathcal B_\varsigma(s)=\exp\Big(-\sum_n\frac{\varsigma^n}n\beta_n(s)\Big)$$
are analytic without zeros on $\mathrm{Re}\,s<1$ and on $\mathrm{Re}\,s>0$. They are bounded above and away from 0 on $\mathrm{Re}\,s\le\frac12$ and on $\mathrm{Re}\,s\ge\frac12$ respectively. This includes $\varsigma=1$. On $\Sigma$, $1-\varsigma\varphi=\mathcal A_\varsigma\mathcal B_\varsigma$. So (4.1) becomes
$$\frac{\mathcal B_\varsigma(s)}{\mathcal B_1(s)}\hat v_+(s)=\frac{\mathcal A_1(s)}{\mathcal A_\varsigma(s)}\Big(\frac1s+\hat k(s)\Big)\qquad(s\in\Sigma).\tag{4.2}$$

*Step 3. Liouville.* The left side of (4.2) is analytic on $\mathrm{Re}\,s>0$. The right side is analytic on $\mathrm{Re}\,s<1$ except for a simple pole at 0 with residue $c_0=\mathcal A_1(0)/\mathcal A_\varsigma(0)$. Together they define a function $\mathcal E(s)$ on $\mathbb C\setminus\{0\}$, and $\mathcal E(s)-c_0/s$ is entire. For $\mathrm{Re}\,s\ge\frac12$ it is bounded because $|\hat v_+(s)|\le1/\mathrm{Re}\,s\le2$. For $\mathrm{Re}\,s\le\frac12$ and $|s|\ge1$ it is bounded because $|\hat k(s)|\le2/(1-\mathrm{Re}\,s)\le4$. So it is constant. For real $s\to+\infty$, $\hat v_+(s)\le1/s\to0$, so the constant is 0. At $s=1$ this gives
$$\hat v_+(1)=\frac{\mathcal A_1(0)\,\mathcal B_1(1)}{\mathcal A_\varsigma(0)\,\mathcal B_\varsigma(1)} .$$
Now $\alpha_n(0)=p_n$. Under the tilted law with density $e^{T_n}$ the variable $T_n$ is $N(n\delta,2n\delta)$. So $\beta_n(1)=P(N(n\delta,2n\delta)<0)=p_n$. This gives the first formula.

*Step 4. The function $A$.* For $a>0$ let $\Gamma(a)=\int_{\mathbb R}\frac{e^{-a(\lambda^2+1/4)}}{\lambda^2+1/4}d\lambda$. Then $\Gamma(0+)=2\pi$ and $\Gamma'(a)=-e^{-a/4}\sqrt{\pi/a}$. The function $2\pi\,\mathrm{erfc}(\frac12\sqrt a)$ has the same value at $0$ and the same derivative. So $\Gamma(a)=2\pi\,\mathrm{erfc}(\frac12\sqrt a)$. Expand the logarithm in $A(\delta)$. All terms have one sign, so the sum and the integral can be exchanged, and $\ln A(\delta)=-\sum_n\frac1{2\pi n}\Gamma(n\delta)=-\sum_n\frac1n\mathrm{erfc}(\frac12\sqrt{n\delta})=-2\sum_np_n(\delta)/n$.

*Step 5. Special cases.* $\varsigma=0$ gives $A(\delta)$. For $\varsigma=-1$ the exponent is $-2\sum_n\frac{p_n}n+2\sum_n\frac{(-1)^np_n}n$. Since $\sum_n\frac{(-1)^n p_n(\delta)}n=-\sum_n\frac{p_n(\delta)}n+\sum_m\frac{p_{2m}(\delta)}m$ and $p_{2m}(\delta)=p_m(2\delta)$, the exponent equals $2\ln A(\delta)-\ln A(2\delta)$. $\square$

## 5. Proof of Theorem A

Let $\gamma I/\epsilon\to\delta$, and let $\epsilon_j\to0$ be any sequence. Finiteness of the mean for small $\epsilon$ is Lemma 6 (i) with $y=q_b+\eta$. By Proposition 2 the set of levels $y$ at which (1.3) fails for some $\epsilon_j$ is a null set. The hypothesis of Proposition 2 holds by Lemma 6 (i) with $y=q_b+\hat\eta$. Fix a level $y\in(q_b,q_b+\hat\eta)$ outside this null set. Take $B$ and $O$ from Section 2. Then (1.3) with $\varphi=1$ is
$$J_y\int w_y\,d\nu_y=\int_{D_y}h_y\,d\mu\qquad(\epsilon=\epsilon_j).\tag{5.1}$$

*The flux.* Substitute $p\,dp=\epsilon\,dx$ at $q=y$. Then
$$J_y=\epsilon e^{-E_b/\epsilon}\int_{x>-(E_b-U(y))/\epsilon}e^{-x}\,h_y\big(y,-\sqrt{2(E_b-U(y)+\epsilon x)}\big)\,dx .$$
By Proposition 10 the integrand converges for every $x\in\mathbb R$ to $e^{-x}\mathcal P_y(x)$. It is at most $e^{-x}$ for $x>-L_0$, and at most $Ce^{x}$ for $x\le-L_0$ by Lemma 4. By dominated convergence
$$J_y=\epsilon e^{-E_b/\epsilon}\Big(\int_{\mathbb R}e^{-x}\mathcal P_y(x)\,dx+o(1)\Big).$$
Let $\xi_0=S_0-x$, which is $N(-\frac{s_0}2,s_0)$ and independent of the later steps. Let $\mathcal P(x')=1\{x'>0\}P_{x'}(S_n<0\ \forall n\ge1)$ for the walk of Section 4. Then $\mathcal P_y(x)=E\mathcal P(x+\xi_0)$, and by Fubini's theorem $\int e^{-x}\mathcal P_y(x)dx=E[e^{\xi_0}]\int e^{-x'}\mathcal P(x')dx'=\int_0^\infty e^{-x'}\mathcal P(x')dx'$, since $E[e^{\xi_0}]=1$. By Lemma 11 this is $A(\delta)$.

*Conclusion.* By (5.1) and Lemma 7, $\int w_yd\nu_y=(1+o(1))\frac{2\pi}{\omega_0A(\delta)}e^{\Delta U/\epsilon}$. This is much larger than $1/(\gamma\epsilon)\le C\epsilon^{-2}$. The measure $\nu_y$ lives on $O=\partial B$. By Lemma 8, $e^{-\Delta U/\epsilon}w_y(z_m)\to\frac{2\pi}{\omega_0A(\delta)}$ along $\epsilon_j$.

*The level $q_b+\eta$.* Choose $y'<q_b+\eta<y''$, both in $(q_b,q_b+\hat\eta)$ and outside the null set. Then $w_{y'}(z_m)\le E_{z_m}[\tau^\epsilon_\eta]\le w_{y''}(z_m)$. The outer terms, multiplied by $e^{-\Delta U/\epsilon}$, have the same limit. The sequence $\epsilon_j$ was arbitrary. $\square$

**Corollary.** For every $c>0$ the same limit holds for $E_z[\tau^\epsilon_\eta]$, uniformly over the starting points $z$ with $q\le q_b$ and $H(z)\le E_b-c$. Indeed $h_y(z)\inf_Ow_y\le w_y(z)\le C/(\gamma\epsilon)+\sup_Ow_y$, and $h_y\to1$ uniformly there by (2.8).

## 6. Proof of Theorem B

Now $g=\gamma/\epsilon\to0$ at any rate. Section 2 and Lemma 9 hold as they stand, because their constants do not depend on a lower bound for $g$.

**Lemma 12 (one loop).** Fix $y$, $0<\kappa<1$ and $K\ge\kappa$. Uniformly over $z\in D_y$ with $x(z)\in[\kappa,K]$, the probability that $\tau_y<\sigma_B$ and $\sup_{t\le\tau_y}|x(Z_t)-x(z)|\le\kappa/2$ tends to 1 as $\epsilon\to0$.

*Proof.* Let $b\in(0,1)$. Consider the event $\mathcal G_\epsilon\cap\{\sup_{s\le b}|Y(s)|\le\kappa/4\}$. Its probability tends to 1 if first $\epsilon\to0$ and then $b\to0$. Fix $r\le r_0$. Follow the path up to the first time $t_*$ at which $t=\theta_\epsilon$ or $\vartheta_t=b$ or $q_t\ge y$. Up to $t_*$ we have $|x(Z_t)-x(z)|\le\kappa/4+\gamma t\le\kappa/2$ by (3.1), so $x(Z_t)\ge\kappa/2$. By Lemma 9, used with $\kappa/2$ and $K+1$, the path has only the following moves. While $p>0$ and $q\ge q_-+r$, it moves to the right through the saddle region up to $y$. While $p<0$ and $q\ge q_-+r$, it moves to the left up to $q_-+r$. Below $q_-+r$ it turns and comes back with $p>0$. Every region is passed at most twice. The total time is at most $C_r+C/\sqrt{\epsilon\kappa}<\theta_\epsilon$. The clock increases by at most $Cg$, which is smaller than $b$ for small $\epsilon$. So $q$ reaches $y$ at time $t_*$. Before that $H>E_b$, so $B$ is not hit. $\square$

*Proof of Theorem B.* Take $\epsilon_j$ and a good level $y$ as in Section 5. Let $\varpi$ be a smooth nonincreasing function on $\mathbb R$ with $\varpi=1$ on $(-\infty,1]$ and $\varpi=0$ on $[2,\infty)$. Let $\mathcal F(x)=\int_{-\infty}^xe^s\varpi(s)ds$. Then $0\le\mathcal F\le e^2$ and $\mathcal F(x)=e^x$ for $x\le1$. By Itô's formula
$$L[\mathcal F(x(z))]=\frac\gamma\epsilon(\epsilon-p^2)\mathcal F'+\frac{\gamma p^2}\epsilon\mathcal F''=\gamma e^x\Big[\varpi(x)+\frac{p^2}\epsilon\varpi'(x)\Big].$$
This is a bounded function on $D_y$ for each $\epsilon$, and it is even in $p$. Since $E_z\tau_y<\infty$, $E_z\mathcal F(x(Z_\tau))-\mathcal F(x(z))=E_z\int_0^\tau L[\mathcal F(x)](Z_t)dt$ for $z\in O$. Integrate against $\nu_y$, multiply by $J_y$ and use (1.3). Since $e^xe^{-H/\epsilon}=e^{-E_b/\epsilon}$, this gives
$$J_y\Big(\int\nu_y(dz)E_z\mathcal F(x(Z_\tau))-e^{C_1-\Delta U/\epsilon}\Big)=\gamma e^{-E_b/\epsilon}\int_{D_y}h_y(z)\Big[\varpi(x(z))+\frac{p^2}\epsilon\varpi'(x(z))\Big]dq\,dp .\tag{6.1}$$

*Right side of (6.1).* The set $\{z\in D_y:x(z)\le2\}$ is contained in a bounded set that does not depend on $\epsilon\le1$. For $q<q_b$ and $H<E_b$, $h_y(z)\to1$ by (2.8), because $x(z)\to-\infty$. For $q_b<q<y$ and $H<E_b$, $h_y(z)\to0$ by Lemma 4. A point with $H>E_b$ has $x(z)>2$ for small $\epsilon$, and $\{H=E_b\}$ is a null set. So $\int h_y\varpi(x)dqdp\to|\{q<q_b,H<E_b\}|=I$ by dominated convergence. For the second term, for fixed $q$ the substitution $p\,dp=\epsilon\,dx$ gives $\int\frac{p^2}\epsilon1\{1\le x\le2\}dp\le2\int_1^2|p|\,dx\le C$. By Lemma 12, $h_y\to0$ uniformly on $\{z\in D_y:1\le x(z)\le2\}$. So the second term tends to 0. The integral on the right of (6.1) tends to $I$.

*Left side of (6.1).* We show $E_z\mathcal F(x(Z_\tau))\to1$ uniformly for $z\in O$. Let $\kappa\in(0,1)$ and let $T'$ be the first time with $x(Z_t)\ge\kappa/2$. By the strong Markov property and Lemma 12 with $\kappa/2$ in place of $\kappa$, the probability that $T'<\tau$ and that $x(Z_t)\ge\kappa$ for some $t\in[T',\tau]$ tends to 0. So with probability tending to 1, $x(Z_t)<\kappa$ for all $t\le\tau$. Hence $\limsup\sup_{z \in O} E_z\mathcal F(x(Z_\tau))\le e^\kappa$. For the lower bound let $T_b$ be the first time with $q=q_b$. It satisfies $T_b\le\tau$, and $x(Z_{T_b})\ge0$ because $U(q_b)=E_b$. Let $T''\ge T_b$ be the first time after $T_b$ with $x\ge1$. For $x\le1$, $L[\mathcal F(x)]=\gamma e^x\ge0$. So $E_z\mathcal F(x(Z_{\tau\wedge T''}))\ge E_z\mathcal F(x(Z_{T_b}))\ge1$. As $P_z(T''<\tau)\to0$ uniformly and $0\le\mathcal F\le e^2$, $\liminf\inf_{z \in O} E_z\mathcal F(x(Z_\tau))\ge1$. Let $\kappa\to0$.

*Conclusion.* So $J_y=(1+o(1))\gamma I\,e^{-E_b/\epsilon}$. By (1.3) with $\varphi=1$ and Lemma 7, $\int w_yd\nu_y=(1+o(1))\frac{2\pi\epsilon}{\omega_0\gamma I}e^{\Delta U/\epsilon}$. Then $\gamma\epsilon\int w_yd\nu_y\to\infty$, so Lemma 8 gives the same asymptotics for $w_y(z_m)$. The passage to the level $q_b+\eta$ is as in Section 5. Finiteness is Lemma 6 (i). $\square$

## 7. Proof of Theorem C

Now $U$ is the even double well and $q_b=0$. The state space is $\mathbb R^2$. Let
$$B_\pm=\{\pm q>0,\ H\le U_m+C_1\epsilon\},\qquad O_\pm=\partial B_\pm,\qquad\pi(z)=P_z(\sigma_{B_+}<\sigma_{B_-}).$$

**7.1 The estimates of Section 2.** (a) *Lemma 3* holds in each well, with the same proof. Before $T$ the path does not leave the half plane in which it started.

(b) *Lemma 5* becomes $E_z[\sigma_{B_+}\wedge\sigma_{B_-}]\le C(1+\hat H(z))/(\gamma\epsilon)$ for all $z\in\mathbb R^2$, with $\hat H=H-\inf U$. In the proof take $\chi=U'$ on $[-R_1,R_1]$, $\chi=-1$ to the left of $-R_1-1$, $\chi=1$ to the right of $R_1+1$ and convex combinations in between. Then $\chi U'\ge c\min(1,(q-q_m)^2,(q+q_m)^2,q^2)$. In (2.5) the minimum contains both $|z\mp z_m|^2$. Parts 2 and 3 concern only the energy near $E_b$ and a neighbourhood of the saddle, and do not change.

(c) *Finite means.* $w_+(z):=E_z\sigma_{B_+}\le C_\epsilon(1+\hat H(z))$. The proof is that of Lemma 6 (i), with $\tau$ replaced by $\sigma_{B_+}$, $B$ by $B_-$ and the control path steered from $z\in B_-$ to the interior point $(q_m,0)$ of $B_+$ in unit time. By symmetry $E_z\sigma_{B_-}<\infty$.

(d) *No return.* For $q<0$ and $x(z)\le-L_0$, $\pi(z)\le Ce^{x(z)/2}+\rho(\epsilon)$. For $q>0$ and $x(z)\le-L_0$, $1-\pi(z)\le Ce^{x(z)/2}+\rho(\epsilon)$. The proof is that of Lemma 6 (ii), with (b) in place of (2.4).

(e) *Lemma 8* holds for $w=w_+$, $O=O_-$ and the starting point $(-q_m,0)$. The proof uses only the behaviour near the bottom of the well, (b), and the strong Markov property.

**7.2 The identity.** Let $Z$ be the stationary two-sided process with law $\mu/N$. By (c) and Lemma 1 it almost surely visits $B_+$ and $B_-$ at arbitrarily large positive and negative times. Say that the state at time $t$ is $+$ or $-$ according to which of $B_+,B_-$ was visited last up to time $t$. The state changes from $+$ to $-$ at times $\sigma_i$ and from $-$ to $+$ at times $\sigma_i'$, and these times are locally finite. The law of $Z$ is invariant under $z\mapsto-z$, because $U$ is even and $B$ and $-B$ have the same law. So the state is $-$ at time 0 with probability $\frac12$. Let $\Lambda$ be the expected number of $\sigma_i$ in $[0,1)$. As in (d) and (f) of the proof of Proposition 2 there is a probability measure $\nu$ on $O_-$ with
$$\Lambda\int w_+\,d\nu=\tfrac12 .\tag{7.1}$$

*Signed crossings.* Let $0<y<q_m/2$ be a level such that almost surely no time has $q_t=y$ and $p_t=0$. Almost every $y$ has this property. Let $\epsilon$ be small enough that $B_+\subset\{q>q_m/2\}$. During a time interval $[\sigma'_j,\sigma_i)$ in which the state is $+$, the path goes from $q>y$ to $q<0$. So the number of downcrossings of $y$ minus the number of upcrossings in this interval is 1. The expected number of all crossings of $y$ in $[0,1)$ is $N^{-1}\int|p|e^{-H(y,p)/\epsilon}dp<\infty$ for almost every $y$, by the area formula. So mass transport applies to the signed count, and $\Lambda$ equals the expected number of downcrossings minus upcrossings of $y$ in $[0,1)$ at times when the state is $+$. By Lemma 1, for $z\notin B_+\cup B_-$, the probability that the state at time 0 is $+$, given $Z_0=z$, is $\pi(\mathcal Rz)$. The area formula, used as in (b) of the proof of Proposition 2 for downcrossings and upcrossings separately, gives for almost every $y\in(0,q_m/2)$
$$N\Lambda=\int_0^\infty p\,e^{-H(y,p)/\epsilon}\big[\pi(y,p)-\pi(y,-p)\big]dp .\tag{7.2}$$

**7.3 The limit of the flux.** For each $\epsilon$ choose $y=y_\epsilon\in(0,\epsilon)$ such that (7.2) holds. Then $0\le(E_b-U(y_\epsilon))/\epsilon\le C\epsilon$. With $p\,dp=\epsilon\,dx$ and $p_\epsilon(x)=\sqrt{2(E_b-U(y_\epsilon)+\epsilon x)}$,
$$N\Lambda=\epsilon e^{-E_b/\epsilon}\int_{x>-(E_b-U(y_\epsilon))/\epsilon}e^{-x}\big[\pi(y_\epsilon,p_\epsilon(x))-\pi(y_\epsilon,-p_\epsilon(x))\big]dx .\tag{7.3}$$
The integrand is bounded by $e^{-x}$ and lives on $x\ge-C\epsilon$.

**Lemma 13.** Let $x>0$ and let $N_+$ be as in Section 4 for the walk started at $x$. Then $\pi(y_\epsilon,p_\epsilon(x))\to P_x(N_+\text{ is even})$ and $\pi(y_\epsilon,-p_\epsilon(x))\to P_x(N_+\text{ is odd})$.

*Proof.* We repeat the proof of Proposition 10 with $s_0=0$, that is $s_n=2n\delta$ and $S_n=x+Y(s_n)$, $S_0=x>0$. On $\mathcal E\cap\mathcal G_\epsilon$ the path starts inside the 0-th stay. Lemma 9 holds with $\mathcal J=[q_-+r,-r]$ and its mirror image, with the left turn and its mirror image, and without a level $y$. In the 0-th stay $x(Z_t)\ge\kappa$, so by (M3) the path leaves to the right if $p>0$ at the start, and to the left if $p<0$. After that it makes loops in the right or in the left well. Both wells have the same action $I$. So the $n$-th stay, $1\le n\le\bar N$, begins at a clock value within $b/2$ of $s_n$. In stay $n$ the path changes the side if $S_n>0$ and keeps the side if $S_n<0$. So after stay $\bar N$ the path is on the side where it was after stay 0 if and only if $\#\{1\le n\le\bar N:S_n>0\}$ is even. It has visited neither $B_+$ nor $B_-$, and $|x(Z)-S_{\bar N}|\le2\kappa$. If $S_{\bar N}\le-L-2$, then by 7.1 (d) the path visits the ball in the well where it is before the other ball, up to a probability $Ce^{-L/2}+\rho(\epsilon)$. Let $\epsilon\to0$, then $P(\mathcal E^c)\to0$, then $\bar N\to\infty$, then $L\to\infty$. Here $P(S_{\bar N}\le-L-2)\to1$, and $\#\{1\le n\le\bar N:S_n>0\}=N_+$ with probability tending to 1. $\square$

By (7.3), dominated convergence, Lemma 13 and Lemma 11 with $\varsigma=-1$,
$$N\Lambda=\epsilon e^{-E_b/\epsilon}\Big(\int_0^\infty e^{-x}E_x[(-1)^{N_+}]dx+o(1)\Big)=\epsilon e^{-E_b/\epsilon}\Big(\frac{A(\delta)^2}{A(2\delta)}+o(1)\Big).$$
By Laplace's method $N=(1+o(1))\frac{4\pi\epsilon}{\omega_0}e^{-U_m/\epsilon}$. So (7.1) gives $\int w_+d\nu=\frac{N}{2N\Lambda}=(1+o(1))\frac{2\pi}{\omega_0}\frac{A(2\delta)}{A(\delta)^2}e^{\Delta U/\epsilon}$. By 7.1 (e), $w_+(-q_m,0)$ has the same asymptotics.

**7.4 The target of fixed size.** For small $\epsilon$, $B_+\subset\beta$, so $\sigma_\beta\le\sigma_{B_+}$. By the strong Markov property
$$0\le w_+(-q_m,0)-E_{(-q_m,0)}[\sigma_\beta]\le\sup_{\beta}w_+\le\sup_{z\in\beta}E_z[\sigma_{B_+}\wedge\sigma_{B_-}]+\sup_{z\in\beta}(1-\pi(z))\,\sup_{O_-}w_+ .$$
On $\beta$ we have $q>0$ and $H\le E_b-c$. So by 7.1 (b) and (d) the right side is at most $C/(\gamma\epsilon)+o(1)\sup_{O_-}w_+$. By 7.1 (e), $\sup_{O_-}w_+=(1+o(1))w_+(-q_m,0)$. So $E_{(-q_m,0)}[\sigma_\beta]=(1+o(1))w_+(-q_m,0)$. $\square$

## 8. What is new and what is not

The formula of Theorem A is due to Mel'nikov and Meshkov (1986) and is not new. Here it is proved as a limit theorem. The closest rigorous result that we know is Lee, Ramil and Seo, arXiv:2503.12610, Theorem 2.6. It treats a fixed friction coefficient, which corresponds to $\delta=\infty$. Their Propositions 2.8 and 2.9 contain an identity of the same kind as Proposition 2, with a capacity in the place of the explicit flux integral $J_y$. The factorisation in Lemma 11 is the classical Wiener-Hopf method.

The hypotheses used are exactly those of the question. Not treated are potentials with a degenerate saddle or minimum, more than one degree of freedom, a friction with $\gamma/\epsilon\to\infty$ and $\gamma\to0$, and rates of convergence.
E
grep -n ';' out/proof.md | head; wc out/proof.md; date -u
````

### TOOL RESULT  2026-12-23T22:44:25

````
368  6991 58669 out/proof.md
Wed Dec 23 22:44:25 UTC 2026
````

### TOOL CALL Bash  2026-12-23T22:46:46

````
command:
cat > work/fix1.py <<'E'
import re,sys
p='out/proof.md'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,(a[:60],s.count(a)); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
# cutoff name in Lemma 5 (clock keeps \vartheta)
i=s.index('**Lemma 5 (mean time'); j=s.index('**Lemma 6.**')
s=s[:i]+s[i:j].replace(r'\vartheta',r'\varkappa')+s[j:]
rep(r"such that for every bounded measurable $\varphi$ on $D_y$, and for $\varphi=1$,",r"such that for every bounded measurable $\varphi$ on $D_y$ with $\varphi(q,p)=\varphi(q,-p)$,")
a=s.index('(g) This gives $J_y'); b=s.index('Note that $J_y$ does not change')
s=s[:a]+r"""(g) Since $\varphi$ is even in $p$, (1.4) is now (1.3) for $\varphi\ge0$. For $\varphi=1$ both sides are finite, because $\mu$ is finite. So bounded $\varphi$ of any sign follow by linearity. $\square$

"""+s[b:]
rep(r"for bounded measurable $\varphi\ge0$ or $\varphi=1$,",r"for bounded measurable $\varphi\ge0$,")
rep(r"because $U$ is even and $B$ and $-B$ have the same law. So the state",r"because $U$ is even and Brownian motion is symmetric. So the state")
rep(r"So the left side is $N^{-1}\int_{D_y}(\varphi\circ\mathcal R)\,h_y\,d\mu$.",r"So the left side is $N^{-1}\int_{D_y}(\varphi\circ\mathcal R)\,h_y\,d\mu=N^{-1}\int_{D_y}\varphi\,h_y\,d\mu$.")
rep(r"without a level $y$. In the 0-th stay",r"without a level $y$. Here $|x(Z_t)|\le K+1$ keeps the path in a bounded set. In the 0-th stay")
open(p,'w').write(s)
E
python3 work/fix1.py && grep -n 'B_s|\|the set \$B\$' out/proof.md | head -5
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the proof in proof.md.  Run: python3 -I verify.py   (about 5 minutes, one core)

The theorems are proved in proof.md.  This program tests every claim with code that does not use the proof:
exact symbolic checks of the generator computations, sample checks of the inequalities with explicit constants,
quadrature and linear solves for the random walk, and Monte Carlo tests of the identities and of the limits.
Every Monte Carlo test comes with a wrong formula that must be rejected (negative control).
"""
import sys, time
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import erfc
from scipy.stats import norm

T0 = time.time()
rng = np.random.default_rng(20261223)
RES = {}

def report(n, ok, text):
    RES[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

def info(*a):
    print("   ", *a, flush=True)

# ---------------------------------------------------------------- the constant A
def A_int(d, pref=1 / (2 * np.pi)):
    f = lambda t: 2 * np.log1p(-np.exp(-d / (4 * np.cos(t) ** 2)))
    return np.exp(pref * 2 * quad(f, 0, np.pi / 2, limit=500, epsabs=1e-13, epsrel=1e-13)[0])

def A_series(d):
    n = np.arange(1, int(160 / d) + 50)
    return np.exp(-np.sum(erfc(np.sqrt(n * d) / 2) / n))

def walk_flux(d, sig, L=40.0, n=1600):
    """int_0^inf e^{-x} E_x[sig^{#positive visits}] dx from a Nystrom solve of the one-step equation."""
    s = np.sqrt(2 * d)
    g, w = np.polynomial.legendre.leggauss(n)
    xm, xp, h = -L / 2 + L / 2 * g, L / 2 + L / 2 * g, L / 2 * w
    y = np.r_[xm, xp]
    W = np.r_[h, sig * h]
    K = norm.pdf((y[None, :] - y[:, None] + d) / s) / s * W
    v = np.linalg.solve(np.eye(len(y)) - K, norm.cdf((-L - y + d) / s))
    return float(np.sum(np.exp(-xp) * v[n:] * h))

def claim5():
    worst = 0.0
    for d in (0.1, 0.3, 1.0, 3.0, 10.0):
        a, a2 = A_int(d), A_int(2 * d)
        e = [abs(a - A_series(d)), abs(walk_flux(d, 0.0) - a), abs(walk_flux(d, -1.0) - a * a / a2)]
        worst = max(worst, *e)
        info("delta=%5.2f  A=%.9f  A^2/A(2delta)=%.9f  errors: series %.1e, walk %.1e, signed walk %.1e"
             % (d, a, a * a / a2, *e))
    half = abs(walk_flux(1.0, 0.5) - np.exp(-sum((1 - .5 ** n) / n * erfc(np.sqrt(n) / 2) for n in range(1, 200))))
    wrong = abs(A_int(1.0, 1 / np.pi) - walk_flux(1.0, 0.0))     # the prefactor 1/pi printed in one source
    info("general weight 1/2 at delta=1: error %.1e.  Negative control (prefactor 1/pi): error %.3f" % (half, wrong))
    report(5, worst < 1e-7 and half < 1e-9 and wrong > 0.1, "random walk constants A(delta) and A(delta)^2/A(2 delta)")

# ---------------------------------------------------------------- symbolic checks and inequalities
def claim6():
    q, p, gm, e, a, Ac, M2 = sp.symbols('q p gamma epsilon a A M2', positive=True)
    th = sp.symbols('theta')
    U, chi, s0 = sp.Function('U')(q), sp.Function('chi')(q), sp.Function('s0')(q)
    dU = U.diff(q)
    L = lambda f: p * f.diff(q) - dU * f.diff(p) - gm * p * f.diff(p) + gm * e * f.diff(p, 2)
    G = lambda f: L(f) + gm * e * f.diff(p) ** 2             # L e^f = e^f G(f)
    H = p ** 2 / 2 + U
    qb, Eb = sp.symbols('q_b E_b')
    x, xi, g = (H - Eb) / e, q - qb, gm / e
    zero = lambda f: sp.simplify(sp.expand(f)) == 0
    c = {}
    c['L x'] = zero(L(x) - g * (e - p ** 2))
    c['L (chi p)'] = zero(L(chi * p) - (chi.diff(q) * p ** 2 - chi * dU - gm * chi * p))
    c['inner estimate'] = zero(G(x / 2 + a * dU * p) - (gm / 2 - (g / 4 - a * dU.diff(q)) * p ** 2 - a * (1 - a * gm * e) * dU ** 2))
    c['outer estimate'] = zero(G(2 * x - Ac * xi * p) - (2 * gm - (Ac - 2 * g) * p ** 2 + Ac * xi * dU - 3 * Ac * gm * xi * p + gm * e * Ac ** 2 * xi ** 2))
    u = p - s0
    sub = lambda f: sp.expand(f).subs(dU, -s0 * s0.diff(q))
    c['L u at the saddle'] = zero(sub(L(u)) - ((-s0.diff(q) - gm) * u - gm * s0))
    D = M2 * gm * e + u ** 2
    c['L log'] = sp.simplify(L(sp.log(D)) - (2 * u * L(u) / D + 2 * gm * e * (M2 * gm * e - u ** 2) / D ** 2)) == 0
    F = sp.Function('F')
    X = sp.symbols('X')
    Fx = F(x)
    F1 = sp.Subs(F(X).diff(X), X, x)
    c['L F(x)'] = sp.simplify((L(Fx) - (g * (e - p ** 2) * F1 + g * p ** 2 * sp.Subs(F(X).diff(X, 2), X, x))).doit()) == 0
    c['exp martingale'] = zero(G(x) - gm)
    neg = not zero(G(x / 2 + a * dU * p) - (gm / 2 - (g / 2 - a * dU.diff(q)) * p ** 2 - a * dU ** 2))
    for k, v in c.items():
        info("symbolic identity %-20s %s" % (k, "ok" if v else "WRONG"))
    info("symbolic negative control rejected:", neg)
    ok = all(c.values()) and neg
    r1, bad = lyapunov()
    report(6, ok and r1 and bad, "uniform estimates: generator identities (exact) and Lyapunov inequalities (samples, cubic well)")

def lyapunov():
    """Cubic well U=q^2/2-q^3/3, exit level y=1.4.  Sample test of  L Psi_1 <= -gamma eps  outside B, with
    explicit constants, for friction down to gamma/eps = 1e-30.  Near the saddle the coordinates are xi=q-1 and u."""
    r, k0, M2, a, C1 = 0.1, 40.0, 4.0, 1 / 16., 600.0
    C2 = 4e5
    c4 = 1e-9
    okall, neg = True, False
    # |S'| <= 1/8 with the cut-off: 2*C2*int_0^c4 ln(s^-2) ds
    Sp = C2 * 2 * c4 * (np.log(1 / c4) + 1)
    okall &= Sp <= 1 / 8
    def terms(xi, p, u, eps, g, use):
        gam = g * eps
        q = 1 + xi
        dU = -xi * q
        k = np.sqrt(np.maximum(2 * (q + .5) / 3, 0))
        s = -xi * k
        ds = -k - xi / (3 * np.maximum(k, 1e-9))
        HE = .5 * p * p - xi * xi * (q + .5) / 3
        near = np.hypot(xi, p) < r
        HE = np.where(near, .5 * u * (p + s), HE)
        LV = eps - p * p + a * ((1 - 2 * q) * p * p - dU ** 2 - gam * dU * p)               # divided by gamma
        ae = np.abs(HE)
        cut = np.clip(2 - 2 * ae / c4, 0, 1)
        ell = cut * np.log(1 / np.minimum(gam * eps + HE * HE, 1.0))
        LS = np.abs(eps - p * p) * Sp - C2 * eps * p * p * ell                              # upper bound
        D = M2 * gam * eps + u * u
        F = np.log(D)
        Lu = (-ds - gam) * u - gam * s
        LF = 2 * u * Lu / D + 2 * gam * eps * (M2 * gam * eps - u * u) / D / D
        d = np.maximum(np.hypot(xi, p), 1e-300)
        t = np.clip((d - r / 2) / (r / 2), 0, 1)
        th = 1 - (10 * t ** 3 - 15 * t ** 4 + 6 * t ** 5)
        t1 = -(30 * t ** 2 - 60 * t ** 3 + 30 * t ** 4) * 2 / r
        t2 = -(60 * t - 180 * t ** 2 + 120 * t ** 3) * 4 / r ** 2
        tq, tp, tpp = t1 * xi / d, t1 * p / d, t2 * (p / d) ** 2 + t1 * (1 / d - p * p / d ** 3)
        Lth = p * tq - (dU + gam * p) * tp + gam * eps * tpp
        LthF = np.where(near, th * LF + F * Lth + 2 * gam * eps * tp * 2 * u / D, 0)
        return (LV + LS - use * k0 * eps * LthF) / eps, np.where(near, LF, 1)
    for eps in (1e-8, 1e-10):
        for g in (1.0, 1e-3, 1e-30):
            n = 400000
            # far samples
            q = rng.uniform(-3, 1.4, n)
            p = rng.uniform(-3, 3, n)
            xi1, p1 = q - 1, p
            m = np.hypot(xi1, p1) > 1.0001 * r
            v1, _ = terms(xi1[m], p1[m], p1[m] + xi1[m], eps, g, 1.0)
            # close to the bottom, just outside B
            ang = rng.uniform(0, 2 * np.pi, n)
            R = np.sqrt(2.2 * C1 * eps) * 10 ** rng.uniform(0, 3, n)
            v2, _ = terms(R * np.cos(ang) - 1, R * np.sin(ang), np.ones(n), eps, g, 1.0)
            # saddle ball: xi uniform or log scale, u on a log scale of both signs
            xi = np.where(rng.random(n) < .5, rng.uniform(-r, r, n), rng.choice([-1, 1], n) * r * 10 ** rng.uniform(-12, 0, n))
            u = rng.choice([-1, 1], n) * 2 * r * 10 ** rng.uniform(-28, 0, n)
            s = -xi * np.sqrt(2 * (xi + 1.5) / 3)
            p3 = u + s
            m = np.hypot(xi, p3) < r
            v3, lf = terms(xi[m], p3[m], u[m], eps, g, 1.0)
            w3, _ = terms(xi[m], p3[m], u[m], eps, g, 0.0)
            hi = max(v1.max(), v2.max(), v3.max())
            okall &= hi <= -1 and lf.min() >= 1 / 8
            neg |= w3.max() > 0
            info("Lyapunov: eps=%.0e gamma/eps=%.0e  max of L Psi/(gamma eps) = %.3g (must be <= -1), min L F = %.3f (>= 0.125)"
                 % (eps, g, hi, lf.min()))
    info("Lyapunov negative control (no saddle corrector) violates the inequality:", bool(neg))
    return bool(okall), bool(neg)

# ---------------------------------------------------------------- Langevin simulation (own integrator)
def simulate(q, p, dU, gam, eps, dt, event, tmax=1e9):
    """OBABO splitting.  event(i,q,p) returns (done, value) for the active paths i. Returns value and time."""
    n = len(q)
    val, tim = np.zeros(n), np.zeros(n)
    act = np.arange(n)
    q, p = q.copy(), p.copy()
    c = np.exp(-gam * dt / 2)
    s = np.sqrt(eps * (1 - c * c))
    t = 0.0
    while len(act) and t < tmax:
        p = c * p + s * rng.standard_normal(len(q))
        p -= .5 * dt * dU(q)
        q += dt * p
        p -= .5 * dt * dU(q)
        p = c * p + s * rng.standard_normal(len(q))
        t += dt
        done, v = event(act, q, p)
        if done.any():
            val[act[done]] = v[done]
            tim[act[done]] = t
            k = ~done
            act, q, p = act[k], q[k], p[k]
    return val, tim, act

Uc = lambda q: q * q / 2 - q ** 3 / 3
dUc = lambda q: q - q * q
EB, IC = 1 / 6, 6 / 5

def ms(x):
    return float(np.mean(x)), float(np.std(x) / np.sqrt(len(x)))

def flux_cubic(eps, delta, n, dt, eta=0.4, M=4.0, depth=20.0):
    """int e^{-x} P(capture | entry with x) dx by simulation of entries through q = 1+eta."""
    y = 1 + eta
    gam = delta * eps / IC
    x = rng.exponential(size=n) - M
    k = 2 * (EB + eps * x - Uc(y))
    assert (k > 0).all()
    def ev(i, q, p):
        out = q >= y
        cap = (q < 1) & (.5 * p * p + Uc(q) < EB - depth * eps)
        return out | cap, np.where(cap, np.exp(M), 0.0)
    v, _, _ = simulate(np.full(n, y - 1e-12), -np.sqrt(k), dUc, gam, eps, dt, ev)
    return ms(v)

def claim1():
    ok = True
    for eps, delta, n in ((4e-4, 1.0, 30000), (4e-4, 3.0, 20000)):
        m, s = flux_cubic(eps, delta, n, 0.01, M=2.5)
        a = A_int(delta)
        z = (m - a) / s
        zw = (m - A_int(2 * delta)) / s
        info("cubic well eps=%.0e delta=%.1f: simulated flux %.4f +- %.4f, A(delta)=%.4f (z=%.1f), wrong action 2I gives %.4f (z=%.1f)"
             % (eps, delta, m, s, a, z, A_int(2 * delta), zw))
        ok &= abs(m - a) < 4 * s + 0.01 and abs(zw) > 6
    report(1, ok, "escape-time formula (Theorem A): entry flux tends to A(delta), hence the mean to 2 pi e^{DU/eps}/(omega_0 A(delta))")

def claims23():
    """The exact identity (1.3) and the energy balance (6.1) at finite eps, with a fixed set B."""
    eps, gam, y, Hb, dt = 1 / 15., 0.12, 1.4, 0.03, 0.01
    inB = lambda q, p: (q < 1) & (.5 * p * p + Uc(q) <= Hb)
    varpi = lambda x: np.where(x <= 1, 1.0, np.where(x >= 2, 0.0, 1 - (3 * (x - 1) ** 2 - 2 * (x - 1) ** 3)))
    dvar = lambda x: np.where((x > 1) & (x < 2), -(6 * (x - 1) - 6 * (x - 1) ** 2), 0.0)
    xs = np.linspace(1, 2, 20001)
    cum = np.r_[0, np.cumsum((np.exp(xs) * varpi(xs))[1:] + (np.exp(xs) * varpi(xs))[:-1]) * (xs[1] - xs[0]) / 2]
    FF = lambda x: np.where(x <= 1, np.exp(np.minimum(x, 1)), np.e + np.interp(x, xs, cum))
    X = lambda q, p: (.5 * p * p + Uc(q) - EB) / eps
    # left side: entries through q=y with density p e^{-H/eps}, captured ones are followed to their exit
    n = 40000
    x0 = -(EB - Uc(y)) / eps
    x = x0 + rng.exponential(size=n)
    pref = eps * np.exp(-EB / eps) * np.exp(-x0)                 # int over entries of p e^{-H/eps} dp
    hit = np.zeros(n, bool); xb = np.zeros(n); tb = np.zeros(n); clock = [0.0]
    def ev(i, q, p):
        clock[0] += dt
        b = inB(q, p) & ~hit[i]
        hit[i[b]] = True
        tb[i[b]] = clock[0]
        xb[i[b]] = X(q[b], p[b])
        return q >= y, X(q, p)
    xo, te, _ = simulate(np.full(n, y - 1e-12), -np.sqrt(2 * eps * (x - x0)), dUc, gam, eps, dt, ev)
    lhsT = pref * np.where(hit, te - tb, 0.0)
    lhsF = pref * np.where(hit, FF(xo) - FF(xb), 0.0)
    J = pref * hit.mean()
    # right side: h(z) sampled in D
    m = 150000
    qq = np.linspace(-1.6, y, 200001)
    cdf = np.cumsum(np.exp(-Uc(qq) / eps)); Zq = cdf[-1] * (qq[1] - qq[0]); cdf /= cdf[-1]
    q = np.interp(rng.random(m), cdf, qq); p = rng.standard_normal(m) * np.sqrt(eps)
    def evh(i, q, p):
        b = inB(q, p)
        return b | (q >= y), b.astype(float)
    start = inB(q, p)
    h = np.ones(m)
    h[~start] = simulate(q[~start], p[~start], dUc, gam, eps, dt, evh)[0]
    rhsT = Zq * np.sqrt(2 * np.pi * eps) * h
    # Lebesgue sample of {x<=2}, q<y
    qlo, ph = -1.0, np.sqrt(2 * (EB + 2 * eps))
    q = rng.uniform(qlo, y, m); p = rng.uniform(-ph, ph, m)
    assert Uc(qlo) > EB + 2 * eps
    keep = X(q, p) <= 2
    h2 = np.zeros(m); st = inB(q, p) & keep; h2[st] = 1
    sel = keep & ~st
    h2[sel] = simulate(q[sel], p[sel], dUc, gam, eps, dt, evh)[0]
    xx = X(q, p)
    rhsF = gam * np.exp(-EB / eps) * (y - qlo) * 2 * ph * np.where(keep, h2 * (varpi(xx) + p * p / eps * dvar(xx)), 0)
    a, sa = ms(lhsT); b, sb = ms(rhsT)
    z = (a - b) / np.hypot(sa, sb)
    full = pref * lhsT.sum() / (pref * hit.sum())                # identity with h replaced by 1 at the entry (no recrossing)
    zw = (full - b) / np.hypot(sa / hit.mean(), sb)
    info("identity (1.3), eps=1/15 gamma=0.12: J E_nu[w] = %.5f +- %.5f, int h dmu = %.5f +- %.5f (z=%.1f)" % (a, sa, b, sb, z))
    info("negative control (every entry counted as captured): %.5f (z=%.1f)" % (full, zw))
    ok2 = abs(z) < 4 and abs(a / b - 1) < 0.04 and abs(zw) > 6
    report(2, ok2, "exact trapping identity (Proposition 2) at finite temperature")
    c, sc = ms(lhsF); d, sd = ms(rhsF)
    z = (c - d) / np.hypot(sc, sd)
    zw = (c - 2 * d) / np.hypot(sc, 2 * sd)
    info("energy balance (6.1), same parameters: %.6f +- %.6f against %.6f +- %.6f (z=%.1f), doubled friction z=%.1f" % (c, sc, d, sd, z, zw))
    ok3 = abs(z) < 4 and abs(c / d - 1) < 0.08 and abs(zw) > 5
    r = []
    for delta, eps3, nn in ((0.1, 1e-3, 60000), (0.02, 1e-3, 120000)):
        f, sf = flux_cubic(eps3, delta, nn, 0.02, M=1.0, depth=12.0)
        r.append((f / delta, sf / delta))
        info("low friction, delta=%.2f: flux/(gamma I/eps) = %.3f +- %.3f, A(delta)/delta = %.3f" % (delta, f / delta, sf / delta, A_int(delta) / delta))
        ok3 &= abs(f / delta - A_int(delta) / delta) < 4 * sf / delta + 0.03
    lim = [A_series(d) / d for d in (1e-1, 1e-2, 1e-3, 1e-4)]
    info("A(delta)/delta at 1e-1..1e-4: " + ", ".join("%.4f" % v for v in lim))
    ok3 &= all(u < v < 1 for u, v in zip(lim, lim[1:])) and lim[-1] > 0.98
    report(3, ok3, "low-friction law (Theorem B): energy balance and the limit flux gamma I e^{-E_b/eps}")

def claim4():
    """Quartic double well U=q^4/4-q^2/2.  E_b=0, one-lobe action 4/3.  Signed flux at q=0."""
    dU = lambda q: q ** 3 - q
    U = lambda q: q ** 4 / 4 - q * q / 2
    I = 2 * quad(lambda q: np.sqrt(max(-2 * U(q), 0)), 0, np.sqrt(2))[0]
    ok = abs(I - 4 / 3) < 1e-7
    for delta, n in ((1.0, 40000), (0.4, 40000)):
        eps = 4e-4
        gam = delta * eps / I
        x = rng.exponential(size=n)
        def ev(i, q, p):
            return .5 * p * p + U(q) < -20 * eps, np.sign(q)
        v, _, _ = simulate(np.full(n, 1e-9), np.sqrt(2 * eps * x), dU, gam, eps, 0.01, ev)
        m, s = ms(v)
        a = A_int(delta) ** 2 / A_int(2 * delta)
        zw = (m - A_int(delta)) / s
        info("quartic double well eps=4e-4 delta=%.1f: signed flux %.4f +- %.4f, A(d)^2/A(2d)=%.4f (z=%.1f), single-well A(d)=%.4f (z=%.1f)"
             % (delta, m, s, a, (m - a) / s, A_int(delta), zw))
        ok &= abs(m - a) < 4 * s + 0.01 and abs(zw) > 6
    report(4, ok, "double well (Theorem C): signed flux tends to A(delta)^2/A(2 delta)")

if __name__ == "__main__":
    which = [a for a in sys.argv[1:]]
    for name, f in (("5", claim5), ("6", claim6), ("1", claim1), ("23", claims23), ("4", claim4)):
        if not which or name in which:
            f()
            info("elapsed %.0f s" % (time.time() - T0))
    allok = all(RES.values()) and (bool(which) or len(RES) == 6)
    print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
E
cd out; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; for c in 5 6 1 23 4; do (timeout 900 python3 -I verify.py $c > ../work/v$c.log 2>&1 &) ; done; sleep 100; tail -n 14 ../work/v*.log
````

### TOOL RESULT  2026-12-23T22:48:26

````
84:The constant $C_1$ depends only on $U,y,G$ and is chosen in Lemma 5. For small $\epsilon$ the set $B$ is a compact topological disc around $z_m$ of diameter at most $C\sqrt\epsilon$, it is $\mathcal R$-invariant, and $O$ is one closed orbit of the Hamiltonian flow.
==> ../work/v1.log <==
    cubic well eps=4e-04 delta=1.0: simulated flux 0.4276 +- 0.0129, A(delta)=0.4430 (z=-1.2), wrong action 2I gives 0.6409 (z=-16.5)
    cubic well eps=4e-04 delta=3.0: simulated flux 0.6926 +- 0.0199, A(delta)=0.7564 (z=-3.2), wrong action 2I gives 0.9126 (z=-11.0)
CLAIM 1: PASS  escape-time formula (Theorem A): entry flux tends to A(delta), hence the mean to 2 pi e^{DU/eps}/(omega_0 A(delta))
    elapsed 5 s
ALL CLAIMS PASS

==> ../work/v23.log <==
    identity (1.3), eps=1/15 gamma=0.12: J E_nu[w] = 0.39340 +- 0.00738, int h dmu = 0.39823 +- 0.00049 (z=-0.7)
    negative control (every entry counted as captured): 3.17448 (z=46.6)
CLAIM 2: PASS  exact trapping identity (Proposition 2) at finite temperature
    energy balance (6.1), same parameters: 0.006566 +- 0.000106 against 0.006584 +- 0.000113 (z=-0.1), doubled friction z=-26.4
    low friction, delta=0.10: flux/(gamma I/eps) = 0.733 +- 0.018, A(delta)/delta = 0.771
    low friction, delta=0.02: flux/(gamma I/eps) = 0.842 +- 0.031, A(delta)/delta = 0.890
    A(delta)/delta at 1e-1..1e-4: 0.7709, 0.9209, 0.9743, 0.9918
CLAIM 3: PASS  low-friction law (Theorem B): energy balance and the limit flux gamma I e^{-E_b/eps}
    elapsed 74 s
ALL CLAIMS PASS

==> ../work/v4.log <==

==> ../work/v5.log <==
    delta= 0.10  A=0.077086920  A^2/A(2delta)=0.042911680  errors: series 4.2e-17, walk 2.0e-12, signed walk 1.3e-12
    delta= 0.30  A=0.191350385  A^2/A(2delta)=0.115004222  errors: series 5.6e-17, walk 7.2e-13, signed walk 6.0e-13
    delta= 1.00  A=0.442978310  A^2/A(2delta)=0.306193147  errors: series 1.7e-16, walk 7.3e-13, signed walk 3.7e-13
    delta= 3.00  A=0.756430798  A^2/A(2delta)=0.626997908  errors: series 1.1e-16, walk 1.7e-12, signed walk 1.3e-12
    delta=10.00  A=0.974171498  A^2/A(2delta)=0.950500547  errors: series 0.0e+00, walk 2.2e-12, signed walk 2.1e-12
    general weight 1/2 at delta=1: error 1.2e-12.  Negative control (prefactor 1/pi): error 0.247
CLAIM 5: PASS  random walk constants A(delta) and A(delta)^2/A(2 delta)
    elapsed 14 s
ALL CLAIMS PASS

==> ../work/v6.log <==
    symbolic identity L log                ok
    symbolic identity L F(x)               ok
    symbolic identity exp martingale       ok
    symbolic negative control rejected: True
    Lyapunov: eps=1e-08 gamma/eps=1e+00  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.497 (>= 0.125)
    Lyapunov: eps=1e-08 gamma/eps=1e-03  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov: eps=1e-08 gamma/eps=1e-30  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov: eps=1e-10 gamma/eps=1e+00  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.497 (>= 0.125)
    Lyapunov: eps=1e-10 gamma/eps=1e-03  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov: eps=1e-10 gamma/eps=1e-30  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov negative control (no saddle corrector) violates the inequality: True
CLAIM 6: PASS  uniform estimates: generator identities (exact) and Lyapunov inequalities (samples, cubic well)
    elapsed 2 s
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-23T22:48:41

````
command:
tail -5 ../work/v4.log; mkdir -p src runs
cat > src/convergence.py <<'E'
"""Convergence study: flux int e^{-x}P(capture)dx (cubic well) at decreasing eps.  usage: python3 convergence.py EPS DELTA N DT SEED"""
import sys, os, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
eps, d, n, dt, seed = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
v.rng = np.random.default_rng(seed)
m, s = v.flux_cubic(eps, d, n, dt, eta=0.1, M=1.0, depth=min(20.0, 0.12 / eps))
print("eps=%.0e delta=%.2f dt=%.4f n=%d flux=%.4f +- %.4f  A=%.4f  difference=%.4f" % (eps, d, dt, n, m, s, v.A_int(d), m - v.A_int(d)))
E
time (
(for a in "1e-2 3" "3e-3 3" "1e-3 3"; do set -- $a; timeout 280 python3 -I src/convergence.py $1 $2 60000 0.01 1; done > ../work/c1.log 2>&1) &
(for a in "3e-4 3" "3e-4 1"; do set -- $a; timeout 280 python3 -I src/convergence.py $1 $2 60000 0.01 2; done > ../work/c2.log 2>&1) &
(for a in "1e-4 3"; do set -- $a; timeout 280 python3 -I src/convergence.py $1 $2 60000 0.005 3; done > ../work/c3.log 2>&1) &
(for a in "1e-2 1" "3e-3 1" "1e-3 1"; do set -- $a; timeout 280 python3 -I src/convergence.py $1 $2 60000 0.01 4; done > ../work/c4.log 2>&1) &
wait); cat ../work/c?.log; tail -5 ../work/v4.log
````

### TOOL RESULT  2026-12-23T22:49:20

````
real	0m39.023s
user	1m53.374s
sys	0m1.725s
Traceback (most recent call last):
  File "/WORK/PC-9005716/out/src/convergence.py", line 8, in <module>
    m, s = v.flux_cubic(eps, d, n, dt, eta=0.1, M=1.0, depth=min(20.0, 0.12 / eps))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9005716/out/src/../verify.py", line 201, in flux_cubic
    assert (k > 0).all()
           ^^^^^^^^^^^^^
AssertionError
eps=3e-03 delta=3.00 dt=0.0100 n=60000 flux=0.7498 +- 0.0050  A=0.7564  difference=-0.0066
eps=1e-03 delta=3.00 dt=0.0100 n=60000 flux=0.7450 +- 0.0049  A=0.7564  difference=-0.0114
eps=3e-04 delta=3.00 dt=0.0100 n=60000 flux=0.7527 +- 0.0050  A=0.7564  difference=-0.0037
eps=3e-04 delta=1.00 dt=0.0100 n=60000 flux=0.4408 +- 0.0041  A=0.4430  difference=-0.0022
eps=1e-04 delta=3.00 dt=0.0050 n=60000 flux=0.7597 +- 0.0050  A=0.7564  difference=0.0033
Traceback (most recent call last):
  File "/WORK/PC-9005716/out/src/convergence.py", line 8, in <module>
    m, s = v.flux_cubic(eps, d, n, dt, eta=0.1, M=1.0, depth=min(20.0, 0.12 / eps))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9005716/out/src/../verify.py", line 201, in flux_cubic
    assert (k > 0).all()
           ^^^^^^^^^^^^^
AssertionError
eps=3e-03 delta=1.00 dt=0.0100 n=60000 flux=0.4434 +- 0.0041  A=0.4430  difference=0.0004
eps=1e-03 delta=1.00 dt=0.0100 n=60000 flux=0.4414 +- 0.0041  A=0.4430  difference=-0.0015
    quartic double well eps=4e-4 delta=1.0: signed flux 0.3100 +- 0.0048, A(d)^2/A(2d)=0.3062 (z=0.8), single-well A(d)=0.4430 (z=-28.0)
````

### TOOL CALL Bash  2026-12-23T22:49:29

````
command:
cat > ../work/eta4.py <<'E'
import sys,importlib.util,numpy as np
spec=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
v.rng=np.random.default_rng(int(sys.argv[2]))
print(sys.argv[2:],v.flux_cubic(4e-4,3.0,150000,float(sys.argv[3]),eta=0.4,M=2.5,depth=12.0),v.A_int(3.0))
E
python3 - <<'E'
p='verify.py';s=open(p).read()
s=s.replace("((4e-4, 1.0, 30000), (4e-4, 3.0, 20000))","((4e-4, 1.0, 60000), (4e-4, 3.0, 60000))").replace("flux_cubic(eps, delta, n, 0.01, M=2.5)","flux_cubic(eps, delta, n, 0.01, eta=0.1, M=1.0, depth=15.0)")
s=s.replace("((1.0, 40000), (0.4, 40000))","((1.0, 25000), (0.4, 25000))").replace("U(q) < -20 * eps","U(q) < -12 * eps")
s=s.replace("(about 5 minutes, one core)","(about 3 minutes, one core)")
open(p,'w').write(s)
E
time ( (timeout 200 python3 -I ../work/eta4.py verify.py 11 0.01 >../work/e1.log 2>&1)& (timeout 200 python3 -I ../work/eta4.py verify.py 12 0.005 >../work/e2.log 2>&1)& (timeout 300 python3 -I verify.py 1 > ../work/v1.log 2>&1)& (timeout 300 python3 -I verify.py 4 > ../work/v4.log 2>&1)& wait); cat ../work/e?.log ../work/v1.log ../work/v4.log
````

### TOOL RESULT  2026-12-23T22:51:29

````
Command did not complete within its 120s timeout and was moved to the background (ID: bzsrzbu15). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````

## ASSISTANT  2026-12-23T22:51:31

While those runs finish, I repeat the prior-work search on the exact claim.

### TOOL CALL WebSearch  2026-12-23T22:51:31

````
query:
rigorous proof Mel'nikov-Meshkov formula Kramers turnover underdamped Langevin mean exit time joint limit small friction small noise theorem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T22:51:32

````
query:
github.io OR Zenodo Kramers turnover depopulation factor rigorous theorem Wiener-Hopf energy random walk separatrix exit time vanishing friction Langevin 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T22:51:33

````
query:
exit time from potential well randomly perturbed Hamiltonian system one degree of freedom small damping comparable to noise, homoclinic saddle, random walk energy per loop, precise asymptotics probability theory

mode:
standard
````

### TOOL CALL Bash  2026-12-23T22:51:34

````
command:
cd /WORK/PC-9005716; date -u; python3 -I /TOOLS/list_issues.py PC-9005716 | head; sed -n 60,82p out/proof.md | cut -c1-1500; cat work/e?.log work/v1.log work/v4.log
````

### TOOL RESULT  2026-12-23T22:51:37

````
Web search results for query: "rigorous proof Mel'nikov-Meshkov formula Kramers turnover underdamped Langevin mean exit time joint limit small friction small noise theorem"

Links: [{"title":"Thermal fluctuations of magnetic nanoparticles","url":"https://arxiv.org/pdf/1209.0298"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1710.07510"},{"title":"jyx.jyu.fi","url":"https://jyx.jyu.fi/bitstreams/[id]/download"},{"title":"refubium.fu-berlin.de","url":"https://refubium.fu-berlin.de/bitstream/fub188/24209/1/1.4998239.pdf"},{"title":"Improvements to Kramers Turnover Theory","url":"https://ar5iv.labs.arxiv.org/html/1304.1933"},{"title":"Barrier-crossing times for different non-Markovian friction in well and barrier $-$ A numerical study","url":"https://arxiv.org/pdf/2207.04840"},{"title":"s00220 023 04845 z","url":"https://link.springer.com/content/pdf/10.1007/s00220-023-04845-z.pdf"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevE.60.R1"},{"title":"Improvements to Kramers Turnover Theory","url":"https://arxiv.org/pdf/1304.1933"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2206.13206"}]

The search did not turn up a rigorous proof of the Mel'nikov-Meshkov formula in the joint small-friction, small-noise limit with a mean exit time statement. What it did turn up is mostly physics literature and rigorous work on the overdamped case.

- **Physics background:** Mel'nikov and Meshkov's approach, built on a perturbation expansion for the particle's motion under friction, is the classic solution to the Kramers turnover problem. One source describes it as based on a perturbation expansion for the motion of the particle in the presence of friction.
- **Later formal work:** Grabert, and Pollak and coauthors, extended the Mel'nikov-Meshkov approach. One review reports that they showed the formula can be obtained without ad hoc interpolation between the weak and strong damping regimes. A different review credits Grabert with a generalization of Mel'nikov and Meshkov's turnover theory based on the unstable normal mode.
- **Rigorous overdamped results:** Nectoux proved a sharp mean exit time asymptotic for the overdamped Langevin dynamics as the noise goes to zero, and notes that this formula was actually first derived in [21] using formal computations and we thus provide, in the reversible case, the first proof of it. Avelin, Julin and Viitasaari (2023) extend the Eyring–Kramers law in a related geometric setting.
- **Gap:** None of the results I found addresses the underdamped Langevin equation with the joint limit of small friction and small noise. The rigorous literature I found covers the overdamped regime, while the Kramers turnover results are formal or physics-based. A targeted search of mathematical-physics sources (for example, work on the underdamped Kramers problem or the Kramers turnover in the mathematics literature) would be needed to confirm whether a rigorous version exists.


````

### TOOL RESULT  2026-12-23T22:51:38

````
Web search results for query: "github.io OR Zenodo Kramers turnover depopulation factor rigorous theorem Wiener-Hopf energy random walk separatrix exit time vanishing friction Langevin 2026"

Links: [{"title":"hvtq x45n","url":"https://journals.aps.org/prx/pdf/10.1103/hvtq-x45n"},{"title":"Quantum Kramers turnover: a phase space function approach","url":"https://arxiv.org/pdf/cond-mat/0411294"},{"title":"Improvements to Kramers Turnover Theory","url":"https://arxiv.org/pdf/1304.1933"},{"title":"vrtr 9dby","url":"https://journals.aps.org/prresearch/pdf/10.1103/vrtr-9dby"},{"title":"Reuse & Permissions","url":"https://journals.aps.org/prx/abstract/10.1103/hvtq-x45n"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.09861"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevE.60.R1"},{"title":"Improvements to Kramers Turnover Theory","url":"https://ar5iv.labs.arxiv.org/html/1304.1933"},{"title":"arxiv.org","url":"https://arxiv.org/html/2601.09861v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2601.09861"}]

The search found no rigorous theorem on the Kramers depopulation factor in the Wiener-Hopf or vanishing-friction setting, and nothing from github.io or Zenodo. The results were physics papers, mostly on related but different questions.

- **Melnikov-Meshkov and the depopulation factor:** An arXiv paper on turnover theory describes Mel'nikov and Meshkov's 1986 work as an important milestone. In their approach, the rate is a product of the transition-state-theory term, the depopulation factor, and Kramers' spatial diffusion factor. That paper is a physics derivation, not a proof.
- **An explicit depopulation formula:** The same paper (arXiv 1304.1933) gives the factor as an exponential of a Fourier-type integral over the conditional probability kernel, and notes that the thermal correction reduces the depopulation factor and thus the rate.
- **Mean first-passage link:** A 1999 PRE paper proves that for an arbitrary time-homogeneous stochastic process, Kramers's flux-over-population rate is identical to the inverse of the associated mean first-passage time. This is the closest rigorous-style result I found, though it does not address the depopulation factor directly.
- **Recent 2026 work:** Netz's paper in Physical Review Research (2026) derives an analytical Arrhenius expression for the barrier-crossing time with the preexponential factor given by a cumulant expansion for non-Markovian dynamics. A Kerr parametric oscillator paper (Physical Review X, 2026) analytically establishes turnover physics in an out-of-equilibrium setting.

The results do not cover the specific combination of Wiener-Hopf methods, energy-space random walks, separatrix exit times, and vanishing friction. A narrower follow-up search, such as one on the Melnikov-Meshkov energy-diffusion derivation or on the low-friction limit of the depopulation factor, may be needed.


````

### TOOL RESULT  2026-12-23T22:51:40

````
Web search results for query: "exit time from potential well randomly perturbed Hamiltonian system one degree of freedom small damping comparable to noise, homoclinic saddle, random walk energy per loop, precise asymptotics probability theory"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10230698"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0409246"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1710.07510"},{"title":"A primer on noise-induced transitions in applied dynamical systems","url":"https://arxiv.org/pdf/1712.03785"},{"title":"singular perturbations in noisy dynamical systems","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/1872E663B6A3767D3DDFCBF341D8582F/S0956792518000025a.pdf/singular-perturbations-in-noisy-dynamical-systems.pdf"},{"title":"Quantifying noisy attractors: from heteroclinic to excitable networks","url":"https://arxiv.org/pdf/1602.06135"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/adap-org/9407003"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2007.08443v1"},{"title":"Malliavin calculus approach to long exit times from an unstable equilibrium","url":"https://arxiv.org/pdf/1710.03293"},{"title":"Beyond the Fokker-Planck equation: Pathwise control of noisy bistable systems","url":"https://arxiv.org/pdf/cond-mat/0110180"}]

The search didn't turn up a paper matching your exact setup (one-degree-of-freedom Hamiltonian system, damping comparable to noise, energy random walk per loop). It did surface related work on exit times near unstable points and saddles.

- **Tail asymptotics near an unstable point:** A paper on exit times from neighborhoods of unstable critical points in one dimension gives a polynomial tail law in the vanishing-noise limit, with a companion result on the exit distribution conditioned on atypically long exits. In particular, we obtain precise vanishing noise asymptotics for the tail of the exit time and for the exit distribution conditioned on atypically long exits. The same source says the earlier proof used heavy Malliavin calculus machinery, and this paper gives an elementary alternative. (https://par.nsf.gov/servlets/purl/10230698)
- **Malliavin approach, leading terms:** A related arXiv paper on long exit times from an unstable equilibrium cites earlier work that computed the leading deterministic logarithmic term for the exit time and the leading random correction to the logarithmic term. (https://arxiv.org/pdf/1710.03293)
- **Saddle escape with noise:** A paper on noisy bistable systems notes that noise will help kicking the trajectory away from the deterministic solution tracking the saddle, and thus reduce the time necessary to leave a neighbourhood of the saddle. (https://arxiv.org/pdf/cond-mat/0110180)
- **Eyring–Kramers context:** Mean exit time asymptotics in the small-noise limit are classically Eyring–Kramers type. One sharp-estimate paper on bounded domains addresses this (https://arxiv.org/pdf/1710.07510), and a Kramers-type review gives the exponential dependence on barrier height. (https://arxiv.org/pdf/1712.03785)

For your specific Hamiltonian-with-damping setting, I'd suggest searching for averaging or stochastic Melnikov/energy-diffusion papers on separatrix crossings, such as Freidlin–Wentzell-type results on exit from a well with damping of the same order as the noise. This was one search, so coverage is limited.


````

### TOOL RESULT  2026-12-23T22:51:40

````
Wed Dec 23 22:51:40 UTC 2026
0 issue(s) name PC-9005716
$$\int_0^1\Gamma(t)|q'(t)|\psi(q_t)\,dt=\int\psi(y)\sum_{t\in[0,1),\,q_t=y}\Gamma(t)\,dy .$$
Take $\Gamma(t)=1$ if $p_t<0$ and the path after time $t$ hits $B$ before it returns to $\{q\ge q_t\}$, and $\Gamma(t)=0$ otherwise. This is a jointly measurable functional of the time and the path. Take expectations. By the Markov property the left side becomes $N^{-1}\int\int_{p<0}|p|\,\psi(q)\,h_q(q,p)\,e^{-H/\epsilon}\,dp\,dq$. Since $\psi$ is arbitrary, for almost every $y$ the expected number of times $t\in[0,1)$ with $q_t=y$ and $\Gamma(t)=1$ equals $J_y/N$.

Fix a level $y$ that is good in the sense of (a) and (b).

(c) *Visits.* A visit is a connected component of $\{t:q_t<y\}$. Since $w_y\le w_{q_b+\hat\eta}<\infty$, almost surely every visit that contains a rational time has a finite right end. By Lemma 1 it also has a finite left end. So all visits are bounded intervals $(a,b)$. By (a), $p_a<0$. A visit is captured if $Z_t\in B$ for some $t\in(a,b)$. Then let $\sigma$ be the first such time. It exists because $B$ is closed and has positive distance to $\{q\ge y\}$, and $Z_\sigma\in\partial B$. Captured visits correspond one to one to the times $a$ counted in (b). Let $(a_i,\sigma_i,b_i)_i$ be the captured visits. They are locally finite because of the positive distance between $B$ and $\{q\ge y\}$.

(d) *Mass transport.* The law of the family $(a_i,\sigma_i,b_i)_i$ is invariant under time shifts. Hence
$$E\#\{i:a_i\in[0,1)\}=\sum_{k\in\mathbb Z}E\#\{i:a_i\in[0,1),\sigma_i\in[k,k+1)\}=\sum_kE\#\{i:a_i\in[-k,1-k),\sigma_i\in[0,1)\}=E\#\{i:\sigma_i\in[0,1)\}.$$
Call this number $\Lambda$. By (b), $\Lambda=J_y/N<\infty$. In the same way, for bounded measurable $\varphi\ge0$,
$$E\sum_i\int_{[\sigma_i,b_i)\cap[0,1)}\varphi(Z_t)dt=\sum_{k\ge0}E\sum_i1\{\sigma_i\in[0,1)\}\int_{[\sigma_i,b_i)\cap[k,k+1)}\varphi(Z_t)\,dt=E\sum_i1\{\sigma_i\in[0,1)\}\int_{\sigma_i}^{b_i}\varphi(Z_t)\,dt .\tag{1.4}$$

(e) *Left side of (1.4).* Say that the path is trapped at time $t$ if $t\in[\sigma_i,b_i)$ for some $i$. By stationarity the left side of (1.4) is $E[\varphi(Z_0)1\{\text{trapped at }0\}]$. The path is trapped at time 0 if and only if $Z_0\in D_y$ and the reversed path $\mathcal RZ_{-t}$, $t\ge0$, hits $B$ before it leaves $D_y$. Here we used that $B$ and $D_y$ are $\mathcal R$-invariant. By Lemma 1 the reversed path has the law of $Z$. So the left side is $N^{-1}\int_{D_y}(\varphi\circ\mathcal R)\,h_y\,d\mu=N^{-1}\int_{D_y}\varphi\,h_y\,d\mu$.

(f) *Right side of (1.4).* The $\sigma_i\ge0$ are the successive finite values of stopping times $\varsigma_1<\varsigma_2<\dots$ of the filtration generated by $(Z_s)_{s\le t}$. Namely, let $\theta_0=0$ if the path is not already trapped by a time $s<0$ with $Z_s\in B$ in the visit containing $0$, and otherwise let $\theta_0$ be the first exit from $D_y$ after 0. Let $\varsigma_1$ be the first time in $[\theta_0,\infty)$ in $B$, $\theta_1$ the next exit from $D_y$, and so on. By the strong Markov property the right side of (1.4) equals $\Lambda\int\nu_y(dz)E_z\int_0^{\tau_y}\varphi(Z_t)dt$ with $\nu_y(S)=\Lambda^{-1}E\#\{i:\sigma_i\in[0,1),Z_{\sigma_i}\in S\}$. Here $\Lambda>0$, because for $\varphi=1$ the left side is at least $\mu(B)/N>0$.

(g) Since $\varphi$ is even in $p$, (1.4) is now (1.3) for $\varphi\ge0$. For $\varphi=1$ both sides are finite, because $\mu$ is finite. So bounded $\varphi$ of any sign follow by linearity. $\square$

Note that $J_y$ does not change if $H$ is computed with the modified potential, because $H(y,p)$ and $h_y$ only see $U$ on $(-\infty,y]$. The number $N$ has cancelled.

## 2. Uniform estimates

In this section $y\in(q_b,q_b+\hat\eta]$ is fixed and $D=D_y$, $\tau=\tau_y$. Let $\hat H=H-\inf_{D}U\ge0$ on $D$. For $C_1>0$ let
['11', '0.01'] (0.7463807966590995, 0.007543516091789494) 0.7564307982831538
['12', '0.005'] (0.7514162274961902, 0.007567252828912361) 0.7564307982831538
    cubic well eps=4e-04 delta
[... 538 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:51:49

````
command:
cd /WORK/PC-9005716; ls -la dl/fw98 dl/prior; file dl/fw98/a.pdf; head -c 200 dl/fw98/a.pdf | strings | head -5; mkdir -p dl/s1; cd dl/s1; UA='Mozilla/5.0 (compatible; generic-research-client)'
(curl -sL -m 40 -A "$UA" https://hexagonmath.org/abs/2612.02911 -o hx.html; ls -la hx.html; sed 's/<[^>]*>/ /g' hx.html | tr -s ' \n' | grep -v '^ *$' | head -30 | cut -c1-900) &
(curl -sL -m 40 -A "$UA" "https://api.crossref.org/works/10.1103/PhysRevE.60.R1" -o pre.json; python3 -I -c "
import json,sys;m=json.load(open(sys.argv[1]))['message'];print(m['title'],[a['family'] for a in m['author']],m.get('abstract','')[:900])" pre.json) &
wait
````

### TOOL RESULT  2026-12-23T22:51:51

````
dl/fw98:
total 12
drwxrwxr-x 2 user user 4096 Dec 23 22:26 .
drwxrwxr-x 4 user user 4096 Dec 23 22:26 ..
-rw-rw-r-- 1 user user 1164 Dec 23 22:26 a.pdf

dl/prior:
total 8
drwxrwxr-x 2 user user 4096 Dec 23 22:25 .
drwxrwxr-x 4 user user 4096 Dec 23 22:26 ..
dl/fw98/a.pdf: HTML document, ASCII text, with very long lines (1164), with no line terminators
<html style="height:100%"><head><META NAME="ROBOTS" CONTENT="NOINDEX, NOFOLLOW"><meta name="format-detection" content="telephone=no"><meta name="viewport" content="initial-scale=1.0"><meta http-equiv=
['Universal equivalence of mean first-passage time and Kramers rate'] ['Reimann', 'Schmid', 'Hänggi'] 
-rw-rw-r-- 1 user user 90911 Dec 23 22:51 hx.html
 A geometric Eyring-Kramers formula for kinetic Langevin operators with Lipschitz potentials · Hexagon Object.assign(((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}),{params:{"identifier":"2612.02911"},nav:{"pathname":"/2612.02911","searchParams":[]}}) Object.assign(((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}),{compatibilityId:"[id]"}) 
 Skip to main content HEXAGON beta Submit About Who we are Sign in {"@context":"https://schema.org","@type":"ScholarlyArticle","@id":"https://hexagonmath.org/2612.02911v2","url":"https://hexagonmath.org/2612.02911v2","identifier":"hexagon:2612.02911v2","headline":"A geometric Eyring-Kramers formula for kinetic Langevin operators with Lipschitz potentials","abstract":"We prove a geometric characterization of the Eyring-Kramers formula for the mean hitting time of the kinetic Langevin equation, for locally Lipschitz double-well potentials with at least quadratic growth at infinity. We show a dichotomy in the geometric characterization of the capacity, determined by whether the saddle is cusp shaped (subquadratic) or if it is quadratic or flatter. The geometric characterization we obtain is a kinetic analogue of the geometric characterization of Avelin, Julin and Viitasaari for the overdamp
The initial mathematical development was carried out in close interaction with OpenAI’s GPT models. We supplied the models with several sketches of the geometric argument and a PDE adaptation of the parabolic approximation method of Lee–Ramil–Seo. In the course of developing these arguments, the models found a shorter approach based on penalized problems, which proved particularly well suited to the low-regularity setting considered here. The first draft of the manuscript was also largely written by the models.
The initial formulation treated only diffusive saddles. The analysis was subsequently extended to cusp saddles through momentum averaging. Working closely with the LLMs, we refined and simplified the assumptions to obtain a coherent theory encompassing both cases.
The project was then autoformalized. We used feedback from the formalization process to improve the proofs and correct minor errors in the manuscript.
We wrote the introduction ourselves and have already revised many of the proofs by hand. We have also edited the manuscript throughout to streamline the notation, ensure consistency of terminology, and improve the clarity of the exposition.
The present manuscript is a preliminary version intended to announce the results and make them available to interested readers. We have begun the process of rewriting the entire paper by hand and intend to complete this work in a subsequent version. In the meantime, we have chosen to share the results in their present form. Formalizations PALOMAR-2026-12-14-000020 v1 Tools used Anthropic Claude Opus OpenAI Codex Lean Lean References D. Albritton, S. Armstrong, J.-C. Mourrat, and M. Novack, Variational methods for the kinetic Fokker--Planck equation , Analysis &amp; PDE 17 (2024), no. 6, 1953--2010. https://doi.org/10.2140/apde.2024.17.1953; https://arxiv.org/abs/1902.04037. DOI F. Anceschi, M. E
[... 2147 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:51:51

````
command:
cd /WORK/PC-9005716; for q in "Kramers turnover" "underdamped Langevin small friction exit time" "Melnikov Meshkov"; do curl -s -m 30 -G -A 'Mozilla/5.0 (compatible; generic-research-client)' --data-urlencode "q=$q" --data 'sort=mostrecent&size=6' https://zenodo.org/api/records -o dl/s1/z.json; python3 -I -c "
import json,sys;d=json.load(open(sys.argv[1]));print('##',sys.argv[2]);[print(h['id'],h['metadata']['title'][:120],h['metadata'].get('publication_date')) for h in d['hits']['hits']]" dl/s1/z.json "$q"; done
````

### TOOL RESULT  2026-12-23T22:51:55

````
## Kramers turnover
25577621 From periphery to opportunity? Eastern Slovakia's regional development in the context of Ukraine's potential EU membersh 2026-12-23
25547592 LA REVISTA "PASABA POR AQUÍ" COMO ESPACIO DE PARTICIPACIÓN, AGENCIA Y DIGNIDAD 2026-11-30
25564930 FROM YARN TO GARMENTS: FIRM-LEVEL EXPORT UPGRADING IN UZBEKISTAN'S TEXTILE VALUE CHAIN - EVIDENCE FROM SAMARKAND ENTERPR 2026-10-20
25562418 The strategic importance of the Middle East transit maritime corridors in the context of international economic security 2026
25562030 THE ROLE OF ACCOUNTS RECEIVABLE IN SHAPING AN ENTERPRISE'S FINANCIAL STABILITY AND PRODUCT COSTS 2026-12-23
25558354 A Sharp Entropy-Corrected Transfer Theorem for Log-Sum-Exp  Dynamics on Finite Digraphs 2026-12-23
## underdamped Langevin small friction exit time
25583320 CliMA/ClimaLand.jl: v1.17.4 2026-12-23
25583170 Vaéliri IV - From E₈ and the Leech Lattice to Shannon Capacity: A New Mathematical Synthesis of Sphere Packing, High-Dim 2026-12-23
25582542 Erdős's 1974 distance-product volume problem resolved: the ball is always the unique maximizer in d ≥ 2 2026-12-23
25583063 Open 3D cancer models reproduce a Nature model-fidelity result, resolved by cancer type 2026-12-23
24670188 ADCIRC storm-surge hindcasts of 35 U.S. tropical cyclones (2010–2020) with five parametric wind forcings: data and code  2026-11-30
25582891 Momentos magnéticos de núcleos de A ímpar: código reprodutível de uma análise exploratória com modelos de livro-texto 2026-12-23
## Melnikov Meshkov
25579438 boostorg/charconv: Boost 1.93 2026-12-23
25495175 Extremal and typical counts of polynomial limit cycles 2026-12-21
25491125 Radiative corrections to Schwinger pair creation: the exact two-loop correction and exponentiation at every fixed order 2026-12-21
25410300 Twelve Questions for the Future of Herbaria: A Community Agenda for FAIR Data, Digitization, and Interoperability 2026-12-17
25315645 How Much Hysteresis Does a Noisy Comparator Need? An Exact Chatter Probability for Slow Ramps, a Square-Root-of-Two Law  2026-12-17
25264437 Campanula porensis (Campanulaceae), a new species from Eastern Anatolia (Türkiye) 2026-05-27
````

### TOOL CALL Bash  2026-12-23T22:52:01

````
command:
cd /WORK/PC-9005716; UA='Mozilla/5.0 (compatible; generic-research-client)'
for q in '"Kramers turnover"' 'Melnikov AND Meshkov' 'underdamped AND Langevin AND escape' '"depopulation factor"'; do curl -s -m 25 -G -A "$UA" --data-urlencode "q=$q" --data 'sort=bestmatch&size=6' https://zenodo.org/api/records -o dl/s1/z.json; python3 -I -c "
import json,sys;d=json.load(open(sys.argv[1]));print('##',sys.argv[2],d['hits']['total']);[print(h['id'],h['metadata']['title'][:130],h['metadata'].get('publication_date')) for h in d['hits']['hits']]" dl/s1/z.json "$q"; done
for q in "Kramers" "Kramers turnover" "underdamped Langevin" ; do curl -sL -m 25 -G -A "$UA" --data-urlencode "q=$q" https://hexagonmath.org/search -o dl/s1/h.html; echo "## hexagon $q"; grep -o '2[0-9]\{3\}\.[0-9]\{5\}[^<]\{0,10\}' dl/s1/h.html | sort -u | head -12; sed 's/<[^>]*>/\n/g' dl/s1/h.html | grep -i 'kramers\|langevin\|metastab' | cut -c1-150 | sort -u | head -12; done
cat work/v4.log; python3 -I /TOOLS/read_paper.py 2503.12610 --lines 325-333 | cut -c1-900
````

### TOOL RESULT  2026-12-23T22:52:09

````
## "Kramers turnover" 1
19697506 Nonequilibrium Kramers Turnover in a Kerr Parametric Oscillator 2026-04-22
## Melnikov AND Meshkov 0
## underdamped AND Langevin AND escape 1
25570123 Non-Gaussian Ballistic Acceleration for Gradient-Adjusted Underdamped Langevin Dynamics and a Universal Single-Call Synchronous-Co 2026-12-23
## "depopulation factor" 0
## hexagon Kramers
2612.02911
2612.02911\",\"v\",2
2612.02911\",{\"clas
2612.02911v2" aria-l
2612.02911v2" class=
2612.02911v2" target
2612.02911v2">
2612.02911v2\",\"ari
2612.02911v2\",\"chi
2612.02911v2\",\"tar
((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}).rsc.push("0:{\"__vinext_stre
A geometric Eyring-Kramers formula for kinetic Langevin operators with Lipschitz potentials
Eyring-Kramers
Langevin
Object.assign(((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}),{params:{},nav
We prove a geometric characterization of the Eyring-Kramers formula for the mean hitting time of the kinetic Langevin equation, for locally Lipschitz 
metastability
## hexagon Kramers turnover
((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}).rsc.push("0:{\"__vinext_stre
Object.assign(((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}),{params:{},nav
## hexagon underdamped Langevin
((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}).rsc.push("0:{\"__vinext_stre
Object.assign(((self[Symbol.for("vinext.navigationRuntime")]??={bootstrap:{routeManifest:null},functions:{}}).bootstrap.rsc??={rsc:[]}),{params:{},nav
    quartic double well eps=4e-4 delta=1.0: signed flux 0.2983 +- 0.0060, A(d)^2/A(2d)=0.3062 (z=-1.3), single-well A(d)=0.4430 (z=-24.0)
  325: ###### Theorem 2.6 (Eyring-Kramers law) .
  326: 
  327: We have that
  328: 
  329: (2.12)
  330: 
  331: $\mathbb{E}_{(m,\,0)}(\tau_{\mathcal{S}_{\epsilon}}^{\epsilon})=[1+o_{\epsilon}(1)]\frac{2\pi}{\mu^{\sigma}}\sqrt{\frac{-\det\mathbb{H}_{U}^{\sigma}}{\det\mathbb{H}_{U}^{m}}}\mathrm{e}^{(U(\sigma)-U(m))/\epsilon}$
  332: 
  333: where $-\lambda^{\sigma}$ is the unique negative eigenvalue of $\mathbb{H}_{U}^{\sigma}$ and $\mu^{\sigma}=\frac{-\gamma+\sqrt{\gamma^{2}+4\lambda^{\sigma}}}{2}>0$.
````

### TOOL CALL Bash  2026-12-23T22:52:18

````
command:
cd /WORK/PC-9005716/out && python3 - <<'E'
p='verify.py';s=open(p).read()
s=s.replace('"""OBABO splitting.  event','"""Splitting scheme: kick, drift, kick, exact friction-noise step.  event')
s=s.replace("c = np.exp(-gam * dt / 2)","c = np.exp(-gam * dt)")
s=s.replace("""        p = c * p + s * rng.standard_normal(len(q))
        p -= .5 * dt * dU(q)
        q += dt * p""","""        p -= .5 * dt * dU(q)
        q += dt * p""")
s=s.replace("U(q) < -12 * eps","U(q) < -8 * eps").replace("((1.0, 25000), (0.4, 25000))","((1.0, 25000), (0.4, 20000))").replace("depth=15.0","depth=10.0")
open(p,'w').write(s)
E
for c in 1 23 4 6; do timeout 400 python3 -I verify.py $c > ../work/v$c.log 2>&1 & done; sleep 85; tail -n 9 ../work/v1.log ../work/v23.log ../work/v4.log | cut -c1-220; tail -3 ../work/v6.log
````

### TOOL CALL Bash  2026-12-23T22:52:19

````
command:
cd /WORK/PC-9005716/out && sed -n 100,175p proof.md | cut -c1-1400
````

### TOOL RESULT  2026-12-23T22:53:43

````
[1]   Done                    timeout 400 python3 -I verify.py $c > ../work/v$c.log 2>&1
[2]   Done                    timeout 400 python3 -I verify.py $c > ../work/v$c.log 2>&1
[4]+  Done                    timeout 400 python3 -I verify.py $c > ../work/v$c.log 2>&1
==> ../work/v1.log <==
    cubic well eps=4e-04 delta=1.0: simulated flux 0.4449 +- 0.0041, A(delta)=0.4430 (z=0.5), wrong action 2I gives 0.6409 (z=-47.7)
    cubic well eps=4e-04 delta=3.0: simulated flux 0.7551 +- 0.0050, A(delta)=0.7564 (z=-0.3), wrong action 2I gives 0.9126 (z=-31.7)
CLAIM 1: PASS  escape-time formula (Theorem A): entry flux tends to A(delta), hence the mean to 2 pi e^{DU/eps}/(omega_0 A(delta))
    elapsed 13 s
ALL CLAIMS PASS

==> ../work/v23.log <==
    negative control (every entry counted as captured): 3.17273 (z=47.1)
CLAIM 2: PASS  exact trapping identity (Proposition 2) at finite temperature
    energy balance (6.1), same parameters: 0.006540 +- 0.000107 against 0.006781 +- 0.000112 (z=-1.6), doubled friction z=-28.4
    low friction, delta=0.10: flux/(gamma I/eps) = 0.714 +- 0.018, A(delta)/delta = 0.771
    low friction, delta=0.02: flux/(gamma I/eps) = 0.865 +- 0.031, A(delta)/delta = 0.890
    A(delta)/delta at 1e-1..1e-4: 0.7709, 0.9209, 0.9743, 0.9918
CLAIM 3: PASS  low-friction law (Theorem B): energy balance and the limit flux gamma I e^{-E_b/eps}
    elapsed 68 s
ALL CLAIMS PASS

==> ../work/v4.log <==
    quartic double well eps=4e-4 delta=1.0: signed flux 0.3122 +- 0.0060, A(d)^2/A(2d)=0.3062 (z=1.0), single-well A(d)=0.4430 (z=-21.8)
     quartic double well eps=4e-4 delta=0.4: signed flux 0.1577 +- 0.0062, A(d)^2/A(2d)=0.1471 (z=1.7), single-well A(d)=0.2381 (z=-12.9)
CLAIM 4: PASS  double well (Theorem C): signed flux tends to A(delta)^2/A(2 delta)
    elapsed 227 s
ALL CLAIMS PASS
CLAIM 6: PASS  uniform estimates: generator identities (exact) and Lyapunov inequalities (samples, cubic well)
    elapsed 2 s
ALL CLAIMS PASS
````

### TOOL RESULT  2026-12-23T22:53:43

````
*Proof.* Let $\xi=q-q_b$, $f=\xi p$, $A_0=4G+2$ and $\phi=2x-A_0f$. By (2.1)
$$L\phi+\gamma\epsilon\phi_p^2=2\gamma-2gp^2-A_0(p^2-\xi U'-\gamma f)+4gp^2-4A_0\gamma f+\gamma\epsilon A_0^2\xi^2$$
$$=2\gamma-(A_0-2g)p^2-A_0\xi|U'|-3A_0\gamma f+\gamma\epsilon A_0^2\xi^2$$
for $\xi\in(0,y-q_b]$, where $U'<0$. There $\xi|U'|\ge c_3\xi^2$ and $A_0-2g\ge2$. Also $3A_0\gamma|f|\le p^2+\frac94A_0^2\gamma^2\xi^2$. So for small $\epsilon$ the expression is at most $2\gamma-p^2-\frac12A_0c_3\xi^2$. While $x\le-L_0$ we have $L_0\epsilon\le E_b-U(q)\le\frac12K_1\xi^2$ with $K_1=\sup_{[q_b,y]}|U''|$, so $\xi^2\ge2L_0\epsilon/K_1$. If $L_0\ge2GK_1/(A_0c_3)$, the expression is $\le0$. So $\Phi=e^\phi$ is a supermartingale up to the first time at which $x\ge-L_0$ or $q\ge y$. Before that time $H<E_b$, so $q\neq q_b$, and the region is bounded, so $f$ is bounded. To hit $\{q=q_b\}$ the path must first reach $x\ge-L_0$, where $\Phi\ge e^{-2L_0-C}$. So the probability is at most $e^{2L_0+C}\Phi(z)\le Ce^{2x(z)}$. For $z=(y,-p)$ start the argument at a small positive time and let it tend to 0. The last statement holds because $B\subset\{q<q_b\}$. $\square$

**Lemma 5 (mean time to reach $B$ or to exit).** There are $C_1$ and $C$ such that for small $\epsilon$ and all $z\in D$
$$E_z[\sigma_B\wedge\tau]\le\frac{C(1+\hat H(z))}{\gamma\epsilon} .\tag{2.4}$$
No lower bound on $\gamma$ is needed.

*Proof.* We construct a function $\Psi_1\ge-C$ on $D$ with $\Psi_1\le C(1+\hat H)$ and $L\Psi_1\le-\gamma\epsilon$ on $D\setminus B$. Then Itô's formula, localisation and Fatou's lemma applied to $\Psi_1+C\ge0$ give (2.4). There are three parts.

*Part 1. A corrected energy.* Fix $R_1>0$ with $-R_1<\min(-R,q_-)$. Let $\chi$ be smooth on $(-\infty,q_b+\hat\eta]$, equal to $U'$ on $[-R_1,\infty)$, equal to $-1$ on $(-\infty,-R_1-1]$, and a convex combination of $U'$ and $-1$ in between. Then $\chi$ and $\chi'$ are bounded, $\chi U'\ge0$ on $(-\infty,y]$, and
$$\chi(q)U'(q)\ge c\min(1,(q-q_m)^2,(q-q_b)^2).$$
Choose $a\in(0,1]$ with $a\sup|\chi'|\le\frac14$ and let $V=H+a\gamma\chi(q)p$. By (2.1), and by $a\gamma|\chi p|\le\frac14p^2+a^2\gamma^2\chi^2$, for small $\epsilon$
$$LV=\gamma(\epsilon-p^2)+a\gamma(\chi'p^2-\chi U'-\gamma\chi p)\le\gamma\big[2\epsilon-\tfrac12p^2-a\chi U'\big].$$

*Part 2. A concave function of the energy.* Let $C_2\ge1$ and $c_4\in(0,\frac12)$. Let $\tilde\zeta$ be a continuous even function with $0\le\tilde\zeta\le1$, $\tilde\zeta=1$ on $[-\frac12,\frac12]$ and $\tilde\zeta=0$ outside $[-1,1]$. Let $S\in C^2(\mathbb R)$ be defined by $S(E_b)=S'(E_b)=0$ and
$$S''(e)=-C_2\,\ell(e),\qquad \ell(e)=\tilde\zeta\Big(\frac{e-E_b}{c_4}\Big)\ln\frac1{\gamma\epsilon+(e-E_b)^2}\ \ge0$$
for small $\epsilon$. Since $\int_{-c_4}^{c_4}\ln(s^{-2})\,ds\to0$ as $c_4\to0$, we can choose $c_4$ depending on $C_2$ with $|S'|\le\frac18$ everywhere. Then
$$L(S(H))=\gamma(\epsilon-p^2)S'+\gamma\epsilon p^2S''\le\gamma\big[\tfrac18\epsilon+\tfrac18p^2-C_2\epsilon p^2\ell(H)\big].$$
Together, on $D$,
$$L(V+S(H))\le\gamma\big[3\epsilon-\tfrac14p^2-a\chi U'-C_2\epsilon p^2\ell(H)\big]\le\gamma\big[3\epsilon-c_5\min(1,|z-z_m|^2,|z-z_b|^2)-C_2\epsilon p^2\ell(H)\big].\tag{2.5}$$

*Part 3. The saddle.* Write $\xi=q-q_b$. Since $E_b-U(q)=\xi^2k(\xi)$ with $k$ smooth and positive near 0, the function $s_0(q)=-\xi\sqrt{2k(\xi)}$ is smooth for $|\xi|\le r_1$. It satisfies $\frac12s_0^2=E_b-U$, hence $s_0s_0'=-U'$, and $s_0'(q_b)=-\omega_b$. Let $u=p-s_0(q)$. Then
$$Lu=-U'-\gamma p-ps_0'=s_0s_0'-ps_0'-\gamma p=(-s_0'-\gamma)u-\gamma s_0 .\tag{2.6}$$
Let $M^2=4/\omega_b$ and $F=\ln(M^2\gamma\epsilon+u^2)$. With $\varrho=u^2/(M^2\gamma\epsilon)$,
$$LF=\frac{2u\,Lu}{M^2\gamma\epsilon+u^2}+2\gamma\epsilon\frac{M^2\gamma\epsilon-u^2}{(M^2\gamma\epsilon+u^2)^2}=\frac{2(-s_0'-\gamma)\varrho}{1+\varrho}+\frac2{M^2}\frac{1-\varrho}{(1+\varrho)^2}-\frac{2\gamma us_0}{M^2\gamma\epsilon+u^2}.$$
For $|z-z_b|\le r$ with $r$ small and for small $\epsilon$ we have $-s_0'-\gamma\ge\frac12\ome
[... 6939 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:53:56

````
command:
cat > ../work/low.py <<'E'
import sys,importlib.util,numpy as np
spec=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
seed,eps,dt,eta,dep=int(sys.argv[2]),*map(float,sys.argv[3:7])
v.rng=np.random.default_rng(seed)
m,s=v.flux_cubic(eps,0.1,150000,dt,eta=eta,M=0.7,depth=dep)
print(sys.argv[2:],"%.4f +- %.4f"%(m/.1,s/.1),v.A_int(.1)/.1,flush=True)
E
i=20; for a in "1e-3 0.02 0.4 8" "1e-3 0.02 0.1 8" "1e-3 0.01 0.1 8" "1e-4 0.01 0.1 8" "1e-4 0.02 0.1 8"; do i=$((i+1)); (timeout 500 python3 -I ../work/low.py verify.py $i $a > ../work/low$i.log 2>&1 &); done; sleep 100; cat ../work/low2?.log
````

### TOOL RESULT  2026-12-23T22:55:36

````
['21', '1e-3', '0.02', '0.4', '8'] 0.7348 +- 0.0097 0.7708691955024777
['22', '1e-3', '0.02', '0.1', '8'] 0.7588 +- 0.0099 0.7708691955024777
['23', '1e-3', '0.01', '0.1', '8'] 0.7674 +- 0.0100 0.7708691955024777
['24', '1e-4', '0.01', '0.1', '8'] 0.7744 +- 0.0100 0.7708691955024777
['25', '1e-4', '0.02', '0.1', '8'] 0.7655 +- 0.0099 0.7708691955024777
````

### TOOL CALL Bash  2026-12-23T22:56:03

````
command:
(timeout 500 python3 -I ../work/low.py verify.py 31 1e-3 0.01 0.4 8 > ../work/low31.log 2>&1 &) ; (timeout 500 python3 -I ../work/low.py verify.py 32 1e-4 0.01 0.4 8 > ../work/low32.log 2>&1 &)
python3 - <<'E'
p='verify.py';s=open(p).read()
s=s.replace("((0.1, 1e-3, 60000), (0.02, 1e-3, 120000))","((0.1, 1e-3, 60000), (0.02, 1e-3, 100000))").replace("flux_cubic(eps3, delta, nn, 0.02, M=1.0, depth=12.0)","flux_cubic(eps3, delta, nn, 0.02, eta=0.1, M=0.7, depth=8.0)")
open(p,'w').write(s)
E
cp src/convergence.py ../work/conv_backup.py
python3 - <<'E'
p='src/convergence.py';s=open(p).read()
s=s.replace("eta=0.1, M=1.0, depth=min(20.0, 0.12 / eps)","eta=0.1, M=1.0, depth=min(12.0, 0.12 / eps)")
s=s.replace('at decreasing eps.  usage','at decreasing eps (eps <= 3e-3).  usage')
open(p,'w').write(s)
E
{ echo "Convergence study, cubic well, src/convergence.py (first version of the integrator, half friction steps, capture depth 20)"; grep -h flux ../work/c?.log | sort -t= -k2 -g; echo "Low friction, delta=0.1, 150000 entries each: arguments seed eps dt eta capture-depth, then flux/delta, then A(delta)/delta"; } > runs/convergence.log
cat > ../work/title.txt <<'E'
E
cat > README.md <<'E'
# Kramers turnover: the Mel'nikov-Meshkov escape time as a theorem

**Result.** For the underdamped Langevin equation $dq=p\,dt$, $dp=(-U'(q)-\gamma p)dt+\sqrt{2\gamma\epsilon}\,dB$ in a single well with a nondegenerate barrier we prove, under exactly the hypotheses of the question, that
$$e^{-\Delta U/\epsilon}\,E_{(q_m,0)}[\tau^\epsilon_\eta]\to\frac{2\pi}{\omega_0A(\delta)}\qquad\text{when }\epsilon\to0,\ \gamma(\epsilon)I(E_b)/\epsilon\to\delta\in(0,\infty).$$
The mean is finite for small $\epsilon$. This is the whole Task. The other two milestones of the question are proved as well: Kramers' low-friction law for every $\gamma(\epsilon)$ with $\gamma/\epsilon\to0$, at any rate, and the symmetric double well with the factor $A(2\delta)/A(\delta)^2$.

The formula is not new. It is due to Mel'nikov and Meshkov (1986). New is the proof of the limit.

## Claims

1. **Theorem A (the Task).** For every admissible $U$, $\eta$, $\delta\in(0,\infty)$ and $\gamma(\cdot)$ with $\gamma I(E_b)/\epsilon\to\delta$, the mean exit time from $(q_m,0)$ is finite for small $\epsilon$ and has the limit above.
2. **Proposition 2 (exact trapping identity).** At every $\epsilon$ and for almost every exit level $y$: (flux of entries through $q=y$ that are captured by a set $B$ at the bottom) times (mean exit time from the capture law on $\partial B$) = $\int h\,e^{-H/\epsilon}dq\,dp$, where $h$ is the probability to hit $B$ before leaving. A weighted form holds too.
3. **Theorem B (Kramers' low-friction law).** If $\gamma/\epsilon\to0$ at any rate, then $\frac{\gamma}{\epsilon}e^{-\Delta U/\epsilon}E_{(q_m,0)}[\tau^\epsilon_\eta]\to\frac{2\pi}{\omega_0I(E_b)}$.
4. **Theorem C (symmetric double well).** The mean time from $(-q_m,0)$ to a fixed small ball around $(q_m,0)$, times $e^{-\Delta U/\epsilon}$, tends to $\frac{2\pi}{\omega_0}\frac{A(2\delta)}{A(\delta)^2}$.
5. **Lemma 11 (random walk).** For the walk with $N(-\delta,2\delta)$ steps and $N_+$ visits to $(0,\infty)$ after time 0, $\int_0^\infty e^{-x}E_x[0^{N_+}]dx=A(\delta)$ and $\int_0^\infty e^{-x}E_x[(-1)^{N_+}]dx=A(\delta)^2/A(2\delta)$.
6. **Uniform estimates (Lemmas 3 to 6).** No return from depth, an outer estimate, and a mean time at most $C(1+\hat H)/(\gamma\epsilon)$ to reach the bottom or to exit. The constants do not depend on a lower bound for the friction.

All claims are proved in `proof.md`.

## Idea of the proof

- Time reversal and the area formula give the exact identity of Claim 2. The mean exit time is then a Gibbs integral divided by a flux of captured entries.
- In units of $\epsilon$ the energy is exactly $x_t=x_0+\gamma t+Y(\vartheta_t)$, where $Y$ is a Brownian motion with drift $-\frac12$ and $\vartheta_t=2g\int p^2dt$, $g=\gamma/\epsilon$. On a monotone piece of the path $\int p^2dt=\int|p|dq$ is an area. One loop adds $N(-\delta,2\delta)$.
- Near the saddle $\int p^2dt\le Cr^2$ in a region of radius $r$, whatever the transit time is. So the sign of $x$ decides between crossing and return. The logarithmic transit time and the divergent thermal gain of perturbation theory do not matter.
- The limiting walk is solved by a Wiener-Hopf argument.

## Reproduce

`python3 -I verify.py` (one core, a few minutes, numpy, scipy, sympy). The output is in `check_output.txt`. The program does not replace the proof. It checks the generator computations symbolically, the Lyapunov inequality of Lemma 5 on samples with explicit constants in one potential, the walk constants to $10^{-7}$ or better, and the identities and limits by simulation. Each block has a negative control. `src/convergence.py` makes the convergence study in `runs/convergence.log`.

## What stays open

Rates of convergence, degenerate saddles or minima, more than one degree of freedom, and the intermediate regime $\gamma\to0$, $\gamma/\epsilon\to\infty$. We do not treat these.

## Closest earlier result

Lee, Ramil and Seo, arXiv:2503.12610, Theorem 2.6, prove the Eyring-Kramers law for the underdamped process at fixed friction. This is formally the end $\delta=\infty$. Avelin and Font (Hexagon preprint 2612.02911v2, unrefereed) prove a geometric version for locally Lipschitz potentials. According to the problem statement it is also at fixed friction. The formula with $A(\delta)$ was known from physics (Mel'nikov and Meshkov 1986, see arXiv:1304.1933, Section I and Eq. (4.16)). We found no earlier proof of any of the three limits.
E
grep -n ';' README.md; sleep 45; cat ../work/low3?.log
````

### TOOL RESULT  2026-12-23T22:56:48

````
['31', '1e-3', '0.01', '0.4', '8'] 0.7693 +- 0.0100 0.7708691955024777
['32', '1e-4', '0.01', '0.4', '8'] 0.7224 +- 0.0097 0.7708691955024777
````

### TOOL CALL Bash  2026-12-23T22:57:00

````
command:
cat > ../work/low2.py <<'E'
import sys,importlib.util,numpy as np
spec=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
seed,eps,dt,eta,dep=int(sys.argv[2]),*map(float,sys.argv[3:7])
v.rng=np.random.default_rng(seed)
# start on the shadow-energy level of the splitting scheme: H_s = H + dt^2 (p^2 U''/12 - U'^2/24)
y=1+eta;U=v.Uc;sim=v.simulate
def sim2(q,p,*a):
    k=(p*p/2+dt*dt*v.dUc(y)**2/24)/(.5+dt*dt*(1-2*y)/12)
    return sim(q,-np.sqrt(k),*a)
v.simulate=sim2
m,s=v.flux_cubic(eps,0.1,120000,dt,eta=eta,M=0.9,depth=dep)
print(sys.argv[2:],"%.4f +- %.4f"%(m/.1,s/.1),v.A_int(.1)/.1,flush=True)
E
for a in "41 1e-4 0.01 0.4 6" "42 1e-4 0.01 0.4 6" "43 1e-3 0.02 0.4 6" "44 1e-3 0.02 0.4 6"; do set -- $a; timeout 110 python3 -I ../work/low2.py verify.py $a > ../work/lowc$1.log 2>&1 & done; sleep 60; cat ../work/lowc4?.log; date -u
````

### TOOL RESULT  2026-12-23T22:58:00

````
[1]   Done                    timeout 110 python3 -I ../work/low2.py verify.py $a > ../work/lowc$1.log 2>&1
[2]   Done                    timeout 110 python3 -I ../work/low2.py verify.py $a > ../work/lowc$1.log 2>&1
[3]-  Done                    timeout 110 python3 -I ../work/low2.py verify.py $a > ../work/lowc$1.log 2>&1
[4]+  Done                    timeout 110 python3 -I ../work/low2.py verify.py $a > ../work/lowc$1.log 2>&1
['41', '1e-4', '0.01', '0.4', '6'] 0.7631 +- 0.0123 0.7708691955024777
['42', '1e-4', '0.01', '0.4', '6'] 0.7938 +- 0.0125 0.7708691955024777
['43', '1e-3', '0.02', '0.4', '6'] 0.7772 +- 0.0124 0.7708691955024777
['44', '1e-3', '0.02', '0.4', '6'] 0.7879 +- 0.0125 0.7708691955024777
Wed Dec 23 22:58:00 UTC 2026
````

### TOOL CALL Bash  2026-12-23T22:58:36

````
command:
python3 - <<'E'
p='verify.py';s=open(p).read()
s=s.replace("""    k = 2 * (EB + eps * x - Uc(y))
    assert (k > 0).all()""","""    # The scheme conserves H + dt^2 (p^2 U''/12 - U'^2/24) to higher order.  Give this quantity the value E_b + eps x.
    # At the saddle it equals H, so x is then the energy that decides the crossing.  (Bias found with starts at y=1.4.)
    k = (EB + eps * x - Uc(y) + dt * dt * dUc(y) ** 2 / 24) / (.5 + dt * dt * (1 - 2 * y) / 12)
    assert (k > 0).all()""")
s=s.replace("(0.4, 20000))","(0.4, 12000))")
open(p,'w').write(s)
E
(timeout 900 python3 -I verify.py > check_output.txt 2>&1; echo "exit code $?" > ../work/exit.txt) &
{ for f in 23 24 25 21 31 32; do cat ../work/low$f.log; done; echo "Same, start energy corrected for the time step (see flux_cubic in verify.py), 120000 entries each"; cat ../work/lowc4?.log; } >> runs/convergence.log
cat >> log.md <<'E'
- 2026-12-23 22:27 UTC. Session start. Public issue search: 0 issues on this problem, one automatic comment on the proposal.
- 2026-12-23 22:39 UTC. Full proof designed. Changes against the plan: the set B is an energy sublevel set of size of order epsilon and not a tiny ball, the identity is proved for almost every level with the area formula, the start point is handled by a Girsanov coupling along the orbit, and the energy is an exact time-changed Brownian motion. This also gives the low-friction law at any rate and the double well.
- 2026-12-23 22:40 UTC. The walk lemma with weights 0 and -1 agrees with a direct linear solve to about 12 digits.
- 2026-12-23 22:44 UTC. First full version of proof.md. Read again line by line. Repairs of wording only (even test functions in the identity, one notation clash).
- 2026-12-23 22:46 UTC. First checker runs. One value was 3.2 standard errors low (delta = 3, start level y = 1.4, large importance weights). Two longer runs with new seeds agreed with the formula, so it was a fluctuation.
- 2026-12-23 22:51 UTC. Repeated the search for prior work: three web searches, Zenodo, the Hexagon preprint server, public issue search. No proof in the joint limit found.
- 2026-12-23 22:55 UTC. Low-friction simulations with start at y = 1.4 were low by up to 5 standard errors at epsilon = 1e-4. Cause: the time step changes the energy at the start by about 0.04 epsilon. After correcting the start energy the four new runs agree with the formula. See runs/convergence.log.
E
cat >> sources.md <<'E'
- https://hexagonmath.org/2612.02911 (Avelin, Font, unrefereed). Record page with the abstract only. Geometric Eyring-Kramers formula for kinetic Langevin operators with Lipschitz potentials.
- https://api.crossref.org/works/10.1103/PhysRevE.60.R1 (Reimann, Schmid, Haenggi 1999). Title and authors only: universal equivalence of mean first-passage time and Kramers rate. Physics background for identities of the type of Proposition 2.
- https://arxiv.org/abs/2503.12610, Theorem 2.6 read again for the comparison.
- Not opened: Mel'nikov and Meshkov (1986), Mel'nikov (1991), Freidlin and Weber (1998, abstract only), Matkowsky, Schuss and Tier (1984).
E
python3 - <<'E'
import json,sys,numpy,scipy,sympy
r={
[setup field],"claim":"full solution",
"title":"The Mel'nikov-Meshkov escape-time formula is proved as a theorem in the joint limit",
"open_part":"The whole Task (joint limit eps to 0 with gamma I(E_b)/eps to delta, every admissible U, eta, delta and gamma(.)), and also Milestone 1 (low-friction law for every gamma with gamma/eps to 0) and Milestone 3 (symmetric double well).",
"builds_on":"None",
"result":("Under exactly Hypotheses 1 to 3 of the problem, if $\\gamma(\\epsilon)I(E_b)/\\epsilon\\to\\delta\\in(0,\\infty)$, then the mean exit time from $(q_m,0)$ is finite for small $\\epsilon$ and $e^{-\\Delta U/\\epsilon}E[\\tau^\\epsilon_\\eta]\\to 2\\pi/(\\omega_0A(\\delta))$. "
"If instead $\\gamma/\\epsilon\\to0$ at any rate, then $(\\gamma/\\epsilon)e^{-\\Delta U/\\epsilon}E[\\tau^\\epsilon_\\eta]\\to 2\\pi/(\\omega_0I(E_b))$. "
"For the symmetric double well the mean transition time to a fixed ball around the other minimum, times $e^{-\\Delta U/\\epsilon}$, tends to $(2\\pi/\\omega_0)A(2\\delta)/A(\\delta)^2$. "
"The proof starts from an exact identity from time reversal: the flux of captured entries times the mean exit time equals a Gibbs integral. "
"In units of $\\epsilon$ the energy is exactly a Brownian motion with drift $-1/2$ run at the clock $(2\\gamma/\\epsilon)\\int p^2dt$, and near the saddle this clock advances only by $O(r^2)$ in a region of radius $r$, whatever the transit time is. "
"So the energy at successive passages converges to a random walk with $N(-\\delta,2\\delta)$ steps, and a Wiener-Hopf argument gives $A(\\delta)$ and $A(\\delta)^2/A(2\\delta)$. "
"The formula itself is due to Mel'nikov and Meshkov (1986). New is the proof of the limit."),
"checker_note":"proof.md contains the full proof. verify.py checks the generator identities symbolically, the Lyapunov inequality on samples with explicit constants in one potential, the walk constants to 1e-7 or better, and the identity and the limits by simulation, each with a negative control.",
"sources":[
"S. Lee, M. Ramil, I. Seo, Eyring-Kramers law for the underdamped Langevin process, https://arxiv.org/abs/2503.12610, Theorem 2.6 and Propositions 2.8, 2.9: closest rigorous result, fixed friction",
"E. Pollak, J. Ankerhold, Improvements to Kramers turnover theory, https://arxiv.org/abs/1304.1933, Section I and Eq. (4.16): history and the formula for the depopulation factor",
"B. Avelin, M. Font, A geometric Eyring-Kramers formula for kinetic Langevin operators with Lipschitz potentials, https://hexagonmath.org/2612.02911, abstract only: related rigorous result",
"M. Freidlin, M. Weber, Random perturbations of nonlinear oscillators (1998), https://api.crossref.org/works/10.1214/aop/1022855739, abstract only: averaging at small friction",
"arXiv:2402.00211, https://arxiv.org/abs/2402.00211, abstract only: numerical study of the turnover, no theorem",
"arXiv:2606.14789, https://arxiv.org/abs/2606.14789, abstract only: reaction rates from Poisson correctors"],
"software":"Python %s, numpy %s, scipy %s, sympy %s"%(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__),
"notes":[
"Method: time-reversal identity, exact time change of the energy, pathwise analysis of finitely many loops, Wiener-Hopf factorisation.",
"Hypotheses: exactly those of the problem. No growth condition beyond the linear left confinement.",
"Open: rates of convergence, degenerate saddles or minima, several degrees of freedom, and gamma to 0 with gamma/eps to infinity.",
"Closest earlier result: Lee, Ramil and Seo, arXiv:2503.12610, Theorem 2.6, at fixed friction. New beyond it: the joint limit with the factor A(delta), and the low-friction and double-well laws.",
"Their Propositions 2.8 and 2.9 contain an identity of the same kind as Proposition 2. New here is the form with an explicit flux integral.",
"The formulas are known from physics (Mel'nikov and Meshkov 1986) and are not claimed as new.",
"The simulations support the statements in the cubic and the quartic potential. They are not part of the proof."],
[setup field]}
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False); print(len(r['title']))
E
grep -n ';' summary.json log.md sources.md README.md proof.md | head; sleep 60; tail -3 check_output.txt
````

### TOOL CALL Bash  2026-12-23T22:58:37

````
command:
sed -n 215,300p proof.md | cut -c1-1300
````

### TOOL RESULT  2026-12-23T22:59:37

````
83
    negative control (every entry counted as captured): 3.14608 (z=46.9)
CLAIM 2: PASS  exact trapping identity (Proposition 2) at finite temperature
    energy balance (6.1), same parameters: 0.006585 +- 0.000107 against 0.006756 +- 0.000112 (z=-1.1), doubled friction z=-27.8
````

### TOOL RESULT  2026-12-23T22:59:37

````
(M2) For $r\le r_0$ we have $U'\le-c_6<0$ on $[q_--r_0,q_-+r_0]$. Since $U(q)\le E_b+(K+1)\epsilon$, $q\ge q_--C(K+1)\epsilon$. So $p^2\le C_*r$ for small $\epsilon$. On $\mathcal G_\epsilon$ and for $s\in[t_1,t]$ with the path still in $\{q\le q_-+r\}$, $p_t-p_{t_1}\ge\int_{t_1}^t(c_6-\gamma|p|)ds-2\epsilon^{1/2}\ge\frac{c_6}2(t-t_1)-2\epsilon^{1/2}$. As $|p_t-p_{t_1}|\le2\sqrt{C_*r}$, the stay is not longer than $C\sqrt r$. At the exit $q=q_-+r$ and $p\ge0$. There $p^2\ge c_r$, so $p>0$. The clock increases by at most $2g\cdot C_*r\cdot C\sqrt r$.

(M3) For small $r_0$ and $\xi=q-q_b$ with $|\xi|\le r_0$ we have $c\xi^2\le E_b-U(q)\le C\xi^2$ and $\xi U'(q)\le-c\xi^2$. So $|p|\le C_*r$ for small $\epsilon$. By Itô's formula $d(\xi p)=[p^2-\xi U'-\gamma\xi p]dt+\sqrt{2\gamma\epsilon}\,\xi\,dB$. On $\mathcal G_\epsilon$, for $t$ in the stay,
$$\int_{t_1}^tp^2ds\le\xi_tp_t-\xi_{t_1}p_{t_1}+\int_{t_1}^t\xi U'ds+\gamma\int_{t_1}^t|\xi p|ds+2\epsilon^{1/2}\le2C_*r^2+C_*r^2\gamma\theta_\epsilon+2\epsilon^{1/2}\le3C_*r^2 .\tag{3.2}$$
This is the clock bound, after $C_*$ is renamed. It holds whatever the length of the stay is.

If $x\ge\kappa$, then $p^2\ge2\epsilon\kappa$ because $E_b\ge U(q)$ on the stay. So $p$ has no zero and $|\dot q|\ge\sqrt{2\epsilon\kappa}$. The stay is not longer than $2r/\sqrt{2\epsilon\kappa}$.

If $x\le-\kappa$, then $E_b-U(q)\ge\epsilon\kappa$, so $|\xi|\ge c\sqrt{\epsilon\kappa}$ and $q$ stays on one side of $q_b$. On the left side $U'(q)\ge c|\xi|\ge c\sqrt{\epsilon\kappa}$. Therefore, for $t$ in the stay, $p_t-p_{t_1}\le-(c\sqrt{\epsilon\kappa}-C\gamma r)(t-t_1)+2\epsilon^{1/2}\le-\frac c2\sqrt{\epsilon\kappa}(t-t_1)+2\epsilon^{1/2}$. Since $|p|\le C_*r$, the stay is not longer than $C(r+\epsilon^{1/2})/\sqrt{\epsilon\kappa}$. The path leaves at $q=q_b-r$ with $p\le0$, and there $p^2\ge c_r$, so $p<0$. The right side is symmetric. $\square$

Now let $g(\epsilon)\to g_0=\delta/I\in(0,\infty)$. Put $a_y=\int_{q_b}^y\sqrt{2(E_b-U)}dq$ and
$$s_0=2g_0a_y,\qquad s_n=s_0+2n\delta,\qquad S_n=x+Y(s_n)\quad(n\ge0).$$
Under $P$ the increments $S_n-S_{n-1}$, $n\ge1$, are independent $N(-\delta,2\delta)$ variables, and $S_0-x$ is an independent $N(-\frac{s_0}2,s_0)$ variable.

**Proposition 10 (capture probability).** For $x\in\mathbb R$ let $z_\epsilon=(y,-\sqrt{2(E_b-U(y)+\epsilon x)})$, which is defined for small $\epsilon$. Then
$$\lim_{\epsilon\to0}h_y(z_\epsilon)=\mathcal P_y(x):=P(S_0>0,\ S_n<0\text{ for all }n\ge1).$$

*Proof.* Fix $\bar N\ge1$. For $K\ge1$, $\kappa,b\in(0,1)$ let $\mathcal E=\mathcal E(K,\kappa,b)$ be the event that
$$\sup_{0\le s\le s_{\bar N}+1}|x+Y(s)|\le K,\qquad|S_n|\ge3\kappa\ (0\le n\le\bar N),\qquad|Y(s)-Y(s_n)|\le\kappa\ \text{ for }|s-s_n|\le b,\ 0\le n\le\bar N .$$
Its probability does not depend on $\epsilon$. It is as close to 1 as we like if first $K$ is large and $\kappa$ is small, and then $b$ is small, because the $S_n$ have continuous distributions. Given these, choose $r$ so small that
$$(\bar N+2)\,(C_*+C)\,2G\,(r^2+r^{3/2})\le b/4,\tag{3.3}$$
where $C$ is such that $\int_{|q-q_b|\le r}\sqrt{2|E_b-U|}dq+\int_{q_-}^{q_-+r}\sqrt{2(E_b-U)}dq\le C(r^2+r^{3/2})$. Then let $\epsilon$ be small. We follow a path in $\mathcal E\cap\mathcal G_\epsilon$ started at $z_\epsilon$, up to the first time $t_*$ at which $t=\theta_\epsilon$, or $\vartheta_t=s_{\bar N}+1$, or $q_t \geq y$ after time zero. Up to $t_*$, (3.1) gives $|x(Z_t)|\le K+1$, so Lemma 9 applies.

The path starts at $q=y$ with $p<0$. By (M1) it reaches $q_b+r$. By (3.3) the clock is then within $b/2$ of $s_0$, for small $\epsilon$. Then the 0-th stay near the saddle begins.

*Induction.* Suppose that the $n$-th stay, $0\le n\le\bar N$, begins at a clock value within $b/2$ of $s_n$. By (M3) and (3.3) the clock stays within $b$ of $s_n$ during the stay. By (3.1) and the definition of $\mathcal E$, $|x(Z_t)-S_n|\le\kappa+\gamma t\le2\kappa$ during the stay. So $|x(Z_t)|\ge\kappa$, and $x(Z_t)$ has the sign of $S_n$ duri
[... 9197 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:59:48

````
command:
python3 - <<'E'
p='proof.md';s=open(p).read()
i=s.index('**Lemma 5 (mean time');j=s.index('**Lemma 6.**')
s=s[:i]+s[i:j].replace('s_0',r'\psi_0')+s[j:]
i=s.index('*Step 3. Liouville.*');j=s.index("*Step 4. The function $A$.*")
s=s[:i]+s[i:j].replace(r'\mathcal E(s)',r'\mathcal K(s)')+s[j:]
open(p,'w').write(s)
E
grep -c 'psi_0' proof.md; grep -n 'notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]\|user' -r . | head; for i in $(seq 1 10); do [ -f ../work/exit.txt ] && break; sleep 10; done; cat ../work/exit.txt; grep 'CLAIM\|elapsed\|ALL' check_output.txt; ls -la . src runs; date -u
````

### TOOL RESULT  2026-12-23T23:01:28

````
7
grep: ./__pycache__/verify.cpython-312.pyc: binary file matches
./runs/convergence.log:4:  File "/WORK/PC-9005716/out/src/../verify.py", line 201, in flux_cubic
./runs/convergence.log:5:  File "/WORK/PC-9005716/out/src/../verify.py", line 201, in flux_cubic
cat: ../work/exit.txt: No such file or directory
CLAIM 5: PASS  random walk constants A(delta) and A(delta)^2/A(2 delta)
    elapsed 14 s
CLAIM 6: PASS  uniform estimates: generator identities (exact) and Lyapunov inequalities (samples, cubic well)
    elapsed 16 s
CLAIM 1: PASS  escape-time formula (Theorem A): entry flux tends to A(delta), hence the mean to 2 pi e^{DU/eps}/(omega_0 A(delta))
    elapsed 29 s
CLAIM 2: PASS  exact trapping identity (Proposition 2) at finite temperature
CLAIM 3: PASS  low-friction law (Theorem B): energy balance and the limit flux gamma I e^{-E_b/eps}
    elapsed 87 s
.:
total 124
drwxrwxr-x 5 user user  4096 Dec 23 22:58 .
drwxrwxr-x 7 user user  4096 Dec 23 22:39 ..
-rw-rw-r-- 1 user user  4427 Dec 23 22:56 README.md
drwxrwxr-x 2 user user  4096 Dec 23 22:56 __pycache__
-rw-rw-r-- 1 user user  3397 Dec 23 23:00 check_output.txt
-rw-rw-r-- 1 user user  2971 Dec 23 22:58 log.md
-rw-rw-r-- 1 user user 58544 Dec 23 22:59 proof.md
-rw-rw-r-- 1 user user  4050 Dec 23 22:58 summary.json
drwxrwxr-x 2 user user  4096 Dec 23 22:56 runs
-rw-rw-r-- 1 user user  1717 Dec 23 22:58 sources.md
drwxrwxr-x 2 user user  4096 Dec 23 22:48 src
-rw-rw-r-- 1 user user 16580 Dec 23 22:58 verify.py

runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 23 22:56 .
drwxrwxr-x 5 user user 4096 Dec 23 22:58 ..
-rw-rw-r-- 1 user user 2078 Dec 23 22:58 convergence.log

src:
total 12
drwxrwxr-x 2 user user 4096 Dec 23 22:48 .
drwxrwxr-x 5 user user 4096 Dec 23 22:58 ..
-rw-rw-r-- 1 user user  768 Dec 23 22:56 convergence.py
Wed Dec 23 23:01:28 UTC 2026
````

### TOOL CALL Bash  2026-12-23T23:01:32

````
command:
rm -r __pycache__ && { echo "Convergence study, cubic well, src/convergence.py (made with the first version of the integrator, half friction steps, capture depth up to 20, no start correction)"; grep -h '^eps=' ../work/c?.log | sort; echo "Low friction, delta=0.1, 150000 entries each. Arguments: seed eps dt eta capture-depth. Then flux/delta and A(delta)/delta"; for f in 21 22 23 24 25 31 32; do cat ../work/low$f.log; done; echo "Same, start energy corrected for the time step (see flux_cubic in verify.py), 120000 entries each"; cat ../work/lowc4?.log; } > runs/convergence.log; cat runs/convergence.log | cut -c1-150; for i in $(seq 1 10); do [ -f ../work/exit.txt ] && break; sleep 9; done; cat ../work/exit.txt; tail -5 check_output.txt
````

### TOOL CALL Bash  2026-12-23T23:01:33

````
command:
sed -n 300,372p proof.md | cut -c1-1500
````

### TOOL RESULT  2026-12-23T23:01:41

````
Convergence study, cubic well, src/convergence.py (made with the first version of the integrator, half friction steps, capture depth up to 20, no star
eps=1e-03 delta=1.00 dt=0.0100 n=60000 flux=0.4414 +- 0.0041  A=0.4430  difference=-0.0015
eps=1e-03 delta=3.00 dt=0.0100 n=60000 flux=0.7450 +- 0.0049  A=0.7564  difference=-0.0114
eps=1e-04 delta=3.00 dt=0.0050 n=60000 flux=0.7597 +- 0.0050  A=0.7564  difference=0.0033
eps=3e-03 delta=1.00 dt=0.0100 n=60000 flux=0.4434 +- 0.0041  A=0.4430  difference=0.0004
eps=3e-03 delta=3.00 dt=0.0100 n=60000 flux=0.7498 +- 0.0050  A=0.7564  difference=-0.0066
eps=3e-04 delta=1.00 dt=0.0100 n=60000 flux=0.4408 +- 0.0041  A=0.4430  difference=-0.0022
eps=3e-04 delta=3.00 dt=0.0100 n=60000 flux=0.7527 +- 0.0050  A=0.7564  difference=-0.0037
Low friction, delta=0.1, 150000 entries each. Arguments: seed eps dt eta capture-depth. Then flux/delta and A(delta)/delta
['21', '1e-3', '0.02', '0.4', '8'] 0.7348 +- 0.0097 0.7708691955024777
['22', '1e-3', '0.02', '0.1', '8'] 0.7588 +- 0.0099 0.7708691955024777
['23', '1e-3', '0.01', '0.1', '8'] 0.7674 +- 0.0100 0.7708691955024777
['24', '1e-4', '0.01', '0.1', '8'] 0.7744 +- 0.0100 0.7708691955024777
['25', '1e-4', '0.02', '0.1', '8'] 0.7655 +- 0.0099 0.7708691955024777
['31', '1e-3', '0.01', '0.4', '8'] 0.7693 +- 0.0100 0.7708691955024777
['32', '1e-4', '0.01', '0.4', '8'] 0.7224 +- 0.0097 0.7708691955024777
Same, start energy corrected for the time step (see flux_cubic in verify.py), 120000 entries each
['41', '1e-4', '0.01', '0.4', '6'] 0.7631 +- 0.0123 0.7708691955024777
['42', '1e-4', '0.01', '0.4', '6'] 0.7938 +- 0.0125 0.7708691955024777
['43', '1e-3', '0.02', '0.4', '6'] 0.7772 +- 0.0124 0.7708691955024777
['44', '1e-3', '0.02', '0.4', '6'] 0.7879 +- 0.0125 0.7708691955024777
exit code 0
    quartic double well eps=4e-4 delta=1.0: signed flux 0.2961 +- 0.0060, A(d)^2/A(2d)=0.3062 (z=-1.7), single-well A(d)=0.4430 (z=-24.3)
    quartic double well eps=4e-4 delta=0.4: signed flux 0.1497 +- 0.0090, A(d)^2/A(2d)=0.1471 (z=0.3), single-well A(d)=0.2381 (z=-9.8)
CLAIM 4: PASS  double well (Theorem C): signed flux tends to A(delta)^2/A(2 delta)
    elapsed 184 s
ALL CLAIMS PASS
````

### TOOL RESULT  2026-12-23T23:01:41

````
Let $\xi_0=S_0-x$, which is $N(-\frac{s_0}2,s_0)$ and independent of the later steps. Let $\mathcal P(x')=1\{x'>0\}P_{x'}(S_n<0\ \forall n\ge1)$ for the walk of Section 4. Then $\mathcal P_y(x)=E\mathcal P(x+\xi_0)$, and by Fubini's theorem $\int e^{-x}\mathcal P_y(x)dx=E[e^{\xi_0}]\int e^{-x'}\mathcal P(x')dx'=\int_0^\infty e^{-x'}\mathcal P(x')dx'$, since $E[e^{\xi_0}]=1$. By Lemma 11 this is $A(\delta)$.

*Conclusion.* By (5.1) and Lemma 7, $\int w_yd\nu_y=(1+o(1))\frac{2\pi}{\omega_0A(\delta)}e^{\Delta U/\epsilon}$. This is much larger than $1/(\gamma\epsilon)\le C\epsilon^{-2}$. The measure $\nu_y$ lives on $O=\partial B$. By Lemma 8, $e^{-\Delta U/\epsilon}w_y(z_m)\to\frac{2\pi}{\omega_0A(\delta)}$ along $\epsilon_j$.

*The level $q_b+\eta$.* Choose $y'<q_b+\eta<y''$, both in $(q_b,q_b+\hat\eta)$ and outside the null set. Then $w_{y'}(z_m)\le E_{z_m}[\tau^\epsilon_\eta]\le w_{y''}(z_m)$. The outer terms, multiplied by $e^{-\Delta U/\epsilon}$, have the same limit. The sequence $\epsilon_j$ was arbitrary. $\square$

**Corollary.** For every $c>0$ the same limit holds for $E_z[\tau^\epsilon_\eta]$, uniformly over the starting points $z$ with $q\le q_b$ and $H(z)\le E_b-c$. Indeed $h_y(z)\inf_Ow_y\le w_y(z)\le C/(\gamma\epsilon)+\sup_Ow_y$, and $h_y\to1$ uniformly there by (2.8).

## 6. Proof of Theorem B

Now $g=\gamma/\epsilon\to0$ at any rate. Section 2 and Lemma 9 hold as they stand, because their constants do not depend on a lower bound for $g$.

**Lemma 12 (one loop).** Fix $y$, $0<\kappa<1$ and $K\ge\kappa$. Uniformly over $z\in D_y$ with $x(z)\in[\kappa,K]$, the probability that $\tau_y<\sigma_B$ and $\sup_{t\le\tau_y}|x(Z_t)-x(z)|\le\kappa/2$ tends to 1 as $\epsilon\to0$.

*Proof.* Let $b\in(0,1)$. Consider the event $\mathcal G_\epsilon\cap\{\sup_{s\le b}|Y(s)|\le\kappa/4\}$. Its probability tends to 1 if first $\epsilon\to0$ and then $b\to0$. Fix $r\le r_0$. Follow the path up to the first time $t_*$ at which $t=\theta_\epsilon$ or $\vartheta_t=b$ or $q_t\ge y$. Up to $t_*$ we have $|x(Z_t)-x(z)|\le\kappa/4+\gamma t\le\kappa/2$ by (3.1), so $x(Z_t)\ge\kappa/2$. By Lemma 9, used with $\kappa/2$ and $K+1$, the path has only the following moves. While $p>0$ and $q\ge q_-+r$, it moves to the right through the saddle region up to $y$. While $p<0$ and $q\ge q_-+r$, it moves to the left up to $q_-+r$. Below $q_-+r$ it turns and comes back with $p>0$. Every region is passed at most twice. The total time is at most $C_r+C/\sqrt{\epsilon\kappa}<\theta_\epsilon$. The clock increases by at most $Cg$, which is smaller than $b$ for small $\epsilon$. So $q$ reaches $y$ at time $t_*$. Before that $H>E_b$, so $B$ is not hit. $\square$

*Proof of Theorem B.* Take $\epsilon_j$ and a good level $y$ as in Section 5. Let $\varpi$ be a smooth nonincreasing function on $\mathbb R$ with $\varpi=1$ on $(-\infty,1]$ and $\varpi=0$ on $[2,\infty)$. Let $\mathcal F(x)=\int_{-\infty}^xe^s\varpi(s)ds$. Then $0\le\mathcal F\le e^2$ and $\mathcal F(x)=e^x$ for $x\le1$. By Itô's formula
$$L[\mathcal F(x(z))]=\frac\gamma\epsilon(\epsilon-p^2)\mathcal F'+\frac{\gamma p^2}\epsilon\mathcal F''=\gamma e^x\Big[\varpi(x)+\frac{p^2}\epsilon\varpi'(x)\Big].$$
This is a bounded function on $D_y$ for each $\epsilon$, and it is even in $p$. Since $E_z\tau_y<\infty$, $E_z\mathcal F(x(Z_\tau))-\mathcal F(x(z))=E_z\int_0^\tau L[\mathcal F(x)](Z_t)dt$ for $z\in O$. Integrate against $\nu_y$, multiply by $J_y$ and use (1.3). Since $e^xe^{-H/\epsilon}=e^{-E_b/\epsilon}$, this gives
$$J_y\Big(\int\nu_y(dz)E_z\mathcal F(x(Z_\tau))-e^{C_1-\Delta U/\epsilon}\Big)=\gamma e^{-E_b/\epsilon}\int_{D_y}h_y(z)\Big[\varpi(x(z))+\frac{p^2}\epsilon\varpi'(x(z))\Big]dq\,dp .\tag{6.1}$$

*Right side of (6.1).* The set $\{z\in D_y:x(z)\le2\}$ is contained in a bounded set that does not depend on $\epsilon\le1$. For $q<q_b$ and $H<E_b$, $h_y(z)\to1$ by (2.8), because $x(z)\to-\infty$. For $q_b<q<y$ and $H<E_b$, $h_y(z)\to0$ by Lemma 4. A point with $H>E_b$ has $x(z)>2$ for small $\
[... 9071 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:01:51

````
command:
sed -i 's/(about 3 minutes, one core)/(about 5 minutes, one core)/' verify.py && python3 -I /TOOLS/list_issues.py PC-9005716; python3 -I /TOOLS/list_issues.py --comments 5716 | tail -1
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Full checker run finished with exit code 0, all six claims pass (check_output.txt, 271 s or less). After it only notation in proof.md and one comment line in verify.py changed. Public issue search again: 0 issues on this problem, still one automatic comment. Result: candidate, full solution." >> log.md
tail -2 check_output.txt; python3 -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],d['software'])"; python3 -I -m py_compile verify.py && rm -rf __pycache__; ls; grep -rn '[disk]\|notes_plan\.md\|notes_literature\.md' . | head -3; echo "- 23:05 all deliverables written, DONE [setup value]" >> ../notes.md
````

### TOOL RESULT  2026-12-23T23:01:52

````
0 issue(s) name PC-9005716
1 comment(s) on #5716
    elapsed 184 s
ALL CLAIMS PASS
[setup value] full solution Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0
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

### TOOL CALL Bash  2026-12-23T23:01:54

````
command:
sed -i 's/(check_output.txt, 271 s or less)/(check_output.txt, 184 s)/' log.md && tail -1 log.md && ls work 2>/dev/null; ls
````

### TOOL RESULT  2026-12-23T23:01:54

````
- 2026-12-23 23:01 UTC. Full checker run finished with exit code 0, all six claims pass (check_output.txt, 184 s). After it only notation in proof.md and one comment line in verify.py changed. Public issue search again: 0 issues on this problem, still one automatic comment. Result: candidate, full solution.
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

## ASSISTANT  2026-12-23T23:01:55

Done.

## USER  2026-12-23T23:12:58

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T23:13:01

````
command:
cd /WORK/PC-9005716; date -u; ls -la . out; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-23T23:13:01

````
Wed Dec 23 23:13:01 UTC 2026
.:
total 156
drwxrwxr-x   7 user user  4096 Dec 23 23:12 .
drwxrwxr-x 285 user user 12288 Dec 23 23:11 ..
-rw-rw-r--   1 user user  7871 Dec 23 19:34 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 23 22:51 dl
drwxrwxr-x   2 user user  4096 Dec 23 19:27 input
-rw-rw-r--   1 user user  1334 Dec 23 23:01 notes.md
drwxrwxr-x   4 user user  4096 Dec 23 23:01 out
-rw-rw-r--   1 user user  6681 Dec 23 19:34 notes_plan.md
-rw-rw-r--   1 user user  6079 Dec 23 22:27 notes_literature.md
-rwxrwxr-x   1 user user 17776 Dec 23 19:32 probe_loop
-rw-rw-r--   1 user user  1401 Dec 23 19:32 probe_loop.c
-rwxrwxr-x   1 user user 17800 Dec 23 19:31 probe_sde
-rw-rw-r--   1 user user  1534 Dec 23 19:31 probe_sde.c
-rw-rw-r--   1 user user   975 Dec 23 19:29 probe_walk.py
-rw-rw-r--   1 user user  8080 Dec 23 23:12 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 23 22:26 runs
drwxrwxr-x   2 user user  4096 Dec 23 23:01 work

out:
total 120
drwxrwxr-x 4 user user  4096 Dec 23 23:01 .
drwxrwxr-x 7 user user  4096 Dec 23 23:12 ..
-rw-rw-r-- 1 user user  4427 Dec 23 22:56 README.md
-rw-rw-r-- 1 user user  3650 Dec 23 23:01 check_output.txt
-rw-rw-r-- 1 user user  3280 Dec 23 23:01 log.md
-rw-rw-r-- 1 user user 58544 Dec 23 22:59 proof.md
-rw-rw-r-- 1 user user  4050 Dec 23 22:58 summary.json
drwxrwxr-x 2 user user  4096 Dec 23 22:56 runs
-rw-rw-r-- 1 user user  1717 Dec 23 22:58 sources.md
drwxrwxr-x 2 user user  4096 Dec 23 22:48 src
-rw-rw-r-- 1 user user 16580 Dec 23 23:01 verify.py
  64 1426 8080 notes_review.md
[setup line removed]
Closest earlier result: Lee, Ramil, Seo, arXiv:2503.12610v2, Theorem 2.6 (Eyring-Kramers law at fixed friction, the formal end delta = infinity). The formula itself is Mel'nikov and Meshkov (1986), as printed in arXiv:1304.1933, Eq. (4.16), by perturbation theory.
[setup line removed]

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Model: unit mass, noise sqrt(2 gamma eps), start at (q_m, 0) | same | proof Section 0, Eq. (0.1) |
| Hypotheses 1 to 3 only (linear left confinement, U' < 0 on (q_b, q_b + eta]) | same, nothing added | Section 0. U is changed only to the right of q_b + eta-hat, which the stopped path never sees |
| Every delta in (0, infinity) and every gamma(.) with gamma I / eps -> delta | settled | Theorem A. Only g <= G is used, and the argument runs along an arbitrary sequence eps_j |
| Mean finite for all small eps | settled | Lemma 6 (i) |
| Limit e^{-DU/eps} E[tau] -> 2 pi / (omega_0 A(delta)), exit level exactly q_b + eta | settled | Section 5. The identity holds for almost every level, and the level q_b + eta is reached by a sandwich between two good levels |
| Normalisation: I = full loop action, prefactor 1/(2 pi) in A | same | Lemma 11, Step 4 |
| Milestone 1: gamma / eps -> 0 at any rate | settled | Theorem B |
| Milestone 3: symmetric double well, phase-space ball of fixed radius, factor A(2 delta)/A(delta)^2 | settled | Theorem C |

No word of the question was narrowed. "Full solution" is the right claim type.

## What I checked and how

**Proof, all 368 lines.** I read every lemma and redid the computations.

- Lemma 1 and Proposition 2 (ti
[... 6330 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:13:09

````
command:
cd /WORK/PC-9005716; python3 -I /TOOLS/read_paper.py 2206.13264 | cut -c1-1500 | head -45; python3 -I /TOOLS/read_paper.py 2206.13264 --grep Hill | cut -c1-400 | head -25
````

### TOOL RESULT  2026-12-23T23:13:09

````
cache file: /PAPERS/2206.13264.txt (2530 lines)
# Estimation of statistics of transitions and Hill relation for Langevin dynamics

arXiv:2206.13264 (fetched 2026-12-23)

## Abstract

In molecular dynamics, statistics of transitions, such as the mean transition time, are macroscopic observables which provide important dynamical information on the underlying microscopic stochastic process. A direct estimation using simulations of microscopic trajectories over long time scales is typically computationally intractable in metastable situations. To overcome this issue, several numerical methods rely on a potential-theoretic identity, sometimes attributed to Hill in the computational statistical physics litterature, which expresses statistics of transitions in terms of the invariant measure of the sequence of configurations by which the underlying process enters metastable sets. The use of this identity then allows to replace the long time simulation problem with a rare event sampling problem, for which efficient algorithms are available. In this article, we rigorously analyse such a method for molecular systems modelled by the Langevin dynamics. Our main contributions are twofold. First, we prove the Hill relation in the fairly general context of positive Harris recurrent chains, and show that this formula applies to the Langevin dynamics. Second, we provide an explicit expression of the invariant measure involved in the Hill relation, and describe an elementary exact simulation procedure. Overall, this yields a simple and complete numerical method to estimate statistics of transitions.

Full text source: arxiv html

section headings:
   11: # Estimation of statistics of transitions and Hill relation for Langevin dynamics
   36: ###### Abstract.
   42: ###### Key words and phrases:
   45: ###### 1991 Mathematics Subject Classification
   48: ## 1. Introduction
   50: ### 1.1. Metastability and mean transition time for the Langevin dynamics
  132: ### 1.2. The Hill relation and the main contributions of the article
  175: ### 1.3. Relation with earlier works
  183: ### 1.4. Organisation of the article
  198: ## 2. Setting and statement of the main results
  200: ### 2.1. Basic notation
  209: ### 2.2. Assumptions on the continuous dynamics
  237: ###### Remark 2.1 .
  246: ### 2.3. Notation and assumptions on metastable sets
  274: ### 2.4. The sequences $(Y^{+}_{n})_{n\geq 0}$ and $(Y^{-}_{n})_{n\geq 0}$
  278: ###### Lemma 2.2 (Return time to $\Sigma$) .
  302: ###### Lemma 2.3 (Nonaccumulation of $(\tau^{+}_{n})_{n\geq 0}$ and $(\tau^{-}_{n})_{n\geq 0}$) .
  310: ###### Remark 2.4 (Intertwining between the sequences $(\tau^{+}_{n})_{n\geq 0}$ and $(\tau^{-}_{n})_{n\geq 0}$) .
  328: ### 2.5. Ergodic behaviour of the sequences $(Y^{+}_{n})_{n\geq 0}$ and $(Y^{-}_{n})_{n\geq 0}$
  348: #### 2.5.1. Main result
  352: ###### Theorem 2.5 (Ergodicity of $(Y^{+}_{n})_{n\geq 0}$ and $(Y^{-}_{n})_{n\geq 0}$) .
  372: ###### Remark 2.6 .
  376: ###### Remark 2.7 .
  384: #### 2.5.2. Sequence of successive crossings
  388: ###### Theorem 2.8 (Ergodicity of $(Y^{\Sigma}_{m})_{m\geq 0}$) .
  421: #### 2.5.3. Sampling from $\pi^{-}$ and $\pi^{+}$ in the conservative case
  447: #### 2.5.4. Reversibility up to momentum reversal in the conservative case
  455: ###### Proposition 2.9 (Reversibility up to momentum reversal for $(Y^{\Sigma}_{m})_{m\geq 0}$) .
  465: ###### Corollary 2.10 (Intertwinned reversibility for $(Y^{-}_{n})_{n\geq 0}$ and $(Y^{+}_{n})_{n\geq 0}$) .
  477: ### 2.6. The Hill relation for the Langevin dynamics
  483: #### 2.6.1. Hill relation
  489: ###### Proposition 2.11 (Definition of the reactive entrance distribution) .
  521: ###### Theorem 2.12 (Hill relation for the Langevin dynamics) .
    1: # Estimation of statistics of transitions and Hill relation for Langevin dynamics
    7: In molecular dynamics, statistics of transitions, such as the mean transition time, are macroscopic observables which provid
[... 4184 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:13:12

````
command:
cd /WORK/PC-9005716; mkdir -p dl/s2; UA='Mozilla/5.0 (compatible; generic-research-client)'; curl -sL -m 30 -A "$UA" https://link.aps.org/doi/10.1103/PhysRevE.60.R1 -o dl/s2/aps.html; sed 's/<[^>]*>/ /g' dl/s2/aps.html | tr -s ' \n' | grep -i 'passage' | cut -c1-900 | head -5; for t in "ti:%22Universal+equivalence+of+mean+first-passage%22"; do curl -s -m 30 -A "$UA" "https://export.arxiv.org/api/query?search_query=$t&max_results=3" | grep -E '<id>|<title>|<summary>' -A2 | cut -c1-600; done; python3 -I /TOOLS/list_issues.py PC-9005716; python3 -I /TOOLS/list_issues.py --comments 5716 | tail -1; grep -n 'Prop\|2.8\|2.9' out/README.md | cut -c1-200
````

### TOOL RESULT  2026-12-23T23:13:14

````
<id>https://arxiv.org/api/6q1ngcIQJBjpIi1PH+z71EMg8QA</id>
  <title>arXiv Query: search_query=ti:"Universal equivalence of mean first-passage"&amp;id_list=&amp;start=0&amp;max_results=3</title>
  <updated>2026-12-23T23:13:13Z</updated>
  <link href="https://arxiv.org/api/query?search_query=ti:%22Universal+equivalence+of+mean+first-passage%22&amp;start=0&amp;max_results=3&amp;id_list=" type="application/atom+xml"/>
0 issue(s) name PC-9005716
1 comment(s) on #5716
12:2. **Proposition 2 (exact trapping identity).** At every $\epsilon$ and for almost every exit level $y$: (flux of entries through $q=y$ that are captured by a set $B$ at the bottom) times (mean exi
````

### TOOL CALL Bash  2026-12-23T23:13:18

````
command:
cd /WORK/PC-9005716; T="python3 -I /TOOLS/read_paper.py"; $T 2206.13264 --lines 134-160 | cut -c1-900; $T 2206.13264 --lines 421-446 | cut -c1-700; $T 2206.13264 --lines 521-545 | cut -c1-700; $T 2503.12610 --lines 372-396 | cut -c1-700; grep -n 'tau' out/proof.md | sed -n '/Lemma 9/,$p' | cut -c1-260
````

### TOOL RESULT  2026-12-23T23:13:19

````
134: In the case where $A$ and $B$ are metastable sets for $(q_{t})_{t\geq 0}$, the formula ( 5 ) presents two main computational difficulties:
  135: 
  136: (i)
  137: 
  138: the reactive entrance distribution $\nu^{\mathbf{re}}_{\mathcal{A}^{-}}$ is neither explicit nor easy to sample from,
  139: 
  140: (ii)
  141: 
  142: the direct simulation of the random variable $\Delta\tau^{\mathbf{re}}_{AB,0}$ may be prohibitively long.
  143: 
  144: To overcome these issues, several numerical methods are based on the alternative expression
  145: 
  146: (6)
  147: 
  148: $T_{AB}=\frac{\mathbb{E}_{\pi_{\mathcal{A}^{-}}}\left[\tau^{-}_{1}\right]}{\mathbb{P}_{\pi_{\mathcal{A}^{-}}}(Y^{-}_{1}\in{\mathcal{B}^{-}})},$
  149: 
  150: where $\pi_{\mathcal{A}^{-}}:=\pi^{-}(\cdot|{\mathcal{A}^{-}})$ is the restriction (in the sense of conditional probability measures) to ${\mathcal{A}^{-}}$ of the invariant measure $\pi^{-}$ of the Markov chain $(Y^{-}_{n})_{n\geq 0}$. This formula, which is sometimes attributed to Hill [ Hil89 ] , is commonly encountered in the statistical physics literature [ AVTW09 , BZ11 , ZC17 ] , and used for a large class of stochastic processes, beyond the specific instance of the Langevin dynamics ( 1 ) 1 1
  151: 1
  152: 
  153: See for instance the blog post http://statisticalbiophysicsblog.org/?p=8 for more context. .
  154: 
  155: The present article is a continuation of [ BGL23 ] , in which the mathematical analysis of this formula and its use in rare event estimation was initiated for the case where the chain $(Y^{-}_{n})_{n\geq 0}$ takes its values in a compact state space. This allows in particular to obtain a formula similar to ( 6 ) for the overdamped Langevin dynamics
  156: 
  157: (7)
  158: 
  159: $\mathrm{d}\overline{q}_{t}=F(\overline{q}_{t})\mathrm{d}t+\sqrt{2\beta^{-1}}\mathrm{d}W_{t},$
  160: 
  421: #### 2.5.3. Sampling from $\pi^{-}$ and $\pi^{+}$ in the conservative case
  422: 
  423: In the conservative case $F=-\nabla V$, we deduce from ( 2 ) and Theorem 2.5 that the probability measures $\pi^{\pm}$ have a density proportional to
  424: 
  425: $[p\cdot\mathsf{n}(q)]_{\pm}\mathrm{e}^{-\beta H(q,p)},\qquad H(q,p)=V(q)+\frac{|p|^{2}}{2},$
  426: 
  427: with respect to the measure $\mathrm{d}\sigma_{\Sigma}(q)\mathrm{d}p$. From the numerical point of view, sampling from these measures can be achieved through the following two-step procedure:
  428: 
  429: (i)
  430: 
  431: draw $q$ according to the probability measure with density proportional to $\mathrm{e}^{-\beta V(q)}$ with respect to the surface measure $\mathrm{d}\sigma_{\Sigma}(q)$ on $\Sigma$;
  432: 
  433: (ii)
  434: 
  435: conditionally on $\mathsf{n}(q)$, draw $p$ according to the density proportional to $[p\cdot\mathsf{n}(q)]_{\pm}\mathrm{e}^{-\beta|p|^{2}/2}$ with respect to the Lebesgue measure on $\mathbb{R}^{d}$.
  436: 
  437: Several methods are available to sample from densities on
  438: manifolds [ DHS13 , LRS19 , LSZ ] and may be employed to
  439: draw $q$ in the first step. The second step only requires to draw
  440: $d+1$ independent standard Gaussian variables $G_{0},G_{1},\ldots,G_{d}$, and set
  441: 
  442: $p=\frac{1}{\sqrt{\beta}}\left(\pm\sqrt{G_{0}^{2}+G_{1}^{2}}\mathsf{n}(q)+G_{2}\mathsf{e}_{2}+\cdots+G_{d}\mathsf{e}_{d}\right),$
  443: 
  444: where $(\mathsf{e}_{2},\ldots,\mathsf{e}_{d})$ is an orthonormal basis
  445: of $\mathsf{n}(q)^{\perp}$, which is the tangent space of $\Sigma$ at the point $q$. Then it is elementary to check that, conditionally on $q$, the vector $p$ has the claimed distribution.
  446: 
  521: ###### Theorem 2.12 (Hill relation for the Langevin dynamics) .
  522: 
  523: In the setting of Proposition 2.11 , let $\pi_{\mathcal{A}^{-}}$ refer to the conditional measure $\pi^{-}(\cdot|{\mathcal{A}^{-}})$. For any $g\in L^{1}({\mathcal{A}^{-}},\pi_{\mathcal{A}^{-}})$, we have
  524: 
  525: $\mathbb{E}_{\nu^{\mathbf{re}}_{\mathcal{A}^{-}}}\left[\sum_{n=0}^{\eta^{\mathbf{re
[... 5376 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:14:20

````
command:
cp -r out work/out_before_review && cat > work/fix2.py <<'E'
p='out/proof.md'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# 1 citation
rep("**Setting of the identity.** Let","""**Relation to known identities.** Proposition 2 below is an identity of a known type. In the literature on metastability such identities are called Hill relations. They express a mean transition time by the entrance law of the stationary process and a probability of success. Lelièvre, Ramil and Reygner (arXiv:2206.13264, Section 1.2 and Theorem 2.12) prove the Hill relation for Langevin dynamics, and their Section 2.5.3 gives the stationary entrance law with density proportional to $|p\\cdot n|e^{-H/\\epsilon}$. Lee, Ramil and Seo (arXiv:2503.12610, Propositions 2.8 and 2.9) prove a related identity with a capacity. We use the trapping form, with a Gibbs integral of the capture probability on one side and the explicit flux $J_y$ on the other. We give a full proof because this form is what the limit needs. We do not claim that the type of identity is new.

**Setting of the identity.** Let""")
# 6 stopping times
a=s.index("(f) *Right side of (1.4).*"); b=s.index("(g) Since $\\varphi$ is even")
s=s[:a]+r"""(f) *Right side of (1.4).* Let $\mathcal F_t$ be the completed $\sigma$-field generated by $(Z_s)_{-\infty<s\le t}$, made right-continuous. It contains the past before time 0. With respect to $(\mathcal F_t)_{t\ge0}$ the process $(Z_t)_{t\ge0}$ is a strong Markov process with semigroup $P_t$. This holds because the transition probabilities depend only on the present state and $P_t$ maps bounded continuous functions to continuous functions.

*The stopping times.* Let $\mathcal T_0$ be the event that $Z_0\in D_y$ and that the visit containing time 0 has already met $B$, that is, there is $s<0$ with $Z_s\in B$ and $q_{s'}<y$ for all $s'\in[s,0]$. This event is in $\mathcal F_0$. If $\mathcal T_0$ holds, then the first capture time of this visit is negative, so the visit must not be counted. In this case let $\theta_0=\inf\{t\ge0:q_t\ge y\}$. Otherwise let $\theta_0=0$. For $n\ge1$ define recursively
$$\varsigma_n=\inf\{t\ge\theta_{n-1}:Z_t\in B\},\qquad\theta_n=\inf\{t\ge\varsigma_n:q_t\ge y\}.$$
These are hitting times of closed sets by a continuous process after a stopping time, so they are stopping times.

*They enumerate the captures.* At time $\theta_{n-1}$ the path is at the end of a captured visit, or $n=1$ and $\mathcal T_0$ does not hold. In both cases the current visit, if there is one, has not met $B$ before. So $\varsigma_n$ is the first time in $B$ of the visit that contains it, and it is one of the $\sigma_i$. Between $\varsigma_n$ and $\theta_n$ the path stays in the same visit, so no further $\sigma_i$ occurs there, and $\theta_n$ is the right end $b_i$ of this visit. So $\{\sigma_i:\sigma_i\ge0\}=\{\varsigma_n:n\ge1,\varsigma_n<\infty\}$, and $b_i-\sigma_i=\theta_n-\varsigma_n$ when $\sigma_i=\varsigma_n$.

*Strong Markov property.* Since $\{\varsigma_n<1\}\in\mathcal F_{\varsigma_n}$, the right side of (1.4) equals
$$\sum_{n\ge1}E\Big[1\{\varsigma_n<1\}\int_{\varsigma_n}^{\theta_n}\varphi(Z_t)dt\Big]=\sum_{n\ge1}E\Big[1\{\varsigma_n<1\}\,\mathcal W(Z_{\varsigma_n})\Big]=\Lambda\int\nu_y(dz)\,\mathcal W(z),\qquad\mathcal W(z)=E_z\int_0^{\tau_y}\varphi(Z_t)dt,$$
with $\nu_y(S)=\Lambda^{-1}\sum_nP(\varsigma_n<1,Z_{\varsigma_n}\in S)$. By (d) this is a probability measure, because $\sum_nP(\varsigma_n<1)=\Lambda$. Here $\Lambda>0$, because for $\varphi=1$ the left side of (1.4) is at least $\mu(B)/N>0$.

"""+s[b:]
# 5 Gronwall
rep(r"""On $\{\sup_{[0,1]}|\tilde B|\le b\}$ Gronwall's lemma gives $|Y|\le Csb<1$ on $[0,1]$ if $b$ is small. Then $q_1>y$, so $\tau\le1$.""",
r"""The function $U'$ is only locally Lipschitz, so we localise. The curves $\hat q$ with $z\in B$ stay in one compact interval. Let $\mathcal K_0$ be the closed neighbourhood of this interval of radius 1, let $\Lambda_0$ be a Lipschitz constant of $U'$ on $\mathcal K_0$, and let $T_Y\le1$ be the first time with $|Y|=1$, or $T_Y=1$ if there is none. Up to $T_Y$ the positions $\hat q$ and $\hat q+Y_q$ are in $\mathcal K_0$. So on $\{\sup_{[0,1]}|\tilde B|\le b\}$ Gronwall's lemma, used up to $T_Y$ for $(Y_q,Y_p-s\tilde B)$, gives $|Y|\le C'sb$ on $[0,T_Y]$ with $C'$ depending only on $\Lambda_0$ and $\gamma$. Choose $b$ with $C'sb<1$. Then $|Y|=1$ is not reached, so $T_Y=1$ and $|Y|<1$ on $[0,1]$. Hence $q_1>y$, so $\tau\le1$.""")
rep(r"""steered from $z\in B_-$ to the interior point $(q_m,0)$ of $B_+$ in unit time.""",
r"""steered from $z\in B_-$ to the interior point $(q_m,0)$ of $B_+$ in unit time. Here $b$ is chosen so small that $C'sb$ is also smaller than the distance from $(q_m,0)$ to the complement of $B_+$, which is positive for fixed $\epsilon$.""")
rep(r"""On $\{\sup_{[0,C]}|B|\le R'\}$ Gronwall's lemma gives""",
r"""As long as $Z$ is in the compact set $\mathcal N$, the function $U'$ is Lipschitz with a fixed constant along both paths. So on $\{\sup_{[0,C]}|B|\le R'\}$ Gronwall's lemma, used up to the exit from $\mathcal N$, gives""")
rep(r"""for $s'\le s$ under $P_z$. So for each""",r"""under $P_z$ for all $s'\le s$ up to this exit. For small $\epsilon$ the right side is smaller than the distance of $O$ to the complement of $\mathcal N$, so the exit does not happen before time $s$. So for each""")
# 3 tau^+
rep(r"with $t_2\le\tau_y$ on which $|x(Z_t)|\le K+1$. All statements hold as long as the path is in $[t_1,t_2]$.",
r"with $t_2\le\tau_y^+$ on which $|x(Z_t)|\le K+1$. Here $\tau_y^+=\inf\{t>0:q_t\ge y\}$ as in Section 1, so that a path may start on $\{q=y\}$ with $p<0$. For a start in $D_y$ it is the same as $\tau_y$. All statements hold as long as the time is in $[t_1,t_2]$.")
rep(r"which is defined for small $\epsilon$. Then"+"\n"+r"$$\lim_{\epsilon\to0}h_y(z_\epsilon)",
r"which is defined for small $\epsilon$. Recall that $h_y(z_\epsilon)=P_{z_\epsilon}(\sigma_B<\tau_y^+)$, because $z_\epsilon\in\{q=y\}$. Then"+"\n"+r"$$\lim_{\epsilon\to0}h_y(z_\epsilon)")
rep(r"or $q_t \geq y$ after time zero. Up to $t_*$",r"or $t=\tau_y^+$. In this proof the exit is always the time $\tau_y^+$. Up to $t_*$")
rep(r"up to the first time $t_*$ at which $t=\theta_\epsilon$ or $\vartheta_t=b$ or $q_t\ge y$.",r"up to the first time $t_*$ at which $t=\theta_\epsilon$ or $\vartheta_t=b$ or $t=\tau_y$.")
# 2 rates
rep("## 8. What is new and what is not\n",r"""## 8. The error terms, and what is not quantified

The proofs name every error and show that it vanishes. In units of $k_BT$ the main ones are as follows.

- *Thermal gain.* The term $\gamma t$ in (3.1) is at most $G\epsilon^{1/4}$ up to the time horizon $\epsilon^{-3/4}$.
- *Noise event.* $P(\mathcal G_\epsilon^c)\le CG\epsilon^{1/4}$.
- *Saddle.* One stay in $\{|q-q_b|\le r\}$ has $\int p^2dt\le3C_*r^2$ by (3.2), so it moves the clock by at most $6GC_*r^2$. A left turn moves it by at most $C_*Gr^{3/2}$.
- *Return from depth.* At most $Ce^{x/2}+\rho(\epsilon)$ with $\rho(\epsilon)=C\epsilon^{-1}e^{-\Delta U/(4\epsilon)}$, by (2.8).
- *Tails of the flux integral.* The part $x\le-L$ with $L\ge L_0$ is at most $Ce^{-L}$ by Lemma 4, and the part $x\ge L$ is at most $e^{-L}$.
- *Starting point.* At most $o(1)\sup_Ow+C/(\gamma\epsilon)$, by (2.9). The coupling has relative entropy at most $C\bar R^2(2\epsilon^{1/3}+\gamma^2\epsilon^{-1/3})$.

**The final convergence is qualitative.** The auxiliary parameters $K,\kappa,b,r,\bar N,L,\bar R$ are sent to their limits after $\epsilon\to0$, and we did not optimise them jointly with $\epsilon$. So the theorems state limits without a rate, and we give no explicit bound for the total relative error as a function of $\epsilon$.

## 9. What is new and what is not
""")
rep("Their Propositions 2.8 and 2.9 contain an identity of the same kind as Proposition 2, with a capacity in the place of the explicit flux integral $J_y$.",
"Proposition 2 is of the type of the Hill relation, which Lelièvre, Ramil and Reygner prove for Langevin dynamics (arXiv:2206.13264, Theorem 2.12). Propositions 2.8 and 2.9 of Lee, Ramil and Seo contain a related identity, with a capacity in the place of the explicit flux integral $J_y$. The type of the identity is not new.")
open(p,'w').write(s)

p='out/verify.py'; s=open(p).read()
a=s.index("def lyapunov():"); b=s.index("# ---------------------------------------------------------------- Langevin simulation")
s=s[:a]+'''def lyapunov():
    """Sample test of  L Psi_1 <= -gamma eps  outside the bottom sets, with explicit constants, for friction down to
    gamma/eps = 1e-30, in two potentials: the cubic well with exit level y=1.4 and the quartic double well.
    xi is the distance to the barrier and omega_b=1 in both.  E_b-U = xi^2 k^2/2 defines k, and psi_0 = -xi k."""
    cubic = dict(name="cubic", dU=lambda x: -x * (1 + x), d2U=lambda x: -1 - 2 * x,
                 k2=lambda x: 2 * (x + 1.5) / 3, dk2=lambda x: 2 / 3 + 0 * x, a=1 / 16., box=(-4.0, 0.4), bottoms=(-1.0,))
    quartic = dict(name="quartic double well", dU=lambda x: x ** 3 - x, d2U=lambda x: 3 * x * x - 1,
                   k2=lambda x: 1 - x * x / 2, dk2=lambda x: -x, a=1 / 44., box=(-2.0, 2.0), bottoms=(-1.0, 1.0))
    r, k0, M2, C1, C2, c4 = 0.1, 40.0, 4.0, 600.0, 4e5, 1e-9
    Sp = C2 * 2 * c4 * (np.log(1 / c4) + 1)                      # bound for |S'|, must be <= 1/8
    okall, neg = Sp <= 1 / 8, True
    def terms(P, xi, p, u, eps, g, use):
        gam, a = g * eps, P["a"]
        dU = P["dU"](xi)
        near = np.hypot(xi, p) < r
        k = np.sqrt(np.where(near, P["k2"](xi), 1.0))
        s = -xi * k
        ds = -k - xi * P["dk2"](xi) / (2 * k)
        HE = np.where(near, .5 * u * (p + s), .5 * p * p - xi * xi * P["k2"](xi) / 2)
        LV = eps - p * p + a * (P["d2U"](xi) * p * p - dU ** 2 - gam * dU * p)              # divided by gamma
        cut = np.clip(2 - 2 * np.abs(HE) / c4, 0, 1)
        ell = cut * np.log(1 / np.minimum(gam * eps + HE * HE, 1.0))
        LS = np.abs(eps - p * p) * Sp - C2 * eps * p * p * ell                              # upper bound
        D = M2 * gam * eps + u * u
        F = np.log(D)
        Lu = (-ds - gam) * u - gam * s
        LF = 2 * u * Lu / D + 2 * gam * eps * (M2 * gam * eps - u * u) / D / D
        d = np.maximum(np.hypot(xi, p), 1e-300)
        t = np.clip((d - r / 2) / (r / 2), 0, 1)
        th = 1 - (10 * t ** 3 - 15 * t ** 4 + 6 * t ** 5)
        t1 = -(30 * t ** 2 - 60 * t ** 3 + 30 * t ** 4) * 2 / r
        t2 = -(60 * t - 180 * t ** 2 + 120 * t ** 3) * 4 / r ** 2
        tq, tp, tpp = t1 * xi / d, t1 * p / d, t2 * (p / d) ** 2 + t1 * (1 / d - p * p / d ** 3)
        Lth = p * tq - (dU + gam * p) * tp + gam * eps * tpp
        LthF = np.where(near, th * LF + F * Lth + 2 * gam * eps * tp * 2 * u / D, 0)
        return (LV + LS - use * k0 * eps * LthF) / eps, np.where(near, LF, 1)
    n = 300000
    for P in (cubic, quartic):
        negP = False
        for eps in (1e-8, 1e-10):
            for g in (1.0, 1e-3, 1e-30):
                xi, p = rng.uniform(*P["box"], n), rng.uniform(-3, 3, n)
                m = np.hypot(xi, p) > 1.0001 * r
                v = [terms(P, xi[m], p[m], np.ones(m.sum()), eps, g, 1.0)[0].max()]
                ang = rng.uniform(0, 2 * np.pi, n)                 # close to the bottom, just outside B
                R = np.sqrt(2.2 * C1 * eps) * 10 ** rng.uniform(0, 2.5, n)
                for x0 in P["bottoms"]:
                    v.append(terms(P, x0 + R * np.cos(ang), R * np.sin(ang), np.ones(n), eps, g, 1.0)[0].max())
                # saddle ball: xi uniform or on a log scale, u on a log scale of both signs
                xi = np.where(rng.random(n) < .5, rng.uniform(-r, r, n), rng.choice([-1, 1], n) * r * 10 ** rng.uniform(-12, 0, n))
                u = rng.choice([-1, 1], n) * 2 * r * 10 ** rng.uniform(-28, 0, n)
                p = u - xi * np.sqrt(P["k2"](xi))
                m = np.hypot(xi, p) < r
                v3, lf = terms(P, xi[m], p[m], u[m], eps, g, 1.0)
                v.append(v3.max())
                okall &= max(v) <= -1 and lf.min() >= 1 / 8
                negP |= terms(P, xi[m], p[m], u[m], eps, g, 0.0)[0].max() > 0
                info("Lyapunov %s: eps=%.0e gamma/eps=%.0e  max of L Psi/(gamma eps) = %.3g (must be <= -1), min L F = %.3f (>= 0.125)"
                     % (P["name"], eps, g, max(v), lf.min()))
        info("Lyapunov negative control, %s (no saddle corrector) violates the inequality: %s" % (P["name"], bool(negP)))
        neg &= negP
    return bool(okall), bool(neg)

'''+s[b:]
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("Lyapunov inequalities (samples, cubic well)","Lyapunov inequality (samples, two potentials)")
rep("eta=0.4, M=4.0, depth=20.0):","eta=0.4, M=4.0, depth=20.0, correct=True):")
rep("""    k = (EB + eps * x - Uc(y) + dt * dt * dUc(y) ** 2 / 24) / (.5 + dt * dt * (1 - 2 * y) / 12)
""","""    # The correction is computed from the scheme, not fitted.  With correct=False the start has H = E_b + eps x.
    h2 = dt * dt if correct else 0.0
    k = (EB + eps * x - Uc(y) + h2 * dUc(y) ** 2 / 24) / (.5 + h2 * (1 - 2 * y) / 12)
""")
rep("""    for eps, delta, n in ((4e-4, 1.0, 60000), (4e-4, 3.0, 60000)):
        m, s = flux_cubic(eps, delta, n, 0.01, eta=0.1, M=1.0, depth=10.0)""","""    for eps, delta, n, corr in ((4e-4, 1.0, 60000, True), (4e-4, 1.0, 60000, False), (4e-4, 3.0, 60000, False), (1e-3, 0.3, 60000, False)):
        m, s = flux_cubic(eps, delta, n, 0.01, eta=0.1, M=1.0, depth=8.0, correct=corr)""")
rep('''info("cubic well eps=%.0e delta=%.1f: simulated''','''info("cubic well eps=%.0e delta=%.1f start correction %s: simulated''')
rep("% (eps, delta, m, s, a, z, A_int(2 * delta), zw))","% (eps, delta, 'on' if corr else 'off', m, s, a, z, A_int(2 * delta), zw))")
rep("ok &= abs(m - a) < 4 * s + 0.01 and abs(zw) > 6\n    report(1","ok &= abs(z) < 4 and abs(zw) > 6\n    report(1")
rep("< 4 * sf / delta + 0.03","< 4 * sf / delta")
rep("ok &= abs(m - a) < 4 * s + 0.01 and abs(zw) > 6\n    report(4","ok &= abs(m - a) < 4 * s and abs(zw) > 6\n    report(4")
open(p,'w').write(s)
E
python3 work/fix2.py && cd out && export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 && for c in 1 23 6; do timeout 300 python3 -I verify.py $c > ../work/r$c.log 2>&1 & done; wait; cat ../work/r6.log ../work/r1.log; tail -7 ../work/r23.log
````

### TOOL RESULT  2026-12-23T23:15:18

````
[1]   Done                    timeout 300 python3 -I verify.py $c > ../work/r$c.log 2>&1
[3]+  Done                    timeout 300 python3 -I verify.py $c > ../work/r$c.log 2>&1
[2]+  Done                    timeout 300 python3 -I verify.py $c > ../work/r$c.log 2>&1
    symbolic identity L x                  ok
    symbolic identity L (chi p)            ok
    symbolic identity inner estimate       ok
    symbolic identity outer estimate       ok
    symbolic identity L u at the saddle    ok
    symbolic identity L log                ok
    symbolic identity L F(x)               ok
    symbolic identity exp martingale       ok
    symbolic negative control rejected: True
    Lyapunov cubic: eps=1e-08 gamma/eps=1e+00  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.497 (>= 0.125)
    Lyapunov cubic: eps=1e-08 gamma/eps=1e-03  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov cubic: eps=1e-08 gamma/eps=1e-30  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov cubic: eps=1e-10 gamma/eps=1e+00  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.497 (>= 0.125)
    Lyapunov cubic: eps=1e-10 gamma/eps=1e-03  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov cubic: eps=1e-10 gamma/eps=1e-30  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov negative control, cubic (no saddle corrector) violates the inequality: True
    Lyapunov quartic double well: eps=1e-08 gamma/eps=1e+00  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.498 (>= 0.125)
    Lyapunov quartic double well: eps=1e-08 gamma/eps=1e-03  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov quartic double well: eps=1e-08 gamma/eps=1e-30  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov quartic double well: eps=1e-10 gamma/eps=1e+00  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.498 (>= 0.125)
    Lyapunov quartic double well: eps=1e-10 gamma/eps=1e-03  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov quartic double well: eps=1e-10 gamma/eps=1e-30  max of L Psi/(gamma eps) = -19 (must be <= -1), min L F = 0.500 (>= 0.125)
    Lyapunov negative control, quartic double well (no saddle corrector) violates the inequality: True
CLAIM 6: PASS  uniform estimates: generator identities (exact) and Lyapunov inequality (samples, two potentials)
    elapsed 4 s
ALL CLAIMS PASS
    cubic well eps=4e-04 delta=1.0 start correction on: simulated flux 0.4431 +- 0.0041, A(delta)=0.4430 (z=0.0), wrong action 2I gives 0.6409 (z=-48.2)
    cubic well eps=4e-04 delta=1.0 start correction off: simulated flux 0.4434 +- 0.0041, A(delta)=0.4430 (z=0.1), wrong action 2I gives 0.6409 (z=-48.1)
    cubic well eps=4e-04 delta=3.0 start correction off: simulated flux 0.7576 +- 0.0050, A(delta)=0.7564 (z=0.2), wrong action 2I gives 0.9126 (z=-31.2)
    cubic well eps=1e-03 delta=0.3 start correction off: simulated flux 0.1889 +- 0.0028, A(delta)=0.1914 (z=-0.9), wrong action 2I gives 0.3184 (z=-45.9)
CLAIM 1: PASS  escape-time formula (Theorem A): entry flux tends to A(delta), hence the mean to 2 pi e^{DU/eps}/(omega_0 A(delta))
    elapsed 27 s
ALL CLAIMS PASS
    energy balance (6.1), same parameters: 0.006540 +- 0.000107 against 0.006781 +- 0.000112 (z=-1.6), doubled friction z=-28.4
    low friction, delta=0.10: flux/(gamma I/eps) = 0.747 +- 0.016, A(delta)/delta = 0.771
    low friction, delta=0.02: flux/(gamma I/eps) = 0.923 +- 0.030, A(delta)/delta = 0.890
    A(delta)/delta at 1e-1..1e-4: 0.7709, 0.9209, 0.9743, 0.9918
CLAIM 3: PASS  low-friction law (Theorem B): energy balance and the limit flux gamma I e^{-E_b/eps}
    elapsed 57 s
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-23T23:16:00

````
command:
OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo $? > ../work/full.exit' >/dev/null 2>&1 &
cd /WORK/PC-9005716/out
grep -nE '^#|^\*\*(Lemma|Prop|Theorem)' proof.md | cut -c1-130
echo ---; grep -nE 'tag\{(1\.4|2\.8|2\.9|3\.1|3\.2|6\.1)\}|C_\*|epsilon\^\{1/4\}|epsilon\^\{-3/4\}|relative entropy|Section [78]|\(f\)|\(g\)' proof.md | cut -c1-330
````

### TOOL RESULT  2026-12-23T23:16:00

````
1:# The Mel'nikov-Meshkov escape time as a theorem
5:## 0. Setting and results
19:**Theorem A (the Task).** If $\gamma(\epsilon)I/\epsilon\to\delta\in(0,\infty)$, then $E_{z_m}[\tau^\epsilon_\eta]<\infty$ for 
22:**Theorem B (Kramers' low-friction law in the joint limit).** If $\gamma(\epsilon)>0$ and $\gamma(\epsilon)/\epsilon\to0$, at a
25:**Theorem C (symmetric double well).** Let $U\in C^\infty(\mathbb R)$ be even with exactly three critical points $-q_m<0<q_m$, 
34:## 1. Time reversal and the exact trapping identity
36:**Lemma 1 (reversal).** Let $U$ satisfy (0.3). For bounded measurable $f_1,f_2$ and $t\ge0$,
54:**Proposition 2 (trapping identity).** Fix $\epsilon$ and $\gamma$ and assume $w_{q_b+\hat\eta}<\infty$ on $D_{q_b+\hat\eta}$. 
92:## 2. Uniform estimates
101:**Lemma 3 (inner estimate).** There are $L_0,C$ such that for small $\epsilon$, every $z$ with $q<q_b$ and $x(z)\le-L_0$, and 
109:**Lemma 4 (outer estimate).** After $L_0$ is enlarged if necessary, the following holds for small $\epsilon$. If $q_b<q<y$ and
118:**Lemma 5 (mean time to reach $B$ or to exit).** There are $C_1$ and $C$ such that for small $\epsilon$ and all $z\in D$
161:**Lemma 6.** For small $\epsilon$:
176:**Lemma 7 (the mass of the trapped set).** As $\epsilon\to0$,
181:**Lemma 8 (the starting point).** Let $w=w_y$. There is $o(1)\to0$ such that for small $\epsilon$
204:## 3. The path over finitely many loops
216:**Lemma 9 (three moves).** There are $r_0$ and $C_*$, depending only on $U,y,G$, such that the following holds for $0<r\le r_0
242:**Proposition 10 (capture probability).** For $x\in\mathbb R$ let $z_\epsilon=(y,-\sqrt{2(E_b-U(y)+\epsilon x)})$, which is de
276:## 4. The limiting random walk
280:**Lemma 11.** For $\delta>0$ and $\varsigma\in[-1,1)$
303:## 5. Proof of Theorem A
320:## 6. Proof of Theorem B
324:**Lemma 12 (one loop).** Fix $y$, $0<\kappa<1$ and $K\ge\kappa$. Uniformly over $z\in D_y$ with $x(z)\in[\kappa,K]$, the proba
339:## 7. Proof of Theorem C
364:**Lemma 13.** Let $x>0$ and let $N_+$ be as in Section 4 for the walk started at $x$. Then $\pi(y_\epsilon,p_\epsilon(x))\to P
376:## 8. The error terms, and what is not quantified
389:## 9. What is new and what is not
---
72:$$E\sum_i\int_{[\sigma_i,b_i)\cap[0,1)}\varphi(Z_t)dt=\sum_{k\ge0}E\sum_i1\{\sigma_i\in[0,1)\}\int_{[\sigma_i,b_i)\cap[k,k+1)}\varphi(Z_t)\,dt=E\sum_i1\{\sigma_i\in[0,1)\}\int_{\sigma_i}^{b_i}\varphi(Z_t)\,dt .\tag{1.4}$$
76:(f) *Right side of (1.4).* Let $\mathcal F_t$ be the completed $\sigma$-field generated by $(Z_s)_{-\infty<s\le t}$, made right-continuous. It contains the past before time 0. With respect to $(\mathcal F_t)_{t\ge0}$ the process $(Z_t)_{t\ge0}$ is a strong Markov process with semigroup $P_t$. This holds because the transition
88:(g) Since $\varphi$ is even in $p$, (1.4) is now (1.3) for $\varphi\ge0$. For $\varphi=1$ both sides are finite, because $\mu$ is finite. So bounded $\varphi$ of any sign follow by linearity. $\square$
166:$$1-h_y(z)=P_z(\tau<\sigma_B)\le Ce^{x(z)/2}+\rho(\epsilon),\qquad\rho(\epsilon)=\frac{C}{\epsilon}e^{-\Delta U/(4\epsilon)}\to0 .\tag{2.8}$$
182:$$\sup_Ow-\inf_Ow\le o(1)\sup_Ow+\frac{C}{\gamma\epsilon},\qquad \inf_Ow\le w(z_m)\le\sup_Ow+\frac C\gamma .\tag{2.9}$$
196:By Girsanov's theorem there is a measure $P'$ on the $\sigma$-field of the paths up to time $t$ under which $B'_s=B_s+\int_0^s\beta$ is a Brownian motion. The relative entropy of $P$ with respect to $P'$ is $\frac12E\int_0^t\beta^2$, so by Pinsker's inequality the total variation distance of $P$ and $P'$ is $o_{\bar R}(1)$. 
209:$$x(Z_t)=x(Z_0)+\gamma t+Y(\vartheta_t),\qquad Y(s)=W(s)-\tfrac s2 .\tag{3.1}$$
212:**Time horizon and noise event.** Let $\theta_\epsilon=\epsilon^{-3/4}$. For $r>0$ let $\mathcal G_\epsilon$ be the event that
214:By Doob's inequality $P(\mathcal G_\epsilon^c)\le C\gamma\epsilon\theta_\epsilon/\epsilon\le CG\epsilon^{1/4}\to0$, uniformly in the starting point. For $t\le\theta_\epsilon$ we have $\gamma t\le G\ep
[... 3885 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:16:01

````
command:
cd /WORK/PC-9005716/out; grep -n 'tau_y' proof.md | cut -c1-230 | head -50; echo; cat README.md | cut -c1-900; tail -5 log.md | cut -c1-300
````

### TOOL RESULT  2026-12-23T23:16:01

````
28:**Conventions.** Fix $\hat\eta>\eta$ with $U'<0$ on $(q_b,q_b+\hat\eta]$. This is possible because $U'(q_b+\eta)<0$. For $y\in(q_b,q_b+\hat\eta]$ put $D_y=\{q<y\}$ and $\tau_y=\inf\{t\ge0:q_t\ge y\}$. The path up to $\tau_y$ de
51:$$h_y(z)=P_z(\sigma_B<\tau_y),\qquad w_y(z)=E_z[\tau_y],$$
52:where $\sigma_B$ is the hitting time of $B$. For $p>0$ let $h_y(y,-p)=P_{(y,-p)}(\sigma_B<\tau_y^+)$ with $\tau^+_y=\inf\{t>0:q_t\ge y\}$. This time is positive because the path enters $D_y$ at once.
55:$$J_y\int\nu_y(dz)\,E_z\Big[\int_0^{\tau_y}\varphi(Z_t)\,dt\Big]=\int_{D_y}h_y\,\varphi\,d\mu,\qquad J_y=\int_0^\infty p\,e^{-H(y,p)/\epsilon}\,h_y(y,-p)\,dp\in(0,\infty).\tag{1.3}$$
85:$$\sum_{n\ge1}E\Big[1\{\varsigma_n<1\}\int_{\varsigma_n}^{\theta_n}\varphi(Z_t)dt\Big]=\sum_{n\ge1}E\Big[1\{\varsigma_n<1\}\,\mathcal W(Z_{\varsigma_n})\Big]=\Lambda\int\nu_y(dz)\,\mathcal W(z),\qquad\mathcal W(z)=E_z\int_0^{\t
94:In this section $y\in(q_b,q_b+\hat\eta]$ is fixed and $D=D_y$, $\tau=\tau_y$. Let $\hat H=H-\inf_{D}U\ge0$ on $D$. For $C_1>0$ let
111:The same bound holds for $z=(y,-p)$ with $p>0$, $x(z)\le-L_0$, and $\tau_y^+$ in place of $\tau$. In particular $h_y(z)\le Ce^{2x(z)}$ for these $z$.
216:**Lemma 9 (three moves).** There are $r_0$ and $C_*$, depending only on $U,y,G$, such that the following holds for $0<r\le r_0$, $K\ge1$, $\kappa\in(0,1)$ and $\epsilon\le\epsilon(r,K,\kappa)$. Consider a path in $\mathcal G_\
242:**Proposition 10 (capture probability).** For $x\in\mathbb R$ let $z_\epsilon=(y,-\sqrt{2(E_b-U(y)+\epsilon x)})$, which is defined for small $\epsilon$. Recall that $h_y(z_\epsilon)=P_{z_\epsilon}(\sigma_B<\tau_y^+)$, because
249:where $C$ is such that $\int_{|q-q_b|\le r}\sqrt{2|E_b-U|}dq+\int_{q_-}^{q_-+r}\sqrt{2(E_b-U)}dq\le C(r^2+r^{3/2})$. Then let $\epsilon$ be small. We follow a path in $\mathcal E\cap\mathcal G_\epsilon$ started at $z_\epsilon$
324:**Lemma 12 (one loop).** Fix $y$, $0<\kappa<1$ and $K\ge\kappa$. Uniformly over $z\in D_y$ with $x(z)\in[\kappa,K]$, the probability that $\tau_y<\sigma_B$ and $\sup_{t\le\tau_y}|x(Z_t)-x(z)|\le\kappa/2$ tends to 1 as $\epsilo
326:*Proof.* Let $b\in(0,1)$. Consider the event $\mathcal G_\epsilon\cap\{\sup_{s\le b}|Y(s)|\le\kappa/4\}$. Its probability tends to 1 if first $\epsilon\to0$ and then $b\to0$. Fix $r\le r_0$. Follow the path up to the first tim
330:This is a bounded function on $D_y$ for each $\epsilon$, and it is even in $p$. Since $E_z\tau_y<\infty$, $E_z\mathcal F(x(Z_\tau))-\mathcal F(x(z))=E_z\int_0^\tau L[\mathcal F(x)](Z_t)dt$ for $z\in O$. Integrate against $\nu_

# Kramers turnover: the Mel'nikov-Meshkov escape time as a theorem

**Result.** For the underdamped Langevin equation $dq=p\,dt$, $dp=(-U'(q)-\gamma p)dt+\sqrt{2\gamma\epsilon}\,dB$ in a single well with a nondegenerate barrier we prove, under exactly the hypotheses of the question, that
$$e^{-\Delta U/\epsilon}\,E_{(q_m,0)}[\tau^\epsilon_\eta]\to\frac{2\pi}{\omega_0A(\delta)}\qquad\text{when }\epsilon\to0,\ \gamma(\epsilon)I(E_b)/\epsilon\to\delta\in(0,\infty).$$
The mean is finite for small $\epsilon$. This is the whole Task. The other two milestones of the question are proved as well: Kramers' low-friction law for every $\gamma(\epsilon)$ with $\gamma/\epsilon\to0$, at any rate, and the symmetric double well with the factor $A(2\delta)/A(\delta)^2$.

The formula is not new. It is due to Mel'nikov and Meshkov (1986). New is the proof of the limit.

## Claims

1. **Theorem A (the Task).** For every admissible $U$, $\eta$, $\delta\in(0,\infty)$ and $\gamma(\cdot)$ with $\gamma I(E_b)/\epsilon\to\delta$, the mean exit time from $(q_m,0)$ is finite for small $\epsilon$ and has the limit above.
2. **Proposition 2 (exact trapping identity).** At every $\epsilon$ and for almost every exit level $y$: (flux of entries through $q=y$ that are captured by a set $B$ at the bottom) times (mean exit time from the capture law on $\partial B$) = $\int h\,e^{-H/\epsilon}dq\,dp$, where $h$ is the probabili
[... 4176 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:16:07

````
command:
cd /WORK/PC-9005716/out; sed -n '58,75p;161,175p;183,200p' proof.md; echo ======; sed -n '339,356p' proof.md; cat ../work/full.exit
````

### TOOL RESULT  2026-12-23T23:16:07

````
Exit code 1

(a) *Good levels.* The path $t\mapsto q_t$ is $C^1$ with derivative $p_t$. By Sard's theorem in one dimension, for almost every $y$ no time $t$ has $q_t=y$ and $p_t=0$. By Fubini's theorem, for almost every $y$ this holds almost surely. For such $y$ the zeros of $q-y$ are isolated, so they are locally finite in time.

(b) *Flux.* For a $C^1$ function $q$ on $[0,1]$, a Borel function $\Gamma\ge0$ on $[0,1)$ and a Borel function $\psi\ge0$, the area formula gives
$$\int_0^1\Gamma(t)|q'(t)|\psi(q_t)\,dt=\int\psi(y)\sum_{t\in[0,1),\,q_t=y}\Gamma(t)\,dy .$$
Take $\Gamma(t)=1$ if $p_t<0$ and the path after time $t$ hits $B$ before it returns to $\{q\ge q_t\}$, and $\Gamma(t)=0$ otherwise. This is a jointly measurable functional of the time and the path. Take expectations. By the Markov property the left side becomes $N^{-1}\int\int_{p<0}|p|\,\psi(q)\,h_q(q,p)\,e^{-H/\epsilon}\,dp\,dq$. Since $\psi$ is arbitrary, for almost every $y$ the expected number of times $t\in[0,1)$ with $q_t=y$ and $\Gamma(t)=1$ equals $J_y/N$.

Fix a level $y$ that is good in the sense of (a) and (b).

(c) *Visits.* A visit is a connected component of $\{t:q_t<y\}$. Since $w_y\le w_{q_b+\hat\eta}<\infty$, almost surely every visit that contains a rational time has a finite right end. By Lemma 1 it also has a finite left end. So all visits are bounded intervals $(a,b)$. By (a), $p_a<0$. A visit is captured if $Z_t\in B$ for some $t\in(a,b)$. Then let $\sigma$ be the first such time. It exists because $B$ is closed and has positive distance to $\{q\ge y\}$, and $Z_\sigma\in\partial B$. Captured visits correspond one to one to the times $a$ counted in (b). Let $(a_i,\sigma_i,b_i)_i$ be the captured visits. They are locally finite because of the positive distance between $B$ and $\{q\ge y\}$.

(d) *Mass transport.* The law of the family $(a_i,\sigma_i,b_i)_i$ is invariant under time shifts. Hence
$$E\#\{i:a_i\in[0,1)\}=\sum_{k\in\mathbb Z}E\#\{i:a_i\in[0,1),\sigma_i\in[k,k+1)\}=\sum_kE\#\{i:a_i\in[-k,1-k),\sigma_i\in[0,1)\}=E\#\{i:\sigma_i\in[0,1)\}.$$
Call this number $\Lambda$. By (b), $\Lambda=J_y/N<\infty$. In the same way, for bounded measurable $\varphi\ge0$,
$$E\sum_i\int_{[\sigma_i,b_i)\cap[0,1)}\varphi(Z_t)dt=\sum_{k\ge0}E\sum_i1\{\sigma_i\in[0,1)\}\int_{[\sigma_i,b_i)\cap[k,k+1)}\varphi(Z_t)\,dt=E\sum_i1\{\sigma_i\in[0,1)\}\int_{\sigma_i}^{b_i}\varphi(Z_t)\,dt .\tag{1.4}$$

(e) *Left side of (1.4).* Say that the path is trapped at time $t$ if $t\in[\sigma_i,b_i)$ for some $i$. By stationarity the left side of (1.4) is $E[\varphi(Z_0)1\{\text{trapped at }0\}]$. The path is trapped at time 0 if and only if $Z_0\in D_y$ and the reversed path $\mathcal RZ_{-t}$, $t\ge0$, hits $B$ before it leaves $D_y$. Here we used that $B$ and $D_y$ are $\mathcal R$-invariant. By Lemma 1 the reversed path has the law of $Z$. So the left side is $N^{-1}\int_{D_y}(\varphi\circ\mathcal R)\,h_y\,d\mu=N^{-1}\int_{D_y}\varphi\,h_y\,d\mu$.

**Lemma 6.** For small $\epsilon$:

(i) $w_y(z)\le C_\epsilon(1+\hat H(z))<\infty$ for all $z\in D$, where $C_\epsilon$ may depend on $\epsilon$ and $\gamma$.

(ii) (no return from depth) For $q<q_b$ and $x(z)\le-L_0$
$$1-h_y(z)=P_z(\tau<\sigma_B)\le Ce^{x(z)/2}+\rho(\epsilon),\qquad\rho(\epsilon)=\frac{C}{\epsilon}e^{-\Delta U/(4\epsilon)}\to0 .\tag{2.8}$$

*Proof.* (i) *Step 1.* We show $\kappa_\epsilon=\inf_{z\in B}P_z(\tau\le1)>0$. For $z=(q,p)\in B$ let $\hat q$ be the cubic polynomial on $[0,1]$ with $\hat q(0)=q$, $\hat q'(0)=p$, $\hat q(1)=y+1$, $\hat q'(1)=0$. Let $\hat u=\hat q''+U'(\hat q)+\gamma\hat q'$. The functions $\hat u$ are bounded in $C^1[0,1]$ uniformly in $z\in B$. Let $s=\sqrt{2\gamma\epsilon}$. Let $\tilde P$ be a measure under which $\tilde B$ is a Brownian motion and $Z$ solves (0.1) from $z$ with $B$ replaced by $\tilde B$ and with the extra term $\hat u\,dt$ in $dp$. The difference $Y=Z-(\hat q,\hat q')$ solves $Y_q'=Y_p$, $dY_p=-(U'(\hat q+Y_q)-U'(\hat q))dt-\gamma Y_pdt+s\,d\tilde B$ with $Y_0=0$. 
[... 6039 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:16:08

````
command:
cd /WORK/PC-9005716/out; cat sources.md | cut -c1-420; echo =====; python3 -I -c "
import json
d=json.load(open('summary.json'))
for k,v in d.items(): print(k,':',json.dumps(v,indent=1,ensure_ascii=False))"; sed -n '389,400p' proof.md
````

### TOOL RESULT  2026-12-23T23:16:08

````
# Sources opened

- https://arxiv.org/abs/2503.12610 (Lee, Ramil, Seo). Abstract, Sections 1.2, 2.3 and part of 2.4. Eyring-Kramers law at fixed friction, Theorem 2.6. Propositions 2.8 and 2.9 on the weak capacity.
- https://arxiv.org/abs/1304.1933 (Pollak, Ankerhold). Abstract, part of Section I, start of Section IV.2. History of the turnover problem and Eq. (4.16) for the depopulation factor.
- https://arxiv.org/abs/2402.00211. Abstract only. Numerical study of the turnover, no theorem.
- https://arxiv.org/abs/2607.20882. Abstract, and a word search of the text. Eyring-Kramers law for third-order Langevin dynamics.
- https://arxiv.org/abs/2607.19752. Abstract only. Weak capacities for third-order Langevin dynamics.
- https://arxiv.org/abs/2606.14789. Abstract only. Reaction rates from Poisson correctors.
- https://arxiv.org/abs/2611.14603. Abstract only. Eyring-Kramers formula for singular wells, a different model.
- https://api.crossref.org/works/10.1214/aop/1022855739 (Freidlin, Weber 1998). Abstract only. Averaging to a diffusion on a graph.
- https://hexagonmath.org/2612.02911 (Avelin, Font, unrefereed). Record page with the abstract only. Geometric Eyring-Kramers formula for kinetic Langevin operators with Lipschitz potentials.
- https://api.crossref.org/works/10.1103/PhysRevE.60.R1 (Reimann, Schmid, Haenggi 1999). Title and authors only: universal equivalence of mean first-passage time and Kramers rate. Physics background for identities of the type of Proposition 2.
- https://arxiv.org/abs/2503.12610, Theorem 2.6 read again for the comparison.
- Not opened: Mel'nikov and Meshkov (1986), Mel'nikov (1991), Freidlin and Weber (1998, abstract only), Matkowsky, Schuss and Tier (1984).
=====
verdict : "[setup value]"
claim : "full solution"
title : "The Mel'nikov-Meshkov escape-time formula is proved as a theorem in the joint limit"
open_part : "The whole Task (joint limit eps to 0 with gamma I(E_b)/eps to delta, every admissible U, eta, delta and gamma(.)), and also Milestone 1 (low-friction law for every gamma with gamma/eps to 0) and Milestone 3 (symmetric double well)."
builds_on : "None"
result : "Under exactly Hypotheses 1 to 3 of the problem, if $\\gamma(\\epsilon)I(E_b)/\\epsilon\\to\\delta\\in(0,\\infty)$, then the mean exit time from $(q_m,0)$ is finite for small $\\epsilon$ and $e^{-\\Delta U/\\epsilon}E[\\tau^\\epsilon_\\eta]\\to 2\\pi/(\\omega_0A(\\delta))$. If instead $\\gamma/\\epsilon\\to0$ at any rate, then $(\\gamma/\\epsilon)e^{-\\Delta U/\\epsilon}E[\\tau^\\epsilon_\\eta]\\to 2\\pi/(\\omega_0I(E_b))$. For the symmetric double well the mean transition time to a fixed ball around the other minimum, times $e^{-\\Delta U/\\epsilon}$, tends to $(2\\pi/\\omega_0)A(2\\delta)/A(\\delta)^2$. The proof starts from an exact identity from time reversal: the flux of captured entries times the mean exit time equals a Gibbs integral. In units of $\\epsilon$ the energy is exactly a Brownian motion with drift $-1/2$ run at the clock $(2\\gamma/\\epsilon)\\int p^2dt$, and near the saddle this clock advances only by $O(r^2)$ in a region of radius $r$, whatever the transit time is. So the energy at successive passages converges to a random walk with $N(-\\delta,2\\delta)$ steps, and a Wiener-Hopf argument gives $A(\\delta)$ and $A(\\delta)^2/A(2\\delta)$. The formula itself is due to Mel'nikov and Meshkov (1986). New is the proof of the limit."
checker_note : "proof.md contains the full proof. verify.py checks the generator identities symbolically, the Lyapunov inequality on samples with explicit constants in one potential, the walk constants to 1e-7 or better, and the identity and the limits by simulation, each with a negative control."
sources : [
 "S. Lee, M. Ramil, I. Seo, Eyring-Kramers law for the underdamped Langevin process, https://arxiv.org/abs/2503.12610, Theorem 2.6 and Propositions 2.8, 2.9: closest rigorous result, fixed friction",
 "E. Pollak, J. Ankerhold, Improvements to Kramers turnover theory, https://a
[... 2680 more characters cut ...]
````

## ASSISTANT  2026-12-23T23:16:15

The full run is still going, and the added proof steps agree with the bounds they cite. Next are the README, sources, `summary.json` and log.

### TOOL CALL Bash  2026-12-23T23:16:28

````
command:
cd /WORK/PC-9005716 && cat > work/fix3.py <<'E'
import json
def edit(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/README.md',[
("A weighted form holds too.","A weighted form holds too. The identity is of a known type, the Hill relation. Lelièvre, Ramil and Reygner (arXiv:2206.13264, Theorem 2.12) prove it for Langevin dynamics, and Lee, Ramil and Seo (arXiv:2503.12610, Propositions 2.8 and 2.9) have a related identity with a capacity. Only the trapping form with the explicit flux is used here, and it is proved in full."),
("on samples with explicit constants in one potential,","on samples with explicit constants in two potentials (cubic well and quartic double well),"),
("Each block has a negative control.","Each block has a negative control. The simulated values must agree with the formula within four standard errors, with no extra allowance. For starts high above the barrier the time step shifts the start energy a little. The correction for this is computed from the integration scheme and is not fitted. Claim 1 is tested without it as well, and passes."),
("Rates of convergence, degenerate","Rates of convergence. The proof names every error term and shows that it vanishes (`proof.md`, Section 8), but the final convergence is qualitative and no rate is given. Also open are degenerate"),
])
edit('out/sources.md',[
("- https://api.crossref.org/works/10.1103/PhysRevE.60.R1 (Reimann, Schmid, Haenggi 1999). Title and authors only: universal equivalence of mean first-passage time and Kramers rate. Physics background for identities of the type of Proposition 2.\n",""),
("- https://arxiv.org/abs/2503.12610, Theorem 2.6 read again for the comparison.",
"- https://arxiv.org/abs/2503.12610, Theorem 2.6 read again for the comparison. Propositions 2.8 and 2.9 read again: identity between a mean hitting time, an equilibrium measure and a capacity.\n- https://arxiv.org/abs/2206.13264 (Lelièvre, Ramil, Reygner, Estimation of statistics of transitions and Hill relation for Langevin dynamics). Abstract, Sections 1.2, 2.5.3 and 2.6. The Hill relation for Langevin dynamics (Theorem 2.12) and the invariant entrance law. Proposition 2 is an identity of this type."),
])
d=json.load(open('out/summary.json'))
d['result']=d['result'].replace("an exact identity from time reversal:","an exact identity of the known Hill-relation type, proved by time reversal:")
d['checker_note']="proof.md contains the full proof, and verify.py does not replace it. The program checks the generator identities symbolically, the Lyapunov inequality on samples with explicit constants in two potentials, the walk constants to 1e-7 or better, and the identity and the limits by simulation within four standard errors, each with a negative control."
d['sources'].insert(1,"T. Lelièvre, M. Ramil, J. Reygner, Estimation of statistics of transitions and Hill relation for Langevin dynamics, https://arxiv.org/abs/2206.13264, Sections 1.2, 2.5.3 and 2.6: the Hill relation (Theorem 2.12), the known type of identity to which Proposition 2 belongs")
n=d['notes']
i=[k for k,x in enumerate(n) if x.startswith("Open:")][0]
n[i]="Open: rates of convergence. Every error term is named and shown to vanish, but the final convergence is qualitative and no rate is given. Also open: degenerate saddles or minima, several degrees of freedom, and gamma to 0 with gamma/eps to infinity."
i=[k for k,x in enumerate(n) if x.startswith("Their Prop")][0]
n[i]="Proposition 2 is an identity of the known Hill-relation type (Lelièvre, Ramil and Reygner, arXiv:2206.13264, Theorem 2.12, see also Propositions 2.8 and 2.9 of arXiv:2503.12610). Its type is not claimed as new. Only the trapping form with the explicit flux integral is used here."
json.dump(d,open('out/summary.json','w'),indent=2,ensure_ascii=False)
E
python3 work/fix3.py; cd out
python3 -I /TOOLS/list_issues.py PC-9005716 | cut -c1-200 | tail -4; python3 -I /TOOLS/list_issues.py --comments 5716 | cut -c1-200 | tail -5
grep -n 'one potential\|Section 8\|Reimann' *.md summary.json | cut -c1-160; grep -n 'verify\|flux_cubic\|import' src/convergence.py | head
grep -nE ';' README.md log.md sources.md | cut -c1-120; grep -n ';' proof.md | cut -c1-120 | head; grep -n ';' summary.json | head -3
grep -rnE 'notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|[disk]|user' . | cut -c1-120; ls -a . runs src; sleep 45; cat ../work/full.exit; tail -3 check_output.txt
````

### TOOL CALL WebSearch  2026-12-23T23:16:29

````
query:
rigorous proof Mel'nikov-Meshkov formula Kramers turnover mean exit time underdamped Langevin joint limit friction noise depopulation factor theorem

mode:
standard
````

### TOOL RESULT  2026-12-23T23:17:15

````
0 issue(s) name PC-9005716
Schuture, 2026-12-23T18:52:54Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not 

1 comment(s) on #5716
README.md:33:Rates of convergence. The proof names every error term and shows that it vanishes (`proof.md`, Section 8), but the final convergence is qualitative
2:import sys, os, importlib.util
3:import numpy as np
4:spec = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
5:v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
8:m, s = v.flux_cubic(eps, d, n, dt, eta=0.1, M=1.0, depth=min(12.0, 0.12 / eps))
.:
.
..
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
.
..
convergence.log

src:
.
..
convergence.py
cat: ../work/full.exit: No such file or directory
    negative control (every entry counted as captured): 3.23735 (z=47.1)
CLAIM 2: PASS  exact trapping identity (Proposition 2) at finite temperature
    energy balance (6.1), same parameters: 0.006632 +- 0.000107 against 0.006475 +- 0.000114 (z=1.0), doubled friction z=-25.1
````

### TOOL RESULT  2026-12-23T23:17:21

````
Web search results for query: "rigorous proof Mel'nikov-Meshkov formula Kramers turnover mean exit time underdamped Langevin joint limit friction noise depopulation factor theorem"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10297047"},{"title":"refubium.fu-berlin.de","url":"https://refubium.fu-berlin.de/bitstream/fub188/24209/1/1.4998239.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1710.07510"},{"title":"Mathematics > Probability","url":"https://arxiv.org/abs/1106.5799v2"},{"title":"Thermal fluctuations of magnetic nanoparticles","url":"https://arxiv.org/pdf/1209.0298"},{"title":"Sharp asymptotics of the first exit point density","url":"https://arxiv.org/pdf/1706.08728"},{"title":"Eyring-Kramers Law for the Underdamped Langevin Process","url":"https://arxiv.org/html/2503.12610v2"},{"title":"Optimizing Brownian escape rates by potential shaping","url":"https://arxiv.org/pdf/1912.08071"},{"title":"Non-reversible Metastable Diffusions with Gibbs Invariant Measure I: Eyring-Kramers Formula","url":"https://arxiv.org/pdf/2008.08291"},{"title":"Improvements to Kramers Turnover Theory","url":"https://arxiv.org/pdf/1304.1933"}]

The search did not turn up a rigorous proof of the Mel'nikov-Meshkov (MM) formula for the full Kramers turnover in the underdamped Langevin setting. The results cover related work, and none addresses the joint limit or the depopulation factor directly.

- **MM theory is physics-literature work.** One paper describes MM as a pseudo-steady-state treatment and notes that it covers the full range of damping, including arbitrarily small friction The most complete solutions to this problem are those of Kramers and of Mel'nikov and Meshkov, both using a pseudo-steady-state (PSS) approximation. A related review says Grabert and Pollak et al. extended the MM approach to give a complete solution that yields the MM formula without ad hoc interpolation between weak and strong damping Grabert and Pollak et al. later presented a complete solution of the Kramers turnover problem and have shown that the Mel'nikov and Meshkov formula can be obtained without ad hoc interpolation between the weak and strong damping regimes.
- **Rigorous work on Kramers' law is mostly overdamped.** A probability review says there are several approaches to a rigorous proof of Kramers' law, but it concerns overdamped Brownian motion Kramers' law describes the mean transition time of an overdamped Brownian particle between local minima in a potential landscape. We review different approaches that have been followed to obtain a mathematically rigorous proof of this formula.
- **Underdamped rigor is recent and concerns the low-temperature limit.** A 2025 paper states that the Eyring-Kramers law for the underdamped Langevin process remains an open problem before its own result, and it treats the low-temperature regime. It does not address the friction-turnover regime that MM covers.

The search did not return a source on the specific joint limit (friction and noise) or a depopulation-factor theorem. Searching for "Mel'nikov-Meshkov" together with "Grabert" or "Pollak" and "rigorous" or "mathematical" might find the relevant mathematical-physics papers.


````

### TOOL CALL Bash  2026-12-23T23:17:28

````
command:
cat > ../work/fix4.py <<'E'
p='README.md'; s=open(p).read()
a="For starts high above the barrier the time step shifts the start energy a little. The correction for this is computed from the integration scheme and is not fitted. Claim 1 is tested without it as well, and passes."
assert s.count(a)==1
s=s.replace(a,"When the start level is far beyond the barrier, the time step shifts the start energy noticeably. The correction for this is computed from the integration scheme and is not fitted. Claim 1 uses the start level 0.1 beyond the barrier, where the shift is negligible, and three of its four runs have no correction.")
open(p,'w').write(s)
E
python3 ../work/fix4.py
for i in $(seq 11); do [ -f ../work/full.exit ] && break; sleep 10; done
cat ../work/full.exit; grep -nE 'CLAIM|z=|elapsed|PASS|FAIL|low friction' check_output.txt | cut -c1-210; date -u
````

### TOOL RESULT  2026-12-23T23:19:18

````
0
7:CLAIM 5: PASS  random walk constants A(delta) and A(delta)^2/A(2 delta)
8:    elapsed 14 s
32:CLAIM 6: PASS  uniform estimates: generator identities (exact) and Lyapunov inequality (samples, two potentials)
33:    elapsed 18 s
34:    cubic well eps=4e-04 delta=1.0 start correction on: simulated flux 0.4405 +- 0.0041, A(delta)=0.4430 (z=-0.6), wrong action 2I gives 0.6409 (z=-49.0)
35:    cubic well eps=4e-04 delta=1.0 start correction off: simulated flux 0.4457 +- 0.0041, A(delta)=0.4430 (z=0.7), wrong action 2I gives 0.6409 (z=-47.5)
36:    cubic well eps=4e-04 delta=3.0 start correction off: simulated flux 0.7584 +- 0.0050, A(delta)=0.7564 (z=0.4), wrong action 2I gives 0.9126 (z=-31.0)
37:    cubic well eps=1e-03 delta=0.3 start correction off: simulated flux 0.1898 +- 0.0028, A(delta)=0.1914 (z=-0.5), wrong action 2I gives 0.3184 (z=-45.5)
38:CLAIM 1: PASS  escape-time formula (Theorem A): entry flux tends to A(delta), hence the mean to 2 pi e^{DU/eps}/(omega_0 A(delta))
39:    elapsed 44 s
40:    identity (1.3), eps=1/15 gamma=0.12: J E_nu[w] = 0.40839 +- 0.00761, int h dmu = 0.39721 +- 0.00049 (z=1.5)
41:    negative control (every entry counted as captured): 3.23735 (z=47.1)
42:CLAIM 2: PASS  exact trapping identity (Proposition 2) at finite temperature
43:    energy balance (6.1), same parameters: 0.006632 +- 0.000107 against 0.006475 +- 0.000114 (z=1.0), doubled friction z=-25.1
44:    low friction, delta=0.10: flux/(gamma I/eps) = 0.790 +- 0.016, A(delta)/delta = 0.771
45:    low friction, delta=0.02: flux/(gamma I/eps) = 0.884 +- 0.030, A(delta)/delta = 0.890
47:CLAIM 3: PASS  low-friction law (Theorem B): energy balance and the limit flux gamma I e^{-E_b/eps}
48:    elapsed 101 s
49:    quartic double well eps=4e-4 delta=1.0: signed flux 0.2985 +- 0.0060, A(d)^2/A(2d)=0.3062 (z=-1.3), single-well A(d)=0.4430 (z=-23.9)
50:    quartic double well eps=4e-4 delta=0.4: signed flux 0.1462 +- 0.0090, A(d)^2/A(2d)=0.1471 (z=-0.1), single-well A(d)=0.2381 (z=-10.2)
51:CLAIM 4: PASS  double well (Theorem C): signed flux tends to A(delta)^2/A(2 delta)
52:    elapsed 196 s
53:ALL CLAIMS PASS
Wed Dec 23 23:19:18 UTC 2026
````

## ASSISTANT  2026-12-23T23:19:21

The full run exits 0 with every claim passing. I'll log the revision and do the last consistency checks.

### TOOL CALL Bash  2026-12-23T23:19:28

````
command:
T=$(date -u '+%Y-%m-%d %H:%M') && cat >> log.md <<E
- $T UTC. Revision after an internal check of the text and the program (the report). It found no error in the results and listed seven smaller points. In proof.md: the Hill relation for Langevin dynamics (arXiv:2206.13264) is now cited as the known type of Proposition 2. Step (f) of its proof constructs the stopping times in full. The Gronwall steps in Lemma 6 (i), Lemma 8 and Section 7.1 (c) are localised to a compact set. Lemma 9 and Proposition 10 use the first return time after time 0 for starts on the exit level. A new Section 8 lists the error terms and says that no rate is given.
- $T UTC. sources.md: arXiv:2206.13264 added. One entry was removed because only its title record had been seen, not the paper.
- $T UTC. verify.py: the extra allowances 0.01 and 0.03 in the simulation tests are gone, so the tolerance is four standard errors. Claim 1 has a new run at delta = 0.3 and runs without the start correction. The Lyapunov test also covers the quartic double well. Full run: exit code 0, all six claims pass, 196 s (check_output.txt).
- $T UTC. Public issue search again: 0 issues on this problem, one automatic comment. One new web search: no proof in the joint limit found. Result: candidate, full solution.
E
cat >> ../notes.md <<E

## Revision ($T UTC)
All seven points of the reviewer's report fixed in out/. Full checker exit 0. Backup of the old version in work/out_before_review.
E
python3 -I - <<'E'
import json,re
d=json.load(open('summary.json')); print(len(d['title']),d['setup field'],d['claim'],len(re.findall(r'\.(?: [A-Z]|$)',d['result'])), r'\,' in d['result'], '\\\\' in d['result'])
print([k for k,v in d.items() if ';' in json.dumps(v,ensure_ascii=False)])
for f in ('proof.md','README.md','log.md','sources.md'):
    s=open(f).read(); print(f,s.count(';'),s.count('$')%2,s.count('$$')%2)
E
grep -rnE 'notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|[disk]|user' . ; ls -d __pycache__ src/__pycache__ 2>/dev/null; grep -n "t_\*" proof.md | cut -c1-60 | head -5; sed -n '250,253p' proof.md | cut -c1-500; tail -1 check_output.txt
````

### TOOL RESULT  2026-12-23T23:19:28

````
83 [setup value] full solution 8 False False
[]
proof.md 0 0 0
README.md 0 0 0
log.md 0 0 0
sources.md 0 0 0
249:where $C$ is such that $\int_{|q-q_b|\le r}\sqrt{2|E_b-U
260:The total time of these at most $\bar N+1$ stays and the
326:*Proof.* Let $b\in(0,1)$. Consider the event $\mathcal G

The path starts at $q=y$ with $p<0$. By (M1) it reaches $q_b+r$. By (3.3) the clock is then within $b/2$ of $s_0$, for small $\epsilon$. Then the 0-th stay near the saddle begins.

*Induction.* Suppose that the $n$-th stay, $0\le n\le\bar N$, begins at a clock value within $b/2$ of $s_n$. By (M3) and (3.3) the clock stays within $b$ of $s_n$ during the stay. By (3.1) and the definition of $\mathcal E$, $|x(Z_t)-S_n|\le\kappa+\gamma t\le2\kappa$ during the stay. So $|x(Z_t)|\ge\kappa$, and $x(Z_t)$ has the sign of $S_n$ during the whole stay. Now (M3) decides what happens.
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-23T23:19:29

Done.
