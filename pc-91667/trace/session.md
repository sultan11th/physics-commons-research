# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91667. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T03:23:08 to 2027-01-01T04:18:35.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T03:23:08

[Instruction text removed. It starts the work on PC-91667 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T03:23:12

````
command:
cd /WORK/PC-9017722; date -u; ls -la . input out 2>&1 | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-9017722 | head -40

description:
List the folder, read the plan, check public issues
````

### TOOL RESULT  2027-01-01T03:23:12

````
Fri Jan  1 03:23:12 UTC 2027
.:
total 144
drwxrwxr-x    7 user user  4096 Jan  1 03:23 .
drwxrwxr-x 1976 user user 69632 Jan  1 03:23 ..
-rw-rw-r--    1 user user  6281 Jan  1 03:22 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 03:17 dl
drwxrwxr-x    2 user user  4096 Jan  1 03:17 input
drwxrwxr-x    2 user user  4096 Jan  1 03:22 out
-rw-rw-r--    1 user user  5737 Jan  1 03:22 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 03:23 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 03:21 probe
drwxrwxr-x    2 user user  4096 Jan  1 03:21 runs
-rw-rw-r--    1 user user     0 Jan  1 03:23 setup_record.json.lock

input:
total 40
drwxrwxr-x 2 user user 4096 Jan  1 03:17 .
drwxrwxr-x 7 user user 4096 Jan  1 03:23 ..
-rw-rw-r-- 1 user user    2 Jan  1 03:17 accepted_results.json
-rw-rw-r-- 1 user user 6500 Jan  1 03:17 problem.json
-rw-rw-r-- 1 user user 1427 Jan  1 03:17 proposal_comments.md
-rw-rw-r-- 1 user user 6314 Jan  1 03:17 proposal_issue.md
-rw-rw-r-- 1 user user   70 Jan  1 03:17 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 03:17 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 03:22 .
drwxrwxr-x 7 user user 4096 Jan  1 03:23 ..
-rw-rw-r-- 1 user user  596 Jan  1 03:22 log.md
-rw-rw-r-- 1 user user  717 Jan  1 03:22 sources.md
   65   930  5737 notes_plan.md
   68  1002  6281 notes_statement.md
    5   105   547 notes_literature.md
  138  2037 12565 total
[setup line removed]

# Main target
Theorem (to prove). There is smooth, axisymmetric, asymptotically flat Einstein-dust initial data on R^3 (rho >= 0, compact support, no closed
trapped surface) whose maximal globally hyperbolic development first contains an exactly Schwarzschild region with its horizon and trapped spheres,
and in which, after a finite advanced time, the event horizon and everything outside it are exactly extremal Kerr (|a|=M).
Answers: (a) yes, dust. (b) yes, dust data determine the evolution (Choquet-Bruhat and Friedrich). Vlasov version is an optional extra.
(c) none of the usual pointwise conditions forbids it, since dust satisfies all of them (weak, null, dominant, strong).

# What counts as settled
Conditions 1 to 4 of the statement proved for a named matter model and regularity, with data-determined development, position of the first horizon
relative to the event horizon, and the outermost-apparent-horizon question answered. No numerical step is needed in the main line.

# Routes
## Route A (best): dust data by filling in the extremal Kerr horizon sphere, then only SHORT evolution
1. Any (g,k) whose constraint quantities satisfy mu>|j| or mu=j=0 is Einstein-dust data (mu=rho gamma^2, j=rho gamma^2 v). Known/trivial algebra.
   Need |j|/mu bounded below 1 and v smooth up to the edge of the support. Routine, must be written.
2. Fill-in: closed-form metric on the unit ball with R>0, k=0, inducing exactly the extremal Kerr horizon metric. DONE in the probe (two-line proof).
3. Corner inequality at S: [H]>0 and [H]^2-[tr_S k]^2-|zeta|^2>0. DONE at r0=1+eta for the unperturbed filling, numerically with margin. Exact at eta=0.
   Routine: the O(eta) change of the filling to match the sphere r0=1+eta.
4. Smooth the corner: in a collar of width eps interpolate the second fundamental form and k (not the metric). Then 16 pi mu=-2 d_s H+O(1),
   8 pi j=-d_s(tr_S k, k_nA)+O(1), so mu>|j| for small eps. Integrate inward from the exact Kerr side, absorb the O(eps) metric change in the
   filling (R>0 is strict). Flat cutoff exp(-1/s) at the Kerr edge, where chi' do
[... 3607 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:23:13

````
command:
cd /WORK/PC-9017722; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md; cat [agent-state path redacted] 2>/dev/null | head -30

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2027-01-01T03:23:13

````
# Brief PC-9017722 (proposal #17722, pending)

## Exact statement (copied)
"Consider Einstein's equations in four dimensions, without cosmological constant and charge. The matter satisfies the dominant energy condition, and
the metric is at least C^{1,1}, so the energy tensor is bounded and there are no surface layers. Question. Is there a globally hyperbolic spacetime
of this kind with the following properties?
1. It contains a complete, asymptotically flat spacelike hypersurface diffeomorphic to R^3 with regular data and without closed trapped surfaces.
2. Later there is a region that is exactly Schwarzschild, or exactly Kerr with mass M_1 and |a|<M_1, and contains a part of its horizon and trapped
   surfaces just inside.
3. Matter falls in from outside and brings the missing mass and angular momentum.
4. After a finite advanced time the event horizon and the region outside it are exactly those of extremal Kerr with mass M_2 and |a|=M_2.
(a) Give such a spacetime, or prove for a named class of matter that there is none.
(b) Is there one in which the data determine the evolution, for example with collisionless matter, so that 2 to 4 hold in the maximal development?
(c) Which condition on the matter, if any, forbids it, as a local bound of the charge by the mass does for extremal Reissner-Nordstrom?
An answer must name the matter model and the regularity, and say whether the data determine the development, where the first horizon lies relative to
the event horizon, and whether it is the outermost apparent horizon on a hypersurface through it. A vacuum solution is not an answer; without axial
symmetry it has to be shown that the matter brings the angular momentum."
Checking: "proofs of Einstein's equations, of the energy condition and of 1 to 4". "The horizon statements need review."

## Strategy (details and step status in notes_plan.md, Route A)
Dust. Build data = exact extremal Kerr outside S_eta={r=1+eta} + thin dust collar + dust ball. Evolve only for a short time.

## Formulas (M=a=1, x=cos theta, Sigma=1+x^2, G=c=1)
- Horizon metric: Sigma dtheta^2+(4 sin^2/Sigma) dphi^2, area 8 pi.
- Torsion after removing the gradient part by a boost: zeta_phi=2 sin^4/Sigma^2 (up to sign), |zeta|^2=sin^2/Sigma^3, (1/8pi) int zeta_phi dA=1=J.
- Filling on rho^2+z^2<=1, with F=2-rho^2:
  g_b = exp(4b(rho^2+z^2-1)) [ F(drho^2+dz^2) + (4 rho^2/F) dphi^2 ], k=0. On the unit sphere F=Sigma, and the induced metric is the horizon metric.
- With C the exponential factor: C R_b = -2 P/F^3,
  P = 16b^2(s+t)(s-2)^2+16b s^2-80b s+96b-s+4, s=rho^2, t=z^2. R>0 iff P<0.
- b=-1/10: the t-coefficient is 0.16(s-2)^2>0, so the maximum is at t=1-s, where P=-1.44s^2+6.36s-4.96 <= -0.04 on [0,1]. So R>0.
- Mean curvature of r=1: H=(2+8b)/sqrt(Sigma), for b=-1/10 H=6/(5 sqrt Sigma). H-|zeta|>0 iff (2+8b)Sigma>sin theta, clear since Sigma>=1.
  Leaves r=const: H=(2/r)(1+4b r^2)/sqrt(CF)>0.
- b=-0.11 balances better: max P=-0.3264, min(H-|zeta|)=0.12.
- Regular at the axis: F(0)=2 and 4/F(0)=2 agree.
- Corner condition: [H]=H_in-H_out>0 and [H]^2>[tr_S k]^2+|zeta|^2. At eta=0 theta_+=0, H_out=h=|tr_S k|, where 2h=|theta_-| is set by the boost.
  Condition becomes H_in(H_in-2h)>|zeta|^2. For b=-1/10 the equator needs h<(1.44-1)/2.4=0.183. Choose the slice at S so that h is small.
- Collar: 16 pi mu=-2 d_s H+O(1), 8 pi j_n=-d_s tr_S k+O(1), 8 pi j_A=d_s k_nA+O(1), up to sign convention. Interpolate h_AB and k with chi(s/eps),
  integrate d_s gamma=2h from the Kerr side. Do NOT interpolate the metric with a cutoff (the chi'' term has no sign).
- Dust from (mu,j): v=j/mu, rho=mu(1-|v|^2).

## Known theorem to cite
Choquet-Bruhat and Friedrich, gr-qc/0605096. Thm 2.1: data g in M_s, k and v in H_{s-1}, r in H_{s-2}, s>n/2+2, |v|<1, one and only one solution.
Cor 2.2: solves Einstein-dust if the constraints hold, globally hyperbolic, unique maximal development for s>n/2+3. Thm 2.3: r>=0 allowed, v is needed
only on the support. So use smooth data (also a smooth LTB vacuol
[... 2836 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:23:16

````
command:
cd /WORK/PC-9017722; cat input/proposal_issue.md input/proposal_comments.md; cat out/log.md out/sources.md; python3 - <<'E'
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:300])
E

description:
Read the proposal and comments
````

### TOOL RESULT  2027-01-01T03:23:16

````
# [New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole mechanics, rotating case with matter)

### Field

General relativity, black holes, mathematical physics

### Statement

The third law of black hole mechanics says that a subextremal black hole cannot become extremal in finite advanced time. Consider Einstein's equations in four dimensions, without cosmological constant and charge. The matter satisfies the dominant energy condition, and the metric is at least $C^{1,1}$, so the energy tensor is bounded and there are no surface layers.

**Question.** Is there a globally hyperbolic spacetime of this kind with the following properties?

1. It contains a complete, asymptotically flat spacelike hypersurface diffeomorphic to $\mathbb R^3$ with regular data and without closed trapped surfaces.
2. Later there is a region that is exactly Schwarzschild, or exactly Kerr with mass $M_1$ and $|a|\lt M_1$, and contains a part of its horizon and trapped surfaces just inside.
3. Matter falls in from outside and brings the missing mass and angular momentum.
4. After a finite advanced time the event horizon and the region outside it are exactly those of extremal Kerr with mass $M_2$ and $|a|=M_2$.

**(a)** Give such a spacetime, or prove for a named class of matter that there is none.

**(b)** Is there one in which the data determine the evolution, for example with collisionless matter, so that 2 to 4 hold in the maximal development?

**(c)** Which condition on the matter, if any, forbids it, as a local bound of the charge by the mass does for extremal Reissner-Nordström?

An answer must name the matter model and the regularity, and say whether the data determine the development, where the first horizon lies relative to the event horizon, and whether it is the outermost apparent horizon on a hypersurface through it. A vacuum solution is not an answer; without axial symmetry it has to be shown that the matter brings the angular momentum. Partial answers: (a) with a first black hole only close to Schwarzschild or Kerr, or impossibility under a symmetry.

### Best known result

*Charge, spherical symmetry.* Kehle and Unger (2022, Theorem 1) disproved the third law with a charged scalar field: first an exactly Schwarzschild apparent horizon, later an exactly extremal Reissner-Nordström event horizon. In 2024 (Theorem 2) they used charged collisionless matter and smooth data. Reall (2024) proves that matter with a local mass-charge inequality cannot form supersymmetric black holes, such as extremal Reissner-Nordström, in collapse, and notes that extremal Kerr is not supersymmetric.

*Vacuum.* Kehle and Unger (2023, Conjecture 2) conjectured the failure of the law with extremal Kerr. Czimek (preprint, October 2026, Theorem B) announces a proof, without axial symmetry and for large final mass. I have not checked the proof.

*Kerr with matter.* East (version of April 2026, Sections IV and V) leaves it to future work whether rotating rings of matter give counterexamples to the third law for rotating black holes. Turiaci and Wu (2026, Sections 2.3 and 5) argue heuristically near the horizon, for rapidly rotating waves, and say that the matching to the flat region remains to be done. I found no theorem and no exact solution up to 1 January 2027. East asks about one kind of matter; conditions 1 to 4 and parts (b) and (c) are my formulation.

**Own work.** I have a manuscript in preparation that addresses (a) for dust, with a computer-assisted proof. I will submit it as a linked solution when it is public. It was developed with an AI system, and no human expert has checked it.

The listed problems PC-5856 and PC-7552 ask whether extremal Kerr occurs at the threshold of collapse in vacuum, not about matter and not about the third law.

### Why it matters

Astrophysical black holes rotate, have almost no charge and grow by infalling matter, so Kerr with matter is the case closest to 
[... 5745 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:23:17

````
command:
cd /WORK/PC-9017722; wc -l probe/*; cat probe/closed.py | head -80; sed -n 1,90p probe/corner.py; tail -25 runs/corner.log; python3 -I /TOOLS/list_issues.py PC-9017722 --comments 17722 | head -60

description:
Read probe code and the issue thread
````

### TOOL RESULT  2027-01-01T03:23:17

````
29 probe/closed.py
  24 probe/corner.py
  46 probe/fill.py
  99 total
# closed-form fill-in: g_b = e^{4b(rho^2+z^2-1)}[F(drho^2+dz^2)+4rho^2/F dphi^2], F=2-rho^2, unit ball
import sympy as sp
p,z,f,b,th=sp.symbols('rho z phi b theta',real=True)
F=2-p**2; X=[p,z,f]
def scal(g):
    gi=g.inv(); n=len(X)
    G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    Ric=lambda j,k:sum(G[i][j][k].diff(X[i])-G[i][j][i].diff(X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))
    return sum(gi[j,j]*Ric(j,j) for j in range(n))
C=sp.exp(4*b*(p**2+z**2-1))
g=sp.diag(C*F,C*F,C*4*p**2/F)
R=sp.factor(sp.simplify(scal(g)*C)); print('C*R_b =',R); print('R_0 =',sp.factor(R.subs(b,0)))
# mean curvature of r=1: n=(rho,z)/sqrt(C F); H = div n
sg=sp.sqrt(g.det()); N=1/sp.sqrt(C*F)
rr=sp.sqrt(p**2+z**2); V=C**sp.Rational(3,2)*F*2*p/sp.sqrt(F); H=(sp.diff(V*N*p/rr,p)+sp.diff(V*N*z/rr,z))/V; print("H leaf * sqrt(CF) =",sp.factor(sp.simplify(H*sp.sqrt(C*F))))  # fixed: unit normal is (rho,z)/r, not (rho,z)
Hb=sp.simplify(H.subs(z,sp.sqrt(1-p**2))); print('H on r=1:',sp.factor(Hb),' F=Sigma there')
import numpy as np
for bv in (0,-.05,-.1,-.12):
    Rf=sp.lambdify((p,z),R.subs(b,bv)); Hf=sp.lambdify(p,Hb.subs(b,bv))
    t=np.linspace(1e-6,1-1e-9,400); P,Z=np.meshgrid(t,t); m=P**2+Z**2<=1
    zt=t/(2-t**2)**1.5
    print('b',bv,'min R',(Rf(P,Z)*np.ones_like(P))[m].min(),'min(H-zeta)',(Hf(t)-zt).min())
# extremal Kerr horizon torsion from the 4-metric: k(n,phi)=-(1/2N)g_phiphi d_r(omega)*... (BL slice), limit r->1, M=a=1
r,x=sp.symbols('r x',positive=True)
S=r**2+x**2; D=(r-1)**2; A=(r**2+1)**2-D*(1-x**2)
gpp=A*(1-x**2)/S; om=2*r/A; N2=S*D/A
kn=sp.simplify((gpp*sp.diff(om,r))**2/4/N2*(D/S)/gpp)   # |k(n,.)|^2
print('|zeta|^2 at r=1:',sp.factor(sp.simplify(kn.subs(r,1))),' expected (1-x^2)/(1+x^2)^3')
print('area/8pi',sp.integrate(sp.Integer(2),(x,-1,1))*2*sp.pi/(8*sp.pi))
# Corner inequality at Boyer-Lindquist sphere r0=1+eta of extremal Kerr (M=a=1), boosted normal.
# e0,e1: BL normal frame. n=ch e1+sh e0, t=ch e0+sh e1. BL slice: H0, tr_S k=0, k(n,A)=zeta.
# H_out=ch*H0, |tr_S k|=sh*H0, product of null expansions H0^2. Boost constant on the sphere.
# Need J=[H]^2-[P]^2-|zeta|^2>0 and [H]>0, inner side H_in=(2+8b)/sqrt(F), P_in=0 (inner fill at eta=0 metric).
import numpy as np
b=-.1; x=np.linspace(-1,1,2001)
def side(r):
    S=r*r+x*x; D=(r-1)**2; A=(r*r+1)**2-D*(1-x*x)
    dA=4*r*(r*r+1)-2*(r-1)*(1-x*x)
    H0=np.sqrt(D/S)*dA/(2*A)                      # d_r ln sqrt(A), area density sqrt(A) sin
    dom=2/A-2*r*dA/A**2; gpp=A/S                  # times sin^2
    z2=(gpp*dom)**2/4*(A/(S*D))*(D/S)/gpp*(1-x*x)
    return H0,z2
Hin=(2+8*b)/np.sqrt(1+x*x)
for eta in (0,1e-3,1e-2,3e-2):
    H0,z2=side(1+eta)
    for be in (0,1,2):
        HO=np.cosh(be)*H0; PO=np.sinh(be)*H0
        print(eta,be,'min[H]',(Hin-HO).min().round(4),'min([H]^2-[P]^2-zeta^2)',((Hin-HO)**2-PO**2-z2).min().round(4))
s=np.linspace(0,1,1001); print('max of P(s)=-1.44s^2+6.36s-4.96 on [0,1]:',(-1.44*s**2+6.36*s-4.96).max())
for bb in (-.1,-.105,-.11,-.12):
    s,t=np.meshgrid(s0:=np.linspace(0,1,801),s0); m=s+t<=1
    P=16*bb**2*(s+t)*(s-2)**2+16*bb*s*s-80*bb*s+96*bb-s+4
    print('b',bb,'max P (need <0)',P[m].max().round(4),'min(H-zeta)',((2+8*bb)/np.sqrt(1+x*x)-np.sqrt(1-x*x)/(1+x*x)**1.5).min().round(4))
0 0 min[H] 0.8485 min([H]^2-[P]^2-zeta^2) nan
0 1 min[H] 0.8485 min([H]^2-[P]^2-zeta^2) nan
0 2 min[H] 0.8485 min([H]^2-[P]^2-zeta^2) nan
0.001 0 min[H] 0.8478 min([H]^2-[P]^2-zeta^2) 0.4406
0.001 1 min[H] 0.8474 min([H]^2-[P]^2-zeta^2) 0.4393
0.001 2 min[H] 0.8459 min([H]^2-[P]^2-zeta^2) 0.434
0.01 0 min[H] 0.8415 min([H]^2-[P]^2-zeta^2) 0.4459
0.01 1 min[H] 0.8377 min([H]^2-[P]^2-zeta^2) 0.433
0.01 2 min[H] 0.8221 min([H]^2-[P]^2-zeta^2) 0.3804
0.03 0 min[H] 0.8276 min([H]^2-[P]^2-zeta^2) 0.4569
0.03 1 min[H] 0.8163 min([H]^2-[P]^2-zeta^2) 0.419
[... 337 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:29:48

````
command:
cd /WORK/PC-9017722; cat > notes.md <<'E'
# notes (session 1, started 2027-01-01 03:23 UTC)
## Simplified design (better than plan step 6)
- Edge S exactly ON the horizon r=1 at time 0 (one datum D0, no eta family). Evolve BACKWARD to get the initial slice Sigma_{-tau}, forward for horizon.
- No trapped surfaces in Sigma_{-tau}: flow leaves of Sigma_0 back along -L, Raychaudhuri => theta_+ grows backward. S has theta_+=0, strict backward since dust there.
- Kerr slice v=F(r), F'(1)=B=100. h=H_K=2/sqrt(Sigma(4B-sin^2)), tr_S k=-h, zeta_theta=1/2 d ln(4B-sin^2), zeta_phi part |.|^2=sin^2/Sigma^3.
  Corner: H_F^2-2hH_F-|zeta|^2>0 with H_F=1.2/sqrt(Sigma): trivial.
- Collar Gaussian s (inward). d_s gamma interpolated, k=(1-chi1)k_K. Filling changed by 2 psi(s) int (1-chi)(h_F-h_K), O(eps).
- CAUTION: region between horizon and dust edge is vacuum but NOT Kerr (no Birkhoff). Exact Kerr only in D^+(r>=1). Horizon for all v via Cauchy stability.
- STRONG version: chi'=(1-sg)chi1'(X)+sg chi1'(X-1/2); rescale by eps, time 3 eps: whole shell with all J is outside the event horizon at t=-3eps. Needs Cauchy stability.
- Vacuole put into the data at t=-tau (LTB, static core r_b=4M1, collapse time O(M1)=O(lambda^3)).
E
P=/TOOLS/read_paper.py; python3 -I $P gr-qc/0605096 | cut -c1-900 | head -60

description:
Start notes and open the dust existence paper
````

### TOOL RESULT  2027-01-01T03:29:48

````
cache file: /PAPERS/gr_qc_0605096.txt (640 lines)
# Motion of Isolated bodies

arXiv:gr-qc/0605096 (fetched 2027-01-01)

## Abstract

It is shown that sufficiently smooth initial data for the Einstein-dust or the Einstein-Maxwell-dust equations with non-negative density of compact support develop into solutions representing isolated bodies in the sense that the matter field has spatially compact support and is embedded in an exterior vacuum solution.

Full text source: arxiv html

section headings:
   11: # Motion of Isolated bodies
   31: ###### Abstract
   37: ## 1 Introduction
   97: ## 2 Solutions to the Einstein-dust equations
   99: ### 2.1 The equations
  144: ### 2.2 An existence and uniqueness theorem.
  199: ###### Theorem 2.1
  206: ###### Corollary 2.2
  283: ### 2.3 The motion of isolated bodies.
  315: ###### Theorem 2.3
  324: ###### Remark 2.4
  388: ###### Corollary 2.5
  409: ## 3 Charged dust.
  411: ### 3.1 The equations.
  506: ### 3.2 Existence and uniqueness theorem.
  508: ###### Theorem 3.1
  518: ###### Corollary 3.2
  572: ### 3.3 The motion of isolated bodies.
  582: ###### Theorem 3.3
  593: ###### Corollary 3.4
  601: ## 4 Acknowledgements
  606: ## References
````

### TOOL CALL Bash  2027-01-01T03:29:51

````
command:
cd /WORK/PC-9017722; P=/TOOLS/read_paper.py; python3 -I $P gr-qc/0605096 --lines 99-405 | cut -c1-1500; head -30 notes_literature.md

description:
Read sections 2.1 to 2.3 of the dust existence paper
````

### TOOL RESULT  2027-01-01T03:29:51

````
99: ### 2.1 The equations
  100: 
  101: The stress energy tensor $T$ of pressure-free matter is
  102: 
  103: $T_{\alpha\beta}=ru_{\alpha}u_{\beta}$
  104: 
  105: (2.1)
  106: 
  107: where $r$ is the scalar matter density, and $u$ is the (future directed) flow
  108: vector field which satisfies
  109: 
  110: $u^{\alpha}u_{\alpha}=-1,\text{ hence \ \ }u^{\alpha}\nabla_{\beta}u_{\alpha}=0,$
  111: 
  112: (2.2)
  113: 
  114: with $\nabla$ the covariant differential in the spacetime metric $g.$
  115: 
  116: The tensor $T$ satisfies the conservation law
  117: 
  118: $\nabla_{\alpha}T^{\alpha\beta}=0.$
  119: 
  120: (2.3)
  121: 
  122: Its projection orthogonal to $u$, which reads $r\,u^{\alpha}\nabla_{\alpha}u_{\beta}=0$, implies near points where $r\neq 0$ the geodesic equation
  123: 
  124: $u^{\alpha}\nabla_{\alpha}u_{\beta}=0.$
  125: 
  126: (2.4)
  127: 
  128: Its projection into the direction of $u$ gives the continuity equation
  129: 
  130: $\nabla_{\alpha}(ru^{\alpha})=u^{\alpha}\partial_{\alpha}r+r\nabla_{\alpha}u^{\alpha}=0.$
  131: 
  132: (2.5)
  133: 
  134: The Einstein equations with pressure-free matter source read in $n+1$
  135: dimensional spacetime
  136: 
  137: $R_{\alpha\beta}=r(u_{\alpha}u_{\beta}+\frac{1}{n-1}g_{\alpha\beta}).$
  138: 
  139: (2.6)
  140: 
  141: We shall regard equations ( 2.4 ), ( 2.5 ), ( 2.6 ) as
  142: our basic system of differential equations.
  143: 
  144: ### 2.2 An existence and uniqueness theorem.
  145: 
  146: The geometric initial data for the spacetime metric $g$ on an initial manifold
  147: $M$ are a Riemannian metric $\bar{g}$ and a symmetric 2-tensor $\bar{k}$. The
  148: initial data for a dust source are a scalar function $\bar{r}$ on $M$ and a
  149: tangent vector field $\bar{v}$ to $M.$ A solution $(V,g,r,u)$ of the coupled
  150: Einstein-dust equations is an Einsteinian development of the initial data
  151: set $(M,\bar{g},\bar{k},\bar{r},\bar{v})$ if $M$ can be diffeomorphically
  152: identified with an embedded submanifold of $(V,g)$ so that $\bar{g}$ and
  153: $\bar{k}$ are respectively the induced metric and second fundamental form on
  154: $M$, while $\bar{r}$ is the function induced by $r$ on $M$ and $\bar{v}$ is
  155: the value on $M$ of the dust velocity with respect to the proper frame (and
  156: the proper time) of an observer with timelike vector
  157: orthogonal 1 1
  158: 1
  159: 
  160: Two such timelike vectors corresponding to
  161: two developments isometric under a diffeomorphism f are mapped onto each other
  162: by f. to $M$ in $(V,g).$ In local coordinates such that the values on $M$ of
  163: the shift and the lapse of the development are respectively $\bar{\beta}=0$
  164: and $\bar{N}=1,$ it holds that $\bar{v}^{i}=(\bar{u}^{0})^{-1}\bar{u}^{i},$
  165: where $\bar{u}^{\alpha}$ are the components of $u$ in the considered
  166: coordinate system at points of $M.$
  167: 
  168: If $M$ is compact, we denote by $H_{s}$ a usual Sobolev (Hilbert) space of
  169: functions or tensor fields on M which are square integrable together with
  170: their derivatives of order up to s in a given smooth Riemannian metric on the
  171: manifold M. The notation $M_{s}$ stands for continuous and bounded Riemannian
  172: metrics with derivatives in $H_{s-1}$. On non compact manifolds suitable
  173: variants of these spaces can be used. Since the equations we consider are
  174: hyperbolic, the evolution problem can be localized. The discussion of the
  175: basic problem, namely the analysis of the evolution in domains containing
  176: boundaries of the bodies, will thus be essentially the same for compact or
  177: non-compact initial manifolds 2 2
  178: 2
  179: 
  180: One can replace, for
  181: instance, the spaces H s by spaces H${}_{s}^{u.loc}$ of tensors with belong to H s in
  182: the open sets of a locally finite covering of the manifold M, with uniformly
  183: bounded H s norms. .
  184: 
  185: A tensor field of
[... 14614 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:32:33

````
command:
cd /WORK/PC-9017722; cat >> notes.md <<'E'
- Event horizon proof: Sigma-hat={t=f}, f=0 outside |y|<r2/2, -tau inside. J^-(p) cap J^+(Sigma-hat) in Kerr ext for p in Kerr ext => horizon={r=1,v>=0}. v=const rays reversed show v bounded.
- Leaves near S: use level sets of Kerr r (not s): theta_+^K = beta Delta sqrtA A'/(2A Sigma(r^2+1+sqrtA)) >=0 BOTH sides of r=1. In data theta_+ >= chi (H_F-h-C s).
- Shell velocity inward v_s = h/(H_F-h)/(1-sg) for X<1/2. Backward flow expansive (no caustic). At t=-3eps horizon cut at X~3, all dust with ang. mom. at X<=1.
- On Sigma_t, t<0, first horizon R=2M1 IS the outermost MOTS; at t=0 it jumps to S.
E
P=/TOOLS/read_paper.py; python3 -I $P gr-qc/0002074 | cut -c1-300 | head -70; python3 -I $P gr-qc/0002074 --grep "dust" | cut -c1-260 | head -30;  python3 -I $P gr-qc/0002074 --grep "stability" | cut -c1-300 | head -20; head -5 notes_literature.md | cut -c1-600

description:
Open Friedrich-Rendall review and grep dust and stability
````

### TOOL RESULT  2027-01-01T03:32:34

````
cache file: /PAPERS/gr_qc_0002074.txt (6390 lines)
# The Cauchy Problem for the Einstein Equations

arXiv:gr-qc/0002074 (fetched 2027-01-01)

## Abstract

Various aspects of the Cauchy problem for the Einstein equations are surveyed, with the emphasis on local solutions of the evolution equations. Particular attention is payed to giving a clear explanation of conceptual issues which arise in this context. The question of producing reduced systems of e

Full text source: arxiv html

section headings:
   13: # *
   22: ###### Abstract
   33: ## 1 Introduction
  237: ## 2 Basic Observations and Concepts
  296: ### 2.1 The Principal Symbol
  540: ### 2.2 The Constraints
  632: ### 2.3 The Bianchi Identities
  680: ### 2.4 The Evolution Equations
 1305: ### 2.5 Assumptions and Consequences
 1382: ## 3 PDE Techniques
 1384: ### 3.1 Symmetric Hyperbolic Systems
 1922: ### 3.2 Symmetric Hyperbolic Systems on Manifolds
 1996: ### 3.3 Other Notions of Hyperbolicity
 2255: ## 4 Reductions
 2463: ### 4.1 Hyperbolic Systems from the ADM Equations
 2893: ### 4.2 The Einstein–Euler System
 2932: #### 4.2.1 The Basic Equations
 3130: #### 4.2.2 Decomposition of Unknowns and Equations
 3238: #### 4.2.3 The Reduced System
 3378: #### 4.2.4 The Derivation of the Subsidiary
 3720: ### 4.3 The Initial Boundary Value Problem
 3769: #### 4.3.1 Maximally Dissipative Initial Boundary Value Problems
 3925: #### 4.3.2 The Representation of the Einstein Equations
 3939: #### 4.3.3 The Gauge Conditions
 4058: #### 4.3.4 The Reduced Equations
 4279: ### 4.4 The Einstein–Dirac System
 4369: #### 4.4.1 The Field Equations
 4481: #### 4.4.2 Hyperbolic Equations from the Einstein–Dirac
 4808: ### 4.5 Remarks on the Structure of the Characteristic
 4883: ## 5 Local Evolution
 4885: ### 5.1 Local Existence Theorems for the Einstein
 5052: ### 5.2 Uniqueness
 5149: ### 5.3 Cauchy Stability
 5210: ### 5.4 Matter Models
 5561: ### 5.5 An Example of an Ill-Posed Initial Value
 5674: ### 5.6 Symmetries
 5746: ## 6 Outlook
 5863: ## References
  209: for a self-gravitating perfect fluid. The case of dust, which is
 2193: illustrated by the example of the Einstein-dust system. This example was
 2198: The Einstein-dust equations are
 2237: After this intuitive discussion of the Einstein-dust system, let us show
 3090: matter (‘dust’ ), where $h\equiv 0$.
 5458: is dust. This is defined by the condition that the presure should be
 5463: dust case as does the existence theorem of Choquet-Bruhat [ 18 ]
  218: basic statements of local existence, uniqueness and stability
  223: sketched. Existence, uniqueness and stability constitute together the
  973: data (stability), in classes of functions which are $C^{\infty}$ or of even
  986: though in the latter case the stability property is known not to be
 1386: In order to obtain results on the existence, uniqueness and stability
 1911: Cauchy stability. This says that when the initial data is varied the
 5149: ### 5.3 Cauchy Stability
 5151: Cauchy stability of the initial value problem for the Einstein equations
 5653: Some general comments on well-posedness and stability will now be made.
 5660: appropriate norm. Well-posedness has no influence on stability in this
 5662: which always have a well-posed initial value problem, stability does not
 5669: then it is said that there is a violent instability. (Cf. [ 70 ] ,
 5671: instability
 5809: the stability of long-time evolutions for problems with timelike
 5903: stability for the Einstein–Maxwell–Boltzmann system. Commun. Math.
 5962: Choquet-Bruhat, Y. (1974) The stability of the solutions of nonlinear
 5998: Christodoulou, D., Klainerman, S. (1993) The global nonlinear stability of
[setup line removed]
Closest earlier result: S. Czimek, arXiv 2610.35836, Theorem B (vacuum, not axisymmetric, large final mass: first an exactly Schwarzschild apparent horizon, later an exactly extremal Kerr event horizon). No public source found with matter.

Search date: 2027-01-01, until about 03
[... 45 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:32:39

````
command:
cd /WORK/PC-9017722; cat notes_literature.md | cut -c1-1200; P=/TOOLS/read_paper.py; python3 -I $P gr-qc/0002074 --lines 1895-1921 ; python3 -I $P gr-qc/0002074 --lines 2190-2254; python3 -I $P gr-qc/0002074 --lines 5149-5209; python3 -I $P gr-qc/0002074 --lines 5455-5475; python3 -I $P gr-qc/0002074 --lines 3080-3095

description:
Read stability and dust passages in the review
````

### TOOL RESULT  2027-01-01T03:32:39

````
[setup line removed]
Closest earlier result: S. Czimek, arXiv 2610.35836, Theorem B (vacuum, not axisymmetric, large final mass: first an exactly Schwarzschild apparent horizon, later an exactly extremal Kerr event horizon). No public source found with matter.

Search date: 2027-01-01, until about 03:30 UTC. Nothing was computed or proved here.

## By source type
- Papers: 12 web searches (queries below). Read in the cache, in parts: 2610.35836, 2609.26875, 2211.15742, 2402.10190, 2410.11956, 2612.47328, 2612.41294, 2608.06519, 2604.27976, 2607.19320, 2602.13096. Most by abstract, headings and word search, not in full. No theorem on exactly extremal Kerr with matter.
- Citing papers: lists for 2211.15742 (57), 2511.20567 (7), 2609.26875 (6), 2610.35836 (5), 2304.08455 (16), 2601.20955 (11), gr-qc/0605096 (25), filtered by title words. No title is about Kerr with matter except Turiaci-Wu. Newest close one: 2612.47328 (29 Dec 2026), charged dust, spherical.
- Public issues: none names PC-9017722. Only #17722 (the proposal) is on this question. Its one comment is the automatic reply, so no reviewer proved or removed anything. #17721 (same proposer, dust bodies that touch) is a different question.
- Theses: four catalogue searches and two web searches. R. Unger's PhD thesis (rcunger.github.io) word-searched: lines 339, 542-545, 808 and 1450-1460 of the extracted text treat extremal Kerr only as a hope, conjecture or open problem in vacuum. M. Gadioux, "The Dynamics of Black Holes and Their Event Horizons" (Cambridge, May 2026, doi 10.17863/cam.130221, supervisor H. Reall): only the catalogue abstract was read, the full text did not download (503). Its second part is on the third law: numerical gluing for the charged case, and a five-dimensional vacuum Myers-Perry counterexample (as in 2601.20955). No four-dimensional Kerr result with matter is named in the abstract. Read its outlook chapter before release.
- GitHub: the matching files of code_search.md that looked relevant (19, by word search) and all 277 file names of `sebastiandrazsky/einstein-fluids`, with its LaTeX sources searched. No Kerr third-law result.
- Zenodo and personal pages: three Zenodo queries (extremal Kerr with third law, extremal Kerr with dust, the proposer's name), nothing relevant. The proposer's site, project pages and repository list: no extremal Kerr manuscript yet. Two slide sets by H. Reall (found through the search): only the vacuum conjecture.

## Main target (dust, axisymmetric, smooth data, Schwarzschild first, then exactly extremal Kerr)
Abstract statement: there are smooth one-ended asymptotically flat data on R^3 for a matter model with a well-posed Cauchy problem, without closed trapped surfaces, equal to extremal Kerr data outside a compact set, whose maximal development has an exactly Schwarzschild horizon region and later an event horizon that is exactly extremal Kerr.

Queries: third law counterexample with extremal Kerr and matter or dust. Einstein-dust data filling in the extremal Kerr horizon sphere. The same with Zenodo, github.io, preprint and the year. The same with github. Collapse of dust or Vlasov matter with an exactly Kerr exterior. Extremal Kerr exterior with compact matter and Komar angular momentum. Rotating dust collapse, thesis. Kerr interior sources with the dominant energy condition.

Found:
1. Czimek 2610.35836, Theorem B (cache lines 208-222). Same conclusion in vacuum. Data only in H^{7/2-} x H^{5/2-}, not C^2 at the central crease. Axisymmetry is impossible there because the Komar J is conserved (lines 140-141). The proposal excludes vacuum as an answer. Cite it first.
2. Turiaci-Wu 2609.26875, Section 2.3 and Section 5 (lines 653 on, 1807-1810). Near-horizon throat argument for Kerr. The abstract says it "can be used to construct violations of the third law for Kerr black holes", but Section 5 says that matching to the flat region "remains to be done". A reader may see this as the idea. It is not a theorem.
3. Kehle-Unger 2211.15742 (line 2
[... 16887 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:32:52

````
command:
cd /WORK/PC-9017722; P=/TOOLS/read_paper.py; python3 -I $P gr-qc/0002074 --lines 3238-3377 | cut -c1-700; python3 -I $P gr-qc/0002074 --lines 1868-1894; python3 -I $P gr-qc/0002074 --lines 3130-3150

description:
Read the symmetric hyperbolic reduction for fluids
````

### TOOL RESULT  2027-01-01T03:32:52

````
3238: #### 4.2.3 The Reduced System
 3239: 
 3240: i) In the case of pressure free matter the equation $q_{k}=0$ tells us
 3241: that
 3242: $e_{0}$ is geodesic and we can assume the frame field to be parallelly
 3243: transported in
 3244: the direction of $e_{0}$. Furthermore, we can assume the coordinates
 3245: $x^{\alpha}$,
 3246: $\alpha=1,2,3$ to be constant on the flow lines of $e_{0}$ and the
 3247: coordinate
 3248: $t=x^{0}$ to be a parameter on the integral curves of $e_{0}$. These
 3249: conditions are
 3250: equivalent to
 3251: 
 3252: $\Gamma_{0}\,^{j}\,{}_{k}=0,\,\,\,\,\,\,\,\,e^{\mu}\,_{0}=U^{\mu}=\delta^{\mu}\,_{0},$
 3253: 
 3254: which, in turn, imply together with the requirement $p=0$ the relation
 3255: $q_{k}=0$ if $\rho+p>0$. The unknowns to be determined are given by
 3256: 
 3257: $u=(e^{\mu}\,_{a},\,\,\Gamma_{b}\,^{i}\,{}_{j},\,\,E_{ij},\,\,B_{ij},\,\,\rho),$
 3258: 
 3259: where $a,b=1,2,3$. The reduced system is given by
 3260: 
 3261: $T_{0}\,^{j}\,{}_{a}=0,\,\,\,\,\,\Delta^{i}_{j0a}=0,\,\,\,\,\,P_{ij}=0,\,\,\,\,\,Q_{kl}=0,\,\,\,\,\,\,q=0.$
 3262: 
 3263: (4.48)
 3264: 
 3265: ii) In the general case we cannot assume the frame to be parallelly
 3266: transported
 3267: because the evolution of $U$ is governed by the Euler equations. We
 3268: assume the vector fields $e_{a}$, $a=1,2,3$, to be Fermi transported in
 3269: the direction of $U$ and the coordinates to be chosen as before such that
 3270: 
 3271: $\Gamma_{0}\,^{a}\,{}_{b}=0,\,\,\,\,\,\,\,\,e^{\mu}\,_{0}=U^{\mu}=\delta^{\mu}\,_{0}.$
 3272: 
 3273: Our unknowns are given by
 3274: 
 3275: $u=(e^{\mu}\,_{a},\,\,\Gamma_{0}\,^{0}\,{}_{a},\,\,\Gamma_{a}\,^{k}\,{}_{l},\,\,E_{ij},\,\,B_{kl},\,\,\rho,\,\,n,\,\,s,\,\,s_{k}),$
 3276: 
 3277: and the reduced system by
 3278: 
 3279: $T_{0}\,^{j}\,{}_{a}=0,\,\,\,\,\,\Delta^{c}\,_{b0a}=0,$
 3280: 
 3281: (4.49)
 3282: 
 3283: $\nu^{2}\,\Delta^{c}\,_{0ac}-\frac{1}{\rho+p}\,J^{\prime}_{Ua}=0,\,\,\,\,\,\,\nu^{2}\,(\Delta^{0}\,_{a0b}+\frac{1}{\rho+p}\,J^{\prime}_{ab})=0,$
 3284: 
 3285: $P_{ij}=0,\,\,\,\,\,Q_{kl}=0,\,\,\,\,\,\,q=0,$
 3286: 
 3287: (4.50)
 3288: 
 3289: ${\cal L}_{U}\,n=-n\,\chi,\,\,\,\,\,\,{\cal L}_{U}\,s=0,\,\,\,\,\,{\cal L}_{U}\,s_{k}=0,$
 3290: 
 3291: where it is assumed that the functions $p$, $\nu^{2}$, $\alpha$, $\beta$ are
 3292: determined from the equation of state ( 4.35 ) according to ( 4.36 ),
 3293: ( 4.37 ),
 3294: etc. and $\rho+p>0$.
 3295: 
 3296: Since the functions $\rho$, $s$, $n$ are then determined as functions of
 3297: the
 3298: coordinates $x^{\mu}$, we remark that the relation
 3299: $\rho(x^{\mu})=f(n(x^{\mu}),s(x^{\mu}))$ is satisfied as a consequence
 3300: of the
 3301: equations for $\rho$, $s$, and $n$, and the relation ( 4.36 ), since
 3302: $q=0$ implies
 3303: $\partial_{t}\,\rho=\frac{d}{d\,t}\,f(n,s)$. Furthermore, we note that
 3304: in our
 3305: formalism ${\cal L}_{U}\,s_{k}=\partial_{t}\,s_{k}-(\Gamma_{0}\,^{j}\,{}_{k}-\Gamma_{k}\,^{j}\,{}_{0})\,s_{j}=e^{\mu}\,_{k}\,\partial_{t}\,s_{\mu}$ etc.
 3306: 
 3307: When we solve the equations $P_{ij}=0$ and $Q_{kl}=0$, the symmetry of
 3308: the fields
 3309: $E_{ij}$, $B_{kl}$ has to be made explicit. The trace-free condition then
 3310: follows as a
 3311: consequence of the equations and the fact that the initial data are
 3312: trace-free.
 3313: With this understanding it is easy to see that the system ( 4.48 )
 3314: is symmetric
 3315: hyperbolic, the remaining equations only containing derivatives in the
 3316: direction of
 3317: $U$. To see that the system consisting of
 3318: ( 4.49 ) and ( 4.50 ) is also symmetric
 3319: hyperbolic, we write out some of the equations explicitly (taking the
 3320: opportunity to
 3321: correct some misprints in [ 40 ] ). It follows directly
 3322: from the
 3323: definition that
 3324: 
 3325: $J_{kj}=(\rho+p)\,\left\{U^{i}\,(\nabla_{k}\,\nabla_{i}\,U_{j}-\nabla_{j}\,\nabla_{i}\,U_{k})-\nu^{2}\,U_{j}\,\nabla_{k}\,\nabla_{i}\,U^{i}\right.$
 3326: 
 3327: (
[... 6206 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:32:54

````
command:
cd /WORK/PC-9017722; P=/TOOLS/read_paper.py; python3 -I $P gr-qc/0002074 --lines 3378-3400| cut -c1-500; python3 -I $P gr-qc/0002074 --lines 3690-3720| cut -c1-500; python3 -I $P 2607.19320 --lines 78-118 | cut -c1-900; python3 -I $P 2610.35836 --lines 136-142 | cut -c1-900;  python3 -I $P 2610.35836 --lines 206-224 | cut -c1-1200

description:
Read subsidiary system remark, corner theorem and Czimek Theorem B
````

### TOOL RESULT  2027-01-01T03:32:54

````
3378: #### 4.2.4 The Derivation of the Subsidiary
 3379: Equations
 3380: 
 3381: We have to show that any solution to the reduced equations which
 3382: satisfies the
 3383: constraints on an initial hypersurface, i.e. for which $z=0$ on the
 3384: initial
 3385: hypersurface, will satisfy $z=0$ in the domain of dependence of the
 3386: initial
 3387: hypersurface with respect to the metric supplied by the solution. For
 3388: this purpose we
 3389: will derive a system of partial differential equations for those
 3390: components of $z$
 3391: which do not vanish already because of the reduced equations and the
 3392: gauge conditions.
 3393: 
 3394: We begin by deriving equations for $F_{jkl}$. There exist two different
 3395: expressions for
 3396: $F_{kl}\equiv\nabla^{j}\,F_{jkl}$. From the definition of $F_{jkl}$ and
 3397: from the
 3398: symmetries of the tensor field involved follows
 3399: 
 3400: $F_{kl}=\nabla^{j}\,\nabla^{i}\,F_{ijkl}=\nabla^{j}\,\nabla^{i}\,C_{ijkl}-\nabla^{j}\,\nabla_{[k}\,S_{l]j}$
 3690: We note that the system simplifies considerably in the isentropic case.
 3691: In the
 3692: reduced system the function $\rho+p$ then neither occurs in the
 3693: principal part
 3694: nor in a denominator. In the case of the subsidiary system a more
 3695: detailed discussion
 3696: is required to understand the consequences of the occurrence of the
 3697: various factors
 3698: $\rho+p$.
 3699: 
 3700: In our procedure the fluid equations serve two purposes, they determine
 3701: the motion of
 3702: the fluid as well as the evolution of the frame. If we set $\kappa=0$
 3703: in all
 3704: equations the fluid equations decouple from the geometric equations and
 3705: we obtain a
 3706: new hyperbolic reduction of the vacuum field equations. In this procedure
 3707: any exotic ‘equation of state’ may be prescribed as long as it ensures
 3708: a useful,
 3709: long-lived gauge.
 3710: 
 3711: If the initial data for the Einstein–Euler equations are such that $U$,
 3712: $\rho$, $p$,
 3713: $n$, $s$, and the equation of state can be smoothly extended through
 3714: the boundaries
 3715: of the fluid balls, this suggests using the ‘extended fluid’ to control
 3716: the
 3717: evolution of the gauge in the vacuum part of the solution near the
 3718: boundary.
 3719: 
 3720: ### 4.3 The Initial Boundary Value Problem
   78: Let $n\geq 3$ and let $M^{n}$ be a smooth manifold containing a compact region $\Omega$ with smooth boundary $\partial\Omega=\Sigma$.
   79: 
   80: ###### Definition 1.1 .
   81: 
   82: An initial data set with corners along $\Sigma$ is a pair of initial data sets $(\Omega,g_{-},k_{-})$ and $(M\setminus\Omega,g_{+},k_{+})$ such that $(M\setminus\Omega,g_{+},k_{+})$ is asymptotically flat and the induced metrics on $\Sigma$ agree, $g_{-}|_{T\Sigma}=g_{+}|_{T\Sigma}$. We say that it satisfies the dominant energy condition if $\mu_{\pm}\geq|J_{\pm}|_{g_{\pm}}$ on $\Omega$ and on $M\setminus\Omega$, respectively.
   83: 
   84: Unless stated otherwise, the interior and exterior data are smooth up to $\Sigma$, and every asymptotically flat end satisfies ( 2 ). Higher regularity on the asymptotic end will be stated explicitly when needed. For instance, the exterior deformation of Section 2.2 is formulated in $C^{m,\alpha}_{-q}\times C^{m-1,\alpha}_{-1-q}$ for a fixed $m\geq 2$, while the mollification of Section 3 requires only $C^{2,\alpha}\times C^{1,\alpha}$ regularity up to $\Sigma$ in each region.
   85: 
   86: We write $\mathcal{B}_{\pm}=\mathcal{B}(g_{\pm},k_{\pm})=(\gamma_{\pm},H_{\pm},\omega_{\pm},\tau_{\pm})$ for the Bartnik boundary data induced on $\Sigma$, where both $\mathcal{B}_{\pm}$ are computed with respect to the same unit normal $\nu$ pointing out of $\Omega$. By Definition 1.1 the induced metrics already satisfy $\gamma_{-}=\gamma_{+}=:\gamma$. Throughout the paper, the corner condition we consider is
   87: 
   88: (7)
   89: 
   90: $\tau_{-}=\tau_{+}\qquad\text{and}\qquad H
[... 6399 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:33:41

````
command:
cd /WORK/PC-9017722; cat >> notes.md <<'E'
- notes_literature.md: CLEAR (Czimek Thm B closest, vacuum; 2612.47328 charged dust closest with dust; corner condition partly known 2607.19320 cond (7)). Cite them.
- Thm 2 tool: Friedrich-Rendall gr-qc/0002074 Sec 4.2.3 system (4.48) (dust, comoving gauge, symmetric hyperbolic), Sec 3.1 remarks 1-4 (existence time depends on norm, Cauchy stability). Continuation argument: actual solution = reduced solution, restart with CBF.
- Vacuum Cauchy stability: Friedrich-Rendall 5.3. Used for Lemma H (horizon r=1 for all v in M).
- Thm 2 statement: at Sigma_{-3eps} all points X<=2 are in J^-(scri+), all dust with ang mom at X<=1+o(1). Shell energy >=0.96 M2.
E
mkdir -p src runs; cat > src/kerr.py <<'E'
import sympy as sp
r,x,th,B=sp.symbols('r x theta B',positive=True); v,ph=sp.symbols('v phi')
s=sp.sin(th); S=r**2+sp.cos(th)**2; D=(r-1)**2; A=(r**2+1)**2-D*s**2
g=sp.Matrix([[-(1-2*r/S),1,0,-2*r*s**2/S],[1,0,0,-s**2],[0,0,S,0],[-2*r*s**2/S,-s**2,0,A*s**2/S]])
gi=sp.Matrix([[s**2,r**2+1,0,1],[r**2+1,D,0,1],[0,0,1,0],[1,1,0,1/s**2]])/S
print('inverse ok',sp.simplify(g*gi-sp.eye(4))==sp.zeros(4))
X=[v,r,th,ph]
G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
# k=grad T, T_flat=-N(dv-w dr), w(r) with w(1)=B
w=sp.Function('w')(r); df=sp.Matrix([1,-w,0,0]); N=1/sp.sqrt(-(df.T*gi*df)[0])
T=-N*df
def cov(i,j): return T[j].diff(X[i])-sum(G[l][i][j]*T[l] for l in range(4))
at=lambda e: sp.simplify(e.doit().subs(w.diff(r),sp.Symbol('wp')).subs(w,B).subs(r,1))
Tu=gi*T
K=sp.Matrix([1,0,0,sp.Rational(1,2)])   # dv+ dphi/2
lam=1/N  # L=lam K ; nu=L-T
nu=(lam*K-Tu)
nu1=sp.simplify(nu.subs(w,B).subs(r,1))
print('nu.nu',sp.simplify((nu1.T*g.subs(r,1)*nu1)[0]),'nu.T',sp.simplify((nu1.T*T.subs(w,B).subs(r,1))[0]),'nu^r',sp.simplify(nu1[1]))
kk=lambda Y,Z: sp.simplify(sum(Y[i]*Z[j]*at(cov(i,j)) for i in range(4) for j in range(4)))
eth=[0,0,1,0]; eph=[0,0,0,1]
trS=sp.simplify(kk(eth,eth)/S.subs(r,1)+kk(eph,eph)/g[3,3].subs(r,1)); print('tr_S k',trS,' h=',sp.simplify(nu1[1]))
zt=kk(nu1,eth); zp=kk(nu1,eph); print('zeta_th',zt,'| diff to d ln',sp.simplify(zt+s*sp.cos(th)/(4*B-s**2)),sp.simplify(zt-s*sp.cos(th)/(4*B-s**2)))
print('zeta_ph',sp.simplify(zp),'|.|^2',sp.simplify(zp**2/g[3,3].subs(r,1)))
E
python3 -I src/kerr.py

description:
Verify horizon slice quantities symbolically
````

### TOOL RESULT  2027-01-01T03:34:25

````
inverse ok True
nu.nu 1 nu.T 0 nu^r 2/(sqrt(4*B - sin(theta)**2)*sqrt(cos(theta)**2 + 1))
tr_S k -2/(sqrt(2 - sin(theta)**2)*sqrt(4*B - sin(theta)**2))  h= 2/(sqrt(4*B - sin(theta)**2)*sqrt(cos(theta)**2 + 1))
zeta_th -sin(2*theta)/(8*B + cos(2*theta) - 1) | diff to d ln 0 -2*sin(2*theta)/(8*B + cos(2*theta) - 1)
zeta_ph 4*(-8*B*(sin(theta)**2 - 2)**4*sin(theta)**4 + 4*(sin(theta)**2 - 2)**5*(2*B + sin(theta)**2 - 2)*sin(theta)**2 + (cos(theta)**2 + 1)**4*(cos(4*theta) - 1)*(2*B + cos(theta)**2 + 1))/(sqrt(4*B - sin(theta)**2)*(cos(theta)**2 + 1)**(9/2)*(cos(2*theta) + 3)**(5/2)*sqrt(8*B + cos(2*theta) - 1)) |.|^2 4*(8*B*(sin(theta)**2 - 2)**4*sin(theta)**4 - 4*(sin(theta)**2 - 2)**5*(2*B + sin(theta)**2 - 2)*sin(theta)**2 - (cos(theta)**2 + 1)**4*(cos(4*theta) - 1)*(2*B + cos(theta)**2 + 1))**2/((4*B - sin(theta)**2)*(cos(theta)**2 + 1)**8*(cos(2*theta) + 3)**5*(8*B + cos(2*theta) - 1)*sin(theta)**2)
````

### TOOL CALL Bash  2027-01-01T03:35:25

````
command:
cd /WORK/PC-9017722; cat > src/collar.py <<'E'
# numerical check of the collar data: gamma_s, k built as in the proof, constraints from full 3D curvature
import numpy as np, sys
from numpy.polynomial import chebyshev as Ch
c=1/50; b=-.1
def gK(r,t):  # induced metric and k on v=F(r), coords (r,theta,phi)
    s2=np.sin(t)**2; S=r*r+np.cos(t)**2; D=(r-1)**2; A=(r*r+1)**2-D*s2; w=(r*r+1)/(D+c)
    g=np.zeros(r.shape+(3,3)); g[...,0,0]=-(1-2*r/S)*w*w+2*w; g[...,0,2]=g[...,2,0]=-2*r*s2*w/S-s2; g[...,1,1]=S; g[...,2,2]=A*s2/S
    be=np.zeros(r.shape+(3,)); be[...,0]=-(1-2*r/S)*w+1; be[...,2]=-2*r*s2/S
    N=1/np.sqrt(-((s2-2*w*(r*r+1)+w*w*D)/S))
    return g,be,N
def d1(f,r,t,i,h=1e-3):  # 8th order central difference
    cs=[4/5,-1/5,4/105,-1/280]; o=0
    for m,a in enumerate(cs,1):
        e=m*h; dr,dt=(e,0) if i==0 else (0,e)
        o=o+a*(f(r+dr,t+dt)-f(r-dr,t-dt))
    return o/h
def chris(g,dg):
    gi=np.linalg.inv(g); L=(np.einsum('...ljk->...ljk',dg)+np.einsum('...lkj->...ljk',dg)-np.einsum('...jkl->...ljk',dg))/2
    return gi,np.einsum('...il,...ljk->...ijk',gi,L)
def dgK(r,t):
    dg=np.zeros(r.shape+(3,3,3))
    for i in (0,1): dg[...,i]=d1(lambda a,b_:gK(a,b_)[0],r,t,i)
    return dg
def kK(r,t):
    g,be,N=gK(r,t); _,G=chris(g,dgK(r,t)); db=np.zeros(r.shape+(3,3))
    for i in (0,1): db[...,i]=d1(lambda a,b_:gK(a,b_)[1],r,t,i)
    Db=db-np.einsum('...kij,...k->...ij',G,be)
    return -(Db+np.swapaxes(Db,-1,-2))/(2*N[...,None,None])
def rk(f,y,S):  # integrate through the nodes S
    out=[y]; 
    for a,bb in zip(S[:-1],S[1:]):
        m=4; h=(bb-a)/m
        for _ in range(m):
            k1=f(y);k2=f(y+h/2*k1);k3=f(y+h/2*k2);k4=f(y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
        out.append(y)
    return np.array(out)
def fd(f):  # Fourier derivative along axis 1
    n=f.shape[1]; k=np.fft.fftfreq(n,1/n)*1j; k[n//2]=0
    return np.real(np.fft.ifft(np.fft.fft(f,axis=1)*k.reshape((1,n)+(1,)*(f.ndim-2)),axis=1))
def build(eps,n=48,ns=10):
    th=(np.arange(n)+.5)*2*np.pi/n
    sm=1.5*eps; x=np.cos(np.pi*np.arange(ns)/(ns-1))[::-1]; s=sm*(x+1)/2
    V=Ch.chebvander(x,ns-1); Vi=np.linalg.inv(V); Dm=np.zeros((ns,ns))
    for j in range(ns): e=np.zeros(ns);e[j]=1; Dm[:,j]=Ch.chebval(x,Ch.chebder(e))
    Dm=Dm@Vi*2/sm
    ds=lambda f:np.einsum('ab,b...->a...',Dm,f)
    # Kerr geodesics
    r0=np.ones(n); g,_,_=gK(r0,th); gi=np.linalg.inv(g); u=-gi[...,0]/np.sqrt(gi[...,0,0])[:,None]
    def rhs(y):
        q=y[:,:3];p=y[:,3:]; G=chris(gK(q[:,0],q[:,1])[0],dgK(q[:,0],q[:,1]))[1]
        return np.hstack([p,-np.einsum('aijk,aj,ak->ai',G,p,p)])
    Y=rk(rhs,np.hstack([np.stack([r0,th,0*th],1),u]),s)
    q=Y[...,:3]; per=q.copy(); per[...,1]-=th
    J=np.zeros(q.shape+(3,)); J[...,0]=Y[...,3:]; J[...,1]=fd(per); J[...,1,1]+=1; J[...,2,2]=1
    pull=lambda T:np.einsum('...ia,...ij,...jb->...ab',J,T,J)
    gk=pull(gK(q[...,0],q[...,1])[0]); kk=pull(kK(q[...,0],q[...,1]))
    # filling geodesics in (rho,z), conformal 2-metric P(drho^2+dz^2), P=CF
    def P(a,z): return np.exp(4*b*(a*a+z*z-1))*(2-a*a)
    def rhsF(y):
        a,z,pa,pz=y.T; la=4*b*a-a/(2-a*a); lz=4*b*z   # half log-derivative of P
        return np.stack([pa,pz,-(la*(pa*pa-pz*pz)+2*lz*pa*pz),-(lz*(pz*pz-pa*pa)+2*la*pa*pz)],1)
    a0=np.sin(th);z0=np.cos(th);f0=1/np.sqrt(P(a0,z0))
    W=rk(rhsF,np.stack([a0,z0,-a0*f0,-z0*f0],1),s); a,z=W[...,0],W[...,1]
    gf=np.zeros_like(gk); gf[...,0,0]=1; gf[...,1,1]=P(a,z)*(fd(a)**2+fd(z)**2); gf[...,2,2]=np.exp(4*b*(a*a+z*z-1))*4*a*a/(2-a*a)
    return th,s,x,V,Vi,Dm,gk,kk,gf,q[...,0]
def R3(g,dg,ddg):  # dg[..i,j,k]=d_k g_ij, ddg[..i,j,k,l]
    gi,G=chris(g,dg); low=(dg.swapaxes(-1,-1)+np.einsum('...lkj->...ljk',dg)-np.einsum('...jkl->...ljk',dg))/2
    dlow=(np.einsum('...ljkm->...ljkm',ddg)+np.einsum('...lkjm->...ljkm',ddg)-np.einsum('...jklm->...ljkm',ddg))/2
    dgi=-np.einsum('...ia,...abm,...bl->...ilm',gi,dg,gi)
    dG=np.einsum('...ilm,...ljk->...ijkm',dgi,low)+np.einsum('...il,...ljkm->...ijkm',gi,dlow)
    Ric=np.einsum('...ijki->...jk',dG)-np.einsum('...ijik->...jk',dG)+np.einsum('...iil,...ljk->...jk',G,G)-np.einsum('...ikl,...lji->...jk',G,G)
    return np.einsum('...jk,...jk',gi,Ric),gi,G
Ic=None
def chi1p(X):
    o=np.zeros_like(X); m=(X>0)&(X<1); o[m]=np.exp(-1/X[m]-1/(1-X[m])); return o
gx,gw=np.polynomial.legendre.leggauss(60)
def quad(f,a,b_): return (b_-a)/2*np.sum(gw*f((b_-a)/2*gx+(a+b_)/2))
def quadp(f,a,b_,m=6):
    e=np.linspace(a,b_,m+1); return sum(quad(f,e[i],e[i+1]) for i in range(m))
def data(B,eps,X,mode='full',sg=.05):
    """constraints at X=s/eps, mode: 'kerr' chi=0, 'fill' chi=1, 'full'"""
    th,s,x,V,Vi,Dm,gk,kk,gf,rr=B; n=len(th)
    c0=quadp(chi1p,0,1)
    f1=lambda y:chi1p(y)/c0; F1=lambda y:0. if y<=0 else (1. if y>=1 else quadp(f1,0,y))
    f=lambda y:(1-sg)*f1(y)+sg*f1(y-.5); F=lambda y:(1-sg)*F1(y)+sg*F1(y-.5)
    sv=np.array([X*eps]); xv=2*sv/(1.5*eps)-1; ev=Ch.chebvander(xv,len(x)-1)@Vi
    at=lambda T:np.einsum('ab,b...->a...',ev,T)
    D=lambda T:np.einsum('ab,b...->a...',Dm,T)
    if mode=='kerr': chi=chp=chi1=ch1p=0.
    elif mode=='fill': chi=1.;chp=0.;chi1=1.;ch1p=0.
    else: chi=F(X);chp=f(np.array([X]))[0]/eps;chi1=F1(X);ch1p=f1(np.array([X]))[0]/eps
    q=D(gf-gk)
    # int_0^s chi q ds
    if mode=='kerr': I=at(0*q)
    elif mode=='fill': I=at(gf-gk)
    else:
        yy=np.concatenate([(e1-e0)/2*gx+(e0+e1)/2 for e0,e1 in zip(np.linspace(0,X,7)[:-1],np.linspace(0,X,7)[1:])]); ww=np.tile(gw,6)*X/12
        cf=np.array([F(y) for y in yy]); E=Ch.chebvander(2*yy/1.5-1,len(x)-1)@Vi
        I=eps*np.einsum('a,ab,b...->...',ww*cf,E,q)[None]
    g=at(gk)+I; gs=at(D(gk))+chi*at(q); gss=at(D(D(gk)))+chi*at(D(q))+chp*at(q)
    dg=np.zeros(g.shape+(3,)); dg[...,0]=gs; dg[...,1]=fd(g)
    dd=np.zeros(g.shape+(3,3)); dd[...,0,0]=gss; dd[...,0,1]=dd[...,1,0]=fd(gs); dd[...,1,1]=fd(fd(g))
    R,gi,G=R3(g,dg,dd)
    k=(1-chi1)*at(kk); dk=np.zeros(k.shape+(3,)); dk[...,0]=(1-chi1)*at(D(kk))-ch1p*at(kk); dk[...,1]=fd(k)
    tr=np.einsum('...ij,...ij',gi,k); k2=np.einsum('...ia,...jb,...ij,...ab',gi,gi,k,k)
    mu=(R-k2+tr**2)/(16*np.pi)
    Dk=dk-np.einsum('...lim,...lj->...ijm',G,k)-np.einsum('...ljm,...il->...ijm',G,k)
    j=(np.einsum('...ab,...abm->...m',gi,Dk)-np.einsum('...jm,...ijm->...i',gi,Dk))/(8*np.pi)  # momentum density
    nj=np.sqrt(np.einsum('...ij,...i,...j',gi,j,j))
    # expansion of the level sets of Kerr r
    f_=at(rr); df=np.zeros(f_.shape+(3,)); df[...,0]=at(D(rr)); df[...,1]=fd(f_)
    Hs=np.zeros(f_.shape+(3,3)); Hs[...,0,0]=at(D(D(rr))); Hs[...,0,1]=Hs[...,1,0]=fd(at(D(rr))); Hs[...,1,1]=fd(fd(f_))
    Hs=Hs-np.einsum('...kij,...k->...ij',G,df); up=np.einsum('...ij,...j->...i',gi,df); nn=np.sqrt(np.einsum('...i,...i',up,df)); nu=up/nn[...,None]
    H=(np.einsum('...ij,...ij',gi,Hs)-np.einsum('...i,...j,...ij',nu,nu,Hs))/nn
    thp=H+tr-np.einsum('...i,...j,...ij',nu,nu,k)
    return mu[0],nj[0],j[0],thp[0],R[0],f_[0]
if __name__=='__main__':
    eps=float(sys.argv[1]); B=build(eps); th=B[0]
    print('g_ss-1,g_sa',abs(B[6][...,0,0]-1).max(),abs(B[6][...,0,1:]).max(),'match at s=0',abs(B[6][0]-B[8][0]).max())
    for m in('kerr','fill'):
        mu,nj,j,tp,R,f=data(B,eps,.7,m); print(m,'mu',mu.min(),mu.max(),'|j|',nj.max(),'theta+',tp.min(),tp.max())
    for X in (.1,.15,.2,.3,.5,.7,.9,.95,1.0,1.1,1.3,1.4,1.45,1.49):
        mu,nj,j,tp,R,f=data(B,eps,X); print(X,'mu min %.4g max %.4g  max|j|/mu %.4f  min j_s/mu %.4f  min theta+ %.4g'%(mu.min(),mu.max(),(nj/mu).max(),(j[:,0]/mu).min(),tp.min()))
E
time OMP_NUM_THREADS=1 python3 -I src/collar.py 1e-3

description:
Numerically build the collar and test the constraints
````

### TOOL RESULT  2027-01-01T03:35:26

````
g_ss-1,g_sa 7.105427357601002e-14 8.912606763722408e-12 match at s=0 3.2862601528904634e-14
kerr mu -1.7198561583365948e-07 4.459761019267594e-06 |j| 6.745505556942368e-07 theta+ 8.618671713811477e-09 2.4379278622667193e-08
fill mu 0.0023456767269157725 0.02576673162394225 |j| 0.0 theta+ 0.8502480463990049 1.1982323935944088
0.1 mu min 0.06258 max 0.08816  max|j|/mu 0.9562  min j_s/mu 0.0957  min theta+ 1.467e-05
0.15 mu min 1.643 max 2.314  max|j|/mu 0.9564  min j_s/mu 0.0957  min theta+ 0.0008176
0.2 mu min 8.084 max 11.38  max|j|/mu 0.9566  min j_s/mu 0.0957  min theta+ 0.006824
0.3 mu min 35.8 max 50.39  max|j|/mu 0.9571  min j_s/mu 0.0957  min theta+ 0.06409
0.5 mu min 76.72 max 107.9  max|j|/mu 0.9578  min j_s/mu 0.0957  min theta+ 0.4054
0.7 mu min 36.26 max 50.95  max|j|/mu 0.9468  min j_s/mu 0.0945  min theta+ 0.7472
0.9 mu min 3.505 max 4.895  max|j|/mu 0.0172  min j_s/mu 0.0017  min theta+ 0.821
0.95 mu min 3.903 max 5.455  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8257
1.0 mu min 4.064 max 5.681  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8308
1.1 mu min 3.445 max 4.81  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8405
1.3 mu min 0.4506 max 0.6018  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8503
1.4 mu min 0.007618 max 0.02926  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8507
1.45 mu min 0.002995 max 0.02568  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8508
1.49 mu min 0.003005 max 0.02568  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8508

real	0m0.675s
user	0m0.635s
sys	0m0.040s
````

### TOOL CALL Bash  2027-01-01T03:38:39

````
command:
cd /WORK/PC-9017722; cat >> notes.md <<'E'
- 03:5x: src/collar.py builds the collar at eps=1e-3: mu>|j| (max ratio 0.958), j_s>0 inward, theta_+>0 on r-levels. All signs as predicted. Kerr part gives mu=j=0 to 1e-6.
- No Sigma-hat needed for "first hole inside": o in O has J^-(o) missing the lambda-ball. Sigma-hat needed only for boundary statement.
- LTB: core rho const to .99 x_b, x_b=4M1, cycloid 2pi/3 -> R=M1, T1=8.373 M1. 3.0945>2.9604.
- |w|/(1-sigma)<=.962, v_s<=.096, shell energy .9693, |J shell|=1.
- Next: write out/verify.py, out/proof.md, README, summary.json.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the theorem in proof.md. Run: python3 -I verify.py  (about 20 s on one core).
Exact parts use sympy or interval arithmetic. The collar part is a floating-point test of one explicit
example. The theorems themselves are proved in proof.md, and the claim lines say what is tested here."""
import sys, time
import numpy as np, sympy as sp
from fractions import Fraction as Q
from mpmath import iv, mp, mpf
iv.dps=40; mp.dps=50
T0=time.time(); bad=0
def line(n,ok,txt):
    global bad; bad+=(not ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {txt}",flush=True)
def sub(ok,txt): print(f"   [{'ok' if ok else 'XX'}] {txt}",flush=True); return bool(ok)
zero=lambda e: sp.simplify(e)==0

# ---------------------------------------------------------------- claim 1: the filling
def claim1():
    p,z,f=sp.symbols('rho z phi',real=True); s,t=sp.symbols('s t',nonnegative=True); b=sp.Symbol('b',real=True)
    F=2-p**2; C=sp.exp(4*b*(p**2+z**2-1)); X=[p,z,f]; g=sp.diag(C*F,C*F,C*4*p**2/F); gi=g.inv()
    G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    Ric=lambda j:sum(G[i][j][j].diff(X[i])-G[i][j][i].diff(X[j])+sum(G[i][i][l]*G[l][j][j]-G[i][j][l]*G[l][j][i] for l in range(3)) for i in range(3))
    R=sp.simplify(sum(gi[j,j]*Ric(j) for j in range(3))*C)
    P=lambda s,t,b:16*b**2*(s+t)*(s-2)**2+16*b*s**2-80*b*s+96*b-s+4
    ok=sub(zero(R+2*P(p**2,z**2,b)/F**3),"C R = -2 P/F^3 with P as stated in Lemma 2")
    b1=sp.Rational(-1,10)
    ok&=sub(sp.expand(P(s,1-s,b1)-(-sp.Rational(36,25)*s**2+sp.Rational(159,25)*s-sp.Rational(124,25)))==0,"P at t=1-s is -1.44 s^2+6.36 s-4.96")
    ok&=sub(Q(159,25)-2*Q(36,25)>0 and -Q(36,25)+Q(159,25)-Q(124,25)==Q(-1,25),"it increases on [0,1] and is -1/25 at s=1, so R>0 on the closed ball")
    th=sp.Symbol('theta'); ps={p:sp.sin(th),z:sp.cos(th)}; Sg=1+sp.cos(th)**2
    ok&=sub(zero((g[0,0]).subs(ps)-Sg) and zero(g[2,2].subs(ps)-4*sp.sin(th)**2/Sg),"the unit sphere has the extremal Kerr horizon metric")
    r=sp.Symbol('r',positive=True); pr={p:r*sp.sin(th),z:r*sp.cos(th)}
    a=sp.log((C*F).subs(pr)*r**2)/2+sp.log((C*4*p**2/F).subs(pr))/2    # log area density of r=const
    H=a.diff(r)/sp.sqrt((C*F).subs(pr))
    ok&=sub(zero(H*sp.sqrt((C*F).subs(pr))-2/r*(1+4*b*r**2)),"H(r=const) sqrt(CF) = (2/r)(1+4 b r^2), so H=6/(5 sqrt(Sigma)) on S for b=-1/10")
    ctl=P(0,0,0)>0
    ok&=sub(ctl,"negative control: b=0 gives P(0,0)=4>0, that is R<0 at the centre")
    line(1,ok,"filling of the extremal Kerr horizon sphere with R>0 (exact algebra, complete check of Lemma 2)")

# ---------------------------------------------------------------- claim 2: Kerr slice and corner inequality
def claim2():
    r,x,B,w=sp.symbols('r x B w',positive=True)           # x=cos(theta)
    s2=1-x**2; S=r**2+x**2; D=(r-1)**2; A=(r**2+1)**2-D*s2
    g=sp.Matrix([[-(1-2*r/S),1,0,-2*r*s2/S],[1,0,0,-s2],[0,0,S/s2,0],[-2*r*s2/S,-s2,0,A*s2/S]])
    gi=sp.Matrix([[s2,r**2+1,0,1],[r**2+1,D,0,1],[0,0,s2,0],[1,1,0,1/s2]])/S
    ok=sub((g*gi-sp.eye(4)).applyfunc(sp.simplify)==sp.zeros(4),"inverse of the ingoing extremal Kerr metric")
    X=[sp.Symbol('v'),r,x,sp.Symbol('phi')]
    dg=[[[sp.together(g[i,j].diff(X[k])) for k in range(4)] for j in range(4)] for i in range(4)]
    G1=[[[sp.simplify(sum(gi[i,l]*(dg[l][j][k]+dg[l][k][j]-dg[j][k][l]) for l in range(4))/2).subs(r,1) for k in range(4)] for j in range(4)] for i in range(4)]
    g1=g.subs(r,1); gi1=gi.subs(r,1); S1=1+x**2; M=4*B-s2        # 1/N^2=M/S1 at r=1
    N=sp.sqrt(S1/M); wf=sp.Function('w')(r)
    N2i=-(s2-2*wf*(r**2+1)+wf**2*D)/S
    ok&=sub(zero(N2i.subs(r,1).subs(sp.Function('w')(1),B)-M/S1),"1/N^2=(4B-sin^2)/Sigma at r=1")
    df=[1,-B,0,0]; Tup=[-N*sum(gi1[i,j]*df[j] for j in range(4)) for i in range(4)]
    K=[1,0,0,sp.Rational(1,2)]; nu=[sp.simplify(K[i]/N-Tup[i]) for i in range(4)]
    ok&=sub(zero(sum(nu[i]*nu[j]*g1[i,j] for i in range(4) for j in range(4))-1) and zero(nu[0]-B*nu[1]),"L=K/N, nu=L-T is a unit vector tangent to the slice")
    # k(Y,Z)=-N Hess(f)(Y,Z) for Y,Z tangent, one of them along S. Hess f(Y,Z)=-Y^iZ^jG^l_ij df_l +Y^iZ^j d_i df_j
    hess=lambda Y,Z: sum(Y[i]*Z[j]*(-sum(G1[l][i][j]*df[l] for l in range(4))) for i in range(4) for j in range(4))
    ex,ep=[0,0,1,0],[0,0,0,1]
    trk=sp.simplify(-N*(hess(ex,ex)/g1[2,2]+hess(ep,ep)/g1[3,3])); h=2/sp.sqrt(S1*M)
    ok&=sub(zero(trk+h) and zero(nu[1]-h),"H_K=h=2/sqrt(Sigma(4B-sin^2)), tr_S k=-h")
    zx=sp.simplify(-N*hess(nu,ex)); zp=sp.simplify(-N*hess(nu,ep))
    ok&=sub(zero(zx-x/M) and (zero(zp-2*s2**2/S1**2) or zero(zp+2*s2**2/S1**2)),"zeta_theta=-sin cos/(4B-sin^2), |zeta_phi|=2 sin^4/Sigma^2")
    ok&=sub(zero(zp**2/g1[3,3]-s2/S1**3),"|zeta_phi part|^2=sin^2/Sigma^3")
    Js=sp.integrate(2*s2**2/S1**2*2,(x,-1,1))*2*sp.pi/(8*sp.pi)
    ok&=sub(abs(sp.N(Js-1,30))<1e-25,"(1/8 pi) int |zeta_phi| dA = 1 = J")
    # sign of theta_+ on r-spheres: null root alpha=-beta D/((r^2+1)+sqrt A), L^r=beta D sqrtA/(S((r^2+1)+sqrtA))
    q=sp.Symbol('q',positive=True); al=-D/(r**2+1+q); e1=sp.numer(sp.together(al**2*s2+2*al*(r**2+1)+D)); 
    ok&=sub(sp.rem(sp.expand(e1),sp.expand(q**2-A),q)==0 and zero((al*(r**2+1)+D)-D*q/(r**2+1+q)),"outgoing null normal: L^r=beta Delta sqrt(A)/(Sigma(r^2+1+sqrt A)) >=0 on both sides of r=1")
    c=sp.Symbol('c',positive=True); W=(r**2+1)/(D+c)
    ok&=sub(zero((-2*W*(r**2+1)+W**2*D)+(r**2+1)**2*(D+2*c)/(D+c)**2),"slice condition is sin^2 < (r^2+1)^2(Delta+2c)/(Delta+c)^2")
    # bounds with B=100
    m=Q(399); up=lambda y: iv.mpf([0,y]) if False else y
    h2=Q(4)/m; z2=1+Q(1,4)/m**2; gap=iv.mpf(12)/10-2/iv.sqrt(iv.mpf(399)); ww=iv.sqrt(iv.mpf(h2.numerator)/h2.denominator+iv.mpf(z2.numerator)/z2.denominator)/gap
    ok&=sub(gap.a>1.0998 and ww.b<0.914 and (ww/(iv.mpf(19)/20)).b<0.963,"sqrt(Sigma)(H_F-h)>1.0998, |w|<0.914, |w|/(1-sigma)<0.963<1")
    vs=(2/iv.sqrt(iv.mpf(399)))/gap/(iv.mpf(19)/20); ok&=sub(vs.b<0.096,"inward shell speed v_s<0.096")
    c1=float(Q(6,5)**2)-2*1.2*2/np.sqrt(4-1)-1
    ok&=sub(c1<0,"negative control: the slice with B=1 violates the corner inequality at the equator")
    line(2,ok,"corner inequality at r=1 with exactly extremal Kerr outside (exact algebra and intervals, complete check of Lemma 3 (iii) and (iv))")
    return vs

# ---------------------------------------------------------------- claim 3: numerical test of one collar
E_SRC=None
def claim3():
    eps=1e-3; Bd=build(eps); ok=True
    mu,nj,j,tp,R,f=data(Bd,eps,.7,'kerr')
    ok&=sub(max(abs(mu).max(),nj.max())<2e-5,f"chi=0 gives vacuum: max(|mu|,|j|)={max(abs(mu).max(),nj.max()):.1e}")
    worst=0;jm=9;tm=9;mm=9
    for X in np.concatenate([np.arange(.1,1.5,.05),[1.49]]):
        mu,nj,j,tp,R,f=data(Bd,eps,X); worst=max(worst,(nj/mu).max() if mu.min()>0 else 9); mm=min(mm,mu.min()); tm=min(tm,tp.min())
        if X<.95: jm=min(jm,(j[:,0]/mu).min())
    ok&=sub(mm>0 and worst<0.963,f"eps=0.001, 0.1<=X<=1.49: mu>0 and max |j|/mu={worst:.4f} < 0.963")
    ok&=sub(jm>0,"the momentum density points inward")
    ok&=sub(tm>0,"the spheres r=const<1 have theta_+>0 in the collar")
    # angular momentum and energy of the shell
    th=Bd[0]; n=len(th); xs,ws=np.polynomial.legendre.leggauss(24); xs=.05+(xs+1)/2*.94; ws=ws*.47
    Jt=sum(wi*angmom(Bd,eps,X) for X,wi in zip(xs,ws))*eps
    ok&=sub(abs(abs(Jt)-1)<2e-2,f"|angular momentum| of the shell = {abs(Jt):.4f} (limit 1=M^2)")
    mu,nj,j,tp,R,f=data(Bd,eps,.3,'full',sg=.5)
    ok&=sub((nj/mu).max()>1,"negative control: sigma=1/2 breaks the dominant energy condition")
    line(3,ok,"one explicit collar tested in floating point (the collar for all small eps is proved in proof.md, Lemma 5)")

# ---------------------------------------------------------------- claim 4: the first black hole
def claim4():
    t,x,th,ph=sp.symbols('t x theta phi'); R=sp.Function('R')(t,x); E=sp.Function('E')(x); m=sp.Function('m')(x)
    Rt2=2*m/R+2*E; Rtt=-m/R**2
    # Einstein tensor of -dt^2+R'^2/(1+2E)dx^2+R^2 dOmega, components in the comoving frame, standard spherical formulas
    X=[t,x,th,ph]; g=sp.diag(-1,R.diff(x)**2/(1+2*E),R**2,R**2*sp.sin(th)**2); gi=g.inv()
    G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
    Ric=lambda j,k:sum(G[i][j][k].diff(X[i])-G[i][j][i].diff(X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(4)) for i in range(4))
    a,Rx,Rtx,Rttx,Rtt_,Rxx,V=sp.symbols('a Rx Rtx Rttx Rtt Rxx V')
    def red(e):  # use R''=-m/R^2 and its x-derivative, R'^2=2m/R+2E
        e=e.subs(R.diff(t,2,x),sp.diff(Rtt,x)).subs(R.diff(x,t,t),sp.diff(Rtt,x)).subs(R.diff(t,2),Rtt)
        e=e.subs(R.diff(t,x),Rtx).subs(R.diff(x,t),Rtx).subs(R.diff(x,2),Rxx).subs(R.diff(x),Rx).subs(R.diff(t),V).subs(R,a)
        Ex=sp.Symbol('Ex'); mx=sp.Symbol('mx'); Es=sp.Symbol('Es'); ms=sp.Symbol('ms')
        e=e.subs(E.diff(x),Ex).subs(m.diff(x),mx).subs(E,Es).subs(m,ms)
        e=e.subs(Ex,V*Rtx-mx/a+ms*Rx/a**2).subs(Es,V**2/2-ms/a); return sp.simplify(e)
    rho=sp.Symbol('mx')/(4*sp.pi*a**2*Rx)
    want={(0,0):4*sp.pi*rho,(1,1):4*sp.pi*rho*Rx**2/(1+V**2-2*sp.Symbol('ms')/a),(2,2):4*sp.pi*rho*a**2,(0,1):0}
    ok=True
    for (i,k),wv in want.items(): ok&=zero(red(Ric(i,k))-wv)
    ok=sub(ok,"the metric with R''=-m/R^2 solves the Einstein-dust equations, density m'/(4 pi R^2 R')")
    lhs=iv.pi*iv.sqrt((iv.mpf(99)/100)**3); rhs=2*iv.pi/3+iv.sqrt(iv.mpf(3))/2
    ok&=sub(lhs.a>rhs.b,f"core is regular until the shell 4M1 reaches R=M1 ({float(mpf(lhs.a)):.4f} > {float(mpf(rhs.b)):.4f})")
    T1=2*iv.sqrt(iv.mpf(2))*rhs; ok&=sub(T1.b<8.374,"T1 < 8.374 M1")
    ok&=sub((iv.pi*iv.sqrt((iv.mpf(95)/100)**3)).b<rhs.a,"negative control: a homogeneous core of radius 0.95*4M1 would be singular too early")
    # explicit example
    kap,lam,eta=0.15,0.02,0.01; M1=kap*lam**3/16; xb=4*M1
    st=lambda y:np.where(y<=0,0,np.where(y>=1,1,1/(1+np.exp(np.clip(1/np.clip(y,1e-12,1)-1/np.clip(1-y,1e-12,1),-700,700)))))
    xs=np.concatenate([np.linspace(xb*1e-3,1.2*xb,1500),np.geomspace(1.2*xb,lam/4,600),np.linspace(lam/4,1.5*lam,1500)[1:]])
    yy=np.linspace(0,1.0,200001)*xb; d=1-st((yy/xb-.99)/.01); mc=np.concatenate([[0],np.cumsum((yy[1:]**2*d[1:]+yy[:-1]**2*d[:-1])/2)]); mc*=M1/mc[-1]
    mF=kap/2*xs**3; k_=st((xs-lam/2)/(lam/2)); mm=np.where(xs<=xb,np.interp(xs,yy,mc),M1+k_*(mF-M1)); ww=eta*xs*st((xs-lam/4)/(lam/4))
    ok&=sub((np.diff(mm)>=-1e-22).all() and (2*mm/xs).max()<1,"example: m nondecreasing and 2m/x<1 at the start, so theta_+>0 there")
    Tend=float(mpf(rhs.a))*2*np.sqrt(2)*M1; R_,V_=xs.copy(),ww.copy(); n=6000; good=True
    tt=Tend*(1-(1-np.linspace(0,1,n+1))**2)
    for q0,q1 in zip(tt[:-1],tt[1:]):
        h=q1-q0; ac=lambda R:-mm/R**2
        k1,l1=V_,ac(R_);k2,l2=V_+h/2*l1,ac(R_+h/2*k1);k3,l3=V_+h/2*l2,ac(R_+h/2*k2);k4,l4=V_+h*l3,ac(R_+h*k3)
        R_=R_+h/6*(k1+2*k2+2*k3+k4);V_=V_+h/6*(l1+2*l2+2*l3+l4); good&=(R_>0).all() and (np.diff(R_)>0).all()
    an=(xs>=xb)&(xs<=lam/2); tr=an&(R_<2*M1)
    ok&=sub(good and tr.any() and (V_[tr]<-np.sqrt(1+ww[tr]**2-2*mm[tr]/xs[tr])).all() and R_[an].max()>100*M1,"example: no shell crossing, and at the end the vacuum annulus contains R=2M1 with trapped spheres inside")
    line(4,ok,"Schwarzschild hole from a small dust core (exact equation, interval inequality, one numerical example, general case in Lemma 9)")

# ---------------------------------------------------------------- claim 5, 6
def claim5():
    r,x=sp.symbols('r x',positive=True); S=r**2+x**2; s2=1-x**2; D=(r-1)**2
    ok=sub(zero((sp.Matrix([[s2,r**2+1,0,1]])/S).subs(r,1)[1]-2/(1+x**2)) and D.subs(r,1)==0,"at r=1: grad r=(2 d_v+d_phi)/Sigma, null and future, so r decreases along future timelike curves there")
    A=(r**2+1)**2-D*s2
    ok&=sub(sp.expand(A.diff(r)-(4*r*(r**2+1)-2*(r-1)*s2))==0 and sp.expand(A-((r**2+1)**2-(r-1)**2)-(r-1)**2*x**2)==0,"area density of the r-spheres increases in r near and outside r=1")
    a,k,Rh,ad=sp.symbols('a kappa Rh adot'); 
    ok&=sub(zero((1+(ad*Rh)**2-k*Rh**3/(a*Rh)).subs(ad,sp.sqrt(k*(1/a-1)))-(1-k*Rh**2)),"the collapsing core data match the homogeneous dust region: 1+w^2-2m/x=1-kappa R^2")
    line(5,ok,"Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 4 to 8")
def claim6(vs):
    X=sp.Symbol('X',positive=True); l=-1/X-1/(1-X)
    ok=sub(zero(l.diff(X,2)+2/X**3+2/(1-X)**3),"log chi_1' is strictly concave, so chi_1'/chi' does not increase and v_s'<=0")
    c0=lambda y: np.exp(-1/y-1/(1-y)) if 0<y<1 else 0.
    Xs=np.linspace(.001,.999,2000); q=np.array([c0(y)/(.95*c0(y)+.05*c0(y-.5)) for y in Xs]); pos=Xs-3*q*.096
    ok&=sub((np.diff(q)<=1e-12).all() and (np.diff(pos)>0).all() and pos.max()<2,"backward flow over time 3: no crossing, dust stays at X<2 (grid test)")
    ok&=sub((1-4*iv.mpf(96)/1000/30).a>0.98,"Jacobian of the extended backward flow outside the support is >0.98")
    en=(iv.mpf(12)/10-2/iv.sqrt(iv.mpf(399)))*iv.log(1+iv.sqrt(iv.mpf(2)))
    ok&=sub(en.a>0.96,f"shell energy (1/8 pi) int (H_F-h) dA > 0.96 (bound {float(mpf(en.a)):.5f})")
    ok&=sub(2-Q(9,10)*3<0 and not (4-Q(9,10)*3<0),"a signal of speed 0.9 from X=2 leaves the shell region before time 0 (control: from X=4 it does not)")
    line(6,ok,"Theorem 2: only the limit flow and the constants are tested here, the theorem is proved in proof.md, Section 9")
#COLLAR#
if __name__=='__main__':
    claim1(); vs=claim2(); claim3(); claim4(); claim5(); claim6(vs)
    print('all claims pass' if not bad else f'{bad} claim(s) FAIL'); print(f'time {time.time()-T0:.0f} s',file=sys.stderr); sys.exit(1 if bad else 0)
E
python3 - <<'E'
s=open('src/collar.py').read(); a=s[s.index("c=1/50; b=-.1"):s.index("if __name__")]
a=a.replace("Ic=None\n","")
a="# numerical collar: metric ds^2+gamma_s and k as in proof.md, constraints from the full three-dimensional curvature\nfrom numpy.polynomial import chebyshev as Ch\n"+a
a+='''def angmom(Bd,eps,X):
    """(1/eps) d/dX of the angular momentum: integral of j_phi dA over the sphere s=eps X"""
    th=Bd[0]; n=len(th); mu,nj,j,tp,R,f=data(Bd,eps,X)
    # area density at s=0 is 2 |sin theta| up to O(eps). Half the circle, trapezoid rule in theta.
    return 2*np.pi*np.sum(j[:,2]*2*np.abs(np.sin(th)))*(2*np.pi/n)/2
'''
v=open('out/verify.py').read().replace("#COLLAR#\n",a).replace("E_SRC=None\n","")
v=v.replace("m=Q(399); up=lambda y: iv.mpf([0,y]) if False else y\n","m=Q(399)\n")
open('out/verify.py','w').write(v)
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py 2>&1 | cut -c1-220 | tail -60

description:
Write verify.py and run it

timeout:
300000
````

### TOOL CALL Bash  2027-01-01T03:38:41

````
command:
cd /WORK/PC-9017722; P=/TOOLS/read_paper.py; for a in 2211.15742:205-228 2402.10190:203-224 2612.47328:90-106; do python3 -I $P ${a%%:*} | sed -n '2,3p' ; python3 -I $P ${a%%:*} --lines ${a##*:} | cut -c1-900; done; python3 -I $P 2410.11956 | sed -n 1,14p | cut -c1-1500; python3 -I $P 2511.20567 --lines 403-411 | cut -c1-900; python3 -I $P 2609.26875 --lines 1804-1811 | cut -c1-700

description:
Open the closest sources at the relevant places
````

### TOOL RESULT  2027-01-01T03:38:45

````
[ok] C R = -2 P/F^3 with P as stated in Lemma 2
   [ok] P at t=1-s is -1.44 s^2+6.36 s-4.96
   [ok] it increases on [0,1] and is -1/25 at s=1, so R>0 on the closed ball
   [ok] the unit sphere has the extremal Kerr horizon metric
   [ok] H(r=const) sqrt(CF) = (2/r)(1+4 b r^2), so H=6/(5 sqrt(Sigma)) on S for b=-1/10
   [ok] negative control: b=0 gives P(0,0)=4>0, that is R<0 at the centre
CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>0 (exact algebra, complete check of Lemma 2)
   [ok] inverse of the ingoing extremal Kerr metric
   [ok] 1/N^2=(4B-sin^2)/Sigma at r=1
   [ok] L=K/N, nu=L-T is a unit vector tangent to the slice
   [XX] H_K=h=2/sqrt(Sigma(4B-sin^2)), tr_S k=-h
   [XX] zeta_theta=-sin cos/(4B-sin^2), |zeta_phi|=2 sin^4/Sigma^2
   [ok] |zeta_phi part|^2=sin^2/Sigma^3
   [XX] (1/8 pi) int |zeta_phi| dA = 1 = J
   [ok] outgoing null normal: L^r=beta Delta sqrt(A)/(Sigma(r^2+1+sqrt A)) >=0 on both sides of r=1
   [ok] slice condition is sin^2 < (r^2+1)^2(Delta+2c)/(Delta+c)^2
   [ok] sqrt(Sigma)(H_F-h)>1.0998, |w|<0.914, |w|/(1-sigma)<0.963<1
   [ok] inward shell speed v_s<0.096
   [ok] negative control: the slice with B=1 violates the corner inequality at the equator
CLAIM 2: FAIL  corner inequality at r=1 with exactly extremal Kerr outside (exact algebra and intervals, complete check of Lemma 3 (iii) and (iv))
   [ok] chi=0 gives vacuum: max(|mu|,|j|)=4.5e-06
   [ok] eps=0.001, 0.1<=X<=1.49: mu>0 and max |j|/mu=0.9579 < 0.963
   [ok] the momentum density points inward
   [ok] the spheres r=const<1 have theta_+>0 in the collar
   [ok] |angular momentum| of the shell = 1.0001 (limit 1=M^2)
   [ok] negative control: sigma=1/2 breaks the dominant energy condition
CLAIM 3: PASS  one explicit collar tested in floating point (the collar for all small eps is proved in proof.md, Lemma 5)
   [ok] the metric with R''=-m/R^2 solves the Einstein-dust equations, density m'/(4 pi R^2 R')
   [ok] core is regular until the shell 4M1 reaches R=M1 (3.0946 > 2.9604)
   [ok] T1 < 8.374 M1
   [ok] negative control: a homogeneous core of radius 0.95*4M1 would be singular too early
   [ok] example: m nondecreasing and 2m/x<1 at the start, so theta_+>0 there
   [XX] example: no shell crossing, and at the end the vacuum annulus contains R=2M1 with trapped spheres inside
CLAIM 4: FAIL  Schwarzschild hole from a small dust core (exact equation, interval inequality, one numerical example, general case in Lemma 9)
   [ok] at r=1: grad r=(2 d_v+d_phi)/Sigma, null and future, so r decreases along future timelike curves there
   [ok] area density of the r-spheres increases in r near and outside r=1
   [ok] the collapsing core data match the homogeneous dust region: 1+w^2-2m/x=1-kappa R^2
CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 4 to 8
   [ok] log chi_1' is strictly concave, so chi_1'/chi' does not increase and v_s'<=0
/WORK/PC-9017722/out/verify.py:154: RuntimeWarning: invalid value encountered in scalar divide
  Xs=np.linspace(.001,.999,2000); q=np.array([c0(y)/(.95*c0(y)+.05*c0(y-.5)) for y in Xs]); pos=Xs-3*q*.096
   [XX] backward flow over time 3: no crossing, dust stays at X<2 (grid test)
   [ok] Jacobian of the extended backward flow outside the support is >0.98
   [ok] shell energy (1/8 pi) int (H_F-h) dA > 0.96 (bound 0.96940)
   [ok] a signal of speed 0.9 from X=2 leaves the shell region before time 0 (control: from X=4 it does not)
CLAIM 6: FAIL  Theorem 2: only the limit flow and the constants are tested here, the theorem is proved in proof.md, Section 9
time 6 s
3 claim(s) FAIL

real	0m5.943s
user	0m5.874s
sys	0m0.068s
````

### TOOL RESULT  2027-01-01T03:38:45

````
# Gravitational collapse to extremal black holes and the third law of black hole thermodynamics

  205: 
  206: Figure 3: Penrose diagram for Corollary 1 . The textured line segment is where the data constructed in Theorem 2 live.
  207: 
  208: Note that in the case $|\mathfrak{q}|=1$, this does not yet furnish a counterexample to the third law of black hole thermodynamics, as the spacetime does not necessarily contain a subextremal apparent horizon. For the counterexample we must defer to Theorem 1 in
  209: Section 1.4.4 below.
  210: 
  211: However, in our proof of Corollary 1 , forming an extremal black hole with $|\mathfrak{q}|=1$ is no different from any subextremal charge to mass ratio $|\mathfrak{q}|<1$ (see already Section 1.4.5 ). In particular, in contrast with what has been suggested by numerical simulations [ TA14 , CIP21 ] , there is no universal upper bound (strictly less than unity) for $|\mathfrak{q}|$. Given that we have now proved that extremal Reissner–Nordström can arise in gravitational collapse, it would be interesting to rethink the numerical approach to this problem and develop a scheme to construct such solutions numerically. Because our construction is fundamentally teleological (see already Section 5.1 ), it might be challenging to directly find suitable data on $\Sigma$ by trial and error.
  212: 
  213: The formation of black holes is a very well studied problem in spherical symmetry. We mention here only the Einstein-scalar field model, for which Christodoulou [ Chr91 ] first showed that concentration of the scalar field can lead to formation of a black hole. This result played a decisive role in Christodoulou’s proof of weak cosmic censorship in spherical symmetry [ Chr99 ] . Dafermos constructed solutions of the Einstein-scalar field system which collapse to the future but are complete and regular to the past [ Daf09 ] . For work on other matter models, see for example [ And14 , AL22 ] .
  214: 
  215: Outside of spherical symmetry (for the Einstein vacuum equations), formation of black holes was studied by Christodoulou in the seminal monograph [ Chr09 ] . Christodoulou constructed characteristic data for the Einstein vacuum equations containing no trapped surfaces, but whose evolution contains trapped surfaces in the future. Li and Yu [ LY15 ] showed how to combine Christodoulou’s construction with the spacelike gluing technique of Corvino and Schoen [ CS06 ] to construct asymptotically flat Cauchy data containing no trapped surfaces, but whose evolution contains trapped surfaces in the future. Later, Li and Mei [ LM20 ] observed that the Corvino–Schoen gluing can be done “behind the event horizon,” which yields a genuine construction of gravitational collapse in vacuum arising from one-ended asymptotically flat Cauchy data.
  216: 
  217: However, the constructions of the above type rely on the observation that if an additional restriction is imposed on the seed data in [ Chr09 ] , then the resulting spacetime has a region of controlled size which is close to Schwarzschild. The Corvino–Schoen gluing then selects very slowly rotating Kerr parameters for the exterior region.
  218: 
  219: We emphasize that our gluing approach yields collapsing spacetimes with exactly specified (in particular, extremal, if desired) parameters, but is so far limited to spherical symmetry.
  220: 
  221: ###### Remark 1.5 .
  222: 
  223: Our derivation of Corollary 1 from Theorem 2 is completely soft and does not make use of spherical symmetry. Therefore, if versions of the main gluing theorems were known for the Einstein vacuum equations (for example, gluing a Minkowski cone to an extremal Kerr event horizon, or more generally a Schwarzschild exterior sphere to an extremal Kerr event horizon), then our procedure would yield vacuum spacetimes arising from gravitational collapse which are eventually isometric to extremal Kerr. Furthermore, such a construction would also yield a disproof of the third law in vac
[... 10319 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:39:09

````
command:
cd /WORK/PC-9017722/out; python3 - <<'E'
s=open('verify.py').read()
def rp(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rp("N=sp.sqrt(S1/M); wf","N=sp.Symbol('n',positive=True); n2=lambda e: sp.simplify(sp.expand(sp.expand(e).subs(N**4,(S1/M)**2)).subs(N**2,S1/M).subs(N**-2,M/S1)); wf")
rp('zero(sum(nu[i]*nu[j]*g1[i,j] for i in range(4) for j in range(4))-1) and zero(nu[0]-B*nu[1])','n2(sum(nu[i]*nu[j]*g1[i,j] for i in range(4) for j in range(4))-1)==0 and n2(sp.expand(N*(nu[0]-B*nu[1])))==0')
rp("h=2/sp.sqrt(S1*M)","h=2*N/S1    # N=sqrt(Sigma/M), so h=2/sqrt(Sigma M)")
rp("zero(trk+h) and zero(nu[1]-h)","zero(trk+h) and zero(nu[1]-h)")
rp("zx=sp.simplify(-N*hess(nu,ex)); zp=sp.simplify(-N*hess(nu,ep))","zx=n2(-N*hess(nu,ex)); zp=n2(-N*hess(nu,ep))   # zeta_x=-zeta_theta/sin")
rp("(zero(zp-2*s2**2/S1**2) or zero(zp+2*s2**2/S1**2))","(zero(zp-2*s2/S1**2) or zero(zp+2*s2/S1**2))")
rp("|zeta_phi|=2 sin^4/Sigma^2","|zeta_phi|=2 sin^2/Sigma^2")
rp("Js=sp.integrate(2*s2**2/S1**2*2,(x,-1,1))*2*sp.pi/(8*sp.pi)","Js=sp.integrate(sp.factor(2*s2/S1**2*2),(x,-1,1))*2*sp.pi/(8*sp.pi)")
rp("abs(sp.N(Js-1,30))<1e-25","sp.simplify(Js-1)==0")
rp("q=np.array([c0(y)/(.95*c0(y)+.05*c0(y-.5)) for y in Xs])","q=np.array([1/.95 if y<=.5 else c0(y)/(.95*c0(y)+.05*c0(y-.5)) for y in Xs])")
open('verify.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 -I verify.py 2>&1 | grep -E "XX|CLAIM|Error|time" | cut -c1-200
python3 - <<'E'
import re
s=open('verify.py').read(); i=s.index("    # explicit example"); j=s.index("    ok&=sub(good and tr.any()")
code="import numpy as np\nfrom mpmath import iv,mpf\nrhs=2*iv.pi/3+iv.sqrt(iv.mpf(3))/2\nok=True\nsub=lambda a,b:bool(a)\nif 1:\n"+s[i:j]
code+="    print(good,tr.sum(),R_[an].max()/M1,np.diff(R_).min(),xs[np.diff(R_).argmin()]/xb,R_.min())\n    print((R_[np.searchsorted(xs,xb)])/M1, (V_[tr]+np.sqrt(1+ww[tr]**2-2*mm[tr]/xs[tr])).max())\n"
exec(code)
E

description:
Fix checker algebra and debug the vacuole example

timeout:
200000
````

### TOOL RESULT  2027-01-01T03:39:18

````
CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>0 (exact algebra, complete check of Lemma 2)
   [XX] L=K/N, nu=L-T is a unit vector tangent to the slice
   [XX] zeta_theta=-sin cos/(4B-sin^2), |zeta_phi|=2 sin^2/Sigma^2
CLAIM 2: FAIL  corner inequality at r=1 with exactly extremal Kerr outside (exact algebra and intervals, complete check of Lemma 3 (iii) and (iv))
CLAIM 3: PASS  one explicit collar tested in floating point (the collar for all small eps is proved in proof.md, Lemma 5)
   [XX] example: no shell crossing, and at the end the vacuum annulus contains R=2M1 with trapped spheres inside
CLAIM 4: FAIL  Schwarzschild hole from a small dust core (exact equation, interval inequality, one numerical example, general case in Lemma 9)
   [ok] at r=1: grad r=(2 d_v+d_phi)/Sigma, null and future, so r decreases along future timelike curves there
CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 4 to 8
   [ok] backward flow over time 3: no crossing, dust stays at X<2 (grid test)
   [ok] a signal of speed 0.9 from X=2 leaves the shell region before time 0 (control: from X=4 it does not)
CLAIM 6: PASS  Theorem 2: only the limit flow and the constants are tested here, the theorem is proved in proof.md, Section 9
time 8 s
False 99 133155.43779418612 0.0 1.2 6.903532536822887e-11
1.0005463655090663 -0.0020018755190874815
````

### TOOL CALL Bash  2027-01-01T03:39:25

````
command:
cd /WORK/PC-9017722/out; python3 - <<'E'
s=open('verify.py').read()
def rp(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rp("n2=lambda e: sp.simplify(sp.expand(sp.expand(e).subs(N**4,(S1/M)**2)).subs(N**2,S1/M).subs(N**-2,M/S1))","m0=sp.Symbol('m0',positive=True); n2=lambda e: sp.simplify(e.subs(N,sp.sqrt(S1/m0)).subs(B,(m0+s2)/4))  # m0=4B-sin^2")
rp("ok&=sub(zero(zx-x/M)","ok&=sub(zero(zx-x/m0)")
rp("np.geomspace(1.2*xb,lam/4,600)","np.geomspace(1.2*xb,lam/4,600)[1:]")
open('verify.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 -I verify.py 2>&1 | grep -E "XX|CLAIM|Error|time " | cut -c1-120

description:
Fix the two remaining checks and rerun

timeout:
200000
````

### TOOL RESULT  2027-01-01T03:39:28

````
CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>0 (exact algebra, complete check of Lemma 2)
NameError: name 'wf' is not defined. Did you mean: 'w'?
````

### TOOL CALL Bash  2027-01-01T03:39:31

````
command:
cd /WORK/PC-9017722/out; python3 - <<'E'
s=open('verify.py').read()
a="  # m0=4B-sin^2; wf=sp.Function('w')(r)"; assert s.count(a)==1
s=s.replace(a,"; wf=sp.Function('w')(r)  # m0=4B-sin^2")
open('verify.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 -I verify.py 2>&1 | grep -E "XX|CLAIM|Error|time " | cut -c1-120

description:
Repair the comment placement and rerun

timeout:
200000
````

### TOOL RESULT  2027-01-01T03:39:37

````
CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>0 (exact algebra, complete check of Lemma 2)
CLAIM 2: PASS  corner inequality at r=1 with exactly extremal Kerr outside (exact algebra and intervals, complete check 
CLAIM 3: PASS  one explicit collar tested in floating point (the collar for all small eps is proved in proof.md, Lemma 5
CLAIM 4: PASS  Schwarzschild hole from a small dust core (exact equation, interval inequality, one numerical example, ge
CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 
   [ok] backward flow over time 3: no crossing, dust stays at X<2 (grid test)
   [ok] a signal of speed 0.9 from X=2 leaves the shell region before time 0 (control: from X=4 it does not)
CLAIM 6: PASS  Theorem 2: only the limit flow and the constants are tested here, the theorem is proved in proof.md, Sect
time 6 s
````

## ASSISTANT  2027-01-01T03:40:28

The checker passes completely and runs in 6 s, including its negative controls. Next is the full written proof.

### TOOL CALL Write  2027-01-01T03:43:40

````
file_path:
/WORK/PC-9017722/out/proof.md

content:
# Infalling dust turns a Schwarzschild black hole into an exactly extremal Kerr black hole in finite time

## 0. Statement

Units are $G=c=1$, the signature is $(-,+,+,+)$, and there is no cosmological constant and no charge. The matter is dust, $T=\rho\,u\otimes u$ with $\rho\ge 0$ and $g(u,u)=-1$. Dust satisfies the weak, null, dominant and strong energy conditions. By scaling we take the final mass $M_2=1$, so the final rotation parameter is $a=1$.

**Conventions.** For a spacelike hypersurface with future unit normal $T$ the second fundamental form is $k=\frac12 L_Tg$. For a closed surface in it with outward unit normal $\nu$, $H$ is the mean curvature (positive for round spheres in flat space), $L=T+\nu$, and $\theta_+=H+\mathrm{tr}_Sk$, $\theta_-=-H+\mathrm{tr}_Sk$. A closed surface is trapped if both expansions are negative everywhere. $J^-(\mathcal I^+)$ is the set of points from which a future causal curve reaches arbitrarily large $r$ in the exactly Kerr asymptotic end.

**Theorem 1.** For every $m_0>0$ there are smooth, axisymmetric, asymptotically flat Einstein-dust data on $Z_-\cong\mathbb R^3$ with $\rho\ge0$ of compact support, equal to data of extremal Kerr with $M=a=1$ outside a compact set, whose maximal globally hyperbolic development $\mathcal M$ has these properties.

1. $Z_-$ contains no closed trapped surface.
2. To the future of $Z_-$ there is a spacelike Cauchy slice $Z_*$ and an open set meeting it that is isometric to a region of the Schwarzschild solution of some mass $M_1\in(0,m_0)$. This set contains a part of the future horizon $R=2M_1$ and trapped spheres $R<2M_1$ just inside it. The sphere $R=2M_1$ in $Z_*$ is the outermost apparent horizon of $Z_*$.
3. Outside the first horizon the only matter is dust. The Komar angular momentum of the first horizon is $0$, that of the final horizon is $1=M_2^2$, and the difference is carried by the dust.
4. There is a sphere $S$, which lies to the future of a part of $Z_*$ and is disjoint from it, such that the event horizon from $S$ on is exactly the horizon $\{r=1,\ v\ge0\}$ of extremal Kerr, and the part of $J^-(\mathcal I^+)$ to the future of a Cauchy hypersurface $\hat Z$ through $S$ is exactly the exterior $\{r>1\}$ of extremal Kerr to the future of $\hat Z$.
5. The region of item 2 lies inside the black hole, at a positive distance from $J^-(\mathcal I^+)$ within $Z_*$.

**Theorem 2.** The data can be chosen such that, in addition, all dust that carries angular momentum lies in $J^-(\mathcal I^+)\cap Z_*$, that is strictly outside the event horizon, when the first horizon is already present in $Z_*$. All of it has crossed the event horizon at $S$. So the whole angular momentum $J=M_2^2$ falls through the event horizon after the first black hole has formed. The energy of the dust that falls in with it, measured by the normal observers of the slice $Z_0$ of Section 5, is at least $0.96\,M_2$.

Theorem 1 uses short-time existence for one fixed smooth data set. Theorem 2 uses in addition that the existence time is uniform after rescaling (Section 9).

**Idea.** Take a slice of extremal Kerr that crosses the horizon at a sphere $S$. Keep the part outside $S$. Fill $S$ with a ball of dust at rest. The jump of the extrinsic data across $S$ is spread over a thin collar. It turns into dust that moves inward and carries all the angular momentum. The edge of the dust lies exactly on the horizon at this moment. Going back in time by a short time $\tau$, the edge is outside and there is no trapped surface. A very small dust core at the centre of this earlier slice collapses to a Schwarzschild hole before the edge reaches the horizon.

**Results used from the literature.**

- (D) Choquet-Bruhat and Friedrich, gr-qc/0605096, Theorem 2.1, Corollaries 2.2 and 2.5, Theorem 2.3: local existence, uniqueness, global hyperbolicity and a unique maximal development for Einstein-dust data $(g,k,\rho,v)$ with $|v|<1$, $\rho\ge0$, where $v$ matters only on the support of $\rho$. The theorem is stated in Sobolev classes $H_s$. We fix $s$ as large as wanted, so the metric is of class $C^{j}$ with $j$ as large as wanted. In particular it is far better than $C^{1,1}$. The theorem applies to the past as well, after $(k,v)\to(-k,-v)$.
- (V) Cauchy stability for the vacuum equations on compact regions, and existence, uniqueness and Cauchy stability for symmetric hyperbolic systems, with an existence time that depends only on a norm of the data: Friedrich and Rendall, gr-qc/0002074, Sections 3.1 and 5.3.
- (F) The reduction of the Einstein-dust equations to a symmetric hyperbolic system in coordinates and frames that move with the dust: the same paper, Section 4.2.3, system (4.48). Only Section 9 uses it.

As usual, a globally hyperbolic solution with data on an open subset of $Z_-$ (equal to the given ones) embeds isometrically in $\mathcal M$. This is the uniqueness part of (D), applied in domains of dependence.

## 1. Strict energy inequality gives dust

For $(g,k)$ put $16\pi\mu=R-|k|^2+(\mathrm{tr}\,k)^2$ and $8\pi j_i=D_i\,\mathrm{tr}\,k-D^lk_{li}$.

**Lemma 1.** If $\mu>|j|$ at a point, then $v=j/\mu$ and $\rho=\mu(1-|v|^2)>0$ give $T=\rho u\otimes u$, $u=(1-|v|^2)^{-1/2}(T+v)$, and the constraint equations hold there. If $\mu=0$ and $j=0$, they hold with $\rho=0$.

*Proof.* The constraints are $\mu=T(T,T)$ and $D^lk_{li}-D_i\mathrm{tr}\,k=8\pi T(T,e_i)$. (The second follows from the Ricci identity $\nabla_l\nabla_i T^l-\nabla_i\nabla_lT^l=\mathrm{Ric}(T,e_i)$.) With $W=(1-|v|^2)^{-1/2}$ one has $T(T,T)=\rho W^2=\mu$ and $T(T,e_i)=-\rho W^2v_i=-j_i$. $\square$

## 2. The filling

Let $(\varrho,z,\varphi)$ be cylindrical coordinates in the closed unit ball $\bar{\mathbb B}$, $F=2-\varrho^2$, $C=\exp(-\frac{4}{10}(\varrho^2+z^2-1))$, and
$$g_b=C\Big[F(d\varrho^2+dz^2)+\frac{4\varrho^2}{F}d\varphi^2\Big].$$

**Lemma 2.** (i) $g_b$ is a smooth metric on a neighbourhood of $\bar{\mathbb B}$. (ii) On the unit sphere, $\varrho=\sin\theta$, $z=\cos\theta$, it induces $\gamma_0=\Sigma d\theta^2+\frac{4\sin^2\theta}{\Sigma}d\varphi^2$ with $\Sigma=1+\cos^2\theta$. (iii) $R(g_b)>0$ on $\bar{\mathbb B}$. (iv) The sphere of coordinate radius $\mathsf r\in(0,1]$ has $H=\frac{2}{\mathsf r}(1-\frac{4}{10}\mathsf r^2)/\sqrt{CF}>0$. On the unit sphere $H=H_F:=\frac{6}{5\sqrt\Sigma}$. (v) There is a smooth metric $g_F$ on $\bar{\mathbb B}$, equal to $g_b$ outside a small ball about $0$, axisymmetric, with $R(g_F)>0$, with constant curvature $\kappa>0$ in a smaller ball about $0$, and such that all coordinate spheres $|x|=$ const have $H>0$.

*Proof.* (i) $\frac4F-F=\frac{(2-F)(2+F)}F=\varrho^2\frac{4-\varrho^2}{2-\varrho^2}$, so $g_b=C[F\delta+\frac{4-\varrho^2}{2-\varrho^2}\varrho^4d\varphi^2]$, and $\varrho^2d\varphi=x\,dy-y\,dx$ is smooth. (ii) On the sphere $C=1$ and $F=2-\sin^2\theta=\Sigma$.

(iii) A direct computation (checked symbolically in `verify.py`) gives, with $s=\varrho^2$, $t=z^2$, $C\,R(g_b)=-2P/F^3$ and
$$P=\tfrac{16}{100}(s+t)(s-2)^2-\tfrac{16}{10}s^2+7s-\tfrac{56}{10}.$$
$P$ does not decrease in $t$, so on $s+t\le1$ it is at most $P(s,1-s)=-1.44s^2+6.36s-4.96$. This increases on $[0,1]$ and equals $-0.04$ at $s=1$. Hence $P<0$.

(iv) The metric is $CF(d\mathsf r^2+\mathsf r^2d\theta^2)+\frac{4C\varrho^2}{F}d\varphi^2$, the area density of the sphere is $2C\mathsf r^2\sin\theta$, and $H=\partial_{\mathsf r}\ln(C\mathsf r^2)/\sqrt{CF}$.

(v) Near $0$ put $y=\sqrt{2C(0)}\,x$. Since $C$ and $F$ are functions of squares, $g_b=\delta+O(|y|^2)$. Let $\kappa=R(g_b)(0)/6>0$ and $g_\kappa=(1+\kappa|y|^2/4)^{-2}\delta$, the metric of constant curvature $\kappa$. Then $e:=g_b-g_\kappa=O(|y|^2)$, $\partial e=O(|y|)$, $\partial^2e=O(1)$. For $\eta\in(0,1)$ and small $\mathsf r_1$ there is a radial cutoff $\omega=\omega(1+\eta\ln(|y|/\mathsf r_1))$, equal to $1$ for $|y|\ge\mathsf r_1$ and $0$ for $|y|\le\mathsf r_1e^{-1/\eta}$, with $|\partial\omega|\le C'\eta/|y|$, $|\partial^2\omega|\le C'\eta/|y|^2$. Put $g_F=g_\kappa+\omega e$. The scalar curvature is linear in second derivatives, with coefficients that depend smoothly on the metric, plus a term quadratic in first derivatives. The derivatives that fall on $\omega$ contribute $O(\eta)$, the quadratic terms are $O(|y|^2)$, and the metrics $g_F,g_b,g_\kappa$ differ by $O(|y|^2)$. So for $|y|\le\mathsf r_1$
$$R(g_F)=(1-\omega)R(g_\kappa)+\omega R(g_b)+O(\eta)+O(\mathsf r_1^2)=R(g_b)(0)+O(\eta)+O(\mathsf r_1).$$
This is positive for small $\eta,\mathsf r_1$. Moreover $g_F=\delta+O(|y|^2)$, $\partial g_F=O(|y|)$ with constants independent of $\eta$, so $H=2/|y|+O(|y|)>0$ for $|y|\le\mathsf r_1$. Axial symmetry is clear. $\square$

Fix $g_F$, and let $\mathsf r_2>0$ be such that $g_F$ has constant curvature $\kappa$ for $|y|\le\mathsf r_2$.

## 3. A slice of extremal Kerr through the horizon

Extremal Kerr in ingoing coordinates $(v,r,\theta,\varphi)$, with $\Sigma=r^2+\cos^2\theta$, $\Delta=(r-1)^2$, $A=(r^2+1)^2-\Delta\sin^2\theta$:
$$g=-\Big(1-\frac{2r}\Sigma\Big)dv^2+2dv\,dr-\frac{4r\sin^2\theta}{\Sigma}dv\,d\varphi-2\sin^2\theta\,dr\,d\varphi+\Sigma d\theta^2+\frac{A\sin^2\theta}{\Sigma}d\varphi^2,$$
$$\Sigma g^{vv}=\sin^2\theta,\quad \Sigma g^{vr}=r^2+1,\quad \Sigma g^{rr}=\Delta,\quad \Sigma g^{v\varphi}=\Sigma g^{r\varphi}=1,\quad \Sigma g^{\theta\theta}=1,\quad \Sigma g^{\varphi\varphi}=\sin^{-2}\theta .$$
The field $-\partial_r$ is null and future directed. Let $c(r)\in[0,\frac1{50}]$ be smooth and nonincreasing, $c=\frac1{50}$ for $r\le2$, $c=0$ for $r\ge3$. Put
$$w=\frac{r^2+1}{\Delta+c},\qquad F_K(r)=\int_1^rw,\qquad Z_K=\{v=F_K(r),\ r>1-c_0\},$$
with a small $c_0>0$. So $w(1)=100=:B$.

**Lemma 3.** (i) $Z_K$ is spacelike, asymptotically flat for $r\to\infty$, and $F_K$ increases. (ii) The spheres $r=$ const in $Z_K$ have $\theta_+>0$ for $r\neq1$ and $\theta_+=0$ for $r=1$ (for $r\ge1-c_0$, $c_0$ small). (iii) At $S=\{r=1,v=0\}$ the induced metric is $\gamma_0$, and
$$H=h:=\frac{2}{\sqrt{\Sigma(4B-\sin^2\theta)}},\quad \mathrm{tr}_Sk=-h,\quad \zeta:=k(\nu,\cdot)|_{TS},\quad \zeta_\theta=-\frac{\sin\theta\cos\theta}{4B-\sin^2\theta},\quad |\zeta_\varphi|=\frac{2\sin^2\theta}{\Sigma^2}.$$
(iv) $H_F>h$, and $|(h,\zeta)|:=\sqrt{h^2+|\zeta|^2}\le0.914\,(H_F-h)$. Moreover $h\le0.0912\,(H_F-h)$.

*Proof.* (i) $Z_K$ is spacelike iff $\sin^2\theta-2w(r^2+1)+w^2\Delta<0$. Here $2w(r^2+1)-w^2\Delta=(r^2+1)^2\frac{\Delta+2c}{(\Delta+c)^2}$. Since $c\le\frac1{50}$, $r^2+1\ge\Delta+c$ for $r\ge1-c_0$, and $r^2+1>1$, so $(r^2+1)^2(\Delta+2c)>(\Delta+c)(\Delta+c)$. (For $c=0$ the quotient is $(r^2+1)^2/\Delta>1$.) For $r\ge3$ the slice is a slice $t=$ const of Boyer-Lindquist coordinates, which is asymptotically flat with $k=O(r^{-3})$. $w>0$.

(ii) Let $X$ be a vector field normal to the sphere $(v,r)=$ const. Its dual is a combination of $dv$ and $dr$. As $g^{v\theta}=g^{r\theta}=0$, it has no $\theta$-component, and by axial symmetry its $\varphi$-component has no divergence. The area density of the spheres is $\sqrt A\sin\theta$ and depends on $r$ only. So the expansion along $X$ is $X^r\,\partial_r\ln\sqrt A$, and $\partial_rA=4r(r^2+1)-2(r-1)\sin^2\theta>0$. For the null normal $L^\flat=\alpha dv+\beta dr$ one has $\alpha^2\sin^2\theta+2\alpha\beta(r^2+1)+\beta^2\Delta=0$. The two roots are $\alpha\sin^2\theta=\beta(-(r^2+1)\pm\sqrt A)$. They are distinct because $A>0$. Since $-\partial_r$ is future null and $L$ is not parallel to it, $-\beta=g(L,-\partial_r)<0$. The upper sign gives
$$\alpha=-\frac{\beta\Delta}{r^2+1+\sqrt A},\qquad L^r=\frac{\alpha(r^2+1)+\beta\Delta}{\Sigma}=\frac{\beta\Delta\sqrt A}{\Sigma(r^2+1+\sqrt A)}\ge0,$$
with equality only at $r=1$. The lower sign gives $L^r=\alpha\sqrt A/\Sigma<0$. So the upper sign is the outward normal.

(iii) At $r=1$: $A=4$, $\partial_r\ln\sqrt A=1$. The normal is $T^\flat=-N(dv-B\,dr)$ with $N^{-2}=(4B-\sin^2\theta)/\Sigma$, so $T^r=-2N/\Sigma$. By (ii) $L^r=0$, hence $\nu^r=2N/\Sigma$ and $H=\nu^r=h$, $\mathrm{tr}_Sk=-h$. The torsion is a direct computation with $L=N^{-1}(\partial_v+\frac12\partial_\varphi)$ (checked symbolically in `verify.py`). With $g_{\varphi\varphi}=4\sin^2\theta/\Sigma$ the $\varphi$-part has square $\sin^2\theta/\Sigma^3$.

(iv) $4B-\sin^2\theta\ge399$ and $\Sigma\ge1$. So $\sqrt\Sigma(H_F-h)\ge1.2-2/\sqrt{399}>1.0998$, $\Sigma h^2\le\frac4{399}$, $\Sigma|\zeta|^2=\frac{\sin^2\theta}{\Sigma^2}+\zeta_\theta^2\le1+\frac1{4\cdot399^2}$. The quotient is less than $0.914$, and $\sqrt\Sigma h\le2/\sqrt{399}<0.1002$, while $0.1002/1.0998<0.0912$. $\square$

## 4. The collar

Let $\sigma=\frac1{20}$, $\chi_1'(X)=c_0'\exp(-\frac1X-\frac1{1-X})$ on $(0,1)$ and $0$ elsewhere, normalised to $\int\chi_1'=1$, $\chi_1(X)=\int_{-\infty}^X\chi_1'$, and
$$\chi(X)=(1-\sigma)\chi_1(X)+\sigma\chi_1(X-\tfrac12).$$
So $\chi$ goes from $0$ to $1$ on $[0,\frac32]$, $\chi'>0$ on $(0,\frac32)$, and $\chi'\ge(1-\sigma)\chi_1'$.

**Lemma 4.** Let $a(X,p)$ be smooth on $[0,\frac12]\times P$. Then $\int_0^Xe^{-1/x}a(x,p)dx=e^{-1/X}X^2\tilde a(X,p)$ with $\tilde a$ smooth on $[0,\frac12]\times P$.

*Proof.* Substitute $x=X/(1+Xy)$, so that $-\frac1x=-\frac1X-y$ and $dx=-X^2(1+Xy)^{-2}dy$. Then $\tilde a(X,p)=\int_0^\infty e^{-y}a(\frac X{1+Xy},p)(1+Xy)^{-2}dy$. All derivatives in $X\ge0$ and $p$ are bounded by polynomials in $y$ times $e^{-y}$, so one may differentiate under the integral. $\square$

Identify $S\subset Z_K$ with the unit sphere $\partial\bar{\mathbb B}$ by $(\theta,\varphi)$. Both carry $\gamma_0$. Let $s$ be the distance from $S$, positive inwards. In Gaussian coordinates the Kerr data on $Z_K$ are $ds^2+\gamma_K(s)$, $k_K$ for $|s|<\delta_0$, and the filling is $ds^2+\gamma_F(s)$ for $0\le s<\delta_0$, with $\gamma_K(0)=\gamma_F(0)=\gamma_0$. Put $Q=\partial_s\gamma_F-\partial_s\gamma_K$, a smooth $s$-dependent tensor on the sphere. Since $H=-\frac12\mathrm{tr}_\gamma\partial_s\gamma$ (the outward normal is $-\partial_s$), $-\frac12\mathrm{tr}_{\gamma_0}Q(0)=H_F-h$.

**Construction.** Let $0<2\delta_1<\delta_0$, and let $\psi(s)$ be a fixed cutoff, $1$ for $s\le\delta_1$ and $0$ for $s\ge2\delta_1$. For small $\varepsilon$ (with $\frac32\varepsilon<\delta_1$) define $(g_\varepsilon,k_\varepsilon)$ on $Z_0\cong\mathbb R^3$ as follows.

- Outside $S$ ($s\le0$, $r\ge1$): the Kerr data on $Z_K$.
- For $0\le s\le\delta_1$: $g=ds^2+\gamma$, $\gamma=\gamma_K+q$, $q(s)=\int_0^s\chi(\sigma'/\varepsilon)Q(\sigma')d\sigma'$, and $k=(1-\chi_1(s/\varepsilon))k_K$.
- For $s\ge\frac32\varepsilon$ the same $\gamma$ equals $\gamma_F+D_\varepsilon$ with the $s$-independent tensor $D_\varepsilon=-\int_0^{3\varepsilon/2}(1-\chi(\sigma'/\varepsilon))Q\,d\sigma'=O(\varepsilon)$ in every $C^m$. For $s\ge\delta_1$ put $\gamma=\gamma_F+\psi(s)D_\varepsilon$, $k=0$. Beyond $s=2\delta_1$ the metric is $g_F$.

**Lemma 5.** There is $\varepsilon_0$ such that for $0<\varepsilon<\varepsilon_0$ the pair $(g_\varepsilon,k_\varepsilon)$ is smooth and axisymmetric on $Z_0$, and $\mu>0$, $|j|\le0.97\mu$ on the open ball bounded by $S$. The fields $v=j/\mu$ and $\rho=\mu(1-|v|^2)$ on the open ball extend smoothly to $S$, $\rho$ vanishes to infinite order at $S$, and $\rho>0$ inside. Together with $\rho=0$ outside $S$ and any smooth extension of $v$ with $|v|<1$ they are smooth Einstein-dust data. With $X=s/\varepsilon$, the fields $v$ converge as $\varepsilon\to0$, in $C^m$ in the variables $(X,\theta,\varphi)$ on $X\ge0$ for every $m$, to
$$v_\infty(X,\theta)=\frac{\chi_1'(X)}{\chi'(X)}\,\frac{h\,\partial_s-\zeta^\sharp}{H_F-h}\quad(0\le X\le1),\qquad v_\infty=0\quad(X\ge1).$$

*Proof.* *Smoothness.* $\chi$ and $\chi_1$ vanish to infinite order at $X=0$, so the definitions fit smoothly at $s=0$. At $s=\delta_1$ they fit because $\gamma=\gamma_F+D_\varepsilon$ on both sides and $k=0$ for $s\ge\varepsilon$.

*Constraint quantities.* For $ds^2+\gamma(s)$, with $K_\gamma$ the Gauss curvature and $A=-\frac12\partial_s\gamma$ the second fundamental form with respect to $-\partial_s$, the Gauss and Riccati equations give $R=2K_\gamma-H^2-|A|^2+2\partial_sH$. In $2\partial_sH=-\mathrm{tr}_\gamma\partial_s^2\gamma+|\partial_s\gamma|^2_\gamma$ the only term without a uniform bound comes from $\partial_s^2\gamma=\partial_s^2\gamma_K+\chi\,\partial_sQ+\varepsilon^{-1}\chi'Q$. In $8\pi j=d\,\mathrm{tr}\,k-\mathrm{div}\,k$ the only terms without a uniform bound come from $\partial_sk$. In the $s$-component the contributions of $\partial_sk_{ss}$ cancel. So
$$16\pi\mu=\frac{\chi'}\varepsilon(-\mathrm{tr}_\gamma Q)+E,\qquad 8\pi j=\frac{\chi_1'}\varepsilon\big(-\mathrm{tr}_\gamma k_K\,\partial_s+k_K(\partial_s,\cdot)^\sharp\big)+E'.\tag{4.1}$$
Here $E$ and $E'$ are smooth functions of $s,\theta$, $\chi$, $\chi_1$, $q$ and the first two tangential derivatives of $q$. They vanish when $\chi=\chi_1=0$ and $q=0$, because the Kerr data solve the vacuum constraints. At $s=0$ one has $-\mathrm{tr}_{\gamma}Q=2(H_F-h)$, $-\mathrm{tr}_\gamma k_K=h$, and $k_K(\partial_s,\cdot)=-\zeta$ since $\partial_s=-\nu$. For $\gamma$ instead of $\gamma_0$ these change by $O(s)$.

*Region $0<X\le\frac12$.* Here $\chi=(1-\sigma)\chi_1$. By Lemma 4, $\chi_1=\chi_1'X^2a_1(X)$ and $q=\varepsilon\chi_1'X^2a_2(X,\theta,\varepsilon)$ with $a_1,a_2$ smooth up to $X=0$ and $\varepsilon=0$. By Hadamard's lemma $E$ and $E'$ are $\chi_1'X^2$ times smooth functions of $(X,\theta,\varepsilon)$. Dividing (4.1) by $\chi_1'/\varepsilon$, $\mu$ and $j$ are $\chi_1'/\varepsilon$ times smooth functions of $(X,\theta,\varepsilon)$ on $[0,\frac12]\times S^2\times[0,\varepsilon_0]$, with the values $(1-\sigma)(H_F-h)/8\pi>0$ and $(h\partial_s-\zeta^\sharp)/8\pi$ at $\varepsilon=0$. So $v$ is smooth there, including $X=0$ and $\varepsilon=0$, with the stated limit, because $\chi_1'/\chi'=1/(1-\sigma)$ on this interval.

*Region $\frac12\le X\le1$.* Here $\chi'$ has a positive minimum, since $\chi_1'(X)>0$ for $X<1$ and $\chi_1'(X-\frac12)>0$ for $X>\frac12$. So (4.1) gives $\mu=\frac{\chi'}{8\pi\varepsilon}(H_F-h+O(\varepsilon))$ with all derivatives, and $v\to v_\infty$.

*Region $X\ge1$.* Here $k=0$, so $j=0$ and $v=0$, and $16\pi\mu=R$. At $X=1$ the field $v_\infty$ is smooth since $\chi_1'$ is flat and $\chi'(1)>0$. It remains to see $R>0$. Let $R_0>0$ be the minimum of $R(g_F)$. For $1\le X\le\frac32$, $E$ differs from $R(ds^2+\gamma_F)$ by at most $C_1(1-\chi+\varepsilon)$, because for $\chi=\chi_1=1$ and $q=\gamma_F-\gamma_K$ it is exactly this curvature, and $|q-(\gamma_F-\gamma_K)|\le C\varepsilon$ with tangential derivatives. Choose $X_0<\frac32$ with $C_1(1-\chi(X_0))<R_0/4$. For $X\ge X_0$ and small $\varepsilon$ we get $R\ge\frac12R_0$, since the first term in (4.1) is nonnegative. For $1\le X\le X_0$ the first term is at least a constant times $1/\varepsilon$. For $s\ge\frac32\varepsilon$ the metric is $g_F$ plus $O(\varepsilon)$ in $C^2$, so $R>0$.

*The bound.* By Lemma 3 (iv) and $\chi'\ge(1-\sigma)\chi_1'$, $|v_\infty|\le0.914/0.95<0.963$. By uniform convergence $|v|\le0.97$ for small $\varepsilon$. On $0<X\le\frac12$ positivity of $\mu$ follows from the smooth representation. The density $\rho$ is $\chi_1'$ times a smooth function near $S$, so it is flat at $S$. Lemma 1 gives the constraints. $\square$

**Lemma 6 (leaves of $Z_0$).** If $\delta_1$ is small enough (independently of $\varepsilon$) and then $\varepsilon$ is small, the following holds. Let $\hat r$ be the function on $\{s<\delta_1\}\cup\{r\ge1\}$ that equals the Kerr coordinate $r$ of $Z_K$ (as a function of $(s,\theta)$ for $s\ge0$). The level sets of $\hat r$ have $\theta_+>0$ with respect to $(g_\varepsilon,k_\varepsilon)$, except $S=\{\hat r=1\}$, where $\theta_+=0$. The spheres $|x|=$ const of the filling in $\{s\ge\delta_1/4\}$ have $\theta_+=H>0$.

*Proof.* For $r>1$ this is Lemma 3 (ii). On $S$ the data and their first derivatives are those of Kerr. Let $0<s\le\delta_1$. We have $\hat r=1$ on $s=0$ and $\partial_s\hat r=-h<0$ there, so the level sets are graphs $s=s(\theta)$ whose unit normal is $-\partial_s+O(s)$. The number $\theta_+$ at a point is a smooth function of $(g,\partial g,k)$ there, for the fixed function $\hat r$, affine in $(\partial g,k)$. Compared with Kerr, $g$ and its tangential derivatives change by $q,\partial q=O(s\chi)$, $\partial_sg$ changes by $\chi Q$, and $k$ changes by $-\chi_1k_K$. With $\theta_+=H+\mathrm{tr}_Sk$ and $\chi_1\le\chi/(1-\sigma)$,
$$\theta_+\ge\theta_+^{Kerr}+\chi(H_F-h)+\chi_1h-C_2s\chi\ge\chi(H_F-h-C_2s),$$
where $C_2$ does not depend on $\varepsilon$ or $\delta_1$. We used $\theta_+^{Kerr}\ge0$, which holds on both sides of $r=1$ by Lemma 3 (ii). This is positive if $C_2\delta_1<\min(H_F-h)$. In $\{s\ge\delta_1/4\}$, $k=0$ and the metric is $O(\varepsilon)$-close in $C^1$ to $g_F$, equal to $g_F$ near $0$, and Lemma 2 applies. $\square$

Fix $\delta_1$. In Theorem 1 one value of $\varepsilon$ is fixed from now on.

## 5. The development of $Z_0$

By (D) in both time directions, the data of Lemma 5 have a development $\mathcal S$. Far out it is exact Kerr, so the existence time is uniform. There is a time function $t$ on $\mathcal S\cong(-t_0,t_0)\times\mathbb R^3$ with $Z_0=\{t=0\}$, Cauchy level sets $Z_t$, and

- $t=v-F_K(r)$ for $r\ge\frac32$, where the metric is exactly Kerr for $|t|<t_0$,
- $t$ is the proper time from $Z_0$ along the normal geodesics for $r\le\frac54$ and in the ball.

To get $t$, let $t_1=v-F_K(r)$, let $t_2$ be this proper time, and put $t=\phi t_1+(1-\phi)t_2$ with a cutoff $\phi$ that is constant along the normal geodesics, $0$ for $r\le\frac54$ and $1$ for $r\ge\frac32$. On $Z_0$, $t_1=t_2=0$, so $dt=\phi dt_1+(1-\phi)dt_2$ is a negative multiple of $T^\flat$. Hence $dt$ is timelike for small $|t|$. Kerr is exact in the region used, for small $|t|$, by finite speed of propagation.

In the ball $|y|<\mathsf r_2$ the data are $k=0$, $v=0$, curvature $\kappa$, $8\pi\rho=3\kappa$. So by uniqueness $\mathcal S$ contains, for $|t|<t_0$ and after decreasing $t_0$, the homogeneous tube
$$-dt^2+a(t)^2\Big(\frac{d\hat R^2}{1-\kappa\hat R^2}+\hat R^2d\Omega^2\Big),\quad \hat R<\mathsf r_3,\qquad \dot a^2=\kappa\Big(\frac1a-1\Big),\ a(0)=1,\ \dot a(0)=0,\tag{5.1}$$
with a fixed $\mathsf r_3\in(0,\mathsf r_2)$, and $u=\partial_t$. Since $\ddot a<0$, $\dot a(t)>0$ for $t<0$. We take $\mathsf r_3$ so small that $2m/R=\kappa\hat R^2/a<\frac12$ in the tube and in particular the tube is far from $S$.

**Dust edge.** Let $\Omega$ be the union of the dust world lines through the open ball bounded by $S$. There $\rho>0$. Outside $\bar\Omega$ the spacetime is vacuum. By domain of dependence it is exactly Kerr where $J^\pm$ of the closed ball does not reach. It is not claimed that the vacuum between the Kerr horizon and the edge of the dust is Kerr.

**Lemma 7.** Let $p\in S$. The past null geodesic from $p$ with tangent $-L=-(T+\nu)$ enters $\Omega$ at once.

*Proof.* Extend $v$ smoothly with $|v|<1$ and $u$ as a geodesic field. Let $\varsigma$ be the function that is constant along $u$ and equals $s$ on $Z_0$, so $\Omega=\{\varsigma>0\}$ near $p$. At $p$, $d\varsigma(u)=0$ gives $d\varsigma(T)=-d\varsigma(v)=-v^s$, and $d\varsigma(\nu)=-1$. So $d\varsigma(-L)=1+v^s>0$. $\square$

## 6. No trapped surfaces before time zero

**Lemma 8.** There is $\tau_0>0$ such that for $0<\tau\le\tau_0$ the slice $Z_{-\tau}$ outside $\{\hat R<\mathsf r_3/2\}$ is covered by three open sets, each foliated by spheres with $\theta_+>0$: the spheres $r=$ const for $r>2$, the images under $\Psi_\tau$ of the level sets of $\hat r$ with $1-c_1<\hat r<3$, and the images under $\Psi_\tau$ of the spheres $|x|=$ const between $\hat R=\mathsf r_3/4$ and $s=\delta_1/4$. Here $\Psi_\tau:Z_0\to Z_{-\tau}$ sends $p$ to the point where the past null geodesic with tangent $-L$ meets $Z_{-\tau}$, and $L=T+\nu$ for the leaf through $p$.

*Proof.* For $r>2$, $Z_{-\tau}$ is the translate $v=F_K(r)-\tau$ of $Z_K$, and Lemma 3 (ii) applies. Choose $c_1$ with $\{\hat r>1-c_1,\ s\ge0\}\subset\{s<\delta_1\}$ and with $\{s\le\delta_1/3\}\subset\{\hat r>1-c_1\}$ after decreasing the constant $\delta_1/4$ to a smaller multiple of $\delta_1$ if necessary. (The function $\hat r$ is strictly decreasing in $s$, and Lemma 6 holds with any fixed fraction of $\delta_1$.) On the compact part of $Z_0$ that is used, $L$ is a smooth field for each of the two foliations, and $\Psi_\tau$ tends to the identity in $C^1$ as $\tau\to0$. So for small $\tau$ the images are foliations by spheres, and they still cover.

Let $C$ be a leaf and $\mathcal C$ the null hypersurface generated by the null geodesics normal to $C$ with tangent $L$, $\nabla_LL=0$. The image $\Psi_\tau(C)=\mathcal C\cap Z_{-\tau}$ has $L$ as outward future null normal up to a positive factor. The sign of $\theta_+$ depends only on $\mathcal C$ and the point. Along $L$ the Raychaudhuri equation reads
$$\frac{d\theta}{d\lambda}=-\tfrac12\theta^2-|\hat\sigma|^2-8\pi\rho\,g(u,L)^2\le0 .$$
So going to the past, $\theta$ does not decrease. Where $\theta_+>0$ on $C$ it is positive on $\Psi_\tau(C)$. By Lemma 6 the only leaf with $\theta_+=0$ is $S$. By Lemma 7 the generators from $S$ run to the past through points with $\rho>0$, where the right-hand side is negative because $g(u,L)\neq0$. So $\theta_+>0$ on $\Psi_\tau(S)$. $\square$

**Comparison.** Let $Z$ be a slice with an open set foliated by spheres with $\theta_+>0$, and let $Y$ be a closed immersed surface in $Z$ that does not meet the part outside this set. If $Y$ meets the set, let $C$ be the outermost leaf that it meets. At a common point $Y$ is tangent to $C$ and lies inside. With the outward normal $\nu$ of $C$, $H_Y\ge H_C$ and $\mathrm{tr}_Yk=\mathrm{tr}_Ck$. So the expansion of $Y$ along $T+\nu$ is at least $\theta_+(C)>0$ at this point. Hence $Y$ is not trapped, and it is not a surface with $\theta_+\le0$ that encloses the inner region.

## 7. The first black hole

Let $0<\tau\le\tau_0$ and $a_\tau=a(-\tau)<1$, $\kappa'=\kappa a_\tau^{-3}$, $\eta=\dot a(-\tau)/a_\tau>0$. In $Z_{-\tau}$ use the area radius $x=a_\tau\hat R$ in the tube. The data induced there by (5.1) have the form
$$g=\frac{dx^2}{1+2E}+x^2d\Omega^2,\quad k=\frac{w'dx^2}{1+2E}+x\,w\,d\Omega^2,\quad 2E=w^2-\frac{2m}x,\quad \rho=\frac{m'}{4\pi x^2},\quad v=0\tag{7.1}$$
with $m=m_F:=\frac12\kappa'x^3$ and $w=\eta x$. (Indeed $1+\dot a^2\hat R^2-\kappa\hat R^2/a=1-\kappa\hat R^2$.)

For small $\lambda>0$ replace $m$ and $w$ for $x<\lambda$ as follows. Put $M_1=\frac1{16}\kappa'\lambda^3=m_F(\lambda/2)$ and $x_b=4M_1$.

- $m$ is smooth and nondecreasing, $m=m_F$ for $x\ge\lambda$, $m=M_1$ for $x_b\le x\le\lambda/2$, and for $x\le x_b$, $m'=4\pi x^2\rho_0(x)$ with $\rho_0$ nonincreasing, constant for $x\le0.99x_b$ and $0$ for $x\ge x_b$.
- $w$ is smooth, $w\ge0$, $w=0$ for $x\le\lambda/4$ and $w=\eta x$ for $x\ge\lambda/2$.
- On $[\lambda/4,\lambda]$, $m=\kappa'\lambda^3\hat m(x/\lambda)$ and $w=\eta\lambda\hat w(x/\lambda)$ with fixed profiles $\hat m,\hat w$.

These are smooth data. Near $x=0$, $m$ is a constant times $x^3$ and $w=0$, so $g$ has constant curvature. The Lemaitre-Tolman-Bondi solution with these data is
$$-dt^2+\frac{(\partial_xR)^2}{1+2E}dx^2+R^2d\Omega^2,\quad \ddot R=-\frac m{R^2},\ R(-\tau,x)=x,\ \dot R(-\tau,x)=w,\quad \rho=\frac{m'}{4\pi R^2\partial_xR},\ u=\partial_t.\tag{7.2}$$
It solves the Einstein-dust equations wherever $R>0$ and $\partial_xR>0$ (checked symbolically in `verify.py`), and $\dot R^2=2E+2m/R$. In particular (7.1) satisfies the constraints.

**Lemma 9.** Let $T_1=2\sqrt2(\frac{2\pi}3+\frac{\sqrt3}2)M_1<8.374M_1$ and $t_*=-\tau+T_1$. For small $\lambda$: (i) $1+2E>0$, $2m/x<1$, and the spheres $x=$ const in $Z_{-\tau}$ have $\theta_+>0$. (ii) (7.2) is regular on a neighbourhood of $[-\tau,t_*]$ for all $x$ up to the edge of the tube, with $\partial_xR>0$, and it equals (5.1) for $x\ge\lambda$. (iii) For $t$ near $t_*$ the vacuum part $x_b<x<\lambda/2$ is isometric to a region of Schwarzschild of mass $M_1$. It contains a piece of the future horizon $R=2M_1$ and trapped spheres $R<2M_1$. (iv) At $t=t_*$ every sphere $x=$ const in the tube with $R>2M_1$ outside the horizon sphere has $\theta_+>0$.

*Proof.* (i) For $x\ge x_b$ up to $\lambda/2$, $2m/x\le2M_1/x_b=\frac12$. For $x\le0.99x_b$, $m/x$ is a constant times $x^2$, and for $0.99x_b\le x\le x_b$, $m/x\le M_1/(0.99x_b)$. So $2m/x\le\frac1{1.98}$ for $x\le\lambda/2$. For $x\ge\lambda/2$, $2m/x\le2m_F(\lambda)/(\lambda/2)=2\kappa'\lambda^2$ up to $x=\lambda$, which is small, and beyond $\lambda$ it is less than $\frac12$ by the choice of $\mathsf r_3$. So $1+2E\ge1-2m/x>0$. For (7.1), $\theta_+=\frac2x(\sqrt{1+2E}+w)>0$.

(ii) Let $x\le\lambda/4$. Put $\bar\mu(x)=m/x^3$. It is $\frac{4\pi}3$ times the mean density inside $x$, so it does not increase. With $w=0$ we have $R=x\,\mathcal C(\sqrt{\bar\mu(x)}(t+\tau))$, where $\ddot{\mathcal C}=-\mathcal C^{-2}$, $\mathcal C(0)=1$, $\dot{\mathcal C}(0)=0$. $\mathcal C$ is decreasing until it reaches $0$ at $\frac{\pi}{2\sqrt2}$. As long as $\mathcal C>0$,
$$\partial_xR=\mathcal C+x\,\dot{\mathcal C}\,(t+\tau)\,(\sqrt{\bar\mu})'\ge\mathcal C>0 .$$
The shell $x_b$ has $\bar\mu=M_1/x_b^3$ and moves as $R=\frac{x_b}2(1+\cos\vartheta)$, $t+\tau=\sqrt{x_b^3/(8M_1)}(\vartheta+\sin\vartheta)$. At $\vartheta=\frac{2\pi}3$ it has $R=x_b/4=M_1$ and $t+\tau=\sqrt{8}M_1(\frac{2\pi}3+\frac{\sqrt3}2)=T_1$. For all $x$, $\bar\mu(x)\le\bar\mu(0)\le M_1/(0.99x_b)^3$. So no shell reaches $R=0$ before $t+\tau=\frac\pi{2\sqrt2}\sqrt{0.99^3x_b^3/M_1}=\pi\,0.99^{3/2}\sqrt{x_b^3/(8M_1)}$, and $\pi\,0.99^{3/2}>3.094>2.961>\frac{2\pi}3+\frac{\sqrt3}2$. So the solution is regular beyond $t_*$.

Let $\lambda/4\le x\le\lambda$. With $\hat x=x/\lambda$ and $\hat{\mathcal R}=R/\lambda$ the equation is $\ddot{\hat{\mathcal R}}=-\kappa'\hat m(\hat x)/\hat{\mathcal R}^2$ with initial values $\hat x$, $\eta\hat w(\hat x)$. This does not depend on $\lambda$, and $T_1=O(\lambda^3)\to0$. So $\hat{\mathcal R}\to\hat x$ in $C^1([\frac14,1])$ uniformly on the time interval, and $\partial_xR>0$ for small $\lambda$. For $x\ge\lambda$ the data agree with those of (5.1), and $R$ depends on the data at $x$ only.

(iii) Where $m=M_1$ is constant, (7.2) is vacuum and spherically symmetric with mass $M_1$, hence Schwarzschild. At $t_*$, $R$ increases in $x$ from $M_1$ at $x_b$ to nearly $\lambda/2$ at $\lambda/2$, and $\lambda/2>2M_1$. So $R=2M_1$ is attained at one value $x_h\in(x_b,\lambda/4)$. Near it $\dot R<0$. The expansions of the spheres are $\theta_\pm=\frac2R(\dot R\pm\sqrt{1+2E})$ and $(1+2E)-\dot R^2=1-2M_1/R$. So $\dot R=-\sqrt{1+2E}$ and $\theta_+=0$, $\theta_-<0$ on $R=2M_1$, and both expansions are negative for $R<2M_1$. By continuity this holds for $t$ near $t_*$. The set $R=2M_1$ is a null hypersurface, the future horizon.

(iv) If $R>2m$, then $\sqrt{1+2E}>|\dot R|$ and $\theta_+>0$. In the annulus outside $x_h$, $R>2M_1=2m$. For $\lambda/4\le x\le\lambda$, $2m/R=O(\lambda^2)$. For $x\ge\lambda$, $2m/R<\frac12$. $\square$

**The data of the theorem.** $Z_-$ is $Z_{-\tau}$ with the data induced from $\mathcal S$ for $x\ge\lambda$ (in the tube) and outside the tube, and with (7.1) for $x\le\lambda$. We take $T_1<\tau$, so $t_*<0$, and $\lambda$ so small that $M_1<m_0$. They are smooth Einstein-dust data, axisymmetric, with compactly supported $\rho\ge0$, and for $r\ge\frac32$ they are data of extremal Kerr. Let $\mathcal M$ be their maximal development.

## 8. Proof of Theorem 1

**Item 1.** $Z_-$ is covered by the three families of Lemma 8 and the spheres $x=$ const (Lemma 9 (i) for $x\le\lambda$, and for $x\ge\lambda$ the same formula with $w=\eta x>0$), up to the centre. All have $\theta_+>0$. Going from outside to inside, the comparison in Section 6 shows that no closed trapped surface exists.

**Item 2.** For $t$ in a neighbourhood $I$ of $[-\tau,t_*]$ let $Z_t^{new}$ be $Z_t$ with the tube $x<\lambda$ replaced by (7.2). The union of these slices is a solution on $I\times\mathbb R^3$ with smooth metric, a time function with lapse bounded above and below, and uniformly equivalent complete metrics on the slices. So it is globally hyperbolic with Cauchy surface $Z_-$, and it embeds in $\mathcal M$. Put $Z_*=Z^{new}_{t_*}$. Lemma 9 (iii) gives the Schwarzschild region. Lemma 8 (with $-t_*\in(0,\tau_0]$ instead of $\tau$) and Lemma 9 (iv) foliate the part of $Z_*$ outside $R=2M_1$ by overlapping families of spheres with $\theta_+>0$. By the comparison no closed surface that meets this part is trapped or has $\theta_+\le0$ with respect to its outer side. So $R=2M_1$, where $\theta_+=0$, is the outermost apparent horizon of $Z_*$.

**Item 3.** The data are axisymmetric, so $\mathcal M$ is, with Killing field $\partial_\varphi$. The Komar integral $J(C)=\frac1{16\pi}\oint_C*d\varphi^\flat$ (with the sign that gives $+1$ for $S$) of two spheres differs by the flux $\int T(\partial_\varphi,n)$ of the dust between them. It is $0$ on round spheres in the region of Lemma 9, and it is $1$ on $S$, where the first derivatives of the metric are those of Kerr with $J=aM=1$. Outside the first horizon the matter is dust with $\rho\ge0$.

**The Kerr region in $\mathcal M$.** Let $O=Z_0\cap\{r>1\}$ and $\mathcal K=\{r>1,\ v\ge F_K(r)\}$ in Kerr. Let $\mathcal S_{out}$ be the set of points $q\in\mathcal S$ with $t(q)\ge-\tau$ for which $J^-(q)\cap Z_{-\tau}$ does not meet $\{x\le\lambda\}$. It is a globally hyperbolic development of the data on $Z_-\setminus\{x\le\lambda\}$, so it embeds in $\mathcal M$. Signals travel a distance of at most $C\tau$ up to time $0$ (and $C(\tau+t_0')$ up to a small positive time $t_0'$). So for small $\tau$ and $t_0'$, $\mathcal S_{out}$ contains all points with $-\tau\le t\le t_0'$ outside the tube $\hat R<\mathsf r_3/4$. We decrease $\tau_0$ accordingly. In particular $\mathcal M$ contains $Z_0\cap\{\hat R\ge\mathsf r_3/4\}$, hence $O$ and $S$, and then also $\mathcal K$, which is a globally hyperbolic vacuum development of $O$. We write $\mathcal E\subset\mathcal M$ for the image of $\mathcal K$.

Let $f=-\tau\beta(\hat R)$ with a smooth $\beta$, $1$ for $\hat R\le\mathsf r_3/4$ and $0$ for $\hat R\ge\mathsf r_3/2$, and $\hat Z=\{t=f\}$. For small $\tau$ we have $|df|<\frac12$, so $\hat Z$ is spacelike. It lies in the image of $\mathcal S_{out}$ together with $Z_-$. It contains $O\cup S$.

*$\hat Z$ is a Cauchy surface of $\mathcal M$.* An inextendible causal curve of $\mathcal M$ meets $Z_-$ exactly once, at $p$ say. If $\hat R(p)\le\mathsf r_3/4$, then $p\in\hat Z$. If not, the curve runs to the future of $p$ in $\mathcal Z=\{-\tau\le t\le f\}\subset\mathcal S_{out}\cup Z_-$. With bounded $t$ it stays in a compact part of $\mathcal Z$, so it must leave $\mathcal Z$, and it can do so only through $\hat Z$. It meets $\hat Z$ only once, because $t-f$ increases along future causal curves in $\mathcal Z$ and near $\hat Z$, and because the curve cannot come back to $Z_-$.

**Lemma 10.** $\mathcal M$ contains the closure of $\mathcal K$ in extended Kerr: the isometry $\mathcal K\to\mathcal E$ extends to an isometry of an open neighbourhood of each point of $\mathcal N=\{r=1,\ v>0\}$ on the side $r\ge1$, with the metric smooth across $\mathcal N$, and continuously to $S$.

*Proof.* For small $v>0$ this holds in $\mathcal S$, since the metric is smooth there and equal to Kerr for $r>1$. Near a point of $\mathcal N$ with small $v$ the spacetime is vacuum. Indeed, if $x\in\mathcal N\cap\bar\Omega$, then $x$ would be in the timelike future of a point $y\in Z_0$ with $s(y)\ge0$. In Kerr no causal curve goes from $r<1$ to a point with $r\ge1$ through $\{r=1\}$ to the future (at $r=1$, $\nabla r=(2\partial_v+\partial_\varphi)/\Sigma$ is null and future directed, so $r$ does not increase along future causal curves there), and the closed region $r\ge1$ of $\mathcal S$ above $Z_0$ is exactly Kerr. So $J^-(x)\cap Z_0\subset\{r\ge1\}$, and $y\in S$. But $I^-(x)\cap Z_0$ is open and contains $y$, so it contains points with $s>0$, a contradiction.

Let $t_1>0$ be small. The hypersurface $\{v-F_K(r)=t_1,\ r\ge1\}$ of $\mathcal S$ is smooth up to its boundary $S_1\subset\mathcal N$, and it extends slightly across $S_1$ as a smooth spacelike hypersurface $Z_1$ in the vacuum region. Compare its data with those of $\{v-F_K(r)=t_1\}$ in extended Kerr, $r>1-c_0$, in coordinates that agree for $r\ge1$. The difference $d$ is smooth and vanishes for $r\ge1$, so it vanishes to infinite order at $r=1$. Multiply $d$ by a cutoff that is $1$ for $r\ge1-c$ and $0$ for $r\le1-2c$. The result tends to $0$ in every $C^m$ as $c\to0$. Let $V>t_1$ and $\mathcal Q=\bigcup J^-(q)\cap J^+(\{v-F_K=t_1\})$ over $q\in\mathcal N$ with $t_1\le v(q)\le V$, in extended Kerr. It is a compact subset of $\{r\ge1\}$. By Cauchy stability (V), applied to the reduced vacuum equations with Kerr as background, for small $c$ the solution $g_c$ with the cut-off data exists on a fixed neighbourhood of $\mathcal Q$. By domain of dependence it equals Kerr for $r\ge1$. So for $q$ as above $J^-_{g_c}(q)$ meets the initial surface in a compact subset of $\{r\ge1\}$. By global hyperbolicity the same holds with $\{r>1-c\}$ for all points near $q$. There the constraints hold, and $g_c$ is a vacuum development of the data of $Z_1\cap\{r>1-c\}$. So a neighbourhood of $q$ in it embeds in $\mathcal M$. As $V$ is arbitrary, the lemma follows. $\square$

**Lemma 11.** (i) $J^-(\mathcal I^+)\cap J^+(\hat Z)=\mathcal E$. (ii) $\partial J^-(\mathcal I^+)\cap I^+(\hat Z)=\mathcal N$. (iii) $J^-(\mathcal I^+)=\mathcal E\cup J^-(O)$.

*Proof.* In $\mathcal K$ every point can be joined to arbitrarily large $r$ by a future causal curve, because the principal outgoing null curves satisfy $dr/dv=\Delta/(2(r^2+1))>0$. All points of $\mathcal M$ with large $r$ to the future of $\hat Z$ lie in $\mathcal E$. So $J^-(\mathcal I^+)=J^-(\mathcal E)$.

Let $p\in\mathcal E$ and let $q\le p$ in $\mathcal M$. In Kerr, $J^-(p)\cap\{v\ge F_K(r)\}$ computed in $\{r\ge1\}$ is compact, because $v-F_K$ and $r$ are bounded on it. It does not meet $\{r=1\}$, since $r$ does not increase along future causal curves at $r=1$. So it is a compact subset of $\mathcal K$. Follow the causal curve from $p$ to $q$ to the past. As long as it stays in $\mathcal E$ it stays in this compact set. So it can leave $\mathcal E$ only through $O$. Hence $q\in\mathcal E$ or $q\in J^-(O)$. This is (iii). If $q\in J^+(\hat Z)$ and $q\in J^-(O)$, then $q\in O$, because $\hat Z$ is acausal. This is (i).

(ii) Each point of $\mathcal N$ is a limit of points of $\mathcal E$ and not in $\mathcal E$, so it is in the boundary by (i). Conversely let $z\in\partial J^-(\mathcal I^+)\cap I^+(\hat Z)$. By (i), $z=\lim z_n$ with $z_n\in\mathcal E$, and $z\notin\mathcal E$ because $\mathcal E\cap I^+(\hat Z)$ is open in $\mathcal M$ and contained in the open set $J^-(\mathcal I^+)\cap I^+(\hat Z)$. Take $z'\in I^+(z)$. Then $z_n\in J^-(z')$ for large $n$, and $J^-(z')\cap\hat Z$ is compact, so $r\le R'$ on $J^-(z')\cap O$. Let $(v_n,r_n)$ be the coordinates of $z_n$. The curve $v=v_n$ with increasing $r$ is null and past directed. It reaches $Z_0$ at the value $r\ge r_n$ with $F_K(r)=v_n$. So $r_n\le R'$ and $0\le v_n\le F_K(R')$. A subsequence converges in extended Kerr to a point with $1\le r\le R'$ and $v\ge F_K(r)$. By Lemma 10 its image in $\mathcal M$ is $z$. As $z\notin\mathcal E$, $r=1$, and $z\in\mathcal N$ because $S\subset\hat Z$. $\square$

**Item 4.** This is Lemma 11 (i) and (ii). The asymptotic end and $\mathcal I^+$ to the future of $\hat Z$ are those of Kerr, and $Z_-$ itself is a Kerr slice for $r\ge\frac32$. So $\mathcal I^+$ is complete in the same sense as for Kerr. $S$ lies in $Z_0$ and $t_*<0$.

**Item 5.** Let $q\in Z_*$ with $x(q)\le\lambda$. Suppose $q\in J^-(\mathcal I^+)$. As $q\notin\mathcal E$, $q\in J^-(o)$ for some $o\in O$ by Lemma 11 (iii). The dust line (or line $x=$ const) through $q$ goes back to a point of $Z_-$ with $x\le\lambda$. So $J^-(o)$ meets $\{x\le\lambda\}\cap Z_-$. But $o\in\mathcal S_{out}$, a contradiction. The same argument with $\hat R\le\mathsf r_3/8$ instead of $x\le\lambda$ works for small $\tau$. So a whole neighbourhood of fixed size of the region of item 2 in $Z_*$ lies inside the black hole. $\square$

## 9. Proof of Theorem 2

We now let $\varepsilon\to0$ and show that the development of Lemma 5 exists for times in $[-4\varepsilon,c_2\varepsilon]$, with a fixed small $c_2>0$. Then we repeat Sections 5 to 8 with $\tau=3\varepsilon$.

**Limit flow.** Write $v_s=h/(H_F-h)\cdot\chi_1'/\chi'$ for the inward component of $v_\infty$. By Lemma 3 (iv), $0\le v_s\le0.0912/0.95\le0.096$. We claim $\partial_Xv_s\le0$ for $X\ge0$. On $[0,\frac12]$ $v_s$ is constant. On $[\frac12,1)$, $\chi'/\chi_1'=(1-\sigma)+\sigma\chi_1'(X-\frac12)/\chi_1'(X)$. With $\ell=\ln\chi_1'$, $\ell''=-\frac2{X^3}-\frac2{(1-X)^3}<0$. So $\ell'(X-\frac12)>\ell'(X)$ and the quotient increases. Extend $v_\infty$ to $X<0$ as $v_\infty(0)\beta_0(X)$ with $\beta_0=1$ for $X\ge-1$, decreasing to $0$ with slope at most $\frac1{30}$.

Let $u_\infty$ be the field of straight unit timelike lines in Minkowski space through $(0,X,Y')$ with velocity $v_\infty(X)$, for frozen $\theta$. The map from the initial point to the point at time $T$ is $(X,Y')\mapsto(X+Tv_s(X),Y'+Tv_\parallel(X))$. Its Jacobian is $1+T\partial_Xv_s$. For $T\in[-4,0]$ this is at least $1$ for $X\ge0$ and at least $1-4\cdot0.096/30>0.98$ for $X<0$. For $0\le T\le c_2$ it is positive. So $u_\infty$ is a smooth geodesic field without caustics for $-4\le T\le c_2$.

**Lemma 12.** For small $\varepsilon$ the development of the data $(g_\varepsilon,k_\varepsilon)$ exists for $-4\varepsilon\le t\le c_2\varepsilon$. Let $p\in Z_0$ with $r\le3$ and use the coordinates $(T,Y)=\varepsilon^{-1}(t,\ \text{normal coordinates of }Z_0\text{ at }p)$, where $t$ is the proper time from $Z_0$ along normals. As $\varepsilon\to0$, $\varepsilon^{-2}g$ tends to the Minkowski metric in $C^2$ for $|Y|\le10$, uniformly in $p$. Near $S$, $u$ tends to $u_\infty$ in $C^2$ on the support of $\rho$. At points with $s/\varepsilon\to\infty$ in the ball, $u$ tends to $\partial_T$.

*Proof.* Suppose not. Then there are $\varepsilon_n\to0$ and $p_n$ for which the statement fails with a fixed tolerance. After passing to a subsequence, $s(p_n)/\varepsilon_n$ converges to a number or to $\pm\infty$, and $p_n$ converges. Consider the data $\varepsilon_n^{-2}g$, $\varepsilon_n^{-1}k$, $\varepsilon_n^2\rho$, $v$ on $|Y|\le20$. In the variable $X=s/\varepsilon$, every $X$-derivative gives a factor $\varepsilon$. By the formulas of Section 4, $\gamma(\varepsilon X)$ has all its $X$-derivatives of order at least one of size $O(\varepsilon)$, since $\partial_X^2\gamma=\varepsilon^2(\varepsilon^{-1}\chi'Q+O(1))$ and similarly for higher orders. Also $\varepsilon k=O(\varepsilon)$ and $\varepsilon^2\mu=O(\varepsilon)$ with all derivatives. So the data tend in every $C^m$ to $(\delta,0,0)$ and, by Lemma 5, $v$ tends to $v_\infty$ (at distance $O(\varepsilon)$ from $S$) or to $0$. Outside the support we choose the extension of $v$ such that it tends to the extension of $v_\infty$ above.

In coordinates and frames that move with $u$ (parallel frames along the geodesics of $u$, and $T'$ the proper time along $u$ from $Z_0$) the unknowns are the frame coefficients, the connection coefficients, the electric and magnetic parts of the Weyl tensor, and the density. By (F) they satisfy the symmetric hyperbolic system (4.48) of Friedrich and Rendall. Every smooth solution of the Einstein-dust equations with a geodesic field $u$ satisfies it, also where $\rho=0$. The initial values tend in every $C^m$ to those of Minkowski space with the field $u_\infty$ (or $\partial_T$), because the curvature is given by second derivatives of the data and by $\rho$, and all these tend to $0$. The limit solution is smooth on $-4\le T\le c_2$, because $u_\infty$ has no caustics. We cut off the initial values far away towards those of the limit. The field $u_\infty$ itself is cut off to $\partial_T$ at very large $|Y|$, with so small a slope that the Jacobian stays positive. By (V) the solutions $U_n$ of the reduced system exist on $[-4,c_2]$ for large $n$ and converge in every $C^m$ to the limit.

The true solution equals $U_n$ in the domain of dependence of $|Y|<20$. By (D) the true solution exists for a short time. There it satisfies the reduced system, so it equals $U_n$. Suppose that this holds up to a time $T_0$, in the region $\{|Y|+\frac{11}{10}|T|\le19\}$, and $T_0$ is maximal. $U_n$ is smooth up to $T_0$, so the metric, $u$ and $\rho$ have smooth limits there. They satisfy the constraints by continuity, and (D) continues the true solution beyond $T_0$. So it exists on the whole region, which contains $|Y|\le14$ for $-4\le T\le c_2$.

Convergence in comoving coordinates gives convergence in coordinates built from the geodesics normal to $Z_0$, since in the limit these do not focus. This contradicts the choice of $p_n$. By local uniqueness the local pieces fit together to one development for $r\le3$, and for $r\ge\frac32$ it is joined to exact Kerr. $\square$

**Sections 5 to 8 with $\tau=3\varepsilon$.** The constants $\mathsf r_3$, $\delta_1$, $c_1$ do not depend on $\varepsilon$.

- Section 5. The function $t$ and the tube (5.1) are defined for $|t|\le4\varepsilon$ (to the past) and $t\le c_2\varepsilon$, for small $\varepsilon$, since $\varepsilon\ll\mathsf r_3$.
- Lemma 8. In the coordinates of Lemma 12 the leaves of both foliations tend to parallel planes, because their curvatures and tilts are $O(\varepsilon)$ on this scale, and $L$ tends in $C^1$ to a constant null vector. So $\Psi_\tau$, $0<\tau\le3\varepsilon$, is $C^1$-close on this scale to a translation by at most $3$ units. It is a diffeomorphism onto its image and moves points by $O(\varepsilon)$. So the images are foliations and still cover. The sign of $\theta_+$ follows from the Raychaudhuri equation as before.
- Section 7 holds for each $\tau>0$, with $\lambda$ small depending on $\varepsilon$.
- Section 8 needs that signals up to time $c_2\varepsilon$ travel much less than $\mathsf r_3$, which holds for small $\varepsilon$.

So the conclusions of Theorem 1 hold with $\tau=3\varepsilon$ and $Z_*=Z_{t_*}$, $t_*=-3\varepsilon+T_1$. We take $\lambda$ so small that $T_1\le\varepsilon^2$.

**Where the dust with angular momentum is.** Along each dust line $g(u,\partial_\varphi)$ is constant. For $s\ge\varepsilon$ on $Z_0$, $v=0$ and $u$ is normal to $Z_0$, so $g(u,\partial_\varphi)=0$. The dust that was changed in Section 7 has $u$ orthogonal to $\partial_\varphi$ as well. So all dust with angular momentum passes $Z_0$ at $0<X<1$. By Lemma 12, at $T=-3+o(1)$ it is at positions $X+v_s(X)T+o(1)$ in Gaussian coordinates, and $-0.29\le X+v_s(X)T\le1$ up to $o(1)$. So it lies in $\{X<\frac32\}$. The dust with $0<X<\frac32$ on $Z_0$ lies in $\{X<2\}$ at this time.

**These points are outside the event horizon.** Let $p\in Z_*$ with $X(p)\le2$ and $r\le\frac32$ (that is, $p$ in the collar region or outside it). In the coordinates of Lemma 12 consider the curve through $p$ with coordinate velocity $-\frac9{10}$ in the $X$-direction. In the limit metric it is timelike, so it is timelike for small $\varepsilon$. At time $0$ it is at $X\le2-2.7+o(1)<0$, that is at a point of $O$. So $p\in J^-(O)\subset J^-(\mathcal I^+)$. The same curve shows that a neighbourhood of $p$ is in $J^-(\mathcal I^+)$, so $p$ is strictly outside the event horizon. Here we use that this region of $\mathcal S$ is part of $\mathcal S_{out}\subset\mathcal M$.

Hence all dust with angular momentum is outside the event horizon in $Z_*$, where the first horizon is already present (Lemma 9). The sphere $\{X=2\}$ in $Z_*$ lies in $J^-(\mathcal I^+)$ and encloses no angular momentum, so its Komar integral is $0$. At $S$ the integral is $1$, and all the dust is at $s\ge0$ on $Z_0$, that is on or inside the event horizon. So the whole angular momentum has crossed the event horizon between $Z_*$ and $S$.

**Energy.** By (4.1), $\int_{0<X<3/2}\mu\,dV\to\frac1{8\pi}\int_S(H_F-h)\,dA$. Here $dA=2\sin\theta\,d\theta\,d\varphi$ and $H_F-h\ge(\frac65-\frac2{\sqrt{399}})\Sigma^{-1/2}$. With $\int_{-1}^1\frac{dx}{\sqrt{1+x^2}}=2\ln(1+\sqrt2)$ the limit is at least $(\frac65-\frac2{\sqrt{399}})\ln(1+\sqrt2)>0.969$. So it is at least $0.96$ for small $\varepsilon$. $\square$

## 10. Answers to the three parts

**(a)** Yes. The matter is dust. The data are smooth and the metric is of class $C^j$ with $j$ as large as wanted.

**(b)** Yes. The Cauchy problem for Einstein-dust data is well posed by (D), and items 2 to 4 hold in the maximal development of the data on $Z_-$. The first horizon is a sphere $R=2M_1$ strictly inside the event horizon. On the slice $Z_*$ through it, it is the outermost apparent horizon. At the later time $0$ the sphere $S$, of area $8\pi M_2^2$, is a marginally outer trapped sphere of $Z_0$, and the outermost apparent horizon has jumped there.

**(c)** None of the usual pointwise conditions forbids it. Dust with $\rho\ge0$ satisfies the weak, null, dominant and strong energy conditions, and $|T(T,\cdot)|\le T(T,T)$ for every observer. So any condition that forbids the process must exclude pressureless matter with nonnegative density. There is no analogue here of a local bound of charge by mass: the only local bound of the density of angular momentum is $|j_\varphi|\le\mu\sqrt{g_{\varphi\varphi}}$, which is the dominant energy condition, and the collar satisfies it strictly (Lemma 5).

## 11. What is not claimed

- The mass $M_1$ of the first hole is small. No lower bound for $M_1/M_2$ is claimed.
- $Z_-$ already meets the black hole region (the event horizon has started before $Z_-$). $Z_-$ contains no trapped surface, as the question asks, but it is not contained in $J^-(\mathcal I^+)$.
- Collisionless matter with a smooth velocity distribution is not treated.
- Nothing is said about the interior at late times, for example about shell crossings of the dust inside the black hole.

## 12. Relation to earlier work

- Kehle and Unger (arXiv 2211.15742) disproved the third law with a charged scalar field in spherical symmetry. In arXiv 2402.10190 (Remark 1.7) they note that an axisymmetric vacuum collapse cannot end in Kerr with nonzero angular momentum.
- Czimek (arXiv 2610.35836, Theorem B) announces first a Schwarzschild apparent horizon and later an exactly extremal Kerr event horizon in vacuum, without axial symmetry. This is the closest earlier result. His initial surface lies in $J^-(\mathcal I^+)$, which ours does not. New here: matter carries the angular momentum, the data are axisymmetric and smooth, and the proof needs no large-data characteristic gluing. We did not check his proof and do not use it.
- The theorem with charged dust in arXiv 2612.47328 (Theorem 1.4) is spherical and ends in extremal Reissner-Nordström.
- East (arXiv 2511.20567, discussion) leaves counterexamples with rotating matter to future work. Turiaci and Wu (arXiv 2609.26875, Section 5) write that for Kerr "matching the solution to the asymptotically flat region remains to be done".
- Corner conditions of the type $[H]\ge|[\omega]|$ for spacetime data are known (arXiv 2607.19320, condition (7)). The collar here is one-sided, keeps the Kerr side exact and allows a jump of $\mathrm{tr}_Sk$.

````

### TOOL RESULT  2027-01-01T03:43:40

````
File created successfully at: /WORK/PC-9017722/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2027-01-01T03:43:42

````
command:
cd /WORK/PC-9017722; echo "- 04:xx: out/verify.py passes (6 s). out/proof.md first draft written (Lemmas 1-12). Next: adversarial pass, README, summary.json, log, sources." >> notes.md; date -u; P=/TOOLS/read_paper.py; python3 -I $P 2211.15742 --grep "Theorem 1" | cut -c1-500 | head -12; python3 -I $P 2612.47328 | sed -n 2,5p; python3 -I $P 2607.19320 | sed -n 2,5p; grep -n ";" out/proof.md | head

description:
Log progress, check citations and semicolons
````

### TOOL RESULT  2027-01-01T03:43:42

````
Fri Jan  1 03:43:42 UTC 2027
   46: ###### Theorem 1 .
   71: Our falsification of the third law ( Theorem 1 ) is preceded by our following more general result. We construct regular one-ended Cauchy data for the Einstein–Maxwell-charged scalar field system in spherical symmetry whose black hole exterior evolves (in fact is eventually isometric) to a Schwarzsch
  208: Note that in the case $|\mathfrak{q}|=1$, this does not yet furnish a counterexample to the third law of black hole thermodynamics, as the spacetime does not necessarily contain a subextremal apparent horizon. For the counterexample we must defer to Theorem 1 in
  427: ###### Theorem 1 (Gravitational collapse to ERN with a Schwarzschild piece) .
  478: The future boundary of the black hole region of dynamical black holes formed from gravitational collapse in the EMCSF system is known to be intricate (see e.g. [ Daf03 , Kom13 , Van18 ] ). We refer to [ Kom13 ] for a detailed description of the most general possible structure of the interior, but se
  481: #### 1.5.1 Future boundary of the interior in Theorem 1
  483: For our main counterexample to the third law in Theorem 1 , we obtain that the regular center $\Gamma$ extends into the black hole region. Regarding the future boundary of the spacetime, we do not know whether there exists a piece of possibly singular null boundary emanating from $i^{+}$ as in the s
 1887: In this final section we will prove our main result Theorem 1 as well as Corollary 1 , Corollary 2 , and Corollary 3 .
 1905: For use in the statement and proof of Theorem 1 below, we recall that in the EMCSF system in spherical symmetry, the apparent horizon is defined by
 2027: In this section we prove Theorem 1 with an analogous approach as in the proof of Corollary 1 .
 2030: ###### Theorem 1 .
 2072: Figure 12: Penrose diagram for the proof of Theorem 1 .
# Sharpness of the local mass-charge inequality for extremal black hole formation

arXiv:2612.47328 (fetched 2027-01-01)

# A spacetime positive mass theorem with corners via mollification

arXiv:2607.19320 (fetched 2027-01-01)
````

### TOOL CALL Bash  2027-01-01T03:45:04

````
command:
cd /WORK/PC-9017722; python3 - <<'E'
p='out/proof.md'; s=open(p).read()
def rp(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rp("""**Lemma 6 (leaves of $Z_0$).** If $\\delta_1$ is small enough (independently of $\\varepsilon$) and then $\\varepsilon$ is small, the following holds.""","""**Lemma 6 (leaves of $Z_0$).** If $\\delta_1$ is small enough (independently of $\\varepsilon$), there are $c_1,c_3>0$, independent of $\\varepsilon$, such that for small $\\varepsilon$ the following holds.""")
rp("""The level sets of $\\hat r$ have $\\theta_+>0$ with respect to $(g_\\varepsilon,k_\\varepsilon)$, except $S=\\{\\hat r=1\\}$, where $\\theta_+=0$. The spheres $|x|=$ const of the filling in $\\{s\\ge\\delta_1/4\\}$ have $\\theta_+=H>0$.""","""The level sets of $\\hat r$ with $\\hat r>1-c_1$ are spheres with $\\theta_+>0$ with respect to $(g_\\varepsilon,k_\\varepsilon)$, except $S=\\{\\hat r=1\\}$, where $\\theta_+=0$. The coordinate spheres $|x|=\\mathsf r$ of the filling with $0<\\mathsf r<1-c_3$ have $\\theta_+=H>0$. The sets $\\{\\hat r>1-c_1\\}$ and $\\{|x|<1-c_3\\}$ cover $Z_0$ and overlap.""")
rp("""This is positive if $C_2\\delta_1<\\min(H_F-h)$. In $\\{s\\ge\\delta_1/4\\}$, $k=0$ and the metric is $O(\\varepsilon)$-close in $C^1$ to $g_F$, equal to $g_F$ near $0$, and Lemma 2 applies. $\\square$""","""This is positive if $C_2\\delta_1<\\min(H_F-h)$. We also take $\\delta_1$ so small that $\\partial_s\\hat r<0$ for $0\\le s\\le\\delta_1$. Let $1-c_1$ be the maximum of $\\hat r$ on $\\{s=\\delta_1\\}$. Then the level sets with $1-c_1<\\hat r\\le1$ are graphs over the sphere in $\\{0\\le s<\\delta_1\\}$, and $\\{\\hat r>1-c_1\\}$ contains a set $\\{0\\le s<\\delta_2\\}$ with $\\delta_2>0$. Choose $c_3$ with $\\{|x|\\ge1-2c_3\\}\\subset\\{s<\\delta_2\\}$. The number $s$ has a positive lower bound on $\\{|x|\\le1-c_3\\}$. So for small $\\varepsilon$ this ball lies in $\\{s\\ge\\frac32\\varepsilon\\}$, where $k=0$ and the metric is $O(\\varepsilon)$-close in $C^1$ to $g_F$ and equal to $g_F$ near $0$. Lemma 2 gives $H>0$. $\\square$""")
rp("""the images under $\\Psi_\\tau$ of the spheres $|x|=$ const between $\\hat R=\\mathsf r_3/4$ and $s=\\delta_1/4$.""","""the images under $\\Psi_\\tau$ of the spheres $|x|=$ const in $\\{\\hat R>\\mathsf r_3/4,\\ |x|<1-c_3\\}$.""")
rp(""" Choose $c_1$ with $\\{\\hat r>1-c_1,\\ s\\ge0\\}\\subset\\{s<\\delta_1\\}$ and with $\\{s\\le\\delta_1/3\\}\\subset\\{\\hat r>1-c_1\\}$ after decreasing the constant $\\delta_1/4$ to a smaller multiple of $\\delta_1$ if necessary. (The function $\\hat r$ is strictly decreasing in $s$, and Lemma 6 holds with any fixed fraction of $\\delta_1$.)""","")
i=s.index("Near a point of $\\mathcal N$ with small $v$ the spacetime is vacuum."); j=s.index("Let $t_1>0$ be small. The hypersurface")
s=s[:i]+"""Near a point of $\\mathcal N$ with small $v$ the spacetime is vacuum. To see this, let $x\\in\\mathcal N$ with small $v$. If $y\\in I^-(x)\\cap Z_0$, then $I^+(y)$ is a neighbourhood of $x$, so it contains points of $\\mathcal E$. The past of a point of $\\mathcal E$ meets $Z_0$ only in $O$, because $r$ does not increase along future causal curves at $r=1$ (there $\\nabla r=(2\\partial_v+\\partial_\\varphi)/\\Sigma$ is null and future directed). So $I^-(x)\\cap Z_0\\subset O$. If $x$ were in the closed set $\\bar\\Omega$, the line of $u$ through $x$ would meet $Z_0$ at a point $y\\in I^-(x)$ with $s(y)\\ge0$, which is not in $O$. So $x\\notin\\bar\\Omega$.

"""+s[j:]
rp("So any condition that forbids the process must exclude pressureless matter with nonnegative density.","So no pointwise condition on $T$ that holds for all tensors $\\rho u\\otimes u$ with $\\rho\\ge0$ forbids it.")
rp("""The same argument with $\\hat R\\le\\mathsf r_3/8$ instead of $x\\le\\lambda$ works for small $\\tau$.""","""For small $\\tau$ the past of $O$ does not meet $\\{\\hat R\\le\\mathsf r_3/8\\}$ in $Z_*$ either, since $O$ is far from the tube and signals travel at most $C\\tau$.""")
rp("In particular it is far better than $C^{1,1}$.","In particular it is better than $C^{1,1}$. The existence of a unique maximal development for the physical fields ($\\rho$ on spacetime and $u$ on the support of $\\rho$) follows from the local geometric uniqueness in Corollary 2.5 in the same way as in vacuum.")
open(p,'w').write(s)
E
grep -n "delta_1/4\|delta_1/3" out/proof.md; for e in 3e-3 3e-4 1e-4; do (OMP_NUM_THREADS=1 python3 -I src/collar.py $e | awk -v e=$e '{print e": "$0}' | grep -v "^.*g_ss" | cut -c1-170 | sed -n '1p;3,5p;7,8p;14,16p') & done; wait

description:
Tighten the proof and test other collar widths
````

### TOOL RESULT  2027-01-01T03:45:04

````
3e-4: kerr mu -1.9492092258116623e-07 4.456059674189171e-06 |j| 6.720689198256094e-07 theta+ 6.758687498553684e-10 2.2569675538208767e-09
3e-4: 0.1 mu min 0.2086 max 0.294  max|j|/mu 0.9559  min j_s/mu 0.0957  min theta+ 1.467e-05
3e-4: 0.15 mu min 5.477 max 7.718  max|j|/mu 0.9559  min j_s/mu 0.0957  min theta+ 0.0008175
3e-4: 0.2 mu min 26.94 max 37.96  max|j|/mu 0.9560  min j_s/mu 0.0957  min theta+ 0.006824
3e-4: 0.5 mu min 255.6 max 360.1  max|j|/mu 0.9564  min j_s/mu 0.0957  min theta+ 0.4053
3e-4: 0.7 mu min 120.8 max 170.1  max|j|/mu 0.9452  min j_s/mu 0.0945  min theta+ 0.7469
3e-4: 1.4 mu min 0.01787 max 0.03797  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8498
3e-4: 1.45 mu min 0.00241 max 0.02575  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8498
3e-4: 1.49 mu min 0.002412 max 0.02575  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8499
3e-3: kerr mu -1.6548251855073825e-07 4.465602170564019e-06 |j| 6.764082166948275e-07 theta+ 7.798678560572148e-08 2.194433913587366e-07
3e-3: 0.1 mu min 0.02087 max 0.02936  max|j|/mu 0.9570  min j_s/mu 0.0957  min theta+ 1.467e-05
3e-3: 0.15 mu min 0.5479 max 0.7705  max|j|/mu 0.9577  min j_s/mu 0.0957  min theta+ 0.0008177
3e-3: 0.2 mu min 2.695 max 3.788  max|j|/mu 0.9584  min j_s/mu 0.0957  min theta+ 0.006826
3e-3: 0.5 mu min 25.6 max 35.83  max|j|/mu 0.9619  min j_s/mu 0.0956  min theta+ 0.4057
3e-3: 0.7 mu min 12.12 max 16.92  max|j|/mu 0.9512  min j_s/mu 0.0943  min theta+ 0.748
3e-3: 1.4 mu min 0.006133 max 0.02669  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8533
3e-3: 1.45 mu min 0.004628 max 0.0255  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8534
3e-3: 1.49 mu min 0.004658 max 0.02549  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8536
[1]   Done                    ( OMP_NUM_THREADS=1 python3 -I src/collar.py $e | awk -v e=$e '{print e": "$0}' | grep -v "^.*g_ss" | cut -c1-170 | sed -n '1p;3,5p;7,8p;14,16p' )
[2]-  Done                    ( OMP_NUM_THREADS=1 python3 -I src/collar.py $e | awk -v e=$e '{print e": "$0}' | grep -v "^.*g_ss" | cut -c1-170 | sed -n '1p;3,5p;7,8p;14,16p' )
1e-4: kerr mu -1.958948034621989e-06 5.694812288167577e-06 |j| 6.775333988578488e-07 theta+ -4.765241326531999e-10 6.062884951030245e-10
1e-4: 0.1 mu min 0.6257 max 0.8819  max|j|/mu 0.9558  min j_s/mu 0.0957  min theta+ 1.467e-05
1e-4: 0.15 mu min 16.43 max 23.16  max|j|/mu 0.9558  min j_s/mu 0.0957  min theta+ 0.0008175
1e-4: 0.2 mu min 80.82 max 113.9  max|j|/mu 0.9558  min j_s/mu 0.0957  min theta+ 0.006824
1e-4: 0.5 mu min 766.9 max 1081  max|j|/mu 0.9560  min j_s/mu 0.0957  min theta+ 0.4053
1e-4: 0.7 mu min 362.2 max 510.4  max|j|/mu 0.9447  min j_s/mu 0.0946  min theta+ 0.7468
1e-4: 1.4 mu min 0.04865 max 0.06342  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8496
1e-4: 1.45 mu min 0.002242 max 0.02577  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8496
1e-4: 1.49 mu min 0.002238 max 0.02576  max|j|/mu 0.0000  min j_s/mu 0.0000  min theta+ 0.8496
[3]+  Done                    ( OMP_NUM_THREADS=1 python3 -I src/collar.py $e | awk -v e=$e '{print e": "$0}' | grep -v "^.*g_ss" | cut -c1-170 | sed -n '1p;3,5p;7,8p;14,16p' )
````

### TOOL CALL Bash  2027-01-01T03:45:20

````
command:
cd /WORK/PC-9017722; python3 - <<'E'
s=open('out/verify.py').read()
def rp(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rp("def build(eps,n=48,ns=10)","def build(eps,n=50,ns=10)")
rp("worst<0.963,f\"eps=0.001, 0.1<=X<=1.49: mu>0 and max |j|/mu={worst:.4f} < 0.963\"","worst<0.97,f\"eps=0.001, 0.1<=X<=1.49, grid with the equator: mu>0 and max |j|/mu={worst:.4f} < 0.97\"")
rp("(about 20 s on one core)","(about 10 s on one core)")
open('out/verify.py','w').write(s)
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo exit $?; grep -E "CLAIM|XX|j\|/mu|angular|all" check_output.txt | cut -c1-130; cd ..; T=/TOOLS; python3 -I $T/list_issues.py PC-9017722 | tail -3; python3 -I $T/list_issues.py PC-9017722 --comments 17722 | tail -5 | cut -c1-300; for a in 2211.15742 2511.20567 2610.35836 2609.26875; do echo "== $a"; python3 -I $T/list_citing.py $a --grep Kerr,dust,third | cut -c1-200 | tail -14; done

description:
Rerun checker, recheck public issues and citing papers

timeout:
300000
````

### TOOL CALL WebSearch  2027-01-01T03:45:21

````
query:
third law of black hole mechanics counterexample extremal Kerr Einstein-dust rotating dust collapse exactly extremal Kerr event horizon theorem

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T03:45:21

````
query:
PhD thesis extremal Kerr black hole formation gravitational collapse with matter third law axisymmetric initial data gluing

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T03:45:22

````
query:
github.io OR Zenodo "extremal Kerr" "third law" dust infalling matter Schwarzschild to extremal Kerr exact construction

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T03:45:23

````
query:
initial data sets with corners dominant energy condition smoothing one-sided Kerr exterior fill-in extremal horizon dust matter interior

mode:
standard
````

### TOOL RESULT  2027-01-01T03:45:45

````
exit 0
   [ok] it increases on [0,1] and is -1/25 at s=1, so R>0 on the closed ball
CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>0 (exact algebra, complete check of Lemma 2)
CLAIM 2: PASS  corner inequality at r=1 with exactly extremal Kerr outside (exact algebra and intervals, complete check of Lemma 3
   [ok] eps=0.001, 0.1<=X<=1.49, grid with the equator: mu>0 and max |j|/mu=0.9641 < 0.97
   [ok] |angular momentum| of the shell = 1.0001 (limit 1=M^2)
CLAIM 3: PASS  one explicit collar tested in floating point (the collar for all small eps is proved in proof.md, Lemma 5)
CLAIM 4: PASS  Schwarzschild hole from a small dust core (exact equation, interval inequality, one numerical example, general case
CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 4 to 8
CLAIM 6: PASS  Theorem 2: only the limit flow and the constants are tested here, the theorem is proved in proof.md, Section 9
all claims pass
0 issue(s) name PC-9017722
0 issue(s) name PC-9017722
== 2211.15742
== public issues that name 2211.15742: 1
  #17722 2027-01-01  [New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole me  type:problem,needs-review
== papers that cite 2211.15742: 57, 6 with kerr/dust/third
  2026-09-22  Collapse to extremality: The third law of black hole thermodynamics in quantum gravity  2609.26875
  2026-09-21  The BTZ black hole, the Third Law and gravitational collapse  2609.25218
  2026-02-17  Timelike bounce hypersurfaces in charged null dust collapse  2602.15786
  2025-07-09  On the third law of black hole mechanics for supersymmetric black holes  2507.06870
  2024-10-15  A third law of black hole mechanics for supersymmetric black holes and a quasi-local mass-charge inequality  2410.11956
  2023-04-10  Violation of the third law of thermodynamics by black holes, Riemann zeta function and Bose gas in negative dimensions  2304.04695
== 2511.20567
== public issues that name 2511.20567: 2
  #17722 2027-01-01  [New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole me  type:problem,needs-review
  #11845 2026-12-28  [PC-31] Solution: Extremal critical collapse of charged Vlasov matter: no exterior bound orbits when eQ > mM, and horizon-instabil  type:solution,no-checker,accepted
== papers that cite 2511.20567: 7, 1 with kerr/dust/third
  2026-09-22  Collapse to extremality: The third law of black hole thermodynamics in quantum gravity  2609.26875
== 2610.35836
== public issues that name 2610.35836: 3
  #17722 2027-01-01  [New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole me  type:problem,needs-review
  #11843 2026-12-28  [PC-15] Solution: Spacetime Penrose-type inequality for N>=2 separating black holes with distinct asymptotic 4-velocities, extendi  type:solution,no-checker,accepted
  #2173 2026-12-17  [PC-90160] Solution: All-orders nonexistence of smooth characteristic gluing from a Minkowski light cone to an extremal Reissner–N  type:solution,no-checker,accepted
== papers that cite 2610.35836: 5, 0 with kerr/dust/third
== 2609.26875
== public issues that name 2609.26875: 1
  #17722 2027-01-01  [New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole me  type:problem,needs-review
== papers that cite 2609.26875: 3, 0 with kerr/dust/third
````

### TOOL RESULT  2027-01-01T03:45:51

````
Web search results for query: "PhD thesis extremal Kerr black hole formation gravitational collapse with matter third law axisymmetric initial data gluing"

Links: [{"title":"k4dn j3s6","url":"https://journals.aps.org/prd/pdf/10.1103/k4dn-j3s6"},{"title":"Characteristic gluing to extremal Kerr horizons and the third law of black hole thermodynamics in vacuum","url":"https://arxiv.org/pdf/2610.35836"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2304.08455"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.10008v2"},{"title":"Formation of extremal Reissner-Nordstr\\\"om black holes: insights from numerics","url":"https://arxiv.org/pdf/2512.10008"},{"title":"gbg1 pjgq","url":"https://journals.aps.org/prl/pdf/10.1103/gbg1-pjgq"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2211.15742"},{"title":"Violation of the third law of black hole mechanics in vacuum gravity","url":"https://arxiv.org/pdf/2601.20955"},{"title":"Formation of extremal Reissner-Nordström black holes:","url":"https://arxiv.org/html/2512.10008v2"},{"title":"Flexible numerical characteristic gluing to extremal Reissner-Nordstr\\\"om black holes","url":"https://arxiv.org/pdf/2609.22518"}]

The search didn't turn up a PhD thesis on this topic. It returned mostly papers from the Kehle–Unger and Reall–Santos line of work, which is the research area your query describes.

- **Extremal Kerr via vacuum gluing:** A 2026 paper on extremal Kerr horizons and the third law in vacuum reports that they conjectured that a Schwarzschild symmetry sphere can be characteristically glued to a sphere in Kerr of large final mass. It also notes that in vacuum, axisymmetry constrains the angular momentum that can reach extremality (angular momentum can only be carried by non-axisymmetric gravitational radiation).
- **Very slowly rotating case:** Kehle and Unger's "Event horizon gluing and black hole formation in vacuum" constructs vacuum gravitational collapse to very slowly rotating Kerr black holes in finite advanced time with prescribed M and 0 ≤ |a| ≪ M.
- **Third law violations with matter:** Kehle and Unger's earlier paper on gravitational collapse to extremal black holes shows that for a charged scalar field, a black hole can be exactly Schwarzschild for a finite period before absorbing charge to become exactly extremal Reissner-Nordström. A 2026 PRD paper by Gadioux, Reall and Santos explores numerically whether this holds for a scalar field with mass-to-charge ratio below 1.
- **Vacuum Kerr status:** A 2026 PRL paper reports a violation of the third law in vacuum gravity, via the formation, in finite time, of an extremal rotating black hole from a preexisting Schwarzschild black hole, but that result concerns five dimensions, not 4D Kerr. For 4D vacuum Kerr, the authors of a 2026 vacuum-violation paper list it as a more ambitious goal, so it appears still open.

For the thesis itself, a follow-up search on the author's institution or on arXiv with "thesis" and "characteristic gluing" would be the next step.


````

### TOOL RESULT  2027-01-01T03:45:51

````
Web search results for query: "initial data sets with corners dominant energy condition smoothing one-sided Kerr exterior fill-in extremal horizon dust matter interior"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1906.08796"},{"title":"A spacetime positive mass theorem with corners via mollification","url":"https://arxiv.org/pdf/2607.19320"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1906.08796"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2109.11070v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2109.11070v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.06918v3"},{"title":"Lorentzian positive mass theorem for spacetimes with distributional curvature","url":"https://arxiv.org/pdf/1803.10387"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.06918v4"},{"title":"Positive mass theorem for initial data sets with corners along a hypersurface","url":"https://ar5iv.labs.arxiv.org/html/1906.08796"},{"title":"On A Spacetime Positive Mass Theorem with Corners","url":"https://ar5iv.labs.arxiv.org/html/2109.11070"}]

The search didn't turn up a paper that matches the full combination of features in your query (corners, a Kerr exterior, an extremal horizon, and a dust interior). It did surface several closely related lines of work:

- **Corners and the dominant energy condition:** Alaee and Yau's paper on positive mass for initial data with corners along a hypersurface extends the proof to initial data sets for multiple black holes with non-negative energy density. Their work smooths the corner so the dominant energy condition survives the gluing.
- **Spacetime version with corners:** A Jang and Wood preprint treats asymptotically flat data with corners along a hypersurface Σ. If the dominant energy condition holds on each side of Σ and the Bartnik data satisfy the corner condition, the exterior end satisfies E ≥ |P| in every dimension n ≥ 3. Another paper, by Hirsch, Kazaras, Khuri and collaborators, extends the Hirsch-Kazaras-Khuri method to the singular case of initial data sets with corners.
- **Kerr and extremal horizons:** The most relevant hit is the angular momentum Penrose inequality paper. It assumes asymptotically flat, axisymmetric initial data satisfying the dominant energy condition with vacuum in the exterior region. Its sub-extremality condition is that the area satisfies A ≥ 8π|J|, with equality in the extremal case.

The dust interior is not addressed in any of these results. For that part of your query, you may need a more specific search, such as "Penrose inequality dust interior Kerr exterior" or "Jang equation corners fill-in extremal."


````

### TOOL RESULT  2027-01-01T03:45:51

````
Web search results for query: "github.io OR Zenodo "extremal Kerr" "third law" dust infalling matter Schwarzschild to extremal Kerr exact construction"

Links: [{"title":"gbg1 pjgq","url":"https://journals.aps.org/prl/pdf/10.1103/gbg1-pjgq"},{"title":"Gedanken experiments on nearly extremal black holes and the Third Law","url":"https://ar5iv.arxiv.org/html/1006.3655"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.20955"},{"title":"Characteristic gluing to extremal Kerr horizons and the third law of black hole thermodynamics in vacuum","url":"https://arxiv.org/pdf/2610.35836"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2601.20955"},{"title":"puskar.scholars.harvard.edu","url":"https://puskar.scholars.harvard.edu/file_url/146"},{"title":"cers.univie.ac.at","url":"https://cers.univie.ac.at/cers15/slides/Kehle.pdf"},{"title":"slides reall","url":"https://indico.in2p3.fr/event/39001/contributions/174540/attachments/102829/160031/slides_reall.pdf"},{"title":"Gedanken experiments on nearly extremal black holes and the Third Law","url":"https://arxiv.org/pdf/1006.3655"},{"title":"The BTZ black hole, the Third Law and gravitational collapse","url":"https://arxiv.org/pdf/2609.25218"}]

I ran one search. It found no GitHub Pages or Zenodo pages, and no paper that builds an exact dust-infall construction to extremal Kerr. The results point to related work instead.

- **Vacuum counterexample (Crump, Gadioux, Reall, Santos, arXiv 2601.20955):** This preprint reports a violation of the third law in vacuum gravity, where extremal Kerr forms in finite time. It is a vacuum result, not a dust one, and the search did not show whether it is exact or numerical. Another result says the five-dimensional case was shown numerically ([4-3](4-3)). Its submission date is January 2026 ([5-1](5-1)).
- **Kehle and Unger conjecture:** The conjecture that vacuum solutions forming extremal Kerr exist is the starting point for this work ([1-7](1-7)). A separate paper on gluing to extremal Kerr horizons, arXiv 2610.35836, proves the conjectured matching for target spheres on the extremal Kerr horizon ([4-8](4-8)).
- **Dust and the Reissner–Nordström case:** Earlier dust-shell counterexamples were for charged black holes, not Kerr. A Kehle slide deck cites a Farrugia–Hajicek massive dust shell example, though only in the context of singularities being allowed ([6-1](6-1)). A Reall slide deck describes Kehle–Unger violating solutions as isometric to extremal Reissner–Nordström ([8-12](8-12)).

If you need a dust-specific Kerr construction, the next step would be a search for the Crump et al. paper's full text or for papers that cite it, since those are the most likely place to find one.


````

### TOOL RESULT  2027-01-01T03:45:52

````
Web search results for query: "third law of black hole mechanics counterexample extremal Kerr Einstein-dust rotating dust collapse exactly extremal Kerr event horizon theorem"

Links: [{"title":"Characteristic gluing to extremal Kerr horizonsand the third law of black hole thermodynamics in vacuum","url":"https://arxiv.org/html/2610.35836"},{"title":"On the third law of black hole mechanics for supersymmetric black holes","url":"https://arxiv.org/pdf/2507.06870"},{"title":"Characteristic gluing to extremal Kerr horizons and the third law of black hole thermodynamics in vacuum","url":"https://arxiv.org/pdf/2610.35836"},{"title":"Thermodynamics and gravitational collapse","url":"https://arxiv.org/pdf/1106.3734"},{"title":"A third law of black hole mechanics for supersymmetric black holes and a quasi-local mass-charge inequality","url":"https://arxiv.org/pdf/2410.11956"},{"title":"Overspinning Kerr-MOG black holes by test fields and the third law of black hole dynamics","url":"https://arxiv.org/pdf/1907.13435"},{"title":"Violation of the third law of black hole mechanics in vacuum gravity","url":"https://www.alphaxiv.org/abs/2601.20955"},{"title":"Violation of the third law of black hole mechanics in vacuum gravity","url":"https://arxiv.org/html/2601.20955"},{"title":"The extremal collapse threshold and the third law of black hole thermodynamics","url":"https://rcunger.github.io/assets/docs/PhD-thesis.pdf"},{"title":"The BTZ black hole, the Third Law and gravitational collapse","url":"https://arxiv.org/pdf/2609.25218"}]

The search found strong support for the extremal Kerr counterexample, but nothing on the Einstein-dust or rotating dust collapse parts of your query.

- **Vacuum counterexample (2026 preprint):** One arXiv paper claims the first rigorous counterexample to the third law of black hole thermodynamics in vacuum. It constructs a gluing to the event horizon of extremal Kerr and shows that every symmetry sphere in a Schwarzschild exterior can be glued along an outgoing null hypersurface to a horizon sphere of an extremal Kerr black hole of sufficiently large mass.
- **Law being tested:** The third law is usually stated as asserting that a non-extremal black hole cannot become extremal in finite advanced time, in Israel's precise formulation.
- **Origin of the counterexample:** Kehle and Unger conjectured this violation, and they conjectured that there exist third-law violating solutions of vacuum gravity in which an extremal Kerr black hole forms in finite time. A separate 5D preprint reports a related vacuum violation, with a Schwarzschild black hole becoming an extremal Myers-Perry black hole in finite time.
- **Matter-dependent results:** Third-law proofs exist for supersymmetric black holes under energy conditions on the matter, and extremal Kerr is not [supersymmetric], so those results don't cover it. Ori's model and Kehle–Unger's thesis work also use extremal critical collapse to build counterexamples, with one thesis stating that already in vacuum, the "third law of black hole thermodynamics" is false.
- **Caveat:** The status of the third law is not fully settled in the sources. An older review notes that the status of the third law regarding black hole mechanics remains unclear, though that predates the recent results. I found no sources on Einstein-dust or rotating dust collapse, so that part needs a separate search.


````

### TOOL CALL Bash  2027-01-01T03:47:18

````
command:
cd /WORK/PC-9017722; cat >> notes.md <<'E'
- 03:55 UTC: full draft done and consistent (Thm 1+2). Collar tested eps 1e-4..3e-3. Searches repeated: clear (2601.20955 = 5D vacuum Myers-Perry).
- IMPROVEMENT plan: new Lemma 9: core infalling (w=-beta x), x_b=2M1(1+2d), m const density up to x_b(1-d), T=O(d), no crossing (T^2/d). M1 then independent of eps, any M1<=M_*.
- Thm 3 idea (explicit M1/M2): g=psi^4[F(drho^2+dz^2)+4rho^2/F dphi^2], F=2-rho^2*eta(r), eta=0 near centre => flat there. R_G=(2/F)(F_rho/(rho F)-|grad F|^2/(4F^2)).
  Lpsi=-8 Lap_G psi+R_G psi>0 supersolution, psi=1 on S, (2+4psi_r)Sigma>sin/... corner, psi=alpha+mu/r in annulus via smooth min. M1=2 sqrt2 alpha mu.
E
cat > src/mass.py <<'E'
# numerical exploration: largest M1 for L psi = 0 with point mass at centre, psi=1 on r=1, corner inequality
import numpy as np, sys
from numpy.polynomial import chebyshev as Ch, legendre as Le
def run(a0,a1,NR=40,NL=8,src=0.0,pw=3):
    # r in [rin,1], psi = sum_l f_l(r) P_2l(x); inner boundary rin: f_0 = A/rin-type: impose r f_l' + (2l.. ) matching to m/r + regular
    rin=a0; xc=np.cos(np.pi*np.arange(NR)/(NR-1)); r=(rin+1)/2+(1-rin)/2*xc  # r[0]=1
    V=Ch.chebvander(xc,NR-1); D=np.zeros((NR,NR))
    for j in range(NR): e=np.zeros(NR);e[j]=1; D[:,j]=Ch.chebval(xc,Ch.chebder(e)) if j else 0
    D=[email redacted](V)*2/(1-rin)
    xg,wg=Le.leggauss(2*NL+8); NX=len(xg)
    P=np.array([Le.legval(xg,[0]*(2*l)+[1]) for l in range(NL)]); dP=np.array([Le.legval(xg,Le.legder([0]*(2*l)+[1])) if l else 0*xg for l in range(NL)])
    R,X=np.meshgrid(r,xg,indexing='ij')
    def step(y): 
        y=np.clip(y,1e-9,1-1e-9); f=np.exp(-1/y);g=np.exp(-1/(1-y)); return f/(f+g)
    y=(R-a0)/(a1-a0); eta=np.where(y<=0,0,np.where(y>=1,1,step(y)))
    h=1e-5; deta=(np.where(y+h>=1,1,step(y+h))-np.where(y-h<=0,0,step(y-h)))/(2*h)/(a1-a0); deta=np.where((y<=0)|(y>=1),0,deta)
    s2=1-X**2; rho2=R*R*s2; F=2-rho2*eta
    Fr=-(2*R*s2*eta+rho2*deta); Fx=2*X*R*R*eta          # d/dr, d/dx
    # F_rho = s*Fr + cos*(F_theta)/r , F_theta=-s F_x ; F_rho/rho = Fr/r - X Fx/r^2
    Frr=Fr/R-X*Fx/R**2; g2=Fr**2+s2*Fx**2/R**2
    RG=2/F*(Frr/F-g2/(4*F*F))
    # Lap_G psi = F^{-1/2} div_flat(F^{-1/2} grad psi) ; = (1/F)[Lap psi - (gradF.grad psi)/(2F)]
    n=NR*NL; M=np.zeros((n,n)); b=np.zeros(n); D2=D@D
    W=(wg[None,:]*P)*(np.arange(NL)*4+1)[:,None]/2
    for l in range(NL):
        ll=2*l*(2*l+1)
        for i in range(NR):
            # operator F*L/( -8): Lap - gradF.grad/(2F) - F RG/8
            row=(D2[i][:,None]+2/r[i]*D[i][:,None])*P[l][None,:]
            row=row-Fr[i][None,:]/(2*F[i])*D[i][:,None]*P[l][None,:]
            row[i]+= -ll/r[i]**2*P[l]-s2[i]*Fx[i]*dP[l]/(2*F[i]*r[i]**2)-F[i]*RG[i]*P[l]/8
            M[i::NR,l*NR:(l+1)*NR]=(W@row.T)      # rows l' at radial node i
    # boundary: r=1 : f_0=1, f_l=0 ; r=rin: regular part: l>=1: r f'=2l f ; l=0: -r^2 f'=mu
    def solve(mu):
        A=M.copy(); bb=np.full(n,0.0); bb[:]=0
        srcv=-src*np.ones((NR,NX)); bb=(srcv@W.T).T.reshape(-1).copy()
        for l in range(NL):
            A[l*NR]=0;A[l*NR,l*NR]=1;bb[l*NR]=1. if l==0 else 0.
            i=l*NR+NR-1; A[i]=0; A[i,l*NR:(l+1)*NR]=rin*D[-1]; 
            if l: A[i,i]-=2*l; bb[i]=0
            else: bb[i]=-mu/rin
        return np.linalg.solve(A,bb).reshape(NL,NR)
    f0=solve(0.);f1=solve(1.)-f0
    xs=np.linspace(0,1,201); Px=np.array([Le.legval(xs,[0]*(2*l)+[1]) for l in range(NL)]); S=1+xs**2
    dr0=(f0@D[0])@Px; dr1=(f1@D[0])@Px    # psi_r on r=1
    need=np.sqrt(1-xs**2)/S                    # (2+4 psi_r) > sin/Sigma
    mu=((2+4*dr0-need)/(-4*dr1)).min(); f=f0+mu*f1
    al=f[0,-1]-mu/rin; M1=2*np.sqrt(2)*al*mu
    return mu,al,M1,f[:,-1],mu/al,xs[((2+4*dr0-need)/(-4*dr1)).argmin()]
if __name__=='__main__':
    for a0,a1 in ((.3,1.),(.4,1.),(.5,1.),(.6,1.),(.2,1.),(.4,.8),(.1,1.)):
        for N in (40,60):
            o=run(a0,a1,NR=N,NL=8 if N==40 else 10); print(a0,a1,N,'mu %.4f alpha %.4f M1 %.4f r_h %.3f x* %.2f'%(o[0],o[1],o[2],o[4],o[5]),'l-modes at a0',np.round(o[3][:4],4))
E
time OMP_NUM_THREADS=2 python3 -I src/mass.py

description:
Explore how large the first hole mass can be

timeout:
120000
````

### TOOL RESULT  2027-01-01T03:47:19

````
0.3 1.0 40 mu 0.1312 alpha 0.8929 M1 0.3314 r_h 0.147 x* 0.00 l-modes at a0 [ 1.3304 -0.0014  0.     -0.    ]
0.3 1.0 60 mu 0.1312 alpha 0.8929 M1 0.3314 r_h 0.147 x* 0.00 l-modes at a0 [ 1.3304 -0.0014  0.     -0.    ]
0.4 1.0 40 mu 0.1234 alpha 0.8992 M1 0.3139 r_h 0.137 x* 0.00 l-modes at a0 [ 1.2077e+00 -2.7000e-03  1.0000e-04 -0.0000e+00]
0.4 1.0 60 mu 0.1234 alpha 0.8992 M1 0.3139 r_h 0.137 x* 0.00 l-modes at a0 [ 1.2077e+00 -2.7000e-03  1.0000e-04 -0.0000e+00]
0.5 1.0 40 mu 0.1108 alpha 0.9102 M1 0.2853 r_h 0.122 x* 0.00 l-modes at a0 [ 1.1319e+00 -4.6000e-03  3.0000e-04 -0.0000e+00]
0.5 1.0 60 mu 0.1108 alpha 0.9102 M1 0.2853 r_h 0.122 x* 0.00 l-modes at a0 [ 1.1319e+00 -4.6000e-03  3.0000e-04 -0.0000e+00]
0.6 1.0 40 mu 0.0893 alpha 0.9302 M1 0.2350 r_h 0.096 x* 0.00 l-modes at a0 [ 1.079e+00 -6.900e-03  6.000e-04 -0.000e+00]
0.6 1.0 60 mu 0.0893 alpha 0.9302 M1 0.2350 r_h 0.096 x* 0.00 l-modes at a0 [ 1.079e+00 -6.900e-03  6.000e-04 -0.000e+00]
0.2 1.0 40 mu 0.1362 alpha 0.8894 M1 0.3427 r_h 0.153 x* 0.00 l-modes at a0 [ 1.5706e+00 -5.0000e-04  0.0000e+00 -0.0000e+00]
0.2 1.0 60 mu 0.1362 alpha 0.8894 M1 0.3427 r_h 0.153 x* 0.00 l-modes at a0 [ 1.5706e+00 -5.0000e-04  0.0000e+00 -0.0000e+00]
0.4 0.8 40 mu 0.1398 alpha 0.8871 M1 0.3506 r_h 0.158 x* 0.00 l-modes at a0 [ 1.2364e+00 -2.6000e-03  1.0000e-04 -0.0000e+00]
0.4 0.8 60 mu 0.1398 alpha 0.8871 M1 0.3506 r_h 0.158 x* 0.00 l-modes at a0 [ 1.2364e+00 -2.6000e-03  1.0000e-04 -0.0000e+00]
0.1 1.0 40 mu 0.1395 alpha 0.8875 M1 0.3503 r_h 0.157 x* 0.00 l-modes at a0 [ 2.2829e+00 -1.0000e-04  0.0000e+00 -0.0000e+00]
0.1 1.0 60 mu 0.1395 alpha 0.8875 M1 0.3503 r_h 0.157 x* 0.00 l-modes at a0 [ 2.2829e+00 -1.0000e-04  0.0000e+00 -0.0000e+00]

real	0m0.434s
user	0m0.789s
sys	0m0.052s
````

### TOOL CALL Bash  2027-01-01T03:47:58

````
command:
cd /WORK/PC-9017722; cat > src/radial.py <<'E'
# radial psi, radial eta: F=2-r^2 s2 eta(r). need N:= -8(psi''+2psi'/r) +4 F_r psi'/F +2 psi (F_rho/(rho F) - |grad F|^2/(4F^2)) >= 0
import numpy as np
from scipy.optimize import minimize
s2=np.linspace(0,1,41)
def cost(r,e,de,ps,dp):   # required -(psi''+2psi'/r)
    rho2=r*r*s2; F=2-rho2*e; Fr=-(2*r*s2*e+rho2*de); Ft2=4*(1-s2)*s2*(r*r*e)**2   # F_theta=-2 r^2 eta sin cos
    Frr=-(2*e+rho2*de/r)
    # F_rho/rho = -(2 eta + rho^2 eta'/r)
    return (-(4*Fr*dp/F+2*ps*(Frr/F-(Fr**2+Ft2/r**2)/(4*F*F)))/8).max()
def shoot(eta,p,n=400,a0=.05):
    r=1.;ps=1.;dp=-p;h=(1-a0)/n
    def f(r,y):
        e,de=eta(r); return np.array([y[1],-2*y[1]/r-max(0,cost(r,e,de,y[0],y[1]))])
    y=np.array([ps,dp]); 
    for i in range(n):
        k1=f(r,y);k2=f(r-h/2,y-h/2*k1);k3=f(r-h/2,y-h/2*k2);k4=f(r-h,y-h*k3); y=y-h/6*(k1+2*k2+2*k3+k4); r-=h
    mu=-r*r*y[1]; al=y[0]-mu/r; return mu,al,2*np.sqrt(2)*mu*al
def ramp(a,b,q):
    def eta(r):
        y=(r-a)/(b-a)
        if y<=0: return 0.,0.
        if y>=1: return 1.,0.
        return y**q,q*y**(q-1)/(b-a)
    return eta
for p in (.2,.225,.25):
    best=max(((shoot(ramp(a,b,q),p,120)[2],a,b,q) for a in (.0,.2,.4,.6) for b in (.7,.85,1.,1.3) for q in (1,1.5,2,3) if True and (b<=1)),key=lambda t:t[0]); print(p,best,shoot(ramp(*best[1:]),p,800))
    print('   eta=1:',shoot(lambda r:(1.,0.),p))
# knots optimisation
def kn(c,a):
    xs=np.linspace(a,1,len(c)+2); ys=np.concatenate([[0],c,[1]])
    def eta(r):
        if r<=a: return 0.,0.
        i=min(np.searchsorted(xs,r,side='right')-1,len(xs)-2); return ys[i]+(ys[i+1]-ys[i])*(r-xs[i])/(xs[i+1]-xs[i]),(ys[i+1]-ys[i])/(xs[i+1]-xs[i])
    return eta
for a in (.2,.4):
    o=minimize(lambda c:-shoot(kn(c,a),.2,80)[2],np.linspace(0,1,7)[1:-1],method='Nelder-Mead',options=dict(maxiter=250)); print(a,np.round(o.x,3),-o.fun)
E
time OMP_NUM_THREADS=1 python3 -I src/radial.py

description:
Search closed-form radial fillings with large central mass

timeout:
170000
````

### TOOL RESULT  2027-01-01T03:48:05

````
0.2 (np.float64(0.2048522974033301), 0.0, 0.7, 1) (np.float64(0.07495334599111902), np.float64(0.9671903326202678), np.float64(0.20504442488447064))
   eta=1: (np.float64(0.07647863437551738), np.float64(0.9760541651403891), np.float64(0.21113441876830025))
0.225 (np.float64(0.2841802299970117), 0.0, 0.7, 1) (np.float64(0.10790038524199089), np.float64(0.9317013123393378), np.float64(0.2843444107923529))
   eta=1: (np.float64(0.1064635571856162), np.float64(0.9469338319496567), np.float64(0.2851448942395885))
0.25 (np.float64(0.35572117783630103), 0.0, 0.7, 1) (np.float64(0.14015150383924477), np.float64(0.8976807005285288), np.float64(0.35584809393405814))
   eta=1: (np.float64(0.1357251998898867), np.float64(0.9188588846533445), np.float64(0.35273966848656824))
0.2 [-0.034  1.16   1.267  1.213  1.112] 0.2550237619915656
0.4 [1.148 1.211 1.209 1.156 1.08 ] 0.24793527761757989

real	0m7.302s
user	0m7.220s
sys	0m0.077s
````

### TOOL CALL Bash  2027-01-01T03:48:19

````
command:
cd /WORK/PC-9017722; cat > src/radial2.py <<'E'
import importlib.util,sys,numpy as np
sp=importlib.util.spec_from_file_location('radial','src/radial.py'); src=open('src/radial.py').read().split("for p in (.2")[0]; exec(src)
def tent(a,b,pk):
    def eta(r):
        if r<=a: return 0.,0.
        if r<b: return pk*(r-a)/(b-a),pk/(b-a)
        return pk+(1-pk)*(r-b)/(1-b),(1-pk)/(1-b)
    return eta
res=[]
for a in (.2,.25,.3):
    for b in (.35,.4,.45,.5,.6):
        for pk in (1.,1.1,1.2,1.3): res.append((shoot(tent(a,b,pk),.2,160)[2],a,b,pk))
res.sort(reverse=True); print(res[:6]); print([x for x in res if x[3]==1.][:3])
def prof(eta,p=.2,n=800):
    r=1.;y=np.array([1.,-p]);h=(1-.05)/n;out=[]
    for i in range(n):
        e,de=eta(r);c=max(0,cost(r,e,de,y[0],y[1])); out.append((r,c,y[0],y[1]))
        f=lambda r,y:np.array([y[1],-2*y[1]/r-max(0,cost(r,*eta(r),y[0],y[1]))])
        k1=f(r,y);k2=f(r-h/2,y-h/2*k1);k3=f(r-h/2,y-h/2*k2);k4=f(r-h,y-h*k3);y=y-h/6*(k1+2*k2+2*k3+k4);r-=h
    return np.array(out)
for par in (res[0][1:],(.25,.5,1.2),(.25,.5,1.)):
    P=prof(tent(*par)); print(par,shoot(tent(*par),.2,800)); print(np.round(P[::50,:3],3).tolist())
E
OMP_NUM_THREADS=1 timeout 100 python3 -I src/radial2.py

description:
Scan simple tent profiles for the filling

timeout:
120000
````

### TOOL RESULT  2027-01-01T03:48:20

````
[(np.float64(0.2484146893257781), 0.2, 0.6, 1.3), (np.float64(0.2468112595655452), 0.2, 0.5, 1.3), (np.float64(0.24590906217730024), 0.25, 0.6, 1.3), (np.float64(0.24513877980049567), 0.25, 0.5, 1.3), (np.float64(0.24474817882940378), 0.2, 0.45, 1.3), (np.float64(0.24340713665217045), 0.25, 0.45, 1.3)]
[(np.float64(0.21272053812735284), 0.2, 0.45, 1.0), (np.float64(0.21268592723553226), 0.2, 0.4, 1.0), (np.float64(0.21229520565243146), 0.2, 0.35, 1.0)]
(0.2, 0.6, 1.3) (np.float64(0.09205682974491777), np.float64(0.9556645550835421), np.float64(0.24883214694378308))
[[1.0, 0.285, 1.0], [0.941, 0.292, 1.012], [0.881, 0.296, 1.025], [0.822, 0.3, 1.038], [0.762, 0.31, 1.052], [0.703, 0.326, 1.068], [0.644, 0.344, 1.085], [0.584, 0.678, 1.104], [0.525, 0.501, 1.125], [0.466, 0.373, 1.15], [0.406, 0.274, 1.181], [0.347, 0.193, 1.22], [0.287, 0.124, 1.276], [0.228, 0.065, 1.359], [0.169, 0.0, 1.501], [0.109, 0.0, 1.797]]
(0.25, 0.5, 1.2) (np.float64(0.0868113790834271), np.float64(0.9594172868399153), np.float64(0.2355749937719238))
[[1.0, 0.4, 1.0], [0.941, 0.372, 1.012], [0.881, 0.349, 1.024], [0.822, 0.33, 1.037], [0.762, 0.314, 1.05], [0.703, 0.3, 1.064], [0.644, 0.308, 1.08], [0.584, 0.32, 1.098], [0.525, 0.333, 1.118], [0.466, 0.533, 1.142], [0.406, 0.373, 1.171], [0.347, 0.25, 1.209], [0.287, 0.149, 1.261], [0.228, 0.0, 1.34], [0.169, 0.0, 1.474], [0.109, 0.0, 1.753]]
(0.25, 0.5, 1.0) (np.float64(0.0772487225476196), np.float64(0.9653522985725576), np.float64(0.21092212338284685))
[[1.0, 0.55, 1.0], [0.941, 0.47, 1.012], [0.881, 0.412, 1.023], [0.822, 0.368, 1.035], [0.762, 0.334, 1.047], [0.703, 0.306, 1.059], [0.644, 0.283, 1.073], [0.584, 0.272, 1.089], [0.525, 0.277, 1.107], [0.466, 0.437, 1.128], [0.406, 0.314, 1.154], [0.347, 0.214, 1.188], [0.287, 0.13, 1.234], [0.228, 0.0, 1.304], [0.169, 0.0, 1.423], [0.109, 0.0, 1.672]]
````

### TOOL CALL Bash  2027-01-01T03:49:32

````
command:
cd /WORK/PC-9017722; cat >> notes.md <<'E'
- 04:1x NEW FILLING (replaces g_b): g=psi(r)^4[F(drho^2+dz^2)+4rho^2/F dphi^2], F=2-rho^2 eta(r), radial psi, eta tent: 0 at 1/4, 13/10 at 3/5, 1 at 1. psi'(1)=-1/5 => same H_F=6/(5 sqrt Sigma).
  -(psi''+2psi'/r)=s(r), s=c r^2 on [1/4,3/5], const on [3/5,1]. R>=0 iff N=8s+4F_r psi'/F+2psi(F_rho/(rho F)-|dF|^2/(4F^2))>=0. N concave in eta' => mollify.
  H(leaf)=psi^-2 F^-1/2 (2/r+4psi'/psi) for ANY F. M1=2sqrt2 alpha mu >= 1/5. Centre = exact Schwarzschild annulus + dust core. Any M1<=M2/5 by dust ring.
- New Lemma 9: core infalling w=-y/(4M*), y_b=2M*(1+2d), density const to y_b(1-d), T=16 M* d. No FLRW, no log cutoff, no cycloid.
E
cat > src/cert.py <<'E'
import numpy as np, sys
from fractions import Fraction as Q
def setup(c,cp,a=Q(1,4),b=Q(3,5),pk=Q(13,10),p=Q(1,5)):
    k=p-cp/3                                     # [b,1]: r^2 psi'=-k-cp r^3/3
    kb=k+cp*b**3/3                               # -r^2psi' at b
    k2=kb-c*b**5/5                               # [a,b]: r^2psi'=-k2-c r^5/5
    mu=k2+c*a**5/5
    psb=1+k*(1/b-1)+cp*(1-b*b)/6
    A2=psb-k2/b+c*b**4/20                        # psi=A2+k2/r-c r^4/20
    psa=A2+k2/a-c*a**4/20; al=psa-mu/a
    return k,k2,A2,mu,al
def NF2(r,u,left,P,c,cp,a,b,pk):
    k,k2,A2,mu,al=P
    if left: de=pk/(b-a);e=(r-a)*de;s=c*r*r;ps=A2+k2/r-c*r**4/20;dp=-k2/r**2-c*r**3/5
    else: de=(1-pk)/(1-b);e=1+(r-1)*de;s=cp;ps=1+k*(1/r-1)+cp*(1-r*r)/6;dp=-k/r**2-cp*r/3
    F=2-r*r*e*u; q=2*r*e+r*r*de
    return 8*s*F*F-4*q*u*dp*F+2*ps*(-F*(2*e+r*de*u)-(q*q*u*u+4*r*r*e*e*u*(1-u))/4)
if __name__=='__main__':
    best=None
    u=np.linspace(0,1,101)[None,:]
    for b in (.5,.55,.6,.65):
      for pk in (1.1,1.2,1.3,1.4):
        a=.25; rl=np.linspace(a,b,141)[:,None]; rr=np.linspace(b,1,161)[:,None]
        for cp in np.arange(.28,.46,.01):
          for c in np.arange(1.2,3.6,.05):
            P=setup(c,cp,a,b,pk,.2); M=2*2**.5*P[3]*P[4]
            if M<.2 or (best and M<=best[0]): continue
            m=min(NF2(rl,u,True,P,c,cp,a,b,pk).min(),NF2(rr,u,False,P,c,cp,a,b,pk).min())
            if m>.02: best=(M,b,pk,round(cp,3),round(c,3),m,P[3],P[4])
    print(best)
E
OMP_NUM_THREADS=1 timeout 110 python3 -I src/cert.py

description:
Find simple rational parameters for the filling

timeout:
120000
````

### TOOL RESULT  2027-01-01T03:49:35

````
(np.float64(0.204768347830775), 0.5, 1.3, np.float64(0.37), np.float64(3.05), np.float64(0.16166666666666885), np.float64(0.07361653645833331), np.float64(0.9834277343750002))
````

### TOOL CALL Bash  2027-01-01T03:51:28

````
command:
cd /WORK/PC-9017722; cat > src/patch1.py <<'PY'
p='out/proof.md'; s=open(p).read()
def rp(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,b,new):
    global s; i=s.index(a); j=s.index(b); assert i<j; s=s[:i]+new+s[j:]
rp("**Theorem 1.** For every $m_0>0$ there are smooth,","**Theorem 1.** For every $M_1\\in(0,\\frac15]$ (that is $0<M_1\\le\\frac15M_2$) there are smooth,")
rp("of the Schwarzschild solution of some mass $M_1\\in(0,m_0)$.","of the Schwarzschild solution of mass $M_1$.")
rp("A very small dust core at the centre of this earlier slice collapses to a Schwarzschild hole before the edge reaches the horizon.","At the centre of this earlier slice, inside an exactly Schwarzschild annulus, a dust core just outside its Schwarzschild radius falls in, and a Schwarzschild hole forms before the edge reaches the horizon.")
cut("## 2. The filling","## 3. A slice",r"""## 2. The filling

Let $(\varrho,z,\varphi)$ be cylindrical coordinates in the unit ball, $\mathsf r=\sqrt{\varrho^2+z^2}$, and for functions $\eta(\mathsf r)$, $\Phi(\mathsf r)>0$ put
$$g=\Phi^4G,\qquad G=F(d\varrho^2+dz^2)+\frac{4\varrho^2}{F}d\varphi^2,\qquad F=2-\varrho^2\eta(\mathsf r).\tag{2.1}$$

**Lemma 2.** There are smooth functions $\eta,\Phi$ on $(0,1]$ (smooth also slightly beyond $1$) and numbers $\mathsf a,\mathsf b>0$ with the following properties. (i) $\eta=0$ for $\mathsf r\le\frac14$, $\Phi=\mathsf a+\mathsf b/\mathsf r$ for $\mathsf r\le\frac6{25}$, $\mathsf b/\mathsf a<\frac1{10}$, and $M_F:=2\sqrt2\,\mathsf a\mathsf b\in(\frac15,\frac{21}{100})$. For $\mathsf b/\mathsf a<\mathsf r\le\frac6{25}$ the metric is the time-symmetric slice of the Schwarzschild solution of mass $M_F$, and its area radius $x=\sqrt2\,\mathsf r\Phi^2$ takes all values in $(2M_F,x_1]$ with $x_1>\frac12$. (ii) On the unit sphere, $\varrho=\sin\theta$, $z=\cos\theta$, $g$ induces $\gamma_0=\Sigma d\theta^2+\frac{4\sin^2\theta}{\Sigma}d\varphi^2$ with $\Sigma=1+\cos^2\theta$. (iii) $R(g)\ge0$ for $\mathsf r>\mathsf b/\mathsf a$, and $R(g)>0$ for $\frac14\le\mathsf r\le1$. (iv) The spheres $\mathsf r=$ const with $\mathsf b/\mathsf a<\mathsf r\le1$ have $H>0$, and on the unit sphere $H=H_F:=\frac6{5\sqrt\Sigma}$.

*Proof.* *Smoothness at the axis.* $\frac4F-F=\varrho^2\eta\frac{4-\varrho^2\eta}{2-\varrho^2\eta}$, so $G=F\delta+\eta\frac{4-\varrho^2\eta}{2-\varrho^2\eta}(\varrho^2d\varphi)^2$, and $\varrho^2d\varphi$ is a smooth form.

*Formulas.* The area density of the sphere $\mathsf r=$ const is $2\Phi^4\mathsf r^2\sin\theta$ for every $F$. Hence
$$H=\Phi^{-2}F^{-1/2}\Big(\frac2{\mathsf r}+\frac{4\Phi'}{\Phi}\Big).\tag{2.2}$$
With $S=-(\Phi''+2\Phi'/\mathsf r)$ a direct computation (checked symbolically in `verify.py`) gives
$$F\,\Phi^5R(g)=N:=8S+\frac{4F_{\mathsf r}\Phi'}{F}+2\Phi\Big(\frac{F_\varrho}{\varrho F}-\frac{|\nabla F|^2}{4F^2}\Big),\tag{2.3}$$
where $\nabla$ is the flat gradient. Only first derivatives of $F$ occur. With $u=\sin^2\theta$ one has $F_{\mathsf r}=-(2\mathsf r\eta+\mathsf r^2\eta')u$, $F_\varrho/\varrho=-(2\eta+\mathsf r\eta'u)$, $|\nabla F|^2=F_{\mathsf r}^2+4\mathsf r^2\eta^2u(1-u)$.

*Piecewise choice.* Let $\eta_0=0$ on $(0,\frac14]$, $\eta_0=\frac{26}5(\mathsf r-\frac14)$ on $[\frac14,\frac12]$, $\eta_0=\frac85-\frac35\mathsf r$ on $[\frac12,1]$. Let $S_0=0$ for $\mathsf r<\frac14$, $S_0=\frac{61}{20}\mathsf r^2$ on $[\frac14,\frac12)$, $S_0=\frac{37}{100}$ on $[\frac12,1]$. Let $\Phi_0$ be the solution of $-(\mathsf r^2\Phi')'=\mathsf r^2S_0$ with $\Phi_0(1)=1$, $\Phi_0'(1)=-\frac15$. It is an explicit function: a polynomial in $\mathsf r$ plus a multiple of $1/\mathsf r$ on each piece, and $\Phi_0=\mathsf a_0+\mathsf b_0/\mathsf r$ on $(0,\frac14]$ with
$$\mathsf b_0=\tfrac15-\int_{1/4}^1\mathsf r^2S_0\,d\mathsf r=0.07361\ldots,\qquad \mathsf a_0=0.98342\ldots,\qquad 2\sqrt2\,\mathsf a_0\mathsf b_0=0.2047\ldots$$
Let $N_0$ be $N$ for $\eta_0,\Phi_0,S_0$ with one-sided derivatives. `verify.py` proves $N_0>0$ on $[\frac14,1]\times\{0\le u\le1\}$ with interval arithmetic, on both closed pieces, with the left and the right values at $\mathsf r=\frac12$. So $N_0\ge\nu_0$ for some $\nu_0>0$.

*Smoothing.* For fixed $\mathsf r,u$ and $\eta,\Phi,\Phi',S$, $N$ is a concave function of the number $\eta'$ (the only quadratic term is $-\Phi\,\mathsf r^4u^2\eta'^2/(2F^2)$), and it increases in $S$. Take smooth functions $\eta_\delta\to\eta_0$ uniformly, with $\eta_\delta=0$ for $\mathsf r\le\frac14$, $\eta_\delta=\eta_0$ near $1$, such that $\eta_\delta'(\mathsf r)$ lies up to an error $o(1)$ between the values of the one-sided derivatives of $\eta_0$ at points at distance $o(1)$ from $\mathsf r$. Take smooth $S_\delta\ge0$ with $S_\delta=0$ for $\mathsf r\le\frac6{25}$, $S_\delta=S_0$ near $1$, $\int|S_\delta-S_0|\to\int_{6/25}^{1/4}S_\delta\to0$ and $S_\delta(\mathsf r)\ge\sup\{S_0(\mathsf r'):|\mathsf r'-\mathsf r|\le\epsilon_\delta,\ \mathsf r'\in[\frac14,1]\}-o(1)$ for $\mathsf r\ge\frac14$, with $\epsilon_\delta\to0$ larger than the scale of smoothing of $\eta_\delta$. Let $\Phi_\delta$ solve $-(\mathsf r^2\Phi')'=\mathsf r^2S_\delta$ with the same values at $1$. Then $\Phi_\delta\to\Phi_0$ in $C^1([\frac1{10},1])$. Near $\mathsf r=\frac14$ the value $\eta'=0$ also occurs with $\eta=0$, and there $N=8S>0$. At all other points $\eta'_\delta$ lies between two values for which $N\ge\nu_0-o(1)$, with $S$ at least the value used for $N_0$. By concavity $N\ge\nu_0/2$ on $[\frac14,1]$ for small $\delta$. (Near $\frac14$ replace $\nu_0$ by the minimum of $\nu_0$ and $8S_0(\frac14)$.) For $\mathsf r\le\frac14$, $F=2$ and $N=8S_\delta\ge0$. This proves (iii). For $\mathsf r\le\frac6{25}$, $\Phi_\delta=\mathsf a+\mathsf b/\mathsf r$ with $\mathsf a,\mathsf b$ close to $\mathsf a_0,\mathsf b_0$. We fix a small $\delta$.

(i) $2\Phi^4\delta$ with $\Phi=\mathsf a+\mathsf b/\mathsf r$ is the Schwarzschild slice in isotropic coordinates $\sqrt2\mathsf a^2\mathsf r$, with mass $2\sqrt2\mathsf a\mathsf b$. It has its minimal sphere at $\mathsf r=\mathsf b/\mathsf a$. The bounds hold for $\mathsf a_0,\mathsf b_0$ with room to spare (`verify.py`), so also after smoothing.

(ii) $\Phi(1)=1$ and $\eta(1)=1$, so $F=2-\sin^2\theta=\Sigma$.

(iv) On the unit sphere (2.2) gives $(2-\frac45)/\sqrt\Sigma$. In general $H>0$ iff $-\mathsf r\Phi'<\frac12\Phi$. For $\mathsf b/\mathsf a<\mathsf r\le\frac6{25}$ this is $\mathsf b<\mathsf a\mathsf r$. For $\mathsf r\ge\frac6{25}$ note $\Phi\ge1$, because $\Phi'<0$, and $-\mathsf r^2\Phi'$ does not decrease. Up to errors $o(1)$ it is at most $0.0921$ for $\mathsf r\le\frac12$ and at most $\frac15$ for $\mathsf r\le1$. So $-\mathsf r\Phi'\le0.0921\cdot\frac{25}6+o(1)<0.39$ for $\mathsf r\le\frac12$ and $-\mathsf r\Phi'\le\frac25$ for $\mathsf r\ge\frac12$. $\square$

**The ball.** In the annulus of Lemma 2 (i) use the area radius $x$. There $g=\frac{dx^2}{1-2M_F/x}+x^2d\Omega^2$. Fix $x_c\in(2M_F,x_1)$. Replace the metric for $x<x_c$ by
$$\frac{dx^2}{1-2m(x)/x}+x^2d\Omega^2,\qquad m'\ge0,\quad m=M_F\text{ for }x\ge x_c,\quad m=\text{const}\cdot x^3\text{ for }x\le(1-\delta')x_c,$$
with $m'=4\pi x^2\rho_0$ and $\rho_0$ smooth and nonincreasing. For small $\delta'$, $2m/x\le2M_F/((1-\delta')x_c)<1$. This metric has $R=4m'/x^2\ge0$, it is smooth at the centre, and the spheres $x=$ const have $H=\frac2x\sqrt{1-2m/x}>0$. Call the resulting smooth axisymmetric metric on the closed unit ball $g_F$. So $R(g_F)\ge0$ everywhere, $R(g_F)>0$ for $\mathsf r\ge\frac14$, and the ball is foliated by spheres with $H>0$. The sphere with area radius $x$ is called $\{x\}$, for $x\le x_1$.

""")
# section 4
rp("and $\\mu>0$, $|j|\\le0.97\\mu$ on the open ball bounded by $S$. The fields $v=j/\\mu$ and $\\rho=\\mu(1-|v|^2)$ on the open ball extend smoothly to $S$, $\\rho$ vanishes to infinite order at $S$, and $\\rho>0$ inside.","and on the open ball bounded by $S$ we have $\\mu\\ge0$, $|j|\\le0.97\\mu$, and $\\mu>0$ for $\\mathsf r\\ge\\frac14$. The fields $v=j/\\mu$ (and $v=0$ where $k=0$) and $\\rho=\\mu(1-|v|^2)$ on the open ball extend smoothly to $S$, $\\rho$ vanishes to infinite order at $S$, $\\rho\\ge0$, and $\\rho>0$ for $\\frac14\\le\\mathsf r<1$.")
rp("Let $0<2\\delta_1<\\delta_0$,","Let $0<2\\delta_1<\\delta_0$, with $\\{s\\le2\\delta_1\\}\\subset\\{\\mathsf r\\ge\\frac12\\}$ in the ball,")
rp("It remains to see $R>0$. Let $R_0>0$ be the minimum of $R(g_F)$.","Beyond $s=2\\delta_1$, $R=R(g_F)$. It remains to see $R>0$ for $s\\le2\\delta_1$. Let $R_0>0$ be the minimum of $R(g_F)$ on $\\{s\\le2\\delta_1\\}$.")
rp("For $s\\ge\\frac32\\varepsilon$ the metric is $g_F$ plus $O(\\varepsilon)$ in $C^2$, so $R>0$.","For $\\frac32\\varepsilon\\le s\\le2\\delta_1$ the metric is $g_F$ plus $O(\\varepsilon)$ in $C^2$, so $R>0$.")
rp("The coordinate spheres $|x|=\\mathsf r$ of the filling with $0<\\mathsf r<1-c_3$ have $\\theta_+=H>0$. The sets $\\{\\hat r>1-c_1\\}$ and $\\{|x|<1-c_3\\}$ cover $Z_0$ and overlap.","The spheres that foliate the ball inside $\\mathsf r=1-c_3$ have $\\theta_+=H>0$. The sets $\\{\\hat r>1-c_1\\}$ and $\\{\\mathsf r<1-c_3\\}$ cover $Z_0$ and overlap.")
rp("Choose $c_3$ with $\\{|x|\\ge1-2c_3\\}\\subset\\{s<\\delta_2\\}$. The number $s$ has a positive lower bound on $\\{|x|\\le1-c_3\\}$.","Choose $c_3$ with $\\{\\mathsf r\\ge1-2c_3\\}\\subset\\{s<\\delta_2\\}$. The number $s$ has a positive lower bound on $\\{\\mathsf r\\le1-c_3\\}$.")
rp("and equal to $g_F$ near $0$. Lemma 2 gives $H>0$.","and equal to $g_F$ for $s\\ge2\\delta_1$. Section 2 gives $H>0$.")
# section 5
cut("In the ball $|y|<\\mathsf r_2$ the data are","**Dust edge.**",r"""For $x<x_1$ the data are spherically symmetric with $k=0$, $v=0$. So by uniqueness $\mathcal S$ contains, for $|t|<t_0$ and after decreasing $t_0$, the tube
$$-dt^2+\frac{(\partial_xR)^2}{1-2m/x}dx^2+R^2d\Omega^2,\quad x<x_2,\qquad \ddot R=-\frac m{R^2},\ R(0,x)=x,\ \dot R(0,x)=0,\tag{5.1}$$
with a fixed $x_2\in(x_c,x_1)$, $\partial_xR>0$, $u=\partial_t$, $\rho=m'/(4\pi R^2\partial_xR)$. This is the Lemaitre-Tolman-Bondi form of spherical dust. For $x_c\le x<x_2$ it is vacuum, hence Schwarzschild of mass $M_F$. For $t<0$ we have $\dot R>0$ where $m>0$. The tube has a positive distance from $\{\mathsf r\ge\frac14\}$.

""")
rp("There $\\rho>0$. Outside $\\bar\\Omega$ the spacetime is vacuum.","Near the edge $S$ we have $\\rho>0$ in $\\Omega$. Outside $\\bar\\Omega$ the spacetime is vacuum.")
rp("The past null geodesic from $p$ with tangent $-L=-(T+\\nu)$ enters $\\Omega$ at once.","The past null geodesic from $p$ with tangent $-L=-(T+\\nu)$ enters $\\Omega$ at once, at points with $\\rho>0$.")
# section 6
rp("outside $\\{\\hat R<\\mathsf r_3/2\\}$ is covered","outside the sphere $\\{x_4\\}$ of the tube is covered")
rp("of the spheres $|x|=$ const in $\\{\\hat R>\\mathsf r_3/4,\\ |x|<1-c_3\\}$.","of the spheres that foliate the ball between $\\{x_3\\}$ and $\\mathsf r=1-c_3$. Here $x_c<x_3<x_4<x_2$ are fixed.")
rp("Here $\\Psi_\\tau:Z_0\\to Z_{-\\tau}$ sends","The map $\\Psi_\\tau:Z_0\\to Z_{-\\tau}$ sends")
# section 7
cut("## 7. The first black hole","## 8. Proof of Theorem 1",r"""## 7. The first black hole

Let $0<\tau\le\tau_0$. On $Z_{-\tau}$ use the area radius $y=R(-\tau,x)$ in the tube. The data induced there by (5.1) have the form
$$g=\frac{dy^2}{1+2E}+y^2d\Omega^2,\quad k=\frac{w'dy^2}{1+2E}+y\,w\,d\Omega^2,\quad 2E=w^2-\frac{2m}y,\quad \rho=\frac{m'}{4\pi y^2},\quad v=0,\tag{7.1}$$
with the mass $m$ as a function of $y$ and $w=w_\tau:=\dot R(-\tau,\cdot)\ge0$. As $\tau\to0$, $y\to x$ and $w_\tau\to0$ in $C^1$. Fix numbers $x_c<y_0<y_1<x_3$. For small $\tau$, $m=M_F$ for $y\ge y_0$ up to the edge of the tube, and $2M_F<y_0$.

For any smooth functions $m\ge0$, $w$ with $1+2E>0$, (7.1) are the data at $t=-\tau$ of the solution
$$-dt^2+\frac{(\partial_yR)^2}{1+2E}dy^2+R^2d\Omega^2,\quad \ddot R=-\frac m{R^2},\ R(-\tau,y)=y,\ \dot R(-\tau,y)=w,\quad \rho=\frac{m'}{4\pi R^2\partial_yR},\ u=\partial_t,\tag{7.2}$$
which solves the Einstein-dust equations wherever $R>0$, $\partial_yR>0$ (checked symbolically in `verify.py`), with $\dot R^2=2E+2m/R$. In particular (7.1) satisfies the constraints.

**New data.** Let $M_1\in(0,M_F]$. Let $\delta\in(0,\frac14)$ be small and $y_b=2M_1(1+2\delta)<y_0$. Replace $m$ and $w$ for $y<y_1$ as follows.

- $m$ is smooth and nondecreasing, $m=M_1$ on $[y_b,y_0]$, and $m$ increases from $M_1$ to $M_F$ on $[y_0,y_1]$ (it is constant there if $M_1=M_F$), by a fixed function independent of $\delta$. For $y\le y_b$, $m'=4\pi y^2\rho_0$ with $\rho_0\ge0$ smooth and nonincreasing, constant for $y\le(1-\delta)y_b$, and $0$ for $y\ge y_b$.
- $w=-\frac y{4M_1}\beta_1(y)+w_\tau(y)\beta_2(y)$ with fixed smooth cutoffs: $\beta_1=1$ for $y\le y_*$ and $\beta_1=0$ for $y\ge y_0$, where $2M_1<y_*<y_0$, and $\beta_2=0$ for $y\le y_0$, $\beta_2=1$ for $y\ge y_1$.

Near $y=0$, $m$ is a constant times $y^3$ and $w$ a constant times $y$, so the data are smooth at the centre (constant curvature and $k$ a multiple of $g$).

**Lemma 9.** Let $T_1=16M_1\delta$ and $t_*=-\tau+T_1$. For small $\delta$: (i) $2m/y<1$ and $1+2E>0$, and the spheres $y=$ const in $Z_{-\tau}$ have $\theta_+>0$. (ii) (7.2) is regular for $t$ in a neighbourhood of $[-\tau,t_*]$, with $R>0$, $\partial_yR>0$, up to the edge of the tube, and equals (5.1) for $y\ge y_1$. (iii) For $t$ near $t_*$ the vacuum part $y_b<y<y_0$ is isometric to a region of the Schwarzschild solution of mass $M_1$. It contains a piece of the future horizon $R=2M_1$ and trapped spheres $R<2M_1$. (iv) At $t=t_*$ every sphere $y=$ const in the tube outside $R=2M_1$ has $\theta_+>0$.

*Proof.* (i) For $y\le(1-\delta)y_b$, $m/y$ is a constant times $y^2$, so it is at most its value at $(1-\delta)y_b$. Since $m\le M_1$ on $[0,y_0]$,
$$\frac{2m}y\le\frac{2M_1}{(1-\delta)y_b}=\frac1{(1-\delta)(1+2\delta)}=\frac1{1+\delta-2\delta^2}<1\qquad(y\le y_0).$$
For $y\ge y_0$, $2m/y\le2M_F/y_0<1$. So $1+2E=w^2+(1-2m/y)>w^2$, and $\theta_+=\frac2y(\sqrt{1+2E}+w)>0$.

(ii) Write $t'=t+\tau\in[0,2T_1]$, so $t'=O(\delta)$. Constants in $O(\cdot)$ do not depend on $\delta$. (Negative $t'$ close to $0$ are covered by smoothness.) For $y\le(1-\delta)y_b$ we have $R=yY(t')$ with $\ddot Y=-c_\delta/Y^2$, $Y(0)=1$, $\dot Y(0)=-\frac1{4M_1}$ and $c_\delta=m/y^3\le M_1/((1-\delta)y_b)^3=O(1)$. So $Y=1+O(\delta)$ and $R>0$, $\partial_yR=Y>0$. For $y\ge(1-\delta)y_b$, $y\ge M_1$, and $m$, $w$, $w'$ are $O(1)$. Also $m'=O(1)$, because $\rho_0$ is at most its central value, which is $O(1)$. So $R=y+O(\delta)$. The function $D=\partial_yR$ solves $\ddot D=-m'/R^2+2mD/R^3$, $D(0)=1$, $\dot D(0)=w'$, hence $D=1+O(\delta)>0$. For $y\ge y_1$ the data agree with those of (5.1), and $R(\cdot,y)$ depends on the data at $y$ only.

(iii) Where $m=M_1$ is constant, (7.2) is vacuum and spherically symmetric with mass $M_1$, hence Schwarzschild. At $y=y_b$, $\dot R(0)=-\frac{1+2\delta}2\le-\frac12$ and $\ddot R<0$. So at $t'=T_1$, $R\le2M_1(1+2\delta)-8M_1\delta=2M_1(1-2\delta)$. At $y=y_0$, $R=y_0+O(\delta)>2M_1$. As $\partial_yR>0$, there is exactly one $y_h\in(y_b,y_0)$ with $R=2M_1$ at $t_*$, and $y_h=2M_1+O(\delta)<y_*$. On $(y_b,y_h]$, $\dot R\le w<0$. The expansions of the spheres are $\theta_\pm=\frac2R(\dot R\pm\sqrt{1+2E})$, and $(1+2E)-\dot R^2=1-2M_1/R$. So on $R=2M_1$, $\theta_+=0$ and $\theta_-<0$, and for $y_b<y<y_h$ both expansions are negative. This persists for $t$ near $t_*$. The set $R=2M_1$ is a null hypersurface. It is the future horizon, since the spheres with smaller $R$ are trapped.

(iv) If $R>2m$, then $\sqrt{1+2E}>|\dot R|$ and $\theta_+>0$. For $y_h<y\le y_0$, $R>2M_1=2m$. For $y\ge y_0$, $R=y+O(\delta)$ and $2m/y\le2M_F/y_0<1$. $\square$

**The data of the theorem.** $Z_-$ is $Z_{-\tau}$ with the data induced from $\mathcal S$, changed for $y<y_1$ to the new data. We take $M_1\in(0,\frac15]$, which is allowed since $M_F>\frac15$, and $\delta$ so small that $T_1<\tau$, so $t_*<0$. They are smooth Einstein-dust data, axisymmetric, with compactly supported $\rho\ge0$, and for $r\ge\frac32$ they are data of extremal Kerr. Let $\mathcal M$ be their maximal development.

""")
# section 8
rp("and the spheres $x=$ const (Lemma 9 (i) for $x\\le\\lambda$, and for $x\\ge\\lambda$ the same formula with $w=\\eta x>0$), up to the centre.","and the spheres $y=$ const of the tube (Lemma 9 (i), and for $y\\ge y_1$ the same formula with $w=w_\\tau\\ge0$), up to the centre.")
rp("with the tube $x<\\lambda$ replaced by (7.2)","with the part $y<y_1$ of the tube replaced by (7.2)")
rp("for which $J^-(q)\\cap Z_{-\\tau}$ does not meet $\\{x\\le\\lambda\\}$. It is a globally hyperbolic development of the data on $Z_-\\setminus\\{x\\le\\lambda\\}$,","for which $J^-(q)\\cap Z_{-\\tau}$ does not meet $\\{y\\le y_1\\}$. It is a globally hyperbolic development of the data on $Z_-\\setminus\\{y\\le y_1\\}$,")
rp("outside the tube $\\hat R<\\mathsf r_3/4$. We decrease","with $\\mathsf r\\ge\\frac14$ or outside $S$. (Points of $\\mathcal S$ are labelled by the normal geodesics from $Z_0$.) We decrease")
rp("$Z_0\\cap\\{\\hat R\\ge\\mathsf r_3/4\\}$","$Z_0\\setminus\\{\\mathsf r<\\frac14\\}$")
rp("Let $f=-\\tau\\beta(\\hat R)$ with a smooth $\\beta$, $1$ for $\\hat R\\le\\mathsf r_3/4$ and $0$ for $\\hat R\\ge\\mathsf r_3/2$,","Let $f=-\\tau\\beta$ with a smooth function $\\beta$ on $Z_0$, $1$ for $\\mathsf r\\le\\frac14$ and $0$ for $\\mathsf r\\ge\\frac12$ and outside $S$,")
rp("If $\\hat R(p)\\le\\mathsf r_3/4$, then $p\\in\\hat Z$.","If $\\mathsf r(p)\\le\\frac14$, then $p\\in\\hat Z$.")
i=s.index("**Item 5.**"); j=s.index("## 9. Proof of Theorem 2")
s=s[:i]+r"""**Item 5.** Let $q\in Z_*$ be in the region $y\le y_1$. Suppose $q\in J^-(\mathcal I^+)$. As $q\notin\mathcal E$, $q\in J^-(o)$ for some $o\in O$ by Lemma 11 (iii). The line $y=$ const through $q$ goes back to a point of $Z_-$ with $y\le y_1$. So $J^-(o)$ meets $\{y\le y_1\}\cap Z_-$. But $o\in\mathcal S_{out}$, a contradiction. For small $\tau$ the past of $O$ does not meet the larger set $\{\mathsf r\le\frac14\}$ in $Z_*$ either, since $O$ has a positive distance from it in $Z_0$ and signals travel at most $C\tau$. So a neighbourhood of fixed size of the region of item 2 in $Z_*$ lies inside the black hole. $\square$

"""+s[j:]
# section 9
rp("The constants $\\mathsf r_3$, $\\delta_1$, $c_1$ do not depend on $\\varepsilon$.","The constants $x_2,x_3,x_4,y_0,y_1$, $\\delta_1$, $c_1$, $c_3$ do not depend on $\\varepsilon$.")
rp("for small $\\varepsilon$, since $\\varepsilon\\ll\\mathsf r_3$.","for small $\\varepsilon$, since the data for $x<x_1$ do not depend on $\\varepsilon$.")
rp("- Section 7 holds for each $\\tau>0$, with $\\lambda$ small depending on $\\varepsilon$.","- Section 7 holds for each small $\\tau>0$ and each $M_1\\in(0,\\frac15]$, with $\\delta$ small depending on $\\varepsilon$.")
rp("travel much less than $\\mathsf r_3$, which holds","travel much less than the fixed distances between the tube, $\\mathsf r=\\frac14$, $\\mathsf r=\\frac12$ and $S$, which holds")
rp("We take $\\lambda$ so small that $T_1\\le\\varepsilon^2$.","We take $\\delta$ so small that $T_1\\le\\varepsilon^2$.")
# sections 10, 11
rp("- The mass $M_1$ of the first hole is small. No lower bound for $M_1/M_2$ is claimed.","- The theorems cover $0<M_1\\le\\frac15M_2$. The factor $\\frac15$ is not optimal. Nothing is claimed for larger $M_1$ or for a first hole that rotates.")
open(p,'w').write(s)
PY
cp out/proof.md runs/proof_v1.md; python3 src/patch1.py && grep -n 'hat R\|kappa\|lambda\|mathsf r_\|g_b\|bar{\\mathbb\||x|' out/proof.md | cut -c1-160

description:
Upgrade the proof to the filling with a large central hole
````

### TOOL RESULT  2027-01-01T03:51:28

````
103:Identify $S\subset Z_K$ with the unit sphere $\partial\bar{\mathbb B}$ by $(\theta,\varphi)$. Both carry $\gamma_0$. Let $s$ be the distance from $S$, posit
162:$$\frac{d\theta}{d\lambda}=-\tfrac12\theta^2-|\hat\sigma|^2-8\pi\rho\,g(u,L)^2\le0 .$$
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2027-01-01T03:52:32

````
command:
cd /WORK/PC-9017722; date -u; wc out/proof.md; sed -n 1,48p out/proof.md

description:
Show time and first part of the proof
````

### TOOL RESULT  2027-01-01T03:52:32

````
Fri Jan  1 03:52:32 UTC 2027
  286  7696 55906 out/proof.md
# Infalling dust turns a Schwarzschild black hole into an exactly extremal Kerr black hole in finite time

## 0. Statement

Units are $G=c=1$, the signature is $(-,+,+,+)$, and there is no cosmological constant and no charge. The matter is dust, $T=\rho\,u\otimes u$ with $\rho\ge 0$ and $g(u,u)=-1$. Dust satisfies the weak, null, dominant and strong energy conditions. By scaling we take the final mass $M_2=1$, so the final rotation parameter is $a=1$.

**Conventions.** For a spacelike hypersurface with future unit normal $T$ the second fundamental form is $k=\frac12 L_Tg$. For a closed surface in it with outward unit normal $\nu$, $H$ is the mean curvature (positive for round spheres in flat space), $L=T+\nu$, and $\theta_+=H+\mathrm{tr}_Sk$, $\theta_-=-H+\mathrm{tr}_Sk$. A closed surface is trapped if both expansions are negative everywhere. $J^-(\mathcal I^+)$ is the set of points from which a future causal curve reaches arbitrarily large $r$ in the exactly Kerr asymptotic end.

**Theorem 1.** For every $M_1\in(0,\frac15]$ (that is $0<M_1\le\frac15M_2$) there are smooth, axisymmetric, asymptotically flat Einstein-dust data on $Z_-\cong\mathbb R^3$ with $\rho\ge0$ of compact support, equal to data of extremal Kerr with $M=a=1$ outside a compact set, whose maximal globally hyperbolic development $\mathcal M$ has these properties.

1. $Z_-$ contains no closed trapped surface.
2. To the future of $Z_-$ there is a spacelike Cauchy slice $Z_*$ and an open set meeting it that is isometric to a region of the Schwarzschild solution of mass $M_1$. This set contains a part of the future horizon $R=2M_1$ and trapped spheres $R<2M_1$ just inside it. The sphere $R=2M_1$ in $Z_*$ is the outermost apparent horizon of $Z_*$.
3. Outside the first horizon the only matter is dust. The Komar angular momentum of the first horizon is $0$, that of the final horizon is $1=M_2^2$, and the difference is carried by the dust.
4. There is a sphere $S$, which lies to the future of a part of $Z_*$ and is disjoint from it, such that the event horizon from $S$ on is exactly the horizon $\{r=1,\ v\ge0\}$ of extremal Kerr, and the part of $J^-(\mathcal I^+)$ to the future of a Cauchy hypersurface $\hat Z$ through $S$ is exactly the exterior $\{r>1\}$ of extremal Kerr to the future of $\hat Z$.
5. The region of item 2 lies inside the black hole, at a positive distance from $J^-(\mathcal I^+)$ within $Z_*$.

**Theorem 2.** The data can be chosen such that, in addition, all dust that carries angular momentum lies in $J^-(\mathcal I^+)\cap Z_*$, that is strictly outside the event horizon, when the first horizon is already present in $Z_*$. All of it has crossed the event horizon at $S$. So the whole angular momentum $J=M_2^2$ falls through the event horizon after the first black hole has formed. The energy of the dust that falls in with it, measured by the normal observers of the slice $Z_0$ of Section 5, is at least $0.96\,M_2$.

Theorem 1 uses short-time existence for one fixed smooth data set. Theorem 2 uses in addition that the existence time is uniform after rescaling (Section 9).

**Idea.** Take a slice of extremal Kerr that crosses the horizon at a sphere $S$. Keep the part outside $S$. Fill $S$ with a ball of dust at rest. The jump of the extrinsic data across $S$ is spread over a thin collar. It turns into dust that moves inward and carries all the angular momentum. The edge of the dust lies exactly on the horizon at this moment. Going back in time by a short time $\tau$, the edge is outside and there is no trapped surface. At the centre of this earlier slice, inside an exactly Schwarzschild annulus, a dust core just outside its Schwarzschild radius falls in, and a Schwarzschild hole forms before the edge reaches the horizon.

**Results used from the literature.**

- (D) Choquet-Bruhat and Friedrich, gr-qc/0605096, Theorem 2.1, Corollaries 2.2 and 2.5, Theorem 2.3: local existence, uniqueness, gl
[... 3656 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:52:33

````
command:
cd /WORK/PC-9017722; sed -n 84,190p out/proof.md

description:
Show sections 3 to 6 of the proof
````

### TOOL RESULT  2027-01-01T03:52:33

````
(ii) Let $X$ be a vector field normal to the sphere $(v,r)=$ const. Its dual is a combination of $dv$ and $dr$. As $g^{v\theta}=g^{r\theta}=0$, it has no $\theta$-component, and by axial symmetry its $\varphi$-component has no divergence. The area density of the spheres is $\sqrt A\sin\theta$ and depends on $r$ only. So the expansion along $X$ is $X^r\,\partial_r\ln\sqrt A$, and $\partial_rA=4r(r^2+1)-2(r-1)\sin^2\theta>0$. For the null normal $L^\flat=\alpha dv+\beta dr$ one has $\alpha^2\sin^2\theta+2\alpha\beta(r^2+1)+\beta^2\Delta=0$. The two roots are $\alpha\sin^2\theta=\beta(-(r^2+1)\pm\sqrt A)$. They are distinct because $A>0$. Since $-\partial_r$ is future null and $L$ is not parallel to it, $-\beta=g(L,-\partial_r)<0$. The upper sign gives
$$\alpha=-\frac{\beta\Delta}{r^2+1+\sqrt A},\qquad L^r=\frac{\alpha(r^2+1)+\beta\Delta}{\Sigma}=\frac{\beta\Delta\sqrt A}{\Sigma(r^2+1+\sqrt A)}\ge0,$$
with equality only at $r=1$. The lower sign gives $L^r=\alpha\sqrt A/\Sigma<0$. So the upper sign is the outward normal.

(iii) At $r=1$: $A=4$, $\partial_r\ln\sqrt A=1$. The normal is $T^\flat=-N(dv-B\,dr)$ with $N^{-2}=(4B-\sin^2\theta)/\Sigma$, so $T^r=-2N/\Sigma$. By (ii) $L^r=0$, hence $\nu^r=2N/\Sigma$ and $H=\nu^r=h$, $\mathrm{tr}_Sk=-h$. The torsion is a direct computation with $L=N^{-1}(\partial_v+\frac12\partial_\varphi)$ (checked symbolically in `verify.py`). With $g_{\varphi\varphi}=4\sin^2\theta/\Sigma$ the $\varphi$-part has square $\sin^2\theta/\Sigma^3$.

(iv) $4B-\sin^2\theta\ge399$ and $\Sigma\ge1$. So $\sqrt\Sigma(H_F-h)\ge1.2-2/\sqrt{399}>1.0998$, $\Sigma h^2\le\frac4{399}$, $\Sigma|\zeta|^2=\frac{\sin^2\theta}{\Sigma^2}+\zeta_\theta^2\le1+\frac1{4\cdot399^2}$. The quotient is less than $0.914$, and $\sqrt\Sigma h\le2/\sqrt{399}<0.1002$, while $0.1002/1.0998<0.0912$. $\square$

## 4. The collar

Let $\sigma=\frac1{20}$, $\chi_1'(X)=c_0'\exp(-\frac1X-\frac1{1-X})$ on $(0,1)$ and $0$ elsewhere, normalised to $\int\chi_1'=1$, $\chi_1(X)=\int_{-\infty}^X\chi_1'$, and
$$\chi(X)=(1-\sigma)\chi_1(X)+\sigma\chi_1(X-\tfrac12).$$
So $\chi$ goes from $0$ to $1$ on $[0,\frac32]$, $\chi'>0$ on $(0,\frac32)$, and $\chi'\ge(1-\sigma)\chi_1'$.

**Lemma 4.** Let $a(X,p)$ be smooth on $[0,\frac12]\times P$. Then $\int_0^Xe^{-1/x}a(x,p)dx=e^{-1/X}X^2\tilde a(X,p)$ with $\tilde a$ smooth on $[0,\frac12]\times P$.

*Proof.* Substitute $x=X/(1+Xy)$, so that $-\frac1x=-\frac1X-y$ and $dx=-X^2(1+Xy)^{-2}dy$. Then $\tilde a(X,p)=\int_0^\infty e^{-y}a(\frac X{1+Xy},p)(1+Xy)^{-2}dy$. All derivatives in $X\ge0$ and $p$ are bounded by polynomials in $y$ times $e^{-y}$, so one may differentiate under the integral. $\square$

Identify $S\subset Z_K$ with the unit sphere $\partial\bar{\mathbb B}$ by $(\theta,\varphi)$. Both carry $\gamma_0$. Let $s$ be the distance from $S$, positive inwards. In Gaussian coordinates the Kerr data on $Z_K$ are $ds^2+\gamma_K(s)$, $k_K$ for $|s|<\delta_0$, and the filling is $ds^2+\gamma_F(s)$ for $0\le s<\delta_0$, with $\gamma_K(0)=\gamma_F(0)=\gamma_0$. Put $Q=\partial_s\gamma_F-\partial_s\gamma_K$, a smooth $s$-dependent tensor on the sphere. Since $H=-\frac12\mathrm{tr}_\gamma\partial_s\gamma$ (the outward normal is $-\partial_s$), $-\frac12\mathrm{tr}_{\gamma_0}Q(0)=H_F-h$.

**Construction.** Let $0<2\delta_1<\delta_0$, with $\{s\le2\delta_1\}\subset\{\mathsf r\ge\frac12\}$ in the ball, and let $\psi(s)$ be a fixed cutoff, $1$ for $s\le\delta_1$ and $0$ for $s\ge2\delta_1$. For small $\varepsilon$ (with $\frac32\varepsilon<\delta_1$) define $(g_\varepsilon,k_\varepsilon)$ on $Z_0\cong\mathbb R^3$ as follows.

- Outside $S$ ($s\le0$, $r\ge1$): the Kerr data on $Z_K$.
- For $0\le s\le\delta_1$: $g=ds^2+\gamma$, $\gamma=\gamma_K+q$, $q(s)=\int_0^s\chi(\sigma'/\varepsilon)Q(\sigma')d\sigma'$, and $k=(1-\chi_1(s/\varepsilon))k_K$.
- For $s\ge\frac32\varepsilon$ the same $\gamma$ equals $\gamma_F+D_\varepsilon$ with the $s$-independent tensor $D_\varepsilon=-\int_0^{3\varepsilon/2}(1-\chi(\sigma'/\varepsilon))Q\,
[... 15538 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:52:33

````
command:
cd /WORK/PC-9017722; sed -n 232,400p out/proof.md

description:
Show sections 8 to 12 of the proof
````

### TOOL RESULT  2027-01-01T03:52:33

````
We now let $\varepsilon\to0$ and show that the development of Lemma 5 exists for times in $[-4\varepsilon,c_2\varepsilon]$, with a fixed small $c_2>0$. Then we repeat Sections 5 to 8 with $\tau=3\varepsilon$.

**Limit flow.** Write $v_s=h/(H_F-h)\cdot\chi_1'/\chi'$ for the inward component of $v_\infty$. By Lemma 3 (iv), $0\le v_s\le0.0912/0.95\le0.096$. We claim $\partial_Xv_s\le0$ for $X\ge0$. On $[0,\frac12]$ $v_s$ is constant. On $[\frac12,1)$, $\chi'/\chi_1'=(1-\sigma)+\sigma\chi_1'(X-\frac12)/\chi_1'(X)$. With $\ell=\ln\chi_1'$, $\ell''=-\frac2{X^3}-\frac2{(1-X)^3}<0$. So $\ell'(X-\frac12)>\ell'(X)$ and the quotient increases. Extend $v_\infty$ to $X<0$ as $v_\infty(0)\beta_0(X)$ with $\beta_0=1$ for $X\ge-1$, decreasing to $0$ with slope at most $\frac1{30}$.

Let $u_\infty$ be the field of straight unit timelike lines in Minkowski space through $(0,X,Y')$ with velocity $v_\infty(X)$, for frozen $\theta$. The map from the initial point to the point at time $T$ is $(X,Y')\mapsto(X+Tv_s(X),Y'+Tv_\parallel(X))$. Its Jacobian is $1+T\partial_Xv_s$. For $T\in[-4,0]$ this is at least $1$ for $X\ge0$ and at least $1-4\cdot0.096/30>0.98$ for $X<0$. For $0\le T\le c_2$ it is positive. So $u_\infty$ is a smooth geodesic field without caustics for $-4\le T\le c_2$.

**Lemma 12.** For small $\varepsilon$ the development of the data $(g_\varepsilon,k_\varepsilon)$ exists for $-4\varepsilon\le t\le c_2\varepsilon$. Let $p\in Z_0$ with $r\le3$ and use the coordinates $(T,Y)=\varepsilon^{-1}(t,\ \text{normal coordinates of }Z_0\text{ at }p)$, where $t$ is the proper time from $Z_0$ along normals. As $\varepsilon\to0$, $\varepsilon^{-2}g$ tends to the Minkowski metric in $C^2$ for $|Y|\le10$, uniformly in $p$. Near $S$, $u$ tends to $u_\infty$ in $C^2$ on the support of $\rho$. At points with $s/\varepsilon\to\infty$ in the ball, $u$ tends to $\partial_T$.

*Proof.* Suppose not. Then there are $\varepsilon_n\to0$ and $p_n$ for which the statement fails with a fixed tolerance. After passing to a subsequence, $s(p_n)/\varepsilon_n$ converges to a number or to $\pm\infty$, and $p_n$ converges. Consider the data $\varepsilon_n^{-2}g$, $\varepsilon_n^{-1}k$, $\varepsilon_n^2\rho$, $v$ on $|Y|\le20$. In the variable $X=s/\varepsilon$, every $X$-derivative gives a factor $\varepsilon$. By the formulas of Section 4, $\gamma(\varepsilon X)$ has all its $X$-derivatives of order at least one of size $O(\varepsilon)$, since $\partial_X^2\gamma=\varepsilon^2(\varepsilon^{-1}\chi'Q+O(1))$ and similarly for higher orders. Also $\varepsilon k=O(\varepsilon)$ and $\varepsilon^2\mu=O(\varepsilon)$ with all derivatives. So the data tend in every $C^m$ to $(\delta,0,0)$ and, by Lemma 5, $v$ tends to $v_\infty$ (at distance $O(\varepsilon)$ from $S$) or to $0$. Outside the support we choose the extension of $v$ such that it tends to the extension of $v_\infty$ above.

In coordinates and frames that move with $u$ (parallel frames along the geodesics of $u$, and $T'$ the proper time along $u$ from $Z_0$) the unknowns are the frame coefficients, the connection coefficients, the electric and magnetic parts of the Weyl tensor, and the density. By (F) they satisfy the symmetric hyperbolic system (4.48) of Friedrich and Rendall. Every smooth solution of the Einstein-dust equations with a geodesic field $u$ satisfies it, also where $\rho=0$. The initial values tend in every $C^m$ to those of Minkowski space with the field $u_\infty$ (or $\partial_T$), because the curvature is given by second derivatives of the data and by $\rho$, and all these tend to $0$. The limit solution is smooth on $-4\le T\le c_2$, because $u_\infty$ has no caustics. We cut off the initial values far away towards those of the limit. The field $u_\infty$ itself is cut off to $\partial_T$ at very large $|Y|$, with so small a slope that the Jacobian stays positive. By (V) the solutions $U_n$ of the reduced system exist on $[-4,c_2]$ for large $n$ and converge in every $C^m$ to the limit.

The t
[... 7354 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:52:49

````
command:
cd /WORK/PC-9017722; sed -n 190,231p out/proof.md; grep -n "CLAIM\|^def \|^# " out/verify.py | cut -c1-120; wc -l out/verify.py

description:
Show section 8 and the checker outline
````

### TOOL RESULT  2027-01-01T03:52:49

````
(ii) Write $t'=t+\tau\in[0,2T_1]$, so $t'=O(\delta)$. Constants in $O(\cdot)$ do not depend on $\delta$. (Negative $t'$ close to $0$ are covered by smoothness.) For $y\le(1-\delta)y_b$ we have $R=yY(t')$ with $\ddot Y=-c_\delta/Y^2$, $Y(0)=1$, $\dot Y(0)=-\frac1{4M_1}$ and $c_\delta=m/y^3\le M_1/((1-\delta)y_b)^3=O(1)$. So $Y=1+O(\delta)$ and $R>0$, $\partial_yR=Y>0$. For $y\ge(1-\delta)y_b$, $y\ge M_1$, and $m$, $w$, $w'$ are $O(1)$. Also $m'=O(1)$, because $\rho_0$ is at most its central value, which is $O(1)$. So $R=y+O(\delta)$. The function $D=\partial_yR$ solves $\ddot D=-m'/R^2+2mD/R^3$, $D(0)=1$, $\dot D(0)=w'$, hence $D=1+O(\delta)>0$. For $y\ge y_1$ the data agree with those of (5.1), and $R(\cdot,y)$ depends on the data at $y$ only.

(iii) Where $m=M_1$ is constant, (7.2) is vacuum and spherically symmetric with mass $M_1$, hence Schwarzschild. At $y=y_b$, $\dot R(0)=-\frac{1+2\delta}2\le-\frac12$ and $\ddot R<0$. So at $t'=T_1$, $R\le2M_1(1+2\delta)-8M_1\delta=2M_1(1-2\delta)$. At $y=y_0$, $R=y_0+O(\delta)>2M_1$. As $\partial_yR>0$, there is exactly one $y_h\in(y_b,y_0)$ with $R=2M_1$ at $t_*$, and $y_h=2M_1+O(\delta)<y_*$. On $(y_b,y_h]$, $\dot R\le w<0$. The expansions of the spheres are $\theta_\pm=\frac2R(\dot R\pm\sqrt{1+2E})$, and $(1+2E)-\dot R^2=1-2M_1/R$. So on $R=2M_1$, $\theta_+=0$ and $\theta_-<0$, and for $y_b<y<y_h$ both expansions are negative. This persists for $t$ near $t_*$. The set $R=2M_1$ is a null hypersurface. It is the future horizon, since the spheres with smaller $R$ are trapped.

(iv) If $R>2m$, then $\sqrt{1+2E}>|\dot R|$ and $\theta_+>0$. For $y_h<y\le y_0$, $R>2M_1=2m$. For $y\ge y_0$, $R=y+O(\delta)$ and $2m/y\le2M_F/y_0<1$. $\square$

**The data of the theorem.** $Z_-$ is $Z_{-\tau}$ with the data induced from $\mathcal S$, changed for $y<y_1$ to the new data. We take $M_1\in(0,\frac15]$, which is allowed since $M_F>\frac15$, and $\delta$ so small that $T_1<\tau$, so $t_*<0$. They are smooth Einstein-dust data, axisymmetric, with compactly supported $\rho\ge0$, and for $r\ge\frac32$ they are data of extremal Kerr. Let $\mathcal M$ be their maximal development.

## 8. Proof of Theorem 1

**Item 1.** $Z_-$ is covered by the three families of Lemma 8 and the spheres $y=$ const of the tube (Lemma 9 (i), and for $y\ge y_1$ the same formula with $w=w_\tau\ge0$), up to the centre. All have $\theta_+>0$. Going from outside to inside, the comparison in Section 6 shows that no closed trapped surface exists.

**Item 2.** For $t$ in a neighbourhood $I$ of $[-\tau,t_*]$ let $Z_t^{new}$ be $Z_t$ with the part $y<y_1$ of the tube replaced by (7.2). The union of these slices is a solution on $I\times\mathbb R^3$ with smooth metric, a time function with lapse bounded above and below, and uniformly equivalent complete metrics on the slices. So it is globally hyperbolic with Cauchy surface $Z_-$, and it embeds in $\mathcal M$. Put $Z_*=Z^{new}_{t_*}$. Lemma 9 (iii) gives the Schwarzschild region. Lemma 8 (with $-t_*\in(0,\tau_0]$ instead of $\tau$) and Lemma 9 (iv) foliate the part of $Z_*$ outside $R=2M_1$ by overlapping families of spheres with $\theta_+>0$. By the comparison no closed surface that meets this part is trapped or has $\theta_+\le0$ with respect to its outer side. So $R=2M_1$, where $\theta_+=0$, is the outermost apparent horizon of $Z_*$.

**Item 3.** The data are axisymmetric, so $\mathcal M$ is, with Killing field $\partial_\varphi$. The Komar integral $J(C)=\frac1{16\pi}\oint_C*d\varphi^\flat$ (with the sign that gives $+1$ for $S$) of two spheres differs by the flux $\int T(\partial_\varphi,n)$ of the dust between them. It is $0$ on round spheres in the region of Lemma 9, and it is $1$ on $S$, where the first derivatives of the metric are those of Kerr with $J=aM=1$. Outside the first horizon the matter is dust with $\rho\ge0$.

**The Kerr region in $\mathcal M$.** Let $O=Z_0\cap\{r>1\}$ and $\mathcal K=\{r>1,\ v\ge F_K(r)\}$ in Kerr. Let $\mathcal S_{out}$ be the set of points $q\
[... 8691 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:52:56

````
command:
cd /WORK/PC-9017722; sed -n 1,37p out/verify.py; echo -----; sed -n 80,160p out/verify.py; echo ----; sed -n 199,224p out/verify.py; echo; cat out/check_output.txt | cut -c1-230

description:
Show the checker parts that must change
````

### TOOL RESULT  2027-01-01T03:52:56

````
#!/usr/bin/env python3
"""Checks for the theorem in proof.md. Run: python3 -I verify.py  (about 10 s on one core).
Exact parts use sympy or interval arithmetic. The collar part is a floating-point test of one explicit
example. The theorems themselves are proved in proof.md, and the claim lines say what is tested here."""
import sys, time
import numpy as np, sympy as sp
from fractions import Fraction as Q
from mpmath import iv, mp, mpf
iv.dps=40; mp.dps=50
T0=time.time(); bad=0
def line(n,ok,txt):
    global bad; bad+=(not ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {txt}",flush=True)
def sub(ok,txt): print(f"   [{'ok' if ok else 'XX'}] {txt}",flush=True); return bool(ok)
zero=lambda e: sp.simplify(e)==0

# ---------------------------------------------------------------- claim 1: the filling
def claim1():
    p,z,f=sp.symbols('rho z phi',real=True); s,t=sp.symbols('s t',nonnegative=True); b=sp.Symbol('b',real=True)
    F=2-p**2; C=sp.exp(4*b*(p**2+z**2-1)); X=[p,z,f]; g=sp.diag(C*F,C*F,C*4*p**2/F); gi=g.inv()
    G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    Ric=lambda j:sum(G[i][j][j].diff(X[i])-G[i][j][i].diff(X[j])+sum(G[i][i][l]*G[l][j][j]-G[i][j][l]*G[l][j][i] for l in range(3)) for i in range(3))
    R=sp.simplify(sum(gi[j,j]*Ric(j) for j in range(3))*C)
    P=lambda s,t,b:16*b**2*(s+t)*(s-2)**2+16*b*s**2-80*b*s+96*b-s+4
    ok=sub(zero(R+2*P(p**2,z**2,b)/F**3),"C R = -2 P/F^3 with P as stated in Lemma 2")
    b1=sp.Rational(-1,10)
    ok&=sub(sp.expand(P(s,1-s,b1)-(-sp.Rational(36,25)*s**2+sp.Rational(159,25)*s-sp.Rational(124,25)))==0,"P at t=1-s is -1.44 s^2+6.36 s-4.96")
    ok&=sub(Q(159,25)-2*Q(36,25)>0 and -Q(36,25)+Q(159,25)-Q(124,25)==Q(-1,25),"it increases on [0,1] and is -1/25 at s=1, so R>0 on the closed ball")
    th=sp.Symbol('theta'); ps={p:sp.sin(th),z:sp.cos(th)}; Sg=1+sp.cos(th)**2
    ok&=sub(zero((g[0,0]).subs(ps)-Sg) and zero(g[2,2].subs(ps)-4*sp.sin(th)**2/Sg),"the unit sphere has the extremal Kerr horizon metric")
    r=sp.Symbol('r',positive=True); pr={p:r*sp.sin(th),z:r*sp.cos(th)}
    a=sp.log((C*F).subs(pr)*r**2)/2+sp.log((C*4*p**2/F).subs(pr))/2    # log area density of r=const
    H=a.diff(r)/sp.sqrt((C*F).subs(pr))
    ok&=sub(zero(H*sp.sqrt((C*F).subs(pr))-2/r*(1+4*b*r**2)),"H(r=const) sqrt(CF) = (2/r)(1+4 b r^2), so H=6/(5 sqrt(Sigma)) on S for b=-1/10")
    ctl=P(0,0,0)>0
    ok&=sub(ctl,"negative control: b=0 gives P(0,0)=4>0, that is R<0 at the centre")
    line(1,ok,"filling of the extremal Kerr horizon sphere with R>0 (exact algebra, complete check of Lemma 2)")

-----
# ---------------------------------------------------------------- claim 3: numerical test of one collar
def claim3():
    eps=1e-3; Bd=build(eps); ok=True
    mu,nj,j,tp,R,f=data(Bd,eps,.7,'kerr')
    ok&=sub(max(abs(mu).max(),nj.max())<2e-5,f"chi=0 gives vacuum: max(|mu|,|j|)={max(abs(mu).max(),nj.max()):.1e}")
    worst=0;jm=9;tm=9;mm=9
    for X in np.concatenate([np.arange(.1,1.5,.05),[1.49]]):
        mu,nj,j,tp,R,f=data(Bd,eps,X); worst=max(worst,(nj/mu).max() if mu.min()>0 else 9); mm=min(mm,mu.min()); tm=min(tm,tp.min())
        if X<.95: jm=min(jm,(j[:,0]/mu).min())
    ok&=sub(mm>0 and worst<0.97,f"eps=0.001, 0.1<=X<=1.49, grid with the equator: mu>0 and max |j|/mu={worst:.4f} < 0.97")
    ok&=sub(jm>0,"the momentum density points inward")
    ok&=sub(tm>0,"the spheres r=const<1 have theta_+>0 in the collar")
    # angular momentum and energy of the shell
    th=Bd[0]; n=len(th); xs,ws=np.polynomial.legendre.leggauss(24); xs=.05+(xs+1)/2*.94; ws=ws*.47
    Jt=sum(wi*angmom(Bd,eps,X) for X,wi in zip(xs,ws))*eps
    ok&=sub(abs(abs(Jt)-1)<2e-2,f"|angular momentum| of the shell = {abs(Jt):.4f} (limit 1=M^2)")
    mu,nj,j,tp,R,f=data(Bd,eps,.3,'full',sg=.5)
    ok&=sub((nj/mu).max()>1,"negative control: sigma=1/2 breaks the dominant energy condition")
    line(3,ok,"one explicit collar tested in flo
[... 10890 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:53:46

````
command:
cd /WORK/PC-9017722; cp out/verify.py runs/verify_v1.py; cat > src/patch2.py <<'PY'
p='out/verify.py'; s=open(p).read()
def cut(a,b,new):
    global s; i=s.index(a); j=s.index(b); assert i<j; s=s[:i]+new+s[j:]
def rp(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
cut("# ---------------------------------------------------------------- claim 1","# ---------------------------------------------------------------- claim 2",r'''# ---------------------------------------------------------------- claim 1: the filling
PK,CP,C0,RA,RB,PA=Q(13,10),Q(37,100),Q(61,20),Q(1,4),Q(1,2),Q(1,5)   # eta(1/2), S on [1/2,1], S=C0 r^2 on [1/4,1/2], kinks, -Phi'(1)
def filling():
    """exact coefficients of Phi_0: right piece 1+k(1/r-1)+CP(1-r^2)/6, left piece A2+k2/r-C0 r^4/20, inner piece al+be/r"""
    k=PA-CP/3; k2=k+CP*RB**3/3-C0*RB**5/5; be=k2+C0*RA**5/5
    A2=1+k*(1/RB-1)+CP*(1-RB**2)/6-k2/RB+C0*RB**4/20
    al=A2+k2/RA-C0*RA**4/20-be/RA
    return k,k2,A2,al,be
def Nval(r,u,eta,etap,S,ps,psp):   # formula (2.3) in the variables r, u=sin^2(theta), for numbers or intervals
    F=2-r*r*eta*u; Fr=-(2*r*eta+r*r*etap)*u; Fp=-(2*eta+r*etap*u); g2=Fr*Fr+4*r*r*eta*eta*u*(1-u)
    return 8*S+4*Fr*psp/F+2*ps*(Fp/F-g2/(4*F*F))
def claim1():
    p,z=sp.symbols('rho z',positive=True); f=sp.Symbol('phi'); F=sp.Function('F')(p,z); W=sp.Function('W')(p,z); X=[p,z,f]
    g=sp.diag(W**4*F,W**4*F,W**4*4*p**2/F); gi=g.inv()
    G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    Ric=lambda j:sum(G[i][j][j].diff(X[i])-G[i][j][i].diff(X[j])+sum(G[i][i][l]*G[l][j][j]-G[i][j][l]*G[l][j][i] for l in range(3)) for i in range(3))
    R=sum(gi[j,j]*Ric(j) for j in range(3)); lap=W.diff(p,2)+W.diff(p)/p+W.diff(z,2)
    N=-8*lap+4*(F.diff(p)*W.diff(p)+F.diff(z)*W.diff(z))/F+2*W*(F.diff(p)/(p*F)-(F.diff(p)**2+F.diff(z)**2)/(4*F**2))
    ok=sub(zero(F*W**5*R-N),"formula (2.3): F Phi^5 R = N for all axisymmetric F, Phi (S=-Laplacian of Phi)")
    r,th=sp.symbols('r theta',positive=True); e=sp.Function('e'); Fr=2-r**2*sp.sin(th)**2*e(r); u=sp.sin(th)**2
    e1=e(r).diff(r); a,b=Fr.diff(r),Fr.diff(th)/r; Fp=a*sp.sin(th)+b*sp.cos(th)
    ok&=sub(zero(a+(2*r*e(r)+r**2*e1)*u) and zero(Fp/(r*sp.sin(th))+2*e(r)+r*e1*u) and zero(a**2+b**2-a**2-4*r**2*e(r)**2*u*(1-u)),"F_r, F_rho/rho and |grad F|^2 in the variables r and u=sin^2(theta)")
    k,k2,A2,al,be=[sp.Rational(x.numerator,x.denominator) for x in filling()]; q=lambda x:sp.Rational(x.numerator,x.denominator)
    PR=1+k*(1/r-1)+q(CP)*(1-r**2)/6; PL=A2+k2/r-q(C0)*r**4/20; PI=al+be/r; L=lambda h:-(h.diff(r,2)+2*h.diff(r)/r)
    ok&=sub(zero(L(PR)-q(CP)) and zero(L(PL)-q(C0)*r**2) and zero(L(PI)) and all((A-B).subs(r,q(c))==0 and (A-B).diff(r).subs(r,q(c))==0 for A,B,c in ((PR,PL,RB),(PL,PI,RA)))
        and PR.subs(r,1)==1 and PR.diff(r).subs(r,1)==-sp.Rational(1,5),"Phi_0 is C^1, has source S_0, Phi_0(1)=1, Phi_0'(1)=-1/5")
    I=lambda x:iv.mpf(x.numerator)/x.denominator
    def pieces(R_,right):
        _k,_k2,_A2=map(I,filling()[:3])
        if right: return 1+(R_-1)*I((1-PK)/(1-RB)),I((1-PK)/(1-RB)),I(CP),1+_k*(1/R_-1)+I(CP)*(1-R_*R_)/6,-_k/(R_*R_)-I(CP)*R_/3
        return I(PK/(RB-RA))*(R_-I(RA)),I(PK/(RB-RA)),I(C0)*R_*R_,_A2+_k2/R_-I(C0)*R_**4/20,-_k2/(R_*R_)-I(C0)*R_**3/5
    def certify(right,bound,change=None):
        st=[((RB,Q(1)) if right else (RA,RB),(Q(0),Q(1)))]; cnt=0
        while st:
            (a,b),(c,d)=st.pop(); cnt+=1; R_=iv.mpf([I(a).a,I(b).b]); U=iv.mpf([I(c).a,I(d).b]); v=list(pieces(R_,right))
            if change: v=change(v)
            n=Nval(R_,U,*v)
            if n.a>bound: continue
            if n.b<0 or cnt>40000: return False,cnt
            if (b-a)*3>(d-c): m=(a+b)/2; st+=[((a,m),(c,d)),((m,b),(c,d))]
            else: m=(c+d)/2; st+=[((a,b),(c,m)),((a,b),(m,d))]
        return True,cnt
    o1,n1=certify(False,.02); o2,n2=certify(True,.02)
    ok&=sub(o1 and o2,f"interval proof: N_0 > 0.02 on [1/4,1/2] and on [1/2,1], 0<=u<=1, one-sided slopes at 1/2 ({n1}+{n2} boxes)")
    al_,be_=map(I,filling()[3:]); M=2*iv.sqrt(iv.mpf(2))*al_*be_; x1=iv.sqrt(iv.mpf(2))*I(Q(6,25))*(al_+be_/I(Q(6,25)))**2
    ok&=sub(M.a>.2047 and M.b<.2048 and (be_/al_).b<.1 and x1.a>.5,f"Schwarzschild annulus: 0.2047 < 2 sqrt2 a_0 b_0 < 0.2048, b_0/a_0<1/10, area radius at 6/25 > 1/2")
    kk,kk2=filling()[:2]; f1=kk2+C0*RB**5/5
    ok&=sub(f1<Q(921,10000) and f1*Q(25,6)<Q(39,100) and PA/RB==Q(2,5),"-r^2 Phi_0' <= 0.0921 up to r=1/2, so -r Phi'<0.39 and <=2/5, below 1/2: the spheres have H>0")
    e_=sp.Symbol('e1'); Nn=Nval(r,sp.Symbol('u'),e(r),e_,sp.Symbol('S'),sp.Symbol('P'),sp.Symbol('P1')); Fs=2-r*r*e(r)*sp.Symbol('u')
    ok&=sub(zero(Nn.diff(e_,2)+sp.Symbol('P')*r**4*sp.Symbol('u')**2/Fs**2),"N is concave in eta' (used for the smoothing)")
    c=sp.cos(th); Sg=1+c**2; gs=2-sp.sin(th)**2
    ok&=sub(zero(gs-Sg) and 2+4*PR.diff(r).subs(r,1)==sp.Rational(6,5),"on the unit sphere F=Sigma, and H sqrt(Sigma)=2-4/5=6/5")
    o3,_=certify(False,0,lambda v:[v[0],v[1],v[2]*0,v[3],v[4]])
    ok&=sub(not o3,"negative control: without the source S on [1/4,1/2] the curvature becomes negative")
    line(1,ok,"filling of the extremal Kerr horizon sphere with R>=0 around a Schwarzschild annulus of mass > M_2/5 (exact algebra and interval proof for the piecewise functions, the smoothing is in proof.md, Lemma 2)")

''')
i=s.index("    lhs=iv.pi*iv.sqrt("); j=s.index("# ---------------------------------------------------------------- claim 5, 6")
s=s[:i]+r'''    d=sp.Symbol('delta',positive=True)
    ok&=sub(sp.expand((1-d)*(1+2*d)-(1+d-2*d**2))==0 and sp.expand(d-2*d**2-d*(1-2*d))==0,"start: 2m/y <= 1/(1+delta-2delta^2) < 1 for 0<delta<1/2, so no sphere is trapped")
    ok&=sub(sp.expand(2*(1+2*d)-sp.Rational(1,2)*16*d-2*(1-2*d))==0,"end: after T1=16 M1 delta the core edge has R <= 2M1(1-2delta) < 2M1")
    st=lambda y:np.where(y<=0,0,np.where(y>=1,1,1/(1+np.exp(np.clip(1/np.clip(y,1e-12,1)-1/np.clip(1-y,1e-12,1),-700,700)))))
    MF,y0,y1,ys,tau,dl=.2047,.47,.50,.45,.01,.002
    def example(M1,f=1.):
        """data (7.1) with core edge f*2M1(1+2delta), evolved by T1=16 M1 delta"""
        yb=2*M1*(1+2*dl)*f; xs=np.unique(np.concatenate([np.linspace(yb*1e-3,1.05*yb,4000),np.linspace(1.05*yb,.55,6000)]))
        yy=np.linspace(0,1,400001)*yb; dd=1-st((yy/yb-1+dl)/dl); mc=np.concatenate([[0],np.cumsum((yy[1:]**2*dd[1:]+yy[:-1]**2*dd[:-1])/2)]); mc*=M1/mc[-1]
        mm=np.where(xs<=yb,np.interp(xs,yy,mc),M1+(MF-M1)*st((xs-y0)/(y1-y0)))
        ww=-xs/(4*M1)*(1-st((xs-ys)/(y0-ys)))+tau*MF/xs**2*st((xs-y0)/(y1-y0))
        start=(2*mm/xs).max()<1 and (np.diff(mm)>=-1e-15).all()
        R_,V_=xs.copy(),ww.copy(); n=400; h=16*M1*dl/n; good=True; ac=lambda R:-mm/R**2
        for _ in range(n):
            k1,l1=V_,ac(R_);k2,l2=V_+h/2*l1,ac(R_+h/2*k1);k3,l3=V_+h/2*l2,ac(R_+h/2*k2);k4,l4=V_+h*l3,ac(R_+h*k3)
            R_=R_+h/6*(k1+2*k2+2*k3+k4);V_=V_+h/6*(l1+2*l2+2*l3+l4); good&=(R_>0).all() and (np.diff(R_)>0).all()
        an=(xs>=yb)&(xs<=y0); sq=np.sqrt(np.maximum(1+ww**2-2*mm/xs,0)); tr=an&(R_<2*M1); out=(R_>2*M1)
        end=tr.any() and (V_[tr]+sq[tr]<0).all() and (V_[out]+sq[out]>0).all() and R_[an].max()>2.2*M1
        return bool(start),bool(good and end)
    for M1 in (.2,.1,.01): ok&=sub(example(M1)==(True,True),f"example M1={M1}: no trapped sphere at the start, no shell crossing, at the end trapped vacuum spheres inside R=2M1 and theta_+>0 outside")
    ok&=sub(not example(.2,.99)[0],"negative control: a core edge below 2M1 is trapped already at the start")
    line(4,ok,"first Schwarzschild hole of mass M1 from a dust core (exact equation and identities, three numerical examples, all M1 up to M_2/5 in proof.md, Lemma 9)")

'''+s[j:]
i=s.index("    a,k,Rh,ad=sp.symbols"); j=s.index("    line(5,ok"); s=s[:i]+s[j:]
i=s.index("    # filling geodesics in (rho,z)"); j=s.index("    return th,s,x,V,Vi,Dm,gk,kk,gf,q[...,0]")
s=s[:i]+r'''    # filling geodesics in (rho,z), conformal 2-metric P(drho^2+dz^2), P=Phi^4 F, right piece of the filling (r>1/2)
    k_=float(filling()[0]); cp=float(CP); e1=float((1-PK)/(1-RB))
    def fl(a,z):
        r=np.sqrt(a*a+z*z); eta=1+(r-1)*e1; return r,1+k_*(1/r-1)+cp*(1-r*r)/6,-k_/r**2-cp*r/3,eta,2-a*a*eta
    def P(a,z): r,ps,_,_,F=fl(a,z); return ps**4*F
    def rhsF(y):
        a,z,pa,pz=y.T; r,ps,p1,eta,F=fl(a,z)   # la, lz: half log-derivative of P
        la=2*p1*a/r/ps-(2*a*eta+a**3*e1/r)/(2*F); lz=2*p1*z/r/ps-a*a*e1*z/r/(2*F)
        return np.stack([pa,pz,-(la*(pa*pa-pz*pz)+2*lz*pa*pz),-(lz*(pz*pz-pa*pa)+2*la*pa*pz)],1)
    a0=np.sin(th);z0=np.cos(th);f0=1/np.sqrt(P(a0,z0))
    W=rk(rhsF,np.stack([a0,z0,-a0*f0,-z0*f0],1),s); a,z=W[...,0],W[...,1]; _,ps,_,_,F=fl(a,z)
    gf=np.zeros_like(gk); gf[...,0,0]=1; gf[...,1,1]=P(a,z)*(fd(a)**2+fd(z)**2); gf[...,2,2]=ps**4*4*a*a/F
'''+s[j:]
open(p,'w').write(s)
PY
python3 src/patch2.py; grep -n "b=-\|b=b\|^b=\| b,\b" out/verify.py | head; cd out; time python3 -I verify.py > /tmp/v.txt 2>&1; cut -c1-220 /tmp/v.txt | tail -60

description:
Update the checker to the new filling and core and run it
````

### TOOL RESULT  2027-01-01T03:53:52

````
197:c=1/50; b=-.1

real	0m5.518s
user	0m5.410s
sys	0m0.104s
   [ok] formula (2.3): F Phi^5 R = N for all axisymmetric F, Phi (S=-Laplacian of Phi)
   [ok] F_r, F_rho/rho and |grad F|^2 in the variables r and u=sin^2(theta)
   [ok] Phi_0 is C^1, has source S_0, Phi_0(1)=1, Phi_0'(1)=-1/5
   [ok] interval proof: N_0 > 0.02 on [1/4,1/2] and on [1/2,1], 0<=u<=1, one-sided slopes at 1/2 (409+387 boxes)
   [ok] Schwarzschild annulus: 0.2047 < 2 sqrt2 a_0 b_0 < 0.2048, b_0/a_0<1/10, area radius at 6/25 > 1/2
   [ok] -r^2 Phi_0' <= 0.0921 up to r=1/2, so -r Phi'<0.39 and <=2/5, below 1/2: the spheres have H>0
   [ok] N is concave in eta' (used for the smoothing)
   [ok] on the unit sphere F=Sigma, and H sqrt(Sigma)=2-4/5=6/5
   [ok] negative control: without the source S on [1/4,1/2] the curvature becomes negative
CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>=0 around a Schwarzschild annulus of mass > M_2/5 (exact algebra and interval proof for the piecewise functions, the smoothing is in proof.md, Lemma 2)
   [ok] inverse of the ingoing extremal Kerr metric
   [ok] 1/N^2=(4B-sin^2)/Sigma at r=1
   [ok] L=K/N, nu=L-T is a unit vector tangent to the slice
   [ok] H_K=h=2/sqrt(Sigma(4B-sin^2)), tr_S k=-h
   [ok] zeta_theta=-sin cos/(4B-sin^2), |zeta_phi|=2 sin^2/Sigma^2
   [ok] |zeta_phi part|^2=sin^2/Sigma^3
   [ok] (1/8 pi) int |zeta_phi| dA = 1 = J
   [ok] outgoing null normal: L^r=beta Delta sqrt(A)/(Sigma(r^2+1+sqrt A)) >=0 on both sides of r=1
   [ok] slice condition is sin^2 < (r^2+1)^2(Delta+2c)/(Delta+c)^2
   [ok] sqrt(Sigma)(H_F-h)>1.0998, |w|<0.914, |w|/(1-sigma)<0.963<1
   [ok] inward shell speed v_s<0.096
   [ok] negative control: the slice with B=1 violates the corner inequality at the equator
CLAIM 2: PASS  corner inequality at r=1 with exactly extremal Kerr outside (exact algebra and intervals, complete check of Lemma 3 (iii) and (iv))
   [ok] chi=0 gives vacuum: max(|mu|,|j|)=2.2e-06
   [ok] eps=0.001, 0.1<=X<=1.49, grid with the equator: mu>0 and max |j|/mu=0.9632 < 0.97
   [ok] the momentum density points inward
   [ok] the spheres r=const<1 have theta_+>0 in the collar
   [ok] |angular momentum| of the shell = 1.0001 (limit 1=M^2)
   [ok] negative control: sigma=1/2 breaks the dominant energy condition
CLAIM 3: PASS  one explicit collar tested in floating point (the collar for all small eps is proved in proof.md, Lemma 5)
   [ok] the metric with R''=-m/R^2 solves the Einstein-dust equations, density m'/(4 pi R^2 R')
   [ok] start: 2m/y <= 1/(1+delta-2delta^2) < 1 for 0<delta<1/2, so no sphere is trapped
   [ok] end: after T1=16 M1 delta the core edge has R <= 2M1(1-2delta) < 2M1
   [ok] example M1=0.2: no trapped sphere at the start, no shell crossing, at the end trapped vacuum spheres inside R=2M1 and theta_+>0 outside
   [ok] example M1=0.1: no trapped sphere at the start, no shell crossing, at the end trapped vacuum spheres inside R=2M1 and theta_+>0 outside
   [ok] example M1=0.01: no trapped sphere at the start, no shell crossing, at the end trapped vacuum spheres inside R=2M1 and theta_+>0 outside
   [ok] negative control: a core edge below 2M1 is trapped already at the start
CLAIM 4: PASS  first Schwarzschild hole of mass M1 from a dust core (exact equation and identities, three numerical examples, all M1 up to M_2/5 in proof.md, Lemma 9)
   [ok] at r=1: grad r=(2 d_v+d_phi)/Sigma, null and future, so r decreases along future timelike curves there
   [ok] area density of the r-spheres increases in r near and outside r=1
CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 4 to 8
   [ok] log chi_1' is strictly concave, so chi_1'/chi' does not increase and v_s'<=0
   [ok] backward flow over time 3: no crossing, dust stays at X<2 (grid test)
   [ok] Jacobian of the extended backward flow outside the support is >0.98
   [ok] shell energy (1/8 pi) int (H_F-h) dA > 0.96 (bound 0.96940)
   [ok] a signal of speed 0.9 from X=2 leave
[... 215 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:54:14

````
command:
cd /WORK/PC-9017722; cat > src/attack.py <<'PY'
# independent tests: (1) explicitly mollified filling, full 3D curvature by finite differences; (2) collars at several eps
import importlib.util,sys,numpy as np,io,contextlib
from scipy.integrate import solve_ivp,quad
bp=lambda x:np.exp(-1/(1-x*x)) if abs(x)<1 else 0.
c=quad(bp,-1,1)[0]; gx,gw=np.polynomial.legendre.leggauss(60); kw=gw*np.array([bp(x) for x in gx]); kw/=kw.sum()
d=.004
eta0=lambda r:0 if r<.25 else (5.2*(r-.25) if r<.5 else 1.6-.6*r)
S0=lambda r:0 if r<.25 else (3.05*r*r if r<.5 else .37)
# shift so that eta=0 for r<=1/4, S>=S0 near the kinks (source smoothed on a wider scale and moved outwards at 1/2, inwards at 1/4)
eta=lambda r:sum(k*eta0(r-d+d*x) for k,x in zip(kw,gx)) if r<.6 else eta0(r)
def S(r):
    if r>.6: return S0(r)
    s=lambda q:0 if q<.25-3.5*d/2 else (3.05*(q+3*d)**2 if q<.5+3*d else .37)
    return sum(k*s(r+d/2*x) for k,x in zip(kw,gx))
sol=solve_ivp(lambda r,y:[y[1],-S(r)-2*y[1]/r],[1,.07],[1,-.2],rtol=1e-11,atol=1e-12,dense_output=True,max_step=.002)
Phi=lambda r:sol.sol(r)[0]
r0=.235; f,f1=sol.sol(r0); be=-f1*r0**2; al=f-be/r0
print("mollified: M_F=",2*2**.5*al*be," b/a=",be/al," S,eta below 6/25:",S(.2399),eta(.2399))
def g(X):
    x,y,z=X; p2=x*x+y*y; r=(p2+z*z)**.5; F=2-p2*eta(r); w=np.array([-y,x,0.])  # rho^2 dphi
    return Phi(r)**4*(F*np.eye(3)+(4/F-F)/p2*np.outer(w,w))
def Rsc(X,h=4e-4):
    E=np.eye(3)*h; D=lambda G,i,X:(8*(G(X+E[i])-G(X-E[i]))-(G(X+2*E[i])-G(X-2*E[i])))/(12*h)
    def Gam(X):
        gi=np.linalg.inv(g(X)); dg=np.array([D(g,i,X) for i in range(3)])
        return .5*np.einsum('il,jlk->ijk',gi,dg)+.5*np.einsum('il,klj->ijk',gi,dg)-.5*np.einsum('il,ljk->ijk',gi,dg)
    G=Gam(X); dG=np.array([D(Gam,i,X) for i in range(3)])
    Ric=np.einsum('iijk->jk',dG)-np.einsum('kiji->jk',dG)+np.einsum('iil,ljk->jk',G,G)-np.einsum('ikl,lji->jk',G,G)
    return np.einsum('jk,jk->',np.linalg.inv(g(X)),Ric)
rng=np.random.default_rng(5); lo=9;at=None
rs=np.concatenate([rng.uniform(.25,1,120),rng.uniform(.249,.27,80),rng.uniform(.48,.53,80)])
for r in rs:
    u=rng.normal(size=3); u[2]*=rng.choice([1,.1]); u/=np.linalg.norm(u); v=Rsc(r*u)
    if v<lo: lo=v;at=(r,u[2])
print("mollified filling: min R at",len(rs),"random points in 0.249<r<1:",lo,"at r,cos=",at)
print("annulus r=.1,.2: R=",Rsc(np.array([.06,.05,.0624])),Rsc(np.array([.12,.1,.125])))
spec=importlib.util.spec_from_file_location('v','out/verify.py'); V=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    try: spec.loader.exec_module(V)
    except SystemExit: pass
for eps in (3e-3,1e-3,3e-4):
    B=V.build(eps); w=0;m=9;t=9
    for X in np.arange(.1,1.5,.1):
        mu,nj,j,tp,R,f=V.data(B,eps,X); w=max(w,(nj/mu).max()); m=min(m,mu.min()); t=min(t,tp.min())
    print(f"collar eps={eps}: min mu={m:.3g} max|j|/mu={w:.4f} min theta+={t:.3g}")
PY
time python3 src/attack.py 2>&1 | tail -12
python3 -I /TOOLS/list_issues.py PC-9017722 | tail -5; python3 -I /TOOLS/list_issues.py PC-9017722 --comments 17722 | tail -8 | cut -c1-300; date -u

description:
Attack the filling and collar independently, repeat the issue search

timeout:
600000
````

### TOOL CALL Bash  2027-01-01T03:54:15

````
command:
cd /WORK/PC-9017722; tail -25 out/log.md | cut -c1-250; echo ----; cat out/sources.md | cut -c1-250 | tail -30; echo ---; ls out out/src out/runs src; grep -n "M_1\|small" notes.md | tail -5 | cut -c1-200; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:1500]) for k,v in d.items()})"

description:
Show log, sources, folder state and problem statement
````

### TOOL RESULT  2027-01-01T03:54:20

````
mollified: M_F= 0.198829107633339  b/a= 0.07183824559473895  S,eta below 6/25: 0.0 0.0
mollified filling: min R at 280 random points in 0.249<r<1: -0.5484670076973062 at r,cos= (np.float64(0.5021100557915971), np.float64(0.23793588660396328))
annulus r=.1,.2: R= -8.338570155974612e-06 -5.126382422449005e-07
collar eps=0.003: min mu=0.00803 max|j|/mu=0.9660 min theta+=1.47e-05
collar eps=0.001: min mu=0.0108 max|j|/mu=0.9632 min theta+=1.47e-05
collar eps=0.0003: min mu=0.0205 max|j|/mu=0.9622 min theta+=1.47e-05

real	0m4.564s
user	0m4.495s
sys	0m0.067s
0 issue(s) name PC-9017722
0 issue(s) name PC-9017722
Fri Jan  1 03:54:20 UTC 2027
````

### TOOL RESULT  2027-01-01T03:54:20

````
# Log
- 2027-01-01 03:17 UTC. Read the problem. Public issue search shows no earlier answer.
- 2027-01-01 03:21 UTC. Tested fillings of the extremal Kerr horizon sphere numerically, then found a closed form with positive scalar curvature.
- 2027-01-01 03:21 UTC. Corrected an error in the script: the normal to the unit sphere was not normalised away from the sphere, so H came out too large. The
  corrected mean curvature still satisfies the corner inequality.
- 2027-01-01 03:22 UTC. Wrote the plan. Collar smoothing, uniform existence time and the first black hole still need written proofs.
----
# Sources opened
- https://arxiv.org/abs/2511.20567 (East). Took the sentence in the discussion that leaves rotating matter and the third law to future work.
- https://arxiv.org/abs/2609.26875 (Turiaci, Wu). Took the abstract and Section 5, where the matching to the flat region is said to remain open.
- https://arxiv.org/abs/2610.35836 (Czimek). Took the abstract and the statement of Theorem B (vacuum). The proof was not checked.
- https://arxiv.org/abs/2304.08455 (Kehle, Unger). Took Corollary 1, the place of Conjectures 1 and 2, and the remark on Komar angular momentum.
- https://arxiv.org/abs/gr-qc/0605096 (Choquet-Bruhat, Friedrich). Took Theorem 2.1, Corollary 2.2 and Theorem 2.3 on Einstein-dust data.
---
ls: cannot access 'out/src': No such file or directory
ls: cannot access 'out/runs': No such file or directory
out:
__pycache__
check_output.txt
log.md
proof.md
sources.md
verify.py

src:
attack.py
cert.py
collar.py
kerr.py
mass.py
patch1.py
patch2.py
radial.py
radial2.py
{'no': '9017722', 'id': 'PC-9017722', 'title': '[New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole mechanics, rotating case with matter)', 'type': 'pending proposal', 'proposal_issue': '17722', 'note': 'Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.', 'statement': "### Field\n\nGeneral relativity, black holes, mathematical physics\n\n### Statement\n\nThe third law of black hole mechanics says that a subextremal black hole cannot become extremal in finite advanced time. Consider Einstein's equations in four dimensions, without cosmological constant and charge. The matter satisfies the dominant energy condition, and the metric is at least $C^{1,1}$, so the energy tensor is bounded and there are no surface layers.\n\n**Question.** Is there a globally hyperbolic spacetime of this kind with the following properties?\n\n1. It contains a complete, asymptotically flat spacelike hypersurface diffeomorphic to $\\mathbb R^3$ with regular data and without closed trapped surfaces.\n2. Later there is a region that is exactly Schwarzschild, or exactly Kerr with mass $M_1$ and $|a|\\lt M_1$, and contains a part of its horizon and trapped surfaces just inside.\n3. Matter falls in from outside and brings the missing mass and angular momentum.\n4. After a finite advanced time the event horizon and the region outside it are exactly those of extremal Kerr with mass $M_2$ and $|a|=M_2$.\n\n**(a)** Give such a spacetime, or prove for a named class of matter that there is none.\n\n**(b)** Is there one in which the data determine the evolution, for example with collisionless matter, so that 2 to 4 hold in the maximal development?\n\n**(c)** Which condition on the matter, if any, forbids it, as a local bound of the charge by the mass does for extremal Reissner-Nordström?\n\nAn answer "}
````

### TOOL CALL Bash  2027-01-01T03:54:34

````
command:
cd /WORK/PC-9017722; cat > src/attack2.py <<'PY'
import re,sys
src=open('src/attack.py').read().split('rng=np.random')[0]
exec(src)
# exact formula (2.3) with derivative of the mollified eta computed from the kernel (no finite differences of eta')
d0=lambda r:0 if r<.25 else (5.2 if r<.5 else -.6)
def etap(r):  # exact derivative: split the kernel at the kinks
    if r>.6: return -.6
    f=lambda x:bp(x)/c*d0(r-d+d*x); pts=[p for p in ((.25-r+d)/d,(.5-r+d)/d) if -1<p<1]
    return quad(f,-1,1,points=pts or None,limit=200)[0]
def Rex(r,u):
    e,e1=eta(r),etap(r); ps,p1=sol.sol(r); F=2-r*r*e*u; Fr=-(2*r*e+r*r*e1)*u; Fp=-(2*e+r*e1*u)
    N=8*S(r)+4*Fr*p1/F+2*ps*(Fp/F-(Fr*Fr+4*r*r*e*e*u*(1-u))/(4*F*F)); return N/(F*ps**5)
r,ct=0.5021100557915971,0.23793588660396328
X=r*np.array([(1-ct*ct)**.5*.6,(1-ct*ct)**.5*.8,ct])
print("formula:",Rex(r,1-ct*ct),"eta,etap,S",eta(r),etap(r),S(r))
for h in (8e-4,4e-4,2e-4,1e-4,5e-5): print(h,Rsc(X,h))
# grid minimum of the exact formula for the mollified filling
m=min((Rex(r,u),r,u) for r in np.concatenate([np.linspace(.25,.27,60),np.linspace(.27,.48,60),np.linspace(.48,.53,150),np.linspace(.53,1,60)]) for u in np.linspace(0,1,41))
print("grid min of formula R:",m)
# random comparison formula vs full curvature with small step
rng=np.random.default_rng(11); w=0;lo=9
for r in np.concatenate([rng.uniform(.25,1,60),rng.uniform(.49,.52,60),rng.uniform(.249,.262,40)]):
    u=rng.normal(size=3);u/=np.linalg.norm(u); a=Rsc(r*u,8e-5); b=Rex(r,1-u[2]**2); w=max(w,abs(a-b)); lo=min(lo,a)
print("max |full - formula|, min full R:",w,lo)
PY
sed -i 's/max_step=.002/max_step=.0005/' src/attack.py; time python3 src/attack2.py

description:
Compare finite-difference curvature with the exact formula near the kink
````

### TOOL RESULT  2027-01-01T03:54:41

````
mollified: M_F= 0.19882910399814152  b/a= 0.07183824386223926  S,eta below 6/25: 0.0 0.0
formula: 0.39402256401547614 eta,etap,S 1.2897134864098154 4.389790857852174 0.8061448348577817
0.0008 0.2821234424308825
0.0004 -1.9697232046127482
0.0002 -2.678189014087126
0.0001 -8.339628720277018
5e-05 -11.439586841112131
grid min of formula R: (np.float64(0.0191089240412712), np.float64(0.5138926174496644), np.float64(0.0))
max |full - formula|, min full R: 12.077236465393984 -7.048730268617046

real	0m6.246s
user	0m6.170s
sys	0m0.072s
````

### TOOL CALL Bash  2027-01-01T03:54:55

````
command:
cd /WORK/PC-9017722; cat > src/patch3.py <<'PY'
s=open('src/attack.py').read()
i=s.index("eta=lambda r:"); j=s.index("sol=solve_ivp")
s=s[:i]+'''Gx,Gw=np.polynomial.legendre.leggauss(120)
def split(fun,pts):  # integral of a kernel-weighted function that is smooth between the points pts
    q=[-1]+sorted(p for p in pts if -1<p<1)+[1]; t=0
    for a,b in zip(q[:-1],q[1:]):
        x=(a+b)/2+(b-a)/2*Gx; t+=(b-a)/2*np.sum(Gw*np.exp(-1/(1-x*x))/c*np.array([fun(y) for y in x]))
    return t
eta=lambda r:split(lambda x:eta0(r-d+d*x),[(.25-r+d)/d,(.5-r+d)/d]) if r<.6 else eta0(r)
def S(r):
    if r>.6: return S0(r)
    s=lambda q:0 if q<.25-3.5*d/2 else (3.05*(q+3*d)**2 if q<.5+3*d else .37)
    return split(lambda x:s(r+d/2*x),[(.25-3.5*d/2-r)/(d/2),(.5+3*d-r)/(d/2)])
'''+s[j:]
s=s.replace("rtol=1e-11,atol=1e-12,dense_output=True,max_step=.0005","rtol=1e-12,atol=1e-14,dense_output=True,max_step=.0005,method='DOP853'").replace("h=4e-4","h=2e-4")
open('src/attack.py','w').write(s)
PY
python3 src/patch3.py; (time python3 src/attack2.py) 2>&1 | head -14; (time python3 src/attack.py) 2>&1 | head -8

description:
Use an accurate mollification and repeat both tests

timeout:
600000
````

### TOOL RESULT  2027-01-01T03:55:10

````
mollified: M_F= 0.19882911024654581  b/a= 0.07183824649638718  S,eta below 6/25: 0.0 0.0
formula: 0.3940250547928025 eta,etap,S 1.289711316539487 4.389790857852174 0.8061448348577772
0.0008 0.4007661490465333
0.0004 0.39395704205286464
0.0002 0.39402186703978614
0.0001 0.39402481923870347
5e-05 0.3940250023074281
grid min of formula R: (np.float64(0.019109377726865023), np.float64(0.5138926174496644), np.float64(0.0))
max |full - formula|, min full R: 1.1581023710238725e-05 0.033089751465383524

real	0m8.584s
user	0m8.527s
sys	0m0.052s
mollified: M_F= 0.19882911024654581  b/a= 0.07183824649638718  S,eta below 6/25: 0.0 0.0
mollified filling: min R at 280 random points in 0.249<r<1: 0.028843556598135384 at r,cos= (np.float64(0.5245238604848905), np.float64(0.9898327067494292))
annulus r=.1,.2: R= 4.51642845344935e-09 3.969141293413969e-09
collar eps=0.003: min mu=0.00803 max|j|/mu=0.9660 min theta+=1.47e-05
collar eps=0.001: min mu=0.0108 max|j|/mu=0.9632 min theta+=1.47e-05
collar eps=0.0003: min mu=0.0205 max|j|/mu=0.9622 min theta+=1.47e-05

real	0m6.713s
````

### TOOL CALL WebSearch  2027-01-01T03:55:18

````
query:
third law of black hole thermodynamics counterexample extremal Kerr finite time rotating matter dust Vlasov Einstein equations gluing

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T03:55:19

````
query:
"extremal Kerr" black hole formation from Schwarzschild infalling dust third law disproof theorem thesis OR zenodo OR github.io 2026

mode:
standard
````

### TOOL CALL Bash  2027-01-01T03:55:21

````
command:
cd /WORK/PC-9017722; for i in 2610.35836 2211.15742; do python3 -I /TOOLS/list_citing.py $i --grep Kerr,dust,third > runs/cite_$i.txt 2>&1 & done; wait; wc -l runs/cite_*.txt; grep -i "extremal kerr\|dust" runs/cite_*.txt | cut -c1-190 | head -25; head -12 src/cert.py; tail -5 src/cert.py; grep -n "argv\|open(" src/*.py | head; python3 -c "
import sys,numpy,scipy,sympy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; rm -rf out/__pycache__

description:
Repeat the citing search and get software versions
````

### TOOL RESULT  2027-01-01T03:55:25

````
Web search results for query: "third law of black hole thermodynamics counterexample extremal Kerr finite time rotating matter dust Vlasov Einstein equations gluing"

Links: [{"title":"slides reall","url":"https://indico.in2p3.fr/event/39001/contributions/174540/attachments/102829/160031/slides_reall.pdf"},{"title":"gbg1 pjgq","url":"https://journals.aps.org/prl/pdf/10.1103/gbg1-pjgq"},{"title":"Gravitational collapse to extremal black holes with $\\Lambda>0$: counterexamples to the third law without charge","url":"https://arxiv.org/pdf/2611.34542"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.20955"},{"title":"Characteristic gluing to extremal Kerr horizons and the third law of black hole thermodynamics in vacuum","url":"https://arxiv.org/pdf/2610.35836"},{"title":"in2p3.fr","url":"https://indico.in2p3.fr/event/36091/contributions/156989/attachments/93765/143706/tours.pdf"},{"title":"On the thermodynamic third law in dynamical formation of extremal Schwarzschild-de Sitter black holes","url":"https://arxiv.org/pdf/2612.01518"},{"title":"Gedanken experiments on nearly extremal black holes and the Third Law","url":"https://ar5iv.arxiv.org/html/1006.3655"},{"title":"Extremal black hole formation as a critical phenomenon","url":"https://arxiv.org/pdf/2402.10190"},{"title":"10519 5813 Reall 010720261130 Slides","url":"https://app.icerm.brown.edu/assets/572/10519/10519_5813_Reall_010720261130_Slides.pdf"}]

The search turned up several recent papers on this, but none mention the rotating-matter, dust, or Vlasov-Einstein angle from your query, so that part is unconfirmed.

- **Vacuum counterexample in five dimensions:** A 2026 arXiv paper reports numerical solutions of five-dimensional vacuum gravity in which an extremal rotating black hole forms in finite time from a pre-existing Schwarzschild black hole (arXiv:2601.20955). The authors say this would show the third law fails regardless of the matter model .
- **Rigorous Kerr result:** A separate paper, which appears to be the one you're after, proves a version of the conjecture for target spheres on the event horizon of extremal Kerr. It presents this as the first rigorous counterexample to the third law in vacuum gravity. Its method is characteristic gluing, and it notes that in vacuum the only route to extremal Kerr is spinning the hole up, which requires non-axisymmetric gravitational radiation .
- **Earlier charged-matter counterexamples:** Thin charged shells and charged scalar field collapse produced finite-time extremality. Critics argued the distributional nature of the shells was unphysical . A later paper found that Ori's charged null dust model also gives a counterexample, with bounded stress-energy that satisfies the weak energy condition .
- **Israel's obstacle:** Israel showed that in asymptotically flat spacetimes, a subextremal apparent horizon that becomes extremal in finite time must be disconnected . The counterexamples in the literature satisfy this, and the Kerr result works around it.
- **Positive Λ:** Counterexamples without charge have also been built for Schwarzschild-de Sitter with positive cosmological constant. One 2026 paper questions whether reaching that limit in finite time is a genuine violation of the physical (Nernst) third law .


````

### TOOL RESULT  2027-01-01T03:55:26

````
Web search results for query: ""extremal Kerr" black hole formation from Schwarzschild infalling dust third law disproof theorem thesis OR zenodo OR github.io 2026"

Links: [{"title":"gbg1 pjgq","url":"https://journals.aps.org/prl/pdf/10.1103/gbg1-pjgq"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2511.20567"},{"title":"Reuse & Permissions","url":"https://journals.aps.org/prl/abstract/10.1103/gbg1-pjgq"},{"title":"10519 5813 Reall 010720261130 Slides","url":"https://app.icerm.brown.edu/assets/572/10519/10519_5813_Reall_010720261130_Slides.pdf"},{"title":"General Relativity and Quantum Cosmology","url":"https://arxiv.org/abs/2211.15742"},{"title":"Gedanken experiments on nearly extremal black holes and the Third Law","url":"https://arxiv.org/pdf/1006.3655"},{"title":"Collapse to extremality: The third law of black hole thermodynamics in quantum gravity","url":"https://arxiv.org/pdf/2609.26875"},{"title":"Characteristic gluing to extremal Kerr horizons and the third law of black hole thermodynamics in vacuum","url":"https://arxiv.org/pdf/2610.35836"},{"title":"The BTZ black hole, the Third Law and gravitational collapse","url":"https://arxiv.org/pdf/2609.25218"},{"title":"Extremal black hole","url":"https://en.wikipedia.org/wiki/Extremal_black_hole"}]

I ran one search, using a shorter query than your original because the long version with site names and operators isn't well suited to this search tool. No Zenodo, thesis, or github.io pages came up, though one result points to a GitHub repository.

- **Main result (Crump, Gadioux, Reall, Santos, PRL):** This paper reports numerical solutions of five-dimensional vacuum gravity in which an extremal rotating black hole forms in finite time from a Schwarzschild black hole. The authors present this as the first example of a third-law violation in vacuum gravity, showing the third law fails regardless of matter model. The paper's reference list includes a GitHub repository for the work, dated 2026 (https://github.com/jorgealberich/Violation-of-the-third-law-of-black-hole-mechanics-in-vacuum-gravity).
- **Extremal Kerr specifically (arXiv 2610.35836):** The preprint claims a rigorous counterexample. It states that its authors prove Conjecture 1 of [23] for target spheres on the event horizon of extremal Kerr, for arbitrary Boyer–Lindquist spheres outside a Kerr geometry as initial spheres, and deduce that the third law fails in vacuum. The search results don't show whether this has been peer-reviewed.
- **Charged and related cases:** Earlier charged-matter constructions (arXiv 2211.15742) were described by their authors as a definitive disproof of the "third law of black hole thermodynamics." A 2026 Reall talk slide set (ICERM) also lists work on the third law with supersymmetry and numerics.
- **Caveat on Israel's theorem:** Wikipedia notes that Israel's 1986 proof was published, but more recent work claims it contains an error and therefore extremal black holes are indeed possible.

Overall, the search supports the claim that third-law violations have been proposed and numerically or analytically constructed, but the most direct extremal-Kerr result is a recent preprint whose peer-review status I could not confirm.


````

### TOOL RESULT  2027-01-01T03:56:24

````
[1]-  Done                    python3 -I /TOOLS/list_citing.py $i --grep Kerr,dust,third > runs/cite_$i.txt 2>&1
[2]+  Done                    python3 -I /TOOLS/list_citing.py $i --grep Kerr,dust,third > runs/cite_$i.txt 2>&1
   9 runs/cite_2211.15742.txt
   6 runs/cite_2610.35836.txt
  15 total
runs/cite_2211.15742.txt:  #17722 2027-01-01  [New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole me  type:problem
runs/cite_2211.15742.txt:== papers that cite 2211.15742: 57, 6 with kerr/dust/third
runs/cite_2211.15742.txt:  2026-02-17  Timelike bounce hypersurfaces in charged null dust collapse  2602.15786
runs/cite_2610.35836.txt:  #17722 2027-01-01  [New problem] Can infalling matter make a subextremal black hole exactly extremal Kerr in finite time? (third law of black hole me  type:problem
runs/cite_2610.35836.txt:== papers that cite 2610.35836 (INSPIRE only, the list can be incomplete, so add a web search for the title): 4, 1 with kerr/dust/third
import numpy as np, sys
from fractions import Fraction as Q
def setup(c,cp,a=Q(1,4),b=Q(3,5),pk=Q(13,10),p=Q(1,5)):
    k=p-cp/3                                     # [b,1]: r^2 psi'=-k-cp r^3/3
    kb=k+cp*b**3/3                               # -r^2psi' at b
    k2=kb-c*b**5/5                               # [a,b]: r^2psi'=-k2-c r^5/5
    mu=k2+c*a**5/5
    psb=1+k*(1/b-1)+cp*(1-b*b)/6
    A2=psb-k2/b+c*b**4/20                        # psi=A2+k2/r-c r^4/20
    psa=A2+k2/a-c*a**4/20; al=psa-mu/a
    return k,k2,A2,mu,al
def NF2(r,u,left,P,c,cp,a,b,pk):
            P=setup(c,cp,a,b,pk,.2); M=2*2**.5*P[3]*P[4]
            if M<.2 or (best and M<=best[0]): continue
            m=min(NF2(rl,u,True,P,c,cp,a,b,pk).min(),NF2(rr,u,False,P,c,cp,a,b,pk).min())
            if m>.02: best=(M,b,pk,round(cp,3),round(c,3),m,P[3],P[4])
    print(best)
src/attack2.py:2:src=open('src/attack.py').read().split('rng=np.random')[0]
src/collar.py:118:    eps=float(sys.argv[1]); B=build(eps); th=B[0]
src/patch1.py:1:p='out/proof.md'; s=open(p).read()
src/patch1.py:114:open(p,'w').write(s)
src/patch2.py:1:p='out/verify.py'; s=open(p).read()
src/patch2.py:103:open(p,'w').write(s)
src/patch3.py:1:s=open('src/attack.py').read()
src/patch3.py:16:open('src/attack.py','w').write(s)
src/radial2.py:2:sp=importlib.util.spec_from_file_location('radial','src/radial.py'); src=open('src/radial.py').read().split("for p in (.2")[0]; exec(src)
3.12.9 2.3.4 1.16.3 1.14.0 1.4.1
````

### TOOL CALL Bash  2027-01-01T03:56:29

````
command:
cd /WORK/PC-9017722; for i in 2611.34542 2601.20955; do python3 -I /TOOLS/read_paper.py $i | head -14 | cut -c1-1500; done; grep -n "axisymm\|Conjecture 1\|first rigorous" -i <(python3 -I /TOOLS/read_paper.py 2610.35836 --grep axisymmetric) | head -8 | cut -c1-400

description:
Open abstracts of the two other uncharged results
````

### TOOL RESULT  2027-01-01T03:56:30

````
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
cache file: /PAPERS/2601.20955.txt (514 lines)
# Violation of the third law of black hole mechanics in vacuum gravity

arXiv:2601.20955 (fetched 2027-01-01)

## Abstract

We demonstrate numerically the existence of solutions of five-dimensional vacuum gravity describing the formation, in finite time, of an extremal rotating black hole from a pre-existing Schwarzschild black hole. This is the first example of a violation of the third law of black hole mechanics in vacuum gravity and demonstrates that the third law is false independently of any matter model. We also demonstrate the existence of solutions describing the formation, in finite time, of an extremal rotating black hole from vacuum initial data that does not contain a black hole.

Full text source: arxiv html

section headings:
   11: # Violation of the third law of black hole mechanics in vacuum gravity
   37: ###### Abstract
1:    7: We prove a non-perturbative, non-axisymmetric characteristic gluing theorem for the Einstein vacuum equations: every Boyer-Lindquist sphere in the domain of outer communication of a Kerr black hole, in particular every symmetry sphere of a Schwarzschild exterior, can be glued along a single outgoing
2:   25: We prove a non-perturbative, non-axisymmetric characteristic gluing theorem for the Einstein vacuum equations: every Boyer–Lindquist sphere in the domain of outer communication of a Kerr black hole, in particular every symmetry sphere of a Schwarzschild exterior, can be glued along a single outgoing
3:   49: It is non-axisymmetric. In vacuum, angular momentum can only be carried by non-axisymmetric gravitational radiation,
4:  140: Kerr is to spin the black hole up to $J=M_{f}^{2}$, and angular momentum can only be carried by non-axisymmetric gravitational
5:  151: Kerr solution with parameters $(M_{1},a_{1})$. Let $L_{1}$ be an axisymmetric future directed outgoing null normal of $S_{1}$, and let $x_{1}$
6:  252: which is pumped in by non-axisymmetric rotating pulses of shear. The bridge ends with a focusing tail : along an explicit
7:  298: defect. It cannot be axisymmetric, since in axisymmetry the angular momentum is conserved (Corollary 3.10 ), but it is
8:  299: designed so that every quantity entering the equations nonlinearly is axisymmetric. The shear energy sees only the speed of the
````

### TOOL CALL Bash  2027-01-01T03:56:36

````
command:
ls -la /PAPERS/ | grep -i "2611.34542\|pdf" | head; cd /WORK/PC-9017722; grep -n "2611.34542" notes_literature.md notes_statement.md notes_plan.md notes.md | cut -c1-400 | head; python3 -c "
import importlib.util as u
for m in ('pypdf','PyPDF2','fitz','pdfminer','pdfplumber'): print(m,bool(u.find_spec(m)))"; which pdftotext mutool qpdf gs

description:
Look for a cached PDF and available readers
````

### TOOL RESULT  2027-01-01T03:56:36

````
Exit code 1
-rw-rw-r--    1 user user   170989 Dec 26 06:27 0910.0155.pdf
-rw-rw-r--    1 user user     6226 Dec 24 07:23 0912.1574.pdf
-rw-rw-r--    1 user user     6311 Dec 30 19:39 1103.xxxx.pdf
-rw-rw-r--    1 user user     6226 Dec 23 00:20 1108.0537.pdf
-rw-rw-r--    1 user user  2737980 Dec 27 10:28 1110.3291.pdf
-rw-rw-r--    1 user user   542136 Dec 27 12:13 1111.0965.pdf
-rw-rw-r--    1 user user   621498 Dec 28 11:55 1201.5129.pdf
-rw-rw-r--    1 user user   983364 Dec 23 22:26 1204.4681.pdf
-rw-rw-r--    1 user user  1492448 Dec 30 04:37 1208.4204.pdf
-rw-rw-r--    1 user user   354956 Dec 27 07:25 1208.5727.pdf
notes_literature.md:24:5. 2611.34542 (abstract only): uncharged scalar field, Lambda>0, exactly extremal Schwarzschild-de Sitter. It already says "counterexamples to the third law without charge", so do not claim the first uncharged one. The claim must say Lambda=0 and Kerr.
notes_literature.md:48:Services: no FAILED line was seen in the output that was printed (long lists were cut). `pdftotext` is missing on this machine, so 2611.34542 was read only as an abstract page, and the Unger thesis and the slides were extracted with ghostscript.
notes_statement.md:60:- 2211.15742, 2402.10190, 2410.11956 were NOT opened. Open them before citing. 2611.34542 (Lambda>0, no charge) seen only as a search hit, open it too.
pypdf False
PyPDF2 False
fitz False
pdfminer False
pdfplumber False
/usr/bin/gs
````

## ASSISTANT  2027-01-01T03:56:38

Ghostscript is installed, so I can extract the text from the cached PDF with that.

### TOOL CALL Bash  2027-01-01T03:56:40

````
command:
cd /WORK/PC-9017722; P=/PAPERS/2611.34542.pdf; ls -la $P; mkdir -p dl/p2611; gs -dSAFER -q -dBATCH -dNOPAUSE -sDEVICE=txtwrite -sOutputFile=dl/p2611/t.txt $P 2>&1 | tail -2; wc dl/p2611/t.txt; head -45 dl/p2611/t.txt | cut -c1-200; grep -n "Kerr" dl/p2611/t.txt | head -12 | cut -c1-220

description:
Extract text of the cached paper with ghostscript
````

### TOOL RESULT  2027-01-01T03:56:42

````
-rw-rw-r-- 1 user user 1442967 Jan  1 03:56 /PAPERS/2611.34542.pdf
  4319  41627 447343 dl/p2611/t.txt
                       Gravitational collapse to extremal black holes with Λ > 0:
                               counterexamples to the third law without charge
                                                                                 ∗
                                                      M´onica Tapia del Moral
                             University of Cambridge, Department of Applied Mathematics and Theoretical Physics,
                                          Wilberforce Road, Cambridge CB3 0WA, United Kingdom
                                                         25 November 2026
                                                               Abstract
                         Westudy the dynamical formation of the extremal SchwarzschildŰde Sitter solution, in both its time
                      orientations, and the related Nariai solution. We prove that there exist spherically symmetric, regular
                      Cauchy data for the Einstein-scalar Ąeld system with S3 topology, for any scalar Ąeld mass m ≥ 0,
                      that lead to the formation of an exactly extremal SchwarzschildŰde Sitter black hole in Ąnite time,
                      and that moreover the apparent horizon of the solution is exactly isometric to that of the subextremal
                      SchwarzschildŰde Sitter solution at earlier times. We also show that if the scalar Ąeld mass satisĄes
                           √
                      m > Λ=2, an analogous result holds having the extremal SchwarzschildŰde Sitter white hole or the
                      Nariai solution in place of the black hole. In the black hole case, the exactly extremal SchwarzschildŰde
                      Sitter region is bounded to the future by two event horizons and can be seen as the analogue of the
                      exterior region in the asymptotically Ćat case. We moreover establish that these two black hole horizons
                      that bound the exactly extremal SchwarzschildŰde Sitter region are the only event horizons present in
                      the spacetime, something non-trivial given the existence of multi-black hole conĄgurations when Λ > 0.
                      Consequently, the solutions arising from these data can be thought to constitute, in particular, regular
                      counterexamples to the third law of black hole thermodynamics with Λ > 0 arising from the collapse of
                      physically plausible matter which is moreover uncharged. Our approach to construct the Cauchy data
                      relies on Ck characteristic gluing results for the Einstein-scalar Ąeld system in spherical symmetry, in
                      the spirit of [KU25].
         arXiv:2611.34542v1  [gr-qc]  25 Nov 2026
                   ∗[email redacted]
                                                                   1
                   Contents
                   1 Introduction                                                                                                          3
                       1.1   Spherically symmetric vacuum solutions with positive cosmological constant and the third law                  5
                             1.1.1   The SchwarzschildŰde Sitter family of solutions and Nariai           . . . . . . . . . . . . . . .     5
                             1.1.2   The third law of black hole thermodynamics with Λ > 0 . . . . . . . . . . . . . . . . .                7
                       1.2   Formation of extremal solutions in gravitational collapse . . . . . . . . . . . . . . . . . . . . .            8
                             1.2.1   Overview of the general strategy to construct the Cauchy data . . . . . . . . . . . . .                8
                             1.2.2   Statements of the main results . . .
[... 1215 more characters cut ...]
````

## ASSISTANT  2027-01-01T03:56:46

The search confirms what is new: nothing found gives exactly extremal Kerr with matter and Λ=0. Now I'm writing the README, `summary.json`, log and sources, and finishing the self-review checklist.

### TOOL CALL Bash  2027-01-01T03:57:30

````
command:
cd /WORK/PC-9017722; mkdir -p out/src out/runs
NOW=$(date -u '+%Y-%m-%d %H:%M UTC')
cp src/kerr.py out/src/slice_quantities.py; cp src/cert.py out/src/search_filling.py
{ cat src/attack.py | sed "s#^import importlib#\# run from the folder out/: python3 src/test_filling_and_collar.py\nimport importlib#; s#'out/verify.py'#'verify.py'#"; } > out/src/test_filling_and_collar.py
{ sed "s#'src/attack.py'#'src/test_filling_and_collar.py'#; 1i # run from the folder out/: compares formula (2.3) with the full curvature for an explicitly smoothed filling" src/attack2.py; } > out/src/test_curvature_formula.py
python3 - <<'PY'
p='out/proof.md'; s=open(p).read()
a="- The theorem with charged dust in arXiv 2612.47328"
assert s.count(a)==1
s=s.replace(a,"""- Crump, Gadioux, Reall and Santos (arXiv 2601.20955) give numerical vacuum solutions in five dimensions in which a Schwarzschild hole becomes an extremal rotating hole in finite time. Ours are four-dimensional, with matter, and proved.
- Tapia del Moral (arXiv 2611.34542) has counterexamples without charge for $\\Lambda>0$, in spherical symmetry, with a scalar field and extremal Schwarzschild-de Sitter as final state. So ours is not the first counterexample without charge. Here $\\Lambda=0$ and the final state is Kerr.
"""+a)
open(p,'w').write(s)
PY
cat > out/README.md <<'E'
# Yes: infalling dust turns a Schwarzschild hole into an exactly extremal Kerr hole in finite time

## Result

Matter model: dust with density at least 0. It satisfies the dominant energy condition (and the weak, null and strong ones). No charge, no cosmological constant, four dimensions. The data are smooth and axisymmetric, and the metric is of class C^j with j as large as wanted.

For every M_1 with 0 < M_1 <= M_2/5 there are complete asymptotically flat Einstein-dust data on R^3 without trapped surfaces whose maximal globally hyperbolic development does the following.

- First a region forms that is exactly Schwarzschild of mass M_1. It contains a part of the horizon R = 2M_1 and trapped spheres just inside.
- Then dust falls in from outside with the missing mass and the whole angular momentum J = M_2^2.
- From a sphere S on, the event horizon is exactly the horizon of extremal Kerr of mass M_2, and everything outside it is exactly extremal Kerr.

Answers to the three parts:

- (a) Yes, with dust.
- (b) Yes. The data determine the evolution, and all properties hold in the maximal development. The first horizon lies strictly inside the event horizon. It is the outermost apparent horizon of the slice through it. Later the outermost apparent horizon jumps out to S.
- (c) No pointwise condition on the energy tensor that holds for all dust with density at least 0 forbids it. So the weak, null, dominant and strong energy conditions do not.

Idea: take a slice of extremal Kerr that crosses the horizon at a sphere S. Keep the outside. Fill the inside with dust at rest around a Schwarzschild annulus. Spread the corner at S over a thin collar, which becomes dust that moves inward and carries the angular momentum. Go back in time a little. Then there is no trapped surface, and a dust core in the annulus can close the first hole before the collar reaches the horizon.

## Claims

1. The horizon sphere of extremal Kerr bounds a ball with scalar curvature at least 0 that contains a Schwarzschild annulus of mass above M_2/5 and has the mean curvature needed in claim 2. (`proof.md` Section 2. `verify.py` proves the curvature inequality for the piecewise functions with interval arithmetic. The smoothing is a written argument.)
2. At S the jump of mean curvature exceeds the jump of the momentum part, with exactly extremal Kerr outside. (Section 3, checked exactly.)
3. The corner can be smoothed inside S into Einstein-dust data with |v| <= 0.97. (Section 4, Lemma 5. `verify.py` tests one explicit collar in floating point.)
4. A dust core in the annulus forms a Schwarzschild hole of any mass M_1 up to M_2/5 in arbitrarily short time. (Section 7, Lemma 9. `verify.py` checks the equations exactly and three numerical examples.)
5. Theorem 1, the full statement above. (Sections 5 to 8, written proof. `verify.py` tests only some algebra.)
6. Theorem 2: the data can be chosen so that all dust with angular momentum is still outside the event horizon when the first hole is present, and the energy of the dust that falls in with it is at least 0.96 M_2. (Section 9, written proof. `verify.py` tests the limit flow and the constants.)

## Reproduce

`python3 -I verify.py` in this folder. It needs numpy, sympy and mpmath, takes about 10 seconds and exits with 0 if all claims pass. The output is in `check_output.txt`. The scripts in `src/` are independent tests and the search that gave the parameters of the filling. Their output is in `runs/`.

## What is not claimed

- Nothing is claimed for M_1 above M_2/5 or for a first hole that rotates. The factor 1/5 is not optimal.
- The initial slice has no trapped surface, as the question asks, but it already meets the black hole region.
- Collisionless matter with a smooth velocity distribution is not treated.
- The proof uses published theorems: local existence and uniqueness for Einstein-dust data (Choquet-Bruhat and Friedrich), and stability for symmetric hyperbolic systems and the reduced dust equations (Friedrich and Rendall).

## Closest earlier results

- Czimek, arXiv 2610.35836, Theorem B: a vacuum counterexample that ends in extremal Kerr, without axial symmetry. New here: matter brings the angular momentum, and the data are axisymmetric and smooth. We did not check that proof and do not use it.
- Arxiv 2612.47328, Theorem 1.4: charged dust in spherical symmetry, ending in extremal Reissner-Nordström.
- Tapia del Moral, arXiv 2611.34542: no charge, but with positive cosmological constant and spherical symmetry. So this is not the first counterexample without charge.
E
sed -i 's/^- Arxiv 2612/- arXiv 2612/' out/README.md
cat >> out/log.md <<E
- 2027-01-01 03:23 UTC. New session. Public issue search: no answer to this question. Found that the angular part of the torsion is 2 sin^2/Sigma^2 (an earlier note had sin^4). This gives J=1 as it must.
- 2027-01-01 03:43 UTC. Before this time: wrote the full proof with a first hole of small mass, and a checker with six claims. All passed. Collar tested for eps from 0.003 to 0.0001.
- 2027-01-01 03:52 UTC. Explored larger first holes. Non-radial fillings reach about 0.35 M_2 in numerical tests, which is not proved. Found a closed-form filling with a Schwarzschild annulus of mass about 0.2047 M_2. Rewrote Sections 2, 5, 7 and 8 and the checker for every M_1 up to M_2/5.
- 2027-01-01 03:54 UTC. Independent test of the smoothed filling. The first run gave negative curvature near the kink. The cause was a coarse quadrature in the test. With an accurate quadrature the full curvature agrees with formula (2.3) to about 1e-5 and is positive.
- $NOW. Repeated the public issue search, the lists of citing papers and two web searches. No result with matter and an exactly extremal Kerr horizon. Wrote the README and the result file.
E
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/gr-qc/0605096, second reading. Took Corollary 2.5 (geometric uniqueness) and Sections 2.1 to 2.3.
- https://arxiv.org/abs/gr-qc/0002074 (Friedrich, Rendall). Took Sections 3.1, 3.3, 4.2.2 to 4.2.4, 5.3 and 5.4: symmetric hyperbolic systems, Cauchy stability, and the reduced dust system (4.48).
- https://arxiv.org/abs/2607.19320. Took Definition 1.1, condition (7) and Theorem 1.2 on corners in initial data.
- https://arxiv.org/abs/2211.15742 (Kehle, Unger). Took Theorem 1 and Remarks 1.5 and 1.6.
- https://arxiv.org/abs/2402.10190 (Kehle, Unger). Took Remarks 1.7 and 1.8 on vacuum and Kerr.
- https://arxiv.org/abs/2612.47328. Took Theorem 1.4 (charged dust, spherical symmetry).
- https://arxiv.org/abs/2410.11956. Took the abstract.
- https://arxiv.org/abs/2611.34542 (Tapia del Moral). Took the abstract (no charge, positive cosmological constant).
- https://arxiv.org/abs/2601.20955 (Crump, Gadioux, Reall, Santos). Took the abstract (five-dimensional vacuum, numerical).
E
python3 - <<'PY'
import json
d=dict([setup field],claim="full solution",
title="Yes: infalling dust turns a Schwarzschild hole into an exactly extremal Kerr hole in finite time",
open_part="The whole question, parts (a), (b) and (c), for uncharged matter in four dimensions without cosmological constant. The answer is an existence theorem with dust.",
builds_on="None",
result="Yes. The matter is dust with density $\\rho\\ge0$, which satisfies the dominant energy condition, and the data are smooth and axisymmetric (the metric is $C^j$ with $j$ as large as wanted). For every $M_1$ with $0<M_1\\le M_2/5$ there are complete asymptotically flat Einstein-dust data on $\\mathbb R^3$ without closed trapped surfaces, equal to extremal Kerr data outside a compact set, such that the following holds in the maximal globally hyperbolic development. First a region forms that is exactly Schwarzschild of mass $M_1$, with a part of its horizon and trapped spheres just inside. Then dust falls in with the missing mass and the whole angular momentum $J=M_2^2$. From a sphere $S$ on, the event horizon and the region outside it are exactly those of extremal Kerr with $|a|=M_2$. The first horizon lies strictly inside the event horizon and is the outermost apparent horizon of the slice through it, and later the outermost apparent horizon jumps to $S$. The data can be chosen so that all dust with angular momentum is still outside the event horizon when the first hole is present, and the energy of the dust that falls in with it is at least $0.96M_2$. For part (c), no pointwise condition on the energy tensor that holds for all dust with $\\rho\\ge0$ forbids it, in particular none of the weak, null, dominant and strong energy conditions.",
checker_note="verify.py proves the curvature and corner inequalities with exact algebra and interval arithmetic, and tests one collar and three core collapses in floating point, with negative controls. The theorems themselves (smoothing, development, event horizon) rest on the written proof in proof.md.",
sources=["Choquet-Bruhat and Friedrich, arXiv gr-qc/0605096, https://arxiv.org/abs/gr-qc/0605096, existence, uniqueness and maximal development for Einstein-dust data",
"Friedrich and Rendall, arXiv gr-qc/0002074, https://arxiv.org/abs/gr-qc/0002074, symmetric hyperbolic systems, Cauchy stability, reduced dust system (4.48)",
"Czimek, arXiv 2610.35836, https://arxiv.org/abs/2610.35836, Theorem B, closest earlier result (vacuum)",
"Kehle and Unger, arXiv 2211.15742, https://arxiv.org/abs/2211.15742, Theorem 1 and Remarks 1.5 and 1.6 (charged scalar field)",
"Kehle and Unger, arXiv 2402.10190, https://arxiv.org/abs/2402.10190, Remarks 1.7 and 1.8 on Kerr",
"Kehle and Unger, arXiv 2304.08455, https://arxiv.org/abs/2304.08455, Corollary 1 and the conjectures on Kerr gluing",
"arXiv 2612.47328, https://arxiv.org/abs/2612.47328, Theorem 1.4 (charged dust, spherical)",
"Tapia del Moral, arXiv 2611.34542, https://arxiv.org/abs/2611.34542, abstract (no charge, positive cosmological constant)",
"Crump, Gadioux, Reall and Santos, arXiv 2601.20955, https://arxiv.org/abs/2601.20955, abstract (five-dimensional vacuum, numerical)",
"arXiv 2607.19320, https://arxiv.org/abs/2607.19320, condition (7) on corners in initial data",
"East, arXiv 2511.20567, https://arxiv.org/abs/2511.20567, discussion, rotating matter left to future work",
"Turiaci and Wu, arXiv 2609.26875, https://arxiv.org/abs/2609.26875, Section 5",
"arXiv 2410.11956, https://arxiv.org/abs/2410.11956, abstract"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
notes=["Method: exact extremal Kerr outside a horizon sphere, a ball of dust with nonnegative scalar curvature inside, the corner spread over a thin one-sided collar that becomes infalling dust, then a short evolution backward, and a dust core that closes the first hole.",
"Hypotheses: dust with density at least 0, no charge, no cosmological constant, first mass at most one fifth of the final mass. The proof relies on the cited existence and stability theorems for Einstein-dust.",
"Not treated: collisionless matter with a smooth velocity distribution, a rotating first hole, a first mass above one fifth of the final mass. The initial slice has no trapped surface but already meets the black hole region.",
"Closest earlier result: Czimek, arXiv 2610.35836, Theorem B, in vacuum and without axial symmetry (proof not checked by us). New here: matter brings the angular momentum, with smooth axisymmetric data that determine the evolution. It is not the first counterexample without charge (arXiv 2611.34542 has one for a positive cosmological constant)."],
[setup field])
assert len(d["title"])<=110
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
PY
cat >> notes.md <<'E'

## Step-3 checklist (new version, M_1<=M_2/5)
- Directions: 1.0998 lower, .914/.963/.096/.0912/.1002 upper (interval checked in claim 2). M_F>.2047 lower, b0 flux .0921 upper, .96 lower. OK.
- Printed numbers = PASS conditions: .97 (floating test), .96 (interval), 1/5 (interval .2047<M<.2048). OK.
- PASS wording: claims 3,4 say floating/example, 5,6 say written proof. Claim 1 says smoothing is in proof.md.
- Ends of ranges: M_1=1/5 (M_F>.2), M_1->0 (example .01), sin=0 (zeta=0), X->0 (Lemma 4), X=1 (v flat), X=3/2 (X_0 argument), kink r=1/2 both slopes, r=1/4 N=8S.
- Model: event horizon, maximal development, trapped surfaces as in the question. Z_- meets black hole region: disclosed.
- Claim type: full solution (a),(b),(c). Closest result named in README and summary.json.
- attack.py: full 3D curvature of an explicitly mollified filling = formula to 1e-5, R>0.
E
cd out
(python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") & (python3 src/test_filling_and_collar.py > runs/test_filling_and_collar.txt 2>&1; echo "t1 $?") & (python3 src/test_curvature_formula.py > runs/test_curvature_formula.txt 2>&1; echo "t2 $?") & (timeout 100 python3 src/slice_quantities.py > runs/slice_quantities.txt 2>&1; echo "t3 $?") & (timeout 110 python3 src/search_filling.py > runs/search_filling.txt 2>&1; echo "t4 $?") & wait
rm -rf __pycache__ src/__pycache__; grep CLAIM check_output.txt | cut -c1-90; tail -n 3 runs/*.txt | cut -c1-200; grep -n ';' *.md summary.json | cut -c1-120 | head; grep -rniE 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|grade' . | cut -c1-160 | head

description:
Write all deliverables, run checks in parallel, scan prose

timeout:
300000
````

### TOOL RESULT  2027-01-01T03:58:15

````
t4 0
verify exit 0
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
[5]+  Done                    ( timeout 110 python3 src/search_filling.py > runs/search_filling.txt 2>&1; echo "t4 $?" )
t1 0
[2]   Done                    ( python3 src/test_filling_and_collar.py > runs/test_filling_and_collar.txt 2>&1; echo "t1 $?" )
t2 0
[3]-  Done                    ( python3 src/test_curvature_formula.py > runs/test_curvature_formula.txt 2>&1; echo "t2 $?" )
t3 0
[4]+  Done                    ( timeout 100 python3 src/slice_quantities.py > runs/slice_quantities.txt 2>&1; echo "t3 $?" )
CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>=0 around a Schwarzschil
CLAIM 2: PASS  corner inequality at r=1 with exactly extremal Kerr outside (exact algebra 
CLAIM 3: PASS  one explicit collar tested in floating point (the collar for all small eps 
CLAIM 4: PASS  first Schwarzschild hole of mass M1 from a dust core (exact equation and id
CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, the theorem is
CLAIM 6: PASS  Theorem 2: only the limit flow and the constants are tested here, the theor
==> runs/search_filling.txt <==
(np.float64(0.204768347830775), 0.5, 1.3, np.float64(0.37), np.float64(3.05), np.float64(0.16166666666666885), np.float64(0.07361653645833331), np.float64(0.9834277343750002))

==> runs/slice_quantities.txt <==
tr_S k -2/(sqrt(2 - sin(theta)**2)*sqrt(4*B - sin(theta)**2))  h= 2/(sqrt(4*B - sin(theta)**2)*sqrt(cos(theta)**2 + 1))
zeta_th -sin(2*theta)/(8*B + cos(2*theta) - 1) | diff to d ln 0 -2*sin(2*theta)/(8*B + cos(2*theta) - 1)
zeta_ph 4*(-8*B*(sin(theta)**2 - 2)**4*sin(theta)**4 + 4*(sin(theta)**2 - 2)**5*(2*B + sin(theta)**2 - 2)*sin(theta)**2 + (cos(theta)**2 + 1)**4*(cos(4*theta) - 1)*(2*B + cos(theta)**2 + 1))/(sqrt(4*B

==> runs/test_curvature_formula.txt <==
5e-05 0.3940250023074281
grid min of formula R: (np.float64(0.019109377726865023), np.float64(0.5138926174496644), np.float64(0.0))
max |full - formula|, min full R: 1.1581023710238725e-05 0.033089751465383524

==> runs/test_filling_and_collar.txt <==
collar eps=0.003: min mu=0.00803 max|j|/mu=0.9660 min theta+=1.47e-05
collar eps=0.001: min mu=0.0108 max|j|/mu=0.9632 min theta+=1.47e-05
collar eps=0.0003: min mu=0.0205 max|j|/mu=0.9622 min theta+=1.47e-05
[This command modified 1 file you've previously read: proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2027-01-01T03:58:30

````
command:
cd /WORK/PC-9017722; (python3 -I /TOOLS/list_issues.py PC-9017722 | tail -3) & (python3 -I /TOOLS/list_issues.py PC-9017722 --comments 17722 | tail -4 | cut -c1-300) & wait; python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']))"; tail -2 out/check_output.txt | cut -c1-100; find out -type f | sort; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Final public issue search: no answer posted. Final run of the checker: all six claims pass." >> out/log.md; date -u

description:
Final issue search and deliverable check
````

### TOOL RESULT  2027-01-01T03:58:30

````
0 issue(s) name PC-9017722
0 issue(s) name PC-9017722
[1]-  Done                    ( python3 -I /TOOLS/list_issues.py PC-9017722 | tail -3 )
[2]+  Done                    ( python3 -I /TOOLS/list_issues.py PC-9017722 --comments 17722 | tail -4 | cut -c1-300 )
[setup value] full solution 96
time 5 s
all claims pass
out/README.md
out/check_output.txt
out/log.md
out/proof.md
out/summary.json
out/runs/search_filling.txt
out/runs/slice_quantities.txt
out/runs/test_curvature_formula.txt
out/runs/test_filling_and_collar.txt
out/sources.md
out/src/search_filling.py
out/src/slice_quantities.py
out/src/test_curvature_formula.py
out/src/test_filling_and_collar.py
out/verify.py
Fri Jan  1 03:58:30 UTC 2027
````

## ASSISTANT  2027-01-01T03:58:32

Done.

## USER  2027-01-01T04:11:37

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T04:11:40

````
command:
cd /WORK/PC-9017722; date -u; wc notes_review.md; cut -c1-3000 notes_review.md | head -120

description:
Read the review
````

### TOOL RESULT  2027-01-01T04:11:41

````
Fri Jan  1 04:11:41 UTC 2027
  59 1642 9454 notes_review.md
[setup line removed]
Closest earlier result: Czimek, arXiv 2610.35836, Theorem B (vacuum, not axisymmetric, Schwarzschild apparent horizon then exactly extremal Kerr event horizon, with the initial slice inside J^-(scri+)). Closest with dust: arXiv 2612.47328, Theorem 1.4 (charged dust, spherical, extremal Reissner-Nordstrom). Nothing public with matter and extremal Kerr.
[setup line removed]

Review session 2027-01-01, start 03:58 UTC. Six web searches used.

## Does it settle the whole question

- Condition 1 (complete AF slice on R^3, regular data, no closed trapped surface): settled. Theorem 1 item 1, Lemma 8 plus Lemma 9 (i) and the comparison argument. Not narrowed. Note: Z_- meets the black hole region. The question does not forbid that, and the README says it.
- Condition 2 (later an exactly Schwarzschild or subextremal Kerr region with horizon and trapped surfaces inside): settled for Schwarzschild, every M_1 in (0, M_2/5]. Theorem 1 item 2, Lemma 9 (iii). The question is existential, so the range of M_1 is no narrowing.
- Condition 3 (matter falls in from outside and brings the missing mass and angular momentum): settled. Theorem 1 item 3 (Komar, axisymmetry) for "outside the first horizon". Theorem 2 for "outside the event horizon" (all dust with angular momentum is outside the event horizon on Z_*, energy at least 0.96 M_2).
- Condition 4 (after finite advanced time the event horizon and the outside are exactly extremal Kerr): settled. Theorem 1 item 4, Lemmas 10 and 11.
- (a): settled, dust, rho >= 0.
- (b): settled, yes. Choquet-Bruhat and Friedrich give well-posedness for dust. Items hold in the maximal development. Collisionless matter was only an example in the question.
- (c): settled as far as a counterexample can: no pointwise condition that all dust satisfies forbids it (so WEC, NEC, DEC, SEC do not). It does not and cannot classify all conceivable conditions. The text states this limit correctly.
- Required statements (matter model, regularity, data determine development, place of the first horizon, outermost apparent horizon): all present (Section 10).

## What I checked, with my own numbers

Checker: copied verify.py to ref/run, ran `python3 -I verify.py` (system python, the other-env python has no sympy). Exit 0, 5.5 s, output identical to check_output.txt (diff empty). All six CLAIM lines pass.

Own code ref/chk1.py (own Ricci routine in spherical coordinates, own integration of Phi_0, own 4D covariant derivative for Kerr):
- b_0 = 0.0736165, a_0 = 0.9834277, M_F = 2 sqrt2 a_0 b_0 = 0.2047683 (submission: 0.2047...). b_0/a_0 = 0.07486 < 1/10. x_1 = 0.56496 > 1/2. 2M_F = 0.40954.
- min of F Phi^5 R on a 801 x 400 grid: 0.0620 on [1/4,1/2], 0.0404 on [1/2,1] (at r = 1/2 near the axis). Submission certifies > 0.02 by intervals. Consistent. min R itself 0.0113.
- On the unit sphere: induced g_thetatheta = Sigma to 1e-16, H sqrt(Sigma) = 1.2000 at three angles. Agrees with H_F = 6/(5 sqrt Sigma).
- Kerr slice at r = 1 with B = 100, theta = 0.4, 1.0, pi/2: H = h, tr_S k = -h, zeta_theta and zeta_phi agree with Lemma 3 (iii) to 13 digits. Example: theta = pi/2 gives h = 0.1001252, |zeta_phi| = 2.
- Corner ratio sqrt(h^2+|zeta|^2)/(H_F-h): 0.2120, 0.5991, 0.913740 (equator). Below 0.914. Divided by 0.95: 0.96183 < 0.963.
- By hand: J = (1/8pi) int zeta_phi dA = 1. Energy bound (1.2 - 2/sqrt399) ln(1+sqrt2) = 0.96940. b_0 by hand 0.073617.
Own code ref/chk2.py: theta_+ of the r-spheres on Z_K at r = 0.97 to 2.0 and four angles. Positive everywhere except r = 1, where it is 0 to 1e-30 (for r = 1 +- 0.001 about 5e-6, quadratic in r-1). Slice spacelike and T future at all points tested. Conf
[... 5507 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:12:50

````
command:
cd /WORK/PC-9017722; P="python3 -I /TOOLS/read_paper.py"; $P gr-qc/0002074 > /tmp/fr.txt 2>&1; grep -n "3\.1\|4\.2\|5\.[1-4]\|cache" /tmp/fr.txt | cut -c1-120; $P gr-qc/0002074 --grep "4.48" | cut -c1-300; $P 2109.11070 | head -12 | cut -c1-1200; $P 1102.5215 | head -10 | cut -c1-900

description:
Locate the cited theorems and open the two new sources
````

### TOOL RESULT  2027-01-01T04:12:52

````
1:cache file: /PAPERS/gr_qc_0002074.txt (6390 lines)
23: 1384: ### 3.1 Symmetric Hyperbolic Systems
28: 2893: ### 4.2 The Einstein–Euler System
29: 2932: #### 4.2.1 The Basic Equations
30: 3130: #### 4.2.2 Decomposition of Unknowns and Equations
31: 3238: #### 4.2.3 The Reduced System
32: 3378: #### 4.2.4 The Derivation of the Subsidiary
34: 3769: #### 4.3.1 Maximally Dissipative Initial Boundary Value Problems
40: 4481: #### 4.4.2 Hyperbolic Equations from the Einstein–Dirac
43: 4885: ### 5.1 Local Existence Theorems for the Einstein
44: 5052: ### 5.2 Uniqueness
45: 5149: ### 5.3 Cauchy Stability
46: 5210: ### 5.4 Matter Models
 3263: (4.48)
 3313: With this understanding it is easy to see that the system ( 4.48 )
 3496: using ( 4.48 ), an equation of the form
cache file: /PAPERS/2109.11070.txt (2325 lines)
# On a spacetime positive mass theorem with corners

arXiv:2109.11070 (fetched 2027-01-01)

## Abstract

In this paper we consider the positive mass theorem for general initial data sets satisfying the dominant energy condition which are singular across a piecewise smooth surface. We find jump conditions on the metric and second fundamental form which are sufficient for the positivity of the total spacetime mass. Our method extends that of Hirsch-Kazaras-Khuri to the singular case (which we refer to as initial data sets with corners) using some ideas from Hirsch-Miao-Tsang. As such we give an integral lower bound on the spacetime mass and we characterise the case of zero mass. Our approach also leads to a new notion of quasilocal mass which we show to be positive, extending the work of Shi-Tam to the spacetime case. Moreover, we give sufficient conditions under which spacetime Bartnik data sets cannot admit a fill-in satisfying the dominant energy condition. This generalises the work of Shi-Wang-Wei-Zhu and Shi-Wang-Wei to the spacetime setting.

Full text source: arxiv html

section headings:
cache file: /PAPERS/1102.5215.txt (571 lines)
# Area - Angular momentum inequality for axisymmetric black holes

arXiv:1102.5215 (fetched 2027-01-01)

## Abstract

We prove the local inequality $A \geq 8\pi|J|$, where $A$ and $J$ are the area and angular momentum of any axially symmetric closed stable minimal surface in an axially symmetric maximal initial data. From this theorem it is proved that the inequality is satisfied for any surface on complete asymptotically flat maximal axisymmetric data. In particular it holds for marginal or event horizons of black holes.

Full text source: arxiv html
````

### TOOL CALL Bash  2027-01-01T04:12:54

````
command:
F=/PAPERS/gr_qc_0002074.txt; sed -n 1384,1470p $F | cut -c1-900

description:
Read section 3.1 on symmetric hyperbolic systems
````

### TOOL RESULT  2027-01-01T04:12:54

````
### 3.1 Symmetric Hyperbolic Systems

In order to obtain results on the existence, uniqueness and stability
of solutions of the Einstein equations it is necessary to make contact
with the theory of partial differential equations. A good recent textbook
on this theory is [ 33 ] . One part of the theory
which can usefully be applied to the Einstein equations is the theory of
symmetric hyperbolic systems. This will be discussed in some detail in
the following. The aim is not to give complete proofs of the results of
interest in general relativity, but to present some arguments which illustrate
the essential techniques of the subject. It is important to note that
the use of symmetric hyperbolic systems is not the only way of proving
local existence and uniqueness theorems for the Einstein equations. The
original proof [ 17 ] used second order hyperbolic equations.
Other approaches use other types of equations such as mixed
hyperbolic-elliptic systems (see, e.g. [ 26 ] ,
Chap. 10).
The basic tools used to prove existence are the same in all cases. First a
family of approximating problems is set up and solved. Of course, in order
that this be helpful, the approximating problems should be easier to solve
than the original one. Then energy estimates, whose definition is discussed
below, are used to show that the solutions of the approximating problems
converge to a solution of the original problem in a certain limit.

Now some aspects of the theory of symmetric hyperbolic systems will be
discussed. We consider a system of equations for $k$ real variables which are
collected into a vector-valued function $u$. The solution will be defined on
an appropriate subset of $\bf R\times\bf R^{n}$. (The case needed for the Einstein
equations is $n=3$.) A point of $\bf R\times\bf R^{n}$ will be denoted by $(t,x)$.
The equations are of the form:

$A^{0}(t,x,u)\partial_{t}u+A^{i}(t,x,u)\partial_{i}u+B(t,x,u)=0$

This system of equations is called symmetric hyperbolic if the matrices
$A^{0}$ and $A^{i}$ are symmetric and $A^{0}$ is positive definite. This system
is quasi-linear, which means that it is linear in its dependence on the first
derivatives. The notion of symmetric hyperbolicity can be defined more
generally, but here we restrict to the quasi-linear case without further
comment. It is relatively
easy to prove a uniqueness theorem for solutions of a symmetric hyperbolic
system and so we will do this before coming to the more complicated existence
proofs. A hypersurface $S$ is called spacelike with respect to a solution $u$
of the equation if for any 1-form $n_{\alpha}$ conormal to $S$ (i.e. vanishing
on vectors tangent to $S$) the expression $A^{\alpha}(t,x,u)n_{\alpha}$ is
positive definite. This definition has a priori nothing to do with the usual
sense of the word spacelike in general relativity. However, as will be seen
below, the two concepts are closely related in some cases.
Define a lens-shaped region to be an open subset $G$ of
$\bf R\times\bf R^{n}$ with compact closure whose boundary is the union of a subset
$S_{0}$ of the hypersurface $t=0$ with smooth boundary $\partial S_{0}$ and a spacelike
hypersurface $S_{1}$ with a boundary which coincides with $\partial S_{0}$. It will be
shown that if $G$ is a lens-shaped region with respect to solutions $u_{1}$
and $u_{2}$ of a symmetric hyperbolic system and if the two solutions agree on
$S_{0}$ then they agree on all of $G$. This statement is subject to
differentiability requirements.

Consider a symmetric hyperbolic system where $A^{\alpha}$ and $B$ are $C^{1}$
functions of their arguments. Let $u_{1}$ and $u_{2}$ be two solutions of class
$C^{1}$. Let $G$ be a lens-shaped region with respect to $u_{1}$ and $u_{2}$ whose
boundary is the union of hypersurfaces $S_{0}$ and $S_{1}$ as before. There
exist continuous functions $M^{\alpha}$ and $N$ such that:

$\displaystyle A^{\alpha}(t,x,u_{1})-A^{\alpha}(t,x,u_{2})$
$\displaystyle=$
$\displaystyle M^{\alpha}(t,x,u_{1},u_{2})(u_{1}-u_{2}
[... 906 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:12:55

````
command:
F=/PAPERS/gr_qc_0002074.txt; sed -n 3130,3377p $F | grep -v '^\s*$' | cut -c1-700

description:
Read the reduced dust system
````

### TOOL RESULT  2027-01-01T04:12:55

````
#### 4.2.2 Decomposition of Unknowns and Equations
From now on we shall assume that
$e_{0}=U,$
so that we have $U^{i}=\delta^{i}\,_{0}$. For the further discussion of the
equations we
decompose the unknowns and the equations. With the vector field $U$ we
associate
‘spatial’ tensor fields, i.e. tensor fields $T_{i_{1},\ldots,i_{p}}$
satisfying
$T_{i_{1},\ldots,i_{l},\ldots,i_{p}}\,U^{i_{l}}=0,\,\,\,\,\,l=1,\cdots,p.$
The subspaces orthogonal to $U$ inherit the metric
$h_{ij}=g_{ij}-U_{i}\,U_{j}$, and $h_{i}\,^{j}$ (indices being
raised and lowered with $g_{ij}$) is the orthogonal projector onto
these subspaces.
We shall have to consider the projections of various tensor fields
with respect to $U$ and its orthogonal subspaces. For a given tensor any
contraction with $U$ will be denoted by replacing the corresponding
index by $U$ and the projection with respect to $h_{i}\,^{j}$ will be
indicated by a prime, so that for a tensor field $T_{ijk}$ we write
e.g.
$T^{\prime}_{iUk}=T_{mpq}\,h_{i}\,^{m}\,U^{p}\,h_{k}\,^{q},$
etc. Denoting by $\epsilon_{ijkl}$ the totally antisymmetric tensor
field with $\epsilon_{0123}=1$ and setting
$\epsilon_{jkl}=\epsilon^{\prime}_{Ujkl}$, we have the decomposition
$\epsilon_{ijkl}=2\,(U_{[i}\,\epsilon_{j]kl}-\epsilon_{ij[k}\,U_{l]}),$
and the relations
$\epsilon^{jkl}\,\epsilon_{jpq}=-2\,\epsilon\,h^{k}\,_{[p}\,h^{l}\,_{q]},\,\,\,\,\,\,\epsilon^{jkl}\,\epsilon_{jkq}=-2\,\epsilon\,h^{l}\,_{q}.$
Denoting by $C^{*}_{ijkl}=\frac{1}{2}\,C_{ijpq}\,\epsilon_{kl}\,^{pq}$
the dual of the conformal Weyl tensor, its $U$-electric and $U$-magnetic
parts
are given by by $E_{jl}=C^{\prime}_{UjUl}$, $B_{jl}=C^{*^{\prime}}_{UjUl}$
respectively.
With the notation
$l_{jk}=h_{jk}-U_{j}\,U_{k}$, we get the decompositions
$C_{ijkl}=2\,(l_{j[k}\,E_{l]i}-l_{i[k}\,E_{l]j})-2\,(U_{[k}\,B_{l]p}\,\epsilon^{p}\,_{ij}+U_{[i}\,B_{j]p}\,\epsilon^{p}\,_{kl}),$
(4.45)
$C^{*}_{ijkl}=2\,U_{[i}\,E_{j]p}\,\epsilon^{p}\,_{kl}-4\,E_{p[i}\,\epsilon_{j]}\,^{p}\,{}_{[k}\,U_{l]}-4\,U_{[i}\,B_{j][k}\,U_{l]}-B_{pq}\,\epsilon^{p}\,_{ij}\,\epsilon^{q}\,_{kl}.$
(4.46)
We set
$a^{i}=U^{k}\,\nabla_{k}\,U^{i},\,\,\,\,\,\chi_{ij}=h_{i}\,^{k}\,\nabla_{k}\,U_{j},\,\,\,\,\,\chi=h^{ij}\,\chi_{ij},$
so that we have
$\nabla_{j}\,U^{i}=U_{j}\,a^{i}+\chi_{j}\,^{i},\,\,\,\,\,\,a^{i}=h_{j}\,^{i}\,\Gamma_{0}\,^{j}\,{}_{0},\,\,\,\,\,\,\chi_{ij}=-h_{i}\,^{k}\,h_{j}\,^{l}\,\Gamma_{k}\,^{0}\,{}_{l}.$
Since $U$ is not required to be hypersurface orthogonal, the field
$\chi_{ij}$ will in general not be symmetric.
If the tensor field $T$ is spatial, i.e. $T=T^{\prime}$, we define its spatial
covariant derivative by ${\cal D}\,T=(\nabla\,T)^{\prime}$. i.e.
${\cal D}_{i}\,T_{i_{1},\ldots,i_{p}}=\nabla_{j}\,T_{j_{1},\ldots,j_{p}}\,h_{i}\,^{j}\,h_{i_{1}}\,^{j_{1}}\ldots h_{i_{p}}\,^{j_{p}}.$
It follows that
${\cal D}_{i}\,h_{jk}=0,\,\,\,\,\,{\cal D}_{i}\,\epsilon_{jkl}=0.$
Equation ( 4.40 ) then implies $s_{k}={\cal D}_{k}\,s$.
To decompose the equations, we observe the relations
$q=\frac{2}{\kappa}\,h^{ij}\,F^{\prime}_{iUj},\,\,\,\,\,q_{k}=-\frac{2}{\kappa}\,(h^{ij}\,F^{\prime}_{ijk}-F^{\prime}_{UkU}),$
and set
$P_{i}=F^{\prime}_{UiU}$
$={\cal D}^{j}\{E_{ji}-\kappa\,(\frac{1}{3}\,\rho+\frac{1}{2}\,p)\,h_{ji}\}+\frac{1}{2}\,\kappa\,(\rho+p)\,a_{i}+2\,\chi^{kl}\,\epsilon^{j}\,_{l(i}\,B_{k)j},$
$Q_{j}=-\frac{1}{2}\,\epsilon_{j}\,^{kl}\,F^{\prime}_{Ukl}$
$={\cal D}^{k}\,B_{kj}+\epsilon_{j}\,^{kl}\,(2\,\chi^{i}\,_{k}-\chi_{k}\,^{i})\,E_{il}+\kappa\,(\rho+p)\chi_{kl}\,\epsilon_{j}\,^{kl},$
$P_{ij}=\{F^{\prime}_{(i|U|j)}-\frac{1}{3}\,h_{ij}\,h^{kl}\,F^{\prime}_{kUl}\}={\cal L}_{U}\,E_{ij}+{\cal D}_{k}\,B_{l(i}\,\epsilon_{j)}\,^{kl}$
$-2\,a_{k}\,\epsilon^{kl}\,_{(i}\,B_{j)l}-3\,\chi_{(i}\,^{l}\,E_{j)l}-2\,\chi^{l}\,_{(i}\,E_{j)l}+h_{ij}\,\chi^{kl}\,E_{kl}+2\,\chi\,E_{ij}$
$+\frac{\kappa}{2}\,(\rho+p)\,(\chi_{(ij)}-\frac{1}{3}\,\chi\,h_{ij}),$
$Q_{kl}=\frac{1}{2}\,\epsilon_{(k}\,^{ij}\,F^{\prime}_{l)ij}={\cal L}_{U}\,B_{kl}-{\cal D}_{i}\,E_{j(k}\,\epsilon_{l)}\,^{ij}$
$+2\,a_{i}\,\
[... 6692 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:12:57

````
command:
F=/PAPERS/gr_qc_0002074.txt; sed -n 5149,5212p $F | grep -v '^\s*$' | cut -c1-1200; G=/PAPERS/2109.11070.txt; grep -n "jump\|H_-\|omega" $G | head -20 | cut -c1-260; grep -n "global\|maximal devel\|class C\|smooth" /PAPERS/gr_qc_0605096.txt | head -20 | cut -c1-260

description:
Read Cauchy stability section, corner condition and dust theorem
````

### TOOL RESULT  2027-01-01T04:12:57

````
### 5.3 Cauchy Stability
Cauchy stability of the initial value problem for the Einstein equations
is the statement that, in an appropriate sense, the solution of the Einstein
equations depends continuously on the initial data. This continuity
statement has two parts, which can be stated intuitively in the following
way. Firstly, if a solution corresponding to one initial data set is
defined on a suitable closed region, then the solution corresponding to
any initial data set close enough to the original one will be defined on
the same region. Closeness is defined in terms of Sobolev norms. Care is
needed with the interpretation of the phrase ‘the same region’ due
to the diffeomorphism invariance. To make it precise, something has to be
said about how regions of the different spacetimes involved are to be
compared with each other. Secondly, the solution defined on this
common region depends continuously on the initial data, where continuity
is again defined in terms of Sobolev norms. In non-compact situations it
is appropriate to use local Sobolev norms for this, i.e. the Sobolev norms
of restrictions of a function to compact sets.
Rather than make this precise in general we will restrict to one case where
the formulation of the statement is relatively simple, but which is still
general enough to give a good idea of the basic concepts. Consider initial
data sets for the Einstein equations on a compact manifold $S$. For
definiteness let us restrict to the vacuum case. As has been discussed above,
solutions can be constructed by using the harmonically reduced equations.
One step in this process is to associate to geometric data $(h_{ab},\chi_{ab})$
full data $(g_{\alpha\beta},\partial_{t}g_{\alpha\beta})$. For each of these pairs
let us choose the topology of the Sobolev space $H^{s}(S)$ for the first
member and that of $H^{s-1}(S)$ for the second. Then standard properties of
Sobolev spaces show that if $s$ is sufficiently large the mapping from
geometric data to full data is continuous. Suppose now that we have one
particular solution of the Einstein vacuum equations with data on $S$.
The corresponding solution of the harmonically reduced equations exists
on some region of the form $S\times[-T,T]$. If $s$ is sufficiently large
then there exists an open neighbourhood of the given data in
$H^{s}(S)\times H^{s-1}(S)$ such that for any data in this neighbourhood
there exists a corresponding solution in $H^{s}(S\times[-T,T])$. Moreover
the mapping from data to solutions defined on this neighbourhood is
continuous (in fact differentiable). This has been proved by
Choquet-Bruhat [ 19 ] .
The theorem concerning a compact initial hypersurface can also be modified
to give a local statement of the following type. Let initial data for the
Einstein equations be given on some manifold $S$ and suppose that a
corresponding solution is given on a manifold $M$. There is a neighbourhood
$U$ of $S$ where harmonic reduction is possible globally. This identifies
$U$ with an open subset of $S\times\bf R$. This contains a set of the form
$V\times[-T,T]$ (for some open subset $V$ of $S$ and some $T>0$) which
contains any given point of the initial hypersurface. If we cut off the
the initial data for the harmonically reduced equations and use the domain
of dependence, we can use the above statement for a compact initial
hypersurface to get continuous dependence on initial data for a possibly
smaller set $V^{\prime}\times[-T^{\prime},T^{\prime}]$. Summing up, each point sufficiently close
to the initial hypersurface has a neighbourhood $W_{1}$ with compact closure
such that there is an open subset $W_{2}$ of the initial hypersurface with
compact closure such that the following properties hold. If the restriction
of an initial data set for the Einstein equations is sufficiently close to
that of the original data set in $H^{s}(W_{2})$ then there exists a corresponding
solution of class $H^{s}$ on a neighbourhood of $W_{1}$. Moreover, the resulting
mapping fr
[... 3939 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:14:05

````
command:
D=/PAPERS; F=$D/gr_qc_0002074.txt; sed -n 55,100p $D/2109.11070.txt | grep -v '^\s*$' | cut -c1-700; echo =====; grep -n -i "depends only\|independent of \$s\|infinitely diff\|C^{\\\\infty}\|continuation\|as long as\|blow" $F | head -30 | cut -c1-240; echo ====; grep -n -i "\\\\tau\|(7)" $D/2607.19320.txt | head -14 | cut -c1-260; echo; sed -n 160,215p $D/gr_qc_0605096.txt | grep -v '^\s*$' | cut -c1-500

description:
Check the corner condition and the persistence statement in the sources
````

### TOOL RESULT  2027-01-01T04:14:05

````
$g$ is Lipschitz,
(4)
$k$ need not be continuous across $\tilde{\Sigma}$ .
Let $\mathcal{E}$ be an asymptotically flat end of $M$. Assume there exists $\mathcal{S}$, a finite (possibly empty) disjoint union of connected weakly trapped surfaces which do not intersect $\tilde{\Sigma}$, such that $H_{2}(M_{ext},\mathcal{S},\mathbb{Z})=0$, where $M_{ext}$ is the exterior region of $M$ containing $\mathcal{E}$ with $\partial M_{ext}=\mathcal{S}$. Denote $\tilde{\Sigma}\cap M_{ext}$ by $\Sigma$. Then for $\mathcal{E}$, there exists a spacetime harmonic function $u$ such that
(1.1)
$\begin{split}16\pi(E-|P|)\geq&\int_{M_{ext}\setminus\Sigma}\left(\frac{|\overline{\nabla}\overline{\nabla}u|^{2}}{|\nabla u|}+2(\mu|\nabla u|+\langle J,\nabla u\rangle)\right)\\
&+2\int_{\Sigma}(H_{-}-H_{+})|\nabla u|-2\int_{\Sigma}(\pi_{-}-\pi_{+})(\nabla u,\nu),\end{split}$
where $\pi_{\pm}$ and $H_{\pm}$ respectively denote the conjugate momentum tensors of $k_{\pm}$ and the mean curvatures of $g_{\pm}$ on $\Sigma$ with respect to $\nu$, the unit normal pointing into the infinity of $\mathcal{E}$.
In particular, if the dominant energy condition holds on $M_{ext}\setminus\Sigma$ and
$(H_{-}-H_{+})-|\omega_{-}-\omega_{+}|\geq 0$
on $\Sigma$, then we have
$E\geq|P|,$
where $\omega_{\pm}:=\pi_{\pm}(\cdot,\nu)$.
###### Corollary 1.1 .
Assume the dominant energy condition holds on $M_{ext}\setminus\Sigma$ and
$(H_{-}-H_{+})-|\omega_{-}-\omega_{+}|\geq 0$
on $\Sigma$. If $E=|P|$, then $M$ is diffeomorphic to $\mathbb{R}^{3}$. If $E=|P|=0$, then $(M,g,k)$ arises from an isometric embedding into Minkowski space as the graph of a linear combination of spacetime harmonic functions.
###### Corollary 1.2 .
Assume that $\Sigma$ is smooth, the dominant energy condition holds on $M_{ext}\setminus\Sigma$ and
$(H_{-}-H_{+})-|\omega_{-}-\omega_{+}|\geq 0$
on $\Sigma$. If $E=|P|=0$, $k$ is continuous and the normal derivative of $tr_{g}k$ is continuous on $\Sigma$, then $g\in C^{2,1}_{loc}(M)$ and $k\in C^{1,1}_{loc}(M)$.
In particular, Theorem 1.1 holds for manifolds with vanishing second homology which imposes control on the topology of level sets of $u$. For smooth initial data sets, the construction of $M_{ext}$ is shown in [ 30 ] if the dominant energy condition holds on $M$. Their proof adopts [ 5 ] to show that an open subset of $M$ containing an asymptotically flat end admits PSC topology by the density theorem of [ 23 ] , together with the existence, regularity and compactness properties of apparent horizons ( [ 19 ] , [ 20 ] , [ 21 ] ). If an initial data set admits singularities, the density theorem and the existence of marginally trapped surfaces are not known. Therefore, it would be of interest t
The positive mass theorem with corners is key to the study of properties (mass, geometry, etc.) of compact initial data sets by connecting them to those of asymptotically flat ones. If a physical system is not isolated or cannot be viewed from infinity where asymptotic symmetry exists, e.g. compact manifolds with boundary, the ADM mass is not well defined. Different notions of quasilocal mass have been suggested. By the Hamiltonian formulation, the Brown-York mass ( [ 14 ] ) was proposed for the time-symmetric case. Shi and Tam in [ 56 ] have constructed a quasispherical asymptotically flat extension for compact manifolds which is scalar flat and has prescribed mean curvarture on the boundar
A natural question arises, that is whether the spacetime positive mass theorem with corners can help show positivity of some quasilocal quantities. Together with [ 47 ] , we have the following results.
=====
847:$\phi\in C^{\infty}(M)$, is a spacelike hypersurface, the matrix
973:data (stability), in classes of functions which are $C^{\infty}$ or of even
1876:$H^{s}(T^{n})$ depends only on a bound for the norm of the initial data in
1880:solution itself [ 91 ] . This implies that as long as the $C^{1}$ norm
1882:to the following continuation criterion. If $u(t)$ is a solution on 
[... 6435 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:14:43

````
command:
cd /WORK/PC-9017722; D=/PAPERS; sed -n 1845,1905p $D/gr_qc_0002074.txt | cut -c1-500; grep -n "omega\|conjugate momentum" $D/2109.11070.txt | sed -n 8,30p | cut -c1-220; grep -n "smooth\|C^{\?j\|C^j" out/proof.md | cut -c1-210; grep -n "Lemma 12\|(V)\|(F)\|(D)" out/proof.md | cut -c1-140

description:
Read the smoothness remark and locate affected passages
````

### TOOL RESULT  2027-01-01T04:14:43

````
uniformly in the weak topology of $H^{s}(T^{n})$ to some function $u$ which is
continuous in $t$ with values in $H^{s}(T^{n})$ with repect to the weak topology.
The same argument can be applied to the family $\partial_{t}u_{\epsilon}$.
As a result, after possibly passing to a subsequence,
$\partial_{t}u_{\epsilon_{k}}(t)$ converges uniformly in the weak topology of
$H^{s-1}(T^{n})$. On the other hand, since $T^{n}$ is compact, the inclusion of
$H^{s}(T^{n})$ in $H^{s-1}(T^{n})$ is compact. (This is Rellich’s Lemma. See e.g.
[ 48 ] , p. 88) Thus, by the vector-valued Ascoli
theorem [ 30 ] it can be assumed, once again passing to a
subsequence if
necessary, that $u_{\epsilon_{k}}(t)$ converges uniformly in the norm topology
of $H^{s-1}(T^{n})$. If $s>n/2+2$ then the Sobolev embedding theorem can be
used to deduce that it converges uniformly in the norm of $C^{1}(T^{n})$. Once
this is known it follows directly that the expression on the right hand side
of the approximate equation converges uniformly to that on the right hand
side of the exact equation. On the other hand $\partial_{t}u_{k}$ converges to $\partial_{t}u$
in the sense of distributions and so $u$ satifies the original equation in
the sense of distributions. The equation then implies that the solution is
$C^{1}$ and is a classical solution. It also has the desired initial datum.

Remarks

1. The existence and uniqueness theorem whose proof has just been sketched
says that given an initial datum $u_{0}$ in $H^{s}(T^{n})$ with $s>n/2+2$ there is
a solution for this datum which is a bounded measurable function $u(t)$
with values in $H^{s}(T^{n})$ and is such that $\partial_{t}u$ is a bounded measurable
function with values in $H^{s-1}(T^{n})$. With some further work it can be shown
that $n/2+2$ can be replaced by $n/2+1$ and that the bounded measurable
functions are in fact continuous with values in the given space
[ 91 ] .
2. The time of existence of a solution which is continuous with values in
$H^{s}(T^{n})$ depends only on a bound for the norm of the initial data in
$H^{s}(T^{n})$.
3. The analogues of the higher energy estimates whose derivation was
sketched here for the solutions of the approximating problems hold for the
solution itself [ 91 ] . This implies that as long as the $C^{1}$ norm
of $u(t)$ remains bounded the $H^{s}$ norm also remains bounded. This leads
to the following continuation criterion. If $u(t)$ is a solution on an
interval $[0,T)$ and if $\|u(t)\|_{C^{1}}$ is bounded independently of $t$
by a constant $C>0$ then the solution exists on a longer time
interval. For there is some $T_{1}$ such that a solution corresponding to any
data $u_{0}$ with $\|u_{0}\|_{H^{s}}\leq C$ exists on $[0,T_{1})$. Considering
setting data at times just preceding $T$, and using uniqueness to show that
the solutions obtained fit together to give a single solution shows the
existence of a solution of the original problem on the interval $[0,T+T_{1})$.
4. The previous remark implies the existence of $C^{\infty}$ solutions
corresponding to $C^{\infty}$ data. For suppose that a datum $u_{0}$ of class
$C^{\infty}$ is given. Then $u_{0}$ belongs to $H^{s}(T^{n})$ for each $s$. Thus
there is a corresponding solution on an interval $[0,T_{s})$ which is
continuous with values in $H^{s}$. Assume that $T_{s}$ has been chosen as large
as possible. It is not possible that $T_{s}\to 0$ as $s\to\infty$. For the
boundedness of the solution in $H^{s}$, $s>n/2+1$ implies its boundedness in
$C^{1}$ and this in turn implies that the solution can be extended to a longer
time interval. Thus in fact $T_{s}$ does not depend on $s$. Using the equation
then shows that the solution is $C^{\infty}$.
5. Analogous statements to all of the above
can be obtained for the case where $A^{0}$ is not the
identity with similar techniques. The essential point is to modify the
expressions for the energy functionals using $A^{0}$. For instance the basic
energy for the approximating problems is given by
${\cal E
[... 12304 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:16:41

````
command:
cd /WORK/PC-9017722; cp out/proof.md runs/proof_v2.md; cp out/verify.py runs/verify_v2.py; cat > src/patch4.py <<'PY'
p='out/proof.md'; s=open(p).read()
def rp(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def cut(a,b,new):
    global s; i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# --- regularity (point 3)
rp("Theorem 1 uses short-time existence for one fixed smooth data set.","**Regularity.** The data on $Z_-$ are $C^\\infty$. The maximal development is taken in the class of (D) with a Sobolev index $s$ that is fixed in advance and can be as large as wanted, so its metric is of class $C^j$ for any prescribed $j$. All pieces of it that are constructed below (the slab around $Z_0$, the first hole, the Kerr region) are $C^\\infty$.\n\nTheorem 1 uses short-time existence for one fixed smooth data set.")
rp("- (V) Cauchy stability for the vacuum equations on compact regions, and existence, uniqueness and Cauchy stability for symmetric hyperbolic systems, with an existence time that depends only on a norm of the data: Friedrich and Rendall, gr-qc/0002074, Sections 3.1 and 5.3.",
"- (V) Friedrich and Rendall, gr-qc/0002074, Section 3.1, for quasi-linear symmetric hyperbolic systems: uniqueness in lens-shaped regions, local existence, the energy estimates (they bound all $H^m$ norms as long as the $C^1$ norm is bounded, Remark 3 there), and $C^\\infty$ solutions for $C^\\infty$ data with an existence time that does not depend on the Sobolev index (Remark 4 there). Section 5.3: Cauchy stability for the harmonically reduced Einstein equations.")
rp("system (4.48). Only Section 9 uses it.","system (4.48). Sections 5 and 9 use it.")
# --- Lemma 2 smoothing (point 5)
rp("$S_\\delta=S_0$ near $1$, $\\int|S_\\delta-S_0|\\to\\int_{6/25}^{1/4}S_\\delta\\to0$ and","$S_\\delta=S_0$ near $1$, $\\int_0^1|S_\\delta-S_0|\\,d\\mathsf r\\to0$ and")
rp("with $\\epsilon_\\delta\\to0$ larger than the scale of smoothing of $\\eta_\\delta$.","with $\\epsilon_\\delta\\to0$ larger than the scale of smoothing of $\\eta_\\delta$. So $S_\\delta$ rises from $0$ to about $S_0(\\frac14)$ in a short interval just below $\\mathsf r=\\frac14$, and it falls from $S_0(\\frac12^-)$ to $\\frac{37}{100}$ just above $\\mathsf r=\\frac12$. Both intervals shrink to points as $\\delta\\to0$, so these changes do not contribute to the limit of the integral.")
# --- section 5: comoving form
rp("By (D) in both time directions, the data of Lemma 5 have a development $\\mathcal S$. Far out it is exact Kerr, so the existence time is uniform.",r"""**Comoving form.** Let $(g,\rho,u)$ solve the Einstein-dust equations near a spacelike slice, with $\rho\ge0$ and a unit timelike geodesic field $u$ that is the dust velocity where $\rho>0$. Choose an orthonormal frame $e_0=u,e_1,e_2,e_3$ that is parallel along $u$, and coordinates $(t',y)$ with $y$ constant along $u$ and $u=w(y)\,\partial_{t'}$, where $w>0$ is a given function and the slice is $t'=0$. Let
$$U=(e^\mu{}_a,\ \Gamma_b{}^i{}_j,\ E_{ij},\ B_{ij},\ \rho)$$
be the frame coefficients, connection coefficients, electric and magnetic parts of the Weyl tensor and the density. By (F), $U$ satisfies the system (4.48) of Friedrich and Rendall (they take $w=1$, and a function $w(y)$ only changes coefficients). The equations are the torsion and curvature identities in the direction $e_0$, the Bianchi identities $P_{ij}=Q_{ij}=0$, and $u(\rho)+\rho\,\mathrm{div}\,u=0$. They hold also where $\rho=0$, since there is no division by $\rho$.

*The system is symmetric hyperbolic, and a hypersurface is spacelike for it if it is spacelike for $g$.* The equations for $e,\Gamma,\rho$ contain derivatives along $e_0$ only. The principal part for $(E,B)$ is $(e_0E+\mathcal C(e)B,\ e_0B-\mathcal C(e)E)$ with $\mathcal C(\xi)B_{ij}=\xi_kB_{l(i}\epsilon_{j)}{}^{kl}$. On symmetric matrices $\langle E,\mathcal C(\xi)B\rangle=-\langle B,\mathcal C(\xi)E\rangle$ and $|\mathcal C(\xi)B|\le|\xi||B|$ (`verify.py` checks both). So for a covector $n$ with $n_0=n(e_0)$ and $\vec n=(n(e_a))$ the quadratic form of the symbol is at least $(n_0-|\vec n|)(|E|^2+|B|^2)$ on the $(E,B)$ part and $n_0|\cdot|^2$ on the rest. It is positive if $n_0>|\vec n|$.

**Smoothness.** The initial values of $U$ are smooth functions of $g,\partial g,\partial^2g,k,\partial k,\rho$ and the velocity $v$ and its first derivatives on the slice (the derivative of $u$ along the normal $T$ follows from $\nabla_uu=0$, which gives $\nabla_Tu=-\nabla_vu$). If the data are $C^\infty$, then by (V) the system has a $C^\infty$ solution near each point of the slice, and by uniqueness it is the $U$ of the development (D). So the development of $C^\infty$ data is $C^\infty$ near the slice, in the coordinates $(t',y)$. We always extend $v$ smoothly with $|v|<1$ outside the support of $\rho$.

By (D) in both time directions, the data of Lemma 5 have a development $\mathcal S$. Far out it is exact Kerr, so the existence time is uniform, and after shrinking it in time $\mathcal S$ is $C^\infty$.""")
# --- barrier and Lemma 10 (point 2)
cut("**Lemma 10.**","**Lemma 11.**",r"""**The barrier $r=1$.** Let $g$ be a $C^1$ Lorentz metric near a compact part of $\{r=1\}$ in extended Kerr that equals the Kerr metric for $r\ge1$. Then there is $C$ with
$$\frac{dr}{d\lambda}\le C\,|r-1|\tag{8.1}$$
along future causal curves of $g$ in this region, where $\lambda$ is the length in a fixed Riemannian metric. Indeed, at $r=1$ the vector $\nabla r=(2\partial_v+\partial_\varphi)/\Sigma$ is null and future directed, so $X(r)=g(\nabla r,X)\le0$ for every future causal $X$. The set of future causal vectors of unit Riemannian length is compact and depends on the point in a Lipschitz way. So such a vector at a point $x$ differs by at most $C|r(x)-1|$ from such a vector at the point with $r=1$ and the same $v,\theta,\varphi$. This gives (8.1). By Gronwall's inequality a future causal curve that starts at $r<1$ stays in $r<1$, and one that starts at $r\le1$ stays in $r\le1$. In other words, a past causal curve that starts at $r>1$ stays in $r>1$, and one that starts at $r\ge1$ stays in $r\ge1$.

**Lemma 10.** $\mathcal M$ contains the closure of $\mathcal K$ in extended Kerr: the isometry $\mathcal K\to\mathcal E$ extends to an isometry of an open neighbourhood of each point of $\mathcal N=\{r=1,\ v>0\}$ on the side $r\ge1$, with the metric smooth across $\mathcal N$, and continuously to $S$.

*Proof.* *Step 1: small $v$.* For small $v>0$ the statement holds in $\mathcal S$, since the metric is smooth there and equal to Kerr for $r>1$. Near a point of $\mathcal N$ with small $v$ the spacetime is vacuum. To see this, let $x\in\mathcal N$ with small $v$. If $y\in I^-(x)\cap Z_0$, then $I^+(y)$ is a neighbourhood of $x$, so it contains points of $\mathcal E$. By (8.1) the past of a point of $\mathcal E$ meets $Z_0$ only in $O$. So $I^-(x)\cap Z_0\subset O$. If $x$ were in the closed set $\bar\Omega$, the line of $u$ through $x$ would meet $Z_0$ at a point $y\in I^-(x)$ with $s(y)\ge0$, which is not in $O$. So $x\notin\bar\Omega$.

*Step 2: cut-off data.* Write $\mathsf t=v-F_K(r)$ and $\Sigma_{\mathsf t}$ for its level sets in extended Kerr with $r>1-c_0$. They are spacelike for small $c_0$ by Lemma 3 (i), and the coordinates $(\mathsf t,r,\theta,\varphi)$ make the Kerr metric independent of $\mathsf t$. Let $t_1>0$ be small. The hypersurface $\{\mathsf t=t_1,\ r\ge1\}$ of $\mathcal S$ extends slightly across its boundary $S_1\subset\mathcal N$ as a smooth spacelike hypersurface $Z_1$ in the vacuum region. Extend the coordinates $r,\theta,\varphi$ smoothly to $Z_1$. Let $d=(g_{Z_1}-g_{\Sigma_{t_1}},\ k_{Z_1}-k_{\Sigma_{t_1}})$ for $r>1-c_0$ (with a smaller $c_0$). It is smooth and vanishes for $r\ge1$, so every derivative of $d$ is $O(|r-1|^N)$ for every $N$. Let $\phi_c(r)=\phi(\frac{1-r}c)$ with a fixed cutoff $\phi$, $1$ on $(-\infty,1]$ and $0$ on $[2,\infty)$. Derivatives of $\phi_c$ of order $i$ are $O(c^{-i})$ and $d=O(c^N)$ with all derivatives on $1-2c\le r\le1$. So $\phi_cd\to0$ in $C^m$ for every $m$ as $c\to0$. The data $D_c=(g_{\Sigma_{t_1}},k_{\Sigma_{t_1}})+\phi_cd$ agree with those of $Z_1$ for $r>1-c$. They solve the vacuum constraints there, but perhaps not elsewhere.

*Step 3: a closed background.* Let $V>t_1$ and let $\mathcal Q$ be the set of points $x\in J^-(q)$ with $\mathsf t(x)\ge t_1$, over all $q\in\mathcal N$ with $t_1\le\mathsf t(q)$ and $v(q)\le V$, in extended Kerr. By (8.1) $\mathcal Q\subset\{r\ge1\}$. On $\mathcal Q$, $v$ is bounded above, because $v$ does not decrease along future causal curves ($-\nabla v$ is null and $g(\nabla v,-\partial_r)=-g^{vr}g_{rr}-1$ with $g_{rr}=0$ is negative in the sense that $v$ has zero derivative along the future null vector $-\partial_r$ and positive derivative along all other future causal vectors off the axis, and nonnegative on the axis). As $\mathsf t\ge t_1$ gives $F_K(r)\le v-t_1$, $r$ is bounded. So $\mathcal Q$ is compact, contained in $t_1\le\mathsf t\le\bar t$, $1\le r\le R_1$. On $\{1-c_0<r<3R_1\}$ write the Kerr metric with lapse, shift and spatial metric of the slices $\Sigma_{\mathsf t}$, all independent of $\mathsf t$. Interpolate these three fields, outside $1-\frac{c_0}2\le r\le2R_1$, to those of a fixed $\mathsf t$-independent product metric. Positivity of the lapse and of the spatial metric is kept under convex combinations. So there is a smooth metric $\mathring g$ on $\mathbb R\times\hat\Sigma$ with a closed manifold $\hat\Sigma\cong S^1\times S^2$, spacelike slices, and $\mathring g=g_{Kerr}$ for $1-\frac{c_0}2\le r\le2R_1$.

*Step 4: stability.* Let $\mathrm{Ric}^{(H)}(g)$ be the Ricci tensor of $g$ in the harmonic gauge relative to $\mathring g$, that is $\mathrm{Ric}^{(H)}_{\alpha\beta}=\mathrm{Ric}_{\alpha\beta}+\nabla_{(\alpha}H_{\beta)}$ with $H^\gamma=g^{\alpha\beta}(\Gamma^\gamma_{\alpha\beta}-\mathring\Gamma^\gamma_{\alpha\beta})$, so that it is $-\frac12g^{\mu\nu}\mathring\nabla_\mu\mathring\nabla_\nu g_{\alpha\beta}$ plus terms with at most first derivatives of $g$. Consider $\mathrm{Ric}^{(H)}(\mathring g+h)=\mathrm{Ric}(\mathring g)$ for $h$. This is a quasi-linear system of wave equations. Written for $(h,\partial h)$ it is symmetric hyperbolic, and $h=0$ is a solution. Take as initial values at $\mathsf t=t_1$: the tangential part of $h$ and of $\partial_{\mathsf t}h$ from $\phi_cd$, lapse and shift equal to those of $\mathring g$, and their $\mathsf t$-derivatives such that $H=0$. These values are smooth functions of $\phi_cd$ and its first derivatives, and they vanish where $\phi_cd=0$. So they tend to $0$ in every $H^m(\hat\Sigma)$ as $c\to0$. By (V) the solution $h_c$ exists on $[t_1,\bar t+1]\times\hat\Sigma$ for small $c$, and $h_c\to0$ in $C^2$. (As long as the $C^1$ norm of $(h_c,\partial h_c)$ is at most a fixed small number, the energy estimate for the difference to the solution $0$ bounds the $H^m$ norm by $C$ times its initial value. For small $c$ this improves the assumption, and the continuation criterion applies.) Put $g_c=\mathring g+h_c$.

*Step 5: conclusion.* Let $q\in\mathcal N$ with $t_1\le\mathsf t(q)<\bar t$ and $v(q)\le V$. By uniqueness in lens-shaped regions $h_c=0$ at points whose Kerr past down to $\Sigma_{t_1}$ lies in $\{r\ge1\}$, and $h_c$ is continuous. So $g_c$ is Kerr on $\{r\ge1\}$ near $\mathcal Q$, and by (8.1), applied to $g_c$, $J^-_{g_c}(q)\cap\{\mathsf t\ge t_1\}$ is the set computed in Kerr. It is compact and meets $\Sigma_{t_1}$ in a subset of $\{r\ge1\}$. The metric $g_c$ is globally hyperbolic on $[t_1,\bar t+1]\times\hat\Sigma$, so for all $z$ in a neighbourhood $\mathcal U$ of $q$ the set $J^-_{g_c}(z)\cap\Sigma_{t_1}$ lies in $\{1-c<r<2R_1\}$ and $J^-_{g_c}(z)\cap\{\mathsf t\ge t_1\}$ lies in $\{1-\frac{c_0}2<r<2R_1\}$. There $\mathring g$ is vacuum and the initial data satisfy the vacuum constraints. So $H$ satisfies a linear homogeneous wave equation with zero initial values (the constraints give $\partial_{\mathsf t}H=0$), hence $H=0$ on $J^-_{g_c}(\mathcal U)\cap\{\mathsf t\ge t_1\}$, and $g_c$ is a vacuum metric there. It is a globally hyperbolic development of a part of the data of $Z_1$. So it embeds in $\mathcal M$, and it agrees with $\mathcal E$ for $r>1$. As $V$ is arbitrary, the lemma follows. $\square$

""")
rp("It does not meet $\\{r=1\\}$, since $r$ does not increase along future causal curves at $r=1$.","It does not meet $\\{r=1\\}$ by (8.1).")
# --- section 9
rp("Its Jacobian is $1+T\\partial_Xv_s$. For $T\\in[-4,0]$ this is at least $1$ for $X\\ge0$ and at least $1-4\\cdot0.096/30>0.98$ for $X<0$. For $0\\le T\\le c_2$ it is positive. So $u_\\infty$ is a smooth geodesic field without caustics for $-4\\le T\\le c_2$.",
"Its Jacobian is $1+T\\partial_Xv_s$. For $T\\in[-5,0]$ this is at least $1$ for $X\\ge0$ and at least $1-5\\cdot0.096/30>0.98$ for $X<0$. For $0\\le T\\le2c_2$ it is at least $\\frac12$ if $c_2$ is small. Since $v_s$ is bounded, for each such $T$ the map $X\\mapsto X+Tv_s(X)$ is an increasing diffeomorphism of $\\mathbb R$. So $(T,X,Y')\\mapsto(T,X+Tv_s,Y'+Tv_\\parallel)$ is a diffeomorphism of $[-5,2c_2]\\times\\mathbb R^3$, and $u_\\infty$ is a smooth geodesic field without caustics for $-5\\le T\\le2c_2$.")
cut("**Lemma 12.**","**Sections 5 to 8 with $\\tau=3\\varepsilon$.**",r"""**Charts.** Near $S$ use the Gaussian coordinates $(s,\theta,\varphi)$ of Section 4, elsewhere a fixed finite atlas of $\{r\le3\}\subset Z_0$. For $p\in Z_0$ with $r(p)\le2$ let $Y$ be the chart centred at $p$ that is obtained from these coordinates (near $S$: $s$ and normal coordinates of $\gamma_0$ on the sphere) by the translation $p\mapsto0$, division by $\varepsilon$, and a linear map that makes $\varepsilon^{-2}g_\varepsilon$ equal to $\delta$ at $p$. Near $S$ this linear map acts on the sphere directions only, so $X=s/\varepsilon$ is $X(p)$ plus the first coordinate.

**Lemma 12.** For small $\varepsilon$ the development of the data $(g_\varepsilon,k_\varepsilon)$ contains a $C^\infty$ solution on a slab around $Z_0$ that contains all points whose proper time $t$ from $Z_0$ along normals is in $[-4\varepsilon,c_2\varepsilon]$. Let $T=t/\varepsilon$. As $\varepsilon\to0$, in the coordinates $(T,Y)$ and uniformly in $p$, $\varepsilon^{-2}g$ tends to the Minkowski metric in $C^2$ for $|Y|\le10$, $-4\le T\le c_2$. At bounded distance from $S$ in the variable $X$, $u$ tends to $u_\infty$ in $C^2$, and where $s/\varepsilon\to\infty$, $u$ tends to $\partial_T$.

*Proof.* *Step 1: rescaled data.* Put $\hat g=\varepsilon^{-2}g_\varepsilon$, $\hat k=\varepsilon^{-1}k_\varepsilon$, $\hat\rho=\varepsilon^2\rho$. These are again Einstein-dust data with the same $v$. Fix a radius $K$ and an integer $m$. We claim that in the charts, on $|Y|\le K$ and uniformly in $p$,
$$\hat g\to\delta,\qquad\hat k\to0,\qquad\hat\rho\to0\quad\text{in }C^m.\tag{9.1}$$
Away from $\{0\le s\le\frac32\varepsilon\}$ the data are fixed smooth fields up to terms $O(\varepsilon)$, and each $Y$-derivative gives a factor $\varepsilon$. Near $S$, $\gamma(\varepsilon X)=\gamma_K(\varepsilon X)+\varepsilon\int_0^X\chi(X')Q(\varepsilon X')dX'$ for $X\ge0$ and $\gamma=\gamma_K$ for $X\le0$. All derivatives of order at least one in $(X,Y')$ are $O(\varepsilon)$. Also $\hat k=\varepsilon(1-\chi_1(X))k_K$, and by (4.1) $\varepsilon^2\mu$ is $\varepsilon$ times a field that is bounded with all derivatives in $(X,Y')$. This gives (9.1).

*Extension of the velocity.* Let $\mathsf E$ be a linear extension operator from functions on $X\ge0$ to functions on $X\in\mathbb R$ that is bounded in every $C^m$ and local near $X=0$ (Seeley). For $X<0$ set $v_\varepsilon=v_\infty(0,\theta)\beta_0(X)+\beta_0(4X)\,\mathsf E(v_\varepsilon-v_\infty)$, and $v_\varepsilon=0$ where $\beta_0=0$. This is smooth, because $v_\infty$ is constant in $X$ on $[0,\frac12]$ and $\beta_0=1$ near $0$. By Lemma 5, $v_\varepsilon-v_\infty\to0$ in $C^m$ on $X\ge0$, so the same holds on $\mathbb R$. Hence $|v_\varepsilon|\le0.98$ for small $\varepsilon$. In the chart at $p$, $v_\varepsilon$ tends in $C^m$ on $|Y|\le K$, uniformly in $p$, to the model $V_p$ that depends on $X$ only, $V_p=v_\infty(X,\theta(p))$ (extended as above), or to $V_p=0$ if $|X(p)|$ is larger than a constant depending on $K$. All derivatives of the models are bounded uniformly in $p$.

*Step 2: comoving unknowns.* Let $w_\varepsilon=(1-|v_\varepsilon|^2)^{-1/2}$ on $Z_0$, a function on $Z_0$ with $1\le w_\varepsilon\le5.1$. Use the comoving form of Section 5 for the rescaled metric with $u=w_\varepsilon(Y)\partial_{t'}$. So $t'$ is $w_\varepsilon$ times the proper time along $u$ from $Z_0$. In each chart start the frame with the Gram-Schmidt frame of $\partial_Y$, boosted to $u$. By (9.1) and Step 1 the initial values $U_{\varepsilon,p}(0)$ tend in $C^m$ on $|Y|\le K$, uniformly in $p$, to the initial values of the model
$$U_p:\quad\text{Minkowski space},\quad u=u_\infty\text{ for the velocity }V_p,\quad E=B=0,\ \rho=0 .$$
In the model $t'=T$, because $u=w(\partial_T+V_p)$. By the computation before the lemma the model is smooth on $-5\le t'\le2c_2$, $Y\in\mathbb R^3$, and all its derivatives are bounded uniformly in $p$. In the model $n=dt'$ has $n_0=w$ and $n_0^2-|\vec n|^2=1$, so $n_0-|\vec n|\ge\frac1{2w}\ge\frac1{11}$. So the matrix $A^0$ of the system is at least $\frac1{11}$ there. Hence there are $\eta_0>0$ and $c_0$, independent of $\varepsilon$ and $p$, such that for all $U$ with $|U-U_p|\le\eta_0$ we have $A^0\ge\frac1{12}$ and $|\sum_iA^i\omega_i|\le c_0A^0$ for unit vectors $\omega$. Then the boundaries of the cones
$$\Gamma_K=\{|Y|+c_0|t'|\le K\}$$
are spacelike for the system. Fix $K=20+5c_0$.

*Step 3: a priori estimate.* Let $m\ge4$. Suppose a smooth solution of the Einstein-dust equations in comoving form exists on $[-T_0,0]\times Z_0$ with $T_0\le5$, and suppose
$$|U_{\varepsilon,p}-U_p|_{C^1}\le\eta_0\quad\text{for }|Y|\le K,\ -T_0\le t'\le0,\text{ and all }p\text{ with }r(p)\le2.\tag{9.2}$$
Let $\mathcal W=U_{\varepsilon,p}-U_p$. The two systems have the same form. Their coefficients differ only through $w_\varepsilon-w_p$ and its derivatives, which are $o(1)$ in $C^m$. So as in the uniqueness proof in Section 3.1 of (V)
$$A^\mu(w_\varepsilon,U_{\varepsilon,p})\,\partial_\mu\mathcal W=\mathcal B\,\mathcal W+f_\varepsilon,\qquad\|f_\varepsilon\|_{H^m}=o(1),$$
where $\mathcal B$ is a smooth function of $w_\varepsilon,w_p,U_{\varepsilon,p},U_p,\partial U_p$. Apply $\partial_Y^\alpha$, $|\alpha|\le m$, multiply by $\partial_Y^\alpha\mathcal W$ and integrate over $\Gamma_K\cap\{t_2\le t'\le0\}$. The lateral boundary terms have a good sign. By (9.2) the $C^1$ norms of $A^\mu$ and $\mathcal B$ are bounded. By the Moser estimates on balls with radii between $K-5c_0$ and $K$ the commutators are bounded in $L^2$ by $C(\|\mathcal W\|_{H^m}+o(1))$. Gronwall's inequality gives
$$\sup_{-T_0\le t'\le0}\|\mathcal W(t')\|_{H^m(|Y|\le K-c_0|t'|)}\le C_m\big(\|\mathcal W(0)\|_{H^m(|Y|\le K)}+o(1)\big)=o(1),\tag{9.3}$$
with $C_m$ and $o(1)$ independent of $p$ and $T_0$. By Sobolev's inequality and the equation, $|\mathcal W|_{C^1}=o(1)$ for $|Y|\le20$, $-T_0\le t'\le0$, uniformly in $p$ with $r(p)\le2$.

The balls $|Y|\le20$ around the points $p$ with $r(p)\le2$ cover the balls $|Y|\le K$ around these points, except for a part with $r>2$. Changing the centre of a chart changes the coordinates by a linear map that tends to a rotation and the frame by a constant rotation up to $o(1)$, and it maps the models into each other up to $o(1)$. For $r\ge\frac32$ and $|t|\le t_K$, with a fixed $t_K>0$, the solution is exact Kerr and $u$ is the geodesic field normal to $Z_K$, by domain of dependence, because $v_\varepsilon=0$ there. So in this part $\mathcal W=O(\varepsilon)$ by direct rescaling. Hence (9.2) holds with $\frac12\eta_0$ in place of $\eta_0$ if $\varepsilon$ is small, independently of $T_0$.

*Step 4: continuation.* Let $T_\varepsilon\in(0,5]$ be the supremum of the $T_0\le5$ for which a smooth solution on $[-T_0,0]\times Z_0$ with (9.2) exists. By (D), Section 5 and Step 2 it is positive. Suppose $T_\varepsilon<5$. By (9.3) for every $m$, $U_{\varepsilon,p}$ is bounded in every $H^m$ on $(-T_\varepsilon,0]$, so the solution extends smoothly to $t'=-T_\varepsilon$. The slice $\{t'=-T_\varepsilon\}$ is a complete copy of $\mathbb R^3$. It is spacelike, since $n_0>|\vec n|$ there. By continuity the induced data are smooth and satisfy the constraints, with $|v|<1$ and $\rho\ge0$. They are exact Kerr data far out. So (D) and Section 5 continue the solution smoothly to $[-T_\varepsilon-\varsigma,0]$ for some $\varsigma>0$. By Step 3, (9.2) holds at $-T_\varepsilon$ with $\frac12\eta_0$, so it holds with $\eta_0$ for small $\varsigma$. This contradicts the choice of $T_\varepsilon$. So $T_\varepsilon=5$. The constraints are only used on whole slices, so no cut-off of the data is needed. The same argument works for $0\le t'\le2c_2$.

The slab $[-5,2c_2]\times Z_0$ with this metric is globally hyperbolic with Cauchy surface $Z_0$, since its slices are complete with uniformly equivalent metrics and the lapse is bounded above and below. So it is part of the development.

*Step 5: normal coordinates.* By (9.3) the rescaled metric and $u$ tend in $C^3$ to the model in the coordinates $(t',Y)$, $|Y|\le20$. The geodesics normal to $Z_0$ tend in $C^3$ to the lines in direction $\partial_T$ of the model. In the model the passage from $(t',Y)$ to $(T,Y)$ is the diffeomorphism before the lemma, and points with $|Y|\le10$, $-4\le T\le c_2$ have comoving coordinates with $|Y|\le15$. So for small $\varepsilon$ the coordinates $(T,Y)$ of the lemma are defined there and the stated convergence holds. For $r\ge2$ the solution is exact Kerr. $\square$

""")
rp("- Lemma 8. In the coordinates of Lemma 12","- Section 5 also gives that $\\mathcal S$ is $C^\\infty$ on the whole slab.\n- Lemma 8. In the coordinates of Lemma 12")
# --- section 10, 11, 12
rp("The data are smooth and the metric is of class $C^j$ with $j$ as large as wanted.","The data are $C^\\infty$, and the metric of the maximal development is of class $C^j$ for any prescribed $j$.")
rp("and the outermost apparent horizon has jumped there.","and the outermost apparent horizon has jumped there. Its area $A=8\\pi$ and angular momentum $J=1$ satisfy $A=8\\pi|J|$ and $M_2^2=\\frac A{16\\pi}+\\frac{4\\pi J^2}A=\\frac12+\\frac12$, as they must for extremal Kerr. So $S$ is an equality case of the inequality $A\\ge8\\pi|J|$ (Dain and Reiris, arXiv 1102.5215, proved there for maximal axisymmetric data).")
rp("So no pointwise condition on $T$ that holds for all tensors $\\rho u\\otimes u$ with $\\rho\\ge0$ forbids it.","So no pointwise condition on $T$ that holds for all tensors $\\rho u\\otimes u$ with $\\rho\\ge0$ forbids it. This is the exact extent of the answer. It says nothing about conditions that dust violates, or about conditions that are not pointwise.")
rp("but it is not contained in $J^-(\\mathcal I^+)$.","but it is not contained in $J^-(\\mathcal I^+)$. In the papers of Kehle and Unger (arXiv 2211.15742) and of Czimek (arXiv 2610.35836) the initial surface is contained in $J^-(\\mathcal I^+)$.\n- When the first hole forms, the event horizon is already close to $S$. On $Z_*$ it lies at a distance of order $\\tau$ from $S$ (item 5 and the finite speed of signals), and $\\tau$ is small. The first hole, of mass at most $\\frac15M_2$, lies deep inside it. So the event horizon is not shown to grow from a small one. What grows from the first hole to the final one is the outermost apparent horizon, by a jump.\n- Conditions on matter that dust violates, or that are not pointwise, are not classified in part (c).")
cut("- Corner conditions of the type","\n\n\n\n" if False else "allows a jump of $\\mathrm{tr}_Sk$.",r"""- The corner condition is known. In arXiv 2109.11070 (Theorem 1.1 and the formula for $|\omega|^2$ in its section on quasilocal mass) it reads $H_--H_+\ge|\omega_--\omega_+|$ with $\omega=\pi(\cdot,\nu)$, $\pi=k-(\mathrm{tr}\,k)g$, and $|\omega|^2=|\mathrm{tr}_Sk|^2+|k(\cdot,\nu)^T|^2$. So it includes a jump of $\mathrm{tr}_Sk$, and with $k=0$ inside it is the inequality $H_F-h\ge\sqrt{h^2+|\zeta|^2}$ of Lemma 3 (iv), which holds here strictly. There it is used for a positive mass theorem. A later form, arXiv 2607.19320, condition (7), assumes $\mathrm{tr}_Sk$ equal on both sides, so it does not cover our corner. New here is the smoothing in Lemma 5: it acts on one side only, keeps the Kerr side exact, and keeps $|j|<\mu$ up to the edge, where both vanish. Lemma 5 is proved in full and does not use these papers. The collar """)
s=s.replace("The collar allows a jump of $\\mathrm{tr}_Sk$.","The collar also handles the jump of $\\mathrm{tr}_Sk$.")
open(p,'w').write(s)
PY
python3 src/patch4.py && grep -n "jump of" out/proof.md | cut -c1-80; grep -n "nabla v" out/proof.md | cut -c1-60

description:
Rewrite Lemmas 10 and 12 in full and apply the other review fixes
````

### TOOL RESULT  2027-01-01T04:16:41

````
23:**Idea.** Take a slice of extremal Kerr that crosses the horizon at a sphere 
333:- The corner condition is known. In arXiv 2109.11070 (Theorem 1.1 and the fo
232:*Step 3: a closed background.* Let $V>t_1$ and let $\mat
````

### TOOL CALL Bash  2027-01-01T04:17:12

````
command:
cd /WORK/PC-9017722; cat > src/patch5.py <<'PY'
p='out/proof.md'; s=open(p).read()
i=s.index("On $\\mathcal Q$, $v$ is bounded above"); j=s.index("So $\\mathcal Q$ is compact, contained in")
s=s[:i]+"The function $\\mathsf t$ is a time function, so $\\mathsf t\\le\\bar t:=V-F_K(1)$ on $\\mathcal Q$. The Kerr metric in the coordinates $(\\mathsf t,r,\\theta,\\varphi)$ does not depend on $\\mathsf t$ and is asymptotically flat, so $|dr/d\\mathsf t|\\le C$ along causal curves in $r\\ge1$. Hence $r$ is bounded on $\\mathcal Q$. "+s[j:]
a="because $v-F_K$ and $r$ are bounded on it"; assert s.count(a)==1
s=s.replace(a,"because $v-F_K(r)$ is a time function and $|dr/d(v-F_K)|$ is bounded along causal curves, so that $v-F_K$ and $r$ are bounded on it")
open(p,'w').write(s)
p='out/verify.py'; s=open(p).read()
def rp(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rp('    line(5,ok,"Theorem 1: only these',r'''    # principal part of the (E,B) equations in the comoving dust system (Section 5)
    xi=sp.symbols('x0:3',real=True); e=sp.symbols('e0:6',real=True); b=sp.symbols('b0:6',real=True)
    sy=lambda c:sp.Matrix([[c[0],c[1],c[2]],[c[1],c[3],c[4]],[c[2],c[4],c[5]]]); Em,Bm=sy(e),sy(b)
    def C(M):
        N=sp.Matrix(3,3,lambda i,j:sum(xi[k]*M[l,i]*sp.LeviCivita(j,k,l) for k in range(3) for l in range(3))); return N,(N+N.T)/2
    dot=lambda A,B_:sum(A[i,j]*B_[i,j] for i in range(3) for j in range(3)); N_,S_=C(Bm); x2=sum(q*q for q in xi)
    ok&=sub(sp.expand(dot(Em,S_)+dot(Bm,C(Em)[1]))==0,"<E,C(xi)B>=-<B,C(xi)E>: the (E,B) equations are symmetric")
    rest=x2*dot(Bm,Bm)-dot(N_,N_)-sum(sum(xi[k]*Bm[k,i] for k in range(3))**2 for i in range(3)); skew=dot(N_,N_)-dot(S_,S_)-dot(N_-S_,N_-S_)
    ok&=sub(sp.expand(rest)==0 and sp.expand(skew)==0,"|xi|^2|B|^2=|C(xi)B|^2+two squares, so |C(xi)B|<=|xi||B|: g-spacelike surfaces are spacelike for the system")
    z=sp.Symbol('x',real=True); h_=2/sp.sqrt((1+z**2)*(4*100-(1-z**2))); tr,zt=-h_,sp.Symbol('zeta',real=True)
    ok&=sub(zero((h_**2+zt**2)-(tr**2+zt**2)) and 8*sp.pi/(16*sp.pi)+4*sp.pi/(8*sp.pi)==1,"corner quantity |omega|^2=|tr_S k|^2+|zeta|^2, and S has A=8 pi|J|, M^2=A/(16 pi)+4 pi J^2/A=1")
    line(5,ok,"Theorem 1: only these''')
rp('ok&=sub((1-4*iv.mpf(96)/1000/30).a>0.98,"Jacobian of the extended backward flow outside the support is >0.98")',
'''ok&=sub((1-5*iv.mpf(96)/1000/30).a>0.98,"Jacobian of the extended backward flow outside the support is >0.98 for times down to -5")
    w=1/iv.sqrt(1-(iv.mpf(98)/100)**2)
    ok&=sub(w.b<5.1 and (1/(2*w)).a>(iv.mpf(1)/11).b,"|v|<=0.98 gives w<=5.1 and n_0-|n|>=1/(2w)>1/11 (Lemma 12, Step 2)")''')
open(p,'w').write(s)
PY
python3 src/patch5.py; cd out; (time python3 -I verify.py > check_output.txt) 2>&1 | grep real; echo "exit ${PIPESTATUS[0]}"; python3 -I verify.py >/dev/null 2>&1; echo "exit $?"; grep -n "XX\|CLAIM\|all claims" check_output.txt | cut -c1-80; rm -rf __pycache__; sed -n 214,245p proof.md | cut -c1-1500

description:
Correct Lemma 10, extend the checker, rerun it and reread the section
````

### TOOL RESULT  2027-01-01T04:17:23

````
real	0m5.558s
exit 0
exit 0
10:CLAIM 1: PASS  filling of the extremal Kerr horizon sphere with R>=0 around a
23:CLAIM 2: PASS  corner inequality at r=1 with exactly extremal Kerr outside (e
30:CLAIM 3: PASS  one explicit collar tested in floating point (the collar for a
38:CLAIM 4: PASS  first Schwarzschild hole of mass M1 from a dust core (exact eq
44:CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, t
51:CLAIM 6: PASS  Theorem 2: only the limit flow and the constants are tested he
52:all claims pass
**Item 3.** The data are axisymmetric, so $\mathcal M$ is, with Killing field $\partial_\varphi$. The Komar integral $J(C)=\frac1{16\pi}\oint_C*d\varphi^\flat$ (with the sign that gives $+1$ for $S$) of two spheres differs by the flux $\int T(\partial_\varphi,n)$ of the dust between them. It is $0$ on round spheres in the region of Lemma 9, and it is $1$ on $S$, where the first derivatives of the metric are those of Kerr with $J=aM=1$. Outside the first horizon the matter is dust with $\rho\ge0$.

**The Kerr region in $\mathcal M$.** Let $O=Z_0\cap\{r>1\}$ and $\mathcal K=\{r>1,\ v\ge F_K(r)\}$ in Kerr. Let $\mathcal S_{out}$ be the set of points $q\in\mathcal S$ with $t(q)\ge-\tau$ for which $J^-(q)\cap Z_{-\tau}$ does not meet $\{y\le y_1\}$. It is a globally hyperbolic development of the data on $Z_-\setminus\{y\le y_1\}$, so it embeds in $\mathcal M$. Signals travel a distance of at most $C\tau$ up to time $0$ (and $C(\tau+t_0')$ up to a small positive time $t_0'$). So for small $\tau$ and $t_0'$, $\mathcal S_{out}$ contains all points with $-\tau\le t\le t_0'$ with $\mathsf r\ge\frac14$ or outside $S$. (Points of $\mathcal S$ are labelled by the normal geodesics from $Z_0$.) We decrease $\tau_0$ accordingly. In particular $\mathcal M$ contains $Z_0\setminus\{\mathsf r<\frac14\}$, hence $O$ and $S$, and then also $\mathcal K$, which is a globally hyperbolic vacuum development of $O$. We write $\mathcal E\subset\mathcal M$ for the image of $\mathcal K$.

Let $f=-\tau\beta$ with a smooth function $\beta$ on $Z_0$, $1$ for $\mathsf r\le\frac14$ and $0$ for $\mathsf r\ge\frac12$ and outside $S$, and $\hat Z=\{t=f\}$. For small $\tau$ we have $|df|<\frac12$, so $\hat Z$ is spacelike. It lies in the image of $\mathcal S_{out}$ together with $Z_-$. It contains $O\cup S$.

*$\hat Z$ is a Cauchy surface of $\mathcal M$.* An inextendible causal curve of $\mathcal M$ meets $Z_-$ exactly once, at $p$ say. If $\mathsf r(p)\le\frac14$, then $p\in\hat Z$. If not, the curve runs to the future of $p$ in $\mathcal Z=\{-\tau\le t\le f\}\subset\mathcal S_{out}\cup Z_-$. With bounded $t$ it stays in a compact part of $\mathcal Z$, so it must leave $\mathcal Z$, and it can do so only through $\hat Z$. It meets $\hat Z$ only once, because $t-f$ increases along future causal curves in $\mathcal Z$ and near $\hat Z$, and because the curve cannot come back to $Z_-$.

**The barrier $r=1$.** Let $g$ be a $C^1$ Lorentz metric near a compact part of $\{r=1\}$ in extended Kerr that equals the Kerr metric for $r\ge1$. Then there is $C$ with
$$\frac{dr}{d\lambda}\le C\,|r-1|\tag{8.1}$$
along future causal curves of $g$ in this region, where $\lambda$ is the length in a fixed Riemannian metric. Indeed, at $r=1$ the vector $\nabla r=(2\partial_v+\partial_\varphi)/\Sigma$ is null and future directed, so $X(r)=g(\nabla r,X)\le0$ for every future causal $X$. The set of future causal vectors of unit Riemannian length is compact and depends on the point in a Lipschitz way. So such a vector at a point $x$ differs by at most $C|r(x)-1|$ from such a vector at the point with $r=1$ and the same $v,\theta,\varphi$. This gives (8.1). By Gronwall's inequality a future causal curve that starts at $r<1$ stays in $r<1$, and one that starts at $r\le1$ stays in $r\le1$. In other words, a past causal curve that starts at $r>1$ stays in $r>1$, and one that starts at $r\ge1$ stays in $r\ge1$.

**Lemma 10.** $\mathcal M$ contains the closure of $\mathcal K
[... 8105 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:17:55

````
command:
cd /WORK/PC-9017722; cat > src/patch6.py <<'PY'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs: assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
s=open('out/verify.py').read(); i=s.index("    z=sp.Symbol('x',real=True); h_=2/sp.sqrt"); j=s.index('    line(5,ok,"Theorem 1: only these')
s=s[:i]+r'''    th_=sp.Symbol('theta',real=True); Sg_=1+sp.cos(th_)**2; dens=sp.sqrt(sp.simplify(Sg_*4*sp.sin(th_)**2/Sg_)/sp.sin(th_)**2)*sp.sin(th_)
    Ar=2*sp.pi*sp.integrate(dens,(th_,0,sp.pi)); ok&=sub(zero(Ar-8*sp.pi) and zero(Ar/(16*sp.pi)+4*sp.pi/Ar-1),"S has area 8 pi. With J=1 (claim 2): A=8 pi|J| and A/(16 pi)+4 pi J^2/A=1=M_2^2")
'''+s[j:]
open('out/verify.py','w').write(s)
ed('out/README.md',[
("The data are smooth and axisymmetric, and the metric is of class C^j with j as large as wanted.","The data are C^infinity and axisymmetric, and the metric of the maximal development is of class C^j for any prescribed j."),
("From a sphere S on, the event horizon is exactly the horizon of extremal Kerr of mass M_2, and everything outside it is exactly extremal Kerr.","From a sphere S on, the event horizon is exactly the horizon of extremal Kerr of mass M_2, and everything outside it is exactly extremal Kerr.\n\nTwo facts about the event horizon belong to the result. The initial slice has no trapped surface, but it already meets the black hole region. And when the first hole forms, the event horizon is already close to S, with the first hole deep inside it. So it is the outermost apparent horizon that jumps from the first hole to the extremal one. The event horizon is not shown to grow from a small one."),
("So the weak, null, dominant and strong energy conditions do not.","So the weak, null, dominant and strong energy conditions do not. This is an answer for pointwise conditions that dust satisfies. Other conditions are not classified."),
("(Sections 5 to 8, written proof. `verify.py` tests only some algebra.)","(Sections 5 to 8, written proof. `verify.py` tests only some algebra used in it.)"),
("takes about 10 seconds and exits with 0 if all claims pass.","takes about 10 seconds and exits with 0 if all its tests pass. This is not a machine proof of Theorems 1 and 2. For claims 5 and 6 it tests only algebra and constants that the written proof uses. For claims 3 and 4 it tests examples. The theorems rest on `proof.md`."),
("- The initial slice has no trapped surface, as the question asks, but it already meets the black hole region.\n","- The initial slice is not contained in the past of null infinity. In the papers of Kehle and Unger and of Czimek cited in `proof.md` it is.\n- Part (c) is answered only for pointwise conditions that all dust satisfies.\n"),
("and stability for symmetric hyperbolic systems and the reduced dust equations (Friedrich and Rendall).","and energy estimates, smoothness and uniqueness for symmetric hyperbolic systems and the reduced dust equations (Friedrich and Rendall). The two stability arguments built on them, Lemma 10 and Lemma 12, are written out in full."),
("So this is not the first counterexample without charge.","So this is not the first counterexample without charge.\n- arXiv 2109.11070 already has the corner condition used at S, including a jump of the trace of k, for a positive mass theorem. arXiv 2607.19320 has a version with equal traces. New here is the one-sided smoothing that keeps the Kerr side exact and gives dust."),
])
d=json.load(open('out/summary.json'))
r=d['result']
a="The data can be chosen so that all dust"; assert r.count(a)==1
r=r.replace("and the data are smooth and axisymmetric (the metric is $C^j$ with $j$ as large as wanted)","and the data are $C^\\infty$ and axisymmetric (the metric of the maximal development is $C^j$ for any prescribed $j$)")
r=r.replace("The first horizon lies strictly inside the event horizon and is the outermost apparent horizon of the slice through it, and later the outermost apparent horizon jumps to $S$.","The first horizon is the outermost apparent horizon of the slice through it and lies strictly inside the event horizon, which is already close to $S$ at that time, and later the outermost apparent horizon jumps to $S$. The initial slice has no trapped surface but already meets the black hole region.")
r=r.replace("For part (c), no pointwise condition","For part (c), among pointwise conditions: none")
r=r.replace("none on the energy tensor that holds for all dust with $\\rho\\ge0$ forbids it","none that holds for all dust with $\\rho\\ge0$ forbids it")
d['result']=r
d['checker_note']="verify.py proves the curvature and corner inequalities with exact algebra and interval arithmetic, and tests one collar and three core collapses in floating point, with negative controls. It is not a machine proof of the two theorems: smoothing, development, stability and event horizon rest on the written proof in proof.md."
d['sources']=[x for x in d['sources'] if not x.startswith('Friedrich')]
d['sources'][1:1]=["Friedrich and Rendall, arXiv gr-qc/0002074, https://arxiv.org/abs/gr-qc/0002074, Section 3.1 (uniqueness, energy estimates, smooth solutions), Section 4.2.3 (reduced dust system (4.48)), Section 5.3 (Cauchy stability)"]
d['sources']+=["arXiv 2109.11070, https://arxiv.org/abs/2109.11070, Theorem 1.1 and the formula for the norm of omega: corner condition with a jump of the trace of k","Dain and Reiris, arXiv 1102.5215, https://arxiv.org/abs/1102.5215, abstract: area and angular momentum inequality"]
d['notes'][2]="Not treated: collisionless matter with a smooth velocity distribution, a rotating first hole, a first mass above one fifth of the final mass, conditions in part (c) that dust violates or that are not pointwise. The initial slice has no trapped surface but already meets the black hole region."
d['notes'].append("The corner condition at the horizon sphere is known (arXiv 2109.11070, for a positive mass theorem). New is the one-sided smoothing into dust with exactly Kerr data outside.")
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False); print(r)
PY
python3 src/patch6.py
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/gr-qc/0002074, second reading. Took from Section 3.1 uniqueness in lens-shaped regions and Remarks 2 to 5 (energy estimates, continuation criterion, smooth solutions), and the unknowns and equations of (4.48) in Section 4.2.3.
- https://arxiv.org/abs/2109.11070. Took Theorem 1.1, the definition omega=pi(.,nu) and the formula for its norm, which contains the trace of k on the surface.
- https://arxiv.org/abs/1102.5215 (Dain, Reiris). Took the abstract.
E
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M UTC'). Revision after an independent review, which found no fatal problem. Changes: Lemma 10 (Kerr horizon in the development) and Lemma 12 (existence on the scale of the collar) are now written out in full. Lemma 12 works on whole slices, so no cut-off is needed. Added the comoving form, the proof that the data on the initial slice are smooth, and the barrier estimate (8.1). Cleaned the smoothing paragraph of Lemma 2. Corrected the source of the corner condition: arXiv 2109.11070 already allows a jump of the trace of k. The position of the event horizon is now part of the stated result. Part (c) is limited in words to pointwise conditions that dust satisfies.
- While rewriting Lemma 10 a first draft used that v is monotone along causal curves. This is false in Kerr. It was replaced by the bound on the speed dr/dt.
- Checker: added the symmetry and the cone bound of the principal part, the constants of Lemma 12 and the area of S.
E
cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; rm -rf __pycache__; grep -c "\[ok\]" check_output.txt; grep "XX\|FAIL\|all claims" check_output.txt; sed -n 38,54p check_output.txt | cut -c1-170
grep -n ';' *.md summary.json | cut -c1-120; grep -rniE 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|grade' . | cut -c1-140
sed -n 258,300p proof.md | cut -c1-900

description:
Update deliverables, rerun the checker and scan the prose
````

### TOOL CALL Bash  2027-01-01T04:17:56

````
command:
cd /WORK/PC-9017722; sed -n 300,350p out/proof.md | cut -c1-1100; T=/TOOLS/list_issues.py; python3 -I $T PC-9017722 | tail -2; python3 -I $T PC-9017722 --comments 17722 | tail -3 | cut -c1-300

description:
Reread the end of the proof and repeat the issue search
````

### TOOL RESULT  2027-01-01T04:18:00

````
Yes. The matter is dust with density $\rho\ge0$, which satisfies the dominant energy condition, and the data are $C^\infty$ and axisymmetric (the metric of the maximal development is $C^j$ for any prescribed $j$). For every $M_1$ with $0<M_1\le M_2/5$ there are complete asymptotically flat Einstein-dust data on $\mathbb R^3$ without closed trapped surfaces, equal to extremal Kerr data outside a compact set, such that the following holds in the maximal globally hyperbolic development. First a region forms that is exactly Schwarzschild of mass $M_1$, with a part of its horizon and trapped spheres just inside. Then dust falls in with the missing mass and the whole angular momentum $J=M_2^2$. From a sphere $S$ on, the event horizon and the region outside it are exactly those of extremal Kerr with $|a|=M_2$. The first horizon is the outermost apparent horizon of the slice through it and lies strictly inside the event horizon, which is already close to $S$ at that time, and later the outermost apparent horizon jumps to $S$. The initial slice has no trapped surface but already meets the black hole region. The data can be chosen so that all dust with angular momentum is still outside the event horizon when the first hole is present, and the energy of the dust that falls in with it is at least $0.96M_2$. For part (c), among pointwise conditions: none that holds for all dust with $\rho\ge0$ forbids it, in particular none of the weak, null, dominant and strong energy conditions.
exit 0
45
all claims pass
CLAIM 4: PASS  first Schwarzschild hole of mass M1 from a dust core (exact equation and identities, three numerical examples, all M1 up to M_2/5 in proof.md, Lemma 9)
   [ok] at r=1: grad r=(2 d_v+d_phi)/Sigma, null and future, so r decreases along future timelike curves there
   [ok] area density of the r-spheres increases in r near and outside r=1
   [ok] <E,C(xi)B>=-<B,C(xi)E>: the (E,B) equations are symmetric
   [ok] |xi|^2|B|^2=|C(xi)B|^2+two squares, so |C(xi)B|<=|xi||B|: g-spacelike surfaces are spacelike for the system
   [ok] S has area 8 pi. With J=1 (claim 2): A=8 pi|J| and A/(16 pi)+4 pi J^2/A=1=M_2^2
CLAIM 5: PASS  Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 4 to 8
   [ok] log chi_1' is strictly concave, so chi_1'/chi' does not increase and v_s'<=0
   [ok] backward flow over time 3: no crossing, dust stays at X<2 (grid test)
   [ok] Jacobian of the extended backward flow outside the support is >0.98 for times down to -5
   [ok] |v|<=0.98 gives w<=5.1 and n_0-|n|>=1/(2w)>1/11 (Lemma 12, Step 2)
   [ok] shell energy (1/8 pi) int (H_F-h) dA > 0.96 (bound 0.96940)
   [ok] a signal of speed 0.9 from X=2 leaves the shell region before time 0 (control: from X=4 it does not)
CLAIM 6: PASS  Theorem 2: only the limit flow and the constants are tested here, the theorem is proved in proof.md, Section 9
time 5 s
all claims pass
**Charts.** Near $S$ use the Gaussian coordinates $(s,\theta,\varphi)$ of Section 4, elsewhere a fixed finite atlas of $\{r\le3\}\subset Z_0$. For $p\in Z_0$ with $r(p)\le2$ let $Y$ be the chart centred at $p$ that is obtained from these coordinates (near $S$: $s$ and normal coordinates of $\gamma_0$ on the sphere) by the translation $p\mapsto0$, division by $\varepsilon$, and a linear map that makes $\varepsilon^{-2}g_\varepsilon$ equal to $\delta$ at $p$. Near $S$ this linear map acts on the sphere directions only, so $X=s/\varepsilon$ is $X(p)$ plus the first coordinate.

**Lemma 12.** For small $\varepsilon$ the development of the data $(g_\varepsilon,k_\varepsilon)$ contains a $C^\infty$ solution on a slab around $Z_0$ that contains all points whose proper time $t$ from $Z_0$ along normals is in $[-4\varepsilon,c_2\varepsilon]$. Let $T=t/\varepsilon$. As $\varepsilon\to0$, in the coordinates $(T,Y)$ and uniformly in $p$, $\varepsilon^{-2}g$ tends to the Minkowski metric in $C^2$ for $|Y|\le10$, $-4\le T\le c_2$. At bounded distance from $S$ in the 
[... 9275 more characters cut ...]
````

### TOOL RESULT  2027-01-01T04:18:01

````
**Where the dust with angular momentum is.** Along each dust line $g(u,\partial_\varphi)$ is constant. For $s\ge\varepsilon$ on $Z_0$, $v=0$ and $u$ is normal to $Z_0$, so $g(u,\partial_\varphi)=0$. The dust that was changed in Section 7 has $u$ orthogonal to $\partial_\varphi$ as well. So all dust with angular momentum passes $Z_0$ at $0<X<1$. By Lemma 12, at $T=-3+o(1)$ it is at positions $X+v_s(X)T+o(1)$ in Gaussian coordinates, and $-0.29\le X+v_s(X)T\le1$ up to $o(1)$. So it lies in $\{X<\frac32\}$. The dust with $0<X<\frac32$ on $Z_0$ lies in $\{X<2\}$ at this time.

**These points are outside the event horizon.** Let $p\in Z_*$ with $X(p)\le2$ and $r\le\frac32$ (that is, $p$ in the collar region or outside it). In the coordinates of Lemma 12 consider the curve through $p$ with coordinate velocity $-\frac9{10}$ in the $X$-direction. In the limit metric it is timelike, so it is timelike for small $\varepsilon$. At time $0$ it is at $X\le2-2.7+o(1)<0$, that is at a point of $O$. So $p\in J^-(O)\subset J^-(\mathcal I^+)$. The same curve shows that a neighbourhood of $p$ is in $J^-(\mathcal I^+)$, so $p$ is strictly outside the event horizon. Here we use that this region of $\mathcal S$ is part of $\mathcal S_{out}\subset\mathcal M$.

Hence all dust with angular momentum is outside the event horizon in $Z_*$, where the first horizon is already present (Lemma 9). The sphere $\{X=2\}$ in $Z_*$ lies in $J^-(\mathcal I^+)$ and encloses no angular momentum, so its Komar integral is $0$. At $S$ the integral is $1$, and all the dust is at $s\ge0$ on $Z_0$, that is on or inside the event horizon. So the whole angular momentum has crossed the event horizon between $Z_*$ and $S$.

**Energy.** By (4.1), $\int_{0<X<3/2}\mu\,dV\to\frac1{8\pi}\int_S(H_F-h)\,dA$. Here $dA=2\sin\theta\,d\theta\,d\varphi$ and $H_F-h\ge(\frac65-\frac2{\sqrt{399}})\Sigma^{-1/2}$. With $\int_{-1}^1\frac{dx}{\sqrt{1+x^2}}=2\ln(1+\sqrt2)$ the limit is at least $(\frac65-\frac2{\sqrt{399}})\ln(1+\sqrt2)>0.969$. So it is at least $0.96$ for small $\varepsilon$. $\square$

## 10. Answers to the three parts

**(a)** Yes. The matter is dust. The data are $C^\infty$, and the metric of the maximal development is of class $C^j$ for any prescribed $j$.

**(b)** Yes. The Cauchy problem for Einstein-dust data is well posed by (D), and items 2 to 4 hold in the maximal development of the data on $Z_-$. The first horizon is a sphere $R=2M_1$ strictly inside the event horizon. On the slice $Z_*$ through it, it is the outermost apparent horizon. At the later time $0$ the sphere $S$, of area $8\pi M_2^2$, is a marginally outer trapped sphere of $Z_0$, and the outermost apparent horizon has jumped there. Its area $A=8\pi$ and angular momentum $J=1$ satisfy $A=8\pi|J|$ and $M_2^2=\frac A{16\pi}+\frac{4\pi J^2}A=\frac12+\frac12$, as they must for extremal Kerr. So $S$ is an equality case of the inequality $A\ge8\pi|J|$ (Dain and Reiris, arXiv 1102.5215, proved there for maximal axisymmetric data).

**(c)** None of the usual pointwise conditions forbids it. Dust with $\rho\ge0$ satisfies the weak, null, dominant and strong energy conditions, and $|T(T,\cdot)|\le T(T,T)$ for every observer. So no pointwise condition on $T$ that holds for all tensors $\rho u\otimes u$ with $\rho\ge0$ forbids it. This is the exact extent of the answer. It says nothing about conditions that dust violates, or about conditions that are not pointwise. There is no analogue here of a local bound of charge by mass: the only local bound of the density of angular momentum is $|j_\varphi|\le\mu\sqrt{g_{\varphi\varphi}}$, which is the dominant energy condition, and the collar satisfies it strictly (Lemma 5).

## 11. What is not claimed

- The theorems cover $0<M_1\le\frac15M_2$. The factor $\frac15$ is not optimal. Nothing is claimed for larger $M_1$ or for a first hole that rotates.
- $Z_-$ already meets the black hole region (the event horizon has started before $Z_-$). $Z_-$ contains no trapped surface, as the 
[... 3473 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:18:15

````
command:
cd /WORK/PC-9017722; D=/PAPERS; ls $D | grep -i "2211.15742\|2610.35836"; grep -n -i "J\^{-}\|causal past\|disjoint\|lies in" $D/2211.15742.txt | head -12 | cut -c1-420; echo ===; grep -n -i "causal past\|J\^{-}" $D/2610.35836.txt | head -5 | cut -c1-300
python3 - <<'PY'
import json,re
p='out/proof.md'; s=open(p).read()
for a,b in [("His initial surface lies in $J^-(\\mathcal I^+)$, which ours does not.","The initial surface there lies in $J^-(\\mathcal I^+)$, and ours does not."),("We did not check his proof and do not use it.","We did not check that proof and do not use it.")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
d=json.load(open('out/summary.json')); r=d['result']
for a,b in [("Yes. The matter is dust","Yes, with dust as matter. The dust has"),(" with density $\\rho\\ge0$, which satisfies"," density $\\rho\\ge0$ and satisfies"),
 ("just inside. Then dust falls in","just inside, and then dust falls in"),
 ("later the outermost apparent horizon jumps to $S$. The initial slice has no trapped surface but already meets the black hole region.","later the outermost apparent horizon jumps to $S$ (the initial slice has no trapped surface but already meets the black hole region)."),
 ("Yes, with dust as matter. The dust has density","Yes: the matter is dust with density")]:
    assert r.count(a)==1,a; r=r.replace(a,b)
r=r.replace("$\\rho\\ge0$ and satisfies","$\\rho\\ge0$, it satisfies")
d['result']=r; json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(re.findall(r'\.(?:\s|$)',r)),r[:330]); print(len(d['title']))
PY
grep -rn "\bhis\b\|\bHis\b\|\bhe\b" out/*.md out/summary.json | head

description:
Check the source statement and polish the result text
````

### TOOL RESULT  2027-01-01T04:18:15

````
2211.15742.txt
2610.35836.txt
193:The black hole region is non-empty, $\mathcal{B}\mathcal{H}\doteq\mathcal{M}\setminus J^{-}(\mathcal{I}^{+})\neq\emptyset$ .
197:The Cauchy surface $\Sigma$ lies in the causal past of future null infinity, $\Sigma\subset J^{-}(\mathcal{I}^{+})$ . In particular, $\Sigma$ does not intersect the event horizon $\mathcal{H}^{+}\doteq\partial(\mathcal{BH})$ . Furthermore, $\Sigma$ contains no trapped or antitrapped surfaces.
324:where $\alpha=(\alpha_{1},\dotsc,\alpha_{2k+1})\in\mathbb{R}^{2k+1}$ and the $\phi_{j}$’s are smooth compactly supported complex-valued functions with disjoint supports. We assume $\mathfrak{q}\neq 0$ now, the $\mathfrak{q}=0$ case being in fact much easier. The charge condition ( 1.8 ) is examined on every ray $\mathbb{R}_{+}\hat{\alpha}\in\mathbb{R}^{2k+1}$, $\hat{\alpha}\in S^{2k}$. We show that for a given 
546:The black hole region is non-empty, $\mathcal{B}\mathcal{H}\doteq\mathcal{M}\setminus J^{-}(\mathcal{I}^{+})\neq\emptyset$ .
566:In contrast to our previous constructions, the Cauchy surface $\Sigma$ in Corollary 3 could contain trapped surfaces and $\Sigma$ intersects the black hole region. It would be interesting to construct a spacetime as in Corollary 3 which depicts genuine gravitational collapse, i.e., for which $\Sigma\subset J^{-}(\mathcal{I}^{+})$.
1900:Since our examples are maximal globally hyperbolic developments of asymptotically flat, spherically symmetric Cauchy data for the EMCSF system with no antitrapped spheres of symmetry, we can make use of a general characterization of the boundary of spacetime in this context appearing in [ Kom13 ] . In particular one can rigorously associate a global Penrose diagram, and unambiguously identify a nonempty null bou
1909:Since $\mathcal{A}$ might have a complicated structure (in particular, it might have nonempty interior), we define an appropriate notion of boundary as follows. The outermost apparent horizon $\mathcal{A}^{\prime}$ consists of those points $p\in\mathcal{A}$ whose past-directed ingoing null segment lies in the strictly untrapped region $\{\partial_{v}r>0\}$ and eventually exits the black hole region, i.e., enters
1937:The black hole region is nonempty, $\mathcal{BH}\doteq\mathcal{M}\setminus J^{-}(\mathcal{I}^{+})\neq\emptyset$ .
1941:The Cauchy surface $\Sigma$ lies in the domain of outer communication $J^{-}(\mathcal{I}^{+})$ . In particular, it does not intersect the event horizon $\mathcal{H}^{+}\doteq\partial(\mathcal{BH})$ .
1989:Completeness of null infinity $\mathcal{I}^{+}$ is inherited from the exact Reissner–Nordström solution. By inspecting Fig. 11 , we see that the null hypersurface $C_{-1}$ is the event horizon $\mathcal{H}^{+}=\partial J^{-}(\mathcal{I}^{+})$ of the spacetime and that $\Sigma$ can be arranged to lie in the domain of outer communication $J^{-}(\mathcal{I}^{+})$. The statement about trapped surfaces follows fro
2048:The cone $\{u=-1\}\cap\mathfrak{R}$ lies in the outermost apparent horizon $\mathcal{A}^{\prime}$ of the spacetime and is isometric to an appropriate portion of the $r=2$ hypersurface in the Schwarzschild spacetime of mass $1$ .
2083:As in the proof of Corollary 1 , we again find an asymptotically flat spacelike curve $\Sigma$ connecting $i^{0}$ with the center and lying entirely in $J^{-}(\mathcal{I}^{+})$.
===
212:Schwarzschild apparent horizon and later an exactly extremal Kerr event horizon. The initial hypersurface lies in the causal past
213:of future null infinity, $\Sigma\subset J^{-}(\mathcal{I}^{+})$; in particular, $\Sigma$ is disjoint from the event horizon and contains no
5034:$H^{s-}:=\bigcap_{\delta>0}H^{s-\delta}$. The black hole region is $\mathcal{BH}=\mathcal{M}\setminus J^{-}(\mathcal{I}^{+})$, relative to the single asymptotically
5035:flat end, and the event horizon is $\mathcal{H}^{+}=\partial J^{-}(\mathcal{I}^{+})$. The following elementary fact is used repeatedly.
5228:cap and the strip give $\Sigma\subset J^{-}(\mathcal{I}^{+}
[... 339 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T04:18:22

````
command:
cd /WORK/PC-9017722/out; python3 -I verify.py > /tmp/v.txt 2>&1; echo "exit $?"; diff <(grep -v '^time' /tmp/v.txt) <(grep -v '^time' check_output.txt) && echo same; rm -rf __pycache__
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Final public issue search: no answer posted. Checked in the sources that the initial surfaces of arXiv 2211.15742 and 2610.35836 lie in the past of null infinity. Final run of the checker: all six claims pass." >> log.md
grep -n ';' *.md summary.json | head -3; grep -rniE 'notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|grade' . | head -3; python3 -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['sources']),len(d['notes']))"
cat >> ../notes.md <<'E'

## After review
- 1 summary.json+README+Sec.11 state the event horizon position. 2 Lemma 10/12 written in full (bootstrap on whole slices). 3 smoothness via FR Sec 3.1 Remark 4. 4 2109.11070 cited: it DOES allow a jump of tr k (|omega|^2 contains tr_S k), review was wrong there. 5 Lemma 2 text fixed. 6, 7 wording. 8 equality case added.
E
tail -2 log.md | cut -c1-160

description:
Final checker run, scans and log entry
````

### TOOL RESULT  2027-01-01T04:18:27

````
exit 0
same
[setup value] full solution 15 5
- Checker: added the symmetry and the cone bound of the principal part, the constants of Lemma 12 and the area of S.
- 2027-01-01 04:18 UTC. Final public issue search: no answer posted. Checked in the sources that the initial surfaces of arXiv 2211.15742 and 2610.35836 lie in
````

## ASSISTANT  2027-01-01T04:18:33

All eight points in the review are fixed. The checker was rerun: exit 0, and all six claims and negative controls pass.

1. **Event horizon position:** `summary.json`, the README and Section 11 now say that the initial slice already meets the black hole region. They also say that the event horizon is already close to its final position when the first hole forms.
2. **Lemmas 10 and 12:** both are now written out as full proofs. Lemma 12 works on whole slices, so it needs no cut-off of the data. These two lemmas rest on the written argument, and the checker tests only some of the algebra and constants in them.
3. **Regularity:** the data on the initial slice are now shown to be smooth, using Friedrich and Rendall, Section 3.1. The metric of the full development is claimed only as C^j for any prescribed j.
4. **Corner condition:** arXiv 2109.11070 is now cited as the earlier source. The review says it needs equal traces of `k` on both sides, but the paper's own formula allows a jump. I therefore describe the condition as already known, and only the one-sided smoothing as new.
5. **Lemma 2:** the garbled smoothing sentence is rewritten.
6. **Part (c):** the answer is limited in words to pointwise conditions that dust satisfies.
7. **Meaning of PASS:** the README says the checker is not a machine proof of the two theorems.
8. **Optional remark:** the equality A = 8π|J| at the final horizon sphere is added and checked.

While rewriting Lemma 10 I first used a false statement about Kerr (that `v` is monotone along causal curves). I replaced it with a correct bound and recorded this in `log.md`. A last public issue search found no posted answer.

Done.
