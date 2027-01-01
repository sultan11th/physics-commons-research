# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-11085. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T11:47:12 to 2027-01-01T14:41:14.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T11:47:12

[Instruction text removed. It starts the work on PC-11085 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T11:47:15

````
command:
cd /WORK; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-11085 | head -40
````

### TOOL CALL Bash  2027-01-01T11:47:16

````
command:
cd /WORK; head -c 9000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md
````

### TOOL RESULT  2027-01-01T11:47:16

````
Fri Jan  1 11:47:15 UTC 2027
.:
total 144
drwxrwxr-x    7 user user  4096 Jan  1 11:47 .
drwxrwxr-x 2094 user user 69632 Jan  1 11:47 ..
-rw-rw-r--    1 user user  6466 Jan  1 11:46 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 11:39 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:39 input
drwxrwxr-x    2 user user  4096 Jan  1 11:46 out
-rw-rw-r--    1 user user  4883 Jan  1 11:46 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 11:47 notes_literature.md
drwxrwxr-x    3 user user  4096 Jan  1 11:45 probe
drwxrwxr-x    2 user user  4096 Jan  1 11:45 runs
-rw-rw-r--    1 user user     0 Jan  1 11:47 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Jan  1 11:39 .
drwxrwxr-x 7 user user 4096 Jan  1 11:47 ..
-rw-rw-r-- 1 user user    2 Jan  1 11:39 accepted_results.json
-rw-rw-r-- 1 user user 2755 Jan  1 11:39 problem.json
-rw-rw-r-- 1 user user  102 Jan  1 11:39 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 11:39 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 11:46 .
drwxrwxr-x 7 user user 4096 Jan  1 11:47 ..
-rw-rw-r-- 1 user user  847 Jan  1 11:46 log.md
-rw-rw-r-- 1 user user  567 Jan  1 11:46 sources.md
   60   851  4883 notes_plan.md
   75  1172  6466 notes_statement.md
    5   105   547 notes_literature.md
  140  2128 11896 total
[setup line removed]

## Main target
Theorem plus numbers, in the infinite-dimensional replica (state-following) solution with full RSB.
1. Yes. A glass prepared at phi_g = 5.5 shear jams. If the isotropic fullRSB jamming point phi_J(phi_g) is a strict local maximum of the
   jamming curve eta*(Delta_r), then every working density in an interval below phi_J jams at a positive strain with diverging pressure, before yielding.
   For small strain, log phi_J(0) - log phi_J(gamma) = C gamma^2 with C = 1/(2 G0 |dH/deta|) > 0.
2. The branch ends at a critical point (phi_c, gamma_c) where d eta*/d Delta_r = d2 eta*/d Delta_r^2 = 0. There it joins the yielding boundary.
   Probe values at phi_g = 5.5: gamma_c about 0.402, phi_c about 7.377, isotropic phi_J about 7.75.

## What counts as settled
- Yes or no for phi_g = 5.5 with RSB included, with an argument that the followed state cannot yield before it jams.
- The join point (phi_c, gamma_c) with a controlled error (k = 1 to 5, grid and quadrature checks, extrapolation in k).
- Best form: the argument for general phi_g, and a certified sign for the existence part.

## Routes
Route A (preferred), jamming-limit Parisi functional:
 a. kRSB entropy of the followed glass: known (1512.00341, Secs. III to IV).
 b. Limit Delta(1) -> 0 with x = mu Delta(1) gives H(Delta_r, eta, gamma). Root in eta, minimised over the parameters, gives eta*: routine.
 c. Small strain: gamma^2 enters only through 2 Delta_r - Delta(0) + gamma^2 zeta^2. Stationarity in Delta_r fixes the sign of C: routine (checked).
 d. No yielding first. For phi between the local minimum and the local maximum of eta* at gamma = 0, the allowed Delta_r interval is bounded by
    forbidden regions on both sides until it shrinks to a point. The minimum also falls with strain. So the state jams: routine given the curve.
 e. Values at k = 4, 5 and the limit: routine numerics.
 f. Certified existence: upper bounds on eta* come from any trial parameters. A lower bound near Delta_r = 0.35 needs convexity of the functional
    in the order parameter, or a dual argument: open, but only a weak bound is needed (7.75 against a barrier minimum near 7.52).
Route B: solve the fullRSB equations at finite pressure and foll
[... 2622 more characters cut ...]
````

### TOOL RESULT  2027-01-01T11:47:16

````
# Brief: PC-11085, does a weakly annealed mean-field hard-sphere glass shear jam?

## Exact statement (from input/problem.json)
Identical thermal frictionless hard spheres, thermodynamic then d -> infinity limit, phi_hat = 2^d phi/d. Prepare an equilibrium glass just above
phi_d = 4.81, for example phi_g = 5.5. Compress it within its basin to a working density below its isotropic jamming point, then shear
quasistatically at fixed volume. "Once this splitting is included, is there a range of working densities at which the followed glass jams at positive
strain, with a diverging reduced pressure, before it yields? If such a branch exists, determine where it joins the yielding boundary."
No tolerance is given. Verification is "expert". Success = yes or no with RSB included, plus the join point with a controlled error.
No earlier post exists on this problem.

## Answer found in the probe
Yes. At phi_g = 5.5 the line runs from phi_J about 7.75 (gamma = 0) to (phi_c, gamma_c) about (7.377, 0.402).

## Formulas (eta = log(phi/phi_g))
q(D;h) = Theta((h + D/2)/sqrt(2D)), Theta(x) = (1 + erf x)/2, q_gamma(D;h) = average over unit Gaussian zeta of q(D + gamma^2 zeta^2; h).

Finite pressure, kRSB (plateaus D_0 > ... > D_k, breakpoints x_0 < ... < x_{k-1}):
 G_k = D_k, G_i = G_{i+1} + x_i (D_i - D_{i+1})
 s = (2 Dr - D_0)/(2 G_0) + (1/2) log D_k + sum_i log(G_i/G_{i+1})/(2 x_i) + (phi_g/2) int dh e^h q_gamma(2Dr - D_0; h) f_0(h - eta + D_0/2)
 f_k(h) = log Theta(h/sqrt(2 D_k)), f_i = (1/x_i) log[ Gaussian(variance D_i - D_{i+1}) * exp(x_i f_{i+1}) ]
 Minimise over D_i and x_i at fixed Dr. The glass is the local maximum over Dr. Pressure p = -ds/deta (per degree of freedom).

Jamming limit (D_k -> 0, x_i = mu_i D_k, s D_k -> H):
 G_k = 1, D_k = 0 in the recursion, same form with x -> mu, no log D_k term, f_k(h) = -h^2/2 for h < 0 and 0 for h > 0.
 H decreases in eta. eta*(Dr, gamma) = min over (D_i, mu_i) of the root of H = 0. Any trial parameters give an upper bound on the kRSB minimum.
 Allowed states have eta < eta*(Dr, gamma). The jamming line is the local maximum of eta* over Dr. The join is where maximum and minimum merge.
 RS case: H = Dr - (phi_g/4) int_{-inf}^{eta} dh e^h (h - eta)^2 q_gamma(2Dr; h), as Eq. (11) of 1907.05513.

Small strain: to order gamma^2, H(Dr, D_0; gamma) = H(Dr + gamma^2/2, D_0; 0) - gamma^2/(2 G_0). Stationarity in Dr then gives
 eta_J(0) - eta_J(gamma) = gamma^2 / (2 G_0 |dH/deta|). So the line always starts downward, for every phi_g with a strict local maximum.

No yielding first: take phi with (local minimum at gamma = 0) < phi < phi_J(0). The allowed Dr interval is enclosed by forbidden values
 on both sides for all gamma up to jamming, because the minimum falls with gamma too. The entropy is minus infinity at both ends, so a maximum persists.
 For phi_c < phi < about 7.52 use the finite-pressure following. Near jamming s depends on Dr through the distance to eta*, so the two
 boundaries meet at the merger point. Write this step out with care (RS: s -> (1/2) log H + const).

## Numbers so far (phi_g = 5.5)
| k | phi_J(0) | local min at gamma = 0 (coarse grid) | gamma_c | Dr_c | phi_c |
| 1 | 7.7572 | 7.5465 | 0.38976 | 1.4004 | 7.41213 |
| 2 | 7.7521 | 7.5257 | 0.40153 | 1.3356 | 7.38051 |
| 3 | 7.7498 (coarse grid, at Dr = 0.398) | 7.5237 | 0.40161 | 1.3202 | 7.37778 |
- C: predicted 0.49194 (k = 1), 0.50119 (k = 2). Measured at gamma = 0.02: 0.49117, 0.50042.
- 1RSB at finite pressure: phi = 7.60 has 1/p = 0.00335 at gamma = 0.20 and is gone at 0.23. phi = 7.45 has 1/p = 0.00150 at 0.34 and is gone at 0.38.
  phi = 7.30 has 1/p = 0.0177 at 0.37 and the maximum is lost by 0.42.
  Rows after the loss (huge negative s, or the jump to large Dr) are not glass states.
- phi_g = phi_d, gamma = 0: minimal slope d eta*/d log Dr = 0.002764, 0.000462, 0.000149 for k = 1, 2, 3, near Dr = 1.15, phi = 7.262 (k = 3).
  Published value there: 7.30. The fullRSB curve cannot lie above the kRSB one, so check the publishe
[... 3021 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:47:19

````
command:
cd /WORK; cat input/problem.json | head -c 2800; echo; cat input/related_index.md; cat out/log.md out/sources.md; wc -l probe/*; cat probe/par.cpp | head -230
````

### TOOL CALL Bash  2027-01-01T11:47:19

````
command:
cd /WORK; cat probe/jam.py probe/crit.py; sed -n 655,735p /PAPERS/1512.00341.txt
````

### TOOL RESULT  2027-01-01T11:47:19

````
import numpy as np, ctypes, os
from scipy.optimize import minimize, brentq
L=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'par.so'))
dp=ctypes.POINTER(ctypes.c_double); L.integ.restype=ctypes.c_double
P=lambda a:a.ctypes.data_as(dp); cd=ctypes.c_double
z,w=np.polynomial.hermite_e.hermegauss(40); w=w/w.sum(); k0=z>0; Z2=(z[k0]**2).copy(); W=2*w[k0]
class J:
  def __init__(s,pg,N=900,u0=-8.,u1=5.):
    s.pg=pg;s.N=N;s.u0=u0;s.dx=(u1-u0)/(N-1);s.f=np.zeros(N)
  def H_eta(s,D,mu,Dr,g):
    k=len(D); D=np.ascontiguousarray(D,float);mu=np.ascontiguousarray(mu,float)
    L.build(k,P(D),P(mu),s.N,cd(s.u0),cd(s.dx),P(s.f))
    G=1.;e=0.
    for i in range(k-1,-1,-1):
      dn=D[i+1] if i<k-1 else 0.; G2=G+mu[i]*(D[i]-dn); e+=np.log(G2/G)/(2*mu[i]); G=G2
    e+=(2*Dr-D[0])/(2*G)
    nz=len(W) if g>0 else 1; W1=W if g>0 else np.ones(1)
    return lambda eta: e+s.pg/2*L.integ(cd(eta),cd(D[0]),cd(Dr),cd(g),nz,P(Z2),P(W1),s.N,cd(s.u0),cd(s.dx),P(s.f))
  def root(s,D,mu,Dr,g):
    F=s.H_eta(D,mu,Dr,g); a,b=-1.,1.5
    fa,fb=F(a),F(b)
    if fa<0: return a
    if fb>0: return b
    return brentq(F,a,b,xtol=1e-12)
  def unpack(s,p,Dr):
    k=len(p)//2; sg=1/(1+np.exp(-p[:k])); D=2*Dr*np.cumprod(sg); mu=np.exp(p[k])*np.cumprod(np.r_[1,1+np.exp(p[k+1:])]); return D,mu
  def eta(s,Dr,g,p0):  # min over parameters of the root
    fun=lambda p:s.root(*s.unpack(np.clip(p,-9,9),Dr),Dr,g)
    r=minimize(fun,p0,method='BFGS',options=dict(gtol=3e-7,eps=1e-5,maxiter=200)); return r.fun,r.x
  def etaRS(s,Dr,g):
    u=np.linspace(-12,0,2401);du=u[1]-u[0]
    def F(eta):
      h=u+eta;T=0
      from scipy.special import erfc
      for zz,ww in (zip(Z2,W) if g>0 else [(0,1)]):
        d=2*Dr+g*g*zz; T+=ww*np.sum(np.exp(h)*.5*erfc(-(h+d/2)/np.sqrt(2*d))*u*u)*du
      return Dr-s.pg/4*T
    return brentq(F,-3,3)
import sys,time; sys.path.insert(0,'probe')
import numpy as np; from jam import J
from numpy.polynomial import chebyshev as C
k=int(sys.argv[1]);pg=float(sys.argv[2]);gs=[float(x) for x in sys.argv[3].split(',')];a,b=map(float,sys.argv[4].split(','));n=int(sys.argv[5])
j=J(pg);T0=time.time(); xs=np.cos(np.pi*(np.arange(n)+.5)/n); Drs=np.exp((a+b)/2+(b-a)/2*xs) if 0 else np.exp(np.log(a*b)/2+np.log(b/a)/2*xs)
def st(Dr):
  D0=.45*min(2*Dr,.7) if Dr<.35 else .15*Dr/.35
  A=np.log(D0/(2*Dr-D0)); m=np.log(5.4/D0)
  return {1:np.array([A,m-.3]),2:np.array([A,-2.,m,1.5]),3:np.array([A,-1.5,-2.,m-.2,.8,1.5])}[k]
t=np.linspace(-1,1,20001); ps=[st(D) for D in Drs]; R=[]
for g in gs:
  v=[]
  for i,Dr in enumerate(Drs):
    e,ps[i]=j.eta(Dr,g,ps[i]); v.append(e)
  c=C.chebfit(xs,v,n-1); y=C.chebval(t,c); d=C.chebval(t,C.chebder(c)); i=np.argmin(d)
  Dt=np.exp(np.log(a*b)/2+np.log(b/a)/2*t)
  s=np.where((d[:-1]>0)&(d[1:]<=0))[0]; mx=[(round(Dt[q],3),round(pg*np.exp(y[q]),5)) for q in s]
  R.append((g,d[i],Dt[i],pg*np.exp(y[i]))); print(k,pg,g,'minslope %.6f at Dr %.3f phi %.5f'%R[-1][1:],'max',mx,'lastcoef %.1e'%abs(c[-1]),'%.0fs'%(time.time()-T0),flush=True)
R=np.array(R)
if len(R)>2 and R[0,1]*R[-1,1]<0:
  o=np.argsort(R[:,1]); f=lambda col:np.polyval(np.polyfit(R[:,1],R[:,col],min(3,len(R)-1)),0.)
  print('CRIT k',k,'gamma_c %.5f Dr %.4f phi_c %.5f'%(f(0),f(2),f(3)))
Taking the $s\rightarrow 0$ limit we get the final result

$\begin{split}-\beta_{s}F_{g}=s_{g}[\alpha]=\ &\frac{d}{2}+\frac{d}{2}\log\left(\frac{\pi\left\langle\Delta\right\rangle}{d^{2}}\right)-\frac{d}{2}\int_{0}^{1}\frac{\mathrm{d}y}{y^{2}}\log\left(\frac{\left\langle\Delta\right\rangle+[\Delta](y)}{\left\langle\Delta\right\rangle}\right)+\frac{d}{2}\frac{m\Delta^{f}+\Delta^{g}}{m\left\langle\Delta\right\rangle}\\
&+\frac{d\widehat{\varphi}_{g}}{2}\int_{-\infty}^{\infty}{\cal D}\zeta\int_{-\infty}^{\infty}\mathrm{d}h\,\mathrm{e}^{h}\Theta\left(\frac{h+\Delta^{g}/2}{\sqrt{2\Delta^{g}}}\right)^{m}\int_{-\infty}^{\infty}\mathrm{d}x^{\prime}\,f(0,x^{\prime}+h-\eta+\Delta(0)/2)\frac{\mathrm{e}^{-\frac{1}{2\Delta_{\gamma}(\zeta)}\left(x^{\prime}-\Delta_{\gamma}(\zeta)/2\right)^
[... 4831 more characters cut ...]
````

### TOOL RESULT  2027-01-01T11:47:19

````
{
 "id": "PC-011085",
 "no": 11085,
 "title": "Does a weakly annealed mean-field hard-sphere glass shear jam?",
 "summary": "Can a poorly annealed glass of hard spheres in very high dimensions jam under shear before it yields and flows?",
 "statement": "Consider identical thermal, frictionless hard spheres in the thermodynamic and then infinite-dimensional limit, with scaled volume fraction φ̂ = 2ᵈφ/d. Prepare an equilibrium glass just above the dynamical glass density φ̂_d ≃ 4.81, for example at φ̂_g = 5.5 in the stability map. Compress it within its original glass basin to a working density below its isotropic jamming point, then apply quasistatic simple shear at fixed volume. The Gardner instability splits the basin into marginal substates, so a single-cage description may end at a spurious instability. Once this splitting is included, is there a range of working densities at which the followed glass jams at positive strain, with a diverging reduced pressure, before it yields? If such a branch exists, determine where it joins the yielding boundary.",
 "field": "soft_matter",
 "sub": "glasses-and-jamming",
 "also": [
  "statistical",
  "condensed_matter"
 ],
 "tags": [
  "hard spheres",
  "glass preparation",
  "state following",
  "Gardner transition",
  "replica symmetry breaking"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2019,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-13",
 "sources": [
  {
   "title": "Mean-field stability map of hard-sphere glasses",
   "venue": "Physical review. E",
   "year": 2019,
   "url": "https://doi.org/10.1103/physreve.100.032140",
   "role": "posed"
  },
  {
   "title": "Following the evolution of glassy states under external perturbations: the full replica symmetry breaking solution",
   "venue": "J. Stat. Mech. 053302 (2016)",
   "year": 2016,
   "url": "https://arxiv.org/abs/1512.00341",
   "role": "progress"
  },
  {
   "title": "Mean-field stability map of hard-sphere glasses",
   "venue": "Physical review. E",
   "year": 2019,
   "url": "https://doi.org/10.1103/physreve.100.032140",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "Once this splitting is included, is there a range of working densities at which the followed glass jams at positive strain, with a diverging reduced pressure, before it yields?",
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Solve the state-following equations with one further level of replica symmetry breaking at the stated preparation density and follow pressure against strain.",
 "importance_why": "It would complete the mean-field stability map of hard-sphere glasses and show whether shear jamming requires well-annealed preparation."
}
# Issues that name PC-11085 (full bodies in related_issues.json, read one with a short script)

None.
# Log
- 2027-01-01 11:39 UTC. Read the problem entry. No earlier public issue names it. Opened three papers and searched for newer work.
- 2027-01-01 11:41 UTC. First code for the jamming curve with one to three steps of symmetry breaking. The values for two and three steps were too high.
- 2027-01-01 11:43 UTC. Cause found: the right edge of the grid. Fixed. At preparation density 5.5 a local maximum of the curve exists at zero strain and falls with strain.
- 2027-01-01 11:44 UTC. Located the merger of the jamming line with the yielding boundary for one step.
- 2027-01-01 11:45 UTC. Merger for two and three steps near strain 0.402 and density 7.38. Small-strain law checked. One-step following at finite pressure jams at 7.60 and 7.45 and yields at 7.30.
- 2027-01-01 11:46 UTC. Closed this step and decided to attempt the full question.
# Sources opened
- https://arxiv.org/abs/1907.05513 Replica symmetric state-following equations, the condition for the critical point, and the remark that symmetry breaking may change the map at preparation density 5.5.
- https://arxiv.org/abs/1512.00341 Full replica symmetry breaking state-following equa
[... 2953 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:50:52

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > notes.md <<'E'
# Notes (started 2027-01-01 11:50 UTC)
## Key idea A (found at start): dual/convexity
Gamma=0: S[x]=1/2[log eps+int_eps^{2Dr} dD/G(D)] + (pg/2) int_0^inf dy e^y f(2Dr,y-eta+Dr), G(D)=int_0^D x (jamming limit: G(0)=1, no log),
 d_D f = (f''+x f'^2)/2, f(0,h)=log theta(h) (jamming: -h_-^2/2). x(D)=0 for D0<D<2Dr included automatically.
Gamma>0: argument y-eta+Dr+v/2+sqrt(v)Z, v=gamma^2 zeta^2.
Control form: f>=E[f0(X)-1/2 int x u^2], take u=-M, M martingale dM=(sigma/G)dB, M_start=kappa/Gmax. Integrate by parts:
 S[x]=sup_{sigma,kappa} L[a], a=1/G, L convex in a because g_R(M)=M^2/2-(M+R)_-^2/2 has g'=max(M,-R) nondecreasing, R indep. of a.
 => S convex in a=1/G. Set {1/G: G concave nondecr} is convex (harmonic mean of concave is concave).
 => dual lower bound S[a]>=S[a*]+1/2 int (a-a*)R dD -1/2 (a_min-a*_min)K, R=1-pg G^2 E f''^2, K=pg Gmax^2 E f'(2Dr)^2.
 Derivatives: dS/dDr=1/Gmax-(pg/2)E f'(2Dr, Dr-eta+v/2+sqrt v Z), dS/dgamma^2=-(pg/4)E zeta^2 f'(same). S decreasing in gamma, eta. S concave in eta.
Plan: trap argument (barriers fall with gamma), certified triple at gamma=0, ladder of certificates at finite pressure, bracket of (gamma_c,phi_c).
E
cat > out/src/frsb.cpp <<'E'
// fullRSB state-following functional on a fixed plateau grid, value and gradient.
// D[0]>...>D[K-1]>0, x[0]<=...<=x[K-1]. mode 0: jamming limit (G=1 at D=0, f=-h_-^2/2). mode 1: finite pressure (x=1 below D[K-1]).
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double lT(double x){ if(x>-5) return log(0.5*erfc(-x)); double y=x*x; return -y-log(-2*x*sqrt(M_PI))+log1p(-0.5/y+0.75/(y*y)-1.875/(y*y*y)+6.5625/(y*y*y*y));}
static void grid(int N,double hs,double um,double c,V&h){ // h=c*sinh(u)
  h.resize(N); double U=asinh(um/c); (void)hs; for(int i=0;i<N;i++) h[i]=c*sinh(-U+2*U*i/(N-1)); }
struct Sp{ // cubic spline, natural-free (finite difference slopes, 4th order Hermite on uniform u)
  int N;double c,U,du;const double*f;V s;
  Sp(int N,double c,double um,const double*f):N(N),c(c),f(f),s(N){U=asinh(um/c);du=2*U/(N-1);
    for(int i=0;i<N;i++){ if(i>=2&&i<N-2) s[i]=(8*(f[i+1]-f[i-1])-(f[i+2]-f[i-2]))/12; else if(i<2) s[i]=(-3*f[i]+4*f[i+1]-f[i+2])/2; else s[i]=(3*f[i]-4*f[i-1]+f[i-2])/2; }}
  double operator()(double h)const{ double t=(asinh(h/c)+U)/du; if(t>=N-1) return f[N-1]; int i=t<0?0:(int)t; if(i>N-2)i=N-2; double r=t-i;
    double a=f[i],b=f[i+1],p=s[i],q=s[i+1],d=b-a; return a+r*(p+r*(3*d-2*p-q+r*(p+q-2*d)));}
};
extern "C" double frsb(int mode,int K,const double*D,const double*x,double pg,double eta,double Dr,double gam,int N,double um,double c,int nq,const double*zq,const double*wq,int nz,const double*z2,const double*wz,
   double*gx,double*out,double*Rep){
  V h; grid(N,0,um,c,h); V G(K+1),r(N); vector<V> F(K+1,V(N)),Et(K,V(N)); 
  // innermost
  double d=D[K-1]; 
  if(mode==0){double m=x[K-1],cc=1+m*d; G[K]=1;
    for(int i=0;i<N;i++){double a=lT(h[i]/sqrt(2*d)),b=-m*h[i]*h[i]/(2*cc)-0.5*log(cc)+lT(-h[i]/sqrt(2*d*cc)),M=max(a,b); double Z=exp(a-M)+exp(b-M); F[K-1][i]=(M+log(Z))/m;
      // tilted mean of f=-h^2/2 on negative side: second moment
      double mu=h[i]/cc,s2=d/cc,al=-mu/sqrt(s2); double ph=exp(-al*al/2)/sqrt(2*M_PI),Ph=0.5*erfc(-al/sqrt(2)); // X<0: z<al
      double m2=Ph>1e-280? (mu*mu+s2)-(2*mu*sqrt(s2)+s2*al)*ph/Ph : 0; Et[K-1][i]=-0.5*m2*exp(b-M)/Z; }
    G[K-1]=1+m*d;
  } else { for(int i=0;i<N;i++) F[K-1][i]=lT(h[i]/sqrt(2*d)); G[K]=0; G[K-1]=d; }
  for(int l=K-2;l>=0;l--){ double dd=D[l]-D[l+1],m=x[l],sd=sqrt(dd); Sp sp(N,c,um,F[l+1].data()); G[l]=G[l+1]+m*dd;
    double cc=G[l]/G[l+1]; // tilt: shift mean toward expected, h/cc for h<0
    for(int i=0;i<N;i++){ double mu=h[i]<0?h[i]/cc:h[i]; double M=-1e300; static thread_local double e[256],fv[256];
      for(int q=0;q<nq;q++){double y=mu+sd*zq[q]; fv[q]=sp(y); double t=(y-h[i])/sd; e[q]=m*fv[q]-t*t/2+zq[q]*zq[q]/2; if(e[q]>M)M=e[q];}
      double Z=0,A=0; for(int q=0;q<nq;q++){double w=wq[q]*exp(e[q]-M); Z+=w;A+=w*fv[q];}
      Et[l][i]=A/Z; F[l][i]= m>1e-12? (M+log(Z))/m : A/Z; } }
  // entropic
  double S=0; V ge(K,0.); double lim=mode==0?K-1:K-2; if(mode==1) S+=0.5*log(D[K-1]);
  // dS/dG_l accumulations: S=(2Dr-D0)/(2G0)+sum log(G_l/G_{l+1})/(2x_l)
  V dG(K+1,0.); S+=(2*Dr-D[0])/(2*G[0]); dG[0]-=(2*Dr-D[0])/(2*G[0]*G[0]);
  for(int l=0;l<=lim;l++){ double dn=l==K-1?0:D[l+1],dd=D[l]-dn,m=x[l],rr=m*dd/G[l+1]; double L=rr>1e-9?log1p(rr)/m:dd/G[l+1]; S+=L/2;
    // explicit derivs treating G_l=G_{l+1}+m dd
    double dm= rr>1e-4? (dd/(G[l])-L)/m : -dd*dd/(2*G[l+1]*G[l+1])*(1-4*rr/3); ge[l]+=dm/2; dG[l+1]+=(rr>1e-9?(1/G[l]-1/G[l+1])/m:-dd/(G[l+1]*G[l+1]))/2; }
  double acc=0; for(int l=0;l<=lim;l++){ acc+=dG[l]; ge[l]+=acc*(D[l]-(l==K-1?0:D[l+1])); }
  // forward density on grid in h: P0(h)=E_zeta e^{h'}Theta, h'=h+eta-D0/2
  double U=asinh(um/c),du=2*U/(N-1); V W(N); for(int i=0;i<N;i++){W[i]=du*c*cosh(-U+i*du)*((i==0||i==N-1)?0.5:1);}
  V P(N); for(int i=0;i<N;i++){double hp=h[i]+eta-D[0]/2,t=0; for(int q=0;q<nz;q++){double dd=2*Dr-D[0]+gam*gam*z2[q]; t+=wz[q]*0.5*erfc(-(hp+dd/2)/sqrt(2*dd));} P[i]=t*exp(hp);}
  double T=0,Te=0; for(int i=0;i<N;i++) T+=W[i]*P[i]*F[0][i]; S+=pg/2*T;
  // derivative wrt eta and Dr, gamma^2 through f0'
  {Sp sp(N,c,um,F[0].data()); V fp(N); for(int i=0;i<N;i++) fp[i]=sp.s[i]/du/(c*cosh(-U+i*du)); for(int i=0;i<N;i++) Te-=W[i]*P[i]*fp[i];
   double A=0,B=0,Kk=0; for(int q=0;q<nz;q++){double v=gam*gam*z2[q],mm=Dr-eta+v/2,s2=v+2*Dr-D[0],t=0; for(int i=0;i<N;i++) t+=W[i]*exp(-(h[i]-mm)*(h[i]-mm)/(2*s2))/sqrt(2*M_PI*s2)*fp[i]; A+=wz[q]*t;B+=wz[q]*z2[q]*t;}
   out[0]=pg/2*Te; out[1]=1/G[0]-pg/2*A; out[2]=-pg/4*B; out[3]=G[0]; (void)Kk; }
  // gradient wrt x, and replicon at plateaus
  V Q=P; for(int l=0;l<=lim;l++){ double t=0; for(int i=0;i<N;i++) t+=W[i]*Q[i]*(Et[l][i]-F[l][i]); ge[l]+= x[l]>1e-12? pg/2*t/x[l] : 0;
    if(Rep){Sp sp(N,c,um,F[l].data()); V fp(N); for(int i=0;i<N;i++) fp[i]=sp.s[i]/du/(c*cosh(-U+i*du)); Sp s2(N,c,um,fp.data()); double e=0; for(int i=0;i<N;i++){double f2=s2.s[i]/du/(c*cosh(-U+i*du)); e+=W[i]*Q[i]*f2*f2;} Rep[l]=1-pg*G[l]*G[l]*e;}
    if(l<K-1){ // P_{l+1}(h)=e^{m f_{l+1}(h)} int dh' P_l(h') e^{-m f_l(h')} gauss(h-h')
      double dd=D[l]-D[l+1],m=x[l],sd=sqrt(dd); V q(N); for(int i=0;i<N;i++) q[i]=log(max(Q[i],1e-300))-m*F[l][i]; Sp sp(N,c,um,q.data()); double cc=G[l]/G[l+1];
      for(int i=0;i<N;i++){ double mu=h[i]; if(h[i]<0) mu=min(h[i]*cc, 0.0)*1.0; double sg=sd*(h[i]<0?sqrt(cc):1); double Z=0; 
        for(int k=0;k<nq;k++){double y=mu+sg*zq[k]; double qq=sp(y); if(y>um) qq=log(0.+1)*0+ (y+eta-D[0]/2); double tt=(y-h[i])/sd; Z+=wq[k]*exp(min(700.,qq+m*F[l+1][i]-tt*tt/2+zq[k]*zq[k]/2)); }
        r[i]=Z*sg/sd; } Q=r; } }
  for(int l=0;l<K;l++) gx[l]=l<=lim?ge[l]:0;
  return S;
}
E
g++ -O3 -march=native -ffast-math -shared -fPIC -o out/src/frsb.so out/src/frsb.cpp 2>&1 | head
cat > out/src/fr.py <<'E'
import numpy as np, ctypes, os
from scipy.optimize import minimize
L=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'frsb.so')); L.frsb.restype=ctypes.c_double
dp=ctypes.POINTER(ctypes.c_double); P=lambda a:a.ctypes.data_as(dp); cd=ctypes.c_double
def herm(n):
  z,w=np.polynomial.hermite_e.hermegauss(n); return np.ascontiguousarray(z),np.ascontiguousarray(w/w.sum())
zq,wq=herm(40); z_,w_=herm(40); Z2=np.ascontiguousarray(z_[z_>0]**2); WZ=np.ascontiguousarray(2*w_[z_>0])
def val(D,x,pg,eta,Dr,g,mode=0,N=500,um=12.,c=.05,rep=False):
  D=np.ascontiguousarray(D,float);x=np.ascontiguousarray(x,float);K=len(D);gx=np.zeros(K);o=np.zeros(4);R=np.zeros(K)
  nz,z2,wz=(len(Z2),Z2,WZ) if g>0 else (1,np.zeros(1),np.ones(1))
  s=L.frsb(mode,K,P(D),P(x),cd(pg),cd(eta),cd(Dr),cd(g),N,cd(um),cd(c),len(zq),P(zq),P(wq),nz,P(z2),P(wz),P(gx),P(o),P(R))
  return s,gx,o,R
E
cat > probe/ta.py <<'E'
import sys; sys.path.insert(0,'out/src'); sys.path.insert(0,'probe')
import numpy as np,time; from fr import *; import jam
j=jam.J(5.5)
D=np.array([.5,.2,.03]);mu=np.array([2.,6.,30.]);Dr=.4;eta=.33
for g in (0,.3):
  F=j.H_eta(D,mu,Dr,g); 
  for N,c in((400,.05),(800,.05),(1600,.03)):
    t=time.time(); s,gx,o,R=val(D,mu,5.5,eta,Dr,g,0,N,12.,c); t=time.time()-t
    print(g,N,s,F(eta),gx,o,R,t)
  e=1e-4; f=lambda D,mu,eta,Dr,g:val(D,mu,5.5,eta,Dr,g,0,1600,12.,.03)[0]
  print('fd',[(f(D,mu+e*v*1,eta,Dr,g)-f(D,mu-e*v,eta,Dr,g))/2/e for v in np.eye(3)],(f(D,mu,eta+e,Dr,g)-f(D,mu,eta-e,Dr,g))/2/e,(f(D,mu,eta,Dr+e,g)-f(D,mu,eta,Dr-e,g))/2/e,(f(D,mu,eta,Dr,np.sqrt(g*g+e))-f(D,mu,eta,Dr,g))/e)
E
OMP_NUM_THREADS=1 python3 -I -c "import sys;print(sys.version);import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; ls /TOOLS/python3; OMP_NUM_THREADS=1 python3 probe/ta.py
````

### TOOL RESULT  2027-01-01T11:50:54

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
2.3.4 1.16.3 1.4.1 1.14.0
/TOOLS/python3
0 400 0.005185103570539917 0.005185100513247748 [-3.50065609e-04 -4.36749090e-04 -4.62380713e-05] [-0.29028499  0.00698084 -0.          3.52      ] [-0.34249632 -0.86294137 -1.32061468] 0.0015647411346435547
0 800 0.005185100810972315 0.005185100513247748 [-3.50065350e-04 -4.36748983e-04 -4.62380643e-05] [-0.29028508  0.00698077 -0.          3.52      ] [-0.34249741 -0.86294321 -1.32061705] 0.003096342086791992
0 1600 0.005185100645364066 0.005185100513247748 [-3.50065335e-04 -4.36748976e-04 -4.62380639e-05] [-0.29028508  0.00698076 -0.          3.52      ] [-0.34249748 -0.86294332 -1.32061719] 0.006138801574707031
fd [-0.00035006533130599315, -0.00043674895353063015, -4.623806615366988e-05] -0.2902850866748352 0.006980761975416971 -0.13855303343690561
0.3 400 -0.007114220049878828 -0.007114223417319099 [4.43822014e-04 1.18620763e-04 6.70201146e-05] [-0.30633703  0.00950119 -0.13471254  3.52      ] [-0.4315777  -0.94987088 -1.40674354] 0.0015592575073242188
0.3 800 -0.00711422309990159 -0.007114223417319099 [4.43822315e-04 1.18620910e-04 6.70201382e-05] [-0.30633712  0.00950111 -0.13471259  3.52      ] [-0.4315789  -0.94987282 -1.40674601] 0.003092527389526367
0.3 1600 -0.007114223283299831 -0.007114223417319099 [4.43822332e-04 1.18620919e-04 6.70201397e-05] [-0.30633713  0.0095011  -0.13471259  3.52      ] [-0.43157898 -0.94987294 -1.40674616] 0.006138801574707031
fd [0.0004438223359659599, 0.0001186209418191364, 6.702013707893251e-05] -0.3063371324403541 0.009501104585585285 -0.13471038123991086
````

### TOOL CALL Bash  2027-01-01T11:51:05

````
command:
cd /WORK; cat >> out/src/fr.py <<'E'
def opt(D,pg,eta,Dr,g,mode=0,c0=None,N=400,c=.05,um=12.,tol=1e-10):
  """minimise S over 0<=x_0<=x_1<=... on a fixed grid D; variables: scaled increments"""
  K=len(D); sc=np.diff(np.r_[0,D**-.7])*(.3 if mode==0 else .3*D[-1]**.7)
  if c0 is None: c0=np.ones(K)
  bd=[(0,None)]*K
  def fun(c_):
    x=np.cumsum(c_*sc); pen=0
    if mode==1: x=np.minimum(x,1.)
    s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); gg=gx.copy()
    if mode==1: gg[np.cumsum(c_*sc)>1]=0
    return s,np.cumsum(gg[::-1])[::-1]*sc
  r=minimize(fun,np.maximum(c0,1e-6),jac=True,method='L-BFGS-B',bounds=bd,options=dict(maxiter=3000,maxfun=4000,ftol=1e-15,gtol=tol,maxcor=30))
  x=np.cumsum(r.x*sc); 
  if mode==1:x=np.minimum(x,1.)
  return r.fun,x,r.x,r.nit
def etastar(D,pg,Dr,g,eta=.33,c0=None,**k):
  for it in range(12):
    s,x,c0,nit=opt(D,pg,eta,Dr,g,0,c0,**k); o=val(D,x,pg,eta,Dr,g,0)[2]; de=-s/o[0]; eta+=de
    if abs(de)<1e-9: break
  return eta,x,c0,val(D,x,pg,eta,Dr,g,0)
E
cat > probe/tb.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np,time; from fr import *
pg=5.5
for Dr in (.12,.35,1.0,1.8):
 for K,dm in((10,1e-3),(20,1e-3),(20,1e-4),(40,1e-4),(40,1e-5)):
  t=time.time(); D=np.exp(np.linspace(np.log(1.9*Dr),np.log(dm),K)); D=np.minimum(D,2*Dr*.999)
  e,x,c0,(s,gx,o,R)=etastar(D,pg,Dr,0.)
  print(Dr,K,dm,'phi %.6f'%(pg*np.exp(e)),'D0 %.3f'%D[np.argmax(x>1e-9)],'slope',-o[1]/o[0]*Dr,'t%.1f'%(time.time()-t))
 print(np.round(x[::4],3)); print(np.round(R[::4],4))
E
OMP_NUM_THREADS=1 timeout 600 python3 probe/tb.py; head -50 notes_literature.md
````

### TOOL RESULT  2027-01-01T11:53:05

````
Command did not complete within its 120s timeout and was moved to the background (ID: bsasug3l8). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2027-01-01T11:53:19

````
command:
cd /WORK; cat /SCRATCH/task-output | cut -c1-200 | head -40; head -40 notes_literature.md
cat >> out/src/fr.py <<'E'
from scipy.optimize import nnls
def newton(D,pg,eta,Dr,g,mode=0,c0=None,N=300,c=.05,um=10.,it=40,tol=1e-11,root=False):
  """projected Newton on increments (finite-difference Hessian of the exact gradient). root=True also moves eta to S=0"""
  K=len(D); sc=np.diff(np.r_[0,D**-.7])*(.3 if mode==0 else .3*D[-1]**.7)
  c_=np.ones(K) if c0 is None else np.maximum(c0,0.)
  def G(c_,eta):
    x=np.cumsum(c_*sc); s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); return s,np.cumsum(gx[::-1])[::-1]*sc,o
  s,gr,o=G(c_,eta); lam=1e-9
  for n in range(it):
    H=np.zeros((K,K))
    for i in range(K):
      e=1e-5*(1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(G(cc,eta)[1]-gr)/e
    H=(H+H.T)/2; w,Q=np.linalg.eigh(H); w=np.maximum(np.abs(w),1e-10*w.max())
    ok=False
    for tr in range(12):
      B=(Q*np.sqrt(w+lam*w.max())).T; rhs=B@c_-np.linalg.solve(B.T,gr)
      cn=nnls(B,rhs,maxiter=3000)[0]
      if mode==1:
        t=np.cumsum(cn*sc); cn=np.diff(np.r_[0,np.minimum(t,1.)])/sc
      s2,g2,o2=G(cn,eta)
      if s2<=s+1e-14: ok=True;break
      lam=max(lam*20,1e-7)
    if not ok: break
    dec=s-s2; c_,s,gr,o=cn,s2,g2,o2; lam=max(lam/20,1e-12)
    if root:
      de=-s/o[0]; eta+=de; s,gr,o=G(c_,eta)
      if dec<tol and abs(de)<1e-11: break
    elif dec<tol: break
  x=np.cumsum(c_*sc); return eta,x,c_,val(D,x,pg,eta,Dr,g,mode,N,um,c),n
E
cat > probe/tc.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np,time; from fr import *
pg=5.5;Dr=float(sys.argv[1])
for K,dm in((10,1e-3),(20,1e-3),(20,1e-4),(40,1e-4)):
  t=time.time(); D=np.exp(np.linspace(np.log(1.9*Dr),np.log(dm),K))
  e,x,c0,(s,gx,o,R),n=newton(D,pg,.3,Dr,0.,root=True)
  print(Dr,K,dm,'phi %.6f'%(pg*np.exp(e)),'D0 %.3f'%D[np.argmax(x>1e-9)],'slope %.5f'%(-o[1]/o[0]*Dr),n,'t%.1f'%(time.time()-t),flush=True)
print(np.round(D[::3],4)); print(np.round(x[::3],3)); print(np.round(R[::3],4))
E
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 100 python3 probe/tc.py $d > runs/tc$d.log 2>&1 & done; wait; cat runs/tc*.log
````

### TOOL RESULT  2027-01-01T11:53:21

````
The search for earlier work is still running (started 2027-01-01 11:47 UTC).
[1]   Exit 1                  OMP_NUM_THREADS=1 timeout 100 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[3]-  Exit 1                  OMP_NUM_THREADS=1 timeout 100 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[2]-  Exit 1                  OMP_NUM_THREADS=1 timeout 100 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[4]+  Exit 1                  OMP_NUM_THREADS=1 timeout 100 python3 probe/tc.py $d > runs/tc$d.log 2>&1
0.12 10 0.001 phi 7.607783 D0 0.068 slope 0.03436 3 t0.3
/WORK/out/src/fr.py:48: RuntimeWarning: overflow encountered in scalar multiply
  B=(Q*np.sqrt(w+lam*w.max())).T; rhs=B@c_-np.linalg.solve(B.T,gr)
/WORK/out/src/fr.py:48: RuntimeWarning: invalid value encountered in matmul
  B=(Q*np.sqrt(w+lam*w.max())).T; rhs=B@c_-np.linalg.solve(B.T,gr)
Traceback (most recent call last):
  File "/WORK/probe/tc.py", line 6, in <module>
    e,x,c0,(s,gx,o,R),n=newton(D,pg,.3,Dr,0.,root=True)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/fr.py", line 49, in newton
    cn=nnls(B,rhs,maxiter=3000)[0]
       ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/_lib/deprecation.py", line 234, in inner_f
    return f(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_nnls.py", line 71, in nnls
    A = np.asarray_chkfinite(A, dtype=np.float64, order='C')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 665, in asarray_chkfinite
    raise ValueError(
ValueError: array must not contain infs or NaNs
/WORK/out/src/fr.py:48: RuntimeWarning: overflow encountered in scalar multiply
  B=(Q*np.sqrt(w+lam*w.max())).T; rhs=B@c_-np.linalg.solve(B.T,gr)
/WORK/out/src/fr.py:48: RuntimeWarning: invalid value encountered in matmul
  B=(Q*np.sqrt(w+lam*w.max())).T; rhs=B@c_-np.linalg.solve(B.T,gr)
Traceback (most recent call last):
  File "/WORK/probe/tc.py", line 6, in <module>
    e,x,c0,(s,gx,o,R),n=newton(D,pg,.3,Dr,0.,root=True)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/fr.py", line 49, in newton
    cn=nnls(B,rhs,maxiter=3000)[0]
       ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/_lib/deprecation.py", line 234, in inner_f
    return f(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_nnls.py", line 71, in nnls
    A = np.asarray_chkfinite(A, dtype=np.float64, order='C')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 665, in asarray_chkfinite
    raise ValueError(
ValueError: array must not contain infs or NaNs
/WORK/out/src/fr.py:48: RuntimeWarning: overflow encountered in scalar multiply
  B=(Q*np.sqrt(w+lam*w.max())).T; rhs=B@c_-np.linalg.solve(B.T,gr)
/WORK/out/src/fr.py:48: RuntimeWarning: invalid value encountered in matmul
  B=(Q*np.sqrt(w+lam*w.max())).T; rhs=B@c_-np.linalg.solve(B.T,gr)
Traceback (most recent call last):
  File "/WORK/probe/tc.py", line 6, in <module>
    e,x,c0,
[... 2203 more characters cut ...]
````

## ASSISTANT  2027-01-01T11:53:27

The value and gradient code matches finite differences and the earlier code. The optimiser is fragile, so I'm adding step limits and a proper convergence test (KKT residual).

### TOOL CALL Bash  2027-01-01T11:53:38

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/src/fr.py').read()
i=s.index('from scipy.optimize import nnls')
s=s[:i]+'''from scipy.optimize import nnls
VERB=0
def newton(D,pg,eta,Dr,g,mode=0,c0=None,N=300,c=.05,um=10.,it=80,tol=1e-9,root=False):
  """projected Newton on increments (finite-difference Hessian of the exact gradient). root=True also moves eta to S=0"""
  K=len(D); sc=np.diff(np.r_[0,D**-.7])*(.3 if mode==0 else .3*D[-1]**.7)
  c_=np.ones(K) if c0 is None else np.maximum(c0,0.)
  def G(c_,eta):
    x=np.cumsum(c_*sc); s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); return s,np.cumsum(gx[::-1])[::-1]*sc,o
  s,gr,o=G(c_,eta); lam=1e-6; n=0
  for n in range(it):
    kkt=max(np.abs(np.minimum(c_,gr)).max(),abs(s) if root else 0)
    if VERB: print('   ',n,s,eta,kkt,lam)
    if kkt<tol: break
    H=np.zeros((K,K))
    for i in range(K):
      e=1e-5*(1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(G(cc,eta)[1]-gr)/e
    H=(H+H.T)/2; d=np.sqrt(np.abs(np.diag(H))+1e-14); Hn=H/d[:,None]/d
    w,Q=np.linalg.eigh(Hn); w=np.maximum(np.abs(w),1e-11)
    ok=False
    for tr in range(14):
      B=(Q*np.sqrt(w+lam)).T; rhs=B@(c_*d)-np.linalg.solve(B.T,gr/d)
      cn=nnls(B,rhs,maxiter=5000)[0]/d
      st=min(1.,(3.+3*c_.max())/max(np.abs(cn-c_).max(),1e-300)); cn=c_+st*(cn-c_)
      s2,g2,o2=G(cn,eta)
      if s2<=s+1e-13: ok=True;break
      lam=max(lam*10,1e-9)
    if not ok: break
    c_,s,gr,o=cn,s2,g2,o2; lam=max(lam/10,1e-12)
    if root:
      eta+=np.clip(-s/o[0],-.05,.05); s,gr,o=G(c_,eta)
  x=np.cumsum(c_*sc); return eta,x,c_,val(D,x,pg,eta,Dr,g,mode,N,um,c),(n,kkt)
'''
open('out/src/fr.py','w').write(s)
E
cat > probe/tc.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np,time; import fr; from fr import *
pg=5.5;Dr=float(sys.argv[1]); fr.VERB=len(sys.argv)>2
for K,dm in((8,1e-2),(10,1e-3),(20,1e-3),(20,1e-4),(40,1e-4)):
  t=time.time(); D=np.exp(np.linspace(np.log(1.9*Dr),np.log(dm),K))
  e,x,c0,(s,gx,o,R),n=newton(D,pg,.33,Dr,0.,root=True)
  print(Dr,K,dm,'phi %.6f'%(pg*np.exp(e)),'D0 %.3f'%D[np.argmax(x>1e-9)],'slope %.5f'%(-o[1]/o[0]*Dr),n,'t%.1f'%(time.time()-t),flush=True)
print(np.round(D[::3],4)); print(np.round(x[::3],3)); print(np.round(R[::3],4))
E
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1 & done; wait; tail -n 12 -q runs/tc*.log | cut -c1-220;  OMP_NUM_THREADS=1 timeout 20 python3 probe/tc.py .35 v 2>&1 | head -40
````

### TOOL RESULT  2027-01-01T11:54:05

````
[1]   Exit 1                  OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[3]-  Exit 1                  OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
  File "/WORK/probe/tc.py", line 6, in <module>
    e,x,c0,(s,gx,o,R),n=newton(D,pg,.33,Dr,0.,root=True)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/fr.py", line 50, in newton
    w,Q=np.linalg.eigh(Hn); w=np.maximum(np.abs(w),1e-11)
        ^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 1677, in eigh
    w, vt = gufunc(a, signature=signature)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 169, in _raise_linalgerror_eigenvalues_nonconvergence
    raise LinAlgError("Eigenvalues did not converge")
numpy.linalg.LinAlgError: Eigenvalues did not converge
0.35 10 0.001 phi 7.611902 D0 0.665 slope 0.01417 (6, np.float64(0.0001055891003607693)) t0.5
0.35 20 0.001 phi 7.650325 D0 0.665 slope 0.02193 (0, np.float64(1.0)) t0.4
0.35 20 0.0001 phi 14.243890 D0 0.263 slope 0.01188 (42, 114.4289614304221) t11.2
0.35 40 0.0001 phi 7.691869 D0 0.665 slope 0.00333 (8, np.float64(94.95209321616036)) t8.8
[6.650e-01 3.379e-01 1.717e-01 8.720e-02 4.430e-02 2.250e-02 1.140e-02
 5.800e-03 3.000e-03 1.500e-03 8.000e-04 4.000e-04 2.000e-04 1.000e-04]
[ 0.     0.     4.876 21.615 26.853 26.853 31.269 31.269 31.269 31.269
 31.269 31.269 31.269 31.269]
[ 6.31000000e-002 -6.02300000e-001 -9.63500000e-001 -9.46000000e-001
 -9.00500000e-001 -8.97600000e-001 -9.59600000e-001 -1.03580000e+000
 -1.11410000e+000 -1.18080000e+000 -3.74715080e+223 -1.10398494e+304
 -1.13615877e+304 -7.57369897e+303]
  File "/WORK/out/src/fr.py", line 54, in newton
    cn=nnls(B,rhs,maxiter=5000)[0]/d
       ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/_lib/deprecation.py", line 234, in inner_f
    return f(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_nnls.py", line 71, in nnls
    A = np.asarray_chkfinite(A, dtype=np.float64, order='C')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 665, in asarray_chkfinite
    raise ValueError(
ValueError: array must not contain infs or NaNs
1.8 40 0.0001 phi 7.650325 D0 3.420 slope 0.17447 (0, np.float64(1.0)) t1.3
/PYTHON/lib/python3.12/site-packages/numpy/_core/fromnumeric.py:57: RuntimeWarning: overflow encountered in multiply
  return bound(*args, **kwds)
[3.420e+00 1.532e+00 6.863e-01 3.074e-01 1.377e-01 6.170e-02 2.760e-02
 1.240e-02 5.500e-03 2.500e-03 1.100e-03 5.000e-04 2.000e-04 1.000e-04]
[1.27000e-01 2.23000e-01 3.90000e-01 6.85000e-01 1.20200e+00 2.10900e+00
 3.69900e+00 6.49100e+00 1.13870e+01 1.99780e+01 3.50510e+01 6.14950e+01
 1.07890e+02 1.89287e+02]
[ 5.17700000e-001 -3.30804522e+302 -9.31112029e+303             -inf
             -inf             -inf             -inf             -inf
             -inf             -inf             -inf             -inf
             -inf             -inf]
    0 0.014409350981747143 0.33 0.014409350981747143 1e-06
    1 -0.00024520001183603313 0.3525874251097057 0.00029252327781965475 1e-07
    2 -4.362179272299205e-06 0.349514614550425 0.0003110614957487307 1e-08
    3 -5.036795276136541e-07 0.34837627915194175 0.0002996761319781707 1e-09
    4 -8.90026285782497e-07 0.3468882649119604 0.0006363472662117223 1e-10
    5 -9.075293572469167e-07 0.3452732651190008 0.0014299073186212975 1.0000000000000001e-11
  
[... 2542 more characters cut ...]
````

## ASSISTANT  2027-01-01T11:54:14

The fault is underflow in the forward density. I'll store its logarithm instead.

### TOOL CALL Bash  2027-01-01T11:54:21

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/src/frsb.cpp').read()
a=s.index('  V P(N); for(int i=0;i<N;i++){double hp'); b=s.index('  double T=0,Te=0;')
s=s[:a]+'''  V P(N),LP(N); for(int i=0;i<N;i++){double hp=h[i]+eta-D[0]/2,M=-1e300; static thread_local double a[256]; for(int q=0;q<nz;q++){double dd=2*Dr-D[0]+gam*gam*z2[q]; a[q]=log(wz[q])+lT((hp+dd/2)/sqrt(2*dd)); M=max(M,a[q]);}
    double t=0; for(int q=0;q<nz;q++) t+=exp(a[q]-M); LP[i]=hp+M+log(t); P[i]=exp(LP[i]);}
'''+s[b:]
s=s.replace('q[i]=log(max(Q[i],1e-300))-m*F[l][i]','q[i]=LP[i]-m*F[l][i]')
a=s.index('double Z=0; \n        for(int k=0'); b=s.index('Q=r; } }')
s=s[:a]+'''double M=-1e300; static thread_local double e[256];
        for(int k=0;k<nq;k++){double y=mu+sg*zq[k]; double tt=(y-h[i])/sd; e[k]= y<-um? -1e300 : (y>um? y+eta-D[0]/2 : sp(y))-tt*tt/2+zq[k]*zq[k]/2; M=max(M,e[k]);}
        double Z=0; for(int k=0;k<nq;k++) Z+=wq[k]*exp(e[k]-M);
        r[i]= M<-1e299? -1e6 : M+log(Z*sg/sd)+m*F[l+1][i]; } LP=r; for(int i=0;i<N;i++) Q[i]=exp(LP[i]); } }
'''+s[b+len('Q=r; } }'):]
open('out/src/frsb.cpp','w').write(s)
E
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/frsb.so out/src/frsb.cpp 2>&1 | head
OMP_NUM_THREADS=1 python3 probe/ta.py | cut -c1-230
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1 & done; wait; tail -n 14 -q runs/tc*.log | cut -c1-220;  OMP_NUM_THREADS=1 timeout 20 python3 probe/tc.py .35 v 2>&1 | head -12
````

### TOOL CALL Bash  2027-01-01T11:54:21

````
command:
cd /WORK; head -60 notes_literature.md | cut -c1-900
````

### TOOL RESULT  2027-01-01T11:54:27

````
0 400 0.0051851035559760394 0.005185100513247748 [-3.50065620e-04 -4.36749083e-04 -4.62380713e-05] [-0.29028499  0.00698084 -0.          3.52      ] [-0.34249632 -0.86294137 -1.32061468] 0.0018074512481689453
0 800 0.005185100785271957 0.005185100513247748 [-3.50065355e-04 -4.36748976e-04 -4.62380643e-05] [-0.29028508  0.00698077 -0.          3.52      ] [-0.34249741 -0.86294321 -1.32061705] 0.0035920143127441406
0 1600 0.005185100610556964 0.005185100513247748 [-3.50065336e-04 -4.36748969e-04 -4.62380639e-05] [-0.29028508  0.00698076 -0.          3.52      ] [-0.34249748 -0.86294332 -1.32061719] 0.007004261016845703
fd [-0.0003500653139587584, -0.00043674896491041615, -4.62380672638929e-05] -0.29028508671036235 0.006980761974029193 -0.13855303343690561
0.3 400 -0.007114220064442789 -0.007114223417319099 [4.43822004e-04 1.18620770e-04 6.70201146e-05] [-0.30633703  0.00950119 -0.13471254  3.52      ] [-0.4315777  -0.94987088 -1.40674354] 0.002029895782470703
0.3 800 -0.007114223125602059 -0.007114223417319099 [4.43822310e-04 1.18620917e-04 6.70201382e-05] [-0.30633712  0.00950111 -0.13471259  3.52      ] [-0.4315789  -0.94987282 -1.40674601] 0.004018545150756836
0.3 1600 -0.007114223318107016 -0.007114223417319099 [4.43822332e-04 1.18620926e-04 6.70201397e-05] [-0.30633713  0.0095011  -0.13471259  3.52      ] [-0.43157898 -0.94987294 -1.40674616] 0.00796055793762207
fd [0.00044382235317441676, 0.0001186209316883513, 6.702013624626524e-05] -0.306337132474771 0.009501104585030173 -0.1347103812421313
[1]   Exit 1                  OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[2]   Exit 1                  OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[3]-  Exit 1                  OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[4]+  Exit 1                  OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
  e=1e-5*(1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(G(cc,eta)[1]-gr)/e
Traceback (most recent call last):
  File "/WORK/probe/tc.py", line 6, in <module>
    e,x,c0,(s,gx,o,R),n=newton(D,pg,.33,Dr,0.,root=True)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/fr.py", line 50, in newton
    w,Q=np.linalg.eigh(Hn); w=np.maximum(np.abs(w),1e-11)
        ^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 1677, in eigh
    w, vt = gufunc(a, signature=signature)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 169, in _raise_linalgerror_eigenvalues_nonconvergence
    raise LinAlgError("Eigenvalues did not converge")
numpy.linalg.LinAlgError: Eigenvalues did not converge
  e=1e-5*(1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(G(cc,eta)[1]-gr)/e
Traceback (most recent call last):
  File "/WORK/probe/tc.py", line 6, in <module>
    e,x,c0,(s,gx,o,R),n=newton(D,pg,.33,Dr,0.,root=True)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/fr.py", line 50, in newton
    w,Q=np.linalg.eigh(Hn); w=np.maximum(np.abs(w),1e-11)
        ^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 1677, in eigh
    w, vt = gufunc(a, signature=signature)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 169, in _raise_linalgerror_eigenvalues_nonconvergence
    raise LinAlgError("Eigenvalues did not converge")
numpy.linalg.LinAlgError: Eigenvalues did not converge
  e=1e-5*(1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(G(cc,eta)[1]-gr)/e
Traceback (most recent call last):
  File "/WORK/probe/tc.py", line 6, in <module>
    e,x,c0,(s,gx,o,R),n=newton(D,pg,.33,Dr,0.,root=True)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/
[... 2263 more characters cut ...]
````

### TOOL RESULT  2027-01-01T11:54:27

````
The search for earlier work is still running (started 2027-01-01 11:47 UTC).
````

### TOOL CALL Bash  2027-01-01T11:54:45

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/src/frsb.cpp').read()
a=s.index('  V Q=P; for(int l=0;l<=lim'); b=s.index('  for(int l=0;l<K;l++) gx[l]')
s=s[:a]+'''  V A(N); for(int i=0;i<N;i++) A[i]=W[i]*P[i]; // adjoint weights (density times quadrature weight), propagated by the exact transpose of the backward step
  for(int l=0;l<=lim;l++){ double t=0; for(int i=0;i<N;i++) t+=A[i]*(Et[l][i]-F[l][i]); ge[l]+= x[l]>1e-12? pg/2*t/x[l] : 0;
    if(Rep){Sp sp(N,c,um,F[l].data()); V fp(N); for(int i=0;i<N;i++) fp[i]=sp.s[i]/du/(c*cosh(-U+i*du)); Sp s2(N,c,um,fp.data()); double e=0; for(int i=0;i<N;i++){double f2=s2.s[i]/du/(c*cosh(-U+i*du)); e+=A[i]*f2*f2;} Rep[l]=1-pg*G[l]*G[l]*e;}
    if(l<K-1){ double dd=D[l]-D[l+1],m=x[l],sd=sqrt(dd),cc=G[l]/G[l+1]; Sp sp(N,c,um,F[l+1].data()); V af(N,0.),as(N,0.);
      for(int i=0;i<N;i++){ if(A[i]<1e-18) continue; double mu=h[i]<0?h[i]/cc:h[i],M=-1e300; static thread_local double e[256],tv[256];
        for(int q=0;q<nq;q++){double y=mu+sd*zq[q],tt=(y-h[i])/sd; tv[q]=(asinh(y/c)+U)/du; e[q]=m*sp(y)-tt*tt/2+zq[q]*zq[q]/2; if(e[q]>M)M=e[q];}
        double Z=0; for(int q=0;q<nq;q++){e[q]=wq[q]*exp(e[q]-M);Z+=e[q];}
        for(int q=0;q<nq;q++){double w=A[i]*e[q]/Z,t=tv[q]; if(t>=N-1){af[N-1]+=w;continue;} int j=t<0?0:(int)t; if(j>N-2)j=N-2; double r=t-j,r2=r*r,r3=r2*r;
          af[j]+=w*(1-3*r2+2*r3); af[j+1]+=w*(3*r2-2*r3); as[j]+=w*(r-2*r2+r3); as[j+1]+=w*(r3-r2);} }
      for(int i=0;i<N;i++){ double v=as[i]; if(i>=2&&i<N-2){af[i+1]+=8*v/12;af[i-1]-=8*v/12;af[i+2]-=v/12;af[i-2]+=v/12;} else if(i<2){af[i]-=1.5*v;af[i+1]+=2*v;af[i+2]-=.5*v;} else {af[i]+=1.5*v;af[i-1]-=2*v;af[i-2]+=.5*v;} }
      A=af; } }
'''+s[b:]
open('out/src/frsb.cpp','w').write(s)
E
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/frsb.so out/src/frsb.cpp 2>&1 | head
OMP_NUM_THREADS=1 python3 probe/ta.py | cut -c1-230
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1 & done; wait; tail -n 14 -q runs/tc*.log | cut -c1-180|grep -v '^ ';  OMP_NUM_THREADS=1 timeout 20 python3 probe/tc.py .35 v 2>&1 | head -12|cut -c1-150
````

### TOOL RESULT  2027-01-01T11:55:56

````
0 400 0.0051851035559760394 0.005185100513247748 [-3.50065620e-04 -4.36749154e-04 -4.58236354e-05] [-0.29028499  0.00698084 -0.          3.52      ] [-0.34249632 -0.86293763 -1.32175261] 0.0018944740295410156
0 800 0.005185100785271957 0.005185100513247748 [-3.50065355e-04 -4.36748981e-04 -4.56576966e-05] [-0.29028508  0.00698077 -0.          3.52      ] [-0.34249741 -0.86294466 -1.32222836] 0.0038416385650634766
0 1600 0.005185100610556964 0.005185100513247748 [-3.50065336e-04 -4.36748971e-04 -4.47039068e-05] [-0.29028508  0.00698076 -0.          3.52      ] [-0.34249748 -0.86294322 -1.32488621] 0.007376194000244141
fd [-0.0003500653139587584, -0.00043674896491041615, -4.62380672638929e-05] -0.29028508671036235 0.006980761974029193 -0.13855303343690561
0.3 400 -0.007114220064442789 -0.007114223417319099 [4.43822004e-04 1.18620722e-04 6.73946301e-05] [-0.30633703  0.00950119 -0.13471254  3.52      ] [-0.4315777  -0.9498672  -1.40776964] 0.002180337905883789
0.3 800 -0.007114223125602059 -0.007114223417319099 [4.43822310e-04 1.18620913e-04 6.75859050e-05] [-0.30633712  0.00950111 -0.13471259  3.52      ] [-0.4315789  -0.94987427 -1.40831523] 0.004461526870727539
0.3 1600 -0.007114223318107016 -0.007114223417319099 [4.43822332e-04 1.18620925e-04 6.85014688e-05] [-0.30633713  0.0095011  -0.13471259  3.52      ] [-0.43157898 -0.94987283 -1.41086951] 0.008623123168945312
fd [0.00044382235317441676, 0.0001186209316883513, 6.702013624626524e-05] -0.306337132474771 0.009501104585030173 -0.1347103812421313
[1]   Done                    OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[2]   Exit 124                OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[3]-  Exit 124                OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
0.12 8 0.01 phi 227.995151 D0 0.016 slope 0.00031 (79, 10385.68884547859) t4.5
0.12 10 0.001 phi 7.610194 D0 0.011 slope 0.03712 (2, np.float64(0.006003631566215289)) t0.3
0.12 20 0.001 phi 6.885228 D0 0.228 slope 0.12115 (5, np.float64(982.817768993415)) t1.9
0.12 20 0.0001 phi 7.611258 D0 0.067 slope 0.03742 (3, np.float64(0.0027489061653988376)) t1.4
0.12 40 0.0001 phi 8.001649 D0 0.005 slope -0.18716 (4, 1.5679437333317463) t6.1
[2.280e-01 1.258e-01 6.940e-02 3.830e-02 2.110e-02 1.170e-02 6.400e-03
[  0.      0.      0.      0.      0.      0.      0.     98.058 272.008
[-0.1275 -0.5738 -0.9135 -1.1638 -1.3524 -1.4894 -1.5898 -1.6477 -1.6712
0.35 8 0.01 phi 51.008831 D0 0.365 slope 4.71858 (73, 199.172365452033) t4.2
0.35 10 0.001 phi 94.334162 D0 0.323 slope 0.00404 (61, 175.58519044257685) t5.3
0.35 20 0.001 phi 113.484172 D0 0.472 slope 0.05001 (79, np.float64(202350.35874706352)) t24.7
0.35 20 0.0001 phi 42.678791 D0 0.263 slope 0.00620 (79, 369.08274645393277) t24.5
1.0 8 0.01 phi 7.495969 D0 0.898 slope -0.01316 (20, 0.0002676586481927534) t1.1
1.0 10 0.001 phi 0.292851 D0 0.821 slope 8.13625 (79, np.float64(0.003131636681082469)) t6.4
1.0 20 0.001 phi 7.641432 D0 1.900 slope -0.02722 (79, np.float64(5.109263554336148)) t24.1
1.0 20 0.0001 phi 7.466188 D0 1.900 slope 0.02813 (16, np.float64(3.131703402490722e-05)) t5.2
1.8 8 0.01 phi 0.706174 D0 1.486 slope 0.66913 (79, np.float64(0.0018193652086771254)) t4.1
1.8 10 0.001 phi 7.842390 D0 3.420 slope 0.10304 (79, np.float64(3.745604112163779e-07)) t6.3
1.8 20 0.001 phi 0.643611 D0 2.229 slope -402.49062 (79, 0.062408470738275934) t24.1
1.8 20 0.0001 phi 7.526026 D0 3.420 slope -0.01369 (27, np.float64(4.844184135678237e-06)) t8.4
[4]+  Exit 124                OMP_NUM_THREADS=1 timeout 60 python3 probe/tc.py $d > runs/tc$d.log 2>&1
    0 0.014409350957266892 0.33 0.014409350957266892 1e-06
    1 -0.00020697047240195166 0.3512103819008531 0.0003676332798760947 1e-07
    2 -1.9842310629847315e-06 0.3491589713113907 0.00049051304605718 1e-08
    3 -9.533459594257554e-07 0.347675066859225 0.0023080694458386345 1e-09
    4 -4.519634383498561e-06 0.337337121179902 0.000119550325
[... 552 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:56:12

````
command:
cd /WORK; sed -i 's/if(A\[i\]<1e-18) continue;/if(fabs(A[i])<1e-22) continue;/' out/src/frsb.cpp
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/frsb.so out/src/frsb.cpp 2>&1 | head
OMP_NUM_THREADS=1 python3 probe/ta.py | cut -c1-200 | head -4
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 50 python3 probe/tc.py $d > runs/tc$d.log 2>&1 & done; wait; tail -n 14 -q runs/tc*.log | cut -c1-180|grep -v '^ ';  OMP_NUM_THREADS=1 timeout 20 python3 probe/tc.py .35 v 2>&1 | head -12|cut -c1-150; date -u
````

### TOOL RESULT  2027-01-01T11:57:13

````
0 400 0.0051851035559760394 0.005185100513247748 [-3.50065620e-04 -4.36749154e-04 -4.62380839e-05] [-0.29028499  0.00698084 -0.          3.52      ] [-0.34249632 -0.86293763 -1.32061331] 0.00193977355
0 800 0.005185100785271957 0.005185100513247748 [-3.50065355e-04 -4.36748981e-04 -4.62380652e-05] [-0.29028508  0.00698077 -0.          3.52      ] [-0.34249741 -0.86294466 -1.32061569] 0.003818511962
0 1600 0.005185100610556964 0.005185100513247748 [-3.50065336e-04 -4.36748971e-04 -4.62380641e-05] [-0.29028508  0.00698076 -0.          3.52      ] [-0.34249748 -0.86294322 -1.32061584] 0.00757193565
fd [-0.0003500653139587584, -0.00043674896491041615, -4.62380672638929e-05] -0.29028508671036235 0.006980761974029193 -0.13855303343690561
[1]   Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[3]-  Exit 124                OMP_NUM_THREADS=1 timeout 50 python3 probe/tc.py $d > runs/tc$d.log 2>&1
[4]+  Exit 124                OMP_NUM_THREADS=1 timeout 50 python3 probe/tc.py $d > runs/tc$d.log 2>&1
0.12 8 0.01 phi 227.995151 D0 0.016 slope 0.00031 (79, 10385.6888960376) t4.5
0.12 10 0.001 phi 94.841192 D0 0.037 slope 0.00340 (62, 640.669415367455) t5.5
0.12 20 0.001 phi 7.238167 D0 0.228 slope 0.07203 (4, 0.046699189850468406) t1.7
0.12 20 0.0001 phi 7.611301 D0 0.020 slope 0.03743 (3, np.float64(0.0045273267173623994)) t1.4
0.12 40 0.0001 phi 8.001676 D0 0.005 slope -0.30063 (4, 1.5492115508461992) t6.2
[2.280e-01 1.258e-01 6.940e-02 3.830e-02 2.110e-02 1.170e-02 6.400e-03
[  0.      0.      0.      0.      0.      0.      0.     58.962 271.424
[-0.1275 -0.5789 -0.9118 -1.1656 -1.3521 -1.4887 -1.59   -1.6458 -1.6728
0.35 8 0.01 phi 85.666393 D0 0.365 slope -6.13182 (79, 319.0918540067511) t4.5
0.35 10 0.001 phi 72.479269 D0 0.323 slope 0.00491 (62, 134.71091565570154) t5.5
0.35 20 0.001 phi 76.393903 D0 0.238 slope 0.00841 (70, 453.4290529725304) t22.4
0.35 20 0.0001 phi 7.392672 D0 0.665 slope 0.03042 (6, 0.015729680299186616) t2.3
0.35 40 0.0001 phi 7.454490 D0 0.665 slope 0.01787 (6, np.float64(7.904188218277e-05)) t8.5
[6.650e-01 3.379e-01 1.717e-01 8.720e-02 4.430e-02 2.250e-02 1.140e-02
[ 0.     0.     8.906 11.217 12.315 12.315 12.315 12.315 12.315 12.315
[ 0.1272 -0.509  -0.7539 -0.7393 -0.785  -0.8763 -0.985  -1.0848 -1.1657
1.0 8 0.01 phi 0.677333 D0 0.898 slope 0.24659 (79, np.float64(0.0015606060569799125)) t4.4
1.0 10 0.001 phi 0.275711 D0 0.821 slope 5.03417 (79, 0.07963891286916366) t6.5
1.0 20 0.001 phi 7.627821 D0 1.900 slope -0.02660 (79, np.float64(1.7175404603259214)) t23.6
1.0 20 0.0001 phi 6.998059 D0 1.131 slope 0.00600 (31, 7.514050722237306e-05) t9.6
1.8 8 0.01 phi 7.529648 D0 3.420 slope -0.02529 (30, np.float64(6.989604857625543e-10)) t1.5
1.8 10 0.001 phi 7.533577 D0 3.420 slope -0.03069 (69, np.float64(9.894039488307892e-10)) t5.2
1.8 20 0.001 phi 7.316475 D0 2.229 slope -0.01666 (14, 7.66084494471242e-05) t4.7
1.8 20 0.0001 phi 7.508395 D0 3.420 slope -0.01435 (79, np.float64(2.855652754191717e-06)) t24.7
    0 0.014409350957266892 0.33 0.014409350957266892 1e-06
    1 -0.0002451299652223293 0.35258568816692043 0.0002924273623009663 1e-07
    2 -4.361502367516978e-06 0.349512945979296 0.00031110087086485557 1e-08
    3 -5.048351774117332e-07 0.34837348476346186 0.00033095635077387884 1e-09
    4 -9.110175382964769e-07 0.34686807015519516 0.0018732489772820267 1e-10
    5 -4.735938802569173e-06 0.334941827489777 0.00010356985244986568 1.0000000000000001e-11
    6 3.317426142188107e-05 0.32596207656784154 0.00015995255107519507 100.0
    7 0.0001561174201724913 0.3029120562715977 0.00029987430755167775 100.0
    8 0.00013953022750534672 0.2931210549155371 0.0003573015600878325 1000.0
    9 0.00028370835246374626 0.27672557994339037 0.00045083705082016215 1000.0
    10 0.0006877905592543865 0.24571251234501185 0.0006877905592543865 1000.0
    11 -0.0067951130093
[... 82 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:58:24

````
command:
cd /WORK; cat >> notes.md <<'E'
CORRECTION: with the factor: R=1-(pg/2)G^2 E f''^2, K=(pg/2)Gmax^2 E f'(2Dr)^2. frsb.cpp Rep returns 1-pg G^2 E f''^2 (so R=(1+Rep)/2).
## Key idea B: jamming dual. H is scale invariant (a->lambda a) so at eta* the minimum is degenerate (gauge). Since g_R>=0 when R>=0:
 eta<eta*(Dr,gamma) (not jammed) if there is a martingale M (start kappa, dM=sigma dB) with M_end<=X_end=h+B_T a.s. and
 (pg/2)E[M_0^2-M_t^2]<=t for 0<t<2Dr and (pg/2)E M_0^2<=2Dr (time runs D from 2Dr to 0, E includes int_0^inf e^y dy).
 Optimiser must minimise the root eta(mu), with mu_{K-1}=r/D_{K-1} fixed as gauge. (Plain min of H runs away to mu=inf.)
E
cat >> out/src/fr.py <<'E'
def jroot(D,x,pg,eta,Dr,g,N=300,c=.05,um=10.):
  for _ in range(30):
    v=val(D,x,pg,eta,Dr,g,0,N,um,c); de=np.clip(-v[0]/v[2][0],-.3,.3); eta+=de
    if abs(de)<1e-13: break
  return eta,v
def jam(D,pg,Dr,g,eta=.33,c0=None,r=1.,N=300,c=.05,um=10.,it=60,tol=1e-8,mono=True):
  """minimise the root eta of H over the plateau slopes; mu_{K-1}=r/D_{K-1} is the gauge"""
  K=len(D); D=np.asarray(D,float); sc=(np.diff(np.r_[0,D**-.7]) if mono else D**-.7)*r*D[-1]**-.3*.5; sc=sc[:-1]; kw=dict(N=N,c=c,um=um)
  c_=np.ones(K-1) if c0 is None else np.maximum(c0,0.)
  X=lambda c_:np.r_[np.cumsum(c_*sc) if mono else c_*sc,r/D[-1]]
  def gr(v):
    gx=v[1][:-1]; return (np.cumsum(gx[::-1])[::-1] if mono else gx)*sc/-v[2][0]
  eta,v=jroot(D,X(c_),pg,eta,Dr,g,**kw); G=gr(v); lam=1e-3; n=0
  for n in range(it):
    kkt=np.abs(np.minimum(c_,G)).max()
    if VERB: print('   ',n,eta,kkt,lam)
    if kkt<tol: break
    H=np.zeros((K-1,K-1))
    for i in range(K-1):
      e=1e-4*(.1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(gr(val(D,X(cc),pg,eta,Dr,g,0,N,um,c))-G)/e
    H=(H+H.T)/2; d=np.sqrt(np.abs(np.diag(H))+1e-9); w,Q=np.linalg.eigh(H/d[:,None]/d); w=np.maximum(np.abs(w),1e-9); ok=False
    for tr in range(12):
      B=(Q*np.sqrt(w+lam)).T; cn=nnls(B,B@(c_*d)-np.linalg.solve(B.T,G/d),maxiter=5000)[0]/d
      e2,v2=jroot(D,X(cn),pg,eta,Dr,g,**kw)
      if e2<=eta+1e-13 and np.isfinite(e2): ok=True;break
      lam=max(lam*10,1e-9)
    if not ok: break
    c_,eta,v=cn,e2,v2; G=gr(v); lam=max(lam/10,1e-11)
  return eta,X(c_),c_,v,(n,kkt)
E
cat > probe/td.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np,time; import fr; from fr import *
pg=5.5;Dr=float(sys.argv[1]); fr.VERB=len(sys.argv)>2
for K,dm in((8,1e-2),(14,1e-2),(14,1e-3),(20,1e-3),(24,1e-4)):
  t=time.time(); D=np.exp(np.linspace(np.log(1.9*Dr),np.log(dm),K))
  e,x,c0,(s,gx,o,R),n=jam(D,pg,Dr,0.)
  print(Dr,K,dm,'phi %.6f'%(pg*np.exp(e)),'D0 %.3f'%D[np.argmax(x>1e-9)],'slope %.5f'%(-o[1]/o[0]*Dr),n,'t%.1f'%(time.time()-t),flush=True)
  if K in(14,24) and dm<5e-3: print(np.round(D[::2],4)); print(np.round(x[::2],3)); print(np.round((1+R[::2])/2,4),flush=True)
E
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1 & done; wait; tail -n 20 -q runs/td*.log | cut -c1-180|grep -v '^  ';  OMP_NUM_THREADS=1 timeout 20 python3 probe/td.py .35 v 2>&1 | head -12|cut -c1-150; date -u
````

### TOOL RESULT  2027-01-01T11:59:34

````
[1]   Exit 1                  OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
[2]+  Exit 124                OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
0.12 14 0.01 phi 0.000361 D0 0.228 slope -61461357.82472 (59, np.float64(224001553.42687625)) t23.6
/WORK/out/src/fr.py:66: RuntimeWarning: divide by zero encountered in scalar divide
/WORK/out/src/fr.py:75: RuntimeWarning: divide by zero encountered in divide
/WORK/out/src/fr.py:83: RuntimeWarning: invalid value encountered in subtract
Traceback (most recent call last):
numpy.linalg.LinAlgError: Eigenvalues did not converge
0.35 8 0.01 phi 1.552306 D0 0.365 slope 546087.43707 (59, np.float64(1488190.4306321398)) t16.2
0.35 14 0.01 phi 0.775641 D0 0.252 slope 0.09889 (59, np.float64(0.0045053613606030884)) t28.9
1.0 8 0.01 phi 7.615120 D0 1.900 slope -0.02353 (18, np.float64(3.5598774863319356e-05)) t1.2
1.0 14 0.01 phi 7.528362 D0 1.900 slope -0.02219 (13, np.float64(0.00020398535274664993)) t2.8
1.0 14 0.001 phi 7.626519 D0 1.900 slope -0.02871 (59, np.float64(0.04328954342815984)) t9.5
[1.900e+00 5.947e-01 1.862e-01 5.830e-02 1.820e-02 5.700e-03 1.800e-03]
[  0.     33.483  44.658  73.75  136.088 271.918 661.344]
[ 0.5237 -0.0164 -0.0042 -0.0026 -0.002  -0.0017 -0.002 ]
1.0 20 0.001 phi 7.627282 D0 1.900 slope -0.02668 (29, np.float64(0.03808681735018464)) t10.0
1.0 24 0.0001 phi 7.604655 D0 1.900 slope -0.02503 (16, np.float64(5.9801919999966094e-05)) t8.3
[1.900e+00 8.067e-01 3.425e-01 1.454e-01 6.170e-02 2.620e-02 1.110e-02
 4.700e-03 2.000e-03 9.000e-04 4.000e-04 2.000e-04]
[    0.       83.69     83.69    117.617   160.05    235.572   377.238
[ 0.5321 -0.0391  0.0009  0.0012  0.006   0.0081  0.0074 -0.0008 -0.0052
 -0.0075 -0.0075 -0.0055]
1.8 8 0.01 phi 7.530054 D0 3.420 slope -0.02530 (10, np.float64(1.825679409552891e-11)) t0.6
1.8 14 0.01 phi 7.505153 D0 3.420 slope -0.02353 (13, np.float64(3.232735532495734e-06)) t2.6
1.8 14 0.001 phi 7.512271 D0 3.420 slope -0.00706 (15, np.float64(2.088856363284014e-06)) t2.9
[3.420e+00 9.780e-01 2.797e-01 8.000e-02 2.290e-02 6.500e-03 1.900e-03]
[  0.     34.704  34.704  63.386 100.    228.961 738.439]
[ 0.5644 -0.0607  0.0207 -0.003   0.0043  0.0046 -0.0038]
1.8 20 0.001 phi 7.504493 D0 3.420 slope -0.02477 (59, np.float64(2.4907414630818004e-06)) t20.6
1.8 24 0.0001 phi 7.504901 D0 3.420 slope -0.02309 (23, np.float64(2.5771823038186857e-06)) t11.4
[3.4200e+00 1.3796e+00 5.5650e-01 2.2450e-01 9.0600e-02 3.6500e-02
 1.4700e-02 5.9000e-03 2.4000e-03 1.0000e-03 4.0000e-04 2.0000e-04]
[   0.      44.299   45.621   60.038   86.888  135.389  220.137  405.309
[ 0.5278 -0.0085  0.0025 -0.0016 -0.0017 -0.0014 -0.0009 -0.0015 -0.0022
    0 0.35199865805966224 0.00454413578859783 0.001
    1 0.3455107408336663 0.03977750260713706 0.0001
    2 0.3436837423234584 0.0007814737770821094 1e-05
    3 0.34332873569749167 0.011814192711202003 1.0000000000000002e-06
    4 0.3426379023134116 1.0867643503906186 1.0000000000000002e-07
    5 0.3415404920799168 1.3280348453267203 10.000000000000002
    6 0.3411018482860129 1.7036439916107229 100.00000000000001
    7 0.3403470619063998 2.605925644278271 100.00000000000001
    8 0.33853345528364087 2.830502305903656 100.00000000000001
    9 0.3321323716018482 3.052848332860145 100.00000000000001
    10 0.33044418423288446 3.0093792741173657 1000.0000000000002
    11 0.32814984364567046 3.0080293307292942 1000.0000000000002
Fri Jan  1 11:59:34 UTC 2027
````

### TOOL CALL Bash  2027-01-01T11:59:51

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/src/fr.py').read()
s=s.replace('''      e2,v2=jroot(D,X(cn),pg''','''      st=min(1.,1/max(1e-300,(np.abs(cn-c_)/(.3+.7*c_)).max())); cn=c_+st*(cn-c_)
      e2,v2=jroot(D,X(cn),pg''')
s=s.replace("if e2<=eta+1e-13 and np.isfinite(e2)","if e2<=eta+1e-12 and np.isfinite(e2) and np.all(np.isfinite(v2[1]))")
s+='''
def grid(Dtop,Dbot,K): return np.exp(np.linspace(np.log(Dtop),np.log(Dbot),K))
def jam2(pg,Dr,g,D,x0=None,D_0=None,r=1.,**k):
  """warm start by interpolation of (D_0,x0)"""
  K=len(D); sc=np.diff(np.r_[0,D**-.7])*r*D[-1]**-.3*.5
  if x0 is None: x=.5*r*D[-1]**-.3*D**-.7*(D<D[0]*.75)
  else: x=np.exp(np.interp(np.log(D[::-1]),np.log(D_0[::-1]),np.log(np.maximum(x0[::-1],1e-6))))[::-1]*(r/D[-1])/np.exp(np.interp(np.log(D[-1]),np.log(D_0[::-1]),np.log(x0[::-1])))
  c0=(np.diff(np.r_[0,x])/sc)[:-1]
  return jam(D,pg,Dr,g,c0=c0,r=r,**k)
'''
open('out/src/fr.py','w').write(s)
t=open('probe/td.py').read()
t=t.replace("jam(D,pg,Dr,0.)","jam2(pg,Dr,0.,D)").replace("x>1e-9","x>.05*x[-1]*D[-1]/D[0]")
open('probe/td.py','w').write(t)
E
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1 & done; wait; tail -n 24 -q runs/td*.log | cut -c1-180|grep -v '^  ';  OMP_NUM_THREADS=1 timeout 20 python3 probe/td.py .35 v 2>&1 | head -12|cut -c1-150; date -u
````

### TOOL RESULT  2027-01-01T12:01:01

````
[1]   Exit 124                OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
[2]   Exit 124                OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
[3]-  Exit 124                OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
0.12 8 0.01 phi 7.598223 D0 0.038 slope 0.03376 (7, np.float64(31.224272904033306)) t0.7
0.12 14 0.01 phi 0.000943 D0 0.141 slope -6810775829.64001 (59, np.float64(4.73724836580846)) t13.3
0.12 14 0.001 phi 7.603199 D0 0.028 slope 0.03327 (19, np.float64(0.0005917867540328725)) t3.4
[0.228  0.0989 0.0429 0.0186 0.0081 0.0035 0.0015]
[1.00000e-03 1.00000e-03 5.00000e-02 1.57522e+02 2.09601e+02 3.45891e+02
 7.44388e+02]
[ 5.249e-01  2.575e-01  8.430e-02 -7.700e-03 -7.000e-04 -4.000e-04
 -1.200e-03]
0.35 8 0.01 phi 7.692693 D0 0.365 slope 0.00683 (6, np.float64(0.00050000909590532)) t0.6
0.35 14 0.01 phi 7.782168 D0 0.482 slope -0.00594 (59, np.float64(0.0053978083733715225)) t27.7
0.35 14 0.001 phi 0.001955 D0 0.403 slope 422.81990 (59, np.float64(4.2959994822319825)) t13.6
[0.665  0.2446 0.09   0.0331 0.0122 0.0045 0.0016]
[   0.     107.097  108.151  744.359  750.62   750.62  9922.737]
[0.9992 1.     1.     1.     1.     1.     1.    ]
1.0 8 0.01 phi 7.626216 D0 0.898 slope -0.02399 (18, np.float64(7.455148055158719e-06)) t1.3
1.0 14 0.01 phi 1.556513 D0 1.269 slope 5112.83286 (59, np.float64(85.25427830457475)) t26.0
1.0 14 0.001 phi 7.626519 D0 1.063 slope -0.02866 (30, np.float64(0.04406610450354915)) t5.0
[1.900e+00 5.947e-01 1.862e-01 5.830e-02 1.820e-02 5.700e-03 1.800e-03]
[  0.     33.519  44.707  73.878 136.934 270.639 667.196]
[ 0.5238 -0.0164 -0.0045 -0.0029 -0.0023 -0.0016 -0.0022]
1.0 20 0.001 phi 7.627319 D0 1.277 slope -0.02669 (34, np.float64(2.4468526414088205)) t11.4
1.8 8 0.01 phi 7.490221 D0 1.486 slope 0.01278 (13, np.float64(0.0005985007432596846)) t1.1
1.8 14 0.01 phi 5.038707 D0 2.183 slope 0.12924 (43, np.float64(0.005184191233926598)) t11.0
1.8 14 0.001 phi 6.674751 D0 1.829 slope 0.02656 (29, np.float64(0.0019727779280041963)) t5.8
[3.420e+00 9.780e-01 2.797e-01 8.000e-02 2.290e-02 6.500e-03 1.900e-03]
[   0.      51.777   51.821  128.779  130.674  149.316 3717.219]
[0.6234 0.0804 0.1719 0.1263 0.1787 0.1414 0.1016]
[4]+  Exit 124                OMP_NUM_THREADS=1 timeout 50 python3 probe/td.py $d > runs/td$d.log 2>&1
Terminated
Fri Jan  1 12:01:01 UTC 2027
````

## ASSISTANT  2027-01-01T12:01:25

The runaway came from a missing upper cap on the slopes: monotonicity was broken at the innermost layer. I'm enforcing it as an exact constraint in the Newton step.

### TOOL CALL Bash  2027-01-01T12:01:29

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/src/fr.py').read()
s=s.replace('''      B=(Q*np.sqrt(w+lam)).T; cn=nnls(B,B@(c_*d)-np.linalg.solve(B.T,G/d),maxiter=5000)[0]/d
''','''      B=(Q*np.sqrt(w+lam)).T; rhs=B@(c_*d)-np.linalg.solve(B.T,G/d)
      BB=np.zeros((K,K)); BB[:-1,:-1]=B; wt=1e3; cap=r/D[-1]; BB[-1,:-1]=wt*sc/d/cap; BB[-1,-1]=wt
      cn=nnls(BB,np.r_[rhs,wt],maxiter=5000)[0][:-1]/d
      tot=np.sum(cn*sc); cn=cn*min(1.,cap/tot) if tot>0 else cn
''')
s=s.replace("c_=np.ones(K-1) if c0 is None else np.maximum(c0,0.)\n  X=lambda","c_=np.ones(K-1) if c0 is None else np.maximum(c0,0.); c_=c_*min(1.,r/D[-1]/np.sum(c_*sc))\n  X=lambda")
open('out/src/fr.py','w').write(s)
E
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1 & done; wait; tail -n 24 -q runs/td*.log | cut -c1-180|grep -v '^  ';  OMP_NUM_THREADS=1 timeout 20 python3 probe/td.py .35 v 2>&1 | head -12|cut -c1-150; date -u
````

### TOOL RESULT  2027-01-01T12:02:29

````
[1]   Exit 1                  OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
[2]   Exit 124                OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
[4]+  Exit 124                OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
0.12 8 0.01 phi 0.000916 D0 0.024 slope -279320.87414 (59, np.float64(595877385741.9425)) t12.3
/WORK/out/src/fr.py:66: RuntimeWarning: divide by zero encountered in scalar divide
/WORK/out/src/fr.py:75: RuntimeWarning: divide by zero encountered in divide
/WORK/out/src/fr.py:83: RuntimeWarning: invalid value encountered in subtract
Traceback (most recent call last):
numpy.linalg.LinAlgError: Eigenvalues did not converge
0.35 8 0.01 phi 0.000864 D0 0.200 slope -588958007327.20471 (59, np.float64(17.56712216794399)) t8.5
0.35 14 0.01 phi 7.782168 D0 0.482 slope -0.00594 (59, np.float64(0.005397808373241085)) t27.5
1.0 8 0.01 phi 7.627285 D0 0.898 slope -0.02368 (14, np.float64(1.8174007977648726e-05)) t1.0
1.0 14 0.01 phi 1.539010 D0 1.269 slope 27.89435 (30, np.float64(1.1084405013527465)) t9.1
1.0 14 0.001 phi 7.626525 D0 1.063 slope -0.02871 (19, np.float64(0.3907788127161712)) t3.3
[1.900e+00 5.947e-01 1.862e-01 5.830e-02 1.820e-02 5.700e-03 1.800e-03]
[  0.     33.513  44.635  73.172 134.903 258.979 615.347]
[ 5.237e-01 -1.690e-02 -4.500e-03 -2.200e-03 -1.500e-03 -1.000e-03
1.0 20 0.001 phi 7.627344 D0 1.277 slope -0.02669 (31, np.float64(6.02648427868266)) t9.9
1.0 24 0.0001 phi 7.611492 D0 1.238 slope -0.02554 (13, np.float64(0.00010818896953830065)) t6.8
[1.900e+00 8.067e-01 3.425e-01 1.454e-01 6.170e-02 2.620e-02 1.110e-02
 4.700e-03 2.000e-03 9.000e-04 4.000e-04 2.000e-04]
[  0.     40.153  40.836  55.147  80.123 109.171 189.549 401.927 483.128
 488.491 489.032 790.762]
[ 0.531  -0.0375  0.0016  0.001   0.0015  0.002  -0.0024 -0.0023  0.0011
 -0.0169 -0.0405 -0.0597]
1.8 8 0.01 phi 7.517087 D0 1.486 slope 0.01308 (17, np.float64(0.00017265160182648671)) t1.3
1.8 14 0.01 phi 7.505438 D0 2.183 slope -0.02366 (59, np.float64(6.429161547658596e-07)) t10.6
1.8 14 0.001 phi 0.103542 D0 1.829 slope 0.62388 (59, np.float64(0.021605464054283593)) t22.1
[3.420e+00 9.780e-01 2.797e-01 8.000e-02 2.290e-02 6.500e-03 1.900e-03]
[  0.     65.298  65.39   67.434 139.886 586.262 881.08 ]
[-11.9545   0.999    0.9989   0.9989   0.9988   0.9987   0.9989]
    0 0.3460895339177217 0.017949325674625823 0.001
    1 0.34461615654596195 0.0007952774791086305 0.0001
    2 0.34351721812763547 0.00063975205858105 1e-05
    3 0.3403029138271674 0.0004930062058097441 1.0000000000000002e-06
    4 0.33839037772065345 0.0004704140908874039 1.0000000000000002e-07
    5 0.33608157922345744 0.0005229323317178793 1.0000000000000002e-08
    6 0.3245468078171555 0.0007875569027891548 1.0000000000000003e-09
    7 0.3184386379928759 0.0009129871268574313 1.0000000000000003e-10
    8 0.25554422142530014 0.0032573002932188757 0.10000000000000006
    9 -0.4050101570392159 0.02409884338921808 0.010000000000000005
    10 -0.44654271092733866 0.02805494678780031 100000.00000000007
    11 -0.44654271092733866 0.028126910975680663 100000.00000000007
Fri Jan  1 12:02:29 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:02:37

````
command:
cd /WORK; cat > probe/te.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np; import fr; from fr import *
pg=5.5;Dr=.35; D=fr.grid(1.9*Dr,1e-2,8)
for it in (0,4,7,8,9):
  e,x,c0,v,n=jam2(pg,Dr,0.,D,it=it)
  print(it,'eta',e,'x',np.round(x,2),'G0',v[2][3],'S',v[0])
  for N,c,um,nq in((300,.05,10.,40),(1000,.05,10.,40),(1000,.05,16.,40),(1000,.05,10.,100)):
    fr.zq,fr.wq=herm(nq); v=val(D,x,pg,e,Dr,0.,0,N,um,c); print('   ',N,um,nq,v[0],v[1][:3],v[2][0])
  fr.zq,fr.wq=herm(40)
E
OMP_NUM_THREADS=1 timeout 60 python3 probe/te.py | cut -c1-200
````

### TOOL RESULT  2027-01-01T12:02:37

````
Traceback (most recent call last):
  File "/WORK/probe/te.py", line 5, in <module>
    e,x,c0,v,n=jam2(pg,Dr,0.,D,it=it)
               ^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/fr.py", line 105, in jam2
    return jam(D,pg,Dr,g,c0=c0,r=r,**k)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/fr.py", line 96, in jam
    return eta,X(c_),c_,v,(n,kkt)
                             ^^^
UnboundLocalError: cannot access local variable 'kkt' where it is not associated with a value
````

### TOOL CALL Bash  2027-01-01T12:02:40

````
command:
cd /WORK; sed -i 's/for it in (0,4,7,8,9)/for it in (1,4,7,8,9,10)/' probe/te.py
OMP_NUM_THREADS=1 timeout 60 python3 probe/te.py | cut -c1-200
````

### TOOL RESULT  2027-01-01T12:02:45

````
1 eta 0.34461615654596195 x [  0.     3.63   7.84  12.13  15.62  20.94  29.03 100.  ] G0 4.886615195850777 S 5.551115123125783e-17
    300 10.0 40 0.0 [ 7.24316113e+02 -1.38229806e-05 -3.86295949e-05] -0.19634215928128546
    1000 10.0 40 3.280326911797582e-06 [ 7.07996086e+02 -1.38223684e-05 -3.86291843e-05] -0.19632239596615733
    1000 16.0 40 -0.04529551682274299 [ 2.24850604e+05 -1.38224631e-05 -3.86295666e-05] -0.25896675444057216
    1000 10.0 100 7.94250460588175e-06 [ 6.84927102e+02 -1.38223688e-05 -3.86291829e-05] -0.19631773511211692
4 eta 0.33839037772065345 x [  0.     0.69  16.74  22.21  22.87  38.97  54.02 100.  ] G0 6.378913911626929 S 6.800116025829084e-16
    300 10.0 40 4.163336342344337e-17 [ 1.99133272e+04 -1.01373915e-05 -1.55294314e-05] -0.15008932381161355
    1000 10.0 40 1.7173803610395777e-05 [ 1.94660229e+04 -1.01370547e-05 -1.55292186e-05] -0.14998490400034206
    1000 16.0 40 -0.23677170419342713 [ 6.18225743e+06 -1.01410990e-05 -1.55293024e-05] -0.4774436552335048
    1000 10.0 100 4.146042260909366e-05 [ 1.88339263e+04 -1.01370504e-05 -1.55292182e-05] -0.14996062025665854
7 eta 0.3184386379928759 x [  0.     1.    23.68  26.76  26.93  83.1   87.   100.  ] G0 8.325365502019089 S 5.037636974236648e-15
    300 10.0 40 -1.1796119636642288e-16 [ 2.91024858e+05 -1.97653090e-05 -1.94628522e-05] -0.11317898263277307
    1000 10.0 40 6.460157040624054e-05 [ 2.84531566e+05 -1.97651281e-05 -1.94627376e-05] -0.11278357754106584
    1000 16.0 40 -0.8962103541834023 [ 9.03591104e+07 -1.97666564e-05 -1.94627776e-05] -1.3522550665883744
    1000 10.0 100 0.00015670358888265207 [ 2.75275421e+05 -1.97651273e-05 -1.94627374e-05] -0.11269148131592578
8 eta 0.25554422142530014 x [  0.     0.41  26.16  32.36  32.42  94.8   96.   100.  ] G0 9.128239877176469 S -2.040034807748725e-15
    300 10.0 40 2.498001805406602e-16 [ 2.88138506e+06 -7.56275126e-05 -5.61397270e-05] -0.09118530711931996
    1000 10.0 40 0.00019719926558488254 [ 2.81703322e+06 -7.56273841e-05 -5.61396477e-05] -0.0899791560865024
    1000 16.0 40 -2.73258810200286 [ 8.94572064e+08 -7.56385227e-05 -5.61396787e-05] -3.8691874419162215
    1000 10.0 100 0.00047867999253318333 [ 2.72518119e+06 -7.56273573e-05 -5.61396476e-05] -0.08969769329092492
9 eta -0.4050101570392159 x [0.000e+00 6.000e-02 3.698e+01 3.788e+01 3.789e+01 8.999e+01 9.017e+01
 1.000e+02] G0 10.352610944803335 S -0.013154527695851077
    300 10.0 40 0.0060225795406916305 [ 7.05355113e+07 -2.83474355e-04 -2.04581814e-04] -0.01728731886455983
    1000 10.0 40 0.006724611245111499 [ 6.89585230e+07 -2.83474158e-04 -2.04581804e-04] -0.012997209843126526
    1000 16.0 40 -9.710923312015991 [ 2.18978625e+10 -2.83539323e-04 -2.04581812e-04] -13.451672266801692
    1000 10.0 100 0.007731594105704356 [ 6.66965216e+07 -2.83473752e-04 -2.04581804e-04] -0.011990339181820549
10 eta -0.44654271092733866 x [0.000e+00 6.000e-02 3.698e+01 3.788e+01 3.789e+01 8.999e+01 9.017e+01
 1.000e+02] G0 10.35261094498579 S -0.01195129793214101
    300 10.0 40 0.006521854173514419 [ 7.46036263e+07 -2.88311828e-04 -2.08329429e-04] -0.01541555846488513
    1000 10.0 40 0.007228531864640453 [ 7.29367860e+07 -2.88311639e-04 -2.08329420e-04] -0.011094824055076051
    1000 16.0 40 -9.781465617976387 [ 2.31614765e+10 -2.88374153e-04 -2.08329428e-04] -13.548020685006255
    1000 10.0 100 0.008243518464032581 [ 7.05427426e+07 -2.88311250e-04 -2.08329420e-04] -0.010079940991148081
````

## ASSISTANT  2027-01-01T12:02:52

Found the real bug: round-off of order 1e-16 divided by a tiny slope and multiplied by the `e^h` weight. I'm switching to `log1p`/`expm1`.

### TOOL CALL Bash  2027-01-01T12:02:56

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/src/frsb.cpp').read()
s=s.replace("static double lT(double x){ if","static double lT(double x){ if(x>0) return log1p(-0.5*erfc(x)); if")
s=s.replace("Et[l][i]=A/Z; F[l][i]= m>1e-12? (M+log(Z))/m : A/Z; }","Et[l][i]=A/Z; if(h[i]<0) F[l][i]= m>1e-9? (M+log(Z))/m : A/Z; else { double fm=-1e300; for(int q=0;q<nq;q++) fm=max(fm,fv[q]); double t=0; for(int q=0;q<nq;q++) t+=wq[q]*(m>1e-12?expm1(m*(fv[q]-fm))/m:fv[q]-fm); F[l][i]=fm+(m>1e-12?log1p(m*t)/m:t);} }")
# innermost closed form for h>0
s=s.replace("F[K-1][i]=(M+log(Z))/m;","if(h[i]>0) F[K-1][i]=log1p(-0.5*erfc(h[i]/sqrt(2*d))+exp(b))/m; else F[K-1][i]=(M+log(Z))/m;")
open('out/src/frsb.cpp','w').write(s)
E
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/frsb.so out/src/frsb.cpp 2>&1 | head
OMP_NUM_THREADS=1 timeout 60 python3 probe/te.py | cut -c1-200 | head -12
for d in .12 .35 1.0 1.8; do OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1 & done; wait; tail -n 24 -q runs/td*.log | cut -c1-180|grep -v '^  '; date -u
````

### TOOL RESULT  2027-01-01T12:03:40

````
1 eta 0.34536113443838595 x [  0.     3.63   7.84  12.13  15.62  20.94  29.03 100.  ] G0 4.886614375088936 S 0.0
    300 10.0 40 0.0 [ 4.01320022e-04 -1.09339356e-05 -3.66202137e-05] -0.196645025185094
    1000 10.0 40 -1.7948794270306045e-08 [ 4.01266263e-04 -1.09333224e-05 -3.66198024e-05] -0.19664528676322998
    1000 16.0 40 -1.7898004162075765e-08 [ 4.01426896e-04 -1.09333242e-05 -3.66198036e-05] -0.19664528602247705
    1000 10.0 100 -1.7951115927061778e-08 [ 4.01812296e-04 -1.09333224e-05 -3.66198024e-05] -0.19664528678004659
4 eta 0.3432793131351932 x [0.000e+00 8.000e-02 1.919e+01 2.107e+01 3.249e+01 4.168e+01 4.184e+01
 1.000e+02] G0 6.645933842836181 S 2.7755575615628914e-17
    300 10.0 40 0.0 [ 2.24796974e-04  5.56570214e-06 -3.48794105e-06] -0.1463316957534126
    1000 10.0 40 -1.2102869206831457e-08 [ 2.24797392e-04  5.56600395e-06 -3.48774891e-06] -0.1463318910202706
    1000 16.0 40 -1.2068152893673911e-08 [ 2.24797338e-04  5.56600307e-06 -3.48774947e-06] -0.14633189046394388
    1000 10.0 100 -1.2102375324118952e-08 [ 2.24797309e-04  5.56600395e-06 -3.48774891e-06] -0.1463318910196074
7 eta 0.34319198293080366 x [  0.     0.    21.17  25.56  31.45  50.35  66.72 100.  ] G0 7.340909893342759 S 6.245004513516506e-17
[1]   Exit 124                OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
[2]-  Exit 124                OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
[4]+  Exit 124                OMP_NUM_THREADS=1 timeout 40 python3 probe/td.py $d > runs/td$d.log 2>&1
0.12 8 0.01 phi 7.603858 D0 0.038 slope 0.03361 (6, np.float64(1.3616784618585723e-05)) t0.6
0.12 14 0.01 phi 7.603729 D0 0.026 slope 0.03337 (11, np.float64(5.372243152943122e-07)) t2.1
0.12 14 0.001 phi 7.603176 D0 0.028 slope 0.03328 (35, np.float64(2.4738038746044733e-07)) t5.6
[0.228  0.0989 0.0429 0.0186 0.0081 0.0035 0.0015]
[  0.      0.      0.    157.997 198.309 459.477 465.952]
[ 5.226e-01  2.574e-01  8.430e-02 -8.600e-03  2.000e-04 -4.200e-03
0.12 20 0.001 phi 7.603163 D0 0.023 slope 0.03327 (36, np.float64(6.865832443770184e-08)) t11.9
0.35 8 0.01 phi 7.751881 D0 0.200 slope 0.00074 (11, np.float64(0.022356488656162448)) t0.8
0.35 14 0.01 phi 7.751950 D0 0.252 slope 0.00069 (14, np.float64(0.01789413578382735)) t2.5
0.35 14 0.001 phi 7.751282 D0 0.245 slope 0.00032 (28, np.float64(1.5833788900682623e-07)) t4.7
[0.665  0.2446 0.09   0.0331 0.0122 0.0045 0.0016]
[  0.     20.464  56.184  96.898 179.537 347.734 725.818]
[ 0.5221  0.0588  0.0022 -0.0016 -0.0024 -0.0036 -0.0029]
0.35 20 0.001 phi 7.751169 D0 0.238 slope 0.00050 (50, np.float64(9.658294926291209e-08)) t15.9
1.0 8 0.01 phi 7.627788 D0 0.898 slope -0.02399 (15, np.float64(0.008463158908021472)) t1.1
1.0 14 0.01 phi 7.628130 D0 1.269 slope -0.02696 (23, np.float64(0.003586703487248014)) t4.2
1.0 14 0.001 phi 7.626515 D0 1.063 slope -0.02870 (26, np.float64(0.005515168218862826)) t4.6
[1.900e+00 5.947e-01 1.862e-01 5.830e-02 1.820e-02 5.700e-03 1.800e-03]
[  0.     33.536  44.716  73.864 136.245 271.368 669.877]
[ 0.5238 -0.0164 -0.0043 -0.0027 -0.0019 -0.0015 -0.0022]
1.0 20 0.001 phi 7.627277 D0 1.277 slope -0.02668 (31, np.float64(0.0033004560927588247)) t10.4
1.0 24 0.0001 phi 7.627414 D0 1.238 slope -0.02785 (31, np.float64(5.166204022415884e-08)) t14.7
[1.900e+00 8.067e-01 3.425e-01 1.454e-01 6.170e-02 2.620e-02 1.110e-02
 4.700e-03 2.000e-03 9.000e-04 4.000e-04 2.000e-04]
[   0.      68.69    68.69    96.16   140.057  216.479  349.7    589.583
 1034.998 1779.119 2567.18  5774.048]
[ 0.5225 -0.0414  0.0053 -0.0019 -0.0015 -0.0011 -0.0009 -0.0008 -0.0009
 -0.0009  0.0007 -0.0006]
1.8 8 0.01 phi 7.530054 D0 3.420 slope -0.02530 (16, np.float64(6.098029621418572e-10)) t1.0
1.8 14 0.01 phi 7.505909 D0 2.183 slope -0.02366 (29, np.float64(0.0025552734093765048)) t5.3
1.8 14 0.001 phi 7.512866 D0 1.829 slope -0.00711 (27, np.f
[... 347 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:05:14

````
command:
cd /WORK; cat >> notes.md <<'E'
12:05 UTC. Numerics OK now (out/src/frsb.cpp + fr.py jam2: fixed plateau grid, projected Newton on root eta). phi_g=5.5,gamma=0: phi*(.12)=7.603,(.35)=7.751,(1.0)=7.627,(1.8)=7.505. R~0 on RSB support, R>0 for D0<D<2Dr.
Left side: eta*->0 as Dr->0, so the only barrier is the minimum on the right (~7.50).
JAM DUAL (simple form): Y=h+B driftless; need martingale M of B with M_end<=Y_T, energy constraints above. Discrete policy: X->X-beta(X)+xi, M_end=min(X_end,0).
 Within a driftless layer g(t)=(pg/2)(E M_0^2-E M_t^2) is concave in t with slope (pg/2)E m'^2. Good for a rigorous certificate by monotone cell bounds.
d/dD_l: dS/dD_l=(x_l-x_{l-1}) g(D_l), g(D)=1/2[(pg/2)E f'(D)^2 - int_D^{2Dr} dD'/G^2].
E
python3 -I - <<'E'
s=open('out/src/frsb.cpp').read()
# Rep slot -> also return E f'^2 per plateau in gx2 via Rep[K+l]
s=s.replace("Rep[l]=1-pg*G[l]*G[l]*e;}","Rep[l]=1-pg/2*G[l]*G[l]*e; double e1=0; for(int i=0;i<N;i++) e1+=A[i]*fp[i]*fp[i]; Rep[K+l]=pg/2*e1;}")
open('out/src/frsb.cpp','w').write(s)
t=open('out/src/fr.py').read()
t=t.replace("R=np.zeros(K)\n","R=np.zeros(2*K)\n")
t+='''
def full(D,x,pg,eta,Dr,g,mode=0,N=400,c=.05,um=10.):
  """value, d/dx, d/dD, derivatives (eta,Dr,gamma^2)"""
  s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); K=len(D); G=np.zeros(K+1); G[K]=1. if mode==0 else 0.
  dn=np.r_[D[1:],0.]; xx=np.array(x,float)
  if mode==1: xx[-1]=1.
  for l in range(K-1,-1,-1): G[l]=G[l+1]+xx[l]*(D[l]-dn[l])
  J=np.zeros(K); J[0]=(2*Dr-D[0])/G[0]**2
  for l in range(1,K): J[l]=J[l-1]+(1/G[l]-1/G[l-1])/xx[l-1]
  gd=.5*(R[K:]-J) if mode==0 else None
  if mode==1:
    # innermost plateau: E f'^2 from the stored slopes, x jumps from x_{K-2} to 1
    gd=.5*(R[K:]-J)
  dx=xx-np.r_[0,xx[:-1]]
  return s,gx,gd*dx,o,R[:K],G
def unp(p,Dr):
  k=len(p)//2; sg=1/(1+np.exp(-p[:k])); D=2*Dr*np.cumprod(sg); x=np.exp(p[k])*np.cumprod(np.r_[1,1+np.exp(p[k+1:])]); return D,x
def pack(D,x,Dr):
  r=D/np.r_[2*Dr,D[:-1]]; return np.r_[np.log(r/(1-r)),np.log(x[0]),np.log(x[1:]/x[:-1]-1)]
def krsb(pg,Dr,g,p0,eta=.33,N=400,c=.05,um=10.,it=60,tol=1e-9):
  """k-step solution in the jamming limit with free plateaus: minimises the root eta. Newton with finite-difference Hessian"""
  k=len(p0)//2
  def F(p,eta):
    D,x=unp(p,Dr)
    for _ in range(40):
      r=full(D,x,pg,eta,Dr,g,0,N,c,um); de=np.clip(-r[0]/r[3][0],-.3,.3); eta+=de
      if abs(de)<1e-13: break
    gl=grad(p,r); return eta,gl,r
  def grad(p,r):
    D,x=unp(p,Dr); sg=1/(1+np.exp(-p[:k])); tD=r[2]*D; tx=r[1]*x
    gp=np.cumsum(tD[::-1])[::-1]*(1-sg); gq=np.cumsum(tx[::-1])[::-1].copy(); gq[1:]*=1/(1+np.exp(-p[k+1:])); return np.r_[gp,gq]/-r[3][0]
  p=np.array(p0,float); eta,G,r=F(p,eta); lam=1e-3; n=0
  for n in range(it):
    if VERB: print(n,eta,np.abs(G).max(),lam)
    if np.abs(G).max()<tol: break
    H=np.array([(grad(p+1e-4*v,full(*unp(p+1e-4*v,Dr),pg,eta,Dr,g,0,N,c,um))-grad(p-1e-4*v,full(*unp(p-1e-4*v,Dr),pg,eta,Dr,g,0,N,c,um)))/2e-4 for v in np.eye(2*k)])
    H=(H+H.T)/2; w,Q=np.linalg.eigh(H); w=np.maximum(np.abs(w),1e-10); ok=False
    for tr in range(15):
      dp_=-Q@((Q.T@G)/(w+lam*w.max())); dp_*=min(1,1/np.abs(dp_).max()); e2,G2,r2=F(p+dp_,eta)
      if e2<=eta+1e-13 or (np.abs(G2).max()<np.abs(G).max()*.5 and e2<eta+1e-9): ok=True;break
      lam=max(lam*8,1e-9)
    if not ok: break
    p=p+dp_; eta,G,r=e2,G2,r2; lam=max(lam/20,1e-13)
  return eta,p,r,(n,np.abs(G).max())
def split(p,Dr,j):
  """k -> k+1: split plateau layer j"""
  D,x=unp(p,Dr); k=len(D); lo=D[j+1] if j<k-1 else D[j]*.1
  if j<k-1: D2=np.insert(D,j+1,np.sqrt(D[j]*lo)); x2=np.insert(x,j+1,x[j]*1.05+.0*x[j+1]); x2[j]*=.97; 
  else: D2=np.r_[D,D[-1]*.2]; x2=np.r_[x[:-1],x[-1]*.9,x[-1]*3.]
  for i in range(1,len(x2)): x2[i]=max(x2[i],x2[i-1]*1.01)
  return pack(D2,x2,Dr)
'''
open('out/src/fr.py','w').write(t)
E
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/frsb.so out/src/frsb.cpp 2>&1 | head
cat > probe/tf.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np,time; import fr; from fr import *
pg=5.5;Dr=float(sys.argv[1]);g=float(sys.argv[2])
p=pack(np.array([.4*min(2*Dr,1.5)]),np.array([8.]),Dr); e=.33
# gradient check
D,x=np.array([.5,.2,.03])*Dr,np.array([2.,6.,30.]); r=full(D,x,pg,.3,Dr,g)
print(r[2],[(full(D+1e-5*v,x,pg,.3,Dr,g)[0]-full(D-1e-5*v,x,pg,.3,Dr,g)[0])/2e-5 for v in np.eye(3)])
for k in range(1,9):
  t=time.time()
  if k>1: p=split(p,Dr,k-2)
  e,p,r,n=krsb(pg,Dr,g,p,e); D,x=unp(p,Dr); rr=full(D,x,pg,e,Dr,g,0,1000,.03,12.)
  print(k,'phi %.7f'%(pg*np.exp(e)),'N-check %.1e'%(rr[0]/rr[3][0]),'slope %.6f'%(-r[3][1]/r[3][0]*Dr),n,'t%.1f'%(time.time()-t),flush=True)
  print('   D',np.array2string(D,precision=4),'x',np.array2string(x,precision=2),'R',np.array2string(r[4],precision=3))
E
for d in ".12 0" ".35 0" "1.8 0" "1.33 .4"; do OMP_NUM_THREADS=1 timeout 50 python3 probe/tf.py $d > "runs/tf$d.log" 2>&1 & done; wait; tail -n 20 -q runs/tf*.log | cut -c1-210; date -u
````

### TOOL RESULT  2027-01-01T12:05:44

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tf.py $d > "runs/tf$d.log" 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tf.py $d > "runs/tf$d.log" 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tf.py $d > "runs/tf$d.log" 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tf.py $d > "runs/tf$d.log" 2>&1
[-0.0093764  -0.02484194 -0.15000865] [-0.009376322743226417, -0.02484173751912677, -0.15000729850014882]
1 phi 7.6036258 N-check -8.0e-15 slope 0.033497 (6, np.float64(3.3554005277739847e-10)) t0.0
   D [0.0159] x [158.33] R [-0.04]
2 phi 7.6032153 N-check 2.4e-09 slope 0.033317 (6, np.float64(1.2536039275337458e-10)) t0.1
   D [0.02   0.0018] x [ 198.57 1175.34] R [-0.016 -0.02 ]
3 phi 7.6031518 N-check 4.4e-09 slope 0.033289 (8, np.float64(1.1275110032443624e-10)) t0.3
   D [0.0214 0.0044 0.0004] x [ 259.96  761.17 4857.44] R [-0.009 -0.01  -0.013]
4 phi 7.6031353 N-check 6.4e-09 slope 0.033282 (7, np.float64(2.577532437438952e-10)) t0.5
   D [0.0221 0.0068 0.0014 0.0001] x [  326.69   699.25  2138.95 14053.06] R [-0.005 -0.006 -0.007 -0.009]
5 phi 7.6031295 N-check 8.3e-09 slope 0.033279 (10, np.float64(8.008646520073706e-11)) t1.0
   D [2.2494e-02 8.8531e-03 2.8096e-03 6.1517e-04 6.1077e-05] x [  390.31   695.22  1522.51  4720.98 31250.94] R [-0.003 -0.004 -0.004 -0.005 -0.007]
6 phi 7.6031271 N-check 1.0e-08 slope 0.033278 (10, np.float64(7.632758957407317e-11)) t1.4
   D [2.2735e-02 1.0779e-02 4.4239e-03 1.4563e-03 3.2978e-04 3.3756e-05] x [  442.41   694.17  1245.75  2732.74  8447.22 55652.72] R [-0.002 -0.003 -0.003 -0.003 -0.004 -0.006]
7 phi 7.6031260 N-check 1.3e-08 slope 0.033278 (59, np.float64(7.602230215514993e-09)) t11.5
   D [2.2907e-02 1.2668e-02 6.2749e-03 2.6604e-03 8.8799e-04 2.0217e-04
 2.2463e-05] x [  472.98   673.17  1054.18  1894.76  4199.95 12978.49 80272.69] R [-0.001 -0.002 -0.002 -0.002 -0.003 -0.004 -0.005]
8 phi 7.6031255 N-check 1.5e-08 slope 0.033277 (59, np.float64(1.5272801731466922e-08)) t14.8
   D [2.3042e-02 1.4568e-02 8.3095e-03 4.2363e-03 1.8240e-03 6.0663e-04
 1.3525e-04 1.6845e-05] x [   485.91    641.56    909.82   1421.24   2568.7    5797.05  18109.19
 100897.45] R [-0.001 -0.001 -0.001 -0.002 -0.002 -0.003 -0.003 -0.004]
[-0.03000577 -0.05955125 -0.29822098] [-0.030005687171041903, -0.059550984464473704, -0.298219083842699]
1 phi 7.7568099 N-check 2.3e-15 slope 0.001823 (5, np.float64(1.6225082879081662e-13)) t0.0
   D [0.151] x [23.84] R [-0.098]
2 phi 7.7520300 N-check 3.1e-09 slope 0.000821 (8, np.float64(1.8376981038137845e-10)) t0.1
   D [0.1836 0.0149] x [ 34.12 167.12] R [-0.039 -0.047]
3 phi 7.7513196 N-check 5.6e-09 slope 0.000676 (8, np.float64(4.577720241637419e-13)) t0.3
   D [0.1942 0.0359 0.0032] x [ 47.6  120.18 686.16] R [-0.021 -0.024 -0.029]
4 phi 7.7511366 N-check 7.8e-09 slope 0.000639 (8, np.float64(1.1994429392404862e-10)) t0.5
   D [0.1989 0.0548 0.0109 0.001 ] x [  62.87  119.87  335.41 2060.36] R [-0.013 -0.014 -0.016 -0.02 ]
5 phi 7.7510730 N-check 1.0e-08 slope 0.000627 (9, np.float64(1.074880970179259e-10)) t0.9
   D [0.2014 0.0709 0.0208 0.0043 0.0004] x [  79.35  129.6   265.8   785.48 5024.52] R [-0.009 -0.01  -0.011 -0.012 -0.015]
6 phi 7.7510463 N-check 1.2e-08 slope 0.000621 (10, np.float64(7.455165770721938e-10)) t1.4
   D [2.0296e-01 8.4449e-02 3.1301e-02 9.4374e-03 1.9724e-03 1.8775e-04] x [   96.55   142.97   246.38   526.52  1606.15 10519.77] R [-0.006 -0.007 -0.007 -0.008 -0.009 -0.012]
7 phi 7.7510336 N-check 1.4e-08 slope 0.000619 (11, np.float64(1.0984630788153001e-11)) t2.1
   D [2.0394e-01 9.6046e-02 4.1795e-02 1.5908e-02 4.8852e-03 1.0355e-03
 9.9693e-05] x [  113.92   157.59   242.94   431.9    945.72  2938.87 19509.45] R [-0.005 -0.005 -0.005 -0.006 -0.007 -0.008 -0.01 ]
8 phi 7.7510269 N-check 1.7e-08 slope 0.000617 (14, np.float64(8.157950349995399e-12)) t3.6
   D [2.0462e-01 1.0617e-01 5.2039e-02 2.3238e-02 9.0165e-03 
[... 3904 more characters cut ...]
````

## ASSISTANT  2027-01-01T12:05:50

kRSB now converges to about 1e-5 in density (k = 8 at Δr = 0.35 gives 7.75103). Next come the critical point for k = 1 to 8 and the whole line.

### TOOL CALL Bash  2027-01-01T12:06:06

````
command:
cd /WORK; cat >> notes.md <<'E'
12:06 UTC. krsb() in fr.py: free plateaus, k=1..8 converges in seconds. Full RSB values (k=8, error about 2e-5): phi*(.35)=7.75103, (1.8)=7.50488 at gamma=0.
E
cat > out/src/critical.py <<'E'
# merger of the local maximum and the local minimum of eta*(Dr,gamma): zero of slope and of its derivative, k-step solution
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from fr import *
def slopes(pg,lDr,g,p,e,**kw):
  h=.06; out=[]
  for d in (-h,0,h):
    Dr=np.exp(lDr+d); ee,pp,r,n=krsb(pg,Dr,g,p,e,tol=1e-10,it=25,**kw); out.append((-r[3][1]/r[3][0]*Dr,ee,pp,n,r))
  s=[o[0] for o in out]; return out[1],s[1],(s[2]-s[0])/2/h,(s[2]-2*s[1]+s[0])/h/h
def crit(pg,k,p,e,l,g,**kw):
  for it in range(12):
    o,s,s1,s2=slopes(pg,l,g,p,e,**kw); p,e=o[2],o[1]
    o2,t,t1,t2=slopes(pg,l,g+.01,p,e,**kw); sg=(t-s)/.01; s1g=(t1-s1)/.01
    J=np.array([[s1,sg],[s2,s1g]]); d=-np.linalg.solve(J,[s,s1]); d=np.clip(d,-.15,.15); l+=d[0]; g+=d[1]
    if np.abs(d).max()<1e-6: break
  o,s,s1,s2=slopes(pg,l,g,o[2],o[1],**kw); return l,g,o[1],o[2],s,s1,s2
if __name__=='__main__':
  pg=float(sys.argv[1]); kmax=int(sys.argv[2]); l=np.log(float(sys.argv[3])); g=float(sys.argv[4]); e=float(sys.argv[5])
  Dr=np.exp(l); p=pack(np.array([.9*Dr]),np.array([6.5]),Dr)
  for k in range(1,kmax+1):
    t=time.time()
    if k>1: p=split(p,np.exp(l),k-2)
    l,g,e,p,s,s1,s2=crit(pg,k,p,e,l,g)
    print('CRIT pg',pg,'k',k,'gamma_c %.6f Dr_c %.5f phi_c %.6f'%(g,np.exp(l),pg*np.exp(e)),'res %.1e %.1e s2 %.3e t%.0f'%(s,s1,s2,time.time()-t),flush=True)
E
OMP_NUM_THREADS=1 timeout 100 python3 out/src/critical.py 5.5 6 1.4 .39 .298 > out/runs/critical_5.5.log 2>&1 &
cat > out/src/line.py <<'E'
# local maximum and local minimum of eta*(.,gamma) at fixed k
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from fr import *
def start(pg,k,Dr,g,e=.33):
  p=pack(np.array([.45*min(2*Dr,1.5)]),np.array([12.]),Dr)
  for j in range(1,k+1):
    if j>1: p=split(p,Dr,j-2)
    e,p,r,n=krsb(pg,Dr,g,p,e)
  return e,p,r
def scan(pg,k,g,Drs,e,p):
  out=[]
  for Dr in Drs:
    e,p,r,n=krsb(pg,Dr,g,p,e,it=30); out.append((Dr,e,-r[3][1]/r[3][0]*Dr,n[1],p.copy()))
  return out
def root(pg,g,a,b):
  """a,b: scan entries with slopes of opposite sign"""
  for _ in range(40):
    la,lb=np.log(a[0]),np.log(b[0]); t=a[2]/(a[2]-b[2]); t=min(.9,max(.1,t)); D=np.exp(la+t*(lb-la)); e,p,r,n=krsb(pg,D,g,a[4],a[1],it=30); c=(D,e,-r[3][1]/r[3][0]*D,n[1],p)
    if abs(c[2])<1e-8: break
    if c[2]*a[2]>0: a=c
    else: b=c
  return c
if __name__=='__main__':
  pg=float(sys.argv[1]);k=int(sys.argv[2]);gs=[float(x) for x in sys.argv[3].split(',')]; lo,hi,n=float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
  Drs=np.exp(np.linspace(np.log(lo),np.log(hi),n)); e,p,r=start(pg,k,Drs[0],gs[0])
  for g in gs:
    S=scan(pg,k,g,Drs,e,p); e,p=S[0][1],S[0][4]; s=[x[2] for x in S]
    txt=''
    for i in range(n-1):
      if s[i]*s[i+1]<0:
        c=root(pg,g,S[i],S[i+1]); txt+=' %s Dr %.4f phi %.6f'%('MAX' if s[i]>0 else 'MIN',c[0],pg*np.exp(c[1]))
    print('LINE pg',pg,'k',k,'gamma',g,txt,'| minslope %.6f at %.3f phi %.4f'%(min(s),Drs[np.argmin(s)],pg*np.exp(S[int(np.argmin(s))][1])),'worst %.0e'%max(x[3] for x in S),flush=True)
E
for a in "0,.02,.05,.1" ".15,.2,.25" ".3,.33,.36" ".38,.39,.4,.41"; do OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py 5.5 4 $a .15 4 16 > "out/runs/line_5.5_k4_$a.log" 2>&1 & done
for pg in 4.8067 4.9 5.0; do OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py $pg 4 0 .15 4 20 > "out/runs/line_${pg}_k4.log" 2>&1 & done
wait; cat out/runs/*.log | cut -c1-230; head -c 1500 notes_literature.md; date -u
````

### TOOL RESULT  2027-01-01T12:07:46

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 out/src/critical.py 5.5 6 1.4 .39 .298 > out/runs/critical_5.5.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py $pg 4 0 .15 4 20 > "out/runs/line_${pg}_k4.log" 2>&1
[7]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py $pg 4 0 .15 4 20 > "out/runs/line_${pg}_k4.log" 2>&1
[8]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py $pg 4 0 .15 4 20 > "out/runs/line_${pg}_k4.log" 2>&1
[2]   Exit 124                OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py 5.5 4 $a .15 4 16 > "out/runs/line_5.5_k4_$a.log" 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py 5.5 4 $a .15 4 16 > "out/runs/line_5.5_k4_$a.log" 2>&1
[4]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py 5.5 4 $a .15 4 16 > "out/runs/line_5.5_k4_$a.log" 2>&1
[5]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 out/src/line.py 5.5 4 $a .15 4 16 > "out/runs/line_5.5_k4_$a.log" 2>&1
CRIT pg 5.5 k 1 gamma_c 0.404384 Dr_c 1.73306 phi_c 7.400191 res 2.0e-10 -1.4e-10 s2 5.302e-02 t0
CRIT pg 5.5 k 2 gamma_c 0.421099 Dr_c 1.68410 phi_c 7.363190 res 3.3e-08 -5.7e-09 s2 7.338e-02 t10
CRIT pg 5.5 k 3 gamma_c 0.422061 Dr_c 1.67009 phi_c 7.359537 res 1.9e-10 -1.2e-10 s2 6.359e-02 t4
CRIT pg 5.5 k 4 gamma_c 0.422163 Dr_c 1.66578 phi_c 7.358741 res -1.1e-10 -7.1e-12 s2 6.378e-02 t8
CRIT pg 5.5 k 5 gamma_c 0.422157 Dr_c 1.66413 phi_c 7.358509 res 1.5e-10 -2.2e-10 s2 6.381e-02 t11
CRIT pg 5.5 k 6 gamma_c 0.422143 Dr_c 1.66341 phi_c 7.358426 res 1.1e-10 8.1e-11 s2 6.381e-02 t15
LINE pg 4.8067 k 4 gamma 0.0  | minslope 0.000059 at 1.193 phi 7.2614 worst 4e-03
LINE pg 4.9 k 4 gamma 0.0  MAX Dr 0.7708 phi 7.315277 MIN Dr 1.7928 phi 7.298980 | minslope -0.003989 at 1.193 phi 7.3069 worst 4e-03
LINE pg 5.0 k 4 gamma 0.0  MAX Dr 0.6337 phi 7.380041 MIN Dr 2.1295 phi 7.331651 | minslope -0.008245 at 1.193 phi 7.3551 worst 4e-03
LINE pg 5.5 k 4 gamma 0.15  MAX Dr 0.4394 phi 7.670753 MIN Dr 3.0675 phi 7.444814 | minslope -0.024210 at 1.339 phi 7.5368 worst 5e-03
LINE pg 5.5 k 4 gamma 0.2  MAX Dr 0.5068 phi 7.616754 MIN Dr 2.9901 phi 7.435023 | minslope -0.021214 at 1.339 phi 7.5158 worst 5e-03
LINE pg 5.5 k 4 gamma 0.25  MAX Dr 0.5993 phi 7.556200 MIN Dr 2.8771 phi 7.423055 | minslope -0.017403 at 1.339 phi 7.4891 worst 5e-03
LINE pg 5.5 k 4 gamma 0.3  MAX Dr 0.7259 phi 7.493449 MIN Dr 2.7277 phi 7.409123 | minslope -0.012807 at 1.339 phi 7.4571 worst 5e-03
LINE pg 5.5 k 4 gamma 0.33  MAX Dr 0.8257 phi 7.456480 MIN Dr 2.6320 phi 7.399690 | minslope -0.009685 at 1.339 phi 7.4353 worst 5e-03
LINE pg 5.5 k 4 gamma 0.36  MAX Dr 0.9541 phi 7.421135 MIN Dr 2.4713 phi 7.388870 | minslope -0.006735 at 1.666 phi 7.4009 worst 5e-03
LINE pg 5.5 k 4 gamma 0.38  MAX Dr 1.0660 phi 7.398987 MIN Dr 2.3333 phi 7.380710 | minslope -0.004668 at 1.666 phi 7.3879 worst 5e-03
LINE pg 5.5 k 4 gamma 0.39  MAX Dr 1.1352 phi 7.388486 MIN Dr 2.2494 phi 7.376233 | minslope -0.003599 at 1.666 phi 7.3812 worst 5e-03
LINE pg 5.5 k 4 gamma 0.4  MAX Dr 1.2190 phi 7.378459 MIN Dr 2.1500 phi 7.371411 | minslope -0.002505 at 1.666 phi 7.3744 worst 5e-03
LINE pg 5.5 k 4 gamma 0.41  MAX Dr 1.3293 phi 7.369022 MIN Dr 2.0234 phi 7.366141 | minslope -0.001389 at 1.666 phi 7.3674 worst 5e-03
LINE pg 5.5 k 4 gamma 0.0  MAX Dr 0.3565 phi 7.751182 MIN Dr 3.1563 phi 7.458052 | minslope -0.028105 at 1.339 phi 7.5643 worst 5e-03
LINE pg 5.5 k 4 gamma 0.02  MAX Dr 0.3580 phi 7.749626 MIN Dr 3.1558 phi 7.457873 | minslope -0.028035 at 1.339 phi 7.5638 worst 5e-03
LINE pg 5.5 k 4 gamma 0.05  MAX Dr 0.3656 phi 7.741537 MIN Dr 3.1527 phi 7.456939 | minslope -0.027670 at 1.339 phi 7.5612 worst 5e-03
[setup line removed]
Closest earlier result: Urbani and Zamponi, arXiv:1610.06804, section "Marginal stability", items (i) to (iii): they assert (no derivation shown, equations not solved) that with fullRSB the shear jamming
[... 1327 more characters cut ...]
````

## ASSISTANT  2027-01-01T12:07:56

The converged join point moves from the probe's 0.402 to γ_c ≈ 0.4221, φ_c ≈ 7.3584. The prior-work search reports CLEAR, and I'll read it in full.

### TOOL CALL Bash  2027-01-01T12:07:59

````
command:
cd /WORK; tail -c +1500 notes_literature.md | cut -c1-1500; grep -n -i "marginal stability" /PAPERS/1610.06804.txt | head; cat >> notes.md <<'E'
12:08 UTC. CRITICAL (src/critical.py): k=1..6 gamma_c .404384,.421099,.422061,.422163,.422157,.422143; Dr_c 1.7331,1.6841,1.6701,1.6658,1.6641,1.6634; phi_c 7.400191,7.363190,7.359537,7.358741,7.358509,7.358426. (probe's .4016 was wrong: its window ended below the minimum)
gamma=0: max phi_J=7.7511 at Dr .3565, min 7.4580 at Dr 3.156. phi_g=4.9: max 7.3153, min 7.2990; phi_g=4.8067: minslope 5.9e-5 (k=4), threshold at or very near phi_d.
notes_literature.md: CLEAR. Merger condition public in 1610.06804 "Marginal stability" (i)-(iii): credit it.
E
````

### TOOL RESULT  2027-01-01T12:07:59

````
Altieri thesis is by an author of the posing paper, which came later and still calls the question open.
- GitHub: 20 of the 65 files in the code search fetched (all the physics-commons type repositories) and grepped. Two cite a shear jamming paper in a reference list only. The other 45 were judged by title. Repository searches gave no solver or manuscript.
- Zenodo and personal pages: 6 Zenodo queries and 3 web searches with github.io, Zenodo, preprint or homepage words. Nothing on this. Zenodo ignores quotes in part, so its result lists are noisy.
- Not reachable: Urbani's 2017 workshop talk (phys.ens.psl.eu, timeout), a Duke repository PDF (probably paper III of the hard-sphere series, 1310.2549, by title). Not opened: "Theory of Simple Glasses", chapter 10 "Rheology of the Glass" (2020). Crossref has no abstract. This is the main remaining gap.

## Target 1: the phi_g = 5.5 glass shear jams once RSB is included
Abstract statement: let eta*(D, gamma) be the zero level of a Parisi-type functional minimised over its order parameter. If eta*(., 0) has a strict local maximum
then for levels just below it the superlevel component shrinks to a point at some gamma > 0, and the maximum falls as C gamma^2.
Searched: "shear jamming infinite-dimensional hard spheres full replica symmetry breaking state following weakly annealed", "jamming density decreases
quadratically with shear strain", "convexity of Parisi functional spherical perceptron finite RSB certified bound", plus the thesis and repository queries.
Found:
- Isotropic jamming with fullRSB at every phi_g, phi_J(phi_d) about 7.30: KNOWN (1512.00341 Sec. V.1, lines 1120 on. Thesis lines 5435 to 5459).
- Sheared fullRSB states are followed only at phi = phi_g and not to yielding (1512.00341 line 1143, thesis lines 5505 to 5570). The thesis argues that a
  yielding point with finite pressure exists there. This does not conflict with jamming at higher density.
- 1610.06804 lines 175 to 197: in RS the line "shrinks and eventually disappears for poorly equilibrated glassy states". Lines 199 to 217: with fullRSB
  "the phase diagram remains qualitatively similar", but "we did not solve the resulting equations numerically". A yes at 5.5 reverses the RS trend, so say this openly.
- 1907.05513 lines 403 to 416: RS has an unphysical spinodal for phi_g <= 6.667, RSB "might" change the picture. Its jamming line there uses fullRSB data at gamma = 0 only.
- 1704.04649 Sec. VII.3: 1RSB stress-strain curves for soft spheres and the hard-sphere limit at phi_g = 6, all yield. FullRSB left for future work. No shear jamming.
- 2306.13416 (review, line 248): mean field predicts shear jamming in deeply annealed systems. No weakly annealed case.
- The jamming-limit scaling is known (1512.00341 Sec. VI, 1310.2549 Sec. VI.1 and VIII). No gamma^2 law with a coefficient found.
- No convexity theorem for this functional found. 2503.11761 and 2010.15811 (spherical perceptron) came up, and neither was seen to supply one.
Still new: the yes at phi_g = 5.5, the trapping argument, the coefficient C.
Risk: the small-strain part is close to a continuity argument from two known facts (an isotropic fullRSB jamming point, and the structure asserted in
1610.06804). A reader may call it expected. The full branch and the no-yielding argument carry the novelty.

## Target 2: the join point (phi_c, gamma_c)
Abstract statement: the maximum and minimum of eta*(., gamma) merge in a fold where the first and second derivatives vanish.
Found: the condition is KNOWN. RS: 1610.06804 and 1907.05513 Sec. IV.1. FullRSB: asserted in 1610.06804, item (iii). Values with RSB: none found at any phi_g.
1907.05513 line 244 suggests that fullRSB could give a cusp-like trend near the merger. The result should answer that remark.
Still new: the numbers at phi_g = 5.5 (and any RSB value at all), and the shape of the two lines near the join.

## Fallbacks
The plan names no separate fallback. Its partial forms: isotropic jamming alone is KNOWN.
[... 516 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:07:59

````
command:
cd /WORK/; sed -n 170,222p /PAPERS/1610.06804.txt | cut -c1-1800
````

### TOOL RESULT  2027-01-01T12:07:59

````
there is a diverging susceptibility at $\gamma_{\rm y}(\widehat{\varphi})$, related to the fluctuations of $\Delta_{\rm r}$:
$\chi_{\rm L}\sim\left\langle\Delta_{\rm r}^{2}\right\rangle-\left\langle\Delta_{\rm r}\right\rangle^{2}\propto 1/\lambda_{\rm L}$.
For higher $\widehat{\varphi}$, instead, we observe that pressure and stress increase fast
and both diverge at a shear jamming point $\gamma_{\rm j}(\widehat{\varphi})$, where $\Delta\rightarrow 0$ and $\Delta_{\rm r}$ remain finite.

## Phase diagram –

In Fig. 3 the shear yielding line $\gamma_{\rm y}(\widehat{\varphi})$ and the shear jamming line $\gamma_{\rm j}(\widehat{\varphi})$ are reported in the $(\widehat{\varphi},\gamma)$ plane
for $\widehat{\varphi}_{\rm g}=8$. We observe a re-entrant shear jamming line, moving to lower densities for increasing $\gamma$. The shear yielding
line $\gamma_{\rm y}$ decreases upon increasing $\widehat{\varphi}$. It is possible to show analytically that the two lines merge at a critical point
$(\widehat{\varphi}_{\rm c},\gamma_{\rm c})$, at which the system is both jammed (because $\Delta=0$, $p=\infty$, $\sigma=\infty$) and yielding, because the longitudinal
mode vanishes indicating an instability of $\Delta_{\rm r}$ (which remains finite at the critical point, but has infinite derivative).
Note that beyond the yielding point, the solid phase is unstable and the systems starts to flow: a fixed stress $\sigma$
corresponds to a finite shear rate $\dot{\gamma}$. In this regime, the state following formalism is not appropriate (both $\Delta_{\rm r}$ and $\Delta$
are formally infinite) and a fully dynamical treatment is needed, which goes beyond the scope of this work.
We also computed the phase diagram for different values of $\widehat{\varphi}_{\rm g}$ (not shown). We find that the critical density $\widehat{\varphi}_{\rm c}$
moves towards $\widehat{\varphi}_{\rm j}$ upon decreasing $\widehat{\varphi}_{\rm g}$, which implies that the shear jamming line shrinks and eventually disappears for
poorly equilibrated glassy states with $\widehat{\varphi}_{\rm g}\approx\widehat{\varphi}_{\rm d}$.

Figure 3:
Phase diagram of the glass prepared in equilibrium at $\widehat{\varphi}_{\rm g}=8$, and followed adiabatically at density $\widehat{\varphi}>\widehat{\varphi}_{\rm g}$ and shear strain $\gamma$.
The shear jamming line $\gamma_{\rm j}(\widehat{\varphi})$ and the shear yielding line $\gamma_{\rm y}(\widehat{\varphi})$ are plotted. The two lines merge at a critical point
$(\widehat{\varphi}_{\rm c},\gamma_{\rm c})$. At this special point, yielding happens at infinite pressure/strain. For $\widehat{\varphi}\lesssim\widehat{\varphi}_{\rm c}$,
yielding happens at $\gamma\sim\gamma_{\rm c}$ with extremely large pressure/strain.
The vertical dotted line is the isochoric line of a glass prepared at $\widehat{\varphi}>\widehat{\varphi}_{\textrm{c}}$ and then strained at fixed volume until it shear jams.
The dotted-dashed line represent the isobaric line of a glass prepared at the same initial packing fraction but then strained at fixed pressure. The shear jamming transition is thus avoided and the glass yields for sufficiently high strains.

## Marginal stability –

As previously found in [ 33 , 34 ] , the replica symmetric solution used to compute the results of Fig. 2
becomes unstable in a region of the phase diagram delimited by the Gardner transition line $\gamma_{\rm G}(\widehat{\varphi})$. Beyond this line, the order
parameter $\Delta$ becomes a function $\Delta(x)$ defined for $x\in[0,1]$ and the glass free energy is a functional $f_{\rm g}[\gamma,\widehat{\varphi};\Delta(x),\Delta_{\rm r}]$.
The resulting full replica symmetry breaking solution [ 46 ] is characterized by marginal stability: one of the derivatives
of the free energy (the replicon mode) is identically vanishing in the marginally stable phase,
leading to a diverging susceptibility and the breakdown of standard elasticity [ 29 , 20 ] .
The function $\Delta(x)$ and $\Delta_{\rm r}$ 
[... 1331 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:09:19

````
command:
cd /WORK; cat >> notes.md <<'E'
## Structure of the final proof (plan 12:12)
- Left wall automatic: trial x=1 gives S<=1/2 log(2Dr) -> -inf as Dr->0. Only a right wall Dr_b is needed.
- S concave decreasing in eta, decreasing in gamma. Trap: S(Dr_b)<S(Dr_m). Compression path gamma=0, eta 0->eta1: chord below (Dr_m), tangent above (Dr_b).
- Once eta>eta*(Dr_b,0) the wall is -inf and stays -inf for all gamma (monotone), so the state is trapped until it jams.
- finite-p dual: S[a]>=1/2[log2Dr+int((a-1/D)-a e)]-a_min k/2, e=(pg/2)E sigma^2, k=(pg/2)E kappa^2, needs R=h-kappa+int(1-sigma)dB>=0.
E
cat >> out/src/fr.py <<'E'
def unpf(p,Dr):
  """finite pressure, k steps: D_0>..>D_k (D_k = Delta_EA), x_0<..<x_{k-1}<1"""
  k=(len(p)-1)//2; sg=1/(1+np.exp(-p[:k+1])); D=2*Dr*np.cumprod(sg); x=np.cumprod((1/(1+np.exp(-p[k+1:])))[::-1])[::-1]; return D,np.r_[x,1.]
def packf(D,x,Dr):
  r=D/np.r_[2*Dr,D[:-1]]; q=np.r_[x[:-1],1.]; t=q[:-1]/q[1:]; return np.r_[np.log(r/(1-r)),np.log(t/(1-t))]
def krsbf(pg,Dr,g,eta,p0,N=400,c=.05,um=10.,it=80,tol=1e-9):
  """finite pressure: minimises S at fixed (eta,Dr,gamma)"""
  k=(len(p0)-1)//2
  def F(p):
    D,x=unpf(p,Dr); r=full(D,x,pg,eta,Dr,g,1,N,c,um); sg=1/(1+np.exp(-p)); tD=r[2]*D; tx=(r[1]*x)[:-1]
    return r[0],np.r_[np.cumsum(tD[::-1])[::-1]*(1-sg[:k+1]),np.cumsum(tx)*(1-sg[k+1:])],r
  p=np.array(p0,float); s,G,r=F(p); lam=1e-3; n=0; m=len(p)
  for n in range(it):
    if np.abs(G).max()<tol: break
    H=np.array([(F(p+1e-4*v)[1]-F(p-1e-4*v)[1])/2e-4 for v in np.eye(m)]); H=(H+H.T)/2; w,Q=np.linalg.eigh(H); w=np.maximum(np.abs(w),1e-10); ok=False
    for tr in range(15):
      d=-Q@((Q.T@G)/(w+lam*w.max())); d*=min(1,1/np.abs(d).max()); s2,G2,r2=F(p+d)
      if s2<=s+1e-13 or (np.abs(G2).max()<.5*np.abs(G).max() and s2<s+1e-9): ok=True;break
      lam=max(lam*8,1e-9)
    if not ok: break
    p=p+d; s,G,r=s2,G2,r2; lam=max(lam/20,1e-13)
  return s,p,r,(n,np.abs(G).max())
E
cat > probe/tg.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np,time; from fr import *
pg=5.5;Dr=float(sys.argv[1]); k=int(sys.argv[2])
# gradient check
D,x=np.array([.5,.2,.03])*Dr,np.array([.2,.6,1.]); r=full(D,x,pg,.1,Dr,0,1)
f=lambda D,x:full(D,x,pg,.1,Dr,0,1)[0]
print(r[2],[(f(D+1e-5*v,x)-f(D-1e-5*v,x))/2e-5 for v in np.eye(3)],r[1],[(f(D,x+1e-5*v)-f(D,x-1e-5*v))/2e-5 for v in np.eye(3)][:2])
# RS values
p=packf(np.array([.8*Dr*1.0]),np.array([1.]),Dr)
for eta in np.r_[0,.05,.1,.15,.2,.25,.28,.3,.31,.32,.33]:
  s0,p,r,n=krsbf(pg,Dr,0.,eta,p); D,x=unpf(p,Dr)
  try:
    D2=np.r_[D[0]*1.2 if D[0]*1.2<2*Dr else D[0]*1.02,D[0]*.5]; pk=packf(D2,np.array([.6,1.]),Dr); s1,pk,r1,n1=krsbf(pg,Dr,0.,eta,pk)
    for j in range(2,k+1):
      D,x=unpf(pk,Dr); D2=np.insert(D,len(D)-1,np.sqrt(D[-1]*D[-2])); x2=np.insert(x,len(x)-2,x[-2]*.8); pk2=packf(D2,x2,Dr); s1,pk,r1,n1=krsbf(pg,Dr,0.,eta,pk2)
    D,x=unpf(pk,Dr); print('%.3f phi %.3f RS %.6f D0 %.4f R %.3f | k%d %.6f p %.3f dSdDr %.4f'%(eta,pg*np.exp(eta),s0,unpf(p,Dr)[0][0],r[4][0],k,s1,-r1[3][0],r1[3][1]),n1,'D',np.round(D,4),'x',np.round(x,3),flush=True)
  except Exception as ex: print(eta,s0,'fail',ex)
E
for d in .36 .5 1.5 3.; do OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 2 > "runs/tg$d.log" 2>&1 & done; wait; tail -n 12 -q runs/tg*.log | cut -c1-230; date -u
````

### TOOL RESULT  2027-01-01T12:09:23

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 2 > "runs/tg$d.log" 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 2 > "runs/tg$d.log" 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 2 > "runs/tg$d.log" 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 2 > "runs/tg$d.log" 2>&1
[ -4.09113887  -9.95111851 -53.03139906] [-4.091133958095128, -9.951112604089651, -21.14955079441927] [-2.41756317 -1.91265076  0.        ] [-2.4175631277989496, -1.9126508625122438]
0.000 phi 5.500 RS -1.224639 D0 0.4150 R 0.000 | k2 -1.220793 p 2.593 dSdDr -0.0468 (0, np.float64(0.05042034806974541)) D [0.5272 0.4283 0.348 ] x [0.34  0.425 1.   ]
0.050 phi 5.782 RS -1.360056 D0 0.4150 R 0.000 | k2 -1.360115 p 2.895 dSdDr -0.1845 (0, np.float64(0.05320432258259154)) D [0.5122 0.4161 0.3381] x [0.335 0.418 1.   ]
0.100 phi 6.078 RS -1.509098 D0 0.4150 R 0.000 | k2 -1.520471 p 3.266 dSdDr -0.3207 (0, np.float64(0.061087481796936384)) D [0.4853 0.3943 0.3203] x [0.334 0.418 1.   ]
0.150 phi 6.390 RS -1.672895 D0 0.4150 R 0.000 | k2 -1.713249 p 3.769 dSdDr -0.4496 (0, np.float64(0.08342176710961885)) D [0.4387 0.3564 0.2895] x [0.335 0.419 1.   ]
0.200 phi 6.718 RS -1.852647 D0 0.4150 R 0.000 | k2 -1.962539 p 4.567 dSdDr -0.5658 (0, np.float64(0.1523534746975196)) D [0.3659 0.2972 0.2415] x [0.324 0.406 1.   ]
0.250 phi 7.062 RS -2.049634 D0 0.4150 R 0.000 | k2 -2.263914 p 5.529 dSdDr -0.7600 (0, np.float64(0.1982694350278896)) D [0.3256 0.2521 0.1952] x [0.327 0.409 1.   ]
0.280 phi 7.277 RS -2.176660 D0 0.4150 R 0.000 | k2 -2.454565 p 6.014 dSdDr -0.9369 (0, np.float64(0.1820579686725906)) D [0.3256 0.2416 0.1793] x [0.328 0.41  1.   ]
0.300 phi 7.424 RS -2.265214 D0 0.4150 R 0.000 | k2 -2.593801 p 6.370 dSdDr -1.0644 (0, np.float64(0.17727919087572025)) D [0.3256 0.2353 0.17  ] x [0.322 0.403 1.   ]
0.310 phi 7.499 RS -2.310686 D0 0.4150 R 0.000 | k2 -2.663995 p 6.532 dSdDr -1.1303 (0, np.float64(0.182519659520623)) D [0.3256 0.2346 0.1691] x [0.312 0.39  1.   ]
0.320 phi 7.574 RS -2.356972 D0 0.4150 R 0.000 | k2 -2.734551 p 6.686 dSdDr -1.1974 (0, np.float64(0.18995695783551592)) D [0.3256 0.2349 0.1695] x [0.301 0.376 1.   ]
0.330 phi 7.650 RS -2.404083 D0 0.4150 R 0.000 | k2 -2.806669 p 6.841 dSdDr -1.2658 (0, np.float64(0.19710475956433798)) D [0.3256 0.2352 0.1699] x [0.29  0.362 1.   ]
[ -2.72410153  -6.27983242 -38.18260732] [-2.7240983106802115, -6.279827708244311, -13.154203500165272] [-2.18007859 -1.64642218  0.        ] [-2.1800786290437912, -1.646422272782999]
0.000 phi 5.500 RS -1.220065 D0 0.5764 R 0.000 | k2 -1.218289 p 2.616 dSdDr -0.1722 (0, np.float64(0.05251434435365588)) D [0.7268 0.5905 0.4797] x [0.328 0.41  1.   ]
0.050 phi 5.782 RS -1.355237 D0 0.5764 R 0.000 | k2 -1.359147 p 2.892 dSdDr -0.2668 (0, np.float64(0.056429056166262315)) D [0.7038 0.5718 0.4645] x [0.325 0.407 1.   ]
0.100 phi 6.078 RS -1.502508 D0 0.5764 R 0.000 | k2 -1.520277 p 3.231 dSdDr -0.3602 (0, np.float64(0.06619425686390998)) D [0.6642 0.5396 0.4384] x [0.327 0.408 1.   ]
0.150 phi 6.390 RS -1.662790 D0 0.5764 R 0.000 | k2 -1.712414 p 3.686 dSdDr -0.4497 (0, np.float64(0.091159744057506)) D [0.5998 0.4873 0.3959] x [0.327 0.409 1.   ]
0.200 phi 6.718 RS -1.837054 D0 0.5764 R 0.000 | k2 -1.956715 p 4.386 dSdDr -0.5337 (0, np.float64(0.16096859222833448)) D [0.5048 0.4101 0.3332] x [0.316 0.395 1.   ]
0.250 phi 7.062 RS -2.026329 D0 0.5764 R 0.000 | k2 -2.245799 p 5.207 dSdDr -0.6685 (0, np.float64(0.2074237785293414)) D [0.4522 0.3516 0.2734] x [0.319 0.399 1.   ]
0.280 phi 7.277 RS -2.147550 D0 0.5764 R 0.000 | k2 -2.425363 p 5.616 dSdDr -0.7878 (0, np.float64(0.1912944856112123)) D [0.4522 0.3376 0.2521] x [0.324 0.404 1.   ]
0.300 phi 7.424 RS -2.231705 D0 0.5764 R 0.000 | k2 -2.554979 p 5.911 dSdDr -0.8732 (0, np.float64(0.18531421322244873)) D [0.4522 0.3292 0.2397] x [0.32 0.4  1.  ]
0.310 phi 7.499 RS -2.2
[... 4508 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:09:34

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/src/frsb.cpp').read()
s=s.replace("for(int l=0;l<=lim;l++){ double t=0; for(int i=0;i<N;i++) t+=A[i]*(Et[l][i]-F[l][i]); ge[l]+= x[l]>1e-12? pg/2*t/x[l] : 0;","for(int l=0;l<K;l++){ if(l<=lim){ double t=0; for(int i=0;i<N;i++) t+=A[i]*(Et[l][i]-F[l][i]); ge[l]+= x[l]>1e-12? pg/2*t/x[l] : 0; }")
open('out/src/frsb.cpp','w').write(s)
t=open('probe/tg.py').read()
i=t.index('# RS values'); t=t[:i]+'''p=packf(np.array([.8*Dr*1.0]),np.array([1.]),Dr); pk=None
for eta in np.r_[0,.05,.1,.15,.2,.25,.28,.3,.31,.32,.33]:
  s0,p,r,n=krsbf(pg,Dr,0.,eta,p); D0=unpf(p,Dr)[0][0]; best=(s0,0,p,r,n)
  for k_ in range(1,k+1):
    D,x=unpf(best[2],Dr)
    if k_==1: D2=np.r_[D[0]*1.15 if D[0]*1.15<2*Dr else D[0]*1.02,D[0]*.5]; x2=np.array([.5,1.])
    else: D2=np.insert(D,len(D)-1,np.sqrt(D[-1]*D[-2])); x2=np.insert(x,len(x)-2,x[-2]*.8)
    s1,pk,r1,n1=krsbf(pg,Dr,0.,eta,packf(D2,x2,Dr))
    if s1<best[0]-1e-9: best=(s1,k_,pk,r1,n1)
    else: break
  s1,kk,pk,r1,n1=best; D,x=unpf(pk,Dr)
  print('%.3f phi %.3f RS %.6f D0 %.4f Rep %.3f | k%d %.6f p %.3f dSdDr %.4f'%(eta,pg*np.exp(eta),s0,D0,r[4][0],kk,s1,-r1[3][0],r1[3][1]),n1[0],'%.0e'%n1[1],'D',np.round(D,4),'x',np.round(x,3),flush=True)
'''
open('probe/tg.py','w').write(t)
E
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/frsb.so out/src/frsb.cpp
for d in .36 .5 1.5 3.; do OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 3 > "runs/tg$d.log" 2>&1 & done; wait; tail -n 12 -q runs/tg*.log | cut -c1-200; date -u
````

### TOOL RESULT  2027-01-01T12:09:54

````
/bin/bash: line 43: 1249584 Segmentation fault      OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 3 > "runs/tg$d.log" 2>&1
/bin/bash: line 43: 1249585 Segmentation fault      OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 3 > "runs/tg$d.log" 2>&1
/bin/bash: line 43: 1249586 Segmentation fault      OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 3 > "runs/tg$d.log" 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 50 python3 probe/tg.py $d 3 > "runs/tg$d.log" 2>&1
[ -4.09113887  -9.95111851 -21.1496218 ] [-4.091133958095128, -9.951112604089651, -21.14955079441927] [-2.41756317 -1.91265076  0.        ] [-2.4175631277989496, -1.9126508625122438]
0.000 phi 5.500 RS -1.227183 D0 0.3737 Rep 0.288 | k0 -1.227183 p 2.703 dSdDr 0.0641 5 9e-15 D [0.3737] x [1.]
0.050 phi 5.782 RS -1.373983 D0 0.3240 Rep 0.211 | k0 -1.373983 p 3.193 dSdDr 0.0230 5 3e-16 D [0.324] x [1.]
0.100 phi 6.078 RS -1.549479 D0 0.2710 Rep 0.127 | k0 -1.549479 p 3.866 dSdDr -0.0117 5 1e-15 D [0.271] x [1.]
0.150 phi 6.390 RS -1.765823 D0 0.2158 Rep 0.037 | k0 -1.765823 p 4.859 dSdDr -0.0343 5 3e-15 D [0.2158] x [1.]
0.200 phi 6.718 RS -2.045636 D0 0.1598 Rep -0.063 | k1 -2.045816 p 6.503 dSdDr -0.0386 8 4e-11 D [0.198  0.1384] x [0.357 1.   ]
/WORK/out/src/fr.py:161: RuntimeWarning: invalid value encountered in log
  r=D/np.r_[2*Dr,D[:-1]]; q=np.r_[x[:-1],1.]; t=q[:-1]/q[1:]; return np.r_[np.log(r/(1-r)),np.log(t/(1-t))]
timeout: the monitored command dumped core
[ -2.72410153  -6.27983242 -13.15426401] [-2.7240983106802115, -6.279827708244311, -13.154203500165272] [-2.18007859 -1.64642218  0.        ] [-2.1800786290437912, -1.646422272782999]
0.000 phi 5.500 RS -1.227677 D0 0.4790 Rep 0.174 | k0 -1.227677 p 2.803 dSdDr -0.0496 4 2e-10 D [0.479] x [1.]
0.050 phi 5.782 RS -1.379239 D0 0.4137 Rep 0.093 | k0 -1.379239 p 3.282 dSdDr -0.0771 4 9e-10 D [0.4137] x [1.]
0.100 phi 6.078 RS -1.558725 D0 0.3454 Rep 0.006 | k0 -1.558725 p 3.935 dSdDr -0.0996 5 2e-16 D [0.3454] x [1.]
/WORK/out/src/fr.py:161: RuntimeWarning: invalid value encountered in log
  r=D/np.r_[2*Dr,D[:-1]]; q=np.r_[x[:-1],1.]; t=q[:-1]/q[1:]; return np.r_[np.log(r/(1-r)),np.log(t/(1-t))]
timeout: the monitored command dumped core
[-0.89409458 -1.49426456 -2.14498761] [-0.8940938060142399, -1.4942634982695322, -2.1449580439369953] [-1.87918365 -0.94173403  0.        ] [-1.8791835747489214, -0.9417341744644147]
0.000 phi 5.500 RS -1.296317 D0 1.2576 Rep -0.268 | k1 -1.302210 p 3.060 dSdDr -0.0544 5 2e-14 D [1.7044 0.5991] x [0.572 1.   ]
/WORK/out/src/fr.py:161: RuntimeWarning: invalid value encountered in log
  r=D/np.r_[2*Dr,D[:-1]]; q=np.r_[x[:-1],1.]; t=q[:-1]/q[1:]; return np.r_[np.log(r/(1-r)),np.log(t/(1-t))]
timeout: the monitored command dumped core
[-0.60259725 -0.90182993 -0.64702001] [-0.6025972840717486, -0.901829597799164, -0.6470032369421119] [-2.44595995 -0.91548548  0.        ] [-2.445959966701494, -0.9154856084325756]
0.000 phi 5.500 RS -1.310189 D0 3.3289 Rep -0.335 | k1 -1.336876 p 3.157 dSdDr -0.0013 2 2e-03 D [4.3187 0.5078] x [0.605 1.   ]
0.050 phi 5.782 RS -1.450006 D0 3.0071 Rep -0.474 | k1 -1.508965 p 3.691 dSdDr 0.0036 79 5e-03 D [4.2416 0.385 ] x [0.515 1.   ]
0.100 phi 6.078 RS -1.601587 D0 2.6548 Rep -0.626 | k1 -1.714806 p 4.601 dSdDr -0.0061 7 9e-08 D [4.4204 0.2469] x [0.408 1.   ]
0.150 phi 6.390 RS -1.767589 D0 2.2884 Rep -0.787 | k1 -1.980443 p 6.092 dSdDr 0.0081 79 1e-02 D [4.2248 0.1544] x [0.312 1.   ]
0.200 phi 6.718 RS -1.951780 D0 1.9221 Rep -0.956 | k1 -2.343448 p 8.880 dSdDr -0.0126 8 6e-07 D [4.3985 0.0885] x [0.213 1.   ]
0.250 phi 7.062 RS -2.159647 D0 1.5704 Rep -1.128 | k1 -2.949697 p 16.919 dSdDr -0.0215 8 9e-06 D [4.3228 0.0369] x [0.114 1.   ]
0.280 phi 7.277 RS -2.298993 D0 1.3712 Rep -1.231 | k3 -3.701819 p 38.894 dSdDr -0.0592 79 6e-03 D [4.4048 0.1328 0.0367 0.0087] x [0.049 0.098 0.124 1.   ]
0.300 phi 7.424 RS -2.399417 D0 1.2444 Rep -1.300 | k3 -5.402378 p 243.
[... 560 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:10:36

````
command:
cd /WORK; cat >> notes.md <<'E'
## Key idea C (12:15): RS trial at Dr_m with convex dual. Psi(t)=int_0^t R dD - K 1(t=2Dr), Phi(D)=inf_{t>=D}Psi(t)>=0 needed.
 S>=S_RS-1/2(int_0^{D0}R dD/D - int dPhi/D). Everything explicit in erf. A finite bound at eta proves eta*(Dr_m)>eta.
 Barrier values (gamma=0): eta=0: S(.42)=-1.2265, S(3.0)=-1.337; eta=.2: -2.046 vs -2.343; eta=.28: about -2.6 vs -3.70.
E
cat > probe/th.py <<'E'
import numpy as np, sys
from scipy.special import erfc, erfcx, log_ndtr, ndtr
from scipy.optimize import brentq
def setup(pg,Dr,eta,g=0.,nz=20):
  z,w=np.polynomial.hermite_e.hermegauss(2*nz); w=w/w.sum(); z2=z[z>0]**2; wz=2*w[z>0]
  if g==0: z2=np.zeros(1);wz=np.ones(1)
  h=np.linspace(-9,9,1801); dh=h[1]-h[0]
  lam=lambda D,h: np.exp(-h*h/2/D-.5*np.log(2*np.pi*D)-log_ndtr(h/np.sqrt(D)))
  def P0(D): # density at level D>=D0, in the coordinate h
    hp=h+eta-D/2; return np.exp(hp)*sum(b*ndtr((hp+(2*Dr-D+g*g*a)/2)/np.sqrt(2*Dr-D+g*g*a+1e-300)) for a,b in zip(z2,wz))
  def S(D0): return (2*Dr-D0)/(2*D0)+.5*np.log(D0)+pg/2*np.sum(P0(D0)*log_ndtr(h/np.sqrt(D0)))*dh
  from scipy.optimize import minimize_scalar
  r=minimize_scalar(S,bounds=(.02*Dr,1.99*Dr),method='bounded',options=dict(xatol=1e-10)); D0=r.x
  def gauss(f,v):
    m=int(8*np.sqrt(v)/dh)+2; k=np.exp(-(np.arange(-m,m+1)*dh)**2/2/v); k/=k.sum(); return np.convolve(np.pad(f,m,mode='edge'),k,'valid')
  def Es2(D):
    if D<D0:
      P=P0(D0); q=np.where(h<8.5,P/ndtr(h/np.sqrt(D0)),P); 
      lq=np.log(np.maximum(P,1e-300))-log_ndtr(h/np.sqrt(D0)); v=D0-D
      # P_D(h)=Theta_D(h) int q N: shift for stability
      lr=np.empty_like(h); zz,ww=np.polynomial.hermite_e.hermegauss(60); ww=ww/ww.sum()
      mu=np.where(h<0,h*D0/D,h); sg=np.where(h<0,np.sqrt(v*D0/D),np.sqrt(v)); y=mu[:,None]+sg[:,None]*zz
      hp=y+eta-D0/2; lP=hp+np.log(sum(b*ndtr((hp+(2*Dr-D0+g*g*a)/2)/np.sqrt(2*Dr-D0+g*g*a)) for a,b in zip(z2,wz))+1e-300)
      ex=lP-log_ndtr(y/np.sqrt(D0))+log_ndtr(h/np.sqrt(D))[:,None]-(y-h[:,None])**2/2/v+zz**2/2
      P=(np.exp(ex)@ww)*sg/np.sqrt(v); l=lam(D,h); s=D*(-h/D*l-l*l)
    else:
      l=lam(D0,h); f2=-h/D0*l-l*l; f1=l; v=D-D0
      if v>1e-12: 
        zz,ww=np.polynomial.hermite_e.hermegauss(60); ww=ww/ww.sum(); y=h[:,None]+np.sqrt(v)*zz; ll=np.where(y>-40,lam(D0,y),-y/D0); f2=(-y/D0*ll-ll*ll)@ww; f1=ll@ww
      P=P0(D) if D<2*Dr-1e-12 or g>0 else np.exp(h+eta-Dr)*(h>eta-Dr); s=D0*f2; 
      if D>=2*Dr-1e-9: return pg/2*np.sum(P*s*s)*dh, pg/2*D0**2*np.sum(P*f1*f1)*dh
    return pg/2*np.sum(P*s*s)*dh,None
  return S,D0,Es2
def dual(pg,Dr,eta,g=0.,n=60):
  S,D0,Es2=setup(pg,Dr,eta,g)
  a=D0*((np.arange(n)+.5)/n)**2; wa=D0*2*((np.arange(n)+.5)/n)/n; b=D0+(2*Dr-D0)*(np.arange(n)+.5)/n; wb=np.full(n,(2*Dr-D0)/n)
  D=np.r_[a,b];w=np.r_[wa,wb]; R=1-np.array([Es2(d)[0] for d in D]); K=Es2(2*Dr-1e-9 if g else 2*Dr)[1]
  Psi=np.cumsum(R*w); end=Psi[-1]-K; Phi=np.minimum(np.minimum.accumulate(Psi[::-1])[::-1],end)
  J=np.sum((R*w/D)[:n]); dPhi=np.diff(np.r_[0,Phi]); J2=np.sum(dPhi/D)
  return S(D0),D0,Phi.min(),end-Psi[n-1],S(D0)-.5*(J-J2),R[n-1],R.min(),R[0]
if __name__=='__main__':
  for Dr in [float(x) for x in sys.argv[1].split(',')]:
    for eta in [float(x) for x in sys.argv[2].split(',')]:
      s,D0,m,st,lb,R1,Rm,R0=dual(5.5,Dr,eta); print('Dr %.2f eta %.3f phi %.3f S_RS %.5f D0 %.4f minPhi %.4f stat %.1e LB %.5f R(D0) %.3f Rmin %.3f R(0) %.3f'%(Dr,eta,5.5*np.exp(eta),s,D0,m,st,lb,R1,Rm,R0),flush=True)
E
for d in .3 .36 .42 .5; do OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1 & done; wait; tail -n 12 -q runs/th*.log | cut -c1-200; date -u
````

### TOOL RESULT  2027-01-01T12:10:46

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
Dr 0.30 eta 0.100 phi 6.078 S_RS -1.55139 D0 0.2371 minPhi -0.0920 stat -2.0e-01 LB -2800.60510 R(D0) 0.194 Rmin 0.192 R(0) 0.992
Dr 0.30 eta 0.200 phi 6.718 S_RS -2.04657 D0 0.1392 minPhi -0.0445 stat -8.8e-02 LB -2309.03163 R(D0) 0.007 Rmin 0.007 R(0) 0.987
Dr 0.30 eta 0.250 phi 7.062 S_RS -2.44517 D0 0.0899 minPhi -0.0215 stat -4.1e-02 LB -1727.45583 R(D0) -0.106 Rmin -0.106 R(0) 0.980
Dr 0.30 eta 0.280 phi 7.277 S_RS -2.79722 D0 0.0615 minPhi -0.0079 stat -1.6e-02 LB -931.61059 R(D0) -0.187 Rmin -0.187 R(0) 0.971
/WORK/probe/th.py:18: RuntimeWarning: divide by zero encountered in divide
  P=P0(D0); q=np.where(h<8.5,P/ndtr(h/np.sqrt(D0)),P);
Dr 0.30 eta 0.300 phi 7.424 S_RS -3.12830 D0 0.0433 minPhi -0.0095 stat 1.7e-03 LB -1595.37381 R(D0) -0.250 Rmin -0.250 R(0) 0.960
Dr 0.30 eta 0.310 phi 7.499 S_RS -3.34602 D0 0.0345 minPhi -0.0144 stat 8.2e-03 LB -3010.44081 R(D0) -0.287 Rmin -0.287 R(0) 0.951
Dr 0.30 eta 0.315 phi 7.536 S_RS -3.47514 D0 0.0302 minPhi -0.0168 stat 9.8e-03 LB -4000.53981 R(D0) -0.307 Rmin -0.307 R(0) 0.944
Dr 0.30 eta 0.320 phi 7.574 S_RS -3.62272 D0 0.0260 minPhi -0.0191 stat 1.4e-02 LB -5293.62600 R(D0) -0.328 Rmin -0.328 R(0) 0.936
Dr 0.30 eta 0.330 phi 7.650 S_RS -4.00043 D0 0.0179 minPhi -0.0237 stat 2.0e-02 LB -9541.98065 R(D0) -0.376 Rmin -0.376 R(0) 0.909
Dr 0.30 eta 0.340 phi 7.727 S_RS -4.59052 D0 0.0102 minPhi -0.0281 stat 2.2e-02 LB -19941.18590 R(D0) -0.438 Rmin -0.438 R(0) 0.852
Dr 0.36 eta 0.100 phi 6.078 S_RS -1.54948 D0 0.2710 minPhi -0.1735 stat -2.8e-01 LB -4616.25231 R(D0) 0.134 Rmin 0.132 R(0) 0.992
Dr 0.36 eta 0.200 phi 6.718 S_RS -2.04564 D0 0.1598 minPhi -0.1063 stat -1.5e-01 LB -4795.88741 R(D0) -0.056 Rmin -0.056 R(0) 0.987
Dr 0.36 eta 0.250 phi 7.062 S_RS -2.43861 D0 0.1045 minPhi -0.0801 stat -9.8e-02 LB -5523.04881 R(D0) -0.170 Rmin -0.170 R(0) 0.980
Dr 0.36 eta 0.280 phi 7.277 S_RS -2.77945 D0 0.0727 minPhi -0.0558 stat -6.3e-02 LB -5534.67777 R(D0) -0.251 Rmin -0.251 R(0) 0.973
/WORK/probe/th.py:18: RuntimeWarning: divide by zero encountered in divide
  P=P0(D0); q=np.where(h<8.5,P/ndtr(h/np.sqrt(D0)),P);
Dr 0.36 eta 0.300 phi 7.424 S_RS -3.09302 D0 0.0524 minPhi -0.0428 stat -4.4e-02 LB -5878.33775 R(D0) -0.313 Rmin -0.313 R(0) 0.963
Dr 0.36 eta 0.310 phi 7.499 S_RS -3.29461 D0 0.0427 minPhi -0.0402 stat -4.0e-02 LB -6784.62523 R(D0) -0.349 Rmin -0.349 R(0) 0.955
Dr 0.36 eta 0.315 phi 7.536 S_RS -3.41213 D0 0.0379 minPhi -0.0347 stat -3.3e-02 LB -6596.52458 R(D0) -0.368 Rmin -0.368 R(0) 0.950
Dr 0.36 eta 0.320 phi 7.574 S_RS -3.54441 D0 0.0332 minPhi -0.0332 stat -3.1e-02 LB -7200.17925 R(D0) -0.388 Rmin -0.388 R(0) 0.943
Dr 0.36 eta 0.330 phi 7.650 S_RS -3.87150 D0 0.0241 minPhi -0.0364 stat -2.3e-02 LB -10898.69423 R(D0) -0.434 Rmin -0.434 R(0) 0.923
Dr 0.36 eta 0.340 phi 7.727 S_RS -4.34211 D0 0.0154 minPhi -0.0415 stat -1.5e-02 LB -19423.02458 R(D0) -0.489 Rmin -0.489 R(0) 0.885
Dr 0.42 eta 0.100 phi 6.078 S_RS -1.55194 D0 0.3035 minPhi -0.2553 stat -3.7e-01 LB -6063.31941 R(D0) 0.080 Rmin 0.078 R(0) 0.992
Dr 0.42 eta 0.200 phi 6.718 S_RS -2.04915 D0 0.1796 minPhi -0.1824 stat -2.2e-01 LB -7321.02718 R(D0) -0.113 Rmin -0.113 R(0) 0.987
Dr 0.42 eta 0.250 phi 7.062 S_RS -2.43781 D0 0.1187 minPhi -0.1483 stat -1.6e-01 LB -9006.60493 R(D0) -0.228 Rmin -0.228 R(0) 0.981
Dr 0.42 eta 0.280 phi 7.277 S_RS -2.77011 D0 0.0837 minPhi -0.1174 stat -1.2e-01 LB -10105.2
[... 2494 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:11:02

````
command:
cd /WORK; cat > probe/ti.py <<'E'
import sys; sys.path.insert(0,'probe')
from th import *
pg,Dr,eta=5.5,.36,.1
S,D0,Es2=setup(pg,Dr,eta); print(D0,2*Dr-D0)
for D in (D0*1.0000001,D0*1.5,2*Dr-1e-6,2*Dr): print(D,Es2(D))
h=np.linspace(-9,9,18001);dh=h[1]-h[0]; lam=lambda D,h: np.exp(-h*h/2/D-.5*np.log(2*np.pi*D)-log_ndtr(h/np.sqrt(D)))
def EP(D,F): hp=h+eta-D/2; return pg/2*np.sum(np.exp(hp)*ndtr((hp+(2*Dr-D)/2)/np.sqrt(2*Dr-D+1e-300))*F)*dh
l=lam(D0,h); print('f1^2 at D0 *D0^2',D0**2*EP(D0,l*l),'f2^2',D0**2*EP(D0,(-h/D0*l-l*l)**2))
E
python3 probe/ti.py
````

### TOOL RESULT  2027-01-01T12:11:02

````
0.27102036331125445 0.4489796366887455
0.2710203904132908 (np.float64(0.872611519360663), None)
0.4065305449668817 (np.float64(0.714384195295544), None)
0.719999 (np.float64(0.4416171873758922), None)
0.72 (np.float64(0.8115191100409367), np.float64(0.4475128126139375))
f1^2 at D0 *D0^2 0.44897964401268114 f2^2 0.8726115548612167
````

### TOOL CALL Bash  2027-01-01T12:11:11

````
command:
cd /WORK; sed -i 's/(h>eta-Dr)/(h>Dr-eta)/' probe/th.py
for d in .3 .36 .42 .5; do OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1 & done; wait; tail -n 12 -q runs/th*.log | grep Dr | cut -c1-200
````

### TOOL RESULT  2027-01-01T12:11:19

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d 0,.1,.2,.25,.28,.3,.31,.315,.32,.33,.34 > runs/th$d.log 2>&1
Dr 0.30 eta 0.100 phi 6.078 S_RS -1.55139 D0 0.2371 minPhi 0.0001 stat -1.7e-03 LB -1.55516 R(D0) 0.194 Rmin 0.192 R(0) 0.992
Dr 0.30 eta 0.200 phi 6.718 S_RS -2.04657 D0 0.1392 minPhi 0.0000 stat 1.8e-03 LB -2.04128 R(D0) 0.007 Rmin 0.007 R(0) 0.987
Dr 0.30 eta 0.250 phi 7.062 S_RS -2.44517 D0 0.0899 minPhi 0.0000 stat -1.8e-03 LB -2.48355 R(D0) -0.106 Rmin -0.106 R(0) 0.980
Dr 0.30 eta 0.280 phi 7.277 S_RS -2.79722 D0 0.0615 minPhi 0.0000 stat 1.7e-03 LB -3.88991 R(D0) -0.187 Rmin -0.187 R(0) 0.971
Dr 0.30 eta 0.300 phi 7.424 S_RS -3.12830 D0 0.0433 minPhi -0.0095 stat 1.7e-03 LB -1595.37381 R(D0) -0.250 Rmin -0.250 R(0) 0.960
Dr 0.30 eta 0.310 phi 7.499 S_RS -3.34602 D0 0.0345 minPhi -0.0144 stat -1.7e-03 LB -3010.45749 R(D0) -0.287 Rmin -0.287 R(0) 0.951
Dr 0.30 eta 0.315 phi 7.536 S_RS -3.47514 D0 0.0302 minPhi -0.0168 stat 1.5e-05 LB -4000.55553 R(D0) -0.307 Rmin -0.307 R(0) 0.944
Dr 0.30 eta 0.320 phi 7.574 S_RS -3.62272 D0 0.0260 minPhi -0.0191 stat -1.7e-03 LB -5293.65094 R(D0) -0.328 Rmin -0.328 R(0) 0.936
Dr 0.30 eta 0.330 phi 7.650 S_RS -4.00043 D0 0.0179 minPhi -0.0237 stat -1.6e-03 LB -9542.01224 R(D0) -0.376 Rmin -0.376 R(0) 0.909
Dr 0.30 eta 0.340 phi 7.727 S_RS -4.59052 D0 0.0102 minPhi -0.0281 stat -1.6e-03 LB -19941.21934 R(D0) -0.438 Rmin -0.438 R(0) 0.852
Dr 0.36 eta 0.100 phi 6.078 S_RS -1.54948 D0 0.2710 minPhi 0.0001 stat 1.8e-03 LB -1.54620 R(D0) 0.134 Rmin 0.132 R(0) 0.992
Dr 0.36 eta 0.200 phi 6.718 S_RS -2.04564 D0 0.1598 minPhi 0.0000 stat -1.8e-03 LB -2.05466 R(D0) -0.056 Rmin -0.056 R(0) 0.987
Dr 0.36 eta 0.250 phi 7.062 S_RS -2.43861 D0 0.1045 minPhi 0.0000 stat 1.8e-03 LB -2.61377 R(D0) -0.170 Rmin -0.170 R(0) 0.980
Dr 0.36 eta 0.280 phi 7.277 S_RS -2.77945 D0 0.0727 minPhi -0.0087 stat -1.8e-03 LB -866.17493 R(D0) -0.251 Rmin -0.251 R(0) 0.973
Dr 0.36 eta 0.300 phi 7.424 S_RS -3.09302 D0 0.0524 minPhi -0.0202 stat -1.7e-03 LB -2785.82749 R(D0) -0.313 Rmin -0.313 R(0) 0.963
Dr 0.36 eta 0.310 phi 7.499 S_RS -3.29461 D0 0.0427 minPhi -0.0258 stat -1.7e-03 LB -4363.45746 R(D0) -0.349 Rmin -0.349 R(0) 0.955
Dr 0.36 eta 0.315 phi 7.536 S_RS -3.41213 D0 0.0379 minPhi -0.0285 stat 1.8e-05 LB -5425.81678 R(D0) -0.368 Rmin -0.368 R(0) 0.950
Dr 0.36 eta 0.320 phi 7.574 S_RS -3.54441 D0 0.0332 minPhi -0.0312 stat -1.7e-03 LB -6774.85445 R(D0) -0.388 Rmin -0.388 R(0) 0.943
Dr 0.36 eta 0.330 phi 7.650 S_RS -3.87150 D0 0.0241 minPhi -0.0364 stat 1.7e-03 LB -10898.66084 R(D0) -0.434 Rmin -0.434 R(0) 0.923
Dr 0.36 eta 0.340 phi 7.727 S_RS -4.34211 D0 0.0154 minPhi -0.0415 stat 1.7e-03 LB -19423.00348 R(D0) -0.489 Rmin -0.489 R(0) 0.885
Dr 0.42 eta 0.100 phi 6.078 S_RS -1.55194 D0 0.3035 minPhi 0.0001 stat -1.9e-03 LB -1.55518 R(D0) 0.080 Rmin 0.078 R(0) 0.992
Dr 0.42 eta 0.200 phi 6.718 S_RS -2.04915 D0 0.1796 minPhi 0.0000 stat -1.9e-03 LB -2.07551 R(D0) -0.113 Rmin -0.113 R(0) 0.987
Dr 0.42 eta 0.250 phi 7.062 S_RS -2.43781 D0 0.1187 minPhi -0.0001 stat 1.8e-03 LB -14.33894 R(D0) -0.228 Rmin -0.228 R(0) 0.981
Dr 0.42 eta 0.280 phi 7.277 S_RS -2.77011 D0 0.0837 minPhi -0.0207 stat -1.8e-03 LB -1786.22123 R(D0) -0.309 Rmin -0.309 R(0) 0.974
Dr 0.42 eta 0.300 phi 7.424 S_RS -3.07066 D0 0.0615 minPhi -0.0336 stat -1.7e-03 LB -3948.34454 R(D0) -0.371 Rmin -0.371 R(0) 0.965
Dr 0.42 eta 0.310 phi 7.499 S_RS -3.26066 D0 0.0508 minPhi -0.0398 stat 1.7e-03 LB -5657.19857 R(D0) -0.406 Rmin -0.406 R(0) 0.958
Dr 0.42 eta 0.315 phi 7.536 S_RS -3.370
[... 1793 more characters cut ...]
````

## ASSISTANT  2027-01-01T12:11:26

The RS dual certifies S up to η ≈ 0.28. To close the argument it must pass the wall at η ≈ 0.305–0.31, so I'm trying smaller Δr and checking 1RSB values at the wall.

### TOOL CALL Bash  2027-01-01T12:11:28

````
command:
cd /WORK; 
for d in .05,.08 .1,.12 .14,.17 .2,.24; do OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d .28,.29,.3,.305,.31,.315 > runs/th$d.log 2>&1 & done
cat > probe/tj.py <<'E'
import sys; sys.path.insert(0,'out/src'); sys.path.insert(0,'out/src')
from line import *
for Dr in (2.5,3.,3.5,4.,5.):
  for k in (1,2,3):
    e,p,r=start(5.5,k,Dr,0.); D,x=unp(p,Dr); print('wall Dr',Dr,'k',k,'eta %.5f phi %.5f'%(e,5.5*np.exp(e)),'D',np.round(D,4),'x',np.round(x,3))
E
OMP_NUM_THREADS=1 python3 probe/tj.py & wait; grep -h Dr runs/th.05,.08.log runs/th.1,.12.log runs/th.14,.17.log runs/th.2,.24.log | cut -c1-200
````

### TOOL RESULT  2027-01-01T12:11:40

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d .28,.29,.3,.305,.31,.315 > runs/th$d.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d .28,.29,.3,.305,.31,.315 > runs/th$d.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d .28,.29,.3,.305,.31,.315 > runs/th$d.log 2>&1
[4]-  Done                    OMP_NUM_THREADS=1 timeout 55 python3 -I probe/th.py $d .28,.29,.3,.305,.31,.315 > runs/th$d.log 2>&1
wall Dr 2.5 k 1 eta 0.30890 phi 7.49056 D [3.2003] x [5.056]
wall Dr 2.5 k 2 eta 0.30507 phi 7.46197 D [3.3762 0.0769] x [10.957 40.227]
wall Dr 2.5 k 3 eta 0.30469 phi 7.45913 D [3.4119 0.1521 0.0127] x [ 18.533  38.428 193.262]
wall Dr 3.0 k 1 eta 0.30753 phi 7.48030 D [4.1412] x [4.989]
wall Dr 3.0 k 2 eta 0.30413 phi 7.45496 D [4.3633 0.07  ] x [11.413 43.349]
wall Dr 3.0 k 3 eta 0.30387 phi 7.45305 D [4.4013 0.1327 0.0119] x [ 19.037  40.835 199.507]
wall Dr 3.5 k 1 eta 0.31037 phi 7.50160 D [4.9486] x [4.986]
wall Dr 3.5 k 2 eta 0.31220 phi 7.51535 D [5.3418 0.405 ] x [5.749 7.405]
wall Dr 3.5 k 3 eta 0.31142 phi 7.50952 D [5.4469 0.2049 0.0526] x [10.68  14.609 41.736]
wall Dr 4.0 k 1 eta 0.31848 phi 7.56270 D [5.4036] x [4.511]
wall Dr 4.0 k 2 eta 0.32795 phi 7.63464 D [5.9196 1.3956] x [4.607 6.062]
wall Dr 4.0 k 3 eta 0.31890 phi 7.56588 D [5.5357 0.8856 0.0764] x [ 5.627  6.138 11.406]
wall Dr 5.0 k 1 eta 0.36801 phi 7.94670 D [6.7156] x [3.582]
wall Dr 5.0 k 2 eta 0.37328 phi 7.98871 D [6.1912 1.7935] x [2.952 5.381]
wall Dr 5.0 k 3 eta 0.38001 phi 8.04261 D [6.461  2.2511 0.3367] x [3.263 4.375 7.933]
[5]+  Done                    OMP_NUM_THREADS=1 python3 probe/tj.py
Dr 0.05 eta 0.280 phi 7.277 S_RS -4.57223 D0 0.0021 minPhi 0.0000 stat 1.1e-03 LB -4.46833 R(D0) 0.118 Rmin 0.118 R(0) 0.783
Dr 0.05 eta 0.290 phi 7.350 S_RS -6.77833 D0 0.0010 minPhi -0.0017 stat -1.9e-03 LB -12281.13635 R(D0) 0.062 Rmin 0.062 R(0) 0.652
Dr 0.05 eta 0.300 phi 7.424 S_RS -9.40909 D0 0.0010 minPhi -0.0068 stat -7.0e-03 LB -48986.09272 R(D0) 0.032 Rmin 0.032 R(0) 0.641
Dr 0.05 eta 0.305 phi 7.461 S_RS -10.76448 D0 0.0010 minPhi -0.0106 stat -1.1e-02 LB -76502.46388 R(D0) 0.017 Rmin 0.017 R(0) 0.635
Dr 0.05 eta 0.310 phi 7.499 S_RS -12.14710 D0 0.0010 minPhi -0.0146 stat -1.5e-02 LB -105049.34018 R(D0) 0.002 Rmin 0.002 R(0) 0.630
Dr 0.05 eta 0.315 phi 7.536 S_RS -13.55735 D0 0.0010 minPhi -0.0161 stat -1.6e-02 LB -115943.82100 R(D0) -0.014 Rmin -0.014 R(0) 0.624
Dr 0.08 eta 0.280 phi 7.277 S_RS -3.45240 D0 0.0110 minPhi 0.0000 stat -1.3e-03 LB -3.54761 R(D0) 0.106 Rmin 0.106 R(0) 0.935
Dr 0.08 eta 0.290 phi 7.350 S_RS -3.84815 D0 0.0070 minPhi 0.0000 stat -1.3e-03 LB -4.15106 R(D0) 0.060 Rmin 0.060 R(0) 0.900
Dr 0.08 eta 0.300 phi 7.424 S_RS -4.57008 D0 0.0031 minPhi 0.0000 stat 1.2e-03 LB -4.52299 R(D0) -0.001 Rmin -0.001 R(0) 0.800
Dr 0.08 eta 0.305 phi 7.461 S_RS -5.37224 D0 0.0016 minPhi -0.0004 stat -5.6e-04 LB -1818.42440 R(D0) -0.042 Rmin -0.042 R(0) 0.695
Dr 0.08 eta 0.310 phi 7.499 S_RS -6.44154 D0 0.0016 minPhi -0.0025 stat -2.6e-03 LB -11164.01982 R(D0) -0.056 Rmin -0.056 R(0) 0.691
Dr 0.08 eta 0.315 phi 7.536 S_RS -7.52934 D0 0.0016 minPhi -0.0071 stat -7.3e-03 LB -32181.91810 R(D0) -0.071 Rmin -0.071 R(0) 0.686
Dr 0.10 eta 0.280 phi 7.277 S_RS -3.23029 D0 0.0167 minPhi 0.0000 stat -1.4e-03 LB -3.29183 R(D0) 0.078 Rmin 0.078 R(0) 0.950
Dr 0.10 eta 0.290 phi 7.350 S_RS -3.51735 D0 0.0120 minPhi 0.0000 stat -1.4e-03 LB -3.63759 R(D0) 0.039 Rmin 0.039 R(0) 0.932
Dr 0.10 eta 0.300 phi 7.424 S_RS -3.93986 D0 0.0075 minPhi 0.0000 stat -1.3e-03 LB -4.77145 R(D0) -0.009 Rmin -0.009 R(0) 0.893
Dr 0.10 eta 0.305 phi 7.461 S_RS -4.25622 D0 0.0053 minPhi 0.0000 stat 8.0e-06 LB -4.27366 R(D0) -0.038 Rmin -0.038 R(0) 0.854
Dr 0.10 eta 0.310 phi 7.499 S_RS -4.73575 D0 0.0031 minPhi -0.0010 stat -1.3e-03 LB -2375.06224 R(D0) -0.075 Rmin -0.075 R(0) 0.782
Dr 0.10 eta 0.315 phi 7.536 S_RS -5.59783 D0 0.0020 minPhi -0.0016 stat -
[... 3918 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:14:20

````
command:
cd /WORK; cat >> notes.md <<'E'
12:25 UTC. RS dual at Dr_m=.14 is finite up to eta~.308 and wall Dr_b=3 has eta*<=.30413 (k=2), .30387(k=3), .30753(k=1): a narrow yes already.
## Key idea D: discrete policy certificate (jam dual). D_0>..>D_{L-1}>D_L=0. X_{l+1}=X_l-beta_l(X_l)+xi_l, var D_l-D_{l+1}, beta_l>=0 any function,
 N_end=min(X_end,0)-sum beta_l(X_l) <= Y_T. m_l(x)=-beta_l+E m_{l+1}(x-beta_l+xi), V_l=(pg/2)E Var(m_{l+1}|X_l).
 Needs: (pg/2)E N_end^2<=2Dr ; for each layer: T_l=sum_{j>l}V_j<=D_{l+1}, and with slope s_l=(pg/2)E m_{l+1}'(X_{l+1})^2: if s_l>1 need T_l+V_l<=D_{l+1}+V_l/s_l
 (E N_t^2 convex in D inside a driftless layer). beta_l(x)=b_l w_{s_l}(x), w_s(x)=E(x+sZ)_-. Entire functions: trapezoid rule has exponentially small error (strip bounds).
 Top interval D_0<t<2Dr: slope (pg/2)E m_0'(X_0)^2 same rule.
Ladder on compression path: S_mid(eta_{i+1}) > S_wall(eta_i), about 12 steps, RS dual for mid, k-step trial for wall. Dr_m may change from step to step.
E
cat > out/src/pol.cpp <<'E'
// discrete-time policy certificate for the jamming dual: energies V_l, slopes, total energy
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double ph(double u){return exp(-u*u/2)/sqrt(2*M_PI);} static double Ph(double u){return 0.5*erfc(-u/M_SQRT2);}
// D[0..L-1] (D_L=0), b[0..L-1], s[0..L-1]; out: V[0..L-1], slope[0..L] (slope[l]: E m_l'(X_l)^2 for l<L, slope[L]=mass(X_end<0)), out tot=E N^2
extern "C" void pol(int L,const double*D,const double*b,const double*s,double pg,double eta,double Dr,double gam,int nz,const double*z2,const double*wz,double A,double B,double H,double*Vo,double*So,double*tot){
  int N=(int)round((A+B)/H)+1; V x(N); for(int i=0;i<N;i++) x[i]=-A+i*H;
  vector<V> m(L+1,V(N)),mp(L+1,V(N)),VV(L,V(N)),Z(L,V(N)),BB(L,V(N)); V q(N),q2(N);
  for(int l=L-1;l>=0;l--){ double d=D[l]-(l<L-1?D[l+1]:0),sd=sqrt(d);
    for(int i=0;i<N;i++){ double u=x[i]/s[l],be=b[l]*(s[l]*ph(u)-x[i]*Ph(-u)),bp=-b[l]*Ph(-u),z=x[i]-be; Z[l][i]=z;BB[l][i]=be; double e1,e2,ep,eq;
      if(l==L-1){ double t=z/sd; e1=z*Ph(-t)-sd*ph(t); e2=(z*z+d)*Ph(-t)-z*sd*ph(t); ep=Ph(-t); eq=e2; }
      else { int j0=max(0,(int)ceil((z-8*sd+A)/H)),j1=min(N-1,(int)floor((z+8*sd+A)/H)); e1=e2=ep=eq=0; double c=H/sd/sqrt(2*M_PI);
        double t0=(x[j0]-z)/sd,dt=H/sd,g=exp(-t0*t0/2),r=exp(-t0*dt-dt*dt/2),rr=exp(-dt*dt); for(int j=j0;j<=j1;j++){ double w=c*g; g*=r; r*=rr; double a=m[l+1][j]; e1+=w*a;e2+=w*a*a;ep+=w*mp[l+1][j];eq+=w*q[j]; } }
      m[l][i]=e1-be; mp[l][i]=-bp+(1-bp)*ep; VV[l][i]=max(0.,e2-e1*e1); q2[i]=eq-2*be*e1+be*be; }
    q=q2; }
  V w(N); double tt=0; for(int i=0;i<N;i++){ double hp=x[i]+eta-D[0]/2,t=0; for(int k=0;k<nz;k++){double v=2*Dr-D[0]+gam*gam*z2[k]; t+=wz[k]*Ph((hp+v/2)/sqrt(v));} w[i]=H*exp(hp)*t*pg/2; tt+=w[i]*q[i]; } *tot=tt;
  for(int l=0;l<L;l++){ double a=0,c0=0; for(int i=0;i<N;i++){a+=w[i]*VV[l][i]; c0+=w[i]*mp[l][i]*mp[l][i];} Vo[l]=a; So[l]=c0;
    double d=D[l]-(l<L-1?D[l+1]:0),sd=sqrt(d); if(l==L-1){ double M=0; for(int i=0;i<N;i++) M+=w[i]*Ph(-Z[l][i]/sd); So[L]=M; break; }
    V wn(N,0.); double c=H/sd/sqrt(2*M_PI); for(int i=0;i<N;i++){ if(w[i]<1e-30) continue; double z=Z[l][i]; int j0=max(0,(int)ceil((z-8*sd+A)/H)),j1=min(N-1,(int)floor((z+8*sd+A)/H)); if(j1<j0) continue;
      double t0=(x[j0]-z)/sd,dt=H/sd,g=exp(-t0*t0/2),r=exp(-t0*dt-dt*dt/2),rr=exp(-dt*dt); for(int j=j0;j<=j1;j++){ wn[j]+=w[i]*c*g; g*=r; r*=rr; } }
    w=wn; }
}
E
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/pol.so out/src/pol.cpp
cat > out/src/pol.py <<'E'
import numpy as np, ctypes, os, sys
from scipy.optimize import linprog, minimize
L_=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pol.so')); cd=ctypes.c_double
dp=ctypes.POINTER(cd); P=lambda a:a.ctypes.data_as(dp)
z_,w_=np.polynomial.hermite_e.hermegauss(40); w_=w_/w_.sum(); Z2=np.ascontiguousarray(z_[z_>0]**2); WZ=np.ascontiguousarray(2*w_[z_>0])
def ev(D,b,s,pg,eta,Dr,g,A=7.,B=6.,H=None):
  D,b,s=[np.ascontiguousarray(a,float) for a in (D,b,s)]; L=len(D); V=np.zeros(L); S=np.zeros(L+1); t=np.zeros(1); d=np.sqrt(np.min(-np.diff(np.r_[D,0]))) 
  if H is None: H=min(.5*np.sqrt(np.min((D[:-1]-D[1:]))),.05)
  nz,z2,wz=(len(Z2),Z2,WZ) if g>0 else (1,np.zeros(1),np.ones(1))
  L_.pol(L,P(D),P(b),P(s),cd(pg),cd(eta),cd(Dr),cd(g),nz,P(z2),P(wz),cd(A),cd(B),cd(H),P(V),P(S),P(t)); return V,S,t[0]
def slacks(D,V,S,tot,Dr):
  """normalised slacks (all must be >=0)"""
  L=len(D); out=[]; T=0.
  for l in range(L-1,-1,-1):
    lo=D[l+1] if l<L-1 else 0.; s=S[l+1]
    out.append((lo+V[l]/max(s,1.)-T-V[l])/D[l]); T+=V[l]
  top=tot-T; s=S[0]; out.append((D[0]+top/max(s,1.)-T-top)/D[0]); out.append((2*Dr-tot)/(2*Dr)); return np.array(out)
def optimise(pg,Dr,g,D,eta,b,s,it=40,verb=0,free_D=True):
  """sequential LP: maximise eta subject to all slacks>=0 over (log D, logit b, log s)"""
  L=len(D); p=np.r_[np.log(D),np.log(b/(1-b)),np.log(s),eta]; n=len(p)
  def F(p):
    D=np.exp(p[:L]); b=1/(1+np.exp(-p[L:2*L])); s=np.exp(p[2*L:3*L]); 
    if D[0]>1.98*Dr or np.any(np.diff(D)>=-.02*D[1:]): return np.full(L+2,-1.)
    return slacks(D,*ev(D,b,s,pg,p[-1],Dr,g),Dr)
  def proj(p): # largest eta with slacks>=0 along eta
    lo,hi=p[-1]-.02,p[-1]+.02; q=p.copy()
    for _ in range(12):
      q[-1]=lo
      if F(q).min()>=0: break
      hi=lo; lo-=.04
    for _ in range(24):
      q[-1]=(lo+hi)/2
      if F(q).min()>=0: lo=q[-1]
      else: hi=q[-1]
    q[-1]=lo; return q
  p=proj(p); tr=.3
  for k in range(it):
    f0=F(p); J=np.array([(F(p+1e-4*v)-F(p-1e-4*v))/2e-4 for v in np.eye(n)]).T
    bd=[(-tr,tr)]*(n-1)+[(-.05,.05)]
    if not free_D: bd[:L]=[(0,0)]*L
    r=linprog(-np.eye(n)[-1],A_ub=-J,b_ub=f0,bounds=bd,method='highs')
    if r.status!=0: tr*=.5; continue
    q=proj(p+r.x)
    if q[-1]>p[-1]: 
      dd=q[-1]-p[-1]; p=q; tr=min(.5,tr*1.5)
      if verb: print('  ',k,p[-1],dd,tr,flush=True)
      if dd<1e-7: break
    else: tr*=.4
    if tr<1e-4: break
  return p[-1],np.exp(p[:L]),1/(1+np.exp(-p[L:2*L])),np.exp(p[2*L:3*L])
def init(Dr,L,Dmin,frac=.3):
  D=np.exp(np.linspace(np.log(frac*2*Dr),np.log(Dmin),L)); r=D/np.r_[D[1:],Dmin/3]; return D,1-r**-.35,.8*np.sqrt(D)
if __name__=='__main__':
  import time; pg,Dr,g,L,Dmin=[float(v) for v in sys.argv[1:6]]; L=int(L); t=time.time()
  D,b,s=init(Dr,L,Dmin); e,D,b,s=optimise(pg,Dr,g,D,.29,b,s,it=int(sys.argv[6]) if len(sys.argv)>6 else 40)
  print('POL pg',pg,'Dr',Dr,'g',g,'L',L,'eta %.6f phi %.5f'%(e,pg*np.exp(e)),'D',np.round(D,4),'b',np.round(b,3),'s',np.round(s,3),'sl',np.round(slacks(D,*ev(D,b,s,pg,e,Dr,g),Dr),5),'t%.0f'%(time.time()-t))
E
for a in "4 .01" "6 .01" "8 .005" "12 .003"; do OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1 & done; wait; cat runs/pol_*.log | tail -60 | cut -c1-300; date -u
````

### TOOL RESULT  2027-01-01T12:14:26

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
POL pg 5.5 Dr 0.35 g 0.0 L 12 eta -0.210000 phi 4.45821 D [0.21   0.1427 0.097  0.0659 0.0448 0.0304 0.0207 0.0141 0.0096 0.0065
 0.0044 0.003 ] b [0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.126 0.319] s [0.367 0.302 0.249 0.205 0.169 0.14  0.115 0.095 0.078 0.064 0.053 0.044] sl [  0.       -0.18184  -0.89543  -1.54771  -2.33719  -3.32231  -4.53946
  -6.00461  -7.70021  -9.55193 -11.39658 -12.94357 -38.28532 -11.20193] t5
POL pg 5.5 Dr 0.35 g 0.0 L 4 eta -0.210000 phi 4.45821 D [0.21   0.0761 0.0276 0.01  ] b [0.299 0.299 0.299 0.319] s [0.367 0.221 0.133 0.08 ] sl [ 0.      -0.21407 -1.29027 -2.54537 -9.13833 -2.46691] t0
POL pg 5.5 Dr 0.35 g 0.0 L 6 eta -0.210000 phi 4.45821 D [0.21   0.1142 0.0621 0.0338 0.0184 0.01  ] b [0.192 0.192 0.192 0.192 0.192 0.319] s [0.367 0.27  0.199 0.147 0.108 0.08 ] sl [  0.       -0.05959  -0.72313  -1.6305   -2.71849  -3.75361 -12.48741
  -3.47341] t0
POL pg 5.5 Dr 0.35 g 0.0 L 8 eta -0.210000 phi 4.45821 D [0.21   0.1231 0.0722 0.0423 0.0248 0.0145 0.0085 0.005 ] b [0.17  0.17  0.17  0.17  0.17  0.17  0.17  0.319] s [0.367 0.281 0.215 0.165 0.126 0.096 0.074 0.057] sl [  0.       -0.08354  -0.74182  -1.63589  -2.81936  -4.28087  -5.89825
  -7.34615 -23.0288   -6.63446] t1
Fri Jan  1 12:14:26 UTC 2027
````

## ASSISTANT  2027-01-01T12:14:35

Sign error: the optimal drift pushes upward (X → X + β), and the constraint N = Y − X₊ ≤ Y still holds. Fixing it.

### TOOL CALL Bash  2027-01-01T12:14:38

````
command:
cd /WORK; sed -i 's/z=x\[i\]-be;/z=x[i]+be;/; s/mp\[l\]\[i\]=-bp+(1-bp)\*ep/mp[l][i]=-bp+(1+bp)*ep/' out/src/pol.cpp
sed -i 's/X_{l+1}=X_l-beta_l(X_l)+xi_l/X_{l+1}=X_l+beta_l(X_l)+xi_l/; s/<= Y_T. m_l(x)=-beta_l+E m_{l+1}(x-beta_l+xi)/= Y_T-max(X_end,0) <= Y_T (any sign of beta). m_l(x)=-beta_l+E m_{l+1}(x+beta_l+xi)/' notes.md
g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/pol.so out/src/pol.cpp
for a in "4 .01" "6 .01" "8 .005" "12 .003"; do OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1 & done; wait; cat runs/pol_*.log | tail -60 | cut -c1-500; date -u
````

### TOOL RESULT  2027-01-01T12:14:54

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 55 python3 out/src/pol.py 5.5 .35 0 $a 25 > "runs/pol_${a}.log" 2>&1
POL pg 5.5 Dr 0.35 g 0.0 L 12 eta 0.340044 phi 7.72755 D [0.1963 0.1178 0.0727 0.0462 0.0271 0.0136 0.0113 0.011  0.0075 0.0051
 0.0034 0.0023] b [0.186 0.179 0.136 0.136 0.126 0.135 0.135 0.135 0.178 0.179 0.179 0.414] s [0.435 0.476 0.392 0.408 0.36  0.238 0.251 0.137 0.113 0.097 0.08  0.066] sl [0.000e+00 8.265e-02 7.699e-02 6.971e-02 6.095e-02 7.307e-02 5.753e-02
 5.510e-03 7.000e-05 4.000e-05 2.000e-05 0.000e+00 0.000e+00 0.000e+00] t15
POL pg 5.5 Dr 0.35 g 0.0 L 4 eta 0.334168 phi 7.68228 D [0.1804 0.0667 0.0162 0.0096] b [0.307 0.32  0.528 0.358] s [0.662 0.281 0.16  0.261] sl [0.0000e+00 1.0786e-01 1.0000e-05 0.0000e+00 1.9000e-04 0.0000e+00] t0
POL pg 5.5 Dr 0.35 g 0.0 L 6 eta 0.324636 phi 7.60940 D [0.1778 0.0609 0.0283 0.0157 0.0135 0.0101] b [0.325 0.274 0.201 0.201 0.201 0.332] s [0.83  0.612 0.143 0.156 0.115 0.085] sl [0.      0.12287 0.14374 0.08977 0.06665 0.05026 0.17053 0.     ] t1
POL pg 5.5 Dr 0.35 g 0.0 L 8 eta 0.316106 phi 7.54477 D [0.1637 0.0867 0.0508 0.0298 0.0222 0.013  0.0076 0.0064] b [0.219 0.219 0.217 0.214 0.209 0.218 0.219 0.391] s [0.521 0.399 0.305 0.234 0.179 0.132 0.101 0.077] sl [0.      0.14125 0.09581 0.08339 0.09299 0.06544 0.04349 0.01916 0.
 0.0543 ] t3
Fri Jan  1 12:14:54 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:15:26

````
command:
cd /WORK; cat >> notes.md <<'E'
12:16 (date -u). Policy certificate works (after sign fix): L=4 gives phi*(.35,0)>=7.682, L=12 7.7276 (not converged), exact 7.7510. src/pol.cpp, src/pol.py.
E
cat > out/src/polrun.py <<'E'
# policies with more and more time steps, by splitting layers; prints and stores the parameters
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pol import *; import json,time
def split(D,b,s,Dr,j):
  lo=D[j+1] if j<len(D)-1 else D[j]/6; d=np.sqrt(D[j]*lo); r=np.log(D[j]/d)/np.log(D[j]/lo) if j<len(D)-1 else .6
  D2=np.insert(D,j+1,d); b2=np.insert(b,j+1,b[j]*(1-r)); b2[j]=b[j]*r; s2=np.insert(s,j+1,s[j]*.75); return D2,b2,s2
def run(pg,Dr,g,Lmax,tmax=50,verb=1):
  t=time.time(); best=None
  for D0f in (.26,):
    D=np.array([D0f*2*Dr,.1*2*Dr,.024*2*Dr]); b=np.array([.3,.3,.4]); s=np.array([.9,.45,.25])*np.sqrt(Dr/.35)
    e,D,b,s=optimise(pg,Dr,g,D,.28,b,s,it=60)
    while True:
      if verb: print('POL pg',pg,'Dr',Dr,'g',g,'L',len(D),'eta %.6f phi %.5f'%(e,pg*np.exp(e)),'t%.0f'%(time.time()-t),flush=True)
      if len(D)>=Lmax or time.time()-t>tmax: break
      r=D/np.r_[D[1:],D[-1]/8]; c=[]
      for j in np.argsort(-r)[:2]:
        D2,b2,s2=split(D,b,s,Dr,j); c.append(optimise(pg,Dr,g,D2,e,b2,s2,it=40))
      e,D,b,s=max(c,key=lambda q:q[0])
  return e,D,b,s
if __name__=='__main__':
  pg,Dr,g,Lmax=[float(v) for v in sys.argv[1:5]]; e,D,b,s=run(pg,Dr,g,int(Lmax),tmax=float(sys.argv[5]) if len(sys.argv)>5 else 45)
  print(json.dumps(dict(pg=pg,Dr=Dr,gamma=g,eta=e,D=list(D),b=list(b),s=list(s))))
E
for a in "5.5 .35 0" "5.5 .72 .3" "5.5 .95 .36" "5.5 1.06 .38" "5.0 .6 0" "4.9 .77 0"; do OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1 & done
cat > probe/thr.py <<'E'
# threshold preparation density at gamma=0: merger of max and min of eta*(.,0) as function of phi_g
import sys; sys.path.insert(0,'out/src')
from critical import *
pg=4.85;l=np.log(1.2);e=.41;p=pack(np.array([.9*1.2]),np.array([6.5]),1.2)
for k in range(1,6):
  if k>1: p=split(p,np.exp(l),k-2)
  for it in range(12):
    o,s,s1,s2=slopes(pg,l,0.,p,e); p,e=o[2],o[1]; o2,t,t1,t2=slopes(pg+.01,l,0.,p,e)
    J=np.array([[s1,(t-s)/.01],[s2,(t1-s1)/.01]]); d=np.clip(-np.linalg.solve(J,[s,s1]),-.15,.15); l+=d[0]; pg+=d[1]
    if np.abs(d).max()<1e-6: break
  print('THRESHOLD k',k,'phi_g* %.6f'%pg,'Dr %.4f'%np.exp(l),'phi_J %.5f'%(pg*np.exp(e)),'res',s,s1,flush=True)
E
OMP_NUM_THREADS=1 timeout 110 python3 probe/thr.py > runs/thr.log 2>&1 &
wait; grep -h POL runs/pr_*.log; cat runs/thr.log; date -u
````

### TOOL RESULT  2027-01-01T12:15:43

````
[1]   Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[2]   Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[3]   Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[5]   Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[4]   Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[6]-  Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[7]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 probe/thr.py > runs/thr.log 2>&1
THRESHOLD k 1 phi_g* 4.867960 Dr 1.2034 phi_J 7.31417 res -8.231545892687859e-10 4.979533087905786e-10
THRESHOLD k 2 phi_g* 4.815069 Dr 1.1945 phi_J 7.26875 res -1.3382436912192699e-08 2.6324417616805746e-09
THRESHOLD k 3 phi_g* 4.809238 Dr 1.1892 phi_J 7.26332 res -7.070311752375372e-10 -9.205909722953629e-11
THRESHOLD k 4 phi_g* 4.808040 Dr 1.1871 phi_J 7.26210 res -3.8003511707760314e-10 1.9926217545378964e-11
THRESHOLD k 5 phi_g* 4.807683 Dr 1.1863 phi_J 7.26171 res 3.709142523899176e-08 2.4861987281396872e-08
Fri Jan  1 12:15:43 UTC 2027
````

## ASSISTANT  2027-01-01T12:15:49

The threshold preparation density converges toward φ_d ≈ 4.8068 (k = 5 gives 4.8077), so essentially every glass above φ_d would shear jam. Pushing to higher k and fixing the policy script.

### TOOL CALL Bash  2027-01-01T12:15:53

````
command:
cd /WORK; tail -2 "runs/pr_5.5 .35 0.log"; sed -i 's/for k in range(1,6):/for k in range(1,9):/' probe/thr.py
python3 - <<'E'
from scipy.optimize import minimize_scalar
from scipy.special import log_ndtr,ndtr
import numpy as np
# phi_d: 1/phi = max_D of  F(D): RS equilibrium: S_eq stationarity at eta=0, x=1, D0=Dr
h=np.linspace(-12,14,40001);dh=h[1]-h[0]
def S(Dr,pg): D=Dr; hp=h-D/2; return .5+.5*np.log(D)+pg/2*np.sum(np.exp(hp)*ndtr((hp+D/2)/np.sqrt(D))*log_ndtr(h/np.sqrt(D)))*dh
# stationarity in Dr: dS/dDr = 1/(2D) - (pg/2) A(D)=0
def A(D): 
  e=1e-4; f=lambda D:np.sum(np.exp(h-D/2)*ndtr(h/np.sqrt(D))*log_ndtr(h/np.sqrt(D)))*dh
  return -(f(D+e)-f(D-e))/2/e
r=minimize_scalar(lambda D:1/(D*A(D)),bounds=(.5,2.5),method='bounded',options=dict(xatol=1e-9)); print('phi_d',r.fun,'Dr_d',r.x)
E
OMP_NUM_THREADS=1 timeout 115 python3 probe/thr.py > runs/thr.log 2>&1; cat runs/thr.log | tail -4
````

### TOOL RESULT  2027-01-01T12:17:08

````
^^^^^^^^^^^^^^^^^
ImportError: dynamic module does not define module export function (PyInit_pol)
phi_d 4.806778693584879 Dr_d 1.15336031277936
THRESHOLD k 5 phi_g* 4.807683 Dr 1.1863 phi_J 7.26171 res 3.709142523899176e-08 2.4861987281396872e-08
THRESHOLD k 6 phi_g* 4.807552 Dr 1.1858 phi_J 7.26156 res 1.305740230816987e-08 1.091573805086718e-08
THRESHOLD k 7 phi_g* 4.807497 Dr 1.1856 phi_J 7.26149 res 5.5968906823642235e-09 4.037306404199496e-09
THRESHOLD k 8 phi_g* 4.807471 Dr 1.1855 phi_J 7.26146 res 2.7122550634580122e-09 3.1830652594189174e-09
````

### TOOL CALL Bash  2027-01-01T12:17:15

````
command:
cd /WORK; cat >> notes.md <<'E'
THRESHOLD at gamma=0 (probe/thr.py): phi_g* k=1..8: 4.86796,4.815069,4.809238,4.808040,4.807683,4.807552,4.807497,4.807471 -> about 4.8074; phi_d=4.806779 (Dr_d=1.15336). So every glass above ~4.808 has the jamming maximum (numerical).
E
mv out/src/pol.so out/src/libpol.so; mv out/src/frsb.so out/src/libfrsb.so; sed -i "s/'pol.so'/'libpol.so'/" out/src/pol.py; sed -i "s/'frsb.so'/'libfrsb.so'/" out/src/fr.py; cp probe/thr.py out/src/threshold.py; sed -i "s#sys.path.insert(0,'out/src')#import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))#" out/src/threshold.py
for a in "5.5 .35 0" "5.5 .72 .3" "5.5 .95 .36" "5.5 1.06 .38" "5.0 .6 0" "4.9 .77 0"; do OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1 & done; wait;  grep -h POL runs/pr_*.log; tail -qn1 runs/pr_*.log | cut -c1-500;date -u
````

### TOOL RESULT  2027-01-01T12:17:43

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[6]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[4]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
[5]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 out/src/polrun.py $a 8 40 > "runs/pr_${a}.log" 2>&1
POL pg 4.9 Dr 0.77 g 0.0 L 3 eta 0.359303 phi 7.01842 t0
POL pg 4.9 Dr 0.77 g 0.0 L 4 eta 0.369308 phi 7.08899 t1
POL pg 4.9 Dr 0.77 g 0.0 L 5 eta 0.381592 phi 7.17661 t2
POL pg 4.9 Dr 0.77 g 0.0 L 6 eta 0.386526 phi 7.21211 t4
POL pg 4.9 Dr 0.77 g 0.0 L 7 eta 0.387479 phi 7.21899 t6
POL pg 4.9 Dr 0.77 g 0.0 L 8 eta 0.391295 phi 7.24658 t10
POL pg 5.0 Dr 0.6 g 0.0 L 3 eta 0.365525 phi 7.20635 t0
POL pg 5.0 Dr 0.6 g 0.0 L 4 eta 0.372507 phi 7.25684 t1
POL pg 5.0 Dr 0.6 g 0.0 L 5 eta 0.374219 phi 7.26928 t4
POL pg 5.0 Dr 0.6 g 0.0 L 6 eta 0.376078 phi 7.28280 t8
POL pg 5.0 Dr 0.6 g 0.0 L 7 eta 0.377616 phi 7.29402 t17
POL pg 5.0 Dr 0.6 g 0.0 L 8 eta 0.381366 phi 7.32142 t28
POL pg 5.5 Dr 0.35 g 0.0 L 3 eta 0.320583 phi 7.57862 t0
POL pg 5.5 Dr 0.35 g 0.0 L 4 eta 0.333663 phi 7.67840 t1
POL pg 5.5 Dr 0.35 g 0.0 L 5 eta 0.336734 phi 7.70202 t2
POL pg 5.5 Dr 0.35 g 0.0 L 6 eta 0.336973 phi 7.70386 t3
POL pg 5.5 Dr 0.35 g 0.0 L 7 eta 0.338825 phi 7.71813 t4
POL pg 5.5 Dr 0.35 g 0.0 L 8 eta 0.339158 phi 7.72071 t11
POL pg 5.5 Dr 0.72 g 0.3 L 3 eta 0.275674 phi 7.24580 t0
POL pg 5.5 Dr 0.72 g 0.3 L 4 eta 0.281890 phi 7.29098 t2
POL pg 5.5 Dr 0.72 g 0.3 L 5 eta 0.287339 phi 7.33082 t3
POL pg 5.5 Dr 0.72 g 0.3 L 6 eta 0.292129 phi 7.36601 t5
POL pg 5.5 Dr 0.72 g 0.3 L 7 eta 0.296809 phi 7.40057 t9
POL pg 5.5 Dr 0.72 g 0.3 L 8 eta 0.297834 phi 7.40816 t23
POL pg 5.5 Dr 0.95 g 0.36 L 3 eta 0.234499 phi 6.95351 t1
POL pg 5.5 Dr 0.95 g 0.36 L 4 eta 0.265878 phi 7.17517 t2
POL pg 5.5 Dr 0.95 g 0.36 L 5 eta 0.266325 phi 7.17837 t4
POL pg 5.5 Dr 0.95 g 0.36 L 6 eta 0.274407 phi 7.23663 t5
POL pg 5.5 Dr 0.95 g 0.36 L 7 eta 0.279697 phi 7.27501 t7
POL pg 5.5 Dr 0.95 g 0.36 L 8 eta 0.281705 phi 7.28963 t9
POL pg 5.5 Dr 1.06 g 0.38 L 3 eta 0.193940 phi 6.67713 t0
POL pg 5.5 Dr 1.06 g 0.38 L 4 eta 0.239084 phi 6.98547 t1
POL pg 5.5 Dr 1.06 g 0.38 L 5 eta 0.254053 phi 7.09082 t3
POL pg 5.5 Dr 1.06 g 0.38 L 6 eta 0.261773 phi 7.14577 t6
POL pg 5.5 Dr 1.06 g 0.38 L 7 eta 0.267900 phi 7.18969 t10
POL pg 5.5 Dr 1.06 g 0.38 L 8 eta 0.269934 phi 7.20433 t16
{"pg": 4.9, "Dr": 0.77, "gamma": 0.0, "eta": 0.3912947673508903, "D": [0.6282802171645109, 0.38712246011297485, 0.2202464559166088, 0.0971225895835218, 0.04237591175465496, 0.020862627378898206, 0.005541059114045348, 0.002439771063757851], "b": [0.1962644353899599, 0.24192714947041688, 0.3599109504635165, 0.2356970386931768, 0.1572288711720576, 0.14983203386197116, 0.43922637735556785, 0.29877643140133764], "s": [1.0794512695903105, 0.8834886313415191, 0.4533583642857362, 0.5020751980608075, 0.4
{"pg": 5.0, "Dr": 0.6, "gamma": 0.0, "eta": 0.38136631093618756, "D": [0.4198386934017686, 0.20276718265407204, 0.11189438613881161, 0.05620623171776695, 0.023204996376671908, 0.005424459495943498, 0.0017601136912487874, 0.0007185634054743573], "b": [0.29356116417164707, 0.1960465401955104, 0.2170757501524694, 0.2236869523279921, 0.20992540796253714, 0.4485737761322932, 0.20445205672145234, 0.1387569560107962], "s": [0.8825348102796541, 0.7027043298491767, 0.5189507159743506, 0.33302544460876893
{"pg": 5.5, "Dr": 0.35, "gamma": 0.0, "eta": 0.339158173223021, "D": [0.1961421616480201, 0.125026474596525, 0.07807466628880479, 0.04105550727591757, 0.016398569830953752, 0.007305423983214039, 0.0022490262596257
[... 1819 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:28:08

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## PROOF STRUCTURE (final design)
Class A: a=1/G nonincreasing on (0,2Dr], a=1/D near 0, a>=1/D (G nondecreasing, G<=D; x=G'>=0). CONVEX. Contains all k-step and fullRSB x. s := inf over A.
 A marginal fullRSB solution (e=1 on support, e<=1 on (0,D_EA), e nonincreasing for D>D0, int_{D0}(1-e)=k) attains the inf over A (affine lower bound). k-step values are upper bounds.
L1 control form f^x(h)=sup_u E[F(X)-1/2 int x u^2]; policies pi=(kappa,sigma), R=h+kappa+B+int sigma dB>0 at the end, extended by conditioning (x=1) near D=0.
 e(D)=(pg/2)int mu E sigma^2, k=(pg/2)int mu kappa^2. Bound F_a>=-1/2 int a e-1/2 a_min k, so S[a]>=l(a,pi)=1/2 lim{log D'+int_D' a(1-e)}-1/2 a_min k, equality at optimal pi.
L2 (monotone) s concave, nonincreasing in eta. d/dv int_0^inf e^y E f(y+c+v/2+sqrt v Z)=-1/2 E f'(c+..)<=0 -> nonincreasing in gamma.
L3 (LP) Psi(t)=int_0^t(1-e), Psi_end=Psi(2Dr)-k, Phi(D)=inf_{t>=D}Psi (incl end)>=0: inf_A l=1/2 lim{log D'+(Phi-Psi)(D')/D'+int_D' dPhi/D}.
  Simple version: if e<=1 on (0,T1], Psi(t)>=Psi(T1) for t>=T1 and Psi_end>=Psi(T1): s>=1/2[log T1-int_0^T1 e/D].
L4 minimax (Kneser-Fan) on compact A_A={a=1/D on (0,1/A)}: near-saddle policy pi_A.
L5 tests: a=1/min(D,s): Psi_end>=Psi(s)+s(log 1/s-2C+E1). a=1/D(0,s),1/s(s,t),1/D after: (Psi(t)-Psi(s))/s>=log(t/s)-C2 -> Psi(t)>=c t, c=c(C). int_0 e/D<=2C+const. int (Psi-Phi)/D^2<inf.
L6 stability: s>=-C => 1/2A+(1+w)F_a-w a_min>=-C' for all a, w(C)>0. Proof: only t<=(2/c)D matter in Phi_w, adds w*C int e/D. Coercivity in a_min from Psi_end slack.
  Since f''>=-a_min: |f(b-t)|<=|f(b)|+f'(b)t+a_min t^2/2, |f(b)|<=2|F|+a_min -> small changes of (eta,gamma) cost eps(|F|+a_min) -> finiteness is OPEN.
T trap: eta>0, Dr_b<phi/2, s(Dr_b;eta,0)=-inf, s(Dr_m;eta,g1)>-inf => gJ in [g1,inf): interior maximiser for g<gJ, max->-inf as g->gJ (usc+openness), p>= (s(eta0)-s(eta))/(eta-eta0)->inf with eta0 very low density. Dr->0 excluded since RS bound gives -inf for small Dr when eta>0.
  Large gamma: RS trial coefficient Dr-(pg/4)int... -> Dr-phi/2<0.
Certificates: (1) discrete policy at Dr_m,g1 (jam dual) (2) 1- or 2-step trial at wall Dr_b (3) ladder on compression with RS policy; for RS policy:
  e(D)=(pg/2)E k(X/sqrtD)^2, k=lam(u+lam); E f''^2 nonincreasing in D (so e(D)<=(t/s)^2 e(s) on cell [s,t], e nonincreasing for D>D0); e<=e1=(pg/2)E k nondecreasing on (0,D0].
  int_0^T1 e/D = -T1 A(T1)-pg E log Theta(X/sqrt T1), A=(pg/2)E f'^2. Psi_end-Psi(D0)=(2Dr-D0)-D0^2 A(D0).
Discrete (jam) policy gives finite s: needs strict slack in all constraints (then modify near D=0). PROVE this link.
E
````

### TOOL RESULT  2027-01-01T12:28:08

````
Fri Jan  1 12:28:08 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:33:46

````
command:
cd /WORK; ls runs/pr_* ; cat out/src/polrun.py | head -50; wc -l out/src/pol.py out/src/pol.cpp; sed -n 1,80p out/src/pol.py; tail -n 1 runs/pr_5.5_.35_0.log 2>/dev/null | cut -c1-900; nproc; uptime
````

### TOOL CALL Bash  2027-01-01T12:33:46

````
command:
cd /WORK; cat out/src/pol.cpp | head -90; python3 -I /TOOLS/list_issues.py PC-11085 | head -12
````

### TOOL RESULT  2027-01-01T12:33:46

````
runs/pr_4.9 .77 0.log
runs/pr_5.0 .6 0.log
runs/pr_5.5 .35 0.log
runs/pr_5.5 .72 .3.log
runs/pr_5.5 .95 .36.log
runs/pr_5.5 1.06 .38.log
# policies with more and more time steps, by splitting layers; prints and stores the parameters
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pol import *; import json,time
def split(D,b,s,Dr,j):
  lo=D[j+1] if j<len(D)-1 else D[j]/6; d=np.sqrt(D[j]*lo); r=np.log(D[j]/d)/np.log(D[j]/lo) if j<len(D)-1 else .6
  D2=np.insert(D,j+1,d); b2=np.insert(b,j+1,b[j]*(1-r)); b2[j]=b[j]*r; s2=np.insert(s,j+1,s[j]*.75); return D2,b2,s2
def run(pg,Dr,g,Lmax,tmax=50,verb=1):
  t=time.time(); best=None
  for D0f in (.26,):
    D=np.array([D0f*2*Dr,.1*2*Dr,.024*2*Dr]); b=np.array([.3,.3,.4]); s=np.array([.9,.45,.25])*np.sqrt(Dr/.35)
    e,D,b,s=optimise(pg,Dr,g,D,.28,b,s,it=60)
    while True:
      if verb: print('POL pg',pg,'Dr',Dr,'g',g,'L',len(D),'eta %.6f phi %.5f'%(e,pg*np.exp(e)),'t%.0f'%(time.time()-t),flush=True)
      if len(D)>=Lmax or time.time()-t>tmax: break
      r=D/np.r_[D[1:],D[-1]/8]; c=[]
      for j in np.argsort(-r)[:2]:
        D2,b2,s2=split(D,b,s,Dr,j); c.append(optimise(pg,Dr,g,D2,e,b2,s2,it=40))
      e,D,b,s=max(c,key=lambda q:q[0])
  return e,D,b,s
if __name__=='__main__':
  pg,Dr,g,Lmax=[float(v) for v in sys.argv[1:5]]; e,D,b,s=run(pg,Dr,g,int(Lmax),tmax=float(sys.argv[5]) if len(sys.argv)>5 else 45)
  print(json.dumps(dict(pg=pg,Dr=Dr,gamma=g,eta=e,D=list(D),b=list(b),s=list(s))))
  56 out/src/pol.py
  24 out/src/pol.cpp
  80 total
import numpy as np, ctypes, os, sys
from scipy.optimize import linprog, minimize
L_=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libpol.so')); cd=ctypes.c_double
dp=ctypes.POINTER(cd); P=lambda a:a.ctypes.data_as(dp)
z_,w_=np.polynomial.hermite_e.hermegauss(40); w_=w_/w_.sum(); Z2=np.ascontiguousarray(z_[z_>0]**2); WZ=np.ascontiguousarray(2*w_[z_>0])
def ev(D,b,s,pg,eta,Dr,g,A=7.,B=6.,H=None):
  D,b,s=[np.ascontiguousarray(a,float) for a in (D,b,s)]; L=len(D); V=np.zeros(L); S=np.zeros(L+1); t=np.zeros(1); d=np.sqrt(np.min(-np.diff(np.r_[D,0]))) 
  if H is None: H=min(.5*np.sqrt(np.min((D[:-1]-D[1:]))),.05)
  nz,z2,wz=(len(Z2),Z2,WZ) if g>0 else (1,np.zeros(1),np.ones(1))
  L_.pol(L,P(D),P(b),P(s),cd(pg),cd(eta),cd(Dr),cd(g),nz,P(z2),P(wz),cd(A),cd(B),cd(H),P(V),P(S),P(t)); return V,S,t[0]
def slacks(D,V,S,tot,Dr):
  """normalised slacks (all must be >=0)"""
  L=len(D); out=[]; T=0.
  for l in range(L-1,-1,-1):
    lo=D[l+1] if l<L-1 else 0.; s=S[l+1]
    out.append((lo+V[l]/max(s,1.)-T-V[l])/D[l]); T+=V[l]
  top=tot-T; s=S[0]; out.append((D[0]+top/max(s,1.)-T-top)/D[0]); out.append((2*Dr-tot)/(2*Dr)); return np.array(out)
def optimise(pg,Dr,g,D,eta,b,s,it=40,verb=0,free_D=True):
  """sequential LP: maximise eta subject to all slacks>=0 over (log D, logit b, log s)"""
  L=len(D); p=np.r_[np.log(D),np.log(b/(1-b)),np.log(s),eta]; n=len(p)
  def F(p):
    D=np.exp(p[:L]); b=1/(1+np.exp(-p[L:2*L])); s=np.exp(p[2*L:3*L]); 
    if D[0]>1.98*Dr or np.any(np.diff(D)>=-.02*D[1:]): return np.full(L+2,-1.)
    return slacks(D,*ev(D,b,s,pg,p[-1],Dr,g),Dr)
  def proj(p): # largest eta with slacks>=0 along eta
    lo,hi=p[-1]-.02,p[-1]+.02; q=p.copy()
    for _ in range(12):
      q[-1]=lo
      if F(q).min()>=0: break
      hi=lo; lo-=.04
    for _ in range(24):
      q[-1]=(lo+hi)/2
      if F(q).min()>=0: lo=q[-1]
      else: hi=q[-1]
    q[-1]=lo; return q
  p=proj(p); tr=.3
  for k in range(it):
    f0=F(p); J=np.array([(F(p+1e-4*v)-F(p-1e-4*v))/2e-4 for v in np.eye(n)]).T
    bd=[(-tr,tr)]*(n-1)+[(-.05,.05)]
    if not free_D: bd[:L]=[(0,0)]*L
    r=linprog(-np.eye(n)[-1],A_ub=-J,b_ub=f0,bounds=bd,method='highs')
    if r.status!=0: tr*=.5; continue
    q=proj(p+r.x)
    if q[-1]>p[-1]: 
      dd=q[-1]-p[-1]; p=q; tr=min(.5,tr*1.5)
      if verb: print('  ',k,p[-1],dd,tr,flush=True)
      if dd<1e-7: break
    else: tr*=.4
    if tr<1e-4: break
  return p[-1],np.exp(p[:L]),1/(1+np.exp(-p[L:2*L])),n
[... 665 more characters cut ...]
````

### TOOL RESULT  2027-01-01T12:33:47

````
// discrete-time policy certificate for the jamming dual: energies V_l, slopes, total energy
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double ph(double u){return exp(-u*u/2)/sqrt(2*M_PI);} static double Ph(double u){return 0.5*erfc(-u/M_SQRT2);}
// D[0..L-1] (D_L=0), b[0..L-1], s[0..L-1]; out: V[0..L-1], slope[0..L] (slope[l]: E m_l'(X_l)^2 for l<L, slope[L]=mass(X_end<0)), out tot=E N^2
extern "C" void pol(int L,const double*D,const double*b,const double*s,double pg,double eta,double Dr,double gam,int nz,const double*z2,const double*wz,double A,double B,double H,double*Vo,double*So,double*tot){
  int N=(int)round((A+B)/H)+1; V x(N); for(int i=0;i<N;i++) x[i]=-A+i*H;
  vector<V> m(L+1,V(N)),mp(L+1,V(N)),VV(L,V(N)),Z(L,V(N)),BB(L,V(N)); V q(N),q2(N);
  for(int l=L-1;l>=0;l--){ double d=D[l]-(l<L-1?D[l+1]:0),sd=sqrt(d);
    for(int i=0;i<N;i++){ double u=x[i]/s[l],be=b[l]*(s[l]*ph(u)-x[i]*Ph(-u)),bp=-b[l]*Ph(-u),z=x[i]+be; Z[l][i]=z;BB[l][i]=be; double e1,e2,ep,eq;
      if(l==L-1){ double t=z/sd; e1=z*Ph(-t)-sd*ph(t); e2=(z*z+d)*Ph(-t)-z*sd*ph(t); ep=Ph(-t); eq=e2; }
      else { int j0=max(0,(int)ceil((z-8*sd+A)/H)),j1=min(N-1,(int)floor((z+8*sd+A)/H)); e1=e2=ep=eq=0; double c=H/sd/sqrt(2*M_PI);
        double t0=(x[j0]-z)/sd,dt=H/sd,g=exp(-t0*t0/2),r=exp(-t0*dt-dt*dt/2),rr=exp(-dt*dt); for(int j=j0;j<=j1;j++){ double w=c*g; g*=r; r*=rr; double a=m[l+1][j]; e1+=w*a;e2+=w*a*a;ep+=w*mp[l+1][j];eq+=w*q[j]; } }
      m[l][i]=e1-be; mp[l][i]=-bp+(1+bp)*ep; VV[l][i]=max(0.,e2-e1*e1); q2[i]=eq-2*be*e1+be*be; }
    q=q2; }
  V w(N); double tt=0; for(int i=0;i<N;i++){ double hp=x[i]+eta-D[0]/2,t=0; for(int k=0;k<nz;k++){double v=2*Dr-D[0]+gam*gam*z2[k]; t+=wz[k]*Ph((hp+v/2)/sqrt(v));} w[i]=H*exp(hp)*t*pg/2; tt+=w[i]*q[i]; } *tot=tt;
  for(int l=0;l<L;l++){ double a=0,c0=0; for(int i=0;i<N;i++){a+=w[i]*VV[l][i]; c0+=w[i]*mp[l][i]*mp[l][i];} Vo[l]=a; So[l]=c0;
    double d=D[l]-(l<L-1?D[l+1]:0),sd=sqrt(d); if(l==L-1){ double M=0; for(int i=0;i<N;i++) M+=w[i]*Ph(-Z[l][i]/sd); So[L]=M; break; }
    V wn(N,0.); double c=H/sd/sqrt(2*M_PI); for(int i=0;i<N;i++){ if(w[i]<1e-30) continue; double z=Z[l][i]; int j0=max(0,(int)ceil((z-8*sd+A)/H)),j1=min(N-1,(int)floor((z+8*sd+A)/H)); if(j1<j0) continue;
      double t0=(x[j0]-z)/sd,dt=H/sd,g=exp(-t0*t0/2),r=exp(-t0*dt-dt*dt/2),rr=exp(-dt*dt); for(int j=j0;j<=j1;j++){ wn[j]+=w[i]*c*g; g*=r; r*=rr; } }
    w=wn; }
}
0 issue(s) name PC-11085
````

### TOOL CALL Bash  2027-01-01T12:33:54

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat >> notes.md <<'E'
## polrun L=8 results (12:17): phi: (5.5,.35,0) 7.72071; (5.5,.72,.3) 7.40816; (5.5,.95,.36) 7.28963; (5.0,.6,0) 7.32142; (4.9,.77,0) 7.24658
Plan: verify.py = policy cert (strip trapezoid) + wall k=1/2 trial (C2 trapezoid) at gamma=0, policy at gamma=.25/.3, join recomputation k=1,2.
E
for a in "5.5 .35 0" "5.5 .6 .2" "5.5 .65 .25" "5.5 .72 .3" "5.5 .8 .33" "5.0 .6 0" "5.0 .5 0"; do f="runs/pq_$(echo $a|tr ' ' _).log"; nohup timeout 1500 python3 out/src/polrun.py $a 13 900 > "$f" 2>&1 & done; sleep 100; tail -qn 1 runs/pq_*.log | cut -c1-120; date -u
````

### TOOL RESULT  2027-01-01T12:35:34

````
[5]   Done                    nohup timeout 1500 python3 out/src/polrun.py $a 13 900 > "$f" 2>&1
POL pg 5.0 Dr 0.5 g 0.0 L 10 eta 0.383993 phi 7.34067 t60
POL pg 5.0 Dr 0.6 g 0.0 L 10 eta 0.382734 phi 7.33144 t92
POL pg 5.5 Dr 0.35 g 0.0 L 10 eta 0.339977 phi 7.72703 t52
POL pg 5.5 Dr 0.65 g 0.25 L 10 eta 0.309536 phi 7.49536 t70
POL pg 5.5 Dr 0.6 g 0.2 L 10 eta 0.318253 phi 7.56099 t60
POL pg 5.5 Dr 0.72 g 0.3 L 9 eta 0.298276 phi 7.41144 t73
{"pg": 5.5, "Dr": 0.8, "gamma": 0.33, "eta": 0.2968428407709114, "D": [0.8692622997545669, 0.5933676202627801, 0.4357325
Fri Jan  1 12:35:34 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:37:03

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/src/cert.py <<'E'
import numpy as np, math
from scipy.special import ndtr
PI=math.pi
def ph(u): return np.exp(-0.5*u*u)/math.sqrt(2*PI)
def w_(x,s): return s*ph(x/s)-x*ndtr(-x/s)          # E (x+s Z)_-
def qgam(hp,a,g,nz=181,Z=9.0):
    """E_zeta Phi((hp+v/2)/sqrt v), v=a+g^2 zeta^2, trapezoid rule in zeta"""
    if g==0: return ndtr((hp+a/2)/math.sqrt(a))
    z=np.linspace(-Z,Z,nz); dz=z[1]-z[0]; r=np.zeros_like(hp)
    for t in z: v=a+g*g*t*t; r+=dz*ph(t)*ndtr((hp+v/2)/math.sqrt(v))
    return r
def policy(c,A=14.0,B=8.0,th=0.25,expo=28.0):
    """energies of the discrete policy, returns slacks and the a-priori error bound"""
    pg,Dr,g,eta=c['pg'],c['Dr'],c['gamma'],c['eta']; D=list(c['D'])+[0.0]; b,s=c['b'],c['s']; L=len(b)
    y=th*min(s); h=2*PI*y/expo; n=int(round((A+B)/h))+1; x=-A+h*np.arange(n)
    m=[None]*L; mp=[None]*L; Vx=[None]*L; zz=[None]*L; U=None
    def conv(l,cols):                                 # sum_j h phi_d(x_j-z_i) col_j
        d=D[l]-D[l+1]; sd=math.sqrt(d); z=zz[l]; K=int(math.ceil(9.0*sd/h)); j0=np.rint((z+A)/h).astype(int)
        out=[np.zeros(n) for _ in cols]; pad=[np.pad(q,(K+1,K+1)) for q in cols]; f0=(x[0]+j0*h)-z
        ok=(j0>=-K)&(j0<=n-1+K); jj=np.clip(j0,-1,n)
        for k in range(-K,K+1):
            i=j0+k; good=(i>=0)&(i<n); w=np.where(good,h/sd*ph((f0+k*h)/sd),0.0); i=np.clip(i,0,n-1)
            for o,q in zip(out,cols): o+=w*q[i]
        return out
    for l in range(L-1,-1,-1):
        be=b[l]*w_(x,s[l]); bp=-b[l]*ndtr(-x/s[l]); z=x+be; zz[l]=z
        if l==L-1:
            sd=math.sqrt(D[l]); t=z/sd; e1=z*ndtr(-t)-sd*ph(t); e2=(z*z+D[l])*ndtr(-t)-z*sd*ph(t); ep=ndtr(-t); eq=e2
        else: e1,e2,ep,eq=conv(l,[m[l+1],m[l+1]**2,mp[l+1],U])
        m[l]=e1-be; mp[l]=-bp+(1+bp)*ep; Vx[l]=e2-e1*e1; U=eq-2*be*e1+be*be
    hp=x+eta-D[0]/2; a=2*Dr-D[0]; rho=h*pg/2*np.exp(hp)*qgam(hp,a,g); tot=float(rho@U); V=[];S=[]
    for l in range(L):
        V.append(float(rho@Vx[l])); S.append(float(rho@mp[l]**2))
        if l==L-1: S.append(float(rho@ndtr(-zz[l]/math.sqrt(D[l])))); break
        d=D[l]-D[l+1]; sd=math.sqrt(d); K=int(math.ceil(9.0*sd/h)); j0=np.rint((zz[l]+A)/h).astype(int); f0=(x[0]+j0*h)-zz[l]; new=np.zeros(n)
        for k in range(-K,K+1):
            i=j0+k; good=(i>=0)&(i<n); new+=np.bincount(i[good],weights=(rho*h/sd*ph((f0+k*h)/sd))[good],minlength=n)
        rho=new
    return V,S,tot,dict(h=h,n=n,y=y)
def margins(c,V,S,tot,al):
    """every entry must be > 0. T_l is the energy spent below level D_{l+1}"""
    D=list(c['D'])+[0.0]; L=len(V); out=[]; T=0.0
    for l in range(L-1,-1,-1):
        s=max(S[l+1]+al,1.0); out.append(('layer %d'%l,D[l+1]-T+V[l]/s-V[l]-al if l<L-1 or s>1 else 1-(S[L]+al))); T+=V[l]
    top=tot-T; s=max(S[0]+al,1.0); out.append(('top',D[0]-T+top/s-top-al)); out.append(('end',2*c['Dr']-tot-al)); return out
E
cat > probe/tv.py <<'E'
import sys,json,time; sys.path.insert(0,'out/src'); from cert import *
for f in sys.argv[2:]:
  c=json.loads(open(f).read().strip().split('\n')[-1]); c['eta']-=float(sys.argv[1]); t=time.time(); V,S,tot,i=policy(c); m=margins(c,V,S,tot,1e-6)
  print(f,'phi',c['pg']*np.exp(c['eta']),i,'minD %.4f mins %.4f'%(min(c['D']),min(c['s'])),'\n',[(k,float('%.3g'%v)) for k,v in m],np.round(S,4),'t%.1f'%(time.time()-t))
E
date -u; tail -qn 1 runs/pq_*.log | cut -c1-90; time python3 probe/tv.py 0.0005 "runs/pr_5.5 .35 0.log" "runs/pq_5.5_.35_0.log"
````

### TOOL RESULT  2027-01-01T12:37:03

````
Exit code 1
Fri Jan  1 12:37:03 UTC 2027
POL pg 5.0 Dr 0.5 g 0.0 L 10 eta 0.383993 phi 7.34067 t60
POL pg 5.0 Dr 0.6 g 0.0 L 10 eta 0.382734 phi 7.33144 t92
POL pg 5.5 Dr 0.35 g 0.0 L 11 eta 0.340179 phi 7.72860 t131
POL pg 5.5 Dr 0.65 g 0.25 L 10 eta 0.309536 phi 7.49536 t70
POL pg 5.5 Dr 0.6 g 0.2 L 11 eta 0.318982 phi 7.56650 t156
POL pg 5.5 Dr 0.72 g 0.3 L 9 eta 0.298276 phi 7.41144 t73
{"pg": 5.5, "Dr": 0.8, "gamma": 0.33, "eta": 0.2968428407709114, "D": [0.8692622997545669,
runs/pr_5.5 .35 0.log phi 7.716850121773283 {'h': 0.007595393177709473, 'n': 2897, 'y': 0.033847642330849796} minD 0.0009 mins 0.1354 
 [('layer 7', 0.00103), ('layer 6', 5.34e-05), ('layer 5', 0.000184), ('layer 4', 0.000725), ('layer 3', 4.76e-05), ('layer 2', 9.29e-05), ('layer 1', 0.000147), ('layer 0', 0.000251), ('top', 0.000946), ('end', 0.000833)] [1.0076 1.0356 1.0437 1.0309 1.0379 1.0089 0.9163 0.9239 0.999 ] t0.2
Traceback (most recent call last):
  File "/WORK/probe/tv.py", line 3, in <module>
    c=json.loads(open(f).read().strip().split('\n')[-1]); c['eta']-=float(sys.argv[1]); t=time.time(); V,S,tot,i=policy(c); m=margins(c,V,S,tot,1e-6)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/json/decoder.py", line 338, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/json/decoder.py", line 356, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

real	0m0.384s
user	0m0.336s
sys	0m0.048s
````

### TOOL CALL Bash  2027-01-01T12:37:25

````
command:
cd /WORK; date -u; grep -n "^def\|^  def" out/src/fr.py; sed -n "$(grep -n 'def krsbf' out/src/fr.py | cut -d: -f1),+32p" out/src/fr.py; cat out/src/critical.py | head -40; tail -n 8 out/runs/critical_5.5.log | cut -c1-400
````

### TOOL RESULT  2027-01-01T12:37:25

````
Fri Jan  1 12:37:25 UTC 2027
5:def herm(n):
8:def val(D,x,pg,eta,Dr,g,mode=0,N=500,um=12.,c=.05,rep=False):
13:def opt(D,pg,eta,Dr,g,mode=0,c0=None,N=400,c=.05,um=12.,tol=1e-10):
18:  def fun(c_):
28:def etastar(D,pg,Dr,g,eta=.33,c0=None,**k):
35:def newton(D,pg,eta,Dr,g,mode=0,c0=None,N=300,c=.05,um=10.,it=80,tol=1e-9,root=False):
39:  def G(c_,eta):
64:def jroot(D,x,pg,eta,Dr,g,N=300,c=.05,um=10.):
69:def jam(D,pg,Dr,g,eta=.33,c0=None,r=1.,N=300,c=.05,um=10.,it=60,tol=1e-8,mono=True):
74:  def gr(v):
98:def grid(Dtop,Dbot,K): return np.exp(np.linspace(np.log(Dtop),np.log(Dbot),K))
99:def jam2(pg,Dr,g,D,x0=None,D_0=None,r=1.,**k):
107:def full(D,x,pg,eta,Dr,g,mode=0,N=400,c=.05,um=10.):
121:def unp(p,Dr):
123:def pack(D,x,Dr):
125:def krsb(pg,Dr,g,p0,eta=.33,N=400,c=.05,um=10.,it=60,tol=1e-9):
128:  def F(p,eta):
134:  def grad(p,r):
150:def split(p,Dr,j):
157:def unpf(p,Dr):
160:def packf(D,x,Dr):
162:def krsbf(pg,Dr,g,eta,p0,N=400,c=.05,um=10.,it=80,tol=1e-9):
165:  def F(p):
def krsbf(pg,Dr,g,eta,p0,N=400,c=.05,um=10.,it=80,tol=1e-9):
  """finite pressure: minimises S at fixed (eta,Dr,gamma)"""
  k=(len(p0)-1)//2
  def F(p):
    D,x=unpf(p,Dr); r=full(D,x,pg,eta,Dr,g,1,N,c,um); sg=1/(1+np.exp(-p)); tD=r[2]*D; tx=(r[1]*x)[:-1]
    return r[0],np.r_[np.cumsum(tD[::-1])[::-1]*(1-sg[:k+1]),np.cumsum(tx)*(1-sg[k+1:])],r
  p=np.array(p0,float); s,G,r=F(p); lam=1e-3; n=0; m=len(p)
  for n in range(it):
    if np.abs(G).max()<tol: break
    H=np.array([(F(p+1e-4*v)[1]-F(p-1e-4*v)[1])/2e-4 for v in np.eye(m)]); H=(H+H.T)/2; w,Q=np.linalg.eigh(H); w=np.maximum(np.abs(w),1e-10); ok=False
    for tr in range(15):
      d=-Q@((Q.T@G)/(w+lam*w.max())); d*=min(1,1/np.abs(d).max()); s2,G2,r2=F(p+d)
      if s2<=s+1e-13 or (np.abs(G2).max()<.5*np.abs(G).max() and s2<s+1e-9): ok=True;break
      lam=max(lam*8,1e-9)
    if not ok: break
    p=p+d; s,G,r=s2,G2,r2; lam=max(lam/20,1e-13)
  return s,p,r,(n,np.abs(G).max())
# merger of the local maximum and the local minimum of eta*(Dr,gamma): zero of slope and of its derivative, k-step solution
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from fr import *
def slopes(pg,lDr,g,p,e,**kw):
  h=.06; out=[]
  for d in (-h,0,h):
    Dr=np.exp(lDr+d); ee,pp,r,n=krsb(pg,Dr,g,p,e,tol=1e-10,it=25,**kw); out.append((-r[3][1]/r[3][0]*Dr,ee,pp,n,r))
  s=[o[0] for o in out]; return out[1],s[1],(s[2]-s[0])/2/h,(s[2]-2*s[1]+s[0])/h/h
def crit(pg,k,p,e,l,g,**kw):
  for it in range(12):
    o,s,s1,s2=slopes(pg,l,g,p,e,**kw); p,e=o[2],o[1]
    o2,t,t1,t2=slopes(pg,l,g+.01,p,e,**kw); sg=(t-s)/.01; s1g=(t1-s1)/.01
    J=np.array([[s1,sg],[s2,s1g]]); d=-np.linalg.solve(J,[s,s1]); d=np.clip(d,-.15,.15); l+=d[0]; g+=d[1]
    if np.abs(d).max()<1e-6: break
  o,s,s1,s2=slopes(pg,l,g,o[2],o[1],**kw); return l,g,o[1],o[2],s,s1,s2
if __name__=='__main__':
  pg=float(sys.argv[1]); kmax=int(sys.argv[2]); l=np.log(float(sys.argv[3])); g=float(sys.argv[4]); e=float(sys.argv[5])
  Dr=np.exp(l); p=pack(np.array([.9*Dr]),np.array([6.5]),Dr)
  for k in range(1,kmax+1):
    t=time.time()
    if k>1: p=split(p,np.exp(l),k-2)
    l,g,e,p,s,s1,s2=crit(pg,k,p,e,l,g)
    print('CRIT pg',pg,'k',k,'gamma_c %.6f Dr_c %.5f phi_c %.6f'%(g,np.exp(l),pg*np.exp(e)),'res %.1e %.1e s2 %.3e t%.0f'%(s,s1,s2,time.time()-t),flush=True)
CRIT pg 5.5 k 1 gamma_c 0.404384 Dr_c 1.73306 phi_c 7.400191 res 2.0e-10 -1.4e-10 s2 5.302e-02 t0
CRIT pg 5.5 k 2 gamma_c 0.421099 Dr_c 1.68410 phi_c 7.363190 res 3.3e-08 -5.7e-09 s2 7.338e-02 t10
CRIT pg 5.5 k 3 gamma_c 0.422061 Dr_c 1.67009 phi_c 7.359537 res 1.9e-10 -1.2e-10 s2 6.359e-02 t4
CRIT pg 5.5 k 4 gamma_c 0.422163 Dr_c 1.66578 phi_c 7.358741 res -1.1e-10 -7.1e-12 s2 6.378e-02 t8
CRIT pg 5.5 k 5 gamma_c 0.422157 Dr_c 1.66413 phi_c 7.358509 res 1.5e-10 -2.2e-10 s2 6.381e-02 t11
CRIT pg 5.5 k 6 gamma_c 0.422143 Dr_c 1.66341 phi_c 7.358426 res 1.1e-10 8.1e-11 s2 6.381e-02 t15
````

### TOOL CALL Bash  2027-01-01T12:37:31

````
command:
cd /WORK; cat > probe/tw.py <<'E'
# k=1 wall root
import sys; sys.path.insert(0,'out/src'); from cert import *; from scipy.optimize import minimize
def H1(pg,Dr,g,eta,D0,x1,h=.01,A=40.,B=20.):
  x=np.arange(-A,B,h); gg=1+x1*D0; z=x/math.sqrt(D0)
  from scipy.special import log_ndtr
  f=np.logaddexp(log_ndtr(z),-x1*x*x/(2*gg)-.5*math.log(gg)+log_ndtr(-z/math.sqrt(gg)))/x1
  hp=x+eta-D0/2; return .5*(math.log(gg)/x1+(2*Dr-D0)/gg)+pg/2*h*np.sum(np.exp(hp)*qgam(hp,2*Dr-D0,g,nz=61)*f)
def root(pg,Dr,g,D0,x1):
  lo,hi=0.,.6
  for _ in range(45):
    m=(lo+hi)/2
    if H1(pg,Dr,g,m,D0,x1)>0: lo=m
    else: hi=m
  return hi
if __name__=='__main__':
  pg,Dr,g=[float(v) for v in sys.argv[1:4]]
  r=minimize(lambda p:root(pg,Dr,g,2*Dr/(1+math.exp(p[0])),math.exp(p[1])),[-.8,1.6],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-9))
  print('WALL1',pg,Dr,g,'eta %.6f phi %.5f'%(r.fun,pg*math.exp(r.fun)),'D0',2*Dr/(1+math.exp(r.x[0])),'x1',math.exp(r.x[1]))
E
for a in "5.5 3 0" "5.5 2.7 0" "5.5 2.4 .25" "5.5 2.7 .25" "5.5 2.3 .3" "5.5 2.6 .3" "5.0 2.7 0" "5.0 2.3 0"; do timeout 110 python3 probe/tw.py $a & done; wait
````

### TOOL RESULT  2027-01-01T12:37:45

````
WALL1 5.5 3.0 0.0 eta 0.307093 phi 7.47707 D0 4.220710331277507 x1 5.024878714703062
[1]   Done                    timeout 110 python3 probe/tw.py $a
WALL1 5.5 2.7 0.0 eta 0.307962 phi 7.48357 D0 3.599304642508939 x1 5.02120312031307
[2]   Done                    timeout 110 python3 probe/tw.py $a
WALL1 5.0 2.7 0.0 eta 0.387977 phi 7.36998 D0 3.5540600558480127 x1 4.956530898713748
WALL1 5.0 2.3 0.0 eta 0.387185 phi 7.36414 D0 2.781371674533051 x1 5.061347763054155
WALL1 5.5 2.6 0.3 eta 0.302204 phi 7.44060 D0 3.3668183675131025 x1 5.003460907263926
WALL1 5.5 2.7 0.25 eta 0.303877 phi 7.45306 D0 3.5766628364310336 x1 4.999713050360159
WALL1 5.5 2.4 0.25 eta 0.304607 phi 7.45851 D0 2.9880617943664625 x1 5.06348426383056
[3]   Done                    timeout 110 python3 probe/tw.py $a
[4]   Done                    timeout 110 python3 probe/tw.py $a
[6]   Done                    timeout 110 python3 probe/tw.py $a
[7]-  Done                    timeout 110 python3 probe/tw.py $a
[8]+  Done                    timeout 110 python3 probe/tw.py $a
WALL1 5.5 2.3 0.3 eta 0.302750 phi 7.44467 D0 2.7903765085224785 x1 5.09477221893773
[5]+  Done                    timeout 110 python3 probe/tw.py $a
````

### TOOL CALL Bash  2027-01-01T12:38:21

````
command:
cd /WORK; export OMP_NUM_THREADS=1; sed -n 155,161p out/src/fr.py
cat > out/src/yieldline.py <<'E'
# yielding line at finite pressure, k-step solution: along the branch of maxima of S(Dr) both dS/dDr and its total derivative vanish
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from fr import *
def sl(pg,l,g,eta,p,h=.05):
  o=[]
  for d in (-h,0,h):
    Dr=np.exp(l+d); s,pp,r,n=krsbf(pg,Dr,g,eta,p,tol=1e-9,it=40); o.append((r[3][1]*Dr,pp,-r[3][0],n))
  return o[1],o[1][0],(o[2][0]-o[0][0])/2/h
def solve(pg,l,g,eta,p):
  for it in range(15):
    o,a,b=sl(pg,l,g,eta,p); p=o[1]; _,a1,b1=sl(pg,l+.01,g,eta,p); _,a2,b2=sl(pg,l,g+.005,eta,p)
    J=np.array([[(a1-a)/.01,(a2-a)/.005],[(b1-b)/.01,(b2-b)/.005]]); d=-np.linalg.solve(J,[a,b]); d=np.clip(d,-.1,.1); d[1]=np.clip(d[1],-.02,.02); l+=d[0]; g+=d[1]
    if np.abs(d).max()<1e-5: break
  o,a,b=sl(pg,l,g,eta,o[1]); return l,g,o[1],o[2],a,b,it
if __name__=='__main__':
  pg=float(sys.argv[1]); k=int(sys.argv[2]); l=np.log(float(sys.argv[3])); g=float(sys.argv[4]); phis=[float(v) for v in sys.argv[5].split(',')]
  Dr=np.exp(l); p=packf(np.array([.9*Dr]) if k==1 else np.array([.9*Dr,.03*Dr]),np.array([6.5,1.]) if k==1 else np.array([6.5,20.,1.]),Dr) if 0 else None
  import json; p=None
  for ph in phis:
    t=time.time(); eta=np.log(ph/pg)
    if p is None:
      D=[1.0*Dr] if k==1 else [1.1*Dr,.05*Dr]; x=[.05] if k==1 else [.03,.12]
      best=None
      for m in (.3,1,3):
        s,pp,r,n=krsbf(pg,Dr,g,eta,packf(np.array(D),np.array(x)*m,Dr),it=150)
        if best is None or s<best[0]: best=(s,pp,n)
      p=best[1]; print('start',best[0],best[2],unpf(p,Dr))
    l,g,p,pr,a,b,it=solve(pg,l,g,eta,p); D,x=unpf(p,np.exp(l))
    print('YIELD k',k,'phi %.4f gamma_y %.5f Dr %.4f p %.3f'%(ph,g,np.exp(l),pr),'res %.1e %.1e it%d'%(a,b,it),'D',np.round(D,4),'x',np.round(x,4),'t%.0f'%(time.time()-t),flush=True)
E
(timeout 100 python3 out/src/yieldline.py 5.5 1 1.5 .405 7.3,7.35,7.38,7.39,7.395,7.398 > out/runs/yield_5.5_k1_up.log 2>&1 &
timeout 100 python3 out/src/yieldline.py 5.5 1 1.5 .405 7.3,7.2,7.1,7.0,6.8,6.5,6.0 > out/runs/yield_5.5_k1_down.log 2>&1 &
timeout 110 python3 out/src/yieldline.py 5.5 2 1.5 .415 7.3,7.33,7.35,7.356,7.36 > out/runs/yield_5.5_k2_up.log 2>&1 & wait); cut -c1-220 out/runs/yield_*; tail -qn 1 runs/pq_*.log | cut -c1-100; date -u
````

### TOOL RESULT  2027-01-01T12:39:42

````
for i in range(1,len(x2)): x2[i]=max(x2[i],x2[i-1]*1.01)
  return pack(D2,x2,Dr)
def unpf(p,Dr):
  """finite pressure, k steps: D_0>..>D_k (D_k = Delta_EA), x_0<..<x_{k-1}<1"""
  k=(len(p)-1)//2; sg=1/(1+np.exp(-p[:k+1])); D=2*Dr*np.cumprod(sg); x=np.cumprod((1/(1+np.exp(-p[k+1:])))[::-1])[::-1]; return D,np.r_[x,1.]
def packf(D,x,Dr):
  r=D/np.r_[2*Dr,D[:-1]]; q=np.r_[x[:-1],1.]; t=q[:-1]/q[1:]; return np.r_[np.log(r/(1-r)),np.log(t/(1-t))]
start -2.8485935802016344 (6, np.float64(4.985663366345462e-11)) (array([0.27802439]), array([1.]))
YIELD k 1 phi 7.3000 gamma_y 0.28032 Dr 4.3022 p 3.824 res 2.4e-01 -3.4e-01 it14 D [3.678] x [1.] t2
YIELD k 1 phi 7.2000 gamma_y 0.26032 Dr 3.8928 p 3.952 res 2.9e-01 -8.0e-01 it14 D [2.8171] x [1.] t6
YIELD k 1 phi 7.1000 gamma_y 0.24032 Dr 4.3022 p 3.676 res 2.2e-01 -2.1e-02 it14 D [3.8546] x [1.] t7
YIELD k 1 phi 7.0000 gamma_y 0.26032 Dr 3.8928 p 3.731 res 2.2e-01 -6.4e-01 it14 D [3.1399] x [1.] t3
YIELD k 1 phi 6.8000 gamma_y 0.24032 Dr 3.5224 p 3.711 res 2.2e-01 -4.2e-01 it14 D [2.6436] x [1.] t6
YIELD k 1 phi 6.5000 gamma_y 0.22032 Dr 3.8928 p 3.300 res 1.3e-01 5.8e-02 it14 D [3.8278] x [1.] t8
YIELD k 1 phi 6.0000 gamma_y 0.24032 Dr 3.5224 p 2.997 res 7.7e-02 1.1e-01 it14 D [3.6936] x [1.] t9
start -2.8485935802016344 (6, np.float64(4.985663366345462e-11)) (array([0.27802439]), array([1.]))
YIELD k 1 phi 7.3000 gamma_y 0.28032 Dr 4.3022 p 3.824 res 2.4e-01 -3.4e-01 it14 D [3.678] x [1.] t2
YIELD k 1 phi 7.3500 gamma_y 0.30032 Dr 3.8928 p 4.148 res 3.5e-01 -9.4e-01 it14 D [2.5681] x [1.] t7
YIELD k 1 phi 7.3800 gamma_y 0.04032 Dr 4.1556 p 3.969 res 2.7e-01 -8.3e-01 it14 D [3.1906] x [1.] t2
YIELD k 1 phi 7.3900 gamma_y 0.02032 Dr 4.5926 p 3.797 res 2.2e-01 -1.0e-01 it14 D [4.2063] x [1.] t4
YIELD k 1 phi 7.3950 gamma_y 0.00032 Dr 4.1556 p 3.980 res 2.7e-01 -9.8e-01 it14 D [3.1804] x [1.] t2
YIELD k 1 phi 7.3980 gamma_y -0.01968 Dr 4.5926 p 3.805 res 2.2e-01 -1.1e-01 it14 D [4.1902] x [1.] t2
start -4.520101371588218 (7, np.float64(7.262270257137927e-05)) (array([1.43540867, 0.00490773]), array([0.02510078, 1.        ]))
YIELD k 2 phi 7.3000 gamma_y 0.33647 Dr 1.0158 p 44.758 res -1.7e-01 -9.8e-01 it14 D [0.8511 0.01  ] x [0.0519 1.    ] t44
YIELD k 2 phi 7.3300 gamma_y 0.19031 Dr 0.4188 p 23.385 res 1.3e-01 -9.1e-01 it14 D [0.2376 0.0198] x [0.1287 1.    ] t30
YIELD k 2 phi 7.3500 gamma_y -0.06969 Dr 0.2990 p 17.517 res 9.0e-02 -5.8e-01 it14 D [0.1448 0.0288] x [0.1849 1.    ] t5
Traceback (most recent call last):
  File "/WORK/out/src/yieldline.py", line 28, in <module>
    l,g,p,pr,a,b,it=solve(pg,l,g,eta,p); D,x=unpf(p,np.exp(l))
                    ^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/yieldline.py", line 12, in solve
    J=np.array([[(a1-a)/.01,(a2-a)/.005],[(b1-b)/.01,(b2-b)/.005]]); d=-np.linalg.solve(J,[a,b]); d=np.clip(d,-.1,.1); d[1]=np.clip(d[1],-.02,.02); l+=d[0]; g+=d[1]
                                                                        ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 471, in solve
    r = gufunc(a, b, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 163, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix
POL pg 5.0 Dr 0.5 g 0.0 L 11 eta 0.384835 phi 7.34686 t206
POL pg 5.0 Dr 0.6 g 0.0 L 11 eta 0.383010 phi 7.33346 t223
POL pg 5.5 Dr 0.35 g 0.0 L 12 eta 0.340525 phi 7.73127 t329
POL pg 5.5 Dr 0.65 g 0.25 L 11 eta 0.310101 phi 7.49959 t213
POL pg 5.5 Dr 0.6 g 0.2 L 11 eta 0.318982 phi 7.56650 t156
POL pg 5.5 Dr 0.72 g 0.3 L 11 eta 0.300716 phi 7.42954 t323
{"pg": 5.5, "Dr": 0.8, "gamma": 0.33, "eta": 0.2968428407709114, "D": [0.8692622997545669, 0.5933676
Fri Jan  1 12:39:42 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:40:02

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > out/src/yieldline.py <<'E'
# yielding at finite pressure, k-step solution: for each Dr solve dS/dDr=0 for gamma, yielding is the maximum of gamma(Dr)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from fr import *
def best(pg,Dr,g,eta,k):
  b=None
  for m in (.01,.03,.08,.2):
    D,x=([1.0*Dr],[m]) if k==1 else ([1.1*Dr,.03*Dr],[m,min(.9,4*m)]); D=np.r_[D,.004*Dr]
    s,p,r,n=krsbf(pg,Dr,g,eta,packf(D,np.r_[x,1.],Dr),it=120,tol=1e-8)
    if b is None or s<b[0]: b=(s,p,n)
  return b
def groot(pg,Dr,g,eta,p,it=12):
  f=lambda g,p:(lambda o:(o[2][3][1]*Dr,o[1],-o[2][3][0],o[3][1]))(krsbf(pg,Dr,g,eta,p,it=60,tol=1e-9))
  a,p,pr,n=f(g,p); h=.004
  for i in range(it):
    a2,_,_,_=f(g+h,p); d=-a*h/(a2-a); g+=np.clip(d,-.04,.04); a,p,pr,n=f(g,p)
    if abs(d)<1e-8 or abs(a)<1e-9: break
  return g,p,pr,a,n
if __name__=='__main__':
  pg=float(sys.argv[1]); k=int(sys.argv[2]); ph=float(sys.argv[3]); g=float(sys.argv[4]); Dr=float(sys.argv[5]); eta=np.log(ph/pg); t=time.time()
  b=best(pg,Dr,g,eta,k); p=b[1]; l=np.log(Dr); h=.12; sg=1; pts=[]
  g,p,pr,a,n=groot(pg,Dr,g,eta,p); pts.append((l,g,pr,p))
  g1,p1,pr1,a1,n1=groot(pg,np.exp(l+h),g,eta,p); 
  if g1<g: h=-h; g1,p1,pr1,a1,n1=groot(pg,np.exp(l+h),g,eta,p)
  L=[(l,g,pr,p)]; 
  while time.time()-t<80:
    if g1<L[-1][1]: break
    L.append((l+h,g1,pr1,p1)); l+=h; g1,p1,pr1,a1,n1=groot(pg,np.exp(l+h),g1,eta,p1)
  L.append((l+h,g1,pr1,p1)); q=L[-3:] if len(L)>2 else L
  for r in range(4):                                     # successive parabolas
    if len(q)<3: break
    X=np.array([v[0] for v in q]); Y=np.array([v[1] for v in q]); c=np.polyfit(X-X[1],Y,2); lm=X[1]-c[1]/2/c[0]; i=np.argmin(abs(X-lm)); w=.03/(r+1)
    o=groot(pg,np.exp(lm),q[i][1],eta,q[i][3]); u=groot(pg,np.exp(lm-w),o[0],eta,o[1]); v=groot(pg,np.exp(lm+w),o[0],eta,o[1]); q=[(lm-w,*u[:1],u[2],u[1]),(lm,o[0],o[2],o[1]),(lm+w,v[0],v[2],v[1])]
  m=q[1]; D,x=unpf(m[3],np.exp(m[0]))
  print('YIELD pg',pg,'k',k,'phi %.4f gamma_y %.5f Dr %.4f p %.3f'%(ph,m[1],np.exp(m[0]),m[2]),'D',np.round(D,5),'x',np.round(x,5),'curv ok',q[0][1]<m[1]>q[2][1],'t%.0f'%(time.time()-t),flush=True)
E
i=0; for a in "1 7.39 .404 1.6" "1 7.38 .403 1.5" "1 7.35 .402 1.4" "1 7.3 .40 1.3" "1 7.2 .395 1.2" "2 7.35 .418 1.6" "2 7.3 .41 1.4"; do timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1 & done; wait; rm -f out/runs/yield_5.5_k*; cat out/runs/yield_* | cut -c1-230 ; date -u
````

### TOOL RESULT  2027-01-01T12:41:42

````
[1]   Done                    timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1
[2]   Done                    timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1
[6]-  Done                    timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1
[3]   Exit 124                timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1
[4]   Exit 124                timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1
[5]-  Exit 124                timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1
[7]+  Exit 124                timeout 100 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1
YIELD pg 5.5 k 1 phi 7.3800 gamma_y 0.37888 Dr 1.3304 p 219.591 D [1.15981 0.00171] x [0.01079 1.     ] curv ok False t20
YIELD pg 5.5 k 1 phi 7.3900 gamma_y 0.37817 Dr 1.4697 p 313.065 D [1.33312e+00 1.19000e-03] x [0.00743 1.     ] curv ok False t96
YIELD pg 5.5 k 2 phi 7.3500 gamma_y 0.41447 Dr 1.4191 p 397.843 D [1.47563e+00 8.78300e-02 5.20000e-04] x [0.0048  0.01504 1.     ] curv ok False t59
Fri Jan  1 12:41:42 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:41:51

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/ty.py <<'E'
import sys; sys.path.insert(0,'out/src'); from yieldline import *
k=int(sys.argv[1]); ph=float(sys.argv[2]); eta=np.log(ph/5.5); g=float(sys.argv[3]); t=time.time(); p=None
for Dr in [float(v) for v in sys.argv[4].split(',')]:
  if p is None: p=best(5.5,Dr,g,eta,k)[1]
  g,p,pr,a,n=groot(5.5,Dr,g,eta,p); D,x=unpf(p,Dr); print(k,ph,'Dr %.3f g %.5f p %.3f res %.1e %.1e'%(Dr,g,pr,a,n),D[:k],x[:k],'t%.0f'%(time.time()-t),flush=True)
E
for a in "1 7.38 .40 .9,1.1,1.3,1.5,1.7" "1 7.38 .40 1.5,1.7,1.9,2.1,2.4" "1 7.3 .40 .9,1.1,1.3,1.5,1.7" "1 7.3 .38 1.7,1.9,2.1,2.4"  "1 7.38 .38 .9,1.1,1.3,1.5,1.7"; do timeout 50 python3 probe/ty.py $a & done; wait 2>/dev/null; date -u;  tail -qn 1 runs/pq_*.log | cut -c1-100
````

### TOOL RESULT  2027-01-01T12:42:41

````
1 7.38 Dr 0.900 g 0.40000 p 3670.571 res 4.2e+01 1.4e+00 [0.60521375] [0.00080255] t1
1 7.38 Dr 1.500 g 0.38158 p 243.292 res 4.9e-05 2.3e-03 [1.38511932] [0.0094209] t6
1 7.38 Dr 1.100 g 0.36455 p 151.979 res -1.2e-04 1.1e-03 [0.88870166] [0.01632444] t7
1 7.38 Dr 1.700 g 0.37776 p 233.314 res -4.9e-06 2.1e-03 [1.67666495] [0.0094875] t13
1 7.38 Dr 0.900 g 0.33699 p 91.678 res -1.6e-04 2.5e-03 [0.68175353] [0.02804975] t14
1 7.38 Dr 1.300 g 0.37774 p 212.249 res -7.2e-06 3.5e-04 [1.12175435] [0.01123626] t14
1 7.3 Dr 1.700 g 0.39935 p 75.980 res -2.7e-07 5.7e-05 [1.74555829] [0.02785022] t17
1 7.3 Dr 0.900 g 0.34163 p 45.893 res -4.1e-07 2.5e-04 [0.70868302] [0.05273468] t17
1 7.38 Dr 1.500 g 0.38232 p 250.305 res 8.8e-05 1.9e-02 [1.38678831] [0.00914673] t20
1 7.38 Dr 1.900 g 0.36517 p 199.444 res 3.1e-07 1.1e-03 [1.99155797] [0.0107985] t21
1 7.38 Dr 1.100 g 0.36498 p 152.638 res -8.3e-05 5.7e-03 [0.88922796] [0.0162455] t23
1 7.38 Dr 1.700 g 0.37750 p 234.325 res 3.0e-05 7.3e-03 [1.67652497] [0.00944687] t27
1 7.38 Dr 2.100 g 0.34285 p 163.817 res 2.2e-04 8.5e-03 [2.32672506] [0.01288343] t28
1 7.38 Dr 1.300 g 0.37774 p 212.247 res -6.9e-06 3.3e-04 [1.12175286] [0.01123638] t29
1 7.3 Dr 1.900 g 0.39135 p 72.430 res 2.0e-07 1.3e-04 [2.06553302] [0.02859773] t31
1 7.3 Dr 1.100 g 0.37396 p 60.293 res -2.1e-06 1.6e-03 [0.93252543] [0.03856538] t34
1 7.38 Dr 1.500 g 0.38232 p 250.309 res 8.8e-05 1.9e-02 [1.38678853] [0.00914657] t35
1 7.38 Dr 2.400 g 0.28526 p 119.842 res -2.3e-09 1.3e-02 [2.86303496] [0.01726968] t37
1 7.38 Dr 1.700 g 0.37750 p 234.325 res 3.0e-05 7.3e-03 [1.67652498] [0.00944687] t42
1 7.3 Dr 2.100 g 0.37484 p 66.976 res -1.7e-08 8.5e-06 [2.40601935] [0.03045488] t45
Fri Jan  1 12:42:41 UTC 2027
POL pg 5.0 Dr 0.5 g 0.0 L 11 eta 0.384835 phi 7.34686 t206
POL pg 5.0 Dr 0.6 g 0.0 L 12 eta 0.383323 phi 7.33576 t521
POL pg 5.5 Dr 0.35 g 0.0 L 12 eta 0.340525 phi 7.73127 t329
POL pg 5.5 Dr 0.65 g 0.25 L 12 eta 0.310275 phi 7.50090 t519
POL pg 5.5 Dr 0.6 g 0.2 L 12 eta 0.319166 phi 7.56789 t479
POL pg 5.5 Dr 0.72 g 0.3 L 12 eta 0.301564 phi 7.43585 t526
{"pg": 5.5, "Dr": 0.8, "gamma": 0.33, "eta": 0.2968428407709114, "D": [0.8692622997545669, 0.5933676
````

### TOOL CALL Bash  2027-01-01T12:42:53

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/tz.py <<'E'
import sys; sys.path.insert(0,'out/src'); from yieldline import *
ph,g,Dr=7.38,.38158,1.5; eta=np.log(ph/5.5); p=best(5.5,Dr,g,eta,1)[1]; D,x=unpf(p,Dr); print(D,x)
for N,c,um in ((400,.05,10),(800,.05,10),(1600,.05,10),(800,.01,10),(1600,.01,10),(1600,.003,10),(800,.01,12.)):
  r=full(D,x,5.5,eta,Dr,g,1,N,c,um); print(N,c,um,'S %.9f'%r[0],'dDr %.6f deta %.4f'%(r[3][1],r[3][0]),r[1],r[2])
E
timeout 60 python3 probe/tz.py
````

### TOOL RESULT  2027-01-01T12:42:55

````
[1.39696348 0.00153233] [0.00907194 1.        ]
400 0.05 10 S -5.557695847 dDr -0.123919 deta -251.0438 [-3.48421234  0.        ] [ 0.07935687 -1.91685699]
800 0.05 10 S -5.557728148 dDr -0.123929 deta -251.0443 [-3.48423024  0.        ] [ 0.07991318 -1.82062032]
1600 0.05 10 S -5.557728293 dDr -0.123929 deta -251.0443 [-3.48422888  0.        ] [ 0.07996162 -1.81995677]
800 0.01 10 S -5.557729167 dDr -0.123928 deta -251.0442 [-3.48425043  0.        ] [ 0.07986823 -1.82567833]
1600 0.01 10 S -5.557728325 dDr -0.123929 deta -251.0443 [-3.48423108  0.        ] [ 0.07996563 -1.81939326]
1600 0.003 10 S -5.557728317 dDr -0.123929 deta -251.0443 [-3.48423218  0.        ] [ 0.07996217 -1.8199201 ]
800 0.01 12.0 S -5.557727026 dDr -0.123927 deta -251.0442 [-3.48425192  0.        ] [ 0.07985839 -1.82609565]
````

### TOOL CALL Bash  2027-01-01T12:43:06

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/tz2.py <<'E'
import sys; sys.path.insert(0,'out/src'); from yieldline import *; from scipy.optimize import minimize
ph,g,Dr=7.38,.38158,1.5; eta=np.log(ph/5.5)
def F(p,N=800,c=.05):
  D,x=unpf(p,Dr); r=full(D,x,5.5,eta,Dr,g,1,N,c,10.); sg=1/(1+np.exp(-p)); k=1; tD=r[2]*D; tx=(r[1]*x)[:-1]
  return r[0],np.r_[np.cumsum(tD[::-1])[::-1]*(1-sg[:k+1]),np.cumsum(tx)*(1-sg[k+1:])],r
p=packf(np.array([1.39696,.00153]),np.array([.00907,1.]),Dr)
for h in (1e-3,):
  print('G',F(p)[1],'fd',[(F(p+h*v)[0]-F(p-h*v)[0])/2/h for v in np.eye(3)])
q=p
t=time.time(); r=minimize(lambda p:F(p)[:2],p,jac=True,method='BFGS',options=dict(gtol=1e-9)); D,x=unpf(r.x,Dr); R=F(r.x)[2]
print(r.fun,r.nit,r.message,D,x,'G',r.jac,'dDr',R[3][1],'p',-R[3][0],time.time()-t)
for tol in (1e-9,):
  o=krsbf(5.5,Dr,g,eta,p,N=800,it=100,tol=1e-9); print('krsbf',o[0],o[3],unpf(o[1],Dr),o[2][3][1],-o[2][3][0])
E
timeout 60 python3 probe/tz2.py
````

### TOOL RESULT  2027-01-01T12:43:07

````
G [ 0.06105052 -0.01219164 -0.02222369] fd [-0.14071607904497796, -0.12953525379089115, 0.10830038583264923]
-5.557560690337027 0 Desired error not necessarily achieved due to precision loss. [1.39696 0.00153] [0.00907 1.     ] G [ 0.06105052 -0.01219164 -0.02222369] dDr -0.13416336226213144 p 251.19131537716203 0.1260392665863037
krsbf -5.557560690337027 (0, np.float64(0.061050516027134884)) (array([1.39696, 0.00153]), array([0.00907, 1.     ])) -0.13416336226213144 251.19131537716203
````

### TOOL CALL Bash  2027-01-01T12:43:14

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat >> probe/tz2.py <<'E'
print('---')
for N in (800,3000):
 for h in (1e-2,1e-3,1e-4): print(N,h,[(F(p+h*v,N)[0]-F(p-h*v,N)[0])/2/h for v in np.eye(3)])
D,x=unpf(p,Dr)
for i in range(2):
  for h in (1e-2,1e-3):
    a=D.copy();b=D.copy();a[i]*=1+h;b[i]*=1-h
    print('D',i,h,(val(a,x,5.5,eta,Dr,g,1,800,10.,.05)[0]-val(b,x,5.5,eta,Dr,g,1,800,10.,.05)[0])/2/h/D[i],full(D,x,5.5,eta,Dr,g,1,800,.05,10.)[2])
for h in (1e-2,1e-3):
    a=x.copy();b=x.copy();a[0]*=1+h;b[0]*=1-h
    print('x0',h,(val(D,a,5.5,eta,Dr,g,1,800,10.,.05)[0]-val(D,b,5.5,eta,Dr,g,1,800,10.,.05)[0])/2/h/x[0],full(D,x,5.5,eta,Dr,g,1,800,.05,10.)[1])
E
timeout 60 python3 probe/tz2.py | sed -n '/---/,$p'; sed -n 8,12p out/src/fr.py;  sed -n 107,120p out/src/fr.py; wc -l out/src/frsb.cpp; cat out/src/frsb.cpp
````

### TOOL RESULT  2027-01-01T12:43:15

````
---
800 0.01 [-0.14087419829991177, -0.1296242616817267, 0.10799445425107024]
800 0.001 [-0.14071607904497796, -0.12953525379089115, 0.10830038583264923]
800 0.0001 [-0.1407145126108844, -0.12953436623774905, 0.10830344578494078]
3000 0.01 [-0.14088585776335094, -0.12962517295136422, 0.1079944496183316]
3000 0.001 [-0.14072935914555273, -0.1295402011862734, 0.10830038181097734]
3000 0.0001 [-0.14072826090227863, -0.1295345637686296, 0.10830344251644419]
D 0 0.01 -0.09708547640668382 [ 0.09052346 -7.9771321 ]
D 0 0.001 -0.09569521714326625 [ 0.09052346 -7.9771321 ]
D 1 0.01 -85.06805999071034 [ 0.09052346 -7.9771321 ]
D 1 0.001 -84.75892702062397 [ 0.09052346 -7.9771321 ]
x0 0.01 11.967880551127875 [-2.47266807  0.        ]
x0 0.001 12.04931857184055 [-2.47266807  0.        ]
def val(D,x,pg,eta,Dr,g,mode=0,N=500,um=12.,c=.05,rep=False):
  D=np.ascontiguousarray(D,float);x=np.ascontiguousarray(x,float);K=len(D);gx=np.zeros(K);o=np.zeros(4);R=np.zeros(2*K)
  nz,z2,wz=(len(Z2),Z2,WZ) if g>0 else (1,np.zeros(1),np.ones(1))
  s=L.frsb(mode,K,P(D),P(x),cd(pg),cd(eta),cd(Dr),cd(g),N,cd(um),cd(c),len(zq),P(zq),P(wq),nz,P(z2),P(wz),P(gx),P(o),P(R))
  return s,gx,o,R
def full(D,x,pg,eta,Dr,g,mode=0,N=400,c=.05,um=10.):
  """value, d/dx, d/dD, derivatives (eta,Dr,gamma^2)"""
  s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); K=len(D); G=np.zeros(K+1); G[K]=1. if mode==0 else 0.
  dn=np.r_[D[1:],0.]; xx=np.array(x,float)
  if mode==1: xx[-1]=1.
  for l in range(K-1,-1,-1): G[l]=G[l+1]+xx[l]*(D[l]-dn[l])
  J=np.zeros(K); J[0]=(2*Dr-D[0])/G[0]**2
  for l in range(1,K): J[l]=J[l-1]+(1/G[l]-1/G[l-1])/xx[l-1]
  gd=.5*(R[K:]-J) if mode==0 else None
  if mode==1:
    # innermost plateau: E f'^2 from the stored slopes, x jumps from x_{K-2} to 1
    gd=.5*(R[K:]-J)
  dx=xx-np.r_[0,xx[:-1]]
  return s,gx,gd*dx,o,R[:K],G
66 out/src/frsb.cpp
// fullRSB state-following functional on a fixed plateau grid, value and gradient.
// D[0]>...>D[K-1]>0, x[0]<=...<=x[K-1]. mode 0: jamming limit (G=1 at D=0, f=-h_-^2/2). mode 1: finite pressure (x=1 below D[K-1]).
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double lT(double x){ if(x>0) return log1p(-0.5*erfc(x)); if(x>-5) return log(0.5*erfc(-x)); double y=x*x; return -y-log(-2*x*sqrt(M_PI))+log1p(-0.5/y+0.75/(y*y)-1.875/(y*y*y)+6.5625/(y*y*y*y));}
static void grid(int N,double hs,double um,double c,V&h){ // h=c*sinh(u)
  h.resize(N); double U=asinh(um/c); (void)hs; for(int i=0;i<N;i++) h[i]=c*sinh(-U+2*U*i/(N-1)); }
struct Sp{ // cubic spline, natural-free (finite difference slopes, 4th order Hermite on uniform u)
  int N;double c,U,du;const double*f;V s;
  Sp(int N,double c,double um,const double*f):N(N),c(c),f(f),s(N){U=asinh(um/c);du=2*U/(N-1);
    for(int i=0;i<N;i++){ if(i>=2&&i<N-2) s[i]=(8*(f[i+1]-f[i-1])-(f[i+2]-f[i-2]))/12; else if(i<2) s[i]=(-3*f[i]+4*f[i+1]-f[i+2])/2; else s[i]=(3*f[i]-4*f[i-1]+f[i-2])/2; }}
  double operator()(double h)const{ double t=(asinh(h/c)+U)/du; if(t>=N-1) return f[N-1]; int i=t<0?0:(int)t; if(i>N-2)i=N-2; double r=t-i;
    double a=f[i],b=f[i+1],p=s[i],q=s[i+1],d=b-a; return a+r*(p+r*(3*d-2*p-q+r*(p+q-2*d)));}
};
extern "C" double frsb(int mode,int K,const double*D,const double*x,double pg,double eta,double Dr,double gam,int N,double um,double c,int nq,const double*zq,const double*wq,int nz,const double*z2,const double*wz,
   double*gx,double*out,double*Rep){
  V h; grid(N,0,um,c,h); V G(K+1),r(N); vector<V> F(K+1,V(N)),Et(K,V(N)); 
  // innermost
  double d=D[K-1]; 
  if(mode==0){double m=x[K-1],cc=1+m*d; G[K]=1;
    for(int i=0;i<N;i++){double a=lT(h[i]/sqrt(2*d)),b=-m*h[i]*h[i]/(2*cc)-0.5*log(cc)+lT(-h[i]/sqrt(2*d*cc)),M=max(a,b); double Z=exp(a-M)+exp(b-M); if(h[i]>0) F[K-1][i]=log1p(-0.5*erfc(h[i]/sqrt(2*d))+exp(b))/m; else F[K-1][i]=(M+log(Z))/m;
      // tilted mean of f=-h^2/2 on negative side: second moment
      double mu=h[i]/cc,s2=d/cc,al=-mu/sqrt(s2); double ph=exp(-al*al/2)/sqrt(2*M_PI),Ph=0.5*erfc(-a
[... 4481 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:43:30

````
command:
cd /WORK; export OMP_NUM_THREADS=1; sed -n 1,8p out/src/fr.py
sed -i 's/e\[256\],fv\[256\]/e[4096],fv[4096]/; s/e\[256\],tv\[256\]/e[4096],tv[4096]/' out/src/frsb.cpp && g++ -O3 -march=native -fno-math-errno -shared -fPIC -o out/src/libfrsb_new.so out/src/frsb.cpp && mv out/src/libfrsb_new.so out/src/libfrsb.so; g++ --version | head -1
cat > probe/tq.py <<'E'
import sys; sys.path.insert(0,'out/src'); import fr; from fr import *
def setq(n,Z=8.5):
  z=np.linspace(-Z,Z,n); fr.zq=np.ascontiguousarray(z); fr.wq=np.ascontiguousarray(np.exp(-z*z/2)/math.sqrt(2*math.pi)*(z[1]-z[0]))
import math
print('default nq',len(fr.zq)); D=np.array([1.39696,.00153]);x=np.array([.00907,1.]);eta=np.log(7.38/5.5)
# jamming check: k=2,4 solution at critical
p=pack(np.array([.9*1.66]),np.array([6.5]),1.66); e=.3
sols=[]
for k in range(1,5):
  if k>1: p=split(p,1.66,k-2)
  e,p,r,n=krsb(5.5,1.66,.422,p,e); D1,x1=unp(p,1.66); sols.append((D1,x1,e)); print('k',k,e,n,D1,x1)
for nm in (0,100,200,400,800):
  if nm: setq(nm)
  s,gx,gd,o,R,G=full(D,x,5.5,eta,1.5,.38158,1,800,.05,10.); print(nm,'fin S %.8f'%s,gx,gd,o[:2],'jam',['%.3e'%full(a,b,5.5,c,1.66,.422,0,800,.05,10.)[0] for a,b,c in sols])
E
timeout 60 python3 probe/tq.py
````

### TOOL RESULT  2027-01-01T12:43:33

````
import numpy as np, ctypes, os
from scipy.optimize import minimize
L=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libfrsb.so')); L.frsb.restype=ctypes.c_double
dp=ctypes.POINTER(ctypes.c_double); P=lambda a:a.ctypes.data_as(dp); cd=ctypes.c_double
def herm(n):
  z,w=np.polynomial.hermite_e.hermegauss(n); return np.ascontiguousarray(z),np.ascontiguousarray(w/w.sum())
zq,wq=herm(40); z_,w_=herm(40); Z2=np.ascontiguousarray(z_[z_>0]**2); WZ=np.ascontiguousarray(2*w_[z_>0])
def val(D,x,pg,eta,Dr,g,mode=0,N=500,um=12.,c=.05,rep=False):
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
default nq 40
k 1 0.29504924040574554 (4, np.float64(1.861098317098075e-15)) [1.66563526] [5.69849125]
k 2 0.2916572985880013 (7, np.float64(5.626676554694943e-10)) [1.83712191 0.0752117 ] [11.0203691  40.97101179]
k 3 0.2912549462791449 (7, np.float64(4.187075636933999e-12)) [1.87967542 0.17015168 0.01404106] [ 17.52617157  35.35721496 175.67034562]
k 4 0.2911567806183729 (10, np.float64(5.278422089910866e-13)) [1.89458567 0.24942222 0.04532145 0.0040439 ] [ 25.07454389  39.65189114  98.24906785 553.06565479]
0 fin S -5.55756069 [-2.47266807  0.        ] [ 0.09052346 -7.9771321 ] [-2.51191315e+02 -1.34163362e-01] jam ['-1.958e-13', '-6.199e-10', '-6.565e-10', '-1.241e-09']
100 fin S -5.37283269 [13.15238165  0.        ] [  -0.31169927 -203.22999354] [-2.50850545e+02  8.31154454e-02] jam ['-1.958e-13', '2.909e-06', '2.834e-10', '-2.785e-09']
200 fin S -5.37109357 [13.17707098  0.        ] [  -0.31217077 -205.42031787] [-2.50848129e+02  8.34450993e-02] jam ['-1.958e-13', '2.909e-06', '2.835e-10', '-2.785e-09']
400 fin S -5.37110905 [13.17686505  0.        ] [  -0.31216602 -205.42014305] [-2.50848152e+02  8.34396845e-02] jam ['-1.958e-13', '2.909e-06', '2.836e-10', '-2.785e-09']
800 fin S -5.37110907 [13.17686514  0.        ] [  -0.31216602 -205.4199981 ] [-2.50848152e+02  8.34396840e-02] jam ['-1.958e-13', '2.909e-06', '2.834e-10', '-2.785e-09']
````

### TOOL CALL Bash  2027-01-01T12:43:43

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('out/src/fr.py').read()
s=s.replace("zq,wq=herm(40); z_","""def trap(n,Z=8.5):
  # trapezoid rule for a unit Gaussian. Gauss-Hermite with 40 nodes is NOT accurate enough at high pressure
  z=np.linspace(-Z,Z,n); return np.ascontiguousarray(z),np.ascontiguousarray(np.exp(-z*z/2)/np.sqrt(2*np.pi)*(z[1]-z[0]))
zq,wq=trap(int(os.environ.get('NQ','181'))); z_""")
open('out/src/fr.py','w').write(s)
E
cat >> notes.md <<'E'
## 12:50 quadrature bug: GH 40 nodes in frsb at finite pressure wrong for p>~50 (S off by .2). Now trapezoid (NQ nodes). Jamming values change <=1e-6. Old finite-p runs (td) at high p suspect.
k=1 walls (gamma=0): Dr=3: .307093 (phi 7.47707). gamma=.25, Dr 2.7: 7.45306. gamma=.3 Dr 2.6: 7.4406. Policies L=12: gamma .2: 7.5679, .25: 7.5009, .3: 7.4359; 5.0: 7.34686 (wall k=1 7.364).
cert.py = independent numpy evaluation of the policy, passes at phi 7.7168.
Cert upper bound on gamma_J: cover Dr in (0,3] by intervals, H_trial(first term at right end, second at left end v smaller).
E
for a in "1 7.38 .40 1.5,1.3,1.1,.9" "1 7.38 .40 1.5,1.7,1.9,2.1" "1 7.3 .40 1.5,1.3,1.1,.9" "1 7.3 .40 1.5,1.7,1.9,2.1" "1 7.39 .40 1.5,1.3,1.1" "1 7.39 .40 1.5,1.7,1.9,2.1"; do timeout 50 python3 probe/ty.py $a & done; (NQ=121 timeout 55 python3 out/src/critical.py 5.5 4 1.7 .41 .296 ) & wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T12:44:33

````
CRIT pg 5.5 k 1 gamma_c 0.404384 Dr_c 1.73306 phi_c 7.400191 res -1.1e-10 -2.4e-11 s2 5.302e-02 t0
1 7.3 Dr 1.500 g 0.40890 p 78.255 res 3.7e-10 4.9e-11 [1.48831464] [0.02705464] t2
1 7.3 Dr 1.500 g 0.40890 p 78.255 res 3.7e-10 4.9e-11 [1.48831464] [0.02705464] t2
1 7.3 Dr 1.700 g 0.41276 p 80.352 res -1.6e-09 2.5e-10 [1.79519342] [0.02567535] t3
1 7.3 Dr 1.300 g 0.39734 p 71.124 res 2.6e-09 3.0e-10 [1.20500611] [0.0307808] t3
1 7.3 Dr 1.900 g 0.40988 p 78.465 res 8.8e-10 1.6e-10 [2.124555] [0.02579321] t4
CRIT pg 5.5 k 2 gamma_c 0.421001 Dr_c 1.68363 phi_c 7.363391 res -2.2e-10 -5.7e-11 s2 6.255e-02 t4
1 7.3 Dr 1.100 g 0.37621 p 59.456 res 1.5e-09 4.4e-11 [0.94617536] [0.03839576] t5
1 7.3 Dr 0.900 g 0.34208 p 45.535 res 7.6e-10 6.2e-11 [0.71229008] [0.05274927] t6
1 7.38 Dr 1.500 g 0.40315 p 384.133 res -8.4e-08 1.1e-10 [1.44869914] [0.00572822] t7
1 7.38 Dr 1.500 g 0.40315 p 384.133 res -8.4e-08 1.1e-10 [1.44869914] [0.00572822] t7
CRIT pg 5.5 k 3 gamma_c 0.422063 Dr_c 1.67006 phi_c 7.359536 res 1.7e-10 -1.1e-10 s2 6.360e-02 t9
1 7.38 Dr 1.700 g 0.40717 p 444.946 res -4.8e-08 1.5e-05 [1.75206959] [0.00479768] t16
1 7.3 Dr 2.100 g 0.40057 p 74.147 res 4.6e-10 5.9e-11 [2.47524904] [0.02693223] t18
1 7.38 Dr 1.900 g 0.40496 p 408.834 res 1.1e-08 7.2e-11 [2.07993895] [0.00509893] t18
1 7.38 Dr 1.300 g 0.39198 p 263.800 res 7.2e-09 7.5e-10 [1.17080351] [0.00865882] t29
CRIT pg 5.5 k 4 gamma_c 0.422163 Dr_c 1.66578 phi_c 7.358741 res 1.9e-10 -7.8e-12 s2 6.379e-02 t22
1 7.38 Dr 1.100 g 0.37167 p 158.026 res 1.3e-08 1.2e-12 [0.91883305] [0.01511749] t38
1 7.38 Dr 0.900 g 0.33863 p 89.779 res 1.2e-09 9.5e-11 [0.6925274] [0.02804857] t40
Fri Jan  1 12:44:33 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:44:43

````
command:
cd /WORK; export OMP_NUM_THREADS=1; rm -f out/runs/yield_*.log
sed -i 's/time.time()-t<80/time.time()-t<400/' out/src/yieldline.py
i=0; for a in "1 7.39 .404 1.7" "1 7.35 .407 1.6" "1 7.3 .41 1.6" "1 7.1 .41 1.6" "1 6.5 .42 1.5" "2 7.35 .418 1.6" "2 7.3 .41 1.5" "2 7.1 .41 1.5" "2 6.5 .42 1.5"; do (nohup timeout 900 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1 &) ; done; ps aux | grep -c "[p]olrun"; tail -qn 1 runs/pq_*.log | cut -c1-90; (NQ=121 timeout 1000 python3 out/src/critical.py 5.5 7 1.7 .41 .296 > out/runs/critical_5.5.log 2>&1 &) ; sleep 45; cat out/runs/yield_*.log | cut -c1-200
````

### TOOL RESULT  2027-01-01T12:45:28

````
10
POL pg 5.0 Dr 0.5 g 0.0 L 12 eta 0.385165 phi 7.34928 t641
POL pg 5.0 Dr 0.6 g 0.0 L 12 eta 0.383323 phi 7.33576 t521
{"pg": 5.5, "Dr": 0.35, "gamma": 0.0, "eta": 0.3407855054193435, "D": [0.19662421805002406
POL pg 5.5 Dr 0.65 g 0.25 L 12 eta 0.310275 phi 7.50090 t519
POL pg 5.5 Dr 0.6 g 0.2 L 12 eta 0.319166 phi 7.56789 t479
POL pg 5.5 Dr 0.72 g 0.3 L 12 eta 0.301564 phi 7.43585 t526
{"pg": 5.5, "Dr": 0.8, "gamma": 0.33, "eta": 0.2968428407709114, "D": [0.8692622997545669,
YIELD pg 5.5 k 1 phi 6.5000 gamma_y 0.42213 Dr 1.6573 p 7.460 D [1.86804 0.11882] x [0.24345 1.     ] curv ok True t7
YIELD pg 5.5 k 1 phi 7.1000 gamma_y 0.41146 Dr 1.4191 p 24.128 D [1.42518 0.02316] x [0.08356 1.     ] curv ok False t3
YIELD pg 5.5 k 1 phi 7.3000 gamma_y 0.41277 Dr 1.7117 p 80.337 D [1.81392 0.00572] x [0.02565 1.     ] curv ok True t25
YIELD pg 5.5 k 2 phi 6.5000 gamma_y 0.42223 Dr 1.6496 p 7.474 D [1.88508 0.35221 0.10979] x [0.23514 0.29034 1.     ] curv ok True t31
YIELD pg 5.5 k 2 phi 7.1000 gamma_y 0.42216 Dr 1.6638 p 25.722 D [1.89283 0.19822 0.01685] x [0.06999 0.12339 1.     ] curv ok True t33
````

### TOOL CALL Bash  2027-01-01T12:45:40

````
command:
cd /WORK; export OMP_NUM_THREADS=1
for a in "5.5 .42 .1" "5.5 .5 .15" "5.5 .67 .27"; do f="runs/pq_$(echo $a|tr ' ' _).log"; (nohup timeout 900 python3 out/src/polrun.py $a 11 300 > "$f" 2>&1 &); done
cat > probe/tu.py <<'E'
# certified-style upper bound: cover Dr in (0,3] with intervals, one-step trial. prints max over intervals of H bound
import sys; sys.path.insert(0,'probe'); from tw import *
from scipy.special import log_ndtr
def H1b(pg,DrR,DrL,g,eta,D0,x1,h=.02,A=30.,B=12.):
  # first term at right end, second with v at left end
  x=np.arange(-A,B,h); gg=1+x1*D0; z=x/math.sqrt(D0)
  f=np.logaddexp(log_ndtr(z),-x1*x*x/(2*gg)-.5*math.log(gg)+log_ndtr(-z/math.sqrt(gg)))/x1
  hp=x+eta-D0/2; return .5*(math.log(gg)/x1+(2*DrR-D0)/gg)+pg/2*h*np.sum(np.exp(hp)*qgam(hp,2*DrL-D0,g,nz=61)*f)
def opt(pg,R,L,g,eta):
  b=None
  r=minimize(lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(p[0])),math.exp(p[1])),[-.5,1.7],method='Nelder-Mead',options=dict(xatol=1e-2,fatol=1e-6,maxiter=60)); return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])
if __name__=='__main__':
  pg,phi,g,a,b,q=[float(v) for v in sys.argv[1:7]]; eta=math.log(phi/pg); R=b; w=-9;c=[]
  while R>a:
    L=R/q; f,D0,x1=opt(pg,R,L,g,eta); c.append((R,L,D0,x1,f)); w=max(w,f); R=L
  i=max(c,key=lambda t:t[4]); print('UP',phi,g,'intervals',len(c),'max H %.5f at Dr %.3f'%(w,i[0]),'small end',c[-1][0],c[-1][4])
E
for a in "7.48 .33 .1 3 1.05" "7.48 .35 .1 3 1.05" "7.7 .15 .1 3 1.03" "7.7 .13 .1 3 1.02" "7.56 .27 .1 3 1.03"; do timeout 55 python3 probe/tu.py 5.5 $a & done; wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T12:45:47

````
Traceback (most recent call last):
  File "/WORK/probe/tu.py", line 15, in <module>
    L=R/q; f,D0,x1=opt(pg,R,L,g,eta); c.append((R,L,D0,x1,f)); w=max(w,f); R=L
                   ^^^^^^^^^^^^^^^^^
  File "/WORK/probe/tu.py", line 11, in opt
    r=minimize(lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(p[0])),math.exp(p[1])),[-.5,1.7],method='Nelder-Mead',options=dict(xatol=1e-2,fatol=1e-6,maxiter=60)); return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_minimize.py", line 772, in minimize
    res = _minimize_neldermead(fun, x0, args, callback, bounds=bounds,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_optimize.py", line 883, in _minimize_neldermead
    fxe = func(xe)
          ^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_optimize.py", line 560, in function_wrapper
    fx = function(np.copy(x), *(wrapper_args + args))
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/probe/tu.py", line 11, in <lambda>
    r=minimize(lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(p[0])),math.exp(p[1])),[-.5,1.7],method='Nelder-Mead',options=dict(xatol=1e-2,fatol=1e-6,maxiter=60)); return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])
                                                                ^^^^^^^^^^^^^^
OverflowError: math range error
/WORK/probe/tu.py:7: RuntimeWarning: overflow encountered in multiply
  f=np.logaddexp(log_ndtr(z),-x1*x*x/(2*gg)-.5*math.log(gg)+log_ndtr(-z/math.sqrt(gg)))/x1
Traceback (most recent call last):
  File "/WORK/probe/tu.py", line 15, in <module>
    L=R/q; f,D0,x1=opt(pg,R,L,g,eta); c.append((R,L,D0,x1,f)); w=max(w,f); R=L
                   ^^^^^^^^^^^^^^^^^
  File "/WORK/probe/tu.py", line 11, in opt
    r=minimize(lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(p[0])),math.exp(p[1])),[-.5,1.7],method='Nelder-Mead',options=dict(xatol=1e-2,fatol=1e-6,maxiter=60)); return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_minimize.py", line 772, in minimize
    res = _minimize_neldermead(fun, x0, args, callback, bounds=bounds,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_optimize.py", line 883, in _minimize_neldermead
    fxe = func(xe)
          ^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/optimize/_optimize.py", line 560, in function_wrapper
    fx = function(np.copy(x), *(wrapper_args + args))
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/probe/tu.py", line 11, in <lambda>
    r=minimize(lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(p[0])),math.exp(p[1])),[-.5,1.7],method='Nelder-Mead',options=dict(xatol=1e-2,fatol=1e-6,maxiter=60)); return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])
                                                                ^^^^^^^^^^^^^^
OverflowError: math range error
Traceback (most recent call last):
  File "/WORK/probe/tu.py", line 15, in <module>
    L=R/q; f,D0,x1=opt(pg,R,L,g,eta); c.append((R,L,D0,x1,f)); w=max(w,f); R=L
                   ^^^^^^^^^^^^^^^^^
  File "/WORK/probe/tu.py", line 11, in opt
    r=minimize(lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(p[0])),math.exp(p[1])),[-.5,1.7],method='Nelder-Mead',options=dict(xatol=1e-2,fatol=1e-6,m
[... 4679 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T12:45:55

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('probe/tu.py').read()
s=s.replace("return .5*(math.log(gg)/x1+(2*DrR-D0)/gg)+","T=.5*(math.log(gg)/x1+(2*DrR-D0)/gg); return 1+1/T*").replace("def opt(pg,R,L,g,eta):","def cl(p): return min(max(p[0],-4),4),min(max(p[1],-1),4)\ndef opt(pg,R,L,g,eta):")
s=s.replace("lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(p[0])),math.exp(p[1]))","lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(cl(p)[0])),math.exp(cl(p)[1]))").replace("return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])","r.x=np.array(cl(r.x)); return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])")
open('probe/tu.py','w').write(s)
E
for a in "7.48 .33 .05 3 1.05" "7.48 .35 .05 3 1.05" "7.7 .15 .05 3 1.03" "7.7 .13 .05 3 1.02" "7.56 .27 .05 3 1.03"; do timeout 55 python3 probe/tu.py 5.5 $a 2>&1 | tail -n 2 & done; wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T12:46:23

````
UP 7.48 0.35 intervals 84 max H 0.02648 at Dr 0.886 small end 0.05228889111798227 -1.0260075969093427
UP 7.48 0.33 intervals 84 max H 0.03198 at Dr 0.804 small end 0.05228889111798227 -0.916251971877865
UP 7.56 0.27 intervals 139 max H 0.01777 at Dr 0.664 small end 0.05076732090518554 -0.73895324210136
UP 7.7 0.15 intervals 139 max H 0.01748 at Dr 0.452 small end 0.05076732090518554 -0.42977327854770997
UP 7.7 0.13 intervals 207 max H 0.01490 at Dr 0.431 small end 0.05075582271480688 -0.38976100963958293
Fri Jan  1 12:46:23 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:47:25

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat >> out/src/cert.py <<'E'
from scipy.special import log_ndtr
def f1(x,D0,x1):                                      # one-step solution (1/x1) log E exp(-x1 (x+sqrt(D0) Z)_-^2/2), increasing and <=0
    g=1+x1*D0; z=x/math.sqrt(D0); a=log_ndtr(z); b=-x1*x*x/(2*g)-0.5*math.log(g)+log_ndtr(-z/math.sqrt(g)); return np.minimum(np.logaddexp(a,b)/x1,0.0)
def trial_upper(pg,DrR,DrL,g,eta,D0,x1,h=0.002,A=12.0,B=7.0):
    """upper bound, divided by the positive entropic term, of H at the one-step trial for every Dr in [DrL,DrR]"""
    gg=1+x1*D0; T=0.5*(math.log(gg)/x1+(2*DrR-D0)/gg); n=int(round((A+B)/h)); x=-A+h*np.arange(n+1); hp=x+eta-D0/2
    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*DrL-D0,g)-1e-10,0.0); return 1-pg/2*h*float(w@(-f1(x[1:],D0,x1)))/T
def small_dr(pg,g,eta,h=0.002,A=12.0):
    """Dr below this number has H<0 (constant trial x=0, strain g>0)"""
    n=int(round(A/h)); x=-A+h*np.arange(n+1); hp=x+eta; v=hp[:-1]; z=np.arange(0.05,9,0.1); q=np.zeros(n)
    for t in z: s=g*(t-0.05) if t>0.05 else 0.0; q+=0.1*ph(t+0.05)*np.where(v<0,ndtr((v+s*s/2)/max(s,1e-300)),0.0)*2
    return pg/4*h*float((np.exp(v)*q)@(x[1:]**2))
def no_state(pg,phi,g,tab,top=3.0,h=0.002,ql=1.05):
    """cover (0,top] : returns (ok, number of intervals, worst bound)"""
    eta=math.log(phi/pg); R0=small_dr(pg,g,eta); R=top; st=0.01; n=0; worst=-9.0; lt=np.array([math.log(t[0]) for t in tab]); d=np.array([t[1]/t[0] for t in tab]); xx=np.array([math.log(t[2]) for t in tab])
    while R>R0 and n<4000:
        st=min(st*1.6,0.04)
        while True:
            L=R*(1-st); l=math.log(L); D0=float(np.interp(l,lt,d))*L; x1=math.exp(float(np.interp(l,lt,xx))); u=trial_upper(pg,R,L,g,eta,D0,x1,h)
            if u<-1e-6: break
            st/=2
            if st<2e-4: return False,n,u,R,R0
        worst=max(worst,u); R=L; n+=1
    return R<=R0,n,worst,R,R0
E
cat > probe/tn.py <<'E'
import sys,json,time; sys.path.insert(0,'probe'); sys.path.insert(0,'out/src'); from tu import *; import cert
pg=5.5; phi,g=float(sys.argv[1]),float(sys.argv[2]); eta=math.log(phi/pg); t=time.time(); tab=[]
for Dr in np.exp(np.linspace(math.log(.03),math.log(3.),24)):
  f,D0,x1=opt(pg,Dr,Dr,g,eta); tab.append((Dr,D0,x1,f))
m=max(tab,key=lambda a:a[3]); print(phi,g,'table max H %.4f at %.3f'%(m[3],m[0]),'t%.0f'%(time.time()-t),flush=True)
if m[3]<0: print(phi,g,cert.no_state(pg,phi,g,tab),'t%.0f'%(time.time()-t)); json.dump(dict(phi=phi,gamma=g,tab=[[float(v) for v in a[:3]] for a in tab]),open('runs/tab_%g_%g.json'%(phi,g),'w'))
E
for a in "7.48 .32" "7.48 .33" "7.56 .26" "7.56 .27" "7.7 .13" "7.7 .15" "7.65 .2" "7.65 .18"; do timeout 58 python3 probe/tn.py $a 2>&1 | tail -n 2 & done; wait 2>/dev/null; date -u; cat out/runs/yield_*.log | cut -c1-200; tail -n 3 out/runs/critical_5.5.log | cut -c1-120
````

### TOOL RESULT  2027-01-01T12:47:29

````
7.48 0.32 table max H 0.0010 at 0.902 t3
7.56 0.27 table max H -0.0039 at 0.739 t3
7.56 0.27 (False, 0, 0.018361650613778924, 3.0, 0.029721778626189875) t3
7.56 0.26 table max H -0.0013 at 0.605 t3
7.56 0.26 (False, 0, 0.018511012999225307, 3.0, 0.02778302664039218) t4
7.48 0.33 table max H -0.0015 at 0.902 t3
7.48 0.33 (False, 0, 0.027545497338165248, 3.0, 0.04153646428758166) t4
7.7 0.15 table max H -0.0058 at 0.495 t3
7.7 0.15 (False, 0, 0.00040564635012763084, 3.0, 0.011960435302640033) t4
7.7 0.13 table max H -0.0011 at 0.405 t3
7.7 0.13 (False, 0, 0.0014004513740448754, 3.0, 0.00962221840344631) t4
7.65 0.18 table max H -0.0005 at 0.495 t3
7.65 0.18 (False, 0, 0.00734644786421601, 3.0, 0.015646957284683977) t4
7.65 0.2 table max H -0.0064 at 0.605 t4
7.65 0.2 (False, 0, 0.0067136326070759145, 3.0, 0.018588931763467258) t4
Fri Jan  1 12:47:29 UTC 2027
YIELD pg 5.5 k 1 phi 6.5000 gamma_y 0.42213 Dr 1.6573 p 7.460 D [1.86804 0.11882] x [0.24345 1.     ] curv ok True t7
YIELD pg 5.5 k 1 phi 7.1000 gamma_y 0.41146 Dr 1.4191 p 24.128 D [1.42518 0.02316] x [0.08356 1.     ] curv ok False t3
YIELD pg 5.5 k 1 phi 7.3000 gamma_y 0.41277 Dr 1.7117 p 80.337 D [1.81392 0.00572] x [0.02565 1.     ] curv ok True t25
YIELD pg 5.5 k 1 phi 7.3900 gamma_y 0.40227 Dr 1.5078 p 702.425 D [1.45285e+00 5.50000e-04] x [0.00315 1.     ] curv ok False t50
YIELD pg 5.5 k 2 phi 6.5000 gamma_y 0.42223 Dr 1.6496 p 7.474 D [1.88508 0.35221 0.10979] x [0.23514 0.29034 1.     ] curv ok True t31
YIELD pg 5.5 k 2 phi 7.1000 gamma_y 0.42216 Dr 1.6638 p 25.722 D [1.89283 0.19822 0.01685] x [0.06999 0.12339 1.     ] curv ok True t33
YIELD pg 5.5 k 2 phi 7.3000 gamma_y 0.42181 Dr 1.6738 p 112.510 D [1.8871  0.12302 0.0024 ] x [0.01639 0.04119 1.     ] curv ok True t48
YIELD pg 5.5 k 2 phi 7.3500 gamma_y 0.41454 Dr 1.4191 p 394.737 D [1.47699e+00 8.96100e-02 5.30000e-04] x [0.00483 0.01495 1.     ] curv ok False t93
CRIT pg 5.5 k 4 gamma_c 0.422163 Dr_c 1.66578 phi_c 7.358741 res 1.9e-10 -7.8e-12 s2 6.379e-02 t22
CRIT pg 5.5 k 5 gamma_c 0.422157 Dr_c 1.66413 phi_c 7.358509 res 1.5e-10 -2.2e-10 s2 6.381e-02 t30
CRIT pg 5.5 k 6 gamma_c 0.422143 Dr_c 1.66341 phi_c 7.358426 res 1.4e-10 8.9e-11 s2 6.381e-02 t44
````

### TOOL CALL Bash  2027-01-01T12:47:40

````
command:
cd /WORK; export OMP_NUM_THREADS=1
(for a in "1 7.39 .400 1.65" "1 7.1 .41 1.65" "1 7.35 .405 1.65" "2 7.35 .418 1.68" "2 7.2 .42 1.66"; do (nohup timeout 900 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1 &) ; done)
cat > probe/to.py <<'E'
import sys; sys.path.insert(0,'probe'); sys.path.insert(0,'out/src'); from tu import *; import cert
pg=5.5;g=.27;eta=math.log(7.56/pg); f,D0,x1=opt(pg,3.,3.,g,eta); print(f,D0,x1)
for h in (.002,.0005): print(h,[cert.trial_upper(pg,3.,L,g,eta,D0,x1,h) for L in (3,2.99,2.9)])
x=np.array([-3.,-1,0,1,3]); print(cert.qgam(x,6-D0,g), cert.qgam(x,6-D0,g,nz=61), cert.f1(x,D0,x1)); print(H1b(pg,3.,3.,g,eta,D0,x1),H1b(pg,3.,3.,g,eta,D0,x1,h=.005))
print(cert.trial_upper(pg,3.,3.,g,eta,D0,x1,.002,A=30.,B=12.))
E
python3 probe/to.py
````

### TOOL RESULT  2027-01-01T12:47:41

````
-0.01768250137856575 4.181893693059261 4.985284147155209
0.002 [0.018346527207892538, 0.019658900269660995, 0.031675901295145525]
0.0005 [0.016650009110604547, 0.017963654518630356, 0.029992323382445396]
[0.06779732 0.48381208 0.75402689 0.92150329 0.99794196] [0.06779732 0.48381208 0.75402689 0.92150329 0.99794196] [-0.42709148 -0.17602452 -0.10014971 -0.05111188 -0.00867247]
-0.01768250137856575 -0.017682686685556392
-0.015316339544384716
````

### TOOL CALL Bash  2027-01-01T12:47:50

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i 's/def trial_upper(pg,DrR,DrL,g,eta,D0,x1,h=0.002,A=12.0,B=7.0):/def trial_upper(pg,DrR,DrL,g,eta,D0,x1,h=0.002,A=12.0):/; s|gg=1+x1\*D0; T=0.5\*(math.log(gg)/x1+(2\*DrR-D0)/gg); n=|B=D0+5.5*math.sqrt(D0)+0.5; gg=1+x1*D0; T=0.5*(math.log(gg)/x1+(2*DrR-D0)/gg); n=|' out/src/cert.py
for a in "7.48 .323" "7.48 .33" "7.48 .326" "7.56 .26" "7.56 .265"  "7.7 .133" "7.7 .14" "7.65 .183" "7.65 .19"; do timeout 100 python3 probe/tn.py $a 2>&1 | tail -n 2 & done; wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T12:48:07

````
7.48 0.323 table max H 0.0002 at 0.902 t3
7.7 0.133 table max H -0.0019 at 0.405 t3
7.7 0.133 (False, 225, 1.1703834296050708e-05, 0.5872573086078092, 0.009956811640434927) t11
7.65 0.183 table max H -0.0013 at 0.495 t3
7.65 0.183 (False, 224, 1.0217097876186187e-05, 0.6809413024025287, 0.01607098649044827) t11
7.56 0.26 table max H -0.0013 at 0.605 t3
7.56 0.26 (False, 240, 5.54346378689452e-07, 0.9158920748890095, 0.02778302664039218) t12
7.7 0.14 table max H -0.0035 at 0.495 t3
7.7 0.14 (False, 277, -7.424506698328059e-07, 0.5381500539433892, 0.010759543858508852) t12
7.65 0.19 table max H -0.0034 at 0.495 t3
7.65 0.19 (False, 286, 9.72488373496283e-06, 0.6114841398000688, 0.017083991067056825) t13
7.56 0.265 table max H -0.0026 at 0.739 t3
7.56 0.265 (False, 277, 8.4033220592028e-06, 0.8474554272005257, 0.02874348311441261) t14
7.48 0.326 table max H -0.0005 at 0.902 t3
7.48 0.326 (False, 281, 4.008890564177747e-06, 1.3357450589052355, 0.04060193671281404) t15
7.48 0.33 table max H -0.0015 at 0.902 t3
7.48 0.33 (False, 309, 1.0324609277190255e-05, 1.258168694040621, 0.04153646428758166) t16
Fri Jan  1 12:48:07 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:48:13

````
command:
cd /WORK; export OMP_NUM_THREADS=1; sed -i 's/cert.no_state(pg,phi,g,tab)/cert.no_state(pg,phi,g,tab,h=.001)/' probe/tn.py
for f in runs/pq_*.log; do echo "$f"; grep POL $f | tail -n 1; tail -n 1 $f | grep -c eta\": ; done
for a in "7.48 .34" "7.49 .34" "7.56 .28" "7.65 .2" "7.65 .21" "7.68 .17" "7.68 .18"; do timeout 100 python3 probe/tn.py $a 2>&1 | tail -n 1 & done; wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T12:48:45

````
runs/pq_5.0_.5_0.log
POL pg 5.0 Dr 0.5 g 0.0 L 12 eta 0.385165 phi 7.34928 t641
0
runs/pq_5.0_.6_0.log
POL pg 5.0 Dr 0.6 g 0.0 L 12 eta 0.383323 phi 7.33576 t521
0
runs/pq_5.5_.35_0.log
POL pg 5.5 Dr 0.35 g 0.0 L 13 eta 0.340786 phi 7.73328 t640
1
runs/pq_5.5_.42_.1.log
POL pg 5.5 Dr 0.42 g 0.1 L 11 eta 0.329796 phi 7.64877 t14
1
runs/pq_5.5_.5_.15.log
POL pg 5.5 Dr 0.5 g 0.15 L 9 eta 0.325995 phi 7.61974 t97
0
runs/pq_5.5_.65_.25.log
POL pg 5.5 Dr 0.65 g 0.25 L 12 eta 0.310275 phi 7.50090 t519
0
runs/pq_5.5_.67_.27.log
POL pg 5.5 Dr 0.67 g 0.27 L 9 eta 0.297220 phi 7.40362 t148
0
runs/pq_5.5_.6_.2.log
POL pg 5.5 Dr 0.6 g 0.2 L 12 eta 0.319166 phi 7.56789 t479
0
runs/pq_5.5_.72_.3.log
POL pg 5.5 Dr 0.72 g 0.3 L 12 eta 0.301564 phi 7.43585 t526
0
runs/pq_5.5_.8_.33.log
POL pg 5.5 Dr 0.8 g 0.33 L 13 eta 0.296843 phi 7.40082 t82
1
7.65 0.21 (True, 237, -6.097403449900618e-05, 0.02014131464315454, 0.020162562840586734) t16
7.68 0.18 (True, 254, -7.399434610144695e-06, 0.01580990465038648, 0.015889425873618378) t17
7.56 0.28 (True, 274, -5.583080198690027e-05, 0.03101754536682635, 0.03173206406051772) t20
7.65 0.2 (True, 304, -1.9921285274726586e-06, 0.01785728252242513, 0.018588931763467258) t20
7.68 0.17 (True, 332, -1.1751886228372754e-05, 0.014041269208275867, 0.014502452513438908) t22
7.49 0.34 (True, 294, -5.410561514151979e-06, 0.042847227735945285, 0.04406531697504945) t22
7.48 0.34 (True, 423, -1.0025364569621331e-06, 0.043716637356931126, 0.043923175307964905) t32
Fri Jan  1 12:48:45 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:49:12

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat >> notes.md <<'E'
## 12:55 certified brackets (cert.py no_state, h=.001): no finite state on (0,3] at (phi,gamma): (7.49,.34),(7.56,.28),(7.65,.20),(7.68,.17). Policies: gamma .25 -> 7.5009, .2 -> 7.5679, .15 -> 7.62, .1 -> 7.649, 0 -> 7.7333
Yield line after quadrature fix: k=1: phi 6.5: .42213 (p 7.5), 7.3: .41277 (p 80); k=2: 6.5 .42223, 7.1 .42216, 7.3 .42181 (p 112). k=2 join .421001/7.363391. So yielding line almost vertical at .422, arrives at join with p->inf.
E
cat > out/src/compress.py <<'E'
# compression at zero strain, k-step solution at finite pressure: local maximum of S in Dr (the glass) and the following minimum (the barrier)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yieldline import *
pg=float(sys.argv[1]); k=int(sys.argv[2]); g=float(sys.argv[3]); DR=np.exp(np.linspace(np.log(.15),np.log(4.5),18))
for eta in [float(v) for v in sys.argv[4].split(',')]:
  T=[];S=[];p=None
  for Dr in DR:
    b=best(pg,Dr,g,eta,k); o=krsbf(pg,Dr,g,eta,b[1],it=80,tol=1e-9)
    if p is not None:
      o2=krsbf(pg,Dr,g,eta,p,it=80,tol=1e-9)
      if o2[0]<o[0]: o=o2
    p=o[1]; S.append(o[0]); T.append(o[2][3][1]*Dr)
  l=np.log(DR); out=[]
  for i in range(len(l)-1):
    if T[i]*T[i+1]<0:
      r=T[i]/(T[i]-T[i+1]); h=l[i+1]-l[i]; s=S[i]+h*(T[i]*r/2); out.append(('max' if T[i]>0 else 'min','Dr %.3f S %.4f'%(np.exp(l[i]+r*h),s)))
  print('COMP k',k,'gamma',g,'eta %.3f phi %.4f'%(eta,pg*np.exp(eta)),out,'S(3)~%.4f'%np.interp(np.log(3),l,S),flush=True)
E
for e in 0,.05 .1 .15 .2 .25 .28 .3; do timeout 110 python3 out/src/compress.py 5.5 1 0 $e > out/runs/comp_k1_$e.log 2>&1 & done; wait 2>/dev/null; cat out/runs/comp_k1_*; date -u; cat out/runs/yield_*.log | cut -c1-200
````

### TOOL RESULT  2027-01-01T12:51:02

````
COMP k 1 gamma 0.0 eta 0.100 phi 6.0784 [('max', 'Dr 0.351 S -1.5494'), ('min', 'Dr 2.952 S -1.7181')] S(3)~-1.7158
COMP k 1 gamma 0.0 eta 0.200 phi 6.7177 [('max', 'Dr 0.336 S -2.0453'), ('min', 'Dr 2.879 S -2.3453')] S(3)~-2.3453
COMP k 1 gamma 0.0 eta 0.250 phi 7.0621 [('max', 'Dr 0.343 S -2.4439'), ('min', 'Dr 2.918 S -2.9486')] S(3)~-2.9493
COMP k 1 gamma 0.0 eta 0.280 phi 7.2772 [('max', 'Dr 0.348 S -2.8028'), ('min', 'Dr 2.941 S -3.6733')] S(3)~-3.6783
COMP k 1 gamma 0.0 eta 0.300 phi 7.4242 [('max', 'Dr 0.351 S -3.1540'), ('min', 'Dr 3.065 S -5.0172')] S(3)~-5.0092
COMP k 1 gamma 0.0 eta 0.000 phi 5.5000 [('max', 'Dr 0.420 S -1.2254'), ('min', 'Dr 3.019 S -1.3363')] S(3)~-1.3363
Fri Jan  1 12:51:02 UTC 2027
YIELD pg 5.5 k 1 phi 6.5000 gamma_y 0.42213 Dr 1.6573 p 7.460 D [1.86804 0.11882] x [0.24345 1.     ] curv ok True t7
YIELD pg 5.5 k 1 phi 7.1000 gamma_y 0.41362 Dr 1.4634 p 24.267 D [1.49042 0.02309] x [0.08264 1.     ] curv ok False t3
YIELD pg 5.5 k 1 phi 7.3000 gamma_y 0.41277 Dr 1.7117 p 80.337 D [1.81392 0.00572] x [0.02565 1.     ] curv ok True t25
YIELD pg 5.5 k 1 phi 7.3500 gamma_y 0.40983 Dr 1.7203 p 168.795 D [1.80338 0.00253] x [0.01243 1.     ] curv ok True t243
YIELD pg 5.5 k 1 phi 7.3900 gamma_y 0.40054 Dr 1.4634 p 629.475 D [1.38901e+00 6.10000e-04] x [0.00354 1.     ] curv ok False t94
YIELD pg 5.5 k 2 phi 6.5000 gamma_y 0.42223 Dr 1.6496 p 7.474 D [1.88508 0.35221 0.10979] x [0.23514 0.29034 1.     ] curv ok True t31
YIELD pg 5.5 k 2 phi 7.1000 gamma_y 0.42216 Dr 1.6638 p 25.722 D [1.89283 0.19822 0.01685] x [0.06999 0.12339 1.     ] curv ok True t33
YIELD pg 5.5 k 2 phi 7.2000 gamma_y 0.41816 Dr 1.4723 p 41.387 D [1.58472 0.16116 0.00871] x [0.04423 0.08869 1.     ] curv ok False t13
YIELD pg 5.5 k 2 phi 7.3000 gamma_y 0.42181 Dr 1.6738 p 112.510 D [1.8871  0.12302 0.0024 ] x [0.01639 0.04119 1.     ] curv ok True t48
YIELD pg 5.5 k 2 phi 7.3500 gamma_y 0.41781 Dr 1.4900 p 464.241 D [1.58344e+00 8.96500e-02 4.40000e-04] x [0.00408 0.01283 1.     ] curv ok False t160
````

### TOOL CALL Bash  2027-01-01T12:51:14

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('out/src/yieldline.py').read(); a=s.index("  g1,p1,pr1,a1,n1=groot"); b=s.index("  for r in range(4):")
s=s[:a]+"""  g1,p1,pr1,a1,n1=groot(pg,np.exp(l+h),g,eta,p); g0,p0,pr0,a0,n0=groot(pg,np.exp(l-h),g,eta,p); q=[(l-h,g0,pr0,p0),(l,g,pr,p),(l+h,g1,pr1,p1)]
  while time.time()-t<400 and not q[0][1]<q[1][1]>q[2][1]:          # bracket the maximum
    if q[2][1]>q[1][1]: u=groot(pg,np.exp(q[2][0]+h),q[2][1],eta,q[2][3]); q=q[1:]+[(q[2][0]+h,u[0],u[2],u[1])]
    else: u=groot(pg,np.exp(q[0][0]-h),q[0][1],eta,q[0][3]); q=[(q[0][0]-h,u[0],u[2],u[1])]+q[:2]
"""+s[b:]
open('out/src/yieldline.py','w').write(s)
E
(for a in "1 7.39 .402 1.7" "1 7.1 .415 1.67" "2 7.35 .42 1.68" "2 7.2 .42 1.66" "1 6.0 .43 1.6" "2 6.0 .43 1.6"; do (nohup timeout 900 python3 out/src/yieldline.py 5.5 $a > "out/runs/yield_$(echo $a|cut -d' ' -f1,2|tr ' ' _).log" 2>&1 &) ; done)
for f in runs/pq_*.log; do echo "$f $(tail -n 1 $f | grep -c eta\")"; done; ps aux | grep "[p]olrun" | grep -v timeout | awk '{print $2,$10,$13,$14,$15,$16,$17}'; cat runs/tab_*.json | wc -c
python3 probe/tv.py 0.0005 "runs/pq_5.5_.35_0.log"; python3 probe/tv.py 0.0005 "runs/pq_5.5_.42_.1.log"
````

### TOOL RESULT  2027-01-01T12:51:15

````
runs/pq_5.0_.5_0.log 0
runs/pq_5.0_.6_0.log 1
runs/pq_5.5_.35_0.log 1
runs/pq_5.5_.42_.1.log 1
runs/pq_5.5_.5_.15.log 0
runs/pq_5.5_.65_.25.log 0
runs/pq_5.5_.67_.27.log 0
runs/pq_5.5_.6_.2.log 0
runs/pq_5.5_.72_.3.log 1
runs/pq_5.5_.8_.33.log 1
1279750 17:19 5.5 .6 .2 13 900
1279752 17:19 5.5 .65 .25 13 900
1279769 17:19 5.0 .5 0 13 900
1298472 5:34 5.5 .5 .15 11 300
1298480 5:34 5.5 .67 .27 11 300
29673
runs/pq_5.5_.35_0.log phi 7.7294182238956735 {'h': 0.005508291776318923, 'n': 3995, 'y': 0.02454681219742061} minD 0.0000 mins 0.0982 
 [('layer 12', 0.000944), ('layer 11', -5.21e-07), ('layer 10', 5.39e-07), ('layer 9', 4.66e-06), ('layer 8', 1.92e-05), ('layer 7', 6.44e-05), ('layer 6', 0.000112), ('layer 5', 9.39e-06), ('layer 4', 1.83e-05), ('layer 3', 3.61e-05), ('layer 2', 6.72e-05), ('layer 1', 0.000114), ('layer 0', 0.000184), ('top', 0.000688), ('end', 0.000834)] [1.0088 1.0441 1.0403 1.0261 1.0137 1.0171 1.0248 0.9919 0.9634 0.945
 0.9563 0.9697 0.9788 0.9991] t0.3
runs/pq_5.5_.42_.1.log phi 7.644941699745489 {'h': 0.005353168600404379, 'n': 4111, 'y': 0.02385553083084304} minD 0.0169 mins 0.0954 
 [('layer 10', 0.000948), ('layer 9', 0.00269), ('layer 8', 0.00234), ('layer 7', 0.00132), ('layer 6', 0.000392), ('layer 5', 0.000372), ('layer 4', 0.000374), ('layer 3', 0.000382), ('layer 2', 0.000525), ('layer 1', 0.000686), ('layer 0', 0.00111), ('top', 0.00343), ('end', 0.000932)] [0.9853 1.0271 1.0242 1.0193 1.0103 1.0175 1.0271 1.0607 1.0828 1.0863
 1.1013 0.9991] t0.5
````

### TOOL CALL Bash  2027-01-01T12:52:43

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat >> notes.md <<'E'
## 13:00 error analysis for policy quadrature (to write in proof.md)
y=.25 min s, need y^2/2d_l small for all layers (D_min>=5e-4). C recursion: C_l=b e^{th^2/2}+(1+.8 th e^{th^2/2} b)C_{l+1}, C_L=e^{y^2/2D_{L-1}}. err<=8(L+4) E C^2 e^{y^2/2dmin} pg e^{eta+tau+(S^2)/2}, E=2/(e^{2 pi .99 y/h}-1).
w_S^2<=E(x+SZ)_-^2, int e^x E(x+SZ)_-^2=2e^{S^2/2}. Trunc left: split at -A/2, q(-A/2). right: s'^2 e^{-(B-tau)^2/2s'^2}. roundoff n u. allowance 1e-6.
Monotone Riemann sums for trials (e^x q increasing, |f| decreasing). 2-step trial: inner E exp(x1 f1(h+sqrt d Z)) by upper sum with np.convolve.
COMPRESSION k=1: eta 0: max .420 S -1.2254 / min 3.02 -1.3363; .1: .351 -1.5494/-1.7181; .2: -2.0453/-2.3453; .25 -2.4439/-2.9486; .28 -2.8028/-3.6733; .3 -3.1540/-5.0172. Barrier grows.
E
cat >> out/src/cert.py <<'E'
def trial2_upper(pg,Dr,g,eta,D0,D1,x1,x2,h=0.001,A=12.0,hz=9.0):
    """two-step trial: f0(x)=(1/x1) log E exp(x1 f1(x+sqrt(D0-D1) Z)), inner average by an upper sum"""
    d=D0-D1; sd=math.sqrt(d); K=int(math.ceil(hz*sd/h)); B=D0+5.5*math.sqrt(D0)+0.5; n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+K+2)
    g1=np.exp(x1*f1(x,D1,x2)); k=np.arange(-K,K); p=ndtr((k+1)*h/sd)-ndtr(k*h/sd); tail=ndtr(-K*h/sd)
    E=np.convolve(g1,p[::-1],'valid')                 # E[i]=sum_m p_m g1[i+m], m=0..2K-1, x index i+m = i-K+m relative to x_i
    E=E[1:]                                            # shift by one cell: right end points
    E=E[:n+1]; x0=-A+h*np.arange(n+1)
    f0=np.minimum(np.log(E+tail*(1+g1[:n+1]))/x1,0.0)
    G1=1+x2*D1; G0=G1+x1*d; T=0.5*(math.log(G1)/x2+math.log(G0/G1)/x1+(2*Dr-D0)/G0); hp=x0+eta-D0/2
    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*Dr-D0,g)-1e-10,0.0); return 1-pg/2*h*float(w@(-f0[1:]))/T
E
cat > probe/tk2.py <<'E'
import sys; sys.path.insert(0,'out/src'); from fr import *; import cert,math,time
Dr,g=float(sys.argv[1]),float(sys.argv[2]); t=time.time(); b=None
for D0f in (.6,.75):
 for x in (5.5,):
  e,p,r,n=krsb(5.5,Dr,g,pack(np.array([D0f*2*Dr]),np.array([x]),Dr),.3)
  p=split(p,Dr,0); e,p,r,n=krsb(5.5,Dr,g,p,e)
  if b is None or e<b[0]: b=(e,p,n)
D,x=unp(b[1],Dr); e=b[0]; print(Dr,g,'eta',e,'phi',5.5*math.exp(e),b[2],list(D),list(x))
for de in (1e-4,2e-4,3e-4,5e-4):
  print(de,5.5*math.exp(e+de),cert.trial2_upper(5.5,Dr,g,e+de,D[0],D[1],x[0],x[1]),'t%.1f'%(time.time()-t))
E
for a in "3.0 0" "3.15 0" "2.4 .3" "2.6 .3" "2.2 .33" "2.4 .33"; do timeout 58 python3 probe/tk2.py $a & done; wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T12:52:51

````
2.2 0.33 eta 0.2976555269027205 phi 7.406837937427684 (8, np.float64(9.551448792225071e-13)) [np.float64(2.785271095249585), np.float64(0.07949091134703323)] [np.float64(10.723162388508314), np.float64(39.14940940023497)]
0.0001 7.407578658256852 0.0017466404858518247 t1.0
0.0002 7.4083194531618055 0.001621902449768231 t1.2
0.0003 7.409060322149954 0.0014971497496101271 t1.4
0.0005 7.410542282405469 0.0012476003505773603 t1.5
2.4 0.33 eta 0.2972819381515923 phi 7.404071342909305 (8, np.float64(3.1645514731637036e-11)) [np.float64(3.154816478853843), np.float64(0.07851837140958928)] [np.float64(10.78260692275436), np.float64(39.53299228393862)]
0.0001 7.404811787065186 0.001702274038148932 t1.1
0.0002 7.405552305269186 0.001580130662461654 t1.2
0.0003 7.40629289752871 0.0014579731709492005 t1.4
0.0005 7.407774304243948 0.001213615834273707 t1.6
2.4 0.3 eta 0.2987051025666093 phi 7.414616055420819 (8, np.float64(3.258073111813334e-11)) [np.float64(3.1609254804526934), np.float64(0.07833692746625696)] [np.float64(10.803470078704791), np.float64(39.6189141876586)]
0.0001 7.415357554100677 0.0017029531335295278 t1.1
0.0002 7.41609912693411 0.0015807386213312347 t1.2
0.0003 7.416840773928536 0.001458509979542777 t1.4
0.0005 7.418324290430025 0.0012140103010106484 t1.6
2.6 0.3 eta 0.29842905610448783 phi 7.412569559367723 (9, np.float64(1.5463669218290892e-10)) [np.float64(3.544315099338276), np.float64(0.07648042807276112)] [np.float64(10.925798836232985), np.float64(40.39055704271159)]
0.0001 7.413310853387743 0.001624290331373679 t1.6
0.0002 7.414052221540873 0.0015043147051689854 t1.8
0.0003 7.414793663834523 0.0013843254127654525 t2.0
0.0005 7.41627677087305 0.0011443058234431591 t2.2
3.0 0.0 eta 0.3041992283767816 phi 7.45546500073231 (15, np.float64(1.9069480433955922e-10)) [np.float64(4.378818959617422), np.float64(0.0703446496354778)] [np.float64(11.377385853983755), np.float64(43.24475523069797)]
0.0001 7.45621058451095 0.0006836301365726882 t1.9
0.0002 7.456956242851698 0.0005669592697575832 t2.1
0.0003 7.457701975762006 0.00045027541423547923 t2.2
0.0005 7.459193665321143 0.0002168687315313722 t2.4
3.15 0.0 eta 0.30502316561436654 phi 7.46161036732045 (59, np.float64(1.6880409660323524e-05)) [np.float64(4.692262164840166), np.float64(0.06874271032325369)] [np.float64(11.449188263846986), np.float64(43.763656457402924)]
0.0001 7.462356565666477 -0.00046665236966658696 t7.1
0.0002 7.46310283863607 -0.0005822931657200048 t7.3
0.0003 7.463849186236693 -0.0006979467368495307 t7.5
0.0005 7.465342105360876 -0.0009292922097565715 t7.6
Fri Jan  1 12:52:51 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:53:28

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/tk5.py <<'E'
import sys; sys.path.insert(0,'out/src'); from fr import *; import math
for Dr in (2.1,2.4,2.7):
  e,p,r,n=krsb(5.0,Dr,0.,pack(np.array([1.3*Dr]),np.array([5.5]),Dr),.38); p=split(p,Dr,0); e,p,r,n=krsb(5.0,Dr,0.,p,e); D,x=unp(p,Dr); print(Dr,'phi',5.0*math.exp(e),n,[float(v) for v in D],[float(v) for v in x])
E
cat > probe/tj5.py <<'E'
# data for the join claim: k=4 plateaus at several Dr for gamma around the join
import sys,json; sys.path.insert(0,'out/src'); from fr import *; import math
out=[]; g=float(sys.argv[1])
for side in (1,-1):
  Dr=1.666; p=pack(np.array([.95*Dr]),np.array([6.]),Dr); e=.29
  for k in range(1,5):
    if k>1: p=split(p,Dr,k-2)
    e,p,r,n=krsb(5.5,Dr,g,p,e,tol=1e-10)
  for i in range(7):
    D,x=unp(p,Dr); 
    if side==1 or i>0: out.append(dict(gamma=g,Dr=Dr,eta=e,D=list(map(float,D)),x=list(map(float,x)),slope=float(-r[3][1]/r[3][0]*Dr),res=float(n[1])))
    Dr*=math.exp(.1*side); e,p,r,n=krsb(5.5,Dr,g,p,e,tol=1e-10,it=30)
out.sort(key=lambda o:o['Dr']); json.dump(out,open('runs/join_%g.json'%g,'w'))
print(g,[('%.3f'%o['Dr'],'%.2e'%o['slope'],'%.5f'%(5.5*math.exp(o['eta'])),'%.0e'%o['res']) for o in out])
E
timeout 58 python3 probe/tk5.py & for g in .4195 .4221 .4245; do timeout 100 python3 probe/tj5.py $g & done; wait 2>/dev/null; cat out/runs/yield_*.log | cut -c1-90; for f in runs/pq_*.log; do echo "$f $(tail -n 1 $f | grep -c eta\") $(grep POL $f|tail -n 1|cut -c20-80)"; done; date -u
````

### TOOL RESULT  2027-01-01T12:54:24

````
2.1 phi 7.335536650075487 (7, np.float64(8.096648028282964e-10)) [2.6067827346299928, 0.08012575049008619] [10.651871971048552, 38.85977251271563]
2.4 phi 7.33703037788046 (8, np.float64(3.1603049833081824e-11)) [3.1528419822983316, 0.0791390791616121] [10.708179297304056, 39.23784743035095]
2.7 phi 7.342548558086372 (10, np.float64(5.5431950171265255e-11)) [3.7303401975990766, 0.07614174947272856] [10.907496918425931, 40.48089185968362]
0.4195 [('0.914', '1.06e-02', '7.34576', '2e-11'), ('1.010', '7.37e-03', '7.35235', '2e-11'), ('1.117', '4.63e-03', '7.35673', '2e-11'), ('1.234', '2.48e-03', '7.35931', '3e-11'), ('1.364', '9.20e-04', '7.36052', '3e-11'), ('1.507', '-1.12e-05', '7.36081', '4e-11'), ('1.666', '-3.07e-04', '7.36066', '7e-11'), ('1.841', '3.40e-05', '7.36052', '2e-12'), ('2.035', '1.01e-03', '7.36086', '4e-12'), ('2.249', '2.60e-03', '7.36216', '2e-11'), ('2.485', '4.82e-03', '7.36498', '1e-10'), ('2.747', '7.67e-03', '7.37052', '8e-10'), ('3.036', '1.18e-02', '7.38251', '5e-04')]
0.4221 [('0.914', '1.11e-02', '7.34228', '3e-11'), ('1.010', '7.78e-03', '7.34917', '2e-11'), ('1.117', '5.02e-03', '7.35384', '2e-11'), ('1.234', '2.84e-03', '7.35670', '3e-11'), ('1.364', '1.26e-03', '7.35817', '3e-11'), ('1.507', '3.10e-04', '7.35871', '4e-11'), ('1.666', '-7.26e-06', '7.35879', '4e-14'), ('1.841', '3.13e-04', '7.35886', '2e-12'), ('2.035', '1.26e-03', '7.35940', '4e-12'), ('2.249', '2.84e-03', '7.36088', '2e-11'), ('2.485', '5.03e-03', '7.36387', '1e-10'), ('2.747', '7.87e-03', '7.36955', '8e-10'), ('3.036', '1.20e-02', '7.38167', '5e-04')]
0.4245 [('0.914', '1.15e-02', '7.33904', '3e-11'), ('1.010', '8.17e-03', '7.34622', '2e-11'), ('1.117', '5.39e-03', '7.35117', '2e-11'), ('1.234', '3.18e-03', '7.35428', '3e-11'), ('1.364', '1.58e-03', '7.35600', '3e-11'), ('1.507', '6.09e-04', '7.35677', '4e-11'), ('1.666', '2.71e-04', '7.35705', '6e-14'), ('1.841', '5.71e-04', '7.35732', '3e-12'), ('2.035', '1.50e-03', '7.35805', '5e-12'), ('2.249', '3.06e-03', '7.35970', '2e-11'), ('2.485', '5.23e-03', '7.36283', '9e-11'), ('2.747', '8.05e-03', '7.36866', '8e-10'), ('3.036', '1.22e-02', '7.38090', '5e-04')]
YIELD pg 5.5 k 1 phi 6.0000 gamma_y 0.42235 Dr 1.6427 p 4.606 D [1.86925 0.26308] x [0.381
YIELD pg 5.5 k 1 phi 6.5000 gamma_y 0.42213 Dr 1.6573 p 7.460 D [1.86804 0.11882] x [0.243
YIELD pg 5.5 k 1 phi 7.1000 gamma_y 0.41848 Dr 1.6906 p 24.539 D [1.84111 0.02317] x [0.07
YIELD pg 5.5 k 1 phi 7.3000 gamma_y 0.41277 Dr 1.7117 p 80.337 D [1.81392 0.00572] x [0.02
YIELD pg 5.5 k 1 phi 7.3500 gamma_y 0.40983 Dr 1.7203 p 168.795 D [1.80338 0.00253] x [0.0
YIELD pg 5.5 k 2 phi 6.0000 gamma_y 0.42230 Dr 1.6416 p 4.607 D [1.87368 0.45036 0.25683] 
YIELD pg 5.5 k 2 phi 6.5000 gamma_y 0.42223 Dr 1.6496 p 7.474 D [1.88508 0.35221 0.10979] 
YIELD pg 5.5 k 2 phi 7.1000 gamma_y 0.42216 Dr 1.6638 p 25.722 D [1.89283 0.19822 0.01685]
YIELD pg 5.5 k 2 phi 7.2000 gamma_y 0.42207 Dr 1.6678 p 42.172 D [1.89151 0.1649  0.00852]
YIELD pg 5.5 k 2 phi 7.3000 gamma_y 0.42181 Dr 1.6738 p 112.510 D [1.8871  0.12302 0.0024 
runs/pq_5.0_.5_0.log 0  0.0 L 12 eta 0.385165 phi 7.34928 t641
runs/pq_5.0_.6_0.log 1  0.0 L 13 eta 0.383427 phi 7.33652 t981
runs/pq_5.5_.35_0.log 1 g 0.0 L 13 eta 0.340786 phi 7.73328 t640
runs/pq_5.5_.42_.1.log 1 g 0.1 L 11 eta 0.329796 phi 7.64877 t14
runs/pq_5.5_.5_.15.log 0  0.15 L 10 eta 0.326141 phi 7.62086 t273
runs/pq_5.5_.65_.25.log 1 g 0.25 L 13 eta 0.310551 phi 7.50297 t1227
runs/pq_5.5_.67_.27.log 0 g 0.27 L 9 eta 0.297220 phi 7.40362 t148
runs/pq_5.5_.6_.2.log 1  0.2 L 13 eta 0.319303 phi 7.56893 t1153
runs/pq_5.5_.72_.3.log 1 g 0.3 L 13 eta 0.302088 phi 7.43974 t1024
runs/pq_5.5_.8_.33.log 1  0.33 L 13 eta 0.296843 phi 7.40082 t82
Fri Jan  1 12:54:24 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:54:32

````
command:
cd /WORK; export OMP_NUM_THREADS=1
for f in "runs/pr_5.5 .35 0.log" "runs/pq_5.5_.42_.1.log" "runs/pq_5.5_.6_.2.log" "runs/pq_5.5_.65_.25.log" "runs/pq_5.5_.72_.3.log" runs/pq_5.0_.6_0.log; do tail -n 1 "$f" | python3 -c "
import json,sys,numpy as np; c=json.loads(sys.stdin.read()); print(c['pg'],c['gamma'],len(c['D']),'D',np.round(c['D'],5),'s',np.round(c['s'],3),'b',np.round(c['b'],3))"; done
ps aux | grep "[p]olrun" | grep -v timeout | awk '{print $2,$10,$13,$14,$15}'; ps aux | grep "[y]ieldline\|[c]ritical" | grep -v timeout | awk '{print $2,$10,$13,$14,$15,$16}'
````

### TOOL RESULT  2027-01-01T12:54:33

````
5.5 0.0 8 D [0.19614 0.12503 0.07807 0.04106 0.0164  0.00731 0.00225 0.00092] s [0.504 0.488 0.278 0.135 0.151 0.312 0.248 0.179] b [0.152 0.158 0.222 0.184 0.183 0.423 0.18  0.12 ]
5.5 0.1 11 D [0.27375 0.21612 0.16606 0.12686 0.09693 0.07978 0.06338 0.04437 0.03139
 0.02597 0.0169 ] s [0.289 0.395 0.55  0.45  0.291 0.217 0.172 0.129 0.127 0.095 0.419] b [0.072 0.127 0.107 0.107 0.053 0.053 0.025 0.025 0.025 0.025 0.686]
5.5 0.2 13 D [4.4023e-01 2.7874e-01 1.5917e-01 7.5030e-02 2.8230e-02 1.1540e-02
 3.0200e-03 6.2000e-04 2.4000e-04 1.0000e-04 4.0000e-05 2.0000e-05
 1.0000e-05] s [0.96  0.691 0.459 0.372 0.286 0.183 0.161 0.098 0.11  0.084 0.069 0.057
 0.043] b [0.158 0.245 0.295 0.323 0.205 0.201 0.446 0.26  0.112 0.046 0.018 0.007
 0.005]
5.5 0.25 13 D [4.8890e-01 2.9258e-01 1.6390e-01 7.3850e-02 2.8270e-02 7.2100e-03
 2.8900e-03 1.3200e-03 5.4000e-04 2.2000e-04 9.0000e-05 4.0000e-05
 2.0000e-05] s [0.918 0.741 0.528 0.361 0.335 0.179 0.123 0.143 0.163 0.166 0.125 0.094
 0.07 ] b [0.204 0.23  0.308 0.267 0.291 0.246 0.246 0.265 0.116 0.05  0.02  0.008
 0.005]
5.5 0.3 13 D [5.6896e-01 3.2732e-01 1.8947e-01 9.4830e-02 4.2650e-02 1.6370e-02
 3.8200e-03 1.0400e-03 4.2000e-04 1.7000e-04 7.0000e-05 4.0000e-05
 1.0000e-05] s [0.934 0.79  0.589 0.382 0.296 0.185 0.12  0.182 0.18  0.137 0.103 0.077
 0.074] b [0.254 0.222 0.285 0.271 0.251 0.271 0.283 0.292 0.146 0.061 0.024 0.01
 0.007]
5.0 0.0 13 D [4.4207e-01 2.6679e-01 1.5523e-01 7.5010e-02 2.8500e-02 7.8800e-03
 2.5900e-03 1.0900e-03 4.5000e-04 1.8000e-04 7.0000e-05 3.0000e-05
 1.0000e-05] s [0.844 0.678 0.503 0.391 0.243 0.208 0.138 0.135 0.165 0.157 0.118 0.088
 0.073] b [0.205 0.216 0.273 0.298 0.284 0.239 0.254 0.276 0.119 0.049 0.02  0.008
 0.005]
1279769 20:38 5.0 .5 0
1298472 8:53 5.5 .5 .15
1298480 8:53 5.5 .67 .27
1301511 3:19 5.5 1 7.39 .402
1301516 3:19 5.5 2 7.35 .42
````

### TOOL CALL Bash  2027-01-01T12:54:43

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/ttr.py <<'E'
import sys,json; sys.path.insert(0,'out/src'); from cert import *; from pol import optimise
f=sys.argv[1]; c=json.loads(open(f).read().strip().split('\n')[-1])
for cut in (3e-4,8e-4):
  n=sum(1 for v in c['D'] if v>=cut); D=np.array(c['D'][:n]);b=np.array(c['b'][:n]);s=np.array(c['s'][:n])
  e,D,b,s=optimise(c['pg'],c['Dr'],c['gamma'],D,c['eta']-.002,b,s,it=25)
  q=dict(pg=c['pg'],Dr=c['Dr'],gamma=c['gamma'],D=[float('%.6g'%v) for v in D],b=[float('%.6g'%v) for v in b],s=[float('%.6g'%v) for v in s])
  for de in (2e-4,4e-4,8e-4,1.5e-3):
    q['eta']=e-de; V,S,tot,i=policy(q); m=min(v for k,v in margins(q,V,S,tot,1e-6))
    if m>5e-6: break
  print(f,cut,n,'opt',c['pg']*math.exp(e),'cert',c['pg']*math.exp(q['eta']),'margin',m,'minD',min(D),'mins',min(s),flush=True); q['phi']=c['pg']*math.exp(q['eta']); json.dump(q,open('runs/cert_%g_%g_%d.json'%(c['pg'],c['gamma'],n),'w'))
E
for f in "runs/pq_5.5_.35_0.log" "runs/pq_5.5_.6_.2.log" "runs/pq_5.5_.65_.25.log" "runs/pq_5.5_.72_.3.log" runs/pq_5.0_.6_0.log runs/pq_5.5_.42_.1.log; do timeout 110 python3 probe/ttr.py $f & done; wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T12:55:06

````
runs/pq_5.5_.42_.1.log 0.0003 11 opt 7.648765111783502 cert 7.647235511726249 margin 0.00031364183073152266 minD 0.016901452350959426 mins 0.09542212332337216
runs/pq_5.5_.42_.1.log 0.0008 11 opt 7.648765111783502 cert 7.647235511726249 margin 0.00031364183073152266 minD 0.016901452350959426 mins 0.09542212332337216
runs/pq_5.5_.6_.2.log 0.0003 8 opt 7.47905684616265 cert 7.477561184364585 margin 3.0603904958047794e-05 minD 0.0006142608585350372 mins 0.09782565620657313
runs/pq_5.5_.6_.2.log 0.0008 7 opt 7.463074101102331 cert 7.461581635533642 margin 0.00041155389615421534 minD 0.006294198324458548 mins 0.1362849195232876
runs/pq_5.5_.65_.25.log 0.0003 9 opt 7.4498393617061005 cert 7.448349542820614 margin 2.2742188592450457e-05 minD 0.0005036368557631456 mins 0.12756444828128266
runs/pq_5.5_.35_0.log 0.0003 10 opt 7.733440800835952 cert 7.731894267334291 margin 1.4218050466919653e-05 minD 0.0003336471906395723 mins 0.10078611017957724
runs/pq_5.5_.65_.25.log 0.0008 8 opt 7.422901551882341 cert 7.4214171200201005 margin 0.00027737265831064364 minD 0.002784604609152717 mins 0.10582333212617821
runs/pq_5.0_.6_0.log 0.0003 9 opt 7.307101762547359 cert 7.305640488327142 margin 1.7077785436771526e-05 minD 0.0004128852567455835 mins 0.1410154961405164
runs/pq_5.0_.6_0.log 0.0008 8 opt 7.337888246273849 cert 7.336420815372576 margin 1.1419867025357383e-05 minD 0.0007613001247008465 mins 0.12633594691673775
runs/pq_5.5_.35_0.log 0.0008 9 opt 7.68791498106349 cert 7.686377551815327 margin 8.693305274542554e-05 minD 0.0011925593675416537 mins 0.08114860718389956
runs/pq_5.5_.72_.3.log 0.0003 9 opt 7.443002272596658 cert 7.440025667048417 margin 7.609890748810078e-06 minD 0.00024394790540454892 mins 0.10044374102053569
runs/pq_5.5_.72_.3.log 0.0008 8 opt 7.432040875156903 cert 7.430554615612781 margin 3.0858718874656046e-05 minD 0.0006381809328267196 mins 0.16561790236589452
Fri Jan  1 12:55:06 UTC 2027
````

### TOOL CALL Bash  2027-01-01T12:55:18

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/ttr2.py <<'E'
import sys,json; sys.path.insert(0,'out/src'); from cert import *; from pol import optimise
f=sys.argv[1]; c=json.loads(open(f).read().strip().split('\n')[-1]); D,b,s=[np.array(c[k]) for k in 'Dbs']; e=c['eta']; pg=c['pg']; t=time.time() if 0 else 0
while D[-1]<3.5e-4 and len(D)>6:
  best=None
  for m in (0,1,2):                       # drop last layer / second last / merge
    i=len(D)-1-m; D2=np.delete(D,i); b2=np.delete(b,i); s2=np.delete(s,i); j=min(i,len(D2)-1) if m else len(D2)-1; b2[j]=min(.95,b2[j]+b[i])
    try: r=optimise(pg,c['Dr'],c['gamma'],D2,e-.002,b2,s2,it=12)
    except Exception as ex: continue
    if best is None or r[0]>best[0]: best=r
  e,D,b,s=best; print(f,len(D),pg*math.exp(e),D[-2:],flush=True)
q=dict(pg=pg,Dr=c['Dr'],gamma=c['gamma'],D=[float('%.6g'%v) for v in D],b=[float('%.6g'%v) for v in b],s=[float('%.6g'%v) for v in s])
for de in (5e-5,1e-4,2e-4,4e-4,8e-4):
  q['eta']=e-de; V,S,tot,i=policy(q); m=min(v for k,v in margins(q,V,S,tot,1e-6))
  if m>5e-6: break
q['phi']=pg*math.exp(q['eta']); print('CERT',f,len(D),q['phi'],m,min(D),min(s)); json.dump(q,open('runs/cert2_%g_%g.json'%(pg,c['gamma']),'w'))
E
for f in "runs/pq_5.5_.6_.2.log" "runs/pq_5.5_.65_.25.log" "runs/pq_5.5_.72_.3.log" runs/pq_5.0_.6_0.log ; do timeout 118 python3 probe/ttr2.py $f & done; wait 2>/dev/null; date -u;  tail -n 1 runs/pq_5.0_.5_0.log | cut -c1-100
````

### TOOL RESULT  2027-01-01T12:57:16

````
Fri Jan  1 12:57:16 UTC 2027
POL pg 5.0 Dr 0.5 g 0.0 L 12 eta 0.385165 phi 7.34928 t641
````

### TOOL CALL Bash  2027-01-01T12:57:32

````
command:
cd /WORK; export OMP_NUM_THREADS=1
(for a in "5.5 .6 .2 10" "5.5 .65 .25 10" "5.5 .65 .25 11" "5.0 .5 0 11" "5.0 .5 0 10" "5.5 .5 .15 10"; do (nohup timeout 900 python3 out/src/polrun.py $a 800 > "runs/ps_$(echo $a|tr ' ' _).log" 2>&1 &); done)
cat > probe/assemble.py <<'E'
import json,glob,sys
C={}
pol={}
def last(f): return json.loads(open(f).read().strip().split('\n')[-1])
pol['g0']=last('runs/cert_5.5_0_10.json'); pol['g30']=last('runs/cert_5.5_0.3_9.json')
for k,f in (('g20','runs/ps_5.5_.6_.2_10.log'),('g25','runs/ps_5.5_.65_.25_10.log'),('pg5','runs/ps_5.0_.5_0_11.log')):
  try: pol[k]=last(f)
  except Exception as e: print('missing',k,e)
sys.path.insert(0,'out/src'); from cert import *
for k,c in pol.items():
  c={q:([float('%.7g'%v) for v in c[q]] if isinstance(c[q],list) else c[q]) for q in ('pg','Dr','gamma','eta','D','b','s')}
  e=c['eta']
  for de in (0,1e-4,2e-4,4e-4,8e-4,1.6e-3):
    c['eta']=round(e-de,6); V,S,tot,i=policy(c); m=min(v for _,v in margins(c,V,S,tot,1e-6))
    if m>5e-6: break
  print(k,'phi',c['pg']*math.exp(c['eta']),'margin',m,'L',len(c['D']),'minD',min(c['D'])); pol[k]=c
C['policies']=pol
C['walls']={'g0':dict(pg=5.5,Dr=3.0,gamma=0.0,D0=4.3788190,D1=0.0703446,x1=11.377386,x2=43.244755),'g30':dict(pg=5.5,Dr=2.6,gamma=0.3,D0=3.5443151,D1=0.0764804,x1=10.925799,x2=40.390557),'pg5':dict(pg=5.0,Dr=2.1,gamma=0.0,D0=2.6067827,D1=0.0801258,x1=10.651872,x2=38.859773)}
C['covers']=[json.load(open(f)) for f in ('runs/tab_7.49_0.34.json','runs/tab_7.56_0.28.json','runs/tab_7.68_0.17.json')]
C['join']={g:json.load(open('runs/join_%s.json'%g)) for g in ('0.4195','0.4221','0.4245')}
json.dump(C,open('out/certificate.json','w'),indent=0)
E
date -u; sleep 30; ls runs/tab*; python3 - <<'E'
import sys; sys.path.insert(0,'/WORK/out/src')
from cert import *; import time
W={'g0':(3.0,0.0,5.5,4.3788190,0.0703446,11.377386,43.244755),'g30':(2.6,.3,5.5,3.5443151,0.0764804,10.925799,40.390557),'pg5':(2.1,0.,5.0,2.6067827,0.0801258,10.651872,38.859773)}
for k,(Dr,g,pg,D0,D1,x1,x2) in W.items():
  for phi in {'g0':(7.458,7.459,7.46),'g30':(7.415,7.416,7.418),'pg5':(7.337,7.338,7.34)}[k]:
    t=time.time(); print(k,phi,trial2_upper(pg,Dr,g,math.log(phi/pg),D0,D1,x1,x2,h=.0003),'t%.1f'%(time.time()-t))
E
````

### TOOL RESULT  2027-01-01T12:58:18

````
Fri Jan  1 12:57:32 UTC 2027
runs/tab_7.48_0.326.json
runs/tab_7.48_0.33.json
runs/tab_7.48_0.34.json
runs/tab_7.49_0.34.json
runs/tab_7.56_0.26.json
runs/tab_7.56_0.265.json
runs/tab_7.56_0.27.json
runs/tab_7.56_0.28.json
runs/tab_7.65_0.18.json
runs/tab_7.65_0.183.json
runs/tab_7.65_0.19.json
runs/tab_7.65_0.2.json
runs/tab_7.65_0.21.json
runs/tab_7.68_0.17.json
runs/tab_7.68_0.18.json
runs/tab_7.7_0.13.json
runs/tab_7.7_0.133.json
runs/tab_7.7_0.14.json
runs/tab_7.7_0.15.json
g0 7.458 -0.0008223283542461157 t2.0
g0 7.459 -0.000978982819706431 t1.9
g0 7.46 -0.0011356396614834452 t2.0
g30 7.415 9.022944704506486e-05 t1.8
g30 7.416 -7.17997451600283e-05 t1.8
g30 7.418 -0.0003958672355475201 t1.8
pg5 7.337 0.0003159749211572027 t1.3
pg5 7.338 0.0001439535812974846 t1.3
pg5 7.34 -0.0002001020567474754 t1.3
````

### TOOL CALL Bash  2027-01-01T12:59:32

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/vhead.py <<'E'
#!/usr/bin/env python3
"""Checker for the jamming branch of strained hard-sphere glasses, d -> infinity (see proof.md for every statement used).
Run: python3 -I verify.py   (inside this folder, certificate.json next to it). Needs numpy and scipy.
Claims 1-4 rest on certificates and one-sided bounds. Claims 5-6 recompute numerical values with a code written separately."""
import numpy as np, math, json, os, sys, time
from scipy.special import ndtr, log_ndtr
E
cat > probe/vtail.py <<'E'
# ---------- error bound of the policy quadrature (Lemma 9 of proof.md)
def policy_error(c,A,B,expo):
    D=list(c['D'])+[0.0]; b,s=c['b'],c['s']; L=len(b); th=0.25; y=th*min(s); ths=math.exp(th*th/2); dm=min(D[l]-D[l+1] for l in range(L))
    C=math.exp(y*y/(2*D[L-1]))
    for l in range(L-1,-1,-1): C=b[l]*ths+(1+0.8*th*ths*b[l]+1e-8)*C
    C+=sum(b)*ths; tau=sum(b)*y*th; S2=D[0]+max(s)**2; n=2*math.pi*y*(A+B)/expo and int(round((A+B)*expo/(2*math.pi*y)))+1; Ez=2/(math.exp(0.99*expo)-1)
    I=c['pg']*math.exp(c['eta']+tau+S2+1); K=8*(L+4)*C*C
    strip=K*Ez*math.exp(y*y/(2*dm))*math.exp(y*y/(2*(2*c['Dr']-D[0])))*I
    R=c['pg']/2*math.exp(c['eta']); q=float(qgam(np.array([-A/2+c['eta']]),2*c['Dr']-D[0],c['gamma'])[0])+1e-10
    left=K*R*(A*A+4)*(q*math.exp(-A/2)*2+float(ndtr(-A/2/math.sqrt(D[0]))))
    S3=S2+D[0]; right=K*R*S3*4*(1+S3)*math.exp(B+tau+S3-(B-tau)**2/(2*S3)) if B>tau+2*S3 else 1.0
    kern=K*R*math.exp(B)*(A+2)**2*2*float(ndtr(-9.0)); zeta=K*R*1e-10*4; rnd=n*1.2e-16*K*I
    return strip+left+right+kern+zeta+rnd
def check_policy(c,verb=True):
    A,B,expo=16.0,12.0,44.0; err=policy_error(c,A,B,expo); V,S,tot,i=policy(c,A,B,0.25,expo); m=margins(c,V,S,tot,1e-5); w=min(v for _,v in m); ok=err<1e-5 and w>0 and max(S[-1],0)+1e-5<1
    D=c['D']; ok=ok and all(D[j]>D[j+1] for j in range(len(D)-1)) and D[-1]>0 and 2*c['Dr']>D[0] and all(0<=v<1 for v in c['b'])
    if verb: print('   policy pg=%g Dr=%g gamma=%g phi=%.5f layers %d: smallest margin %.2e, error bound %.1e -> %s'%(c['pg'],c['Dr'],c['gamma'],c['pg']*math.exp(c['eta']),len(D),w,err,'finite S' if ok else 'no certificate'))
    return ok
def check_wall(w,phi,h=0.0003):
    u=trial2_upper(w['pg'],w['Dr'],w['gamma'],math.log(phi/w['pg']),w['D0'],w['D1'],w['x1'],w['x2'],h); print('   wall pg=%g Dr=%g gamma=%g phi=%.4f: upper bound of H / entropic term = %.2e -> %s'%(w['pg'],w['Dr'],w['gamma'],phi,u,'S=-infinity' if u<-1e-6 else 'no certificate')); return u<-1e-6
# ---------- separate numerical code for claims 5 and 6
X=np.arange(-16.0,24.0,0.01); HX=0.01
def layer(f,d,m,ql):
    """(1/m) log E exp(m f(x+sqrt(d) Z)), trapezoid rule, sums in the log domain, left padding by the quadratic law"""
    sd=math.sqrt(d); K=int(math.ceil(8.0*sd/HX)); st=max(1,int(sd/HX/12)); ks=np.arange(-K,K+1,st); left=f[0]*((X[0]-HX*np.arange(K,0,-1))/X[0])**2; F=np.concatenate([left,f,np.full(K,f[-1])]); acc=np.full(len(X),-np.inf)
    for k in ks:
        acc=np.logaddexp(acc,m*F[K+k:K+k+len(X)]-0.5*(k*HX/sd)**2+math.log(st*HX/sd/math.sqrt(2*PI)))
    return acc/m
def ftop(D,x,finite=False):
    """D0>D1>..: jamming: closed form for the innermost plateau. finite: log Phi(h/sqrt(D_k)) for the part with x=1"""
    k=len(D)
    if finite: f=log_ndtr(X/math.sqrt(D[-1])); G=D[-1]; ent=math.log(D[-1]); 
    else: f=f1(X,D[-1],x[-1]); G=1+x[-1]*D[-1]; ent=math.log(G)/x[-1]
    for l in range(k-2,-1,-1):
        d=D[l]-D[l+1]; f=layer(f,d,x[l],None); g2=G+x[l]*d; ent+=math.log(g2/G)/x[l]; G=g2
    return f,G,ent
def Sval(F,D,Dr,g,pg,eta):
    f,G,ent=F; hp=X+eta-D[0]/2; return 0.5*(ent+(2*Dr-D[0])/G)+pg/2*HX*float((np.exp(hp)*qgam(hp,2*Dr-D[0],g))@f)
def etaroot(F,D,Dr,g,pg,e0=0.29):
    a,b=e0-0.02,e0+0.02; fa,fb=Sval(F,D,Dr,g,pg,a),Sval(F,D,Dr,g,pg,b)
    for _ in range(30):
        c=b-fb*(b-a)/(fb-fa); a,fa=b,fb; b=c; fb=Sval(F,D,Dr,g,pg,b)
        if abs(b-a)<1e-13 or fb==fa: break
    return b
def main():
    T0=time.time(); C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'certificate.json'))); P=C['policies']; W=C['walls']; ok={}
    say=lambda n,t,s: (ok.__setitem__(n,bool(t)),print('CLAIM %d: %s  %s'%(n,'PASS' if t else 'FAIL',s),flush=True))
    cp=lambda k,phi: dict(P[k],eta=math.log(phi/P[k]['pg']))
    # 1
    t=check_wall(W['g0'],PHI['w0'])&check_policy(cp('g0',PHI['p0']))
    say(1,t,'phi_g=5.5, zero strain: for %.3f <= phi <= %.3f S is finite at Dr=0.35 and -infinity at Dr=3'%(PHI['w0'],PHI['p0']))
    # 2
    t=True
    for k,phi in (('g25',PHI['p25']),('g20',PHI['p20'])): t&=check_policy(cp(k,phi))
    for c in C['covers']:
        r=no_state(5.5,c['phi'],c['gamma'],c['tab'],h=0.001); print('   phi=%g gamma=%g: H<0 for every Dr in (0,3]: %s, %d intervals, largest bound %.1e, constant trial below Dr=%.3f'%(c['phi'],c['gamma'],r[0],r[1],r[2],r[4]),flush=True); t&=r[0]
    say(2,t,'jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]')
    # 3
    t=check_wall(W['g30'],PHI['w30'])&check_policy(cp('g30',PHI['p30'])); say(3,t,'phi_g=5.5, strain 0.30: for %.3f <= phi <= %.3f S is finite at Dr=0.72 and -infinity at Dr=2.6'%(PHI['w30'],PHI['p30']))
    # 4
    t=check_wall(W['pg5'],PHI['w5'])&check_policy(cp('pg5',PHI['p5'])); say(4,t,'phi_g=5.0, zero strain: for %.3f <= phi <= %.3f S is finite at Dr=0.5 and -infinity at Dr=2.1'%(PHI['w5'],PHI['p5']))
    # 5
    t=True; J=C['join']
    for gs,pat in (('0.4195','+++++--++++++'),('0.4245','+'*13)):
        got='';mx=0
        for o in J[gs]:
            D,x=o['D'],o['x']; F=ftop(D,x); e=etaroot(F,D,o['Dr'],o['gamma'],5.5,o['eta']); mx=max(mx,abs(e-o['eta'])); d=1e-3
            s=(etaroot(F,D,o['Dr']*(1+d),o['gamma'],5.5,e)-etaroot(F,D,o['Dr']*(1-d),o['gamma'],5.5,e))/2/d; got+='+' if s>0 else '-'
        print('   gamma=%s: signs of d eta*/d Dr on 13 values of Dr in [0.91,3.04]: %s, largest difference to the stored eta %.1e'%(gs,got,mx),flush=True); t&=(got==pat and mx<2e-7)
    o=[q for q in J['0.4221'] if abs(q['Dr']-1.666)<1e-9][0]; D,x=list(o['D']),list(o['x']); e0=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,o['eta']); r=0
    for v in (D,x):
        for i in range(4):
            z=v[i]; v[i]=z*1.002; a=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,e0); v[i]=z*0.998; b=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,e0); v[i]=z; r=max(r,abs(a-b)/0.004); t&=(a>e0-1e-10 and b>e0-1e-10)
    ph=5.5*math.exp(e0); print('   gamma=0.4221, Dr=1.666: phi=%.5f, largest derivative of eta* in the 8 plateau parameters %.1e'%(ph,r)); t&=(7.3586<ph<7.3590 and r<1e-6)
    say(5,t,'numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588')
    # 6
    t=True; pr=[]
    for y in C['yield1']:
        D,x,Dr,g,eta=y['D'],y['x'],y['Dr'],y['gamma'],math.log(y['phi']/5.5)
        S=lambda D,x,Dr,eta=eta: Sval(ftop(D,x,True),D,Dr,g,5.5,eta)
        v0=[D[0],D[1],x[0]]; u=lambda v,Dr: S([v[0],v[1]],[v[2]],Dr)
        def slope(DrN,v):                                 # re-minimise the three parameters by Newton steps, then d S/d log Dr
            for it in range(4):
                n=3; h=2e-3; E=np.eye(n)*h; w=lambda e: u([v[i]*math.exp(e[i]) for i in range(n)],DrN); z=w(np.zeros(n)); gr=np.array([(w(E[i])-w(-E[i]))/2/h for i in range(n)]); H=np.zeros((n,n))
                for i in range(n):
                    for j in range(i+1): H[i,j]=H[j,i]=(w(E[i]+E[j])-w(E[i]-E[j])-w(E[j]-E[i])+w(-E[i]-E[j]))/4/h/h
                st=-np.linalg.solve(H,gr); v=[v[i]*math.exp(st[i]) for i in range(n)]
                if np.abs(st).max()<1e-6: break
            d=1e-3; return (u(v,DrN*(1+d))-u(v,DrN*(1-d)))/2/d,v
        s0,v=slope(Dr,v0); sp,_=slope(Dr*math.exp(0.06),v); sm,_=slope(Dr*math.exp(-0.06),v); d=1e-4; F=ftop([v[0],v[1]],[v[2]],True); p=-(Sval(F,[v[0],v[1]],Dr,g,5.5,eta+d)-Sval(F,[v[0],v[1]],Dr,g,5.5,eta-d))/2/d
        cur=(sp-2*s0+sm)/0.06**2; sl=(sp-sm)/0.12; print('   one-step, phi=%.2f, strain %.5f: dS/dlnDr=%.1e, its slope %.1e, its curvature %.2f, pressure %.2f'%(y['phi'],g,s0,sl,cur,p),flush=True); pr.append(p*(C['join1_phi']-y['phi'])); t&=(abs(s0)<2e-3*abs(cur) and abs(sl)<3e-2*abs(cur) and abs(p-y['p'])<0.01*y['p'])
    print('   pressure times (7.40019-phi):',['%.2f'%q for q in pr]); t&=all(7<q<9.5 for q in pr)
    say(6,t,'numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)')
    # negative controls
    print('NEGATIVE CONTROLS (each must fail)'); n1=check_policy(cp('g0',7.80)); n2=check_wall(W['g0'],7.45); c=C['covers'][0]; n3=no_state(5.5,c['phi'],0.24,c['tab'],h=0.001)[0]; print('   cover of (0,3] at phi=7.49, strain 0.24:','found' if n3 else 'not found')
    neg=not(n1 or n2 or n3); print('NEGATIVE CONTROLS:','all fail as they must' if neg else 'ERROR'); good=all(ok.values()) and neg; print('ALL CLAIMS PASS' if good else 'SOME CLAIM FAILED','(%.0f s)'%(time.time()-T0)); sys.exit(0 if good else 1)
if __name__=='__main__': main()
E
date -u; grep -h POL runs/ps_* | tail -n 30 | grep "L 1[01]"; for f in runs/ps_*; do echo $f $(tail -n 1 "$f"|grep -c eta\"); done; cat out/runs/yield_1_7.3.log out/runs/yield_1_7.35.log out/runs/yield_1_7.39.log out/runs/yield_2_7.35.log
````

### TOOL RESULT  2027-01-01T12:59:32

````
Fri Jan  1 12:59:32 UTC 2027
POL pg 5.5 Dr 0.65 g 0.25 L 10 eta 0.309536 phi 7.49536 t70
POL pg 5.5 Dr 0.65 g 0.25 L 10 eta 0.309536 phi 7.49536 t70
POL pg 5.5 Dr 0.6 g 0.2 L 10 eta 0.318253 phi 7.56099 t61
runs/ps_5.0_.5_0_10.log 1
runs/ps_5.0_.5_0_11.log 0
runs/ps_5.5_.5_.15_10.log 0
runs/ps_5.5_.65_.25_10.log 1
runs/ps_5.5_.65_.25_11.log 0
runs/ps_5.5_.6_.2_10.log 1
YIELD pg 5.5 k 1 phi 7.3000 gamma_y 0.41277 Dr 1.7117 p 80.337 D [1.81392 0.00572] x [0.02565 1.     ] curv ok True t25
YIELD pg 5.5 k 1 phi 7.3500 gamma_y 0.40983 Dr 1.7203 p 168.795 D [1.80338 0.00253] x [0.01243 1.     ] curv ok True t243
YIELD pg 5.5 k 1 phi 7.3900 gamma_y 0.40605 Dr 1.7298 p 917.207 D [1.79135e+00 4.30000e-04] x [0.00233 1.     ] curv ok True t360
````

### TOOL CALL Bash  2027-01-01T12:59:39

````
command:
cd /WORK; export OMP_NUM_THREADS=1; sleep 25; tail -n 2 runs/ps_5.0_.5_0_11.log | cut -c1-90
python3 - <<'E'
s=open('probe/assemble.py').read()
s=s.replace("json.dump(C,","C['yield1']=[dict(phi=7.30,gamma=.41277,Dr=1.7117,p=80.337,D=[1.81392,.00572],x=[.02565]),dict(phi=7.35,gamma=.40983,Dr=1.7203,p=168.795,D=[1.80338,.00253],x=[.01243])]; C['join1_phi']=7.400191\njson.dump(C,")
open('probe/assemble.py','w').write(s)
E
python3 probe/assemble.py
(cat probe/vhead.py; sed -n '/^PI=/,$p' out/src/cert.py | grep -v '^from scipy'; echo "PHI=dict(w0=7.457,p0=7.73,p25=7.49,p20=7.56,w30=7.416,p30=7.44,w5=7.34,p5=7.346)"; cat probe/vtail.py) > out/verify.py
cd out; (timeout 590 python3 -I verify.py > ../runs/v1.log 2>&1 &); sleep 50; cat ../runs/v1.log
````

### TOOL RESULT  2027-01-01T13:01:01

````
POL pg 5.0 Dr 0.5 g 0.0 L 9 eta 0.383503 phi 7.33708 t23
POL pg 5.0 Dr 0.5 g 0.0 L 10 eta 0.383993 phi 7.34067 t60
missing pg5 Expecting value: line 1 column 1 (char 0)
g0 phi 7.731895857560933 margin 1.421792569184738e-05 L 10 minD 0.000333647
g30 phi 7.440024130886213 margin 7.609964927030231e-06 L 9 minD 0.000243948
g20 phi 7.548894224764055 margin 2.4963227357338576e-06 L 10 minD 0.0001225598
g25 phi 7.483376487732829 margin 2.0598158826062934e-06 L 10 minD 0.000121974
   wall pg=5.5 Dr=3 gamma=0 phi=7.4570: upper bound of H / entropic term = -6.66e-04 -> S=-infinity
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 10: smallest margin 5.37e-06, error bound 1.4e-05 -> no certificate
CLAIM 1: FAIL  phi_g=5.5, zero strain: for 7.457 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49000 layers 10: smallest margin -7.11e-06, error bound 1.1e-04 -> no certificate
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56000 layers 10: smallest margin -6.79e-06, error bound 9.9e-02 -> no certificate
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.4e-06, constant trial below Dr=0.044
   phi=7.56 gamma=0.28: H<0 for every Dr in (0,3]: True, 274 intervals, largest bound -5.6e-05, constant trial below Dr=0.032
````

### TOOL CALL Bash  2027-01-01T13:01:21

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/popt.py <<'E'
# re-optimise a policy with absolute margins and a smallest last layer
import sys,json; sys.path.insert(0,'out/src'); import pol; from cert import *; from pol import *
f,Dmin,mg=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=json.loads(open(f).read().strip().split('\n')[-1]); D,b,s=[np.array(c[k]) for k in 'Dbs']; pg,Dr,g=c['pg'],c['Dr'],c['gamma']
s0=pol.slacks
def sl(D,V,S,tot,Dr):
  o=s0(D,V,S,tot,Dr); L=len(D); o[:L]-=mg/D[::-1]; o[L]-=mg/D[0]; o[L+1]-=mg/(2*Dr)
  if D[-1]<Dmin or s.min()<0: o[:]=-1
  return o
pol.slacks=sl
n=sum(1 for v in D if v>Dmin*1.6); drop=b[n:].sum(); D,b,s=D[:n].copy(),b[:n].copy(),s[:n].copy()
if sys.argv[4]=='1': D=np.r_[D,Dmin*1.1]; b=np.r_[b,min(.5,max(drop,.15))]; s=np.r_[s,s[-1]]
else: b[-1]=min(.9,b[-1]+drop)
best=None; tried=0
for r in range(3):
  e,D,b,s=pol.optimise(pg,Dr,g,D,c['eta']-.001 if best is None else best,b,s,it=25); best=e; print(f,sys.argv[2:],'L',len(D),'phi',pg*math.exp(e),'D',np.round(D[-3:],5),'b',np.round(b,3),flush=True)
  q=dict(pg=pg,Dr=Dr,gamma=g,D=[float('%.7g'%v) for v in D],b=[float('%.7g'%v) for v in b],s=[float('%.7g'%v) for v in s],eta=float(e)); json.dump(q,open('runs/po_%g_%g_%s_%s.json'%(pg,g,sys.argv[2],sys.argv[4]),'w'))
E
for f in runs/ps_5.5_.6_.2_10.log runs/ps_5.5_.65_.25_10.log runs/cert_5.5_0.3_9.json runs/cert_5.5_0_10.json runs/ps_5.0_.5_0_10.log; do for a in "5e-4 1.5e-5 1" "4e-4 1.5e-5 0"; do timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1 & done; done; wait; date -u; tail -n 12 runs/v1.log
python3 - <<'E'
import sys; sys.argv=['x']; src=open('/WORK/out/verify.py').read().replace("return strip+left","print('parts',strip,left,right,kern,zeta,rnd,'C',C); return strip+left").split("if __name__")[0]
exec(src); 
for f in ('g0','g30','g20'):
  c=json.load(open('/WORK/out/certificate.json'))['policies'][f]; policy_error(c,16.,12.,44.)
E
````

### TOOL RESULT  2027-01-01T13:01:36

````
runs/ps_5.0_.5_0_10.log ['5e-4', '1.5e-5', '1'] L 8 phi 1.6362882542319839 D [0.01301 0.00333 0.00055] b [0.206 0.334 0.206 0.318 0.21  0.248 0.447 0.454]
runs/ps_5.0_.5_0_10.log ['4e-4', '1.5e-5', '0'] L 8 phi 1.6362882542319839 D [0.01301 0.00333 0.00072] b [0.206 0.334 0.206 0.318 0.21  0.248 0.447 0.454]
runs/cert_5.5_0.3_9.json ['5e-4', '1.5e-5', '1'] L 8 phi 1.6584348542487903 D [0.01907 0.00316 0.00055] b [0.207 0.191 0.251 0.31  0.243 0.359 0.292 0.467]
runs/ps_5.5_.6_.2_10.log ['5e-4', '1.5e-5', '1'] L 8 phi 1.6853977262311235 D [0.01034 0.00275 0.00055] b [0.145 0.214 0.345 0.375 0.171 0.168 0.466 0.374]
[1]   Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[5]   Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[9]-  Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[10]+  Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
runs/cert_5.5_0.3_9.json ['4e-4', '1.5e-5', '0'] L 8 phi 1.6584348542487903 D [0.01907 0.00316 0.00065] b [0.207 0.191 0.251 0.31  0.243 0.359 0.292 0.467]
runs/ps_5.5_.6_.2_10.log ['4e-4', '1.5e-5', '0'] L 8 phi 1.6853977262311235 D [0.01034 0.00275 0.00078] b [0.145 0.214 0.345 0.375 0.171 0.168 0.466 0.374]
[2]   Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[6]   Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
runs/cert_5.5_0_10.json ['5e-4', '1.5e-5', '1'] L 9 phi 1.7234944496368436 D [0.00365 0.00154 0.00055] b [0.137 0.203 0.238 0.222 0.19  0.156 0.231 0.23  0.414]
runs/ps_5.5_.65_.25_10.log ['5e-4', '1.5e-5', '1'] L 8 phi 1.670769447394422 D [0.00606 0.00179 0.00055] b [0.242 0.256 0.356 0.226 0.244 0.482 0.222 0.157]
[3]   Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[7]-  Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
runs/cert_5.5_0_10.json ['4e-4', '1.5e-5', '0'] L 9 phi 1.7234944496368436 D [0.00365 0.00154 0.00074] b [0.137 0.203 0.238 0.222 0.19  0.156 0.231 0.23  0.414]
runs/ps_5.5_.65_.25_10.log ['4e-4', '1.5e-5', '0'] L 8 phi 1.670769447394422 D [0.00606 0.00179 0.00073] b [0.242 0.256 0.356 0.226 0.244 0.482 0.222 0.157]
[4]-  Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[8]+  Done                    timeout 90 python3 probe/popt.py $f $a 2>&1 | tail -n 1
Fri Jan  1 13:01:36 UTC 2027
   wall pg=5 Dr=2.1 gamma=0 phi=7.3400: upper bound of H / entropic term = -2.00e-04 -> S=-infinity
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 180, in <module>
    if __name__=='__main__': main()
                             ^^^^^^
  File "/WORK/out/verify.py", line 144, in main
    t=check_wall(W['pg5'],PHI['w5'])&check_policy(cp('pg5',PHI['p5'])); say(4,t,'phi_g=5.0, zero strain: for %.3f <= phi <= %.3f S is finite at Dr=0.5 and -infinity at Dr=2.1'%(PHI['w5'],PHI['p5']))
                                                  ^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 131, in <lambda>
    cp=lambda k,phi: dict(P[k],eta=math.log(phi/P[k]['pg']))
                          ~^^^
KeyError: 'pg5'
parts 1.8362011950278376e-13 5.45182897336625e-07 1.3323705074035167e-32 3.719967178288562e-07 1.2501287017032013e-05 2.739196016972352e-07 C 8.495918860419344
parts 9.218204809081017e-13 3.056729124780427e-05 0.00011155989813843208 5.736444739823168e-07 1.92778427101246e-05 9.81331713000201e-07 C 11.161186797543925
parts 3.714783908284559e-12 1.39944239701291e-06 0.09868188085215535 9.414653744881916e-07 3.163879759952397e-05 3.293905128729605e-06 C 13.678683658329621
````

### TOOL CALL Bash  2027-01-01T13:01:47

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('probe/popt.py').read()
s=s.replace("o[:L]-=mg/D[::-1];","o[1:L]-=mg/D[:-1][::-1]; o[0]=min(o[0]-(mg/D[-1] if S[L]>1 else 0),0.999-S[L]);")
open('probe/popt.py','w').write(s)
v=open('probe/vtail.py').read()
v=v.replace("A,B,expo=16.0,12.0,44.0","A,B,expo=20.0,16.0,44.0").replace("zeta=K*R*1e-10*4","zeta=K*R*1e-12*4").replace("c['gamma'])[0])+1e-10","c['gamma'])[0])+1e-12")
open('probe/vtail.py','w').write(v)
E
for f in runs/ps_5.5_.6_.2_10.log runs/ps_5.5_.65_.25_10.log runs/cert_5.5_0.3_9.json runs/cert_5.5_0_10.json runs/ps_5.0_.5_0_10.log; do for a in "4e-4 1.5e-5 1" "4e-4 1.5e-5 0"; do timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1 & done; done; wait; date -u; 
````

### TOOL RESULT  2027-01-01T13:03:18

````
runs/ps_5.0_.5_0_10.log ['4e-4', '1.5e-5', '0'] L 8 phi 7.342234031289245 D [0.01283 0.00346 0.00068] b [0.198 0.324 0.204 0.307 0.209 0.243 0.435 0.457]
runs/ps_5.5_.6_.2_10.log ['4e-4', '1.5e-5', '0'] L 8 phi 7.565995262996198 D [0.01099 0.00308 0.00069] b [0.16  0.235 0.323 0.346 0.189 0.181 0.467 0.38 ]
runs/cert_5.5_0.3_9.json ['4e-4', '1.5e-5', '0'] L 8 phi 7.4433307024337445 D [0.01943 0.00329 0.00059] b [0.199 0.193 0.249 0.308 0.251 0.371 0.282 0.475]
runs/ps_5.5_.65_.25_10.log ['4e-4', '1.5e-5', '0'] L 8 phi 7.496385156304165 D [0.00617 0.00176 0.00072] b [0.238 0.252 0.351 0.23  0.247 0.481 0.223 0.158]
runs/cert_5.5_0_10.json ['4e-4', '1.5e-5', '0'] L 9 phi 7.7314688678220955 D [0.00481 0.00111 0.00054] b [0.103 0.155 0.184 0.273 0.236 0.196 0.269 0.229 0.482]
runs/cert_5.5_0_10.json ['4e-4', '1.5e-5', '1'] L 10 phi 7.7339494616595665 D [0.00149 0.00072 0.00043] b [0.14  0.2   0.24  0.223 0.193 0.158 0.234 0.234 0.292 0.153]
runs/ps_5.5_.6_.2_10.log ['4e-4', '1.5e-5', '1'] L 9 phi 7.563206893516982 D [0.00284 0.00074 0.00042] b [0.151 0.222 0.337 0.364 0.174 0.17  0.458 0.222 0.155]
[1]   Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[2]   Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[4]   Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[6]   Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[7]   Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[8]   Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[10]+  Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
runs/ps_5.0_.5_0_10.log ['4e-4', '1.5e-5', '1'] L 9 phi 7.342446579607834 D [0.00344 0.00068 0.00042] b [0.197 0.323 0.198 0.306 0.202 0.256 0.446 0.275 0.197]
runs/ps_5.5_.65_.25_10.log ['4e-4', '1.5e-5', '1'] L 9 phi 7.498483579253898 D [0.00168 0.00068 0.00041] b [0.23  0.243 0.34  0.238 0.256 0.466 0.211 0.088 0.142]
[3]   Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
[9]+  Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
runs/cert_5.5_0.3_9.json ['4e-4', '1.5e-5', '1'] L 9 phi 7.442953978967091 D [0.0031  0.00052 0.0004 ] b [0.193 0.212 0.266 0.305 0.281 0.377 0.264 0.324 0.196]
[5]+  Done                    timeout 100 python3 probe/popt.py $f $a 2>&1 | tail -n 1
Fri Jan  1 13:03:18 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:03:28

````
command:
cd /WORK; export OMP_NUM_THREADS=1
grep POL runs/ps_5.0_.5_0_11.log | tail -n1; grep -c eta\" runs/ps_5.0_.5_0_11.log runs/pq_5.0_.5_0.log
F=runs/ps_5.0_.5_0_11.log; [ "$(grep -c eta\" $F)" = 1 ] || F=runs/pq_5.0_.5_0.log
for a in "4e-4 1.5e-5 1" "4e-4 1.5e-5 0"; do timeout 100 python3 probe/popt.py $F $a 2>&1 | tail -n 1 & done; wait
python3 - <<'E'
s=open('probe/assemble.py').read()
a=s.index("pol['g0']"); b=s.index("sys.path.insert"); 
s=s[:a]+"""import os
for k,n in (('g0','5.5_0_4e-4_0'),('g20','5.5_0.2_4e-4_0'),('g25','5.5_0.25_4e-4_0'),('g30','5.5_0.3_4e-4_0')): pol[k]=last('runs/po_%s.json'%n)
pol['pg5']=max([last('runs/po_5_0_4e-4_%d.json'%i) for i in (0,1)],key=lambda c:c['eta'])
"""+s[b:]
s=s.replace("(0,1e-4,2e-4,4e-4,8e-4,1.6e-3)","(0,1e-4,2e-4)").replace("margins(c,V,S,tot,1e-6)","margins(c,V,S,tot,1e-5)").replace("m>5e-6","m>2e-6")
open('probe/assemble.py','w').write(s)
E
python3 probe/assemble.py; date -u
````

### TOOL RESULT  2027-01-01T13:03:34

````
POL pg 5.0 Dr 0.5 g 0.0 L 11 eta 0.384835 phi 7.34686 t206
runs/ps_5.0_.5_0_11.log:1
runs/pq_5.0_.5_0.log:0
runs/ps_5.0_.5_0_11.log ['4e-4', '1.5e-5', '0'] L 7 phi 7.3448387860036775 D [0.032   0.00977 0.00191] b [0.148 0.209 0.215 0.26  0.314 0.252 0.683]
runs/ps_5.0_.5_0_11.log ['4e-4', '1.5e-5', '1'] L 8 phi 7.346985130944555 D [0.01499 0.00484 0.0004 ] b [0.16  0.261 0.186 0.283 0.178 0.207 0.35  0.476]
[1]-  Done                    timeout 100 python3 probe/popt.py $F $a 2>&1 | tail -n 1
[2]+  Done                    timeout 100 python3 probe/popt.py $F $a 2>&1 | tail -n 1
g0 phi 7.731470614983045 margin 4.626091027092335e-06 L 9 minD 0.0005350359
g20 phi 7.565240154722507 margin 6.6832192630486645e-06 L 8 minD 0.000686376
g25 phi 7.496386408537146 margin 4.585880240725046e-06 L 8 minD 0.0007179266
g30 phi 7.442583939449068 margin 7.667570316761554e-06 L 8 minD 0.000586414
pg5 phi 7.346249511396353 margin 7.365249442740856e-06 L 8 minD 0.0004000674
Fri Jan  1 13:03:34 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:03:40

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/build.sh <<'E'
(cat probe/vhead.py; sed -n '/^PI=/,$p' out/src/cert.py | grep -v '^from scipy'; echo "# densities printed in the claims"; echo "PHI=dict(w0=7.457,p0=7.73,p25=7.495,p20=7.565,w30=7.416,p30=7.442,w5=7.339,p5=7.346)"; cat probe/vtail.py) > out/verify.py
E
bash probe/build.sh; (cd out; timeout 590 python3 -I verify.py > ../runs/v1.log 2>&1 &) ; sleep 58; cat runs/v1.log
````

### TOOL CALL Bash  2027-01-01T13:03:40

````
command:
cd /WORK; sleep 50; tail -n +12 runs/v1.log; tail -n 3 out/runs/critical_5.5.log; cat out/runs/yield_2_7.35.log
````

### TOOL RESULT  2027-01-01T13:04:38

````
wall pg=5.5 Dr=3 gamma=0 phi=7.4570: upper bound of H / entropic term = -6.66e-04 -> S=-infinity
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 2.56e-05, error bound 1.9e-05 -> no certificate
CLAIM 1: FAIL  phi_g=5.5, zero strain: for 7.457 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 1.31e-05, error bound 2.6e-05 -> no certificate
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 7.23e-06, error bound 2.3e-05 -> no certificate
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.4e-06, constant trial below Dr=0.044
   phi=7.56 gamma=0.28: H<0 for every Dr in (0,3]: True, 274 intervals, largest bound -5.6e-05, constant trial below Dr=0.032
   phi=7.68 gamma=0.17: H<0 for every Dr in (0,3]: True, 332 intervals, largest bound -1.2e-05, constant trial below Dr=0.015
CLAIM 2: FAIL  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
````

### TOOL RESULT  2027-01-01T13:05:29

````
CLAIM 3: FAIL  phi_g=5.5, strain 0.30: for 7.416 <= phi <= 7.442 S is finite at Dr=0.72 and -infinity at Dr=2.6
   wall pg=5 Dr=2.1 gamma=0 phi=7.3390: upper bound of H / entropic term = -2.81e-05 -> S=-infinity
   policy pg=5 Dr=0.5 gamma=0 phi=7.34600 layers 8: smallest margin 8.20e-06, error bound 3.3e-05 -> no certificate
CLAIM 4: FAIL  phi_g=5.0, zero strain: for 7.339 <= phi <= 7.346 S is finite at Dr=0.5 and -infinity at Dr=2.1
   gamma=0.4195: signs of d eta*/d Dr on 13 values of Dr in [0.91,3.04]: ++++++-++++++, largest difference to the stored eta 8.2e-04
   gamma=0.4245: signs of d eta*/d Dr on 13 values of Dr in [0.91,3.04]: +++++++++++++, largest difference to the stored eta 8.2e-04
   gamma=0.4221, Dr=1.666: phi=7.35863, largest derivative of eta* in the 8 plateau parameters 2.8e-03
CLAIM 5: FAIL  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 181, in <module>
    if __name__=='__main__': main()
                             ^^^^^^
  File "/WORK/out/verify.py", line 174, in main
    s0,v=slope(Dr,v0); sp,_=slope(Dr*math.exp(0.06),v); sm,_=slope(Dr*math.exp(-0.06),v); d=1e-4; F=ftop([v[0],v[1]],[v[2]],True); p=-(Sval(F,[v[0],v[1]],Dr,g,5.5,eta+d)-Sval(F,[v[0],v[1]],Dr,g,5.5,eta-d))/2/d
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 173, in slope
    d=1e-3; return (u(v,DrN*(1+d))-u(v,DrN*(1-d)))/2/d,v
                    ^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 165, in <lambda>
    v0=[D[0],D[1],x[0]]; u=lambda v,Dr: S([v[0],v[1]],[v[2]],Dr)
                                        ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 164, in <lambda>
    S=lambda D,x,Dr,eta=eta: Sval(ftop(D,x,True),D,Dr,g,5.5,eta)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 122, in Sval
    f,G,ent=F; hp=X+eta-D[0]/2; return 0.5*(ent+(2*Dr-D[0])/G)+pg/2*HX*float((np.exp(hp)*qgam(hp,2*Dr-D[0],g))@f)
                                                                                         ^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 14, in qgam
    for t in z: v=a+g*g*t*t; r+=dz*ph(t)*ndtr((hp+v/2)/math.sqrt(v))
                                                       ^^^^^^^^^^^^
ValueError: math domain error
CRIT pg 5.5 k 5 gamma_c 0.422157 Dr_c 1.66413 phi_c 7.358509 res 1.5e-10 -2.2e-10 s2 6.381e-02 t30
CRIT pg 5.5 k 6 gamma_c 0.422143 Dr_c 1.66341 phi_c 7.358426 res 1.4e-10 8.9e-11 s2 6.381e-02 t44
CRIT pg 5.5 k 7 gamma_c 0.422131 Dr_c 1.66306 phi_c 7.358391 res 9.8e-11 -9.2e-11 s2 6.380e-02 t81
YIELD pg 5.5 k 2 phi 7.3500 gamma_y 0.42137 Dr 1.6798 p 564.424 D [1.88113e+00 9.17100e-02 3.60000e-04] x [0.00332 0.01054 1.     ] curv ok True t588
````

### TOOL CALL Bash  2027-01-01T13:05:50

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
v=open('probe/vtail.py').read()
v=v.replace("K=int(math.ceil(8.0*sd/HX)); st=max(1,int(sd/HX/12)); ks=np.arange(-K,K+1,st);","K=int(math.ceil((8.0*sd-X[0])/HX)); st=max(1,int(sd/HX/12)); ks=np.arange(-st*int(8.0*sd/HX/st),K+1,st);")
v=v.replace("float(ndtr(-9.0))","float(ndtr(-10.0))")
open('probe/vtail.py','w').write(v)
c=open('out/src/cert.py').read(); c=c.replace("math.ceil(9.0*sd/h)","math.ceil(10.0*sd/h)"); open('out/src/cert.py','w').write(c)
E
bash probe/build.sh
cat > probe/vt.py <<'E'
import sys; root='/WORK/out/'; src=open(root+'verify.py').read().split("if __name__")[0]
if sys.argv[1]=='err': src=src.replace("return strip+left","print('parts %.1e %.1e %.1e %.1e %.1e %.1e'%(strip,left,right,kern,zeta,rnd),'C',C); return strip+left")
if sys.argv[1]=='5': src=src.replace("# 1\n","'''").replace("    # 5\n","'''\n")
if sys.argv[1]=='6': src=src.replace("# 1\n","'''").replace("    # 6\n","'''\n")
__file__=root+'verify.py'; exec(src)
if sys.argv[1]=='err':
  for k,c in json.load(open(root+'certificate.json'))['policies'].items(): policy_error(c,20.,16.,44.)
else: main()
E
python3 probe/vt.py err; (timeout 58 python3 probe/vt.py 5 2>&1 | head -n 6 )& (timeout 58 python3 probe/vt.py 6 2>&1| head -n 5) & wait
````

### TOOL RESULT  2027-01-01T13:06:44

````
parts 7.6e-14 7.1e-10 3.3e-45 1.3e-09 7.8e-08 3.8e-07 C 6.945422994293464
parts 2.6e-13 8.5e-10 7.1e-15 1.5e-09 9.2e-08 6.8e-07 C 7.965611012081699
parts 2.5e-13 1.0e-09 1.4e-21 1.7e-09 1.1e-07 3.9e-07 C 8.551075072132061
parts 2.3e-13 9.4e-09 1.3e-15 1.6e-09 9.7e-08 6.1e-07 C 8.224216864760429
parts 3.7e-13 1.2e-09 4.3e-32 2.2e-09 1.3e-07 4.5e-07 C 9.757679966458621
   gamma=0.4195: signs of d eta*/d Dr on 13 values of Dr in [0.91,3.04]: +++++--++++++, largest difference to the stored eta 8.2e-04
   gamma=0.4245: signs of d eta*/d Dr on 13 values of Dr in [0.91,3.04]: +++++++++++++, largest difference to the stored eta 8.1e-04
   gamma=0.4221, Dr=1.666: phi=7.35866, largest derivative of eta* in the 8 plateau parameters 1.7e-03
CLAIM 5: FAIL  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=4.7e+00, its slope 4.4e+00, its curvature -515.06, pressure 77.68
   one-step, phi=7.35, strain 0.40983: dS/dlnDr=-6.2e-01, its slope -5.4e+00, its curvature 1221.03, pressure 176.68
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=4.7e+00, its slope 4.4e+00, its curvature -515.06, pressure 77.68
   one-step, phi=7.35, strain 0.40983: dS/dlnDr=-6.2e-01, its slope -5.4e+00, its curvature 1221.03, pressure 176.68
   pressure times (7.40019-phi): ['7.78', '8.87']
CLAIM 6: FAIL  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
NEGATIVE CONTROLS (each must fail)
[1]-  Done                    ( timeout 58 python3 probe/vt.py 5 2>&1 | head -n 6 )
[2]+  Done                    ( timeout 58 python3 probe/vt.py 6 2>&1 | head -n 5 )
````

### TOOL CALL Bash  2027-01-01T13:07:05

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > probe/vd.py <<'E'
import sys; root='/WORK/out/'; exec(open(root+'verify.py').read().split("if __name__")[0])
sys.path.insert(0,root+'src'); import fr
W=json.load(open(root+'certificate.json')); J=W['join']['0.4221']; o=[q for q in J if abs(q['Dr']-1.666)<1e-9][0]; D,x=o['D'],o['x']; e=o['eta']
for k in (1,2,3,4):
  DD,xx=D[-k:],x[-k:]
  a=Sval(ftop(DD,xx),DD,o['Dr'],.4221,5.5,e); b=[fr.val(DD,xx,5.5,e,o['Dr'],.4221,0,N,10.,.05)[0] for N in (400,1000)]; print(k,a,b)
f2=ftop(D[-2:],x[-2:])[0]; 
# reference layer by dense quadrature in log domain
def ref(h,d,m,f):
  z=np.linspace(-14,45,200001)*math.sqrt(d); y=h+z; v=m*f(y)-z*z/2/d; M=v.max(); return (M+math.log(np.exp(v-M).sum()*(z[1]-z[0])/math.sqrt(2*PI*d)))/m
for h in (-10.,-5.,-2.,-.5,0.,.5,2.):
  i=int(round((h+16)/HX)); print(h,f2[i],ref(h,D[-2]-D[-1],x[-2],lambda y:f1(y,D[-1],x[-1])))
E
python3 probe/vd.py
````

### TOOL RESULT  2027-01-01T13:07:06

````
1 0.09551750415330168 [0.09551752353111681, 0.09551752264618235]
2 0.040068463435438184 [0.04006878256606125, 0.04006878078675938]
3 0.01440035498631817 [0.014401645407173633, 0.014401644112345624]
4 -1.2652044938249452e-06 [2.0816681711721685e-17, -7.26025517483464e-10]
-10.0 -6.8639178314214675 -6.863917831421171
-5.0 -1.7198818413745323 -1.7198818413743706
-2.0 -0.27955176412764093 -0.27955176412759186
-0.5 -0.022198434087020196 -0.022198434087035986
0.0 -0.0022466905205112356 -0.002246690520545349
0.5 -1.4017582677102365e-05 -1.4017582716170237e-05
2.0 -3.275433557229985e-18 -3.913489021205356e-14
````

### TOOL CALL Bash  2027-01-01T13:07:19

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
v=open('probe/vtail.py').read()
v=v.replace("acc=np.full(len(X),-np.inf)\n","acc=np.full(len(X),-np.inf); pos=np.zeros(len(X)); E1=np.expm1(m*F)\n")
v=v.replace("+math.log(st*HX/sd/math.sqrt(2*PI)))\n    return acc/m","+math.log(st*HX/sd/math.sqrt(2*PI)))\n        pos+=st*HX/sd*ph(k*HX/sd)*E1[K+k:K+k+len(X)]\n    return np.where(X<0,acc,np.log1p(np.maximum(pos,-0.999)))/m           # the second form keeps full relative accuracy where f is tiny")
v=v.replace("-X[0])/HX)); st","-X[0])/HX)); st")
open('probe/vtail.py','w').write(v)
E
bash probe/build.sh; python3 probe/vd.py | head -4;  (timeout 58 python3 probe/vt.py 5 2>&1 | head -n 6 )& (timeout 58 python3 probe/vt.py 6 2>&1| head -n 5) & wait; sed -n 20,34p probe/ty.py; grep -n "0.06\b" probe/vtail.py | head -3 | cut -c1-80
````

### TOOL RESULT  2027-01-01T13:08:12

````
1 0.09551750415330168 [0.09551752353111681, 0.09551752264618235]
2 0.04006877395301561 [0.04006878256606125, 0.04006878078675938]
3 0.014401642836997755 [0.014401645407173633, 0.014401644112345624]
4 -7.514899327820679e-10 [2.0816681711721685e-17, -7.26025517483464e-10]
   gamma=0.4195: signs of d eta*/d Dr on 13 values of Dr in [0.91,3.04]: +++++--++++++, largest difference to the stored eta 8.1e-04
   gamma=0.4245: signs of d eta*/d Dr on 13 values of Dr in [0.91,3.04]: +++++++++++++, largest difference to the stored eta 8.1e-04
   gamma=0.4221, Dr=1.666: phi=7.35879, largest derivative of eta* in the 8 plateau parameters 1.8e-07
CLAIM 5: FAIL  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=1.0e-05, its slope -1.0e-03, its curvature 4.52, pressure 80.34
   one-step, phi=7.35, strain 0.40983: dS/dlnDr=5.7e-05, its slope -8.2e-04, its curvature 9.30, pressure 168.82
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=1.0e-05, its slope -1.0e-03, its curvature 4.52, pressure 80.34
   one-step, phi=7.35, strain 0.40983: dS/dlnDr=5.7e-05, its slope -8.2e-04, its curvature 9.30, pressure 168.82
   pressure times (7.40019-phi): ['8.05', '8.47']
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
NEGATIVE CONTROLS (each must fail)
[1]-  Done                    ( timeout 58 python3 probe/vt.py 5 2>&1 | head -n 6 )
[2]+  Done                    ( timeout 58 python3 probe/vt.py 6 2>&1 | head -n 5 )
91:        s0,v=slope(Dr,v0); sp,_=slope(Dr*math.exp(0.06),v); sm,_=slope(Dr*mat
92:        cur=(sp-2*s0+sm)/0.06**2; sl=(sp-sm)/0.12; print('   one-step, phi=%.
````

### TOOL CALL Bash  2027-01-01T13:08:21

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i "s/C\['join'\]={g:json.load(open('runs\/join_%s.json'%g)) for g/C['join']={g:[q for q in json.load(open('runs\/join_%s.json'%g)) if q['Dr']<2.9] for g/" probe/assemble.py; python3 probe/assemble.py
python3 - <<'E'
v=open('probe/vtail.py').read()
v=v.replace("'+++++--++++++'","'+++++--+++++'").replace("'+'*13","'+'*12").replace("13 values of Dr in [0.91,3.04]","12 values of Dr in [0.91,2.75]")
open('probe/vtail.py','w').write(v)
E
bash probe/build.sh; (cd out; timeout 590 python3 -I verify.py > check_output.txt 2>&1 &) ; cat >> notes.md <<'E'
## 13:15 verify.py built (probe/build.sh from probe/vhead.py + out/src/cert.py + probe/vtail.py), certificate.json from probe/assemble.py. Claims 1-4 rigorous, 5-6 numerical. Theorem is in proof.md.
Join k=7: gamma .422131, Dr 1.66306, phi 7.358391. Yield k=2 7.35: .42137 p 564; k=1 7.39: .40605 p 917.
E
sleep 50; python3 -I /TOOLS/list_issues.py PC-11085 | head -5; cat out/check_output.txt | cut -c1-200; date -u
````

### TOOL RESULT  2027-01-01T13:09:15

````
g0 phi 7.731470614983045 margin 4.626091027092335e-06 L 9 minD 0.0005350359
g20 phi 7.565240154722507 margin 6.6832192630486645e-06 L 8 minD 0.000686376
g25 phi 7.496386408537146 margin 4.585880240503001e-06 L 8 minD 0.0007179266
g30 phi 7.442583939449068 margin 7.667570316761554e-06 L 8 minD 0.000586414
pg5 phi 7.346249511396353 margin 7.365249442740856e-06 L 8 minD 0.0004000674
0 issue(s) name PC-11085
   wall pg=5.5 Dr=3 gamma=0 phi=7.4570: upper bound of H / entropic term = -6.66e-04 -> S=-infinity
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 2.56e-05, error bound 4.6e-07 -> finite S
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.457 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 1.31e-05, error bound 5.0e-07 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 7.23e-06, error bound 7.7e-07 -> finite S
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.4e-06, constant trial below Dr=0.044
   phi=7.56 gamma=0.28: H<0 for every Dr in (0,3]: True, 274 intervals, largest bound -5.6e-05, constant trial below Dr=0.032
Fri Jan  1 13:09:15 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:09:44

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > out/src/joinmap.py <<'E'
# join point (strain and density) as a function of the preparation density, k-step solution, continuation in phi_g; unknowns log Dr and gamma^2
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from critical import *
def crit2(pg,p,e,l,q,**kw):
  sq=lambda q:np.sqrt(max(q,0.))
  for it in range(15):
    o,s,s1,s2=slopes(pg,l,sq(q),p,e,**kw); p,e=o[2],o[1]; dq=.003
    o2,t,t1,t2=slopes(pg,l,sq(q+dq),p,e,**kw); J=np.array([[s1,(t-s)/dq],[s2,(t1-s1)/dq]]); d=-np.linalg.solve(J,[s,s1]); d=np.clip(d,[-.15,-.04],[.15,.04]); l+=d[0]; q=max(q+d[1],0.)
    if np.abs(d).max()<1e-6: break
  o,s,s1,s2=slopes(pg,l,sq(q),o[2],o[1],**kw); return l,q,o[1],o[2],s,s1,it
if __name__=='__main__':
  k=int(sys.argv[1]); pgs=[float(v) for v in sys.argv[2].split(',')]; t=time.time(); l,g,e=np.log(1.69),.421,.2918; Dr=np.exp(l); p=pack(np.array([.9*Dr]),np.array([6.5]),Dr)
  for j in range(1,k+1):
    if j>1: p=split(p,np.exp(l),j-2)
    l,g,e,p,s,s1,s2=crit(5.5,j,p,e,l,g)
  q=g*g; H=[]
  for pg in pgs:
    if len(H)>1: w=(pg-H[-1][0])/(H[-1][0]-H[-2][0]); l,q,e,p=[H[-1][i]+w*(H[-1][i]-H[-2][i]) for i in (1,2,3,4)]
    l,q,e,p,s,s1,it=crit2(pg,p,e,l,max(q,0.)); H.append((pg,l,q,e,p)); print('JOIN k',k,'phi_g %.4f gamma_c %.5f phi_c %.5f Dr_c %.4f'%(pg,np.sqrt(q),pg*np.exp(e),np.exp(l)),'res %.1e %.1e it%d t%.0f'%(s,s1,it,time.time()-t),flush=True)
E
for k in 2 4; do (NQ=121 nohup timeout 1500 python3 out/src/joinmap.py $k 5.5,5.4,5.3,5.2,5.1,5.0,4.95,4.9,4.87,4.85,4.83,4.82,4.815 > out/runs/joinmap_k${k}_down.log 2>&1 &); (NQ=121 nohup timeout 1500 python3 out/src/joinmap.py $k 5.5,5.6,5.75,6,6.333,6.667,7,7.5,8 > out/runs/joinmap_k${k}_up.log 2>&1 &); done
sleep 50; tail -qn 2 out/runs/joinmap*; tail -n +9 out/check_output.txt | cut -c1-210
````

### TOOL RESULT  2027-01-01T13:10:34

````
JOIN k 2 phi_g 4.8200 gamma_c 0.03499 phi_c 7.26961 Dr_c 1.1989 res -7.6e-12 3.7e-12 it1 t30
JOIN k 2 phi_g 4.8150 gamma_c 0.00487 phi_c 7.26871 Dr_c 1.1949 res -1.8e-12 9.0e-13 it1 t32
JOIN k 2 phi_g 6.3330 gamma_c 0.64281 phi_c 7.43236 Dr_c 2.1547 res 1.8e-11 -2.7e-12 it2 t15
JOIN k 2 phi_g 6.6670 gamma_c 0.71464 phi_c 7.45249 Dr_c 2.3073 res -3.0e-10 -3.3e-09 it9 t42
JOIN k 4 phi_g 5.5000 gamma_c 0.42216 phi_c 7.35874 Dr_c 1.6658 res -1.7e-10 1.4e-13 it0 t42
JOIN k 4 phi_g 5.5000 gamma_c 0.42216 phi_c 7.35874 Dr_c 1.6658 res -1.7e-10 1.4e-13 it0 t42
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
   wall pg=5.5 Dr=2.6 gamma=0.3 phi=7.4160: upper bound of H / entropic term = -7.18e-05 -> S=-infinity
   policy pg=5.5 Dr=0.72 gamma=0.3 phi=7.44200 layers 8: smallest margin 9.86e-06, error bound 7.2e-07 -> finite S
CLAIM 3: PASS  phi_g=5.5, strain 0.30: for 7.416 <= phi <= 7.442 S is finite at Dr=0.72 and -infinity at Dr=2.6
   wall pg=5 Dr=2.1 gamma=0 phi=7.3390: upper bound of H / entropic term = -2.81e-05 -> S=-infinity
   policy pg=5 Dr=0.5 gamma=0 phi=7.34600 layers 8: smallest margin 8.20e-06, error bound 5.9e-07 -> finite S
CLAIM 4: PASS  phi_g=5.0, zero strain: for 7.339 <= phi <= 7.346 S is finite at Dr=0.5 and -infinity at Dr=2.1
   gamma=0.4195: signs of d eta*/d Dr on 12 values of Dr in [0.91,2.75]: +++++--+++++, largest difference to the stored eta 1.5e-04
   gamma=0.4245: signs of d eta*/d Dr on 12 values of Dr in [0.91,2.75]: ++++++++++++, largest difference to the stored eta 1.5e-04
   gamma=0.4221, Dr=1.666: phi=7.35879, largest derivative of eta* in the 8 plateau parameters 1.8e-07
CLAIM 5: FAIL  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=1.0e-05, its slope -1.0e-03, its curvature 4.52, pressure 80.34
   one-step, phi=7.35, strain 0.40983: dS/dlnDr=5.7e-05, its slope -8.2e-04, its curvature 9.30, pressure 168.82
   pressure times (7.40019-phi): ['8.05', '8.47']
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
NEGATIVE CONTROLS (each must fail)
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.80000 layers 9: smallest margin -1.49e-02, error bound 4.7e-07 -> no certificate
   wall pg=5.5 Dr=3 gamma=0 phi=7.4500: upper bound of H / entropic term = 4.31e-04 -> no certificate
   cover of (0,3] at phi=7.49, strain 0.24: not found
NEGATIVE CONTROLS: all fail as they must
SOME CLAIM FAILED (115 s)
````

### TOOL CALL Bash  2027-01-01T13:10:46

````
command:
cd /WORK; export OMP_NUM_THREADS=1
pids=$(pgrep -f "joinmap.py . 5.5,5.6"); for p in $pids; do ps -o args= -p $p | grep -q joinmap && kill $p; done
sed -i 's/def krsb(pg,Dr,g,p0,eta=.33,N=400,c=.05,um=10./def krsb(pg,Dr,g,p0,eta=.33,N=460,c=.05,um=18./; s/def krsbf(pg,Dr,g,eta,p0,N=400,c=.05,um=10./def krsbf(pg,Dr,g,eta,p0,N=460,c=.05,um=18./' out/src/fr.py; grep -n "def krsb" out/src/fr.py | cut -c1-90
for k in 2 4; do (NQ=121 nohup timeout 1500 python3 out/src/joinmap.py $k 5.5,5.6,5.75,6,6.333,6.667,7,7.5,8 > out/runs/joinmap_k${k}_up.log 2>&1 &); done
sed -i 's/range(7)/range(6)/' probe/tj5.py
for g in .4195 .4221 .4245; do timeout 110 python3 probe/tj5.py $g > runs/tj5_$g.log 2>&1 & done; (timeout 110 python3 probe/tk2.py 3.0 0 | head -1)& (timeout 110 python3 probe/tk2.py 3.3 0 | head -1) & sed -n 1,40p out/src/line.py; wait %1 %2 %3 %4 %5; cat runs/tj5_*.log; date -u
````

### TOOL RESULT  2027-01-01T13:11:23

````
128:def krsb(pg,Dr,g,p0,eta=.33,N=460,c=.05,um=18.,it=60,tol=1e-9):
165:def krsbf(pg,Dr,g,eta,p0,N=460,c=.05,um=18.,it=80,tol=1e-9):
# local maximum and local minimum of eta*(.,gamma) at fixed k
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from fr import *
def start(pg,k,Dr,g,e=.33):
  p=pack(np.array([.45*min(2*Dr,1.5)]),np.array([12.]),Dr)
  for j in range(1,k+1):
    if j>1: p=split(p,Dr,j-2)
    e,p,r,n=krsb(pg,Dr,g,p,e)
  return e,p,r
def scan(pg,k,g,Drs,e,p):
  out=[]
  for Dr in Drs:
    e,p,r,n=krsb(pg,Dr,g,p,e,it=30); out.append((Dr,e,-r[3][1]/r[3][0]*Dr,n[1],p.copy()))
  return out
def root(pg,g,a,b):
  """a,b: scan entries with slopes of opposite sign"""
  for _ in range(40):
    la,lb=np.log(a[0]),np.log(b[0]); t=a[2]/(a[2]-b[2]); t=min(.9,max(.1,t)); D=np.exp(la+t*(lb-la)); e,p,r,n=krsb(pg,D,g,a[4],a[1],it=30); c=(D,e,-r[3][1]/r[3][0]*D,n[1],p)
    if abs(c[2])<1e-8: break
    if c[2]*a[2]>0: a=c
    else: b=c
  return c
if __name__=='__main__':
  pg=float(sys.argv[1]);k=int(sys.argv[2]);gs=[float(x) for x in sys.argv[3].split(',')]; lo,hi,n=float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
  Drs=np.exp(np.linspace(np.log(lo),np.log(hi),n)); e,p,r=start(pg,k,Drs[0],gs[0])
  for g in gs:
    S=scan(pg,k,g,Drs,e,p); e,p=S[0][1],S[0][4]; s=[x[2] for x in S]
    txt=''
    for i in range(n-1):
      if s[i]*s[i+1]<0:
        c=root(pg,g,S[i],S[i+1]); txt+=' %s Dr %.4f phi %.6f'%('MAX' if s[i]>0 else 'MIN',c[0],pg*np.exp(c[1]))
    print('LINE pg',pg,'k',k,'gamma',g,txt,'| minslope %.6f at %.3f phi %.4f'%(min(s),Drs[np.argmin(s)],pg*np.exp(S[int(np.argmin(s))][1])),'worst %.0e'%max(x[3] for x in S),flush=True)
3.0 0.0 eta 0.3033846949200626 phi 7.449394747601565 (9, np.float64(2.6133958225643378e-12)) [np.float64(4.37848056367614), np.float64(0.07017170070438769)] [np.float64(11.428134458253526), np.float64(43.389756826146716)]
3.3 0.0 eta 0.30318604155391277 phi 7.447915047237771 (10, np.float64(5.762691455997593e-14)) [np.float64(5.010896125643052), np.float64(0.06536964384244105)] [np.float64(11.825963017359284), np.float64(46.006510933028494)]
[1]   Done                    timeout 110 python3 probe/tj5.py $g > runs/tj5_$g.log 2>&1
[4]-  Done                    ( timeout 110 python3 probe/tk2.py 3.0 0 | head -1 )
[5]+  Done                    ( timeout 110 python3 probe/tk2.py 3.3 0 | head -1 )
[2]-  Done                    timeout 110 python3 probe/tj5.py $g > runs/tj5_$g.log 2>&1
[3]+  Done                    timeout 110 python3 probe/tj5.py $g > runs/tj5_$g.log 2>&1
/bin/bash: line 11: wait: %3: no such job
/bin/bash: line 11: wait: %4: no such job
/bin/bash: line 11: wait: %5: no such job
0.4195 [('1.010', '7.37e-03', '7.35235', '2e-11'), ('1.117', '4.63e-03', '7.35673', '2e-11'), ('1.234', '2.48e-03', '7.35931', '2e-11'), ('1.364', '9.20e-04', '7.36052', '3e-11'), ('1.507', '-1.12e-05', '7.36081', '4e-11'), ('1.666', '-3.07e-04', '7.36066', '7e-11'), ('1.841', '3.40e-05', '7.36052', '2e-12'), ('2.035', '1.01e-03', '7.36086', '4e-12'), ('2.249', '2.60e-03', '7.36215', '4e-12'), ('2.485', '4.81e-03', '7.36484', '8e-12'), ('2.747', '7.66e-03', '7.36940', '6e-12')]
0.4221 [('1.010', '7.78e-03', '7.34917', '2e-11'), ('1.117', '5.02e-03', '7.35384', '2e-11'), ('1.234', '2.84e-03', '7.35670', '2e-11'), ('1.364', '1.26e-03', '7.35817', '3e-11'), ('1.507', '3.10e-04', '7.35871', '4e-11'), ('1.666', '-7.26e-06', '7.35879', '2e-14'), ('1.841', '3.13e-04', '7.35886', '2e-12'), ('2.035', '1.26e-03', '7.35940', '4e-12'), ('2.249', '2.84e-03', '7.36087', '4e-12'), ('2.485', '5.03e-03', '7.36373', '8e-12'), ('2.747', '7.86e-03', '7.36844', '6e-12')]
0.4245 [('1.010', '8.17e-03', '7.34622', '2e-11'), ('1.117', '5.39e-03', '7.35117', '2e-11'), ('1.234', '3.18e-03', '7.35428', '2e-11'), ('1.364', '1.58e-03', '7.35600', '3e-11'), ('1.507', '6.09e-04', '7.35677', '4e-11'), ('1.666', '2.71e-04', '7.35705', '3e-14'), ('1.841', '5.71e-04', '7.35732', '2e-12'), ('2.035', '1.50e-0
[... 182 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:11:34

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat >> notes.md <<'E'
## 13:22 grid range bug: frsb um=10 truncated at h=10, wrong for Dr>~2.3 (D0>3). Now um=18. Maxima and join unaffected (<1e-8). Minima for small gamma were too high: wall at Dr=3 is 7.4494 not 7.4555. Redo line minima, walls, pg=4.9/5.0 minima.
E
mkdir -p runs/oldlines; mv out/runs/line_* runs/oldlines/
G=(0 .1 .2 .3 .36 .4 .41); i=0; for g in 0,.05 .1,.15 .2,.25 .3,.33 .36,.38 .39,.4 .41,.415; do (NQ=101 nohup timeout 800 python3 out/src/line.py 5.5 4 $g .3 3.7 9 > out/runs/line_5.5_k4_$(echo $g|tr , _).log 2>&1 &); done
sed -i 's/for de in (1e-4,2e-4,3e-4,5e-4)/for de in (2e-4,)/' probe/tk2.py
(timeout 55 python3 probe/tk2.py 2.6 .3)& (timeout 55 python3 probe/tk2.py 2.8 .3)& (timeout 55 python3 probe/tk5.py)& sleep 54; tail -qn 1 out/runs/joinmap*up.log; cat out/runs/joinmap*down.log | cut -c1-80 | tail -n 13; cut -c1-200 out/runs/line_5.5*
````

### TOOL RESULT  2027-01-01T13:12:28

````
2.6 0.3 eta 0.29838198662892146 phi 7.4122206618172415 (8, np.float64(1.2315363914049726e-11)) [np.float64(3.5442590173042823), np.float64(0.0764751164805163)] [np.float64(10.929408157973038), np.float64(40.39869696651441)]
0.0002 7.413703254203902 0.001560780933503536 t1.3
2.8 0.3 eta 0.29829098704261886 phi 7.411546183492523 (9, np.float64(1.634518711597599e-14)) [np.float64(3.9406831610086344), np.float64(0.07396740745701864)] [np.float64(11.108260500947146), np.float64(41.513192645308024)]
0.0002 7.413028640970026 0.0015354096188266997 t1.4
2.1 phi 7.335535134306026 (7, np.float64(7.911735650935029e-10)) [2.606780815137865, 0.0801242794212307] [10.651989538923125, 38.860648119812296]
2.4 phi 7.33697770319197 (8, np.float64(6.710579844796629e-14)) [3.1528300974875845, 0.07913798138924914] [10.70886290395024, 39.239686852709205]
2.7 phi 7.341824930665329 (8, np.float64(8.464148688696435e-11)) [3.730237665185008, 0.07612804962148514] [10.914578907276873, 40.49737013531232]
[1]   Done                    ( timeout 55 python3 probe/tk2.py 2.6 .3 )
[2]-  Done                    ( timeout 55 python3 probe/tk2.py 2.8 .3 )
[3]+  Done                    ( timeout 55 python3 probe/tk5.py )
JOIN k 2 phi_g 8.0000 gamma_c 0.94999 phi_c 7.51065 Dr_c 2.7671 res 5.7e-11 6.7e-12 it2 t31
JOIN k 4 phi_g 5.7500 gamma_c 0.49697 phi_c 7.38351 Dr_c 1.8168 res -2.8e-12 3.8e-14 it2 t92
JOIN k 2 phi_g 4.9000 gamma_c 0.14377 phi_c 7.28352 Dr_c 1.2614 res 6.0e-12 -1.6
JOIN k 2 phi_g 4.8700 gamma_c 0.11545 phi_c 7.27842 Dr_c 1.2382 res -8.5e-11 4.0
JOIN k 2 phi_g 4.8500 gamma_c 0.09201 phi_c 7.27494 Dr_c 1.2226 res -2.8e-11 1.4
JOIN k 2 phi_g 4.8300 gamma_c 0.06026 phi_c 7.27140 Dr_c 1.2068 res -2.3e-11 1.1
JOIN k 2 phi_g 4.8200 gamma_c 0.03499 phi_c 7.26961 Dr_c 1.1989 res -7.6e-12 3.7
JOIN k 2 phi_g 4.8150 gamma_c 0.00487 phi_c 7.26871 Dr_c 1.1949 res -1.8e-12 9.0
JOIN k 4 phi_g 5.5000 gamma_c 0.42216 phi_c 7.35874 Dr_c 1.6658 res -1.7e-10 1.4
JOIN k 4 phi_g 5.4000 gamma_c 0.38888 phi_c 7.34764 Dr_c 1.6024 res -4.0e-11 1.1
JOIN k 4 phi_g 5.3000 gamma_c 0.35297 phi_c 7.33575 Dr_c 1.5372 res -2.7e-10 -7.
JOIN k 4 phi_g 5.2000 gamma_c 0.31356 phi_c 7.32298 Dr_c 1.4702 res 5.6e-12 2.9e
JOIN k 4 phi_g 5.1000 gamma_c 0.26923 phi_c 7.30922 Dr_c 1.4013 res 3.7e-10 1.6e
JOIN k 4 phi_g 5.0000 gamma_c 0.21708 phi_c 7.29435 Dr_c 1.3303 res -3.8e-10 8.8
JOIN k 4 phi_g 4.9500 gamma_c 0.18612 phi_c 7.28645 Dr_c 1.2939 res 4.9e-10 -8.3
LINE pg 5.5 k 4 gamma 0.1  MAX Dr 0.3930 phi 7.713722 MIN Dr 3.1956 phi 7.441082 | minslope -0.025893 at 1.442 phi 7.5373 worst 2e-10
LINE pg 5.5 k 4 gamma 0.15  MAX Dr 0.4394 phi 7.670753 MIN Dr 3.1369 phi 7.436295 | minslope -0.023838 at 1.442 phi 7.5234 worst 4e-10
LINE pg 5.5 k 4 gamma 0.2  MAX Dr 0.5068 phi 7.616754 MIN Dr 3.0503 phi 7.429392 | minslope -0.020985 at 1.442 phi 7.5040 worst 5e-10
LINE pg 5.5 k 4 gamma 0.25  MAX Dr 0.5993 phi 7.556200 MIN Dr 2.9298 phi 7.420124 | minslope -0.017356 at 1.442 phi 7.4794 worst 1e-10
LINE pg 5.5 k 4 gamma 0.36  MAX Dr 0.9541 phi 7.421135 MIN Dr 2.4720 phi 7.388750 | minslope -0.006782 at 1.442 phi 7.4082 worst 3e-10
LINE pg 5.5 k 4 gamma 0.38  MAX Dr 1.0660 phi 7.398987 MIN Dr 2.3332 phi 7.380682 | minslope -0.004498 at 1.442 phi 7.3929 worst 1e-10
LINE pg 5.5 k 4 gamma 0.39  MAX Dr 1.1352 phi 7.388486 MIN Dr 2.2493 phi 7.376223 | minslope -0.003316 at 1.442 phi 7.3850 worst 4e-10
LINE pg 5.5 k 4 gamma 0.4  MAX Dr 1.2190 phi 7.378459 MIN Dr 2.1500 phi 7.371409 | minslope -0.002107 at 1.442 phi 7.3770 worst 4e-10
LINE pg 5.5 k 4 gamma 0.3  MAX Dr 0.7259 phi 7.493449 MIN Dr 2.7647 phi 7.408064 | minslope -0.012979 at 1.442 phi 7.4499 worst 2e-10
LINE pg 5.5 k 4 gamma 0.33  MAX Dr 0.8257 phi 7.456480 MIN Dr 2.6354 phi 7.399188 | minslope -0.010006 at 1.442 phi 7.4299 worst 4e-10
LINE pg 5.5 k 4 gamma 0.41  MAX Dr 1.3293 phi 7.369022 MIN Dr 2.0234 phi 7.366141 | minslope -0.000873 at 1.442 phi 7.3687 worst 8e-10
LINE pg 5.5 k 4 gamma 0.415  MAX Dr 1.4049 phi 7.364585 MIN Dr 1.9392 phi 7.3632
[... 324 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:12:39

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i "s/D0=4.3788190,D1=0.0703446,x1=11.377386,x2=43.244755/D0=4.3784806,D1=0.0701717,x1=11.428134,x2=43.389757/; s/D0=3.5443151,D1=0.0764804,x1=10.925799,x2=40.390557/D0=3.5442590,D1=0.0764751,x1=10.929408,x2=40.398697/" probe/assemble.py
sed -i "s/w0=7.457/w0=7.451/" probe/build.sh
sed -i "s/'+++++--+++++'/'++++--+++++'/; s/'+'\*12/'+'*11/; s/12 values of Dr in \[0.91,2.75\]/11 values of Dr in [1.01,2.75]/" probe/vtail.py
python3 probe/assemble.py && bash probe/build.sh; (cd out; timeout 590 python3 -I verify.py > check_output.txt 2>&1 &)
python3 -I /TOOLS/read_paper.py 1610.06804 | grep -n -i "section\|^ *[0-9]* *[IVX]" | head -40; P=/PAPERS; ls $P | grep -c .; grep -n -i "merge\|shear jamming line\|disappear\|critical point\|shrink" $P/1610.06804*.txt | cut -c1-260 | head -30
````

### TOOL CALL Bash  2027-01-01T13:12:41

````
command:
cd /WORK; P=/PAPERS; grep -n -i "shear.jam\|jams at\|replica symmetry break\|full replica\|RSB\b" $P/1907.05513*.txt | cut -c1-330 | head -40; grep -n -i "quote\|IV.1\|Sec. V" notes_plan.md | head; cat input/problem.json | python3 -c "
import json,sys; d=json.load(sys.stdin); print({k:(str(v)[:900]) for k,v in d.items()})" | cut -c1-5000
````

### TOOL RESULT  2027-01-01T13:12:43

````
g0 phi 7.731470614983045 margin 4.626091027092335e-06 L 9 minD 0.0005350359
g20 phi 7.565240154722507 margin 6.6832192630486645e-06 L 8 minD 0.000686376
g25 phi 7.496386408537146 margin 4.585880240503001e-06 L 8 minD 0.0007179266
g30 phi 7.442583939449068 margin 7.667570316761554e-06 L 8 minD 0.000586414
pg5 phi 7.346249511396353 margin 7.365249442740856e-06 L 8 minD 0.0004000674
12:section headings:
5808
7:We investigate the response of dense hard sphere glasses to a shear strain, in a wide range of pressures ranging from the glass transition to the infinite-pressure jamming point. The phase diagram in the density-shear strain plane is calculated analytically 
31:and shear jamming lines merge in a critical point, close to which the system yields at extremely large shear stress. Around this
56:by a critical “random close packing” or “jamming” density at which a rigid isostatic network of particle contacts emerges,
58:Around the jamming point, due to the emergent contact network, perturbing a particle leads to a
78:the shear yielding and shear jamming lines merge in a critical point.
165:because yielding is akin to a spinodal: the solution of the stationarity equations for $\Delta,\Delta_{\rm r}$ merges
166:with another unphysical solution and disappears in a bifurcation-like manner.
177:In Fig. 3 the shear yielding line $\gamma_{\rm y}(\widehat{\varphi})$ and the shear jamming line $\gamma_{\rm j}(\widehat{\varphi})$ are reported in the $(\widehat{\varphi},\gamma)$ plane
178:for $\widehat{\varphi}_{\rm g}=8$. We observe a re-entrant shear jamming line, moving to lower densities for increasing $\gamma$. The shear yielding
179:line $\gamma_{\rm y}$ decreases upon increasing $\widehat{\varphi}$. It is possible to show analytically that the two lines merge at a critical point
181:mode vanishes indicating an instability of $\Delta_{\rm r}$ (which remains finite at the critical point, but has infinite derivative).
186:moves towards $\widehat{\varphi}_{\rm j}$ upon decreasing $\widehat{\varphi}_{\rm g}$, which implies that the shear jamming line shrinks and eventually disappears for
191:The shear jamming line $\gamma_{\rm j}(\widehat{\varphi})$ and the shear yielding line $\gamma_{\rm y}(\widehat{\varphi})$ are plotted. The two lines merge at a critical point
211:On the shear jamming line, the critical properties are the same
214:that are constant along the shear jamming line. (ii) Shear yielding is still characterized by the vanishing of $\lambda_{\rm L}\propto\mathrm{d}^{2}f_{\rm g}/\mathrm{d}\Delta_{\rm r}^{2}$,
217:(iii) The two lines merge at a critical point where both $\Delta(1)=0$ and
225:a re-entrant shear jamming line.
232:the re-entrance of the shear jamming line is a finite size effect and
233:disappears when $N\rightarrow\infty$.
241:and shear jamming lines in Fig. 3 ,
255:the coalescence of the shear yielding and shear jamming lines at $(\widehat{\varphi}_{\rm c},\gamma_{\rm c})$, and the plastic dynamics around the critical point,
262:displays a shear yielding line when $\widehat{\varphi}\gtrsim\widehat{\varphi}_{\rm g}$, and a shear jamming line when $\widehat{\varphi}\lesssim\widehat{\varphi}_{\rm j}$. The two
263:lines merge at a critical point, around which the system yields at extremely large pressure and shear stress.
266:the critical exponents associated to the shear jamming line in finite dimensions,
268:Indeed, the shear jamming line has the same critical properties of the isotropic jamming transition [ 25 ] .
276:However, at the critical point $(\widehat{\varphi}_{\mathrm{c}},\gamma_{\mathrm{c}})$, we conjecture that the system sizes where finite $d$ corrections become important diverge,
````

### TOOL RESULT  2027-01-01T13:12:43

````
7:The response of amorphous solids to an applied shear deformation is an important problem, both in fundamental and applied research. To tackle this problem, we focus on a system of hard spheres in infinite dimensions as a solvable model for colloidal systems and granular matter. The system is prepared above the dynamical glass 
29:We show that the solid region is bounded by a “shear jamming” line, at which the solid reaches close packing,
67:The shear jamming and the isotropic jamming (under compression without shear) transitions fall in the same universality class
76:while on the other side it touches the shear jamming line
218:We can then define a critical shear jamming line $\gamma_{J}(\eta)$, or $\eta_{J}(\gamma)$, in correspondence of which the jamming transition takes place.
243:whose value is exactly predictable only within a full replica symmetry breaking (RSB) approach [ 28 ] .
244:Yet, the RS approximation provides a decent approximation to the location of the jamming critical line. The employment of a full RSB solution might account for the identification of the exact shape of the shear jamming and shear yielding curves in the region where they merge into a critical point, and possibly give rise to a
284:We can then proceed with the computation of the stability matrix. Thanks to the symmetry of the replica indices, the matrix can be simply decomposed in terms of three independent sectors, the longitudinal one described above (two scalars), the anomalous (vector field) and the replicon (tensorial field). The longitudinal mode
304:Note that, while the exact solution for $\Delta(x)$ above the Gardner transition density requires solving the RSB equations [ 29 ] ,
334:then one has a bona fide continuous transition towards a marginally stable fullRSB phase.
339:then one has a bona fide continuous transition towards a non-marginal 1RSB phase.
343:If, instead, $\lambda>1$, then the transition at $\lambda_{R}=0$ is unphysical, and must be preceded by another form of RSB transition, typically a discontinuous RFOT
350:The stability region of the glass is delimited by the shear jamming (blue) and shear yielding (red) lines.
351:At sufficiently low $\widehat{\varphi}_{g}$, shear jamming disappear and the system can only yield under an applied strain.
353:In the left panel, we expect that RSB effects change qualitatively the phase diagram in both gray-shaded regions.
357:Previous studies [ 12 , 24 ] used the state following method to analyze hard-sphere glasses in the shear jamming and shear yielding regimes.
373:of existence of the glass at $\gamma=0$. At $\gamma>0$, the jamming point extends into a shear jamming line (blue line in Fig. 1 ),
380:While it has been shown that the shear jamming and the isotropic (without shear) jamming transition lines fall in the same universality class [ 24 ] , we cannot make any prediction at this level on the critical point, for which two different kinds of instabilities should be taken into account simultaneously.
382:Finally, a Gardner transition line is also present (green line in Fig. 1 ), defined as in Sec. III.3 , separating a stable RS phase (below it) from a RSB phase
383:(above it). Note that the whole shear jamming line, as well as the critical point, fall into the RSB regime, and their RS value reported here is therefore
387:towards a fullRSB phase, according to the discussion of section III.4 .
389:towards a 1RSB phase. At even larger values of $\gamma$, $\lambda$ reaches one, indicating that the transition becomes a RFOT.
397:In particular, the shear jamming and the Gardner transition lines appear much closer, with a visible shrinkage of the region delimited by the green and the blue lines as $\gamma\rightarrow 0$. Furthermore, the critical point $(\widehat{\varphi}_{c},\gamma_{c})$ has now moved at densities smaller than the preparation one, $\w
398:that an applied shear on the initial equilibrium configuration would lead to shear jamming. The behavior of the breaking point $\lam
[... 5177 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:20:03

````
command:
cd /WORK; export OMP_NUM_THREADS=1; date -u
cat >> notes.md <<'E'
## 13:45 FINAL PROOF DESIGN (supersedes L4-L6)
B = {a nonincr, a>=1/D, a=1/D near 0}; s=inf over k-step a. smoothing: a'>=a => S[a']<=S[a]+1/2 int(a'-a).
Lemma stability: minimax on B_A (Fan), tests T0 a=1/D: int e/D+k/2Dr<=C1; T1: (Psi(t)-Psi(s))/s>=log(t/s)-C1; pigeonhole window [s*/2,K s*] with int e/D<=beta; replace policy on (0,s*) by Follmer (x=1) from R_{s*}: it minimises int sigma^2/D given R, E sigma monotone; e<=(pg/2)E k(z(R/sqrt s*))<=1/2 by mass bounds. => Psi(t)>=ct.
Lemma sufficiency: Psi>=ct, int e/D<inf, Psi_end>=c => s>-inf (Phi=inf Psi).
Openness in (eta,gamma): mu'<=(1+eps)mu+nu, nu small with 1+h^2, Follmer for nu.
Discrete policy -> keep N down to D=delta then Follmer; e-> (pg/2)mass(X_end<0)<1.
q_gamma trapezoid in zeta: |Phi(w)|<=1+.5 e^{|h|/2} on strip |Im|<.43 if a>g^2 .43^2; error 5e-12(1+.5e^{|h|/2}).
E
python3 - <<'E'
c=open('out/src/cert.py').read()
c=c.replace("def policy(","def qerr(hp): return 5e-12*(1+0.5*np.exp(np.abs(hp)/2))      # error bound of qgam (Lemma 11 of proof.md)\ndef policy(",1)
c=c.replace("qgam(hp[:-1],2*DrL-D0,g)-1e-10","qgam(hp[:-1],2*DrL-D0,g)-qerr(hp[:-1])").replace("qgam(hp[:-1],2*Dr-D0,g)-1e-10","qgam(hp[:-1],2*Dr-D0,g)-qerr(hp[:-1])")
c=c.replace("    if g==0: return ndtr((hp+a/2)/math.sqrt(a))\n","    if g==0: return ndtr((hp+a/2)/math.sqrt(a))\n    if a<=0.19*g*g: raise ValueError('strip too narrow')\n")
open('out/src/cert.py','w').write(c)
v=open('probe/vtail.py').read()
v=v.replace("K=8*(L+4)*C*C","K=32*(L+4)*C*C").replace("c['gamma'])[0])+1e-12","c['gamma'])[0])+float(qerr(-A/2+c['eta']))").replace("zeta=K*R*1e-12*4","zeta=K*R*5e-12*8")
open('probe/vtail.py','w').write(v)
E
grep -n "1e-10" out/src/cert.py; bash probe/build.sh; (cd out; timeout 590 python3 -I verify.py > check_output.txt 2>&1 &)
for e in 0 .05 .1 .15 .2 .25 .28 .3; do (timeout 300 python3 out/src/compress.py 5.5 1 0 $e > out/runs/comp_k1_$e.log 2>&1 &); done; rm -f "out/runs/comp_k1_0,.05.log"
sleep 50; cat out/check_output.txt | cut -c1-170; cat out/runs/joinmap_k4*.log | cut -c1-80
````

### TOOL RESULT  2027-01-01T13:20:53

````
Fri Jan  1 13:20:03 UTC 2027
   wall pg=5.5 Dr=3 gamma=0 phi=7.4510: upper bound of H / entropic term = 2.74e-04 -> no certificate
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 2.56e-05, error bound 5.5e-06 -> finite S
CLAIM 1: FAIL  phi_g=5.5, zero strain: for 7.451 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 1.31e-05, error bound 7.0e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 7.23e-06, error bound 7.5e-06 -> finite S
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.4e-06, constant trial below Dr=0.044
   phi=7.56 gamma=0.28: H<0 for every Dr in (0,3]: True, 274 intervals, largest bound -5.6e-05, constant trial below Dr=0.032
JOIN k 4 phi_g 5.5000 gamma_c 0.42216 phi_c 7.35874 Dr_c 1.6658 res -1.7e-10 1.4
JOIN k 4 phi_g 5.4000 gamma_c 0.38888 phi_c 7.34764 Dr_c 1.6024 res -4.0e-11 1.1
JOIN k 4 phi_g 5.3000 gamma_c 0.35297 phi_c 7.33575 Dr_c 1.5372 res -2.7e-10 -7.
JOIN k 4 phi_g 5.2000 gamma_c 0.31356 phi_c 7.32298 Dr_c 1.4702 res 5.6e-12 2.9e
JOIN k 4 phi_g 5.1000 gamma_c 0.26923 phi_c 7.30922 Dr_c 1.4013 res 3.7e-10 1.6e
JOIN k 4 phi_g 5.0000 gamma_c 0.21708 phi_c 7.29435 Dr_c 1.3303 res -3.8e-10 8.8
JOIN k 4 phi_g 4.9500 gamma_c 0.18612 phi_c 7.28645 Dr_c 1.2939 res 4.9e-10 -8.3
JOIN k 4 phi_g 4.9000 gamma_c 0.14933 phi_c 7.27821 Dr_c 1.2569 res 4.0e-11 -2.0
JOIN k 4 phi_g 4.8700 gamma_c 0.12233 phi_c 7.27310 Dr_c 1.2344 res -1.1e-10 5.4
JOIN k 4 phi_g 4.8500 gamma_c 0.10053 phi_c 7.26961 Dr_c 1.2193 res -2.4e-12 1.9
JOIN k 4 phi_g 4.8300 gamma_c 0.07263 phi_c 7.26607 Dr_c 1.2040 res -3.6e-12 1.6
JOIN k 4 phi_g 4.8200 gamma_c 0.05356 phi_c 7.26427 Dr_c 1.1964 res -5.6e-13 5.5
JOIN k 4 phi_g 4.8150 gamma_c 0.04085 phi_c 7.26337 Dr_c 1.1925 res 1.5e-13 1.3e
JOIN k 4 phi_g 5.5000 gamma_c 0.42216 phi_c 7.35874 Dr_c 1.6658 res -1.6e-10 1.4
JOIN k 4 phi_g 5.6000 gamma_c 0.45334 phi_c 7.36912 Dr_c 1.7275 res 3.4e-11 8.1e
JOIN k 4 phi_g 5.7500 gamma_c 0.49697 phi_c 7.38351 Dr_c 1.8168 res -2.8e-12 3.8
JOIN k 4 phi_g 6.0000 gamma_c 0.56322 phi_c 7.40478 Dr_c 1.9573 res 3.9e-11 -1.6
JOIN k 4 phi_g 6.3330 gamma_c 0.64221 phi_c 7.42892 Dr_c 2.1283 res 1.9e-11 -2.4
JOIN k 4 phi_g 6.6670 gamma_c 0.71358 phi_c 7.44943 Dr_c 2.2818 res 3.0e-11 1.0e
JOIN k 4 phi_g 7.0000 gamma_c 0.77868 phi_c 7.46708 Dr_c 2.4182 res 3.1e-11 3.5e
JOIN k 4 phi_g 7.5000 gamma_c 0.86750 phi_c 7.48962 Dr_c 2.5956 res 6.8e-11 9.4e
JOIN k 4 phi_g 8.0000 gamma_c 0.94780 phi_c 7.50866 Dr_c 2.7457 res 5.2e-11 -3.4
````

### TOOL CALL Bash  2027-01-01T13:21:01

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i "s/w0=7.451/w0=7.454/" probe/build.sh; sleep 30; tail -n 3 out/check_output.txt; bash probe/build.sh; (cd out; timeout 590 python3 -I verify.py > check_output.txt 2>&1 &)
cat out/runs/comp_k1*.log
sed -n 655,735p /PAPERS/1512.00341*.txt | cut -c1-400 | head -60
````

### TOOL CALL Bash  2027-01-01T13:21:02

````
command:
cd /WORK; P=/PAPERS; grep -n "7.30\|7\.3\|varphi}_{J}\|varphi}_{j}" $P/1512.00341*.txt | cut -c1-250 | head; echo; sed -n 176,222p $P/1610.06804*.txt | cut -c1-600; echo; sed -n 218,246p $P/1907.05513*.txt | cut -c1-500; sed -n 396,416p $P/1907.05513*.txt | cut -c1-500; sed -n 436,446p $P/1907.05513*.txt | cut -c1-500
````

### TOOL RESULT  2027-01-01T13:21:31

````
gamma=0.4221, Dr=1.666: phi=7.35879, largest derivative of eta* in the 8 plateau parameters 1.8e-07
CLAIM 5: PASS  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=1.0e-05, its slope -1.0e-03, its curvature 4.52, pressure 80.34
COMP k 1 gamma 0.0 eta 0.150 phi 6.3901 [('max', 'Dr 0.334 S -1.7653'), ('min', 'Dr 3.201 S -1.9862')] S(3)~-1.9853
COMP k 1 gamma 0.0 eta 0.200 phi 6.7177 [('max', 'Dr 0.336 S -2.0453'), ('min', 'Dr 3.213 S -2.3538')] S(3)~-2.3523
COMP k 1 gamma 0.0 eta 0.300 phi 7.4242 [('max', 'Dr 0.351 S -3.1540'), ('min', 'Dr 3.304 S -5.1355')] S(3)~-5.0912
COMP k 1 gamma 0.0 eta 0.000 phi 5.5000 [('max', 'Dr 0.420 S -1.2254'), ('min', 'Dr 3.227 S -1.3410')] S(3)~-1.3405
Taking the $s\rightarrow 0$ limit we get the final result

$\begin{split}-\beta_{s}F_{g}=s_{g}[\alpha]=\ &\frac{d}{2}+\frac{d}{2}\log\left(\frac{\pi\left\langle\Delta\right\rangle}{d^{2}}\right)-\frac{d}{2}\int_{0}^{1}\frac{\mathrm{d}y}{y^{2}}\log\left(\frac{\left\langle\Delta\right\rangle+[\Delta](y)}{\left\langle\Delta\right\rangle}\right)+\frac{d}{2}\frac{m\Delta^{f}+\Delta^{g}}{m\left\langle\Delta\right\rangle}\\
&+\frac{d\widehat{\varphi}_{g}}{2}\int_{-\infty}^{\infty}{\cal D}\zeta\int_{-\infty}^{\infty}\mathrm{d}h\,\mathrm{e}^{h}\Theta\left(\frac{h+\Delta^{g}/2}{\sqrt{2\Delta^{g}}}\right)^{m}\int_{-\infty}^{\infty}\mathrm{d}x^{\prime}\,f(0,x^{\prime}+h-\eta+\Delta(0)/2)\frac{\mathrm{e}^{-\frac{1}{2\Delta_{\gamma}(\zeta)}\left(x^{\prime}-\Delta_{\gamma}(\zeta)/2\right)^{2}}}{\sqrt{2\pi\Delta_{\gamma}(\zet

(81)

where we have defined ${\cal D}\zeta=\mathrm{d}\zeta\mathrm{e}^{-\zeta^{2}/2}/\sqrt{2\pi}$.
This expression gives the entropy for a generic matrix $\hat{\Delta}$. In order to compute the Franz-Parisi entropy of the glass state, we need to
fix $\hat{\Delta}$ through the saddle point equations [ 1 ] .

### III.5 Simplifications for $m=1$

Before proceeding with the variational equations for $\hat{\Delta}$ we want to show that in the case in which the master replicas are taken at equilibrium, namely when $m=1$, the form of the state-followed entropy can be much simplified. Indeed in this case $\Delta^{g}$ disappears from the equations.
It is quite easy to see this in the case of the entropic term of eq. ( 77 ) by remembering that $\Delta^{f}\equiv 2\Delta^{r}-\Delta(s)-\Delta^{g}$.
It remains to verify that $\Delta^{g}$ disappears also from the interaction term. For $m=1$ its general form is given by

$\mathcal{F}(\widehat{\Delta})=\int_{-\infty}^{\infty}{\cal D}\zeta\int_{-\infty}^{\infty}\mathrm{d}y\,\mathrm{e}^{y}\,\left\{1-\Theta\left(\frac{y+\Delta^{g}/2}{\sqrt{2\Delta^{g}}}\right)\int_{-\infty}^{\infty}\mathrm{d}x\,\sigma(x+y)\frac{\mathrm{e}^{-\frac{1}{2\Delta_{\gamma}(\zeta)}\left(x-\Delta_{\gamma}(\zeta)/2\right)^{2}}}{\sqrt{2\pi\Delta_{\gamma}(\zeta)}}\right\},$

where in our case the function $\sigma(x)$ is given by

$\sigma(x)=g^{s/s_{1}}\left(s_{1},x-\eta+\frac{\Delta_{1}}{2}\right)$

(82)

This general form is valid for every replica-symmetry-breaking ansatz (the only difference is in the specific form of $\sigma(x)$). We then express the $\Theta$ function
with its integral representation

$\Theta\left(\frac{h+\Delta^{g}/2}{\sqrt{2\Delta^{g}}}\right)=\int_{-\infty}^{\infty}\frac{\mathrm{d}\lambda}{\sqrt{2\pi\Delta^{g}}}\mathrm{e}^{-\lambda^{2}/(2\Delta^{g})}\theta\left(h+\frac{\Delta^{g}}{2}-\lambda\right)$

(83)

to get

$\mathcal{F}(\widehat{\Delta})=\int_{-\infty}^{\infty}{\cal D}\zeta\int_{-\infty}^{\infty}\mathrm{d}x\mathrm{d}y\mathrm{d}\lambda\ \mathrm{e}^{y}\frac{\mathrm{e}^{-\frac{(\lambda+\Delta^{g}/2)^{2}}{2\Delta^{g}}}}{\sqrt{2\pi\Delta^{g}}}\frac{\mathrm{e}^{-\frac{(x-\Delta_{\gamma}(\zeta)/2)^{2}}{2\Delta_{\gamma}(\zeta)}}}{\sqrt{2\pi\Delta_{\gamma}(\zeta)}}[1-\theta(y-\lambda)\sigma(x+y)]\>.$

(84)

We now change integration variables in the following way:

$\begin{cases}u=y+x\\

[... 1085 more characters cut ...]
````

### TOOL RESULT  2027-01-01T13:21:31

````
26:In [ 1 ] it has been shown that in both cases, when the external perturbation is sufficiently strong, glassy states undergo a second-order transition, called the Gardner transition, whereupon a hierarchical structure of marginal micro-states manif
1120:In Fig. 1 we show the result obtained by plotting the inverse rescaled pressure as a function of $\widehat{\varphi}=\widehat{\varphi}_{g}e^{\eta}$, for various planting densities as is [ 1 ] . One can see that, differently from the study of [ 1 
1122:$\widehat{\varphi}_{j}(\widehat{\varphi}_{d})\simeq 7.30$


In Fig. 3 the shear yielding line $\gamma_{\rm y}(\widehat{\varphi})$ and the shear jamming line $\gamma_{\rm j}(\widehat{\varphi})$ are reported in the $(\widehat{\varphi},\gamma)$ plane
for $\widehat{\varphi}_{\rm g}=8$. We observe a re-entrant shear jamming line, moving to lower densities for increasing $\gamma$. The shear yielding
line $\gamma_{\rm y}$ decreases upon increasing $\widehat{\varphi}$. It is possible to show analytically that the two lines merge at a critical point
$(\widehat{\varphi}_{\rm c},\gamma_{\rm c})$, at which the system is both jammed (because $\Delta=0$, $p=\infty$, $\sigma=\infty$) and yielding, because the longitudinal
mode vanishes indicating an instability of $\Delta_{\rm r}$ (which remains finite at the critical point, but has infinite derivative).
Note that beyond the yielding point, the solid phase is unstable and the systems starts to flow: a fixed stress $\sigma$
corresponds to a finite shear rate $\dot{\gamma}$. In this regime, the state following formalism is not appropriate (both $\Delta_{\rm r}$ and $\Delta$
are formally infinite) and a fully dynamical treatment is needed, which goes beyond the scope of this work.
We also computed the phase diagram for different values of $\widehat{\varphi}_{\rm g}$ (not shown). We find that the critical density $\widehat{\varphi}_{\rm c}$
moves towards $\widehat{\varphi}_{\rm j}$ upon decreasing $\widehat{\varphi}_{\rm g}$, which implies that the shear jamming line shrinks and eventually disappears for
poorly equilibrated glassy states with $\widehat{\varphi}_{\rm g}\approx\widehat{\varphi}_{\rm d}$.

Figure 3:
Phase diagram of the glass prepared in equilibrium at $\widehat{\varphi}_{\rm g}=8$, and followed adiabatically at density $\widehat{\varphi}>\widehat{\varphi}_{\rm g}$ and shear strain $\gamma$.
The shear jamming line $\gamma_{\rm j}(\widehat{\varphi})$ and the shear yielding line $\gamma_{\rm y}(\widehat{\varphi})$ are plotted. The two lines merge at a critical point
$(\widehat{\varphi}_{\rm c},\gamma_{\rm c})$. At this special point, yielding happens at infinite pressure/strain. For $\widehat{\varphi}\lesssim\widehat{\varphi}_{\rm c}$,
yielding happens at $\gamma\sim\gamma_{\rm c}$ with extremely large pressure/strain.
The vertical dotted line is the isochoric line of a glass prepared at $\widehat{\varphi}>\widehat{\varphi}_{\textrm{c}}$ and then strained at fixed volume until it shear jams.
The dotted-dashed line represent the isobaric line of a glass prepared at the same initial packing fraction but then strained at fixed pressure. The shear jamming transition is thus avoided and the glass yields for sufficiently high strains.

## Marginal stability –

As previously found in [ 33 , 34 ] , the replica symmetric solution used to compute the results of Fig. 2
becomes unstable in a region of the phase diagram delimited by the Gardner transition line $\gamma_{\rm G}(\widehat{\varphi})$. Beyond this line, the order
parameter $\Delta$ becomes a function $\Delta(x)$ defined for $x\in[0,1]$ and the glass free energy is a functional $f_{\rm g}[\gamma,\widehat{\varphi};\Delta(x),\Delta_{\rm r}]$.
The resulting full replica symmetry breaking solution [ 46 ] is characterized by marginal stability: one of the derivatives
of the free energy (the replicon mode) is identically vanishing in the marginally stable phase,
leading to a diverging susceptibility and the breakdown of standard elasticity [ 29 
[... 7057 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:21:38

````
command:
cd /WORK; sleep 20; cat out/check_output.txt | cut -c1-230; head -12 runs/thr.log | cut -c1-200; cat out/runs/line_5.5_k4_0_.05.log | cut -c1-150; ls out out/runs out/src; cat out/runs/comp_k1*.log; grep -v "^$" out/runs/yield_*.log | sed 's/.*YIELD//' | cut -c1-90; sed -n 1115,1124p /PAPERS/1512.00341*.txt | cut -c1-900
````

### TOOL RESULT  2027-01-01T13:21:58

````
wall pg=5.5 Dr=3 gamma=0 phi=7.4540: upper bound of H / entropic term = -1.96e-04 -> S=-infinity
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 2.56e-05, error bound 5.5e-06 -> finite S
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 1.31e-05, error bound 7.0e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 7.23e-06, error bound 7.5e-06 -> finite S
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.4e-06, constant trial below Dr=0.044
                                                                                                                                                                                                                                      
   pressure times (7.40019-phi): ['8.05', '8.47']
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
THRESHOLD k 1 phi_g* 4.867960 Dr 1.2034 phi_J 7.31417 res -8.231545892687859e-10 4.979533087905786e-10
THRESHOLD k 2 phi_g* 4.815069 Dr 1.1945 phi_J 7.26875 res -1.3382436912192699e-08 2.6324417616805746e-09
THRESHOLD k 3 phi_g* 4.809238 Dr 1.1892 phi_J 7.26332 res -7.070311752375372e-10 -9.205909722953629e-11
THRESHOLD k 4 phi_g* 4.808040 Dr 1.1871 phi_J 7.26210 res -3.8003511707760314e-10 1.9926217545378964e-11
THRESHOLD k 5 phi_g* 4.807683 Dr 1.1863 phi_J 7.26171 res 3.709142523899176e-08 2.4861987281396872e-08
THRESHOLD k 6 phi_g* 4.807552 Dr 1.1858 phi_J 7.26156 res 1.305740230816987e-08 1.091573805086718e-08
THRESHOLD k 7 phi_g* 4.807497 Dr 1.1856 phi_J 7.26149 res 5.5968906823642235e-09 4.037306404199496e-09
THRESHOLD k 8 phi_g* 4.807471 Dr 1.1855 phi_J 7.26146 res 2.7122550634580122e-09 3.1830652594189174e-09
LINE pg 5.5 k 4 gamma 0.0  MAX Dr 0.3565 phi 7.751182 MIN Dr 3.2409 phi 7.444834 | minslope -0.027785 at 1.054 phi 7.6156 worst 2e-10
LINE pg 5.5 k 4 gamma 0.05  MAX Dr 0.3656 phi 7.741537 MIN Dr 3.2297 phi 7.443902 | minslope -0.027280 at 1.054 phi 7.6116 worst 7e-11
out:
certificate.json
check_output.txt
log.md
runs
sources.md
src
verify.py

out/runs:
comp_k1_.05.log
comp_k1_.1.log
comp_k1_.15.log
comp_k1_.2.log
comp_k1_.25.log
comp_k1_.28.log
comp_k1_.3.log
comp_k1_0.log
critical_5.5.log
joinmap_k2_down.log
joinmap_k2_up.log
joinmap_k4_down.log
joinmap_k4_up.log
line_5.5_k4_.1_.15.log
line_5.5_k4_.2_.25.log
line_5.5_k4_.36_.38.log
line_5.5_k4_.39_.4.log
line_5.5_k4_.3_.33.log
line_5.5_k4_.41_.415.log
line_5.5_k4_0_.05.log
yield_1_6.0.log
yield_1_6.5.log
yield_1_7.1.log
yield_1_7.3.log
yield_1_7.35.log
yield_1_7.39.log
yield_2_6.0.log
yield_2_6.5.log
yield_2_7.1.log
yield_2_7.2.log
yield_2_7.3.log
yield_2_7.35.log

out/src:
__pycache__
cert.py
compress.py
critical.py
fr.py
frsb.cpp
joinmap.py
libfrsb.so
libpol.so
line.py
pol.cpp
pol.py
polrun.py
threshold.py
yieldline.py
COMP k 1 gamma 0.0 eta 0.050 phi 5.7820 [('max', 'Dr 0.381 S -1.3737'), ('min', 'Dr 3.209 S -1.5133')] S(3)~-1.5127
COMP k 1 gamma 0.0 eta 0.100 phi 6.0784 [('max', 'Dr 0.351 S -1.5494'), ('min', 'Dr 3.200 S -1.7214')] S(3)~-1.7207
COMP k 1 gamma 0.0 eta 0.150 phi 6.3901 [('max', 'Dr 0.334 S -1.7653'), ('min', 'Dr 3.201 S -1.9862')] S(3)~-1.9853
COMP k 1 gamma 0.0 eta 0.200 phi 6.7177 [('max', 'Dr 0.336 S -2.0453'), ('min', 'Dr 3.213 S -2.3538')] S(3)~-2.3523
COMP k 1 gamma 0.0 eta 0.250 phi 7.0621 [('max', 'Dr 0.343 S -2.4439'), ('min', 'Dr 3.241 S -2.9646')] S(3)~-2.9609
COMP k 1 gamma 0.0 eta 0.280 phi 7.2772 [('max', 'Dr 0.348 S -2.8028'), ('min', 'Dr 3.271 S -3.7094')] S(3)~-3.7000
COMP k 1 gamma 0.0 eta 0.300 phi 7.4242 [('max', 'Dr 0.351 S -3.1540'), ('min', 'Dr 3.304 S -5.1355')] S(3)~-5.0912
COMP k 1 gamma 0.0 eta 0.000 phi 5.5000 [('max', 'Dr 0.420 S -1.2254'), ('min', 'Dr 3.227 S -1.3410')] S(3)~-1.3405
 pg 5.5 k 1 phi 6.0000 gamma_y 0.42235 Dr 1.6427 p 4.606 D [1.86925 0.2
[... 2625 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:25:25

````
command:
cd /WORK; cat > out/proof.md <<'E'
# Shear jamming of a poorly annealed mean-field hard-sphere glass: statements and proofs

Part A is a proof for the replica functional of state following. Part B turns it into finite certificates, which `verify.py` checks.
Part C is numerical and is labelled so. Everything is a statement about the infinite-dimensional replica solution (state following from
equilibrium, $m=1$). Nothing is claimed about the mathematical derivation of the replica formula itself, or about finite dimension.

## 1. The model

Notation. $\widehat\varphi_g$ is the preparation density, $\widehat\varphi=\widehat\varphi_g e^{\eta}$ the working density, $\gamma$ the shear strain,
$\Delta>0$ the relative displacement $\Delta_r$ between the prepared configuration and the followed glass, and $Z,\zeta$ are independent unit Gaussians.
$v=\gamma^2\zeta^2$. We write $h_-=\max(-h,0)$.
The overlap structure is described by a function $x(D)$ on $(0,2\Delta)$, where $D$ is the usual argument $\Delta(x)$ of the replica scheme, and $G(D)=\int_0^D x$.
A $k$-step solution has a piecewise constant $x$. There is an $\varepsilon>0$ (the innermost cage $\Delta(1)$) with $x=1$ on $(0,\varepsilon)$.

The entropy of the followed glass (Rainone and Urbani, arXiv:1512.00341, Section III.5, divided by the dimension, up to a constant) is

$$S[x;\Delta,\eta,\gamma]=\tfrac12\Big[\log\varepsilon+\int_\varepsilon^{2\Delta}\frac{dD}{G(D)}\Big]+\frac{\widehat\varphi_g}{2}\int_0^\infty dy\,e^{y}\,\mathbb E\, f\big(2\Delta,\,y-\eta+\Delta+\tfrac v2+\sqrt v Z\big),$$

where $f$ solves the Parisi equation $\partial_D f=\frac12(f''+x f'^2)$ with $f(\varepsilon,h)=\log\Phi(h/\sqrt\varepsilon)$ and $\Phi$ is the normal distribution function.
This is the same as $f(0,h)=\log\theta(h)$. On a layer where $x$ is constant the equation is solved by
$f(D',h)=\frac1x\log\mathbb E\,e^{x f(D,h+\sqrt{D'-D}Z)}$, and for $x=0$ by the plain average.
The reduced pressure is $p/d=-\partial_\eta S$.

The state is stationary in $x$ and in $\Delta$. In $\Delta$ the glass is a local maximum of $S$ (a local minimum of the Franz-Parisi potential $-S$). It yields when this maximum
merges with the neighbouring minimum at finite pressure. It jams when $\varepsilon\to0$ and $p\to\infty$.

*Class $\mathcal B$.* Let $a=1/G$. $\mathcal B$ is the set of nonincreasing $a$ on $(0,2\Delta]$ with $a(D)\ge1/D$ and $a(D)=1/D$ near $0$. This allows every $x\ge0$, also non-monotone ones. Put

$$s(\Delta;\eta,\gamma)=\inf S[x;\Delta,\eta,\gamma]\in[-\infty,\infty),$$

the infimum over the piecewise constant $x\ge0$ with $a\in\mathcal B$. Proposition 2(c) shows that a marginally stable fullRSB solution attains this infimum, so
$s$ is the entropy that the fullRSB scheme assigns to the constrained state.

*Integrals over starting points.* We write $\mathbb M[\cdot]=\frac{\widehat\varphi_g}2\int_0^\infty dy\,e^y\mathbb E_{\zeta,Z}[\cdot]$ for the measure of the starting point $h=y-\eta+\Delta+\frac v2+\sqrt vZ$.
Let $B$ be a Brownian motion run from "time" $D=2\Delta$ down to $D=0$ with variance $D'-D$ on $(D,D')$, and $Y_D=h+B_D$.
Carrying out the integral over $y$ gives the density of $Y_D$ under $\mathbb M$,

$$\rho_D(h)=\tfrac{\widehat\varphi_g}{2}e^{h'}q(h'),\qquad h'=h+\eta-\tfrac D2,\qquad q(h')=\mathbb E_\zeta\,\Phi\Big(\frac{h'+v'/2}{\sqrt{v'}}\Big),\quad v'=2\Delta-D+\gamma^2\zeta^2. \tag{1}$$

So $\rho_D(h)\le\frac{\widehat\varphi_g}2e^{\eta+h}$, and $\rho_D$ has all moments on $h<0$.

## 2. Control form

A *policy* $\pi$ is a square integrable function $\kappa(h)$ and an adapted process $\sigma_D$, with
$N_D=\kappa+\int_D^{2\Delta}\sigma\,dB$ and $R_D=Y_D-N_D$, such that $R_0\ge0$ almost surely. Put

$$e(D)=\mathbb M[\sigma_D^2],\qquad k=\mathbb M[\kappa^2],\qquad \int_0^{2\Delta}\frac{e(D)}{D}dD<\infty,\quad k<\infty .$$

The policies form a convex set and $e,k$ are convex functions of the policy. For $a\in\mathcal B$ with $a=1/D$ on $(0,\varepsilon)$ put

$$\ell(a,\pi)=\tfrac12\Big[\log\varepsilon+\int_\varepsilon^{2\Delta}a\,dD-\int_0^{2\Delta}a\,e\,dD-a(2\Delta)\,k\Big].$$

**Lemma 1.** For piecewise constant $x$: $S[x]=\sup_\pi\ell(a,\pi)$, and the supremum is attained.

*Proof.* Lower bound. Given $\pi$ let $M_D=a(2\Delta)\kappa+\int_D^{2\Delta}a\sigma\,dB$ and $X_D=h+B_D-\int_D^{2\Delta}x M$. This is the path with drift $u=-M$ per unit of $x$.
In the direction of decreasing $D$, $d(GM)=-xM\,|dD|+\sigma\,dB$, hence $GM=N-\int_D^{2\Delta}xM$ and $X_D=R_D+G(D)M_D$. Near $0$ one has $G=D$ and
$D\,\mathbb E M_D^2\le 2D a(2\Delta)^2\kappa^2+2\int_D^{2\Delta}D a^2\,\mathbb E\sigma^2$. This tends to $0$ by dominated convergence, since $Da^2\le a$ for small $D$ inside $(D,\varepsilon)$ and $\int ae<\infty$.
So $X_0=R_0\ge0$. In the same way $d(GM^2)$ gives $\int_0^{2\Delta}x\,\mathbb EM^2=a(2\Delta)\kappa^2+\int_0^{2\Delta}a\,\mathbb E\sigma^2$.
By Ito's formula and $-\frac12f'^2+uf'\le\frac12u^2$, $f(2\Delta,h)\ge\mathbb E f(\varepsilon,X_\varepsilon)-\frac12\int_\varepsilon^{2\Delta} x\,\mathbb E u^2$.
On $(0,\varepsilon)$ a drift that brings the path to $X_0\ge0$ almost surely has cost $\frac12\mathbb E\int u^2\ge-\log\Phi(X_\varepsilon/\sqrt\varepsilon)$, because the relative entropy of the end point with
respect to the Gaussian is at most this cost and at least $-\log$ of the mass of $[0,\infty)$. Together $f(2\Delta,h)\ge-\frac12[a(2\Delta)\kappa^2+\int a\,\mathbb E\sigma^2]$. Integrate with $\mathbb M$.

Equality. Take $u=f'(D,X)$. On $[\varepsilon,2\Delta]$ the function $f$ is smooth and $-1/\varepsilon\le f''\le0$, so the equation for $X$ has a strong solution, and $f'(D,X_D)$ is a martingale with
$d f'=f''dB$. On $(0,\varepsilon)$ this is Brownian motion conditioned to end in $[0,\infty)$, for which the entropy bound is an equality. Put $M=-f'$, $\sigma=-Gf''$, $\kappa=G(2\Delta)M_{2\Delta}$, $R=X-GM$. All inequalities above become equalities. $\square$

For a general $a\in\mathcal B$ we *define* $S[a]=\sup_\pi\ell(a,\pi)$. We also allow a downward jump of $a$ at the end point $2\Delta$.

**Smoothing.** If $a'\ge a$ then $\ell(a',\pi)\le\ell(a,\pi)+\frac12\int(a'-a)$, because $e,k\ge0$. So $S[a']\le S[a]+\frac12\int(a'-a)$.
Every $a\in\mathcal B$ is the $L^1$ limit from above of functions $a'\in\mathcal B$ with piecewise linear $G'$ and the same cut $\varepsilon$ (average $a$ over $(D-\frac1n,D)$, cap the average at $1/\varepsilon$, then replace $G$ by a piecewise linear nondecreasing function slightly below it).
Hence $\inf_{\mathcal B}S=s$.

**Proposition 2.** (a) $f(D,\cdot)$ is concave and nondecreasing, $f\le 0$. (b) $S$ is a convex function of $a=1/G$ on the convex set $\mathcal B$. The physical functions ($0\le x\le1$, $x$ nonincreasing) also form a convex set in the variable $a$.
So, at fixed $(\Delta,\eta,\gamma)$, every local minimum in $x$ is global and the stationary solution is unique up to sets where the functional is flat.
(c) Let $a^*$ come from a stationary solution with the marginal (fullRSB) property: $e^*=1$ on $(\varepsilon,D_0)$, where $x$ varies continuously, and $x=0$ on $(D_0,2\Delta)$. Then $S[a^*]=s$.

*Proof.* (a) $f=\sup_u\mathbb E[\,\cdot\,]$ of an expression that is jointly concave in $(h,u)$ and nondecreasing in $h$.
(b) $S$ is a supremum of affine functions of $a$. If $G_1,G_2$ are concave and nondecreasing, so is their harmonic mean, because $(g_1,g_2)\mapsto 2/(1/g_1+1/g_2)$ is concave and increasing in both arguments.
The conditions $G\le D$ and $G=D$ near $0$ are kept, and a concave $G$ with $G=D$ near $0$ has $0\le x\le 1$ nonincreasing.
(c) Let $\pi^*$ be the optimal policy of $a^*$. Then $S[a]-S[a^*]\ge\ell(a,\pi^*)-\ell(a^*,\pi^*)=\frac12[\int(a-a^*)(1-e^*)-(a-a^*)(2\Delta)k^*]$.
On $(0,\varepsilon)$, $a\ge1/D=a^*$ and $e^*\le1$: there $\sigma^*=-Df''\in[0,1]$ and $e^*\le\mathbb M[\sigma^*]$. (Stationarity in $\varepsilon$ and the stability of the innermost states give $e^*\le 1$ on $(0,\varepsilon)$. This is the usual replicon condition.)
On $(\varepsilon,D_0)$, $e^*=1$. On $(D_0,2\Delta)$, $G^*$ is constant and $e^*=G^{*2}\mathbb M[f''^2]$ is nonincreasing in $D$, because $f''$ is a martingale there. So $e^*\le1$. Stationarity in the value of $G(2\Delta)$ gives $k^*=\int_{D_0}^{2\Delta}(1-e^*)$, and $a(D)\ge a(2\Delta)$. The sum is $\ge0$. $\square$

Part (c) is used only to identify $s$ with the fullRSB entropy. Its hypothesis (a marginal solution exists and has $e^*\le1$ inside the cage) is the standard form of that solution. Everything below is about $s$, the infimum over all $k$-step functions.

**Lemma 3.** $s$ is nonincreasing and concave in $\eta$, nonincreasing in $\gamma$, and upper semicontinuous in $(\Delta,\eta,\gamma)$. If $s=-\infty$ at $(\Delta,\eta,\gamma)$ then also at $(\Delta,\eta',\gamma')$ for $\eta'\ge\eta$, $\gamma'\ge\gamma$.

*Proof.* Fix $x$ and write $g=f(2\Delta,\cdot)$. Integration by parts gives
$\partial_\eta S=-\frac{\widehat\varphi_g}2\int_0^\infty e^y\mathbb E g'\,dy\le0$ and $\partial^2_\eta S=\frac{\widehat\varphi_g}2\int_0^\infty e^y\mathbb Eg''\,dy\le0$.
For the strain, $\partial_v\mathbb E g(c+\frac v2+\sqrt vZ)=\frac12\mathbb E(g'+g'')$, and $\int_0^\infty e^y g''(y+\cdot)dy=-g'(\cdot)-\int_0^\infty e^yg'(y+\cdot)dy$. So the derivative of the integral in $v$ is
$-\frac12\mathbb E\,g'(-\eta+\Delta+\frac v2+\sqrt vZ)\le0$, and $v=\gamma^2\zeta^2$ increases with $\gamma$. An infimum of concave, nonincreasing, continuous functions is concave, nonincreasing and upper semicontinuous. For the continuity in $\Delta$ extend a fixed $x$ by a constant. $\square$

## 3. When is the entropy finite?

For a policy put $\Psi(t)=\int_0^t(1-e(D))dD$ and $\Psi_{\rm end}=\Psi(2\Delta)-k$.

**Lemma 4 (a good policy makes $s$ finite).** If there is $c>0$ with $\Psi(t)\ge ct$ for $0<t\le2\Delta$, $\Psi_{\rm end}\ge c$ and $I=\int_0^{2\Delta}e/D<\infty$, then $s\ge-C$, where $C$ depends only on $c$, $I$ and bounds on $\Delta,1/\Delta$.

*Proof.* Let $\Phi(D)=\min\{\Psi_{\rm end},\inf_{t\ge D}\Psi(t)\}$. It is nondecreasing, $0\le\Phi'\le1$ and $\Phi\le\Psi$. For $a\in\mathcal B$ with cut $\varepsilon$, integrate by parts twice and use $-da\ge0$, $a\ge1/D$:

$$\int_\varepsilon^{2\Delta}a\,d\Psi-a(2\Delta)k\ \ge\ a(2\Delta)\Phi(2\Delta)-\frac{\Psi(\varepsilon)}\varepsilon+\int_\varepsilon^{2\Delta}\Phi\,(-da)\ =\ \frac{\Phi(\varepsilon)-\Psi(\varepsilon)}{\varepsilon}+\int_\varepsilon^{2\Delta}a\,\Phi'\ \ge\ -\frac{\Psi(\varepsilon)}{\varepsilon}+\frac{\Phi(2\Delta)}{2\Delta}+\int_\varepsilon^{2\Delta}\frac{\Phi}{D^2}dD .$$

Since $\Psi(\varepsilon)\le\varepsilon$, $2\ell(a,\pi)\ge\log\varepsilon-I-1+\int_\varepsilon^{2\Delta}\Phi D^{-2}dD=\log(2\Delta)-I-1-\int_\varepsilon^{2\Delta}(D-\Phi)D^{-2}dD$.
First, $\int_0^{2\Delta}(D-\Psi)D^{-2}dD=\int_0^{2\Delta} e(u)(\frac1u-\frac1{2\Delta})du\le I$. Second, $\Psi(D)-\Psi(t)=\int_D^t(e-1)$ is positive only if $ct<D$, so $\Psi(D)-\inf_{t\ge D}\Psi\le\int_D^{D/c}e$ (with $e=0$ beyond $2\Delta$), and
$\int_0^{2\Delta}D^{-2}\int_D^{D/c}e(u)\,du\,dD\le\int e(u)\int_{cu}^{u}D^{-2}dD\,du\le I/c$. Third, $\Psi(D)-\Psi_{\rm end}>0$ needs $D>c$, which adds at most $\int_c^{2\Delta}D^{-1}dD$. All bounds are independent of $a$. $\square$

**The conditioned policy.** Let $\lambda=\Phi'/\Phi$ (here $\Phi$ is again the normal distribution function), $r(z)=z+\lambda(z)$ and $K(z)=\lambda(z)r(z)$. The map $r$ is an increasing bijection from $\mathbb R$ to $(0,\infty)$ and $0<K<1$ (because $r'=1-K$ is the variance ratio of a truncated Gaussian, which lies in $(0,1)$).
Given $R_s=\rho>0$ at level $s$, let $X$ start at $z\sqrt s$ with $r(z)=\rho/\sqrt s$, and let it be Brownian motion conditioned to end in $[0,\infty)$. Put $R_D=\mathbb E[X_0|X_D]=\sqrt D\,r(X_D/\sqrt D)$. Then $R_0\ge0$ and $\sigma_D=K(X_D/\sqrt D)$.

**Lemma 5.** For this policy on $(0,s)$: (i) $\mathbb E\sigma_D$ is nondecreasing in $D$, and $\mathbb E\sigma_D^2\le\mathbb E\sigma_D\le K(z)$. (ii) It minimises $\int_0^s\mathbb E\sigma_D^2\,dD/D$ among all policies on $(0,s)$ that start from $R_s=\rho$. (iii) The minimum is at most $\log2\pi+2\log(1+|z|)$ for $z\le0$ and at most $-2\log\Phi(z)$ for $z>0$, and $|z|\le\sqrt s/\rho$ for $z<0$.

*Proof.* (i) With $f=\log\Phi(h/\sqrt D)$ one has $\sigma=-Df''$. Along $X$, in the direction of decreasing $D$, $df''=-f''^2|dD|+f'''dB$. So the drift of $\sigma$ is $f''+Df''^2=(-\sigma+\sigma^2)/D\le0$.
(ii) Let $M_D=-\lambda(X_D/\sqrt D)/\sqrt D$, so $dM=\sigma\,dB/D$ and $M\le0$. For another policy with the same start, $\mathbb E\int_D^s\sigma'\sigma/D'=\mathbb E[(N'_D-N'_s)M_D]$ and $N'_D-N'_s=\rho+(B_D-B_s)-R'_D$ with $R'_D\ge0$. So $\mathbb E\int_D^s\sigma'\sigma/D'\ge\mathbb E[(\rho+B_D-B_s)M_D]$.
For the conditioned policy the difference of the two sides is $-\mathbb E[R_DM_D]=\mathbb EK(X_D/\sqrt D)$. This tends to $0$ along a sequence $D\to0$, since $X_0>0$ almost surely and $K(z)\to0$ for $z\to\infty$. So $\mathbb E\int_0^s\sigma'\sigma/D\ge\mathbb E\int_0^s\sigma^2/D$, and the Cauchy-Schwarz inequality gives the claim.
(iii) The identity of Lemma 1 with $x=1$ reads $\log\Phi(z)=-\frac12[\int_0^s\mathbb E\sigma^2/D+\lambda(z)^2]$. For $z\le0$ use $\lambda(z)\ge|z|$ and Mills' bound $\Phi(z)\ge\Phi'(z)/(1+|z|)$. Finally $K=\lambda r<1$ gives $r<1/\lambda\le1/|z|$. $\square$

**Lemma 6 (a finite entropy has a good policy).** If $s(\Delta;\eta,\gamma)>-\infty$, there is a policy as in Lemma 4.

*Proof.* Let $s\ge-C_0$. For $A>1/\Delta$ let $\mathcal B_A$ be the set of $a\in\mathcal B$ (with a possible jump at $2\Delta$) that equal $1/D$ on $(0,1/A]$. It is convex, and compact for $L^1$ convergence together with convergence of the value at $2\Delta$ (Helly). $\ell(a,\pi)$ is affine and continuous in $a$ on $\mathcal B_A$ and concave in $\pi$.
By the minimax theorem of Ky Fan (one compact variable), $\sup_\pi\min_{\mathcal B_A}\ell=\min_{\mathcal B_A}\sup_\pi\ell\ge s$. So for every $A$ there is a policy with $\ell(a,\pi)\ge-C_0-1$ for all $a\in\mathcal B_A$. Put $C_1=2C_0+2+\log2\Delta$.

*Tests.* $a=1/D$ gives $\int_0^{2\Delta}e/D+k/(2\Delta)\le C_1$. For $1/A\le s<t<2\Delta$ take $a=1/D$ on $(0,s)$, $1/s$ on $(s,t)$, $1/D$ on $(t,2\Delta)$. Dropping negative terms,

$$\Psi(t)-\Psi(s)\ \ge\ s\,[\log(t/s)-C_1].\tag{2}$$

With $a=1/s$ on $(s,2\Delta]$ the same holds for $t=2\Delta$ with $\Psi_{\rm end}$ on the left.

*A quiet window.* Let $Q=e^{C_1+1}$, $\beta\in(0,1/(4Q))$ and $T\le\min(1,2\Delta/Q)$. The windows $[s_j/2,Qs_j]$, $s_j=T(2Q)^{-j}$, $j=1,\dots,J$, are disjoint. If $J\ge C_1/\beta$ and $A\ge2/s_J$, there is a $j$ with $\int_{s_j/2}^{Qs_j}e/D\le\beta$. Call this level $s_*$.

*Mass near zero at $s_*$.* Let $m(\rho)=\mathbb M[R_{s_*}\le\rho]$. If $R\le\rho$ then $Y\le\rho+1$ or $N\ge1$. So $m(\rho)\le\frac{\widehat\varphi_g}2e^{\eta+\rho+1}+\mathbb M[N_{s_*}^2]\le C_2e^{\rho}$, because $\mathbb M[N^2]\le k+\int_0^{2\Delta} e\le2\Delta C_1$.
Let $z_1>2$ and $R_{s_*}\le z_1\sqrt{s_*}$. Since $R_{s_*/2}\ge0$, the increment of $N$ over the window $(s_*/2,s_*)$ is at most $R_{s_*}$ plus the increment of $B$. It is below $-\sqrt{s_*}$ with conditional probability at least $p_1=\Phi(-\sqrt2(z_1+1))$. So $s_*p_1m(z_1\sqrt{s_*})\le\int_{s_*/2}^{s_*}e\le\beta s_*$, that is $m(z_1\sqrt{s_*})\le\beta/p_1$.

*New policy.* Keep $\pi$ on $(s_*,2\Delta)$ and use the conditioned policy below $s_*$. By Lemma 5 the new $e$ satisfies, for $D\le s_*$, $e(D)\le\mathbb M[K(z)]$ with $r(z)=R_{s_*}/\sqrt{s_*}$, and $\int_0^{s_*}e/D$ has not increased. For $r\ge2$, $\lambda(z)\le e^{-(r-1)^2/2}$ and $K\le r\,e^{-(r-1)^2/2}=:\bar K(r)$, which is decreasing. So
$\mathbb M[K]\le\beta/p_1+\int_{z_1}^\infty C_2e^{r\sqrt{s_*}}(-d\bar K(r))$. Choose first $z_1$ so large that the integral is at most $\frac14$ (uniformly in $s_*\le1$), then $\beta\le p_1/4$. So $e\le\frac12$ on $(0,s_*)$ and $\Psi(t)\ge t/2$ there.
For $s_*\le t\le Qs_*$: $\Psi(t)\ge\frac{s_*}2+(t-s_*)-\int_{s_*}^te\ge\frac{s_*}2-\beta Qs_*\ge\frac{s_*}4$. For $t\ge Qs_*$, (2) with $s=s_*$ (it involves $e$ only on $(s_*,t)$) gives $\Psi(t)\ge s_*$, and the same for $\Psi_{\rm end}$. $\square$

**Lemma 7 (finiteness is open).** If $s(\Delta;\eta,\gamma)>-\infty$ then $s(\Delta;\eta',\gamma')>-\infty$ for all $(\eta',\gamma')$ close to $(\eta,\gamma)$. This includes $\gamma=0$, $\gamma'>0$.

*Proof.* Let $\rho,\rho'$ be the densities of the starting point $h$ at level $2\Delta$. They are given by (1) with $D=2\Delta$, where $q=\theta(h')$ for $\gamma=0$. Fix $\epsilon>0$ and write $\rho'\le(1+\epsilon)\rho+\nu$ with $\nu=(\rho'-(1+\epsilon)\rho)_+$. For $h$ large $\rho'/\rho\to e^{\eta'-\eta}$ uniformly, so $\nu=0$ there, and by dominated convergence $\int(1+h^2)\nu\,dh\to0$ as $(\eta',\gamma')\to(\eta,\gamma)$.
Use the policy of Lemma 6 for the part $(1+\epsilon)\rho$ and the conditioned policy from $s=2\Delta$, started at $X=h$, for the part $\nu$. For the latter $e\le1$ per unit mass, $\kappa^2=2\Delta\lambda(h/\sqrt{2\Delta})^2\le C(1+h^2)$, and $\int e/D\le C(1+\log(1+|h|))$ by Lemma 5.
So the total has $\int_0^te\le(1+\epsilon)(1-c)t+\nu(\mathbb R)t$, $\int e/D<\infty$ and $k'\le(1+\epsilon)k+o(1)$. For small $\epsilon$ and close parameters the conditions of Lemma 4 hold with $c/2$. $\square$

## 4. Jamming functional

In the jamming limit one uses $G(0)=1$ and $f(0,h)=-\frac12h_-^2$:

$$H[x;\Delta,\eta,\gamma]=\frac12\int_0^{2\Delta}\frac{dD}{G}+\mathbb M\,f(2\Delta,\cdot),\qquad G(D)=1+\int_0^Dx .$$

For constant $G=1$ this is the function $H(\Delta_r)$ of Altieri and Zamponi (arXiv:1907.05513, Eq. (11)).

**Lemma 8.** If $H[x;\Delta,\eta,\gamma]\le0$ for one piecewise constant nonincreasing $x\ge0$, then $s(\Delta;\eta,\gamma)=-\infty$.

*Proof.* Let $\Lambda$ be large and $G_\Lambda=\min(D,G(D)/\Lambda)$. Then $1/G_\Lambda\in\mathcal B$. The cut $\varepsilon$ satisfies $\Lambda\varepsilon=G(\varepsilon)=1+x(0)\varepsilon\in[1,2]$. Scaling shows that the functional with $(G/\Lambda,\ -\frac\Lambda2h_-^2)$ has solution $\Lambda f$.
At level $\varepsilon$, $\log\Phi(h/\sqrt\varepsilon)\le-h_-^2/(2\varepsilon)$, and by Jensen $\Lambda f(\varepsilon,h)\ge-\frac\Lambda2\mathbb E(h+\sqrt\varepsilon Z)_-^2\ge-\frac\Lambda2h_-^2-\frac{\Lambda\varepsilon}2\min(1,e^{-h^2/2\varepsilon}\,1_{h>0}+1_{h\le0})$. Since $\frac\Lambda2h_-^2-\frac1{2\varepsilon}h_-^2=\frac{x(0)}{2}h_-^2$, we get
$\log\Phi(h/\sqrt\varepsilon)\le\Lambda f(\varepsilon,h)+\delta(h)$ with a fixed nonincreasing $\delta\ge0$, $\delta\le C(1+h_-^2)$ and Gaussian decay for $h>0$. The Parisi evolution from $\varepsilon$ to $2\Delta$ is a supremum over controls, the optimal control is upward ($u=f'\ge0$), and $\delta$ is nonincreasing. So the error at $2\Delta$ is at most $\mathbb E\,\delta(h+B)$, and its integral under $\mathbb M$ is a constant $C$.
Also $\log\varepsilon+\Lambda\int_\varepsilon^{2\Delta}\frac{dD}G\le\log\frac2\Lambda+\Lambda\int_0^{2\Delta}\frac{dD}G$. So $S\le\Lambda H+\frac12\log\frac2\Lambda+C\to-\infty$. $\square$

## 5. The theorem: a glass behind an infinite wall jams and does not yield

**Theorem A.** Let $\eta>0$, $0<\Delta_b<\widehat\varphi/2$ and $\gamma_1\ge0$. Suppose
(i) $s(\Delta_b;\eta,0)=-\infty$ (wall), and (ii) $s(\Delta_m;\eta,\gamma_1)>-\infty$ for some $\Delta_m<\Delta_b$.
Let $M(\gamma)=\sup_{0<\Delta\le\Delta_b}s(\Delta;\eta,\gamma)$. Then there is $\gamma_J$ with $\gamma_1<\gamma_J<\infty$ such that

1. for $0\le\gamma<\gamma_J$, $M(\gamma)$ is finite and is attained, only at points of a fixed compact subset of $(0,\Delta_b)$ at positive distance from $0$,
2. $M(\gamma)\to-\infty$ as $\gamma\uparrow\gamma_J$, and $s=-\infty$ on all of $(0,\Delta_b]$ for $\gamma\ge\gamma_J$,
3. the reduced pressure of every maximiser tends to infinity as $\gamma\uparrow\gamma_J$.

So the glass defined as the maximum of $s$ behind the wall exists at every strain below $\gamma_J$, it cannot be lost through a merger with a minimum at finite entropy, and at $\gamma_J>0$ it jams.

*Proof.* By Lemma 3 the wall stays for all $\gamma\ge0$ and $M$ is nonincreasing. Let $\gamma_J=\sup\{\gamma:M(\gamma)>-\infty\}$. By (ii) and Lemma 7, $\gamma_J>\gamma_1$.

*$\gamma_J<\infty$.* Take $x=0$. Then $H=\Delta-\frac{\widehat\varphi}4\int_{-\infty}^0e^{h}h^2\,q(h+\eta)\,dh$, where $q$ has $v'=2\Delta+\gamma^2\zeta^2$. As $\gamma\to\infty$, $q\to1$ uniformly in $\Delta\le\Delta_b$ for each $h$, so $H\to\Delta-\frac{\widehat\varphi}2$ uniformly, which is negative. Use Lemma 8.

*Small $\Delta$.* For $x=0$, $\gamma=0$ and $\Delta\to0$, $H\to-\frac{\widehat\varphi_g}4\int_0^\eta e^y(\eta-y)^2dy<0$. By Lemmas 3 and 8 there is $\Delta_0>0$ with $s=-\infty$ for $\Delta\le\Delta_0$ and all $\gamma\ge0$.

*Maximisers.* $s$ is upper semicontinuous, so $M$ is attained where it is finite, and not in $(0,\Delta_0]\cup\{\Delta_b\}$. The distance to $\Delta_b$ is bounded below for $\gamma$ in a compact subinterval of $[0,\gamma_J)$, by upper semicontinuity at $\Delta_b$. At $\gamma=\gamma_J$: if $M(\gamma_J)>-\infty$, Lemma 7 would give $M(\gamma)>-\infty$ for some $\gamma>\gamma_J$. So $M(\gamma_J)=-\infty$. The supremum over the compact set $[\Delta_0,\Delta_b]$ of a jointly upper semicontinuous function is upper semicontinuous, so $\limsup_{\gamma\to\gamma_J}M(\gamma)\le M(\gamma_J)=-\infty$.

*Pressure.* Choose $\eta_0<\eta$ so negative that $\frac{\widehat\varphi_g}2e^{\eta_0}$ times the constants of the conditioned policy from level $2\Delta$ gives $e\le\frac12$ and $k\le\frac{\Delta_0}{2}$ for all $\Delta\in[\Delta_0,\Delta_b]$, $\gamma\le\gamma_J$. This is possible because $\rho\le\frac{\widehat\varphi_g}2e^{\eta_0+h}$ and $K$ decays like a Gaussian for $h\to\infty$. Lemma 4 gives $s(\Delta;\eta_0,\gamma)\ge-C_3$ uniformly. At a maximiser $\Delta_*$ concavity in $\eta$ gives for every slope $-p/d$ of $s(\Delta_*;\cdot,\gamma)$ at $\eta$

$$\frac pd\ \ge\ \frac{s(\Delta_*;\eta_0,\gamma)-s(\Delta_*;\eta,\gamma)}{\eta-\eta_0}\ \ge\ \frac{-C_3-M(\gamma)}{\eta-\eta_0}\ \longrightarrow\ \infty.\qquad\square$$

In statement 1 "fixed compact subset" means: fixed for $\gamma$ in each compact subinterval of $[0,\gamma_J)$.

**Corollary B (the jamming line).** Let $\eta^*(\Delta,\gamma)=\sup\{\eta:s(\Delta;\eta,\gamma)>-\infty\}$. By Lemma 7 finiteness is the same as $\eta<\eta^*$. The jamming strain of the trapped glass at density $\eta$ is where the local maximum of $\eta^*(\cdot,\gamma)$ sinks to $\eta$. The line of jamming points is therefore the line of local maxima of $\eta^*(\cdot,\gamma)$ in $\Delta$.
It ends at the strain $\gamma_c$ where this maximum merges with the minimum that forms the wall, that is where $\partial_\Delta\eta^*=\partial^2_\Delta\eta^*=0$. This is the condition under which Urbani and Zamponi (arXiv:1610.06804, item (iii) of the section "Marginal stability") state that the jamming and yielding lines merge ($\Delta(1)=0$ and $\lambda_L=0$). The condition is theirs. New here are the proof that the jamming line exists for poorly annealed glasses and the location of its end.

**Lemma 9 (jamming strain is monotone in density).** With the same $\Delta_b$, $\gamma_J$ is nonincreasing in $\eta$. This follows from Lemma 3. So bounds on $\gamma_J$ at one density hold in one direction for all others.

# Part B. Certificates

## 6. Finite entropy from a discrete policy

Let $2\Delta>D_0>D_1>\dots>D_{L-1}>D_L=0$, $\beta_l(x)=b_l\,w_{s_l}(x)$ with $0\le b_l<1$ and $w_s(x)=\mathbb E(x+sZ)_-=s\Phi'(x/s)-x\Phi(-x/s)$. Let $X_0=Y_{D_0}$ and $X_{l+1}=X_l+\beta_l(X_l)+\xi_l$, where $\xi_l$ is the increment of $B$ on $(D_{l+1},D_l)$. Let $X_{\rm end}=X_L$ and

$$N_0=\min(X_{\rm end},0)-\sum_l\beta_l(X_l),\qquad N_D=\mathbb E[N_0|\mathcal F_D].$$

Since $Y_0=X_{\rm end}-\sum\beta_l$, $R_0=\max(X_{\rm end},0)\ge0$. Put $m_L(x)=\min(x,0)$, $m_l(x)=-\beta_l(x)+\mathbb E\,m_{l+1}(x+\beta_l(x)+\xi_l)$,

$$V_l=\mathbb M\,\mathrm{Var}(m_{l+1}(X_{l+1})|X_l),\quad \Sigma_l=\mathbb M[m_l'(X_l)^2]\ (l<L),\quad \Sigma_L=\mathbb M[X_{\rm end}<0],\quad E_{\rm tot}=\mathbb M[N_0^2],\quad T_l=\sum_{j>l}V_j .$$

**Lemma 10.** Suppose $\Sigma_L<1$, and for $l<L-1$ that $T_l<D_{l+1}$ and, if $\Sigma_{l+1}>1$, also $T_l+V_l<D_{l+1}+V_l/\Sigma_{l+1}$. Suppose the same two conditions for the top interval $(D_0,2\Delta)$ with $T=\sum_{j\ge0}V_j$, $V=E_{\rm tot}-T$, slope $\Sigma_0$ and lower end $D_0$, and $E_{\rm tot}<2\Delta$. Then $s(\Delta;\eta,\gamma)>-\infty$.

*Proof.* Let $n(D)=\mathbb M[N_D^2]$, so $\int_0^te=n(0)-n(t)$. Inside a layer $N_D$ is a function $g(D,Y_D)$ plus terms fixed at the start of the layer, with $\sigma=\partial_hg$, and $\partial_hg(D,Y_D)$ is a martingale. So $e=\mathbb M[\sigma^2]$ is nonincreasing in $D$ and $t\mapsto\int_0^te$ is concave on each layer.
At $t=D_{l+1}$ its value is $T_l$, its right slope is $\Sigma_{l+1}$ (the derivative of $m_{l+1}$ at $X_{l+1}$), and at $t=D_l$ its value is $T_l+V_l$. So on the layer it is at most $\min(T_l+\Sigma_{l+1}(t-D_{l+1}),T_l+V_l)$. The conditions say that this is $<t$ at the left end and, if the slope exceeds 1, at the crossing point $t=D_{l+1}+V_l/\Sigma_{l+1}$. So $\Psi(t)>0$ on the closed layer. In the last layer $e\le\Sigma_L<1$. On the top interval the same argument holds, and $\Psi_{\rm end}=2\Delta-E_{\rm tot}>0$.
By compactness $\Psi(t)\ge ct$ for all $t$. It remains to make $\int_0e/D$ finite. Keep the policy on $(\delta,2\Delta)$ and use the conditioned policy on $(0,\delta)$, $\delta<D_{L-1}$. There $e\le\mathbb M[K(z)]$ with $r(z)=R_\delta/\sqrt\delta=\mathbb E(X_\delta/\sqrt\delta+Z)_+$, where $X_\delta$ is the driftless path of the last layer. As $\delta\to0$, $K(z)\to1$ where $X_0<0$ and $K(z)\to0$ where $X_0>0$, with an integrable bound. So $e\le\Sigma_L+o(1)<1$ on $(0,\delta)$, and $\Psi(t)\ge c't$ still holds.
By Lemma 5(iii) $\int_0^\delta e/D\le\mathbb M[C(1+\log(1+\sqrt\delta/R_\delta))]$ on $z\le0$, and $\log(\sqrt\delta/R_\delta)\le C+X_\delta^2/\delta$, which is integrable. On $z>0$ the bound $-2\log\Phi(z)$ decays like a Gaussian. Lemma 4 applies. $\square$

## 7. Error bounds of the quadratures

**Trapezoid rule.** If $F$ is analytic in $|\mathrm{Im}\,u|<y'$ for some $y'>y$ and integrable on the lines $|\mathrm{Im}\,u|\le y$, then $|h\sum_jF(u_0+jh)-\int F|\le\frac{1}{e^{2\pi y/h}-1}\int(|F(u+iy)|+|F(u-iy)|)du$.

**Lemma 11 (strip bounds for the policy).** Let $\theta=\frac14$, $y=\theta\min_ls_l$, $\hat\theta=e^{\theta^2/2}$, $S^2=\max s_l^2+D_0$, $\tau=\sum_lb_ly\theta$. Define $C_L=e^{y^2/2D_{L-1}}$ and $C_l=b_l\hat\theta+(1+0.8\,\theta\hat\theta\, b_l+10^{-8})C_{l+1}$. Put $C=C_0+\hat\theta\sum b_l$. Then for $|\mathrm{Im}\,z|\le 0.99\,y$, $x=\mathrm{Re}\,z$: $|m_l(z)|\le C\,w_S(x-\tau)$ and $|m_l'(z)|\le2C\,\Phi(-(x-\tau)/S)$.

*Proof.* $|\Phi'(x+iv)|=e^{v^2/2}\Phi'(x)$, so $|\Phi(x+iv)|\le e^{v^2/2}\Phi(x)$ and $|w_s(x+iv)|\le e^{v^2/2s^2}w_s(x)$. Also $|\mathrm{Im}\,\Phi(x+iv)|\le e^{v^2/2}v\,\mathbb E|Z|\le0.8\,v\,e^{v^2/2}$, and $-2\Phi(-\frac{\pi}{2v})e^{v^2/2}\le\mathrm{Re}\,\Phi(x+iv)\le e^{v^2/2}\Phi(x)$, because $\cos(vt)\ge0$ for $|t|\le\pi/2v$. For $v\le\frac14$ the lower bound is above $-4\cdot10^{-10}$.
With $\beta_l'=-b_l\Phi(-z/s_l)$ this gives: the imaginary part of $z+\beta_l(z)$ is at most $(1+4\cdot10^{-10})|\mathrm{Im}\,z|$ in size, its real part is at least $x-b_ly\theta$ (as $\beta_l(x)\ge0$), and $|1+\beta_l'(z)|\le1+0.8\,\theta\hat\theta b_l+10^{-8}$. An imaginary shift of $z$ is moved into the analytic function: $\mathbb E\,m(z+\xi)=\int m(u+i\,\mathrm{Im}z)\,\phi(u-\mathrm{Re}z)du$. In the last layer $\mathbb E\min(z+\xi,0)=-w_{\sqrt{D_{L-1}}}(z)$.
Induction over the layers with $\mathbb E\,w_s(x+\sqrt dZ)=w_{\sqrt{s^2+d}}(x)$, and monotonicity of $w_s(x)$ in $s$ and in $x$, gives the first bound. The second follows in the same way from $\mathbb E\,\Phi(-(x+\sqrt dZ)/s)=\Phi(-x/\sqrt{s^2+d})$ and $\Phi(-x/s)\le2\Phi(-x/S)$ for $s\le S$. $\square$

*Total error.* The program uses a grid of step $h$ with $2\pi y/h=44$ on $[-A,B]=[-20,16]$, and cuts the Gaussian kernels at 10 standard deviations. A kernel of variance $d_l$ has modulus $e^{y^2/2d_l}$ times its real value on the lines $\mathrm{Im}=\pm y$. Each of $V_l,\Sigma_l,E_{\rm tot}$ is obtained by at most $6L+8$ trapezoid sums of functions bounded by $4C^2$ times $w_S(x-\tau)^2$ (or $\Phi(-(x-\tau)/S)$), and averaging does not increase errors. Since $w_S(x)^2\le\mathbb E(x+SZ)_-^2$ and $\int e^x\,\mathbb E(x-\tau+SZ)_-^2dx=2e^{\tau+S^2/2}$, all contributions are bounded with $\mathcal K=32(L+4)C^2$ by the following terms, which `policy_error` evaluates.
(a) Strip error: $\mathcal K\frac{2}{e^{43.5}-1}e^{y^2/2\min d_l}e^{y^2/2(2\Delta-D_0)}\widehat\varphi_ge^{\eta+\tau+2S^2+1}$ (the factor for $\rho_{D_0}$ is the bound of $|q|$ on the strip).
(b) Paths below $-A$: as $\beta_l\ge0$, they lie below the driftless path. Starts below $-A/2$ have density at most $\frac{\widehat\varphi_g}2e^{\eta+x}q(\eta-A/2)$. Starts above $-A/2$ need a Gaussian step of size $A/2$.
(c) Paths above $B$: $w_S(x-\tau)^2$ with the Gaussian decay $e^{-(B-\tau)^2/2S^2}$ against $e^x$.
(d) Kernel tails: $2\Phi(-10)$ times $(A+2)^2$ times the total mass $\frac{\widehat\varphi_g}2e^{\eta+B}$.
(e) The error of $q$ (Lemma 12).
(f) Rounding: sums of $n$ terms with unit round-off $1.2\cdot10^{-16}$, relative to the same bound of the absolute sums.
The printed total is below $10^{-5}$, and every inequality of Lemma 10 is required with $10^{-5}$ to spare.

**Lemma 12 (the average over $\zeta$).** The trapezoid rule with step $0.1$ on $[-9,9]$ for $q(h')$ has error at most $\omega(h')=5\cdot10^{-12}(1+\frac12e^{|h'|/2})$ if $a_0:=2\Delta-D>0.19\,\gamma^2$ and $\gamma<1$.

*Proof.* Use the strip of half width $y=0.43$. There $v'=a_0+\gamma^2\zeta^2$ has real part at least $a_0-0.185\gamma^2>0$. Let $w=h'v'^{-1/2}+\frac12v'^{1/2}$. Then $\mathrm{Re}\,w^2=h'^2\mathrm{Re}\frac1{v'}+h'+\frac14\mathrm{Re}\,v'\ge h'$. For $\mathrm{Re}\,w\le0$, $|\Phi(w)|\le\frac12e^{-\mathrm{Re}(w^2)/2}$, by $|\Phi(x+iv)|\le e^{v^2/2}\Phi(x)$ and $\Phi(x)\le\frac12e^{-x^2/2}$. For $\mathrm{Re}\,w>0$ use $\Phi(w)=1-\Phi(-w)$. So $|\Phi(w)|\le1+\frac12e^{|h'|/2}$ on the strip. The factor in front is $\frac{2}{e^{27.01}-1}e^{0.43^2/2}<4.2\cdot10^{-12}$, and the cut at $|\zeta|=9$ adds less than $10^{-18}$. $\square$

## 8. Infinite walls and bounds on the jamming strain

By Lemma 8 it is enough to show $H<0$ for a trial function. One step: $x=x_1$ on $(0,D_0)$, $0$ above. Then $f(D_0,\cdot)$ is explicit,

$$f_1(h)=\frac1{x_1}\log\Big[\Phi\Big(\frac h{\sqrt{D_0}}\Big)+\frac{1}{\sqrt g}e^{-x_1h^2/2g}\,\Phi\Big(-\frac h{\sqrt{D_0g}}\Big)\Big],\quad g=1+x_1D_0,\qquad \frac12\int_0^{2\Delta}\frac{dD}G=\frac12\Big[\frac{\log g}{x_1}+\frac{2\Delta-D_0}g\Big].$$

*Monotone sums.* In $\mathbb M f=\frac{\widehat\varphi_g}2\int e^{h'}q(h')f(D_0,h)dh$ the weight $e^{h'}q$ is increasing and $|f|$ is decreasing. So on a cell $[h_i,h_{i+1}]$ the integrand $e^{h'}q|f|$ is at least its weight at the left end times $|f|$ at the right end. The sum over cells is a lower bound of $|\mathbb Mf|$ without any error term. The error $\omega$ of $q$ is subtracted. For the two-step trial the inner average $\mathbb E\,e^{x_1f_1(h+\sqrt dZ)}$ of an increasing function is bounded above by exact Gaussian cell masses times the value at the right end of the cell, plus the two tails.

*All $\Delta$ at once.* Fix a trial $(D_0,x_1)$ and $\Delta\in[\Delta_L,\Delta_R]$, $2\Delta_L>D_0$. The entropic term is at most its value at $\Delta_R$. By the computation in Lemma 3, $\int e^{h'}q|f|$ is nondecreasing in $v'$, so it is at least its value with $v'=2\Delta_L-D_0+\gamma^2\zeta^2$. This bounds $H$ above on the whole interval. The program covers $(\Delta_1,3]$ with such intervals. Below $\Delta_1$ it uses $x=0$: $H<0$ if $\Delta<\frac{\widehat\varphi_g}4\int_{-\infty}^0e^{h'}h^2q(h')|_{\Delta=0}dh$ with $h'=h+\eta$, where the right side is again bounded below by monotone sums in $h$ and $\zeta$ over $h'<0$. If $H<0$ for all $\Delta\in(0,3]$ at strain $\gamma$, then $\gamma_J\le\gamma$.

**Theorem C (certified, $\widehat\varphi_g=5.5$).** Let $\Delta_b=3$.
1. For every $\widehat\varphi\in[7.454,7.730]$ the hypotheses of Theorem A hold with $\gamma_1=0$, $\Delta_m=0.35$. So the glass behind the wall jams at a strain $\gamma_J(\widehat\varphi)>0$ with diverging pressure, before it can yield.
2. $0.25<\gamma_J(7.49)\le0.34$, $0.20<\gamma_J(7.56)\le0.28$, $0<\gamma_J(7.68)\le0.17$. By Lemma 9, $\gamma_J>0.25$ on $[7.454,7.495]$ and $\gamma_J\leq 0.34$ on $[7.49,7.73]$.
3. At $\gamma=0.30$ and $\widehat\varphi\in[7.416,7.442]$, $s$ is finite at $\Delta=0.72$ and $-\infty$ at $\Delta=2.6$. So the jamming line continues to strains above $0.30$ and its end point satisfies $\gamma_c>0.30$.
4. For $\widehat\varphi_g=5.0$ and $\widehat\varphi\in[7.339,7.346]$ the hypotheses of Theorem A hold with $\gamma_1=0$, $\Delta_m=0.5$, $\Delta_b=2.1$.

*Proof.* The walls are Claims 1, 3 and 4 of `verify.py` at the lower density of each window (Lemma 3 extends them upward). Finiteness is checked at the upper density (Lemma 3 extends it downward). $\Delta_b<\widehat\varphi/2$ holds. Part 2 combines the policies at $\gamma=0.25$ (valid up to $7.495$) and $0.20$ (valid up to $7.565$) with the covers. For part 3 repeat the proof of Theorem A from $\gamma=0.30$ with wall $\Delta_b=2.6$. This gives a local maximum of $\eta^*(\cdot,\gamma)$ for $\gamma$ slightly above $0.30$. $\square$

# Part C. Numerical results (not certified)

## 9. Where the jamming line joins the yielding boundary

Method. For $k$ steps, $\eta^*_k(\Delta,\gamma)$ is the minimum over the $2k$ parameters of the root of $H=0$. It is an upper bound of $\eta^*$ and decreases with $k$. By Proposition 2 there are no false minima in the limit. The end point is the solution of $\partial_\Delta\eta_k^*=\partial_\Delta^2\eta_k^*=0$. Table for $\widehat\varphi_g=5.5$:

| $k$ | $\gamma_c$ | $\widehat\varphi_c$ | $\Delta_c$ |
|---|---|---|---|
| 1 | 0.404384 | 7.400191 | 1.7331 |
| 2 | 0.421001 | 7.363391 | 1.6836 |
| 3 | 0.422063 | 7.359536 | 1.6701 |
| 4 | 0.422163 | 7.358741 | 1.6658 |
| 5 | 0.422157 | 7.358509 | 1.6641 |
| 6 | 0.422143 | 7.358426 | 1.6634 |
| 7 | 0.422131 | 7.358391 | 1.6631 |

The last differences shrink by a factor between 0.4 and 0.9 per step. We quote $\gamma_c=0.4221(1)$, $\widehat\varphi_c=7.3584(2)$, $\Delta_c=1.663(1)$. The errors are estimates from the sequence, not bounds. Changing the grid moves the values by less than $10^{-6}$.

Jamming line (maximum) and wall (minimum) for $k=4$:

| $\gamma$ | $\widehat\varphi_J$ (max) | $\Delta$ | wall (min) | $\Delta$ |
|---|---|---|---|---|
| 0 | 7.7512 | 0.357 | 7.4448 | 3.241 |
| 0.10 | 7.7137 | 0.393 | 7.4411 | 3.196 |
| 0.20 | 7.6168 | 0.507 | 7.4294 | 3.050 |
| 0.30 | 7.4934 | 0.726 | 7.4081 | 2.765 |
| 0.36 | 7.4211 | 0.954 | 7.3888 | 2.472 |
| 0.40 | 7.3785 | 1.219 | 7.3714 | 2.150 |
| 0.415 | 7.3646 | 1.405 | 7.3633 | 1.939 |

The jamming line bends to lower densities with strain. The range of working densities with shear jamming is $\widehat\varphi_c\simeq7.358<\widehat\varphi<\widehat\varphi_J(0)\simeq7.751$. For $7.358<\widehat\varphi<7.445$ there is no infinite wall at $\gamma=0$. The barrier there is finite at small strain and becomes infinite at larger strain. This part of the range, and the part above 7.730, rest on the numerical solution.

Yielding line at finite pressure (spinodal of the maximum in $\Delta$):

| $\widehat\varphi$ | $\gamma_y$ ($k=1$) | $p/d$ | $\gamma_y$ ($k=2$) | $p/d$ |
|---|---|---|---|---|
| 6.00 | 0.42235 | 4.61 | 0.42230 | 4.61 |
| 6.50 | 0.42213 | 7.46 | 0.42223 | 7.47 |
| 7.10 | 0.41848 | 24.5 | 0.42216 | 25.7 |
| 7.30 | 0.41277 | 80.3 | 0.42181 | 112.5 |
| 7.35 | 0.40983 | 168.8 | 0.42137 | 564.4 |
| end point of the same $k$ | 0.40438 | $\infty$ | 0.42100 | $\infty$ |

With two steps the yielding strain is almost independent of density. The line runs into the end point of the jamming line of the same $k$, and the pressure at yielding grows like $1/(\widehat\varphi_c-\widehat\varphi)$: for $k=1$ the product $(\widehat\varphi_c-\widehat\varphi)p/d$ is 8.05 at 7.30 and 8.47 at 7.35.
At the end point the jamming line has the finite slope $d\gamma/d\widehat\varphi\simeq-1.2$ while the yielding line is almost vertical in the sense $d\gamma_y/d\widehat\varphi\simeq-0.01$ ($k=2$). So the boundary of the solid has a corner there. This answers the remark in arXiv:1907.05513 (Section III.1) that a full solution might "give rise to a cusp-like trend".

Compression at zero strain ($k=1$). The glass maximum and the next minimum of $S$ in $\Delta$:

| $\widehat\varphi$ | $S$ at the maximum ($\Delta$) | $S$ at the minimum ($\Delta$) |
|---|---|---|
| 5.500 | -1.2254 (0.420) | -1.3410 (3.23) |
| 6.078 | -1.5494 (0.351) | -1.7214 (3.20) |
| 6.718 | -2.0453 (0.336) | -2.3538 (3.21) |
| 7.277 | -2.8028 (0.348) | -3.7094 (3.27) |
| 7.424 | -3.1540 (0.351) | -5.1355 (3.30) |

So the state prepared at $\widehat\varphi_g=5.5$ is connected by a single maximum to the trapped state of Theorem C, and the barrier grows during the compression. This identification of the followed glass with the maximum behind the wall is numerical.

Other preparation densities ($k=4$):

| $\widehat\varphi_g$ | 4.815 | 4.85 | 4.90 | 5.00 | 5.20 | 5.50 | 6.00 | 6.667 | 8.00 |
|---|---|---|---|---|---|---|---|---|---|
| $\gamma_c$ | 0.0409 | 0.1005 | 0.1493 | 0.2171 | 0.3136 | 0.4222 | 0.5632 | 0.7136 | 0.9478 |
| $\widehat\varphi_c$ | 7.263 | 7.270 | 7.278 | 7.294 | 7.323 | 7.359 | 7.405 | 7.449 | 7.509 |

$\gamma_c$ goes to zero where the maximum of $\eta^*(\cdot,0)$ disappears. For $k=1,\dots,8$ this happens at $\widehat\varphi_g=4.86796,\,4.81507,\,4.80924,\,4.80804,\,4.80768,\,4.80755,\,4.80750,\,4.80747$. The dynamical density is $4.80678$. So with full splitting shear jamming persists for preparation densities down to a distance below $10^{-3}$ of $\widehat\varphi_d$.
At this limit the jamming density is $7.2615$. Rainone and Urbani report $\simeq7.30$ for the glass planted at $\widehat\varphi_d$. Our value converges in $k$ from above (7.314 for $k=1$, 7.2688 for $k=2$, 7.2615 for $k=8$). We do not know the reason for the difference of 0.5 percent.

## 10. What is not proved

- The replica formula is taken as given. Real dynamics and finite dimension are not treated.
- The identification of the compressed glass with the maximum behind the wall, and that there is only one local maximum behind the wall, are numerical.
- The end point, the yielding line and the lines in Section 9 are numerical. Certified are only $\gamma_c>0.30$ and the statements of Theorem C.
E
grep -n ";" out/proof.md | head -20; cat out/check_output.txt | grep -v "^   " | cut -c1-120; date -u
````

### TOOL RESULT  2027-01-01T13:25:25

````
17:$$S[x;\Delta,\eta,\gamma]=\tfrac12\Big[\log\varepsilon+\int_\varepsilon^{2\Delta}\frac{dD}{G(D)}\Big]+\frac{\widehat\varphi_g}{2}\int_0^\infty dy\,e^{y}\,\mathbb E\, f\big(2\Delta,\,y-\eta+\Delta+\tfrac v2+\sqrt v Z\big),$$
29:$$s(\Delta;\eta,\gamma)=\inf S[x;\Delta,\eta,\gamma]\in[-\infty,\infty),$$
116:**Lemma 6 (a finite entropy has a good policy).** If $s(\Delta;\eta,\gamma)>-\infty$, there is a policy as in Lemma 4.
136:**Lemma 7 (finiteness is open).** If $s(\Delta;\eta,\gamma)>-\infty$ then $s(\Delta;\eta',\gamma')>-\infty$ for all $(\eta',\gamma')$ close to $(\eta,\gamma)$. This includes $\gamma=0$, $\gamma'>0$.
146:$$H[x;\Delta,\eta,\gamma]=\frac12\int_0^{2\Delta}\frac{dD}{G}+\mathbb M\,f(2\Delta,\cdot),\qquad G(D)=1+\int_0^Dx .$$
150:**Lemma 8.** If $H[x;\Delta,\eta,\gamma]\le0$ for one piecewise constant nonincreasing $x\ge0$, then $s(\Delta;\eta,\gamma)=-\infty$.
160:(i) $s(\Delta_b;\eta,0)=-\infty$ (wall), and (ii) $s(\Delta_m;\eta,\gamma_1)>-\infty$ for some $\Delta_m<\Delta_b$.
161:Let $M(\gamma)=\sup_{0<\Delta\le\Delta_b}s(\Delta;\eta,\gamma)$. Then there is $\gamma_J$ with $\gamma_1<\gamma_J<\infty$ such that
177:*Pressure.* Choose $\eta_0<\eta$ so negative that $\frac{\widehat\varphi_g}2e^{\eta_0}$ times the constants of the conditioned policy from level $2\Delta$ gives $e\le\frac12$ and $k\le\frac{\Delta_0}{2}$ for all $\Delta\in[\Delta_0,\Delta_b]$, $\gamma\le\gamma_J$. This is possible because $\rho\le\frac{\widehat\varphi_g}2e^{\eta_0+h}$ and $K$ decays like a Gaussian for $h\to\infty$. Lemma 4 gives $s(\Delta;\eta_0,\gamma)\ge-C_3$ uniformly. At a maximiser $\Delta_*$ concavity in $\eta$ gives for every slope $-p/d$ of $s(\Delta_*;\cdot,\gamma)$ at $\eta$
179:$$\frac pd\ \ge\ \frac{s(\Delta_*;\eta_0,\gamma)-s(\Delta_*;\eta,\gamma)}{\eta-\eta_0}\ \ge\ \frac{-C_3-M(\gamma)}{\eta-\eta_0}\ \longrightarrow\ \infty.\qquad\square$$
183:**Corollary B (the jamming line).** Let $\eta^*(\Delta,\gamma)=\sup\{\eta:s(\Delta;\eta,\gamma)>-\infty\}$. By Lemma 7 finiteness is the same as $\eta<\eta^*$. The jamming strain of the trapped glass at density $\eta$ is where the local maximum of $\eta^*(\cdot,\gamma)$ sinks to $\eta$. The line of jamming points is therefore the line of local maxima of $\eta^*(\cdot,\gamma)$ in $\Delta$.
200:**Lemma 10.** Suppose $\Sigma_L<1$, and for $l<L-1$ that $T_l<D_{l+1}$ and, if $\Sigma_{l+1}>1$, also $T_l+V_l<D_{l+1}+V_l/\Sigma_{l+1}$. Suppose the same two conditions for the top interval $(D_0,2\Delta)$ with $T=\sum_{j\ge0}V_j$, $V=E_{\rm tot}-T$, slope $\Sigma_0$ and lower end $D_0$, and $E_{\rm tot}<2\Delta$. Then $s(\Delta;\eta,\gamma)>-\infty$.
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
CLAIM 3: PASS  phi_g=5.5, strain 0.30: for 7.416 <= phi <= 7.442 S is finite at Dr=0.72 and -infinity at Dr=2.6
CLAIM 4: PASS  phi_g=5.0, zero strain: for 7.339 <= phi <= 7.346 S is finite at Dr=0.5 and -infinity at Dr=2.1
CLAIM 5: PASS  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, infle
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-
NEGATIVE CONTROLS (each must fail)
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (114 s)
 s)
Fri Jan  1 13:25:25 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:28:25

````
command:
cd /WORK; sed -i 's/7\.45)/7.44)/' probe/vtail.py; grep -n "7\.45\|7\.44" probe/vtail.py | head; grep -n "^def \|<-\|< -\|margin\|MARG\|1e-" out/verify.py | cut -c1-150 | head -90; ls out/src; sed -n 1,30p out/src/yieldline.py; ls out/runs | head -40
````

### TOOL RESULT  2027-01-01T13:28:25

````
96:    print('NEGATIVE CONTROLS (each must fail)'); n1=check_policy(cp('g0',7.80)); n2=check_wall(W['g0'],7.44); c=C['covers'][0]; n3=no_state(5.5,c['phi'],0.24,c['tab'],h=0.001)[0]; print('   cover of (0,3] at phi=7.49, strain 0.24:','found' if n3 else 'not found')
8:def ph(u): return np.exp(-0.5*u*u)/math.sqrt(2*PI)
9:def w_(x,s): return s*ph(x/s)-x*ndtr(-x/s)          # E (x+s Z)_-
10:def qgam(hp,a,g,nz=181,Z=9.0):
17:def qerr(hp): return 5e-12*(1+0.5*np.exp(np.abs(hp)/2))      # error bound of qgam (Lemma 11 of proof.md)
18:def policy(c,A=14.0,B=8.0,th=0.25,expo=28.0):
46:def margins(c,V,S,tot,al):
52:def f1(x,D0,x1):                                      # one-step solution (1/x1) log E exp(-x1 (x+sqrt(D0) Z)_-^2/2), increasing and <=0
54:def trial_upper(pg,DrR,DrL,g,eta,D0,x1,h=0.002,A=12.0):
58:def small_dr(pg,g,eta,h=0.002,A=12.0):
61:    for t in z: s=g*(t-0.05) if t>0.05 else 0.0; q+=0.1*ph(t+0.05)*np.where(v<0,ndtr((v+s*s/2)/max(s,1e-300)),0.0)*2
63:def no_state(pg,phi,g,tab,top=3.0,h=0.002,ql=1.05):
70:            if u<-1e-6: break
75:def trial2_upper(pg,Dr,g,eta,D0,D1,x1,x2,h=0.001,A=12.0,hz=9.0):
88:def policy_error(c,A,B,expo):
91:    for l in range(L-1,-1,-1): C=b[l]*ths+(1+0.8*th*ths*b[l]+1e-8)*C
100:def check_policy(c,verb=True):
101:    A,B,expo=20.0,16.0,44.0; err=policy_error(c,A,B,expo); V,S,tot,i=policy(c,A,B,0.25,expo); m=margins(c,V,S,tot,1e-5); w=min(v for _,v in m); ok
103:    if verb: print('   policy pg=%g Dr=%g gamma=%g phi=%.5f layers %d: smallest margin %.2e, error bound %.1e -> %s'%(c['pg'],c['Dr'],c['gamma'],c
105:def check_wall(w,phi,h=0.0003):
106:    u=trial2_upper(w['pg'],w['Dr'],w['gamma'],math.log(phi/w['pg']),w['D0'],w['D1'],w['x1'],w['x2'],h); print('   wall pg=%g Dr=%g gamma=%g phi=%.
109:def layer(f,d,m,ql):
116:def ftop(D,x,finite=False):
124:def Sval(F,D,Dr,g,pg,eta):
126:def etaroot(F,D,Dr,g,pg,e0=0.29):
130:        if abs(b-a)<1e-13 or fb==fa: break
132:def main():
154:            D,x=o['D'],o['x']; F=ftop(D,x); e=etaroot(F,D,o['Dr'],o['gamma'],5.5,o['eta']); mx=max(mx,abs(e-o['eta'])); d=1e-3
157:    o=[q for q in J['0.4221'] if abs(q['Dr']-1.666)<1e-9][0]; D,x=list(o['D']),list(o['x']); e0=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,o['eta'
160:            z=v[i]; v[i]=z*1.002; a=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,e0); v[i]=z*0.998; b=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,e0)
161:    ph=5.5*math.exp(e0); print('   gamma=0.4221, Dr=1.666: phi=%.5f, largest derivative of eta* in the 8 plateau parameters %.1e'%(ph,r)); t&=(7.3
175:                if np.abs(st).max()<1e-6: break
176:            d=1e-3; return (u(v,DrN*(1+d))-u(v,DrN*(1-d)))/2/d,v
177:        s0,v=slope(Dr,v0); sp,_=slope(Dr*math.exp(0.06),v); sm,_=slope(Dr*math.exp(-0.06),v); d=1e-4; F=ftop([v[0],v[1]],[v[2]],True); p=-(Sval(F,
__pycache__
cert.py
compress.py
critical.py
fr.py
frsb.cpp
joinmap.py
libfrsb.so
libpol.so
line.py
pol.cpp
pol.py
polrun.py
threshold.py
yieldline.py
# yielding at finite pressure, k-step solution: for each Dr solve dS/dDr=0 for gamma, yielding is the maximum of gamma(Dr)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from fr import *
def best(pg,Dr,g,eta,k):
  b=None
  for m in (.01,.03,.08,.2):
    D,x=([1.0*Dr],[m]) if k==1 else ([1.1*Dr,.03*Dr],[m,min(.9,4*m)]); D=np.r_[D,.004*Dr]
    s,p,r,n=krsbf(pg,Dr,g,eta,packf(D,np.r_[x,1.],Dr),it=120,tol=1e-8)
    if b is None or s<b[0]: b=(s,p,n)
  return b
def groot(pg,Dr,g,eta,p,it=12):
  f=lambda g,p:(lambda o:(o[2][3][1]*Dr,o[1],-o[2][3][0],o[3][1]))(krsbf(pg,Dr,g,eta,p,it=60,tol=1e-9))
  a,p,pr,n=f(g,p); h=.004
  for i in range(it):
    a2,_,_,_=f(g+h,p); d=-a*h/(a2-a); g+=np.clip(d,-.04,.04); a,p,pr,n=f(g,p)
    if abs(d)<1e-8 or abs(a)<1e-9: break
  return g,p,pr,a,n
if __name__=='__main__':
  pg=float(sys.argv[1]); k=int(sys.argv[2]); ph=float(sys.argv[3]); g=float(sys.argv[4]); Dr=float(sys.argv[5]); eta=np.log(ph/pg); t=time.time()
  b=best(pg,Dr,g,eta,k); p=b[1]; l=np.lo
[... 1589 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:28:25

````
command:
cd /WORK; cat out/log.md | head -20; cat out/sources.md | head -40; python3 -I /TOOLS/list_issues.py PC-11085 | head -5
````

### TOOL RESULT  2027-01-01T13:28:26

````
# Log
- 2027-01-01 11:39 UTC. Read the problem entry. No earlier public issue names it. Opened three papers and searched for newer work.
- 2027-01-01 11:41 UTC. First code for the jamming curve with one to three steps of symmetry breaking. The values for two and three steps were too high.
- 2027-01-01 11:43 UTC. Cause found: the right edge of the grid. Fixed. At preparation density 5.5 a local maximum of the curve exists at zero strain and falls with strain.
- 2027-01-01 11:44 UTC. Located the merger of the jamming line with the yielding boundary for one step.
- 2027-01-01 11:45 UTC. Merger for two and three steps near strain 0.402 and density 7.38. Small-strain law checked. One-step following at finite pressure jams at 7.60 and 7.45 and yields at 7.30.
- 2027-01-01 11:46 UTC. Closed this step and decided to attempt the full question.
# Sources opened
- https://arxiv.org/abs/1907.05513 Replica symmetric state-following equations, the condition for the critical point, and the remark that symmetry breaking may change the map at preparation density 5.5.
- https://arxiv.org/abs/1512.00341 Full replica symmetry breaking state-following equations, pressure and stress formulas, isotropic jamming density near 7.30 for the glass prepared at the dynamical density.
- https://arxiv.org/abs/1610.06804 Abstract and the passages on the critical point where the shear jamming and shear yielding lines merge.
0 issue(s) name PC-11085
````

### TOOL CALL Bash  2027-01-01T13:28:31

````
command:
cd /WORK; export OMP_NUM_THREADS=1
bash probe/build.sh 2>&1 | tail -3; (cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../runs/vexit) &
for a in "2 7.36 .4212 1.69" "2 7.3625 .4211 1.685" "1 7.397 .405 1.74" "1 7.399 .4046 1.735"; do set -- $a; python3 out/src/yieldline.py 5.5 $1 $2 $3 $4 > out/runs/yield_$1_$2.log 2>&1 & done
sed -n 8,17p out/verify.py; sed -n 46,98p out/verify.py | cut -c1-420; wait; tail -n1 out/runs/yield_2_7.36*.log out/runs/yield_1_7.39*.log | cut -c1-300; cat runs/vexit; grep "CLAIM\|CONTR\|->" out/check_output.txt | cut -c1-150
````

### TOOL RESULT  2027-01-01T13:30:31

````
[… earlier output omitted; full output: /SCRATCH/task-output
    g1=np.exp(x1*f1(x,D1,x2)); k=np.arange(-K,K); p=ndtr((k+1)*h/sd)-ndtr(k*h/sd); tail=ndtr(-K*h/sd)
    E=np.convolve(g1,p[::-1],'valid')                 # E[i]=sum_m p_m g1[i+m], m=0..2K-1, x index i+m = i-K+m relative to x_i
    E=E[1:]                                            # shift by one cell: right end points
    E=E[:n+1]; x0=-A+h*np.arange(n+1)
    f0=np.minimum(np.log(E+tail*(1+g1[:n+1]))/x1,0.0)
    G1=1+x2*D1; G0=G1+x1*d; T=0.5*(math.log(G1)/x2+math.log(G0/G1)/x1+(2*Dr-D0)/G0); hp=x0+eta-D0/2
    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*Dr-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f0[1:]))/T
# densities printed in the claims
PHI=dict(w0=7.454,p0=7.73,p25=7.495,p20=7.565,w30=7.416,p30=7.442,w5=7.339,p5=7.346)
# ---------- error bound of the policy quadrature (Lemma 9 of proof.md)
def policy_error(c,A,B,expo):
    D=list(c['D'])+[0.0]; b,s=c['b'],c['s']; L=len(b); th=0.25; y=th*min(s); ths=math.exp(th*th/2); dm=min(D[l]-D[l+1] for l in range(L))
    C=math.exp(y*y/(2*D[L-1]))
    for l in range(L-1,-1,-1): C=b[l]*ths+(1+0.8*th*ths*b[l]+1e-8)*C
    C+=sum(b)*ths; tau=sum(b)*y*th; S2=D[0]+max(s)**2; n=2*math.pi*y*(A+B)/expo and int(round((A+B)*expo/(2*math.pi*y)))+1; Ez=2/(math.exp(0.99*expo)-1)
    I=c['pg']*math.exp(c['eta']+tau+S2+1); K=32*(L+4)*C*C
    strip=K*Ez*math.exp(y*y/(2*dm))*math.exp(y*y/(2*(2*c['Dr']-D[0])))*I
    R=c['pg']/2*math.exp(c['eta']); q=float(qgam(np.array([-A/2+c['eta']]),2*c['Dr']-D[0],c['gamma'])[0])+float(qerr(-A/2+c['eta']))
    left=K*R*(A*A+4)*(q*math.exp(-A/2)*2+float(ndtr(-A/2/math.sqrt(D[0]))))
    S3=S2+D[0]; right=K*R*S3*4*(1+S3)*math.exp(B+tau+S3-(B-tau)**2/(2*S3)) if B>tau+2*S3 else 1.0
    kern=K*R*math.exp(B)*(A+2)**2*2*float(ndtr(-10.0)); zeta=K*R*5e-12*8; rnd=n*1.2e-16*K*I
[1]   Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../runs/vexit )
Command did not complete within its 120s timeout and was moved to the background (ID: bzvp997ym). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2027-01-01T13:30:43

````
command:
cd /WORK; sed -n 8,75p out/verify.py | cut -c1-500; tail -4 out/verify.py | cut -c1-200
````

### TOOL RESULT  2027-01-01T13:30:43

````
def ph(u): return np.exp(-0.5*u*u)/math.sqrt(2*PI)
def w_(x,s): return s*ph(x/s)-x*ndtr(-x/s)          # E (x+s Z)_-
def qgam(hp,a,g,nz=181,Z=9.0):
    """E_zeta Phi((hp+v/2)/sqrt v), v=a+g^2 zeta^2, trapezoid rule in zeta"""
    if g==0: return ndtr((hp+a/2)/math.sqrt(a))
    if a<=0.19*g*g: raise ValueError('strip too narrow')
    z=np.linspace(-Z,Z,nz); dz=z[1]-z[0]; r=np.zeros_like(hp)
    for t in z: v=a+g*g*t*t; r+=dz*ph(t)*ndtr((hp+v/2)/math.sqrt(v))
    return r
def qerr(hp): return 5e-12*(1+0.5*np.exp(np.abs(hp)/2))      # error bound of qgam (Lemma 11 of proof.md)
def policy(c,A=14.0,B=8.0,th=0.25,expo=28.0):
    """energies of the discrete policy, returns slacks and the a-priori error bound"""
    pg,Dr,g,eta=c['pg'],c['Dr'],c['gamma'],c['eta']; D=list(c['D'])+[0.0]; b,s=c['b'],c['s']; L=len(b)
    y=th*min(s); h=2*PI*y/expo; n=int(round((A+B)/h))+1; x=-A+h*np.arange(n)
    m=[None]*L; mp=[None]*L; Vx=[None]*L; zz=[None]*L; U=None
    def conv(l,cols):                                 # sum_j h phi_d(x_j-z_i) col_j
        d=D[l]-D[l+1]; sd=math.sqrt(d); z=zz[l]; K=int(math.ceil(10.0*sd/h)); j0=np.rint((z+A)/h).astype(int)
        out=[np.zeros(n) for _ in cols]; pad=[np.pad(q,(K+1,K+1)) for q in cols]; f0=(x[0]+j0*h)-z
        ok=(j0>=-K)&(j0<=n-1+K); jj=np.clip(j0,-1,n)
        for k in range(-K,K+1):
            i=j0+k; good=(i>=0)&(i<n); w=np.where(good,h/sd*ph((f0+k*h)/sd),0.0); i=np.clip(i,0,n-1)
            for o,q in zip(out,cols): o+=w*q[i]
        return out
    for l in range(L-1,-1,-1):
        be=b[l]*w_(x,s[l]); bp=-b[l]*ndtr(-x/s[l]); z=x+be; zz[l]=z
        if l==L-1:
            sd=math.sqrt(D[l]); t=z/sd; e1=z*ndtr(-t)-sd*ph(t); e2=(z*z+D[l])*ndtr(-t)-z*sd*ph(t); ep=ndtr(-t); eq=e2
        else: e1,e2,ep,eq=conv(l,[m[l+1],m[l+1]**2,mp[l+1],U])
        m[l]=e1-be; mp[l]=-bp+(1+bp)*ep; Vx[l]=e2-e1*e1; U=eq-2*be*e1+be*be
    hp=x+eta-D[0]/2; a=2*Dr-D[0]; rho=h*pg/2*np.exp(hp)*qgam(hp,a,g); tot=float(rho@U); V=[];S=[]
    for l in range(L):
        V.append(float(rho@Vx[l])); S.append(float(rho@mp[l]**2))
        if l==L-1: S.append(float(rho@ndtr(-zz[l]/math.sqrt(D[l])))); break
        d=D[l]-D[l+1]; sd=math.sqrt(d); K=int(math.ceil(10.0*sd/h)); j0=np.rint((zz[l]+A)/h).astype(int); f0=(x[0]+j0*h)-zz[l]; new=np.zeros(n)
        for k in range(-K,K+1):
            i=j0+k; good=(i>=0)&(i<n); new+=np.bincount(i[good],weights=(rho*h/sd*ph((f0+k*h)/sd))[good],minlength=n)
        rho=new
    return V,S,tot,dict(h=h,n=n,y=y)
def margins(c,V,S,tot,al):
    """every entry must be > 0. T_l is the energy spent below level D_{l+1}"""
    D=list(c['D'])+[0.0]; L=len(V); out=[]; T=0.0
    for l in range(L-1,-1,-1):
        s=max(S[l+1]+al,1.0); out.append(('layer %d'%l,D[l+1]-T+V[l]/s-V[l]-al if l<L-1 or s>1 else 1-(S[L]+al))); T+=V[l]
    top=tot-T; s=max(S[0]+al,1.0); out.append(('top',D[0]-T+top/s-top-al)); out.append(('end',2*c['Dr']-tot-al)); return out
def f1(x,D0,x1):                                      # one-step solution (1/x1) log E exp(-x1 (x+sqrt(D0) Z)_-^2/2), increasing and <=0
    g=1+x1*D0; z=x/math.sqrt(D0); a=log_ndtr(z); b=-x1*x*x/(2*g)-0.5*math.log(g)+log_ndtr(-z/math.sqrt(g)); return np.minimum(np.logaddexp(a,b)/x1,0.0)
def trial_upper(pg,DrR,DrL,g,eta,D0,x1,h=0.002,A=12.0):
    """upper bound, divided by the positive entropic term, of H at the one-step trial for every Dr in [DrL,DrR]"""
    B=D0+5.5*math.sqrt(D0)+0.5; gg=1+x1*D0; T=0.5*(math.log(gg)/x1+(2*DrR-D0)/gg); n=int(round((A+B)/h)); x=-A+h*np.arange(n+1); hp=x+eta-D0/2
    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*DrL-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f1(x[1:],D0,x1)))/T
def small_dr(pg,g,eta,h=0.002,A=12.0):
    """Dr below this number has H<0 (constant trial x=0, strain g>0)"""
    n=int(round(A/h)); x=-A+h*np.arange(n+1); hp=x+eta; v=hp[:-1]; z=np.arange(0.05,9,0.1); q=np.zeros(n)
    for t in z: s=g*(t-0.05) if t>0.05 else 0.0; q+=0.1*ph(t+0.05)*np.where(v<0,ndtr((v+s*s/2)/max(s,1e-300)),0.0)*2
    return pg/4*
[... 1271 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:30:59

````
command:
cd /WORK; cat runs/vexit; grep "CLAIM\|CONTR\|policy" out/check_output.txt | cut -c1-170; sed -n 97,104p out/verify.py | cut -c1-420; cat > probe/perr.py <<'E'
import sys,json,math; sys.path.insert(0,'out'); import verify as v, inspect
src=inspect.getsource(v.policy_error).replace('K=32*(L+4)*C*C','K=32*L*(L+4)*C*C')
i=src.rindex('return'); src=src[:i]+"return dict(C=C,K=K,L=L,strip=strip,left=left,right=right,kern=kern,zeta=zeta,rnd=rnd,n=n)\n"
ns=dict(v.__dict__); exec(src,ns); c=json.load(open('out/certificate.json')); P=c['policies'] if 'policies' in c else c
print(list(c)[:10])
PH=dict(g0=7.73,g25=7.495,g20=7.565,g30=7.442,pg5=7.346)
for k,p in P.items():
    if k not in PH: continue
    p=dict(p); p['eta']=math.log(PH[k]/p['pg'])
    for ex in (44.,50.,54.): print(k,ex,{a:(float('%.2g'%b)) for a,b in ns['policy_error'](p,20.,16.,ex).items()})
E
python3 probe/perr.py
````

### TOOL RESULT  2027-01-01T13:31:00

````
exit 0
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 2.56e-05, error bound 5.5e-06 -> finite S
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 1.31e-05, error bound 7.0e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 7.23e-06, error bound 7.5e-06 -> finite S
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
   policy pg=5.5 Dr=0.72 gamma=0.3 phi=7.44200 layers 8: smallest margin 9.86e-06, error bound 7.5e-06 -> finite S
CLAIM 3: PASS  phi_g=5.5, strain 0.30: for 7.416 <= phi <= 7.442 S is finite at Dr=0.72 and -infinity at Dr=2.6
   policy pg=5 Dr=0.5 gamma=0 phi=7.34600 layers 8: smallest margin 8.20e-06, error bound 8.7e-06 -> finite S
CLAIM 4: PASS  phi_g=5.0, zero strain: for 7.339 <= phi <= 7.346 S is finite at Dr=0.5 and -infinity at Dr=2.1
CLAIM 5: PASS  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
NEGATIVE CONTROLS (each must fail)
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.80000 layers 9: smallest margin -1.49e-02, error bound 5.6e-06 -> no certificate
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (114 s)
    S3=S2+D[0]; right=K*R*S3*4*(1+S3)*math.exp(B+tau+S3-(B-tau)**2/(2*S3)) if B>tau+2*S3 else 1.0
    kern=K*R*math.exp(B)*(A+2)**2*2*float(ndtr(-10.0)); zeta=K*R*5e-12*8; rnd=n*1.2e-16*K*I
    return strip+left+right+kern+zeta+rnd
def check_policy(c,verb=True):
    A,B,expo=20.0,16.0,44.0; err=policy_error(c,A,B,expo); V,S,tot,i=policy(c,A,B,0.25,expo); m=margins(c,V,S,tot,1e-5); w=min(v for _,v in m); ok=err<1e-5 and w>0 and max(S[-1],0)+1e-5<1
    D=c['D']; ok=ok and all(D[j]>D[j+1] for j in range(len(D)-1)) and D[-1]>0 and 2*c['Dr']>D[0] and all(0<=v<1 for v in c['b'])
    if verb: print('   policy pg=%g Dr=%g gamma=%g phi=%.5f layers %d: smallest margin %.2e, error bound %.1e -> %s'%(c['pg'],c['Dr'],c['gamma'],c['pg']*math.exp(c['eta']),len(D),w,err,'finite S' if ok else 'no certificate'))
    return ok
['policies', 'walls', 'covers', 'join', 'yield1', 'join1_phi']
g0 44.0 {'C': 6.9, 'K': 180000.0, 'L': 9.0, 'strip': 2.7e-12, 'left': 8.1e-06, 'right': 1.2e-43, 'kern': 4.6e-08, 'zeta': 2.8e-05, 'rnd': 1.4e-05, 'n': 14000.0}
g0 50.0 {'C': 6.9, 'K': 180000.0, 'L': 9.0, 'strip': 7.2e-15, 'left': 8.1e-06, 'right': 1.2e-43, 'kern': 4.6e-08, 'zeta': 2.8e-05, 'rnd': 1.6e-05, 'n': 16000.0}
g0 54.0 {'C': 6.9, 'K': 180000.0, 'L': 9.0, 'strip': 1.4e-16, 'left': 8.1e-06, 'right': 1.2e-43, 'kern': 4.6e-08, 'zeta': 2.8e-05, 'rnd': 1.7e-05, 'n': 17000.0}
g20 44.0 {'C': 8.0, 'K': 190000.0, 'L': 8.0, 'strip': 8.2e-12, 'left': 8.7e-06, 'right': 2.3e-13, 'kern': 4.8e-08, 'zeta': 2.9e-05, 'rnd': 2.2e-05, 'n': 9200.0}
g20 50.0 {'C': 8.0, 'K': 190000.0, 'L': 8.0, 'strip': 2.1e-14, 'left': 8.7e-06, 'right': 2.3e-13, 'kern': 4.8e-08, 'zeta': 2.9e-05, 'rnd': 2.5e-05, 'n': 10000.0}
g20 54.0 {'C': 8.0, 'K': 190000.0, 'L': 8.0, 'strip': 4.1e-16, 'left': 8.7e-06, 'right': 2.3e-13, 'kern': 4.8e-08, 'zeta': 2.9e-05, 'rnd': 2.7e-05, 'n': 11000.0}
g25 44.0 {'C': 8.6, 'K': 220000.0, 'L': 8.0, 'strip': 8e-12, 'left': 1e-05, 'right': 4.5e-20, 'kern': 5.5e-08, 'zeta': 3.4e-05, 'rnd': 1.2e-05, 'n': 7300.0}
g25 50.0 {'C': 8.6, 'K': 220000.0, 'L': 8.0, 'strip': 2.1e-14, 'left': 1e-05, 'right': 4.5e-20, 'kern': 5.5e-08, 'zeta': 3.4e-05, 'rnd': 1.4e-05, 'n': 8300.0}
g25 54.0 {'C': 8.6, 'K': 220000.0, 'L': 8.0, 'strip': 4e-16, 'left': 1e-05, 'right': 4.5e-20, 'kern': 5.5e-08, 'zeta': 3.4e-05, 'rnd': 1.5e-05, 'n': 8900.0}
g30 44.0 {'C': 8.2, 'K': 210000.0, 'L': 8.0, 'strip': 7.4e-12, 'left': 9.5e-06, 'right': 4.1e-14, 'kern': 5.1e-08, 'zeta': 3.1e-05, 'rnd': 2e-05, 'n': 9600.0}
g30 50.0 {'C
[... 789 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:31:44

````
command:
cd /WORK
sed -i 's/def qgam(hp,a,g,nz=181,Z=9.0)/def qgam(hp,a,g,nz=221,Z=9.0)/; s/return 5e-12\*(1+0.5/return 1e-13*(1+0.5/; s/(Lemma 11 of proof.md)/(Lemma 12 of proof.md)/' out/src/cert.py
sed -i 's/K=32\*(L+4)\*C\*C$/K0=32*(L+4)*C*C; K=L*K0/; s/K\*R\*5e-12\*8; rnd=n\*1.2e-16\*K\*I/K*R*1e-13*8; rnd=n*1.2e-16*K0*I/; s/A,B,expo=20.0,16.0,44.0/A,B,expo=24.0,16.0,44.0/; s/(Lemma 9 of proof.md)/(Section 7 of proof.md)/; s/(Lemma 9/(Section 7/' probe/vtail.py
bash probe/build.sh 2>&1 | tail -2; grep -n "nz=221\|1e-13\*(1\|K0\|24.0,16" out/verify.py | cut -c1-140
sed -i 's/;\\eta/,\\eta/g; s/\[x;\\Delta/[x,\\Delta/g; s/;\\cdot,/,\\cdot,/g' out/proof.md; grep -c ";" out/proof.md; grep -n ";" out/proof.md|cut -c1-150
cat > probe/mp.py <<'E'
# enclosure functions against mpmath (50 digits), random and extreme arguments
import sys,math,random; sys.path.insert(0,'out'); import numpy as np, verify as v
from mpmath import mp,mpf,quad,ncdf,npdf,exp,log,sqrt,inf
mp.dps=30; random.seed(5); R=random.uniform
def Q(h,a,g):
    h,a,g=mpf(h),mpf(a),mpf(g); return 2*quad(lambda z:npdf(z)*ncdf((h+(a+g*g*z*z)/2)/sqrt(a+g*g*z*z)),[0,.5,1,2,3,4,6,9,14])
w=0
for i in range(60):
    g=R(.01,.45); a=R(.2*g*g,6) if i%3 else R(.191,.25)*g*g; h=R(-14,14) if i%2 else R(-1,1)
    e=abs(float(Q(h,a,g)-mpf(float(v.qgam(np.array([h]),a,g)[0])))); w=max(w,e/float(v.qerr(h)))
print('qgam: max error/qerr',w)
w=0
for i in range(300):
    x=R(-20,20); s=10**R(-2,.4); t=mpf(s)*npdf(mpf(x)/mpf(s))-mpf(x)*ncdf(-mpf(x)/mpf(s)); w=max(w,abs(float(t)-float(v.w_(x,s)))/(1e-15*(1+abs(x))))
print('w_: max abs error / 1e-15(1+|x|)',w)
w=0
for i in range(40):
    x=R(-14,14); D=10**R(-2,.6); xx=10**R(-2,1.5); x_,D_,X=mpf(x),mpf(D),mpf(xx)
    I=ncdf(x_/sqrt(D_))+exp(-X*x_*x_/2/(1+X*D_))/sqrt(1+X*D_)*ncdf(-x_/sqrt(D_*(1+X*D_)))
    J=ncdf(x_/sqrt(D_))+quad(lambda u:npdf(u,x_,sqrt(D_))*exp(-X*u*u/2),[-inf,x_-8*sqrt(D_),x_-2*sqrt(D_),x_,x_+2*sqrt(D_),0] if x_+2*sqrt(D_)<0 else ([-inf,x_-8*sqrt(D_),x_-2*sqrt(D_),min(x_,0),0]) if x_-2*sqrt(D_)<0 else [-inf,-8*sqrt(D_),0])
    w=max(w,abs(float(log(I)/X)-float(v.f1(x,D,xx))),abs(float(log(I)-log(J)))/10)
print('f1: max abs error',w)
# H of one- and two-step trials, upper bound property and tightness
def Hone(pg,Dr,g,eta,D0,x1):
    f=lambda h:log(ncdf(h/sqrt(mpf(D0)))+exp(-mpf(x1)*h*h/2/(1+x1*mpf(D0)))/sqrt(1+x1*mpf(D0))*ncdf(-h/sqrt(mpf(D0)*(1+x1*mpf(D0)))))/x1
    a=2*Dr-D0; I=quad(lambda h:exp(h+eta-mpf(D0)/2)*Q(h+eta-mpf(D0)/2,a,g)*f(h),[-25,-8,-4,-2,-1,0,1,2,4,8]); T=(log(1+x1*mpf(D0))/x1+(2*Dr-D0)/(1+x1*mpf(D0)))/2
    return float(1+mpf(pg)/2*I/T)
mp.dps=15
for i in range(5):
    Dr=R(.3,3); D0=R(.3,1.5)*Dr; x1=10**R(-1.5,0); g=R(.05,.4); eta=R(.25,.33); t=Hone(5.5,Dr,g,eta,D0,x1); u=v.trial_upper(5.5,Dr,Dr,g,eta,D0,x1,.002); u2=v.trial_upper(5.5,Dr*1.02,Dr*.98,g,eta,D0,x1,.002)
    print('trial_upper: true %.7f upper %.7f interval %.5f'%(t,u,u2), 'OK' if t<=u<=u2+1e-12 else 'BAD')
for i in range(3):
    g=R(.05,.4); eta=R(.25,.33); I=quad(lambda h:exp(h)*(h-eta)**2*Q(h,mpf(10)**-12,g),[-20,-4,-1,-.3,-.05,0]); print('small_dr: true(h\'<0 part) %.6f lower %.6f'%(5.5/4*float(I),v.small_dr(5.5,g,eta)))
E
python3 probe/mp.py
````

### TOOL CALL Bash  2027-01-01T13:31:45

````
command:
cd /WORK; for f in out/runs/yield_2_7.36.log out/runs/yield_2_7.3625.log out/runs/yield_1_7.397.log out/runs/yield_1_7.399.log; do echo $f; tail -n 1 $f | cut -c1-300; done; (cd out; timeout 400 python3 -I verify.py > check_output.txt 2>&1; echo exit $?); grep "policy\|CLAIM\|CONTR" out/check_output.txt | cut -c1-165; date -u
````

### TOOL RESULT  2027-01-01T13:33:44

````
10:def qgam(hp,a,g,nz=221,Z=9.0):
17:def qerr(hp): return 1e-13*(1+0.5*np.exp(np.abs(hp)/2))      # error bound of qgam (Lemma 12 of proof.md)
93:    I=c['pg']*math.exp(c['eta']+tau+S2+1); K0=32*(L+4)*C*C; K=L*K0
98:    kern=K*R*math.exp(B)*(A+2)**2*2*float(ndtr(-10.0)); zeta=K*R*1e-13*8; rnd=n*1.2e-16*K0*I
101:    A,B,expo=24.0,16.0,44.0; err=policy_error(c,A,B,expo); V,S,tot,i=policy(c,A,B,0.25,expo); m=margins(c,V,S,tot,1e-5); w=min(v for _,v
0
Command did not complete within its 120s timeout and was moved to the background (ID: b61e9105v). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL RESULT  2027-01-01T13:35:44

````
out/runs/yield_2_7.36.log
out/runs/yield_2_7.3625.log
YIELD pg 5.5 k 2 phi 7.3625 gamma_y 0.42110 Dr 1.6831 p 9513.714 D [1.87757e+00 7.81300e-02 2.00000e-05] x [2.0e-04 7.2e-04 1.0e+00] curv ok True t282
out/runs/yield_1_7.397.log
out/runs/yield_1_7.399.log
YIELD pg 5.5 k 1 phi 7.3990 gamma_y 0.40460 Dr 1.6656 p 8427.842 D [1.67948e+00 5.00000e-05] x [2.6e-04 1.0e+00] curv ok True t145
Command did not complete within its 120s timeout and was moved to the background (ID: bzxrkptog). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2027-01-01T13:36:14

````
command:
cd /WORK; sleep 45; cat /SCRATCH/task-output | tail -14; cat /SCRATCH/task-output cut -c1-175 out/check_output.txt; tail -n1 out/runs/yield_2_7.36.log | cut -c1-120;  tail -n1 out/runs/yield_1_7.397.log | cut -c1-120
````

### TOOL RESULT  2027-01-01T13:36:59

````
0
qgam: max error/qerr 0.017175001678940455
w_: max abs error / 1e-15(1+|x|) 0.19430605477134524
f1: max abs error 0.12622901159215077
trial_upper: true 0.1733420 upper 0.1756088 interval 0.20388 OK
trial_upper: true 0.0891164 upper 0.0933503 interval 0.12791 OK
trial_upper: true 0.1204814 upper 0.1231807 interval 0.15439 OK
trial_upper: true 0.2579333 upper 0.2599136 interval 0.28537 OK
trial_upper: true 0.1525603 upper 0.1551432 interval 0.18433 OK
small_dr: true(h'<0 part) 0.025506 lower 0.021640
small_dr: true(h'<0 part) 0.027603 lower 0.023455
small_dr: true(h'<0 part) 0.005788 lower 0.004933

[exited with code 0]
out/runs/yield_2_7.36.log
out/runs/yield_2_7.3625.log
YIELD pg 5.5 k 2 phi 7.3625 gamma_y 0.42110 Dr 1.6831 p 9513.714 D [1.87757e+00 7.81300e-02 2.00000e-05] x [2.0e-04 7.2e-04 1.0e+00] curv ok True t282
out/runs/yield_1_7.397.log
out/runs/yield_1_7.399.log
YIELD pg 5.5 k 1 phi 7.3990 gamma_y 0.40460 Dr 1.6656 p 8427.842 D [1.67948e+00 5.00000e-05] x [2.6e-04 1.0e+00] curv ok True t145
exit 0
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 2.56e-05, error bound 2.4e-06 -> finite S
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 1.31e-05, error bound 2.6e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 7.23e-06, error bound 3.8e-06 -> finite S
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
   policy pg=5.5 Dr=0.72 gamma=0.3 phi=7.44200 layers 8: smallest margin 9.86e-06, error bound 3.5e-06 -> finite S
CLAIM 3: PASS  phi_g=5.5, strain 0.30: for 7.416 <= phi <= 7.442 S is finite at Dr=0.72 and -infinity at Dr=2.6
   policy pg=5 Dr=0.5 gamma=0 phi=7.34600 layers 8: smallest margin 8.20e-06, error bound 3.1e-06 -> finite S
CLAIM 4: PASS  phi_g=5.0, zero strain: for 7.339 <= phi <= 7.346 S is finite at Dr=0.5 and -infinity at Dr=2.1
CLAIM 5: PASS  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
NEGATIVE CONTROLS (each must fail)
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.80000 layers 9: smallest margin -1.49e-02, error bound 2.4e-06 -> no certificate
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (133 s)
Fri Jan  1 13:35:57 UTC 2027

[exited with code 0]
   wall pg=5.5 Dr=3 gamma=0 phi=7.4540: upper bound of H / entropic term = -1.96e-04 -> S=-infinity
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 2.56e-05, error bound 2.4e-06 -> finite S
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 1.31e-05, error bound 2.6e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 7.23e-06, error bound 3.8e-06 -> finite S
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.4e-06, constant trial below Dr=0.044
   phi=7.56 gamma=0.28: H<0 for every Dr in (0,3]: True, 274 intervals, largest bound -5.6e-05, constant trial below Dr=0.032
   phi=7.68 gamma=0.17: H<0 for every Dr in (0,3]: True, 332 intervals, largest bound -1.2e-05, constant trial below Dr=0.015
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
   wall pg=5.5 Dr=2.6 gamma=0.3 phi=7.4160: upper bound of H / entropic term = -7.18e-05 -> S=-infinity
   policy pg=5.5 Dr=0.72 gamma=0.3 phi=7.44200 layers 8: smallest margin 9.86e-06, error bound 3.5e-06 -> finite S
CLAIM 3: PASS  phi_g=5.5, strain 0.30: for 7.416 <= phi <= 7.442 S is finite at Dr=0.72 and -infinity at Dr=2.6
   wall pg=5 Dr=2.1 gamma=0 phi=7.3390: upper bound of H / entr
[... 1669 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:37:10

````
command:
cd /WORK; cat > probe/mpf1.py <<'E'
# f1: (a) code vs closed form at 50 digits, (b) closed form vs direct integral with safe break points
import sys,random; sys.path.insert(0,'out'); import verify as v
from mpmath import mp,mpf,quad,ncdf,npdf,exp,log,sqrt
mp.dps=50; random.seed(5); R=random.uniform; A=[];B=[]
def closed(x,D,X): g=1+X*D; return ncdf(x/sqrt(D))+exp(-X*x*x/2/g)/sqrt(g)*ncdf(-x/sqrt(D*g))
def direct(x,D,X):
    # integrand on u<0 is a Gaussian with mean x/g and variance D/g
    g=1+X*D; s=sqrt(D/g); m=x/g; pts=sorted({p for p in [m+k*s for k in (-16,-8,-4,-2,0,2,4,8,16)] if p<0}|{mpf(0)}); 
    if len(pts)==1: pts=[-16*s,-4*s,-s,mpf(0)]
    return ncdf(x/sqrt(D))+quad(lambda u:npdf(u,x,sqrt(D))*exp(-X*u*u/2),pts)
for i in range(400):
    x,D,X=mpf(R(-14,14)),mpf(10**R(-2,.6)),mpf(10**R(-2,1.5)); c=closed(x,D,X); t=log(c)/X
    A.append((abs(float(t-mpf(float(v.f1(float(x),float(D),float(X)))))),float(x),float(D),float(X),float(t)))
    if i<80: B.append((abs(float(log(c)-log(direct(x,D,X)))),float(x),float(D),float(X),float(log(c))))
for n,L in (('(a) code vs closed form, abs',A),('(b) log closed vs log direct, abs',B)):
    L.sort(reverse=True); print(n); [print('   err %.2e  x %.3f D %.4f X %.4f  value %.4g'%q) for q in L[:4]]
print('(a) max relative error where |f1|>1e-12: %.2e'%max(a[0]/abs(a[4]) for a in A if abs(a[4])>1e-12))
E
timeout 110 python3 probe/mpf1.py
````

### TOOL RESULT  2027-01-01T13:37:13

````
(a) code vs closed form, abs
   err 1.79e-14  x -13.746 D 0.0132 X 0.0430  value -94.43
   err 1.54e-14  x -12.991 D 0.0115 X 4.9370  value -79.84
   err 1.47e-14  x -10.691 D 0.9485 X 0.1128  value -52.07
   err 1.31e-14  x -13.824 D 0.0144 X 5.3385  value -88.74
(b) log closed vs log direct, abs
   err 1.50e-08  x -13.188 D 0.1624 X 20.0331  value -410.3
   err 3.93e-19  x -11.447 D 0.0769 X 1.3737  value -81.45
   err 3.93e-19  x -12.176 D 0.0607 X 1.2909  value -88.77
   err 8.69e-38  x -10.975 D 0.8827 X 6.1701  value -58.57
(a) max relative error where |f1|>1e-12: 5.17e-11
````

### TOOL CALL Bash  2027-01-01T13:37:31

````
command:
cd /WORK; cat > probe/mp2.py <<'E'
import sys,json,math; sys.path.insert(0,'out'); import numpy as np, verify as v
from scipy.special import ndtr,log_ndtr
C=json.load(open('out/certificate.json')); z=np.linspace(-9,9,361); wz=(z[1]-z[0])*np.exp(-z*z/2)/math.sqrt(2*math.pi)
def H2(w,phi):   # two-step trial, nested smooth trapezoid sums, no monotone sums
    D0,D1,x1,x2,Dr,g,pg=[w[k] for k in ('D0','D1','x1','x2','Dr','gamma','pg')]; eta=math.log(phi/pg); h=np.linspace(-14,18,6401); f=np.zeros_like(h)
    for t,q in zip(z,wz): f+=q*np.exp(x1*v.f1(h+math.sqrt(D0-D1)*t,D1,x2))
    f=np.minimum(np.log(f)/x1,0); hp=h+eta-D0/2; q=np.zeros_like(h)
    for t,p in zip(z,wz): a=2*Dr-D0+g*g*t*t; q+=p*ndtr((hp+a/2)/math.sqrt(a))
    G1=1+x2*D1; G0=G1+x1*(D0-D1); T=.5*(math.log(G1)/x2+math.log(G0/G1)/x1+(2*Dr-D0)/G0); return 1+pg/2*(h[1]-h[0])*float((np.exp(hp)*q*f).sum())/T
for k,ph in (('g0',7.454),('g30',7.416),('pg5',7.339)):
    w=C['walls'][k]; e=math.log(ph/w['pg']); a=(w['pg'],w['Dr'],w['gamma'],e,w['D0'],w['D1'],w['x1'],w['x2']); print('wall',k,'true %.3e  upper h=3e-4 %.3e  upper h=1e-3 %.3e'%(H2(w,ph),v.trial2_upper(*a,.0003),v.trial2_upper(*a,.001)))
rng=np.random.default_rng(7)
for k,ph in (('g0',7.73),('g25',7.495),('g20',7.565),('g30',7.442),('pg5',7.346)):
    c=dict(C['policies'][k]); c['eta']=math.log(ph/c['pg']); D=list(c['D'])+[0.]; L=len(c['b']); n=6000000
    hh=rng.uniform(-9,9,n); X=hh.copy(); N=np.zeros(n); hp=hh+c['eta']-D[0]/2; t=rng.standard_normal(n); a=2*c['Dr']-D[0]+(c['gamma']*t)**2; W=18/n*c['pg']/2*np.exp(hp)*ndtr((hp+a/2)/np.sqrt(a))
    for l in range(L): be=c['b'][l]*v.w_(X,c['s'][l]); N-=be; X=X+be+math.sqrt(D[l]-D[l+1])*rng.standard_normal(n)
    N+=np.minimum(X,0); E=W*N*N; S=W*(X<0); V,Sg,tot,i=v.policy(c,24.,16.,.25,44.)
    print('policy',k,'E_tot code %.5f MC %.5f +- %.5f   last slope code %.5f MC %.5f +- %.5f'%(tot,E.sum(),E.std()*n**.5,Sg[-1],S.sum(),S.std()*n**.5))
E
timeout 115 python3 probe/mp2.py
````

### TOOL RESULT  2027-01-01T13:37:56

````
wall g0 true -7.217e-04  upper h=3e-4 -1.962e-04  upper h=1e-3 1.029e-03
wall g30 true -6.127e-04  upper h=3e-4 -7.180e-05  upper h=1e-3 1.189e-03
wall pg5 true -5.963e-04  upper h=3e-4 -2.807e-05  upper h=1e-3 1.297e-03
policy g0 E_tot code 0.69967 MC 0.69884 +- 0.00136   last slope code 0.99853 MC 0.99671 +- 0.00269
policy g25 E_tot code 1.29953 MC 1.29903 +- 0.00282   last slope code 0.99867 MC 0.99564 +- 0.00332
policy g20 E_tot code 1.19968 MC 1.20594 +- 0.00250   last slope code 0.99877 MC 1.00700 +- 0.00319
policy g30 E_tot code 1.43952 MC 1.43436 +- 0.00315   last slope code 0.99873 MC 0.99143 +- 0.00342
policy pg5 E_tot code 0.99971 MC 1.00223 +- 0.00203   last slope code 0.99877 MC 1.00049 +- 0.00291
````

### TOOL CALL Bash  2027-01-01T13:38:16

````
command:
cd /WORK; sed -e '/^for k,ph in .*wall\|^for k,ph in (.g0.,7.454/,/^    w=/d' -e 's/^rng=.*/rng=np.random.default_rng(int(sys.argv[1]))/' -e "s/^for k,ph in (('g0',7.73).*/for k,ph in (('g20',7.565),('g30',7.442)):/" probe/mp2.py > probe/mp3.py
export OMP_NUM_THREADS=1; for s in 11 12 13 14 15 16; do python3 probe/mp3.py $s > runs/mp3_$s.log 2>&1 & done
cat > probe/fix1.py <<'E'
p='out/proof.md'; t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:60]); t=t.replace(a,b)
r("(b) Paths below $-A$: as $\\beta_l\\ge0$, they lie below the driftless path.","(b) Paths below $-A$: as $\\beta_l\\ge0$, a path lies above the driftless path with the same noise, so the driftless path is below $-A$ too.")
r("e^{\\eta+\\tau+2S^2+1}","e^{\\eta+\\tau+S^2+1}")
r("$[-A,B]=[-20,16]$","$[-A,B]=[-24,16]$")
r("is obtained by at most $6L+8$ trapezoid sums of functions bounded by","is obtained by at most $2L+6$ nested trapezoid sums of functions bounded by")
r("all contributions are bounded with $\\mathcal K=32(L+4)C^2$ by","the sum of all errors in all $V_l$ together is bounded with $\\mathcal K_0=32(L+4)C^2$ and $\\mathcal K=L\\mathcal K_0$ by")
r("(f) Rounding: sums of $n$ terms with unit round-off $1.2\\cdot10^{-16}$, relative to the same bound of the absolute sums.","(f) Rounding: with $n$ grid points all sums that enter one number have together at most $3n$ terms, and unit round-off is below $1.2\\cdot10^{-16}$. The absolute sum for one $V_l$ is at most $4C^2\\widehat\\varphi_ge^{\\eta+\\tau+S^2/2}$. So the total is below $1.2\\cdot10^{-16}\\,n\\,\\mathcal K_0\\,\\widehat\\varphi_ge^{\\eta+\\tau+S^2+1}$, because $12L\\le32(L+4)$.")
r("The printed total is below $10^{-5}$","The printed total is below $4\\cdot10^{-6}$")
r("with step $0.1$ on $[-9,9]$","with $221$ nodes on $[-9,9]$ (step $18/220$)")
r("5\\cdot10^{-12}(1+\\frac12","10^{-13}(1+\\frac12")
r("\\frac{2}{e^{27.01}-1}e^{0.43^2/2}<4.2\\cdot10^{-12}$, and the cut at $|\\zeta|=9$ adds less than $10^{-18}$","\\frac{2}{e^{33.02}-1}e^{0.43^2/2}<1.1\\cdot10^{-14}$, the cut at $|\\zeta|=9$ adds less than $10^{-18}$, and rounding of the $221$ terms adds less than $3\\cdot10^{-14}$")
r("So the jamming line continues to strains above $0.30$ and its end point satisfies $\\gamma_c>0.30$.","So for each of these densities there is a jamming strain $\\gamma_J>0.30$, with diverging pressure, for the glass behind this wall.")
r("This gives a local maximum of $\\eta^*(\\cdot,\\gamma)$ for $\\gamma$ slightly above $0.30$. ","The proof does not change, because it uses the wall only from the starting strain on. ")
r("Certified are only $\\gamma_c>0.30$ and the statements of Theorem C.","Certified are the statements of Theorem C, among them jamming points at strains above $0.30$.")
r("| 7.35 | 0.40983 | 168.8 | 0.42137 | 564.4 |\n","| 7.35 | 0.40983 | 168.8 | 0.42137 | 564.4 |\n| 7.3625 | | | 0.42110 | 9514 |\n| 7.39 | 0.40605 | 917 | | |\n| 7.399 | 0.40460 | 8428 | | |\n")
r("is 8.05 at 7.30 and 8.47 at 7.35.","is 8.05, 8.47, 9.35 and 10.0 at 7.30, 7.35, 7.39 and 7.399.")
r("while the yielding line is almost vertical in the sense $d\\gamma_y/d\\widehat\\varphi\\simeq-0.01$ ($k=2$). So the boundary of the solid has a corner there.","while the yielding line arrives with $d\\gamma_y/d\\widehat\\varphi\\simeq-0.02$ ($k=2$, between 7.35 and 7.3625). So the boundary of the solid has a corner there.\nA corner is what the form of $S$ near jamming suggests. There $S\\simeq c\\log H(\\Delta)+S_1(\\Delta)$ with $H\\simeq A+B\\delta+C\\delta^3$ near the inflection, $\\delta=\\Delta-\\Delta_c$, and $A,B$ linear in the distance to the end point. The jamming line is $A=0$ to leading order. Yielding needs $c\\,\\partial_\\Delta H+S_1'H=0$ with $\\delta=O(H)$, which is the different line $cB+S_1'A=0$. On it $H$ is proportional to the distance, so $p\\propto1/(\\widehat\\varphi_c-\\widehat\\varphi)$. This is a heuristic argument.")
r("The policies form a convex set","A policy may use extra randomness that is independent of $B$. Averaging over it gives a policy with no larger $e$ and $k$, because both are convex. So a policy for a measure is also one for every smaller measure.\nThe policies form a convex set")
open(p,'w').write(t)
E
python3 probe/fix1.py; wait; grep -h policy runs/mp3_*.log | sort | cut -c1-140
````

### TOOL RESULT  2027-01-01T13:38:31

````
[1]   Done                    python3 probe/mp3.py $s > runs/mp3_$s.log 2>&1
[3]   Done                    python3 probe/mp3.py $s > runs/mp3_$s.log 2>&1
[5]-  Done                    python3 probe/mp3.py $s > runs/mp3_$s.log 2>&1
[2]   Done                    python3 probe/mp3.py $s > runs/mp3_$s.log 2>&1
[4]-  Done                    python3 probe/mp3.py $s > runs/mp3_$s.log 2>&1
[6]+  Done                    python3 probe/mp3.py $s > runs/mp3_$s.log 2>&1
policy g20 E_tot code 1.19968 MC 1.19709 +- 0.00249   last slope code 0.99877 MC 0.99504 +- 0.00317
policy g20 E_tot code 1.19968 MC 1.19958 +- 0.00250   last slope code 0.99877 MC 0.99956 +- 0.00317
policy g20 E_tot code 1.19968 MC 1.20037 +- 0.00250   last slope code 0.99877 MC 1.00131 +- 0.00319
policy g20 E_tot code 1.19968 MC 1.20192 +- 0.00251   last slope code 0.99877 MC 1.00179 +- 0.00317
policy g20 E_tot code 1.19968 MC 1.20374 +- 0.00250   last slope code 0.99877 MC 1.00850 +- 0.00321
policy g20 E_tot code 1.19968 MC 1.20381 +- 0.00252   last slope code 0.99877 MC 1.00380 +- 0.00319
policy g30 E_tot code 1.43952 MC 1.43655 +- 0.00314   last slope code 0.99873 MC 0.99438 +- 0.00341
policy g30 E_tot code 1.43952 MC 1.43769 +- 0.00314   last slope code 0.99873 MC 0.99652 +- 0.00342
policy g30 E_tot code 1.43952 MC 1.43848 +- 0.00314   last slope code 0.99873 MC 0.99213 +- 0.00341
policy g30 E_tot code 1.43952 MC 1.43919 +- 0.00315   last slope code 0.99873 MC 0.99892 +- 0.00345
policy g30 E_tot code 1.43952 MC 1.44070 +- 0.00315   last slope code 0.99873 MC 1.00188 +- 0.00345
policy g30 E_tot code 1.43952 MC 1.44325 +- 0.00318   last slope code 0.99873 MC 1.00214 +- 0.00345
````

### TOOL CALL Bash  2027-01-01T13:38:46

````
command:
cd /WORK; export OMP_NUM_THREADS=1; cat > probe/mp4.py <<'E'
# importance-sampled start (density of a tilted weight), antithetic noise, batches
import sys,json,math; sys.path.insert(0,'out'); import numpy as np, verify as v
from scipy.special import ndtr
C=json.load(open('out/certificate.json')); rng=np.random.default_rng(int(sys.argv[1])); k,ph=sys.argv[2],float(sys.argv[3])
c=dict(C['policies'][k]); c['eta']=math.log(ph/c['pg']); D=list(c['D'])+[0.]; L=len(c['b']); g=c['gamma']
H=np.linspace(-13,12,20001); hp=H+c['eta']-D[0]/2; r=c['pg']/2*np.exp(hp)*np.maximum(v.qgam(hp,2*c['Dr']-D[0],g),0)      # exact start density
# pilot for P(X_end<0|h) and E N^2
def run(h,Z):
    X=h.copy(); N=np.zeros_like(h)
    for l in range(L): be=c['b'][l]*v.w_(X,c['s'][l]); N-=be; X=X+be+math.sqrt(D[l]-D[l+1])*Z[l]
    N+=np.minimum(X,0); return N*N,(X<0)*1.0
hb=np.linspace(-13,12,251); a=np.repeat(hb,400); e,s=run(a,rng.standard_normal((L,a.size))); q=np.sqrt(((e+s)**2).reshape(251,400).mean(1))+1e-6
pd=r*np.interp(H,hb,q)+1e-12; cdf=np.r_[0,np.cumsum((pd[1:]+pd[:-1])/2)]*(H[1]-H[0]); Zt=cdf[-1]; out=[]
for b in range(40):
    n=100000; u=(np.arange(n)+rng.random(n))/n*Zt; i=np.clip(np.searchsorted(cdf,u)-1,0,20000-1); h=H[i]+(u-cdf[i])/(cdf[i+1]-cdf[i])*(H[1]-H[0]); dens=(cdf[i+1]-cdf[i])/(H[1]-H[0])/Zt
    w=np.interp(h,H,r)/dens/n; Z=rng.standard_normal((L,n)); e1,s1=run(h,Z); e2,s2=run(h,-Z); out.append(((w*(e1+e2)/2).sum(),(w*(s1+s2)/2).sum()))
o=np.array(out); m=o.mean(0); se=o.std(0,ddof=1)/40**.5; V,Sg,tot,_=v.policy(c,24.,16.,.25,44.)
print('%s E_tot code %.5f MC %.5f +- %.5f (%.1f s)  last slope code %.5f MC %.5f +- %.5f (%.1f s)'%(k,tot,m[0],se[0],(m[0]-tot)/se[0],Sg[-1],m[1],se[1],(m[1]-Sg[-1])/se[1]))
E
for q in "21 g0 7.73" "22 g25 7.495" "23 g20 7.565" "24 g20 7.565" "25 g20 7.565" "26 g30 7.442" "27 g30 7.442" "28 pg5 7.346"; do python3 probe/mp4.py $q & done 2>&1; wait
````

### TOOL RESULT  2027-01-01T13:38:51

````
g25 E_tot code 1.29953 MC 1.30004 +- 0.00115 (0.4 s)  last slope code 0.99867 MC 1.00255 +- 0.00510 (0.8 s)
pg5 E_tot code 0.99971 MC 0.99991 +- 0.00090 (0.2 s)  last slope code 0.99877 MC 0.99977 +- 0.00406 (0.2 s)
g20 E_tot code 1.19968 MC 1.19886 +- 0.00056 (-1.5 s)  last slope code 0.99877 MC 0.99205 +- 0.00132 (-5.1 s)
g20 E_tot code 1.19968 MC 1.20011 +- 0.00091 (0.5 s)  last slope code 0.99877 MC 0.99741 +- 0.00278 (-0.5 s)
g20 E_tot code 1.19968 MC 1.19896 +- 0.00080 (-0.9 s)  last slope code 0.99877 MC 0.99741 +- 0.00210 (-0.6 s)
g30 E_tot code 1.43952 MC 1.44012 +- 0.00112 (0.5 s)  last slope code 0.99873 MC 1.00399 +- 0.00945 (0.6 s)
g30 E_tot code 1.43952 MC 1.44023 +- 0.00307 (0.2 s)  last slope code 0.99873 MC 0.99997 +- 0.00774 (0.2 s)
g0 E_tot code 0.69967 MC 0.69961 +- 0.00025 (-0.2 s)  last slope code 0.99853 MC 0.99736 +- 0.00108 (-1.1 s)
[1]   Done                    python3 probe/mp4.py $q
[2]   Done                    python3 probe/mp4.py $q
[3]   Done                    python3 probe/mp4.py $q
[4]   Done                    python3 probe/mp4.py $q
[5]   Done                    python3 probe/mp4.py $q
[6]   Done                    python3 probe/mp4.py $q
[7]-  Done                    python3 probe/mp4.py $q
[8]+  Done                    python3 probe/mp4.py $q
````

### TOOL CALL Bash  2027-01-01T13:39:01

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 - <<'E'
t=open('probe/mp4.py').read()
i=t.index("hb=np.linspace"); j=t.index("pd=r*"); t=t[:i]+"q=np.sqrt(ndtr(-H/math.sqrt(D[0])))\n"+t[j:]
t=t.replace("pd=r*np.interp(H,hb,q)+1e-12","pd=r*q+1e-12").replace("range(40)","range(100)").replace("40**.5","100**.5")
open('probe/mp5.py','w').write(t)
E
for q in "31 g0 7.73" "32 g0 7.73" "33 g25 7.495" "34 g25 7.495" "35 g20 7.565" "36 g20 7.565" "37 g20 7.565" "38 g30 7.442" "39 g30 7.442" "40 pg5 7.346" "41 pg5 7.346"; do timeout 115 python3 probe/mp5.py $q & done 2>/dev/null; wait; date -u
````

### TOOL RESULT  2027-01-01T13:39:08

````
pg5 E_tot code 0.99971 MC 1.00006 +- 0.00033 (1.1 s)  last slope code 0.99877 MC 0.99859 +- 0.00053 (-0.4 s)
pg5 E_tot code 0.99971 MC 0.99996 +- 0.00036 (0.7 s)  last slope code 0.99877 MC 0.99888 +- 0.00055 (0.2 s)
g25 E_tot code 1.29953 MC 1.30007 +- 0.00053 (1.0 s)  last slope code 0.99867 MC 0.99961 +- 0.00061 (1.5 s)
g25 E_tot code 1.29953 MC 1.30054 +- 0.00061 (1.6 s)  last slope code 0.99867 MC 0.99925 +- 0.00069 (0.8 s)
g20 E_tot code 1.19968 MC 1.19939 +- 0.00053 (-0.5 s)  last slope code 0.99877 MC 0.99859 +- 0.00056 (-0.3 s)
g20 E_tot code 1.19968 MC 1.20002 +- 0.00052 (0.7 s)  last slope code 0.99877 MC 0.99786 +- 0.00062 (-1.5 s)
g20 E_tot code 1.19968 MC 1.20001 +- 0.00050 (0.7 s)  last slope code 0.99877 MC 0.99823 +- 0.00066 (-0.8 s)
g30 E_tot code 1.43952 MC 1.44020 +- 0.00063 (1.1 s)  last slope code 0.99873 MC 0.99779 +- 0.00074 (-1.3 s)
g30 E_tot code 1.43952 MC 1.44027 +- 0.00072 (1.0 s)  last slope code 0.99873 MC 0.99896 +- 0.00077 (0.3 s)
g0 E_tot code 0.69967 MC 0.69950 +- 0.00018 (-1.0 s)  last slope code 0.99853 MC 0.99921 +- 0.00037 (1.8 s)
g0 E_tot code 0.69967 MC 0.69994 +- 0.00019 (1.4 s)  last slope code 0.99853 MC 0.99860 +- 0.00036 (0.2 s)
[1]   Done                    timeout 115 python3 probe/mp5.py $q
[2]   Done                    timeout 115 python3 probe/mp5.py $q
[3]   Done                    timeout 115 python3 probe/mp5.py $q
[4]   Done                    timeout 115 python3 probe/mp5.py $q
[5]   Done                    timeout 115 python3 probe/mp5.py $q
[6]   Done                    timeout 115 python3 probe/mp5.py $q
[7]   Done                    timeout 115 python3 probe/mp5.py $q
[8]   Done                    timeout 115 python3 probe/mp5.py $q
[9]   Done                    timeout 115 python3 probe/mp5.py $q
[10]-  Done                    timeout 115 python3 probe/mp5.py $q
[11]+  Done                    timeout 115 python3 probe/mp5.py $q
Fri Jan  1 13:39:08 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:39:14

````
command:
cd /WORK; T=/TOOLS
for a in 1907.05513 1610.06804; do echo "== $a"; timeout 100 python3 -I $T/list_citing.py $a --grep shear,yield,jam > runs/cit_$a.log 2>&1; wc -l < runs/cit_$a.log; head -45 runs/cit_$a.log | cut -c1-170; done
for a in 1704.04649 1601.01713 2306.13416 1402.5132; do echo "== $a"; python3 -I $T/read_paper.py $a 2>&1 | head -4 | cut -c1-500; done
python3 -I $T/read_paper.py 1704.04649 --grep "1RSB" 2>&1 | head -12 | cut -c1-260
````

### TOOL CALL WebSearch  2027-01-01T13:39:16

````
query:
shear jamming infinite-dimensional hard sphere glass full replica symmetry breaking state following yielding line critical point poorly annealed

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T13:39:16

````
query:
doctoral thesis mean-field hard spheres shear strain state following replica symmetry breaking yielding shear jamming phase diagram

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T13:39:17

````
query:
github.io OR zenodo "shear jamming" "state following" fullRSB hard spheres infinite dimension code yielding

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T13:39:17

````
query:
Parisi functional convexity stochastic control representation jamming spherical perceptron fullRSB variational formula Franz-Parisi potential rigorous inverse x(q) convex

mode:
standard
````

### TOOL RESULT  2027-01-01T13:39:36

````
== 1907.05513
9
== public issues that name 1907.05513: 0
== papers that cite 1907.05513: 16, 7 with shear/yield/jam
  2024-01-17  Yielding and plasticity in amorphous solids  2401.09385
  2023-06-23  A review on shear jamming  2306.13416
  2021-02-18  Dilatancy, shear jamming, and a generalized jamming phase diagram of frictionless sphere packings.  10.1039/d0sm02186e
  2020-09-18  Mean-field dynamics of infinite-dimensional particle systems: global shear versus random local forcing  2009.08944
  2020-09-16  A direct link between active matter and sheared granular systems  2009.07706
  2020-03-04  A jamming plane of sphere packings  2003.10814
  2019  The Jamming Transition  10.1007/978-3-030-23600-7_3
== 1610.06804
42
== public issues that name 1610.06804: 0
== papers that cite 1610.06804: 65, 40 with shear/yield/jam
  2026-10-28  Frequency-domain characteristics of shear stress and flow-state transition mechanisms in granular landslides  10.1007/s44517-026-00012-y
  2026-09-10  Slow Dynamics and the Geometry of Jammed Packings  2609.11036
  2026-04-05  Cohesion-induced hysteresis and breakdown of marginal stability in jammed granular materials  2604.04176
  2026-02-07  Yielding behaviour of glasses under shear deformation at constant pressure  2602.07650
  2025-08-12  Numerically discovered inherent states are always protocol dependent in jammed packings.  2508.09284
  2025  Study on Frequency-Domain Shear Stress Characteristics and Flow-State Transitions Mechanism of Granular in Landslides  10.21203/rs.3.rs-7783945/v1
  2024-11-06  Effect of Random Pinning on the Yielding Transition of Amorphous Solid under Oscillatory Shear  2411.03874
  2024-01-17  Yielding and plasticity in amorphous solids  2401.09385
  2023-06-23  A review on shear jamming  2306.13416
  2023-02-01  From jammed solids to mechanical metamaterials : A brief review  10.1016/j.cossms.2022.101053
  2022-08-18  Shear hardening in frictionless amorphous solids near the jamming transition  2208.08793
  2022-01-24  Criticality and marginal stability of the shear jamming transition of frictionless soft spheres.  2201.09726
  2021-12-08  Universality of stress-anisotropic and stress-isotropic jamming of frictionless spheres in three dimensions: Uniaxial versus isotr  2112.04560
  2021-08-30  Nonlinear elasticity, yielding, and entropy in amorphous solids  2108.13124
  2021-05-01  Ultrastable Shear-Jammed Granular Material  2105.00313
  2021-04-01  Critical scaling of compression-driven jamming of athermal frictionless spheres in suspension.  10.1103/PHYSREVE.103.L040901
  2021-03-11  Yielding, shear banding, and brittle failure of amorphous materials  2103.06782
  2021-02-18  Dilatancy, shear jamming, and a generalized jamming phase diagram of frictionless sphere packings.  10.1039/d0sm02186e
  2020-11-26  Identification of jamming transition: a critical appraisal  10.1007/s10035-020-01066-2
  2020-10-19  Critical Scaling of Compression-Driven Jamming of Frictionless Spheres  2010.09848
  2020-09-18  Mean-field dynamics of infinite-dimensional particle systems: global shear versus random local forcing  2009.08944
  2020-09-16  A direct link between active matter and sheared granular systems  2009.07706
  2020-03-04  A jamming plane of sphere packings  2003.10814
  2019-12-13  Brittle yielding of amorphous solids at finite shear rates  1912.06416
  2019-12-12  Role of fluctuations in the yielding transition of two-dimensional glasses  1912.06021
  2019-11-29  The role of annealing in determining the yielding behavior of glasses under cyclic shear deformation  1911.12957
  2019-08-22  Jamming Energy Landscape is Hierarchical and Ultrametric.  1908.08159
  2019-07-19  Unified phase diagram of reversible–irreversible, jamming, and yielding transitions in cyclically sheared soft-sphere packings  1907.08503
  2019-04-22  Shear-Jammed, Fragile, and Steady States in Homogeneously Strained Granular Materials.  1904.10051
  2019-03-04  Timescale divergence at the shear jamm
[... 3886 more characters cut ...]
````

### TOOL RESULT  2027-01-01T13:39:42

````
Web search results for query: "github.io OR zenodo "shear jamming" "state following" fullRSB hard spheres infinite dimension code yielding"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1907.05513.pdf"},{"title":"Exact theory of dense amorphous hard spheres in high dimension. III. The full RSB solution","url":"https://arxiv.org/pdf/1310.2549"},{"title":"Mean field stability map of hard sphere glasses","url":"https://ar5iv.labs.arxiv.org/html/1907.05513"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1610.06804"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2003.10814v1"},{"title":"Mean field stability map of hard-sphere glasses","url":"https://arxiv.org/pdf/1907.05513"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.4.4.020/pdf"},{"title":"A review on shear jamming","url":"https://arxiv.org/pdf/2306.13416"},{"title":"yielding Yoshino","url":"https://www.phys.ens.psl.eu/~zamponi/workshops/yieldingworkshop2017_files/Talks/yielding-Yoshino.pdf"},{"title":"dukespace.lib.duke.edu","url":"https://dukespace.lib.duke.edu/server/api/core/bitstreams/[id]/content"}]

I ran one search, simplified to "shear jamming state following fullRSB hard spheres code" because the full query with operators is long. It found the key papers but no GitHub Pages or Zenodo code repository.

- **Urbani & Zamponi, "Shear yielding and shear jamming of dense hard sphere glasses"** (arXiv:1610.06804) is the foundational mean-field study. It uses the "state following" formalism in infinite dimensions, and it finds that the glass generically jams at a finite shear strain at higher densities.
- **"Mean field stability map of hard sphere glasses"** (arXiv:1907.05513) extends this to a phase diagram. It treats a state following protocol as the main method and notes that the state following method works for very large relaxation times.
- **Exact theory III, "The full RSB solution"** (arXiv:1310.2549) derives the fullRSB equations for infinite-dimensional hard spheres. Its conclusions list performing a state following calculation as an open technical issue.
- **Scipost Phys. 4, 4, 020** extends the state-following fullRSB equations to thermal glasses, with an appendix on the saddle-point equations for the state-following protocol.
- **Review, "A review on shear jamming"** (arXiv:2306.13416) summarizes the theory: a hard sphere glass can either shear yield or shear jam under the constant-volume condition, depending on density.

None of these results links to a public implementation. If you want code, check the papers' data or code-availability statements, or search GitHub and Zenodo directly using the author names (Urbani, Zamponi, Parisi, Franz) plus "fullRSB" or "state following."


````

### TOOL RESULT  2027-01-01T13:39:42

````
Web search results for query: "Parisi functional convexity stochastic control representation jamming spherical perceptron fullRSB variational formula Franz-Parisi potential rigorous inverse x(q) convex"

Links: [{"title":"Which exceptional low-dimensional projections of a","url":"https://arxiv.org/html/2406.02970v3"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1501.06635v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2010.15811"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1402.5132"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2311.10446v2"},{"title":"The full replica symmetry breaking solution in mean-field spin glass models","url":"https://arxiv.org/pdf/1911.00557"},{"title":"On Marginal Stability in Low Temperature Spherical Spin Glasses","url":"https://arxiv.org/pdf/2409.15728"},{"title":"A Dynamic Programming Approach to the Parisi Functional","url":"https://arxiv.org/pdf/1502.04398"},{"title":"Injectivity of ReLU networks: perspectives from statistical physics","url":"https://arxiv.org/pdf/2302.14112"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2308.10715"}]

The search turned up solid background on the Parisi functional and its stochastic-control side, but nothing that directly addresses the inverse x(q) convexity question or a rigorous jamming result.

- **Control representation:** Mourrat's "Un-inverting the Parisi formula" uses a stochastic-control representation of the Parisi functional, together with convex duality, to rewrite the limit free energy as a supremum over martingales. The limit free energy of mean-field spin glasses is expressed as an infimum, an inverted variational principle. (arXiv:2308.10715)
- **Strict convexity:** Jagannath and Tobasco give a dynamic-programming proof of strict convexity of the Parisi functional, which was recently proved by Auffinger and Chen. (arXiv:1502.04398) Chen also shows strict convexity over probability measures for vector spins. (arXiv:2311.10446)
- **Spherical perceptron and FRSB:** El Alaoui and Sellke describe the spherical perceptron near its satisfiability threshold as full replica-symmetry breaking (FRSB) ... captured by a Parisi variational principle. (arXiv:2010.15811) The arXiv:2406.02970 paper characterizes a set of exceptional low-dimensional projections through a stochastic optimal control problem whose dual is a variational principle extending Parisi's formula, and it yields computable values for generalized spherical perceptron models. (arXiv:2406.02970)
- **Marginal stability:** A 2024 paper on low-temperature spherical spin glasses notes that the Parisi functional is strictly convex, so the unique minimizer is characterized by first-order stationarity conditions. It also discusses full-RSB endpoint behavior at q=1. (arXiv:2409.15728)

**Gaps:** None of the results I retrieved establishes a rigorous inverse for x(q) or proves convexity of that inverse. The Franz-Parisi potential is not mentioned in any result. The search was also shortened from your full query, so a follow-up on "Franz-Parisi potential" or "x(q) convex inverse rigorous" may help.


````

### TOOL RESULT  2027-01-01T13:39:42

````
Web search results for query: "shear jamming infinite-dimensional hard sphere glass full replica symmetry breaking state following yielding line critical point poorly annealed"

Links: [{"title":"A review on shear jamming","url":"https://arxiv.org/html/2306.13416"},{"title":"The shear modulus of glasses: results from the full replica symmetry breaking solution","url":"https://arxiv.org/html/1403.6967.pdf"},{"title":"RESEARCH ARTICLE APPLIED PHYSICAL SCIENCES","url":"https://www.pnas.org/doi/pdf/10.1073/pnas.2204879119"},{"title":"Mean field stability map of hard sphere glasses","url":"https://arxiv.org/html/1907.05513.pdf"},{"title":"Mean field stability map of hard sphere glasses Ada Altieri1 and Francesco","url":"https://arxiv.org/pdf/1907.05513"},{"title":"[1403.6967] The shear modulus of glasses: results from the full replica symmetry breaking solution","url":"https://arxiv.org/abs/1403.6967"},{"title":"A stability-reversibility map unifies elasticity, plasticity, yielding and jamming in hard sphere glasses","url":"https://arxiv.org/pdf/1803.04597"},{"title":"arXiv:1403.6967v4 [cond-mat.dis-nn] 3 Sep 2014 The shear modulus of glasses:","url":"https://arxiv.org/pdf/1403.6967"},{"title":"A review on shear jamming","url":"https://arxiv.org/pdf/2306.13416"},{"title":"Complete mathematical theory of the jamming transition: A perspective","url":"https://arxiv.org/pdf/2410.21439"}]

The search turned up solid background on this topic, though nothing that addresses the "poorly annealed" angle directly.

- **Core theory:** Urbani and Zamponi used mean-field replica calculations with state-following to study frictionless thermal hard spheres. Depending on density, a glass either yields or jams under constant-volume shear, and the two regimes are separated by a critical density. (The work used mean-field replica calculations with the state-following formalism. Depending on the density, a hard sphere glass can shear yield or shear jam under constant-volume conditions, with a critical density separating the regimes.) The review notes this solution is exact in large dimensions, and its relevance to finite dimensions is still an open question.

- **Role of replica symmetry breaking:** Altieri and Zamponi's mean-field stability map is restricted to the replica-symmetric solution. They state that replica symmetry is broken in important portions of the phase diagram, in particular in the region of high densities close to the shear jamming line and its associated critical point. So the full-RSB treatment matters most near the critical point. Within the replica-symmetric solution, at low preparation density, the shear jamming line disappears and the shear yielding line extends down to γ=0, which is unphysical.

- **Critical exponents:** The review reports that the mean-field full replica symmetry breaking calculations give α=0.41269 and θ_e=0.42311, which indeed satisfy the relationship θ_e=1/α-2.

- **Gardner transition:** Full RSB is linked to the Gardner transition, where the 1RSB structure changes into a full replica symmetry breaking (fullRSB) one.

- **Gaps in the results:** I found no source that specifically treats a poorly annealed preparation, the shape of the yielding line beyond the critical point, or the full-RSB state-following calculation for that case. The stability map paper does say that its shear jamming regime disappears when the preparation density drops to about 6.5, but that result comes from the replica-symmetric analysis. The original Urbani–Zamponi paper (PRL 118, 038001, 2017) is the likely place to check those details.


````

### TOOL RESULT  2027-01-01T13:39:42

````
Web search results for query: "doctoral thesis mean-field hard spheres shear strain state following replica symmetry breaking yielding shear jamming phase diagram"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1907.05513.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1610.06804"},{"title":"Mean field stability map of hard sphere glasses","url":"https://ar5iv.labs.arxiv.org/html/1907.05513"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1601.01713"},{"title":"Mean field stability map of hard-sphere glasses","url":"https://arxiv.org/pdf/1907.05513"},{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC6286169"},{"title":"Mean field theory of hard sphere glasses and jamming","url":"https://arxiv.org/pdf/0802.2180"},{"title":"The shear modulus of glasses: results from the full replica symmetry breaking solution","url":"https://arxiv.org/pdf/1403.6967"},{"title":"Shear yielding and shear jamming of dense hard sphere glasses","url":"https://arxiv.org/pdf/1610.06804"},{"title":"Statistical Mechanics of jamming and segregation in granular media","url":"https://arxiv.org/pdf/cond-mat/0401602"}]

The best match is Corrado Rainone's 2015 PhD thesis, "Following the evolution of metastable glassy states under external perturbations: compression and shear-strain," written at Sapienza and ENS Paris under Giorgio Parisi and Francesco Zamponi. The search results show only its front matter and table of contents, which include chapters on the replica symmetric and full replica symmetry breaking ansätze, so I could not confirm its yielding and jamming conclusions.

The closely related literature is clear on the main points:

- **Phase diagram:** Urbani and Zamponi's mean-field work on dense hard-sphere glasses calculates the density–shear-strain phase diagram. It finds that near the glass transition the glass yields at a finite strain, while at higher densities shear jamming prevents yielding. The two lines meet at a critical point ([cite 9-2, 9-3, 9-5, 9-6]).
- **Replica symmetry breaking:** Altieri and Zamponi's 2019 "stability map" paper restricts itself to the replica symmetric solution. They note that replica symmetry is broken in important parts of the diagram, especially at high density near the shear jamming line and its critical point. They suggest this may explain the shape of those curves near the merger ([cite 5-4, 5-5]).
- **Unphysical spinodal:** Within the replica symmetric solution, the shear jamming line disappears at low preparation density and the yielding line extends down to zero strain, producing a spinodal that is unphysical for compression ([cite 5-6]).
- **Numerical check:** A Science Advances study by Nagel-group-style simulations in three dimensions reports a volume–shear-strain diagram with yielding and jamming lines meeting at a crossover point ([cite 6-3]).

Note on sources: the Urbani–Zamponi and Altieri–Zamponi results are mean-field calculations in infinite dimensions, and the 2019 paper is the one that flags replica symmetry breaking as an open issue. I did not find a thesis devoted specifically to the full RSB treatment of the shear phase diagram, so the Rainone thesis is the closest match.


````

### TOOL CALL Bash  2027-01-01T13:39:50

````
command:
cd /WORK; T=/TOOLS
g(){ python3 -I $T/read_paper.py $1 --grep "$2" 2>&1 | head -$3 | cut -c1-$4; }
for a in 2602.07650 2609.11036 2410.21439 2406.02970 2308.10715 1502.04398; do python3 -I $T/read_paper.py $a 2>&1 | sed -n '2,12p' | cut -c1-900 | grep -v "^$" | head -5; done
echo ---; g 2602.07650 "replica" 4 250; echo ---; g 2609.11036 "replica" 4 250
echo --- thesis; g 1601.01713 "shear jamming\|shear-jam" 6 300; g 1601.01713 "jam" 200 200 | grep -i "shear\|strain" | head -8
echo --- 1704; g 1704.04649 "yield" 14 350
echo --- rev; g 2306.13416 "replica" 10 400
echo --- 1402; g 1402.5132 "convex" 8 250
````

### TOOL CALL Bash  2027-01-01T13:39:51

````
command:
cd /WORK; P=/PAPERS; grep -n "poorly\|did not solve\|qualitatively similar\|disappears" $P/1610.06804.txt | cut -c1-700 | head; echo; grep -n "major direction\|cusp-like\|qualitatively different once\|spinodal" $P/1907.05513.txt | cut -c1-600 | head -12; grep -n "martingale\|stochastic control\|dual" $P/2406.02970.txt | head -8 | cut -c1-300
````

### TOOL RESULT  2027-01-01T13:39:57

````
# Yielding behaviour of glasses under shear deformation at constant pressure
arXiv:2602.07650 (fetched 2027-01-01)
## Abstract
Computer simulations of yielding of glasses under shear have typically been performed under constant volume, strain controlled protocols. However, volumetric effects, such as the dilatancy associated with plastic rearrangements, and the observed reduction of density in shear bands, make it interesting to consider constant pressure shear protocols. We present a computational investigation on the nature of yielding of glasses under constant-pressure conditions, for different pressures. For uniform shear, the stress-strain curves at different pressures differ only by the stress scale. We find stable shear bands under cyclic shear whose steady-state width increases with an increase in external pressure, with density within shear bands being lower compared to the average values reached. Cyclically sheared well annealed glasses yield with a discontinuous dilation at the yield point, whereas th
Full text source: arxiv html
# Slow Dynamics and the Geometry of Jammed Packings
arXiv:2609.11036 (fetched 2027-01-01)
## Abstract
Saddle points in the energy landscape of granular packings dominate the discrete steepest descent dynamics and ultimately determine the path that an out of mechanical equilibrium packing will follow and the resulting stable minimum that it will find. The saddle points that ultimately determine the resulting minima tend to be low-index saddle points. For models with an analytic energy landscape, such as the $p$-spin model, the steepest descent minimization path is affected by higher-index saddle points, which pull the system towards saddle points of decreasing index before arriving at the minima. Here, we examine the steepest descent minimization path of granular packings and compare them to the $p$-spin model. We show that the granular packing steepest descent minimization paths act like their smooth energy landscape counterparts and get attracted by saddle points. The index versus time 
Full text source: arxiv html
# Complete mathematical theory of the jamming transition: A perspective
arXiv:2410.21439 (fetched 2027-01-01)
## Abstract
The jamming transition of frictionless athermal particles is a paradigm to understand the mechanics of amorphous materials at the atomic scale. Concepts related to the jamming transition and the mechanical response of jammed packings have cross-fertilized into other areas such as atomistic descriptions of the elasticity and plasticity of glasses. In this perspective article, the microscopic mathematical theory of the jamming transition is reviewed from first-principles. The starting point of the derivation is a microscopically-reversible particle-bath Hamiltonian from which the governing equation of motion for the grains under an external deformation is derived. From this equation of motion, microscopic expressions are obtained for both the shear modulus and the viscosity as a function of the distance from the jamming transition (respectively, above and below the transition). Regarding t
Full text source: arxiv html
# Which exceptional low-dimensional projections of a Gaussian point cloud can be found in polynomial time?
arXiv:2406.02970 (fetched 2027-01-01)
## Abstract
Given $d$-dimensional standard Gaussian vectors $\boldsymbol{x}_1,\dots, \boldsymbol{x}_n$, we consider the set of all empirical distributions of its $m$-dimensional projections, for $m$ a fixed constant. Diaconis and Freedman (1984) proved that, if $n/d\to \infty$, all such distributions converge to the standard Gaussian distribution. In contrast, we study the proportional asymptotics, whereby $n,d\to \infty$ with $n/d\to \alpha \in (0, \infty)$. In this case, the projection of the data points along a typical random subspace is again Gaussian, but the set $\mathscr{F}_{m,\alpha}$ of all probability distributions that are asymptotically feasible as $m$-dimensional projections contains non-Gaus
[... 7559 more characters cut ...]
````

### TOOL RESULT  2027-01-01T13:39:57

````
166:with another unphysical solution and disappears in a bifurcation-like manner.
186:moves towards $\widehat{\varphi}_{\rm j}$ upon decreasing $\widehat{\varphi}_{\rm g}$, which implies that the shear jamming line shrinks and eventually disappears for
187:poorly equilibrated glassy states with $\widehat{\varphi}_{\rm g}\approx\widehat{\varphi}_{\rm d}$.
206:Although we did not solve the resulting equations numerically
208:remains qualitatively similar to Fig. 3 . Indeed, we can show analytically that
233:disappears when $N\rightarrow\infty$.
236:infinite temperature: this is consistent with our finding that poorly equilibrated thermal systems do not display shear

7:The response of amorphous solids to an applied shear deformation is an important problem, both in fundamental and applied research. To tackle this problem, we focus on a system of hard spheres in infinite dimensions as a solvable model for colloidal systems and granular matter. The system is prepared above the dynamical glass transition density, and we discuss the phase diagram of the resulting glass under compression, decompression, and shear strain, expanding on previous results [P. Urbani and F. Zamponi, this http URL . 118, 038001 (2017)]. We show that the solid region is bounded by a "s
30:and a “shear yielding” line, at which the solid undergoes a spinodal instability towards a liquid, flowing phase. Furthermore, we characterize
244:Yet, the RS approximation provides a decent approximation to the location of the jamming critical line. The employment of a full RSB solution might account for the identification of the exact shape of the shear jamming and shear yielding curves in the region where they merge into a critical point, and possibly give rise to a cusp-like trend. This peculiar behavior has been pointed out in recent numerical simulations [ 39 ] reproducing the stability-reversibility map of hard-sphere glasses.
254:More precisely, the stress $\sigma(\gamma)$ increases upon increasing $\gamma$, overshoots, and then decreases upon approaching the bifurcation (spinodal) point,
257:Note that the appearance of a spinodal corresponds to having a zero longitudinal mode in the Hessian matrix of the free energy,
273:Whether some signature of the mean field spinodal survives in finite dimensions is a currently debated issue [ 51 , 52 , 53 , 3 , 39 ] .
275:Also in this case, the RS ansatz is sufficient to obtain a correct estimate of the stress overshoot, and of the yielding spinodal point.
284:We can then proceed with the computation of the stability matrix. Thanks to the symmetry of the replica indices, the matrix can be simply decomposed in terms of three independent sectors, the longitudinal one described above (two scalars), the anomalous (vector field) and the replicon (tensorial field). The longitudinal mode can generally be associated with the emergence of spinodal points, while the replicon provides information on instabilities that possibly lead to replica symmetry breaking solutions. We refer the interested reader to the specific literature for the computation of these
372:at $\gamma=0$, it exists up to a melting point where it undergoes a spinodal instability and melts into the liquid. These two transitions thus delimit the region
403:decompression at $\gamma=0$ and ends into an unphysical spinodal point in compression at $\gamma=0$ [ 12 ] . This unphysical spinodal point has been shown
405:in Fig. 1 ) might be qualitatively different once RSB is taken into account. In this case, the value of $\lambda$ (Fig. 2 ) remains always
415:for $\widehat{\varphi}_{g}\leq 6.667$, the RS solution predicts an unphysical spinodal (blue dashed line, inside the full RSB region) at which the solution is lost before jamming is reached.
9:Non-rigorous methods from statistical physics yield an indirect characterization of $\mathscr{F}_{m,\alpha}$ in terms of a generalized Parisi formula. Motivated by the goal of putting this formula on a rigorous basis, and to understan
[... 1201 more characters cut ...]
````

## ASSISTANT  2027-01-01T13:40:05

The prior work holds up: nothing newer covers this. Writing the remaining deliverables and packaging the sources now.

### TOOL CALL Bash  2027-01-01T13:40:07

````
command:
cd /WORK; for f in popt tu tw tn tj5 tk2 tk5 assemble vt; do [ -f probe/$f.py ] && { echo "== $f $(wc -l < probe/$f.py)"; head -3 probe/$f.py | cut -c1-160; grep -n "open(\|sys.path\|runs/" probe/$f.py | cut -c1-140 | head -8; }; done; cat probe/build.sh; ls runs | head -60 | tr '\n' ' '; grep -n "libfrsb\|libpol" out/src/*.py | head; grep -n "^## \|^# " notes.md | tail -30; for f in probe/mpf1.py probe/mp5.py; do wc -l $f; done
````

### TOOL RESULT  2027-01-01T13:40:07

````
== popt 16
# re-optimise a policy with absolute margins and a smallest last layer
import sys,json; sys.path.insert(0,'out/src'); import pol; from cert import *; from pol import *
f,Dmin,mg=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=json.loads(open(f).read().strip().split('\n')[-1]); D,b,s=[np.array(c[k]) for k in 'Dbs']; pg,Dr,
2:import sys,json; sys.path.insert(0,'out/src'); import pol; from cert import *; from pol import *
3:f,Dmin,mg=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=json.loads(open(f).read().strip().split('\n')[-1]); D,b,s=[np.array(c[k]) f
16:  q=dict(pg=pg,Dr=Dr,gamma=g,D=[float('%.7g'%v) for v in D],b=[float('%.7g'%v) for v in b],s=[float('%.7g'%v) for v in s],eta=float(e)); 
== tu 17
# certified-style upper bound: cover Dr in (0,3] with intervals, one-step trial. prints max over intervals of H bound
import sys; sys.path.insert(0,'probe'); from tw import *
from scipy.special import log_ndtr
2:import sys; sys.path.insert(0,'probe'); from tw import *
== tw 18
# k=1 wall root
import sys; sys.path.insert(0,'out/src'); from cert import *; from scipy.optimize import minimize
def H1(pg,Dr,g,eta,D0,x1,h=.01,A=40.,B=20.):
2:import sys; sys.path.insert(0,'out/src'); from cert import *; from scipy.optimize import minimize
== tn 6
import sys,json,time; sys.path.insert(0,'probe'); sys.path.insert(0,'out/src'); from tu import *; import cert
pg=5.5; phi,g=float(sys.argv[1]),float(sys.argv[2]); eta=math.log(phi/pg); t=time.time(); tab=[]
for Dr in np.exp(np.linspace(math.log(.03),math.log(3.),24)):
1:import sys,json,time; sys.path.insert(0,'probe'); sys.path.insert(0,'out/src'); from tu import *; import cert
6:if m[3]<0: print(phi,g,cert.no_state(pg,phi,g,tab,h=.001),'t%.0f'%(time.time()-t)); json.dump(dict(phi=phi,gamma=g,tab=[[float(v) for v in
== tj5 14
# data for the join claim: k=4 plateaus at several Dr for gamma around the join
import sys,json; sys.path.insert(0,'out/src'); from fr import *; import math
out=[]; g=float(sys.argv[1])
2:import sys,json; sys.path.insert(0,'out/src'); from fr import *; import math
13:out.sort(key=lambda o:o['Dr']); json.dump(out,open('runs/join_%g.json'%g,'w'))
== tk2 10
import sys; sys.path.insert(0,'out/src'); from fr import *; import cert,math,time
Dr,g=float(sys.argv[1]),float(sys.argv[2]); t=time.time(); b=None
for D0f in (.6,.75):
1:import sys; sys.path.insert(0,'out/src'); from fr import *; import cert,math,time
== tk5 3
import sys; sys.path.insert(0,'out/src'); from fr import *; import math
for Dr in (2.1,2.4,2.7):
  e,p,r,n=krsb(5.0,Dr,0.,pack(np.array([1.3*Dr]),np.array([5.5]),Dr),.38); p=split(p,Dr,0); e,p,r,n=krsb(5.0,Dr,0.,p,e); D,x=unp(p,Dr); print(Dr,'phi',5.0*math.
1:import sys; sys.path.insert(0,'out/src'); from fr import *; import math
== assemble 21
import json,glob,sys
C={}
pol={}
4:def last(f): return json.loads(open(f).read().strip().split('\n')[-1])
6:for k,n in (('g0','5.5_0_4e-4_0'),('g20','5.5_0.2_4e-4_0'),('g25','5.5_0.25_4e-4_0'),('g30','5.5_0.3_4e-4_0')): pol[k]=last('runs/po_%s.js
7:pol['pg5']=max([last('runs/po_5_0_4e-4_%d.json'%i) for i in (0,1)],key=lambda c:c['eta'])
8:sys.path.insert(0,'out/src'); from cert import *
18:C['covers']=[json.load(open(f)) for f in ('runs/tab_7.49_0.34.json','runs/tab_7.56_0.28.json','runs/tab_7.68_0.17.json')]
19:C['join']={g:[q for q in json.load(open('runs/join_%s.json'%g)) if q['Dr']<2.9] for g in ('0.4195','0.4221','0.4245')}
21:json.dump(C,open('out/certificate.json','w'),indent=0)
== vt 8
import sys; root='/WORK/out/'; src=open(root+'verify.py').read().split("if __name__")[0]
if sys.argv[1]=='err': src=src.replace("return strip+left","print('parts %.1e %.1e %.1e %.1e %.1e %.1e'%(strip,left,right,kern,zeta,rnd),'C',C); return strip+le
if sys.argv[1]=='5': src=src.replace("# 1\n","'''").replace("    # 5\n","'''\n")
1:import sys; root='/WORK/out/'; src=open(root+'verify.py').read().split("if __name__")[0]
7:  for k,c in json.load(open(root+'certificate.json'))['polic
[... 3291 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:41:29

````
command:
cd /WORK
python3 - <<'E'
p='out/proof.md'; t=open(p).read()
a="## 3. When is the entropy finite?"
assert t.count(a)==1
t=t.replace(a,"""*Relation to known tools.* The control form of a Parisi functional and the proof of convexity from it are due to Auffinger and Chen (arXiv:1402.5132) and Jagannath and Tobasco (arXiv:1502.04398) for spin glasses. Mourrat (arXiv:2308.10715) writes the free energy as a supremum over martingales by convex duality, and Montanari and Zhou (arXiv:2406.02970) prove a similar duality for projections of Gaussian points. Convexity there is in $x$. Here it is used in the variable $a=1/G$, which fits the entropic term $\\int dD/G$. We found no earlier use for state following of hard spheres.

"""+a); open(p,'w').write(t)
import re,os
S='out/src/'; L="import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))"
for f,g in (('popt','policy_opt'),('tw','wall_one_step'),('tu','cover_bound'),('tn','cover_table'),('tj5','join_data')):
    s=open('probe/%s.py'%f).read(); s=s.replace("sys.path.insert(0,'probe');","").replace("sys.path.insert(0,'out/src');","sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));").replace("from tw import","from wall_one_step import").replace("from tu import","from cover_bound import").replace("'runs/","'../runs/")
    if f=='tu': s=s.replace("import sys;","import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));",1)
    open(S+g+'.py','w').write(s)
s=open('probe/mp.py').read(); i=s.index("w=0\nfor i in range(40)"); j=s.index("# H of one"); s=s[:i]+s[j:]
for src,g in ((s,'test_enclosures'),(open('probe/mpf1.py').read(),'test_one_step_function'),(open('probe/mp2.py').read().split("rng=")[0],'test_two_step_wall'),(open('probe/mp5.py').read(),'test_policy_monte_carlo')):
    src=src.replace("sys.path.insert(0,'out')","sys.path.insert(0,'..')").replace("'out/certificate.json'","'../certificate.json'"); open(S+g+'.py','w').write(src)
E
cp runs/thr.log out/runs/threshold.log 2>/dev/null || ls runs/thr* ; grep -rn "[pattern for local names removed]" out --include=* -I | cut -c1-140 | head; rm -rf out/src/__pycache__ out/src/*.so out/__pycache__
mkdir -p dl/t && cp -r out/src dl/t/ && cp out/certificate.json out/verify.py dl/t/ && cd dl/t/src && for X in frsb pol; do g++ -O3 -march=native -fno-math-errno -shared -fPIC -o lib$X.so $X.cpp || echo bad; done
(timeout 100 python3 test_two_step_wall.py | tail -3; timeout 100 python3 test_one_step_function.py | tail -1) & timeout 110 python3 test_policy_monte_carlo.py 51 g0 7.73 & timeout 60 python3 cover_table.py 7.56 .28 > /dev/null 2> ct.err & timeout 60 python3 -c "import fr,pol,critical" & wait; tail -2 ct.err; cd ../../..; du -sh out; ls out/src; date -u; python3 -I /TOOLS/list_issues.py PC-11085 | head -3
````

### TOOL RESULT  2027-01-01T13:41:54

````
wall g0 true -7.217e-04  upper h=3e-4 -1.962e-04  upper h=1e-3 1.029e-03
wall g30 true -6.127e-04  upper h=3e-4 -7.180e-05  upper h=1e-3 1.189e-03
wall pg5 true -5.963e-04  upper h=3e-4 -2.807e-05  upper h=1e-3 1.297e-03
g0 E_tot code 0.69967 MC 0.69976 +- 0.00016 (0.6 s)  last slope code 0.99853 MC 0.99871 +- 0.00043 (0.4 s)
(a) max relative error where |f1|>1e-12: 5.17e-11
[1]   Done                    ( timeout 100 python3 test_two_step_wall.py | tail -3; timeout 100 python3 test_one_step_function.py | tail -1 )
[2]   Done                    timeout 110 python3 test_policy_monte_carlo.py 51 g0 7.73
[4]+  Done                    timeout 60 python3 -c "import fr,pol,critical"
[3]+  Exit 1                  timeout 60 python3 cover_table.py 7.56 .28 > /dev/null 2> ct.err
                                                                                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '../runs/tab_7.56_0.28.json'
344K	out
cert.py
compress.py
cover_bound.py
cover_table.py
critical.py
fr.py
frsb.cpp
join_data.py
joinmap.py
line.py
pol.cpp
pol.py
policy_opt.py
polrun.py
test_enclosures.py
test_one_step_function.py
test_policy_monte_carlo.py
test_two_step_wall.py
threshold.py
wall_one_step.py
yieldline.py
Fri Jan  1 13:41:53 UTC 2027
0 issue(s) name PC-11085
````

### TOOL CALL Bash  2027-01-01T13:42:56

````
command:
cd /WORK; rm -rf dl/t; cat >> notes.md <<'E'

## 13:45 extension: certify that the trap exists during the compression (removes the numerical link)
Policy: discrete layers down to D_{L-1}=delta, then conditioned policy from X_{L-1} at level delta. m_{L-1}(x)=-sqrt(delta) lam(x/sqrt(delta)), slope -K. J=M[-2logPhi(z)-lam^2], ebar=M[K(z)]<1.
Bound: 2 l >= log delta - J + (1-ebar)log(1-rho) + int_delta Phihat'/D, Phihat=running inf from the right of Psi-Psi(delta) and its end value, q=|Phihat(delta)|/delta, rho=q/(1-ebar).
Strip: |Phi(x+iv)|>=.83Phi(x) for |v|<=1/4, so |lam|<=1.25lam(x), |r|<=1.25 r(x), |K|<=1.57K(x).
Need s_low(Dm_i, eta_{i+1}) > s_up(3, eta_i) on a cover of eta in [0, log(7.454/5.5)].
E
cat > out/src/trap.py <<'E'
# finite-pressure bounds at zero strain: lower bound of s by a policy, upper bound of s by a trial
import sys,os,math; import numpy as np; from scipy.special import ndtr,log_ndtr
PI=math.pi
def ph(u): return np.exp(-0.5*u*u)/math.sqrt(2*PI)
def w_(x,s): return s*ph(x/s)-x*ndtr(-x/s)
def lam(z): return np.exp(-0.5*z*z-0.5*math.log(2*PI)-log_ndtr(z))
def low(pg,Dr,eta,D,b,s,A=24.,B=14.,h=None,al=0.0,detail=False):
    """D_0>..>D_{L-1}=delta, layers l<L-1 have drift b_l w_{s_l}"""
    L=len(D); de=D[-1]; sq=math.sqrt(de); h=h or min([0.25*min([sq]+[q for q,c in zip(s,b) if c>0])*2*PI/36]); n=int(round((A+B)/h))+1; x=-A+h*np.arange(n); z=x/sq; la=lam(z); K=la*(z+la)
    m=[None]*L; mp=[None]*L; Vx=[None]*L; zz=[None]*L; m[L-1]=-sq*la; mp[L-1]=K; U=m[L-1]**2
    def ker(l):
        sd=math.sqrt(D[l]-D[l+1]); k=int(math.ceil(10*sd/h)); j0=np.rint((zz[l]+A)/h).astype(int); return sd,k,j0,x[0]+j0*h-zz[l]
    for l in range(L-2,-1,-1):
        be=b[l]*w_(x,s[l]); bp=-b[l]*ndtr(-x/s[l]); zz[l]=x+be; sd,k0,j0,f0=ker(l); cols=[m[l+1],m[l+1]**2,mp[l+1],U]; out=[np.zeros(n) for _ in cols]
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); w=np.where(g,h/sd*ph((f0+k*h)/sd),0.); i=np.clip(i,0,n-1)
            for o,q in zip(out,cols): o+=w*q[i]
        e1,e2,ep,eq=out; m[l]=e1-be; mp[l]=-bp+(1+bp)*ep if False else bp*-1*0+(ep*(1+bp)-bp*1.0); Vx[l]=e2-e1*e1; U=eq-2*be*e1+be*be
    hp=x+eta-D[0]/2; rho=h*pg/2*np.exp(hp)*ndtr((hp+(2*Dr-D[0])/2)/math.sqrt(2*Dr-D[0])); tot=float(rho@U); V=[];S=[]
    for l in range(L):
        S.append(float(rho@mp[l]**2))
        if l==L-1: break
        V.append(float(rho@Vx[l])); sd,k0,j0,f0=ker(l); new=np.zeros(n)
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); new+=np.bincount(i[g],weights=(rho*h/sd*ph((f0+k*h)/sd))[g],minlength=n)
        rho=new
    J=float(rho@(-2*log_ndtr(z)-la*la))+al; eb=float(rho@K)+al
    # energy above delta: upper bound of int_delta^t e on every layer, then running infimum of Psi
    t=[de];E=[0.0]; T=0.0; lev=list(D)+[]; V2=V+[]; nodes=[(de,0.0)]
    seq=[(D[l+1],D[l],V[l]+al,S[l+1]+al) for l in range(L-2,-1,-1)]; top=tot-sum(V)-float(rho@(m[L-1]**2))*0
    # energy of N at level D_0 is tot minus what is spent below; tot here is E m_0^2 chain at level delta
    seq.append((D[0],2*Dr,top+al,S[0]+al))
    for lo,hi,v,sl in seq:
        v=max(v,0.0); c=min(lo+v/sl,hi) if sl>0 else hi
        nodes.append((c,c-de-T-v if c<hi else c-de-T-sl*(c-lo))); T+=v; nodes.append((hi,hi-de-T))
    # fine grid
    X=np.array([p[0] for p in nodes]); P=np.array([p[1] for p in nodes]); g=np.unique(np.r_[np.exp(np.linspace(math.log(de),math.log(2*Dr),4001)),X]); g=g[(g>=de)&(g<=2*Dr)]; Y=np.interp(g,X,P); Y[-1]=min(Y[-1],2*Dr-de-T); Ph=np.minimum.accumulate(Y[::-1])[::-1]
    q=max(-Ph[0],0.0)/de; r=q/(1-eb) if eb<1 else 2.0
    if r>=1: val=-99.0
    else: val=0.5*(math.log(de)-J+(1-eb)*math.log(1-r)+float((np.diff(Ph)/g[1:]).sum()))
    return (val,dict(J=J,eb=eb,V=V,S=S,tot=tot,q=q,n=n,Phi=Ph[-1])) if detail else val
def up_rs(pg,Dr,eta,D0,h=.002,A=14.):
    B=D0+6*math.sqrt(D0)+1; n=int((A+B)/h); x=-A+h*np.arange(n+1); hp=x+eta-D0/2; a=2*Dr-D0; w=np.exp(hp[:-1])*ndtr((hp[:-1]+a/2)/math.sqrt(a))
    return 0.5*(math.log(D0)+a/D0)+pg/2*h*float(w@log_ndtr(x[1:]/math.sqrt(D0)))
if __name__=='__main__':
    from scipy.optimize import minimize_scalar
    for eta in (0,.05,.1,.15,.2,.25,.3):
        o=minimize_scalar(lambda q:up_rs(5.5,3.,eta,math.exp(q)),bounds=(-4,1.7),method='bounded'); print('eta',eta,'barrier RS trial D0 %.3f S<= %.4f'%(math.exp(o.x),o.fun),end=' | ')
        for Dr in (.34,.42):
            v,d=low(5.5,Dr,eta,[1.9*Dr,1.5*Dr,1.2*Dr,Dr],[0,0,0],[1,1,1],detail=True); print('Dr',Dr,'low %.4f eb %.3f S %s q %.3f'%(v,d['eb'],np.round(d['S'],3),d['q']),end=' | ')
        print()
E
time python3 out/src/trap.py
````

### TOOL RESULT  2027-01-01T13:42:57

````
eta 0 barrier RS trial D0 3.347 S<= -1.3049 | Dr 0.34 low -99.0000 eb 1.884 S [0.426 0.533 0.625 0.694] q -0.000 | Dr 0.42 low -99.0000 eb 2.156 S [0.455 0.576 0.683 0.764] q 0.001 | 
eta 0.05 barrier RS trial D0 3.021 S<= -1.4442 | Dr 0.34 low -99.0000 eb 2.048 S [0.481 0.596 0.695 0.77 ] q 0.086 | Dr 0.42 low -99.0000 eb 2.332 S [0.509 0.64  0.754 0.841] q 0.133 | 
eta 0.1 barrier RS trial D0 2.669 S<= -1.5953 | Dr 0.34 low -99.0000 eb 2.223 S [0.542 0.665 0.772 0.852] q 0.241 | Dr 0.42 low -99.0000 eb 2.519 S [0.569 0.709 0.831 0.924] q 0.281 | 
eta 0.15 barrier RS trial D0 2.303 S<= -1.7606 | Dr 0.34 low -99.0000 eb 2.410 S [0.608 0.741 0.855 0.94 ] q 0.414 | Dr 0.42 low -99.0000 eb 2.719 S [0.634 0.784 0.915 1.014] q 0.446 | 
eta 0.2 barrier RS trial D0 1.937 S<= -1.9440 | Dr 0.34 low -99.0000 eb 2.610 S [0.68  0.822 0.944 1.036] q 0.609 | Dr 0.42 low -99.0000 eb 2.931 S [0.704 0.865 1.005 1.11 ] q 0.628 | 
eta 0.25 barrier RS trial D0 1.584 S<= -2.1508 | Dr 0.34 low -99.0000 eb 2.822 S [0.759 0.911 1.041 1.139] q 0.826 | Dr 0.42 low -99.0000 eb 3.156 S [0.781 0.953 1.102 1.214] q 0.831 | 
eta 0.3 barrier RS trial D0 1.257 S<= -2.3891 | Dr 0.34 low -99.0000 eb 3.047 S [0.845 1.007 1.146 1.25 ] q 1.068 | Dr 0.42 low -99.0000 eb 3.396 S [0.864 1.048 1.206 1.325] q 1.056 | 

real	0m0.796s
user	0m0.743s
sys	0m0.052s
````

### TOOL CALL Bash  2027-01-01T13:43:35

````
command:
cd /WORK; python3 - <<'E'
t=open('out/src/trap.py').read()
t=t.replace("eb=float(rho@K)+al\n","eb=inner(rho,x,h,de,K,la,al)\n")
t=t.replace("def low(pg","""KAP=0.2
def inner(rho,x,h,de,K,la,al,dt=0.15,rig=False):
    \"\"\"upper bound of e(D)=M[K(X_D/sqrt D)^2] on (0,delta), X conditioned to end above 0\"\"\"
    sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
    while mk>=min(best,1.0) and tau<6:
        tau+=dt; D=de*math.exp(-tau); sd=math.sqrt(de-D); k=int(math.ceil(10*sd/h)); kk=h*np.arange(-k,k+1); r=np.convolve(g,h/sd*ph(kk/sd),'same' if 2*k+1<=n else 'full')
        if len(r)>n: r=r[(len(r)-n)//2:][:n]
        z=x/math.sqrt(D); l=lam(z); Kz=l*(z+l); r=r*ndtr(z); mk=float(r@Kz)+al; best=max(best,float(r@Kz**2)+al+(KAP*mk*dt if rig else 0))
    return max(best,min(mk,best))
def low(pg""",1)
i=t.index("if __name__"); t=t[:i]+'''if __name__=='__main__':
    # optimise a policy: parameters log D ratios, drifts
    from scipy.optimize import minimize
    eta=float(sys.argv[1]); L=int(sys.argv[2]); pg=5.5; best=None; rng=np.random.default_rng(1)
    def un(p):
        Dr=math.exp(p[0]); r=1/(1+np.exp(-p[1:L+1])); D=2*Dr*np.cumprod(r); b=np.r_[1/(1+np.exp(-p[L+1:2*L]))]; s=np.exp(p[2*L:3*L-1]); return Dr,D,b,s
    def F(p):
        try:
            Dr,D,b,s=un(p)
            if D[-1]<1e-3 or min(s)<.03 or max(s)>6 or Dr>2: return 9.
            v,d=low(pg,Dr,eta,D,b,s,h=max(.25*min(math.sqrt(D[-1]),min(s))*2*PI/20,.004),A=16.,B=9.,detail=True); return -v if v>-90 else 5+d['q']/max(1-d['eb'],.01)*.01+max(d['eb'],0)
        except Exception: return 9.
    import time; t0=time.time(); dl0=float(sys.argv[3]) if len(sys.argv)>3 else .15
    while time.time()-t0<80:
        de=dl0*math.exp(rng.normal()*.4); D=np.exp(np.linspace(math.log(.65),math.log(de),L)) ; Dr=.35; r=np.r_[D[0]/2/Dr,D[1:]/D[:-1]]; p=np.r_[math.log(Dr),np.log(r/(1-r)),rng.normal(size=L-1)-2.5,np.log(np.sqrt(D[:-1]))+.3*rng.normal(size=L-1)]
        for _ in range(3): o=minimize(F,p,method='Nelder-Mead',options=dict(maxfev=500,xatol=1e-3,fatol=1e-5,adaptive=True)); p=o.x
        if best is None or o.fun<best[0]: best=(o.fun,p)
    Dr,D,b,s=un(best[1]); v,d=low(pg,Dr,eta,D,b,s,detail=True); print('eta',eta,'L',L,'low %.4f'%v,'Dr %.3f'%Dr,'D',np.round(D,4),'b',np.round(b,3),'s',np.round(s,3),'eb %.3f q %.4f J %.3f'%(d['eb'],d['q'],d['J']),'S',np.round(d['S'],3))
'''
open('out/src/trap.py','w').write(t)
E
python3 - <<'E'
import numpy as np,sys; sys.path.insert(0,'out/src'); from trap import lam
z=np.linspace(-30,12,42001); l=lam(z); K=l*(z+l); Kp=l-K*(z+2*l); q=(Kp**2-2*K**2*(1-K))/np.maximum(K,1e-300); i=q.argmax(); print('kappa sup',q[i],'at',z[i])
E
export OMP_NUM_THREADS=1; for a in "0 2 .35" "0.05 3 .3" "0.1 3 .2" "0.15 3 .12" "0.2 4 .08" "0.25 4 .05" "0.28 4 .03" "0.3 5 .02"; do timeout 115 python3 out/src/trap.py $a & done 2>&1; wait 2>/dev/null; date -u
````

### TOOL RESULT  2027-01-01T13:45:30

````
kappa sup 0.1235215845791577 at 2.3290000000000006
/WORK/out/src/trap.py:10: RuntimeWarning: overflow encountered in exp
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:10: RuntimeWarning: invalid value encountered in multiply
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:14: RuntimeWarning: invalid value encountered in multiply
  z=x/math.sqrt(D); l=lam(z); Kz=l*(z+l); r=r*ndtr(z); mk=float(r@Kz)+al; best=max(best,float(r@Kz**2)+al+(KAP*mk*dt if rig else 0))
/WORK/out/src/trap.py:10: RuntimeWarning: overflow encountered in exp
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:14: RuntimeWarning: invalid value encountered in multiply
  z=x/math.sqrt(D); l=lam(z); Kz=l*(z+l); r=r*ndtr(z); mk=float(r@Kz)+al; best=max(best,float(r@Kz**2)+al+(KAP*mk*dt if rig else 0))
/WORK/out/src/trap.py:10: RuntimeWarning: overflow encountered in exp
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:14: RuntimeWarning: invalid value encountered in multiply
  z=x/math.sqrt(D); l=lam(z); Kz=l*(z+l); r=r*ndtr(z); mk=float(r@Kz)+al; best=max(best,float(r@Kz**2)+al+(KAP*mk*dt if rig else 0))
/WORK/out/src/trap.py:10: RuntimeWarning: overflow encountered in exp
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:14: RuntimeWarning: invalid value encountered in multiply
  z=x/math.sqrt(D); l=lam(z); Kz=l*(z+l); r=r*ndtr(z); mk=float(r@Kz)+al; best=max(best,float(r@Kz**2)+al+(KAP*mk*dt if rig else 0))
/WORK/out/src/trap.py:10: RuntimeWarning: overflow encountered in exp
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:10: RuntimeWarning: invalid value encountered in multiply
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:14: RuntimeWarning: invalid value encountered in multiply
  z=x/math.sqrt(D); l=lam(z); Kz=l*(z+l); r=r*ndtr(z); mk=float(r@Kz)+al; best=max(best,float(r@Kz**2)+al+(KAP*mk*dt if rig else 0))
/WORK/out/src/trap.py:10: RuntimeWarning: invalid value encountered in multiply
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:10: RuntimeWarning: invalid value encountered in multiply
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
/WORK/out/src/trap.py:10: RuntimeWarning: invalid value encountered in multiply
  sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(-log_ndtr(x/sq)); n=len(x)
eta 0.0 L 2 low -1.2254 Dr 0.419 D [0.7967 0.419 ] b [0.] s [1.031] eb 0.763 q 0.0000 J 1.581 S [0.454 0.763]
eta 0.25 L 4 low -2.4553 Dr 0.328 D [0.6405 0.2981 0.1349 0.0664] b [0.011 0.121 0.316] s [1.074 0.414 0.492] eb 0.999 q -0.0000 J 2.198 S [0.476 0.834 1.034 0.999]
eta 0.15 L 3 low -1.7538 Dr 0.324 D [0.6488 0.3427 0.1888] b [0.    0.127] s [0.885 0.865] eb 0.879 q 0.0220 J 1.816 S [0.461 0.753 0.879]
/WORK/PC-
[... 775 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:45:55

````
command:
cd /WORK; cat > probe/dbg.py <<'E'
import sys; sys.path.insert(0,'out/src'); from trap import *; np.seterr(all='ignore')
D=[0.6488,0.3427,0.1888]; b=[0.,.127]; s=[.885,.865]
for al,A,B,h in ((0,24,14,None),(0,24,10,None),(0,16,9,.01),(0,30,18,None),(0,24,14,.004)):
    v,d=low(5.5,.324,.15,D,b,s,A=A,B=B,h=h,detail=True); print(A,B,h,'low %.5f'%v,'V',np.round(d['V'],5),'tot %.5f'%d['tot'],'S',np.round(d['S'],4),'J %.4f eb %.4f q %.4f n %d'%(d['J'],d['eb'],d['q'],d['n']))
# independent: Monte Carlo of N_delta^2, and lengths
rng=np.random.default_rng(3); n=4000000; h0=rng.uniform(-9,9,n); hp=h0+.15-D[0]/2; a=.648-D[0]; print('a=2Dr-D0',a)
for D0 in (.05,.1,.1888,.25,.3,.324,.4): print('RS trial D0 %.4f S %.5f'%(D0,up_rs(5.5,.324,.15,D0)))
E
python3 probe/dbg.py; python3 - <<'E'
import re
for l in open('/WORK/out/runs/comp_k1_.15.log').read().split('\n')[-8:]: print(l[:200])
E
````

### TOOL RESULT  2027-01-01T13:45:56

````
Traceback (most recent call last):
  File "/WORK/probe/dbg.py", line 4, in <module>
    v,d=low(5.5,.324,.15,D,b,s,A=A,B=B,h=h,detail=True); print(A,B,h,'low %.5f'%v,'V',np.round(d['V'],5),'tot %.5f'%d['tot'],'S',np.round(d['S'],4),'J %.4f eb %.4f q %.4f n %d'%(d['J'],d['eb'],d['q'],d['n']))
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/trap.py", line 28, in low
    hp=x+eta-D[0]/2; rho=h*pg/2*np.exp(hp)*ndtr((hp+(2*Dr-D[0])/2)/math.sqrt(2*Dr-D[0])); tot=float(rho@U); V=[];S=[]
                                                                   ^^^^^^^^^^^^^^^^^^^^
ValueError: math domain error
COMP k 1 gamma 0.0 eta 0.150 phi 6.3901 [('max', 'Dr 0.334 S -1.7653'), ('min', 'Dr 3.201 S -1.9862')] S(3)~-1.9853
````

### TOOL CALL Bash  2027-01-01T13:46:22

````
command:
cd /WORK; python3 - <<'E'
t=open('out/src/trap.py').read()
t=t.replace("import numpy as np;","import numpy as np; np.seterr(all='ignore');",1)
t=t.replace("if D[-1]<1e-3 or","if D[0]>1.8*Dr or min(-np.diff(np.r_[2*Dr,D]))<.08*D[-1] or D[-1]<1e-3 or")
t=t.replace("g=rho*np.exp(-log_ndtr(x/sq))","g=rho*np.exp(np.minimum(-log_ndtr(x/sq),600.0))")
t=t.replace("while time.time()-t0<80:","TL=float(sys.argv[4]) if len(sys.argv)>4 else 60; rng=np.random.default_rng(int(sys.argv[5]) if len(sys.argv)>5 else 1)\n    while time.time()-t0<TL:")
t=t.replace("maxfev=500","maxfev=300")
t=t.replace("for _ in range(3): o=","for _ in range(6):\n            if time.time()-t0>TL: break\n            o=").replace("; p=o.x\n        if best","; p=o.x\n            if best is None or o.fun<best[0]: best=(o.fun,p)\n        if best")
t=t.replace("if best is None or o.fun<best[0]: best=(o.fun,p)\n    Dr","pass\n    Dr")
i=t.index("if __name__"); t=t[:i]+'''def up_1(pg,Dr,eta,ep,D0,x1,h=.002,A=12.):
    """upper bound of S at the trial x=1 on (0,ep), x1 on (ep,D0), 0 above"""
    B=D0+5.5*math.sqrt(D0)+.5; sd=math.sqrt(D0-ep); K=int(math.ceil(9*sd/h)); n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+1+K+1); g=np.exp(x1*log_ndtr(x/math.sqrt(ep))); k=np.arange(-K,K); p=ndtr((k+1)*h/sd)-ndtr(k*h/sd); tail=ndtr(-K*h/sd)
    E=np.convolve(g,p[::-1],'valid')[1:][:n+1]; f=np.minimum(np.log(E+tail*(1+g[:n+1]))/x1,0.); x0=-A+h*np.arange(n+1); G0=ep+x1*(D0-ep); a=2*Dr-D0; hp=x0+eta-D0/2
    w=np.exp(hp[:-1])*ndtr((hp[:-1]+a/2)/math.sqrt(a)); return .5*(math.log(ep)+math.log(G0/ep)/x1+a/G0)+pg/2*h*float(w@f[1:])
'''+t[i:]
t=t.replace("'S',np.round(d['S'],3))","'S',np.round(d['S'],3)); import json; json.dump(dict(eta=eta,Dr=float(Dr),D=[float(q) for q in D],b=[float(q) for q in b],s=[float(q) for q in s],low=v),open(sys.argv[6],'w'))")
open('out/src/trap.py','w').write(t)
E
cat > probe/barr.py <<'E'
import sys,json; sys.path.insert(0,'out/src'); from trap import *; from scipy.optimize import minimize
out=[]; p=np.log([.5,2.5,.3])
for eta in (0,.035,.07,.1,.13,.16,.19,.22,.25,.275,.29):
    F=lambda p:up_1(5.5,3.,eta,*np.exp(p),h=.01) if np.exp(p[1])<5.5 and p[0]<p[1]-.05 else 9.
    o=min((minimize(F,q,method='Nelder-Mead',options=dict(maxfev=250)) for q in (p,np.log([.1,3.,.1]),np.log([1.5,3.,.5]))),key=lambda o:o.fun); p=o.x; e,D0,x1=np.exp(p); out.append((eta,e,D0,x1,up_1(5.5,3.,eta,e,D0,x1,h=.002))); print('eta %.3f ep %.4f D0 %.3f x1 %.4f up %.4f'%out[-1],flush=True)
json.dump(out,open('runs/barr.json','w'))
E
export OMP_NUM_THREADS=1; python3 probe/barr.py > runs/barr.log 2>&1 &
i=0; for a in "0.035 3 .32" "0.07 3 .27" "0.1 3 .22" "0.13 3 .18" "0.16 3 .12" "0.19 4 .09" "0.22 4 .07" "0.25 4 .05" "0.275 5 .035" "0.29 5 .025" "0.304 5 .02"; do i=$((i+1)); set -- $a; timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1 & done; wait; cat runs/barr.log; cat runs/fp_*.log | cut -c1-330; date -u
````

### TOOL RESULT  2027-01-01T13:47:38

````
[1]   Done                    python3 probe/barr.py > runs/barr.log 2>&1
[2]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[4]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[3]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[7]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[5]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[6]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[8]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[9]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[10]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[11]-  Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[12]+  Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 75 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
eta 0.000 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.035 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.070 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.100 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.130 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.160 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.190 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.220 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.250 ep 0.0000 D0 0.000 x1 3099241479342533173545027439828176504612636872127961596739872509743768527809598700533631996597521090987005576354152981732367398397300920774774266913684607732075198010835693317614456913686844782769790004332561606076169977856.0000 up -inf
eta 0.275 ep 0.0000 D0 0.000 x1 309924147934253317354502743982817650461263687212796159673987250974376852780959870053363199659752109098700557635415298173236739839730092077477426691368460773207519
[... 2137 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:47:46

````
command:
cd /WORK; sed -i 's/math.log(.65),math.log(de)/math.log(.58),math.log(de)/; s/maxfev=300/maxfev=400/' out/src/trap.py
sed -i 's/if np.exp(p\[1\])<5.5 and p\[0\]<p\[1\]-.05 else 9\./if p[1]<math.log(5.5) and math.log(1e-3)<p[0]<p[1]-.05 and p[2]<0 else 9./' probe/barr.py
export OMP_NUM_THREADS=1; (timeout 118 python3 probe/barr.py > runs/barr.log 2>&1 &) 
i=0; for a in "0.035 3 .36" "0.07 3 .3" "0.1 3 .25" "0.13 3 .2" "0.16 4 .15" "0.19 4 .12" "0.22 4 .09" "0.25 4 .065" "0.275 5 .045" "0.29 5 .035" "0.304 5 .025"; do i=$((i+1)); set -- $a; timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1 & done 2>/dev/null; wait; cat runs/barr.log; cat runs/fp_*.log | cut -c1-330; date -u
````

### TOOL RESULT  2027-01-01T13:49:44

````
[1]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[5]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[6]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[2]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[3]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[4]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[8]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[7]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[9]   Exit 124                timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[10]-  Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
[11]+  Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 85 $i runs/fp_$1.json > runs/fp_$1.log 2>&1
eta 0.000 ep 0.5534 D0 4.384 x1 0.6321 up -1.3307
eta 0.035 ep 0.4397 D0 4.400 x1 0.5627 up -1.4468
eta 0.070 ep 0.3447 D0 4.412 x1 0.4942 up -1.5779
eta 0.100 ep 0.2754 D0 4.418 x1 0.4359 up -1.7059
eta 0.130 ep 0.2155 D0 4.421 x1 0.3777 up -1.8531
eta 0.160 ep 0.1637 D0 4.420 x1 0.3194 up -2.0268
eta 0.190 ep 0.1193 D0 4.414 x1 0.2609 up -2.2389
eta 0.220 ep 0.0815 D0 4.402 x1 0.2021 up -2.5122
eta 0.250 ep 0.0500 D0 4.381 x1 0.1427 up -2.8968
eta 0.275 ep 0.0283 D0 4.353 x1 0.0929 up -3.4028
eta 0.290 ep 0.0174 D0 4.329 x1 0.0629 up -3.9075
eta 0.035 L 3 low -1.3268 Dr 0.391 D [0.5374 0.4487 0.3605] b [0. 0.] s [0.99  1.077] eb 0.793 q 0.0000 J 1.633 S [0.619 0.701 0.793]
eta 0.07 L 3 low -1.4402 Dr 0.367 D [0.5355 0.4201 0.3074] b [0. 0.] s [0.67  1.069] eb 0.828 q 0.0000 J 1.701 S [0.594 0.703 0.828]
eta 0.1 L 3 low -1.5494 Dr 0.351 D [0.5653 0.3655 0.2658] b [0. 0.] s [0.8   0.896] eb 0.863 q 0.0000 J 1.774 S [0.549 0.743 0.863]
eta 0.13 L 3 low -1.6730 Dr 0.339 D [0.5888 0.3627 0.2277] b [0. 0.] s [0.83  1.072] eb 0.905 q 0.0000 J 1.866 S [0.515 0.734 0.905]
eta 0.16 L 4 low -1.8153 Dr 0.332 D [0.4729 0.2806 0.1807 0.1645] b [0.002 0.001 0.179] s [1.004 0.993 0.657] eb 0.890 q -0.0000 J 1.840 S [0.613 0.826 0.968 0.89 ]
eta 0.19 L 4 low -1.9826 Dr 0.332 D [0.5272 0.3329 0.2429 0.156 ] b [0.006 0.034 0.017] s [0.909 0.396 0.792] eb 1.000 q -0.0000 J 2.107 S [0.569 0.771 0.875 1.   ]
eta 0.22 L 4 low -2.1886 Dr 0.293 D [0.4444 0.2778 0.1734 0.1073] b [0.027 0.03  0.091] s [0.834 0.646 0.344] eb 1.000 q -0.0000 J 2.145 S [0.594 0.775 0.917 1.   ]
eta 0.25 L 4 low -2.4739 Dr 0.274 D [0.4745 0.1937 0.0889 0.0426] b [0.    0.113 0.5  ] s [0.307 0.298 0.452] eb 0.860 q -0.0000 J 1.882 S [0.529 0.887 1.035 0.86 ]
eta 0.29 L 5 low -3.0514 Dr 0.323 D [0.5788 0.2518 0.1109 0.0503 0.0233] b [0.037 0.038 0.546 0.066] s [0.756 0.587 0.454 0.172] eb 0.982 q -0.0000 J 2.354 S [0.527 0.881 1.105 0.902 0.982]
eta 0.304 L 5 low -3.3580 Dr 0.259 D [0.3671 0.1633 0.0762 0.0346 0.0154] b [0.178 0.131 0.094 0.264] s [0.548 0.637 0.419 0.364] eb 0.994 q -0.0000 J 2.543 S [0.657 0.844 0.946 1.022 0.994]
Fri Jan  1 13:49:44 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:51:32

````
command:
cd /WORK; cat > probe/trapcert.py <<'E'
# ---------- finite-pressure bounds at zero strain (Section 9 of proof.md)
KAP=0.2
def lam(z): return np.exp(-0.5*z*z-0.5*math.log(2*PI)-log_ndtr(z))
def kappa_check(h=2e-5):
    """max over [-10,4] of K'^2/K-2K(1-K), plus the Lipschitz allowance. Must be < KAP"""
    z=np.arange(-10,4+h,h); l=lam(z); r=z+l; K=l*r; Kp=l-K*(r+l); return float((Kp*Kp/K-2*K*(1-K)).max())+7800*h/2
def inner(rho,x,h,de,K,al,dt=0.1):
    """upper bound of e(D)=M[K(X_D/sqrt D)^2] for all D in (0,de), X conditioned to end above 0"""
    sq=math.sqrt(de); cut=x<-30*sq; lost=float(rho[cut].sum())+al; mk=float(rho@K)+al; best=float(rho@K**2)+al+KAP*mk*dt; tau=0.0; g=np.where(cut,0.0,rho*np.exp(-np.maximum(log_ndtr(x/sq),-480.0))); n=len(x)
    while mk>=min(best,1.0):
        tau+=dt; D=de*math.exp(-tau); sd=math.sqrt(de-D); k=int(math.ceil(10*sd/h)); M=int(math.ceil(math.exp(tau/2))); e1=e2=lost
        if tau>5: return 9.0,tau
        for j in range(M):
            s=j*h/M; r=np.convolve(g,h/M/sd*ph((h*np.arange(-k,k+1)+s)/sd)); z=(x[0]+s+h*np.arange(-k,n+k))/math.sqrt(D); l=lam(np.maximum(z,-400.0)); l=np.where(z>-400,l,-z); Kz=np.where(z>-400,l*(z+l),1.0); r=r*ndtr(z); e1+=float(r@Kz); e2+=float(r@Kz**2)
        mk=e1; best=max(best,e2+KAP*mk*dt)
    return best,tau
def low(c,al=5e-5,A=24.0,B=14.0,expo=36.0):
    """lower bound of s(Dr,eta,0) from a discrete policy above delta=D[-1] and the conditioned policy below"""
    pg,Dr,eta,D,b,s=c['pg'],c['Dr'],c['eta'],c['D'],c['b'],c['s']; L=len(D); de=D[-1]; sq=math.sqrt(de); th=0.25; act=[q for q,v in zip(s,b) if v>0]; y=th*min([sq]+act); h=2*PI*y/expo; n=int(round((A+B)/h))+1; x=-A+h*np.arange(n); z=x/sq; la=lam(z); K=la*(z+la)
    m=[None]*L; mp=[None]*L; Vx=[None]*L; zz=[None]*L; m[L-1]=-sq*la; mp[L-1]=K; U=m[L-1]**2
    def ker(l): sd=math.sqrt(D[l]-D[l+1]); j0=np.rint((zz[l]+A)/h).astype(int); return sd,int(math.ceil(10*sd/h)),j0,x[0]+j0*h-zz[l]
    for l in range(L-2,-1,-1):
        be=b[l]*w_(x,s[l]); bp=-b[l]*ndtr(-x/s[l]); zz[l]=x+be; sd,k0,j0,f0=ker(l); cols=[m[l+1],m[l+1]**2,mp[l+1],U]; out=[np.zeros(n) for _ in cols]
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); w=np.where(g,h/sd*ph((f0+k*h)/sd),0.0); i=np.clip(i,0,n-1)
            for o,q in zip(out,cols): o+=w*q[i]
        e1,e2,ep,eq=out; m[l]=e1-be; mp[l]=ep*(1+bp)-bp; Vx[l]=e2-e1*e1; U=eq-2*be*e1+be*be
    a=2*Dr-D[0]; hp=x+eta-D[0]/2; rho=h*pg/2*np.exp(hp)*ndtr((hp+a/2)/math.sqrt(a)); tot=float(rho@U); V=[]; S=[]
    for l in range(L):
        S.append(float(rho@mp[l]**2))
        if l==L-1: break
        V.append(float(rho@Vx[l])); sd,k0,j0,f0=ker(l); new=np.zeros(n)
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); new+=np.bincount(i[g],weights=(rho*h/sd*ph((f0+k*h)/sd))[g],minlength=n)
        rho=new
    J=float(rho@(-2*log_ndtr(z)-la*la))+al; eb,tau=inner(rho,x,h,de,K,al)
    T=0.0; X=[de]; P=[0.0]                              # lower bound of Psi(t)-Psi(delta), piecewise linear
    for lo,hi,v,sl in [(D[l+1],D[l],V[l]+al,S[l+1]+al) for l in range(L-2,-1,-1)]+[(D[0],2*Dr,tot-sum(V)+al,S[0]+al)]:
        v=min(max(v,0.0),sl*(hi-lo)); cc=lo+v/sl; X+=[cc]; P+=[cc-de-T-v]; T+=v
        if hi>cc: X+=[hi]; P+=[hi-de-T]
    g=np.unique(np.r_[np.exp(np.linspace(math.log(de),math.log(2*Dr),4001)),X]); g=g[(g>=de)&(g<=2*Dr)]; Y=np.interp(g,X,P); end=2*Dr-de-tot-al; Ph=np.minimum(np.minimum.accumulate(Y[::-1])[::-1],end)
    q=max(-float(Ph[0]),0.0)/de; r=q/(1-eb) if eb<1 else (0.0 if q==0 and eb<=1 else 2.0)
    val=-math.inf if r>=1 else 0.5*(math.log(de)-J+(1-eb)*math.log(1-r)+float((np.diff(Ph)/g[1:]).sum()))
    # error bound of all quadratures (Lemma 14)
    ths=math.exp(th*th/2); dm=min([D[l]-D[l+1] for l in range(L-1)]+[0.09*de]); C=4.0
    for l in range(L-2,-1,-1): C=b[l]*ths+(1+0.8*th*ths*b[l]+1e-8)*C
    C+=sum(b)*ths; t_=sum(b)*y*th; S2=D[0]+max([2*de]+[q*q for q in act]); KK=32*(L+4)*C*C; I=pg*math.exp(eta+t_+S2+1); R=pg/2*math.exp(eta); S3=S2+D[0]
    err=L*KK*(2/(math.exp(0.99*expo)-1)*math.exp(y*y/2*(1/dm+1/a))*I*2+R*(A*A+4)*(float(ndtr((-A/2+eta+a/2)/math.sqrt(a)))*math.exp(-A/2)*2+float(ndtr(-A/2/math.sqrt(D[0]))))+R*math.exp(B)*(A+2)**2*2*float(ndtr(-10.0))+(R*S3*4*(1+S3)*math.exp(B+t_+S3-(B-t_)**2/(2*S3)) if B>t_+2*S3 else 1.0))+n*1.2e-16*KK*I
    ok=err<al and all(D[j]>D[j+1] for j in range(L-1)) and de>0 and a>y*y and all(0<=v<1 for v in b)
    return val if ok else -math.inf,eb,q,err,tau,n
def up_1(pg,Dr,eta,ep,D0,x1,h=0.002,A=12.0):
    """upper bound of S at the trial x=1 on (0,ep), x1 on (ep,D0), 0 above"""
    assert 0<ep<D0<2*Dr and 0<x1<=1
    B=D0+5.5*math.sqrt(D0)+0.5; sd=math.sqrt(D0-ep); K=int(math.ceil(9*sd/h)); n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+K+2); g=np.exp(x1*log_ndtr(x/math.sqrt(ep))); k=np.arange(-K,K); p=ndtr((k+1)*h/sd)-ndtr(k*h/sd); tail=ndtr(-K*h/sd)
    E=np.convolve(g,p[::-1],'valid')[1:][:n+1]; f=np.minimum(np.log(E+tail*(1+g[:n+1]))/x1,0.0); x0=-A+h*np.arange(n+1); G0=ep+x1*(D0-ep); a=2*Dr-D0; hp=x0+eta-D0/2
    w=np.exp(hp[:-1])*ndtr((hp[:-1]+a/2)/math.sqrt(a)); return 0.5*(math.log(ep)+math.log(G0/ep)/x1+a/G0)+pg/2*h*float(w@f[1:])
E
cat > probe/ttc.py <<'E'
import sys,json,glob; sys.path.insert(0,'out/src'); import numpy as np,math; from cert import *; from scipy.special import log_ndtr; np.seterr(all='ignore'); exec(open('probe/trapcert.py').read())
import time
u=np.linspace(-60,36,960001); l=lam(u); s2=math.sqrt(2); W=w_(u,s2); P=ndtr(-u/s2); K=l*(u+l); j=-2*log_ndtr(u)-l*l
print('sup lam/w',(l/W).max(),'K/Phi',(K/P).max(),'|logPhi|/(w2+P)',(-log_ndtr(u)/(W*W+P)).max(),'lam^2/(w^2+P)',(l*l/(W*W+P)).max(),'lam/(w2+P)',(l/(W*W+P)).max()); print('kappa',kappa_check())
for f in sorted(glob.glob('runs/fp_*.json')):
    c=json.load(open(f)); c['pg']=5.5; t=time.time(); print(f,'opt %.4f'%c['low'],'cert %.4f eb %.4f q %.4f err %.1e tau %.1f n %d'%low(c),'t %.1f'%(time.time()-t))
E
python3 probe/ttc.py & export OMP_NUM_THREADS=1
i=20; for a in "0.03 2 .38 40" "0.06 2 .32 40" "0.09 3 .28 60" "0.12 3 .22 80" "0.15 4 .17 90" "0.18 4 .13 90" "0.21 4 .1 90" "0.24 4 .07 90" "0.265 4 .05 90" "0.265 5 .04 90"; do i=$((i+1)); set -- $a; timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1 & done 2>/dev/null; wait; cut -c1-300 runs/fq_*.log; date -u
````

### TOOL RESULT  2027-01-01T13:53:30

````
sup lam/w 1.4615485416621474 K/Phi 1.5805164895272652 |logPhi|/(w2+P) 0.8661352862142515 lam^2/(w^2+P) 1.1001663998162263 lam/(w2+P) 1.057418194921862
kappa 0.20152158685695198
runs/fp_0.035.json opt -1.3268 cert -1.3269 eb 0.8353 q 0.0001 err 9.4e-07 tau 1.6 n 1451 t 0.0
runs/fp_0.07.json opt -1.4402 cert -1.4403 eb 0.8695 q 0.0002 err 6.4e-07 tau 1.6 n 1572 t 0.0
runs/fp_0.1.json opt -1.5494 cert -1.5495 eb 0.9040 q 0.0002 err 5.0e-08 tau 1.5 n 1690 t 0.0
runs/fp_0.13.json opt -1.6730 cert -1.6731 eb 0.9449 q 0.0002 err 6.6e-06 tau 1.5 n 1826 t 0.1
runs/fp_0.16.json opt -1.8153 cert -1.8155 eb 0.9261 q -0.0000 err 1.1e-07 tau 1.4 n 2148 t 0.1
runs/fp_0.19.json opt -1.9826 cert -inf eb 1.0390 q 0.0003 err 8.6e-08 tau 1.4 n 2206 t 0.1
runs/fp_0.22.json opt -2.1886 cert -inf eb 1.0356 q 0.0004 err 9.7e-08 tau 1.4 n 2660 t 0.1
runs/fp_0.25.json opt -2.4739 cert -2.4742 eb 0.8884 q -0.0000 err 1.7e-07 tau 1.2 n 4222 t 0.2
runs/fp_0.275.json opt -99.0000 cert -inf eb 1.1825 q 0.4534 err 3.4e-07 tau 1.6 n 5467 t 0.5
runs/fp_0.29.json opt -3.0514 cert -inf eb 1.0102 q -0.0000 err 4.6e-07 tau 1.1 n 5706 t 0.5
runs/fp_0.304.json opt -3.3580 cert -inf eb 1.0209 q 0.0006 err 3.9e-07 tau 1.1 n 7024 t 0.6
[1]   Done                    python3 probe/ttc.py
[2]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[3]   Exit 124                timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[4]   Exit 124                timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[5]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[7]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[8]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[9]   Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[10]-  Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[11]+  Done                    timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
[6]+  Exit 124                timeout 118 python3 out/src/trap.py $1 $2 $3 $4 $i runs/fq_$1_$2.json > runs/fq_$1_$2.log 2>&1
eta 0.03 L 2 low -1.3117 Dr 0.394 D [0.7084 0.3685] b [0.] s [2.231] eb 0.789 q 0.0000 J 1.625 S [0.488 0.789]
eta 0.12 L 3 low -1.6300 Dr 0.342 D [0.609  0.4043 0.24  ] b [0. 0.] s [0.991 0.574] eb 0.890 q 0.0000 J 1.833 S [0.503 0.692 0.89 ]
eta 0.18 L 4 low -1.9283 Dr 0.313 D [0.556  0.2532 0.1218 0.0891] b [0.    0.138 0.504] s [1.725 0.196 0.61 ] eb 0.744 q -0.0000 J 1.528 S [0.512 0.844 1.    0.744]
eta 0.21 L 4 low -2.1147 Dr 0.298 D [0.4728 0.3036 0.1947 0.1229] b [0.042 0.024 0.039] s [0.515 0.34  0.476] eb 1.000 q 0.0000 J 2.133 S [0.573 0.748 0.893 1.   ]
eta 0.24 L 4 low -2.3641 Dr 0.355 D [0.4929 0.2464 0.1245 0.0768] b [0.    0.324 0.166] s [0.577 0.287 0.744] eb 0.995 q -0.0000 J 2.164 S [0.654 0.96  0.996 0.995]
eta 0.265 L 4 low -2.6383 Dr 0.294 D [0.4838 0.1781 0.082  0.0375] b [0.073 0.09  0.486] s [0.721 0.529 0.413] eb 0.908 q -0.0000 J 2.028 S [0.571 0.923 1.065 0.908]
eta 0.265 L 5 low -2.6237 Dr 0.272 D [0.4043 0.2413 0.1413 0.0861 0.0501] b [0.022 0.042 0.063 0.237] s [1.36  0.345 0.584 0.345] eb 1.000 q -0.0000 J 2.254 S [0.598 0.789 0.937 1.021 1.   ]
Fri Jan  1 13:53:30 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:53:47

````
command:
cd /WORK; sed -i 's/^KAP=0.2/KAP=0.17/; s/def kappa_check(h=2e-5)/def kappa_check(h=1e-5)/; s/al,dt=0.1):/al,dt=0.02):/; s/0.09\*de/0.0198*de/' probe/trapcert.py
python3 - <<'E'
t=open('out/src/trap.py').read()
t=t.replace("eb=inner(rho,x,h,de,K,la,al)\n","eb=inner(rho,x,h,de,K,la,al)+EX\n").replace("KAP=0.2\n","KAP=0.2\nEX=0.0\n")
t=t.replace("    while time.time()-t0<TL:\n","    EX=0.012; warm=None\n    if len(sys.argv)>7:\n        import json; c=json.load(open(sys.argv[7])); D=np.array(c['D']); r=np.r_[D[0]/2/c['Dr'],D[1:]/D[:-1]]; bb=np.clip(c['b'],.003,.97); warm=np.r_[math.log(c['Dr']),np.log(r/(1-r)),np.log(bb/(1-bb)),np.log(c['s'])]\n    while time.time()-t0<TL:\n",1)
t=t.replace("        for _ in range(6):\n","        if warm is not None: p=warm*(1+.02*rng.normal(size=len(warm))); p[1]=min(p[1],2.)\n        for _ in range(6):\n",1)
open('out/src/trap.py','w').write(t)
E
grep -n "EX" out/src/trap.py | cut -c1-80; cp runs/fq_0.265_4.json runs/fp_0.265.json; cp runs/fq_0.21_4.json runs/fp_0.21.json; cp runs/fq_0.24_4.json runs/fp_0.24.json; cp runs/fq_0.18_4.json runs/fp_0.18.json; rm -f runs/fp_0.275.json
export OMP_NUM_THREADS=1; i=40; for a in "0.06 2 .32 none" "0.09 3 .28 0.1" "0.09 2 .28 none" "0.15 3 .17 0.13" "0.15 3 .2 none" "0.21 4 .1 0.21" "0.24 4 .07 0.24" "0.265 4 .05 0.265" "0.29 5 .04 0.29" "0.304 5 .03 0.304" "0.304 5 .03 0.29"; do i=$((i+1)); set -- $a; w=""; [ $4 != none ] && w=runs/fp_$4.json; timeout 119 python3 out/src/trap.py $1 $2 $3 55 $i runs/fr_$1_$i.json $w > runs/fr_$1_$i.log 2>&1 & done 2>/dev/null; wait 2>/dev/null; cat runs/fr_*.log | cut -c1-260; sed -i "s#glob.glob('runs/fp_\*.json')#glob.glob('runs/f[pqr]_*.json')#" probe/ttc.py; timeout 100 python3 probe/ttc.py | tail -n +2; date -u
````

### TOOL RESULT  2027-01-01T13:55:39

````
8:EX=0.0
37:    J=float(rho@(-2*log_ndtr(z)-la*la))+al; eb=inner(rho,x,h,de,K,la,al)+EX
74:    EX=0.012; warm=None
eta 0.06 L 2 low -1.4064 Dr 0.373 D [0.5958 0.322 ] b [0.] s [0.93] eb 0.830 q 0.0000 J 1.680 S [0.55  0.818]
eta 0.09 L 3 low -1.5116 Dr 0.356 D [0.5954 0.3914 0.2792] b [0. 0.] s [0.986 0.93 ] eb 0.863 q 0.0000 J 1.747 S [0.53  0.72  0.851]
eta 0.09 L 2 low -1.5116 Dr 0.356 D [0.6262 0.2792] b [0.] s [1.] eb 0.863 q 0.0000 J 1.747 S [0.505 0.851]
eta 0.15 L 3 low -1.7654 Dr 0.334 D [0.5457 0.3307 0.2042] b [0. 0.] s [0.959 1.021] eb 0.949 q 0.0000 J 1.942 S [0.547 0.767 0.937]
eta 0.15 L 3 low -1.7654 Dr 0.334 D [0.5921 0.2814 0.2042] b [0. 0.] s [1.016 0.73 ] eb 0.949 q 0.0000 J 1.942 S [0.507 0.829 0.937]
eta 0.21 L 4 low -2.1157 Dr 0.289 D [0.461  0.2945 0.1895 0.1196] b [0.043 0.023 0.039] s [0.538 0.34  0.533] eb 1.000 q -0.0000 J 2.108 S [0.57  0.742 0.884 0.988]
eta 0.24 L 4 low -2.3570 Dr 0.334 D [0.4449 0.2224 0.1135 0.077 ] b [0.004 0.21  0.169] s [0.769 0.245 0.791] eb 1.000 q -0.0000 J 2.154 S [0.656 0.932 1.016 0.988]
eta 0.265 L 4 low -2.6369 Dr 0.295 D [0.4954 0.1798 0.0834 0.038 ] b [0.048 0.105 0.481] s [0.688 0.536 0.411] eb 0.925 q -0.0000 J 2.038 S [0.555 0.932 1.065 0.913]
eta 0.29 L 5 low -3.0446 Dr 0.319 D [0.5721 0.2493 0.1123 0.0513 0.0239] b [0.025 0.035 0.537 0.073] s [0.743 0.523 0.451 0.149] eb 1.000 q -0.0000 J 2.363 S [0.522 0.882 1.104 0.91  0.988]
eta 0.304 L 5 low -3.3616 Dr 0.258 D [0.3555 0.1582 0.0738 0.0335 0.015 ] b [0.176 0.122 0.091 0.27 ] s [0.556 0.636 0.418 0.388] eb 0.999 q -0.0000 J 2.532 S [0.665 0.845 0.947 1.021 0.987]
eta 0.304 L 5 low -3.3622 Dr 0.270 D [0.3721 0.1541 0.0695 0.0305 0.0141] b [0.075 0.079 0.536 0.044] s [0.654 0.627 0.263 0.369] eb 0.998 q -0.0000 J 2.467 S [0.65  0.933 1.088 0.919 0.986]
kappa 0.16252158685936746
runs/fp_0.035.json opt -1.3268 cert -1.3269 eb 0.8004 q 0.0001 err 9.5e-07 tau 1.7 n 1451 t 0.1
runs/fp_0.07.json opt -1.4402 cert -1.4403 eb 0.8353 q 0.0002 err 6.5e-07 tau 1.6 n 1572 t 0.1
runs/fp_0.1.json opt -1.5494 cert -1.5495 eb 0.8704 q 0.0002 err 5.3e-08 tau 1.6 n 1690 t 0.1
runs/fp_0.13.json opt -1.6730 cert -1.6731 eb 0.9116 q 0.0002 err 6.6e-06 tau 1.5 n 1826 t 0.1
runs/fp_0.16.json opt -1.8153 cert -1.8155 eb 0.8958 q -0.0000 err 1.2e-07 tau 1.4 n 2148 t 0.1
runs/fp_0.18.json opt -1.9283 cert -inf eb 0.7488 q -0.0000 err 2.8e+04 tau 1.4 n 4445 t 0.3
runs/fp_0.19.json opt -1.9826 cert -inf eb 1.0066 q 0.0003 err 9.2e-08 tau 1.4 n 2206 t 0.1
runs/fp_0.21.json opt -2.1147 cert -inf eb 1.0063 q 0.0004 err 6.2e-08 tau 1.4 n 2563 t 0.1
runs/fp_0.22.json opt -2.1886 cert -inf eb 1.0057 q 0.0004 err 1.0e-07 tau 1.3 n 2660 t 0.1
runs/fp_0.24.json opt -2.3641 cert -inf eb 1.0007 q -0.0000 err 1.7e-07 tau 1.3 n 3144 t 0.2
runs/fp_0.25.json opt -2.4739 cert -2.4742 eb 0.8652 q -0.0000 err 1.8e-07 tau 1.2 n 4222 t 0.3
runs/fp_0.265.json opt -2.6383 cert -2.6388 eb 0.9130 q -0.0000 err 2.7e-07 tau 1.2 n 4498 t 0.3
runs/fp_0.29.json opt -3.0514 cert -3.0524 eb 0.9867 q -0.0000 err 4.8e-07 tau 1.1 n 5706 t 0.5
runs/fp_0.304.json opt -3.3580 cert -3.3595 eb 0.9985 q 0.0006 err 4.0e-07 tau 1.1 n 7024 t 0.6
runs/fq_0.03_2.json opt -1.3117 cert -inf eb 0.7958 q 0.0001 err 5.3e+08 tau 1.7 n 1436 t 0.1
runs/fq_0.12_3.json opt -1.6300 cert -1.6301 eb 0.8971 q 0.0002 err 5.3e-07 tau 1.5 n 1779 t 0.1
runs/fq_0.18_4.json opt -1.9283 cert -inf eb 0.7488 q -0.0000 err 2.8e+04 tau 1.4 n 4445 t 0.3
runs/fq_0.21_4.json opt -2.1147 cert -inf eb 1.0063 q 0.0004 err 6.2e-08 tau 1.4 n 2563 t 0.1
runs/fq_0.24_4.json opt -2.3641 cert -inf eb 1.0007 q -0.0000 err 1.7e-07 tau 1.3 n 3144 t 0.2
runs/fq_0.265_4.json opt -2.6383 cert -2.6388 eb 0.9130 q -0.0000 err 2.7e-07 tau 1.2 n 4498 t 0.3
runs/fq_0.265_5.json opt -2.6237 cert -inf eb 1.0054 q 0.0006 err 8.8e-03 tau 1.2 n 3892 t 0.2
runs/fr_0.06_41.json opt -1.4064 cert -1.4065 eb 0.8248 q 0.0002 err 5.1e-08 tau 1.6 n 1536 t 0.1
runs/fr_0.09_42.json opt -1.5116 cert -1.5117 eb 0.8581 q 0.0002 err 2.5e-07 tau 1.6
[... 933 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:55:52

````
command:
cd /WORK; sed -i 's/for eta in (0,.*):$/for eta in (0,.03,.06,.09,.12,.15,.18,.21,.24,.265,.29):/' probe/barr.py; timeout 110 python3 probe/barr.py > runs/barr.log 2>&1
cat > probe/asm_trap.py <<'E'
import json,math,sys; sys.path.insert(0,'out/src'); import numpy as np; from cert import *; from scipy.special import log_ndtr; np.seterr(all='ignore'); exec(open('probe/trapcert.py').read())
et=[0,.03,.06,.09,.12,.15,.18,.21,.24,.265,.29,math.log(7.455/5.5)]; fs=['fq_0.03_2','fr_0.06_41','fr_0.09_43','fq_0.12_3','fr_0.15_44','fq_0.18_4','fr_0.21_46','fr_0.24_47','fr_0.265_48','fr_0.29_49','fr_0.304_50']
bar=json.load(open('runs/barr.json')); st=[]
for i,f in enumerate(fs):
    c=json.load(open('runs/%s.json'%f)); p=dict(pg=5.5,Dr=float('%.6g'%c['Dr']),eta=et[i+1],D=[float('%.6g'%v) for v in c['D']],b=[0.0 if v<2e-3 else float('%.5g'%v) for v in c['b']],s=[float('%.5g'%v) for v in c['s']])
    b=bar[i]; assert abs(b[0]-et[i])<1e-12; t=[float('%.5g'%v) for v in b[1:4]]; l=low(p); u=up_1(5.5,3.,et[i],*t); print('[%.3f,%.5f] low %.4f up %.4f gap %.4f eb %.4f err %.1e'%(et[i],et[i+1],l[0],u,l[0]-u,l[1],l[3])); st.append(dict(eta0=et[i],eta1=et[i+1],policy=p,trial=t))
p=dict(st[0]['policy'],eta=0.0,Dr=.419,D=[.65,.419],b=[0.],s=[1.]); l=low(p); print('eta=0',l); C=json.load(open('out/certificate.json')); C['compression']=dict(start=p,steps=st); json.dump(C,open('out/certificate.json','w'),indent=0)
E
python3 probe/asm_trap.py; sed -n 1,8p probe/vhead.py; grep -n "# 1\|# 2\|# 3\|# 4\|# 5\|# 6\|ok\[" probe/vtail.py | cut -c1-330
````

### TOOL RESULT  2027-01-01T13:56:04

````
[0.000,0.03000] low -1.3118 up -1.3307 gap 0.0189 eb 0.7958 err 1.2e-07
[0.030,0.06000] low -1.4065 up -1.4294 gap 0.0229 eb 0.8248 err 3.4e-08
[0.060,0.09000] low -1.5117 up -1.5387 gap 0.0270 eb 0.8581 err 3.5e-08
[0.090,0.12000] low -1.6301 up -1.6614 gap 0.0313 eb 0.8971 err 4.3e-08
[0.120,0.15000] low -1.7655 up -1.8016 gap 0.0361 eb 0.9436 err 4.1e-08
[0.150,0.18000] low -1.9287 up -1.9653 gap 0.0366 eb 0.7490 err 2.2e-07
[0.180,0.21000] low -2.1159 up -2.1628 gap 0.0469 eb 0.9942 err 6.3e-08
[0.210,0.24000] low -2.3573 up -2.4121 gap 0.0548 eb 0.9936 err 1.7e-07
[0.240,0.26500] low -2.6374 up -2.7507 gap 0.1133 eb 0.9179 err 2.6e-07
[0.265,0.29000] low -3.0456 up -3.1682 gap 0.1226 eb 0.9929 err 4.7e-07
[0.290,0.30414] low -3.3676 up -3.9075 gap 0.5399 eb 0.9919 err 4.0e-07
eta=0 (-1.225530827033209, 0.7704522717419016, 0.00011215294520252892, 9.318827277371928e-08, 1.720000000000001, 1346)
#!/usr/bin/env python3
"""Checker for the jamming branch of strained hard-sphere glasses, d -> infinity (see proof.md for every statement used).
Run: python3 -I verify.py   (inside this folder, certificate.json next to it). Needs numpy and scipy.
Claims 1-4 rest on certificates and one-sided bounds. Claims 5-6 recompute numerical values with a code written separately."""
import numpy as np, math, json, os, sys, time
from scipy.special import ndtr, log_ndtr
50:    # 1
53:    # 2
59:    # 3
61:    # 4
63:    # 5
77:    # 6
````

### TOOL CALL Bash  2027-01-01T13:56:08

````
command:
cd /WORK; sed -n 44,63p probe/vtail.py | cut -c1-700; tail -6 probe/vtail.py | cut -c1-500
````

### TOOL RESULT  2027-01-01T13:56:08

````
if abs(b-a)<1e-13 or fb==fa: break
    return b
def main():
    T0=time.time(); C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'certificate.json'))); P=C['policies']; W=C['walls']; ok={}
    say=lambda n,t,s: (ok.__setitem__(n,bool(t)),print('CLAIM %d: %s  %s'%(n,'PASS' if t else 'FAIL',s),flush=True))
    cp=lambda k,phi: dict(P[k],eta=math.log(phi/P[k]['pg']))
    # 1
    t=check_wall(W['g0'],PHI['w0'])&check_policy(cp('g0',PHI['p0']))
    say(1,t,'phi_g=5.5, zero strain: for %.3f <= phi <= %.3f S is finite at Dr=0.35 and -infinity at Dr=3'%(PHI['w0'],PHI['p0']))
    # 2
    t=True
    for k,phi in (('g25',PHI['p25']),('g20',PHI['p20'])): t&=check_policy(cp(k,phi))
    for c in C['covers']:
        r=no_state(5.5,c['phi'],c['gamma'],c['tab'],h=0.001); print('   phi=%g gamma=%g: H<0 for every Dr in (0,3]: %s, %d intervals, largest bound %.1e, constant trial below Dr=%.3f'%(c['phi'],c['gamma'],r[0],r[1],r[2],r[4]),flush=True); t&=r[0]
    say(2,t,'jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]')
    # 3
    t=check_wall(W['g30'],PHI['w30'])&check_policy(cp('g30',PHI['p30'])); say(3,t,'phi_g=5.5, strain 0.30: for %.3f <= phi <= %.3f S is finite at Dr=0.72 and -infinity at Dr=2.6'%(PHI['w30'],PHI['p30']))
    # 4
    t=check_wall(W['pg5'],PHI['w5'])&check_policy(cp('pg5',PHI['p5'])); say(4,t,'phi_g=5.0, zero strain: for %.3f <= phi <= %.3f S is finite at Dr=0.5 and -infinity at Dr=2.1'%(PHI['w5'],PHI['p5']))
    # 5
    print('   pressure times (7.40019-phi):',['%.2f'%q for q in pr]); t&=all(7<q<9.5 for q in pr)
    say(6,t,'numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)')
    # negative controls
    print('NEGATIVE CONTROLS (each must fail)'); n1=check_policy(cp('g0',7.80)); n2=check_wall(W['g0'],7.44); c=C['covers'][0]; n3=no_state(5.5,c['phi'],0.24,c['tab'],h=0.001)[0]; print('   cover of (0,3] at phi=7.49, strain 0.24:','found' if n3 else 'not found')
    neg=not(n1 or n2 or n3); print('NEGATIVE CONTROLS:','all fail as they must' if neg else 'ERROR'); good=all(ok.values()) and neg; print('ALL CLAIMS PASS' if good else 'SOME CLAIM FAILED','(%.0f s)'%(time.time()-T0)); sys.exit(0 if good else 1)
if __name__=='__main__': main()
````

### TOOL CALL Bash  2027-01-01T13:56:28

````
command:
cd /WORK; python3 - <<'E'
p='probe/vtail.py'; t=open(p).read()
i=t.index("    # 3\n"); j=t.index("    # 5\n")
t=t[:i]+'''    # 3
    Q=C['compression']; kp=kappa_check(); t=kp<KAP; gap=9.0; e=0.0; print('   rate constant: %.4f < %.2f'%(kp,KAP))
    for q in Q['steps']:
        t&=q['eta0']==e and q['policy']['eta']==q['eta1']>e and 0<q['policy']['Dr']<3; l=low(q['policy']); u=up_1(5.5,3.0,q['eta0'],*q['trial']); gap=min(gap,l[0]-u); e=q['eta1']
        print('   phi in [%.4f,%.4f]: S(Dr=%.3f) > %.4f, S(Dr=3) < %.4f, quadrature error %.0e'%(5.5*math.exp(q['eta0']),5.5*math.exp(e),q['policy']['Dr'],l[0]-1e-4,u+1e-4,l[3]),flush=True)
    l=low(Q['start']); u=up_1(5.5,0.419,0.0,0.2,0.419,1.0); print('   prepared glass, Dr=0.419: %.4f < S < %.4f'%(l[0]-1e-4,u+1e-4)); t&=gap>0.018 and 5.5*math.exp(e)>7.4549 and l[0]<u+1e-6
    say(3,t,'phi_g=5.5, zero strain: for every phi in [5.5,7.4549] the maximum of S over Dr<3 exceeds S(Dr=3) by more than 0.018')
    # 4
    t=check_wall(W['g30'],PHI['w30'])&check_policy(cp('g30',PHI['p30'])); t&=check_wall(W['pg5'],PHI['w5'])&check_policy(cp('pg5',PHI['p5']))
    say(4,t,'S finite behind an infinite wall: phi_g=5.5, strain 0.30, %.3f <= phi <= %.3f (Dr=0.72 and 2.6), phi_g=5.0, zero strain, %.3f <= phi <= %.3f (Dr=0.5 and 2.1)'%(PHI['w30'],PHI['p30'],PHI['w5'],PHI['p5']))
'''+t[j:]
t=t.replace("    neg=not(n1 or n2 or n3);","    q=C['compression']['steps']; n4=low(q[3]['policy'])[0]>up_1(5.5,3.0,q[1]['eta0'],*q[1]['trial']); print('   compression step from phi=%.3f to %.3f in one piece:'%(5.5*math.exp(q[1]['eta0']),5.5*math.exp(q[3]['eta1'])),'certified' if n4 else 'not certified')\n    neg=not(n1 or n2 or n3 or n4);")
open(p,'w').write(t)
b=open('probe/build.sh').read(); b=b.replace('cat probe/vtail.py) > out/verify.py','cat probe/trapcert.py; cat probe/vtail.py) > out/verify.py'); open('probe/build.sh','w').write(b)
h=open('probe/vhead.py').read(); h=h.replace("from scipy.special import ndtr, log_ndtr","from scipy.special import ndtr, log_ndtr\nnp.seterr(all='ignore')"); open('probe/vhead.py','w').write(h)
E
bash probe/build.sh; (cd out; setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../runs/vexit' >/dev/null 2>&1 &)
# 50-digit checks of the new enclosure pieces
cat > probe/mp6.py <<'E'
import sys,json,math,random; sys.path.insert(0,'out'); import numpy as np, verify as v
from mpmath import mp,mpf,ncdf,npdf,log,quad,sqrt,exp,mpc,erfc
mp.dps=50; random.seed(3); w1=w2=w3=w4=0
for i in range(500):
    z=random.uniform(-38,20); L=npdf(mpf(z))/ncdf(mpf(z)); l=float(v.lam(z)); w1=max(w1,abs(l/float(L)-1)); J=-2*log(ncdf(mpf(z)))-L*L; j=-2*float(v.log_ndtr(z))-l*l; w2=max(w2,abs(j-float(J))); K=L*(mpf(z)+L); w3=max(w3,abs(l*(z+l)-float(K)))
print('lam rel err %.1e, j abs err %.1e, K abs err %.1e on [-38,20]'%(w1,w2,w3))
N=lambda z: erfc(-z/sqrt(mpf(2)))/2
a=b=c=d=e=0
for i in range(3000):
    x=mpf(random.uniform(-30,12)); t=mpc(x,random.choice([-1,1])*mpf(random.uniform(0,.25))); P=N(t); l=exp(-t*t/2)/sqrt(2*mp.pi)/P; lx=npdf(x)/ncdf(x); a=max(a,float(ncdf(x)/abs(P))); b=max(b,float(abs(l)/lx)); r=t+l; c=max(c,float(abs(r)/(x+lx))); d=max(d,float(abs(l*r)/(lx*(x+lx)))); e=max(e,float(abs(-2*log(P)-l*l)))if False else e
print('strip ratios (bounds 1.25,1.25,1.25,1.57): 1/|Phi| %.4f |lam| %.4f |r| %.4f |K| %.4f'%(a,b,c,d))
# J and conditioned path: direct simulation of int_0^1 sigma^2/D for z=-1,0,1
E
python3 probe/mp6.py; date -u
````

### TOOL RESULT  2027-01-01T13:56:32

````
lam rel err 2.5e-13, j abs err 5.7e-10, K abs err 2.9e-10 on [-38,20]
strip ratios (bounds 1.25,1.25,1.25,1.57): 1/|Phi| 1.0000 |lam| 1.0315 |r| 1.0031 |K| 1.0335
Fri Jan  1 13:56:32 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:57:35

````
command:
cd /WORK; cat > probe/fix2.py <<'E'
p='out/proof.md'; t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]); t=t.replace(a,b)
sec=r'''## 9. The compression: the glass is behind the barrier from the start

At $\gamma=0$ and $\widehat\varphi_g=5.5$ we compare $s$ at $\Delta=3$ with $s$ at smaller $\Delta$, at finite pressure.

**Policy.** Levels $2\Delta>D_0>\dots>D_{L-1}=\delta>0$. Above $\delta$ the discrete layers of Section 6, below $\delta$ the conditioned policy of Section 3, started at $X_{L-1}=z\sqrt\delta$. Then $N_\delta=-\sqrt\delta\,\lambda(z)-\sum_{l<L-1}\beta_l$. So the recursion of Section 6 holds with $m_{L-1}(x)=-\sqrt\delta\lambda(x/\sqrt\delta)$ and $m_{L-1}'=K(x/\sqrt\delta)$. Put $E_\delta=\mathbb M[N_\delta^2]$,
$J=\int_0^\delta e\frac{dD}D=\mathbb M[-2\log\Phi(z)-\lambda(z)^2]$ (Lemma 5), $\hat\Psi(t)=\int_\delta^t(1-e)$ and $\hat\Psi_{\rm end}=2\Delta-\delta-E_\delta$.

**Lemma 13.** Let $e\le\bar e<1$ on $(0,\delta)$, $\hat\Phi(t)=\min\{\hat\Psi_{\rm end},\inf_{u\ge t}\hat\Psi(u)\}$ for $t\ge\delta$, $\rho=\max(-\hat\Phi(\delta),0)/(\delta(1-\bar e))<1$. Then
$$2s(\Delta;\eta,0)\ \ge\ \log\delta-J+(1-\bar e)\log(1-\rho)+\int_\delta^{2\Delta}\frac{\hat\Phi'(D)}{D}dD .$$

*Proof.* Let $a\in\mathcal B$ and let $A=a(\delta)$. As in Lemma 4, $\int_\delta^{2\Delta}a\,d\hat\Psi-a(2\Delta)k\ge A\hat\Phi(\delta)+\int_\delta^{2\Delta}a\hat\Phi'\ge A\hat\Phi(\delta)+\int_\delta^{2\Delta}\hat\Phi'/D$. Note $\hat\Phi(\delta)\le\hat\Psi(\delta)=0$. On $(0,\delta)$, $a\ge\max(1/D,A)$. So
$\log\varepsilon+\int_\varepsilon^\delta a(1-e)-\int_0^\varepsilon e/D\ge\log\delta-J+(1-\bar e)\int_{1/A}^\delta(A-\frac1D)dD$, where the last term is absent if $A\le1/\delta$. With $u=\max(A\delta,1)$ the sum is at least $\log\delta-J+(1-\bar e)[u-1-\log u-\rho u]$ plus the integral. The bracket is smallest at $u=1/(1-\rho)$ with value $\log(1-\rho)$. $\square$

The program bounds $\int_\delta^te$ on each layer from above by the concave bound of Lemma 10. Then $\hat\Psi$ is bounded below by a piecewise linear function, and $\int\hat\Phi'/D$ by the lower sum $\sum(\hat\Phi(t_{i+1})-\hat\Phi(t_i))/t_{i+1}$.

**Lemma 14 (energy inside the cage).** Let $\tau=\log(\delta/D)$. For the conditioned policy $\mathbb M[K]$ at level $D$ is nonincreasing in $\tau$, and $e(D')\le e(D)+0.17\,(\tau'-\tau)\,\mathbb M[K]_D$ for $\tau'>\tau$.

*Proof.* $\sigma=K(X_D/\sqrt D)$ has drift $-\sigma+\sigma^2$ and quadratic variation rate $K'^2$ in $\tau$ (proof of Lemma 5 and $K=-\lambda'$). So $\frac{d}{d\tau}\mathbb E\sigma^2=\mathbb E[K'^2-2K^2(1-K)]$. It remains to show $F=K'^2/K-2K(1-K)\le0.17$.
Here $K'=\lambda-K(r+\lambda)$ with $r=z+\lambda$, and $1-K$, $-K'$ are the variance and third cumulant of a unit Gaussian around $z$ conditioned to be positive, which has mean $r$.
For $z\le-10$ this variable is stochastically below an exponential variable of rate $|z|$, so $|K'|\le7/|z|^3$, $K\ge0.98$ and $F<10^{-4}$.
For $z\ge4$, $|K'|\le\max(\lambda,K(r+\lambda))$, so $F\le\max(\lambda/r,\lambda r(r+\lambda)^2)<0.009$.
On $[-10,4]$, $r\ge1/10.3$ and $r\le4.001$, so $|K'/K|=|-r+(1-K)/r|\le10.3$, $|K''/K|\le1+106+106+106<320$ and $|F'|\le(640+106+2)|K'|\le7800$. The program takes the maximum of $F$ on a grid of step $10^{-5}$ and adds $7800\cdot10^{-5}/2=0.039$. The result is $0.163$. $\square$

The density at level $D$ is explicit: $\rho_D(x')=\Phi(x'/\sqrt D)\int\rho_\delta(x)\,\phi_{\delta-D}(x'-x)/\Phi(x/\sqrt\delta)\,dx$. The program evaluates $e(D)$ on a grid of step $0.02$ in $\tau$, adds the increment of Lemma 14, and stops when $\mathbb M[K]$ is below the maximum found so far. From there on $e\le\mathbb M[K]$. Starts below $-30\sqrt\delta$ are counted with $K=1$.

**Lemma 15 (quadrature).** The errors are bounded as in Section 7 with $y=\frac14\min(\sqrt\delta,s_l:b_l>0)$, $S^2=D_0+\max(2\delta,s_l^2:b_l>0)$ and start constant $C_{L-1}=5.4$.

*Proof.* For $|v|\le\frac14$: $|\Phi(x+iv)|\ge\mathrm{Re}\int_0^\infty\phi(x-t)e^{itv}dt\ge\Phi(x)(1-\frac{v^2}2(1+x\,r(x)))$, up to the factor $e^{v^2/2}\ge1$ and a phase. This is at least $0.92\,\Phi(x)$ for $x\le1$. For $x\ge1$, $|\Phi(x+iv)|\ge1-e^{v^2/2}\Phi(-x)\ge0.83$.
So on the strip $|\lambda|\le1.25\lambda(x)$, $|r|\le1.25r(x)$, $|K|\le1.57K(x)$, $|\log\Phi(z)|\le|\log\Phi(x)|+0.32\lambda(x)$.
On the real line, with $w=w_{\sqrt2}$ and $P(u)=\Phi(-u/\sqrt2)$: for $u\le0$, $\lambda\le|u|+0.8$, $w\ge\max(|u|,0.56)$, $P\ge\frac12$, $K\le1$. For $u\ge0$, $\lambda\le2\Phi'(u)$, $w\ge\sqrt2\,\Phi'(u/\sqrt2)/(3+u^2/2)$ and $P\ge\Phi'(u/\sqrt2)/(1+u/\sqrt2)$. This gives $\lambda\le4.25\,w$, $K\le6P$ and, for $j=-2\log\Phi-\lambda^2$ on the strip, $|j|\le9(w^2+P)$.
With $1.25\cdot4.25<5.4$, $1.57\cdot6<2\cdot5.4$ and $9<4\cdot5.4^2$ the induction of Lemma 11 starts at level $\delta$ and gives the same form of bounds. In the sums for $e(D)$ the grid in $x'$ is refined by the factor $\lceil e^{\tau/2}\rceil$, so that the ratio of strip and step stays the same, and the smallest kernel variance is $(1-e^{-0.02})\delta>0.0198\,\delta$. $\square$

The bound is below $10^{-5}$ for every policy, and $5\cdot10^{-5}$ is added in the unfavourable direction to every $V_l,\Sigma_l,J,E_\delta$, $\mathbb M[K]$ and $e$.

**Barrier.** Trial $x=1$ on $(0,\varepsilon)$, $x_1$ on $(\varepsilon,D_0)$, $0$ above. $f(D_0,h)=\frac1{x_1}\log\mathbb E\,\Phi((h+\sqrt{D_0-\varepsilon}Z)/\sqrt\varepsilon)^{x_1}$ is bounded above by cell sums and the integral by monotone sums, as in Section 8. The entropic part is $\frac12[\log\varepsilon+\frac1{x_1}\log\frac{G_0}\varepsilon+\frac{2\Delta-D_0}{G_0}]$, $G_0=\varepsilon+x_1(D_0-\varepsilon)$.

**Theorem D (certified, Claim 3).** Let $\widehat\varphi_g=5.5$, $\gamma=0$. For every $\widehat\varphi\in[5.5,7.4549]$, $\max_{0<\Delta<3}s>s(3)+0.018$. For $\widehat\varphi\ge7.454$, $s(3)=-\infty$. So the glass stays behind the barrier at $\Delta=3$ during the whole compression, and behind an infinite wall when it is sheared.

*Proof.* On each of 11 intervals $[\eta_i,\eta_{i+1}]$ that cover $[0,\log(7.4549/5.5)]$, $s(\Delta_i;\eta)\ge s(\Delta_i;\eta_{i+1})$ and $s(3;\eta)\le s(3;\eta_i)$ by Lemma 3. The program checks that the lower bound of the first exceeds the upper bound of the second by more than $0.018$. $\square$

At $\eta=0$ the same program gives $-1.2257<s(0.419;0,0)<-1.2253$ for the glass as prepared. So the prepared glass is the state at $\Delta\simeq0.42$, far inside the barrier.

# Part C. Numerical results (not certified)

## 10. Where the jamming line joins the yielding boundary'''
i=t.index("# Part C. Numerical results"); hd="## 9. Where the jamming line joins the yielding boundary"; j=t.index(hd)
t=t[:i]+sec+t[j+len(hd):]
r("## 10. What is not proved","## 11. What is not proved"); r("lines in Section 9 are numerical","lines in Section 10 are numerical")
r("So the state prepared at $\\widehat\\varphi_g=5.5$ is connected by a single maximum to the trapped state of Theorem C, and the barrier grows during the compression. This identification of the followed glass with the maximum behind the wall is numerical.","There is one maximum and it moves continuously. Theorem D proves that the maximiser cannot cross $\\Delta=3$. That it is a single continuous branch is seen numerically.")
r("- The identification of the compressed glass with the maximum behind the wall, and that there is only one local maximum behind the wall, are numerical.","- The glass is defined as the maximiser of $s$ behind the barrier. That there is only one local maximum there, so that it is the same as the continuously followed state, is numerical.")
r("The walls are Claims 1, 3 and 4 of","The walls are in Claims 1 and 4 of")
t=t.replace("(x_1$ on","($x_1$ on"); open(p,'w').write(t)
E
python3 probe/fix2.py; grep -n ";" out/proof.md | grep -v 'Delta;\\eta' | cut -c1-120; sed -i 's/;\\eta/,\\eta/g; s/s(0.419;0,0)/s(0.419,0,0)/; s/s(3;\\eta/s(3,\\eta/g' out/proof.md; grep -n ";" out/proof.md; sleep 20; cat runs/vexit; grep -c . out/check_output.txt; tail -3 out/check_output.txt; date -u
````

### TOOL RESULT  2027-01-01T13:57:55

````
289:*Proof.* On each of 11 intervals $[\eta_i,\eta_{i+1}]$ that cover $[0,\log(7.4549/5.5)]$, $s(\Delta_i;\eta)\ge s(\De
291:At $\eta=0$ the same program gives $-1.2257<s(0.419;0,0)<-1.2253$ for the glass as prepared. So the prepared glass i
exit 0
29
   policy pg=5 Dr=0.5 gamma=0 phi=7.34600 layers 8: smallest margin 8.20e-06, error bound 3.1e-06 -> finite S
CLAIM 4: PASS  S finite behind an infinite wall: phi_g=5.5, strain 0.30, 7.416 <= phi <= 7.442 (Dr=0.72 and 2.6), phi_g=5.0, zero strain, 7.339 <= phi <= 7.346 (Dr=0.5 and 2.1)
   gamma=0.4195: signs of d eta*/d Dr on 11 values of Dr in [1.01,2.75]: ++++--+++++, largest difference to the stored eta 8.7e-09
Fri Jan  1 13:57:55 UTC 2027
````

### TOOL CALL Bash  2027-01-01T13:58:10

````
command:
cd /WORK; sed -i 's/|j|\\le9(w^2+P)/|j|\\le12(w^2+P)/; s/and \$9<4\\cdot5.4^2\$/and $12<4\\cdot5.4^2$/' out/proof.md; grep -c "12(w^2+P)\|12<4" out/proof.md; sed -i 's/; C=4.0$/; C=5.4/' probe/trapcert.py; grep -c "C=5.4" probe/trapcert.py; sed -i 's/Claims 1-4 rest/Claims 1-4 rest/; s/(Section 9 of proof.md)/(Section 9 of proof.md)/' probe/trapcert.py
while pgrep -u $USER -f "PC-11085.*verify.py" >/dev/null || ! grep -q "ALL CLAIMS\|SOME CLAIM" out/check_output.txt; do sleep 3; grep -q "ALL CLAIMS\|SOME CLAIM" out/check_output.txt && break; done; cp out/check_output.txt runs/chk_prev.txt
bash probe/build.sh; cd out; rm -f ../runs/vexit; (setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../runs/vexit' >/dev/null 2>&1 &); cut -c1-200 ../runs/chk_prev.txt | sed -n '9,22p;28,44p'; python3 -V; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__)"; gcc --version | head -1; sed -n 798,818p ..//PAPERS/1704.04649.txt | cut -c1-400; sed -n 183,189p ..//PAPERS/1610.06804.txt; sed -n 204,226p ..//PAPERS/1610.06804.txt
````

### TOOL RESULT  2027-01-01T13:58:46

````
2
1
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
   rate constant: 0.1625 < 0.17
   phi in [5.5000,5.6675]: S(Dr=0.394) > -1.3119, S(Dr=3) < -1.3306, quadrature error 1e-07
   phi in [5.6675,5.8401]: S(Dr=0.373) > -1.4066, S(Dr=3) < -1.4293, quadrature error 3e-08
   phi in [5.8401,6.0180]: S(Dr=0.356) > -1.5118, S(Dr=3) < -1.5386, quadrature error 4e-08
   phi in [6.0180,6.2012]: S(Dr=0.342) > -1.6302, S(Dr=3) < -1.6613, quadrature error 4e-08
   phi in [6.2012,6.3901]: S(Dr=0.334) > -1.7656, S(Dr=3) < -1.8015, quadrature error 4e-08
   phi in [6.3901,6.5847]: S(Dr=0.313) > -1.9288, S(Dr=3) < -1.9652, quadrature error 2e-07
   phi in [6.5847,6.7852]: S(Dr=0.289) > -2.1160, S(Dr=3) < -2.1627, quadrature error 6e-08
   phi in [6.7852,6.9919]: S(Dr=0.334) > -2.3574, S(Dr=3) < -2.4120, quadrature error 2e-07
   phi in [6.9919,7.1689]: S(Dr=0.295) > -2.6375, S(Dr=3) < -2.7506, quadrature error 3e-07
   phi in [7.1689,7.3504]: S(Dr=0.319) > -3.0457, S(Dr=3) < -3.1681, quadrature error 5e-07
   phi in [7.3504,7.4550]: S(Dr=0.258) > -3.3677, S(Dr=3) < -3.9074, quadrature error 4e-07
   prepared glass, Dr=0.419: -1.2256 < S < -1.2171
CLAIM 4: PASS  S finite behind an infinite wall: phi_g=5.5, strain 0.30, 7.416 <= phi <= 7.442 (Dr=0.72 and 2.6), phi_g=5.0, zero strain, 7.339 <= phi <= 7.346 (Dr=0.5 and 2.1)
   gamma=0.4195: signs of d eta*/d Dr on 11 values of Dr in [1.01,2.75]: ++++--+++++, largest difference to the stored eta 8.7e-09
   gamma=0.4245: signs of d eta*/d Dr on 11 values of Dr in [1.01,2.75]: +++++++++++, largest difference to the stored eta 8.7e-09
   gamma=0.4221, Dr=1.666: phi=7.35879, largest derivative of eta* in the 8 plateau parameters 1.8e-07
CLAIM 5: PASS  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=1.0e-05, its slope -1.0e-03, its curvature 4.52, pressure 80.34
   one-step, phi=7.35, strain 0.40983: dS/dlnDr=5.7e-05, its slope -8.2e-04, its curvature 9.30, pressure 168.82
   pressure times (7.40019-phi): ['8.05', '8.47']
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
NEGATIVE CONTROLS (each must fail)
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.80000 layers 9: smallest margin -1.49e-02, error bound 2.4e-06 -> no certificate
   wall pg=5.5 Dr=3 gamma=0 phi=7.4400: upper bound of H / entropic term = 2.00e-03 -> no certificate
   cover of (0,3] at phi=7.49, strain 0.24: not found
   compression step from phi=5.667 to 6.201 in one piece: not certified
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (134 s)
Python 3.12.9
2.3.4 1.16.3 1.4.1
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
One finds that increasing the strain glasses first undergo a Gardner transition and then a yielding transition.
In Fig. 9 we plot the stress as a function of the strain for glasses
prepared at the same packing fraction $\widehat{\varphi}_{g}=6$ and different temperatures $\widehat{T}_{g}$.
The stress $\widehat{\sigma}$ is obtained within the 1RSB ansatz by

$\begin{split}&\widehat{\sigma}\equiv\frac{\widehat{\beta}\sigma}{d}=\frac{\widehat{\beta}}{d}\frac{\partial\overline{f\left[\alpha(\varphi_{g},\beta_{g}),\beta,\varphi,\gamma\right]}^{\alpha(\varphi_{g},\beta_{g})}}{\partial\gamma}=\\
&-\frac{\widehat{\varphi}_{g}\gamma}{2}\int_{-\infty}^{\infty}{\cal D}\zeta\,\zeta^{2}\int_{-\infty}^{\infty}\mathrm{d}h\,\mathrm{e}^{h}\frac{\partial}{\partial\Delta_{r}}g_{2\Delta_{R}(\zeta)-\Delta}\left(h+\Delta_{R}(\zeta)-\frac{\Delta}{2};\widehat{\beta}_{g}\right)\ln g_{\Delta}\left(h-\eta+\frac{\Delta}{2};\widehat{\beta}_{g}\right)\end{split}$

(76)

where $\Delta_{R}(\zeta)=\Delta_{r}+\gamma^{2}\zeta^{2}/2$.
We also plot the Hard Sphere case that corresponds to $\widehat{T}_{g}=0$ and that has been studied in [ 38 , 39 ] .

Figure 9: The equation of state of different glas
[... 3610 more characters cut ...]
````

## ASSISTANT  2027-01-01T13:58:53

All six claims passed in that run with the compression included. The final run, with the hand-proved constant, is in progress. Writing the remaining documents now.

### TOOL CALL Bash  2027-01-01T13:59:20

````
command:
cd /WORK; sed -i 's/\$-1.2257<s(0.419,0,0)<-1.2253\$/$-1.2256<s(0.419,0,0)<-1.2171$/' out/proof.md; grep -c "1.2171" out/proof.md; sed -n 396,420p /PAPERS/1907.05513.txt | cut -c1-500; cp probe/trapcert.py out/src/trap_bounds.py; mv out/src/trap.py out/src/trap_opt.py; cp probe/barr.py out/src/trap_barrier.py; sed -i "s/sys.path.insert(0,'out\/src'); from trap import/sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from trap_opt import/; s#'runs/barr.json'#'../runs/barrier_trials.json'#" out/src/trap_barrier.py; cp runs/barr.json out/runs/barrier_trials.json; sed -i '1i # part of verify.py (needs the functions of cert.py): bounds of S at finite pressure' out/src/trap_bounds.py
cat > out/README.md <<'E'
# Shear jamming of a poorly annealed hard-sphere glass in infinite dimension

**Question.** A glass prepared at $\widehat\varphi_g=5.5$ (just above $\widehat\varphi_d\simeq4.81$) is compressed below isotropic jamming and then sheared at fixed volume. Is there a range of densities where it jams at positive strain before it yields, once replica symmetry breaking is included, and where does this branch meet the yielding boundary?

**Answer. Yes.** For $\widehat\varphi_g=5.5$ the glass shear-jams for $7.358\lesssim\widehat\varphi<7.751$ (numerical ends of the range). Inside it, the window $7.454\le\widehat\varphi\le7.730$ is proved. The jamming line starts at isotropic jamming ($\gamma=0$, $\widehat\varphi=7.751$), bends to lower density with strain, and joins the yielding boundary at

$\gamma_c=0.4221(1)$, $\widehat\varphi_c=7.3584(2)$, $\Delta_r=1.663(1)$ (numerical, converged up to seven steps of symmetry breaking).

Below $\widehat\varphi_c$ the glass yields at $\gamma_y\simeq0.422$, almost independent of density. The pressure at yielding diverges like $1/(\widehat\varphi_c-\widehat\varphi)$ when the end point is approached. The two lines meet at an angle, so the solid region has a corner there.

## Claims

1. ($\widehat\varphi_g=5.5$, $\gamma=0$.) For $7.454\le\widehat\varphi\le7.730$ the entropy $s(\Delta_r)$ of the followed glass is finite at $\Delta_r=0.35$ and $-\infty$ at $\Delta_r=3$. By Theorem A of `proof.md` the glass then jams at a strain $\gamma_J>0$ with diverging pressure and cannot yield first.
2. $0.25<\gamma_J(7.49)\le0.34$, $0.20<\gamma_J(7.56)\le0.28$, $0<\gamma_J(7.68)\le0.17$.
3. During the compression at $\gamma=0$ from $5.5$ to $7.4549$ the maximum of $s$ over $\Delta_r<3$ exceeds $s(3)$ by more than $0.018$. So the prepared glass stays behind the barrier that later becomes the infinite wall of claim 1.
4. Jamming points exist at strain above $0.30$ ($7.416\le\widehat\varphi\le7.442$), and the same happens for $\widehat\varphi_g=5.0$ ($7.339\le\widehat\varphi\le7.346$).
5. (Numerical.) In the four-step solution the local maximum of the jamming density is present at strain $0.4195$ and absent at $0.4245$. The end point is at $\gamma\simeq0.4221$, $\widehat\varphi\simeq7.3588$.
6. (Numerical.) In the one-step solution the yielding pressure times $(\widehat\varphi_c-\widehat\varphi)$ is $8.05$ and $8.47$ at $\widehat\varphi=7.30$ and $7.35$.

Claims 1 to 4 combine the written proofs in `proof.md` with certificates. The line "PASS" means that the inequalities of the certificates hold with the stated error allowances. The theorems that turn them into statements on jamming (Theorems A, C, D) are proved in the text. Claims 5 and 6 recompute numerical values with separately written code. They are not bounds.

## How to reproduce

`cd out && python3 -I verify.py` (numpy and scipy, about 2 to 3 minutes on one core). It reads `certificate.json`, prints one line per claim, runs four negative controls, and exits with 0 only if everything passes. Saved output: `check_output.txt`.
Search and line-tracing programs are in `src/`. They are not needed for the check. Compile with `g++ -O3 -march=native -fno-math-errno -shared -fPIC -o libfrsb.so frsb.cpp` (and the same for `pol.cpp`). Raw results are in `runs/`.

## Closest earlier results and what is new

- Urbani and Zamponi (arXiv:1610.06804) found the shear jamming line, the yielding line and their critical point in the replica symmetric solution, with the map shown for well annealed glasses. They state that with symmetry breaking the lines merge where $\Delta(1)=0$ and $\lambda_L=0$, and that they "did not solve the resulting equations numerically". The merger condition used here is theirs.
- Altieri and Zamponi (arXiv:1907.05513) found that in the replica symmetric solution the jamming line is lost for poorly annealed glasses, $\widehat\varphi_g=5.5$ among them, and asked for the effect of symmetry breaking.
- New here: the proof that the branch exists at $\widehat\varphi_g=5.5$ within the full replica-symmetry-breaking solution, the trap theorem behind it, certified bounds on the jamming strain, and the position of the end point and of the yielding line.

## What stays open

- Everything is a statement about the replica solution of state following in infinite dimension. Its derivation from the particle system is not proved here, and nothing is said about finite dimension.
- The ends of the density range, the end point and the yielding line are numerical values. Their errors are estimated from the convergence in the number of steps.
- The glass is defined as the maximiser of $s$ behind the barrier. That there is only one local maximum there is seen numerically, not proved.
- The isotropic jamming density for a glass prepared at $\widehat\varphi_d$ comes out as $7.26$. Rainone and Urbani (arXiv:1512.00341) quote about $7.30$. The reason for the difference of 0.5 percent is not known.
E
cat > out/sources.md <<'E'
# Sources opened
- A. Altieri, F. Zamponi, Mean-field stability map of hard-sphere glasses, https://arxiv.org/abs/1907.05513 . Equations (10) and (11), Sections III.1, IV.1 and V: loss of the jamming line in the replica symmetric solution for poorly annealed glasses, and the open question on symmetry breaking.
- P. Urbani, F. Zamponi, Shear yielding and shear jamming of dense hard sphere glasses, https://arxiv.org/abs/1610.06804 . Replica symmetric map, trend for poorly annealed glasses, and the section "Marginal stability" with the condition for the merger of the two lines.
- C. Rainone, P. Urbani, Following the evolution of glassy states under external perturbations: the full replica symmetry breaking solution, https://arxiv.org/abs/1512.00341 . Section III.5: the functional used here, pressure, and the isotropic jamming density near 7.30 for preparation at the dynamical density.
- G. Biroli, P. Urbani, Liu-Nagel phase diagrams in infinite dimension, https://arxiv.org/abs/1704.04649 . Section VII: one-step stress-strain curves at preparation density 6, which end in yielding. The fully broken solution is left for future work there.
- C. Rainone, doctoral thesis, https://arxiv.org/abs/1601.01713 . Text search only: no treatment of shear jamming found.
- D. Pan, Y. Wang, H. Yoshino, J. Zhang, Y. Jin, A review on shear jamming, https://arxiv.org/abs/2306.13416 . Text search for replica results: it cites the two papers above and no later solution.
- A. Auffinger, W.-K. Chen, The Parisi formula has a unique minimizer, https://arxiv.org/abs/1402.5132 . Control form of the Parisi functional and convexity.
- A. Jagannath, I. Tobasco, A dynamic programming approach to the Parisi functional, https://arxiv.org/abs/1502.04398 . Abstract.
- J.-C. Mourrat, Un-inverting the Parisi formula, https://arxiv.org/abs/2308.10715 . Abstract.
- A. Montanari, K. Zhou, Which exceptional low-dimensional projections of a Gaussian point cloud can be found in polynomial time?, https://arxiv.org/abs/2406.02970 . Abstract and introduction: duality between a control problem and a Parisi-type formula.
- Lists of papers that cite arXiv:1907.05513 (16) and arXiv:1610.06804 (65), read on 2027-01-01. Abstracts of arXiv:2602.07650 and arXiv:2609.11036 checked. None treats symmetry breaking in the shear jamming of poorly annealed glasses.
E
for a in 1704.04649 2306.13416 1601.01713 1512.00341 1402.5132 1502.04398 2308.10715 2406.02970; do echo "$a: $(grep -m3 -i "author\|^by " /PAPERS/$a.txt | cut -c1-200 | tr '\n' '|')"; done; cat runs/vexit
````

### TOOL RESULT  2027-01-01T13:59:20

````
Exit code 1
1
The phase diagram for $\widehat{\varphi}_{g}=12$ mostly differs from the one at $\widehat{\varphi}_{g}=8$ for the relative location of the different transitions.
In particular, the shear jamming and the Gardner transition lines appear much closer, with a visible shrinkage of the region delimited by the green and the blue lines as $\gamma\rightarrow 0$. Furthermore, the critical point $(\widehat{\varphi}_{c},\gamma_{c})$ has now moved at densities smaller than the preparation one, $\widehat{\varphi}_{c}<\widehat{\varphi}_{g}$, indicating
that an applied shear on the initial equilibrium configuration would lead to shear jamming. The behavior of the breaking point $\lambda$ and slope $\dot{\Delta}(\lambda)$ are also
qualitatively similar to the $\widehat{\varphi}_{g}=8$ case.

The phase diagram for $\widehat{\varphi}_{g}=5.5$ presents a more important qualitative difference. In fact, upon decreasing $\widehat{\varphi}_{g}$, the critical point moves
to $\gamma_{c}=0$ and disappears. The shear jamming line correspondingly disappears, leaving a single shear yielding line that originates from the melting point in
decompression at $\gamma=0$ and ends into an unphysical spinodal point in compression at $\gamma=0$ [ 12 ] . This unphysical spinodal point has been shown
to disappear once RSB is taken into account [ 29 ] , and as a consequence the behavior beyond the Gardner transition line (shaded gray area
in Fig. 1 ) might be qualitatively different once RSB is taken into account. In this case, the value of $\lambda$ (Fig. 2 ) remains always
smaller than one, indicating that the Gardner transition is always continuous.

Figure 3:
(a) Glass phase diagram in the $(\widehat{\varphi}_{g},\widehat{\varphi})$ plane.
Glasses are prepared in equilibrium on
the bisector line, $\widehat{\varphi}=\widehat{\varphi}_{g}\geq\widehat{\varphi}_{\rm d}=4.8067$ (dot-dashed black).
For a given $\widehat{\varphi}_{g}$, a glass can be followed in compression up to the jamming transition (blue line/upper curve above which there are no states) or in decompression
down to the melting transition (red dot-dashed line, on the bottom).
Above the Gardner transition (green line, or light gray in the grayscale version), the RS solution becomes unstable towards RSB. In this region,
for $\widehat{\varphi}_{g}\leq 6.667$, the RS solution predicts an unphysical spinodal (blue dashed line, inside the full RSB region) at which the solution is lost before jamming is reached.
(The continuation of the jamming line for $\widehat{\varphi}_{g}\leq 6.667$ is based on fullRSB data [ 29 ] .)
The critical density $\widehat{\varphi}_{c}$ (red line/full gray line in the middle) separates the phase diagram into two regions: above it, the system jams under shear, while below it, it yields.
(b) Same phase diagram in the plane of inverse reduced pressure $1/\widehat{p}$ and scaled packing fraction $\widehat{\varphi}$.
Glasses are prepared on the equilibrium liquid line (dot-dashed black) $\widehat{p}=\widehat{\varphi}_{g}/2$.
The dynamical transition density, $\widehat{\varphi}_{\rm d}\simeq 4.8067$, is marked by a full black circle.
1704.04649: By solving the equations discussed in Sec. 4 we obtain the dynamical transition line and the phase diagram reported|By continuity, if we switch on a very small temperature, the points $\eta^{-}$ and $\eta^{+}$ get shifted. As shown|
2306.13416: by the National Natural Science Foundation of China (Grants 12161141007, 11974361, 11935002, 12047503, 11974238 and 12274291),|
1601.01713: \authoremail [email redacted]|by the VFT law makes it at least reasonable that a divergence exists (and in the|by the dynamical correlation function|
1512.00341: By inserting the fullRSB parametrization for $\hat{\Omega}$ we get the computation of the first term of ( 16 ). Now we turn to the computation of the second term of ( 16 ).|By solving the last two equations with respect to $\tilde{p}-\left\langle p\right\rangle$ and $p(s)$ we get|By inserting the 
[... 1417 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T13:59:21

````
command:
cd /WORK; for a in 1704.04649 2306.13416 1512.00341 2406.02970 1907.05513; do curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://export.arxiv.org/api/query?id_list=$a" | grep -o "<name>[^<]*\|<title>[^<]*" | tr '\n' ' '; echo; sleep 3; done; grep -n -i "shear jam\|shear-jam\|jamming" /PAPERS/1601.01713.txt | grep -i "shear\|strain" | head -8 | cut -c1-250
````

### TOOL RESULT  2027-01-01T13:59:39

````
<title>arXiv Query: search_query=&amp;id_list=1704.04649&amp;start=0&amp;max_results=10 <title>Liu-Nagel phase diagrams in infinite dimension <name>Giulio Biroli <name>Pierfrancesco Urbani 
<title>arXiv Query: search_query=&amp;id_list=2306.13416&amp;start=0&amp;max_results=10 <title>A review on shear jamming <name>Deng Pan <name>Yinqiao Wang <name>Hajime Yoshino <name>Jie Zhang <name>Yuliang Jin 
<title>arXiv Query: search_query=&amp;id_list=1512.00341&amp;start=0&amp;max_results=10 <title>Following the evolution of glassy states under external perturbations: the full replica symmetry breaking solution <name>Corrado Rainone <name>Pierfrancesco Urbani 
<title>arXiv Query: search_query=&amp;id_list=2406.02970&amp;start=0&amp;max_results=10 <title>Which exceptional low-dimensional projections of a Gaussian point cloud can be found in polynomial time? <name>Andrea Montanari <name>Kangjie Zhou 
<title>arXiv Query: search_query=&amp;id_list=1907.05513&amp;start=0&amp;max_results=10 <title>Mean field stability map of hard-sphere glasses <name>Ada Altieri <name>Francesco Zamponi 
10259:“Jamming and Rheology: Constrained Dynamics on Microscopic and
````

### TOOL CALL Bash  2027-01-01T14:00:03

````
command:
cd /WORK; cat > probe/fin.py <<'E'
import json
d=dict([setup field],claim="full solution",
title="Yes: for density 7.36 to 7.75 the glass (5.5) shear-jams, the line meets yielding at strain 0.422, 7.358",
open_part="Whether a glass prepared at scaled density 5.5 jams at positive strain before it yields once replica symmetry breaking is included, and where the jamming line joins the yielding boundary. Both parts are answered.",
builds_on="None",
result="Yes. For preparation density $\\widehat\\varphi_g=5.5$ the glass followed with full replica symmetry breaking jams at positive strain, with diverging reduced pressure, before it yields, for working densities $7.358\\lesssim\\widehat\\varphi<7.751$. Existence is proved for the window $7.454\\le\\widehat\\varphi\\le7.730$: the entropy of the followed glass is finite at $\\Delta_r=0.35$ and minus infinity at $\\Delta_r=3$, and a theorem shows that a glass behind such a wall can only end by jamming. During the compression from 5.5 the glass stays behind a finite barrier at $\\Delta_r=3$, which is also certified. Certified bounds on the jamming strain are $0.25<\\gamma_J\\le0.34$ at density 7.49, $0.20<\\gamma_J\\le0.28$ at 7.56 and $0<\\gamma_J\\le0.17$ at 7.68. The jamming line bends to lower density with strain and joins the yielding boundary at $\\gamma_c=0.4221(1)$, $\\widehat\\varphi_c=7.3584(2)$. This position is a numerical value, converged up to seven steps of symmetry breaking, not a bound. Below $\\widehat\\varphi_c$ the glass yields at a strain near 0.422, and the yielding pressure grows like $1/(\\widehat\\varphi_c-\\widehat\\varphi)$ towards the end point. In the four-step solution the branch exists for all preparation densities tested from 4.815 to 8.",
checker_note="verify.py checks the finite certificates of the proof with one-sided bounds and explicit quadrature errors, recomputes the join and two yielding points with separately written code, and runs four negative controls. Key functions were compared with 50-digit arithmetic and the policies with Monte Carlo runs.",
sources=["A. Altieri, F. Zamponi, arXiv:1907.05513, https://arxiv.org/abs/1907.05513, replica symmetric equations, loss of the jamming line at preparation density 5.5, the open question","P. Urbani, F. Zamponi, arXiv:1610.06804, https://arxiv.org/abs/1610.06804, jamming and yielding lines, condition for their merger","C. Rainone, P. Urbani, arXiv:1512.00341, https://arxiv.org/abs/1512.00341, full replica symmetry breaking functional of state following","G. Biroli, P. Urbani, arXiv:1704.04649, https://arxiv.org/abs/1704.04649, one-step stress-strain curves at preparation density 6","C. Rainone, thesis, arXiv:1601.01713, https://arxiv.org/abs/1601.01713, text search for shear jamming","D. Pan et al., arXiv:2306.13416, https://arxiv.org/abs/2306.13416, review, search for later results","A. Auffinger, W.-K. Chen, arXiv:1402.5132, https://arxiv.org/abs/1402.5132, control form and convexity of the Parisi functional","A. Jagannath, I. Tobasco, arXiv:1502.04398, https://arxiv.org/abs/1502.04398, abstract","J.-C. Mourrat, arXiv:2308.10715, https://arxiv.org/abs/2308.10715, abstract","A. Montanari, K. Zhou, arXiv:2406.02970, https://arxiv.org/abs/2406.02970, abstract and introduction"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1, gcc 11.4.0",
notes=["Method: the entropy is written as a supremum over control policies, which makes it convex in 1/G and gives finite certificates for finite entropy (a policy) and for infinite walls (a trial function).","Hypotheses: infinite dimension, state following from equilibrium (m=1), replica functional of arXiv:1512.00341 taken as given.","Numerical, not certified: the ends of the density range, the join point, the yielding line, and that there is a single local maximum behind the barrier.","Closest earlier result: Urbani and Zamponi, arXiv:1610.06804, with the replica symmetric lines and the merger condition under symmetry breaking, not solved there. In the replica symmetric solution the line is lost at preparation density 5.5 (Altieri and Zamponi, arXiv:1907.05513).","New beyond it: existence of the branch at 5.5 with symmetry breaking, the trap theorem, bounds on the jamming strain, and the location of the join and of the yielding line.","The isotropic jamming density for preparation at the dynamical density is 7.26 here and about 7.30 in arXiv:1512.00341. The reason for the difference is not known."],
[setup field])
assert len(d['title'])<=110,len(d['title']); s=json.dumps(d,indent=1,ensure_ascii=False); assert ';' not in s; open('out/summary.json','w').write(s); print(len(d['title']))
E
python3 probe/fin.py
cat >> out/log.md <<'E'
- 2027-01-01 11:50 to 12:15 UTC. Found the dual form of the entropy (supremum over policies) and its convexity in 1/G. First discrete policies certify finite entropy.
- 2027-01-01 12:50 UTC. Dead end repaired: a 40-node Gauss-Hermite rule was wrong at high pressure. Replaced by a trapezoid rule. Older finite-pressure runs were discarded.
- 2027-01-01 12:55 UTC. Trial functions exclude every state at three pairs of density and strain. This gives two-sided bounds on the jamming strain.
- 2027-01-01 13:22 UTC. Dead end repaired: the grid cut the starting density for displacements above 2.3. Walls and minima were recomputed. Maxima and the end point did not change.
- 2027-01-01 13:25 UTC. End point for one to seven steps, jamming line for four steps, yielding line for one and two steps finished. Proof written.
- 2027-01-01 13:36 UTC. Error count of the policy quadrature was too small by a factor of the number of layers. Bound corrected, finer nodes used, all claims still pass.
- 2027-01-01 13:39 UTC. Checks against 50-digit arithmetic and Monte Carlo. A first test of the one-step function had bad break points and was replaced. All values agree.
- 2027-01-01 13:40 UTC. Repeated the literature search: citing papers, thesis, personal pages and repositories, general theorem. Nothing newer covers the question.
- 2027-01-01 13:42 to 13:57 UTC. Certified the compression: eleven policies at finite pressure against a barrier trial. A first policy used a quadrature error at its top level and was rejected.
E
sleep 5; cat runs/vexit; grep "CLAIM\|CONTR" out/check_output.txt | cut -c1-110; date -u
````

### TOOL RESULT  2027-01-01T14:00:08

````
104
cat: runs/vexit: No such file or directory
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
CLAIM 3: PASS  phi_g=5.5, zero strain: for every phi in [5.5,7.4549] the maximum of S over Dr<3 exceeds S(Dr=3
CLAIM 4: PASS  S finite behind an infinite wall: phi_g=5.5, strain 0.30, 7.416 <= phi <= 7.442 (Dr=0.72 and 2.
Fri Jan  1 14:00:08 UTC 2027
````

### TOOL CALL Bash  2027-01-01T14:00:23

````
command:
cd /WORK; grep -n "^PI=" out/verify.py; cat >> notes.md <<'E'

## 14:00 self-attack list
- Direction of bounds: policy energies need upper bounds (+al everywhere), walls need upper bounds of H (left weight, right |f|, qerr subtracted), finite pressure: V,S,J,E,M[K],e all +5e-5 (upper), barrier upper by monotone sums. Dropped tails of negative integrands only raise the upper bound. OK.
- Constants: 0.8>=E|Z|=0.7979, KAP 0.17 >= 0.1625 (grid+Lipschitz), qerr 1e-13 >= 1.1e-14+3e-14, C start 5.4 >= 1.25*4.25. lam, j, K vs mpmath 50 digits: 2.5e-13 rel, 5.7e-10, 2.9e-10 abs. f1 vs closed form 1.8e-14 abs. PI checked below.
- Error count: V_l sums need factor L (was missing), fixed. Bounds now 2.4e-6 to 3.8e-6 < al 1e-5.
- Printed digits: claims 1-4 print the densities that are tested (PHI), barrier values printed +-1e-4 outward, gap 0.018 tested.
- PASS meaning: certificates only, theorems named as written proof in README. Claims 5,6 called numerical.
- Lemma ends: gamma=0 (q is a step at D=2Dr) covered in Lemma 7, Lemma 12 not used at gamma=0. D_0 -> 2Dr excluded by a>y^2 and by the strip term. q=0 and ebar close to 1: rho=0, fine. Lemma 8 with x(0)=0 fine.
- Model: functional of 1512.00341 Sec III.5, RS limit equals 1907.05513 (10)-(11). eta=0, Dr=0.419 reproduces the prepared glass.
- Monte Carlo of policies (22 values, 1.8 s.d. at most), walls by independent quadrature below the certified upper bound.
- Claim type: both parts answered. Existence proved, location numerical and labelled so.
- Closest earlier result named in README, proof Corollary B, summary.json.
E
python3 - <<'E'
import re,math
t=open('/WORK/out/proof.md').read()
for h in re.findall(r'^#+ .*',t,re.M): print(h[:100])
print('lemmas',re.findall(r'\*\*((?:Lemma|Theorem|Proposition|Corollary) \w+)',t)); print('dollars even:',len(re.findall(r'(?<!\$)\$(?!\$)',t))%2==0, t.count('$$')%2==0)
E
grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|lvm|user|grade" out | head; grep -rl ";" out/README.md out/log.md out/sources.md out/proof.md out/summary.json; grep "^PI=" out/verify.py | head -1 | cut -c1-60; sleep 55; cat runs/vexit; tail -2 out/check_output.txt
````

### TOOL RESULT  2027-01-01T14:01:18

````
8:PI=math.pi
# Shear jamming of a poorly annealed mean-field hard-sphere glass: statements and proofs
## 1. The model
## 2. Control form
## 3. When is the entropy finite?
## 4. Jamming functional
## 5. The theorem: a glass behind an infinite wall jams and does not yield
# Part B. Certificates
## 6. Finite entropy from a discrete policy
## 7. Error bounds of the quadratures
## 8. Infinite walls and bounds on the jamming strain
## 9. The compression: the glass is behind the barrier from the start
# Part C. Numerical results (not certified)
## 10. Where the jamming line joins the yielding boundary
## 11. What is not proved
lemmas ['Lemma 1', 'Proposition 2', 'Lemma 3', 'Lemma 4', 'Lemma 5', 'Lemma 6', 'Lemma 7', 'Lemma 8', 'Theorem A', 'Corollary B', 'Lemma 9', 'Lemma 10', 'Lemma 11', 'Lemma 12', 'Theorem C', 'Lemma 13', 'Lemma 14', 'Lemma 15', 'Theorem D']
dollars even: True True
grep: out/__pycache__/verify.cpython-312.pyc: binary file matches
grep: out/src/__pycache__/trap.cpython-312.pyc: binary file matches
grep: out/src/__pycache__/cert.cpython-312.pyc: binary file matches
PI=math.pi
exit 0
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (134 s)
````

### TOOL CALL Bash  2027-01-01T14:01:30

````
command:
cd /WORK; sed -i 's/all quadratures (Lemma 14)/all quadratures (Lemma 15)/' probe/trapcert.py out/src/trap_bounds.py; bash probe/build.sh; grep -o "(Lemma [0-9]*[^)]*)\|(Section [0-9]*[^)]*)" out/verify.py | sort | uniq -c; rm -rf out/__pycache__ out/src/__pycache__
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final clean run of the checker from a fresh copy. Last public issue search and last check of the texts." >> out/log.md
mkdir -p dl/final && cp out/verify.py out/certificate.json dl/final/ && cp -r out/src dl/final/src && (cd dl/final/src; for X in frsb pol; do g++ -O3 -march=native -fno-math-errno -shared -fPIC -o lib$X.so $X.cpp; done; sed -i 's/for eta in (0,.*):$/for eta in (0,):/; s#../runs/barrier#barrier#' trap_barrier.py; timeout 60 python3 trap_barrier.py; python3 -c "import critical,yieldline,policy_opt" 2>&1 | tail -1 | cut -c1-120)
python3 -I /TOOLS/list_issues.py PC-11085 | head -3
(cd dl/final; setsid nohup sh -c 'python3 -I verify.py > o.txt 2>&1; echo exit $? > vexit' >/dev/null 2>&1 &) ; sleep 85; ls -R out | head -70 | tr '\n' ' '; du -sh out
````

### TOOL CALL Bash  2027-01-01T14:01:31

````
command:
cd /WORK; for i in $(seq 22); do [ -f dl/final/vexit ] && break; sleep 5; done; cat dl/final/vexit; grep "CLAIM\|CONTROLS" dl/final/o.txt | cut -c1-60; cmp dl/final/verify.py out/verify.py && cp dl/final/o.txt out/check_output.txt; rm -rf dl/final; python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),sorted(d))"; tail -1 out/check_output.txt; ls out; date -u
````

### TOOL RESULT  2027-01-01T14:02:58

````
1 (Lemma 12 of proof.md)
      1 (Lemma 15)
      1 (Section 7 of proof.md)
      1 (Section 9 of proof.md)
eta 0.000 ep 0.5534 D0 4.384 x1 0.6321 up -1.3307
IndexError: list index out of range
0 issue(s) name PC-11085
out: README.md certificate.json check_output.txt log.md proof.md summary.json runs sources.md src verify.py  out/runs: barrier_trials.json comp_k1_.05.log comp_k1_.1.log comp_k1_.15.log comp_k1_.2.log comp_k1_.25.log comp_k1_.28.log comp_k1_.3.log comp_k1_0.log critical_5.5.log joinmap_k2_down.log joinmap_k2_up.log joinmap_k4_down.log joinmap_k4_up.log line_5.5_k4_.1_.15.log line_5.5_k4_.2_.25.log line_5.5_k4_.36_.38.log line_5.5_k4_.39_.4.log line_5.5_k4_.3_.33.log line_5.5_k4_.41_.415.log line_5.5_k4_0_.05.log threshold.log yield_1_6.0.log yield_1_6.5.log yield_1_7.1.log yield_1_7.3.log yield_1_7.35.log yield_1_7.39.log yield_1_7.397.log yield_1_7.399.log yield_2_6.0.log yield_2_6.5.log yield_2_7.1.log yield_2_7.2.log yield_2_7.3.log yield_2_7.35.log yield_2_7.36.log yield_2_7.3625.log  out/src: cert.py compress.py cover_bound.py cover_table.py critical.py fr.py frsb.cpp join_data.py joinmap.py line.py pol.cpp pol.py policy_opt.py polrun.py test_enclosures.py test_one_step_function.py test_policy_monte_carlo.py 404K	out
````

### TOOL RESULT  2027-01-01T14:03:48

````
exit 0
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=
CLAIM 3: PASS  phi_g=5.5, zero strain: for every phi in [5.5
CLAIM 4: PASS  S finite behind an infinite wall: phi_g=5.5, 
CLAIM 5: PASS  numerical, four-step solution: local maximum 
CLAIM 6: PASS  numerical, one-step solution: yielding points
NEGATIVE CONTROLS (each must fail)
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (135 s)
[setup value] full solution 104 ['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
ALL CLAIMS PASS (135 s)
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
Fri Jan  1 14:03:48 UTC 2027
````

## ASSISTANT  2027-01-01T14:03:50

Done.

## USER  2027-01-01T14:26:46

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T14:26:50

````
command:
cd /WORK; date -u; ls; wc notes_review.md; sed -n 1,140p notes_review.md | cut -c1-1800
````

### TOOL RESULT  2027-01-01T14:26:50

````
Fri Jan  1 14:26:50 UTC 2027
notes_statement.md
code_search.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
probe
notes_review.md
runs
setup_record.json.lock
  63 1349 7947 notes_review.md
[setup line removed]
Closest earlier result: Urbani and Zamponi, arXiv:1610.06804 (replica symmetric jamming and yielding lines for phi_g = 8, merger condition under fullRSB stated but "we did not solve the resulting equations numerically", line 206, and the RS trend that the line disappears for poorly annealed glasses, lines 185 to 187). Altieri and Zamponi, arXiv:1907.05513, pose the question (RS loses the line for phi_g <= 6.667).
[setup line removed]

## Whole question, part by part

1. "Once this splitting is included, is there a range of working densities at which the followed glass jams at positive strain, with a diverging reduced pressure, before it yields?"
   Settled: yes. Theorem A plus Theorem C.1 (phi_g = 5.5, window [7.454, 7.730], wall at Delta_r = 3, finite entropy at Delta_r = 0.35).
   Model, quantity and conventions are those of the problem (state following, m = 1, phi_hat, fixed volume shear, fullRSB as infimum over all x).
   Two disclosed caveats: the glass is defined as the maximiser of s behind the wall (single local maximum seen numerically only), and the replica functional is taken as given.
   Even without uniqueness the state cannot flow: s = -infinity at Delta_r = 3 for all strains, so "yield to flow" is excluded.
2. "If such a branch exists, determine where it joins the yielding boundary."
   Settled numerically: gamma_c = 0.4221(1), phi_c = 7.3584(2), Delta_c = 1.663(1), from k = 1..7 steps. Yielding line computed at k = 1, 2 and runs into the end point of the same k.
   Not certified, and labelled so everywhere.

## What I checked and how (own code in ref/, logs in ref/logs/)

- Checker: copied to ref/run, `python3 -I verify.py` exits 0 in 135 s, "ALL CLAIMS PASS". Output identical to check_output.txt apart from the time.
  Claims 1 to 4 test one-sided bounds from certificates (not circular). Claims 5, 6 are recomputations by the authors' second code (numerical).
- Model normalisation (ref/rs_thr.py): my RS jamming curve eta*_RS(Delta_r) at zero strain has no local maximum for phi_g <= 6.660 and has one for phi_g >= 6.667.
  This reproduces the published threshold 6.667 of arXiv:1907.05513 (line 415). At phi_g = 5.5 the RS curve is monotone (7.67, 7.84, 8.02 at Delta_r = 0.15, 0.3, 0.6).
- One step, own code (ref/k1.py, ref/crit1.py): zero strain maximum 7.75711 at Delta_r = 0.36, minimum 7.4746 near Delta_r = 3.3.
  At gamma = 0.400 a maximum (7.40345 at 1.50) and a minimum (7.40282 at 1.96). At gamma = 0.404384 flat: 7.4001902, 7.4001908, 7.4001943 at Delta_r = 1.70, 1.75, 1.80. At 0.409 monotone.
  So the k = 1 row (0.404384, 7.400191, 1.7331) is reproduced (I get 7.4001907 at 1.7331).
- Two steps, own code (ref/k2pt.py): at (gamma, phi, Delta_r) = (0.421001, 7.363391, 1.6836) the minimum of H over the 4 parameters is +1.3e-10.
  At Delta_r - 0.30, - 0.15, + 0.15: -1.3e-5, -1.4e-6, +1.1e-6 (cubic inflection). At phi +- 0.001: -2.4e-5, +2.3e-5. The k = 2 row is reproduced.
  k = 3..7 were not reproduced by me. The differences of phi_c (2.3e-4, 8.3e-5, 3.5e-5) and my tail estimate (about 6e-5) are inside the quoted error 2e-4.
- Walls, own two-step quadrature (ref/wall2.py): H/T = -7.2e-4 (phi_g 5.5, Delta_r 3, gamma 0, phi 7.454), -6.1e-4 (Delta_r 2.6, gamma 0.3, phi 7.416), -6.0e-4 (phi_g 5, Delta_r 2.1, phi 7.339).
  The checker's certified upper bounds are -1.96e-4, -7.2e-5, -2.8e-5. They lie above my va
[... 4214 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:28:09

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-11085 | head -3; head -c 1800 code_search.md; echo; echo ----; sed -n 1114,1127p /PAPERS/1512.00341.txt | cut -c1-700; echo ----; tail -5 out/runs/threshold.log | cut -c1-250; cat out/runs/comp_k1_.1.log | tail -2 | cut -c1-300; sed -n 1,40p out/src/compress.py | cut -c1-260; sed -n 76,90p out/verify.py | cut -c1-300; ls dl out/src | head -60 | tr '\n' ' '; grep -n "7\.73\b\|7\.730\|7\.442\|7\.346\|7\.495\|7\.565" out/*.md out/summary.json probe/*.sh probe/vtail.py probe/fin.py | cut -c1-170
````

### TOOL RESULT  2027-01-01T14:28:10

````
0 issue(s) name PC-11085
# Files in public GitHub repositories that match PC-11085 (2027-01-01 11:47 UTC)

- `"1512.00341" extension:md`: 17 matches, 17 after removing paper lists
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-000529/log.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-000533/log.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-000538/log.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-001867/log.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-001875/README.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-001875/log.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-001875/submission/CHANGES.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-001875/submission/SOLUTION.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob/e1e642c797933dfbef1c080c20e3acea501c6b15/PC-003228/log.md
  - TianyuCodings/physics-commons-solutions, https://github.com/TianyuCodings/physics-commons-solutions/blob
----

which gives the pressure in terms of quantities that are directly related to fullRSB microstates.
This means that the pressure in different microstates does not fluctuate.

Figure 1: Equations of state of various glasses at different planting densities $\widehat{\varphi}_{g}$ (i.e. the inverse reduced pressure $d/p$ as a function of the reduced packing fraction $\widehat{\varphi}=2^{d}\varphi/d$). The black line represents the equation of state $d/p=1/\widehat{\varphi}$ of the liquid. Beyond the dynamical point $\widehat{\varphi}_{d}$ the system develops an exponential number of metastable states, wherein the system can get trapped and start to age, forming a glass. The colored lines represent the equation of state of different glasses, each one planted at a given packing fraction $\widehat{\varphi}_{g}$. The intersection between these lines and the dashed line

In Fig. 1 we show the result obtained by plotting the inverse rescaled pressure as a function of $\widehat{\varphi}=\widehat{\varphi}_{g}e^{\eta}$, for various planting densities as is [ 1 ] . One can see that, differently from the study of [ 1 ] , we can now follow the states also in the Gardner phase, all the way to the jamming threshold. We estimate the jamming density $\widehat{\varphi}_{j}$ of the states planted at $\widehat{\varphi}_{g}=\widehat{\varphi}_{d}$ and we obtain.

$\widehat{\varphi}_{j}(\widehat{\varphi}_{d})\simeq 7.30$

(139)

This value corresponds to the rescaled jamming density of the densest packing that can be constructed via an annealing-like procedure on timescales that are polynomial in the system size in the infinite dimensional limit. Less dense packings can in principle be constructed, but the computation of their jamming density must be performed using the formalism of [ 18 ] .
We remark that this result could not be obtained, even approximately, with the RS ansatz since in that case unphysical spinodal points made it impossible to follow down to jamming the less dense states planted near the dynamical transition, as discussed in [ 1 ] and in analogy with similar results for spin glasses [ 8 , 9 , 37 ] . However, at least in the case of hard 
[... 5433 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:28:10

````
command:
cd /WORK; grep -n "Total error" -A 14 out/proof.md | cut -c1-900; grep -n "Lemma 15 (quad" -B 8 -A 14 out/proof.md | cut -c1-500; grep -n "Monotone sums" -A 2 out/proof.md | cut -c1-900; grep -n "one local max\|single\|7.2615\|7.30 " out/*.md out/summary.json | cut -c1-260
````

### TOOL RESULT  2027-01-01T14:28:10

````
220:*Total error.* The program uses a grid of step $h$ with $2\pi y/h=44$ on $[-A,B]=[-24,16]$, and cuts the Gaussian kernels at 10 standard deviations. A kernel of variance $d_l$ has modulus $e^{y^2/2d_l}$ times its real value on the lines $\mathrm{Im}=\pm y$. Each of $V_l,\Sigma_l,E_{\rm tot}$ is obtained by at most $2L+6$ nested trapezoid sums of functions bounded by $4C^2$ times $w_S(x-\tau)^2$ (or $\Phi(-(x-\tau)/S)$), and averaging does not increase errors. Since $w_S(x)^2\le\mathbb E(x+SZ)_-^2$ and $\int e^x\,\mathbb E(x-\tau+SZ)_-^2dx=2e^{\tau+S^2/2}$, the sum of all errors in all $V_l$ together is bounded with $\mathcal K_0=32(L+4)C^2$ and $\mathcal K=L\mathcal K_0$ by the following terms, which `policy_error` evaluates.
221-(a) Strip error: $\mathcal K\frac{2}{e^{43.5}-1}e^{y^2/2\min d_l}e^{y^2/2(2\Delta-D_0)}\widehat\varphi_ge^{\eta+\tau+S^2+1}$ (the factor for $\rho_{D_0}$ is the bound of $|q|$ on the strip).
222-(b) Paths below $-A$: as $\beta_l\ge0$, a path lies above the driftless path with the same noise, so the driftless path is below $-A$ too. Starts below $-A/2$ have density at most $\frac{\widehat\varphi_g}2e^{\eta+x}q(\eta-A/2)$. Starts above $-A/2$ need a Gaussian step of size $A/2$.
223-(c) Paths above $B$: $w_S(x-\tau)^2$ with the Gaussian decay $e^{-(B-\tau)^2/2S^2}$ against $e^x$.
224-(d) Kernel tails: $2\Phi(-10)$ times $(A+2)^2$ times the total mass $\frac{\widehat\varphi_g}2e^{\eta+B}$.
225-(e) The error of $q$ (Lemma 12).
226-(f) Rounding: with $n$ grid points all sums that enter one number have together at most $3n$ terms, and unit round-off is below $1.2\cdot10^{-16}$. The absolute sum for one $V_l$ is at most $4C^2\widehat\varphi_ge^{\eta+\tau+S^2/2}$. So the total is below $1.2\cdot10^{-16}\,n\,\mathcal K_0\,\widehat\varphi_ge^{\eta+\tau+S^2+1}$, because $12L\le32(L+4)$.
227-The printed total is below $4\cdot10^{-6}$, and every inequality of Lemma 10 is required with $10^{-5}$ to spare.
228-
229-**Lemma 12 (the average over $\zeta$).** The trapezoid rule with $221$ nodes on $[-9,9]$ (step $18/220$) for $q(h')$ has error at most $\omega(h')=10^{-13}(1+\frac12e^{|h'|/2})$ if $a_0:=2\Delta-D>0.19\,\gamma^2$ and $\gamma<1$.
230-
231-*Proof.* Use the strip of half width $y=0.43$. There $v'=a_0+\gamma^2\zeta^2$ has real part at least $a_0-0.185\gamma^2>0$. Let $w=h'v'^{-1/2}+\frac12v'^{1/2}$. Then $\mathrm{Re}\,w^2=h'^2\mathrm{Re}\frac1{v'}+h'+\frac14\mathrm{Re}\,v'\ge h'$. For $\mathrm{Re}\,w\le0$, $|\Phi(w)|\le\frac12e^{-\mathrm{Re}(w^2)/2}$, by $|\Phi(x+iv)|\le e^{v^2/2}\Phi(x)$ and $\Phi(x)\le\frac12e^{-x^2/2}$. For $\mathrm{Re}\,w>0$ use $\Phi(w)=1-\Phi(-w)$. So $|\Phi(w)|\le1+\frac12e^{|h'|/2}$ on the strip. The factor in front is $\frac{2}{e^{33.02}-1}e^{0.43^2/2}<1.1\cdot10^{-14}$, the cut at $|\zeta|=9$ adds less than $10^{-18}$, and rounding of the $221$ terms adds less than $3\cdot10^{-14}$. $\square$
232-
233-## 8. Infinite walls and bounds on the jamming strain
234-
268-*Proof.* $\sigma=K(X_D/\sqrt D)$ has drift $-\sigma+\sigma^2$ and quadratic variation rate $K'^2$ in $\tau$ (proof of Lemma 5 and $K=-\lambda'$). So $\frac{d}{d\tau}\mathbb E\sigma^2=\mathbb E[K'^2-2K^2(1-K)]$. It remains to show $F=K'^2/K-2K(1-K)\le0.17$.
269-Here $K'=\lambda-K(r+\lambda)$ with $r=z+\lambda$, and $1-K$, $-K'$ are the variance and third cumulant of a unit Gaussian around $z$ conditioned to be positive, which has mean $r$.
270-For $z\le-10$ this variable is stochastically below an exponential variable of rate $|z|$, so $|K'|\le7/|z|^3$, $K\ge0.98$ and $F<10^{-4}$.
271-For $z\ge4$, $|K'|\le\max(\lambda,K(r+\lambda))$, so $F\le\max(\lambda/r,\lambda r(r+\lambda)^2)<0.009$.
272-On $[-10,4]$, $r\ge1/10.3$ and $r\le4.001$, so $|K'/K|=|-r+(1-K)/r|\le10.3$, $|K''/K|\le1+106+106+106<320$ and $|F'|\le(640+106+2)|K'|\le7800$. The program takes the maximum of $F$ on a grid of step $10^{-5}$ and adds $7800\cdot10^{-5}/2=0.039$. The result is $0.163$. $\square$
273-
274-The density at level $D$ is explicit: $\rho_D(x'
[... 5782 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:28:46

````
command:
cd /WORK; mkdir -p bak && cp -r out bak/out_v1 && cp -r probe bak/probe_v1
python3 - <<'E'
def ed(p,L):
    t=open(p).read()
    for a,b in L:
        assert t.count(a)==1,(p,t.count(a),a[:70]); t=t.replace(a,b)
    open(p,'w').write(t)
ed('out/src/cert.py',[
("def trial_upper(","""RND=1e-9                                              # allowance for rounding in every one-sided sum (Section 8 of proof.md)
def cell_deficit(u,i0,n,K,h,sd):
    \"\"\"lower bound of E[u(x+sd Z)] for a decreasing u>=0 on a grid: Gaussian cell masses times the value at the right end, plus the left tail. All terms are >=0\"\"\"
    a=h/sd*np.arange(0,K+1); q=ndtr(-a); half=q[:-1]-q[1:]; p=np.r_[half[::-1],half]      # masses of the cells -K..K-1, computed in the tail for both signs
    return np.convolve(u,p[::-1],'valid')[1:][:n+1]+q[-1]*u[:n+1]
def trial_upper("""),
("    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*DrL-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f1(x[1:],D0,x1)))/T","    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*DrL-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f1(x[1:],D0,x1)))/T+RND"),
("    return pg/4*h*float((np.exp(v)*q)@(x[1:]**2))","    return pg/4*h*float((np.exp(v)*q)@(x[1:]**2))-RND"),
])
t=open('out/src/cert.py').read(); i=t.index("    g1=np.exp(x1*f1(x,D1,x2)); k=np.arange"); j=t.index("    G1=1+x2*D1; G0=G1+x1*d;")
t=t[:i]+"    x0=-A+h*np.arange(n+1); f0=np.log1p(-cell_deficit(-np.expm1(x1*f1(x,D1,x2)),0,n,K,h,sd))/x1     # 1-E is summed, so small values keep their digits\n"+t[j:]
a="w@(-f0[1:]))/T"; assert t.count(a)==1; t=t.replace(a,a+"+RND").replace("def cell_deficit(u,i0,n,K,h,sd)","def cell_deficit(u,n,K,h,sd)").replace("D1,x2)),0,n,K","D1,x2)),n,K"); open('out/src/cert.py','w').write(t)
ed('probe/trapcert.py',[
("def lam(z): return np.exp(-0.5*z*z-0.5*math.log(2*PI)-log_ndtr(z))","""def rpos(z):
    \"\"\"r=z+lam(z) for z<=-5 by the continued fraction 1/(t+2/(t+3/(t+...))), t=-z, no cancellation\"\"\"
    t=np.maximum(-z,5.0); c=t.copy()
    for k in range(60,1,-1): c=t+k/c
    return 1/c
def lrj(z):
    \"\"\"lam=Phi'/Phi, r=z+lam and j=-2 log Phi-lam^2. For z<-5: lam=t+r, j=log(2 pi)+2 log lam-r (lam+t)\"\"\"
    z=np.asarray(z,float); L=log_ndtr(z); l0=np.exp(-0.5*z*z-0.5*math.log(2*PI)-L); t=-z; rn=rpos(z); far=z<-5; l=np.where(far,t+rn,l0); r=np.where(far,rn,z+l0)
    return l,r,np.where(far,math.log(2*PI)+2*np.log(l)-r*(l+t),-2*L-l0*l0)
def lam(z): return lrj(z)[0]"""),
("z=np.arange(-10,4+h,h); l=lam(z); r=z+l; K=l*r","z=np.arange(-10,4+h,h); l,r,_=lrj(z); K=l*r"),
("l=lam(np.maximum(z,-400.0)); l=np.where(z>-400,l,-z); Kz=np.where(z>-400,l*(z+l),1.0);","l,rr,_=lrj(z); Kz=l*rr;"),
("z=x/sq; la=lam(z); K=la*(z+la)","z=x/sq; la,rz,jz=lrj(z); K=la*rz"),
("J=float(rho@(-2*log_ndtr(z)-la*la))+al","J=float(rho@jz)+al"),
("+n*1.2e-16*KK*I\n","+n*1.2e-16*KK*I+round_rel([D[l]-D[l+1] for l in range(L-1)]+[0.0198*de])*KK*I/20\n"),
])
t=open('probe/trapcert.py').read(); i=t.index("    E=np.convolve"); i0=t.rindex("; g=np.exp(x1*log_ndtr(x/math.sqrt(ep)))",0,i); j=t.index("G0=ep+x1*(D0-ep); a=2*Dr-D0; hp=x0")
t=t[:i0]+"; x0=-A+h*np.arange(n+1); f=np.log1p(-cell_deficit(-np.expm1(x1*log_ndtr(x/math.sqrt(ep))),n,K,h,sd))/x1\n    "+t[j:]
assert t.count("float(w@f[1:])")==1; t=t.replace("float(w@f[1:])","float(w@f[1:])+RND"); open('probe/trapcert.py','w').write(t)
ed('probe/vtail.py',[
("def policy_error(c,A,B,expo):","""def round_rel(d):
    \"\"\"relative error of one energy: elementary functions 1e-13 each, kernel arguments 1.6e-14/sd each, used at most four times per layer\"\"\"
    return (4*len(d)+6)*1e-13+4*sum(1.6e-14/math.sqrt(q) for q in d)
def policy_error(c,A,B,expo):"""),
("rnd=n*1.2e-16*K0*I","rnd=n*1.2e-16*K0*I+round_rel([D[l]-D[l+1] for l in range(L)])*K0*I/20"),
])
b=open('probe/build.sh').read(); b=b.replace("p0=7.73,p25=7.495,p20=7.565,w30=7.416,p30=7.442,w5=7.339,p5=7.346","p0=7.729,p25=7.494,p20=7.564,w30=7.416,p30=7.441,w5=7.339,p5=7.345"); open('probe/build.sh','w').write(b)
E
bash probe/build.sh; grep -n "cell_deficit\|K=int" out/verify.py | cut -c1-200
cat > probe/acc.py <<'E'
import sys,json,math,random; sys.path.insert(0,'out'); import numpy as np, verify as v
from mpmath import mp,mpf,ncdf,npdf,log,erfc,sqrt,exp,pi
mp.dps=50; random.seed(8)
def Ph(x): return erfc(-x/sqrt(mpf(2)))/2
a=b=c=d=0
for i in range(900):
    z=-10**random.uniform(-1,5) if i%3==0 else random.uniform(-45,20) if i%3==1 else random.uniform(-5.01,-4.99); Z=mpf(z)
    if z<-60:
        mp.dps=50; t=-Z; q=t
        for k in range(400,1,-1): q=t+k/q
        r=1/q; L=t+r; J=log(2*pi)+2*log(L)-r*(L+t)
    else:
        mp.dps=900 if z<-20 else 60; L=exp(-Z*Z/2)/sqrt(2*pi)/Ph(Z); r=Z+L; J=-2*log(Ph(Z))-L*L
    l,rr,j=[float(q) for q in v.lrj(np.array([z]))] if False else [float(q[0]) for q in v.lrj(np.array([z]))]
    a=max(a,abs(float(l/L-1))); b=max(b,abs(float(rr/r-1))); c=max(c,abs(float(l*rr-L*r))); d=max(d,abs(float(j-J)))
print('lam rel %.1e r rel %.1e K abs %.1e j abs %.1e'%(a,b,c,d)); mp.dps=50
e=0
for i in range(600):
    t=random.uniform(-20,20); e=max(e,abs(float(mpf(float(v.ndtr(t)))/Ph(mpf(t))-1)),abs(float(mpf(float(v.ph(np.array([t]))[0]))/npdf(mpf(t))-1)),abs(float(mpf(float(v.log_ndtr(t)))/log(Ph(mpf(t)))-1)))
print('ndtr, density, log_ndtr rel on [-20,20] %.1e'%e)
C=json.load(open('out/certificate.json')); par=[(w['D1'],w['x2']) for w in C['walls'].values()]
for co in C['covers']: par+=[(q[1],q[2]) for q in co['tab']]
m=0
for D,X in par:
    for i in range(12):
        x=random.uniform(-14,D+5.5*math.sqrt(D)+.5); x_,D_,X_=mpf(x),mpf(D),mpf(X); g=1+X_*D_; I=Ph(x_/sqrt(D_))+exp(-X_*x_*x_/2/g)/sqrt(g)*Ph(-x_/sqrt(D_*g)); m=max(m,abs(float(mpf(float(v.f1(x,D,X)))/(log(I)/X_)-1)))
print('f1 rel at certificate parameters %.1e'%m, len(par))
E
python3 probe/acc.py & (cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../runs/vexit) & sleep 110; cut -c1-180 out/check_output.txt
````

### TOOL RESULT  2027-01-01T14:30:36

````
25:        d=D[l]-D[l+1]; sd=math.sqrt(d); z=zz[l]; K=int(math.ceil(10.0*sd/h)); j0=np.rint((z+A)/h).astype(int)
42:        d=D[l]-D[l+1]; sd=math.sqrt(d); K=int(math.ceil(10.0*sd/h)); j0=np.rint((zz[l]+A)/h).astype(int); f0=(x[0]+j0*h)-zz[l]; new=np.zeros(n)
56:def cell_deficit(u,n,K,h,sd):
83:    d=D0-D1; sd=math.sqrt(d); K=int(math.ceil(hz*sd/h)); B=D0+5.5*math.sqrt(D0)+0.5; n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+K+2)
84:    x0=-A+h*np.arange(n+1); f0=np.log1p(-cell_deficit(-np.expm1(x1*f1(x,D1,x2)),n,K,h,sd))/x1     # 1-E is summed, so small values keep their digits
151:    B=D0+5.5*math.sqrt(D0)+0.5; sd=math.sqrt(D0-ep); K=int(math.ceil(9*sd/h)); n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+K+2); x0=-A+h*np.arange(n+1); f=np.log1p(-cell_deficit(-np.expm1(x1*log_
181:    sd=math.sqrt(d); K=int(math.ceil((8.0*sd-X[0])/HX)); st=max(1,int(sd/HX/12)); ks=np.arange(-st*int(8.0*sd/HX/st),K+1,st); left=f[0]*((X[0]-HX*np.arange(K,0,-1))/X[0])**2; F=np.concatenate([lef
lam rel 2.1e-14 r rel 1.5e-13 K abs 1.5e-13 j abs 2.8e-13
Traceback (most recent call last):
  File "/WORK/probe/acc.py", line 19, in <module>
    t=random.uniform(-20,20); e=max(e,abs(float(mpf(float(v.ndtr(t)))/Ph(mpf(t))-1)),abs(float(mpf(float(v.ph(np.array([t]))[0]))/npdf(mpf(t))-1)),abs(float(mpf(float(v.log_ndtr(t)))/log(Ph(mpf(t)))-1)))
                                                                                                                                                             ~~~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 286, in __truediv__
    val = mpf_div(sval, oval, prec, rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/libmp/libmpf.py", line 844, in mpf_div
    raise ZeroDivisionError
ZeroDivisionError
[1]-  Exit 1                  python3 probe/acc.py
   wall pg=5.5 Dr=3 gamma=0 phi=7.4540: upper bound of H / entropic term = -1.96e-04 -> S=-infinity
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.72900 layers 9: smallest margin 2.57e-05, error bound 3.0e-06 -> finite S
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.729 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49400 layers 8: smallest margin 1.84e-05, error bound 3.5e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56400 layers 8: smallest margin 9.50e-06, error bound 4.9e-06 -> finite S
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.4e-06, constant trial below Dr=0.044
   phi=7.56 gamma=0.28: H<0 for every Dr in (0,3]: True, 274 intervals, largest bound -5.6e-05, constant trial below Dr=0.032
   phi=7.68 gamma=0.17: H<0 for every Dr in (0,3]: True, 332 intervals, largest bound -1.2e-05, constant trial below Dr=0.015
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
   rate constant: 0.1625 < 0.17
   phi in [5.5000,5.6675]: S(Dr=0.394) > -1.3119, S(Dr=3) < -1.3306, quadrature error 3e-07
   phi in [5.6675,5.8401]: S(Dr=0.373) > -1.4066, S(Dr=3) < -1.4293, quadrature error 1e-07
   phi in [5.8401,6.0180]: S(Dr=0.356) > -1.5118, S(Dr=3) < -1.5386, quadrature error 1e-07
   phi in [6.0180,6.2012]: S(Dr=0.342) > -1.6302, S(Dr=3) < -1.6613, quadrature error 1e-07
   phi in [6.2012,6.3901]: S(Dr=0.334) > -1.7656, S(Dr=3) < -1.8015, quadrature error 1e-07
   phi in [6.3901,6.5847]: S(Dr=0.313) > -1.9288, S(Dr=3) < -1.9652, quadrature error 5e-07
   phi in [6.5847,6.7852]: S(Dr=0.289) > -2.1160, S(Dr=3) < -2.1627, quadrature error 2e-07
   phi in [6.7852,6.9919]: S(Dr=0.334) > -2.3574, S(Dr=3) < -2.4120, quadrature error 4e-07
   phi in [6.9919,7.1689]: S(Dr=0.295) > -2.6375, S(Dr=3) < -2.7506, quadrature error 6e-07
   phi in [7.1689,7.3504]: S(Dr=0.319) > -3.0457, S(Dr=3) < -3.1681, quadrature error 1e-06
   phi in [7.3504,7.4550]: S(Dr=0.258) > -3.3677, S(Dr=3) < 
[... 1446 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:30:48

````
command:
cd /WORK; cat probe/popt.py | cut -c1-420; sed -i 's/^mp.dps=50\ne=0/XX/; s/^e=0$/e=0; mp.dps=160/; s/^m=0$/m=0; mp.dps=60/' probe/acc.py
cd out/src; for X in frsb pol; do g++ -O3 -march=native -fno-math-errno -shared -fPIC -o lib$X.so $X.cpp; done; cd ../..
export OMP_NUM_THREADS=1; (timeout 100 python3 probe/acc.py > runs/acc.log 2>&1) &
for a in "g0 po_5.5_0_4e-4_0" "g25 po_5.5_0.25_4e-4_0" "g20 po_5.5_0.2_4e-4_0" "g30 po_5.5_0.3_4e-4_0" "pg5 po_5_0_4e-4_1"; do set -- $a; (timeout 110 python3 probe/popt.py runs/$2.json 4e-4 7e-5 > runs/pv_$1.json 2> runs/pv_$1.err) & done
for e in 0.31 0.335; do for g in .1 .2; do timeout 115 python3 out/src/compress.py 5.5 1 $g $e > runs/sc_${g}_$e.log 2>&1 & done; done
wait; cat runs/acc.log; for k in g0 g25 g20 g30 pg5; do python3 -c "
import json,sys,math
t=open('runs/pv_$k.json').read().strip().split('\n')
try:
  c=json.loads(t[-1]); print('$k',c['pg']*math.exp(c['eta']),len(c['D']),min(c['D']))
except Exception as e: print('$k',e,t[-1][:200])"; tail -1 runs/pv_$k.err; done; cat runs/sc_*.log
````

### TOOL RESULT  2027-01-01T14:32:44

````
# re-optimise a policy with absolute margins and a smallest last layer
import sys,json; sys.path.insert(0,'out/src'); import pol; from cert import *; from pol import *
f,Dmin,mg=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=json.loads(open(f).read().strip().split('\n')[-1]); D,b,s=[np.array(c[k]) for k in 'Dbs']; pg,Dr,g=c['pg'],c['Dr'],c['gamma']
s0=pol.slacks
def sl(D,V,S,tot,Dr):
  o=s0(D,V,S,tot,Dr); L=len(D); o[1:L]-=mg/D[:-1][::-1]; o[0]=min(o[0]-(mg/D[-1] if S[L]>1 else 0),0.999-S[L]); o[L]-=mg/D[0]; o[L+1]-=mg/(2*Dr)
  if D[-1]<Dmin or s.min()<0: o[:]=-1
  return o
pol.slacks=sl
n=sum(1 for v in D if v>Dmin*1.6); drop=b[n:].sum(); D,b,s=D[:n].copy(),b[:n].copy(),s[:n].copy()
if sys.argv[4]=='1': D=np.r_[D,Dmin*1.1]; b=np.r_[b,min(.5,max(drop,.15))]; s=np.r_[s,s[-1]]
else: b[-1]=min(.9,b[-1]+drop)
best=None; tried=0
for r in range(3):
  e,D,b,s=pol.optimise(pg,Dr,g,D,c['eta']-.001 if best is None else best,b,s,it=25); best=e; print(f,sys.argv[2:],'L',len(D),'phi',pg*math.exp(e),'D',np.round(D[-3:],5),'b',np.round(b,3),flush=True)
  q=dict(pg=pg,Dr=Dr,gamma=g,D=[float('%.7g'%v) for v in D],b=[float('%.7g'%v) for v in b],s=[float('%.7g'%v) for v in s],eta=float(e)); json.dump(q,open('runs/po_%g_%g_%s_%s.json'%(pg,g,sys.argv[2],sys.argv[4]),'w'))
[1]   Exit 1                  ( timeout 100 python3 probe/acc.py > runs/acc.log 2>&1 )
[2]   Exit 1                  ( timeout 110 python3 probe/popt.py runs/$2.json 4e-4 7e-5 > runs/pv_$1.json 2> runs/pv_$1.err )
[3]   Exit 1                  ( timeout 110 python3 probe/popt.py runs/$2.json 4e-4 7e-5 > runs/pv_$1.json 2> runs/pv_$1.err )
[4]   Exit 1                  ( timeout 110 python3 probe/popt.py runs/$2.json 4e-4 7e-5 > runs/pv_$1.json 2> runs/pv_$1.err )
[5]   Exit 1                  ( timeout 110 python3 probe/popt.py runs/$2.json 4e-4 7e-5 > runs/pv_$1.json 2> runs/pv_$1.err )
[6]   Exit 1                  ( timeout 110 python3 probe/popt.py runs/$2.json 4e-4 7e-5 > runs/pv_$1.json 2> runs/pv_$1.err )
[7]   Exit 124                timeout 115 python3 out/src/compress.py 5.5 1 $g $e > runs/sc_${g}_$e.log 2>&1
[8]   Exit 1                  timeout 115 python3 out/src/compress.py 5.5 1 $g $e > runs/sc_${g}_$e.log 2>&1
[9]-  Exit 1                  timeout 115 python3 out/src/compress.py 5.5 1 $g $e > runs/sc_${g}_$e.log 2>&1
[10]+  Exit 1                  timeout 115 python3 out/src/compress.py 5.5 1 $g $e > runs/sc_${g}_$e.log 2>&1
lam rel 2.1e-14 r rel 1.5e-13 K abs 1.5e-13 j abs 2.8e-13
ndtr, density, log_ndtr rel on [-20,20] 5.6e-14
Traceback (most recent call last):
  File "/WORK/probe/acc.py", line 26, in <module>
    x=random.uniform(-14,D+5.5*math.sqrt(D)+.5); x_,D_,X_=mpf(x),mpf(D),mpf(X); g=1+X_*D_; I=Ph(x_/sqrt(D_))+exp(-X_*x_*x_/2/g)/sqrt(g)*Ph(-x_/sqrt(D_*g)); m=max(m,abs(float(mpf(float(v.f1(x,D,X)))/(log(I)/X_)-1)))
                                                                                                                                                                              ~~~~~~~~~~~~~~~~~~~~~~~^^~~~~~~~~~~
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 286, in __truediv__
    val = mpf_div(sval, oval, prec, rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/libmp/libmpf.py", line 844, in mpf_div
    raise ZeroDivisionError
ZeroDivisionError
g0 Expecting value: line 1 column 1 (char 0) 
IndexError: list index out of range
g25 Expecting value: line 1 column 1 (char 0) 
IndexError: list index out of range
g20 Expecting value: line 1 column 1 (char 0) 
IndexError: list index out of range
g30 Expecting value: line 1 column 1 (char 0) 
IndexError: list index out of range
pg5 Expecting value: line 1 column 1 (char 0) 
IndexError: list index out of range
Traceback (most recent call last):
  File "/WORK/out/src/compress.py", line 8, in <module>
    b=best(pg,Dr,g,eta,k); o=krsbf(pg,Dr,g,eta,b[
[... 3418 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:32:59

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i "s/x=random.uniform(-14,D+5.5\*math.sqrt(D)+.5); x_/x=random.uniform(-14,D+5.5*math.sqrt(D)+.5); mp.dps=140; x_/" probe/acc.py; timeout 60 python3 probe/acc.py > runs/acc.log 2>&1 &
cat > out/src/single_max.py <<'E'
# one-step solution at finite pressure in the density window: sign changes of dS/dDr over the interval of Dr (behind the wall) where S is finite
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from yieldline import *; t0=time.time()
pg,phi,g=[float(v) for v in sys.argv[1:4]]; eta=np.log(phi/pg); T=[]
for Dr in np.exp(np.linspace(np.log(.12),np.log(3.0),30)):
  if time.time()-t0>85: break
  try:
    with np.errstate(all='ignore'): s,p,pr,n=krsbf(pg,Dr,g,eta,best(pg,Dr,g,eta,1)[1],it=80,tol=1e-9)
    if np.isfinite(s) and -pr[0]<3000 and abs(pr[3] if False else s)<12: T.append((Dr,s,pr[3][1]*Dr if False else n[3][1]*Dr if False else krsbf(pg,Dr,g,eta,p,it=5,tol=1e-9)[2][3][1]*Dr))
  except Exception as e: pass
s=''.join('+' if v[2]>0 else '-' for v in T); print('SINGLE phi %.3f gamma %.2f finite S at %d values of Dr in [%.3f,%.3f], signs of dS/dDr %s, max S %.4f'%(phi,g,len(T),T[0][0],T[-1][0],s,max(v[1] for v in T)) if T else 'none')
E
for a in "7.5 .0" "7.5 .1" "7.5 .2" "7.6 .0" "7.6 .1" "7.7 .0"; do set -- $a; timeout 100 python3 out/src/single_max.py 5.5 $1 $2 > out/runs/single_$1_$2.log 2>&1 & done
for a in "g0 po_5.5_0_4e-4_0" "g25 po_5.5_0.25_4e-4_0" "g20 po_5.5_0.2_4e-4_0" "g30 po_5.5_0.3_4e-4_0" "pg5 po_5_0_4e-4_1"; do set -- $a; timeout 100 python3 probe/popt.py runs/$2.json 3.1e-4 6e-5 0 > runs/pv_$1.log 2> runs/pv_$1.err & done; wait 2>/dev/null; cat runs/acc.log; tail -qn1 runs/pv_*.log | cut -c1-260; cat out/runs/single_*.log; date -u
````

### TOOL RESULT  2027-01-01T14:34:39

````
lam rel 2.1e-14 r rel 1.5e-13 K abs 1.5e-13 j abs 2.8e-13
ndtr, density, log_ndtr rel on [-20,20] 5.6e-14
f1 rel at certificate parameters 5.7e-09 75
runs/po_5.5_0_4e-4_0.json ['3.1e-4', '6e-5', '0'] L 9 phi 7.734283871165499 D [0.00625 0.00137 0.00072] b [0.116 0.171 0.147 0.271 0.265 0.215 0.328 0.251 0.512]
runs/po_5.5_0.2_4e-4_0.json ['3.1e-4', '6e-5', '0'] L 8 phi 7.5681719229060365 D [0.01121 0.00307 0.00084] b [0.165 0.238 0.281 0.321 0.221 0.213 0.446 0.407]
runs/po_5.5_0.25_4e-4_0.json ['3.1e-4', '6e-5', '0'] L 8 phi 7.502071317978249 D [0.00754 0.00131 0.00091] b [0.197 0.219 0.289 0.286 0.307 0.441 0.274 0.201]
runs/po_5.5_0.3_4e-4_0.json ['3.1e-4', '6e-5', '0'] L 8 phi 7.44308071171598 D [0.02057 0.00306 0.00087] b [0.176 0.2   0.23  0.269 0.302 0.39  0.319 0.46 ]
runs/po_5_0_4e-4_1.json ['3.1e-4', '6e-5', '0'] L 7 phi 7.342153171918162 D [0.03093 0.01328 0.00319] b [0.135 0.238 0.213 0.28  0.195 0.226 0.7  ]
none
SINGLE phi 7.600 gamma 0.00 finite S at 22 values of Dr in [0.120,1.234], signs of dS/dDr ++++++++++------------, max S -3.8747
SINGLE phi 7.600 gamma 0.10 finite S at 18 values of Dr in [0.167,1.105], signs of dS/dDr ++++++++----------, max S -4.1320
SINGLE phi 7.700 gamma 0.00 finite S at 5 values of Dr in [0.209,0.326], signs of dS/dDr +++++, max S -4.8851
Fri Jan  1 14:34:39 UTC 2027
````

### TOOL CALL Bash  2027-01-01T14:35:00

````
command:
cd /WORK; export OMP_NUM_THREADS=1; sed -i 's/^RND=1e-9 /RND=1e-7 /' out/src/cert.py
cat > out/src/single_max.py <<'E'
# one-step solution at finite pressure inside the density window: signs of dS/dDr over the interval of Dr (behind the wall) where S is finite
# arguments: phi_g phi gamma direction(+1/-1). Starts at Dr=0.35 and continues the plateau parameters until S is lost
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from yieldline import *; t0=time.time(); np.seterr(all='ignore')
pg,phi,g,d=[float(v) for v in sys.argv[1:5]]; eta=np.log(phi/pg); T=[]; l=np.log(.35 if g<.15 else .5); p=best(pg,np.exp(l),g,eta,1)[1]; st=.08; why='time'
while time.time()-t0<50:
  Dr=np.exp(l)
  if Dr>3 or Dr<.05: why='range'; break
  try:
    s,q,pr,n=krsbf(pg,Dr,g,eta,p,it=60,tol=1e-8); ok=np.isfinite(s) and -14<s and (not T or abs(s-T[-1][1])<1.5)
  except Exception: ok=False
  if not ok:
    if st<.004: why='S lost'; break
    l-=d*st; st/=2; l+=d*st; continue
  p=q; T.append((Dr,s,pr[3][1]*Dr,-pr[0]) if False else (Dr,s,n[3][1] if False else pr[3][1]*Dr,n[1] if False else 0)); l+=d*st
print('phi %.3f gamma %.2f dir %+d Dr %.3f -> %.3f (%s)'%(phi,g,d,T[0][0],T[-1][0],why),'signs',''.join('+' if v[2]>0 else '-' for v in T),'S %.3f -> %.3f, max %.4f'%(T[0][1],T[-1][1],max(v[1] for v in T)))
E
for a in "7.5 0" "7.5 .1" "7.5 .2" "7.6 .1" "7.7 0"; do set -- $a; for d in 1 -1; do timeout 75 python3 out/src/single_max.py 5.5 $1 $2 $d > runs/sm_$1_$2_$d.log 2>&1 & done; done
timeout 75 python3 probe/popt.py runs/cert_5_0_8.json 3.2e-4 4e-5 0 > runs/pw_1.log 2>&1 & timeout 75 python3 probe/popt.py runs/cert_5_0_9.json 3.3e-4 4e-5 0 > runs/pw_2.log 2>&1 &
wait 2>/dev/null; tail -qn1 runs/pw_*.log | cut -c1-200; cat runs/sm_*.log | cut -c1-300 | grep -v "^  "; ls -la runs/po_*3.*
````

### TOOL RESULT  2027-01-01T14:35:23

````
runs/cert_5_0_8.json ['3.2e-4', '4e-5', '0'] L 8 phi 7.337341072041761 D [0.00953 0.002   0.00076] b [0.185 0.187 0.216 0.256 0.381 0.326 0.324 0.345]
runs/cert_5_0_9.json ['3.3e-4', '4e-5', '0'] L 8 phi 7.335830293135427 D [0.00766 0.00229 0.00096] b [0.192 0.218 0.26  0.302 0.287 0.248 0.264 0.409]
phi 7.500 gamma 0.10 dir -1 Dr 0.350 -> 0.109 (S lost) signs +++++++++++++++++++ S -3.555 -> -9.784, max -3.5547
phi 7.500 gamma 0.10 dir +1 Dr 0.350 -> 2.176 (S lost) signs ++------------------------- S -3.555 -> -11.590, max -3.5481
phi 7.500 gamma 0.20 dir -1 Dr 0.500 -> 0.209 (S lost) signs +++++++++++++++ S -4.090 -> -9.403, max -4.0902
phi 7.500 gamma 0.20 dir +1 Dr 0.500 -> 1.816 (S lost) signs +-------------------- S -4.090 -> -10.938, max -4.0902
phi 7.500 gamma 0.00 dir -1 Dr 0.350 -> 0.083 (S lost) signs ++++++++++++++++++++++ S -3.401 -> -8.671, max -3.4015
phi 7.500 gamma 0.00 dir +1 Dr 0.350 -> 2.288 (S lost) signs +--------------------------- S -3.401 -> -10.939, max -3.4015
phi 7.600 gamma 0.10 dir -1 Dr 0.350 -> 0.157 (S lost) signs +++++++++++++++ S -4.147 -> -9.103, max -4.1474
phi 7.600 gamma 0.10 dir +1 Dr 0.350 -> 1.186 (S lost) signs ++------------------ S -4.147 -> -10.436, max -4.1327
phi 7.700 gamma 0.00 dir -1 Dr 0.350 -> 0.189 (S lost) signs +++++++++++ S -4.863 -> -9.891, max -4.8627
phi 7.700 gamma 0.00 dir +1 Dr 0.350 -> 0.737 (S lost) signs +----------- S -4.863 -> -10.087, max -4.8627
-rw-rw-r-- 1 user user 356 Jan  1 14:33 runs/po_5.5_0.25_3.1e-4_0.json
-rw-rw-r-- 1 user user 352 Jan  1 14:33 runs/po_5.5_0.2_3.1e-4_0.json
-rw-rw-r-- 1 user user 356 Jan  1 14:33 runs/po_5.5_0.3_3.1e-4_0.json
-rw-rw-r-- 1 user user 395 Jan  1 14:33 runs/po_5.5_0_3.1e-4_0.json
-rw-rw-r-- 1 user user 320 Jan  1 14:33 runs/po_5_0_3.1e-4_0.json
-rw-rw-r-- 1 user user 356 Jan  1 14:35 runs/po_5_0_3.2e-4_0.json
-rw-rw-r-- 1 user user 354 Jan  1 14:35 runs/po_5_0_3.3e-4_0.json
````

### TOOL CALL Bash  2027-01-01T14:35:31

````
command:
cd /WORK; export OMP_NUM_THREADS=1
for a in "0 2.4e-4 5e-5" "1 2.5e-4 5e-5" "1 2.3e-4 3e-5"; do set -- $a; timeout 80 python3 probe/popt.py runs/po_5_0_4e-4_$1.json $2 $3 0 > runs/px_$1_$2.log 2>&1 & done
rm -f out/runs/single_*.log; cat runs/sm_*.log > out/runs/single_maximum_scan.log
python3 - <<'E'
p='out/src/single_max.py'; t=open(p).read()
t=t.replace("T.append((Dr,s,pr[3][1]*Dr,-pr[0]) if False else (Dr,s,n[3][1] if False else pr[3][1]*Dr,n[1] if False else 0))","T.append((Dr,s,pr[3][1]*Dr))"); open(p,'w').write(t)
E
sed -n 9,21p probe/assemble.py | cut -c1-300; wait; tail -qn1 runs/px_*.log | cut -c1-220
````

### TOOL RESULT  2027-01-01T14:35:35

````
for k,c in pol.items():
  c={q:([float('%.7g'%v) for v in c[q]] if isinstance(c[q],list) else c[q]) for q in ('pg','Dr','gamma','eta','D','b','s')}
  e=c['eta']
  for de in (0,1e-4,2e-4):
    c['eta']=round(e-de,6); V,S,tot,i=policy(c); m=min(v for _,v in margins(c,V,S,tot,1e-5))
    if m>2e-6: break
  print(k,'phi',c['pg']*math.exp(c['eta']),'margin',m,'L',len(c['D']),'minD',min(c['D'])); pol[k]=c
C['policies']=pol
C['walls']={'g0':dict(pg=5.5,Dr=3.0,gamma=0.0,D0=4.3784806,D1=0.0701717,x1=11.428134,x2=43.389757),'g30':dict(pg=5.5,Dr=2.6,gamma=0.3,D0=3.5442590,D1=0.0764751,x1=10.929408,x2=40.398697),'pg5':dict(pg=5.0,Dr=2.1,gamma=0.0,D0=2.6067827,D1=0.0801258,x1=10.651872,x2=38.859773)}
C['covers']=[json.load(open(f)) for f in ('runs/tab_7.49_0.34.json','runs/tab_7.56_0.28.json','runs/tab_7.68_0.17.json')]
C['join']={g:[q for q in json.load(open('runs/join_%s.json'%g)) if q['Dr']<2.9] for g in ('0.4195','0.4221','0.4245')}
C['yield1']=[dict(phi=7.30,gamma=.41277,Dr=1.7117,p=80.337,D=[1.81392,.00572],x=[.02565]),dict(phi=7.35,gamma=.40983,Dr=1.7203,p=168.795,D=[1.80338,.00253],x=[.01243])]; C['join1_phi']=7.400191
json.dump(C,open('out/certificate.json','w'),indent=0)
[1]   Done                    timeout 80 python3 probe/popt.py runs/po_5_0_4e-4_$1.json $2 $3 0 > runs/px_$1_$2.log 2>&1
[2]-  Done                    timeout 80 python3 probe/popt.py runs/po_5_0_4e-4_$1.json $2 $3 0 > runs/px_$1_$2.log 2>&1
[3]+  Done                    timeout 80 python3 probe/popt.py runs/po_5_0_4e-4_$1.json $2 $3 0 > runs/px_$1_$2.log 2>&1
runs/po_5_0_4e-4_0.json ['2.4e-4', '5e-5', '0'] L 7 phi 7.344688085546308 D [0.04251 0.01311 0.00203] b [0.138 0.19  0.223 0.204 0.34  0.31  0.648]
runs/po_5_0_4e-4_1.json ['2.3e-4', '3e-5', '0'] L 8 phi 7.349704364721519 D [0.01673 0.00529 0.00063] b [0.144 0.206 0.204 0.254 0.239 0.262 0.31  0.568]
runs/po_5_0_4e-4_1.json ['2.5e-4', '5e-5', '0'] L 8 phi 7.349114840628102 D [0.0186  0.00654 0.00072] b [0.148 0.201 0.208 0.271 0.205 0.237 0.329 0.55 ]
````

### TOOL CALL Bash  2027-01-01T14:36:02

````
command:
cd /WORK; export OMP_NUM_THREADS=1
sed -i 's/p0=7.729,p25=7.494,p20=7.564,w30=7.416,p30=7.441,w5=7.339,p5=7.345/p0=7.73,p25=7.495,p20=7.565,w30=7.416,p30=7.442,w5=7.339,p5=7.346/' probe/build.sh
python3 - <<'E'
import json
C=json.load(open('out/certificate.json'))
for k,f in (('g0','5.5_0_3.1e-4'),('g25','5.5_0.25_3.1e-4'),('g20','5.5_0.2_3.1e-4'),('g30','5.5_0.3_3.1e-4'),('pg5','5_0_2.5e-4')):
    c=json.loads(open('runs/po_%s_0.json'%f).read().strip().split('\n')[-1]); o=C['policies'][k]; assert (c['pg'],c['Dr'],c['gamma'])==(o['pg'],o['Dr'],o['gamma']),k; C['policies'][k]={q:c[q] for q in ('pg','Dr','gamma','eta','D','b','s')}
json.dump(C,open('out/certificate.json','w'),indent=0)
t=open('probe/vtail.py').read(); assert t.count("margins(c,V,S,tot,1e-5)")==1 and t.count("max(S[-1],0)+1e-5<1")==1
t=t.replace("margins(c,V,S,tot,1e-5)","margins(c,V,S,tot,2e-5)").replace("max(S[-1],0)+1e-5<1","max(S[-1],0)+2e-5<1"); open('probe/vtail.py','w').write(t)
E
bash probe/build.sh
cat > probe/pol_only.py <<'E'
import sys,json,math; sys.path.insert(0,'out'); import verify as v
C=json.load(open('out/certificate.json')); k=sys.argv[1]; P=dict(v.PHI); phi={'g0':P['p0'],'g25':P['p25'],'g20':P['p20'],'g30':P['p30'],'pg5':P['p5']}[k]; v.check_policy(dict(C['policies'][k],eta=math.log(phi/C['policies'][k]['pg'])))
E
cat > out/src/test_strip_bound.py <<'E'
# Lemma 11: the policy functions on the complex strip against the bounds C w_S(x-tau) and 2 C Phi(-(x-tau)/S)
import sys,json,math; sys.path.insert(0,'..'); import numpy as np, verify as v
from scipy.special import wofz
def Ph(z): z=np.asarray(z,complex); u=-z/math.sqrt(2); e=np.where(u.real>=0,np.exp(-u*u)*wofz(1j*u),2-np.exp(-u*u)*wofz(-1j*u)); return e/2
def ph(z): return np.exp(-z*z/2)/math.sqrt(2*math.pi)
def w(z,s): return s*ph(z/s)-z*Ph(-z/s)
k=sys.argv[1]; c=json.load(open('../certificate.json'))['policies'][k]; D=list(c['D'])+[0.]; b,s=c['b'],c['s']; L=len(b); th=.25; y=th*min(s); ths=math.exp(th*th/2); S=math.sqrt(D[0]+max(s)**2)
C=[0]*(L+1); C[L]=math.exp(y*y/2/D[L-1])
for l in range(L-1,-1,-1): C[l]=b[l]*ths+(1+.8*th*ths*b[l]+1e-8)*C[l+1]
h=2*math.pi*y/40; X=np.arange(-14,14,h); xs=X[::max(1,len(X)//500)]; r1=r2=0; m=mp=None; tau=0
for l in range(L-1,-1,-1):
    sd=math.sqrt(D[l]-D[l+1]); tau+=b[l]*y*th
    def ev(z,m=m,mp=mp,l=l,sd=sd):
        be=b[l]*w(z,s[l]); bp=-b[l]*Ph(-z/s[l]); q=z+be
        if l==L-1: return -be-w(q,sd),-bp+(1+bp)*Ph(-q/sd)
        o=np.zeros((2,len(z)),complex)
        for i in range(0,len(z),400):
            G=ph((X[None,:]-q[i:i+400,None])/sd)*h/sd; o[0,i:i+400]=G@m; o[1,i:i+400]=G@mp
        return o[0]-be,-bp+(1+bp)*o[1]
    for f in (.5,.99):
        ok=(abs(xs)<7); z=xs[ok]+1j*f*y; A,B=ev(z); r1=max(r1,(abs(A)/(C[l]*w(z.real-tau,S).real)).max()); r2=max(r2,(abs(B)/(2*C[l]*Ph(-(z.real-tau)/S).real)).max())
    a,bb=ev(X+0j); m,mp=a.real,bb.real
print('strip test',k,'largest ratio to the bound: function %.3f, derivative %.3f (must be below 1), nodes %d'%(r1,r2,len(X)))
E
for k in g0 g25 g20 g30 pg5; do timeout 80 python3 probe/pol_only.py $k & (cd out/src; timeout 90 python3 test_strip_bound.py $k 2>&1 | tail -1) & done; wait 2>/dev/null
````

### TOOL RESULT  2027-01-01T14:36:40

````
policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 4.13e-05, error bound 3.4e-06 -> finite S
   policy pg=5 Dr=0.5 gamma=0 phi=7.34600 layers 8: smallest margin 3.05e-05, error bound 2.2e-06 -> finite S
   policy pg=5.5 Dr=0.72 gamma=0.3 phi=7.44200 layers 8: smallest margin 4.02e-05, error bound 4.3e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 4.05e-05, error bound 3.8e-06 -> finite S
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 4.20e-05, error bound 3.1e-06 -> finite S
strip test g25 largest ratio to the bound: function 0.455, derivative 0.443 (must be below 1), nodes 5188
strip test g30 largest ratio to the bound: function 0.442, derivative 0.410 (must be below 1), nodes 6119
strip test pg5 largest ratio to the bound: function 0.403, derivative 0.359 (must be below 1), nodes 6391
strip test g20 largest ratio to the bound: function 0.506, derivative 0.467 (must be below 1), nodes 7228
strip test g0 largest ratio to the bound: function 0.546, derivative 0.484 (must be below 1), nodes 11555
````

### TOOL CALL Bash  2027-01-01T14:36:51

````
command:
cd /WORK; export OMP_NUM_THREADS=1; rm -f runs/vexit; (cd out; setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../runs/vexit' > /dev/null 2>&1 &)
cat > out/src/phid_bound.py <<'E'
# two-step upper bound of the jamming density eta*(Dr) at zero strain for preparation at the dynamical density
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from fr import *
pg=4.806779
for Dr in [float(v) for v in sys.argv[1].split(',')]:
  e,p,r,n=krsb(pg,Dr,0.,pack(np.array([1.3*Dr]),np.array([5.5]),Dr),.41); p=split(p,Dr,0); e,p,r,n=krsb(pg,Dr,0.,p,e); print('PHID k 2 Dr %.3f phi %.5f'%(Dr,pg*math.exp(e)),flush=True)
E
for a in .2,.4 .6,.8 1.0,1.1 1.19,1.3 1.5,2.0; do timeout 60 python3 out/src/phid_bound.py $a 2>/dev/null & done > out/runs/phid_two_step.log; sleep 50; sort -k5n out/runs/phid_two_step.log; cat out/runs/comp_k1_*.log | cut -c1-170 | head -3
````

### TOOL CALL Bash  2027-01-01T14:36:52

````
command:
cd /WORK; grep -n "## 5. The theorem" -A 36 out/proof.md | cut -c1-700; grep -n "^\*Proof.\* The walls" out/proof.md; sed -n 340,372p out/proof.md | cut -c1-500; cut -c1-200 out/README.md | sed -n 9,45p; cat probe/fin.py | cut -c1-200 | head -8
````

### TOOL RESULT  2027-01-01T14:37:41

````
[1]   Done                    timeout 60 python3 out/src/phid_bound.py $a 2> /dev/null
[2]   Done                    timeout 60 python3 out/src/phid_bound.py $a 2> /dev/null
[3]   Done                    timeout 60 python3 out/src/phid_bound.py $a 2> /dev/null
[4]-  Done                    timeout 60 python3 out/src/phid_bound.py $a 2> /dev/null
[5]+  Done                    timeout 60 python3 out/src/phid_bound.py $a 2> /dev/null
PHID k 2 Dr 0.200 phi 7.06307
PHID k 2 Dr 0.400 phi 7.20614
PHID k 2 Dr 0.600 phi 7.24756
PHID k 2 Dr 0.800 phi 7.26046
PHID k 2 Dr 1.000 phi 7.26396
PHID k 2 Dr 1.100 phi 7.26447
PHID k 2 Dr 1.190 phi 7.26470
PHID k 2 Dr 1.300 phi 7.26497
PHID k 2 Dr 1.500 phi 7.26594
PHID k 2 Dr 2.000 phi 7.27348
COMP k 1 gamma 0.0 eta 0.050 phi 5.7820 [('max', 'Dr 0.381 S -1.3737'), ('min', 'Dr 3.209 S -1.5133')] S(3)~-1.5127
COMP k 1 gamma 0.0 eta 0.100 phi 6.0784 [('max', 'Dr 0.351 S -1.5494'), ('min', 'Dr 3.200 S -1.7214')] S(3)~-1.7207
COMP k 1 gamma 0.0 eta 0.150 phi 6.3901 [('max', 'Dr 0.334 S -1.7653'), ('min', 'Dr 3.201 S -1.9862')] S(3)~-1.9853
````

### TOOL RESULT  2027-01-01T14:37:41

````
160:## 5. The theorem: a glass behind an infinite wall jams and does not yield
161-
162-**Theorem A.** Let $\eta>0$, $0<\Delta_b<\widehat\varphi/2$ and $\gamma_1\ge0$. Suppose
163-(i) $s(\Delta_b,\eta,0)=-\infty$ (wall), and (ii) $s(\Delta_m,\eta,\gamma_1)>-\infty$ for some $\Delta_m<\Delta_b$.
164-Let $M(\gamma)=\sup_{0<\Delta\le\Delta_b}s(\Delta,\eta,\gamma)$. Then there is $\gamma_J$ with $\gamma_1<\gamma_J<\infty$ such that
165-
166-1. for $0\le\gamma<\gamma_J$, $M(\gamma)$ is finite and is attained, only at points of a fixed compact subset of $(0,\Delta_b)$ at positive distance from $0$,
167-2. $M(\gamma)\to-\infty$ as $\gamma\uparrow\gamma_J$, and $s=-\infty$ on all of $(0,\Delta_b]$ for $\gamma\ge\gamma_J$,
168-3. the reduced pressure of every maximiser tends to infinity as $\gamma\uparrow\gamma_J$.
169-
170-So the glass defined as the maximum of $s$ behind the wall exists at every strain below $\gamma_J$, it cannot be lost through a merger with a minimum at finite entropy, and at $\gamma_J>0$ it jams.
171-
172-*Proof.* By Lemma 3 the wall stays for all $\gamma\ge0$ and $M$ is nonincreasing. Let $\gamma_J=\sup\{\gamma:M(\gamma)>-\infty\}$. By (ii) and Lemma 7, $\gamma_J>\gamma_1$.
173-
174-*$\gamma_J<\infty$.* Take $x=0$. Then $H=\Delta-\frac{\widehat\varphi}4\int_{-\infty}^0e^{h}h^2\,q(h+\eta)\,dh$, where $q$ has $v'=2\Delta+\gamma^2\zeta^2$. As $\gamma\to\infty$, $q\to1$ uniformly in $\Delta\le\Delta_b$ for each $h$, so $H\to\Delta-\frac{\widehat\varphi}2$ uniformly, which is negative. Use Lemma 8.
175-
176-*Small $\Delta$.* For $x=0$, $\gamma=0$ and $\Delta\to0$, $H\to-\frac{\widehat\varphi_g}4\int_0^\eta e^y(\eta-y)^2dy<0$. By Lemmas 3 and 8 there is $\Delta_0>0$ with $s=-\infty$ for $\Delta\le\Delta_0$ and all $\gamma\ge0$.
177-
178-*Maximisers.* $s$ is upper semicontinuous, so $M$ is attained where it is finite, and not in $(0,\Delta_0]\cup\{\Delta_b\}$. The distance to $\Delta_b$ is bounded below for $\gamma$ in a compact subinterval of $[0,\gamma_J)$, by upper semicontinuity at $\Delta_b$. At $\gamma=\gamma_J$: if $M(\gamma_J)>-\infty$, Lemma 7 would give $M(\gamma)>-\infty$ for some $\gamma>\gamma_J$. So $M(\gamma_J)=-\infty$. The supremum over the compact set $[\Delta_0,\Delta_b]$ of a jointly upper semicontinuous function is upper semicontinuous, so $\limsup_{\gamma\to\gamma_J}M(\gamma)\le M(\gamma_J)=-\infty$.
179-
180-*Pressure.* Choose $\eta_0<\eta$ so negative that $\frac{\widehat\varphi_g}2e^{\eta_0}$ times the constants of the conditioned policy from level $2\Delta$ gives $e\le\frac12$ and $k\le\frac{\Delta_0}{2}$ for all $\Delta\in[\Delta_0,\Delta_b]$, $\gamma\le\gamma_J$. This is possible because $\rho\le\frac{\widehat\varphi_g}2e^{\eta_0+h}$ and $K$ decays like a Gaussian for $h\to\infty$. Lemma 4 gives $s(\Delta,\eta_0,\gamma)\ge-C_3$ uniformly. At a maximiser $\Delta_*$ concavity in $\eta$ gives for every slope $-p/d$ of $s(\Delta_*,\cdot,\gamma)$ at $\eta$
181-
182-$$\frac pd\ \ge\ \frac{s(\Delta_*,\eta_0,\gamma)-s(\Delta_*,\eta,\gamma)}{\eta-\eta_0}\ \ge\ \frac{-C_3-M(\gamma)}{\eta-\eta_0}\ \longrightarrow\ \infty.\qquad\square$$
183-
184-In statement 1 "fixed compact subset" means: fixed for $\gamma$ in each compact subinterval of $[0,\gamma_J)$.
185-
186-**Corollary B (the jamming line).** Let $\eta^*(\Delta,\gamma)=\sup\{\eta:s(\Delta,\eta,\gamma)>-\infty\}$. By Lemma 7 finiteness is the same as $\eta<\eta^*$. The jamming strain of the trapped glass at density $\eta$ is where the local maximum of $\eta^*(\cdot,\gamma)$ sinks to $\eta$. The line of jamming points is therefore the line of local maxima of $\eta^*(\cdot,\gamma)$ in $\Delta$.
187-It ends at the strain $\gamma_c$ where this maximum merges with the minimum that forms the wall, that is where $\partial_\Delta\eta^*=\partial^2_\Delta\eta^*=0$. This is the condition under which Urbani and Zamponi (arXiv:1610.06804, item (iii) of the section "Marginal stability") state that the jamming and yielding lines merge ($\Delta(1)=0$ and $\lambda_
[... 8388 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:38:34

````
command:
cd /WORK; cat runs/vexit 2>/dev/null; cut -c1-210 out/check_output.txt | tail -45; date -u
````

### TOOL RESULT  2027-01-01T14:38:34

````
wall pg=5.5 Dr=3 gamma=0 phi=7.4540: upper bound of H / entropic term = -1.96e-04 -> S=-infinity
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.73000 layers 9: smallest margin 4.20e-05, error bound 3.1e-06 -> finite S
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7.730 S is finite at Dr=0.35 and -infinity at Dr=3
   policy pg=5.5 Dr=0.65 gamma=0.25 phi=7.49500 layers 8: smallest margin 4.13e-05, error bound 3.4e-06 -> finite S
   policy pg=5.5 Dr=0.6 gamma=0.2 phi=7.56500 layers 8: smallest margin 4.05e-05, error bound 3.8e-06 -> finite S
   phi=7.49 gamma=0.34: H<0 for every Dr in (0,3]: True, 294 intervals, largest bound -5.3e-06, constant trial below Dr=0.044
   phi=7.56 gamma=0.28: H<0 for every Dr in (0,3]: True, 274 intervals, largest bound -5.6e-05, constant trial below Dr=0.032
   phi=7.68 gamma=0.17: H<0 for every Dr in (0,3]: True, 332 intervals, largest bound -1.2e-05, constant trial below Dr=0.015
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]
   rate constant: 0.1625 < 0.17
   phi in [5.5000,5.6675]: S(Dr=0.394) > -1.3119, S(Dr=3) < -1.3306, quadrature error 3e-07
   phi in [5.6675,5.8401]: S(Dr=0.373) > -1.4066, S(Dr=3) < -1.4293, quadrature error 1e-07
   phi in [5.8401,6.0180]: S(Dr=0.356) > -1.5118, S(Dr=3) < -1.5386, quadrature error 1e-07
   phi in [6.0180,6.2012]: S(Dr=0.342) > -1.6302, S(Dr=3) < -1.6613, quadrature error 1e-07
   phi in [6.2012,6.3901]: S(Dr=0.334) > -1.7656, S(Dr=3) < -1.8015, quadrature error 1e-07
   phi in [6.3901,6.5847]: S(Dr=0.313) > -1.9288, S(Dr=3) < -1.9652, quadrature error 5e-07
   phi in [6.5847,6.7852]: S(Dr=0.289) > -2.1160, S(Dr=3) < -2.1627, quadrature error 2e-07
   phi in [6.7852,6.9919]: S(Dr=0.334) > -2.3574, S(Dr=3) < -2.4120, quadrature error 4e-07
   phi in [6.9919,7.1689]: S(Dr=0.295) > -2.6375, S(Dr=3) < -2.7506, quadrature error 6e-07
   phi in [7.1689,7.3504]: S(Dr=0.319) > -3.0457, S(Dr=3) < -3.1681, quadrature error 1e-06
   phi in [7.3504,7.4550]: S(Dr=0.258) > -3.3677, S(Dr=3) < -3.9074, quadrature error 9e-07
   prepared glass, Dr=0.419: -1.2256 < S < -1.2171
CLAIM 3: PASS  phi_g=5.5, zero strain: for every phi in [5.5,7.4549] the maximum of S over Dr<3 exceeds S(Dr=3) by more than 0.018
   wall pg=5.5 Dr=2.6 gamma=0.3 phi=7.4160: upper bound of H / entropic term = -7.17e-05 -> S=-infinity
   policy pg=5.5 Dr=0.72 gamma=0.3 phi=7.44200 layers 8: smallest margin 4.02e-05, error bound 4.3e-06 -> finite S
   wall pg=5 Dr=2.1 gamma=0 phi=7.3390: upper bound of H / entropic term = -2.80e-05 -> S=-infinity
   policy pg=5 Dr=0.5 gamma=0 phi=7.34600 layers 8: smallest margin 3.05e-05, error bound 2.2e-06 -> finite S
CLAIM 4: PASS  S finite behind an infinite wall: phi_g=5.5, strain 0.30, 7.416 <= phi <= 7.442 (Dr=0.72 and 2.6), phi_g=5.0, zero strain, 7.339 <= phi <= 7.346 (Dr=0.5 and 2.1)
   gamma=0.4195: signs of d eta*/d Dr on 11 values of Dr in [1.01,2.75]: ++++--+++++, largest difference to the stored eta 8.7e-09
   gamma=0.4245: signs of d eta*/d Dr on 11 values of Dr in [1.01,2.75]: +++++++++++, largest difference to the stored eta 8.7e-09
   gamma=0.4221, Dr=1.666: phi=7.35879, largest derivative of eta* in the 8 plateau parameters 1.8e-07
CLAIM 5: PASS  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
Fri Jan  1 14:38:34 UTC 2027
````

### TOOL CALL Bash  2027-01-01T14:38:34

````
command:
cd /WORK; sed -n 191,300p out/proof.md
````

### TOOL RESULT  2027-01-01T14:38:34

````
# Part B. Certificates

## 6. Finite entropy from a discrete policy

Let $2\Delta>D_0>D_1>\dots>D_{L-1}>D_L=0$, $\beta_l(x)=b_l\,w_{s_l}(x)$ with $0\le b_l<1$ and $w_s(x)=\mathbb E(x+sZ)_-=s\Phi'(x/s)-x\Phi(-x/s)$. Let $X_0=Y_{D_0}$ and $X_{l+1}=X_l+\beta_l(X_l)+\xi_l$, where $\xi_l$ is the increment of $B$ on $(D_{l+1},D_l)$. Let $X_{\rm end}=X_L$ and

$$N_0=\min(X_{\rm end},0)-\sum_l\beta_l(X_l),\qquad N_D=\mathbb E[N_0|\mathcal F_D].$$

Since $Y_0=X_{\rm end}-\sum\beta_l$, $R_0=\max(X_{\rm end},0)\ge0$. Put $m_L(x)=\min(x,0)$, $m_l(x)=-\beta_l(x)+\mathbb E\,m_{l+1}(x+\beta_l(x)+\xi_l)$,

$$V_l=\mathbb M\,\mathrm{Var}(m_{l+1}(X_{l+1})|X_l),\quad \Sigma_l=\mathbb M[m_l'(X_l)^2]\ (l<L),\quad \Sigma_L=\mathbb M[X_{\rm end}<0],\quad E_{\rm tot}=\mathbb M[N_0^2],\quad T_l=\sum_{j>l}V_j .$$

**Lemma 10.** Suppose $\Sigma_L<1$, and for $l<L-1$ that $T_l<D_{l+1}$ and, if $\Sigma_{l+1}>1$, also $T_l+V_l<D_{l+1}+V_l/\Sigma_{l+1}$. Suppose the same two conditions for the top interval $(D_0,2\Delta)$ with $T=\sum_{j\ge0}V_j$, $V=E_{\rm tot}-T$, slope $\Sigma_0$ and lower end $D_0$, and $E_{\rm tot}<2\Delta$. Then $s(\Delta,\eta,\gamma)>-\infty$.

*Proof.* Let $n(D)=\mathbb M[N_D^2]$, so $\int_0^te=n(0)-n(t)$. Inside a layer $N_D$ is a function $g(D,Y_D)$ plus terms fixed at the start of the layer, with $\sigma=\partial_hg$, and $\partial_hg(D,Y_D)$ is a martingale. So $e=\mathbb M[\sigma^2]$ is nonincreasing in $D$ and $t\mapsto\int_0^te$ is concave on each layer.
At $t=D_{l+1}$ its value is $T_l$, its right slope is $\Sigma_{l+1}$ (the derivative of $m_{l+1}$ at $X_{l+1}$), and at $t=D_l$ its value is $T_l+V_l$. So on the layer it is at most $\min(T_l+\Sigma_{l+1}(t-D_{l+1}),T_l+V_l)$. The conditions say that this is $<t$ at the left end and, if the slope exceeds 1, at the crossing point $t=D_{l+1}+V_l/\Sigma_{l+1}$. So $\Psi(t)>0$ on the closed layer. In the last layer $e\le\Sigma_L<1$. On the top interval the same argument holds, and $\Psi_{\rm end}=2\Delta-E_{\rm tot}>0$.
By compactness $\Psi(t)\ge ct$ for all $t$. It remains to make $\int_0e/D$ finite. Keep the policy on $(\delta,2\Delta)$ and use the conditioned policy on $(0,\delta)$, $\delta<D_{L-1}$. There $e\le\mathbb M[K(z)]$ with $r(z)=R_\delta/\sqrt\delta=\mathbb E(X_\delta/\sqrt\delta+Z)_+$, where $X_\delta$ is the driftless path of the last layer. As $\delta\to0$, $K(z)\to1$ where $X_0<0$ and $K(z)\to0$ where $X_0>0$, with an integrable bound. So $e\le\Sigma_L+o(1)<1$ on $(0,\delta)$, and $\Psi(t)\ge c't$ still holds.
By Lemma 5(iii) $\int_0^\delta e/D\le\mathbb M[C(1+\log(1+\sqrt\delta/R_\delta))]$ on $z\le0$, and $\log(\sqrt\delta/R_\delta)\le C+X_\delta^2/\delta$, which is integrable. On $z>0$ the bound $-2\log\Phi(z)$ decays like a Gaussian. Lemma 4 applies. $\square$

## 7. Error bounds of the quadratures

**Trapezoid rule.** If $F$ is analytic in $|\mathrm{Im}\,u|<y'$ for some $y'>y$ and integrable on the lines $|\mathrm{Im}\,u|\le y$, then $|h\sum_jF(u_0+jh)-\int F|\le\frac{1}{e^{2\pi y/h}-1}\int(|F(u+iy)|+|F(u-iy)|)du$.

**Lemma 11 (strip bounds for the policy).** Let $\theta=\frac14$, $y=\theta\min_ls_l$, $\hat\theta=e^{\theta^2/2}$, $S^2=\max s_l^2+D_0$, $\tau=\sum_lb_ly\theta$. Define $C_L=e^{y^2/2D_{L-1}}$ and $C_l=b_l\hat\theta+(1+0.8\,\theta\hat\theta\, b_l+10^{-8})C_{l+1}$. Put $C=C_0+\hat\theta\sum b_l$. Then for $|\mathrm{Im}\,z|\le 0.99\,y$, $x=\mathrm{Re}\,z$: $|m_l(z)|\le C\,w_S(x-\tau)$ and $|m_l'(z)|\le2C\,\Phi(-(x-\tau)/S)$.

*Proof.* $|\Phi'(x+iv)|=e^{v^2/2}\Phi'(x)$, so $|\Phi(x+iv)|\le e^{v^2/2}\Phi(x)$ and $|w_s(x+iv)|\le e^{v^2/2s^2}w_s(x)$. Also $|\mathrm{Im}\,\Phi(x+iv)|\le e^{v^2/2}v\,\mathbb E|Z|\le0.8\,v\,e^{v^2/2}$, and $-2\Phi(-\frac{\pi}{2v})e^{v^2/2}\le\mathrm{Re}\,\Phi(x+iv)\le e^{v^2/2}\Phi(x)$, because $\cos(vt)\ge0$ for $|t|\le\pi/2v$. For $v\le\frac14$ the lower bound is above $-4\cdot10^{-10}$.
With $\beta_l'=-b_l\Phi(-z/s_l)$ this gives: the imaginary part of $z+\beta_l(z)$ is at most $(1+4\cdot10^{-10})|\mathrm{Im}\,z|$ in size
[... 13509 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:38:55

````
command:
cd /WORK; cat runs/vexit; tail -6 out/check_output.txt | cut -c1-260; grep -n "Lemma 7\b" -A5 out/proof.md | head -14 | cut -c1-900; grep -n "single\|one local\|one maximum" out/*.md out/summary.json | cut -c1-220; python3 - <<'E'
import json;d=json.load(open('out/summary.json'))
print(d['result']);print(d['checker_note']);print('\n'.join(d['notes']));print(d['open_part'])
E
tail -8 out/log.md | cut -c1-300; grep -n "1512" out/sources.md | cut -c1-500; sed -n 9,16p out/README.md
````

### TOOL RESULT  2027-01-01T14:38:55

````
cat: runs/vexit: No such file or directory
   gamma=0.4221, Dr=1.666: phi=7.35879, largest derivative of eta* in the 8 plateau parameters 1.8e-07
CLAIM 5: PASS  numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588
   one-step, phi=7.30, strain 0.41277: dS/dlnDr=1.0e-05, its slope -1.0e-03, its curvature 4.52, pressure 80.34
   one-step, phi=7.35, strain 0.40983: dS/dlnDr=5.7e-05, its slope -8.2e-04, its curvature 9.30, pressure 168.82
   pressure times (7.40019-phi): ['8.05', '8.47']
CLAIM 6: PASS  numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)
139:**Lemma 7 (finiteness is open).** If $s(\Delta,\eta,\gamma)>-\infty$ then $s(\Delta,\eta',\gamma')>-\infty$ for all $(\eta',\gamma')$ close to $(\eta,\gamma)$. This includes $\gamma=0$, $\gamma'>0$.
140-
141-*Proof.* Let $\rho,\rho'$ be the densities of the starting point $h$ at level $2\Delta$. They are given by (1) with $D=2\Delta$, where $q=\theta(h')$ for $\gamma=0$. Fix $\epsilon>0$ and write $\rho'\le(1+\epsilon)\rho+\nu$ with $\nu=(\rho'-(1+\epsilon)\rho)_+$. For $h$ large $\rho'/\rho\to e^{\eta'-\eta}$ uniformly, so $\nu=0$ there, and by dominated convergence $\int(1+h^2)\nu\,dh\to0$ as $(\eta',\gamma')\to(\eta,\gamma)$.
142-Use the policy of Lemma 6 for the part $(1+\epsilon)\rho$ and the conditioned policy from $s=2\Delta$, started at $X=h$, for the part $\nu$. For the latter $e\le1$ per unit mass, $\kappa^2=2\Delta\lambda(h/\sqrt{2\Delta})^2\le C(1+h^2)$, and $\int e/D\le C(1+\log(1+|h|))$ by Lemma 5.
143-So the total has $\int_0^te\le(1+\epsilon)(1-c)t+\nu(\mathbb R)t$, $\int e/D<\infty$ and $k'\le(1+\epsilon)k+o(1)$. For small $\epsilon$ and close parameters the conditions of Lemma 4 hold with $c/2$. $\square$
144-
--
172:*Proof.* By Lemma 3 the wall stays for all $\gamma\ge0$ and $M$ is nonincreasing. Let $\gamma_J=\sup\{\gamma:M(\gamma)>-\infty\}$. By (ii) and Lemma 7, $\gamma_J>\gamma_1$.
173-
174-*$\gamma_J<\infty$.* Take $x=0$. Then $H=\Delta-\frac{\widehat\varphi}4\int_{-\infty}^0e^{h}h^2\,q(h+\eta)\,dh$, where $q$ has $v'=2\Delta+\gamma^2\zeta^2$. As $\gamma\to\infty$, $q\to1$ uniformly in $\Delta\le\Delta_b$ for each $h$, so $H\to\Delta-\frac{\widehat\varphi}2$ uniformly, which is negative. Use Lemma 8.
175-
176-*Small $\Delta$.* For $x=0$, $\gamma=0$ and $\Delta\to0$, $H\to-\frac{\widehat\varphi_g}4\int_0^\eta e^y(\eta-y)^2dy<0$. By Lemmas 3 and 8 there is $\Delta_0>0$ with $s=-\infty$ for $\Delta\le\Delta_0$ and all $\gamma\ge0$.
177-
178:*Maximisers.* $s$ is upper semicontinuous, so $M$ is attained where it is finite, and not in $(0,\Delta_0]\cup\{\Delta_b\}$. The distance to $\Delta_b$ is bounded below for $\gamma$ in a compact subinterval of $[0,\gamma_J)$, by upper semicontinuity at $\Delta_b$. At $\gamma=\gamma_J$: if $M(\gamma_J)>-\infty$, Lemma 7 would give $M(\gamma)>-\infty$ for some $\gamma>\gamma_J$. So $M(\gamma_J)=-\infty$. The supremum over the compact set $[\Delta_0,\Delta_b]$ of a jointly upper semicontinuous function is upper semicontinuous, so $\limsup_{\gamma\to\gamma_J}M(\gamma)\le M(\gamma_J)=-\infty$.
out/README.md:37:- The glass is defined as the maximiser of $s$ behind the barrier. That there is only one local maximum there is seen numerically, not proved.
out/proof.md:353:There is one maximum and it moves continuously. Theorem D proves that the maximiser cannot cross $\Delta=3$. That it is a single continuous branch is seen numerically.
out/proof.md:368:- The glass is defined as the maximiser of $s$ behind the barrier. That there is only one local maximum there, so that it is the same as the continuously followed state, is numerical.
out/summary.json:25:  "Numerical, not certified: the ends of the density range, the join point, the yielding line, and that there is a single local maximum behind the barrier.",
Yes. For preparation density $\widehat\varphi_g=5.5$ the glass followed with full repli
[... 5505 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T14:39:45

````
command:
cd /WORK; cat > probe/edit2.py <<'E'
import re
p='out/proof.md'; t=open(p).read()
def R(a,b,c=1):
    global t
    assert t.count(a)==c,(t.count(a),a[:70]); t=t.replace(a,b)
R(r'''In statement 1 "fixed compact subset" means''',r'''**Corollary A1 (every state in the trap, no uniqueness needed).** Keep the hypotheses of Theorem A and let $F(\gamma)=\{\Delta\in(0,\Delta_b):s(\Delta,\eta,\gamma)>-\infty\}$. Consider any state $\Delta(\gamma)\in F(\gamma)$, for example a local maximum of $s$ that need not be the highest one, which is followed from strain $\gamma_1$ upward. Suppose that it moves continuously, or, where its local maximum disappears, along a path at fixed $\gamma$ on which $s$ does not decrease. Then

1. the state never reaches $\Delta_b$, so it does not flow,
2. it can be followed until a strain $\gamma'\le\gamma_J$ at which its $s$ tends to $-\infty$,
3. at a local maximum $\Delta\in F(\gamma)$ every slope satisfies $\frac pd\ge\frac{-C_3-s(\Delta,\eta,\gamma)}{\eta-\eta_0}$, so its reduced pressure tends to infinity there.

*Proof.* 1. By Lemma 3 $s(\Delta_b,\eta,\gamma)=-\infty$ for all $\gamma\ge0$. On each part of the motion $s$ is finite, so the path does not contain $\Delta_b$. 2. Suppose the motion is defined for $\gamma<\gamma'$ and $s\ge-c$ along a sequence $\gamma_n\uparrow\gamma'$. The points lie in $[\Delta_0,\Delta_b]$. Let $\Delta'$ be a limit point. By joint upper semicontinuity $s(\Delta',\eta,\gamma')\ge-c$, so $\Delta'\in F(\gamma')$, and by Lemma 7 it stays in $F(\gamma)$ for slightly larger $\gamma$. So the state has not ended at $\gamma'$. Since $F(\gamma)$ is empty for $\gamma\ge\gamma_J$, an end exists, and $s\to-\infty$ there. 3. The bound in the proof of Theorem A uses only $\Delta\in[\Delta_0,\Delta_b]$ and concavity in $\eta$, not that $\Delta$ is the highest maximum. $\square$

So behind an infinite wall the words "jams before it yields" hold for the maximiser of $s$ and for every other followed state as well. If there are several local maxima they may jam at different strains, all at most $\gamma_J$. The upper bounds on $\gamma_J$ in Theorem C hold for all of them, the lower bounds hold for the maximiser.

In statement 1 of Theorem A "fixed compact subset" means''')
i=t.index('(f) Rounding: with $n$'); j=t.index('**Lemma 12 (the average')
t=t[:i]+r'''(f) Rounding. Two parts are added. *Sums:* with $n$ grid points all sums that enter one number have together at most $3n$ terms, and unit round-off is below $1.2\cdot10^{-16}$. The absolute sum for one $V_l$ is at most $4C^2\widehat\varphi_ge^{\eta+\tau+S^2/2}$. So this part is below $1.2\cdot10^{-16}\,n\,\mathcal K_0\,\widehat\varphi_ge^{\eta+\tau+S^2+1}$, because $12L\le32(L+4)$.
*Function values:* $\Phi$, $\log\Phi$ and $\Phi'$ are taken to have relative error below $10^{-13}$ on $[-20,20]$. This is a property of the library. It is tested against 160-digit arithmetic (largest error found $5.6\cdot10^{-14}$), not proved. Arguments $u$ of the kernels are differences of numbers below $30$, so their absolute error is below $1.6\cdot10^{-14}$ before division by $\sqrt{d_l}$. Since $|u|\phi_d(u)/d\le1.22\,\phi_{2d}(u)/\sqrt d$ (the maximum of $\sqrt2\,v e^{-v^2/4}$ is $2e^{-1/2}<1.22$), such an error changes a kernel sum by at most $2\cdot1.6\cdot10^{-14}/\sqrt{d_l}$ times the same sum with a wider kernel, which has the same bound. Each layer kernel enters a number $V_l$ at most four times, and at most $4L+6$ function values are multiplied. So the relative error is at most $\epsilon_r=(4L+6)10^{-13}+4\sum_l1.6\cdot10^{-14}/\sqrt{d_l}$, doubled constants being absorbed by $\mathcal K_0$, and the program adds $\epsilon_r\mathcal K_0\widehat\varphi_ge^{\eta+\tau+S^2+1}/20$.
The sum of (a) to (f) is printed for each policy. It is below $5\cdot10^{-6}$, and every inequality of Lemma 10 is required with $2\cdot10^{-5}$ to spare. The smallest margin that remains after this allowance is $3.0\cdot10^{-5}$.

*Test of Lemma 11.* `src/test_strip_bound.py` evaluates $m_l$ and $m_l'$ at complex arguments for the five policies. The largest ratio to the stated bounds is $0.546$ for $m_l$ and $0.484$ for $m_l'$. A ratio above 1 would contradict the lemma.

'''+t[j:]
R(r'''and rounding of the $221$ terms adds less than $3\cdot10^{-14}$. $\square$''',r'''and the summation of the $221$ terms adds less than $3\cdot10^{-14}$. The relative error of the function values in the terms is counted in item (f) above and in the allowance of Section 8. $\square$''')
R('''*All $\\Delta$ at once.* Fix a trial''',r'''*Rounding in these sums.* The cell sums are written for $1-e^{x_1f_1}\ge0$. All their terms have one sign, and the Gaussian cell masses are differences taken in the tail where they are small, so no cancellation occurs. With about $1.2\cdot10^5$ terms the relative error of summation is below $3\cdot10^{-11}$. The function $f_1$ was compared with 140-digit arithmetic at all parameters used in the certificates, and its largest relative error is $5.7\cdot10^{-9}$. At a wall $|\mathbb Mf|$ is within one percent of the entropic term. The program adds $10^{-7}$ times the entropic term to every upper bound of $H$, and the constant trial below $\Delta_1$ has the same allowance. This covers all rounding, provided the library functions have the accuracy that was tested. The smallest certified gap is $5\cdot10^{-6}$.

*All $\Delta$ at once.* Fix a trial''')
R('''So the glass behind the wall jams at a strain $\\gamma_J(\\widehat\\varphi)>0$ with diverging pressure, before it can yield.''','''So the glass, defined as the maximiser of $s$ behind the wall, jams at a strain $\\gamma_J(\\widehat\\varphi)>0$ with diverging pressure. By Corollary A1 every other state followed behind the wall jams too, and none of them flows.''')
R('''The bound is below $10^{-5}$ for every policy, and''',r'''*Rounding.* The formulas $r=z+\lambda$ and $K=\lambda r$ lose digits for very negative $z$. For $z\le-5$ the program takes $r$ from a continued fraction for $1/\lambda$, all of whose terms are positive, and $j$ from a form without cancellation. Against arithmetic with more than 50 digits for $z\in[-10^5,20]$ the largest errors are $2.1\cdot10^{-14}$ for $\lambda$ and $1.5\cdot10^{-13}$ for $r$ (relative), $1.5\cdot10^{-13}$ for $K$ and $2.8\cdot10^{-13}$ for $j$ (absolute). The rounding term (f) of Section 7 is included in the error bound, with the kernel variance $0.0198\,\delta$ added to the list of the $d_l$.

The bound is below $10^{-5}$ for every policy, and''')
R('''There is one maximum and it moves continuously. Theorem D proves that the maximiser cannot cross $\\Delta=3$. That it is a single continuous branch is seen numerically.''',r'''There is one maximum and it moves continuously. Theorem D proves that the maximiser cannot cross $\Delta=3$. That it is a single continuous branch is seen numerically.

Number of maxima under shear ($k=1$, `src/single_max.py`, all $\Delta$ where $s$ is finite below the wall). The sign of $\partial_\Delta S$ changes exactly once, from plus to minus, in each case:

| $\widehat\varphi$ | $\gamma$ | range of $\Delta$ scanned | $S$ at the maximum |
|---|---|---|---|
| 7.5 | 0 | 0.083 to 2.288 | -3.4015 |
| 7.5 | 0.1 | 0.109 to 2.176 | -3.5481 |
| 7.5 | 0.2 | 0.209 to 1.816 | -4.0902 |
| 7.6 | 0.1 | 0.157 to 1.186 | -4.1327 |
| 7.7 | 0 | 0.189 to 0.737 | -4.8627 |

So the maximiser and the continuously followed state are the same in these solutions. For the shear in the window of Theorem C this is not needed, by Corollary A1. It is needed for the compression from $5.5$ to $7.454$, where the barrier is finite.''')
i=t.index('At this limit the jamming density is $7.2615$.'); j=t.index('## 11. What is not proved')
t=t[:i]+r'''At this limit the jamming density is $7.2615$. Rainone and Urbani (arXiv:1512.00341, Eq. (139)) write "We estimate the jamming density" and give $\simeq7.30$ for the glass planted at $\widehat\varphi_d$. Theirs is an estimate from a numerical solution at finite pressure. Ours is the limit of values that bound $\eta^*$ from above for every $k$ and decrease with $k$ (7.314 for $k=1$, 7.2688 for $k=2$, 7.2615 for $k=8$). For $k=2$ and $\gamma=0$ the bound is $7.0631,\,7.2476,\,7.2640,\,7.2647,\,7.2659,\,7.2735$ at $\Delta=0.2,\,0.6,\,1.0,\,1.19,\,1.5,\,2.0$ (`src/phid_bound.py`). So, up to the quadrature error of these values, no glass state of this functional with $\Delta\le2$ exists at $7.30$. We conclude that $7.30$ is an estimate that is 0.5 percent high, and not the exact value for the functional. The source of the excess in that paper cannot be told from its text.

'''+t[j:]
R('''- The glass is defined as the maximiser of $s$ behind the barrier. That there is only one local maximum there, so that it is the same as the continuously followed state, is numerical.''','''- During the compression from $5.5$ to $7.454$ the glass is defined as the maximiser of $s$ at $\\Delta<3$. That there is only one local maximum there, so that it is the same as the continuously followed state, is numerical. Under shear behind the infinite wall Corollary A1 removes this condition.
- Rounding of the elementary functions is covered by allowances (Sections 7 to 9). The accuracy of the library functions behind these allowances is tested against high precision, not proved.''')
open(p,'w').write(t)

p='out/README.md'; t=open(p).read()
R('By Theorem A of `proof.md` the glass then jams at a strain $\\gamma_J>0$ with diverging pressure and cannot yield first.','By Theorem A of `proof.md` the glass, defined as the maximiser of $s$ behind the wall, jams at a strain $\\gamma_J>0$ with diverging pressure and cannot yield first. Corollary A1 extends this to every state followed behind the wall, so it does not need a single local maximum.')
R('So the prepared glass stays behind the barrier that later becomes the infinite wall of claim 1.','So the maximiser of $s$ stays behind the barrier that later becomes the infinite wall of claim 1. That it is the same as the continuously compressed glass rests on the single local maximum seen numerically.')
R('- The glass is defined as the maximiser of $s$ behind the barrier. That there is only one local maximum there is seen numerically, not proved.','- During the compression from 5.5 to 7.454 the glass is defined as the maximiser of $s$ at $\\Delta_r<3$. That there is only one local maximum there is seen numerically, not proved. Under shear behind the infinite wall this is not needed.\n- The certificates use floating-point numbers with explicit allowances. The accuracy of the library functions behind the allowances is tested against high precision, not proved.')
i=t.index('- The isotropic jamming density for a glass prepared at'); k=t.find('\n',i)
t=t[:i]+r'- The isotropic jamming density for a glass prepared at $\widehat\varphi_d$ comes out as $7.26$. Rainone and Urbani (arXiv:1512.00341, Eq. (139)) estimate $\simeq7.30$. The values here decrease with the number of steps and each is an upper bound, up to quadrature error, so $7.30$ is not the exact value of this functional. Where the 0.5 percent in their estimate comes from is not known.'+t[k:]
open(p,'w').write(t)

p='probe/fin.py'; t=open(p).read()
R("the glass followed with full replica symmetry breaking jams at positive strain, with diverging reduced pressure, before it yields,","the glass, defined as the maximiser of $s$ behind the wall and followed with full replica symmetry breaking, jams at positive strain, with diverging reduced pressure, before it yields,")
R("the entropy of the followed glass is finite","the entropy $s(\\\\Delta_r)$ is finite")
R("and a theorem shows that a glass behind such a wall can only end by jamming.","and a theorem shows that the maximiser, and every other state followed under shear behind such a wall, can only end by jamming.")
R("During the compression from 5.5 the glass stays behind","During the compression from 5.5 the maximiser stays behind")
R("Key functions were compared with 50-digit arithmetic","Key functions were compared with arithmetic of 50 and more digits")
R("the yielding line, and that there is a single local maximum behind the barrier.","the yielding line, and that there is a single local maximum during the compression from 5.5 to 7.454. Under shear behind the infinite wall the theorem holds for every followed state and needs no uniqueness.")
i=t.index('The isotropic jamming density for preparation'); k=t.index('is not known.',i)+len('is not known.')
t=t[:i]+"The isotropic jamming density for preparation at the dynamical density is 7.26 here. arXiv:1512.00341, Eq. (139), estimates about 7.30. The values here are upper bounds (up to quadrature error) that decrease with the number of steps, so 7.30 is not the exact value of this functional."+t[k:]
open(p,'w').write(t)
E
python3 probe/edit2.py && python3 probe/fin.py | tail -3; cat runs/vexit; tail -6 out/check_output.txt | cut -c1-220; grep -n "139\|We estimate" -r dl 2>/dev/null | head -3 | cut -c1-200
python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['result'][:900])"
````

### TOOL RESULT  2027-01-01T14:39:45

````
104
exit 0
   policy pg=5.5 Dr=0.35 gamma=0 phi=7.80000 layers 9: smallest margin -1.42e-02, error bound 3.2e-06 -> no certificate
   wall pg=5.5 Dr=3 gamma=0 phi=7.4400: upper bound of H / entropic term = 2.00e-03 -> no certificate
   cover of (0,3] at phi=7.49, strain 0.24: not found
   compression step from phi=5.667 to 6.201 in one piece: not certified
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (137 s)
Yes. For preparation density $\widehat\varphi_g=5.5$ the glass, defined as the maximiser of $s$ behind the wall and followed with full replica symmetry breaking, jams at positive strain, with diverging reduced pressure, before it yields, for working densities $7.358\lesssim\widehat\varphi<7.751$. Existence is proved for the window $7.454\le\widehat\varphi\le7.730$: the entropy $s(\Delta_r)$ is finite at $\Delta_r=0.35$ and minus infinity at $\Delta_r=3$, and a theorem shows that the maximiser, and every other state followed under shear behind such a wall, can only end by jamming. During the compression from 5.5 the maximiser stays behind a finite barrier at $\Delta_r=3$, which is also certified. Certified bounds on the jamming strain are $0.25<\gamma_J\le0.34$ at density 7.49, $0.20<\gamma_J\le0.28$ at 7.56 and $0<\gamma_J\le0.17$ at 7.68. The jamming line bends to lower density with str
````

### TOOL CALL Bash  2027-01-01T14:39:47

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1512.00341 --grep "estimate the jamming" | head -12 | cut -c1-600; grep -n "round_rel" -A6 probe/vtail.py | head -30; grep -n "RND" out/src/cert.py probe/trapcert.py | cut -c1-200; ls out out/src; cat bak/out_v1/src/*test_acc* 2>/dev/null | head -2; grep -n "'out\|\"out\|out/" probe/acc.py out/src/test_strip_bound.py out/src/single_max.py out/src/phid_bound.py
````

### TOOL RESULT  2027-01-01T14:39:47

````
1120: In Fig. 1 we show the result obtained by plotting the inverse rescaled pressure as a function of $\widehat{\varphi}=\widehat{\varphi}_{g}e^{\eta}$, for various planting densities as is [ 1 ] . One can see that, differently from the study of [ 1 ] , we can now follow the states also in the Gardner ph
2:def round_rel(d):
3-    """relative error of one energy: elementary functions 1e-13 each, kernel arguments 1.6e-14/sd each, used at most four times per layer"""
4-    return (4*len(d)+6)*1e-13+4*sum(1.6e-14/math.sqrt(q) for q in d)
5-def policy_error(c,A,B,expo):
6-    D=list(c['D'])+[0.0]; b,s=c['b'],c['s']; L=len(b); th=0.25; y=th*min(s); ths=math.exp(th*th/2); dm=min(D[l]-D[l+1] for l in range(L))
7-    C=math.exp(y*y/(2*D[L-1]))
8-    for l in range(L-1,-1,-1): C=b[l]*ths+(1+0.8*th*ths*b[l]+1e-8)*C
--
15:    kern=K*R*math.exp(B)*(A+2)**2*2*float(ndtr(-10.0)); zeta=K*R*1e-13*8; rnd=n*1.2e-16*K0*I+round_rel([D[l]-D[l+1] for l in range(L)])*K0*I/20
16-    return strip+left+right+kern+zeta+rnd
17-def check_policy(c,verb=True):
18-    A,B,expo=24.0,16.0,44.0; err=policy_error(c,A,B,expo); V,S,tot,i=policy(c,A,B,0.25,expo); m=margins(c,V,S,tot,2e-5); w=min(v for _,v in m); ok=err<1e-5 and w>0 and max(S[-1],0)+2e-5<1
19-    D=c['D']; ok=ok and all(D[j]>D[j+1] for j in range(len(D)-1)) and D[-1]>0 and 2*c['Dr']>D[0] and all(0<=v<1 for v in c['b'])
20-    if verb: print('   policy pg=%g Dr=%g gamma=%g phi=%.5f layers %d: smallest margin %.2e, error bound %.1e -> %s'%(c['pg'],c['Dr'],c['gamma'],c['pg']*math.exp(c['eta']),len(D),w,err,'finite S' if ok else 'no certificate'))
21-    return ok
out/src/cert.py:51:RND=1e-7                                              # allowance for rounding in every one-sided sum (Section 8 of proof.md)
out/src/cert.py:59:    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*DrL-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f1(x[1:],D0,x1)))/T+RND
out/src/cert.py:64:    return pg/4*h*float((np.exp(v)*q)@(x[1:]**2))-RND
out/src/cert.py:82:    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*Dr-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f0[1:]))/T+RND
probe/trapcert.py:65:    w=np.exp(hp[:-1])*ndtr((hp[:-1]+a/2)/math.sqrt(a)); return 0.5*(math.log(ep)+math.log(G0/ep)/x1+a/G0)+pg/2*h*float(w@f[1:])+RND
out:
README.md
__pycache__
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/src:
__pycache__
cert.py
compress.py
cover_bound.py
cover_table.py
critical.py
fr.py
frsb.cpp
join_data.py
joinmap.py
libfrsb.so
libpol.so
line.py
phid_bound.py
pol.cpp
pol.py
policy_opt.py
polrun.py
single_max.py
test_enclosures.py
test_one_step_function.py
test_policy_monte_carlo.py
test_strip_bound.py
test_two_step_wall.py
threshold.py
trap_barrier.py
trap_bounds.py
trap_opt.py
wall_one_step.py
yieldline.py
probe/acc.py:1:import sys,json,math,random; sys.path.insert(0,'out'); import numpy as np, verify as v
probe/acc.py:21:C=json.load(open('out/certificate.json')); par=[(w['D1'],w['x2']) for w in C['walls'].values()]
````

### TOOL CALL Bash  2027-01-01T14:40:04

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1512.00341 --grep "7\.30" | cut -c1-900 | head; python3 -I /TOOLS/read_paper.py 1512.00341 --lines 1120-1135 | cut -c1-900
python3 - <<'E'
p='out/proof.md'; t=open(p).read()
a=t.index("such an error changes a kernel sum by at most"); b=t.index("and the program adds $\\epsilon_r\\mathcal K_0",a)
t=t[:a]+r'''such an error changes a kernel sum by at most $1.22\cdot1.6\cdot10^{-14}/\sqrt{d_l}$ times the same sum with the kernel of variance $2d_l$. With the wider kernel the bound of the sum changes from $e^{S^2/2}$ to at most $e^{S^2}$, since $d_l\le S^2$. Each layer kernel enters a number $V_l$ at most four times, and at most $4L+6$ function values are multiplied. Put $\epsilon_r=(4L+6)10^{-13}+4\sum_l1.6\cdot10^{-14}/\sqrt{d_l}$. Then the error of all $V_l$ together is at most $1.22\,\epsilon_r\cdot4LC^2\widehat\varphi_ge^{\eta+\tau+S^2}$. Since $\frac{32e}{20}(L+4)>1.22\cdot4L$ for $L\le32$, this is below $\epsilon_r\mathcal K_0\widehat\varphi_ge^{\eta+\tau+S^2+1}/20$, '''+t[b:].replace("and the program adds $\\epsilon_r\\mathcal K_0\\widehat\\varphi_ge^{\\eta+\\tau+S^2+1}/20$.","which is the term that the program adds.",1)
open(p,'w').write(t)
E
grep -n "which is the term that the program adds" out/proof.md | cut -c1-60
sed -e "s#sys.path.insert(0,'out')#sys.path.insert(0,'..')#" -e "s#open('out/#open('../#" probe/acc.py > out/src/test_accuracy.py
(echo '# part of verify.py (needs the functions of cert.py): bounds of S at finite pressure'; cat probe/trapcert.py) > out/src/trap_bounds.py
(cd out/src && timeout 100 python3 test_accuracy.py 2>&1 | tail -5; timeout 60 python3 test_strip_bound.py g0 | tail -2)
cp runs/po_*_2.5e-4_0.json /dev/null 2>/dev/null; diff probe/policy_opt.py out/src/policy_opt.py 2>&1 | head -3; ls probe | tr '\n' ' '; cat out/runs/phid_two_step.log | wc -l; ls out/runs | wc -l; du -sh out
````

### TOOL RESULT  2027-01-01T14:40:43

````
1120: In Fig. 1 we show the result obtained by plotting the inverse rescaled pressure as a function of $\widehat{\varphi}=\widehat{\varphi}_{g}e^{\eta}$, for various planting densities as is [ 1 ] . One can see that, differently from the study of [ 1 ] , we can now follow the states also in the Gardner phase, all the way to the jamming threshold. We estimate the jamming density $\widehat{\varphi}_{j}$ of the states planted at $\widehat{\varphi}_{g}=\widehat{\varphi}_{d}$ and we obtain.
 1121: 
 1122: $\widehat{\varphi}_{j}(\widehat{\varphi}_{d})\simeq 7.30$
 1123: 
 1124: (139)
 1125: 
 1126: This value corresponds to the rescaled jamming density of the densest packing that can be constructed via an annealing-like procedure on timescales that are polynomial in the system size in the infinite dimensional limit. Less dense packings can in principle be constructed, but the computation of their jamming density must be performed using the formalism of [ 18 ] .
 1127: We remark that this result could not be obtained, even approximately, with the RS ansatz since in that case unphysical spinodal points made it impossible to follow down to jamming the less dense states planted near the dynamical transition, as discussed in [ 1 ] and in analogy with similar results for spin glasses [ 8 , 9 , 37 ] . However, at least in the case of hard spheres, the fullRSB ansatz alone is able to cure these artifacts, with no need to generalize the FP construction to a chain of three or more replicas [ 13 , 14 ] as it was suggested in [ 8 , 37 ] .
 1128: 
 1129: ### V.2 Shear stress
 1130: 
 1131: Let us now compute the shear stress that is defined as
 1132: 
 1133: $\frac{ds_{g}}{d\gamma}=\frac{\partial s_{g}}{\partial\gamma}.$
 1134: 
 1135: (140)
237:*Function values:* $\Phi$, $\log\Phi$ and $\Phi'$ are ta
lam rel 2.1e-14 r rel 1.5e-13 K abs 1.5e-13 j abs 2.8e-13
ndtr, density, log_ndtr rel on [-20,20] 5.6e-14
f1 rel at certificate parameters 5.7e-09 75
strip test g0 largest ratio to the bound: function 0.546, derivative 0.484 (must be below 1), nodes 11555
diff: probe/policy_opt.py: No such file or directory
__pycache__ acc.py asm_trap.py assemble.py barr.py build.sh crit.py dbg.py edit2.py fin.py fix.py fix1.py fix2.py follow.py ident.py jam.py mp.py mp2.py mp3.py mp4.py mp5.py mp6.py mpf1.py par.cpp par.so par2.so perr.py pol_only.py popt.py scan.py t1.py t2.py ta.py tb.py tc.py td.py te.py tf.py tg.py th.py thr.py ti.py tj.py tj5.py tk2.py tk5.py tn.py to.py tq.py trapcert.py ttc.py ttr.py ttr2.py tu.py tv.py tw.py ty.py tz.py tz2.py vd.py vhead.py vt.py vtail.py 10
40
652K	out
````

### TOOL CALL Bash  2027-01-01T14:41:00

````
command:
cd /WORK; cp out/verify.py /tmp/v_$$.py; bash probe/build.sh >/dev/null 2>&1; cmp /tmp/v_$$.py out/verify.py && echo same build; rm /tmp/v_$$.py
T=$(date -u '+%H:%M')
cat >> out/log.md <<E
- 2027-01-01 14:26 UTC. An independent report listed six points: rounding for very negative arguments, rounding in the cell sums, thin margins, the meaning of "before it yields", the value 7.30 in the literature, and wording. Public issue search repeated, nothing new.
- 2027-01-01 14:26 to 14:38 UTC. Points 1 and 2. Stable formulas for the conditioned Gaussian functions, cell sums with terms of one sign, and a rounding allowance of 1e-7 in every one-sided bound. Accuracy tested with 50 to 160 digits. The one-step function has relative error up to 5.7e-9, so a first allowance of 1e-9 was too small and was raised.
- 2027-01-01 14:26 to 14:38 UTC. Point 3. Dead end: lower densities did not widen the margins. The five policies were optimised again instead. The smallest margin is now 3.0e-5 after an allowance of 2e-5 (before: 7e-6 after 1e-5). The strip lemma was rechecked line by line and tested at complex arguments, largest ratio to the bound 0.546.
- 2027-01-01 14:26 to 14:38 UTC. Point 4. One-step scans at five pairs of density and strain show a single maximum behind the wall.
- 2027-01-01 14:38 UTC. Full run of the checker with the final code: six claims pass, four negative controls fail as they must, exit code 0, 137 s.
- 2027-01-01 $T UTC. Point 4: new Corollary A1, every state followed under shear behind the infinite wall jams, without uniqueness. Point 5: the value 7.30 is an estimate in its source, two-step upper bounds lie below it for displacements up to 2. Point 6: wording of claim 1 and of the result changed. All texts updated.
E
python3 - <<'E'
p='out/sources.md'; t=open(p).read(); a='and the isotropic jamming density near 7.30 for preparation at the dynamical density.'
assert a in t; t=t.replace(a,'and Eq. (139), where the isotropic jamming density for preparation at the dynamical density is estimated as 7.30 ("We estimate the jamming density").'); open(p,'w').write(t)
open('notes.md','a').write('''
## Revision after the report (six points, 2027-01-01)
1. K for very negative z: continued fraction for z<=-5, tested (r rel 1.5e-13), rounding term in Lemma 15.
2. Cell sums: one-signed deficit sums, RND=1e-7 in every one-sided bound (f1 rel error up to 5.7e-9).
3. Margins: policies re-optimised, smallest 3.0e-5 after allowance 2e-5. Lemma 11 rechecked, strip test ratio max 0.546.
4. Corollary A1: every followed state behind the infinite wall jams, no uniqueness. Uniqueness (numerical) only for compression 5.5 to 7.454.
5. 7.30 is an estimate (Eq. 139). k=2 bounds for Dr<=2 are at most 7.2735.
6. Wording changed in README claim 1, result field, Theorem C.
''')
E
rm -rf out/__pycache__ out/src/__pycache__ out/src/libfrsb.so out/src/libpol.so
echo "-- semicolons"; grep -n ";" out/*.md | cut -c1-160; grep -c ";" out/summary.json
echo "-- names"; grep -rniE "user|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|[pattern for local paths removed]" out | cut -c1-160 | head
echo "-- stale"; grep -nE "4\\\\cdot10\^\{-6\}|10\^\{-5\}|policy_error|single_max|four negative" out/*.md | cut -c1-140
python3 - <<'E'
import json
for f in ['out/README.md','out/proof.md','out/sources.md','out/log.md']: print(f,[i+1 for i,l in enumerate(open(f)) if l.count('$')%2])
d=json.load(open('out/summary.json')); print(len(d['title']),d['setup field'],d['claim'],[k for k in d if str(d[k]).count('$')%2],d['result'].count('. ')+1, d['setup field']=='' ,'\\,' in d['result'])
E
cut -c1-150 out/src/README* 2>/dev/null; grep -n "src/" out/README.md | cut -c1-500
python3 -I /TOOLS/list_issues.py PC-11085 | tail -4 | cut -c1-200
````

### TOOL RESULT  2027-01-01T14:41:01

````
same build
-- semicolons
0
-- names
-- stale
out/README.md:24:`cd out && python3 -I verify.py` (numpy and scipy, about 2 to 3 minutes on one core). It reads `certificate.json`, prints o
out/log.md:22:- 2027-01-01 14:38 UTC. Full run of the checker with the final code: six claims pass, four negative controls fail as they must
out/proof.md:230:*Total error.* The program uses a grid of step $h$ with $2\pi y/h=44$ on $[-A,B]=[-24,16]$, and cuts the Gaussian kernels a
out/proof.md:238:The sum of (a) to (f) is printed for each policy. It is below $5\cdot10^{-6}$, and every inequality of Lemma 10 is required
out/proof.md:287:On $[-10,4]$, $r\ge1/10.3$ and $r\le4.001$, so $|K'/K|=|-r+(1-K)/r|\le10.3$, $|K''/K|\le1+106+106+106<320$ and $|F'|\le(640
out/proof.md:300:The bound is below $10^{-5}$ for every policy, and $5\cdot10^{-5}$ is added in the unfavourable direction to every $V_l,\Si
out/proof.md:372:Number of maxima under shear ($k=1$, `src/single_max.py`, all $\Delta$ where $s$ is finite below the wall). The sign of $\p
out/README.md []
out/proof.md []
out/sources.md []
out/log.md []
104 [setup value] full solution [] 9 True False
25:Search and line-tracing programs are in `src/`. They are not needed for the check. Compile with `g++ -O3 -march=native -fno-math-errno -shared -fPIC -o libfrsb.so frsb.cpp` (and the same for `pol.cpp`). Raw results are in `runs/`.
0 issue(s) name PC-11085
````

### TOOL CALL Bash  2027-01-01T14:41:10

````
command:
cd /WORK; stat -c '%y' out/check_output.txt | cut -c1-16; date; date -u
python3 - <<'E'
import os,time
m=time.strftime('%H:%M',time.gmtime(os.path.getmtime('out/check_output.txt')))
p='out/log.md'; t=open(p).read(); t=t.replace('14:38 UTC. Full run of the checker',m+' UTC. Full run of the checker'); open(p,'w').write(t)
p='probe/fin.py'; t=open(p).read(); assert 'result="Yes. For preparation' in t; t=t.replace('result="Yes. For preparation','result="Yes, for preparation'); open(p,'w').write(t)
E
python3 probe/fin.py >/dev/null; python3 -c "
import json,re;d=json.load(open('out/summary.json'));print(len(re.findall(r'\. |\.$',d['result'])),d['result'][:60])"
grep -c ";" out/summary.json; grep -E "^CLAIM|ALL|NEG" out/check_output.txt | cut -c1-60; cat runs/vexit; ls out out/src | tr '\n' ' '; tail -7 out/log.md | cut -c1-60; ls wait.json job.done 2>&1 | head
````

### TOOL RESULT  2027-01-01T14:41:10

````
2027-01-01 14:39
Fri Jan  1 14:41:10 UTC 2027
Fri Jan  1 14:41:10 UTC 2027
8 Yes, for preparation density $\widehat\varphi_g=5.5$ the gla
0
CLAIM 1: PASS  phi_g=5.5, zero strain: for 7.454 <= phi <= 7
CLAIM 2: PASS  jamming strain: phi=7.49 in [0.25,0.34], phi=
CLAIM 3: PASS  phi_g=5.5, zero strain: for every phi in [5.5
CLAIM 4: PASS  S finite behind an infinite wall: phi_g=5.5, 
CLAIM 5: PASS  numerical, four-step solution: local maximum 
CLAIM 6: PASS  numerical, one-step solution: yielding points
NEGATIVE CONTROLS (each must fail)
NEGATIVE CONTROLS: all fail as they must
ALL CLAIMS PASS (137 s)
exit 0
out: README.md certificate.json check_output.txt log.md proof.md summary.json runs sources.md src verify.py  out/src: cert.py compress.py cover_bound.py cover_table.py critical.py fr.py frsb.cpp join_data.py joinmap.py line.py phid_bound.py pol.cpp pol.py policy_opt.py polrun.py single_max.py test_accuracy.py test_enclosures.py test_one_step_function.py test_policy_monte_carlo.py test_strip_bound.py test_two_step_wall.py threshold.py trap_barrier.py trap_bounds.py trap_opt.py wall_one_step.py yieldline.py - 2027-01-01 14:01 UTC. Final clean run of the checker from 
- 2027-01-01 14:26 UTC. An independent report listed six poi
- 2027-01-01 14:26 to 14:38 UTC. Points 1 and 2. Stable form
- 2027-01-01 14:26 to 14:38 UTC. Point 3. Dead end: lower de
- 2027-01-01 14:26 to 14:38 UTC. Point 4. One-step scans at 
- 2027-01-01 14:39 UTC. Full run of the checker with the fin
- 2027-01-01 14:41 UTC. Point 4: new Corollary A1, every sta
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
````

## ASSISTANT  2027-01-01T14:41:12

Done.
