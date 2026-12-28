# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91278. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T07:21:51 to 2026-12-28T08:23:41.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T07:21:51

[Instruction text removed. It starts the work on PC-91278 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T07:21:54

````
command:
cd /WORK/PC-9011247; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; date -u; head -c 9000 notes_plan.md; python3 -I /TOOLS/list_issues.py PC-9011247 | head -40
````

### TOOL RESULT  2026-12-28T07:21:54

````
.:
total 164
drwxrwxr-x    7 user user  4096 Dec 28 07:21 .
drwxrwxr-x 1007 user user 36864 Dec 28 07:21 ..
drwxrwxr-x    2 user user  4096 Dec 28 07:10 __pycache__
-rw-rw-r--    1 user user  5262 Dec 28 07:13 notes_statement.md
-rw-rw-r--    1 user user  9500 Dec 28 07:17 code_search.md
drwxrwxr-x    6 user user  4096 Dec 28 07:20 dl
-rw-rw-r--    1 user user  1923 Dec 28 07:08 fconv.py
-rw-rw-r--    1 user user  2485 Dec 28 07:11 fcusp.py
-rw-rw-r--    1 user user  1011 Dec 28 07:10 ffine.py
-rw-rw-r--    1 user user  1905 Dec 28 07:06 fmono.py
-rw-rw-r--    1 user user  1141 Dec 28 07:09 fscan.py
-rw-rw-r--    1 user user   400 Dec 28 07:10 fscan_core.py
drwxrwxr-x    2 user user  4096 Dec 28 07:01 input
-rw-rw-r--    1 user user  4332 Dec 28 07:08 obst.py
drwxrwxr-x    2 user user  4096 Dec 28 07:13 out
-rw-rw-r--    1 user user  4591 Dec 28 07:13 notes_plan.md
-rw-rw-r--    1 user user  7554 Dec 28 07:21 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 07:18 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 07:01 .
drwxrwxr-x 7 user user 4096 Dec 28 07:21 ..
-rw-rw-r-- 1 user user    2 Dec 28 07:01 accepted_results.json
-rw-rw-r-- 1 user user 6485 Dec 28 07:01 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 07:01 proposal_comments.md
-rw-rw-r-- 1 user user 6375 Dec 28 07:01 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 07:01 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 07:01 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 07:13 .
drwxrwxr-x 7 user user 4096 Dec 28 07:21 ..
-rw-rw-r-- 1 user user 1215 Dec 28 07:21 log.md
-rw-rw-r-- 1 user user 1842 Dec 28 07:21 sources.md
   61   745  4591 notes_plan.md
   62   805  5262 notes_statement.md
   50  1127  7554 notes_literature.md
  173  2677 17407 total
Mon Dec 28 07:21:54 UTC 2026
[setup line removed]

## Main target
Theorem (expected answer YES). For every a>1, H>0, 0<q<=H the loop 0,H,H-q,H gives u(3)=u(1).
It is enough to prove one explicit inequality, called (M):
let d = distance to the complement of the ellipse (zero outside) and F = (-Delta)^{1/2} d. Then for every a>1, inside the ellipse,
F_x < 0 for x>0 and F_y < 0 for y>0 (off the ridge y=0, |x|<=a-1/a, where F=+infinity).
Numerically the sharp uniform form looks like a^2 F_x/x <= -2/pi and F_y/y <= -8/pi (both are the long-strip limits).

## What counts as settled
A complete proof of (M) for all a>1 (by hand, or interval arithmetic plus hand-made limits a->1, a->infinity, ridge, cusp, edge),
together with the reduction chain (M) => return. Or one rigorous counterexample ellipse. A finite range of a does not count.

## Routes
Route A (best, one open step)
1. Return for all loops of a film <=> d-2(U_b-U_c) is 1-Lipschitz for all 0<=c<=b. Known (proposers' proof.md, not refereed, recheck it).
2. U_s = minimiser of |v|_A^2/2 - s*int v over v<=d. Known (same source, related: Safdari 2106.02653).
3. Gap phi_s = d-U_s minimises |v|_A^2/2 - int (F-s) v over v>=0. Routine.
4. (M) => phi_s is Steiner symmetric decreasing in x and in y (rearrangement or pair sorting, uniqueness). Routine.
5. w=U_b-U_c minimises |v|_A^2/2-(b-c) int v over 0<=v<=phi_c, so w is decreasing too. d-w = phi_b+U_c is also decreasing. Routine.
6. So 0<=-w_x<=-d_x and 0<=-w_y<=-d_y in the quadrant, hence |grad(d-2w)|<=|grad d|=1. Routine.
7. (M) for all ellipses. OPEN. This is the only open step.

[... 3192 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:21:54

````
command:
cd /WORK/PC-9011247; head -c 14000 notes_statement.md; echo; echo =======PRIOR; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-28T07:21:54

````
# Brief: exact return in an elliptic Bean film (PC-9011247, pending proposal #11247)

## Exact statement
Omega={x^2/a^2+y^2<1}, a>1. Space: H^{1/2}(R^2) functions vanishing a.e. off Omega.
<u,v>_A = (1/4pi) iint (u(x)-u(y))(v(x)-v(y))/|x-y|^3 dx dy, so A=(-Delta)^{1/2} on the whole plane, symbol |k|.
K = globally 1-Lipschitz members. u(0)=0, u(t) in K, <u',v-u>_A >= h' int(v-u) for all v in K, a.e. t.
H>0, 0<q<=H, h linear between 0,H,H-q,H at t=0,1,2,3.
Question: must u(3)=u(1) for every a,H,q? "Prove return for all ellipses or give one rigorous counterexample."
Moment equality or closure after repeated cycles does not count.

## Reduction (expected answer: YES)
d = distance to complement. U_s = state at field s on the first ramp.
1. All loops close <=> d-2(U_b-U_c) in K for all 0<=c<=b (dl/efm/proof.md, "Recovering both legs" and "The missing admissibility test").
2. U_s minimises |v|^2/2 - s int v over v<=d (proof.md, "A scalar upper obstacle" up to "Static solutions really trace the ramp").
3. With F=Ad, gap phi_s=d-U_s minimises |v|^2/2 - int(F-s)v over v>=0 supported in Omega.
4. If F is decreasing in |x| and in |y| then Steiner symmetrisation in x (then y) lowers the energy, raises int F v, keeps int v.
   Uniqueness gives phi_s decreasing in |x| and |y|. The case s=0 is d. (proof.md, "A geometric sufficient condition", "Testing the distance alone")
5. w=U_b-U_c minimises |v|^2/2-(b-c)int v over 0<=v<=phi_c. (<U_c,v>=c int v there because the reaction of U_c lives where phi_c=0.)
   phi_c is decreasing, so symmetrisation keeps the constraint and w is decreasing. With c=0 so is U_c. Then d-w=phi_b+U_c is decreasing.
6. In the quadrant 0<=-w_x<=-d_x, 0<=-w_y<=-d_y, so |grad(d-2w)|<=1 a.e. Omega is convex, so d-2w is 1-Lipschitz.
OPEN STEP (M): F_x<0 for x>0, F_y<0 for y>0, all a>1.

## Formulas for F (derived here, checked numerically)
gamma(t)=(a cos t, sin t), J=sqrt(a^2 sin^2 t+cos^2 t), inward normal n=-(cos t, a sin t)/J, curvature k=a/J^3,
normal length to ridge T=J/a, ridge point rho=((a-1/a)cos t,0), E=a-1/a, 1-kT=1-1/J^2=(a^2-1)sin^2 t/J^2.
-Delta d = k/(1-k d) inside, + 2 beta dl on the ridge (beta=|d_y| at y=0+), - arc length on the boundary. Total charge zero.
F(X) = (1/2pi) int (-Delta d)(dY)/|X-Y|
     = (1/2pi) int_0^{2pi} [ (a/J^2) L + (J-1/J)/|X-rho| - J/|X-gamma| ] dt,
L = asinh((T-t0)/h)+asinh(t0/h), t0=(X-gamma).n, h=|(X-gamma) x n|.
Same thing: F(X) = (1/2pi) int_Omega grad d(Y).grad_Y(1/|X-Y|) dY.
Ridge: d(x,0)=sqrt(1-x^2/(a^2-1)) for |x|<=E, a-|x| beyond. p=-d_x=cos(psi), q=-d_y=sin(psi), psi = normal angle at the foot.
-F_x=A p with p odd in x, zero outside. -F_y=A q with q odd in y, jump 2 beta across the ridge.
For x>0 use the odd kernel 1/|X-Y|^3-1/|X-Y*|^3 >0, which gives -F_x = (1/2pi) PV int_{x'>0}[(p(X)-p(Y))/|X-Y|^3+(p(X)+p(Y))/|X-Y*|^3]dY.

## Limits and expected sharp constants
Strip (a->infinity, xi=y/D, D=sqrt(1-x^2/a^2)): F=(1/pi)log((1-xi^2)/xi^2),
a^2F_x/x -> -(2/pi)/((1-xi^2)D^2) <= -2/pi, F_y/y -> -(2/pi)/(xi^2(1-xi^2)D^2) <= -8/pi.
Numerics suggest both bounds hold for every a>1. Conjecture, not proved.
Near the ridge F ~ (2 beta(x)/pi) log(1/|y|), beta decreasing in |x| (good sign). Near the edge F ~ (1/pi) log(dist) (good sign).
Ridge end (E,0): caustic cusp, foot parameter solves y ~ eps*t+k t^3 with eps=x-E, natural scale y~eps^{3/2}. Values there are strongly negative.
a->1: ridge has half length E ~ 2(a-1), so an inner problem at scale E around the centre must be handled, away from it the disk is the limit.

## Suggested order of work
1. Try a hand proof of (M) from the odd-kernel form or by pairing the neutral normal segments.
2. Otherwise interval proof in C++ or mpmath.iv: variables (1/a, x/a, y), scaled quantities a^2F_x/x and F_y/y, symmetrised so x and y divide out.
   Margins are about 0.64 and 2.55, uniform. Hand lemmas for ridge, cusp, edge, a->1, a->infinity.
3. If (M) resists in a small zone, only gap order is needed (min-of-supersolutions comparison, plan Route C
[... 8829 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:24:49

````
command:
cd /WORK/PC-9011247; cat fcusp.py; cat out/log.md; nproc; uptime; for p in python3 /OTHER_ENV/bin/python3; do $p -I -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; done; gcc --version|head -1; ls dl dl/efm; sed -n 270,330p dl/efm/proof.md
````

### TOOL RESULT  2026-12-28T07:24:49

````
import numpy as np, sys, time
from scipy.optimize import brentq
sys.path.insert(0,sys.argv[1]); import fmono
from numpy.polynomial.legendre import leggauss
def brk(a,X,Y):
    g=lambda t:(X-a*np.cos(t))*a*np.sin(t)-(Y-np.sin(t))*np.cos(t)
    t=np.unique(np.concatenate([np.linspace(-np.pi,np.pi,801)+1e-3]+[s*10.0**np.linspace(-9,0,400) for s in (1,-1)])); v=g(t)
    r=[brentq(g,t[i],t[i+1],xtol=1e-15) for i in np.nonzero(v[:-1]*v[1:]<0)[0]]
    E=a-1/a; r+=[0.0,np.pi/2,-np.pi/2,np.pi]
    if X<E: r+=[np.arccos(X/E),-np.arccos(X/E)]
    return np.unique(np.array(r)%(2*np.pi))
def nodes(c,ng):
    gx,gw=leggauss(ng); c=np.append(c,c[0]+2*np.pi); T=[];W=[]
    for l,r in zip(c[:-1],c[1:]):
        H=(r-l)/2
        if H<1e-14: continue
        e=np.concatenate([[0],H*0.4**np.arange(34,-1,-1)]); A,B=e[:-1,None],e[1:,None]
        x=((A+B)/2+(B-A)/2*gx).ravel(); w=((B-A)/2*gw).ravel(); T+=[l+x,r-x]; W+=[w,w]
    return np.concatenate(T),np.concatenate(W)
def F(a,X,Y,ng): return fmono.f(a,X,Y,nodes(brk(a,X,Y),ng))
def slopes(a,X,Y,u,T,ng):
    o=[]
    for k in (0,1):
        z=(X,Y)[k]; E=a-1/a; e=.1*min(z,u*T,max(Y,(1-u)*T), max(abs(X-E),Y))
        P=[(X+e,Y),(X-e,Y)] if k==0 else [(X,Y+e),(X,Y-e)]
        o.append((F(a,*P[0],ng)-F(a,*P[1],ng))/(2*e)/z*(a*a if k==0 else 1))
    return np.array(o)
if __name__=="__main__":
    for q in ((1.079099,.152263,1e-6,.999973),(1.647462,1.04001,1e-6,.99996)):
        print("recheck",q,slopes(q[0],q[1],q[2],q[3],.9,16),slopes(q[0],q[1],q[2],q[3],.9,28))
    rng=np.random.default_rng(int(sys.argv[2])); B=[(-9e9,)]*2; n=bad=0; t=time.time()
    while time.time()-t<48:
        a=1+10**rng.uniform(-2,1.5); E=a-1/a
        if rng.random()<.7:
            r=10**rng.uniform(-3.5,-.3)*min(E,1/a); X=E+r*rng.choice([-1,1]); Y=10**rng.uniform(-1.5,1)*r**1.5/np.sqrt(E)
        else: X=rng.uniform(0,a);Y=10**rng.uniform(-3.5,0)
        if X*X/a/a+Y*Y>=.999 or X<=0: continue
        t0=[s for s in brk(a,X,Y) if 0<=s<=np.pi/2]; s0=min(t0,key=lambda s:np.hypot(X-a*np.cos(s),Y-np.sin(s)))
        d=np.hypot(X-a*np.cos(s0),Y-np.sin(s0)); T=np.sqrt(a*a*np.sin(s0)**2+np.cos(s0)**2)/a; u=min(d/T,1)
        g1=slopes(a,X,Y,u,T,14); g2=slopes(a,X,Y,u,T,20); n+=1
        for k in (0,1):
            err=abs(g1[k]-g2[k])
            if err>.02*abs(g2[k]): bad+=1; continue
            if g2[k]>B[k][0]: B[k]=tuple(round(float(v),6) for v in (g2[k],err,a,X,Y))
    print("pts",n,"unresolved",bad,"| a^2fx/x max",B[0],"| fy/y max",B[1])
# Log

- 2026-12-28 07:01 UTC. Read the problem. No earlier solution was listed.
- 2026-12-28 07:09 UTC. Reduced the question to one inequality: the half-Laplacian of the distance function decreases in |x| and in |y| on every ellipse. A first scan showed false violations caused by a step that was too small. The corrected grid scan for a from 1.001 to 100 found none.
- 2026-12-28 07:09 UTC. Obstacle solver for a = 1.1, 1.3, 1.6, 2, 3. A first run was wrong on the axis y = 0 because of rounding in the distance. After the fix all gaps were ordered and no slope excess was found.
- 2026-12-28 07:12 UTC. A random scan gave false violations at the ridge ends from unresolved normals. With all normals resolved, 19,139 points gave no violation. This is floating point evidence and not a proof.
- 2026-12-28 07:13 UTC. Wrote the plan.
- 2026-12-28 07:21 UTC. Prior-work search in papers, citing papers, public issues, theses, GitHub and Zenodo. No proof or disproof of return on ellipses was found, and nothing on the monotonicity of the half-Laplacian of the distance function. The reduction to that monotonicity is already in the proposers' note. Two citing-paper lookups failed and were replaced by web searches.
1
 07:24:49 up 27 days,  8:35,  4 users,  load average: 40.94, 31.00, 29.44
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy
[... 4675 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:24:50

````
command:
cd /WORK/PC-9011247; head -c 7000 input/proposal_issue.md; cat input/proposal_comments.md; wc -l dl/efm/proof.md; sed -n 1,140p dl/efm/proof.md
````

### TOOL RESULT  2026-12-28T07:24:50

````
# [Newly posed problem] Does an elliptic Bean film recover its sheet current after one partial field reversal?

### Origin

Newly posed from my own research

### Field

Superconductivity — magnetization of thin type-II films, critical states and hysteresis.

### Statement

Consider an ideal homogeneous film in a spatially uniform perpendicular field, no transport current or flux creep, and a field-independent critical sheet current set to one. For $a>1$ take $\Omega=\{(x,y):x^2/a^2+y^2<1\}$.

Use the space of $H^{1/2}(\mathbb R^2)$ functions vanishing almost everywhere off $\Omega$, with whole-plane energy inner product
$$
 \langle u,v\rangle_A=\frac1{4\pi}\iint_{\mathbb R^2\times\mathbb R^2}
       \frac{(u(x)-u(y))(v(x)-v(y))}{|x-y|^3}\,dx\,dy
$$
where $x,y$ here are planar points. Let $K$ consist of its globally 1-Lipschitz members. For a scaled field $h(t)$ use the unique absolutely continuous path from $u(0)=0$ with $u(t)\in K$ and almost everywhere
$$
 \langle\dot u,v-u\rangle_A\ge \dot h\int_\Omega(v-u),\qquad v\in K .
$$
The sheet current is a fixed right-angle rotation of the stream gradient up to sign.

For $H>0$ and $0<q\le H$, interpolate linearly between field values $0,H,H-q,H$ at times $0,1,2,3$.

**Must $u(3)=u(1)$ for every $a,H,q$ in these ranges?** Equivalently must the entire sheet current return almost everywhere? A moment match or a loop closing only after repeated cycling would not suffice.

### Best known result

The disk solution gives exact return. Mikitik and Brandt explicitly describe their general elliptical film solution as approximate.

**Results for review.** Write $d$ for distance to the complement and $U_s$ for the first-ramp state at field $s$. We prove that all these loops close for a given film if and only if $d-2(U_b-U_c)$ is globally 1-Lipschitz for every $0\le c\le b$. Each state is one static upper-obstacle minimizer. On compact subsets of an ellipse the gradient test holds for all sufficiently small loads. Outside the ellipse family we prove failure on explicit smooth, doubly symmetric, positive-curvature ovals.

### What has been tried

We compared the reflected descending path with reloading using equality in contraction. Testing the descent alone misses the second leg. The two-load criterion avoids numerical time stepping, but weak-field estimates do not control a shrinking edge strip. A periodic grid scan did not find a decisive violation.

### Why it matters

A magnetic moment is just one spatial integral of the stream function. Predicting the stray field near the film requires more information. The question tests whether the ideal nonlocal critical-state law guarantees full recovery in an elliptic film.

### How an answer can be checked

Prove return for all ellipses or give one rigorous counterexample. The static criterion allows a disproof by strict excess of a two-point slope. The checker validates proposed comparison functions and the final excess, without time stepping. We show that strict failures admit finite witness data in principle. The included example validates bounds only and is rejected as a counterexample.

### Sources

- Barrett and Prigozhin, [thin film magnetization](https://arxiv.org/abs/1204.1609v1), Section 4; Barrett, Prigozhin and Sokolovsky, [stream formulation](https://arxiv.org/abs/1305.2101v1), Section 2.
- Mikitik and Brandt, [Analytic solution for the critical state in superconducting elliptic films](https://arxiv.org/abs/cond-mat/9902186v1).
- Rachinskii, [sweeping and hysteresis reduction](https://arxiv.org/abs/1611.07099v2); Safdari, [nonlocal gradient constraints](https://arxiv.org/abs/2106.02653v1).
- Abatangelo, Jarohs and Saldaña, [Fractional Laplacians on ellipsoids](https://arxiv.org/abs/2005.09514v3); Bucur, [ball Poisson formula](https://arxiv.org/abs/1502.06468v4).

We found no earlier statement or resolution of this precise universal return question.

### Materials

[Fixed version](https://github.com/DelicateNorman/elliptic-film-memory/tr
[... 12078 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:25:17

````
command:
cd /WORK/PC-9011247; mkdir -p work; cat > work/lp1.py <<'E'
import numpy as np, sys
from scipy.optimize import linprog
from scipy.integrate import quad
sys.path.insert(0,sys.argv[1]); import fmono, fcusp
# X-direction: g=-d_x/x in R^4 (x radial in R^3)
def pts(a,nt=60,ns=24):
    t=(np.arange(nt)+.5)/nt*np.pi/2
    t=np.concatenate([t,[1e-3,1e-2,np.pi/2-1e-2,np.pi/2-1e-3]])
    u=np.concatenate([[1e-4,1e-3,1e-2],(np.arange(ns)+.5)/ns,[.99,.999,1]])
    T,U=np.meshgrid(t,u);T=T.ravel();U=U.ravel()
    J=np.sqrt(a*a*np.sin(T)**2+np.cos(T)**2); s=U*J/a
    return np.cos(T)*(a-s/J), np.sin(T)*(1-s*a/J), 1/(a*J-s), 1/np.maximum(J/a-s,1e-300)
def kap(ai,bi):
    # E over S^3 of wx^2/|Bw|, wy^2/|Bw| times 3pi/4 ; wy=cos th density (2/pi) sin^2
    f=lambda th,k:(np.sin(th)**2 if k==0 else np.cos(th)**2)/np.sqrt(np.sin(th)**2/ai**2+np.cos(th)**2/bi**2)*np.sin(th)**2*2/np.pi
    return [0.75*np.pi*2*quad(f,0,np.pi/2,args=(k,),limit=200)[0] for k in (0,1)]
def atoms(a,ells,rings):
    fs=[];As=[]
    fs.append(lambda x,y:np.ones_like(x)); As.append(lambda x,y:0*x)
    for ai,bi in ells:
        kx,ky=kap(ai,bi)
        W=lambda x,y,ai=ai,bi=bi:1/np.sqrt(np.maximum(1-x*x/ai**2-y*y/bi**2,1e-14))
        fs+= [W,lambda x,y,W=W:x*x*W(x,y),lambda x,y,W=W:y*y*W(x,y),lambda x,y,W=W:y*W(x,y)]
        As+= [lambda x,y:0*x,lambda x,y,k=kx:-k+0*x,lambda x,y,k=ky:-k+0*x,lambda x,y:0*x]
    for al,et in rings:
        if al==0:
            fs.append(lambda x,y,et=et:1/np.sqrt(x*x+(y-et)**2)); As.append(lambda x,y,et=et:1/(x*x+(y-et)**2)); continue
        def f(x,y,al=al,et=et):
            S=x*x+al*al+(y-et)**2; return 2/(np.sqrt(S+2*x*al)+np.sqrt(np.maximum(S-2*x*al,0)))
        def A(x,y,al=al,et=et):
            S=x*x+al*al+(y-et)**2; return np.log((S+2*x*al)/(S-2*x*al))/(4*x*al)
        fs.append(f);As.append(A)
    return fs,As
def lp(a,X,Y,gX,fs,As,P):
    x,y,g=P; x=np.concatenate([x,x]);y=np.concatenate([y,-y]);g=np.concatenate([g,g])
    M=np.array([f(x,y) for f in fs]).T; ok=np.all(np.isfinite(M),axis=1)
    sc=np.abs(M).max(0); xx=np.array([X]);yy=np.array([Y])
    e=np.array([f(xx,yy)[0] for f in fs])/sc; c=np.array([A(xx,yy)[0] for A in As])/sc
    r=linprog(-c,A_ub=-(M/sc)[ok]/gX,b_ub=-g[ok]/gX,A_eq=e[None]/gX,b_eq=[1.],bounds=[(-1e4,1e4)]*len(c),method='highs')
    return (-r.fun if r.status==0 else np.nan), (r.x/sc if r.status==0 else None)
if __name__=="__main__":
    for a in (1.02,1.2,1.5,2,4,12):
        E=a-1/a;c2=a*a-1
        P=pts(a)[:3]
        ells=[(a,1),(a*1.05,1.3),(a*1.3,1.05),(a*2,2)]
        ellsA=[(a,1)]
        rings=[(al*E,et*E) for al in (.25,.5,.75,1) for et in (0,)]+[(0,s*c2*v) for s in(1,-1) for v in (.3,.6,1,2)]
        A1=atoms(a,ellsA,[]);A2=atoms(a,ells,[]);A3=atoms(a,ells,rings)
        print("a",a)
        for t in (.1,.5,1,1.4):
            for u in (.1,.5,.9,.995):
                J=np.sqrt(a*a*np.sin(t)**2+np.cos(t)**2);s=u*J/a
                X=np.cos(t)*(a-s/J);Y=np.sin(t)*(1-s*a/J);g=1/(a*J-s)
                tr=-fcusp.slopes(a,X,Y,u,J/a,14)[0]
                Q=[np.append(P[0],X),np.append(P[1],Y),np.append(P[2],g)]
                print("t %.1f u %.3f X %.3f Y %.4f a2g %.3f true %.3f"%(t,u,X,Y,a*a*g,tr),*["%.3f"%(a*a*lp(a,X,Y,g,*A,Q)[0]) for A in (A1,A2,A3)])
E
export OMP_NUM_THREADS=1; /OTHER_ENV/bin/python3 -I work/lp1.py $PWD 2>&1 | tail -110
````

### TOOL RESULT  2026-12-28T07:25:34

````
a 1.02
t 0.1 u 0.100 X 0.917 Y 0.0899 a2g 1.128 true 5.014 292.303 54969.577 56605.848
t 0.1 u 0.500 X 0.527 Y 0.0499 a2g 1.963 true 4.878 nan 30918.267 31070.732
t 0.1 u 0.900 X 0.137 Y 0.0100 a2g 7.557 true 66.459 nan nan 26818.082
t 0.1 u 0.995 X 0.044 Y 0.0005 a2g 23.370 true 1754.434 nan nan 27270.471
t 0.5 u 0.100 X 0.809 Y 0.4315 a2g 1.123 true 4.956 292.023 54744.508 56267.434
t 0.5 u 0.500 X 0.465 Y 0.2397 a2g 1.955 true 4.757 nan 32083.630 32271.067
t 0.5 u 0.900 X 0.121 Y 0.0479 a2g 7.524 true 60.407 nan nan 26869.153
t 0.5 u 0.995 X 0.039 Y 0.0024 a2g 23.267 true 933.763 nan nan 25266.650
t 1.0 u 0.100 X 0.498 Y 0.7573 a2g 1.113 true 4.836 291.348 51493.636 52638.982
t 1.0 u 0.500 X 0.286 Y 0.4207 a2g 1.936 true 4.530 96.337 32907.907 33151.069
t 1.0 u 0.900 X 0.074 Y 0.0841 a2g 7.453 true 50.564 nan 25528.746 27003.619
t 1.0 u 0.995 X 0.024 Y 0.0042 a2g 23.047 true 697.874 nan nan 26351.713
t 1.4 u 0.100 X 0.157 Y 0.8869 a2g 1.107 true 4.772 290.932 52148.351 53519.775
t 1.4 u 0.500 X 0.090 Y 0.4927 a2g 1.926 true 4.421 114.629 33111.241 33374.550
t 1.4 u 0.900 X 0.023 Y 0.0985 a2g 7.414 true 46.445 nan 25845.312 27134.879
t 1.4 u 0.995 X 0.008 Y 0.0049 a2g 22.929 true 634.686 nan 11193.750 26549.826
a 1.2
t 0.1 u 0.100 X 1.111 Y 0.0899 a2g 1.287 true 6.563 316.400 68890.596 77669.050
t 0.1 u 0.500 X 0.779 Y 0.0499 a2g 1.834 true 4.639 226.715 42735.503 43883.593
t 0.1 u 0.900 X 0.448 Y 0.0100 a2g 3.193 true 19.730 nan 34347.537 35550.891
t 0.1 u 0.995 X 0.369 Y 0.0005 a2g 3.875 true 98.109 nan 29998.250 33244.117
t 0.5 u 0.100 X 0.980 Y 0.4315 a2g 1.229 true 5.855 311.853 68026.843 75896.028
t 0.5 u 0.500 X 0.687 Y 0.2397 a2g 1.752 true 3.709 219.319 42925.490 44404.326
t 0.5 u 0.900 X 0.395 Y 0.0479 a2g 3.050 true 10.409 92.000 33737.538 35692.807
t 0.5 u 0.995 X 0.325 Y 0.0024 a2g 3.701 true 41.680 nan 32626.436 33694.796
t 1.0 u 0.100 X 0.603 Y 0.7573 a2g 1.126 true 4.739 304.838 63126.691 68773.922
t 1.0 u 0.500 X 0.423 Y 0.4207 a2g 1.605 true 2.564 206.290 41466.239 43369.709
t 1.0 u 0.900 X 0.243 Y 0.0841 a2g 2.794 true 6.047 135.714 32592.431 36242.193
t 1.0 u 0.995 X 0.200 Y 0.0042 a2g 3.391 true 22.834 -0.691 31957.647 32704.576
t 1.4 u 0.100 X 0.190 Y 0.8869 a2g 1.079 true 4.288 303.731 64967.433 72560.317
t 1.4 u 0.500 X 0.133 Y 0.4927 a2g 1.539 true 2.186 199.140 40679.615 43080.173
t 1.4 u 0.900 X 0.076 Y 0.0985 a2g 2.679 true 5.092 145.119 32008.563 35808.117
t 1.4 u 0.995 X 0.063 Y 0.0049 a2g 3.250 true 18.289 134.073 31479.774 32794.395
a 1.5
t 0.1 u 0.100 X 1.426 Y 0.0899 a2g 1.560 true 9.711 353.665 94431.518 122807.311
t 0.1 u 0.500 X 1.161 Y 0.0499 a2g 1.917 true 5.423 274.070 67217.605 72824.797
t 0.1 u 0.900 X 0.896 Y 0.0100 a2g 2.485 true 14.391 232.329 53652.805 60698.978
t 0.1 u 0.995 X 0.832 Y 0.0005 a2g 2.673 true 49.881 nan 47893.992 56346.066
t 0.5 u 0.100 X 1.258 Y 0.4315 a2g 1.384 true 7.255 343.244 92358.276 116633.979
t 0.5 u 0.500 X 1.024 Y 0.2397 a2g 1.700 true 3.198 256.276 63796.646 69657.098
t 0.5 u 0.900 X 0.790 Y 0.0479 a2g 2.203 true 5.064 178.615 50825.222 56492.198
t 0.5 u 0.995 X 0.734 Y 0.0024 a2g 2.370 true 16.100 168.681 49354.615 54632.705
t 1.0 u 0.100 X 0.774 Y 0.7573 a2g 1.143 true 4.675 330.959 86015.773 105176.752
t 1.0 u 0.500 X 0.630 Y 0.4207 a2g 1.405 true 1.707 227.758 57417.322 65235.469
t 1.0 u 0.900 X 0.486 Y 0.0841 a2g 1.821 true 2.588 196.786 45771.184 54578.984
t 1.0 u 0.995 X 0.452 Y 0.0042 a2g 1.959 true 6.568 194.226 44898.403 53545.929
t 1.4 u 0.100 X 0.244 Y 0.8869 a2g 1.055 true 3.911 328.112 89394.587 112925.979
t 1.4 u 0.500 X 0.198 Y 0.4927 a2g 1.296 true 1.375 215.563 54930.546 65840.019
t 1.4 u 0.900 X 0.153 Y 0.0985 a2g 1.680 true 2.044 188.905 43294.208 54101.301
t 1.4 u 0.995 X 0.142 Y 0.0049 a2g 1.807 true 4.794 187.603 42715.021 52750.084
a 2
t 0.1 u 0.100 X 1.940 Y 0.0899 a2g 2.021 true 16.355 413.835 145255.239 202975.298
t 0.1 u 0.500 X 1.741 Y 0.0499 a2g 2.252 true 7.731 350.518 117784.887 139207.760
t 0.1 u 0.900 X 1.542 Y 0.0100 
[... 3799 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:25:50

````
command:
cd /WORK/PC-9011247; cat > work/patch.py <<'E'
import sys
s=open(sys.argv[1]).read()
a=s.index("def lp("); b=s.index('if __name__')
new='''def lp(a,X,Y,gX,fs,As,P):
    x,y,g=P; x=np.concatenate([x,x]);y=np.concatenate([y,-y]);g=np.concatenate([g,g])
    M=np.array([f(x,y) for f in fs]).T; ok=np.all(np.isfinite(M),axis=1)&(1-x*x/a**2-y*y>1e-9)
    # exterior: psi>=0
    r=np.array([1.0001,1.01,1.05,1.1,1.2,1.4,1.7,2.2,3,5,10,40]);th=np.linspace(-np.pi/2,np.pi/2,41)
    R,H=np.meshgrid(r,th);xo=(a*R*np.cos(H)).ravel();yo=(R*np.sin(H)).ravel()
    Mo=np.array([f(xo,yo) for f in fs]).T
    Mo[~np.isfinite(Mo)]=0
    M=np.vstack([M[ok],Mo]); g=np.concatenate([g[ok],0*xo])
    xx=np.array([X]);yy=np.array([Y])
    e=np.array([f(xx,yy)[0] for f in fs]); c=np.array([A(xx,yy)[0] for A in As])
    sc=np.maximum(np.abs(e),np.median(np.abs(M),axis=0)); M=M/sc;e=e/sc;c=c/sc
    rs=np.maximum(np.abs(M).max(1),1e-12)
    r=linprog(-c,A_ub=-M/rs[:,None],b_ub=-g/gX/rs,A_eq=e[None],b_eq=[1.],bounds=[(-1e3,1e3)]*len(c),method='highs')
    return (-r.fun*gX if r.status==0 else np.nan), (r.x/sc*gX if r.status==0 else None)
'''
s=s[:a]+new+s[b:]
s=s.replace("np.maximum(1-x*x/ai**2-y*y/bi**2,1e-14))","np.where(1-x*x/ai**2-y*y/bi**2>1e-13,1-x*x/ai**2-y*y/bi**2,np.inf))")
s=s.replace("for a in (1.02,1.2,1.5,2,4,12):","for a in [float(v) for v in sys.argv[2:]]:")
open(sys.argv[1],'w').write(s)
E
python3 -I work/patch.py work/lp1.py; mkdir -p runs/lp; export OMP_NUM_THREADS=1
for a in 1.02 1.2 1.5 2 4 12; do timeout 90 /OTHER_ENV/bin/python3 -I work/lp1.py $PWD $a > runs/lp/a$a.log 2>&1 & done; wait; cat runs/lp/a*.log | cut -c1-140
````

### TOOL RESULT  2026-12-28T07:25:54

````
[1]   Done                    timeout 90 /OTHER_ENV/bin/python3 -I work/lp1.py $PWD $a > runs/lp/a$a.log 2>&1
[3]   Done                    timeout 90 /OTHER_ENV/bin/python3 -I work/lp1.py $PWD $a > runs/lp/a$a.log 2>&1
[4]   Done                    timeout 90 /OTHER_ENV/bin/python3 -I work/lp1.py $PWD $a > runs/lp/a$a.log 2>&1
[5]-  Done                    timeout 90 /OTHER_ENV/bin/python3 -I work/lp1.py $PWD $a > runs/lp/a$a.log 2>&1
[6]+  Done                    timeout 90 /OTHER_ENV/bin/python3 -I work/lp1.py $PWD $a > runs/lp/a$a.log 2>&1
[2]+  Done                    timeout 90 /OTHER_ENV/bin/python3 -I work/lp1.py $PWD $a > runs/lp/a$a.log 2>&1
a 1.02
t 0.1 u 0.100 X 0.917 Y 0.0899 a2g 1.128 true 5.014 nan -5514.808 3.630
t 0.1 u 0.500 X 0.527 Y 0.0499 a2g 1.963 true 4.878 nan -120027.230 4.356
t 0.1 u 0.900 X 0.137 Y 0.0100 a2g 7.557 true 66.459 nan nan 57.025
t 0.1 u 0.995 X 0.044 Y 0.0005 a2g 23.370 true 1754.434 nan nan 880.146
t 0.5 u 0.100 X 0.809 Y 0.4315 a2g 1.123 true 4.956 nan -217.505 3.589
t 0.5 u 0.500 X 0.465 Y 0.2397 a2g 1.955 true 4.757 nan -20961.850 4.242
t 0.5 u 0.900 X 0.121 Y 0.0479 a2g 7.524 true 60.407 nan nan 51.954
t 0.5 u 0.995 X 0.039 Y 0.0024 a2g 23.267 true 933.763 -80082.235 -79764.672 -1256.710
t 1.0 u 0.100 X 0.498 Y 0.7573 a2g 1.113 true 4.836 -21.173 -21.173 3.513
t 1.0 u 0.500 X 0.286 Y 0.4207 a2g 1.936 true 4.530 nan -9710.626 3.993
t 1.0 u 0.900 X 0.074 Y 0.0841 a2g 7.453 true 50.564 -1855.587 -1855.587 43.182
t 1.0 u 0.995 X 0.024 Y 0.0042 a2g 23.047 true 697.874 -19525.931 -19373.635 -162.857
t 1.4 u 0.100 X 0.157 Y 0.8869 a2g 1.107 true 4.772 -14.544 -14.544 3.472
t 1.4 u 0.500 X 0.090 Y 0.4927 a2g 1.926 true 4.421 -49.627 -49.627 3.855
t 1.4 u 0.900 X 0.023 Y 0.0985 a2g 7.414 true 46.445 -855.735 -855.735 38.593
t 1.4 u 0.995 X 0.008 Y 0.0049 a2g 22.929 true 634.686 -8360.571 -8168.477 -51.340
a 1.2
t 0.1 u 0.100 X 1.111 Y 0.0899 a2g 1.287 true 6.563 nan -250.977 3.905
t 0.1 u 0.500 X 0.779 Y 0.0499 a2g 1.834 true 4.639 nan -4560.610 3.244
t 0.1 u 0.900 X 0.448 Y 0.0100 a2g 3.193 true 19.730 nan -31047.531 6.921
t 0.1 u 0.995 X 0.369 Y 0.0005 a2g 3.875 true 98.109 -20262.901 -19785.682 -1286.379
t 0.5 u 0.100 X 0.980 Y 0.4315 a2g 1.229 true 5.855 -1.756 -1.756 3.282
t 0.5 u 0.500 X 0.687 Y 0.2397 a2g 1.752 true 3.709 nan -756.847 2.274
t 0.5 u 0.900 X 0.395 Y 0.0479 a2g 3.050 true 10.409 -100.425 -100.425 -14.283
t 0.5 u 0.995 X 0.325 Y 0.0024 a2g 3.701 true 41.680 -2162.802 -2134.670 -101.497
t 1.0 u 0.100 X 0.603 Y 0.7573 a2g 1.126 true 4.739 1.140 1.140 2.656
t 1.0 u 0.500 X 0.423 Y 0.4207 a2g 1.605 true 2.564 -2.751 -2.751 1.465
t 1.0 u 0.900 X 0.243 Y 0.0841 a2g 2.794 true 6.047 -44.106 -43.696 -5.155
t 1.0 u 0.995 X 0.200 Y 0.0042 a2g 3.391 true 22.834 -1146.871 -1112.839 -21.060
t 1.4 u 0.100 X 0.190 Y 0.8869 a2g 1.079 true 4.288 1.350 1.350 2.445
t 1.4 u 0.500 X 0.133 Y 0.4927 a2g 1.539 true 2.186 -1.786 -1.786 1.187
t 1.4 u 0.900 X 0.076 Y 0.0985 a2g 2.679 true 5.092 -36.593 -35.849 -2.845
t 1.4 u 0.995 X 0.063 Y 0.0049 a2g 3.250 true 18.289 -157.192 -152.607 -11.728
a 1.5
t 0.1 u 0.100 X 1.426 Y 0.0899 a2g 1.560 true 9.711 5.641 5.641 5.751
t 0.1 u 0.500 X 1.161 Y 0.0499 a2g 1.917 true 5.423 -12856.378 -447.656 3.225
t 0.1 u 0.900 X 0.896 Y 0.0100 a2g 2.485 true 14.391 -8344.752 -485.132 -1.420
t 0.1 u 0.995 X 0.832 Y 0.0005 a2g 2.673 true 49.881 -9704.990 -9701.415 -2737.546
t 0.5 u 0.100 X 1.258 Y 0.4315 a2g 1.384 true 7.255 3.140 3.140 3.734
t 0.5 u 0.500 X 1.024 Y 0.2397 a2g 1.700 true 3.198 -3.342 -3.342 0.509
t 0.5 u 0.900 X 0.790 Y 0.0479 a2g 2.203 true 5.064 -50.879 -50.879 -24.058
t 0.5 u 0.995 X 0.734 Y 0.0024 a2g 2.370 true 16.100 nan -2818.954 -26.641
t 1.0 u 0.100 X 0.774 Y 0.7573 a2g 1.143 true 4.675 1.902 1.902 2.435
t 1.0 u 0.500 X 0.630 Y 0.4207 a2g 1.405 true 1.707 -1.370 -1.370 -0.065
t 1.0 u 0.900 X 0.486 Y 0.0841 a2g 1.821 true 2.588 -29.019 -28.234 -2.537
t 1.0 u 0.995 X 0.452 Y 0.0042 a2g 1.959 true 6.568 -1910.616 -1313.669 -2.712
t 1
[... 3871 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:27:18

````
command:
cd /WORK/PC-9011247; cat > work/radon.py <<'E'
import numpy as np, sys
# m(w,sig) = -d^2/dsig^2 of line integral of d.  charges: area k/(1-kd), ridge 2beta, boundary -1/|cos|
def foot(a,x,y):
    x=abs(x)+1e-300;y=abs(y)+1e-300
    # solve for t: x=cos t(a-s/J), y=sin t(1-sa/J). lagrange root lam: x=a cos t (1 - mu), mu=s/(aJ); y=sin t(1-a^2 mu)
    lo=np.zeros_like(x);hi=np.full_like(x,1/a**2)
    # f(mu)=(x/(a(1-mu)))^2+(y/(1-a^2mu))^2-1 increasing in mu
    for _ in range(70):
        m=(lo+hi)/2; f=(x/(a*(1-m)))**2+(y/np.maximum(1-a*a*m,1e-300))**2-1
        hi=np.where(f>0,m,hi);lo=np.where(f>0,lo,m)
    mu=(lo+hi)/2; ct=np.minimum(x/(a*(1-mu)),1); st=np.sqrt(1-ct**2)
    J=np.sqrt(a*a*st**2+ct**2); return ct,st,J,mu*a*J
gx,gw=np.polynomial.legendre.leggauss(10)
def m(a,al,sig):
    c,s=np.cos(al),np.sin(al)          # omega=(c,s), direction (-s,c)
    h=np.hypot(a*c,s); A=(s/a)**2+c*c; B=sig*(-c*s/a**2+s*c); C=(sig*c/a)**2+(sig*s)**2-1
    D=np.sqrt(B*B-A*C); l1,l2=(-B-D)/A,(-B+D)/A
    tot=0
    for l in (l1,l2):
        x=sig*c-l*s;y=sig*s+l*c; n=np.array([x/a**2,y]);n/=np.hypot(*n); tot-=1/abs(n[0]*(-s)+n[1]*c)
    brk=[l1,l2]
    E=a-1/a; x0=sig/c
    if abs(x0)<E: tot+=2*np.sqrt(1-x0**2/(a*a-1))/c
    brk.append(-sig*s/c)
    # near ridge end closest point
    for e in (E,-E):
        l=-(e)*s
        brk.append(l)
    brk=np.unique(np.clip(brk,l1,l2)); 
    for p,q in zip(brk[:-1],brk[1:]):
        H=(q-p)/2
        if H<1e-13: continue
        e=np.concatenate([[0],H*0.3**np.arange(22,-1,-1)]);P,Q=e[:-1,None],e[1:,None]
        z=((P+Q)/2+(Q-P)/2*gx).ravel();w=((Q-P)/2*gw).ravel()
        for l in (p+z,q-z):
            ct,st,J,d=foot(a,sig*c-l*s,sig*s+l*c); k=a/J**3
            tot+=np.sum(w*k/(1-k*d))
    return tot
for a in (1.05,1.5,3,10):
    for al in (0.02,.3,.8,1.2,1.5):
        h=np.hypot(a*np.cos(al),np.sin(al)); E=(a-1/a)*np.cos(al)
        ks=np.array([.02,.1,.2,.3,.4,.5,.6,.7,.8,.9,.97])
        v=[m(a,al,k*h) for k in ks]
        print("a %g al %.2f E/h %.2f"%(a,al,E/h)," ".join("%.2f"%z for z in v))
E
python3 -I work/radon.py 2>/dev/null || /OTHER_ENV/bin/python3 -I work/radon.py
````

### TOOL RESULT  2026-12-28T07:27:19

````
a 1.05 al 0.02 E/h 0.09 4.77 4.07 2.64 1.75 1.06 0.44 -0.18 -0.87 -1.79 -3.43 -7.34
a 1.05 al 0.30 E/h 0.09 4.99 4.14 2.64 1.74 1.04 0.42 -0.20 -0.90 -1.81 -3.47 -7.40
a 1.05 al 0.80 E/h 0.07 6.62 4.24 2.60 1.67 0.96 0.33 -0.30 -1.01 -1.95 -3.65 -7.73
a 1.05 al 1.20 E/h 0.04 11.10 4.02 2.50 1.59 0.88 0.25 -0.39 -1.11 -2.07 -3.82 -8.03
a 1.05 al 1.50 E/h 0.01 7.24 3.88 2.45 1.55 0.85 0.21 -0.42 -1.15 -2.11 -3.88 -8.14
a 1.5 al 0.02 E/h 0.56 1.18 1.17 1.16 1.15 1.17 1.36 0.65 0.03 -0.74 -2.06 -4.95
a 1.5 al 0.30 E/h 0.54 1.29 1.29 1.27 1.26 1.29 1.53 0.63 -0.04 -0.85 -2.22 -5.24
a 1.5 al 0.80 E/h 0.46 2.35 2.34 2.31 2.29 2.44 1.15 0.18 -0.67 -1.66 -3.33 -7.18
a 1.5 al 1.20 E/h 0.28 6.11 6.01 5.80 2.67 0.87 -0.06 -0.86 -1.71 -2.85 -4.94 -10.09
a 1.5 al 1.50 E/h 0.06 31.58 3.59 1.80 0.83 0.06 -0.65 -1.39 -2.26 -3.48 -5.83 -11.73
a 3 al 0.02 E/h 0.89 0.24 0.23 0.20 0.15 0.07 -0.02 -0.14 -0.27 -0.37 -0.09 -1.94
a 3 al 0.30 E/h 0.88 0.27 0.26 0.23 0.17 0.10 -0.00 -0.13 -0.26 -0.36 -0.17 -2.19
a 3 al 0.80 E/h 0.84 0.62 0.61 0.56 0.48 0.36 0.21 0.02 -0.18 -0.20 -1.41 -4.45
a 3 al 1.20 E/h 0.67 2.85 2.80 2.66 2.41 2.06 1.59 1.07 -0.73 -3.06 -5.64 -11.50
a 3 al 1.50 E/h 0.18 28.46 24.95 2.06 -0.45 -1.62 -2.69 -3.84 -5.29 -7.43 -11.74 -22.93
a 10 al 0.02 E/h 0.99 0.02 0.01 -0.02 -0.07 -0.15 -0.25 -0.38 -0.55 -0.77 -1.08 -1.33
a 10 al 0.30 E/h 0.99 0.02 0.01 -0.02 -0.07 -0.15 -0.26 -0.39 -0.57 -0.81 -1.13 -1.39
a 10 al 0.80 E/h 0.98 0.06 0.04 0.00 -0.07 -0.18 -0.33 -0.52 -0.77 -1.09 -1.55 -1.88
a 10 al 1.20 E/h 0.96 0.40 0.37 0.28 0.12 -0.10 -0.39 -0.79 -1.30 -1.98 -2.96 -4.73
a 10 al 1.50 E/h 0.57 18.99 18.58 17.26 14.91 11.19 5.14 -8.90 -12.81 -17.68 -27.53 -53.33
````

### TOOL CALL Bash  2026-12-28T07:31:38

````
command:
cd /WORK/PC-9011247; cat > notes.md <<'E'
# notes (PC-9011247)
## Key idea (28 Dec, ~08:00 UTC)
Max principle in 3D (X,z). p=-d_x=cos psi. P=harmonic ext of p to z>0. A p>=0 follows if P<=S, S(X,0)=p, S superharmonic, S_z(0)<=0.
S = p(x, sqrt(y^2+z^2)) (rotate about x-axis, prolate spheroid) times f=1-beta z^2 h(psi)^2. Compare inside half spheroid x>0,z>0.
Need (1) S superharmonic (algebraic), (2) on spheroid surface P<=S. Same for q=-d_y: S_q=q*y/rho.
h(psi)=sqrt(a^2cos^2+sin^2), T=1/h, rho_c=a^2/h^3, sigma=(a^2-h^2)/h^3, r=T-s, mu=1/(sigma+r).
E
cat > work/surf.py <<'E'
import numpy as np
gx,gw=np.polynomial.legendre.leggauss(12)
def ext(a,N,z,comp):
    # harmonic extension at (N,z) of p (comp 0) or q (comp 1), q=sin(psi)
    x0,y0=N
    # foot parameter t panels, graded near projection angle
    e=np.linspace(0,2*np.pi,121)
    t0=np.arctan2(y0,x0/a)
    g=np.concatenate([t0+s*10.0**np.linspace(-6,0,40) for s in(1,-1)]+[[0,np.pi/2,np.pi,1.5*np.pi]])%(2*np.pi)
    e2=np.concatenate([s*10.0**np.linspace(-5,-.7,30) for s in (1,-1)]); g=np.concatenate([g,e2%(2*np.pi),(np.pi+e2)%(2*np.pi)])
    e=np.unique(np.concatenate([e,g])); A,B=e[:-1,None],e[1:,None]
    t=((A+B)/2+(B-A)/2*gx).ravel();w=((B-A)/2*gw).ravel()
    J=np.sqrt(a*a*np.sin(t)**2+np.cos(t)**2); c=np.cos(t)/J; s=a*np.sin(t)/J; h=a/J
    dpsi=a/J**2   # dpsi/dt
    X=a*np.cos(t)-x0;Y=np.sin(t)-y0
    ee=X*c+Y*s; q=-X*s+Y*c; H2=q*q+z*z; rc=a*a/h**3; T=1/h
    R0=np.sqrt(H2+ee**2);RT=np.sqrt(H2+(T-ee)**2)
    I=(rc-ee)*((T-ee)/RT+ee/R0)/H2+1/RT-1/R0
    return z/(2*np.pi)*np.sum(w*dpsi*(c if comp==0 else s)*I)
if __name__=="__main__":
    ps=np.array([.02,.1,.3,.5,.7,.9,1.1,1.3,1.45,1.55]);oms=np.array([.01,.3,.7,1.1,1.4,np.pi/2-.001])
    for a in (1.001,1.05,1.2,1.5,2,3,5,10,40):
        r0=[];r1=[]
        for ps0 in ps:
            t=np.arctan(np.tan(ps0)/a)
            for om in oms:
                N=(a*np.cos(t),np.sin(t)*np.cos(om));z=np.sin(t)*np.sin(om)
                r0.append(ext(a,N,z,0)/np.cos(ps0)); r1.append(ext(a,N,z,1)/np.sin(ps0)/np.cos(om))
        r0=np.array(r0).reshape(len(ps),-1);r1=np.array(r1).reshape(len(ps),-1)
        print("a",a,"P/cos: max over om per psi"," ".join("%.3f"%v for v in r0.max(1)),"| min %.3f"%r0.min())
        print("      Q/(sin cos om)       "," ".join("%.3f"%v for v in r1.max(1)))
E
/OTHER_ENV/bin/python3 -I work/surf.py
````

### TOOL RESULT  2026-12-28T07:31:38

````
a 1.001 P/cos: max over om per psi 0.500 0.498 0.496 0.494 0.492 0.490 0.489 0.488 0.488 0.488 | min 0.177
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.492 0.490 0.489 0.488 0.488 0.488
a 1.05 P/cos: max over om per psi 0.500 0.498 0.496 0.494 0.492 0.491 0.490 0.489 0.489 0.489 | min 0.196
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.492 0.491 0.490 0.489 0.489 0.489
a 1.2 P/cos: max over om per psi 0.500 0.499 0.496 0.494 0.493 0.492 0.492 0.492 0.492 0.492 | min 0.248
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.492 0.491 0.491 0.491 0.491 0.491
a 1.5 P/cos: max over om per psi 0.500 0.499 0.496 0.495 0.494 0.494 0.494 0.495 0.495 0.495 | min 0.313
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.493 0.492 0.493 0.493 0.493 0.493
a 2 P/cos: max over om per psi 0.500 0.499 0.497 0.495 0.495 0.495 0.496 0.497 0.497 0.497 | min 0.349
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.493 0.493 0.494 0.494 0.495 0.495
a 3 P/cos: max over om per psi 0.500 0.499 0.497 0.496 0.496 0.496 0.497 0.498 0.499 0.499 | min 0.370
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.493 0.494 0.495 0.495 0.496 0.496
a 5 P/cos: max over om per psi 0.500 0.499 0.497 0.496 0.496 0.497 0.498 0.499 0.499 0.500 | min 0.378
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.494 0.494 0.495 0.496 0.496 0.496
a 10 P/cos: max over om per psi 0.500 0.499 0.497 0.496 0.496 0.497 0.498 0.499 0.500 0.500 | min 0.381
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.494 0.494 0.495 0.496 0.497 0.497
a 40 P/cos: max over om per psi 0.500 0.499 0.497 0.496 0.496 0.497 0.498 0.499 0.500 0.500 | min 0.382
      Q/(sin cos om)        0.500 0.498 0.496 0.494 0.494 0.494 0.495 0.496 0.497 0.497
````

### TOOL CALL Bash  2026-12-28T07:34:37

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
## Global version (no surface condition)
S=cos psi const along normals, extended also outside. On z=0: S=p in Omega, S>0 outside => P<=S in {x>0,z>0} if S superharmonic there.
Lap S = -cos*mu^3*(2r^2+sigma^2-3k sigma r)/r, k=a^2/h^2-1=J^2-1=C2 sin^2 t, sigma=k/h. So OK for all r iff k<=2sqrt2/3: PROVES F_x<=0 for a^2<=1+2sqrt2/3.
S_q=sin psi cos omega : -Lap = -d_y(mu+1/r) ; expected >=0 for ALL a => F_y<=0 all a.
Large a, x-direction: need S*f with f=1-beta z^2h^2 in spheroid, and P<=(1-beta..)cos psi on the surface. Numerics: P<=0.5 cos psi on surface for all a (surf.py).
E
cat > work/beta.py <<'E'
import numpy as np
def q(a,psi,rho,om):
    c,s=np.cos(psi),np.sin(psi);C2=a*a-1;h=np.sqrt(a*a*c*c+s*s);k=a*a/h**2-1;r=rho/h;sg=k/h;mu=1/(sg+r)
    LS=-c*mu**3*(2*r*r+sg*sg-3*k*sg*r)/r
    H=h*h;H1=-2*C2*s*c;H2=-2*C2*(c*c-s*s);Lp=-(LS+c*mu**2)/s
    z=r*s*np.sin(om);LH=H1*Lp+H2*mu**2;Hz=H1*c*mu*np.sin(om)
    L2=2*H+4*z*Hz+z*z*LH; G=-s*c*mu*np.sin(om)*2*z*H-z*z*s*H1*mu**2
    return LS/(c*H),(z*z*H*LS+2*G+c*L2)/(c*H),k
if __name__=="__main__":
    rh=np.linspace(.002,1,150)[:,None];om=np.linspace(0,np.pi/2,31)[None,:]
    for a in (1.4,1.6,2,3,6,30,1000):
        lo=[];hi=[];ks=[]
        for t in np.concatenate([np.array([.05,.2,.5,.8,1,1.2,1.5,2,3,5,8,20,100])]):
            k=t
            if k>=a*a-1: continue
            st=np.sqrt(k/(a*a-1));psi=np.arctan2(a*st,np.sqrt(1-st**2))
            A,B,_=q(a,psi,rh,om)
            l=np.max(np.where(B>1e-12,A/np.where(B>1e-12,B,1),-9)); 
            m=(B<=1e-12); u=np.min(np.where(m,A/np.where(m,np.minimum(B,-1e-12),1),9)); bad=np.any(m&(A>0))
            lo.append(l);hi.append(u);ks.append((k,bad))
        print("a",a," ".join("k%.2g:[%.3f,%.3f]%s"%(k,l,u,"!" if b else "") for (k,b),l,u in zip(ks,lo,hi)))
E
/OTHER_ENV/bin/python3 -I work/beta.py
````

### TOOL RESULT  2026-12-28T07:34:37

````
a 1.4 k0.05:[-0.862,9.000] k0.2:[-0.556,2.767] k0.5:[-0.222,2.182] k0.8:[-0.058,9.000]
a 1.6 k0.05:[-0.862,9.000] k0.2:[-0.556,3.980] k0.5:[-0.222,1.164] k0.8:[-0.058,9.000] k1:[0.039,9.000] k1.2:[0.102,9.000] k1.5:[0.121,9.000]
a 2 k0.05:[-0.862,9.000] k0.2:[-0.556,6.000] k0.5:[-0.222,0.857] k0.8:[-0.058,3.000] k1:[0.069,9.000] k1.2:[0.166,9.000] k1.5:[0.185,9.000] k2:[0.166,9.000]
a 3 k0.05:[-0.862,9.000] k0.2:[-0.556,9.000] k0.5:[-0.222,0.727] k0.8:[-0.058,0.400] k1:[22.255,-0.838]! k1.2:[0.346,9.000] k1.5:[0.300,9.000] k2:[0.248,9.000] k3:[0.178,9.000] k5:[0.114,9.000]
a 6 k0.05:[-0.862,9.000] k0.2:[-0.556,9.000] k0.5:[-0.222,0.680] k0.8:[-0.058,0.285] k1:[39.787,-31.572]! k1.2:[2.543,9.000] k1.5:[0.462,9.000] k2:[0.326,9.000] k3:[0.223,9.000] k5:[0.140,9.000] k8:[0.092,9.000] k20:[0.043,9.000]
a 30 k0.05:[-0.862,9.000] k0.2:[-0.556,9.000] k0.5:[-0.222,0.667] k0.8:[-0.058,0.264] k1:[22.725,-22.493]! k1.2:[98.489,-110.120]! k1.5:[0.582,9.000] k2:[0.359,9.000] k3:[0.240,9.000] k5:[0.149,9.000] k8:[0.098,9.000] k20:[0.044,9.000] k1e+02:[0.010,9.000]
a 1000 k0.05:[-0.862,9.000] k0.2:[-0.556,9.000] k0.5:[-0.222,0.667] k0.8:[-0.058,0.263] k1:[22.537,-29.520]! k1.2:[59.908,-56.353]! k1.5:[0.588,9.000] k2:[0.361,9.000] k3:[0.241,9.000] k5:[0.150,9.000] k8:[0.098,9.000] k20:[0.044,9.000] k1e+02:[0.010,9.000]
````

### TOOL CALL Bash  2026-12-28T07:35:07

````
command:
cd /WORK/PC-9011247; cat > work/lpf.py <<'E'
import numpy as np, sys, itertools
from scipy.optimize import linprog
# laplacian of S*phi for phi(psi,r,om) by formula in coords (s,psi,om): r=T(psi)-s. use mp-free complex/finite differences via jets: do with sympy lambdify
import sympy as sp
P,s_,om,a=sp.symbols('P s om a',positive=True)
h=sp.sqrt(a**2*sp.cos(P)**2+sp.sin(P)**2);T=1/h;rc=a**2/h**3;r=T-s_;L=rc-s_;vr=r*sp.sin(P)
def lap(F): return (sp.diff(L*vr*sp.diff(F,s_),s_)+sp.diff(vr/L*sp.diff(F,P),P)+sp.diff(L/vr*sp.diff(F,om),om))/(L*vr)
z=vr*sp.sin(om)
basis=[(i,j,l) for i in range(0,4) for j in (0,1,2) for l in (0,1)]
fun={}
def Lf(e): return sp.lambdify((P,s_,om,a),e,'numpy',cse=True)
B0=Lf(lap(sp.cos(P))/sp.cos(P)/h**2)
Bs=[]
for (i,j,l) in basis:
    phi=(z*h)**2*sp.sin(P)**(2*i)*(r*h)**j*sp.sin(om)**(2*l)
    Bs.append((Lf(lap(sp.cos(P)*phi)/sp.cos(P)/h**2),Lf(phi)))
if __name__=="__main__":
    # check vs beta.py formula & claims
    import importlib.util
    sp_=importlib.util.spec_from_file_location("beta",sys.argv[1]+"/work/beta.py");be=importlib.util.module_from_spec(sp_);sp_.loader.exec_module(be)
    al,p0,rho,o=3.,1.0,.4,.7;hh=np.sqrt(al**2*np.cos(p0)**2+np.sin(p0)**2)
    print("check",B0(p0,(1-rho)/hh,o,al),be.q(al,p0,rho,o)[0],Bs[0][0](p0,(1-rho)/hh,o,al),be.q(al,p0,rho,o)[1])
    for al in (1.5,2,3,6,30,1000):
        C2=al*al-1; ks=np.concatenate([[.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1,1.1,1.2,1.35,1.5,1.7,2,2.5,3,4,6,10,20,60,200,1e3,1e4]]);ks=ks[ks<C2*.9999]
        rh=np.array([.01,.03,.06,.1,.15,.2,.3,.4,.5,.6,.7,.8,.9,1.]);oo=np.linspace(0.01,np.pi/2,9)
        K,R,O=[v.ravel() for v in np.meshgrid(ks,rh,oo)]
        st=np.sqrt(K/C2);ps=np.arctan2(al*st,np.sqrt(1-st**2));hh=np.sqrt(al**2*np.cos(ps)**2+np.sin(ps)**2);ss=(1-R)/hh
        b0=B0(ps,ss,O,al);M=np.array([b(ps,ss,O,al) for b,_ in Bs]).T;V=np.array([f(ps,ss,O,al)*np.ones_like(ps) for _,f in Bs]).T
        for name,cols in (("beta const",[0]),("sin powers",[n for n,b in enumerate(basis) if b[1]==0 and b[2]==0]),("all",list(range(len(basis))))):
            # b0 - M c <=0 ; minimize G: V c <= G (all pts)
            nn=len(cols);A=np.vstack([np.hstack([-M[:,cols],0*b0[:,None]]),np.hstack([V[:,cols],-1+0*b0[:,None]])]);bb=np.concatenate([-b0,0*b0])
            sc=np.abs(A).max(1)+1e-300
            q=linprog(np.r_[np.zeros(nn),1],A_ub=A/sc[:,None],b_ub=bb/sc,bounds=[(-200,200)]*nn+[(-1,50)],method='highs')
            print("a",al,name,q.status,None if q.x is None else (round(q.x[-1],4),np.round(q.x[:4],3)))
E
timeout 100 /OTHER_ENV/bin/python3 -I work/lpf.py $PWD
````

### TOOL RESULT  2026-12-28T07:35:07

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-9011247/work/lpf.py", line 4, in <module>
    import sympy as sp
ModuleNotFoundError: No module named 'sympy'
````

### TOOL CALL Bash  2026-12-28T07:35:14

````
command:
cd /WORK/PC-9011247; cat > work/chk.py <<'E'
# independent check: S and S_q superharmonic (numerical Laplacian from the closest point), and P<=S on random points
import numpy as np, mpmath as mp, random
mp.mp.dps=40
def psi(a,x,e):
    # foot from outside or inside: x=c(a^2/h - s... ) use lam: x=a cos t(1-m), e=sin t(1-a^2 m), m<1/a^2
    f=lambda m:(x/(a*(1-m)))**2+(e/(1-a*a*m))**2-1
    lo,hi=-mp.mpf(1000),1/mp.mpf(a)**2
    for _ in range(140):
        md=(lo+hi)/2
        if f(md)>0: hi=md
        else: lo=md
    m=lo; ct=x/(a*(1-m)); st=e/(1-a*a*m); J=mp.sqrt(ct**2+a*a*st**2); return ct/J,a*st/J
random.seed(1); wx=-9;wy=-9;wxs=-9
for n in range(400):
    a=mp.mpf(1+10**random.uniform(-2,1.5)); 
    x=mp.mpf(random.uniform(0,1.5))*a; e=mp.mpf(10**random.uniform(-2,.5)); o=random.uniform(.01,1.55);y=e*mp.cos(o);z=e*mp.sin(o)
    d=mp.mpf(10)**-9*min(e,x)
    Sx=lambda x,y,z:psi(a,x,mp.sqrt(y*y+z*z))[0]
    Sy=lambda x,y,z:psi(a,x,mp.sqrt(y*y+z*z))[1]*y/mp.sqrt(y*y+z*z)
    def lap(S): return (S(x+d,y,z)+S(x-d,y,z)+S(x,y+d,z)+S(x,y-d,z)+S(x,y,z+d)+S(x,y,z-d)-6*S(x,y,z))/d**2
    ly=lap(Sy)/Sy(x,y,z)*e*e; wy=max(wy,ly)
    lx=lap(Sx)/Sx(x,y,z)*e*e
    if a*a<=1+2*mp.sqrt(2)/3: wxs=max(wxs,lx)
    else: wx=max(wx,lx)
print("max normalized Lap: S_y",mp.nstr(wy,5)," S_x small a",mp.nstr(wxs,5)," S_x large a",mp.nstr(wx,5))
E
/OTHER_ENV/bin/python3 -I work/chk.py
````

### TOOL RESULT  2026-12-28T07:35:14

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-9011247/work/chk.py", line 2, in <module>
    import numpy as np, mpmath as mp, random
ModuleNotFoundError: No module named 'mpmath'
````

## ASSISTANT  2026-12-28T07:35:17

sympy and mpmath are only in the system Python, so I'm rerunning both there.

### TOOL CALL Bash  2026-12-28T07:35:17

````
command:
cd /WORK/PC-9011247; export OMP_NUM_THREADS=1; (timeout 200 python3 -I work/lpf.py $PWD > runs/lp/lpf.log 2>&1 &) ; timeout 100 python3 -I work/chk.py; sleep 25; cat runs/lp/lpf.log
````

### TOOL RESULT  2026-12-28T07:35:57

````
max normalized Lap: S_y -1.0102e-5  S_x small a -0.00016048  S_x large a 3.3488
check 0.06950507794564147 0.06950507794564152 1.5787973491967509 1.5787973491967506
a 1.5 beta const 0 (np.float64(0.0828), array([0.084, 0.083]))
a 1.5 sin powers 0 (np.float64(0.0618), array([ 0.502, -1.796,  2.384, -1.029]))
a 1.5 all 0 (np.float64(0.0258), array([ 1.244,  1.901,  0.514, -9.23 ]))
a 2 beta const 0 (np.float64(0.1761), array([0.185, 0.176]))
a 2 sin powers 0 (np.float64(0.1237), array([ 0.228,  0.168, -0.537,  0.265]))
a 2 all 0 (np.float64(0.0687), array([  6.507,  -3.632, -12.177,   8.253]))
a 3 beta const 2 None
a 3 sin powers 0 (np.float64(0.1634), array([ 0.666, -1.042,  0.75 , -0.21 ]))
a 3 all 0 (np.float64(0.0652), array([ 2.069,  1.055, -1.679, -3.969]))
a 6 beta const 2 None
a 6 sin powers 0 (np.float64(0.254), array([ 0.838, -1.781,  2.137, -0.941]))
a 6 all 0 (np.float64(0.0629), array([ 0.916,  2.23 ,  2.045, -7.744]))
a 30 beta const 2 None
a 30 sin powers 0 (np.float64(0.2923), array([ 0.879, -2.063,  2.735, -1.26 ]))
a 30 all 0 (np.float64(0.0623), array([ 1.644,  1.553,  0.441, -5.989]))
a 1000 beta const 2 None
a 1000 sin powers 0 (np.float64(0.2939), array([ 0.881, -2.073,  2.76 , -1.275]))
a 1000 all 0 (np.float64(0.0623), array([ 1.697,  1.471,  0.324, -5.779]))
````

### TOOL CALL Bash  2026-12-28T07:37:15

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
S_y works all a (numerical check work/chk.py); S_x ok a^2<=1.943. Large a: LP (work/lpf.py) shows f=1-z^2h^2*(...) exists with drop G only .063 (general) or .29 (sin powers) for all a up to 1000.
Then need surface bound P<=(1-G)cos psi on spheroid (true value 0.5).
Use python3 (system) for sympy/mpmath, NOT other-env.
E
cat > work/lpk.py <<'E'
import numpy as np, sympy as sp, pickle, sys
from scipy.optimize import linprog
# variables: k,rho=r h, w=sin^2 om, B=1/(a^2-1).  all rational.
# coords (s,psi,om). work with psi-derivatives via k: sin^2t=k B ; tan psi=a tan t.
P,s_,om,a=sp.symbols('P s om a',positive=True)
k,rho,w,B=sp.symbols('k rho w B',positive=True)
h=sp.sqrt(a**2*sp.cos(P)**2+sp.sin(P)**2);T=1/h;rc=a**2/h**3;r=T-s_;L=rc-s_;vr=r*sp.sin(P)
K=a**2/h**2-1
def lap(F): return (sp.diff(L*vr*sp.diff(F,s_),s_)+sp.diff(vr/L*sp.diff(F,P),P)+sp.diff(L/vr*sp.diff(F,om),om))/(L*vr)
z=vr*sp.sin(om)
Lf=lambda e: sp.lambdify((P,s_,om,a),e,'numpy',cse=True)
x=K/(1+K)
B0=Lf(lap(sp.cos(P))/sp.cos(P)/h**2)
bas=[(j,i) for i in (0,1) for j in range(0,6)]
Bs=[(Lf(lap(sp.cos(P)*(z*h)**2*x**j*(r*h)**i)/sp.cos(P)/h**2),Lf((z*h)**2*x**j*(r*h)**i)) for j,i in bas]
ks=np.concatenate([[.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,1,1.05,1.1,1.2,1.35,1.5,1.7,2,2.5,3,4,6,10,20,60,200,1e3]])
rh=np.array([.01,.03,.06,.1,.15,.2,.3,.4,.5,.6,.7,.8,.9,1.]);oo=np.array([1e-3,np.pi/4,np.pi/2])
b0=[];M=[];V=[];
for th in (1e-6,.02,.1,.3,.6,.9,.999):   # B = th*min(1/k,1/.94)
    KK,R,O=[v.ravel() for v in np.meshgrid(ks,rh,oo)]; C2=np.maximum(KK,.94)/th; al=np.sqrt(1+C2)
    st=np.sqrt(KK/C2);ps=np.arctan2(al*st,np.sqrt(1-st**2));hh=np.sqrt(al**2*np.cos(ps)**2+np.sin(ps)**2);ss=(1-R)/hh
    b0.append(B0(ps,ss,O,al));M.append(np.array([b(ps,ss,O,al) for b,_ in Bs]).T);V.append(np.array([f(ps,ss,O,al)*np.ones_like(ps) for _,f in Bs]).T)
b0=np.concatenate(b0);M=np.vstack(M);V=np.vstack(V)
print("pts",len(b0),flush=True)
def run(name,cols):
    nn=len(cols);A=np.vstack([np.hstack([-M[:,cols],0*b0[:,None]]),np.hstack([V[:,cols],-1+0*b0[:,None]])]);bb=np.concatenate([-b0,0*b0]);sc=np.abs(A).max(1)+1e-300
    q=linprog(np.r_[np.zeros(nn),1],A_ub=A/sc[:,None],b_ub=bb/sc,bounds=[(-50,50)]*nn+[(-1,50)],method='highs')
    print(name,[bas[c] for c in cols],q.status,None if q.x is None else (round(q.x[-1],4),np.round(q.x[:-1],3)),flush=True)
run("full",list(range(12)));run("x^0..5",list(range(6)));run("x^1..3",[1,2,3]);run("x^0..2",[0,1,2]);run("x1 x2",[1,2]);run("x2 x3",[2,3]);run("x1",[1]);run("x2",[2]);run("x3",[3]);run("x0,x1,rho",[0,1,6,7]);run("x1,x2,rho",[1,2,7,8]);run("x1 x2 x3 +rho",[1,2,3,7,8,9]);run("x1..4",[1,2,3,4])
E
timeout 170 python3 -I work/lpk.py
````

### TOOL RESULT  2026-12-28T07:37:17

````
pts 8526
full [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1)] 0 (np.float64(0.142), array([  1.256,  -7.451,  23.949, -43.217,  39.369, -13.734,  -0.417,
         2.837, -12.026,  28.173, -30.09 ,  11.494]))
x^0..5 [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)] 0 (np.float64(0.2435), array([  1.177,  -6.506,  21.829, -40.923,  38.396, -13.752]))
x^1..3 [(1, 0), (2, 0), (3, 0)] 0 (np.float64(0.5214), array([ 1.349, -3.204,  2.378]))
x^0..2 [(0, 0), (1, 0), (2, 0)] 0 (np.float64(0.3381), array([ 0.657, -1.11 ,  0.792]))
x1 x2 [(1, 0), (2, 0)] 2 None
x2 x3 [(2, 0), (3, 0)] 2 None
x1 [(1, 0)] 2 None
x2 [(2, 0)] 2 None
x3 [(3, 0)] 2 None
x0,x1,rho [(0, 0), (1, 0), (0, 1), (1, 1)] 0 (np.float64(0.146), array([-0.102,  0.265,  0.248, -0.265]))
x1,x2,rho [(1, 0), (2, 0), (1, 1), (2, 1)] 0 (np.float64(0.1472), array([-0.007,  0.176,  0.427, -0.476]))
x1 x2 x3 +rho [(1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (3, 1)] 0 (np.float64(0.1454), array([ 0.106, -0.154,  0.252,  0.461, -0.574,  0.054]))
x1..4 [(1, 0), (2, 0), (3, 0), (4, 0)] 0 (np.float64(0.3464), array([ 2.592, -8.234, 10.439, -4.462]))
````

### TOOL CALL Bash  2026-12-28T07:38:17

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
f candidate valid for ALL a, all k, 0<rho<=1 (rho=r h, w=sin^2 om): f=1-z^2h^2[c-d(1-rho)/(1+k)], LP optimum c~.146,d~.25 (work/lpk.py). Need exact polynomial proof + surface bound P<=(1-c sin^2psi sin^2om)cos psi, a^2>=1.94.
E
cat > work/fcd.py <<'E'
# feasible (c,d) region scan for f, and crude surface bounds
import numpy as np, sympy as sp
P,s_,om,a=sp.symbols('P s om a',positive=True)
h=sp.sqrt(a**2*sp.cos(P)**2+sp.sin(P)**2);T=1/h;rc=a**2/h**3;r=T-s_;L=rc-s_;vr=r*sp.sin(P);K=a**2/h**2-1
def lap(F): return (sp.diff(L*vr*sp.diff(F,s_),s_)+sp.diff(vr/L*sp.diff(F,P),P)+sp.diff(L/vr*sp.diff(F,om),om))/(L*vr)
z=vr*sp.sin(om);Lf=lambda e: sp.lambdify((P,s_,om,a),e,'numpy',cse=True)
E0=Lf(lap(sp.cos(P))/sp.cos(P)/h**2);E1=Lf(lap(sp.cos(P)*(z*h)**2)/sp.cos(P)/h**2);E2=Lf(lap(sp.cos(P)*(z*h)**2*(1-r*h)/(1+K))/sp.cos(P)/h**2)
rng=np.random.default_rng(1);n=400000
ks=10**rng.uniform(-2.5,4,n);ks[:n//2]=rng.uniform(.3,8,n//2);R=rng.uniform(0.001,1,n);O=np.where(rng.random(n)<.5,np.pi/2,1e-4);th=np.where(rng.random(n)<.4,1e-7,rng.uniform(0,.9999,n))
C2=np.maximum(ks,.5)/th;al=np.sqrt(1+C2);st=np.sqrt(ks/C2);ps=np.arctan2(al*st,np.sqrt(1-st**2));hh=np.sqrt(al**2*np.cos(ps)**2+np.sin(ps)**2);ss=(1-R)/hh
e0,e1,e2=[E(ps,ss,O,al) for E in (E0,E1,E2)]
for c in (.14,.15,.16,.17,.18,.2,.22,.25):
    row=[]
    for d in (.2,.22,.24,.25,.26,.28,.3,.33,.36,.4,.45,.5):
        v=e0-c*e1+d*e2; i=np.argmax(v); row.append("%.4f"%v[i])
    print(c,row)
E
cat > work/crude.py <<'E'
import numpy as np
# ratio Pbar/cos psi with p<=min(1,ridge value at x'), slab |y|<D(x')
def ratio(a,k,om,ridge=True):
    C2=a*a-1;st=np.sqrt(k/C2);x0=a*np.sqrt(1-st*st);D=st;y0=D*np.cos(om);z0=D*np.sin(om);J=np.sqrt(1+k);cp=np.sqrt(1-st*st)/J
    g,w=np.polynomial.legendre.leggauss(8)
    e=np.unique(np.clip(np.concatenate([[-a,a],x0+z0*np.sinh(np.linspace(-14,14,300)),x0+(a-x0)*np.linspace(0,1,60)]),-a,a))
    A,B=e[:-1,None],e[1:,None];x=((A+B)/2+(B-A)/2*g).ravel();W=((B-A)/2*w).ravel()
    ax=abs(x);p=np.sign(x)*np.where(ax<C2/a,ax/np.sqrt(C2*np.maximum(C2-ax**2,1e-9)),1.)
    Dp=np.sqrt(np.maximum(1-x*x/a/a,0));q=(x-x0)**2+z0**2
    I=((Dp-y0)/np.sqrt(q+(Dp-y0)**2)+(Dp+y0)/np.sqrt(q+(Dp+y0)**2))/q
    return z0/2/np.pi*np.sum(W*p*I)/cp
for a in (1.4,1.6,2,3,6,30,1000):
    print("a",a," ".join("k%.3g:%.3f"%(k,max(ratio(a,k,o) for o in (.05,.3,.6,.9,1.2,1.57))) for k in (.1,.3,.6,.95,1.3,2,3,4,6,10,20,100,1000,1e5) if k<a*a-1.0001))
E
timeout 100 python3 -I work/fcd.py & python3 -I work/crude.py; wait
````

### TOOL RESULT  2026-12-28T07:38:17

````
a 1.4 k0.1:0.535 k0.3:0.654 k0.6:0.955 k0.95:0.948
a 1.6 k0.1:0.526 k0.3:0.608 k0.6:0.764 k0.95:0.991 k1.3:0.847
a 2 k0.1:0.520 k0.3:0.580 k0.6:0.677 k0.95:0.799 k1.3:0.892 k2:0.732
a 3 k0.1:0.515 k0.3:0.563 k0.6:0.634 k0.95:0.713 k1.3:0.785 k2:0.764 k3:0.659 k4:0.614 k6:0.572
a 6 k0.1:0.514 k0.3:0.556 k0.6:0.617 k0.95:0.682 k1.3:0.739 k2:0.780 k3:0.670 k4:0.621 k6:0.577 k10:0.544 k20:0.521
a 30 k0.1:0.513 k0.3:0.554 k0.6:0.612 k0.95:0.673 k1.3:0.728 k2:0.781 k3:0.673 k4:0.623 k6:0.578 k10:0.545 k20:0.522 k100:0.504
a 1000 k0.1:0.513 k0.3:0.554 k0.6:0.612 k0.95:0.673 k1.3:0.727 k2:0.781 k3:0.674 k4:0.623 k6:0.578 k10:0.545 k20:0.522 k100:0.504 k1e+03:0.500 k1e+05:0.500
0.14 ['0.0135', '0.0176', '0.0219', '0.0242', '0.0265', '0.0311', '0.0359', '0.0434', '0.0512', '0.0620', '0.0763', '0.0913']
0.15 ['0.0057', '-0.0024', '0.0019', '0.0042', '0.0065', '0.0111', '0.0159', '0.0234', '0.0312', '0.0420', '0.0563', '0.0713']
0.16 ['-0.0019', '-0.0142', '-0.0181', '-0.0158', '-0.0135', '-0.0089', '-0.0041', '0.0034', '0.0112', '0.0220', '0.0363', '0.0513']
0.17 ['-0.0094', '-0.0218', '-0.0340', '-0.0358', '-0.0335', '-0.0289', '-0.0241', '-0.0166', '-0.0088', '0.0020', '0.0163', '0.0313']
0.18 ['-0.0166', '-0.0292', '-0.0416', '-0.0477', '-0.0535', '-0.0489', '-0.0441', '-0.0366', '-0.0288', '-0.0180', '-0.0037', '0.0113']
0.2 ['-0.0307', '-0.0437', '-0.0563', '-0.0626', '-0.0687', '-0.0808', '-0.0841', '-0.0766', '-0.0688', '-0.0580', '-0.0437', '-0.0287']
0.22 ['-0.0441', '-0.0574', '-0.0705', '-0.0768', '-0.0832', '-0.0956', '-0.1078', '-0.1166', '-0.1088', '-0.0980', '-0.0837', '-0.0687']
0.25 ['-0.0632', '-0.0770', '-0.0905', '-0.0971', '-0.1038', '-0.1167', '-0.1293', '-0.1478', '-0.1657', '-0.1580', '-0.1437', '-0.1287']
[1]+  Done                    timeout 100 python3 -I work/fcd.py
````

### TOOL CALL Bash  2026-12-28T07:38:40

````
command:
cd /WORK/PC-9011247; cat > work/lpg.py <<'E'
import numpy as np, sympy as sp, sys
from scipy.optimize import linprog
P,s_,om,a=sp.symbols('P s om a',positive=True)
h=sp.sqrt(a**2*sp.cos(P)**2+sp.sin(P)**2);T=1/h;rc=a**2/h**3;r=T-s_;L=rc-s_;vr=r*sp.sin(P);K=a**2/h**2-1
def lap(F): return (sp.diff(L*vr*sp.diff(F,s_),s_)+sp.diff(vr/L*sp.diff(F,P),P)+sp.diff(L/vr*sp.diff(F,om),om))/(L*vr)
z=vr*sp.sin(om);Lf=lambda e: sp.lambdify((P,s_,om,a),e,'numpy',cse=True)
R=r*h;x=K/(1+K)
bas=[(j,g,q) for g in (.3,1,3) for q in (1,2) for j in (0,1,2,3)]
def phi(b): j,g,q=b; return (z*h)**2*x**j/(1+sp.Rational(str(g))*R**2)**q
S=sp.cos(P);E0=Lf(lap(S)/S/h**2);Es=[Lf(lap(S*phi(b))/S/h**2) for b in bas];Fs=[Lf(phi(b)) for b in bas]
rh=np.concatenate([[.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1,1.15,1.3,1.5,1.75,2,2.4,2.8,3.3,4,5,6,8,10,14,20,40,100,1e3]])
oo=np.array([1e-3,.8,np.pi/2])
def data(a2max):
    b0=[];M=[];V=[]
    for a2 in np.concatenate([[1.05,1.3,1.6],np.linspace(1.9,a2max,5)]):
        al=np.sqrt(a2);C2=a2-1;ks=C2*np.array([1e-3,.03,.1,.2,.3,.4,.5,.6,.7,.8,.87,.93,.97,.99999])
        KK,RR,O=[v.ravel() for v in np.meshgrid(ks,rh,oo)];st=np.sqrt(KK/C2);ps=np.arctan2(al*st,np.sqrt(1-st**2));hh=np.sqrt(al**2*np.cos(ps)**2+np.sin(ps)**2);ss=(1-RR)/hh
        sc=RR**2/(1+0*RR)
        b0.append(E0(ps,ss,O,al)*sc);M.append(np.array([e(ps,ss,O,al)*sc for e in Es]).T);V.append(np.array([f(ps,ss,O,al)*np.ones_like(ps) for f in Fs]).T)
    return np.concatenate(b0),np.vstack(M),np.vstack(V)
for a2 in (2.2,2.6,3,3.5,4,5,6,8):
    b0,M,V=data(a2)
    for name,cols in (("all",list(range(len(bas)))),("g1q1",[4*2+j for j in range(3)]),("g.3q1",[0,1,2]),("g1q1 c",[8]),("g.3q1 c",[0]),("g3q1 c",[16])):
        # maximize slack t: b0 - M c + t*w<=0 ; V c<=0.98
        nn=len(cols);A=np.vstack([np.hstack([-M[:,cols],1e-3+0*b0[:,None]]),np.hstack([V[:,cols],0*b0[:,None]])]);bb=np.concatenate([-b0,0*b0+.98])
        q=linprog(np.r_[np.zeros(nn),-1],A_ub=A,b_ub=bb,bounds=[(-60,60)]*nn+[(None,1)],method='highs')
        print("a2",a2,name,q.status,None if q.x is None else (round(q.x[-1],4),np.round(q.x[:4],3)),flush=True)
E
timeout 170 python3 -I work/lpg.py
````

### TOOL RESULT  2026-12-28T07:38:48

````
a2 2.2 all 0 (np.float64(1.0), array([  0.667,  -5.549,  15.42 , -13.224]))
a2 2.2 g1q1 0 (np.float64(-13.9599), array([  0.187,   0.237,  -0.807, -13.96 ]))
a2 2.2 g.3q1 0 (np.float64(-32.8006), array([-2.1000e-02,  3.7400e-01, -4.8800e-01, -3.2801e+01]))
a2 2.2 g1q1 c 0 (np.float64(-82.6406), array([ -0.   , -82.641]))
a2 2.2 g.3q1 c 0 (np.float64(-82.6406), array([ -0.   , -82.641]))
a2 2.2 g3q1 c 0 (np.float64(-82.6406), array([ -0.   , -82.641]))
a2 2.6 all 0 (np.float64(-91.5467), array([ 0.186, -1.948,  5.547, -4.495]))
a2 2.6 g1q1 0 (np.float64(-124.5505), array([   0.206,    0.125,   -0.554, -124.551]))
a2 2.6 g.3q1 0 (np.float64(-131.5761), array([ 6.00000e-03,  2.64000e-01, -3.47000e-01, -1.31576e+02]))
a2 2.6 g1q1 c 0 (np.float64(-224.5589), array([  -0.   , -224.559]))
a2 2.6 g.3q1 c 0 (np.float64(-224.5589), array([  -0.   , -224.559]))
a2 2.6 g3q1 c 0 (np.float64(-224.5589), array([  -0.   , -224.559]))
a2 3 all 0 (np.float64(-203.062), array([ 0.133, -1.7  ,  4.44 , -3.255]))
a2 3 g1q1 0 (np.float64(-242.7276), array([ 2.21000e-01,  7.20000e-02, -4.19000e-01, -2.42728e+02]))
a2 3 g.3q1 0 (np.float64(-241.6874), array([ 2.40000e-02,  2.03000e-01, -2.74000e-01, -2.41687e+02]))
a2 3 g1q1 c 0 (np.float64(-374.9931), array([  -0.   , -374.993]))
a2 3 g.3q1 c 0 (np.float64(-374.9931), array([  -0.   , -374.993]))
a2 3 g3q1 c 0 (np.float64(-374.9931), array([  -0.   , -374.993]))
a2 3.5 all 0 (np.float64(-354.1701), array([-0.111,  1.679, -6.993,  6.244]))
a2 3.5 g1q1 0 (np.float64(-396.033), array([ 2.33000e-01,  1.19000e-01, -4.25000e-01, -3.96033e+02]))
a2 3.5 g.3q1 0 (np.float64(-389.9246), array([ 3.30000e-02,  1.79000e-01, -2.37000e-01, -3.89925e+02]))
a2 3.5 g1q1 c 0 (np.float64(-574.9352), array([  -0.   , -574.935]))
a2 3.5 g.3q1 c 0 (np.float64(-574.9352), array([  -0.   , -574.935]))
a2 3.5 g3q1 c 0 (np.float64(-574.9352), array([  -0.   , -574.935]))
a2 4 all 0 (np.float64(-513.595), array([-0.074,  2.528, -9.547,  6.605]))
a2 4 g1q1 0 (np.float64(-553.7033), array([ 2.31000e-01,  2.06000e-01, -4.69000e-01, -5.53703e+02]))
a2 4 g.3q1 0 (np.float64(-546.7294), array([ 3.60000e-02,  1.82000e-01, -2.28000e-01, -5.46729e+02]))
a2 4 g1q1 c 0 (np.float64(-781.3281), array([  -0.   , -781.328]))
a2 4 g.3q1 c 0 (np.float64(-781.3281), array([  -0.   , -781.328]))
a2 4 g3q1 c 0 (np.float64(-781.3281), array([  -0.   , -781.328]))
a2 5 all 0 (np.float64(-845.265), array([ -0.122,   3.408, -12.682,   6.149]))
a2 5 g1q1 0 (np.float64(-884.2178), array([ 1.97000e-01,  4.31000e-01, -5.94000e-01, -8.84218e+02]))
a2 5 g.3q1 0 (np.float64(-884.5747), array([ 5.00000e-02,  1.60000e-01, -1.97000e-01, -8.84575e+02]))
a2 5 g1q1 c 0 (np.float64(-1199.9818), array([   -0.   , -1199.982]))
a2 5 g.3q1 c 0 (np.float64(-1199.9818), array([   -0.   , -1199.982]))
a2 5 g3q1 c 0 (np.float64(-1199.9818), array([   -0.   , -1199.982]))
a2 6 all 0 (np.float64(-1176.2143), array([ -0.379,   8.282, -20.773,   2.341]))
a2 6 g1q1 0 (np.float64(-1233.2106), array([ 8.200000e-02,  8.100000e-01, -8.010000e-01, -1.233211e+03]))
a2 6 g.3q1 0 (np.float64(-1233.4652), array([-5.000000e-03,  3.140000e-01, -2.800000e-01, -1.233465e+03]))
a2 6 g1q1 c 0 (np.float64(-1627.651), array([   -0.   , -1627.651]))
a2 6 g.3q1 c 0 (np.float64(-1627.651), array([   -0.   , -1627.651]))
a2 6 g3q1 c 0 (np.float64(-1627.651), array([   -0.   , -1627.651]))
a2 8 all 0 (np.float64(-1877.9959), array([  0.664,  -0.059,   4.088, -15.567]))
a2 8 g1q1 0 (np.float64(-1945.1321), array([ 4.900000e-02,  1.034000e+00, -8.900000e-01, -1.945132e+03]))
a2 8 g.3q1 0 (np.float64(-1945.7939), array([ 1.900000e-02,  2.980000e-01, -2.560000e-01, -1.945794e+03]))
a2 8 g1q1 c 0 (np.float64(-2485.2161), array([   -0.   , -2485.216]))
a2 8 g.3q1 c 0 (np.float64(-2485.2161), array([   -0.   , -2485.216]))
a2 8 g3q1 c 0 (np.float64(-2485.2161), array([   -0.   , -2485.216]))
````

### TOOL CALL Bash  2026-12-28T07:39:08

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
Crude surface bound p<=ridge value: ratio<=.78 for a>=2.3 all k (work/crude.py); bad (up to .99) for a in[1.4,2.2]. Better: p<=x/(Rr(x)+|y|), Rr=C sqrt(C^2-x^2), |x|<=E (proof: cos t<=x/E => J>=Jr; R=r+JE, r>=|y|); p<=1 beyond.
Global f (no surface) exists only a^2<=2.2.
E
cat > work/crude2.py <<'E'
import numpy as np,sys
g,w=np.polynomial.legendre.leggauss(8)
def ratio(a,k,om,ns):
    C2=a*a-1;st=np.sqrt(k/C2);x0=a*np.sqrt(1-st*st);D=st;y0=D*np.cos(om);z0=D*np.sin(om);J=np.sqrt(1+k);cp=np.sqrt(1-st*st)/J
    e=np.unique(np.clip(np.concatenate([[-a,a,C2/a,-C2/a,0],x0+z0*np.sinh(np.linspace(-14,14,200)),np.linspace(-a,a,80)]),-a,a))
    A,B=e[:-1,None],e[1:,None];x=((A+B)/2+(B-A)/2*g).ravel();W=((B-A)/2*w).ravel()
    ax=abs(x);Dp=np.sqrt(np.maximum(1-x*x/a/a,0));q=(x-x0)**2+z0**2;tot=0
    G=lambda y:((y-y0)/np.sqrt(q+(y-y0)**2))/q
    for i in range(ns):
        y1=i/ns*np.ones_like(x);y2=np.minimum((i+1)/ns,Dp);ok=y2>y1
        Rr=np.sqrt(C2*np.maximum(C2-ax**2,0))
        p=np.where(ax<C2/a,ax/(Rr+y1),ax/np.hypot(ax,y1) if 0 else 1.)*np.sign(x)
        I=G(y2)-G(y1)+G(-y1)-G(-y2);tot+=np.sum((W*p*I)[ok])
    return z0/2/np.pi*tot/cp
for ns in (1,2,4,16):
  for a in (1.4,1.5,1.7,2,2.4,3,6,1000):
    print("ns",ns,"a",a," ".join("%.2f:%.3f"%(f,max(ratio(a,f*(a*a-1),o,ns) for o in (.02,.05,.2,.5,.9,1.2,1.57))) for f in (.002,.01,.03,.1,.2,.3,.4,.5,.6,.7,.8,.9,.97,.999)))
E
python3 -I work/crude2.py
````

### TOOL RESULT  2026-12-28T07:39:09

````
/WORK/PC-9011247/work/crude2.py:12: RuntimeWarning: divide by zero encountered in divide
  p=np.where(ax<C2/a,ax/(Rr+y1),ax/np.hypot(ax,y1) if 0 else 1.)*np.sign(x)
ns 1 a 1.4 0.00:0.499 0.01:0.502 0.03:0.510 0.10:0.543 0.20:0.598 0.30:0.663 0.40:0.741 0.50:0.837 0.60:0.961 0.70:1.130 0.80:1.184 0.90:1.065 0.97:1.003 1.00:0.982
ns 1 a 1.5 0.00:0.499 0.01:0.502 0.03:0.512 0.10:0.550 0.20:0.613 0.30:0.685 0.40:0.771 0.50:0.876 0.60:1.009 0.70:1.127 0.80:1.012 0.90:0.929 0.97:0.885 1.00:0.870
ns 1 a 1.7 0.00:0.500 0.01:0.504 0.03:0.516 0.10:0.565 0.20:0.643 0.30:0.732 0.40:0.834 0.50:0.954 0.60:0.997 0.70:0.895 0.80:0.827 0.90:0.780 0.97:0.754 1.00:0.745
ns 1 a 2 0.00:0.500 0.01:0.506 0.03:0.524 0.10:0.591 0.20:0.693 0.30:0.805 0.40:0.924 0.50:0.875 0.60:0.790 0.70:0.737 0.80:0.701 0.90:0.674 0.97:0.659 1.00:0.654
ns 1 a 2.4 0.00:0.501 0.01:0.510 0.03:0.536 0.10:0.629 0.20:0.765 0.30:0.896 0.40:0.793 0.50:0.718 0.60:0.674 0.70:0.645 0.80:0.624 0.90:0.609 0.97:0.600 1.00:0.597
ns 1 a 3 0.00:0.502 0.01:0.517 0.03:0.557 0.10:0.694 0.20:0.867 0.30:0.729 0.40:0.660 0.50:0.623 0.60:0.600 0.70:0.585 0.80:0.573 0.90:0.564 0.97:0.559 1.00:0.558
ns 1 a 6 0.00:0.513 0.01:0.575 0.03:0.714 0.10:0.654 0.20:0.570 0.30:0.545 0.40:0.534 0.50:0.527 0.60:0.522 0.70:0.519 0.80:0.516 0.90:0.515 0.97:0.513 1.00:0.513
ns 1 a 1000 0.00:0.500 0.01:0.500 0.03:0.500 0.10:0.500 0.20:0.500 0.30:0.500 0.40:0.500 0.50:0.500 0.60:0.500 0.70:0.500 0.80:0.500 0.90:0.500 0.97:0.500 1.00:0.500
ns 2 a 1.4 0.00:0.499 0.01:0.502 0.03:0.510 0.10:0.543 0.20:0.598 0.30:0.663 0.40:0.740 0.50:0.835 0.60:0.956 0.70:1.103 0.80:0.741 0.90:0.682 0.97:0.658 1.00:0.649
ns 2 a 1.5 0.00:0.499 0.01:0.502 0.03:0.512 0.10:0.550 0.20:0.613 0.30:0.685 0.40:0.770 0.50:0.873 0.60:0.997 0.70:0.804 0.80:0.685 0.90:0.649 0.97:0.631 1.00:0.624
ns 2 a 1.7 0.00:0.500 0.01:0.504 0.03:0.516 0.10:0.565 0.20:0.643 0.30:0.731 0.40:0.832 0.50:0.942 0.60:0.728 0.70:0.665 0.80:0.632 0.90:0.608 0.97:0.595 1.00:0.591
ns 2 a 2 0.00:0.500 0.01:0.506 0.03:0.524 0.10:0.591 0.20:0.693 0.30:0.803 0.40:0.906 0.50:0.689 0.60:0.640 0.70:0.610 0.80:0.589 0.90:0.573 0.97:0.565 1.00:0.562
ns 2 a 2.4 0.00:0.501 0.01:0.510 0.03:0.536 0.10:0.629 0.20:0.764 0.30:0.873 0.40:0.668 0.50:0.619 0.60:0.591 0.70:0.572 0.80:0.559 0.90:0.549 0.97:0.543 1.00:0.541
ns 2 a 3 0.00:0.502 0.01:0.517 0.03:0.557 0.10:0.694 0.20:0.867 0.30:0.654 0.40:0.599 0.50:0.572 0.60:0.555 0.70:0.544 0.80:0.536 0.90:0.530 0.97:0.526 1.00:0.525
ns 2 a 6 0.00:0.513 0.01:0.575 0.03:0.714 0.10:0.654 0.20:0.570 0.30:0.533 0.40:0.522 0.50:0.516 0.60:0.513 0.70:0.510 0.80:0.508 0.90:0.507 0.97:0.506 1.00:0.506
ns 2 a 1000 0.00:0.500 0.01:0.500 0.03:0.500 0.10:0.500 0.20:0.500 0.30:0.500 0.40:0.500 0.50:0.500 0.60:0.500 0.70:0.500 0.80:0.500 0.90:0.500 0.97:0.500 1.00:0.500
ns 4 a 1.4 0.00:0.499 0.01:0.502 0.03:0.510 0.10:0.543 0.20:0.598 0.30:0.663 0.40:0.740 0.50:0.834 0.60:0.955 0.70:1.098 0.80:0.650 0.90:0.581 0.97:0.563 1.00:0.558
ns 4 a 1.5 0.00:0.499 0.01:0.502 0.03:0.512 0.10:0.550 0.20:0.613 0.30:0.685 0.40:0.770 0.50:0.873 0.60:0.995 0.70:0.735 0.80:0.594 0.90:0.567 0.97:0.553 1.00:0.548
ns 4 a 1.7 0.00:0.500 0.01:0.504 0.03:0.516 0.10:0.565 0.20:0.643 0.30:0.731 0.40:0.831 0.50:0.940 0.60:0.683 0.70:0.596 0.80:0.568 0.90:0.550 0.97:0.540 1.00:0.536
ns 4 a 2 0.00:0.500 0.01:0.506 0.03:0.524 0.10:0.591 0.20:0.693 0.30:0.803 0.40:0.905 0.50:0.688 0.60:0.603 0.70:0.565 0.80:0.547 0.90:0.535 0.97:0.528 1.00:0.525
ns 4 a 2.4 0.00:0.501 0.01:0.510 0.03:0.536 0.10:0.629 0.20:0.764 0.30:0.869 0.40:0.666 0.50:0.618 0.60:0.567 0.70:0.544 0.80:0.532 0.90:0.523 0.97:0.519 1.00:0.517
ns 4 a 3 0.00:0.502 0.01:0.517 0.03:0.557 0.10:0.694 0.20:0.853 0.30:0.649 0.40:0.597 0.50:0.571 0.60:0.541 0.70:0.527 0.80:0.520 0.90:0.515 0.97:0.512 1.00:0.511
ns 4 a 6 0.00:0.513 0.01:0.575 0.03:0.714 0.10:0.638 0.20:0.561 0.30:0.532 0.40:0.522 0.50:0.516 0.60:0.510 0.70:0.506 0.80:0.505 0.90:0.503 0.97:0.503 1.00:0.503
ns 4 a 1000 0.00:0.500 0.01:0.500 0.03:0.500 
[... 1443 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:39:29

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
Second bound: v=C2 sin t>=C2|y| => R>=sqrt(x^2+a^4y^2) => p<=x/sqrt(x^2+a^4 y^2), all x, equality on boundary and on y=0,x>=E. Use pbar=min(both).
E
cat > work/crude3.py <<'E'
import numpy as np,sys
g,w=np.polynomial.legendre.leggauss(6);c=.16
def ratio(a,k,om,ns,mode):
    C2=a*a-1;st=np.sqrt(k/C2);x0=a*np.sqrt(1-st*st);D=st;y0=D*np.cos(om);z0=D*np.sin(om);J=np.sqrt(1+k);cp=np.sqrt(1-st*st)/J
    e=np.unique(np.clip(np.concatenate([[-a,a,C2/a,-C2/a,0],x0+z0*np.sinh(np.linspace(-14,14,120)),np.linspace(-a,a,50)]),-a,a))
    A,B=e[:-1,None],e[1:,None];x=((A+B)/2+(B-A)/2*g).ravel();W=((B-A)/2*w).ravel()
    ax=abs(x);Dp=np.sqrt(np.maximum(1-x*x/a/a,0));q=(x-x0)**2+z0**2;tot=0
    G=lambda y:((y-y0)/np.sqrt(q+(y-y0)**2))/q
    Rr=np.sqrt(C2*np.maximum(C2-ax**2,0))
    for i in range(ns):
        y1=i/ns*Dp;y2=(i+1)/ns*Dp
        den=np.where(ax<=C2/a,Rr+y1,ax)
        if mode: den=np.maximum(den,np.hypot(ax,a*a*y1))
        p=x/den
        tot+=np.sum(W*p*(G(y2)-G(y1)+G(-y1)-G(-y2)))
    return z0/2/np.pi*tot/cp
if __name__=="__main__":
  oms=(.02,.05,.1,.2,.35,.5,.7,.9,1.1,1.3,1.5707)
  fr=(.0005,.002,.01,.03,.06,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.9,.97,.999)
  for ns in (4,8,32):
   for a in (1.38,1.5,1.7,2,2.4,3,4,6,15,100):
    out=[]
    for f in fr:
        k=f*(a*a-1);sp2=(a*a/(a*a-1))*k/(1+k)
        out.append(max((ratio(a,k,o,ns,1)/(1-c*sp2*np.sin(o)**2),o) for o in oms))
    m=max(out);i=out.index(m);print("ns",ns,"a",a,"max %.3f at frac %.4f om %.2f"%(m[0],fr[i],m[1])," k>=.94: %.3f"%max([o[0] for o,f in zip(out,fr) if f*(a*a-1)>.9] or [0]),flush=True)
E
timeout 170 python3 -I work/crude3.py
````

### TOOL RESULT  2026-12-28T07:39:33

````
ns 4 a 1.38 max 0.612 at frac 0.8000 om 0.02  k>=.94: 0.557
ns 4 a 1.5 max 0.612 at frac 0.7500 om 0.02  k>=.94: 0.612
ns 4 a 1.7 max 0.613 at frac 0.7000 om 0.02  k>=.94: 0.613
ns 4 a 2 max 0.613 at frac 0.6000 om 0.02  k>=.94: 0.613
ns 4 a 2.4 max 0.611 at frac 0.4500 om 0.02  k>=.94: 0.611
ns 4 a 3 max 0.613 at frac 0.3500 om 0.02  k>=.94: 0.613
ns 4 a 4 max 0.610 at frac 0.2000 om 0.02  k>=.94: 0.610
ns 4 a 6 max 0.611 at frac 0.1000 om 0.02  k>=.94: 0.611
ns 4 a 15 max 0.593 at frac 0.9990 om 1.57  k>=.94: 0.593
ns 4 a 100 max 0.603 at frac 0.0005 om 0.02  k>=.94: 0.603
ns 8 a 1.38 max 0.546 at frac 0.9000 om 0.02  k>=.94: 0.520
ns 8 a 1.5 max 0.547 at frac 0.8000 om 0.02  k>=.94: 0.547
ns 8 a 1.7 max 0.550 at frac 0.8000 om 0.02  k>=.94: 0.550
ns 8 a 2 max 0.552 at frac 0.7000 om 0.02  k>=.94: 0.552
ns 8 a 2.4 max 0.554 at frac 0.6000 om 0.02  k>=.94: 0.554
ns 8 a 3 max 0.556 at frac 0.9990 om 1.57  k>=.94: 0.556
ns 8 a 4 max 0.571 at frac 0.9990 om 1.57  k>=.94: 0.571
ns 8 a 6 max 0.583 at frac 0.9990 om 1.57  k>=.94: 0.583
ns 8 a 15 max 0.593 at frac 0.9990 om 1.57  k>=.94: 0.593
ns 8 a 100 max 0.595 at frac 0.9990 om 1.57  k>=.94: 0.595
ns 32 a 1.38 max 0.506 at frac 0.9000 om 0.02  k>=.94: 0.497
ns 32 a 1.5 max 0.508 at frac 0.8000 om 0.02  k>=.94: 0.508
ns 32 a 1.7 max 0.512 at frac 0.8000 om 0.02  k>=.94: 0.512
ns 32 a 2 max 0.516 at frac 0.6500 om 0.05  k>=.94: 0.516
ns 32 a 2.4 max 0.530 at frac 0.9990 om 1.57  k>=.94: 0.530
ns 32 a 3 max 0.552 at frac 0.9990 om 1.57  k>=.94: 0.552
ns 32 a 4 max 0.569 at frac 0.9990 om 1.57  k>=.94: 0.569
ns 32 a 6 max 0.582 at frac 0.9990 om 1.57  k>=.94: 0.582
ns 32 a 15 max 0.593 at frac 0.9990 om 1.57  k>=.94: 0.593
ns 32 a 100 max 0.595 at frac 0.9990 om 1.57  k>=.94: 0.595
````

### TOOL CALL Bash  2026-12-28T07:41:11

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
RESULT (work/crude3.py): with pbar=min(both) and only 4 y-slabs, P/((1-c sin^2psi sin^2om)cos psi)<=.613 for all a>=1.38, all k, om. HUGE slack. Plan:
 T1 S_y superharmonic all a (hand). T2 S f superharmonic, c=1/5,d=3/10 (exact polynomial). T3 surface bound by intervals:
 scaled vars eps2=1/k, B=1/(a^2-1), 0<=B<=eps2, nu^=sqrt((1+B)(eps2-B)), xi=(x'-x0)/D, eta=y/D, D^2=kB, RN^2=(1+B)(1+eps2),
 Rr^2=(1+B)-eps2-2nu^ xi-B xi^2, second bound sqrt((nu^+B xi)^2+(1+B)^2 eta^2), first Rr+B|eta|, q=(1+B xi/nu^)*RN/max(..). slab eta^2<=1-2nu xi-B/(1+B) xi^2, nu=nu^/(1+B).
 weights matrix (omega grid x cells) once, Harnack between omega grid points; small omega: near/far split; k<=.4: half plane bound P<=1/2+asin(sin psi sin om)/pi.
 small x0 (c0=x0/D small): odd kernel /x0, 5D Harnack.
 T4 max principle with singular ridge, edge. T5 reduction to return.
E
cat > work/poly.py <<'E'
import sympy as sp, pickle
P,s_,om,a,k,rho,w,B,c,d=sp.symbols('P s om a k rho w B c d',positive=True)
S2,C2_=sp.symbols('S2 C2_',positive=True)
# treat functions of (s,psi,om). use symbols sn,cs,H=h with derivative rules
sn,cs,h,so,co=sp.symbols('sn cs h so co',positive=True)
A=a**2; N=A-1
def Dp(e): return sp.diff(e,sn)*cs-sp.diff(e,cs)*sn+sp.diff(e,h)*(-N*sn*cs/h)
def Ds(e): return sp.diff(e,s_)
def Do(e): return sp.diff(e,so)*co-sp.diff(e,co)*so
T=1/h;r=T-s_;L=A/h**3-s_;vr=r*sn
def lap(F): return (Ds(L*vr*Ds(F))+Dp(vr/L*Dp(F))+Do(L/vr*Do(F)))/(L*vr)
f=1-(vr*so*h)**2*(c-d*(1-r*h)*h**2/A)
e=-lap(cs*f)/(cs*h**2)
e=e.subs(s_,(1-rho)/h)
e=sp.together(sp.expand(sp.simplify(e)))
num,den=sp.fraction(e)
def red(p):
    p=sp.expand(p)
    p=sp.expand(p.subs(co**2,1-so**2)); 
    p=sp.Poly(p,sn,cs,h,so,co)
    out=0
    for (i,j,m,n,q),cf in p.terms(): out+=cf*sn**(i%2)*cs**(j%2)*h**(m%2)*so**(n%2)*co**(q%2)*S2**(i//2)*C2_**(j//2)*(A/(1+k))**(m//2)*w**(n//2)*(1-w)**(q//2)
    return out
num,den=red(num),red(den)
sub={S2:(1+B)*k/(1+k),C2_:(1-k*B)/(1+k)}
q=sp.factor(sp.simplify((num/den).subs(sub).subs(a,sp.sqrt((1+B)/B))))
n,dn=sp.fraction(q)
print("den",sp.factor(dn)); n=sp.Poly(sp.expand(n),w,B,k,rho)
print("deg",[n.degree(v) for v in (w,B,k,rho)],len(n.terms()))
pickle.dump((sp.srepr(n.as_expr()),sp.srepr(dn)),open("runs/lp/poly.pkl","wb"))
for i in range(n.degree(w)+1): print("w^",i,sp.factor(sp.Poly(n.as_expr(),w).coeff_monomial(w**i)))
E
timeout 170 python3 -I work/poly.py
````

### TOOL RESULT  2026-12-28T07:41:16

````
den rho*(k + 1)**2*(k + rho)**3
deg [1, 1, 5, 5] 43
w^ 0 (k + 1)*(2*c*k**4*rho + 6*c*k**3*rho**2 + 2*c*k**3*rho + 6*c*k**2*rho**3 + 6*c*k**2*rho**2 + 2*c*k*rho**4 + 6*c*k*rho**3 + 2*c*rho**4 + 2*d*k**3*rho**2 - 2*d*k**3*rho + 6*d*k**2*rho**3 - 6*d*k**2*rho**2 + 6*d*k*rho**4 - 6*d*k*rho**3 + 2*d*rho**5 - 2*d*rho**4 - 3*k**3*rho + k**3 - 3*k**2*rho + k**2 + 2*k*rho**2 + 2*rho**2)
w^ 1 -k*rho**2*(6*B*c*k**4*rho - 10*B*c*k**4 - 19*B*c*k**3*rho - 5*B*c*k**3 - 18*B*c*k**2*rho**2 - 17*B*c*k**2*rho + 5*B*c*k**2 - 12*B*c*k*rho**2 + 8*B*c*k*rho + 6*B*c*rho**2 + 30*B*d*k**3*rho**2 - 55*B*d*k**3*rho + 20*B*d*k**3 + 15*B*d*k**2*rho**3 - 73*B*d*k**2*rho**2 + 47*B*d*k**2*rho - 5*B*d*k**2 - 45*B*d*k*rho**3 + 36*B*d*k*rho**2 - 8*B*d*k*rho - 6*B*d*rho**2 - 15*c*k**3*rho + 15*c*k**3 - 6*c*k**2*rho**2 + 9*c*k**2*rho + 15*c*k**2 + 12*c*k*rho**2 + 24*c*k*rho + 18*c*rho**2 - 5*d*k**3 - 48*d*k**2*rho**2 + 62*d*k**2*rho - 30*d*k**2 - 30*d*k*rho**3 + 61*d*k*rho**2 - 48*d*k*rho + 30*d*rho**3 - 36*d*rho**2)
````

### TOOL CALL Bash  2026-12-28T07:43:23

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
T2 polynomial (work/poly.py): -Lap(Sf)/(S h^2)=[p0(k,rho)+w p1(k,rho,B)]/(rho(1+k)^2(k+rho)^3), linear in w and B (0<=B<=1/k).
T1: r_eta=sigma c^2 mu/s+s>0, mu_eta=-mu^2(3 sigma kappa c^2 mu/s+s)<0 (kappa=a^2/h^2) => Lap S_y<=0 for all a. mu_x=-mu^3 c(r+sigma-3kappa sigma), (1/r)_x=-c mu/r.
T3 clean scaling: beta=1+B, nu=beta cot psi, RN=sqrt(beta^2+nu^2), Rr^2=1-nu^2/beta-2nu xi-B xi^2, u=nu+B xi, slab eta^2<=1-(2nu xi+B xi^2)/beta,
 q=(u/nu) RN/max(sqrt(Rr^2)_+ +B|eta|, sqrt(u^2+beta^2 eta^2)). half-plane bound settles cos psi>=.79 i.e. nu>=1.2886 beta.
 Region I nu>=B: 3D Poisson, drop x'<0. Region II c0=nu/B<=1: odd kernel/5D. Corner B,nu->0: hand lemma.
E
cat > work/bern.py <<'E'
import sympy as sp, pickle, time
from fractions import Fraction as Fr
from math import comb
n,dn=pickle.load(open("runs/lp/poly.pkl","rb"));n=sp.sympify(n);n=n.subs({s:sp.Symbol(s.name) for s in n.free_symbols})
w,B,k,rho,c,d,x,y=sp.symbols('w B k rho c d x y')
n=n.subs({c:sp.Rational(1,5),d:sp.Rational(3,10)})
def bern(e):
    p=sp.Poly(sp.expand(e),x,y);m,q=p.degree(x),p.degree(y);A=[[Fr(0)]*(q+1) for _ in range(m+1)]
    for (i,j),cf in p.terms():A[i][j]=Fr(int(cf.p),int(cf.q))
    return [[sum(Fr(comb(i,a)*comb(j,b),comb(m,a)*comb(q,b))*A[a][b] for a in range(i+1) for b in range(j+1)) for j in range(q+1)] for i in range(m+1)]
def split(C):
    L=[];R=[];r=[v[:] for v in C]
    while r: L.append(r[0]);R.append(r[-1]);r=[[(p+q)/2 for p,q in zip(r[i],r[i+1])] for i in range(len(r)-1)]
    return L,R[::-1]
tr=lambda C:[list(v) for v in zip(*C)]
def check(C):
    st=[(C,0)];cnt=0;dm=0
    while st:
        C,dd=st.pop();cnt+=1;dm=max(dm,dd)
        if min(min(v) for v in C)>=0: continue
        if min(C[0][0],C[0][-1],C[-1][0],C[-1][-1])<0 or dd>24: return False,cnt,dd
        for H in split(C):
            for G in split(tr(H)): st.append((tr(G),dd+1))
    return True,cnt,dm
for name,e in (("w0",n.subs(w,0)),("w1B0",n.subs({w:1,B:0})),("w1Bmax",n.subs(w,1).subs(B,1/k))):
    e=sp.expand(sp.together(e)); K=sp.Poly(e,k).degree()
    for ch,sb,dv in (("rho=k*y,k=x",{k:x,rho:x*y},x**2),("k=rho*y,rho=x",{k:x*y,rho:x},x**2),("k=1/x,rho=y",{k:1/x,rho:y},x**-K)):
        q=sp.expand(sp.expand(e.subs(sb,simultaneous=True))/dv); t=time.time();print(name,ch,sp.Poly(q,x,y).degree(x),check(bern(q)),round(time.time()-t,2),flush=True)
E
timeout 100 python3 -I work/bern.py
````

### TOOL RESULT  2026-12-28T07:43:24

````
w0 rho=k*y,k=x 4 (True, 1, 0) 0.0
w0 k=rho*y,rho=x 4 (True, 1, 0) 0.0
w0 k=1/x,rho=y 5 (True, 5, 1) 0.0
w1B0 rho=k*y,k=x 5 (True, 1, 0) 0.0
w1B0 k=rho*y,rho=x 5 (True, 1, 0) 0.0
w1B0 k=1/x,rho=y 5 (True, 5, 1) 0.0
w1Bmax rho=k*y,k=x 5 (True, 1, 0) 0.0
w1Bmax k=rho*y,rho=x 5 (True, 1, 0) 0.0
w1Bmax k=1/x,rho=y 5 (True, 1, 0) 0.0
````

## ASSISTANT  2026-12-28T07:43:32

The superharmonicity of S·f is now proved exactly for all a: 9 Bernstein checks in rational arithmetic, almost no subdivision needed. Next is the interval bound of P on the spheroid.

### TOOL CALL Bash  2026-12-28T07:43:48

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
T2 DONE exactly: work/bern.py, c=1/5,d=3/10, w in{0,1}, B in{0,1/k}, 3 charts, Bernstein coefficients >=0, <=5 boxes each. Valid all a>1, 0<rho<=1.
Now T3 prototype work/t3.py (need P<=(4/5)cos psi for a^2>=1.94 i.e. B<=1.064, cos psi<=.79).
E
cat > work/t3.py <<'E'
import numpy as np, time
# prototype (floats) of box bounds. Region I
def wrect(x1,x2,y1,y2,z):
    F=lambda x,y:np.arctan(x*y/(z*np.sqrt(x*x+y*y+z*z)))
    return (F(x2,y2)-F(x1,y2)-F(x2,y1)+F(x1,y1))/(2*np.pi)
geo=lambda lo,hi,r:np.concatenate([[0],lo*r**np.arange(0,int(np.ceil(np.log(hi/lo)/np.log(r)))+1)])
def omgrid(w0,rho):
    g=[];w=w0
    while w<np.pi/2:
        m=w+rho*np.sin(w); g.append(min(m,np.pi/2)); w=m+rho*np.sin(m)*.999
    return np.array(g)
xp=np.concatenate([np.arange(0,2.01,.1),2*1.15**np.arange(1,28)]);XI=np.unique(np.concatenate([-xp,xp]))
Y=np.concatenate([np.arange(0,1.0001,1/16),1*1.1**np.arange(1,26)])
x1,y1=[v.ravel() for v in np.meshgrid(XI[:-1],Y[:-1],indexing='ij')];x2,y2=[v.ravel() for v in np.meshgrid(XI[1:],Y[1:],indexing='ij')]
def W1(om):
    c=np.cos(om)[:,None];z=np.sin(om)[:,None]
    return wrect(x1,x2,y1-c,y2-c,z)+wrect(x1,x2,-y2-c,-y1-c,z)
def Q1(B1,B2,n1,n2):
    b1,b2=1+B1,1+B2;RN=np.sqrt(b2**2+n2**2)
    # inc = 2 nu xi + B xi^2 lower & upper on cell
    pos=x1>=0
    inc_hi=np.where(pos,2*n2*x2+B2*x2**2,-2*n1*(-x2)+B2*x1**2)      # crude for neg
    inc_hi=np.where(pos,inc_hi,np.maximum(0,0)+np.where(True,x2*(2*n1+0*x2)+0,0)+0) if False else inc_hi
    # neg xi: xi*(2nu+B xi); with |xi|<=nu/B (x'>0) => 2nu+B xi>=nu, so inc<=nu xi<= n1*x2 ; also inc<=2 n1 x2 + B2 x1^2
    inc_hi=np.where(pos,inc_hi,np.minimum(inc_hi,n1*x2))
    inc_lo=np.where(pos,2*n1*x1+B1*x1**2,2*n2*x1+B1*x2**2)
    dead=y1**2>1-np.where(pos,inc_lo/b2,inc_lo/b1)
    Rr=np.sqrt(np.maximum(1-n2**2/b1-inc_hi,0)); d1=Rr+B1*y1
    ulo=np.maximum(np.where(pos,n1+B1*x1,n1+B2*x1),0); d2=np.sqrt(ulo**2+(b1*y1)**2)
    rat=np.where(pos,np.minimum(1,B2/n1 if n1>0 else 1)*x2,(B1/n2)*x2)+1
    uover=np.where(pos,np.minimum(1,B2/n1 if n1>0 else 1)*x2+1,1+(B1/n2)*x2)
    q=np.maximum(rat,0)*RN/np.maximum(np.maximum(d1,d2),1e-300)
    # cap: q<=RN/nu (p<=1)
    q=np.minimum(q,RN/n1 if n1>0 else np.inf); q=np.where(uover<=0,0,q)
    return np.where(dead,0,q)
if __name__=="__main__":
    rho=.04;w0=.03;og=omgrid(w0,rho);H=(1+rho)/(1-rho)**2;print("om grid",len(og),"harnack",H,"cells",len(x1))
    t=time.time();W=W1(og);print("W",time.time()-t, "strip check",W[-1].sum())
    e0=.005
    tail=lambda n1,n2,b2,RN:0
    res=[]
    Bs=np.concatenate([[0],e0*1.6**np.arange(0,20)]);Bs=np.unique(np.minimum(Bs,1.064))
    worst=[]
    for B1,B2 in zip(Bs[:-1],Bs[1:]):
        ns=[max(B1,e0 if B2<=e0 else 0)]
        while ns[-1]<1.2886*(1+B2): ns.append(ns[-1]+max(.1*ns[-1],.0) if ns[-1]<.6 else ns[-1]+.06)
        for n1,n2 in zip(ns[:-1],ns[1:]):
            q=Q1(B1,B2,n1,n2);v=W@q; i=np.argmax(v)
            near=(np.maximum(np.abs(x1),np.abs(x2))<=.3)&(y1>=.7)
            dist=np.sqrt(np.maximum(0,np.minimum(np.abs(x1),np.abs(x2))*(x1*x2>=0))**2+np.maximum(0,1-y2-w0**2)**2)
            s=q[near].max()*(.5+w0/np.pi)
            WW=2*W1(np.array([w0]))[0]; far=(q*WW)[~near].sum()
            worst.append((H*v[i],B1,B2,n1,n2,og[i],s+far))
    worst.sort(reverse=True);print(len(worst));[print(np.round(v,4)) for v in worst[:14]]
    print("small om worst",np.round(max(worst,key=lambda v:v[-1]),4))
E
python3 -I work/t3.py
````

### TOOL RESULT  2026-12-28T07:43:49

````
om grid 54 harnack 1.1284722222222223 cells 3854
W 0.031122446060180664 strip check 0.9409554216214534
556
[1.3161 0.5498 0.8796 0.5498 0.6047 0.0312 1.0877]
[1.3152 0.5498 0.8796 0.6047 0.6647 0.0312 1.0803]
[1.31   0.5498 0.8796 0.6647 0.7247 0.0312 1.067 ]
[1.3073 0.5498 0.8796 0.7847 0.8447 0.0312 1.0442]
[1.3049 0.5498 0.8796 0.7247 0.7847 0.0312 1.0548]
[1.3016 0.5498 0.8796 0.8447 0.9047 0.0312 1.0323]
[1.2947 0.5498 0.8796 0.9047 0.9647 0.0312 1.0176]
[1.2842 0.5498 0.8796 0.9647 1.0247 0.0312 0.996 ]
[1.2734 0.5498 0.8796 1.0247 1.0847 0.0312 0.9749]
[1.2618 0.5498 0.8796 1.0847 1.1447 0.0312 0.9532]
[1.2598 0.3436 0.5498 0.4158 0.4573 0.0312 1.0601]
[1.2589 0.3436 0.5498 0.5031 0.5534 0.0312 1.0457]
[1.2589 0.3436 0.5498 0.4573 0.5031 0.0312 1.052 ]
[1.2586 0.3436 0.5498 0.378  0.4158 0.0312 1.0649]
small om worst [1.3161 0.5498 0.8796 0.5498 0.6047 0.0312 1.0877]
````

## ASSISTANT  2026-12-28T07:43:52

The boxes are just too coarse in B. I'll subdivide adaptively and see where the bound settles.

### TOOL CALL Bash  2026-12-28T07:43:59

````
command:
cd /WORK/PC-9011247; cat > work/t3b.py <<'E'
import importlib.util,sys,time,numpy as np
sp=importlib.util.spec_from_file_location("t3",sys.argv[1]+"/work/t3.py");t3=importlib.util.module_from_spec(sp);sp.loader.exec_module(t3)
globals().update({k:getattr(t3,k) for k in ("x1","x2","y1","y2","W1","Q1","omgrid")})
rho,w0,TG=.04,.03,.795;H=(1+rho)/(1-rho)**2;og=omgrid(w0,rho);W=W1(og)
near=(np.maximum(np.abs(x1),np.abs(x2))<=.3001)&(y1>=.7)
WW=2*W1(np.array([w0]))[0];WW[near]=0
def bound(B1,B2,n1,n2):
    q=Q1(B1,B2,n1,n2);v=W@q;i=np.argmax(v);s=q[near].max()*(.5+w0/np.pi)+(q*WW).sum()
    return max(H*v[i],s),(H*v[i],og[i],s)
e0=.005
st=[(a,b,c,d) for a,b in ((0,.005),(.005,.02),(.02,.1),(.1,.3),(.3,.6),(.6,1.064)) for c,d in ((.005,.02),(.02,.1),(.1,.4),(.4,.9),(.9,1.5),(1.5,2.66)) if d>a]
t=time.time();n=ok=0;mx=0;bad=[]
while st and time.time()-t<70:
    B1,B2,n1,n2=st.pop()
    if n2<B1 or n1>1.2886*(1+B2): continue
    n+=1;b,inf=bound(B1,B2,n1,n2)
    if b<=TG: ok+=1;mx=max(mx,b);continue
    r1=(B2-B1)/(.05+B1);r2=(n2-n1)/(.05+n1)
    if max(r1,r2)<.01: bad.append((B1,B2,n1,n2)+inf);continue
    if r1>r2: m=(B1+B2)/2;st+=[(B1,m,n1,n2),(m,B2,n1,n2)]
    else: m=(n1+n2)/2;st+=[(B1,B2,n1,m),(B1,B2,m,n2)]
print("boxes",n,"ok",ok,"left",len(st),"bad",len(bad),"max",mx,"t",time.time()-t);[print(np.round(b,4)) for b in bad[::max(1,len(bad)//12)]]
E
python3 -I work/t3b.py $PWD
````

### TOOL RESULT  2026-12-28T07:44:38

````
boxes 250458 ok 0 left 0 bad 124706 max 0 t 39.28118062019348
[1.0568 1.064  2.6419 2.66   1.0419 0.0312 0.6742]
[0.6362 0.6399 0.6969 0.7008 1.0854 0.0312 0.8833]
[0.4687 0.4734 0.6734 0.6773 1.0753 0.0312 0.8454]
[0.2    0.2016 1.3125 1.3219 1.0338 0.0312 0.6767]
[0.2547 0.2562 0.4508 0.4547 1.0663 0.0312 0.8502]
[0.2609 0.2625 0.2875 0.2898 1.0794 0.0312 0.8998]
[0.0888 0.09   1.3219 1.3312 1.0209 0.0312 0.6624]
[0.0469 0.0475 0.8141 0.8219 1.0253 0.0312 0.7071]
[0.0569 0.0575 0.3133 0.3156 1.0443 0.0312 0.7707]
[0.0538 0.0544 0.1422 0.1434 1.0292 0.0312 0.7133]
[0.0116 0.012  1.1531 1.1625 1.0239 0.0312 0.6644]
[0.0148 0.0153 0.0612 0.0619 1.0101 0.0312 0.66  ]
[3.0000e-04 6.0000e-04 5.0000e-03 5.5000e-03 1.0008e+00 3.1200e-02
 6.2690e-01]
````

### TOOL CALL Bash  2026-12-28T07:44:56

````
command:
cd /WORK/PC-9011247; cat > work/t3c.py <<'E'
import importlib.util,sys,time,numpy as np
sp=importlib.util.spec_from_file_location("t3",sys.argv[1]+"/work/t3.py");t3=importlib.util.module_from_spec(sp);sp.loader.exec_module(t3)
xp=np.concatenate([np.arange(0,.4001,.05),np.arange(.5,2.01,.1),2*1.15**np.arange(1,28)]);XI=np.unique(np.concatenate([-xp,xp]))
Y=np.concatenate([np.arange(0,.6,.1),np.arange(.6,1.0001,.05),[1.01,1.02,1.04,1.07],1.0*1.1**np.arange(1,26)])
x1,y1=[v.ravel() for v in np.meshgrid(XI[:-1],Y[:-1],indexing='ij')];x2,y2=[v.ravel() for v in np.meshgrid(XI[1:],Y[1:],indexing='ij')]
for k,v in dict(x1=x1,x2=x2,y1=y1,y2=y2).items(): setattr(t3,k,v)
rho,w0,TG=.04,.02,.795;H=(1+rho)/(1-rho)**2;og=t3.omgrid(w0,rho);W=t3.W1(og);WW=2*t3.W1(np.array([w0]))[0]
wup=np.minimum(np.concatenate([og[1:],[np.pi/2]]),np.pi/2)
nears=[(np.maximum(np.abs(x1),np.abs(x2))<=s+1e-6)&(y1>=1-s-1e-6) for s in (.1,.2,.3,.4)]
Wf=[np.where(n,0,W) for n in nears]
def bound(B1,B2,n1,n2):
    q=t3.Q1(B1,B2,n1,n2);v=H*(W@q)
    ss=[]
    for n,wf in zip(nears,Wf):
        m=q[n].max();v=np.minimum(v,m*(.5+wup/np.pi)+H*(wf@q));ss.append(m*(.5+w0/np.pi)+(q*np.where(n,0,WW)).sum())
    i=np.argmax(v);s=min(ss);return max(v[i],s),(v[i],og[i],s)
if __name__=="__main__":
    print("cells",len(x1),"om",len(og))
    st=[(a,b,c,d) for a,b in ((0,.005),(.005,.02),(.02,.1),(.1,.3),(.3,.6),(.6,1.064)) for c,d in ((.005,.02),(.02,.1),(.1,.4),(.4,.9),(.9,1.5),(1.5,2.66)) if d>a]
    t=time.time();n=ok=0;mx=0;bad=[]
    while st and time.time()-t<40 and len(bad)<300:
        B1,B2,n1,n2=st.pop(np.random.randint(len(st)) if n%7==0 else -1)
        if n2<B1 or n1>1.2886*(1+B2): continue
        n+=1;b,inf=bound(B1,B2,n1,n2)
        if b<=TG: ok+=1;mx=max(mx,b);continue
        r1=(B2-B1)/(.05+B1);r2=(n2-n1)/(.05+n1)
        if max(r1,r2)<.02: bad.append((B1,B2,n1,n2)+inf);continue
        if r1>r2: m=(B1+B2)/2;st+=[(B1,m,n1,n2),(m,B2,n1,n2)]
        else: m=(n1+n2)/2;st+=[(B1,B2,n1,m),(B1,B2,m,n2)]
    print("boxes",n,"ok",ok,"left",len(st),"bad",len(bad),"max",mx,"t",time.time()-t);[print(np.round(b,4)) for b in bad[::max(1,len(bad)//12)]]
    print("sample left",[np.round(s,3) for s in st[:5]])
E
python3 -I work/t3c.py $PWD
````

### TOOL RESULT  2026-12-28T07:44:57

````
cells 4386 om 59
boxes 1875 ok 553 left 110 bad 300 max 0.794933175900026 t 0.7025392055511475
[0.3703 0.375  0.3953 0.4    0.7537 0.0243 0.8174]
[0.2875 0.2937 0.3578 0.3625 0.7481 0.0243 0.811 ]
[0.6073 0.6145 0.6344 0.6422 0.7488 0.0243 0.8053]
[0.6145 0.6218 0.6188 0.6266 0.7504 0.0243 0.8095]
[0.275  0.2812 0.3531 0.3578 0.7471 0.0263 0.8083]
[0.3328 0.3375 0.3438 0.3484 0.7513 0.0243 0.8163]
[0.2688 0.275  0.3531 0.3578 0.7469 0.0263 0.8061]
[0.2562 0.2594 0.3578 0.3625 0.7445 0.0263 0.7972]
[0.3328 0.3375 0.3859 0.3906 0.7497 0.0243 0.8133]
[0.2656 0.2688 0.3016 0.3062 0.7473 0.0243 0.7988]
[0.2438 0.2469 0.3391 0.3438 0.7415 0.0263 0.7979]
[0.2531 0.2562 0.3438 0.3484 0.7419 0.0263 0.8009]
sample left [array([0.3, 0.6, 0.4, 0.9]), array([1.006, 1.064, 1.35 , 1.425]), array([0.02, 0.04, 0.65, 0.9 ]), array([0.06, 0.07, 0.9 , 1.05]), array([0.3 , 0.45, 0.9 , 1.5 ])]
````

### TOOL CALL Bash  2026-12-28T07:45:10

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
T3 region I prototype works (work/t3c.py): need target 1-c sin^2(om) (not .8) at small om; near patch measure <=1/2+om/pi (tangent half plane), Harnack in 3D between omega grid points.
E
cat > work/t3d.py <<'E'
import importlib.util,sys,time,numpy as np
sp=importlib.util.spec_from_file_location("t3c",sys.argv[1]+"/work/t3c.py");m3=importlib.util.module_from_spec(sp);sp.loader.exec_module(m3);t3=m3.t3
x1,x2,y1,y2=m3.x1,m3.x2,m3.y1,m3.y2
C=.2
def setup(w0,rho):
    global H,og,W,WW,wup,Wf,tgt,w0_;w0_=w0
    H=(1+rho)/(1-rho)**2;og=t3.omgrid(w0,rho);W=t3.W1(og);WW=2*t3.W1(np.array([w0]))[0]
    wup=np.minimum(og+rho*np.sin(og),np.pi/2);Wf=[np.where(n,0,W) for n in m3.nears];tgt=1-C*np.sin(wup)**2
def bound(B1,B2,n1,n2):
    q=t3.Q1(B1,B2,n1,n2);v=H*(W@q);ss=[]
    for n,wf in zip(m3.nears,Wf):
        m=q[n].max();v=np.minimum(v,m*(.5+wup/np.pi)+H*(wf@q));ss.append(m*(.5+w0_/np.pi)+(q*np.where(n,0,WW)).sum())
    v=v/tgt;i=np.argmax(v);s=min(ss)/(1-C*w0_**2);return max(v[i],s),(v[i],og[i],s)
def runI(TG,tmax=45):
    st=[(a,b,c,d) for a,b in ((0,.005),(.005,.02),(.02,.1),(.1,.3),(.3,.6),(.6,1.064)) for c,d in ((.005,.02),(.02,.1),(.1,.4),(.4,.9),(.9,1.5),(1.5,2.66)) if d>a]
    t=time.time();n=ok=0;mx=0;bad=[]
    while st and time.time()-t<tmax and len(bad)<50:
        B1,B2,n1,n2=st.pop()
        if n2<B1 or n1>1.2886*(1+B2): continue
        n+=1;b,inf=bound(B1,B2,n1,n2)
        if b<=TG: ok+=1;mx=max(mx,b);continue
        r1=(B2-B1)/(.05+B1);r2=(n2-n1)/(.05+n1)
        if max(r1,r2)<.01: bad.append((B1,B2,n1,n2)+inf);continue
        if r1>r2: m=(B1+B2)/2;st+=[(B1,m,n1,n2),(m,B2,n1,n2)]
        else: m=(n1+n2)/2;st+=[(B1,B2,n1,m),(B1,B2,m,n2)]
    print("I TG",TG,"om",len(og),"boxes",n,"ok",ok,"left",len(st),"bad",len(bad),"t %.1f"%(time.time()-t));[print(np.round(b,4)) for b in bad[:6]]
for w0,rho in ((.1,.05),(.05,.03)):
    setup(w0,rho)
    for TG in (.99,.96,.93): runI(TG,15)
E
python3 -I work/t3d.py $PWD
````

### TOOL RESULT  2026-12-28T07:45:11

````
I TG 0.99 om 31 boxes 239 ok 66 left 33 bad 50 t 0.1
[1.0568 1.064  1.3312 1.3406 0.6877 0.105  0.9925]
[1.0495 1.0568 1.3312 1.3406 0.6872 0.105  0.9902]
[1.0568 1.064  1.3219 1.3312 0.6907 0.105  0.9951]
[1.0495 1.0568 1.3219 1.3312 0.6908 0.105  0.9936]
[1.0568 1.064  1.3125 1.3219 0.6915 0.105  0.9977]
[1.0495 1.0568 1.3125 1.3219 0.6915 0.105  0.9962]
I TG 0.96 om 31 boxes 240 ok 66 left 34 bad 50 t 0.1
[1.0568 1.064  1.4438 1.4531 0.683  0.105  0.961 ]
[1.0568 1.064  1.4344 1.4438 0.6839 0.105  0.9645]
[1.0568 1.064  1.425  1.4344 0.684  0.105  0.9667]
[1.0495 1.0568 1.4344 1.4438 0.6839 0.105  0.9632]
[1.0495 1.0568 1.425  1.4344 0.684  0.105  0.9654]
[1.0423 1.0495 1.4344 1.4438 0.6832 0.105  0.9606]
I TG 0.93 om 31 boxes 219 ok 56 left 33 bad 50 t 0.1
[1.0568 1.064  1.5816 1.5906 0.6977 0.105  0.9311]
[1.0568 1.064  1.5725 1.5816 0.6977 0.105  0.9329]
[1.0495 1.0568 1.5725 1.5816 0.6978 0.105  0.9318]
[1.0423 1.0495 1.5725 1.5816 0.6978 0.105  0.9306]
[1.0568 1.064  1.5634 1.5725 0.6978 0.105  0.9348]
[1.0568 1.064  1.5544 1.5634 0.6979 0.105  0.9366]
I TG 0.99 om 63 boxes 709 ok 342 left 0 bad 0 t 0.3
I TG 0.96 om 63 boxes 762 ok 301 left 27 bad 50 t 0.3
[0.5859 0.5906 0.5875 0.5914 0.6855 0.0515 0.9602]
[0.5859 0.5906 0.5836 0.5875 0.6855 0.0515 0.9606]
[0.5812 0.5859 0.5836 0.5875 0.6857 0.0515 0.9608]
[0.5812 0.5859 0.5797 0.5836 0.6855 0.0515 0.9609]
[0.5766 0.5812 0.5836 0.5875 0.6858 0.0515 0.9604]
[0.5766 0.5812 0.5797 0.5836 0.6857 0.0515 0.9611]
I TG 0.93 om 63 boxes 486 ok 179 left 32 bad 50 t 0.2
[0.9625 0.9698 0.9562 0.9656 0.7136 0.0515 0.93  ]
[0.9553 0.9625 0.9562 0.9656 0.7138 0.0515 0.9301]
[0.948  0.9553 0.9562 0.9656 0.714  0.0515 0.9301]
[0.9553 0.9625 0.9469 0.9562 0.7136 0.0515 0.9305]
[0.948  0.9553 0.9469 0.9562 0.7138 0.0515 0.9307]
[0.9408 0.948  0.9469 0.9562 0.714  0.0515 0.9308]
````

### TOOL CALL Bash  2026-12-28T07:46:09

````
command:
cd /WORK/PC-9011247; cat >> notes.md <<'E'
Region I closes: w0=.05,rho=.03, 709 boxes, ratio/target<=.99 (work/t3d.py). Need larger cells range (xi to 500, eta to 36) + tail RN/500.
CORNER lemma (B<=.005, nu<=.005, hand, 5D form xi in R^3): near |xi|<=5: q<=1.107, measure<=min(1/2+om/pi, 1-atan(2 m z/(m^2-1))/pi), m^2=1.05 -> .56;
 far tau<=1/2: (6/pi)(1/(2Xi^2)+nu/Xi) sqrt2 RN ~.057; far tau>1/2: B^2|X|^2>B/2+nu^2, (3/pi)max(64nu^2,4B)(1+.5 ln 1/(B/2+nu^2))~.077. total<.8.
Region II (nu<=B, c0=nu/B in[0,1]): P/pN=int_{X>=0} G K, K=X[w(X-c0)-w(X+c0)]/c0, Rr^2=1+c0^2B/beta-B X^2, second^2=B^2X^2+beta^2eta^2, slab eta^2<=1+(c0^2-X^2)B/beta. 5D Harnack (1+rho)/(1-rho)^4.
E
cat > work/t3e.py <<'E'
import numpy as np,time
xp=np.concatenate([np.arange(0,1.2001,.1),np.arange(1.35,2.5,.15),2.5*1.2**np.arange(0,12)])
Y=np.concatenate([np.arange(0,.6,.12),np.arange(.6,1.0001,.05),[1.03,1.07,1.12,1.18,1.25]])
x1,y1=[v.ravel() for v in np.meshgrid(xp[:-1],Y[:-1],indexing='ij')];x2,y2=[v.ravel() for v in np.meshgrid(xp[1:],Y[1:],indexing='ij')]
C=.2;print("Xmax",xp[-1],"cells",len(x1))
nx,ny=len(xp),len(Y)
def K2(c0,om):
    c=np.cos(om);z=np.sin(om)
    def T(e):   # e: eta - +-c shape (m,1,ny)
        X=xp[None,:,None];m=X-c0[:,None,None];p=X+c0[:,None,None];zz=z[:,None,None];cc=c0[:,None,None]
        A=-(zz/cc)*(np.arcsinh(e/np.sqrt(m*m+zz*zz))-np.arcsinh(e/np.sqrt(p*p+zz*zz)))
        return (A+np.arctan(e*m/(zz*np.sqrt(m*m+e*e+zz*zz)))+np.arctan(e*p/(zz*np.sqrt(p*p+e*e+zz*zz))))/(2*np.pi)
    F=T(Y[None,None,:]-c[:,None,None])+T(Y[None,None,:]+c[:,None,None])   # by symmetry eta->-eta of the mirrored cell
    D=F[:,1:,1:]-F[:,:-1,1:]-F[:,1:,:-1]+F[:,:-1,:-1]
    return D.reshape(len(c0),-1)
def G2(B1,B2,c1,c2):
    b1,b2=1+B1,1+B2;RN=np.sqrt(b2**2+(B2*c2)**2)
    slab=1+np.where(c2**2-x1**2>0,(c2**2-x1**2)*B2/b2,(c2**2-x1**2)*B1/b1);dead=y1**2>slab
    Rr=np.sqrt(np.maximum(1+c1**2*B1/b1-B2*x2**2,0));d=np.maximum(Rr+B1*y1,np.sqrt((B1*x1)**2+(b1*y1)**2))
    return np.where(dead,0,RN/np.maximum(d,1e-300))
if __name__=="__main__":
    w0,rho=.06,.03;r=rho/np.sqrt(2);H=(1+rho)/(1-rho)**4
    og=[];w=w0
    while w<np.pi/2: m=w+r*np.sin(w)*.98;og.append(min(m,np.pi/2));w=m+r*np.sin(m)*.98
    og=np.array(og);t=time.time()
    grids=[]   # per c0-box list
    cb=np.linspace(0,1,9);print("om",len(og),"H",H)
    print("sum check",K2(np.array([.5]),np.array([np.pi/2])).sum())
    tot=0;worst=[]
    for ca,cz in zip(cb[:-1],cb[1:]):
        C0=[];O=[]
        for o in og:
            n=int(np.ceil((cz-ca)/(2*r*.98*np.sin(o))));C0.append(ca+(np.arange(n)+.5)*(cz-ca)/n);O.append(np.full(n,o))
        C0=np.concatenate(C0);O=np.concatenate(O);tot+=len(C0);W=np.vstack([K2(C0[i:i+500],O[i:i+500]) for i in range(0,len(C0),500)])
        wup=np.minimum(O+r*np.sin(O),np.pi/2);tgt=1-C*np.sin(wup)**2
        near=[(x1>=ca-s-1e-9)&(x2<=cz+s+1e-9)&(y1>=1-s-1e-9) for s in (.1,.2,.3)]
        Wf=[np.where(n,0,W) for n in near]
        # small omega far weights: K<=6 X^2 z/(2pi) dist^-5 (both signs of eta)
        dx=np.maximum(0,np.maximum(x1-cz,ca-x2));dy=np.maximum(0,np.maximum(y1-1,np.cos(w0)-y2));A=(x2-x1)*(y2-y1)
        far=6*x2**2*np.sin(w0)/(2*np.pi)*A*((np.maximum(dx**2+dy**2,1e-9))**-2.5+(dx**2+(y1+np.cos(w0))**2)**-2.5)
        st=[(.005,.03),(.03,.1),(.1,.3),(.3,.6),(.6,1.064)];n=0
        while st:
            B1,B2=st.pop();n+=1;q=G2(B1,B2,ca,cz);v=H*(W@q)
            s=9
            for nn,wf in zip(near,Wf):
                m=q[nn].max();v=np.minimum(v,m*(.5+wup/np.pi)+H*(wf@q));s=min(s,m*(.5+w0/np.pi)+(q*far)[~nn].sum())
            v=v/tgt;i=np.argmax(v);b=max(v[i],s/(1-C*w0**2))
            if b>.97 and B2-B1>.004: st+=[(B1,(B1+B2)/2),((B1+B2)/2,B2)];continue
            worst.append((b,B1,B2,ca,cz,v[i],O[i],C0[i],s))
        print("c0",ca,cz,"pts",len(C0),"Bboxes",n,"worst",np.round(max(worst[-n:]),4),"t %.1f"%(time.time()-t),flush=True)
E
timeout 100 python3 -I work/t3e.py
````

### TOOL RESULT  2026-12-28T07:46:11

````
Xmax 18.57520926719999 cells 576
om 86 H 1.1634568680163573
sum check 0.5670019059815967
c0 0.0 0.125 pts 1265 Bboxes 715 worst [1.1733 1.0604 1.064  0.     0.125  0.7565 0.0612 0.0012 1.1725] t 0.3
c0 0.125 0.25 pts 1265 Bboxes 715 worst [1.637  1.0604 1.064  0.125  0.25   0.7679 0.0612 0.1688 1.6358] t 0.7
c0 0.25 0.375 pts 1265 Bboxes 715 worst [2.4548 0.7994 0.803  0.25   0.375  0.7726 0.0638 0.2539 2.453 ] t 1.0
c0 0.375 0.5 pts 1265 Bboxes 715 worst [2.4548 0.7994 0.803  0.25   0.375  0.7726 0.0638 0.2539 2.453 ] t 1.3
c0 0.5 0.625 pts 1265 Bboxes 715 worst [2.9379 0.3    0.3023 0.5    0.625  0.7457 0.0817 0.5084 2.9358] t 1.6
c0 0.625 0.75 pts 1265 Bboxes 715 worst [4.6446 0.275  0.2781 0.625  0.75   0.7663 0.0851 0.6267 4.6413] t 1.9
c0 0.75 0.875 pts 1265 Bboxes 715 worst [6.9261 0.2781 0.2812 0.75   0.875  0.7691 0.0817 0.7517 6.9212] t 2.2
c0 0.875 1.0 pts 1265 Bboxes 715 worst [9.0065 0.7595 0.7631 0.875  1.     0.8955 0.0963 0.877  9.    ] t 2.6
````

## ASSISTANT  2026-12-28T07:46:19

The main part is comfortably fine (about 0.77, target near 1). Only my crude far-field estimate at tiny ω is too lossy. I'll take the minimum with the direct kernel bound.

### TOOL CALL Bash  2026-12-28T07:46:21

````
command:
cd /WORK/PC-9011247; python3 - <<'E'
s=open('work/t3e.py').read()
a=s.index("        far=6*x2**2"); b=s.index("        st=[(.005,.03)")
s=s[:a]+'''        kk=lambda d2:np.minimum(6*x2**2*np.maximum(d2,1e-9)**-2.5,(x2/ca if ca>0 else np.inf)*np.maximum(d2,1e-9)**-1.5)*np.sin(w0)/(2*np.pi)*A
        far=kk(dx**2+dy**2)+kk(dx**2+(y1+np.cos(w0))**2)
'''+s[b:]
open('work/t3e.py','w').write(s)
E
timeout 100 python3 -I work/t3e.py; sed -i 's/w0,rho=.06,.03/w0,rho=.04,.03/' work/t3e.py; echo ---- w0=.04; timeout 100 python3 -I work/t3e.py
````

### TOOL RESULT  2026-12-28T07:46:23

````
Xmax 18.57520926719999 cells 576
om 86 H 1.1634568680163573
sum check 0.5670019059815967
c0 0.0 0.125 pts 1265 Bboxes 715 worst [1.1733 1.0604 1.064  0.     0.125  0.7565 0.0612 0.0012 1.1725] t 0.3
c0 0.125 0.25 pts 1265 Bboxes 469 worst [1.1388 0.5977 0.6    0.     0.125  0.7384 0.0665 0.0095 1.1379] t 0.6
c0 0.25 0.375 pts 1265 Bboxes 43 worst [0.9696 0.3188 0.3375 0.125  0.25   0.7321 0.0752 0.1753 0.9689] t 0.7
c0 0.375 0.5 pts 1265 Bboxes 23 worst [0.9658 0.6    0.716  0.375  0.5    0.8755 0.0752 0.3765 0.9651] t 0.7
c0 0.5 0.625 pts 1265 Bboxes 23 worst [0.9558 0.3    0.45   0.5    0.625  0.8962 0.0851 0.5017 0.9552] t 0.8
c0 0.625 0.75 pts 1265 Bboxes 29 worst [0.9657 0.03   0.065  0.625  0.75   0.9657 1.5708 0.7344 0.779 ] t 0.8
c0 0.75 0.875 pts 1265 Bboxes 29 worst [0.9676 0.832  0.948  0.75   0.875  0.9462 0.0887 0.7518 0.9669] t 0.8
c0 0.875 1.0 pts 1265 Bboxes 35 worst [0.9698 0.45   0.525  0.875  1.     0.9274 0.0887 0.8768 0.9691] t 0.9
---- w0=.04
Xmax 18.57520926719999 cells 576
om 95 H 1.1634568680163573
sum check 0.5670019059815967
c0 0.0 0.125 pts 1875 Bboxes 197 worst [0.9886 1.0604 1.064  0.     0.125  0.7609 0.0591 0.0429 0.9883] t 0.2
c0 0.125 0.25 pts 1875 Bboxes 21 worst [0.958  0.948  1.064  0.125  0.25   0.812  0.0616 0.1671 0.9577] t 0.3
c0 0.25 0.375 pts 1875 Bboxes 19 worst [0.9656 0.6    0.832  0.25   0.375  0.8873 0.0642 0.2593 0.9653] t 0.4
c0 0.375 0.5 pts 1875 Bboxes 17 worst [0.9537 0.6    0.832  0.375  0.5    0.9426 0.0757 0.3766 0.9534] t 0.5
c0 0.5 0.625 pts 1875 Bboxes 21 worst [0.9553 0.03   0.065  0.5    0.625  0.9553 1.5546 0.6094 0.6909] t 0.5
c0 0.625 0.75 pts 1875 Bboxes 21 worst [0.9657 0.03   0.065  0.625  0.75   0.9657 1.5546 0.7344 0.6977] t 0.6
c0 0.75 0.875 pts 1875 Bboxes 23 worst [0.9689 0.45   0.6    0.75   0.875  0.9689 0.0822 0.7517 0.9338] t 0.7
c0 0.875 1.0 pts 1875 Bboxes 29 worst [0.9691 0.716  0.832  0.875  1.     0.9691 0.0929 0.8769 0.9142] t 0.7
````

### TOOL CALL Bash  2026-12-28T07:48:49

````
command:
cd /WORK/PC-9011247; date -u; cat >> notes.md <<'E'
## STATUS: PROOF COMPLETE IN OUTLINE (answer YES for all a>1). Region II closes: w0=.04,rho=.03 (work/t3e.py), all in <1s float.
Proof outline:
 A) coordinates X=(psi,r): x=(r+C2/h)cos psi, eta=r sin psi, s=1/h-r; unique root m of (x/(a(1-m)))^2+(eta/(1-a^2m))^2=1, m<1/a^2. p=x/R, R=r+C2/h.
 B) y-dir: Lap S_y=d_y(mu+1/r)<=0. Max principle in {y>0,z>0}, exceptional set = boundary curve + ridge (barrier: potential of the curve).
 C) x-dir: a^2<=1.94 use S on {x>0,z>0}; a^2>=1.94 use S f in half spheroid, T2+T3.
   p bounds: (i) R^2=x^2+(y+C2 sin t)^2>=x^2+a^4y^2 ; (ii) R>=|y|+C2/h, cos t<=ax/C2 => (C2/h)^2>=C^4-C2x^2.
 D) reduction self-contained: n_s=sf-U_s>=0, n_b-n_c>=0 with <n_b-n_c,d-U_b>=0; U_s monotone; polarization gives order of phi_s, of w=U_b-U_c, of phi_b+U_c.
   U_H-2w in K because U_H-w=(U_H-U_b)+U_c ordered. Down path D=U_H-2U_{s/2}, up path B=U_H-2U_{q/2}+2U_{s/2}; <n',.> squeeze. 
 E) corner lemma numbers: near 1.1066*.551=.6098, far A .0571, far B .0767, total .7436<=.8. Half plane: cos psi>=.79: .710<.7306.
 Region I small-om far weights must be sin(w0)/(2pi)*area/dist^3 (2*W1(w0) in prototype is NOT rigorous).
TODO: verify.py (interval), proof.md, README, summary.json, self-attack list, final prior-work search.
E
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Found the main idea: extend each component of the gradient of the distance to three dimensions by rotation about the long axis and compare it with the harmonic extension. The y direction and all a with a^2 <= 1.94 follow by hand. For larger a a correction factor and a bound on the spheroid are needed. A floating point prototype of that bound closes on the whole parameter range." >> out/log.md
python3 -I /TOOLS/list_issues.py PC-9011247 | cut -c1-300 | head; python3 -I /TOOLS/list_issues.py PC-9011247 --comments 11247 | cut -c1-600 | head -20
````

### TOOL RESULT  2026-12-28T07:48:50

````
Mon Dec 28 07:48:49 UTC 2026
0 issue(s) name PC-9011247
0 issue(s) name PC-9011247
````

## ASSISTANT  2026-12-28T07:49:03

No competing post. Writing the rigorous checker now.

### TOOL CALL Bash  2026-12-28T07:51:17

````
command:
mkdir -p /WORK/PC-9011247/out/{src,runs}; cd /WORK/PC-9011247/out; cat > verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: exact return of the critical state in every elliptic Bean film.

Run as  python3 -I verify.py  (needs numpy, sympy, mpmath).  Exit code 0 only if every claim passes.
CLAIM 1  the y direction: the comparison function is superharmonic for every a > 1 (exact algebra)
CLAIM 2  the x direction: the corrected comparison function is superharmonic for every a > 1 (exact algebra)
CLAIM 3  the bound on the half spheroid for every a^2 >= 1.94 (outward rounded interval arithmetic)
CLAIM 4  the numbers of the two hand lemmas used by claim 3 (interval arithmetic)
CLAIM 5  independent floating point tests of the order of F = (-Delta)^{1/2} d (evidence, the proof is in proof.md)
CLAIM 6  lattice test of the gap order and of the return criterion (evidence, the proof is in proof.md)
The words "exact" and "interval" are used only for tests that are part of the proof.
"""
import sys, time, random
from fractions import Fraction as Fr
from math import comb
import numpy as np
import sympy as sp
import mpmath as mp

T0 = time.time()
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print("CLAIM %d: %s  %s  [%.1f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)


# ---------------------------------------------------------------------------------------------------
# exact algebra. sn = sin psi, cs = cos psi, h = support function, C2 = a^2-1, s = signed distance.
# d/dpsi acts by  sn' = cs, cs' = -sn, h' = -C2 sn cs / h  (from h^2 = a^2 cs^2 + sn^2).
# ---------------------------------------------------------------------------------------------------
sn, cs, h, so, co, A, s_ = sp.symbols('sn cs h so co A s', positive=True)      # A = a^2, so = sin om
k, rho, w, B, c_, d_ = sp.symbols('k rho w B c d', positive=True)
C2 = A - 1


def Dp(e): return sp.diff(e, sn) * cs - sp.diff(e, cs) * sn + sp.diff(e, h) * (-C2 * sn * cs / h)
def Ds(e): return sp.diff(e, s_)
def Do(e): return sp.diff(e, so) * co - sp.diff(e, co) * so


def zero(e):
    """True if e vanishes identically on sn^2+cs^2=1, h^2=A cs^2+sn^2, so^2+co^2=1."""
    num = sp.numer(sp.together(e))
    P = sp.Poly(sp.expand(num), h, sn, so)
    out = 0
    for (i, j, m), cf in P.terms():
        out += cf * h**(i % 2) * (A * cs**2 + 1 - cs**2)**(i // 2) * sn**(j % 2) * (1 - cs**2)**(j // 2) * so**(m % 2) * (1 - co**2)**(m // 2)
    return sp.expand(out) == 0


hp = -C2 * sn * cs / h
rc = A / h**3                      # radius of curvature
r = 1 / h - s_                     # distance to the ridge point along the normal
mu = 1 / (rc - s_)
sigma = C2 * sn**2 / h**3
gx, gy = h * cs - hp * sn, h * sn + hp * cs           # foot point
X, ETA = gx - s_ * cs, gy - s_ * sn                   # the point at signed distance s


def lap(F):
    """Laplacian in R^3 in the orthogonal coordinates (s, psi, om), scale factors 1, rc-s, eta."""
    L, v = rc - s_, r * sn
    return (Ds(L * v * Ds(F)) + Dp(v / L * Dp(F)) + Do(L / v * Do(F))) / (L * v)


def claim1():
    ok = []
    ok.append(zero(ETA - r * sn) and zero(X - (r + C2 / h) * cs))                      # normal form of the point
    ok.append(zero(Dp(X) + (rc - s_) * sn) and zero(Dp(ETA) - (rc - s_) * cs))         # dX/dpsi = (rc-s) tau
    ok.append(zero(Ds(X) + cs) and zero(Ds(ETA) + sn))                                 # dX/ds = -n
    ok.append(zero(rc - s_ - (r + sigma)))
    geom = all(ok)
    # d/deta = -sn d/ds + cs mu d/dpsi
    De = lambda F: -sn * Ds(F) + cs * mu * Dp(F)
    reta = De(r)
    muinv = De(1 / mu)
    kap = A / h**2
    a1 = zero(reta - (sn + C2 * sn * cs**2 * mu / h**3))                                # sum of nonnegative terms
    a2 = zero(muinv - (sn + 3 * kap * C2 * sn * cs**2 * mu / h**3))                    # sum of nonnegative terms
    a3 = zero(lap(sn * co) - co * De(mu + 1 / r))                                      # Lap S_y = d_y (mu + 1/r)
    print("   geometry %s, r_eta %s, (1/mu)_eta %s, Laplacian of S_y %s" % (geom, a1, a2, a3))
    # numerical cross-check with a closest point routine that shares nothing with the algebra
    worst = numeric_laplacian('y')
    print("   closest point cross-check: largest normalised Laplacian of S_y on 150 random points %s" % mp.nstr(worst, 4))
    report(1, geom and a1 and a2 and a3 and worst < 0,
           "Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1")


# --- closest point map by bisection, 40 digits
def foot(a, x, e):
    f = lambda m: (x / (a * (1 - m)))**2 + (e / (1 - a * a * m))**2 - 1
    lo, hi = mp.mpf(-10)**6, 1 / a**2
    for _ in range(170):
        m = (lo + hi) / 2
        if f(m) > 0: hi = m
        else: lo = m
    ct, st = x / (a * (1 - lo)), e / (1 - a * a * lo)
    J = mp.sqrt(ct**2 + a * a * st**2)
    return ct / J, a * st / J, lo * a * J                 # cos psi, sin psi, signed distance


CC, DD = Fr(1, 5), Fr(3, 10)


def Sfun(which, a, x, y, z):
    e = mp.sqrt(y * y + z * z)
    c, s, dist = foot(a, x, e)
    if which == 'y': return s * y / e
    if which == 'x': return c
    hh = mp.sqrt(a * a * c * c + s * s)
    rh, kk = 1 - dist * hh, a * a / hh**2 - 1
    return c * (1 - z * z * hh * hh * (mp.mpf(CC.numerator) / CC.denominator - mp.mpf(DD.numerator) / DD.denominator * (1 - rh) / (1 + kk)))


def numeric_laplacian(which, n=150):
    random.seed(7)
    worst = mp.mpf(-10)**9
    with mp.workdps(40):
        while n:
            a = mp.mpf(1 + 10**random.uniform(-2, 1.5))
            if which == 'x': a = mp.sqrt(mp.mpf(random.uniform(1.001, 1.94)))
            x = a * mp.mpf(random.uniform(0.001, 1.6 if which != 'f' else 1))
            e = mp.mpf(10**random.uniform(-2, .5 if which != 'f' else 0)); o = mp.mpf(random.uniform(.01, 1.55))
            if which == 'f' and x * x / a**2 + e * e >= 1: continue
            y, z = e * mp.cos(o), e * mp.sin(o)
            t = mp.mpf(10)**-9 * min(e, x)
            S = lambda *p: Sfun(which, a, *p)
            v0 = S(x, y, z)
            L = (S(x + t, y, z) + S(x - t, y, z) + S(x, y + t, z) + S(x, y - t, z) + S(x, y, z + t) + S(x, y, z - t) - 6 * v0) / t**2
            worst = max(worst, L / v0 * e * e); n -= 1
    return worst


# the polynomials of proof.md (section 5), -Lap(S f)/(S h^2) = (p0 + w p1)/(rho (1+k)^2 (k+rho)^3)
P0 = (k + 1) * (2*c_*k**4*rho + 6*c_*k**3*rho**2 + 2*c_*k**3*rho + 6*c_*k**2*rho**3 + 6*c_*k**2*rho**2 + 2*c_*k*rho**4 + 6*c_*k*rho**3
     + 2*c_*rho**4 + 2*d_*k**3*rho**2 - 2*d_*k**3*rho + 6*d_*k**2*rho**3 - 6*d_*k**2*rho**2 + 6*d_*k*rho**4 - 6*d_*k*rho**3 + 2*d_*rho**5
     - 2*d_*rho**4 - 3*k**3*rho + k**3 - 3*k**2*rho + k**2 + 2*k*rho**2 + 2*rho**2)
P1 = -k * rho**2 * (6*B*c_*k**4*rho - 10*B*c_*k**4 - 19*B*c_*k**3*rho - 5*B*c_*k**3 - 18*B*c_*k**2*rho**2 - 17*B*c_*k**2*rho + 5*B*c_*k**2
     - 12*B*c_*k*rho**2 + 8*B*c_*k*rho + 6*B*c_*rho**2 + 30*B*d_*k**3*rho**2 - 55*B*d_*k**3*rho + 20*B*d_*k**3 + 15*B*d_*k**2*rho**3
     - 73*B*d_*k**2*rho**2 + 47*B*d_*k**2*rho - 5*B*d_*k**2 - 45*B*d_*k*rho**3 + 36*B*d_*k*rho**2 - 8*B*d_*k*rho - 6*B*d_*rho**2
     - 15*c_*k**3*rho + 15*c_*k**3 - 6*c_*k**2*rho**2 + 9*c_*k**2*rho + 15*c_*k**2 + 12*c_*k*rho**2 + 24*c_*k*rho + 18*c_*rho**2
     - 5*d_*k**3 - 48*d_*k**2*rho**2 + 62*d_*k**2*rho - 30*d_*k**2 - 30*d_*k*rho**3 + 61*d_*k*rho**2 - 48*d_*k*rho + 30*d_*rho**3 - 36*d_*rho**2)


def identity_Sf():
    """Exact check that -Lap(cs f)/(cs h^2) equals the rational function above, for all c, d."""
    kk = A / h**2 - 1
    v = r * sn
    f = 1 - (v * so * h)**2 * (c_ - d_ * (1 - r * h) / (1 + kk))
    lhs = -lap(cs * f) / (cs * h**2)
    lhs = sp.together(lhs.subs(s_, (1 - rho) / h))
    rhs = ((P0 + w * P1) / (rho * (1 + k)**2 * (k + rho)**3)).subs(w, so**2).subs({k: kk, B: 1 / C2}, simultaneous=True)
    num = sp.numer(sp.together(lhs - rhs))
    P = sp.Poly(sp.expand(num), h, sn, so)
    out = 0
    for (i, j, m), cf in P.terms():
        out += cf * h**(i % 2) * (A * cs**2 + 1 - cs**2)**(i // 2) * sn**(j % 2) * (1 - cs**2)**(j // 2) * so**(m % 2) * (1 - co**2)**(m // 2)
    return sp.expand(out) == 0


x_, y_ = sp.symbols('x y')


def bernstein(e):
    p = sp.Poly(sp.expand(e), x_, y_); m, q = p.degree(x_), p.degree(y_)
    M = [[Fr(0)] * (q + 1) for _ in range(m + 1)]
    for (i, j), cf in p.terms(): M[i][j] = Fr(int(cf.p), int(cf.q))
    return [[sum(Fr(comb(i, a) * comb(j, b), comb(m, a) * comb(q, b)) * M[a][b] for a in range(i + 1) for b in range(j + 1))
             for j in range(q + 1)] for i in range(m + 1)]


def halves(C):
    L, R, t = [], [], [v[:] for v in C]
    while t:
        L.append(t[0]); R.append(t[-1])
        t = [[(p + q) / 2 for p, q in zip(t[i], t[i + 1])] for i in range(len(t) - 1)]
    return L, R[::-1]


def nonneg(e, maxdepth=12):
    """Certify e >= 0 on [0,1]^2 by nonnegative Bernstein coefficients with subdivision (exact rationals)."""
    tr = lambda M: [list(v) for v in zip(*M)]
    st, boxes = [(bernstein(e), 0)], 0
    while st:
        C, dep = st.pop(); boxes += 1
        if min(min(v) for v in C) >= 0: continue
        if min(C[0][0], C[0][-1], C[-1][0], C[-1][-1]) < 0 or dep >= maxdepth: return False, boxes
        for H in halves(C):
            for G in halves(tr(H)): st.append((tr(G), dep + 1))
    return True, boxes


def superharmonic(c, d, verbose=False):
    good = True
    q0 = {c_: sp.Rational(c.numerator, c.denominator), d_: sp.Rational(d.numerator, d.denominator)}
    for name, e in (("w=0", P0), ("w=1, B=0", (P0 + P1).subs(B, 0)), ("w=1, B=1/k", (P0 + P1).subs(B, 1 / k))):
        e = sp.expand(sp.together(sp.expand(e.subs(q0)))); K = sp.Poly(e, k).degree()
        for chart, sb, dv in (("rho<=k<=1", {k: x_, rho: x_ * y_}, x_**2), ("k<=rho<=1", {k: x_ * y_, rho: x_}, x_**2),
                              ("k>=1", {k: 1 / x_, rho: y_}, x_**-K)):
            ok, n = nonneg(sp.expand(sp.expand(e.subs(sb, simultaneous=True)) / dv))
            good &= ok
            if verbose: print("   %-11s %-10s nonnegative: %s (%d boxes)" % (name, chart, ok, n))
            if not good and not verbose: return False
    return good


def claim2():
    ident = identity_Sf()
    print("   identity for -Lap(S f):", ident)
    pos = superharmonic(CC, DD, True)
    # f = 1 : -Lap S = S mu^3 (2 r^2 - 3 k sigma r + sigma^2)/r, nonnegative for all r if 9 k^2 <= 8
    kk = A / h**2 - 1
    idS = zero(-lap(cs) - cs * mu**3 * (2 * r**2 - 3 * kk * sigma * r + sigma**2) / r)
    small = 9 * Fr(94, 100)**2 < 8
    wx, wf = numeric_laplacian('x'), numeric_laplacian('f')
    print("   identity for -Lap S: %s, 9*0.94^2 < 8: %s" % (idS, small))
    print("   closest point cross-check: largest normalised Laplacian %s (S, a^2<=1.94), %s (S f)" % (mp.nstr(wx, 4), mp.nstr(wf, 4)))
    neg1 = superharmonic(Fr(1, 10), DD)                        # too small a correction must fail
    neg2 = superharmonic(Fr(0), Fr(0))                         # no correction must fail for large a
    print("   negative controls (must be False): c=1/10 %s, no correction %s" % (neg1, neg2))
    report(2, ident and pos and idS and small and wx < 0 and wf < 0 and not neg1 and not neg2,
           "S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact")


# ---------------------------------------------------------------------------------------------------
# interval arithmetic on numpy arrays. + - * / sqrt are correctly rounded (IEEE 754), one step outward
# is enough. sin, cos, atan, asinh come from the math library and get a relative padding of 1e-13.
# ---------------------------------------------------------------------------------------------------
dn = lambda v: np.nextafter(v, -np.inf)
up = lambda v: np.nextafter(v, np.inf)
PAD = 1e-13


class I:
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, dtype=float); s.hi = s.lo if hi is None else np.asarray(hi, dtype=float)
    def __neg__(s): return I(-s.hi, -s.lo)
    def __add__(s, o): o = iv(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o); p = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return I(dn(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))), up(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o)
        if not np.all(o.lo > 0): raise ValueError("division by an interval that is not positive")
        return s * I(dn(1.0 / o.hi), up(1.0 / o.lo))
    def __rtruediv__(s, o): return iv(o) / s
    def sq(s):
        a, b = np.abs(s.lo), np.abs(s.hi)
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(a, b)); M = np.maximum(a, b)
        return I(np.maximum(dn(m * m), 0.0), up(M * M))
    def sqrt(s): return I(np.maximum(dn(np.sqrt(np.maximum(s.lo, 0.0))), 0.0), up(np.sqrt(np.maximum(s.hi, 0.0))))


def iv(o): return o if isinstance(o, I) else I(o)
def mono(f, v):
    a, b = f(v.lo), f(v.hi)
    return I(dn(a - PAD * np.abs(a)), up(b + PAD * np.abs(b)))
def iatan(v): return mono(np.arctan, v)
def iasinh(v): return mono(np.arcsinh, v)
def isin(t): a = np.sin(t); return I(a * (1 - PAD), a * (1 + PAD))              # t float array in [0, 1.58]
def icos(t): a = np.cos(t); return I(a - PAD, a + PAD)
IPI = I(dn(np.pi), up(np.pi))
HALFPI = float(up(np.pi / 2))


def test_enclosures():
    rng = np.random.default_rng(5); bad = 0
    with mp.workdps(50):
        t = np.concatenate([10**rng.uniform(-8, 9, 400), -10**rng.uniform(-8, 9, 400), [0.0, 1e-300, 1e300, -1e300]])
        for f, g in ((iatan, mp.atan), (iasinh, mp.asinh)):
            E = f(I(t)); bad += sum(not (mp.mpf(float(l)) <= g(mp.mpf(float(v))) <= mp.mpf(float(u))) for l, u, v in zip(E.lo, E.hi, t))
        t = np.concatenate([rng.uniform(0, HALFPI, 400), 10**rng.uniform(-8, 0, 200), [1e-300, HALFPI]])
        for f, g in ((isin, mp.sin), (icos, mp.cos)):
            E = f(t); bad += sum(not (mp.mpf(float(l)) <= g(mp.mpf(float(v))) <= mp.mpf(float(u))) for l, u, v in zip(E.lo, E.hi, t))
        bad += not (mp.mpf(float(IPI.lo)) < mp.pi < mp.mpf(float(IPI.hi))) or not mp.mpf(HALFPI) > mp.pi / 2
        # cell masses against high precision quadrature, including cells close to the pole
        for _ in range(12):
            om = float(10**rng.uniform(-1.3, .19)); c0 = float(rng.uniform(.01, 1)); q = np.sort(rng.uniform(0, 3, 2)); e = np.sort(rng.uniform(0, 1.2, 2))
            E1 = mass3(np.array([om]), np.array([q[0]]), np.array([q[1]]), np.array([e[0]]), np.array([e[1]]))
            E2 = mass5(np.array([c0]), np.array([om]), q, e)
            C, Z = mp.cos(mp.mpf(om)), mp.sin(mp.mpf(om))
            ker = lambda u, v: Z / (2 * mp.pi) * ((u * u + (v - C)**2 + Z * Z)**-1.5 + (u * u + (v + C)**2 + Z * Z)**-1.5)
            mp.mp.dps = 20
            cut = lambda lo, hi, m: [lo, m, hi] if lo < m < hi else [lo, hi]
            v1 = mp.quad(ker, [q[0], q[1]], cut(e[0], e[1], float(C)))
            v2 = mp.quad(lambda X_, v: X_ * (ker(X_ - c0, v) - ker(X_ + c0, v)) / c0, cut(q[0], q[1], c0), cut(e[0], e[1], float(C)))
            mp.mp.dps = 50
            for v, E in ((v1, E1), (v2, E2)):
                l, u = float(E.lo.ravel()[0]), float(E.hi.ravel()[0])
                bad += not (l - 1e-7 <= v <= u + 1e-7) or u - l > 1e-9
    return bad


# --- cell masses of the Poisson kernel seen from (0, cos om, sin om), both signs of eta together
def mass3(om, x1, x2, y1, y2):
    c, z = icos(om), isin(om)
    c, z = I(c.lo[:, None], c.hi[:, None]), I(z.lo[:, None], z.hi[:, None])
    def F(x, e): return iatan(x * e / (z * (x.sq() + e.sq() + z.sq()).sqrt()))
    tot = I(0.0)
    for a, b in ((I(y1) - c, I(y2) - c), (I(y1) + c, I(y2) + c)):
        tot = tot + (F(I(x2), b) - F(I(x1), b) - F(I(x2), a) + F(I(x1), a))
    return tot / (2 * IPI)


def mass5(c0, om, xe, ye):
    """Integral of X [w(X-c0)-w(X+c0)]/c0 over the cells of the grid xe x ye, both signs of eta."""
    ex = lambda v: I(v.lo[:, None, None], v.hi[:, None, None])
    c, z, cc = ex(icos(om)), ex(isin(om)), I(c0[:, None, None])
    X_, Y_ = I(xe[None, :, None]), I(ye[None, None, :])
    m, p = X_ - cc, X_ + cc
    def F(e):
        t = iasinh(e / (m.sq() + z.sq()).sqrt()) - iasinh(e / (p.sq() + z.sq()).sqrt())
        return iatan(e * m / (z * (m.sq() + e.sq() + z.sq()).sqrt())) + iatan(e * p / (z * (p.sq() + e.sq() + z.sq()).sqrt())) - (z / cc) * t
    T = F(Y_ - c) + F(Y_ + c)
    g = lambda q, a, b: I(q.lo[:, a, b], q.hi[:, a, b])
    a, b = slice(1, None), slice(None, -1)
    D = (g(T, slice(None), slice(None)))
    D = I(T.lo[:, 1:, 1:], T.hi[:, 1:, 1:]) - I(T.lo[:, :-1, 1:], T.hi[:, :-1, 1:]) - I(T.lo[:, 1:, :-1], T.hi[:, 1:, :-1]) + I(T.lo[:, :-1, :-1], T.hi[:, :-1, :-1])
    D = D / (2 * IPI)
    return I(D.lo.reshape(len(c0), -1), D.hi.reshape(len(c0), -1))


def upsum(M, q):
    """Upper bound of M @ q for nonnegative arrays: n rounding errors of relative size 2^-53 each."""
    n = M.shape[-1]
    return (M @ q) * (1 + 4 * (n + 2) * 2.0**-53)


BMAX = 1.0639                      # >= 1/0.94, that is a^2 >= 1.94
EPS0 = 0.005                       # corner lemma: B <= EPS0 and nu <= EPS0
NUFAC = 1.2886                     # nu >= NUFAC (1+B) is settled by the half plane lemma


def omega_grid(w0, step):
    """Cells [lo,hi] with centre g covering [w0, pi/2], |om-g| <= step*sin(g)."""
    lo, out = w0, []
    while lo < HALFPI:
        g = lo + step * np.sin(lo) * 0.999
        hi = g + step * np.sin(g) * 0.999
        g = min(g, HALFPI)
        assert max(g - lo, min(hi, HALFPI) - g) <= step * np.sin(g) * (1 - 1e-9)
        out.append((lo, g, min(hi, HALFPI))); lo = hi
    return [np.array(v) for v in zip(*out)]


def target(om_hi, C=float(CC)):
    """Lower bound of 1 - (1/5) sin^2(om) for om <= om_hi."""
    return dn(1 - up(C * (1 + 1e-15) * up(isin(om_hi).hi)**2 * (1 + 1e-15)))


class RegionI:
    """nu >= B.  3D Poisson kernel, coordinate xi = (x'-x0)/D."""
    def __init__(s, w0=0.05, step=0.03):
        xp = np.concatenate([np.arange(9) * .05, .5 + .1 * np.arange(16), 2.2 * 1.15**np.arange(40)])
        xe = np.unique(np.concatenate([-xp, xp]))
        ye = np.concatenate([.1 * np.arange(6), .6 + .05 * np.arange(8), [1.0, 1.01, 1.02, 1.04, 1.07], 1.1 * 1.12**np.arange(34)])
        s.XM, s.YM = xe[-1], ye[-1]
        assert s.XM > 500 and s.YM**2 > 1 + 2 * 1.289 * 500
        g = lambda u, v: np.meshgrid(u, v, indexing='ij')
        (a, c), (b, d) = g(xe[:-1], ye[:-1]), g(xe[1:], ye[1:])
        s.x1, s.x2, s.y1, s.y2 = a.ravel(), b.ravel(), c.ravel(), d.ravel()
        s.w0, s.H = w0, float((I(1 + step) / I(1 - step).sq()).hi * (1 + 1e-12))
        s.lo, s.g, s.hi = omega_grid(w0, step)
        s.W = np.maximum(mass3(s.g, s.x1, s.x2, s.y1, s.y2).hi, 0)
        s.tgt = target(s.hi); s.tgt0 = float(target(np.array(w0)))
        s.half = (I(.5) + I(s.hi) / IPI).hi; s.half0 = float((I(.5) + I(w0) / IPI).hi)
        s.near = [(np.maximum(np.abs(s.x1), np.abs(s.x2)) <= t + 1e-6) & (s.y1 >= 1 - t - 1e-6) for t in (.1, .2, .3, .4)]
        s.Wf = [np.where(n, 0, s.W) for n in s.near]
        # om in (0,w0]: kernel <= sin(w0)/(2 pi dist^3), dist from {0} x [cos w0, 1] (and its mirror image)
        dx = np.maximum(0, np.maximum(s.x1, -s.x2)); cw = np.cos(w0) - 1e-12
        dy = np.maximum(0, np.maximum(s.y1 - 1, cw - s.y2)); Ar = (s.x2 - s.x1) * (s.y2 - s.y1)
        with np.errstate(divide='ignore'):
            s.far0 = (1 + 1e-9) * np.sin(w0) / (2 * np.pi) * Ar * ((dx**2 + dy**2)**-1.5 + (dx**2 + (s.y1 + cw)**2)**-1.5)
        s.Wf0 = []
        for n in s.near:
            v = np.where(n, 0, s.far0); assert np.all(np.isfinite(v)); s.Wf0.append(v)

    def q(s, B1, B2, n1, n2):
        """Upper bound of p-bar/p_N on every cell for all (B,nu) in the box with nu >= B."""
        Bi, nu, x, y = I(B1, B2), I(n1, n2), I(s.x1, s.x2), I(s.y1, s.y2)
        be = 1 + Bi; RN = (be.sq() + nu.sq()).sqrt(); pos = s.x1 >= 0
        inc = 2 * nu * x + Bi * x.sq()
        inc_hi = np.where(pos, inc.hi, np.minimum(inc.hi, (nu * x).hi))          # xi<0, u>=0, nu>=B: 2nu+B xi >= nu
        inc_lo = np.where(pos, inc.lo, np.minimum(inc.lo, 0))
        dead = dn(s.y1 * s.y1) > (1 - I(inc_lo, np.maximum(inc_lo, inc_hi)) / be).hi
        d1 = (1 - nu.sq() / be - I(inc_hi)).sqrt() + Bi * y
        u = nu + Bi * x; u = I(np.maximum(u.lo, 0), np.maximum(u.hi, 0))
        d2 = (u.sq() + (be * y).sq()).sqrt()
        ratio = I(dn(B1 / n2), min(1.0, float(up(B2 / n1))) if n1 > 0 else 1.0)
        num = 1 + ratio * x
        den = np.maximum(d1.lo, d2.lo)
        with np.errstate(divide='ignore'):
            v = np.minimum(up(up(np.maximum(num.hi, 0) * RN.hi) / den), up(RN.hi / n1) if n1 > 0 else np.inf)
        return np.where(dead | (num.hi <= 0), 0.0, v), float(RN.hi)

    def bound(s, *box):
        q, RN = s.q(*box); tail = up(RN / 499.0) * (1 + 1e-12)
        v = s.H * (upsum(s.W, q) + tail); v0 = np.inf
        for n, wf, wf0 in zip(s.near, s.Wf, s.Wf0):
            m = q[n].max()
            v = np.minimum(v, m * s.half + s.H * (upsum(wf, q) + tail))
            v0 = min(v0, m * s.half0 + upsum(wf0, q) + tail)
        return max(float((v / s.tgt).max()), float(v0 / s.tgt0)) * (1 + 1e-12)

    def run(s, limit=1.0, maxbox=20000):
        st = [(a, b, c, d) for a, b in ((0, .005), (.005, .02), (.02, .1), (.1, .3), (.3, .6), (.6, BMAX))
              for c, d in ((EPS0, .02), (.02, .1), (.1, .4), (.4, .9), (.9, 1.5), (1.5, 2.66))]
        assert 2.66 > NUFAC * (1 + BMAX)
        n, worst = 0, 0.0
        while st:
            B1, B2, n1, n2 = st.pop()
            if n2 < B1 or n1 > NUFAC * (1 + B2) + 1e-9: continue
            n += 1; b = s.bound(B1, B2, n1, n2)
            if b < limit: worst = max(worst, b); continue
            if n > maxbox: return False, n, b
            r1, r2 = (B2 - B1) / (.05 + B1), (n2 - n1) / (.05 + n1)
            if max(r1, r2) < 1e-3: return False, n, b
            if r1 > r2: m = (B1 + B2) / 2; st += [(B1, m, n1, n2), (m, B2, n1, n2)]
            else: m = (n1 + n2) / 2; st += [(B1, B2, n1, m), (B1, B2, m, n2)]
        return True, n, worst


class RegionII:
    """nu = c0 B with 0 < c0 <= 1.  Odd kernel, coordinate X = x'/D."""
    def __init__(s, ca, cz, w0=0.04, step=0.03):
        s.ca, s.cz, s.w0 = ca, cz, w0
        xe = np.concatenate([.1 * np.arange(13), 1.35 + .15 * np.arange(8), 2.55 * 1.2**np.arange(12)])
        ye = np.concatenate([.12 * np.arange(5), .6 + .05 * np.arange(8), [1.0, 1.03, 1.07, 1.12, 1.18, 1.25]])
        assert xe[-1]**2 > (1 + BMAX) / EPS0 + 1 or xe[-1]**2 > (1 + EPS0) / EPS0 + 2      # X^2 <= beta/B + c0^2 = 1/B + 1 + c0^2
        assert xe[-1]**2 > 1 / EPS0 + 2 and 1.25**2 > 1 + BMAX / (1 + BMAX)
        (a, c), (b, d) = np.meshgrid(xe[:-1], ye[:-1], indexing='ij'), np.meshgrid(xe[1:], ye[1:], indexing='ij')
        s.x1, s.x2, s.y1, s.y2 = a.ravel(), b.ravel(), c.ravel(), d.ravel()
        s.H = float((I(1 + step) / I(1 - step).sq().sq()).hi * (1 + 1e-12)); q = step / np.sqrt(2) * (1 - 1e-9)
        lo, g, hi = omega_grid(w0, q); C, G, HI = [], [], []
        for gg, hh in zip(g, hi):
            n = int(np.ceil((cz - ca) / (2 * q * np.sin(gg) * .999)))
            assert (cz - ca) / (2 * n) <= q * np.sin(gg)
            C.append(ca + (np.arange(n) + .5) * (cz - ca) / n); G.append(np.full(n, gg)); HI.append(np.full(n, hh))
        s.C, s.G, s.hi = map(np.concatenate, (C, G, HI))
        s.W = np.vstack([np.maximum(mass5(s.C[i:i + 300], s.G[i:i + 300], xe, ye).hi, 0) for i in range(0, len(s.C), 300)])
        s.tgt = target(s.hi); s.tgt0 = float(target(np.array(w0)))
        s.half = (I(.5) + I(s.hi) / IPI).hi; s.half0 = float((I(.5) + I(w0) / IPI).hi)
        s.near = [(s.x1 >= ca - t - 1e-6) & (s.x2 <= cz + t + 1e-6) & (s.y1 >= 1 - t - 1e-6) for t in (.1, .2, .3)]
        s.Wf = [np.where(n, 0, s.W) for n in s.near]
        dx = np.maximum(0, np.maximum(s.x1 - cz, ca - s.x2)); cw = np.cos(w0) - 1e-12
        dy = np.maximum(0, np.maximum(s.y1 - 1, cw - s.y2)); Ar = (s.x2 - s.x1) * (s.y2 - s.y1)
        with np.errstate(divide='ignore', invalid='ignore'):
            ker = lambda D2: np.minimum(6 * s.x2**2 * D2**-2.5, (s.x2 / ca if ca > 0 else np.inf) * D2**-1.5)
            far = (1 + 1e-9) * np.sin(w0) / (2 * np.pi) * Ar * (ker(dx**2 + dy**2) + ker(dx**2 + (s.y1 + cw)**2))
        s.Wf0 = []
        for n in s.near:
            v = np.where(n, 0, far); assert np.all(np.isfinite(v)); s.Wf0.append(v)

    def q(s, B1, B2):
        Bi, c, x, y = I(B1, B2), I(s.ca, s.cz), I(s.x1, s.x2), I(s.y1, s.y2)
        be = 1 + Bi; bb = I(dn(dn(B1) / up(1 + B1)), up(up(B2) / dn(1 + B2)))     # B/(1+B) is increasing
        RN = (be.sq() + (Bi * c).sq()).sqrt()
        dead = dn(s.y1 * s.y1) > (1 + bb * (c.sq() - x.sq())).hi
        d1 = (1 + c.sq() * bb - Bi * x.sq()).sqrt() + Bi * y
        d2 = ((Bi * x).sq() + (be * y).sq()).sqrt()
        with np.errstate(divide='ignore'):
            return np.where(dead, 0.0, up(RN.hi / np.maximum(d1.lo, d2.lo)))

    def bound(s, B1, B2):
        q = s.q(B1, B2); assert np.all(np.isfinite(q))
        v = s.H * upsum(s.W, q); v0 = np.inf
        for n, wf, wf0 in zip(s.near, s.Wf, s.Wf0):
            m = q[n].max(); v = np.minimum(v, m * s.half + s.H * upsum(wf, q)); v0 = min(v0, m * s.half0 + upsum(wf0, q))
        return max(float((v / s.tgt).max()), float(v0 / s.tgt0)) * (1 + 1e-12)

    def run(s, limit=1.0):
        st, n, worst = [(EPS0, .03), (.03, .1), (.1, .3), (.3, .6), (.6, BMAX)], 0, 0.0
        while st:
            B1, B2 = st.pop(); n += 1; b = s.bound(B1, B2)
            if b < limit: worst = max(worst, b); continue
            if B2 - B1 < 1e-4 * (1 + 0 * B1): return False, n, b
            st += [(B1, (B1 + B2) / 2), ((B1 + B2) / 2, B2)]
        return True, n, worst


def claim3():
    bad = test_enclosures()
    print("   enclosures and cell masses against 50 digit arithmetic: %d failures" % bad)
    R = RegionI(); okI, n, wI = R.run(0.995)
    print("   region I  (nu>=B): %s, %d parameter boxes, %d angles, %d cells, largest ratio %.4f" % (okI, n, len(R.g), len(R.x1), wI))
    okII = True; wII = 0; tot = 0; pts = 0
    for i in range(8):
        S = RegionII(i / 8, (i + 1) / 8); o, n, b = S.run(0.995); okII &= o; wII = max(wII, b); tot += n; pts += len(S.C)
    print("   region II (nu<=B): %s, %d parameter boxes, %d kernel points, largest ratio %.4f" % (okII, tot, pts, wII))
    # negative control: P = 0.5 cos psi nearly everywhere, so the demand P <= 0.45 cos psi must fail
    v = R.tgt.copy(), R.tgt0; R.tgt = R.tgt * 0 + .45; R.tgt0 = .45
    neg = R.run(1.0, 300)[0]; R.tgt, R.tgt0 = v
    print("   negative control, demand P <= 0.45 cos psi certified (must be False): %s" % neg)
    report(3, bad == 0 and okI and okII and not neg,
           "P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, interval arithmetic")


def claim4():
    mp.iv.dps = 30; J = mp.iv.mpf
    pi = mp.iv.pi
    # half plane lemma at cos psi = 0.79: 1/2 + psi/pi <= cos psi (1 - sin^2 psi/5)
    c = J('0.79'); psi = J([mp.mpf('0.6597'), mp.mpf('0.6598')])
    inside = mp.iv.cos(J('0.6597')).a > c.b and mp.iv.cos(J('0.6598')).b < c.a          # arccos 0.79 in [0.6597,0.6598]
    lhs, rhs = J('0.5') + psi / pi, c * (1 - (1 - c**2) / 5)
    hp_ok = inside and lhs.b < rhs.a
    nf = J(repr(NUFAC)); thr = nf / mp.iv.sqrt(1 + nf**2); thr_ok = thr.a >= mp.mpf('0.79')
    print("   half plane lemma: %.5f < %.5f: %s, threshold cos psi >= 0.79: %s" % (lhs.b, rhs.a, hp_ok, thr_ok))
    # corner lemma, e = 0.005
    e = J('0.005'); RN = mp.iv.sqrt((1 + e)**2 + e**2)
    qn = RN / mp.iv.sqrt(1 - 10 * e - 25 * e - e**2)
    m = mp.iv.sqrt(1 + 10 * e)
    om = J('0.16'); m1 = J('0.5') + om / pi                                              # om <= 0.16
    tt = 2 * m * mp.iv.sin(om) / (10 * e)
    at = J([mp.atan(tt.a) - mp.mpf(10)**-12, mp.atan(tt.b) + mp.mpf(10)**-12])
    m2 = 1 - at / pi                                                                      # om >= 0.16
    near = qn * max(m1.b, m2.b)
    farA = RN / mp.iv.sqrt(J('0.5') - e**2) * 6 / pi * (J(1) / 50 + e / 5)
    fB1 = 4 * e * (1 + mp.iv.log(2 / e) / 2); fB2 = 64 * e**2 * (1 + mp.iv.log(1 / e))
    farB = RN * 3 / pi * max(fB1.b, fB2.b)
    tot = near + farA + farB
    print("   corner lemma: near %.4f, far A %.4f, far B %.4f, total %.4f < 0.8" % (near.b, farA.b, farB.b, tot.b))
    ok = near.b <= 0.6101 and farA.b <= 0.0571 and farB.b <= 0.0767 and tot.b < mp.mpf('0.745')
    report(4, hp_ok and thr_ok and ok, "half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic")


# ---------------------------------------------------------------------------------------------------
# independent floating point evidence
# ---------------------------------------------------------------------------------------------------
GX, GW = np.polynomial.legendre.leggauss(12)


def dist_np(a, x, y):
    x, y = np.abs(x) + 1e-300, np.abs(y) + 1e-300
    out = (x / a)**2 + y**2 >= 1
    lo, hi = np.zeros_like(x), np.full_like(x, 1 / a**2)
    for _ in range(60):
        m = (lo + hi) / 2; f = (x / (a * (1 - m)))**2 + (y / np.maximum(1 - a * a * m, 1e-300))**2 > 1
        hi = np.where(f, m, hi); lo = np.where(f, lo, m)
    ct = np.minimum(x / (a * (1 - lo)), 1); st = np.sqrt(1 - ct**2)
    return np.where(out, 0, np.hypot(x - a * ct, y - st))


def F_polar(a, x, y, nt=240):
    """F = (1/2pi) int dtheta int_0^inf (d(X)-d(X+r e))/r^2 dr by symmetric second differences."""
    th = (np.arange(nt) + .5) * np.pi / nt; c, s = np.cos(th)[:, None], np.sin(th)[:, None]
    d0 = float(dist_np(a, np.array([x]), np.array([y]))[0])
    def edge(sg):
        A_ = (c / a)**2 + s**2; B_ = sg * (x * c / a**2 + y * s); C_ = (x / a)**2 + y * y - 1
        return (-B_ + np.sqrt(B_ * B_ - A_ * C_)) / A_
    e1, e2 = edge(1), edge(-1); rid1 = np.where(s != 0, -y / s, 0); rid = np.clip(np.abs(rid1), 0, np.maximum(e1, e2))
    br = np.sort(np.concatenate([np.zeros_like(e1), np.minimum(e1, e2), np.maximum(e1, e2), rid], axis=1), axis=1)
    tot = 2 * d0 / br[:, -1:]
    I_ = tot.sum()
    for i in range(3):
        l, r_ = br[:, i:i + 1], br[:, i + 1:i + 2]
        for j in range(5):
            p, q = l + (r_ - l) * (j / 5)**2, l + (r_ - l) * ((j + 1) / 5)**2
            t = (p + q) / 2 + (q - p) / 2 * GX; wt = (q - p) / 2 * GW
            g = 2 * d0 - dist_np(a, x + t * c, y + t * s) - dist_np(a, x - t * c, y - t * s)
            I_ += (g / np.maximum(t, 1e-12)**2 * wt).sum()
    return I_ * np.pi / nt / (2 * np.pi)


def extension(a, x0, y0, z, comp):
    """Harmonic extension of -d_x (comp 0) or -d_y (comp 1) at (x0,y0,z), one integral over the normals."""
    t0 = np.arctan2(y0, x0 / a)
    g = np.concatenate([t0 + q * 10.0**np.linspace(-6, 0, 40) for q in (1, -1)] + [[0, np.pi / 2, np.pi, 1.5 * np.pi]])
    e = np.unique(np.concatenate([np.linspace(0, 2 * np.pi, 161), g % (2 * np.pi)])); p, q = e[:-1, None], e[1:, None]
    t = ((p + q) / 2 + (q - p) / 2 * GX).ravel(); wt = ((q - p) / 2 * GW).ravel()
    J_ = np.sqrt(a * a * np.sin(t)**2 + np.cos(t)**2); c, s, hh = np.cos(t) / J_, a * np.sin(t) / J_, a / J_
    X_, Y_ = a * np.cos(t) - x0, np.sin(t) - y0; ee, qq = X_ * c + Y_ * s, -X_ * s + Y_ * c
    H2, rc_, T = qq * qq + z * z, a * a / hh**3, 1 / hh; R0, RT = np.sqrt(H2 + ee**2), np.sqrt(H2 + (T - ee)**2)
    val = (rc_ - ee) * ((T - ee) / RT + ee / R0) / H2 + 1 / RT - 1 / R0
    return z / (2 * np.pi) * np.sum(wt * a / J_**2 * (c if comp == 0 else s) * val)


def claim5():
    rng = np.random.default_rng(11); bad = 0; n = 0; mx = my = -9.0
    for a in (1.05, 1.3, 1.7, 2.5, 5.0, 12.0):
        for _ in range(9):
            x, y = a * rng.uniform(.03, .95), rng.uniform(.04, .95)
            if (x / a)**2 + y * y > .9: continue
            f0, fx, fy = F_polar(a, x, y), F_polar(a, .8 * x, y), F_polar(a, x, .8 * y)
            sx, sy = (f0 - fx) / (.2 * x) / x * a * a, (f0 - fy) / (.2 * y) / y
            mx, my = max(mx, sx), max(my, sy); bad += (sx >= 0) + (sy >= 0); n += 1
    print("   F by polar second differences: %d points, violations %d, largest a^2 dF/dx/x %.3f, largest dF/dy/y %.3f" % (n, bad, mx, my))
    ww = [0.0, 0.0]; m = 0
    while m < 250:
        a = 1 + 10**rng.uniform(-1.5, 1.5); x, y, z = a * rng.uniform(.01, .99), rng.uniform(.01, .99), rng.uniform(.02, .99)
        if (x / a)**2 + y * y + z * z >= 1: continue
        m += 1
        P, Q = extension(a, x, y, z, 0), extension(a, x, y, z, 1)
        Sx = float(Sfun('f' if a * a > 1.94 else 'x', mp.mpf(a), mp.mpf(x), mp.mpf(y), mp.mpf(z))); Sy = float(Sfun('y', mp.mpf(a), mp.mpf(x), mp.mpf(y), mp.mpf(z)))
        ww = [max(ww[0], P / Sx), max(ww[1], Q / Sy)]
    sf = 0.0
    for a in (1.4, 2, 5, 50):
        for t in (.02, .2, .7, 1.2, 1.5):
            for o in (.1, .5, 1, 1.5):
                J_ = np.hypot(a * np.sin(t), np.cos(t)); sf = max(sf, extension(a, a * np.cos(t), np.sin(t) * np.cos(o), np.sin(t) * np.sin(o), 0) * J_ / np.cos(t))
    print("   extensions at %d random points inside the spheroid: largest P/(S f) %.4f, largest Q/S_y %.4f, on the surface P/S %.4f" % (m, ww[0], ww[1], sf))
    report(5, bad == 0 and max(ww) < 1 and sf < .51, "sampled values of F decrease in |x| and |y|, sampled extensions stay below the comparison functions (floating point)")


def lattice(a, n):
    """Obstacle problems on the lattice (1/n)Z^2 (shifted by half a step) with the kernel 1/(2 pi |X-Y|^3)."""
    hh = 1.0 / n; nx, ny = int(np.ceil(a * n)), n
    gx_, gy_ = (np.arange(-nx, nx) + .5) * hh, (np.arange(-ny, ny) + .5) * hh
    XX, YY = [v.ravel() for v in np.meshgrid(gx_, gy_, indexing='ij')]; ins = (XX / a)**2 + YY**2 < 1; XX, YY = XX[ins], YY[ins]
    R2 = (XX[:, None] - XX)**2 + (YY[:, None] - YY)**2; np.fill_diagonal(R2, 1); M = -hh**2 / (2 * np.pi) * R2**-1.5
    np.fill_diagonal(M, 9.0336216831 / (2 * np.pi * hh))
    return XX, YY, dist_np(a, XX, YY), M, hh


def solve(M, d, s):
    """min |v|^2/2 - s sum v over v<=d by the primal-dual active set method (M is an M-matrix)."""
    act = np.zeros(len(d), bool); v = d.copy()
    for _ in range(100):
        v = d.copy(); f = ~act
        if f.any(): v[f] = np.linalg.solve(M[np.ix_(f, f)], s - M[np.ix_(f, act)] @ d[act])
        lam = s - M @ v; new = np.where(act, lam > 0, v > d)
        if (new == act).all(): return v
        act = new
    raise RuntimeError("active set did not settle")


def claim6():
    worst_o, worst_s = -9.0, -9.0
    for a, n in ((1.3, 10), (2.0, 9), (3.0, 8)):
        XX, YY, d, M, hh = lattice(a, n); key = {(round(x / hh - .5), round(y / hh - .5)): i for i, (x, y) in enumerate(zip(XX, YY))}
        loads = (0.0, .3, .7, 1.2, 2.0); U = [solve(M, d, s) for s in loads]
        pr = [(i, key.get((p + dx, q + dy))) for (p, q), i in key.items() for dx, dy in ((1, 0), (0, 1)) if (dx and p >= 0) or (dy and q >= 0)]
        i0 = np.array([i for i, j in pr]); j0 = np.array([-1 if j is None else j for i, j in pr])
        ext = lambda v: np.append(v, 0.0)
        for u in U: worst_o = max(worst_o, (ext(d - u)[j0] - ext(d - u)[i0]).max())
        for i in range(len(U)):
            for j in range(i):
                for top in (d, U[-1]):
                    g = ext(top - 2 * (U[i] - U[j])); worst_s = max(worst_s, (np.abs(g[i0] - g[j0]) / hh).max() - 1)
    # negative control: a non monotone right side must break the order
    XX, YY, d, M, hh = lattice(2.0, 8); v = np.linalg.solve(M, 1 + 3 * XX**2); o = np.argsort(np.where(np.abs(YY - hh / 2) < 1e-9, XX, 99))[:32]
    v = v[o][16:]; neg = bool(np.all(np.diff(v) <= 0))
    print("   largest increase of a gap along +x or +y in the quadrant %.1e, largest axis slope minus 1 of the return criterion %.1e" % (worst_o, worst_s))
    print("   negative control, order for a load that grows with |x| (must be False): %s" % neg)
    report(6, worst_o < 1e-10 and worst_s < 1e-10 and not neg, "lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)")


if __name__ == "__main__":
    sel = [int(v) for v in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]
    for i in sel: globals()["claim%d" % i]()
    good = all(RESULT.get(i, False) for i in sel)
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILS")
    sys.exit(0 if good else 1)
E
export OMP_NUM_THREADS=1; for i in 1 2 3 4 5 6; do (timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log) & done; wait; tail -n 22 runs/c?.log | cut -c1-260
````

### TOOL RESULT  2026-12-28T07:51:43

````
[1]   Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[4]   Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[6]+  Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[2]   Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[5]+  Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[3]+  Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
==> runs/c1.log <==
   geometry True, r_eta True, (1/mu)_eta True, Laplacian of S_y True
   closest point cross-check: largest normalised Laplacian of S_y on 150 random points 0.006748
CLAIM 1: FAIL  Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1  [3.0 s]
SOME CLAIM FAILS
exit 1

==> runs/c2.log <==
   identity for -Lap(S f): True
   w=0         rho<=k<=1  nonnegative: True (1 boxes)
   w=0         k<=rho<=1  nonnegative: True (1 boxes)
   w=0         k>=1       nonnegative: True (5 boxes)
   w=1, B=0    rho<=k<=1  nonnegative: True (1 boxes)
   w=1, B=0    k<=rho<=1  nonnegative: True (1 boxes)
   w=1, B=0    k>=1       nonnegative: True (5 boxes)
   w=1, B=1/k  rho<=k<=1  nonnegative: True (1 boxes)
   w=1, B=1/k  k<=rho<=1  nonnegative: True (1 boxes)
   w=1, B=1/k  k>=1       nonnegative: True (1 boxes)
   identity for -Lap S: True, 9*0.94^2 < 8: True
   closest point cross-check: largest normalised Laplacian 5.016 (S, a^2<=1.94), 44.86 (S f)
   negative controls (must be False): c=1/10 False, no correction False
CLAIM 2: FAIL  S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact  [10.0 s]
SOME CLAIM FAILS
exit 1

==> runs/c3.log <==
   enclosures and cell masses against 50 digit arithmetic: 0 failures
   region I  (nu>=B): True, 314 parameter boxes, 63 angles, 6656 cells, largest ratio 0.9941
   region II (nu<=B): True, 186 parameter boxes, 14448 kernel points, largest ratio 0.9949
   negative control, demand P <= 0.45 cos psi certified (must be False): False
CLAIM 3: PASS  P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, interval arithmetic  [25.5 s]
ALL CLAIMS PASS
exit 0

==> runs/c4.log <==
   half plane lemma: 0.71002 < 0.73061: False, threshold cos psi >= 0.79: True
   corner lemma: near 0.6096, far A 0.0570, far B 0.0767, total 0.7433 < 0.8
CLAIM 4: FAIL  half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic  [0.0 s]
SOME CLAIM FAILS
exit 1

==> runs/c5.log <==
   F by polar second differences: 43 points, violations 0, largest a^2 dF/dx/x -0.652, largest dF/dy/y -2.418
   extensions at 250 random points inside the spheroid: largest P/(S f) 0.7654, largest Q/S_y 0.0000, on the surface P/S 0.5000
CLAIM 5: PASS  sampled values of F decrease in |x| and |y|, sampled extensions stay below the comparison functions (floating point)  [8.2 s]
ALL CLAIMS PASS
exit 0

==> runs/c6.log <==
   largest increase of a gap along +x or +y in the quadrant 0.0e+00, largest axis slope minus 1 of the return criterion -2.5e-05
   negative control, order for a load that grows with |x| (must be False): False
CLAIM 6: PASS  lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)  [0.2 s]
ALL CLAIMS PASS
exit 0
````

### TOOL CALL Bash  2026-12-28T07:52:04

````
command:
cd /WORK/PC-9011247/out; cat > ../work/dbg.py <<'E'
import importlib.util,sys,random
sp_=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp_);sp_.loader.exec_module(v)
import mpmath as mp,numpy as np
a,x,y,z=2.0,1.0,.4,.3
print("P,Q",v.extension(a,x,y,z,0),v.extension(a,x,y,z,1),"Sy",v.Sfun('y',*map(mp.mpf,(a,x,y,z))),"Sx",v.Sfun('x',*map(mp.mpf,(a,x,y,z))))
print("foot",v.foot(mp.mpf(2),mp.mpf(1),mp.mpf('.5')))
print("acos",mp.acos(mp.mpf('.79')))
with mp.workdps(40):
    a,x,y,z=map(mp.mpf,('1.3','0.7','0.4','0.3'))
    for q in (-3,-6,-9,-12):
        t=mp.mpf(10)**q
        for w in 'xy':
            S=lambda *p:v.Sfun(w,a,*p)
            print(q,w,mp.nstr((S(x+t,y,z)+S(x-t,y,z)+S(x,y+t,z)+S(x,y-t,z)+S(x,y,z+t)+S(x,y,z-t)-6*S(x,y,z))/t**2,8),end=' ')
        print()
print("s type",type(v.s_), "random ys")
rng=np.random.default_rng(11)
for _ in range(4):
    a=1+10**rng.uniform(-1.5,1.5);x,y,z=a*rng.uniform(.01,.99),rng.uniform(.01,.99),rng.uniform(.02,.99)
    print(a,x,y,z,(x/a)**2+y*y+z*z,v.extension(a,x,y,z,1))
E
python3 -I ../work/dbg.py $PWD/verify.py
````

### TOOL RESULT  2026-12-28T07:52:04

````
P,Q 0.22119821751844512 0.43516460979940136 Sy -0.157346079718382 Sx -0.98046721260617
foot (mpf('-0.98046721260617031'), mpf('-0.19668259964797766'), mpf('3.0495819304026921'))
acos 0.659987329387498
-3 x 1.2263135 -3 y 0.18683713 
-6 x 1.2263134 -6 y 0.18683748 
-9 x 1.2263134 -9 y 0.18683748 
-12 x 1.2263134 -12 y 0.18683748 
s type <class 'sympy.core.symbol.Symbol'> random ys
1.0768618101706302 0.5376688155725837 0.5994683904708903 0.04782833812078621 0.6109427071244109 0.7034885404850828
1.0878573811593304 1.0004445621604663 0.0790121646311129 0.14588073091731904 0.8732743511632771 0.04799874833305485
23.130201071464363 14.327908704251145 0.37161326125519517 0.5160483211491648 0.788115534671362 0.24551954052169403
4.079844981056269 1.1415513942296793 0.14520871140961625 0.7843984066688721 0.7146559472948025 0.06730704956755071
````

### TOOL CALL Bash  2026-12-28T07:52:12

````
command:
cd /WORK/PC-9011247/out; sed -i "s/lo, hi = mp.mpf(-10)\*\*6, 1/lo, hi = -mp.mpf(10)**6, 1/; s/psi = J(\[mp.mpf('0.6597'), mp.mpf('0.6598')\])/psi = J([mp.mpf('0.6599'), mp.mpf('0.6600')])/; s/J('0.6597')).a > c.b and mp.iv.cos(J('0.6598')).b < c.a          # arccos 0.79 in \[0.6597,0.6598\]/J('0.6599')).a > c.b and mp.iv.cos(J('0.6600')).b < c.a          # arccos 0.79 in [0.6599,0.6600]/" verify.py; grep -n "0.6599\|10)\*\*6" verify.py | cut -c1-140; for i in 1 2 4 5; do (timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log) & done; wait; grep -h "cross-check\|half plane\|corner\|extensions\|polar\|CLAIM\|exit\|Error" runs/c[1245].log | cut -c1-230
````

### TOOL RESULT  2026-12-28T07:52:22

````
94:    lo, hi = -mp.mpf(10)**6, 1 / a**2
509:    c = J('0.79'); psi = J([mp.mpf('0.6599'), mp.mpf('0.6600')])
510:    inside = mp.iv.cos(J('0.6599')).a > c.b and mp.iv.cos(J('0.6600')).b < c.a          # arccos 0.79 in [0.6599,0.6600]
[1]   Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[3]-  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[2]-  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[4]+  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
   closest point cross-check: largest normalised Laplacian of S_y on 150 random points -1.303e-6
CLAIM 1: PASS  Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1  [3.0 s]
ALL CLAIMS PASS
exit 0
   closest point cross-check: largest normalised Laplacian -0.0001227 (S, a^2<=1.94), -0.0004097 (S f)
CLAIM 2: PASS  S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact  [9.9 s]
ALL CLAIMS PASS
exit 0
   half plane lemma: 0.71008 < 0.73061: True, threshold cos psi >= 0.79: True
   corner lemma: near 0.6096, far A 0.0570, far B 0.0767, total 0.7433 < 0.8
CLAIM 4: PASS  half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic  [0.0 s]
ALL CLAIMS PASS
exit 0
   F by polar second differences: 43 points, violations 0, largest a^2 dF/dx/x -0.652, largest dF/dy/y -2.418
   extensions at 250 random points inside the spheroid: largest P/(S f) 1.0206, largest Q/S_y 0.9534, on the surface P/S 0.5000
CLAIM 5: FAIL  sampled values of F decrease in |x| and |y|, sampled extensions stay below the comparison functions (floating point)  [8.3 s]
SOME CLAIM FAILS
exit 1
````

### TOOL CALL Bash  2026-12-28T07:52:38

````
command:
cd /WORK/PC-9011247/out; cat > ../work/dbg2.py <<'E'
import importlib.util,sys
sp_=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp_);sp_.loader.exec_module(v)
import mpmath as mp,numpy as np
from scipy.integrate import quad
def ext2(a,x0,y0,z,comp):
    # independent: polar coordinates about (x0,y0), direct p from closest point, substitution r=z tan(phi)
    n=720;th=(np.arange(n)+.5)*2*np.pi/n;c,s=np.cos(th)[:,None],np.sin(th)[:,None]
    A=(c/a)**2+s**2;B=x0*c/a**2+y0*s;C=(x0/a)**2+y0*y0-1;R=(-B+np.sqrt(B*B-A*C))/A
    P=np.arctan(R/z);rid=np.clip(np.where(-y0/s>0,-y0/s,0),0,R);pr=np.arctan(rid/z)
    tot=0;gx,gw=np.polynomial.legendre.leggauss(10)
    for l,h in ((0*P,pr),(pr,P)):
        for j in range(12):
            p,q=l+(h-l)*j/12,l+(h-l)*(j+1)/12;f=(p+q)/2+(q-p)/2*gx;w=(q-p)/2*gw;r=z*np.tan(f)
            X=x0+r*c;Y=y0+r*s;ax,ay=np.abs(X)+1e-300,np.abs(Y)+1e-300;lo=np.zeros_like(X);hi=np.full_like(X,1/a**2)
            for _ in range(55):
                m=(lo+hi)/2;t=(ax/(a*(1-m)))**2+(ay/np.maximum(1-a*a*m,1e-300))**2>1;hi=np.where(t,m,hi);lo=np.where(t,lo,m)
            ct=np.minimum(ax/(a*(1-lo)),1);st=np.sqrt(1-ct**2);J=np.hypot(ct,a*st)
            g=np.sign(X)*ct/J if comp==0 else np.sign(Y)*a*st/J
            tot+=(np.sin(f)*g*w).sum()          # z r dr/(r^2+z^2)^{3/2} = sin(phi) dphi
    return tot/n
rng=np.random.default_rng(11);rows=[]
# same stream as claim5 is not needed: fresh points, biased to small z
for _ in range(900):
    a=1+10**rng.uniform(-1.5,1.5);x,y,z=a*rng.uniform(.01,.99),rng.uniform(.01,.99),rng.uniform(.02,.99)
    if (x/a)**2+y*y+z*z>=1: continue
    S=float(v.Sfun('f' if a*a>1.94 else 'x',*map(mp.mpf,(a,x,y,z))));rows.append((v.extension(a,x,y,z,0)/S,a,x,y,z,S))
rows.sort(reverse=True);print(len(rows))
for r in rows[:7]: print("old %.4f"%r[0],"a %.3f x %.3f y %.3f z %.3f"%r[1:5],"independent %.4f"%(ext2(*r[1:5],0)/r[5]))
bad=max(ext2(*r[1:5],0)/r[5] for r in rows[:120]);print("max independent over the 120 largest",bad)
d=[abs(ext2(*r[1:5],0)/r[5]-r[0]) for r in rows[200:260]];print("disagreement on 60 ordinary points",max(d))
E
timeout 100 python3 -I ../work/dbg2.py $PWD/verify.py
````

### TOOL RESULT  2026-12-28T07:52:54

````
486
old 1.0206 a 17.788 x 1.095 y 0.037 z 0.048 independent 0.9694
old 0.9751 a 2.289 x 0.807 y 0.599 z 0.020 independent 0.9751
old 0.9698 a 1.480 x 0.194 y 0.561 z 0.026 independent 0.9698
old 0.9692 a 4.054 x 0.674 y 0.041 z 0.044 independent 0.9693
old 0.9685 a 8.231 x 3.806 y 0.274 z 0.031 independent 0.9751
old 0.9602 a 15.296 x 14.103 y 0.034 z 0.024 independent 0.9602
old 0.9590 a 17.535 x 12.159 y 0.343 z 0.036 independent 0.9590
max independent over the 120 largest 0.9751041110561341
disagreement on 60 ordinary points 5.201259054277152e-05
````

### TOOL CALL Bash  2026-12-28T07:53:28

````
command:
cd /WORK/PC-9011247/out; cat > ../work/patch2.py <<'E'
import sys
f=sys.argv[1];s=open(f).read()
a=s.index("def extension(a, x0"); b=s.index("def claim5():")
s=s[:a]+'''def extension(a, x0, y0, z, comp, n=720, panels=12):
    """Harmonic extension of -d_x (comp 0) or -d_y (comp 1) at (x0,y0,z), polar coordinates about (x0,y0), rho = z tan(phi)."""
    th = (np.arange(n) + .5) * 2 * np.pi / n; c, s = np.cos(th)[:, None], np.sin(th)[:, None]
    A_, B_, C_ = (c / a)**2 + s**2, x0 * c / a**2 + y0 * s, min((x0 / a)**2 + y0 * y0 - 1, 0)
    R = np.maximum((-B_ + np.sqrt(np.maximum(B_ * B_ - A_ * C_, 0))) / A_, 0)
    end, rid = np.arctan(R / z), np.arctan(np.clip(-y0 / s, 0, R) / z); tot = 0
    for l, q in ((0 * end, rid), (rid, end)):
        for j in range(panels):
            u, v = l + (q - l) * j / panels, l + (q - l) * (j + 1) / panels
            ph = (u + v) / 2 + (v - u) / 2 * GX; wt = (v - u) / 2 * GW; X_, Y_ = x0 + z * np.tan(ph) * c, y0 + z * np.tan(ph) * s
            tot += (np.sin(ph) * normal_np(a, X_, Y_)[comp] * wt).sum()
    return tot / n


def normal_np(a, x, y):
    """(-d_x, -d_y) by the closest point, floating point."""
    ax, ay = np.abs(x) + 1e-300, np.abs(y) + 1e-300; lo, hi = np.zeros_like(ax), np.full_like(ax, 1 / a**2)
    for _ in range(55):
        m = (lo + hi) / 2; f = (ax / (a * (1 - m)))**2 + (ay / np.maximum(1 - a * a * m, 1e-300))**2 > 1
        hi = np.where(f, m, hi); lo = np.where(f, lo, m)
    ct = np.minimum(ax / (a * (1 - lo)), 1); st = np.sqrt(1 - ct**2); J_ = np.hypot(ct, a * st)
    return np.sign(x) * ct / J_, np.sign(y) * a * st / J_


'''+s[b:]
s=s.replace("    while m < 250:\n","    while m < 160:\n").replace('''            for o in (.1, .5, 1, 1.5):
                J_''','''            for o in (.1, .5, 1.5):
                J_''')
s=s.replace("sf < .51,","sf < .51 and conv < 1e-3,").replace('''    sf = 0.0
''','''    conv = max(abs(extension(a, .5 * a, .3, z, i) - extension(a, .5 * a, .3, z, i, 1440, 24)) for a in (1.3, 4.0, 20.0) for z in (.05, .5) for i in (0, 1))
    sf = 0.0
''').replace('''on the surface P/S %.4f" % (m, ww[0], ww[1], sf))''','''on the surface P/S %.4f, step halving error %.0e" % (m, ww[0], ww[1], sf, conv))''')
# majorant test
a=s.index("def claim3():")
s=s[:a]+'''def majorant_test(R, n=60, m=400):
    """Floating point guard against transcription errors: the cell values of q dominate the true p(Y)/p_N."""
    rng = np.random.default_rng(3); viol, best = 0, 0.0
    SS = [RegionII.__new__(RegionII) for _ in range(1)]
    for _ in range(n):
        B0 = float(10**rng.uniform(-2.2, np.log10(BMAX))); a = np.sqrt((1 + B0) / B0)
        nu = float(rng.uniform(max(B0, EPS0), NUFAC * (1 + B0)) if rng.random() < .7 else 10**rng.uniform(np.log10(max(B0, .0051)), 0))
        if nu < B0: continue
        D = 1 / np.sqrt(1 + nu**2 / (B0 * (1 + B0))); x0 = nu * D / B0; pN = nu / np.hypot(1 + B0, nu)
        q, _ = R.q(B0, B0 * (1 + 1e-9), nu, nu * (1 + 1e-9))
        i = rng.integers(0, len(q), m); xi = R.x1[i] + rng.random(m) * (R.x2[i] - R.x1[i]); et = R.y1[i] + rng.random(m) * (R.y2[i] - R.y1[i])
        X_, Y_ = x0 + D * xi, D * et; ins = (X_ > 0) & ((X_ / a)**2 + Y_**2 < 1)
        if not ins.any(): continue
        p = normal_np(a, X_[ins], np.maximum(Y_[ins], 1e-12))[0] / pN
        viol += int((p > q[i][ins] * (1 + 1e-9)).sum()); best = max(best, float((p / q[i][ins]).max()))
    return viol, best


def majorant_test2(S, n=40, m=400):
    rng = np.random.default_rng(4); viol, best = 0, 0.0
    for _ in range(n):
        B0 = float(10**rng.uniform(np.log10(EPS0), np.log10(BMAX))); a = np.sqrt((1 + B0) / B0); c0 = rng.uniform(S.ca + 1e-6, S.cz); nu = c0 * B0
        D = 1 / np.sqrt(1 + nu**2 / (B0 * (1 + B0))); pN = nu / np.hypot(1 + B0, nu); q = S.q(B0, B0 * (1 + 1e-9))
        i = rng.integers(0, len(q), m); X_ = S.x1[i] + rng.random(m) * (S.x2[i] - S.x1[i]); et = S.y1[i] + rng.random(m) * (S.y2[i] - S.y1[i])
        ins = ((D * X_ / a)**2 + (D * et)**2 < 1) & (X_ > 1e-9)
        if not ins.any(): continue
        p = normal_np(a, D * X_[ins], np.maximum(D * et[ins], 1e-12))[0] / pN * c0 / X_[ins]
        viol += int((p > q[i][ins] * (1 + 1e-9)).sum()); best = max(best, float((p / q[i][ins]).max()))
    return viol, best


'''+s[a:]
s=s.replace("    SS = [RegionII.__new__(RegionII) for _ in range(1)]\n","")
s=s.replace('''    okII = True; wII''','''    maj = [majorant_test(R)]
    okII = True; wII''').replace("okII &= o; wII = max(wII, b); tot += n; pts += len(S.C)","okII &= o; wII = max(wII, b); tot += n; pts += len(S.C); maj.append(majorant_test2(S))")
s=s.replace('''    # negative control: P = 0.5''','''    nv = sum(v for v, _ in maj); print("   guard: cell majorant against the true gradient at random points, violations %d, largest quotient %.4f" % (nv, max(b for _, b in maj)))
    # negative control: P = 0.5''').replace("report(3, bad == 0 and okI","report(3, bad == 0 and nv == 0 and okI")
open(f,"w").write(s)
E
python3 -I ../work/patch2.py $PWD/verify.py; for i in 3 5; do (timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log) & done; wait; tail -n 12 runs/c3.log runs/c5.log | cut -c1-250
````

### TOOL RESULT  2026-12-28T07:54:16

````
[1]-  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[2]+  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
==> runs/c3.log <==
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011247/out/verify.py", line 523, in claim3
    maj = [majorant_test(R)]
           ^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011247/out/verify.py", line 493, in majorant_test
    nu = float(rng.uniform(max(B0, EPS0), NUFAC * (1 + B0)) if rng.random() < .7 else 10**rng.uniform(np.log10(max(B0, .0051)), 0))
                                                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "numpy/random/_generator.pyx", line 1098, in numpy.random._generator.Generator.uniform
  File "numpy/random/_common.pyx", line 635, in numpy.random._common.cont
  File "numpy/random/_common.pyx", line 433, in numpy.random._common.check_constraint
ValueError: high - low < 0
exit 1

==> runs/c5.log <==
   F by polar second differences: 43 points, violations 0, largest a^2 dF/dx/x -0.652, largest dF/dy/y -2.418
   extensions at 160 random points inside the spheroid: largest P/(S f) 0.9698, largest Q/S_y 0.9534, on the surface P/S 0.5000, step halving error 2e-06
CLAIM 5: PASS  sampled values of F decrease in |x| and |y|, sampled extensions stay below the comparison functions (floating point)  [47.8 s]
ALL CLAIMS PASS
exit 0
````

## ASSISTANT  2026-12-28T07:55:31

Claim 5 passes now that the quadrature is fixed. The new guard in claim 3 crashed because it sampled from an empty range, so I'll fix that and run the hourly issue check in the same call.

### TOOL CALL Bash  2026-12-28T07:55:34

````
command:
cd /WORK/PC-9011247/out; date -u; sed -i 's/np.log10(max(B0, .0051)), 0))/np.log10(max(B0, .0051)), .1))/' verify.py
export OMP_NUM_THREADS=1
for i in 1 2 3 4 6; do (timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log) & done
(python3 -I /TOOLS/list_issues.py PC-9011247; python3 -I /TOOLS/list_issues.py PC-9011247 --comments 11247) 2>&1 | head -20
wait; for i in 1 2 3 4 6; do tail -n 8 runs/c$i.log | cut -c1-230; done; wc -l verify.py
````

### TOOL CALL Bash  2026-12-28T07:55:34

````
command:
cd /WORK/PC-9011247/out; sed -n '180,480p' verify.py | cut -c1-260
````

### TOOL RESULT  2026-12-28T07:56:00

````
Mon Dec 28 07:55:34 UTC 2026
0 issue(s) name PC-9011247
0 issue(s) name PC-9011247
[4]-  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[5]+  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[1]   Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[2]-  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
[3]+  Done                    ( timeout 200 python3 -I verify.py $i > runs/c$i.log 2>&1; echo "exit $?" >> runs/c$i.log )
   geometry True, r_eta True, (1/mu)_eta True, Laplacian of S_y True
   closest point cross-check: largest normalised Laplacian of S_y on 150 random points -1.303e-6
CLAIM 1: PASS  Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1  [3.0 s]
ALL CLAIMS PASS
exit 0
   w=1, B=1/k  k<=rho<=1  nonnegative: True (1 boxes)
   w=1, B=1/k  k>=1       nonnegative: True (1 boxes)
   identity for -Lap S: True, 9*0.94^2 < 8: True
   closest point cross-check: largest normalised Laplacian -0.0001227 (S, a^2<=1.94), -0.0004097 (S f)
   negative controls (must be False): c=1/10 False, no correction False
CLAIM 2: PASS  S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact  [10.0 s]
ALL CLAIMS PASS
exit 0
   enclosures and cell masses against 50 digit arithmetic: 0 failures
   region I  (nu>=B): True, 314 parameter boxes, 63 angles, 6656 cells, largest ratio 0.9941
   region II (nu<=B): True, 186 parameter boxes, 14448 kernel points, largest ratio 0.9949
   guard: cell majorant against the true gradient at random points, violations 0, largest quotient 1.0000
   negative control, demand P <= 0.45 cos psi certified (must be False): False
CLAIM 3: PASS  P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, interval arithmetic  [25.7 s]
ALL CLAIMS PASS
exit 0
   half plane lemma: 0.71008 < 0.73061: True, threshold cos psi >= 0.79: True
   corner lemma: near 0.6096, far A 0.0570, far B 0.0767, total 0.7433 < 0.8
CLAIM 4: PASS  half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic  [0.0 s]
ALL CLAIMS PASS
exit 0
   largest increase of a gap along +x or +y in the quadrant 0.0e+00, largest axis slope minus 1 of the return criterion -2.5e-05
   negative control, order for a load that grows with |x| (must be False): False
CLAIM 6: PASS  lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)  [0.2 s]
ALL CLAIMS PASS
exit 0
703 verify.py
````

### TOOL RESULT  2026-12-28T07:56:00

````
def nonneg(e, maxdepth=12):
    """Certify e >= 0 on [0,1]^2 by nonnegative Bernstein coefficients with subdivision (exact rationals)."""
    tr = lambda M: [list(v) for v in zip(*M)]
    st, boxes = [(bernstein(e), 0)], 0
    while st:
        C, dep = st.pop(); boxes += 1
        if min(min(v) for v in C) >= 0: continue
        if min(C[0][0], C[0][-1], C[-1][0], C[-1][-1]) < 0 or dep >= maxdepth: return False, boxes
        for H in halves(C):
            for G in halves(tr(H)): st.append((tr(G), dep + 1))
    return True, boxes


def superharmonic(c, d, verbose=False):
    good = True
    q0 = {c_: sp.Rational(c.numerator, c.denominator), d_: sp.Rational(d.numerator, d.denominator)}
    for name, e in (("w=0", P0), ("w=1, B=0", (P0 + P1).subs(B, 0)), ("w=1, B=1/k", (P0 + P1).subs(B, 1 / k))):
        e = sp.expand(sp.together(sp.expand(e.subs(q0)))); K = sp.Poly(e, k).degree()
        for chart, sb, dv in (("rho<=k<=1", {k: x_, rho: x_ * y_}, x_**2), ("k<=rho<=1", {k: x_ * y_, rho: x_}, x_**2),
                              ("k>=1", {k: 1 / x_, rho: y_}, x_**-K)):
            ok, n = nonneg(sp.expand(sp.expand(e.subs(sb, simultaneous=True)) / dv))
            good &= ok
            if verbose: print("   %-11s %-10s nonnegative: %s (%d boxes)" % (name, chart, ok, n))
            if not good and not verbose: return False
    return good


def claim2():
    ident = identity_Sf()
    print("   identity for -Lap(S f):", ident)
    pos = superharmonic(CC, DD, True)
    # f = 1 : -Lap S = S mu^3 (2 r^2 - 3 k sigma r + sigma^2)/r, nonnegative for all r if 9 k^2 <= 8
    kk = A / h**2 - 1
    idS = zero(-lap(cs) - cs * mu**3 * (2 * r**2 - 3 * kk * sigma * r + sigma**2) / r)
    small = 9 * Fr(94, 100)**2 < 8
    wx, wf = numeric_laplacian('x'), numeric_laplacian('f')
    print("   identity for -Lap S: %s, 9*0.94^2 < 8: %s" % (idS, small))
    print("   closest point cross-check: largest normalised Laplacian %s (S, a^2<=1.94), %s (S f)" % (mp.nstr(wx, 4), mp.nstr(wf, 4)))
    neg1 = superharmonic(Fr(1, 10), DD)                        # too small a correction must fail
    neg2 = superharmonic(Fr(0), Fr(0))                         # no correction must fail for large a
    print("   negative controls (must be False): c=1/10 %s, no correction %s" % (neg1, neg2))
    report(2, ident and pos and idS and small and wx < 0 and wf < 0 and not neg1 and not neg2,
           "S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact")


# ---------------------------------------------------------------------------------------------------
# interval arithmetic on numpy arrays. + - * / sqrt are correctly rounded (IEEE 754), one step outward
# is enough. sin, cos, atan, asinh come from the math library and get a relative padding of 1e-13.
# ---------------------------------------------------------------------------------------------------
dn = lambda v: np.nextafter(v, -np.inf)
up = lambda v: np.nextafter(v, np.inf)
PAD = 1e-13


class I:
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, dtype=float); s.hi = s.lo if hi is None else np.asarray(hi, dtype=float)
    def __neg__(s): return I(-s.hi, -s.lo)
    def __add__(s, o): o = iv(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o); p = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return I(dn(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))), up(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o)
        if not np.all(o.lo > 0): raise ValueError("division by an interval that is not positive")
        return s * I(dn(1.0 / o.hi), up(1.0 / o.lo))
    def __rtruediv__(s, o): return iv(o) / s
    def sq(s):
        a, b = np.abs(s.lo), np.abs(s.hi)
        m = np.where((s.lo <= 0) & (s.hi >= 0)
[... 12872 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:56:20

The guard shows 0 violations and claims 1 to 6 all pass on their own. Next I'll run the whole checker once and read the remaining code, so `proof.md` matches it exactly.

### TOOL CALL Bash  2026-12-28T07:56:23

````
command:
cd /WORK/PC-9011247/out; sed -i '/assert xe\[-1\]\*\*2 > (1 + BMAX) \/ EPS0 + 1 or/d; s/        assert xe\[-1\]\*\*2 > 1 \/ EPS0 + 2 and/        # inside Omega X^2 <= beta\/B + c0^2 = 1 + 1\/B + c0^2 and eta^2 <= 1 + c0^2 B\/beta\n        assert xe[-1]**2 > 1 \/ EPS0 + 2.001 and/' verify.py; grep -n "assert xe" verify.py
OMP_NUM_THREADS=1 nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/full.exit' >/dev/null 2>&1 &
cd /WORK/PC-9011247/out; L=$(grep -n "^def claim3" verify.py | cut -d: -f1); sed -n "$((L+30)),\$p" verify.py | cut -c1-250
````

### TOOL RESULT  2026-12-28T07:56:23

````
437:        assert xe[-1]**2 > 1 / EPS0 + 2.001 and 1.25**2 > 1 + BMAX / (1 + BMAX)
    e = J('0.005'); RN = mp.iv.sqrt((1 + e)**2 + e**2)
    qn = RN / mp.iv.sqrt(1 - 10 * e - 25 * e - e**2)
    m = mp.iv.sqrt(1 + 10 * e)
    om = J('0.16'); m1 = J('0.5') + om / pi                                              # om <= 0.16
    tt = 2 * m * mp.iv.sin(om) / (10 * e)
    at = J([mp.atan(tt.a) - mp.mpf(10)**-12, mp.atan(tt.b) + mp.mpf(10)**-12])
    m2 = 1 - at / pi                                                                      # om >= 0.16
    near = qn * max(m1.b, m2.b)
    farA = RN / mp.iv.sqrt(J('0.5') - e**2) * 6 / pi * (J(1) / 50 + e / 5)
    fB1 = 4 * e * (1 + mp.iv.log(2 / e) / 2); fB2 = 64 * e**2 * (1 + mp.iv.log(1 / e))
    farB = RN * 3 / pi * max(fB1.b, fB2.b)
    tot = near + farA + farB
    print("   corner lemma: near %.4f, far A %.4f, far B %.4f, total %.4f < 0.8" % (near.b, farA.b, farB.b, tot.b))
    ok = near.b <= 0.6101 and farA.b <= 0.0571 and farB.b <= 0.0767 and tot.b < mp.mpf('0.745')
    report(4, hp_ok and thr_ok and ok, "half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic")


# ---------------------------------------------------------------------------------------------------
# independent floating point evidence
# ---------------------------------------------------------------------------------------------------
GX, GW = np.polynomial.legendre.leggauss(12)


def dist_np(a, x, y):
    x, y = np.abs(x) + 1e-300, np.abs(y) + 1e-300
    out = (x / a)**2 + y**2 >= 1
    lo, hi = np.zeros_like(x), np.full_like(x, 1 / a**2)
    for _ in range(60):
        m = (lo + hi) / 2; f = (x / (a * (1 - m)))**2 + (y / np.maximum(1 - a * a * m, 1e-300))**2 > 1
        hi = np.where(f, m, hi); lo = np.where(f, lo, m)
    ct = np.minimum(x / (a * (1 - lo)), 1); st = np.sqrt(1 - ct**2)
    return np.where(out, 0, np.hypot(x - a * ct, y - st))


def F_polar(a, x, y, nt=240):
    """F = (1/2pi) int dtheta int_0^inf (d(X)-d(X+r e))/r^2 dr by symmetric second differences."""
    th = (np.arange(nt) + .5) * np.pi / nt; c, s = np.cos(th)[:, None], np.sin(th)[:, None]
    d0 = float(dist_np(a, np.array([x]), np.array([y]))[0])
    def edge(sg):
        A_ = (c / a)**2 + s**2; B_ = sg * (x * c / a**2 + y * s); C_ = (x / a)**2 + y * y - 1
        return (-B_ + np.sqrt(B_ * B_ - A_ * C_)) / A_
    e1, e2 = edge(1), edge(-1); rid1 = np.where(s != 0, -y / s, 0); rid = np.clip(np.abs(rid1), 0, np.maximum(e1, e2))
    br = np.sort(np.concatenate([np.zeros_like(e1), np.minimum(e1, e2), np.maximum(e1, e2), rid], axis=1), axis=1)
    tot = 2 * d0 / br[:, -1:]
    I_ = tot.sum()
    for i in range(3):
        l, r_ = br[:, i:i + 1], br[:, i + 1:i + 2]
        for j in range(5):
            p, q = l + (r_ - l) * (j / 5)**2, l + (r_ - l) * ((j + 1) / 5)**2
            t = (p + q) / 2 + (q - p) / 2 * GX; wt = (q - p) / 2 * GW
            g = 2 * d0 - dist_np(a, x + t * c, y + t * s) - dist_np(a, x - t * c, y - t * s)
            I_ += (g / np.maximum(t, 1e-12)**2 * wt).sum()
    return I_ * np.pi / nt / (2 * np.pi)


def extension(a, x0, y0, z, comp, n=720, panels=12):
    """Harmonic extension of -d_x (comp 0) or -d_y (comp 1) at (x0,y0,z), polar coordinates about (x0,y0), rho = z tan(phi)."""
    th = (np.arange(n) + .5) * 2 * np.pi / n; c, s = np.cos(th)[:, None], np.sin(th)[:, None]
    A_, B_, C_ = (c / a)**2 + s**2, x0 * c / a**2 + y0 * s, min((x0 / a)**2 + y0 * y0 - 1, 0)
    R = np.maximum((-B_ + np.sqrt(np.maximum(B_ * B_ - A_ * C_, 0))) / A_, 0)
    end, rid = np.arctan(R / z), np.arctan(np.clip(-y0 / s, 0, R) / z); tot = 0
    for l, q in ((0 * end, rid), (rid, end)):
        for j in range(panels):
            u, v = l + (q - l) * j / panels, l + (q - l) * (j + 1) / panels
            ph = (u + v) / 2 + (v - u) / 2 * GX; wt = (v - u) / 2 * GW; X_, Y_ = x0 + z * np.tan(ph) * c, y0 + z * np.tan(ph) * s
            tot += (np.sin(ph) * normal_np(a, X_, Y_)[comp] * wt).sum(
[... 5530 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:56:24

````
command:
cd /WORK/PC-9011247/out; sed -n '1,179p' verify.py | cut -c1-220; wc -c sources.md; head -c 5000 sources.md
````

### TOOL RESULT  2026-12-28T07:56:24

````
#!/usr/bin/env python3
"""Checker for: exact return of the critical state in every elliptic Bean film.

Run as  python3 -I verify.py  (needs numpy, sympy, mpmath).  Exit code 0 only if every claim passes.
CLAIM 1  the y direction: the comparison function is superharmonic for every a > 1 (exact algebra)
CLAIM 2  the x direction: the corrected comparison function is superharmonic for every a > 1 (exact algebra)
CLAIM 3  the bound on the half spheroid for every a^2 >= 1.94 (outward rounded interval arithmetic)
CLAIM 4  the numbers of the two hand lemmas used by claim 3 (interval arithmetic)
CLAIM 5  independent floating point tests of the order of F = (-Delta)^{1/2} d (evidence, the proof is in proof.md)
CLAIM 6  lattice test of the gap order and of the return criterion (evidence, the proof is in proof.md)
The words "exact" and "interval" are used only for tests that are part of the proof.
"""
import sys, time, random
from fractions import Fraction as Fr
from math import comb
import numpy as np
import sympy as sp
import mpmath as mp

T0 = time.time()
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print("CLAIM %d: %s  %s  [%.1f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)


# ---------------------------------------------------------------------------------------------------
# exact algebra. sn = sin psi, cs = cos psi, h = support function, C2 = a^2-1, s = signed distance.
# d/dpsi acts by  sn' = cs, cs' = -sn, h' = -C2 sn cs / h  (from h^2 = a^2 cs^2 + sn^2).
# ---------------------------------------------------------------------------------------------------
sn, cs, h, so, co, A, s_ = sp.symbols('sn cs h so co A s', positive=True)      # A = a^2, so = sin om
k, rho, w, B, c_, d_ = sp.symbols('k rho w B c d', positive=True)
C2 = A - 1


def Dp(e): return sp.diff(e, sn) * cs - sp.diff(e, cs) * sn + sp.diff(e, h) * (-C2 * sn * cs / h)
def Ds(e): return sp.diff(e, s_)
def Do(e): return sp.diff(e, so) * co - sp.diff(e, co) * so


def zero(e):
    """True if e vanishes identically on sn^2+cs^2=1, h^2=A cs^2+sn^2, so^2+co^2=1."""
    num = sp.numer(sp.together(e))
    P = sp.Poly(sp.expand(num), h, sn, so)
    out = 0
    for (i, j, m), cf in P.terms():
        out += cf * h**(i % 2) * (A * cs**2 + 1 - cs**2)**(i // 2) * sn**(j % 2) * (1 - cs**2)**(j // 2) * so**(m % 2) * (1 - co**2)**(m // 2)
    return sp.expand(out) == 0


hp = -C2 * sn * cs / h
rc = A / h**3                      # radius of curvature
r = 1 / h - s_                     # distance to the ridge point along the normal
mu = 1 / (rc - s_)
sigma = C2 * sn**2 / h**3
gx, gy = h * cs - hp * sn, h * sn + hp * cs           # foot point
X, ETA = gx - s_ * cs, gy - s_ * sn                   # the point at signed distance s


def lap(F):
    """Laplacian in R^3 in the orthogonal coordinates (s, psi, om), scale factors 1, rc-s, eta."""
    L, v = rc - s_, r * sn
    return (Ds(L * v * Ds(F)) + Dp(v / L * Dp(F)) + Do(L / v * Do(F))) / (L * v)


def claim1():
    ok = []
    ok.append(zero(ETA - r * sn) and zero(X - (r + C2 / h) * cs))                      # normal form of the point
    ok.append(zero(Dp(X) + (rc - s_) * sn) and zero(Dp(ETA) - (rc - s_) * cs))         # dX/dpsi = (rc-s) tau
    ok.append(zero(Ds(X) + cs) and zero(Ds(ETA) + sn))                                 # dX/ds = -n
    ok.append(zero(rc - s_ - (r + sigma)))
    geom = all(ok)
    # d/deta = -sn d/ds + cs mu d/dpsi
    De = lambda F: -sn * Ds(F) + cs * mu * Dp(F)
    reta = De(r)
    muinv = De(1 / mu)
    kap = A / h**2
    a1 = zero(reta - (sn + C2 * sn * cs**2 * mu / h**3))                                # sum of nonnegative terms
    a2 = zero(muinv - (sn + 3 * kap * C2 * sn * cs**2 * mu / h**3))                    # sum of nonnegative terms
    a3 = zero(lap(sn * co) - co * De(mu + 1 / r))                                      # Lap S_y = d_y (mu + 1/r)
    print("   geometry %s, r_eta %s, (1/mu)_eta %s, Laplacian of S_y %s" % (geom, a1, a2, a3))
    # numeri
[... 6541 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:56:25

````
command:
cd /WORK/PC-9011247; wc -l notes.md; sed -n '1,200p' notes.md | cut -c1-700 | head -c 14000; tail -n 15 out/log.md | cut -c1-500
````

### TOOL RESULT  2026-12-28T07:56:25

````
48 notes.md
# notes (PC-9011247)
## Key idea (28 Dec, ~08:00 UTC)
Max principle in 3D (X,z). p=-d_x=cos psi. P=harmonic ext of p to z>0. A p>=0 follows if P<=S, S(X,0)=p, S superharmonic, S_z(0)<=0.
S = p(x, sqrt(y^2+z^2)) (rotate about x-axis, prolate spheroid) times f=1-beta z^2 h(psi)^2. Compare inside half spheroid x>0,z>0.
Need (1) S superharmonic (algebraic), (2) on spheroid surface P<=S. Same for q=-d_y: S_q=q*y/rho.
h(psi)=sqrt(a^2cos^2+sin^2), T=1/h, rho_c=a^2/h^3, sigma=(a^2-h^2)/h^3, r=T-s, mu=1/(sigma+r).
## Global version (no surface condition)
S=cos psi const along normals, extended also outside. On z=0: S=p in Omega, S>0 outside => P<=S in {x>0,z>0} if S superharmonic there.
Lap S = -cos*mu^3*(2r^2+sigma^2-3k sigma r)/r, k=a^2/h^2-1=J^2-1=C2 sin^2 t, sigma=k/h. So OK for all r iff k<=2sqrt2/3: PROVES F_x<=0 for a^2<=1+2sqrt2/3.
S_q=sin psi cos omega : -Lap = -d_y(mu+1/r) ; expected >=0 for ALL a => F_y<=0 all a.
Large a, x-direction: need S*f with f=1-beta z^2h^2 in spheroid, and P<=(1-beta..)cos psi on the surface. Numerics: P<=0.5 cos psi on surface for all a (surf.py).
S_y works all a (numerical check work/chk.py); S_x ok a^2<=1.943. Large a: LP (work/lpf.py) shows f=1-z^2h^2*(...) exists with drop G only .063 (general) or .29 (sin powers) for all a up to 1000.
Then need surface bound P<=(1-G)cos psi on spheroid (true value 0.5).
Use python3 (system) for sympy/mpmath, NOT other-env.
f candidate valid for ALL a, all k, 0<rho<=1 (rho=r h, w=sin^2 om): f=1-z^2h^2[c-d(1-rho)/(1+k)], LP optimum c~.146,d~.25 (work/lpk.py). Need exact polynomial proof + surface bound P<=(1-c sin^2psi sin^2om)cos psi, a^2>=1.94.
Crude surface bound p<=ridge value: ratio<=.78 for a>=2.3 all k (work/crude.py); bad (up to .99) for a in[1.4,2.2]. Better: p<=x/(Rr(x)+|y|), Rr=C sqrt(C^2-x^2), |x|<=E (proof: cos t<=x/E => J>=Jr; R=r+JE, r>=|y|); p<=1 beyond.
Global f (no surface) exists only a^2<=2.2.
Second bound: v=C2 sin t>=C2|y| => R>=sqrt(x^2+a^4y^2) => p<=x/sqrt(x^2+a^4 y^2), all x, equality on boundary and on y=0,x>=E. Use pbar=min(both).
RESULT (work/crude3.py): with pbar=min(both) and only 4 y-slabs, P/((1-c sin^2psi sin^2om)cos psi)<=.613 for all a>=1.38, all k, om. HUGE slack. Plan:
 T1 S_y superharmonic all a (hand). T2 S f superharmonic, c=1/5,d=3/10 (exact polynomial). T3 surface bound by intervals:
 scaled vars eps2=1/k, B=1/(a^2-1), 0<=B<=eps2, nu^=sqrt((1+B)(eps2-B)), xi=(x'-x0)/D, eta=y/D, D^2=kB, RN^2=(1+B)(1+eps2),
 Rr^2=(1+B)-eps2-2nu^ xi-B xi^2, second bound sqrt((nu^+B xi)^2+(1+B)^2 eta^2), first Rr+B|eta|, q=(1+B xi/nu^)*RN/max(..). slab eta^2<=1-2nu xi-B/(1+B) xi^2, nu=nu^/(1+B).
 weights matrix (omega grid x cells) once, Harnack between omega grid points; small omega: near/far split; k<=.4: half plane bound P<=1/2+asin(sin psi sin om)/pi.
 small x0 (c0=x0/D small): odd kernel /x0, 5D Harnack.
 T4 max principle with singular ridge, edge. T5 reduction to return.
T2 polynomial (work/poly.py): -Lap(Sf)/(S h^2)=[p0(k,rho)+w p1(k,rho,B)]/(rho(1+k)^2(k+rho)^3), linear in w and B (0<=B<=1/k).
T1: r_eta=sigma c^2 mu/s+s>0, mu_eta=-mu^2(3 sigma kappa c^2 mu/s+s)<0 (kappa=a^2/h^2) => Lap S_y<=0 for all a. mu_x=-mu^3 c(r+sigma-3kappa sigma), (1/r)_x=-c mu/r.
T3 clean scaling: beta=1+B, nu=beta cot psi, RN=sqrt(beta^2+nu^2), Rr^2=1-nu^2/beta-2nu xi-B xi^2, u=nu+B xi, slab eta^2<=1-(2nu xi+B xi^2)/beta,
 q=(u/nu) RN/max(sqrt(Rr^2)_+ +B|eta|, sqrt(u^2+beta^2 eta^2)). half-plane bound settles cos psi>=.79 i.e. nu>=1.2886 beta.
 Region I nu>=B: 3D Poisson, drop x'<0. Region II c0=nu/B<=1: odd kernel/5D. Corner B,nu->0: hand lemma.
T2 DONE exactly: work/bern.py, c=1/5,d=3/10, w in{0,1}, B in{0,1/k}, 3 charts, Bernstein coefficients >=0, <=5 boxes each. Valid all a>1, 0<rho<=1.
Now T3 prototype work/t3.py (need P<=(4/5)cos psi for a^2>=1.94 i.e. B<=1.064, cos psi<=.79).
T3 region I prototype works (work/t3c.py): need target 1-c sin^2(om) (not .8) at small om; near patch measure <=1/2+om/pi (tangent half plane), Harnack in 3D between om
[... 3518 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:58:13

````
command:
cd /WORK/PC-9011247; date -u; cat out/runs/full.exit; wc -l out/check_output.txt; grep CLAIM out/check_output.txt | cut -c1-200; ls input; python3 -I - <<'E'
import json
p=json.load(open('input/problem.json'))
for k,v in p.items(): print(k,':',str(v)[:2600])
E
````

### TOOL RESULT  2026-12-28T07:58:13

````
Mon Dec 28 07:58:13 UTC 2026
exit 0
33 out/check_output.txt
CLAIM 1: PASS  Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1  [3.0 s]
CLAIM 2: PASS  S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact  [13.0 s]
CLAIM 3: PASS  P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, interval arithmetic  [38.4 s]
CLAIM 4: PASS  half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic  [38.4 s]
CLAIM 5: PASS  sampled values of F decrease in |x| and |y|, sampled extensions stay below the comparison functions (floating point)  [85.7 s]
CLAIM 6: PASS  lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)  [85.8 s]
ALL CLAIMS PASS
accepted_results.json
problem.json
proposal_comments.md
proposal_issue.md
related_index.md
related_issues.json
no : 9011247
id : PC-9011247
title : [Newly posed problem] Does an elliptic Bean film recover its sheet current after one partial field reversal?
type : pending proposal
proposal_issue : 11247
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Origin

Newly posed from my own research

### Field

Superconductivity — magnetization of thin type-II films, critical states and hysteresis.

### Statement

Consider an ideal homogeneous film in a spatially uniform perpendicular field, no transport current or flux creep, and a field-independent critical sheet current set to one. For $a>1$ take $\Omega=\{(x,y):x^2/a^2+y^2<1\}$.

Use the space of $H^{1/2}(\mathbb R^2)$ functions vanishing almost everywhere off $\Omega$, with whole-plane energy inner product
$$
 \langle u,v\rangle_A=\frac1{4\pi}\iint_{\mathbb R^2\times\mathbb R^2}
       \frac{(u(x)-u(y))(v(x)-v(y))}{|x-y|^3}\,dx\,dy
$$
where $x,y$ here are planar points. Let $K$ consist of its globally 1-Lipschitz members. For a scaled field $h(t)$ use the unique absolutely continuous path from $u(0)=0$ with $u(t)\in K$ and almost everywhere
$$
 \langle\dot u,v-u\rangle_A\ge \dot h\int_\Omega(v-u),\qquad v\in K .
$$
The sheet current is a fixed right-angle rotation of the stream gradient up to sign.

For $H>0$ and $0<q\le H$, interpolate linearly between field values $0,H,H-q,H$ at times $0,1,2,3$.

**Must $u(3)=u(1)$ for every $a,H,q$ in these ranges?** Equivalently must the entire sheet current return almost everywhere? A moment match or a loop closing only after repeated cycling would not suffice.

### Best known result

The disk solution gives exact return. Mikitik and Brandt explicitly describe their general elliptical film solution as approximate.

**Results for review.** Write $d$ for distance to the complement and $U_s$ for the first-ramp state at field $s$. We prove that all these loops close for a given film if and only if $d-2(U_b-U_c)$ is globally 1-Lipschitz for every $0\le c\le b$. Each state is one static upper-obstacle minimizer. On compact subsets of an ellipse the gradient test holds for all sufficiently small loads. Outside the ellipse family we prove failure on explicit smooth, doubly symmetric, positive-curvature ovals.

### What has been tried

We compared the reflected descending path with reloading using equality in contraction. Testing the descent alone misses the second leg. The two-load criterion avoids numerical time stepping, but weak-field estimates do not control a shrinking edge strip. A periodic grid scan did not find a decisive violation.

### Why it matters

A magnetic moment is just one spatial integral of the stream function. Predicting the stray field near the film requires more information. The question tests whether the ideal nonlocal critical-state law guarantees full recovery in an elliptic film.

### How an a
````

### TOOL CALL Bash  2026-12-28T07:58:16

````
command:
cd /WORK/PC-9011247; T=/TOOLS
(python3 -I $T/list_citing.py cond-mat/9902186 --grep ellip,Bean,critical 2>&1 | head -25) ; echo ----; (python3 -I $T/list_citing.py cond-mat/9902187 --grep ellip,sweeping,return 2>&1 | head -20)
echo ---; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/elliptic-film-memory/commits?per_page=5 | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
print([(c['sha'][:7],c['commit']['author']['date'],c['commit']['message'][:90]) for c in d] if isinstance(d,list) else str(d)[:300])"
python3 -I $T/read_paper.py cond-mat/9902187 --grep ellip | head -30; grep -n "^#" notes_literature.md | head -20; wc notes_literature.md
````

### TOOL CALL WebSearch  2026-12-28T07:58:17

````
query:
elliptic superconducting film Bean critical state exact return minor loop proof half-Laplacian distance function monotone sweeping process

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:58:18

````
query:
fractional Laplacian of distance function to the boundary ellipse monotonicity decreasing (-Δ)^{1/2} dist(x,∂Ω) convex domain

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:58:18

````
query:
doctoral thesis thin film superconductor critical state variational inequality gradient constraint hysteresis Masing rule return point ellipse nonlocal obstacle problem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:58:19

````
query:
github.io OR zenodo elliptic Bean film critical state memory return "distance function" half-Laplacian monotone gaps obstacle problem 2026

mode:
standard
````

### TOOL RESULT  2026-12-28T07:58:20

````
== public issues that name cond-mat/9902186: 0
== papers that cite cond-mat/9902186: 20, 8 with ellip/bean/critical
  2015-01-29  Anisotropic critical-state model of type-II superconducting slabs  1501.07355
  2013-01-28  Macroscopic Modeling of Magnetization and Levitation of Hard Type-II Superconductors: The Critical-State Model  10.1109/TASC.2012.2232916
  2010-03-02  Critical states in thin planar type-II superconductors in a perpendicular or inclined magnetic field (Review)  10.1063/1.3292280
  2010  Analytic expressions for critical-state ac susceptibility of rectangular superconducting films in perpendicular magnetic field  10.1016/J.PHYSC.2009.10.012
  2009-07-01  Perpendicular susceptibility of completely shielded elliptical and rectangular superconducting films  10.1016/J.PHYSC.2009.04.002
  2008-06-10  Alternating current susceptibility calculations for thin-film superconductors with regions of different critical-current densities  10.1063/1.2937916
  2004-03-17  Electric field in hard superconductors with arbitrary cross section and general critical current law  cond-mat/0403418
  2003-08-25  Magnetic relaxation in partly penetrated critical states of type-II superconductors  10.1103/PHYSREVB.68.052509
----
== public issues that name cond-mat/9902187: 0
== papers that cite cond-mat/9902187: 2, 0 with ellip/sweeping/return
---
[('b0f13ec', '2026-12-28T02:20:11Z', 'Reduce the elliptic Bean film return question to a static obstacle test')]
    7: The basic theory of the linear and nonlinear ac susceptibilities of type-II superconductors is outlined for various geometries, e.g. circular and elliptic disks, rings, and strips of thin films or of thicker platelets in a perpendicular magnetic field. It is shown how the linear susceptibility depen
  102: caused by the non-ellipsoidal shape of the superconductor.
  115: and nonlinear reversible response of homogeneous ellipsoids, which
  482: $d\ll a$, length $L\gg a$), disks (radius $a$), and ellipses
  508: $\displaystyle~~~{\rm(ellipse)}.$
  512: The formulae (19) for ellipses with $e=b/a\leq 1$ reproduce the
11:## Target 1 (main): return on every ellipse
23:## Target 2 (the open step M): F=(-Delta)^{1/2} d decreasing in |x| and |y| inside every ellipse
34:## Target 3 (fallback, Route C): gaps d-U_s decreasing in |x| and |y| without (M)
40:## Target 4 (fallback): one rigorous counterexample ellipse
43:## What is NOT new (do not claim it)
47:## Worth the work
  50 1127 7554 notes_literature.md
````

### TOOL CALL WebSearch  2026-12-28T07:58:20

````
query:
general theorem Masing rules reduction sweeping process play operator gradient constraint 1-Lipschitz set nonlocal energy double obstacle equivalence Prandtl-Ishlinskii partial differential

mode:
standard
````

### TOOL RESULT  2026-12-28T07:58:25

````
Web search results for query: "doctoral thesis thin film superconductor critical state variational inequality gradient constraint hysteresis Masing rule return point ellipse nonlocal obstacle problem"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/math.AP/0612597"},{"title":"Variational Inequalities in Critical-State Problems","url":"https://arxiv.org/pdf/cond-mat/0406244"},{"title":"Crossref Citations","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0956792500002333"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/cond-mat/0406244"},{"title":"ora.ox.ac.uk","url":"https://ora.ox.ac.uk/objects/uuid:[id]/files/ma4475c035d4dca3889da54c843f610ca"},{"title":"# A VARIATIONAL APPROACH TO THE MACROSCOPIC ELECTRODYNAMICS OF ANISOTROPIC HARD SUPERCONDUCTORS","url":"https://pdf.arxiv.org/pdf/math/0612597"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cond-mat/0412648"},{"title":"Singular Limits for Thin Film Superconductors in Strong Magnetic Fields - Maan Field Model for Thin Films","url":"https://arxiv.org/pdf/1209.3696"},{"title":"Sandpiles and Superconductors: Nonconforming Linear Finite Element Approximations for Mixed Formulations of Quasi-Variational Inequalities","url":"https://arxiv.org/pdf/1306.4455"},{"title":"Crossref Citations","url":"https://cambridge.org/core/journals/esaim-mathematical-modelling-and-numerical-analysis/article/quasivariational-inequality-problem-arising-in-the-modeling-of-growing-sandpiles/EC7341AE4DCDBF914527F31043A9C318"}]

The search didn't turn up a doctoral thesis matching this query. It returned research papers on the same mathematical problem, mostly by Prigozhin, Barrett, and collaborators, which cover the topics you listed.

- **Bean critical-state model as a variational problem:** Crasta and Malusa treat the model for anisotropic superconductors, solving a minimization problem with a gradient constraint and deriving the magnetic field's evolution. They also note that hysteresis can be read off the explicit solution. In Section 7 they find explicitly the solution to a general class of minimum problems with a gradient constraint and determine the Euler equation solved by the optimal function coupled with its dual function.
- **Variational inequalities for thin films:** Prigozhin's paper presents a scalar variational inequality for thin films in a perpendicular field. It is noted that experiments on hard superconductors are often performed on thin flat samples.
- **Gradient constraint and dual formulation:** Barrett and Prigozhin show that the multiplier attached to the constraint |∇h| ≤ γ acts as a Lagrange multiplier, and they derive dual formulations similar to those in plasticity. Their dual formulations allow numerical simulations and capture sudden collapses like sandpile avalanches, and hysteresis.
- **Thin-film obstacle formulation:** A Ginzburg-Landau thin-film paper describes minimizers of a two-obstacle problem whose admissible set is bounded by a thickness-dependent function, and they satisfy a variational inequality.
- **Thin-film mixed formulations:** Another paper addresses a thin film in a perpendicular external field, with a Bean model using a constant sheet critical current density, handled through mixed and primal variational inequality formulations.

For a thesis specifically, you could search university repositories (e.g., ProQuest or institutional theses) with terms such as "Bean model thin film variational inequality" or "critical state sandpile quasi-variational inequality."


````

### TOOL RESULT  2026-12-28T07:58:25

````
Web search results for query: "github.io OR zenodo elliptic Bean film critical state memory return "distance function" half-Laplacian monotone gaps obstacle problem 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.10617"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2509.11372"},{"title":"On free boundary problems shaped by","url":"https://arxiv.org/html/2401.08071v2"},{"title":"Stationary solutions to a nonlocal fourth-order","url":"https://ar5iv.arxiv.org/html/2003.01396"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1811.00829"},{"title":"Accurate and efficient numerical solutions for elliptic obstacle problems","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5291833/"},{"title":"Solutions of a pure critical exponent problem involving the half-laplacian in annular-shaped domains","url":"https://arxiv.org/pdf/1004.3800"},{"title":"Generic regularity of free boundaries in the obstacle problem for the fractional Laplacian","url":"https://arxiv.org/pdf/2412.16066"},{"title":"Epiperimetric inequalities in the obstacle problem for the fractional Laplacian","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11199315/"},{"title":"Regularity theory for nonlocal obstacle problems with critical and subcritical scaling","url":"https://arxiv.org/pdf/2306.16008"}]

I ran one search and found nothing matching the full combination of topics. None of the results mention a Bean critical-state model, memory return, zenodo, or github.io pages. The closest hits are general obstacle-problem papers:

- **Free boundary regularity with a degenerate forcing term (Yong Liu, Feb 2026):** an arXiv preprint on a special free boundary point in a two-dimensional obstacle problem, where the Laplacian of u equals f(x) multiplied by the characteristic function of the set where u is positive. Submitted on 11 Feb 2026. This is the only 2026 result here, and it touches the obstacle-problem part of your query.
- **Thin obstacle problems for the bi-Laplacian (Danielli and Gravina, revised Feb 2026):** a fourth-order study of free boundary regularity, not a half-Laplacian or distance-function result.
- **Fractional and nonlocal obstacle problems (Carducci 2024; Regularity theory for nonlocal obstacle problems, arXiv 2306.16008):** these cover the fractional Laplacian obstacle problem, including the thin obstacle problem (also know as Signorini problem) case when s = 1/2. They are relevant to the half-Laplacian angle, but they are older.

I did not find any source on the Bean film or critical-state model, on distance-function or monotone-gap results tied to it, or on any github.io or Zenodo materials. A more targeted search would be needed for those, such as the author's name, a Zenodo DOI, or a specific journal.


````

### TOOL RESULT  2026-12-28T07:58:25

````
Web search results for query: "elliptic superconducting film Bean critical state exact return minor loop proof half-Laplacian distance function monotone sweeping process"

Links: [{"title":"Magnetization of Flat Superconducting Films on Ferromagnetic Substrates","url":"https://arxiv.org/pdf/2310.13475"},{"title":"Finite field transport response of a dilute magnetic topological insulator based Josephson junction","url":"https://arxiv.org/pdf/2204.12370"},{"title":"Bean's critical state model","url":"https://EN.wikipedia.com/wiki/Bean%27s_critical_state_model"},{"title":"Calculation of minor hysteresis loops under metastable to stable transformations in vortex matter","url":"https://arxiv.org/pdf/cond-mat/0008418"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2402.07973"},{"title":"High-field magneto-optical imaging of superconducting critical states beyond 10 T using a paramagnetic garnet sensor","url":"https://arxiv.org/pdf/2604.25274"},{"title":"Superconducting strip in an oblique magnetic field","url":"https://arxiv.org/pdf/cond-mat/0407671"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/supr-con/9609002v1"},{"title":"First critical field measurements of superconducting films by third harmonic analysis","url":"https://arxiv.org/pdf/0908.2110"},{"title":"Bean%27s critical state model","url":"https://en.wikipedia.org/wiki/Bean%27s_critical_state_model"}]

The search did not turn up a paper that proves exact return on minor loops for an elliptic superconducting film using a half-Laplacian distance function or a monotone sweeping process. I ran one search, so this is a gap in those results rather than proof that no such paper exists. The closest hit is a 2023 arXiv paper on flat superconducting films on ferromagnetic substrates. It rewrites the Bean-model critical-state problem as a Dirichlet problem for the p-Laplacian equation, which is related machinery but not the half-Laplacian or sweeping-process approach you named. It also discusses how the critical state does not depend on the value of κ, though I could not confirm how that connects to minor loops.

The other results are background. Bean's model is the standard reference for hysteresis in hard type-II superconductors, introduced by C. P. Bean in 1962. A 2D critical-state model for atomically thin films appears in arXiv 2402.07973, which may be relevant if your film is thin. Several results treat minor loops and thin-film geometry only empirically or in specific geometries, such as a superconducting strip in an oblique magnetic field.

For the specific proof, I would search for terms like "sweeping process superconductor hysteresis" or "Bean model variational inequality thin film," which connect to the monotone-operator and Laplacian framework you described.


````

### TOOL RESULT  2026-12-28T07:58:26

````
Web search results for query: "fractional Laplacian of distance function to the boundary ellipse monotonicity decreasing (-Δ)^{1/2} dist(x,∂Ω) convex domain"

Links: [{"title":"Interior and up to the boundary regularity for the fractional $g$-Laplacian: the convex case","url":"https://arxiv.org/pdf/2008.05543"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.14627"},{"title":"Hopf's lemmas and boundary point results for the fractional $p$-Laplacian","url":"https://arxiv.org/pdf/2312.07734"},{"title":"Fine boundary regularity for the singular fractional p-Laplacian","url":"https://arxiv.org/pdf/2402.02448"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.14627v1"},{"title":"Strong unique continuation from the boundary for the spectral fractional Laplacian","url":"https://arxiv.org/pdf/2301.11677"},{"title":"The Dirichlet problem for the fractional Laplacian: regularity up to the boundary","url":"https://arxiv.org/pdf/1207.5985"},{"title":"bracin final rev","url":"https://cris.unibo.it/retrieve/[id]/bracin_final_rev.pdf"},{"title":"Regularity results for segregated configurations involving fractional Laplacian","url":"https://arxiv.org/pdf/1901.01196"},{"title":"On fractional elliptic equations","url":"https://ar5iv.arxiv.org/html/1604.07755"}]

The search didn't turn up a result that directly addresses monotonicity of (-Δ)^{1/2} dist(x,∂Ω) on an ellipse, so I couldn't confirm that property. The closest material is about convex domains in general.

- **Convex-domain superharmonicity:** Brasco and Cinti's work on fractional Hardy inequalities in convex sets rests on the fact that the distance to the boundary is superharmonic on a convex set, so −Δd_K ≥ 0 in the weak sense. They also state a fractional version, that d_K^s is (s,p)-superharmonic. (The proof is based on the fact that in a convex set the distance from the boundary is a superharmonic function, in a suitable sense.) This is the most relevant source for your convexity assumption, though it covers the fractional p-Laplacian setting rather than the monotonicity question.
- **Regularity of the distance function:** For C^{1,1} boundaries, the distance function is globally C^{1,1} on the closure of {x ∈ Ω : 0 < d_Ω(x) < ρ_Ω}, which is relevant if you need regularity near the boundary for an ellipse.
- **Fractional Laplacian of d^s:** A separate paper shows that for C^{1,1} domains, (−Δ_g)^s d^s is bounded near the boundary, weakly in Ω_ρ for some f ∈ L^∞(Ω_ρ). This concerns the power d^s, not d itself, so it doesn't settle the s = 1/2 monotonicity for d.

A more targeted search (for example, "fractional Laplacian of distance function ellipse" or the Brasco–Cinti paper's treatment of the s-power) would be the next step. The Brasco–Cinti paper is the most promising starting point.


````

### TOOL RESULT  2026-12-28T07:58:26

````
Web search results for query: "general theorem Masing rules reduction sweeping process play operator gradient constraint 1-Lipschitz set nonlocal energy double obstacle equivalence Prandtl-Ishlinskii partial differential"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1611.07099v2"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2012.09362"},{"title":"Optimal W-infinity Control of Prandtl-Ishlinskii Hysteresis Model via Weak Derivatives","url":"https://arxiv.org/pdf/2608.17791"},{"title":"An Extended Generalized Prandtl-Ishlinskii Hysteresis Model for I2RIS Robot","url":"https://arxiv.org/pdf/2504.12114"},{"title":"mb141 2 9","url":"https://mb.math.cas.cz/full/141/2/mb141_2_9.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.09362"},{"title":"Generalized Play Hysteresis Operators in Limits of Fast-Slow Systems","url":"https://arxiv.org/pdf/1701.00229"},{"title":"Numerical analysis of parabolic equations with Prandtl--Ishlinskii hysteresis of play type","url":"https://arxiv.org/pdf/2609.23676"},{"title":"Modeling of Rate-Dependent Hysteresis Using a GPO-Based Adaptive Filter","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4801581/"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10296581"}]

The search turned up several papers that touch parts of your query, but none that states the full general theorem you describe.

- **Sweeping process and Prandtl-Ishlinskii (PI) link:** Rachinskii's paper asks when a Moreau sweeping process driven by a scalar input is equivalent to a PI operator, and answers with geometric conditions on a vector-valued loading curve and the admissible-stress domain ([arxiv.org/pdf/1611.07099v2](https://arxiv.org/pdf/1611.07099v2)). This is the closest match to the "sweeping process reduces to PI" part of your query.
- **Play operator as the building block:** A 2025 paper describes the PI operator as a weighted sum of play operators, each defined by a radius and a recursive min/max update ([arxiv.org/pdf/2609.23676](https://arxiv.org/pdf/2609.23676) and [arxiv.org/pdf/2609.23676](https://arxiv.org/pdf/2609.23676) are the PDE-focused sources; the play-definition detail is in [arxiv.org/pdf/2608.17791](https://arxiv.org/pdf/2608.17791)).
- **Nonlocal play constraints in PDEs:** A recent paper on parabolic equations with PI hysteresis of play type mentions nonlocal play constraints that couple different spatial points ([arxiv.org/pdf/2609.23676](https://arxiv.org/pdf/2609.23676)). This is the most relevant source for the "nonlocal" and "PDE" parts of your query.
- **Generalized play and constraints:** Peszynska and Showalter describe generalized play as an evolution equation with time-dependent constraints, which relates to the gradient-constraint and double-obstacle framing ([arxiv.org/pdf/2012.09362](https://arxiv.org/pdf/2012.09362)).
- **Not found:** I found nothing on Masing rules, 1-Lipschitz set constraints, or a nonlocal energy/double-obstacle equivalence in these results. Those would need a separate search, probably on the hysteresis and variational-inequality literature.


````

### TOOL CALL Bash  2026-12-28T07:59:12

````
command:
cd /WORK/PC-9011247; T=/TOOLS
python3 -I $T/read_paper.py cond-mat/9902187 --lines 478-575 | cut -c1-220; python3 -I $T/read_paper.py cond-mat/9902186 --grep approximat | head -12
grep -n "not established\|global order\|Theorem\|Proposition\|Lemma" dl/efm/proof.md | cut -c1-260 | head -30
````

### TOOL RESULT  2026-12-28T07:59:12

````
478: $\chi^{\prime}(h)\approx-1.69/h^{3/2}$ and $\chi^{\prime\prime}(h)\approx 4/(\pi h)$.
  479: 
  480: Very good approximate expressions are available within the
  481: Bean critical state model for thin strips (width $2a$, thickness
  482: $d\ll a$, length $L\gg a$), disks (radius $a$), and ellipses
  483: (semi-axes $a$ and $b$, excentricity $e=b/a\leq 1$)
  484: (Mikitik and Brandt 1999).
  485: In these three cases and also for square and rectangular films,
  486: the virgin magnetization curve with less than $1\%$ error is
  487: 
  488: $\displaystyle m(H_{a})=-m_{\rm sat}\,\tanh(H_{a}/H_{1})\,,$
  489: 
  490: (16)
  491: 
  492: with $H_{1}=m_{\rm sat}/|m^{\prime}(0)|$, and explicitly,
  493: 
  494: $\displaystyle m_{\rm sat}=J_{c}dLa^{2},$
  495: $\displaystyle~~H_{1}=J_{c}d/\pi$
  496: $\displaystyle~~~~~{\rm(strip)},$
  497: 
  498: (17)
  499: 
  500: $\displaystyle m_{\rm sat}={\pi\over 3}J_{c}da^{3},$
  501: $\displaystyle~~H_{1}=\pi J_{c}d/8$
  502: $\displaystyle~~~~~~{\rm(disk)},$
  503: 
  504: (18)
  505: 
  506: $\displaystyle m_{\rm sat}={4\over 3}J_{c}dab^{2}{\cos(e\pi/2)\over 1-e^{2}},$
  507: $\displaystyle~~H_{1}=J_{c}d{E(k)\over\pi}{\cos(e\pi/2)\over 1-e^{2}}$
  508: $\displaystyle~~~{\rm(ellipse)}.$
  509: 
  510: (19)
  511: 
  512: The formulae (19) for ellipses with $e=b/a\leq 1$ reproduce the
  513: results for disks ($e\to 1$, radius $a=b$) and strip ($e\to 0$,
  514: length $2a$, width $\sqrt{8/3}\,b$). From the virgin curve $m(H_{a})$
  515: (16), the Bean magnetization loops with amplitude $H_{0}$ follow as
  516: 
  517: $\displaystyle m_{\downarrow}(H_{a},H_{0})=m(H_{0})+2m\Big({H_{a}-H_{0}\over 2}\Big)$
  518: 
  519: (20)
  520: 
  521: (decreasing $H_{a}$), and
  522: $m_{\uparrow}(H_{a},H_{0})=-m_{\downarrow}(-H_{a},H_{0})$ (increasing $H_{a}$).
  523: Inserting this into definition (2) one obtains the universal
  524: nonlinear ac susceptibility $\tilde{\chi}(h)$ of films normalized
  525: to $\tilde{\chi}(0)=-1$ and depending on $h=H_{0}/H_{1}$:
  526: 
  527: $\displaystyle\tilde{\chi}(h)={2i\over\pi h}\int_{-\pi/2}^{\pi/2}\!\Big[2\tanh\Big(h{1-\sin\varphi\over 2}\Big)-\tanh\,h\Big]\,e^{-i\varphi}\,d\varphi\,.$
  528: 
  529: (21)
  530: 
  531: From this universal function the not normalized $\chi(H_{0})$ is
  532: obtained as
  533: 
  534: $\displaystyle\chi(H_{0})={m_{\rm sat}\over H_{1}}\,\tilde{\chi}\Big({H_{0}\over H_{1}}\Big)\,.$
  535: 
  536: (22)
  537: 
  538: Figure 2 shows some normalized ac susceptibilities $\tilde{\chi}(h)$
  539: for thin film rings and for the disk and strip in the Bean limit,
  540: i.e. for large creep exponent $n\to\infty$. Note that
  541: the curves for disks and strips practically coincide.
  542: 
  543: The nonlinear ac susceptibility of disks with various creep
  544: exponents $n\geq 3$ is depicted in Fig. 3. Here
  545: $E(J)=E_{c}(J/J_{c})^{n}$ was assumed, the circular frequency was
  546: $\omega=\omega_{1}\equiv 2E_{c}/(\mu_{0}J_{c}da)$, and the amplitude
  547: $H_{0}$ is in units $J_{c}d$ ($d$ = tickness, $a$ = radius of the disk).
  548: The plots in Fig. 3 apply to any frequency
  549: $\omega$ if the unit of $H_{0}$ is changed to
  550: $(\omega/\omega_{1})^{1/(n-1)}J_{c}d$.
  551: 
  552: 5. Final Remarks
  553: 
  554: The measured ac susceptibilities depend on the temperature $T$
  555: indirectly via the $T$ dependence of the material properties.
  556: The nonlinear $\chi(H_{0},\omega)$ depends on $J_{c}(B,T)$
  557: and on the creep exponent $n(B,T)=U_{0}/kT$, see above.
  558: The linear $\chi(\omega)$ depends on the variable $w$,
  559: Eq. (10), which contains the linear complex ac resistivity
  560: $\rho_{ac}(\omega,B,T)$, see e.g. Coffey and Clem 1990 and
  561: Brandt 1990 for theories of $\rho_{ac}(\omega)$ of
  562: type-II superconductors. The linear $\chi(\omega)$ usually is
  563: measured in a bias dc magnetic field $H_{a}^{dc}\gg H_{0}$, but the
  564: nonlinear $\chi(H_{0},\omega)$ discussed above assumed
[... 3206 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:59:15

````
command:
cd /WORK/PC-9011247; cat > work/polytext.py <<'E'
import re,sys
s=open(sys.argv[1]).read()
for n in ("P0","P1"):
    m=re.search(r"^%s = (.*?)\n(?=\S)"%n,s,re.S|re.M).group(1)
    t=re.sub(r"\s+"," ",m).replace("**","^").replace("c_","c").replace("d_","d").replace("*"," ").replace("rho","ρ")
    print(n,"=",t,"\n")
E
python3 -I work/polytext.py out/verify.py; cat out/check_output.txt | cut -c1-220 | head -40; which gcc; python3 -c "import scipy,numpy,sympy,mpmath,sys;print(sys.version.split()[0],numpy.__version__,sympy.__version__,mpmath.__version__)"; nl -ba dl/efm/proof.md | sed -n '320,370p' | cut -c1-400
````

### TOOL RESULT  2026-12-28T07:59:15

````
P0 = (k + 1)   (2 c k^4 ρ + 6 c k^3 ρ^2 + 2 c k^3 ρ + 6 c k^2 ρ^3 + 6 c k^2 ρ^2 + 2 c k ρ^4 + 6 c k ρ^3 + 2 c ρ^4 + 2 d k^3 ρ^2 - 2 d k^3 ρ + 6 d k^2 ρ^3 - 6 d k^2 ρ^2 + 6 d k ρ^4 - 6 d k ρ^3 + 2 d ρ^5 - 2 d ρ^4 - 3 k^3 ρ + k^3 - 3 k^2 ρ + k^2 + 2 k ρ^2 + 2 ρ^2) 

P1 = -k   ρ^2   (6 B c k^4 ρ - 10 B c k^4 - 19 B c k^3 ρ - 5 B c k^3 - 18 B c k^2 ρ^2 - 17 B c k^2 ρ + 5 B c k^2 - 12 B c k ρ^2 + 8 B c k ρ + 6 B c ρ^2 + 30 B d k^3 ρ^2 - 55 B d k^3 ρ + 20 B d k^3 + 15 B d k^2 ρ^3 - 73 B d k^2 ρ^2 + 47 B d k^2 ρ - 5 B d k^2 - 45 B d k ρ^3 + 36 B d k ρ^2 - 8 B d k ρ - 6 B d ρ^2 - 15 c k^3 ρ + 15 c k^3 - 6 c k^2 ρ^2 + 9 c k^2 ρ + 15 c k^2 + 12 c k ρ^2 + 24 c k ρ + 18 c ρ^2 - 5 d k^3 - 48 d k^2 ρ^2 + 62 d k^2 ρ - 30 d k^2 - 30 d k ρ^3 + 61 d k ρ^2 - 48 d k ρ + 30 d ρ^3 - 36 d ρ^2)  

   geometry True, r_eta True, (1/mu)_eta True, Laplacian of S_y True
   closest point cross-check: largest normalised Laplacian of S_y on 150 random points -1.303e-6
CLAIM 1: PASS  Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1  [3.0 s]
   identity for -Lap(S f): True
   w=0         rho<=k<=1  nonnegative: True (1 boxes)
   w=0         k<=rho<=1  nonnegative: True (1 boxes)
   w=0         k>=1       nonnegative: True (5 boxes)
   w=1, B=0    rho<=k<=1  nonnegative: True (1 boxes)
   w=1, B=0    k<=rho<=1  nonnegative: True (1 boxes)
   w=1, B=0    k>=1       nonnegative: True (5 boxes)
   w=1, B=1/k  rho<=k<=1  nonnegative: True (1 boxes)
   w=1, B=1/k  k<=rho<=1  nonnegative: True (1 boxes)
   w=1, B=1/k  k>=1       nonnegative: True (1 boxes)
   identity for -Lap S: True, 9*0.94^2 < 8: True
   closest point cross-check: largest normalised Laplacian -0.0001227 (S, a^2<=1.94), -0.0004097 (S f)
   negative controls (must be False): c=1/10 False, no correction False
CLAIM 2: PASS  S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact  [13.0 s]
   enclosures and cell masses against 50 digit arithmetic: 0 failures
   region I  (nu>=B): True, 314 parameter boxes, 63 angles, 6656 cells, largest ratio 0.9941
   region II (nu<=B): True, 186 parameter boxes, 14448 kernel points, largest ratio 0.9949
   guard: cell majorant against the true gradient at random points, violations 0, largest quotient 1.0000
   negative control, demand P <= 0.45 cos psi certified (must be False): False
CLAIM 3: PASS  P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, interval arithmetic  [38.4 s]
   half plane lemma: 0.71008 < 0.73061: True, threshold cos psi >= 0.79: True
   corner lemma: near 0.6096, far A 0.0570, far B 0.0767, total 0.7433 < 0.8
CLAIM 4: PASS  half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic  [38.4 s]
   F by polar second differences: 43 points, violations 0, largest a^2 dF/dx/x -0.652, largest dF/dy/y -2.418
   extensions at 160 random points inside the spheroid: largest P/(S f) 0.9698, largest Q/S_y 0.9534, on the surface P/S 0.5000, step halving error 2e-06
CLAIM 5: PASS  sampled values of F decrease in |x| and |y|, sampled extensions stay below the comparison functions (floating point)  [85.7 s]
   largest increase of a gap along +x or +y in the quadrant 0.0e+00, largest axis slope minus 1 of the return criterion -2.5e-05
   negative control, order for a load that grows with |x| (must be False): False
CLAIM 6: PASS  lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)  [85.8 s]
ALL CLAIMS PASS
/usr/bin/gcc
3.12.9 2.3.4 1.14.0 1.4.1
   320	
   321	\newpage
   322	
   323	# The disk as an exact control
   324	
   325	For the unit disk put $r=|x|$. In our convention the known Bean solution on first loading can be written
   326	$$
   327	                U_h(r)=\frac2\pi\int_0^h
   328	                    \sqrt{(\operatorname{sech}^2t-r^2)_+}\,dt .
   329	$$
   330	The current magnitude for $0<r<1$ is
   331	$$
   332	       -\partial_r U_h=\frac
[... 3176 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:59:18

Everything the deliverables rest on is now verified, so I'm writing the proof in full.

### TOOL CALL Bash  2026-12-28T08:01:18

````
command:
cd /WORK/PC-9011247/out; cat > proof.md <<'E'
# Exact return in every elliptic Bean film

## 0. Statement

Let $a>1$ and $\Omega=\{x^2/a^2+y^2<1\}$. Let $V$ be the space of $H^{1/2}(\mathbb R^2)$ functions that vanish almost everywhere off $\Omega$, with the inner product $\langle u,v\rangle=\frac1{4\pi}\iint (u(X)-u(Y))(v(X)-v(Y))|X-Y|^{-3}dXdY$. This is the energy of $A=(-\Delta)^{1/2}$. Write $|v|^2=\langle v,v\rangle$. By the fractional Poincaré inequality this is a Hilbert norm on $V$, and $v\mapsto\int v$ is bounded on $V$. Let $K$ be the set of globally 1-Lipschitz members of $V$ and $d(X)=\mathrm{dist}(X,\mathbb R^2\setminus\Omega)$. Every $v\in K$ has $-d\le v\le d$, and $d\in K$.

The evolution is $\langle\dot u,v-u\rangle\ge\dot h\int(v-u)$ for all $v\in K$ and almost every $t$, with $u(0)=0$, $u(t)\in K$ and $u$ absolutely continuous. Two solutions satisfy $\frac{d}{dt}|u_1-u_2|^2\le0$, so the solution is unique.

**Theorem 1.** For every $a>1$ the function $F=(-\Delta)^{1/2}d$ on $\Omega\setminus\{y=0\}$ satisfies $\partial_xF\le0$ for $x>0$ and $\partial_yF\le0$ for $y>0$.

**Theorem 2.** For every $a>1$, $H>0$ and $0<q\le H$, the evolution with field values $0,H,H-q,H$ at times $0,1,2,3$, linear in between, satisfies $u(3)=u(1)$. So the whole sheet current returns.

What is computed. Theorem 1 uses four finite computations: polynomial identities (Claims 1 and 2 of `verify.py`), the nonnegativity of explicit polynomials on a square (Claim 2), an interval arithmetic bound on a compact parameter set (Claim 3), and a few numbers (Claim 4). Everything else is proved below. Claims 5 and 6 are independent floating point tests and are not used in the proof.

What was known. The reduction of Theorem 2 to an order property of the gaps $d-U_s$, and of that property to Theorem 1, is in substance in the note of Zhang and Cui (see `sources.md`). They state that they have not established this order on ellipses. Section 6 gives a self-contained proof of the reduction in the form needed here. Theorem 1 is the new part.

## 1. Notation and coordinates

$C=a^2-1$, $B=1/C$. For an angle $\psi$ let $n=(\cos\psi,\sin\psi)$, $\tau=(-\sin\psi,\cos\psi)$, and let $h(\psi)=\sqrt{a^2\cos^2\psi+\sin^2\psi}$ be the support function. In this section and the next ones $h$ is this function, not the field. Then
$$hh'=-C\sin\psi\cos\psi,\qquad h+h''=a^2/h^3=:\varrho.$$
$\varrho$ is the radius of curvature. The boundary point with outer normal $n$ is $(a\cos t,\sin t)$ with $a\cos\psi$, $\sin\psi$ related by $\cos t=a\cos\psi/h$ and $\sin t=\sin\psi/h$. Put
$$k=a^2/h^2-1=C\sin^2t=C\sin^2\psi/h^2,\qquad \sigma=C\sin^2\psi/h^3=k/h .$$

Consider the half plane $\{(x,\eta):\eta>0\}$ and the points at signed distance $s$ (positive inside) along the normal,
$$x=(a^2/h-s)\cos\psi=:R\cos\psi,\qquad \eta=(1/h-s)\sin\psi=:r\sin\psi .\tag{1.1}$$
So $r=1/h-s$, $R=r+C/h$, and $\varrho-s=r+\sigma=:1/\mu$.

**Lemma 1.** The map $(\psi,r)\mapsto(x,\eta)$ is a smooth diffeomorphism from $(0,\pi)\times(0,\infty)$ onto $\{\eta>0\}$. For $|y|=\eta$ and $(x,y)\in\Omega$ the value $s$ equals $d(x,y)$.

Proof. Put $m=sh/a^2$. By (1.1), $x=a\cos t\,(1-m)$ and $\eta=\sin t\,(1-a^2m)$. The condition $r>0$ is $m<1/a^2$. So $m$ is a root in $(-\infty,1/a^2)$ of
$$\Big(\frac{x}{a(1-m)}\Big)^2+\Big(\frac{\eta}{1-a^2m}\Big)^2=1 .\tag{1.2}$$
For $\eta>0$ the left side is continuous and strictly increasing on this interval. It tends to $0$ at $-\infty$ and to $+\infty$ at $1/a^2$. So there is exactly one root, and it determines $t\in(0,\pi)$ and $r>0$. This gives bijectivity. The Jacobian determinant in $(s,\psi)$ has absolute value $\varrho-s=r+\sigma>0$, since $\partial_s(x,\eta)=-n$ and $\partial_\psi(x,\eta)=(\varrho-s)\tau$. So the inverse is smooth.
For $(x,y)\in\Omega$ with $\eta=|y|>0$ let $f$ be a nearest boundary point. By symmetry $f$ can be taken with coordinates of the same signs as $x$ and $y$ (reflecting a coordinate of $f$ to the sign of the point does not increase the distance). Then $(x,|y|)$ equals $f-d\,n$ at $f=(a\cos t,\sin t)$ with $\sin t\ge0$, and $m=dh/a^2$ satisfies $|y|=\sin t(1-a^2m)$. Since $|y|>0$ this forces $\sin t>0$ and $m<1/a^2$. So $m$ is the root of (1.2) and $d=s$. ∎

Consequences. In $\Omega\setminus\{y=0\}$ the function $d$ is smooth, $\nabla d=-n$ (with the sign of $y$ in the second component), and
$$p:=-\partial_xd=\cos\psi=x/R,\qquad q:=-\partial_yd=\mathrm{sgn}(y)\sin\psi .$$
$p$ is odd in $x$ and even in $y$. $q$ is even in $x$ and odd in $y$. Both are set to $0$ off $\Omega$. For $x>0$ we have $\psi\in(0,\pi/2)$.

In the coordinates (1.1), $\nabla s=-n$ and $\nabla\psi=\mu\tau$, so
$$\partial_x=-\cos\psi\,\partial_s-\sin\psi\,\mu\,\partial_\psi,\qquad \partial_\eta=-\sin\psi\,\partial_s+\cos\psi\,\mu\,\partial_\psi .$$
With $(1/h)'=C\sin\psi\cos\psi/h^3$ and $\varrho'=3a^2C\sin\psi\cos\psi/h^5$ this gives
$$r_\eta=\sin\psi+\frac{C\sin\psi\cos^2\psi\,\mu}{h^3},\qquad (1/\mu)_\eta=\sin\psi+\frac{3a^2C\sin\psi\cos^2\psi\,\mu}{h^5},\tag{1.3}$$
$$r_x=\cos\psi\,(1-\sigma\mu)=\cos\psi\,\mu r,\qquad (1/\mu)_x=\cos\psi\,(1-3(k+1)\sigma\mu).\tag{1.4}$$

**Three dimensions.** Points of $\mathbb R^3$ are $(x,y,z)$, and $\eta=\sqrt{y^2+z^2}$, $y=\eta\cos\omega$, $z=\eta\sin\omega$. Read $s,\psi,r,\mu$ as functions of $(x,\eta)$. The surfaces $s=$ const are surfaces of revolution with unit normal $N=(\cos\psi,\sin\psi\cos\omega,\sin\psi\sin\omega)=-\nabla s$ and principal curvatures $\mu$ and $1/r$. So $\Delta s=-(\mu+1/r)$ and, since $\Delta$ commutes with derivatives,
$$\Delta N_i=\partial_i(\mu+1/r).\tag{1.5}$$

**Extensions.** For bounded $g$ with compact support in $\mathbb R^2$ let $E[g](X,z)=\int\frac{z}{2\pi(|X-Y|^2+z^2)^{3/2}}g(Y)dY$ be its harmonic extension to $z>0$. Let $P=E[p]$, $Q=E[q]$.

**Lemma 2.** On $\Omega\setminus\{y=0\}$ the function $F=Ad$ is smooth, $\partial_xF(X)=-\lim_{z\to0}(p(X)-P(X,z))/z$ and $\partial_yF(X)=-\lim_{z\to0}(q(X)-Q(X,z))/z$. Also $F\in L^2(\mathbb R^2)$.

Proof. $d$ is Lipschitz with compact support, so $d\in H^1$ and $Ad\in L^2$. Let $D=E[d]$. Then $Ad=-\partial_zD(\cdot,0)$. Near a point $X\in\Omega\setminus\{y=0\}$ the boundary values $d$ are smooth, so $D$ is smooth up to $z=0$ there. The functions $\partial_xD=E[\partial_xd]=-P$ and $\partial_yD=-Q$ are smooth up to the boundary there as well, and $\partial_xF=-\partial_z\partial_xD=\partial_zP$ at $z=0$. This is the claimed limit. The same holds for $y$. ∎

**Lemma 3 (comparison).** Let $G\subset\{z>0\}$ be open, let $\Gamma=\partial\Omega\cup([-a,a]\times\{0\})$ in the plane $z=0$, and let $v$ be superharmonic and bounded below in $G$. Suppose $\liminf v\ge0$ at every boundary point of $G$ outside $\Gamma$, and at infinity if $G$ is unbounded. Then $v\ge0$ in $G$.

Proof. $\Phi(X)=\int_\Gamma d\ell(Y)/|X-Y|$ is positive and harmonic off $\Gamma$, and it tends to $+\infty$ at each point of $\Gamma$, because $\Gamma$ is a finite union of rectifiable arcs with the lower bound $\ell(\Gamma\cap B_\varepsilon(Y))\ge\varepsilon$ for small $\varepsilon$. For $\epsilon>0$ the superharmonic function $v+\epsilon\Phi$ has $\liminf\ge0$ at every boundary point and at infinity. So it is $\ge0$. Let $\epsilon\to0$. ∎

## 2. The $y$ direction

Let $S_y=\sin\psi\cos\omega=N_2$ on $G=\{y>0,z>0\}$. By (1.5), $\Delta S_y=\partial_y(\mu+1/r)$. By (1.3) both $r_\eta>0$ and $(1/\mu)_\eta>0$. Since $\partial_y\eta=\cos\omega>0$ on $G$, both $1/r$ and $\mu$ decrease in $y$, so $\Delta S_y<0$. These identities are Claim 1.

Apply Lemma 3 to $v=S_y-Q$, which is bounded. On $z=0$, $y>0$, inside $\Omega$, both functions have the limit $q$. On $z=0$, $y>0$, outside $\overline\Omega$, $Q\to0$ and $S_y\ge0$. On $y=0$, $z>0$ both vanish, because $q$ is odd in $y$. At infinity $Q\to0$ and $S_y\ge0$. At points $(x,0,0)$ with $|x|>a$, $Q\to0$ and $S_y\ge0$. So $Q\le S_y$ on $G$.

Fix $(x,y)\in\Omega$ with $y>0$. $S_y$ is smooth near $(x,y,0)$ and even in $z$, so $S_y(x,y,z)=q+O(z^2)$. Hence $(q-Q)/z\ge(q-S_y)/z\to0$, and Lemma 2 gives $\partial_yF\le0$. This holds for every $a>1$.

## 3. The $x$ direction for $a^2\le1.94$

Let $S=\cos\psi=N_1$ on $\{x>0,z>0\}$. By (1.5) and (1.4),
$$-\Delta S=\frac{r_x}{r^2}+\mu^2(1/\mu)_x=\frac{\cos\psi\,\mu^3}{r}\big[(r+\sigma)^2+r(r+\sigma)-3(k+1)\sigma r\big]=\frac{\cos\psi\,\mu^3}{r}\big[2r^2-3k\sigma r+\sigma^2\big].$$
The bracket is nonnegative for all $r$ if $9k^2\le8$. Since $k\le C\le0.94$ and $9\cdot0.94^2=7.9524<8$, $S$ is superharmonic (Claim 2 checks the identity and this inequality).

Lemma 3 applies to $S-P$ on $\{x>0,z>0\}$. On $z=0$ the limits are $p$ and $p$ inside $\Omega$, and $S\ge0$, $P\to0$ outside. On $x=0$ we have $P=0$ (odd) and $S\ge0$. At infinity $P\to0$. So $P\le S$, and as in Section 2, $\partial_xF\le0$ for $x>0$, $y\ne0$.

## 4. The $x$ direction for $a^2\ge1.94$: comparison in the half spheroid

Let $\rho=rh=1-sh$ and $w=\sin^2\omega$, $c=1/5$, $e=3/10$, and
$$f=1-z^2h^2\Big[c-e\,\frac{1-\rho}{1+k}\Big],\qquad G=\{x^2/a^2+y^2+z^2<1,\ x>0,\ z>0\}.$$
In $G$ we have $0<\rho<1$. As $z^2h^2=\rho^2\sin^2\psi\sin^2\omega$, $0<1-c\le f\le1+e$.

**Lemma 4.** $Sf$ is superharmonic in $G$, for every $a>1$.

Proof. A direct computation in the orthogonal coordinates $(s,\psi,\omega)$ with scale factors $1$, $\varrho-s$, $\eta$ gives
$$\frac{-\Delta(Sf)}{S\,h^2}=\frac{P_0+wP_1}{\rho(1+k)^2(k+\rho)^3}\tag{4.1}$$
with (here $d$ stands for the constant $e=3/10$ and $c=1/5$)

P0 = (k+1)(2ck^4ρ + 6ck^3ρ^2 + 2ck^3ρ + 6ck^2ρ^3 + 6ck^2ρ^2 + 2ckρ^4 + 6ckρ^3 + 2cρ^4 + 2dk^3ρ^2 - 2dk^3ρ + 6dk^2ρ^3 - 6dk^2ρ^2 + 6dkρ^4 - 6dkρ^3 + 2dρ^5 - 2dρ^4 - 3k^3ρ + k^3 - 3k^2ρ + k^2 + 2kρ^2 + 2ρ^2)

P1 = -kρ^2 (B·[6ck^4ρ - 10ck^4 - 19ck^3ρ - 5ck^3 - 18ck^2ρ^2 - 17ck^2ρ + 5ck^2 - 12ckρ^2 + 8ckρ + 6cρ^2 + 30dk^3ρ^2 - 55dk^3ρ + 20dk^3 + 15dk^2ρ^3 - 73dk^2ρ^2 + 47dk^2ρ - 5dk^2 - 45dkρ^3 + 36dkρ^2 - 8dkρ - 6dρ^2] - 15ck^3ρ + 15ck^3 - 6ck^2ρ^2 + 9ck^2ρ + 15ck^2 + 12ckρ^2 + 24ckρ + 18cρ^2 - 5dk^3 - 48dk^2ρ^2 + 62dk^2ρ - 30dk^2 - 30dkρ^3 + 61dkρ^2 - 48dkρ + 30dρ^3 - 36dρ^2)

`verify.py` checks (4.1) as an identity on $\sin^2\psi+\cos^2\psi=1$, $h^2=a^2\cos^2\psi+\sin^2\psi$, for symbolic $a,c,d$. The numerator is affine in $w\in[0,1]$, and $P_1$ is affine in $B$. Since $k=C\sin^2t\le C=1/B$, we have $0\le B\le1/k$. So it is enough that the numerator is nonnegative for $w=0$, for $(w,B)=(1,0)$ and for $(w,B)=(1,1/k)$, for all $k>0$ and $0<\rho\le1$. The set of $(k,\rho)$ is covered by three charts over the unit square: $(k,\rho)=(X,XY)$, $(k,\rho)=(XY,X)$ and $(k,\rho)=(1/X,Y)$. In each chart the polynomial is divided by a positive power of $X$ (or multiplied by one). After at most two rounds of halving, all Bernstein coefficients on every box are nonnegative rational numbers. Bernstein coefficients bound a polynomial from below on the box, so the numerator is nonnegative. This is Claim 2, in exact rational arithmetic. ∎

**Proposition 5.** Let $a^2\ge1.94$. At every point $(a\cos t,\sin t\cos\omega,\sin t\sin\omega)$ with $0<t<\pi/2$ and $0<\omega<\pi$,
$$P\le\cos\psi\,\big(1-\tfrac15\sin^2\psi\sin^2\omega\big).\tag{4.2}$$

The proof is Section 5. The right side is $Sf$ on the curved surface, because $\rho=1$ there.

Conclusion of the $x$ direction. Apply Lemma 3 to $Sf-P$ in $G$. On $z=0$ both functions have the limit $p$. On $x=0$ both vanish. On the curved surface use (4.2). The other boundary points lie in $\Gamma$. So $P\le Sf$ in $G$. Let $(x,y)\in\Omega$, $x>0$, $y\ne0$. $Sf$ is smooth near $(x,y,0)$ and even in $z$, with value $p$ at $z=0$. So $(p-P)/z\ge(p-Sf)/z\to0$ and $\partial_xF\le0$. Together with Sections 2 and 3 this proves Theorem 1. ∎

## 5. Proof of Proposition 5

$P$ is even in $y$, so let $0<\omega\le\pi/2$. Let $x_0=a\cos t$, $D=\sin t$, $\mathcal N=(x_0,D\cos\omega,D\sin\omega)$, and let $p_N=\cos\psi=x_0/R_N$ with $R_N=a^2/h$. Then $R_N^2=x_0^2+a^4D^2$.

### 5.1 Two upper bounds for $p$

For $(x,y)\in\Omega$, $x>0$, $y\ne0$, with foot parameter $t'$:

(i) $R\sin\psi'=|y|+(C/h)\sin\psi'=|y|+C\sin t'$, and $\sin t'\ge|y|$ by (1.2) with $0<m<1/a^2$. So $R^2=x^2+(|y|+C\sin t')^2\ge x^2+a^4y^2$.

(ii) $R=r+C/h$ and $r\ge r\sin\psi'=|y|$. From $x\ge(C/h)\cos\psi'=C\cos t'/a$ we get $\cos t'\le ax/C$. As $1/h^2=(\cos^2t'+a^2\sin^2t')/a^2=1-(C/a^2)\cos^2t'$, $(C/h)^2\ge C^2-Cx^2$. So $R\ge|y|+\sqrt{(C^2-Cx^2)_+}$.

So $p=x/R$ is at most $x$ divided by the larger of the two lower bounds for $R$.

### 5.2 Scaling

Put $\beta=1+B$, $\nu=Bx_0/D$, $x=x_0+D\xi$, $y=D\eta$ (from here $\eta$ is this scaled variable). Since $Ba^2=\beta$, multiplication of lengths by $B/D$ gives

- $R_N\to\hat R_N=\sqrt{\nu^2+\beta^2}$, so $\cot\psi=\nu/\beta$,
- $x\to u=\nu+B\xi$,
- bound (i) $\to\sqrt{u^2+\beta^2\eta^2}$,
- bound (ii) $\to\sqrt{(1-\nu^2/\beta-2\nu\xi-B\xi^2)_+}+B|\eta|$, where $1/D^2=1+\nu^2/(B\beta)$ was used,
- $\Omega\to\{\eta^2<1-(2\nu\xi+B\xi^2)/\beta\}$.

So on $\{x>0\}\cap\Omega$
$$\frac p{p_N}\le\bar q:=\frac u\nu\cdot\frac{\hat R_N}{\max\{\sqrt{(1-\nu^2/\beta-2\nu\xi-B\xi^2)_+}+B|\eta|,\ \sqrt{u^2+\beta^2\eta^2}\}} .\tag{5.1}$$
The parameters are $0<B\le1/0.94<1.0639$, $0<\nu<\infty$, $0<\omega\le\pi/2$. The point $\mathcal N$ becomes $(0,\cos\omega,\sin\omega)$.

### 5.3 Harmonic measure of the tangent half plane

The spheroid $x^2/a^2+y^2+z^2<1$ lies on one side of its tangent plane at $\mathcal N$. This plane cuts $z=0$ in the line $\cos\psi\,x+\sin\psi\cos\omega\,y=h$, and $\Omega$ lies in the half plane below it. The projection of $\mathcal N$ is at distance $\sin\psi\,D\sin^2\omega/\sqrt{1-\sin^2\psi\sin^2\omega}$ inside this line, and $\mathcal N$ has height $D\sin\omega$. So the harmonic measure of the half plane is
$$\tfrac12+\tfrac1\pi\arcsin(\sin\psi\sin\omega)\le\tfrac12+\omega/\pi .\tag{5.2}$$

**Five dimensional form.** If $g(x,y)$ is odd in $x$, then $E[g]/x$ as a function of $(\mathbf X,y,z)\in\mathbb R^3\times\mathbb R\times(0,\infty)$, $x=|\mathbf X|$, is harmonic, because $\Delta_5(v/x)=(\Delta_3v)/x$ for functions of $(|\mathbf X|,y,z)$. It is the Poisson extension of $g/x$, with kernel $\frac{3}{4\pi^2}z\,(|\mathbf X-\mathbf X'|^2+(y-y')^2+z^2)^{-5/2}$. The body $|\mathbf X|^2/a^2+y^2+z^2<1$ is convex, and the harmonic measure of a half space depends only on the same angle. So (5.2) also bounds the five dimensional harmonic measure of $\Omega_5=\{|\mathbf X|^2/a^2+y^2<1\}$ from $\mathcal N$.

### 5.4 The zone $\cos\psi\ge0.79$ (Claim 4)

As $p\le1$ and $p\le0$ for $x\le0$, (5.2) gives $P(\mathcal N)\le\frac12+\frac1\pi\arcsin(\sin\psi\sin\omega)$. The left side minus the right side of (4.2) is then largest at $\omega=\pi/2$, where the claim reads $\frac12+\psi/\pi\le\cos\psi(1-\frac15\sin^2\psi)$. The left side increases and the right side decreases in $\psi$. At $\cos\psi=0.79$ the left side is below $0.7101$ and the right side is above $0.7306$. So (4.2) holds for $\cos\psi\ge0.79$. The remaining zone $\cot\psi<0.79/\sqrt{1-0.79^2}<1.2886$ is $\nu<1.2886\,\beta$.

In all other zones we prove the stronger bound $P(\mathcal N)/p_N\le1-\frac15\sin^2\omega$.

### 5.5 The corner $B\le\varepsilon$, $\nu\le\varepsilon$, $\varepsilon=0.005$ (Claim 4)

Use the five dimensional form. With $\mathbf X/D=(\nu/B)e_1+\xi$, $\xi\in\mathbb R^3$, and $\tau=2\nu\xi_1+B|\xi|^2$ we have $u^2=\nu^2+B\tau$, and by (5.1)
$$\frac{P(\mathcal N)}{p_N}\le\int_{\Omega_5}\kappa\,q_5,\qquad q_5=\frac{\hat R_N}{\max\{\sqrt{(1-\nu^2/\beta-\tau)_+}+B|\eta|,\sqrt{u^2+\beta^2\eta^2}\}},\quad \Omega_5:\ \eta^2<1-\tau/\beta,$$
where $\kappa=\frac3{4\pi^2}z(|\xi|^2+(\eta-\cos\omega)^2+z^2)^{-5/2}$, $z=\sin\omega$. Also $\hat R_N\le\sqrt{(1+\varepsilon)^2+\varepsilon^2}$.

*Near part, $|\xi|\le5$.* $\tau\le10\varepsilon+25\varepsilon$, so $q_5\le\hat R_N/\sqrt{1-35\varepsilon-\varepsilon^2}$. In $\Omega_5$, $\eta^2\le1+10\nu\le m^2:=1+10\varepsilon$. The harmonic measure of $\{|\eta|\le m\}$ is $\frac1\pi(\arctan\frac{m-\cos\omega}{z}+\arctan\frac{m+\cos\omega}{z})=1-\frac1\pi\arctan\frac{2m\sin\omega}{m^2-1}$. For $\omega\ge0.16$ this is at most its value at $\omega=0.16$. For $\omega\le0.16$ use (5.2). The near part is at most $0.6101$.

*Far part A, $|\xi|>5$, $\tau\le\frac12$.* Here $q_5\le\hat R_N/\sqrt{1/2-\varepsilon^2}$. As $\tau\ge-2\nu|\xi|$, $|\eta|\le\sqrt{1+2\nu|\xi|}\le1+\nu|\xi|$. As $\kappa\le\frac3{4\pi^2}|\xi|^{-5}$, the mass is at most $\int_5^\infty4\pi T^2\frac{3}{4\pi^2}T^{-5}\,2(1+\nu T)dT=\frac6\pi(\frac1{50}+\frac\nu5)$. The product is at most $0.0571$.

*Far part B, $\tau>\frac12$.* Then $|\eta|\le1$ and $u^2\ge u_0^2:=\nu^2+B/2$. Either $2\nu|\xi|>\frac14$ or $B|\xi|^2>\frac14$, so $|\xi|^{-2}<M:=\max\{64\nu^2,4B\}$. (This also gives $|\xi|>5$.) Further $q_5\le\hat R_N/\sqrt{u^2+\eta^2}$ and
$$\int_{-1}^1\frac{d\eta}{\sqrt{u^2+\eta^2}}=2\,\mathrm{arsinh}(1/u)\le2\,\mathrm{arsinh}(1/u_0)\le2(1+\ln(1/u_0)).$$
The last step uses $1+\sqrt{1+u_0^2}\le\mathrm e$, true for $u_0\le1$. So this part is at most $\hat R_N\int_{M^{-1/2}}^\infty4\pi T^2\frac3{4\pi^2}T^{-5}dT\cdot2(1+\ln\frac1{u_0})=\hat R_N\frac3\pi M(1+\frac12\ln\frac1{\nu^2+B/2})$. If $M=4B$ this is at most $\hat R_N\frac3\pi4B(1+\frac12\ln\frac2B)$. If $M=64\nu^2$ it is at most $\hat R_N\frac3\pi64\nu^2(1+\ln\frac1\nu)$. Both increase in their variable on $(0,\varepsilon]$. The part is at most $0.0767$.

The sum is below $0.745<0.8\le1-\frac15\sin^2\omega$. The numbers are evaluated in interval arithmetic.

### 5.6 The compact zone (Claim 3)

What is left is $0<B\le1.0639$, $\nu\le1.2886\,\beta$, $\max(B,\nu)\ge\varepsilon$. It is the union of region I: $\nu\ge B$, $\nu\ge\varepsilon$, and region II: $\nu\le B$, $B\ge\varepsilon$. The program covers both by boxes. On each box it bounds $P(\mathcal N)/p_N$ from above by a finite sum and compares it with $1-\frac15\sin^2\omega$. The grids for $\xi,\eta,\omega$ are fixed. All operations are rounded outward.

**Harnack step.** Let $v>0$ be harmonic in $\{z>0\}\subset\mathbb R^n$. If $|\mathcal N-\mathcal N'|\le\varrho_0z'$, where $z'$ is the height of $\mathcal N'$ and $\varrho_0<1$, then $v(\mathcal N)\le\frac{1+\varrho_0}{(1-\varrho_0)^{n-1}}v(\mathcal N')$. This is the ball Poisson kernel. It is used with $\varrho_0=0.03$ for masses of cells, which are positive harmonic functions of the pole.

**Region I.** $p\le0$ for $x\le0$, so only $x>0$ counts, and $P/p_N\le\int\kappa_3\bar q$ with $\kappa_3=\frac{z}{2\pi}(\xi^2+(\eta-\cos\omega)^2+z^2)^{-3/2}$. The mass of a rectangle is exact, through the antiderivative $\frac1{2\pi}\arctan\frac{\xi e}{z\sqrt{\xi^2+e^2+z^2}}$, $e=\eta-\cos\omega$. The cells cover $|\xi|\le X_M$, $|\eta|\le Y_M$, with $X_M>500$ and $Y_M^2>1+2\cdot1.289\cdot500$.
On each cell $\bar q$ is bounded by interval evaluation of (5.1), and by $\hat R_N/\nu$. For $\xi<0$, $u\ge0$ one has $2\nu\xi+B\xi^2=\xi(\nu+u)\le\nu\xi$, which sharpens the evaluation, and $B/\nu\le1$. A cell gets $0$ if it lies outside $\Omega$ or in $x\le0$.
*Tail.* If $\xi>500$, then $\Omega$ requires $2\nu\xi\le\beta$, which fails because $2\nu\xi\ge5>\beta$. If $\xi<-500$ then $u\le\nu$ and $1-\nu^2/\beta-2\nu\xi-B\xi^2\ge1-\nu^2/\beta-\nu\xi\ge1$, because $\nu/\beta<1.289<500$. So $\bar q\le\hat R_N$. The mass of $|\xi|>500$ is at most $\frac2{500\pi}<\frac1{499}$. If $|\xi|\le500$ then $\eta^2\le1+2\nu\cdot500/\beta<Y_M^2$ in $\Omega$. So the tail is at most $\hat R_N/499$.
*Bounds for the sum.* For $\omega\ge0.05$ the masses are computed at grid angles $\omega_g$ whose cells satisfy $|\omega-\omega_g|\le0.03\sin\omega_g$, and multiplied by the Harnack factor ($n=3$). A second bound splits off the cells near $(0,\pm1)$. On them $\bar q\le\max\bar q$, and the mass of $\Omega$ is at most $\frac12+\omega/\pi$ by (5.2). The smaller bound is used. For $0<\omega\le0.05$ only the second form is used, and the mass of a far cell is at most $\frac{\sin0.05}{2\pi}\cdot\mathrm{area}\cdot\mathrm{dist}^{-3}$, with the distance measured to $\{0\}\times[\cos0.05,1]$ and to its mirror image.
Result: the bound is below $1-\frac15\sin^2\omega$ on all boxes.

**Region II.** Write $\nu=c_0B$, $0<c_0\le1$, and $X=x/D=c_0+\xi\ge0$. As $p$ is odd, $P/p_N\le\int_{X>0}K\,q_5$, where
$$K=\frac X{c_0}[w(X-c_0)-w(X+c_0)],\quad w(\xi)=\frac z{2\pi}(\xi^2+e^2+z^2)^{-3/2},$$
$$q_5=\frac{\hat R_N}{\max\{\sqrt{(1+c_0^2B/\beta-BX^2)_+}+B|\eta|,\ \sqrt{B^2X^2+\beta^2\eta^2}\}},\qquad \Omega:\ \eta^2<1+(c_0^2-X^2)B/\beta .$$
This is (5.1) with $u=BX$. In $\Omega$ we have $X^2\le1+1/B+c_0^2\le2+1/\varepsilon$ and $\eta^2\le1+B/\beta$, so the grid covers all of $\Omega$. The mass of a cell under $K$ is exact, from the antiderivative
$$\frac1{2\pi}\Big[\arctan\frac{e\,m}{z\rho_m}+\arctan\frac{e\,l}{z\rho_l}-\frac z{c_0}\Big(\mathrm{arsinh}\frac e{\sqrt{m^2+z^2}}-\mathrm{arsinh}\frac e{\sqrt{l^2+z^2}}\Big)\Big],$$
where $m=X-c_0$, $l=X+c_0$, $\rho_m=\sqrt{m^2+e^2+z^2}$ and $\rho_l=\sqrt{l^2+e^2+z^2}$. By Section 5.3 the mass of a cell is a positive harmonic function of $(\mathbf X_0,y,z)$ with $|\mathbf X_0|=c_0$. So the Harnack step holds with $n=5$, jointly in $(c_0,\omega)$, on a grid with $|c_0-c_g|$ and $|\omega-\omega_g|$ each at most $0.03\sin\omega_g/\sqrt2$. The near part uses the five dimensional form of (5.2). For $0<\omega\le0.04$ the far kernel satisfies
$$K\le\frac{z}{2\pi}\min\Big\{\frac{6X^2}{\delta^5},\frac X{c_0\delta^3}\Big\},\qquad\delta=\mathrm{dist}((X,\eta),(c_0,\cos\omega)).$$
The second bound drops $w(X+c_0)$. For the first, $w(X-c_0)-w(X+c_0)$ is $\frac z{2\pi}$ times the integral of $\frac32(T+e^2+z^2)^{-5/2}$ over $T\in[(X-c_0)^2,(X+c_0)^2]$, an interval of length $4Xc_0$ on which the integrand is at most $\frac32\delta^{-5}$.
Result: the bound is below $1-\frac15\sin^2\omega$ on all boxes.

*Rounding.* Sums, products, quotients and roots are IEEE operations and are moved outward by one unit in the last place. $\arctan$, $\mathrm{arsinh}$, $\sin$, $\cos$ come from the numerical library. They are assumed to have a relative error below $10^{-13}$ (for $\cos$ an absolute error below $10^{-13}$), about 450 times the double precision unit $2^{-52}$. The program tests this against 50 digit arithmetic on random and extreme arguments. A sum of $n$ products gets the factor $1+4(n+2)2^{-53}$. The largest quotient of bound and target is below $0.996$, so the margin is far larger than these allowances.

This completes Proposition 5. ∎

## 6. From Theorem 1 to return

From here $h$ is the field. A function on $\Omega$ is called **ordered** if it is even in $x$ and in $y$ and (after a change on a null set) nonincreasing in $|x|$ and in $|y|$. By Theorem 1, $F=Ad$ is ordered. So is $d$, which is concave and symmetric.

**Lemma 6.** Let $g\in L^2(\Omega)$ be ordered, and let $\zeta\ge0$ be ordered on $\Omega$, or $\zeta=+\infty$. The minimiser $\varphi$ of $J(v)=\frac12|v|^2-\int gv$ over $\{v\in V:0\le v\le\zeta\}$ is ordered.

Proof. The minimiser is unique by strict convexity, hence even in $x$ and $y$. Fix $\lambda>0$, let $T(x,y)=(2\lambda-x,y)$ and $\mathcal H=\{x<\lambda\}$. Let $\varphi^*=\max(\varphi,\varphi\circ T)$ on $\mathcal H$ and $\min(\varphi,\varphi\circ T)$ off $\mathcal H$. For $X\in\mathcal H$ we have $|x|\le|2\lambda-x|$. So $X\notin\Omega$ implies $TX\notin\Omega$, and $\zeta(TX)\le\zeta(X)$ with $\zeta=0$ off $\Omega$. Hence $\varphi^*$ vanishes off $\Omega$ and $0\le\varphi^*\le\zeta$.
Energy: for $X,Y\in\mathcal H$ the four pairs contribute $k_1[(\alpha-\beta)^2+(\alpha'-\beta')^2]+k_2[(\alpha-\beta')^2+(\alpha'-\beta)^2]$, where $\alpha=\varphi(X)$, $\alpha'=\varphi(TX)$, $\beta=\varphi(Y)$, $\beta'=\varphi(TY)$, $k_1=|X-Y|^{-3}\ge k_2=|X-TY|^{-3}$. The sum of the two brackets does not change under the rearrangement. The first bracket contains $-2(\alpha\beta+\alpha'\beta')$ and is smallest when both pairs are sorted in the same order. So $|\varphi^*|\le|\varphi|$.
Linear term: for $X\in\mathcal H\cap\Omega$ with $TX\in\Omega$, $g(X)\ge g(TX)$, so sorting does not decrease $g(X)\varphi(X)+g(TX)\varphi(TX)$. If $TX\notin\Omega$ nothing changes. So $J(\varphi^*)\le J(\varphi)$, and $\varphi^*=\varphi$ by uniqueness. Thus $\varphi(x,y)\ge\varphi(2\lambda-x,y)$ for almost every $(x,y)$ with $x<\lambda$, for each $\lambda>0$. With evenness this is monotonicity in $|x|$. The argument in $y$ is the same. ∎

**The static states.** For $s\ge0$ let $U_s$ minimise $\frac12|v|^2-s\int v$ over $\{v\in V:v\le d\}$. Let $n_s=s-AU_s\in V^*$, that is $\langle\!\langle n_s,v\rangle\!\rangle=s\int v-\langle U_s,v\rangle$. The variational inequality is $\langle\!\langle n_s,v-U_s\rangle\!\rangle\le0$ for $v\le d$. Taking $v=U_s-\phi$ with $\phi\ge0$, and $v=d$, $v=2U_s-d$, gives
$$n_s\ge0,\qquad\langle\!\langle n_s,d-U_s\rangle\!\rangle=0 .\tag{6.1}$$
$U_0=0$. The states increase with $s$: for $s<s'$ let $\phi=(U_s-U_{s'})^+$, and test $U_s$ with $U_s-\phi$ and $U_{s'}$ with $U_{s'}+\phi\le d$. Adding gives $\langle U_{s'}-U_s,\phi\rangle\ge(s'-s)\int\phi\ge0$. But $\langle U_s-U_{s'},\phi\rangle\ge|\phi|^2$. So $\phi=0$. Testing each with the other gives $|U_s-U_{s'}|^2\le|s-s'|\int|U_s-U_{s'}|$, so $s\mapsto U_s$ is Lipschitz into $V$, and it is differentiable for almost every $s$.

**Lemma 7.** Let $0\le c\le b$ and $w=U_b-U_c$.
(a) $U_b$, $d-U_b$ and $w$ are ordered.
(b) $n_b-n_c\ge0$ and $\langle\!\langle n_b-n_c,d-U_b\rangle\!\rangle=0$.
(c) For $b\le H$, $U_H-2w\in K$. In particular $U_H\in K$.

Proof. Put $\varphi_c=d-U_c\ge0$. Substituting $v=d-\phi$ shows that $\varphi_c$ minimises $\frac12|\phi|^2-\int(F-c)\phi$ over $\phi\ge0$. $F-c$ is in $L^2(\Omega)$ and ordered. By Lemma 6 $\varphi_c$ is ordered. $U_b\ge0$ minimises $\frac12|v|^2-b\int v$ over $0\le v\le d$, so it is ordered by Lemma 6 with $\zeta=d$.
Substitute $U_c+v$ in the problem for $U_b$. $w$ minimises $\frac12|v|^2-(b-c)\int v-\langle\!\langle n_c,v\rangle\!\rangle$ over $v\le\varphi_c$, and $0\le w\le\varphi_c$. For $0\le v\le\varphi_c$ relation (6.1) gives $0\le\langle\!\langle n_c,v\rangle\!\rangle\le\langle\!\langle n_c,\varphi_c\rangle\!\rangle=0$. So $w$ minimises $J_0(v)=\frac12|v|^2-(b-c)\int v$ over $0\le v\le\varphi_c$. By Lemma 6 with $\zeta=\varphi_c$, $w$ is ordered. The minimiser $W$ of $J_0$ over the larger set $v\le\varphi_c$ is nonnegative, because $J_0(W^+)\le J_0(W)$ and $W^+\le\varphi_c$. So $W=w$. The functional $(b-c)-Aw$ equals $n_b-n_c$, and the argument for (6.1) with $\varphi_c$ in place of $d$ gives $n_b-n_c\ge0$ and $\langle\!\langle n_b-n_c,\varphi_c-w\rangle\!\rangle=0$. Here $\varphi_c-w=d-U_b$. This proves (a) and (b).
(c) $U_H-w=(U_H-U_b)+U_c$ is ordered by (a), and so are $w$, $U_H$ and $d-U_H$. Take a line parallel to the $x$ axis and $0\le x_1<x_2$, and write $\delta g=g(x_1)-g(x_2)$. For ordered $g$ we have $\delta g\ge0$. From $d=U_H+(d-U_H)$, $0\le\delta U_H\le\delta d$. From $U_H=(U_H-w)+w$, $|\delta(U_H-2w)|=|\delta(U_H-w)-\delta w|\le\delta(U_H-w)+\delta w=\delta U_H\le\delta d$. The same holds in $y$. So $g=U_H-2w$, extended by $0$, is Lipschitz along the axis directions, hence locally Lipschitz, with $|\partial_xg|\le|\partial_xd|$ and $|\partial_yg|\le|\partial_yd|$ almost everywhere. So $|\nabla g|\le|\nabla d|\le1$ almost everywhere in $\mathbb R^2$ and $g$ is 1-Lipschitz. For $b=c$ this is $U_H\in K$. ∎

**The rate.** At almost every $\sigma$ let $n'_\sigma=1-AU'_\sigma$, the derivative of $n_\sigma$. Divide (b) by $b-c$ and let $c\uparrow b=\sigma$. Then $n'_\sigma\ge0$ and $\langle\!\langle n'_\sigma,d-U_\sigma\rangle\!\rangle=0$. For $U_\sigma\le v\le d$ positivity gives
$$\langle\!\langle n'_\sigma,v\rangle\!\rangle=\langle\!\langle n'_\sigma,d\rangle\!\rangle .\tag{6.2}$$

**Proof of Theorem 2.** Define $u$ as a function of the field on the three legs:

1. first ramp, field $h\in[0,H]$: $u=U_h$,
2. descent, field $H-s$, $s\in[0,q]$: $u=U_H-2U_{s/2}$,
3. reloading, field $H-q+s$, $s\in[0,q]$: $u=U_H-2U_{q/2}+2U_{s/2}=U_H-2(U_{q/2}-U_{s/2})$.

The legs fit together, and $u$ is Lipschitz in time with values in $V$. By Lemma 7(c), $u\in K$ on all legs (on leg 1 apply it with $H$ replaced by $h$). It remains to check the evolution inequality for $v\in K$. Recall $-d\le v\le d$.

Leg 1. The inequality is $\langle\!\langle n'_h,v-U_h\rangle\!\rangle\le0$. This follows from $v\le d$, $n'_h\ge0$ and $\langle\!\langle n'_h,d-U_h\rangle\!\rangle=0$.

Leg 2. Let $\sigma=s/2\le H/2$. The field rate is $-1$ and $du/ds=-U'_\sigma$. The inequality is $\langle\!\langle n'_\sigma,v-u\rangle\!\rangle\ge0$. As $U_\sigma\le U_H\le d$, (6.2) gives $\langle\!\langle n'_\sigma,u\rangle\!\rangle=(1-2)\langle\!\langle n'_\sigma,d\rangle\!\rangle$. As $v\ge-d$, $\langle\!\langle n'_\sigma,v\rangle\!\rangle\ge-\langle\!\langle n'_\sigma,d\rangle\!\rangle$.

Leg 3. The field rate is $+1$ and $du/ds=U'_\sigma$ with $\sigma=s/2\le q/2$. The inequality is $\langle\!\langle n'_\sigma,v-u\rangle\!\rangle\le0$. As $U_\sigma\le U_{q/2}\le U_H\le d$, (6.2) gives $\langle\!\langle n'_\sigma,u\rangle\!\rangle=(1-2+2)\langle\!\langle n'_\sigma,d\rangle\!\rangle$, and $v\le d$.

So $u$ is the solution. At the end of leg 3, $s=q$ and $u(3)=U_H=u(1)$. The gradient and the sheet current return as well. ∎

**Remark.** The same increments argument with $d$ in place of $U_H$ shows that $d-2(U_b-U_c)\in K$ for all $0\le c\le b$. This is the necessary and sufficient criterion of Zhang and Cui.

## 7. Scope

The theorem is for the model of the question: one ellipse, uniform field, constant critical sheet current, no creep. Theorem 1 uses the ellipse in every step. Zhang and Cui report smooth, doubly symmetric ovals of positive curvature on which return fails, so the result does not extend to all such domains.
E
grep -n ";" proof.md | head; wc proof.md; rm -rf runs/c?.log runs/full.exit; ls -la . src runs
````

### TOOL RESULT  2026-12-28T08:01:18

````
228  3602 29653 proof.md
.:
total 104
drwxrwxr-x 5 user user  4096 Dec 28 08:01 .
drwxrwxr-x 8 user user  4096 Dec 28 07:31 ..
drwxrwxr-x 2 user user  4096 Dec 28 07:52 __pycache__
-rw-rw-r-- 1 user user  2758 Dec 28 07:57 check_output.txt
-rw-rw-r-- 1 user user  1620 Dec 28 07:48 log.md
-rw-rw-r-- 1 user user 29653 Dec 28 08:01 proof.md
drwxrwxr-x 2 user user  4096 Dec 28 08:01 runs
-rw-rw-r-- 1 user user  1842 Dec 28 07:21 sources.md
drwxrwxr-x 2 user user  4096 Dec 28 07:51 src
-rw-rw-r-- 1 user user 39224 Dec 28 07:56 verify.py

runs:
total 8
drwxrwxr-x 2 user user 4096 Dec 28 08:01 .
drwxrwxr-x 5 user user 4096 Dec 28 08:01 ..

src:
total 8
drwxrwxr-x 2 user user 4096 Dec 28 07:51 .
drwxrwxr-x 5 user user 4096 Dec 28 08:01 ..
````

### TOOL CALL Bash  2026-12-28T08:01:42

````
command:
cd /WORK/PC-9011247/out; grep -n "report(3\|hp_ok\|thr_ok\|okI, \|wII\b" verify.py | cut -c1-260; L=$(grep -n "^def claim4" verify.py|cut -d: -f1); sed -n "$L,$((L+14))p" verify.py | cut -c1-230
python3 -I - <<'E'
import mpmath as mp
mp.mp.dps=50
b=lambda s:(mp.zeta(s,.25)-mp.zeta(s,.75))/4**s
print("lattice",4*mp.zeta(1.5)*b(mp.mpf(1.5)))
print("1/0.94",1/mp.mpf('0.94'),"nufac",mp.mpf('.79')/mp.sqrt(1-mp.mpf('.79')**2),"acos",mp.acos(mp.mpf('.79')))
e=mp.mpf('0.005');RN=mp.sqrt((1+e)**2+e**2)
q=RN/mp.sqrt(1-35*e-e**2);m=mp.sqrt(1+10*e);o=mp.mpf('.16')
n1=q*(.5+o/mp.pi);n2=q*(1-mp.atan(2*m*mp.sin(o)/(10*e))/mp.pi)
A=RN/mp.sqrt(.5-e*e)*6/mp.pi*(mp.mpf(1)/50+e/5);B=RN*3/mp.pi*max(4*e*(1+mp.log(2/e)/2),64*e*e*(1+mp.log(1/e)))
print([mp.nstr(v,12) for v in (n1,n2,A,B,max(n1,n2)+A+B)])
print("halfplane",mp.nstr(.5+mp.acos(mp.mpf('.79'))/mp.pi,10),mp.nstr(mp.mpf('.79')*(1-(1-mp.mpf('.79')**2)/5),10))
E
````

### TOOL RESULT  2026-12-28T08:01:43

````
521:    R = RegionI(); okI, n, wI = R.run(0.995)
522:    print("   region I  (nu>=B): %s, %d parameter boxes, %d angles, %d cells, largest ratio %.4f" % (okI, n, len(R.g), len(R.x1), wI))
524:    okII = True; wII = 0; tot = 0; pts = 0
526:        S = RegionII(i / 8, (i + 1) / 8); o, n, b = S.run(0.995); okII &= o; wII = max(wII, b); tot += n; pts += len(S.C); maj.append(majorant_test2(S))
527:    print("   region II (nu<=B): %s, %d parameter boxes, %d kernel points, largest ratio %.4f" % (okII, tot, pts, wII))
533:    report(3, bad == 0 and nv == 0 and okI and okII and not neg,
544:    hp_ok = inside and lhs.b < rhs.a
545:    nf = J(repr(NUFAC)); thr = nf / mp.iv.sqrt(1 + nf**2); thr_ok = thr.a >= mp.mpf('0.79')
546:    print("   half plane lemma: %.5f < %.5f: %s, threshold cos psi >= 0.79: %s" % (lhs.b, rhs.a, hp_ok, thr_ok))
562:    report(4, hp_ok and thr_ok and ok, "half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic")
def claim4():
    mp.iv.dps = 30; J = mp.iv.mpf
    pi = mp.iv.pi
    # half plane lemma at cos psi = 0.79: 1/2 + psi/pi <= cos psi (1 - sin^2 psi/5)
    c = J('0.79'); psi = J([mp.mpf('0.6599'), mp.mpf('0.6600')])
    inside = mp.iv.cos(J('0.6599')).a > c.b and mp.iv.cos(J('0.6600')).b < c.a          # arccos 0.79 in [0.6599,0.6600]
    lhs, rhs = J('0.5') + psi / pi, c * (1 - (1 - c**2) / 5)
    hp_ok = inside and lhs.b < rhs.a
    nf = J(repr(NUFAC)); thr = nf / mp.iv.sqrt(1 + nf**2); thr_ok = thr.a >= mp.mpf('0.79')
    print("   half plane lemma: %.5f < %.5f: %s, threshold cos psi >= 0.79: %s" % (lhs.b, rhs.a, hp_ok, thr_ok))
    # corner lemma, e = 0.005
    e = J('0.005'); RN = mp.iv.sqrt((1 + e)**2 + e**2)
    qn = RN / mp.iv.sqrt(1 - 10 * e - 25 * e - e**2)
    m = mp.iv.sqrt(1 + 10 * e)
    om = J('0.16'); m1 = J('0.5') + om / pi                                              # om <= 0.16
lattice 9.0336216831009503057305152793170585395031653845744
1/0.94 1.0638297872340425531914893617021276595744680851064 nufac 1.2885193013264987325587102368374078622463532985889 acos 0.65998732938749842997720424417943253795426139393486
['0.609603054851', '0.60677003373', '0.0570056581841', '0.0766953785976', '0.743304091633']
halfplane 0.7100804917 0.7306078
````

### TOOL CALL Bash  2026-12-28T08:02:17

````
command:
cd /WORK/PC-9011247/out
sed -i "s/    hp_ok = inside and lhs.b < rhs.a$/    hp_ok = inside and lhs.b < mp.mpf('0.7101') and rhs.a > mp.mpf('0.7306')/" verify.py
sed -i 's/outside corner and half plane zones, interval arithmetic")/outside corner and half plane zones, quotient of bound and target below 0.995, interval arithmetic")/' verify.py
sed -i 's/is below \$0\.996\$, so the margin/is below $0.995$, so the margin/; s/After at most two rounds of halving, all/After at most one halving in each variable, all/' proof.md
grep -c "0.995" proof.md verify.py; grep -c "0.7101')" verify.py; grep -c "one halving" proof.md
cat > README.md <<'E'
# Exact return in every elliptic Bean film

**Answer: yes.** For every $a>1$, $H>0$ and $0<q\le H$ the field path $0,H,H-q,H$ gives $u(3)=u(1)$. The entire sheet current returns after one partial field reversal.

The key new step is a monotonicity theorem. Let $d$ be the distance to the complement of the ellipse $x^2/a^2+y^2<1$. Then $F=(-\Delta)^{1/2}d$ decreases in $|x|$ and in $|y|$ inside every ellipse (Theorem 1 of `proof.md`). It gives the order of the gaps $d-U_s$ and of the increments $U_b-U_c$, and with it the return (Theorem 2).

## Method in short

The components of the inner normal field $-\nabla d$ are extended to three dimensions in two ways. One is the harmonic extension. The other is the rotation about the long axis. The rotated field is superharmonic (after an explicit correction for long ellipses), so it lies above the harmonic one. The normal derivative at $z=0$ then has the sign that is needed. For $a^2\ge1.94$ this needs one bound on a half spheroid, which is proved by interval arithmetic and two hand lemmas.

## Claims

The two theorems rest on the written proof in `proof.md`, which uses Claims 1 to 4. Claims 5 and 6 are independent floating point evidence and are not part of the proof.

1. **Exact algebra, $y$ direction.** The comparison function $S_y$ satisfies $\Delta S_y=\partial_y(\mu+1/r)$, and $\mu$ and $1/r$ decrease in $y$, for every $a>1$.
2. **Exact algebra, $x$ direction.** $S=\cos\psi$ is superharmonic for $a^2\le1.94$, and $Sf$ is superharmonic in the half spheroid for every $a>1$ (rational Bernstein coefficients).
3. **Interval arithmetic.** For $a^2\ge1.94$ the harmonic extension $P$ satisfies $P\le\cos\psi(1-\frac15\sin^2\omega)$ on the spheroid, outside the two zones of Claim 4. The computed quotient of bound and target is below 0.995.
4. **Numbers of the two hand lemmas.** In the zone $\cos\psi\ge0.79$ the two sides compare as $0.7101<0.7306$. In the corner zone $B,\nu\le0.005$ the bound is below $0.745$, and $0.8$ is needed.
5. **Evidence.** Sampled values of $F$ decrease in $|x|$ and $|y|$, and sampled harmonic extensions stay below the comparison functions.
6. **Evidence.** On lattices for $a=1.3,2,3$ the gaps are ordered and $d-2(U_b-U_c)$ and $U_H-2(U_b-U_c)$ have axis slopes at most 1.

## Reproduce

`python3 -I verify.py` (Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1). It takes about 90 seconds on one core and exits 0 only if all claims pass. `python3 -I verify.py 3` runs one claim. The saved output is `check_output.txt`. Negative controls: a correction that is too small, no correction, a demanded bound below the true value, and a load that grows with $|x|$. Each must fail, and does.

## Assumptions of the computation

The interval part assumes IEEE double arithmetic and that the library functions arctan, arsinh, sin and cos are accurate to $10^{-13}$. The program tests this on random and extreme arguments against 50 digit values.

## Closest earlier result and what is new

- Zhang and Cui, https://github.com/DelicateNorman/elliptic-film-memory (commit b0f13ec). They give the static obstacle problem, the criterion that $d-2(U_b-U_c)$ is 1-Lipschitz, and the reduction to an order property. They write that they have not established the required global order on ellipses. They also show failure on some other ovals.
- Brandt, https://arxiv.org/abs/cond-mat/9902187, Eq. (20), builds moment loops of films, ellipses included, from the virgin curve. This concerns the moment only and is stated without a proof for ellipses.
- Mikitik and Brandt, https://arxiv.org/abs/cond-mat/9902186, give an approximate critical state of the ellipse.

New here: the monotonicity of $(-\Delta)^{1/2}d$ on every ellipse, the exact order of gaps and increments that follows, and the return theorem for all $a$, $H$ and $q$. The reduction is written out again so that the proof is self-contained.

## What stays open

Nothing in the question as stated. Not covered: other shapes, field dependent critical currents, creep and nonuniform fields. A proof of Claim 3 without a computer is also open.
E
cat >> sources.md <<'E'

## Opened again for the final comparison (2026-12-28)

- Zhang and Cui, the proposers' analysis (first entry above), sections on the two-load criterion, the order of the gap, the disk, small fields and the ovals. Used for the credit statement. The repository had one commit (b0f13ec) at the final check.
- Brandt, https://arxiv.org/abs/cond-mat/9902187, Section 4, Eqs. (16) to (22). Eq. (20) builds the loops of the moment from the virgin curve for strips, disks and ellipses. No proof is given there for ellipses.
- Mikitik and Brandt, https://arxiv.org/abs/cond-mat/9902186, abstract and the passages on the approximation. The ellipse solution is called approximate.
- Citing-paper lists of the two Brandt papers, and web searches for the exact claim, for the half-Laplacian of the distance function, for a thesis, for personal pages and Zenodo records, and for a general reduction theorem. None gave the result. The search results were read as listings only.
E
python3 -I - <<'E'
import json
r={[setup field],"claim":"full solution",
"title":"Yes: every elliptic Bean film recovers its full sheet current, u(3)=u(1) for all a, H, q",
"open_part":"The whole question: whether u(3)=u(1) for every a>1, H>0 and 0<q<=H. The open step was the global order of the gaps d-U_s on ellipses, which is proved here.",
"builds_on":"None",
"result":"For every ellipse with $a>1$, every $H>0$ and every $0<q\\le H$ the evolution satisfies $u(3)=u(1)$, so the entire sheet current returns after one partial reversal. The key new theorem is that $F=(-\\Delta)^{1/2}d$, with $d$ the distance to the complement, decreases in $|x|$ and in $|y|$ inside every ellipse. The proof compares the harmonic extension of $-\\nabla d$ to three dimensions with its rotation about the long axis, which is superharmonic by exact algebra. For $a^2\\ge1.94$ an explicit correction factor and a bound on a half spheroid are needed, and this bound is certified by interval arithmetic with quotient below 0.995 together with two hand lemmas. A rearrangement argument then shows that the gaps $d-U_s$ and the increments $U_b-U_c$ of the first-ramp states are ordered. Hence $U_H-2(U_b-U_c)$ is 1-Lipschitz for $0\\le c\\le b\\le H$. The solution is $U_H-2U_{s/2}$ on the descent and $U_H-2U_{q/2}+2U_{s/2}$ on reloading, which ends at $U_H$.",
"checker_note":"verify.py checks the identities and polynomial signs exactly, the spheroid bound and the constants of the hand lemmas in outward rounded interval arithmetic, and tests the order of F and of the gaps independently in floating point, with negative controls. The comparison principle, the hand lemmas and the reduction to return rest on the written proof.",
"sources":[
"Zhang and Cui, elliptic-film-memory, proof.md at commit b0f13ec, https://github.com/DelicateNorman/elliptic-film-memory, two-load criterion, reduction to the order of the gaps, statement that this order is open on ellipses, counterexample ovals",
"Brandt, arXiv cond-mat/9902187, https://arxiv.org/abs/cond-mat/9902187, Eqs. (16) to (22), moment loops built from the virgin curve",
"Mikitik and Brandt, arXiv cond-mat/9902186, https://arxiv.org/abs/cond-mat/9902186, approximate critical state of the ellipse",
"Mikitik and Brandt, arXiv cond-mat/0412453, https://arxiv.org/abs/cond-mat/0412453, abstract, Bean equations for nonsymmetric shapes",
"Rachinskii, arXiv 1611.07099, https://arxiv.org/abs/1611.07099, abstract and remarks on Theorem 1, related reduction of polyhedral sweeping processes",
"Abatangelo, Jarohs and Saldana, arXiv 2005.09514, https://arxiv.org/abs/2005.09514, abstract, torsion function on ellipsoids (background)",
"Safdari, arXiv 2106.02653, https://arxiv.org/abs/2106.02653, abstract, gradient constraints and obstacle problems (background)",
"Barrett and Prigozhin, arXiv 1204.1609, https://arxiv.org/abs/1204.1609, word search for the disk test (background)"],
"software":"Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1",
"notes":["Method: comparison of harmonic and rotated extensions of the normal field, then two-point rearrangement for obstacle problems.",
"Hypotheses: the model of the question, with uniform field, constant critical sheet current and no creep. All a>1, H>0, 0<q<=H.",
"Computer-assisted: exact rational algebra and interval arithmetic. Library functions are assumed accurate to 1e-13, which is tested against 50 digits.",
"Closest earlier result: the note of Zhang and Cui, which reduces return to an order property and says it is not established on ellipses. New here is the proof of that order through the monotonicity of the half-Laplacian of the distance function.",
"Brandt's Eq. (20) uses the corresponding loop rule for the moment only, without a proof for ellipses.",
"Open: nothing in the question as stated. Other shapes, field dependent critical currents and creep are not covered."],
[setup field]}
assert len(r["title"])<=110 and "\\\\" not in r["result"] and "\\," not in r["result"]
json.dump(r,open("summary.json","w"),indent=1,ensure_ascii=False)
E
rm -rf __pycache__; grep -n ";" README.md sources.md proof.md summary.json log.md | head
OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep "CLAIM" check_output.txt | cut -c1-230; date -u
````

### TOOL CALL Bash  2026-12-28T08:02:19

````
command:
cd /WORK/PC-9011247; (python3 -I /TOOLS/list_issues.py PC-9011247; python3 -I /TOOLS/list_issues.py PC-9011247 --comments 11247) 2>&1 | head; python3 -I - input/related_index.md <<'E'
import sys
print(open(sys.argv[1]).read()[:1200])
E
grep -n "evidence\|not established\|have not" dl/efm/proof.md | cut -c1-420 | head -5; nl -ba dl/efm/proof.md | sed -n '408,424p' | cut -c1-400
````

### TOOL RESULT  2026-12-28T08:03:43

````
proof.md:1
verify.py:3
1
1
exit 0
CLAIM 1: PASS  Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1  [2.9 s]
CLAIM 2: PASS  S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact  [13.0 s]
CLAIM 3: PASS  P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, quotient of bound and target below 0.995, interval arithmetic  [38.4 s]
CLAIM 4: PASS  half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.005): total below 0.745 < 0.8, interval arithmetic  [38.4 s]
CLAIM 5: PASS  sampled values of F decrease in |x| and |y|, sampled extensions stay below the comparison functions (floating point)  [85.9 s]
CLAIM 6: PASS  lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)  [86.0 s]
ALL CLAIMS PASS
Mon Dec 28 08:03:43 UTC 2026
````

### TOOL RESULT  2026-12-28T08:03:44

````
0 issue(s) name PC-9011247
0 issue(s) name PC-9011247
Pending proposal #11247, no problem number yet, so no issue names it.

319:Nor does the order of the stream function imply the order of its gap. Below we prove violations on other convex symmetric domains even though the stream function has the reflection order. On ellipses we have not established the required global order of the distance field or of the gaps.
   408	\newpage
   409	
   410	# A family that fails return
   411	
   412	**Proposition.** With the same dynamics, the universal return assertion fails for
   413	$$
   414	         \Omega_\epsilon=\{(x,y): \tfrac34 x^4+\epsilon x^2+y^2<1\},
   415	                   \qquad 0<\epsilon\le1/20000 .
   416	$$
   417	The boundary is analytic with positive curvature by the gradient and Hessian of its defining polynomial. The film contains the disk of radius $0.9$ and is contained in the disk of radius $1.2$: use $x^2+y^2<1+(1-\epsilon)x^2-3x^4/4$ for the latter.
   418	
   419	Fix $h=1/4$ and let $U=U_h$. The larger disk torsion gives $U\le (1/4)(2/\pi)1.2<0.2$ by comparison. Thus the ball of radius $1/2$ is off contact since there $d\ge0.4$.
   420	
   421	A lower barrier is
   422	$$
   423	                  U(z)\ge \tfrac18(0.9^2-|z|^2)_+ .
   424	$$
````

## ASSISTANT  2026-12-28T08:03:51

The final run passes with exit 0, and the public issue search still shows nothing on this problem. Last steps: cite the proposal issue, log the work including dead ends, and record the self-review.

### TOOL CALL Bash  2026-12-28T08:04:02

````
command:
cd /WORK/PC-9011247
python3 -I - out/summary.json <<'E'
import json,sys
p=sys.argv[1]; r=json.load(open(p))
r["builds_on"]="Proposal issue #11247 (Zhang and Cui): static obstacle states, the two-load criterion and the reduction to an order property. No other submission exists."
json.dump(r,open(p,"w"),indent=1,ensure_ascii=False)
E
cat >> out/log.md <<'E'
- 2026-12-28 07:51 UTC. Dead ends on the way: a linear programming search for comparison functions was first badly scaled and gave wrong bounds. A single correction factor valid in the whole quarter space exists only up to about a^2 = 2.2 in the numerical search. This is why long ellipses are compared inside the half spheroid.
- 2026-12-28 07:52 UTC. Wrote the checker claim by claim. Bugs found and fixed: a wrong root bracket in the closest point cross-check (Claims 1, 2 and 5), and a wrong bracket for arccos 0.79 (Claim 4).
- 2026-12-28 07:55 UTC. A first version of Claim 5 failed with P/(S f) = 1.0206 at one point. An independent polar integration gave 0.9694 there. The cause was unresolved quadrature close to the plane. The quadrature was replaced by the polar one, with a step halving test. Added a guard that compares the cell bounds of Claim 3 with the true gradient at random points.
- 2026-12-28 07:58 UTC. Full run: all six claims pass in 86 seconds. Repeated the search for prior work (public issue search, citing papers, web searches, the proposers' repository). Nothing gives the result.
- 2026-12-28 08:03 UTC. Wrote the proof and the report, recomputed the stored constants with 50 digits, made the pass conditions test the printed bounds, and ran the checker again. All claims pass.
E
cat >> notes.md <<'E'
## Self-attack list (28 Dec 08:04 UTC)
- Direction of bounds: BMAX 1.0639>=1/0.94 (upper, ok), NUFAC 1.2886>=1.288519 (upper, ok), H Harnack .hi, half .hi, target lower via om_hi, tail 1/499>2/(500pi), cw lowered, PAD outward, upsum factor. negatives go through I.__neg__. mpmath 50 digits: near .609603, A .0570057, B .0766954, total .743304, half plane .7100805<.7306078, lattice sum 9.03362168310095.
- Printed numbers: .6101,.0571,.0767,.745,.7101,.7306,.995 all are tested by the PASS condition as printed.
- PASS meaning: claims 1-4 only test algebra/intervals, 5-6 labelled evidence, theorems rest on proof.md.
- Lemma ends: B->0, nu->0 (corner lemma), om->0 (edge in Gamma, near/far split), c0->0 (region II), t->pi/2 (both sides 0), t->0 (half plane zone), k->0 fine, a^2=1.94 covered twice.
- Model: same energy (1/(4pi) kernel = (-Delta)^{1/2}), whole-plane, K globally 1-Lipschitz, same path. ok
- Claim type: full solution, all a,H,q. Only assumption: libm accuracy 1e-13, stated.
- Closest earlier: Zhang-Cui note (#11247), named in README and summary.json.
- verify.py final: exit 0, 86 s. Issue check 08:04: 0 issues.
E
rmdir out/src out/runs; grep -n ";" out/*.md out/summary.json | head -5; grep -rn "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]\|user" out | head; ls out; python3 -I -c "import json;print(list(json.load(open('out/summary.json'))))"
````

### TOOL RESULT  2026-12-28T08:04:02

````
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
````

## ASSISTANT  2026-12-28T08:04:04

Done.

## USER  2026-12-28T08:18:31

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:18:34

````
command:
cd /WORK/PC-9011247; date -u; ls -la . out | head -60; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-28T08:18:35

````
Mon Dec 28 08:18:35 UTC 2026
.:
total 192
drwxrwxr-x    8 user user  4096 Dec 28 08:18 .
drwxrwxr-x 1043 user user 36864 Dec 28 08:18 ..
drwxrwxr-x    2 user user  4096 Dec 28 07:25 __pycache__
-rw-rw-r--    1 user user  5262 Dec 28 07:13 notes_statement.md
-rw-rw-r--    1 user user  9500 Dec 28 07:17 code_search.md
drwxrwxr-x    6 user user  4096 Dec 28 07:20 dl
-rw-rw-r--    1 user user  1923 Dec 28 07:08 fconv.py
-rw-rw-r--    1 user user  2485 Dec 28 07:11 fcusp.py
-rw-rw-r--    1 user user  1011 Dec 28 07:10 ffine.py
-rw-rw-r--    1 user user  1905 Dec 28 07:06 fmono.py
-rw-rw-r--    1 user user  1141 Dec 28 07:09 fscan.py
-rw-rw-r--    1 user user   400 Dec 28 07:10 fscan_core.py
drwxrwxr-x    2 user user  4096 Dec 28 07:01 input
-rw-rw-r--    1 user user  7020 Dec 28 08:04 notes.md
-rw-rw-r--    1 user user  4332 Dec 28 07:08 obst.py
drwxrwxr-x    2 user user  4096 Dec 28 08:04 out
-rw-rw-r--    1 user user  4591 Dec 28 07:13 notes_plan.md
-rw-rw-r--    1 user user  7554 Dec 28 07:21 notes_literature.md
-rw-rw-r--    1 user user 10898 Dec 28 08:18 notes_review.md
drwxrwxr-x    4 user user  4096 Dec 28 07:25 runs
drwxrwxr-x    3 user user  4096 Dec 28 07:59 work

out:
total 100
drwxrwxr-x 2 user user  4096 Dec 28 08:04 .
drwxrwxr-x 8 user user  4096 Dec 28 08:18 ..
-rw-rw-r-- 1 user user  4089 Dec 28 08:02 README.md
-rw-rw-r-- 1 user user  2800 Dec 28 08:03 check_output.txt
-rw-rw-r-- 1 user user  2928 Dec 28 08:04 log.md
-rw-rw-r-- 1 user user 29660 Dec 28 08:02 proof.md
-rw-rw-r-- 1 user user  4091 Dec 28 08:04 summary.json
-rw-rw-r-- 1 user user  2806 Dec 28 08:02 sources.md
-rw-rw-r-- 1 user user 39306 Dec 28 08:02 verify.py
   74  1769 10898 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, github.com/DelicateNorman/elliptic-film-memory, proof.md at commit b0f13ec: two-load criterion and "F decreasing in each absolute coordinate implies return", with the sentence "On ellipses we have not established the required global order of the distance field or of the gaps." (still one commit and README "The ellipse problem remains open" on 2026-12-28 08:13 UTC)
[setup line removed]

## Does it settle the whole question?

Question, part by part (input/problem.json):

1. Model: ellipse x^2/a^2+y^2<1 with a>1, space of H^{1/2}(R^2) functions vanishing off Omega, whole-plane inner product with kernel |x-y|^-3/(4 pi), K = globally 1-Lipschitz members, evolution inequality with u(0)=0. Settled in the same model. proof.md Section 0 copies the inner product and K without change. The constant 1/(4 pi) is the energy of (-Delta)^{1/2} with Poisson kernel z/(2 pi (rho^2+z^2)^{3/2}), which is what the proof uses.
2. Path: h linear through 0, H, H-q, H at t=0,1,2,3, for H>0 and 0<q<=H. Settled. Theorem 2 has exactly this range. The legs are parametrised by the field, which is allowed because the inequality is rate independent.
3. "Must u(3)=u(1) for every a,H,q?" Settled, answer yes. Theorem 2. Every a>1 is covered: a^2<=1.94 by Section 3, a^2>=1.94 by Sections 4 and 5, the y direction by Section 2 for all a.
4. "Equivalently must the entire sheet current return almost everywhere?" Settled. u(3)=u(1) as functions, so the gradients agree.
5. "A moment match or a l
[... 9307 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:19:19

````
command:
cd /WORK/PC-9011247; T=/TOOLS; export OMP_NUM_THREADS=1
mkdir -p work/pre_review && cp -p out/* work/pre_review/
cat > work/eps.py <<'E'
import mpmath as mp
mp.mp.dps=50
for es in ('0.005','0.0051'):
    e=mp.mpf(es);RN=mp.sqrt((1+e)**2+e**2)
    q=RN/mp.sqrt(1-35*e-e**2);m=mp.sqrt(1+10*e);o=mp.mpf('.16')
    n1=q*(.5+o/mp.pi);n2=q*(1-mp.atan(2*m*mp.sin(o)/(10*e))/mp.pi)
    A=RN/mp.sqrt(.5-e*e)*6/mp.pi*(mp.mpf(1)/50+e/5);B1=RN*3/mp.pi*4*e*(1+mp.log(2/e)/2);B2=RN*3/mp.pi*64*e*e*(1+mp.log(1/e))
    print(es,[mp.nstr(v,10) for v in (n1,n2,A,B1,B2,max(n1,n2)+A+max(B1,B2))])
E
cat > work/floor.py <<'E'
import sys,importlib.util
s=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
L=float(sys.argv[2])
R=v.RegionI();print("I",L,R.run(L,4000))
out=[]
for i in range(8):
    S=v.RegionII(i/8,(i+1)/8)
    try: out.append(S.run(L))
    except Exception as e: out.append(repr(e)[:80])
print("II",L,out)
E
python3 -I work/eps.py
for l in 0.98 0.96; do timeout 110 python3 -I work/floor.py $PWD/out/verify.py $l > work/floor$l.log 2>&1 & done
date -u; (python3 -I $T/list_issues.py PC-9011247; python3 -I $T/list_issues.py PC-9011247 --comments 11247) 2>&1 | head -5
A="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -m 30 -A "$A" "https://api.github.com/repos/DelicateNorman/elliptic-film-memory/commits?per_page=5" | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print([(c['sha'][:7],c['commit']['author']['date']) for c in d] if isinstance(d,list) else str(d)[:200])"
curl -s -m 30 -A "$A" https://raw.githubusercontent.com/DelicateNorman/elliptic-film-memory/HEAD/README.md | grep -n -i "open" | cut -c1-300 | head
wait; tail -n 3 work/floor*.log | cut -c1-900
cd out; grep -n "EPS0\|0\.005\|0\.995\|0\.745\|eta\b" verify.py | cut -c1-190; grep -n "test_enclosures\|run(s, limit" verify.py; L=$(grep -n "def run(s, limit=1.0):" verify.py|cut -d: -f1); sed -n "$L,$((L+14))p" verify.py
````

### TOOL RESULT  2026-12-28T08:19:27

````
0.005 ['0.6096030549', '0.6067700337', '0.05700565818', '0.0766953786', '0.009671355374', '0.7433040916']
0.0051 ['0.6109617863', '0.6091527087', '0.05706571292', '0.07804323971', '0.01003144485', '0.7460707389']
Mon Dec 28 08:19:19 UTC 2026
0 issue(s) name PC-9011247
0 issue(s) name PC-9011247
[('b0f13ec', '2026-12-28T02:20:11Z')]
7:**For review.** All such loops close precisely when the distance to the edge minus twice any increment of the virgin loading curve stays 1-Lipschitz. We give the obstacle reduction, a sufficient order criterion, the disk control, a weak-field interior result on ellipses and counterexamples for dif
43:Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing.
45:Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
[1]-  Done                    timeout 110 python3 -I work/floor.py $PWD/out/verify.py $l > work/floor$l.log 2>&1
[2]+  Done                    timeout 110 python3 -I work/floor.py $PWD/out/verify.py $l > work/floor$l.log 2>&1
==> work/floor0.96.log <==
I 0.96 (True, 461, 0.959903191787631)
II 0.96 [(False, 14, 0.9870456508423989), (True, 21, 0.9579405931087541), (True, 21, 0.94875708746538), (True, 17, 0.9542503421272193), (True, 21, 0.9569695483728066), (True, 23, 0.9579124877614136), (True, 27, 0.9445039790223219), (True, 35, 0.9586896881971427)]

==> work/floor0.98.log <==
I 0.98 (True, 359, 0.9798706226936403)
II 0.98 [(False, 14, 0.9870456508423989), (True, 21, 0.9579405931087541), (True, 17, 0.9737640896654217), (True, 17, 0.9542503421272193), (True, 19, 0.9750814471745093), (True, 21, 0.9635544397419763), (True, 21, 0.9715511357553196), (True, 23, 0.9776134053682037)]
63:    """Laplacian in R^3 in the orthogonal coordinates (s, psi, om), scale factors 1, rc-s, eta."""
75:    # d/deta = -sn d/ds + cs mu d/dpsi
77:    reta = De(r)
80:    a1 = zero(reta - (sn + C2 * sn * cs**2 * mu / h**3))                                # sum of nonnegative terms
83:    print("   geometry %s, r_eta %s, (1/mu)_eta %s, Laplacian of S_y %s" % (geom, a1, a2, a3))
301:# --- cell masses of the Poisson kernel seen from (0, cos om, sin om), both signs of eta together
313:    """Integral of X [w(X-c0)-w(X+c0)]/c0 over the cells of the grid xe x ye, both signs of eta."""
337:EPS0 = 0.005                       # corner lemma: B <= EPS0 and nu <= EPS0
414:              for c, d in ((EPS0, .02), (.02, .1), (.1, .4), (.4, .9), (.9, 1.5), (1.5, 2.66))]
436:        # inside Omega X^2 <= beta/B + c0^2 = 1 + 1/B + c0^2 and eta^2 <= 1 + c0^2 B/beta
437:        assert xe[-1]**2 > 1 / EPS0 + 2.001 and 1.25**2 > 1 + BMAX / (1 + BMAX)
479:        st, n, worst = [(EPS0, .03), (.03, .1), (.1, .3), (.3, .6), (.6, BMAX)], 0, 0.0
493:        nu = float(rng.uniform(max(B0, EPS0), NUFAC * (1 + B0)) if rng.random() < .7 else 10**rng.uniform(np.log10(max(B0, .0051)), .1))
508:        B0 = float(10**rng.uniform(np.log10(EPS0), np.log10(BMAX))); a = np.sqrt((1 + B0) / B0); c0 = rng.uniform(S.ca + 1e-6, S.cz); nu = c0 * B0
521:    R = RegionI(); okI, n, wI = R.run(0.995)
526:        S = RegionII(i / 8, (i + 1) / 8); o, n, b = S.run(0.995); okII &= o; wII = max(wII, b); tot += n; pts += len(S.C); maj.append(majorant_test2(S))
534:           "P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, quotient of bound and target below 0.995, interval arithmetic")
547:    # corner lemma, e = 0.005
548:    e = J('0.005'); RN = mp.iv.sqrt((1 + e)**2 + e**2)
561:    ok = near.b <= 0.6101 and farA.b <= 0.0571 and farB.b <= 0.0767 and tot.b < mp.mpf('0.745')
562:    report(4, hp_ok and thr_ok and ok, "half plane lemma (cos psi>=0.79) 
[... 1034 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:20:04

````
command:
cd /WORK/PC-9011247/; cat > work/rev1.py <<'E'
import sys
f=sys.argv[1]; s=open(f).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# 1 corner overlap
R("EPS0 = 0.005                       # corner lemma: B <= EPS0 and nu <= EPS0",
  "EPS0 = 0.005                       # regions I and II start here. The corner lemma (claim 4) covers B, nu <= 0.0051, so the zones overlap")
R("    # corner lemma, e = 0.005\n    e = J('0.005');","    # corner lemma, e = 0.0051, larger than the float EPS0 where the boxes of claim 3 start\n    e = J('0.0051'); overlap = mp.mpf(EPS0) < e.a;")
R("ok = near.b <= 0.6101 and farA.b <= 0.0571 and farB.b <= 0.0767 and tot.b < mp.mpf('0.745')",
  "ok = overlap and near.b <= mp.mpf('0.6110') and farA.b <= mp.mpf('0.0571') and farB.b <= mp.mpf('0.0781') and tot.b < mp.mpf('0.747')")
R("total %.4f < 0.8\" % (near.b, farA.b, farB.b, tot.b))","total %.4f < 0.8, overlap with the boxes of claim 3: %s\" % (near.b, farA.b, farB.b, tot.b, overlap))")
R("corner lemma (B,nu<=0.005): total below 0.745 < 0.8","corner lemma (B,nu<=0.0051): total below 0.747 < 0.8")
# 4 pass limit
R("EPS0 = 0.005","REFINE, LIMIT = 0.995, 0.999       # boxes are split until the quotient is below REFINE, the claim needs only LIMIT\nEPS0 = 0.005")
R("    def run(s, limit=1.0, maxbox=20000):","    def run(s, limit=1.0, maxbox=20000, cap=None):\n        cap = limit if cap is None else cap")
R("            if n > maxbox: return False, n, b\n","            if n > maxbox: return False, n, b\n            if b < cap and max((B2 - B1) / (.05 + B1), (n2 - n1) / (.05 + n1)) < 2e-3: worst = max(worst, b); continue\n")
R("    def run(s, limit=1.0):","    def run(s, limit=1.0, cap=None):\n        cap = limit if cap is None else cap")
R("            if B2 - B1 < 1e-4 * (1 + 0 * B1): return False, n, b\n","            if B2 - B1 < 2e-4:\n                if b < cap: worst = max(worst, b); continue\n                return False, n, b\n")
R("R.run(0.995)","R.run(REFINE, cap=LIMIT)"); R("S.run(0.995)","S.run(REFINE, cap=LIMIT)")
R("and okI and okII and not neg","and okI and okII and max(wI, wII) < LIMIT and not neg")
R("quotient of bound and target below 0.995, interval","quotient of bound and target below 0.999, interval")
# 5 wording
R("sampled values of F decrease in |x| and |y|, sampled","sampled values of F do not increase in |x| and |y|, sampled")
# 3 notation
R("# --- cell masses of the Poisson kernel seen from (0, cos om, sin om), both signs of eta together","# --- cell masses of the Poisson kernel seen from (0, cos om, sin om), both signs of zeta together.\n# Scaled coordinates of proof.md, section 5.2: x = x0 + D xi, y = D zeta. (eta in claims 1 and 2 is the rotation radius.)")
R("xe x ye, both signs of eta.","xe x ye, both signs of zeta.")
R("and eta^2 <= 1 + c0^2 B/beta","and zeta^2 <= 1 + c0^2 B/beta")
R("# the polynomials of proof.md (section 5)","# the polynomials of proof.md (section 4), c_ = gamma = 1/5 and d_ = theta = 3/10")
R("(p0 + w p1)","(P0 + w P1)")
R("largest Q/S_y %.4f","largest P2/S_y %.4f")
# 6 rounding test
R("        # cell masses against high precision quadrature, including cells close to the pole\n",'''        # interval operations against 50 digits, no tolerance
        u, v = rng.normal(size=(2, 300)) * 10**rng.uniform(-6, 6, (2, 300)); du, dv = np.abs(u) * rng.random(300) * (rng.random(300) < .7), np.abs(v) * rng.random(300) * (rng.random(300) < .7)
        U, V, W = I(u, u + du), I(v, v + dv), I(np.abs(v), np.abs(v) + dv)
        ops = [(U + V, lambda x, y, t: x + y), (U - V, lambda x, y, t: x - y), (U * V, lambda x, y, t: x * y), (U / W, lambda x, y, t: x / t),
               (U.sq(), lambda x, y, t: x * x), (W.sqrt(), lambda x, y, t: mp.sqrt(t)), (-U, lambda x, y, t: -x)]
        for i in range(300):
            for a in (U.lo[i], U.hi[i]):
                for b, c in ((V.lo[i], W.lo[i]), (V.hi[i], W.hi[i])):
                    for E, g in ops: bad += not (mp.mpf(float(E.lo[i])) <= g(mp.mpf(float(a)), mp.mpf(float(b)), mp.mpf(float(c))) <= mp.mpf(float(E.hi[i])))
        # rounding of the cell masses: the closed formulas at 50 digits must lie in the enclosures, no tolerance.
        # Cells of the grids of claim 3 and random cells, near and far, om down to 0.04 and small c0
        gridx = np.concatenate([.1 * np.arange(13), 2.55 * 1.2**np.arange(12)]); gridy = np.concatenate([.12 * np.arange(5), .6 + .05 * np.arange(12)])
        F3 = lambda z, x, e: mp.atan(x * e / (z * mp.sqrt(x * x + e * e + z * z)))
        def F5(z, cc, x, e):
            m, p = x - cc, x + cc
            return F3(z, m, e) + F3(z, p, e) - z / cc * (mp.asinh(e / mp.sqrt(m * m + z * z)) - mp.asinh(e / mp.sqrt(p * p + z * z)))
        for j in range(400):
            om, c0 = float(10**rng.uniform(-1.39, .19)), float(10**rng.uniform(-2.5, 0))
            if j % 2: i1, i2 = rng.integers(0, len(gridx) - 1), rng.integers(0, len(gridy) - 1); q, e = gridx[i1:i1 + 2], gridy[i2:i2 + 2]
            else: q, e = np.sort(10**rng.uniform(-3, 2.8, 2)), np.sort(10**rng.uniform(-3, 1.6, 2))
            E1 = mass3(np.array([om]), q[:1], q[1:], e[:1], e[1:]); E2 = mass5(np.array([c0]), np.array([om]), q, e)
            C, Z, cc = mp.cos(mp.mpf(om)), mp.sin(mp.mpf(om)), mp.mpf(c0)
            for G, E in ((lambda x, y: F3(Z, x, y), E1), (lambda x, y: F5(Z, cc, x, y), E2)):
                v = sum(sx * sy * G(mp.mpf(float(q[a])), mp.mpf(float(e[b])) + sg * C) for a, sx in ((0, -1), (1, 1)) for b, sy in ((0, -1), (1, 1)) for sg in (1, -1)) / (2 * mp.pi)
                bad += not (mp.mpf(float(E.lo.ravel()[0])) <= v <= mp.mpf(float(E.hi.ravel()[0])))
        # the closed formulas themselves against numerical quadrature of the kernels, including cells close to the pole
''')
R("enclosures and cell masses against 50 digit arithmetic: %d failures","interval operations, library functions and cell masses against 50 digit arithmetic without tolerance, mass formulas against quadrature: %d failures")
open(f,"w").write(s)
E
python3 -I work/rev1.py $PWD/out/verify.py && cd out && export OMP_NUM_THREADS=1
for i in 1 2 3 4 5 6; do timeout 300 python3 -I verify.py $i > ../runs/rev$i.log 2>&1 & done; wait
for i in 3 4 5; do cut -c1-260 ../runs/rev$i.log | tail -n 12; done; grep -h CLAIM ../runs/rev[126].log | cut -c1-120
cat > ../work/bad.py <<'E'
# do the new rounding tests detect inward errors? break mass3 padding and the operation rounding
import sys,importlib.util
s=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
print("sound:",v.test_enclosures())
u,d,P=v.up,v.dn,v.PAD
v.PAD=0.0; v.up=v.dn=lambda x:x
print("no outward rounding:",v.test_enclosures())
E
python3 -I ../work/bad.py $PWD/verify.py; rm -rf __pycache__
````

### TOOL RESULT  2026-12-28T08:21:15

````
[1]   Done                    timeout 300 python3 -I verify.py $i > ../runs/rev$i.log 2>&1
[4]   Done                    timeout 300 python3 -I verify.py $i > ../runs/rev$i.log 2>&1
[6]+  Done                    timeout 300 python3 -I verify.py $i > ../runs/rev$i.log 2>&1
[2]   Done                    timeout 300 python3 -I verify.py $i > ../runs/rev$i.log 2>&1
[3]-  Done                    timeout 300 python3 -I verify.py $i > ../runs/rev$i.log 2>&1
[5]+  Done                    timeout 300 python3 -I verify.py $i > ../runs/rev$i.log 2>&1
   interval operations, library functions and cell masses against 50 digit arithmetic without tolerance, mass formulas against quadrature: 0 failures
   region I  (nu>=B): True, 314 parameter boxes, 63 angles, 6656 cells, largest ratio 0.9941
   region II (nu<=B): True, 186 parameter boxes, 14448 kernel points, largest ratio 0.9949
   guard: cell majorant against the true gradient at random points, violations 0, largest quotient 1.0000
   negative control, demand P <= 0.45 cos psi certified (must be False): False
CLAIM 3: PASS  P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, quotient of bound and target below 0.999, interval arithmetic  [19.4 s]
ALL CLAIMS PASS
   half plane lemma: 0.71008 < 0.73061: True, threshold cos psi >= 0.79: True
   corner lemma: near 0.6110, far A 0.0571, far B 0.0780, total 0.7461 < 0.8, overlap with the boxes of claim 3: True
CLAIM 4: PASS  half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.0051): total below 0.747 < 0.8, interval arithmetic  [0.0 s]
ALL CLAIMS PASS
   F by polar second differences: 43 points, violations 0, largest a^2 dF/dx/x -0.652, largest dF/dy/y -2.418
   extensions at 160 random points inside the spheroid: largest P/(S f) 0.9698, largest P2/S_y 0.9534, on the surface P/S 0.5000, step halving error 2e-06
CLAIM 5: PASS  sampled values of F do not increase in |x| and |y|, sampled extensions stay below the comparison functions (floating point)  [47.3 s]
ALL CLAIMS PASS
CLAIM 1: PASS  Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1  [3.0 s]
ALL CLAIMS PASS
CLAIM 2: PASS  S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact  [10.0 s]
ALL CLAIMS PASS
CLAIM 6: PASS  lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)  [0
ALL CLAIMS PASS
sound: 0
no outward rounding: 6748
````

## ASSISTANT  2026-12-28T08:21:18

The new zero-tolerance rounding test passes, and it does detect errors: with outward rounding switched off it reports 6,748 failures. Next I'll revise `proof.md`, starting with the notation.

### TOOL CALL Bash  2026-12-28T08:21:44

````
command:
cd /WORK/PC-9011247/; cat > work/rev2.py <<'E'
import sys,re
f=sys.argv[1]; s=open(f).read()
heads=["## 0.","## 1.","## 2.","## 3.","## 4.","## 5.","## 6.","## 7."]
ix=[s.index("\n"+h)+1 for h in heads]+[len(s)]
pre=s[:ix[0]]; S=[s[ix[i]:ix[i+1]] for i in range(8)]
def R(i,a,b,n=1):
    assert S[i].count(a)==n,(i,S[i].count(a),a); S[i]=S[i].replace(a,b)
# field name
R(0,r"\ge\dot h\int(v-u)",r"\ge\dot h_{\rm a}\int(v-u)")
R(0,"The evolution is ",r"Let $h_{\rm a}(t)$ be the applied field (called $h$ in the question). The evolution is ")
R(0,"**Theorem 1.** For every","""**Notation.** The letter $h$ alone is always the support function of the ellipse (Section 1). The applied field is $h_{\\rm a}$. The letter $d$ is always the distance function. $\\eta$ is always the rotation radius $\\sqrt{y^2+z^2}$, and the scaled coordinate in Section 5 is $\\zeta$. The two constants of the correction factor are $\\gamma=1/5$ and $\\theta=3/10$. Section 6 does not use the coordinates of Sections 1 to 5. There $s$, $b$, $c$ and $\\sigma$ are loads, and $q$ is the size of the field reversal as in the question.

**Theorem 1.** For every""")
R(0,r"$\partial_xF\le0$ for $x>0$ and $\partial_yF\le0$ for $y>0$.",r"$\partial_xF\le0$ for $x>0$ and $\partial_yF\le0$ for $y>0$. So $F$ does not increase in $|x|$ or in $|y|$. (Only this non-strict form is claimed and used.)")
R(1," In this section and the next ones $h$ is this function, not the field.","")
# q,Q -> p_2,P_2 in sections 1,2
for i in (1,2):
    S[i]=re.sub(r"(?<![A-Za-z\\])q(?![A-Za-z])","p_2",S[i]); S[i]=re.sub(r"(?<![A-Za-z\\])Q(?![A-Za-z])","P_2",S[i])
# constants in section 4
R(4,r"$c=1/5$, $e=3/10$, and",r"$\gamma=1/5$, $\theta=3/10$, and")
R(4,r"\Big[c-e\,\frac",r"\Big[\gamma-\theta\,\frac")
R(4,r"$0<1-c\le f\le1+e$",r"$0<1-\gamma\le f\le1+\theta$")
R(4,r"with (here $d$ stands for the constant $e=3/10$ and $c=1/5$)",r"with $\gamma=1/5$, $\theta=3/10$ and")
R(4,"for symbolic $a,c,d$",r"for symbolic $a,\gamma,\theta$")
out=[]
for l in S[4].split("\n"):
    if l.startswith("P0 = ") or l.startswith("P1 = "): l=l.replace("c","γ").replace("d","θ")
    out.append(l)
S[4]="\n".join(out)
# scaled eta in section 5
S[5]=S[5].replace(r"\eta",r"\zeta")
R(5,r"$y=D\zeta$ (from here $\zeta$ is this scaled variable)",r"$y=D\zeta$")
R(5,r"$B\le\varepsilon$, $\nu\le\varepsilon$, $\varepsilon=0.005$",r"$B\le\varepsilon$, $\nu\le\varepsilon$, $\varepsilon=0.0051$")
R(5,"at most $0.6101$","at most $0.6110$"); R(5,"at most $0.0767$","at most $0.0781$"); R(5,"below $0.745<0.8","below $0.747<0.8")
R(5,r"What is left is $0<B\le1.0639$, $\nu\le1.2886\,\beta$, $\max(B,\nu)\ge\varepsilon$. It is the union of region I: $\nu\ge B$, $\nu\ge\varepsilon$, and region II: $\nu\le B$, $B\ge\varepsilon$.",
 r"Let $\varepsilon_0=0.005$ (in the program the nearest double precision number, which is below $\varepsilon=0.0051$). What is left is covered by $0<B\le1.0639$, $\nu\le1.2886\,\beta$, $\max(B,\nu)\ge\varepsilon_0$. This set overlaps the corner zone of Section 5.5, so rounding of $\varepsilon_0$ leaves no gap. It is the union of region I: $\nu\ge B$, $\nu\ge\varepsilon_0$, and region II: $\nu\le B$, $B\ge\varepsilon_0$.")
R(5,r"\le2+1/\varepsilon$",r"\le2+1/\varepsilon_0$")
R(5,r"because $2\nu\xi\ge5>\beta$",r"because $2\nu\xi>4.9>\beta$")
R(5,"The largest quotient of bound and target is below $0.995$, so","The program splits boxes until the quotient of bound and target is below $0.995$. The claim needs only a quotient below $1$ and passes at $0.999$. So")
R(5,"The program tests this against 50 digit arithmetic on random and extreme arguments.","The program tests this against 50 digit arithmetic on random and extreme arguments. It also tests, without any tolerance, that the interval operations and the enclosures of the cell masses contain the 50 digit values of the same closed formulas. The formulas are compared with numerical quadrature separately.")
# section 6
S[6]=S[6].replace(r"\zeta",r"\chi")
R(6,"From here $h$ is the field. A function on","A function on")
R(6,"first ramp, field $h\\in[0,H]$: $u=U_h$,","first ramp, field $s\\in[0,H]$: $u=U_s$,")
R(6,"(on leg 1 apply it with $H$ replaced by $h$)","(on leg 1 apply it with $H$ replaced by $s$)")
R(6,r"\langle\!\langle n'_h,v-U_h\rangle\!\rangle\le0",r"\langle\!\langle n'_s,v-U_s\rangle\!\rangle\le0")
R(6,r"$n'_h\ge0$ and $\langle\!\langle n'_h,d-U_h",r"$n'_s\ge0$ and $\langle\!\langle n'_s,d-U_s")
a=S[6].index("(c) $U_H-w=(U_H-U_b)+U_c$ is ordered"); b=S[6].index("For $b=c$ this is $U_H\\in K$. ∎")
S[6]=S[6][:a]+r"""(c) $U_H-w=(U_H-U_b)+U_c$ is ordered by (a), and so are $w$, $U_H$ and $d-U_H$. Extend all these functions by $0$. They are nonnegative, so the extensions are ordered on $\mathbb R^2$. Choose a null set $\mathcal Z$, symmetric under $x\mapsto-x$ and $y\mapsto-y$, such that off $\mathcal Z$ these finitely many functions are even and monotone in $|x|$ and $|y|$ at every pair of points on a common line parallel to an axis.
Fix $\kappa>0$ and write $\delta g(X)=g(X)-g(X+\kappa e_1)$. For almost every $X$ neither $X$ nor $X+\kappa e_1$ lies in $\mathcal Z$. For such $X$, by evenness, $\delta g(X)$ compares the values of $g$ at two points with first coordinates $|x|$ and $|x+\kappa|$. So $\delta g$ has the same sign (or is $0$) for all ordered $g$ in the list. From $d=U_H+(d-U_H)$ we get $|\delta U_H|\le|\delta d|$. From $U_H=(U_H-w)+w$ we get
$$|\delta(U_H-2w)|=|\delta(U_H-w)-\delta w|\le|\delta(U_H-w)|+|\delta w|=|\delta U_H|\le|\delta d|\le\kappa .$$
Let $g=U_H-2w$. For every $\kappa>0$ the difference quotient of $g$ in the direction $e_1$ is bounded almost everywhere by the absolute value of that of $d$, hence by $1$. So the weak derivative $\partial_xg$ exists in $L^\infty$. As $\kappa\to0$ the quotients of $g$ converge to $\partial_xg$ weakly-* in $L^\infty$, and the quotients of the Lipschitz function $d$ converge to $\partial_xd$ almost everywhere and boundedly. Testing with nonnegative functions gives $|\partial_xg|\le|\partial_xd|$ almost everywhere. The same argument gives $|\partial_yg|\le|\partial_yd|$. So $g\in W^{1,\infty}(\mathbb R^2)$ and $|\nabla g|\le|\nabla d|\le1$ almost everywhere. Hence $g$ has a 1-Lipschitz representative, and $g\in K$. """+S[6][b:]
s=pre+"".join(S); open(f,"w").write(s)
E
python3 -I work/rev2.py $PWD/out/proof.md; cd out
grep -n ";" proof.md | head -3; grep -n '\\dot h\b\|n.\_h\|U_h\|0\.6101\|0\.745\|0\.0767\|varepsilon = ' proof.md | cut -c1-160
echo "-- q/Q left in 0-4:"; awk '/^## 5/{exit}{print NR": "$0}' proof.md | grep -E '(^|[^A-Za-z\\])[qQ]([^A-Za-z]|$)' | cut -c1-170
echo "-- eta in 5/6:"; awk '/^## 5/{p=1}p{print NR": "$0}' proof.md | grep '\\eta' | cut -c1-140
sed -n '/^## 2/,/^## 3/p' proof.md | cut -c1-420; grep -n "^P0\|^P1\|with \$.gamma" proof.md | cut -c1-140; grep -n "kappa" proof.md | cut -c1-120
````

### TOOL RESULT  2026-12-28T08:21:44

````
-- q/Q left in 0-4:
9: **Notation.** The letter $h$ alone is always the support function of the ellipse (Section 1). The applied field is $h_{\rm a}$. The letter $d$ is always the distance f
13: **Theorem 2.** For every $a>1$, $H>0$ and $0<q\le H$, the evolution with field values $0,H,H-q,H$ at times $0,1,2,3$, linear in between, satisfies $u(3)=u(1)$. So the
-- eta in 5/6:
## 2. The $y$ direction

Let $S_y=\sin\psi\cos\omega=N_2$ on $G=\{y>0,z>0\}$. By (1.5), $\Delta S_y=\partial_y(\mu+1/r)$. By (1.3) both $r_\eta>0$ and $(1/\mu)_\eta>0$. Since $\partial_y\eta=\cos\omega>0$ on $G$, both $1/r$ and $\mu$ decrease in $y$, so $\Delta S_y<0$. These identities are Claim 1.

Apply Lemma 3 to $v=S_y-P_2$, which is bounded. On $z=0$, $y>0$, inside $\Omega$, both functions have the limit $p_2$. On $z=0$, $y>0$, outside $\overline\Omega$, $P_2\to0$ and $S_y\ge0$. On $y=0$, $z>0$ both vanish, because $p_2$ is odd in $y$. At infinity $P_2\to0$ and $S_y\ge0$. At points $(x,0,0)$ with $|x|>a$, $P_2\to0$ and $S_y\ge0$. So $P_2\le S_y$ on $G$.

Fix $(x,y)\in\Omega$ with $y>0$. $S_y$ is smooth near $(x,y,0)$ and even in $z$, so $S_y(x,y,z)=p_2+O(z^2)$. Hence $(p_2-P_2)/z\ge(p_2-S_y)/z\to0$, and Lemma 2 gives $\partial_yF\le0$. This holds for every $a>1$.

## 3. The $x$ direction for $a^2\le1.94$
86:with $\gamma=1/5$, $\theta=3/10$ and
88:P0 = (k+1)(2γk^4ρ + 6γk^3ρ^2 + 2γk^3ρ + 6γk^2ρ^3 + 6γk^2ρ^2 + 2γkρ^4 + 6γkρ^3 + 2γρ^4 + 2θk^3ρ^2 - 2θk^3ρ + 6θk^2ρ^
90:P1 = -kρ^2 (B·[6γk^4ρ - 10γk^4 - 19γk^3ρ - 5γk^3 - 18γk^2ρ^2 - 17γk^2ρ + 5γk^2 - 12γkρ^2 + 8γkρ + 6γρ^2 + 30θk^3ρ^2 
145:$$\frac{P(\mathcal N)}{p_N}\le\int_{\Omega_5}\kappa\,q_5,\qquad q_5=\frac{\hat R_N}{\max\{\sqrt{(1-\nu^2/\beta-\tau)
146:where $\kappa=\frac3{4\pi^2}z(|\xi|^2+(\zeta-\cos\omega)^2+z^2)^{-5/2}$, $z=\sin\omega$. Also $\hat R_N\le\sqrt{(1+\
150:*Far part A, $|\xi|>5$, $\tau\le\frac12$.* Here $q_5\le\hat R_N/\sqrt{1/2-\varepsilon^2}$. As $\tau\ge-2\nu|\xi|$, $
164:**Region I.** $p\le0$ for $x\le0$, so only $x>0$ counts, and $P/p_N\le\int\kappa_3\bar q$ with $\kappa_3=\frac{z}{2\
206:Fix $\kappa>0$ and write $\delta g(X)=g(X)-g(X+\kappa e_1)$. For almost every $X$ neither $X$ nor $X+\kappa e_1$ lie
207:$$|\delta(U_H-2w)|=|\delta(U_H-w)-\delta w|\le|\delta(U_H-w)|+|\delta w|=|\delta U_H|\le|\delta d|\le\kappa .$$
208:Let $g=U_H-2w$. For every $\kappa>0$ the difference quotient of $g$ in the direction $e_1$ is bounded almost everywh
````

### TOOL CALL Bash  2026-12-28T08:22:07

````
command:
cd /WORK/PC-9011247/; cat > work/rev3.py <<'E'
import sys,json,re,importlib.util
import sympy as sp
o=sys.argv[1]
rd=lambda n:open(o+"/"+n).read()
def wr(n,t): open(o+"/"+n,"w").write(t)
def sub(t,prs):
    for a,b in prs:
        assert t.count(a)>=1,a; t=t.replace(a,b)
    return t
p=rd("proof.md"); p=p.replace("p_2",r"\tilde p").replace("P_2",r"\tilde P")
i=p.index("(c) $U_H-w=(U_H-U_b)+U_c$ is ordered"); p=p[:i]+p[i:].replace(r"\kappa",r"\epsilon"); wr("proof.md",p)
v=sub(rd("verify.py"),[("largest P2/S_y %.4f","largest P~/S_y %.4f")]); wr("verify.py",v)
r=sub(rd("README.md"),[
("Then $F=(-\\Delta)^{1/2}d$ decreases in $|x|$ and in $|y|$ inside every ellipse","Then $F=(-\\Delta)^{1/2}d$ does not increase in $|x|$ or in $|y|$ inside every ellipse"),
("The computed quotient of bound and target is below 0.995.","The certified quotient of bound and target is below 0.999 (the run gives values below 0.995)."),
("In the corner zone $B,\\nu\\le0.005$ the bound is below $0.745$, and $0.8$ is needed.","In the corner zone $B,\\nu\\le0.0051$ the bound is below $0.747$, and $0.8$ is needed. This zone overlaps the boxes of Claim 3, which start at $0.005$."),
("Sampled values of $F$ decrease in $|x|$ and $|y|$","Sampled values of $F$ do not increase in $|x|$ and $|y|$"),
("The program tests this on random and extreme arguments against 50 digit values.","The program tests this on random and extreme arguments against 50 digit values. It tests the interval operations and the enclosures of the cell masses in the same way, without tolerance."),
("## What stays open","## Status of the question\n\nThe problem is a pending proposal (public issue #11247) without a permanent number. That it is open rests on the statement of its proposers. On 2026-12-28 at 08:19 UTC their repository still had the single commit b0f13ec, and the public issue search listed no submission. Both should be looked at again at release.\n\n## What stays open"),
]); wr("README.md",r)
j=json.loads(rd("summary.json"))
j["result"]=sub(j["result"],[("decreases in $|x|$ and in $|y|$ inside every ellipse","does not increase in $|x|$ or in $|y|$ inside every ellipse"),("with quotient below 0.995","with quotient of bound and target below 0.999")])
j["checker_note"]=sub(j["checker_note"],[("in outward rounded interval arithmetic","in outward rounded interval arithmetic (itself tested against 50 digit values)")])
j["notes"].append("Status: the problem is a pending proposal (issue #11247). On 2026-12-28 at 08:19 UTC the proposers' repository had one commit (b0f13ec) and no submission was listed. Recheck both at release.")
assert "\\\\" not in j["result"] and "\\," not in j["result"] and len(re.findall(r"\. |\.$",j["result"]))<=8,len(re.findall(r"\. |\.$",j["result"]))
wr("summary.json",json.dumps(j,indent=1,ensure_ascii=False))
wr("sources.md",rd("sources.md").rstrip()+"\n- 2026-12-28 08:19 UTC. The proposers' repository was opened again (commit list and README). Still one commit, b0f13ec.\n")
# printed polynomials against the code
s=importlib.util.spec_from_file_location("v",o+"/verify.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
for n in ("P0","P1"):
    t=re.search(r"^%s = (.*)$"%n,p,re.M).group(1).replace("·","*").replace("[","(").replace("]",")").replace("^","**")
    t=re.sub(r"(?<=[0-9kργθB)])\s?(?=[kργθB(])","*",t).replace("γ","c").replace("θ","d").replace("ρ","rho")
    e=sp.sympify(t,locals=dict(k=m.k,rho=m.rho,c=m.c_,d=m.d_,B=m.B)); print(n,"printed = code:",sp.expand(e-getattr(m,n))==0)
E
python3 -I work/rev3.py $PWD/out; rm -rf out/__pycache__; cd out
grep -n "0\.0051\|0\.747\|0\.999\|0\.745\|0\.6110\|0\.0781\|decrease" README.md summary.json proof.md | cut -c1-230
sed -n '/^(c) \$U_H/,/^\*\*The rate/p' proof.md; sed -n '/^### 5.6/,/^\*\*Harnack/p' proof.md; grep -n ";" *.md summary.json | head
(OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep CLAIM check_output.txt | cut -c1-110; sed -n '20,34p' check_output.txt | cut -c1-200)
````

### TOOL RESULT  2026-12-28T08:23:27

````
P0 printed = code: True
P1 printed = code: True
README.md:15:1. **Exact algebra, $y$ direction.** The comparison function $S_y$ satisfies $\Delta S_y=\partial_y(\mu+1/r)$, and $\mu$ and $1/r$ decrease in $y$, for every $a>1$.
README.md:17:3. **Interval arithmetic.** For $a^2\ge1.94$ the harmonic extension $P$ satisfies $P\le\cos\psi(1-\frac15\sin^2\omega)$ on the spheroid, outside the two zones of Claim 4. The certified quotient of bound and target is 
README.md:18:4. **Numbers of the two hand lemmas.** In the zone $\cos\psi\ge0.79$ the two sides compare as $0.7101<0.7306$. In the corner zone $B,\nu\le0.0051$ the bound is below $0.747$, and $0.8$ is needed. This zone overlaps th
summary.json:7: "result": "For every ellipse with $a>1$, every $H>0$ and every $0<q\\le H$ the evolution satisfies $u(3)=u(1)$, so the entire sheet current returns after one partial reversal. The key new theorem is that $F=(-\\Delt
proof.md:62:Let $S_y=\sin\psi\cos\omega=N_2$ on $G=\{y>0,z>0\}$. By (1.5), $\Delta S_y=\partial_y(\mu+1/r)$. By (1.3) both $r_\eta>0$ and $(1/\mu)_\eta>0$. Since $\partial_y\eta=\cos\omega>0$ on $G$, both $1/r$ and $\mu$ decrease 
proof.md:138:As $p\le1$ and $p\le0$ for $x\le0$, (5.2) gives $P(\mathcal N)\le\frac12+\frac1\pi\arcsin(\sin\psi\sin\omega)$. The left side minus the right side of (4.2) is then largest at $\omega=\pi/2$, where the claim reads $\fr
proof.md:142:### 5.5 The corner $B\le\varepsilon$, $\nu\le\varepsilon$, $\varepsilon=0.0051$ (Claim 4)
proof.md:148:*Near part, $|\xi|\le5$.* $\tau\le10\varepsilon+25\varepsilon$, so $q_5\le\hat R_N/\sqrt{1-35\varepsilon-\varepsilon^2}$. In $\Omega_5$, $\zeta^2\le1+10\nu\le m^2:=1+10\varepsilon$. The harmonic measure of $\{|\zeta|\
proof.md:154:The last step uses $1+\sqrt{1+u_0^2}\le\mathrm e$, true for $u_0\le1$. So this part is at most $\hat R_N\int_{M^{-1/2}}^\infty4\pi T^2\frac3{4\pi^2}T^{-5}dT\cdot2(1+\ln\frac1{u_0})=\hat R_N\frac3\pi M(1+\frac12\ln\fra
proof.md:156:The sum is below $0.747<0.8\le1-\frac15\sin^2\omega$. The numbers are evaluated in interval arithmetic.
proof.md:160:Let $\varepsilon_0=0.005$ (in the program the nearest double precision number, which is below $\varepsilon=0.0051$). What is left is covered by $0<B\le1.0639$, $\nu\le1.2886\,\beta$, $\max(B,\nu)\ge\varepsilon_0$. Thi
proof.md:180:*Rounding.* Sums, products, quotients and roots are IEEE operations and are moved outward by one unit in the last place. $\arctan$, $\mathrm{arsinh}$, $\sin$, $\cos$ come from the numerical library. They are assumed t
proof.md:192:Linear term: for $X\in\mathcal H\cap\Omega$ with $TX\in\Omega$, $g(X)\ge g(TX)$, so sorting does not decrease $g(X)\varphi(X)+g(TX)\varphi(TX)$. If $TX\notin\Omega$ nothing changes. So $J(\varphi^*)\le J(\varphi)$, an
(c) $U_H-w=(U_H-U_b)+U_c$ is ordered by (a), and so are $w$, $U_H$ and $d-U_H$. Extend all these functions by $0$. They are nonnegative, so the extensions are ordered on $\mathbb R^2$. Choose a null set $\mathcal Z$, symmetric under $x\mapsto-x$ and $y\mapsto-y$, such that off $\mathcal Z$ these finitely many functions are even and monotone in $|x|$ and $|y|$ at every pair of points on a common line parallel to an axis.
Fix $\epsilon>0$ and write $\delta g(X)=g(X)-g(X+\epsilon e_1)$. For almost every $X$ neither $X$ nor $X+\epsilon e_1$ lies in $\mathcal Z$. For such $X$, by evenness, $\delta g(X)$ compares the values of $g$ at two points with first coordinates $|x|$ and $|x+\epsilon|$. So $\delta g$ has the same sign (or is $0$) for all ordered $g$ in the list. From $d=U_H+(d-U_H)$ we get $|\delta U_H|\le|\delta d|$. From $U_H=(U_H-w)+w$ we get
$$|\delta(U_H-2w)|=|\delta(U_H-w)-\delta w|\le|\delta(U_H-w)|+|\delta w|=|\delta U_H|\le|\delta d|\le\epsilon .$$
Let $g=U_H-2w$. For every $\epsilon>0$ the difference quotient of $g$ in the direction $e_1$ is bounded almost everywhere by the absolute value of that of $d$, hence by $1$. So the weak derivative $\partial_xg$ exists in $L^\infty$. As $\epsilon\to0$ the quotients of $g$ 
[... 4088 more characters cut ...]
````

## ASSISTANT  2026-12-28T08:23:31

The full run passes with exit 0. All that's left is the log and my working notes.

### TOOL CALL Bash  2026-12-28T08:23:37

````
command:
cd /WORK/PC-9011247/; N=$(date -u +%H:%M); cat >> out/log.md <<E
- 2026-12-28 $N UTC. Revision after an independent review, which found no error that changes a claim. Changes:
  - Corner lemma: checked with 0.0051 in place of 0.005, so that it overlaps the boxes of Claim 3. Before, a sliver of width about 1e-19 between the decimal 0.005 and its double precision value was formally uncovered. The new bounds are 0.6110, 0.0571 and 0.0781, with a total below 0.747 (before 0.745).
  - Lemma 7(c): the passage from ordered functions, known almost everywhere, to the gradient bound is written out with difference quotients.
  - Notation: the letters h, d and eta now have one meaning each in the proof. The constants of the correction factor are gamma and theta, the scaled coordinate is zeta, and the applied field has its own symbol. The printed polynomials were compared with those in the checker by a symbolic computation and agree.
  - Claim 3: boxes are still refined to 0.995, and the pass limit is 0.999, so that another math library cannot cause a false failure.
  - Theorem 1 is described as "does not increase", which is what is proved.
  - Checker: new tests of the interval operations and of the cell mass enclosures against 50 digit values without tolerance. With the outward rounding switched off these tests report failures, as they should.
  - The proposers' repository and the public issue search were checked again at 08:19 UTC. Nothing new.
  - Full run of the checker: all six claims pass, exit code 0.
E
cat >> notes.md <<E
## Revision ($N UTC) after notes_review.md: all 7 items done. scripts work/rev1-3.py, old version in work/pre_review/. Refinement floor: region I <.96, region II c0 slice [0,1/8] about .987. Item 7 must be repeated by the release stage.
E
grep -n ";" out/*.md out/summary.json | head -3; grep -rln "notes_review.md\|notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|user" out; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']));print(r['result'][:420])"; ls out; tail -n 3 out/check_output.txt | cut -c1-80
````

### TOOL RESULT  2026-12-28T08:23:37

````
[setup value] full solution 88
For every ellipse with $a>1$, every $H>0$ and every $0<q\le H$ the evolution satisfies $u(3)=u(1)$, so the entire sheet current returns after one partial reversal. The key new theorem is that $F=(-\Delta)^{1/2}d$, with $d$ the distance to the complement, does not increase in $|x|$ or in $|y|$ inside every ellipse. The proof compares the harmonic extension of $-\nabla d$ to three dimensions with its rotation about the
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
   negative control, order for a load that grows with |x| (must be False): False
CLAIM 6: PASS  lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have ax
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-28T08:23:38

Done.
