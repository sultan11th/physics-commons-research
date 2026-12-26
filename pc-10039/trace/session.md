# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-10039. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T08:21:01 to 2026-12-26T09:15:50.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-26T08:21:02

[Instruction text removed. It starts the work on PC-10039 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T08:21:05

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-10039 | head -40; ls [agent-state path redacted]

description:
List folder contents, time and public issues
````

### TOOL CALL Bash  2026-12-26T08:21:05

````
command:
cd /WORK; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-26T08:21:06

````
Sat Dec 26 08:21:05 UTC 2026
.:
total 116
drwxrwxr-x   7 user user  4096 Dec 26 08:21 .
drwxrwxr-x 633 user user 36864 Dec 26 08:21 ..
-rw-rw-r--   1 user user  7882 Dec 25 19:39 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 26 02:05 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
drwxrwxr-x   2 user user  4096 Dec 25 19:39 out
-rw-rw-r--   1 user user  5675 Dec 25 19:39 notes_plan.md
-rw-rw-r--   1 user user  6985 Dec 26 02:07 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 19:38 runs
drwxrwxr-x   3 user user  4096 Dec 25 19:38 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 19:31 .
drwxrwxr-x 7 user user 4096 Dec 26 08:21 ..
-rw-rw-r-- 1 user user    2 Dec 26 06:21 accepted_results.json
-rw-rw-r-- 1 user user 2213 Dec 26 06:21 problem.json
-rw-rw-r-- 1 user user  102 Dec 26 06:21 related_index.md
-rw-rw-r-- 1 user user    2 Dec 26 06:21 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 19:39 .
drwxrwxr-x 7 user user 4096 Dec 26 08:21 ..
-rw-rw-r-- 1 user user 1140 Dec 26 02:07 log.md
-rw-rw-r-- 1 user user 2236 Dec 26 02:07 sources.md
   88  1450  7882 notes_statement.md
   62   971  5675 notes_plan.md
   49  1108  6985 notes_literature.md
    0     1     2 input/accepted_results.json
   47   288  2213 input/problem.json
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  389  5851 35090 total
0 issue(s) name PC-10039
````

### TOOL RESULT  2026-12-26T08:21:06

````
[setup line removed]

## Main target
Theorem to prove: there is a smooth (even analytic) bounded simply connected planar vessel that carries two smooth isochronal steady Euler flows whose velocities are not constant multiples of one another. This answers the question "yes, two can exist", and Open Question 4 of the source survey "no".

Mechanism: a thin two-humped vessel, symmetric under x -> -x. Its symmetric isochronal flow loses stability to an off-centre isochronal flow. The off-centre flow and its mirror image live in the same vessel. Their stagnation points differ, so they are not multiples.

## What counts as settled
- A complete proof that such a vessel and two flows exist. Numerics alone do not count.
- Smoothness up to the wall and at the stagnation point, a common period, and non-proportionality must all be shown.
- A computer-assisted proof is fine if a short independent program checks the certificate.

## Routes
### Route A (preferred): bifurcation from a symmetric family
1. Isochronal is the same as: one elliptic centre and |{psi > s}| linear in s. Known (survey, proofs of Lemmas 3.20 and 3.22).
2. Fixed-domain formulation without loss of derivatives. Unknowns are the level curves as graphs over a base flow and the vorticity profile F. The area condition is algebraic in the graph function, and the Euler equation is quasilinear elliptic. Routine, but the blow-up at the centre needs care.
3. The linearisation at a doubly symmetric flow splits by parity. In the x-odd, y-even class it is exactly L phi = -Lap phi + F'(psi) phi with phi = 0 on the wall. The change of F drops out by the central symmetry. Proved on paper in the probe, short.
4. A continuous family of symmetric isochronal flows exists through the critical parameter. OPEN. This is the hard step. Tools: Newton-Kantorovich with a numerical approximate flow (computer-assisted), or continuation from the ellipse with explicit bounds.
5. The lowest odd eigenvalue of L changes sign and is simple. Numerically clear. Rigorous once step 4 gives error bounds (Rayleigh quotient above, Lehmann-Goerisch or a comparison bound below).
6. Crandall-Rabinowitz gives off-centre flows psi_s in vessel mu(s), and the mirror image of psi_s is in the same vessel. Known theorem, routine once step 2 is in place. The direction of the branch is not needed.

### Route B: thin-vessel asymptotics, no computer
1. Vessel |y| < eps h(x), with h = 1 + eps^2 k(x) on a flat middle part and smooth caps.
2. Leading order: explicit one-dimensional profiles by Abel inversion. Routine (derived in the probe).
3. Next order: an explicit functional J[c] for the midpoints of the level curves (in the brief). Formal so far.
4. For even k with two strong humps, J has an off-centre nondegenerate critical point. Routine ODE work.
5. Approximate solutions to all orders in eps, then Newton with losses polynomial in 1/eps. OPEN, one hard technical step. No bifurcation theory is needed here.

### Route C: direct computer-assisted proof of one off-centre flow
Validate a single off-centre flow with Newton-Kantorovich. One open step, but the off-centre flows converge more slowly in the present basis than the symmetric ones. Weaker than A.

## Probe
Vessel family: (y/eps)^2 < (1-x^2)(1+(1+mu)x^2+x^4), |x| < 1. Spectral solver on the disc.
- Symmetric flows are resolved to residual 5e-8 (eps = 0.2, mu = 0.52, N = 30).
- Lowest odd eigenvalue of L at eps = 0.2: +0.624 at mu = 0.51 and -0.078 at mu = 0.52. N = 24 and N = 30 agree to about 1e-3. The crossing is near mu = 0.5189. The second odd eigenvalue is about 51, so the crossing is simple.
- eps = 0.3: crossing near mu = 1.367. eps = 0.15: near mu = 0.295 (coarser scan).
- In the symmetric class the lowest eigenvalue on functions with zero orbit mean is about 217 (eps = 0.2), so step 4 is well conditioned.
- Off-centre branch found directly. At N = 40, eps = 0.2: stagnation point at x = 0.05 for mu = 0.5208 and 
[... 1674 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:21:06

````
command:
cd /WORK; head -c 14000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-26T08:21:06

````
# Brief: two isochronal steady Euler flows in one vessel (PC-10039)

## Exact statement (copied from the entry)
"Fix a smooth bounded simply connected region in the plane with an impermeable wall. Consider smooth, nonzero, time-independent velocities that solve the incompressible Euler equations without forcing and are tangent to the wall. Call such a flow isochronal if there is a common time T > 0 at which its particle map returns every point to its starting position. Can two such flows exist in the same vessel with velocities that are not constant nonzero multiples of one another? Multiplying by a constant changes the time scale or reverses the flow."

Verification field: expert. Success is a full proof of existence of two such flows (our target), or a proof of uniqueness in every vessel.

## The bar
- Disk: unique (survey arXiv:2203.17221, Lemma 3.20, cache lines 1325-1346).
- Vessels near an ellipse: at least one flow (same paper, lines 1396-1397, using Theorem 3.4 at lines 701-715).
- Open Question 4 at lines 1354-1356. The authors lean towards uniqueness ("offers some support to Conjecture 4", line 1397), so a counterexample is a surprise to them.
- Line 1352: Yudovich's conjecture on constant vorticity is a different question. Do not mix them.
- No later paper that settles the question was found in four searches.

## Set-up
- u = grad-perp psi, psi = 0 on the wall after a shift, Lap psi = F(psi).
- An isochronal flow has exactly one stagnation point, an elliptic centre. The period is dA/dpsi, so isochronal means |{psi > s}| is linear in s.
- Lagrangian form used in the code: X from the unit disc to the vessel, X = (x, eps*Y), stream function J r^2/2 carried along, where J = eps*j.
  (1) (x_r Y_t - x_t Y_r)/r = j constant.
  (2) W = (X_rt.X_t - X_tt.X_r)/r depends on r only. True vorticity is W/J, and F' = W_r/(r J^2).
  (3) X(1,t) on the wall.
  Both equations are polynomial in X. With y-reflection symmetry there is no gauge freedom left.
- Vessel family: (y/eps)^2 = (1-x^2)(1+(1+mu)x^2+x^4). This is a smooth simple closed curve for mu >= 0, since the roots at x = -1 and x = 1 are simple and the second factor is positive.

## Linearisation (short paper proof, recheck it)
- Perturb psi by phi with phi = 0 on the wall. The area condition says phi has zero mean on every orbit (orbit time measure). In disc coordinates this is: no m = 0 Fourier mode.
- The Euler equation gives -Lap phi + F'(psi) phi = G(psi), with G free.
- At a flow symmetric in x and y, take phi odd in x and even in y. Then phi is odd under the central reflection, orbits are centrally symmetric, so the mean is zero automatically and G = 0. The kernel is that of the plain Dirichlet operator L = -Lap + F'(psi) in this class.
- In the class even in x and y, the quadratic form is the integral of |grad phi|^2 + F' phi^2 on zero-mean functions.
- A sign change of the lowest odd eigenvalue, if simple, gives bifurcation. Branch: psi_s in vessel mu(s), s = stagnation point offset. The mirror image psi_s(-x,y) solves the same problem in the same vessel and has its stagnation point at -s. Two flows, not proportional. The symmetric flow is not even needed.

## Function spaces (idea, not carried out)
- The Lagrangian map and the unknown area-preserving map lose a derivative (inverting d/dtheta gains nothing in r).
- Fix: write level curves as graphs over a base flow with an independent angle. The unknown R(angle, psi) solves a quasilinear elliptic equation with right side F(psi), and the area condition is "integral of R^2 d(angle) is linear in psi", which is algebraic. No derivative is lost.
- For a moving centre, add the centre position as an unknown and divide the radius by the distance to the centre.
- An alternative is a Banach algebra of analytic functions, or a Nash-Moser theorem.

## Hard step
Existence of the symmetric family for mu in a small interval around the crossing. Options:
1. Newton-Kantorovich around the numerical flow, uniform in mu on a short interv
[... 3854 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:21:07

````
command:
cd /WORK; head -c 12000 notes_literature.md

description:
Read the prior-work search
````

### TOOL RESULT  2026-12-26T08:21:07

````
[setup line removed]
Closest earlier result: Drivas and Elgindi, arXiv:2203.17221, Section 3.3 (Lemma 3.20, Open Question 4 and the remark after Lemma 3.22): uniqueness on the disk, one constructed flow near ellipses, the general question left open.

Search made on 2026-12-26, 02:04 to 02:08 UTC. CLEAR means that nothing was found. It is not a proof that nothing exists.

## Main target
**Abstract statement.** There is a smooth bounded simply connected planar domain M and two non-proportional functions psi_1, psi_2, each zero on the boundary with a single nondegenerate critical point, each solving Lap psi_i = F_i(psi_i) for some F_i, and each with |{psi_i > s}| linear in s.
Equivalent form (after scaling): the Dirichlet energy has two different critical points on one orbit of the area-preserving diffeomorphisms of M, where the orbit is the one with linear area function.

**Result: not found in any source.** The question is still stated as open or as a conjecture everywhere it appears.

### What the sources say
- arXiv:2203.17221 (cache lines 1305-1399). Unique flow on the disk (Lemma 3.20). Open Question 4 at line 1356: "is there at most one (modulo scaling) smooth isochronal flow?" Existence for small deformations of an ellipse (lines 1396-1397). The construction gives "a unique diffeomorphism", which the authors read as support for uniqueness.
- Drivas, lecture slides, winter school 2025 (university page, DrivasLecture2.pdf, PDF page 23, handwritten). This is new compared with the plan. The slide states as a conjecture of Drivas and Elgindi that every simply connected domain has a unique isochronal flow. It also states a theorem that slight deformations of a disk have a unique isochronal flow. The proof sketched there is the orbit argument with structural stability. It shows existence, and no separate argument for global uniqueness is visible on the slide.
- arXiv:1012.2736, Choffrut and Sverak, Theorem 1 (lines 423-444). On annular domains, for a steady state without critical points and under conditions (ND1) and (ND2), each nearby co-adjoint orbit has exactly one steady state near the reference. The result is local, needs nondegeneracy, and excludes a stagnation point. It orders flows by the distribution of vorticity, not of the stream function.
- arXiv:2105.11869, Section 6 (lines 885-935). Definition of isochronal flows and the elliptic example. No uniqueness claim.
- arXiv:2611.09444 (November 2026), Section 1.2 (lines 253-343) and lines 84-93. The most recent review of the neighbourhood of steady states found here. It treats isolated equilibria on annular domains. It does not mention isochronal flows.
- arXiv:2604.12962 (2026), abstract and headings. Smooth steady states with several critical points and no global relation between vorticity and stream function. No mention of isochronal flows.
- arXiv:2510.02955, lines 90-104. A Lortz type construction in three dimensions. The period is assumed invertible in the radius, so it is the opposite of isochronal.
- arXiv:math/9912116, abstract and Section 3.3 heading (line 1177). Symmetry breaking for optimal composite membranes on dumbbells and thin annuli. This is the closest known mechanism in the mathematics literature: a constrained optimum with less symmetry than a two-lobed domain. The constraint fixes the area of one set, not of every level set, so it does not give the target as a corollary.
- arXiv:2410.18946 and arXiv:2505.17817 (abstracts), arXiv:2610.37251 and arXiv:2301.09122 (abstracts): different questions.

### Searches
Seventeen web searches. All returned the survey as the closest item, or nothing on topic.
- Physics side: isochronal steady Euler flows with uniqueness and nonuniqueness, all particles with the same period, Yudovich's problem list, authors' names (Drivas, Elgindi, Huang, Said) with "isochronal" and 2026.
- Mathematics side: critical points of the Dirichlet energy on a rearrangement orbit with symmetry breaking on dumbbells, "queer differential equations" (Grad, Mossino,
[... 2984 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:33:41

````
command:
cd /WORK; cat > notes.md <<'EOF'
# notes (started 2026-12-26 08:21 UTC)
ROUTE CHOSEN: thin limit, fully by hand (no computer-assisted proof). Explicit vessel family:
 M(al,eps): boundary (cos th, eps(sin th - (2al/3) sin^3 th)), al in [1/4, 1/2+al0], eps small. al>1/2 = two humps.
 Chart T(x,p) = (x, eps*Y), Y=(1-al+al x^2)p+al p^3/3, disc x^2+p^2<1. det = eps*j, j=1-al+al*rho, rho=x^2+p^2.
 eps=0 flow: psi0 = q-al q^2/2, q=1-rho. psi_Y=-2p, psi_YY=-2/j. Isochronal exactly.
STEPS
 S1 formal expansion to all orders in eps^2, smooth, via Abel inversion (e=1-al+al x^2-al p^2 kernel, phi_k = -int_0^rho k + 2p int_0^p k(x^2+p'^2)dp').
 S2 even-even zero-mean coercivity of leading form int nu phi_p^2 - 2 al nu^2 phi^2 (nu=1/j). Trace identity:
    phi(X,0) = -(2/pi) int_0^X dx int_0^{pi/2} phi_p(x,s sin b) sin b X/s db, s^2=X^2-x^2. Norm <= sqrt(pi r0/2)|phi_p| on radius r0.
 S3 exact symmetric flow by contraction (weights at centre, unknown zeta: R^2+2 zeta, zero mean = exact isochrony).
 S4 odd class: ground state simple (quarter domain). al=1/4: positive. al>1/2: test a(x)(1-rho): form = 2 int a^2(1-2al(1-x^2))nu^2(1-rho) <0.
    Lyapunov-Schmidt on whole interval where lambda1 small, IVT -> off-centre flow. Mirror image = second flow.
 S5 regularity: tau-difference quotients in chart, then centre by indicial pencil (roots = nonzero integers, since <g_1>=1/mu^2 exactly).
EOF
wc -l scripts/disk2d.py; sed -n 1,200p scripts/disk2d.py; cat out/log.md; nproc; uptime

description:
Write notes and look at the existing solver
````

### TOOL RESULT  2026-12-26T08:33:41

````
77 scripts/disk2d.py
"""Isochronal steady Euler flows by the Lagrangian disc map.
Unknown X=(x, eps*Y): unit disc -> vessel, psi=(1-r^2)/2 carried along, y-reflection symmetric.
 (1) x_xi Y_eta - x_eta Y_xi = j (constant)   -> common period
 (2) d/dtheta [curl of X_theta] = 0           -> steady Euler
 (3) Y^2 = (1-x^2) q(x) on r=1                -> vessel wall
x = sum a cos(m th) R_nm(r), Y = sum b sin(m th) R_nm(r). m odd = symmetric in x->-x, m even = antisymmetric."""
import numpy as np
from numpy.polynomial import polynomial as P
from math import factorial as f
def zern(n,m):
    c=np.zeros(n+1)
    for k in range((n-m)//2+1):
        c[n-2*k]=(-1)**k*f(n-k)/(f(k)*f((n+m)//2-k)*f((n-m)//2-k))
    return c
from scipy.special import eval_jacobi
def rad(n,m,r):
    """stable Zernike radial part and its derivative"""
    k=(n-m)//2; z=2*r*r-1; p=eval_jacobi(k,0,m,z); dp=.5*(k+m+1)*eval_jacobi(k-1,1,m+1,z) if k else 0*r
    return r**m*p, (m*r**(m-1)*p if m else 0*r)+r**m*dp*4*r
class Disc:
    def __init__(s,N,nr=None,nt=None):
        nr=nr or N+4; nt=nt or 2*N+6
        g,_=np.polynomial.legendre.leggauss(nr); r=(g+1)/2
        t=(np.arange(nt)+.5)*np.pi/nt
        s.modes=[(n,m) for m in range(N+1) for n in range(m,N+1,2)]
        s.mx=s.modes; s.my=[q for q in s.modes if q[1]>0]
        R,T=np.meshgrid(r,t,indexing='ij'); s.R=R.ravel(); s.T=T.ravel()
        s.X=s.build(s.R,s.T,s.mx,0); s.Y=s.build(s.R,s.T,s.my,1)
        nb=4*N+8; tb=(np.arange(nb)+.5)*np.pi/nb; s.tb=tb
        one=np.ones(nb); s.Xb=s.vals(one,tb,s.mx,0); s.Yb=s.vals(one,tb,s.my,1)
        s.symx=np.array([m%2==1 for n,m in s.mx]); s.symy=np.array([m%2==1 for n,m in s.my])
        s.w=np.sqrt(s.R)
    def vals(s,r,t,modes,odd):
        return np.array([rad(n,m,r)[0]*(np.sin(m*t) if odd else np.cos(m*t)) for n,m in modes]).T
    def build(s,r,t,modes,odd):
        o={k:[] for k in('r','t','rt','tt','rtt','ttt')}
        for n,m in modes:
            v,dv=rad(n,m,r)
            if odd: C=[np.sin(m*t),m*np.cos(m*t),-m*m*np.sin(m*t),-m**3*np.cos(m*t)]
            else: C=[np.cos(m*t),-m*np.sin(m*t),-m*m*np.cos(m*t),m**3*np.sin(m*t)]
            o['r'].append(dv*C[0]);o['t'].append(v*C[1]);o['rt'].append(dv*C[1]);o['tt'].append(v*C[2])
            o['rtt'].append(dv*C[2]);o['ttt'].append(v*C[3])
        return {k:np.array(v).T for k,v in o.items()}
# curl of u=X_t : (1/r)[ d_r(u.X_t) - d_t(u.X_r) ] = (1/r)[X_rt.X_t - X_tt.X_r]   (X_t.X_rt terms cancel once)
# d_theta of it: (1/r)[X_rtt.X_t + X_rt.X_tt - X_ttt.X_r - X_tt.X_rt] = (1/r)[X_rtt.X_t - X_ttt.X_r]
def system(D,a,b,j,q,eps):
    r=D.R; w=D.w; X=D.X; Y=D.Y
    ex={k:X[k]@a for k in X}; ey={k:Y[k]@b for k in Y}
    F1=(ex['r']*ey['t']-ex['t']*ey['r'])/r-j
    J1a=(X['r']*ey['t'][:,None]-X['t']*ey['r'][:,None])/r[:,None]
    J1b=(Y['t']*ex['r'][:,None]-Y['r']*ex['t'][:,None])/r[:,None]
    g=lambda e:(e['rtt']*e['t']-e['ttt']*e['r'])/r
    dg=lambda B,e:(B['rtt']*e['t'][:,None]+B['t']*e['rtt'][:,None]-B['ttt']*e['r'][:,None]-B['r']*e['ttt'][:,None])/r[:,None]
    F2=g(ex)+eps**2*g(ey); J2a=dg(X,ex); J2b=eps**2*dg(Y,ey)
    xb=D.Xb@a; yb=D.Yb@b; H=P.polymul([1,0,-1],q)
    F3=yb**2-P.polyval(xb,H); J3a=-P.polyval(xb,P.polyder(H))[:,None]*D.Xb; J3b=2*yb[:,None]*D.Yb
    s2=1/eps if False else 1.0
    F=np.concatenate([w*F1,s2*w*F2,3*F3])
    J=np.block([[w[:,None]*J1a,w[:,None]*J1b,-w[:,None]],[s2*w[:,None]*J2a,s2*w[:,None]*J2b,np.zeros((len(r),1))],[3*J3a,3*J3b,np.zeros((len(xb),1))]])
    return F,J
def newton(D,a,b,j,q,eps,sym,it=30,tol=1e-10,verbose=False):
    na=len(a);nb=len(b)
    mask=np.concatenate([D.symx,D.symy,[True]]) if sym else np.ones(na+nb+1,bool)
    v=np.concatenate([a,b,[j]]); old=None
    for k in range(it):
        F,J=system(D,v[:na],v[na:-1],v[-1],q,eps)
        dv=np.linalg.lstsq(J[:,mask],-F,rcond=1e-12)[0]
        st=min(1,.3/max(np.abs(dv).max(),1e-99)); v[mask]+=st*dv
        if verbose: print(k,np.linalg.norm(F),np.abs(dv).max())
        if np.abs(dv).max()<tol: break
    F,J
[... 1571 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:34:02

````
command:
cd /WORK; mkdir -p out/src out/runs; export OMP_NUM_THREADS=4
cat > out/src/leading_form.py <<'EOF'
"""Lowest eigenvalue of the leading form B_al(f) = int nu f_p^2 - 2 al nu^2 f^2 relative to int f_p^2+f^2,
on even-even functions with zero mean on every circle and zero wall values. (Numerical illustration of Lemma 4.)"""
import sys, numpy as np
from scipy.special import eval_jacobi
from scipy.linalg import eigh
def rad(n,m,r):
    k=(n-m)//2; z=2*r*r-1; p=eval_jacobi(k,0,m,z); d=.5*(k+m+1)*eval_jacobi(k-1,1,m+1,z) if k else 0*r
    return r**m*p, m*r**(m-1)*p+r**m*d*4*r
def low(al,N,parity='ee'):
    g,w=np.polynomial.legendre.leggauss(N+10); r=(g+1)/2; w=w/2
    nt=2*N+20; t=(np.arange(nt)+.5)*2*np.pi/nt
    R,T=np.meshgrid(r,t,indexing='ij'); W=(w[:,None]*R*2*np.pi/nt).ravel(); R=R.ravel(); T=T.ravel()
    V=[];Vp=[]
    for m in (range(2,N+1,2) if parity=='ee' else range(1,N+1,2)):
        v0,d0=rad(m,m,R)
        for n in range(m+2,N+1,2):
            v,d=rad(n,m,R); v=v-v0; d=d-d0
            V.append(v*np.cos(m*T)); Vp.append(d*np.sin(T)*np.cos(m*T)-v/R*m*np.sin(m*T)*np.cos(T))
    V=np.array(V);Vp=np.array(Vp); nu=1/(1-al+al*R*R)
    A=(Vp*(W*nu))@Vp.T-(V*(W*2*al*nu**2))@V.T; B=(Vp*W)@Vp.T+(V*W)@V.T
    return eigh(A,B,eigvals_only=True,subset_by_index=[0,1])
if __name__=='__main__':
    for al in (0.,.25,.5,.55,.6,.7):
        print(al,[np.round(low(al,N),4).tolist() for N in (16,28,44)],'odd',np.round(low(al,28,'oe'),4).tolist())
EOF
cat > runs/fam.py <<'EOF'
import sys; sys.path.insert(0,sys.argv[1])
from disk2d import *
import disk2d
from scipy.linalg import eigh
def H(al): # Y^2 = q(1-2al/3 q)^2, q=1-x^2 ; system uses (1-x^2)*q(x)
    s=2*al/3; u=P.polysub([1],P.polymul([s],[1,0,-1])); return P.polymul(u,u)
eps=float(sys.argv[2]); N=int(sys.argv[3]); D=Disc(N); a,b,j=start(D)
def oddeig(D,a,b,j,eps,N):
    # form int |grad f|^2+F' f^2 on odd-even functions in the disc chart
    g,w=np.polynomial.legendre.leggauss(N+10); r=(g+1)/2; w=w/2; nt=N+12; t=(np.arange(nt)+.5)*np.pi/nt
    R,T=np.meshgrid(r,t,indexing='ij'); Wt=(w[:,None]*R*np.pi/nt).ravel(); R=R.ravel();T=T.ravel()
    mx=D.build(R,T,D.mx,0); my=D.build(R,T,D.my,1)
    xr,xt=mx['r']@a,mx['t']@a; yr,yt=eps*(my['r']@b),eps*(my['t']@b); det=(xr*yt-xt*yr)/R
    wv=((mx['rt']@a)*xt-(mx['tt']@a)*xr+eps*(my['rt']@b)*yt-eps*(my['tt']@b)*yr)/R
    W2=wv.reshape(len(r),nt).mean(1); c=P.polyfit(r**2,W2,N//2)   # W(r)
    Je=eps*j; Fp=(2*R*P.polyval(R**2,P.polyder(c)))/(R*Je**2)
    V=[];Vr=[];Vt=[]
    for m in range(1,N+1,2):
        v0,d0=rad(m,m,R)
        for n in range(m+2,N+1,2):
            v,d=rad(n,m,R); v=v-v0; d=d-d0; V.append(v*np.cos(m*T));Vr.append(d*np.cos(m*T));Vt.append(-m*v*np.sin(m*T)/R)
    V=np.array(V);Vr=np.array(Vr);Vt=np.array(Vt); xt=xt/R; yt=yt/R
    E=xt**2+yt**2; Gm=xr**2+yr**2; Fm=xr*xt+yr*yt
    A=(Vr*(Wt*E/det))@Vr.T+(Vt*(Wt*Gm/det))@Vt.T-(Vr*(Wt*Fm/det))@Vt.T-(Vt*(Wt*Fm/det))@Vr.T+(V*(Wt*det*Fp))@V.T
    return eigh(A,(V*(Wt*det))@V.T,eigvals_only=True,subset_by_index=[0,1])
for al in [float(s) for s in sys.argv[4].split(',')]:
    a,b,j,res,J=newton(D,a,b,j,H(al),eps,True); print(eps,N,al,'res %.1e j %.5f'%(res,j),oddeig(D,a,b,j,eps,N),flush=True)
EOF
PY=/TOOLS/python3
$PY -I out/src/leading_form.py
for e in 0.3 0.2 0.1; do timeout 600 $PY -I runs/fam.py $PWD/scripts $e 24 0.1,0.3,0.4,0.5,0.55,0.6,0.7 & done; wait

description:
Test coercivity of the leading form and the eigenvalue crossing in the explicit family

timeout:
600000
````

### TOOL RESULT  2026-12-26T08:34:07

````
0.0 [[0.9106, 0.9181], [0.9089, 0.9117], [0.9084, 0.9096]] odd [0.714, 0.7212]
0.25 [[0.9716, 0.9739], [0.971, 0.9718], [0.9709, 0.9712]] odd [0.5695, 0.5841]
0.5 [[0.9931, 0.9943], [0.9921, 0.9923], [0.9919, 0.992]] odd [0.0237, 0.09]
0.55 [[0.9954, 0.9965], [0.994, 0.9943], [0.9938, 0.9939]] odd [-0.2183, -0.1215]
0.6 [[0.9974, 0.9985], [0.9955, 0.9958], [0.9953, 0.9954]] odd [-0.5578, -0.4126]
0.7 [[1.0009, 1.002], [0.9978, 0.9981], [0.9973, 0.9974]] odd [-1.7966, -1.4309]
0.1 24 0.1 res 2.1e-16 j 0.95000 [309.10137352 388.41198525]
0.3 24 0.1 res 2.4e-16 j 0.95000 [49.72389528 89.85886059]
0.2 24 0.1 res 2.6e-16 j 0.95000 [ 92.94953132 142.0608047 ]
0.3 24 0.3 res 1.4e-11 j 0.85000 [50.91643742 91.34217904]
0.1 24 0.3 res 2.3e-11 j 0.85000 [298.63691391 383.46834116]
0.3 24 0.4 res 8.2e-10 j 0.80000 [48.42197193 89.6132707 ]
0.2 24 0.3 res 1.8e-11 j 0.85000 [ 92.88896883 143.23090451]
0.1 24 0.4 res 1.3e-09 j 0.80000 [248.59600498 345.22549814]
0.3 24 0.5 res 2.4e-08 j 0.75000 [40.36168777 83.85376571]
0.1 24 0.5 res 3.6e-08 j 0.75000 [113.64448643 243.02258865]
0.2 24 0.4 res 1.1e-09 j 0.80000 [ 84.01360087 137.08559339]
0.3 24 0.55 res 1.1e-07 j 0.72500 [31.95883393 78.20396293]
0.1 24 0.55 res 1.6e-07 j 0.72500 [-21.40244979 144.78134988]
0.3 24 0.6 res 4.3e-07 j 0.70000 [17.73253009 69.3982258 ]
0.1 24 0.6 res 6.2e-07 j 0.70000 [-242.5477024    -5.68947544]
0.2 24 0.5 res 3.1e-08 j 0.75000 [ 58.7110174  119.76005505]
0.3 24 0.7 res 5.7e-06 j 0.65000 [-54.02562439  32.01223334]
[1]   Done                    timeout 600 $PY -I runs/fam.py $PWD/scripts $e 24 0.1,0.3,0.4,0.5,0.55,0.6,0.7
0.1 24 0.7 res 7.4e-06 j 0.65000 [-1237.11459359  -574.36906975]
0.2 24 0.55 res 1.4e-07 j 0.72500 [ 32.81014544 102.89258312]
0.2 24 0.6 res 5.5e-07 j 0.70000 [-10.81583984  75.65535898]
0.2 24 0.7 res 7.0e-06 j 0.65000 [-223.47379743  -43.63983107]
[2]-  Done                    timeout 600 $PY -I runs/fam.py $PWD/scripts $e 24 0.1,0.3,0.4,0.5,0.55,0.6,0.7
[3]+  Done                    timeout 600 $PY -I runs/fam.py $PWD/scripts $e 24 0.1,0.3,0.4,0.5,0.55,0.6,0.7
````

### TOOL CALL Bash  2026-12-26T08:34:34

````
command:
cd /WORK; export OMP_NUM_THREADS=8
cat > out/src/flows.py <<'EOF'
"""Numerical isochronal flows in the vessel  y = +-eps(sqrt(q)-(2 al/3) q^{3/2}), q=1-x^2.  (Illustration, not part of the proof.)
Map X=(x,eps*Y) from the unit disc, psi=(1-r^2)/2 times a constant is carried along, y-reflection symmetric.
Unknowns: Zernike coefficients of x and Y, the constant Jacobian j, and al. The offset x(0)=s is prescribed.
Equations: Jacobian constant, d/dtheta of the vorticity = 0, wall equation. Gauss-Newton on collocation points."""
import sys, json, numpy as np
from scipy.special import eval_jacobi
def rad(n,m,r):
    k=(n-m)//2; z=2*r*r-1; p=eval_jacobi(k,0,m,z); d=.5*(k+m+1)*eval_jacobi(k-1,1,m+1,z) if k else 0*r
    return r**m*p, (m*r**(m-1)*p if m else 0*r)+r**m*d*4*r
class Basis:
    def __init__(s,N):
        s.N=N; s.mx=[(n,m) for m in range(N+1) for n in range(m,N+1,2)]; s.my=[q for q in s.mx if q[1]>0]
        g=np.polynomial.legendre.leggauss(N+4)[0]; r=(g+1)/2; nt=2*N+6; t=(np.arange(nt)+.5)*np.pi/nt
        R,T=np.meshgrid(r,t,indexing='ij'); s.R=R.ravel(); s.T=T.ravel()
        s.X=s.tab(s.R,s.T,s.mx,0); s.Y=s.tab(s.R,s.T,s.my,1)
        nb=4*N+8; tb=(np.arange(nb)+.5)*np.pi/nb; o=np.ones(nb)
        s.Xb=s.tab(o,tb,s.mx,0)['v']; s.Yb=s.tab(o,tb,s.my,1)['v']
        s.X0=np.array([rad(n,0,np.zeros(1))[0][0] if m==0 else 0. for n,m in s.mx])
    def tab(s,r,t,modes,odd):
        o={k:[] for k in ('v','r','t','rt','tt','rtt','ttt')}
        for n,m in modes:
            v,d=rad(n,m,r); S,C=np.sin(m*t),np.cos(m*t)
            f=[S,m*C,-m*m*S,-m**3*C] if odd else [C,-m*S,-m*m*C,m**3*S]
            for k,x in zip(o,(v*f[0],d*f[0],v*f[1],d*f[1],v*f[2],d*f[2],v*f[3])): o[k].append(x)
        return {k:np.array(x).T for k,x in o.items()}
def wall(x,al):
    q=1-x*x; u=1-2*al/3*q
    return q*u*u, -2*x*u*u+q*2*u*(4*al/3*x), -4/3*q*q*u
def solve(B,v,eps,s=None,al=None,it=40,verbose=False):
    na,nb=len(B.mx),len(B.my); r=B.R; w=np.sqrt(r)[:,None]; X,Y=B.X,B.Y; m=len(r)
    for k in range(it):
        a,b,j,A=v[:na],v[na:na+nb],v[-2],v[-1]
        x={q:X[q]@a for q in X}; y={q:Y[q]@b for q in Y}; c=lambda u:u[:,None]
        F1=(x['r']*y['t']-x['t']*y['r'])/r-j
        J1=np.hstack([(X['r']*c(y['t'])-X['t']*c(y['r']))/c(r),(Y['t']*c(x['r'])-Y['r']*c(x['t']))/c(r),-np.ones((m,1)),np.zeros((m,1))])
        g=lambda e:(e['rtt']*e['t']-e['ttt']*e['r'])/r
        dg=lambda M,e:(M['rtt']*c(e['t'])+M['t']*c(e['rtt'])-M['ttt']*c(e['r'])-M['r']*c(e['ttt']))/c(r)
        F2=g(x)+eps**2*g(y); J2=np.hstack([dg(X,x),eps**2*dg(Y,y),np.zeros((m,2))])
        xb,yb=B.Xb@a,B.Yb@b; h,hx,ha=wall(xb,A)
        F3=yb**2-h; J3=np.hstack([-c(hx)*B.Xb,2*c(yb)*B.Yb,np.zeros((len(xb),1)),-c(ha)])
        if s is None: F4=np.array([A-al]); J4=np.zeros((1,na+nb+2)); J4[0,-1]=1
        else: F4=np.array([B.X0@a-s]); J4=np.concatenate([B.X0,np.zeros(nb+2)])[None]
        F=np.concatenate([w[:,0]*F1,w[:,0]*F2,3*F3,10*F4]); J=np.vstack([w*J1,w*J2,3*J3,10*J4])
        if verbose: print(k,np.linalg.norm(F),v[-1],flush=True)
        d=np.linalg.lstsq(J,-F,rcond=1e-13)[0]; v=v+min(1,.3/np.abs(d).max())*d
        if np.abs(d).max()<1e-10: break
    return v,np.linalg.norm(F)/np.sqrt(len(F)),max(abs(F1).max(),abs(F2).max(),abs(F3).max())
def start(B,al):
    e=lambda M:np.array([1. if q==(1,1) else 0. for q in M]); return np.concatenate([e(B.mx),e(B.my),[1-al/2,al]])
def pad(B0,v,B1):
    na,nb=len(B0.mx),len(B0.my); d=dict(zip(B0.mx,v[:na])); f=dict(zip(B0.my,v[na:na+nb]))
    return np.concatenate([[d.get(q,0.) for q in B1.mx],[f.get(q,0.) for q in B1.my],v[-2:]])
if __name__=='__main__':
    eps=float(sys.argv[1]); N=int(sys.argv[2]); al0=float(sys.argv[3]); out=sys.argv[4]
    B=Basis(N); v=start(B,.1)
    for al in np.linspace(.1,al0,5): v,res,mx=solve(B,v,eps,al=al)
    print('sym',eps,N,al0,'res %.1e max %.1e'%(res,mx),flush=True); D={'eps':eps,'N':N,'sym':v.tolist()}
    # seed: shift by the odd kernel vector found from a small prescribed offset
    for s in (.02,.05,.1,.15,.2):
        v,res,mx=solve(B,v,eps,s=s); print('off s=%.2f al=%.6f res %.1e max %.1e'%(s,v[-1],res,mx),flush=True); D['off%.2f'%s]=v.tolist()
    json.dump(D,open(out,'w'))
EOF
PY=/TOOLS/python3
mkdir -p runs/f
(for N in 16 24 30; do timeout 900 $PY -I out/src/flows.py 0.2 $N 0.59 runs/f/e2_$N.json & done; timeout 900 $PY -I out/src/flows.py 0.3 24 0.63 runs/f/e3_24.json & timeout 900 $PY -I out/src/flows.py 0.5 24 0.7 runs/f/e5_24.json & wait) 2>&1 | grep -v Warn

description:
Compute symmetric and off-centre flows numerically

timeout:
1000000
````

### TOOL RESULT  2026-12-26T08:34:52

````
sym 0.2 16 0.59 res 1.8e-05 max 1.4e-04
off s=0.02 al=0.592662 res 1.1e-04 max 6.4e-04
sym 0.2 24 0.59 res 4.2e-07 max 4.1e-06
sym 0.5 24 0.7 res 2.9e-06 max 2.7e-05
off s=0.05 al=0.597317 res 3.8e-04 max 2.2e-03
sym 0.3 24 0.63 res 9.6e-07 max 9.3e-06
off s=0.10 al=0.618179 res 1.1e-03 max 5.9e-03
off s=0.02 al=0.588994 res 3.6e-05 max 2.3e-04
off s=0.02 al=0.724384 res 6.8e-05 max 5.2e-04
off s=0.15 al=0.631764 res 2.1e-03 max 1.2e-02
off s=0.02 al=0.634477 res 4.1e-05 max 2.6e-04
off s=0.20 al=0.647302 res 3.5e-03 max 1.8e-02
sym 0.2 30 0.59 res 2.6e-08 max 2.6e-07
off s=0.05 al=0.593478 res 1.6e-04 max 8.3e-04
off s=0.05 al=0.723282 res 2.3e-04 max 1.7e-03
off s=0.05 al=0.634568 res 1.7e-04 max 1.2e-03
off s=0.10 al=0.603356 res 4.9e-04 max 2.8e-03
off s=0.10 al=0.724581 res 6.8e-04 max 5.1e-03
off s=0.02 al=0.588522 res 1.9e-05 max 1.5e-04
off s=0.10 al=0.642015 res 5.4e-04 max 3.9e-03
off s=0.15 al=0.615357 res 9.8e-04 max 5.7e-03
off s=0.15 al=0.732704 res 1.2e-03 max 1.1e-02
off s=0.15 al=0.651022 res 1.0e-03 max 7.2e-03
off s=0.20 al=0.630199 res 1.6e-03 max 1.1e-02
off s=0.05 al=0.590848 res 9.2e-05 max 5.2e-04
off s=0.20 al=0.743988 res 1.9e-03 max 1.5e-02
off s=0.20 al=0.663230 res 1.7e-03 max 1.2e-02
off s=0.10 al=0.598023 res 3.0e-04 max 1.8e-03
off s=0.15 al=0.608611 res 6.3e-04 max 4.6e-03
off s=0.20 al=0.621864 res 1.1e-03 max 9.7e-03
````

### TOOL CALL Bash  2026-12-26T08:35:18

````
command:
cd /WORK; export OMP_NUM_THREADS=2
cat > runs/diag.py <<'EOF'
import sys; sys.path.insert(0,sys.argv[1])
from flows import *
from scipy.linalg import eigh
eps=.2; N=int(sys.argv[2])
B=Basis(N); v=start(B,.1)
for al in (.3,.5,.588): v,res,mx=solve(B,v,eps,al=al)
na,nb=len(B.mx),len(B.my); a,b,j=v[:na],v[na:na+nb],v[-2]
def form(M,a,b,j):   # odd class, test functions up to degree M
    g,w=np.polynomial.legendre.leggauss(M+N//2+8); r=(g+1)/2; w=w/2; nt=M+N//2+12; t=(np.arange(nt)+.5)*np.pi/nt
    R,T=np.meshgrid(r,t,indexing='ij'); Wt=(w[:,None]*R*np.pi/nt).ravel(); R=R.ravel();T=T.ravel()
    mx=B.tab(R,T,B.mx,0); my=B.tab(R,T,B.my,1)
    xr,xt=mx['r']@a,mx['t']@a/R; yr,yt=eps*(my['r']@b),eps*(my['t']@b)/R; det=xr*yt-xt*yr
    wv=((mx['rt']@a)*xt-(mx['tt']@a)*xr/R+eps*(my['rt']@b)*yt-eps*(my['tt']@b)*yr/R)
    c=np.polynomial.polynomial.polyfit(r**2,wv.reshape(len(r),nt).mean(1),N//2-1)
    Fp=2*np.polynomial.polynomial.polyval(R**2,np.polynomial.polynomial.polyder(c))/(eps*j)**2
    V=[];Vr=[];Vt=[];md=[]
    for m in range(1,M+1,2):
        v0,d0=rad(m,m,R)
        for n in range(m+2,M+1,2):
            f,d=rad(n,m,R); f=f-v0; d=d-d0; V.append(f*np.cos(m*T));Vr.append(d*np.cos(m*T));Vt.append(-m*f*np.sin(m*T)/R); md.append((n,m))
    V=np.array(V);Vr=np.array(Vr);Vt=np.array(Vt); E=xt**2+yt**2; G=xr**2+yr**2; F=xr*xt+yr*yt
    A=(Vr*(Wt*E/det))@Vr.T+(Vt*(Wt*G/det))@Vt.T-(Vr*(Wt*F/det))@Vt.T-(Vt*(Wt*F/det))@Vr.T+(V*(Wt*det*Fp))@V.T
    w_,U=eigh(A,(V*(Wt*det))@V.T,subset_by_index=[0,1]); return w_,U[:,0],md
for M in (12,20,30,40):
    w_,u,md=form(M,a,b,j); u=u/abs(u).max()
    print(N,'M',M,w_,'coef size by degree',[ '%.0e'%max(abs(u[i]) for i,(n,m) in enumerate(md) if n==k) for k in range(3,M+1,6)])
v2,r2,m2=solve(B,v,eps,s=.02)
x=lambda T,v:T@v
a,b,j,A=v2[:na],v2[na:na+nb],v2[-2],v2[-1]
X,Y=B.X,B.Y; ex={q:X[q]@a for q in X}; ey={q:Y[q]@b for q in Y}; r=B.R
F1=(ex['r']*ey['t']-ex['t']*ey['r'])/r-j; F2=((ex['rtt']*ex['t']-ex['ttt']*ex['r'])+eps**2*(ey['rtt']*ey['t']-ey['ttt']*ey['r']))/r
xb,yb=B.Xb@a,B.Yb@b; F3=yb**2-wall(xb,A)[0]
nr=N+4
for nme,F in (('jac',F1),('vort',F2)): 
    q=abs(F.reshape(nr,-1)); print(nme,'max by radius',['%.0e'%z for z in q.max(1)[::4]],'by angle',['%.0e'%z for z in q.max(0)[::8]])
print('wall','%.1e'%abs(F3).max(), 'al',A)
da=(v2-v)[:na]/.02
print('dx coef by degree',['%.0e'%max(abs(da[i]) for i,(n,m) in enumerate(B.mx) if n==k) for k in range(0,N+1,2)])
EOF
PY=/TOOLS/python3
(timeout 100 $PY -I runs/diag.py $PWD/out/src 16 > runs/d16.log 2>&1 & timeout 100 $PY -I runs/diag.py $PWD/out/src 22 > runs/d22.log 2>&1 & wait); cat runs/d16.log runs/d22.log | grep -v Warn

description:
Diagnose the slow convergence of off-centre flows

timeout:
110000
````

### TOOL RESULT  2026-12-26T08:35:21

````
16 M 12 [  9.12997189 111.13416832] coef size by degree ['1e+00', '5e-01']
16 M 20 [ 2.48141827 85.16903218] coef size by degree ['9e-01', '6e-01', '2e-01']
16 M 30 [ 2.32763923 83.65977809] coef size by degree ['9e-01', '6e-01', '2e-01', '3e-02', '3e-03']
16 M 40 [ 2.32728626 83.65483243] coef size by degree ['9e-01', '6e-01', '2e-01', '3e-02', '4e-03', '4e-04', '2e-05']
jac max by radius ['1e-04', '2e-04', '6e-04', '4e-04', '2e-04'] by angle ['6e-04', '5e-04', '2e-04', '2e-04', '4e-04']
vort max by radius ['3e-06', '2e-04', '5e-04', '2e-04', '2e-04'] by angle ['1e-04', '3e-04', '3e-04', '3e-04', '1e-04']
wall 2.0e-04 al 0.5926624884977716
dx coef by degree ['3e-03', '2e-01', '3e-01', '3e-01', '2e-01', '7e-02', '4e-03', '6e-03', '8e-04']
22 M 12 [  9.01049831 110.99021819] coef size by degree ['1e+00', '5e-01']
22 M 20 [ 2.06426132 84.86303529] coef size by degree ['9e-01', '6e-01', '2e-01']
22 M 30 [ 1.87401896 83.27034912] coef size by degree ['9e-01', '6e-01', '2e-01', '3e-02', '4e-03']
22 M 40 [ 1.87355608 83.2633575 ] coef size by degree ['9e-01', '6e-01', '2e-01', '3e-02', '5e-03', '6e-04', '4e-05']
jac max by radius ['2e-05', '7e-05', '2e-04', '2e-04', '1e-04', '9e-05', '4e-05'] by angle ['2e-04', '2e-04', '2e-04', '8e-05', '2e-04', '2e-04', '2e-04']
vort max by radius ['2e-06', '6e-05', '2e-04', '2e-04', '1e-04', '8e-05', '1e-04'] by angle ['5e-05', '2e-04', '2e-04', '1e-04', '2e-04', '8e-05', '3e-05']
wall 1.0e-04 al 0.5896623271316739
dx coef by degree ['1e-03', '1e-01', '2e-01', '2e-01', '2e-01', '1e-01', '7e-02', '2e-02', '8e-04', '4e-03', '1e-03', '5e-05']
````

### TOOL CALL Bash  2026-12-26T08:37:26

````
command:
cd /WORK; date -u
cat >> notes.md <<'EOF'
STATUS (after first hour): numerics confirm (scripts out/src/leading_form.py, out/src/flows.py). Even class coercive ~0.9 for all al. Odd eigenvalue crosses at al~0.545 (eps .1), 0.590 (eps .2).
Extra claim: al(eps)->1/2 and THREE flows (sym + 2 mirror) in the same vessel.
Proof details fixed: chart unknown (c,xi), R^2(1+2xi), Y^4_beta weighted, beta=2/5; pencil inverse via w=c+e^{it}+c-e^{-it}, <g_1>=D/mu^2, roots nonzero integers.
LS on whole interval [a-eta,b+eta] where lambda1 small, m(0,al)=-lambda1, IVT. No analyticity needed. K independent of J.
Volterra: <a e> = (1-al+al rho)m0 - al int_0^rho m0, m0=<a>. Edge of phi_k: b(q)=b(0)+2 sqrt q int_0^{sqrt q} kappa(q-p^2)dp, k(s)=kappa(1-s).
EOF
PY=/TOOLS/python3
# faster least squares driver and reduced offset list
$PY -I - <<'EOF'
p='out/src/flows.py'; s=open(p).read()
s=s.replace("import sys, json, numpy as np\n","import sys, json, numpy as np\nfrom scipy.linalg import lstsq\n")
s=s.replace("d=np.linalg.lstsq(J,-F,rcond=1e-13)[0]","d=lstsq(J,-F,cond=1e-13,lapack_driver='gelsy',check_finite=False)[0]")
s=s.replace("if np.abs(d).max()<1e-10: break","if np.abs(d).max()<1e-9: break")
s=s.replace("for s in (.02,.05,.1,.15,.2):","for s in [float(q) for q in sys.argv[5].split(',')]:")
s=s.replace("    json.dump(D,open(out,'w'))","        json.dump(D,open(out,'w'))")
open(p,'w').write(s)
EOF
export OMP_NUM_THREADS=5
for e in 0.2:0.59 0.3:0.634 0.5:0.72; do setsid nohup $PY -I out/src/flows.py ${e%:*} 40 ${e#*:} runs/f/n40_${e%:*}.json 0.05,0.1 > runs/f/n40_${e%:*}.log 2>&1 & done
cat > runs/lem.py <<'EOF'
import sympy as S
x,p,al,s,t=S.symbols('x p alpha s t'); rho=x**2+p**2; j=1-al+al*rho; nu=1/j
Y=(1-al+al*x**2)*p+al*p**3/3; q=1-rho; psi=q-al*q**2/2
dY=lambda f:S.diff(f,p)/S.diff(Y,p)
print('jac',S.simplify(S.diff(Y,p)-j),'psiY',S.simplify(dY(psi)+2*p),'psiYY',S.simplify(dY(dY(psi))+2/j))
M=lambda f:S.simplify(S.diff(nu*S.diff(f,p),p)+2*al*nu**2*f)
e=1-al+al*x**2-al*p**2; print('kernel',M(e),'odd test',S.simplify(M(1-rho)+2*nu**2*(1-2*al+2*al*x**2)))
def mean(f):
    f=S.Poly(S.expand(f),x,p); r=0
    for (a,b),c in f.terms():
        if a%2 or b%2: continue
        r+=c*S.gamma(S.Rational(a+1,2))*S.gamma(S.Rational(b+1,2))/S.gamma(S.Rational(a+b,2)+1)/S.pi*t**((a+b)//2)
    return S.simplify(r)
for n in range(4):
    k=lambda u:u**n
    K=rho**(n+1)/(n+1); f=-K+2*p*S.integrate(S.expand(k(x**2+s**2)),(s,0,p))
    print(n,'mean',mean(f),'op',S.simplify(M(f)-(2*nu*rho**n-2*al*nu**2*K)), 'volt',S.simplify(mean(x**(2*n)*e)-((1-al+al*t)*mean(x**(2*n)) - al*S.integrate(mean(x**(2*n)),(t,0,t)))))
import mpmath as mp
mp.mp.dps=25
def gmean(mu,a1,a2):
    cp=(a1**-.5+a2**-.5)/2; cm=(a1**-.5-a2**-.5)/2; k=cm/cp
    # solve G''+mu^2 G=|W|^{2-mu} in omega by Fourier, mean over tau
    n=512; D=cp**2-cm**2
    om=[2*mp.pi*i/n for i in range(n)]
    # |W|^2 as function of omega on R=1: 1/(a1 cos^2+a2 sin^2)
    W2=[1/(a1*mp.cos(o)**2+a2*mp.sin(o)**2) for o in om]
    rhs=[w**((2-mu)/2) for w in W2]
    c={m:sum(rhs[i]*mp.expjpi(-2*mp.mpf(m*i)/n) for i in range(n))/n for m in range(-60,61,2)}
    G=[sum(c[m]/(mu*mu-m*m)*mp.expjpi(2*mp.mpf(m*i)/n) for m in c) for i in range(n)]
    return sum(G[i]*W2[i]**(mu/2)*W2[i]/D for i in range(n))/n , D/mu**2
print(gmean(mp.mpc(1.3,.7),mp.mpf(1),mp.mpf(3)))
EOF
timeout 110 $PY -I runs/lem.py

description:
Start better-resolved flow runs in background and check the lemma identities symbolically

timeout:
115000
````

### TOOL RESULT  2026-12-26T08:37:27

````
Exit code 1
Sat Dec 26 08:37:26 UTC 2026
[1]   Done                    setsid nohup $PY -I out/src/flows.py ${e%:*} 40 ${e#*:} runs/f/n40_${e%:*}.json 0.05,0.1 > runs/f/n40_${e%:*}.log 2>&1
[2]-  Done                    setsid nohup $PY -I out/src/flows.py ${e%:*} 40 ${e#*:} runs/f/n40_${e%:*}.json 0.05,0.1 > runs/f/n40_${e%:*}.log 2>&1
[3]+  Done                    setsid nohup $PY -I out/src/flows.py ${e%:*} 40 ${e#*:} runs/f/n40_${e%:*}.json 0.05,0.1 > runs/f/n40_${e%:*}.log 2>&1
Traceback (most recent call last):
  File "/WORK/runs/lem.py", line 1, in <module>
    import sympy as S
ModuleNotFoundError: No module named 'sympy'
````

### TOOL CALL Bash  2026-12-26T08:37:30

````
command:
cd /WORK; tail -n 3 runs/f/n40_*.log; for q in python3 /TOOLS/python3; do for m in numpy scipy sympy mpmath; do $q -I -c "import $m;print('$q','$m',$m.__version__)" 2>&1 | tail -1; done; done

description:
Look at the failed run logs and available packages
````

### TOOL RESULT  2026-12-26T08:37:31

````
==> runs/f/n40_0.2.log <==

==> runs/f/n40_0.3.log <==

==> runs/f/n40_0.5.log <==
python3 numpy 2.3.4
python3 scipy 1.16.3
python3 sympy 1.14.0
python3 mpmath 1.4.1
/TOOLS/python3 numpy 2.5.5
/TOOLS/python3 scipy 1.18.1
ModuleNotFoundError: No module named 'sympy'
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2026-12-26T08:37:35

````
command:
cd /WORK; pgrep -af "flows.py" | head; timeout 100 python3 -I runs/lem.py; tail -n 3 runs/f/n40_*.log

description:
Confirm runs are alive and run the symbolic lemma checks

timeout:
110000
````

### TOOL RESULT  2026-12-26T08:37:37

````
3478664 /TOOLS/python3 -I out/src/flows.py 0.2 40 0.59 runs/f/n40_0.2.json 0.05,0.1
3478665 /TOOLS/python3 -I out/src/flows.py 0.3 40 0.634 runs/f/n40_0.3.json 0.05,0.1
3478666 /TOOLS/python3 -I out/src/flows.py 0.5 40 0.72 runs/f/n40_0.5.json 0.05,0.1
jac 0 psiY 0 psiYY 0
kernel 0 odd test 0
0 mean 0 op 0 volt 0
1 mean 0 op 0 volt 0
2 mean 0 op 0 volt 0
3 mean 0 op 0 volt 0
(mpc(real='0.1457832512051912688529202801', imag='-0.221104597661206718556130142'), mpc(real='0.1457832512051912688529202575', imag='-0.2211045976612067185561301485'))
==> runs/f/n40_0.2.log <==
sym 0.2 40 0.59 res 3.8e-10 max 6.7e-09

==> runs/f/n40_0.3.log <==
sym 0.3 40 0.634 res 1.5e-09 max 2.5e-08

==> runs/f/n40_0.5.log <==
sym 0.5 40 0.72 res 1.5e-08 max 1.7e-07
````

### TOOL CALL Bash  2026-12-26T08:37:42

````
command:
cd /WORK; T=/TOOLS/read_paper.py; python3 -I $T 2203.17221 --lines 1303-1360 | cut -c1-420; python3 -I $T 2203.17221 --lines 1370-1398 | cut -c1-500; cat out/sources.md | cut -c1-300; ls dl/*; python3 -c "
import json;d=json.load(open('input/problem.json'));print(json.dumps(d)[:2200])"

description:
Verify the quoted open question and definitions in the survey
````

### TOOL RESULT  2026-12-26T08:37:42

````
1303: Figure 11 . A fluid “clock" which is right at least twice a day: isochronal flow with period $T=12$ hrs. Clock hands are made of Lagrangian particles seen at the different times.
 1304: 
 1305: The assumption of the Lagrangian flowmap being non-periodic is not always necessary. For example, the trivial solution has periodic flowmap but is clearly is unstable in the sense of Theorem 3.18 . We call those velocity fields with periodic flowmaps isochronal:
 1306: 
 1307: ###### Definition 3.19 .
 1308: 
 1309: We say that a Hamiltonian $\psi:M\to\mathbb{R}$ or its corresponding Hamiltonian vector field $u=\nabla^{\perp}\psi:M\to\mathbb{R}^{2}$ is isochronal if the flowmap $\Phi_{t}$ it generates via $\dot{\Phi}_{t}=u\circ\Phi_{t}$ is time periodic.
 1310: 
 1311: An interesting family of isochronal flows are elliptical vortices with constant vorticity, see [ 167 ] .
 1312: Specifically, let $M$ be an elliptical vessel with major axis $a>0$ and minor axis $b>0$. This family is defined by the streamfunctions
 1313: 
 1314: (99)
 1315: 
 1316: $\psi(x_{1},x_{2})=\frac{1}{2}\left(\left(\frac{x_{1}}{a}\right)^{2}+\left(\frac{x_{2}}{b}\right)^{2}\right)$
 1317: 
 1318: which correspond to Euler solutions having constant vorticity
 1319: $\Delta\psi={(a^{2}+b^{2})}/{a^{2}b^{2}}$. One member of this family is the radial solid-body rotation vortex discussed in Remark 2.4 . Having constant vorticity, these steady states are stable in $L^{\infty}$.
 1320: The travel time ( 52 ) $\mu(c)=2\pi ab$ along each streamline $\{\psi=c\}$ is manifestly independent of $c$ and thus these flows are isochronal.
 1321: 
 1322: Although Theorem 3.18 does not directly apply, it can be shown that members of the family of elliptical vortices are not isolated (see Definition 3.2 ) from non-isochronal steady states in the $C^{\alpha}$ topology on vorticity [ 167 ] . As such, they too are nonlinearly unstable. It seems reasonble to conjecture that all steady states are unstable in $C^{\alpha}$.
 1323: A natural starting point for addressing this question would be to characterize Euler flows having this isochronal property. In certain cases, this can easily accomplished
 1324: 
 1325: ###### Lemma 3.20 .
 1326: 
 1327: Let $M=\{x\ :\ |x|\leq 1\}$ be the disk. There exists a unique smooth isochronal Euler flow (up to scaling), corresponding to solid body rotation.
 1328: 
 1329: ###### Proof.
 1330: 
 1331: If $\psi:M\to\mathbb{R}$ is an isochronal streamfunction for a Hamiltonian vector field on $\overline{M}$, then it possesses exactly one critical point (otherwise, there will be a curve along which the velocity $u=\nabla^{\perp}\psi$ vanishes, and so the period would need to be zero making $u$ is everywhere trivial). Being a stationary solution of Euler imposes $\nabla^{\perp}\psi\cdot\nabla\Delta\psi=0$ in $M
 1332: 
 1333: (100)
 1334: 
 1335: $\displaystyle\Delta\psi$
 1336: $\displaystyle=F(\psi),\qquad\text{in}\ M,$
 1337: 
 1338: (101)
 1339: 
 1340: $\displaystyle\psi$
 1341: $\displaystyle=0,\qquad\ \ \ \ \ \text{on}\ \partial M.$
 1342: 
 1343: See e.g. Lemma 5 of [ 47 ] . Clearly $\psi$ cannot change sign in $M$ (it otherwise would contradict $\psi$ having a unique critical point). It follows from the symmetry results of Gidas-Ni-Nirenberg [ 97 ] that $\psi$ is radially symmetric $\psi=\psi(|x|)$. The only (up to scaling) circular isochronal flow is solid body rotation $\psi(|x|)=\frac{1}{2}|x|^{2}$.
 1344: ∎
 1345: 
 1346: In light of Lemma 3.22 , since the isochronal flow is nearby (in any topology) circular solutions which are not isochronal, we have:
 1347: 
 1348: ###### Corollary 3.21 .
 1349: 
 1350: All steady Euler solutions on the disk are unstable in $C^{1,\alpha}$.
 1351: 
 1352: Yudovich conjectured that the elliptical family, of which solid body rotation is a member, are the unique isochronal Euler solutions having constant vorticity [ 223 ] . However, preliminary computations of ours based on expanding the analytic Euler solutions 
[... 7699 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-26T08:37:43

````
query:
isochronal steady Euler flow nonuniqueness bounded planar domain two isochronal flows same vessel bifurcation

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T08:37:44

````
query:
Dirichlet energy critical points rearrangement orbit area-preserving diffeomorphisms non-uniqueness symmetry breaking two-lobed domain "isochronal" github.io OR zenodo preprint 2026

mode:
standard
````

### TOOL RESULT  2026-12-26T08:37:48

````
Web search results for query: "isochronal steady Euler flow nonuniqueness bounded planar domain two isochronal flows same vessel bifurcation"

Links: [{"title":"Local uniqueness of vortices for 2D steady Euler flow in a bounded domain","url":"https://arxiv.org/pdf/2004.13512"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2307.00197v2"},{"title":"On the rigidity of the 2D incompressible Euler equations","url":"https://arxiv.org/html/2307.00197v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2601.08647"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.08647"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2307.00197v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2004.13512v1"},{"title":"Uniqueness for the 2-D Euler equations on domains with corners","url":"https://arxiv.org/pdf/1307.0622"},{"title":"Steady vortex flows of perturbation type in a planar bounded domain","url":"https://arxiv.org/pdf/1910.06550"},{"title":"Euler Equations on General Planar Domains","url":"https://arxiv.org/pdf/2002.05092"}]

The search didn't turn up any paper on isochronal steady Euler flows or on two such flows in the same vessel. The results cover nearby topics, though.

- **Nonuniqueness and selection:** A 2026 paper by Gui, Xie and Xu says the 2D Euler system admits many steady solutions. It uses the vanishing viscosity limit of the steady Navier-Stokes system to pick out which are physically realizable (arXiv 2601.08647).
- **Rigidity in bounded domains:** Wang and Zhan show that steady Euler flows in a disk with exactly one interior stagnation point and tangential boundary conditions must be circular flows (arXiv 2307.00197).
- **Vortex solutions:** Cao, Yan, Yu and Zou study the steady planar Euler flow in a bounded simply connected domain, where the vortex function is f = t_+^p with p > 0, and they address local uniqueness of vortices (arXiv 2004.13512).
- **Steady vortex flows:** Cao, Wang and Zhan construct families of steady Euler flows with small circulation in a planar bounded domain (arXiv 1910.06550).

If you're after isochronal flows specifically, a more targeted search on "isochronal" with "Euler" or "vortex" might find the source.


````

### TOOL RESULT  2026-12-26T08:37:50

````
Web search results for query: "Dirichlet energy critical points rearrangement orbit area-preserving diffeomorphisms non-uniqueness symmetry breaking two-lobed domain "isochronal" github.io OR zenodo preprint 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2605.13033"},{"title":"Least energy nodal solutions of Hamiltonian elliptic systems with Neumann boundary conditions","url":"https://arxiv.org/pdf/1706.08391"},{"title":"Antisymmetry of solutions for some weighted elliptic problems","url":"https://arxiv.org/pdf/1709.07656"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s00205-021-01699-4"},{"title":"Schwarz Symmetrization Can Increase a Nonlocal Thereshold Energy","url":"https://arxiv.org/pdf/2608.12855"},{"title":"worktribe.com","url":"https://nottingham-repository.worktribe.com/output/868189"},{"title":"Mathematics > Analysis of PDEs","url":"https://www.arxiv.org/abs/2012.10132"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2012.10132v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.10132v1"},{"title":"A maximal energy pointset configuration problem","url":"https://arxiv.org/pdf/1806.07225"}]

I ran one search and didn't find a source matching the full combination of terms. No result mentions two-lobed domains, isochronal or orbit-preserving maps, or a github.io or Zenodo page. The closest hits:

- **Prescribed Jacobian, non-symmetric minimisers:** A 2020 arXiv paper by Guerra, Lindberg and coauthors shows that even if we prescribe the maps to be the identity on the boundary of a ball we show that the minimisers need not be symmetric. This is the closest match to the non-uniqueness and symmetry-breaking theme, and it is about area-prescribed maps rather than rearrangements of a domain.
- **Symmetry breaking via rearrangement:** A Neumann-problem paper on Hamiltonian elliptic systems (arXiv 1706.08391) uses one-dimensional rearrangement arguments to prove that certain solutions are not radial, and notes that many results relying on symmetrizations fail in these settings.
- **Rearrangement optimisation with symmetry:** A rearrangement optimisation paper by Liu and Emamizadeh (Dirichlet and Robin problems) addresses symmetry of optimal solutions, but its abstract is short and doesn't cover the two-lobed setting.
- **Dirichlet energy critical points in 2026:** The only 2026 hit is an arXiv paper by Rafael López on separable surfaces that are critical points of the Dirichlet energy. It is a differential-geometry paper, so it probably isn't the target.

If you're looking for the specific preprint, try searching for the author's name, or for "prescribed Jacobian" or "area-preserving" together with "two-lobed" on arXiv directly. The github.io and Zenodo pages may not be indexed by this search tool.


````

### TOOL CALL Bash  2026-12-26T08:43:11

````
command:
cd /WORK; cat > out/proof.md <<'EOF'
# Two (in fact three) isochronal steady Euler flows in one vessel

## 0. Statement

For $0<\varepsilon\le 1$ and $1/4\le\alpha\le 3/5$ let $M_{\alpha,\varepsilon}$ be the region inside the curve

$$\theta\mapsto\Big(\cos\theta,\ \varepsilon\big(\sin\theta-\tfrac{2\alpha}{3}\sin^3\theta\big)\Big).$$

Equivalently $|y|<\varepsilon\big(\sqrt{1-x^2}-\tfrac{2\alpha}{3}(1-x^2)^{3/2}\big)$ and $|x|<1$. The curve is closed, simple and real analytic. Its velocity is $(-\sin\theta,\varepsilon\cos\theta(1-2\alpha\sin^2\theta))$. This is nonzero, because $\sin\theta=0$ forces $\cos\theta=\pm1$ and then the second entry is $\pm\varepsilon$. So $M_{\alpha,\varepsilon}$ is a smooth bounded simply connected vessel, symmetric under $x\to-x$ and $y\to-y$. It has one hump on top for $\alpha\le 1/2$ and two humps for $\alpha>1/2$.

**Theorem.** There is $\delta_*>0$ such that for every $\delta\in(0,\delta_*]$ there is $\varepsilon(\delta)>0$ with the following property. For every $\varepsilon\in(0,\varepsilon(\delta))$ there is $\alpha\in(1/2-\delta,1/2+\delta)$ such that $M_{\alpha,\varepsilon}$ carries three isochronal steady Euler flows, smooth up to the wall, no two of which are constant multiples of one another. One is symmetric under $x\to-x$. The other two are not, and they are mirror images of each other.

So the answer to the question is yes, two such flows can exist. Open Question 4 of Drivas and Elgindi (arXiv:2203.17221), "For each simply connected domain $M\subset\mathbb{R}^2$, is there at most one (modulo scaling) smooth isochronal flow?", has the answer no.

The number $\varepsilon(\delta)$ is not computed. The proof is by hand. No step uses numerical evidence.

**Plan.** Section 1 turns the problem into one for the stream function. Section 2 gives an explicit flow in the limit $\varepsilon\to0$, and Section 3 corrects it to every order in $\varepsilon^2$. Section 4 proves the coercivity estimates. Sections 5 and 6 set up unknowns and linear theory. Section 7 gives exact symmetric flows. Section 8 proves smoothness. Section 9 shows that the lowest odd eigenvalue of the linearised operator changes sign and that off-centre flows branch off.

**Conventions.** $C$ denotes a constant that may change from line to line. "Polynomially bounded" means bounded by $C\varepsilon^{-K}$ with $C,K$ independent of $\varepsilon$ and $\alpha$. A function is even-even if it is even in $x$ and even in the second variable. $\langle f\rangle(R)=\frac1{2\pi}\int_0^{2\pi}f(R\cos\tau,R\sin\tau)\,d\tau$ is the circle mean. "Zero mean" means $\langle f\rangle=0$ for (almost) every $R$.

## 1. Reduction to the stream function

**Lemma 1.** Let $M$ be a smooth bounded simply connected vessel and $\psi\in C^\infty(\bar M)$ with $\psi=0$ on $\partial M$, $\psi>0$ in $M$, exactly one critical point in $\bar M$, a nondegenerate maximum. Suppose $\Delta\psi=F(\psi)$ for some function $F$, and $|\{\psi>s\}|=|M|(1-s/I)$ for $0\le s\le I=\max\psi$. Then $u=\nabla^\perp\psi$ is a smooth nonzero steady Euler flow tangent to the wall, and it is isochronal with period $T=|M|/I$.

*Proof.* $u$ is divergence free and tangent to the wall. The curl of $u\cdot\nabla u$ is $u\cdot\nabla\Delta\psi=\nabla^\perp\psi\cdot\nabla F(\psi)=0$. (Away from the critical point $F$ is smooth, and at the critical point $u=0$.) As $M$ is simply connected, $u\cdot\nabla u=-\nabla P$. For $0\le s<I$ the level set $\{\psi=s\}$ is one closed curve without critical points, so it is one periodic orbit. Its period is $\oint d\ell/|\nabla\psi|=-\frac{d}{ds}|\{\psi>s\}|=|M|/I$. The critical point is fixed. So the particle map at time $T$ is the identity. $\square$

## 2. The limit flow

Put $\rho=x^2+p^2$, $q=1-\rho$ and let $D=\{\rho<1\}$. Define

$$Y_\alpha(x,p)=(1-\alpha+\alpha x^2)p+\tfrac{\alpha}{3}p^3,\qquad j=\partial_pY_\alpha=1-\alpha+\alpha\rho=1-\alpha q,\qquad \nu=1/j .$$

For $\alpha\le3/5$ we have $j\ge 2/5$ for all $(x,p)$. So $(x,p)\mapsto(x,Y_\alpha)$ is an analytic diffeomorphism from $\bar D$ onto a closed region $\bar D'_\alpha$. At $\rho=1$ we get $Y_\alpha=p-\frac{2\alpha}3p^3$, so $M_{\alpha,\varepsilon}=\{(x,\varepsilon Y):(x,Y)\in D'_\alpha\}$. Below we use the coordinates $(x,Y)$ with $y=\varepsilon Y$, and $(x,p)$ as a chart for them. $\partial_Y$ and $\partial_x$ are taken in the coordinates $(x,Y)$, so $\partial_Y=\nu\partial_p$.

**Lemma 2.** Let $\psi_0=q-\alpha q^2/2$ and $I_1=1-\alpha/2$. Then $\partial_Y\psi_0=-2p$ and $\partial_Y^2\psi_0=-2/j=F_0(\psi_0)$ with $F_0$ smooth near $[0,I_1]$. Moreover $|\{\psi_0>s\}|=\pi(I_1-s)$ in the measure $dx\,dY$, and $F_0'(\psi_0)=-2\alpha/j^3$.

*Proof.* $\partial_p\psi_0=(1-\alpha q)(-2p)=-2pj$. Divide by $j$. Then $\partial_Y(-2p)=-2/j$. As $\psi_0$ is strictly increasing in $q$ with $d\psi_0/dq=j>0$, $-2/j$ is a smooth function of $\psi_0$. Its derivative is $\nu\frac{d}{dq}(-2(1-\alpha q)^{-1})=-2\alpha\nu^3$. The area of $\{\rho<\rho_0\}$ is $\pi\int_0^{\rho_0}j\,d\rho$, and $d\psi_0/d\rho=-j$. $\square$

The equation $\Delta\psi=F(\psi)$ in $M_{\alpha,\varepsilon}$ reads $\partial_Y^2\psi+\varepsilon^2\partial_x^2\psi=\varepsilon^2F(\psi)$. At $\varepsilon=0$ it is solved by $\psi_0$. The linearisation of $\partial_Y^2\psi-F_0(\psi)$ at $\psi_0$ is

$$\mathcal L\varphi=\partial_Y^2\varphi+2\alpha\nu^3\varphi=\nu\big[\partial_p(\nu\,\partial_p\varphi)+2\alpha\nu^2\varphi\big].\tag{2.1}$$

As $dx\,dY=j\,dx\,dp$, for $\varphi=0$ on $\partial D$ we have $-\int\varphi\mathcal L\varphi\,dx\,dY=\mathcal B_\alpha(\varphi)$ with

$$\mathcal B_\alpha(\varphi)=\int_D\big(\nu\varphi_p^2-2\alpha\nu^2\varphi^2\big)\,dx\,dp.\tag{2.2}$$

## 3. Approximate flows to every order

Smooth even-even functions on a neighbourhood of $\bar D$ are the smooth functions of $(x^2,p^2)$ (Whitney's theorem on even functions). On $C^\infty([0,1])$ define

$$(\mathcal Au)(t)=\frac1{2\pi}\int_0^{2\pi}u(t\cos^2\tau)\,d\tau,\qquad(\mathcal B\kappa)(t)=\int_0^1\kappa(t(1-s^2))\,ds .$$

(The letter $\mathcal B$ without index is used only in this section.) On monomials, $\mathcal At^n=c_nt^n$ with $c_n=\binom{2n}n4^{-n}$ and $\mathcal Bt^n=d_nt^n$ with $d_n=\int_0^1(1-s^2)^nds$, and $c_nd_n=1/(2n+1)$. So $(1+2t\frac d{dt})\mathcal A\mathcal B=\mathcal A\mathcal B(1+2t\frac d{dt})=1$ on polynomials, and $\mathcal A,\mathcal B$ and $t\frac{d}{dt}$ commute. All these operators are continuous on $C^\infty([0,1])$ and polynomials are dense, so $\mathcal A$ and $\mathcal B$ are bijective on $C^\infty([0,1])$ with inverses $(1+2t\frac d{dt})\mathcal B$ and $(1+2t\frac d{dt})\mathcal A$.

**Lemma 3.** Let $f$ be smooth and even-even near $\bar D$, and $m\in C^\infty([0,1])$ with $m(1)=0$. There are a smooth even-even $\varphi$ on $\bar D$ and $G\in C^\infty([0,1])$ with

$$\mathcal L\varphi=f+G(\rho),\qquad\langle\varphi\rangle=m(\rho),\qquad\varphi=0\ \text{on}\ \partial D .$$

The construction is linear in $(f,m)$, continuous in the $C^\infty$ topology, and smooth in $\alpha\in[1/4,3/5]$.

*Proof.* *Step 1.* Extend $f$ smoothly and evenly to $[-1,1]^2$ and solve $\mathcal L\varphi_a=f$ there as an ordinary differential equation in $p$ with $\varphi_a=\partial_p\varphi_a=0$ at $p=0$. As $j\geq 2/5$ on the square, $\varphi_a$ is smooth, and it is even-even. It remains to find $\varphi'=\varphi-\varphi_a$ with $\mathcal L\varphi'=G$, $\langle\varphi'\rangle=m':=m-\langle\varphi_a\rangle$ and $\varphi'=-\varphi_a$ on $\partial D$. Note that $m'(1)=-\langle\varphi_a\rangle(1)$.

*Step 2 (correct the mean).* Let $\bar e=1-\alpha+\alpha x^2-\alpha p^2$. A direct computation gives $\nu\bar e_p=-2\alpha p\nu$ and $\partial_p(-2\alpha p\nu)=-2\alpha\nu+4\alpha^2p^2\nu^2=-2\alpha\nu^2(j-2\alpha p^2)=-2\alpha\nu^2\bar e$. So $\mathcal L(a(x)\bar e)=0$ for every function $a$. Let $a(x)=u(x^2)$ and $m_0=\langle a\rangle=\mathcal Au$. On monomials $u=t^n$ we have $\bar e=1-\alpha-\alpha\rho+2\alpha x^2$ and $c_{n+1}=c_n\frac{2n+1}{2n+2}$, so

$$\langle x^{2n}\bar e\rangle=c_n\Big[(1-\alpha)\rho^n+\alpha\tfrac n{n+1}\rho^{n+1}\Big],\quad\text{hence}\quad\langle a\bar e\rangle=j\,m_0-\alpha\int_0^\rho m_0 .$$

The second formula holds for all $u\in C^\infty$ by density. With $\mathcal M=\int_0^\rho m_0$ and $j'=\alpha$, the equation $\langle a\bar e\rangle=m'$ is $j\mathcal M'-\alpha\mathcal M=m'$, that is $j^2(\mathcal M/j)'=m'$. It is solved by $\mathcal M=j\int_0^\rho m'/j^2$. Take $m_0=\mathcal M'$ and $u=\mathcal A^{-1}m_0$. Now $\varphi''=\varphi'-a\bar e$ must satisfy $\mathcal L\varphi''=G$, $\langle\varphi''\rangle=0$ and $\varphi''=b$ on $\partial D$, where $b=-\varphi_a-a\bar e$ on $\partial D$. By Step 1, $b$ is a smooth function of $p^2$ on $\partial D$ (put $x^2=1-p^2$). Its circle mean is $\langle b\rangle=m'(1)-m'(1)=0$.

*Step 3 (correct the wall values).* For $k\in C^\infty([0,1])$ let

$$\varphi_k=-\mathcal K(\rho)+2p\int_0^pk(x^2+r^2)\,dr,\qquad\mathcal K(\rho)=\int_0^\rho k .$$

Then $\partial_p\varphi_k=2\int_0^pk(x^2+r^2)dr$ and, with $\partial_p\nu=-2\alpha p\nu^2$, $\partial_p(\nu\partial_p\varphi_k)+2\alpha\nu^2\varphi_k=2\nu k-2\alpha\nu^2\mathcal K$. This is a function of $\rho$, so $\mathcal L\varphi_k=G(\rho)$. The mean of $\varphi_k$ is zero. Indeed let $w=\int_0^pk(x^2+r^2)dr$. By the divergence theorem on the disc of radius $R$, $\int_0^{2\pi}p\,w\,d\tau=\int_{\{\rho<R^2\}}\partial_pw\,dx\,dp=\int_{\{\rho<R^2\}}k=\pi\mathcal K(R^2)$, so $\langle2pw\rangle=\mathcal K$. On $\partial D$, with $k(s)=\kappa(1-s)$ and $t=p^2$,

$$\varphi_k=-\mathcal K(1)+2p\int_0^p\kappa(p^2-r^2)\,dr=-\mathcal K(1)+2t\,(\mathcal B\kappa)(t).$$

Write $b=b(0)+t\,b_1(t)$ with $b_1$ smooth, and choose $\kappa=\frac12\mathcal B^{-1}b_1$. Then $\varphi_k-b$ is constant on $\partial D$. Both have circle mean zero, so the constant is zero. Take $\varphi''=\varphi_k$. All steps are linear, continuous, and smooth in $\alpha$. $\square$

**Proposition 4.** For every integer $J\ge0$ there are $\varepsilon_J>0$ and a family of even-even functions $\psi_{app}=\psi_{app}(\alpha,\varepsilon)$ on $\bar D'_\alpha$, smooth jointly in all variables for $\alpha\in[1/4,3/5]$ and $\varepsilon\in[0,\varepsilon_J]$, such that
(a) $\psi_{app}=\psi_0$ at $\varepsilon=0$, $\psi_{app}=0$ on the wall, $\psi_{app}>0$ inside, and the centre is the only critical point, a nondegenerate maximum,
(b) $|\{\psi_{app}>s\}|=\pi(I_1-s)$ for $0\le s\le I_1$, in the measure $dx\,dY$,
(c) $\partial_Y^2\psi_{app}+\varepsilon^2\partial_x^2\psi_{app}=G_{app}(\psi_{app})+\varepsilon^{2J+2}r$, where $G_{app}$ is smooth near $[0,I_1]$, $G_{app}-F_0=O(\varepsilon^2)$ in $C^1$, and $r$ is smooth jointly in all variables.

*Proof.* First a remark on area functions. Let $\psi$ be a smooth family of functions close to $\psi_0$, with parameter $\lambda$. By the Morse lemma with parameters, $\psi=\max\psi-|\Xi|^2$ near its maximum with a smooth chart $\Xi$. So for small $v$ the area of $\{\psi>\max\psi-v\}$ is $\int_{|\xi|^2<v}\mathcal J(\xi,\lambda)d\xi$ with $\mathcal J$ smooth. The circle means of $\mathcal J$ are smooth functions of $|\xi|^2$, so this area is smooth in $(v,\lambda)$ for $v\ge0$. Away from the maximum smoothness follows from the implicit function theorem. We extend this function smoothly to slightly negative $v$ by Seeley's extension operator.

We construct by induction $\psi^{(i)}=\psi_0+\varepsilon^2\varphi_1+\dots+\varepsilon^{2i}\varphi_i$ and $F^{(i)}=F_0+\varepsilon^2G_1+\dots+\varepsilon^{2i}G_i$, with $\varphi_l$ smooth, even-even and zero on $\partial D$, such that

$$\partial_Y^2\psi^{(i)}+\varepsilon^2\partial_x^2\psi^{(i)}-F^{(i)}(\psi^{(i)})=\varepsilon^{2i+2}(f_i+O(\varepsilon^2)),\qquad |\{\psi^{(i)}>s\}|=\pi(I_1-s)+\varepsilon^{2i+2}(m_i(s)+O(\varepsilon^2)),$$

in the $C^\infty$ sense, with $f_i$ smooth even-even. For $i=0$ this is Lemma 2, with $f_0=\partial_x^2\psi_0$ and $m_0=0$. (The vector field $\partial_x$ at fixed $Y$ is $\partial_x-\nu(\partial_xY_\alpha)\partial_p$, so it is smooth and $\partial_x^2$ keeps parity.) As $\psi^{(i)}=0$ on the wall, the area at $s=0$ is exactly $\pi I_1$, so $m_i=0$ at $s=0$. Adding $\varepsilon^{2i+2}\varphi_{i+1}$ and $\varepsilon^{2i+2}G_{i+1}$ changes the coefficients of $\varepsilon^{2i+2}$ to $f_i+\mathcal L\varphi_{i+1}-G_{i+1}(\psi_0)$ and to $m_i+\pi\langle\varphi_{i+1}\rangle$. The second statement is the first variation of area $\oint\varphi\,d\ell/|\nabla\psi_0|$. Its measure on the circle is $\pi\frac{d\tau}{2\pi}$, because $dx\,dY=j\,dx\,dp$ and $\psi_0$ depends only on $\rho$ with $d\psi_0=-j\,d\rho$. For $s<I_1$ the extension of the area function plays no role when $\varepsilon$ is small, and $s=I_1$ follows by continuity. Both coefficients vanish if we choose $\varphi_{i+1},G_{i+1}$ by Lemma 3 with $f=-f_i$ and $m=-m_i/\pi$, viewed as a function of $\rho$. This closes the induction.

Finally let $g(s)=I_1-\frac1\pi|\{\psi^{(J)}>s\}|$ (extended as above) and $\psi_{app}=g(\psi^{(J)})$. Then $g(0)=0$ and $g-\mathrm{id}=O(\varepsilon^{2J+2})$ in $C^\infty$. Since $|\{\psi_{app}>g(s)\}|=|\{\psi^{(J)}>s\}|=\pi(I_1-g(s))$, (b) holds. (c) holds with $G_{app}=F^{(J)}$, because composing with $g$ changes every term by $O(\varepsilon^{2J+2})$. (a) holds for small $\varepsilon$, since $\psi_0$ has these properties and they are stable. $\square$

## 4. Coercivity

**Lemma 5 (trace identity).** Let $0<r_0\le1$. Let $\varphi$ be even-even on $D_{r_0}=\{\rho<r_0^2\}$ with $\varphi,\varphi_p\in L^2(D_{r_0})$ and zero circle means. Then for almost every $X\in(0,r_0)$, with $s=\sqrt{X^2-x^2}$,

$$\varphi(X,0)=-\frac2\pi\int_0^X\int_0^{\pi/2}\varphi_p(x,s\sin\beta)\,\sin\beta\,\frac Xs\,d\beta\,dx,\qquad \|\varphi(\cdot,0)\|_{L^2(0,r_0)}^2\le \frac{\pi r_0}{2}\,\|\varphi_p\|^2_{L^2(D_{r_0}\cap\{x,p>0\})}.$$

*Proof.* Multiply $0=\frac2\pi\int_0^R\varphi(x,\sqrt{R^2-x^2})\frac{dx}{\sqrt{R^2-x^2}}$ by $R/\sqrt{X^2-R^2}$ and integrate over $0<R<X$. For fixed $x$ substitute $\sqrt{R^2-x^2}=s\sin\beta$. Then $R\,dR=s^2\sin\beta\cos\beta\,d\beta$ and $\sqrt{X^2-R^2}=s\cos\beta$. This gives

$$\int_0^X\int_0^{\pi/2}\varphi(x,s\sin\beta)\,d\beta\,dx=0\qquad\text{for all }X<r_0.\tag{4.1}$$

Let $g(X)$ be the double integral on the right side of the claim, without the factor $-2/\pi$. For $h\ge0$ in $L^2(0,r_0)$ and fixed $\beta$ substitute $p=s\sin\beta$, so $dp=\sin\beta\frac Xs\,dX$ and $X^2=x^2+p^2/\sin^2\beta$. By Fubini and Cauchy-Schwarz,

$$\int_0^{r_0}h\,|g|\,dX\le\int_0^{\pi/2}\!\!\iint|\varphi_p(x,p)|\,h\Big(\sqrt{x^2+\tfrac{p^2}{\sin^2\beta}}\Big)dx\,dp\,d\beta\le\|\varphi_p\|\int_0^{\pi/2}\Big(\sin\beta\,\frac\pi2\int_0^{r_0}h^2X\,dX\Big)^{1/2}d\beta .$$

The integrals run over the quarter disc of radius $r_0$, because $x^2+p^2\le X^2$. As $\int_0^{\pi/2}\sqrt{\sin\beta}\,d\beta\le\pi/2$, we get $\|g\|\le\frac\pi2\sqrt{\pi r_0/2}\,\|\varphi_p\|$. The same substitution without absolute values gives $\int_0^{X'}g\,dX=\int_0^{X'}\int_0^{\pi/2}\int_0^{s'\sin\beta}\varphi_p(x,p)\,dp\,d\beta\,dx$ with $s'=\sqrt{X'^2-x^2}$. Insert $\varphi(x,p)=\varphi(x,0)+\int_0^p\varphi_p$ in (4.1). The result is $\frac\pi2\int_0^{X'}\varphi(x,0)dx+\int_0^{X'}g\,dX=0$ for all $X'$. Differentiate. $\square$

For fixed $x$ put $l=\sqrt{1-x^2}$ and, for $f\in H^1_0(-l,l)$, $Q_x(f)=\int_{-l}^l(\nu f_p^2-2\alpha\nu^2f^2)dp$. So $\mathcal B_\alpha(\varphi)=\int Q_x(\varphi(x,\cdot))dx$. On the wall $p^2=1-x^2$ we have

$$\bar e=1-2\alpha+2\alpha x^2=1-2\alpha(1-x^2).\tag{4.2}$$

If $\bar e>0$ on $[-l,l]$, write $f=\bar e\zeta$. As $\partial_p(\nu\bar e_p)=-2\alpha\nu^2\bar e$, we get $Q_x(f)=\int\nu\bar e^2\zeta_p^2\,dp$, so $Q_x$ is positive definite. $\bar e$ is smallest at the ends of the section, so this applies whenever (4.2) is positive.

**Lemma 6.** There are $\delta_*\in(0,1/10]$ and $c_0>0$ such that for $|\alpha-1/2|\le\delta_*$ and every even-even $\varphi$ with $\varphi,\varphi_p\in L^2(D)$, zero circle means and $\varphi(x,\cdot)\in H_0^1(-l,l)$ for almost every $x$,
$$\mathcal B_\alpha(\varphi)\ge c_0\int_D(\varphi_p^2+\varphi^2)\,dx\,dp .$$

*Proof.* $|\mathcal B_\alpha(\varphi)-\mathcal B_{1/2}(\varphi)|\le C|\alpha-\frac12|\int(\varphi_p^2+\varphi^2)$, so it suffices to treat $\alpha=1/2$. Suppose the claim fails. Then there are $\varphi_n$ with $\int(\varphi_{n,p}^2+\varphi_n^2)=1$ and $\limsup\mathcal B_{1/2}(\varphi_n)\le0$. By (4.2) the wall value of $\bar e$ is $x^2$, so $Q_x\ge0$ for $x\neq0$.

For every $\eta>0$ there is $c(\eta)>0$ with $Q_x(f)\ge c(\eta)\int(f_p^2+f^2)$ for $|x|\ge\eta$. For $l$ small this follows from $1\le\nu\le2$ and the Poincaré inequality $\int f_p^2\ge(\pi/2l)^2\int f^2$. For the other $x$ the lowest eigenvalue of $Q_x$ is positive and continuous in $x$ on a compact set, which bounds $\int f^2$, and then $\int f_p^2\le Q_x(f)+C\int f^2$. Hence $\int_{|x|\ge\eta}(\varphi_{n,p}^2+\varphi_n^2)\to0$.

Next, there are $C$ and $\eta_0>0$ with $\int(f_p^2+f^2)\le C(Q_x(f)+f(0)^2)$ for all even $f\in H^1_0(-l,l)$ and $|x|\le\eta_0$. Otherwise there are $x_n\to0$ and $f_n$, extended by zero, with $\int(f_{n,p}^2+f_n^2)=1$, $Q_{x_n}(f_n)\to0$ and $f_n(0)\to0$ (recall $Q_x\ge0$, also at $x=0$ by continuity). A subsequence converges weakly in $H^1_0(-1,1)$ and uniformly to an even $f$ with $Q_0(f)\le0$ and $f(0)=0$. As $Q_0\ge0$, $f$ minimises $Q_0$, so $\partial_p(\nu f_p)+2\alpha\nu^2f=0$. As $f$ is even, $f_p(0)=0$, and with $f(0)=0$ this gives $f=0$. Then $\int\nu f_{n,p}^2=Q_{x_n}(f_n)+\int2\alpha\nu^2f_n^2\to0$, a contradiction.

Let $0<r_0\le\eta_0$. The last inequality and Lemma 5 on $D_{r_0}$ give
$$\int_{|x|<r_0}(\varphi_{n,p}^2+\varphi_n^2)\le C\Big(\mathcal B_{1/2}(\varphi_n)+\int_{-r_0}^{r_0}\varphi_n(x,0)^2dx\Big)\le C\mathcal B_{1/2}(\varphi_n)+C'r_0 .$$
The part $|x|\ge r_0$ tends to zero. So $1\le C'r_0+o(1)$, which is false for small $r_0$. $\square$

**Lemma 7.** (i) For each $\delta\in(0,1/4]$ there is $c(\delta)>0$ with $\mathcal B_{1/2-\delta}(\varphi)\ge c(\delta)\int(\varphi_p^2+\varphi^2)$ for all $\varphi$ with $\varphi(x,\cdot)\in H^1_0(-l,l)$, without any mean condition. (ii) For $\varphi=a(x)(1-\rho)$,
$$\mathcal B_\alpha(\varphi)=2\int_Da(x)^2\big(1-2\alpha(1-x^2)\big)\nu^2(1-\rho)\,dx\,dp .$$
So for $\alpha>1/2$ there is a smooth odd $a\ne0$ with $\mathcal B_\alpha(a(x)(1-\rho))<0$.

*Proof.* (i) By (4.2) $\bar e\ge2\delta$ on every section, and the argument for $|x|\ge\eta$ in the last proof applies to all $x$. (ii) Let $f=1-\rho$. Then $\partial_p(\nu f_p)=-2\nu+4\alpha p^2\nu^2=\nu^2(-2j+4\alpha p^2)$, and adding $2\alpha\nu^2(1-\rho)$ gives $-2\nu^2(1-\alpha+\alpha x^2-\alpha p^2-\alpha+\alpha x^2+\alpha p^2)=-2\nu^2(1-2\alpha+2\alpha x^2)$. Multiply by $-a^2f$ and integrate by parts. For the last statement take $a$ supported where $1-x^2>1/(2\alpha)$. $\square$

From now on $\delta\in(0,\delta_*]$ is fixed and $A=[\frac12-\delta,\frac12+\delta]$.

## 5. Unknowns

**Charts.** Let $\mathbb D$ be the unit disc with points $z=Re^{i\tau}=(z_1,z_2)$, and $t=\log R$. A *base chart* for a vessel $M$ is a smooth diffeomorphism $X_b:\bar{\mathbb D}\to\bar M$ with constant Jacobian determinant and $X_b(\bar z)=\overline{X_b(z)}$ (bars denote reflection in the horizontal axis). It has the function $\psi_b=I_1(1-|X_b^{-1}|^2)$.

**Lemma 8.** Let $\psi$ be smooth and even-even on a vessel symmetric in both axes, zero on the wall, with the centre as only critical point, a nondegenerate maximum of value $I_1$, and $|\{\psi>s\}|$ linear in $s$. Then there is a base chart $X$ with $\psi\circ X=I_1(1-|z|^2)$ that commutes with both reflections. It depends continuously on $\psi$ in $C^\infty$, and its $C^m$ norms and those of its inverse are bounded in terms of $C^{m'}$ norms of $\psi$, a lower bound for the Hessian at the centre and for $|\nabla\psi|$ away from it.

*Proof.* Let $H=I_1-\psi$ and let $\Phi_t$ be its Hamiltonian flow. By Lemma 1's computation all orbits have the same period $T$. On the positive horizontal axis $H(s,0)=s^2h(s^2)$ with $h>0$, so $H(s,0)=I_1R^2$ defines $s=s(R)$, a smooth odd increasing function. Put $X(Re^{i\tau})=\Phi_{T\tau/2\pi}(s(R),0)$, with the orientation chosen so that $X$ preserves orientation. This is a bijection, smooth with smooth inverse for $R>0$, and $\psi\circ X=I_1(1-R^2)$. The area element is $dH\,dt=2I_1R\,dR\,\frac T{2\pi}d\tau$, so the determinant is constant. Near $0$ let $B_t=D\Phi_t(0)$ and $\Lambda(v)=\frac1T\int_0^TB_{-t}\Phi_t(v)dt$. Then $D\Lambda(0)=1$ and $\Lambda\Phi_t=B_t\Lambda$. By the reflection symmetries $B_t=A\,\mathrm{Rot}\,A^{-1}$ with $A$ diagonal. Both reflections conjugate $\Phi_t$ to $\Phi_{-t}$, so $\Lambda$ commutes with them, and $\Lambda(s,0)=(\ell(s),0)$ with $\ell$ smooth and odd. Hence $X(z)=\Lambda^{-1}\big(AA_{11}^{-1}\frac{\ell(s(R))}Rz\big)$ near $0$. As $\ell(s(R))/R$ is a smooth even function of $R$, $X$ is smooth at $0$, and $DX(0)$ is invertible. The remaining claims are read off from the construction. $\square$

**Base chart of the approximate flow.** Apply Lemma 8 in the $(x,Y)$ plane to $\psi_{app}$, and compose with $(x,Y)\mapsto(x,\varepsilon Y)$. Call the result $X_{app}$. In $(x,Y)$ coordinates it is bounded in every $C^m$ together with its inverse, uniformly in $\alpha\in A$ and $\varepsilon\in(0,\varepsilon_J]$. In physical coordinates its norms are polynomially bounded, with exponents $K$ that do not depend on $J$.

**The unknowns.** For $c\in\mathbb R^4$ let $\Phi_c$ be the time-one map of the Hamiltonian $H_c=(1-|z|^2)^2h_c$ with $h_c=c_1z_2+c_2z_1z_2+c_3z_1+\frac{c_4}2(z_1^2-z_2^2)$ and $\dot z=(\partial_2H_c,-\partial_1H_c)$. It is an area preserving diffeomorphism of $\bar{\mathbb D}$, equal to the identity on $\partial\mathbb D$, smooth in $(c,z)$. If $c_3=c_4=0$ it commutes with $z\mapsto\bar z$. For a small function $\xi$ on $\mathbb D$ with zero circle means and $\xi=0$ at $R=1$ let $S_\xi(z)=z\sqrt{1+2\xi(z)}$. Put

$$X=X_b\circ\Phi_c\circ S_\xi,\qquad\psi\circ X=I_1(1-|z|^2).\tag{5.1}$$

If $2|\xi|+|\partial_t\xi|<1$ then $S_\xi$ is a homeomorphism of $\bar{\mathbb D}$, since $\partial_t(R^2(1+2\xi))=2R^2(1+2\xi+\partial_t\xi)>0$. So $\psi$ is well defined on $M$. The curve $\{\psi=I_1(1-R^2)\}$ is the image of the circle of radius $R$, and $X_b\circ\Phi_c$ has constant Jacobian determinant, so the enclosed area is a constant times $\int_0^{2\pi}\frac12R^2(1+2\xi)d\tau=\pi R^2$. **So the area condition of Lemma 1 holds exactly for every $\xi$ with zero mean.** Only $\Delta\psi=F(\psi)$ remains.

**Function spaces.** Let $\mathcal C=(-\infty,0]\times S^1$ with coordinates $(t,\tau)$. For $\kappa\in\mathbb R$ let $Y^m_\kappa=\{f:e^{-\kappa t}f\in H^m(\mathcal C)\}$ with the obvious norm. For $m\ge2$ and $\kappa\ge0$ we have $\|fg\|_{Y^m_{2\kappa}}\le C\|f\|_{Y^m_\kappa}\|g\|_{Y^m_\kappa}$ and $Y^m_{2\kappa}\subset Y^m_\kappa$. A *conormal symbol* is a function on $\mathcal C$ all of whose $(t,\tau)$ derivatives are bounded. Conormal symbols act on $Y^m_\kappa$ by multiplication. A smooth function on $\bar{\mathbb D}$ is a conormal symbol, and if it vanishes at $0$ it is $R$ times one. Fix $\beta=2/5$ and let

- $\mathcal X=\{(c,\xi):c\in\mathbb R^4,\ \xi\in Y^4_\beta,\ \langle\xi\rangle=0,\ \xi|_{R=1}=0\}$,
- $\mathcal Z=\{f\in Y^2_\beta:\langle f\rangle=0\}$.

**Lemma 9.** Let $E(c,\xi)=(\Delta\psi)\circ X$ for (5.1). Then $N(c,\xi)=E-\langle E\rangle$ defines a smooth map from a ball $\{|c|+\|\xi\|\le r_0\}$ of $\mathcal X$ to $\mathcal Z$. For $X_b=X_{app}$, $r_0^{-1}$ and all derivatives of $N$ on the ball are polynomially bounded. $N(c,\xi)=0$ if and only if $\Delta\psi=F(\psi)$ for some $F$. $N$ is equivariant under every reflection that commutes with $X_b$.

*Proof.* Let $g$ be the pull-back of the Euclidean metric in the coordinates $(t,\tau)$, and $\hat g=R^{-2}g$. In two dimensions $\sqrt g\,g^{ik}=\sqrt{\hat g}\,\hat g^{ik}$. With $\partial_t(\psi\circ X)=-2I_1R^2$ we get
$$E=-\frac{2I_1}{\sqrt{\hat g}}\Big[\partial_i\big(\sqrt{\hat g}\,\hat g^{it}\big)+2\sqrt{\hat g}\,\hat g^{tt}\Big].\tag{5.2}$$
Let $X'=X_b\circ\Phi_c$. As $\partial_tS_\xi$ and $\partial_\tau S_\xi$ are $R$ times smooth functions of $(\tau,\xi,\partial\xi)$, $\hat g$ is a smooth function of $(c,z,\tau,\xi,\partial_t\xi,\partial_\tau\xi)$, through $DX'$ at the point $z\sqrt{1+2\xi}$. It is bounded and uniformly positive definite for small $\xi$. For a function $B$ that is smooth in its arguments and a conormal symbol in $z$, the map $\eta\mapsto B(z,\eta)-B(z,0)$ is smooth from small balls of $Y^3_\beta$ to $Y^3_\beta$, by Taylor's formula and the algebra property. So $\hat g(c,\xi)-\hat g(c,0)\in Y^3_\beta$ and $E(c,\xi)-E(c,0)\in Y^2_\beta$, smoothly. $E(c,0)$ is the Laplacian of the smooth function $I_1(1-|X'^{-1}|^2)$ composed with $X'$, so it is smooth on $\bar{\mathbb D}$. A smooth function minus its circle mean is $R$ times a conormal symbol, so it lies in $Y^2_\beta$. Hence $N\in\mathcal Z$. The bounds are polynomial because those of $X_{app}$ are. $N=0$ means that $\Delta\psi$ is constant on each curve $\{\psi=s\}$. $\square$

**Derivative at a base chart.** Let $(\dot c,\dot\xi)\in\mathcal X$ and let $\dot X$ be the variation of $X$ at $(0,0)$. Then $\dot X=DX_b(J\nabla H_{\dot c}+\dot\xi z)$ with $J\nabla H=(\partial_2H,-\partial_1H)$. As $\psi\circ X$ is fixed, the variation of $\psi$ at fixed position, read in the chart, is $\varphi=-\nabla\psi_b\cdot\dot X=2I_1z\cdot(J\nabla H_{\dot c}+\dot\xi z)$, that is

$$\varphi=2I_1\Big[(1-R^2)^2\big(\dot c_1z_1+\dot c_2(z_1^2-z_2^2)-\dot c_3z_2-2\dot c_4z_1z_2\big)+R^2\dot\xi\Big].\tag{5.3}$$

Let $\mathcal E$ be the space of these $\varphi$, with the norm $|\dot c|+\|\dot\xi\|_{Y^4_\beta}$. All of them have zero mean and vanish on the wall. Write $\Delta\psi_b=F_b(\psi_b)+r_b$ with $F_b(\psi_b)=\langle\Delta\psi_b\rangle$, and let $V=F_b'(\psi_b)$, a smooth function of $R^2$ in the chart. Then

$$DN(0,0)(\dot c,\dot\xi)=(1-\langle\cdot\rangle)\big[\Delta\varphi-V\varphi+\nabla r_b\cdot\dot X\big].\tag{5.4}$$

This is because $\frac{d}{ds}(\Delta\psi)\circ X=(\Delta\varphi)\circ X_b+\nabla(\Delta\psi_b)\cdot\dot X$ and $\nabla F_b(\psi_b)\cdot\dot X=-V\varphi$.

## 6. Linear theory

**Lemma 10 (behaviour at the centre).** Let $a_1,a_2>0$ and $P=a_1\partial_1^2+a_2\partial_2^2$. For $\mu\in\mathbb C$ and $g$ on $S^1$ with $\langle g\rangle=0$ let $\mathcal P(\mu)g=R^{2-\mu}(1-\langle\cdot\rangle)P(R^\mu g(\tau))$.
(i) If $\mathrm{Re}\,\mu\notin\mathbb Z$, then $\mathcal P(\mu)$ has an inverse on zero-mean functions in $L^2(S^1)$. On each line $\mathrm{Re}\,\mu=\kappa\notin\mathbb Z$ its norm is bounded uniformly in $\mathrm{Im}\,\mu$, and the bound is polynomial in $a_i^{\pm1}$.
(ii) $\mathcal P(\mu)^{-1}$ is meromorphic for $\mathrm{Re}\,\mu>0$, with at most simple poles at the integers $n\ge1$. If $\varrho$ is in the range of the residue at $n$, then $R^n\varrho$ is a homogeneous polynomial $\pi_n$ of degree $n$ with zero circle means and $P\pi_n\in\mathbb CR^{n-2}$. For $n=1$ these are the combinations of $z_1,z_2$, and for $n=2$ those of $z_1^2-z_2^2$ and $z_1z_2$.

*Proof.* Let $w=z_1/\sqrt{a_1}+iz_2/\sqrt{a_2}$. Then $P=\Delta_w$. On $R=1$, $w=W(\tau)=c_+e^{i\tau}+c_-e^{-i\tau}$ with $c_\pm=\frac12(a_1^{-1/2}\pm a_2^{-1/2})$ and $|c_-|<c_+$. Let $\omega=\arg w$. Then $d\omega=\mathcal D\,d\tau/|W|^2$ with $\mathcal D=c_+^2-c_-^2=(a_1a_2)^{-1/2}$. To solve $P(R^\mu g)=R^{\mu-2}f$ write $R^\mu g=|w|^\mu G(\omega)$, so $g=|W|^\mu G$ and $G''+\mu^2G=|W|^{2-\mu}f$. If $\mu\notin\mathbb Z$ there is a unique solution $g=:g_f$. In the Fourier basis $e^{in\omega}$ the inverse of $\partial_\omega^2+\mu^2$ is $1/(\mu^2-n^2)$. As $\max(|\mu-n|,|\mu+n|)\ge\max(|\mu|,|n|)$ and $\min\ge\mathrm{dist}(\mathrm{Re}\,\mu,\mathbb Z)$, we get $\|g_f\|\le C(1+|\mu|)^{-1}\|f\|$ on each line $\mathrm{Re}\,\mu=\kappa\notin\mathbb Z$. The periodic Green function of $\partial_\omega^2+\mu^2$ is $\cos(\mu(\pi-\vartheta))/(2\mu\sin\pi\mu)$ for $\vartheta=\omega-\omega'\in(0,2\pi)$. Hence

$$g_f(\tau)=\frac{\mathcal D}{4\mu\sin\pi\mu}\int_{\tau-2\pi}^\tau\Big[e^{-i\pi\mu}\Big(\frac{W(\tau)}{W(\tau')}\Big)^\mu+e^{i\pi\mu}\Big(\frac{\overline{W(\tau)}}{\overline{W(\tau')}}\Big)^\mu\Big]f(\tau')\,d\tau',\tag{6.1}$$

where $W^\mu=c_+^\mu e^{i\mu\tau}(1+\varkappa e^{-2i\tau})^\mu$ with $\varkappa=c_-/c_+$, $|\varkappa|<1$, and $\overline W^{\,\mu}=c_+^\mu e^{-i\mu\tau}(1+\varkappa e^{2i\tau})^\mu$ (continuous branches).

*The mean of $g_1$.* Take $f=1$ and $\tau'=\tau-s$. The first term is $e^{-i\pi\mu}e^{i\mu s}(1+\varkappa e^{-2i\tau})^\mu(1+\varkappa e^{2is}e^{-2i\tau})^{-\mu}$. It is a convergent power series in $e^{-2i\tau}$ with constant term $e^{-i\pi\mu}e^{i\mu s}$. Its mean over $\tau$ is this constant term, and $\int_0^{2\pi}e^{-i\pi\mu}e^{i\mu s}ds=2\sin(\pi\mu)/\mu$. The second term gives the same. So

$$\langle g_1\rangle=\mathcal D/\mu^2 .\tag{6.2}$$

(i) $\mathcal P(\mu)g=f$ with $\langle f\rangle=0$ means $P(R^\mu g)=R^{\mu-2}(f+\gamma)$ for a constant $\gamma$, that is $g=g_f+\gamma g_1$. By (6.2) the condition $\langle g\rangle=0$ gives exactly one $\gamma=-\mu^2\langle g_f\rangle/\mathcal D$. Also $|\gamma|\le C(1+|\mu|)\|f\|$ and $\|g_1\|\le C(1+|\mu|)^{-1}$. This proves (i).

(ii) By (6.1) $g_f$ has at most simple poles at $n\ge1$. The residue of $g_1$ at $n$ is a combination of $W^n\int_0^{2\pi}W^{-n}d\tau$ and its conjugate. As $W^{-n}=c_+^{-n}e^{-in\tau}(1+\varkappa e^{-2i\tau})^{-n}$ contains only the frequencies $-n,-n-2,\dots$, the integral is zero, so $g_1$ is regular at $n$. Hence $g_f+\gamma g_1$ has at most a simple pole. Its residue $\varrho$ has zero mean and satisfies $\mathcal P(n)\varrho=0$, that is $P(R^n\varrho)=\gamma'R^{n-2}$. If $\gamma'=0$, then $R^n\varrho$ is a single-valued harmonic function of $w$, homogeneous of degree $n$, so it is a combination of $\mathrm{Re}\,w^n$ and $\mathrm{Im}\,w^n$. If $n$ is even, $R^{n-2}$ is a polynomial, $P$ maps homogeneous polynomials of degree $n$ onto those of degree $n-2$, and so $R^n\varrho$ is a polynomial also when $\gamma'\ne0$. If $n$ is odd, the part of $\varrho$ even under $\tau\to\tau+\pi$ solves the same equation with the same $\gamma'$. It is unique, since the kernel consists of odd functions, so it equals $\gamma'g_1(n)$, with mean $\gamma'\mathcal D/n^2$ by (6.2) and continuity. The odd part has zero mean. So $\gamma'=0$. For $n=1$ we get $\mathrm{Re}\,w,\mathrm{Im}\,w$. For $n=2$ the space of quadratic forms with zero mean is spanned by $z_1^2-z_2^2$ and $z_1z_2$. $\square$

**Proposition 11.** Let $X_b$ be a base chart, $V$ a smooth function of $R^2$, and $\mathcal K_V\varphi=(1-\langle\cdot\rangle)(\Delta\varphi-V\varphi)$, with $\Delta$ read in the chart. Then $\mathcal K_V:\mathcal E\to\mathcal Z$ is bounded. If $f\in\mathcal Z$ and $\varphi\in H^1_0(\mathbb D)$ has zero circle means and satisfies
$$\int_M(\nabla\varphi\cdot\nabla\chi+V\varphi\chi)=-\int_Mf\chi\quad\text{for all }\chi\in H^1_0\text{ with zero circle means},\tag{6.3}$$
then $\varphi\in\mathcal E$, $\mathcal K_V\varphi=f$ and $\|\varphi\|_{\mathcal E}\le C(\|f\|_{\mathcal Z}+\|\varphi\|_{H^1})$. For $X_b=X_{app}$ and $V$ with polynomially bounded derivatives, $C$ is polynomially bounded. $C$ is uniform for base charts in a compact subset of $C^\infty$.

*Proof.* As the Jacobian determinant $d_b$ of $X_b$ is constant, $\Delta\varphi=\frac1{d_bR^2}\partial_i(a^{ik}\partial_k\varphi)$ in the coordinates $(t,\tau)$, where $a^{ik}=\sqrt{\hat g}\hat g^{ik}$ is a conormal symbol, uniformly elliptic, $\det a=1$. Boundedness: for $\varphi=R^2\dot\xi$ it is clear. For the first four functions in (5.3), $\Delta\varphi-V\varphi$ is smooth on $\bar{\mathbb D}$, and a smooth function minus its mean is in $Y^2_\beta$.

*Step 1 (regularity on windows).* For $t_0\le0$ let $\Omega=\{t_0-1<t<t_0\}$ and $\Omega'=\{t_0-2<t<\min(t_0+1,0)\}$. Suppose $\partial_i(a^{ik}\partial_k\varphi)=g+G(t)$ weakly against zero-mean test functions, $\langle\varphi\rangle=0$, and $\varphi=0$ at $t=0$ if $0\in\bar\Omega'$. Then for $2\le m\le4$, $\|\varphi\|_{H^m(\Omega)}\le C(\|g\|_{H^{m-2}(\Omega')}+\|\varphi\|_{H^1(\Omega')})$. To see this take a cut-off $\eta(t)$ and the difference quotient $D_h$ in $\tau$. The function $D_{-h}(\eta^2D_h\varphi)$ has zero mean and is an admissible test function. The usual computation bounds $\nabla\partial_\tau\varphi$ in $L^2$. Then the equation reads $a^{tt}\partial_t^2\varphi=g_1+G(t)$ with $g_1\in L^2$ controlled. As $\langle\partial_t^2\varphi\rangle=0$, we find $G=-\langle g_1/a^{tt}\rangle/\langle1/a^{tt}\rangle$, so $\partial_t^2\varphi$ is controlled in $L^2$. For larger $m$ apply this to $\partial_\tau\varphi$, which satisfies an equation of the same type with right side $\partial_\tau g-\partial_i((\partial_\tau a^{ik})\partial_k\varphi)$, and recover $t$ derivatives from the formula for $\partial_t^2\varphi$.

*Step 2 (starting point).* As $\langle\varphi\rangle=0$, the Poincaré inequality on circles gives
$$\int_{\mathbb D}R^{-2}\varphi^2dz\le\int_{\mathbb D}|\nabla\varphi|^2dz.\tag{6.4}$$
So $\varphi\in Y^1_0$. Multiply the equation by $d_bR^2$. The right side is $d_bR^2(f+V\varphi)$ up to a function of $t$. Sum Step 1 over windows. This gives $\varphi\in Y^4_0$ with the stated type of bound, and in the same way $\varphi\in Y^0_\kappa$, $f\in\mathcal Z$ imply $\varphi\in Y^4_\kappa$ for $\kappa\le2+\beta$.

*Step 3 (centre).* As $X_b$ commutes with $z\mapsto\bar z$, the matrix of $d_b\Delta$ at $z=0$ is diagonal with entries $a_1,a_2>0$. Let $P=a_1\partial_1^2+a_2\partial_2^2$. In $(t,\tau)$ coordinates $R^2(d_b\Delta-P)$ is a second order operator in $\partial_t,\partial_\tau$ whose coefficients are $R$ times conormal symbols. So it maps $Y^4_\kappa$ to $Y^2_{\kappa+1}$. Let $\chi(t)$ be a cut-off, $1$ for $t\le-2$ and $0$ for $t\ge-1$. Then
$$R^2(1-\langle\cdot\rangle)P(\chi\varphi)=g,\qquad\varphi\in Y^4_\kappa\Rightarrow g\in Y^2_{\min(\kappa+1,\,2+\beta)}.\tag{6.5}$$
Take the transform $\hat\varphi(\mu)=\int e^{-\mu t}\chi\varphi\,dt$, which is analytic for $\mathrm{Re}\,\mu<\kappa$, with $L^2$ norms on vertical lines given by Plancherel. Then $\mathcal P(\mu)\hat\varphi=\hat g$. If $\kappa<\kappa'$, $\kappa'\notin\mathbb Z$ and $g\in Y^2_{\kappa'}$, then by Lemma 10 $\hat\varphi=\mathcal P(\mu)^{-1}\hat g$ continues meromorphically to $\mathrm{Re}\,\mu<\kappa'$, and we may move the line of the inverse transform to $\mathrm{Re}\,\mu=\kappa'$. The norm of $\mathcal P(\mu)^{-1}$ is bounded for large $|\mathrm{Im}\,\mu|$ in the strip and $\hat g$ is square integrable in the strip, so the horizontal pieces vanish along a sequence. So $\chi\varphi=\sum_n\pi_n+Y^0_{\kappa'}$, with the residue terms $\pi_n$ of Lemma 10 at the integers $n$ crossed. At $\mu=0$ there is no pole, because $\chi\varphi\in Y^0_0$ keeps the $L^2$ norm on the lines $\mathrm{Re}\,\mu=-\sigma$ bounded as $\sigma\downarrow0$, while a pole at $0$ would make it unbounded.

Fix $\sigma=1/10$. Start with $\kappa=0$. Then $g\in Y^2_1$ and $\varphi\in Y^4_{1-\sigma}$. Now $g\in Y^2_{2-\sigma}$, and crossing $n=1$ gives $\varphi=\gamma_1z_1+\gamma_2z_2+Y_{2-2\sigma}$ near the centre. Let $\varphi_1$ be the matching combination of $(1-R^2)^2z_1$ and $(1-R^2)^2z_2$, and $\varphi'=\varphi-\varphi_1$. Since $\mathcal K_V\varphi_1\in\mathcal Z$, $\varphi'\in Y^4_{2-2\sigma}$ solves an equation of the same kind, now with $g\in Y^2_{2+\beta}$, because $3-2\sigma>2+\beta$. Crossing $n=2$ gives $\varphi'=\gamma_3(z_1^2-z_2^2)+\gamma_4z_1z_2+Y^0_{2+\beta}$ near the centre. Subtract the matching combination of $(1-R^2)^2(z_1^2-z_2^2)$ and $(1-R^2)^2z_1z_2$. By Step 2 the rest is in $Y^4_{2+\beta}$. It has zero mean and vanishes on the wall, so it is $2I_1R^2\dot\xi$ with $\dot\xi\in Y^4_\beta$. So $\varphi\in\mathcal E$. All constants are polynomial in the bounds of the data. $\square$

**Corollary 12.** Suppose the form $B(\varphi)=\int_M|\nabla\varphi|^2+V\varphi^2$ satisfies $B(\varphi)\ge b_0\|\varphi\|^2_{H^1}$ on the zero-mean functions in $H^1_0$ of a given parity class. Then $\mathcal K_V$ is an isomorphism from $\mathcal E$ to $\mathcal Z$ in that class, and its inverse is bounded by $C(1+b_0^{-1})$ with $C$ as in Proposition 11.

*Proof.* Solve (6.3) by the Lax-Milgram lemma in the parity class. For test functions of another parity (6.3) holds trivially. Apply Proposition 11. Injectivity follows from $B(\varphi)=-\int f\varphi$. $\square$

The parity classes used below are those in $z_1$ and $z_2$ when the base chart commutes with both reflections. Functions even in $z_2$ have $\dot c_3=\dot c_4=0$ in (5.3). Among them $z_1$-odd functions have $\dot c_2=0$ and $z_1$-even functions have $\dot c_1=0$.

## 7. Exact symmetric flows

**Proposition 13.** For all small $\varepsilon$ and every $\alpha\in A$ there is a solution $(c,\xi)=(c(\alpha),\xi(\alpha))$ of $N(c,\xi)=0$ for the base chart $X_{app}$, symmetric under both reflections, with $|c|+\|\xi\|_{Y^4_\beta}\le\varepsilon^L$, continuous in $\alpha$. Here $L$ can be any number fixed in advance, if $J$ is chosen large. Let $\psi_\alpha$ be the flow, $\Delta\psi_\alpha=F_\alpha(\psi_\alpha)$, and $B_\alpha(\varphi)=\int_M|\nabla\varphi|^2+F_\alpha'(\psi_\alpha)\varphi^2$ on $H_0^1(M_{\alpha,\varepsilon})$. Then
(i) $B_\alpha(\varphi)\ge b\|\varphi\|^2_{H^1}$ with $b=b(\varepsilon)>0$ for all even-even $\varphi$ with zero mean on the orbits of $\psi_\alpha$,
(ii) for $\alpha=\frac12-\delta$ the same holds for all $\varphi$ odd in $x$ and even in $y$,
(iii) for $\alpha=\frac12+\delta$ there is $\varphi$ odd in $x$ and even in $y$ with $B_\alpha(\varphi)<0$.

*Proof.* Let $\|\varphi\|_\varepsilon^2=\int_{D'}(\varphi_Y^2+\varepsilon^2\varphi_x^2+\varphi^2)dx\,dY$.

*Step 1 (forms at the approximate flow).* Let $F_{app}(\psi_{app})=\langle\Delta\psi_{app}\rangle$. By Proposition 4, $\varepsilon^2F_{app}'(\psi_{app})=F_0'(\psi_0)+O(\varepsilon^2)$ uniformly. In $(x,Y)$ coordinates
$$B_{app}(\varphi)=\int_M|\nabla\varphi|^2+F'_{app}(\psi_{app})\varphi^2=\frac1\varepsilon\int_{D'}\varphi_Y^2+\varepsilon^2\varphi_x^2+\varepsilon^2F_{app}'(\psi_{app})\varphi^2 .$$
So $\varepsilon B_{app}(\varphi)=\mathcal B_\alpha(\varphi)+\varepsilon^2\int\varphi_x^2+O(\varepsilon^2)\int\varphi^2$. By Lemma 7, for small $\varepsilon$ we have $\varepsilon B_{app}(\varphi)\ge c\|\varphi\|_\varepsilon^2$ for all $\varphi\in H^1_0$ if $\alpha=\frac12-\delta$. If $\alpha=\frac12+\delta$ the function $\varphi=a(x)(1-\rho)$ of Lemma 7 has $\varepsilon B_{app}(\varphi)\le-c<0$.

Now let $\varphi$ be even-even with zero mean on the orbits of $\psi_{app}$. Let $X_{app}$ and $X_0$ be the charts of Lemma 8 in the $(x,Y)$ plane for $\psi_{app}$ and $\psi_0$, and $\Theta=X_{app}\circ X_0^{-1}$. It preserves $dx\,dY$, maps level sets to level sets, respects parity, and $\Theta-\mathrm{id}=O(\varepsilon^2)$ in $C^1$. So $\tilde\varphi=\varphi\circ\Theta$ has zero mean on the circles $\rho=$ const. The chain rule gives $\tilde\varphi_Y=\varphi_Y\circ\Theta+O(\varepsilon^2)(|\varphi_x|+|\varphi_Y|)$, and $\varepsilon^2|\varphi_x|=\varepsilon\cdot\varepsilon|\varphi_x|$. Hence $\varepsilon B_{app}(\varphi)=\mathcal B_\alpha(\tilde\varphi)+\varepsilon^2\int\tilde\varphi_x^2+O(\varepsilon)\|\tilde\varphi\|^2_\varepsilon$. By Lemma 6, $\varepsilon B_{app}(\varphi)\ge c\|\varphi\|_\varepsilon^2$ for small $\varepsilon$ and all $\alpha\in A$. Since $\|\cdot\|_\varepsilon$ and $\|\cdot\|_{H^1(M)}$ are polynomially equivalent, Corollary 12 applies with $b_0^{-1}$ polynomially bounded.

*Step 2 (solution).* Work in the closed subspace of even-even $(c,\xi)$. By Proposition 4(c), with the factor $\varepsilon^{-2}$ from $\Delta=\varepsilon^{-2}(\partial_Y^2+\varepsilon^2\partial_x^2)$, $r_b=\Delta\psi_{app}-F_{app}(\psi_{app})$ is $O(\varepsilon^{2J})$ in every $C^m$ in $(x,Y)$ coordinates. So $\|N(0,0)\|_{\mathcal Z}\le C_J\varepsilon^{2J-K}$, and the term with $\nabla r_b$ in (5.4) has norm at most $C_J\varepsilon^{2J-K}$ as a map from $\mathcal X$ to $\mathcal Z$. By Step 1 and Corollary 12 with $V=F_{app}'(\psi_{app})$, $DN(0,0)$ is invertible with inverse bounded by $C\varepsilon^{-K}$, once $J$ is large and $\varepsilon$ is small. By Lemma 9 $D^2N$ is bounded by $C\varepsilon^{-K}$ on a ball of radius $C^{-1}\varepsilon^K$. Here $K$ does not depend on $J$. The contraction principle for $v\mapsto v-DN(0,0)^{-1}N(v)$ gives a unique zero in a ball of radius $C^{-1}\varepsilon^{3K}$, of norm at most $C_J\varepsilon^{2J-2K}$. Take $J$ large. $N$ depends continuously on $\alpha$, so the solution does.

*Step 3 (forms at the exact flow).* Let $X=X_{app}\circ\Phi_c\circ S_\xi$ be the chart of the solution. $S_\xi$ has Jacobian $1+2\xi+\partial_t\xi$, so $\varphi$ has zero mean on the orbits of $\psi_\alpha$ if and only if $\tilde\varphi=(\varphi\circ X)(1+2\xi+\partial_t\xi)$ has zero circle means. By $H^4\subset C^2$ in two dimensions, $\xi$ and its $(t,\tau)$ derivatives up to order 2 are $O(\varepsilon^L)$. So $D(\Phi_c\circ S_\xi)-1=O(\varepsilon^L)$, and $|\nabla(\varphi\circ X)-\nabla\tilde\varphi|\le C\varepsilon^L(|\nabla\tilde\varphi|+R^{-1}|\tilde\varphi|)$. The function $e(R)=F_\alpha(\psi_\alpha)\circ X=\langle E(c,\xi)\rangle$ differs from $\langle E(0,0)\rangle=F_{app}(\psi_{app})\circ X_{app}$ by the mean of a smooth function of size $O(\varepsilon^{L-K})$ plus an element of $Y^2_\beta$ of norm $O(\varepsilon^{L-K})$. Since $F_\alpha'(\psi_\alpha)\circ X=-e'(R)/(2I_1R)$, we get
$$|F'_\alpha(\psi_\alpha)\circ X-F'_{app}(\psi_{app})\circ X_{app}|\le C\varepsilon^{L-K}R^{\beta-2}.$$
If $\tilde\varphi$ has zero circle means, (6.4) bounds $\int R^{\beta-2}\tilde\varphi^2$ and $\int R^{-2}\tilde\varphi^2$ by $\int|\nabla\tilde\varphi|^2$. So $|B_\alpha(\varphi)-B_{app}(\tilde\varphi\circ X_{app}^{-1})|\le C\varepsilon^{L-K}\int_{\mathbb D}|\nabla\tilde\varphi|^2dz$. The map $\varphi\mapsto\tilde\varphi$ is a bijection of $H^1_0$ that keeps parity. Functions odd in $z_1$ and even in $z_2$ have zero circle means. With $L$ large, (i), (ii), (iii) follow from Step 1. $\square$

## 8. Smoothness

A function near a point is $O_\infty(R^\kappa)$ if its $(t,\tau)$ derivatives of all orders are $O(R^\kappa)$, where $R$ is the distance to the point.

**Proposition 14.** Let $X_b$ be a base chart. There is $r_1>0$ such that if $N(c,\xi)=0$, $c_3=c_4=0$, $\xi$ is even in $z_2$ and $|c|+\|\xi\|_{Y^4_\beta}\le r_1$, then the flow $\psi$ is in $C^\infty(\bar M)$. The number $r_1$ and bounds for every $C^m$ norm are uniform for $X_b$ in a compact set of $C^\infty$. For the flows of Proposition 13 the same conclusion holds, for each small $\varepsilon$ and uniformly in $\alpha\in A$.

*Proof.* *Step 1 (angular derivatives).* $X'=X_b\circ\Phi_c$ is again a base chart, so we may take $c=0$ and $X_b=X'$. From Proposition 11 with $V=0$ and (5.4), for $\varphi=2I_1R^2\dot\xi$,
$$\|\dot\xi\|_{Y^4_\beta}\le C\big(\|DN(0,0)(0,\dot\xi)\|_{\mathcal Z}+\|(1-\langle\cdot\rangle)(V\varphi-\nabla r_b\cdot\dot X)\|_{\mathcal Z}+\|R^2\dot\xi\|_{H^1}\big).$$
Here $\nabla r_b\cdot\dot X=\dot\xi\,\partial_t(r_b\circ X_b)$, and $\partial_t(r_b\circ X_b)$ is $R$ times a conormal symbol. So the middle term is at most $C\|R\dot\xi\|_{Y^2_\beta}$. For every $\sigma>0$ we have $\|R\dot\xi\|_{Y^2_\beta}\le\sigma\|\dot\xi\|_{Y^4_\beta}+C_\sigma\|R^2\dot\xi\|_{L^2(\mathcal C)}$. (For $t<-t_\sigma$ use $R\le e^{-t_\sigma}$, and for $t\ge-t_\sigma$ interpolate $H^2$ between $H^4$ and $L^2$.) So the middle term can be absorbed. As $\|DN(0,\xi)-DN(0,0)\|\le C\|\xi\|$, for $\|\xi\|\le r_1$ we get
$$\|\dot\xi\|_{Y^4_\beta}\le C\big(\|DN(0,\xi)(0,\dot\xi)\|_{\mathcal Z}+\|\dot\xi\|_{Y^3_\beta}\big).\tag{8.1}$$
(For Proposition 13, $C$ is polynomially bounded in this argument, because $\sigma$ and $t_\sigma$ can be chosen polynomially, and $\|\xi\|\le\varepsilon^L$ with $L$ large. So the same estimate holds.)

Let $\xi_h(R,\tau)=\xi(R,\tau+h)$ and let $N_h$ be the map $N(0,\cdot)$ for the base map $X_b\circ\mathrm{Rot}_h$. Since $X_b\circ S_\xi\circ\mathrm{Rot}_h=(X_b\circ\mathrm{Rot}_h)\circ S_{\xi_h}$ and rotations keep circles, $N_h(\xi_h)=0$. As in Lemma 9, $N_h(\xi)$ is smooth in $(h,\xi)$. (The symmetry under $z\mapsto\bar z$ was used only in Step 3 of Proposition 11, and we apply (8.1) only at $h=0$.) With $D_h\xi=(\xi_h-\xi)/h$,
$$\int_0^1DN_0(\xi+\theta(\xi_h-\xi))d\theta\,[D_h\xi]=-\frac{N_h(\xi_h)-N_0(\xi_h)}h\cdot 1+\frac{N_h(\xi_h)-N_0(\xi)}{h}=-\frac{(N_h-N_0)(\xi_h)}h ,$$
because both $N_h(\xi_h)$ and $N_0(\xi)$ vanish. The right side is bounded in $\mathcal Z$. The operator on the left differs from $DN_0(\xi)$ by $O(\|\xi_h-\xi\|)\to0$. $D_h\xi$ is bounded in $Y^3_\beta$, as $\xi\in Y^4_\beta$. By (8.1) $D_h\xi$ is bounded in $Y^4_\beta$, so $\partial_\tau\xi\in Y^4_\beta$. Suppose $\partial_\tau^i\xi\in Y^4_\beta$ for $i\le i_0$, $i_0\ge1$. Then $h\mapsto\xi_h$ is $C^{i_0}$ with values in $Y^4_\beta$. Differentiate $N_h(\xi_h)=0$ $i_0$ times. This gives $DN_h(\xi_h)\partial_h^{i_0}\xi_h=\mathcal G(h)$, where $\mathcal G$ is a smooth expression in $h$ and $\partial_h^i\xi_h$ with $i<i_0$. So $\mathcal G$ is $C^1$ in $h$. Take difference quotients at $h=0$ and use (8.1) as before. So $\partial_\tau^{i_0+1}\xi\in Y^4_\beta$. By induction all $\partial_\tau^i\xi$ are in $Y^4_\beta$.

*Step 2 (radial derivatives).* By (5.2) $E=\mathcal A_0\,\partial_t^2\xi+\mathcal A_1$, where $\mathcal A_0\neq0$ and $\mathcal A_1$ are smooth functions of $z,\tau,\xi,\partial\xi,\partial_t\partial_\tau\xi,\partial_\tau^2\xi$. Indeed, by (5.4) the coefficient of $\partial_t^2\xi$ is at $\xi=0$ a nonzero multiple of $a^{tt}$, and it stays nonzero for small $\xi$. As $E=e(R)$ and $\langle\partial_t^2\xi\rangle=0$, we find $\partial_t^2\xi=(e-\mathcal A_1)/\mathcal A_0$ with $e=\langle\mathcal A_1/\mathcal A_0\rangle/\langle1/\mathcal A_0\rangle$. By induction all $\partial_t^i\partial_\tau^k\xi$ exist and are bounded by $CR^\beta$, up to the wall. (The right side vanishes at $\xi=0$ up to $R$ times a conormal symbol, by Lemma 9.) So $\xi=O_\infty(R^\beta)$, and $\psi$ is smooth in $\bar M$ away from its maximum point.

*Step 3 (the centre).* Place the origin at the maximum point $X'(0)$ and choose linear coordinates, again called $z$, in which the quadratic part of $q=I_1-\psi$ is $I_1|z|^2$. By the symmetry in $y$ they are $x$ and $y$ up to factors, so $\Delta$ is a constant multiple of an operator $P$ as in Lemma 10. Let $(\mathbf P_\kappa)$, for $\kappa>2$ not an integer, be the statement: $q=p+O_\infty(R^\kappa)$ with a polynomial $p$ of degree less than $\kappa$. By (5.1) $|S_\xi(z)|^2=R^2(1+2\xi)$, so $q=I_1|X'^{-1}|^2(1+O_\infty(R^\beta))$, and $(\mathbf P_{2+\beta})$ holds. We show that $(\mathbf P_\kappa)$ implies $(\mathbf P_{\kappa'})$ for every non-integer $\kappa'\in(\kappa,\kappa+\delta')$, where $\delta'=\min(\kappa-2,1)$. Starting from $2.4$ this reaches every $\kappa$ (for example $2.4,2.75,3.45,4.4,\dots$), and so $q$ is smooth at the centre.

(a) *Structure of $F$.* Write $\Delta q=\Upsilon(q)$. On a line through $0$ with signed parameter $\varrho$, $\varsigma=\mathrm{sgn}(\varrho)\sqrt q$ equals a polynomial in $\varrho$ with nonzero linear term plus $O_\infty(|\varrho|^{\kappa-1})$. Inverting, $\Upsilon(\varsigma^2)=\Delta q$ is a polynomial in $\varsigma$ plus $O_\infty(|\varsigma|^{\kappa-2})$. The left side is even in $\varsigma$, so the odd coefficients of degree less than $\kappa-2$ vanish. Hence $\Upsilon(s)=\Pi(s)+e(s)$ with a polynomial $\Pi$ and $e=O_\infty(s^{(\kappa-2)/2})$.

(b) *Equation for $\chi=q-p$.* $\Pi(q)=\Pi(p)+O_\infty(R^\kappa)$. As $q-I_1R^2=O_\infty(R^{2+\delta'})$, $e(q)=e(I_1R^2)+O_\infty(R^{\kappa-2+\delta'})$. So $\Delta\chi=e(I_1R^2)+(\Pi(p)-\Delta p)+O_\infty(R^{\kappa-2+\delta'})$. The polynomial $\Pi(p)-\Delta p$ is $O(R^{\kappa-2})$, so its terms have degree at least $n-2$ with $n=\lceil\kappa\rceil$. Hence it is $h+O(R^{n-1})$ with $h$ homogeneous of degree $n-2$, and $n-1>\kappa-2+\delta'$.

(c) *Mean of $\chi$.* The area of $\{q<s\}$ is a constant times $s$. Let $r_p(R,\tau)$ and $r_q(R,\tau)$ be the polar radii of the levels $\{p=I_1R^2\}$ and $\{q=I_1R^2\}$. Since $p$ is a polynomial, $r_p^2=R^2(1+\sum_{i\ge1}R^ib_i(\tau))$ with $b_i(\tau+\pi)=(-1)^ib_i(\tau)$, so $\int r_p^2d\tau$ is a smooth function of $R^2$. Also $I_1(r_q^2-r_p^2)=-\chi+O_\infty(R^{\kappa+\delta'})$, because $\partial q/\partial(R^2)=I_1+O(R^{\delta'})$ and $\chi$ changes by $O_\infty(R^{\kappa+\delta'})$ when $R$ is replaced by $r_q$. As $\int r_q^2d\tau$ is a multiple of $R^2$, $\langle\chi\rangle$ is a smooth function of $R^2$ plus $O_\infty(R^{\kappa+\delta'})$. It is $O(R^\kappa)$, so $\langle\chi\rangle=\gamma R^n+O_\infty(R^{\kappa+\delta'})$ with $\gamma=0$ if $n$ is odd.

(d) *Removing degree $n$.* There is a homogeneous polynomial $\pi$ of degree $n$ with $P\pi-h'\in\mathbb CR^{n-2}$ and $\langle\pi\rangle=\gamma R^n$, where $h'$ is the multiple of $h$ that corresponds to $\Delta$ and $P$. For $n$ even take any homogeneous $\pi$ with $P\pi=h'$ and add a multiple of $R^ng_1(n)$. This is a polynomial with $P(R^ng_1)=R^{n-2}$ and mean $\mathcal DR^n/n^2\ne0$, by (6.2) and the proof of Lemma 10. For $n$ odd $\langle\pi\rangle=0$ holds for every homogeneous $\pi$. Then $\chi'=\chi-\pi$ satisfies $\Delta\chi'=\tilde e(R)+O_\infty(R^{\kappa-2+\delta'})$ and $\langle\chi'\rangle=O_\infty(R^{\kappa+\delta'})$. (If $n>\kappa+\delta'$, omit $\pi$.) So $\chi''=\chi'-\langle\chi'\rangle$ has zero circle means, is $O_\infty(R^\kappa)$ (for $n>\kappa$) and $(1-\langle\cdot\rangle)P\chi''=O_\infty(R^{\kappa-2+\delta'})$. Cut off near the centre and move the line in the transform of Proposition 11, Step 3, from below $\kappa$ to $\kappa'$. At most the integer $n$ is crossed. By Lemma 10 $\chi''$ is a homogeneous polynomial of degree $n$ plus an element of $Y^0_{\kappa'}$, and Step 1 of Proposition 11 gives all derivatives. As $\kappa'$ was arbitrary below $\kappa+\delta'$, this is $(\mathbf P_{\kappa'})$. All bounds are uniform. $\square$

**Corollary 15.** Fix a small $\varepsilon$. The flows $\psi_\alpha$, $\alpha\in A$, of Proposition 13 are smooth, satisfy the hypotheses of Lemma 1, and are continuous in $\alpha$ in $C^\infty$. (Functions on different vessels are compared after composition with $(x,\varepsilon Y_\alpha(x,p))$, $(x,p)\in\bar D$.) Their charts $X_\alpha$ from Lemma 8 are base charts and continuous in $\alpha$ in $C^\infty$.

*Proof.* Proposition 14 gives uniform bounds in every $C^m$. By Proposition 13 the flows are continuous in $\alpha$ in $C^0$. By compactness they are continuous in every $C^m$. The maximum of $\psi_\alpha$ is nondegenerate, because its quadratic part is that of $I_1|X'^{-1}|^2$, and there is no other critical point, by (5.1). Apply Lemma 8. $\square$

## 9. Off-centre flows

Fix $\delta\in(0,\delta_*]$ and a small $\varepsilon$. For $\alpha\in A$ use the base chart $X_\alpha$ of the exact symmetric flow, and let $N_\alpha$ be the map of Lemma 9 for it. Then $N_\alpha(0,0)=0$ and $r_b=0$, so by (5.4) $DN_\alpha(0,0)$ is $\mathcal K_\alpha\varphi=(1-\langle\cdot\rangle)(\Delta\varphi-V_\alpha\varphi)$ with $V_\alpha=F_\alpha'(\psi_\alpha)$. By Corollary 15 $N_\alpha$ and its derivatives are continuous in $\alpha$. We work with $(c,\xi)$ even in $z_2$, so $c_3=c_4=0$, and write $\mathcal X^+,\mathcal Z^+$ for these subspaces.

**The odd eigenvalue.** On functions odd in $x$ the circle mean vanishes, so there $\mathcal K_\alpha\varphi=\Delta\varphi-V_\alpha\varphi$. Let $\lambda(\alpha)$ be the lowest eigenvalue of $-\Delta+V_\alpha$ in $H^1_0(M_{\alpha,\varepsilon})$ among functions odd in $x$ and even in $y$. Restriction to $x>0$ shows that this is at least the lowest Dirichlet eigenvalue of $-\Delta+V_\alpha$ on the half vessel $M\cap\{x>0\}$. That domain is connected, so the lowest eigenvalue there is simple with a positive eigenfunction. By uniqueness this eigenfunction is even in $y$. So the two numbers are equal, and $\lambda(\alpha)$ is a simple eigenvalue. Let $e_\alpha$ be the eigenfunction, odd in $x$, positive for $x>0$, with $\|e_\alpha\|_{L^2}=1$. It is smooth on $\bar M$. In the chart $X_\alpha$ the forms depend continuously on $\alpha$, so $\lambda(\alpha)$ and $e_\alpha$ (in $C^\infty$) are continuous. By Proposition 13

$$\lambda(\tfrac12-\delta)>0>\lambda(\tfrac12+\delta).\tag{9.1}$$

Let $b=\inf\{\alpha\in A:\lambda(\alpha)<0\}$ and $a=\sup\{\alpha\le b:\lambda(\alpha)>0\}$. Then $\lambda=0$ on $[a,b]$, and arbitrarily close to $a$ on the left there are points with $\lambda>0$, and arbitrarily close to $b$ on the right there are points with $\lambda<0$. (Possibly $a=b$.) As $\lambda(\alpha)$ is simple and the spectrum is continuous in $\alpha$, there is an interval $A'=[\alpha_-,\alpha_+]\supset[a,b]$ inside the interior of $A$ with $\lambda(\alpha_-)>0>\lambda(\alpha_+)$, such that for $\alpha\in A'$ all other eigenvalues in the odd class are at least some $\lambda'>0$.

**Reduction to one equation.** For $\alpha\in A'$ let $v_\alpha\in\mathcal X^+$ be the element that gives $\varphi=e_\alpha$ in (5.3). It exists by Proposition 11, because $\mathcal K_\alpha e_\alpha=-\lambda(\alpha)e_\alpha\in\mathcal Z$ (a smooth function odd in $z_1$ vanishes at $0$). Let $k_\alpha\in\mathcal Z^+$ be $e_\alpha$ read in the chart, and $\ell_\alpha(v)=\int_M\varphi_ve_\alpha$, where $\varphi_v$ is given by (5.3). Consider for $q\in\mathcal X^+$ and $\sigma\in\mathbb R$

$$\mathcal F(s,\alpha,q,\sigma)=\big(N_\alpha(sv_\alpha+q)-\sigma k_\alpha,\ \ell_\alpha(q)\big)=0\in\mathcal Z^+\times\mathbb R .\tag{9.2}$$

$\mathcal F$ is smooth in $(s,q,\sigma)$, and $\mathcal F$ and its derivatives are continuous in $\alpha$. At $(0,\alpha,0,0)$ it vanishes. The derivative in $(q,\sigma)$ there is $(q,\sigma)\mapsto(\mathcal K_\alpha q-\sigma k_\alpha,\ell_\alpha(q))$. It is an isomorphism. In the class even in $z_1$ this is Corollary 12 with Proposition 13(i). In the odd class one has to solve $(\Delta-V_\alpha)\varphi-\sigma e_\alpha=f$ and $\int\varphi e_\alpha=\gamma$. Pairing with $e_\alpha$ gives $\sigma=-\int fe_\alpha-\lambda(\alpha)\gamma$. Then $\varphi=\gamma e_\alpha+\varphi^\perp$, where $\varphi^\perp$ is unique, since the other eigenvalues are at least $\lambda'>0$. Proposition 11 gives $\varphi\in\mathcal E$. The inverse is bounded uniformly on the compact set $A'$. By the implicit function theorem there are $s_0>0$ and unique small solutions $q(s,\alpha),\sigma(s,\alpha)$ for $|s|\le s_0$, $\alpha\in A'$, $C^1$ in $s$, with $q,\sigma,\partial_sq,\partial_s\sigma$ continuous in $(s,\alpha)$. As $N_\alpha(0)=0$, $q(0,\alpha)=0$ and $\sigma(0,\alpha)=0$. Differentiate (9.2) in $s$ at $s=0$: $\mathcal K_\alpha(v_\alpha+\partial_sq)=\partial_s\sigma\,k_\alpha$ and $\ell_\alpha(\partial_sq)=0$. As $\mathcal K_\alpha v_\alpha=-\lambda(\alpha)k_\alpha$, uniqueness gives

$$\partial_sq(0,\alpha)=0,\qquad\partial_s\sigma(0,\alpha)=-\lambda(\alpha).$$

So $\sigma(s,\alpha)=s\,m(s,\alpha)$ with $m(s,\alpha)=\int_0^1\partial_s\sigma(\theta s,\alpha)d\theta$ continuous and $m(0,\alpha)=-\lambda(\alpha)$.

**Conclusion.** $m(0,\alpha_-)<0<m(0,\alpha_+)$. By continuity $m(s,\alpha_-)<0<m(s,\alpha_+)$ for all small $s$. By the intermediate value theorem, for every small $s\neq0$ there is $\alpha(s)\in(\alpha_-,\alpha_+)$ with $m(s,\alpha(s))=0$. Then $\sigma=0$ and $N_{\alpha(s)}(sv+q)=0$ with $q=q(s,\alpha(s))=o(s)$ and $v=v_{\alpha(s)}$. Let $\psi$ be the flow (5.1) of $(c,\xi)=sv+q$, for one such small $s\ne0$. It has the following properties.

- It is smooth on $\bar M$ by Proposition 14, since $(c,\xi)$ is small. By (5.1) it vanishes on the wall, is positive inside, has one critical point, and this is a nondegenerate maximum of value $I_1$. The area condition holds by Section 5, and $\Delta\psi=F(\psi)$ by Lemma 9. So by Lemma 1 $\nabla^\perp\psi$ is an isochronal steady Euler flow in $M_{\alpha(s),\varepsilon}$.
- It is not symmetric under $x\to-x$. Suppose it is. Then its maximum point $X_\alpha(\Phi_c(0))$ lies on $x=0$, so $\Phi_c(0)$ has first coordinate zero. For small $c=(c_1,c_2,0,0)$ this first coordinate is $c_1(1+O(|c|))$, because it is smooth in $c$, has derivative $c_1$ at $c=0$, and vanishes when $c_1=0$. So $c_1=0$. Then $\Phi_c$ commutes with $z_1\mapsto-z_1$. The level curves of $\psi$ are symmetric, so $\xi$ is even in $z_1$. So the odd part of $(c,\xi)$ vanishes. But the odd part is $sv+o(s)$ with $v\ne0$ odd, which is not zero for small $s\neq0$. This is a contradiction.

The vessel is symmetric, so $\psi^*(x,y)=\psi(-x,y)$ satisfies all hypotheses of Lemma 1 in the same vessel. The symmetric flow $\psi_{\alpha(s)}$ of Proposition 13 also lives in this vessel. The three functions $\psi,\psi^*,\psi_{\alpha(s)}$ are positive inside with the same maximum $I_1$. If the velocities of two of them were proportional, then, since all vanish on the wall, the functions would be proportional, with factor $1$. But $\psi\ne\psi^*$, and $\psi,\psi^*$ are not symmetric while $\psi_{\alpha(s)}$ is. So no two of the three flows are constant multiples of one another. As $\alpha(s)\in(\frac12-\delta,\frac12+\delta)$, the Theorem is proved. $\blacksquare$

## 10. Remarks

1. **Consistency with known results.** On the disk the isochronal flow is unique (Lemma 3.20 of arXiv:2203.17221). The vessels here are long and thin and have aspect ratio of order $\varepsilon$, so there is no conflict. Existence near an ellipse follows there from structural stability of flows that satisfy a positivity condition. At the crossing $\lambda(\alpha)=0$ the operator $-\Delta+F'(\psi)$ has a kernel, so that condition fails.
2. **Mechanism.** At $\varepsilon=0$ the wall value of $\bar e$ in (4.2) is $1-2\alpha(1-x^2)$. It is a positive multiple of the slope of the half-height of the vessel as a function of $1-x^2$. When the middle of the vessel stops being its thickest part ($\alpha>1/2$), the centre of the eddy prefers to move to one side.
3. **What is not shown.** $\varepsilon(\delta)$ is not explicit, so the theorem names a family of vessels but no single numerical vessel. The direction of the branch and the stability of the flows are not studied.
EOF
grep -n ";" out/proof.md | head; wc out/proof.md; tail -qn 2 runs/f/n40_*.log; date -u

description:
Write the full proof and check style and background runs
````

### TOOL RESULT  2026-12-26T08:43:11

````
302  6781 58210 out/proof.md
off s=0.05 al=0.589934 res 3.9e-05 max 3.1e-04
off s=0.10 al=0.594630 res 1.5e-04 max 1.1e-03
off s=0.05 al=0.637479 res 3.7e-05 max 3.4e-04
off s=0.10 al=0.640615 res 1.4e-04 max 1.2e-03
off s=0.05 al=0.732346 res 4.8e-05 max 5.7e-04
off s=0.10 al=0.733916 res 1.7e-04 max 1.9e-03
Sat Dec 26 08:43:11 UTC 2026
````

### TOOL CALL Bash  2026-12-26T08:43:47

````
command:
cd /WORK; export OMP_NUM_THREADS=2
cat > runs/diag2.py <<'EOF'
import sys; sys.path.insert(0,sys.argv[1])
from flows import *
eps=float(sys.argv[2]); N=int(sys.argv[3]); al0=float(sys.argv[4]); B=Basis(N); v=start(B,.1)
for al in (.3,.5,al0): v,res,mx=solve(B,v,eps,al=al)
v0=v
def rep(v,name):
    na,nb=len(B.mx),len(B.my); a,b,j,A=v[:na],v[na:na+nb],v[-2],v[-1]
    x={q:B.X[q]@a for q in B.X}; y={q:B.Y[q]@b for q in B.Y}; r=B.R
    F1=(x['r']*y['t']-x['t']*y['r'])/r-j; g=lambda e:(e['rtt']*e['t']-e['ttt']*e['r'])/r; F2=g(x)+eps**2*g(y)
    F3=(B.Yb@b)**2-wall(B.Xb@a,A)[0]
    print(name,'al %.6f'%A,'jac %.1e vort %.1e wall %.1e'%(abs(F1).max(),abs(F2).max(),abs(F3).max()))
    for nm,F in (('jac',F1),('vort',F2)):
        q=abs(F.reshape(N+4,-1)); print('  ',nme(nm),'by r',['%.0e'%z for z in q.max(1)[::4]],'by th',['%.0e'%z for z in q.max(0)[::8]])
    print('   coef x by degree',['%.0e'%max(abs(a[i]) for i,(n,m) in enumerate(B.mx) if n==k) for k in range(0,N+1,2)],'y odd deg',['%.0e'%max(abs(b[i]) for i,(n,m) in enumerate(B.my) if n==k) for k in range(1,N+1,3)])
nme=lambda s:s
rep(v0,'sym')
for s in (.01,.1):
    v,res,mx=solve(B,v,eps,s=s); rep(v,'off %.2f'%s)
EOF
P=/TOOLS/python3
for a in "0.5 16" "0.5 24" "0.5 32"; do set -- $a; timeout 110 $P -I runs/diag2.py $PWD/out/src $1 $2 0.728 > runs/dd_$2.log 2>&1 & done; wait; cat runs/dd_16.log runs/dd_24.log runs/dd_32.log | cut -c1-420

description:
Locate the residual of the off-centre flows at three resolutions

timeout:
120000
````

### TOOL RESULT  2026-12-26T08:43:56

````
[1]   Done                    timeout 110 $P -I runs/diag2.py $PWD/out/src $1 $2 0.728 > runs/dd_$2.log 2>&1
[2]-  Done                    timeout 110 $P -I runs/diag2.py $PWD/out/src $1 $2 0.728 > runs/dd_$2.log 2>&1
[3]+  Done                    timeout 110 $P -I runs/diag2.py $PWD/out/src $1 $2 0.728 > runs/dd_$2.log 2>&1
sym al 0.727997 jac 8.0e-04 vort 3.5e-04 wall 5.4e-05
   jac by r ['4e-04', '5e-04', '8e-04', '3e-04', '2e-04'] by th ['8e-04', '6e-04', '5e-04', '4e-04', '6e-04']
   vort by r ['3e-07', '3e-04', '4e-04', '2e-04', '2e-04'] by th ['7e-05', '4e-04', '2e-04', '3e-04', '2e-04']
   coef x by degree ['2e-17', '4e-17', '1e-17', '3e-17', '4e-17', '3e-17', '3e-17', '2e-17', '4e-18'] y odd deg ['6e-01', '7e-17', '5e-03', '3e-17', '2e-04', '3e-18']
off 0.01 al 0.679596 jac 9.0e-04 vort 6.2e-04 wall 1.6e-04
   jac by r ['2e-04', '3e-04', '8e-04', '3e-04', '2e-04'] by th ['9e-04', '4e-04', '2e-04', '3e-04', '5e-04']
   vort by r ['3e-06', '4e-04', '6e-04', '3e-04', '2e-04'] by th ['1e-04', '6e-04', '3e-04', '4e-04', '1e-04']
   coef x by degree ['1e-04', '2e-03', '3e-03', '2e-03', '2e-03', '9e-04', '4e-04', '1e-04', '2e-05'] y odd deg ['6e-01', '1e-03', '4e-03', '5e-04', '1e-04', '1e-05']
off 0.10 al 0.717090 jac 9.3e-03 vort 7.7e-03 wall 2.4e-03
   jac by r ['1e-03', '4e-03', '9e-03', '6e-03', '2e-03'] by th ['9e-03', '6e-03', '2e-03', '4e-03', '6e-03']
   vort by r ['9e-05', '4e-03', '8e-03', '2e-03', '2e-03'] by th ['1e-03', '6e-03', '5e-03', '4e-03', '2e-03']
   coef x by degree ['2e-03', '3e-02', '3e-02', '2e-02', '1e-02', '4e-03', '1e-04', '3e-04', '4e-05'] y odd deg ['6e-01', '2e-02', '6e-03', '2e-03', '6e-04', '7e-05']
sym al 0.728000 jac 5.5e-05 vort 1.9e-05 wall 1.6e-06
   jac by r ['3e-05', '3e-05', '4e-05', '3e-05', '3e-05', '7e-06', '9e-06'] by th ['6e-05', '4e-05', '3e-05', '4e-05', '3e-05', '4e-05', '4e-05']
   vort by r ['1e-08', '1e-05', '1e-05', '1e-05', '9e-06', '5e-06', '1e-05'] by th ['2e-06', '2e-05', '2e-05', '6e-06', '1e-05', '2e-05', '1e-05']
   coef x by degree ['4e-17', '2e-16', '2e-16', '3e-16', '2e-16', '1e-16', '5e-17', '1e-17', '2e-17', '4e-18', '1e-17', '1e-17', '4e-18'] y odd deg ['6e-01', '1e-16', '5e-03', '6e-17', '2e-04', '2e-17', '1e-05', '6e-18']
off 0.01 al 0.724082 jac 2.2e-04 vort 2.1e-04 wall 5.0e-05
   jac by r ['5e-05', '1e-04', '2e-04', '1e-04', '8e-05', '5e-05', '5e-05'] by th ['2e-04', '2e-04', '2e-04', '6e-05', '1e-04', '1e-04', '1e-04']
   vort by r ['1e-06', '1e-04', '2e-04', '7e-05', '6e-05', '4e-05', '6e-05'] by th ['3e-05', '2e-04', '2e-04', '7e-05', '1e-04', '7e-05', '7e-05']
   coef x by degree ['2e-05', '1e-03', '2e-03', '2e-03', '2e-03', '1e-03', '9e-04', '5e-04', '3e-04', '1e-04', '2e-05', '1e-06', '7e-07'] y odd deg ['6e-01', '9e-04', '5e-03', '6e-04', '2e-04', '1e-04', '2e-05', '7e-06']
off 0.10 al 0.724581 jac 5.1e-03 vort 4.8e-03 wall 1.5e-03
   jac by r ['3e-04', '1e-03', '3e-03', '4e-03', '2e-03', '1e-03', '7e-04'] by th ['5e-03', '3e-03', '3e-03', '1e-03', '3e-03', '3e-03', '3e-03']
   vort by r ['1e-06', '1e-03', '3e-03', '3e-03', '1e-03', '7e-04', '8e-04'] by th ['7e-04', '4e-03', '2e-03', '2e-03', '2e-03', '2e-03', '1e-03']
   coef x by degree ['7e-04', '2e-02', '3e-02', '2e-02', '2e-02', '1e-02', '4e-03', '1e-03', '1e-04', '2e-04', '1e-04', '4e-05', '2e-05'] y odd deg ['6e-01', '1e-02', '6e-03', '4e-03', '8e-04', '6e-04', '2e-04', '1e-04']
sym al 0.728000 jac 3.7e-06 vort 1.1e-06 wall 4.4e-08
   jac by r ['2e-06', '2e-06', '3e-06', '3e-06', '4e-07', '6e-07', '1e-06', '7e-07', '4e-07'] by th ['4e-06', '3e-06', '3e-06', '2e-06', '2e-06', '2e-06', '2e-06', '3e-06', '3e-06']
   vort by r ['4e-10', '5e-07', '4e-07', '9e-07', '4e-07', '4e-07', '5e-07', '4e-07', '4e-07'] by th ['1e-07', '8e-07', '1e-06', '9e-07', '3e-07', '6e-07', '1e-06', '1e-06', '7e-07']
   coef x by degree ['1e-17', '2e-15', '3e-15', '3e-15', '3e-15', '2e-15', '2e-15', '1e-15', '8e-16', '5e-16', '3e-16', '2e-16', '1e-16', '8e-17', '4e-17', '2e-17', '4e-18'] y odd deg ['6e-01', '1e-15', '
[... 1495 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:44:18

````
command:
cd /WORK; export OMP_NUM_THREADS=3
cat > runs/diag3.py <<'EOF'
import sys; sys.path.insert(0,sys.argv[1])
from flows import *
from scipy.linalg import eigh
from scipy.optimize import brentq
PP=np.polynomial.polynomial
eps=float(sys.argv[2]); N=int(sys.argv[3]); a0,a1=float(sys.argv[4]),float(sys.argv[5]); B=Basis(N)
st={'v':solve(B,start(B,.1),eps,al=.4)[0]}
def geo(R,T,v):
    na,nb=len(B.mx),len(B.my); a,b=v[:na],v[na:na+nb]; mx=B.tab(R,T,B.mx,0); my=B.tab(R,T,B.my,1)
    return (mx['r']@a,mx['t']@a/R,eps*(my['r']@b),eps*(my['t']@b)/R,mx,my,a,b)
def form(v,M):
    g,w=np.polynomial.legendre.leggauss(M+N//2+8); r=(g+1)/2; w=w/2; nt=M+N//2+12; t=(np.arange(nt)+.5)*np.pi/nt
    R,T=np.meshgrid(r,t,indexing='ij'); Wt=(w[:,None]*R*np.pi/nt).ravel(); R=R.ravel();T=T.ravel()
    xr,xt,yr,yt,mx,my,a,b=geo(R,T,v); det=xr*yt-xt*yr
    wv=((mx['rt']@a)*xt-(mx['tt']@a)*xr/R+eps*(my['rt']@b)*yt-eps*(my['tt']@b)*yr/R)
    c=PP.polyfit(r**2,wv.reshape(len(r),nt).mean(1),N//2-1); Fp=2*PP.polyval(R**2,PP.polyder(c))/(eps*v[-2])**2
    V=[];Vr=[];Vt=[];md=[]
    for m in range(1,M+1,2):
        v0,d0=rad(m,m,R)
        for n in range(m+2,M+1,2):
            f,d=rad(n,m,R); f=f-v0; d=d-d0; V.append(f*np.cos(m*T));Vr.append(d*np.cos(m*T));Vt.append(-m*f*np.sin(m*T)/R); md.append((n,m))
    V=np.array(V);Vr=np.array(Vr);Vt=np.array(Vt); E=xt**2+yt**2; G=xr**2+yr**2; F=xr*xt+yr*yt
    A=(Vr*(Wt*E/det))@Vr.T+(Vt*(Wt*G/det))@Vt.T-(Vr*(Wt*F/det))@Vt.T-(Vt*(Wt*F/det))@Vr.T+(V*(Wt*det*Fp))@V.T
    w_,U=eigh(A,(V*(Wt*det))@V.T,subset_by_index=[0,1]); return w_,U[:,0],md
def lam(al): st['v']=solve(B,st['v'],eps,al=al)[0]; st['e']=form(st['v'],M); return st['e'][0][0]
M=N
al=brentq(lam,a0,a1,xtol=1e-7); w_,u,md=st['e']; v=st['v']
print(eps,N,'crossing al %.7f'%al,w_,'coef',['%.0e'%max(abs(u[i])/abs(u).max() for i,(n,m) in enumerate(md) if n==k) for k in range(3,M+1,4)])
# H=sum u sin(m t)/m f ; displacement (dr = H_t/r, r dth = -H_r) ; psi=(1-r^2)/2 -> phi = r*dr up to sign
def disp(R,T):
    Ht=0;Hr=0
    for c,(n,m) in zip(u,md):
        f,d=rad(n,m,R); f0,d0=rad(m,m,R); Ht=Ht+c*(f-f0)*np.cos(m*T); Hr=Hr+c*(d-d0)*np.sin(m*T)/m
    xr,xt,yr,yt,*_=geo(R,T,v); return xr*Ht/R-xt*Hr,(yr*Ht/R-yt*Hr)/eps
dx,dy=disp(B.R,B.T); w=np.sqrt(B.R)
ca,ra=np.linalg.lstsq(B.X['v']*w[:,None],dx*w,rcond=None)[:2]; cb,rb=np.linalg.lstsq(B.Y['v']*w[:,None],dy*w,rcond=None)[:2]
s0=B.X0@ca; print('fit err',ra,rb,'offset',s0); ca/=s0; cb/=s0
print('pred dx/s by degree',['%.0e'%max(abs(ca[i]) for i,(n,m) in enumerate(B.mx) if n==k) for k in range(0,N+1,2)])
# residual of linearised equations for the predicted displacement
h=1e-5; na=len(ca)
def resid(z):
    a,b,j,A=z[:na],z[na:-2],z[-2],z[-1]; x={q:B.X[q]@a for q in B.X}; y={q:B.Y[q]@b for q in B.Y}; r=B.R
    g=lambda e:(e['rtt']*e['t']-e['ttt']*e['r'])/r
    return (x['r']*y['t']-x['t']*y['r'])/r-j, g(x)+eps**2*g(y), (B.Yb@b)**2-wall(B.Xb@a,A)[0]
d=np.concatenate([ca,cb,[0,0]])*h
for nm,p,q in zip(('jac','vort','wall'),resid(v+d),resid(v-d)): z=(p-q)/(2*h); print('  lin resid',nm,'max %.1e rms %.1e'%(abs(z).max(),np.sqrt((z**2).mean())))
EOF
P=/TOOLS/python3
for n in 16 24 32; do timeout 110 $P -I runs/diag3.py $PWD/out/src 0.5 $n 0.71 0.75 > runs/dz_$n.log 2>&1 & done; wait; cat runs/dz_*.log | cut -c1-420

description:
Compare solver displacement with the one predicted from the kernel eigenfunction

timeout:
120000
````

### TOOL RESULT  2026-12-26T08:44:25

````
[1]   Done                    timeout 110 $P -I runs/diag3.py $PWD/out/src 0.5 $n 0.71 0.75 > runs/dz_$n.log 2>&1
[2]-  Done                    timeout 110 $P -I runs/diag3.py $PWD/out/src 0.5 $n 0.71 0.75 > runs/dz_$n.log 2>&1
[3]+  Done                    timeout 110 $P -I runs/diag3.py $PWD/out/src 0.5 $n 0.71 0.75 > runs/dz_$n.log 2>&1
0.5 16 crossing al 0.7370033 [-1.66974484e-05  4.50023757e+01] coef ['1e+00', '6e-01', '3e-01', '5e-02']
fit err [0.59300602] [0.12348005] offset -43.51741768309674
pred dx/s by degree ['1e-05', '1e-01', '2e-01', '2e-01', '2e-01', '1e-01', '1e-01', '7e-02', '1e-02']
  lin resid jac max 2.3e-01 rms 3.4e-02
  lin resid vort max 3.3e+00 rms 3.8e-01
  lin resid wall max 2.9e-03 rms 1.5e-03
0.5 24 crossing al 0.7344279 [-1.70431571e-05  4.33786952e+01] coef ['1e+00', '6e-01', '3e-01', '1e-01', '4e-02', '7e-03']
fit err [0.05137486] [0.0095784] offset -51.19985416105439
pred dx/s by degree ['1e-06', '9e-02', '2e-01', '2e-01', '2e-01', '1e-01', '1e-01', '7e-02', '5e-02', '3e-02', '2e-02', '1e-02', '2e-03']
  lin resid jac max 7.5e-02 rms 9.5e-03
  lin resid vort max 1.5e+00 rms 1.4e-01
  lin resid wall max 4.9e-04 rms 2.5e-04
0.5 32 crossing al 0.7343738 [-1.70037952e-05  4.33212999e+01] coef ['1e+00', '6e-01', '3e-01', '1e-01', '4e-02', '1e-02', '5e-03', '9e-04']
fit err [0.00181224] [0.00032994] offset -52.53533274020931
pred dx/s by degree ['1e-07', '8e-02', '1e-01', '2e-01', '2e-01', '1e-01', '1e-01', '7e-02', '5e-02', '3e-02', '2e-02', '1e-02', '1e-02', '6e-03', '4e-03', '2e-03', '3e-04']
  lin resid jac max 1.7e-02 rms 1.9e-03
  lin resid vort max 4.3e-01 rms 3.3e-02
  lin resid wall max 6.6e-05 rms 3.4e-05
````

### TOOL CALL Bash  2026-12-26T08:44:38

````
command:
cd /WORK
cat > out/src/refine.py <<'EOF'
"""Continue a stored off-centre flow to higher resolution and store it. Usage: refine.py SRC_DIR IN.json KEY S N1,N2,.. OUT_PREFIX"""
import sys, json; sys.path.insert(0,sys.argv[1])
import numpy as np
from flows import Basis, solve, pad
D=json.load(open(sys.argv[2])); eps=D['eps']; s=float(sys.argv[4]); v=np.array(D[sys.argv[3]]); B0=Basis(D['N'])
for N in [int(q) for q in sys.argv[5].split(',')]:
    B=Basis(N); v,res,mx=solve(B,pad(B0,v,B),eps,s=s,it=8); B0=B
    print('eps %g s %g N %d al %.8f res %.1e max %.1e'%(eps,s,N,v[-1],res,mx),flush=True)
    json.dump({'eps':eps,'N':N,'s':s,'off':v.tolist()},open(sys.argv[6]+'_%d.json'%N,'w'))
EOF
export OMP_NUM_THREADS=8; P=/TOOLS/python3
setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/n40_0.5.json off0.05 0.05 48,56,64 runs/f/r5a > runs/f/r5a.log 2>&1 &
setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/n40_0.5.json off0.10 0.10 48,56,64 runs/f/r5b > runs/f/r5b.log 2>&1 &
sleep 60; cat runs/f/r5*.log
cat >> notes.md <<'EOF'
08:50 proof.md first full draft written (out/). Slow convergence of off-centre numerics explained: kernel eigenfunction has broad geometric spectrum (runs/diag3.py). High-N runs: runs/f/r5a,b.
TODO: self-attack proof, verify.py, README, summary.json, sources, log, final searches.
EOF
date -u

description:
Start higher-resolution off-centre runs in the background

timeout:
90000
````

### TOOL RESULT  2026-12-26T08:45:39

````
[1]-  Done                    setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/n40_0.5.json off0.05 0.05 48,56,64 runs/f/r5a > runs/f/r5a.log 2>&1
[2]+  Done                    setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/n40_0.5.json off0.10 0.10 48,56,64 runs/f/r5b > runs/f/r5b.log 2>&1
eps 0.5 s 0.05 N 48 al 0.73467620 res 1.9e-05 max 2.8e-04
eps 0.5 s 0.05 N 56 al 0.73549398 res 6.6e-06 max 1.2e-04
eps 0.5 s 0.05 N 64 al 0.73565449 res 2.0e-06 max 3.8e-05
eps 0.5 s 0.1 N 48 al 0.73720775 res 8.2e-05 max 9.0e-04
eps 0.5 s 0.1 N 56 al 0.73895899 res 3.4e-05 max 4.8e-04
eps 0.5 s 0.1 N 64 al 0.73954824 res 1.3e-05 max 2.3e-04
Sat Dec 26 08:45:38 UTC 2026
````

### TOOL CALL Bash  2026-12-26T08:47:16

````
command:
cd /WORK; P=/TOOLS/python3
cat > out/src/symflows.py <<'EOF'
"""Symmetric flows for the certificate file. Usage: symflows.py SRC_DIR OUT EPS N AL1,AL2,.."""
import sys, json; sys.path.insert(0,sys.argv[1])
from flows import Basis, solve, start
import numpy as np
eps=float(sys.argv[3]); N=int(sys.argv[4]); B=Basis(N); v=solve(B,start(B,.1),eps,al=.35)[0]; out=[]
for al in [float(q) for q in sys.argv[5].split(',')]:
    v,res,mx=solve(B,v,eps,al=al); print(eps,al,'res %.1e max %.1e'%(res,mx),flush=True); out.append({'eps':eps,'N':N,'al':al,'v':v.tolist()})
json.dump(out,open(sys.argv[2],'w'))
EOF
export OMP_NUM_THREADS=8
setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/r5b_64.json off 0.10 72,80 runs/f/r5b > runs/f/r5b80.log 2>&1 &
export OMP_NUM_THREADS=3
AL=$(python3 -c "import json;print(json.load(open('runs/f/r5b_64.json'))['off'][-1])")
(timeout 100 $P -I out/src/symflows.py $PWD/out/src runs/f/s5.json 0.5 32 0.70,$AL,0.77 & timeout 100 $P -I out/src/symflows.py $PWD/out/src runs/f/s1.json 0.1 26 0.55 & timeout 100 $P -I out/src/symflows.py $PWD/out/src runs/f/s05.json 0.05 26 0.55 & wait %2 %3 %4) 2>&1 | grep res
python3 -I - <<'EOF'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r(r"smooth jointly in all variables for $\alpha\in[1/4,3/5]$ and $\varepsilon\in[0,\varepsilon_J]$, such that", r"smooth jointly in the space variables, $\alpha\in[1/4,3/5]$ and $\varepsilon^2\in[0,\varepsilon_J^2]$, such that")
r(r"Then $g(0)=0$ and $g-\mathrm{id}=O(\varepsilon^{2J+2})$ in $C^\infty$.", r"Then $g(0)=0$ and $g-\mathrm{id}=O(\varepsilon^{2J+2})$ in $C^\infty$ on the range of $\psi^{(J)}$. For $s\le I_1$ this is the induction statement. The range may exceed $I_1$, but only by $O(\varepsilon^2)$. There the lower Taylor coefficients of $g-\mathrm{id}$ in $\varepsilon^2$ are smooth functions of $s$ that vanish for $s\le I_1$, so with all derivatives they are smaller than any power of $\varepsilon$.")
r(r"It depends continuously on $\psi$ in $C^\infty$, and its", r"It depends continuously on $\psi$ in $C^\infty$, and smoothly on parameters if $\psi$ does. Its")
r(r"away from it.","away from it.")
r(r"$$\int_0^1DN_0(\xi+\theta(\xi_h-\xi))d\theta\,[D_h\xi]=-\frac{N_h(\xi_h)-N_0(\xi_h)}h\cdot 1+\frac{N_h(\xi_h)-N_0(\xi)}{h}=-\frac{(N_h-N_0)(\xi_h)}h ,$$", r"$$\int_0^1DN_0(\xi+\theta(\xi_h-\xi))d\theta\,[D_h\xi]=\frac{N_0(\xi_h)-N_0(\xi)}h=-\frac{(N_h-N_0)(\xi_h)}h ,$$")
r(r"and recover $t$ derivatives from the formula for $\partial_t^2\varphi$.", r"and recover $t$ derivatives from the formula for $\partial_t^2\varphi$. Testing with $\eta^2\varphi$, which also has zero mean, shows that $\|\varphi\|_{H^1(\Omega')}$ may be replaced by the $L^2$ norm of $\varphi$ on a slightly larger window plus the norm of $g$.")
r(r"and $\Theta-\mathrm{id}=O(\varepsilon^2)$ in $C^1$.", r"and $\Theta-\mathrm{id}=O(\varepsilon^2)$ in $C^1$, because $\psi_{app}$ and so $X_{app}$ are smooth in $\varepsilon^2$.")
r(r"The norm of $\mathcal P(\mu)^{-1}$ is bounded for large $|\mathrm{Im}\,\mu|$ in the strip", r"For $|\mathrm{Im}\,\mu|\ge1$ we have $|\mu\pm n|\ge1$, so the proof of Lemma 10(i) bounds $\mathcal P(\mu)^{-1}$ uniformly in this part of the strip,")
r(r"Also $|\gamma|\le C(1+|\mu|)\|f\|$ and", r"Also $|\gamma|\le C(1+|\mu|)\|f\|$ (use $|\langle g_f\rangle|\le\|g_f\|$) and")
open(p,'w').write(s)
EOF
grep -n "in this part of the strip" out/proof.md | cut -c1-60; grep -c ";" out/proof.md; cat runs/f/r5b80.log; date -u

description:
Fix proof wording and compute certificate flows in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-26T08:47:19

````
[1]+  Done                    setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/r5b_64.json off 0.10 72,80 runs/f/r5b > runs/f/r5b80.log 2>&1
0.05 0.55 res 5.7e-08 max 5.5e-07
0.1 0.55 res 5.8e-08 max 5.7e-07
0.5 0.7 res 1.3e-07 max 1.4e-06
0.5 0.7395482368712101 res 5.1e-07 max 5.5e-06
0.5 0.77 res 1.4e-06 max 1.6e-05
208:Take the transform $\hat\varphi(\mu)=\int e^{-\mu t}\chi
0
Sat Dec 26 08:47:19 UTC 2026
````

### TOOL CALL Bash  2026-12-26T08:48:35

````
command:
cd /WORK; cat runs/f/r5b80.log
cat > out/src/make_certificate.py <<'EOF'
"""Collect the stored flows in one file. Usage: make_certificate.py OUT OFF.json SYM1.json SYM2.json ..  Numbers are kept to 13 digits."""
import sys, json
f=lambda v:[float('%.13g'%x) for x in v]
o=json.load(open(sys.argv[2])); D={'off':{'eps':o['eps'],'N':o['N'],'s':o['s'],'v':f(o['off'])},'sym':[]}
for p in sys.argv[3:]:
    for q in json.load(open(p)): q['v']=f(q['v']); D['sym'].append(q)
json.dump(D,open(sys.argv[1],'w'))
EOF
cat > out/verify.py <<'EOF'
#!/usr/bin/env python3
"""Checks for "Two (in fact three) isochronal steady Euler flows in one vessel".
Run:  python3 -I verify.py   (from this folder, needs numpy, scipy, sympy, mpmath, and flows.json)
The theorem is proved by hand in proof.md. This program
 - checks in exact arithmetic the closed identities on which the proof rests (marked EXACT),
 - checks numerically stored flows and eigenvalues that illustrate the theorem (marked NUMERICAL, not part of the proof).
It shares no code with the solver in src/. Each claim contains negative controls: wrong inputs that must be rejected."""
import json, os, sys
import numpy as np, sympy as S, mpmath as mp
from scipy.linalg import eigh
HERE=os.path.dirname(os.path.abspath(__file__)); RES={}
def check(n,name,ok): RES.setdefault(n,[]).append(bool(ok)); print('   [%s] %s'%('ok' if ok else 'FAILED',name),flush=True)
x,p,al,t,r=S.symbols('x p alpha t r',positive=True); R0=S.Rational
rho=x**2+p**2; j=1-al+al*rho; nu=1/j; Yal=(1-al+al*x**2)*p+al*p**3/3; q=1-rho; psi0=q-al*q**2/2
zero=lambda e:S.simplify(S.together(e))==0
dY=lambda f:S.diff(f,p)*nu
Mop=lambda f:S.diff(nu*S.diff(f,p),p)+2*al*nu**2*f          # L = nu*Mop
def mean(f):
    """circle mean of a polynomial in x,p as a polynomial in t=radius^2 (exact)"""
    out=0
    for (a,b),c in S.Poly(S.expand(f),x,p).terms():
        if a%2 or b%2: continue
        out+=c*S.gamma(R0(a+1,2))*S.gamma(R0(b+1,2))/(S.pi*S.gamma(R0(a+b,2)+1))*t**((a+b)//2)
    return S.expand(S.simplify(out))

# ---------------------------------------------------------------- map evaluation for stored flows
def jac_jets(k,a,b,z):
    """Jacobi polynomial P_k^(a,b)(z) with first and second derivative, three-term recurrence"""
    P0=[np.ones_like(z),0*z,0*z]; P1=[(a+1)+(a+b+2)*(z-1)/2,0*z+(a+b+2)/2,0*z]
    if k==0: return P0
    for n in range(2,k+1):
        c=2*n+a+b; A=2*n*(n+a+b)*(c-2); B=(c-1)*c*(c-2); C=(c-1)*(a*a-b*b); D=2*(n+a-1)*(n+b-1)*c
        P2=[((B*z+C)*P1[0]-D*P0[0])/A,((B*z+C)*P1[1]+B*P1[0]-D*P0[1])/A,((B*z+C)*P1[2]+2*B*P1[1]-D*P0[2])/A]; P0,P1=P1,P2
    return P1
def rad(n,m,s):
    k=(n-m)//2; z=2*s*s-1; f,g,h=jac_jets(k,0,m,z); d1=4*s*g; d2=4*g+16*s*s*h
    a=s**m; b=m*s**(m-1) if m else 0*s; c=m*(m-1)*s**(m-2) if m>1 else 0*s
    return a*f, b*f+a*d1, c*f+2*b*d1+a*d2
def modes(N): X=[(n,m) for m in range(N+1) for n in range(m,N+1,2)]; return X,[o for o in X if o[1]>0]
def jets(N,v,eps,s,th):
    """x and y=eps*Y with all derivatives up to order two in (r,theta)"""
    mx,my=modes(N); K=('v','r','t','rr','rt','tt'); X={k:0. for k in K}; Y={k:0. for k in K}
    for md,co,Z,odd,f in ((mx,v[:len(mx)],X,0,1.),(my,v[len(mx):-2],Y,1,eps)):
        for (n,m),c in zip(md,co):
            a,b,d=rad(n,m,s); C,Sn=np.cos(m*th),np.sin(m*th); T=(Sn,m*C,-m*m*Sn) if odd else (C,-m*Sn,-m*m*C); c=c*f
            Z['v']=Z['v']+c*a*T[0]; Z['r']=Z['r']+c*b*T[0]; Z['t']=Z['t']+c*a*T[1]; Z['rr']=Z['rr']+c*d*T[0]; Z['rt']=Z['rt']+c*b*T[1]; Z['tt']=Z['tt']+c*a*T[2]
    return X,Y
def laplace_psi(X,Y,s):
    """Laplacian of psi=(1-r^2)/2 carried by the map, from the chain rule in physical coordinates"""
    d=X['r']*Y['t']-X['t']*Y['r']; dr=X['rr']*Y['t']+X['r']*Y['rt']-X['rt']*Y['r']-X['t']*Y['rr']; dt=X['rt']*Y['t']+X['r']*Y['tt']-X['tt']*Y['r']-X['t']*Y['rt']
    P=-s*Y['t']/d; Q=s*X['t']/d
    Pr=-(Y['t']+s*Y['rt'])/d-P*dr/d; Pt=-s*Y['tt']/d-P*dt/d; Qr=(X['t']+s*X['rt'])/d-Q*dr/d; Qt=s*X['tt']/d-Q*dt/d
    return (Pr*Y['t']-Pt*Y['r']-Qr*X['t']+Qt*X['r'])/d, d/s
def quality(N,v,eps,alpha,c=None):
    """largest relative errors: vorticity not constant on level curves, Jacobian not constant, wall mismatch"""
    c=2*alpha/3 if c is None else c
    s=np.linspace(.05,1,24); th=(np.arange(97)+.37)*2*np.pi/97; Rg,T=np.meshgrid(s,th,indexing='ij')
    X,Y=jets(N,v,eps,Rg,T); L,d=laplace_psi(X,Y,Rg)
    vort=np.max(np.ptp(L,axis=1)/abs(L.mean(1))); jc=np.ptp(d)/d.mean()
    xb,yb=X['v'][-1],Y['v'][-1]; qq=np.maximum(1-xb*xb,0); wall=np.max(abs(abs(yb)-eps*(np.sqrt(qq)-c*qq**1.5)))/eps
    return vort,jc,wall,d.min()
def odd_eigs(N,v,eps,M):
    """two lowest eigenvalues of -Laplace+F'(psi) on functions odd in x, even in y (Galerkin)"""
    g,w=np.polynomial.legendre.leggauss(M+N//2+8); s=(g+1)/2; w=w/2; nt=2*(M+N//2+12); th=(np.arange(nt)+.5)*2*np.pi/nt
    Rg,T=np.meshgrid(s,th,indexing='ij'); X,Y=jets(N,v,eps,Rg,T); L,d=laplace_psi(X,Y,Rg); W=w[:,None]*Rg*2*np.pi/nt
    cf=np.polynomial.polynomial.polyfit(s*s,L.mean(1),N//2-1); V=-2*np.polynomial.polynomial.polyval(Rg**2,np.polynomial.polynomial.polyder(cf))
    xr,xt,yr,yt=X['r'],X['t']/Rg,Y['r'],Y['t']/Rg; B=[]
    for m in range(1,M+1,2):
        a0,b0,_=rad(m,m,Rg)
        for n in range(m+2,M+1,2): a,b,_=rad(n,m,Rg); B.append([((a-a0)*np.cos(m*T)),((b-b0)*np.cos(m*T)),(-m*(a-a0)/Rg*np.sin(m*T))])
    f,fr,ft=[np.array([o[i].ravel() for o in B]) for i in range(3)]
    gx=((fr*yt.ravel()-ft*yr.ravel())/d.ravel()); gy=((-fr*xt.ravel()+ft*xr.ravel())/d.ravel()); W=(W*d).ravel()
    A=(gx*W)@gx.T+(gy*W)@gy.T+(f*(W*V.ravel()))@f.T; return eigh(A,(f*W)@f.T,eigvals_only=True,subset_by_index=[0,1])

def claim1(D):
    print('CLAIM 1 (Theorem, proved in proof.md): some thin two-humped vessel carries three non-proportional isochronal flows.')
    th=S.symbols('theta',real=True); a,e=S.symbols('a e',positive=True); X=S.cos(th); Y=e*(S.sin(th)-2*a/3*S.sin(th)**3)
    check(1,'EXACT wall velocity is (-sin, eps cos (1-2 al sin^2))',zero(S.diff(X,th)+S.sin(th)) and zero(S.diff(Y,th)-e*S.cos(th)*(1-2*a*S.sin(th)**2)))
    check(1,'EXACT chart maps the unit circle to the wall',zero(S.expand(Yal.subs(x,S.sqrt(1-p**2))-(p-2*al/3*p**3))))
    o=D['off']; v=np.array(o['v']); A=v[-1]; vort,jc,wall,dm=quality(o['N'],v,o['eps'],A)
    print('   off-centre flow, eps=%g, al=%.7f: vorticity spread on level curves %.1e, Jacobian spread %.1e, wall error %.1e'%(o['eps'],A,vort,jc,wall))
    check(1,'NUMERICAL off-centre flow satisfies all equations to 2e-3',max(vort,jc,wall)<2e-3 and dm>0 and A>.5)
    X,Y=jets(o['N'],v,o['eps'],np.array([0.]),np.array([0.])); check(1,'NUMERICAL its stagnation point is at x=%.4f, the mirror image has it at x=%.4f'%(X['v'][0],-X['v'][0]),abs(X['v'][0])>.09)
    s=[k for k in D['sym'] if abs(k['al']-A)<1e-6 and k['eps']==o['eps']][0]; u=np.array(s['v']); vv,jj,ww,dd=quality(s['N'],u,s['eps'],A)
    X,Y=jets(s['N'],u,s['eps'],np.array([0.]),np.array([0.]))
    check(1,'NUMERICAL symmetric flow in the same vessel, errors %.1e, stagnation point at the centre'%max(vv,jj,ww),max(vv,jj,ww)<2e-3 and dd>0 and abs(X['v'][0])<1e-10)
    bad=v.copy(); bad[1]*=1.05; check(1,'control: a flow with one coefficient changed by 5 percent is rejected',max(quality(o['N'],bad,o['eps'],A)[:3])>2e-3)
    check(1,'control: a wall with sin^3 coefficient al/2 is rejected',quality(o['N'],v,o['eps'],A,c=A/2)[2]>2e-3)

def claim2(D):
    print('CLAIM 2 (Lemmas 2 and 3): the limit flow is isochronal, and every order in eps^2 is solvable by smooth functions.')
    check(2,'EXACT dY/dp = j, psi0_Y = -2p, psi0_YY = -2/j',zero(S.diff(Yal,p)-j) and zero(dY(psi0)+2*p) and zero(dY(dY(psi0))+2*nu))
    check(2,'EXACT d(psi0)/d(rho) = -j, so the area function is pi(I1-s)',zero(S.diff(psi0,p)+2*p*j) and zero(S.diff(psi0,x)+2*x*j))
    e=1-al+al*x**2-al*p**2; check(2,'EXACT kernel element e of L',zero(Mop(e))); check(2,'control: 1-al+al x^2+al p^2 is not in the kernel',not zero(Mop(e+2*al*p**2)))
    ok1=ok2=ok3=ok4=ok5=True; T=S.Symbol('T',positive=True)
    for n in range(6):
        K=rho**(n+1)/(n+1); f=-K+2*p*S.integrate(S.expand((x**2+r**2)**n),(r,0,p))
        ok1&=mean(f)==0; ok2&=zero(Mop(f)-(2*nu*rho**n-2*al*nu**2*K))
        m0=mean(x**(2*n)); ok3&=S.expand(mean(x**(2*n)*e)-((1-al+al*t)*m0-al*S.integrate(m0.subs(t,T),(T,0,t))))==0
        w=S.expand(S.integrate(S.expand((1-1+p**2-r**2)**n),(r,0,p))*2*p); edge=S.expand((f+S.Rational(1,n+1)).subs(x,S.sqrt(1-p**2)))
        # k(s)=(1-s)^n gives the wall value -K(1)+2p int (p^2-r^2)^n
        k=S.expand((1-x**2-r**2)**n); Kn=S.integrate((1-T)**n,(T,0,rho)); g=-Kn+2*p*S.integrate(k,(r,0,p)); ok4&=S.expand(g.subs(x,S.sqrt(1-p**2))-(-R0(1,n+1)+w))==0
        cn=S.binomial(2*n,n)/S.Integer(4)**n; dn=S.integrate(S.expand((1-r**2)**n),(r,0,1)); ok5&=(m0==cn*t**n) and cn*dn==R0(1,2*n+1)
    check(2,'EXACT phi_k has zero mean, n<6',ok1); check(2,'EXACT L phi_k is a function of rho, n<6',ok2); check(2,'EXACT mean of a(x)e, n<6',ok3)
    check(2,'EXACT wall values of phi_k, n<6',ok4); check(2,'EXACT c_n d_n = 1/(2n+1), n<6',ok5)
    M0=S.Function('m')(t); jj=1-al+al*t; MM=S.Symbol('c')*jj; check(2,'EXACT j M\' - al M = j^2 (M/j)\'',zero(jj*S.diff(M0,t)-al*M0-jj**2*S.diff(M0/jj,t)))
    err=[]
    for ep in (.1,.05):
        k=[k for k in D['sym'] if k['eps']==ep][0]; a=k['al']; s=np.linspace(.1,1,40); X,_=jets(k['N'],np.array(k['v']),ep,s,0*s)
        I=(1-a/2)*s*s; ro=(-(1-a)+np.sqrt((1-a)**2+2*a*I))/a; err.append(abs(X['v']-np.sqrt(ro)).max())
    print('   distance of the exact flow from the limit flow at eps=0.1, 0.05: %.3e, %.3e, ratio %.2f'%(err[0],err[1],err[0]/err[1]))
    check(2,'NUMERICAL the correction is of order eps^2 (ratio near 4)',3.3<err[0]/err[1]<4.7)

def claim3(D):
    print('CLAIM 3 (Lemmas 5 and 6): the leading form is coercive on even-even functions with zero circle means, also for al slightly above 1/2.')
    ok=True; bad=False; X=S.Symbol('X',positive=True)
    def rhs(f):
        out=0
        for (a,b),c in S.Poly(S.expand(S.diff(f,p)),x,p).terms():   # x^a p^b with a even, b odd
            i1=X**(a+b)*S.gamma(R0(a+1,2))*S.gamma(R0(b+1,2))/(2*S.gamma(R0(a+b,2)+1)); i2=S.sqrt(S.pi)*S.gamma(R0(b,2)+1)/(2*S.gamma(R0(b+3,2)))
            out+=c*X*i1*i2
        return S.simplify(-2/S.pi*out)
    c=S.symbols('c0:4')
    for m,k in ((1,0),(1,1),(2,0),(2,2),(3,0),(3,1)):
        f=S.expand(S.re(S.expand((x+S.I*p)**(2*m)))*rho**k); ok&=mean(f)==0 and S.simplify(f.subs({p:0,x:X})-rhs(f))==0
    f=rho; bad=S.simplify(f.subs({p:0,x:X})-rhs(f))!=0
    check(3,'EXACT trace identity on zero-mean polynomials up to degree 8',ok); check(3,'control: it fails for rho, which has nonzero mean',bad)
    def low(a,N,m0):
        g,w=np.polynomial.legendre.leggauss(N+10); s=(g+1)/2; w=w/2; nt=2*N+20; th=(np.arange(nt)+.5)*2*np.pi/nt; Rg,T=np.meshgrid(s,th,indexing='ij'); W=(w[:,None]*Rg*2*np.pi/nt).ravel(); V=[];Vp=[]
        for m in range(m0,N+1,2):
            a0,b0,_=rad(m,m,Rg)
            for n in range(m+2,N+1,2): f,d,_=rad(n,m,Rg); f=f-a0; d=d-b0; V.append((f*np.cos(m*T)).ravel()); Vp.append((d*np.sin(T)*np.cos(m*T)-m*f/Rg*np.sin(m*T)*np.cos(T)).ravel())
        V=np.array(V);Vp=np.array(Vp); n_=(1/(1-a+a*Rg**2)).ravel(); return eigh((Vp*(W*n_))@Vp.T-(V*(W*2*a*n_**2))@V.T,(Vp*W)@Vp.T+(V*W)@V.T,eigvals_only=True,subset_by_index=[0,0])[0]
    L=[low(a,30,2) for a in (.4,.5,.55,.6)]; print('   lowest even ratio at al=0.4,0.5,0.55,0.6: '+', '.join('%.4f'%z for z in L)); check(3,'NUMERICAL even class stays coercive (Galerkin values, not a proof)',min(L)>.5)
    L0=low(.6,30,0); print('   with circle means allowed, al=0.6: %.4f'%L0); check(3,'control: without the zero-mean condition coercivity fails at al=0.6',L0<0)

def claim4(D):
    print('CLAIM 4 (Lemma 7): the lowest odd eigenvalue is positive below al=1/2 and negative above, so it crosses zero.')
    f=1-rho; check(4,'EXACT d_p(nu f_p)+2 al nu^2 f = -2 nu^2 (1-2al(1-x^2)) for f=1-rho',zero(Mop(f)+2*nu**2*(1-2*al*(1-x**2))))
    check(4,'control: the same with 1-al(1-x^2) fails',not zero(Mop(f)+2*nu**2*(1-al*(1-x**2))))
    e=1-al+al*x**2-al*p**2; check(4,'EXACT wall value of e is 1-2al(1-x^2)',zero(S.expand(e.subs(p,S.sqrt(1-x**2)))-(1-2*al*(1-x**2))))
    z=S.Function('z')(p); g=e*z; check(4,'EXACT Jacobi identity: nu g_p^2-2al nu^2 g^2 = nu e^2 z_p^2 + d_p(nu e e_p z^2)',zero(nu*S.diff(g,p)**2-2*al*nu**2*g**2-nu*e**2*S.diff(z,p)**2-S.diff(nu*e*S.diff(e,p)*z**2,p)))
    out=[]
    for k in sorted([k for k in D['sym'] if k['eps']==.5],key=lambda k:k['al']):
        v=np.array(k['v']); Q=max(quality(k['N'],v,k['eps'],k['al'])[:3]); w=odd_eigs(k['N'],v,k['eps'],30); out.append((k['al'],w[0],w[1],Q)); print('   eps=0.5 al=%.4f: odd eigenvalues %.3f, %.3f (flow errors %.0e)'%(k['al'],w[0],w[1],Q))
    check(4,'NUMERICAL sign change at eps=0.5, second eigenvalue positive',out[0][1]>.5 and out[-1][1]<-.5 and min(o[2] for o in out)>5 and max(o[3] for o in out)<1e-3)

def claim5(D):
    print('CLAIM 5 (Lemma 10): at the stagnation point the common-period constraint leaves only integer exponents.')
    mp.mp.dps=30; ok=True; ctrl=True
    for mu,a1,a2 in ((mp.mpc('1.3','.7'),1,3),(mp.mpf('.5'),2,mp.mpf('.5')),(mp.mpc('2.4','-3'),mp.mpf('.7'),1),(mp.mpf('3.7'),1,mp.mpf('2.5')),(mp.mpc('-1.5','1'),1,2)):
        n=400; ww=[1/(a1*mp.cos(2*mp.pi*i/n)**2+a2*mp.sin(2*mp.pi*i/n)**2) for i in range(n)]; Dd=1/mp.sqrt(mp.mpf(a1)*a2)
        rh=[w**((2-mu)/2) for w in ww]; g=[mp.mpf(0)]*n; E=[mp.expjpi(2*mp.mpf(i)/n) for i in range(n)]
        for m in range(-70,71,2):
            c=sum(rh[i]*E[(-m*i)%n] for i in range(n))/n/(mu*mu-m*m); g=[g[i]+c*E[(m*i)%n] for i in range(n)]
        val=sum(g[i]*ww[i]**(mu/2)*ww[i] for i in range(n))/n/Dd; ok&=abs(val-Dd/mu**2)<1e-12*abs(val); ctrl&=abs(val-Dd/(mu**2+1))>1e-3*abs(val)
    check(5,'NUMERICAL (30 digits) mean of g_1 equals D/mu^2 at five complex exponents',ok); check(5,'control: D/(mu^2+1) is rejected',ctrl)
    a,b=S.symbols('a b',positive=True); ok=True
    for n in range(1,8):
        cs=S.symbols('c0:%d'%(n+1)); G=S.Symbol('G'); P=sum(cs[i]*x**i*p**(n-i) for i in range(n+1)); L=a*S.diff(P,x,2)+b*S.diff(P,p,2)-(G*rho**((n-2)//2) if n%2==0 else 0)
        eq=S.Poly(S.expand(L),x,p).coeffs() if S.expand(L)!=0 else []; eq=list(eq)+([S.expand(mean(P)/t**(n//2))] if n%2==0 else [])
        M=S.Matrix([[S.diff(E,c) for c in cs+(G,)] for E in eq]) if eq else S.zeros(1,n+2)
        ok&=(n+1+(1 if n%2==0 else 0)-M.rank())==2
    check(5,'EXACT for degree n=1..7 exactly two zero-mean polynomials with P(pi) a multiple of R^(n-2)',ok)
    f=x**2-p**2; check(5,'EXACT x^2-p^2 and xp are the ones of degree two',mean(f)==0 and mean(x*p)==0 and S.diff(a*S.diff(f,x,2)+b*S.diff(f,p,2),x)==0)

if __name__=='__main__':
    D=json.load(open(os.path.join(HERE,'flows.json')))
    for c in (claim1,claim2,claim3,claim4,claim5): c(D)
    print('\nSummary (the general statements are proved in proof.md, the lines below report the checks above)')
    for n in sorted(RES): print('CLAIM %d: %s'%(n,'PASS' if all(RES[n]) else 'FAIL'))
    sys.exit(0 if all(all(v) for v in RES.values()) else 1)
EOF
ls -la runs/f/*.json | awk '{print $5,$9}'; f80=runs/f/r5b_80.json; [ -f $f80 ] || f80=runs/f/r5b_64.json
python3 -I out/src/make_certificate.py out/flows.json $f80 runs/f/s5.json runs/f/s1.json runs/f/s05.json; ls -la out/flows.json
cd out; export OMP_NUM_THREADS=4; (time timeout 110 python3 -I verify.py) > ../runs/ver.log 2>&1; tail -n 65 ../runs/ver.log

description:
Write and run the checker with the certificate flows

timeout:
120000
````

### TOOL RESULT  2026-12-26T08:48:42

````
eps 0.5 s 0.1 N 72 al 0.73967568 res 4.6e-06 max 9.2e-05
21917 runs/f/e2_16.json
46583 runs/f/e2_24.json
70978 runs/f/e2_30.json
46569 runs/f/e3_24.json
46553 runs/f/e5_24.json
61646 runs/f/n40_0.2.json
61662 runs/f/n40_0.3.json
61676 runs/f/n40_0.5.json
29264 runs/f/r5a_48.json
39464 runs/f/r5a_56.json
51248 runs/f/r5a_64.json
29226 runs/f/r5b_48.json
39436 runs/f/r5b_56.json
51187 runs/f/r5b_64.json
64452 runs/f/r5b_72.json
9077 runs/f/s05.json
9085 runs/f/s1.json
40358 runs/f/s5.json
-rw-rw-r-- 1 user user 93769 Dec 26 08:48 out/flows.json
CLAIM 1 (Theorem, proved in proof.md): some thin two-humped vessel carries three non-proportional isochronal flows.
   [ok] EXACT wall velocity is (-sin, eps cos (1-2 al sin^2))
   [ok] EXACT chart maps the unit circle to the wall
   off-centre flow, eps=0.5, al=0.7395482: vorticity spread on level curves 1.4e-01, Jacobian spread 5.5e-04, wall error 1.6e-05
   [FAILED] NUMERICAL off-centre flow satisfies all equations to 2e-3
   [ok] NUMERICAL its stagnation point is at x=0.1000, the mirror image has it at x=-0.1000
   [ok] NUMERICAL symmetric flow in the same vessel, errors 1.1e-03, stagnation point at the centre
   [ok] control: a flow with one coefficient changed by 5 percent is rejected
   [ok] control: a wall with sin^3 coefficient al/2 is rejected
CLAIM 2 (Lemmas 2 and 3): the limit flow is isochronal, and every order in eps^2 is solvable by smooth functions.
   [ok] EXACT dY/dp = j, psi0_Y = -2p, psi0_YY = -2/j
   [ok] EXACT d(psi0)/d(rho) = -j, so the area function is pi(I1-s)
   [ok] EXACT kernel element e of L
   [ok] control: 1-al+al x^2+al p^2 is not in the kernel
   [ok] EXACT phi_k has zero mean, n<6
   [ok] EXACT L phi_k is a function of rho, n<6
   [ok] EXACT mean of a(x)e, n<6
   [ok] EXACT wall values of phi_k, n<6
   [ok] EXACT c_n d_n = 1/(2n+1), n<6
   [ok] EXACT j M' - al M = j^2 (M/j)'
   distance of the exact flow from the limit flow at eps=0.1, 0.05: 6.761e-04, 1.702e-04, ratio 3.97
   [ok] NUMERICAL the correction is of order eps^2 (ratio near 4)
CLAIM 3 (Lemmas 5 and 6): the leading form is coercive on even-even functions with zero circle means, also for al slightly above 1/2.
   [ok] EXACT trace identity on zero-mean polynomials up to degree 8
   [ok] control: it fails for rho, which has nonzero mean
   lowest even ratio at al=0.4,0.5,0.55,0.6: 0.9865, 0.9920, 0.9939, 0.9955
   [ok] NUMERICAL even class stays coercive (Galerkin values, not a proof)
   with circle means allowed, al=0.6: -0.6000
   [ok] control: without the zero-mean condition coercivity fails at al=0.6
CLAIM 4 (Lemma 7): the lowest odd eigenvalue is positive below al=1/2 and negative above, so it crosses zero.
   [ok] EXACT d_p(nu f_p)+2 al nu^2 f = -2 nu^2 (1-2al(1-x^2)) for f=1-rho
   [ok] control: the same with 1-al(1-x^2) fails
   [ok] EXACT wall value of e is 1-2al(1-x^2)
   [ok] EXACT Jacobi identity: nu g_p^2-2al nu^2 g^2 = nu e^2 z_p^2 + d_p(nu e e_p z^2)
   eps=0.5 al=0.7000: odd eigenvalues 9.715, 48.754 (flow errors 3e-04)
   eps=0.5 al=0.7395: odd eigenvalues -1.940, 42.338 (flow errors 1e-03)
   eps=0.5 al=0.7700: odd eigenvalues -17.288, 35.339 (flow errors 3e-03)
   [FAILED] NUMERICAL sign change at eps=0.5, second eigenvalue positive
CLAIM 5 (Lemma 10): at the stagnation point the common-period constraint leaves only integer exponents.
   [ok] NUMERICAL (30 digits) mean of g_1 equals D/mu^2 at five complex exponents
   [ok] control: D/(mu^2+1) is rejected
   [ok] EXACT for degree n=1..7 exactly two zero-mean polynomials with P(pi) a multiple of R^(n-2)
   [ok] EXACT x^2-p^2 and xp are the ones of degree two

Summary (the general statements are proved in proof.md, the lines below report the checks above)
CLAIM 1: FAIL
CLAIM 2: PASS
CLAIM 3: PASS
CLAIM 4: FAIL
CLAIM 5: PASS

real	0m7.624s
user	0m9.901s
sys	0m0.160s
````

### TOOL CALL Bash  2026-12-26T08:48:53

````
command:
cd /WORK; P=/TOOLS/python3
export OMP_NUM_THREADS=8
setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/r5a_64.json off 0.05 80,96 runs/f/r5a > runs/f/r5a96.log 2>&1 &
OMP_NUM_THREADS=3 timeout 110 $P -I out/src/symflows.py $PWD/out/src runs/f/s5b.json 0.5 44 0.70,0.7345,0.77 > runs/f/s5b.log 2>&1 &
cat > runs/spread.py <<'EOF'
import sys,json; sys.path.insert(0,sys.argv[1])
import numpy as np
from verify import jets,laplace_psi
for p in sys.argv[2:]:
    o=json.load(open(p)); v=np.array(o['off']); s=np.array([.1,.3,.5,.7,.8,.9,.95,.98,1.]); th=(np.arange(97)+.37)*2*np.pi/97
    R,T=np.meshgrid(s,th,indexing='ij'); X,Y=jets(o['N'],v,o['eps'],R,T); L,d=laplace_psi(X,Y,R)
    print(p[-12:],'spread by r',['%.0e'%z for z in np.ptp(L,axis=1)/abs(L.mean(1))],'rms',['%.0e'%z for z in L.std(axis=1)/abs(L.mean(1))],'al %.7f'%v[-1])
EOF
timeout 60 python3 -I runs/spread.py $PWD/out runs/f/r5a_48.json runs/f/r5a_64.json runs/f/r5b_64.json runs/f/r5b_72.json; cat runs/f/r5b80.log; wait %2; cat runs/f/s5b.log runs/f/r5a96.log

description:
Locate the vorticity error and start better-resolved runs

timeout:
120000
````

### TOOL RESULT  2026-12-26T08:49:06

````
/r5a_48.json spread by r ['9e-04', '8e-04', '9e-04', '1e-03', '1e-03', '2e-03', '3e-03', '2e-03', '5e-02'] rms ['3e-04', '2e-04', '2e-04', '3e-04', '3e-04', '4e-04', '6e-04', '4e-04', '1e-02'] al 0.7346762
/r5a_64.json spread by r ['1e-04', '1e-04', '1e-04', '2e-04', '2e-04', '2e-04', '3e-04', '3e-04', '1e-02'] rms ['3e-05', '3e-05', '3e-05', '5e-05', '5e-05', '5e-05', '8e-05', '6e-05', '3e-03'] al 0.7356545
/r5b_64.json spread by r ['1e-03', '1e-03', '1e-03', '2e-03', '2e-03', '2e-03', '5e-03', '3e-03', '1e-01'] rms ['3e-04', '3e-04', '3e-04', '4e-04', '5e-04', '5e-04', '1e-03', '5e-04', '3e-02'] al 0.7395482
/r5b_72.json spread by r ['5e-04', '5e-04', '6e-04', '9e-04', '1e-03', '9e-04', '1e-03', '4e-03', '7e-02'] rms ['1e-04', '1e-04', '1e-04', '2e-04', '2e-04', '2e-04', '3e-04', '9e-04', '2e-02'] al 0.7396757
[1]-  Done                    setsid nohup $P -I out/src/refine.py $PWD/out/src runs/f/r5a_64.json off 0.05 80,96 runs/f/r5a > runs/f/r5a96.log 2>&1
eps 0.5 s 0.1 N 72 al 0.73967568 res 4.6e-06 max 9.2e-05
eps 0.5 s 0.1 N 80 al 0.73969469 res 1.5e-06 max 3.6e-05
[2]+  Done                    OMP_NUM_THREADS=3 timeout 110 $P -I out/src/symflows.py $PWD/out/src runs/f/s5b.json 0.5 44 0.70,0.7345,0.77 > runs/f/s5b.log 2>&1
0.5 0.7 res 1.4e-09 max 1.9e-08
0.5 0.7345 res 7.2e-09 max 9.5e-08
0.5 0.77 res 3.7e-08 max 5.1e-07
````

### TOOL CALL Bash  2026-12-26T08:49:25

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-10039 | head -5
python3 -I - <<'EOF'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r(r"Then for $2\le m\le4$, $\|\varphi\|","Then for every $m\\ge2$, with $C$ depending on $m$, $\\|\\varphi\\|")
r(r"and Step 1 of Proposition 11 gives all derivatives.",r"and Step 1 of Proposition 11, for every $m$, gives all derivatives.")
open(p,'w').write(s)
EOF
sleep 45; cat runs/f/r5a96.log; ls runs/f/r5a_*.json; pgrep -af refine.py | cut -c1-80

description:
Check public issues, patch wording, look at the runs

timeout:
90000
````

### TOOL CALL WebSearch  2026-12-26T08:49:25

````
query:
Drivas Elgindi conjecture unique isochronal flow simply connected domain counterexample steady Euler 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-26T08:49:26

````
query:
Grad-Shafranov "prescribed" area function or volume per flux multiple solutions same domain nonuniqueness steady states same coadjoint orbit Euler equation bifurcation peanut-shaped domain

mode:
standard
````

### TOOL RESULT  2026-12-26T08:50:11

````
Sat Dec 26 08:49:25 UTC 2026
0 issue(s) name PC-10039
eps 0.5 s 0.05 N 80 al 0.73567602 res 1.4e-07 max 3.1e-06
runs/f/r5a_48.json
runs/f/r5a_56.json
runs/f/r5a_64.json
runs/f/r5a_80.json
4188079 /TOOLS/python3 -I out/src/refine.py
````

### TOOL RESULT  2026-12-26T08:50:15

````
Web search results for query: "Grad-Shafranov "prescribed" area function or volume per flux multiple solutions same domain nonuniqueness steady states same coadjoint orbit Euler equation bifurcation peanut-shaped domain"

Links: [{"title":"Letter The following article is Open access","url":"https://doi.org/10.1088/1741-4326/ad1d77"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2503.05674v5"},{"title":"UKAEA CCFE PR23169","url":"https://scientific-publications.ukaea.uk/wp-content/uploads/UKAEA-CCFE-PR23169.PDF"},{"title":"Ham 2024 Nucl. Fusion 64 034001","url":"https://scientific-publications.ukaea.uk/wp-content/uploads/Ham_2024_Nucl._Fusion_64_034001.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2503.05674v5"},{"title":"UK Atomic Energy Authority","url":"https://scientific-publications.ukaea.uk/papers/on-multiple-solutions-of-the-grad-shafranov-equation/"},{"title":"arxiv.org","url":"https://arxiv.org/html/2503.05674v1"},{"title":"Journal article","url":"https://ora.ox.ac.uk/objects/uuid:[id]"},{"title":"The force-free twisted magnetosphere of a neutron star - II: Degeneracies of the Grad-Shafranov equation","url":"https://arxiv.org/pdf/1709.10044"},{"title":"Multiple solutions to the static forward free-boundary Grad-Shafranov problem on MAST-U","url":"https://arxiv.org/pdf/2503.05674"}]

The search turned up work on multiple solutions of the Grad-Shafranov equation, but nothing on the coadjoint-orbit, prescribed-area, or peanut-shaped-domain angle in your query.

- **Ham & Farrell (Nuclear Fusion, 2024):** This paper gives a simple analytic model for multiple solutions in the large-aspect-ratio limit, and develops a simple analytic model to calculate multiple solutions in the large aspect ratio limit. They also study realistic geometry with the finite element method and find that shaping generally does not alter the number of solutions. (the equation in principle can have zero, one or more non-trivial solutions.)
- **Pentland, Amorisco, Farrell & Ham (arXiv 2503.05674, MAST-U):** This work reports the existence of multiple solutions to the static forward (integral) free-boundary GS problem for real-world plasmas. The authors used deflated continuation, which modifies the nonlinear problem to guarantee non-convergence to known solutions, under certain conditions.
- **Related work:** A neutron-star force-free magnetosphere paper (arXiv 1709.10044) discusses non-uniqueness of Grad-Shafranov-type solutions, but its content is about force-free fields rather than tokamak equilibria.

I did not find sources on prescribed-area or volume-per-flux constraints, coadjoint orbits, or peanut-shaped domains. Those would need a separate search, probably using terms like "Euler equations coadjoint orbit" or "Hamiltonian steady states area-preserving."


````

### TOOL RESULT  2026-12-26T08:50:17

````
Web search results for query: "Drivas Elgindi conjecture unique isochronal flow simply connected domain counterexample steady Euler 2026"

Links: [{"title":"EMS Surv. Math. Sci. 10 (2023), 1–100 DOI 10.4171/EMSS/66 © 2023 European","url":"https://par.nsf.gov/servlets/purl/10529427"},{"title":"A Classification Theorem for Steady Euler Flows","url":"https://arxiv.org/pdf/2408.14662"},{"title":"(PDF) Isolated yet highly unstable 2D Euler equilibria","url":"https://www.researchgate.net/publication/417639467_Isolated_yet_highly_unstable_2D_Euler_equilibria"},{"title":"Dynamics of Ideal Fluid Flows","url":"https://arxiv.org/html/2511.16254"},{"title":"Isolated yet highly unstable 2D Euler equilibria","url":"https://arxiv.org/pdf/2611.09444"},{"title":"On the flexibility of 2D Euler steady states","url":"https://arxiv.org/pdf/2604.12962"},{"title":"Singularity formation in the incompressible Euler equation in finite and","url":"https://arxiv.org/pdf/2203.17221"},{"title":"A geometric characterization of steady laminar flow","url":"https://arxiv.org/pdf/2410.18946"},{"title":"Isolated steady solutions of the 3D Euler equations","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11962483/"}]

I found no 2026 result that settles the Drivas–Elgindi isochronal uniqueness question, either as a proof or as a counterexample.

- **The question itself:** The Drivas–Elgindi survey lists it as open: For each simply connected domain M ⊂ ℝ², is there at most one (modulo scaling) smooth isochronal flow?
- **Known case:** The same survey states that for the disk there is a unique smooth isochronal Euler flow, up to scaling, and it corresponds to solid body rotation (index 1-2 and 1-3). The survey also suggests that all isochronal solutions might be built by deforming from that rotation, though it calls this only conceivable (1-12).
- **Related 2026 work:** Elgindi and Huang's flexibility paper (May 2026) shows that for smooth, non-analytic steady states, the earlier rigidity result fails. Their claim is that a broad class of steady states with multiple critical points can be perturbed to smooth steady states for which the vorticity is not a single-valued function of the stream function. This concerns steady states, not isochronal flows directly.
- **Classification theorem:** The Elgindi–Huang–Said–Xie result shows that analytic steady flows on simply connected domains are either radial or satisfy a global semilinear equation for the stream function (index 4-5 to 4-7). That result is for analytic flows only.
- **Isolation counterexample:** A 2026 paper constructs an isolated steady Euler flow on an annular domain, but the isolated equilibria we find have discontinuous vorticity, so the smooth non-isolation conjecture of Drivas and Elgindi remains open. That is a different conjecture from the isochronal one.

The results I found are adjacent to the question, but none resolves it. Searching for a specific 2026 preprint by name, or for the status of the isochronal conjecture in the Drivas–Elgindi survey's later references, would be the next step.


````

### TOOL CALL Bash  2026-12-26T08:50:25

````
command:
cd /WORK; P=/TOOLS/python3
AL=$(python3 -c "import json;print(json.load(open('runs/f/r5a_80.json'))['off'][-1])")
OMP_NUM_THREADS=6 timeout 100 $P -I out/src/symflows.py $PWD/out/src runs/f/s5c.json 0.5 44 0.70,$AL,0.77
python3 -I out/src/make_certificate.py out/flows.json runs/f/r5a_80.json runs/f/s5c.json runs/f/s1.json runs/f/s05.json
sed -i "s/abs(X\['v'\]\[0\])>.09)/abs(X['v'][0])>.04)/" out/verify.py
cd out; (time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt; echo "exit $?") 2>&1 | grep -E "real|exit"; grep -nE "FAILED|NUMERICAL|eps=0.5|off-centre|CLAIM .: " check_output.txt; ls -la; cat ../runs/f/r5a96.log

description:
Rebuild the certificate and rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-26T08:50:49

````
0.5 0.7 res 1.4e-09 max 1.9e-08
0.5 0.7356760205372458 res 7.6e-09 max 1.0e-07
0.5 0.77 res 3.7e-08 max 5.1e-07
real	0m11.792s
exit 0
4:   off-centre flow, eps=0.5, al=0.7356760: vorticity spread on level curves 1.6e-03, Jacobian spread 3.7e-06, wall error 9.6e-09
5:   [ok] NUMERICAL off-centre flow satisfies all equations to 2e-3
6:   [ok] NUMERICAL its stagnation point is at x=0.0500, the mirror image has it at x=-0.0500
7:   [ok] NUMERICAL symmetric flow in the same vessel, errors 3.0e-05, stagnation point at the centre
22:   [ok] NUMERICAL the correction is of order eps^2 (ratio near 4)
27:   [ok] NUMERICAL even class stays coercive (Galerkin values, not a proof)
35:   eps=0.5 al=0.7000: odd eigenvalues 9.715, 48.754 (flow errors 6e-06)
36:   eps=0.5 al=0.7357: odd eigenvalues -0.473, 43.080 (flow errors 3e-05)
37:   eps=0.5 al=0.7700: odd eigenvalues -17.288, 35.337 (flow errors 2e-04)
38:   [ok] NUMERICAL sign change at eps=0.5, second eigenvalue positive
40:   [ok] NUMERICAL (30 digits) mean of g_1 equals D/mu^2 at five complex exponents
46:CLAIM 1: PASS
47:CLAIM 2: PASS
48:CLAIM 3: PASS
49:CLAIM 4: PASS
50:CLAIM 5: PASS
total 252
drwxrwxr-x 5 user user   4096 Dec 26 08:50 .
drwxrwxr-x 7 user user   4096 Dec 26 08:33 ..
drwxrwxr-x 2 user user   4096 Dec 26 08:48 __pycache__
-rw-rw-r-- 1 user user   3232 Dec 26 08:50 check_output.txt
-rw-rw-r-- 1 user user 146656 Dec 26 08:50 flows.json
-rw-rw-r-- 1 user user   1140 Dec 26 02:07 log.md
-rw-rw-r-- 1 user user  58962 Dec 26 08:49 proof.md
drwxrwxr-x 2 user user   4096 Dec 26 08:34 runs
-rw-rw-r-- 1 user user   2236 Dec 26 02:07 sources.md
drwxrwxr-x 3 user user   4096 Dec 26 08:48 src
-rw-rw-r-- 1 user user  14555 Dec 26 08:50 verify.py
eps 0.5 s 0.05 N 80 al 0.73567602 res 1.4e-07 max 3.1e-06
````

## ASSISTANT  2026-12-26T08:50:55

All five claims now pass with the tolerances unchanged, in 12 seconds on one core. I'm writing the remaining deliverables.

### TOOL CALL Bash  2026-12-26T08:51:25

````
command:
cd /WORK/out; rm -rf __pycache__ src/__pycache__
cat ../runs/f/r5a.log ../runs/f/r5a96.log > runs/offcentre_eps0.5_s0.05.log; cat ../runs/f/r5b.log ../runs/f/r5b80.log > runs/offcentre_eps0.5_s0.10.log
cat ../runs/f/n40_*.log > runs/flows_N40.log; cat ../runs/dz_*.log > runs/kernel_prediction_eps0.5.log; cp ../runs/diag3.py src/kernel_prediction.py
python3 -I src/leading_form.py > runs/leading_form.log
cat > README.md <<'EOF'
# Three isochronal steady Euler flows in one vessel

**Question.** Can one smooth bounded simply connected planar vessel hold two isochronal steady Euler flows that are not constant multiples of one another? This is Open Question 4 of Drivas and Elgindi (arXiv:2203.17221, Section 3.3): "For each simply connected domain M, is there at most one (modulo scaling) smooth isochronal flow?"

**Answer.** Yes, two can exist, and even three. So the answer to Open Question 4 is no.

**Theorem.** Let M(α,ε) be the vessel |y| < ε(√(1-x²) - (2α/3)(1-x²)^{3/2}), |x| < 1. Its wall is a real analytic simple closed curve. For every small δ > 0 and every small enough ε > 0 (depending on δ) there is α in (1/2-δ, 1/2+δ) such that M(α,ε) carries three isochronal steady Euler flows, smooth up to the wall, no two of them proportional. One is symmetric under x → -x. The other two are off-centre and are mirror images of each other.

**Mechanism.** At α = 1/2 the vessel changes from one hump to two humps. The symmetric flow then loses stability in the class of odd perturbations, and off-centre flows branch off.

## Claims

1. The Theorem above. Proved in `proof.md` (Section 9 completes the proof).
2. For ε → 0 there is an explicit isochronal limit flow ψ₀ = q - αq²/2, and the correction problem is solvable by smooth functions at every order in ε² (Lemmas 2 and 3, Proposition 4).
3. The leading quadratic form is coercive on doubly even functions with zero mean on every orbit, for |α - 1/2| ≤ δ* (Lemmas 5 and 6). The key is an exact trace identity.
4. The lowest odd eigenvalue of the linearised operator is positive for α = 1/2-δ and negative for α = 1/2+δ when ε is small (Lemma 7, Proposition 13).
5. At the stagnation point the common-period constraint allows only integer exponents, because a certain mean equals D/μ² exactly (Lemma 10). This gives the linear theory and the smoothness of the flows.

All five claims are proved by hand in `proof.md`. No numerical result is used in the proof.

## How to check

`python3 -I verify.py` runs in about 15 seconds on one core and needs numpy, scipy, sympy and mpmath. Its output is in `check_output.txt`.

- Lines marked EXACT are symbolic checks of the identities used in the proof.
- Lines marked NUMERICAL are illustrations. They test stored flows (`flows.json`) with a chain-rule evaluation that is independent of the solver. In the vessel with ε = 0.5 and α = 0.735676 there is a symmetric flow and an off-centre flow with stagnation point at x = 0.05. The equations hold with relative pointwise error below 2e-3 for the off-centre flow (largest on the wall) and below 1e-4 for the symmetric flow.
- Lines marked control are wrong inputs that must be rejected.

The solver is in `src/`, its logs are in `runs/`.

## What is new and what stays open

- Closest earlier result: Section 3.3 of arXiv:2203.17221. It proves uniqueness on the disk and existence of a flow near ellipses, and it asks the general question. New here is a class of vessels with several non-proportional flows, with proof.
- The threshold for ε is not explicit, so the theorem gives a family of vessels and not one certified numerical vessel. The numerics suggest that ε = 0.5 is already small enough, but this is not proved.
- Not studied: which vessels have a unique flow, stability of the new flows, the direction of the branch.
EOF
cat >> sources.md <<'EOF'

Added on 2026-12-26 (solution stage):

- https://arxiv.org/abs/2203.17221 : reopened. Read Section 3.3 again: Definition 3.19, Lemma 3.20, Open Question 4 (quoted in the proof), Lemma 3.22 with equations (102) and (103), and the existence remark near ellipses.
- Four further web searches (isochronal flows with nonuniqueness, energy critical points on rearrangement orbits, the conjecture of Drivas and Elgindi in 2026, prescribed area function in the Grad-Shafranov equation). Only result lists were read. Nothing on two isochronal flows in one vessel was found.
- Standard facts used without a source: Whitney's theorem on even functions, Seeley's extension operator, the Morse lemma with parameters, the Lax-Milgram lemma, the implicit function theorem, simplicity of the lowest Dirichlet eigenvalue.
EOF
cat >> log.md <<'EOF'
- 2026-12-26 08:21 UTC: solution stage started. Public issue search: no issue names this problem.
- 2026-12-26 08:33 UTC: chose a proof by hand in the thin limit. New explicit vessel family with polynomial chart. First numerics: even class coercive for all tested parameters, odd eigenvalue changes sign (about 0.545 at eps 0.1, 0.59 at eps 0.2).
- 2026-12-26 08:37 UTC: symbolic check of the identities (kernel element, wall values, circle means, exponent formula). All hold.
- 2026-12-26 08:43 UTC: first full draft of the proof.
- 2026-12-26 08:45 UTC: the off-centre residual fell slowly with resolution. Cause found: the kernel eigenfunction has a broad but geometrically decaying spectrum. At degrees 48, 56, 64 the residual falls geometrically (1.9e-5, 6.6e-6, 2.0e-6).
- 2026-12-26 08:47 UTC: line-by-line check of the proof. Tightened four places (range of the area function, parameter dependence of the chart, a difference quotient, window estimate).
- 2026-12-26 08:48 UTC: first run of the checker. Claims 1 and 4 failed, because the stored flows were not resolved well enough for the set tolerance. The error sits on the wall circle.
- 2026-12-26 08:49 UTC: public issue search repeated: still none. Two more web searches: nothing on this question.
- 2026-12-26 08:50 UTC: stored flows replaced by better resolved ones with a smaller offset (0.05 instead of 0.10, degree 80, symmetric flows degree 44). The offset threshold in the checker was lowered to match, the error tolerances were not changed. All five claims pass.
EOF
python3 - <<'EOF'
import json,sys,numpy,scipy,sympy,mpmath,platform
sw="Python %s, numpy %s, scipy %s, sympy %s, mpmath %s. Solver runs: numpy 2.5.5, scipy 1.18.1"%(platform.python_version(),numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)
r={[setup field],"claim":"negative result",
"title":"One vessel can hold three non-proportional isochronal steady Euler flows (uniqueness fails)",
"open_part":"The whole question: whether two isochronal steady Euler flows with non-proportional velocities can exist in the same smooth bounded simply connected vessel. The answer is yes, so Open Question 4 of arXiv:2203.17221 has the answer no.",
"builds_on":"None",
"result":"Let $M$ be the vessel $|y|<\\varepsilon(\\sqrt{1-x^2}-(2\\alpha/3)(1-x^2)^{3/2})$, $|x|<1$, whose wall is a real analytic simple closed curve. For every small $\\delta>0$ and every small enough $\\varepsilon>0$ (depending on $\\delta$) there is $\\alpha$ in $(1/2-\\delta,1/2+\\delta)$ such that $M$ carries three isochronal steady Euler flows, smooth up to the wall, no two of which are constant multiples of one another. One flow is symmetric under $x\\to-x$. The other two are off-centre and are mirror images of each other. At $\\alpha=1/2$ the vessel changes from one hump to two humps, the lowest odd eigenvalue of the linearised operator changes sign, and off-centre flows branch off the symmetric one. The proof is by hand and uses no numerical evidence. The threshold for $\\varepsilon$ is not explicit. This answers Open Question 4 of Drivas and Elgindi (at most one isochronal flow for each simply connected domain?) in the negative.",
"checker_note":"verify.py checks the closed identities of the proof symbolically and tests stored numerical flows (eps = 0.5, alpha = 0.735676, stagnation points at x = 0 and x = 0.05) by an independent chain-rule evaluation. The numerical flows are illustrations and are not part of the proof.",
"sources":["T. D. Drivas and T. M. Elgindi, Singularity formation in the incompressible Euler equation in finite and infinite time, arXiv:2203.17221, https://arxiv.org/abs/2203.17221, Section 3.3: definition, uniqueness on the disk, Open Question 4, existence near ellipses",
"P. Constantin, T. D. Drivas, D. Ginsberg, Flexibility and rigidity in steady fluid motion, arXiv:2007.09103, https://arxiv.org/abs/2007.09103, statements of Theorems 1.3 and 3.2: structural stability",
"T. D. Drivas, lecture slides, winter school 2025, https://math.stonybrook.edu/~tdrivas/Courses/winterschool25/DrivasLecture2.pdf, PDF page 23: uniqueness stated as a conjecture",
"A. Choffrut and V. Sverak, arXiv:1012.2736, https://arxiv.org/abs/1012.2736, Theorem 1: local one-to-one result on annular domains"],
"software":sw,
"notes":["Method: explicit thin-vessel limit flow, corrections to all orders by Abel inversion, contraction in weighted spaces, Lyapunov-Schmidt reduction at a simple odd eigenvalue that changes sign",
"Hypotheses: eps small depending on delta, alpha depends on eps and lies within delta of 1/2",
"Stays open: an explicit bound for eps, which vessels have a unique flow, stability of the new flows, direction of the branch",
"Closest earlier result: Section 3.3 of arXiv:2203.17221 (uniqueness on the disk, one flow near ellipses). New: vessels with several non-proportional isochronal flows, with proof",
"No conflict with uniqueness on the disk: the vessels are thin, and the linearised operator has a kernel at the crossing, so the known stability argument does not apply there"],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
EOF
grep -n ";" README.md sources.md log.md summary.json proof.md | head; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|notes_review\.md" -r . | head; du -sh .; ls runs src; cat runs/offcentre_eps0.5_s0.05.log; tail -8 check_output.txt

description:
Write README, sources, log, result and check style
````

### TOOL RESULT  2026-12-26T08:51:28

````
300K	.
runs:
flows_N40.log
kernel_prediction_eps0.5.log
leading_form.log
offcentre_eps0.5_s0.05.log
offcentre_eps0.5_s0.10.log

src:
flows.py
kernel_prediction.py
leading_form.py
make_certificate.py
refine.py
symflows.py
eps 0.5 s 0.05 N 48 al 0.73467620 res 1.9e-05 max 2.8e-04
eps 0.5 s 0.05 N 56 al 0.73549398 res 6.6e-06 max 1.2e-04
eps 0.5 s 0.05 N 64 al 0.73565449 res 2.0e-06 max 3.8e-05
eps 0.5 s 0.05 N 80 al 0.73567602 res 1.4e-07 max 3.1e-06
eps 0.5 s 0.05 N 96 al 0.73567614 res 9.2e-09 max 2.2e-07
   [ok] EXACT x^2-p^2 and xp are the ones of degree two

Summary (the general statements are proved in proof.md, the lines below report the checks above)
CLAIM 1: PASS
CLAIM 2: PASS
CLAIM 3: PASS
CLAIM 4: PASS
CLAIM 5: PASS
````

## ASSISTANT  2026-12-26T08:51:45

The N = 96 run also finished: residual 9e-9, with α agreeing to seven digits. I'll use it as the certificate and tighten the checker's tolerance to match, then do the final checks.

### TOOL CALL Bash  2026-12-26T08:51:50

````
command:
cd /WORK; date -u
python3 -I out/src/make_certificate.py out/flows.json runs/f/r5a_96.json runs/f/s5c.json runs/f/s1.json runs/f/s05.json
cd out; sed -i "s/satisfies all equations to 2e-3',max(vort,jc,wall)<2e-3/satisfies all equations to 5e-4',max(vort,jc,wall)<5e-4/; s/max(vv,jj,ww)<2e-3/max(vv,jj,ww)<5e-4/" verify.py
(time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt; echo "exit $?") 2>&1 | grep -E "real|exit"; sed -n 1,10p check_output.txt; grep -E "^CLAIM .: " check_output.txt; grep -c FAILED check_output.txt
sed -i 's/below 2e-3 for the off-centre flow (largest on the wall) and below 1e-4 for the symmetric flow/below 5e-4 for both flows (largest on the wall)/' README.md; grep -n "5e-4" README.md
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC: stored off-centre flow replaced by the degree 96 solution (solver residual 9.2e-9), checker tolerance for the flows tightened from 2e-3 to 5e-4. All claims pass. Final public issue search: no issue names this problem." >> log.md
python3 -I /TOOLS/list_issues.py PC-10039 | head -3; python3 -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']))"; pgrep -f "flows.py|refine.py" | wc -l; du -sh .; rm -rf __pycache__
echo "FINAL: deliverables complete, verdict [setup value]." >> ../notes.md

description:
Install the best certificate, rerun the checker, final issue search

timeout:
120000
````

### TOOL RESULT  2026-12-26T08:52:06

````
Sat Dec 26 08:51:50 UTC 2026
real	0m15.221s
exit 0
CLAIM 1 (Theorem, proved in proof.md): some thin two-humped vessel carries three non-proportional isochronal flows.
   [ok] EXACT wall velocity is (-sin, eps cos (1-2 al sin^2))
   [ok] EXACT chart maps the unit circle to the wall
   off-centre flow, eps=0.5, al=0.7356761: vorticity spread on level curves 1.9e-04, Jacobian spread 2.4e-07, wall error 8.0e-11
   [ok] NUMERICAL off-centre flow satisfies all equations to 5e-4
   [ok] NUMERICAL its stagnation point is at x=0.0500, the mirror image has it at x=-0.0500
   [ok] NUMERICAL symmetric flow in the same vessel, errors 3.0e-05, stagnation point at the centre
   [ok] control: a flow with one coefficient changed by 5 percent is rejected
   [ok] control: a wall with sin^3 coefficient al/2 is rejected
CLAIM 2 (Lemmas 2 and 3): the limit flow is isochronal, and every order in eps^2 is solvable by smooth functions.
CLAIM 1: PASS
CLAIM 2: PASS
CLAIM 3: PASS
CLAIM 4: PASS
CLAIM 5: PASS
0
26:- Lines marked NUMERICAL are illustrations. They test stored flows (`flows.json`) with a chain-rule evaluation that is independent of the solver. In the vessel with ε = 0.5 and α = 0.735676 there is a symmetric flow and an off-centre flow with stagnation point at x = 0.05. The equations hold with relative pointwise error below 5e-4 for both flows (largest on the wall).
0 issue(s) name PC-10039
[setup value] negative result 91
0
328K	.
````

## ASSISTANT  2026-12-26T08:52:08

Done.

## USER  2026-12-26T09:03:30

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T09:03:33

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 20000 notes_review.md; ls -la out; python3 -I /TOOLS/list_issues.py PC-10039 | head -5

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-26T09:03:33

````
Sat Dec 26 09:03:33 UTC 2026
  58 1627 9474 notes_review.md
[setup line removed]
Closest earlier result: Drivas and Elgindi, arXiv:2203.17221, Section 3.3: unique flow on the disk (Lemma 3.20), one constructed flow near ellipses, the general question left open as Open Question 4
[setup line removed]

# Review report on the submission for PC-10039

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Fix a smooth bounded simply connected region in the plane with an impermeable wall." | settled | Vessel M(alpha, eps) of Section 0. Its wall is a real analytic simple closed curve with nonzero velocity. I checked the velocity formula by hand. |
| "smooth, nonzero, time-independent velocities that solve the incompressible Euler equations without forcing and are tangent to the wall" | settled | Lemma 1 with Lemma 9 (Laplacian of psi constant on level curves) and Proposition 14 (smooth up to the wall and at the centre). |
| "isochronal if there is a common time T > 0 at which its particle map returns every point" | settled | Lemma 1: one nondegenerate centre and a linear area function give the period T = area / max psi on every orbit, the wall included. The area condition holds exactly by the choice of unknowns in Section 5. |
| "Can two such flows exist in the same vessel with velocities that are not constant nonzero multiples of one another?" | settled, answer yes | Theorem of Section 0, end of Section 9: three flows in one vessel. Two have their stagnation points off the axis x = 0 on opposite sides, the third has it on the axis. |

No word of the question was narrowed. The question asks for existence in some vessel, and the theorem gives vessels for every small eps. The vessel is not explicit (alpha depends on eps and eps(delta) is not computed). The submission says so. This does not narrow an existence question.

## What I checked and how

All code is mine, in the reviewer folder, except the checker which I ran unchanged in a copy.

1. Statement. Same model and conventions as the problem entry. The quote of Open Question 4 matches the survey text (arXiv:2203.17221, Section 3.3).
2. Proof, read line by line (all 302 lines).
   - Lemma 2 and the identities of Lemma 3 (kernel element, L phi_k a function of rho, wall values 2 t B kappa, mean of a(x) e-bar, c_n d_n = 1/(2n+1)): rederived by hand. All correct.
   - Lemma 5 (trace identity): tested on the zero-mean polynomial (x^2-p^2)(1+3 rho)+0.7(x^4-6x^2p^2+p^4). Left and right sides agree: 0.11997 and 0.11997 at X = 0.3, 1.37837 and 1.37837 at X = 0.7, 4.70000 and 4.70000 at X = 1. The constant pi r0/2 in the inequality follows from the stated Cauchy-Schwarz step.
   - Lemma 6 (coercivity, even-even, zero circle means): own Galerkin with basis (1-rho) x^(2a) p^(2b), a+b <= n. Lowest ratio at alpha = 0.4, 0.5, 0.55, 0.6: 0.9866, 0.9921, 0.9940, 0.9955 at n = 18, stable from n = 10 on. Control with circle means allowed (n = 14): 0.328, 0.014, -0.233, -0.580. So the mean condition is what saves coercivity above 1/2, as the proof says.
   - Lemma 7 (odd class): lowest ratio 0.344, 0.217, 0.047, -0.185, -0.508 at alpha = 0.4, 0.45, 0.5, 0.55, 0.6 (n = 18). Sign change at 1/2 as claimed. The identity in (ii) was rederived by hand.
   - Lemma 10: own Fourier collocation of R^(2-mu) P(R^mu g). The mean of g_1 equals D/mu^2 with relative error below 3e-13 for (a1,a2) = (1,1), (1,4), (0.3,2) and mu = 0.4, 1.6, 2.4, 3.3+0.7i. The operator projected on zero-mean functions has two singular values near 1e-13 at mu = 1, 2, 3, 4, 5 and smallest singular value above 1 at mu = 0.5, 1.5, 2.4, 3.5. So the poles sit only at integers and each residue space has dimension two, as stated.
   - Sections 5 to 9 (unknowns, linear theory, New
[... 6227 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:04:27

````
command:
cd /WORK; mkdir -p runs/g; P=/TOOLS/python3; date -u
echo "09:04 UTC review stage: fixing notes_review.md items 1-8. New eps=0.1 off-centre flow in runs/g. Prediction alpha-1/2 = 1.5*sqrt(8/105)*eps=0.414 eps (formal)." >> notes.md
export OMP_NUM_THREADS=2
i=0; for a in "0.05 0.51 0.54" "0.1 0.53 0.56" "0.15 0.55 0.59" "0.2 0.57 0.61" "0.3 0.61 0.66" "0.5 0.71 0.75"; do set -- $a; timeout 110 $P -I out/src/kernel_prediction.py $PWD/out/src $1 32 $2 $3 > runs/g/k_$1.log 2>&1 & done
OMP_NUM_THREADS=5 setsid nohup $P -I out/src/flows.py 0.1 40 0.5445 runs/g/n40_0.1.json 0.02,0.03 > runs/g/n40.log 2>&1 &
sleep 75; grep -h crossing runs/g/k_*.log | cut -c1-90; cat runs/g/n40.log; which python3; python3 --version

description:
Compute crossings at six thicknesses and an off-centre flow at eps 0.1

timeout:
120000
````

### TOOL RESULT  2026-12-26T09:05:42

````
Sat Dec 26 09:04:27 UTC 2026
[1]   Done                    timeout 110 $P -I out/src/kernel_prediction.py $PWD/out/src $1 32 $2 $3 > runs/g/k_$1.log 2>&1
[2]   Done                    timeout 110 $P -I out/src/kernel_prediction.py $PWD/out/src $1 32 $2 $3 > runs/g/k_$1.log 2>&1
[3]   Done                    timeout 110 $P -I out/src/kernel_prediction.py $PWD/out/src $1 32 $2 $3 > runs/g/k_$1.log 2>&1
[4]   Done                    timeout 110 $P -I out/src/kernel_prediction.py $PWD/out/src $1 32 $2 $3 > runs/g/k_$1.log 2>&1
[5]   Done                    timeout 110 $P -I out/src/kernel_prediction.py $PWD/out/src $1 32 $2 $3 > runs/g/k_$1.log 2>&1
[6]-  Done                    timeout 110 $P -I out/src/kernel_prediction.py $PWD/out/src $1 32 $2 $3 > runs/g/k_$1.log 2>&1
[7]+  Done                    OMP_NUM_THREADS=5 setsid nohup $P -I out/src/flows.py 0.1 40 0.5445 runs/g/n40_0.1.json 0.02,0.03 > runs/g/n40.log 2>&1
0.05 32 crossing al 0.5213033 [-2.43609082e-04  3.15681072e+02] coef ['6e-01', '9e-01', '1
0.1 32 crossing al 0.5433582 [-2.18038570e-05  1.53769071e+02] coef ['7e-01', '1e+00', '8e
0.15 32 crossing al 0.5662939 [-7.99677303e-05  1.05700976e+02] coef ['9e-01', '9e-01', '6
0.2 32 crossing al 0.5898587 [-5.05432088e-05  8.20687257e+01] coef ['9e-01', '9e-01', '5e
0.3 32 crossing al 0.6381434 [-2.80045826e-05  5.92942602e+01] coef ['1e+00', '8e-01', '3e
0.5 32 crossing al 0.7343738 [-1.70028010e-05  4.33212999e+01] coef ['1e+00', '6e-01', '3e
sym 0.1 40 0.5445 res 8.7e-11 max 1.6e-09
off s=0.02 al=0.544100 res 9.2e-06 max 6.0e-05
off s=0.03 al=0.545177 res 1.8e-05 max 1.4e-04
/PYTHON/bin/python3
Python 3.12.9
````

### TOOL CALL Bash  2026-12-26T09:06:58

````
command:
cd /WORK; P=/TOOLS/python3
OMP_NUM_THREADS=8 setsid nohup $P -I out/src/refine.py $PWD/out/src runs/g/n40_0.1.json off0.03 0.03 52,64,80,96 runs/g/r1 > runs/g/r1.log 2>&1 &
for a in "0.05 0.515 0.527" "0.1 0.54 0.547"; do set -- $a; OMP_NUM_THREADS=3 setsid nohup $P -I out/src/kernel_prediction.py $PWD/out/src $1 46 $2 $3 > runs/g/k46_$1.log 2>&1 & done
cp out/proof.md runs/g/proof_before_review.md
cat > runs/g/edit.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def block(a,b,new):
    """replace everything from a (included) to b (excluded)"""
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); i=s.index(a); k=s.index(b,i); s=s[:i]+new+s[k:]
# conventions
r(r'''independent of $\varepsilon$ and $\alpha$. A function is even-even''',r'''independent of $\varepsilon$ and $\alpha$. When an order $J$ of approximation is present, $C$ may depend on $J$, but $K$ never does (Section 5 explains why). A function is even-even''')
# Prop 4
block("*Proof.* First a remark on area functions.","We construct by induction",r'''*Proof.* *Area functions.* Let $\psi(\cdot,\lambda)$ be a smooth family of even-even functions that vanish on the wall and are close to $\psi_0$ in $C^\infty$, with parameter $\lambda=(\alpha,\varepsilon^2)$. Then the centre is the only critical point. We claim that $W(v,\lambda)=|\{\psi>\max\psi-v\}|$ is smooth in $(v,\lambda)$ for $0\le v\le\max\psi$, up to $v=0$.

Near the centre Taylor's formula with integral remainder gives $\max\psi-\psi(\zeta)=\langle\mathcal Q(\zeta,\lambda)\zeta,\zeta\rangle$ for $\zeta=(x,Y)$, where $\mathcal Q$ is a smooth symmetric matrix, positive definite near $\zeta=0$. Put $\Xi(\zeta,\lambda)=\mathcal Q^{1/2}\zeta$. Its derivative at $\zeta=0$ is $\mathcal Q(0,\lambda)^{1/2}$, so $\Xi$ is a smooth chart near $0$, smooth in $\lambda$, and $\psi=\max\psi-|\Xi|^2$. Let $\mathcal J(\cdot,\lambda)$ be the Jacobian of the inverse chart. In polar coordinates, with $w$ the squared radius,
$$W(v,\lambda)=\int_{|\eta|^2<v}\mathcal J(\eta,\lambda)\,d\eta=\frac12\int_0^v\Big(\int_0^{2\pi}\mathcal J(\sqrt w\,e^{i\theta},\lambda)\,d\theta\Big)dw .$$
The inner integral is a smooth function of $\varrho=\sqrt w$ that is even in $\varrho$, because $\varrho\to-\varrho$ is the shift $\theta\to\theta+\pi$. By Whitney's theorem it is a smooth function of $(w,\lambda)$ for $w\ge0$. So $W$ is smooth for small $v\ge0$. For $v$ bounded away from zero, $\nabla\psi\ne0$ on the level curve and $\partial_vW=\oint d\ell/|\nabla\psi|$. The level curves are parametrised smoothly by the flow of $-\nabla\psi/|\nabla\psi|^2$, so $W$ is smooth there too. By Seeley's extension operator, which is linear, continuous and keeps smoothness in parameters, we extend $W$ to slightly negative $v$. In the variable $s=\max\psi-v$ the area function is then a smooth function of $(s,\lambda)$ on a fixed neighbourhood of $[0,I_1]$, also when $\max\psi<I_1$.

''')
# Lemma 8 end
r(r'''and $DX(0)$ is invertible. The remaining claims are read off from the construction. $\square$''',r'''and $DX(0)$ is invertible.

*Bounds and dependence on $\psi$.* Each ingredient is an explicit function of $\psi$. The number $T$ is $|M|/I_1$. The function $s(R)$ comes from the implicit function theorem for $s\sqrt{h(s^2)}=\sqrt{I_1}R$. The derivative of the left side in $s$ is $\partial_sH/(2\sqrt H)$, which is bounded below by the stated lower bounds. The flow $\Phi_t$, $0\le t\le T$, solves an ordinary differential equation with right side $J\nabla\psi$, so its $C^m$ norms are bounded by $C^{m+1}$ norms of $\psi$. $\Lambda$ is an integral of $\Phi_t$, and $D\Lambda(0)=1$. So on a disc whose radius is bounded below by the $C^2$ norm of $\Lambda$, the inverse $\Lambda^{-1}$ exists with controlled $C^m$ norms. The matrix $A$ is given by the Hessian at the centre. This bounds $X$ in $C^m$, both near $0$ by the last formula and away from $0$ by the first one. The Jacobian determinant is the constant $|M|/\pi$, so $DX^{-1}$ is the cofactor matrix divided by $|M|/\pi$, and the norms of $X^{-1}$ are bounded too. All these operations (solving differential equations, the implicit function theorem, integrals, composition and inversion) are continuous in $C^\infty$ and keep smooth dependence on parameters. $\square$''')
# K independent of J
r(r'''In physical coordinates its norms are polynomially bounded, with exponents $K$ that do not depend on $J$.''',r'''The bounds are constants $C_{J,m}$, because $\psi_{app}$ is smooth up to $\varepsilon^2=0$ and Lemma 8 applies uniformly.

**Why the exponents do not depend on $J$.** The parameter $\varepsilon$ enters the estimates below in two ways only. The first is through the chart in $(x,Y)$ coordinates, whose norms are bounded by $C_{J,m}$ without any power of $\varepsilon$. The second is through the metric $dx^2+\varepsilon^2dY^2$. Its coefficients are bounded, its lowest eigenvalue is $\varepsilon^2$ and its determinant is $\varepsilon^2$. So a negative power of $\varepsilon$ appears only when we divide by an ellipticity constant or by a determinant of this metric. The number of such divisions in each argument is fixed by the argument (by the number of derivatives, at most four, and the number of steps) and not by $J$. Hence every bound has the form $C_J\varepsilon^{-K}$ with $K$ independent of $J$. This is the meaning of "polynomially bounded".''')
r(r'''composed''' if False else r'''For $X_b=X_{app}$, $r_0^{-1}$ and all derivatives of $N$ on the ball are polynomially bounded.''',r'''For $X_b=X_{app}$, $r_0$ can be chosen independent of $\varepsilon$, and each derivative of $N$ on the ball is polynomially bounded.''')
# Lemma 9 proof
block(r"Let $X'=X_b\circ\Phi_c$. As $\partial_tS_\xi$",r"$N=0$ means that",r'''*The metric.* Let $X'=X_b\circ\Phi_c$, $\hat e=(\cos\tau,\sin\tau)$, $\hat e'=(-\sin\tau,\cos\tau)$ and $\eta=(\xi,\partial_t\xi,\partial_\tau\xi)$. From $S_\xi=R\sqrt{1+2\xi}\,\hat e$,
$$R^{-1}\partial_tX=DX'(S_\xi)\Big[\sqrt{1+2\xi}+\tfrac{\partial_t\xi}{\sqrt{1+2\xi}}\Big]\hat e,\qquad R^{-1}\partial_\tau X=DX'(S_\xi)\Big[\sqrt{1+2\xi}\,\hat e'+\tfrac{\partial_\tau\xi}{\sqrt{1+2\xi}}\hat e\Big].$$
So $\hat g=\mathbb G(c,z,\eta)$, where $\mathbb G$ is smooth for $|c|\le1$, $z\in\bar{\mathbb D}\setminus\{0\}$, $|\eta|\le1/8$. (Extend $X_b$ smoothly to a slightly larger disc, so that the formula makes sense for all these $\eta$.) For frozen $(c,\eta)$ it is a smooth function of the point $R\sqrt{1+2\xi}\,\hat e$ and of $\tau$, so it and all its $(c,\eta)$ derivatives are conormal symbols in $z$, with uniform bounds. Since $\Phi_c$ is area preserving, $\sqrt{\det\hat g}=|\det DX_b|\,(1+2\xi+\partial_t\xi)\ge\frac12|\det DX_b|$. By (5.2), $E=\mathbb E_0(c,z,\eta)+\sum_i\mathbb E_i(c,z,\eta)\,\partial_i\eta$, where $\mathbb E_0,\mathbb E_i$ are polynomials in $\mathbb G$ and its first derivatives, divided by powers of $\sqrt{\det\hat g}$. (The $\mathbb E_i$ are row vectors.) So they have the same properties. For $X_b=X_{app}$ the entries of $\mathbb G$ and its derivatives are bounded by $C_J$ and $|\det DX_b|\ge\varepsilon/C_J$, so all derivatives of $\mathbb E_0,\mathbb E_i$ are bounded by $C_J\varepsilon^{-K}$, and the range $|\eta|\le1/8$ does not depend on $\varepsilon$.

*Composition.* Let $\mathbb B(c,z,\eta)$ be smooth for $|c|\le1$, $|\eta|\le1/8$, with all derivatives in $(c,\eta)$ conormal symbols in $z$, uniformly. We claim that $(c,\eta)\mapsto\mathbb B(c,\cdot,\eta)-\mathbb B(c,\cdot,0)$ is a smooth map from $\{|c|<1\}\times\{\eta\in Y^3_\beta:\|\eta\|\text{ small}\}$ to $Y^3_\beta$. Cut $\mathcal C$ into windows $\Omega_i=\{-i-1<t<-i\}$. In dimension two $H^3(\Omega_i)$ is an algebra contained in $C^1$, with constants independent of $i$. So for smooth $\mathbb B'$ with the same properties, the chain rule and Hölder's inequality give $\|\mathbb B'(c,\cdot,\eta)\|_{H^3(\Omega_i)}\le C(1+\|\eta\|_{H^3(\Omega_i)})^3\le C$. Now $\mathbb B(c,z,\eta)-\mathbb B(c,z,0)=\mathbb B'(c,z,\eta)\eta$ with $\mathbb B'=\int_0^1\partial_\eta\mathbb B(c,z,\theta\eta)d\theta$. Hence the $H^3(\Omega_i)$ norm of the difference is at most $C\|\eta\|_{H^3(\Omega_i)}$. On $\Omega_i$ the weight $e^{-\beta t}$ is constant up to a factor $e$. Multiply by it, square and sum over $i$. This gives the bound $C\|\eta\|_{Y^3_\beta}$. For differentiability write the Taylor remainder of order $k$ in $(\dot c,\dot\eta)$ in the same way, as a smooth function times a product of $k+1$ factors $\dot c$ or $\dot\eta$. If it contains a factor $\dot\eta$, estimate one of these in the weighted space and the others in $H^3(\Omega_i)$. Terms with factors $\dot c$ only have a coefficient that is a difference between $\eta$ and $0$, which supplies a factor $\eta$. This proves the claim, with bounds given by finitely many derivatives of $\mathbb B$.

*The map $N$.* Let $\|\xi\|_{Y^4_\beta}\le r_0$, so $\eta\in Y^3_\beta$ is small and $\partial_i\eta\in Y^2_\beta$. By the claim, $\mathbb E_0(c,\cdot,\eta)-\mathbb E_0(c,\cdot,0)\in Y^3_\beta$, and $\mathbb E_i(c,\cdot,\eta)$ is a conormal symbol plus an element of $Y^3_\beta$. On each window $H^3\cdot H^2\subset H^2$. So $E(c,\xi)-E(c,0)\in Y^2_\beta$, and it depends smoothly on $(c,\xi)$. $E(c,0)$ is the Laplacian of the smooth function $I_1(1-|X'^{-1}|^2)$ composed with $X'$, so it is smooth on $\bar{\mathbb D}$ and smooth in $c$. A smooth function minus its circle mean is $R$ times a conormal symbol, so it lies in $Y^2_\beta$, because $\beta<1$. The projection $1-\langle\cdot\rangle$ is bounded on $Y^2_\beta$. Hence $N$ maps into $\mathcal Z$ and is smooth. For $X_b=X_{app}$ the bounds are $C_J\varepsilon^{-K}$. ''')
# Prop 11 step 1
block("*Step 1 (regularity on windows).*","*Step 2 (starting point).*",r'''*Step 1 (regularity on windows).* For $t_0\le0$ let $\Omega=\{t_0-1<t<t_0\}$ and $\Omega'=\{t_0-2<t<\min(t_0+1,0)\}$. Write $\mathcal A\varphi=\partial_i(a^{ik}\partial_k\varphi)$, let $\theta>0$ be the ellipticity constant of $a$, and let $\varphi\in H^1(\Omega')$ satisfy $\langle\varphi\rangle=0$, $\varphi=0$ at $t=0$ if $0\in\bar\Omega'$, and
$$\int a^{ik}\partial_k\varphi\,\partial_i\chi=-\int g\chi\quad\text{for all }\chi\in H^1_0(\Omega')\text{ with }\langle\chi\rangle=0.\tag{6.4}$$
Then for every $m\ge2$, with $C$ depending on $m$, $\theta$ and the bounds of $a$, polynomially in $\theta^{-1}$,
$$\|\varphi\|_{H^m(\Omega)}\le C\big(\|g\|_{H^{m-2}(\Omega')}+\|\varphi\|_{L^2(\Omega')}\big).\tag{6.5}$$
Let $\eta(t)$ be a cut-off, $1$ on $\Omega$ and supported in $\Omega'$ (it need not vanish at $t=0$). Several nested cut-offs are used, and all are functions of $t$ only. So multiplication by them keeps zero means.

*First derivatives.* Take $\chi=\eta^2\varphi$. Then $\int\eta^2a^{ik}\partial_k\varphi\partial_i\varphi=-\int2\eta\eta'\varphi\,a^{tk}\partial_k\varphi-\int g\eta^2\varphi$. By Young's inequality $\frac\theta2\int\eta^2|\nabla\varphi|^2\le C\int_{\mathrm{supp}\,\eta}(\varphi^2+g^2)$.

*Angular derivatives.* Let $D_hf=(f(\cdot,\tau+h)-f)/h$. The function $\chi=D_{-h}(\eta^2D_h\varphi)$ is in $H^1_0$, has zero mean, and $\|\chi\|_{L^2}\le\|\partial_\tau(\eta^2D_h\varphi)\|\le\|\eta\nabla D_h\varphi\|$. Move $D_{-h}$ to the other factor and use $D_h(a^{ik}\partial_k\varphi)=a^{ik}(\cdot,\tau+h)\partial_kD_h\varphi+(D_ha^{ik})\partial_k\varphi$. This gives
$$\int\eta^2a^{ik}(\cdot,\tau+h)\,\partial_kD_h\varphi\,\partial_iD_h\varphi\le C\big(\|\nabla\varphi\|+\|g\|\big)\big(\|\eta\nabla D_h\varphi\|+\|\nabla\varphi\|\big),$$
with norms over the support of $\eta$. So $\|\eta\nabla D_h\varphi\|\le C(\|\nabla\varphi\|+\|g\|)$ uniformly in $h$, and $\nabla\partial_\tau\varphi\in L^2$ with the same bound.

*Second radial derivative.* By (6.4) the distribution $\mathcal A\varphi-g$ vanishes on zero-mean test functions, so it is a distribution $G(t)$ in $t$ alone. Hence $a^{tt}\partial_t^2\varphi=G+g_1$ with $g_1=g-2a^{t\tau}\partial_t\partial_\tau\varphi-a^{\tau\tau}\partial_\tau^2\varphi-(\partial_ia^{ik})\partial_k\varphi\in L^2$. Divide by the smooth function $a^{tt}\ge\theta$ and take the mean. As $\langle\partial_t^2\varphi\rangle=\partial_t^2\langle\varphi\rangle=0$,
$$G=-\frac{\langle g_1/a^{tt}\rangle}{\langle1/a^{tt}\rangle},\qquad\partial_t^2\varphi=\frac{G+g_1}{a^{tt}}.\tag{6.6}$$
So $G$ and $\partial_t^2\varphi$ are in $L^2$ with the required bound. This is (6.5) for $m=2$.

*Induction.* Let (6.5) hold for some $m\ge2$ and let $g\in H^{m-1}$. Test (6.4) with $-\partial_\tau\chi$ for smooth $\chi$. It follows that $\partial_\tau\varphi$ satisfies (6.4) with $g$ replaced by $\partial_\tau g-\partial_i((\partial_\tau a^{ik})\partial_k\varphi)$, which is in $H^{m-2}$ because $\varphi\in H^m$. Here $G$ drops out because it does not depend on $\tau$. So $\partial_\tau\varphi\in H^m$. The only derivative of order $m+1$ that is left is $\partial_t^{m+1}\varphi$. Differentiate (6.6) $m-1$ times in $t$. On the right side $\varphi$ appears only in derivatives of order at most $m+1$ that contain at least one $\partial_\tau$, or of order at most $m$. All of them are controlled. This proves (6.5) for $m+1$. The number of divisions by $\theta$ depends on $m$ only.

''')
r(r'''gives
$$\int_{\mathbb D}R^{-2}\varphi^2dz\le\int_{\mathbb D}|\nabla\varphi|^2dz.\tag{6.4}$$
So $\varphi\in Y^1_0$.''',r'''gives
$$\int_{\mathbb D}R^{-2}\varphi^2dz\le\int_{\mathbb D}|\nabla\varphi|^2dz.\tag{6.7}$$
So $\varphi\in Y^1_0$.''')
r("The right side is $d_bR^2(f+V\\varphi)$ up to a function of $t$. Sum Step 1 over windows.","This is (6.4) with $g=d_bR^2(f+V\\varphi)$. Sum the squares of (6.5) over windows, first for $m=2$ and then for $m=3,4$. (The term $V\\varphi$ is of lower order.)")
r(r'''\in Y^2_{\min(\kappa+1,\,2+\beta)}.\tag{6.5}$$''',r'''\in Y^2_{\min(\kappa+1,\,2+\beta)}.\tag{6.8}$$''')
block("Then $\\mathcal P(\\mu)\\hat\\varphi=\\hat g$. If $\\kappa<\\kappa'$","Fix $\\sigma=1/10$.",r'''Then $\mathcal P(\mu)\hat\varphi=\hat g$.

*Moving the line.* Let $\kappa_0<\kappa<\kappa'$ with $\kappa_0,\kappa'\notin\mathbb Z$ and $g\in Y^2_{\kappa'}$. We claim
$$\chi\varphi=\sum_{\kappa_0<n<\kappa'}\pi_n+\varphi_{\kappa'},\qquad\varphi_{\kappa'}\in Y^0_{\kappa'},\tag{6.9}$$
where the $\pi_n$ are the residues of $e^{\mu t}\mathcal P(\mu)^{-1}\hat g(\mu)$ at the integers $n$. The support of $g$ lies in $t\le-1$, so for $\mathrm{Re}\,\mu\le\kappa'$ we have $|e^{-\mu t}|\le e^{-\kappa't}$ there. By Plancherel $\int\|\hat g(\sigma'+i\omega)\|^2_{L^2(S^1)}d\omega\le C\|g\|^2_{Y^0_{\kappa'}}$ for all $\sigma'\le\kappa'$, and $\hat g$ is analytic for $\mathrm{Re}\,\mu<\kappa'$ with $L^2$ boundary values on $\mathrm{Re}\,\mu=\kappa'$. By (6.1) and (6.2) $\mathcal P(\mu)^{-1}$ is meromorphic in $\mathbb C$, and it can have poles only at integers. For $\omega>0$ let $h(\omega)=\int_{\kappa_0}^{\kappa'}\big(\|\hat g(\sigma'+i\omega)\|^2+\|\hat g(\sigma'-i\omega)\|^2\big)d\sigma'$. By Fubini $\int_0^\infty h\,d\omega<\infty$, so there is a sequence $\omega_i\to\infty$ with $h(\omega_i)\to0$. For $|\mathrm{Im}\,\mu|\ge1$ we have $|\mu\pm n|\ge1$ for all integers $n$. So the proof of Lemma 10(i) bounds $\mathcal P(\mu)^{-1}$ by a constant $C$ for $\kappa_0\le\mathrm{Re}\,\mu\le\kappa'$, $|\mathrm{Im}\,\mu|\ge1$. Apply Cauchy's theorem to $e^{\mu t}\mathcal P(\mu)^{-1}\hat g(\mu)$ on the rectangle with sides $\mathrm{Re}\,\mu=\kappa_0$, $\mathrm{Re}\,\mu=\kappa'-\epsilon$ and $\mathrm{Im}\,\mu=\pm\omega_i$. For fixed $t$ the two horizontal sides contribute at most
$$C\,e^{\max(|\kappa_0|,|\kappa'|)|t|}\int_{\kappa_0}^{\kappa'}\big(\|\hat g(\sigma'+i\omega_i)\|+\|\hat g(\sigma'-i\omega_i)\|\big)d\sigma'\le C(t)\,h(\omega_i)^{1/2}\to0 .$$
The vertical integrals over $|\mathrm{Im}\,\mu|\le\omega_i$ converge in $L^2$ on compact sets of $t$ as $i\to\infty$, and then for $\epsilon\to0$, by Plancherel. The left one is $2\pi i\,\chi\varphi$. The right one is $2\pi i\,\varphi_{\kappa'}$ with $\|\varphi_{\kappa'}\|_{Y^0_{\kappa'}}\le C\|\hat g\|_{L^2(\mathrm{Re}\,\mu=\kappa')}$, by the bound of $\mathcal P(\mu)^{-1}$ on that line. This is (6.9).

If $\kappa_0<0<\kappa'$ and $\chi\varphi\in Y^0_0$, there is no pole at $\mu=0$. Indeed $\int\|\hat\varphi(-\sigma'+i\omega)\|^2d\omega\le C\|\chi\varphi\|^2_{Y^0_0}$ for all $\sigma'>0$, since $e^{\sigma't}\le1$. A pole of $\hat\varphi$ at $0$ would make this integral unbounded as $\sigma'\downarrow0$. In each use of (6.9) below, $\chi\varphi$ minus the residue terms (cut off near the centre) again satisfies an equation of type (6.4) near the centre. So Step 1 improves $Y^0_{\kappa'}$ to $Y^4_{\kappa'}$.

''')
r("If $\\tilde\\varphi$ has zero circle means, (6.4) bounds","If $\\tilde\\varphi$ has zero circle means, (6.7) bounds")
r("(ii) $\\mathcal P(\\mu)^{-1}$ is meromorphic for $\\mathrm{Re}\\,\\mu>0$, with at most simple poles at the integers $n\\ge1$.","(ii) $\\mathcal P(\\mu)^{-1}$ is meromorphic in $\\mathbb C$ with poles only at integers, and the poles at the integers $n\\ge1$ are at most simple.")
r("(ii) By (6.1) $g_f$ has at most simple poles at $n\\ge1$.","(ii) The integrand in (6.1) is entire in $\\mu$. So $g_f$ is meromorphic with poles only at integers, at most simple ones at $n\\ge1$. With (6.2) and $\\gamma=-\\mu^2\\langle g_f\\rangle/\\mathcal D$ the same holds for $\\mathcal P(\\mu)^{-1}f=g_f+\\gamma g_1$, up to the order of the poles.")
# remarks
r('''3. **What is not shown.**''',r'''3. **Size of $\alpha-1/2$ (formal, not used in the proof).** Near $x=0$ and $\alpha=1/2$ insert $\varphi=a(x)(1-p^2)$ in the form of Section 7. By Lemma 7 its potential part is about $8\int(x^2-(2\alpha-1))a^2dx$, because $2\int_{-1}^1\nu^2(1-p^2)dp=8\int_{-1}^1\frac{1-p^2}{(1+p^2)^2}dp=8$ at $x=0$. The gradient part is $\varepsilon^2\cdot\frac{64}{105}\int a'^2dx$, because $\int_{-1}^1(1-p^2)^2\frac{1+p^2}2dp=\frac{64}{105}$. This is a harmonic oscillator with length of order $\sqrt\varepsilon$. Its lowest odd state has zero energy when $2\alpha-1=3\varepsilon\sqrt{8/105}$. So one expects the crossing at $\alpha-\frac12\approx\frac32\sqrt{8/105}\,\varepsilon\approx0.414\,\varepsilon$. The numerical crossings agree with this. The ratio $(\alpha-\frac12)/\varepsilon$ is @@RATIOS@@.
4. **What is not shown.**''')
open(p,'w').write(s)
EOF
python3 -I runs/g/edit.py out/proof.md && grep -c ";" out/proof.md; grep -n "6\.4)\|6\.5)\|6\.8)\|6\.7)" out/proof.md | cut -c1-110; cat runs/g/r1.log; cut -c1-70 runs/g/k46*.log | grep crossing

description:
Write out the compressed proof steps and start refinement runs

timeout:
60000
````

### TOOL RESULT  2026-12-26T09:06:58

````
Exit code 1
[1]   Done                    OMP_NUM_THREADS=8 setsid nohup $P -I out/src/refine.py $PWD/out/src runs/g/n40_0.1.json off0.03 0.03 52,64,80,96 runs/g/r1 > runs/g/r1.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=3 setsid nohup $P -I out/src/kernel_prediction.py $PWD/out/src $1 46 $2 $3 > runs/g/k46_$1.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=3 setsid nohup $P -I out/src/kernel_prediction.py $PWD/out/src $1 46 $2 $3 > runs/g/k46_$1.log 2>&1
0
226:*Second radial derivative.* By (6.4) the distribution $\mathcal A\varphi-g$ vanishes on zero-mean test fun
228:So $G$ and $\partial_t^2\varphi$ are in $L^2$ with the required bound. This is (6.5) for $m=2$.
230:*Induction.* Let (6.5) hold for some $m\ge2$ and let $g\in H^{m-1}$. Test (6.4) with $-\partial_\tau\chi$ 
234:So $\varphi\in Y^1_0$. Multiply the equation by $d_bR^2$. This is (6.4) with $g=d_bR^2(f+V\varphi)$. Sum t
246:If $\kappa_0<0<\kappa'$ and $\chi\varphi\in Y^0_0$, there is no pole at $\mu=0$. Indeed $\int\|\hat\varphi
275:If $\tilde\varphi$ has zero circle means, (6.7) bounds $\int R^{\beta-2}\tilde\varphi^2$ and $\int R^{-2}\
````

## ASSISTANT  2026-12-26T09:07:56

The proof edits are in and the background runs have finished. Next I'll check their results and the edited passages.

### TOOL CALL Bash  2026-12-26T09:07:58

````
command:
cd /WORK; date -u; tail -n 8 runs/g/r1.log | cut -c1-200; ls -la runs/g | tail -n 30; for f in runs/g/k46_*.log runs/g/k_0.*.log; do echo "$f: $(tail -n 1 $f | cut -c1-150)"; done; wc -l out/proof.md; diff <(cat runs/g/proof_before_review.md) out/proof.md | grep -c '^>'; grep -n "@@\|tag{" out/proof.md | cut -c1-140; head -c 600 out/src/symflows.py; echo; head -c 700 out/src/make_certificate.py

description:
Inspect run results and equation tags in the edited proof
````

### TOOL RESULT  2026-12-26T09:07:58

````
Sat Dec 26 09:07:58 UTC 2026
eps 0.1 s 0.03 N 52 al 0.54379307 res 7.8e-06 max 6.4e-05
eps 0.1 s 0.03 N 64 al 0.54368287 res 3.0e-06 max 3.2e-05
total 280
drwxrwxr-x 2 user user  4096 Dec 26 09:07 .
drwxrwxr-x 4 user user  4096 Dec 26 09:04 ..
-rw-rw-r-- 1 user user 17870 Dec 26 09:06 edit.py
-rw-rw-r-- 1 user user  1838 Dec 26 09:07 k46_0.05.log
-rw-rw-r-- 1 user user  1639 Dec 26 09:07 k46_0.1.log
-rw-rw-r-- 1 user user   498 Dec 26 09:04 k_0.05.log
-rw-rw-r-- 1 user user   498 Dec 26 09:04 k_0.1.log
-rw-rw-r-- 1 user user   499 Dec 26 09:04 k_0.15.log
-rw-rw-r-- 1 user user   496 Dec 26 09:04 k_0.2.log
-rw-rw-r-- 1 user user   501 Dec 26 09:04 k_0.3.log
-rw-rw-r-- 1 user user   497 Dec 26 09:04 k_0.5.log
-rw-rw-r-- 1 user user   136 Dec 26 09:04 n40.log
-rw-rw-r-- 1 user user 61681 Dec 26 09:04 n40_0.1.json
-rw-rw-r-- 1 user user 58962 Dec 26 09:06 proof_before_review.md
-rw-rw-r-- 1 user user   116 Dec 26 09:07 r1.log
-rw-rw-r-- 1 user user 34183 Dec 26 09:07 r1_52.json
-rw-rw-r-- 1 user user 51286 Dec 26 09:07 r1_64.json
runs/g/k46_0.05.log:   lin resid wall max 7.4e-06 rms 4.1e-06
runs/g/k46_0.1.log:   lin resid wall max 6.9e-07 rms 3.8e-07
runs/g/k_0.05.log:   lin resid wall max 1.7e-04 rms 8.7e-05
runs/g/k_0.1.log:   lin resid wall max 5.4e-05 rms 2.8e-05
runs/g/k_0.15.log:   lin resid wall max 2.9e-05 rms 1.5e-05
runs/g/k_0.2.log:   lin resid wall max 2.3e-05 rms 1.2e-05
runs/g/k_0.3.log:   lin resid wall max 2.5e-05 rms 1.3e-05
runs/g/k_0.5.log:   lin resid wall max 6.6e-05 rms 3.4e-05
341 out/proof.md
54
41:$$\mathcal L\varphi=\partial_Y^2\varphi+2\alpha\nu^3\varphi=\nu\big[\partial_p(\nu\,\partial_p\varphi)+2\alpha\nu^2\varphi\big].\tag{2.1}
45:$$\mathcal B_\alpha(\varphi)=\int_D\big(\nu\varphi_p^2-2\alpha\nu^2\varphi^2\big)\,dx\,dp.\tag{2.2}$$
106:$$\int_0^X\int_0^{\pi/2}\varphi(x,s\sin\beta)\,d\beta\,dx=0\qquad\text{for all }X<r_0.\tag{4.1}$$
116:$$\bar e=1-2\alpha+2\alpha x^2=1-2\alpha(1-x^2).\tag{4.2}$$
157:$$X=X_b\circ\Phi_c\circ S_\xi,\qquad\psi\circ X=I_1(1-|z|^2).\tag{5.1}$$
169:$$E=-\frac{2I_1}{\sqrt{\hat g}}\Big[\partial_i\big(\sqrt{\hat g}\,\hat g^{it}\big)+2\sqrt{\hat g}\,\hat g^{tt}\Big].\tag{5.2}$$
180:$$\varphi=2I_1\Big[(1-R^2)^2\big(\dot c_1z_1+\dot c_2(z_1^2-z_2^2)-\dot c_3z_2-2\dot c_4z_1z_2\big)+R^2\dot\xi\Big].\tag{5.3}$$
184:$$DN(0,0)(\dot c,\dot\xi)=(1-\langle\cdot\rangle)\big[\Delta\varphi-V\varphi+\nabla r_b\cdot\dot X\big].\tag{5.4}$$
196:$$g_f(\tau)=\frac{\mathcal D}{4\mu\sin\pi\mu}\int_{\tau-2\pi}^\tau\Big[e^{-i\pi\mu}\Big(\frac{W(\tau)}{W(\tau')}\Big)^\mu+e^{i\pi\mu}\Bi
202:$$\langle g_1\rangle=\mathcal D/\mu^2 .\tag{6.2}$$
209:$$\int_M(\nabla\varphi\cdot\nabla\chi+V\varphi\chi)=-\int_Mf\chi\quad\text{for all }\chi\in H^1_0\text{ with zero circle means},\tag{6.3
215:$$\int a^{ik}\partial_k\varphi\,\partial_i\chi=-\int g\chi\quad\text{for all }\chi\in H^1_0(\Omega')\text{ with }\langle\chi\rangle=0.\t
217:$$\|\varphi\|_{H^m(\Omega)}\le C\big(\|g\|_{H^{m-2}(\Omega')}+\|\varphi\|_{L^2(\Omega')}\big).\tag{6.5}$$
227:$$G=-\frac{\langle g_1/a^{tt}\rangle}{\langle1/a^{tt}\rangle},\qquad\partial_t^2\varphi=\frac{G+g_1}{a^{tt}}.\tag{6.6}$$
233:$$\int_{\mathbb D}R^{-2}\varphi^2dz\le\int_{\mathbb D}|\nabla\varphi|^2dz.\tag{6.7}$$
237:$$R^2(1-\langle\cdot\rangle)P(\chi\varphi)=g,\qquad\varphi\in Y^4_\kappa\Rightarrow g\in Y^2_{\min(\kappa+1,\,2+\beta)}.\tag{6.8}$$
241:$$\chi\varphi=\sum_{\kappa_0<n<\kappa'}\pi_n+\varphi_{\kappa'},\qquad\varphi_{\kappa'}\in Y^0_{\kappa'},\tag{6.9}$$
286:$$\|\dot\xi\|_{Y^4_\beta}\le C\big(\|DN(0,\xi)(0,\dot\xi)\|_{\mathcal Z}+\|\dot\xi\|_{Y^3_\beta}\big).\tag{8.1}$$
315:$$\lambda(\tfrac12-\delta)>0>\lambda(\tfrac12+\delta).\tag{9.1}$$
321:$$\mathcal F(s,\alpha,q,\sigma)=\big(N_\alpha(sv_\alpha+q)-\sigma k_\alpha,\ \ell_\alpha(q)\big)=0\in\mathcal Z^+\times\mathbb R .\tag{9
340:3. **Size of $\alpha-1/2$ (formal, not used in the proof).** Near $x=0$ and $\alpha=1/2$ insert $\varphi=a(x)(1-p^2)$ in the f
[... 979 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:07:59

````
command:
cd /WORK; cat notes_review.md | cut -c1-1800; wc -c out/README.md out/summary.json; cat out/README.md

description:
Reread the review and the README
````

### TOOL RESULT  2026-12-26T09:07:59

````
[setup line removed]
Closest earlier result: Drivas and Elgindi, arXiv:2203.17221, Section 3.3: unique flow on the disk (Lemma 3.20), one constructed flow near ellipses, the general question left open as Open Question 4
[setup line removed]

# Review report on the submission for PC-10039

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Fix a smooth bounded simply connected region in the plane with an impermeable wall." | settled | Vessel M(alpha, eps) of Section 0. Its wall is a real analytic simple closed curve with nonzero velocity. I checked the velocity formula by hand. |
| "smooth, nonzero, time-independent velocities that solve the incompressible Euler equations without forcing and are tangent to the wall" | settled | Lemma 1 with Lemma 9 (Laplacian of psi constant on level curves) and Proposition 14 (smooth up to the wall and at the centre). |
| "isochronal if there is a common time T > 0 at which its particle map returns every point" | settled | Lemma 1: one nondegenerate centre and a linear area function give the period T = area / max psi on every orbit, the wall included. The area condition holds exactly by the choice of unknowns in Section 5. |
| "Can two such flows exist in the same vessel with velocities that are not constant nonzero multiples of one another?" | settled, answer yes | Theorem of Section 0, end of Section 9: three flows in one vessel. Two have their stagnation points off the axis x = 0 on opposite sides, the third has it on the axis. |

No word of the question was narrowed. The question asks for existence in some vessel, and the theorem gives vessels for every small eps. The vessel is not explicit (alpha depends on eps and eps(delta) is not computed). The submission says so. This does not narrow an existence question.

## What I checked and how

All code is mine, in the reviewer folder, except the checker which I ran unchanged in a copy.

1. Statement. Same model and conventions as the problem entry. The quote of Open Question 4 matches the survey text (arXiv:2203.17221, Section 3.3).
2. Proof, read line by line (all 302 lines).
   - Lemma 2 and the identities of Lemma 3 (kernel element, L phi_k a function of rho, wall values 2 t B kappa, mean of a(x) e-bar, c_n d_n = 1/(2n+1)): rederived by hand. All correct.
   - Lemma 5 (trace identity): tested on the zero-mean polynomial (x^2-p^2)(1+3 rho)+0.7(x^4-6x^2p^2+p^4). Left and right sides agree: 0.11997 and 0.11997 at X = 0.3, 1.37837 and 1.37837 at X = 0.7, 4.70000 and 4.70000 at X = 1. The constant pi r0/2 in the inequality follows from the stated Cauchy-Schwarz step.
   - Lemma 6 (coercivity, even-even, zero circle means): own Galerkin with basis (1-rho) x^(2a) p^(2b), a+b <= n. Lowest ratio at alpha = 0.4, 0.5, 0.55, 0.6: 0.9866, 0.9921, 0.9940, 0.9955 at n = 18, stable from n = 10 on. Control with circle means allowed (n = 14): 0.328, 0.014, -0.233, -0.580. So the mean condition is what saves coercivity above 1/2, as the proof says.
   - Lemma 7 (odd class): lowest ratio 0.344, 0.217, 0.047, -0.185, -0.508 at alpha = 0.4, 0.45, 0.5, 0.55, 0.6 (n = 18). Sign change at 1/2 as claimed. The identity in (ii) was rederived by hand.
   - Lemma 10: own Fourier collocation of R^(2-mu) P(R^mu g). The mean of g_1 equals D/mu^2 with relative error below 3e-13 for (a1,a2) = (1,1), (1,4), (0.3,2) and mu = 0.4, 1.6, 2.4, 3.3+0.7i. The operator projected on zero-mean functions has two singular values near 1e-13 at mu = 1, 2, 3, 4, 5 and smallest singular value above 1 at mu = 0.5, 1.5, 2.4, 3.5. So the poles sit only at integers and each residue space has dimension two, as stated.
   - Sections 5 to 9 (unknowns, linear theory, Newton step, smoothness, reduction and intermediate value
[... 8832 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:08:00

````
command:
cd /WORK; wc -l out/verify.py; sed -n '1,30p' out/verify.py; grep -n "^def " out/verify.py; sed -n '/^def quality/,/^def claim3/p' out/verify.py; sed -n '/^def claim4/,$p' out/verify.py

description:
Read the parts of the checker to be changed
````

### TOOL RESULT  2026-12-26T09:08:00

````
172 out/verify.py
#!/usr/bin/env python3
"""Checks for "Two (in fact three) isochronal steady Euler flows in one vessel".
Run:  python3 -I verify.py   (from this folder, needs numpy, scipy, sympy, mpmath, and flows.json)
The theorem is proved by hand in proof.md. This program
 - checks in exact arithmetic the closed identities on which the proof rests (marked EXACT),
 - checks numerically stored flows and eigenvalues that illustrate the theorem (marked NUMERICAL, not part of the proof).
It shares no code with the solver in src/. Each claim contains negative controls: wrong inputs that must be rejected."""
import json, os, sys
import numpy as np, sympy as S, mpmath as mp
from scipy.linalg import eigh
HERE=os.path.dirname(os.path.abspath(__file__)); RES={}
def check(n,name,ok): RES.setdefault(n,[]).append(bool(ok)); print('   [%s] %s'%('ok' if ok else 'FAILED',name),flush=True)
x,p,al,t,r=S.symbols('x p alpha t r',positive=True); R0=S.Rational
rho=x**2+p**2; j=1-al+al*rho; nu=1/j; Yal=(1-al+al*x**2)*p+al*p**3/3; q=1-rho; psi0=q-al*q**2/2
zero=lambda e:S.simplify(S.together(e))==0
dY=lambda f:S.diff(f,p)*nu
Mop=lambda f:S.diff(nu*S.diff(f,p),p)+2*al*nu**2*f          # L = nu*Mop
def mean(f):
    """circle mean of a polynomial in x,p as a polynomial in t=radius^2 (exact)"""
    out=0
    for (a,b),c in S.Poly(S.expand(f),x,p).terms():
        if a%2 or b%2: continue
        out+=c*S.gamma(R0(a+1,2))*S.gamma(R0(b+1,2))/(S.pi*S.gamma(R0(a+b,2)+1))*t**((a+b)//2)
    return S.expand(S.simplify(out))

# ---------------------------------------------------------------- map evaluation for stored flows
def jac_jets(k,a,b,z):
    """Jacobi polynomial P_k^(a,b)(z) with first and second derivative, three-term recurrence"""
    P0=[np.ones_like(z),0*z,0*z]; P1=[(a+1)+(a+b+2)*(z-1)/2,0*z+(a+b+2)/2,0*z]
    if k==0: return P0
12:def check(n,name,ok): RES.setdefault(n,[]).append(bool(ok)); print('   [%s] %s'%('ok' if ok else 'FAILED',name),flush=True)
18:def mean(f):
27:def jac_jets(k,a,b,z):
35:def rad(n,m,s):
39:def modes(N): X=[(n,m) for m in range(N+1) for n in range(m,N+1,2)]; return X,[o for o in X if o[1]>0]
40:def jets(N,v,eps,s,th):
48:def laplace_psi(X,Y,s):
54:def quality(N,v,eps,alpha,c=None):
62:def odd_eigs(N,v,eps,M):
75:def claim1(D):
90:def claim2(D):
114:def claim3(D):
137:def claim4(D):
148:def claim5(D):
def quality(N,v,eps,alpha,c=None):
    """largest relative errors: vorticity not constant on level curves, Jacobian not constant, wall mismatch"""
    c=2*alpha/3 if c is None else c
    s=np.linspace(.05,1,24); th=(np.arange(97)+.37)*2*np.pi/97; Rg,T=np.meshgrid(s,th,indexing='ij')
    X,Y=jets(N,v,eps,Rg,T); L,d=laplace_psi(X,Y,Rg)
    vort=np.max(np.ptp(L,axis=1)/abs(L.mean(1))); jc=np.ptp(d)/d.mean()
    xb,yb=X['v'][-1],Y['v'][-1]; qq=np.maximum(1-xb*xb,0); wall=np.max(abs(abs(yb)-eps*(np.sqrt(qq)-c*qq**1.5)))/eps
    return vort,jc,wall,d.min()
def odd_eigs(N,v,eps,M):
    """two lowest eigenvalues of -Laplace+F'(psi) on functions odd in x, even in y (Galerkin)"""
    g,w=np.polynomial.legendre.leggauss(M+N//2+8); s=(g+1)/2; w=w/2; nt=2*(M+N//2+12); th=(np.arange(nt)+.5)*2*np.pi/nt
    Rg,T=np.meshgrid(s,th,indexing='ij'); X,Y=jets(N,v,eps,Rg,T); L,d=laplace_psi(X,Y,Rg); W=w[:,None]*Rg*2*np.pi/nt
    cf=np.polynomial.polynomial.polyfit(s*s,L.mean(1),N//2-1); V=-2*np.polynomial.polynomial.polyval(Rg**2,np.polynomial.polynomial.polyder(cf))
    xr,xt,yr,yt=X['r'],X['t']/Rg,Y['r'],Y['t']/Rg; B=[]
    for m in range(1,M+1,2):
        a0,b0,_=rad(m,m,Rg)
        for n in range(m+2,M+1,2): a,b,_=rad(n,m,Rg); B.append([((a-a0)*np.cos(m*T)),((b-b0)*np.cos(m*T)),(-m*(a-a0)/Rg*np.sin(m*T))])
    f,fr,ft=[np.array([o[i].ravel() for o in B]) for i in range(3)]
    gx=((fr*yt.ravel()-ft*yr.ravel())/d.ravel()); gy=((-fr*xt.ravel()+ft*xr.ravel())/d.ravel()); W=(W*d).ravel()
    A=(gx*W)@gx.T+(gy*W)@gy.T+(f*(W*V.ravel()))@f.T; return eigh(A,(f*W)@f.T,eigvals_only=True,subset_by_index=[0,1])

def claim1(D):
    print('CLAIM 1 (Theorem, p
[... 7436 more characters cut ...]
````

## ASSISTANT  2026-12-26T09:08:08

The refinement is running and converging. While it finishes, I'll reread the edited proof in context, because I changed the wording of Lemma 10(ii) and the contour argument.

### TOOL CALL Bash  2026-12-26T09:08:09

````
command:
cd /WORK; sed -n '190,207p' out/proof.md; echo =====; sed -n '229,256p' out/proof.md

description:
Reread Lemma 10 and Proposition 11 Steps 2 and 3
````

### TOOL RESULT  2026-12-26T09:08:09

````
**Lemma 10 (behaviour at the centre).** Let $a_1,a_2>0$ and $P=a_1\partial_1^2+a_2\partial_2^2$. For $\mu\in\mathbb C$ and $g$ on $S^1$ with $\langle g\rangle=0$ let $\mathcal P(\mu)g=R^{2-\mu}(1-\langle\cdot\rangle)P(R^\mu g(\tau))$.
(i) If $\mathrm{Re}\,\mu\notin\mathbb Z$, then $\mathcal P(\mu)$ has an inverse on zero-mean functions in $L^2(S^1)$. On each line $\mathrm{Re}\,\mu=\kappa\notin\mathbb Z$ its norm is bounded uniformly in $\mathrm{Im}\,\mu$, and the bound is polynomial in $a_i^{\pm1}$.
(ii) $\mathcal P(\mu)^{-1}$ is meromorphic in $\mathbb C$ with poles only at integers, and the poles at the integers $n\ge1$ are at most simple. If $\varrho$ is in the range of the residue at $n$, then $R^n\varrho$ is a homogeneous polynomial $\pi_n$ of degree $n$ with zero circle means and $P\pi_n\in\mathbb CR^{n-2}$. For $n=1$ these are the combinations of $z_1,z_2$, and for $n=2$ those of $z_1^2-z_2^2$ and $z_1z_2$.

*Proof.* Let $w=z_1/\sqrt{a_1}+iz_2/\sqrt{a_2}$. Then $P=\Delta_w$. On $R=1$, $w=W(\tau)=c_+e^{i\tau}+c_-e^{-i\tau}$ with $c_\pm=\frac12(a_1^{-1/2}\pm a_2^{-1/2})$ and $|c_-|<c_+$. Let $\omega=\arg w$. Then $d\omega=\mathcal D\,d\tau/|W|^2$ with $\mathcal D=c_+^2-c_-^2=(a_1a_2)^{-1/2}$. To solve $P(R^\mu g)=R^{\mu-2}f$ write $R^\mu g=|w|^\mu G(\omega)$, so $g=|W|^\mu G$ and $G''+\mu^2G=|W|^{2-\mu}f$. If $\mu\notin\mathbb Z$ there is a unique solution $g=:g_f$. In the Fourier basis $e^{in\omega}$ the inverse of $\partial_\omega^2+\mu^2$ is $1/(\mu^2-n^2)$. As $\max(|\mu-n|,|\mu+n|)\ge\max(|\mu|,|n|)$ and $\min\ge\mathrm{dist}(\mathrm{Re}\,\mu,\mathbb Z)$, we get $\|g_f\|\le C(1+|\mu|)^{-1}\|f\|$ on each line $\mathrm{Re}\,\mu=\kappa\notin\mathbb Z$. The periodic Green function of $\partial_\omega^2+\mu^2$ is $\cos(\mu(\pi-\vartheta))/(2\mu\sin\pi\mu)$ for $\vartheta=\omega-\omega'\in(0,2\pi)$. Hence

$$g_f(\tau)=\frac{\mathcal D}{4\mu\sin\pi\mu}\int_{\tau-2\pi}^\tau\Big[e^{-i\pi\mu}\Big(\frac{W(\tau)}{W(\tau')}\Big)^\mu+e^{i\pi\mu}\Big(\frac{\overline{W(\tau)}}{\overline{W(\tau')}}\Big)^\mu\Big]f(\tau')\,d\tau',\tag{6.1}$$

where $W^\mu=c_+^\mu e^{i\mu\tau}(1+\varkappa e^{-2i\tau})^\mu$ with $\varkappa=c_-/c_+$, $|\varkappa|<1$, and $\overline W^{\,\mu}=c_+^\mu e^{-i\mu\tau}(1+\varkappa e^{2i\tau})^\mu$ (continuous branches).

*The mean of $g_1$.* Take $f=1$ and $\tau'=\tau-s$. The first term is $e^{-i\pi\mu}e^{i\mu s}(1+\varkappa e^{-2i\tau})^\mu(1+\varkappa e^{2is}e^{-2i\tau})^{-\mu}$. It is a convergent power series in $e^{-2i\tau}$ with constant term $e^{-i\pi\mu}e^{i\mu s}$. Its mean over $\tau$ is this constant term, and $\int_0^{2\pi}e^{-i\pi\mu}e^{i\mu s}ds=2\sin(\pi\mu)/\mu$. The second term gives the same. So

$$\langle g_1\rangle=\mathcal D/\mu^2 .\tag{6.2}$$

(i) $\mathcal P(\mu)g=f$ with $\langle f\rangle=0$ means $P(R^\mu g)=R^{\mu-2}(f+\gamma)$ for a constant $\gamma$, that is $g=g_f+\gamma g_1$. By (6.2) the condition $\langle g\rangle=0$ gives exactly one $\gamma=-\mu^2\langle g_f\rangle/\mathcal D$. Also $|\gamma|\le C(1+|\mu|)\|f\|$ (use $|\langle g_f\rangle|\le\|g_f\|$) and $\|g_1\|\le C(1+|\mu|)^{-1}$. This proves (i).

(ii) The integrand in (6.1) is entire in $\mu$. So $g_f$ is meromorphic with poles only at integers, at most simple ones at $n\ge1$. With (6.2) and $\gamma=-\mu^2\langle g_f\rangle/\mathcal D$ the same holds for $\mathcal P(\mu)^{-1}f=g_f+\gamma g_1$, up to the order of the poles. The residue of $g_1$ at $n$ is a combination of $W^n\int_0^{2\pi}W^{-n}d\tau$ and its conjugate. As $W^{-n}=c_+^{-n}e^{-in\tau}(1+\varkappa e^{-2i\tau})^{-n}$ contains only the frequencies $-n,-n-2,\dots$, the integral is zero, so $g_1$ is regular at $n$. Hence $g_f+\gamma g_1$ has at most a simple pole. Its residue $\varrho$ has zero mean and satisfies $\mathcal P(n)\varrho=0$, that is $P(R^n\varrho)=\gamma'R^{n-2}$. If $\gamma'=0$, then $R^n\varrho$ is a single-valued harmonic function of $w$, homogeneous of degree $n$, so it is a combination of $\mathrm{Re}\,w^n$ and $\mathrm{Im}\,w^n$. If $n$ is even
[... 7220 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:08:10

````
command:
cd /WORK; sed -n '66,84p' out/proof.md; echo =====; sed -n '146,188p' out/proof.md

description:
Reread Proposition 4, Lemma 8 and Lemma 9
````

### TOOL RESULT  2026-12-26T09:08:10

````
The second formula holds for all $u\in C^\infty$ by density. With $\mathcal M=\int_0^\rho m_0$ and $j'=\alpha$, the equation $\langle a\bar e\rangle=m'$ is $j\mathcal M'-\alpha\mathcal M=m'$, that is $j^2(\mathcal M/j)'=m'$. It is solved by $\mathcal M=j\int_0^\rho m'/j^2$. Take $m_0=\mathcal M'$ and $u=\mathcal A^{-1}m_0$. Now $\varphi''=\varphi'-a\bar e$ must satisfy $\mathcal L\varphi''=G$, $\langle\varphi''\rangle=0$ and $\varphi''=b$ on $\partial D$, where $b=-\varphi_a-a\bar e$ on $\partial D$. By Step 1, $b$ is a smooth function of $p^2$ on $\partial D$ (put $x^2=1-p^2$). Its circle mean is $\langle b\rangle=m'(1)-m'(1)=0$.

*Step 3 (correct the wall values).* For $k\in C^\infty([0,1])$ let

$$\varphi_k=-\mathcal K(\rho)+2p\int_0^pk(x^2+r^2)\,dr,\qquad\mathcal K(\rho)=\int_0^\rho k .$$

Then $\partial_p\varphi_k=2\int_0^pk(x^2+r^2)dr$ and, with $\partial_p\nu=-2\alpha p\nu^2$, $\partial_p(\nu\partial_p\varphi_k)+2\alpha\nu^2\varphi_k=2\nu k-2\alpha\nu^2\mathcal K$. This is a function of $\rho$, so $\mathcal L\varphi_k=G(\rho)$. The mean of $\varphi_k$ is zero. Indeed let $w=\int_0^pk(x^2+r^2)dr$. By the divergence theorem on the disc of radius $R$, $\int_0^{2\pi}p\,w\,d\tau=\int_{\{\rho<R^2\}}\partial_pw\,dx\,dp=\int_{\{\rho<R^2\}}k=\pi\mathcal K(R^2)$, so $\langle2pw\rangle=\mathcal K$. On $\partial D$, with $k(s)=\kappa(1-s)$ and $t=p^2$,

$$\varphi_k=-\mathcal K(1)+2p\int_0^p\kappa(p^2-r^2)\,dr=-\mathcal K(1)+2t\,(\mathcal B\kappa)(t).$$

Write $b=b(0)+t\,b_1(t)$ with $b_1$ smooth, and choose $\kappa=\frac12\mathcal B^{-1}b_1$. Then $\varphi_k-b$ is constant on $\partial D$. Both have circle mean zero, so the constant is zero. Take $\varphi''=\varphi_k$. All steps are linear, continuous, and smooth in $\alpha$. $\square$

**Proposition 4.** For every integer $J\ge0$ there are $\varepsilon_J>0$ and a family of even-even functions $\psi_{app}=\psi_{app}(\alpha,\varepsilon)$ on $\bar D'_\alpha$, smooth jointly in the space variables, $\alpha\in[1/4,3/5]$ and $\varepsilon^2\in[0,\varepsilon_J^2]$, such that
(a) $\psi_{app}=\psi_0$ at $\varepsilon=0$, $\psi_{app}=0$ on the wall, $\psi_{app}>0$ inside, and the centre is the only critical point, a nondegenerate maximum,
(b) $|\{\psi_{app}>s\}|=\pi(I_1-s)$ for $0\le s\le I_1$, in the measure $dx\,dY$,
(c) $\partial_Y^2\psi_{app}+\varepsilon^2\partial_x^2\psi_{app}=G_{app}(\psi_{app})+\varepsilon^{2J+2}r$, where $G_{app}$ is smooth near $[0,I_1]$, $G_{app}-F_0=O(\varepsilon^2)$ in $C^1$, and $r$ is smooth jointly in all variables.

*Proof.* *Area functions.* Let $\psi(\cdot,\lambda)$ be a smooth family of even-even functions that vanish on the wall and are close to $\psi_0$ in $C^\infty$, with parameter $\lambda=(\alpha,\varepsilon^2)$. Then the centre is the only critical point. We claim that $W(v,\lambda)=|\{\psi>\max\psi-v\}|$ is smooth in $(v,\lambda)$ for $0\le v\le\max\psi$, up to $v=0$.
=====

*Proof.* Let $H=I_1-\psi$ and let $\Phi_t$ be its Hamiltonian flow. By Lemma 1's computation all orbits have the same period $T$. On the positive horizontal axis $H(s,0)=s^2h(s^2)$ with $h>0$, so $H(s,0)=I_1R^2$ defines $s=s(R)$, a smooth odd increasing function. Put $X(Re^{i\tau})=\Phi_{T\tau/2\pi}(s(R),0)$, with the orientation chosen so that $X$ preserves orientation. This is a bijection, smooth with smooth inverse for $R>0$, and $\psi\circ X=I_1(1-R^2)$. The area element is $dH\,dt=2I_1R\,dR\,\frac T{2\pi}d\tau$, so the determinant is constant. Near $0$ let $B_t=D\Phi_t(0)$ and $\Lambda(v)=\frac1T\int_0^TB_{-t}\Phi_t(v)dt$. Then $D\Lambda(0)=1$ and $\Lambda\Phi_t=B_t\Lambda$. By the reflection symmetries $B_t=A\,\mathrm{Rot}\,A^{-1}$ with $A$ diagonal. Both reflections conjugate $\Phi_t$ to $\Phi_{-t}$, so $\Lambda$ commutes with them, and $\Lambda(s,0)=(\ell(s),0)$ with $\ell$ smooth and odd. Hence $X(z)=\Lambda^{-1}\big(AA_{11}^{-1}\frac{\ell(s(R))}Rz\big)$ near $0$. As $\ell(s(R))/R$ is a smooth even function of $R$, $X$ is smooth at $0$, and $DX(0)$ is invertible.

*Bound
[... 10252 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:08:11

````
command:
cd /WORK; grep -h -i "cross\|al\*" runs/g/k46_*.log runs/g/k_0.*.log | cut -c1-200; head -c 500 runs/g/k_0.1.log; echo; cat runs/g/r1.log; sed -n '262,300p' out/proof.md

description:
Show crossing values, refinement progress and Section 7 and 8 text
````

### TOOL RESULT  2026-12-26T09:08:11

````
0.05 46 crossing al 0.5212103 [5.78207036e-04 2.98229208e+02] coef ['6e-01', '9e-01', '1e+00', '8e-01', '5e-01', '3e-01', '2e-01', '7e-02', '3e-02', '1e-02', '4e-03']
0.1 46 crossing al 0.5433556 [8.43008784e-05 1.53564996e+02] coef ['7e-01', '1e+00', '8e-01', '4e-01', '2e-01', '8e-02', '3e-02', '8e-03', '2e-03', '6e-04', '2e-04']
0.05 32 crossing al 0.5213033 [-2.43609082e-04  3.15681072e+02] coef ['6e-01', '9e-01', '1e+00', '8e-01', '5e-01', '3e-01', '1e-01', '3e-02']
0.1 32 crossing al 0.5433582 [-2.18038570e-05  1.53769071e+02] coef ['7e-01', '1e+00', '8e-01', '4e-01', '2e-01', '8e-02', '3e-02', '4e-03']
0.15 32 crossing al 0.5662939 [-7.99677303e-05  1.05700976e+02] coef ['9e-01', '9e-01', '6e-01', '3e-01', '1e-01', '3e-02', '9e-03', '1e-03']
0.2 32 crossing al 0.5898587 [-5.05432088e-05  8.20687257e+01] coef ['9e-01', '9e-01', '5e-01', '2e-01', '6e-02', '2e-02', '5e-03', '8e-04']
0.3 32 crossing al 0.6381434 [-2.80045826e-05  5.92942602e+01] coef ['1e+00', '8e-01', '3e-01', '1e-01', '4e-02', '1e-02', '3e-03', '6e-04']
0.5 32 crossing al 0.7343738 [-1.70028010e-05  4.33212999e+01] coef ['1e+00', '6e-01', '3e-01', '1e-01', '4e-02', '1e-02', '5e-03', '9e-04']
0.1 32 crossing al 0.5433582 [-2.18038570e-05  1.53769071e+02] coef ['7e-01', '1e+00', '8e-01', '4e-01', '2e-01', '8e-02', '3e-02', '4e-03']
fit err [0.00727257] [0.00380725] offset -161.86339514863033
pred dx/s by degree ['5e-08', '2e-02', '6e-02', '1e-01', '1e-01', '1e-01', '1e-01', '1e-01', '9e-02', '7e-02', '5e-02', '3e-02', '2e-02', '1e-02', '8e-03', '4e-03', '3e-04']
  lin resid jac max 1.5e-02 rms 1.6e-03
  lin resid vort max 4.6e-01 rms 3.0e-02
  lin resid wall max 5.4e-05 rms 2.8e-05

eps 0.1 s 0.03 N 52 al 0.54379307 res 7.8e-06 max 6.4e-05
eps 0.1 s 0.03 N 64 al 0.54368287 res 3.0e-06 max 3.2e-05

*Proof.* Let $\|\varphi\|_\varepsilon^2=\int_{D'}(\varphi_Y^2+\varepsilon^2\varphi_x^2+\varphi^2)dx\,dY$.

*Step 1 (forms at the approximate flow).* Let $F_{app}(\psi_{app})=\langle\Delta\psi_{app}\rangle$. By Proposition 4, $\varepsilon^2F_{app}'(\psi_{app})=F_0'(\psi_0)+O(\varepsilon^2)$ uniformly. In $(x,Y)$ coordinates
$$B_{app}(\varphi)=\int_M|\nabla\varphi|^2+F'_{app}(\psi_{app})\varphi^2=\frac1\varepsilon\int_{D'}\varphi_Y^2+\varepsilon^2\varphi_x^2+\varepsilon^2F_{app}'(\psi_{app})\varphi^2 .$$
So $\varepsilon B_{app}(\varphi)=\mathcal B_\alpha(\varphi)+\varepsilon^2\int\varphi_x^2+O(\varepsilon^2)\int\varphi^2$. By Lemma 7, for small $\varepsilon$ we have $\varepsilon B_{app}(\varphi)\ge c\|\varphi\|_\varepsilon^2$ for all $\varphi\in H^1_0$ if $\alpha=\frac12-\delta$. If $\alpha=\frac12+\delta$ the function $\varphi=a(x)(1-\rho)$ of Lemma 7 has $\varepsilon B_{app}(\varphi)\le-c<0$.

Now let $\varphi$ be even-even with zero mean on the orbits of $\psi_{app}$. Let $X_{app}$ and $X_0$ be the charts of Lemma 8 in the $(x,Y)$ plane for $\psi_{app}$ and $\psi_0$, and $\Theta=X_{app}\circ X_0^{-1}$. It preserves $dx\,dY$, maps level sets to level sets, respects parity, and $\Theta-\mathrm{id}=O(\varepsilon^2)$ in $C^1$, because $\psi_{app}$ and so $X_{app}$ are smooth in $\varepsilon^2$. So $\tilde\varphi=\varphi\circ\Theta$ has zero mean on the circles $\rho=$ const. The chain rule gives $\tilde\varphi_Y=\varphi_Y\circ\Theta+O(\varepsilon^2)(|\varphi_x|+|\varphi_Y|)$, and $\varepsilon^2|\varphi_x|=\varepsilon\cdot\varepsilon|\varphi_x|$. Hence $\varepsilon B_{app}(\varphi)=\mathcal B_\alpha(\tilde\varphi)+\varepsilon^2\int\tilde\varphi_x^2+O(\varepsilon)\|\tilde\varphi\|^2_\varepsilon$. By Lemma 6, $\varepsilon B_{app}(\varphi)\ge c\|\varphi\|_\varepsilon^2$ for small $\varepsilon$ and all $\alpha\in A$. Since $\|\cdot\|_\varepsilon$ and $\|\cdot\|_{H^1(M)}$ are polynomially equivalent, Corollary 12 applies with $b_0^{-1}$ polynomially bounded.

*Step 2 (solution).* Work in the closed subspace of even-even $(c,\xi)$. By Proposition 4(c), with the factor $\varepsilon^{-2}$ from $\Delta=\varepsilon^{-2}(\partial_Y^2+\varepsilon^2\partial_x^2)$, $r_b=\Delta\psi_{
[... 8212 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:08:49

````
command:
cd /WORK; P=/TOOLS/python3
cat > runs/g/edit2.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r(r"where the $\pi_n$ are the residues of $e^{\mu t}\mathcal P(\mu)^{-1}\hat g(\mu)$ at the integers $n$.",r"where $\pi_n$ is minus the residue of $e^{\mu t}\mathcal P(\mu)^{-1}\hat g(\mu)$ at the integer $n$.")
r(r"The left one is $2\pi i\,\chi\varphi$. The right one is $2\pi i\,\varphi_{\kappa'}$ with",r"The left one (upward) is $2\pi i\,\chi\varphi$. The right one (upward) is $2\pi i\,\varphi_{\kappa'}$ with")
r(r"by the bound of $\mathcal P(\mu)^{-1}$ on that line. This is (6.9).",r"by the bound of $\mathcal P(\mu)^{-1}$ on that line. Right minus left is $2\pi i$ times the sum of the residues. This is (6.9).")
r(r"$\chi\varphi$ minus the residue terms (cut off near the centre) again satisfies an equation of type (6.4) near the centre.",r"$\varphi_{\kappa'}=\chi\varphi-\sum\pi_n$ again satisfies an equation of type (6.4) near the centre, with the same $g$, because $P\pi_n$ depends on $R$ only (Lemma 10(ii)).")
r(r"By Seeley's extension operator, which is linear, continuous and keeps smoothness in parameters, we extend $W$ to slightly negative $v$.",r"By Seeley's extension operator, which is linear, continuous and keeps smoothness in parameters, we extend $W$ slightly beyond both ends $v=0$ and $v=\max\psi$.")
r(r"The parameter $\varepsilon$ enters the estimates below in two ways only.",r"Apart from the size of the error in Proposition 4(c), the parameter $\varepsilon$ enters the estimates of Sections 5 to 7 in three ways only.")
r(r"The second is through the metric $dx^2+\varepsilon^2dY^2$. Its coefficients are bounded, its lowest eigenvalue is $\varepsilon^2$ and its determinant is $\varepsilon^2$. So a negative power",r"The second is the factor $\varepsilon^{-2}$ in $\Delta=\varepsilon^{-2}(\partial_Y^2+\varepsilon^2\partial_x^2)$, which also enters the potential $V=F_{app}'(\psi_{app})$ and always has the exponent $2$. The third is through the metric $dx^2+\varepsilon^2dY^2$. Its coefficients are bounded, its lowest eigenvalue is $\varepsilon^2$ and its determinant is $\varepsilon^2$. So a further negative power")
r(r"The number of such divisions in each argument is fixed by the argument (by the number of derivatives, at most four, and the number of steps) and not by $J$.",r"The number of such divisions, and the number of factors $V$, is fixed by the argument (by the number of derivatives, which is bounded there, and the number of steps) and not by $J$. The coercivity constants of Lemmas 6 and 7 do not depend on $J$ or $\varepsilon$. Only the threshold for $\varepsilon$ depends on $J$.")
open(p,'w').write(s)
EOF
python3 -I runs/g/edit2.py out/proof.md; grep -c ';' out/proof.md
(for a in "0.05 60 0.515 0.527" "0.15 46 0.56 0.572" "0.2 46 0.585 0.595" "0.3 46 0.633 0.643" "0.5 46 0.73 0.74"; do set -- $a; OMP_NUM_THREADS=3 $P -I out/src/kernel_prediction.py $PWD/out/src $1 $2 $3 $4 > runs/g/kk_$1.log 2>&1 & done; wait)
grep -h crossing runs/g/kk_*.log | cut -c1-32; sed -n 40,53p out/verify.py; cat runs/g/r1.log; ls -la runs/g/*.json out/flows.json; tail -n 5 out/log.md | cut -c1-200; cat out/summary.json | head -c 3500; tail -n 12 out/sources.md | cut -c1-330; date -u

description:
Fix proof wording, compute finer crossings, show files still to update

timeout:
300000
````

### TOOL RESULT  2026-12-26T09:11:13

````
0
0.05 60 crossing al 0.5212101 [5
0.15 46 crossing al 0.5662935 [7
0.2 46 crossing al 0.5898586 [-5
0.3 46 crossing al 0.6381433 [-2
0.5 46 crossing al 0.7343732 [-1
def jets(N,v,eps,s,th):
    """x and y=eps*Y with all derivatives up to order two in (r,theta)"""
    mx,my=modes(N); K=('v','r','t','rr','rt','tt'); X={k:0. for k in K}; Y={k:0. for k in K}
    for md,co,Z,odd,f in ((mx,v[:len(mx)],X,0,1.),(my,v[len(mx):-2],Y,1,eps)):
        for (n,m),c in zip(md,co):
            a,b,d=rad(n,m,s); C,Sn=np.cos(m*th),np.sin(m*th); T=(Sn,m*C,-m*m*Sn) if odd else (C,-m*Sn,-m*m*C); c=c*f
            Z['v']=Z['v']+c*a*T[0]; Z['r']=Z['r']+c*b*T[0]; Z['t']=Z['t']+c*a*T[1]; Z['rr']=Z['rr']+c*d*T[0]; Z['rt']=Z['rt']+c*b*T[1]; Z['tt']=Z['tt']+c*a*T[2]
    return X,Y
def laplace_psi(X,Y,s):
    """Laplacian of psi=(1-r^2)/2 carried by the map, from the chain rule in physical coordinates"""
    d=X['r']*Y['t']-X['t']*Y['r']; dr=X['rr']*Y['t']+X['r']*Y['rt']-X['rt']*Y['r']-X['t']*Y['rr']; dt=X['rt']*Y['t']+X['r']*Y['tt']-X['tt']*Y['r']-X['t']*Y['rt']
    P=-s*Y['t']/d; Q=s*X['t']/d
    Pr=-(Y['t']+s*Y['rt'])/d-P*dr/d; Pt=-s*Y['tt']/d-P*dt/d; Qr=(X['t']+s*X['rt'])/d-Q*dr/d; Qt=s*X['tt']/d-Q*dt/d
    return (Pr*Y['t']-Pt*Y['r']-Qr*X['t']+Qt*X['r'])/d, d/s
eps 0.1 s 0.03 N 52 al 0.54379307 res 7.8e-06 max 6.4e-05
eps 0.1 s 0.03 N 64 al 0.54368287 res 3.0e-06 max 3.2e-05
eps 0.1 s 0.03 N 80 al 0.54380390 res 5.8e-07 max 1.0e-05
-rw-rw-r-- 1 user user 175879 Dec 26 08:51 out/flows.json
-rw-rw-r-- 1 user user  61681 Dec 26 09:04 runs/g/n40_0.1.json
-rw-rw-r-- 1 user user  34183 Dec 26 09:07 runs/g/r1_52.json
-rw-rw-r-- 1 user user  51286 Dec 26 09:07 runs/g/r1_64.json
-rw-rw-r-- 1 user user  79305 Dec 26 09:09 runs/g/r1_80.json
- 2026-12-26 08:47 UTC: line-by-line check of the proof. Tightened four places (range of the area function, parameter dependence of the chart, a difference quotient, window estimate).
- 2026-12-26 08:48 UTC: first run of the checker. Claims 1 and 4 failed, because the stored flows were not resolved well enough for the set tolerance. The error sits on the wall circle.
- 2026-12-26 08:49 UTC: public issue search repeated: still none. Two more web searches: nothing on this question.
- 2026-12-26 08:50 UTC: stored flows replaced by better resolved ones with a smaller offset (0.05 instead of 0.10, degree 80, symmetric flows degree 44). The offset threshold in the checker was lowere
- 2026-12-26 08:52 UTC: stored off-centre flow replaced by the degree 96 solution (solver residual 9.2e-9), checker tolerance for the flows tightened from 2e-3 to 5e-4. All claims pass. Final public i
{
 [setup field],
 "claim": "negative result",
 "title": "One vessel can hold three non-proportional isochronal steady Euler flows (uniqueness fails)",
 "open_part": "The whole question: whether two isochronal steady Euler flows with non-proportional velocities can exist in the same smooth bounded simply connected vessel. The answer is yes, so Open Question 4 of arXiv:2203.17221 has the answer no.",
 "builds_on": "None",
 "result": "Let $M$ be the vessel $|y|<\\varepsilon(\\sqrt{1-x^2}-(2\\alpha/3)(1-x^2)^{3/2})$, $|x|<1$, whose wall is a real analytic simple closed curve. For every small $\\delta>0$ and every small enough $\\varepsilon>0$ (depending on $\\delta$) there is $\\alpha$ in $(1/2-\\delta,1/2+\\delta)$ such that $M$ carries three isochronal steady Euler flows, smooth up to the wall, no two of which are constant multiples of one another. One flow is symmetric under $x\\to-x$. The other two are off-centre and are mirror images of each other. At $\\alpha=1/2$ the vessel changes from one hump to two humps, the lowest odd eigenvalue of the linearised operator changes sign, and off-centre flows branch off the symmetric one. The proof is by hand and uses no numerical evidence. The threshold for $\\varepsilon$ is not explicit. This answers Open Question 4 of Drivas and Elgindi (at most one isochronal flow for each s
[... 3978 more characters cut ...]
````

## ASSISTANT  2026-12-26T09:11:24

Crossings are confirmed at higher degree. While the last ε = 0.1 refinement runs, I'll compute the symmetric flows at ε = 0.1 for the eigenvalue check and rework the checker.

### TOOL CALL Bash  2026-12-26T09:11:42

````
command:
cd /WORK; P=/TOOLS/python3
(OMP_NUM_THREADS=6 timeout 100 $P -I out/src/symflows.py $PWD/out/src runs/g/sym01.json 0.1 44 0.52,0.57 > runs/g/sym01.log 2>&1 &)
cat > runs/g/edit3.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r('''The theorem is proved by hand in proof.md. This program''','''The theorem is proved by hand in proof.md. No program run proves it, and a PASS below is not a machine proof of it. This program''')
r('''def odd_eigs(''','''def lagrange(N,v,eps):
    """Euler equation along particles: (X_rt.X_t-X_tt.X_r)/r = vorticity times a constant must not depend on the angle. No division by the Jacobian."""
    s=np.linspace(.05,1,24); th=(np.arange(97)+.37)*2*np.pi/97; Rg,T=np.meshgrid(s,th,indexing='ij'); X,Y=jets(N,v,eps,Rg,T)
    W=sum(Z['rt']*Z['t']-Z['tt']*Z['r'] for Z in (X,Y))/Rg; return np.max(np.ptp(W,axis=1)/abs(W.mean(1)))
def odd_eigs(''')
r('''    cf=np.polynomial.polynomial.polyfit(s*s,L.mean(1),N//2-1); V=-2*np.polynomial.polynomial.polyval(Rg**2,np.polynomial.polynomial.polyder(cf))
''','''    V=-2*np.polynomial.Chebyshev.fit(s*s,L.mean(1),N//2-1,domain=[0,1]).deriv()(Rg**2)
''')
i=s.index("    print('CLAIM 1 (Theorem"); k=s.index("    th=S.symbols('theta'",i)
s=s[:i]+'''    print('CLAIM 1: illustration of the Theorem by stored flows. The theorem itself is proved by hand in proof.md and is not tested by a program.')
'''+s[k:]
i=s.index("    o=D['off'];"); k=s.index("def claim2(D)",i)
s=s[:i]+'''    for o in D['off']:
        v=np.array(o['v']); e=o['eps']; A=v[-1]; vort,jc,wall,dm=quality(o['N'],v,e,A); la=lagrange(o['N'],v,e)
        print('   eps=%g, al=%.7f, off-centre flow: Lagrangian Euler residual %.1e, Jacobian spread %.1e, wall error %.1e, vorticity spread by the chain rule %.1e'%(e,A,la,jc,wall,vort))
        check(1,'NUMERICAL eps=%g: off-centre flow, Lagrangian residual, Jacobian and wall to 1e-5, vorticity to 1e-3'%e,max(la,jc,wall)<1e-5 and vort<1e-3 and dm>0 and A>.5)
        X,Y=jets(o['N'],v,e,np.array([0.]),np.array([0.])); check(1,'NUMERICAL its stagnation point is at x=%.4f, the mirror image has it at x=%.4f'%(X['v'][0],-X['v'][0]),abs(X['v'][0])>.02)
        s=[k for k in D['sym'] if abs(k['al']-A)<1e-6 and k['eps']==e][0]; u=np.array(s['v']); vv,jj,ww,dd=quality(s['N'],u,e,A); lu=lagrange(s['N'],u,e)
        X,Y=jets(s['N'],u,e,np.array([0.]),np.array([0.]))
        check(1,'NUMERICAL symmetric flow in the same vessel, Lagrangian residual %.1e, other errors at most %.1e, stagnation point at the centre'%(lu,max(vv,jj,ww)),lu<1e-5 and max(vv,jj,ww)<1e-3 and dd>0 and abs(X['v'][0])<1e-10)
        bad=v.copy(); bad[1]*=1.05; check(1,'control: a flow with one coefficient changed by 5 percent is rejected',max(quality(o['N'],bad,e,A)[1:3])>2e-3 and lagrange(o['N'],bad,e)>1e-4)
        check(1,'control: a wall with sin^3 coefficient al/2 is rejected',quality(o['N'],v,e,A,c=A/2)[2]>2e-3)

'''+s[k:]
r("k=[k for k in D['sym'] if k['eps']==ep][0]","k=[k for k in D['sym'] if k['eps']==ep and k['al']==.55][0]")
i=s.index("    out=[]\n    for k in sorted([k for k in D['sym'] if k['eps']==.5]"); k=s.index("def claim5(D)",i)
s=s[:i]+'''    for ep,als in ((.1,(.52,.57)),(.5,(.70,.77))):
        out=[]
        for a in als:
            k=[k for k in D['sym'] if k['eps']==ep and k['al']==a][0]; v=np.array(k['v']); Q=max(quality(k['N'],v,ep,a)[:3]); w=odd_eigs(k['N'],v,ep,30); out.append((w[0],w[1],Q))
            print('   eps=%g al=%.4f: odd eigenvalues %.3f, %.3f (flow errors %.0e)'%(ep,a,w[0],w[1],Q))
        check(4,'NUMERICAL sign change at eps=%g, second eigenvalue positive'%ep,out[0][0]>.5 and out[1][0]<-.5 and min(o[1] for o in out)>5 and max(o[2] for o in out)<1e-3)

'''+s[k:]
r('''(the general statements are proved in proof.md, the lines below report the checks above)''','''(PASS means that the checks above passed. The general statements, the Theorem included, are proved by hand in proof.md)''')
r('''print('CLAIM %d: %s'%(n,'PASS' if all(RES[n]) else 'FAIL'))''','''print('CLAIM %d: %s (%s)'%(n,'PASS' if all(RES[n]) else 'FAIL',WHAT[n]))''')
r('''    print('\\nSummary''','''    WHAT={1:'illustration of the Theorem, not a machine proof',2:'identities of Lemmas 2 and 3',3:'identities of Lemmas 5 and 6',4:'identities of Lemma 7, eigenvalue illustration',5:'identities of Lemma 10'}
    print('\\nSummary''')
open(p,'w').write(s)
EOF
cp out/verify.py runs/g/verify_before_review.py; python3 -I runs/g/edit3.py out/verify.py && python3 -m py_compile out/verify.py; rm -rf out/__pycache__
cat > runs/g/mc.py <<'EOF'
"""Collect the stored flows in one file. Usage: make_certificate.py OUT OFF1.json,OFF2.json SYM1.json SYM2.json ..  Numbers are kept to 13 digits."""
import sys, json
f=lambda v:[float('%.13g'%x) for x in v]
D={'off':[],'sym':[]}
for p in sys.argv[2].split(','): o=json.load(open(p)); D['off'].append({'eps':o['eps'],'N':o['N'],'s':o['s'],'v':f(o['off'])})
for p in sys.argv[3:]:
    for q in json.load(open(p)): q['v']=f(q['v']); D['sym'].append(q)
json.dump(D,open(sys.argv[1],'w'))
EOF
grep -n "def claim3" -A2 out/verify.py | cut -c1-200; find runs out -name '*96*'; ls runs | head -40; tail -n 1 runs/g/r1.log; cat runs/g/sym01.log

description:
Rework the checker and start symmetric flow runs
````

### TOOL RESULT  2026-12-26T09:11:42

````
119:def claim3(D):
120-    print('CLAIM 3 (Lemmas 5 and 6): the leading form is coercive on even-even functions with zero circle means, also for al slightly above 1/2.')
121-    ok=True; bad=False; X=S.Symbol('X',positive=True)
runs/f/r5a_96.json
runs/f/r5a96.log
branch_14_0.15.log
branch_20_0.15.log
branch_20_0.2.log
branch_20_0.3.log
d16.log
d22.log
dd_16.log
dd_24.log
dd_32.log
diag.py
diag2.py
diag3.py
dz_16.log
dz_24.log
dz_32.log
eig2_24_0.2_1.log
eig2_24_0.2_2.log
eig2_30_0.2_1.log
eig2_30_0.2_2.log
eig2_30_0.3_1.log
eig2_30_0.3_2.log
eig_20_0.15.log
eig_20_0.2.log
eig_20_0.3.log
eig_28_0.15.log
eig_28_0.2.log
eig_28_0.3.log
f
fam.py
g
lem.py
pitchB_28_0.15.log
pitchB_28_0.2.log
pitchB_34_0.15.log
pitchB_34_0.2.log
pitchB_40_0.15.log
pitchB_40_0.2.log
pitch_16_0.2.log
pitch_16_0.2_0.02.npy
pitch_16_0.2_0.05.npy
eps 0.1 s 0.03 N 80 al 0.54380390 res 5.8e-07 max 1.0e-05
````

## ASSISTANT  2026-12-26T09:11:46

Next I'll write the text updates while the last refinement finishes.

### TOOL CALL Bash  2026-12-26T09:11:49

````
command:
cd /WORK; P=/TOOLS/python3
cp runs/g/mc.py out/src/make_certificate.py
{ echo "Crossing of the lowest odd eigenvalue of the linearised operator (numerical, src/kernel_prediction.py, brentq in alpha)"; echo "eps  N  alpha*  (alpha*-1/2)/eps"; cat runs/g/k_0.*.log runs/g/k46_*.log runs/g/kk_*.log | grep crossing | sort -k1,1g -k2,2g | awk '{printf "%s  %s  %s  %.4f\n",$1,$2,$5,($5-0.5)/$1}'; echo "formal prediction for eps -> 0: 1.5*sqrt(8/105) = 0.4140"; } > out/runs/crossings.log; cat out/runs/crossings.log
sed -n '/^def /p' out/src/flows.py | cut -c1-120; cat runs/g/sym01.log; tail -n 1 runs/g/r1.log; ls runs/g/*96* 2>/dev/null; date -u

description:
Write the crossing table and check run progress
````

### TOOL RESULT  2026-12-26T09:11:49

````
Crossing of the lowest odd eigenvalue of the linearised operator (numerical, src/kernel_prediction.py, brentq in alpha)
eps  N  alpha*  (alpha*-1/2)/eps
0.05  32  0.5213033  0.4261
0.05  46  0.5212103  0.4242
0.05  60  0.5212101  0.4242
0.1  32  0.5433582  0.4336
0.1  46  0.5433556  0.4336
0.15  32  0.5662939  0.4420
0.15  46  0.5662935  0.4420
0.2  32  0.5898587  0.4493
0.2  46  0.5898586  0.4493
0.3  32  0.6381434  0.4605
0.3  46  0.6381433  0.4605
0.5  32  0.7343738  0.4687
0.5  46  0.7343732  0.4687
formal prediction for eps -> 0: 1.5*sqrt(8/105) = 0.4140
def rad(n,m,r):
def wall(x,al):
def solve(B,v,eps,s=None,al=None,it=40,verbose=False):
def start(B,al):
def pad(B0,v,B1):
eps 0.1 s 0.03 N 80 al 0.54380390 res 5.8e-07 max 1.0e-05
Sat Dec 26 09:11:49 UTC 2026
````

### TOOL CALL Bash  2026-12-26T09:11:54

````
command:
cd /WORK
python3 -I - out/proof.md <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read(); a="@@RATIOS@@"; assert s.count(a)==1
s=s.replace(a,r"0.424, 0.434, 0.442, 0.449, 0.460, 0.469 at $\varepsilon=0.05, 0.1, 0.15, 0.2, 0.3, 0.5$ (computed values, `runs/crossings.log`)"); open(p,'w').write(s)
EOF
sed -n '338,345p' out/proof.md; for i in $(seq 1 10); do ls runs/g/r1_96.json 2>/dev/null && grep -q "0.57" runs/g/sym01.log && break; sleep 5; done; cat runs/g/r1.log runs/g/sym01.log

description:
Fill in the ratios and wait briefly for the last flow
````

### TOOL RESULT  2026-12-26T09:12:45

````
1. **Consistency with known results.** On the disk the isochronal flow is unique (Lemma 3.20 of arXiv:2203.17221). The vessels here are long and thin and have aspect ratio of order $\varepsilon$, so there is no conflict. Existence near an ellipse follows there from structural stability of flows that satisfy a positivity condition. At the crossing $\lambda(\alpha)=0$ the operator $-\Delta+F'(\psi)$ has a kernel, so that condition fails.
2. **Mechanism.** At $\varepsilon=0$ the wall value of $\bar e$ in (4.2) is $1-2\alpha(1-x^2)$. It is a positive multiple of the slope of the half-height of the vessel as a function of $1-x^2$. When the middle of the vessel stops being its thickest part ($\alpha>1/2$), the centre of the eddy prefers to move to one side.
3. **Size of $\alpha-1/2$ (formal, not used in the proof).** Near $x=0$ and $\alpha=1/2$ insert $\varphi=a(x)(1-p^2)$ in the form of Section 7. By Lemma 7 its potential part is about $8\int(x^2-(2\alpha-1))a^2dx$, because $2\int_{-1}^1\nu^2(1-p^2)dp=8\int_{-1}^1\frac{1-p^2}{(1+p^2)^2}dp=8$ at $x=0$. The gradient part is $\varepsilon^2\cdot\frac{64}{105}\int a'^2dx$, because $\int_{-1}^1(1-p^2)^2\frac{1+p^2}2dp=\frac{64}{105}$. This is a harmonic oscillator with length of order $\sqrt\varepsilon$. Its lowest odd state has zero energy when $2\alpha-1=3\varepsilon\sqrt{8/105}$. So one expects the crossing at $\alpha-\frac12\approx\frac32\sqrt{8/105}\,\varepsilon\approx0.414\,\varepsilon$. The numerical crossings agree with this. The ratio $(\alpha-\frac12)/\varepsilon$ is 0.424, 0.434, 0.442, 0.449, 0.460, 0.469 at $\varepsilon=0.05, 0.1, 0.15, 0.2, 0.3, 0.5$ (computed values, `runs/crossings.log`).
4. **What is not shown.** $\varepsilon(\delta)$ is not explicit, so the theorem names a family of vessels but no single numerical vessel. The direction of the branch and the stability of the flows are not studied.
eps 0.1 s 0.03 N 52 al 0.54379307 res 7.8e-06 max 6.4e-05
eps 0.1 s 0.03 N 64 al 0.54368287 res 3.0e-06 max 3.2e-05
eps 0.1 s 0.03 N 80 al 0.54380390 res 5.8e-07 max 1.0e-05
0.1 0.52 res 1.0e-09 max 1.5e-08
0.1 0.57 res 2.0e-11 max 2.5e-10
````

## ASSISTANT  2026-12-26T09:12:48

The N=96 solve is still going, so I'll test the reworked checker with the N=80 flow in the meantime.

### TOOL CALL Bash  2026-12-26T09:12:53

````
command:
cd /WORK; P=/TOOLS/python3
mkdir -p runs/g/t; A=$(python3 -I -c "import json,sys;print('%.13g'%json.load(open(sys.argv[1]))['off'][-1])" runs/g/r1_80.json); echo $A
OMP_NUM_THREADS=8 $P -I out/src/symflows.py $PWD/out/src runs/g/symA80.json 0.1 44 $A
python3 -I - out/flows.json runs/g/old_sym.json runs/g/old_off.json <<'EOF'
import json,sys
D=json.load(open(sys.argv[1])); json.dump(D['sym'],open(sys.argv[2],'w')); print(type(D['off']),[(k['eps'],k['al'],k['N']) for k in D['sym']])
o=dict(D['off']); o['off']=o.pop('v'); json.dump(o,open(sys.argv[3],'w'))
EOF
python3 -I out/src/make_certificate.py runs/g/t/flows.json runs/g/r1_80.json,runs/g/old_off.json runs/g/old_sym.json runs/g/sym01.json runs/g/symA80.json
cp out/verify.py runs/g/t/; cd runs/g/t; ( time OMP_NUM_THREADS=1 timeout 100 python3 -I verify.py ) > o.txt 2>&1; grep -v "EXACT" o.txt | cut -c1-260; cat ../r1.log | tail -n 1

description:
Trial run of the reworked checker with provisional flows

timeout:
170000
````

### TOOL RESULT  2026-12-26T09:13:30

````
0.5438039041237
0.1 0.5438039041237 res 5.0e-12 max 6.0e-11
<class 'dict'> [(0.5, 0.7, 44), (0.5, 0.7356760205372458, 44), (0.5, 0.77, 44), (0.1, 0.55, 26), (0.05, 0.55, 26)]
CLAIM 1: illustration of the Theorem by stored flows. The theorem itself is proved by hand in proof.md and is not tested by a program.
   eps=0.1, al=0.5438039, off-centre flow: Lagrangian Euler residual 2.7e-06, Jacobian spread 7.9e-06, wall error 2.2e-06, vorticity spread by the chain rule 1.7e-03
   [FAILED] NUMERICAL eps=0.1: off-centre flow, Lagrangian residual, Jacobian and wall to 1e-5, vorticity to 1e-3
   [ok] NUMERICAL its stagnation point is at x=0.0300, the mirror image has it at x=-0.0300
   [ok] NUMERICAL symmetric flow in the same vessel, Lagrangian residual 2.0e-12, other errors at most 1.9e-08, stagnation point at the centre
   [ok] control: a flow with one coefficient changed by 5 percent is rejected
   [ok] control: a wall with sin^3 coefficient al/2 is rejected
   eps=0.5, al=0.7356761, off-centre flow: Lagrangian Euler residual 2.6e-08, Jacobian spread 2.4e-07, wall error 8.0e-11, vorticity spread by the chain rule 1.9e-04
   [ok] NUMERICAL eps=0.5: off-centre flow, Lagrangian residual, Jacobian and wall to 1e-5, vorticity to 1e-3
   [ok] NUMERICAL its stagnation point is at x=0.0500, the mirror image has it at x=-0.0500
   [ok] NUMERICAL symmetric flow in the same vessel, Lagrangian residual 1.2e-08, other errors at most 3.0e-05, stagnation point at the centre
   [ok] control: a flow with one coefficient changed by 5 percent is rejected
   [ok] control: a wall with sin^3 coefficient al/2 is rejected
CLAIM 2 (Lemmas 2 and 3): the limit flow is isochronal, and every order in eps^2 is solvable by smooth functions.
   [ok] control: 1-al+al x^2+al p^2 is not in the kernel
   distance of the exact flow from the limit flow at eps=0.1, 0.05: 6.761e-04, 1.702e-04, ratio 3.97
   [ok] NUMERICAL the correction is of order eps^2 (ratio near 4)
CLAIM 3 (Lemmas 5 and 6): the leading form is coercive on even-even functions with zero circle means, also for al slightly above 1/2.
   [ok] control: it fails for rho, which has nonzero mean
   lowest even ratio at al=0.4,0.5,0.55,0.6: 0.9865, 0.9920, 0.9939, 0.9955
   [ok] NUMERICAL even class stays coercive (Galerkin values, not a proof)
   with circle means allowed, al=0.6: -0.6000
   [ok] control: without the zero-mean condition coercivity fails at al=0.6
CLAIM 4 (Lemma 7): the lowest odd eigenvalue is positive below al=1/2 and negative above, so it crosses zero.
   [ok] control: the same with 1-al(1-x^2) fails
   eps=0.1 al=0.5200: odd eigenvalues 67.143, 205.769 (flow errors 5e-09)
   eps=0.1 al=0.5700: odd eigenvalues -98.414, 78.600 (flow errors 8e-08)
   [ok] NUMERICAL sign change at eps=0.1, second eigenvalue positive
   eps=0.5 al=0.7000: odd eigenvalues 9.715, 48.754 (flow errors 6e-06)
   eps=0.5 al=0.7700: odd eigenvalues -17.288, 35.337 (flow errors 2e-04)
   [ok] NUMERICAL sign change at eps=0.5, second eigenvalue positive
CLAIM 5 (Lemma 10): at the stagnation point the common-period constraint leaves only integer exponents.
   [ok] NUMERICAL (30 digits) mean of g_1 equals D/mu^2 at five complex exponents
   [ok] control: D/(mu^2+1) is rejected

Summary (PASS means that the checks above passed. The general statements, the Theorem included, are proved by hand in proof.md)
CLAIM 1: FAIL (illustration of the Theorem, not a machine proof)
CLAIM 2: PASS (identities of Lemmas 2 and 3)
CLAIM 3: PASS (identities of Lemmas 5 and 6)
CLAIM 4: PASS (identities of Lemma 7, eigenvalue illustration)
CLAIM 5: PASS (identities of Lemma 10)

real	0m30.339s
user	0m30.075s
sys	0m0.248s
eps 0.1 s 0.03 N 96 al 0.54381806 res 8.4e-08 max 1.8e-06
````

### TOOL CALL Bash  2026-12-26T09:13:39

````
command:
cd /WORK; P=/TOOLS/python3
A=$(python3 -I -c "import json,sys;print('%.13g'%json.load(open(sys.argv[1]))['off'][-1])" runs/g/r1_96.json)
OMP_NUM_THREADS=8 $P -I out/src/symflows.py $PWD/out/src runs/g/symA96.json 0.1 44 $A
python3 -I out/src/make_certificate.py out/flows.json runs/g/r1_96.json,runs/g/old_off.json runs/g/old_sym.json runs/g/sym01.json runs/g/symA96.json
sed -i 's/vorticity to 1e-3/vorticity to 5e-4/; s/vort<1e-3 and dm>0/vort<5e-4 and dm>0/; s/lu<1e-5 and max(vv,jj,ww)<1e-3/lu<1e-5 and max(vv,jj,ww)<5e-4/' out/verify.py
cat runs/g/r1.log runs/g/sym01.log > out/runs/offcentre_eps0.1_s0.03.log; echo "symmetric flow in the same vessel, degree 44, alpha=$A" >> out/runs/offcentre_eps0.1_s0.03.log
cd out; ( time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt 2> ../runs/g/err.txt; echo "exit $?" ) 2>&1 | grep "exit\|real"; wc -c ../runs/g/err.txt; grep -c "\[ok\]" check_output.txt; grep "FAILED\|^CLAIM .: P\|^CLAIM .: F\|off-centre flow:\|symmetric flow\|stagnation point is" check_output.txt | cut -c1-240; ls -la flows.json; du -sh .

description:
Build final flow certificate and run the checker

timeout:
170000
````

### TOOL RESULT  2026-12-26T09:14:22

````
0.1 0.5438180645317 res 5.0e-12 max 6.0e-11
real	0m36.128s
exit 0
0 ../runs/g/err.txt
37
   eps=0.1, al=0.5438181, off-centre flow: Lagrangian Euler residual 3.8e-07, Jacobian spread 1.2e-06, wall error 2.3e-07, vorticity spread by the chain rule 4.4e-04
   [ok] NUMERICAL its stagnation point is at x=0.0300, the mirror image has it at x=-0.0300
   [ok] NUMERICAL symmetric flow in the same vessel, Lagrangian residual 2.0e-12, other errors at most 1.9e-08, stagnation point at the centre
   eps=0.5, al=0.7356761, off-centre flow: Lagrangian Euler residual 2.6e-08, Jacobian spread 2.4e-07, wall error 8.0e-11, vorticity spread by the chain rule 1.9e-04
   [ok] NUMERICAL its stagnation point is at x=0.0500, the mirror image has it at x=-0.0500
   [ok] NUMERICAL symmetric flow in the same vessel, Lagrangian residual 1.2e-08, other errors at most 3.0e-05, stagnation point at the centre
CLAIM 1: PASS (illustration of the Theorem, not a machine proof)
CLAIM 2: PASS (identities of Lemmas 2 and 3)
CLAIM 3: PASS (identities of Lemmas 5 and 6)
CLAIM 4: PASS (identities of Lemma 7, eigenvalue illustration)
CLAIM 5: PASS (identities of Lemma 10)
-rw-rw-r-- 1 user user 336258 Dec 26 09:13 flows.json
532K	.
````

### TOOL CALL Bash  2026-12-26T09:14:45

````
command:
cd /WORK
sed -i "s/CLAIM 1: illustration of the Theorem by stored flows\. The/CLAIM 1 (illustration of the Theorem by stored flows): the/" out/verify.py; grep -n "CLAIM 1 (" out/verify.py | cut -c1-200
cat > runs/g/docs.py <<'EOF'
import sys,json
o=sys.argv[1]+'/'
s=open(o+'README.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r("**Answer.** Yes, two can exist, and even three. So the answer to Open Question 4 is no.","**Answer.** Yes. Two such flows can exist in one vessel, and even three. This is a full solution of the question. It is a counterexample to uniqueness, so \"at most one\" in Open Question 4 is false.")
r("1. The Theorem above. Proved in `proof.md` (Section 9 completes the proof).","1. The Theorem above. Proved by hand in `proof.md` (Section 9 completes the proof). The checker only illustrates it with stored flows. Its line `CLAIM 1: PASS` is not a machine proof of the Theorem.")
i=s.index("`python3 -I verify.py` runs in about"); k=s.index("Lines marked control are wrong",i)
s=s[:i]+'''`python3 -I verify.py` runs in about 40 seconds on one core. Its output is in `check_output.txt`. It needs an interpreter that has all four packages numpy, scipy, sympy and mpmath. The stored output was made with Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0 and mpmath 1.4.1.

- Lines marked EXACT are symbolic checks of the identities used in the proof.
- Lines marked NUMERICAL are illustrations. They test stored flows (`flows.json`) with an evaluation that is independent of the solver. Two vessels are stored, and each has a symmetric flow and an off-centre flow.

| ε | α | stagnation point of the off-centre flow | Lagrangian Euler residual | Jacobian spread | wall error |
|---|---|---|---|---|---|
| 0.1 | 0.543818 | x = 0.03 | below 4e-7 | below 2e-6 | below 3e-7 |
| 0.5 | 0.735676 | x = 0.05 | below 3e-8 | below 3e-7 | below 1e-10 |

The checker also prints a vorticity spread by the chain rule (below 5e-4 at ε = 0.1 and below 2e-4 at ε = 0.5). This number is not the accuracy of the flow. It comes from differentiating the small defect of the Jacobian, which amplifies it, mostly at the wall. The Lagrangian residual tests the same Euler equation along particles without dividing by the Jacobian, and it is much smaller.

- '''+s[k:]
r("The numerics suggest that ε = 0.5 is already small enough, but this is not proved.","The values of δ and of the threshold for ε that the proof needs are not computed.")
i=s.index("## What is new and what stays open")
s=s[:i]+'''## How the stored flows relate to the Theorem

- The flow at ε = 0.5 has α = 0.7357. This lies outside the range |α - 1/2| ≤ 1/10 and α ≤ 3/5 used in the proof. It shows the same family and the same mechanism. It is not an instance of the Theorem.
- The flow at ε = 0.1 has α = 0.5438, inside that range. It is still only an illustration, because the threshold for ε is not computed.
- Numerical remark. The lowest odd eigenvalue crosses zero at these values α* (`runs/crossings.log`):

| ε | 0.05 | 0.1 | 0.15 | 0.2 | 0.3 | 0.5 |
|---|---|---|---|---|---|---|
| α* | 0.5212 | 0.5434 | 0.5663 | 0.5899 | 0.6381 | 0.7344 |
| (α* - 1/2)/ε | 0.424 | 0.434 | 0.442 | 0.449 | 0.460 | 0.469 |

So α* - 1/2 is close to linear in ε. A formal harmonic oscillator computation predicts the slope (3/2)√(8/105) ≈ 0.414 for ε → 0 (Section 10 of `proof.md`). Neither the table nor the slope is used in the proof.

'''+s[i:]
open(o+'README.md','w').write(s)
R=json.load(open(o+'summary.json')); R['claim']='full solution'
R['title']='Yes: one vessel can hold three non-proportional isochronal Euler flows (counterexample to uniqueness)'; assert len(R['title'])<=110,len(R['title'])
a=" The threshold for $\\varepsilon$ is not explicit. This answers Open Question 4 of Drivas and Elgindi (at most one isochronal flow for each simply connected domain?) in the negative."
assert a in R['result']
R['result']="Yes, two such flows can exist in one vessel. "+R['result'].replace(a," The threshold for $\\varepsilon$ is not explicit. This is a counterexample to uniqueness, so the \"at most one\" of Open Question 4 of Drivas and Elgindi is false.")
R['open_part']="The whole question: whether two isochronal steady Euler flows with non-proportional velocities can exist in the same smooth bounded simply connected vessel. The answer is yes. In the wording of Open Question 4 of arXiv:2203.17221 (is there at most one?) this is a counterexample."
R['checker_note']="verify.py checks the closed identities of the proof symbolically and tests stored numerical flows (eps = 0.1 with alpha = 0.543818, and eps = 0.5 with alpha = 0.735676, each with a symmetric and an off-centre flow) by an evaluation independent of the solver. The numerical flows are illustrations. The Theorem is proved by hand in proof.md, and the PASS of claim 1 is not a machine proof of it."
R['software']="Checker: one interpreter with all four packages, Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1. Solver runs: numpy 2.5.5, scipy 1.18.1"
n=[i for i,t in enumerate(R['sources']) if 'lecture slides' in t]; assert len(n)==1; R['sources'][n[0]]+=" (context only, the result does not depend on it)"
R['notes'].insert(3,"Numerical illustration: at eps = 0.1 the stored pair has alpha inside the range used in the proof, at eps = 0.5 it is outside that range and shows only the same mechanism. The odd eigenvalue crosses zero at alpha - 1/2 between 0.42 eps and 0.47 eps for eps from 0.05 to 0.5. None of this is used in the proof")
json.dump(R,open(o+'summary.json','w'),indent=1,ensure_ascii=False); import re
print(len(R['title']), len(re.findall(r'[.](?= |$)',R['result'])))
EOF
python3 -I runs/g/docs.py out
grep -n -i "slides\|DrivasLecture" out/sources.md | cut -c1-300; grep -n "Morse" out/proof.md out/sources.md | cut -c1-120
cd out; ( OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2> ../runs/g/err.txt; echo "exit $?"; wc -c < ../runs/g/err.txt; grep "^CLAIM" check_output.txt | cut -c1-120; grep -c "FAILED" check_output.txt ) &
python3 -I /TOOLS/list_issues.py PC-10039 | tail -n 5
wait; date -u

description:
Update README and summary.json, rerun the checker, search public issues

timeout:
120000
````

### TOOL CALL WebSearch  2026-12-26T09:14:46

````
query:
isochronal steady Euler flow simply connected domain non-uniqueness two isochronal flows same domain Drivas Elgindi open question

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T09:14:47

````
query:
multiple isochronal stationary solutions 2D Euler equation counterexample uniqueness modulo scaling github.io OR zenodo 2026

mode:
standard
````

### TOOL RESULT  2026-12-26T09:15:21

````
80:    print('CLAIM 1 (illustration of the Theorem by stored flows): the theorem itself is proved by hand in proof.md and is not tested by a program.')
101 9
8:- https://math.stonybrook.edu/~tdrivas/Courses/winterschool25/DrivasLecture2.pdf : T. D. Drivas, lecture slides, 2025. PDF page 23 states the uniqueness question as a conjecture of Drivas and Elgindi, and claims a unique isochronal flow for slight deformations of a disk.
out/sources.md:22:- Standard facts used without a source: Whitney's theorem on even functions, Seeley's extension operat
0 issue(s) name PC-10039
exit 0
0
CLAIM 1 (illustration of the Theorem by stored flows): the theorem itself is proved by hand in proof.md and is not teste
CLAIM 2 (Lemmas 2 and 3): the limit flow is isochronal, and every order in eps^2 is solvable by smooth functions.
CLAIM 3 (Lemmas 5 and 6): the leading form is coercive on even-even functions with zero circle means, also for al slight
CLAIM 4 (Lemma 7): the lowest odd eigenvalue is positive below al=1/2 and negative above, so it crosses zero.
CLAIM 5 (Lemma 10): at the stagnation point the common-period constraint leaves only integer exponents.
CLAIM 1: PASS (illustration of the Theorem, not a machine proof)
CLAIM 2: PASS (identities of Lemmas 2 and 3)
CLAIM 3: PASS (identities of Lemmas 5 and 6)
CLAIM 4: PASS (identities of Lemma 7, eigenvalue illustration)
CLAIM 5: PASS (identities of Lemma 10)
0
[1]+  Exit 1                  ( OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2> ../runs/g/err.txt; echo "exit $?"; wc -c < ../runs/g/err.txt; grep "^CLAIM" check_output.txt | cut -c1-120; grep -c "FAILED" check_output.txt )
Sat Dec 26 09:15:21 UTC 2026
````

### TOOL RESULT  2026-12-26T09:15:26

````
Web search results for query: "multiple isochronal stationary solutions 2D Euler equation counterexample uniqueness modulo scaling github.io OR zenodo 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2604.12962"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.12962v1"},{"title":"s00205 023 01842 3","url":"https://link.springer.com/content/pdf/10.1007/s00205-023-01842-3.pdf"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10339305"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.15152"},{"title":"Vortex structures with complex points singularities in the two-dimensional Euler equation. New exact solutions","url":"https://arxiv.org/pdf/1201.5271"},{"title":"Existence of non-trivial non-concentrated compactly supported stationary solutions of the 2D Euler equation with finite energy","url":"https://arxiv.org/pdf/2112.03821"},{"title":"Mathematics > Analysis of PDEs","url":"https://arxiv.org/abs/2309.07977"},{"title":"On stationary solutions of two-dimensional Euler Equation","url":"https://arxiv.org/pdf/1206.5312"},{"title":"Quasi-periodic solutions of the 2D Euler equation","url":"https://arxiv.org/pdf/1203.3565"}]

The search didn't turn up anything on isochronal stationary solutions, uniqueness modulo scaling, or a github.io or Zenodo source. The closest 2026 hits are:

- **Elgindi & Huang, arXiv:2604.12962 (April 2026)**, "On the flexibility of 2D Euler steady states." It argues that generic steady states with multiple critical points can be perturbed into smooth steady states that don't satisfy a single-valued relation between stream function and vorticity. It also notes that on general convex domains, steady states with multiple critical points don't satisfy the relevant stability condition, which is a point against multiple-critical-point counterexamples there.
- **Choi & Coiculescu, arXiv:2602.15152 (February 2026).** This paper constructs a self-similar, homogeneous steady state of the 2D incompressible Euler equations whose pseudo-velocity has more than one stagnation point. The authors say that homogeneous steady states with bounded vorticity otherwise have only a single stagnation point at the origin. This is the most relevant to "multiple stationary solutions" but is about stagnation points, not isochronal solutions.

Older background includes Turkington-style and Yanovsky et al.-style exact solutions with complex singularities (arXiv:1201.5271), and Coti Zelati, Elgindi & Widmayer on stationary structures near Kolmogorov and Poiseuille flows (Arch. Rational Mech. Anal. 2023).

For the specific query, I'd try searching "isochronal Euler steady states" or "Euler stationary solutions scaling symmetry" next, or check arXiv listings directly.


````

### TOOL RESULT  2026-12-26T09:15:27

````
Web search results for query: "isochronal steady Euler flow simply connected domain non-uniqueness two isochronal flows same domain Drivas Elgindi open question"

Links: [{"title":"Singularity formation in the incompressible Euler equation in finite and infinite time","url":"https://arxiv.org/pdf/2203.17221"},{"title":"Local uniqueness of vortices for 2D steady Euler flow in a bounded domain","url":"https://arxiv.org/pdf/2004.13512"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.12962v1"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2307.00197v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2004.13512v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2408.14662"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1811.01505"},{"title":"A Classification Theorem for Steady Euler Flows","url":"https://arxiv.org/html/2408.14662v2"},{"title":"On the rigidity of the 2D incompressible Euler equations","url":"https://arxiv.org/pdf/2307.00197"},{"title":"A Classification Theorem for Steady Euler Flows","url":"https://arxiv.org/pdf/2408.14662"}]

The search turned up the open question you're thinking of, though not a resolution of it.

- **The question:** In the survey on singularity formation in Euler flows (arXiv 2203.17221), for each simply connected domain M in R², is there at most one (modulo scaling) smooth isochronal flow? The snippet doesn't show the author list, so I can't confirm from it that Drivas and Elgindi wrote it.
- **Background:** The same paper notes that Yudovich conjectured that the elliptical family, of which solid body rotation is a member, are the unique isochronal Euler solutions having constant vorticity. It also says that its own preliminary computations suggest there exists another branch of steady states that are isochronal, having domains which terminate at one with non-smooth boundary. That hints the answer may be more complicated than uniqueness.
- **Related result:** The paper states that the only (up to scaling) circular isochronal flow is solid body rotation. It also notes that if a simply connected domain carries an isochronal flow, its streamfunction has one isolated critical point so that its level sets foliate the domain.
- **Gaps:** I found no paper that settles Open Question 4 or constructs two distinct isochronal flows on the same simply connected domain. A search on recent work by name or on "isochronal" plus "non-uniqueness" might turn up more.


````

### TOOL CALL Bash  2026-12-26T09:15:46

````
command:
cd /WORK
cat > runs/g/docs2.py <<'EOF'
import sys,json,re
o=sys.argv[1]+'/'; now=sys.argv[2]
R=json.load(open(o+'summary.json')); a="The proof is by hand and uses no numerical evidence. The threshold for $\\varepsilon$ is not explicit."; assert a in R['result']
R['result']=R['result'].replace(a,"The proof is by hand, uses no numerical evidence, and gives no explicit threshold for $\\varepsilon$.")
print(len(re.findall(r'[.](?= |$)',R['result'])), '\\,' in R['result'], '\\\\' in R['result']); json.dump(R,open(o+'summary.json','w'),indent=1,ensure_ascii=False)
s=open(o+'sources.md').read()
a="claims a unique isochronal flow for slight deformations of a disk."; assert s.count(a)==1
s=s.replace(a,a+" Context only. The result does not depend on this entry.")
assert s.count("the Morse lemma with parameters")==1; s=s.replace("the Morse lemma with parameters","Taylor's formula with integral remainder, Plancherel's theorem, Cauchy's theorem")
s=s.rstrip('\n')+"\n\nAdded on 2026-12-26 (revision after the report):\n\n- Two further web searches (two isochronal flows in one domain, and the same for personal pages and Zenodo records). Only result lists were read. Nothing on two isochronal flows in one vessel was found.\n"
open(o+'sources.md','w').write(s)
L=open(o+'log.md').read().rstrip('\n')+f'''
- 2026-12-26 09:03 UTC: revision after the report started. The report found no fatal problem and eight minor ones. Public issue search: none on this problem.
- 2026-12-26 09:04 to 09:11 UTC: crossings of the lowest odd eigenvalue computed for six values of eps (`runs/crossings.log`). Formal prediction of the slope added to Section 10 of the proof, marked as not used.
- 2026-12-26 09:06 to 09:11 UTC: compressed steps written out in the proof: area function near the maximum (Proposition 4), bounds and parameter dependence (Lemma 8), smoothness of N (Lemma 9), window regularity and contour shift (Proposition 11), and why the exponents K do not depend on J (Section 5). While rereading the new text, corrected three wordings in it: the sign of the residue terms, the factor eps^(-2) in the potential, and the extension of the area function at both ends.
- 2026-12-26 09:12 UTC: a trial of the new checker with the degree 80 off-centre flow at eps = 0.1 failed claim 1 (vorticity spread 1.7e-3 against the tolerance). The degree 96 flow passes with the old tolerance 5e-4.
- 2026-12-26 09:13 UTC: flows at eps = 0.1, alpha = 0.543818 stored next to those at eps = 0.5. Checker: claim 1 is now labelled an illustration, a Lagrangian test of the Euler equation is added, the eigenvalue sign change is also shown at eps = 0.1, and the polynomial fit no longer gives warnings.
- 2026-12-26 09:15 UTC: checker rerun: exit 0, all five claims pass, empty error stream. README and summary.json updated (claim type "full solution", relation of the stored flows to the Theorem, meaning of the vorticity spread, interpreter). Public issue search and two web searches repeated: nothing on this question.
- {now} UTC: final consistency checks of the folder.
'''
open(o+'log.md','w').write(L)
EOF
python3 -I runs/g/docs2.py out "$(date -u '+%Y-%m-%d %H:%M')"
printf '\n## Review stage finished\nAll eight points done. Files: runs/g (scripts edit*.py, docs*.py), out/flows.json now has a list under off.\n' >> notes.md
rm -rf out/__pycache__ out/src/__pycache__
python3 -I - out <<'EOF'
import sys,json,re,os
o=sys.argv[1]; R=json.load(open(o+'/summary.json')); print(R['setup field'],R['claim'],len(R['title']),R['result'])
for f in ('README.md','proof.md','sources.md','log.md','summary.json','check_output.txt'):
    s=open(o+'/'+f).read(); print(f,'semicolons',s.count(';'),'names',re.findall(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|/lvm|user|notes\.md|@@',s),'dollar odd',s.count('$')%2)
s=open(o+'/proof.md').read(); T=re.findall(r'\\tag\{([\d.]+)\}',s); print('dup tags',len(T)-len(set(T)),'dangling',sorted(set(re.findall(r'\((\d\.\d)\)',s))-set(T)))
EOF
grep -rln "/lvm\|user" out | head; grep -c "" out/check_output.txt; ls out out/runs out/src; pgrep -u $USER -fa "refine|symflows|kernel_pred" | head -3; date -u

description:
Finish sources, log and result, then run consistency checks

timeout:
60000
````

### TOOL RESULT  2026-12-26T09:15:46

````
8 False False
[setup value] full solution 101 Yes, two such flows can exist in one vessel. Let $M$ be the vessel $|y|<\varepsilon(\sqrt{1-x^2}-(2\alpha/3)(1-x^2)^{3/2})$, $|x|<1$, whose wall is a real analytic simple closed curve. For every small $\delta>0$ and every small enough $\varepsilon>0$ (depending on $\delta$) there is $\alpha$ in $(1/2-\delta,1/2+\delta)$ such that $M$ carries three isochronal steady Euler flows, smooth up to the wall, no two of which are constant multiples of one another. One flow is symmetric under $x\to-x$. The other two are off-centre and are mirror images of each other. At $\alpha=1/2$ the vessel changes from one hump to two humps, the lowest odd eigenvalue of the linearised operator changes sign, and off-centre flows branch off the symmetric one. The proof is by hand, uses no numerical evidence, and gives no explicit threshold for $\varepsilon$. This is a counterexample to uniqueness, so the "at most one" of Open Question 4 of Drivas and Elgindi is false.
README.md semicolons 0 names [] dollar odd 0
proof.md semicolons 0 names [] dollar odd 0
sources.md semicolons 0 names [] dollar odd 0
log.md semicolons 0 names [] dollar odd 0
summary.json semicolons 0 names [] dollar odd 0
check_output.txt semicolons 0 names [] dollar odd 0
dup tags 0 dangling []
58
out:
README.md
check_output.txt
flows.json
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
crossings.log
flows_N40.log
kernel_prediction_eps0.5.log
leading_form.log
offcentre_eps0.1_s0.03.log
offcentre_eps0.5_s0.05.log
offcentre_eps0.5_s0.10.log

out/src:
flows.py
kernel_prediction.py
leading_form.py
make_certificate.py
refine.py
symflows.py
Sat Dec 26 09:15:46 UTC 2026
````

## ASSISTANT  2026-12-26T09:15:47

Done.
